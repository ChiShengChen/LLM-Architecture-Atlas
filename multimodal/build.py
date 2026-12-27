"""Build the multimodal companion with Python's standard library only."""
import argparse
import csv
import io
import json
from pathlib import Path

if __package__:
    from . import demo
    from .draw import diagram
else:
    import demo
    from draw import diagram

ROOT = Path(__file__).resolve().parent
TITLES = json.loads((ROOT/"publications.json").read_text(encoding="utf-8"))
TRACKS = {
    "ground": ("詞、區域與對齊", "同一張圖出現兩個杯子時，哪個區域對應到問句？"),
    "retrieve": ("跨模態檢索", "建立索引時，該存一個向量還是保留每個區塊？"),
    "bridge": ("視覺與語言的連接", "哪一段運算花掉影像預算？哪些特徵能進入主幹？"),
    "time": ("語音、影片與串流", "聲音提前一秒，模型還能辨認同一件事嗎？"),
    "generate": ("圖像生成與統一模型", "讀懂、重建和按照指令改圖需要相同的表示嗎？"),
    "action": ("視覺語言動作模型", "要預測一個離散動作，還是一段連續軌跡？"),
    "health": ("生醫圖像與電生理", "訊號、文字、感測器位置，哪一項提供了新增資訊？"),
    "api": ("閉源服務的可觀察行為", "無法查看權重時，怎麼設計可重現的外部對照？"),
}
PARENT = json.loads((ROOT/"parent.json").read_text(encoding="utf-8"))
HF = "https://huggingface.co/"
CONFIG = "/blob/main/config.json"
MORE = {
    "llava15": ("7B 設定檔", HF+"liuhaotian/llava-v1.5-7b"+CONFIG),
    "qwen2vl": ("7B 設定檔", HF+"Qwen/Qwen2-VL-7B-Instruct"+CONFIG),
    "qwen3vl": ("8B 設定檔", HF+"Qwen/Qwen3-VL-8B-Instruct"+CONFIG),
    "internvl25": ("8B 模型與分塊範例", HF+"OpenGVLab/InternVL2_5-8B"),
    "bagel": ("7B-MoT 模型卡", HF+"ByteDance-Seed/BAGEL-7B-MoT"),
    "kimi25": ("視覺與語言設定檔", HF+"moonshotai/Kimi-K2.5"+CONFIG),
    "gemma4e2b": ("E2B 模型卡", HF+"google/gemma-4-E2B-it"),
    "gemma4unified": ("12B Unified 模型卡", HF+"google/gemma-4-12B-it"),
    "qwen4": ("35B-A3B 設定檔", HF+"Qwen/Qwen4-35B-A3B"+CONFIG),
    "opus56": ("系統卡索引", "https://www.anthropic.com/system-cards"),
    "astra": ("模型介面文件", "https://developers.openai.com/api/docs/models/gpt-6.3-astra"),
    "flamingo": ("OpenFlamingo 重作論文", "https://arxiv.org/abs/2308.01390"),
}
EVIDENCE = {
    "openvla": "原論文表 2 在八種 BridgeData V2 任務、每方法 80 次試跑下比較推論精度。bfloat16 與 int4 的顯存用量為 16.8 和 7.0 GB，成功率為 71.3 ± 4.8% 和 71.9 ± 4.7%（標準誤）。此處量化的是權重，下方格點實驗量化的是輸出動作。",
    "januspro": "表 4 的 7B 版本在 GenEval 總分為 0.80，單物件為 0.99，計數為 0.59，顏色歸屬為 0.66。即使物件能畫出來，顏色與物件的關係仍需單獨檢查。",
    "qwen25omni": "技術報告圖 3 附近說明一個時間位置對應 40 毫秒。若把音軌提前一秒，對應位置會移動 25 格。這是編號單位，不能保證模型有同樣的時間辨別精度。",
    "colpali": "原論文表 2 在 ViDoRe 以 nDCG@5 衡量頁面排序。BiPali 的平均值為 58.8，ColPali 為 81.3，兩者差 22.5 分。這是文件找回的證據，並未測量找回後的答案是否正確。",
    "qwen2vl": "表 7 中，固定 576 個位置的 OCRBench 是 828，固定 3,136 個是 786，動態分配平均 1,924 個則是 866。同批設定的 InfoVQA 驗證分數依序為 65.72、77.27、75.89。選擇解析度前應先定義任務。",
    "qwen3vl": "表 9 的 DeepStack 消融使用內部 15B-A2B 主幹，兩組各預訓練 2,000 億詞元，未做後訓練。平均分由 74.7 升到 76.0，TVQA 欄則由 80.6 變成 80.5。這組結果無法直接當成此 8B 成品的增益。",
    "leaf": "v3 表 10 在多任務指令調整下，OpenBMI-MI 的平衡準確率從僅用交叉注意力的 0.7136 到完整 IQF 的 0.7278，增加 1.42 個百分點。圖 9 是另一個設定，使用 Qwen3-Embedding-4B 時，加入任務和目標指令讓留出的 Dreyer2023 從 0.499 到 0.593，Weibo2014 則從 0.589 到 0.587。兩種設計不可混為同一項零樣本結果。",
    "brainomni2": "方法段的每個時間位置接收 C 個感測器詞元和 Q 個查詢。輸出保留查詢列。保持座標和訊號配對時，通道重新排序應保留聚合結果。缺失電極會拿走資訊，與重排是兩個不同實驗。圖 4 的三類動作想像從 BCI-IV-2a 直接轉到 PhysioNet-MI，平衡準確率為 0.5584。另在目標資料擬合探針所得 0.7053 屬於不同設定。",
    "blip2": "原論文第 3 節採用 32 個可學習查詢。下方程式只對照一次交叉注意力的讀取位置數，不含 Q-Former 內的自注意力與多階段訓練。",
    "llava15": "7B 設定指定 336 像素的 ViT-L/14、選取 patch 特徵及兩層 GELU 投影。下面的數量只適用於這個固定大小的圖像路徑，其他 LLaVA 變體可能切成多塊。",
}
CARDS = {"opus56": "官方發表文", "astra": "官方系統卡", "gpt4o": "官方系統卡"}


def sources(r):
    key = r["id"]
    paper = r["ref"]
    kind = CARDS.get(key, "官方模型卡" if paper.startswith("https") else "作者論文／報告")
    title = TITLES.get(key, r["name"] + " · " + kind)
    if not paper.startswith("https"):
        paper = "https://arxiv.org/abs/"+paper
    mode, sep, url = r["program"].partition("~")
    if not sep:
        mode, url = "作者程式", mode
    name = url.split("/blob/")[0].removeprefix(HF)
    if not url.startswith("https://"):
        url = "https://github.com/"+url
    return kind, title, paper, mode, name, url


def profile(r, number, track):
    key = r["id"]
    kind, title, paper, mode, name, url = sources(r)
    n = track.index(r)
    nav = ["[← 多模態綜述](../README.md)", "[證據與實驗設計](../review.md)"]
    if n:
        nav.append(f'[同主題上一篇]({track[n-1]["id"]}.md)')
    if n+1 < len(track):
        nav.append(f'[同主題下一篇]({track[n+1]["id"]}.md)')
    if key in {"neurolm", "merl", "leaf", "brainomni", "brainomni2"}:
        nav.append(f'[時間序列角度](../../timeseries/models/{key}.md)')
    if key in PARENT:
        nav.append(f'[主圖鑑對照](../../models/{PARENT[key]}.md)')
    ref = [f"- {kind}　[{title}]({paper})", f"- {mode}　[{name}]({url})"]
    if key in MORE:
        label, link = MORE[key]
        ref.append(f"- 補充　[{label}]({link})")
    scope = ("虛線標記公開服務的邊界。SDK 是供應商的用戶端，未公布的層數、編碼器和模型權重均不推定。實際支援依版本和端點而定。"
             if r["style"] == "api" else
             "由下往上讀。左圖選取一條主要資料流或訓練路徑，右圖放大一項機制。圖塊和箭頭數量僅示意。")
    if key == "brainomni2":
        scope += " 截至本版核對，作者庫列有 README 和 LICENSE，尚未看到訓練或推論原始碼。"
    if key == "flamingo":
        scope += " 原始 Flamingo 的完整實作未隨論文發布，第三方連結供比較。"
    info = ("\n## 怎麼讀原文\n\n"+EVIDENCE[key]+"\n") if key in EVIDENCE else ""
    result = demo.report(key)
    explanation = "在本機分析合成輸入或假設的輸出記錄，不會呼叫服務。" if r["style"] == "api" else "只重現上述運算或測試設計，沒有載入模型權重。"
    return f"""{"　·　".join(nav)}

# {r["name"]}

MM {number:02d}　·　{r["year"]}　·　{TRACKS[r["track"]][0]}

{r["mechanism"]}

## 原始資料與程式

{chr(10).join(ref)}

[![{r["name"]} · {r["fusion"]} · {r["output"]}](../diagrams/{key}.svg)](../diagrams/{key}.svg)

{scope}

## 優點與限制

- **優點**　{r["benefit"]}
- **限制**　{r["cost"]}
- **建議對照**　{r["probe"]}
{info}
## Python 小實驗

{result["probe"]}

```bash
python multimodal/demo.py {key}
```

[查看 {key}() 原始碼](../demo.py#L{demo.PROBES[key].__code__.co_firstlineno})　·　[全套合成結果](../synthetic.jsonl)

```json
{json.dumps(result["result"], ensure_ascii=False, indent=2, allow_nan=False)}
```

{explanation}上方「建議對照」需要另備真實資料或模型，並未在此執行。
"""


def outputs():
    rows = demo.cases()
    ids = [r["id"] for r in rows]
    if ids != list(demo.PROBES) or any(not all(r.values()) or None in r for r in rows):
        raise ValueError("Catalog and demo definitions disagree")
    if set(TITLES) != {r["id"] for r in rows if not r["ref"].startswith("https")}:
        raise ValueError("Missing or stale publication titles")
    out = {}
    doc = [(ROOT/"intro.md.in").read_text(encoding="utf-8").rstrip()]
    buf = io.StringIO()
    write = csv.writer(buf, lineterminator="\n")
    write.writerow(["id", "year", "name", "theme", "view", "reference_type", "publication",
                    "reference", "program_type", "program", "additional", "profile", "diagram"])
    for tag, (title, question) in TRACKS.items():
        group = [r for r in rows if r["track"] == tag]
        doc.append(f"## {title}\n\n{question}\n\n| 年 | 文章與架構圖 | 主要機制或介面 | 文獻 | 程式或專案 | 實驗 ID |\n|---|---|---|---|---|---|")
        for r in group:
            k = r["id"]
            no = ids.index(k)+1
            kind, pub, ref, mode, _, url = sources(r)
            path, svg = f"models/{k}.md", f"diagrams/{k}.svg"
            out[path] = profile(r, no, group)
            out[svg] = diagram(r, no)
            doc[-1] += f'\n| {r["year"]} | [{r["name"]}]({path}) · [圖]({svg}) | {r["fusion"]} | [{kind}]({ref}) | [{mode}]({url}) | `{k}` |'
            write.writerow([k, r["year"], r["name"], title, r["style"], kind, pub,
                            ref, mode, url, MORE.get(k, ("", ""))[1], path, svg])
    out["index.csv"] = buf.getvalue()
    out["synthetic.jsonl"] = "".join(json.dumps(demo.report(k), ensure_ascii=False, allow_nan=False)+"\n" for k in ids)
    out["README.md"] = "\n\n".join(doc)+"\n"
    return out


def build(check=False):
    expected = outputs()
    stale = []
    for name, body in expected.items():
        dest = ROOT/name
        if check:
            if not dest.is_file() or dest.read_bytes() != body.encode("utf-8"):
                stale.append(name)
        else:
            dest.parent.mkdir(parents=True, exist_ok=True)
            dest.write_bytes(body.encode("utf-8"))
    for folder, ext in [("models", "*.md"), ("diagrams", "*.svg")]:
        stale.extend(str(p) for p in (ROOT/folder).glob(ext) if p.relative_to(ROOT).as_posix() not in expected)
    if stale:
        raise SystemExit(f"Stale files {stale}")
    print(f"{len(demo.PROBES)} cases, {len(expected)} generated files")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--check", action="store_true")
    build(parser.parse_args().check)
