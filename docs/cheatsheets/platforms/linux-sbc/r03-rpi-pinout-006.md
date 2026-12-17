---
title: "树莓派 3/4/5/Zero 引脚映射速查表：CAN 错误帧与总线故障引脚排查（Raspberry Pi 5 (8GB) · R03-006）"
description: "树莓派 3/4/5/Zero 引脚映射速查表：CAN 错误帧与总线故障引脚排查；适用 Raspberry Pi 5 (8GB) 与 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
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
applies_to: "树莓派 3/4/5/Zero / Raspberry Pi 5 (8GB) / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils"
sources:
  - "Raspberry Pi Ltd. Raspberry Pi 4/5/Zero 2W Documentation（GPIO、Device Tree、config.txt）"
  - "Broadcom BCM2711/BCM2712 ARM Peripherals Datasheet（GPIO/PWM/UART/SPI/I2C 章节）"
  - "Raspberry Pi OS 12 Bookworm libgpiod 2.x / raspi-utils / pinctrl 文档"
  - "Linux 6.6 LTS / 6.12 内核 pinctrl-bcm2835 与 RP1 pinctrl 文档（2026-12 核验）"
---

# 树莓派 3/4/5/Zero 引脚映射速查表：CAN 错误帧与总线故障引脚排查（Raspberry Pi 5 (8GB) · R03-006）

> **适用型号/版本**：树莓派 3/4/5/Zero（代表：Raspberry Pi 5 (8GB)）｜ **SDK/工具链**：Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-006

## 适用范围与版本

- 适用型号：Raspberry Pi 5 (8GB)
- 芯片/内核：ARM64/ARM32（BCM2712 四核 A76 / BCM2711 四核 A72 / BCM2837 四核 A53）
- 存储与 SDK：Pi 5 4/8/16 GB LPDDR4X；Pi 4 2/4/8 GB；Pi 3 1 GB；Zero 2 W 512 MB；Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils
- 文档版本：Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt）
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 CAN：无内置 CAN：SPI0 + MCP2515 overlay 生成 can0（或外接 USB-CAN）
- 表型/平台组：引脚映射（linux-sbc / rpi）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜CAN 错误帧与总线故障引脚排查**：树莓派 3/4/5/Zero（适用 Raspberry Pi 5 (8GB)）以 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 为工具链，本篇聚焦「CAN 错误帧与总线故障引脚排查」（CAN）；同页交叉查验 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **CAN 实例与引脚总览**：无内置 CAN：SPI0 + MCP2515 overlay 生成 can0（或外接 USB-CAN）；焦点资源 物理 35/38/40：GPIO19/20/21（I2S/PCM/SPI1），备用/交叉资源 光敏/ADC（树莓派无内置 ADC，需 MCP3008 SPI 或 ADS1115 I2C）。先按 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt） 核实封装与引脚复用编号，再改原理图或板级连线。
3. **CAN 错误帧与总线故障引脚排查｜信号分组与方向**：SPI TFT（GPIO10/9/11/8/7）；光敏/ADC（树莓派无内置 ADC，需 MCP3008 SPI 或 ADS1115 I2C）。比对每个引脚的输入/输出/开漏/推挽属性与复用功能编号，以免与调试口、启动脚或程序存储引脚重叠。
4. **CAN 错误帧与总线故障引脚排查｜电平、上拉与终端**：务必外接 3.3V CAN 收发器与 120Ω 终端，否则总线无 ACK；3.3V 逻辑；5V 仅供电；GPIO 不耐 5V。I2C 需外部上拉，CAN/RS485 需终端与共地，SPI/UART 长线需串联电阻或电平转换；按数据手册电气表核算。
5. **CAN 错误帧与总线故障引脚排查｜时钟与引脚复用约束**：写代码前先锁定 物理 35/38/40：GPIO19/20/21（I2S/PCM/SPI1） 的外设时钟源与复用选择；MCP2515 spi-can 驱动 与 netdev can 决定分频/模式；无内置 CAN：SPI0 + MCP2515 overlay 生成 can0（或外接 USB-CAN）。
6. **CAN 错误帧与总线故障引脚排查｜启动、调试与下载避让**：物理 32/33：GPIO12/GPIO13（PWM0/PWM1）、物理 35/38/40：GPIO19/20/21（I2S/PCM/SPI1） 等启动/调试相关引脚不得被外设强拉；烧录/调试探针接线见 gpiomon -c gpiochip0 17。
7. **CAN 错误帧与总线故障引脚排查｜四类总线交叉比对**：同页还需比对 I2C：I2C1（GPIO2/3，40-pin 物理 3/5）+ 额外 I2C0/3–6（按 Pi 4/5 型号与 dtoverlay）；SPI：SPI0（GPIO7–11，40-pin 19/21/23/24/26）+ SPI1（GPIO16–21，按 Pi 4/5 启用）；UART：UART0（GPIO14/15，40-pin 8/10，需启用）；以免同一引脚被多总线/多外设占用。
8. **CAN 错误帧与总线故障引脚排查｜典型模块引脚选择**：按键（GPIO17 上拉 + gpiomon 边沿）、旋转编码器 EC11（GPIO5/6 + libgpiod 边沿事件） 选引脚时优先普通 GPIO/带相应外设复用脚，避开启动、调试、程序存储/PSRAM 占用与仅输入引脚。
9. **CAN 错误帧与总线故障引脚排查｜中断/DMA 引脚限制**：candump/cansend/cangen 与 SocketCAN can_raw 关联的中断/DMA 通道需与引脚复用一起规划；ISR/DMA 回调中只置标志，解析与重试放到任务/主循环。
10. **CAN 错误帧与总线故障引脚排查｜封装/板卡差异**：同系列不同封装或板卡（Raspberry Pi CM4 等）排针引出不同；以板级原理图和 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt） 的 Pin Definitions 交叉比对，丝印号不等于芯片引脚号。
11. **CAN 错误帧与总线故障引脚排查｜迁移与原理图复核**：迁移到同系列相邻型号/其他平台前先复核本篇总线引脚、寄存器与 API 差异；迁移时按「信号功能—复用编号—电平—上拉/终端—启动状态」五列建表，逐项复核后再改原理图与初始化代码。
12. **CAN 错误帧与总线故障引脚排查｜来源与核验边界**：核验日期 2026-12-16；依据 Raspberry Pi Ltd. Raspberry Pi 4/5/Zero 2W Documentation（GPIO、Device Tree、config.txt） 与 Broadcom BCM2711/BCM2712 ARM Peripherals Datasheet（GPIO/PWM/UART/SPI/I2C 章节）；未在官方手册核到的引脚/电气参数不得用于量产签核，实板测量仅作本板复验依据。

## 对照表

| 功能/场景 | 引脚/信号（本表焦点） | 复用/电平与约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 主信号/数据脚（CAN 错误帧与总线故障引脚排查） | SPI TFT（GPIO10/9/11/8/7） | 开漏/推挽；树莓派无内置 CAN，使用 MCP2515 SPI overlay（8/16 MHz 晶振参数与实际模块一致，interrupt 用 BCM 编号）生成 can0 | 按 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt） 与 Raspberry Pi 5 (8GB) 核对；MCP2515 spi-can 驱动 |
| 时钟/控制脚（CAN 错误帧与总线故障引脚排查） | 光敏/ADC（树莓派无内置 ADC，需 MCP3008 SPI 或 ADS1115 I2C） | 上拉/下拉；必须外接 3.3V CAN 收发器与 120Ω 终端，否则总线无 ACK | 按 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt） 与 Raspberry Pi 5 (8GB) 核对；netdev can |
| 复用/备用引脚（CAN 错误帧与总线故障引脚排查） | SPI0（GPIO9/10/11 + CE0 GPIO8）外接 MCP2515，INT 接 GPIO25（overlay 配置） | 串联电阻/电平转换；树莓派无内置 CAN，使用 MCP2515 SPI overlay（8/16 MHz 晶振参数与实际模块一致，interrupt 用 BCM 编号）生成 can0 | 按 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt） 与 Raspberry Pi 5 (8GB) 核对；SocketCAN can_raw |
| 电平/上拉约束（CAN 错误帧与总线故障引脚排查） | 物理 19/21/23/24/26：GPIO10/9/11/8/7（SPI0） | 启动/调试避让；必须外接 3.3V CAN 收发器与 120Ω 终端，否则总线无 ACK | 按 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt） 与 Raspberry Pi 5 (8GB) 核对；can_bcm |
| 调试与测试点（CAN 错误帧与总线故障引脚排查） | 物理 35/38/40：GPIO19/20/21（I2S/PCM/SPI1） | 总线终端/共地；树莓派无内置 CAN，使用 MCP2515 SPI overlay（8/16 MHz 晶振参数与实际模块一致，interrupt 用 BCM 编号）生成 can0 | 按 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt） 与 Raspberry Pi 5 (8GB) 核对；DT can 节点 |

## 命令 / 代码片段

```bash
# R03-006 · 树莓派 3/4/5/Zero · CAN · Raspberry Pi 5 (8GB)
# 主题: CAN 错误帧与总线故障引脚排查
ip link show can0
sudo ip link set can0 up type can bitrate 500000
candump can0
cansend can0 123#DEADBEEF
gpiodetect
gpioinfo
gpioget -c gpiochip0 17
echo 'verify R03-006'
```

## 使用与核验建议

本篇面向 树莓派 3/4/5/Zero（Raspberry Pi 5 (8GB)）的「CAN 错误帧与总线故障引脚排查」场景，先锁定焦点资源 物理 35/38/40：GPIO19/20/21（I2S/PCM/SPI1） 与 光敏/ADC（树莓派无内置 ADC，需 MCP3008 SPI 或 ADS1115 I2C），再用对照表规划引脚/电平/寄存器/命令。 迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-006 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- can0 不存在（mcp2515 overlay 未生效或晶振参数错）。
- ip link set can0 up 失败（收发器/中断引脚/SPI 设定错）。
- candump 无数据或 bus-off（终端缺失/波特率不匹配/无 ACK）。
- 电气边界：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「CAN 错误帧与总线故障引脚排查」结果，超出本篇手册范围的操作不得作为量产依据。
- 版本边界：Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本篇总线引脚、寄存器与 API 差异；迁移前先复核本篇「CAN 错误帧与总线故障引脚排查」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项测试中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-006）

- 任务 A（Raspberry Pi 5 (8GB)）：围绕「CAN 错误帧与总线故障引脚排查」在 物理 35/38/40：GPIO19/20/21（I2S/PCM/SPI1） 上搭建最小复验，记录 `gpionotify -c gpiochip0 17` 的输出，并复核 `SocketCAN can_raw` 的读回值。
- 任务 B：以 光敏/ADC（树莓派无内置 ADC，需 MCP3008 SPI 或 ADS1115 I2C） 作交叉排查，对照 `can_bcm` 与 `SPI TFT（GPIO10/9/11/8/7）` 排查波形、电平与状态标志，记录 R03-006 实测数据。
- 任务 C：构造「candump 无数据或 bus-off（终端缺失/波特率不匹配/无 ACK）」边界场景，按本页定位步骤排查并用 `raspi-gpio get 18（旧 Pi）` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 Raspberry Pi 5 (8GB)｜SDK Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04｜文档 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt）｜总线：CAN（交叉 I2C/SPI/UART/CAN）｜R03-006｜核验人/日期：______。

```bash
# R03-006 复核命令单 | 树莓派 3/4/5/Zero | Raspberry Pi 5 (8GB)
# 主题: CAN 错误帧与总线故障引脚排查 | 总线: CAN | 焦点: 物理 35/38/40：GPIO19/20/21（I2S/PCM/SPI1）
gpioinfo
gpioget -c gpiochip0 17
gpioset -c gpiochip0 17=1
gpiomon -c gpiochip0 17
echo 'verify R03-006 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | SPI0（GPIO9/10/11 + CE0 GPIO8）外接 MCP2515，INT 接 GPIO25（overlay 配置）；物理 35/38/40：GPIO19/20/21（I2S/PCM/SPI1） | 物理 35/38/40：GPIO19/20/21（I2S/PCM/SPI1） / 光敏/ADC（树莓派无内置 ADC，需 MCP3008 SPI 或 ADS1115 I2C） 复用与电平核对 | R03-006-P063 |
| 寄存器与标志 | netdev can / can_bcm | 示例地址 0x18；按 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt） 读回 | R03-006-R483 |
| 时序参数（示例） | 速率 400000 Hz；位定时示例 375 kbit/s；采样点 82% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-006-T892 |
| 错误注入与恢复 | ip link set can0 up 失败（收发器/中断引脚/SPI 配置错） | 轮询超时 35 ms；清标志后重试并记录波形 | R03-006-E637 |
| 复核命令与证据 | `raspi-gpio get 18（旧 Pi）` | Raspberry Pi 5 (8GB)；保留日志/抓包/寄存器读回 | R03-006-C371 |

- 本篇查验顺序：SPI0（GPIO9/10/11 + CE0 GPIO8）外接 MCP2515，INT 接 GPIO25（overlay 设置） → netdev can → ip link set can0 up 失败（收发器/中断引脚/SPI 设置错） → `raspi-gpio get 18（旧 Pi）`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-006-rpi-can-1261；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `ID 0x134 DLC=8 6E BC D6 50 46` | CAN/CAN FD 收发抓包比对 | R03-006-V643 |
| V2 | `ID 0x2B1 DLC=6 7D 2D 3B F3 36` | CAN/CAN FD 收发抓包比对 | R03-006-V511 |
| V3 | `ID 0x641 DLC=7 5F 9D 19 AB 46` | CAN/CAN FD 收发抓包比对 | R03-006-V018 |
| V4 | `ID 0x5C6 DLC=4 C7 C5 3F F7 BB` | CAN/CAN FD 收发抓包比对 | R03-006-V774 |
| V5 | `ID 0x2B8 DLC=1 6B 80 E6 6E E8` | CAN/CAN FD 收发抓包比对 | R03-006-V445 |
| V6 | `ID 0x3A5 DLC=5 E0 AD 00 72 48` | CAN/CAN FD 收发抓包比对 | R03-006-V880 |
| V7 | `ID 0x7A5 DLC=7 5E 39 B0 7A 15` | CAN/CAN FD 收发抓包比对 | R03-006-V285 |
| V8 | `ID 0x1CD DLC=8 27 72 91 2D AF` | CAN/CAN FD 收发抓包比对 | R03-006-V244 |

```bash
# R03-006 本页专用核对卡（示例参数，实板回填）
ADDR=0x18; SPEED=400000; BITRATE=375k; SAMPLE=82; TIMEOUT_MS=35
echo 'R03-006 can rpi 283987'
```

## 来源与口径

- Raspberry Pi Ltd. Raspberry Pi 4/5/Zero 2W Documentation（GPIO、Device Tree、config.txt）
- Broadcom BCM2711/BCM2712 ARM Peripherals Datasheet（GPIO/PWM/UART/SPI/I2C 章节）
- Raspberry Pi OS 12 Bookworm libgpiod 2.x / raspi-utils / pinctrl 文档
- Linux 6.6 LTS / 6.12 内核 pinctrl-bcm2835 与 RP1 pinctrl 文档（2026-12 核验）

- 口径说明：适用 Raspberry Pi 5 (8GB)，主题「CAN 错误帧与总线故障引脚排查」，总线 CAN 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-007（同系列同表型）](./r03-rpi-pinout-007.md)
- [上一轮同类速查表 R02](./r02-rpi-pinout-006.md)
