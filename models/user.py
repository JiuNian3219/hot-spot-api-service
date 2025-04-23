from uuid import uuid4
from extensions import db


class User(db.Model):
    __tablename__ = "users"
    id = db.Column(
        db.String(36), primary_key=True, default=lambda: str(uuid4()), nullable=False
    )
    email = db.Column(db.String(255), nullable=False, unique=True, index=True)
    # 订阅的热点列表，JSON格式，{subscribed_hotspots: []}
    subscribed_hotspots = db.Column(
        db.JSON, default={"subscribed_hotspots": []}, nullable=False
    )
    # 配置项
    # 打开链接的方式，是否为新窗口打开
    open_in_new_window = db.Column(db.Boolean, default=False, nullable=False)
    # 列表展示
    list_display = db.Column(db.Integer, default=0, nullable=False)

    def __repr__(self):
        return f"<User {self.email}>"
