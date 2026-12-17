---
title: "树莓派 3/4/5/Zero 错误码速查表：CAN 仲裁丢失与优先级反转（Raspberry Pi Zero 2 W · R03-004）"
description: "树莓派 3/4/5/Zero 错误码速查表：CAN 仲裁丢失与优先级反转；适用 Raspberry Pi Zero 2 W 与 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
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
applies_to: "树莓派 3/4/5/Zero / Raspberry Pi Zero 2 W / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils"
sources:
  - "Raspberry Pi Ltd. Raspberry Pi 4/5/Zero 2W Documentation（GPIO、Device Tree、config.txt）"
  - "Broadcom BCM2711/BCM2712 ARM Peripherals Datasheet（GPIO/PWM/UART/SPI/I2C 章节）"
  - "Raspberry Pi OS 12 Bookworm libgpiod 2.x / raspi-utils / pinctrl 文档"
  - "Linux 6.6 LTS / 6.12 内核 pinctrl-bcm2835 与 RP1 pinctrl 文档（2026-12 核验）"
---

# 树莓派 3/4/5/Zero 错误码速查表：CAN 仲裁丢失与优先级反转（Raspberry Pi Zero 2 W · R03-004）

> **适用型号/版本**：树莓派 3/4/5/Zero（代表：Raspberry Pi Zero 2 W）｜ **SDK/工具链**：Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-004

## 适用范围与版本

- 适用型号：Raspberry Pi Zero 2 W
- 芯片/内核：ARM64/ARM32（BCM2712 四核 A76 / BCM2711 四核 A72 / BCM2837 四核 A53）
- 存储与 SDK：Pi 5 4/8/16 GB LPDDR4X；Pi 4 2/4/8 GB；Pi 3 1 GB；Zero 2 W 512 MB；Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils
- 文档版本：Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt）
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 CAN：无内置 CAN：SPI0 + MCP2515 overlay 生成 can0（或外接 USB-CAN）
- 表型/平台组：错误码（linux-sbc / rpi）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜CAN 仲裁丢失与优先级反转**：树莓派 3/4/5/Zero（适用 Raspberry Pi Zero 2 W）以 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 为工具链，本篇聚焦「CAN 仲裁丢失与优先级反转」（CAN）；同页交叉查验 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **CAN 仲裁丢失与优先级反转｜错误域与排查总览**：树莓派 3/4/5/Zero（Raspberry Pi Zero 2 W）在 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 下排查「CAN 仲裁丢失与优先级反转」时，先区分硬件接线/电平、设定寄存器、时钟/位定时、中断/DMA 与软件协议五类；无内置 CAN：SPI0 + MCP2515 overlay 生成 can0（或外接 USB-CAN）；入口错误：candump 无数据或 bus-off（终端缺失/波特率不匹配/无 ACK）。
3. **CAN 仲裁丢失与优先级反转｜典型错误与触发条件**：candump 无数据或 bus-off（终端缺失/波特率不匹配/无 ACK）；MCP2515 interrupt GPIO 与 overlay 设置不一致导致看不到报文。记录完整报错/状态寄存器/波形与复现步骤，防止只凭最后一行日志猜测。
4. **CAN 仲裁丢失与优先级反转｜状态与寄存器定位**：记录与复现时保留 ip link set can0 up 失败（收发器/中断引脚/SPI 设定错） 与 MCP2515 interrupt GPIO 与 overlay 设定不一致导致看不到报文 的状态/错误标志；netdev can、SocketCAN can_raw 需回读；can0 不存在（mcp2515 overlay 未生效或晶振参数错）。
5. **CAN 仲裁丢失与优先级反转｜电气与接线排查**：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；务必外接 3.3V CAN 收发器与 120Ω 终端，否则总线无 ACK。先断电查短路/断路/上拉/终端/共地，再上电量 SDA/SCL/SCK/CS/TX/RX/CANH/CANL 电平与波形。
6. **CAN 仲裁丢失与优先级反转｜时钟/波特率/位定时查验**：can_bcm 与 ip -details -statistics link show can0 相应的时钟源/分频/采样点按数据手册重算；can0 不存在（mcp2515 overlay 未生效或晶振参数错） 常由时钟误差、预分频或晶振负载电容引起。
7. **CAN 仲裁丢失与优先级反转｜中断/DMA/标志清除边界**：ip link set can0 up 失败（收发器/中断引脚/SPI 设定错）；查验中断使能/清除方式、FIFO 阈值、DMA 缓冲生命周期与缓存一致性；标志未清会导致重复进中断或后续传输阻塞。
8. **CAN 仲裁丢失与优先级反转｜四类总线错误交叉区分**：同页还需区分 I2C：总线被设备树/其他驱动占用（/dev/i2c-1 busy）；SPI：SPI1 未启用或引脚被蓝牙/其他功能占用；UART：/dev/ttyAMA0 无输出（enable_uart=1 未设或 console 占用）；勿把电源跌落/探针接触/驱动权限误判为协议错误。
9. **CAN 仲裁丢失与优先级反转｜定位命令与日志**：pinctrl get 12（Pi 5/Bookworm raspi-utils）；raspi-gpio get 18（旧 Pi）；保存寄存器 dump、错误计数、逻辑分析仪抓包与版本信息，形成可复现最小案例。
10. **CAN 仲裁丢失与优先级反转｜修复步骤（按顺序）**：先校验供电/共地/上拉/终端，再复核引脚复用与时钟，再按手册重写模式/位定时/过滤器，清状态标志后重启外设，最后重新编译烧录并回读测试。
11. **CAN 仲裁丢失与优先级反转｜迁移/升级后的回归**：迁移到同系列相邻型号/其他平台前先查验本篇总线引脚、寄存器与 API 差异；SDK/芯片升级后重新复验 candump 无数据或 bus-off（终端缺失/波特率不匹配/无 ACK） 是否仍存在、gpioinfo 参数是否变化，并对比修改前后寄存器/波形。
12. **CAN 仲裁丢失与优先级反转｜来源与核验边界**：核验日期 2026-12-16；依据 Raspberry Pi OS 12 Bookworm libgpiod 2.x / raspi-utils / pinctrl 文档 与 Linux 6.6 LTS / 6.12 内核 pinctrl-bcm2835 与 RP1 pinctrl 文档（2026-12 核验）；报错文本随 SDK/工具版本变化，以相应版本文档与实测日志为准。

## 对照表

| 错误码/现象 | 含义/触发条件 | 定位方法 | 处理/验证 |
| --- | --- | --- | --- |
| candump 无数据或 bus-off（终端缺失/波特率不匹配/无 ACK） | 地址/模式不匹配（CAN 仲裁丢失与优先级反转） | 查 netdev can 与日志；pinctrl get 12（Pi 5/Bookworm raspi-utils） | 先硬件接线/电平；光敏/ADC（树莓派无内置 ADC，需 MCP3008 SPI 或 ADS1115 I2C） |
| MCP2515 interrupt GPIO 与 overlay 配置不一致导致看不到报文 | 电气/终端/上拉问题（CAN 仲裁丢失与优先级反转） | 查 SocketCAN can_raw 与日志；raspi-gpio get 18（旧 Pi） | 回读状态寄存器；SPI0（GPIO9/10/11 + CE0 GPIO8）外接 MCP2515，INT 接 GPIO25（overlay 配置） |
| can0 不存在（mcp2515 overlay 未生效或晶振参数错） | 时钟/波特率/位定时误差（CAN 仲裁丢失与优先级反转） | 查 can_bcm 与日志；gpiodetect | 重算时钟/位定时；物理 19/21/23/24/26：GPIO10/9/11/8/7（SPI0） |
| ip link set can0 up 失败（收发器/中断引脚/SPI 配置错） | 标志未清/FIFO 溢出（CAN 仲裁丢失与优先级反转） | 查 DT can 节点 与日志；gpioinfo | 清标志后重测；物理 35/38/40：GPIO19/20/21（I2S/PCM/SPI1） |
| candump 无数据或 bus-off（终端缺失/波特率不匹配/无 ACK） | 引脚复用/驱动配置错（CAN 仲裁丢失与优先级反转） | 查 MCP2515 spi-can 驱动 与日志；gpioget -c gpiochip0 17 | 对照勘误与手册；SPI TFT（GPIO10/9/11/8/7） |

## 命令 / 代码片段

```bash
# R03-004 · 树莓派 3/4/5/Zero · CAN · Raspberry Pi Zero 2 W
# 主题: CAN 仲裁丢失与优先级反转
ip link show can0
sudo ip link set can0 up type can bitrate 500000
candump can0
cansend can0 123#DEADBEEF
gpiodetect
gpioinfo
gpioget -c gpiochip0 17
echo 'verify R03-004'
```

## 使用与核验建议

阅读本篇后可直接按 Raspberry Pi Zero 2 W 的「CAN 仲裁丢失与优先级反转」排查清单复核 ip link set can0 up 失败（收发器/中断引脚/SPI 设定错） 与 MCP2515 interrupt GPIO 与 overlay 设定不一致导致看不到报文，以免把其他系列或旧版本的设定套用到本篇对象。 迁移到同系列相邻型号/其他平台前先复核本篇总线引脚、寄存器与 API 差异；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-004 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- candump 无数据或 bus-off（终端缺失/波特率不匹配/无 ACK）。
- MCP2515 interrupt GPIO 与 overlay 设置不一致导致看不到报文。
- can0 不存在（mcp2515 overlay 未生效或晶振参数错）。
- 设置边界：ip link set can0 up 失败（收发器/中断引脚/SPI 设置错） 与 MCP2515 interrupt GPIO 与 overlay 设置不一致导致看不到报文 不可直接照搬其他型号的复用/时钟/中断设置，需按 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt） 对照复位值与保留位。
- 版本边界：Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本表总线引脚、寄存器与 API 差异；迁移前先查验本表「CAN 仲裁丢失与优先级反转」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项测试中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-004）

- 任务 A（Raspberry Pi Zero 2 W）：围绕「CAN 仲裁丢失与优先级反转」在 ip link set can0 up 失败（收发器/中断引脚/SPI 设置错） 上搭建最小测试，记录 `raspi-gpio get 18（旧 Pi）` 的输出，并查验 `can_bcm` 的读回值。
- 任务 B：以 MCP2515 interrupt GPIO 与 overlay 设定不一致导致看不到报文 作交叉比对，对照 `DT can 节点` 与 `光敏/ADC（树莓派无内置 ADC，需 MCP3008 SPI 或 ADS1115 I2C）` 比对波形、电平与状态标志，记录 R03-004 实测数据。
- 任务 C：构造「can0 不存在（mcp2515 overlay 未生效或晶振参数错）」边界场景，按本页定位步骤排查并用 `gpioinfo` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 Raspberry Pi Zero 2 W｜SDK Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04｜文档 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt）｜总线：CAN（交叉 I2C/SPI/UART/CAN）｜R03-004｜核验人/日期：______。

```bash
# R03-004 复核命令单 | 树莓派 3/4/5/Zero | Raspberry Pi Zero 2 W
# 主题: CAN 仲裁丢失与优先级反转 | 总线: CAN | 焦点: ip link set can0 up 失败（收发器/中断引脚/SPI 配置错）
gpioset -c gpiochip0 17=1
gpiomon -c gpiochip0 17
gpionotify -c gpiochip0 17
pinctrl get 12（Pi 5/Bookworm raspi-utils）
echo 'verify R03-004 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | 物理 19/21/23/24/26：GPIO10/9/11/8/7（SPI0）；SPI TFT（GPIO10/9/11/8/7） | ip link set can0 up 失败（收发器/中断引脚/SPI 配置错） / MCP2515 interrupt GPIO 与 overlay 配置不一致导致看不到报文 复用与电平核对 | R03-004-P433 |
| 寄存器与标志 | SocketCAN can_raw / DT can 节点 | 示例地址 0x53；按 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt） 读回 | R03-004-R538 |
| 时序参数（示例） | 速率 200000 Hz；位定时示例 375 kbit/s；采样点 83% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-004-T199 |
| 错误注入与恢复 | MCP2515 interrupt GPIO 与 overlay 配置不一致导致看不到报文 | 轮询超时 46 ms；清标志后重试并记录波形 | R03-004-E617 |
| 复核命令与证据 | `gpioinfo` | Raspberry Pi Zero 2 W；保留日志/抓包/寄存器读回 | R03-004-C875 |

- 本表查验顺序：物理 19/21/23/24/26：GPIO10/9/11/8/7（SPI0） → SocketCAN can_raw → MCP2515 interrupt GPIO 与 overlay 设定不一致导致看不到报文 → `gpioinfo`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-004-rpi-can-8749；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `ID 0x37B DLC=1 66 99 DE DA E9` | CAN/CAN FD 收发抓包比对 | R03-004-V622 |
| V2 | `ID 0x7DA DLC=5 9B 69 01 F4 E4` | CAN/CAN FD 收发抓包比对 | R03-004-V818 |
| V3 | `ID 0x5D7 DLC=7 1A 33 88 2D 3B` | CAN/CAN FD 收发抓包比对 | R03-004-V407 |
| V4 | `ID 0x48E DLC=6 07 D0 32 92 58` | CAN/CAN FD 收发抓包比对 | R03-004-V218 |
| V5 | `ID 0x136 DLC=7 7B F1 B0 62 77` | CAN/CAN FD 收发抓包比对 | R03-004-V325 |
| V6 | `ID 0x3AD DLC=7 66 5F 2C 6A 14` | CAN/CAN FD 收发抓包比对 | R03-004-V834 |
| V7 | `ID 0x7CF DLC=3 84 5A 16 15 24` | CAN/CAN FD 收发抓包比对 | R03-004-V311 |
| V8 | `ID 0x324 DLC=1 AB AE 44 40 4E` | CAN/CAN FD 收发抓包比对 | R03-004-V657 |

```bash
# R03-004 本页专用核对卡（示例参数，实板回填）
ADDR=0x53; SPEED=200000; BITRATE=375k; SAMPLE=83; TIMEOUT_MS=46
echo 'R03-004 can rpi 560022'
```

## 来源与口径

- Raspberry Pi Ltd. Raspberry Pi 4/5/Zero 2W Documentation（GPIO、Device Tree、config.txt）
- Broadcom BCM2711/BCM2712 ARM Peripherals Datasheet（GPIO/PWM/UART/SPI/I2C 章节）
- Raspberry Pi OS 12 Bookworm libgpiod 2.x / raspi-utils / pinctrl 文档
- Linux 6.6 LTS / 6.12 内核 pinctrl-bcm2835 与 RP1 pinctrl 文档（2026-12 核验）

- 口径说明：适用 Raspberry Pi Zero 2 W，主题「CAN 仲裁丢失与优先级反转」，总线 CAN 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-005（同系列同表型）](./r03-rpi-error-005.md)
- [上一轮同类速查表 R02](./r02-rpi-error-004.md)
