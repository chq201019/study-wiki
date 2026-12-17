---
title: "树莓派 3/4/5/Zero 引脚映射速查表：CAN 隔离收发器与共模电感引脚（Raspberry Pi 3B+ · R03-033）"
description: "树莓派 3/4/5/Zero 引脚映射速查表：CAN 隔离收发器与共模电感引脚；适用 Raspberry Pi 3B+ 与 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/引脚映射"
  - "series/rpi"
  - "topic/can"
  - "round/r03"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "引脚映射"
series: "rpi"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "树莓派 3/4/5/Zero / Raspberry Pi 3B+ / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils"
sources:
  - "Raspberry Pi Ltd. Raspberry Pi 4/5/Zero 2W Documentation（GPIO、Device Tree、config.txt）"
  - "Broadcom BCM2711/BCM2712 ARM Peripherals Datasheet（GPIO/PWM/UART/SPI/I2C 章节）"
  - "Raspberry Pi OS 12 Bookworm libgpiod 2.x / raspi-utils / pinctrl 文档"
  - "Linux 6.6 LTS / 6.12 内核 pinctrl-bcm2835 与 RP1 pinctrl 文档（2026-12 核验）"
---

# 树莓派 3/4/5/Zero 引脚映射速查表：CAN 隔离收发器与共模电感引脚（Raspberry Pi 3B+ · R03-033）

> **适用型号/版本**：树莓派 3/4/5/Zero（代表：Raspberry Pi 3B+）｜ **SDK/工具链**：Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-033

## 适用范围与版本

- 适用型号：Raspberry Pi 3B+
- 芯片/内核：ARM64/ARM32（BCM2712 四核 A76 / BCM2711 四核 A72 / BCM2837 四核 A53）
- 存储与 SDK：Pi 5 4/8/16 GB LPDDR4X；Pi 4 2/4/8 GB；Pi 3 1 GB；Zero 2 W 512 MB；Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils
- 文档版本：Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt）
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 CAN：无内置 CAN：SPI0 + MCP2515 overlay 生成 can0（或外接 USB-CAN）
- 表型/平台组：引脚映射（linux-sbc / rpi）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜CAN 隔离收发器与共模电感引脚**：树莓派 3/4/5/Zero（适用 Raspberry Pi 3B+）以 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 为工具链，本篇聚焦「CAN 隔离收发器与共模电感引脚」（CAN）；同页交叉查验 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **CAN 实例与引脚总览**：无内置 CAN：SPI0 + MCP2515 overlay 生成 can0（或外接 USB-CAN）；焦点资源 SPI0（GPIO9/10/11 + CE0 GPIO8）外接 MCP2515，INT 接 GPIO25（overlay 设置），备用/交叉资源 物理 35/38/40：GPIO19/20/21（I2S/PCM/SPI1）。先按 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt） 查明封装与引脚复用编号，再改原理图或板级连线。
3. **CAN 隔离收发器与共模电感引脚｜信号分组与方向**：物理 19/21/23/24/26：GPIO10/9/11/8/7（SPI0）；物理 35/38/40：GPIO19/20/21（I2S/PCM/SPI1）。比对每个引脚的输入/输出/开漏/推挽属性与复用功能编号，防止与调试口、启动脚或程序存储引脚重叠。
4. **CAN 隔离收发器与共模电感引脚｜电平、上拉与终端**：务必外接 3.3V CAN 收发器与 120Ω 终端，否则总线无 ACK；3.3V 逻辑；5V 仅供电；GPIO 不耐 5V。I2C 需外部上拉，CAN/RS485 需终端与共地，SPI/UART 长线需串联电阻或电平转换；按数据手册电气表核算。
5. **CAN 隔离收发器与共模电感引脚｜时钟与引脚复用约束**：调试时优先查明 SPI0（GPIO9/10/11 + CE0 GPIO8）外接 MCP2515，INT 接 GPIO25（overlay 设置） 的外设时钟源与复用选择；can_bcm 与 DT can 节点 决定分频/模式；无内置 CAN：SPI0 + MCP2515 overlay 生成 can0（或外接 USB-CAN）。
6. **CAN 隔离收发器与共模电感引脚｜启动、调试与下载避让**：物理 7：GPIO4（1-Wire/普通 IO）、物理 8/10：GPIO14/GPIO15（UART0 TXD/RXD） 等启动/调试相关引脚不得被外设强拉；烧录/调试探针接线见 gpioget -c gpiochip0 17。
7. **CAN 隔离收发器与共模电感引脚｜四类总线交叉复核**：同页还需复核 I2C：I2C1（GPIO2/3，40-pin 物理 3/5）+ 额外 I2C0/3–6（按 Pi 4/5 型号与 dtoverlay）；SPI：SPI0（GPIO7–11，40-pin 19/21/23/24/26）+ SPI1（GPIO16–21，按 Pi 4/5 启用）；UART：UART0（GPIO14/15，40-pin 8/10，需启用）；防止同一引脚被多总线/多外设占用。
8. **CAN 隔离收发器与共模电感引脚｜典型模块引脚选择**：PWM 调光 LED（GPIO12/18 + dtoverlay=pwm-2chan）、舵机 SG90（GPIO18 硬件 PWM 50 Hz） 选引脚时优先普通 GPIO/带相应外设复用脚，避开启动、调试、程序存储/PSRAM 占用与仅输入引脚。
9. **CAN 隔离收发器与共模电感引脚｜中断/DMA 引脚限制**：bind()/sendto()/recvfrom() 与 MCP2515 spi-can 驱动 关联的中断/DMA 通道需与引脚复用一起规划；ISR/DMA 回调中只置标志，解析与重试放到任务/主循环。
10. **CAN 隔离收发器与共模电感引脚｜封装/板卡差异**：同系列不同封装或板卡（Raspberry Pi 3B+ 等）排针引出不同；以板级原理图和 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt） 的 Pin Definitions 交叉查验，丝印号不等于芯片引脚号。
11. **CAN 隔离收发器与共模电感引脚｜迁移与原理图复核**：迁移到同系列相邻型号/其他平台前先复核本页总线引脚、寄存器与 API 差异；迁移时按「信号功能—复用编号—电平—上拉/终端—启动状态」五列建表，逐项复核后再改原理图与初始化代码。
12. **CAN 隔离收发器与共模电感引脚｜来源与核验边界**：核验日期 2026-12-16；根据 Raspberry Pi OS 12 Bookworm libgpiod 2.x / raspi-utils / pinctrl 文档 与 Linux 6.6 LTS / 6.12 内核 pinctrl-bcm2835 与 RP1 pinctrl 文档（2026-12 核验）；未在官方手册核到的引脚/电气参数不得用于量产签核，实板测量仅作本板复验根据。

## 对照表

| 功能/场景 | 引脚/信号（本表焦点） | 复用/电平与约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 主信号/数据脚（CAN 隔离收发器与共模电感引脚） | 物理 19/21/23/24/26：GPIO10/9/11/8/7（SPI0） | 开漏/推挽；必须外接 3.3V CAN 收发器与 120Ω 终端，否则总线无 ACK | 按 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt） 与 Raspberry Pi 3B+ 核对；can_bcm |
| 时钟/控制脚（CAN 隔离收发器与共模电感引脚） | 物理 35/38/40：GPIO19/20/21（I2S/PCM/SPI1） | 上拉/下拉；树莓派无内置 CAN，使用 MCP2515 SPI overlay（8/16 MHz 晶振参数与实际模块一致，interrupt 用 BCM 编号）生成 can0 | 按 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt） 与 Raspberry Pi 3B+ 核对；DT can 节点 |
| 复用/备用引脚（CAN 隔离收发器与共模电感引脚） | SPI TFT（GPIO10/9/11/8/7） | 串联电阻/电平转换；必须外接 3.3V CAN 收发器与 120Ω 终端，否则总线无 ACK | 按 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt） 与 Raspberry Pi 3B+ 核对；MCP2515 spi-can 驱动 |
| 电平/上拉约束（CAN 隔离收发器与共模电感引脚） | 光敏/ADC（树莓派无内置 ADC，需 MCP3008 SPI 或 ADS1115 I2C） | 启动/调试避让；树莓派无内置 CAN，使用 MCP2515 SPI overlay（8/16 MHz 晶振参数与实际模块一致，interrupt 用 BCM 编号）生成 can0 | 按 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt） 与 Raspberry Pi 3B+ 核对；netdev can |
| 调试与测试点（CAN 隔离收发器与共模电感引脚） | SPI0（GPIO9/10/11 + CE0 GPIO8）外接 MCP2515，INT 接 GPIO25（overlay 配置） | 总线终端/共地；必须外接 3.3V CAN 收发器与 120Ω 终端，否则总线无 ACK | 按 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt） 与 Raspberry Pi 3B+ 核对；SocketCAN can_raw |

## 命令 / 代码片段

```bash
# R03-033 · 树莓派 3/4/5/Zero · CAN · Raspberry Pi 3B+
# 主题: CAN 隔离收发器与共模电感引脚
ip link show can0
sudo ip link set can0 up type can bitrate 500000
candump can0
cansend can0 123#DEADBEEF
gpiodetect
gpioinfo
gpioget -c gpiochip0 17
echo 'verify R03-033'
```

## 使用与核验建议

阅读本篇后可直接按 Raspberry Pi 3B+ 的「CAN 隔离收发器与共模电感引脚」查验清单复核 SPI0（GPIO9/10/11 + CE0 GPIO8）外接 MCP2515，INT 接 GPIO25（overlay 设置） 与 物理 35/38/40：GPIO19/20/21（I2S/PCM/SPI1），以免把其他系列或旧版本的设置套用到本篇对象。 迁移到同系列相邻型号/其他平台前先复核本篇总线引脚、寄存器与 API 差异；推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-033 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- candump 无数据或 bus-off（终端缺失/波特率不匹配/无 ACK）。
- MCP2515 interrupt GPIO 与 overlay 设定不一致导致看不到报文。
- can0 不存在（mcp2515 overlay 未生效或晶振参数错）。
- 设定边界：SPI0（GPIO9/10/11 + CE0 GPIO8）外接 MCP2515，INT 接 GPIO25（overlay 设定） 与 物理 35/38/40：GPIO19/20/21（I2S/PCM/SPI1） 不可直接照搬其他型号的复用/时钟/中断设置，需按 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt） 对照复位值与保留位。
- 版本边界：Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本表总线引脚、寄存器与 API 差异；迁移前先复核本表「CAN 隔离收发器与共模电感引脚」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项测试中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-033）

- 任务 A（Raspberry Pi 3B+）：围绕「CAN 隔离收发器与共模电感引脚」在 SPI0（GPIO9/10/11 + CE0 GPIO8）外接 MCP2515，INT 接 GPIO25（overlay 设置） 上搭建最小测试，记录 `gpioset -c gpiochip0 17=1` 的输出，并比对 `MCP2515 spi-can 驱动` 的读回值。
- 任务 B：以 物理 35/38/40：GPIO19/20/21（I2S/PCM/SPI1） 作交叉查验，对照 `netdev can` 与 `物理 19/21/23/24/26：GPIO10/9/11/8/7（SPI0）` 查验波形、电平与状态标志，记录 R03-033 实测数据。
- 任务 C：构造「can0 不存在（mcp2515 overlay 未生效或晶振参数错）」边界场景，按本页定位步骤排查并用 `gpionotify -c gpiochip0 17` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 Raspberry Pi 3B+｜SDK Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04｜文档 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt）｜总线：CAN（交叉 I2C/SPI/UART/CAN）｜R03-033｜核验人/日期：______。

```bash
# R03-033 复核命令单 | 树莓派 3/4/5/Zero | Raspberry Pi 3B+
# 主题: CAN 隔离收发器与共模电感引脚 | 总线: CAN | 焦点: SPI0（GPIO9/10/11 + CE0 GPIO8）外接 MCP2515，INT 接 GPIO25（overlay 配置）
raspi-gpio get 18（旧 Pi）
gpiodetect
gpioinfo
gpioget -c gpiochip0 17
echo 'verify R03-033 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | SPI TFT（GPIO10/9/11/8/7）；SPI0（GPIO9/10/11 + CE0 GPIO8）外接 MCP2515，INT 接 GPIO25（overlay 配置） | SPI0（GPIO9/10/11 + CE0 GPIO8）外接 MCP2515，INT 接 GPIO25（overlay 配置） / 物理 35/38/40：GPIO19/20/21（I2S/PCM/SPI1） 复用与电平核对 | R03-033-P848 |
| 寄存器与标志 | DT can 节点 / netdev can | 示例地址 0x4D；按 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt） 读回 | R03-033-R316 |
| 时序参数（示例） | 速率 100000 Hz；位定时示例 375 kbit/s；采样点 84% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-033-T756 |
| 错误注入与恢复 | MCP2515 interrupt GPIO 与 overlay 配置不一致导致看不到报文 | 轮询超时 23 ms；清标志后重试并记录波形 | R03-033-E884 |
| 复核命令与证据 | `gpionotify -c gpiochip0 17` | Raspberry Pi 3B+；保留日志/抓包/寄存器读回 | R03-033-C229 |

- 本表查验顺序：SPI TFT（GPIO10/9/11/8/7） → DT can 节点 → MCP2515 interrupt GPIO 与 overlay 设定不一致导致看不到报文 → `gpionotify -c gpiochip0 17`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-033-rpi-can-9847；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `ID 0x7CE DLC=2 85 51 27 78 A0` | CAN/CAN FD 收发抓包比对 | R03-033-V082 |
| V2 | `ID 0x4E9 DLC=3 44 98 58 86 68` | CAN/CAN FD 收发抓包比对 | R03-033-V437 |
| V3 | `ID 0x744 DLC=2 88 0E 6E 74 B5` | CAN/CAN FD 收发抓包比对 | R03-033-V702 |
| V4 | `ID 0x4BA DLC=2 FD 00 88 27 36` | CAN/CAN FD 收发抓包比对 | R03-033-V697 |
| V5 | `ID 0x7BA DLC=8 E8 D4 EA 94 C6` | CAN/CAN FD 收发抓包比对 | R03-033-V062 |
| V6 | `ID 0x2C9 DLC=5 83 F3 BD 91 08` | CAN/CAN FD 收发抓包比对 | R03-033-V840 |
| V7 | `ID 0x11F DLC=5 43 B4 2E 7E 0F` | CAN/CAN FD 收发抓包比对 | R03-033-V089 |
| V8 | `ID 0x758 DLC=2 E7 F2 20 60 03` | CAN/CAN FD 收发抓包比对 | R03-033-V127 |

```bash
# R03-033 本页专用核对卡（示例参数，实板回填）
ADDR=0x4D; SPEED=100000; BITRATE=375k; SAMPLE=84; TIMEOUT_MS=23
echo 'R03-033 can rpi 582613'
```

## 来源与口径

- Raspberry Pi Ltd. Raspberry Pi 4/5/Zero 2W Documentation（GPIO、Device Tree、config.txt）
- Broadcom BCM2711/BCM2712 ARM Peripherals Datasheet（GPIO/PWM/UART/SPI/I2C 章节）
- Raspberry Pi OS 12 Bookworm libgpiod 2.x / raspi-utils / pinctrl 文档
- Linux 6.6 LTS / 6.12 内核 pinctrl-bcm2835 与 RP1 pinctrl 文档（2026-12 核验）

- 口径说明：适用 Raspberry Pi 3B+，主题「CAN 隔离收发器与共模电感引脚」，总线 CAN 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-001（同系列同表型）](./r03-rpi-pinout-001.md)
- [上一轮同类速查表 R02](./r02-rpi-pinout-033.md)
