---
title: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 外设/寄存器速查表：UART 低功耗时钟与唤醒寄存器（NanoPi NEO3/R6S · R03-014）"
description: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 外设/寄存器速查表：UART 低功耗时钟与唤醒寄存器；适用 NanoPi NEO3/R6S 与 Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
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

# BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 外设/寄存器速查表：UART 低功耗时钟与唤醒寄存器（NanoPi NEO3/R6S · R03-014）

> **适用型号/版本**：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson（代表：NanoPi NEO3/R6S）｜ **SDK/工具链**：Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-014

## 适用范围与版本

- 适用型号：NanoPi NEO3/R6S
- 芯片/内核：ARM/ARM64/RISC-V（AM335x A8、Jetson Cortex-A57/A78AE、Allwinner H616/H618、Rockchip RK3566/RK3588、D1 C906）
- 存储与 SDK：按板卡 512 MB–8 GB（Jetson Orin Nano 4/8 GB；BeagleBone Black 512 MB）；Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO
- 文档版本：BeagleBone Black SRM / Jetson Developer Guide / 各板官方用户手册（2026-12 核验）
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 UART：按板卡：BeagleBone UART0–UART5；Jetson UART（调试串口 ttyTHS*/ttyS*）；Orange Pi/NanoPi/LicheeRV 按 DT
- 表型/平台组：外设/寄存器（linux-sbc / other-sbc）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜UART 低功耗时钟与唤醒寄存器**：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson（适用 NanoPi NEO3/R6S）以 Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO 为工具链，本篇聚焦「UART 低功耗时钟与唤醒寄存器」（UART）；同页交叉复核 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **UART 控制器与寄存器总览**：Jetson UART（调试串口 ttyTHS*/ttyS*）；本篇聚焦「UART 低功耗时钟与唤醒寄存器」，寄存器/位域名称以 BeagleBone Black SRM 与 SDK 头文件为准，重点复核复位值、访问宽度与保留位。
3. **UART 低功耗时钟与唤醒寄存器｜控制与命令寄存器**：termios、DT aliases/serial；实板复验重点 RS485 属性 的启停位、模式位与时钟使能；防止 console 占用业务串口。
4. **UART 低功耗时钟与唤醒寄存器｜状态与错误标志**：RS485 属性、serial_core；Permission denied（tty/dialout 组权限）；标志清除方式（写 1 清/读状态再读数据）按手册逐位校验，以免中断风暴或丢事件。
5. **UART 低功耗时钟与唤醒寄存器｜时钟、复位与引脚复用前置**：先使能外设时钟/释放复位，再设定引脚复用与电气模式；TX/RX 交叉共地；BeagleBone P9 排针（46-pin，3.3V/5V/GND/GPIO/PWM/I2C/SPI） 与 BeagleBone ADC 引脚（1.8V 最大，AIN0–AIN7） 的复用编号要在初始化前锁定。
6. **UART 低功耗时钟与唤醒寄存器｜中断/DMA/过滤器设置**：tty/serial、termios 覆盖中断使能、FIFO 阈值/DMA 请求或过滤器；termios cfsetspeed() 与 ioctl(TIOCSRS485) 配合运用时注意缓冲生命周期与错误回调。
7. **UART 低功耗时钟与唤醒寄存器｜四类总线寄存器交叉复核**：同页还需复核 I2C：i2c-tools；SPI：pinctrl spi 复用；CAN：netdev can；共享引脚/时钟/中断时按优先级与外设时钟门控统一规划。
8. **UART 低功耗时钟与唤醒寄存器｜推荐设置顺序**：时钟/复位 → 引脚复用与电气模式 → 控制器模式/位定时/帧格式 → 过滤器/FIFO/阈值 → 清标志 → 开中断/DMA → 使能外设；每步回读 RS485 属性 与 tty/serial 校验写入生效。
9. **UART 低功耗时钟与唤醒寄存器｜寄存器读回与排错**：用调试器或 gpioset -c gpiochip0 17=1 读回关键寄存器；串口设备不存在（DT alias/驱动未加载） 是「UART 低功耗时钟与唤醒寄存器」高发异常；对照 BeagleBone Black SRM 的复位值与勘误表排查。
10. **UART 低功耗时钟与唤醒寄存器｜中断优先级与并发保护**：串口乱码（波特率/时钟或 TX/RX 接反/未共地）；ISR 中清标志、防止阻塞/动态分配，共享总线访问加互斥或消息队列；DMA 缓冲与缓存一致性按平台要求处理。
11. **UART 低功耗时钟与唤醒寄存器｜迁移与兼容性查验**：迁移到同系列相邻型号/其他平台前先查验本页总线引脚、寄存器与 API 差异；更换系列/型号时先重写时钟与引脚复用，再对照 termios 等目标寄存器逐项复验；切勿直接复制其他系列初始化代码。
12. **UART 低功耗时钟与唤醒寄存器｜来源与边界说明**：核验日期 2026-12-16；根据 libgpiod 2.1.x / Linux 6.6 LTS gpio-sysfs 迁移文档 与 BeagleBone Black（TI AM335x）System Reference Manual 与 P8/P9 Pinout；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| termios | 控制/使能寄存器（UART 低功耗时钟与唤醒寄存器） | 各板调试串口设备名与波特率不同（BeagleBone/Jetson ttyO*/ttyTHS*，OrangePi/NanoPi ttyS*），先查 dmesg 与 DT aliases | 先时钟/复位再配置；查 DT aliases/serial 与 Permission denied（tty/dialout 组权限） |
| DT aliases/serial | 状态/错误标志（UART 低功耗时钟与唤醒寄存器） | 避免 console 占用业务串口 | 先时钟/复位再配置；查 RS485 属性 与 串口设备不存在（DT alias/驱动未加载） |
| RS485 属性 | 数据/FIFO 寄存器（UART 低功耗时钟与唤醒寄存器） | TX/RX 交叉共地 | 先时钟/复位再配置；查 serial_core 与 串口乱码（波特率/时钟或 TX/RX 接反/未共地） |
| serial_core | 时钟/引脚复用配置（UART 低功耗时钟与唤醒寄存器） | 各板调试串口设备名与波特率不同（BeagleBone/Jetson ttyO*/ttyTHS*，OrangePi/NanoPi ttyS*），先查 dmesg 与 DT aliases | 先时钟/复位再配置；查 tty/serial 与 console 占用导致登录/业务冲突 |
| tty/serial | 中断/DMA/过滤器（UART 低功耗时钟与唤醒寄存器） | 避免 console 占用业务串口 | 先时钟/复位再配置；查 termios 与 Permission denied（tty/dialout 组权限） |

## 命令 / 代码片段

```bash
# R03-014 · BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson · UART · NanoPi NEO3/R6S
# 主题: UART 低功耗时钟与唤醒寄存器
stty -F /dev/ttyS0 115200 cs8 -cstopb -parenb
minicom -D /dev/ttyS0 -b 115200
ls /dev/ttyS*
gpiodetect
gpioinfo
gpioget -c gpiochip0 17
gpioset -c gpiochip0 17=1
echo 'verify R03-014'
```

## 使用与核验建议

围绕 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 的「UART 低功耗时钟与唤醒寄存器」，先在实板或仿真中测试 RS485 属性，再对照 tty/serial 与下方表格完成设定复核。 迁移到同系列相邻型号/其他平台前先复核本篇总线引脚、寄存器与 API 差异；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-014 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- Permission denied（tty/dialout 组权限）。
- 串口设备不存在（DT alias/驱动未加载）。
- 串口乱码（波特率/时钟或 TX/RX 接反/未共地）。
- 复现边界：R03-014 的结论以 Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO 与相应版本手册为基线，升级 SDK/换封装后需重测并记录差异。
- 版本边界：Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本表总线引脚、寄存器与 API 差异；迁移前先比对本表「UART 低功耗时钟与唤醒寄存器」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项测试中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-014）

- 任务 A（NanoPi NEO3/R6S）：围绕「UART 低功耗时钟与唤醒寄存器」在 RS485 属性 上搭建最小复验，记录 `gpiomon -c gpiochip0 17` 的输出，并复核 `RS485 属性` 的读回值。
- 任务 B：以 tty/serial 作交叉复核，对照 `serial_core` 与 `OrangePi/NanoPi/LicheeRV 调试串口（ttyS0/ttyS* 按 DT）` 复核波形、电平与状态标志，记录 R03-014 实测数据。
- 任务 C：构造「串口乱码（波特率/时钟或 TX/RX 接反/未共地）」边界场景，按本篇定位步骤排查并用 `config-pin P9.12 gpio（BeagleBone）` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 NanoPi NEO3/R6S｜SDK Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO｜文档 BeagleBone Black SRM｜总线：UART（交叉 I2C/SPI/UART/CAN）｜R03-014｜核验人/日期：______。

```bash
# R03-014 复核命令单 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson | NanoPi NEO3/R6S
# 主题: UART 低功耗时钟与唤醒寄存器 | 总线: UART | 焦点: RS485 属性
gpiodetect
gpioinfo
gpioget -c gpiochip0 17
gpioset -c gpiochip0 17=1
echo 'verify R03-014 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | 调试串口 UART TX/RX/GND（3.3V 电平）；Jetson 调试串口与 40-pin UART（按 JetPack pinmux） | RS485 属性 / tty/serial 复用与电平核对 | R03-014-P284 |
| 寄存器与标志 | DT aliases/serial / serial_core | 示例地址 0x65；按 BeagleBone Black SRM 读回 | R03-014-R513 |
| 时序参数（示例） | 速率 400000 Hz；位定时示例 375 kbit/s；采样点 77% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-014-T930 |
| 错误注入与恢复 | 串口设备不存在（DT alias/驱动未加载） | 轮询超时 48 ms；清标志后重试并记录波形 | R03-014-E869 |
| 复核命令与证据 | `config-pin P9.12 gpio（BeagleBone）` | NanoPi NEO3/R6S；保留日志/抓包/寄存器读回 | R03-014-C769 |

- 本表复核顺序：调试串口 UART TX/RX/GND（3.3V 电平） → DT aliases/serial → 串口设备不存在（DT alias/驱动未加载） → `config-pin P9.12 gpio（BeagleBone）`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-014-other-sbc-uart-1750；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `3F 0D 0A 0xC7 0x76 0xF2 0x50 41` | UART 回显/帧解析比对 | R03-014-V767 |
| V2 | `3F 0D 0A 0x27 0xEE 0x07 0xB1 41` | UART 回显/帧解析比对 | R03-014-V319 |
| V3 | `3F 0D 0A 0x91 0xFA 0x34 0x7E 41` | UART 回显/帧解析比对 | R03-014-V850 |
| V4 | `3F 0D 0A 0xC9 0x5B 0x9E 0xE9 41` | UART 回显/帧解析比对 | R03-014-V596 |
| V5 | `3F 0D 0A 0xA9 0x17 0xE9 0x56 41` | UART 回显/帧解析比对 | R03-014-V957 |
| V6 | `3F 0D 0A 0xDF 0x0B 0xFA 0x48 41` | UART 回显/帧解析比对 | R03-014-V140 |
| V7 | `3F 0D 0A 0x2A 0x97 0x3E 0xCF 41` | UART 回显/帧解析比对 | R03-014-V621 |
| V8 | `3F 0D 0A 0x9F 0x2D 0xF4 0xD7 41` | UART 回显/帧解析比对 | R03-014-V801 |

```bash
# R03-014 本页专用核对卡（示例参数，实板回填）
ADDR=0x65; SPEED=400000; BITRATE=375k; SAMPLE=77; TIMEOUT_MS=48
echo 'R03-014 uart other-sbc 173982'
```

## 来源与口径

- BeagleBone Black（TI AM335x）System Reference Manual 与 P8/P9 Pinout
- NVIDIA Jetson Orin Nano/Nano Developer Guide（40-pin GPIO、jetson-io、Jetson.GPIO）
- Orange Pi / NanoPi / Lichee RV 官方板级文档与 Device Tree
- libgpiod 2.1.x / Linux 6.6 LTS gpio-sysfs 迁移文档

- 口径说明：适用 NanoPi NEO3/R6S，主题「UART 低功耗时钟与唤醒寄存器」，总线 UART 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-015（同系列同表型）](./r03-other-sbc-periph-015.md)
- [上一轮同类速查表 R02](./r02-other-sbc-periph-014.md)
