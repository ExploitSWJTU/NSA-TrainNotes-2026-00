# SWJTU NSA 2026 培训 Part0（Linux 入门）

SWJTU NSA 2026 新生培训 Part0 幻灯片源码与配套练习。

```bash
uv sync    # 同步依赖
uv run dev # 启动开发预览
uv run pdf # 导出 PDF 到 dist/talk.pdf
```

浏览器访问 `http://127.0.0.1:8000/` 即可预览（导出 PDF 请访问 `http://127.0.0.1:8000/?print-pdf`）。

## 配套练习

- 练习仓库作为 Git Submodule 挂载在 `lab/linux101-lab/`（对应仓库：[ExploitSWJTU/NSA-TrainNotes-2026-00](https://github.com/ExploitSWJTU/NSA-TrainNotes-2026-00)）。

## 致谢与上游源码

- 幻灯片构建工具基于开源项目 **[zweix123/jyyslide-md](https://github.com/zweix123/jyyslide-md)**（保留于 `tools/jyyslide-md/`，对项目做了部分修改与精简，仅保留运行时所需源码与 `License`）。

## 开源协议

- 本仓库主体代码与课件源码采用 **[GNU Affero General Public License v3.0 or later (AGPL-3.0-or-later)](./LICENSE)** 开源。
- `tools/jyyslide-md/` 保留其上游 **[MIT License](./tools/jyyslide-md/License)**。
- 幻灯片图片与第三方素材版权说明见 [slides/img/COPYRIGHT.md](./slides/img/COPYRIGHT.md) 与 [slides/img/zhaxia/COPYRIGHT.md](./slides/img/zhaxia/COPYRIGHT.md)。
