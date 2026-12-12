# FLYZM2020 的 KoiROSE 插件

在 KoiROSE 的「扩展 → 订阅源」中添加以下完整地址，保留末尾的公钥。添加后可在「发现」中选择插件并检查更新。

```text
https://flyzm2020.github.io/koirose-plugins/index.json#key=MiNDFmf_yrAH0h5Gy8982695-v2BIMb3OrUl3slW3ww
```

已订阅原 GitHub Raw 地址的用户可以继续使用原地址，无需重复添加。

| 插件及项目主页 | 版本 | 功能和权限提示 |
| --- | --- | --- |
| [Hajimi 点歌台](https://github.com/FLYZM2020/koirose-hajimi) | 1.4.2 | 网易云音乐、QQ 音乐和哔哩哔哩点播。与原点歌台共用 ID，不能并存。 |
| [进房自动点赞](https://github.com/FLYZM2020/koirose-profile-auto-like) | 1.1.1 | 进入指定房间后给选定用户点赞。默认关闭。需要读取房间、读写协议帧，成员为空时用 `wire.read` 读取刷新结果。 |
| [重复消息折叠](https://github.com/FLYZM2020/koirose-repeat-message-fold) | 1.2.0 | 读取消息并调整显示，按条数与时间间隔折叠重复正文。 |

从本地文件或其他订阅源迁移前，请先备份收藏和设置，再卸载旧插件并从本源安装。卸载可能清除插件数据。

本仓库只分发安装包和签名索引，各项目独立维护。感谢 [KoiROSE](https://github.com/KoiROSE-Open-Source/KoiROSE)、[原点歌台](https://github.com/KoiROSE-Open-Source/KoiROSE-Media-Station) 和 [IIROSE-MEDIA-WEB](https://github.com/jingming295/IIROSE-MEDIA-WEB) 的贡献者。
