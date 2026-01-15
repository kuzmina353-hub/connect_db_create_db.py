import psycopg

host = "localhost"
port = "5432"
user = "postgres"
password = "postgres"


with psycopg.connect(
    dbname="postgres",
    user="postgres",
    password="postgres",
    host="localhost",
    port="5432",
    autocommit=True
) as conn:
    with conn.cursor() as cur:
        try:
            cur.execute("""
                CREATE DATABASE online_cinema
                ENCODING 'UTF8'
                TEMPLATE template0
            """)
            print("Database created successfully")
        except psycopg.errors.DuplicateDatabase:
            print("Database already exists")



with psycopg.connect(
    dbname="online_cinema",
    user="postgres",
    password="postgres",
    host="localhost",
    port="5432"
) as conn:
    with conn.cursor() as cur:
        cur.execute("""
            CREATE TABLE IF NOT EXISTS movies (
                id SERIAL PRIMARY KEY,
                title VARCHAR(50) NOT NULL,
                genre VARCHAR(50),
                release_year INTEGER,
                rating NUMERIC(3,1)
            );
        """)

print("The 'movies' table has been created")

with psycopg.connect(
    dbname="online_cinema",
    user="postgres",
    password="postgres",
    host="localhost",
    port="5432",
    autocommit=True
) as conn:
    with conn.cursor() as cur:
        cur.execute("""
            INSERT INTO movies (title, genre, release_year, rating)
            VALUES
            ('Eternal Sunshine of the Spotless Mind', 'Drama', 2004, 7.5),
            ('The Shawshank Redemption', 'Crime', 1994, 9.3),
            ('Before Sunrise', 'Romance', 1995, 8.1);
        """)

print("The 'movies' table has been edited")

with psycopg.connect(
    dbname="online_cinema",
    user="postgres",
    password="postgres",
    host="localhost",
    port="5432"
) as conn:
    with conn.cursor() as cur:
        cur.execute("SELECT * FROM movies;")
        print(cur.fetchall())