#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
51job人工智能岗位信息爬虫 - 简化版
使用更灵活的解析方式，提高成功率
"""

import requests
from bs4 import BeautifulSoup
import pandas as pd
import time
import random
import re
from typing import List, Dict


class SimpleJobScraper:
    """简化的51job爬虫"""

    def __init__(self):
        self.base_url = "https://www.51job.com"
        self.headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
            'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8',
            'Accept-Language': 'zh-CN,zh;q=0.9',
        }

    def search_jobs_by_keyword(self, keyword: str, max_pages: int = 3) -> List[Dict]:
        """
        根据关键词搜索岗位

        Args:
            keyword: 搜索关键词
            max_pages: 最大抓取页数
        """
        jobs = []
        print(f"\n开始搜索关键词: {keyword}")

        for page in range(1, max_pages + 1):
            try:
                print(f"正在抓取第 {page}/{max_pages} 页...")

                # 构建搜索URL
                url = f"https://search.51job.com/list/{keyword}"

                params = {
                    'keyword': keyword,
                    'curr_page': page,
                    'fromJs': '1'
                }

                response = requests.get(
                    url,
                    params=params,
                    headers=self.headers,
                    timeout=30
                )

                if response.status_code == 200:
                    page_jobs = self.parse_html_content(response.text)
                    jobs.extend(page_jobs)
                    print(f"  本页找到 {len(page_jobs)} 个岗位")

                    if len(page_jobs) == 0:
                        print("  本页无数据，停止抓取")
                        break

                    # 延时避免请求过快
                    time.sleep(random.uniform(3, 6))
                else:
                    print(f"  请求失败: HTTP {response.status_code}")

            except Exception as e:
                print(f"  抓取出错: {str(e)}")
                continue

        return jobs

    def parse_html_content(self, html: str) -> List[Dict]:
        """
        解析HTML内容 - 使用多种选择器策略
        """
        jobs = []
        soup = BeautifulSoup(html, 'html.parser')

        # 尝试多种可能的选择器
        selectors = [
            ('div', {'class': 'el'}),
            ('div', {'class': 'job_item'}),
            ('li', {'class': 'el'}),
            ('div', {'class': 'j_joblist'}),
        ]

        job_items = []
        for tag, attrs in selectors:
            items = soup.find_all(tag, attrs)
            if items:
                job_items = items
                print(f"  使用选择器: {tag} {attrs}")
                break

        if not job_items:
            # 如果都找不到，尝试查找所有包含链接的div
            job_items = soup.find_all('div', class_=re.compile(r'job|item|list', re.I))

        for item in job_items:
            try:
                job_info = self.extract_job_info(item)
                if job_info and job_info.get('岗位名称'):
                    jobs.append(job_info)
            except Exception as e:
                continue

        return jobs

    def extract_job_info(self, item) -> Dict:
        """从单个岗位元素中提取信息"""
        job_info = {}

        # 提取岗位名称和链接
        title_selectors = [
            ('a', {'class': 'jname'}),
            ('a', {'class': 'job_name'}),
            ('span', {'class': 'title'}),
            ('h3', {}),
            ('a', {}),
        ]

        for tag, attrs in title_selectors:
            title_elem = item.find(tag, attrs)
            if title_elem:
                job_info['岗位名称'] = title_elem.get('title') or title_elem.text.strip()
                job_info['详情链接'] = title_elem.get('href', '')
                if job_info['岗位名称']:
                    break

        if not job_info.get('岗位名称'):
            return None

        # 提取公司名称
        company_selectors = [
            ('a', {'class': 'cname'}),
            ('a', {'class': 'company_name'}),
            ('span', {'class': 'company'}),
            ('p', {'class': 'company'}),
        ]

        for tag, attrs in company_selectors:
            company_elem = item.find(tag, attrs)
            if company_elem:
                job_info['公司名称'] = company_elem.get('title') or company_elem.text.strip()
                break

        # 提取薪资
        salary_selectors = [
            ('span', {'class': 'sal'}),
            ('span', {'class': 'salary'}),
            ('p', {'class': 'sal'}),
        ]

        for tag, attrs in salary_selectors:
            salary_elem = item.find(tag, attrs)
            if salary_elem:
                job_info['薪资'] = salary_elem.text.strip()
                break

        # 提取地点
        location_selectors = [
            ('span', {'class': 'ltype'}),
            ('span', {'class': 'location'}),
            ('p', {'class': 'area'}),
        ]

        for tag, attrs in location_selectors:
            loc_elem = item.find(tag, attrs)
            if loc_elem:
                job_info['地点'] = loc_elem.text.strip()
                break

        # 提取学历要求
        edu_selectors = [
            ('span', {'class': 'edu'}),
            ('span', {'class': 'education'}),
        ]

        for tag, attrs in edu_selectors:
            edu_elem = item.find(tag, attrs)
            if edu_elem:
                job_info['学历要求'] = edu_elem.text.strip()
                break

        # 提取经验要求
        exp_selectors = [
            ('span', {'class': 'exp'}),
            ('span', {'class': 'experience'}),
        ]

        for tag, attrs in exp_selectors:
            exp_elem = item.find(tag, attrs)
            if exp_elem:
                job_info['经验要求'] = exp_elem.text.strip()
                break

        # 提取标签/关键词
        tag_elems = item.find_all('span', class_='tag')
        if tag_elems:
            job_info['标签'] = ', '.join([t.text.strip() for t in tag_elems])

        return job_info

    def remove_duplicates(self, jobs: List[Dict]) -> List[Dict]:
        """去重"""
        seen = set()
        unique_jobs = []

        for job in jobs:
            key = (
                job.get('岗位名称', ''),
                job.get('公司名称', ''),
                job.get('地点', '')
            )
            if key not in seen and key[0]:
                seen.add(key)
                unique_jobs.append(job)

        return unique_jobs

    def save_to_csv(self, jobs: List[Dict], filename: str = 'ai_jobs.csv'):
        """保存到CSV"""
        if not jobs:
            print("没有数据可保存")
            return None

        df = pd.DataFrame(jobs)
        df.to_csv(filename, index=False, encoding='utf-8-sig')
        print(f"\n数据已保存到 {filename}")
        print(f"共保存 {len(df)} 条记录")
        return df

    def save_to_excel(self, jobs: List[Dict], filename: str = 'ai_jobs.xlsx'):
        """保存到Excel"""
        if not jobs:
            print("没有数据可保存")
            return None

        df = pd.DataFrame(jobs)
        df.to_excel(filename, index=False, engine='openpyxl')
        print(f"\n数据已保存到 {filename}")
        print(f"共保存 {len(df)} 条记录")
        return df

    def analyze_data(self, df: pd.DataFrame):
        """数据分析"""
        print("\n" + "="*60)
        print("数据分析报告")
        print("="*60)

        print(f"\n📊 总岗位数: {len(df)}")

        # 地点分布
        if '地点' in df.columns:
            print(f"\n📍 地点分布 TOP5:")
            locations = df['地点'].value_counts().head(5)
            for loc, count in locations.items():
                print(f"  {loc}: {count}个")

        # 学历分布
        if '学历要求' in df.columns:
            print(f"\n🎓 学历要求分布:")
            education = df['学历要求'].value_counts()
            for edu, count in education.items():
                print(f"  {edu}: {count}个")

        # 经验分布
        if '经验要求' in df.columns:
            print(f"\n💼 经验要求分布:")
            experience = df['经验要求'].value_counts().head(5)
            for exp, count in experience.items():
                print(f"  {exp}: {count}个")

        # 薪资分析
        if '薪资' in df.columns:
            print(f"\n💰 薪资分布:")
            salaries = df['薪资'].value_counts().head(5)
            for sal, count in salaries.items():
                print(f"  {sal}: {count}个")


def main():
    """主程序"""
    print("="*60)
    print("51job AI岗位信息爬虫 - 简化版")
    print("="*60)

    scraper = SimpleJobScraper()

    # AI相关关键词
    keywords = [
        '人工智能',
        'AI',
        '机器学习',
        '深度学习',
        '算法工程师',
    ]

    all_jobs = []

    for keyword in keywords:
        jobs = scraper.search_jobs_by_keyword(keyword, max_pages=2)
        all_jobs.extend(jobs)

        # 关键词之间延时
        if jobs:
            time.sleep(random.uniform(5, 10))

    if all_jobs:
        # 去重
        unique_jobs = scraper.remove_duplicates(all_jobs)
        print(f"\n去重后剩余 {len(unique_jobs)} 个岗位")

        # 保存数据
        df = scraper.save_to_excel(unique_jobs, 'ai_jobs.xlsx')
        scraper.save_to_csv(unique_jobs, 'ai_jobs.csv')

        # 分析数据
        if df is not None:
            scraper.analyze_data(df)

        print("\n" + "="*60)
        print("✅ 爬取完成！")
        print("="*60)
    else:
        print("\n❌ 未找到任何岗位数据")
        print("可能原因:")
        print("  1. 网站结构发生变化")
        print("  2. 网络连接问题")
        print("  3. 被反爬机制拦截")


if __name__ == '__main__':
    main()
