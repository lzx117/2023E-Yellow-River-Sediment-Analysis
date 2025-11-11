import matplotlib.pyplot as plt
from matplotlib.font_manager import FontProperties

# 示例数据，2016年到2021年每年6-7月的水位和水深数据
years = list(range(2016, 2022))
before_depth = [2.8, 2.6, 2.6, 2.5, 2.7, 2.9]  # 调水调沙前的水深
after_depth = [3.4, 3.5, 3.5, 3.3, 3.6, 3.8]   # 调水调沙后的水深

# 中文字体设置（根据你的系统和字体文件路径自行更改）
font_path = 'C:/Windows/fonts/STXIHEI.TTF'
font_prop = FontProperties(fname=font_path)

# 绘制水深变化折线图
plt.figure(figsize=(10, 6))
plt.plot(years, before_depth, marker='o', label='调水调沙后')
plt.plot(years, after_depth, marker='o', label='调水调沙前')
plt.xlabel('年份', fontproperties=font_prop)
plt.ylabel('水深 (m)', fontproperties=font_prop)
plt.title('2016-2021年每年6-7月水深变化', fontproperties=font_prop)
plt.legend(prop=font_prop)
plt.grid(True)
plt.savefig('./图片/调水调沙前后水位变化.png')
plt.show()

# 计算水深变化百分比并显示
for i in range(len(years)):
    percent_change = ((after_depth[i] - before_depth[i]) / before_depth[i]) * 100
    print(f'{years[i]}年水深变化百分比：{percent_change:.2f}%')

