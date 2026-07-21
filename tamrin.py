# sum = 0

# for i in range(1, 5):

#     sum += i

# print(sum)

# x = 1

# while x < 4:

#     print(x)

#     x += 1


# fruits = ["apple", "banana", "cherry"]

# print(fruits[1])

# numbers = [1, 2, 3]

# numbers.append(4)

# print(numbers)

# student = {"name": "Ali", "age": 20}

# print(student["name"])

# person = {"name": "Sara"}

# person["age"] = 25

# print(person)

# s = {1, 2, 2, 3}
# print(s)

# a = {1, 2}
# b = {2, 3}
# print(a.union(b))

# def square(x):
#     return x * x

# print(square(3))

# def calc(x, y):
#     return x + y , x * y

# a, b = calc(2, 3)
# print(a, b)

# import math

# print(math.sqrt(16))

# print(math.ceil(3.2))

# import random
# colors = ["red", "green", "blue"]
# print(random.choice(colors))
# with open("salam.txt","r",encoding="utf-8") as fail:
#    c=fail.read()
# print(c)

# with open("test.txt","w")as file:
#     for i in range(5):
#         line=input(f"خط[i]")
#         file.write(line+"\n")

import csv

# with open('test.csv','w')as file:
#     file.write("name,score\nali,19\nreza,17")
# with open('test.csv','r')as file:
#     c=csv.reader(file)
#     for row in c:
#         print(row)

# import csv
# with open("new.csv", "w", newline='') as f:
#     writer = csv.writer(f)
#     writer.writerow(["name", "score"])
#     writer.writerow(["Ali", 95])

# (data.csv : name, age \n Ali, 22 \n Sara, 25)

# import csv
# with open("data.csv", newline='') as f:
#     reader = csv.reader(f)
#     for row in reader:
#         print(row)

# import numpy as np
# a = np.array([1, 2, 3])
# print(a.shape)

# x = 5
# y = 2.5
# z = "Hello"
# type(x), type(y), type(z)

# import numpy as np
# a = np.array([[1, 2], [3, 4]])
# print(a[1][0])

# import numpy as np

# np.random.seed(0)

# print(np.random.rand())

# import numpy as np

# np.random.seed(0)

# print(np.random.randint(1, 5, size=(2, 2)))

# import pandas as pd

# df=pd.read_csv('C:\Users\hp\Desktop\New folder\robat\new.csv')
# print(df)

# date={'name':["ali",'reza'],'age':[25,30]}
# df=pd.DataFrame(date)


# print(df["name"])



# import pandas as pd
# data = {"name": ["Ali", "Sara"], "age": [20, 22]}
# df = pd.DataFrame(data)
# print(df.shape)

# import pandas as pd

# df = pd.DataFrame([[1, 2], [3, 4]], columns=["A", "B"])

# print(df["B"][1])

# import pandas as pd
# import numpy as np
# import matplotlib.pyplot as plt
# import seaborn as sns

# x=[1,2,3,4]
# y=[10,25,15,20]
# plt.figure(figsize=(5,5))
# plt.bar(x,y, color='green')
# plt.show()


# import matplotlib.pyplot as plt
# x = [1, 2, 3]
# y = [2, 4, 6]
# plt.title('y')
# plt.lab
# plt.plot(x, y)
# plt.show()
import streamlit as st
st.slider("age:",min_value=18,max_value=60,value=25)

# import streamlit as st

st.title('alaw')

st.write('**hiiiiiiiiiiii bold**')
st.write('سلام دنیا خوش امدید')
st.write('ohhhhhhhhhhhh')
st.header("baleeeeeeeeeeee")

name=st.text_input('name : ',type='password')
if name == "":
    st.warning('plase you name')

else:
    st.success(f'heloo , {name}')


st.info(f'heloo, {name}')

st.button("klick me",type='primary')

def ok():
    if test==2:
        st.info('ok')
    else:
        st.info('no')

test=st.radio('عدد زوج را انتخاب کنید',options=[2,5,7,99])

def my_callback():
    st.write(f"مقدار تغییر کرد به: {st.session_state.my_radio}")

st.radio(
    "ارزیابی عملکرد:",
    options=["ضعیف", "متوسط", "عالی"],
    key="my_radio",
    on_change=my_callback
)


def get_employee_categories():
    # اینجا می‌توانید منطق پیچیده خود را بنویسید
    return ["مدیریت", "فنی", "منابع انسانی", "فروش"]

selected = st.radio("انتخاب دپارتمان:", get_employee_categories())

st.divider()

# سوال و تنظیمات
question = "کدام گزینه شاخص کلیدی عملکرد (KPI) را به درستی تعریف می‌کند؟"
options = [
    "الف) تعداد ساعات حضور در شرکت",
    "ب) سنجش میزان پیشرفت به سمت اهداف استراتژیک",
    "ج) صرفاً میزان حقوق دریافتی",
    "د) تعداد جلسات کاری برگزار شده"
]
correct_answer = "ب) سنجش میزان پیشرفت به سمت اهداف استراتژیک"

st.subheader("آزمون ارزیابی عملکرد")

# ایجاد رادیو باتن
user_choice = st.radio(question, options, index=None) # index=None باعث می‌شود ابتدا چیزی انتخاب نشده باشد

# دکمه برای بررسی پاسخ
if st.button("ثبت پاسخ"):
    if user_choice is None:
        st.warning("لطفاً ابتدا یک گزینه را انتخاب کنید!")
    elif user_choice == correct_answer:
        st.success("آفرین! پاسخ شما صحیح است. 🎉")
    else:
        st.error(f"متاسفانه پاسخ شما اشتباه است. پاسخ درست: {correct_answer}")




st.divider()

# ۱. مقداردهی اولیه به امتیاز و وضعیت آزمون
if 'score' not in st.session_state:
    st.session_state.score = 0
if 'submitted' not in st.session_state:
    st.session_state.submitted = False

st.title("آزمون ارزیابی دانش عملکرد")

# ۲. تعریف سوالات
questions = [
    {
        "q": "KPI مخفف چیست؟",
        "options": ["A) Key Performance Index", "B) Key Performance Indicator", "C) Key Productivity Item"],
        "answer": "B) Key Performance Indicator"
    },
    {
        "q": "کدام یک از اهداف SMART نیست؟",
        "options": ["A) مشخص بودن", "B) قابل اندازه‌گیری", "C) غیرممکن بودن"],
        "answer": "C) غیرممکن بودن"
    },
    {
        "q": "بازخورد ۳۶۰ درجه شامل چه کسانی است؟",
        "options": ["A) فقط مدیر", "B) فقط همکاران", "C) مدیر، همکاران و خود فرد"],
        "answer": "C) مدیر، همکاران و خود فرد"
    }
]

# ۳. نمایش سوالات
user_answers = {}
for i, q_data in enumerate(questions):
    user_answers[i] = st.radio(f"سوال {i+1}: {q_data['q']}", q_data['options'], key=f"q{i}", index=None)

# ۴. محاسبه امتیاز
if st.button("پایان آزمون و مشاهده نتیجه"):
    score = 0
    for i, q_data in enumerate(questions):
        if user_answers[i] == q_data['answer']:
            score += 1
    
    st.session_state.score = score
    st.session_state.submitted = True

# ۵. نمایش نتیجه نهایی
if st.session_state.submitted:
    st.write("---")
    st.subheader(f"امتیاز نهایی شما: {st.session_state.score} از {len(questions)}")
    
    if st.session_state.score == len(questions):
        st.balloons()
        st.success("عالی بود! شما به همه سوالات پاسخ درست دادید.")
    else:
        st.info("می‌توانید دوباره تلاش کنید.")
        if st.button("شروع مجدد"):
            st.session_state.submitted = False
            st.rerun()


st.divider()

import pandas as pd
import numpy as np

data={
    "name":["ali","ela","hosein"],
    "age":[25,22,15],
    "city":["ahw","abadan",'teh'],
    "number":[0,0,0,]
}

df=pd.DataFrame(data)
st.table(df)
st.dataframe(df)
st.data_editor(df)

# st.image("Slide1.JPG",caption='gggg',use_container_width=True)

datas=pd.DataFrame(np.random.randn(20,3),columns=['a','b','c'])
st.line_chart(datas)
st.divider()
st.bar_chart(datas)


# import streamlit as st
# import pandas as pd

# st.title("سامانه ارزیابی عملکرد کارکنان")

# # بارگذاری داده‌ها
# df = pd.read_csv("employees_data.csv")

# # انتخاب مدیر
# manager = st.selectbox("مدیر مورد نظر را انتخاب کنید:", df['manager_name'].unique())

# # نمایش داده‌های فیلتر شده
# filtered_data = df[df['manager_name'] == manager]
# st.write(f"لیست کارکنان زیرمجموعه {manager}:")
# st.dataframe(filtered_data)

# # نمایش نمودار امتیازات
# st.bar_chart(filtered_data.set_index('employee_name')['score'])
