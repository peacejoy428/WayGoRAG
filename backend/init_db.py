"""
数据库初始化脚本 - 创建测试用户和样例偏好
"""
from config import get_connection

def init_test_data():
    """初始化测试数据"""
    conn = get_connection()
    
    try:
        with conn.cursor() as cur:
            # 1. 创建测试用户
            print("创建测试用户...")
            cur.execute("""
                INSERT INTO users (username, email, password_hash)
                VALUES ('testuser', 'test@waygo.com', '$2b$12$example_hash')
                ON CONFLICT (username) DO NOTHING
                RETURNING id
            """)
            result = cur.fetchone()
            
            if result:
                user_id = result[0]
                print(f"✓ 创建用户成功，ID: {user_id}")
            else:
                # 获取已存在的用户ID
                cur.execute("SELECT id FROM users WHERE username = 'testuser'")
                user_id = cur.fetchone()[0]
                print(f"✓ 用户已存在，ID: {user_id}")
            
            # 2. 添加测试偏好
            print("\n添加测试偏好...")
            preferences = [
                ('美食', 0.8),
                ('风景', 0.7),
                ('古镇', 0.6),
                ('自然', 0.5)
            ]
            
            for pref_type, weight in preferences:
                cur.execute("""
                    INSERT INTO user_preferences (user_id, preference_type, weight)
                    VALUES (%s, %s, %s)
                    ON CONFLICT (user_id, preference_type) 
                    DO UPDATE SET weight = %s
                """, (user_id, pref_type, weight, weight))
                print(f"  ✓ {pref_type}: {weight}")
            
            conn.commit()
            print(f"\n✓ 测试数据初始化完成！用户ID: {user_id}")
            
    except Exception as e:
        conn.rollback()
        print(f"✗ 初始化失败: {e}")
    finally:
        conn.close()

if __name__ == '__main__':
    print("=" * 50)
    print("WayGo 数据库初始化")
    print("=" * 50)
    print()
    init_test_data()

