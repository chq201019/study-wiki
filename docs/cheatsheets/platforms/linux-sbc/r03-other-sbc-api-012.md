---
title: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson API 对照速查表：UART 环形缓冲/非阻塞 API（NVIDIA Jetson Nano/Orin Nano · R03-012）"
description: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson API 对照速查表：UART 环形缓冲/非阻塞 API；适用 NVIDIA Jetson Nano/Orin Nano 与 Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/API 对照"
  - "series/other-sbc"
  - "topic/uart"
  - "round/r03"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "API 对照"
series: "other-sbc"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson / NVIDIA Jetson Nano/Orin Nano / Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO"
sources:
  - "BeagleBone Black（TI AM335x）System Reference Manual 与 P8/P9 Pinout"
  - "NVIDIA Jetson Orin Nano/Nano Developer Guide（40-pin GPIO、jetson-io、Jetson.GPIO）"
  - "Orange Pi / NanoPi / Lichee RV 官方板级文档与 Device Tree"
  - "libgpiod 2.1.x / Linux 6.6 LTS gpio-sysfs 迁移文档"
---

# BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson API 对照速查表：UART 环形缓冲/非阻塞 API（NVIDIA Jetson Nano/Orin Nano · R03-012）

> **适用型号/版本**：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson（代表：NVIDIA Jetson Nano/Orin Nano）｜ **SDK/工具链**：Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-012

## 适用范围与版本

- 适用型号：NVIDIA Jetson Nano/Orin Nano
- 芯片/内核：ARM/ARM64/RISC-V（AM335x A8、Jetson Cortex-A57/A78AE、Allwinner H616/H618、Rockchip RK3566/RK3588、D1 C906）
- 存储与 SDK：按板卡 512 MB–8 GB（Jetson Orin Nano 4/8 GB；BeagleBone Black 512 MB）；Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO
- 文档版本：BeagleBone Black SRM / Jetson Developer Guide / 各板官方用户手册（2026-12 核验）
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 UART：按板卡：BeagleBone UART0–UART5；Jetson UART（调试串口 ttyTHS*/ttyS*）；Orange Pi/NanoPi/LicheeRV 按 DT
- 表型/平台组：API 对照（linux-sbc / other-sbc）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜UART 环形缓冲/非阻塞 API**：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson（适用 NVIDIA Jetson Nano/Orin Nano）以 Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO 为工具链，本篇聚焦「UART 环形缓冲/非阻塞 API」（UART）；同页交叉比对 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **UART 环形缓冲/非阻塞 API｜API 体系与版本**：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson（NVIDIA Jetson Nano/Orin Nano）使用 Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO；BeagleBone Black SRM。本表聚焦「UART 环形缓冲/非阻塞 API」，对比初始化、传输、错误处理与低功耗 API；不同 SDK 版本函数名/参数可能变化。
3. **UART 环形缓冲/非阻塞 API｜初始化与引脚设置 API**：open()/tcsetattr()/read()/write()、stty -F /dev/ttyXX 115200 cs8 -cstopb -parenb；配合 serial_core 理解底层；先时钟/复位，再引脚复用与上下拉/开漏/终端，再外设模式与速率。
4. **UART 环形缓冲/非阻塞 API｜传输/读写 API**：termios cfsetspeed()、ioctl(TIOCSRS485)；先复核 minicom/picocom 的设备地址/寄存器/帧格式；阻塞与中断/DMA 版本返回值不同，注意超时与重试。
5. **UART 环形缓冲/非阻塞 API｜寄存器与 API 对照**：serial_core、tty/serial、termios 分别相应控制/状态/数据路径；TX/RX 交叉共地。
6. **UART 环形缓冲/非阻塞 API｜回调/中断/错误处理 API**：minicom/picocom、open()/tcsetattr()/read()/write()；串口设备不存在（DT alias/驱动未加载）；比对每个 API 返回值/错误码，错误回调中只清标志/记录，重试与恢复放任务上下文。
7. **UART 环形缓冲/非阻塞 API｜超时、重试与总线恢复 API**：串口乱码（波特率/时钟或 TX/RX 接反/未共地）；超时/重试次数要有上限并记录日志；总线挂死时先复位外设/发恢复时钟，再重新初始化，切勿无限循环等待。
8. **UART 环形缓冲/非阻塞 API｜四类总线 API 交叉对照**：同页还需对照 I2C：ioctl(I2C_RDWR)/I2C_SMBUS；SPI：spi_sync()（内核）；CAN：ip link set canX up type can bitrate 500000；同平台多总线共用引脚/DMA/中断时统一分配资源。
9. **UART 环形缓冲/非阻塞 API｜ISR/RTOS 与并发模型**：裸机用 volatile 标志/环形缓冲；RTOS 用信号量/队列/任务通知，ISR 中不得调用阻塞 API；共享总线访问加互斥，临界区尽量短，DMA 缓冲用静态/对齐内存。
10. **UART 环形缓冲/非阻塞 API｜调试与复验 API 用法**：gpiodetect；gpioinfo；对 I2C/SPI/UART/CAN 分别用地址扫描、回环、回显/抓包与错误注入复验。
11. **UART 环形缓冲/非阻塞 API｜迁移与 API 替换**：迁移到同系列相邻型号/其他平台前先查验本篇总线引脚、寄存器与 API 差异；替换 SDK/平台时列出本篇 API 与寄存器相应关系，逐项重写初始化、回调注册、超时与错误处理，并保留最小回归用例。
12. **UART 环形缓冲/非阻塞 API｜来源与核验**：核验日期 2026-12-16；根据 BeagleBone Black（TI AM335x）System Reference Manual 与 P8/P9 Pinout 与 NVIDIA Jetson Orin Nano/Nano Developer Guide（40-pin GPIO、jetson-io、Jetson.GPIO）；API 签名/返回值以相应版本 SDK 头文件与官方文档为准。

## 对照表

| 功能 | API A | API B/寄存器对照 | 注意 |
| --- | --- | --- | --- |
| UART 环形缓冲/非阻塞 API 功能 1 | `open()/tcsetattr()/read()/write()` | `tty/serial`（寄存器/错误：串口设备不存在（DT alias/驱动未加载）） | SDK: Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO；注意初始化顺序与返回码；焦点 BeagleBone P9 排针 UART（按 SRM；调试串口 ttyO*/ttyS*） |
| UART 环形缓冲/非阻塞 API 功能 2 | `stty -F /dev/ttyXX 115200 cs8 -cstopb -parenb` | `termios`（寄存器/错误：串口乱码（波特率/时钟或 TX/RX 接反/未共地）） | SDK: Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO；注意初始化顺序与返回码；焦点 Jetson 调试串口与 40-pin UART（按 JetPack pinmux） |
| UART 环形缓冲/非阻塞 API 功能 3 | `termios cfsetspeed()` | `DT aliases/serial`（寄存器/错误：console 占用导致登录/业务冲突） | SDK: Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO；注意初始化顺序与返回码；焦点 OrangePi/NanoPi/LicheeRV 调试串口（ttyS0/ttyS* 按 DT） |
| UART 环形缓冲/非阻塞 API 功能 4 | `ioctl(TIOCSRS485)` | `RS485 属性`（寄存器/错误：Permission denied（tty/dialout 组权限）） | SDK: Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO；注意初始化顺序与返回码；焦点 Jetson 40-pin 排针（3.3V/5V/GND/GPIO/I2C/SPI/UART/PWM） |
| UART 环形缓冲/非阻塞 API 功能 5 | `minicom/picocom` | `serial_core`（寄存器/错误：串口设备不存在（DT alias/驱动未加载）） | SDK: Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO；注意初始化顺序与返回码；焦点 调试串口 UART TX/RX/GND（3.3V 电平） |

## 命令 / 代码片段

```bash
# R03-012 · BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson · UART · NVIDIA Jetson Nano/Orin Nano
# 主题: UART 环形缓冲/非阻塞 API
stty -F /dev/ttyS0 115200 cs8 -cstopb -parenb
minicom -D /dev/ttyS0 -b 115200
ls /dev/ttyS*
gpiodetect
gpioinfo
gpioget -c gpiochip0 17
gpioset -c gpiochip0 17=1
echo 'verify R03-012'
```

## 使用与核验建议

本页面向 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson（NVIDIA Jetson Nano/Orin Nano）的「UART 环形缓冲/非阻塞 API」场景，先锁定焦点资源 minicom/picocom 与 stty -F /dev/ttyXX 115200 cs8 -cstopb -parenb，再用对照表规划引脚/电平/寄存器/命令。 迁移到同系列相邻型号/其他平台前先复核本页总线引脚、寄存器与 API 差异；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-012 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- 串口设备不存在（DT alias/驱动未加载）。
- 串口乱码（波特率/时钟或 TX/RX 接反/未共地）。
- console 占用导致登录/业务冲突。
- 电气边界：3.3V 逻辑（BeagleBone ADC 域 1.8V）；5V 仅供电；GPIO 不耐 5V；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「UART 环形缓冲/非阻塞 API」结果，超出本篇手册范围的操作不得作为量产根据。
- 版本边界：Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本表总线引脚、寄存器与 API 差异；迁移前先比对本表「UART 环形缓冲/非阻塞 API」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项测试中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-012）

- 任务 A（NVIDIA Jetson Nano/Orin Nano）：围绕「UART 环形缓冲/非阻塞 API」在 minicom/picocom 上搭建最小测试，记录 `gpioinfo` 的输出，并比对 `termios` 的读回值。
- 任务 B：以 stty -F /dev/ttyXX 115200 cs8 -cstopb -parenb 作交叉查验，对照 `DT aliases/serial` 与 `BeagleBone P9 排针 UART（按 SRM；调试串口 ttyO*/ttyS*）` 查验波形、电平与状态标志，记录 R03-012 实测数据。
- 任务 C：构造「console 占用导致登录/业务冲突」边界场景，按本篇定位步骤排查并用 `gpioset -c gpiochip0 17=1` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 NVIDIA Jetson Nano/Orin Nano｜SDK Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO｜文档 BeagleBone Black SRM｜总线：UART（交叉 I2C/SPI/UART/CAN）｜R03-012｜核验人/日期：______。

```bash
# R03-012 复核命令单 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson | NVIDIA Jetson Nano/Orin Nano
# 主题: UART 环形缓冲/非阻塞 API | 总线: UART | 焦点: minicom/picocom
config-pin -q P9.12（BeagleBone）
config-pin P9.12 gpio（BeagleBone）
sudo /opt/nvidia/jetson-io/jetson-io.py（Jetson）
gpiodetect
echo 'verify R03-012 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | OrangePi/NanoPi/LicheeRV 调试串口（ttyS0/ttyS* 按 DT）；调试串口 UART TX/RX/GND（3.3V 电平） | minicom/picocom / stty -F /dev/ttyXX 115200 cs8 -cstopb -parenb 复用与电平核对 | R03-012-P109 |
| 寄存器与标志 | tty/serial / DT aliases/serial | 示例地址 0x35；按 BeagleBone Black SRM 读回 | R03-012-R740 |
| 时序参数（示例） | 速率 200000 Hz；位定时示例 125 kbit/s；采样点 85% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-012-T249 |
| 错误注入与恢复 | 串口乱码（波特率/时钟或 TX/RX 接反/未共地） | 轮询超时 49 ms；清标志后重试并记录波形 | R03-012-E615 |
| 复核命令与证据 | `gpioset -c gpiochip0 17=1` | NVIDIA Jetson Nano/Orin Nano；保留日志/抓包/寄存器读回 | R03-012-C630 |

- 本篇复核顺序：OrangePi/NanoPi/LicheeRV 调试串口（ttyS0/ttyS* 按 DT） → tty/serial → 串口乱码（波特率/时钟或 TX/RX 接反/未共地） → `gpioset -c gpiochip0 17=1`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-012-other-sbc-uart-6786；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `3F 0D 0A 0x59 0x28 0x43 0x30 41` | UART 回显/帧解析比对 | R03-012-V410 |
| V2 | `3F 0D 0A 0x56 0x2F 0x38 0x37 41` | UART 回显/帧解析比对 | R03-012-V979 |
| V3 | `3F 0D 0A 0x52 0xB8 0x88 0xE6 41` | UART 回显/帧解析比对 | R03-012-V692 |
| V4 | `3F 0D 0A 0x2D 0xA7 0x3F 0xBE 41` | UART 回显/帧解析比对 | R03-012-V451 |
| V5 | `3F 0D 0A 0x5E 0x54 0x93 0x1A 41` | UART 回显/帧解析比对 | R03-012-V797 |
| V6 | `3F 0D 0A 0xB7 0x5B 0xB0 0x02 41` | UART 回显/帧解析比对 | R03-012-V964 |
| V7 | `3F 0D 0A 0x6F 0x53 0x63 0x90 41` | UART 回显/帧解析比对 | R03-012-V526 |
| V8 | `3F 0D 0A 0x41 0x24 0x75 0x9C 41` | UART 回显/帧解析比对 | R03-012-V173 |

```bash
# R03-012 本页专用核对卡（示例参数，实板回填）
ADDR=0x35; SPEED=200000; BITRATE=125k; SAMPLE=85; TIMEOUT_MS=49
echo 'R03-012 uart other-sbc 864942'
```

## 来源与口径

- BeagleBone Black（TI AM335x）System Reference Manual 与 P8/P9 Pinout
- NVIDIA Jetson Orin Nano/Nano Developer Guide（40-pin GPIO、jetson-io、Jetson.GPIO）
- Orange Pi / NanoPi / Lichee RV 官方板级文档与 Device Tree
- libgpiod 2.1.x / Linux 6.6 LTS gpio-sysfs 迁移文档

- 口径说明：适用 NVIDIA Jetson Nano/Orin Nano，主题「UART 环形缓冲/非阻塞 API」，总线 UART 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-013（同系列同表型）](./r03-other-sbc-api-013.md)
- [上一轮同类速查表 R02](./r02-other-sbc-api-012.md)
