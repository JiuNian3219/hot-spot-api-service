# from services.zhihu import fetch_zhihu_hotspot_to_db

PLATFORM_SCHEDULE = {
    # 平台名称
    "知乎": {
        # 定时执行的函数
        "func_path": "services.zhihu.fetch_zhihu_hotspot_to_db",
        # 执行时间戳 weeks 周 days 天 hours 小时 minutes 分钟 seconds 秒
        "interval": {"minutes": 20},
        # 计划任务的 ID 自己定义，唯一
        "id": "fetch_zhihu_hotspot",
        # 计划任务的名称 自己定义
        "name": "抓取知乎热榜",
    },
    "懂车帝": {
        "func_path": "services.dongchedi.fetch_dongchedi_hotspot_to_db",
        "interval": {"minutes": 20},
        "id": "fetch_dongchedi_hotspot",
        "name": "抓取懂车帝热搜",
    },
    "腾讯新闻": {
        "func_path": "services.qqnews.fetch_qqnews_spot_to_db",
        "interval": {"minutes": 20},
        "id": "fetch_qqnews_spot",
        "name": "抓取腾讯新闻数据",
    },
    "发现报告": {
        "func_path": "services.fxbaogao.fetch_fxbaogao_hotspot_to_db",
        "interval": {"days": 1},
        "id": "fetch_fxbaogao_hotspot_day",
        "name": "抓取发现报告热点",
    },
    "澎湃新闻": {
        "func_path": "services.zhihu.fetch_thepaper_hotspot_to_db",
        "interval": {"minutes": 20},
        "id": "fetch_thepaper_hotspot",
        "name": "抓取澎湃新闻热榜",
    },
}
