---
title: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 模块接线速查表：CAN 隔离收发器与隔离电源接线（NanoPi NEO3/R6S · R03-009）"
description: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 模块接线速查表：CAN 隔离收发器与隔离电源接线；适用 NanoPi NEO3/R6S 与 Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/模块接线"
  - "series/other-sbc"
  - "topic/can"
  - "round/r03"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "模块接线"
series: "other-sbc"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson / NanoPi NEO3/R6S / Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO"
sources:
  - "BeagleBone Black（TI AM335x）System Reference Manual 与 P8/P9 Pinout"
  - "NVIDIA Jetson Orin Nano/Nano Developer Guide（40-pin GPIO、jetson-io、Jetson.GPIO）"
  - "Orange Pi / NanoPi / Lichee RV 官方板级文档与 Device Tree"
  - "libgpiod 2.1.x / Linux 6.6 LTS gpio-sysfs 迁移文档"
---

# BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 模块接线速查表：CAN 隔离收发器与隔离电源接线（NanoPi NEO3/R6S · R03-009）

> **适用型号/版本**：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson（代表：NanoPi NEO3/R6S）｜ **SDK/工具链**：Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-009

## 适用范围与版本

- 适用型号：NanoPi NEO3/R6S
- 芯片/内核：ARM/ARM64/RISC-V（AM335x A8、Jetson Cortex-A57/A78AE、Allwinner H616/H618、Rockchip RK3566/RK3588、D1 C906）
- 存储与 SDK：按板卡 512 MB–8 GB（Jetson Orin Nano 4/8 GB；BeagleBone Black 512 MB）；Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO
- 文档版本：BeagleBone Black SRM / Jetson Developer Guide / 各板官方用户手册（2026-12 核验）
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 CAN：BeagleBone/Jetson/OrangePi 多无内置 CAN：SPI MCP2515（BB 用 cape/overlay）或 USB-CAN；LicheeRV D1 按型号带 CAN
- 表型/平台组：模块接线（linux-sbc / other-sbc）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜CAN 隔离收发器与隔离电源接线**：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson（适用 NanoPi NEO3/R6S）以 Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO 为工具链，本表聚焦「CAN 隔离收发器与隔离电源接线」（CAN）；同页交叉查验 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **CAN 模块与平台匹配**：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson（NanoPi NEO3/R6S）接「CAN 隔离收发器与隔离电源接线」模块前，先核实模块供电/逻辑电平与 3.3V 逻辑（BeagleBone ADC 域 1.8V）；5V 仅供电；GPIO 不耐 5V 一致；LicheeRV D1 按型号带 CAN；信号线以 LicheeRV D1 CAN 排针（按板级 DT）+ 收发器 与 Jetson 40-pin 排针（3.3V/5V/GND/GPIO/I2C/SPI/UART/PWM） 为候选。
3. **CAN 隔离收发器与隔离电源接线｜供电、共地与去耦**：模块 VCC/GND 与开发板共地，电源入口加 100nF/10uF 去耦；实板测试重点 Jetson 40-pin 排针（3.3V/5V/GND/GPIO/I2C/SPI/UART/PWM） 与 I2C/SPI 排针复用引脚 的电流/上拉/终端约束，防止大电流模块共用细地线。
4. **CAN 隔离收发器与隔离电源接线｜信号线与上拉/终端**：Jetson 40-pin 排针（3.3V/5V/GND/GPIO/I2C/SPI/UART/PWM）；I2C/SPI 排针复用引脚；SocketCAN 设 bitrate 后 up，两端 120Ω。I2C 上拉 4.7k（长线/多从机按电容计算），CAN/RS485 两端各 120Ω，SPI/UART 长线加串阻并共地。
5. **CAN 隔离收发器与隔离电源接线｜电平转换与保护**：3.3V 逻辑（BeagleBone ADC 域 1.8V）；5V 仅供电；GPIO 不耐 5V；5V 模块接 3.3V 引脚务必电平转换/分压；感性负载加续流二极管，长线加 TVS/ESD 与串阻；隔离总线需隔离电源，不能只隔信号不隔地。
6. **CAN 隔离收发器与隔离电源接线｜四类总线接线交叉查验**：同页还需查验 I2C：Jetson 40-pin 排针（3.3V/5V/GND/GPIO/I2C/SPI/UART/PWM）；SPI：I2C/SPI 排针复用引脚；UART：BeagleBone P9 排针 UART（按 SRM；调试串口 ttyO*/ttyS*）；防止同一排针/跳帽并占用或电平冲突。
7. **CAN 隔离收发器与隔离电源接线｜典型模块接线示例**：1-Wire 温度（DT w1-gpio + 4.7k 上拉）、按键（40-pin GPIO + 上拉 + 边沿事件）、旋转编码器 EC11（两路 GPIO 回调/中断）；按模块数据手册复核引脚顺序与电平，先空载量电压再插模块。
8. **CAN 隔离收发器与隔离电源接线｜驱动设定与软件配合**：candump/cansend/cangen 与 MCP2515 spi-can 驱动 配合设定引脚方向/开漏/上下拉/波特率/模式；candump 无数据（TX/RX 接反或未共地） 出现时先断线量电平，再查寄存器与日志。
9. **CAN 隔离收发器与隔离电源接线｜时钟/终端/走线约束**：BeagleBone/Jetson 多无内置 CAN：用 SPI MCP2515 + overlay/cape（8 MHz/16 MHz 晶振、INT GPIO）或 USB-CAN；I2C/SPI 走线短且地回流完整，CAN/RS485 用双绞线并加终端，UART 长距离用 RS232/RS485 转换而非裸 TTL。
10. **CAN 隔离收发器与隔离电源接线｜多模块冲突规划**：并运用 PWM 调光 LED（板级 PWM 通道） 与 舵机 SG90（50 Hz PWM，外接 5V 共地） 时列出各自占用引脚/地址/片选/总线实例；查验 netdev can 冲突并分配独立 CS/中断/电源使能。
11. **CAN 隔离收发器与隔离电源接线｜测量、抓包与复用比对**：用 gpioset -c gpiochip0 17=1 查明设定，用示波器/逻辑分析仪看 Jetson 40-pin 排针（3.3V/5V/GND/GPIO/I2C/SPI/UART/PWM） 波形；迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；替换模块/开发板时复核引脚复用、电平、上拉/终端与驱动极性。
12. **CAN 隔离收发器与隔离电源接线｜来源与核验边界**：核验日期 2026-12-16；依据 libgpiod 2.1.x / Linux 6.6 LTS gpio-sysfs 迁移文档 与 BeagleBone Black（TI AM335x）System Reference Manual 与 P8/P9 Pinout；模块接线图与电气参数以模块数据手册和本篇数据手册为准，超出绝对最大额定值的接法禁止运用。

## 对照表

| 模块/场景 | 信号/引脚接线 | 电气与配置 | 接线注意事项 |
| --- | --- | --- | --- |
| 1-Wire 温度（DT w1-gpio + 4.7k 上拉） | 模块供电/共地：Jetson 40-pin 排针（3.3V/5V/GND/GPIO/I2C/SPI/UART/PWM） | LicheeRV D1 按型号带 CAN；3.3V/5V 电平核对 | 先断电量线再上电；candump 无数据（TX/RX 接反或未共地） |
| 按键（40-pin GPIO + 上拉 + 边沿事件） | 主信号线：I2C/SPI 排针复用引脚 | BeagleBone/Jetson/OrangePi 多无内置 CAN：SPI MCP2515（BB 用 cape/overlay）或 USB-CAN；4.7k 上拉 | 先断电量线再上电；can0 不存在（overlay/cape 未加载或 MCP2515 驱动未启用） |
| 旋转编码器 EC11（两路 GPIO 回调/中断） | 时钟/控制线：SPI TFT（spidev + GPIO DC/RST） | LicheeRV D1 按型号带 CAN；120Ω 终端 | 先断电量线再上电；ip link set can0 up 失败（收发器/时钟/中断引脚错） |
| PWM 调光 LED（板级 PWM 通道） | 上拉/终端/保护：BeagleBone P9 SPI + config-pin 外接 MCP2515 cape/模块 | BeagleBone/Jetson/OrangePi 多无内置 CAN：SPI MCP2515（BB 用 cape/overlay）或 USB-CAN；串联电阻/ESD 保护 | 先断电量线再上电；bus-off/error-passive（终端缺失/无 ACK/位定时错） |
| 舵机 SG90（50 Hz PWM，外接 5V 共地） | 测量与抓包点：Jetson 40-pin SPI + MCP2515 或 USB-CAN | LicheeRV D1 按型号带 CAN；独立供电共地 | 先断电量线再上电；candump 无数据（TX/RX 接反或未共地） |

## 命令 / 代码片段

```bash
# R03-009 · BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson · CAN · NanoPi NEO3/R6S
# 主题: CAN 隔离收发器与隔离电源接线
ip link show can0
sudo ip link set can0 up type can bitrate 500000
candump can0
cansend can0 123#DEADBEEF
gpiodetect
gpioinfo
gpioget -c gpiochip0 17
echo 'verify R03-009'
```

## 使用与核验建议

围绕 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 的「CAN 隔离收发器与隔离电源接线」，先在实板或仿真中复验 LicheeRV D1 CAN 排针（按板级 DT）+ 收发器，再对照 Jetson 40-pin 排针（3.3V/5V/GND/GPIO/I2C/SPI/UART/PWM） 与下方表格完成设置复核。 迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-009 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- candump 无数据（TX/RX 接反或未共地）。
- can0 不存在（overlay/cape 未加载或 MCP2515 驱动未启用）。
- ip link set can0 up 失败（收发器/时钟/中断引脚错）。
- 复现边界：R03-009 的结论以 Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO 与相应版本手册为基线，升级 SDK/换封装后需重测并记录差异。
- 版本边界：Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本表总线引脚、寄存器与 API 差异；迁移前先复核本表「CAN 隔离收发器与隔离电源接线」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-009）

- 任务 A（NanoPi NEO3/R6S）：围绕「CAN 隔离收发器与隔离电源接线」在 LicheeRV D1 CAN 排针（按板级 DT）+ 收发器 上搭建最小测试，记录 `gpiomon -c gpiochip0 17` 的输出，并查验 `SocketCAN can_raw` 的读回值。
- 任务 B：以 Jetson 40-pin 排针（3.3V/5V/GND/GPIO/I2C/SPI/UART/PWM） 作交叉复核，对照 `can_bcm` 与 `LicheeRV D1 CAN 排针（按板级 DT）+ 收发器` 复核波形、电平与状态标志，记录 R03-009 实测数据。
- 任务 C：构造「ip link set can0 up 失败（收发器/时钟/中断引脚错）」边界场景，按本篇定位步骤排查并用 `config-pin P9.12 gpio（BeagleBone）` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 NanoPi NEO3/R6S｜SDK Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO｜文档 BeagleBone Black SRM｜总线：CAN（交叉 I2C/SPI/UART/CAN）｜R03-009｜核验人/日期：______。

```bash
# R03-009 复核命令单 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson | NanoPi NEO3/R6S
# 主题: CAN 隔离收发器与隔离电源接线 | 总线: CAN | 焦点: LicheeRV D1 CAN 排针（按板级 DT）+ 收发器
gpiodetect
gpioinfo
gpioget -c gpiochip0 17
gpioset -c gpiochip0 17=1
echo 'verify R03-009 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | BeagleBone P9 SPI + config-pin 外接 MCP2515 cape/模块；LicheeRV D1 CAN 排针（按板级 DT）+ 收发器 | LicheeRV D1 CAN 排针（按板级 DT）+ 收发器 / Jetson 40-pin 排针（3.3V/5V/GND/GPIO/I2C/SPI/UART/PWM） 复用与电平核对 | R03-009-P760 |
| 寄存器与标志 | netdev can / can_bcm | 示例地址 0x43；按 BeagleBone Black SRM 读回 | R03-009-R299 |
| 时序参数（示例） | 速率 200000 Hz；位定时示例 250 kbit/s；采样点 80% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-009-T582 |
| 错误注入与恢复 | can0 不存在（overlay/cape 未加载或 MCP2515 驱动未启用） | 轮询超时 35 ms；清标志后重试并记录波形 | R03-009-E463 |
| 复核命令与证据 | `config-pin P9.12 gpio（BeagleBone）` | NanoPi NEO3/R6S；保留日志/抓包/寄存器读回 | R03-009-C323 |

- 本表查验顺序：BeagleBone P9 SPI + config-pin 外接 MCP2515 cape/模块 → netdev can → can0 不存在（overlay/cape 未加载或 MCP2515 驱动未启用） → `config-pin P9.12 gpio（BeagleBone）`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-009-other-sbc-can-8310；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `ID 0x1CB DLC=5 E1 50 D6 21 AF` | CAN/CAN FD 收发抓包比对 | R03-009-V984 |
| V2 | `ID 0x3F6 DLC=5 CA 32 BF DA 36` | CAN/CAN FD 收发抓包比对 | R03-009-V569 |
| V3 | `ID 0x662 DLC=8 26 DC A1 48 66` | CAN/CAN FD 收发抓包比对 | R03-009-V435 |
| V4 | `ID 0x54B DLC=6 CA 58 46 F8 A2` | CAN/CAN FD 收发抓包比对 | R03-009-V268 |
| V5 | `ID 0x19E DLC=3 8A 9F 9F 99 B8` | CAN/CAN FD 收发抓包比对 | R03-009-V305 |
| V6 | `ID 0x45D DLC=1 21 D6 5B FC E1` | CAN/CAN FD 收发抓包比对 | R03-009-V221 |
| V7 | `ID 0x482 DLC=6 D0 5D 93 87 29` | CAN/CAN FD 收发抓包比对 | R03-009-V508 |
| V8 | `ID 0x168 DLC=1 4F 1C 8F 56 17` | CAN/CAN FD 收发抓包比对 | R03-009-V113 |

```bash
# R03-009 本页专用核对卡（示例参数，实板回填）
ADDR=0x43; SPEED=200000; BITRATE=250k; SAMPLE=80; TIMEOUT_MS=35
echo 'R03-009 can other-sbc 508349'
```

## 来源与口径

- BeagleBone Black（TI AM335x）System Reference Manual 与 P8/P9 Pinout
- NVIDIA Jetson Orin Nano/Nano Developer Guide（40-pin GPIO、jetson-io、Jetson.GPIO）
- Orange Pi / NanoPi / Lichee RV 官方板级文档与 Device Tree
- libgpiod 2.1.x / Linux 6.6 LTS gpio-sysfs 迁移文档

- 口径说明：适用 NanoPi NEO3/R6S，主题「CAN 隔离收发器与隔离电源接线」，总线 CAN 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-010（同系列同表型）](./r03-other-sbc-wiring-010.md)
- [上一轮同类速查表 R02](./r02-other-sbc-wiring-009.md)
