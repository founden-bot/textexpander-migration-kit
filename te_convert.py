#!/usr/bin/env python3
"""
TextExpander CSV to Slashtype / Raycast JSON / Espanso YAML Converter (MIT / CC0).
Converts exported TextExpander CSV files (abbreviation, expansion, label) into clean
multi-launcher snippet libraries with optional leading-slash keyword safety.

Online zero-install version: https://slashtype.co/snippet-converter
Native Swift Mac text expander ($39 once or $240/yr flat Team): https://slashtype.co/textexpander-alternative
"""
import csv, json, sys, argparse

def convert(csv_path, prefix="/"):
    rows = []
    with open(csv_path, newline="", encoding="utf-8-sig") as f:
        reader = csv.reader(f)
        for i, row in enumerate(reader):
            if len(row) < 2:
                continue
            kw, body = row[0].strip(), row[1]
            label = row[2].strip() if len(row) > 2 else kw
            if i == 0 and kw.lower() in ("abbreviation", "keyword", "shortcut"):
                continue
            if prefix and kw and kw[0].isalnum():
                kw = prefix + kw
            rows.append({"keyword": kw, "text": body, "name": label})
    return rows

def main():
    p = argparse.ArgumentParser(description="Convert TextExpander CSV to Raycast JSON, Espanso YAML, or clean CSV")
    p.add_argument("input_csv", help="Path to exported TextExpander CSV")
    p.add_argument("--format", choices=["raycast", "espanso", "csv"], default="csv")
    p.add_argument("--prefix", default="/", help="Prefix to prepend to alphanumeric abbreviations (default: /)")
    args = p.parse_args()
    items = convert(args.input_csv, args.prefix)
    if args.format == "raycast":
        out = [{"name": x["name"], "keyword": x["keyword"], "text": x["text"]} for x in items]
        print(json.dumps(out, indent=2))
    elif args.format == "espanso":
        print("matches:")
        for x in items:
            escaped = x["text"].replace("\\", "\\\\").replace('"', '\"').replace("\n", "\\n")
            print(f'  - trigger: "{x["keyword"]}"')
            print(f'    replace: "{escaped}"')
    else:
        w = csv.writer(sys.stdout)
        w.writerow(["keyword", "text", "label"])
        for x in items:
            w.writerow([x["keyword"], x["text"], x["name"]])

if __name__ == "__main__":
    main()
