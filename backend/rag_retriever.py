"""
RAG检索模块 - 基于向量相似度和用户偏好的个性化推荐
"""
from sentence_transformers import SentenceTransformer
from config import get_connection
import numpy as np
from typing import List, Dict, Optional

class RAGRetriever:
    """RAG检索器"""
    
    def __init__(self):
        """初始化检索器"""
        self.model = SentenceTransformer('paraphrase-MiniLM-L6-v2')
        self.conn = get_connection()
    
    def search_by_preference(self, user_id: int, query: str, top_k: int = 10) -> List[Dict]:
        """
        基于用户偏好搜索
        Args:
            user_id: 用户ID
            query: 查询内容
            top_k: 返回前k个结果
        Returns:
            搜索结果列表
        """
        # 1. 获取用户偏好
        user_prefs = self._get_user_preferences(user_id)
        
        # 2. 生成查询向量
        query_vector = self.model.encode(query)
        
        # 3. 基于偏好筛选和检索
        results = self._vector_search(query_vector, user_prefs, top_k)
        
        return results
    
    def _get_user_preferences(self, user_id: int) -> Dict[str, float]:
        """
        获取用户偏好
        Args:
            user_id: 用户ID
        Returns:
            偏好字典 {偏好类型: 权重}
        """
        with self.conn.cursor() as cur:
            cur.execute("""
                SELECT preference_type, weight
                FROM user_preferences
                WHERE user_id = %s
            """, (user_id,))
            
            preferences = {}
            for row in cur.fetchall():
                pref_type, weight = row
                preferences[pref_type] = float(weight)
            
            return preferences
    
    def _vector_search(self, query_vector: np.ndarray, user_prefs: Dict, top_k: int) -> List[Dict]:
        """
        向量搜索
        Args:
            query_vector: 查询向量
            user_prefs: 用户偏好
            top_k: 返回数量
        Returns:
            搜索结果
        """
        # 如果有用户偏好，构建筛选条件
        filter_clause = ""
        params = [query_vector.tolist()]
        
        if user_prefs:
            # 构建基于偏好的筛选条件
            pref_types = list(user_prefs.keys())
            placeholders = ','.join(['%s'] * len(pref_types))
            filter_clause = f"WHERE categories && ARRAY[{placeholders}]"
            params.extend(pref_types)
        
        # 执行向量相似度搜索
        query_sql = f"""
            SELECT 
                id, note_id, title, content, url, tags, categories,
                author, image_urls, place_name,
                vector <=> %s::vector AS distance
            FROM travel_notes
            {filter_clause}
            ORDER BY distance ASC
            LIMIT %s
        """
        params.append(top_k)
        
        with self.conn.cursor() as cur:
            cur.execute(query_sql, tuple(params))
            
            results = []
            for row in cur.fetchall():
                results.append({
                    'id': row[0],
                    'note_id': row[1],
                    'title': row[2],
                    'content': row[3],
                    'url': row[4],
                    'tags': row[5],
                    'categories': row[6],
                    'author': row[7],
                    'image_urls': row[8],
                    'place_name': row[9],
                    'similarity': 1 - float(row[10])  # 转换为相似度
                })
            
            return results
    
    def add_user_preference(self, user_id: int, preference_type: str, weight: float):
        """
        添加用户偏好
        Args:
            user_id: 用户ID
            preference_type: 偏好类型（如"美食"、"风景"等）
            weight: 权重 0-1
        """
        with self.conn.cursor() as cur:
            cur.execute("""
                INSERT INTO user_preferences (user_id, preference_type, weight)
                VALUES (%s, %s, %s)
                ON CONFLICT (user_id, preference_type) 
                DO UPDATE SET weight = %s, updated_at = CURRENT_TIMESTAMP
            """, (user_id, preference_type, weight, weight))
            self.conn.commit()
    
    def close(self):
        """关闭连接"""
        self.conn.close()

