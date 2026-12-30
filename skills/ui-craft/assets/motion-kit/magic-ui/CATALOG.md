# Magic UI 全量内嵌组件索引（80 个纯 MIT 组件）

本目录完整内嵌 [`magicuidesign/magicui`](https://github.com/magicuidesign/magicui) 全部 80 个纯 MIT 生产组件（不含 demo 与测试文件）。
使用时**严禁整包一股脑全拷**——请按功能查表，用 `install_motion_kit.py --modules magic-ui --components <slug1,slug2>` 精准植入所需组件，并严守《反 AI 模板味美学准则》控制同屏特效数量。

## 1. 布局、导航与数据展示 (Layout & Display)（16）

| 组件名 (`--components`) | 文件 | 外部 npm 依赖 |
|---|---|---|
| `bento-grid` | `bento-grid.tsx` | `@radix-ui/react-icons` |
| `marquee` | `marquee.tsx` | 仅 React / Tailwind |
| `animated-list` | `animated-list.tsx` | `motion` |
| `dock` | `dock.tsx` | `class-variance-authority`, `motion` |
| `file-tree` | `file-tree.tsx` | `@radix-ui/react-accordion`, `lucide-react` |
| `terminal` | `terminal.tsx` | `motion` |
| `code-comparison` | `code-comparison.tsx` | `@shikijs/transformers`, `lucide-react` |
| `avatar-circles` | `avatar-circles.tsx` | 仅 React / Tailwind |
| `orbiting-circles` | `orbiting-circles.tsx` | 仅 React / Tailwind |
| `progressive-blur` | `progressive-blur.tsx` | 仅 React / Tailwind |
| `animated-circular-progress-bar` | `animated-circular-progress-bar.tsx` | 仅 React / Tailwind |
| `scroll-progress` | `scroll-progress.tsx` | `motion` |
| `number-ticker` | `number-ticker.tsx` | `motion` |
| `animated-beam` | `animated-beam.tsx` | `motion` |
| `tweet-card` | `tweet-card.tsx` | 仅 React / Tailwind |
| `client-tweet-card` | `client-tweet-card.tsx` | 仅 React / Tailwind |

## 2. 按钮与微交互控件 (Buttons & Controls)（10）

| 组件名 (`--components`) | 文件 | 外部 npm 依赖 |
|---|---|---|
| `animated-theme-toggler` | `animated-theme-toggler.tsx` | `lucide-react` |
| `interactive-hover-button` | `interactive-hover-button.tsx` | `lucide-react` |
| `shimmer-button` | `shimmer-button.tsx` | 仅 React / Tailwind |
| `shiny-button` | `shiny-button.tsx` | `motion` |
| `pulsating-button` | `pulsating-button.tsx` | 仅 React / Tailwind |
| `rainbow-button` | `rainbow-button.tsx` | `@radix-ui/react-slot`, `class-variance-authority` |
| `ripple-button` | `ripple-button.tsx` | 仅 React / Tailwind |
| `ripple-button-shader` | `ripple-button-shader.tsx` | 仅 React / Tailwind |
| `cool-mode` | `cool-mode.tsx` | 仅 React / Tailwind |
| `confetti` | `confetti.tsx` | `canvas-confetti` |

## 3. 文本与标题动效 (Text & Typography)（20）

| 组件名 (`--components`) | 文件 | 外部 npm 依赖 |
|---|---|---|
| `blur-fade` | `blur-fade.tsx` | `motion` |
| `text-animate` | `text-animate.tsx` | `motion` |
| `text-reveal` | `text-reveal.tsx` | `motion` |
| `text-3d-flip` | `text-3d-flip.tsx` | `motion` |
| `dia-text-reveal` | `dia-text-reveal.tsx` | `motion` |
| `word-rotate` | `word-rotate.tsx` | `motion` |
| `typing-animation` | `typing-animation.tsx` | `motion` |
| `morphing-text` | `morphing-text.tsx` | 仅 React / Tailwind |
| `hyper-text` | `hyper-text.tsx` | `motion` |
| `kinetic-text` | `kinetic-text.tsx` | 仅 React / Tailwind |
| `highlighter` | `highlighter.tsx` | `motion`, `rough-notation` |
| `line-shadow-text` | `line-shadow-text.tsx` | `motion` |
| `animated-gradient-text` | `animated-gradient-text.tsx` | 仅 React / Tailwind |
| `animated-shiny-text` | `animated-shiny-text.tsx` | 仅 React / Tailwind |
| `aurora-text` | `aurora-text.tsx` | 仅 React / Tailwind |
| `sparkles-text` | `sparkles-text.tsx` | `motion` |
| `spinning-text` | `spinning-text.tsx` | `motion` |
| `comic-text` | `comic-text.tsx` | `motion` |
| `scroll-based-velocity` | `scroll-based-velocity.tsx` | `motion` |
| `video-text` | `video-text.tsx` | 仅 React / Tailwind |

## 4. 卡片、边框与局部光效 (Cards, Borders & Focus)（9）

| 组件名 (`--components`) | 文件 | 外部 npm 依赖 |
|---|---|---|
| `magic-card` | `magic-card.tsx` | `motion` |
| `border-beam` | `border-beam.tsx` | `motion` |
| `shine-border` | `shine-border.tsx` | 仅 React / Tailwind |
| `neon-gradient-card` | `neon-gradient-card.tsx` | 仅 React / Tailwind |
| `glare-hover` | `glare-hover.tsx` | 仅 React / Tailwind |
| `backlight` | `backlight.tsx` | 仅 React / Tailwind |
| `lens` | `lens.tsx` | `motion` |
| `pointer` | `pointer.tsx` | `motion` |
| `smooth-cursor` | `smooth-cursor.tsx` | `motion` |

## 5. 背景纹理、网格与粒子 (Backgrounds & Patterns)（17）

| 组件名 (`--components`) | 文件 | 外部 npm 依赖 |
|---|---|---|
| `dot-pattern` | `dot-pattern.tsx` | `motion` |
| `grid-pattern` | `grid-pattern.tsx` | 仅 React / Tailwind |
| `animated-grid-pattern` | `animated-grid-pattern.tsx` | `motion` |
| `interactive-grid-pattern` | `interactive-grid-pattern.tsx` | 仅 React / Tailwind |
| `flickering-grid` | `flickering-grid.tsx` | 仅 React / Tailwind |
| `hexagon-pattern` | `hexagon-pattern.tsx` | 仅 React / Tailwind |
| `striped-pattern` | `striped-pattern.tsx` | 仅 React / Tailwind |
| `noise-texture` | `noise-texture.tsx` | 仅 React / Tailwind |
| `retro-grid` | `retro-grid.tsx` | 仅 React / Tailwind |
| `warp-background` | `warp-background.tsx` | `motion` |
| `light-rays` | `light-rays.tsx` | `motion` |
| `ripple` | `ripple.tsx` | 仅 React / Tailwind |
| `meteors` | `meteors.tsx` | 仅 React / Tailwind |
| `particles` | `particles.tsx` | 仅 React / Tailwind |
| `floating-3d-particles` | `floating-3d-particles.tsx` | 仅 React / Tailwind |
| `glyph-matrix` | `glyph-matrix.tsx` | 仅 React / Tailwind |
| `dither` | `dither.tsx` | 仅 React / Tailwind |

## 6. 媒体、可视化与设备样机 (Media, Viz & Mockups)（8）

| 组件名 (`--components`) | 文件 | 外部 npm 依赖 |
|---|---|---|
| `hero-video-dialog` | `hero-video-dialog.tsx` | `lucide-react`, `motion` |
| `pixel-image` | `pixel-image.tsx` | 仅 React / Tailwind |
| `globe` | `globe.tsx` | `cobe`, `motion` |
| `dotted-map` | `dotted-map.tsx` | `svg-dotted-map` |
| `icon-cloud` | `icon-cloud.tsx` | `lucide-react` |
| `iphone` | `iphone.tsx` | 仅 React / Tailwind |
| `android` | `android.tsx` | 仅 React / Tailwind |
| `safari` | `safari.tsx` | 仅 React / Tailwind |
