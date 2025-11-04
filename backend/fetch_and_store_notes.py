import requests
from sentence_transformers import SentenceTransformer
from config import get_connection
from psycopg2.extras import execute_values
import numpy as np
from xhs_client import XHSMCPClient
import time

def fetch_xiaohongshu_notes(keywords, cookie):
    """
    从小红书MCP获取笔记
    Args:
        keywords: 搜索关键词
        cookie: 小红书cookie
    Returns:
        笔记列表
    """
    client = XHSMCPClient(cookie)
    
    # 调用MCP搜索接口
    notes_data = client.search_notes(keywords)
    
    # 处理返回数据
    processed_notes = []
    for note in notes_data[:50]:  # 限制获取50条
        try:
            # 获取详细信息
            detail = client.get_note_content(note.get('url', ''))
            
            processed_notes.append({
                'id': detail.get('id', note.get('id', '')),
                'title': detail.get('title', ''),
                'content': detail.get('content', ''),
                'url': detail.get('url', note.get('url', '')),
                'tags': detail.get('tags', note.get('tags', [])),
                'categories': detail.get('categories', []),
                'author': detail.get('author', ''),
                'image_urls': detail.get('image_urls', []),
                'place_name': detail.get('place_name', '')
            })
            time.sleep(0.5)  # 避免请求过快
        except Exception as e:
            print(f"获取笔记详情失败: {e}")
            continue
    
    return processed_notes

def insert_travel_notes(conn, note_list, model):
    records = []
    for note in note_list:
        vec = model.encode(note['content'])
        records.append((
            note['id'], note['title'], note['content'], note['url'],
            note['tags'], note['categories'], note['author'],
            note['image_urls'], note['place_name'], vec.tolist()
        ))
    with conn.cursor() as cur:
        execute_values(
            cur,
            """
            INSERT INTO travel_notes (
                note_id, title, content, url,
                tags, categories, author, image_urls, place_name, vector
            ) VALUES %s ON CONFLICT (note_id) DO NOTHING
            """,
            records
        )
        conn.commit()

if __name__ == '__main__':
    print("正在初始化模型...")
    model = SentenceTransformer('paraphrase-MiniLM-L6-v2')
    
    # 从环境变量或配置文件读取cookie
    # 也可以直接在这里替换为你的cookie
    cookie = "你的小红书cookie"
    
    # 搜索关键词列表
    keywords_list = ['云南旅游攻略', '丽江古城', '大理洱海', '昆明美食', 
                     '西双版纳攻略', '香格里拉', '玉龙雪山']
    
    print("开始采集小红书笔记...")
    all_notes = []
    for keywords in keywords_list:
        print(f"正在搜索: {keywords}")
        notes = fetch_xiaohongshu_notes(keywords, cookie)
        all_notes.extend(notes)
        print(f"获取到 {len(notes)} 条笔记")
    
    if all_notes:
        print(f"总共获取 {len(all_notes)} 条笔记，开始入库...")
        conn = get_connection()
        insert_travel_notes(conn, all_notes, model)
        conn.close()
        print("数据入库完成！")
    else:
        print("未获取到数据，请检查cookie或网络连接")
