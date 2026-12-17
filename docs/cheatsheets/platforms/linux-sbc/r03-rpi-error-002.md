---
title: "树莓派 3/4/5/Zero 错误码速查表：CAN 波特率不匹配与错误被动（Raspberry Pi 4B · R03-002）"
description: "树莓派 3/4/5/Zero 错误码速查表：CAN 波特率不匹配与错误被动；适用 Raspberry Pi 4B 与 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/错误码"
  - "series/rpi"
  - "topic/can"
  - "round/r03"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "错误码"
series: "rpi"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "树莓派 3/4/5/Zero / Raspberry Pi 4B / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils"
sources:
  - "Raspberry Pi Ltd. Raspberry Pi 4/5/Zero 2W Documentation（GPIO、Device Tree、config.txt）"
  - "Broadcom BCM2711/BCM2712 ARM Peripherals Datasheet（GPIO/PWM/UART/SPI/I2C 章节）"
  - "Raspberry Pi OS 12 Bookworm libgpiod 2.x / raspi-utils / pinctrl 文档"
  - "Linux 6.6 LTS / 6.12 内核 pinctrl-bcm2835 与 RP1 pinctrl 文档（2026-12 核验）"
---

# 树莓派 3/4/5/Zero 错误码速查表：CAN 波特率不匹配与错误被动（Raspberry Pi 4B · R03-002）

> **适用型号/版本**：树莓派 3/4/5/Zero（代表：Raspberry Pi 4B）｜ **SDK/工具链**：Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-002

## 适用范围与版本

- 适用型号：Raspberry Pi 4B
- 芯片/内核：ARM64/ARM32（BCM2712 四核 A76 / BCM2711 四核 A72 / BCM2837 四核 A53）
- 存储与 SDK：Pi 5 4/8/16 GB LPDDR4X；Pi 4 2/4/8 GB；Pi 3 1 GB；Zero 2 W 512 MB；Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils
- 文档版本：Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt）
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 CAN：无内置 CAN：SPI0 + MCP2515 overlay 生成 can0（或外接 USB-CAN）
- 表型/平台组：错误码（linux-sbc / rpi）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜CAN 波特率不匹配与错误被动**：树莓派 3/4/5/Zero（适用 Raspberry Pi 4B）以 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 为工具链，本篇聚焦「CAN 波特率不匹配与错误被动」（CAN）；同页交叉查验 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **CAN 波特率不匹配与错误被动｜错误域与排查总览**：树莓派 3/4/5/Zero（Raspberry Pi 4B）在 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 下排查「CAN 波特率不匹配与错误被动」时，先区分硬件接线/电平、设定寄存器、时钟/位定时、中断/DMA 与软件协议五类；无内置 CAN：SPI0 + MCP2515 overlay 生成 can0（或外接 USB-CAN）；入口错误：ip link set can0 up 失败（收发器/中断引脚/SPI 设定错）。
3. **CAN 波特率不匹配与错误被动｜典型错误与触发条件**：ip link set can0 up 失败（收发器/中断引脚/SPI 设定错）；candump 无数据或 bus-off（终端缺失/波特率不匹配/无 ACK）。记录完整报错/状态寄存器/波形与复现步骤，以免只凭最后一行日志猜测。
4. **CAN 波特率不匹配与错误被动｜状态与寄存器定位**：设定前排查 can0 不存在（mcp2515 overlay 未生效或晶振参数错） 与 candump 无数据或 bus-off（终端缺失/波特率不匹配/无 ACK） 的状态/错误标志；can_bcm、DT can 节点 需回读；MCP2515 interrupt GPIO 与 overlay 设定不一致导致看不到报文。
5. **CAN 波特率不匹配与错误被动｜电气与接线排查**：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；树莓派无内置 CAN，使用 MCP2515 SPI overlay（8/16 MHz 晶振参数与实际模块一致，interrupt 用 BCM 编号）生成 can0。先断电查短路/断路/上拉/终端/共地，再上电量 SDA/SCL/SCK/CS/TX/RX/CANH/CANL 电平与波形。
6. **CAN 波特率不匹配与错误被动｜时钟/波特率/位定时复核**：MCP2515 spi-can 驱动 与 bind()/sendto()/recvfrom() 相应的时钟源/分频/采样点按数据手册重算；MCP2515 interrupt GPIO 与 overlay 设定不一致导致看不到报文 常由时钟误差、预分频或晶振负载电容引起。
7. **CAN 波特率不匹配与错误被动｜中断/DMA/标志清除边界**：can0 不存在（mcp2515 overlay 未生效或晶振参数错）；比对中断使能/清除方式、FIFO 阈值、DMA 缓冲生命周期与缓存一致性；标志未清会导致重复进中断或后续传输阻塞。
8. **CAN 波特率不匹配与错误被动｜四类总线错误交叉区分**：同页还需区分 I2C：i2cdetect -y 1 报 Permission denied（用户不在 i2c 组）；SPI：SPI 频率过高导致数据错位/CRC 失败；UART：蓝牙占用 PL011 导致 mini UART 时钟不稳定；切勿把电源跌落/探针接触/驱动权限误判为协议错误。
9. **CAN 波特率不匹配与错误被动｜定位命令与日志**：gpioinfo；gpioget -c gpiochip0 17；保存寄存器 dump、错误计数、逻辑分析仪抓包与版本信息，形成可复现最小案例。
10. **CAN 波特率不匹配与错误被动｜修复步骤（按顺序）**：先核实供电/共地/上拉/终端，再复核引脚复用与时钟，再按手册重写模式/位定时/过滤器，清状态标志后重启外设，最后重新编译烧录并回读测试。
11. **CAN 波特率不匹配与错误被动｜迁移/升级后的回归**：迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；SDK/芯片升级后重新复验 ip link set can0 up 失败（收发器/中断引脚/SPI 设定错） 是否仍存在、gpiomon -c gpiochip0 17 参数是否变化，并对比修改前后寄存器/波形。
12. **CAN 波特率不匹配与错误被动｜来源与核验边界**：核验日期 2026-12-16；根据 Broadcom BCM2711/BCM2712 ARM Peripherals Datasheet（GPIO/PWM/UART/SPI/I2C 章节） 与 Raspberry Pi OS 12 Bookworm libgpiod 2.x / raspi-utils / pinctrl 文档；报错文本随 SDK/工具版本变化，以相应版本文档与实测日志为准。

## 对照表

| 错误码/现象 | 含义/触发条件 | 定位方法 | 处理/验证 |
| --- | --- | --- | --- |
| ip link set can0 up 失败（收发器/中断引脚/SPI 配置错） | 地址/模式不匹配（CAN 波特率不匹配与错误被动） | 查 can_bcm 与日志；gpioinfo | 先硬件接线/电平；物理 19/21/23/24/26：GPIO10/9/11/8/7（SPI0） |
| candump 无数据或 bus-off（终端缺失/波特率不匹配/无 ACK） | 电气/终端/上拉问题（CAN 波特率不匹配与错误被动） | 查 DT can 节点 与日志；gpioget -c gpiochip0 17 | 回读状态寄存器；物理 35/38/40：GPIO19/20/21（I2S/PCM/SPI1） |
| MCP2515 interrupt GPIO 与 overlay 配置不一致导致看不到报文 | 时钟/波特率/位定时误差（CAN 波特率不匹配与错误被动） | 查 MCP2515 spi-can 驱动 与日志；gpioset -c gpiochip0 17=1 | 重算时钟/位定时；SPI TFT（GPIO10/9/11/8/7） |
| can0 不存在（mcp2515 overlay 未生效或晶振参数错） | 标志未清/FIFO 溢出（CAN 波特率不匹配与错误被动） | 查 netdev can 与日志；gpiomon -c gpiochip0 17 | 清标志后重测；光敏/ADC（树莓派无内置 ADC，需 MCP3008 SPI 或 ADS1115 I2C） |
| ip link set can0 up 失败（收发器/中断引脚/SPI 配置错） | 引脚复用/驱动配置错（CAN 波特率不匹配与错误被动） | 查 SocketCAN can_raw 与日志；gpionotify -c gpiochip0 17 | 对照勘误与手册；SPI0（GPIO9/10/11 + CE0 GPIO8）外接 MCP2515，INT 接 GPIO25（overlay 配置） |

## 命令 / 代码片段

```bash
# R03-002 · 树莓派 3/4/5/Zero · CAN · Raspberry Pi 4B
# 主题: CAN 波特率不匹配与错误被动
ip link show can0
sudo ip link set can0 up type can bitrate 500000
candump can0
cansend can0 123#DEADBEEF
gpiodetect
gpioinfo
gpioget -c gpiochip0 17
echo 'verify R03-002'
```

## 使用与核验建议

处理 树莓派 3/4/5/Zero（Raspberry Pi 4B）的「CAN 波特率不匹配与错误被动」时，把 can0 不存在（mcp2515 overlay 未生效或晶振参数错） 作为入口、candump 无数据或 bus-off（终端缺失/波特率不匹配/无 ACK） 作为交叉查验项，按对照表与代码片段做最小复验。 迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-002 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- ip link set can0 up 失败（收发器/中断引脚/SPI 设置错）。
- candump 无数据或 bus-off（终端缺失/波特率不匹配/无 ACK）。
- MCP2515 interrupt GPIO 与 overlay 设定不一致导致看不到报文。
- 电气边界：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V，焦点 can0 不存在（mcp2515 overlay 未生效或晶振参数错） 的驱动能力/上下拉/耐压按本篇数据手册复核，实板异常先断开负载量测。
- 版本边界：Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；迁移前先比对本篇「CAN 波特率不匹配与错误被动」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项测试中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-002）

- 任务 A（Raspberry Pi 4B）：围绕「CAN 波特率不匹配与错误被动」在 can0 不存在（mcp2515 overlay 未生效或晶振参数错） 上搭建最小复验，记录 `gpioget -c gpiochip0 17` 的输出，并复核 `MCP2515 spi-can 驱动` 的读回值。
- 任务 B：以 candump 无数据或 bus-off（终端缺失/波特率不匹配/无 ACK） 作交叉查验，对照 `netdev can` 与 `物理 19/21/23/24/26：GPIO10/9/11/8/7（SPI0）` 查验波形、电平与状态标志，记录 R03-002 实测数据。
- 任务 C：构造「MCP2515 interrupt GPIO 与 overlay 设定不一致导致看不到报文」边界场景，按本篇定位步骤排查并用 `gpiomon -c gpiochip0 17` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 Raspberry Pi 4B｜SDK Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04｜文档 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt）｜总线：CAN（交叉 I2C/SPI/UART/CAN）｜R03-002｜核验人/日期：______。

```bash
# R03-002 复核命令单 | 树莓派 3/4/5/Zero | Raspberry Pi 4B
# 主题: CAN 波特率不匹配与错误被动 | 总线: CAN | 焦点: can0 不存在（mcp2515 overlay 未生效或晶振参数错）
pinctrl get 12（Pi 5/Bookworm raspi-utils）
raspi-gpio get 18（旧 Pi）
gpiodetect
gpioinfo
echo 'verify R03-002 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | SPI TFT（GPIO10/9/11/8/7）；SPI0（GPIO9/10/11 + CE0 GPIO8）外接 MCP2515，INT 接 GPIO25（overlay 配置） | can0 不存在（mcp2515 overlay 未生效或晶振参数错） / candump 无数据或 bus-off（终端缺失/波特率不匹配/无 ACK） 复用与电平核对 | R03-002-P072 |
| 寄存器与标志 | DT can 节点 / netdev can | 示例地址 0x5D；按 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt） 读回 | R03-002-R659 |
| 时序参数（示例） | 速率 200000 Hz；位定时示例 125 kbit/s；采样点 81% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-002-T678 |
| 错误注入与恢复 | candump 无数据或 bus-off（终端缺失/波特率不匹配/无 ACK） | 轮询超时 43 ms；清标志后重试并记录波形 | R03-002-E346 |
| 复核命令与证据 | `gpiomon -c gpiochip0 17` | Raspberry Pi 4B；保留日志/抓包/寄存器读回 | R03-002-C275 |

- 本表查验顺序：SPI TFT（GPIO10/9/11/8/7） → DT can 节点 → candump 无数据或 bus-off（终端缺失/波特率不匹配/无 ACK） → `gpiomon -c gpiochip0 17`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-002-rpi-can-0568；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `ID 0x184 DLC=8 68 56 DD A6 7C` | CAN/CAN FD 收发抓包比对 | R03-002-V858 |
| V2 | `ID 0x7A9 DLC=6 C4 4E 14 C9 FD` | CAN/CAN FD 收发抓包比对 | R03-002-V255 |
| V3 | `ID 0x52A DLC=7 AE 42 D8 27 22` | CAN/CAN FD 收发抓包比对 | R03-002-V952 |
| V4 | `ID 0x104 DLC=2 24 0B 1C 02 33` | CAN/CAN FD 收发抓包比对 | R03-002-V720 |
| V5 | `ID 0x2C2 DLC=3 BB D1 79 CC 4B` | CAN/CAN FD 收发抓包比对 | R03-002-V237 |
| V6 | `ID 0x697 DLC=3 01 06 C1 79 0E` | CAN/CAN FD 收发抓包比对 | R03-002-V284 |
| V7 | `ID 0x724 DLC=5 2B C4 D9 B7 96` | CAN/CAN FD 收发抓包比对 | R03-002-V579 |
| V8 | `ID 0x676 DLC=5 A9 F2 69 40 5E` | CAN/CAN FD 收发抓包比对 | R03-002-V213 |

```bash
# R03-002 本页专用核对卡（示例参数，实板回填）
ADDR=0x5D; SPEED=200000; BITRATE=125k; SAMPLE=81; TIMEOUT_MS=43
echo 'R03-002 can rpi 218341'
```

## 来源与口径

- Raspberry Pi Ltd. Raspberry Pi 4/5/Zero 2W Documentation（GPIO、Device Tree、config.txt）
- Broadcom BCM2711/BCM2712 ARM Peripherals Datasheet（GPIO/PWM/UART/SPI/I2C 章节）
- Raspberry Pi OS 12 Bookworm libgpiod 2.x / raspi-utils / pinctrl 文档
- Linux 6.6 LTS / 6.12 内核 pinctrl-bcm2835 与 RP1 pinctrl 文档（2026-12 核验）

- 口径说明：适用 Raspberry Pi 4B，主题「CAN 波特率不匹配与错误被动」，总线 CAN 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-003（同系列同表型）](./r03-rpi-error-003.md)
- [上一轮同类速查表 R02](./r02-rpi-error-002.md)
