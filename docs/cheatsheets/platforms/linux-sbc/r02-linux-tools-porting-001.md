---
title: "Linux pinmux/设备树/工具 移植/验证速查表：从 树莓派 3/4/5/Zero 迁到 Linux pinmux/设备树/工具——引脚复用与启动约束迁移（树莓派 3/4/5/Zero → Linux pinmux/设备树/工具 · R02-001）"
description: "Linux pinmux/设备树/工具 移植/验证速查表：引脚复用与启动约束迁移；适用 树莓派 3/4/5/Zero → Linux pinmux/设备树/工具 与 Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R02 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/移植/验证"
  - "series/linux-tools"
  - "topic/interrupt"
  - "round/r02"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "移植/验证"
series: "linux-tools"
round: "R02"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "Linux pinmux/设备树/工具 / 树莓派 3/4/5/Zero → Linux pinmux/设备树/工具 / Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）"
sources:
  - "Linux Kernel Documentation：GPIO（gpiolib/libgpiod v2）、PWM、pinctrl、Device Tree"
  - "libgpiod 2.1.x man pages（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）"
  - "Raspberry Pi / Rockchip / Allwinner 官方 Device Tree Overlay 指南"
  - "Linux 6.6 LTS / 6.12 mainline 文档（2026-12 核验）"
---

# Linux pinmux/设备树/工具 移植/验证速查表：从 树莓派 3/4/5/Zero 迁到 Linux pinmux/设备树/工具——引脚复用与启动约束迁移（树莓派 3/4/5/Zero → Linux pinmux/设备树/工具 · R02-001）

> **适用型号/版本**：Linux pinmux/设备树/工具（代表：树莓派 3/4/5/Zero → Linux pinmux/设备树/工具）｜ **SDK/工具链**：Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog） ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R02-001

## 适用范围与版本

- 适用型号：树莓派 3/4/5/Zero → Linux pinmux/设备树/工具
- 芯片/内核：ARM/ARM64/RISC-V Linux 开发板通用
- 存储与 SDK：主机/开发板 Linux 内存（不涉及 MCU 存储）；Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）
- 文档版本：Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages
- 表型/平台组：移植/复验（linux-sbc / linux-tools）
- 核验日期：2026-12-16

## 12 个核心要点

1. **迁移范围与版本基线（从 树莓派 3/4/5/Zero 平台迁到 Linux pinmux/设备树/工具 平台）**：目标为 Linux pinmux/设备树/工具（树莓派 3/4/5/Zero → Linux pinmux/设备树/工具），目标 SDK 为 Linux 6.6 LTS；源平台为 树莓派 3/4/5/Zero（Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04）。本表围绕「引脚复用与启动约束迁移」给出差异、改写方法与 5 步迁移流程，核验日期 2026-12-16。
2. **从 树莓派 3/4/5/Zero 平台迁到 Linux pinmux/设备树/工具 平台｜核心差异总览**：源 GPIO 模型 dtparam / dtoverlay（config.txt）；目标 GPIO 模型 pinctrl（Raspberry Pi 5/raspi-utils）；源中断：软中断/线程化 IRQ 在驱动中处理；目标中断：以免在 ISR 上下文做耗时操作（内核驱动用 threaded IRQ）。重点标记不能直接映射的引脚、寄存器与 API。
3. **从 树莓派 3/4/5/Zero 平台迁到 Linux pinmux/设备树/工具 平台 / 引脚/封装/电气比对**：源引脚条件 物理 18：GPIO24，电平 3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；目标引脚条件 DT pinctrl 节点（引脚复用/上下拉/驱动），电平 板级 3.3V 逻辑（BeagleBone ADC 为 1.8V）；5V 仅供电。先建立引脚对照表并比对启动/调试/复用/驱动能力，必要时加电平转换。
4. **GPIO 初始化改写 · 从 树莓派 3/4/5/Zero 平台迁到 Linux pinmux/设备树/工具 平台**：把源侧 libgpiod v1: gpiod_line_request_input() 改写为目标侧 libgpiod v2: gpiod_request_config_new()，并按 pinctrl（Raspberry Pi 5/raspi-utils） 设置方向/上下拉/复用；目标侧 `gpiomon -c gpiochip0 17` 等边沿
5. **中断与回调改写（从 树莓派 3/4/5/Zero 平台迁到 Linux pinmux/设备树/工具 平台）**：源运用 libgpiod gpiomon 边沿事件，目标运用 DT gpio-keys 中断（IRQ_TYPE_EDGE_FALLING/RISING/BOTH）；重写中断使能、边沿触发、端口选择、标志清除与 ISR 注册；中断优先级/向量名/回调上下文差异逐项查验。
6. **从 树莓派 3/4/5/Zero 平台迁到 Linux pinmux/设备树/工具 平台｜定时器/PWM/时钟改写**：源定时器 Linux 内核时钟：ARM 架构 timer / arch_timer、bcm2835 系统定时器、RP1 定时器；目标定时器 看门狗 `/dev/watchdog`（常用 `watchdog` 守护或 systemd）；将源寄存器 timerfd_settime()（用户态） 与目标 clock_gettime(CLOCK_MONOTONIC) 对照，按目标时钟源重算分频/周期/比较值并查验 PWM 极性。
7. **从 树莓派 3/4/5/Zero 平台迁到 Linux pinmux/设备树/工具 平台 / 低功耗/看门狗改写**：源低功耗 树莓派无深度睡眠（Linux SBC 常开）；目标低功耗 GPIO 中断可作为唤醒源（需 DT 设定 wakeup-source 并允许 wakeup）；重写唤醒源、时钟门控与状态保存，比对看门狗超时/喂狗与复位行为，测量各模式电流。
8. **工具链/构建改写 · 从 树莓派 3/4/5/Zero 平台迁到 Linux pinmux/设备树/工具 平台**：目标构建命令 ls /sys/class/pwm/；烧录/调试按目标文档版本与调试接口设置；源工具链命令（如 gpioget -c gpiochip0 17）不得直接复用，更新启动文件/链接脚本/板级设置。
9. **5 步迁移法（要点版）（从 树莓派 3/4/5/Zero 平台迁到 Linux pinmux/设备树/工具 平台）**：① 引脚/电源/电平复核；② GPIO 与复用重写；③ 中断/定时器/PWM 重写；④ 低功耗/看门狗/工具链适配；⑤ 最小系统到全功能的回归测试与记录；相应下方 5 步清单逐项打勾。
10. **从 树莓派 3/4/5/Zero 平台迁到 Linux pinmux/设备树/工具 平台｜测试用例与回归**：点灯/按键中断/编码器/PWM 示波器/串口日志/低功耗唤醒逐项测试；对比迁移前后频率、占空比、响应延迟与电流；保留 echo 0 > /sys/class/pwm/pwmchip0/export 的构建与烧录记录。
11. **从 树莓派 3/4/5/Zero 平台迁到 Linux pinmux/设备树/工具 平台 / 易错边界与回滚**：禁止直接照搬源寄存器定义；注意启动/BOOT/调试引脚复用、中断标志清除、时钟未使能、电平不兼容、看门狗复位；保留源工程与引脚表，出现回归可回滚比对。
12. **来源与核验 · 从 树莓派 3/4/5/Zero 平台迁到 Linux pinmux/设备树/工具 平台**：核验日期 2026-12-16；源平台参照 Raspberry Pi Ltd. Raspberry Pi 4/5/Zero 2W Documentation（GPIO、Device Tree、config.txt）；目标平台参照 libgpiod 2.1.x man pages（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify） 与 Raspberry Pi / Rockchip / Allwinner 官方 Device Tree Overlay 指南；迁移结果须在目标实板复测，未核验参数不得签核。

## 对照表

| 迁移维度 | 源平台做法/寄存器 | 目标平台做法/寄存器 | 迁移动作 |
| --- | --- | --- | --- |
| GPIO 引脚/复用 | dtparam / dtoverlay（config.txt） | pinctrl（Raspberry Pi 5/raspi-utils） | 按 引脚复用与启动约束迁移 改写并回归测试；R02-001 目标 Linux pinmux/设备树/工具 |
| 中断与回调 | libgpiod gpiomon 边沿事件 | DT gpio-keys 中断（IRQ_TYPE_EDGE_FALLING/RISING/BOTH） | 按 引脚复用与启动约束迁移 改写并回归复验；R02-001 目标 Linux pinmux/设备树/工具 |
| 定时器/PWM | timerfd_settime()（用户态） | clock_gettime(CLOCK_MONOTONIC) | 按 引脚复用与启动约束迁移 改写并回归复验；R02-001 目标 Linux pinmux/设备树/工具 |
| 低功耗/唤醒 | systemctl poweroff / halt | DT：wakeup-source | 按 引脚复用与启动约束迁移 改写并回归测试；R02-001 目标 Linux pinmux/设备树/工具 |
| 工具链/烧录 | gpioget -c gpiochip0 17 | ls /sys/class/pwm/ | 按 引脚复用与启动约束迁移 改写并回归测试；R02-001 目标 Linux pinmux/设备树/工具 |

## 命令 / 代码片段

```bash
# Linux pinmux/设备树/工具 · 树莓派 3/4/5/Zero → Linux pinmux/设备树/工具 · R02-001 | 主题: 引脚复用与启动约束迁移
# 焦点: /sys/kernel/debug/pinctrl | 工具版本: libgpiod 2.x / Linux 6.6+
ls /sys/class/pwm/
echo 0 > /sys/class/pwm/pwmchip0/export
dtc -I dtb -O dts /boot/dtb/board.dtb > board.dts
dmesg | tail -n 20
```

## 使用与核验建议

处理 Linux pinmux/设备树/工具（树莓派 3/4/5/Zero → Linux pinmux/设备树/工具）的「引脚复用与启动约束迁移」时，把 /sys/kernel/debug/pinctrl 作为入口、/dev/watchdog 作为交叉查验项，按对照表与代码片段做最小测试。 推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；R02-001 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- pwmchip 编号与文档不一致（按当前内核/DT 重新核实）。
- watchdog 默认开启导致系统重启（需喂狗或禁用）。
- 权限不足写 /dev/mem/devmem2（需 root 且内核允许）。
- 电气边界：板级 3.3V 逻辑（BeagleBone ADC 为 1.8V）；5V 仅供电，焦点 /sys/kernel/debug/pinctrl 的驱动能力/上下拉/耐压按本页数据手册比对，实板异常先断开负载量测。
- 版本边界：Linux 6.6 LTS；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 树莓派 3/4/5/Zero 平台迁到 Linux pinmux/设备树/工具 平台（5 步）

- 步骤 1（引脚与电气）：复核 树莓派 3/4/5/Zero 与 Linux pinmux/设备树/工具 的引脚功能、封装/排针、电平与驱动能力，建立引脚对照表，标出 /sys/kernel/debug/pinctrl 的目标引脚。
- 步骤 2（GPIO 与复用）：把源侧 dtparam / dtoverlay（config.txt） / libgpiod v1: gpiod_line_request_input() 改为目标侧 pinctrl（Raspberry Pi 5/raspi-utils） / libgpiod v2: gpiod_request_config_new()，并复验上下拉、开漏与方向。
- 步骤 3（中断/定时器/PWM）：重写 libgpiod gpiomon 边沿事件 到 DT gpio-keys 中断（IRQ_TYPE_EDGE_FALLING/RISING/BOTH）、timerfd_settime()（用户态） 到 clock_gettime(CLOCK_MONOTONIC)，按目标时钟重算分频/周期/占空比并测波形。
- 步骤 4（低功耗与工具链）：按目标 DT：wakeup-source 设置低功耗与唤醒，按 ls /sys/class/pwm/ 构建/烧录/调试，比对看门狗与复位行为。
- 步骤 5（回归验收）：依次复验点灯、按键中断、编码器、PWM/舵机、UART 日志、低功耗唤醒与全功能，记录 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages 版本、实测频率/电流与遗留差异。

## R02 实作任务单（R02-001）

- 任务 A（树莓派 3/4/5/Zero → Linux pinmux/设备树/工具）：围绕「引脚复用与启动约束迁移」在 /sys/kernel/debug/pinctrl 上搭建最小测试，记录 `gpioinfo` 的输出，并比对 `pinctrl（Raspberry Pi 5/raspi-utils）` 的读回值。
- 任务 B：以 /dev/watchdog 作交叉排查，对照 `clock_gettime(CLOCK_MONOTONIC)` 与 `timerfd（用户态定时）` 排查周期、触发沿与标志清除，记录 R02-001 实测波形。
- 任务 C：构造「gpiochip0 不存在（chip 编号变化，用 gpiodetect 查 /dev/gpiochip*）」边界场景，按本篇定位步骤排查并用 `gpioset -c gpiochip0 17=1` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 树莓派 3/4/5/Zero → Linux pinmux/设备树/工具｜SDK Linux 6.6 LTS｜文档 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages｜范围：GPIO/中断/定时器/PWM/低功耗｜R02-001｜核验人/日期：______。

```bash
# R02-001 复核命令单 | Linux pinmux/设备树/工具 | 树莓派 3/4/5/Zero → Linux pinmux/设备树/工具
# 主题: 引脚复用与启动约束迁移 | 焦点: /sys/kernel/debug/pinctrl
gpiomon -c gpiochip0 17
gpionotify -c gpiochip0 17
ls /dev/gpiochip*
ls /sys/class/pwm/
echo 'verify R02-001 done'
```

## 来源与口径

- Linux Kernel Documentation：GPIO（gpiolib/libgpiod v2）、PWM、pinctrl、Device Tree
- libgpiod 2.1.x man pages（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）
- Raspberry Pi / Rockchip / Allwinner 官方 Device Tree Overlay 指南
- Linux 6.6 LTS / 6.12 mainline 文档（2026-12 核验）

- 口径说明：口径：适用 树莓派 3/4/5/Zero → Linux pinmux/设备树/工具，主题「引脚复用与启动约束迁移」，所有寄存器/引脚/命令须按相应版本官方手册再次比对；未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R02-002（同系列同表型）](./r02-linux-tools-porting-002.md)
