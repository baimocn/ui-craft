# Design Tokens、`DESIGN.md` 规范与零魔法数字纪律

所有视觉一致性问题的根源，都是「规则只活在对话里，没写进代码和项目文档里」。本卷定义项目级 `DESIGN.md` 单一真相源、双主题 Token 架构、几何对齐公式和零魔法数字工程纪律。

---

## 一、项目根目录 `DESIGN.md` 必备章节清单

新建或重构前端项目时，根目录 `DESIGN.md` 必须包含以下 **7 个结构化章节**（可用 `scripts/scaffold_design_md.py` 自动生成初版后按项目定制，并由 `scripts/check_design.py` 校验完整性）：

1. **Design System & Preset（设计体系与权责锁定）**：明确选用的预设（`consumer` / `saas` / `workspace`）、主辅大厂规范分工、技术栈及禁止混用的冲突风格。
2. **Color & Surface Tokens（语义色彩与明暗双模）**：Canvas / Surface / Elevated Surface / Text Primary·Secondary·Muted / Border Subtle·Strong / Brand Accent / Semantic Status（Success·Warning·Danger·Info）完整色值与 WCAG 对比度基线。
3. **Typography Scale（字体栈与字号阶梯）**：Display / Heading / Body / Caption / Code 字体族、字号、行高、字重、字距，以及数字 `tabular-nums` 约定。
4. **Spacing & Grid System（间距刻度与响应式断点）**：唯一允许使用的间距刻度表、栅格列数、断点、容器最大宽度、页面边距与 `gap` 归属铁律。
5. **Radius, Border & Elevation（圆角梯度、描边与层级）**：允许的圆角梯度（含同心圆角公式）、描边粗细与阴影/表面阶梯。
6. **Component Sizing & Motion Budget（控件尺寸与动效预算）**：按钮/输入框标准高度、触控热区下限、已选用的开源动效库清单、标准缓动曲线与时长上限、`prefers-reduced-motion` 兜底策略。
7. **Visual QA Gates（渲染验收基线）**：本地预览地址、三档必测视口宽度、静态门禁命令及发布前检查项。

---

## 二、标准 CSS Design Tokens 骨架（兼容原生 CSS / React / Vue / Tailwind）

将所有原始色值、间距、圆角和动效集中收口到单一 `design-tokens.css`（或 Tailwind v4 `@theme`），业务组件只消费语义变量：

```css
:root {
  /* 1. Semantic Surfaces & Text (Light Default) */
  --bg-canvas: #fafaf9;
  --bg-surface: #ffffff;
  --bg-surface-subtle: #f4f4f5;
  --bg-surface-elevated: #ffffff;

  --text-primary: #18181b;
  --text-secondary: #52525b;
  --text-muted: #71717a;

  --border-subtle: rgba(24, 24, 27, 0.08);
  --border-strong: rgba(24, 24, 27, 0.16);

  /* 2. Brand & Status (Single Disciplined Accent) */
  --brand-accent: #0f62fe;
  --brand-accent-hover: #0353e9;
  --brand-accent-soft: rgba(15, 98, 254, 0.10);
  --brand-on-accent: #ffffff;

  --status-success: #198038;
  --status-warning: #b28600;
  --status-danger: #da1e28;

  /* 3. Spacing Scale (Strict 4px/8px Grid) */
  --space-1: 4px;
  --space-2: 8px;
  --space-3: 12px;
  --space-4: 16px;
  --space-5: 20px;
  --space-6: 24px;
  --space-8: 32px;
  --space-10: 40px;
  --space-12: 48px;
  --space-16: 64px;

  /* 4. Shape / Radius */
  --radius-sm: 4px;
  --radius-md: 8px;
  --radius-lg: 12px;
  --radius-xl: 16px;
  --radius-pill: 9999px;

  /* 5. Typography */
  --font-sans: "Inter", "PingFang SC", "Hiragino Sans GB", "Noto Sans SC", system-ui, sans-serif;
  --font-mono: "JetBrains Mono", ui-monospace, SFMono-Regular, Menlo, monospace;

  /* 6. Elevation & Motion */
  --shadow-sm: 0 1px 2px rgba(24, 24, 27, 0.05);
  --shadow-md: 0 6px 18px rgba(24, 24, 27, 0.08);
  --ease-standard: cubic-bezier(0.22, 1, 0.36, 1);
  --ease-exit: cubic-bezier(0.4, 0, 1, 1);
  --duration-fast: 150ms;
  --duration-normal: 240ms;
}

[data-theme="dark"] {
  --bg-canvas: #0f1115;
  --bg-surface: #161922;
  --bg-surface-subtle: #1e222e;
  --bg-surface-elevated: #232836;

  --text-primary: #f4f4f5;
  --text-secondary: #a1a1aa;
  --text-muted: #71717a;

  --border-subtle: rgba(255, 255, 255, 0.08);
  --border-strong: rgba(255, 255, 255, 0.16);
  --shadow-sm: 0 1px 2px rgba(0, 0, 0, 0.35);
  --shadow-md: 0 10px 28px rgba(0, 0, 0, 0.45);
}

@media (prefers-reduced-motion: reduce) {
  *, *::before, *::after {
    animation-duration: 0.01ms !important;
    animation-iteration-count: 1 !important;
    transition-duration: 0.01ms !important;
    scroll-behavior: auto !important;
  }
}
```

### Tailwind CSS 映射铁律

- **Tailwind v4**：直接在 `globals.css` 用 `@theme { --color-canvas: var(--bg-canvas); ... }` 绑定语义变量，组件仅写 `bg-canvas text-primary border-subtle p-4 gap-3 rounded-lg`。
- **禁止任意值方括号泛滥**：绝不写 `p-[13px]`、`gap-[17px]`、`text-[15px]`、`rounded-[7px]`、`bg-[#3b4252]`；仅在极少数结构性尺寸（如侧栏锁定宽度 `w-[260px]`）且已在 `DESIGN.md` 声明时允许使用。

---

## 三、组件对齐与几何精修四条铁律

1. **间距归属父容器（Atlassian Layout Ownership）**：
   - 使用 `display: flex; gap: var(--space-*)` 或 CSS Grid `gap` 组织同级元素；禁止在通用按钮、卡片、输入框内部写死 `margin-top` / `margin-bottom`。
2. **同行控件绝对等高与基线对齐**：
   - 工具栏与筛选条中，输入框、下拉选择、日期控件、操作按钮统一取同一高度档位（后台常用 `32px` 或 `36px`，消费级/移动端 `40px` 或 `44px`），使用 `align-items: center`。
   - 按钮水平内边距与垂直内边距保持约 `1.5:1` 至 `2:1`（如 `8px 16px`、`10px 20px`），图标与文字间距固定 `6px–8px`，图标尺寸略小于行高（`16px` 图标配 `14px` 文字）。
3. **同心圆角（Concentric Border Radius）**：
   - 卡片包裹内部按钮/图片/子面板时，满足 `外圆角 = 内圆角 + 内边距`（若内边距过大导致外圆角超过体系上限，则保持外圆角 ≥ 内圆角且差值平滑，绝不出现「内圆角比外圆角还圆」）。
4. **数字与表格精修**：
   - 凡涉及统计指标、价格、百分比、进度、时间戳、表格数值列，一律加 `font-variant-numeric: tabular-nums;`，杜绝数字变化时整行抖动。
   - 表格文本列左对齐、数值列右对齐、表头对齐方向与数据列保持一致。
