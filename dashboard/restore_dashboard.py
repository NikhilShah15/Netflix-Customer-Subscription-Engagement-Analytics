from pathlib import Path
import base64

parts_dir = Path(__file__).parent / "transfer"
part_names = [
    "Netflix-Dashboard.pbix.base64.part1",
    "Netflix-Dashboard.pbix.base64.part2",
    "Netflix-Dashboard.pbix.base64.part3",
]

encoded = "".join((parts_dir / name).read_text(encoding="utf-8") for name in part_names)
output = Path(__file__).parent / "Netflix-Dashboard.pbix"
output.write_bytes(base64.b64decode(encoded))
print(f"Restored: {output} ({output.stat().st_size:,} bytes)")
