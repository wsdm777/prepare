import pymysql


def get_db():
    return pymysql.connect(
        user="root",
        host="localhost",
        database="prepare",
        autocommit=True,
        cursorclass=pymysql.cursors.DictCursor,
    )
