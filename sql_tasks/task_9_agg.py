import sqlite3

def get_popular_skus():
    conn = sqlite3.connect('parts_avatar.db')
    cursor = conn.cursor()
    
    # Task: Return SKUs where the SUM of quantity across all orders is > 1.
    query = """
    SELECT DISTINCT oi.sku
    FROM Order_Items oi
    GROUP BY oi.order_id
    HAVING SUM(oi.quantity) > 1
    """
    
    cursor.execute(query)
    return cursor.fetchall()

print(get_popular_skus())