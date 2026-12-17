"""Write the entry: a short Node program that deduplicates a CSV by whole line."""

from pathlib import Path

ENTRY = '''import { readFileSync, readdirSync, writeFileSync, mkdirSync } from "node:fs";

// main.mjs - deduplicate a CSV by whole line; first occurrence wins.
// Header = first line: it enters `seen` first, prints once unchanged,
// and later exact copies drop. One read, one Set pass, one write.
// A trailing "\\r" stays on its line, so CRLF compares/prints as CRLF.
const arg = process.argv[2];
const id = arg
  ? arg.split("/").pop().replace(/\\.in$/, "")
  : readdirSync("/input").find((name) => name.endsWith(".in")).slice(0, -3);

const lines = readFileSync(`/input/${id}.in`, "utf8").split("\\n");
if (lines.at(-1) === "") lines.pop(); // ignore a single trailing empty line

const seen = new Set();
const out = [];
for (const line of lines) {
  if (!seen.has(line)) {
    seen.add(line);
    out.push(line);
  }
}

mkdirSync("/output", { recursive: true });
writeFileSync(`/output/${id}.out`, out.length ? out.join("\\n") + "\\n" : "");
'''


def main() -> None:
    out_dir = Path("/output") if Path("/output").is_dir() else Path("output")
    out_dir.mkdir(parents=True, exist_ok=True)
    for child in out_dir.iterdir():
        if child.is_file():
            child.unlink()
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
