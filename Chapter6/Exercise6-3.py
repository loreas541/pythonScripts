import MySQLdb as my
import sqlite3
acc_no = input("Enter accession no.: ")

print(f"\nSearching for SNPs for you accession number: \n{acc_no}")

#Make connection with USCS
db38 = my.connect(host="genome-euro-mysql.soe.ucsc.edu", user = "genomep", passwd = "password", db ="hg38")
#Make the cursor
cur38 = db38.cursor()

query = f"SELECT * FROM snp151CodingDbSnp WHERE transcript = '{acc_no}'"
count = cur38.execute(query)  #get the amount of hits
rows38 = cur38.fetchall() #get the hits themselves

print(f"Total SNPs found for {acc_no}: {count}")

#make connection to database we want to write to
snp_conn = sqlite3.connect("snps.db")
snp_cur = snp_conn.cursor()

#initiate the table
snp_cur.execute(f'''CREATE TABLE IF NOT EXISTS "{acc_no}"
(snp_id INTEGER PRIMARY KEY, snp VARCHAR, position VARCHAR)''')

c = 1 
for row in rows38:
    position = f"{row[1]}:{row[2]}-{row[3]}"
    try:
        snp_cur.execute(f'''INSERT INTO {acc_no} VALUES(?,?,?)''', (c, row[4], position))
    except sqlite3.IntegrityError:
        print("\nIntegrityError! Maybe record already exists?")
    c += 1

snp_conn.commit()
snp_conn.close()
db38.close()
