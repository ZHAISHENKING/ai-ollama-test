#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Ollama 本地大模型交互示例
"""

import requests
import json
import time

class OllamaClient:
    def __init__(self, base_url="http://localhost:11434"):
        self.base_url = base_url
    
    def is_running(self):
        """检查Ollama服务是否运行"""
        try:
            response = requests.get(f"{self.base_url}/api/tags", timeout=5)
            return response.status_code == 200
        except requests.exceptions.RequestException:
            return False
    
    def list_models(self):
        """获取已安装的模型列表"""
        try:
            response = requests.get(f"{self.base_url}/api/tags")
            if response.status_code == 200:
                return response.json().get("models", [])
        except requests.exceptions.RequestException as e:
            print(f"获取模型列表失败: {e}")
        return []
    
    def pull_model(self, model_name):
        """下载模型"""
        print(f"正在下载模型: {model_name}")
        try:
            response = requests.post(f"{self.base_url}/api/pull", 
                                   json={"name": model_name}, 
                                   stream=True)
            
            for line in response.iter_lines():
                if line:
                    data = json.loads(line.decode('utf-8'))
                    status = data.get('status', '')
                    print(f"\r{status}", end='', flush=True)
            
            print("\n模型下载完成！")
            return True
        except requests.exceptions.RequestException as e:
            print(f"下载模型失败: {e}")
            return False
    
    def chat(self, model_name, prompt, stream=False):
        """与模型对话"""
        try:
            data = {
                "model": model_name,
                "prompt": prompt,
                "stream": stream
            }
            
            response = requests.post(f"{self.base_url}/api/generate", json=data)
            
            if response.status_code == 200:
                return response.json().get("response", "")
            else:
                return f"请求失败，状态码: {response.status_code}"
                
        except requests.exceptions.RequestException as e:
            return f"请求失败: {e}"

def main():
    """主函数"""
    client = OllamaClient()
    
    print("=== Ollama 本地大模型交互示例 ===\n")
    
    # 检查服务状态
    if not client.is_running():
        print("❌ Ollama 服务未运行！")
        print("请先启动 Ollama 服务：")
        print("1. 确保已安装 Ollama")
        print("2. 运行命令：ollama serve")
        return
    
    print("✅ Ollama 服务运行中")
    
    # 推荐的轻量级模型
    recommended_models = [
        "qwen2.5:0.5b",  # 最小，约400MB
        "qwen2.5:1.5b",  # 小型，约1GB
        "gemma2:2b"      # 小型，约1.6GB
    ]
    
    print(f"\n推荐的轻量级模型：")
    for i, model in enumerate(recommended_models, 1):
        print(f"{i}. {model}")
    
    # 检查已安装的模型
    models = client.list_models()
    if models:
        print(f"\n已安装的模型：")
        for model in models:
            name = model.get('name', 'unknown')
            size = model.get('size', 0)
            size_mb = size / (1024 * 1024)
            print(f"- {name} ({size_mb:.1f} MB)")
    else:
        print("\n未找到已安装的模型")
    
    # 选择要使用的模型
    model_name = "qwen2.5:0.5b"  # 默认使用最小的模型
    
    # 检查模型是否已安装
    model_exists = any(model.get('name', '').startswith(model_name.split(':')[0]) 
                      for model in models)
    
    if not model_exists:
        print(f"\n模型 {model_name} 未安装，正在下载...")
        if not client.pull_model(model_name):
            print("模型下载失败！")
            return
    
    # 开始对话示例
    print(f"\n开始与模型 {model_name} 对话：\n")
    
    test_prompts = [
        "你好，请简单介绍一下自己",
        "什么是人工智能？请用50字以内回答",
        "用Python写一个简单的Hello World程序"
    ]
    
    for prompt in test_prompts:
        print(f"👤 用户: {prompt}")
        print("🤖 模型: ", end="", flush=True)
        
        response = client.chat(model_name, prompt)
        print(response)
        print("-" * 50)
        time.sleep(1)  # 稍作停顿
    
    print("\n✅ 示例对话完成！")
    print("\n你可以通过以下方式继续使用：")
    print("1. 命令行：ollama run qwen2.5:0.5b")
    print("2. API调用：使用本脚本的 OllamaClient 类")
    print("3. Web界面：安装 ollama-webui 等第三方界面")

if __name__ == "__main__":
    main()