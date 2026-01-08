import json
import argparse

def convert(src_path, dst_path):
    results = []

    with open(src_path, "r", encoding="utf-8") as f:
        for line_num, line in enumerate(f, 1):
            line = line.strip()
            if not line:
                continue

            try:
                obj = json.loads(line)
            except json.JSONDecodeError:
                raise ValueError(f"第 {line_num} 行不是合法 JSON")

            new_obj = {
                "instruction": obj.get("instruction", "").strip(),
                "input": "",
                "output": obj.get("output", "").strip()
            }
            results.append(new_obj)

    with open(dst_path, "w", encoding="utf-8") as f:
        json.dump(results, f, ensure_ascii=False, indent=2)

    print(f"✅ 转换完成，共 {len(results)} 条数据")
    print(f"📄 输出文件：{dst_path}")

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--src", default="/home/extra_home/lc/json_extract_lora/data/train.jsonl", help="原始 jsonl 文件路径")
    parser.add_argument("--dst", default="/home/extra_home/lc/json_extract_lora/data/adgen.json", help="输出文件路径")

    args = parser.parse_args()
    convert(args.src, args.dst)
