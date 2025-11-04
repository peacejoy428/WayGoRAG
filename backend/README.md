# WayGo - AI 个性化旅游攻略推荐系统

基于 RAG（检索增强生成）的智能旅游攻略推荐系统，集成小红书攻略采集、高德地图路径规划等功能。

## 系统架构

- **数据采集**: 小红书 MCP 客户端自动采集旅游攻略
- **数据存储**: PostgreSQL + pgvector 向量数据库
- **智能检索**: 基于 sentence-transformers 的 RAG 语义检索
- **个性化推荐**: 基于用户偏好的个性化推荐算法
- **路径规划**: 高德地图 API 多点路径规划

## 快速开始

### 1. 环境准备

```bash
# 安装Python依赖
pip install -r requirements.txt

# 确保PostgreSQL已安装并启动
# 安装pgvector扩展（参考pgvector官方文档）
```

### 2. 数据库初始化

```bash
# 连接到PostgreSQL
psql -U postgres -d WayGo_db

# 执行建表SQL
\i create_tables.sql
```

### 3. 配置

编辑 `config.py`，配置 PostgreSQL 连接信息：

```python
dbname='WayGo_db'
user='postgres'
password='你的密码'
host='localhost'
port='1234'
```

### 4. 数据采集

编辑 `fetch_and_store_notes.py`，填入小红书 cookie：

```python
cookie = "你的小红书cookie"
```

运行采集脚本：

```bash
python fetch_and_store_notes.py
```

### 5. 启动 API 服务

```bash
python app.py
```

服务将在 `http://localhost:5000` 启动

## API 接口

### 1. 搜索攻略

```bash
POST /api/search
Content-Type: application/json

{
    "user_id": 1,
    "query": "云南美食攻略",
    "top_k": 10
}
```

### 2. 添加用户偏好

```bash
POST /api/preferences
Content-Type: application/json

{
    "user_id": 1,
    "preference_type": "美食",
    "weight": 0.8
}
```

### 3. 规划路线

```bash
POST /api/route
Content-Type: application/json

{
    "places": ["丽江古城", "玉龙雪山", "大理古城"]
}
```

## 项目结构

```
backend/
├── app.py                  # Flask API服务器
├── config.py              # 数据库配置
├── xhs_client.py          # 小红书MCP客户端
├── amap_client.py         # 高德地图客户端
├── rag_retriever.py       # RAG检索模块
├── fetch_and_store_notes.py # 数据采集脚本
├── create_tables.sql      # 数据库建表SQL
├── requirements.txt       # Python依赖
└── README.md             # 项目说明
```

## 技术栈

- **后端框架**: Flask
- **数据库**: PostgreSQL + pgvector
- **向量模型**: sentence-transformers (paraphrase-MiniLM-L6-v2)
- **第三方 API**: 小红书 MCP、高德地图 API

## 下一步开发

1. 完善小红书 MCP 接口对接（xhs_client.py 中的 MCP 协议调用）
2. 添加用户注册登录功能
3. 实现行程计划管理
4. 开发前端界面
5. 优化推荐算法

## 许可证

MIT License
