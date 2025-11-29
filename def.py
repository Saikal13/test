# def main():
#     print('hello')
#     print("World")
#     print("salam")

# main()

# print('pause')

# main()



print("Калькулятор")
print("1-->Умножение")
print("2-->Деление")
print("3-->Вычитание")
print("4-->Сложение")

def main():
   while True:
      sun = int(input("Введите число: "))
      znak = int(input("Знак операции:1/2/3/4:"))
      nime = int(input("Введите второе число: "))

      if znak == 1:
         rezult = sun * nime
         print(f'Результат:{sun} * {nime} = {rezult}')
      elif znak == 2:
         rezult = sun / nime
         print(f'Результат:{sun} / {nime} = {rezult}')
      elif znak == 3:
         rezult = sun - nime
         print(f'Результат:{sun} - {nime} = {rezult}')
      elif znak == 4:
         rezult = sun + nime
         print(f'Результат:{sun} + {nime} = {rezult}')

   
main()


