"""Run the public LCMv1 implementation on synthetic CPU inputs.

Supply a separate checkout of ChiShengChen/LCMv1 at the revision below.
Imports PyTorch and the checkout on explicit invocation only. No model download.
"""
import argparse
import hashlib
import json
from pathlib import Path
import sys

REVISION = "ed9f15b952ebb9b6812db4c0a508387488a760c3"


def check_files(folder):
    manifest = json.loads(Path(__file__).with_name("lcm_sources.json").read_text(encoding="utf-8"))
    if manifest["commit"] != REVISION:
        raise RuntimeError("Revision mismatch")
    for rel, checksum in manifest["sources"].items():
        data = (folder/rel).read_text(encoding="utf-8").rstrip().encode()
        if hashlib.sha256(data).hexdigest() != checksum:
            raise RuntimeError(f"Source differs from {REVISION}: {rel}")


def run(folder):
    check_files(folder)
    import torch
    import torch.nn.functional as F

    sys.path.insert(0, str(folder.resolve()))
    from lcm.config import ModelConfig, DataConfig
    from lcm.model import LCM, LCMClassifier

    torch.set_num_threads(1)
    torch.manual_seed(17)
    cfg, data = ModelConfig(), DataConfig()
    model = LCM(cfg, data).cpu().train()
    x = torch.zeros(1, cfg.max_channels, data.segment_length)
    x[:, :22] = torch.randn(1, 22, data.segment_length)
    captured = {}

    def hook(name):
        def record(layer, args, result):
            captured[name] = result.detach()
        return record

    handles = [module.register_forward_hook(hook(key)) for key, module in (
        ("input", model.patch_embed), ("student", model.online_encoder),
        ("teacher", model.target_encoder), ("prediction", model.reconstructor)
    )]
    # Observe the actual mask without drawing a second random sample.
    def get_mask(module, args):
        captured["mask"] = (args[0].detach() == model.mask_token.detach()).all(-1)

    handles.append(model.online_encoder.register_forward_pre_hook(get_mask))
    loss, align, recon = model(x)
    for handle in handles:
        handle.remove()
    mask = captured["mask"]
    z, h = captured["student"], captured["teacher"]
    assert z.shape == h.shape == (1, 352, 512) and mask.sum().item() == 264
    with torch.no_grad():
        mapped = model.channel_mapping(x)[0]
        true = mapped.reshape(1, 352, 64)
        expected_recon = F.mse_loss(captured["prediction"][mask], true[mask])
        expected_align = F.mse_loss(F.layer_norm(z, (512,)), F.layer_norm(h, (512,)))
        torch.testing.assert_close(expected_align, torch.tensor(align))
        torch.testing.assert_close(expected_recon, torch.tensor(recon))
        torch.testing.assert_close(loss.detach(), expected_align + cfg.reconstruction_weight*expected_recon)
    loss.backward()
    assert all(p.grad is None and not p.requires_grad for p in model.target_encoder.parameters())
    student = model.online_encoder.conv_block.net[0].weight
    teacher = model.target_encoder.conv_block.net[0].weight
    assert torch.isfinite(student.grad).all() and student.grad.abs().max() > 0
    before = teacher.detach().clone()
    torch.optim.SGD(model.parameters(), lr=0.01).step()
    assert torch.equal(before, teacher)
    model.update_target_encoder(current_step=0, total_steps=10)
    mu = cfg.ema_momentum_start
    torch.testing.assert_close(teacher, mu*before+(1-mu)*student.detach())
    assert not torch.equal(teacher, before)
    with torch.no_grad():
        head = LCMClassifier(model, num_classes=4).eval()
        logits = head(x)
        assert logits.shape == (1, 4) and torch.isfinite(logits).all()
    return {
        "source": "https://github.com/ChiShengChen/LCMv1/tree/"+REVISION,
        "torch": str(torch.__version__), "seed": 17, "device": "cpu",
        "synthetic": True, "pretrained": False,
        "input_shape": list(x.shape), "non_padding_channels": 22, "mapped": list(mapped.shape),
        "tokens": list(captured["input"].shape), "masked": int(mask.sum()), "visible": int((~mask).sum()),
        "reconstruction": list(captured["prediction"].shape), "logits": list(logits.shape),
        "trainable_parameters": sum(p.numel() for p in model.parameters() if p.requires_grad),
        "frozen_parameters": sum(p.numel() for p in model.parameters() if not p.requires_grad),
        "alignment": round(align, 7), "masked_mse": round(recon, 7), "loss": round(loss.item(), 7),
        "checks": ["layer_norm_alignment", "masked_patch_loss", "frozen_teacher_gradients",
                   "first_conv_student_gradients", "first_conv_ema_step", "finite_logits"],
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("checkout", type=Path)
    print(json.dumps(run(parser.parse_args().checkout), indent=2, allow_nan=False))
