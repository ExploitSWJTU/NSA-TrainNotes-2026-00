<img class="center" src="./img/nsa-logo.svg" width="160px">

# SWJTU NSA 2026 培训 Part0

<hr>

> Linux: 从入门到精通(划掉)入土

Powered by: ExploitSWJTU Devs - Oops

<img src="./img/zhaxia/01.webp" style="position:absolute;right:110px;bottom:24px;width:225px;border-radius:12px;opacity:0.92;pointer-events:none;">

---

# 一、走进 Linux 世界

----

## 它诞生在一个跟我们差不多大的学生手里

- **1969 Unix**：贝尔实验室定下极简基调——系统应该小巧、可组合
- **GNU 自由软件**：软件不该是黑盒，人应当有权利阅读、修改和分享它
- **1991 Linus Torvalds**：21 岁的芬兰大二学生在邮件列表写下 *"just a hobby, won't be big and professional"*，顺手写出了 Linux 内核；与 GNU 工具链合体后，一路长成了今天云服务器、Android 手机、超算和安全工具的共同底座

<div style="display:flex;align-items:center;justify-content:center;gap:28px;margin-top:8px;">
  <img src="./img/gnu-logo.svg" width="110px" alt="GNU">
  <span style="font-size:36px;font-weight:bold;">+</span>
  <img src="./img/tux-logo.svg" width="100px" alt="Linux Tux">
</div>

> 严格来说它叫 **GNU/Linux**（今天为了少打四个字母简称 Linux（有人可能不乐意听这个，你说是吧 RMS））。

----

## Linux 的基本构造

从底层到你敲下的每一行命令，可以简化为 4 层：

| 层级 | 负责什么 | 你能感知到的例子 |
|---|---|---|
| **应用程序 & 文件树** | 你的代码、配置与日常软件 | `python3`、`/etc`、`~` |
| **Shell & GNU 工具链** | 翻译你的命令、提供基础小工具 | `bash`、`ls`、`cat`、`chmod` |
| **Linux 内核（Kernel）** | 管硬件、内存、进程、网络与文件 | 一切系统调用的幕后大管家 |
| **物理机 / 虚拟机 / WSL** | 承载内核运行的硬件或虚拟化底座 | **日常上层操作几乎完全一致** |

<hr>

<div style="display:flex;align-items:center;justify-content:space-between;gap:20px;">
<div markdown="1" style="flex:1;">

> 学一遍，全通用：WSL2、虚拟机（后续细分方向会用到哦）、云服务器与 Linux 真机在日常命令行操作上几乎完全一致。

</div>
<img src="./img/zhaxia/02.jpg" style="width:172px;border-radius:12px;flex-shrink:0;">
</div>

----

## 为什么和 Windows 这么不一样？

| 维度 | Windows（家用轿车） | Linux（一盒乐高积木） |
|---|---|---|
| 使用方式 | 封好引擎盖，开箱即用 | 小工具各自做好一件事，自由拼装 |
| 扩展方式 | 依赖厂商提供的图形按钮 | 用**管道 `\|`** 把命令串成自动化流水线 |
| 系统抽象 | 注册表 + 各自独立的界面 | **一切皆文件**：文档、设备、系统状态都能统一读写 |

<hr>

> **人会累，机器不会**：程序员三大美德——**懒惰（Laziness）、急躁（Impatience）、傲慢（Hubris）**，能用一行命令自动化绝不点一百次鼠标。

----

## 不止是黑框：极致的自由与可定制

- 从字体、配色、状态栏到平铺窗口与快捷键，**电脑不再是厂商规定长什么样就长什么样**
- 今天先学会在黑框里站稳，以后你可以把它折腾成任何你想要的样子

----

## 自由定制示例（Ricing）

<img class="center" src="./img/Ricing.webp" width="880px">

---

# 二、像工程师一样思考

----

## 同一个程序的两张脸：GUI vs CLI

图形界面（GUI）和命令行（CLI）不是两种不同的东西，而是**同一个程序的两种操作方式**：

| 你在图形界面点的 | 在命令行里对应的 | 典型例子 |
|---|---|---|
| 打开文件夹 / 看文件 | 工作目录与列表 | 文件管理器 ↔ `pwd` / `ls` / `cd` |
| 勾选界面里的选项 | 命令参数 / 配置文件 | 设置面板 ↔ `--help` / `~/.bashrc` |
| 框选输入 / 弹窗报错 | 标准输入 / 输出 / 退出码 | 文本框 ↔ `stdin` / `stdout` |

<hr>

> 为什么工程与安全方向偏爱 CLI？
--
> - <del>当嘉豪（</del>
<img class="center" src="./img/hack.jpg" width="220px">
--

> 熟练后更高的操作效率

--

> 在没有桌面环境的时候，电脑依然在**正常的运行！**

--

> 以及自动化！

----

## CLI vs GUI 实景对照

<img class="center" src="./img/GUIvsTUI.webp" width="900px">

----

## 现代软件工程通识（1）：Git 与 构建

- **Git（代码时光机与搬运工）**：
  - 写代码会不断修改、回退、协作，Git 负责记录每次变更；`git clone <地址>` 就是把远程项目连历史一起拉到本地。
- **构建 Build（源码是怎么变成可运行程序的？）**：
  - 真实项目往往包含依赖检查、环境准备、编译等多个步骤；它们写进 **`Makefile`** 说明书，以后只需一句 **`make`** 一键执行。

<img class="center" src="./img/Git-branch.png" width="760px">

----

## 现代软件工程通识（2）：权限与软件分发

<div style="display:flex;align-items:center;gap:24px;">
<div markdown="1" style="flex:1;">

- 为什么不能随便直接运行文件？
  - Linux 把文件权限拆成读（`r`）、写（`w`）、执行（`x`）；刚下载的脚本默认没有 `x` 权限，防止误触运行未知程序，`chmod +x` 即贴上“允许运行”标签。
- 为什么不去官网下载 `.exe` 点下一步？
  - Linux 靠 软件源（Repo/Mirror）+ 包管理器（如 `apt`、`pip`）统一分发与更新软件；把国外默认源换成国内高校镜像站，下载就能飞起来。

</div>
<img src="./img/RWX.png" style="width:340px;border-radius:8px;flex-shrink:0;">
</div>

---

# 三、从零跑通一个项目

----

## 今天的实战目标

尝试把前面聊到的世界观与工程概念串起来，独立跑通一个陌生项目的完整链条：

```
拿代码 → 看懂说明 → 装依赖/环境 → 构建 → 运行出结果
```

<hr>

- **Mac / Linux 同学**：Well... You've already done with it. 你们已经自带原生终端，跳过下一页 WSL 启动步骤即可

----

## 第一步：打开终端进入 WSL

1. 课前已按群公告装好 **WSL2 + Ubuntu 26.04**
2. 打开 **Windows Terminal**（或开始菜单搜 `Ubuntu 26.04`），新建标签页选择 `Ubuntu-26.04`
3. 看到类似下面的提示符，说明你已经身处 Linux：

```bash
rikka@DESKTOP:~$
```

<img class="center" src="./img/Terminal-Ubuntu.jpg" width="760px">

---

# 第 1 关：从 0 获取一份代码？！

<p style="font-size: 20px">我要成为 Git 糕手！.jpg</p>

----

## 操作与翻车｜文件去哪了？

### 操作要求

拿到协会的 Git 仓库链接，想在终端里拉取并查看内容：

```bash
git clone https://gitee.com/weedy233/nsa-train-notes-2026-00
# 有代理环境的可以使用下面这条，否则请直接使用上面这条。两命令效果一致，二选一操作即可
# git clone https://github.com/ExploitSWJTU/NSA-TrainNotes-2026-00-lab
ls
```

--

<div class="err-box" style="display:flex;align-items:center;justify-content:space-between;gap:16px;">
<div markdown="1" style="flex:1;min-width:0;">

```text
fatal: unable to access 'https://github.com/...': Failed to connect
或者：不知道文件下到了哪个目录，C 盘桌面还是 Linux 里？
```

</div>
<img src="./img/zhaxia/03.webp" style="width:158px;border-radius:10px;flex-shrink:0;">
</div>

--

### 问题所在

- **我在哪？** 每个终端窗口都有一个**当前工作目录（cwd）**，命令默认只看当前目录
- **文件树有 5 个关键位置**：`/`（根）、`~`（家目录，**代码放这里**）、`/etc`（配置）、`/usr`（程序）、`/mnt/c`（Windows C 盘）
- **路径表达**：`/` 开头是绝对路径；`.` 当前目录、`..` 上级目录、`~` 家目录

<div class="warn-box" markdown="1">

⚠️ **不推荐**：把代码放进 `/mnt/c`（Windows 桌面）——跨系统读写极慢且权限行为异常。

</div>

----

## 解决｜回到家目录、拿到代码

### 1. 确认位置并回到 `~`

```bash
pwd                 # 看自己当前在哪
cd ~                # 回到 Linux 家目录
ls -la              # 列出所有文件（含隐藏文件）
```

--

### 2. 拿到代码并看结构

<div style="display:flex;align-items:center;justify-content:space-between;gap:20px;">
<div markdown="1" style="flex:1;min-width:0;">

```bash
git clone https://gitee.com/weedy233/nsa-train-notes-2026-00
cd linux101-lab
git log --oneline -5
```

</div>
<img src="./img/zhaxia/05.webp" style="width:172px;border-radius:12px;flex-shrink:0;">
</div>

--

### 3. 另一条路径：使用源码压缩包
如果 Clone 失败也可以下载群里发送的压缩包并解压

先从 QQ 中点击下载 tar.gz 文件到本地，然后进入 Linux 命令行中操作：

```bash
tar -xf /mnt/c/Users/<你的Windows用户名>/Downloads/linux101-lab.tar.gz
cd linux101-lab
```

----

## 通过与新坑｜先读 README，再动手

```bash
cat README.md       # 短文件直接打印到终端
less README.md      # 长文件翻页（/关键词 搜索，q 退出）
```

<hr>

> **新坑来了**：照着 `README.md` 敲下第一条构建/运行命令，终端直接报错 `command not found` 或 `Permission denied`……

---

# 第 2 关：找不到命令 & 权限被拒

<p style="font-size: 20px"><del>666还有第二关</del></p>

----

## 操作与翻车｜command not found & Permission denied

### 操作要求

```bash
make
./precheck.sh
```

--

<div class="err-box" markdown="1">

```text
make: command not found
bash: ./precheck.sh: Permission denied
```

</div>

--

### 问题所在

- **系统去哪找命令？** 只去环境变量 `PATH` 列出的目录里找，**不会默认搜当前目录**（所以运行本地脚本要写 `./`）
- **为什么不让直接跑？** Linux 默认新文件没有**可执行权限位（`+x`）**，防止误触运行不明文件

----

## 解决｜装包、查手册、加权限

### 1. 缺工具就装包，忘了用法就自救

> 遇到没见过的命令？试试用 `tldr` 和 `--help` 优雅地 **查询文档**。

<div style="display:flex;align-items:center;justify-content:space-between;gap:20px;">
<div markdown="1" style="flex:1;min-width:0;">

```bash
sudo apt update && sudo apt install tealdeer make
tldr --update         # 首次使用拉取离线速查库
tldr tar              # 替代繁琐的 man，直接看常用例子
tar --help            # 或用程序自带帮助
```

</div>
<img src="./img/zhaxia/06.webp" style="width:172px;border-radius:12px;flex-shrink:0;">
</div>

<div class="warn-box" markdown="1">

⚠️ **安全提示**：`sudo` 拥有最高管理员权限，切勿直接运行来路不明的 `curl ... | sudo bash`。

</div>

--

### 2. 补上可执行权限再运行

```bash
chmod +x ./precheck.sh
./precheck.sh
```

--

> **新坑来了**：工具装好了，敲下 `make` 开始构建，怎么又报错？或者需要改一行配置，黑框里不知道怎么改……

---

# 第 3 关：构建报错 & 在终端里改文件

<p style="font-size: 20px"><del>“没有日志也没有保存信息，你来问我我也只能给你算一卦.jpg”</del></p>

----

## 操作与翻车｜No rule to make target & 卡死在编辑器

### 操作要求

```bash
make
```

--

<div class="err-box" markdown="1">

```text
make: *** No targets specified and no makefile found.  Stop.
```

</div>

--

### 问题所在

- **`make` 只认当前目录的 `Makefile`**：`Makefile` 里写好了一堆任务（`target: deps` 形状，**能读懂不要求手写**）
- **在终端里改文件**：没有鼠标记事本，打开了 Vim 不知道怎么退出？！（典中典之：如何生成一个随机数.jpg）

----

## 解决与新坑｜进对目录、`code .` 与 `nano`

### 1. 进对目录再用 `make`

```bash
cd ~/linux101-lab     # 确保当前目录里有 Makefile
make                  # 执行默认目标
make clean            # 清理构建产物
make -j4              # 多核并行加速构建
```

--

### 2. 编辑文件两件套

- **主力**：`code .`（VSCode + WSL 插件，直接打开当前目录，内置终端即 Linux）
- **终端救急**：`nano 文件名`（底部自带快捷键提示，`Ctrl+O` 保存，`Ctrl+X` 退出）
- **误入 `vim` 逃生**：连按两下 `Esc`，输入 `:q!` 回车强制退出

--

> **新坑来了**：构建通过，轮到 Python 跑脚本或装依赖包，结果终端报错或进度条卡死不动……

----

## 编辑器实景对照：VSCode vs 终端编辑器

<img class="center" src="./img/editors.jpg" width="880px">

---

# 第 4 关：下包卡死不动（Python 与换源）

----

## 操作与翻车｜pip 报错或 0% 超时

### 操作要求

```bash
pip install requests
```

--

<div class="err-box" markdown="1">

```text
error: externally-managed-environment
ReadTimeoutError: HTTPSConnectionPool(host='pypi.org', port=443): Read timed out.
```

</div>

--

### 问题所在

- **多版本错位**：直接敲 `pip` 可能指向未知 Python；写 **`python3 -m pip`** 才能确保和 `python3` 是同一套环境
- **系统保护**：现代 Ubuntu 禁止直接往系统 Python 装包，需用 **`venv` 虚拟环境**隔离（告别 *"Works on my machine"*）
- **连接超时**：默认海外 PyPI 源在国内直连往往……非……常……慢……

----

## 解决与新坑｜venv 隔离与永久换源

<img src="./img/zhaxia/07.webp" style="position:absolute;right:110px;bottom:24px;width:188px;border-radius:12px;opacity:0.92;pointer-events:none;">

- **什么是“源”（Repo / Mirror）？** 软件包都由官方服务器统一打包分发；所谓**换源**，就是把默认的国外软件商店地址换成**国内高校镜像站**（如清华源）。

--

### 1. 创建虚拟环境（两种方式）

```bash
# 方式 A：手动创建并激活
python3 -m venv .venv
source .venv/bin/activate

# 方式 B：在今天练习里，我们已写进 Makefile，直接敲 `make` 就会自动创建 .venv/
```

--

### 2. 永久换清华源（或临时 `-i`）

```bash
python3 -m pip config set global.index-url https://pypi.tuna.tsinghua.edu.cn/simple
# 临时单次指定：python3 -m pip install -i https://pypi.tuna.tsinghua.edu.cn/simple <pkg>
```

> 顺带一提：`apt` 装系统包同样靠修改配置文件换国内源（见附录）。
> **新坑来了**：pip 飞快了，但遇到必须连 GitHub（`git clone` / `curl`）时，Windows 浏览器秒开，WSL 里却依然卡死……

---

# 第 5 关：宿主机能连，WSL 连不上

----

## 操作与翻车｜Windows 秒开，WSL 超时

### 操作要求

Windows 浏览器能正常打开 GitHub，但在 WSL 终端里：

```bash
curl -I https://github.com
```

--

<div class="err-box" markdown="1">

```text
curl: (28) Failed to connect to github.com port 443 after ... ms: Couldn't connect to server
```

</div>

--

### 问题所在

- **两套网络栈**：即便宿主机开了代理或 TUN 模式，对 Windows 而言 WSL 仍像**局域网里的另一台独立机器**，流量默认不走 Windows 代理

<img class="center" src="./img/wsl-network.svg" width="920px">

----

## 解决｜打通 WSL 网络（二选一）

- **路径一（首选）**：在 Windows 用户目录 `%USERPROFILE%\.wslconfig` 启用镜像网络 `networkingMode=mirrored`，重启 WSL 生效
- **路径二（兜底）**：代理软件开启“允许局域网连接”，在 WSL 里设置并写入 `~/.bashrc`：

```bash
export https_proxy=http://<宿主机IP>:<端口>
```

### 一条命令验证通关

```bash
curl -I https://github.com    # 看到 HTTP/2 200 即打通
```

----

## 收口｜日常 CLI 效率件

跑通全链条后，顺手记住这几个高频习惯：

- **管道 `|`**：把上一个命令的输出喂给下一个命令，如 `ls | wc -l`（统计文件数）
- **退出码**：`0` 代表成功，非 `0` 代表出错（`echo $?` 可看上一条命令状态）
- **键盘救命键**：
  - `Tab`：自动补全路径与命令（**敲两下看提示**）
  - `↑` / `↓`：翻历史命令
  - `Ctrl+C`：强行打断卡住的程序
  - `Ctrl+D`：退出当前终端/输入流；`clear`：清屏

---

# 现场实战（~30 min）

----

## H1：Git 仓库一条龙（主作业）

> *"Talk is cheap. Show me the code."* —— Linus Torvalds

从协会仓库克隆题目（链接见群内通知；断网可用离线压缩包 `linux101-lab.tar.gz`）：

```bash
git clone https://gitee.com/weedy233/nsa-train-notes-2026-00
# 有代理环境的可以使用下面这条，否则请直接使用上面这条。两命令效果一致，二选一操作即可
# git clone https://github.com/ExploitSWJTU/NSA-TrainNotes-2026-00-lab
```

```text
git clone → cd → 读 README → 补充依赖/修权限 → 改配置 → make → make run → 拿到单行 flag{...}
```

<hr>

- **要求**：不依赖外网 pip，遇到报错先读提示并用 `tldr` / `--help` 自救
- **验收**：输出单行 `flag{...}`

----

## H2：pip 换源加速（可选，5 min）

配好 pip 国内镜像源，并用单行命令验证配置是否生效：

```bash
python3 -m pip config get global.index-url
```

预期输出包含 `https://pypi.tuna.tsinghua.edu.cn/simple`。

---

# 附录：速查与排错

----

## 常用命令速查表

| 场景 | 命令 | 说明 |
|---|---|---|
| 空间感 | `pwd` / `cd ~` / `ls -la` | 我在哪 / 回 Linux 家目录 / 看全部文件 |
| 读与解压 | `cat` / `less` / `tar -xf` / `unzip` | 看文件 / 翻长文 / 解压包 |
| 装包与自救 | `sudo apt install` / `tldr` / `--help` | 装工具 / 查常用例子 / 看参数 |
| 权限与编辑 | `chmod +x` / `code .` / `nano` | 加执行权 / VSCode 打开 / 终端改文件 |
| 构建与 Python | `make` / `make clean` / `python3 -m pip` | 构建 / 清理 / 装 Python 包 |

----

## 常见卡住点与环境模板

- **WSL 镜像网络**（Windows `%USERPROFILE%\.wslconfig`）：
  ```ini
  [wsl2]
  networkingMode=mirrored
  ```
  改完后在 PowerShell 执行 `wsl --shutdown` 重启生效。
- **Ubuntu `apt` 换清华源**：`sudo sed -i 's|http://archive.ubuntu.com|https://mirrors.tuna.tsinghua.edu.cn|g' /etc/apt/sources.list.d/ubuntu.sources`
- **Mac / Linux 同学**：自带原生终端与类似工具链（Mac 可用 `brew install tealdeer`），跳过 WSL 相关步骤即可。

----

## 延伸阅读与在线工具

- **[tldr inbrowser](https://tldr.inbrowser.app/)**：`tldr` 的在线网页版速查手册，没装 `tealdeer` 或断网前临时想查某个命令的常用例子时，打开浏览器直接搜。
- **[MIT Missing Semester 中文版](https://missing-semester-cn.github.io/)**：《计算机教育中缺失的一课》——本课的灵感来源，系统讲透 Shell、编辑器、Git、调试与工程效率工具，强烈推荐课后按需选读。

鸣谢：五十根炸虾以及她非常有趣的表情包们www