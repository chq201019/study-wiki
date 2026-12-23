---
title: "Linux pinmux/设备树/工具引脚映射速查表：中断引脚与边沿触发映射（Linux 6.6 LTS（sysfs GPIO 弃用））"
description: "Linux pinmux/设备树/工具引脚映射速查表：中断引脚与边沿触发映射；适用 Linux 6.6 LTS（sysfs GPIO 弃用） 与 Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/引脚映射"
  - "series/linux-tools"
  - "topic/interrupt"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "引脚映射"
series: "linux-tools"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "Linux pinmux/设备树/工具 / Linux 6.6 LTS（sysfs GPIO 弃用） / Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）"
sources:
  - "Linux Kernel Documentation：GPIO（gpiolib/libgpiod v2）、PWM、pinctrl、Device Tree"
  - "libgpiod 2.1.x man pages（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）"
  - "Raspberry Pi / Rockchip / Allwinner 官方 Device Tree Overlay 指南"
  - "Linux 6.6 LTS / 6.12 mainline 文档（2026-12 核验）"
---

# Linux pinmux/设备树/工具引脚映射速查表：中断引脚与边沿触发映射（Linux 6.6 LTS（sysfs GPIO 弃用））

> **适用型号/版本**：Linux pinmux/设备树/工具（代表：Linux 6.6 LTS（sysfs GPIO 弃用））｜ **SDK/工具链**：Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog） ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：Linux 6.6 LTS（sysfs GPIO 弃用）
- 芯片/内核：ARM/ARM64/RISC-V Linux 开发板通用
- 存储与 SDK：主机/开发板 Linux 内存（不涉及 MCU 存储）；Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）
- 文档版本：Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages
- 表型/平台组：引脚映射（linux-sbc / linux-tools）
- 核验日期：2026-12-16

## 12 个核心要点

1. **适用封装与引脚总览 · 中断引脚与边沿触发映射**：Linux pinmux/设备树/工具适用 Linux 6.6 LTS（sysfs GPIO 弃用）；ARM/ARM64/RISC-V Linux 开发板通用；每 chip 有若干 line（offset 0..N-1），line 名称来自设备树 `gpio-line-names` 或驱动；libgpiod 2.x 运用 chip 路径与 offset/line name。本篇聚焦「中断引脚与边沿触发映射」，先核实封装与板级丝印，再按本篇文档版本的 Pin Definitions 复核引脚号。
2. **复用与方向设定机制（中断引脚与边沿触发映射）**：pinctrl（Raspberry Pi 5/raspi-utils）、/sys/kernel/debug/pinctrl/（pinmux 调试） 决定引脚方向与复用；gpioset 进程退出会释放 line（除非 `--mode=wait`/`--mode=time`）；权限需用户属于 `gpio` 组或 root/udev 规则。本篇焦点资源为 pwmchip/pwmX 通道（period/duty_cycle/enable），需与 DT gpio-keys/gpio-leds 节点一并复核是否共享同一端口/定时器/中断组。
3. **中断引脚与边沿触发映射｜中断/定时器/PWM 引脚**：Linux GPIO 中断：libgpiod 用户态事件监听（gpiomon/gpionotify 或 libgpiod API `gpiod_line_event_wait`/`gpiod_line_request` 边沿设置）；定时器资源：Linux 用户态定时：timerfd_create(CLOCK_MONOTONIC)/timerfd_settime + epoll，适合与 GPIO 事件同一事件循环；PWM 资源：精度/最小周期以驱动和时钟为准。常用向量/通道参考 DT gpio-keys 中断（IRQ_TYPE_EDGE_FALLING/RISING/BOTH）、epoll_wait 监听 GPIO fd，输出引脚以复用表与板级图为准。
4. **中断引脚与边沿触发映射 / 电源、复位与启动边界**：板级 3.3V 逻辑（BeagleBone ADC 为 1.8V）；5V 仅供电；重点引脚（含复位/启动相关）DT interrupt-parent/interrupts、/sys/kernel/debug/pinctrl；上电默认电平、strapping/BOOT 与外部上下拉冲突是「中断引脚与边沿触发映射」的首要排查项。
5. **GPIO 电气与驱动能力 · 中断引脚与边沿触发映射**：调试时优先核实 pwmchip/pwmX 通道（period/duty_cycle/enable） 的输入阈值/输出电流/上下拉设定；`gpioinfo` 的 consumer 列可查占用者；libgpiod 2.x 与 1.x 命令语法不同：2.x 用 `-c gpiochip0 17=1` / `gpioset -c gpiochip0 17=1`，1.x 为 `gpioset gpiochip0 17=1`；开漏/推挽与外部上拉电阻需按数据手册电气表计算，以免直接驱动大电流负载。
6. **调试、烧录与启动复用（中断引脚与边沿触发映射）**：调试/烧录接口条件见 ls /sys/class/pwm/；/proc/interrupts 等调试/启动复用引脚在下载或调试期间切勿外接强拉；烧录前核实 Linux 6.6 LTS 的目标设定。
7. **中断引脚与边沿触发映射｜焦点引脚/资源细查**：pwmchip/pwmX 通道（period/duty_cycle/enable） —— 对照本篇版本手册比对其复用编号、上下拉、封装引脚号与可路由的外设；与 DT gpio-keys/gpio-leds 节点组合运用时，排查是否落在同一中断线/定时器通道或端口组，必要时重排引脚。
8. **中断引脚与边沿触发映射 / 典型模块引脚选择**：旋转编码器 EC11（两路 GPIO + gpiomon 双向事件）、PWM 调光 LED（pwmchip sysfs）、舵机 SG90（50 Hz 硬件 PWM，外接 5V 共地） 优先选用普通 GPIO/带 PWM/ADC/中断的引脚；避开启动、非易失存储/PSRAM占用的引脚、USB 与调试引脚，并按板级 3.3V 逻辑（BeagleBone ADC 为 1.8V）；5V 仅供电设计电平与限流。
9. **低功耗与定时引脚约束 · 中断引脚与边沿触发映射**：GPIO 中断可作为唤醒源（需 DT 设置 wakeup-source 并允许 wakeup）；低功耗唤醒引脚需来自 DT：wakeup-source 相应的可唤醒域；休眠前保存方向/电平，唤醒后先恢复时钟与外设再继续业务。
10. **封装/板卡/版本差异（中断引脚与边沿触发映射）**：同系列不同封装或板卡（Raspberry Pi pinctrl/raspi-utils、Device Tree Compiler（dtc 1.7.x））可用 GPIO 与排针引出不同；本页文档版本与板级原理图需交叉比对，丝印编号不等于芯片物理引脚号。
11. **中断引脚与边沿触发映射｜迁移与原理图复用查验**：迁移到同系列相邻型号/其他平台前先比对本篇寄存器与引脚差异；迁移时按「引脚功能—复用编号—电平—上下拉—启动状态」五列建表，逐项比对后再改原理图与初始化代码。
12. **中断引脚与边沿触发映射 / 核验与来源**：核验日期 2026-12-16；基于 libgpiod 2.1.x man pages（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify） 与 Raspberry Pi / Rockchip / Allwinner 官方 Device Tree Overlay 指南；未在官方文档核到的引脚/电气参数不得用于量产签核，实板测量仅作为本板复验基于。

## 对照表

| 功能/场景 | 引脚/资源（本篇焦点组合） | 复用/电平与约束 | 查验/易错提示 |
| --- | --- | --- | --- |
| 输入/中断（中断引脚与边沿触发映射） | DT pinctrl 节点（引脚复用/上下拉/驱动） | 焦点 pwmchip/pwmX 通道（period/duty_cycle/enable） | 按本表 Pin Definitions 复核复用/电平；DT gpio-keys 中断（IRQ_TYPE_EDGE_FALLING/RISING/BOTH）（Linux 6.6 LTS（sysfs GPIO 弃用）） |
| PWM/定时器输出（中断引脚与边沿触发映射） | DT gpio-keys/gpio-leds 节点 | 焦点 pwmchip/pwmX 通道（period/duty_cycle/enable） | 按本篇 Pin Definitions 查验复用/电平；/sys/kernel/debug/pinctrl（Linux 6.6 LTS（sysfs GPIO 弃用）） |
| 复用通信（中断引脚与边沿触发映射） | DT interrupt-parent/interrupts | 焦点 pwmchip/pwmX 通道（period/duty_cycle/enable） | 按本表 Pin Definitions 比对复用/电平；PWM/定时器中断（驱动）（Linux 6.6 LTS（sysfs GPIO 弃用）） |
| 电源/复位（中断引脚与边沿触发映射） | /sys/kernel/debug/pinctrl | 焦点 pwmchip/pwmX 通道（period/duty_cycle/enable） | 按本篇 Pin Definitions 复核复用/电平；/dev/watchdog（Linux 6.6 LTS（sysfs GPIO 弃用）） |
| 模拟/调试或扩展（中断引脚与边沿触发映射） | /proc/interrupts | 焦点 pwmchip/pwmX 通道（period/duty_cycle/enable） | 按本篇 Pin Definitions 比对复用/电平；I2C/SPI/UART 中断（Linux 6.6 LTS（sysfs GPIO 弃用）） |

## 命令 / 代码片段

```bash
# Linux pinmux/设备树/工具 · Linux 6.6 LTS（sysfs GPIO 弃用） ·  | 主题: 中断引脚与边沿触发映射
# 焦点: pwmchip/pwmX 通道（period/duty_cycle/enable） | 工具版本: libgpiod 2.x / Linux 6.6+
ls /sys/class/pwm/
echo 0 > /sys/class/pwm/pwmchip0/export
dtc -I dtb -O dts /boot/dtb/board.dtb > board.dts
dmesg | tail -n 20
```

## 使用与核验建议

阅读本篇后可直接按 Linux 6.6 LTS（sysfs GPIO 弃用） 的「中断引脚与边沿触发映射」查验清单查验 pwmchip/pwmX 通道（period/duty_cycle/enable） 与 DT gpio-keys/gpio-leds 节点，防止把其他系列或旧版本的设定套用到本篇对象。迁移到同系列相邻型号/其他平台前先查验本篇寄存器与引脚差异；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- gpioinfo: Permission denied（无 gpio 组/udev 权限）。
- gpioset/gpiomon: Device or resource busy（线被内核驱动或其他进程占用）。
- gpiochip0 不存在（chip 编号变化，用 gpiodetect 查 /dev/gpiochip*）。
- 设置边界：pwmchip/pwmX 通道（period/duty_cycle/enable） 与 DT gpio-keys/gpio-leds 节点不可直接照搬其他型号的复用/时钟/中断设置，需按 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages 对照复位值与保留位。
- 版本边界：Linux 6.6 LTS；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；迁移前先复核本篇「中断引脚与边沿触发映射」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项测试中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（Linux 6.6 LTS（sysfs GPIO 弃用））：围绕「中断引脚与边沿触发映射」在 pwmchip/pwmX 通道（period/duty_cycle/enable） 上搭建最小复验，记录 `gpioinfo` 的输出，并比对 `pinctrl（Raspberry Pi 5/raspi-utils）` 的读回值。
- 任务 B：以 DT gpio-keys/gpio-leds 节点作交叉比对，对照 `clock_gettime(CLOCK_MONOTONIC)` 与 `timerfd（用户态定时）` 比对周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「pwm export 写 EINVAL（通道未在 DT 启用或 duty>period）」边界场景，按本篇定位步骤排查并用 `gpioset -c gpiochip0 17=1` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 Linux 6.6 LTS（sysfs GPIO 弃用）｜SDK Linux 6.6 LTS｜文档 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | Linux pinmux/设备树/工具 | Linux 6.6 LTS（sysfs GPIO 弃用）
# 主题: 中断引脚与边沿触发映射 | 焦点: pwmchip/pwmX 通道（period/duty_cycle/enable）
gpiomon -c gpiochip0 17
gpionotify -c gpiochip0 17
ls /dev/gpiochip*
ls /sys/class/pwm/
echo 'verify  done'
```

## 来源与口径

- Linux Kernel Documentation：GPIO（gpiolib/libgpiod v2）、PWM、pinctrl、Device Tree
- libgpiod 2.1.x man pages（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）
- Raspberry Pi / Rockchip / Allwinner 官方 Device Tree Overlay 指南
- Linux 6.6 LTS / 6.12 mainline 文档（2026-12 核验）

- 口径说明：核验口径：Linux pinmux/设备树/工具的 pwmchip/pwmX 通道（period/duty_cycle/enable） 与 DT gpio-keys/gpio-leds 节点相关数据来自 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages / Linux 6.6 LTS（2026-12-16 核验）；实板结果与手册冲突时以官方手册与实测条件复核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-linux-tools-pinout-003.md)

---

**上一篇**：[Linux pinmux/设备树/工具引脚映射速查表：GPIO 输入输出与上下拉（libgpi](./r02-linux-tools-pinout-001.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[Linux pinmux/设备树/工具引脚映射速查表：定时器通道与 PWM 输出引脚（Rasp](./r02-linux-tools-pinout-003.md)
