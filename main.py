from ai import ai
from parsing import yangiliklar
from single_news import news
usernumber = int(input("""Enter a number(
1.Saytdagi barcha ma'lumotlar
2.Ai funksiyasi
3.Faqat bitta yangilik): """))
if usernumber == 1:
    print(yangiliklar)
elif usernumber == 2:
        print(ai())
elif usernumber == 3:
    print(news())

