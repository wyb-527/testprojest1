import time
#导入selenium驱动
from selenium import webdriver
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
