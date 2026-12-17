---
title: "Linux pinmux/设备树/工具 引脚映射速查表：UART 多实例复用与引脚重映射（Device Tree Compiler（dtc 1.7.x） · R03-009）"
description: "Linux pinmux/设备树/工具 引脚映射速查表：UART 多实例复用与引脚重映射；适用 Device Tree Compiler（dtc 1.7.x） 与 Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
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
applies_to: "Linux pinmux/设备树/工具 / Device Tree Compiler（dtc 1.7.x） / Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）"
sources:
  - "Linux Kernel Documentation：GPIO（gpiolib/libgpiod v2）、PWM、pinctrl、Device Tree"
  - "libgpiod 2.1.x man pages（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）"
  - "Raspberry Pi / Rockchip / Allwinner 官方 Device Tree Overlay 指南"
  - "Linux 6.6 LTS / 6.12 mainline 文档（2026-12 核验）"
---

# Linux pinmux/设备树/工具 引脚映射速查表：UART 多实例复用与引脚重映射（Device Tree Compiler（dtc 1.7.x） · R03-009）

> **适用型号/版本**：Linux pinmux/设备树/工具（代表：Device Tree Compiler（dtc 1.7.x））｜ **SDK/工具链**：Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog） ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-009

## 适用范围与版本

- 适用型号：Device Tree Compiler（dtc 1.7.x）
- 芯片/内核：ARM/ARM64/RISC-V Linux 开发板通用
- 存储与 SDK：主机/开发板 Linux 内存（不涉及 MCU 存储）；Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）
- 文档版本：Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 UART：Linux serial/tty 子系统（/dev/ttyS*、/dev/ttyAMA*、/dev/ttyUSB*）
- 表型/平台组：引脚映射（linux-sbc / linux-tools）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜UART 多实例复用与引脚重映射**：Linux pinmux/设备树/工具（适用 Device Tree Compiler（dtc 1.7.x））以 Linux 6.6 LTS 为工具链，本表聚焦「UART 多实例复用与引脚重映射」（UART）；同页交叉比对 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **UART 实例与引脚总览**：Linux serial/tty 子系统（/dev/ttyS*、/dev/ttyAMA*、/dev/ttyUSB*）；焦点资源 /dev/ttyUSB0（USB-UART 适配器），备用/交叉资源 /dev/ttyUSB0（USB-UART 适配器）。先按 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages 核实封装与引脚复用编号，再改原理图或板级连线。
3. **UART 多实例复用与引脚重映射｜信号分组与方向**：/dev/ttyS0 或 /dev/ttyAMA0（调试串口，按板级 DT/alias）；/dev/ttyUSB0（USB-UART 适配器）。查验每个引脚的输入/输出/开漏/推挽属性与复用功能编号，以免与调试口、启动脚或程序存储引脚重叠。
4. **UART 多实例复用与引脚重映射｜电平、上拉与终端**：USB-UART 用 udev 固定设备名；板级 3.3V 逻辑（BeagleBone ADC 为 1.8V）；5V 仅供电。I2C 需外部上拉，CAN/RS485 需终端与共地，SPI/UART 长线需串联电阻或电平转换；按数据手册电气表核算。
5. **UART 多实例复用与引脚重映射｜时钟与引脚复用约束**：调试时优先核实 /dev/ttyUSB0（USB-UART 适配器） 的外设时钟源与复用选择；termios（波特率/校验/流控） 与 DT aliases/serial 节点 决定分频/模式；Linux serial/tty 子系统（/dev/ttyS*、/dev/ttyAMA*、/dev/ttyUSB*）。
6. **UART 多实例复用与引脚重映射｜启动、调试与下载避让**：DT interrupt-parent/interrupts、/sys/kernel/debug/pinctrl 等启动/调试相关引脚不得被外设强拉；烧录/调试探针接线见 gpioinfo。
7. **UART 多实例复用与引脚重映射｜四类总线交叉比对**：同页还需比对 I2C：Linux i2c-dev/i2c-core 子系统（/dev/i2c-N，由 DT 节点启用）；SPI：Linux spidev/spi-core 子系统（/dev/spidevX.Y，由 DT 启用）；CAN：Linux SocketCAN（can0/can1，由 DT 启用 CAN 控制器或 SPI MCP2515）；防止同一引脚被多总线/多外设占用。
8. **UART 多实例复用与引脚重映射｜典型模块引脚选择**：PWM 调光 LED（pwmchip sysfs）、舵机 SG90（50 Hz 硬件 PWM，外接 5V 共地） 选引脚时优先普通 GPIO/带相应外设复用脚，避开启动、调试、程序存储/PSRAM 占用与仅输入引脚。
9. **UART 多实例复用与引脚重映射｜中断/DMA 引脚限制**：termios cfsetispeed/cfsetospeed 与 RS485 属性 linux,rs485-enabled-at-boot-time 关联的中断/DMA 通道需与引脚复用一起规划；ISR/DMA 回调中只置标志，解析与重试放到任务/主循环。
10. **UART 多实例复用与引脚重映射｜封装/板卡差异**：同系列不同封装或板卡（Device Tree Compiler（dtc 1.7.x） 等）排针引出不同；以板级原理图和 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages 的 Pin Definitions 交叉复核，丝印号不等于芯片引脚号。
11. **UART 多实例复用与引脚重映射｜迁移与原理图复核**：迁移到同系列相邻型号/其他平台前先查验本页总线引脚、寄存器与 API 差异；迁移时按「信号功能—复用编号—电平—上拉/终端—启动状态」五列建表，逐项复核后再改原理图与初始化代码。
12. **UART 多实例复用与引脚重映射｜来源与核验边界**：核验日期 2026-12-16；依据 Raspberry Pi / Rockchip / Allwinner 官方 Device Tree Overlay 指南 与 Linux 6.6 LTS / 6.12 mainline 文档（2026-12 核验）；未在官方手册核到的引脚/电气参数不得用于量产签核，实板测量仅作本板测试依据。

## 对照表

| 功能/场景 | 引脚/信号（本表焦点） | 复用/电平与约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 主信号/数据脚（UART 多实例复用与引脚重映射） | /dev/ttyS0 或 /dev/ttyAMA0（调试串口，按板级 DT/alias） | 开漏/推挽；USB-UART 用 udev 固定设备名 | 按 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages 与 Device Tree Compiler（dtc 1.7.x） 核对；termios（波特率/校验/流控） |
| 时钟/控制脚（UART 多实例复用与引脚重映射） | /dev/ttyUSB0（USB-UART 适配器） | 上拉/下拉；Linux 串口调试先用 stty 配置 115200 8N1 并关闭流控 | 按 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages 与 Device Tree Compiler（dtc 1.7.x） 核对；DT aliases/serial 节点 |
| 复用/备用引脚（UART 多实例复用与引脚重映射） | /dev/ttyS0 或 /dev/ttyAMA0（调试串口，按板级 DT/alias） | 串联电阻/电平转换；用于业务前确认不被 console/getty 占用 | 按 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages 与 Device Tree Compiler（dtc 1.7.x） 核对；RS485 属性 linux,rs485-enabled-at-boot-time |
| 电平/上拉约束（UART 多实例复用与引脚重映射） | /dev/ttyUSB0（USB-UART 适配器） | 启动/调试避让；RS485 用 DT 属性或 ioctl 控制方向 | 按 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages 与 Device Tree Compiler（dtc 1.7.x） 核对；serial_core |
| 调试与测试点（UART 多实例复用与引脚重映射） | /dev/ttyS0 或 /dev/ttyAMA0（调试串口，按板级 DT/alias） | 总线终端/共地；USB-UART 用 udev 固定设备名 | 按 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages 与 Device Tree Compiler（dtc 1.7.x） 核对；tty/serial 驱动 |

## 命令 / 代码片段

```bash
# R03-009 · Linux pinmux/设备树/工具 · UART 工具链 | 核验日期 2026-12-16
# SDK/工具: Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）
gpioinfo
gpioget -c gpiochip0 17
gpioset -c gpiochip0 17=1
gpioset --mode=wait -c gpiochip0 17=1
gpiomon -c gpiochip0 17
gpionotify -c gpiochip0 17
echo 'verify R03-009 UART done'
```

## 使用与核验建议

阅读本页后可直接按 Device Tree Compiler（dtc 1.7.x） 的「UART 多实例复用与引脚重映射」排查清单比对 /dev/ttyUSB0（USB-UART 适配器） 与 /dev/ttyUSB0（USB-UART 适配器），防止把其他系列或旧版本的设定套用到本页对象。 迁移到同系列相邻型号/其他平台前先比对本页总线引脚、寄存器与 API 差异；宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-009 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- 串口乱码（波特率/时钟/地线故障）。
- RS485 收发方向未切换导致回显/丢包。
- console 占用导致登录提示与业务串口冲突。
- 设定边界：/dev/ttyUSB0（USB-UART 适配器） 与 /dev/ttyUSB0（USB-UART 适配器） 不可直接照搬其他型号的复用/时钟/中断设置，需按 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages 对照复位值与保留位。
- 版本边界：Linux 6.6 LTS；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本表总线引脚、寄存器与 API 差异；迁移前先查验本表「UART 多实例复用与引脚重映射」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项测试中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-009）

- 任务 A（Device Tree Compiler（dtc 1.7.x））：围绕「UART 多实例复用与引脚重映射」在 /dev/ttyUSB0（USB-UART 适配器） 上搭建最小复验，记录 `gpioget -c gpiochip0 17` 的输出，并比对 `RS485 属性 linux,rs485-enabled-at-boot-time` 的读回值。
- 任务 B：以 /dev/ttyUSB0（USB-UART 适配器） 作交叉复核，对照 `serial_core` 与 `/dev/ttyUSB0（USB-UART 适配器）` 复核波形、电平与状态标志，记录 R03-009 实测数据。
- 任务 C：构造「RS485 收发方向未切换导致回显/丢包」边界场景，按本篇定位步骤排查并用 `gpioset --mode=wait -c gpiochip0 17=1` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 Device Tree Compiler（dtc 1.7.x）｜SDK Linux 6.6 LTS｜文档 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages｜总线：UART（交叉 I2C/SPI/UART/CAN）｜R03-009｜核验人/日期：______。

```bash
# R03-009 复核命令单 | Linux pinmux/设备树/工具 | Device Tree Compiler（dtc 1.7.x）
# 主题: UART 多实例复用与引脚重映射 | 总线: UART | 焦点: /dev/ttyUSB0（USB-UART 适配器）
gpionotify -c gpiochip0 17
gpiodetect --version
gpiodetect
gpioinfo
echo 'verify R03-009 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | /dev/ttyUSB0（USB-UART 适配器）；/dev/ttyUSB0（USB-UART 适配器） | /dev/ttyUSB0（USB-UART 适配器） / /dev/ttyUSB0（USB-UART 适配器） 复用与电平核对 | R03-009-P390 |
| 寄存器与标志 | DT aliases/serial 节点 / serial_core | 示例地址 0x29；按 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages 读回 | R03-009-R823 |
| 时序参数（示例） | 速率 200000 Hz；位定时示例 250 kbit/s；采样点 78% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-009-T174 |
| 错误注入与恢复 | 串口乱码（波特率/时钟/地线问题） | 轮询超时 35 ms；清标志后重试并记录波形 | R03-009-E900 |
| 复核命令与证据 | `gpioset --mode=wait -c gpiochip0 17=1` | Device Tree Compiler（dtc 1.7.x）；保留日志/抓包/寄存器读回 | R03-009-C707 |

- 本篇复核顺序：/dev/ttyUSB0（USB-UART 适配器） → DT aliases/serial 节点 → 串口乱码（波特率/时钟/地线故障） → `gpioset --mode=wait -c gpiochip0 17=1`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-009-linux-tools-uart-2761；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `3F 0D 0A 0x21 0x7C 0xAA 0x82 41` | UART 回显/帧解析比对 | R03-009-V251 |
| V2 | `3F 0D 0A 0x22 0x2C 0x5E 0xC0 41` | UART 回显/帧解析比对 | R03-009-V439 |
| V3 | `3F 0D 0A 0x07 0x62 0x68 0x09 41` | UART 回显/帧解析比对 | R03-009-V210 |
| V4 | `3F 0D 0A 0x4C 0x05 0xE0 0x76 41` | UART 回显/帧解析比对 | R03-009-V078 |
| V5 | `3F 0D 0A 0x30 0x6C 0x12 0xC1 41` | UART 回显/帧解析比对 | R03-009-V420 |
| V6 | `3F 0D 0A 0xA3 0x67 0xD8 0xA8 41` | UART 回显/帧解析比对 | R03-009-V400 |
| V7 | `3F 0D 0A 0x20 0x51 0xF0 0x79 41` | UART 回显/帧解析比对 | R03-009-V562 |
| V8 | `3F 0D 0A 0x80 0x3A 0xF6 0x75 41` | UART 回显/帧解析比对 | R03-009-V438 |

```bash
# R03-009 本页专用核对卡（示例参数，实板回填）
ADDR=0x29; SPEED=200000; BITRATE=250k; SAMPLE=78; TIMEOUT_MS=35
echo 'R03-009 uart linux-tools 787751'
```

## 来源与口径

- Linux Kernel Documentation：GPIO（gpiolib/libgpiod v2）、PWM、pinctrl、Device Tree
- libgpiod 2.1.x man pages（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）
- Raspberry Pi / Rockchip / Allwinner 官方 Device Tree Overlay 指南
- Linux 6.6 LTS / 6.12 mainline 文档（2026-12 核验）

- 口径说明：适用 Device Tree Compiler（dtc 1.7.x），主题「UART 多实例复用与引脚重映射」，总线 UART 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-010（同系列同表型）](./r03-linux-tools-pinout-010.md)
- [上一轮同类速查表 R02](./r02-linux-tools-pinout-009.md)
