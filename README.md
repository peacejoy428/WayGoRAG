# WayGo - AI 个性化旅游攻略推荐系统

🚀 基于 RAG（检索增强生成）的智能旅游攻略推荐系统，集成小红书攻略采集、高德地图路径规划等功能。

## ✨ 主要特性

- **🤖 AI 智能推荐**: 基于用户偏好的个性化推荐算法
- **📚 海量攻略**: 自动采集小红书旅游攻略
- **🗺️ 路径规划**: 高德地图多点路径规划
- **🔍 语义检索**: 基于 RAG 的智能搜索
- **💾 向量数据库**: PostgreSQL + pgvector 高效存储

## 🏗️ 系统架构

```
WayGo/
├── backend/          # 后端服务
│   ├── app.py       # Flask API服务器
│   ├── config.py    # 数据库配置
│   ├── xhs_client.py      # 小红书客户端
│   ├── amap_client.py     # 高德地图客户端
│   ├── rag_retriever.py   # RAG检索模块
│   └── ...
├── frontend/         # 前端界面（待开发）
└── README.md         # 项目说明
```

## 🚀 快速开始

### 前置要求

- Python 3.8+
- PostgreSQL 12+
- pgvector 扩展

### 安装步骤

1. **克隆项目**

```bash
cd WayGo/backend
```

2. **安装依赖**

```bash
pip install -r requirements.txt
```

3. **配置数据库**

   - 创建数据库：`CREATE DATABASE WayGo_db;`
   - 安装 pgvector 扩展
   - 执行 SQL：`psql -U postgres -d WayGo_db -f create_tables.sql`

4. **配置连接**

   - 编辑 `config.py` 填入数据库信息
   - 编辑 `fetch_and_store_notes.py` 填入小红书 cookie

5. **初始化数据**

```bash
python init_db.py
```

6. **启动服务**

```bash
python app.py
```

详细部署指南请参考：[USAGE.md](backend/USAGE.md)

## 📖 API 文档

### 搜索攻略

```bash
POST /api/search
{
    "user_id": 1,
    "query": "云南美食攻略",
    "top_k": 10
}
```

### 添加偏好

```bash
POST /api/preferences
{
    "user_id": 1,
    "preference_type": "美食",
    "weight": 0.8
}
```

### 路径规划

```bash
POST /api/route
{
    "places": ["丽江古城", "玉龙雪山", "大理古城"]
}
```

## 🛠️ 技术栈

- **后端**: Flask + PostgreSQL + pgvector
- **AI**: sentence-transformers
- **地图**: 高德地图 API
- **数据**: 小红书 MCP

## 📝 开发计划

- [x] 后端 API 服务
- [x] RAG 检索系统
- [x] 个性化推荐算法
- [x] 路径规划功能
- [ ] 前端界面开发
- [ ] 用户系统完善
- [ ] 推荐算法优化
- [ ] 地图可视化

## 🤝 贡献

欢迎提交 Issue 和 Pull Request！

## 📄 许可证

MIT License

## 📧 联系方式

如有问题，请提交 Issue 或联系项目维护者。

---

**Made with ❤️ by WayGo Team**
