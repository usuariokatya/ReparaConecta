# Uso PyMySQL para conectar con MariaDB porque en Mac no hace falta instalar nada más.
# Django pide mysqlclient 2.2.1 o superior, por eso le cambio el número de versión.
import pymysql

pymysql.version_info = (2, 2, 1, "final", 0)
pymysql.install_as_MySQLdb()
