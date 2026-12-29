import MySQLdb as my

print("Working on the hg19 database: ")
db19 = my.connect(host="genome-euro-mysql.soe.ucsc.edu", user = "genomep", passwd = "password", db ="hg19")
cur19 = db19.cursor()
mRNA_hg19 = cur19.execute("""SELECT * FROM ncbiRefSeq WHERE name LIKE 'NM_%'""")
#just printing the object itself will print the amount of rows
print(f"Total mRNA transcripts ncbiRefSeq: {mRNA_hg19}")
db19.close()

print("Working on the hg38 database: ")
db38 = my.connect(host="genome-euro-mysql.soe.ucsc.edu", user = "genomep", passwd = "password", db ="hg38")
cur38 = db38.cursor()
mRNA_hg38 = cur38.execute("""SELECT * FROM ncbiRefSeq WHERE name LIKE 'NM_%'""")
#just printing the object itself will print the amount of rows
print(f"Total mRNA transcripts ncbiRefSeq: {mRNA_hg38}")
db38.close()

print(f"Difference: {mRNA_hg38-mRNA_hg19} transcripts")