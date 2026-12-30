# 八大开源 UI 动效库选型指南与本地内嵌套件（`motion-kit`）手册

好动效的核心不是「炫技转圈」，而是**解释空间关系、消除状态跳变、提供物理触感**。本卷基于对 8 个上游开源仓库的源码与协议审计，将可合法内嵌的高价值核心源码精简沉淀到本地 `assets/motion-kit/`（从 ~706 MB 原始仓库裁剪至 ~240 KB），并给出按需植入命令、调优参数与非 React 降级方案。

---

## 零、本地已内嵌模块清单与开源协议合规矩阵

使用 `scripts/install_motion_kit.py` 可直接将所需模块拷入目标项目（默认落盘至 `src/components/motion-kit/`）：

| 本地模块名 | 对应上游仓库 | 内嵌方式 | 协议 | 目标项目按需依赖 | 包含核心资产 |
|---|---|---|---|---|---|
| `bezier-easing` | `gre/bezier-easing` | **完整内嵌上游源码** | MIT | 无（零依赖） | `index.js`、`index.d.ts`、`presets.ts`（四套黄金曲线） |
| `liquid-glass` | `rdev/liquid-glass-react` | **完整内嵌上游源码** | MIT | `react` | `index.tsx`、`shader-utils.ts`、`utils.ts` |
| `number-flow` | `barvian/number-flow` | **完整内嵌核心 + React 源码** | MIT | `react`, `esm-env`（或 `npm i @number-flow/react`） | `core/*`、`react/*` |
| `magic-ui` | `magicuidesign/magicui` | **精选内嵌 7 个克制组件** | MIT | `motion`, `clsx`, `tailwind-merge` | `animated-circular-progress-bar`、`scroll-progress`、`blur-fade`、`border-beam`、`dock`、`dot-pattern`、`number-ticker` |
| `motion-primitives` | `motiondivision/motion` | **MIT 即插即用原语** | MIT | `motion` | `springs.ts`、`AdaptiveShell.tsx`、`SpringTabs.tsx` |
| `dnd-sortable` | `clauderic/dnd-kit` | **MIT 即插即用原语** | MIT | `@dnd-kit/core`, `@dnd-kit/sortable`, `@dnd-kit/utilities` | `SortableList.tsx`（含 6px 防误触 + 键盘传感器 + DragOverlay） |
| `micro-interactions` | 对应 `animate-ui` / `react-bits` 场景 | **原创 MIT 洁净室实现** | MIT | `motion` | `SpringSwitch.tsx`、`AsyncActionButton.tsx`、`CopyButton.tsx`、`StaggerHeading.tsx` |

> **开源协议合规说明**：经实仓审查，`imskyleen/animate-ui` 与 `DavidHDev/react-bits` 采用 **MIT + Commons Clause**，明确禁止将原组件打包再分发于公开模板包中；因此本 Skill 严格不复制其源码，改由 `micro-interactions/` 提供零侵权的原创 MIT 等价组件。若用户希望在**最终自有应用**中直装官方原版，可直接执行下方对应的官方 CLI（Commons Clause 允许在终端应用中免费商用）。

---

## 一、快速选型决策矩阵

| 交互诉求 | 推荐开源库 | 安装方式 | 最佳落点 | 严禁滥用场景 |
|---|---|---|---|---|
| **1. 液态玻璃折射材质** | `liquid-glass-react` | `npm i liquid-glass-react` | 悬浮导航栏、Dock、品牌焦点胶囊/浮层控件 | 严禁铺满长正文背景或重叠多层造成 GPU 掉帧与文字难读 |
| **2. 弹簧物理与共享布局** | `motion` | `npm i motion` | 侧栏/面板改宽相邻元素平滑让位、Tab 指示条 `layoutId`、列表增删 | 严禁给页面每个静态 `<div>` 都套 `motion.div` |
| **3. 数字逐位滚动切换** | `@number-flow/react` | `npm i @number-flow/react` | 进度环百分比、KPI 卡片、价格切换、实时计数器 | 严禁用于静态不变的普通编号/日期 |
| **4. 拖拽排序与平滑让位** | `@dnd-kit/core` + `@dnd-kit/sortable` | `npm i @dnd-kit/core @dnd-kit/sortable @dnd-kit/utilities` | 看板列、待办清单、自定义模块重排 | 严禁缺少键盘传感器（`KeyboardSensor`）导致无障碍失效 |
| **5. 开关/按钮回弹与态变** | `@animate-ui/react` | `npm i @animate-ui/react` | Switch 回弹、提交按钮（idle→loading→done）、Radix/Base UI 手风琴与弹窗 | 严禁改动既有无障碍语义或破坏图标几何居中 |
| **6. 标题逐字入场与低速底图** | `react-bits` | `npx shadcn@latest add ...` / `npx jsrepo add ...` | Hero 主标题入场、低速低对比动态背景纹理 | 严禁高饱和高速动态背景抢夺文字注意力，禁止正文逐字出场 |
| **7. 高频微交互现成组件** | `magic-ui` | `npx shadcn@latest add ...` | 复制按钮态变反馈、平滑进度条、优雅徽章/边框高光 | 严禁一屏塞满 5 种以上炫光特效变成「特效展厅」 |
| **8. 精确贝塞尔缓动控制** | `bezier-easing` | `npm i bezier-easing` | 自定义 JS/Canvas/Scroll 驱动动画或精准校准 CSS 曲线 | 严禁使用呆板 `linear`（旋转加载图标除外）或拖沓超长曲线 |

---

## 二、八大开源库核心用法与调优要点

### 1. Liquid Glass React — 液态玻璃折射
- **仓库**：https://github.com/rdev/liquid-glass-react
- **亮点**：透镜边缘对底层文字与色彩产生真实折射弯折，瞬间拉出 Apple 液态玻璃质感。
- **典型代码**：
```tsx
import LiquidGlass from "liquid-glass-react";

export function FloatingDock({ containerRef }: { containerRef: React.RefObject<HTMLDivElement | null> }) {
  return (
    <LiquidGlass
      displacementScale={56}
      blurAmount={0.12}
      saturation={125}
      aberrationIntensity={1.5}
      elasticity={0.28}
      cornerRadius={28}
      padding="8px 16px"
      mouseContainer={containerRef}
    >
      <nav aria-label="Primary actions" className="flex items-center gap-3">
        {/* 图标与文字保持高对比度 */}
      </nav>
    </LiquidGlass>
  );
}
```
- **调优建议**：`aberrationIntensity` 控制在 `1–2` 避免彩边刺眼；内部前景文字务必保持 WCAG AA 对比度；在低端移动设备或 `prefers-reduced-motion` 下优雅回退到标准 `backdrop-filter: blur(16px)` + 半透明底色。

### 2. Motion — 弹簧物理与共享布局（原 Framer Motion）
- **仓库**：https://github.com/motiondivision/motion
- **亮点**：`layout` / `layoutId` 自动执行 FLIP 计算，面板变宽、折叠侧栏或切换 Tab 时相邻元素丝滑让位，彻底告别生硬跳变。
- **典型代码**：
```tsx
import { LayoutGroup, motion } from "motion/react";

const SPRING_SNAPPY = { type: "spring" as const, stiffness: 420, damping: 32, mass: 0.8 };

export function AdaptivePanel({ expanded }: { expanded: boolean }) {
  return (
    <LayoutGroup>
      <div className="flex gap-4">
        <motion.aside layout transition={SPRING_SNAPPY} className={expanded ? "w-64" : "w-16"}>
          {/* 侧栏内容 */}
        </motion.aside>
        <motion.main layout transition={SPRING_SNAPPY} className="flex-1 min-w-0">
          {/* 相邻主面板随动平滑让位 */}
        </motion.main>
      </div>
    </LayoutGroup>
  );
}
```
- **调优建议**：常规 UI 弹簧推荐 `stiffness: 380–450, damping: 30–36`（干脆不乱晃）；给外层包 `<MotionConfig reducedMotion="user">` 一键响应系统减弱动态效果。

### 3. NumberFlow — 逐位数字滚动与对齐
- **仓库**：https://github.com/barvian/number-flow
- **亮点**：零外部依赖、原生集成 `Intl.NumberFormat`，进度环百分比或 KPI 数字变化时仅变动的数位滚动，百分号与货币符号稳稳对齐不抖动。
- **典型代码**：
```tsx
import NumberFlow from "@number-flow/react";

export function ProgressMetric({ ratio }: { ratio: number }) {
  return (
    <span className="font-semibold tabular-nums">
      <NumberFlow
        value={ratio}
        format={{ style: "percent", maximumFractionDigits: 1 }}
        trend={0}
        respectMotionPreference
      />
    </span>
  );
}
```

### 4. dnd kit — 无障碍拖拽排序
- **仓库**：https://github.com/clauderic/dnd-kit
- **亮点**：拖起卡片时相邻项实时预让位，松手平滑落位；轻量、无 DOM 劫持且原生支持键盘与屏幕阅读器。
- **工程要点**：
  - 始终同时挂载 `PointerSensor`（设 `activationConstraint: { distance: 6 }` 防误触点击）与 `KeyboardSensor`。
  - 配合 `<DragOverlay>` 渲染被拖拽浮层卡片（微抬升 `scale(1.02)` + 阴影升级），原位置保留柔和虚线占位槽。

### 5. Animate UI — 开关回弹与等待→完成态按钮
- **仓库**：https://github.com/imskyleen/animate-ui
- **亮点**：为 Radix UI / Base UI / React Aria 无样式原语提供开箱即用的物理回弹与微交互封装，替换 import 路径即可生效，保留完整无障碍能力与几何图标居中。
- **典型落点**：设置页 Switch 回弹开关、提交按钮（默认态 → 转圈加载态 → 勾选完成态平滑变形）、手风琴与 Dialog 弹簧展开。

### 6. React Bits — 标题逐字入场与低速动态底图
- **仓库**：https://github.com/DavidHDev/react-bits
- **亮点**：支持通过 Shadcn / JSRepo 按单组件精细引入（不打包整库）。
- **克制用法**：
  - 仅对 Hero 主标题使用 `SplitText` / `BlurText`（总入场时长控制在 `≤ 600ms`，字间隔 `delay` 控制在 `25ms–45ms`，避免用户干等）。
  - 动态背景（如极低速流动网格/光斑）透明度压低至 `0.06–0.14`，确保前景文字清晰度零折损。

### 7. Magic UI — 高频微交互即用组件
- **仓库**：https://github.com/magicuidesign/magic-ui
- **亮点**：复制按钮（点击图标切换对勾 + 柔和缩放）、平滑进度条、优雅数字/徽章组件，按需拷贝源码进项目即可深度定制 Token。
- **克制用法**：优先取实用交互组件（Copy Button、Animated Progress、Smooth Scroll Indicator），谨慎使用发光描边（BorderBeam）且同一首屏最多 1 处焦点。

### 8. Bézier Easing — 精确缓动曲线引擎
- **仓库**：https://github.com/gre/bezier-easing
- **亮点**：用 4 个控制点坐标 `(x1, y1, x2, y2)` 精确控制自定义动画起步加速度与收尾减速手感，同时直接对应 CSS `cubic-bezier(...)`。
- **四套黄金缓动曲线基线**：

| 动效意图 | 贝塞尔曲线 | 推荐时长 | 体感特征 |
|---|---|---|---|
| **标准位移 / 布局切换** | `cubic-bezier(0.22, 1, 0.36, 1)` | `220ms–300ms` | 起步果断，末段柔和刹停（Expo Out 质感） |
| **元素入场（Enter）** | `cubic-bezier(0.16, 1, 0.3, 1)` | `200ms–280ms` | 轻盈进入、毫不拖泥带水 |
| **元素退场（Exit）** | `cubic-bezier(0.4, 0, 1, 1)` | `140ms–180ms` | 干脆加速收走，不阻碍下一步操作 |
| **微交互点击 / 开关** | `cubic-bezier(0.34, 1.56, 0.64, 1)` | `160ms–220ms` | 轻微过冲回弹（仅用于小控件，禁用于大面板） |

---

## 三、非 React 技术栈（Vue / Svelte / 原生 HTML+CSS）等价降级映射

当项目不是 React 栈时，绝不强行引入 React 依赖，而是直接落实同等质感与物理规律：
- **布局与弹簧**：Vue 使用 `motion-v` 或 CSS `View Transitions API` + `@starting-style`；原生使用 Web Animations API (`element.animate`) 配合上述 4 套黄金 `cubic-bezier`。
- **数字滚动**：原生/Vue 使用 `@number-flow/vue` 或 `number-flow` Web Component（`@number-flow/core`）。
- **拖拽排序**：使用 `SortableJS` / `@formkit/drag-and-drop` + CSS transform 过渡与键盘操作支持。
- **玻璃材质**：使用分层 `backdrop-filter: blur(16px) saturate(140%)` + `1px` 内高光描边 `inset 0 1px 0 rgba(255,255,255,0.28)`。

---

## 四、动效性能与无障碍三条硬门槛

1. **只动 GPU 合成层**：优先动画化 `transform`、`opacity`、`clip-path`；严禁动画化 `width`、`height`、`top`、`left`、`margin`（除非由 Motion FLIP `layout` 自动转译为 transform）。
2. **每屏动效预算封顶**：单个视口内最多 **2–3 处**有信息意义的动效，避免全屏元素同时乱飞。
3. **强制响应 `prefers-reduced-motion`**：所有 CSS 过渡/关键帧与 JS 动效库都必须检测并降级为瞬时切换或轻微透明度淡入。
