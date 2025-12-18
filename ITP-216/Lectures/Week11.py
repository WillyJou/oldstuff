'''
databases and SQL
query: reading from a database
mutation: writing to a database

SQL: Structured Query Language
Create, Read, Update, Delete (CRUD)

SQL syntax
CREATE, SELECT/SELECT COUNT(*), UPDATE, DELETE
SET
FROM, WHERE


Grave Accents: ` (not an apostrophe, it's under the tilde key)
if you ever use an attribute with a space in its name, it needs to be surrounded by grave
accents

import sqlite3 as sl

for every function interacting with db you should open and close the connection (like how you open/close files)

Checklist for functions dealing with databases(the order matters):
1. connect
2. get a cursor
3. execute 1 or more statements
4. process data
5. commit changes
6. close connection
7. return

SQL Types:
INTEGER = integer
NVARCHAR = string
NUMERIC = float


'''
