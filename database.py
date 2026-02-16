# database.py
import sqlite3
import datetime

class Database:
    def __init__(self, db_path="bot_database.db"):
        self.connection = sqlite3.connect(db_path)
        self.cursor = self.connection.cursor()
        self.create_tables()
    
    def create_tables(self):
        # Foydalanuvchilar jadvali
        self.cursor.execute("""
            CREATE TABLE IF NOT EXISTS users (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                telegram_id INTEGER UNIQUE,
                name TEXT,
                level TEXT DEFAULT 'beginner',
                current_week INTEGER DEFAULT 1,
                current_day INTEGER DEFAULT 1,
                total_score INTEGER DEFAULT 0,
                registered_date TEXT
            )
        """)
        
        # So'zlar jadvali
        self.cursor.execute("""
            CREATE TABLE IF NOT EXISTS words (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                word TEXT,
                translation TEXT,
                example TEXT,
                pronunciation TEXT,
                week INTEGER,
                day INTEGER
            )
        """)
        
        # Foydalanuvchi taraqqiyoti jadvali
        self.cursor.execute("""
            CREATE TABLE IF NOT EXISTS user_progress (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                user_id INTEGER,
                word_id INTEGER,
                learned BOOLEAN DEFAULT 0,
                test_score INTEGER DEFAULT 0,
                date TEXT,
                FOREIGN KEY (user_id) REFERENCES users (id),
                FOREIGN KEY (word_id) REFERENCES words (id)
            )
        """)
        
        # Test natijalari jadvali
        self.cursor.execute("""
            CREATE TABLE IF NOT EXISTS test_results (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                user_id INTEGER,
                week INTEGER,
                day INTEGER,
                score INTEGER,
                total INTEGER,
                date TEXT,
                FOREIGN KEY (user_id) REFERENCES users (id)
            )
        """)
        
        self.connection.commit()
    
    def add_user(self, telegram_id, name):
        today = str(datetime.date.today())
        try:
            self.cursor.execute("""
                INSERT INTO users (telegram_id, name, registered_date)
                VALUES (?, ?, ?)
            """, (telegram_id, name, today))
            self.connection.commit()
            return True
        except sqlite3.IntegrityError:
            return False  # User already exists
    
    def get_user(self, telegram_id):
        self.cursor.execute("SELECT * FROM users WHERE telegram_id=?", (telegram_id,))
        return self.cursor.fetchone()
    
    def update_user_progress(self, telegram_id, week, day):
        self.cursor.execute("""
            UPDATE users 
            SET current_week=?, current_day=? 
            WHERE telegram_id=?
        """, (week, day, telegram_id))
        self.connection.commit()
    
    def add_words(self, words_list):
        """words_list: list of tuples (word, translation, example, pronunciation, week, day)"""
        self.cursor.executemany("""
            INSERT INTO words (word, translation, example, pronunciation, week, day)
            VALUES (?, ?, ?, ?, ?, ?)
        """, words_list)
        self.connection.commit()
    
    def get_daily_words(self, week, day):
        self.cursor.execute("""
            SELECT * FROM words WHERE week=? AND day=?
        """, (week, day))
        return self.cursor.fetchall()
    
    def save_test_result(self, telegram_id, week, day, score, total):
        user = self.get_user(telegram_id)
        if user:
            today = str(datetime.date.today())
            self.cursor.execute("""
                INSERT INTO test_results (user_id, week, day, score, total, date)
                VALUES (?, ?, ?, ?, ?, ?)
            """, (user[0], week, day, score, total, today))
            
            # Update total score
            self.cursor.execute("""
                UPDATE users SET total_score = total_score + ? WHERE telegram_id=?
            """, (score, telegram_id))
            self.connection.commit()
    # database.py
import sqlite3
import datetime

class Database:
    def __init__(self, db_path="bot_database.db"):
        self.connection = sqlite3.connect(db_path)
        self.cursor = self.connection.cursor()
        self.create_tables()

    def create_tables(self):
        # Foydalanuvchilar jadvali
        self.cursor.execute("""
            CREATE TABLE IF NOT EXISTS users (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                telegram_id INTEGER UNIQUE,
                name TEXT,
                level TEXT DEFAULT 'beginner',
                current_week INTEGER DEFAULT 1,
                current_day INTEGER DEFAULT 1,
                total_score INTEGER DEFAULT 0,
                registered_date TEXT
            )
        """)

        # So'zlar jadvali
        self.cursor.execute("""
            CREATE TABLE IF NOT EXISTS words (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                word TEXT,
                translation TEXT,
                example TEXT,
                pronunciation TEXT,
                week INTEGER,
                day INTEGER
            )
        """)

        # Foydalanuvchi taraqqiyoti jadvali
        self.cursor.execute("""
            CREATE TABLE IF NOT EXISTS user_progress (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                user_id INTEGER,
                word_id INTEGER,
                learned BOOLEAN DEFAULT 0,
                date TEXT,
                FOREIGN KEY (user_id) REFERENCES users (id),
                FOREIGN KEY (word_id) REFERENCES words (id)
            )
        """)

        # Test natijalari jadvali
        self.cursor.execute("""
            CREATE TABLE IF NOT EXISTS test_results (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                user_id INTEGER,
                week INTEGER,
                day INTEGER,
                score INTEGER,
                total INTEGER,
                date TEXT,
                FOREIGN KEY (user_id) REFERENCES users (id)
            )
        """)

        self.connection.commit()

    def add_user(self, telegram_id, name):
        today = str(datetime.date.today())
        try:
            self.cursor.execute("""
                INSERT INTO users (telegram_id, name, registered_date)
                VALUES (?, ?, ?)
            """, (telegram_id, name, today))
            self.connection.commit()
            return True
        except sqlite3.IntegrityError:
            return False

    def get_user(self, telegram_id):
        self.cursor.execute("SELECT * FROM users WHERE telegram_id=?", (telegram_id,))
        return self.cursor.fetchone()

    def update_user_day(self, telegram_id, week, day):
        self.cursor.execute("""
            UPDATE users 
            SET current_week=?, current_day=? 
            WHERE telegram_id=?
        """, (week, day, telegram_id))
        self.connection.commit()

    def add_words(self, words_list):
        self.cursor.executemany("""
            INSERT INTO words (word, translation, example, pronunciation, week, day)
            VALUES (?, ?, ?, ?, ?, ?)
        """, words_list)
        self.connection.commit()

    def get_daily_words(self, week, day):
        self.cursor.execute("""
            SELECT * FROM words WHERE week=? AND day=?
        """, (week, day))
        return self.cursor.fetchall()

    def save_test_result(self, telegram_id, week, day, score, total):
        user = self.get_user(telegram_id)
        if user:
            today = str(datetime.date.today())
            self.cursor.execute("""
                INSERT INTO test_results (user_id, week, day, score, total, date)
                VALUES (?, ?, ?, ?, ?, ?)
            """, (user[0], week, day, score, total, today))
            # Umumiy ballni yangilash
            self.cursor.execute("""
                UPDATE users SET total_score = total_score + ? WHERE telegram_id=?
            """, (score, telegram_id))
            self.connection.commit()

    def get_user_stats(self, telegram_id):
        user = self.get_user(telegram_id)
        if not user:
            return None

        self.cursor.execute("""
            SELECT COUNT(*), AVG(score) FROM test_results WHERE user_id=?
        """, (user[0],))
        tests_count, avg_score = self.cursor.fetchone()

        return {
            'name': user[2],
            'level': user[3],
            'current_week': user[4],
            'current_day': user[5],
            'total_score': user[6],
            'tests_count': tests_count,
            'avg_score': round(avg_score) if avg_score else 0
        }
    def get_user_stats(self, telegram_id):
        user = self.get_user(telegram_id)
        if not user:
            return None
        
        self.cursor.execute("""
            SELECT COUNT(*), AVG(score) FROM test_results WHERE user_id=?
        """, (user[0],))
        tests_count, avg_score = self.cursor.fetchone()
        
        return {
            'name': user[2],
            'level': user[3],
            'current_week': user[4],
            'current_day': user[5],
            'total_score': user[6],
            'tests_count': tests_count,
            'avg_score': round(avg_score) if avg_score else 0
        }