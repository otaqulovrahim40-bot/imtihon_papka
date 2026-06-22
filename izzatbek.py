# name = 'izzatbek'
# age = 13
# shahar = 'Quvasoy'
# money = 19.001
# uy = 'polmonda u juda chiroyli. U yerdi manzarasi juda chiroyli'
#
# print(name)
# print(age)
# print(money)
# print(shahar)
# print(uy)
# print('mening uyim', uy)
# print('mening ismim',name)
# print('mening ismim',name,'mening yoshim',age,'men yashayman',shahar,'menda hozir',money,'pulim bor')
#
# yonalish = ''
import json



# numbers = (1,2,3,4,5)
#
# print(numbers[0])
#
# my_fruits = ('olma','anor','behi')
#
# print(my_fruits)
#
# my_fruits_list = list(my_fruits)
#
# print(my_fruits_list)
#
# my_fruits_list.append('gilos')
#
# print(my_fruits_list)
#
# my_fruits = tuple(my_fruits_list)
#
# print(my_fruits)


#
# a = float(input('1-sonni kiriting:'))
# amal = input('Amalni kiriting: (+,-,*,/)')
# b = float(input('2-sonni kiriting: '))
#
# if amal == '+':
#     print('Yigindi:',a+b)
#
# elif amal == '-':
#     print('Ayirma: ', a-b)
#
# elif amal == '*':
#     print('kopaytma: ',a*b)
#
# elif amal == '/':
#     if b == 0:
#         print('0 ga bolib bolmaydi')
#     else:
#         print('Bolinma: ', a / b)
# else:
#     print('Notogri amal kiritdingiz')

#
# a = int(input('1-sonni kiriting: '))
# amal = input('Amalni kiritting:(+,-,*,/,)')
# b = int(input('2-sinni kiriting: '))
#
# if amal == '+':
#     print('Yigindi:',a + b)
#
# elif amal == '-':
#     print('Ayirma:', a-b)
#
# elif amal == '*':
#     print('Kopaytma:', a*b)
# elif amal == '/':
#     if b == 0:
#         print('0 ga bolib bolmaydi!')
#     else :
#         print('Bolinma:', a/b)
# else:
#     print('Notogri amal kiritdngiz!')

#
#
# a = float(input('1-sinni kiriting: '))
# amal = input('Amallarni kiriting: (+,-,*,/,)')
# b = float(input('2-sinni kiriting: '))
#
#
# if amal == '+':
#     print('Yigindi:', a+b)
# elif amal == '-':
#     print('Ayirma:',a-b)
# elif amal == '/':
#     print('Bolinma:', a/b )
# elif amal == '*':
#     print('Kopaytma: ', a*b)
# else:
#     print('Notogri amal kiritdingiz!')
#
#
#
# a = float(input('1-sonni kiriting: '))
# amal = input('Amalni kiriting: (+,-,*,/)')
# b = float(input('2-sinni kiriting: '))
#
# if amal == '+':
#     print('Yigindi: ',a+b)
# elif amal == '-':
#     print('Ayirma: ', a*b)
# elif amal == '*':
#     print('Kopaytma: ',a*b)
# elif amal == '/':
#     if b == 0:
#         print('0 ga bolinmaydi!')
#     else:
#         print('Bolinma: ', a/b )
# else:
#     print('Notogri amal kritdingiz! ')
#


#
# matn = 'python'
# son = '12345'
#
# print(matn.upper())
# print(matn.lower())
# print(matn.capitalize())
# print(matn.title())
# print(matn.split())
# print(matn.strip())
# print(matn.replace('python', 'IT'))
# print(matn.isalpha())
# print(son.isdigit())
# print(matn.isdigit())


#
#
# name = input('Ismingizni kiriting: ')
# surname = input('Familyangizni kiriting: ')
#
# print('Ismingiz: ', name , 'Familyangiz: ',surname . capitalize())
# print(f'Ismingiz: {name.capitalize()} Familyangiz: {surname.capitalize()}')
# #
#
# manzil = input('Yashash manzilingizni kiriting: ')
# print(manzil.upper())
#
# phone_number = input('Telefon raqamingizni kiriting: ')
# print(phone_number.strip())
#
#
# sevimli_meva = input('Sevimli mevangizni kiriting: ')
#
# print(sevimli_meva.replace('olma','banan'))






#
# name = input('Ismingizni kiriting: ')
# surname = input('Familyangizni kiriting: ')
#
# print('Yozgan malumotingizni necha belgidan ekanligi: ',len(name,) ,'Keyingisi', len(surname))
#
# print(name.upper(),surname.upper())
#
#
# print(name.replace('a','o') ,surname.replace('a','o'))
#
# print(name.split(),'Keyilgisi',surname.split())



#
# a = 5
# b = 3
#
# print(a + b)
# print(a - b)
# print(a * b)
# print(a / b)


#
# import random
#
# print("Son top o‘yini! 1 dan 10 gacha bir son o‘yladim.")
# print("Topishga harakat qiling!")
#
# sirli_son = random.randint(1, 10)
#
# while True:
#     taxmin = int(input("Son kiriting: "))
#
#     if taxmin == sirli_son:
#         print("To‘g‘ri! Siz sonni topdingiz 🎉")
#         break
#     elif taxmin < sirli_son:
#         print("Kichkina! Boshqa kattaroq son kiriting.")
#     else:
#         print("Katta! Boshqa kichikroq son kiriting.")
# numbers = [1,2,3,4,5,6,7,8,9]
#
# print(numbers.count(8))
# count_ = 'count bu necha marta uchrashini sanaberadigan funksiya'
#
# print(numbers.index(2))
#
# index = 'index bu nechanchi indexda turganini topib beradi'
#
# numbers.sort()
# print(numbers)
# sort = 'sorrt bu tartiblab beradigan funksiya'
#
#
# numbers.reverse()
# print(numbers)
# reverse = 'reverse bu royhatni teskari qilib beradigan funksiya '
#
# numbers.clear()
# clear = 'clear bu royhetni tozalab beradigan funksiya'
#
# print(numbers)
#
#
# print(count_,'/', index ,'/', sort ,'/', reverse ,'/', clear)
#
# matn = '      Salom men izzatbek    '
# print(matn.upper())
#
# print(matn.lower())
#
# print(matn.title())
#
# print(matn.capitalize())
#
# print(matn.strip())
#
# print(matn.replace('men','Rahimjonov'))
#
#
# print(matn.split())

# numbers = [1,2,3,4,5]
#
# print(len(numbers))
#
# x = 1
# y = 3.14
#
#
# matn = 'solom'
#
# print(type(x))
# print(type(y))
# print(type(matn))
#
#
# a = 4.49
#
# print(round(a))
#
# print(max(numbers))
# print(min(numbers))
# print(sum(numbers))

#
#
# meva = ['olma','nok','banan','gilos','anjir']
#
# print(len(meva))
#
# x = 12.5
# print(type(x))
#
#
# sonlar = [12,45,7,89,34]
# print(max(sonlar))
# print(min(sonlar))
# print(sum(sonlar))
# son = 5.876
# print(round(son))


#
#
#
# mahsulotlar = input('3 ta mahsulot nomini kiriting: misol(telefon, noutbook,planshet): ')
# mahsulotlar_narxi = input('Yozgan mahsulotingizni narxini kiriting: ')
#
# print(type(mahsulotlar_narxi))
# print(sum(mahsulotlar_narxi))
#
#
#

#
# print('Dokonimizga xush kelibsiz')
#
# bir_mahsulot = input('Mahsulot nimini kriting: ')
# bir_narxi = int(input('Narini kiriting: '))
#
# ikki_mahsulot = input('Mahsulotni kiriting: ')
#
# ikki_narxi = int(input('narxini kiriting: '))
#
# jami = bir_narxi+ikki_narxi
#
#
# print('Siz shu mahsulotlarni oldingiz: ', bir_mahsulot,ikki_mahsulot)
# print('Sizdan shuncha boldi:',jami)
#
#
# son = int(input('Son kiroting: '))
#
# if son >0:
#     print('Buson manfiy')
# elif son < 0:
#     print('Bu son musbat')
#
# else:
#     print('Bu son 0 ga teng')
#
# baho = int(input('Ball kiriting max 100 ball: '))
#
# if baho >= 90:
#     print('A')
# elif baho >=80:
#     print('B')
# elif baho > 70:
#     print('C')
# elif baho > 60:
#     print('D')
#
# else:
#     print('F')
# #
#
# bir_son = int(input('Birinchi sonni kiriting: '))
#
# iki_son = int(input('Ikkinchi sonni kiriting: '))
#
# if bir_son > 10 and iki_son >10:
#     print('Ikkalasi katta ')
# if bir_son == 10 and iki_son == 10:
#         print('ikkala son ham 10')
# elif bir_son > 10 or iki_son > 10:
#     print('Faqat biri 10 dan katta')
# else:
#     print('Solaringiz 10da kichkina: ')
#
# i = 1
#
# while i <= 5:
#     print(i)
#     i = i + 1
#
# name = input('Ismingizni kiriting: ')
#
# i = 1
#
# while i <5:
#     print(name)
#     i = i + 1
#
# matn = ''
#
# while matn != 'stop':
#     matn = input('Soz kiriting: ')
#
# parol = '12345678'
#
# while True:
#
#     user = input('Parolni kiriting: ')
#     if user == parol:
#         print('WIFI ga ulandingiz')
#         break
#     else:
#         print('qaytatdan kiriting: ')
#
#
# for i in range(10,-2, -1 ):
#     print(i)
#
# for i in range(star, stop, step):
#     print(i)
#
#
#
#
# matn ='Python'

# print(matn['star':'stop':'step'])
#
# print(matn[0:4])
# print(matn[0:7])
#
# print(matn[:3])
#
# print(matn[::-1])
#
# soz = input('Soz kiriting')
#
#
# if soz == soz[::-1]:
#     print('Bu palindrom soz')
#     print('Bu bu sozni teskarisi: ', soz[::-1])
#
# else:
#     print('Palindrom emas')
#     print('Bu sozmteskarisi:', soz[::-1])

#
#
# while True:
#
#     matn = input('matn:')
#
#     if soz == 'stop'[::-1]:
#         break
#         print('')
#
#
#     else:
#         print('toxtasin')
#

#
#
# for i in range(10):
#     print(i)
#
#
#
# for i in range( 5 ,15):
#     print(i)
#
#
# for i in range( 0, 21, 2):
#     print(i)
#
#
# for i in range( 1, 21, 2):
#     print(i)
#
#
# for i in range(1, 10):
#     print(i, 'ning kvadrati=',i ** 2)
#
#
# for i in range(10,1):
#     print(i)
#
#

#
# name = input('Ismingizni kiriing: ').capitalize()
# men = 'Izzatbek'
#
# if name == men:
#     print('Siz Izzatbeksiz Bu Ilovadan foydalana olasiz! ')
#     print('Salom Izzatbek')
#
# else:
#     print('Siz bu ilovaga kira olmaysiz: ',name)
#     print('Agar sizning ismingiz Izzatbek bolganida kira olgan bolardingiz!')
#
#
#
#
#
# matn = 'Python'
#
# print(matn[:3])
#
# matn_2 = 'Dasturlash'
#
# print(matn_2[3:6])
#
# matn_3 = 'OpenAl'
#
# print(matn_3[4:6])
#
# matn_4 = 'Hello Word'
#
# print(matn_4[6:10])
#
# matn_5 = 'abcdefg'
#
# print(matn_5[::2])
#
# matn_6 = 'Salom'
#
# print(matn_6[::-1])
#
# name = input('Ismingizni kriting: ').capitalize()
# print(name[:3])
#
# surname = input('Familyangizni kiriting: ')
# print(surname[-2:])
#
# matn_7 = 'Python Dasturlash'
# print(matn_7[:6])
# print('Assalomu alyakum botga hush kelibsiz 😊')
#
# while True:
#     print('1 | tanishuv , 2 | Palindrom , 3 | Chiqish')
#     tanlov = input('Tanlovingizni kiriting: ')
#
#     if tanlov == '1':
#         print('Siz tanishuv menyusini tanladingiz!')
#         while True:
#             gap = input('Qanday gapingiz bor? (stop) chiqib ketish: ').capitalize()
#
#             if gap == 'Stop':
#                 print('Xayr')
#                 break
#
#             if gap == 'Salom':
#                 print('Salom botga xush kelibsiz sizga qanday yordam bera olaman ✏️')
#
#
#
#             elif gap == 'Isming nima':
#                 print('Men botman mening ismim yoq ')
#
#             elif gap == 'yoshing':
#                 print('menda yosh bolmaydi gandon ')
#
#             else:
#                 print('Bunday savol bazada yoq')
#
#
#
#     elif tanlov == '2':
#         print('Palindrom menu sini tanladingiz !')
#         while True:
#             soz = input('Soz kiriting: (chiqish uchun stop): ').lower()
#
#             if soz == 'stop':
#                 print('Xayir')
#                 break
#
#             if soz == soz [::-1]:
#                 print('Palindrom: ',soz)
#             else:
#                 print('Busoz palindrom emas',soz)
#
#
#     elif tanlov == '3':
#         print('Endiyam Xayr ?' ' Siz spam boldingiz')
#         break
#
#
#     else:
#         print('Bunday raqm yoq')
#
#
#
#
# print('Salom kankulyator botga hush kelibsiz 😎')
#
# while True:
#     son_1 = float(input('Birinchi sonni kiriting (Botni toxtatish uchun bundan keyin chiqadigan amalga stop deb yozing)💯: '))
#     amal = input('Amalni kiriting (toxtatish uchun stop)(+,-,*,/): ')
#     if amal == 'stop':
#         print('Xayr')
#         break
#     son_2 = float(input('Ikkinchi sonni kiriting 💯: '))
#
#
#
#     if amal == '+':
#         print('Yigindi: ' , son_1+son_2)
#
#     elif amal == '-':
#         print('Ayirma: ', son_1-son_2)
#
#     elif amal == '*':
#         print('Kopaytma: ', son_1*son_2)
#
#     elif amal == '/':
#         if son_2 == 0:
#             print('Nolga bolib bolmaydi!')
#         else:
#             print('Bolinma: ', son_1/son_2)
#
#     else:
#         print('Bunday amal bazada yoq!')
# #
# import random
# #
# # print(random.random())
# # #
# print(random.uniform(1,10))
#
# print(random.randint(10,20))
#
# print(random.randrange(0,12,2))
#
# fruit = ['olma','banan','bexi']
#
# print(fruit)
#
# print(random.choices(fruit , k=2))
# print(random.sample(fruit, k=2))
#
# random.shuffle(fruit)
#
# print(fruit)

#
# sirli_son = random.randint(1,10)
# taxminlar = 0
#
# while True:
#     taxmin = int(input('1 dan 10 gacha sonni kiriting: '))
#     taxminlar = taxminlar + 1
#
#
#     if taxmin > sirli_son:
#         print('Kichikroq son kiriting !')
#
#     elif taxmin < sirli_son:
#         print('Kattaroq son kiritng !')
#     elif taxmin == sirli_son:
#         print(f'Tabriklaymiz siz {taxminlar} ta urinishda topdingiz 💥')
#
#
#     else:
#         print('Bunday son yoq')
#
#
# import random
#
# sirli_son = random.randint(1,10)
# taxminlar = 0
#
# while True:
#     taxmin = int(input('1 dan 10 gacha sonni kiriting: '))
#     taxminlar = taxminlar + 1
#
#     if taxmin > sirli_son:
#         print('Kichikroq son kiriting!')
#     elif taxmin < sirli_son:
#         print('Kattaroq son kiriting!')
#     else:
#         print(f'Tabriklaymiz! Siz {taxminlar} ta urinishda topdingiz 💥')
#
#         savol = input("O‘yinni to‘xtatasizmi? (ha/yo‘q): ").lower()
#
#         if savol == "ha":
#             print("O‘yin tugadi 👋")
#             break
#         else:
#
#             sirli_son = random.randint(1, 10)
#             taxminlar = 0
#             print("Yangi o‘yin boshlandi 🔄")

#
# import random
#
# variantlar = ['tosh ','qaychi','qogoz']
#
# yutuqlar = 0
# yutkirishlar = 0
# durranglar = 0
#
# while True:
#     user = input('Tosh | Qaychi | Qogoz | birini tanlang(toxtatish uchun stop): ').lower()
#
#     compyuter = random.choice(variantlar)
#     print(compyuter)
#
#     savol = input("O‘yinni davom etirasizmi? (ha/yo‘q): ").lower()
#
#     if savol == 'yoq':
#         print('xayr oyin tugadi')
#         break
#
#     if user == compyuter:
#         print('Durrang ! ')
#         durranglar = durranglar + 1
#
#     elif (
#         (user == 'tosh' and compyuter == 'qogoz')or
#         (user == 'qaychi' and compyuter == 'tosh')or
#         (user == 'qogoz' and compyuter == 'qaychi')
#     ):
#         print('compyuter yutti ! 😒')
#         yutkirishlar = yutkirishlar + 1
#
#     elif (
#         (compyuter == 'tosh' and user == 'qogozga')or
#         (compyuter == 'qaychi' and user == 'tosh')or
#         (compyuter == 'qogozga' and user == 'qaychiga')
#     ):
#         print('Siz yuttingiz ! 💥')
#         yutuqlar = yutuqlar +1
#
#     else:
#         print('Notogri variant kiritdingiz ')
#
#     savol = input("O‘yinni davom etirasizmi? (ha/yo‘q): ").lower()
#
#     if savol == 'yoq':
#         print('xayr oyin tugadi')
#         break
#
# print(f'Siz bu oyinda {durranglar} marta durrang oynadingiz ')
# print(f'Siz bu oyinda {yutuqlar} marta yutdingiz 💥')
# print(f'Szi bu oyinda {yutkirishlar} marta 😒')


# logat = {}
#
# students = {'name': 'ali', 'age': 20 , 'curse' : 2}
#
#  print(students['name'])
# print(students.get('city'))

# students['city'] = 'Quvasoy'
#
# print(students)
#
# students['cours'] = 3
#
# print(students)
#
# students.pop('age')
#
# print(students)
#
# del students
#
# print(students)



# students = {'name': 'ali', 'age': 20 , 'curse' : 2}
#
# print(students.keys())
# print(students.values())
# print(students.items())
#
# for i in students.values():
#     print(i)
# for name , age in students.items():
#     print(name, age)



#
# doslar = {'Abdulhay' : 13 , 'Azizbek' : 14 , 'Akbar' : 13}
#
# print(doslar['Azizbek'])
#
# students = {'name': 'Azizbek', 'age': 20 , 'kurs' : 1}
#
# students['kurs'] = 2
#
# print(students)
#
# students.clear()
#
# print(students)
#
# fruit = {}
# for i in range(3):
#
#     meva = input('meva nomini kiriting: ')
#     narxi = int(input('yozgan mevalaringizni narxini kiritng: '))
#
#     fruit[meva] = narxi
#
# print(fruit)


#
# shaharlar = {'Fargona' : '335 600' , 'Namangan' : '718 400' , 'Andijon' : '488 100' , 'Toshkent' : '3 355 700' , 'Samarqand' : '608 217' ,}
# while True:
#     sorash = input('Shahar nomini kirting (toxtatish uchun stop)(Fargona,Namangan,Andijon,Toshkent,Samarqand): ').capitalize()
#
#     if sorash == 'Stop':
#         print('Xayr')
#         break
#
#     if sorash in shaharlar:
#         print(f"{sorash} aholisi: {shaharlar[sorash]}")
#     else:
#         print('Bunday shahar bazada yoq')
#
# students = {
#     'Ali' :{'name': 'Ali', 'age': 20, 'job': 'teacher'},
#     'Vali':{'name' : 'vali' , 'age' : 25 ,'job' : 'bomish'}
# }
# print(students['Ali']['age'])
# print(students['Vali']['age'])
#
# contacts = {
#     'Ali' : {'number' : +998123456789 , 'city' : 'Quvasoy'},
#     'Vali' : {'number' : +998987654321 , 'city' : 'Afrika'}
# }
#
# user = input('Qidirayotgan contacttizi kiritng: ')
#
# if user in contacts:
#     print(f'{contacts[user]}')
#
# else:
#     print('Topilmadi')
#     numbers = int(input('RAqamni kiriting: '))
#     city = input('Shahrini kiritng: ')
#     contacts[user] = {'nuber': numbers , 'city' : city}
#     print('Contact qoshildi!')
#
# for i in contacts.values():
#     print(i)
#
# while True:
#     a = float((input('Birinchi sonni kiriting : ')))
#     amal = input('Amalni kiriting (+,-,*,/) : ')
#     b = float((input('Ikkinchi sonni kiritng: ')))
#
#     if amal == '+':
#         print('Yigindi' ,  a+b)
#
#     elif amal == '-':
#         print('Ayirma' , a-b)
#
#     elif amal == '*':
#         print('Kopaytma' , a*b)
#
#     elif amal == '/':
#         print('Bolinma' , a/b)
#
#
#     else:
#         print('Bunday amal yoq!')
#
#     sorov = input('Davom etasizmi (ha,yoq): ')
#     if sorov == 'yoq':
#         print('Xayr')
#         break


#
#
#
#
#
# import  random
#
# sirli_son = random.randint(1 , 10)
#
#
# for i in range(5):
#     user = int(input('Taxminingizni kiritng: '))
#
#
#     if user == sirli_son:
#         print('Yutdingiz!')
#         break
#
#
#     else:
#         print('Topa olmadingiz')
#
#
# print(sirli_son)



#
# sorov = input('Ismingiz yoki biror soz kiring: ')
#
# print(sorov.title())
#
# print(sorov.lower())
#
# print(sorov.upper())
#
# print(sorov.capitalize())


# nambers = {1,2,3,4,5}
#
# print(type(nambers))
#
# nambers = [1,1,1,2,2,3,4,5]
#
# my_set = set(nambers)
#
# print(my_set)
#
# nambers = {1,2,3,4,5}
#
# nambers.add(6)
#
# print(nambers)
#
# nambers.discard(1)
#
# print(nambers)
#
# a = {1,2,3,4}
#
# b = {3,4,5,6}
#
# print(a | b)
# print(a & b)
# print(a - b)
#
# names = []
# for i in range(5):
#
#     name = input('ismingizni kiriting: ')
#     names.append(name)
#
#     my_set = set(names)
#
# print(my_set)

# royxat =  [1,1,2,2,3,4,5,5,6]
#
# royxat_set = set(royxat)
# print(royxat_set)
#
# royxat_set.add(11)
# royxat_set.discard(4)
# print(royxat_set)
#
#
# a = {11,12,13,14}
# b = {11,12,15,16}
#
# print(a & b)
#
# print(a - b)
#
# print(a | b)



#
# def salom_ber():
#     print('salom')
#
# salom_ber()

# 
# 
# 
# 
# def salom(name):
#     print(f'salom: {name}')
# 
# salom('ali')
# 
# def kvadrat(x):
#     return x * x
# 
# print(kvadrat(5))
# 
# 
# def qoshish(a ,b):
#     print(a + b)
# 
# def ayirish():
#     a = int(input('1 chi son: '))
#     b = int(input('2 chi son: '))
#     print(a - b)
# 
# def kopaytirish():
#     x = int(input('1 chi son '))
#     y = int(input('2 chi son '))
#     print(x * y)
# 
# def bolish():
#     c = int(input('1 chi son: '))
#     d = int(input('2 chi son: '))
#     if d == '0':
#         print('0 ga bolib bolmaydi')
#     else:
#         print(c // d)
# 
# while True:
#     tanlov = input('Tanlov kiriting: 1 qoshish 2 ayrish 3 kopaytirish 4 bolish: ')
# 
#     if tanlov == '0':
#         print('Xayr')
#         break
# 
#     if tanlov == '1':
#         qoshish(5 ,2)
# 
#     elif tanlov == '2':
#         ayirish()
# 
#     elif tanlov == '3':
#         kopaytirish()
# 
#     elif tanlov == '4':
#         bolish()

# ism = input('ismingizni kirinting:')
# soz  = input('Ismingizni kiritng ismingiz harfi 1 katta 2 kichkina: ')
#
# def soz_kotta_harf ():
#     print('Ismingiz katta harfda: ' , ism.upper())
#
#
#
# def soz_kichkina_harf ():
#     print('Ismingiz kichkina harfda:  ' , ism.lower())
# if soz == '1':
#     soz_kotta_harf()
#
# elif soz == '2':
#     soz_kichkina_harf()
#
# son = int(input('kubini topmoqchi bolgan sonni kiriting: '))
#
#
# def kub ():
#     return son ** 3
#
# print(son , 'ning kubi' ,  kub())



# def tashqi():
#     print('Tashqi funksiya ishladi !')
#     def ichki():
#         print('ichki funksiya ishladi ! ')
#
#
#     return ichki()
#
# tashqi()
#
# def tashqi(x):
#     def ichki(y):
#         return x * y
#
#     return ichki(5)
#
# print(tashqi(5))


#
# def bot():
#     def menyu():
#         print('1 . salomlashish')
#         print('2 . yigindini hisoblash')
#         print('3. chiqish')
#         print('4 . palindorm soz oyini')
#         print('5. ismlarni royhatga qoshish')
#
#     def salomlashihs(name):
#         print('Salom ' , name)
#
#     def yigindi():
#         a = int(input(' 1 sonni kiriting: '))
#         b = int(input('2 sonni kiriting: '))
#         print(a + b)
#
#     def palindrom_soz():
#         a = input('palindrom soz kiritng: ')
#         b  = a[::-1]
#         if a ==  b:
#             print('bu soz palindromsoz' )
#             print(b)
#
#         else:
#             print('bu soz palindrom emas!', b)
#
#     def royxat():
#         royxat_soz = []
#         a = input('Ismni kiriting: ')
#
#         print(royxat_soz.append(a))
#         print(royxat())
#
#
#
#     while True:
#         menyu()
#
#         tanlov = input('tanlovingizni kiriting: ')
#
#         if tanlov == '1':
#             salomlashihs('izzatbek')
#
#         elif tanlov == '2':
#             yigindi()
#
#         elif tanlov == '3':
#             break
#
#         elif tanlov == '4':
#             print(palindrom_soz())
#
#         elif tanlov == '5':
#             royxat()
#
#         else:
#             print('Bunday menyu yoq !')
#
# bot()
#
#
#
#
# def yigindi (*args):
#     print(sum(args))
#
#
# yigindi(1,2,3,4,5)
#
# def matn (**kwargs):
#     for name , age in kwargs.items():
#         print(name, age)
#
# matn(name='ali', age=21)
#
# def funksion(*args, **kwargs):
#     print(args)
#     print(kwargs)
#
# funksion(1,2,3,4, name='vali' , age=20)
#
#
# file = open('students.text', mode='w')
# file.write('salom')
# file.close()
#
# file = open('studends.text' , mode='r')
# data = file.read()
# print(data)
# file.close()
#
#
#
#
#
# name = input('Isminizni kiritning: ')
#
# file = open('student.text' , mode='a')
# file.write(f'{name}\n')
# file.close()






#
#
# def ortacha(*sonlar):
#     if len(sonlar) == 0:
#         return 'son kiritilmadi'
#     return sum(sonlar) / len(sonlar)
# print(ortacha(1,1,1,3))
#
# def malumot(**kwargs):
#     return f"ism: {kwargs.get('ism')}  yosh: {kwargs.get('yosh')}, shahar: {kwargs.get('shahar')}"
#
# print(malumot(ism='ali' ,  yosh='21' , shahar='Quvasoy'))
#
# def funcions(*args , **kwargs):
#     print("ortacha" , (args))
#     print("malumot" , (kwargs))
#
# funcions(1,2,3,4 , ism='ali' , yosh=21)
#
# file = open('soon.txt' , 'w')
# print(file.write('1,2,3,4,5'))
# print(close())
#
# file = open('soon.txt' , 'r')
# print(file.read())
# print(sum(file))
#
#
# login = input('loginingizni kiriting: ')
#
# file = open('file.txt' , 'w' )
# print(file.write(login))
# file.close()
#
# file = open('file.txt' , 'r')
# print(file.read(), 'Parol saqlandi')
# file.close()
#
# file = open('farq.txt' , 'w')
# print(file.write('ali'))
# file.close()
#
#
# file = open('file.txt' , 'a')
# print(file.write(f'{login}\n'))
# file.close()
#
# file = open('file.txt' , 'r')
# print(file.read())
# file.close()
#
#
# with open('teachers.txt'  ,  'w') as f:
#     f.write('1')
#     f.write('1')
#     f.write('1')
#     f.write('1')
#
# with open('teachers.txt' , 'r') as file:
#     yigindi = []
#     data = file.read()
#     for i in data:
#         yigindi.append(int(i))
#
#     print(yigindi)
#
#
#
# def bot():
#     def menyu():
#         print('1. faylga yozish')
#         print('2. faylni oqish')
#         print('3. faylni qoshish')
#         print('4. chiqish')
#         print('5. fayldagi barcha narsalarni ochirish!')
#
#
#     def oqish():
#         name = input('Ismingizni kiriting: ')
#         with open('student.txt' , 'w') as f:
#             data = f.write(f'{name}\n')
#
#
#     def yozish():
#         with open('student.text', 'r') as f:
#             data = f.read()
#             print(data)
#
#     def qoshish():
#         soz = input('Nima yozmoqchisiz ?: ')
#         with open('student.text' , 'a') as f:
#             f.write(f'{soz}\n')
#
#     def ochirish():
#         with open('student.text' , 'w') as f:
#             pass
#         print('file tozalandi')
#
#
#     while True:
#         menyu()
#
#         tanlov = input('Tanlovingizni kiriitng: ')
#
#         if tanlov == '1':
#             oqish()
#
#
#         elif tanlov == '2':
#
#             yozish()
#
#         elif tanlov == '3':
#             qoshish()
#
#         elif tanlov == '4':
#             print('Hayr')
#             break
#
#         elif tanlov == '5':
#             ochirish()
#
#         else:
#             print('Bunday menyu yoq')
# bot()



#
# son = int(input('son kiritng: '))
# print(son)
#
# print(5 / 0)
#
# with open('muxa.txt' , 'r') as f:
#     data = f.read()
#     print(data)
#
# try:
#     print(5 / 0)
#
# except ZeroDivisionError:
#     print('0 ga bolish xatosi')
#
# try:
#     with open('muxa.txt', 'r') as f:
#         data = f.read()
#         print(data)
#
# except FileExistsError:
#     print('bunday fayl yoq')
#
# try:
#     son  =int(input('son kiriting: '))
#     print(son / 0)
#
#
# except ZeroDivisionError:
#     print('0 ga bolish xatosi: ')
#
# except ValueError:
#     print('faqat son kiriting!')
#
#
# try:
#     print(5 / 0)
#
# except Exception as error:
#     print('xatolik: ' , error)
#
# else:
#     print('xatolik boladi kod ishlayapti')
#
# finally:
#     print('xato boladi bolmasa finally ishladi')
#
# son = int(input('son kiriitng: '))
#
# try:
#     print(son / 0)
#
# except ZeroDivisionError:
#     print('0 ga bolish xatosi')
#
# logi = '123456'
# try:
#     logi = '123456'
#     parol = int(input('parol: '))
#     if logi == parol:
#         print('Wifiga ulandingiz')
#
#     exc
#
# except ValueError:
#     print('son kiriitng')
#
# try:
#     with open('izz.txt', 'r') as f:
#         data = f.read()
#         print(data)
#
# except FileNotFoundError:
#     print('bunday fayl yoq')

#
# try:
#     user = int(input('son kiriting: '))
#     kvadrat = user ** 2
#     print('Sonning kvadrati: ', kvadrat)
#
# except ValueError:
#     print('faqat son kiriting')
#
# try:
#      with open('ali.txt', 'r') as f:
#          data = f.read()
#          print(data)
#
# except FileNotFoundError:
#     print('Bunday fayl yoq!')
#
#
#
#
# try:
#     a = float(input('Birinchi sonni kiriting: '))
#     amall = input('Amalni kiriting (+,-,/,*): ')
#     b = float(input('Ikkinchi sonni kiritng: '))
#
#     if amall == '+':
#         print('yigindi: ', a + b)
#
#     elif amall == '-':
#         print('ayirma: ', a - b)
#
#     elif amall == '*':
#         print('kopaytma: ' , a * b)
#
#     elif amall == '/':
#         print('bolinma: ' , a / b)
#
#     else:
#         print('Bunday amal yoq!')
#
# except ZeroDivisionError:
#     print('nolga bolib bolmaydi!')

#
# def yigindi():
#     a = int(input('son kiriting: '))
#     b = int(input('son kiriting: '))
#     print('yigindi: ' , a + b)
#
# yigindi()
#
#
# try:
#     a = int(input('son kiriting: '))
#     print(a)
#
# except ValueError:
#     print('son kiriting!')
#
#
#
#
#
# try:
#     def bolish():
#         print(5 / 0)
#
#     bolish()
#
# except ZeroDivisionError:
#     print('0 ga bolish xatosi')
#
# try:
#     def yosh():
#         user = int(input('yoshingizini kiriting'))
#         if user < 0:
#             print('musbat son kiriitng: ')
#
#     yosh()
# except ValueError:
#     print('son kiriitng: ')
#
#
#
# try:
#     a = float(input('Birinchi sonni kiriting: '))
#     amall = input('Amalni kiriting (+,-,/,*): ')
#     b = float(input('Ikkinchi sonni kiritng: '))
#
#     if amall == '+':
#         print('yigindi: ', a + b)
#
#     elif amall == '-':
#         print('ayirma: ', a - b)
#
#     elif amall == '*':
#         print('kopaytma: ' , a * b)
#
#     elif amall == '/':
#         print('bolinma: ' , a / b)
#
#     else:
#         print('Bunday amal yoq!')
#
# except ZeroDivisionError:
#     print('nolga bolib bolmaydi!')
#
#
# def get_grade(score):
#     if score > 96:
#         print('A')
#
#     elif score > 80:
#         print('B')
#
#     elif score > 60:
#         print('C')
#
#     else:
#         print('Sog bolasiz')
#
# try:
#     get_grade('97')
#
# except TypeError:
#     print('Faqat int  kiriting !')
#
# import json
#
# dict = {'name' : 'Ali' , 'age' : 21 , 'students' : True}
# print(dict)
#
# json_str = json.dumps(dict)
#
# print(json_str)
#
# python_dict = json.loads(json_str)
#
# print(python_dict)
#

# dict = {'name' : 'Ali' , 'age' : 21 , 'students' : True}
#
# with open('student.json' , 'w')as f:
#     json.dump(dict, f)
#
# with open('student.json', 'r') as f:
#     data  = json.load(f)
#     print(data)
#
# import json
#
#
# python = {'name' : 'Vali' , 'Age' : 22 , 'students' : True}
#
# json.s = json.dumps(python)
#
# print(json)
# dic = [
#     {'name' : 'ali' , 'age' : 21},
#     {'name' : 'vali' , 'age' : 22},
#     {'name' : 'sherzod' , 'age' : 32},
#     {'name' : 'aziz' , 'age' : 33},
#     {'name' : 'begzod' , 'age' : 35},
#
# ]
#
# with open('student.json' , 'w' ) as f:
#     json.dump(dic, f)
#
#
# with open('student.json' , 'r') as f:
#     data = json.load(f)
#     print(data)
#
# ish_jadvali = {'name' : 'ali' , 'vazifa' : 'sartarosh'}
#
# with open('jadval.json' , 'w') as f:
#     json.dump(ish_jadvali, f)
#
#
# with open('jadval.json' , 'r') as f:
#     ish = json.load(f)
#     print(ish)
#

#
#
# import json
#
# # with open('teachers.json' , 'a') as f:
# #     dict = {}
# #     name = input('Ismingizni kiriting: ')
# #     dict['name'] = name
# #     json.dump(dict, f)
# #
# #
# try:
#     name = input('ismingizni kiriting: ')
#     age = int(input('yoshingizni kiriting: '))
#
# finally:
#     print('son kiriting')
#
# new_user = {'name': name, 'age': age}
#
#
# try:
#     with open('users.json' , 'r') as f:
#         data = json.load(f)
#
#
# except FileNotFoundError:
#     data = []
#
# data.append(new_user)
#
# with open('users.json' , 'w') as f:
#     json.dump(data, f, indent=4)
#
#
#
# try:
#
#     with open('new.json' , 'a') as f:
#         dict = {}
#         ism = input('Ismingizni kiriting: ')
#         age = int(input('Yoshingizni kiriting: '))
#         shahar = input('shaharingizni kiriting: ')
#         dict['name'] = ism
#         dict['age'] = age
#         dict['shahar'] = shahar
#         json.dump(dict, f, indent=4)
#
# except ValueError:
#     print('son kiriting')
#
# data = []
#
#
# try:
#     with open('new.json' , 'r') as f:
#         dict = {}
#         ism = input('Ismingizni kiriting: ')
#         age = int(input('Yoshingizni kiriting: '))
#         dict['name'] = ism
#         dict['yosh'] = age
#         data.append(dict)
#         json.dump(dict, f)
#
# except ValueError:
#     print('son kiriting')
#
#
#
#
#
# try:
#
#     def bot():
#         def menu():
#             print('1. Jsonga yozish')
#             print('2. Jsonni oqish')
#             print('3. Jsonni yozish append')
#             print('4. Chiqish')
#
#         def json_yozish():
#             try:
#                 new_user = {'name': 'Ali', 'age': 21}
#                 with open('users.json', 'w') as f:
#                     json.dump(new_user, f)
#                     print('Malumot qoshildi ✅')
#
#             except Exception as e:
#                 print('Nomalum xatolik ❌: ', e)
#
#         def jsonni_oqish():
#             try:
#                 with open('users.json', mode='r') as f:
#                     data = json.load(f)
#                     print(data)
#
#             except Exception as e:
#                 print('Nomalum xatolik ❌: ', e)
#
#         def jsonga_append():
#             new_user = {'name': 'Ali', 'age': 21}
#             try:
#                 with open('users.json', mode='r') as f:
#                     data = json.load(f)
#
#             except FileNotFoundError:
#                 data = []
#
#             data.append(new_user)
#
#             with open('users.json', 'w') as f:
#                 json.dump(data, f)
#                 print('Append bilan qoshildi ✅')
#
#
#         while True:
#             menu()
#
#             user = input('Tanlovni kiriting: ')
#
#             if user == '1':
#                 json_yozish()
#
#             elif user == '2':
#                 jsonni_oqish()
#
#             elif user == '3':
#                 jsonga_append()
#
#             elif user == '4':
#                 print('Haaa mayli sog boling')
#                 break
#
#             else:
#                 print('Bundan menu yoq !')
#
# except Exception:
#     print('xatolik')
#
# bot()

#
#
# class Person:
#     def __init__(self, name, age, money):
#         self.name  = name
#         self.age = age
#         self.money = money
#
#
# muhlisa = Person('izzatbek' , '30' , 3333 )
#
# islom = Person('islom' , '22' , 30000)
#
# print(muhlisa.name, muhlisa.age)
#
#
# class Telefon:
#     def __init__(self, model, narxi, rangi, xotirasi):
#         self.moodel = model
#         self.narxi = narxi
#         self.rangi = rangi
#         self.xotira = xotirasi
#
# t1 = Telefon('iphone 17'  , 1555 , 'orange', 1)
# t2 = Telefon('s 24 ultra'  , 1255 , 'blak', 1)
# t3 = Telefon('redmi 17'  , 1000 , 'while', 512)
#
# telefonlar  = [t1, t2, t3]
#
# for telefon in telefonlar:
#     print(f'Modeli: {telefon.moodel} Narxi: {telefon.narxi} Xotira: {telefon.xotira}')
#
#
#
# class Car:
#     def __init__(self, modeli, ism, narxi, rangi, yili ):
#         self.modeli = modeli
#         self.ismi = ism
#         self.narxi = narxi
#         self.rangi = rangi
#         self.yili = yili
#
# car1  = Car('BMW' , 'M5', 100000, 'black', 2026)
# car2 = Car('Mers', 'Gelik', 100, 'qizil', 2000)
#
#
# cars = [car1]
#
# for mashinalar in cars:
#     print(car2.modeli , car2.narxi, car1.modeli, car1.narxi)
#
# class Kompyuter:
#     def __init__(self, modeli, narxi, yili, xotirasi):
#         self.modeli = modeli
#         self.narxi = narxi
#         self.yili = yili
#         self.xotira = xotirasi
#
# komp1 = Kompyuter('Lenovo' , 500 , 2026, 1)
# komp2 = Kompyuter('acer' , 3000 , 2026 , 1)
#
# kompyuter = [komp2 , komp1]
#
#
# for komplar in kompyuter:
#     print(komp1.modeli , komp1.narxi, komp2.modeli, komp2.narxi)
#

# class Film:
#     def __init__(self, nom, janr, yili):
#         self.nom = nom
#         self.janr = janr
#         self.yili = yili
#
#
# titanik = Film('Titanik' , 'Ramantik , Drama' , 1997)
# evengers = Film('Endegame' , 'Fantastik' , 2019)
# qirol_sher = Film('QIrol sher' , 'Multfilm' , 1994)
#
# print('2015 yildan oldingi filmlar !')
#
# if titanik.yili < 2015:
#     print(titanik.nom , titanik.yili)
#
# if evengers.yili < 2015:
#     print(evengers.nom , evengers.yili)
#
# if qirol_sher.yili < 2015:
#     print(qirol_sher.nom , qirol_sher.yili)
#
#
#
# class Person:
#     def __init__(self, name, age, country,pasport_id):
#         self.name = name
#         self.age = age
#         self.country = country
#         self.pasport_id = pasport_id
#
#
#     def info(self):
#         print('Ismi' , self.name)
#         print('Yoshi: ' , self.age)
#         print('Yashash joyi: ' , self.country)
#
# p1 = Person('Ali' , 21, 'Quvasoy', 2882)
#
# p1.info()
#
# Person.info(p1)
#
#
#
#
# class Tortburchak:
#     def __init__(self, eni, boyi):
#         self.eni = eni
#         self.boyi = boyi
#
#     def yuza(self):
#         return self.eni * self.boyi
#
#
# t1 = Tortburchak(5, 8)
# t2 = Tortburchak(8, 8)
#
# t2.yuza()
#
# print(t1.yuza())
#
#
# class Bankhisobi:
#     def __init__(self, name , balanse):
#         self.name = name
#         self.balance = balanse
#
#     def qoshish(self, amount):
#         self.balance = self.balance + amount
#
#     def yechish(self, amount):
#         self.balance = self.balance + amount
#
# ali = Bankhisobi('ali', 500)
#
# print(ali.balance)
#
# ali.qoshish(300)
#
# print(ali.balance)
# ali.yechish(400)
#
# print(ali.balance)
#
# class Akaunt:
#     def __init__(self, ak_nomi, balanc):
#         self.ak_nomi = ak_nomi
#         self.balanc = balanc
#
#     def danat(self, amount):
#         self.balanc = self.balanc + amount
#
#     def yechish(self, amount):
#         self.balanc = self.balanc - amount
#
# ak1 = Akaunt('uzb_' , 1200)
#
# ak1.danat(100)
# print(ak1.balanc)
#
#
#
#
#
#
# class Student:
#     def __init__(self, name , age, grade):
#         self.name = name
#         self.age = age
#         self.grade = grade
#
#     def inroduce(self):
#         print(f'Mening ismin {self.name} mening yoshim {self.age} da')
#
#     def is_adult(self):
#         if self.age > 18:
#             print('True')
#
#         else:
#             print('False')
#
# class BankAccount:
#     def __init__(self, ower, balance):
#         self.ower =  ower
#         self.balance = balance
#
#     def deposit(self, amounts):
#         self.balance = self.balance + amounts
#
#
#     def withdraw(self, amounts):
#         if amounts <= self.balance:
#             self.balance = self.balance -amounts
#         else:
#             print('balans yetarli emas!')
#
#
#     def show_balance(self):
#         print(f'Joriy balns {self.balance}')
#
#
#
# class Car:
#     def __init__(self, model, speed):
#         self.model = model
#         self.speed = speed
#
#     def accelerete(self, value):
#         self.speed = self.speed + value
#
#     def brake(self,value):
#         self.speed = self.speed - value
#
#     def show_speed(self):
#         print(f'Xozirgi tezlik {self.speed}')
#
#
# class Rectangle:
#     def __init__(self, length, width):
#         self.length = length
#         self.width = width
#
#     def area(self):
#         return self.length * self.width
#
#     def perimetr(self):
#         return self.length + self.width * 2
#
#
#









































































































