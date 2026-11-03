import time
import duckdb

inicio = time.perf_counter()

con = duckdb.connect()

consulta = con.sql("""
    SELECT COUNT (order_item_subtotal)
    FROM 'datos/retail_db_order_items.csv'
    WHERE order_item_subtotal > 100
""").fetchall()[0][0]
print ("La cantidad es de: ", consulta)

print(f"Tiempo que tarda: {time.perf_counter() - inicio:.3f} s")