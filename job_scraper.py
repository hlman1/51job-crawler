#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
51job人工智能岗位信息爬虫
抓取岗位名称、薪资、学历、地点、公司信息等
"""

import requests
from bs4 import BeautifulSoup
import pandas as pd
import time
import random
from urllib.parse import urljoin
import re
from typing import List, Dict
import json

class Job51Scraper:
    """51job爬虫类"""

    def __init__(self):
        self.base_url = "https://www.51job.com"
        self.search_url = "https://search.51job.com/list"
        self.headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
            'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,*/*;q=0.8',
            'Accept-Language': 'zh-CN,zh;q=0.9,en;q=0.8',
            'Accept-Encoding': 'gzip, deflate, br',
            'Connection': 'keep-alive',
            'Upgrade-Insecure-Requests': '1'
        }
        self.session = requests.Session()
        self.session.headers.update(self.headers)

    def get_random_delay(self):
        """随机延时，避免频繁请求"""
        return random.uniform(2, 5)

    def search_jobs(self, keyword: str, pages: int = 10) -> List[Dict]:
        """
        搜索岗位

        Args:
            keyword: 搜索关键词
            pages: 抓取页数

        Returns:
            岗位信息列表
        """
        jobs = []

        # AI相关关键词列表
        ai_keywords = ['人工智能', 'AI', '机器学习', '深度学习', '算法工程师',
                      '数据挖掘', '自然语言处理', 'NLP', '计算机视觉', 'CV',
                      '图像识别', '语音识别', '智能算法', '深度神经网络']

        for keyword in ai_keywords:
            print(f"\n正在搜索关键词: {keyword}")

            for page in range(1, pages + 1):
                try:
                    print(f"正在抓取第 {page}/{pages} 页...")

                    # 构建搜索参数
                    params = {
                        'keyword': keyword,
                        'fromJs': '1',
                        'jobarea': '',  # 地区，空表示全国
                        'curr_page': page
                    }

                    response = self.session.get(
                        self.search_url,
                        params=params,
                        timeout=30
                    )

                    if response.status_code == 200:
                        page_jobs = self.parse_job_list(response.text)
                        jobs.extend(page_jobs)
                        print(f"本页找到 {len(page_jobs)} 个岗位")

                        # 随机延时
                        time.sleep(self.get_random_delay())
                    else:
                        print(f"请求失败，状态码: {response.status_code}")

                except Exception as e:
                    print(f"抓取出错: {str(e)}")
                    continue

        # 去重
        unique_jobs = self.remove_duplicates(jobs)
        print(f"\n总共找到 {len(unique_jobs)} 个唯一岗位")

        return unique_jobs

    def parse_job_list(self, html: str) -> List[Dict]:
        """
        解析岗位列表页

        Args:
            html: 页面HTML内容

        Returns:
            岗位信息列表
        """
        jobs = []
        soup = BeautifulSoup(html, 'html.parser')

        # 查找岗位列表项（51job的class名称可能会变化）
        job_items = soup.find_all('div', class_='el')

        for item in job_items:
            try:
                job_info = {}

                # 岗位名称和链接
                title_tag = item.find('a', class_='jname')
                if title_tag:
                    job_info['岗位名称'] = title_tag.get('title', '').strip()
                    job_info['详情链接'] = title_tag.get('href', '').strip()
                else:
                    continue

                # 公司名称
                company_tag = item.find('a', class_='cname')
                if company_tag:
                    job_info['公司名称'] = company_tag.get('title', '').strip()

                # 薪资
                salary_tag = item.find('span', class_='sal')
                if salary_tag:
                    job_info['薪资'] = salary_tag.text.strip()

                # 地点
                location_tag = item.find('span', class_='ltype')
                if location_tag:
                    job_info['地点'] = job_info['地点'] = location_tag.text.strip()

                # 学历要求
                edu_tag = item.find('span', class_='edu')
                if edu_tag:
                    job_info['学历要求'] = edu_tag.text.strip()

                # 经验要求
                exp_tag = item.find('span', class_='exp')
                if exp_tag:
                    job_info['经验要求'] = exp_tag.text.strip()

                # 标签
                tags = item.find_all('span', class_='tag')
                job_info['标签'] = ', '.join([tag.text.strip() for tag in tags])

                # 福利
                welfare_tags = item.find_all('span', class_='welfare')
                job_info['福利'] = ', '.join([tag.text.strip() for tag in welfare_tags])

                if job_info.get('岗位名称'):
                    jobs.append(job_info)

            except Exception as e:
                print(f"解析岗位时出错: {str(e)}")
                continue

        return jobs

    def get_job_detail(self, job_url: str) -> Dict:
        """
        获取岗位详情

        Args:
            job_url: 岗位详情页URL

        Returns:
            岗位详情信息
        """
        try:
            response = self.session.get(job_url, timeout=30)

            if response.status_code == 200:
                soup = BeautifulSoup(response.text, 'html.parser')

                detail_info = {}

                # 岗位描述
                job_desc = soup.find('div', class_='job-detail')
                if job_desc:
                    detail_info['岗位描述'] = job_desc.text.strip()

                # 公司规模
                company_scale = soup.find('span', class_='company-scale')
                if company_scale:
                    detail_info['公司规模'] = company_scale.text.strip()

                # 公司性质
                company_type = soup.find('span', class_='company-type')
                if company_type:
                    detail_info['公司性质'] = company_type.text.strip()

                # 公司行业
                company_industry = soup.find('span', class_='company-industry')
                if company_industry:
                    detail_info['公司行业'] = company_industry.text.strip()

                return detail_info

        except Exception as e:
            print(f"获取详情页出错: {str(e)}")

        return {}

    def remove_duplicates(self, jobs: List[Dict]) -> List[Dict]:
        """
        去除重复岗位

        Args:
            jobs: 岗位列表

        Returns:
            去重后的岗位列表
        """
        seen = set()
        unique_jobs = []

        for job in jobs:
            # 使用岗位名称+公司名称+地点作为唯一标识
            key = (
                job.get('岗位名称', ''),
                job.get('公司名称', ''),
                job.get('地点', '')
            )

            if key not in seen:
                seen.add(key)
                unique_jobs.append(job)

        return unique_jobs

    def parse_salary(self, salary_str: str) -> tuple:
        """
        解析薪资字符串

        Args:
            salary_str: 薪资字符串，如 "8-12千/月"

        Returns:
            (最低薪资, 最高薪资, 单位)
        """
        if not salary_str or salary_str == '面议':
            return (None, None, None)

        try:
            # 匹配数字范围
            pattern = r'(\d+(?:\.\d+)?)\s*[-~]\s*(\d+(?:\.\d+)?)([千万])?/?(\w+)?'
            match = re.search(pattern, salary_str)

            if match:
                min_sal = float(match.group(1))
                max_sal = float(match.group(2))
                unit = match.group(3)  # 千/万
                period = match.group(4)  # 月/年/天

                # 转换为千元/月
                if unit == '万':
                    min_sal *= 10
                    max_sal *= 10

                if period == '年':
                    min_sal /= 12
                    max_sal /= 12

                return (min_sal, max_sal, salary_str)
        except:
            pass

        return (None, None, salary_str)

    def save_to_excel(self, jobs: List[Dict], filename: str = 'ai_jobs.xlsx'):
        """
        保存数据到Excel文件

        Args:
            jobs: 岗位列表
            filename: 输出文件名
        """
        if not jobs:
            print("没有数据可保存")
            return

        df = pd.DataFrame(jobs)

        # 添加薪资分析列
        df['最低薪资(千/月)'] = df['薪资'].apply(lambda x: self.parse_salary(str(x))[0])
        df['最高薪资(千/月)'] = df['薪资'].apply(lambda x: self.parse_salary(str(x))[1])

        # 保存到Excel
        df.to_excel(filename, index=False, engine='openpyxl')
        print(f"\n数据已保存到 {filename}")
        print(f"共保存 {len(df)} 条记录")

        return df

    def analyze_jobs(self, df: pd.DataFrame):
        """
        分析岗位数据

        Args:
            df: 岗位数据DataFrame
        """
        print("\n" + "="*60)
        print("岗位数据分析")
        print("="*60)

        # 基本信息
        print(f"\n总岗位数: {len(df)}")

        # 地点分布
        if '地点' in df.columns:
            print("\n地点分布 TOP10:")
            print(df['地点'].value_counts().head(10))

        # 学历要求分布
        if '学历要求' in df.columns:
            print("\n学历要求分布:")
            print(df['学历要求'].value_counts())

        # 经验要求分布
        if '经验要求' in df.columns:
            print("\n经验要求分布:")
            print(df['经验要求'].value_counts())

        # 薪资统计
        if '最低薪资(千/月)' in df.columns:
            valid_salaries = df[df['最低薪资(千/月)'].notna()]
            if len(valid_salaries) > 0:
                print("\n薪资统计 (单位: 千元/月):")
                print(f"平均最低薪资: {valid_salaries['最低薪资(千/月)'].mean():.2f}")
                print(f"平均最高薪资: {valid_salaries['最高薪资(千/月)'].mean():.2f}")
                print(f"最高薪资: {valid_salaries['最高薪资(千/月)'].max():.2f}")
                print(f"最低薪资: {valid_salaries['最低薪资(千/月)'].min():.2f}")


def main():
    """主函数"""
    print("="*60)
    print("51job人工智能岗位信息爬虫")
    print("="*60)

    scraper = Job51Scraper()

    # 搜索岗位
    print("\n开始搜索AI相关岗位...")
    jobs = scraper.search_jobs(keyword='AI', pages=5)  # 可以调整页数

    if jobs:
        # 保存数据
        df = scraper.save_to_excel(jobs, 'ai_jobs.xlsx')

        # 分析数据
        scraper.analyze_jobs(df)

        print("\n" + "="*60)
        print("爬取完成！")
        print("="*60)
    else:
        print("\n未找到任何岗位数据")


if __name__ == '__main__':
    main()
