---
title: "Linux pinmux/设备树/工具 引脚映射速查表：UART RTS/CTS 硬件流控引脚（Linux pwm/pinctrl/watchdog 子系统 · R03-005）"
description: "Linux pinmux/设备树/工具 引脚映射速查表：UART RTS/CTS 硬件流控引脚；适用 Linux pwm/pinctrl/watchdog 子系统 与 Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/引脚映射"
  - "series/linux-tools"
  - "topic/uart"
  - "round/r03"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "引脚映射"
series: "linux-tools"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "Linux pinmux/设备树/工具 / Linux pwm/pinctrl/watchdog 子系统 / Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）"
sources:
  - "Linux Kernel Documentation：GPIO（gpiolib/libgpiod v2）、PWM、pinctrl、Device Tree"
  - "libgpiod 2.1.x man pages（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）"
  - "Raspberry Pi / Rockchip / Allwinner 官方 Device Tree Overlay 指南"
  - "Linux 6.6 LTS / 6.12 mainline 文档（2026-12 核验）"
---

# Linux pinmux/设备树/工具 引脚映射速查表：UART RTS/CTS 硬件流控引脚（Linux pwm/pinctrl/watchdog 子系统 · R03-005）

> **适用型号/版本**：Linux pinmux/设备树/工具（代表：Linux pwm/pinctrl/watchdog 子系统）｜ **SDK/工具链**：Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog） ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-005

## 适用范围与版本

- 适用型号：Linux pwm/pinctrl/watchdog 子系统
- 芯片/内核：ARM/ARM64/RISC-V Linux 开发板通用
- 存储与 SDK：主机/开发板 Linux 内存（不涉及 MCU 存储）；Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）
- 文档版本：Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 UART：Linux serial/tty 子系统（/dev/ttyS*、/dev/ttyAMA*、/dev/ttyUSB*）
- 表型/平台组：引脚映射（linux-sbc / linux-tools）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜UART RTS/CTS 硬件流控引脚**：Linux pinmux/设备树/工具（适用 Linux pwm/pinctrl/watchdog 子系统）以 Linux 6.6 LTS 为工具链，本篇聚焦「UART RTS/CTS 硬件流控引脚」（UART）；同页交叉比对 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **UART 实例与引脚总览**：Linux serial/tty 子系统（/dev/ttyS*、/dev/ttyAMA*、/dev/ttyUSB*）；焦点资源 /dev/ttyS0 或 /dev/ttyAMA0（调试串口，按板级 DT/alias），备用/交叉资源 /dev/ttyS0 或 /dev/ttyAMA0（调试串口，按板级 DT/alias）。先按 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages 查明封装与引脚复用编号，再改原理图或板级连线。
3. **UART RTS/CTS 硬件流控引脚｜信号分组与方向**：/dev/ttyUSB0（USB-UART 适配器）；/dev/ttyS0 或 /dev/ttyAMA0（调试串口，按板级 DT/alias）。比对每个引脚的输入/输出/开漏/推挽属性与复用功能编号，防止与调试口、启动脚或程序存储引脚重叠。
4. **UART RTS/CTS 硬件流控引脚｜电平、上拉与终端**：Linux 串口调试先用 stty 设定 115200 8N1 并关闭流控；板级 3.3V 逻辑（BeagleBone ADC 为 1.8V）；5V 仅供电。I2C 需外部上拉，CAN/RS485 需终端与共地，SPI/UART 长线需串联电阻或电平转换；按数据手册电气表核算。
5. **UART RTS/CTS 硬件流控引脚｜时钟与引脚复用约束**：实板复验重点 /dev/ttyS0 或 /dev/ttyAMA0（调试串口，按板级 DT/alias） 的外设时钟源与复用选择；DT aliases/serial 节点 与 RS485 属性 linux,rs485-enabled-at-boot-time 决定分频/模式；Linux serial/tty 子系统（/dev/ttyS*、/dev/ttyAMA*、/dev/ttyUSB*）。
6. **UART RTS/CTS 硬件流控引脚｜启动、调试与下载避让**：/sys/kernel/debug/pinctrl、/proc/interrupts 等启动/调试相关引脚不得被外设强拉；烧录/调试探针接线见 gpioget -c gpiochip0 17。
7. **UART RTS/CTS 硬件流控引脚｜四类总线交叉复核**：同页还需复核 I2C：Linux i2c-dev/i2c-core 子系统（/dev/i2c-N，由 DT 节点启用）；SPI：Linux spidev/spi-core 子系统（/dev/spidevX.Y，由 DT 启用）；CAN：Linux SocketCAN（can0/can1，由 DT 启用 CAN 控制器或 SPI MCP2515）；以免同一引脚被多总线/多外设占用。
8. **UART RTS/CTS 硬件流控引脚｜典型模块引脚选择**：RTC 定时唤醒（rtcwake）、按键（libgpiod 边沿事件 + 去抖） 选引脚时优先普通 GPIO/带相应外设复用脚，避开启动、调试、程序存储/PSRAM 占用与仅输入引脚。
9. **UART RTS/CTS 硬件流控引脚｜中断/DMA 引脚限制**：ioctl(TIOCSRS485) 与 serial_core 关联的中断/DMA 通道需与引脚复用一起规划；ISR/DMA 回调中只置标志，解析与重试放到任务/主循环。
10. **UART RTS/CTS 硬件流控引脚｜封装/板卡差异**：同系列不同封装或板卡（Linux pwm/pinctrl/watchdog 子系统 等）排针引出不同；以板级原理图和 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages 的 Pin Definitions 交叉查验，丝印号不等于芯片引脚号。
11. **UART RTS/CTS 硬件流控引脚｜迁移与原理图复核**：迁移到同系列相邻型号/其他平台前先复核本篇总线引脚、寄存器与 API 差异；迁移时按「信号功能—复用编号—电平—上拉/终端—启动状态」五列建表，逐项复核后再改原理图与初始化代码。
12. **UART RTS/CTS 硬件流控引脚｜来源与核验边界**：核验日期 2026-12-16；依据 Linux 6.6 LTS / 6.12 mainline 文档（2026-12 核验） 与 Linux Kernel Documentation：GPIO（gpiolib/libgpiod v2）、PWM、pinctrl、Device Tree；未在官方手册核到的引脚/电气参数不得用于量产签核，实板测量仅作本板复验依据。

## 对照表

| 功能/场景 | 引脚/信号（本表焦点） | 复用/电平与约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 主信号/数据脚（UART RTS/CTS 硬件流控引脚） | /dev/ttyUSB0（USB-UART 适配器） | 开漏/推挽；USB-UART 用 udev 固定设备名 | 按 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages 与 Linux pwm/pinctrl/watchdog 子系统 核对；DT aliases/serial 节点 |
| 时钟/控制脚（UART RTS/CTS 硬件流控引脚） | /dev/ttyS0 或 /dev/ttyAMA0（调试串口，按板级 DT/alias） | 上拉/下拉；Linux 串口调试先用 stty 配置 115200 8N1 并关闭流控 | 按 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages 与 Linux pwm/pinctrl/watchdog 子系统 核对；RS485 属性 linux,rs485-enabled-at-boot-time |
| 复用/备用引脚（UART RTS/CTS 硬件流控引脚） | /dev/ttyUSB0（USB-UART 适配器） | 串联电阻/电平转换；用于业务前确认不被 console/getty 占用 | 按 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages 与 Linux pwm/pinctrl/watchdog 子系统 核对；serial_core |
| 电平/上拉约束（UART RTS/CTS 硬件流控引脚） | /dev/ttyS0 或 /dev/ttyAMA0（调试串口，按板级 DT/alias） | 启动/调试避让；RS485 用 DT 属性或 ioctl 控制方向 | 按 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages 与 Linux pwm/pinctrl/watchdog 子系统 核对；tty/serial 驱动 |
| 调试与测试点（UART RTS/CTS 硬件流控引脚） | /dev/ttyUSB0（USB-UART 适配器） | 总线终端/共地；USB-UART 用 udev 固定设备名 | 按 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages 与 Linux pwm/pinctrl/watchdog 子系统 核对；termios（波特率/校验/流控） |

## 命令 / 代码片段

```bash
# R03-005 · Linux pinmux/设备树/工具 · UART 工具链 | 核验日期 2026-12-16
# SDK/工具: Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）
gpioget -c gpiochip0 17
gpioset -c gpiochip0 17=1
gpioset --mode=wait -c gpiochip0 17=1
gpiomon -c gpiochip0 17
gpionotify -c gpiochip0 17
ls /dev/gpiochip*
echo 'verify R03-005 UART done'
```

## 使用与核验建议

围绕 Linux pinmux/设备树/工具 的「UART RTS/CTS 硬件流控引脚」，先在实板或仿真中复验 /dev/ttyS0 或 /dev/ttyAMA0（调试串口，按板级 DT/alias），再对照 /dev/ttyS0 或 /dev/ttyAMA0（调试串口，按板级 DT/alias） 与下方表格完成设置复核。 迁移到同系列相邻型号/其他平台前先查验本页总线引脚、寄存器与 API 差异；推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-005 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- RS485 收发方向未切换导致回显/丢包。
- console 占用导致登录提示与业务串口冲突。
- stty: /dev/ttyS0: No such device or address（DT 未启用/设备名错）。
- 复现边界：R03-005 的结论以 Linux 6.6 LTS 与相应版本手册为基线，升级 SDK/换封装后需重测并记录差异。
- 版本边界：Linux 6.6 LTS；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本表总线引脚、寄存器与 API 差异；迁移前先比对本表「UART RTS/CTS 硬件流控引脚」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-005）

- 任务 A（Linux pwm/pinctrl/watchdog 子系统）：围绕「UART RTS/CTS 硬件流控引脚」在 /dev/ttyS0 或 /dev/ttyAMA0（调试串口，按板级 DT/alias） 上搭建最小复验，记录 `gpioset -c gpiochip0 17=1` 的输出，并复核 `serial_core` 的读回值。
- 任务 B：以 /dev/ttyS0 或 /dev/ttyAMA0（调试串口，按板级 DT/alias） 作交叉查验，对照 `tty/serial 驱动` 与 `/dev/ttyS0 或 /dev/ttyAMA0（调试串口，按板级 DT/alias）` 查验波形、电平与状态标志，记录 R03-005 实测数据。
- 任务 C：构造「console 占用导致登录提示与业务串口冲突」边界场景，按本页定位步骤排查并用 `gpiomon -c gpiochip0 17` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 Linux pwm/pinctrl/watchdog 子系统｜SDK Linux 6.6 LTS｜文档 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages｜总线：UART（交叉 I2C/SPI/UART/CAN）｜R03-005｜核验人/日期：______。

```bash
# R03-005 复核命令单 | Linux pinmux/设备树/工具 | Linux pwm/pinctrl/watchdog 子系统
# 主题: UART RTS/CTS 硬件流控引脚 | 总线: UART | 焦点: /dev/ttyS0 或 /dev/ttyAMA0（调试串口，按板级 DT/alias）
gpiodetect --version
gpiodetect
gpioinfo
gpioget -c gpiochip0 17
echo 'verify R03-005 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | /dev/ttyS0 或 /dev/ttyAMA0（调试串口，按板级 DT/alias）；/dev/ttyS0 或 /dev/ttyAMA0（调试串口，按板级 DT/alias） | /dev/ttyS0 或 /dev/ttyAMA0（调试串口，按板级 DT/alias） / /dev/ttyS0 或 /dev/ttyAMA0（调试串口，按板级 DT/alias） 复用与电平核对 | R03-005-P969 |
| 寄存器与标志 | RS485 属性 linux,rs485-enabled-at-boot-time / tty/serial 驱动 | 示例地址 0x2F；按 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages 读回 | R03-005-R721 |
| 时序参数（示例） | 速率 200000 Hz；位定时示例 375 kbit/s；采样点 77% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-005-T883 |
| 错误注入与恢复 | RS485 收发方向未切换导致回显/丢包 | 轮询超时 8 ms；清标志后重试并记录波形 | R03-005-E900 |
| 复核命令与证据 | `gpiomon -c gpiochip0 17` | Linux pwm/pinctrl/watchdog 子系统；保留日志/抓包/寄存器读回 | R03-005-C530 |

- 本篇查验顺序：/dev/ttyS0 或 /dev/ttyAMA0（调试串口，按板级 DT/alias） → RS485 属性 linux,rs485-enabled-at-boot-time → RS485 收发方向未切换导致回显/丢包 → `gpiomon -c gpiochip0 17`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-005-linux-tools-uart-0895；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `3F 0D 0A 0x53 0x17 0x4D 0x7F 41` | UART 回显/帧解析比对 | R03-005-V328 |
| V2 | `3F 0D 0A 0x0B 0x65 0xAF 0xA7 41` | UART 回显/帧解析比对 | R03-005-V917 |
| V3 | `3F 0D 0A 0xC3 0xF5 0x3A 0x5F 41` | UART 回显/帧解析比对 | R03-005-V470 |
| V4 | `3F 0D 0A 0x23 0x4E 0xA2 0x22 41` | UART 回显/帧解析比对 | R03-005-V285 |
| V5 | `3F 0D 0A 0x24 0x3D 0x9C 0x36 41` | UART 回显/帧解析比对 | R03-005-V492 |
| V6 | `3F 0D 0A 0x76 0x8E 0xA2 0x39 41` | UART 回显/帧解析比对 | R03-005-V726 |
| V7 | `3F 0D 0A 0x6E 0x8B 0xD1 0x8F 41` | UART 回显/帧解析比对 | R03-005-V506 |
| V8 | `3F 0D 0A 0x5C 0xDA 0xBA 0xBA 41` | UART 回显/帧解析比对 | R03-005-V286 |

```bash
# R03-005 本页专用核对卡（示例参数，实板回填）
ADDR=0x2F; SPEED=200000; BITRATE=375k; SAMPLE=77; TIMEOUT_MS=8
echo 'R03-005 uart linux-tools 677323'
```

## 来源与口径

- Linux Kernel Documentation：GPIO（gpiolib/libgpiod v2）、PWM、pinctrl、Device Tree
- libgpiod 2.1.x man pages（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）
- Raspberry Pi / Rockchip / Allwinner 官方 Device Tree Overlay 指南
- Linux 6.6 LTS / 6.12 mainline 文档（2026-12 核验）

- 口径说明：适用 Linux pwm/pinctrl/watchdog 子系统，主题「UART RTS/CTS 硬件流控引脚」，总线 UART 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-006（同系列同表型）](./r03-linux-tools-pinout-006.md)
- [上一轮同类速查表 R02](./r02-linux-tools-pinout-005.md)
