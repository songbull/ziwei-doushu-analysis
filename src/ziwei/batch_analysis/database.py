"""
命盘数据库管理器 (SQLite)
"""

import sqlite3
import json
from typing import List, Optional, Dict, Any
from datetime import datetime

from .models import PlateRecord, AnalysisRecord, ComparisonRecord


class PlateDatabase:
    """命盘数据库管理器"""
    
    def __init__(self, db_path: str = "plates.db"):
        self.db_path = db_path
        self.conn = sqlite3.connect(db_path)
        self._init_tables()
    
    def _init_tables(self):
        """初始化数据库表"""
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
                ming_gong TEXT,
                shen_gong TEXT,
                ganzhi_year TEXT,
                wuxing_ju TEXT,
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
                summary TEXT,
                risk_level TEXT,
                created_at TEXT,
                FOREIGN KEY (plate_id) REFERENCES plates(id)
            )
        """)
        
        # 对比报告表
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS comparisons (
                id TEXT PRIMARY KEY,
                name TEXT,
                plate_ids TEXT,
                comparison_type TEXT,
                result_json TEXT,
                created_at TEXT
            )
        """)
        
        # 创建索引
        cursor.execute("CREATE INDEX IF NOT EXISTS idx_plates_ming_gong ON plates(ming_gong)")
        cursor.execute("CREATE INDEX IF NOT EXISTS idx_plates_ganzhi ON plates(ganzhi_year)")
        cursor.execute("CREATE INDEX IF NOT EXISTS idx_analyses_plate_id ON analyses(plate_id)")
        
        self.conn.commit()
    
    def save_plate(self, record: PlateRecord) -> str:
        """保存命盘，返回ID"""
        cursor = self.conn.cursor()
        cursor.execute("""
            INSERT OR REPLACE INTO plates VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        """, (
            record.id, record.name, record.birth_date, record.birth_hour,
            int(record.is_lunar), record.gender, record.ming_gong, record.shen_gong,
            record.ganzhi_year, record.wuxing_ju, record.plate_json, record.created_at
        ))
        self.conn.commit()
        return record.id
    
    def get_plate(self, plate_id: str) -> Optional[PlateRecord]:
        """根据ID获取命盘"""
        cursor = self.conn.cursor()
        cursor.execute("SELECT * FROM plates WHERE id = ?", (plate_id,))
        row = cursor.fetchone()
        if row:
            return self._row_to_plate_record(row)
        return None
    
    def query_plates(
        self,
        ming_gong: Optional[str] = None,
        ganzhi_year: Optional[str] = None,
        gender: Optional[str] = None,
        limit: int = 100
    ) -> List[PlateRecord]:
        """条件查询命盘"""
        cursor = self.conn.cursor()
        
        query = "SELECT * FROM plates WHERE 1=1"
        params = []
        
        if ming_gong:
            query += " AND ming_gong = ?"
            params.append(ming_gong)
        if ganzhi_year:
            query += " AND ganzhi_year = ?"
            params.append(ganzhi_year)
        if gender:
            query += " AND gender = ?"
            params.append(gender)
        
        query += f" LIMIT {limit}"
        
        cursor.execute(query, params)
        rows = cursor.fetchall()
        return [self._row_to_plate_record(row) for row in rows]
    
    def save_analysis(self, record: AnalysisRecord) -> str:
        """保存分析结果"""
        cursor = self.conn.cursor()
        cursor.execute("""
            INSERT OR REPLACE INTO analyses VALUES (?, ?, ?, ?, ?, ?, ?, ?)
        """, (
            record.id, record.plate_id, record.analysis_type, record.target_year,
            record.result_json, record.summary, record.risk_level, record.created_at
        ))
        self.conn.commit()
        return record.id
    
    def get_analysis_history(self, plate_id: str) -> List[AnalysisRecord]:
        """获取命盘的所有分析历史"""
        cursor = self.conn.cursor()
        cursor.execute(
            "SELECT * FROM analyses WHERE plate_id = ? ORDER BY created_at DESC",
            (plate_id,)
        )
        rows = cursor.fetchall()
        return [self._row_to_analysis_record(row) for row in rows]
    
    def get_statistics(self) -> Dict[str, Any]:
        """获取统计信息"""
        cursor = self.conn.cursor()
        
        # 总数量
        cursor.execute("SELECT COUNT(*) FROM plates")
        total = cursor.fetchone()[0]
        
        # 命宫分布
        cursor.execute("SELECT ming_gong, COUNT(*) FROM plates GROUP BY ming_gong")
        ming_gong_dist = {row[0]: row[1] for row in cursor.fetchall()}
        
        # 年柱分布
        cursor.execute("SELECT ganzhi_year, COUNT(*) FROM plates GROUP BY ganzhi_year")
        ganzhi_dist = {row[0]: row[1] for row in cursor.fetchall()}
        
        return {
            "total_plates": total,
            "ming_gong_distribution": ming_gong_dist,
            "ganzhi_distribution": ganzhi_dist
        }
    
    def _row_to_plate_record(self, row: tuple) -> PlateRecord:
        """将数据库行转换为 PlateRecord"""
        return PlateRecord(
            id=row[0],
            name=row[1],
            birth_date=row[2],
            birth_hour=row[3],
            is_lunar=bool(row[4]),
            gender=row[5],
            ming_gong=row[6],
            shen_gong=row[7],
            ganzhi_year=row[8],
            wuxing_ju=row[9],
            plate_json=row[10],
            created_at=row[11]
        )
    
    def _row_to_analysis_record(self, row: tuple) -> AnalysisRecord:
        """将数据库行转换为 AnalysisRecord"""
        return AnalysisRecord(
            id=row[0],
            plate_id=row[1],
            analysis_type=row[2],
            target_year=row[3],
            result_json=row[4],
            summary=row[5],
            risk_level=row[6],
            created_at=row[7]
        )
    
    def close(self):
        """关闭数据库连接"""
        self.conn.close()
