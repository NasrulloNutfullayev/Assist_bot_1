import sqlite3
import json

class Database():
    def __init__(self, db_path = "utils/db_api/main.db"):
        self.path = db_path
        self.connect = sqlite3.connect(self.path)
        self.cursor = self.connect.cursor()
        self.important_piece()
        self.important_to_create_tables()
        self.important_to_create_answers()

    def important_to_create_tables(self):
        sql = """CREATE TABLE IF NOT EXISTS Tables(
        id INTEGER PRIMARY KEY,
        user_id INTEGER,
        table_name TEXT,
        table_head TEXT,
        questions TEXT,
        created_at TEXT);"""
        self.cursor.execute(sql)
        self.connect.commit()

    def important_to_create_answers(self):
        sql = """CREATE TABLE IF NOT EXISTS Answers(
        id INTEGER PRIMARY KEY,
        user_id INTEGER,
        table_id INTEGER,
        answers TEXT,
        created_at TEXT,
        FOREIGN KEY (table_id) REFERENCES Tables(id));"""
        self.cursor.execute(sql)
        self.connect.commit()

    def important_piece(self):
        sql = """CREATE TABLE IF NOT EXISTS users(
        id INTEGER PRIMARY KEY,
        user_id TEXT,
        vaqt TEXT);"""
        self.cursor.execute(sql)
        self.connect.commit()

    def add_user(self, user_id):
        sql = """INSERT INTO users(user_id, vaqt) VALUES(?,?);"""
        from datetime import datetime
        self.cursor.execute(sql, (user_id, datetime.now()))
        self.connect.commit()

    def bormi(self, user_id):
        sql = """SELECT * FROM users WHERE user_id = ?"""
        self.cursor.execute(sql, (user_id,))
        return self.cursor.fetchall()
    
    def insert_table(self, user_id, nomi, ustun, savollar):
        ustun = json.dumps(ustun)
        savollar = json.dumps(savollar)
        from datetime import datetime
        now = datetime.now()
        sql = """INSERT INTO Tables(user_id, table_name, table_head, questions, created_at) VALUES(?,?,?,?,?)"""
        self.cursor.execute(sql, (user_id, nomi, ustun, savollar, now))
        self.connect.commit()

    def get_all(self, user_id):
        sql = """SELECT * FROM Tables WHERE user_id=?;"""
        self.cursor.execute(sql,(user_id,))
        return self.cursor.fetchall()
    
    def get_table(self, table_id):
        sql = """SELECT * FROM Tables WHERE id=?;"""
        self.cursor.execute(sql, (table_id,))
        return self.cursor.fetchall()
    
    def write_answers(self, user_id, table_id, answers):
        from datetime import datetime
        now = datetime.now()
        sql = """INSERT INTO Answers(user_id, table_id, answers, created_at) VALUES(?,?,?,?);"""
        self.cursor.execute(sql, (user_id, table_id, json.dumps(answers), now))
        self.connect.commit()
    
    def delete_table(self, table_id):
        sql = """DELETE FROM Tables WHERE id=?;"""
        self.cursor.execute(sql, (table_id,))
        self.connect.commit()

    def get_answerr(self, table_id):
        sql = """SELECT * FROM Answers WHERE table_id = ?"""
        self.cursor.execute(sql, (table_id,))
        return self.cursor.fetchall()
    