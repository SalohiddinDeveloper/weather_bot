import pymysql


class Database:
    def __init__(self, db_name, db_password, db_user, db_port, db_host):
        self.db_name = db_name
        self.db_password = db_password
        self.db_user = db_user
        self.db_port = db_port
        self.db_host = db_host

    def connect(self):
        return pymysql.Connection(
            database=self.db_name,
            user=self.db_user,
            password=self.db_password,
            host=self.db_host,
            port=self.db_port,
            cursorclass=pymysql.cursors.DictCursor
        )

    def execute(self, sql: str, params: tuple = (), commit=False, fetchone=False, fetchall=False) -> dict | list:
        database = self.connect()
        cursor = database.cursor()

        cursor.execute(sql, params)
        data = None

        if fetchone:
            data = cursor.fetchone()

        elif fetchall:
            data = cursor.fetchall()

        if commit:
            database.commit()

        return data

    def create_users_table(self):
        sql = """
            CREATE TABLE IF NOT EXISTS users(
                id INT PRIMARY KEY AUTO_INCREMENT,
                telegram_id BIGINT NOT NULL UNIQUE,
                fullname VARCHAR(100),
                username VARCHAR(100)
            )
        """
        self.execute(sql)
    
    def create_cities_table(self):
        sql = """
            CREATE TABLE IF NOT EXISTS cities(
                id INT PRIMARY KEY AUTO_INCREMENT,
                owner INT NOT NULL,
                name VARCHAR(50) NOT NULL,

                CONSTRAINT owner_and_name_unique UNIQUE(owner, name)
            )
        """
        self.execute(sql)

    def get_user(self, telegram_id):
        sql = """
            SELECT * FROM users WHERE telegram_id = %s
        """
        return self.execute(sql, (telegram_id,), fetchone=True)

    def get_cities(self, telegram_id):
        user = self.get_user(telegram_id)
        user_id = user.get("id")

        sql = """
            SELECT name FROM cities
            WHERE owner = %s
        """
        return self.execute(sql, (user_id,), fetchall=True)

    def register_user(self, telegram_id, fullname, username):
        sql = """
            INSERT INTO users (telegram_id, fullname, username)
            VALUES (%s, %s, %s)
        """
        self.execute(sql, (telegram_id, fullname, username), commit=True)

    def register_city(self, telegram_id, city_name):
        user = self.get_user(telegram_id)
        user_id = user.get("id")
        
        sql = """
            INSERT INTO cities (owner, name) 
            VALUES (%s, %s)
        """
        self.execute(sql, (user_id, city_name), commit=True)

    def clear_user_cities(self, user_id):
        sql = """
            DELETE FROM cities WHERE owner = %s
        """
        self.execute(sql, (user_id,), commit=True)
