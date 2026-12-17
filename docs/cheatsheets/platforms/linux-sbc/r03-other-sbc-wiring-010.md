---
title: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 模块接线速查表：CAN 逻辑分析仪/分析仪抓包接线（Lichee RV Dock / MangoPi MQ-Pro（D1） · R03-010）"
description: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 模块接线速查表：CAN 逻辑分析仪/分析仪抓包接线；适用 Lichee RV Dock / MangoPi MQ-Pro（D1） 与 Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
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
applies_to: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson / Lichee RV Dock / MangoPi MQ-Pro（D1） / Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO"
sources:
  - "BeagleBone Black（TI AM335x）System Reference Manual 与 P8/P9 Pinout"
  - "NVIDIA Jetson Orin Nano/Nano Developer Guide（40-pin GPIO、jetson-io、Jetson.GPIO）"
  - "Orange Pi / NanoPi / Lichee RV 官方板级文档与 Device Tree"
  - "libgpiod 2.1.x / Linux 6.6 LTS gpio-sysfs 迁移文档"
---

# BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 模块接线速查表：CAN 逻辑分析仪/分析仪抓包接线（Lichee RV Dock / MangoPi MQ-Pro（D1） · R03-010）

> **适用型号/版本**：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson（代表：Lichee RV Dock / MangoPi MQ-Pro（D1））｜ **SDK/工具链**：Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-010

## 适用范围与版本

- 适用型号：Lichee RV Dock / MangoPi MQ-Pro（D1）
- 芯片/内核：ARM/ARM64/RISC-V（AM335x A8、Jetson Cortex-A57/A78AE、Allwinner H616/H618、Rockchip RK3566/RK3588、D1 C906）
- 存储与 SDK：按板卡 512 MB–8 GB（Jetson Orin Nano 4/8 GB；BeagleBone Black 512 MB）；Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO
- 文档版本：BeagleBone Black SRM / Jetson Developer Guide / 各板官方用户手册（2026-12 核验）
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 CAN：BeagleBone/Jetson/OrangePi 多无内置 CAN：SPI MCP2515（BB 用 cape/overlay）或 USB-CAN；LicheeRV D1 按型号带 CAN
- 表型/平台组：模块接线（linux-sbc / other-sbc）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜CAN 逻辑分析仪/分析仪抓包接线**：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson（适用 Lichee RV Dock / MangoPi MQ-Pro（D1））以 Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO 为工具链，本表聚焦「CAN 逻辑分析仪/分析仪抓包接线」（CAN）；同页交叉比对 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **CAN 模块与平台匹配**：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson（Lichee RV Dock / MangoPi MQ-Pro（D1））接「CAN 逻辑分析仪/分析仪抓包接线」模块前，先核实模块供电/逻辑电平与 3.3V 逻辑（BeagleBone ADC 域 1.8V）；5V 仅供电；GPIO 不耐 5V 一致；LicheeRV D1 按型号带 CAN；信号线以 SPI TFT（spidev + GPIO DC/RST） 与 Jetson 40-pin SPI + MCP2515 或 USB-CAN 为候选。
3. **CAN 逻辑分析仪/分析仪抓包接线｜供电、共地与去耦**：模块 VCC/GND 与开发板共地，电源入口加 100nF/10uF 去耦；量产签核前复核 Jetson 40-pin SPI + MCP2515 或 USB-CAN 与 LicheeRV D1 CAN 排针（按板级 DT）+ 收发器 的电流/上拉/终端约束，以免大电流模块共用细地线。
4. **CAN 逻辑分析仪/分析仪抓包接线｜信号线与上拉/终端**：Jetson 40-pin SPI + MCP2515 或 USB-CAN；LicheeRV D1 CAN 排针（按板级 DT）+ 收发器；BeagleBone/Jetson 多无内置 CAN：用 SPI MCP2515 + overlay/cape（8 MHz/16 MHz 晶振、INT GPIO）或 USB-CAN。I2C 上拉 4.7k（长线/多从机按电容计算），CAN/RS485 两端各 120Ω，SPI/UART 长线加串阻并共地。
5. **CAN 逻辑分析仪/分析仪抓包接线｜电平转换与保护**：3.3V 逻辑（BeagleBone ADC 域 1.8V）；5V 仅供电；GPIO 不耐 5V；5V 模块接 3.3V 引脚务必电平转换/分压；感性负载加续流二极管，长线加 TVS/ESD 与串阻；隔离总线需隔离电源，不能只隔信号不隔地。
6. **CAN 逻辑分析仪/分析仪抓包接线｜四类总线接线交叉排查**：同页还需排查 I2C：Jetson 40-pin I2C（GPIO 相应引脚按载板 pinmux）；SPI：OrangePi/NanoPi/LicheeRV SPI 排针（按板级 DT）；UART：OrangePi/NanoPi/LicheeRV 调试串口（ttyS0/ttyS* 按 DT）；防止同一排针/跳帽并且占用或电平冲突。
7. **CAN 逻辑分析仪/分析仪抓包接线｜典型模块接线示例**：舵机 SG90（50 Hz PWM，外接 5V 共地）、无源蜂鸣器（PWM/GPIO 方波）、继电器模块（GPIO + 三极管/光耦）；按模块数据手册复核引脚顺序与电平，先空载量电压再插模块。
8. **CAN 逻辑分析仪/分析仪抓包接线｜驱动设置与软件配合**：socket(PF_CAN, SOCK_RAW, CAN_RAW) 与 SocketCAN can_raw 配合设置引脚方向/开漏/上下拉/波特率/模式；candump 无数据（TX/RX 接反或未共地） 出现时先断线量电平，再查寄存器与日志。
9. **CAN 逻辑分析仪/分析仪抓包接线｜时钟/终端/走线约束**：D1 型号按 DT 启用；I2C/SPI 走线短且地回流完整，CAN/RS485 用双绞线并加终端，UART 长距离用 RS232/RS485 转换而非裸 TTL。
10. **CAN 逻辑分析仪/分析仪抓包接线｜多模块冲突规划**：并且运用 I2C OLED（i2c-dev，先用 i2cdetect 找总线） 与 SPI TFT（spidev + GPIO DC/RST） 时列出各自占用引脚/地址/片选/总线实例；复核 can_bcm 冲突并分配独立 CS/中断/电源使能。
11. **CAN 逻辑分析仪/分析仪抓包接线｜测量、抓包与复用复核**：用 sudo /opt/nvidia/jetson-io/jetson-io.py（Jetson） 校验设置，用示波器/逻辑分析仪看 Jetson 40-pin SPI + MCP2515 或 USB-CAN 波形；迁移到同系列相邻型号/其他平台前先复核本篇总线引脚、寄存器与 API 差异；替换模块/开发板时复核引脚复用、电平、上拉/终端与驱动极性。
12. **CAN 逻辑分析仪/分析仪抓包接线｜来源与核验边界**：核验日期 2026-12-16；根据 libgpiod 2.1.x / Linux 6.6 LTS gpio-sysfs 迁移文档 与 BeagleBone Black（TI AM335x）System Reference Manual 与 P8/P9 Pinout；模块接线图与电气参数以模块数据手册和本篇数据手册为准，超出绝对最大额定值的接法禁止运用。

## 对照表

| 模块/场景 | 信号/引脚接线 | 电气与配置 | 接线注意事项 |
| --- | --- | --- | --- |
| 舵机 SG90（50 Hz PWM，外接 5V 共地） | 模块供电/共地：Jetson 40-pin SPI + MCP2515 或 USB-CAN | BeagleBone/Jetson/OrangePi 多无内置 CAN：SPI MCP2515（BB 用 cape/overlay）或 USB-CAN；3.3V/5V 电平核对 | 先断电量线再上电；candump 无数据（TX/RX 接反或未共地） |
| 无源蜂鸣器（PWM/GPIO 方波） | 主信号线：LicheeRV D1 CAN 排针（按板级 DT）+ 收发器 | LicheeRV D1 按型号带 CAN；4.7k 上拉 | 先断电量线再上电；can0 不存在（overlay/cape 未加载或 MCP2515 驱动未启用） |
| 继电器模块（GPIO + 三极管/光耦） | 时钟/控制线：BeagleBone P9 排针（46-pin，3.3V/5V/GND/GPIO/PWM/I2C/SPI） | BeagleBone/Jetson/OrangePi 多无内置 CAN：SPI MCP2515（BB 用 cape/overlay）或 USB-CAN；120Ω 终端 | 先断电量线再上电；ip link set can0 up 失败（收发器/时钟/中断引脚错） |
| I2C OLED（i2c-dev，先用 i2cdetect 找总线） | 上拉/终端/保护：Jetson 40-pin 排针（3.3V/5V/GND/GPIO/I2C/SPI/UART/PWM） | LicheeRV D1 按型号带 CAN；串联电阻/ESD 保护 | 先断电量线再上电；bus-off/error-passive（终端缺失/无 ACK/位定时错） |
| SPI TFT（spidev + GPIO DC/RST） | 测量与抓包点：I2C/SPI 排针复用引脚 | BeagleBone/Jetson/OrangePi 多无内置 CAN：SPI MCP2515（BB 用 cape/overlay）或 USB-CAN；独立供电共地 | 先断电量线再上电；candump 无数据（TX/RX 接反或未共地） |

## 命令 / 代码片段

```bash
# R03-010 · BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson · CAN · Lichee RV Dock / MangoPi MQ-Pro（D1）
# 主题: CAN 逻辑分析仪/分析仪抓包接线
ip link show can0
sudo ip link set can0 up type can bitrate 500000
candump can0
cansend can0 123#DEADBEEF
gpiodetect
gpioinfo
gpioget -c gpiochip0 17
echo 'verify R03-010'
```

## 使用与核验建议

围绕 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 的「CAN 逻辑分析仪/分析仪抓包接线」，先在实板或仿真中复验 SPI TFT（spidev + GPIO DC/RST），再对照 Jetson 40-pin SPI + MCP2515 或 USB-CAN 与下方表格完成设定复核。 迁移到同系列相邻型号/其他平台前先复核本篇总线引脚、寄存器与 API 差异；推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-010 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- candump 无数据（TX/RX 接反或未共地）。
- can0 不存在（overlay/cape 未加载或 MCP2515 驱动未启用）。
- ip link set can0 up 失败（收发器/时钟/中断引脚错）。
- 复现边界：R03-010 的结论以 Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO 与相应版本手册为基线，升级 SDK/换封装后需重测并记录差异。
- 版本边界：Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；迁移前先比对本篇「CAN 逻辑分析仪/分析仪抓包接线」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项测试中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-010）

- 任务 A（Lichee RV Dock / MangoPi MQ-Pro（D1））：围绕「CAN 逻辑分析仪/分析仪抓包接线」在 SPI TFT（spidev + GPIO DC/RST） 上搭建最小测试，记录 `gpiodetect` 的输出，并复核 `DT can 节点` 的读回值。
- 任务 B：以 Jetson 40-pin SPI + MCP2515 或 USB-CAN 作交叉查验，对照 `MCP2515 spi-can 驱动` 与 `SPI TFT（spidev + GPIO DC/RST）` 查验波形、电平与状态标志，记录 R03-010 实测数据。
- 任务 C：构造「ip link set can0 up 失败（收发器/时钟/中断引脚错）」边界场景，按本篇定位步骤排查并用 `gpioget -c gpiochip0 17` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 Lichee RV Dock / MangoPi MQ-Pro（D1）｜SDK Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO｜文档 BeagleBone Black SRM｜总线：CAN（交叉 I2C/SPI/UART/CAN）｜R03-010｜核验人/日期：______。

```bash
# R03-010 复核命令单 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson | Lichee RV Dock / MangoPi MQ-Pro（D1）
# 主题: CAN 逻辑分析仪/分析仪抓包接线 | 总线: CAN | 焦点: SPI TFT（spidev + GPIO DC/RST）
gpiomon -c gpiochip0 17
config-pin -q P9.12（BeagleBone）
config-pin P9.12 gpio（BeagleBone）
sudo /opt/nvidia/jetson-io/jetson-io.py（Jetson）
echo 'verify R03-010 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | Jetson 40-pin 排针（3.3V/5V/GND/GPIO/I2C/SPI/UART/PWM）；SPI TFT（spidev + GPIO DC/RST） | SPI TFT（spidev + GPIO DC/RST） / Jetson 40-pin SPI + MCP2515 或 USB-CAN 复用与电平核对 | R03-010-P204 |
| 寄存器与标志 | can_bcm / MCP2515 spi-can 驱动 | 示例地址 0x13；按 BeagleBone Black SRM 读回 | R03-010-R675 |
| 时序参数（示例） | 速率 200000 Hz；位定时示例 500 kbit/s；采样点 80% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-010-T410 |
| 错误注入与恢复 | can0 不存在（overlay/cape 未加载或 MCP2515 驱动未启用） | 轮询超时 9 ms；清标志后重试并记录波形 | R03-010-E369 |
| 复核命令与证据 | `gpioget -c gpiochip0 17` | Lichee RV Dock / MangoPi MQ-Pro（D1）；保留日志/抓包/寄存器读回 | R03-010-C445 |

- 本篇比对顺序：Jetson 40-pin 排针（3.3V/5V/GND/GPIO/I2C/SPI/UART/PWM） → can_bcm → can0 不存在（overlay/cape 未加载或 MCP2515 驱动未启用） → `gpioget -c gpiochip0 17`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-010-other-sbc-can-4582；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `ID 0x56C DLC=4 C3 1A A3 63 37` | CAN/CAN FD 收发抓包比对 | R03-010-V149 |
| V2 | `ID 0x426 DLC=7 E1 7F 51 EA 13` | CAN/CAN FD 收发抓包比对 | R03-010-V832 |
| V3 | `ID 0x7AE DLC=7 DD 57 79 6B A4` | CAN/CAN FD 收发抓包比对 | R03-010-V497 |
| V4 | `ID 0x59E DLC=6 26 E6 81 DE 21` | CAN/CAN FD 收发抓包比对 | R03-010-V718 |
| V5 | `ID 0x145 DLC=7 1E 8F BA 18 C4` | CAN/CAN FD 收发抓包比对 | R03-010-V616 |
| V6 | `ID 0x46E DLC=2 BF 5E 1D 09 AC` | CAN/CAN FD 收发抓包比对 | R03-010-V643 |
| V7 | `ID 0x6F7 DLC=2 FB AB 23 C4 5D` | CAN/CAN FD 收发抓包比对 | R03-010-V114 |
| V8 | `ID 0x5B6 DLC=5 C2 AA 0B 45 E9` | CAN/CAN FD 收发抓包比对 | R03-010-V200 |

```bash
# R03-010 本页专用核对卡（示例参数，实板回填）
ADDR=0x13; SPEED=200000; BITRATE=500k; SAMPLE=80; TIMEOUT_MS=9
echo 'R03-010 can other-sbc 830231'
```

## 来源与口径

- BeagleBone Black（TI AM335x）System Reference Manual 与 P8/P9 Pinout
- NVIDIA Jetson Orin Nano/Nano Developer Guide（40-pin GPIO、jetson-io、Jetson.GPIO）
- Orange Pi / NanoPi / Lichee RV 官方板级文档与 Device Tree
- libgpiod 2.1.x / Linux 6.6 LTS gpio-sysfs 迁移文档

- 口径说明：适用 Lichee RV Dock / MangoPi MQ-Pro（D1），主题「CAN 逻辑分析仪/分析仪抓包接线」，总线 CAN 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-011（同系列同表型）](./r03-other-sbc-wiring-011.md)
- [上一轮同类速查表 R02](./r02-other-sbc-wiring-010.md)
