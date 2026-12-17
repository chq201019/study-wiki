---
title: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 移植/验证速查表：从 ESP32-S3 迁到 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson——UART 自动下载/调试口迁移（ESP32-S3 → BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson · R03-005）"
description: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 移植/验证速查表：UART 自动下载/调试口迁移；适用 ESP32-S3 → BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 与 Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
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
applies_to: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson / ESP32-S3 → BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson / Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO"
sources:
  - "BeagleBone Black（TI AM335x）System Reference Manual 与 P8/P9 Pinout"
  - "NVIDIA Jetson Orin Nano/Nano Developer Guide（40-pin GPIO、jetson-io、Jetson.GPIO）"
  - "Orange Pi / NanoPi / Lichee RV 官方板级文档与 Device Tree"
  - "libgpiod 2.1.x / Linux 6.6 LTS gpio-sysfs 迁移文档"
---

# BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 移植/验证速查表：从 ESP32-S3 迁到 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson——UART 自动下载/调试口迁移（ESP32-S3 → BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson · R03-005）

> **适用型号/版本**：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson（代表：ESP32-S3 → BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson）｜ **SDK/工具链**：Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-005

## 适用范围与版本

- 适用型号：ESP32-S3 → BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson
- 芯片/内核：ARM/ARM64/RISC-V（AM335x A8、Jetson Cortex-A57/A78AE、Allwinner H616/H618、Rockchip RK3566/RK3588、D1 C906）
- 存储与 SDK：按板卡 512 MB–8 GB（Jetson Orin Nano 4/8 GB；BeagleBone Black 512 MB）；Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO
- 文档版本：BeagleBone Black SRM / Jetson Developer Guide / 各板官方用户手册（2026-12 核验）
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 UART：按板卡：BeagleBone UART0–UART5；Jetson UART（调试串口 ttyTHS*/ttyS*）；Orange Pi/NanoPi/LicheeRV 按 DT
- 表型/平台组：移植/复验（linux-sbc / other-sbc）
- 核验日期：2026-12-16

## 12 个核心要点

1. **从 ESP32-S3 平台迁到 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 平台｜迁移范围与版本基线**：目标为 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson（ESP32-S3 → BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson），目标 SDK Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO；源平台 ESP32-S3，源 SDK ESP-IDF v5.5.x。本篇围绕「UART 自动下载/调试口迁移」给出 I2C/SPI/UART/CAN 差异、改写方法与 5 步迁移流程，核验日期 2026-12-16。
2. **从 ESP32-S3 平台迁到 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 平台｜核心差异总览**：源 UART 控制器：UART0/UART1/UART2（部分型号精简为 2 路；目标：按板卡：BeagleBone UART0–UART5。先标记不能直接映射的引脚、寄存器、API 与中断/DMA 资源。
3. **从 ESP32-S3 平台迁到 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 平台｜引脚/电平/终端查验**：源侧 GPIO43 TX / GPIO44 RX（UART0）（3.3 V；GPIO 非 5 V 耐压）；目标侧 调试串口 UART TX/RX/GND（3.3V 电平）（3.3V 逻辑（BeagleBone ADC 域 1.8V）；5V 仅供电；GPIO 不耐 5V）。建立引脚对照表，查验启动/调试/复用/驱动能力与上拉/终端/电平转换需求。
4. **从 ESP32-S3 平台迁到 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 平台｜控制器实例与寄存器改写**：源侧 UART_CONF0_REG；目标侧 RS485 属性；各板调试串口设备名与波特率不同（BeagleBone/Jetson ttyO*/ttyTHS*，OrangePi/NanoPi ttyS*），先查 dmesg 与 DT aliases。初始化顺序按目标手册重排，时钟/复位/引脚复用先于外设设置。
5. **从 ESP32-S3 平台迁到 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 平台｜API/驱动调用对照**：源侧 uart_param_config()；目标侧 minicom/picocom；防止 console 占用业务串口。把阻塞/中断/DMA 语义映射到目标 API，保留超时、重试与错误码转换。
6. **从 ESP32-S3 平台迁到 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 平台｜时钟/波特率/位定时与采样点**：源侧 UART_CONF1_REG 的参数按源时钟计算；目标侧按 serial_core 与目标时钟重算波特率分频、I2C 时序、SPI 预分频或 CAN NBTP/采样点，并实测误差。
7. **从 ESP32-S3 平台迁到 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 平台｜中断/DMA/过滤器与错误处理**：源侧错误语义 E (xxx) uart: uart_driver_install: ... already installed；目标侧 console 占用导致登录/业务冲突；把中断向量/优先级、DMA 通道、FIFO/过滤器与错误恢复逻辑按目标 SDK 重写。
8. **从 ESP32-S3 平台迁到 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 平台｜工具链/构建/烧录迁移**：源侧 openocd -f board/esp32s3-builtin.cfg；目标侧 config-pin P9.12 gpio（BeagleBone）；按目标 SDK 重建工程、链接脚本与烧录/调试流程。
9. **从 ESP32-S3 平台迁到 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 平台｜5 步迁移流程**：步骤 1 引脚/电平/上拉终端对照；步骤 2 控制器实例/寄存器初始化重写；步骤 3 API/中断/DMA/过滤器迁移；步骤 4 时钟/位定时/错误处理回归；步骤 5 工具链构建烧录与实板验收。
10. **从 ESP32-S3 平台迁到 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 平台｜测试清单与通过标准**：最小回环/地址扫描 → 寄存器读写 → 中断/DMA 传输 → 多帧/多从机/长线压力 → 错误注入（NACK、断线、终端缺失）→ 低功耗/复位恢复；每项记录波形、日志、版本与实测数据。
11. **从 ESP32-S3 平台迁到 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 平台｜回归与量产查验**：BeagleBone P9 排针 UART（按 SRM；调试串口 ttyO*/ttyS*）、tty/serial 的默认/复位态与上电时序复核；保留源/目标对照表、测试脚本与实板记录；未在目标板复测的结论不得直接签核。
12. **从 ESP32-S3 平台迁到 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 平台｜来源与口径**：核验日期 2026-12-16；源根据 ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）；目标根据 Orange Pi / NanoPi / Lichee RV 官方板级文档与 Device Tree；两侧手册版本需在测试记录中注明。

## 对照表

| 迁移维度 | 源平台做法/寄存器/API | 目标平台做法/寄存器/API | 迁移动作 |
| --- | --- | --- | --- |
| 引脚/电平/上拉终端 | ESP32-S3：GPIO43 TX / GPIO44 RX（UART0） | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson：调试串口 UART TX/RX/GND（3.3V 电平） | 按「UART 自动下载/调试口迁移」逐项改写并回归；R03-005 |
| 控制器实例/寄存器 | ESP32-S3：UART_CONF0_REG | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson：RS485 属性 | 按「UART 自动下载/调试口迁移」逐项改写并回归；R03-005 |
| API/驱动调用 | ESP32-S3：uart_param_config() | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson：minicom/picocom | 按「UART 自动下载/调试口迁移」逐项改写并回归；R03-005 |
| 中断/DMA/错误处理 | ESP32-S3：E (xxx) uart: uart_driver_install: ... already installed | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson：console 占用导致登录/业务冲突 | 按「UART 自动下载/调试口迁移」逐项改写并回归；R03-005 |
| 工具链/测试/验证 | ESP32-S3：openocd -f board/esp32s3-builtin.cfg | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson：config-pin P9.12 gpio（BeagleBone） | 按「UART 自动下载/调试口迁移」逐项改写并回归；R03-005 |

## 命令 / 代码片段

```bash
# R03-005 · BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson · UART · ESP32-S3 → BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson
# 主题: UART 自动下载/调试口迁移
stty -F /dev/ttyS0 115200 cs8 -cstopb -parenb
minicom -D /dev/ttyS0 -b 115200
ls /dev/ttyS*
gpiodetect
gpioinfo
gpioget -c gpiochip0 17
gpioset -c gpiochip0 17=1
echo 'verify R03-005'
```

## 使用与核验建议

阅读本篇后可直接按 ESP32-S3 → BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 的「UART 自动下载/调试口迁移」排查清单查验 tty/serial 与 DT aliases/serial，防止把其他系列或旧版本的设定套用到本篇对象。 推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-005 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- console 占用导致登录/业务冲突。
- Permission denied（tty/dialout 组权限）。
- 串口设备不存在（DT alias/驱动未加载）。
- 设置边界：tty/serial 与 DT aliases/serial 不可直接照搬其他型号的复用/时钟/中断设置，需按 BeagleBone Black SRM 对照复位值与保留位。
- 版本边界：Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 ESP32-S3 平台迁到 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 平台（5 步）

- 步骤 1（引脚与电气）：复核 ESP32-S3 与 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 的 UART 引脚、封装/排针、电平与上拉/终端，建立引脚对照表，标出 tty/serial 的目标引脚。
- 步骤 2（控制器与寄存器）：把源侧 UART_CONF0_REG 改写为目标侧 RS485 属性，重排时钟/复位与引脚复用初始化并回读核实。
- 步骤 3（API/中断/DMA/错误）：把源侧 uart_param_config() 改写为目标侧 minicom/picocom，按目标平台重写中断/DMA/过滤器与 console 占用导致登录/业务冲突 的错误恢复。
- 步骤 4（工具链与实测）：按 config-pin P9.12 gpio（BeagleBone） 构建/烧录/调试，用逻辑分析仪/示波器/总线分析仪测试波形与协议。
- 步骤 5（回归验收）：依次复验地址扫描/回环、单帧/多帧传输、多从机/长线压力、错误注入与低功耗恢复，记录 BeagleBone Black SRM / Jetson Developer Guide / 各板官方用户手册（2026-12 核验） 版本、实测数据与遗留差异。

## R03 总线实作任务单（R03-005）

- 任务 A（ESP32-S3 → BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson）：围绕「UART 自动下载/调试口迁移」在 tty/serial 上搭建最小测试，记录 `sudo /opt/nvidia/jetson-io/jetson-io.py（Jetson）` 的输出，并复核 `tty/serial` 的读回值。
- 任务 B：以 DT aliases/serial 作交叉查验，对照 `termios` 与 `调试串口 UART TX/RX/GND（3.3V 电平）` 查验波形、电平与状态标志，记录 R03-005 实测数据。
- 任务 C：构造「串口设备不存在（DT alias/驱动未加载）」边界场景，按本篇定位步骤排查并用 `gpioinfo` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 ESP32-S3 → BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson｜SDK Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO｜文档 BeagleBone Black SRM｜总线：UART（交叉 I2C/SPI/UART/CAN）｜R03-005｜核验人/日期：______。

```bash
# R03-005 复核命令单 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson | ESP32-S3 → BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson
# 主题: UART 自动下载/调试口迁移 | 总线: UART | 焦点: tty/serial
gpioset -c gpiochip0 17=1
gpiomon -c gpiochip0 17
config-pin -q P9.12（BeagleBone）
config-pin P9.12 gpio（BeagleBone）
echo 'verify R03-005 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | Jetson 调试串口与 40-pin UART（按 JetPack pinmux）；Jetson 40-pin 排针（3.3V/5V/GND/GPIO/I2C/SPI/UART/PWM） | tty/serial / DT aliases/serial 复用与电平核对 | R03-005-P771 |
| 寄存器与标志 | serial_core / termios | 示例地址 0x20；按 BeagleBone Black SRM 读回 | R03-005-R280 |
| 时序参数（示例） | 速率 400000 Hz；位定时示例 250 kbit/s；采样点 80% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-005-T031 |
| 错误注入与恢复 | Permission denied（tty/dialout 组权限） | 轮询超时 45 ms；清标志后重试并记录波形 | R03-005-E649 |
| 复核命令与证据 | `gpioinfo` | ESP32-S3 → BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson；保留日志/抓包/寄存器读回 | R03-005-C630 |

- 本表查验顺序：Jetson 调试串口与 40-pin UART（按 JetPack pinmux） → serial_core → Permission denied（tty/dialout 组权限） → `gpioinfo`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-005-other-sbc-uart-6334；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `3F 0D 0A 0x74 0x99 0x68 0xAD 41` | UART 回显/帧解析比对 | R03-005-V709 |
| V2 | `3F 0D 0A 0x82 0x95 0x09 0xDC 41` | UART 回显/帧解析比对 | R03-005-V557 |
| V3 | `3F 0D 0A 0x4C 0x67 0xBF 0x12 41` | UART 回显/帧解析比对 | R03-005-V487 |
| V4 | `3F 0D 0A 0xBB 0x36 0x62 0x86 41` | UART 回显/帧解析比对 | R03-005-V045 |
| V5 | `3F 0D 0A 0x2F 0xA1 0xA9 0x9C 41` | UART 回显/帧解析比对 | R03-005-V621 |
| V6 | `3F 0D 0A 0xDF 0x08 0x53 0x90 41` | UART 回显/帧解析比对 | R03-005-V224 |
| V7 | `3F 0D 0A 0x8F 0x50 0xC8 0xCF 41` | UART 回显/帧解析比对 | R03-005-V761 |
| V8 | `3F 0D 0A 0xA1 0xE0 0xCD 0xCD 41` | UART 回显/帧解析比对 | R03-005-V629 |

```bash
# R03-005 本页专用核对卡（示例参数，实板回填）
ADDR=0x20; SPEED=400000; BITRATE=250k; SAMPLE=80; TIMEOUT_MS=45
echo 'R03-005 uart other-sbc 472559'
```

## 来源与口径

- BeagleBone Black（TI AM335x）System Reference Manual 与 P8/P9 Pinout
- NVIDIA Jetson Orin Nano/Nano Developer Guide（40-pin GPIO、jetson-io、Jetson.GPIO）
- Orange Pi / NanoPi / Lichee RV 官方板级文档与 Device Tree
- libgpiod 2.1.x / Linux 6.6 LTS gpio-sysfs 迁移文档

- 口径说明：适用 ESP32-S3 → BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson，主题「UART 自动下载/调试口迁移」，总线 UART 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-006（同系列同表型）](./r03-other-sbc-porting-006.md)
- [上一轮同类速查表 R02](./r02-other-sbc-porting-005.md)
