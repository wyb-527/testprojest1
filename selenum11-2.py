
import time
#导入selenium驱动
from selenium import webdriver
"""
#手动加载驱动
from selenium.webdriver.edge.service import Service
#浏览器驱动的位置
driver_path=r"C:\Users\wuyingbo\AppData\Local\Programs\Python\Python312\msedgedriver.exe";
service=Service(driver_path);
#获取浏览器驱动
driver=webdriver.Edge(service=service)
#建立访问的网址
url="https://www.baidu.com/";
#打开网址
driver.get(url);
#等待
time.sleep(2);
#关闭驱动
driver.quit();

"""

#获取浏览器驱动
driver=webdriver.Edge();
#建立访问的网址
url="https://www.baidu.com/";
#打开网址
driver.get(url);
#等待
time.sleep(2);
#关闭驱动
driver.quit();
