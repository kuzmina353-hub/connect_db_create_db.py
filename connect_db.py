# для роботи з PostgresSQL
import psycopg

#Підключення
conn = psycopg.connect(
    dbname="postgres",
    user="postgres",
    password="postgres",
)
#виконання SQL запиту та отримання результату
cursor = conn.cursor()
cursor.execute("SELECT version();")
db_version = cursor.fetchone()
print(db_version)
cursor.close()
conn.close()