# Ollama 本地大模型部署指南

## 1. 安装 Ollama

### 下载安装
1. 访问官网：https://ollama.com/download
2. 下载 Windows 版本安装程序
3. 运行安装程序完成安装

### 验证安装
```bash
ollama --version
```

## 2. 推荐的轻量级模型

### Qwen2.5 系列（阿里通义千问）
- `qwen2.5:0.5b` - 0.5B参数，约400MB
- `qwen2.5:1.5b` - 1.5B参数，约1GB
- `qwen2.5:3b` - 3B参数，约2GB

### Gemma2 系列
- `gemma2:2b` - 2B参数，约1.6GB

## 3. 基本使用命令

### 下载并运行模型
```bash
# 下载并运行 Qwen2.5 0.5B（最小版本）
ollama run qwen2.5:0.5b

# 下载并运行 Qwen2.5 1.5B
ollama run qwen2.5:1.5b
```

### 其他常用命令
```bash
# 查看已安装的模型
ollama list

# 查看运行中的模型
ollama ps

# 停止模型
ollama stop qwen2.5:0.5b

# 删除模型
ollama rm qwen2.5:0.5b
```

## 4. 使用方式

### 命令行交互
直接在终端中与模型对话：
```bash
ollama run qwen2.5:0.5b
>>> 你好，请介绍一下自己
```

### HTTP API 调用
模型运行后，可通过 HTTP API 调用：
```bash
curl http://localhost:11434/api/generate -d '{
  "model": "qwen2.5:0.5b",
  "prompt": "你好，请介绍一下自己"
}'
```

### Python 集成
```python
import requests

def chat_with_ollama(prompt, model="qwen2.5:0.5b"):
    url = "http://localhost:11434/api/generate"
    data = {
        "model": model,
        "prompt": prompt,
        "stream": False
    }
    
    response = requests.post(url, json=data)
    return response.json()["response"]

# 使用示例
result = chat_with_ollama("你好，请介绍一下自己")
print(result)
```

## 5. 注意事项

1. **系统要求**：
   - 至少 8GB RAM（推荐 16GB+）
   - 足够的磁盘空间存储模型

2. **端口**：
   - Ollama 默认运行在 11434 端口
   - 确保端口未被占用

3. **网络**：
   - 首次下载模型需要网络连接
   - 模型文件较大，建议稳定网络环境

## 6. 故障排除

- 如果安装后命令不识别，重启终端或重启系统
- 如果下载缓慢，可以考虑使用代理
- 如果内存不足，选择更小的模型版本