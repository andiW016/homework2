#!/usr/bin/env python3
# -*- coding=utf-8 -*-

import re
import sys
from qyt_smtp_attachment import qyt_smtp_attachment


para_raw = ' '.join(sys.argv[1:]).strip()

# EEM传入的参数格式示例:
# received from <BGP邻居IP> : <当前前缀数量> exceeds limit <最大前缀阈值>

# 邮件服务器配置，请根据自己的邮箱修改
MAIL_HOST = 'smtp.qq.com'
MAIL_PORT = 465
MAIL_USER = 'your_email@qq.com'
MAIL_PASS = 'your_smtp_authorization_code'
SENDER = 'your_email@qq.com'
RECEIVERS = ['receiver_email@qq.com']


# 使用re.match提取BGP邻居IP、当前前缀数量、最大前缀阈值
result = re.match(
    r'^received from\s+([0-9.]+)\s+:\s+([0-9]+)\s+exceeds limit\s+([0-9]+)$',
    para_raw
)

if result:
    bgp_neighbor = result.group(1)
    current_prefix = result.group(2)
    max_prefix = result.group(3)

    mail_content = f'''Neighbor: {bgp_neighbor}
Now: {current_prefix}
Exceed the limit: {max_prefix}'''

    qyt_smtp_attachment(
        MAIL_HOST,
        MAIL_PORT,
        MAIL_USER,
        MAIL_PASS,
        SENDER,
        RECEIVERS,
        'BGP Threshold Notification',
        mail_content
    )

    print(mail_content)
else:
    print('Parameter format error!')
    print('Raw parameter:', para_raw)
