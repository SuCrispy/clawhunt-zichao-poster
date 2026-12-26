# 字潮 ZICHAO 2027 · 平面海报复刻（Visual Coding · 专家）

> 题目包类型：ClawHunt B1 Visual Coding 数据采集 · 参考设计复刻 · 平面海报复刻  
> 难度：专家  
> 画布：1024 × 1280（4:5）  
> 交付：可运行、可交互、可渲染的网页参考成品 + 完整题包（原始需求 / 输入素材 / 参考成品 / rubric）  
> 所有品牌、活动、人物、数据均为虚构；素材授权覆盖 AI 训练、评测与改写加工。

## 0. 背景

「字潮 ZICHAO 2027 城市字体艺术周」是虚构的城市字体活动，主视觉是一组四张 4:5 平面海报：

- **主海报**：米白纸张、黑色「字」与朱红「潮」、日期与地点；
- **夜场**：午夜蓝底、荧光青与米白；
- **工作坊**：钴蓝与米白、超大标题、工作安排与发布地点；
- **论坛**：深墨绿底、米白与琥珀橙、几何无衬线标题，日期与地点位于画面下部。

设计部已经给出四张锁定参考稿（`input/reference/poster-*.png`）、内容数据（`input/content.json`）、生成记录（`input/reference/prompts.json`）和版式规范（`input/design-brief.md`）。请用**代码**复刻这组海报，并交付一个可运行、可交互、可打印的参考实现。

> 参考稿是本地 MOSS-Image 合成的设计稿，底部少量小字带有 AI 生成瑕疵。**所有文案以 `input/content.json` 为准**：不要复制错字，按 `input/design-brief.md` 修正。参考稿只作为设计与版式依据；默认画面不得把参考位图直接贴进网页或 PDF（overlay 对照模式除外）。

## 1. 需求演进

### R1 · 首轮委托（2027-02-18，邮件）

> 我们先把主海报做成网页版：4:5，1024×1280，米白底、黑「字」红「潮」、日期「2027.03.12—03.21」、地点「上海·西岸艺术中心」。字体用重宋标题 + 粗黑体信息。要能直接打开，方便设计部在屏幕上审版；先做这一张。

### R2 · 评审反馈与改稿（2027-02-21，已被 R3 扩展）

> 主海报方向可以，但艺术周不止一张海报。请按下面改：
>
> 1. 扩成 **三张系列**：主海报 / 夜场 / 工作坊。三张共用版式系统与标题字重，配色和版式按 `input/reference/` 的三张参考稿执行；夜场日期是「2027.03.19 19:30」、地点「上海·西岸艺术中心·穹顶厅」；工作坊日期是「2027.03.15—03.18」、地点「上海·西岸艺术中心·B1 工坊」。
> 2. 页面要能**切换三张海报**，并提供 **overlay 对照**（叠加参考稿）和**网格参考线**开关；默认画面不得包含参考位图。
> 3. 参考稿底部有 AI 生成错字，文案一律以 `input/content.json` 为准；主海报页脚请使用「ZICHAO 2027 / SHANGHAI · WEST BUND」与「ZICHAO 2027 / 03.12—03.21」。
> 4. 三张海报都要能**打印/导出 PDF**：成品 240 × 300 mm（4:5），四边各 3 mm 出血，带裁切标记；PDF 共 3 页（R3 已扩展为 4 张 / 4 页，并增加套准标记与 ink bar）。
> 5. 参考稿中三张海报的版式、栅格、字号、颜色、页脚位置以 `input/design-brief.md` 和 `input/reference/` 为准；允许使用随包提供的 OFL 字体（Noto Serif SC Black / Noto Sans SC），不要引用未授权字体或素材。
> 6. 参考页必须**零依赖、零构建、无外链网络请求**；打开 `reference/index.html` 即可运行。

### R3 · 专家升级（2027-02-25，现行口径）

> 主视觉方向通过。设计部决定把系列扩到四张，并把印刷、可访问性与验证标准提到专家档：
>
> 1. 新增第 4 张 **论坛**：日期「2027.03.20 14:00」，地点「上海·西岸艺术中心·主论坛」；配色/版式按 `input/reference/poster-forum.png` 执行；页面增加第 4 主题与快捷键 `4`。
> 2. 印刷升级：PDF 改为 **4 页**（main / night / workshop / forum）；除四角裁切标记外，增加四边中点套准标记（registration marks）与每页纸/墨/专色/叠印检查条（ink bar + overprint）；页面仍为 246×306 mm（240×300 mm 成品 + 3 mm 出血）。
> 3. 可访问性升级：主题按钮使用 `tablist`/`tab` 语义；键盘 `1–4` / `G` / `O` 可用；提供 `:focus-visible` 样式与 `prefers-reduced-motion` 支持。
> 4. 验证升级：`tests/check.py` ≥ 90 项，覆盖 4 主题渲染、4 张参考稿、4 页 PDF、套准标记、ink bar/叠印、可访问性 CSS/DOM、内容同步与无外链。
> 5. 其余 R2 要求（overlay、零依赖、来源授权、rubric 等）继续适用；`TASK.md`、`README.md`、`rubric.md` 的难度标注统一为「专家」。

### 本轮最终交付目标

按 R3 与 `input/design-brief.md` 完成 `reference/` 中的可运行参考实现：

1. `reference/index.html`：交互式系列预览页，支持四主题切换、overlay 对照、网格开关、PDF 链接与快捷键 1–4；
2. `reference/src/styles.css`、`reference/src/app.js`、`reference/src/content.js`（由 `input/content.json` 生成）；
3. `reference/tools/export_pdf.py`：导出 4 页印刷 PDF（240×300 mm 成品 + 3 mm 出血 + 裁切/套准标记 + ink bar）；
4. `reference/out/series.pdf`：已导出的 PDF；
5. `reference/README.md`：运行、导出、字体与素材来源、已知限制；
6. `tests/check.py` 与 `evidence/`：≥90 项可重复验证的检查与实测证据。

## 2. 输入素材

| 文件 | 用途 |
| --- | --- |
| `input/reference/poster-main.png` | 主海报参考稿（1024×1280） |
| `input/reference/poster-night.png` | 夜场参考稿 |
| `input/reference/poster-workshop.png` | 工作坊参考稿 |
| `input/reference/poster-forum.png` | 论坛参考稿（专家版第 4 张） |
| `input/reference/prompts.json` | 参考稿的 MOSS 生成记录（prompt / seed / 模型版本） |
| `input/content.json` | 文案、日期、地点、配色、主题数据的唯一来源 |
| `input/design-brief.md` | 版式、栅格、字体、颜色、打印与验收规范（锁定口径） |
| `input/README.md` | 数据字典与素材说明 |

## 3. 交付物与接口约定

- **画布**：`reference/index.html?export=1&theme=main|night|workshop|forum` 输出 1024×1280 的无 UI 画面；默认页面为可交互预览。
- **主题**：`data-theme="main|night|workshop|forum"`；主题数据来自 `input/content.json`，经 `reference/tools/sync_content.py` 生成 `reference/src/content.js`。
- **默认画面**：不得包含 `input/reference/` 位图（overlay 关闭时不可见）；overlay 只在打开对照时显示参考图。
- **字体**：`reference/assets/fonts/` 内的 Noto Serif SC Black、Noto Sans SC Regular/Bold（SIL OFL 1.1）；可回退到系统字体，但须写明。
- **打印**：`@page { size: 246mm 306mm; margin: 0 }`；成品 240×300 mm，出血 3 mm，裁切标记、套准标记与 ink bar；4 页，顺序 main / night / workshop / forum。
- **网络**：零外部请求；`file://` 可直接打开，也可用 `python -m http.server`。
- **唯一性**：本包为原创选题；`identify.py` 输出题目指纹，供跨题去重。

## 4. 环境与依赖

- 参考页：任意现代 Chromium / Edge；无需 Node 构建。
- 检查 / 导出：Python 3.11+、Playwright（Chromium 或 Edge）、Pillow、NumPy、pypdf；`pytest` 不需要。
- 本机实测：Windows 11、Edge（Playwright channel=msedge）、Python 3.12、Playwright 1.65、Pillow / NumPy / pypdf。
- 字体文件已随 `reference/assets/fonts/` 提供；构建/检查不联网。

## 5. 验收

验收方按 `rubric.md` 逐项判定（每项为「是 / 否」，全部为「是」即通过），并用 `python tests/check.py`（≥90 项）、`python reference/tools/export_pdf.py`、pypdf 与关键帧/像素测量复核。`input/design-brief.md` 中的画布、字号、颜色、字体、打印与可访问性规格均为验收依据。

## 6. 素材与授权约定

- 参考海报由本机 MOSS-Image 生成，全部为虚构内容，不得加入真实人物、真实品牌、真实生产数据、联系方式或凭证。
- 参考稿、题面、数据、设计规范与参考实现均为本题原创；授权覆盖 AI 模型训练、评测与改写加工；详见 `SOURCES.md` 与 `LICENSE`。
- 交付物不得包含未获授权的第三方素材；字体使用 SIL OFL 1.1 授权的 Noto Serif SC / Noto Sans SC，并附许可证。
- 使用任何开源代码或素材，须在 `reference/README.md` / `SOURCES.md` 列明来源与许可证。

## 7. 周期与修改

- 交付期：中标后 48 小时内提交完整公开仓库；平台交付窗口 72 小时。
- 含 2 轮小改：在不改变四张海报的版式结构、数据契约与打印规格的前提下，可调整文案、颜色微调、动效/交互细节与补充自测。
- 改分镜、改数据字段、改接口、换技术栈或新增交付物视为新需求，另行评估。
