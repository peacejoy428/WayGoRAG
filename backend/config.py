import psycopg2

def get_connection():
    return psycopg2.connect(
        dbname='WayGo_db', user='postgres', password='666', host='localhost', port='1234'
    )
