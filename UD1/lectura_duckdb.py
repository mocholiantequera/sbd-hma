import duckdb
import time
inicio = time.perf_counter()

con = duckdb.connect() # base de datos en memoria
# Consultar un CSV directamente, sin importarlo antes
con.sql("""
    SELECT order_status, count(*) AS pedidos
    FROM 'datos/retail_db_orders.csv'
 GROUP BY order_status
 ORDER BY pedidos DESC
""").show()
# Pasar el resultado a un DataFrame de pandas
df = con.sql("SELECT * FROM 'datos/retail_db_customers.csv' LIMIT 5").df()
print(df)

con.sql("""
    SELECT order_item_order_id,
           SUM(order_item_quantity) AS total_unidades,
           COUNT(*)                 AS lineas
    FROM 'datos/retail_db_order_items.csv'
    GROUP BY order_item_order_id
    ORDER BY total_unidades DESC
""").show()


df = con.sql("SELECT * FROM 'datos/retail_db_order_items.csv'").df()
print(df)

print(f"duckdb: {time.perf_counter() - inicio:.3f} s")

print (duckdb.__version__)
