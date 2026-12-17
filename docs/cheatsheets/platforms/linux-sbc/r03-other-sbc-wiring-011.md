---
title: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 模块接线速查表：CAN 分支拓扑与终端电阻测量（BeagleBone Black（AM335x） · R03-011）"
description: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 模块接线速查表：CAN 分支拓扑与终端电阻测量；适用 BeagleBone Black（AM335x） 与 Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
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
applies_to: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson / BeagleBone Black（AM335x） / Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO"
sources:
  - "BeagleBone Black（TI AM335x）System Reference Manual 与 P8/P9 Pinout"
  - "NVIDIA Jetson Orin Nano/Nano Developer Guide（40-pin GPIO、jetson-io、Jetson.GPIO）"
  - "Orange Pi / NanoPi / Lichee RV 官方板级文档与 Device Tree"
  - "libgpiod 2.1.x / Linux 6.6 LTS gpio-sysfs 迁移文档"
---

# BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 模块接线速查表：CAN 分支拓扑与终端电阻测量（BeagleBone Black（AM335x） · R03-011）

> **适用型号/版本**：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson（代表：BeagleBone Black（AM335x））｜ **SDK/工具链**：Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-011

## 适用范围与版本

- 适用型号：BeagleBone Black（AM335x）
- 芯片/内核：ARM/ARM64/RISC-V（AM335x A8、Jetson Cortex-A57/A78AE、Allwinner H616/H618、Rockchip RK3566/RK3588、D1 C906）
- 存储与 SDK：按板卡 512 MB–8 GB（Jetson Orin Nano 4/8 GB；BeagleBone Black 512 MB）；Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO
- 文档版本：BeagleBone Black SRM / Jetson Developer Guide / 各板官方用户手册（2026-12 核验）
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 CAN：BeagleBone/Jetson/OrangePi 多无内置 CAN：SPI MCP2515（BB 用 cape/overlay）或 USB-CAN；LicheeRV D1 按型号带 CAN
- 表型/平台组：模块接线（linux-sbc / other-sbc）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜CAN 分支拓扑与终端电阻测量**：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson（适用 BeagleBone Black（AM335x））以 Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO 为工具链，本表聚焦「CAN 分支拓扑与终端电阻测量」（CAN）；同页交叉复核 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **CAN 模块与平台匹配**：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson（BeagleBone Black（AM335x））接「CAN 分支拓扑与终端电阻测量」模块前，先查明模块供电/逻辑电平与 3.3V 逻辑（BeagleBone ADC 域 1.8V）；5V 仅供电；GPIO 不耐 5V 一致；BeagleBone/Jetson/OrangePi 多无内置 CAN：SPI MCP2515（BB 用 cape/overlay）或 USB-CAN；信号线以 Jetson 40-pin SPI + MCP2515 或 USB-CAN 与 BeagleBone P9 排针（46-pin，3.3V/5V/GND/GPIO/PWM/I2C/SPI） 为候选。
3. **CAN 分支拓扑与终端电阻测量｜供电、共地与去耦**：模块 VCC/GND 与开发板共地，电源入口加 100nF/10uF 去耦；先比对 BeagleBone P9 排针（46-pin，3.3V/5V/GND/GPIO/PWM/I2C/SPI） 与 Jetson 40-pin 排针（3.3V/5V/GND/GPIO/I2C/SPI/UART/PWM） 的电流/上拉/终端约束，防止大电流模块共用细地线。
4. **CAN 分支拓扑与终端电阻测量｜信号线与上拉/终端**：BeagleBone P9 排针（46-pin，3.3V/5V/GND/GPIO/PWM/I2C/SPI）；Jetson 40-pin 排针（3.3V/5V/GND/GPIO/I2C/SPI/UART/PWM）；D1 型号按 DT 启用。I2C 上拉 4.7k（长线/多从机按电容计算），CAN/RS485 两端各 120Ω，SPI/UART 长线加串阻并共地。
5. **CAN 分支拓扑与终端电阻测量｜电平转换与保护**：3.3V 逻辑（BeagleBone ADC 域 1.8V）；5V 仅供电；GPIO 不耐 5V；5V 模块接 3.3V 引脚务必电平转换/分压；感性负载加续流二极管，长线加 TVS/ESD 与串阻；隔离总线需隔离电源，不能只隔信号不隔地。
6. **CAN 分支拓扑与终端电阻测量｜四类总线接线交叉查验**：同页还需查验 I2C：BeagleBone P9 排针（46-pin，3.3V/5V/GND/GPIO/PWM/I2C/SPI）；SPI：Jetson 40-pin 排针（3.3V/5V/GND/GPIO/I2C/SPI/UART/PWM）；UART：OrangePi/NanoPi/LicheeRV 调试串口（ttyS0/ttyS* 按 DT）；以免同一排针/跳帽并且占用或电平冲突。
7. **CAN 分支拓扑与终端电阻测量｜典型模块接线示例**：无源蜂鸣器（PWM/GPIO 方波）、继电器模块（GPIO + 三极管/光耦）、I2C OLED（i2c-dev，先用 i2cdetect 找总线）；按模块数据手册比对引脚顺序与电平，先空载量电压再插模块。
8. **CAN 分支拓扑与终端电阻测量｜驱动设定与软件配合**：socket(PF_CAN, SOCK_RAW, CAN_RAW) 与 SocketCAN can_raw 配合设定引脚方向/开漏/上下拉/波特率/模式；can0 不存在（overlay/cape 未加载或 MCP2515 驱动未启用） 出现时先断线量电平，再查寄存器与日志。
9. **CAN 分支拓扑与终端电阻测量｜时钟/终端/走线约束**：SocketCAN 设 bitrate 后 up，两端 120Ω；I2C/SPI 走线短且地回流完整，CAN/RS485 用双绞线并加终端，UART 长距离用 RS232/RS485 转换而非裸 TTL。
10. **CAN 分支拓扑与终端电阻测量｜多模块冲突规划**：并使用 SPI TFT（spidev + GPIO DC/RST） 与 超声波 HC-SR04（GPIO + 分压） 时列出各自占用引脚/地址/片选/总线实例；比对 can_bcm 冲突并分配独立 CS/中断/电源使能。
11. **CAN 分支拓扑与终端电阻测量｜测量、抓包与复用查验**：用 gpiodetect 核实设置，用示波器/逻辑分析仪看 BeagleBone P9 排针（46-pin，3.3V/5V/GND/GPIO/PWM/I2C/SPI） 波形；迁移到同系列相邻型号/其他平台前先查验本篇总线引脚、寄存器与 API 差异；替换模块/开发板时复核引脚复用、电平、上拉/终端与驱动极性。
12. **CAN 分支拓扑与终端电阻测量｜来源与核验边界**：核验日期 2026-12-16；根据 BeagleBone Black（TI AM335x）System Reference Manual 与 P8/P9 Pinout 与 NVIDIA Jetson Orin Nano/Nano Developer Guide（40-pin GPIO、jetson-io、Jetson.GPIO）；模块接线图与电气参数以模块数据手册和本篇数据手册为准，超出绝对最大额定值的接法禁止运用。

## 对照表

| 模块/场景 | 信号/引脚接线 | 电气与配置 | 接线注意事项 |
| --- | --- | --- | --- |
| 无源蜂鸣器（PWM/GPIO 方波） | 模块供电/共地：BeagleBone P9 排针（46-pin，3.3V/5V/GND/GPIO/PWM/I2C/SPI） | LicheeRV D1 按型号带 CAN；3.3V/5V 电平核对 | 先断电量线再上电；can0 不存在（overlay/cape 未加载或 MCP2515 驱动未启用） |
| 继电器模块（GPIO + 三极管/光耦） | 主信号线：Jetson 40-pin 排针（3.3V/5V/GND/GPIO/I2C/SPI/UART/PWM） | BeagleBone/Jetson/OrangePi 多无内置 CAN：SPI MCP2515（BB 用 cape/overlay）或 USB-CAN；4.7k 上拉 | 先断电量线再上电；ip link set can0 up 失败（收发器/时钟/中断引脚错） |
| I2C OLED（i2c-dev，先用 i2cdetect 找总线） | 时钟/控制线：I2C/SPI 排针复用引脚 | LicheeRV D1 按型号带 CAN；120Ω 终端 | 先断电量线再上电；bus-off/error-passive（终端缺失/无 ACK/位定时错） |
| SPI TFT（spidev + GPIO DC/RST） | 上拉/终端/保护：SPI TFT（spidev + GPIO DC/RST） | BeagleBone/Jetson/OrangePi 多无内置 CAN：SPI MCP2515（BB 用 cape/overlay）或 USB-CAN；串联电阻/ESD 保护 | 先断电量线再上电；candump 无数据（TX/RX 接反或未共地） |
| 超声波 HC-SR04（GPIO + 分压） | 测量与抓包点：BeagleBone P9 SPI + config-pin 外接 MCP2515 cape/模块 | LicheeRV D1 按型号带 CAN；独立供电共地 | 先断电量线再上电；can0 不存在（overlay/cape 未加载或 MCP2515 驱动未启用） |

## 命令 / 代码片段

```bash
# R03-011 · BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson · CAN · BeagleBone Black（AM335x）
# 主题: CAN 分支拓扑与终端电阻测量
ip link show can0
sudo ip link set can0 up type can bitrate 500000
candump can0
cansend can0 123#DEADBEEF
gpiodetect
gpioinfo
gpioget -c gpiochip0 17
echo 'verify R03-011'
```

## 使用与核验建议

本页面向 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson（BeagleBone Black（AM335x））的「CAN 分支拓扑与终端电阻测量」场景，先锁定焦点资源 Jetson 40-pin SPI + MCP2515 或 USB-CAN 与 BeagleBone P9 排针（46-pin，3.3V/5V/GND/GPIO/PWM/I2C/SPI），再用对照表规划引脚/电平/寄存器/命令。 迁移到同系列相邻型号/其他平台前先查验本页总线引脚、寄存器与 API 差异；推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-011 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- can0 不存在（overlay/cape 未加载或 MCP2515 驱动未启用）。
- ip link set can0 up 失败（收发器/时钟/中断引脚错）。
- bus-off/error-passive（终端缺失/无 ACK/位定时错）。
- 电气边界：3.3V 逻辑（BeagleBone ADC 域 1.8V）；5V 仅供电；GPIO 不耐 5V；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「CAN 分支拓扑与终端电阻测量」结果，超出本篇手册范围的操作不得作为量产根据。
- 版本边界：Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本篇总线引脚、寄存器与 API 差异；迁移前先查验本篇「CAN 分支拓扑与终端电阻测量」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-011）

- 任务 A（BeagleBone Black（AM335x））：围绕「CAN 分支拓扑与终端电阻测量」在 Jetson 40-pin SPI + MCP2515 或 USB-CAN 上搭建最小复验，记录 `gpioinfo` 的输出，并查验 `DT can 节点` 的读回值。
- 任务 B：以 BeagleBone P9 排针（46-pin，3.3V/5V/GND/GPIO/PWM/I2C/SPI） 作交叉比对，对照 `MCP2515 spi-can 驱动` 与 `Jetson 40-pin SPI + MCP2515 或 USB-CAN` 比对波形、电平与状态标志，记录 R03-011 实测数据。
- 任务 C：构造「bus-off/error-passive（终端缺失/无 ACK/位定时错）」边界场景，按本篇定位步骤排查并用 `gpioset -c gpiochip0 17=1` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 BeagleBone Black（AM335x）｜SDK Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO｜文档 BeagleBone Black SRM｜总线：CAN（交叉 I2C/SPI/UART/CAN）｜R03-011｜核验人/日期：______。

```bash
# R03-011 复核命令单 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson | BeagleBone Black（AM335x）
# 主题: CAN 分支拓扑与终端电阻测量 | 总线: CAN | 焦点: Jetson 40-pin SPI + MCP2515 或 USB-CAN
config-pin -q P9.12（BeagleBone）
config-pin P9.12 gpio（BeagleBone）
sudo /opt/nvidia/jetson-io/jetson-io.py（Jetson）
gpiodetect
echo 'verify R03-011 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | SPI TFT（spidev + GPIO DC/RST）；Jetson 40-pin SPI + MCP2515 或 USB-CAN | Jetson 40-pin SPI + MCP2515 或 USB-CAN / BeagleBone P9 排针（46-pin，3.3V/5V/GND/GPIO/PWM/I2C/SPI） 复用与电平核对 | R03-011-P654 |
| 寄存器与标志 | can_bcm / MCP2515 spi-can 驱动 | 示例地址 0x64；按 BeagleBone Black SRM 读回 | R03-011-R196 |
| 时序参数（示例） | 速率 200000 Hz；位定时示例 500 kbit/s；采样点 76% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-011-T333 |
| 错误注入与恢复 | ip link set can0 up 失败（收发器/时钟/中断引脚错） | 轮询超时 48 ms；清标志后重试并记录波形 | R03-011-E214 |
| 复核命令与证据 | `gpioset -c gpiochip0 17=1` | BeagleBone Black（AM335x）；保留日志/抓包/寄存器读回 | R03-011-C749 |

- 本篇查验顺序：SPI TFT（spidev + GPIO DC/RST） → can_bcm → ip link set can0 up 失败（收发器/时钟/中断引脚错） → `gpioset -c gpiochip0 17=1`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-011-other-sbc-can-0748；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `ID 0x61F DLC=1 EB A6 C4 21 93` | CAN/CAN FD 收发抓包比对 | R03-011-V605 |
| V2 | `ID 0x50F DLC=4 5C A0 1C AD A1` | CAN/CAN FD 收发抓包比对 | R03-011-V335 |
| V3 | `ID 0x5BA DLC=3 DC 10 F0 EF B8` | CAN/CAN FD 收发抓包比对 | R03-011-V708 |
| V4 | `ID 0x716 DLC=7 D7 5C 30 5B 96` | CAN/CAN FD 收发抓包比对 | R03-011-V181 |
| V5 | `ID 0x6A5 DLC=5 A3 CD FB E6 C2` | CAN/CAN FD 收发抓包比对 | R03-011-V249 |
| V6 | `ID 0x342 DLC=3 07 9E D2 86 69` | CAN/CAN FD 收发抓包比对 | R03-011-V226 |
| V7 | `ID 0x6AC DLC=7 02 BA C1 CA B8` | CAN/CAN FD 收发抓包比对 | R03-011-V441 |
| V8 | `ID 0x3D4 DLC=1 21 89 72 DF 4D` | CAN/CAN FD 收发抓包比对 | R03-011-V461 |

```bash
# R03-011 本页专用核对卡（示例参数，实板回填）
ADDR=0x64; SPEED=200000; BITRATE=500k; SAMPLE=76; TIMEOUT_MS=48
echo 'R03-011 can other-sbc 673381'
```

## 来源与口径

- BeagleBone Black（TI AM335x）System Reference Manual 与 P8/P9 Pinout
- NVIDIA Jetson Orin Nano/Nano Developer Guide（40-pin GPIO、jetson-io、Jetson.GPIO）
- Orange Pi / NanoPi / Lichee RV 官方板级文档与 Device Tree
- libgpiod 2.1.x / Linux 6.6 LTS gpio-sysfs 迁移文档

- 口径说明：适用 BeagleBone Black（AM335x），主题「CAN 分支拓扑与终端电阻测量」，总线 CAN 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-001（同系列同表型）](./r03-other-sbc-wiring-001.md)
- [上一轮同类速查表 R02](./r02-other-sbc-wiring-011.md)
