import sqlite3

def get_customer_spend():
    conn = sqlite3.connect('parts_avatar.db')
    cursor = conn.cursor()
    
    # Task: Join Customers, Orders, and Order_Items to calculate 
    # total spend (price * quantity) per Customer Name.
    query = """
    SELECT c.name, SUM(oi.price * oi.quantity) AS total_spend
    FROM Customers c
    JOIN Orders o ON o.customer_id = c.customer_id
    JOIN Order_Items oi ON oi.order_id = o.order_id
    GROUP BY c.name
    """
    
    cursor.execute(query)
    results = cursor.fetchall()
    conn.close()
    return results

print(get_customer_spend())