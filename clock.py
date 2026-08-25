import time
import sys
import os

def timer():
    a = input('Для досрочного выхода из таймера нажмите Ctrl + C.\nВведите время в формате: 00:00:00: ')
    times = time.strptime(a, '%H:%M:%S')
    all_second = times.tm_hour * 3600 + times.tm_min * 60 + times.tm_sec
    try:
        while all_second > 0:
            final_time = time.gmtime(all_second)
            hms_time = time.strftime('%H:%M:%S', final_time)
            print(hms_time, end='\r', flush=True)
            all_second = all_second - 1
            time.sleep(1)
        b = input('Время вышло!\nЧтобы вернуться в главное меню нажмите Enter.')
        os.system('cls')
    except:
        c = input('Вы досрочно вышли из таймера.\nчтобы вернуться в главное меню нажмите Enter.')
        os.system('cls')
    
def sek():
    a = time.time()
    print('Секундомер запущен, для остановки нажмите Ctrl + C.')
    try:
        while True:
            time.sleep(1)
            
            b = time.time()
            
            result = b - a
            
            result_time = time.gmtime(result)
            
            hms_time = time.strftime('%H:%M:%S', result_time)
            
            print(hms_time, end='\r', flush=True)
    except:
        print(f'Прошло времени: {hms_time}')
        c = input('Чтобы вернуться в главное меню нажмите Enter.')
        os.system('cls')

def main_menu():
    while True:
        move = (input('1 - Секундомер, 2 - Таймер, 3 - Выход.\nВведите цифру: '))
        
        variable = ['1', '2', '3']
        
        if move not in variable:
            os.system('cls')
            print('Недействительная команда.')
            time.sleep(2)
            os.system('cls')
            continue
        
        elif move == '1':
            os.system('cls')
            sek()

        elif move == '2':
            os.system('cls')
            timer()

        elif move == '3':
            sys.exit()

main_menu()