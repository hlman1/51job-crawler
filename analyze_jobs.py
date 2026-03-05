#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
岗位数据分析工具
对抓取到的岗位数据进行深度分析
"""

import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
from collections import Counter
import re


def load_data(filename='ai_jobs.xlsx'):
    """加载数据"""
    try:
        df = pd.read_excel(filename)
        print(f"✅ 成功加载 {len(df)} 条数据")
        return df
    except Exception as e:
        print(f"❌ 加载数据失败: {str(e)}")
        return None


def parse_salary(salary_str):
    """解析薪资字符串，返回元组(最低, 最高, 单位)"""
    if pd.isna(salary_str) or salary_str == '面议':
        return None, None, None

    # 匹配 "8-12千/月" 或 "1.5-2.5万/月" 等格式
    pattern = r'(\d+(?:\.\d+)?)\s*[-~]\s*(\d+(?:\.\d+)?)([千万])?/?(\w+)?'
    match = re.search(pattern, str(salary_str))

    if match:
        min_sal = float(match.group(1))
        max_sal = float(match.group(2))
        unit = match.group(3)  # 千/万
        period = match.group(4)  # 月/年/天

        # 统一转换为千元/月
        if unit == '万':
            min_sal *= 10
            max_sal *= 10

        if period == '年':
            min_sal /= 12
            max_sal /= 12

        return min_sal, max_sal, f"{min_sal:.1f}-{max_sal:.1f}千/月"

    return None, None, None


def basic_statistics(df):
    """基础统计"""
    print("\n" + "="*60)
    print("📊 基础统计信息")
    print("="*60)

    print(f"\n总岗位数: {len(df)}")

    # 各字段统计
    for col in df.columns:
        if col in ['岗位名称', '公司名称', '地点', '学历要求', '经验要求', '薪资']:
            print(f"\n【{col}】")
            value_counts = df[col].value_counts().head(10)
            for val, count in value_counts.items():
                print(f"  {val}: {count}个")


def salary_analysis(df):
    """薪资分析"""
    print("\n" + "="*60)
    print("💰 薪资分析")
    print("="*60)

    if '薪资' not in df.columns:
        print("数据中无薪资信息")
        return

    # 解析薪资
    salaries = []
    for salary in df['薪资']:
        min_sal, max_sal, _ = parse_salary(salary)
        if min_sal and max_sal:
            salaries.append({
                '最低': min_sal,
                '最高': max_sal,
                '平均': (min_sal + max_sal) / 2
            })

    if not salaries:
        print("未能解析有效薪资数据")
        return

    salary_df = pd.DataFrame(salaries)

    print(f"\n有效薪资数据: {len(salary_df)}条")
    print(f"\n薪资统计 (单位: 千元/月):")
    print(f"  平均最低薪资: {salary_df['最低'].mean():.2f}")
    print(f"  平均最高薪资: {salary_df['最高'].mean():.2f}")
    print(f"  平均薪资: {salary_df['平均'].mean():.2f}")
    print(f"  最低薪资中位数: {salary_df['最低'].median():.2f}")
    print(f"  最高薪资中位数: {salary_df['最高'].median():.2f}")
    print(f"  薪资区间: {salary_df['最低'].min():.2f} - {salary_df['最高'].max():.2f}")

    # 薪资分布
    print(f"\n薪资段分布:")
    bins = [0, 10, 20, 30, 40, 50, 100]
    labels = ['10K以下', '10-20K', '20-30K', '30-40K', '40-50K', '50K以上']
    salary_df['薪资段'] = pd.cut(salary_df['平均'], bins=bins, labels=labels, right=False)
    salary_dist = salary_df['薪资段'].value_counts().sort_index()

    for level, count in salary_dist.items():
        print(f"  {level}: {count}个 ({count/len(salary_df)*100:.1f}%)")


def location_analysis(df):
    """地点分析"""
    print("\n" + "="*60)
    print("📍 地点分析")
    print("="*60)

    if '地点' not in df.columns:
        print("数据中无地点信息")
        return

    # 提取城市信息
    cities = []
    for location in df['地点']:
        if pd.notna(location):
            # 提取城市名（通常在开头）
            city = str(location).split('-')[0].strip()
            if city:
                cities.append(city)

    if cities:
        city_counts = Counter(cities)
        print(f"\n城市分布 TOP15:")
        for city, count in city_counts.most_common(15):
            print(f"  {city}: {count}个")


def education_analysis(df):
    """学历分析"""
    print("\n" + "="*60)
    print("🎓 学历要求分析")
    print("="*60)

    if '学历要求' not in df.columns:
        print("数据中无学历信息")
        return

    edu_counts = df['学历要求'].value_counts()
    print(f"\n学历要求分布:")
    for edu, count in edu_counts.items():
        print(f"  {edu}: {count}个 ({count/len(df)*100:.1f}%)")


def experience_analysis(df):
    """经验分析"""
    print("\n" + "="*60)
    print("💼 经验要求分析")
    print("="*60)

    if '经验要求' not in df.columns:
        print("数据中无经验信息")
        return

    exp_counts = df['经验要求'].value_counts()
    print(f"\n经验要求分布:")
    for exp, count in exp_counts.items():
        print(f"  {exp}: {count}个 ({count/len(df)*100:.1f}%)")


def skill_analysis(df):
    """技能标签分析"""
    print("\n" + "="*60)
    print("🔧 技能标签分析")
    print("="*60)

    if '标签' not in df.columns:
        print("数据中无标签信息")
        return

    # 提取所有标签
    all_tags = []
    for tags in df['标签']:
        if pd.notna(tags):
            tag_list = str(tags).split(',')
            all_tags.extend([tag.strip() for tag in tag_list if tag.strip()])

    if all_tags:
        tag_counts = Counter(all_tags)
        print(f"\n热门技能标签 TOP20:")
        for tag, count in tag_counts.most_common(20):
            print(f"  {tag}: {count}次")


def company_analysis(df):
    """公司分析"""
    print("\n" + "="*60)
    print("🏢 公司分析")
    print("="*60)

    if '公司名称' not in df.columns:
        print("数据中无公司信息")
        return

    company_counts = df['公司名称'].value_counts()
    print(f"\n招聘岗位最多的公司 TOP10:")
    print(f"共 {len(company_counts)} 家公司招聘AI相关岗位")
    for company, count in company_counts.head(10).items():
        print(f"  {company}: {count}个岗位")


def generate_report(df, output_file='analysis_report.txt'):
    """生成分析报告"""
    import sys
    from io import StringIO

    # 保存原始stdout
    original_stdout = sys.stdout

    try:
        # 将输出重定向到文件
        sys.stdout = StringIO()

        # 运行所有分析
        basic_statistics(df)
        salary_analysis(df)
        location_analysis(df)
        education_analysis(df)
        experience_analysis(df)
        skill_analysis(df)
        company_analysis(df)

        # 获取输出内容
        report_content = sys.stdout.getvalue()

        # 恢复stdout
        sys.stdout = original_stdout

        # 写入文件
        with open(output_file, 'w', encoding='utf-8') as f:
            f.write(report_content)

        print(f"✅ 分析报告已保存到 {output_file}")

        # 同时在控制台显示
        print("\n" + report_content)

    except Exception as e:
        sys.stdout = original_stdout
        print(f"❌ 生成报告失败: {str(e)}")


def main():
    """主函数"""
    print("="*60)
    print("岗位数据分析工具")
    print("="*60)

    # 加载数据
    df = load_data()

    if df is None:
        print("\n请确保 ai_jobs.xlsx 文件存在")
        return

    # 生成完整分析报告
    generate_report(df, 'analysis_report.txt')

    print("\n" + "="*60)
    print("✅ 分析完成！")
    print("="*60)


if __name__ == '__main__':
    main()
