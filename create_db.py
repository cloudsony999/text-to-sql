import sqlite3 as sq

con=sq.connect("madhu.db")

#CREATE A TABLE

cursor=con.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS grades(
               id int primary key,
               name text,
               subject text,
               score int,
               grade text)
""")


#INSERT SOME DUMMY DATA

data=[
    (1,'madhu','maths',95,'A'),
    (2,'ahana','maths',85,'A'),
    (3,'Tom','history',65,'B'),
    (4,'Rahul','geo',75,'B'),
    (5,'Amitava','drawing',52,'C'),
    (6,'Sankha','maths',65,'B'),
    (7,'Binit','geo',92,'A')
]


cursor.executemany('insert into grades values(?,?,?,?,?) ',data)


con.commit()

con.close()

print('-------------DB READY WITH DATA-----------------------')

