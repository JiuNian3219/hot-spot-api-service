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
  # "少数派": {
  #   "func_path": "services.sspai.fetch_sspai_hotspot_to_db",

  #   "interval": { "minutes": 20 },
  #   # 计划任务的 ID 自己定义，唯一
  #   "id": "fetch_sspai_hotspot",
  #   # 计划任务的名称 自己定义
  #   "name": "抓取少数派数据",
  # },
  "小饭桌": {
    "func_path": "services.xfz.fetch_xfz_hotspot_to_db",

    "interval": { "minutes": 20 },
    # 计划任务的 ID 自己定义，唯一
    "id": "fetch_xfz_hotspot",
    # 计划任务的名称 自己定义
    "name": "抓取小饭桌数据",
  },
}