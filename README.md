# Emby Icons

个人自建 Emby 站点专用图标包仓库，兼容 **Meridian**、**Fileball** 等支持标准 JSON 图标包链接导入的客户端与面板。

## 图标包订阅链接

### GitHub Raw（推荐，无重定向直连）

```text
https://raw.githubusercontent.com/chanhui800/emby-icons/main/icons.json
```

### jsDelivr CDN（国内加速备用）

```text
https://cdn.jsdelivr.net/gh/chanhui800/emby-icons@main/icons.json
```

## 当前包含图标

| 名称 | 预览 | 形态 | 文件路径 |
| --- | :---: | --- | --- |
| `Xiao` | <img src="icons/xiao-rounded.png" width="64" alt="Xiao" /> | 512×512 圆角透明底 | `icons/xiao-rounded.png` |
| `Xiao-圆形` | <img src="icons/xiao-circle.png" width="64" alt="Xiao 圆形" /> | 512×512 圆形透明底 | `icons/xiao-circle.png` |
| `Xiao-方形` | <img src="icons/xiao-square.png" width="64" alt="Xiao 方形" /> | 512×512 满版方形 | `icons/xiao-square.png` |

### 附加成品资源（`assets/xiao/`）

- `assets/xiao/xiao-icon-1024.png` — 1024×1024 高清母版（适合 Telegram 群组/Bot 头像）
- `assets/xiao/xiao-icon-192.png` — 192×192 PWA 图标
- `assets/xiao/apple-touch-icon.png` — 180×180 iOS 书签/主屏幕图标
- `assets/xiao/favicon.ico` — 16–256 多分辨率网页标签图标

## 后续新增图标

1. 将新图标（推荐 512×512 PNG）放入 `icons/` 目录。
2. 在 `icons.json` 的 `icons` 数组中添加条目（仅保留 `name` 与 `url` 两个字段，`url` 必须为 `https://` 绝对地址），或直接运行：
   ```bash
   python scripts/build_manifest.py
   ```
3. 提交并推送到 `main` 分支后，在面板中点击**刷新图标包**即可拉取最新图标。
