import pandas as pd
import numpy as np
from matplotlib import pyplot as plt
from matplotlib  import font_manager
import openpyxl

huangheduanmian = pd.read_excel('./附件2.xlsx','Sheet1',engine='openpyxl')

# print(huangheduanmian)
# row_count = huangheduanmian.iloc[:,0].dropna().shape[0]
# print(row_count)

# 利用微元法求平均河底高程函数
def river_high (x,y):
    row_count = huangheduanmian.iloc[:,x].dropna().shape[0]
    all_area = 0
    for i in range(2,row_count-1):
        start = huangheduanmian.iloc[i,x]-huangheduanmian.iloc[i-1,x]
        high = round((huangheduanmian.iloc[i,y]+huangheduanmian.iloc[i-1,y])*0.5,3)
        area_weiyvan = start*high
        all_area = all_area+area_weiyvan
    area_mean = round(all_area/huangheduanmian.iloc[row_count-1,x],3)
    # print(row_count,huangheduanmian.iloc[137,0])
    return area_mean

day_2016_6_8 = river_high(0,1)
day_2016_10_20 = river_high(2,3)
day_2017_5_11 = river_high(4,5)
day_2018_9_13 = river_high(6,7)
day_2019_4_13 = river_high(8,9)
day_2019_10_15 = river_high(10,11)
day_2020_3_19 = river_high(12,13)
day_2021_3_14 = river_high(14,15)

print(day_2016_6_8,day_2016_10_20,day_2017_5_11,day_2018_9_13,
      day_2019_4_13,day_2019_10_15,day_2020_3_19,day_2021_3_14)
x = [day_2016_6_8,day_2016_10_20,day_2017_5_11,day_2018_9_13,
      day_2019_4_13,day_2019_10_15,day_2020_3_19,day_2021_3_14]
y = ['2016/6/8','2016/10/20','2017/5/11','2018/9/13',
     '2019/4/13','2019/10/15','2020/3/19','2021/3/14']

# 绘图
plt.figure(figsize=(15, 8))# 显示窗口大小
plt.rcParams['font.sans-serif'] = ['SimHei']# 中文显示
plt.xticks(range(8),y,rotation=45)#设置x轴坐标
plt.xlabel('测量时间')
plt.ylabel('平均河底高程')
plt.title('平均河底高程与时间折线图')
plt.plot(range(8),x)# 绘图
plt.savefig('./图片/平均河底高程与时间折线图.png')
plt.show()# 展示



    