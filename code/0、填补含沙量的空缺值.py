import pandas as pd
import numpy as np
import openpyxl

# 利用临近值补全附件1中的空缺
# 读取文件
shuiwen_2016 = pd.read_excel("./附件1.xlsx",'2016',engine='openpyxl')
shuiwen_2017 = pd.read_excel("./附件1.xlsx",'2017',engine='openpyxl')
shuiwen_2018 = pd.read_excel("./附件1.xlsx",'2018',engine='openpyxl')
shuiwen_2019 = pd.read_excel("./附件1.xlsx",'2019',engine='openpyxl')
shuiwen_2020 = pd.read_excel("./附件1.xlsx",'2020',engine='openpyxl')
shuiwen_2021 = pd.read_excel("./附件1.xlsx",'2021',engine='openpyxl')

# 利用fillna方法，用前面的值对后面的空缺值进行补充
shuiwen_2016.iloc[:,-1] = shuiwen_2016.iloc[:,-1].fillna(method='ffill')
shuiwen_2017.iloc[:,-1] = shuiwen_2017.iloc[:,-1].fillna(method='ffill')
shuiwen_2018.iloc[:,-1] = shuiwen_2018.iloc[:,-1].fillna(method='ffill')
shuiwen_2019.iloc[:,-1] = shuiwen_2019.iloc[:,-1].fillna(method='ffill')
shuiwen_2020.iloc[:,-1] = shuiwen_2020.iloc[:,-1].fillna(method='ffill')
shuiwen_2021.iloc[:,-1] = shuiwen_2021.iloc[:,-1].fillna(method='ffill')

# 保存到指定的表单函数
def save_excel_sheet(df,sheet,path):

    # 使用 openpyxl 引擎打开 Excel 文件并写入新表单
    with pd.ExcelWriter(path, engine='openpyxl', mode='a', if_sheet_exists='replace') as writer:
        # 将 DataFrame 写入指定的表单，假设表单名为 'Sheet1'
        df.to_excel(writer, sheet_name=sheet, index=False)

save_excel_sheet(shuiwen_2016,'2016','./附件1.xlsx')
save_excel_sheet(shuiwen_2017,'2017','./附件1.xlsx')
save_excel_sheet(shuiwen_2018,'2018','./附件1.xlsx')
save_excel_sheet(shuiwen_2019,'2019','./附件1.xlsx')
save_excel_sheet(shuiwen_2020,'2020','./附件1.xlsx')
save_excel_sheet(shuiwen_2021,'2021','./附件1.xlsx')


