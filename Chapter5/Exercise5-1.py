import re
import csv

line_count = 0
with open("/home/guest/PythonScripts/ExampleCode/Chapter5/129P2_100000lines.vcf") as f:
    lines = f.read().splitlines()

for line in lines:
    if re.search(r"^#[A-Za-z0-9]", line):   
        header_line = line_count     
        print(line_count, line)        
    line_count += 1

indel_list = []
consequence = []
matching_lines = set()
for i in range(header_line+1, 100000):
    line = lines[i]
    parts = line.split("\t")
    indel_list.append([parts[0], parts[1]])

    element = []
    addToCons = False
    if re.search("stop_gained", parts[7]):
        element.append("stop_gained")
        matching_lines.add(i)
        addToCons = True
    if re.search("frameshift", parts[7]):
        element.append("frameshift")
        matching_lines.add(i)
        addToCons = True
    if addToCons:
        combined = ",".join(element)
        consequence.append(combined)


""" for match in matching_lines:
    parts = lines[match].split("\t")
    print(parts[0], parts[1], parts[4], parts[5], parts[7], parts[8])
print(matching_lines)
 """

with open("Exercise5-1-result.csv", mode = "w") as outfile:
    outwriter = csv.writer(outfile, delimiter = ",", quotechar='"')
    count = 0
    for match in matching_lines:
        parts = lines[match].split("\t")
        column = [parts[0], parts[1], parts[3], parts[4], consequence[count]]
        outwriter.writerow(column)
        count += 1
print(matching_lines)