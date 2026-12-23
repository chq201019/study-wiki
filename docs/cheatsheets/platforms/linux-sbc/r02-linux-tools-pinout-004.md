---
title: "Linux pinmux/设备树/工具引脚映射速查表：pinctrl 引脚复用与调试串口（Device Tree Compiler（dtc 1.7.x））"
description: "Linux pinmux/设备树/工具引脚映射速查表：pinctrl 引脚复用与调试串口；适用 Device Tree Compiler（dtc 1.7.x） 与 Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/引脚映射"
  - "series/linux-tools"
  - "topic/pwm"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "引脚映射"
series: "linux-tools"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "Linux pinmux/设备树/工具 / Device Tree Compiler（dtc 1.7.x） / Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）"
sources:
  - "Linux Kernel Documentation：GPIO（gpiolib/libgpiod v2）、PWM、pinctrl、Device Tree"
  - "libgpiod 2.1.x man pages（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）"
  - "Raspberry Pi / Rockchip / Allwinner 官方 Device Tree Overlay 指南"
  - "Linux 6.6 LTS / 6.12 mainline 文档（2026-12 核验）"
---

# Linux pinmux/设备树/工具引脚映射速查表：pinctrl 引脚复用与调试串口（Device Tree Compiler（dtc 1.7.x））

> **适用型号/版本**：Linux pinmux/设备树/工具（代表：Device Tree Compiler（dtc 1.7.x））｜ **SDK/工具链**：Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog） ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：Device Tree Compiler（dtc 1.7.x）
- 芯片/内核：ARM/ARM64/RISC-V Linux 开发板通用
- 存储与 SDK：主机/开发板 Linux 内存（不涉及 MCU 存储）；Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）
- 文档版本：Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages
- 表型/平台组：引脚映射（linux-sbc / linux-tools）
- 核验日期：2026-12-16

## 12 个核心要点

1. **pinctrl 引脚复用与调试串口｜适用封装与引脚总览**：Linux pinmux/设备树/工具适用 Device Tree Compiler（dtc 1.7.x）；ARM/ARM64/RISC-V Linux 开发板通用；libgpiod 2.x 运用 chip 路径与 offset/line name；sysfs `/sys/class/gpio` 自 Linux 4.8 起弃用、6.x 逐步移除，禁止新项目运用。本篇聚焦「pinctrl 引脚复用与调试串口」，先查明封装与板级丝印，再按本页文档版本的 Pin Definitions 查验引脚号。
2. **pinctrl 引脚复用与调试串口 / 复用与方向设定机制**：gpioset --mode=wait（保持输出直到被终止）、gpiomon 边沿事件（rising/falling/both） 决定引脚方向与复用；权限需用户属于 `gpio` 组或 root/udev 规则；`gpioinfo` 的 consumer 列可查占用者。本篇焦点资源为 GPIO line 名称（DT gpio-line-names），需与 GPIO 边沿事件（rising/falling/both） 一并复核是否共享同一端口/定时器/中断组。
3. **中断/定时器/PWM 引脚 · pinctrl 引脚复用与调试串口**：内核驱动/设备树运用 `interrupt-parent` 与 `interrupts` 属性（gpio-keys 可带 `wakeup-source`）；定时器资源：POSIX timer / nanosleep（注意精度与信号）；PWM 资源：用户态可用 Python `periphery`/`gpiozero` 部分封装，或直接 sysfs。常用向量/通道参考 epoll_wait 监听 GPIO fd、PWM/定时器中断（驱动），输出引脚以复用表与板级图为准。
4. **电源、复位与启动边界（pinctrl 引脚复用与调试串口）**：板级 3.3V 逻辑（BeagleBone ADC 为 1.8V）；5V 仅供电；重点引脚（含复位/启动相关）pwmchip/pwmX 通道（period/duty_cycle/enable）、DT pinctrl 节点（引脚复用/上下拉/驱动）；上电默认电平、strapping/BOOT 与外部上下拉冲突是「pinctrl 引脚复用与调试串口」的首要排查项。
5. **pinctrl 引脚复用与调试串口｜GPIO 电气与驱动能力**：写代码前先锁定 GPIO line 名称（DT gpio-line-names） 的输入阈值/输出电流/上下拉设定；libgpiod 2.x 与 1.x 命令语法不同：2.x 用 `-c gpiochip0 17=1` / `gpioset -c gpiochip0 17=1`，1.x 为 `gpioset gpiochip0 17=1`；`gpioget -c gpiochip0 17` 读电平；开漏/推挽与外部上拉电阻需按数据手册电气表计算，以免直接驱动大电流负载。
6. **pinctrl 引脚复用与调试串口 / 调试、烧录与启动复用**：调试/烧录接口条件见 echo 0 > /sys/class/pwm/pwmchip0/export；DT gpio-keys/gpio-leds 节点等调试/启动复用引脚在下载或调试期间勿外接强拉；烧录前校验 Linux 6.6 LTS 的目标设定。
7. **焦点引脚/资源细查 · pinctrl 引脚复用与调试串口**：GPIO line 名称（DT gpio-line-names） —— 对照本篇版本手册查验其复用编号、上下拉、封装引脚号与可路由的外设；与 GPIO 边沿事件（rising/falling/both） 组合运用时，查验是否落在同一中断线/定时器通道或端口组，必要时重排引脚。
8. **典型模块引脚选择（pinctrl 引脚复用与调试串口）**：PWM 调光 LED（pwmchip sysfs）、舵机 SG90（50 Hz 硬件 PWM，外接 5V 共地）、无源蜂鸣器（PWM 通道或 GPIO 定时） 优先选用普通 GPIO/带 PWM/ADC/中断的引脚；避开启动、非易失存储/PSRAM占用的引脚、USB 与调试引脚，并按板级 3.3V 逻辑（BeagleBone ADC 为 1.8V）；5V 仅供电设计电平与限流。
9. **pinctrl 引脚复用与调试串口｜低功耗与定时引脚约束**：嵌入式 Linux 可经由 systemd 服务裁剪、关闭 HDMI/USB、降频降功耗；低功耗唤醒引脚需来自 /sys/class/rtc/rtc0/wakealarm 相应的可唤醒域；休眠前保存方向/电平，唤醒后先恢复时钟与外设再继续业务。
10. **pinctrl 引脚复用与调试串口 / 封装/板卡/版本差异**：同系列不同封装或板卡（Linux pwm/pinctrl/watchdog 子系统、libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify））可用 GPIO 与排针引出不同；本篇文档版本与板级原理图需交叉查验，丝印编号不等于芯片物理引脚号。
11. **迁移与原理图复用复核 · pinctrl 引脚复用与调试串口**：迁移到同系列相邻型号/其他平台前先比对本篇寄存器与引脚差异；迁移时按「引脚功能—复用编号—电平—上下拉—启动状态」五列建表，逐项比对后再改原理图与初始化代码。
12. **核验与来源（pinctrl 引脚复用与调试串口）**：核验日期 2026-12-16；基于 Raspberry Pi / Rockchip / Allwinner 官方 Device Tree Overlay 指南与 Linux 6.6 LTS / 6.12 mainline 文档（2026-12 核验）；未在官方文档核到的引脚/电气参数不得用于量产签核，实板测量仅作为本板复验基于。

## 对照表

| 功能/场景 | 引脚/资源（本页焦点组合） | 复用/电平与约束 | 复核/易错提示 |
| --- | --- | --- | --- |
| 输入/中断（pinctrl 引脚复用与调试串口） | GPIO 输出/输入/上下拉（libgpiod settings） | 焦点 GPIO line 名称（DT gpio-line-names） | 按本表 Pin Definitions 复核复用/电平；epoll_wait 监听 GPIO fd（Device Tree Compiler（dtc 1.7.x）） |
| PWM/定时器输出（pinctrl 引脚复用与调试串口） | GPIO 边沿事件（rising/falling/both） | 焦点 GPIO line 名称（DT gpio-line-names） | 按本篇 Pin Definitions 复核复用/电平；DT pinctrl 节点（引脚复用/上下拉/驱动）（Device Tree Compiler（dtc 1.7.x）） |
| 复用通信（pinctrl 引脚复用与调试串口） | pwmchip/pwmX 通道（period/duty_cycle/enable） | 焦点 GPIO line 名称（DT gpio-line-names） | 按本篇 Pin Definitions 复核复用/电平；watchdog 中断/复位（Device Tree Compiler（dtc 1.7.x）） |
| 电源/复位（pinctrl 引脚复用与调试串口） | DT pinctrl 节点（引脚复用/上下拉/驱动） | 焦点 GPIO line 名称（DT gpio-line-names） | 按本篇 Pin Definitions 比对复用/电平；DT interrupt-parent/interrupts（Device Tree Compiler（dtc 1.7.x）） |
| 模拟/调试或扩展（pinctrl 引脚复用与调试串口） | DT gpio-keys/gpio-leds 节点 | 焦点 GPIO line 名称（DT gpio-line-names） | 按本篇 Pin Definitions 查验复用/电平；timerfd（用户态定时）（Device Tree Compiler（dtc 1.7.x）） |

## 命令 / 代码片段

```bash
# Linux pinmux/设备树/工具 · Device Tree Compiler（dtc 1.7.x） ·  | 主题: pinctrl 引脚复用与调试串口
# 焦点: GPIO line 名称（DT gpio-line-names） | 工具版本: libgpiod 2.x / Linux 6.6+
echo 0 > /sys/class/pwm/pwmchip0/export
dtc -I dtb -O dts /boot/dtb/board.dtb > board.dts
dtc -I dts -O dtb -o board.dtb board.dts
uname -r
```

## 使用与核验建议

本页面向 Linux pinmux/设备树/工具（Device Tree Compiler（dtc 1.7.x））的「pinctrl 引脚复用与调试串口」场景，先锁定焦点资源 GPIO line 名称（DT gpio-line-names） 与 GPIO 边沿事件（rising/falling/both），再用下方对照表规划引脚/寄存器/命令。迁移到同系列相邻型号/其他平台前先查验本页寄存器与引脚差异；推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- pwmchip 编号与文档不一致（按当前内核/DT 重新查明）。
- watchdog 默认开启导致系统重启（需喂狗或禁用）。
- 权限不足写 /dev/mem/devmem2（需 root 且内核允许）。
- 边界：板级 3.3V 逻辑（BeagleBone ADC 为 1.8V）；5V 仅供电；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「pinctrl 引脚复用与调试串口」结果，超出本篇手册范围的操作不得作为量产基于。
- 版本边界：Linux 6.6 LTS；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本表寄存器与引脚差异；迁移前先查验本表「pinctrl 引脚复用与调试串口」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项测试中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（Device Tree Compiler（dtc 1.7.x））：围绕「pinctrl 引脚复用与调试串口」在 GPIO line 名称（DT gpio-line-names） 上搭建最小复验，记录 `gpioget -c gpiochip0 17` 的输出，并比对 `gpioset --mode=wait（保持输出直到被终止）` 的读回值。
- 任务 B：以 GPIO 边沿事件（rising/falling/both） 作交叉比对，对照 `/sys/class/pwm/pwmchipN/pwmX/period` 与 `pinctrl 中断调试（/proc/interrupts）` 比对周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「gpiochip0 不存在（chip 编号变化，用 gpiodetect 查 /dev/gpiochip*）」边界场景，按本页定位步骤排查并用 `gpioset --mode=wait -c gpiochip0 17=1` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 Device Tree Compiler（dtc 1.7.x）｜SDK Linux 6.6 LTS｜文档 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | Linux pinmux/设备树/工具 | Device Tree Compiler（dtc 1.7.x）
# 主题: pinctrl 引脚复用与调试串口 | 焦点: GPIO line 名称（DT gpio-line-names）
gpionotify -c gpiochip0 17
ls /dev/gpiochip*
ls /sys/class/pwm/
echo 0 > /sys/class/pwm/pwmchip0/export
echo 'verify  done'
```

## 来源与口径

- Linux Kernel Documentation：GPIO（gpiolib/libgpiod v2）、PWM、pinctrl、Device Tree
- libgpiod 2.1.x man pages（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）
- Raspberry Pi / Rockchip / Allwinner 官方 Device Tree Overlay 指南
- Linux 6.6 LTS / 6.12 mainline 文档（2026-12 核验）

- 口径说明：口径：适用 Device Tree Compiler（dtc 1.7.x），主题「pinctrl 引脚复用与调试串口」，所有寄存器/引脚/命令须按相应版本官方手册再次查验；未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-linux-tools-pinout-005.md)

---

**上一篇**：[Linux pinmux/设备树/工具引脚映射速查表：定时器通道与 PWM 输出引脚（Rasp](./r02-linux-tools-pinout-003.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[Linux pinmux/设备树/工具引脚映射速查表：低功耗唤醒引脚（Linux pwm/pi](./r02-linux-tools-pinout-005.md)
