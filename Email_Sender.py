from email.message import EmailMessage
from user_info import SEmail , password ,REmail
import ssl
import smtplib

email_sender = SEmail
email_password= password # use your  16  digit app password not regular password because we aare useing gmailhere dont ue regular password 

email_reciever=REmail

subject =" chik  tapak dam  dam "
body= """
Bhim ki shakti dhoom machaye samne koi tik na paye chota bheem bheem 
"""

em=EmailMessage()
em['from']=email_sender
em['To']=email_reciever
em['subject']=subject
em.set_content(body)

context = ssl.create_default_context()

with smtplib.SMTP_SSL('smtp.gmail.com', 465 ,context=context) as smtp:
    smtp.login(email_sender ,password)
    smtp.sendmail(email_sender , email_reciever,em.as_string())

