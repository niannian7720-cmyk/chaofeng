# 裁缝 Chaofeng v1.0 使用说明

[下载 ZIP](https://github.com/niannian7720-cmyk/chaofeng/archive/refs/heads/main.zip) · [查看核心规则](chaofeng/SKILL.md) · [上游来源与许可](chaofeng/upstream/sources.md)

## 用它做什么

裁缝帮助 AI 在开发前先找成熟方案，试用后把合适的部分组合起来。遇到新的接口或测试问题，先找现有连接器和测试工具。它依靠宿主模型判断和执行，没有独立后台服务，不会自动更新或记住每次项目经验。

## 安装和恢复

下载并解压 ZIP，或运行以下命令。外层是仓库，内层含有 SKILL.md 的 chaofeng 文件夹才是要安装的 Skill。无需编译。

~~~sh
git clone https://github.com/niannian7720-cmyk/chaofeng.git
~~~

1. 在目标机找到 Codex 用户技能目录。默认在用户主目录的 .codex/skills 下，如果指定了 CODEX_HOME，则使用该目录下的 skills。目录不存在时可创建。
2. 若已有同名版本，先将旧版完整备份到技能目录外。复制本仓库中的 chaofeng 目录，确认最终路径为 skills/chaofeng/SKILL.md，避免多套一层。不要单独复制入口文件。
3. 重新打开 Codex 并新建对话，输入 $chaofeng 后附任务。若找不到，先检查文件夹层级和宿主使用的技能目录。其他宿主请按其 Skill 加载方式安装，兼容性未实测。
4. 需要恢复时，把当前版本移出技能目录，重新复制本仓库或原备份，再重开宿主。

## 可直接使用的例子

- 只要方案时，输入「$chaofeng 帮我比较三种能生成 WPS 动画的开源工具，只调研，不下载、不修改文件。」
- 开始实施时，输入「$chaofeng 用两个候选的副本测试同一任务，组合出一个入口。保留原版，列出实测结果和回退方式。」
- 检查旧项目时，输入「$chaofeng 检查这个项目，列出真正参与执行的组件、只借鉴了思路的项目和可替换的部分。」

验收时关注最终软件中可看到的结果、各组件的实际贡献、失败与回退方式。下载成功不代表任务通过。

## 环境和依赖

- 宿主提供模型、文件和命令工具。在线检索需要联网。公开搜索只填通用关键词，勿提交私有代码和账户资料。
- [Python 3](https://www.python.org/downloads/) 用于搜索和静态测试，本机验证版本为 3.14.2。下面两个 Python 命令仅需标准库。搜索访问 skills.sh，无需 npx。网络故障时可由宿主改查 GitHub。
- [Git for Windows](https://git-scm.com/downloads/win) 提供 Git Bash，用于融合辅助脚本。在 Bash 找不到命令时，从 Git Bash 内执行。完整 YAML 解析需要脚本可见的 Python 和 [PyYAML](https://pypi.org/project/PyYAML/)，可在对应环境执行 python -m pip install PyYAML。显示 heuristic 时仅做简易检查。
- 选用字幕下载时才需要 [yt-dlp](https://github.com/yt-dlp/yt-dlp#installation)。Codex 格式检查使用宿主自带的 skill-creator。仓库未打包运行环境或八个完整上游仓库。
- [上游版本与用途](chaofeng/upstream/sources.md) 和同目录八份许可随包保留。若要复核原版，按清单链接访问固定提交即可，日常使用无需另装八个项目。

## 快速自检

进入安装后的 chaofeng 目录运行。首项预期通过 12 例，第二项需联网，搜索结果随时间变化。第三项在 Git Bash 中运行，预期显示 self-test passed。

~~~text
python -X utf8 scripts/trigger_eval.py .
python -X utf8 scripts/find.py "pptx animation"
bash modules/fuse/scripts/validate.sh --self-test
~~~

## 文件导航

[核心入口](chaofeng/SKILL.md) 决定何时读取模块。agents 保存显示信息，modules 包含查找、融合和工程研究资料与辅助脚本，scripts 提供搜索和触发检查，evals 保存测试题，upstream 保存来源与许可。
