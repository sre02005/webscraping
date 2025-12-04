import time
import streamlit as st
import plotly.express as px
import requests
import selectorlib
from email.message import EmailMessage
import smtplib
url='https://programmer100.pythonanywhere.com/tours'
HEADERS = {
    'User-Agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_10_1) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/39.0.2171.95 Safari/537.36'}

password='pyno rwag cfdo jnmi'
account='sree0987h@gmail.com'
def scrape():
    response=requests.get(url)
    source=response.text
    return source

def extraction(source):
    extract=selectorlib.Extractor.from_yaml_file('extractor.yaml')
    return extract.extract(source)['temp']
def store(a):
    with open('data.txt','a') as file:
        file.write(a+'\n')
def content():
    with open ('data.txt','r') as file:
        content=file.readlines()
        content_list=[i.replace('\n','') for i in content]
    return content_list
def emailing(a):
    email_message=EmailMessage()
    email_message['subject']='new event is here'
    email_message.set_content(a)
    gmail=smtplib.SMTP('smtp.gmail.com',port=587)
    gmail.ehlo()
    gmail.starttls()
    gmail.login(account,password)
    gmail.sendmail(account,account,email_message.as_string())
    print('email sended')
    gmail.quit()

if __name__=='__main__':
    while True:
        data=scrape()
        extracted=extraction(data)
        print(extracted)
        if extracted!='No upcoming tours':
            if extracted not in content():
                store(extracted)
                emailing(extracted)

        time.sleep(2)



