import mysql.connector

def get_connection():
    return mysql.connector.connect(
        host="localhost",        # or MySQL server IP
        user="root",             # your MySQL username
        password="12345678",
        database="tracker" # your schema name
    )



# import snowflake.connector

# def get_connection():
#     return snowflake.connector.connect(
#         user="YOUR_USERNAME",
#         password="YOUR_PASSWORD",
#         account="YOUR_ACCOUNT",   # ex: xy12345.ap-south-1
#         warehouse="COMPUTE_WH",
#         database="HABIT_TRACKER",
#         schema="APP"
#     )