# from services.zhihu import fetch_zhihu_hotspot_to_db

PLATFORM_SCHEDULE = {
  # 平台名称
  "知乎": {
    # 定时执行的函数
    "func_path": "services.zhihu.fetch_zhihu_hotspot_to_db",
    # 执行时间戳 weeks 周 days 天 hours 小时 minutes 分钟 seconds 秒
    "interval": { "minutes": 20 },
    # 计划任务的 ID 自己定义，唯一
    "id": "fetch_zhihu_hotspot",
    # 计划任务的名称 自己定义
    "name": "抓取知乎热榜",
  },

}
PLATFORM_SCHEDULE_day = {
  # 平台名称
  "发现报告": {
    # 定时执行的函数
    "func_path": "services.fxbaogao.fetch_fxbaogao_hotspot_to_db_day",
    # 执行时间戳 weeks 周 days 天 hours 小时 minutes 分钟 seconds 秒
    "interval": { "days": 1 },
    # 计划任务的 ID 自己定义，唯一
    "id": "fetch_fxbaogao_hotspot_day",
    # 计划任务的名称 自己定义
    "name": "抓取发现报告日榜",
  },

}
PLATFORM_SCHEDULE_week = {
  # 平台名称
  "发现报告": {
    # 定时执行的函数
    "func_path": "services.fxbaogao.fetch_fxbaogao_hotspot_to_db_week",
    # 执行时间戳 weeks 周 days 天 hours 小时 minutes 分钟 seconds 秒
    "interval": { "days": 7 },
    # 计划任务的 ID 自己定义，唯一
    "id": "fetch_fxbaogao_hotspot_week",
    # 计划任务的名称 自己定义
    "name": "抓取发现报告周榜",
  },

}
PLATFORM_SCHEDULE_month= {
  # 平台名称
  "发现报告": {
    # 定时执行的函数
    "func_path": "services.fxbaogao.fetch_fxbaogao_hotspot_to_db_month",
    # 执行时间戳 weeks 周 days 天 hours 小时 minutes 分钟 seconds 秒
    "interval": { "days": 30 },
    # 计划任务的 ID 自己定义，唯一
    "id": "fetch_fxbaogao_hotspot_month",
    # 计划任务的名称 自己定义
    "name": "抓取发现报告月榜",
  },

}
PLATFORM_SCHEDULE_thepaper= {
  # 平台名称
  "澎湃新闻": {
    # 定时执行的函数
    "func_path": "services.zhihu.fetch_thepaper_hotspot_to_db",
    # 执行时间戳 weeks 周 days 天 hours 小时 minutes 分钟 seconds 秒
    "interval": { "minutes": 20 },
    # 计划任务的 ID 自己定义，唯一
    "id": "fetch_thepaper_hotspot",
    # 计划任务的名称 自己定义
    "name": "抓取澎湃新闻热榜",
  },

}