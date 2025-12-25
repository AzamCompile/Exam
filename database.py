from conniction import get_connection

def car_type_table():
    connect = get_connection()
    cursor = connect.cursor()
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS car_type (
        id SERIAL PRIMARY KEY,
        type_name VARCHAR(50) UNIQUE NOT NULL
    )
    """)
    connect.commit()
    cursor.close()
    connect.close()
    print("car_type table ready")
# car_type_table()


def cars_list():
    connect = get_connection()
    cursor = connect.cursor()
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS car_list (
        id SERIAL PRIMARY KEY,
        name VARCHAR(50) UNIQUE NOT NULL,
        type_id INT NOT NULL REFERENCES car_type(id),
        year INT,
        price INT NOT NULL CHECK (price > 0),
        is_sold BOOLEAN DEFAULT FALSE
    )
    """)
    connect.commit()
    cursor.close()
    connect.close()
    print("car_list")
# cars_list()

def customers():
    connect = get_connection()
    cursor = connect.cursor()
    cursor.execute('''
    CREATE TABLE customers(
    id serial PRIMARY KEY,
    full_name varchar(100) unique,
    phone varchar(20))''')
    connect.commit()

def sales():
    connect = get_connection()
    cursor = connect.cursor()
    cursor.execute('''
    CREATE TABLE sales(
    id serial PRIMARY KEY,
    car_id int REFERENCES car(id),
    customer_id int REFERENCES customers(id),
    sale_date date)''')
    connect.commit()



def add_car_type(type_name):
    connect = get_connection()
    cursor = connect.cursor()
    cursor.execute("""
        INSERT INTO car_type (type_name)
        VALUES (%s)
    """, (type_name,))
    connect.commit()
    cursor.close()
    connect.close()
    print("Car type added")
# add_car_type('koblt')