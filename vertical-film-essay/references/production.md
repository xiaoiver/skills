# 制作手册

## 环境与拉片

本技能不安装引擎、模型、字体。基础剪辑用 FFmpeg、ffprobe 或现有剪辑软件。选用 Hypit、OpenMontage、YouMind 时先检查本机版本和实际可用的功能。尊重用户指定的引擎与模型；缺少时说明具体缺口，继续不依赖它的步骤。不要把工作用路径、带签名的链接、账号信息、电影素材或私有音色提交到技能仓库。

以下示例在空的工作目录执行。将输入换成实际媒体。先确认分享页标题、作者、时长，跳到登录页或下载到 HTML 不算得到视频。

```sh
ffprobe -v error -show_streams -show_format -of json movie.mkv
hypit media probe reference.mp4
hypit media tile reference.mp4 --every 3 --columns 10 --cell 180 --to overview.jpg
hypit media boundaries reference.mp4 --rate 10 --threshold 0.2 --json > candidates.json
hypit media tile reference.mp4 --start 18.6 --end 21.6 --every 0.1 --columns 6 --cell 160 --to detail.jpg
```

切点检测只生成候选。无 Hypit 时可用 FFmpeg 的 fps、showinfo、tile 与人工回看。长片按段导出拼图，保留时间映射。例如从片中第 10 分钟开始检查 5 分钟，首格取段首附近，此后每 10 秒一次：

```sh
ffmpeg -ss 600 -t 300 -i movie.mkv -vf "fps=1/10:start_time=0,scale=300:-2,tile=5x6" -frames:v 1 grid.jpg
```

在原片复核精确入出点，记录格式如下。不要把抽样间隔当作镜头长度。

```text
成片入出点 | 源文件与源入出点 | 动作及其意义 | 画幅与取景中心 | 原声/旁白/空白 | 字幕与核验状态
```

## 时间线和排版

- 原片先测有效画幅。若字幕在黑边，先核对并转为可编辑字幕，再裁黑边。有效画面 1920×792 填满 3:4 时只保留 594 像素宽。两人相距太远就留宽，不要强裁。每次源镜头切换重新确定取景中心。用相邻帧验证画框切换与原片切点一致。
- 示例画布 720×960、30 fps，底部宋体 32–36 px，距底 65–85 px。左上角一行暖白页眉：刀隶体片名 26 px，细竖线，霞鹜文楷副题 29 px。明亮背景加局部柔和渐暗。书名题签可用米色刀隶体 62 px。按输出宽度同比缩放，在手机尺寸读一遍。
- 片尾让人名用霞鹜文楷，角色和作品用宋体，英文用 Baskerville。单独检查少见字（例如「濬」），缺字换有该字形的字重或字体。去掉页码、分栏横线、固定信息卡。导演署名借环境留白，演员名字避开眼睛和嘴。
- 胶片走格、暖色漏光只用于确有章节变化的接缝。30 fps 可试走格 9 帧，画面稳定后再出标题。漏光可试切前 9 帧起、切后 12 帧退，保留人物轮廓。做一次去掉效果的对照。
- 若使用 OpenMontage，先查看当前安装的 VideoTrimmer 接口。在独立工作目录将片段统一到相同分辨率、帧率、编码、像素格式、时基与音轨结构。精确入点先解码重编码；仅在关键帧和流参数匹配时直接复制。使用 concat 操作拼接，原声和旁白按同一目标时间轴混音。直接使用 FFmpeg 时也遵守这些约束。

## 叙述声音

若用户指定 Neon 写稿，先核实可调用入口。配音可用实录或可用的语音服务。系列声音设计「砚秋」是描述名，不是模型 ID：

> 普通话女中音，近讲，偏低，胸声温润，带一点干沙感。像散场后跟身边的朋友分享一个发现。轻声提问，带一点会心的笑，结尾平静落下。干声，无音乐、音效和混响。

准备可独立重录的短句。优先复用经用户认可且符合服务时长要求的声音参考。单靠文字重新生成可能变声。旁白按实际呼吸切句，听清句首和尾音，给原声问答留整段。修改片尾时单独量对白和音乐，再试听接缝。转写只能帮助定位，不能替代听辨人名和语气。混音频谱不能证明使用了哪个音效包。

## 双比例封面

用 Python 3.9+ 与 Pillow 10+。输入为两张已去黑边的原片静帧，第一张是人物反应，第二张是关系场景。按每种画幅分别选择焦点，坐标为原图宽度的比例。脚本使用本机字体，按内容缩小标题；长标题、缺字和裁到人的情况要重新排版。路径只是示例。

```sh
python3 scripts/covers.py face.jpg boat.jpg --title '兹山鱼谱' --subtitle '早就有人在听' --title-font DaoLi.ttf --subtitle-font LXGWWenKai-Regular.ttf --out publish --portrait-focus 0.55 0.56 --landscape-focus 0.58 0.56
```

## 交付前

```sh
ffprobe -v error -show_entries stream=codec_name,width,height,duration,nb_frames -of json final.mp4
ffmpeg -v error -xerror -i final.mp4 -f null -
ffmpeg -hide_banner -i final.mp4 -vn -af volumedetect -f null -
```

对照实际画面检查音画结束时间、完整解码、峰值、字幕重叠、字形、裁切和上下留白。试听开头、每次原声交接、片尾和最后一秒。保留可核验的镜头表、音频版本和字幕直到验收。打开两张封面并缩到手机信息流大小，核对标题和正文的片名与人物。
