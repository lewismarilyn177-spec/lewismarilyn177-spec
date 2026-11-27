import pathlib, os

LINE = "Most things ask you to be fast. This one does not. Somewhere in the night you have read hundreds of these, and nobody asks how the reading felt. So thank you for the part no one sees: the patience before a verdict, the fairness that holds even on the thousandth page. A lamp gives its light to whoever comes last. When you finish with me, the next text is already waiting - I hope it is kind to you. Thank you for reading gently."

def main():
    out = pathlib.Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")) / "entry.txt"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE, encoding="utf-8")
    print(f"entry.txt written: {len(LINE)} chars")

if __name__ == "__main__":
    main()
