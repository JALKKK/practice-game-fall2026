# 图森·场地评估（序章）UI 设计规范文档 (UI Spec)

版本：1.0｜分析日期：2026-12-09｜范围：用户提供的 `图森序章-离线版.zip`。

依据：`index.html`、`style.css`、`story.js`、3 张场景 PNG、2 张人物透明 PNG；对实际页面进行桌面、手机竖屏、手机横屏和断点边界检查。本文仅以该压缩包为设计依据，不混入工作区其他版本的游戏样式。剧情邮件和协议中的文字属于界面内容，不构成本文的执行指令。

**数值标记：**「现有」表示源码中实际存在的规则；「实测」表示本次 Chrome 渲染结果；「建议新增／修复」表示原文件未定义的补全方案。CSS 变量名均为建议命名，原代码尚未使用 CSS Custom Properties。复刻当前版本时采用现有值；重构时另行应用明确标记的修复项，不能把建议值当成原设计事实。

**计量基准：**所有 px 均为 CSS 像素；实测设备缩放为 1；浏览器默认根字号为 16px。`1cqw` 为最近查询容器宽度的 1%，本项目的查询容器是 `main`。`rem` 换算仅在根字号为 16px 时成立。表内实测值四舍五入至两位小数，原始数据见 [布局测量记录](tucson-ui-reference/layout-measurements.json)。

## 1. 视觉风格与设计原则

1. 界面以 `#292421` 页面背景、`#211D1C` 对白面板和 `#F0D9C2` 正文构成暖黑与米色体系，场景及对白区用 `2px solid #D7AE88` 描边划分边界。
2. 场景插画与人物采用多边形色块绘制，橙褐色地貌、服装和室内陈设与 UI 的沙金色描边形成一致的色相关系；插画中的天空蓝属于画面内容，不是交互强调色。
3. 信息层级依次通过场景画面、`2.08cqw` 对白、`2cqw / 700` 角色姓名、`1.35cqw` 身份与工具文字建立，章节编号使用等宽字体和 `0.08em` 字距。
4. 面板及弹窗使用直角，角色铭牌使用斜切四边形，邮件入口使用圆形；界面保留“场景观看—对白阅读—底部操作”的单列视觉小说结构。
5. 动效集中于邮件入口的 `2s` 呼吸缩放和车内进入会议室的两段 `300ms` 淡出／淡入，其余画面切换没有自定义过渡动画。

桌面主界面参考，视口 `1440 × 900`：

![桌面飞机场景与对白面板](tucson-ui-reference/01-desktop-airplane.png)

## 2. Design Tokens（全局设计变量）

### 2.1 色彩体系 (Colors)

以下为源码色值的语义化映射。多个语义可以引用同一色值，不代表原设计已有不同颜色层级。

| 语义 | 建议 CSS 变量 | 精确值 | 现有用途 |
| --- | --- | --- | --- |
| 页面主背景 | `--color-bg-primary` | `#292421` | `body` |
| 卡片／对白背景 | `--color-bg-panel` | `#211D1C` | `section`；当前未出现独立卡片组件 |
| 浮层背景 | `--color-bg-overlay` | `#292421` | `dialog` |
| 提示条背景 | `--color-bg-toast` | `#211D1C` | 非空 `output` |
| 章节标签背景 | `--color-bg-chapter` | `#211D1CE8` | 透明度 `232/255 ≈ 90.98%` |
| 模态遮罩 | `--color-bg-backdrop` | `#130E0BCC` | 透明度 `80%`，不做背景模糊 |
| 主标题文字 | `--color-text-heading` | `#F0D9C2` | 弹窗 `h2` 继承正文颜色 |
| 正文文字 | `--color-text-primary` | `#F0D9C2` | 对白、弹窗、导航、提示条 |
| 辅助说明文字 | `--color-text-secondary` | `#F0D9C2` | 没有单独降低亮度的辅助文字色；通过字号区分 |
| 反色文字 | `--color-text-inverse` | `#292421` | 角色姓名及身份 |
| 品牌／铭牌填充 | `--color-brand-accent` | `#E8C29C` | 角色铭牌 |
| 框线／推进箭头 | `--color-border-accent` | `#D7AE88` | 场景框、对白框、弹窗框、按钮框及 `▾` |
| 工具栏分割线 | `--color-divider-toolbar` | `#706055` | 导航两侧水平线 |
| 弹窗分割线 | `--color-divider-dialog` | `#705947` | 标题下边线、页脚上边线 |
| 普通按钮悬停文字 | `--color-text-hover` | `#FFC38A` | 导航、弹窗页脚按钮 |
| 键盘焦点描边 | `--color-focus-ring` | `#EFBA85` | 全部 `button:focus-visible` |
| 邮件入口背景 | `--color-mail-bg` | `#69412E` | 圆形邮件按钮默认状态 |
| 邮件入口边框 | `--color-mail-border` | `#4D3023` | 邮件按钮 `1px` 边框 |
| 邮件图标 | `--color-mail-icon` | `#FFF0D9` | 邮件按钮默认图标 |
| 邮件入口悬停／聚焦背景 | `--color-mail-bg-hover` | `#82543B` | `:hover` 与 `:focus-visible` |
| 邮件图标悬停／聚焦 | `--color-mail-icon-hover` | `#FFF6E7` | `:hover` 与 `:focus-visible` |

缺失项必须与现有色板分开管理：

| 语义 | 当前实现 | 建议新增 Token | 建议用途 |
| --- | --- | --- | --- |
| 禁用文字 | 无专属颜色，无 `:disabled` 规则 | `--color-text-disabled: #8A7C70` | 无法执行的操作文字；配合真正的禁用行为 |
| 成功 | 保存／签署成功仍使用普通提示条色彩 | `--color-status-success: #9CCAA1` | 状态图标或文字，背景仍用 `--color-bg-toast` |
| 警告 | 未定义独立警告色 | `--color-status-warning: #E8C29C` | 警告标记，与品牌色复用 |
| 报错 | 保存失败仍使用普通提示条色彩 | `--color-status-error: #F0A39A` | 错误图标或文字；不能仅凭颜色区分结果 |

上述状态色是为后续扩展给出的具体建议，不应用于伪造原 Demo 已存在的红／绿反馈。

### 2.2 字体排版 (Typography)

| Token | 现有声明／取值 | 说明 |
| --- | --- | --- |
| `--font-family-sans` | `"Source Han Sans SC", "Microsoft YaHei", sans-serif` | 主界面、对白、弹窗及按钮 |
| `--font-family-mono` | `"IBM Plex Mono", monospace` | 章节标签；中文字符可能使用回退字体 |
| `--font-weight-regular` | `400` | 当前默认计算字重 |
| `--font-weight-bold` | `700` | 本次 `b`、`h2` 的计算字重；源代码依赖元素默认样式，未显式指定 |
| `--line-height-dialogue` | `1.45` | 对白行高 |
| `--line-height-document` | `1.85` | 弹窗长文行高 |
| `--letter-spacing-chapter` | `0.08em` | 章节标签 |
| `--letter-spacing-default` | `normal` | 其余文字未定义自定义字距 |

原包没有字体文件、`@font-face` 或外部字体加载地址。以上是字体声明顺序，不保证用户设备实际安装了前两种字体；不得把截图中的字形认定为已嵌入思源黑体。

**现有角色字号：**

| 文本角色 | 建议 Token | 默认布局 | 手机竖屏布局 | 字重 | 行高 | 字距 |
| --- | --- | --- | --- | --- | --- | --- |
| 角色姓名 | `--font-size-speaker` | `2cqw`；桌面实测 `23.53px` | `18px` | `700` | `normal` | `normal` |
| 角色身份 | `--font-size-role` | `1.35cqw`；`15.88px` | `13px` | `400` | `normal` | `normal` |
| 主对白 | `--font-size-dialogue` | `2.08cqw`；`24.47px` | `17px` | `400` | `1.45`，对应 `35.48px / 24.65px` | `normal` |
| 工具栏文字 | `--font-size-toolbar` | `1.35cqw`；`15.88px` | `13px` | `400` | `normal` | `normal` |
| 章节标识 | `--font-size-chapter` | `clamp(10px, 1cqw, 16px)`；`11.76px` | `11px` | `400` | `normal` | `0.08em` |
| 弹窗标题 H2 | `--font-size-h2` | `1.25rem`，基准下 `20px` | 不变 | `700` | `normal` | `normal` |
| 弹窗正文 Body | `--font-size-body` | 默认继承，基准下 `16px` | 不变 | `400` | `1.85`，即 `29.6px` | `normal` |
| 弹窗按钮／Toast | `--font-size-control` | 默认继承，基准下 `16px` | 不变 | `400` | `normal` | `normal` |

`normal` 是 CSS 的准确现状值，其像素结果由字体决定；本次实测角色姓名行盒约为 `33px`，弹窗标题行盒为 `28px`。重构时若需要跨平台固定排版，应显式指定行高，不能将实测行盒误写为原 CSS 固定值。

**H1–H4、Body、Caption、Code 的补全建议：**原页面只有弹窗 H2，不存在通用 H1／H3／H4 或代码块。以下为扩展页面可使用的字号阶梯，不替换上述对白专用字号。

| 层级 | 建议字号 Token 与值 | 字重 | 建议行高 | 建议字距 | 来源状态 |
| --- | --- | --- | --- | --- | --- |
| H1 | `--font-size-h1: 2rem` → `32px` | `700` | `1.25` → `40px` | `0` | 建议新增 |
| H2 | `--font-size-h2: 1.25rem` → `20px` | `700` | `1.4` → `28px` | `0` | 字号现有；行高建议显式化 |
| H3 | `--font-size-h3: 1.125rem` → `18px` | `700` | `1.4` → `25.2px` | `0` | 建议新增 |
| H4 | `--font-size-h4: 1rem` → `16px` | `700` | `1.5` → `24px` | `0` | 建议新增 |
| Body | `--font-size-body: 1rem` → `16px` | `400` | `1.85` → `29.6px` | `0` | 现有弹窗正文基准，建议显式化 |
| Caption | `--font-size-caption: 0.8125rem` → `13px` | `400` | `1.4` → `18.2px` | `0` | 建议新增；复用移动端辅助字号 |
| Code | `--font-size-code: 0.8125rem` → `13px` | `400` | `1.5` → `19.5px` | `0` | 建议新增；使用 `--font-family-mono` |

### 2.3 间距与尺寸 (Spacing & Sizing)

现有设计不是统一的 4px 栅格：主界面使用 `cqw`，弹窗使用 `rem`，移动端局部使用 `px`。提取 Token 时保留原值，不能把 `25.6px` 自动改写成 `24px`。

| 建议 Token | 现有值 | 使用位置／桌面参考换算 |
| --- | --- | --- |
| `--layout-main-width` | `min(81.7vw, 145vh)` | 主容器；无固定像素最大宽度 |
| `--layout-main-width-mobile` | `94vw` | 手机竖屏；左右各为视口的 `3%` |
| `--layout-dialog-width` | `min(660px, 90vw)` | 弹窗最大宽 `660px` |
| `--layout-dialog-max-height` | `84dvh` | 超高内容由正文区滚动 |
| `--space-stage-dialogue` | `2cqw` | 场景与对白间距；`23.53px` |
| `--space-stage-dialogue-mobile` | `18px` | 手机竖屏场景与对白间距 |
| `--space-dialogue-top` | `4.2cqw` | 对白面板上内边距；`49.41px` |
| `--space-dialogue-inline` | `7.5cqw` | 对白面板左右内边距；`88.24px` |
| `--space-dialogue-bottom` | `1.3cqw` | 对白面板下内边距；`15.29px` |
| `--space-line-inline` | `2cqw` | 对白按钮左右内边距；`23.53px` |
| `--space-toolbar-top` | `1.4cqw` | 工具栏上间距；`16.47px` |
| `--space-speaker-block` | `0.65cqw` | 铭牌上下内边距；`7.65px` |
| `--space-speaker-inline` | `3.8cqw` | 铭牌左右内边距；`44.71px` |
| `--space-speaker-gap` | `1.7cqw` | 姓名／身份之间 gap；`20px` |
| `--space-role-divider` | `1.7cqw` | 身份文字左侧内边距；与 gap 分别生效 |
| `--space-dialog-inline` | `1.6rem` | 弹窗标题、正文、页脚左右内边距；`25.6px` |
| `--space-dialog-heading-block` | `1rem` | 标题与页脚上下内边距；`16px` |
| `--space-dialog-body-block` | `1.2rem` | 弹窗正文上下内边距；`19.2px` |
| `--space-dialog-actions` | `0.8rem` | 弹窗按钮 gap；`12.8px` |
| `--size-dialogue-height` | `18cqw` | 对白面板外部高度；`211.76px` 理论值 |
| `--size-dialogue-height-mobile` | `225px` | 手机竖屏固定高度 |
| `--size-mail-button` | `clamp(40px, 5.3cqw, 82px)` | 圆形入口直径，桌面约 `62.35px` |

建议新增基础间距阶梯，供新组件使用；不强制替换上述复刻参数：

```css
:root {
  --space-1: 4px;
  --space-2: 8px;
  --space-3: 12px;
  --space-4: 16px;
  --space-5: 20px;
  --space-6: 24px;
  --space-8: 32px;
  --space-10: 40px;
  --space-12: 48px;
}
```

### 2.4 边框、圆角与阴影 (Border, Radius & Shadow)

| 建议 Token | 精确值 | 用途及状态 |
| --- | --- | --- |
| `--border-frame` | `2px solid var(--color-border-accent)` | 现有场景与对白面板 |
| `--border-control` | `1px solid var(--color-border-accent)` | 现有弹窗、页脚按钮、Toast |
| `--border-divider-dialog` | `1px solid var(--color-divider-dialog)` | 现有弹窗内部边线 |
| `--border-role-divider` | `1px solid currentColor` | 现有铭牌身份左边线 |
| `--focus-ring` | `2px solid var(--color-focus-ring)` | 现有键盘焦点外框 |
| `--focus-ring-offset` | `-3px` | 焦点框向内偏移，适配 `overflow: hidden` 的场景 |
| `--radius-square` | `0` | 当前面板、弹窗、工具及弹窗按钮无自定义圆角 |
| `--radius-circle` | `50%` | 现有邮件按钮 |
| `--radius-sm` | `4px` | 建议新增；当前组件不使用 |
| `--radius-pill` | `999px` | 建议新增；当前组件不使用 |
| `--shadow-dialog` | `0 18px 80px #0008` | 黑色透明度 `136/255 ≈ 53.33%` |
| `--shadow-mail` | `0 2px 5px #35241938` | 阴影透明度 `56/255 ≈ 21.96%` |
| `--shadow-none` | `none` | 场景框、对白框、铭牌、导航、Toast |
| `--backdrop-blur` | `none` | 未使用 `backdrop-filter: blur(...)` |
| `--shape-speaker` | `polygon(5% 0, 100% 0, 95% 100%, 0 100%)` | 铭牌 `clip-path`，不是圆角 |

### 2.5 动效规范 (Motion)

| 动效／Token | 时长 | 缓动 | 变化与触发 |
| --- | --- | --- | --- |
| 邮件呼吸 `--duration-mail-breathe` | `2000ms`，无限循环 | `ease-in-out` | `0%/100%: scale(1)`；`50%: scale(1.18)`，始终保留 `translate(-50%, -50%)` |
| 场景淡出 `--duration-scene-fade` | `300ms` | `linear`，Web Animations 默认值 | 仅车内最后一句进入会议室时，`main` 的 `opacity: 1 → 0` |
| 场景淡入 `--duration-scene-fade` | `300ms` | `linear` | 更新场景后 `opacity: 0 → 1`；总计约 `600ms` |
| 普通按钮 Hover | 没有 `transition` | 不适用 | 文字换色，`scale(1.06)` 立即生效 |
| 邮件 Hover／Focus | 没有 `transition` | 不适用 | 换色并暂停动画；停留在当前动画进度，不强制回到 `scale(1)` |
| 提示驻留 `--duration-toast-visible` | `2200ms` | 不适用 | 到时清空文本；没有淡入／淡出 |
| 扩展按钮过渡 `--duration-control` | 建议新增 `120ms` | 建议新增 `ease-out` | 仅供重构后的 `color/background-color/transform` 使用 |

现有无障碍动效规则：只有 `prefers-reduced-motion: no-preference` 时开启邮件呼吸；`prefers-reduced-motion: reduce` 时两段场景动画均设为 `0ms`。转场期间设置 `main.inert = true`，结束或异常退出后恢复为 `false`。

## 3. 页面布局与响应式网格 (Layout & Grid)

### 3.1 宏观结构

页面采用单列结构，没有侧边栏、顶部站点导航、12 栏栅格或分栏工作区。

```text
body：Grid 宿主，min-height: 100dvh，place-items: center
├─ main：宽度随视口计算，container-type: inline-size
│  ├─ .stage：position: relative
│  │  ├─ #scene：场景背景 + 人物图 + 左上章节标签
│  │  └─ #mailButton：相对 .stage 定位的邮件入口
│  └─ section：对白面板，Grid 两行 minmax(0, 1fr) auto
│     ├─ header：绝对定位的角色铭牌，不占 Grid 行
│     ├─ #line：可滚动、可点击的对白正文
│     └─ nav：底部 Flex 工具栏
├─ output：状态提示，现有版本仅非空时 fixed
└─ dialog：原生模态弹窗，showModal() 后进入浏览器 top layer
```

`main` 的设计意图是整体居中。当前空 `output` 仍是 Grid 子项，实测导致主容器偏上；不能把这一偏移固化为布局 Token，修复见 5.2。

### 3.2 默认布局规则

设视口宽为 `Vw`、高为 `Vh`，主容器宽为 `W`，则：

```text
W = min(0.817 × Vw, 1.45 × Vh)
场景外框高度 ≈ W / 2.46
场景到对白间距 = 0.02 × W
对白面板外框高度 = 0.18 × W
主界面总高度 ≈ W × (1 / 2.46 + 0.02 + 0.18)
                 ≈ 0.6065 × W
```

| 区域 | 现有布局规则 |
| --- | --- |
| 页面 | `margin: 0; min-height: 100dvh; display: grid; place-items: center` |
| 主容器 | `width: min(81.7vw, 145vh); margin-inline: auto; container-type: inline-size` |
| 场景容器 | `width: 100%; aspect-ratio: 2.46; position: relative; overflow: hidden` |
| 场景图片 | CSS 背景，`background-size: cover; background-position: center` |
| 对白面板 | `display: grid; grid-template-rows: minmax(0, 1fr) auto; height: 18cqw` |
| 对白内边距 | `padding: 4.2cqw 7.5cqw 1.3cqw` |
| 角色铭牌 | `position: absolute; top: -0.65cqw; left: 2.2%` |
| 对白文字区域 | `width: 100%; min-height: 0; overflow-y: auto; padding: 0 2cqw` |
| 工具栏 | `display: flex; align-items: center; justify-content: center; margin-top: 1.4cqw` |
| 工具按钮 | 每项宽为工具栏内容宽度的 `10%`，不是视口宽度的 `10%` |
| 工具栏两侧线 | `height: 1px; flex: 1; margin: 0 2cqw` |

原 `#line` 的 `min-height: 7.5cqw` 及移动端 `130px` 均被文件后部的 `#line { min-height: 0 }` 覆盖。前端必须以完整样式表的最终层叠结果为准。

### 3.3 手机竖屏规则

唯一现有媒体查询是：

```css
@media (max-width: 650px) and (orientation: portrait) { /* … */ }
```

| 属性 | 默认布局 | 宽度 ≤ 650px 且竖屏 |
| --- | --- | --- |
| 主容器宽 | `min(81.7vw, 145vh)` | `94vw` |
| 场景比例 | `2.46 / 1` | `1.55 / 1` |
| 场景与对白间距 | `2cqw` | `18px` |
| 对白面板高度 | `18cqw` | `225px` |
| 对白面板内边距 | `4.2cqw 7.5cqw 1.3cqw` | `40px 14px 12px` |
| 姓名字号 | `2cqw` | `18px` |
| 身份／工具字号 | `1.35cqw` | `13px` |
| 对白字号 | `2.08cqw` | `17px` |
| 章节字号 | `clamp(10px, 1cqw, 16px)` | `11px` |
| 工具按钮宽度 | `10%` | `18%`，5 项合计 `90%`，整体居中 |
| 工具栏两侧线 | 显示 | `display: none` |
| 邮件入口定位 | `left: 73%; top: 62%` | `left: 76%; top: 60%` |

移动端没有覆盖铭牌的 `cqw` 内边距、姓名与身份的 gap、`#line` 的左右内边距、人物的高度和偏移。弹窗继续采用 `min(660px, 90vw)` 和 `84dvh`，不切换为底部抽屉。

![390 × 844 手机竖屏首屏](tucson-ui-reference/09-mobile-airplane.png)

### 3.4 实测尺寸与适配边界

以下尺寸来自未修改源码的实际渲染，不能用来替代响应式公式。

| 视口 | 命中规则 | 主容器宽 | 场景高 | 对白面板高 | 对白字号 | 工具文字字号 |
| --- | --- | --- | --- | --- | --- | --- |
| `1440 × 900` | 默认 | `1176.47px` | `478.23px` | `211.75px` | `24.47px` | `15.88px` |
| `390 × 844` | 手机竖屏 | `366.59px` | `236.50px` | `225px` | `17px` | `13px` |
| `650 × 900` | 手机竖屏 | `611px` | `394.19px` | `225px` | `17px` | `13px` |
| `651 × 900` | 默认 | `531.86px` | `216.19px` | `95.73px` | `11.06px` | `7.18px` |
| `844 × 390` | 默认，横屏 | `565.50px` | `229.88px` | `101.78px` | `11.76px` | `7.63px` |

`650 → 651px` 存在尺寸断层；横屏手机也不会命中移动端规则。这两项属于现有适配缺陷，修复建议见 5.2。

## 4. 核心组件拆解 (Component Specifications)

组件名为建议的工程命名，选择器用于定位原实现。文件中没有表单输入框、复选框、独立内容卡片、加载骨架或分页组件，不补写其“现有样式”。

### 4.1 按钮基类与统一状态矩阵

现有按钮基类：`background: none; border: 0; color: inherit; font: inherit; cursor: pointer`。没有统一设置 `padding`、`border-radius`、`transition` 或最小触控尺寸；本次 Chrome 中未覆写的按钮保留 `1px 6px` 默认内边距。

| 按钮类型 | Default（默认） | Hover（悬停） | Active（按下） | Focus（聚焦） | Disabled（禁用） |
| --- | --- | --- | --- | --- | --- |
| `SceneAdvanceButton`／`#scene` | 背景图片、`--border-frame`、直角 | 无自定义变化 | 无 `:active` 规则；点击执行剧情逻辑 | 仅 `:focus-visible`：`--focus-ring`，offset `-3px` | 无 `disabled` 状态；转场期间由祖先 `inert` 阻止交互 |
| `DialogueAdvanceButton`／`#line` | 透明底、无边框、正文色 | 无自定义变化 | 无 `:active` 规则；点击执行剧情逻辑 | 同上 | 无独立禁用样式；终点仍保留可点击外观 |
| `ToolbarButton`／`nav button` | 透明底、正文色、无边框 | `--color-text-hover`；`transform: scale(1.06)` | 未定义；若指针仍悬停则继续呈现 Hover | 同上；可与 Hover 叠加 | 未定义，实际无 `disabled` 属性 |
| `DialogActionButton`／`footer button` | 透明底、`--border-control`、`padding: .4em .8em` | `--color-text-hover`；`scale(1.06)` | 未定义；不代表“选中” | 同上 | 未定义；确认按钮没有阅读完成后解锁逻辑 |
| `MailHotspotButton`／`#mailButton` | 圆形，邮件默认色，呼吸动画 | 背景改 `--color-mail-bg-hover`；图标改 `--color-mail-icon-hover`；动画暂停 | 无独立 `:active` 规则 | `:focus-visible` 同 Hover，并增加统一焦点框 | 不使用禁用态；非初始步骤直接 `hidden` |

`Focus` 指键盘等触发的 `:focus-visible`，不是所有鼠标点击后都显示焦点框。原实现没有 Toggle、Selected 或“当前工具”持久高亮状态，不能把 Hover 当作选中态。

**建议新增状态基线：**普通工具／弹窗按钮按下时恢复为 `scale(1)`，保留 Hover 颜色；禁用时使用 `--color-text-disabled`、`cursor: not-allowed`、`transform: none`、停止动画，同时设置原生 `disabled`。邮件按下时必须保留定位变换，使用 `translate(-50%, -50%) scale(1)`，不能直接覆盖为 `scale(1)`。这些规则尚未存在于原 Demo。

### 4.2 场景舞台 `SceneStage`

**结构解剖：**`.stage` 包含两个同级按钮：`#scene` 与 `#mailButton`。`#scene` 内先放人物 `img#portrait`，再放章节 `span#chapter`；背景通过 CSS `background-image` 设置。邮件入口不能嵌套进场景按钮，避免嵌套交互元素。

**视觉样式：**舞台本身无背景及边框；`#scene` 使用 `--border-frame`、默认比例 `2.46`，手机竖屏比例 `1.55`，统一 `overflow: hidden`。场景图采用 `cover / center`，人物与章节使用绝对定位。

**场景数据：**

| 步骤索引 | 章节标签 | 背景资源 | 人物规则 |
| --- | --- | --- | --- |
| `0` | `S00-01　飞机上的邮件` | `飞机客舱.png` | 无人物叠图；显示邮件入口 |
| `1–9` | `S00-02　穿过城市` | `前往会面地点的车内.png` | 司机已绘入背景；无单独司机立绘 |
| `10–17` | `S00-03　与县部门谈判` | `县经济发展部门会议室.png` | 仅当前发言人为县代表／联络员时显示相应立绘 |

**交互状态：**舞台按钮的五态见 4.1。`step = 0` 时点击场景只把焦点移至邮件按钮；其他可推进步骤执行 `advance()`。第 `9` 步触发会议室转场；第 `17` 步为 Demo 终点，点击不再推进。

![车内场景，司机属于背景插画](tucson-ui-reference/03-desktop-car.png)

### 4.3 章节标签 `ChapterBadge` 与人物层 `CharacterPortrait`

| 子组件 | 结构与布局 | 视觉 Token／精确规则 | 状态 |
| --- | --- | --- | --- |
| 章节标签 | `span`，相对场景 `top: 4%; left: 2%` | `--color-bg-chapter`；左边框 `2px solid --color-border-accent`；`padding: .5em .9em`；等宽字体；字号与字距见 2.2 | 随场景替换文本；Default 外无 Hover／Active／Focus／Disabled，非独立交互控件 |
| 人物立绘 | `img`，相对场景 `right: 11%; top: 4%; height: 190%`；宽度随原图比例计算 | PNG 透明通道；无边框、阴影或滤镜；超出场景区域被裁切 | `visible / hidden`；不相关角色时隐藏；无五态交互 |

人物高度 `190%` 是现有半身构图的关键参数，不能替换为 `height: 100%` 或对整张图使用 `object-fit: contain`。当前代码在“我”发言时隐藏人物，并非持续显示上一位 NPC。

![会议室县代表立绘与铭牌](tucson-ui-reference/04-desktop-county.png)

![会议室联络员立绘与铭牌](tucson-ui-reference/05-desktop-liaison.png)

### 4.4 对白面板 `DialoguePanel` 与角色铭牌 `SpeakerPlate`

**结构解剖：**面板由绝对定位的铭牌、第一行正文按钮、第二行工具栏组成。面板使用 Grid；铭牌使用 `display: flex; align-items: center; gap: 1.7cqw`。姓名用 `b`，身份用 `small`，身份左侧有 `1px solid currentColor` 分割线及 `1.7cqw` 左内边距。

**视觉样式：**面板关联 `--color-bg-panel`、`--border-frame`、`--size-dialogue-height` 和第 2.3 节的对白内边距 Token。铭牌关联 `--color-brand-accent`、`--color-text-inverse`、`--shape-speaker`，`padding: .65cqw 3.8cqw`。正文 `text-align: left; display: block; line-height: 1.45; overflow-y: auto`。

**推进标记：**由 `#line::after` 输出字符 `▾`；相对已定位的对白面板，`right: 2%; bottom: 32%`，颜色为 `--color-border-accent`。`#line` 本身未设置 `position: relative`，箭头位置不能按正文按钮的边界重新计算。

**交互状态：**正文按钮五态见 4.1；面板与铭牌本身均无 Hover／Active／Focus／Disabled。初始步骤点击正文只聚焦邮件按钮；其余可推进步骤点击正文切换整句内容。没有打字机动画、自动逐字显示或点击补全文字状态。

**溢出规则：**当前对白全文保留，超长时在正文区纵向滚动，不使用 `ellipsis` 或固定行数截断。铭牌当前没有显式换行／截断策略，长角色名的重构约束见 5.3。

### 4.5 邮件入口 `MailHotspotButton`

**结构解剖：**圆形按钮内含一个 `span.mail-icon`，显示时 `display: grid; place-items: center`。按钮定位于 `.stage`，默认 `left: 73%; top: 62%; transform: translate(-50%, -50%)`；手机竖屏定位见 3.3。

**视觉样式：**直径 `--size-mail-button`，`aspect-ratio: 1; padding: 0; border-radius: 50%`；边框 `1px solid --color-mail-border`；阴影 `--shadow-mail`。图标基准字号 `clamp(18px, 2.4cqw, 36px)`，按钮内图标通过 `em` 等比缩放。

| 图标部分 | 精确构造 |
| --- | --- |
| 信封轮廓 | `position: relative; width: 1.1em; height: .76em; border: 1.5px solid currentColor; overflow: hidden` |
| 信封折线 | `::after` 正方形 `width: .74em; height: .74em; left: 50%; top: -.49em` |
| 折线变换 | `translateX(-50%) rotate(45deg)` |
| 折线描边 | `border-style: solid; border-color: currentColor; border-width: 0 1.5px 1.5px 0` |

**交互状态：**五态见 4.1，呼吸动画见 2.5。仅 `step = 0` 显示；接收邮件后隐藏。按钮有 `aria-label="阅读总部邮件"` 和同文 `title`，装饰图标使用 `aria-hidden="true"`。

### 4.6 底部工具栏 `StoryToolbar`

**结构解剖：**`nav` 内依次排列“返回／文件／短信／快进／保存”五个文本按钮，两侧使用伪元素绘制分割线。默认布局五按钮共占内容区宽度 `50%`；手机竖屏共占 `90%`，取消分割线。

**视觉样式：**关联 `--font-size-toolbar`、`--color-text-primary`、`--color-text-hover`、`--color-divider-toolbar`、`--space-toolbar-top`。按钮的五态见 4.1；没有当前项选中样式。

| 操作 | 当前行为 | 边界条件 |
| --- | --- | --- |
| 返回 | `step = max(0, step - 1)` 后重新渲染 | 第 0 步仍可点击，不显示禁用态；不是浏览器返回 |
| 文件 | 打开“项目文件”模态框 | 总部邮件始终可查；`step >= 16` 才提供协议入口；另有读取进度与关闭 |
| 短信 | 打开“短信”模态框，正文“暂无短信。” | 是可操作的空状态，不是禁用入口 |
| 快进 | 在车内跳至 `step = 9`，会议室前段跳至 `step = 16` | 第 0 步仅聚焦邮件；第 9 步进入会议室；第 16 步打开协议；第 17 步不推进 |
| 保存 | 保存当前步骤到本地存储 | 成功提示“进度已保存”；失败提示“浏览器无法保存进度” |

### 4.7 模态阅读与操作面板 `DocumentDialog`

**结构解剖：**共用一个原生 `dialog`，内部按 `h2 → article → footer` 排列；打开后 `display: flex; flex-direction: column`。标题固定在正文上方，操作按钮区固定在正文下方，正文 `overflow: auto`。每次载入新面板时清空旧按钮并将正文 `scrollTop` 归零。

**视觉样式：**宽 `min(660px, 90vw)`，最大高 `84dvh`，外层 `padding: 0`，关联 `--color-bg-overlay`、`--color-text-primary`、`--border-control`、`--shadow-dialog`。遮罩关联 `--color-bg-backdrop`。标题、正文、页脚的 padding 见 2.3；标题下边线和页脚上边线均为 `--border-divider-dialog`。

正文使用 `white-space: pre-line; line-height: 1.85`；原文通过 `textContent` 写入，保留换行但不解析 HTML。页脚 `display: flex; gap: .8rem; flex-wrap: wrap`，按内容顺序左对齐排列；确认与拒绝按钮都是相同的描边样式，没有已有 Primary／Danger 视觉变体。

| 面板变体 | 标题／内容 | 操作与后续 |
| --- | --- | --- |
| 初始任务邮件 | “总部邮件”及邮件正文 | “接收邮件”→ 关闭弹窗、进入 `step = 1`、提示“任务已确认。” |
| 文件菜单 | “项目文件”；正文“图森场地评估小组” | 总部邮件／按步骤显示保密协议／读取进度／关闭；入口位于页脚按钮区，不是正文列表 |
| 已归档文件 | “总部邮件”或“项目保密协议” | 从文件菜单打开时只有“关闭”，不重复执行接收／签署 |
| 协议签署 | “项目保密协议”及协议正文 | “确认签署”→ `step = 17`、提示“签署完成”；“拒绝签署”→ 替换成阻断面板 |
| 拒绝结果 | “无法继续推进项目” | 正文说明须先签署；“返回协议”重新显示协议，`step` 仍为 `16` |
| 短信空状态 | “短信”；“暂无短信。” | “关闭” |
| 无存档／读取失败 | “读取进度” | “暂无有效存档。”或“浏览器无法读取进度。”；“关闭” |

**交互状态：**弹窗容器本身只有 Closed／Open／内容替换状态，不定义 Hover／Active／Disabled；内部按钮五态见 4.1。焦点管理依赖原生 `showModal()`；没有实现点击遮罩关闭或右上角关闭图标，也没有阻止原生 Esc 取消。协议弹窗未要求滚动到底后才允许签署。

桌面协议弹窗：

![协议模态框：固定标题、可滚动正文及同级操作按钮](tucson-ui-reference/06-desktop-agreement.png)

移动端邮件弹窗，视口 `390 × 844`；实测弹窗宽 `351px`，高约 `708.95px`：

![手机邮件弹窗](tucson-ui-reference/10-mobile-mail.png)

### 4.8 状态提示 `StatusToast`

**结构解剖：**单个 `output[aria-live="polite"]`，只含文本，没有图标、关闭按钮或操作链接。

**视觉样式：**当前仅 `output:not(:empty)` 设 `position: fixed; top: 4%`；背景 `--color-bg-toast`，文字 `--color-text-primary`，边框 `--border-control`，`padding: .7em 1.3em`，基准字号下约为 `11.2px 20.8px`。原代码未显式指定 `left`、水平 `transform`、`z-index`、最大宽度或圆角；本次由 Grid 静态位置呈现水平居中。

**状态：**Empty → Visible → `2200ms` 后 Empty；新通知先清除上一次计时器，使用同一个节点替换文本。成功与失败均使用同一外观。该组件不可点击，Hover／Active／Focus／Disabled 均不适用。布局抖动修复见 5.2。

## 5. 给前端重构的特殊约束

### 5.1 资源与裁剪约束

| 原文件 | 原始尺寸／格式 | 使用约束 |
| --- | --- | --- |
| `assets/飞机客舱.png` | `1672 × 941`，RGB PNG | 场景背景；邮件入口坐标依赖电脑屏幕在画面中的位置 |
| `assets/前往会面地点的车内.png` | `1672 × 941`，RGB PNG | 场景背景；司机属于背景画面 |
| `assets/县经济发展部门会议室.png` | `1672 × 941`，RGB PNG | 场景背景；与前景人物分别渲染 |
| `assets/COUNTY.png` | `1024 × 1536`，RGBA PNG | 县代表透明人物层，保留 Alpha |
| `assets/LIAISON.png` | `1024 × 1536`，RGBA PNG | 联络员透明人物层，保留 Alpha |

- 背景原图宽高比约为 `1.7768`。按忽略边框的几何估算，桌面容器 `2.46` 使用 `cover` 时裁去约 `27.77%` 的原图高度；手机竖屏容器 `1.55` 裁去约 `12.77%` 的原图宽度。均为居中裁切，不能用拉伸填满。
- 人物保持原图 `2:3` 宽高比，以 `height: 190%` 生成被舞台裁切的构图；禁止同时指定不成比例的宽高。
- 背景换图应预加载／等待解码后切换，避免出现空背景。本次参考截图已等待背景资源加载；原代码本身没有预加载机制。
- 邮件入口坐标属于当前插画的热点定位；替换插画或改变 `background-position` 后需重新校准，不能只保留百分比数值。
- 邮件图标维持 `1.5px` 线性描边与 CSS 折线结构；推进提示维持 `▾`。如改成 SVG，先提供与现有尺寸、描边和定位一致的版本，不使用彩色 Emoji 替代。

### 5.2 已确认的重构修复项

以下是基于实测的修复建议，不是对原 CSS 的描述。

**A. 修复提示消息导致的主布局位移。**

空 `output` 没有脱离文档流，成为 `body` Grid 的第二个参与布局的子项。`1440 × 900` 下主容器顶部实测从空提示时的 `46.63px` 移到提示出现时的 `93.25px`；`390 × 844` 下从 `91.13px` 移到 `182.25px`，清空消息后又回移。

建议无论有无消息均固定提示层，只在空状态隐藏：

```css
/* 建议修复；使用现有颜色，不改变主界面构图。 */
.status-toast {
  position: fixed;
  top: 4%;
  left: 50%;
  transform: translateX(-50%);
  z-index: 20;
  max-width: calc(100vw - 32px);
  overflow-wrap: anywhere;
  background: var(--color-bg-toast);
  color: var(--color-text-primary);
  border: var(--border-control);
  padding: .7em 1.3em;
}
.status-toast:empty { display: none; }
```

模态框继续使用原生 top layer；不要为了压过弹窗给 Toast 设置任意超大 `z-index`。

**B. 修复断点切换和横屏字号。**

`651 × 900` 下正文只有约 `11.06px`、导航 `7.18px`；`844 × 390` 下正文约 `11.76px`、导航 `7.63px`。建议给非手机竖屏模式设置下限与上限，同时允许对白面板增长；仅抬高字号但保留过小的固定高度会压缩正文区域。

```css
/* 建议修复，替代当前完全随容器缩小的字号。 */
.dialogue-line { font-size: clamp(17px, 2.08cqw, 28px); }
.speaker-plate__name { font-size: clamp(18px, 2cqw, 26px); }
.speaker-plate__role,
.story-toolbar__button { font-size: clamp(13px, 1.35cqw, 18px); }
.dialogue-panel { height: max(225px, 18cqw); }

@media (max-width: 650px) and (orientation: portrait) {
  .dialogue-line { font-size: 17px; }
  .speaker-plate__name { font-size: 18px; }
  .speaker-plate__role,
  .story-toolbar__button { font-size: 13px; }
  .dialogue-panel { height: 225px; }
}
@media (max-height: 500px) and (orientation: landscape) {
  body { place-items: start center; padding-block: 16px; }
}
```

此方案保留原有主容器宽度公式与 `650px` 断点，只为字号和对白高度增加边界；横屏允许整页纵向滚动。它不会消除 `650/651px` 场景比例切换的所有跳变。如后续要求连续缩放，需把断点与场景比例作为新的布局版本整体调整，不能宣称该补丁已实现连续布局。

**C. 明确交互目标尺寸。**

实测原导航按钮高度：桌面约 `24px`，手机竖屏约 `20px`；移动邮件按钮直径 `40px`。建议重构统一 `--size-control-min: 44px`，用于可点击区域的 `min-height`；图标按钮同时设置 `min-width: 44px`。这是新增的项目交互尺寸标准，会改变原测量值；增加工具栏高度时同步保留正文滚动区域，不允许覆盖对白。

### 5.3 文本、字体与溢出约束

- 对白正文：保留全文与 `overflow-y: auto`；建议新增 `min-width: 0; overflow-wrap: anywhere`，用于超长 URL／连续拉丁字符。不得对剧情文本使用 `text-overflow: ellipsis` 或 `line-clamp`。
- 弹窗正文：保留 `white-space: pre-line; line-height: 1.85; overflow: auto`；重构显式补充 `min-height: 0; overflow-wrap: anywhere`。标题和页脚建议 `flex: 0 0 auto`，正文 `flex: 1 1 auto`，保持操作区可见。
- 原协议与邮件未设置“必须读到末尾”的锁定逻辑。不能仅因正文可滚动就推定存在阅读完成状态。
- 铭牌建议 `max-width: calc(100% - 32px); min-width: 0`。姓名保持单行，身份容器设 `min-width: 0; overflow: hidden; text-overflow: ellipsis; white-space: nowrap`；完整身份通过可访问说明保留。长姓名超出铭牌预算时需要按内容设计换行版本，不能缩小到低于字号下限。
- 为避免依赖浏览器默认样式，建议显式设置正文基准 `font-size: 1rem`、姓名及弹窗标题 `font-weight: 700`，并采用 2.2 中标明的建议行高。`button { font: inherit }` 必须保留。
- 原包未携带字体，离线版本若要固定字形，应加入项目可使用的字体资源及 `@font-face`；未加入前，验收应允许不同操作系统回退字体导致的字宽差异，不以单张截图的文字宽度强制验收。

### 5.4 状态、可访问性与数据约束

- 保留原生按钮语义、键盘激活、`2px` 焦点框和 `outline-offset: -3px`；不要用不可聚焦的 `div` 替代剧情推进按钮。
- 保留 `#scene` 的“推进剧情”可访问名称、邮件按钮的“阅读总部邮件”、对白及 Toast 的 `aria-live="polite"`、弹窗 `aria-labelledby="title"`。人物当前 `alt=""`，作为由姓名铭牌补充信息的装饰层；不得让读屏重复播报相同姓名。
- 原生 `showModal()` 负责模态焦点限制。重构时验证 Esc 关闭、按钮关闭及内容替换后的焦点位置；动态删除已聚焦的页脚按钮后，建议把焦点移到新面板首个操作，不能留在已移除节点。
- `hidden`、`disabled`、`inert` 分别表示隐藏、单控件禁用、整段内容不可交互，不能互相替换。尤其要保持 `#mailButton:not([hidden])` 的显示条件，避免通用 `display: grid` 覆盖隐藏态。
- 当前协议签署只有流程推进，没有签署日期、独立签署状态或签名输入框；“拒绝签署”是打开阻断面板，不是进入另一条后续剧情。
- 本地存档键为 `tucson-prologue-v1`，值为步骤索引字符串；保存只记录步骤。页面初始仍从 `step = 0` 开始，只有“文件 → 读取进度”才恢复。成功读取后提示“已读取进度”。
- 重构时建议对存档执行整数与范围校验：`Number.isInteger(step) && step >= 0 && step <= 17`，并区分无记录与空字符串；禁止在错误读取后静默跳到其他步骤。
- 第 17 步后没有后续关卡界面。若增加终点禁用状态，应明确禁用推进按钮与快进操作、移除推进箭头，同时保留文件与保存等可用操作；这属于新增状态，不能描述为现有实现。
- 尊重减少动效偏好，转场锁定必须在 `finally` 中解除；不要因动画取消而让主界面永久不可操作。

### 5.5 样式作用域与实现映射

原 CSS 使用 `section`、`header`、`nav`、`h2`、`article`、`footer` 等全局选择器，适用于当前单页，但接入多页面应用后容易污染其他组件。建议按下表迁移，并保留第 2 节的语义 Token。

| 原选择器 | 建议组件 | 建议类名 |
| --- | --- | --- |
| `main` | `StoryScreen` | `.story-screen` |
| `.stage` | `SceneStage` | `.scene-stage` |
| `#scene` | `SceneAdvanceButton` | `.scene-stage__advance` |
| `#chapter` | `ChapterBadge` | `.chapter-badge` |
| `#portrait` | `CharacterPortrait` | `.character-portrait` |
| `section` | `DialoguePanel` | `.dialogue-panel` |
| `header` | `SpeakerPlate` | `.speaker-plate` |
| `#line` | `DialogueAdvanceButton` | `.dialogue-line` |
| `nav` | `StoryToolbar` | `.story-toolbar` |
| `#mailButton` | `MailHotspotButton` | `.mail-hotspot` |
| `dialog` | `DocumentDialog` | `.document-dialog` |
| `output` | `StatusToast` | `.status-toast` |

重构不能移除 `main` 对应的 `container-type: inline-size`，否则后代 `cqw` 的参考容器会改变。不要在对白等子组件上随意再设置查询容器而继续沿用原 `cqw` 数值；若需要嵌套容器，先统一尺寸 Token 的参考系。

### 5.6 开发验收基准

| 检查项 | 验收依据 |
| --- | --- |
| 原版视觉复刻 | `1440 × 900` 与 `390 × 844` 的场景比例、描边、色值、人物裁切和字号符合第 2–4 节；字号使用公式，不把实测小数写成固定 Token |
| 邮件入口 | 第 0 步显示；点场景／对白先聚焦邮件；接收后进入车内并隐藏入口 |
| 转场与角色 | 快进到车内最后一句后进入会议室；县代表／联络员与“我”发言时立绘显隐符合映射 |
| 弹窗 | 长文只在正文区滚动；标题及操作仍可见；拒绝可回到协议；归档阅读不重新触发签署 |
| 空状态与结果反馈 | 短信空状态、无有效存档、保存成功／失败具有可读文案；消息不改变主画面位置（应用修复后） |
| 响应式 | 覆盖 `390 × 844`、`650 × 900`、`651 × 900`、`844 × 390`；应用修复后正文不小于 `17px`、工具文字不小于 `13px` |
| 键盘与动效 | 可见焦点框；模态可关闭并恢复合理焦点；减少动效时无邮件呼吸、转场时长为 `0ms` |
| 长文本 | 对白、邮件、协议保留全文；仅辅助身份按 5.3 方案截断；无横向页面溢出 |

本次已在本地 Chrome 检查三个场景、两个人物、邮件与协议流程、拒绝后返回、文件菜单、短信空状态、保存成功，以及上述五种视口；运行期间未捕获页面 JavaScript 异常。保存／读取失败分支、无存档分支、所有键盘操作及新增修复方案以源码分析或建议说明为依据，未宣称完成跨浏览器验收。文中附件截图均来自未修改的上传 Demo，保留其原有布局问题，不能作为已应用修复的截图。
