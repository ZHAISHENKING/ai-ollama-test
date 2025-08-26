# Ollama 本地大模型交互工具

🤖 一个用于与 Ollama 本地大模型进行交互的 Python 工具集合

## 📋 项目简介

本项目提供了与 Ollama 本地大模型服务交互的完整解决方案，包括基础API调用、交互式聊天、性能测试等功能。适合学习大模型部署和开发AI应用的开发者使用。

## ✨ 主要功能

- 🔧 **基础示例**: 演示Ollama API的基本调用方法
- 💬 **交互式聊天**: 支持连续对话和上下文记忆的聊天界面
- 📊 **性能测试**: 测试模型响应时间和功能表现
- 🛠️ **环境检查**: 自动检查和配置运行环境
- 📖 **完整文档**: 详细的部署和使用指南

## 🚀 快速开始

### 前置要求

- Python 3.7+
- [Ollama](https://ollama.com/download) 已安装

### 安装步骤

1. **克隆项目**
   ```bash
   git clone <your-repo-url>
   cd oll
   ```

2. **安装依赖**
   ```bash
   pip install -r requirements.txt
   ```

3. **检查环境**（Windows用户）
   ```bash
   setup_check.bat
   ```

4. **启动Ollama服务**
   ```bash
   ollama serve
   ```

5. **下载推荐模型**
   ```bash
   ollama pull qwen2.5:0.5b
   ```

## 🎯 使用方式

### 基础示例
```bash
python ollama_example.py
```

### 交互式聊天
```bash
python interactive_chat.py
```

### 性能测试
```bash
python performance_test.py
```

### 自定义模型测试
```bash
python performance_test.py qwen2.5:1.5b
```

## 📁 项目结构

```
oll/
├── ollama_example.py      # 基础API调用示例
├── interactive_chat.py    # 交互式聊天工具
├── performance_test.py    # 性能测试脚本
├── setup_check.bat       # 环境检查脚本(Windows)
├── requirements.txt      # Python依赖
├── ollama_guide.md      # Ollama使用指南
├── deployment_report.md # 部署成果报告
└── README.md           # 项目说明
```

## 📊 推荐模型

| 模型 | 参数量 | 大小 | 用途 |
|------|--------|------|------|
| qwen2.5:0.5b | 0.5B | ~400MB | 轻量级测试 |
| qwen2.5:1.5b | 1.5B | ~1GB | 日常使用 |
| qwen2.5:3b | 3B | ~2GB | 高质量输出 |
| gemma2:2b | 2B | ~1.6GB | 替代选择 |

## 🔧 API使用示例

```python
from ollama_example import OllamaClient

# 创建客户端
client = OllamaClient()

# 检查服务状态
if client.is_running():
    # 与模型对话
    response = client.chat("qwen2.5:0.5b", "你好，请介绍一下自己")
    print(response)
```

## 📖 详细文档

- [Ollama 使用指南](ollama_guide.md) - 完整的安装和使用说明
- [部署成果报告](deployment_report.md) - 性能测试结果和使用建议

## 🎛️ 配置说明

### 环境变量
项目默认连接到 `http://localhost:11434`，如需修改可在代码中调整 `base_url` 参数。

### 模型配置
可在各脚本中修改 `model_name` 参数来使用不同的模型。

## 🔍 故障排除

### 常见问题

1. **Ollama服务未运行**
   ```bash
   ollama serve
   ```

2. **模型未安装**
   ```bash
   ollama pull qwen2.5:0.5b
   ```

3. **依赖缺失**
   ```bash
   pip install -r requirements.txt
   ```

4. **端口被占用**
   - 检查11434端口是否被其他服务占用
   - 重启Ollama服务

## 🤝 贡献

欢迎提交Issue和Pull Request来改进这个项目！

## 📄 许可证

MIT License

## 🙋‍♂️ 联系方式

如有问题，请提交Issue或通过以下方式联系：

- GitHub Issues: [项目Issues页面]
- 邮箱: [your-email@example.com]

---

⭐ 如果这个项目对你有帮助，请给个星标支持一下！