# config.py

# MySql数据库配置
USERNAME = "root" # 数据库登录用户名
PASSWORD = "123456" # 数据库登录密码
HOST = "localhost" # 数据库服务器地址，若为远程服务器填写对应的IP地址，这里是示例地址
PORT = "3306" # 数据库连接端口号，MySQL默认常用端口是3306
DATABASE = "hot_spot" # 要访问的数据库名称

# 创建统一资源标识符（URI），用于指定数据库连接的详细信息
# SQLALCHEMY_DATABASE_URI的格式为：数据库类型 + 驱动://{登录名}:{密码}@{IP地址}:{端口号}/{数据库名}?charset={编码格式}
DB_URI = f'mysql+pymysql://{USERNAME}:{PASSWORD}@{HOST}:{PORT}/{DATABASE}?charset=utf8mb4'

# SQLALCHEMY_DATABASE_URI配置项，设置数据库的连接URI，让SQLAlchemy知道如何连接数据库
SQLALCHEMY_DATABASE_URI = DB_URI

# SQLALCHEMY_TRACK_MODIFICATIONS配置项，用于控制是否动态追踪对象修改情况
# 若设置为True，会追踪对象修改，但会消耗额外资源，默认不设置时会有告警提示，这里设为True开启追踪
SQLALCHEMY_TRACK_MODIFICATIONS = True

# SQLALCHEMY_ECHO配置项，用于设置是否在查询时显示原始的SQL语句
# 设为False表示不显示原始SQL语句，设为True则会在控制台等地方输出实际执行的SQL语句，方便调试查看
SQLALCHEMY_ECHO = True

# JSONIFY_PRETTYPRINT_REGULAR配置项，用于设置JSON响应的格式化输出
# 设为True表示输出格式化的JSON，设为False则输出紧凑的JSON格式，默认值为False
JSON_SORT_KEYS = False

# REDIS配置
REDIS_HOST = "localhost" # Redis服务器地址
REDIS_PORT = 63799 # Redis一般默认端口是6379
REDIS_DB = 0
REDIS_PASSWORD = None
REDIS_DECODE_RESPONSES = True # 是否解码响应，默认为True，表示解码为字符串