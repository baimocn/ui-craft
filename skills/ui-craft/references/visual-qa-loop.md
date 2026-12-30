# 真机浏览器多视口渲染截图与视觉验收闭环

代码能编译、静态门禁全绿，并不代表界面真机呈现合格。溢出、折行错位、暗黑模式字看不清、移动端按钮挤在一起，**只有真实渲染截图 + DOM 几何测量才能抓全**。

---

## 一、三档必测视口矩阵

每次新建页面或完成关键布局改动后，必须启动本地预览并在真实浏览器中核验以下视口：

| 档位 | 视口尺寸 | 对应设备与重点核查项 |
|---|---|---|
| **Desktop（桌面主视口）** | `1440 × 900` | 首屏焦点是否清晰、栅格是否居中限宽不散架、顶栏/侧栏是否对齐、数据表格列宽是否合理 |
| **Tablet（平板过渡视口）** | `834 × 1194`（或 `768 × 1024`） | 导航栏是否平滑切为 Rail 或 Drawer、多列卡片是否正确降为 2 列、筛选条折行是否整齐 |
| **Mobile（移动窄屏视口）** | `390 × 844` | **零横向滚动条**、文字无裁切溢出、按钮与图标触控热区 `≥ 44 × 44px`、底部/顶部留白呼吸感 |
| **Dark Mode（若支持）** | `1440 × 900` 暗色态 | 切换暗色后是否残留白底硬编码卡片、浅色描边是否清晰、文字与占位符对比度达标 |

---

## 二、DOM 几何客观探针（在浏览器控制台或自动化脚本中直接执行）

打开预览页后，先在每个视口运行以下一次性只读 JS 探针，把肉眼容易漏掉的几何硬伤全部量化打出来：

```javascript
(() => {
  const vw = window.innerWidth;
  const docOverflow = document.documentElement.scrollWidth - vw;
  const overflowingEls = [];
  const brokenImages = [];
  const smallTargets = [];

  for (const el of document.querySelectorAll("body *")) {
    const style = getComputedStyle(el);
    if (style.display === "none" || style.visibility === "hidden" || style.opacity === "0") continue;
    const rect = el.getBoundingClientRect();
    if (rect.width === 0 || rect.height === 0) continue;

    if (rect.right > vw + 2) {
      overflowingEls.push({
        tag: el.tagName.toLowerCase(),
        cls: String(el.className || "").slice(0, 60),
        right: Math.round(rect.right),
        overflowPx: Math.round(rect.right - vw),
      });
    }

    if (vw <= 480 && el.matches("a, button, input, select, [role='button']")) {
      if (rect.width < 40 || rect.height < 40) {
        smallTargets.push({
          tag: el.tagName.toLowerCase(),
          text: (el.textContent || "").trim().slice(0, 24),
          w: Math.round(rect.width),
          h: Math.round(rect.height),
        });
      }
    }
  }

  for (const img of document.querySelectorAll("img")) {
    if (!img.complete || img.naturalWidth === 0) {
      brokenImages.push(img.getAttribute("src") || "(empty src)");
    }
  }

  return {
    viewport: `${vw}x${window.innerHeight}`,
    docHorizontalOverflowPx: docOverflow,
    overflowCount: overflowingEls.length,
    overflowSamples: overflowingEls.slice(0, 5),
    brokenImages,
    mobileSmallTargetsCount: smallTargets.length,
    mobileSmallTargetSamples: smallTargets.slice(0, 5),
  };
})();
```

---

## 三、截图视觉走查 6 项打分卡

对三档视口截图逐张审查（优先使用本机已挂载的 `ego-browser` / `agent-browser` / Playwright 或内置浏览器子代理完成打开、切视口、截图与探针执行）：

1. **对齐与几何（Alignment）**：同行控件是否绝对等高？图标与文字是否视觉居中？内外圆角是否同心？
2. **留白与呼吸（Spacing & Rhythm）**：页面边距、卡片内边距与区块间隔是否严格遵循 `DESIGN.md` 刻度？有无局部挤成一团或莫名大块空白？
3. **视觉层级（Hierarchy）**：扫视 2 秒内能否立刻看清「这是什么、重点在哪、第一步点哪里」？是否只有一个 Primary CTA？
4. **排版与可读性（Typography）**：标题有无孤字折行？正文行宽与行高是否舒适？数字列是否等宽对齐？
5. **交互态完整性（States）**：按钮 Hover / Active / Disabled、输入框 Focus Ring、空态（Empty State）、加载骨架屏（Skeleton）与错误提示是否完备？
6. **移动端适配（Responsive）**：窄屏下无横向溢屏、无表格撑爆容器、导航与操作栏折叠顺手。

---

## 四、自动修正闭环纪律

- **发现问题就地修完再重截**：凡 DOM 探针报错（如横向溢出 `> 0px`、破图、控制台错误）或截图存在明显错位/拥挤/对比度不足，**禁止只口头提醒用户**，必须直接定位样式与组件代码修正，刷新页面重新截图复验，直至三档视口全部干净通过再交付。
- **诚实说明边界**：若当前任务是纯静态组件片段或环境无可用浏览器/本地服务，则显式说明已完成 `check_design.py` 静态门禁，并列出留待用户在浏览器中核验的具体视口与交互点，绝不编造未执行过的截图结果。
