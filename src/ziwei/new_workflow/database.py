"""
新工作流数据库
"""

import json
import sqlite3
from dataclasses import dataclass
from typing import Optional, List, Dict, Any
from datetime import datetime


@dataclass
class PlateRecord:
    """命盘记录"""

    id: str
    name: str
    birth_date: str  # YYYY-MM-DD
    birth_hour: int  # 0-23
    is_lunar: bool
    gender: str
    plate_json: str  # 完整命盘JSON
    created_at: str

    def get_plate_data(self) -> Dict[str, Any]:
        """获取完整命盘字典"""
        return json.loads(self.plate_json)

    def get_palace(self, palace_name: str) -> Dict[str, Any]:
        """获取指定宫位信息"""
        plate_data = self.get_plate_data()
        if "palaces" in plate_data:
            return plate_data["palaces"].get(palace_name, {})
        return plate_data.get(palace_name, {})

    def get_ming_gong(self) -> str:
        """获取命宫地支"""
        plate_data = self.get_plate_data()
        return plate_data.get("命宫地支", "")

    def get_ganzhi_year(self) -> str:
        """获取年柱"""
        plate_data = self.get_plate_data()
        return plate_data.get("年柱", "")

    def get_wuxing_ju(self) -> str:
        """获取五行局"""
        plate_data = self.get_plate_data()
        return plate_data.get("wuxing_ju", plate_data.get("五行局", ""))


class PlateDatabase:
    """
    命盘数据库

    保存命盘记录和分析结果
    """

    def __init__(self, db_path: str = "new_plates.db"):
        self.db_path = db_path
        self.conn = sqlite3.connect(db_path)
        self._init_tables()

    def _init_tables(self):
        """初始化数据表"""
        cursor = self.conn.cursor()

        # 命盘表
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS plates (
                id TEXT PRIMARY KEY,
                name TEXT,
                birth_date TEXT,
                birth_hour INTEGER,
                is_lunar INTEGER,
                gender TEXT,
                plate_json TEXT,
                created_at TEXT
            )
        """)

        # 分析结果表
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS analyses (
                id TEXT PRIMARY KEY,
                plate_id TEXT,
                analysis_type TEXT,
                target_year INTEGER,
                result_json TEXT,
                created_at TEXT,
                FOREIGN KEY (plate_id) REFERENCES plates(id)
            )
        """)

        # 创建索引
        cursor.execute("CREATE INDEX IF NOT EXISTS idx_plate_id ON analyses(plate_id)")
        self.conn.commit()

    def save(self, record: PlateRecord) -> str:
        """
        保存命盘记录

        Args:
            record: 命盘记录

        Returns:
            命盘ID
        """
        cursor = self.conn.cursor()
        cursor.execute(
            """
            INSERT OR REPLACE INTO plates VALUES (?, ?, ?, ?, ?, ?, ?, ?)
        """,
            (
                record.id,
                record.name,
                record.birth_date,
                record.birth_hour,
                int(record.is_lunar),
                record.gender,
                record.plate_json,
                record.created_at,
            ),
        )
        self.conn.commit()
        return record.id

    def get(self, plate_id: str) -> Optional[PlateRecord]:
        """
        根据ID获取命盘

        Args:
            plate_id: 命盘ID

        Returns:
            命盘记录，如果不存在返回None
        """
        cursor = self.conn.cursor()
        cursor.execute("SELECT * FROM plates WHERE id = ?", (plate_id,))
        row = cursor.fetchone()

        if row:
            return PlateRecord(
                id=row[0],
                name=row[1],
                birth_date=row[2],
                birth_hour=row[3],
                is_lunar=bool(row[4]),
                gender=row[5],
                plate_json=row[6],
                created_at=row[7],
            )
        return None

    def list_all(self, limit: int = 100) -> List[PlateRecord]:
        """列出所有命盘"""
        cursor = self.conn.cursor()
        cursor.execute(
            "SELECT * FROM plates ORDER BY created_at DESC LIMIT ?", (limit,)
        )
        rows = cursor.fetchall()

        return [
            PlateRecord(
                id=row[0],
                name=row[1],
                birth_date=row[2],
                birth_hour=row[3],
                is_lunar=bool(row[4]),
                gender=row[5],
                plate_json=row[6],
                created_at=row[7],
            )
            for row in rows
        ]

    def close(self):
        """关闭数据库连接"""
        self.conn.close()
