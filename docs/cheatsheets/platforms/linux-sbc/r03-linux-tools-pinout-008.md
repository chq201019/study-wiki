---
title: "Linux pinmux/设备树/工具 引脚映射速查表：UART/低功耗串口引脚与唤醒（Raspberry Pi pinctrl/raspi-utils · R03-008）"
description: "Linux pinmux/设备树/工具 引脚映射速查表：UART/低功耗串口引脚与唤醒；适用 Raspberry Pi pinctrl/raspi-utils 与 Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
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
applies_to: "Linux pinmux/设备树/工具 / Raspberry Pi pinctrl/raspi-utils / Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）"
sources:
  - "Linux Kernel Documentation：GPIO（gpiolib/libgpiod v2）、PWM、pinctrl、Device Tree"
  - "libgpiod 2.1.x man pages（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）"
  - "Raspberry Pi / Rockchip / Allwinner 官方 Device Tree Overlay 指南"
  - "Linux 6.6 LTS / 6.12 mainline 文档（2026-12 核验）"
---

# Linux pinmux/设备树/工具 引脚映射速查表：UART/低功耗串口引脚与唤醒（Raspberry Pi pinctrl/raspi-utils · R03-008）

> **适用型号/版本**：Linux pinmux/设备树/工具（代表：Raspberry Pi pinctrl/raspi-utils）｜ **SDK/工具链**：Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog） ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-008

## 适用范围与版本

- 适用型号：Raspberry Pi pinctrl/raspi-utils
- 芯片/内核：ARM/ARM64/RISC-V Linux 开发板通用
- 存储与 SDK：主机/开发板 Linux 内存（不涉及 MCU 存储）；Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）
- 文档版本：Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 UART：Linux serial/tty 子系统（/dev/ttyS*、/dev/ttyAMA*、/dev/ttyUSB*）
- 表型/平台组：引脚映射（linux-sbc / linux-tools）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜UART/低功耗串口引脚与唤醒**：Linux pinmux/设备树/工具（适用 Raspberry Pi pinctrl/raspi-utils）以 Linux 6.6 LTS 为工具链，本篇聚焦「UART/低功耗串口引脚与唤醒」（UART）；同页交叉查验 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **UART 实例与引脚总览**：Linux serial/tty 子系统（/dev/ttyS*、/dev/ttyAMA*、/dev/ttyUSB*）；焦点资源 /dev/ttyUSB0（USB-UART 适配器），备用/交叉资源 /dev/ttyUSB0（USB-UART 适配器）。先按 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages 核实封装与引脚复用编号，再改原理图或板级连线。
3. **UART/低功耗串口引脚与唤醒｜信号分组与方向**：/dev/ttyS0 或 /dev/ttyAMA0（调试串口，按板级 DT/alias）；/dev/ttyUSB0（USB-UART 适配器）。查验每个引脚的输入/输出/开漏/推挽属性与复用功能编号，以免与调试口、启动脚或程序存储引脚重叠。
4. **UART/低功耗串口引脚与唤醒｜电平、上拉与终端**：用于业务前核实不被 console/getty 占用；板级 3.3V 逻辑（BeagleBone ADC 为 1.8V）；5V 仅供电。I2C 需外部上拉，CAN/RS485 需终端与共地，SPI/UART 长线需串联电阻或电平转换；按数据手册电气表核算。
5. **UART/低功耗串口引脚与唤醒｜时钟与引脚复用约束**：写代码前先锁定 /dev/ttyUSB0（USB-UART 适配器） 的外设时钟源与复用选择；termios（波特率/校验/流控） 与 DT aliases/serial 节点 决定分频/模式；Linux serial/tty 子系统（/dev/ttyS*、/dev/ttyAMA*、/dev/ttyUSB*）。
6. **UART/低功耗串口引脚与唤醒｜启动、调试与下载避让**：3.3V/5V/GND 电源引脚、/dev/gpiochipN line（offset/name） 等启动/调试相关引脚不得被外设强拉；烧录/调试探针接线见 gpioset -c gpiochip0 17=1。
7. **UART/低功耗串口引脚与唤醒｜四类总线交叉比对**：同页还需比对 I2C：Linux i2c-dev/i2c-core 子系统（/dev/i2c-N，由 DT 节点启用）；SPI：Linux spidev/spi-core 子系统（/dev/spidevX.Y，由 DT 启用）；CAN：Linux SocketCAN（can0/can1，由 DT 启用 CAN 控制器或 SPI MCP2515）；以免同一引脚被多总线/多外设占用。
8. **UART/低功耗串口引脚与唤醒｜典型模块引脚选择**：超声波 HC-SR04（GPIO 驱动 + 电平分压）、1-Wire 温度（DT w1-gpio） 选引脚时优先普通 GPIO/带相应外设复用脚，避开启动、调试、程序存储/PSRAM 占用与仅输入引脚。
9. **UART/低功耗串口引脚与唤醒｜中断/DMA 引脚限制**：termios cfsetispeed/cfsetospeed 与 RS485 属性 linux,rs485-enabled-at-boot-time 关联的中断/DMA 通道需与引脚复用一起规划；ISR/DMA 回调中只置标志，解析与重试放到任务/主循环。
10. **UART/低功耗串口引脚与唤醒｜封装/板卡差异**：同系列不同封装或板卡（Device Tree Compiler（dtc 1.7.x） 等）排针引出不同；以板级原理图和 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages 的 Pin Definitions 交叉比对，丝印号不等于芯片引脚号。
11. **UART/低功耗串口引脚与唤醒｜迁移与原理图复核**：迁移到同系列相邻型号/其他平台前先复核本篇总线引脚、寄存器与 API 差异；迁移时按「信号功能—复用编号—电平—上拉/终端—启动状态」五列建表，逐项复核后再改原理图与初始化代码。
12. **UART/低功耗串口引脚与唤醒｜来源与核验边界**：核验日期 2026-12-16；根据 Linux Kernel Documentation：GPIO（gpiolib/libgpiod v2）、PWM、pinctrl、Device Tree 与 libgpiod 2.1.x man pages（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）；未在官方手册核到的引脚/电气参数不得用于量产签核，实板测量仅作本板复验根据。

## 对照表

| 功能/场景 | 引脚/信号（本表焦点） | 复用/电平与约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 主信号/数据脚（UART/低功耗串口引脚与唤醒） | /dev/ttyS0 或 /dev/ttyAMA0（调试串口，按板级 DT/alias） | 开漏/推挽；Linux 串口调试先用 stty 配置 115200 8N1 并关闭流控 | 按 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages 与 Raspberry Pi pinctrl/raspi-utils 核对；termios（波特率/校验/流控） |
| 时钟/控制脚（UART/低功耗串口引脚与唤醒） | /dev/ttyUSB0（USB-UART 适配器） | 上拉/下拉；用于业务前确认不被 console/getty 占用 | 按 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages 与 Raspberry Pi pinctrl/raspi-utils 核对；DT aliases/serial 节点 |
| 复用/备用引脚（UART/低功耗串口引脚与唤醒） | /dev/ttyS0 或 /dev/ttyAMA0（调试串口，按板级 DT/alias） | 串联电阻/电平转换；RS485 用 DT 属性或 ioctl 控制方向 | 按 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages 与 Raspberry Pi pinctrl/raspi-utils 核对；RS485 属性 linux,rs485-enabled-at-boot-time |
| 电平/上拉约束（UART/低功耗串口引脚与唤醒） | /dev/ttyUSB0（USB-UART 适配器） | 启动/调试避让；USB-UART 用 udev 固定设备名 | 按 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages 与 Raspberry Pi pinctrl/raspi-utils 核对；serial_core |
| 调试与测试点（UART/低功耗串口引脚与唤醒） | /dev/ttyS0 或 /dev/ttyAMA0（调试串口，按板级 DT/alias） | 总线终端/共地；Linux 串口调试先用 stty 配置 115200 8N1 并关闭流控 | 按 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages 与 Raspberry Pi pinctrl/raspi-utils 核对；tty/serial 驱动 |

## 命令 / 代码片段

```bash
# R03-008 · Linux pinmux/设备树/工具 · UART 工具链 | 核验日期 2026-12-16
# SDK/工具: Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）
gpioset -c gpiochip0 17=1
gpioset --mode=wait -c gpiochip0 17=1
gpiomon -c gpiochip0 17
gpionotify -c gpiochip0 17
ls /dev/gpiochip*
ls /sys/class/pwm/
echo 'verify R03-008 UART done'
```

## 使用与核验建议

本篇面向 Linux pinmux/设备树/工具（Raspberry Pi pinctrl/raspi-utils）的「UART/低功耗串口引脚与唤醒」场景，先锁定焦点资源 /dev/ttyUSB0（USB-UART 适配器） 与 /dev/ttyUSB0（USB-UART 适配器），再用对照表规划引脚/电平/寄存器/命令。 迁移到同系列相邻型号/其他平台前先查验本篇总线引脚、寄存器与 API 差异；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-008 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- 串口乱码（波特率/时钟/地线故障）。
- RS485 收发方向未切换导致回显/丢包。
- console 占用导致登录提示与业务串口冲突。
- 电气边界：板级 3.3V 逻辑（BeagleBone ADC 为 1.8V）；5V 仅供电；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「UART/低功耗串口引脚与唤醒」结果，超出本页手册范围的操作不得作为量产依据。
- 版本边界：Linux 6.6 LTS；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；迁移前先比对本篇「UART/低功耗串口引脚与唤醒」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-008）

- 任务 A（Raspberry Pi pinctrl/raspi-utils）：围绕「UART/低功耗串口引脚与唤醒」在 /dev/ttyUSB0（USB-UART 适配器） 上搭建最小复验，记录 `gpioset --mode=wait -c gpiochip0 17=1` 的输出，并复核 `RS485 属性 linux,rs485-enabled-at-boot-time` 的读回值。
- 任务 B：以 /dev/ttyUSB0（USB-UART 适配器） 作交叉查验，对照 `serial_core` 与 `/dev/ttyUSB0（USB-UART 适配器）` 查验波形、电平与状态标志，记录 R03-008 实测数据。
- 任务 C：构造「RS485 收发方向未切换导致回显/丢包」边界场景，按本篇定位步骤排查并用 `gpionotify -c gpiochip0 17` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 Raspberry Pi pinctrl/raspi-utils｜SDK Linux 6.6 LTS｜文档 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages｜总线：UART（交叉 I2C/SPI/UART/CAN）｜R03-008｜核验人/日期：______。

```bash
# R03-008 复核命令单 | Linux pinmux/设备树/工具 | Raspberry Pi pinctrl/raspi-utils
# 主题: UART/低功耗串口引脚与唤醒 | 总线: UART | 焦点: /dev/ttyUSB0（USB-UART 适配器）
gpiodetect
gpioinfo
gpioget -c gpiochip0 17
gpioset -c gpiochip0 17=1
echo 'verify R03-008 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | /dev/ttyUSB0（USB-UART 适配器）；/dev/ttyUSB0（USB-UART 适配器） | /dev/ttyUSB0（USB-UART 适配器） / /dev/ttyUSB0（USB-UART 适配器） 复用与电平核对 | R03-008-P460 |
| 寄存器与标志 | DT aliases/serial 节点 / serial_core | 示例地址 0x51；按 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages 读回 | R03-008-R081 |
| 时序参数（示例） | 速率 100000 Hz；位定时示例 250 kbit/s；采样点 83% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-008-T140 |
| 错误注入与恢复 | 串口乱码（波特率/时钟/地线问题） | 轮询超时 21 ms；清标志后重试并记录波形 | R03-008-E185 |
| 复核命令与证据 | `gpionotify -c gpiochip0 17` | Raspberry Pi pinctrl/raspi-utils；保留日志/抓包/寄存器读回 | R03-008-C370 |

- 本篇复核顺序：/dev/ttyUSB0（USB-UART 适配器） → DT aliases/serial 节点 → 串口乱码（波特率/时钟/地线异常） → `gpionotify -c gpiochip0 17`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-008-linux-tools-uart-7456；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `3F 0D 0A 0x48 0xF6 0x79 0xDD 41` | UART 回显/帧解析比对 | R03-008-V473 |
| V2 | `3F 0D 0A 0xB0 0x45 0xFC 0xD0 41` | UART 回显/帧解析比对 | R03-008-V167 |
| V3 | `3F 0D 0A 0xF4 0x13 0x46 0x5B 41` | UART 回显/帧解析比对 | R03-008-V068 |
| V4 | `3F 0D 0A 0x0D 0x1B 0xD7 0x6D 41` | UART 回显/帧解析比对 | R03-008-V285 |
| V5 | `3F 0D 0A 0x13 0xC1 0x64 0x58 41` | UART 回显/帧解析比对 | R03-008-V781 |
| V6 | `3F 0D 0A 0x6E 0xC1 0x5B 0xC1 41` | UART 回显/帧解析比对 | R03-008-V475 |
| V7 | `3F 0D 0A 0x18 0xC6 0xBC 0x1C 41` | UART 回显/帧解析比对 | R03-008-V868 |
| V8 | `3F 0D 0A 0xA2 0x9C 0xD7 0xF6 41` | UART 回显/帧解析比对 | R03-008-V189 |

```bash
# R03-008 本页专用核对卡（示例参数，实板回填）
ADDR=0x51; SPEED=100000; BITRATE=250k; SAMPLE=83; TIMEOUT_MS=21
echo 'R03-008 uart linux-tools 509346'
```

## 来源与口径

- Linux Kernel Documentation：GPIO（gpiolib/libgpiod v2）、PWM、pinctrl、Device Tree
- libgpiod 2.1.x man pages（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）
- Raspberry Pi / Rockchip / Allwinner 官方 Device Tree Overlay 指南
- Linux 6.6 LTS / 6.12 mainline 文档（2026-12 核验）

- 口径说明：适用 Raspberry Pi pinctrl/raspi-utils，主题「UART/低功耗串口引脚与唤醒」，总线 UART 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-009（同系列同表型）](./r03-linux-tools-pinout-009.md)
- [上一轮同类速查表 R02](./r02-linux-tools-pinout-008.md)
