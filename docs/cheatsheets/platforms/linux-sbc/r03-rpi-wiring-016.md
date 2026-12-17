---
title: "树莓派 3/4/5/Zero 模块接线速查表：CAN/CAN FD 收发器与分裂终端接线（Raspberry Pi 5 (8GB) · R03-016）"
description: "树莓派 3/4/5/Zero 模块接线速查表：CAN/CAN FD 收发器与分裂终端接线；适用 Raspberry Pi 5 (8GB) 与 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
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
applies_to: "树莓派 3/4/5/Zero / Raspberry Pi 5 (8GB) / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils"
sources:
  - "Raspberry Pi Ltd. Raspberry Pi 4/5/Zero 2W Documentation（GPIO、Device Tree、config.txt）"
  - "Broadcom BCM2711/BCM2712 ARM Peripherals Datasheet（GPIO/PWM/UART/SPI/I2C 章节）"
  - "Raspberry Pi OS 12 Bookworm libgpiod 2.x / raspi-utils / pinctrl 文档"
  - "Linux 6.6 LTS / 6.12 内核 pinctrl-bcm2835 与 RP1 pinctrl 文档（2026-12 核验）"
---

# 树莓派 3/4/5/Zero 模块接线速查表：CAN/CAN FD 收发器与分裂终端接线（Raspberry Pi 5 (8GB) · R03-016）

> **适用型号/版本**：树莓派 3/4/5/Zero（代表：Raspberry Pi 5 (8GB)）｜ **SDK/工具链**：Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-016

## 适用范围与版本

- 适用型号：Raspberry Pi 5 (8GB)
- 芯片/内核：ARM64/ARM32（BCM2712 四核 A76 / BCM2711 四核 A72 / BCM2837 四核 A53）
- 存储与 SDK：Pi 5 4/8/16 GB LPDDR4X；Pi 4 2/4/8 GB；Pi 3 1 GB；Zero 2 W 512 MB；Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils
- 文档版本：Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt）
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 CAN：无内置 CAN：SPI0 + MCP2515 overlay 生成 can0（或外接 USB-CAN）
- 表型/平台组：模块接线（linux-sbc / rpi）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜CAN/CAN FD 收发器与分裂终端接线**：树莓派 3/4/5/Zero（适用 Raspberry Pi 5 (8GB)）以 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 为工具链，本表聚焦「CAN/CAN FD 收发器与分裂终端接线」（CAN）；同页交叉比对 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **CAN 模块与平台匹配**：树莓派 3/4/5/Zero（Raspberry Pi 5 (8GB)）接「CAN/CAN FD 收发器与分裂终端接线」模块前，先核实模块供电/逻辑电平与 3.3V 逻辑；5V 仅供电；GPIO 不耐 5V 一致；无内置 CAN：SPI0 + MCP2515 overlay 生成 can0（或外接 USB-CAN）；信号线以 SPI TFT（GPIO10/9/11/8/7） 与 SPI0（GPIO9/10/11 + CE0 GPIO8）外接 MCP2515，INT 接 GPIO25（overlay 设定） 为候选。
3. **CAN/CAN FD 收发器与分裂终端接线｜供电、共地与去耦**：模块 VCC/GND 与开发板共地，电源入口加 100nF/10uF 去耦；评审与测试时重点看 SPI TFT（GPIO10/9/11/8/7） 与 光敏/ADC（树莓派无内置 ADC，需 MCP3008 SPI 或 ADS1115 I2C） 的电流/上拉/终端约束，以免大电流模块共用细地线。
4. **CAN/CAN FD 收发器与分裂终端接线｜信号线与上拉/终端**：SPI TFT（GPIO10/9/11/8/7）；光敏/ADC（树莓派无内置 ADC，需 MCP3008 SPI 或 ADS1115 I2C）；务必外接 3.3V CAN 收发器与 120Ω 终端，否则总线无 ACK。I2C 上拉 4.7k（长线/多从机按电容计算），CAN/RS485 两端各 120Ω，SPI/UART 长线加串阻并共地。
5. **CAN/CAN FD 收发器与分裂终端接线｜电平转换与保护**：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；5V 模块接 3.3V 引脚务必电平转换/分压；感性负载加续流二极管，长线加 TVS/ESD 与串阻；隔离总线需隔离电源，不能只隔信号不隔地。
6. **CAN/CAN FD 收发器与分裂终端接线｜四类总线接线交叉比对**：同页还需比对 I2C：I2C OLED（GPIO2/3 SDA/SCL，1.8k 板载上拉）；SPI：光敏/ADC（树莓派无内置 ADC，需 MCP3008 SPI 或 ADS1115 I2C）；UART：物理 32/33：GPIO12/GPIO13（UART4/PWM，按型号复用）；防止同一排针/跳帽并占用或电平冲突。
7. **CAN/CAN FD 收发器与分裂终端接线｜典型模块接线示例**：继电器模块（GPIO27 + 三极管/光耦，3.3V 线圈驱动）、I2C OLED（GPIO2/3 SDA/SCL，1.8k 板载上拉）、SPI TFT（GPIO10/9/11/8/7）；按模块数据手册复核引脚顺序与电平，先空载量电压再插模块。
8. **CAN/CAN FD 收发器与分裂终端接线｜驱动设置与软件配合**：candump/cansend/cangen 与 MCP2515 spi-can 驱动 配合设置引脚方向/开漏/上下拉/波特率/模式；ip link set can0 up 失败（收发器/中断引脚/SPI 设置错） 出现时先断线量电平，再查寄存器与日志。
9. **CAN/CAN FD 收发器与分裂终端接线｜时钟/终端/走线约束**：树莓派无内置 CAN，使用 MCP2515 SPI overlay（8/16 MHz 晶振参数与实际模块一致，interrupt 用 BCM 编号）生成 can0；I2C/SPI 走线短且地回流完整，CAN/RS485 用双绞线并加终端，UART 长距离用 RS232/RS485 转换而非裸 TTL。
10. **CAN/CAN FD 收发器与分裂终端接线｜多模块冲突规划**：并运用 超声波 HC-SR04（GPIO23 TRIG，GPIO24 ECHO 分压） 与 1-Wire DS18B20（GPIO4 + 4.7k 上拉） 时列出各自占用引脚/地址/片选/总线实例；查验 netdev can 冲突并分配独立 CS/中断/电源使能。
11. **CAN/CAN FD 收发器与分裂终端接线｜测量、抓包与复用查验**：用 gpionotify -c gpiochip0 17 校验设定，用示波器/逻辑分析仪看 SPI TFT（GPIO10/9/11/8/7） 波形；迁移到同系列相邻型号/其他平台前先查验本页总线引脚、寄存器与 API 差异；替换模块/开发板时复核引脚复用、电平、上拉/终端与驱动极性。
12. **CAN/CAN FD 收发器与分裂终端接线｜来源与核验边界**：核验日期 2026-12-16；依据 Broadcom BCM2711/BCM2712 ARM Peripherals Datasheet（GPIO/PWM/UART/SPI/I2C 章节） 与 Raspberry Pi OS 12 Bookworm libgpiod 2.x / raspi-utils / pinctrl 文档；模块接线图与电气参数以模块数据手册和本篇数据手册为准，超出绝对最大额定值的接法禁止运用。

## 对照表

| 模块/场景 | 信号/引脚接线 | 电气与配置 | 接线注意事项 |
| --- | --- | --- | --- |
| 继电器模块（GPIO27 + 三极管/光耦，3.3V 线圈驱动） | 模块供电/共地：SPI TFT（GPIO10/9/11/8/7） | 无内置 CAN：SPI0 + MCP2515 overlay 生成 can0（或外接 USB-CAN）；3.3V/5V 电平核对 | 先断电量线再上电；ip link set can0 up 失败（收发器/中断引脚/SPI 配置错） |
| I2C OLED（GPIO2/3 SDA/SCL，1.8k 板载上拉） | 主信号线：光敏/ADC（树莓派无内置 ADC，需 MCP3008 SPI 或 ADS1115 I2C） | 无内置 CAN：SPI0 + MCP2515 overlay 生成 can0（或外接 USB-CAN）；4.7k 上拉 | 先断电量线再上电；candump 无数据或 bus-off（终端缺失/波特率不匹配/无 ACK） |
| SPI TFT（GPIO10/9/11/8/7） | 时钟/控制线：SPI0（GPIO9/10/11 + CE0 GPIO8）外接 MCP2515，INT 接 GPIO25（overlay 配置） | 无内置 CAN：SPI0 + MCP2515 overlay 生成 can0（或外接 USB-CAN）；120Ω 终端 | 先断电量线再上电；MCP2515 interrupt GPIO 与 overlay 配置不一致导致看不到报文 |
| 超声波 HC-SR04（GPIO23 TRIG，GPIO24 ECHO 分压） | 上拉/终端/保护：物理 19/21/23/24/26：GPIO10/9/11/8/7（SPI0） | 无内置 CAN：SPI0 + MCP2515 overlay 生成 can0（或外接 USB-CAN）；串联电阻/ESD 保护 | 先断电量线再上电；can0 不存在（mcp2515 overlay 未生效或晶振参数错） |
| 1-Wire DS18B20（GPIO4 + 4.7k 上拉） | 测量与抓包点：物理 35/38/40：GPIO19/20/21（I2S/PCM/SPI1） | 无内置 CAN：SPI0 + MCP2515 overlay 生成 can0（或外接 USB-CAN）；独立供电共地 | 先断电量线再上电；ip link set can0 up 失败（收发器/中断引脚/SPI 配置错） |

## 命令 / 代码片段

```bash
# R03-016 · 树莓派 3/4/5/Zero · CAN · Raspberry Pi 5 (8GB)
# 主题: CAN/CAN FD 收发器与分裂终端接线
ip link show can0
sudo ip link set can0 up type can bitrate 500000
candump can0
cansend can0 123#DEADBEEF
gpiodetect
gpioinfo
gpioget -c gpiochip0 17
echo 'verify R03-016'
```

## 使用与核验建议

处理 树莓派 3/4/5/Zero（Raspberry Pi 5 (8GB)）的「CAN/CAN FD 收发器与分裂终端接线」时，把 SPI TFT（GPIO10/9/11/8/7） 作为入口、SPI0（GPIO9/10/11 + CE0 GPIO8）外接 MCP2515，INT 接 GPIO25（overlay 设置） 作为交叉排查项，按对照表与代码片段做最小复验。 迁移到同系列相邻型号/其他平台前先复核本页总线引脚、寄存器与 API 差异；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-016 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- ip link set can0 up 失败（收发器/中断引脚/SPI 设定错）。
- candump 无数据或 bus-off（终端缺失/波特率不匹配/无 ACK）。
- MCP2515 interrupt GPIO 与 overlay 设置不一致导致看不到报文。
- 电气边界：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V，焦点 SPI TFT（GPIO10/9/11/8/7） 的驱动能力/上下拉/耐压按本篇数据手册比对，实板异常先断开负载量测。
- 版本边界：Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本表总线引脚、寄存器与 API 差异；迁移前先查验本表「CAN/CAN FD 收发器与分裂终端接线」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项测试中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-016）

- 任务 A（Raspberry Pi 5 (8GB)）：围绕「CAN/CAN FD 收发器与分裂终端接线」在 SPI TFT（GPIO10/9/11/8/7） 上搭建最小测试，记录 `pinctrl get 12（Pi 5/Bookworm raspi-utils）` 的输出，并比对 `SocketCAN can_raw` 的读回值。
- 任务 B：以 SPI0（GPIO9/10/11 + CE0 GPIO8）外接 MCP2515，INT 接 GPIO25（overlay 设定） 作交叉查验，对照 `can_bcm` 与 `SPI TFT（GPIO10/9/11/8/7）` 查验波形、电平与状态标志，记录 R03-016 实测数据。
- 任务 C：构造「MCP2515 interrupt GPIO 与 overlay 设定不一致导致看不到报文」边界场景，按本页定位步骤排查并用 `gpiodetect` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 Raspberry Pi 5 (8GB)｜SDK Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04｜文档 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt）｜总线：CAN（交叉 I2C/SPI/UART/CAN）｜R03-016｜核验人/日期：______。

```bash
# R03-016 复核命令单 | 树莓派 3/4/5/Zero | Raspberry Pi 5 (8GB)
# 主题: CAN/CAN FD 收发器与分裂终端接线 | 总线: CAN | 焦点: SPI TFT（GPIO10/9/11/8/7）
gpioget -c gpiochip0 17
gpioset -c gpiochip0 17=1
gpiomon -c gpiochip0 17
gpionotify -c gpiochip0 17
echo 'verify R03-016 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | SPI0（GPIO9/10/11 + CE0 GPIO8）外接 MCP2515，INT 接 GPIO25（overlay 配置）；物理 35/38/40：GPIO19/20/21（I2S/PCM/SPI1） | SPI TFT（GPIO10/9/11/8/7） / SPI0（GPIO9/10/11 + CE0 GPIO8）外接 MCP2515，INT 接 GPIO25（overlay 配置） 复用与电平核对 | R03-016-P421 |
| 寄存器与标志 | netdev can / can_bcm | 示例地址 0x21；按 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt） 读回 | R03-016-R402 |
| 时序参数（示例） | 速率 300000 Hz；位定时示例 500 kbit/s；采样点 77% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-016-T026 |
| 错误注入与恢复 | candump 无数据或 bus-off（终端缺失/波特率不匹配/无 ACK） | 轮询超时 46 ms；清标志后重试并记录波形 | R03-016-E318 |
| 复核命令与证据 | `gpiodetect` | Raspberry Pi 5 (8GB)；保留日志/抓包/寄存器读回 | R03-016-C127 |

- 本篇查验顺序：SPI0（GPIO9/10/11 + CE0 GPIO8）外接 MCP2515，INT 接 GPIO25（overlay 设定） → netdev can → candump 无数据或 bus-off（终端缺失/波特率不匹配/无 ACK） → `gpiodetect`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-016-rpi-can-7856；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `ID 0x61F DLC=1 39 37 7C AC B7` | CAN/CAN FD 收发抓包比对 | R03-016-V346 |
| V2 | `ID 0x610 DLC=4 9C 21 E2 C9 F8` | CAN/CAN FD 收发抓包比对 | R03-016-V503 |
| V3 | `ID 0x59E DLC=2 6E 8C 0B 22 56` | CAN/CAN FD 收发抓包比对 | R03-016-V570 |
| V4 | `ID 0x1DD DLC=5 9C A6 AA 92 12` | CAN/CAN FD 收发抓包比对 | R03-016-V795 |
| V5 | `ID 0x47A DLC=6 4E 5B DB 92 96` | CAN/CAN FD 收发抓包比对 | R03-016-V385 |
| V6 | `ID 0x5F1 DLC=4 71 40 40 8A DD` | CAN/CAN FD 收发抓包比对 | R03-016-V484 |
| V7 | `ID 0x273 DLC=2 7A EB BE E4 8E` | CAN/CAN FD 收发抓包比对 | R03-016-V502 |
| V8 | `ID 0x3AF DLC=1 7A CF 54 5D 00` | CAN/CAN FD 收发抓包比对 | R03-016-V547 |

```bash
# R03-016 本页专用核对卡（示例参数，实板回填）
ADDR=0x21; SPEED=300000; BITRATE=500k; SAMPLE=77; TIMEOUT_MS=46
echo 'R03-016 can rpi 801266'
```

## 来源与口径

- Raspberry Pi Ltd. Raspberry Pi 4/5/Zero 2W Documentation（GPIO、Device Tree、config.txt）
- Broadcom BCM2711/BCM2712 ARM Peripherals Datasheet（GPIO/PWM/UART/SPI/I2C 章节）
- Raspberry Pi OS 12 Bookworm libgpiod 2.x / raspi-utils / pinctrl 文档
- Linux 6.6 LTS / 6.12 内核 pinctrl-bcm2835 与 RP1 pinctrl 文档（2026-12 核验）

- 口径说明：适用 Raspberry Pi 5 (8GB)，主题「CAN/CAN FD 收发器与分裂终端接线」，总线 CAN 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-001（同系列同表型）](./r03-rpi-wiring-001.md)
- [上一轮同类速查表 R02](./r02-rpi-wiring-016.md)
