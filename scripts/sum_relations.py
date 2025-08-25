import os
import json
import threading
current_file_path = os.path.abspath(__file__)
current_dir = os.path.dirname(current_file_path)
parent_dir = os.path.dirname(current_dir)

# 计算准确率、召回率与f1
# 数据集
dataset = 'harry'
path = "result/result_"+dataset+"/"
# 真实值
truedata = json.load(open(os.path.join(parent_dir, path+"result_end.json"), "r", encoding="utf-8"))


# 计算函数
def count(name):
    tp = 0
    true = []
    data = json.load(open(os.path.join(parent_dir, path+name+".json"), "r", encoding="utf-8"))
    for d in data["relations"]:
        if d in truedata["relations"] and not d in true:
            tp += 1
            true.append(d.copy())
        else :
            a = {
                "relationtype": d["relationtype"],
                "sourceentity": d["targetentity"],
                "targetentity": d["sourceentity"]
            }
            if a in truedata["relations"] and a not in true:
                tp += 1
                true.append(a.copy())
    pre = tp / len(data["relations"]) if data["relations"] else 0
    recall = tp / len(truedata["relations"]) if truedata["relations"] else 0
    f1 = 2 * pre * recall / (pre + recall) if (pre + recall) else 0
    print(f"{name} Precision: {pre * 100:.2f}, Recall: {recall * 100:.2f}, F1-Score: {f1 * 100:.2f}, TP: {tp}, FP: {len(data['relations']) - tp}, FN: {len(truedata['relations']) - tp}")

# 所有的文件
name_ary = [
    "result_end",
    "result_glm_brief", 
    "result_glm_detail",
    "result_glm_ft_brief",
    "result_glm_ft_detail",
    "result_gpt_self_corrected_subgraph",
    "result_gpt_self_corrected",
    "result_gpt",
    "result_llama_brief",
    "result_llama_detail",
    "result_llama_ft_brief", 
    "result_llama_ft_detail",
    "result"
]
# 计算
for name in name_ary:
    count(name)