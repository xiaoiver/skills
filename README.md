# Xiaoiver 的 Skills

这里收录我在实际项目中反复使用的创作工作流。每个目录都是一个可以单独安装的 skill。

| Skill | 适用场景 |
| --- | --- |
| [原片影视解说剪辑](film-commentary-editing/SKILL.md) | 把一部长片剪成中文横版解说，支持逐章审片、接续合片，以及小红书封面与文案。 |

实剪案例：[《绿洲》怎样从一通电话剪出四章](film-commentary-editing/examples/oasis.md)。

## 在 Codex 中使用

在希望保存仓库的位置运行以下命令。符号链接让本地安装随仓库更新。

```sh
git clone https://github.com/xiaoiver/skills.git
cd skills
skill_dir="${CODEX_HOME:-$HOME/.codex}/skills"
mkdir -p "$skill_dir"
ln -s "$PWD/film-commentary-editing" "$skill_dir/film-commentary-editing"
```

打开新的 Codex 对话，试试「用 `$film-commentary-editing` 把我提供的电影剪成横版解说。先做开篇，保留人物第一次打电话时的停顿。」

开始剪片前，可按本次任务核对媒体工具、字幕和配音条件。[依赖与环境](film-commentary-editing/SKILL.md#依赖与环境)
