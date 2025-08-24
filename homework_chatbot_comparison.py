#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
作业：聊天机器人对比测试
1. 运行和测试第1部分的聊天机器人（ChatBot-Only），并尝试找到一个其无法回答正确的事实性问题。
2. 使用联网查询工具（如：Tavily），在第2部分的聊天机器人（ChatBot + Tool）上测试相同问题，并对比生成结果。
"""

import os
import json
from typing import Annotated, Literal
from typing_extensions import TypedDict

from langchain_openai import ChatOpenAI
from langchain_community.tools.tavily_search import TavilySearchResults
from langchain_core.messages import BaseMessage, ToolMessage
from langgraph.graph import StateGraph, START
from langgraph.graph.message import add_messages


class State(TypedDict):
    """状态定义，用于管理对话消息"""
    messages: Annotated[list, add_messages]


class BasicToolNode:
    """工具执行节点，用于处理工具调用"""
    
    def __init__(self, tools: list) -> None:
        self.tools_by_name = {tool.name: tool for tool in tools}

    def __call__(self, inputs: dict):
        """执行工具调用"""
        if messages := inputs.get("messages", []):
            message = messages[-1]
        else:
            raise ValueError("输入中未找到消息")

        outputs = []
        for tool_call in message.tool_calls:
            tool_result = self.tools_by_name[tool_call["name"]].invoke(
                tool_call["args"]
            )
            outputs.append(
                ToolMessage(
                    content=json.dumps(tool_result, ensure_ascii=False),
                    name=tool_call["name"],
                    tool_call_id=tool_call["id"],
                )
            )
        return {"messages": outputs}


def route_tools(state: State) -> Literal["tools", "__end__"]:
    """路由函数，检查是否需要调用工具"""
    if isinstance(state, list):
        ai_message = state[-1]
    elif messages := state.get("messages", []):
        ai_message = messages[-1]
    else:
        raise ValueError(f"输入状态中未找到消息: {state}")

    if hasattr(ai_message, "tool_calls") and len(ai_message.tool_calls) > 0:
        return "tools"
    return "__end__"


class ChatbotComparison:
    """聊天机器人对比测试类"""
    
    def __init__(self):
        """初始化聊天机器人"""
        self.chatbot_only = None
        self.chatbot_with_tools = None
        self.setup_chatbots()
    
    def setup_chatbots(self):
        """设置两个聊天机器人"""
        # 设置OpenAI API密钥（请确保已设置环境变量）
        if not os.getenv("OPENAI_API_KEY"):
            print("警告：请设置OPENAI_API_KEY环境变量")
        
        # 设置Tavily API密钥（可选，用于工具版本）
        if not os.getenv("TAVILY_API_KEY"):
            print("警告：未设置TAVILY_API_KEY，工具版本可能无法正常工作")
        
        # 创建基础聊天机器人（ChatBot-Only）
        self.setup_chatbot_only()
        
        # 创建带工具的聊天机器人（ChatBot + Tool）
        self.setup_chatbot_with_tools()
    
    def setup_chatbot_only(self):
        """设置基础聊天机器人"""
        print("正在设置基础聊天机器人（ChatBot-Only）...")
        
        # 创建状态图
        graph_builder = StateGraph(State)
        
        # 初始化LLM
        chat_model = ChatOpenAI(model="gpt-4o-mini")
        
        # 定义聊天节点
        def chatbot(state: State):
            return {"messages": [chat_model.invoke(state["messages"])]}
        
        # 添加节点和边
        graph_builder.add_node("chatbot", chatbot)
        graph_builder.add_edge(START, "chatbot")
        graph_builder.add_edge("chatbot", "__end__")
        
        # 编译图
        self.chatbot_only = graph_builder.compile()
        print("✓ 基础聊天机器人设置完成")
    
    def setup_chatbot_with_tools(self):
        """设置带工具的聊天机器人"""
        print("正在设置带工具的聊天机器人（ChatBot + Tool）...")
        
        try:
            # 创建状态图
            graph_builder = StateGraph(State)
            
            # 初始化LLM和工具
            chat_model = ChatOpenAI(model="gpt-4o-mini")
            tool = TavilySearchResults(max_results=3)
            tools = [tool]
            
            # 绑定工具到LLM
            llm_with_tools = chat_model.bind_tools(tools)
            
            # 定义聊天节点
            def chatbot(state: State):
                return {"messages": [llm_with_tools.invoke(state["messages"])]}
            
            # 添加节点
            graph_builder.add_node("chatbot", chatbot)
            graph_builder.add_node("tools", BasicToolNode(tools))
            
            # 添加条件边
            graph_builder.add_conditional_edges(
                "chatbot",
                route_tools,
                {
                    "tools": "tools",
                    "__end__": "__end__"
                }
            )
            
            # 添加边
            graph_builder.add_edge(START, "chatbot")
            graph_builder.add_edge("tools", "chatbot")
            
            # 编译图
            self.chatbot_with_tools = graph_builder.compile()
            print("✓ 带工具的聊天机器人设置完成")
            
        except Exception as e:
            print(f"✗ 带工具的聊天机器人设置失败: {e}")
            print("请确保已正确设置TAVILY_API_KEY环境变量")
            self.chatbot_with_tools = None
    
    def test_chatbot_only(self, question: str) -> str:
        """测试基础聊天机器人"""
        if not self.chatbot_only:
            return "错误：基础聊天机器人未正确初始化"
        
        try:
            print(f"\n🤖 基础聊天机器人回答：")
            print(f"问题：{question}")
            
            # 执行聊天机器人
            events = self.chatbot_only.stream({"messages": [("user", question)]})
            
            response = ""
            for event in events:
                for value in event.values():
                    if isinstance(value["messages"][-1], BaseMessage):
                        response = value["messages"][-1].content
                        print(f"回答：{response}")
            
            return response
            
        except Exception as e:
            error_msg = f"基础聊天机器人测试失败: {e}"
            print(error_msg)
            return error_msg
    
    def test_chatbot_with_tools(self, question: str) -> str:
        """测试带工具的聊天机器人"""
        if not self.chatbot_with_tools:
            return "错误：带工具的聊天机器人未正确初始化"
        
        try:
            print(f"\n🔧 带工具的聊天机器人回答：")
            print(f"问题：{question}")
            
            # 执行聊天机器人
            events = self.chatbot_with_tools.stream({"messages": [("user", question)]})
            
            response = ""
            for event in events:
                for value in event.values():
                    if isinstance(value["messages"][-1], BaseMessage):
                        response = value["messages"][-1].content
                        print(f"回答：{response}")
            
            return response
            
        except Exception as e:
            error_msg = f"带工具的聊天机器人测试失败: {e}"
            print(error_msg)
            return error_msg
    
    def compare_responses(self, question: str):
        """对比两个聊天机器人的回答"""
        print(f"\n{'='*60}")
        print(f"问题对比测试：{question}")
        print(f"{'='*60}")
        
        # 测试基础版本
        response_only = self.test_chatbot_only(question)
        
        # 测试工具版本
        response_with_tools = self.test_chatbot_with_tools(question)
        
        # 输出对比结果
        print(f"\n{'='*60}")
        print("对比结果：")
        print(f"{'='*60}")
        print(f"基础版本回答长度：{len(response_only)} 字符")
        print(f"工具版本回答长度：{len(response_with_tools)} 字符")
        
        if "错误" in response_only or "错误" in response_with_tools:
            print("注意：其中一个版本出现错误，无法进行完整对比")
        else:
            print("\n主要差异：")
            if len(response_with_tools) > len(response_only):
                print("- 工具版本提供了更详细的回答")
            else:
                print("- 基础版本的回答相对简洁")
            
            # 检查是否包含搜索相关内容
            if "http" in response_with_tools or "搜索" in response_with_tools:
                print("- 工具版本包含了网络搜索的信息")
            else:
                print("- 工具版本可能未使用搜索功能")
    
    def interactive_test(self):
        """交互式测试模式"""
        print("\n🎯 进入交互式测试模式")
        print("输入 'quit' 或 'exit' 退出")
        print("输入 'compare' 进行对比测试")
        
        while True:
            try:
                user_input = input("\n请输入问题: ").strip()
                
                if user_input.lower() in ["quit", "exit", "q"]:
                    print("再见！")
                    break
                
                if user_input.lower() == "compare":
                    # 预设一些测试问题
                    test_questions = [
                        "2024年最新的AI技术有哪些？",
                        "最近的世界新闻有哪些？",
                        "介绍一下最新的编程语言趋势",
                        "2024年奥运会的情况如何？"
                    ]
                    
                    print("\n开始预设问题对比测试...")
                    for question in test_questions:
                        self.compare_responses(question)
                        input("\n按回车键继续下一个问题...")
                    
                    continue
                
                if not user_input:
                    continue
                
                # 进行对比测试
                self.compare_responses(user_input)
                
            except KeyboardInterrupt:
                print("\n\n再见！")
                break
            except Exception as e:
                print(f"测试过程中出现错误: {e}")


def main():
    """主函数"""
    print("🚀 聊天机器人对比测试系统")
    print("="*50)
    
    # 创建对比测试实例
    comparison = ChatbotComparison()
    
    # 检查初始化状态
    if not comparison.chatbot_only:
        print("❌ 基础聊天机器人初始化失败")
        return
    
    if not comparison.chatbot_with_tools:
        print("⚠️  带工具的聊天机器人初始化失败，将只测试基础版本")
    
    # 开始交互式测试
    comparison.interactive_test()


if __name__ == "__main__":
    main()
