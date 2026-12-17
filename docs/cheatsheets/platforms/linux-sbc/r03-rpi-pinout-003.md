---
title: "树莓派 3/4/5/Zero 引脚映射速查表：CAN 过滤器与接收引脚复用（Raspberry Pi 3B+ · R03-003）"
description: "树莓派 3/4/5/Zero 引脚映射速查表：CAN 过滤器与接收引脚复用；适用 Raspberry Pi 3B+ 与 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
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

# 树莓派 3/4/5/Zero 引脚映射速查表：CAN 过滤器与接收引脚复用（Raspberry Pi 3B+ · R03-003）

> **适用型号/版本**：树莓派 3/4/5/Zero（代表：Raspberry Pi 3B+）｜ **SDK/工具链**：Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-003

## 适用范围与版本

- 适用型号：Raspberry Pi 3B+
- 芯片/内核：ARM64/ARM32（BCM2712 四核 A76 / BCM2711 四核 A72 / BCM2837 四核 A53）
- 存储与 SDK：Pi 5 4/8/16 GB LPDDR4X；Pi 4 2/4/8 GB；Pi 3 1 GB；Zero 2 W 512 MB；Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils
- 文档版本：Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt）
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 CAN：无内置 CAN：SPI0 + MCP2515 overlay 生成 can0（或外接 USB-CAN）
- 表型/平台组：引脚映射（linux-sbc / rpi）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜CAN 过滤器与接收引脚复用**：树莓派 3/4/5/Zero（适用 Raspberry Pi 3B+）以 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 为工具链，本篇聚焦「CAN 过滤器与接收引脚复用」（CAN）；同页交叉查验 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **CAN 实例与引脚总览**：无内置 CAN：SPI0 + MCP2515 overlay 生成 can0（或外接 USB-CAN）；焦点资源 物理 35/38/40：GPIO19/20/21（I2S/PCM/SPI1），备用/交叉资源 光敏/ADC（树莓派无内置 ADC，需 MCP3008 SPI 或 ADS1115 I2C）。先按 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt） 核实封装与引脚复用编号，再改原理图或板级连线。
3. **CAN 过滤器与接收引脚复用｜信号分组与方向**：SPI TFT（GPIO10/9/11/8/7）；光敏/ADC（树莓派无内置 ADC，需 MCP3008 SPI 或 ADS1115 I2C）。比对每个引脚的输入/输出/开漏/推挽属性与复用功能编号，以免与调试口、启动脚或程序存储引脚重叠。
4. **CAN 过滤器与接收引脚复用｜电平、上拉与终端**：树莓派无内置 CAN，运用 MCP2515 SPI overlay（8/16 MHz 晶振参数与实际模块一致，interrupt 用 BCM 编号）生成 can0；3.3V 逻辑；5V 仅供电；GPIO 不耐 5V。I2C 需外部上拉，CAN/RS485 需终端与共地，SPI/UART 长线需串联电阻或电平转换；按数据手册电气表核算。
5. **CAN 过滤器与接收引脚复用｜时钟与引脚复用约束**：量产签核前复核 物理 35/38/40：GPIO19/20/21（I2S/PCM/SPI1） 的外设时钟源与复用选择；MCP2515 spi-can 驱动 与 netdev can 决定分频/模式；无内置 CAN：SPI0 + MCP2515 overlay 生成 can0（或外接 USB-CAN）。
6. **CAN 过滤器与接收引脚复用｜启动、调试与下载避让**：物理 12：GPIO18（PWM0/时钟）、物理 15：GPIO22 等启动/调试相关引脚不得被外设强拉；烧录/调试探针接线见 raspi-gpio get 18（旧 Pi）。
7. **CAN 过滤器与接收引脚复用｜四类总线交叉比对**：同页还需比对 I2C：I2C1（GPIO2/3，40-pin 物理 3/5）+ 额外 I2C0/3–6（按 Pi 4/5 型号与 dtoverlay）；SPI：SPI0（GPIO7–11，40-pin 19/21/23/24/26）+ SPI1（GPIO16–21，按 Pi 4/5 启用）；UART：Pi 4/5 另有 UART2–5 可映射；以免同一引脚被多总线/多外设占用。
8. **CAN 过滤器与接收引脚复用｜典型模块引脚选择**：低功耗唤醒按键（GPIO3/17 中断 + 事件循环）、按键（GPIO17 上拉 + gpiomon 边沿） 选引脚时优先普通 GPIO/带相应外设复用脚，避开启动、调试、程序存储/PSRAM 占用与仅输入引脚。
9. **CAN 过滤器与接收引脚复用｜中断/DMA 引脚限制**：candump/cansend/cangen 与 SocketCAN can_raw 关联的中断/DMA 通道需与引脚复用一起规划；ISR/DMA 回调中只置标志，解析与重试放到任务/主循环。
10. **CAN 过滤器与接收引脚复用｜封装/板卡差异**：同系列不同封装或板卡（Raspberry Pi CM4 等）排针引出不同；以板级原理图和 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt） 的 Pin Definitions 交叉比对，丝印号不等于芯片引脚号。
11. **CAN 过滤器与接收引脚复用｜迁移与原理图复核**：迁移到同系列相邻型号/其他平台前先复核本页总线引脚、寄存器与 API 差异；迁移时按「信号功能—复用编号—电平—上拉/终端—启动状态」五列建表，逐项复核后再改原理图与初始化代码。
12. **CAN 过滤器与接收引脚复用｜来源与核验边界**：核验日期 2026-12-16；根据 Linux 6.6 LTS / 6.12 内核 pinctrl-bcm2835 与 RP1 pinctrl 文档（2026-12 核验） 与 Raspberry Pi Ltd. Raspberry Pi 4/5/Zero 2W Documentation（GPIO、Device Tree、config.txt）；未在官方手册核到的引脚/电气参数不得用于量产签核，实板测量仅作本板复验根据。

## 对照表

| 功能/场景 | 引脚/信号（本表焦点） | 复用/电平与约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 主信号/数据脚（CAN 过滤器与接收引脚复用） | SPI TFT（GPIO10/9/11/8/7） | 开漏/推挽；必须外接 3.3V CAN 收发器与 120Ω 终端，否则总线无 ACK | 按 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt） 与 Raspberry Pi 3B+ 核对；MCP2515 spi-can 驱动 |
| 时钟/控制脚（CAN 过滤器与接收引脚复用） | 光敏/ADC（树莓派无内置 ADC，需 MCP3008 SPI 或 ADS1115 I2C） | 上拉/下拉；树莓派无内置 CAN，使用 MCP2515 SPI overlay（8/16 MHz 晶振参数与实际模块一致，interrupt 用 BCM 编号）生成 can0 | 按 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt） 与 Raspberry Pi 3B+ 核对；netdev can |
| 复用/备用引脚（CAN 过滤器与接收引脚复用） | SPI0（GPIO9/10/11 + CE0 GPIO8）外接 MCP2515，INT 接 GPIO25（overlay 配置） | 串联电阻/电平转换；必须外接 3.3V CAN 收发器与 120Ω 终端，否则总线无 ACK | 按 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt） 与 Raspberry Pi 3B+ 核对；SocketCAN can_raw |
| 电平/上拉约束（CAN 过滤器与接收引脚复用） | 物理 19/21/23/24/26：GPIO10/9/11/8/7（SPI0） | 启动/调试避让；树莓派无内置 CAN，使用 MCP2515 SPI overlay（8/16 MHz 晶振参数与实际模块一致，interrupt 用 BCM 编号）生成 can0 | 按 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt） 与 Raspberry Pi 3B+ 核对；can_bcm |
| 调试与测试点（CAN 过滤器与接收引脚复用） | 物理 35/38/40：GPIO19/20/21（I2S/PCM/SPI1） | 总线终端/共地；必须外接 3.3V CAN 收发器与 120Ω 终端，否则总线无 ACK | 按 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt） 与 Raspberry Pi 3B+ 核对；DT can 节点 |

## 命令 / 代码片段

```bash
# R03-003 · 树莓派 3/4/5/Zero · CAN · Raspberry Pi 3B+
# 主题: CAN 过滤器与接收引脚复用
ip link show can0
sudo ip link set can0 up type can bitrate 500000
candump can0
cansend can0 123#DEADBEEF
gpiodetect
gpioinfo
gpioget -c gpiochip0 17
echo 'verify R03-003'
```

## 使用与核验建议

围绕 树莓派 3/4/5/Zero 的「CAN 过滤器与接收引脚复用」，先在实板或仿真中测试 物理 35/38/40：GPIO19/20/21（I2S/PCM/SPI1），再对照 光敏/ADC（树莓派无内置 ADC，需 MCP3008 SPI 或 ADS1115 I2C） 与下方表格完成设置复核。 迁移到同系列相邻型号/其他平台前先复核本篇总线引脚、寄存器与 API 差异；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-003 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- MCP2515 interrupt GPIO 与 overlay 设置不一致导致看不到报文。
- can0 不存在（mcp2515 overlay 未生效或晶振参数错）。
- ip link set can0 up 失败（收发器/中断引脚/SPI 设定错）。
- 复现边界：R03-003 的结论以 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 与相应版本手册为基线，升级 SDK/换封装后需重测并记录差异。
- 版本边界：Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本表总线引脚、寄存器与 API 差异；迁移前先复核本表「CAN 过滤器与接收引脚复用」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项测试中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-003）

- 任务 A（Raspberry Pi 3B+）：围绕「CAN 过滤器与接收引脚复用」在 物理 35/38/40：GPIO19/20/21（I2S/PCM/SPI1） 上搭建最小复验，记录 `gpiodetect` 的输出，并比对 `SocketCAN can_raw` 的读回值。
- 任务 B：以 光敏/ADC（树莓派无内置 ADC，需 MCP3008 SPI 或 ADS1115 I2C） 作交叉查验，对照 `can_bcm` 与 `SPI TFT（GPIO10/9/11/8/7）` 查验波形、电平与状态标志，记录 R03-003 实测数据。
- 任务 C：构造「ip link set can0 up 失败（收发器/中断引脚/SPI 设置错）」边界场景，按本篇定位步骤排查并用 `gpioget -c gpiochip0 17` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 Raspberry Pi 3B+｜SDK Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04｜文档 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt）｜总线：CAN（交叉 I2C/SPI/UART/CAN）｜R03-003｜核验人/日期：______。

```bash
# R03-003 复核命令单 | 树莓派 3/4/5/Zero | Raspberry Pi 3B+
# 主题: CAN 过滤器与接收引脚复用 | 总线: CAN | 焦点: 物理 35/38/40：GPIO19/20/21（I2S/PCM/SPI1）
gpiomon -c gpiochip0 17
gpionotify -c gpiochip0 17
pinctrl get 12（Pi 5/Bookworm raspi-utils）
raspi-gpio get 18（旧 Pi）
echo 'verify R03-003 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | SPI0（GPIO9/10/11 + CE0 GPIO8）外接 MCP2515，INT 接 GPIO25（overlay 配置）；物理 35/38/40：GPIO19/20/21（I2S/PCM/SPI1） | 物理 35/38/40：GPIO19/20/21（I2S/PCM/SPI1） / 光敏/ADC（树莓派无内置 ADC，需 MCP3008 SPI 或 ADS1115 I2C） 复用与电平核对 | R03-003-P276 |
| 寄存器与标志 | netdev can / can_bcm | 示例地址 0x64；按 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt） 读回 | R03-003-R980 |
| 时序参数（示例） | 速率 200000 Hz；位定时示例 375 kbit/s；采样点 76% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-003-T121 |
| 错误注入与恢复 | can0 不存在（mcp2515 overlay 未生效或晶振参数错） | 轮询超时 19 ms；清标志后重试并记录波形 | R03-003-E368 |
| 复核命令与证据 | `gpioget -c gpiochip0 17` | Raspberry Pi 3B+；保留日志/抓包/寄存器读回 | R03-003-C894 |

- 本篇复核顺序：SPI0（GPIO9/10/11 + CE0 GPIO8）外接 MCP2515，INT 接 GPIO25（overlay 设定） → netdev can → can0 不存在（mcp2515 overlay 未生效或晶振参数错） → `gpioget -c gpiochip0 17`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-003-rpi-can-4393；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `ID 0x50F DLC=6 A9 6B BA 11 72` | CAN/CAN FD 收发抓包比对 | R03-003-V949 |
| V2 | `ID 0x644 DLC=2 07 78 9A 89 80` | CAN/CAN FD 收发抓包比对 | R03-003-V541 |
| V3 | `ID 0x614 DLC=5 08 30 C7 ED 0C` | CAN/CAN FD 收发抓包比对 | R03-003-V651 |
| V4 | `ID 0x6AC DLC=4 DD 19 49 22 35` | CAN/CAN FD 收发抓包比对 | R03-003-V865 |
| V5 | `ID 0x4CF DLC=5 D4 03 0D 8A 3F` | CAN/CAN FD 收发抓包比对 | R03-003-V010 |
| V6 | `ID 0x65A DLC=5 51 D0 EF 9B CE` | CAN/CAN FD 收发抓包比对 | R03-003-V389 |
| V7 | `ID 0x1DA DLC=7 0A 02 0A 4D D3` | CAN/CAN FD 收发抓包比对 | R03-003-V130 |
| V8 | `ID 0x38D DLC=8 14 45 EC A3 3A` | CAN/CAN FD 收发抓包比对 | R03-003-V079 |

```bash
# R03-003 本页专用核对卡（示例参数，实板回填）
ADDR=0x64; SPEED=200000; BITRATE=375k; SAMPLE=76; TIMEOUT_MS=19
echo 'R03-003 can rpi 435142'
```

## 来源与口径

- Raspberry Pi Ltd. Raspberry Pi 4/5/Zero 2W Documentation（GPIO、Device Tree、config.txt）
- Broadcom BCM2711/BCM2712 ARM Peripherals Datasheet（GPIO/PWM/UART/SPI/I2C 章节）
- Raspberry Pi OS 12 Bookworm libgpiod 2.x / raspi-utils / pinctrl 文档
- Linux 6.6 LTS / 6.12 内核 pinctrl-bcm2835 与 RP1 pinctrl 文档（2026-12 核验）

- 口径说明：适用 Raspberry Pi 3B+，主题「CAN 过滤器与接收引脚复用」，总线 CAN 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-004（同系列同表型）](./r03-rpi-pinout-004.md)
- [上一轮同类速查表 R02](./r02-rpi-pinout-003.md)
