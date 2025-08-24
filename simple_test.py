#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
简化测试脚本：快速演示聊天机器人对比
"""

import os
from langchain_openai import ChatOpenAI
from langchain_community.tools.tavily_search import TavilySearchResults


def test_basic_chatbot(question: str) -> str:
    """测试基础聊天机器人（无工具）"""
    try:
        # 初始化LLM
        chat_model = ChatOpenAI(model="gpt-4o-mini")
        
        # 直接调用模型
        response = chat_model.invoke(question)
        return response.content
        
    except Exception as e:
        return f"错误：{e}"


def test_chatbot_with_tools(question: str) -> str:
    """测试带工具的聊天机器人"""
    try:
        # 初始化LLM和工具
        chat_model = ChatOpenAI(model="gpt-4o-mini")
        tool = TavilySearchResults(max_results=2)
        
        # 绑定工具到LLM
        llm_with_tools = chat_model.bind_tools([tool])
        
        # 调用模型
        response = llm_with_tools.invoke(question)
        return response.content
        
    except Exception as e:
        return f"错误：{e}"


def main():
    """主函数"""
    print("🤖 聊天机器人对比测试（简化版）")
    print("="*50)
    
    # 检查API密钥
    if not os.getenv("OPENAI_API_KEY"):
        print("❌ 请设置OPENAI_API_KEY环境变量")
        return
    
    if not os.getenv("TAVILY_API_KEY"):
        print("⚠️  未设置TAVILY_API_KEY，工具版本可能无法正常工作")
    
    # 测试问题列表
    test_questions = [
        "2024年最新的AI技术有哪些？",
        "最近的世界新闻有哪些？",
        "介绍一下最新的编程语言趋势",
        "2024年奥运会的情况如何？",
        "最新的科技公司动态有哪些？"
    ]
    
    print(f"\n将测试 {len(test_questions)} 个问题...")
    
    for i, question in enumerate(test_questions, 1):
        print(f"\n{'='*60}")
        print(f"测试问题 {i}: {question}")
        print(f"{'='*60}")
        
        # 测试基础版本
        print("\n🤖 基础聊天机器人回答：")
        try:
            basic_response = test_basic_chatbot(question)
            print(f"回答：{basic_response[:200]}...")
        except Exception as e:
            print(f"错误：{e}")
        
        # 测试工具版本
        print("\n🔧 带工具的聊天机器人回答：")
        try:
            tool_response = test_chatbot_with_tools(question)
            print(f"回答：{tool_response[:200]}...")
        except Exception as e:
            print(f"错误：{e}")
        
        # 简单对比
        print(f"\n📊 对比结果：")
        print(f"基础版本回答长度：{len(basic_response) if 'basic_response' in locals() else 0} 字符")
        print(f"工具版本回答长度：{len(tool_response) if 'tool_response' in locals() else 0} 字符")
        
        if i < len(test_questions):
            input("\n按回车键继续下一个问题...")


if __name__ == "__main__":
    main()
