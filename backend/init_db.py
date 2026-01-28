import backend.models.task_model
from backend.database import Base, engine


def init():
    """DB/Tableマイグレーション"""

    # 全テーブルの削除と作成を行う。
    Base.metadata.drop_all(engine)
    Base.metadata.create_all(engine)


if __name__ == "__main__":
    init()
