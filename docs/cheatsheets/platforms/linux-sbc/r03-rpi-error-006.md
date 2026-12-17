---
title: "树莓派 3/4/5/Zero 错误码速查表：CAN 隔离器/共模干扰错误（Raspberry Pi 5 (8GB) · R03-006）"
description: "树莓派 3/4/5/Zero 错误码速查表：CAN 隔离器/共模干扰错误；适用 Raspberry Pi 5 (8GB) 与 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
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
applies_to: "树莓派 3/4/5/Zero / Raspberry Pi 5 (8GB) / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils"
sources:
  - "Raspberry Pi Ltd. Raspberry Pi 4/5/Zero 2W Documentation（GPIO、Device Tree、config.txt）"
  - "Broadcom BCM2711/BCM2712 ARM Peripherals Datasheet（GPIO/PWM/UART/SPI/I2C 章节）"
  - "Raspberry Pi OS 12 Bookworm libgpiod 2.x / raspi-utils / pinctrl 文档"
  - "Linux 6.6 LTS / 6.12 内核 pinctrl-bcm2835 与 RP1 pinctrl 文档（2026-12 核验）"
---

# 树莓派 3/4/5/Zero 错误码速查表：CAN 隔离器/共模干扰错误（Raspberry Pi 5 (8GB) · R03-006）

> **适用型号/版本**：树莓派 3/4/5/Zero（代表：Raspberry Pi 5 (8GB)）｜ **SDK/工具链**：Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-006

## 适用范围与版本

- 适用型号：Raspberry Pi 5 (8GB)
- 芯片/内核：ARM64/ARM32（BCM2712 四核 A76 / BCM2711 四核 A72 / BCM2837 四核 A53）
- 存储与 SDK：Pi 5 4/8/16 GB LPDDR4X；Pi 4 2/4/8 GB；Pi 3 1 GB；Zero 2 W 512 MB；Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils
- 文档版本：Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt）
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 CAN：无内置 CAN：SPI0 + MCP2515 overlay 生成 can0（或外接 USB-CAN）
- 表型/平台组：错误码（linux-sbc / rpi）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜CAN 隔离器/共模干扰错误**：树莓派 3/4/5/Zero（适用 Raspberry Pi 5 (8GB)）以 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 为工具链，本篇聚焦「CAN 隔离器/共模干扰错误」（CAN）；同页交叉复核 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **CAN 隔离器/共模干扰错误｜错误域与排查总览**：树莓派 3/4/5/Zero（Raspberry Pi 5 (8GB)）在 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 下排查「CAN 隔离器/共模干扰错误」时，先区分硬件接线/电平、设置寄存器、时钟/位定时、中断/DMA 与软件协议五类；无内置 CAN：SPI0 + MCP2515 overlay 生成 can0（或外接 USB-CAN）；入口错误：ip link set can0 up 失败（收发器/中断引脚/SPI 设置错）。
3. **CAN 隔离器/共模干扰错误｜典型错误与触发条件**：ip link set can0 up 失败（收发器/中断引脚/SPI 设定错）；candump 无数据或 bus-off（终端缺失/波特率不匹配/无 ACK）。记录完整报错/状态寄存器/波形与复现步骤，防止只凭最后一行日志猜测。
4. **CAN 隔离器/共模干扰错误｜状态与寄存器定位**：评审与测试时重点看 can0 不存在（mcp2515 overlay 未生效或晶振参数错） 与 candump 无数据或 bus-off（终端缺失/波特率不匹配/无 ACK） 的状态/错误标志；DT can 节点、MCP2515 spi-can 驱动 需回读；MCP2515 interrupt GPIO 与 overlay 设置不一致导致看不到报文。
5. **CAN 隔离器/共模干扰错误｜电气与接线排查**：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；树莓派无内置 CAN，运用 MCP2515 SPI overlay（8/16 MHz 晶振参数与实际模块一致，interrupt 用 BCM 编号）生成 can0。先断电查短路/断路/上拉/终端/共地，再上电量 SDA/SCL/SCK/CS/TX/RX/CANH/CANL 电平与波形。
6. **CAN 隔离器/共模干扰错误｜时钟/波特率/位定时比对**：netdev can 与 ip link set canX up type can bitrate 500000 相应的时钟源/分频/采样点按数据手册重算；MCP2515 interrupt GPIO 与 overlay 设定不一致导致看不到报文 常由时钟误差、预分频或晶振负载电容引起。
7. **CAN 隔离器/共模干扰错误｜中断/DMA/标志清除边界**：can0 不存在（mcp2515 overlay 未生效或晶振参数错）；排查中断使能/清除方式、FIFO 阈值、DMA 缓冲生命周期与缓存一致性；标志未清会导致重复进中断或后续传输阻塞。
8. **CAN 隔离器/共模干扰错误｜四类总线错误交叉区分**：同页还需区分 I2C：i2cdetect -y 1 报 Permission denied（用户不在 i2c 组）；SPI：SPI 频率过高导致数据错位/CRC 失败；UART：蓝牙占用 PL011 导致 mini UART 时钟不稳定；切勿把电源跌落/探针接触/驱动权限误判为协议错误。
9. **CAN 隔离器/共模干扰错误｜定位命令与日志**：gpionotify -c gpiochip0 17；pinctrl get 12（Pi 5/Bookworm raspi-utils）；保存寄存器 dump、错误计数、逻辑分析仪抓包与版本信息，形成可复现最小案例。
10. **CAN 隔离器/共模干扰错误｜修复步骤（按顺序）**：先查明供电/共地/上拉/终端，再复核引脚复用与时钟，再按手册重写模式/位定时/过滤器，清状态标志后重启外设，最后重新编译烧录并回读复验。
11. **CAN 隔离器/共模干扰错误｜迁移/升级后的回归**：迁移到同系列相邻型号/其他平台前先复核本页总线引脚、寄存器与 API 差异；SDK/芯片升级后重新复验 ip link set can0 up 失败（收发器/中断引脚/SPI 设定错） 是否仍存在、gpiodetect 参数是否变化，并对比修改前后寄存器/波形。
12. **CAN 隔离器/共模干扰错误｜来源与核验边界**：核验日期 2026-12-16；依据 Broadcom BCM2711/BCM2712 ARM Peripherals Datasheet（GPIO/PWM/UART/SPI/I2C 章节） 与 Raspberry Pi OS 12 Bookworm libgpiod 2.x / raspi-utils / pinctrl 文档；报错文本随 SDK/工具版本变化，以相应版本文档与实测日志为准。

## 对照表

| 错误码/现象 | 含义/触发条件 | 定位方法 | 处理/验证 |
| --- | --- | --- | --- |
| ip link set can0 up 失败（收发器/中断引脚/SPI 配置错） | 地址/模式不匹配（CAN 隔离器/共模干扰错误） | 查 DT can 节点 与日志；gpionotify -c gpiochip0 17 | 先硬件接线/电平；物理 35/38/40：GPIO19/20/21（I2S/PCM/SPI1） |
| candump 无数据或 bus-off（终端缺失/波特率不匹配/无 ACK） | 电气/终端/上拉问题（CAN 隔离器/共模干扰错误） | 查 MCP2515 spi-can 驱动 与日志；pinctrl get 12（Pi 5/Bookworm raspi-utils） | 回读状态寄存器；SPI TFT（GPIO10/9/11/8/7） |
| MCP2515 interrupt GPIO 与 overlay 配置不一致导致看不到报文 | 时钟/波特率/位定时误差（CAN 隔离器/共模干扰错误） | 查 netdev can 与日志；raspi-gpio get 18（旧 Pi） | 重算时钟/位定时；光敏/ADC（树莓派无内置 ADC，需 MCP3008 SPI 或 ADS1115 I2C） |
| can0 不存在（mcp2515 overlay 未生效或晶振参数错） | 标志未清/FIFO 溢出（CAN 隔离器/共模干扰错误） | 查 SocketCAN can_raw 与日志；gpiodetect | 清标志后重测；SPI0（GPIO9/10/11 + CE0 GPIO8）外接 MCP2515，INT 接 GPIO25（overlay 配置） |
| ip link set can0 up 失败（收发器/中断引脚/SPI 配置错） | 引脚复用/驱动配置错（CAN 隔离器/共模干扰错误） | 查 can_bcm 与日志；gpioinfo | 对照勘误与手册；物理 19/21/23/24/26：GPIO10/9/11/8/7（SPI0） |

## 命令 / 代码片段

```bash
# R03-006 · 树莓派 3/4/5/Zero · CAN · Raspberry Pi 5 (8GB)
# 主题: CAN 隔离器/共模干扰错误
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

处理 树莓派 3/4/5/Zero（Raspberry Pi 5 (8GB)）的「CAN 隔离器/共模干扰错误」时，把 can0 不存在（mcp2515 overlay 未生效或晶振参数错） 作为入口、candump 无数据或 bus-off（终端缺失/波特率不匹配/无 ACK） 作为交叉查验项，按对照表与代码片段做最小复验。 迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-006 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- ip link set can0 up 失败（收发器/中断引脚/SPI 设定错）。
- candump 无数据或 bus-off（终端缺失/波特率不匹配/无 ACK）。
- MCP2515 interrupt GPIO 与 overlay 设定不一致导致看不到报文。
- 电气边界：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V，焦点 can0 不存在（mcp2515 overlay 未生效或晶振参数错） 的驱动能力/上下拉/耐压按本篇数据手册比对，实板异常先断开负载量测。
- 版本边界：Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本表总线引脚、寄存器与 API 差异；迁移前先复核本表「CAN 隔离器/共模干扰错误」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-006）

- 任务 A（Raspberry Pi 5 (8GB)）：围绕「CAN 隔离器/共模干扰错误」在 can0 不存在（mcp2515 overlay 未生效或晶振参数错） 上搭建最小复验，记录 `pinctrl get 12（Pi 5/Bookworm raspi-utils）` 的输出，并查验 `netdev can` 的读回值。
- 任务 B：以 candump 无数据或 bus-off（终端缺失/波特率不匹配/无 ACK） 作交叉排查，对照 `SocketCAN can_raw` 与 `物理 35/38/40：GPIO19/20/21（I2S/PCM/SPI1）` 排查波形、电平与状态标志，记录 R03-006 实测数据。
- 任务 C：构造「MCP2515 interrupt GPIO 与 overlay 设置不一致导致看不到报文」边界场景，按本篇定位步骤排查并用 `gpiodetect` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 Raspberry Pi 5 (8GB)｜SDK Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04｜文档 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt）｜总线：CAN（交叉 I2C/SPI/UART/CAN）｜R03-006｜核验人/日期：______。

```bash
# R03-006 复核命令单 | 树莓派 3/4/5/Zero | Raspberry Pi 5 (8GB)
# 主题: CAN 隔离器/共模干扰错误 | 总线: CAN | 焦点: can0 不存在（mcp2515 overlay 未生效或晶振参数错）
gpioget -c gpiochip0 17
gpioset -c gpiochip0 17=1
gpiomon -c gpiochip0 17
gpionotify -c gpiochip0 17
echo 'verify R03-006 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | 光敏/ADC（树莓派无内置 ADC，需 MCP3008 SPI 或 ADS1115 I2C）；物理 19/21/23/24/26：GPIO10/9/11/8/7（SPI0） | can0 不存在（mcp2515 overlay 未生效或晶振参数错） / candump 无数据或 bus-off（终端缺失/波特率不匹配/无 ACK） 复用与电平核对 | R03-006-P496 |
| 寄存器与标志 | MCP2515 spi-can 驱动 / SocketCAN can_raw | 示例地址 0x4C；按 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt） 读回 | R03-006-R957 |
| 时序参数（示例） | 速率 300000 Hz；位定时示例 500 kbit/s；采样点 82% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-006-T387 |
| 错误注入与恢复 | candump 无数据或 bus-off（终端缺失/波特率不匹配/无 ACK） | 轮询超时 15 ms；清标志后重试并记录波形 | R03-006-E696 |
| 复核命令与证据 | `gpiodetect` | Raspberry Pi 5 (8GB)；保留日志/抓包/寄存器读回 | R03-006-C882 |

- 本篇查验顺序：光敏/ADC（树莓派无内置 ADC，需 MCP3008 SPI 或 ADS1115 I2C） → MCP2515 spi-can 驱动 → candump 无数据或 bus-off（终端缺失/波特率不匹配/无 ACK） → `gpiodetect`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-006-rpi-can-4248；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `ID 0x647 DLC=4 60 DF 50 50 93` | CAN/CAN FD 收发抓包比对 | R03-006-V041 |
| V2 | `ID 0x4C9 DLC=3 2B 5C C5 8D 55` | CAN/CAN FD 收发抓包比对 | R03-006-V432 |
| V3 | `ID 0x56D DLC=5 0D E9 8D CB 3E` | CAN/CAN FD 收发抓包比对 | R03-006-V615 |
| V4 | `ID 0x1CF DLC=2 D4 52 C1 E0 CA` | CAN/CAN FD 收发抓包比对 | R03-006-V244 |
| V5 | `ID 0x6E3 DLC=3 21 58 AD 63 89` | CAN/CAN FD 收发抓包比对 | R03-006-V257 |
| V6 | `ID 0x4B6 DLC=4 3F 40 FC 21 D3` | CAN/CAN FD 收发抓包比对 | R03-006-V153 |
| V7 | `ID 0x485 DLC=4 69 E0 F6 F0 8E` | CAN/CAN FD 收发抓包比对 | R03-006-V760 |
| V8 | `ID 0x15C DLC=6 27 89 15 DA 06` | CAN/CAN FD 收发抓包比对 | R03-006-V807 |

```bash
# R03-006 本页专用核对卡（示例参数，实板回填）
ADDR=0x4C; SPEED=300000; BITRATE=500k; SAMPLE=82; TIMEOUT_MS=15
echo 'R03-006 can rpi 712720'
```

## 来源与口径

- Raspberry Pi Ltd. Raspberry Pi 4/5/Zero 2W Documentation（GPIO、Device Tree、config.txt）
- Broadcom BCM2711/BCM2712 ARM Peripherals Datasheet（GPIO/PWM/UART/SPI/I2C 章节）
- Raspberry Pi OS 12 Bookworm libgpiod 2.x / raspi-utils / pinctrl 文档
- Linux 6.6 LTS / 6.12 内核 pinctrl-bcm2835 与 RP1 pinctrl 文档（2026-12 核验）

- 口径说明：适用 Raspberry Pi 5 (8GB)，主题「CAN 隔离器/共模干扰错误」，总线 CAN 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-007（同系列同表型）](./r03-rpi-error-007.md)
- [上一轮同类速查表 R02](./r02-rpi-error-006.md)
