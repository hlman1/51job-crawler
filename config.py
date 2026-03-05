#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
爬虫配置文件
用户可以在这里修改爬虫参数
"""

# 搜索配置
SEARCH_CONFIG = {
    # 搜索关键词列表
    'keywords': [
        '人工智能',
        'AI',
        '机器学习',
        '深度学习',
        '算法工程师',
        '数据挖掘',
        '自然语言处理',
        'NLP',
        '计算机视觉',
        'CV',
        '图像识别',
        '语音识别',
        '智能算法',
    ],

    # 每个关键词抓取的页数
    'max_pages_per_keyword': 3,

    # 地区代码 (可选，留空表示全国)
    # 常见地区代码:
    # '010000': 北京
    # '020000': 上海
    # '030200': 广州
    # '030400': 深圳
    'area_code': '',

    # 是否抓取详情页 (True会获取更多信息但速度较慢)
    'fetch_detail': False,
}

# 输出配置
OUTPUT_CONFIG = {
    # 输出文件名
    'excel_filename': 'ai_jobs.xlsx',
    'csv_filename': 'ai_jobs.csv',

    # 是否保存CSV格式
    'save_csv': True,

    # 是否保存Excel格式
    'save_excel': True,
}

# 爬虫行为配置
SCRAPER_CONFIG = {
    # 请求延时范围 (秒)
    'min_delay': 2,
    'max_delay': 5,

    # 请求超时时间 (秒)
    'timeout': 30,

    # 重试次数
    'max_retries': 3,

    # 是否使用代理 (留空表示不使用)
    'proxy': '',

    # User-Agent
    'user_agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
}

# 日志配置
LOG_CONFIG = {
    # 是否显示详细日志
    'verbose': True,

    # 是否保存日志文件
    'save_log': True,

    # 日志文件名
    'log_filename': 'scraper.log',
}
