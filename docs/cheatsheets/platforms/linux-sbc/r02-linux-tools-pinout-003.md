---
title: "Linux pinmux/设备树/工具引脚映射速查表：定时器通道与 PWM 输出引脚（Raspberry Pi pinctrl/raspi-utils）"
description: "Linux pinmux/设备树/工具引脚映射速查表：定时器通道与 PWM 输出引脚；适用 Raspberry Pi pinctrl/raspi-utils 与 Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/引脚映射"
  - "series/linux-tools"
  - "topic/timer"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "引脚映射"
series: "linux-tools"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "Linux pinmux/设备树/工具 / Raspberry Pi pinctrl/raspi-utils / Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）"
sources:
  - "Linux Kernel Documentation：GPIO（gpiolib/libgpiod v2）、PWM、pinctrl、Device Tree"
  - "libgpiod 2.1.x man pages（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）"
  - "Raspberry Pi / Rockchip / Allwinner 官方 Device Tree Overlay 指南"
  - "Linux 6.6 LTS / 6.12 mainline 文档（2026-12 核验）"
---

# Linux pinmux/设备树/工具引脚映射速查表：定时器通道与 PWM 输出引脚（Raspberry Pi pinctrl/raspi-utils）

> **适用型号/版本**：Linux pinmux/设备树/工具（代表：Raspberry Pi pinctrl/raspi-utils）｜ **SDK/工具链**：Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog） ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：Raspberry Pi pinctrl/raspi-utils
- 芯片/内核：ARM/ARM64/RISC-V Linux 开发板通用
- 存储与 SDK：主机/开发板 Linux 内存（不涉及 MCU 存储）；Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）
- 文档版本：Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages
- 表型/平台组：引脚映射（linux-sbc / linux-tools）
- 核验日期：2026-12-16

## 12 个核心要点

1. **定时器通道与 PWM 输出引脚 / 适用封装与引脚总览**：Linux pinmux/设备树/工具适用 Raspberry Pi pinctrl/raspi-utils；ARM/ARM64/RISC-V Linux 开发板通用；GPIO 编号换算依赖 SoC 与驱动（如 Rockchip bank×32+port×8+pin），务必 `gpioinfo` 复核；Linux GPIO 经由 gpiochip 字符设备 `/dev/gpiochipN` 访问。本篇聚焦「定时器通道与 PWM 输出引脚」，先查明封装与板级丝印，再按本篇文档版本的 Pin Definitions 复核引脚号。
2. **复用与方向设置机制 · 定时器通道与 PWM 输出引脚**：gpioset --mode=wait（保持输出直到被终止）、gpiomon 边沿事件（rising/falling/both） 决定引脚方向与复用；`gpionotify` 监听 line 状态变化；gpioset 进程退出会释放 line（除非 `--mode=wait`/`--mode=time`）。本篇焦点资源为 GPIO line 名称（DT gpio-line-names），需与 GPIO 边沿事件（rising/falling/both） 一并比对是否共享同一端口/定时器/中断组。
3. **中断/定时器/PWM 引脚（定时器通道与 PWM 输出引脚）**：epoll 监听 gpio fd；定时器资源：硬件 PWM 经由 `/sys/class/pwm/pwmchipN/pwmX` 设置 period/duty_cycle/enable（单位 ns）；PWM 资源：Linux PWM 子系统：`/sys/class/pwm/pwmchipN/` 导出通道后设置 period/duty_cycle/enable。常用向量/通道参考 libgpiod gpiomon/gpionotify 边沿事件、DT gpio-keys 中断（IRQ_TYPE_EDGE_FALLING/RISING/BOTH），输出引脚以复用表与板级图为准。
4. **定时器通道与 PWM 输出引脚｜电源、复位与启动边界**：板级 3.3V 逻辑（BeagleBone ADC 为 1.8V）；5V 仅供电；重点引脚（含复位/启动相关）pwmchip/pwmX 通道（period/duty_cycle/enable）、DT pinctrl 节点（引脚复用/上下拉/驱动）；上电默认电平、strapping/BOOT 与外部上下拉冲突是「定时器通道与 PWM 输出引脚」的首要排查项。
5. **定时器通道与 PWM 输出引脚 / GPIO 电气与驱动能力**：实板复验重点 GPIO line 名称（DT gpio-line-names） 的输入阈值/输出电流/上下拉设置；权限需用户属于 `gpio` 组或 root/udev 规则；`gpioinfo` 的 consumer 列可查占用者；开漏/推挽与外部上拉电阻需按数据手册电气表计算，以免直接驱动大电流负载。
6. **调试、烧录与启动复用 · 定时器通道与 PWM 输出引脚**：调试/烧录接口条件见 ls /dev/gpiochip*；DT gpio-keys/gpio-leds 节点等调试/启动复用引脚在下载或调试期间勿外接强拉；烧录前核实 Linux 6.6 LTS 的目标设置。
7. **焦点引脚/资源细查（定时器通道与 PWM 输出引脚）**：GPIO line 名称（DT gpio-line-names） —— 对照本篇版本手册比对其复用编号、上下拉、封装引脚号与可路由的外设；与 GPIO 边沿事件（rising/falling/both） 组合运用时，排查是否落在同一中断线/定时器通道或端口组，必要时重排引脚。
8. **定时器通道与 PWM 输出引脚｜典型模块引脚选择**：按键（libgpiod 边沿事件 + 去抖）、旋转编码器 EC11（两路 GPIO + gpiomon 双向事件）、PWM 调光 LED（pwmchip sysfs） 优先选用普通 GPIO/带 PWM/ADC/中断的引脚；避开启动、非易失存储/PSRAM占用的引脚、USB 与调试引脚，并按板级 3.3V 逻辑（BeagleBone ADC 为 1.8V）；5V 仅供电设计电平与限流。
9. **定时器通道与 PWM 输出引脚 / 低功耗与定时引脚约束**：嵌入式 Linux 可经由 systemd 服务裁剪、关闭 HDMI/USB、降频降功耗；低功耗唤醒引脚需来自 /sys/class/rtc/rtc0/wakealarm 相应的可唤醒域；休眠前保存方向/电平，唤醒后先恢复时钟与外设再继续业务。
10. **封装/板卡/版本差异 · 定时器通道与 PWM 输出引脚**：同系列不同封装或板卡（Device Tree Compiler（dtc 1.7.x）、Linux pwm/pinctrl/watchdog 子系统）可用 GPIO 与排针引出不同；本篇文档版本与板级原理图需交叉复核，丝印编号不等于芯片物理引脚号。
11. **迁移与原理图复用查验（定时器通道与 PWM 输出引脚）**：迁移到同系列相邻型号/其他平台前先查验本篇寄存器与引脚差异；迁移时按「引脚功能—复用编号—电平—上下拉—启动状态」五列建表，逐项查验后再改原理图与初始化代码。
12. **定时器通道与 PWM 输出引脚｜核验与来源**：核验日期 2026-12-16；依据 Linux Kernel Documentation：GPIO（gpiolib/libgpiod v2）、PWM、pinctrl、Device Tree 与 libgpiod 2.1.x man pages（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）；未在官方文档核到的引脚/电气参数不得用于量产签核，实板测量仅作为本板测试依据。

## 对照表

| 功能/场景 | 引脚/资源（本页焦点组合） | 复用/电平与约束 | 复核/易错提示 |
| --- | --- | --- | --- |
| 输入/中断（定时器通道与 PWM 输出引脚） | GPIO 输出/输入/上下拉（libgpiod settings） | 焦点 GPIO line 名称（DT gpio-line-names） | 按本表 Pin Definitions 比对复用/电平；libgpiod gpiomon/gpionotify 边沿事件（Raspberry Pi pinctrl/raspi-utils） |
| PWM/定时器输出（定时器通道与 PWM 输出引脚） | GPIO 边沿事件（rising/falling/both） | 焦点 GPIO line 名称（DT gpio-line-names） | 按本篇 Pin Definitions 复核复用/电平；DT pinctrl 节点（引脚复用/上下拉/驱动）（Raspberry Pi pinctrl/raspi-utils） |
| 复用通信（定时器通道与 PWM 输出引脚） | pwmchip/pwmX 通道（period/duty_cycle/enable） | 焦点 GPIO line 名称（DT gpio-line-names） | 按本篇 Pin Definitions 复核复用/电平；epoll_wait 监听 GPIO fd（Raspberry Pi pinctrl/raspi-utils） |
| 电源/复位（定时器通道与 PWM 输出引脚） | DT pinctrl 节点（引脚复用/上下拉/驱动） | 焦点 GPIO line 名称（DT gpio-line-names） | 按本表 Pin Definitions 查验复用/电平；DT interrupt-parent/interrupts（Raspberry Pi pinctrl/raspi-utils） |
| 模拟/调试或扩展（定时器通道与 PWM 输出引脚） | DT gpio-keys/gpio-leds 节点 | 焦点 GPIO line 名称（DT gpio-line-names） | 按本篇 Pin Definitions 复核复用/电平；watchdog 中断/复位（Raspberry Pi pinctrl/raspi-utils） |

## 命令 / 代码片段

```bash
# Linux pinmux/设备树/工具 · Raspberry Pi pinctrl/raspi-utils ·  | 主题: 定时器通道与 PWM 输出引脚
# 焦点: GPIO line 名称（DT gpio-line-names） | 工具版本: libgpiod 2.x / Linux 6.6+
ls /dev/gpiochip*
ls /sys/class/pwm/
echo 0 > /sys/class/pwm/pwmchip0/export
cat /sys/kernel/debug/gpio
```

## 使用与核验建议

围绕 Linux pinmux/设备树/工具的「定时器通道与 PWM 输出引脚」，先在实板或仿真中测试 GPIO line 名称（DT gpio-line-names），再对照 GPIO 边沿事件（rising/falling/both） 与下方表格完成设置复核。迁移到同系列相邻型号/其他平台前先查验本页寄存器与引脚差异；推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- 权限不足写 /dev/mem/devmem2（需 root 且内核允许）。
- gpiodetect: command not found（安装 libgpiod / gpiod 包）。
- gpioinfo: Permission denied（无 gpio 组/udev 权限）。
- 复现边界：的结论以 Linux 6.6 LTS 与相应版本手册为基线，升级 SDK/换封装后需重测并记录差异。
- 版本边界：Linux 6.6 LTS；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本表寄存器与引脚差异；迁移前先复核本表「定时器通道与 PWM 输出引脚」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项测试中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（Raspberry Pi pinctrl/raspi-utils）：围绕「定时器通道与 PWM 输出引脚」在 GPIO line 名称（DT gpio-line-names） 上搭建最小复验，记录 `gpiodetect` 的输出，并复核 `gpioset --mode=wait（保持输出直到被终止）` 的读回值。
- 任务 B：以 GPIO 边沿事件（rising/falling/both） 作交叉排查，对照 `timerfd_create()/timerfd_settime()` 与 `I2C/SPI/UART 中断` 排查周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「dtc: ERROR (phandle_references) 或语法错误（DT 编译失败）」边界场景，按本篇定位步骤排查并用 `gpioget -c gpiochip0 17` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 Raspberry Pi pinctrl/raspi-utils｜SDK Linux 6.6 LTS｜文档 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | Linux pinmux/设备树/工具 | Raspberry Pi pinctrl/raspi-utils
# 主题: 定时器通道与 PWM 输出引脚 | 焦点: GPIO line 名称（DT gpio-line-names）
gpioset --mode=wait -c gpiochip0 17=1
gpiomon -c gpiochip0 17
gpionotify -c gpiochip0 17
ls /dev/gpiochip*
echo 'verify  done'
```

## 来源与口径

- Linux Kernel Documentation：GPIO（gpiolib/libgpiod v2）、PWM、pinctrl、Device Tree
- libgpiod 2.1.x man pages（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）
- Raspberry Pi / Rockchip / Allwinner 官方 Device Tree Overlay 指南
- Linux 6.6 LTS / 6.12 mainline 文档（2026-12 核验）

- 口径说明：本篇围绕「定时器通道与 PWM 输出引脚」整理，焦点 GPIO line 名称（DT gpio-line-names）；引脚/寄存器/电气/命令/API 以 2026-12-16 核验的官方手册为基线，实板测量仅作本板按照。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-linux-tools-pinout-004.md)

---

**上一篇**：[Linux pinmux/设备树/工具引脚映射速查表：中断引脚与边沿触发映射（Linux 6.](./r02-linux-tools-pinout-002.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[Linux pinmux/设备树/工具引脚映射速查表：pinctrl 引脚复用与调试串口（De](./r02-linux-tools-pinout-004.md)
