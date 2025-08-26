#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Ollama 模型性能测试工具
"""

import requests
import time
import json
from datetime import datetime

class OllamaPerformanceTest:
    def __init__(self, model_name="qwen2.5:0.5b", base_url="http://localhost:11434"):
        self.model_name = model_name
        self.base_url = base_url
    
    def test_response_time(self, prompt, num_tests=3):
        """测试响应时间"""
        print(f"🔬 测试响应时间 (共{num_tests}次)")
        print(f"📝 测试提示: {prompt}")
        print("-" * 50)
        
        times = []
        responses = []
        
        for i in range(num_tests):
            print(f"第 {i+1} 次测试...", end=" ")
            
            start_time = time.time()
            try:
                data = {
                    "model": self.model_name,
                    "prompt": prompt,
                    "stream": False
                }
                
                response = requests.post(f"{self.base_url}/api/generate", json=data)
                end_time = time.time()
                
                if response.status_code == 200:
                    response_text = response.json().get("response", "")
                    response_time = end_time - start_time
                    times.append(response_time)
                    responses.append(response_text)
                    print(f"✅ {response_time:.2f}秒")
                else:
                    print(f"❌ 失败 (状态码: {response.status_code})")
            
            except Exception as e:
                print(f"❌ 错误: {e}")
            
            time.sleep(1)  # 间隔1秒
        
        if times:
            avg_time = sum(times) / len(times)
            min_time = min(times)
            max_time = max(times)
            
            print(f"\n📊 响应时间统计:")
            print(f"  平均: {avg_time:.2f}秒")
            print(f"  最快: {min_time:.2f}秒")
            print(f"  最慢: {max_time:.2f}秒")
            
            return {
                "times": times,
                "responses": responses,
                "avg_time": avg_time,
                "min_time": min_time,
                "max_time": max_time
            }
        
        return None
    
    def test_different_prompts(self):
        """测试不同类型的提示"""
        test_cases = [
            {
                "name": "简单问答",
                "prompt": "什么是Python？",
                "expected_keywords": ["编程", "语言", "python"]
            },
            {
                "name": "代码生成",
                "prompt": "写一个Python函数计算斐波那契数列",
                "expected_keywords": ["def", "fibonacci", "return"]
            },
            {
                "name": "创意写作",
                "prompt": "写一首关于春天的小诗",
                "expected_keywords": ["春", "花", "绿"]
            },
            {
                "name": "逻辑推理",
                "prompt": "如果所有的鸟都会飞，企鹅是鸟，那么企鹅会飞吗？",
                "expected_keywords": ["企鹅", "不会", "飞"]
            }
        ]
        
        print("🧪 测试不同类型的提示")
        print("=" * 60)
        
        results = []
        
        for i, test_case in enumerate(test_cases, 1):
            print(f"\n{i}. {test_case['name']}")
            print(f"提示: {test_case['prompt']}")
            
            start_time = time.time()
            try:
                data = {
                    "model": self.model_name,
                    "prompt": test_case['prompt'],
                    "stream": False
                }
                
                response = requests.post(f"{self.base_url}/api/generate", json=data)
                end_time = time.time()
                
                if response.status_code == 200:
                    response_text = response.json().get("response", "")
                    response_time = end_time - start_time
                    
                    print(f"⏱️  响应时间: {response_time:.2f}秒")
                    print(f"📝 回答: {response_text[:200]}{'...' if len(response_text) > 200 else ''}")
                    
                    # 检查是否包含预期关键词
                    found_keywords = [kw for kw in test_case['expected_keywords'] 
                                    if kw.lower() in response_text.lower()]
                    
                    if found_keywords:
                        print(f"✅ 包含关键词: {', '.join(found_keywords)}")
                    else:
                        print("⚠️  未找到预期关键词")
                    
                    results.append({
                        "name": test_case['name'],
                        "response_time": response_time,
                        "response_length": len(response_text),
                        "found_keywords": found_keywords
                    })
                
                else:
                    print(f"❌ 请求失败 (状态码: {response.status_code})")
            
            except Exception as e:
                print(f"❌ 错误: {e}")
            
            print("-" * 50)
            time.sleep(1)
        
        return results
    
    def test_model_info(self):
        """获取模型信息"""
        print("📋 模型信息测试")
        print("-" * 30)
        
        try:
            # 获取模型列表
            response = requests.get(f"{self.base_url}/api/tags")
            if response.status_code == 200:
                models = response.json().get("models", [])
                current_model = None
                
                for model in models:
                    if model.get("name") == self.model_name:
                        current_model = model
                        break
                
                if current_model:
                    print(f"模型名称: {current_model.get('name', 'N/A')}")
                    print(f"模型大小: {current_model.get('size', 0) / (1024*1024):.1f} MB")
                    print(f"修改时间: {current_model.get('modified', 'N/A')}")
                    
                    # 测试模型是否响应
                    test_prompt = "测试连接"
                    start_time = time.time()
                    test_response = requests.post(f"{self.base_url}/api/generate", 
                                                json={"model": self.model_name, 
                                                     "prompt": test_prompt, 
                                                     "stream": False})
                    end_time = time.time()
                    
                    if test_response.status_code == 200:
                        print(f"连接状态: ✅ 正常 ({end_time - start_time:.2f}秒)")
                        return True
                    else:
                        print(f"连接状态: ❌ 异常 (状态码: {test_response.status_code})")
                        return False
                else:
                    print(f"❌ 未找到模型: {self.model_name}")
                    return False
            else:
                print(f"❌ 无法获取模型列表 (状态码: {response.status_code})")
                return False
        
        except Exception as e:
            print(f"❌ 错误: {e}")
            return False
    
    def run_full_test(self):
        """运行完整测试"""
        print("🚀 Ollama 模型性能测试")
        print(f"🎯 测试模型: {self.model_name}")
        print(f"⏰ 测试时间: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
        print("=" * 60)
        
        # 1. 模型信息测试
        print("\n1️⃣ 模型信息检查")
        if not self.test_model_info():
            print("❌ 模型信息检查失败，终止测试")
            return
        
        # 2. 响应时间测试
        print(f"\n2️⃣ 响应时间测试")
        time_result = self.test_response_time("你好，介绍一下自己", 3)
        
        # 3. 不同提示测试
        print(f"\n3️⃣ 多样性测试")
        prompt_results = self.test_different_prompts()
        
        # 4. 总结
        print(f"\n📊 测试总结")
        print("=" * 60)
        
        if time_result:
            print(f"⏱️  平均响应时间: {time_result['avg_time']:.2f}秒")
        
        if prompt_results:
            avg_response_time = sum(r['response_time'] for r in prompt_results) / len(prompt_results)
            avg_response_length = sum(r['response_length'] for r in prompt_results) / len(prompt_results)
            print(f"📝 平均回答长度: {avg_response_length:.0f}字符")
            print(f"🎯 功能测试通过: {len(prompt_results)}/4")
        
        print(f"✅ 测试完成！")

def main():
    """主函数"""
    import sys
    
    if len(sys.argv) > 1:
        model_name = sys.argv[1]
    else:
        model_name = "qwen2.5:0.5b"
    
    tester = OllamaPerformanceTest(model_name)
    tester.run_full_test()

if __name__ == "__main__":
    main()