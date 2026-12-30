# 墨构 (UI Craft v1.2) · 全方位前端设计与视觉工程技能引擎

`ui-craft`（墨构）是一套面向 Coding Agent（Antigravity / Claude Code / Codex / ZCode 等）的**全方位前端设计与视觉工程 Skill**。
它告别「高级一点」「对齐一下」「颜色太土」的许愿式返工，把 **6 大厂公开官方设计规范 + 项目级 `DESIGN.md` 单一真相源 + 本地内嵌精简版开源 UI 动效组件套件 (`motion-kit`) + 反 AI 模板味美学准则 + 程序化静态设计门禁 + 真机多视口截图验收闭环** 沉淀为一条可复用、可校验的确定性工程流水线。

---

## 一、三类场景官方设计体系路由

不用把 6 套大厂规范一股脑全塞进上下文，按项目定位锁定 1 套组合与主辅权责，杜绝体系混搭冲突：

| 场景档位 | 预设参数 | 适用项目 | 官方体系组合 | 空间与栅格基线 |
| :--- | :--- | :--- | :--- | :--- |
| **S1 · 消费级 / 品牌展示 / 移动端** | `consumer` | 个人网站、官网、Landing Page、移动端 H5/App | **Apple HIG** + **Material Design 3** | 8pt/4px 节律 · M3 5 档 Window Size Classes · `44×44px` 触控热区 · 同心圆角 |
| **S2 · SaaS / 管理后台 / 数据看板** | `saas` | 企业后台、BI 仪表盘、数据密集型 CRUD 平台 | **IBM Carbon** + **Ant Design** | Carbon 2px–64px 间距刻度 · Ant Design 24 栏栅格（`xs`–`xxl`）· `24/32/40px` 等高控件 |
| **S3 · 效率工具 / 协作软件 / 多页应用** | `workspace` | 文档协作、项目管理、多面板工作台、复杂多页应用 | **Microsoft Fluent 2** + **Atlassian Design System** | Fluent 2 4px 严格网格 · Atlassian `space.*` 语义与容器 `gap` 归属铁律 |

---

## 二、本地内嵌精简版 UI 动效套件（`motion-kit`，706 MB → ~840 KB）

我们对 8 个主流开源 UI 动效仓库逐一拉取并完成了**源码精简与开源协议合规审计**——剔除演示视频、文档站点与测试样板，将纯 MIT 核心源码与 **Magic UI 全量 80 个不同功能组件**直接内嵌至 `skills/ui-craft/assets/motion-kit/`，并通过 `install_motion_kit.py` 支持按模块或 `--components` 精准点选植入任意前端项目：

| 内嵌模块 | 对应上游仓库 | 内嵌模式 | 协议 | 核心可用资产 |
| :--- | :--- | :--- | :--- | :--- |
| **`bezier-easing`** | [`gre/bezier-easing`](https://github.com/gre/bezier-easing) | 完整内嵌上游源码 | MIT | 零依赖 4 控制点贝塞尔引擎 + `presets.ts`（4 套黄金缓动曲线） |
| **`liquid-glass`** | [`rdev/liquid-glass-react`](https://github.com/rdev/liquid-glass-react) | 完整内嵌上游源码 | MIT | `index.tsx` / `shader-utils.ts` / `utils.ts`（零额外第三方依赖） |
| **`number-flow`** | [`barvian/number-flow`](https://github.com/barvian/number-flow) | 完整内嵌 Core + React | MIT | 逐位数字滚动引擎 + `Intl.NumberFormat` + `tabular-nums` 对齐 |
| **`magic-ui`** | [`magicuidesign/magicui`](https://github.com/magicuidesign/magicui) | **全量内嵌 80 个生产组件** | MIT | 布局/按钮/文本/卡片光效/背景纹理/媒体样机 6 大类 80 组件（附 [`CATALOG.md`](./skills/ui-craft/assets/motion-kit/magic-ui/CATALOG.md) 索引，支持 `--components` 精准点选） |
| **`motion-primitives`** | [`motiondivision/motion`](https://github.com/motiondivision/motion) | MIT 即插即用原语 | MIT | `AdaptiveShell`（侧栏/面板平滑让位）、`SpringTabs`（`layoutId`）、校准弹簧与 `reducedMotion` 提供者 |
| **`dnd-sortable`** | [`clauderic/dnd-kit`](https://github.com/clauderic/dnd-kit) | MIT 即插即用原语 | MIT | `SortableList`（6px 防误触指针 + 键盘无障碍传感器 + `DragOverlay` 平滑落位） |
| **`micro-interactions`** | 对应 `animate-ui` / `react-bits` 场景 | **原创 MIT 洁净室实现** | MIT | `SpringSwitch`（回弹开关）、`AsyncActionButton`（idle→loading→done）、`CopyButton`、`StaggerHeading` |

> **为什么不对 `animate-ui` 与 `react-bits` 原样内嵌？**
> 经核验，[`imskyleen/animate-ui`](https://github.com/imskyleen/animate-ui) 与 [`DavidHDev/react-bits`](https://github.com/DavidHDev/react-bits) 均采用 **MIT + Commons Clause**，允许在最终应用/网站中免费商用，但**禁止将组件源码原样打包再分发**。为严格遵守开源契约，本仓在 `micro-interactions/` 中提供了零侵权的原创 MIT 洁净室等价组件，同时在 `references/motion-libraries.md` 中保留了它们面向最终应用的官方 CLI 直装命令。

---

## 三、仓库结构

```text
ui-craft/
├── plugin.json                              # Antigravity / 插件市场清单
├── .claude-plugin/marketplace.json          # Claude Code 插件清单
├── scripts/
│   ├── sync_links.sh                        # 四端全局软链接一键同步
│   └── run_self_tests.py                    # 元数据、脚手架、门禁与 motion-kit 全量自测
└── skills/ui-craft/
    ├── SKILL.md                             # 主路由入口与五步确定性工程闭环
    ├── assets/motion-kit/                   # 本地内嵌纯 MIT 开源源码与原语（~840 KB）
    │   ├── manifest.json                    # 模块清单、协议与依赖元数据
    │   ├── bezier-easing/                   # MIT 上游完整内嵌 + 4 套黄金曲线
    │   ├── liquid-glass/                    # MIT 上游完整内嵌（零额外依赖）
    │   ├── number-flow/                     # MIT 上游核心 + React 包装器
    │   ├── magic-ui/                        # MIT 上游全量 80 个组件 + CATALOG.md 分类索引
    │   ├── motion-primitives/               # Motion 共享布局与弹簧原语
    │   ├── dnd-sortable/                    # dnd-kit 无障碍拖拽排序原语
    │   └── micro-interactions/              # 原创 MIT 洁净室开关/态变按钮/复制/标题组件
    ├── references/                          # 按需懒加载专业参考卷
    │   ├── design-systems.md                # 六大厂官方规范参数卡与权责划分
    │   ├── layout-and-variables.md          # DESIGN.md 规范、双模 CSS 变量与零魔法数字
    │   ├── motion-libraries.md              # 本地内嵌套件、8 大动效库调优与非 React 降级
    │   ├── anti-slop-aesthetic.md           # 反 AI 模板味黑名单、60/30/10 色彩与中英混排
    │   └── visual-qa-loop.md                # 桌面/平板/移动三视口 DOM 探针与截图走查闭环
    └── scripts/
        ├── scaffold_design_md.py            # 按 preset 一键生成项目 DESIGN.md + design-tokens.css
        ├── install_motion_kit.py            # 列出或一键拷入本地内嵌的 motion-kit 模块
        └── check_design.py                  # 程序化前端设计静态质量门禁（15 项规则）
```

---

## 四、安装与常用命令

```bash
# 1. 克隆并一键挂载到 Antigravity / ZCode / Claude Code / Codex 四端
git clone https://github.com/baimocn/ui-craft.git
cd ui-craft
bash scripts/sync_links.sh

# 2. 在目标前端项目根目录生成 DESIGN.md 与 design-tokens.css（preset: consumer | saas | workspace）
python3 skills/ui-craft/scripts/scaffold_design_md.py \
  --project-dir /path/to/your-frontend-app \
  --preset saas \
  --name "Acme Console" \
  --stack "React + TypeScript + Tailwind CSS v4"

# 3. 查看全部模块或展开查看 Magic UI 80 个组件，并按需精准植入目标项目
python3 skills/ui-craft/scripts/install_motion_kit.py --list
python3 skills/ui-craft/scripts/install_motion_kit.py --list-components magic-ui
python3 skills/ui-craft/scripts/install_motion_kit.py \
  --project-dir /path/to/your-frontend-app \
  --modules magic-ui --components bento-grid,marquee,animated-theme-toggler

# 4. 运行程序化前端设计静态门禁（核验 DESIGN.md、魔法数字、裸色值、WCAG 对比度、AI 味与无障碍）
python3 skills/ui-craft/scripts/check_design.py /path/to/your-frontend-app --preset saas

# 5. 运行本仓库全量自测
python3 scripts/run_self_tests.py
```

---

## 五、许可证与致谢

本仓库基于 [MIT License](./LICENSE) 开源；引用的 6 套公开官方设计规范、4 个完整/精选内嵌 MIT 开源项目完整版权声明以及 Commons Clause 合规边界详见 [NOTICE](./NOTICE)。
