"""
WayGo Flask API服务器
"""
from flask import Flask, request, jsonify
from flask_cors import CORS
import os
from rag_retriever import RAGRetriever
from amap_client import AMapClient

app = Flask(__name__)
CORS(app)

# 初始化客户端
rag_retriever = RAGRetriever()
amap_client = AMapClient(api_key="573c186e13b5b7a7693647029a472d2b")

@app.route('/api/search', methods=['POST'])
def search_notes():
    """
    搜索旅游攻略
    Request Body:
        {
            "user_id": 1,
            "query": "云南美食攻略",
            "top_k": 10
        }
    """
    try:
        data = request.json
        user_id = data.get('user_id', 1)
        query = data.get('query', '')
        top_k = data.get('top_k', 10)
        
        if not query:
            return jsonify({'error': '查询内容不能为空'}), 400
        
        # 执行RAG检索
        results = rag_retriever.search_by_preference(user_id, query, top_k)
        
        return jsonify({
            'success': True,
            'results': results,
            'count': len(results)
        })
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/preferences', methods=['POST'])
def add_preference():
    """
    添加用户偏好
    Request Body:
        {
            "user_id": 1,
            "preference_type": "美食",
            "weight": 0.8
        }
    """
    try:
        data = request.json
        user_id = data.get('user_id')
        preference_type = data.get('preference_type')
        weight = data.get('weight')
        
        if not all([user_id, preference_type, weight is not None]):
            return jsonify({'error': '参数不完整'}), 400
        
        if not 0 <= weight <= 1:
            return jsonify({'error': '权重必须在0-1之间'}), 400
        
        rag_retriever.add_user_preference(user_id, preference_type, weight)
        
        return jsonify({'success': True, 'message': '偏好添加成功'})
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/route', methods=['POST'])
def plan_route():
    """
    规划旅游路线
    Request Body:
        {
            "places": ["丽江古城", "玉龙雪山", "大理古城"]
        }
    """
    try:
        data = request.json
        places = data.get('places', [])
        
        if len(places) < 2:
            return jsonify({'error': '至少需要2个地点'}), 400
        
        # 调用高德地图API规划路线
        route = amap_client.plan_route_from_places(places)
        
        return jsonify({
            'success': True,
            'route': route
        })
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/health', methods=['GET'])
def health_check():
    """健康检查"""
    return jsonify({'status': 'ok'})

if __name__ == '__main__':
    port = int(os.environ.get('PORT', 5000))
    app.run(host='0.0.0.0', port=port, debug=True)

