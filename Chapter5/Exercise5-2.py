import os
import re
import humanfriendly
from openpyxl import Workbook

wb = Workbook()
ws = wb.active
ws.append(["sample_id", "filesize"])

path = os.getcwd()
path_htseq = path + "/exercise-5-2-htseqcount/"
files = os.listdir(path_htseq)
for file in files: 
    if re.search("SRR", file):
        sample_id = file.split("_")[1]
        path2file = path_htseq + file
        bytesize = os.path.getsize(path2file)
        hsize = humanfriendly.format_size(bytesize, binary = True)
        print(f"Sample ID: {sample_id}\tSize: {hsize}")
        ws.append([sample_id, hsize])

wb.save("Exercise5-2.xlsx")






