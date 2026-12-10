# Xiaoiver 的创作 Skills

这三个 skill 来自我做电影解说、画作赏析和历史纪录短片的经历。每个 skill 都可以单独安装，按你手上的素材选一个即可。

## 选一个工作流

| 你手上的素材 | 适合的 skill | 案例与示例 |
| --- | --- | --- |
| 一部电影原片，想剪成有原声和旁白的章节解说 | [影视解说剪辑](film-commentary-editing/SKILL.md) · `film-commentary-editing` | [《绿洲》：一通电话怎样串起四章，以及两版封面怎样取景](film-commentary-editing/examples/oasis.md) |
| 一幅或几幅画，想带观众看构图、笔法和局部细节 | [画作赏析](art-explainer-video/README.md) · `art-explainer-video` | [《溪山行旅图》：在山水间找行旅的人](art-explainer-video/cases/contemplative/xishan-case.md) · [《美国哥特式》人物小剧场](art-explainer-video/cases/theatre/american-gothic-case.md) |
| 一集历史选题、口播稿或已有分镜，想分幕制作或续剪 | [《文明的故事》系列制作](story-of-civilization-video/README.md) · `story-of-civilization-video` | [逐镜头分镜与素材执行表](story-of-civilization-video/references/neon-storyboard.md) · [7 秒金环片头](story-of-civilization-video/assets/intro/gold-ring-master.mp4) |

## 在 Codex 中使用

首次使用时，把仓库克隆到准备长期保留的位置。已有副本时，直接进入仓库根目录。

```sh
git clone https://github.com/xiaoiver/skills.git
cd skills
```

把 `skill_name` 设为上表中要安装的目录名，然后运行以下命令。符号链接会让 Codex 读取这份仓库里的版本。已有同名安装时，先检查它的位置和本地改动。

```sh
skill_name=film-commentary-editing
skill_dir="${CODEX_HOME:-$HOME/.codex}/skills"
mkdir -p "$skill_dir"
ln -s "$PWD/$skill_name" "$skill_dir/"
```

打开新的 Codex 对话，用 `$技能名` 加上具体任务。例如：

- **影视解说**：「用 `$film-commentary-editing` 把这部电影剪成横版解说。先给我看开篇，保留第一次打电话时的停顿。」
- **画作赏析**：「用 `$art-explainer-video` 做一期《千里江山图》赏析，先用一个局部镜头讲清青绿山水的层次。」
- **历史纪录**：「用 `$story-of-civilization-video` 继续做《苏美尔》下一幕，沿用第一幕的旁白音色，先排分镜和地图。」

实际渲染、配音或制作封面时，再按任务准备所需工具。[影视剪辑环境](film-commentary-editing/SKILL.md#依赖与环境) · [画作赏析工具](art-explainer-video/shared/tooling.md) · [历史纪录制作依赖](story-of-civilization-video/SKILL.md#制作依赖)
