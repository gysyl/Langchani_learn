# Windows 快速开始指南

## 准备工作

### 1. 安装 Ollama（Windows）
- 下载：https://ollama.ai（点击 Download）
- 下载适用于 Windows 的安装程序
- 运行安装程序，按默认选项安装
- 安装完成后，Ollama 会自动在后台运行

### 2. 验证 Ollama 安装
打开命令行（cmd 或 PowerShell）：
```bash
ollama --version
```

### 3. 拉取模型
```bash
# 推荐：速度快，质量好
ollama pull mistral

# 或者用更快的轻量模型
ollama pull orca-mini
ollama pull neural-chat
```

验证模型已安装：
```bash
ollama list
```

## 项目配置

### 1. 复制项目文件到 Windows
在 Windows 上创建项目目录：
```bash
mkdir langchain_learn
cd langchain_learn
```

复制这些文件：
- `requirements.txt`
- `.env`
- `01_basic_ollama.py`
- `02_advanced_ollama.py`
- `03_interactive_assistant.py`
- `README.md`

### 2. 创建虚拟环境
```bash
python -m venv venv
.\venv\Scripts\activate
```

### 3. 安装依赖
```bash
pip install -r requirements.txt
```

### 4. 运行脚本
```bash
# 基础示例
python 01_basic_ollama.py

# 高级示例
python 02_advanced_ollama.py

# 交互式助手
python 03_interactive_assistant.py
```

## Windows 特定注意事项

### GPU 支持
如果你的 Windows 主机有 NVIDIA GPU：
- Ollama 会自动检测并使用 GPU
- 速度会快 10-50 倍！

### 检查 GPU 使用
运行脚本时，可以在另一个终端监控：
```bash
# NVIDIA GPU
nvidia-smi

# AMD GPU
rocm-smi
```

### 防火墙
如果需要从其他设备访问 Ollama API，编辑 `.env`：
```env
OLLAMA_HOST=0.0.0.0:11434
```

然后在 cmd 中设置：
```bash
set OLLAMA_HOST=0.0.0.0:11434
ollama serve
```

## 快速测试

在 PowerShell 中测试 Ollama：
```powershell
$response = Invoke-WebRequest -Uri "http://127.0.0.1:11434/api/tags" -Method Get
$response.Content
```

在 cmd 中测试：
```bash
curl http://127.0.0.1:11434/api/tags
```

## 常见问题

### Q: Ollama 如何启动/停止？
A: 
- 启动：运行 Ollama 应用
- 停止：从系统托盘关闭或结束进程

### Q: 如何查看 Ollama 日志？
A: 
- 打开 `%APPDATA%\Ollama\logs`

### Q: 脚本很慢怎么办？
A:
- 检查 GPU 是否在使用：`nvidia-smi`
- 尝试更小的模型：`ollama pull orca-mini`
- 确保 Ollama 服务正在运行

### Q: 如何修改模型？
A: 编辑 Python 脚本中的：
```python
llm = Ollama(
    model="mistral",  # 改成你要用的模型名
    base_url="http://127.0.0.1:11434"
)
```

## 性能提示

### GPU 加速
- NVIDIA：自动检测 CUDA
- AMD：自动检测 ROCm
- Intel：部分 GPU 可用

### 优化性能
1. 关闭其他占用 GPU 的应用
2. 使用更小的模型（orca-mini 更快）
3. 增加 context 长度会减慢速度
4. 限制生成长度：
```python
# 在 invoke 时添加参数
response = llm.invoke("你的提示", max_tokens=100)
```

## 故障排除

### Ollama 无法连接
```bash
# 检查服务
Get-Service -Name "*ollama*"  # PowerShell
sc query ollama              # cmd

# 重启 Ollama
taskkill /IM ollama.exe
# 然后重新打开 Ollama 应用
```

### Python 模块找不到
```bash
# 确保虚拟环境已激活
.\venv\Scripts\activate

# 重新安装依赖
pip install --upgrade -r requirements.txt
```

### 模型下载中断
```bash
# 重新拉取（会继续下载）
ollama pull mistral
```

## 性能预期

| 模型 | 参数 | CPU | GPU (NVIDIA) | 首词延迟 | 吞吐量 |
|------|------|-----|------------|---------|--------|
| mistral | 7B | ~15-30s | ~1-3s | 很长 | 很快 |
| orca-mini | 3B | ~5-10s | ~0.5s | 中等 | 快 |
| tinyllama | 1B | ~2-3s | ~0.2s | 很短 | 极快 |

注：实际时间取决于你的硬件配置

## 后续学习

1. 修改脚本中的提示词
2. 尝试不同的模型
3. 集成向量数据库（RAG）
4. 构建更复杂的应用

祝学习愉快！🚀
