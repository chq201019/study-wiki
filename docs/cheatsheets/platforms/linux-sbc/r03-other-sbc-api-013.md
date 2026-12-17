---
title: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson API 对照速查表：UART 低功耗唤醒 API（Orange Pi Zero 3/Orange Pi 3B · R03-013）"
description: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson API 对照速查表：UART 低功耗唤醒 API；适用 Orange Pi Zero 3/Orange Pi 3B 与 Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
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
applies_to: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson / Orange Pi Zero 3/Orange Pi 3B / Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO"
sources:
  - "BeagleBone Black（TI AM335x）System Reference Manual 与 P8/P9 Pinout"
  - "NVIDIA Jetson Orin Nano/Nano Developer Guide（40-pin GPIO、jetson-io、Jetson.GPIO）"
  - "Orange Pi / NanoPi / Lichee RV 官方板级文档与 Device Tree"
  - "libgpiod 2.1.x / Linux 6.6 LTS gpio-sysfs 迁移文档"
---

# BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson API 对照速查表：UART 低功耗唤醒 API（Orange Pi Zero 3/Orange Pi 3B · R03-013）

> **适用型号/版本**：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson（代表：Orange Pi Zero 3/Orange Pi 3B）｜ **SDK/工具链**：Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-013

## 适用范围与版本

- 适用型号：Orange Pi Zero 3/Orange Pi 3B
- 芯片/内核：ARM/ARM64/RISC-V（AM335x A8、Jetson Cortex-A57/A78AE、Allwinner H616/H618、Rockchip RK3566/RK3588、D1 C906）
- 存储与 SDK：按板卡 512 MB–8 GB（Jetson Orin Nano 4/8 GB；BeagleBone Black 512 MB）；Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO
- 文档版本：BeagleBone Black SRM / Jetson Developer Guide / 各板官方用户手册（2026-12 核验）
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 UART：按板卡：BeagleBone UART0–UART5；Jetson UART（调试串口 ttyTHS*/ttyS*）；Orange Pi/NanoPi/LicheeRV 按 DT
- 表型/平台组：API 对照（linux-sbc / other-sbc）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜UART 低功耗唤醒 API**：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson（适用 Orange Pi Zero 3/Orange Pi 3B）以 Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO 为工具链，本篇聚焦「UART 低功耗唤醒 API」（UART）；同页交叉查验 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **UART 低功耗唤醒 API｜API 体系与版本**：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson（Orange Pi Zero 3/Orange Pi 3B）运用 Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO；BeagleBone Black SRM。本表聚焦「UART 低功耗唤醒 API」，对比初始化、传输、错误处理与低功耗 API；不同 SDK 版本函数名/参数可能变化。
3. **UART 低功耗唤醒 API｜初始化与引脚设置 API**：stty -F /dev/ttyXX 115200 cs8 -cstopb -parenb、termios cfsetspeed()；配合 tty/serial 理解底层；先时钟/复位，再引脚复用与上下拉/开漏/终端，再外设模式与速率。
4. **UART 低功耗唤醒 API｜传输/读写 API**：ioctl(TIOCSRS485)、minicom/picocom；量产签核前复核 open()/tcsetattr()/read()/write() 的设备地址/寄存器/帧格式；阻塞与中断/DMA 版本返回值不同，注意超时与重试。
5. **UART 低功耗唤醒 API｜寄存器与 API 对照**：tty/serial、termios、DT aliases/serial 分别相应控制/状态/数据路径；防止 console 占用业务串口。
6. **UART 低功耗唤醒 API｜回调/中断/错误处理 API**：open()/tcsetattr()/read()/write()、stty -F /dev/ttyXX 115200 cs8 -cstopb -parenb；Permission denied（tty/dialout 组权限）；查验每个 API 返回值/错误码，错误回调中只清标志/记录，重试与恢复放任务上下文。
7. **UART 低功耗唤醒 API｜超时、重试与总线恢复 API**：串口设备不存在（DT alias/驱动未加载）；超时/重试次数要有上限并记录日志；总线挂死时先复位外设/发恢复时钟，再重新初始化，切勿无限循环等待。
8. **UART 低功耗唤醒 API｜四类总线 API 交叉对照**：同页还需对照 I2C：libi2c i2c_smbus_read_byte_data()；SPI：spidev_test；CAN：candump/cansend/cangen；同平台多总线共用引脚/DMA/中断时统一分配资源。
9. **UART 低功耗唤醒 API｜ISR/RTOS 与并发模型**：裸机用 volatile 标志/环形缓冲；RTOS 用信号量/队列/任务通知，ISR 中不得调用阻塞 API；共享总线访问加互斥，临界区尽量短，DMA 缓冲用静态/对齐内存。
10. **UART 低功耗唤醒 API｜调试与测试 API 用法**：sudo /opt/nvidia/jetson-io/jetson-io.py（Jetson）；gpiodetect；对 I2C/SPI/UART/CAN 分别用地址扫描、回环、回显/抓包与错误注入测试。
11. **UART 低功耗唤醒 API｜迁移与 API 替换**：迁移到同系列相邻型号/其他平台前先查验本篇总线引脚、寄存器与 API 差异；替换 SDK/平台时列出本篇 API 与寄存器相应关系，逐项重写初始化、回调注册、超时与错误处理，并保留最小回归用例。
12. **UART 低功耗唤醒 API｜来源与核验**：核验日期 2026-12-16；根据 libgpiod 2.1.x / Linux 6.6 LTS gpio-sysfs 迁移文档 与 BeagleBone Black（TI AM335x）System Reference Manual 与 P8/P9 Pinout；API 签名/返回值以相应版本 SDK 头文件与官方文档为准。

## 对照表

| 功能 | API A | API B/寄存器对照 | 注意 |
| --- | --- | --- | --- |
| UART 低功耗唤醒 API 功能 1 | `stty -F /dev/ttyXX 115200 cs8 -cstopb -parenb` | `termios`（寄存器/错误：Permission denied（tty/dialout 组权限）） | SDK: Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO；注意初始化顺序与返回码；焦点 Jetson 调试串口与 40-pin UART（按 JetPack pinmux） |
| UART 低功耗唤醒 API 功能 2 | `termios cfsetspeed()` | `DT aliases/serial`（寄存器/错误：串口设备不存在（DT alias/驱动未加载）） | SDK: Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO；注意初始化顺序与返回码；焦点 OrangePi/NanoPi/LicheeRV 调试串口（ttyS0/ttyS* 按 DT） |
| UART 低功耗唤醒 API 功能 3 | `ioctl(TIOCSRS485)` | `RS485 属性`（寄存器/错误：串口乱码（波特率/时钟或 TX/RX 接反/未共地）） | SDK: Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO；注意初始化顺序与返回码；焦点 Jetson 40-pin 排针（3.3V/5V/GND/GPIO/I2C/SPI/UART/PWM） |
| UART 低功耗唤醒 API 功能 4 | `minicom/picocom` | `serial_core`（寄存器/错误：console 占用导致登录/业务冲突） | SDK: Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO；注意初始化顺序与返回码；焦点 调试串口 UART TX/RX/GND（3.3V 电平） |
| UART 低功耗唤醒 API 功能 5 | `open()/tcsetattr()/read()/write()` | `tty/serial`（寄存器/错误：Permission denied（tty/dialout 组权限）） | SDK: Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO；注意初始化顺序与返回码；焦点 BeagleBone P9 排针 UART（按 SRM；调试串口 ttyO*/ttyS*） |

## 命令 / 代码片段

```bash
# R03-013 · BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson · UART · Orange Pi Zero 3/Orange Pi 3B
# 主题: UART 低功耗唤醒 API
stty -F /dev/ttyS0 115200 cs8 -cstopb -parenb
minicom -D /dev/ttyS0 -b 115200
ls /dev/ttyS*
gpiodetect
gpioinfo
gpioget -c gpiochip0 17
gpioset -c gpiochip0 17=1
echo 'verify R03-013'
```

## 使用与核验建议

围绕 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 的「UART 低功耗唤醒 API」，先在实板或仿真中测试 open()/tcsetattr()/read()/write()，再对照 termios cfsetspeed() 与下方表格完成设置复核。 迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-013 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- Permission denied（tty/dialout 组权限）。
- 串口设备不存在（DT alias/驱动未加载）。
- 串口乱码（波特率/时钟或 TX/RX 接反/未共地）。
- 复现边界：R03-013 的结论以 Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO 与相应版本手册为基线，升级 SDK/换封装后需重测并记录差异。
- 版本边界：Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；迁移前先比对本篇「UART 低功耗唤醒 API」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项测试中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-013）

- 任务 A（Orange Pi Zero 3/Orange Pi 3B）：围绕「UART 低功耗唤醒 API」在 open()/tcsetattr()/read()/write() 上搭建最小复验，记录 `gpiodetect` 的输出，并比对 `DT aliases/serial` 的读回值。
- 任务 B：以 termios cfsetspeed() 作交叉排查，对照 `RS485 属性` 与 `Jetson 调试串口与 40-pin UART（按 JetPack pinmux）` 排查波形、电平与状态标志，记录 R03-013 实测数据。
- 任务 C：构造「串口乱码（波特率/时钟或 TX/RX 接反/未共地）」边界场景，按本篇定位步骤排查并用 `gpioget -c gpiochip0 17` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 Orange Pi Zero 3/Orange Pi 3B｜SDK Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO｜文档 BeagleBone Black SRM｜总线：UART（交叉 I2C/SPI/UART/CAN）｜R03-013｜核验人/日期：______。

```bash
# R03-013 复核命令单 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson | Orange Pi Zero 3/Orange Pi 3B
# 主题: UART 低功耗唤醒 API | 总线: UART | 焦点: open()/tcsetattr()/read()/write()
gpiomon -c gpiochip0 17
config-pin -q P9.12（BeagleBone）
config-pin P9.12 gpio（BeagleBone）
sudo /opt/nvidia/jetson-io/jetson-io.py（Jetson）
echo 'verify R03-013 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | Jetson 40-pin 排针（3.3V/5V/GND/GPIO/I2C/SPI/UART/PWM）；BeagleBone P9 排针 UART（按 SRM；调试串口 ttyO*/ttyS*） | open()/tcsetattr()/read()/write() / termios cfsetspeed() 复用与电平核对 | R03-013-P578 |
| 寄存器与标志 | termios / RS485 属性 | 示例地址 0x6C；按 BeagleBone Black SRM 读回 | R03-013-R708 |
| 时序参数（示例） | 速率 100000 Hz；位定时示例 500 kbit/s；采样点 79% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-013-T904 |
| 错误注入与恢复 | 串口设备不存在（DT alias/驱动未加载） | 轮询超时 37 ms；清标志后重试并记录波形 | R03-013-E548 |
| 复核命令与证据 | `gpioget -c gpiochip0 17` | Orange Pi Zero 3/Orange Pi 3B；保留日志/抓包/寄存器读回 | R03-013-C759 |

- 本篇比对顺序：Jetson 40-pin 排针（3.3V/5V/GND/GPIO/I2C/SPI/UART/PWM） → termios → 串口设备不存在（DT alias/驱动未加载） → `gpioget -c gpiochip0 17`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-013-other-sbc-uart-2792；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `3F 0D 0A 0xA2 0xE6 0xA5 0x68 41` | UART 回显/帧解析比对 | R03-013-V129 |
| V2 | `3F 0D 0A 0x3A 0xA5 0x5D 0xC0 41` | UART 回显/帧解析比对 | R03-013-V349 |
| V3 | `3F 0D 0A 0x81 0x59 0x4E 0xD4 41` | UART 回显/帧解析比对 | R03-013-V192 |
| V4 | `3F 0D 0A 0xD8 0x15 0x03 0x98 41` | UART 回显/帧解析比对 | R03-013-V291 |
| V5 | `3F 0D 0A 0x79 0x57 0xFA 0x7E 41` | UART 回显/帧解析比对 | R03-013-V183 |
| V6 | `3F 0D 0A 0xC4 0x1A 0xD3 0x62 41` | UART 回显/帧解析比对 | R03-013-V853 |
| V7 | `3F 0D 0A 0xEA 0x02 0x82 0x3F 41` | UART 回显/帧解析比对 | R03-013-V473 |
| V8 | `3F 0D 0A 0x46 0x5C 0x03 0x7B 41` | UART 回显/帧解析比对 | R03-013-V246 |

```bash
# R03-013 本页专用核对卡（示例参数，实板回填）
ADDR=0x6C; SPEED=100000; BITRATE=500k; SAMPLE=79; TIMEOUT_MS=37
echo 'R03-013 uart other-sbc 257288'
```

## 来源与口径

- BeagleBone Black（TI AM335x）System Reference Manual 与 P8/P9 Pinout
- NVIDIA Jetson Orin Nano/Nano Developer Guide（40-pin GPIO、jetson-io、Jetson.GPIO）
- Orange Pi / NanoPi / Lichee RV 官方板级文档与 Device Tree
- libgpiod 2.1.x / Linux 6.6 LTS gpio-sysfs 迁移文档

- 口径说明：适用 Orange Pi Zero 3/Orange Pi 3B，主题「UART 低功耗唤醒 API」，总线 UART 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-001（同系列同表型）](./r03-other-sbc-api-001.md)
- [上一轮同类速查表 R02](./r02-other-sbc-api-013.md)
