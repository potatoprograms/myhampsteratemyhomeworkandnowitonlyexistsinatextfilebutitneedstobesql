import sqlite3
FILE = "data.txt"
DB = 'data.db'
types_table = {
    "int": int,
    "str": str,
    "float": float,
    "boolean": lambda x: x.lower() == "true"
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
    cur.execute("""
        select sql from sqlite_schema where tbl_name = ?;
    """, (table,))
    return cur.fetchone()[0]

print(get_metadata_of_table("test"))

def get_types_from_metadata(data:str) -> list:
    lines = data.splitlines()
    #remove first and last element 
    lines = lines[1:-1]
    types = []
    for line in lines:
        #for now, assume the type is always last
        clean_line = line.strip(" ,").split(" ")[0].lower()
        types.append(clean_line)
    return types

def prep_columns_from_file(file:str, type_reference:list) -> list:
    f = open(file, "r"):
    lines = f.readlines()
    final = []
    for line in lines:
        #assume an id
        to_append = [None]
        tokens = line.split(" ")
        for i, token in enumerate(tokens):
            datatype = type_reference[i]
            #apply type conversion funciton
            to_append.append(types_table[datatype](token))
        final.append(tuple(to_append))
    return final

    
#cur.execute("drop table test")
conn.close()