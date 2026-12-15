#!/usr/bin/python
# -*- coding: utf-8 -*-

import sys
import mysql.connector

db = mysql.connector.connect(host = "127.0.0.1", user = "paula", passwd = "PauladeOro", db = "Base-de-datos")
sensor = sys.argv[1]
valor = sys.argv[2]
cursor=db.cursor(buffered=True)
try:
	cursor.execute ("""INSERT INTO sensor(nombre, num) values(%s, %s)""", (sensor, str(valor)))
except:
	print ('Error al escribir en la base de datos')
db.commit()
cursor.close()
db.close()

