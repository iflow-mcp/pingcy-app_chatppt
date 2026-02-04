#!/usr/bin/env python3
"""
本地测试MCP服务的简单脚本
"""
import asyncio
import sys
import os
from pathlib import Path

# 添加src目录到Python路径
project_root = Path(__file__).parent
src_dir = project_root / "src"
sys.path.insert(0, str(src_dir))

# 设置环境变量
os.environ.setdefault("OPENAI_API_KEY", "sk-test-key")
os.environ.setdefault("ARK_API_KEY", "test-key")
os.environ.setdefault("CACHE_DIRECTORY", str(project_root / "cache"))
os.environ.setdefault("CHROMA_PERSIST_DIRECTORY", str(project_root / "chroma_db"))

async def test_mcp_tools():
    """测试MCP工具"""
    try:
        # 导入MCP服务器
        from mcp_ppt_server import app, get_available_tools
        
        print("=" * 60)
        print("MCP工具列表测试")
        print("=" * 60)
        
        # 获取可用工具列表
        tools = get_available_tools()
        
        if tools:
            print(f"\n✅ 成功! 发现 {len(tools)} 个工具:\n")
            for i, tool in enumerate(tools, 1):
                print(f"{i}. 工具名称: {tool.name}")
                if tool.description:
                    print(f"   描述: {tool.description.strip().split(chr(10))[0]}")
                print()
        else:
            print("❌ 失败: 未发现任何工具")
            return False
            
        print("=" * 60)
        print(f"测试结果: ✅ 通过")
        print(f"工具总数: {len(tools)}")
        print("=" * 60)
        return True
        
    except Exception as e:
        print(f"❌ 测试失败: {e}")
        import traceback
        traceback.print_exc()
        return False

if __name__ == "__main__":
    result = asyncio.run(test_mcp_tools())
    sys.exit(0 if result else 1)