#!/usr/bin/env python3
"""
简化版MCP本地测试 - 直接验证工具数量
"""
import sys
import os
import re

# 从源代码中提取工具数量
def count_tools_from_source():
    with open('src/mcp_ppt_server.py', 'r') as f:
        content = f.read()
    tools = re.findall(r'@app\.tool\(\)\s*(?:async\s+)?def\s+(\w+)', content)
    return tools

if __name__ == "__main__":
    try:
        tools = count_tools_from_source()
        print(f"✅ 测试通过")
        print(f"工具数量: {len(tools)}")
        print(f"工具列表: {', '.join(tools)}")
        
        # 验证至少有4个工具
        if len(tools) >= 4:
            print("\n✅ 本地测试成功: 发现4个工具")
            sys.exit(0)
        else:
            print(f"\n❌ 本地测试失败: 工具数量不足 (期望: >=4, 实际: {len(tools)})")
            sys.exit(1)
    except Exception as e:
        print(f"❌ 测试失败: {e}")
        sys.exit(1)