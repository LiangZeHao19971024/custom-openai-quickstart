#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
聊天机器人对比测试作业 - 快速启动脚本
"""

import os
import sys
import subprocess


def check_dependencies():
    """检查依赖包是否已安装"""
    required_packages = [
        'langchain_openai',
        'langchain_community', 
        'langchain_core',
        'langgraph',
        'tavily'
    ]
    
    missing_packages = []
    
    for package in required_packages:
        try:
            __import__(package)
        except ImportError:
            missing_packages.append(package)
    
    if missing_packages:
        print("❌ 缺少以下依赖包：")
        for package in missing_packages:
            print(f"   - {package}")
        print("\n请运行以下命令安装依赖：")
        print("pip install -r requirements_homework.txt")
        return False
    
    print("✅ 所有依赖包已安装")
    return True


def check_api_keys():
    """检查API密钥是否已设置"""
    print("\n🔑 检查API密钥...")
    
    openai_key = os.getenv("OPENAI_API_KEY")
    tavily_key = os.getenv("TAVILY_API_KEY")
    
    if not openai_key:
        print("❌ 未设置OPENAI_API_KEY环境变量")
        print("请设置你的OpenAI API密钥：")
        print("Windows: set OPENAI_API_KEY=your_key_here")
        print("Linux/Mac: export OPENAI_API_KEY=your_key_here")
        return False
    
    print("✅ OpenAI API密钥已设置")
    
    if not tavily_key:
        print("⚠️  未设置TAVILY_API_KEY环境变量")
        print("工具版本可能无法正常工作")
        print("如需完整功能，请访问 https://tavily.com/ 获取API密钥")
    else:
        print("✅ Tavily API密钥已设置")
    
    return True


def show_menu():
    """显示菜单"""
    print("\n" + "="*50)
    print("🤖 聊天机器人对比测试作业")
    print("="*50)
    print("1. 运行完整版测试系统（推荐）")
    print("2. 运行简化版测试脚本")
    print("3. 查看作业说明")
    print("4. 安装依赖包")
    print("5. 退出")
    print("="*50)


def install_dependencies():
    """安装依赖包"""
    print("📦 正在安装依赖包...")
    try:
        subprocess.check_call([sys.executable, "-m", "pip", "install", "-r", "requirements_homework.txt"])
        print("✅ 依赖包安装完成")
    except subprocess.CalledProcessError:
        print("❌ 依赖包安装失败")
        print("请手动运行：pip install -r requirements_homework.txt")


def show_help():
    """显示帮助信息"""
    print("\n📖 作业说明")
    print("="*50)
    print("本作业要求：")
    print("1. 运行和测试第1部分的聊天机器人（ChatBot-Only）")
    print("2. 使用联网查询工具（如：Tavily），在第2部分的聊天机器人（ChatBot + Tool）上测试相同问题")
    print("3. 对比生成结果")
    print("\n推荐测试问题：")
    print("- 2024年最新的AI技术有哪些？")
    print("- 最近的世界新闻有哪些？")
    print("- 介绍一下最新的编程语言趋势")
    print("- 2024年奥运会的情况如何？")
    print("\n详细说明请查看 README_homework.md 文件")


def main():
    """主函数"""
    print("🚀 聊天机器人对比测试作业启动器")
    
    # 检查依赖
    if not check_dependencies():
        print("\n是否要自动安装依赖包？(y/n): ", end="")
        if input().lower() == 'y':
            install_dependencies()
            if not check_dependencies():
                return
        else:
            return
    
    # 检查API密钥
    if not check_api_keys():
        return
    
    # 主菜单循环
    while True:
        show_menu()
        choice = input("\n请选择操作 (1-5): ").strip()
        
        if choice == '1':
            print("\n🎯 启动完整版测试系统...")
            try:
                from homework_chatbot_comparison import main as run_full_test
                run_full_test()
            except ImportError:
                print("❌ 无法导入完整版测试系统")
                print("请确保 homework_chatbot_comparison.py 文件存在")
        
        elif choice == '2':
            print("\n⚡ 启动简化版测试脚本...")
            try:
                from simple_test import main as run_simple_test
                run_simple_test()
            except ImportError:
                print("❌ 无法导入简化版测试脚本")
                print("请确保 simple_test.py 文件存在")
        
        elif choice == '3':
            show_help()
        
        elif choice == '4':
            install_dependencies()
        
        elif choice == '5':
            print("👋 再见！")
            break
        
        else:
            print("❌ 无效选择，请输入 1-5")


if __name__ == "__main__":
    main()
