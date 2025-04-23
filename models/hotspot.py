from uuid import uuid4
from extensions import db


class Hotspot(db.Model):
    __tablename__ = "hotspots"
    id = db.Column(
        db.String(36), primary_key=True, default=lambda: str(uuid4()), nullable=False
    )
    order = db.Column(db.Integer, nullable=False)
    title = db.Column(db.String(255), nullable=False)
    url = db.Column(db.String(512), nullable=False)
    platform = db.Column(db.String(50), nullable=False, index=True)
    crawl_at = db.Column(db.DateTime, nullable=False, index=True)
    extra_content = db.Column(db.JSON, nullable=True)

    def __repr__(self):
        return f"<Hotspot {self.title} {self.platform} {self.crawl_at}>"
