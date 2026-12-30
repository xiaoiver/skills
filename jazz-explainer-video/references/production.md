# 换机器制作、续剪与验收

## 拿到什么就能开工

- **已有完整工程**　直接读该集的入口和制作说明。保留现有技术栈与编辑路径。原版第一集的 `ep01-complete` 自带本地资源、字幕和章节，不接受本模板的 build 命令。
- **只有技能**　先核对用户要的交付物。写稿和查资料无需安装渲染器。新建动效可用下面的独立样张。它是起点，不能代替实录、档案、声音设计或针对本集的镜头。
- **只续上音色**　完整安装本技能即可取得[「夜班听友」参考干声](../assets/voice/夜班听友.mp3)。文件位于技能目录下的 `assets/voice/夜班听友.mp3`，无需复制第一集工程。具体用法见[旁白设置](direction.md#夜班听友)。不要提交账号凭据、带签名的下载地址或其他未授权的样音。

## 从空目录试跑

下面的命令在 macOS 或 Linux 的 shell 中执行。把 SKILL 指向当前安装的技能目录。Windows 可在相同用途的终端中逐条运行，改用本机 Python 启动命令和实际路径。准备 Python 3.10+、Node.js 22+、npm、FFmpeg、ffprobe 和可用的 Chrome 或 Chromium。初次获取 npm 包与渲染器通常需要联网。样张固定使用 HyperFrames 0.10.82、GSAP 3.14.2 和 Noto Sans SC Variable 6.0.1，沿用已有工程时以该工程依赖为准。

```sh
SKILL="${CODEX_HOME:-$HOME/.codex}/skills/jazz-explainer-video"
python3 "$SKILL/scripts/episode.py" new "jazz-draft"
cd "jazz-draft"
npm ci --ignore-scripts --no-audit --no-fund
python3 "$SKILL/scripts/episode.py" build .
npm run check
npm run snapshot -- --at 1.7,2.6,4.9,6.35
npm run render -- -o draft.mp4
ffprobe -v error -show_entries stream=codec_name,nb_frames,duration,width,height -of csv draft.mp4
```

只要工程、字幕和章节就停在 build。离线使用 check、preview 或 render 需要预先在新机器缓存对应版本的 npx 包和浏览器。

预期得到 1080 × 1920、30 fps、240 帧、8 秒的无声排版样张和两条 SRT 字幕。检查中关于没有音轨的提示只适用于这份样张。正式片逐段核实有声或静默是否符合设计。用 `npm run preview` 可打开本地预览。首次获取渲染器如果受环境限制，先完成脚本、素材表和可编辑工程，明确哪些尚未渲染。

## 用帧号统一时间

`new` 只创建全新目录。编辑 `episode.json`、`assets/art.js` 和 `layout.html.in`。每次更改后在该工程目录运行 `python3 "$SKILL/scripts/episode.py" build .`。它会重新生成 `index.html`、`assets/plan.js`、`captions.srt`、`chapters.ffmeta` 并从已安装的包准备本地字体和 GSAP。不要直接改这些生成文件。

| 字段 | 时间基准及写法 |
| --- | --- |
| `scenes` | 依次填写 `frames` 正整数、`head`、`accent`、`tag` 和 `art`。各镜自动接续，总帧数为各镜之和。|
| `art` | `record` 为示意唱片。真实唱标或照片可用 `photo` 加 `"src":"assets/band.jpg"`。`beats` 的 `beats` 数组是镜内从零开始、递增、去重的落点帧，默认第一点算作第一拍。|
| `captions` | 全片帧号，含 `start`、不含 `end`，`text` 写一行。可选 `focus` 在句内只出现一次，`at` 为它开始变色的全片帧号。纯试听时可留空。|
| `audio` | 全片帧号。每项如 `{"src":"assets/mix.wav","start":0,"frames":240}`。WAV 从文件头播放，先在外部对好原片入点、长度和音量。不要把总混音和它的分轨叠在一起。|

`beats` 可选第二排重音。例如在 120 帧的示意镜头写入 `"beats":[10,25,40,55,70,85,100,115],"first":1,"accents":[26,54,86,114]`。上排显示参照拍，首点编号由 `first` 控制。下排把每个重音归到最近的参照拍，仍在实际重音帧点亮。正式使用时换成本版录音的实测时间，拍内细分另画。

要加自定义镜头，在 `assets/art.js` 的 `art` 表注册函数，参数是镜头配置和镜内帧号。所有运动由帧号重算，背景纹理固定随机种子。静帧须先解码。实拍视频可写在 `layout.html.in` 的根容器内，采用独立的 clip、唯一 id、明确层级、起点与时长，时间单位为秒，环境资料镜头默认静音。避免播放层遮住字幕。按需求改布局，不要把每段都套成两行标题。

全片修改时重新核对受影响的后续音轨、字幕和章节。提前结束的淡出别占到下一段。需要 MP4 章节时，在成片定时之后无损封装。

```sh
ffmpeg -n -i draft.mp4 -f ffmetadata -i chapters.ffmeta -map 0:v:0 -map '0:a:0?' -map_metadata 1 -map_chapters 1 -c copy -movflags +faststart episode.mp4
ffprobe -v error -show_chapters -show_streams episode.mp4
```

## 声音和镜头一起验收

**声音用原录音的采样坐标，画面用帧。** 先统一到 48 kHz，30 fps 下每帧 1600 个采样帧。跨镜头继续播放的同一条录音只放一次，画面切换不触发重播。若从旧段延续，新段录音入点等于上段源入点加已播放时长，变速时按实际消耗的采样计算。旁白进入前平滑压低，留出句尾和乐句。切换演奏者时明确收掉前一位的录音。

- 两次裸听直接取同一份 PCM 切片。提示动画从切片起点换算，纸片、金币、印章和旁白避开试听区。需要有意静默时关闭所有分轨，包括底噪。段落接好后，尽量从无损总轨一次编码音频，避免分段 AAC 的编码延迟叠加。
- 翻页声对准纸边移动，落章对准接触帧，金币对准价格落定。用耳朵判断轻重。画面闪字无需每字配声。
- 检查每个交界前后各两秒。以下为第一集实测参数，单位均为秒。只选目标片实际存在的检查项，切勿将示例秒数用于新片或无声样张。

```sh
python3 "$SKILL/scripts/listen_check.py" episode.mp4 \
  --pair 350 375 12 --silence 314 3 --join 30 --join 180 --extract qa-joins
```

`--pair` 依次给两处开始时间和相同长度，检查第一音轨左右声道零延时相关性及电平。`--silence` 给起点、长度。`--join` 给切点，前后须各有两秒。`--extract` 另存四秒 WAV，拒绝覆盖。各项可重复。阈值见 `--help`。非零退出要查原因，刻意停顿或换场也可能触发。电平通过不能证明没有换曲，必须回听。

## 移交

抽查成片开头、每次切换、字幕最长句、试听标点与尾帧。检查素材可在新路径下加载、没有本机绝对路径、SRT 最后一条不越界，封面和正文中的时码与正片一致。给另一台机器带上定稿工程、依赖清单、必要原件及授权记录、干声与时间表。字体与源素材依其许可转移。重新安装依赖，避免直接复制跨平台的 node_modules。一个项目只保留一份定稿，用户明确要整理时先验证现有工程脱离旧版也能工作，再可恢复地移走重复件。
