from conniction import get_connection

def type_exists(type_id):
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("SELECT 1 FROM car_type WHERE id = %s", (type_id,))
    exists = cur.fetchone()
    cur.close()
    conn.close()
    return exists is not None


def add_car(type_id, name, year, price):
    if not type_exists(type_id):
        print("Bunday mashina turi  mavjud emas")
        return

    conn = get_connection()
    cur = conn.cursor()

    cur.execute("""
        INSERT INTO car_list (type_id, name, year, price)
        VALUES (%s, %s, %s, %s)
    """, (type_id, name, year, price))

    conn.commit()
    print("Mashina muvaffaqiyatli qo‘shildi")

    cur.close()
    conn.close()
# add_car(2, 'Malibu 1', 2007, 5000)
# add_car(3, 'Captiva 5', 2025, 50000)
# add_car(4, 'Malibu 2', 2023, 20000)
# add_car(5, 'Equinox', 2022, 24000)
# add_car(6, 'Nexia 3', 2018, 20000)




def add_customer(full_name, phone):
    connect = get_connection()
    cursor = connect.cursor()
    cursor.execute("""
        INSERT INTO customers (full_name, phone)
        VALUES (%s, %s)
    """, (full_name, phone))
    connect.commit()
    print("Customer add")
# add_customer('Azamjon',+998330061705)


def get_all_cars():
    connect = get_connection()
    cursor = connect.cursor()
    cursor.execute("""
        SELECT id, name, year, price, is_sold
        FROM car_list
        ORDER BY id
    """)
    cars = cursor.fetchall()

    if not cars:
        print("Mashinalar yo‘q")
        return

    for car in cars:
        print(car)

# get_all_cars()


def update_car_price(car_id, new_price):
    connect = get_connection()
    cursor = connect.cursor()
    cursor.execute("""
        UPDATE car_list
        SET price = %s
        WHERE id = %s
        """, (new_price, car_id))
    connect.commit()
    if cursor.rowcount == 0:
        print("Bunday ID bilan mashina topilmadi")
    else:
        print("Mashina narxi muvaffaqiyatli o‘zgartirildi")

# update_car_price()



def delete_car(del_id):
    connection = get_connection()
    cursor = connection.cursor()
    cursor.execute(
        "DELETE FROM car_list WHERE id = %s",
        (del_id,)
    )
    connection.commit()

    if cursor.rowcount == 0:
        print("Bunday ID topilmadi")
    else:
        print(f"{del_id} o‘chirildi")

# delete_car(2)



def search_cars(name=None, min_price=None, max_price=None):
    connection = get_connection()
    cursor = connection.cursor()

    conditions = []
    params = []

    if name:
        conditions.append("name ILIKE %s")
        params.append(f"%{name}%")

    if min_price is not None and max_price is not None:
        if min_price > max_price:
            print("Minimum narx maximumdan katta bo‘lishi mumkin emas")
            return
        conditions.append("price BETWEEN %s AND %s")
        params.extend([min_price, max_price])

    if not conditions:
        print("bitta qidiruv sharti kiriting")
        return

    query = """
        SELECT id, name, price
        FROM car_list
        WHERE is_sold = false
        AND """ + " AND ".join(conditions)

    cursor.execute(query, params)
    cars = cursor.fetchall()

    if not cars:
        print("Mos mashina topilmadi")
    else:
        for car in cars:
            print(car)

    cursor.close()
    connection.close()



def show_car_types():
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("SELECT id, type_name FROM car_type")
    for row in cur.fetchall():
        print(row)
    cur.close()
    conn.close()

# show_car_types()




def get_sales_view():
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("SELECT * FROM sales_view")
    columns = [desc[0] for desc in cur.description]
    sales = [dict(zip(columns, row)) for row in cur.fetchall()]
    cur.close()
    conn.close()
    return sales

for sale in get_sales_view():
    print(sale)


# get_sales_view()