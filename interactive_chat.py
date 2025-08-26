#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Ollama 交互式聊天工具
"""

import requests
import json
import sys

class OllamaChat:
    def __init__(self, model_name="qwen2.5:0.5b", base_url="http://localhost:11434"):
        self.model_name = model_name
        self.base_url = base_url
        self.conversation_history = []
    
    def is_service_running(self):
        """检查Ollama服务是否运行"""
        try:
            response = requests.get(f"{self.base_url}/api/tags", timeout=5)
            return response.status_code == 200
        except requests.exceptions.RequestException:
            return False
    
    def chat(self, prompt, use_context=True):
        """与模型对话"""
        try:
            # 如果使用上下文，将历史对话加入到prompt中
            if use_context and self.conversation_history:
                context = "\n".join([f"用户: {item['user']}\n助手: {item['assistant']}" 
                                   for item in self.conversation_history[-3:]])  # 只保留最近3轮对话
                full_prompt = f"对话历史：\n{context}\n\n当前问题：{prompt}"
            else:
                full_prompt = prompt
            
            data = {
                "model": self.model_name,
                "prompt": full_prompt,
                "stream": False,
                "options": {
                    "temperature": 0.7,  # 控制创造性
                    "top_p": 0.9,       # 控制多样性
                    "max_tokens": 500   # 限制回复长度
                }
            }
            
            print("🤖 正在思考...", end="", flush=True)
            response = requests.post(f"{self.base_url}/api/generate", json=data, timeout=30)
            print("\r" + " " * 20 + "\r", end="")  # 清除"正在思考..."
            
            if response.status_code == 200:
                result = response.json().get("response", "").strip()
                
                # 保存对话历史
                self.conversation_history.append({
                    "user": prompt,
                    "assistant": result
                })
                
                return result
            else:
                return f"❌ 请求失败，状态码: {response.status_code}"
                
        except requests.exceptions.RequestException as e:
            return f"❌ 网络请求失败: {e}"
        except Exception as e:
            return f"❌ 发生错误: {e}"
    
    def run_interactive_chat(self):
        """运行交互式聊天"""
        print("=" * 60)
        print("🎯 Ollama 交互式聊天工具")
        print(f"📱 当前模型: {self.model_name}")
        print("=" * 60)
        
        # 检查服务状态
        if not self.is_service_running():
            print("❌ Ollama 服务未运行！请先启动 Ollama 服务")
            return
        
        print("✅ 服务连接成功！")
        print("\n💡 使用提示:")
        print("  - 输入 'quit' 或 'exit' 退出")
        print("  - 输入 'clear' 清除对话历史")
        print("  - 输入 'help' 查看更多命令")
        print("\n开始聊天吧！\n")
        
        while True:
            try:
                # 获取用户输入
                user_input = input("👤 你: ").strip()
                
                if not user_input:
                    continue
                
                # 处理特殊命令
                if user_input.lower() in ['quit', 'exit', '退出']:
                    print("👋 再见！")
                    break
                elif user_input.lower() in ['clear', '清除']:
                    self.conversation_history.clear()
                    print("🧹 对话历史已清除")
                    continue
                elif user_input.lower() in ['help', '帮助']:
                    self.show_help()
                    continue
                elif user_input.lower() in ['history', '历史']:
                    self.show_history()
                    continue
                
                # 与模型对话
                response = self.chat(user_input)
                print(f"🤖 助手: {response}")
                print()
                
            except KeyboardInterrupt:
                print("\n\n👋 程序中断，再见！")
                break
            except EOFError:
                print("\n\n👋 输入结束，再见！")
                break
    
    def show_help(self):
        """显示帮助信息"""
        print("\n📚 可用命令:")
        print("  quit/exit/退出  - 退出程序")
        print("  clear/清除      - 清除对话历史")
        print("  help/帮助       - 显示此帮助")
        print("  history/历史    - 显示对话历史")
        print()
    
    def show_history(self):
        """显示对话历史"""
        if not self.conversation_history:
            print("📝 暂无对话历史")
            return
        
        print(f"\n📝 对话历史 (共 {len(self.conversation_history)} 轮):")
        for i, item in enumerate(self.conversation_history, 1):
            print(f"\n--- 第 {i} 轮 ---")
            print(f"👤 你: {item['user']}")
            print(f"🤖 助手: {item['assistant']}")
        print()

def main():
    """主函数"""
    if len(sys.argv) > 1:
        model_name = sys.argv[1]
    else:
        model_name = "qwen2.5:0.5b"
    
    chat_bot = OllamaChat(model_name)
    chat_bot.run_interactive_chat()

if __name__ == "__main__":
    main()