import sqlite3
FILE = "data.txt"
DB = 'data.db'
types_table = {
    "int": int,
    "str": str,
    "float": float,
    "boolean": lambda x: x.lower() == "true",
    "real": float,
    "integer": int,
    "bool": lambda x: x.lower() == 'true',
    "varchar": str,
    "text": str,

}
conn = sqlite3.connect(DB)
cur = conn.cursor()
#cur.execute("""
   # create table if not exists test(
    #    id integer primary key autoincrement,
    #    test int, 
    #    test2 str,
      #  test3 bool
   # )
   # """)
def get_metadata_of_table(table:str) -> str:
    cur.execute("""
        select sql from sqlite_schema where tbl_name = ?;
    """, (table,))
    return cur.fetchone()[0]

def get_types_from_metadata(data:str) -> list:
    lines = data.splitlines()
    #remove first and last element (and the id)
    lines = lines[2:-1]
    types = []
    for line in lines:
        #for now, assume the type is always last
        clean_line = line.strip(" ,").split()[1].split("(")[0].lower()
        types.append(clean_line)
    return types

def prep_columns_from_file(file:str, type_reference:list) -> list:
    f = open(file, "r")
    lines = f.readlines()
    final = []
    for line in lines:
        #assume an id
        to_append = [None]
        tokens = line.split()
        for i, token in enumerate(tokens):
            datatype = type_reference[i]
            #apply type conversion funciton
            to_append.append(types_table[datatype](token) if not token == "-" else None)
        final.append(tuple(to_append))
    return final

def insert_data(table:str, data:list):
    placeholders = ", ".join(["?"] * len(data[0]))
    cur.executemany(f"""
        insert into {table} values ({placeholders})
    """, data)
    conn.commit()

def text_to_sql(file:str, table:str):
    metadata = get_metadata_of_table(table)
    types = get_types_from_metadata(metadata)
    data = prep_columns_from_file(file, types)
    insert_data(table, data)
    print("ur hampster vomited bro dw tho the sql worked")

#cur.execute("drop table test")
conn.commit()
#text_to_sql(FILE, "test")
#print(cur.execute("select * from test").fetchall())
conn.close()
