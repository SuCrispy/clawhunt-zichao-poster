# reference/ · 参考实现说明

零依赖 HTML / CSS / 原生 JS 的四海报专家版参考实现。打开 `index.html` 即可；不需要 Node、构建工具或网络。

## 快速使用

```bash
# 直接打开（Chromium / Edge）
# file:///.../reference/index.html

# 或本地静态服务器
python -m http.server 8000
# → http://127.0.0.1:8000/reference/index.html

# 无 UI、固定 1024×1280 的导出画面
#   index.html?export=1&theme=main
#   index.html?export=1&theme=night
#   index.html?export=1&theme=workshop
#   index.html?export=1&theme=forum

# 四页打印版（供 export_pdf.py 使用）
#   index.html?print=1
```

页面参数：

| 参数 | 作用 |
| --- | --- |
| `theme=main|night|workshop|forum` | 初始主题 |
| `export=1` | 隐藏 UI，固定 1024×1280，无滚动条 |
| `overlay=1` | 初始打开叠加参考 |
| `grid=0` | 初始关闭网格 |
| `print=1` | 渲染四页打印版（`.print-page`） |

页面交互：主题按钮、`网格`、`叠加参考`、`PDF` 链接；键盘 `1/2/3/4` 切主题，`g` 网格，`o` overlay；`tablist`/`tab` 语义、`:focus-visible`、`prefers-reduced-motion`。PDF 链接指向 `out/series.pdf`。

## 文件

| 文件 | 作用 |
| --- | --- |
| `index.html` | 页面骨架（topbar / stage / printRoot） |
| `src/styles.css` | 全部版式、主题变量、字体、打印 CSS |
| `src/app.js` | 渲染四主题、overlay、主题切换、键盘/可访问性、缩放、打印页、套准/ink bar |
| `src/content.js` | **自动生成**自 `../input/content.json`，不要手改 |
| `tools/sync_content.py` | 生成 `src/content.js` |
| `tools/export_pdf.py` | Playwright 导出 `out/series.pdf` |
| `assets/fonts/` | Noto Serif SC Black / Noto Sans SC（OFL 1.1） |

## 实现结构

- **主题**：`data-theme="main|night|workshop|forum"` 驱动 CSS 变量（`--paper`、`--ink`、`--accent`、网格颜色、颗粒）；`app.js` 从 `content.js` 读取文案/颜色/日期并生成四套版式。
- **主海报**：Noto Serif SC Black 巨字「字潮」（黑/朱红）、Noto Sans SC Bold 日期/地点、细网格、左右页脚、纸纹。
- **夜场**：午夜蓝底、青/米白标题、`ZICHAO 2027`、日期/地点、SVG 抽象图形与弧线、浅青网格。
- **工作坊**：钴蓝超大出血标题、米白文字带（`ZICHAO 2027` + 副标题）、底部工作安排/发布地点 + 4×4 网格图标、蓝色细网格。
- **论坛（专家版第 4 张）**：深墨绿底、米白/琥珀橙；Noto Sans SC Black 几何巨字；底部日期 `2027.03.20 14:00` / 地点 `上海·西岸艺术中心·主论坛`；无页脚。
- **overlay**：默认 `opacity: 0` 的参考图 `<img>`；打开后约 0.48 不透明度覆盖，用于与 MOSS 参考稿逐张对照。默认画面不使用参考位图。
- **数据**：`content.json` 是唯一来源；`sync_content.py` 生成 `content.js`；`tests/check.py` 校验二者一致。
- **打印**：`app.js` 在 `?print=1` 时渲染 4 个 `.print-page`；每页 246×306 mm（240×300 mm 成品 + 3 mm 出血）+ 四角裁切标记 + 四边中点套准标记 + 纸/墨/强调色与 `OP` 叠印 ink bar；`export_pdf.py` 用 Edge/Chromium 的 `page.pdf` 输出。打印版省略屏幕纸纹（`@media print .grain { display:none }`），并把主海报页脚上移到可打印区（Chromium 打印路径的行为，屏幕版仍在原始位置）。

## 字体

- 标题：Noto Serif SC Black（`assets/fonts/NotoSerifSC-Black.otf`）
- 信息文字：Noto Sans SC Regular / Bold（`assets/fonts/NotoSansSC-*.otf`）
- 回退：`"Noto Serif SC", "Noto Serif CJK SC", "Source Han Serif SC", "SimSun", serif`；`"Noto Sans SC", "Helvetica Neue", Arial, sans-serif`。
- OFL 许可证随字体提供；见 `assets/fonts/OFL-*.txt`。

## 已知限制

- 只面向 Chromium / Edge；Firefox / Safari 未逐像素验证。
- PDF 为 sRGB，不是印厂 CMYK；未做 ICC 转换。
- 主海报页脚在打印版（`@media print`）上移，以避开 Chromium 在缩放/绝对定位打印页上的底部裁剪；专家版增加第 4 页后，工作坊页脚也做同样的打印上移（屏幕版保持 `bottom: 48px`，与参考稿对应）。这是打印路径的保护，不是版式改动。
- 参考稿为 MOSS 生成，字体细节、纸纹和抽象图形细节与纯代码复刻不会逐像素相同；`tests/check.py` 的容差与 `rubric.md` 的阈值面向“可接受复刻”。 
- 工作坊参考稿底部存在 AI 生成错字，按 `input/content.json` 使用「B1 工坊」；论坛参考稿无页脚。
- ink bar / 套准标记 / 叠印块是**可验证的印刷控制模拟**，不代表已完成真实印厂 CMYK/专色分色；专家档的印刷复杂度以 4 页、控制条、套准标记与 PDF 检查为准。

## 重新生成与检查

```bash
python tools/sync_content.py       # content.json → src/content.js
python tools/export_pdf.py         # → out/series.pdf
python ../tests/check.py           # 截图/对比/PDF/证据
```

`export_pdf.py` 默认用 Playwright 的 `msedge` 通道；如本机只有 Chrome，可传 `--browser chrome`。
