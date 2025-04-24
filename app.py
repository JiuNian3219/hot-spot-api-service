from flask import Flask
from extensions import db, redis_store
from blueprints.crawler import crawler_bp
from blueprints.user import user_bp
from models.hotspot import Hotspot
from models.user import User
from tasks.scheduler import init_scheduler

app=Flask(__name__)

# 配置数据库连接信息
app.config.from_object('config')
db.init_app(app)
redis_store.init_app(app)


app.register_blueprint(crawler_bp)
app.register_blueprint(user_bp)

with app.app_context():
    # 创建数据库表
    db.create_all()

# 初始化定时任务
init_scheduler(app)

if __name__=='__main__':
    app.run()