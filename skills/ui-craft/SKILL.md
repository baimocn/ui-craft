---
name: ui-craft
version: 1.2.0
description: >-
  墨构（UI Craft）：全方位前端设计与视觉工程技能引擎。
  当用户需要设计、新建、重构或精修任何前端界面（官网/Landing Page、移动端 H5/App、SaaS 管理后台、数据看板、效率与协作工具、组件库或交互动效）时激活。
  内置 Apple HIG / Material Design 3 / Microsoft Fluent 2 / IBM Carbon / Atlassian / Ant Design 六大厂官方设计规范路由与项目级 DESIGN.md / Design Tokens 单一真相源，
  本地内嵌精简版开源 UI 动效组件套件（motion-kit：Liquid Glass / Bézier Easing / NumberFlow / Magic UI 全量 80 组件 + Motion/dnd-kit 原语 + 洁净室微交互）、反 AI 模板味美学准则、程序化静态设计门禁（check_design.py）以及真机浏览器多视口渲染截图视觉验收闭环。
  纯后端逻辑、纯脚本工具或无界面数据计算任务不激活本 Skill。
---

# 墨构（UI Craft v1.2）· 全方位前端设计与视觉工程引擎

本 Skill 终结「高级一点」「对齐一下」「颜色太土」这类许愿式前端返工，用**大厂公开设计体系 + 统一 Design Tokens + 克制的开源微交互 + 静态门禁 + 真机多视口截图闭环**，把前端审美和工程交付变成可复用、可校验的确定性流程。

---

## 第一步：按项目定位锁定设计体系，按需懒加载参考卷

动工前先判定项目类型，**只选定 1 套主组合，严禁混搭多套设计体系导致间距、圆角与层级打架**；并且**按需懒加载对应参考卷，不一次性灌满上下文**：

| 场景 | 适用项目类型 | 官方设计体系组合（主结构 + 辅助规范） | 推荐间距/栅格基线 |
|---|---|---|---|
| **S1 · 消费级 / 品牌展示 / 移动端** | 个人网站、产品官网、Landing Page、移动端 Web/App | **Apple HIG** + **Material Design 3** | 8pt/4px 节律 · M3 5 档窗口断点 · 充足留白与 `44×44px` 触控区 |
| **S2 · SaaS / 管理后台 / 数据看板** | 企业后台、BI 仪表盘、表格密集型运营平台、配置中心 | **IBM Carbon** + **Ant Design** | Carbon 2px–64px 精度刻度 · Ant Design 24 栏栅格（`xs`–`xxl`） |
| **S3 · 效率工具 / 协作软件 / 复杂多页** | 文档协作、项目管理、IDE/工作台、多视图生产力应用 | **Microsoft Fluent 2** + **Atlassian Design System** | Fluent 2 4px 严格网格 · Atlassian 8px `space.*` 全局语义与 `gap` 间距归属 |

### 参考卷懒加载路由

- **建立或调整设计体系 / 栅格 / 断点**：读 [`references/design-systems.md`](references/design-systems.md)
- **生成 `DESIGN.md` / 定义 CSS 或 Tailwind Design Tokens / 暗黑模式**：读 [`references/layout-and-variables.md`](references/layout-and-variables.md)
- **定视觉方向 / 配色 / 字体排版 / 清理 AI 模板味**：读 [`references/anti-slop-aesthetic.md`](references/anti-slop-aesthetic.md)
- **引入微交互、布局弹簧、数字滚动、拖拽排序、液态玻璃或定制缓动**：读 [`references/motion-libraries.md`](references/motion-libraries.md)
- **渲染后截图验收、多视口溢出检查与视觉走查修正**：读 [`references/visual-qa-loop.md`](references/visual-qa-loop.md)

---

## 第二步：先立规矩再写代码——项目根目录 `DESIGN.md` 单一真相源

在新建或大幅改版前端页面之前，**必须先检查目标项目根目录是否存在 `DESIGN.md`**：

1. **若已存在 `DESIGN.md`**：完整阅读它，严格沿用其中的体系组合、Design Tokens、间距刻度、圆角梯度、字号阶梯、断点与动效预算，禁止擅自另起炉灶。
2. **若不存在 `DESIGN.md`**：先结合项目定位、目标用户与技术栈，运行 [`scripts/scaffold_design_md.py`](scripts/scaffold_design_md.py) 一键生成初始 `DESIGN.md` 与 `tokens.css`（再按当前项目品牌色、字体栈和页面结构细化）：

```bash
# 按场景一键初始化项目 DESIGN.md 与 design-tokens.css（preset: consumer | saas | workspace）
python3 <SKILL_DIR>/scripts/scaffold_design_md.py \
  --project-dir <目标项目根目录> \
  --preset <consumer|saas|workspace> \
  --name "<项目名称>" \
  --stack "<如 React + Tailwind v4 / Vue 3 / 原生 HTML+CSS>"
```

### 全程不可突破的五条工程红线

1. **零魔法数字（No Magic Numbers）**：禁止在样式或组件中随手写脱离刻度的 `padding: 13px`、`gap: 18px`、`border-radius: 7px`、`text-[15px]` 或 `p-[17px]`；所有间距、圆角、字号、阴影必须引用 Design Tokens 或体系内标准刻度。
2. **语义色彩与对比度达标**：禁止在业务组件中散落裸写 Hex/RGB 色值；正文文字对比度满足 WCAG AA（`≥ 4.5:1`），大字号与 UI 控件边界 `≥ 3:1`。
3. **单一设计体系一致性**：锁定 S1/S2/S3 中一套组合后，明确谁管栅格断点、谁管间距刻度、谁管组件高度，绝不出现「大圆角磨砂卡片 + 0px 锐角高密表格」的视觉割裂。
4. **反 AI 模板味（Anti-Slop）**：默认拒绝无需求背景的紫蓝渐变背景、泛滥霓虹发光、三列对称磨砂图标卡片堆砌、拿 Emoji 当 UI 图标、以及每个标题上方硬塞药丸徽章。
5. **克制且物理真实的动效**：每屏最多 2–3 处有信息意义的标志性动效；优先用 GPU 合成属性（`transform` / `opacity`），强制适配 `prefers-reduced-motion: reduce`。

---

## 第三步：精准选型与一键植入本地内嵌动效套件（`motion-kit`）

本 Skill 已在本地 [`assets/motion-kit/`](assets/motion-kit/manifest.json) 去芜存菁内嵌 7 组纯 MIT 开源源码与原语（含 **Magic UI 全量 80 组件分类索引** [`CATALOG.md`](assets/motion-kit/magic-ui/CATALOG.md)，整体从 706 MB 精简至 ~840 KB），需要高水准微交互或空间反馈时，先打开 [`references/motion-libraries.md`](references/motion-libraries.md)，再用 [`scripts/install_motion_kit.py`](scripts/install_motion_kit.py) 按需植入目标项目（非 React 项目遵循卷内纯 CSS / WAAPI / Vue 等价降级方案）：

```bash
# 查看全部本地内嵌动效模块，或展开查看 magic-ui 全部 80 个可点选组件
python3 <SKILL_DIR>/scripts/install_motion_kit.py --list
python3 <SKILL_DIR>/scripts/install_motion_kit.py --list-components magic-ui

# 按模块植入，或按 --components 精准点选单个/多个组件植入目标项目（绝不整包堆砌）
python3 <SKILL_DIR>/scripts/install_motion_kit.py \
  --project-dir <目标项目根目录> \
  --modules magic-ui --components bento-grid,marquee,animated-theme-toggler
```

- **液态折射质感**（悬浮栏 / 品牌焦点徽章）：内嵌 `liquid-glass`（`rdev/liquid-glass-react` MIT 核心源码，零额外依赖）
- **弹簧与共享布局让位**（侧栏折叠、Tab 指示条、面板改宽相邻元素平滑移位）：内嵌 `motion-primitives`（配套 `motion`）
- **数字逐位滚动与等宽对齐**（KPI 指标、进度环、金额与倒计时）：内嵌 `number-flow`（`barvian/number-flow` MIT 核心 + React 源码）
- **无障碍拖拽排序与提前让位**（看板列、列表重排）：内嵌 `dnd-sortable`（配套 `@dnd-kit/core` + `@dnd-kit/sortable`）
- **全场景微交互与展示组件库**（布局/按钮/文本动效/卡片光效/背景纹理/媒体样机共 80 种不同组件）：内嵌 `magic-ui`（`magicuidesign/magicui` 全量 80 个 MIT 组件，推荐用 `--components` 精准点选）
- **开关回弹 / 态变按钮 / 复制按钮 / 标题入场**：内嵌 `micro-interactions`（原创 MIT 洁净室组件，合规替代受 Commons Clause 限制二次打包的 `animate-ui` / `react-bits`；若目标应用需官方原版可按参考卷用官方 CLI 直装）
- **精准掌控起步/减速节奏**（双控制点贝塞尔曲线调优）：内嵌 `bezier-easing`（`gre/bezier-easing` MIT 完整引擎 + 四套黄金预设）

---

## 第四步：运行程序化设计门禁（`check_design.py`）

页面或组件编写完成后，必须先跑静态门禁 [`scripts/check_design.py`](scripts/check_design.py) 扫描工程违规项：

```bash
# 完整扫描目标前端项目（同时核验 DESIGN.md 完整性、魔法数字、裸色值、AI 味反模式与无障碍/动效兜底）
python3 <SKILL_DIR>/scripts/check_design.py <目标项目目录或文件> --preset <consumer|saas|workspace>

# 仅扫描单文件/局部改动且暂不要求 DESIGN.md 时可加 --allow-missing-design-md
python3 <SKILL_DIR>/scripts/check_design.py <文件路径> --allow-missing-design-md
```

- 退出码非 `0` 时，逐条修复所有 `ERROR` 项并评估 `WARN` 项，重跑至退出码为 `0` 再进入渲染验收。

---

## 第五步：真机浏览器多视口渲染截图与自动修正闭环

静态检查通过**不等于**页面交付完成。只要当前环境具备可运行的前端预览与浏览器工具，**必须完成真机视觉闭环**（详细命令与 DOM 检测脚本见 [`references/visual-qa-loop.md`](references/visual-qa-loop.md)）：

1. **启动或打开真实渲染页面**，分别在至少三档视口截图并核验：
   - 桌面端：`1440 × 900`
   - 平板端：`834 × 1194`（或 `768 × 1024`）
   - 移动端：`390 × 844`
   - 若项目支持暗黑模式，同步切暗色主题抽检主屏。
2. **双轨核验**：
   - **DOM 客观检测**：零横向溢出（`document.documentElement.scrollWidth <= window.innerWidth`）、零破图（`naturalWidth > 0`）、移动端交互目标 `≥ 44×44px`、零文字裁切遮挡、控制台零报错。
   - **视觉截图审查**：基线对齐、留白呼吸感、视觉层级第一焦点清晰、主/次按钮区分明确、移动端堆叠与导航折叠自然。
3. **发现任何问题当场修改代码并重截复验**，直到桌面/平板/移动全部达标再交付给用户；若当前环境无法启动本地预览或无浏览器可用，明确说明已完成的静态门禁结果及待用户在真机核验的具体检查项。
