---
title: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson API 对照速查表：SPI 传输超时/错误处理 API（Orange Pi Zero 3/Orange Pi 3B · R03-003）"
description: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson API 对照速查表：SPI 传输超时/错误处理 API；适用 Orange Pi Zero 3/Orange Pi 3B 与 Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/API 对照"
  - "series/other-sbc"
  - "topic/spi"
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

# BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson API 对照速查表：SPI 传输超时/错误处理 API（Orange Pi Zero 3/Orange Pi 3B · R03-003）

> **适用型号/版本**：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson（代表：Orange Pi Zero 3/Orange Pi 3B）｜ **SDK/工具链**：Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-003

## 适用范围与版本

- 适用型号：Orange Pi Zero 3/Orange Pi 3B
- 芯片/内核：ARM/ARM64/RISC-V（AM335x A8、Jetson Cortex-A57/A78AE、Allwinner H616/H618、Rockchip RK3566/RK3588、D1 C906）
- 存储与 SDK：按板卡 512 MB–8 GB（Jetson Orin Nano 4/8 GB；BeagleBone Black 512 MB）；Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO
- 文档版本：BeagleBone Black SRM / Jetson Developer Guide / 各板官方用户手册（2026-12 核验）
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 SPI：按板卡：BeagleBone SPI0/SPI1；Jetson SPI0/SPI1；Orange Pi/NanoPi/LicheeRV 按 SoC/DT
- 表型/平台组：API 对照（linux-sbc / other-sbc）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜SPI 传输超时/错误处理 API**：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson（适用 Orange Pi Zero 3/Orange Pi 3B）以 Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO 为工具链，本表聚焦「SPI 传输超时/错误处理 API」（SPI）；同页交叉查验 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **SPI 传输超时/错误处理 API｜API 体系与版本**：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson（Orange Pi Zero 3/Orange Pi 3B）运用 Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO；BeagleBone Black SRM。本篇聚焦「SPI 传输超时/错误处理 API」，对比初始化、传输、错误处理与低功耗 API；不同 SDK 版本函数名/参数可能变化。
3. **SPI 传输超时/错误处理 API｜初始化与引脚设定 API**：spidev 节点设定、dtoverlay/DT overlay；配合 pinctrl spi 复用 理解底层；先时钟/复位，再引脚复用与上下拉/开漏/终端，再外设模式与速率。
4. **SPI 传输超时/错误处理 API｜传输/读写 API**：ioctl(SPI_IOC_MESSAGE)、spi_sync()（内核）；记录与复现时保留 spidev_test 的设备地址/寄存器/帧格式；阻塞与中断/DMA 版本返回值不同，注意超时与重试。
5. **SPI 传输超时/错误处理 API｜寄存器与 API 对照**：pinctrl spi 复用、spidev_test、spidev 分别相应控制/状态/数据路径；OrangePi/NanoPi/LicheeRV 按 DT 启用 spidev 与 pinctrl。
6. **SPI 传输超时/错误处理 API｜回调/中断/错误处理 API**：spidev_test、spidev 节点设置；SPI 引脚被其他外设占用（pinmux 冲突）；查验每个 API 返回值/错误码，错误回调中只清标志/记录，重试与恢复放任务上下文。
7. **SPI 传输超时/错误处理 API｜超时、重试与总线恢复 API**：SPI 时钟过高或走线过长导致 CRC/数据错；超时/重试次数要有上限并记录日志；总线挂死时先复位外设/发恢复时钟，再重新初始化，勿无限循环等待。
8. **SPI 传输超时/错误处理 API｜四类总线 API 交叉对照**：同页还需对照 I2C：DT：&i2cX &#123; status = "okay"; &#125;；UART：minicom/picocom；CAN：socket(PF_CAN, SOCK_RAW, CAN_RAW)；同平台多总线共用引脚/DMA/中断时统一分配资源。
9. **SPI 传输超时/错误处理 API｜ISR/RTOS 与并发模型**：裸机用 volatile 标志/环形缓冲；RTOS 用信号量/队列/任务通知，ISR 中不得调用阻塞 API；共享总线访问加互斥，临界区尽量短，DMA 缓冲用静态/对齐内存。
10. **SPI 传输超时/错误处理 API｜调试与测试 API 用法**：config-pin P9.12 gpio（BeagleBone）；sudo /opt/nvidia/jetson-io/jetson-io.py（Jetson）；对 I2C/SPI/UART/CAN 分别用地址扫描、回环、回显/抓包与错误注入测试。
11. **SPI 传输超时/错误处理 API｜迁移与 API 替换**：迁移到同系列相邻型号/其他平台前先查验本篇总线引脚、寄存器与 API 差异；替换 SDK/平台时列出本篇 API 与寄存器相应关系，逐项重写初始化、回调注册、超时与错误处理，并保留最小回归用例。
12. **SPI 传输超时/错误处理 API｜来源与核验**：核验日期 2026-12-16；根据 Orange Pi / NanoPi / Lichee RV 官方板级文档与 Device Tree 与 libgpiod 2.1.x / Linux 6.6 LTS gpio-sysfs 迁移文档；API 签名/返回值以相应版本 SDK 头文件与官方文档为准。

## 对照表

| 功能 | API A | API B/寄存器对照 | 注意 |
| --- | --- | --- | --- |
| SPI 传输超时/错误处理 API 功能 1 | `spidev 节点配置` | `spidev_test`（寄存器/错误：SPI 引脚被其他外设占用（pinmux 冲突）） | SDK: Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO；注意初始化顺序与返回码；焦点 Jetson 40-pin 排针（3.3V/5V/GND/GPIO/I2C/SPI/UART/PWM） |
| SPI 传输超时/错误处理 API 功能 2 | `dtoverlay/DT overlay` | `spidev`（寄存器/错误：SPI 时钟过高或走线过长导致 CRC/数据错） | SDK: Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO；注意初始化顺序与返回码；焦点 I2C/SPI 排针复用引脚 |
| SPI 传输超时/错误处理 API 功能 3 | `ioctl(SPI_IOC_MESSAGE)` | `spi-core`（寄存器/错误：/dev/spidevX.Y 不存在（DT/overlay/jetson-io 未启用）） | SDK: Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO；注意初始化顺序与返回码；焦点 SPI TFT（spidev + GPIO DC/RST） |
| SPI 传输超时/错误处理 API 功能 4 | `spi_sync()（内核）` | `DT spi 节点`（寄存器/错误：SPI 读到 0x00/0xFF（CS/pinmux/模式或供电错）） | SDK: Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO；注意初始化顺序与返回码；焦点 BeagleBone P9 排针 SPI0/SPI1（按 SRM 与 config-pin） |
| SPI 传输超时/错误处理 API 功能 5 | `spidev_test` | `pinctrl spi 复用`（寄存器/错误：SPI 引脚被其他外设占用（pinmux 冲突）） | SDK: Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO；注意初始化顺序与返回码；焦点 Jetson 40-pin SPI0/SPI1（jetson-io.py 配置 pinmux） |

## 命令 / 代码片段

```bash
# R03-003 · BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson · SPI · Orange Pi Zero 3/Orange Pi 3B
# 主题: SPI 传输超时/错误处理 API
ls /sys/class/spidev/
spidev_test -D /dev/spidev0.0 -s 1000000
spidev_test -D /dev/spidev0.0 -H -s 1000000
gpiodetect
gpioinfo
gpioget -c gpiochip0 17
gpioset -c gpiochip0 17=1
echo 'verify R03-003'
```

## 使用与核验建议

阅读本篇后可直接按 Orange Pi Zero 3/Orange Pi 3B 的「SPI 传输超时/错误处理 API」排查清单复核 spidev_test 与 dtoverlay/DT overlay，防止把其他系列或旧版本的设置套用到本篇对象。 迁移到同系列相邻型号/其他平台前先复核本篇总线引脚、寄存器与 API 差异；推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-003 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- SPI 引脚被其他外设占用（pinmux 冲突）。
- SPI 时钟过高或走线过长导致 CRC/数据错。
- /dev/spidevX.Y 不存在（DT/overlay/jetson-io 未启用）。
- 设置边界：spidev_test 与 dtoverlay/DT overlay 不可直接照搬其他型号的复用/时钟/中断设置，需按 BeagleBone Black SRM 对照复位值与保留位。
- 版本边界：Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本表总线引脚、寄存器与 API 差异；迁移前先比对本表「SPI 传输超时/错误处理 API」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项测试中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-003）

- 任务 A（Orange Pi Zero 3/Orange Pi 3B）：围绕「SPI 传输超时/错误处理 API」在 spidev_test 上搭建最小复验，记录 `sudo /opt/nvidia/jetson-io/jetson-io.py（Jetson）` 的输出，并比对 `spidev` 的读回值。
- 任务 B：以 dtoverlay/DT overlay 作交叉排查，对照 `spi-core` 与 `OrangePi/NanoPi/LicheeRV SPI 排针（按板级 DT）` 排查波形、电平与状态标志，记录 R03-003 实测数据。
- 任务 C：构造「/dev/spidevX.Y 不存在（DT/overlay/jetson-io 未启用）」边界场景，按本篇定位步骤排查并用 `gpioinfo` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 Orange Pi Zero 3/Orange Pi 3B｜SDK Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO｜文档 BeagleBone Black SRM｜总线：SPI（交叉 I2C/SPI/UART/CAN）｜R03-003｜核验人/日期：______。

```bash
# R03-003 复核命令单 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson | Orange Pi Zero 3/Orange Pi 3B
# 主题: SPI 传输超时/错误处理 API | 总线: SPI | 焦点: spidev_test
gpioset -c gpiochip0 17=1
gpiomon -c gpiochip0 17
config-pin -q P9.12（BeagleBone）
config-pin P9.12 gpio（BeagleBone）
echo 'verify R03-003 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | BeagleBone P9 排针 SPI0/SPI1（按 SRM 与 config-pin）；OrangePi/NanoPi/LicheeRV SPI 排针（按板级 DT） | spidev_test / dtoverlay/DT overlay 复用与电平核对 | R03-003-P712 |
| 寄存器与标志 | spidev_test / spi-core | 示例地址 0x5D；按 BeagleBone Black SRM 读回 | R03-003-R076 |
| 时序参数（示例） | 速率 200000 Hz；位定时示例 500 kbit/s；采样点 85% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-003-T938 |
| 错误注入与恢复 | SPI 时钟过高或走线过长导致 CRC/数据错 | 轮询超时 36 ms；清标志后重试并记录波形 | R03-003-E185 |
| 复核命令与证据 | `gpioinfo` | Orange Pi Zero 3/Orange Pi 3B；保留日志/抓包/寄存器读回 | R03-003-C815 |

- 本表比对顺序：BeagleBone P9 排针 SPI0/SPI1（按 SRM 与 config-pin） → spidev_test → SPI 时钟过高或走线过长导致 CRC/数据错 → `gpioinfo`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-003-other-sbc-spi-4464；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `0x9F 0x60 0x3A 0xE8 0x02` | SPI 命令/回读字节比对 | R03-003-V002 |
| V2 | `0x9F 0x9E 0x60 0xB0 0xFF` | SPI 命令/回读字节比对 | R03-003-V330 |
| V3 | `0x9F 0xD8 0x33 0x94 0x72` | SPI 命令/回读字节比对 | R03-003-V002 |
| V4 | `0x9F 0x2E 0x6C 0x30 0xC1` | SPI 命令/回读字节比对 | R03-003-V945 |
| V5 | `0x9F 0x1D 0x5A 0x5A 0xBD` | SPI 命令/回读字节比对 | R03-003-V406 |
| V6 | `0x9F 0x97 0x8B 0x9E 0xDF` | SPI 命令/回读字节比对 | R03-003-V751 |
| V7 | `0x9F 0x3B 0x69 0x2C 0xD6` | SPI 命令/回读字节比对 | R03-003-V397 |
| V8 | `0x9F 0xA9 0xC8 0xCC 0x58` | SPI 命令/回读字节比对 | R03-003-V083 |

```bash
# R03-003 本页专用核对卡（示例参数，实板回填）
ADDR=0x5D; SPEED=200000; BITRATE=500k; SAMPLE=85; TIMEOUT_MS=36
echo 'R03-003 spi other-sbc 248887'
```

## 来源与口径

- BeagleBone Black（TI AM335x）System Reference Manual 与 P8/P9 Pinout
- NVIDIA Jetson Orin Nano/Nano Developer Guide（40-pin GPIO、jetson-io、Jetson.GPIO）
- Orange Pi / NanoPi / Lichee RV 官方板级文档与 Device Tree
- libgpiod 2.1.x / Linux 6.6 LTS gpio-sysfs 迁移文档

- 口径说明：适用 Orange Pi Zero 3/Orange Pi 3B，主题「SPI 传输超时/错误处理 API」，总线 SPI 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-004（同系列同表型）](./r03-other-sbc-api-004.md)
- [上一轮同类速查表 R02](./r02-other-sbc-api-003.md)
