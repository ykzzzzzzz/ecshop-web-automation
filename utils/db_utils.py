import pymysql
from ecshop_project.config import DB_HOST, DB_PORT, DB_USER, DB_PASSWORD, DB_NAME, DB_CHARSET


class DBUtils:

    @staticmethod
    def query_one(sql, params=None):
        conn = pymysql.connect(
            host=DB_HOST,
            port=DB_PORT,
            user=DB_USER,
            password=DB_PASSWORD,
            database=DB_NAME,
            charset=DB_CHARSET,
            cursorclass=pymysql.cursors.DictCursor
        )

        try:
            with conn.cursor() as cursor:
                cursor.execute(sql, params)
                return cursor.fetchone()
        finally:
            conn.close()

    @staticmethod
    def get_user_by_mobile(self, phone):
        sql = """
            SELECT user_id, user_name, email, mobile_phone
            FROM ecs_users
            WHERE mobile_phone = %s
        """
        return self.query_one(sql, (phone,))

    @staticmethod
    def get_user_by_register_info(user_name, email, mobile_phone):
        sql = """
        SELECT user_id, user_name, email, mobile_phone
        FROM ecs_users
        WHERE user_name = %s
        AND email = %s
        AND mobile_phone = %s
        """
        return DBUtils.query_one(sql, (user_name, email, mobile_phone))

    @staticmethod
    def get_cart_max_rec_id():
        sql = "SELECT MAX(rec_id) AS max_rec_id FROM ecs_cart"
        return DBUtils.query_one(sql)

    @staticmethod
    def get_new_cart_goods_after_rec_id(goods_name, max_rec_id_before):
        sql = """
        SELECT rec_id, session_id,goods_id,goods_name,goods_number 
        FROM ecs_cart 
        Where rec_id >cd %s and goods_name = %s
        limit 1
        """
        return DBUtils.query_one(sql, (max_rec_id_before, goods_name))
if __name__ == "__main__":
    sql = "SELECT user_id, user_name, email, mobile_phone FROM ecs_users WHERE mobile_phone = %s"
    result = DBUtils.query_one(sql, ("19056476276",))
    print(result)