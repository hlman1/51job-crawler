# 51job爬虫项目 - AI对话记忆

## 项目概述

这是一个51job网站（https://www.51job.com）的AI相关岗位信息爬虫系统。

### 项目结构
```
├── job_scraper.py          # 完整版爬虫（功能全面）
├── job_scraper_simple.py   # 简化版爬虫（推荐使用）
├── test_scraper.py         # 测试程序
├── analyze_jobs.py         # 数据分析工具
├── config.py               # 配置文件
├── requirements.txt        # 依赖库列表
├── README.md               # 项目说明文档
├── QUICKSTART.md           # 快速开始指南
└── CLAUDE.md               # 本文件 - AI对话记忆
```

### 技术栈
- **语言**: Python 3.7+
- **HTTP请求**: requests
- **HTML解析**: BeautifulSoup4, lxml
- **数据处理**: pandas
- **Excel导出**: openpyxl
- **数据可视化**: matplotlib

### 核心功能
1. **多关键词搜索**: 支持AI、机器学习、深度学习等多个关键词
2. **岗位信息抓取**: 岗位名称、薪资、学历、地点、经验要求等
3. **数据去重**: 自动去除重复岗位
4. **防反爬**: 随机延时、请求头伪装
5. **数据导出**: Excel (.xlsx) 和 CSV 格式
6. **数据分析**: 薪资、地点、学历、经验等维度的统计分析

## 配置说明

### 搜索配置 (config.py)
```python
SEARCH_CONFIG = {
    'keywords': [...],              # 搜索关键词列表
    'max_pages_per_keyword': 3,     # 每个关键词抓取页数
    'area_code': '',                # 地区代码（空=全国）
    'fetch_detail': False,          # 是否抓取详情页
}
```

### 爬虫行为配置
```python
SCRAPER_CONFIG = {
    'min_delay': 2,      # 最小延时（秒）
    'max_delay': 5,      # 最大延时（秒）
    'timeout': 30,       # 请求超时（秒）
    'max_retries': 3,    # 重试次数
}
```

### 输出配置
```python
OUTPUT_CONFIG = {
    'excel_filename': 'ai_jobs.xlsx',
    'csv_filename': 'ai_jobs.csv',
    'save_csv': True,
    'save_excel': True,
}
```

## 使用方法

### 基本使用
```bash
# 安装依赖
pip install -r requirements.txt

# 测试环境
python test_scraper.py

# 运行简化版爬虫（推荐）
python job_scraper_simple.py

# 运行完整版爬虫
python job_scraper.py

# 数据分析
python analyze_jobs.py
```

### 两个版本的区别
- **job_scraper_simple.py**: 更稳定，使用多种选择器策略，适合新手
- **job_scraper.py**: 功能更全面，包含薪资解析、详情页抓取等高级功能

## 关键代码位置

### SimpleJobScraper 类 (job_scraper_simple.py)
- `search_jobs_by_keyword()` - [job_scraper_simple.py:28](job_scraper_simple.py#L28) 根据关键词搜索
- `parse_html_content()` - [job_scraper_simple.py:79](job_scraper_simple.py#L79) 解析HTML内容
- `extract_job_info()` - [job_scraper_simple.py:116](job_scraper_simple.py#L116) 提取单个岗位信息
- `remove_duplicates()` - [job_scraper_simple.py:211](job_scraper_simple.py#L211) 数据去重
- `save_to_excel()` - [job_scraper_simple.py:240](job_scraper_simple.py#L240) 保存为Excel

### Job51Scraper 类 (job_scraper.py)
- `search_jobs()` - [job_scraper.py:39](job_scraper.py#L39) 搜索岗位
- `parse_job_list()` - [job_scraper.py:98](job_scraper.py#L98) 解析岗位列表
- `get_job_detail()` - [job_scraper.py:168](job_scraper.py#L168) 获取岗位详情
- `parse_salary()` - [job_scraper.py:240](job_scraper.py#L240) 解析薪资字符串
- `save_to_excel()` - [job_scraper.py:279](job_scraper.py#L279) 保存为Excel
- `analyze_jobs()` - [job_scraper.py:304](job_scraper.py#L304) 分析岗位数据

## 常见问题

### 1. 网站结构变化
51job网站经常更新，CSS选择器可能失效。解决方案：
- 运行 `test_scraper.py` 诊断问题
- 检查浏览器开发者工具中的实际class名称
- 更新选择器列表（多个选择器策略）

### 2. 反爬机制
- 已实现随机延时（3-6秒）
- 使用真实浏览器User-Agent
- 建议在非高峰时段运行
- 不要设置过大的抓取页数

### 3. 数据字段
抓取的数据字段包括：
- 岗位名称
- 公司名称
- 薪资
- 地点
- 学历要求
- 经验要求
- 标签/关键词
- 福利待遇
- 详情链接

## 开发建议

### 添加新功能时的考虑点
1. **防反爬**: 任何新功能都要考虑请求频率
2. **错误处理**: 网络请求必须有异常处理
3. **数据验证**: 检查抓取的数据是否完整
4. **日志记录**: 便于调试和问题追踪

### 代码风格
- 使用类型提示 (typing)
- 函数和类添加docstring
- 遵循PEP 8规范
- 关键步骤添加注释

## 法律声明

本项目仅供学习研究使用，请遵守：
1. robots.txt规定
2. 中华人民共和国网络安全法
3. 51job网站服务条款
4. 不得用于商业用途

---

**更新日期**: 2026-03-05

**项目状态**: 活跃维护中
