import MySQLdb as my
import time
import sqlite3

def getTime():
    timetuple = time.localtime(time.time())
    return str(timetuple.tm_hour) + "h" + str(timetuple.tm_min)

print("\nReading Ensembl transcript data...")
start_time = getTime()

db = my.connect(host="ensembldb.ensembl.org", user = "anonymous", passwd = "", db="homo_sapiens_core_108_38")
cur = db.cursor()

query = "SELECT transcript.transcript_id, transcript.gene_id, transcript.stable_id, gene.description, \
    gene.stable_id FROM transcript LEFT JOIN gene ON transcript.gene_id = gene.gene_id LIMIT 100"

rows1 = cur.execute(query)
result100 = cur.fetchall()
for row in result100:
    print(f"{row[2]} --> {row[4]} = {row[3]}")
db.close()

stop_time = getTime()
print(f"Started at {start_time}\nReady at {stop_time}")

"""
-------------------------------------------------------
WRITE RESULT WITH WHOLE DATABASE TO A NEW SQL DATABASE
-------------------------------------------------------
"""
conn_lite = sqlite3.connect("ensembl.db")
clite = conn_lite.cursor()

#uncomment next line to be able to run the script after the first time
#clite.execute('''DROP TABLE enst''')

clite.execute('''CREATE TABLE IF NOT EXISTS enst
(enst_id INTEGER PRIMARY KEY, enst VARCHAR, ensg VARCHAR, description VARCHAR)''')

print("\nReading Ensembl transcript data...")
start_time = getTime()
db2 = my.connect(host="ensembldb.ensembl.org", user = "anonymous", passwd = "", db="homo_sapiens_core_108_38")
cur2 = db2.cursor()
query = "SELECT transcript.transcript_id, transcript.gene_id, transcript.stable_id, gene.description, \
    gene.stable_id FROM transcript LEFT JOIN gene ON transcript.gene_id = gene.gene_id"
rows2 = cur2.execute(query)
result = cur2.fetchall()
c = 1
for row in result:
    if (c % 500 == 0):
        print(f"{row[2]} --> {row[4]} = {row[3]}")
    c = c + 1
    try: 
        clite.execute('''INSERT INTO enst VALUES(?,?,?,?)''', (c, row[2], row[4], row[3]))
    except sqlite3.IntegrityError:
        print("\nIntegrityError! Maybe record already exists?")
conn_lite.commit()

print(f"\nEnsembl hg38 transcript table: {rows2} ENST records")

print("\nOne search query sqlite on ensembl.db:")
ensg_input = input("What Ensembl gene do you want to search for? ")
keyword = (ensg_input,)
ensembl_enst = clite.execute('SELECT * FROM enst WHERE ensg=?', keyword)
print("Result: ")
print(clite.fetchone())

clite.execute('SELECT COUNT(*) as rowcount FROM enst')
enst_rows = clite.fetchone()
print(f"Total rows in enst table of ensembl.db: {enst_rows[0]}")
db2.close()
conn_lite.close()

stop_time = getTime()
print(f"Started at {start_time}\nReady at {stop_time}")