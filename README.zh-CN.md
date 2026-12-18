# Vloam Releases Hub

<p align="center">
  <b>Vloam 官方应用矩阵公共分发与更新中心</b><br>
  Official release and distribution hub for Vloam cross-platform desktop products.
</p>

<p align="center">
  <a href="https://dl.vloam.com"><img src="https://img.shields.io/badge/下载门户-dl.vloam.com-0284c7?style=flat-square&logo=googlechrome&logoColor=white" alt="Download Portal"></a>
  <img src="https://img.shields.io/badge/支持平台-macOS%20%7C%20Windows%20%7C%20Linux-1e293b?style=flat-square" alt="Platform">
  <img src="https://img.shields.io/badge/协议-Proprietary-818cf8?style=flat-square" alt="License">
</p>

<p align="center">
  <a href="./README.md">English</a> | <b>简体中文</b> | <a href="https://dl.vloam.com">在线下载门户 (dl.vloam.com)</a>
</p>

---

本仓库是 **Vloam** 软件矩阵的官方发布与分发中心。所有产品的正式安装包（`.dmg`、`.exe`）与自动更新元数据（`version.json`）均通过自动化 CI/CD 流水线在此统一归档与高速分发。

👉 **访问在线下载门户：[https://dl.vloam.com](https://dl.vloam.com)**

---

## 📦 产品矩阵与极速下载

### 1. 📋 VloamClip
> **手不离键盘的极速跨平台剪贴板利器**  
> 专为程序员、文字工作者与效率探索者打造。支持全键盘流漫游、Vim 级浏览（`j`/`k`）、FIFO/LIFO 连续粘贴队列与本地纯净 AES-256-GCM 安全加密，时刻守护击键心流。

- **官方网站**：[https://clip.vloam.com](https://clip.vloam.com)
- **版本配置**：[`clip/version.json`](./clip/version.json)
- [下载最新版（macOS / Windows）和查看更新日志](https://dl.vloam.com/?lang=zh#clip)
- GitHub 备用下载 (v1.1.12) · [macOS (.dmg)](https://github.com/wuqiyin/releases/releases/download/clip-v1.1.12/VloamClip-1.1.12.dmg) · [Windows (.exe)](https://github.com/wuqiyin/releases/releases/download/clip-v1.1.12/VloamClip-1.1.12-amd64-installer.exe)

---

### 2. 🗄️ VloamDB
> **现代高效跨平台数据库开发与管理工作台**  
> 直观、敏捷、极速响应。专为现代研发流程设计，支持多数据库引擎、智能 SQL 补全、可视化表结构设计与海量数据毫秒级导出。

- **官方网站**：[https://db.vloam.com](https://db.vloam.com)
- **版本配置**：[`db/version.json`](./db/version.json)
- [下载最新版（macOS / Windows）和查看更新日志](https://dl.vloam.com/?lang=zh#db)
- GitHub 备用下载 (v3.6.2) · [macOS (.dmg)](https://github.com/wuqiyin/releases/releases/download/db-v3.6.2/VloamDB-3.6.2.dmg) · [Windows (.exe)](https://github.com/wuqiyin/releases/releases/download/db-v3.6.2/VloamDB-3.6.2-amd64-installer.exe)

---

### 3. 📝 VloamEditor
> **轻量级文本与代码编辑器**
>
> 在多个标签页中编辑 SQL、JSON 和代码片段，重启后自动恢复本地草稿。支持语法高亮、多光标编辑、正则查找替换、算式计算和时间戳转换。

- [下载最新版（macOS / Windows）和查看更新日志](https://dl.vloam.com/?lang=zh#editor)
- 版本配置 [`editor/version.json`](./editor/version.json)
- GitHub 备用下载 (v0.1.1) · [macOS (.dmg)](https://github.com/wuqiyin/releases/releases/download/editor-v0.1.1/VloamEditor-0.1.1.dmg) · [Windows (.exe)](https://github.com/wuqiyin/releases/releases/download/editor-v0.1.1/VloamEditor-0.1.1-amd64-installer.exe)

---

## 🌐 目录结构说明

```text
.
├── .github/workflows/pages.yml
├── scripts/build_pages.py
├── CNAME                  # dl.vloam.com 域名绑定配置
├── .nojekyll              # 禁用 Jekyll 保证静态资源直出
├── index.html             # 支持中英双语自适应的在线下载中心首页
├── README.md              # 英文说明文档
├── README.zh-CN.md        # 简体中文说明文档
├── clip/
│   └── version.json       # VloamClip 客户端检测更新索引
├── db/
│   └── version.json       # VloamDB 客户端检测更新索引
└── editor/
    └── version.json       # VloamEditor 客户端检测更新索引
```

---

## 发布下载站

在仓库 **Settings → Pages → Build and deployment** 中将 **Source** 设为 **GitHub Actions**，保留自定义域名 `dl.vloam.com`。向 `main` 推送更新会触发部署，也可以从 Actions 手动运行 **Deploy Vloam downloads**。

每个应用先在 GitHub Releases 发布安装包，再更新对应的 `version.json`。工作流按三个清单指定的版本下载六个安装包，核对大小和 SHA-256 后，把网站、清单和安装包一起部署到 Pages。校验失败会停止部署。安装包只进入部署产物，历史版本保存在 GitHub Releases。

- 主下载地址为 `https://dl.vloam.com/<应用目录>/<含版本号的安装包文件名>`。每次部署只保留各应用的最新版本。
- 清单中的 `darwin_direct` 和 `windows_direct` 指向同版本 GitHub 安装包。分享长期链接时请使用上方的下载页。
- 本地可用 Python 3 和 curl 运行 `python3 scripts/build_pages.py "$(mktemp -d)/site"` 验证构建。输出目录必须尚不存在。

---

## 🔒 隐私与安全性

- **100% 官方原版构建**：所有 Releases 附件均由 GitHub Actions 官方运行器从源代码直接编译打包，无任何人工二次篡改。
- **本地优先原则**：Vloam 旗下应用均贯彻 Local-First 理念，敏感数据（剪贴板内容、数据库密码）仅在本机安全加密保存，严禁任何形式的私自上云。

---

© 2026 [Vloam](https://vloam.com). All rights reserved.
