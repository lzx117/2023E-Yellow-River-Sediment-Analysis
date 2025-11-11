import pandas as pd
import numpy as np
from matplotlib import pyplot as plt
from matplotlib  import font_manager
import openpyxl

shuwei_list = [42.68,42.52,44.32,44.44,44.47,44.31]
liuliang_list = [609,568,2266,2609,2650,2399]
hanshaliang_list = [1.36,1.03,12.81,10.6,10.29,6.87]

year_list = [2016,2017,2018,2019,2020,2021]

stl_list = []
for i in range(6):
    stl_list.append(round(liuliang_list[i]*hanshaliang_list[i],2))\

plt.xticks(range(6),year_list,rotation=45)
plt.figure(figsize=(15, 8))# 显示窗口大小
plt.rcParams['font.sans-serif'] = ['SimHei']# 中文显示
plt.xlabel('年份')
plt.ylabel('当年6、7月份平均流量')
plt.title('当年6、7月份平均流量与年份折线图')

# plt.plot(range(6),stl_list)
plt.plot(range(6),liuliang_list)

plt.savefig('./图片/当年6、7月份平均流量与年份折线图.png')

plt.show()