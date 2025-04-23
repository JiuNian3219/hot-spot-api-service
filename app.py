from flask import Flask
from extensions import db
from blueprints.crawler import crawler_bp
from blueprints.user import user_bp
from models.hotspot import Hotspot
from models.user import User

app=Flask(__name__)

# 配置数据库连接信息
app.config.from_object('config')
db.init_app(app)

app.register_blueprint(crawler_bp)
app.register_blueprint(user_bp)

with app.app_context():
    # 创建数据库表
    db.create_all()

if __name__=='__main__':

    app.run()