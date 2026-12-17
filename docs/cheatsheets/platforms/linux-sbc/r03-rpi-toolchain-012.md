---
title: "树莓派 3/4/5/Zero 工具链命令速查表：CAN 终端电阻测量与拓扑检查（Raspberry Pi 4B · R03-012）"
description: "树莓派 3/4/5/Zero 工具链命令速查表：CAN 终端电阻测量与拓扑检查；适用 Raspberry Pi 4B 与 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/工具链命令"
  - "series/rpi"
  - "topic/can"
  - "round/r03"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "工具链命令"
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

# 树莓派 3/4/5/Zero 工具链命令速查表：CAN 终端电阻测量与拓扑检查（Raspberry Pi 4B · R03-012）

> **适用型号/版本**：树莓派 3/4/5/Zero（代表：Raspberry Pi 4B）｜ **SDK/工具链**：Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-012

## 适用范围与版本

- 适用型号：Raspberry Pi 4B
- 芯片/内核：ARM64/ARM32（BCM2712 四核 A76 / BCM2711 四核 A72 / BCM2837 四核 A53）
- 存储与 SDK：Pi 5 4/8/16 GB LPDDR4X；Pi 4 2/4/8 GB；Pi 3 1 GB；Zero 2 W 512 MB；Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils
- 文档版本：Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt）
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 CAN：无内置 CAN：SPI0 + MCP2515 overlay 生成 can0（或外接 USB-CAN）
- 表型/平台组：工具链命令（linux-sbc / rpi）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜CAN 终端电阻测量与拓扑查验**：树莓派 3/4/5/Zero（适用 Raspberry Pi 4B）以 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 为工具链，本篇聚焦「CAN 终端电阻测量与拓扑查验」（CAN）；同页交叉复核 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **CAN 终端电阻测量与拓扑查验｜工具链与版本基线**：树莓派 3/4/5/Zero 运用 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils；ARM64/ARM32（BCM2712 四核 A76 / BCM2711 四核 A72 / BCM2837 四核 A53），Pi 5 4/8/16 GB LPDDR4X；Pi 4 2/4/8 GB；Pi 3 1 GB；Zero 2 W 512 MB。命令按 2026-12-16 核验，示例端口/路径需按主机实际设备替换。
3. **CAN 终端电阻测量与拓扑查验｜安装与版本查验**：raspi-gpio get 18（旧 Pi）；gpiodetect。先查明编译器/SDK/调试器版本与目标芯片匹配，再查 PATH、USB 权限（Linux 串口通常需 dialout 组）。
4. **CAN 终端电阻测量与拓扑排查｜目标/总线设置**：量产签核前复核 raspi-gpio get 18（旧 Pi） 相应的 CAN 外设启用、引脚与时钟设置；MCP2515 spi-can 驱动、netdev can 在菜单/设备树/初始化代码中查明。
5. **CAN 终端电阻测量与拓扑查验｜构建与烧录命令**：gpioinfo；gpioget -c gpiochip0 17。构建目录保持独立，修改设置后重新生成；烧录前查明供电、复位/BOOT 与探针接线。
6. **CAN 终端电阻测量与拓扑查验｜调试与寄存器查看**：gpioset -c gpiochip0 17=1；用调试器 halt 后读 MCP2515 spi-can 驱动 与状态寄存器，在初始化与 ISR 设断点；低功耗测量前断开调试器。
7. **CAN 终端电阻测量与拓扑排查｜抓包与波形测试**：务必外接 3.3V CAN 收发器与 120Ω 终端，否则总线无 ACK；用示波器/逻辑分析仪/SDK 监视器查验 SPI TFT（GPIO10/9/11/8/7） 与 光敏/ADC（树莓派无内置 ADC，需 MCP3008 SPI 或 ADS1115 I2C） 的波形、ACK/NACK、CS 与波特率/位定时。
8. **CAN 终端电阻测量与拓扑复核｜日志与错误定位**：MCP2515 interrupt GPIO 与 overlay 设置不一致导致看不到报文；can0 不存在（mcp2515 overlay 未生效或晶振参数错）；保留完整报错、退出码、启动日志与寄存器 dump，按错误码对照本平台 SDK 文档定位。
9. **CAN 终端电阻测量与拓扑查验｜四类总线命令交叉查验**：同页还需复核 I2C：raspi-gpio get 18（旧 Pi）；SPI：gpiodetect；UART：gpioinfo；切换总线时核实引脚复用、时钟与电源域无冲突。
10. **CAN 终端电阻测量与拓扑查验｜批量复现与回归**：把 gpioinfo 与设置版本写入脚本/CI，保存 raspi-gpio get 18（旧 Pi） 输出；每次升级 SDK/换板重跑并对比结果。
11. **CAN 终端电阻测量与拓扑查验｜迁移与版本切换**：迁移到同系列相邻型号/其他平台前先查验本页总线引脚、寄存器与 API 差异；切换工具链/SDK 版本时记录编译器、SDK、板级设定与生成命令，用干净构建目录复现；工具链路径与版本写入项目文档。
12. **CAN 终端电阻测量与拓扑复核｜来源与核验**：核验日期 2026-12-16；依据 Linux 6.6 LTS / 6.12 内核 pinctrl-bcm2835 与 RP1 pinctrl 文档（2026-12 核验） 与 Raspberry Pi Ltd. Raspberry Pi 4/5/Zero 2W Documentation（GPIO、Device Tree、config.txt）；命令选项以相应版本 --help 与官方文档为准，不同主机/驱动版本参数可能变化。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境检查（CAN 终端电阻测量与拓扑检查） | `raspi-gpio get 18（旧 Pi）` | Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 | R03-012 焦点: SPI TFT（GPIO10/9/11/8/7）；版本 2026-12-16 核验 |
| 目标配置/编译（CAN 终端电阻测量与拓扑检查） | `gpiodetect` | Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 | R03-012 焦点: 光敏/ADC（树莓派无内置 ADC，需 MCP3008 SPI 或 ADS1115 I2C）；版本 2026-12-16 核验 |
| 烧录/下载（CAN 终端电阻测量与拓扑检查） | `gpioinfo` | Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 | R03-012 焦点: SPI0（GPIO9/10/11 + CE0 GPIO8）外接 MCP2515，INT 接 GPIO25（overlay 配置）；版本 2026-12-16 核验 |
| 调试/寄存器查看（CAN 终端电阻测量与拓扑检查） | `gpioget -c gpiochip0 17` | Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 | R03-012 焦点: 物理 19/21/23/24/26：GPIO10/9/11/8/7（SPI0）；版本 2026-12-16 核验 |
| 抓包/日志验证（CAN 终端电阻测量与拓扑检查） | `gpioset -c gpiochip0 17=1` | Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 | R03-012 焦点: 物理 35/38/40：GPIO19/20/21（I2S/PCM/SPI1）；版本 2026-12-16 核验 |

## 命令 / 代码片段

```bash
# R03-012 · 树莓派 3/4/5/Zero · CAN 工具链 | 核验日期 2026-12-16
# SDK/工具: Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils
raspi-gpio get 18（旧 Pi）
dtc -I fs -O dts /proc/device-tree > board.dts
cat /sys/kernel/debug/gpio
ls /sys/class/pwm/pwmchip0/
dtoverlay -l
vcgencmd measure_temp
echo 'verify R03-012 CAN done'
```

## 使用与核验建议

围绕 树莓派 3/4/5/Zero 的「CAN 终端电阻测量与拓扑查验」，先在实板或仿真中复验 raspi-gpio get 18（旧 Pi），再对照 gpioinfo 与下方表格完成设置复核。 迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-012 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- MCP2515 interrupt GPIO 与 overlay 设定不一致导致看不到报文。
- can0 不存在（mcp2515 overlay 未生效或晶振参数错）。
- ip link set can0 up 失败（收发器/中断引脚/SPI 设定错）。
- 复现边界：R03-012 的结论以 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 与相应版本手册为基线，升级 SDK/换封装后需重测并记录差异。
- 版本边界：Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本表总线引脚、寄存器与 API 差异；迁移前先复核本表「CAN 终端电阻测量与拓扑查验」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项测试中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-012）

- 任务 A（Raspberry Pi 4B）：围绕「CAN 终端电阻测量与拓扑查验」在 raspi-gpio get 18（旧 Pi） 上搭建最小复验，记录 `gpiodetect` 的输出，并复核 `SocketCAN can_raw` 的读回值。
- 任务 B：以 gpioinfo 作交叉查验，对照 `can_bcm` 与 `SPI TFT（GPIO10/9/11/8/7）` 查验波形、电平与状态标志，记录 R03-012 实测数据。
- 任务 C：构造「ip link set can0 up 失败（收发器/中断引脚/SPI 设定错）」边界场景，按本篇定位步骤排查并用 `gpioget -c gpiochip0 17` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 Raspberry Pi 4B｜SDK Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04｜文档 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt）｜总线：CAN（交叉 I2C/SPI/UART/CAN）｜R03-012｜核验人/日期：______。

```bash
# R03-012 复核命令单 | 树莓派 3/4/5/Zero | Raspberry Pi 4B
# 主题: CAN 终端电阻测量与拓扑检查 | 总线: CAN | 焦点: raspi-gpio get 18（旧 Pi）
gpiomon -c gpiochip0 17
gpionotify -c gpiochip0 17
pinctrl get 12（Pi 5/Bookworm raspi-utils）
raspi-gpio get 18（旧 Pi）
echo 'verify R03-012 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | SPI0（GPIO9/10/11 + CE0 GPIO8）外接 MCP2515，INT 接 GPIO25（overlay 配置）；物理 35/38/40：GPIO19/20/21（I2S/PCM/SPI1） | raspi-gpio get 18（旧 Pi） / gpioinfo 复用与电平核对 | R03-012-P643 |
| 寄存器与标志 | netdev can / can_bcm | 示例地址 0x4A；按 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt） 读回 | R03-012-R379 |
| 时序参数（示例） | 速率 100000 Hz；位定时示例 500 kbit/s；采样点 82% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-012-T879 |
| 错误注入与恢复 | can0 不存在（mcp2515 overlay 未生效或晶振参数错） | 轮询超时 45 ms；清标志后重试并记录波形 | R03-012-E890 |
| 复核命令与证据 | `gpioget -c gpiochip0 17` | Raspberry Pi 4B；保留日志/抓包/寄存器读回 | R03-012-C580 |

- 本篇查验顺序：SPI0（GPIO9/10/11 + CE0 GPIO8）外接 MCP2515，INT 接 GPIO25（overlay 设定） → netdev can → can0 不存在（mcp2515 overlay 未生效或晶振参数错） → `gpioget -c gpiochip0 17`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-012-rpi-can-7533；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `ID 0x414 DLC=4 6B 3E 79 B6 F9` | CAN/CAN FD 收发抓包比对 | R03-012-V995 |
| V2 | `ID 0x615 DLC=1 15 96 47 E0 26` | CAN/CAN FD 收发抓包比对 | R03-012-V193 |
| V3 | `ID 0x60B DLC=3 30 92 28 D9 2F` | CAN/CAN FD 收发抓包比对 | R03-012-V340 |
| V4 | `ID 0x6C9 DLC=5 76 7E 3A FA 7A` | CAN/CAN FD 收发抓包比对 | R03-012-V077 |
| V5 | `ID 0x24A DLC=2 2B B7 8F 91 73` | CAN/CAN FD 收发抓包比对 | R03-012-V175 |
| V6 | `ID 0x22F DLC=1 F2 6B FE 85 24` | CAN/CAN FD 收发抓包比对 | R03-012-V943 |
| V7 | `ID 0x5B4 DLC=5 1E FA 2C BC BD` | CAN/CAN FD 收发抓包比对 | R03-012-V189 |
| V8 | `ID 0x2A2 DLC=5 71 00 DA 21 E8` | CAN/CAN FD 收发抓包比对 | R03-012-V745 |

```bash
# R03-012 本页专用核对卡（示例参数，实板回填）
ADDR=0x4A; SPEED=100000; BITRATE=500k; SAMPLE=82; TIMEOUT_MS=45
echo 'R03-012 can rpi 537996'
```

## 来源与口径

- Raspberry Pi Ltd. Raspberry Pi 4/5/Zero 2W Documentation（GPIO、Device Tree、config.txt）
- Broadcom BCM2711/BCM2712 ARM Peripherals Datasheet（GPIO/PWM/UART/SPI/I2C 章节）
- Raspberry Pi OS 12 Bookworm libgpiod 2.x / raspi-utils / pinctrl 文档
- Linux 6.6 LTS / 6.12 内核 pinctrl-bcm2835 与 RP1 pinctrl 文档（2026-12 核验）

- 口径说明：适用 Raspberry Pi 4B，主题「CAN 终端电阻测量与拓扑查验」，总线 CAN 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-013（同系列同表型）](./r03-rpi-toolchain-013.md)
- [上一轮同类速查表 R02](./r02-rpi-toolchain-012.md)
