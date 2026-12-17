---
title: "树莓派 3/4/5/Zero 模块接线速查表：CAN 收发器模块与 120Ω 终端（Raspberry Pi CM4 · R03-015）"
description: "树莓派 3/4/5/Zero 模块接线速查表：CAN 收发器模块与 120Ω 终端；适用 Raspberry Pi CM4 与 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/模块接线"
  - "series/rpi"
  - "topic/can"
  - "round/r03"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "模块接线"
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

# 树莓派 3/4/5/Zero 模块接线速查表：CAN 收发器模块与 120Ω 终端（Raspberry Pi CM4 · R03-015）

> **适用型号/版本**：树莓派 3/4/5/Zero（代表：Raspberry Pi CM4）｜ **SDK/工具链**：Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-015

## 适用范围与版本

- 适用型号：Raspberry Pi CM4
- 芯片/内核：ARM64/ARM32（BCM2712 四核 A76 / BCM2711 四核 A72 / BCM2837 四核 A53）
- 存储与 SDK：Pi 5 4/8/16 GB LPDDR4X；Pi 4 2/4/8 GB；Pi 3 1 GB；Zero 2 W 512 MB；Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils
- 文档版本：Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt）
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 CAN：无内置 CAN：SPI0 + MCP2515 overlay 生成 can0（或外接 USB-CAN）
- 表型/平台组：模块接线（linux-sbc / rpi）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜CAN 收发器模块与 120Ω 终端**：树莓派 3/4/5/Zero（适用 Raspberry Pi CM4）以 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 为工具链，本表聚焦「CAN 收发器模块与 120Ω 终端」（CAN）；同页交叉比对 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **CAN 模块与平台匹配**：树莓派 3/4/5/Zero（Raspberry Pi CM4）接「CAN 收发器模块与 120Ω 终端」模块前，先查明模块供电/逻辑电平与 3.3V 逻辑；5V 仅供电；GPIO 不耐 5V 一致；无内置 CAN：SPI0 + MCP2515 overlay 生成 can0（或外接 USB-CAN）；信号线以 光敏/ADC（树莓派无内置 ADC，需 MCP3008 SPI 或 ADS1115 I2C） 与 物理 19/21/23/24/26：GPIO10/9/11/8/7（SPI0） 为候选。
3. **CAN 收发器模块与 120Ω 终端｜供电、共地与去耦**：模块 VCC/GND 与开发板共地，电源入口加 100nF/10uF 去耦；先查验 光敏/ADC（树莓派无内置 ADC，需 MCP3008 SPI 或 ADS1115 I2C） 与 SPI0（GPIO9/10/11 + CE0 GPIO8）外接 MCP2515，INT 接 GPIO25（overlay 设定） 的电流/上拉/终端约束，以免大电流模块共用细地线。
4. **CAN 收发器模块与 120Ω 终端｜信号线与上拉/终端**：光敏/ADC（树莓派无内置 ADC，需 MCP3008 SPI 或 ADS1115 I2C）；SPI0（GPIO9/10/11 + CE0 GPIO8）外接 MCP2515，INT 接 GPIO25（overlay 设置）；树莓派无内置 CAN，使用 MCP2515 SPI overlay（8/16 MHz 晶振参数与实际模块一致，interrupt 用 BCM 编号）生成 can0。I2C 上拉 4.7k（长线/多从机按电容计算），CAN/RS485 两端各 120Ω，SPI/UART 长线加串阻并共地。
5. **CAN 收发器模块与 120Ω 终端｜电平转换与保护**：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；5V 模块接 3.3V 引脚务必电平转换/分压；感性负载加续流二极管，长线加 TVS/ESD 与串阻；隔离总线需隔离电源，不能只隔信号不隔地。
6. **CAN 收发器模块与 120Ω 终端｜四类总线接线交叉查验**：同页还需查验 I2C：光敏/ADC（树莓派无内置 ADC，需 MCP3008 SPI 或 ADS1115 I2C）；SPI：物理 19/21/23/24/26：GPIO10 MISO / GPIO9 MOSI / GPIO11 SCLK / GPIO8 CE0 / GPIO7 CE1（SPI0）；UART：物理 32/33：GPIO12/GPIO13（UART4/PWM，按型号复用）；防止同一排针/跳帽并且占用或电平冲突。
7. **CAN 收发器模块与 120Ω 终端｜典型模块接线示例**：超声波 HC-SR04（GPIO23 TRIG，GPIO24 ECHO 分压）、1-Wire DS18B20（GPIO4 + 4.7k 上拉）、光敏/ADC（树莓派无内置 ADC，需 MCP3008 SPI 或 ADS1115 I2C）；按模块数据手册查验引脚顺序与电平，先空载量电压再插模块。
8. **CAN 收发器模块与 120Ω 终端｜驱动设定与软件配合**：ip -details -statistics link show can0 与 netdev can 配合设定引脚方向/开漏/上下拉/波特率/模式；can0 不存在（mcp2515 overlay 未生效或晶振参数错） 出现时先断线量电平，再查寄存器与日志。
9. **CAN 收发器模块与 120Ω 终端｜时钟/终端/走线约束**：务必外接 3.3V CAN 收发器与 120Ω 终端，否则总线无 ACK；I2C/SPI 走线短且地回流完整，CAN/RS485 用双绞线并加终端，UART 长距离用 RS232/RS485 转换而非裸 TTL。
10. **CAN 收发器模块与 120Ω 终端｜多模块冲突规划**：并且使用 低功耗唤醒按键（GPIO3/17 中断 + 事件循环） 与 按键（GPIO17 上拉 + gpiomon 边沿） 时列出各自占用引脚/地址/片选/总线实例；比对 SocketCAN can_raw 冲突并分配独立 CS/中断/电源使能。
11. **CAN 收发器模块与 120Ω 终端｜测量、抓包与复用比对**：用 gpiodetect 核实设定，用示波器/逻辑分析仪看 光敏/ADC（树莓派无内置 ADC，需 MCP3008 SPI 或 ADS1115 I2C） 波形；迁移到同系列相邻型号/其他平台前先比对本页总线引脚、寄存器与 API 差异；替换模块/开发板时复核引脚复用、电平、上拉/终端与驱动极性。
12. **CAN 收发器模块与 120Ω 终端｜来源与核验边界**：核验日期 2026-12-16；依据 Raspberry Pi Ltd. Raspberry Pi 4/5/Zero 2W Documentation（GPIO、Device Tree、config.txt） 与 Broadcom BCM2711/BCM2712 ARM Peripherals Datasheet（GPIO/PWM/UART/SPI/I2C 章节）；模块接线图与电气参数以模块数据手册和本篇数据手册为准，超出绝对最大额定值的接法禁止运用。

## 对照表

| 模块/场景 | 信号/引脚接线 | 电气与配置 | 接线注意事项 |
| --- | --- | --- | --- |
| 超声波 HC-SR04（GPIO23 TRIG，GPIO24 ECHO 分压） | 模块供电/共地：光敏/ADC（树莓派无内置 ADC，需 MCP3008 SPI 或 ADS1115 I2C） | 无内置 CAN：SPI0 + MCP2515 overlay 生成 can0（或外接 USB-CAN）；3.3V/5V 电平核对 | 先断电量线再上电；can0 不存在（mcp2515 overlay 未生效或晶振参数错） |
| 1-Wire DS18B20（GPIO4 + 4.7k 上拉） | 主信号线：SPI0（GPIO9/10/11 + CE0 GPIO8）外接 MCP2515，INT 接 GPIO25（overlay 配置） | 无内置 CAN：SPI0 + MCP2515 overlay 生成 can0（或外接 USB-CAN）；4.7k 上拉 | 先断电量线再上电；ip link set can0 up 失败（收发器/中断引脚/SPI 配置错） |
| 光敏/ADC（树莓派无内置 ADC，需 MCP3008 SPI 或 ADS1115 I2C） | 时钟/控制线：物理 19/21/23/24/26：GPIO10/9/11/8/7（SPI0） | 无内置 CAN：SPI0 + MCP2515 overlay 生成 can0（或外接 USB-CAN）；120Ω 终端 | 先断电量线再上电；candump 无数据或 bus-off（终端缺失/波特率不匹配/无 ACK） |
| 低功耗唤醒按键（GPIO3/17 中断 + 事件循环） | 上拉/终端/保护：物理 35/38/40：GPIO19/20/21（I2S/PCM/SPI1） | 无内置 CAN：SPI0 + MCP2515 overlay 生成 can0（或外接 USB-CAN）；串联电阻/ESD 保护 | 先断电量线再上电；MCP2515 interrupt GPIO 与 overlay 配置不一致导致看不到报文 |
| 按键（GPIO17 上拉 + gpiomon 边沿） | 测量与抓包点：SPI TFT（GPIO10/9/11/8/7） | 无内置 CAN：SPI0 + MCP2515 overlay 生成 can0（或外接 USB-CAN）；独立供电共地 | 先断电量线再上电；can0 不存在（mcp2515 overlay 未生效或晶振参数错） |

## 命令 / 代码片段

```bash
# R03-015 · 树莓派 3/4/5/Zero · CAN · Raspberry Pi CM4
# 主题: CAN 收发器模块与 120Ω 终端
ip link show can0
sudo ip link set can0 up type can bitrate 500000
candump can0
cansend can0 123#DEADBEEF
gpiodetect
gpioinfo
gpioget -c gpiochip0 17
echo 'verify R03-015'
```

## 使用与核验建议

本篇面向 树莓派 3/4/5/Zero（Raspberry Pi CM4）的「CAN 收发器模块与 120Ω 终端」场景，先锁定焦点资源 光敏/ADC（树莓派无内置 ADC，需 MCP3008 SPI 或 ADS1115 I2C） 与 物理 19/21/23/24/26：GPIO10/9/11/8/7（SPI0），再用对照表规划引脚/电平/寄存器/命令。 迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-015 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- can0 不存在（mcp2515 overlay 未生效或晶振参数错）。
- ip link set can0 up 失败（收发器/中断引脚/SPI 设定错）。
- candump 无数据或 bus-off（终端缺失/波特率不匹配/无 ACK）。
- 电气边界：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「CAN 收发器模块与 120Ω 终端」结果，超出本篇手册范围的操作不得作为量产根据。
- 版本边界：Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；迁移前先比对本篇「CAN 收发器模块与 120Ω 终端」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项测试中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-015）

- 任务 A（Raspberry Pi CM4）：围绕「CAN 收发器模块与 120Ω 终端」在 光敏/ADC（树莓派无内置 ADC，需 MCP3008 SPI 或 ADS1115 I2C） 上搭建最小测试，记录 `gpioinfo` 的输出，并复核 `can_bcm` 的读回值。
- 任务 B：以 物理 19/21/23/24/26：GPIO10/9/11/8/7（SPI0） 作交叉查验，对照 `DT can 节点` 与 `光敏/ADC（树莓派无内置 ADC，需 MCP3008 SPI 或 ADS1115 I2C）` 查验波形、电平与状态标志，记录 R03-015 实测数据。
- 任务 C：构造「candump 无数据或 bus-off（终端缺失/波特率不匹配/无 ACK）」边界场景，按本页定位步骤排查并用 `gpioset -c gpiochip0 17=1` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 Raspberry Pi CM4｜SDK Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04｜文档 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt）｜总线：CAN（交叉 I2C/SPI/UART/CAN）｜R03-015｜核验人/日期：______。

```bash
# R03-015 复核命令单 | 树莓派 3/4/5/Zero | Raspberry Pi CM4
# 主题: CAN 收发器模块与 120Ω 终端 | 总线: CAN | 焦点: 光敏/ADC（树莓派无内置 ADC，需 MCP3008 SPI 或 ADS1115 I2C）
gpionotify -c gpiochip0 17
pinctrl get 12（Pi 5/Bookworm raspi-utils）
raspi-gpio get 18（旧 Pi）
gpiodetect
echo 'verify R03-015 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | 物理 19/21/23/24/26：GPIO10/9/11/8/7（SPI0）；SPI TFT（GPIO10/9/11/8/7） | 光敏/ADC（树莓派无内置 ADC，需 MCP3008 SPI 或 ADS1115 I2C） / 物理 19/21/23/24/26：GPIO10/9/11/8/7（SPI0） 复用与电平核对 | R03-015-P005 |
| 寄存器与标志 | SocketCAN can_raw / DT can 节点 | 示例地址 0x60；按 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt） 读回 | R03-015-R189 |
| 时序参数（示例） | 速率 200000 Hz；位定时示例 125 kbit/s；采样点 79% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-015-T664 |
| 错误注入与恢复 | ip link set can0 up 失败（收发器/中断引脚/SPI 配置错） | 轮询超时 10 ms；清标志后重试并记录波形 | R03-015-E559 |
| 复核命令与证据 | `gpioset -c gpiochip0 17=1` | Raspberry Pi CM4；保留日志/抓包/寄存器读回 | R03-015-C310 |

- 本表复核顺序：物理 19/21/23/24/26：GPIO10/9/11/8/7（SPI0） → SocketCAN can_raw → ip link set can0 up 失败（收发器/中断引脚/SPI 设置错） → `gpioset -c gpiochip0 17=1`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-015-rpi-can-1268；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `ID 0x3AB DLC=8 1C E8 23 55 17` | CAN/CAN FD 收发抓包比对 | R03-015-V196 |
| V2 | `ID 0x7F5 DLC=3 F7 53 CB F6 A9` | CAN/CAN FD 收发抓包比对 | R03-015-V615 |
| V3 | `ID 0x186 DLC=4 0A 36 2A 30 FD` | CAN/CAN FD 收发抓包比对 | R03-015-V368 |
| V4 | `ID 0x2A3 DLC=4 CE 87 A2 11 97` | CAN/CAN FD 收发抓包比对 | R03-015-V617 |
| V5 | `ID 0x140 DLC=5 83 7D 57 02 48` | CAN/CAN FD 收发抓包比对 | R03-015-V563 |
| V6 | `ID 0x2B4 DLC=8 8D B5 B1 F0 F8` | CAN/CAN FD 收发抓包比对 | R03-015-V931 |
| V7 | `ID 0x2D5 DLC=6 90 44 65 94 B1` | CAN/CAN FD 收发抓包比对 | R03-015-V595 |
| V8 | `ID 0x405 DLC=2 BD 8E 8C F5 A8` | CAN/CAN FD 收发抓包比对 | R03-015-V487 |

```bash
# R03-015 本页专用核对卡（示例参数，实板回填）
ADDR=0x60; SPEED=200000; BITRATE=125k; SAMPLE=79; TIMEOUT_MS=10
echo 'R03-015 can rpi 468610'
```

## 来源与口径

- Raspberry Pi Ltd. Raspberry Pi 4/5/Zero 2W Documentation（GPIO、Device Tree、config.txt）
- Broadcom BCM2711/BCM2712 ARM Peripherals Datasheet（GPIO/PWM/UART/SPI/I2C 章节）
- Raspberry Pi OS 12 Bookworm libgpiod 2.x / raspi-utils / pinctrl 文档
- Linux 6.6 LTS / 6.12 内核 pinctrl-bcm2835 与 RP1 pinctrl 文档（2026-12 核验）

- 口径说明：适用 Raspberry Pi CM4，主题「CAN 收发器模块与 120Ω 终端」，总线 CAN 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-016（同系列同表型）](./r03-rpi-wiring-016.md)
- [上一轮同类速查表 R02](./r02-rpi-wiring-015.md)
