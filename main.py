import smtplib
import datetime as dt
import pandas
import random

MY_MAIL="****"
password="****"

txt_files=["YOUR_LETTERS"]
random_letters=random.choice(txt_files)
with open(random_letters,mode="r",encoding="utf-8") as file:
    letter_content=file.read()

now=dt.datetime.now()
monthh=now.month
day=now.day
data=pandas.read_csv("YOUR_CSV_FILE")
birthday_dic={
    (row["month"],row["day"]):row.to_list()
    for _,row in data.iterrows()
}
if (monthh,day) in birthday_dic:
    person=birthday_dic[(monthh,day)]
    mail=data["email"].strip().lower()
    name=person[0]
    new_letter_content=letter_content.replace("[NAME]",name)
    message=f"{new_letter_content}"

    with smtplib.SMTP("smtp.gmail.com",587) as connection:
        connection.starttls()
        connection.login(MY_MAIL,password)
        connection.sendmail(from_addr=MY_MAIL,to_addrs=mail,msg=f"Subject:Happy birthday!\n\n{new_letter_content}")
