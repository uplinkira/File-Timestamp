#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
使用示例脚本
演示如何使用批量时间戳工具
"""

import os
import subprocess
import sys
from pathlib import Path

def create_test_files():
    """在example文件夹中创建测试文件"""
    example_dir = Path("example")
    
    # 确保example文件夹存在
    example_dir.mkdir(exist_ok=True)
    
    test_files = [
        "photo1.jpg",
        "photo2.jpg", 
        "document.txt",
        "video.mp4",
        "image.png"
    ]
    
    print("📁 在example文件夹中创建测试文件...")
    for filename in test_files:
        file_path = example_dir / filename
        with open(file_path, 'w') as f:
            f.write(f"这是测试文件: {filename}")
    print(f"✅ 在 {example_dir} 中创建了 {len(test_files)} 个测试文件")

def run_timestamp_tool(file_extension, preview=True):
    """运行时间戳工具，对example文件夹操作"""
    cmd = ["python", "file_timestamp_tool.py", "example", file_extension]
    if preview:
        cmd.append("--preview")
    
    print(f"\n🔄 运行命令: {' '.join(cmd)}")
    try:
        result = subprocess.run(cmd, capture_output=True, text=True, encoding='utf-8')
        print("📋 输出结果:")
        print(result.stdout)
        if result.stderr:
            print("⚠️  错误信息:")
            print(result.stderr)
    except Exception as e:
        print(f"❌ 运行出错: {e}")

def show_example_files():
    """显示example文件夹中的文件"""
    example_dir = Path("example")
    if not example_dir.exists():
        print("❌ example文件夹不存在")
        return
    
    print(f"\n📋 {example_dir} 文件夹中的文件列表:")
    files_found = False
    for file in sorted(example_dir.iterdir()):
        if file.is_file() and file.suffix in ['.jpg', '.txt', '.mp4', '.png']:
            print(f"  - {file.name}")
            files_found = True
    
    if not files_found:
        print("  (没有找到相关文件)")

def main():
    """主函数"""
    print("🎯 批量时间戳工具 - 使用示例")
    print("=" * 50)
    
    # 检查工具是否存在
    if not Path("file_timestamp_tool.py").exists():
        print("❌ 错误: file_timestamp_tool.py 不存在")
        print("请确保在正确的目录中运行此示例")
        return
    
    # 创建测试文件
    create_test_files()
    
    # 显示example文件夹中的文件
    show_example_files()
    
    # 演示不同文件类型的处理
    extensions = ['.jpg', '.txt', '.mp4']
    
    for ext in extensions:
        print(f"\n{'='*30}")
        print(f"🔍 处理example文件夹中的 {ext} 文件")
        print(f"{'='*30}")
        
        # 预览模式
        run_timestamp_tool(ext, preview=True)
        
        # 询问是否执行实际重命名
        choice = input(f"\n是否对example文件夹中的 {ext} 文件执行实际重命名？(y/n): ").strip().lower()
        if choice in ['y', 'yes', '是']:
            run_timestamp_tool(ext, preview=False)
        else:
            print("⏭️  跳过实际重命名")
    
    # 显示最终结果
    print(f"\n{'='*50}")
    print("📋 最终文件列表:")
    show_example_files()
    
    print(f"\n{'='*50}")
    print("🎉 示例演示完成！")
    print("💡 提示: 你可以手动运行 'python file_timestamp_tool.py example .jpg' 来体验完整功能")
    print("📁 所有测试文件都保存在 'example' 文件夹中")

if __name__ == "__main__":
    main() 