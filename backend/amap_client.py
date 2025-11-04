"""
高德地图MCP客户端 - 路径规划
"""
import requests
from typing import List, Dict, Tuple

class AMapClient:
    """高德地图客户端"""
    
    def __init__(self, api_key: str):
        """
        初始化客户端
        Args:
            api_key: 高德地图API Key
        """
        self.api_key = api_key
        self.base_url = "https://restapi.amap.com/v3"
    
    def geocode(self, address: str) -> Tuple[float, float]:
        """
        地理编码 - 地址转坐标
        Args:
            address: 地址
        Returns:
            (经度, 纬度)
        """
        url = f"{self.base_url}/geocode/geo"
        params = {
            'key': self.api_key,
            'address': address
        }
        
        try:
            response = requests.get(url, params=params, timeout=10)
            data = response.json()
            
            if data['status'] == '1' and data['geocodes']:
                location = data['geocodes'][0]['location'].split(',')
                return float(location[0]), float(location[1])
        except Exception as e:
            print(f"地理编码失败: {e}")
        
        return None, None
    
    def driving_route(self, origin: Tuple[float, float], 
                     destination: Tuple[float, float]) -> Dict:
        """
        驾车路径规划
        Args:
            origin: 起点坐标 (经度, 纬度)
            destination: 终点坐标 (经度, 纬度)
        Returns:
            路径规划结果
        """
        url = f"{self.base_url}/direction/driving"
        params = {
            'key': self.api_key,
            'origin': f"{origin[0]},{origin[1]}",
            'destination': f"{destination[0]},{destination[1]}",
            'extensions': 'all'
        }
        
        try:
            response = requests.get(url, params=params, timeout=10)
            data = response.json()
            return data
        except Exception as e:
            print(f"路径规划失败: {e}")
            return {}
    
    def multi_point_route(self, points: List[Tuple[float, float]]) -> Dict:
        """
        多点路径规划
        Args:
            points: 途经点列表 [(经度, 纬度), ...]
        Returns:
            路径规划结果
        """
        if len(points) < 2:
            return {}
        
        # 使用首发点和终点作为主要路径
        origin = points[0]
        destination = points[-1]
        
        # 如果有途经点，添加到parameters
        url = f"{self.base_url}/direction/driving"
        params = {
            'key': self.api_key,
            'origin': f"{origin[0]},{origin[1]}",
            'destination': f"{destination[0]},{destination[1]}",
            'extensions': 'all'
        }
        
        # 添加途经点
        if len(points) > 2:
            waypoints = []
            for i, point in enumerate(points[1:-1]):
                waypoints.append(f"{point[0]},{point[1]}")
            params['waypoints'] = '|'.join(waypoints)
        
        try:
            response = requests.get(url, params=params, timeout=10)
            data = response.json()
            return data
        except Exception as e:
            print(f"多点路径规划失败: {e}")
            return {}
    
    def plan_route_from_places(self, places: List[str]) -> Dict:
        """
        从地点名称规划路线
        Args:
            places: 地点名称列表
        Returns:
            路线规划结果
        """
        # 1. 地理编码
        coordinates = []
        for place in places:
            lon, lat = self.geocode(place)
            if lon and lat:
                coordinates.append((lon, lat))
        
        # 2. 路径规划
        if len(coordinates) >= 2:
            return self.multi_point_route(coordinates)
        else:
            return {"error": "地点解析失败或点数不足"}

