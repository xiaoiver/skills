# Yuqi 的创作 Skills

这些 skill 面向不同的视频创作任务。每个 skill 都可以单独安装，按你手上的素材选一个即可。

## 选一个工作流

| 你手上的素材 | 适合的 skill | 案例与示例 |
| --- | --- | --- |
| 一部电影原片，想剪成有原声和旁白的章节解说 | [影视解说剪辑](film-commentary-editing/SKILL.md) · `film-commentary-editing` | [《绿洲》：一通电话怎样串起四章，以及两版封面怎样取景](film-commentary-editing/examples/oasis.md) |
| 一部电影，想从一个动作切入，做小红书 3:4 竖屏影评 | [竖屏电影短评](vertical-film-essay/SKILL.md) · `vertical-film-essay` | [《兹山鱼谱》：早就有人在听](vertical-film-essay/examples/book-of-fish.md) · [双比例封面](vertical-film-essay/scripts/covers.py) |
| 一幅或几幅画，想带观众看构图、笔法和局部细节 | [画作赏析](art-explainer-video/README.md) · `art-explainer-video` | [《溪山行旅图》：在山水间找行旅的人](art-explainer-video/cases/contemplative/xishan-case.md) · [《美国哥特式》人物小剧场](art-explainer-video/cases/theatre/american-gothic-case.md) |
| 一集历史选题、口播稿或已有分镜，想分幕制作或续剪 | [《文明的故事》系列制作](story-of-civilization-video/README.md) · `story-of-civilization-video` | [逐镜头分镜与素材执行表](story-of-civilization-video/references/neon-storyboard.md) · [7 秒金环片头](story-of-civilization-video/assets/intro/gold-ring-master.mp4) |
| 一段爵士录音、一张唱片或一份音乐史分镜，想让观众亲耳听出区别 | [《爵士一百年》竖屏音乐解说](jazz-explainer-video/SKILL.md) · `jazz-explainer-video` | [第一张爵士唱片与三秒静默](jazz-explainer-video/examples/first-record.md) · [新机试跑和音频验收](jazz-explainer-video/references/production.md) |
| 一款刚发布的科技产品，手上有官方演示、发布资料或开发者项目 | [科技产品竖屏解说](tech-explainer-video/SKILL.md) · `tech-explainer-video` | [Skydive 的响指开场和「能按」结尾](tech-explainer-video/examples/skydive.md) · [时间线与验收](tech-explainer-video/references/timing.md) |
| 一条参考广告和自己的产品，想改编成可编辑的视频广告 | [广告视频复刻](clone-ad-video/SKILL.md) · `clone-ad-video` | [依赖与环境准备](clone-ad-video/references/setup.md) |
| 自选角色、开场台词和片尾文案，想做英雄集结片头 | [英雄集结与绿色片名](avengers-title-intro/SKILL.md) · `avengers-title-intro` | [动作时间表](avengers-title-intro/references/cues.md) · [YouMind / HappyWan](avengers-title-intro/references/youmind.md) |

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
- **竖屏电影短评**：「用 `$vertical-film-essay` 把这部电影剪成小红书影评，保留关键问答，片尾讲讲演员的表演，附 3:4 和 4:3 封面。」
- **画作赏析**：「用 `$art-explainer-video` 做一期《千里江山图》赏析，先用一个局部镜头讲清青绿山水的层次。」
- **历史纪录**：「用 `$story-of-civilization-video` 继续做《苏美尔》下一幕，沿用第一幕的旁白音色，先排分镜和地图。」
- **爵士乐解说**　用 `$jazz-explainer-video` 继续《爵士一百年》，从跟着音乐点头切入，先让观众听一遍，第二遍再标出重音。
- **科技解说**　用 `$tech-explainer-video` 把这次发布做成一条竖屏解说。先让人看懂操作，保留原声，配一张 3∶4 和一张 4∶3 封面。
- **广告复刻**：「用 `$clone-ad-video` 参考这条广告，为我的产品制作竖版视频，保留开场节奏并改写产品介绍。」

实际渲染、配音或制作封面时，再按任务准备所需工具。[影视剪辑环境](film-commentary-editing/SKILL.md#依赖与环境) · [画作赏析工具](art-explainer-video/shared/tooling.md) · [历史纪录制作依赖](story-of-civilization-video/SKILL.md#制作依赖) · [科技解说制作与返修](tech-explainer-video/references/production.md)
