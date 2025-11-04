"""
测试API接口的示例脚本
"""
import requests
import json

BASE_URL = "http://localhost:5000/api"

def test_search():
    """测试搜索功能"""
    print("=" * 50)
    print("测试搜索攻略...")
    
    payload = {
        "user_id": 1,
        "query": "云南美食攻略",
        "top_k": 5
    }
    
    response = requests.post(f"{BASE_URL}/search", json=payload)
    print(f"状态码: {response.status_code}")
    print(f"返回结果: {json.dumps(response.json(), ensure_ascii=False, indent=2)}")
    print()

def test_preference():
    """测试添加偏好"""
    print("=" * 50)
    print("测试添加用户偏好...")
    
    preferences = [
        {"preference_type": "美食", "weight": 0.9},
        {"preference_type": "风景", "weight": 0.7},
        {"preference_type": "古镇", "weight": 0.8}
    ]
    
    for pref in preferences:
        payload = {
            "user_id": 1,
            **pref
        }
        response = requests.post(f"{BASE_URL}/preferences", json=payload)
        print(f"添加偏好: {pref['preference_type']} - {response.json()}")

def test_route():
    """测试路径规划"""
    print("=" * 50)
    print("测试路径规划...")
    
    payload = {
        "places": ["丽江古城", "玉龙雪山", "大理古城"]
    }
    
    response = requests.post(f"{BASE_URL}/route", json=payload)
    print(f"状态码: {response.status_code}")
    print(f"返回结果: {json.dumps(response.json(), ensure_ascii=False, indent=2)}")
    print()

def test_health():
    """测试健康检查"""
    print("=" * 50)
    print("测试健康检查...")
    
    response = requests.get(f"{BASE_URL}/health")
    print(f"状态码: {response.status_code}")
    print(f"返回结果: {response.json()}")
    print()

if __name__ == '__main__':
    print("\n开始测试WayGo API...")
    print()
    
    # 测试健康检查
    test_health()
    
    # 测试搜索
    test_search()
    
    # 测试添加偏好
    test_preference()
    
    # 再次搜索，验证个性化推荐
    test_search()
    
    # 测试路径规划
    test_route()
    
    print("\n测试完成！")

