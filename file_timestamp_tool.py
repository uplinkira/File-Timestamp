#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
批量时间戳工具
功能：给指定文件夹中特定后缀的文件添加时间戳
作者：AI Assistant
"""

import os
import sys
import time
import shutil
from datetime import datetime
from pathlib import Path


def get_current_timestamp():
    """获取当前时间戳"""
    return datetime.now().strftime("%Y%m%d_%H%M%S")


def add_timestamp_to_filename(file_path, timestamp):
    """给文件名添加时间戳"""
    file_path = Path(file_path)
    name = file_path.stem
    suffix = file_path.suffix
    new_name = f"{name}_{timestamp}{suffix}"
    return file_path.parent / new_name


def bulk_add_timestamp(folder_path, file_extension, dry_run=False):
    """
    批量给文件添加时间戳
    
    Args:
        folder_path (str): 文件夹路径
        file_extension (str): 文件后缀（如 '.txt', '.jpg'）
        dry_run (bool): 是否为预览模式，不实际重命名文件
    
    Returns:
        tuple: (处理的文件数量, 成功重命名的文件数量)
    """
    folder_path = Path(folder_path)
    
    if not folder_path.exists():
        print(f"❌ 错误：文件夹 '{folder_path}' 不存在")
        return 0, 0
    
    if not folder_path.is_dir():
        print(f"❌ 错误：'{folder_path}' 不是一个文件夹")
        return 0, 0
    
    # 确保文件后缀以点开头
    if not file_extension.startswith('.'):
        file_extension = '.' + file_extension
    
    # 查找所有匹配的文件
    matching_files = list(folder_path.glob(f"*{file_extension}"))
    
    if not matching_files:
        print(f"⚠️  在文件夹 '{folder_path}' 中没有找到后缀为 '{file_extension}' 的文件")
        return 0, 0
    
    print(f"📁 文件夹: {folder_path}")
    print(f"🔍 找到 {len(matching_files)} 个 {file_extension} 文件")
    print(f"⏰ 时间戳: {get_current_timestamp()}")
    print("-" * 50)
    
    processed_count = 0
    success_count = 0
    
    for file_path in matching_files:
        try:
            # 检查文件名是否已经包含时间戳（避免重复添加）
            if '_' in file_path.stem and len(file_path.stem.split('_')[-1]) == 15:
                print(f"⏭️  跳过 {file_path.name} (已包含时间戳)")
                continue
            
            new_file_path = add_timestamp_to_filename(file_path, get_current_timestamp())
            
            if dry_run:
                print(f"📝 [预览] {file_path.name} → {new_file_path.name}")
            else:
                # 检查新文件名是否已存在
                if new_file_path.exists():
                    print(f"⚠️  跳过 {file_path.name} (目标文件已存在: {new_file_path.name})")
                    continue
                
                # 重命名文件
                file_path.rename(new_file_path)
                print(f"✅ {file_path.name} → {new_file_path.name}")
                success_count += 1
            
            processed_count += 1
            
        except Exception as e:
            print(f"❌ 处理 {file_path.name} 时出错: {str(e)}")
    
    return processed_count, success_count


def process_input_to_output(file_extension, dry_run=False):
    """
    处理input文件夹并输出到output文件夹
    
    Args:
        file_extension (str): 文件后缀
        dry_run (bool): 是否为预览模式
    """
    input_dir = Path("input")
    output_dir = Path("output")
    
    # 检查input文件夹是否存在
    if not input_dir.exists():
        print(f"❌ 错误：input文件夹不存在")
        print("请创建input文件夹并放入需要处理的文件")
        return
    
    if not input_dir.is_dir():
        print(f"❌ 错误：input不是一个文件夹")
        return
    
    # 创建output文件夹
    output_dir.mkdir(exist_ok=True)
    
    # 确保文件后缀以点开头
    if not file_extension.startswith('.'):
        file_extension = '.' + file_extension
    
    # 查找所有匹配的文件
    matching_files = list(input_dir.glob(f"*{file_extension}"))
    
    if not matching_files:
        print(f"⚠️  在input文件夹中没有找到后缀为 '{file_extension}' 的文件")
        return
    
    print(f"📁 输入文件夹: {input_dir}")
    print(f"📁 输出文件夹: {output_dir}")
    print(f"🔍 找到 {len(matching_files)} 个 {file_extension} 文件")
    print(f"⏰ 时间戳: {get_current_timestamp()}")
    print("-" * 50)
    
    processed_count = 0
    success_count = 0
    
    for file_path in matching_files:
        try:
            # 检查文件名是否已经包含时间戳（避免重复添加）
            if '_' in file_path.stem and len(file_path.stem.split('_')[-1]) == 15:
                print(f"⏭️  跳过 {file_path.name} (已包含时间戳)")
                continue
            
            # 生成带时间戳的新文件名
            timestamp = get_current_timestamp()
            name = file_path.stem
            suffix = file_path.suffix
            new_name = f"{name}_{timestamp}{suffix}"
            output_file_path = output_dir / new_name
            
            if dry_run:
                print(f"📝 [预览] {file_path.name} → {new_name}")
            else:
                # 检查输出文件是否已存在
                if output_file_path.exists():
                    print(f"⚠️  跳过 {file_path.name} (输出文件已存在: {new_name})")
                    continue
                
                # 复制文件到output文件夹并重命名
                shutil.copy2(file_path, output_file_path)
                print(f"✅ {file_path.name} → {new_name}")
                success_count += 1
            
            processed_count += 1
            
        except Exception as e:
            print(f"❌ 处理 {file_path.name} 时出错: {str(e)}")
    
    print("-" * 50)
    if dry_run:
        print(f"📊 预览完成: 处理了 {processed_count} 个文件")
    else:
        print(f"✅ 完成: 成功处理 {success_count}/{processed_count} 个文件")
        print(f"📁 结果保存在: {output_dir}")


def main():
    """主函数"""
    print("🕒 批量时间戳工具")
    print("=" * 50)
    
    # 获取文件后缀
    if len(sys.argv) > 1:
        file_extension = sys.argv[1]
    else:
        file_extension = input("请输入文件后缀 (如 .txt, .jpg, .mp4): ").strip()
        if not file_extension:
            print("❌ 错误：必须指定文件后缀")
            return
    
    # 预览模式
    if len(sys.argv) > 2 and sys.argv[2].lower() in ['--preview', '-p', 'preview']:
        dry_run = True
    else:
        preview_choice = input("是否先预览效果？(y/n, 默认n): ").strip().lower()
        dry_run = preview_choice in ['y', 'yes', '是']
    
    print()
    
    # 执行批量处理
    process_input_to_output(file_extension, dry_run)
    
    if dry_run:
        confirm = input("\n是否确认执行处理操作？(y/n): ").strip().lower()
        if confirm in ['y', 'yes', '是']:
            print("\n🔄 执行实际处理...")
            process_input_to_output(file_extension, False)
        else:
            print("❌ 操作已取消")


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n❌ 操作被用户中断")
    except Exception as e:
        print(f"\n❌ 程序出错: {str(e)}")
        print("\n使用方法:")
        print("python file_timestamp_tool.py [文件后缀] [--preview]")
        print("示例:")
        print("python file_timestamp_tool.py .jpg")
        print("python file_timestamp_tool.py .txt --preview")
        print("\n注意:")
        print("- 将需要处理的文件放在input文件夹中")
        print("- 处理后的文件会保存在output文件夹中")
