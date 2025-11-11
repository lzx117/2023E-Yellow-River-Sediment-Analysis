import pandas as pd
import numpy as np
from matplotlib import pyplot as plt
from matplotlib  import font_manager
import openpyxl

# 利用临近值补全附件1中的空缺
# 读取文件
shuiwen_2016 = pd.read_excel("./附件1.xlsx",'2016',engine='openpyxl')
shuiwen_2017 = pd.read_excel("./附件1.xlsx",'2017',engine='openpyxl')
shuiwen_2018 = pd.read_excel("./附件1.xlsx",'2018',engine='openpyxl')
shuiwen_2019 = pd.read_excel("./附件1.xlsx",'2019',engine='openpyxl')
shuiwen_2020 = pd.read_excel("./附件1.xlsx",'2020',engine='openpyxl')
shuiwen_2021 = pd.read_excel("./附件1.xlsx",'2021',engine='openpyxl')

# 绘制含沙量时序图
month = []
hanshaliang = []
liuliang = []
hanshaliang_mean = []
liuliang_mean = []

'''制作求解月平均值函数
你可以将每个月的数据平均值提取出来，
并将这些平均值仅保留在该月的第一天的行中，且将其他行的“月”列设置为空。'''
def mouth_mean(df):
    # 向前填充“月”列的缺失值
    df['月'] = df['月'].ffill()

    # 计算每个月的数据平均值
    monthly_mean = df.groupby('月')['含沙量(kg/m3) '].mean().reset_index()
    monthly_mean.rename(columns={'含沙量(kg/m3)': '平均含沙量(kg/m3)'}, inplace=True)

    # 合并平均数据到原始数据
    df = df.merge(monthly_mean, on='月')

    # 保留每个月的第一天的平均值，其他行的“月”列设置为空
    df['月'] = df.apply(lambda row: row['月'] if row['日'] == 1 else None, axis=1)

    # 将每个月的数据平均值仅保留在该月的第一天的行
    df.iloc[:,-1] = df.apply(lambda row: row.iloc[-1] if row['日'] == 1 else row.iloc[-1], axis=1)
    df.iloc[:,-2] = df.apply(lambda row: row.iloc[-2] if row['日'] == 1 else row.iloc[-2], axis=1)

    for index, row in df.iterrows():
    # 检查第二列（'date'）是否为空
        if pd.notnull(row['月']):
        # 将日期和含沙量添加到列表中
            month.append(row['月'])
            hanshaliang.append(row.iloc[-1])
            liuliang.append(row.iloc[-3])

# 运用函数
mouth_mean(shuiwen_2016)
mouth_mean(shuiwen_2017)
mouth_mean(shuiwen_2018)
mouth_mean(shuiwen_2019)
mouth_mean(shuiwen_2020)
mouth_mean(shuiwen_2021)

hanshaliang = [round(x, 2) for x in hanshaliang]

# print(month)
# print(hanshaliang)
# print(len(liuliang))

for x in range(0,12):
    hanshaliang_mean.append((hanshaliang[x]+hanshaliang[x+12]+hanshaliang[x+24]
                        +hanshaliang[x+36]+hanshaliang[x+48]+hanshaliang[x+60])/6) 
    liuliang_mean.append((liuliang[x]+liuliang[x+12]+liuliang[x+24]
                        +liuliang[x+36]+liuliang[x+48]+liuliang[x+60])/6)

# 绘制折线图
plt.rcParams['font.sans-serif'] = ['SimHei']
plt.rcParams['axes.unicode_minus'] = False  # 解决负号显示问题
plt.figure(figsize=(10, 6))
plt.plot(range(1,13),hanshaliang_mean)
plt.xlabel('月份')
plt.ylabel('平均含沙量')
plt.title('月份与平均含沙量的折线图')
plt.tight_layout()

# 显示图表
plt.show()
# 创建一个字典，将列表作为列数据
# data = {
#     '月份': month,
#     '流量(m3/s)': liuliang,
#     '含沙量(kg/m3)': hanshaliang
# }

# # 将字典转换为DataFrame
# df = pd.DataFrame(data)

# # 保存为Excel文件
# df.to_excel('output.xlsx', index=False)

