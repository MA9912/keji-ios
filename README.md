# 课迹 · 校园学习助手 iOS 版（v1.0.3）

把桌面 XD 原型「课迹_校园学习助手」的 14 个画板完整做成了可自签安装的 iPhone App：

- **UI 2.0 视觉升级（v1.0.3）**：新增 `static/css/polish.css` 统一设计语言——柔和晨雾渐变背景、深蓝极光主视觉卡片、悬浮玻璃胶囊底部导航、iOS 风分段控件、带图标的新空状态、更精致的表单输入框与底部弹层；首页在「今日安排」为 0 / 1 项时自动收紧「最近课程」位置，消除大段留白；同时修复返回按钮与标题间距、以及快速连续切页时旧页面残留叠加的转场问题。
- **原生外壳**：Swift + WKWebView，单窗口**全屏铺满**（去掉原型外框圆角、投影和留白，页面延伸到屏幕四边），使用 iOS 原生状态栏（实时时间/信号/电量，随页面深浅色自动切换文字颜色）与系统 Home 指示条；支持 `file://` 本地加载、超链外跳、`window.open`。
- **离线本地后端**：`static/js/local-backend.js` 用 localStorage 完整复刻 Flask + SQLite 版 22 个接口：注册/登录/验证码/忘记密码/改密/社交登录、首页与今日计划、课程增删改查、添加任务、作业详情/提交、发现点赞收藏搜索、学习报告、个人资料、通知、反馈。无需电脑、无需 Wi-Fi。
- **同一套前端**：直接复用全栈版 14 屏前端（`templates/index.html` + `base.css/app.css/app.js`），仅把资源路径改成相对路径，并在 `api()` 中优先走 `window.KejiLocal`。

## 目录结构

```
.github/workflows/build-ios.yml   # GitHub Actions（macos-15-intel）自动构建未签名 IPA 并发布 Release
ios/
├── project.yml                   # 可选：本地 XcodeGen 工程配置（iOS 15+，仅 iPhone，竖屏）
├── make_icon.py                  # 构建时生成 1024×1024 App 图标
└── Keji/
    ├── AppDelegate.swift         # WKWebView 原生壳
    ├── Info.plist                # 显示名「课迹」、Bundle ID com.ma9912.keji、显示系统状态栏、仅竖屏
    ├── Assets.xcassets/          # AppIcon
    └── www/                      # 内置网页（CI 从资源包解压，本地已包含）
        ├── index.html
        └── static/css|js/        # base.css app.css ios.css polish.css app.js local-backend.js
自签安装教程.md
```

## 版本与包信息

- 显示名称：**课迹**
- Bundle ID：`com.ma9912.keji`（用 Sideloadly 自签时可勾选 Change Bundle ID 改成随机值）
- 最低系统：iOS 15.0
- 版本：1.0.3 (4)
- 演示账号：`13800138000` / `Keji2026`
- 数据存储：App 沙盒 `localStorage`，键 `keji_ios_db_v1`
- 重置数据：删除 App 重装，或 Safari 调试里清除 localStorage

## 本地测试（不依赖 Xcode）

- `test_local_backend.mjs`：Node 直接加载 `local-backend.js`，58 项断言覆盖全部接口（登录/错误密码/改密/注册/找回密码/课程/任务/提交/点赞/报告/通知/反馈/重置密码/社交登录/持久化）。
- `e2e_www.mjs`：无头 Edge CDP 对离线网页跑完整 67 项端到端断言 + 49 张截图，全程无 JS 异常。
- 运行：`node test_local_backend.mjs`；E2E 需先起静态服务 `python -m http.server 5055 --directory ios/Keji/www` 与 9223 端口无头 Edge。

## 云端构建（GitHub Actions）

- 仓库：`https://github.com/MA9912/keji-ios`
- 运行平台：GitHub Actions `macos-15-intel`
  1. 生成 App 图标（Pillow + 系统中文字体）
  2. 下载内置网页资源包并解压到 `ios/Keji/www`
  3. `xcrun --sdk iphoneos swiftc -target arm64-apple-ios15.0 ... AppDelegate.swift` 直接编译原生壳
  4. `xcrun actool` 编译 AppIcon 资源目录
  5. 组装 `Payload/Keji.app` → `Keji-unsigned.ipa`
  6. `gh release create v1.0.3-ios Keji-unsigned.ipa` 发布到 Releases
- 已构建产物：`https://github.com/MA9912/keji-ios/releases/tag/v1.0.3-ios`

## 自签安装

见 `自签安装教程.md`：用爱思助手（工具箱 → IPA签名 → Apple ID 签名）或 Sideloadly 对 `Keji-unsigned.ipa` 自签后安装到 iPhone，再到「设置 → 通用 → VPN与设备管理」信任证书即可。
