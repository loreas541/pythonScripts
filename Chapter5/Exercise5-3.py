import os
from docx import Document
from docx.shared import Cm
import re

doc = Document()
path = os.getcwd() + "/fastqc"

subdirs = os.listdir(path)
print(path)
print(subdirs)

for dir in subdirs:    
    if not re.search("html", dir):
        doc.add_heading(f"Sample: {dir}", 1)
        doc.add_heading("Summary", 5)
        fastqc_data = path + "/" + dir + "/fastqc_data.txt"
        with open(fastqc_data, "r") as f1:
            for line in f1:
                if re.search("Total Sequences", line):
                    amount = line.split("\t")[1]
                    print(f"Total Sequences: {amount}")
                    doc.add_paragraph(f"Total Sequences: {amount}")
                    break
        summary = path + "/" + dir + "/summary.txt"
        with open(summary, "r") as f2:
                    for line in f2:
                        if re.search("Basic Statistics|Per base sequence quality", line):
                            parts = line.split("\t")                            
                            print(f"{parts[1]}: {parts[0]}")
                            doc.add_paragraph(f"{parts[1]}: {parts[0]}")
        img_path = path + "/" + dir + "/Images/" + "per_base_quality.png"
        doc.add_picture(img_path, width = Cm(16))
        doc.add_page_break()

doc.save("Execise5-3.docx")
    




