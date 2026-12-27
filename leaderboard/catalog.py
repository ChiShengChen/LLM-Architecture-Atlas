"""Translate source-specific, aggregate-only results into independent, versioned boards."""
import json
import math
from functools import lru_cache
from pathlib import Path
from statistics import mean
from bench.eeg_tables import NAMES as EEG
from bench.tables import NAMES as TS, blocks
from scaling import fit

ROOT=Path(__file__).resolve().parents[1]
HERE=ROOT/"leaderboard"
URL="https://github.com/ChiShengChen/LLM-Architecture-Atlas/blob/main/"
LOCAL="本庫實測"
EXTERNAL="作者評測重算"


def result(key):
    path="bench/results/"+key+".json"
    obj=json.loads((ROOT/path).read_text())
    if obj["experiment"] != key:
        raise ValueError(path)
    return obj["results"],path


def entry(model, value, source, note="", ci=None, status="unknown", evidence=LOCAL):
    return dict(model=model, value=value, source=source, note=note, interval=ci,
                exposure=status, evidence=evidence)


def board(key, category, title, protocol, metric, direction, digits, unit, doc,
          rows, percent=False, interval="", revision=1):
    return dict(id=key, revision=revision, category=category, title=title, protocol=protocol,
                metric=metric, direction=direction, digits=digits, unit=unit, doc=doc,
                rows=rows, percent=percent, interval_label=interval)


@lru_cache(maxsize=128)
def block_ci(errors, window):
    return list(blocks(list(errors),window)[1:])


def catalog():
    lang, lp=result("language")
    for ctx in (32,256):
        rows=[entry("Pythia "+k.upper(),m["ppl"]["ctx"+str(ctx)],lp) for k,m in lang["models"].items()]
        yield board(f"wiki-{ctx}","語言",f"WikiText-2 · {ctx} 詞元前文",
            "64 個不重疊的續文區塊，每段 64 個詞元，固定 4,096 個目標。未調權重。",
            "PPL","min",2,"4,096 詞元","bench/tables.md",rows)
    choice, cp=result("choice")
    yield board("mmlu-slice","語言","MMLU-Pro · 選項字母",
        "14 類各 20 題。按原順序比較各選項字母的預測機率。這組小模型低於隨機基準，字母偏好明顯。",
        "準確率","max",2,"280 題","bench/failures.md",
        [entry("Pythia "+k.upper(),m["accuracy"],cp) for k,m in choice["models"].items()]+
        [entry("均勻隨機期望",choice["uniform"],cp,"按題目選項數精算，未呼叫模型。",status="na",
               evidence="解析基準")],percent=True)
    vision, vp=result("vision")
    yield board("cifar-prompt","圖文","CIFAR-10 · 零樣本提示",
        "固定 TinyCLIP 權重，各類 100 張測試圖。比較文字提示，排除錯配與重複單張圖對照。",
        "Top-1","max",1,"1,000 張","bench/tables.md",[
        entry("TinyCLIP · "+label,vision["metrics"][key]["top1"],vp)
        for key,label in (("original","完整提示"),("names_only","類名"))],percent=True)

    forecast, fp=result("forecast")
    for trace in forecast["origin_mae"]:
        db,h=trace["dataset"],trace["horizon"]
        records={x["model"]:x for x in forecast["rows"] if (x["dataset"],x["horizon"])==(db,h)}
        day=24 if db[3]=="h" else 96
        length=math.ceil(7*day/h)
        if set(records)!=set(TS):
            raise ValueError(db)
        rows=[]
        for k,name in TS.items():
            errors=trace["abs_errors"][k]
            if len(errors)!=records[k]["origins"] or abs(mean(errors)-records[k]["mae"])>5.01e-7:
                raise ValueError("Forecast origin mismatch")
            rows.append(entry(name,records[k]["mae"],fp,
                ci=block_ci(tuple(errors),length),status="na" if k in ("last","season") else "unknown"))
        yield board(f"{db.lower()}-{h}","時序",f"{db} · 未來 {h} 步",
            f"OT 單變量，最多 512 歷史點。每步 {1440//day} 分鐘，第 17–20 個月，不重疊目標。"
            "抽樣假設與相對最後值的配對差見原表。","MAE","min",4,f"{len(errors)} 起點",
            "bench/tables.md",rows,interval=f"95% 環形區塊區間，每塊 {length} 個起點")
    ecg,ep=result("ecg")
    for key in ("macro","NORM","MI","STTC","CD","HYP"):
        rows=[entry(name,ecg[k][key]["auroc"],ep,status=flag)
              for k,name,flag in (("descriptor","波形統計","na"),("hubert","HuBERT-ECG 凍結","unknown"))]
        yield board("ptb-"+key.lower(),"ECG","PTB-XL · "+("五類平均" if key=="macro" else key),
            "每人一筆，240 人訓練、80 人驗證、第十折 120 人測試。100 Hz 子集實驗。"
            "原表另附兩種方法的 macro 配對差區間。僅供研究。","AUROC","max",4,
            "120 人","bench/tables.md",rows)
    eeg, hp=result("eeg")
    net,netpath=result("eegnet")
    for db,title,labels,people,cap in (("bnci","IV-2a",4,9,32),("physio","PhysioMI",2,32,30)):
        for key,label in [("zero","跨人 0"), *[(f"k{i}",f"校正 {i}") for i in (1,4,8,16,cap)],
                          ("within","只用本人訓練"),("from_other","跨資料集")]:
            rows=[]
            for k,name in EEG.items():
                if key not in eeg[db][k]:
                    continue
                m=eeg[db][k][key]
                v,lo,hi=m["ba_ci"]
                if len(m["by_subject"])!=people or not math.isclose(mean(m["by_subject"]),v,abs_tol=1e-12):
                    raise ValueError("Subject aggregation mismatch")
                note=""
                status="na" if k not in ("eegpt","cbramod","ttm") else "unknown"
                if k=="eegpt" and (db=="physio" or key=="from_other"):
                    who="目標" if db=="physio" else "訓練"
                    status="overlap"
                    note=f"{who}端 PhysioMI 已列於 EEGPT 預訓練來源。"
                rows.append(entry(name,v,hp,note,[lo,hi],status))
            if key=="within":
                v,lo,hi=net[db][key]["ba_ci"]
                rows.append(entry("EEGNet 小型版",v,netpath,"隨機初始化。",[lo,hi],"na"))
            text={"within":"只用本人的早期場次或 runs 訓練。",
                  "zero":"留一受試者，僅以其他人早期資料擬合。",
                  "from_other":("從 PhysioMI 遷移。" if db=="bnci" else "從 IV-2a 遷移。")+"只比較左右手。"}
            detail=text.get(key,"跨人模型加本人早期校正，每人總標記數如標題。先平均三次校正抽樣。")
            split="第二場" if db=="bnci" else "R12"
            yield board(f"{db}-{key.replace('_','-')}","EEG",title+" · "+label,
                f"{detail}{2 if key=='from_other' else labels} 類，保留{split}，受試者等權。"
                "各欄只列實際測過的設定。","BA","max",2,f"{people} 人","bench/eeg.md",
                rows,percent=True,interval="95% 受試者 bootstrap 區間")
    # A and A+B have different supervision budgets on CIFAR. Compare only the 16-shot arms.
    from alignment.report import read, NAMES
    data=read()
    for k,title in NAMES.items():
        r=data[k]
        group="ett" if k.startswith("ETT") else k
        source=f"alignment/results/{group}.json"
        names={"image":["文字","圖片原型"],"eeg":["8–13 Hz","13–30 Hz"],
               "ecg":["肢體導程","胸前導程"],"ett":["OT","負載"]}[group]
        spec={"image":"TinyCLIP，查詢圖片固定。兩法各使用每類 16 張訓練圖，機率倍率固定為 10。",
              "eeg":"同人跨場、雙頻帶功率、邏輯斯迴歸。先對試次再對人平均。",
              "ecg":"第十折測試，五個標籤分開擬合，對五個 Brier 等權平均。僅供研究。",
              "ett":"Ridge 固定係數 100。取過去一天預測 OT 未來 24 步，保留最後四個月。"}[group]
        rows=[entry(name,r["loss"][a],source,status="unknown" if k=="image" else "na")
              for a,name in zip(["a","b","joint"],[*names,"兩者合併"]) if k!="image" or a!="a"]
        if k=="image":
            rows[-1]["model"]="文字＋圖片原型"
        yield board("views-"+k.lower(),"多視角",title+" · "+("每類 16 張" if k=="image" else "輸入組合"),
             spec+" 錯配與配對差分列於原表。","MSE" if group=="ett" else "Brier","min",4,
             str(r["units"])+" "+{"image":"張","ett":"起點","ecg":"人","eeg":"人"}[group],
             "alignment/tables.md",rows)
    base=fit.read("byte")
    checks=fit.byte(base)
    yield board("byte-end","規模","WikiText-2 · 位元組模型",
        "本庫二層解碼器。同一批 2,097,152 個訓練目標，測試 65,536 個位元組。四個初始值的平均。"
        "此處只比較固定資料量。","nat/byte","min",4,"4 種子","scaling/README.md",
        [entry(f'd={v["width"]}',v["mean"],"scaling/byte.json",f'{v["n"]:,} 參數，種子 SD {v["sd"]:.4f}。',status="na")
         for v in checks["test"]])
    matched=fit.matched(base,fit.read("matched"))["rows"]
    for method,budget in dict.fromkeys((r["method"],r["budget"]) for r in matched):
        runs=[r for r in matched if r["method"]==method and r["budget"]==budget]
        title="6ND" if method=="6ND" else "因果矩陣"
        yield board(f"compute-{method.lower()}-{budget}", "規模", f"{title} · {budget/1e9:.2f} GFLOP",
            f"WikiText-2，相近的估計訓練計算量，與預算差異至多 {max(r['mismatch'] for r in runs):.2%}。"
            "用驗證集，步數與訓練資料量隨尺寸變化。同一批種子，兩種公式分表。成本為估值。",
            "nat/byte","min",4,"4 種子","scaling/tables.md",
            [entry(f'd={r["width"]}',r["mean"],"scaling/matched.json",
                   f'{r["step"]:,} 步，估計 {r["estimate"]/1e9:.2f} GFLOP，種子 SD {r["sd"]:.4f}。',status="na")
             for r in runs])
    logs=fit.read("pythia")
    for step in fit.P_STEPS:
        yield board("pythia-"+str(step),"官方紀錄",f"LAMBADA · step {step:,}",
            "EleutherAI 公開 zero-shot 紀錄。相同評估版本與步數，未重跑權重。"
            "缺少同設定的 1B 評測。","PPL","min",3,"官方紀錄","scaling/README.md",
            [entry("Pythia "+r["size"].upper(),r["ppl"],"scaling/pythia.json",
                   f'作者報告的 PPL 標準誤 {r["ppl_se"]:.3f}。',evidence=EXTERNAL)
             for r in logs["rows"] if r["step"]==step])
