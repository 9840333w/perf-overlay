# 性能悬浮窗

Lightweight transparent performance overlay for Windows games — live CPU/GPU temperature, usage, memory and FPS on top of the game.

面向游戏的实时性能叠加层：背景全透明，字号可以很小，按住文字即可拖动定位，显示哪几项自己勾选，
标签与数值分色显示（例如「CPU温度：`80℃`」两段颜色不同）。

窗口无底板、不抢焦点、支持鼠标点击穿透，不会遮挡操作。程序不联网、不设置开机自启；
系统缺少 PawnIO 内核驱动时会提示是否安装随包附带的官方安装器（可选，后台进行），
其余不写注册表、不安装服务。退出后温度采集与帧率子进程立即全部释放，删除目录即为彻底卸载
（已安装的 PawnIO 可在「应用和功能」中单独卸载）。

## 效果预览

默认六项、竖排、8 磅字号，桌面空闲时的实际显示：

![悬浮窗实际效果](docs/overlay-preview.png)

## 下载与版本

| 版本 | 获取方式 | 说明 |
|---|---|---|
| 免安装 exe 版 | [Releases](https://github.com/9840333w/perf-overlay/releases/latest) 中的 `perf-overlay-portable-v1.0.8.zip` | 解压双击 `性能悬浮窗.exe`，目标电脑无需安装 Python（压缩包约 15 MB，解压后约 36 MB） |
| 脚本版（本仓库内容） | [Releases](https://github.com/9840333w/perf-overlay/releases/latest) 中的 `perf-overlay-script-v1.0.8.zip`，或直接下载仓库 ZIP、`git clone` | 需要 Python 3.10 及以上，便于阅读与修改源码 |

两个版本功能一致，配置互相独立，各自在自己的目录下生成 `config.json`。

## 快速开始

脚本版：

1. 双击 `安装依赖.bat`（首次使用执行一次，安装 psutil、pythonnet、pywin32、pillow）。
2. 双击 `启动.bat` 即可使用。
3. 需要 CPU 频率、CPU 功耗或驱动级 CPU 温度时改用 `启动(管理员).bat`，在 UAC 中选择「是」。

exe 版：双击 `性能悬浮窗.exe`，在 UAC 中选择「是」。提权要求已写入程序清单，每次启动都会请求管理员权限，
目的是优先取得驱动级 CPU 温度；热区计数器本身不需要管理员权限，所以脚本版在普通权限下也能看到 CPU 温度。
首次启动若缺少 PawnIO，会弹窗说明并询问是否安装；选择安装后后台进行，不阻塞悬浮窗，装完重启本程序生效。
启动时也可以选择「不再提示」，之后可在 设置 → 显示项 → PawnIO 温度驱动 里手动安装。

首次运行如果没有看到悬浮窗，检查系统托盘（Windows 11 上可能被收进通知区域的折叠菜单）。

## 显示项目

默认开启六项：CPU 温度、CPU 占用率、GPU 温度、GPU 占用率、内存、帧率。
另有 CPU 频率、CPU 功耗、显存、GPU 功耗四项，在设置 → 显示项中勾选。
取不到的项目一律显示 `--`，不影响其余项目。

## 操作

| 动作 | 方式 |
|---|---|
| 打开设置 | 右键悬浮窗任意位置；或托盘图标左键；或 `Ctrl+Alt+SHIFT+C` |
| 移动位置 | 按住悬浮窗上的文字拖动；或设置中的移动模式、四角锚点、X/Y 坐标 |
| 调整字号 | 鼠标滚轮；或 `Ctrl+Alt+=` / `Ctrl+Alt+-` |
| 显示项与颜色 | 设置 → 显示项（色块点一下换色） |
| 横排项目间距 | 设置 → 外观 → 横排项间距 |
| 显示 / 隐藏 | `Ctrl+Alt+H`；或托盘图标双击 |
| 鼠标点击穿透 | 设置 → 位置与热键；或 `Ctrl+Alt+SHIFT+P` |
| 退出 | 设置面板右下角「退出程序」；或托盘右键 → 退出 |

背景全透明用的是抠色（color key），Windows 只把绘制了内容的像素交给鼠标，空白处会穿透到下层窗口，
所以直接拖动需要按住文字本身。需要精确摆位时用设置里的「移动模式」——整块临时变成深色底板，随便拖，
再点一次存好位置回到全透明。位置每次都会写进 `config.json`。

设置面板共五页：显示项、外观、帧率与采样、位置与热键、状态。详细参数见 [使用说明.md](使用说明.md)。

文字描边默认开启，即在笔画外垫 1px 暗边，亮画面上更清晰；如果觉得大字号下笔画显脏，可以在 设置 → 外观 → 颜色 里取消勾选「文字描边」，关掉后阴影颜色一并停用。

<table>
<tr>
<td width="470"><img src="docs/settings-items.png" alt="设置面板：显示项"></td>
<td width="470"><img src="docs/settings-appearance.png" alt="设置面板：外观"></td>
</tr>
<tr>
<td align="center">显示项：勾选项目、逐项数值颜色、紧凑标签、超阈值变红、CPU 温度来源</td>
<td align="center">外观：字号、行距、横排项间距、透明度、排列方式、背景、温度单位、内存显示方式、文字描边开关与实时预览</td>
</tr>
</table>

## 字号与清晰度

宋体内置的点阵位图只覆盖一小段像素尺寸，超出这段就会改用轮廓加灰度抗锯齿，这是系统渲染该字体的固有行为。
在 125% 显示缩放下实测（统计笔画边缘的半过渡像素占比）：

| 字号 | 6 磅 | 7 磅 | 8–10 磅 | 11 磅 | 12–14 磅 |
|---|---|---|---|---|---|
| 边缘过渡像素占笔画 | 84% | 4% | 0% | 94% | 92–94% |

也就是说 **7–10 磅最锐利**（8–10 磅完全没有过渡像素），小于 7 磅或大于 10 磅都会偏软。
如果觉得字发糊，先把字号调回 7–10 磅（滚轮即可调整），再考虑关闭文字描边——描边只在抗锯齿区间会加重这种
感觉，点阵区间不受它影响。字号超过 10 磅后的柔和边缘属于字体渲染特性，不是取色、描边或透明背景造成的问题。

置顶是自愈的：程序每 2 秒沿 z 序检查一次，只要发现有窗口（包括其他同样是「置顶」的窗口）实际挡住自己，
就立即把自己重新插到它上面，不需要手动设置。
如果长时间仍看不到悬浮窗，一般是独占全屏的游戏独占了显示输出，把游戏改成无边框窗口即可。

## 数据来源

| 项目 | 来源 | 权限 |
|---|---|---|
| CPU 占用率、内存 | psutil（系统接口） | 不需要 |
| GPU 温度、占用率、显存、功耗 | LibreHardwareMonitorLib，进程内调用厂商驱动接口 | 不需要 |
| CPU 温度 | LibreHardwareMonitorLib 驱动读数；不可用时改用 ACPI 热区温度（系统性能计数器） | 驱动读数需要管理员；AMD 平台还需要 PawnIO 2.2+，热区不需要 |
| 帧率 | Intel PresentMon 子进程，按 ETW 逐帧统计呈现事件 | 不需要 |

帧率按目标进程的实际呈现次数计算，窗口、无边框窗口与独占全屏都能统计；默认跟随前台窗口进程，
可改为跟随当前出帧最多的进程。画面静止时帧率为 0 属于正常情况。

热区读数优先走系统性能计数器（win32pdh），普通权限即可读取，也不依赖 WMI 服务；个别系统没有该计数器时自动回退到 WMI 的 `MSAcpi_ThermalZoneTemperature`（需要管理员权限）。
部分平台在 Windows 11 下无法加载 ring0 硬件监测驱动，此时 CPU 温度自动改用热区数值。
AMD 平台（Ryzen 等）的驱动级 CPU 温度依赖 PawnIO 内核驱动：内置的 LibreHardwareMonitor 0.9.6
在未安装 PawnIO 时会返回恒定的 0℃，程序会立即判定为无效并在状态页写明原因，不会把它当成真实温度。
PawnIO 是独立组件，安装器随程序分发在 `vendor\pawnio\PawnIO_setup.exe`（官方数字签名，版本 2.2.0）。
启动时若检测到未安装或版本低于 2.2，悬浮窗出现后会弹窗询问是否安装（默认「提示我」，可在设置中改为
「自动安装」或「不处理」）。安装过程在后台进行，不阻塞悬浮窗；装完重启本程序生效。安装失败的版本不会
每次启动反复重试，可在设置中手动重装。脚本版在普通权限下不会安装，状态页会提示改用 `启动(管理员).bat`。
安装过的 PawnIO 可在「应用和功能」中单独卸载。
热区温度与 CPU 封装温度不完全等价，通常略低且变化更平缓，适合作为趋势参考。
任何一次读取失败、或读到 0℃ / 超范围值都会立即显示 `--`，不会继续显示上一次的历史数值；
ACPI 热区连续 90 秒、LHM / nvidia-smi 传感器连续 5 分钟一个数不变，同样按无数据处理。
可在设置 → 显示项 → 「CPU 温度来源」中强制指定驱动 / 热区 / 关闭。

### 不同机器的取数差异

| 机器类型 | CPU 温度 | GPU 温度 / 占用 |
|---|---|---|
| Intel + NVIDIA | 驱动读数（管理员）或 ACPI 热区计数器 | LibreHardwareMonitor，取不到时自动改用 `nvidia-smi` |
| AMD + AMD | 能识别 `Core (Tctl/Tdie)` / `CPU (Proximity)` 等命名；驱动级读数需要 PawnIO 2.2+，未安装时改用热区 | 走 LibreHardwareMonitor（AMD 无 nvidia-smi） |
| 只有核显 | 同上 | 占用率取 `D3D 3D`，显存取 `D3D Dedicated Memory`；核显普遍没有温度传感器，该项显示 `--` 属正常 |
| 混合显卡笔记本 | 同上 | 独显空闲休眠时自动改用核显的读数，状态页会写明当前用的是哪块卡 |
| 台式机 / 服务器 | 双路机器只用第一颗 CPU | 与桌面独显相同 |

传感器名称随厂商、型号和库版本变化，程序按「传感器类型 + 名称关键字」匹配并在别名全部落空时
按类型兜底，因此新型号出现新命名时通常仍然有读数；确实取不到的一律显示 `--`，不会补一个猜测值。

首次启动时硬件驱动初始化在各机器上快慢差别很大（几百毫秒到十几秒），这段时间界面照常显示
CPU 占用率与内存，其余各项先显示 `--`，探测完成后自动出数——这期间不会卡住窗口。

数据源的健壮性按下面三条保证：任何一路硬件调用都放在独立线程里，主循环只取上一次成功的结果，
所以某一路变慢或挂住不会拖累其他项目；某一路本轮刷新失败就不读它的值（库内部有缓存，直接读会得到一个
不再变化的历史数字）；温度类读数中，ACPI 热区连续 90 秒、LHM / nvidia-smi 传感器连续 5 分钟一个数都不变，
判定数据源冻结并显示 `--`，直到它重新变化才恢复。0℃、负值、超过 125℃ 会在进入冻结计时前就直接判为无效读数。
最后一条的依据是实测：本机空闲时（CPU 占用 2%–14%）ACPI 热区在 95 秒内变化了 81 次，最长一次连续相同只有 2 秒——
真实传感器不管负载高低都在抖，所以「纹丝不动」本身就是故障，不需要拿负载当前提。
占用率与 0 值功耗不参与该判定（空闲恒定 0% / 0W 是真实读数）。具体是哪一路出了问题，设置 → 状态 会写明每个硬件的采集状态。

## 已知边界

程序能保证的是「任何一台 Windows 10/11 电脑都能启动、不崩溃，取不到的项显示 `--` 而不是猜测值」，
但无法保证每一台机器的每一项数据都能读出来——这取决于该机器是否向系统暴露了对应的传感器。

以下场景的取数逻辑已通过「假硬件矩阵」在代码层面验证，但尚未在真机上逐一实测，遇到时对应项
显示 `--` 属于预期行为，不是故障：

| 场景 | 预期表现 |
|---|---|
| AMD CPU / AMD 显卡 | 命名规则已适配，通常有读数 |
| 只有核显 | 占用率、显存照常显示；核显普遍没有温度传感器，GPU 温度显示 `--` |
| 混合显卡笔记本（独显休眠） | 自动改用核显读数，状态页会写明当前用哪块卡 |
| 非中文 / 非英文 Windows | 未实测；热区计数器名已按本地化识别，但部分语言的热区对象名可能仍无法识别 |
| 多屏不同缩放 | 未实测，可能影响窗口定位的像素换算 |

CPU 温度依赖驱动读数或 ACPI 热区。AMD 平台 PawnIO 安装失败、且机器不暴露热区时，CPU 温度只能显示 `--`
（这是 Windows 与硬件驱动的限制，程序不会为此补一个猜测值；状态页会写明安装失败原因或当前权限不足）。

某台机器上某项长期显示 `--` 时，打开 设置 → 状态：它会逐条列出每个数据源（驱动、热区、nvidia-smi、
各硬件）的探测结果，据此即可判断是「该机器不支持」还是「被安全软件拦截」。

## 资源占用

以 i5-12500H + RTX 3050 实测：默认六项全开时约 1.4% CPU（其中帧率子进程 0.2%–1.0%），
关闭帧率项后约 0.5%；内存约 174–180 MB，主要来自承载硬件监测库的 .NET 运行时。
不占用 GPU 渲染资源，无网络请求，运行期间不写磁盘。

需要再低可以把 设置 → 帧率与采样 → 采样间隔 从 1000ms 调到 2000ms，并取消不看的显示项。

## 分发前需要知道的三件事

1. **首次运行**：程序没有做代码签名，双击 `性能悬浮窗.exe` 时 SmartScreen 可能提示「Windows 已保护你的电脑」，
   选择「更多信息 → 仍要运行」即可，只有第一次会弹。
2. **安全软件**：这是帧率项最常见的失败原因。硬件监测库加载、ETW 逐帧统计子进程、透明置顶窗口、全局热键
   这几个特征组合容易被误报，建议把整个目录加入白名单。帧率长期显示 `--` 时，先到安全软件的隔离区与拦截日志里
   确认 `vendor\presentmon\presentmon.exe` 有没有被处理掉，设置 → 状态 也会写明是启动失败还是目标未识别。
   程序本身不联网、不写注册表、不设自启；唯一会安装的系统组件是随包的 PawnIO 驱动。
3. **反作弊**：带内核级反作弊的游戏对叠加层与 ETW 会话较敏感，建议先在游戏外运行一段时间确认无误，
   再决定是否在游戏内使用。

独占全屏下部分游戏会独占显示输出，此时任何叠加层都可能不显示，把游戏改成「无边框窗口（Borderless）」
最稳。

## 从源码打包 exe

在脚本版源码目录下执行（Windows 命令提示符）：

```
pyinstaller --noconfirm --clean --windowed --uac-admin --name 性能悬浮窗 --icon assets\tray.ico --noupx ^
  --hidden-import win32timezone --hidden-import win32pdh ^
  --exclude-module PIL --exclude-module numpy ^
  --exclude-module win32ui --exclude-module win32print --exclude-module win32inet ^
  --exclude-module win32clipboard --exclude-module win32trace --exclude-module tkinterdnd2 ^
  --exclude-module pygame --exclude-module aiohttp --exclude-module unittest ^
  --exclude-module setuptools --exclude-module pip perf_overlay.pyw
```

输出是 onedir 包 `dist\性能悬浮窗\`（exe + `_internal\`），把 `vendor\` 与 `assets\` 放在与 exe 同级即可，
不内嵌进单文件包，避免每次运行向临时目录解压。各模块的 `BASE_DIR` 已内置冻结感知写法：
打包后配置、日志与 `vendor\lhm\` 都相对 exe 所在目录解析，脚本版仍相对源码目录解析。

## 许可

本项目源代码采用 [MIT 许可](LICENSE)。随程序分发的第三方组件保持各自原许可，
完整清单见 [THIRD-PARTY-NOTICES.md](THIRD-PARTY-NOTICES.md)，摘要如下：

| 组件 | 用途 | 许可 |
|---|---|---|
| [LibreHardwareMonitor](https://github.com/LibreHardwareMonitor/LibreHardwareMonitor) | 温度 / 占用率 / 功耗采集 | MPL-2.0 |
| [HidSharp](https://github.com/IntergatedCircuits/HidSharp) | USB HID 设备访问（被上项依赖） | Apache-2.0 |
| [Intel PresentMon](https://github.com/GameTechDev/PresentMon) | 帧率逐帧统计 | MIT |
| [PawnIO](https://github.com/namazso/PawnIO) / [PawnIO.Setup](https://github.com/namazso/PawnIO.Setup) | 驱动级硬件访问（随包安装器） | GPL-2.0 |
| [psutil](https://github.com/giampaolo/psutil) | CPU 占用率、内存 | BSD-3-Clause |
| [pythonnet](https://github.com/pythonnet/pythonnet) | 加载 .NET 监测库 | MIT |
| [pywin32](https://github.com/mhammond/pywin32) | 托盘图标、全局热键 | PSF |
| [Pillow](https://github.com/python-pillow/Pillow) | 托盘图标绘制 | MIT-CMU |

## 环境要求

Windows 10 / 11 64 位。显卡 NVIDIA、AMD 或 Intel 核显均可，GPU 温度依赖厂商驱动接口。
脚本版另需 Python 3.10 及以上（安装时勾选 Add Python to PATH）。
