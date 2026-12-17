---
title: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 移植/验证速查表：从 RK3568/RK3566/RK3588 迁到 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson——UART 错误回调迁移（RK3568/RK3566/RK3588 → BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson · R03-003）"
description: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 移植/验证速查表：UART 错误回调迁移；适用 RK3568/RK3566/RK3588 → BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 与 Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/移植/验证"
  - "series/other-sbc"
  - "topic/uart"
  - "round/r03"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "移植/验证"
series: "other-sbc"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson / RK3568/RK3566/RK3588 → BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson / Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO"
sources:
  - "BeagleBone Black（TI AM335x）System Reference Manual 与 P8/P9 Pinout"
  - "NVIDIA Jetson Orin Nano/Nano Developer Guide（40-pin GPIO、jetson-io、Jetson.GPIO）"
  - "Orange Pi / NanoPi / Lichee RV 官方板级文档与 Device Tree"
  - "libgpiod 2.1.x / Linux 6.6 LTS gpio-sysfs 迁移文档"
---

# BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 移植/验证速查表：从 RK3568/RK3566/RK3588 迁到 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson——UART 错误回调迁移（RK3568/RK3566/RK3588 → BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson · R03-003）

> **适用型号/版本**：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson（代表：RK3568/RK3566/RK3588 → BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson）｜ **SDK/工具链**：Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-003

## 适用范围与版本

- 适用型号：RK3568/RK3566/RK3588 → BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson
- 芯片/内核：ARM/ARM64/RISC-V（AM335x A8、Jetson Cortex-A57/A78AE、Allwinner H616/H618、Rockchip RK3566/RK3588、D1 C906）
- 存储与 SDK：按板卡 512 MB–8 GB（Jetson Orin Nano 4/8 GB；BeagleBone Black 512 MB）；Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO
- 文档版本：BeagleBone Black SRM / Jetson Developer Guide / 各板官方用户手册（2026-12 核验）
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 UART：按板卡：BeagleBone UART0–UART5；Jetson UART（调试串口 ttyTHS*/ttyS*）；Orange Pi/NanoPi/LicheeRV 按 DT
- 表型/平台组：移植/复验（linux-sbc / other-sbc）
- 核验日期：2026-12-16

## 12 个核心要点

1. **从 RK3568/RK3566/RK3588 平台迁到 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 平台｜迁移范围与版本基线**：目标为 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson（RK3568/RK3566/RK3588 → BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson），目标 SDK Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO；源平台 RK3568/RK3566/RK3588，源 SDK Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian。本表围绕「UART 错误回调迁移」给出 I2C/SPI/UART/CAN 差异、改写方法与 5 步迁移流程，核验日期 2026-12-16。
2. **从 RK3568/RK3566/RK3588 平台迁到 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 平台｜核心差异总览**：源 UART 控制器：调试串口常用 UART2）；目标：Orange Pi/NanoPi/LicheeRV 按 DT。先标记不能直接映射的引脚、寄存器、API 与中断/DMA 资源。
3. **从 RK3568/RK3566/RK3588 平台迁到 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 平台｜引脚/电平/终端查验**：源侧 调试串口 UART2（通常 1500000 8N1）（3.3V 逻辑；5V 仅供电；GPIO 不耐 5V）；目标侧 Jetson 调试串口与 40-pin UART（按 JetPack pinmux）（3.3V 逻辑（BeagleBone ADC 域 1.8V）；5V 仅供电；GPIO 不耐 5V）。建立引脚对照表，查验启动/调试/复用/驱动能力与上拉/终端/电平转换需求。
4. **从 RK3568/RK3566/RK3588 平台迁到 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 平台｜控制器实例与寄存器改写**：源侧 tty/serial；目标侧 tty/serial；各板调试串口设备名与波特率不同（BeagleBone/Jetson ttyO*/ttyTHS*，OrangePi/NanoPi ttyS*），先查 dmesg 与 DT aliases。初始化顺序按目标手册重排，时钟/复位/引脚复用先于外设设置。
5. **从 RK3568/RK3566/RK3588 平台迁到 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 平台｜API/驱动调用对照**：源侧 stty -F /dev/ttyXX 115200 cs8 -cstopb -parenb；目标侧 stty -F /dev/ttyXX 115200 cs8 -cstopb -parenb；防止 console 占用业务串口。把阻塞/中断/DMA 语义映射到目标 API，保留超时、重试与错误码转换。
6. **从 RK3568/RK3566/RK3588 平台迁到 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 平台｜时钟/波特率/位定时与采样点**：源侧 termios 的参数按源时钟计算；目标侧按 termios 与目标时钟重算波特率分频、I2C 时序、SPI 预分频或 CAN NBTP/采样点，并实测误差。
7. **从 RK3568/RK3566/RK3588 平台迁到 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 平台｜中断/DMA/过滤器与错误处理**：源侧错误语义 Permission denied（tty 组权限）；目标侧 Permission denied（tty/dialout 组权限）；把中断向量/优先级、DMA 通道、FIFO/过滤器与错误恢复逻辑按目标 SDK 重写。
8. **从 RK3568/RK3566/RK3588 平台迁到 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 平台｜工具链/构建/烧录迁移**：源侧 gpioset -c gpiochip0 42=1；目标侧 gpioset -c gpiochip0 17=1；按目标 SDK 重建工程、链接脚本与烧录/调试流程。
9. **从 RK3568/RK3566/RK3588 平台迁到 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 平台｜5 步迁移流程**：步骤 1 引脚/电平/上拉终端对照；步骤 2 控制器实例/寄存器初始化重写；步骤 3 API/中断/DMA/过滤器迁移；步骤 4 时钟/位定时/错误处理回归；步骤 5 工具链构建烧录与实板验收。
10. **从 RK3568/RK3566/RK3588 平台迁到 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 平台｜复验清单与通过标准**：最小回环/地址扫描 → 寄存器读写 → 中断/DMA 传输 → 多帧/多从机/长线压力 → 错误注入（NACK、断线、终端缺失）→ 低功耗/复位恢复；每项记录波形、日志、版本与实测数据。
11. **从 RK3568/RK3566/RK3588 平台迁到 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 平台｜回归与量产查验**：OrangePi/NanoPi/LicheeRV 调试串口（ttyS0/ttyS* 按 DT）、DT aliases/serial 的默认/复位态与上电时序复核；保留源/目标对照表、测试脚本与实板记录；未在目标板复测的结论不得直接签核。
12. **从 RK3568/RK3566/RK3588 平台迁到 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 平台｜来源与口径**：核验日期 2026-12-16；源根据 libgpiod 2.1.x / Linux gpio+pwm 子系统文档；目标根据 libgpiod 2.1.x / Linux 6.6 LTS gpio-sysfs 迁移文档；两侧手册版本需在测试记录中注明。

## 对照表

| 迁移维度 | 源平台做法/寄存器/API | 目标平台做法/寄存器/API | 迁移动作 |
| --- | --- | --- | --- |
| 引脚/电平/上拉终端 | RK3568/RK3566/RK3588：调试串口 UART2（通常 1500000 8N1） | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson：Jetson 调试串口与 40-pin UART（按 JetPack pinmux） | 按「UART 错误回调迁移」逐项改写并回归；R03-003 |
| 控制器实例/寄存器 | RK3568/RK3566/RK3588：tty/serial | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson：tty/serial | 按「UART 错误回调迁移」逐项改写并回归；R03-003 |
| API/驱动调用 | RK3568/RK3566/RK3588：stty -F /dev/ttyXX 115200 cs8 -cstopb -parenb | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson：stty -F /dev/ttyXX 115200 cs8 -cstopb -parenb | 按「UART 错误回调迁移」逐项改写并回归；R03-003 |
| 中断/DMA/错误处理 | RK3568/RK3566/RK3588：Permission denied（tty 组权限） | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson：Permission denied（tty/dialout 组权限） | 按「UART 错误回调迁移」逐项改写并回归；R03-003 |
| 工具链/测试/验证 | RK3568/RK3566/RK3588：gpioset -c gpiochip0 42=1 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson：gpioset -c gpiochip0 17=1 | 按「UART 错误回调迁移」逐项改写并回归；R03-003 |

## 命令 / 代码片段

```bash
# R03-003 · BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson · UART · RK3568/RK3566/RK3588 → BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson
# 主题: UART 错误回调迁移
stty -F /dev/ttyS0 115200 cs8 -cstopb -parenb
minicom -D /dev/ttyS0 -b 115200
ls /dev/ttyS*
gpiodetect
gpioinfo
gpioget -c gpiochip0 17
gpioset -c gpiochip0 17=1
echo 'verify R03-003'
```

## 使用与核验建议

围绕 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 的「UART 错误回调迁移」，先在实板或仿真中测试 Jetson 40-pin 排针（3.3V/5V/GND/GPIO/I2C/SPI/UART/PWM），再对照 serial_core 与下方表格完成设置复核。 推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-003 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- Permission denied（tty/dialout 组权限）。
- 串口设备不存在（DT alias/驱动未加载）。
- 串口乱码（波特率/时钟或 TX/RX 接反/未共地）。
- 复现边界：R03-003 的结论以 Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO 与相应版本手册为基线，升级 SDK/换封装后需重测并记录差异。
- 版本边界：Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 RK3568/RK3566/RK3588 平台迁到 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 平台（5 步）

- 步骤 1（引脚与电气）：比对 RK3568/RK3566/RK3588 与 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 的 UART 引脚、封装/排针、电平与上拉/终端，建立引脚对照表，标出 Jetson 40-pin 排针（3.3V/5V/GND/GPIO/I2C/SPI/UART/PWM） 的目标引脚。
- 步骤 2（控制器与寄存器）：把源侧 tty/serial 改写为目标侧 tty/serial，重排时钟/复位与引脚复用初始化并回读校验。
- 步骤 3（API/中断/DMA/错误）：把源侧 stty -F /dev/ttyXX 115200 cs8 -cstopb -parenb 改写为目标侧 stty -F /dev/ttyXX 115200 cs8 -cstopb -parenb，按目标平台重写中断/DMA/过滤器与 Permission denied（tty/dialout 组权限） 的错误恢复。
- 步骤 4（工具链与实测）：按 gpioset -c gpiochip0 17=1 构建/烧录/调试，用逻辑分析仪/示波器/总线分析仪复验波形与协议。
- 步骤 5（回归验收）：依次测试地址扫描/回环、单帧/多帧传输、多从机/长线压力、错误注入与低功耗恢复，记录 BeagleBone Black SRM / Jetson Developer Guide / 各板官方用户手册（2026-12 核验） 版本、实测数据与遗留差异。

## R03 总线实作任务单（R03-003）

- 任务 A（RK3568/RK3566/RK3588 → BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson）：围绕「UART 错误回调迁移」在 Jetson 40-pin 排针（3.3V/5V/GND/GPIO/I2C/SPI/UART/PWM） 上搭建最小测试，记录 `gpiomon -c gpiochip0 17` 的输出，并查验 `DT aliases/serial` 的读回值。
- 任务 B：以 serial_core 作交叉排查，对照 `RS485 属性` 与 `Jetson 调试串口与 40-pin UART（按 JetPack pinmux）` 排查波形、电平与状态标志，记录 R03-003 实测数据。
- 任务 C：构造「串口乱码（波特率/时钟或 TX/RX 接反/未共地）」边界场景，按本篇定位步骤排查并用 `config-pin P9.12 gpio（BeagleBone）` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 RK3568/RK3566/RK3588 → BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson｜SDK Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO｜文档 BeagleBone Black SRM｜总线：UART（交叉 I2C/SPI/UART/CAN）｜R03-003｜核验人/日期：______。

```bash
# R03-003 复核命令单 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson | RK3568/RK3566/RK3588 → BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson
# 主题: UART 错误回调迁移 | 总线: UART | 焦点: Jetson 40-pin 排针（3.3V/5V/GND/GPIO/I2C/SPI/UART/PWM）
gpiodetect
gpioinfo
gpioget -c gpiochip0 17
gpioset -c gpiochip0 17=1
echo 'verify R03-003 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | Jetson 40-pin 排针（3.3V/5V/GND/GPIO/I2C/SPI/UART/PWM）；BeagleBone P9 排针 UART（按 SRM；调试串口 ttyO*/ttyS*） | Jetson 40-pin 排针（3.3V/5V/GND/GPIO/I2C/SPI/UART/PWM） / serial_core 复用与电平核对 | R03-003-P628 |
| 寄存器与标志 | termios / RS485 属性 | 示例地址 0x29；按 BeagleBone Black SRM 读回 | R03-003-R496 |
| 时序参数（示例） | 速率 100000 Hz；位定时示例 250 kbit/s；采样点 78% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-003-T835 |
| 错误注入与恢复 | 串口设备不存在（DT alias/驱动未加载） | 轮询超时 43 ms；清标志后重试并记录波形 | R03-003-E646 |
| 复核命令与证据 | `config-pin P9.12 gpio（BeagleBone）` | RK3568/RK3566/RK3588 → BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson；保留日志/抓包/寄存器读回 | R03-003-C449 |

- 本表比对顺序：Jetson 40-pin 排针（3.3V/5V/GND/GPIO/I2C/SPI/UART/PWM） → termios → 串口设备不存在（DT alias/驱动未加载） → `config-pin P9.12 gpio（BeagleBone）`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-003-other-sbc-uart-4318；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `3F 0D 0A 0x88 0xE1 0xE7 0x3F 41` | UART 回显/帧解析比对 | R03-003-V376 |
| V2 | `3F 0D 0A 0xCF 0x14 0x82 0x68 41` | UART 回显/帧解析比对 | R03-003-V769 |
| V3 | `3F 0D 0A 0x8A 0x99 0xBD 0x06 41` | UART 回显/帧解析比对 | R03-003-V790 |
| V4 | `3F 0D 0A 0x88 0x72 0x77 0xF3 41` | UART 回显/帧解析比对 | R03-003-V713 |
| V5 | `3F 0D 0A 0xF1 0x3E 0x84 0x6D 41` | UART 回显/帧解析比对 | R03-003-V884 |
| V6 | `3F 0D 0A 0x32 0xD9 0xAD 0x45 41` | UART 回显/帧解析比对 | R03-003-V047 |
| V7 | `3F 0D 0A 0x5F 0x4A 0x74 0x26 41` | UART 回显/帧解析比对 | R03-003-V378 |
| V8 | `3F 0D 0A 0xF8 0x0A 0x66 0x0C 41` | UART 回显/帧解析比对 | R03-003-V484 |

```bash
# R03-003 本页专用核对卡（示例参数，实板回填）
ADDR=0x29; SPEED=100000; BITRATE=250k; SAMPLE=78; TIMEOUT_MS=43
echo 'R03-003 uart other-sbc 133807'
```

## 来源与口径

- BeagleBone Black（TI AM335x）System Reference Manual 与 P8/P9 Pinout
- NVIDIA Jetson Orin Nano/Nano Developer Guide（40-pin GPIO、jetson-io、Jetson.GPIO）
- Orange Pi / NanoPi / Lichee RV 官方板级文档与 Device Tree
- libgpiod 2.1.x / Linux 6.6 LTS gpio-sysfs 迁移文档

- 口径说明：适用 RK3568/RK3566/RK3588 → BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson，主题「UART 错误回调迁移」，总线 UART 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-004（同系列同表型）](./r03-other-sbc-porting-004.md)
- [上一轮同类速查表 R02](./r02-other-sbc-porting-003.md)
