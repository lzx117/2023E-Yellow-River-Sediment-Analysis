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
day = []
hanshaliang = []
liuliang = []
# 取数据函数
def take_data(df):
    for index, row in df.iterrows():
    # 检查第二列（'date'）是否为空
        if pd.notnull(row['日']):
        # 将日期和含沙量添加到列表中
            day.append(row['日'])
            hanshaliang.append(row['含沙量(kg/m3) '])
            liuliang.append(row['流量(m3/s)'])



# take_data(shuiwen_2016)
# take_data(shuiwen_2017)
# take_data(shuiwen_2018)
# take_data(shuiwen_2019)
# take_data(shuiwen_2020)
# take_data(shuiwen_2021)

# print(len(day),len(hanshaliang))
# 利用标准差踢去离群值
def remove_outliers(data, threshold=3):
    """
    使用标准差法剔除离群值
    
    参数:
    data (list): 包含数值的列表
    threshold (float): 离群值的阈值（通常为3倍标准差）
    
    返回:
    list: 剔除离群值后的列表
    """
    # 计算均值和标准差
    mean = np.mean(data)
    std_dev = np.std(data)

    # 剔除离群值
    filtered_data = [x for x in data if (mean - threshold * std_dev <= x <= mean + threshold * std_dev)]
    
    return filtered_data

# 使用标准差法剔除离群值
hanshaliang = remove_outliers(hanshaliang)
liuliang= remove_outliers(liuliang)

# all_hanshaliang = 0
# for i in hanshaliang:
#     all_hanshaliang = all_hanshaliang+i
# mean_hanshaliang = all_hanshaliang/len(hanshaliang)

# all_liuliang = 0
# for i in liuliang:
#     all_liuliang = all_liuliang+i
# mean_liuliang = all_liuliang/len(liuliang)

# shatongliang = round(mean_hanshaliang*mean_liuliang,0)
# print(shatongliang)

stl_list = [424,497,4799,5341,6894,4838]
year_list = [2016,2017,2018,2019,2020,2021]

plt.xticks(range(6),year_list,rotation=45)
plt.figure(figsize=(15, 8))# 显示窗口大小
plt.rcParams['font.sans-serif'] = ['SimHei']# 中文显示
plt.xlabel('年份')
plt.ylabel('平均含沙量')
plt.title('平均含沙量与年份折线图')

plt.plot(range(6),stl_list)
plt.savefig('./图片/平均含沙量与年份折线图.png')
plt.show()