# ChatPPT - 多文档RAG引擎应用

一个基于MCP（Model Context Protocol）的多文档RAG（Retrieval-Augmented Generation）引擎应用，支持PDF文档的智能问答和分析。

## 功能特性

- 🔍 **多文档处理**: 支持批量处理PDF文档
- 🤖 **智能问答**: 基于RAG技术的文档问答
- 🔄 **MCP集成**: 使用Model Context Protocol进行工具调用
- 📊 **交互式测试**: 提供命令行交互界面
- 🎯 **高精度检索**: 结合向量搜索和语义理解

## 技术栈

- **后端框架**: FastAPI
- **向量数据库**: ChromaDB
- **LLM**: OpenAI GPT-4 / Ollama
- **文档处理**: pdf2image, pypdfium2
- **协议**: Model Context Protocol (MCP)
- **向量化**: OpenAI Embeddings / Ollama Embeddings

## 安装使用

### 1. 安装依赖

```bash
pip install -e .
```

### 2. 环境配置

复制环境变量模板文件：

```bash
cp .env.example .env
```

编辑 `.env` 文件，配置必要的API密钥：

```bash
OPENAI_API_KEY=your_openai_api_key
# 或者使用Ollama本地模型
OLLAMA_BASE_URL=http://localhost:11434
```

### 3. 运行应用

#### 交互式测试模式

```bash
python rag_interactive_test.py
```

#### MCP集成模式

```bash
python mcp_interactive_test.py
```

## 使用说明

### 交互式命令

- `add <document_path>` - 添加文档到知识库
- `query <question>` - 查询问题
- `list` - 列出所有文档
- `delete <doc_id>` - 删除指定文档
- `clear` - 清空知识库
- `help` - 显示帮助信息
- `exit` - 退出程序

### 示例

```bash
# 添加文档
add /path/to/document.pdf

# 查询问题
query 这份报告的主要结论是什么？

# 列出所有文档
list

# 删除文档
delete doc_1
```

## 项目结构

```
app_chatppt/
├── src/                        # 源代码目录
│   ├── multi_doc_rag_engine.py # RAG引擎核心
│   ├── document_processor.py   # 文档处理器
│   └── ...
├── data/                       # 示例数据
├── rag_interactive_test.py     # 交互式测试入口
├── mcp_interactive_test.py     # MCP集成测试
├── pyproject.toml              # 项目配置
├── .env.example                # 环境变量模板
└── README.md                   # 项目文档
```

## 开发者指南

### 代码结构

- `MultiDocRAGEngine`: 核心RAG引擎，负责文档管理和问答
- `DocumentProcessor`: 文档处理器，负责PDF解析和向量化
- `MCPToolIntegration`: MCP工具集成，提供标准化的工具调用接口

### 自定义配置

可以通过修改 `pyproject.toml` 中的依赖来自定义使用的LLM和向量数据库。

## 许可证

MIT License

## 贡献

欢迎提交Issue和Pull Request来改进这个项目！
