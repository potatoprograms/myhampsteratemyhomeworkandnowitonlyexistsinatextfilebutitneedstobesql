import sqlite3
FILE = "data.txt"
DB = 'data.db'
types_table = {
    "int": int,
    "str": str,
    "float": float,
    "boolean": lamba x: x.lower() == "true"
}
conn = sqlite3.connect(DB)
cur = conn.cursor()

cur.execute("""
    create table if not exists test(
        test int, 
        test2 str
    )
    """)
def get_metadata_of_table(table:str) -> str:
    cur.execute(f"""
        select sql from sqlite_schema where tbl_name = '{table}';
    """)
    return cur.fetchone()[0]

print(get_metadata_of_table("test"))

def get_types_from_metadata(data:str) -> list:
    lines = data.splitlines()
    #remove first and last element 
    lines = lines[1:-1]
    types = []
    for i, line in enumerate(lines):
        #for now, assume the type is always last
        clean_line = line.strip(" ,").split(" ")[0].lower()
        types.append(clean_line)
    return types


#cur.execute("drop table test")
conn.close()