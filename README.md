# 51job人工智能岗位信息爬虫系统

一个完整的51job网站AI岗位信息抓取与分析系统。

## 📁 项目结构

```
.
├── job_scraper.py          # 完整版爬虫（功能全面）
├── job_scraper_simple.py   # 简化版爬虫（推荐使用）
├── test_scraper.py         # 测试程序
├── analyze_jobs.py         # 数据分析工具
├── config.py               # 配置文件
├── requirements.txt        # 依赖库列表
├── README.md               # 本文件
├── QUICKSTART.md           # 快速开始指南
└── ai_jobs.xlsx           # 输出文件（运行后生成）
```

## 🚀 快速开始

### 1. 安装依赖

```bash
pip install -r requirements.txt
```

### 2. 测试环境

```bash
python test_scraper.py
```

### 3. 运行爬虫

**推荐使用简化版**（更稳定）：

```bash
python job_scraper_simple.py
```

或使用完整版：

```bash
python job_scraper.py
```

### 4. 分析数据

```bash
python analyze_jobs.py
```

## 📊 功能特点

### 数据抓取

- ✅ 多关键词搜索（AI、机器学习、深度学习等）
- ✅ 抓取岗位详情（名称、薪资、学历、地点等）
- ✅ 自动去重
- ✅ 随机延时防反爬
- ✅ 支持多页抓取
- ✅ 异常处理与重试

### 数据输出

- 📄 Excel格式 (.xlsx)
- 📄 CSV格式 (.csv)
- 📊 自动生成统计报告

### 数据分析

- 💰 薪资统计分析
- 📍 地点分布分析
- 🎓 学历要求分析
- 💼 经验要求分析
- 🔧 技能标签分析
- 🏢 公司招聘分析

## ⚙️ 配置说明

编辑 `config.py` 文件可以自定义：

```python
# 搜索配置
SEARCH_CONFIG = {
    'keywords': ['人工智能', 'AI', '机器学习'],  # 搜索关键词
    'max_pages_per_keyword': 3,  # 每个关键词抓取页数
    'area_code': '',  # 地区代码（空表示全国）
}

# 输出配置
OUTPUT_CONFIG = {
    'excel_filename': 'ai_jobs.xlsx',  # Excel文件名
    'csv_filename': 'ai_jobs.csv',     # CSV文件名
}

# 爬虫行为
SCRAPER_CONFIG = {
    'min_delay': 2,  # 最小延时（秒）
    'max_delay': 5,  # 最大延时（秒）
    'timeout': 30,   # 请求超时（秒）
}
```

## 📖 使用示例

### 示例1：基本使用

```bash
# 使用默认配置抓取数据
python job_scraper_simple.py
```

### 示例2：修改配置

```python
# 编辑 config.py
SEARCH_CONFIG = {
    'keywords': ['机器学习工程师', '算法工程师'],
    'max_pages_per_keyword': 5,
}
```

### 示例3：数据分析

```bash
# 运行分析工具
python analyze_jobs.py

# 输出文件：analysis_report.txt
```

## 🔧 依赖库

- **requests** - HTTP请求
- **beautifulsoup4** - HTML解析
- **pandas** - 数据处理
- **openpyxl** - Excel操作
- **lxml** - XML/HTML解析
- **matplotlib** - 数据可视化

## 📋 输出字段说明

| 字段 | 说明 | 示例 |
|------|------|------|
| 岗位名称 | 职位名称 | 机器学习工程师 |
| 公司名称 | 招聘公司 | XX科技有限公司 |
| 薪资 | 薪资范围 | 15-25千/月 |
| 地点 | 工作地点 | 北京-朝阳 |
| 学历要求 | 学历要求 | 本科 |
| 经验要求 | 经验要求 | 3-5年 |
| 标签 | 职位标签 | AI,算法,Python |
| 福利 | 福利待遇 | 五险一金,带薪年假 |

## ⚠️ 注意事项

1. **合法使用**：仅用于学习研究，遵守robots.txt和法律法规
2. **请求频率**：已设置延时，不要修改过小
3. **数据使用**：不得用于商业用途
4. **网站变化**：网站结构可能更新，如遇问题请检查选择器

## 🐛 常见问题

### Q1: 没有抓到数据？

**A**: 可能原因：
- 网站结构变化
- 网络连接问题
- 被反爬拦截

**解决方法**：
```bash
# 1. 运行测试
python test_scraper.py

# 2. 减少抓取页数
# 修改 config.py 中的 max_pages_per_keyword

# 3. 增加延时
# 修改 config.py 中的 min_delay 和 max_delay
```

### Q2: 如何指定地区？

**A**: 编辑 `config.py`：

```python
SEARCH_CONFIG = {
    'area_code': '010000',  # 北京
    # '020000': 上海
    # '030200': 广州
    # '030400': 深圳
}
```

### Q3: 如何添加新的关键词？

**A**: 编辑 `config.py`：

```python
SEARCH_CONFIG = {
    'keywords': [
        '你的关键词1',
        '你的关键词2',
    ],
}
```

## 📞 获取帮助

1. 查看 [QUICKSTART.md](QUICKSTART.md) 快速开始指南
2. 运行 `python test_scraper.py` 诊断问题
3. 查看控制台输出的错误信息

## 📄 许可证

本项目仅供学习交流使用，请勿用于商业用途。使用本软件时请遵守相关法律法规和网站服务条款。

## 🙏 致谢

感谢51job网站提供数据接口。

---

**开始使用**：运行 `python job_scraper_simple.py`

**文档**：查看 [QUICKSTART.md](QUICKSTART.md) 获取详细说明
