# 墨构 (UI Craft v1.0) · 全方位前端设计与视觉工程技能引擎

`ui-craft`（墨构）是一套面向 Coding Agent（Antigravity / Claude Code / Codex / ZCode 等）的**全方位前端设计与视觉工程 Skill**。
它告别「高级一点」「对齐一下」「颜色太土」的许愿式返工，把 **6 大厂公开官方设计规范 + 项目级 `DESIGN.md` 单一真相源 + 8 大顶级开源 UI 动效库选型手册 + 反 AI 模板味美学准则 + 程序化静态设计门禁 + 真机多视口截图验收闭环** 沉淀为一条可复用、可校验的确定性工程流水线。

---

## 一、三类场景官方设计体系路由

不用把 6 套大厂规范一股脑全塞进上下文，按项目定位锁定 1 套组合与主辅权责，杜绝体系混搭冲突：

| 场景档位 | 预设参数 | 适用项目 | 官方体系组合 | 空间与栅格基线 |
| :--- | :--- | :--- | :--- | :--- |
| **S1 · 消费级 / 品牌展示 / 移动端** | `consumer` | 个人网站、官网、Landing Page、移动端 H5/App | **Apple HIG** + **Material Design 3** | 8pt/4px 节律 · M3 5 档 Window Size Classes · `44×44px` 触控热区 · 同心圆角 |
| **S2 · SaaS / 管理后台 / 数据看板** | `saas` | 企业后台、BI 仪表盘、数据密集型 CRUD 平台 | **IBM Carbon** + **Ant Design** | Carbon 2px–64px 间距刻度 · Ant Design 24 栏栅格（`xs`–`xxl`）· `24/32/40px` 等高控件 |
| **S3 · 效率工具 / 协作软件 / 多页应用** | `workspace` | 文档协作、项目管理、多面板工作台、复杂多页应用 | **Microsoft Fluent 2** + **Atlassian Design System** | Fluent 2 4px 严格网格 · Atlassian `space.*` 语义与容器 `gap` 归属铁律 |

---

## 二、集成 8 大顶级开源 UI 动效库选型指南

针对微交互与动效，内置精确选型矩阵、代码范式、物理/缓动参数与非 React 降级方案（含强制 `prefers-reduced-motion` 兜底）：

1. **Liquid Glass React** (`rdev/liquid-glass-react`) — 液态玻璃折射质感（悬浮栏 / 品牌焦点）
2. **Motion** (`motiondivision/motion`) — 弹簧物理与共享布局平滑让位（`layout` / `layoutId`）
3. **NumberFlow** (`barvian/number-flow`) — 指标、金额、进度环逐位滚动与等宽对齐
4. **dnd kit** (`clauderic/dnd-kit`) — 无障碍拖拽排序与相邻项平滑预让位
5. **Animate UI** (`imskyleen/animate-ui`) — 开关回弹、等待→完成态按钮与 Radix/Base UI 无痛动效化
6. **React Bits** (`DavidHDev/react-bits`) — 标题逐字入场与低速克制动态底图
7. **Magic UI** (`magicuidesign/magic-ui`) — 复制按钮、平滑进度条等高频微交互组件
8. **Bézier Easing** (`gre/bezier-easing`) — 双控制点精准缓动曲线与 4 套黄金节奏基线

---

## 三、仓库结构

```text
ui-craft/
├── plugin.json                              # Antigravity / 插件市场清单
├── .claude-plugin/marketplace.json          # Claude Code 插件清单
├── scripts/
│   ├── sync_links.sh                        # 四端全局软链接一键同步
│   └── run_self_tests.py                    # 仓库元数据、脚手架与静态门禁全量自测
└── skills/ui-craft/
    ├── SKILL.md                             # 主路由入口与五步确定性工程闭环
    ├── references/                          # 按需懒加载专业参考卷
    │   ├── design-systems.md                # 六大厂官方规范参数卡与权责划分
    │   ├── layout-and-variables.md          # DESIGN.md 规范、双模 CSS 变量与零魔法数字
    │   ├── motion-libraries.md              # 八大开源动效库实战手册与非 React 降级
    │   ├── anti-slop-aesthetic.md           # 反 AI 模板味黑名单、60/30/10 色彩与中英混排
    │   └── visual-qa-loop.md                # 桌面/平板/移动三视口 DOM 探针与截图走查闭环
    └── scripts/
        ├── scaffold_design_md.py            # 按 preset 一键生成项目 DESIGN.md + design-tokens.css
        └── check_design.py                  # 程序化前端设计静态质量门禁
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

# 3. 运行程序化前端设计静态门禁（核验 DESIGN.md、魔法数字、裸色值、AI 味反模式与动效/无障碍）
python3 skills/ui-craft/scripts/check_design.py /path/to/your-frontend-app --preset saas

# 4. 运行本仓库全量自测
python3 scripts/run_self_tests.py
```

---

## 五、许可证与致谢

本仓库基于 [MIT License](./LICENSE) 开源；引用的 6 套公开官方设计规范与 8 个开源 UI 动效库致谢详见 [NOTICE](./NOTICE)。
