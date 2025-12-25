
from menu import get_all_cars
from menu import add_car
from menu import update_car_price
from menu import delete_car
from menu import search_cars
from menu import show_car_types
from menu import get_sales_view


def start_project():
    while True:
        print("""
        0 exit
        1 mashina qushish
        2 barcha mashinalar
        3 mashina narxini uzgartirish
        4 delete car
        5 mashina qidirish
        6 hammasini ID kurish
        7 sotuvlar ruyxati
        
        """)

        user = int(input('tanlang :'))

        if user == 0:
            print("Tuxtatildi")
            break

        elif user ==1:
            type_id =input('id: ')
            name=input('Mashina nomi: ')
            yili=input('mashina yili: ')
            narxi=int(input('narxini yozing: '))
            add_car(type_id,name,yili,narxi)

        elif user == 2:
            get_all_cars()

        elif user ==3:
            yangi=int(input('Mashina ID yozing: '))
            prise2=int(input("Uzgartirmoqchi bulgan narxdi yozing: "))
            update_car_price(yangi,prise2)

        elif user == 4:
            uchir=int(input('Uchrmoqchi bulgan mashina ID yozing:  '))
            delete_car(uchir)
        elif user == 5:
            s=input('Mashina nomi')
            min=int(input('Minimum narxi'))
            max=int(input('Maximum narxi'))
            search_cars(s,min,max,)
        elif user ==6:
            show_car_types()
        elif user == 7:
            get_sales_view()

        else:
            print('Bunday buyruq mavjut emas')
            break

start_project()