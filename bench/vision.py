"""CIFAR-10 fixed text prompts, 100 images per class, no model adaptation."""
from io import BytesIO

import numpy as np
import torch
import torch.nn.functional as F
from .core import DATA, checkpoint, save, timing, ci

CLASSES = "airplane automobile bird cat deer dog frog horse ship truck".split()


@torch.inference_mode()
def main():
    from PIL import Image
    from transformers import CLIPModel, CLIPImageProcessor, CLIPTokenizerFast
    import pyarrow.parquet as pq

    d = pq.read_table(DATA/"images.parquet")
    labels = d["label"].to_numpy()
    ix = np.concatenate([np.flatnonzero(labels == i)[:100] for i in range(10)])
    y = labels[ix]
    assert len(y) == 1000
    p = checkpoint("wkcn/TinyCLIP-ViT-8M-16-Text-3M-YFCC15M")
    model = CLIPModel.from_pretrained(p, local_files_only=True, use_safetensors=True).eval()
    tok = CLIPTokenizerFast(tokenizer_file=str(p/"tokenizer.json"))
    proc = CLIPImageProcessor.from_pretrained(p, local_files_only=True)
    def text_features(strings):
        inp = tok(strings, padding=True, return_tensors="pt")
        assert (inp.input_ids.max(1).values == 49407).all()
        return F.normalize(model.get_text_features(**inp), dim=-1)
    prompts = ["a photo of a "+name for name in CLASSES]
    weights = text_features(prompts)
    plain = text_features(CLASSES)
    features = []
    for start in range(0, len(y), 16):
        images = [Image.open(BytesIO(t["bytes"])).convert("RGB")
                  for t in d.take(ix[start:start+16])["img"].to_pylist()]
        x = proc(images=images, return_tensors="pt").pixel_values
        features.append(F.normalize(model.get_image_features(x), dim=-1))
    f = torch.cat(features)
    a = f @ weights.T
    preds = {"original": a.argmax(1).numpy(), "names_only": (f@plain.T).argmax(1).numpy(),
             "images_shifted_one_class": a.roll(100, dims=0).argmax(1).numpy(),
             "same_image": np.full(len(y), a[0].argmax().item())}
    metrics = {}
    for k, pred in preds.items():
        cm = np.bincount(10*y + pred, minlength=100).reshape(10, 10)
        metrics[k] = dict(top1=(y == pred).mean(), confusion=cm.tolist())
    save("vision", dict(classes=CLASSES, prompts=prompts, metrics=metrics,
         params=sum(p.numel() for p in model.parameters()),
         top3=(a.topk(3, dim=1).indices.numpy() == y[:, None]).any(1).mean(),
         prompt_change_rate=(preds["original"] != preds["names_only"]).mean(),
         phrase_minus_name=ci((y == preds["original"]).astype(float) - (y == preds["names_only"])),
         image_encoder_ms=timing(lambda:model.get_image_features(x[:1]))))
    print({k:v["top1"] for k,v in metrics.items()})


if __name__ == "__main__":
    main()
