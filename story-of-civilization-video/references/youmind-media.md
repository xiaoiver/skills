# 用 YouMind CLI 生成与续取素材

当项目选用 YouMind 生成 HappyWan 镜头或 Seed Audio 1.5 旁白时，先用 `youmind info createChat`、`youmind info listMessages` 和 `youmind info sendMessage` 查看本机 CLI 对应的参数。通过环境变量 `YOUMIND_API_KEY` 配置凭证。将镜号、会话 ID、声音参考及素材地址留在本集私有制作记录中。

## 给会话足够的制作信息

把当前项目的 `boardId`、制作指令 `message` 和需要的参考素材按接口要求写入 JSON，运行 `youmind call createChat < request.json`。返回的 `id` 可作为后续的 `chatId`。

- **重现镜头**写清年代、地点、动作、景别和交付规格。例如要剪入本系列横版时间线时，请求 HappyWan high、1920 × 1080、16:9。时长由镜头决定。旁白和环境另行混音时，请求关闭原片音频，字幕与「情景重现」角标留给剪辑。
- **旁白**传入本系列已定版的同一份参考音频，指定 Seed Audio 1.5、逐字稿、专名读音和需要的停顿。要求只读正文，交付干声。取回后在实际录音上定位字幕与地图亮点。

## 从原会话取回成品

用 `listMessages` 查询已记录的 `chatId`，检查生成工具的结果。会话可能先回复制作方案或询问参数；可在已授权的模型、镜头数和费用范围内用 `sendMessage` 在原会话续办。若模型、数量或费用超出原授权，先与用户确认。遇到轮询超时，先回查原会话的工具状态和已有素材，避免重复发起计费任务。

《波斯》制作时，视频下载地址出现在 `generate_video` 返回的媒体信息中，音频文件位于 `generate_audio` 的素材记录。以实际响应提供的可下载文件为准。收片后用媒体探针核对画幅、尺寸、时长和音轨，核听专名，再把采用的原片或干声、生成记录及入片区间记回对应镜号。
