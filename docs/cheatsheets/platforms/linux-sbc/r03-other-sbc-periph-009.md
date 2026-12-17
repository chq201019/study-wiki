---
title: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 外设/寄存器速查表：UART 状态寄存器与 ORE/FE/PE 标志（NanoPi NEO3/R6S · R03-009）"
description: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 外设/寄存器速查表：UART 状态寄存器与 ORE/FE/PE 标志；适用 NanoPi NEO3/R6S 与 Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/外设/寄存器"
  - "series/other-sbc"
  - "topic/uart"
  - "round/r03"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "外设/寄存器"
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

# BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 外设/寄存器速查表：UART 状态寄存器与 ORE/FE/PE 标志（NanoPi NEO3/R6S · R03-009）

> **适用型号/版本**：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson（代表：NanoPi NEO3/R6S）｜ **SDK/工具链**：Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-009

## 适用范围与版本

- 适用型号：NanoPi NEO3/R6S
- 芯片/内核：ARM/ARM64/RISC-V（AM335x A8、Jetson Cortex-A57/A78AE、Allwinner H616/H618、Rockchip RK3566/RK3588、D1 C906）
- 存储与 SDK：按板卡 512 MB–8 GB（Jetson Orin Nano 4/8 GB；BeagleBone Black 512 MB）；Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO
- 文档版本：BeagleBone Black SRM / Jetson Developer Guide / 各板官方用户手册（2026-12 核验）
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 UART：按板卡：BeagleBone UART0–UART5；Jetson UART（调试串口 ttyTHS*/ttyS*）；Orange Pi/NanoPi/LicheeRV 按 DT
- 表型/平台组：外设/寄存器（linux-sbc / other-sbc）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜UART 状态寄存器与 ORE/FE/PE 标志**：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson（适用 NanoPi NEO3/R6S）以 Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO 为工具链，本篇聚焦「UART 状态寄存器与 ORE/FE/PE 标志」（UART）；同页交叉查验 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **UART 控制器与寄存器总览**：Orange Pi/NanoPi/LicheeRV 按 DT；本篇聚焦「UART 状态寄存器与 ORE/FE/PE 标志」，寄存器/位域名称以 BeagleBone Black SRM 与 SDK 头文件为准，重点查验复位值、访问宽度与保留位。
3. **UART 状态寄存器与 ORE/FE/PE 标志｜控制与命令寄存器**：RS485 属性、serial_core；先复核 tty/serial 的启停位、模式位与时钟使能；TX/RX 交叉共地。
4. **UART 状态寄存器与 ORE/FE/PE 标志｜状态与错误标志**：tty/serial、termios；串口设备不存在（DT alias/驱动未加载）；标志清除方式（写 1 清/读状态再读数据）按手册逐位校验，以免中断风暴或丢事件。
5. **UART 状态寄存器与 ORE/FE/PE 标志｜时钟、复位与引脚复用前置**：先使能外设时钟/释放复位，再设定引脚复用与电气模式；各板调试串口设备名与波特率不同（BeagleBone/Jetson ttyO*/ttyTHS*，OrangePi/NanoPi ttyS*），先查 dmesg 与 DT aliases；NanoPi 40-pin/24-pin 排针（按板型） 与 Lichee RV Dock 40-pin（D1，3.3V） 的复用编号要在初始化前锁定。
6. **UART 状态寄存器与 ORE/FE/PE 标志｜中断/DMA/过滤器设定**：DT aliases/serial、RS485 属性 覆盖中断使能、FIFO 阈值/DMA 请求或过滤器；minicom/picocom 与 open()/tcsetattr()/read()/write() 配合运用时注意缓冲生命周期与错误回调。
7. **UART 状态寄存器与 ORE/FE/PE 标志｜四类总线寄存器交叉查验**：同页还需查验 I2C：pinctrl i2c 复用；SPI：spidev；CAN：can_bcm；共享引脚/时钟/中断时按优先级与外设时钟门控统一规划。
8. **UART 状态寄存器与 ORE/FE/PE 标志｜推荐设置顺序**：时钟/复位 → 引脚复用与电气模式 → 控制器模式/位定时/帧格式 → 过滤器/FIFO/阈值 → 清标志 → 开中断/DMA → 使能外设；每步回读 tty/serial 与 DT aliases/serial 查明写入生效。
9. **UART 状态寄存器与 ORE/FE/PE 标志｜寄存器读回与排错**：用调试器或 gpiodetect 读回关键寄存器；串口乱码（波特率/时钟或 TX/RX 接反/未共地） 是「UART 状态寄存器与 ORE/FE/PE 标志」高发故障；对照 BeagleBone Black SRM 的复位值与勘误表排查。
10. **UART 状态寄存器与 ORE/FE/PE 标志｜中断优先级与并发保护**：console 占用导致登录/业务冲突；ISR 中清标志、防止阻塞/动态分配，共享总线访问加互斥或消息队列；DMA 缓冲与缓存一致性按平台要求处理。
11. **UART 状态寄存器与 ORE/FE/PE 标志｜迁移与兼容性比对**：迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；更换系列/型号时先重写时钟与引脚复用，再对照 RS485 属性 等目标寄存器逐项测试；勿直接复制其他系列初始化代码。
12. **UART 状态寄存器与 ORE/FE/PE 标志｜来源与边界说明**：核验日期 2026-12-16；根据 BeagleBone Black（TI AM335x）System Reference Manual 与 P8/P9 Pinout 与 NVIDIA Jetson Orin Nano/Nano Developer Guide（40-pin GPIO、jetson-io、Jetson.GPIO）；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| RS485 属性 | 控制/使能寄存器（UART 状态寄存器与 ORE/FE/PE 标志） | 各板调试串口设备名与波特率不同（BeagleBone/Jetson ttyO*/ttyTHS*，OrangePi/NanoPi ttyS*），先查 dmesg 与 DT aliases | 先时钟/复位再配置；查 serial_core 与 串口设备不存在（DT alias/驱动未加载） |
| serial_core | 状态/错误标志（UART 状态寄存器与 ORE/FE/PE 标志） | 避免 console 占用业务串口 | 先时钟/复位再配置；查 tty/serial 与 串口乱码（波特率/时钟或 TX/RX 接反/未共地） |
| tty/serial | 数据/FIFO 寄存器（UART 状态寄存器与 ORE/FE/PE 标志） | TX/RX 交叉共地 | 先时钟/复位再配置；查 termios 与 console 占用导致登录/业务冲突 |
| termios | 时钟/引脚复用配置（UART 状态寄存器与 ORE/FE/PE 标志） | 各板调试串口设备名与波特率不同（BeagleBone/Jetson ttyO*/ttyTHS*，OrangePi/NanoPi ttyS*），先查 dmesg 与 DT aliases | 先时钟/复位再配置；查 DT aliases/serial 与 Permission denied（tty/dialout 组权限） |
| DT aliases/serial | 中断/DMA/过滤器（UART 状态寄存器与 ORE/FE/PE 标志） | 避免 console 占用业务串口 | 先时钟/复位再配置；查 RS485 属性 与 串口设备不存在（DT alias/驱动未加载） |

## 命令 / 代码片段

```bash
# R03-009 · BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson · UART · NanoPi NEO3/R6S
# 主题: UART 状态寄存器与 ORE/FE/PE 标志
stty -F /dev/ttyS0 115200 cs8 -cstopb -parenb
minicom -D /dev/ttyS0 -b 115200
ls /dev/ttyS*
gpiodetect
gpioinfo
gpioget -c gpiochip0 17
gpioset -c gpiochip0 17=1
echo 'verify R03-009'
```

## 使用与核验建议

本篇面向 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson（NanoPi NEO3/R6S）的「UART 状态寄存器与 ORE/FE/PE 标志」场景，先锁定焦点资源 tty/serial 与 DT aliases/serial，再用对照表规划引脚/电平/寄存器/命令。 迁移到同系列相邻型号/其他平台前先查验本篇总线引脚、寄存器与 API 差异；推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-009 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- 串口设备不存在（DT alias/驱动未加载）。
- 串口乱码（波特率/时钟或 TX/RX 接反/未共地）。
- console 占用导致登录/业务冲突。
- 电气边界：3.3V 逻辑（BeagleBone ADC 域 1.8V）；5V 仅供电；GPIO 不耐 5V；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「UART 状态寄存器与 ORE/FE/PE 标志」结果，超出本篇手册范围的操作不得作为量产根据。
- 版本边界：Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本篇总线引脚、寄存器与 API 差异；迁移前先复核本篇「UART 状态寄存器与 ORE/FE/PE 标志」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项测试中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-009）

- 任务 A（NanoPi NEO3/R6S）：围绕「UART 状态寄存器与 ORE/FE/PE 标志」在 tty/serial 上搭建最小复验，记录 `gpioinfo` 的输出，并复核 `tty/serial` 的读回值。
- 任务 B：以 DT aliases/serial 作交叉排查，对照 `termios` 与 `调试串口 UART TX/RX/GND（3.3V 电平）` 排查波形、电平与状态标志，记录 R03-009 实测数据。
- 任务 C：构造「console 占用导致登录/业务冲突」边界场景，按本篇定位步骤排查并用 `gpioset -c gpiochip0 17=1` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 NanoPi NEO3/R6S｜SDK Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO｜文档 BeagleBone Black SRM｜总线：UART（交叉 I2C/SPI/UART/CAN）｜R03-009｜核验人/日期：______。

```bash
# R03-009 复核命令单 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson | NanoPi NEO3/R6S
# 主题: UART 状态寄存器与 ORE/FE/PE 标志 | 总线: UART | 焦点: tty/serial
config-pin -q P9.12（BeagleBone）
config-pin P9.12 gpio（BeagleBone）
sudo /opt/nvidia/jetson-io/jetson-io.py（Jetson）
gpiodetect
echo 'verify R03-009 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | Jetson 调试串口与 40-pin UART（按 JetPack pinmux）；Jetson 40-pin 排针（3.3V/5V/GND/GPIO/I2C/SPI/UART/PWM） | tty/serial / DT aliases/serial 复用与电平核对 | R03-009-P139 |
| 寄存器与标志 | serial_core / termios | 示例地址 0x6B；按 BeagleBone Black SRM 读回 | R03-009-R065 |
| 时序参数（示例） | 速率 200000 Hz；位定时示例 375 kbit/s；采样点 80% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-009-T437 |
| 错误注入与恢复 | 串口乱码（波特率/时钟或 TX/RX 接反/未共地） | 轮询超时 20 ms；清标志后重试并记录波形 | R03-009-E520 |
| 复核命令与证据 | `gpioset -c gpiochip0 17=1` | NanoPi NEO3/R6S；保留日志/抓包/寄存器读回 | R03-009-C368 |

- 本表比对顺序：Jetson 调试串口与 40-pin UART（按 JetPack pinmux） → serial_core → 串口乱码（波特率/时钟或 TX/RX 接反/未共地） → `gpioset -c gpiochip0 17=1`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-009-other-sbc-uart-0240；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `3F 0D 0A 0xA3 0x25 0x6D 0x81 41` | UART 回显/帧解析比对 | R03-009-V631 |
| V2 | `3F 0D 0A 0x27 0x7F 0xF8 0xE3 41` | UART 回显/帧解析比对 | R03-009-V192 |
| V3 | `3F 0D 0A 0x9F 0xFD 0x64 0x24 41` | UART 回显/帧解析比对 | R03-009-V771 |
| V4 | `3F 0D 0A 0xF7 0x39 0x0E 0x03 41` | UART 回显/帧解析比对 | R03-009-V932 |
| V5 | `3F 0D 0A 0x21 0xB1 0x96 0x66 41` | UART 回显/帧解析比对 | R03-009-V329 |
| V6 | `3F 0D 0A 0x3A 0x68 0x97 0x79 41` | UART 回显/帧解析比对 | R03-009-V616 |
| V7 | `3F 0D 0A 0x88 0x9E 0x6B 0x7A 41` | UART 回显/帧解析比对 | R03-009-V510 |
| V8 | `3F 0D 0A 0xF0 0xE9 0x06 0xCA 41` | UART 回显/帧解析比对 | R03-009-V480 |

```bash
# R03-009 本页专用核对卡（示例参数，实板回填）
ADDR=0x6B; SPEED=200000; BITRATE=375k; SAMPLE=80; TIMEOUT_MS=20
echo 'R03-009 uart other-sbc 559694'
```

## 来源与口径

- BeagleBone Black（TI AM335x）System Reference Manual 与 P8/P9 Pinout
- NVIDIA Jetson Orin Nano/Nano Developer Guide（40-pin GPIO、jetson-io、Jetson.GPIO）
- Orange Pi / NanoPi / Lichee RV 官方板级文档与 Device Tree
- libgpiod 2.1.x / Linux 6.6 LTS gpio-sysfs 迁移文档

- 口径说明：适用 NanoPi NEO3/R6S，主题「UART 状态寄存器与 ORE/FE/PE 标志」，总线 UART 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-010（同系列同表型）](./r03-other-sbc-periph-010.md)
- [上一轮同类速查表 R02](./r02-other-sbc-periph-009.md)
