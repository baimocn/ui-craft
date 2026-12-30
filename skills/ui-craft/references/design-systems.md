# 六大厂官方设计规范工程参考与场景路由矩阵

与其让 AI 凭感觉反复猜「间距多大、圆角几像素、断点设哪里」，不如直接调用经过十余年产品打磨的六套公开官方设计规范，并按项目定位做单一组合锁定，杜绝体系混用冲突。

---

## 一、三类场景官方组合路由与权责划分

当同一项目组合两套体系时，**必须明确主辅分工**（谁管栅格断点、谁管间距/组件密度、谁管视觉质感），确保不存在任何参数冲突：

| 场景档位 | 适用产品 | 推荐组合 | 权责切分（冲突裁决规则） |
|---|---|---|---|
| **S1 · `consumer`** | 个人网站、产品官网、品牌展示、消费级移动端 Web/App | **Apple HIG** + **Material Design 3** | **M3 管响应式**：5 档 Window Size Classes 断点、栏数、Tonal Surface 层次；**HIG 管质感与人因**：留白比例、`44×44px` 触控区、同心圆角、字体呼吸感与克制层级 |
| **S2 · `saas`** | 管理后台、企业级 SaaS、BI 数据看板、运营与配置平台 | **IBM Carbon** + **Ant Design** | **Ant Design 管页面栅格与后台范式**：24 栏栅格（`xs`–`xxl`）、`8n` 栏间距、`24/32/40px` 控件高度、筛选条+表格+抽屉；**Carbon 管高密精度**：2px–64px 间距刻度、Productive 排版阶梯、紧凑数据表行高与锐利低圆角 |
| **S3 · `workspace`** | 效率工具、文档/任务协作软件、多面板工作台、复杂多页应用 | **Microsoft Fluent 2** + **Atlassian Design System** | **Fluent 2 管精细触感与表面**：4px 网格、1px Stroke-first 轻边框阴影、清晰双环键盘焦点、轻量密度切换；**Atlassian 管多页全局一致性**：`space.*` 语义间距（`8px` 基准）、容器 `gap` 归属（Stack/Inline）、统一导航壳与页头结构 |

---

## 二、六大厂官方规范核心参数卡

### 1. Apple — Human Interface Guidelines (HIG)

- **官方文档**：https://developer.apple.com/design/human-interface-guidelines
- **核心哲学**：Clarity（清晰优先）、Deference（界面退居内容之后）、Depth（层级与材质传达空间关系）。
- **间距与留白**：
  - 基础节奏 `8pt`（精细微调 `4pt`）；移动端页面左右安全边距 `16px–20px`，桌面端内容区留白充裕（单区块间距 `32px–64px`）。
  - 最小可点击/触控区域：`44 × 44px`（即使图标本身为 `20px` 或 `24px`，热区也必须撑满 `44px`）。
- **圆角与同心几何（Concentric Radii）**：
  - 嵌套容器严格遵守 `R_outer = R_inner + padding`。例：卡片内边距 `12px`，内部按钮圆角 `8px`，外层卡片圆角应为 `20px`，杜绝内外圆角不平行造成的「挤角」。
- **视觉层级与排版**：
  - 明确的大标题（Display / Large Title）→ 区块标题 → 正文（`16px–17px`，行高 `1.45–1.6`）→ 次级注脚（`13px`）；同一视图内文字层级不超过 4 档。
  - 半透明毛玻璃/液态材质仅用于浮层导航、工具栏、Dock 等**悬浮控制层**，绝不铺满长篇正文背景。

### 2. Google — Material Design 3 (M3)

- **官方文档**：https://m3.material.io/foundations/layout/understanding-layout/overview
- **响应式核心：5 档 Window Size Classes**：

| 窗口级别 | 宽度断点 | 典型设备 | 推荐栏数 | 页面边距 / 栏间距 | 导航与经典布局（Canonical Layouts） |
|---|---|---|---|---|---|
| **Compact** | `< 600px` | 竖屏手机 | 4 栏 | `16px` / `16px` | 底部导航栏（Navigation Bar）；单列堆叠 |
| **Medium** | `600px – 839px` | 竖屏平板 / 折叠屏 | 8 栏 | `24px` / `24px` | 左侧窄导航轨（Navigation Rail）；单/双列 |
| **Expanded** | `840px – 1199px` | 横屏平板 / 小屏桌面 | 12 栏 | `24px` / `24px` | Navigation Rail 或可折叠 Drawer；List-Detail 双栏 |
| **Large** | `1200px – 1599px` | 标准桌面 | 12 栏 | `24px–32px` / `24px` | 常驻导航抽屉；主内容 + Supporting Pane |
| **Extra-large** | `≥ 1600px` | 超宽屏桌面 | 12 栏（居中限宽） | 内容最大宽度 `1280px–1440px` | 居中定宽或三栏工作区，避免超长行宽 |

- **表面层级（Tonal Elevation）**：
  - 优先通过 **5 阶表面明度差**（`surface-container-lowest` → `low` → `default` → `high` → `highest`）区分卡片、弹窗与底板，减少脏黑重阴影。
- **交互状态层（State Layers）**：
  - 统一的交互反馈透明度：`hover +8%`、`focus +10%`、`pressed +10%`、`dragged +16%`。
- **圆角刻度（Shape Scale）**：`0px (none)`、`4px (xs)`、`8px (sm)`、`12px (md)`、`16px (lg)`、`28px (xl)`、`9999px (full)`。

### 3. Microsoft — Fluent 2 Design System

- **官方文档**：https://fluent2.microsoft.design/layout
- **严格 4px 空间网格**：
  - 全站空间步进全部落在 `4px` 倍数上，核心语义刻度：
    - `XXS = 2px`（极紧凑描边补偿）
    - `XS = 4px`（图标与标签内距）
    - `SNudge = 6px`（极少数紧凑表单微调）
    - `S = 8px`（同组控件间距、小芯片间距）
    - `MNudge = 10px`（极少用，优先 `8px/12px`）
    - `M = 12px`（控件组内距、工具栏分组）
    - `L = 16px`（卡片内边距、常规区块间隔）
    - `XL = 20px`、`XXL = 24px`（面板内边距、大分组间距）、`XXXL = 32px`（页面大段分隔）
- **Stroke-First 层级与材质**：
  - 表面先用极细 `1px` 低对比度描边界定边界，再按层级叠加克制阴影（`shadow2` 静默卡片、`shadow4` 悬停/工具栏、`shadow8` 下拉菜单、`shadow16` 弹窗抽屉）。
- **无障碍焦点与键盘效率**：
  - 所有交互控件必须有清晰可见的 `:focus-visible` 双环外框（`2px solid` 高对比主色 + `2px` 偏移），支持完整 Tab / 方向键导航。

### 4. IBM — Carbon Design System

- **官方文档**：https://carbondesignsystem.com/elements/spacing/overview/
- **高精度间距刻度（2px – 64px+）**：

| Token | 像素值 | `rem` | 典型用途 |
|---|---|---|---|
| `spacing-01` | `2px` | `0.125rem` | 极细内距、徽章微调 |
| `spacing-02` | `4px` | `0.25rem` | 紧凑图标与文字、表格单元格内微距 |
| `spacing-03` | `8px` | `0.5rem` | 同组控件间距、表单 label 与输入框间距 |
| `spacing-04` | `12px` | `0.75rem` | 紧凑卡片内距、次级元素间隔 |
| `spacing-05` | `16px` | `1rem` | 标准组件内边距、表单字段间隔、栅格 gutter |
| `spacing-06` | `24px` | `1.5rem` | 卡片组间距、面板区块间距 |
| `spacing-07` | `32px` | `2rem` | 独立大区块间隔、页面顶栏下留白 |
| `spacing-08` | `40px` | `2.5rem` | 大模块呼吸空间 |
| `spacing-09` | `48px` | `3rem` | 页头区域与主内容大分隔 |
| `spacing-10` | `64px` | `4rem` | 顶层布局大留白 / 展示页段落间距 |

- **2x Grid 断点**：`sm 320px`（4 栏）、`md 672px`（8 栏）、`lg 1056px`（16 栏）、`xlg 1312px`（16 栏）、`max 1584px`（16 栏）。
- **企业级信息密度**：
  - 区分 **Productive**（后台/表格/工具：字号克制 `12/14/16/20px`，高信息密度）与 **Expressive**（着陆页/说明页：更大字号对比）。
  - 数据表格支持密度档位：Compact `24px` / Short `32px` / Medium `40px` / Tall `48px`；数字列强制右对齐 + `tabular-nums`。

### 5. Atlassian — Design System

- **官方文档**：https://atlassian.design/foundations/spacing
- **全局 `8px` 基准与 `space.*` 语义刻度**：
  - `space.025 (2px)`、`space.050 (4px)`、`space.075 (6px)`、`space.100 (8px)`、`space.150 (12px)`、`space.200 (16px)`、`space.250 (20px)`、`space.300 (24px)`、`space.400 (32px)`、`space.500 (40px)`、`space.600 (48px)`、`space.800 (64px)`。
- **核心架构铁律：间距归属容器，不归属子组件**：
  - 业务组件（按钮、输入框、标签、卡片）本身**不带外部 `margin`**；所有同级排列间距必须由外层布局原语（`Stack` 纵向 `flex-col + gap`、`Inline` 横向 `flex-row + gap`、`Grid` 网格 `gap`）统一管理。
  - 这条规则保证几十个页面拼装同一批组件时，绝对不会出现「外边距塌陷」或「局部偏挤」。
- **复杂多页一致壳层**：
  - 固定 Top Bar（`48px–56px`）+ 可折叠 Left Sidebar（`240px–264px` 展开 / `56px–64px` 折叠）+ 统一 Page Header（面包屑 + H1 标题 + 右侧唯一主操作区）。

### 6. Ant Design

- **官方文档**：https://ant.design/docs/spec/layout
- **24 栏经典响应式栅格**：

| 断点 | 屏幕宽度 | 典型用途 |
|---|---|---|
| `xs` | `< 576px` | 手机单列（单卡占 24 栏） |
| `sm` | `≥ 576px` | 大屏手机 / 小平板（2 列即各 12 栏） |
| `md` | `≥ 768px` | 平板（2–3 列） |
| `lg` | `≥ 992px` | 小桌面 / 侧栏展开（3–4 列） |
| `xl` | `≥ 1200px` | 标准桌面后台（4 列 KPI 即各 6 栏；主副区 16 + 8 或 18 + 6） |
| `xxl` | `≥ 1600px` | 宽屏数据看板（更宽图表与表格列展示） |

- **8n 栅格水槽与组件阶梯**：
  - 栏间距（Gutter）固定取 `8n`：`8px`（高密看板）、`16px`（标准后台默认）、`24px`（舒展卡片流）。
  - 控件三档统一高度：`sm = 24px`、`md = 32px`（表单/按钮默认）、`lg = 40px`（登录/主搜索栏），确保同行内的输入框、下拉框、日期选择器与按钮**绝对水平等高**。
  - 三层 Token 体系：**Seed Token**（品牌主色、基准圆角、基准字号）→ **Map Token**（梯度派生色与状态色）→ **Alias Token**（语义化 `colorText`、`colorBgContainer`、`colorBorderSecondary`）。

---

## 三、快速选型决策树

1. **主要目标是品牌表达、阅读体验、转化或移动端体验？** → 选 **S1 (`consumer`)**：Apple HIG + Material Design 3。
2. **页面充斥数据表、多条件筛选、统计卡片、CRUD 抽屉或监控图表？** → 选 **S2 (`saas`)**：IBM Carbon + Ant Design。
3. **用户每天在里面高频编辑、切换多项目/多视图/多面板协同作业？** → 选 **S3 (`workspace`)**：Microsoft Fluent 2 + Atlassian Design System。
4. **混合型产品（例如官网 + SaaS 控制台同仓）**：在 `DESIGN.md` 中明确划定路由边界（如 `/marketing/*` 走 S1 Expressive 排版，`/app/*` 走 S2/S3 Productive 密度），但共享同一套品牌色 Seed Token 与字体家族。
