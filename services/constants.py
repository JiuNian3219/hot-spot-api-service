# 平台及其相关信息的统一配置

PLATFORM_CONFIG = {
    "微博": {
        "id": "weibo",
        "sections": {
            "置顶": "top",
            "热搜": "hot",
        }
    },
    "36氪": {
        "id": "36kr",
        "sections": {
            "快讯": "flash",
            "最新资讯": "latest",
            "综合榜": "zonghe",
            "人气榜": "hot",
            "收藏榜": "bookmark"
        }
    },
    "少数派": {
        "id": "sspai",
        "sections": {
            "推荐": "recommend",
            "最新": "latest",
        }
    },
    "知乎": {
        "id": "zhihu",
        "sections": {
            "热榜": "hot",
        }
    },
    "百度贴吧": {
        "id": "baidutieba",
        "sections": {
            "热议榜": "hot",
        }
    },
    "抖音热搜": {
        "id": "douyin",
        "sections": {
            "热榜": "hot",
        }
    },
    "IT之家": {
        "id": "ithome",
        "sections": {
            "最新": "latest",
            "热评榜": "hot",
            "日榜": "daily",
            "周榜": "weekly",
            "月榜": "monthly",
        }
    },
    "澎湃新闻": {
        "id": "thepaper",
        "sections": {
            "热榜": "hot",
        }
    },
    "腾讯新闻": {
        "id": "qqnews",
        "sections": {
            "置顶": "top",
            "热点": "hot",
            "热问": "hot_qa"
        }
    },
    "小饭桌": {
        "id": "xfz",
        "sections": {
            "热点": "hot",
            "最新资讯": "latest",
        }
    },
    "发现报告": {
        "id": "fxbaogao",
        "sections": {
            "日榜": "daily",
            "周榜": "weekly",
            "月榜": "monthly",
        }
    },
    "懂车帝": {
        "id": "dongchedi",
        "sections": {
            "热搜": "hot",
        }
    }
}

# 抓取数据中能够提取的数据库基础字段
HOTSPOTS_TABLE_BASE_FIELDS = set(["order", "title", "url"])

# 
REDIS_PREFIX = "platform:crawl_at:"