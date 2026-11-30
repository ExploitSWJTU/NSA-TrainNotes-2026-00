# SWJTU NSA 2026 培训 Part0（Linux 入门）

```bash
uv sync    # 同步依赖
uv run dev # 启动开发预览
uv run pdf # 导出 PDF 到 dist/talk.pdf
```

浏览器访问 `http://127.0.0.1:8000/` 即可预览

## 配套练习

- 练习仓库作为 Git Submodule 挂载在 `lab/linux101-lab/`（对应仓库：[ExploitSWJTU/NSA-TrainNotes-2026-00-lab](https://github.com/ExploitSWJTU/NSA-TrainNotes-2026-00-lab)）

## 致谢与上游源码

- 幻灯片构建工具基于开源项目 **[zweix123/jyyslide-md](https://github.com/zweix123/jyyslide-md)**（保留于 `tools/jyyslide-md/`，对项目做了部分修改与精简，仅保留运行时所需源码与 `License`）。
- 幻灯片图片与第三方素材版权说明见 [slides/img/COPYRIGHT.md](./slides/img/COPYRIGHT.md) 与 [slides/img/zhaxia/COPYRIGHT.md](./slides/img/zhaxia/COPYRIGHT.md)。
