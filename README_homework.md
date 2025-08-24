# 聊天机器人对比测试作业

## 作业要求

1. **运行和测试第1部分的聊天机器人（ChatBot-Only）**，并尝试找到一个其无法回答正确的事实性问题。
2. **使用联网查询工具（如：Tavily）**，在第2部分的聊天机器人（ChatBot + Tool）上测试相同问题，并对比生成结果。

## 项目文件说明

### 主要文件

- `homework_chatbot_comparison.py` - 完整的对比测试系统（基于LangGraph）
- `simple_test.py` - 简化版测试脚本（快速演示）
- `README_homework.md` - 本说明文档

### 依赖要求

```bash
pip install langchain-openai langchain-community tavily-python langgraph
```

## 环境配置

### 1. 设置OpenAI API密钥

```bash
# Windows
set OPENAI_API_KEY=your_openai_api_key_here

# Linux/Mac
export OPENAI_API_KEY=your_openai_api_key_here
```

### 2. 设置Tavily API密钥（可选）

访问 [Tavily官网](https://tavily.com/) 注册账号并获取API密钥：

```bash
# Windows
set TAVILY_API_KEY=your_tavily_api_key_here

# Linux/Mac
export TAVILY_API_KEY=your_tavily_api_key_here
```

## 使用方法

### 方法1：使用完整版测试系统

```bash
python homework_chatbot_comparison.py
```

**功能特点：**
- 基于LangGraph构建的完整聊天机器人系统
- 支持交互式测试
- 自动对比两个版本的回答
- 包含预设测试问题

**交互命令：**
- 直接输入问题进行测试
- 输入 `compare` 运行预设问题对比测试
- 输入 `quit` 或 `exit` 退出

### 方法2：使用简化版测试脚本

```bash
python simple_test.py
```

**功能特点：**
- 快速演示两个聊天机器人的差异
- 自动运行预设的测试问题
- 适合快速验证和演示

## 测试问题建议

以下是一些适合测试的问题类型：

### 1. 时效性问题（基础版本可能无法正确回答）
- "2024年最新的AI技术有哪些？"
- "最近的世界新闻有哪些？"
- "2024年奥运会的情况如何？"
- "最新的科技公司动态有哪些？"

### 2. 专业领域问题
- "介绍一下最新的编程语言趋势"
- "最新的机器学习算法有哪些？"
- "当前最热门的创业领域是什么？"

### 3. 实时信息问题
- "今天的天气怎么样？"
- "最新的股票市场情况如何？"
- "最近有什么重要的科技会议？"

## 预期结果分析

### ChatBot-Only版本的特点
- 基于训练数据的回答
- 可能包含过时或不准确的信息
- 回答相对简洁
- 无法获取最新信息

### ChatBot + Tool版本的特点
- 能够搜索最新信息
- 回答更加详细和准确
- 包含网络搜索的结果
- 能够处理时效性问题

## 对比指标

1. **回答准确性**：工具版本应该提供更准确的最新信息
2. **回答详细程度**：工具版本通常提供更详细的回答
3. **信息时效性**：工具版本能够获取最新信息
4. **回答长度**：工具版本通常回答更长

## 故障排除

### 常见问题

1. **API密钥错误**
   - 确保正确设置了环境变量
   - 检查API密钥是否有效

2. **网络连接问题**
   - 确保网络连接正常
   - 检查防火墙设置

3. **依赖包问题**
   - 确保安装了所有必要的包
   - 尝试更新到最新版本

### 错误信息

- `OPENAI_API_KEY not found` - 需要设置OpenAI API密钥
- `TAVILY_API_KEY not found` - 需要设置Tavily API密钥（可选）
- `ModuleNotFoundError` - 需要安装缺失的依赖包

## 扩展功能

### 自定义测试问题

你可以修改代码中的测试问题列表，添加你感兴趣的问题：

```python
test_questions = [
    "你的自定义问题1",
    "你的自定义问题2",
    # ... 更多问题
]
```

### 添加更多工具

可以扩展系统以支持更多工具：

```python
from langchain_community.tools import DuckDuckGoSearchRun
from langchain_community.tools import WikipediaQueryRun

# 添加更多搜索工具
tools = [
    TavilySearchResults(max_results=2),
    DuckDuckGoSearchRun(),
    WikipediaQueryRun()
]
```

## 作业提交

完成测试后，请提交以下内容：

1. **测试结果截图**：展示两个版本的对比结果
2. **问题分析**：说明你发现的基础版本无法正确回答的问题
3. **对比分析**：详细分析两个版本的差异
4. **改进建议**：提出可能的改进方案

## 技术栈

- **LangChain** - 大语言模型应用框架
- **LangGraph** - 状态图和工作流管理
- **OpenAI GPT-4o-mini** - 语言模型
- **Tavily Search** - 网络搜索工具
- **Python** - 编程语言

## 参考资料

- [LangGraph官方文档](https://python.langchain.com/docs/langgraph/)
- [Tavily Search文档](https://python.langchain.com/docs/integrations/tools/tavily_search/)
- [LangChain工具集成](https://python.langchain.com/docs/modules/agents/tools/)
