#!/usr/bin/env python3
# -*- coding=utf-8 -*-

import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart


def qyt_smtp_attachment(
    mail_host,
    mail_port,
    mail_user,
    mail_pass,
    sender,
    receivers,
    subject,
    content,
    filenames=None
):
    if filenames is None:
        filenames = []

    if isinstance(receivers, str):
        receivers = [receivers]

    msg = MIMEMultipart()
    msg['From'] = sender
    msg['To'] = ','.join(receivers)
    msg['Subject'] = subject

    msg.attach(MIMEText(content, 'plain', 'utf-8'))

    smtp = smtplib.SMTP_SSL(mail_host, mail_port)
    smtp.login(mail_user, mail_pass)
    smtp.sendmail(sender, receivers, msg.as_string())
    smtp.quit()
