# LangChain + Ollama 完整示例

这个目录包含了使用 LangChain 和 Ollama 的完整示例，展示了如何构建本地 AI 应用。

## 项目结构

```
langchain_learn/
├── .env                      # 环境配置
├── requirements.txt          # 依赖列表
├── 01_basic_ollama.py       # 基础示例
├── 02_advanced_ollama.py    # 高级示例
├── 03_interactive_assistant.py # 交互式助手
└── README.md                # 本文件
```

## 前置要求

✅ 已完成的配置：
- Python 3.12+
- 虚拟环境 `.venv`
- 依赖包已安装（langchain, ollama 等）
- Ollama 已安装并运行
- mistral 模型已拉取
- 4GB swap 已启用

## 快速开始

### 1. 激活虚拟环境

```bash
cd /home/gongyi/langchain_learn
source .venv/bin/activate
```

### 2. 运行示例

#### 基础示例
展示直接调用模型、使用提示模板、多轮对话等基础用法：

```bash
python 01_basic_ollama.py
```

**示例输出：**
- 直接调用模型获取回复
- 使用提示模板生成内容
- 模拟多轮对话

#### 高级示例
展示链式处理、文本分类、上下文管理等高级特性：

```bash
python 02_advanced_ollama.py
```

**示例包含：**
- 链式处理和上下文传递
- 文本分类与情感分析
- 自定义处理函数
- 多步骤学习计划生成

#### 交互式助手
实时互动的 AI 助手，支持对话记录管理：

```bash
python 03_interactive_assistant.py
```

**功能：**
- 实时对话输入
- 对话历史记录
- 命令支持：
  - `history` - 查看对话历史
  - `clear` - 清除对话历史
  - `quit` / `exit` - 退出程序

## 核心概念解析

### LangChain 基本组件

1. **LLM（语言模型）**
   ```python
   from langchain_community.llms import Ollama
   llm = Ollama(model="mistral", base_url="http://127.0.0.1:11434")
   ```

2. **提示模板（Prompt Template）**
   ```python
   from langchain_core.prompts import ChatPromptTemplate
   prompt = ChatPromptTemplate.from_template("你好 {name}")
   ```

3. **链（Chain）**
   ```python
   chain = prompt | llm | output_parser
   result = chain.invoke({"name": "世界"})
   ```

4. **输出解析器（Output Parser）**
   ```python
   from langchain_core.output_parsers import StrOutputParser
   parser = StrOutputParser()
   ```

### Ollama 集成

```python
# 初始化 Ollama LLM
llm = Ollama(
    model="mistral",           # 模型名称
    base_url="http://127.0.0.1:11434"  # Ollama API 地址
)

# 调用模型
response = llm.invoke("你好")
```

## 常见问题

### Q: 运行脚本时显示"模型需要更多内存"
A: Swap 已启用，如果仍然缓慢，可以：
- 使用更小的模型：`ollama pull mistral-small`
- 增加 swap 大小
- 确保 Ollama 服务已启动：`sudo systemctl status ollama`

### Q: 如何检查 Ollama 是否正在运行？
A: 
```bash
curl http://127.0.0.1:11434/api/tags
```

### Q: 如何添加更多模型？
A:
```bash
ollama pull llama-mini      # 拉取其他模型
ollama list                 # 列出已安装模型
```

### Q: 如何在脚本中切换模型？
A:
```python
llm = Ollama(model="llama-mini", base_url="http://127.0.0.1:11434")
```

## 环境配置

`.env` 文件包含：
```env
OPENAI_API_KEY=your_api_key_here  # （可选）OpenAI API 密钥
OLLAMA_HOST=http://127.0.0.1:11434  # Ollama 服务地址
```

## 下一步

1. **修改示例代码**探索不同的提示和链式组合
2. **构建自己的应用**，如：
   - 文本分类器
   - Q&A 系统
   - 内容生成工具
   - 代码助手
3. **集成其他功能**：
   - 向量数据库（Chroma, Faiss）
   - 内存管理（Memory）
   - 工具和代理（Tools & Agents）

## 有用的链接

- [LangChain 官方文档](https://python.langchain.com/)
- [Ollama 官方网站](https://ollama.ai/)
- [Mistral 模型信息](https://mistral.ai/)

## 故障排查

### 问题：连接拒绝 (Connection refused)
```bash
# 检查 Ollama 是否运行
sudo systemctl status ollama
# 如果未运行，启动它
sudo systemctl start ollama
```

### 问题：超时错误
- 增加 swap 空间或内存
- 检查网络连接
- 检查 Ollama 日志：`journalctl -u ollama -f`

### 问题：模型加载缓慢
- 这是正常的，首次加载可能需要 1-2 分钟
- 后续调用会更快（模型保留在内存中）

## 许可证

示例代码可自由使用和修改。
