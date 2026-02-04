import pymysql
class mysql_connect:
    def __init__(self):
        self.db = pymysql.connect(
            host="10.0.53.2",
            user="root",
            password="huawei@123",
            database="ai_messages"
        )
        self.cursor = self.db.cursor()
    
    def get_messeages(self, user):
        messages = []
        sql = "SELECT * FROM messages where username='%s'" % (user)
        self.cursor.execute(sql)
        result = self.cursor.fetchall()
        for row in result:
            user = row[1]
            message = row[2]
            messages.append({"role": user, "message": message})
            print(f"用户: {user}, 消息: {message}")
        return messages
    
    def insert_message(self, user, message):
        sql = "INSERT INTO messages (username, message) VALUES ('%s', '%s')" % (user, message)
        try:
            self.cursor.execute(sql)
            self.db.commit()
            return "消息插入成功"
        except Exception as e:
            self.db.rollback()
            return f"消息插入失败: {e}"
            

# mysql_connect1 = mysql_connect()
# mysql_connect1.get_messeages()