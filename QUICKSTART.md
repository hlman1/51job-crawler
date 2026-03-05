# 快速开始指南

## 第一步：安装依赖

在命令行中运行：

```bash
pip install -r requirements.txt
```

或者逐个安装：

```bash
pip install requests beautifulsoup4 pandas openpyxl lxml
```

## 第二步：测试环境

运行测试程序检查环境是否正常：

```bash
python test_scraper.py
```

如果所有测试通过，继续下一步。

## 第三步：运行爬虫

### 方式一：使用简化版（推荐）

简化版更稳定，适合新手使用：

```bash
python job_scraper_simple.py
```

### 方式二：使用完整版

完整版功能更多，但可能需要根据网站结构调整：

```bash
python job_scraper.py
```

## 第四步：查看结果

程序运行完成后，会在当前目录生成：

- `ai_jobs.xlsx` - Excel格式的数据
- `ai_jobs.csv` - CSV格式的数据（可选）

## 自定义配置

### 修改搜索关键词

编辑 `config.py` 文件：

```python
SEARCH_CONFIG = {
    'keywords': [
        '人工智能',  # 添加或修改关键词
        '机器学习',
        '你的关键词',
    ],
    'max_pages_per_keyword': 5,  # 修改抓取页数
}
```

### 修改输出文件名

```python
OUTPUT_CONFIG = {
    'excel_filename': 'my_jobs.xlsx',  # 修改文件名
    'csv_filename': 'my_jobs.csv',
}
```

### 指定搜索地区

```python
SEARCH_CONFIG = {
    'area_code': '010000',  # 北京
    # '020000': 上海
    # '030200': 广州
    # '030400': 深圳
}
```

## 常见问题解决

### 问题1：ImportError: No module named 'xxx'

**解决方法**：安装缺失的库

```bash
pip install xxx
```

### 问题2：没有抓到数据

**可能原因**：
1. 网络连接问题
2. 网站结构变化
3. 被反爬拦截

**解决方法**：
1. 运行 `python test_scraper.py` 检查
2. 减少抓取页数
3. 增加延时时间
4. 检查是否能手动访问51job网站

### 问题3：编码错误

**解决方法**：确保使用Python 3，并在程序开头添加：

```python
# -*- coding: utf-8 -*-
```

### 问题4：保存Excel失败

**解决方法**：确保已安装openpyxl

```bash
pip install openpyxl
```

## 进阶使用

### 只搜索特定关键词

修改 `job_scraper_simple.py` 中的关键词列表：

```python
keywords = [
    '机器学习工程师',
    '深度学习',
]
```

### 分析已有数据

如果你想分析已经抓取的数据：

```python
import pandas as pd

# 读取数据
df = pd.read_excel('ai_jobs.xlsx')

# 查看基本信息
print(df.info())

# 查看数据统计
print(df.describe())

# 查看地点分布
print(df['地点'].value_counts())
```

## 注意事项

1. ⏰ **建议在非高峰时段运行**，避免给服务器造成压力
2. ⚡ **控制抓取频率**，不要设置过大的页数
3. 🔒 **遵守网站规则**，仅用于学习研究
4. 💾 **定期备份数据**，避免丢失
5. 🔄 **网站结构可能变化**，如遇问题请检查选择器

## 获取帮助

如果遇到问题：

1. 先运行 `python test_scraper.py` 诊断
2. 检查控制台输出的错误信息
3. 查看 `README.md` 获取更多详细信息
4. 确保 Python 版本 >= 3.7

## 开始使用

现在你已经准备好了！运行以下命令开始抓取：

```bash
python job_scraper_simple.py
```

祝使用愉快！ 🎉
