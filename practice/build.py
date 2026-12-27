"""Build a versioned crosswalk and a portable HTML decision tool. No third-party JS."""
import csv
from pathlib import Path
import io
import json
import argparse

from .cost import ROOT, presets

HERE = Path(__file__).parent
ORIGIN = "https://github.com/ChiShengChen/LLM-Architecture-Atlas/blob/main/"


def records(file, sep=","):
    with (ROOT / file).open(encoding="utf8") as f:
        return list(csv.DictReader(f, delimiter=sep))


def rows():
    def row(book, r, route, unit, mix, read, strength, url, cost, file):
        return dict(key=book+"/"+r["id"], year=r["year"], name=r["name"], route=route,
                    representation=unit, interaction=mix, objective_or_readout=read,
                    compute=cost, evidence=strength, source=url, article=ORIGIN+file)
    for r in records("data/comparison.csv"):
        k, typ = r["id"], r["kind"]
        if r["status"] == "interface":
            route, unit, mix, goal, cost = "介面", r["mixer"], "內部未確認", r["feature"], "未確認"
        else:
            route = {"enc":"雙向編碼","seq":"編解碼","ssm":"狀態更新","rw4":"狀態更新",
                "rw7":"狀態更新","diffusion":"擴散","loop":"深度共用","subloop":"深度共用",
                "ced":"因果編解碼"}.get(typ, "混合運算" if typ in
                {"conv","delta","kda","nemotron","hybrid","kdsa","qsa"} else "因果解碼")
            unit, mix = "語言詞元", r["mixer"]
            goal = {"enc":"遮罩／上下文表示","seq":"條件序列生成","diffusion":"遮罩去噪"}.get(typ,"因果詞元讀出")
            cost = ("MoE" if r["experts"] else "主幹") + (" · 重用" if r["passes"] or k=="albert" else "")
            if r["window"]:
                cost += " · 視窗欄位"
        yield row("LLM",r,route,unit,mix,goal,r["status"],r["publication_url"],cost,f"models/{k}.md")
    for r in records("multimodal/catalog.tsv","\t"):
        src = sources("multimodal")[r["id"]]
        api = r["style"]=="api"
        yield row("MM",r,dict(cross="跨注意力",joint="聯合運算",score="表示對齊",
            flow="生成動態",query="查詢壓縮",prefix="投影接入",late="晚期互動",
            omni="多路讀出",split="分支運算",api="介面")[r["style"]],
            r["input_a"]+" × "+r["input_b"],"內部未確認" if api else r["fusion"],
            r["output"],src["program_type"],src["reference"],"未確認" if api else r["core"],
            f'multimodal/models/{r["id"]}.md')
    for r in records("timeseries/catalog.tsv","\t"):
        src = sources("timeseries")[r["id"]]
        book = dict(eeg="EEG",eegwork="EEG+",ecg="ECG",bio="BIO").get(r["group"],"TS")
        route = dict(pair="表示對齊",ar="序列預測",moe="專家路由",patch="分段",
            mask="遮罩",state="狀態更新",flow="生成動態",quant="多步讀出",table="表格推理",
            axes="分軸／位置",vq="離散碼",teacher="教師表示",query="查詢壓縮",label="有監督",
            label5="有監督",circuit="量子電路",domain="跨域評估",cov="共變異數",
            gain="增益",proto="原型",prior="條件生成",textcond="條件生成")[r["route"]]
        yield row(book,r,route,r["segments"],r["trunk"],r["target"]+" → "+r["output"],
                  src["code_type"],src["reference"],r["side"],f'timeseries/models/{r["id"]}.md')


from functools import cache


@cache
def sources(folder):
    return {x["id"]:x for x in records(folder+"/index.csv")}


def outputs():
    table = sorted(rows(), key=lambda r:(r["year"], r["key"]))
    assert len(table)==len({r["key"] for r in table})
    stream = io.StringIO()
    writer = csv.DictWriter(stream, fieldnames=table[0].keys(),lineterminator="\n")
    writer.writeheader()
    writer.writerows(table)
    template = (HERE/"template.html").read_text(encoding="utf8")
    def encode(data):
        return json.dumps(data, ensure_ascii=False, separators=(",",":")).replace("</", r"<\/")
    yield HERE/"crosswalk.csv", stream.getvalue()
    yield HERE/"Atlas-Lab.html", template.replace("@@CASES@@", encode(table)).replace("@@MODELS@@", encode(list(presets())))


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("--check", action="store_true")
    check = p.parse_args().check
    for path, output in outputs():
        if check:
            if output != path.read_text(encoding="utf8"):
                raise SystemExit(f"Stale file {path.name}")
        else:
            path.write_text(output,encoding="utf8")
    print("Crosswalk and calculator verified" if check else "Generated CSV and HTML")
