"""Preview course files without modifying them."""
import argparse
from pathlib import Path

GROUPS = {
    "课件": {".ppt", ".pptx", ".pdf"},
    "文档": {".doc", ".docx", ".md", ".txt"},
    "代码": {".py", ".c", ".cpp", ".java", ".sql"},
}


def plan(folder):
    for item in sorted(folder.iterdir(), key=lambda p: p.name.casefold()):
        if item.is_symlink() or not item.is_file():
            continue
        group = next((k for k, exts in GROUPS.items()
                      if item.suffix.lower() in exts), "其他")
        yield group, item.name


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("folder", type=Path)
    args = parser.parse_args()
    if not args.folder.is_dir():
        parser.error("请提供已有文件夹的路径")
    try:
        rows = list(plan(args.folder))
    except OSError as exc:
        parser.error(str(exc))
    for group, name in rows:
        print(f"{group} / {name}")
    if not rows:
        print("没有可分类的文件")
