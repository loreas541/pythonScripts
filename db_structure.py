import gzip
import re

file = "homo_sapiens_core_108_38.sql.gz"
with gzip.open(file, "rt", encoding="utf-8") as f:
    for line in f:
        table = re.match(r"\s*CREATE TABLE `(\w+)`", line)
        column = re.match(r"\s*`(\w+)`\s+(\S+)", line)

        if table:
            print(f"\n{table.group(1)}")
        elif column:
            print(f"    {column.group(1)}  ({column.group(2).rstrip(',')})")