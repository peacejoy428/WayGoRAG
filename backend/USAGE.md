# WayGo 使用指南

## 完整部署流程

### 第一步：安装环境依赖

```bash
cd WayGo/backend

# 安装Python依赖
pip install -r requirements.txt

# 如果pip安装pgvector失败，可以尝试：
# pip install pgvector --no-binary pgvector
```

### 第二步：配置 PostgreSQL 数据库

1. 确保 PostgreSQL 已启动
2. 创建数据库：

```sql
CREATE DATABASE WayGo_db;
```

3. 安装 pgvector 扩展：

   - Windows: 参考 pgvector 官方文档下载对应版本
   - 或使用 Docker: `docker run -d --name postgres-pgvector -e POSTGRES_PASSWORD=666 -p 5432:5432 pgvector/pgvector:pg17`
   - 然后安装扩展：

   ```sql
   CREATE EXTENSION vector;
   ```

4. 执行建表 SQL：

```bash
psql -U postgres -d WayGo_db -f create_tables.sql
```

### 第三步：配置数据库连接

编辑 `config.py`，填入你的数据库信息：

```python
def get_connection():
    return psycopg2.connect(
        dbname='WayGo_db',      # 你的数据库名
        user='postgres',         # 你的用户名
        password='666',          # 你的密码
        host='localhost',        # 主机地址
        port='1234'              # 端口号
    )
```

### 第四步：配置小红书 Cookie

1. 打开小红书网页版并登录
2. 按 F12 打开开发者工具
3. 找到 Network 标签页，点击任意请求
4. 在请求头中找到 Cookie，复制完整内容

编辑 `fetch_and_store_notes.py` 第 76 行：

```python
cookie = "复制你的完整cookie内容"
```

### 第五步：采集攻略数据

```bash
python fetch_and_store_notes.py
```

**注意**: 由于 MCP 接口调用可能需要配置，如果报错，请参考小红书 MCP 项目文档：
https://github.com/jobsonlook/xhs-mcp

### 第六步：启动 API 服务

```bash
python app.py
```

服务将在 `http://localhost:5000` 启动

### 第七步：测试 API

在新终端运行：

```bash
python test_api.py
```

## 创建测试用户和偏好

### 创建测试用户

```sql
INSERT INTO users (username, email, password_hash)
VALUES ('testuser', 'test@example.com', 'hashed_password');
```

### 添加用户偏好

通过 API 添加：

```bash
curl -X POST http://localhost:5000/api/preferences \
  -H "Content-Type: application/json" \
  -d '{
    "user_id": 1,
    "preference_type": "美食",
    "weight": 0.8
  }'
```

常见偏好类型：

- 美食
- 风景
- 古镇
- 自然
- 人文
- 历史
- 艺术
- 购物
- 娱乐

## 使用场景示例

### 场景 1：搜索云南美食攻略

```python
import requests

response = requests.post('http://localhost:5000/api/search', json={
    'user_id': 1,
    'query': '云南美食',
    'top_k': 5
})

results = response.json()
for note in results['results']:
    print(f"标题: {note['title']}")
    print(f"地点: {note['place_name']}")
    print(f"相似度: {note['similarity']:.2f}")
    print("---")
```

### 场景 2：规划旅游路线

```python
response = requests.post('http://localhost:5000/api/route', json={
    'places': ['丽江古城', '玉龙雪山', '大理古城', '洱海']
})

route = response.json()
# 获取路线详情
```

### 场景 3：个性化推荐

1. 用户添加偏好：

   - 美食: 0.9
   - 风景: 0.6
   - 古镇: 0.8

2. 搜索时，系统会自动筛选符合偏好的攻略

3. 结果按相似度和偏好权重排序

## 常见问题

### 1. pgvector 安装失败

**解决方案**:

- 使用 Docker 运行 PostgreSQL + pgvector
- 或参考 pgvector 官方文档手动编译安装

### 2. 小红书 Cookie 失效

**解决方案**:

- Cookie 有时效性，需要定期更新
- 重新登录小红书网页版获取新 Cookie

### 3. MCP 调用失败

**解决方案**:

- 检查是否安装了 uvx: `pip install uv`
- 检查 MCP 配置是否正确
- 参考 xhs-mcp 项目文档

### 4. 数据库连接失败

**解决方案**:

- 检查 PostgreSQL 是否启动
- 检查 config.py 中的连接信息
- 检查防火墙设置

## 下一步开发建议

1. **前端界面**: 开发 Web 或小程序前端
2. **用户系统**: 完善注册登录功能
3. **行程管理**: 实现行程计划增删改查
4. **推荐算法优化**:
   - 协同过滤
   - 深度学习推荐模型
   - A/B 测试
5. **地图可视化**: 在高德地图上展示推荐路线
6. **数据更新**: 定时自动采集新攻略
7. **缓存优化**: 添加 Redis 缓存提升性能

## 技术支持

- PostgreSQL + pgvector: https://github.com/pgvector/pgvector
- sentence-transformers: https://www.sbert.net/
- 小红书 MCP: https://github.com/jobsonlook/xhs-mcp
- 高德地图 API: https://lbs.amap.com/api/

## 许可证

MIT License
