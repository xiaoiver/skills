# 获取阿里妈妈刀隶体

金环片头的「文明的故事」、封面与正片的独立片名、各幕主标题使用 Alimama DaoLiTi Regular。续作时优先用原制作工程选定的 TTF，这样旧片和新片的笔形、字距和占幅可以一致。

- 已有字体时，将原版 TTF 的路径传给 `scripts/resolve_daoliti.py --local <字体路径>`。在自己的 skill 副本中长期复用时，也可存为 `assets/fonts/AlimamaDaoLiTi-Regular.ttf`，该本地文件已加入 Git 忽略规则。
- 新机器上，从制作工程运行 `python3 <skill目录>/scripts/resolve_daoliti.py`。脚本从阿里巴巴字体平台的官方源下载原版 TTF，核对 SHA-256，缓存在当前工程的 `work/fonts`，输出可供标题渲染器读取的绝对路径。可用 `--cache-dir` 指定缓存。也可直接到官方平台选择「阿里妈妈刀隶体」。[阿里巴巴字体平台](https://www.alibabafonts.com/#/more)
- 官方声明允许免费商用及嵌入使用，并保留未明确授予的权利。公开仓库保存获取方式，字体由使用者从官方渠道取得。视频出处与署名中注明字体权利人淘宝（中国）软件有限公司（阿里妈妈）。[《阿里妈妈刀隶体》法律声明](https://www.yuque.com/alimama_ai-font/vfse9w/ynqpf9pt8wops4sl?singleDoc)

《苏美尔》使用的本地 TTF 的 SHA-256 为 `88c0eb37063bb0a60f1b6eb0b7a53cc0a989c291d23b26e590e73e62f29f6c8c`。已核验的官方在线版本为 `b90e683b090bc114b7fd21ac8f04265410f435885ca4b0e188f9fbd29403708c`。两份字库的系列名相同，实际标题渲染有细微差异。重做本集旧标题时可复用项目内的透明字图。
