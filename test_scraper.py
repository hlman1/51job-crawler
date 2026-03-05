#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
爬虫测试程序
用于测试网络连接和基本功能
"""

import requests
import sys


def test_network():
    """测试网络连接"""
    print("测试网络连接...")
    try:
        response = requests.get(
            "https://www.51job.com",
            headers={'User-Agent': 'Mozilla/5.0'},
            timeout=10
        )
        print(f"✅ 网络连接正常 (状态码: {response.status_code})")
        return True
    except Exception as e:
        print(f"❌ 网络连接失败: {str(e)}")
        return False


def test_dependencies():
    """测试依赖库"""
    print("\n检查依赖库...")

    required = {
        'requests': 'requests',
        'bs4': 'beautifulsoup4',
        'pandas': 'pandas',
        'openpyxl': 'openpyxl'
    }

    missing = []
    for module, package in required.items():
        try:
            __import__(module)
            print(f"  ✅ {package}")
        except ImportError:
            print(f"  ❌ {package} (未安装)")
            missing.append(package)

    if missing:
        print(f"\n缺少依赖库，请运行: pip install {' '.join(missing)}")
        return False

    return True


def test_search():
    """测试搜索功能"""
    print("\n测试搜索功能...")

    try:
        from job_scraper_simple import SimpleJobScraper

        scraper = SimpleJobScraper()
        jobs = scraper.search_jobs_by_keyword('AI', max_pages=1)

        if jobs:
            print(f"✅ 搜索功能正常，找到 {len(jobs)} 个岗位")
            print(f"\n示例岗位:")
            for i, job in enumerate(jobs[:3], 1):
                print(f"  {i}. {job.get('岗位名称', 'N/A')} - {job.get('公司名称', 'N/A')}")
            return True
        else:
            print("⚠️  搜索功能正常但未找到数据")
            print("可能原因: 网站结构变化或关键词无结果")
            return False

    except Exception as e:
        print(f"❌ 搜索功能测试失败: {str(e)}")
        import traceback
        traceback.print_exc()
        return False


def main():
    """主测试函数"""
    print("="*60)
    print("51job爬虫测试程序")
    print("="*60)

    results = []

    # 测试网络
    results.append(test_network())

    # 测试依赖
    results.append(test_dependencies())

    # 如果网络和依赖都正常，测试搜索
    if all(results):
        results.append(test_search())

    print("\n" + "="*60)
    if all(results):
        print("✅ 所有测试通过！可以开始使用爬虫了")
        print("\n运行命令:")
        print("  python job_scraper.py    # 完整版")
        print("  python job_scraper_simple.py  # 简化版")
    else:
        print("❌ 部分测试未通过，请根据提示解决问题")
    print("="*60)


if __name__ == '__main__':
    main()
