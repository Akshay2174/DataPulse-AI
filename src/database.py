
import os
import mysql.connector
from dotenv import load_dotenv

# Load environment variables from .env
load_dotenv()


def get_db_connection():

    connection = mysql.connector.connect(
        host=os.getenv("DB_HOST"),
        port=int(os.getenv("DB_PORT")),
        user=os.getenv("DB_USER"),
        password=os.getenv("DB_PASSWORD"),
        database=os.getenv("DB_NAME")
    )

    return connection


def insert_sales_data(df):

    connection = get_db_connection()
    cursor = connection.cursor()

    query = """
            INSERT INTO sales (
            order_id,
            order_date,
            product,
            category,
            quantity,
            price,
            region,
            total_amount
        )
        VALUES (%s, %s, %s, %s, %s, %s, %s, %s)
        ON DUPLICATE KEY UPDATE
            order_date = VALUES(order_date),
            product = VALUES(product),
            category = VALUES(category),
            quantity = VALUES(quantity),
            price = VALUES(price),
            region = VALUES(region),
            total_amount = VALUES(total_amount)
        """

    records = [
        tuple(row)
        for row in df[
            [
                "order_id",
                "order_date",
                "product",
                "category",
                "quantity",
                "price",
                "region",
                "total_amount"
            ]
        ].itertuples(index=False, name=None)
    ]

    cursor.executemany(query, records)

    connection.commit()

    cursor.close()
    connection.close()

    print(f"{len(records)} sales records inserted successfully!")
