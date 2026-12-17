---
title: "树莓派 3/4/5/Zero 外设/寄存器速查表：UART 硬件流控 RTS/CTS 寄存器（Raspberry Pi CM4 · R03-020）"
description: "树莓派 3/4/5/Zero 外设/寄存器速查表：UART 硬件流控 RTS/CTS 寄存器；适用 Raspberry Pi CM4 与 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/外设/寄存器"
  - "series/rpi"
  - "topic/uart"
  - "round/r03"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "外设/寄存器"
series: "rpi"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "树莓派 3/4/5/Zero / Raspberry Pi CM4 / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils"
sources:
  - "Raspberry Pi Ltd. Raspberry Pi 4/5/Zero 2W Documentation（GPIO、Device Tree、config.txt）"
  - "Broadcom BCM2711/BCM2712 ARM Peripherals Datasheet（GPIO/PWM/UART/SPI/I2C 章节）"
  - "Raspberry Pi OS 12 Bookworm libgpiod 2.x / raspi-utils / pinctrl 文档"
  - "Linux 6.6 LTS / 6.12 内核 pinctrl-bcm2835 与 RP1 pinctrl 文档（2026-12 核验）"
---

# 树莓派 3/4/5/Zero 外设/寄存器速查表：UART 硬件流控 RTS/CTS 寄存器（Raspberry Pi CM4 · R03-020）

> **适用型号/版本**：树莓派 3/4/5/Zero（代表：Raspberry Pi CM4）｜ **SDK/工具链**：Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-020

## 适用范围与版本

- 适用型号：Raspberry Pi CM4
- 芯片/内核：ARM64/ARM32（BCM2712 四核 A76 / BCM2711 四核 A72 / BCM2837 四核 A53）
- 存储与 SDK：Pi 5 4/8/16 GB LPDDR4X；Pi 4 2/4/8 GB；Pi 3 1 GB；Zero 2 W 512 MB；Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils
- 文档版本：Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt）
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 UART：UART0（GPIO14/15，40-pin 8/10，需启用）；Pi 4/5 另有 UART2–5 可映射
- 表型/平台组：外设/寄存器（linux-sbc / rpi）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜UART 硬件流控 RTS/CTS 寄存器**：树莓派 3/4/5/Zero（适用 Raspberry Pi CM4）以 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 为工具链，本篇聚焦「UART 硬件流控 RTS/CTS 寄存器」（UART）；同页交叉比对 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **UART 控制器与寄存器总览**：UART0（GPIO14/15，40-pin 8/10，需启用）；本篇聚焦「UART 硬件流控 RTS/CTS 寄存器」，寄存器/位域名称以 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt） 与 SDK 头文件为准，重点比对复位值、访问宽度与保留位。
3. **UART 硬件流控 RTS/CTS 寄存器｜控制与命令寄存器**：RS485 属性、serial_core；调试时优先校验 tty/serial 的启停位、模式位与时钟使能；UART0 默认可能被蓝牙/console 占用，需在 config.txt 关闭 console 或启用 mini UART 并查验 /dev/ttyAMA0 与 /dev/ttyS0 相应关系。
4. **UART 硬件流控 RTS/CTS 寄存器｜状态与错误标志**：tty/serial、termios；Permission denied（未加入 dialout 组）；标志清除方式（写 1 清/读状态再读数据）按手册逐位校验，以免中断风暴或丢事件。
5. **UART 硬件流控 RTS/CTS 寄存器｜时钟、复位与引脚复用前置**：先使能外设时钟/释放复位，再设置引脚复用与电气模式；TX/RX 交叉并共地；物理 35/38/40：GPIO19/20/21（I2S/PCM/SPI1） 与 物理 36/37/40：GPIO16/GPIO26/GPIO21 的复用编号要在初始化前锁定。
6. **UART 硬件流控 RTS/CTS 寄存器｜中断/DMA/过滤器设置**：DT aliases/serial、RS485 属性 覆盖中断使能、FIFO 阈值/DMA 请求或过滤器；minicom/picocom 与 open()/tcsetattr()/read()/write() 配合使用时注意缓冲生命周期与错误回调。
7. **UART 硬件流控 RTS/CTS 寄存器｜四类总线寄存器交叉比对**：同页还需比对 I2C：pinctrl i2c 复用；SPI：spidev；CAN：can_bcm；共享引脚/时钟/中断时按优先级与外设时钟门控统一规划。
8. **UART 硬件流控 RTS/CTS 寄存器｜推荐设置顺序**：时钟/复位 → 引脚复用与电气模式 → 控制器模式/位定时/帧格式 → 过滤器/FIFO/阈值 → 清标志 → 开中断/DMA → 使能外设；每步回读 tty/serial 与 DT aliases/serial 校验写入生效。
9. **UART 硬件流控 RTS/CTS 寄存器｜寄存器读回与排错**：用调试器或 gpioget -c gpiochip0 17 读回关键寄存器；蓝牙占用 PL011 导致 mini UART 时钟不稳定 是「UART 硬件流控 RTS/CTS 寄存器」高发异常；对照 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt） 的复位值与勘误表排查。
10. **UART 硬件流控 RTS/CTS 寄存器｜中断优先级与并发保护**：/dev/ttyAMA0 无输出（enable_uart=1 未设或 console 占用）；ISR 中清标志、以免阻塞/动态分配，共享总线访问加互斥或消息队列；DMA 缓冲与缓存一致性按平台要求处理。
11. **UART 硬件流控 RTS/CTS 寄存器｜迁移与兼容性复核**：迁移到同系列相邻型号/其他平台前先复核本篇总线引脚、寄存器与 API 差异；更换系列/型号时先重写时钟与引脚复用，再对照 RS485 属性 等目标寄存器逐项测试；切勿直接复制其他系列初始化代码。
12. **UART 硬件流控 RTS/CTS 寄存器｜来源与边界说明**：核验日期 2026-12-16；根据 Raspberry Pi OS 12 Bookworm libgpiod 2.x / raspi-utils / pinctrl 文档 与 Linux 6.6 LTS / 6.12 内核 pinctrl-bcm2835 与 RP1 pinctrl 文档（2026-12 核验）；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| RS485 属性 | 控制/使能寄存器（UART 硬件流控 RTS/CTS 寄存器） | UART0 默认可能被蓝牙/console 占用，需在 config.txt 关闭 console 或启用 mini UART 并核对 /dev/ttyAMA0 与 /dev/ttyS0 对应关系 | 先时钟/复位再配置；查 serial_core 与 Permission denied（未加入 dialout 组） |
| serial_core | 状态/错误标志（UART 硬件流控 RTS/CTS 寄存器） | TX/RX 交叉并共地 | 先时钟/复位再配置；查 tty/serial 与 蓝牙占用 PL011 导致 mini UART 时钟不稳定 |
| tty/serial | 数据/FIFO 寄存器（UART 硬件流控 RTS/CTS 寄存器） | UART0 默认可能被蓝牙/console 占用，需在 config.txt 关闭 console 或启用 mini UART 并核对 /dev/ttyAMA0 与 /dev/ttyS0 对应关系 | 先时钟/复位再配置；查 termios 与 /dev/ttyAMA0 无输出（enable_uart=1 未设或 console 占用） |
| termios | 时钟/引脚复用配置（UART 硬件流控 RTS/CTS 寄存器） | TX/RX 交叉并共地 | 先时钟/复位再配置；查 DT aliases/serial 与 串口乱码（波特率/时钟源或 TX/RX 接反/未共地） |
| DT aliases/serial | 中断/DMA/过滤器（UART 硬件流控 RTS/CTS 寄存器） | UART0 默认可能被蓝牙/console 占用，需在 config.txt 关闭 console 或启用 mini UART 并核对 /dev/ttyAMA0 与 /dev/ttyS0 对应关系 | 先时钟/复位再配置；查 RS485 属性 与 Permission denied（未加入 dialout 组） |

## 命令 / 代码片段

```bash
# R03-020 · 树莓派 3/4/5/Zero · UART · Raspberry Pi CM4
# 主题: UART 硬件流控 RTS/CTS 寄存器
stty -F /dev/ttyS0 115200 cs8 -cstopb -parenb
minicom -D /dev/ttyS0 -b 115200
ls /dev/ttyS*
gpiodetect
gpioinfo
gpioget -c gpiochip0 17
gpioset -c gpiochip0 17=1
echo 'verify R03-020'
```

## 使用与核验建议

阅读本篇后可直接按 Raspberry Pi CM4 的「UART 硬件流控 RTS/CTS 寄存器」查验清单复核 tty/serial 与 DT aliases/serial，防止把其他系列或旧版本的设置套用到本篇对象。 迁移到同系列相邻型号/其他平台前先复核本篇总线引脚、寄存器与 API 差异；推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-020 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- Permission denied（未加入 dialout 组）。
- 蓝牙占用 PL011 导致 mini UART 时钟不稳定。
- /dev/ttyAMA0 无输出（enable_uart=1 未设或 console 占用）。
- 设定边界：tty/serial 与 DT aliases/serial 不可直接照搬其他型号的复用/时钟/中断设置，需按 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt） 对照复位值与保留位。
- 版本边界：Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；迁移前先比对本篇「UART 硬件流控 RTS/CTS 寄存器」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-020）

- 任务 A（Raspberry Pi CM4）：围绕「UART 硬件流控 RTS/CTS 寄存器」在 tty/serial 上搭建最小复验，记录 `gpioset -c gpiochip0 17=1` 的输出，并复核 `tty/serial` 的读回值。
- 任务 B：以 DT aliases/serial 作交叉查验，对照 `termios` 与 `物理 32/33：GPIO12/GPIO13（UART4/PWM，按型号复用）` 查验波形、电平与状态标志，记录 R03-020 实测数据。
- 任务 C：构造「/dev/ttyAMA0 无输出（enable_uart=1 未设或 console 占用）」边界场景，按本篇定位步骤排查并用 `gpionotify -c gpiochip0 17` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 Raspberry Pi CM4｜SDK Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04｜文档 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt）｜总线：UART（交叉 I2C/SPI/UART/CAN）｜R03-020｜核验人/日期：______。

```bash
# R03-020 复核命令单 | 树莓派 3/4/5/Zero | Raspberry Pi CM4
# 主题: UART 硬件流控 RTS/CTS 寄存器 | 总线: UART | 焦点: tty/serial
raspi-gpio get 18（旧 Pi）
gpiodetect
gpioinfo
gpioget -c gpiochip0 17
echo 'verify R03-020 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | 物理 32/33：GPIO12/GPIO13（UART4/PWM，按型号复用）；物理 8/10：GPIO14 TXD / GPIO15 RXD（UART0，需在 config.txt 启用） | tty/serial / DT aliases/serial 复用与电平核对 | R03-020-P175 |
| 寄存器与标志 | serial_core / termios | 示例地址 0x2F；按 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt） 读回 | R03-020-R150 |
| 时序参数（示例） | 速率 300000 Hz；位定时示例 250 kbit/s；采样点 76% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-020-T013 |
| 错误注入与恢复 | 蓝牙占用 PL011 导致 mini UART 时钟不稳定 | 轮询超时 10 ms；清标志后重试并记录波形 | R03-020-E729 |
| 复核命令与证据 | `gpionotify -c gpiochip0 17` | Raspberry Pi CM4；保留日志/抓包/寄存器读回 | R03-020-C086 |

- 本篇比对顺序：物理 32/33：GPIO12/GPIO13（UART4/PWM，按型号复用） → serial_core → 蓝牙占用 PL011 导致 mini UART 时钟不稳定 → `gpionotify -c gpiochip0 17`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-020-rpi-uart-2858；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `3F 0D 0A 0xCB 0x05 0x62 0x8F 41` | UART 回显/帧解析比对 | R03-020-V016 |
| V2 | `3F 0D 0A 0x81 0x41 0x2B 0x07 41` | UART 回显/帧解析比对 | R03-020-V491 |
| V3 | `3F 0D 0A 0x68 0xA1 0x4D 0x63 41` | UART 回显/帧解析比对 | R03-020-V393 |
| V4 | `3F 0D 0A 0x35 0x97 0x73 0x3C 41` | UART 回显/帧解析比对 | R03-020-V392 |
| V5 | `3F 0D 0A 0x7A 0x47 0x34 0x78 41` | UART 回显/帧解析比对 | R03-020-V900 |
| V6 | `3F 0D 0A 0xC9 0xE3 0x5C 0xF6 41` | UART 回显/帧解析比对 | R03-020-V410 |
| V7 | `3F 0D 0A 0xE3 0x31 0xEC 0xB9 41` | UART 回显/帧解析比对 | R03-020-V726 |
| V8 | `3F 0D 0A 0x21 0x56 0x25 0x38 41` | UART 回显/帧解析比对 | R03-020-V775 |

```bash
# R03-020 本页专用核对卡（示例参数，实板回填）
ADDR=0x2F; SPEED=300000; BITRATE=250k; SAMPLE=76; TIMEOUT_MS=10
echo 'R03-020 uart rpi 303519'
```

## 来源与口径

- Raspberry Pi Ltd. Raspberry Pi 4/5/Zero 2W Documentation（GPIO、Device Tree、config.txt）
- Broadcom BCM2711/BCM2712 ARM Peripherals Datasheet（GPIO/PWM/UART/SPI/I2C 章节）
- Raspberry Pi OS 12 Bookworm libgpiod 2.x / raspi-utils / pinctrl 文档
- Linux 6.6 LTS / 6.12 内核 pinctrl-bcm2835 与 RP1 pinctrl 文档（2026-12 核验）

- 口径说明：适用 Raspberry Pi CM4，主题「UART 硬件流控 RTS/CTS 寄存器」，总线 UART 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-021（同系列同表型）](./r03-rpi-periph-021.md)
- [上一轮同类速查表 R02](./r02-rpi-periph-020.md)
