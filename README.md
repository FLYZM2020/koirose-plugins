# FLYZM2020 的 KoiROSE 插件

复制下方短地址，在 KoiROSE 的「扩展 → 订阅源」中添加。短地址未预先指定公钥，客户端兼容性尚未验证。

```text
https://flyzm2020.github.io/koirose-plugins/index.json
```

<details>
<summary>首次订阅需要固定公钥，或短地址添加失败？展开复制完整链接</summary>

使用 SDK 推荐的完整链接，客户端可在首次订阅时固定公钥并校验签名。

```text
https://flyzm2020.github.io/koirose-plugins/index.json#key=MiNDFmf_yrAH0h5Gy8982695-v2BIMb3OrUl3slW3ww
```

</details>

已订阅的用户无需重新添加。

| 插件 | 版本 | 功能和权限提示 |
| --- | --- | --- |
| [Hajimi 点歌台](https://github.com/FLYZM2020/koirose-hajimi) | 1.4.2 | 网易云音乐、QQ 音乐和哔哩哔哩点播。与原点歌台共用 ID，不能并存。 |
| [悬浮歌词](./packages/community.floating-lyrics-1.1.0.rosex) | 1.1.0 | 新增播放进度自动校准、双语歌词、文字描边和阴影、位置锁定与点击穿透、键盘避让和纯音乐识别。可调整字体、字重、对齐、各行颜色、背景透明度及圆角，拖动调整位置，轻点切换下一句预览。需要读取媒体、原始协议帧和显示浮层。LRCLIB 在线匹配默认关闭，开启后会发送歌名和歌手。 |
| [进房自动点赞](https://github.com/FLYZM2020/koirose-profile-auto-like) | 1.1.3 | 从当前房间菜单按昵称或 UID 搜索并多选，进入指定房间时逐个点赞。默认关闭。需要读取房间、读写协议帧，成员为空时用 `wire.read` 读取刷新结果。 |
| [消息收藏夹](./packages/community.message-bookmarks-1.0.2.rosex) | 1.0.2 | 长按或右键消息收藏，在侧栏搜索、分类和复制。按账号保存在本机，需要读取消息、用户资料和写入剪贴板。 |
| [重复消息折叠](https://github.com/FLYZM2020/koirose-repeat-message-fold) | 1.2.0 | 读取消息并调整显示，按条数与时间间隔折叠重复正文。 |

从本地文件或其他订阅源迁移前，请先备份收藏和设置，再卸载旧插件并从本源安装。卸载可能清除插件数据。

本仓库只分发安装包和签名索引，各项目独立维护。感谢 [KoiROSE](https://github.com/KoiROSE-Open-Source/KoiROSE)、[原点歌台](https://github.com/KoiROSE-Open-Source/KoiROSE-Media-Station) 和 [IIROSE-MEDIA-WEB](https://github.com/jingming295/IIROSE-MEDIA-WEB) 的贡献者。
