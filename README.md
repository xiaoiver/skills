# Xiaoiver 的 Skills

这里收录我在实际项目中反复使用的创作工作流。每个目录都是一个可以单独安装的 skill。

| Skill | 适用场景 |
| --- | --- |
| [原片影视解说剪辑](film-commentary-editing/SKILL.md) | 把一部长片剪成中文横版解说，支持逐章审片、接续合片，以及小红书封面与文案。 |
| [画作赏析视频](art-explainer-video/README.md) | 从原画局部和作品资料出发，制作单画赏析、多画比较、趣味艺术史或画中人物小剧场。 |
| [《文明的故事》视频制作](story-of-civilization-video/README.md) | 按既定分镜续剪历史纪录短片，统一系列片头、旁白、配乐、地图和封面。 |

实剪案例：[《绿洲》怎样从一通电话剪出四章](film-commentary-editing/examples/oasis.md)。

## 在 Codex 中使用

首次安装时克隆仓库。已有本仓库时，直接进入仓库根目录，选择要安装的 skill。如果本机已有同名安装，先检查其位置及本地改动。

```sh
git clone https://github.com/xiaoiver/skills.git
cd skills
skill_dir="${CODEX_HOME:-$HOME/.codex}/skills"
mkdir -p "$skill_dir"
skill_name=film-commentary-editing  # 可改为 art-explainer-video 或 story-of-civilization-video
ln -s "$PWD/$skill_name" "$skill_dir/"
```

打开新的 Codex 对话，试试「用 `$film-commentary-editing` 把我提供的电影剪成横版解说。先做开篇，保留人物第一次打电话时的停顿。」

画作赏析可从「用 `$art-explainer-video` 做一期《千里江山图》赏析，先给我看开篇」开始。[案例、作品截图与工具说明](art-explainer-video/README.md)

制作影视解说前，可按本次任务核对媒体工具、字幕和配音条件。[依赖与环境](film-commentary-editing/SKILL.md#依赖与环境)
