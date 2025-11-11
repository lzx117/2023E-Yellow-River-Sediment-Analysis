import pandas as pd
import numpy as np
from matplotlib import pyplot as plt
from matplotlib  import font_manager
import openpyxl

fujian3 = pd.read_excel('./附件3.xlsx','Sheet1',engine='openpyxl')

# # 补全空缺值
# fujian3['日期'] = fujian3['日期'].fillna(method = 'ffill')
# fujian3['起点距离(m)'] = fujian3['起点距离(m)'].interpolate()
# fujian3['水深(m)'] = fujian3['水深(m)'].interpolate()
# fujian3['测点水流速(m/s)'] = fujian3['测点水流速(m/s)'].interpolate()
fujian3['水位(m)'] = fujian3['水位(m)'].fillna(method = 'ffill')
# # print(fujian3)
# #导入到excel文件
# def save_excel_sheet(df,sheet,path):
#     #df：DataFrame的名字，sheet：表单名，path：保存文件路径
#     with pd.ExcelWriter(path, engine='openpyxl', mode='a', if_sheet_exists='replace') as writer:
#         df.to_excel(writer, sheet_name=sheet, index=False)
#     print('文件写入成功')

# save_excel_sheet(fujian3,'Sheet1','./附件3.xlsx')

# print(fujian3.iloc[0:33])

# 水通量计算公式
def river_contect(df,x,y):
    """
    传入数据在表格内的函数区间
    河床高程 = 水位-水深
    利用微元法，将相对水深*距离=河流截面
    水通量=河流截面*流速
    """
    all_area = 0
    all_speed = 0
    for i in range(x+1,y):
        water_high = round((df.iloc[i,2]-df.iloc[i,3]+df.iloc[i-1,2]-df.iloc[i-1,3])*0.5,2)
        long = df.iloc[i-1,1]-df.iloc[i,1]
        area = round(water_high*long,0)
        all_area = round(all_area+area,0)
        # print(all_area,area)
    for a in range(x,y):
        all_speed = round(all_speed+df.iloc[a,5],2)
        # print(all_speed,df.iloc[a,5])
    mean_speed = round(all_speed/len(range(x,y)),2)
    river_contect = round(mean_speed*all_area,0)
    return river_contect

data_23_2_26 = river_contect(fujian3,0,33)
data_22_4_18 = river_contect(fujian3,255,292)
data_21_4_16 = river_contect(fujian3,520,557)
data_20_4_17 = river_contect(fujian3,748,785)
data_19_4_17 = -river_contect(fujian3,785,822)
data_18_4_4 = -river_contect(fujian3,822,856)

# print(data_23_2_26,data_22_4_18,data_21_4_16,
#       data_20_4_17,data_19_4_17,data_18_4_4)
y=[data_23_2_26,data_22_4_18,data_21_4_16,
      data_20_4_17,data_19_4_17,data_18_4_4]
plt.plot(range(6),y)
plt.show()

