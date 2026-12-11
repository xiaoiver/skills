# 用 YouMind CLI 运行 HappyWan

配置好读取 `YOUMIND_API_KEY` 的 `youmind` CLI。以下命令用 `JOB` 表示工作目录、`SKILL` 表示本技能目录。先用 `youmind search` 找接口，用 `youmind info <接口名>` 检查当前字段。

## 准备两个视频参考

集结段保留每一帧动作。下面两条命令适用于随技能附带的文件。片尾在末帧补齐到 6 秒，使输入成为从零开始的整秒参考片。输出仅用作模型输入，成片采用模型生成的画面。

```sh
ffmpeg -n -i "$SKILL/assets/coUfxkdoyjXbT0gqyKrag_vD3nI1vq.mp4" \
  -map 0:v:0 -an -vf 'scale=1280:720,setsar=1' -c:v libx264 -crf 16 "$JOB/depth.mp4"

ffmpeg -n -i "$SKILL/assets/Avengers-Doomsday-title-assembly.mp4" \
  -map 0:v:0 -an -vf 'setpts=PTS-STARTPTS,fps=24,scale=1280:720,setsar=1,tpad=stop_mode=clone:stop_duration=0.5' \
  -frames:v 144 -c:v libx264 -profile:v main -pix_fmt yuv420p -movflags +faststart "$JOB/title-motion.mp4"
```

用 ffprobe 核实深度片为 533 帧、24 fps。品牌图以官方文件为基准。遇到特别窄的横标，可将原稿等比居中放在 1280×720 的纯色参考板上。这张图只给模型看标识轮廓；自定义的片尾文字仍由视频模型完成。

## 提交、等待与取回

1. 为每个模型输入计算 SHA-256，调用 `genSignedPutUrlIfNotExist`。需要上传时向返回的签名地址 PUT 文件。用 `replace` 写入对应的文件名、MIME、哈希、CDN 地址和本次工作的 boardId，记录文件 ID。原版 BGM 留在本机。
2. 用 `createChat` 分别创建集结段、片尾段两个对话。请求包含 boardId、message 和 `atReferences`（每个输入传入 type=file、id、name）。在 message 中指明对应 CDN 地址、职责和唯一要生成的段落。明确要求调用 YouMind 的视频工具 `generateVideo`，把参考视频和图片作为真正的引用传入。
3. 此套内置素材的集结段使用 HappyWan Prime、reference 模式，深度视频控制运动、角色合照控制造型。6 秒片尾可用 HappyWan、reference 模式，绑定静音片尾视频和品牌图。视频编辑模式按源片自动确定时长和画幅。生成前确认平台给出的积分估算和用户授权范围。
4. 如有待确认的问题，在原对话用 `sendMessage` 继续。接口返回时对话可能仍在生成；使用 chatId 查询 `listMessages` 并等待视频工具的终态。遇到连接超时先查询已有请求，以免重复生成。记录实际传入的模型名、参考视频和返回的媒体 ID。
5. 用 `download` 和生成媒体 ID 取回成片。优先使用 downloadUrl，该字段为空时检查 file.playUrl。下载后用 ffprobe 和抽帧核实。若模型音轨夹带配乐，保留分离后的对白，用独立拟音重建需要的动作声，再混用户的 BGM。
