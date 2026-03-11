#!/usr/bin/env python3
"""
简单的单元测试 - 测试文件计数功能
"""
import os
import tempfile
import shutil
import json

# 把当前目录加入路径，这样可以直接 import CodeBridge
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from CodeBridge import load_config, build_dir_tree, smart_read


def test_load_config():
    """测试配置加载"""
    config = load_config()
    assert "allowed_exts" in config
    assert ".py" in config["allowed_exts"]
    print("✓ test_load_config passed")


def test_smart_read():
    """测试文件读取"""
    with tempfile.NamedTemporaryFile(mode="w", encoding="utf-8", suffix=".txt", delete=False) as f:
        f.write("测试内容")
        temp_path = f.name

    try:
        content = smart_read(temp_path)
        assert content == "测试内容"
        print("✓ test_smart_read passed")
    finally:
        os.unlink(temp_path)


def test_build_dir_tree():
    """测试目录树构建"""
    # 创建临时测试目录
    with tempfile.TemporaryDirectory() as tmpdir:
        # 创建一些测试文件
        os.makedirs(os.path.join(tmpdir, "src"))
        with open(os.path.join(tmpdir, "test.py"), "w") as f:
            f.write("print('hello')")
        with open(os.path.join(tmpdir, "src", "utils.py"), "w") as f:
            f.write("def foo(): pass")

        # 模拟配置
        allowed_exts = {".py"}

        # 创建一个简单的 pathspec（不忽略任何东西）
        from pathspec import PathSpec
        spec = PathSpec.from_lines("gitwildmatch", [])

        tree = build_dir_tree(tmpdir, spec, allowed_exts)

        # 检查结果
        root_name = os.path.basename(tmpdir)
        assert root_name in tree
        assert "_files" in tree[root_name]
        assert "test.py" in tree[root_name]["_files"]
        assert "src" in tree[root_name]
        assert "utils.py" in tree[root_name]["src"]["_files"]

        print("✓ test_build_dir_tree passed")


if __name__ == "__main__":
    print("Running CodeBridge tests...\n")
    test_load_config()
    test_smart_read()
    test_build_dir_tree()
    print("\n🎉 All tests passed!")
