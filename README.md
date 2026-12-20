# KoiROSE 插件订阅源

在 KoiROSE 的「扩展 → 订阅源」中添加以下任一地址。两个源使用同一签名公钥。

> **密钥轮换提示（2026-12-20）**：本订阅源已更换新的签名密钥，此前订阅过旧公钥的用户请先移除旧订阅源，再使用下方带新 `#key=` 的地址重新订阅即可接收 `1.4.9` 及后续更新。

**Gitee**

```text
https://gitee.com/FLYZM/koi-rose-plugins/raw/master/index.json
```

**GitHub**

```text
https://flyzm2020.github.io/koirose-plugins/index.json
```

<details>
<summary>首次订阅或更换密钥后重新订阅时，展开复制带公钥的完整地址</summary>

```text
https://gitee.com/FLYZM/koi-rose-plugins/raw/master/index.json#key=-pQRMZHJJoJb2DpxxZgjeYfXpKNpfxxVUD0IpzGqUA4
```

```text
https://flyzm2020.github.io/koirose-plugins/index.json#key=-pQRMZHJJoJb2DpxxZgjeYfXpKNpfxxVUD0IpzGqUA4
```

</details>

## 插件列表

| 插件 | 版本 | 功能与使用条件 |
| --- | --- | --- |
| [Hajimi 点歌台](./packages/Hajimi-1.4.9.rosex) | 1.4.9 | 替换原有点歌台，接管“点播影音”。支持网易云、哔哩哔哩与 QQ 音乐搜索、歌单、收藏与批量点播。使用本插件仍需会员权限，适合已有会员、希望登录个人音乐账号并获取自己歌单的用户。 |
| [悬浮歌词](./packages/community.floating-lyrics-1.1.1.rosex) | 1.1.1 | 显示双语歌词，支持自动校准、调整字体和配色、锁定位置、点击穿透与键盘避让。 |
| [进房自动点赞](./packages/community.profile-auto-like-1.1.8.rosex) | 1.1.8 | 名单可连续滑动，支持刷新、按昵称或 UID 搜索和多选，进入指定房间后依次点赞。默认关闭。 |
| [消息收藏夹](./packages/community.message-bookmarks-1.0.2.rosex) | 1.0.2 | 长按或右键收藏消息，在侧栏搜索、分类和复制。收藏按账号保存在本机。 |
| [重复消息折叠](./packages/community.repeat-message-fold-1.2.0.rosex) | 1.2.0 | 合并群聊中的相同消息，可调节间隔时间和消息条数。 |

[浏览历史版本](./packages/) · [GitHub 仓库](https://github.com/FLYZM2020/koirose-plugins) · [Gitee 仓库](https://gitee.com/FLYZM/koi-rose-plugins)

## 权限和数据

安装前请查看各插件请求的权限。悬浮歌词读取媒体进度和入站协议帧，开启在线匹配后会将歌名和歌手发送至 LRCLIB。进房自动点赞需要读取房间信息和收发协议帧。收藏夹会读取消息并可写入剪贴板。切换来源或卸载前请备份收藏和设置。

感谢 [KoiROSE](https://github.com/KoiROSE-Open-Source/KoiROSE)、[原点歌台](https://github.com/KoiROSE-Open-Source/KoiROSE-Media-Station) 和 [IIROSE-MEDIA-WEB](https://github.com/jingming295/IIROSE-MEDIA-WEB) 的贡献者。
