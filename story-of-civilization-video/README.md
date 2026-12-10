# 《文明的故事》视频制作 Skill

收录《苏美尔》分幕制作与系列封面的定版做法。每集沿用同一段 7 秒金环片头，环下「文明的故事」用阿里妈妈刀隶体，第二行的集数和当集标题用霞鹜文楷。封面片名与各幕主标题沿用刀隶体，文物与历史事件题名沿用文楷。可以用 OpenMontage 续作或修改分幕成片，单独调整地图、题卡和旁白，也可以为每集制作横竖两版封面。

在 Codex 中发送以下请求即可安装。

```text
请安装这个 skill：https://github.com/xiaoiver/story-of-civilization-video/tree/main/skills/story-of-civilization-video
```

分幕剪辑使用 OpenMontage，声音制作与检查使用 Earshot，地图动画使用 Remotion Maps。安装入口和检查方式见[制作依赖](skills/story-of-civilization-video/SKILL.md#制作依赖)。

安装后，在已有制作工程中可以这样使用。

```text
用 $story-of-civilization-video 继续制作下一幕，沿用第一幕的旁白音色。
```

为下一集制作封面时，可以这样调用。

```text
用 $story-of-civilization-video 为第三集《古埃及》制作 4:3 和 3:4 两版封面，延续《苏美尔》的字样与布光。
```

公开仓库提供制作规范。续作时，从自己的项目中提供口播稿、已有分镜（若有）、已定版的参考音色和素材。

[制作规范](skills/story-of-civilization-video/SKILL.md) · [刀隶体获取说明](skills/story-of-civilization-video/references/daoliti.md) · [Neon 逐镜头分镜写作模板](skills/story-of-civilization-video/references/neon-storyboard.md) · [地图镜头与同步对比](skills/story-of-civilization-video/references/maps.md) · [系列封面制作规范](skills/story-of-civilization-video/references/covers.md)
