import re
import csv

""" 
Part 1 + 2
""" 
line_count = 0
with open("129P2_OlaHsd.mgp.v5.indels.dbSNP142.normed.vcf") as f:
    lines = f.read().splitlines()

for line in lines:
    if re.search(r"^#[A-Za-z0-9]", line):   
        header_line = line_count     
        parts = line.split("\t")
        header = [parts[0], parts[1], parts[3], parts[4], parts[7]]
        print(line_count, line)        
    line_count += 1

"""
Part 3
"""
count = 0
for line in lines:
    if line.startswith("#"):
        continue
    parts = line.split("\t")
    info = parts[7]
    count += 1
    if re.search("stop_gained|frameshift", info):
        print(count)

"""
Part 4
"""
with open("Exercise5-1-result.csv", mode = "w") as outfile:
    outwriter = csv.writer(outfile, delimiter = ",", quotechar='"')
    outwriter.writerow(header)
    count = 0
    for line in lines:
        if line.startswith("#"):
            continue
        parts = line.split("\t")
        info = parts[7]
        consequence = []
        add = False
        if re.search("stop_gained", info):
            consequence.append("stop_gained")
            add = True
        if re.search("frameshift", info):
            consequence.append("frameshift")
            add = True
        cons = ",".join(consequence)
        if add:
            outwriter.writerow([parts[0],parts[1],parts[3],parts[4],cons])

