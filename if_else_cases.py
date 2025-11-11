##Задание 2
height = 170
age = 20
children_count = 2
is_learning = True

if is_learning == False: 
    if children_count < 3:
        if 18 < age < 27:
            if height < 170:
                print('В танкисты')
            elif height < 185:
                print('На флот')
            elif height < 200:
                print('В десантники')
            else:
                print('В другие войска')
        else:
            print('Непризывной возраст')
    else:
        print('Из многодетной семьи')
else:
    print('Ещё учится')


##Задание 3
month = input('Введите месяц:')
day = int(input('Введите число:'))
print('Вывод:'')

if month == 'январь':
    if day <= 19:
        print('Козерог')
    else:
        print('Водолей')
elif month == 'февраль':
    if day <= 18:
        print('Водолей')
    else:
        print('Рыбы')
elif month == 'март':
    if day <= 20:
        print('Рыбы')
    else:
        print('Овен')
elif month == 'апрель':
    if day <= 19:
        print('Овен')
    else:
        print('Телец')
elif month == 'май':
    if day <= 20:
        print('Телец')
    else:
        print('Близнецы')
elif month == 'июнь':
    if day <= 20:
        print('Близнецы')
    else:
        print('Рак')
elif month == 'июль':
    if day <= 22:
        print('Рак')
    else:
        print('Лев')
elif month == 'август':
    if day <= 22:
        print('Лев')
    else:
        print('Дева')
elif month == 'сентябрь':
    if day <= 22:
        print('Дева')
    else:
        print('Весы')
elif month == 'октябрь':
    if day <= 22:
        print('Весы')
    else:
        print('Скорпион')
elif month == 'ноябрь':
    if day <= 21:
        print('Скорпион')
    else:
        print('Стрелец')
else:
    if day <= 21:
        print('Стрелец')
    else:
        print('Козерог')
    
