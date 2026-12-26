# 验收 rubric · 字潮 ZICHAO 2027 平面海报复刻（专家）

> 判定方式：每项为「是 / 否」；**全部为「是」才通过**。  
> 参考实现与自动检查：`python tests/check.py`（≥ 90 项）；导出：`python reference/tools/export_pdf.py`。  
> 坐标均为 1024×1280 画布像素；容差见 `input/design-brief.md` §7。  
> 对应测试名见 `evidence/checks.txt` 与 `tests/check.py`；专家级附加项见 V11/V12、F9/F10、Q9。

## V · 视觉（Visual）

| 编号 | 可判定的「是」条件 | 对应检查 |
| --- | --- | --- |
| V1 | 主海报标题为「字潮」；「字」为黑色（≈#080808），「潮」为朱红（≈#A2080A）；视觉外框与参考稿（34,41–992,529）各边偏差 ≤ 12 px。 | `layout.main.title`、`text.main.title` |
| V2 | 主海报日期为 `2027.03.12—03.21`，地点为 `上海·西岸艺术中心`；日期/地点视觉外框与参考稿偏差 ≤ 12 px。 | `layout.main.date`、`layout.main.venue`、`text.main.date`、`text.main.venue` |
| V3 | 主海报含 8 列节奏细网格、独立页脚（左 `ZICHAO 2027 / SHANGHAI · WEST BUND`，右 `ZICHAO 2027 / 03.12—03.21`）与轻量纸纹；无额外文字或图形。 | `layout.main.*`、`color.main.*`、`metric.main.*` |
| V4 | 夜场为午夜蓝（≈#0010A0）底；「字」荧光青（≈#00F8B8），「潮」为米白/荧光青双色；`ZICHAO 2027`、日期 `2027.03.19 19:30`、地点 `上海·西岸艺术中心·穹顶厅` 齐全；标题/信息与参考稿偏差 ≤ 22 px。 | `layout.night.*`、`text.night.*`、`metric.night.*` |
| V5 | 夜场下半部包含参考稿同构的抽象图形（米白/青渐变梯形、叶片、三角、横条、圆形、细弧线）与浅青网格；颜色为深蓝/米白/荧光青系。 | `metric.night.*`、`color.night.*`（人工对照参考稿） |
| V6 | 工作坊为米白纸（≈#F0E8D8）＋钴蓝（≈#0030A8）；超大标题「字潮」顶部/右侧出血式裁切；标题下缘被米白文字带压住，含 `ZICHAO 2027` 与 `城市字体艺术周 · 工作坊`；标题/文字带与参考稿偏差 ≤ 22 px。 | `layout.workshop.title`、`layout.workshop.latin`、`layout.workshop.subtitle`、`text.workshop.*` |
| V7 | 工作坊底部含「工作安排 / 2027.03.15—03.18 / B1 工坊」与「发布地点 / 上海·西岸艺术中心·B1 工坊」，中间 4×4 小网格图标；`工作安排` 位置与参考稿偏差 ≤ 22 px。 | `text.workshop.*`、`layout.workshop.schedule` |
| V8 | 四张海报共享系列语言（标题、网格、信息层级、配色纪律）；并排看是同一系列，不是四张无关海报。 | 人工对照 `evidence/contact-sheet.png`；`metric.*.grid_mae` |
| V9 | 参考稿底部的 AI 错字没有被复制；主海报页脚使用 `content.json` 正确文案，工作坊使用「B1 工坊」而非「Bolo印厂面·B册」。 | `text.main.*`、`text.workshop.*`、`text.workshop.venue` |
| V10 | overlay 关闭时，默认画面不含任何 `input/reference/` 位图；打开 overlay 时参考图以约 0.48 不透明度叠加，可逐张对照。 | `overlay.default_hidden`、`overlay.visible_after_toggle` |
| V11 | 论坛（第 4 张）为深墨绿（≈#0B2B22）底、米白（≈#F2E9D8）与琥珀橙（≈#FF8A3D）；标题「字潮」为几何无衬线巨字；日期 `2027.03.20 14:00`、地点 `上海·西岸艺术中心·主论坛`；标题视觉外框与参考稿（54,151–967,726）偏差 ≤ 20 px。 | `layout.forum.*`、`text.forum.*`、`color.forum.*`、`metric.forum.*` |
| V12 | 印刷版有 4 页、4 个主题顺序正确；每页含裁切标记、套准标记（`.reg-mark`）、纸/墨/强调色 swatch、`OP` 叠印检查条；ink bar 位于出血区、不遮挡画面。 | `print.dom_four_sheets`、`print.registration_marks`、`print.ink_bar`、`pdf.*` |

## F · 功能（Functional）

| 编号 | 可判定的「是」条件 | 对应检查 |
| --- | --- | --- |
| F1 | `reference/index.html` 在 `file://` 或静态服务器下直接打开；零构建、无外部网络请求、无控制台错误；`?export=1&theme=...` 输出 1024×1280 无 UI 画面。 | `render.*`、`network.no_external_requests`、`console.no_errors` |
| F2 | 点击「主海报 / 夜场 / 工作坊 / 论坛」按钮可切换 `data-theme` 与全套版式；`?theme=` 深链生效；键盘 1/2/3/4 可用。 | `theme_switch.night`、`theme_switch.workshop`、`theme_switch.forum`、`theme_switch.keyboard_4` |
| F3 | overlay 开关可叠加/关闭参考图；默认关闭；`?overlay=1` 可直接打开。 | `overlay.*` |
| F4 | 网格开关可隐藏/显示网格（`hide-grid` / `.grid` opacity 0）；`?grid=0` 可关闭。 | `grid.toggle_hides` |
| F5 | 页面显示 PDF 链接；`python reference/tools/export_pdf.py` 可重新导出 `reference/out/series.pdf`，失败返回非零。 | `pdf.export` |
| F6 | `input/content.json` 与 `reference/src/content.js` 完全一致；修改 JSON 后运行 `sync_content.py`，无需改 HTML/JS 即可更新文案/颜色/日期。 | `static.content_json_sync` |
| F7 | 页面提供 4 个主题的独立预览；切换后标题、日期、地点、配色均随之变化；无残留主题元素。 | `text.*`、`theme_switch.*`、`layout.*` |
| F8 | 四张海报均可离线渲染；打印版 `?print=1` 生成 4 个 `.print-page`、4 个裁切标记层、4 个套准标记层、4 个 ink bar。 | `print.dom_four_sheets`、`print.registration_marks`、`print.ink_bar` |
| F9 | 可访问性：主题按钮有 `tablist` / `tab` 语义；`focus-visible` 样式存在；`prefers-reduced-motion` 媒体查询生效；键盘 1–4 / G / O 可用。 | `a11y.tab_roles`、`a11y.focus_visible_css`、`a11y.reduced_motion_css`、`theme_switch.keyboard_4` |
| F10 | 参考实现零依赖、无外链请求、无控制台错误；`?export=1&theme=forum` 输出第 4 主题 1024×1280 画面。 | `render.forum.*`、`network.no_external_requests`、`console.no_errors` |

## Q · 定量（Quantitative）

| 编号 | 可判定的「是」条件 | 对应检查 |
| --- | --- | --- |
| Q1 | 画布/截图精确为 1024×1280；`?export=1` 无滚动条或溢出；document scrollWidth/Height 不超过视口。 | `render.*.viewport`、`render.*.no_overflow` |
| Q2 | 关键视觉外框满足容差：main ≤ 12 px；night/workshop ≤ 22 px；forum 标题 ≤ 20 px、日期/地点 ≤ 30 px（见 V1/V2/V4/V6/V7/V11）。 | `layout.*` |
| Q3 | 主题变量与 `content.json` 一致：main `#F3F0E5/#0A0A0A/#A2080A`；night `#0010A0/#F0E8C8/#00F8B8`；workshop `#F0E8D8/#0030A8/#0030A8`；forum `#0B2B22/#F2E9D8/#FF8A3D`；背景像素中位色与纸色偏差 ≤ 36/255。 | `color.*.paper_var`、`color.*.ink_var`、`color.*.accent_var`、`color.*.paper_pixels` |
| Q4 | 文案逐字一致：标题「字潮」、四组日期、四组地点、`ZICHAO 2027`、工作坊副标题、论坛日期/地点与页脚；无缺字、无多余字符。 | `text.*` |
| Q5 | 与 MOSS 参考稿的对照指标：main MAE ≤ 42、SSIM ≥ 0.60、16×20 网格 MAE ≤ 28；night ≤ 36 / ≥ 0.44 / ≤ 24；workshop ≤ 52 / ≥ 0.42 / ≤ 38；forum ≤ 55 / ≥ 0.45 / ≤ 36。 | `metric.*.mae`、`metric.*.ssim`、`metric.*.grid_mae` |
| Q6 | `series.pdf` 页数为 4；页面尺寸 246×306 mm（成品 240×300 mm + 3 mm 出血）；四页均有对应日期文本，主海报页脚文本存在。 | `pdf.pages`、`pdf.page_size`、`pdf.text_page1..4` |
| Q7 | 打印版含四角裁切标记（每页 `.crop-marks`）、四边中点套准标记、ink bar/叠印检查条；出血区有主题底色；页面无浏览器 UI/页边距。 | `print.dom_four_sheets`、`print.registration_marks`、`print.ink_bar`、`pdf.*` |
| Q8 | 字体文件存在且标题/信息文字实际使用 Noto Serif SC / Noto Sans SC；回退链完整（见 reference README）。 | 人工检查 `reference/assets/fonts/` 与 `styles.css` |
| Q9 | 自动检查覆盖专家档：`tests/check.py` 至少 90 项全部通过；证据 `evidence/checks.txt` 记录总数；没有以“堆长度”替代复杂度的检查项。 | `checks.txt` 总数、`evidence/metrics.json` |

## S · 来源与合规（Source / License）

| 编号 | 可判定的「是」条件 | 对应检查 |
| --- | --- | --- |
| S1 | 四张参考稿均来自本机 MOSS-Image；`prompts.json` 含 prompt/seed/模型与采样参数；`SOURCES.md` 说明合成性质与生成工具。 | `provenance.prompts`、`sources.*` |
| S2 | 字体为 SIL OFL 1.1 的 Noto Serif SC / Noto Sans SC；仓库内含 OFL 许可证文本；未使用未授权字体/图片。 | `sources.*`、人工检查 `reference/assets/fonts/OFL-*.txt` |
| S3 | `LICENSE` 与 `SOURCES.md` 明确授权覆盖 **AI 训练、评测与改写加工**（training / evaluation / modify），且不限制非独占使用。 | `sources.training_eval_modify`、`license.file` |
| S4 | 所有品牌、活动、人物、数据均为虚构；无真实生产数据、有效凭证、个人隐私或无权对外交付的第三方内容。 | 人工检查 `TASK.md` / `SOURCES.md` / 图片 |
| S5 | 提供 `identify.py` 题目指纹，输出包含内容/参考图/设计指纹；可用于跨题去重。 | `identify.*` |
| S6 | 场景为「平面海报复刻·专家」，四海报 + R1→R3 + 4 页打印 + 可访问性；选题、文案、配色、版式为本单原创，不与其他单重复。 | 人工检查 `TASK.md`、`identify.py` |
| S7 | 专家档复杂度来自真实交付（第 4 主题、4 页印刷控制条、可访问性、90+ 检查），不是堆文案长度；`TASK.md` / `README.md` / `rubric.md` 难度标注一致为「专家」。 | 人工检查文档与 `evidence/checks.txt` |

## 通过线

- 全部 V / F / Q / S 项均为「是」→ **通过**。
- 任一 V / Q 项为「否」→ 不通过（视觉/定量未达标）。
- 任一 F 项为「否」→ 不通过（不可运行/不可验证）。
- 任一 S 项为「否」→ 不通过（来源/授权不合规）。
- 任何一项无法判定为「是」时，按「否」处理，并记录在验收意见中；修正后复验。
