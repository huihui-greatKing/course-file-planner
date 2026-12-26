# 课程资料分类预览

用于交作业前检查文件夹里混放的课件、文档和代码。当前版本可以运行，只打印建议分类，不创建目录，也不移动或删除文件。

## 在 Windows 上试用

下载本仓库 ZIP 并解压，在包含 planner.py 的文件夹打开 PowerShell。需要 Python 3.8 或以上版本，无需安装其他包。

    python planner.py .

本仓库内的 planner.py 会显示为“代码 / planner.py”。检查自己的资料时，把点换成带引号的文件夹路径。

    python planner.py "D:\课程资料"

## 分类规则与限制

只检查第一层普通文件，跳过子目录和符号链接。扩展名不区分大小写。PDF、PPT、PPTX 归入课件，Word、Markdown 和 TXT 归入文档，Python、C、C++、Java 和 SQL 归入代码，其他文件单列。程序不读取正文，因此 PDF 实验报告也会被归为课件。

## 文件与参与方式

planner.py 包含分类表和命令行入口。许可证比较见 compliance-analysis.md。当前版本未引入第三方素材，仅使用 Python 标准库。

分类有误时请在 Issues 提供虚构文件名、实际分类和期望分类，避免上传私人资料。也欢迎修改 GROUPS 后提交 PR，附上修改前后的输出。

## 许可

选用 MIT，方便同学在自己的课程脚本中复用分类逻辑。复制或分发软件及其实质性部分时请保留 LICENSE 中的版权和许可声明。
