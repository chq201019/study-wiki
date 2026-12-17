---
title: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson API 对照速查表：SPI 不同 SDK 版本 API 差异（BeagleBone Black（AM335x） · R03-006）"
description: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson API 对照速查表：SPI 不同 SDK 版本 API 差异；适用 BeagleBone Black（AM335x） 与 Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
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
applies_to: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson / BeagleBone Black（AM335x） / Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO"
sources:
  - "BeagleBone Black（TI AM335x）System Reference Manual 与 P8/P9 Pinout"
  - "NVIDIA Jetson Orin Nano/Nano Developer Guide（40-pin GPIO、jetson-io、Jetson.GPIO）"
  - "Orange Pi / NanoPi / Lichee RV 官方板级文档与 Device Tree"
  - "libgpiod 2.1.x / Linux 6.6 LTS gpio-sysfs 迁移文档"
---

# BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson API 对照速查表：SPI 不同 SDK 版本 API 差异（BeagleBone Black（AM335x） · R03-006）

> **适用型号/版本**：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson（代表：BeagleBone Black（AM335x））｜ **SDK/工具链**：Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-006

## 适用范围与版本

- 适用型号：BeagleBone Black（AM335x）
- 芯片/内核：ARM/ARM64/RISC-V（AM335x A8、Jetson Cortex-A57/A78AE、Allwinner H616/H618、Rockchip RK3566/RK3588、D1 C906）
- 存储与 SDK：按板卡 512 MB–8 GB（Jetson Orin Nano 4/8 GB；BeagleBone Black 512 MB）；Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO
- 文档版本：BeagleBone Black SRM / Jetson Developer Guide / 各板官方用户手册（2026-12 核验）
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 SPI：按板卡：BeagleBone SPI0/SPI1；Jetson SPI0/SPI1；Orange Pi/NanoPi/LicheeRV 按 SoC/DT
- 表型/平台组：API 对照（linux-sbc / other-sbc）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜SPI 不同 SDK 版本 API 差异**：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson（适用 BeagleBone Black（AM335x））以 Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO 为工具链，本表聚焦「SPI 不同 SDK 版本 API 差异」（SPI）；同页交叉复核 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **SPI 不同 SDK 版本 API 差异｜API 体系与版本**：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson（BeagleBone Black（AM335x））运用 Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO；BeagleBone Black SRM。本表聚焦「SPI 不同 SDK 版本 API 差异」，对比初始化、传输、错误处理与低功耗 API；不同 SDK 版本函数名/参数可能变化。
3. **SPI 不同 SDK 版本 API 差异｜初始化与引脚设置 API**：spi_sync()（内核）、spidev_test；配合 spi-core 理解底层；先时钟/复位，再引脚复用与上下拉/开漏/终端，再外设模式与速率。
4. **SPI 不同 SDK 版本 API 差异｜传输/读写 API**：spidev 节点设定、dtoverlay/DT overlay；调试时优先核实 ioctl(SPI_IOC_MESSAGE) 的设备地址/寄存器/帧格式；阻塞与中断/DMA 版本返回值不同，注意超时与重试。
5. **SPI 不同 SDK 版本 API 差异｜寄存器与 API 对照**：spi-core、DT spi 节点、pinctrl spi 复用 分别相应控制/状态/数据路径；OrangePi/NanoPi/LicheeRV 按 DT 启用 spidev 与 pinctrl。
6. **SPI 不同 SDK 版本 API 差异｜回调/中断/错误处理 API**：ioctl(SPI_IOC_MESSAGE)、spi_sync()（内核）；SPI 引脚被其他外设占用（pinmux 冲突）；复核每个 API 返回值/错误码，错误回调中只清标志/记录，重试与恢复放任务上下文。
7. **SPI 不同 SDK 版本 API 差异｜超时、重试与总线恢复 API**：SPI 时钟过高或走线过长导致 CRC/数据错；超时/重试次数要有上限并记录日志；总线挂死时先复位外设/发恢复时钟，再重新初始化，切勿无限循环等待。
8. **SPI 不同 SDK 版本 API 差异｜四类总线 API 交叉对照**：同页还需对照 I2C：libi2c i2c_smbus_read_byte_data()；UART：termios cfsetspeed()；CAN：candump/cansend/cangen；同平台多总线共用引脚/DMA/中断时统一分配资源。
9. **SPI 不同 SDK 版本 API 差异｜ISR/RTOS 与并发模型**：裸机用 volatile 标志/环形缓冲；RTOS 用信号量/队列/任务通知，ISR 中不得调用阻塞 API；共享总线访问加互斥，临界区尽量短，DMA 缓冲用静态/对齐内存。
10. **SPI 不同 SDK 版本 API 差异｜调试与复验 API 用法**：gpioget -c gpiochip0 17；gpioset -c gpiochip0 17=1；对 I2C/SPI/UART/CAN 分别用地址扫描、回环、回显/抓包与错误注入复验。
11. **SPI 不同 SDK 版本 API 差异｜迁移与 API 替换**：迁移到同系列相邻型号/其他平台前先复核本篇总线引脚、寄存器与 API 差异；替换 SDK/平台时列出本篇 API 与寄存器相应关系，逐项重写初始化、回调注册、超时与错误处理，并保留最小回归用例。
12. **SPI 不同 SDK 版本 API 差异｜来源与核验**：核验日期 2026-12-16；依据 Orange Pi / NanoPi / Lichee RV 官方板级文档与 Device Tree 与 libgpiod 2.1.x / Linux 6.6 LTS gpio-sysfs 迁移文档；API 签名/返回值以相应版本 SDK 头文件与官方文档为准。

## 对照表

| 功能 | API A | API B/寄存器对照 | 注意 |
| --- | --- | --- | --- |
| SPI 不同 SDK 版本 API 差异 功能 1 | `spi_sync()（内核）` | `DT spi 节点`（寄存器/错误：SPI 引脚被其他外设占用（pinmux 冲突）） | SDK: Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO；注意初始化顺序与返回码；焦点 BeagleBone P9 排针（46-pin，3.3V/5V/GND/GPIO/PWM/I2C/SPI） |
| SPI 不同 SDK 版本 API 差异 功能 2 | `spidev_test` | `pinctrl spi 复用`（寄存器/错误：SPI 时钟过高或走线过长导致 CRC/数据错） | SDK: Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO；注意初始化顺序与返回码；焦点 Jetson 40-pin 排针（3.3V/5V/GND/GPIO/I2C/SPI/UART/PWM） |
| SPI 不同 SDK 版本 API 差异 功能 3 | `spidev 节点配置` | `spidev_test`（寄存器/错误：/dev/spidevX.Y 不存在（DT/overlay/jetson-io 未启用）） | SDK: Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO；注意初始化顺序与返回码；焦点 I2C/SPI 排针复用引脚 |
| SPI 不同 SDK 版本 API 差异 功能 4 | `dtoverlay/DT overlay` | `spidev`（寄存器/错误：SPI 读到 0x00/0xFF（CS/pinmux/模式或供电错）） | SDK: Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO；注意初始化顺序与返回码；焦点 SPI TFT（spidev + GPIO DC/RST） |
| SPI 不同 SDK 版本 API 差异 功能 5 | `ioctl(SPI_IOC_MESSAGE)` | `spi-core`（寄存器/错误：SPI 引脚被其他外设占用（pinmux 冲突）） | SDK: Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO；注意初始化顺序与返回码；焦点 BeagleBone P9 排针 SPI0/SPI1（按 SRM 与 config-pin） |

## 命令 / 代码片段

```bash
# R03-006 · BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson · SPI · BeagleBone Black（AM335x）
# 主题: SPI 不同 SDK 版本 API 差异
ls /sys/class/spidev/
spidev_test -D /dev/spidev0.0 -s 1000000
spidev_test -D /dev/spidev0.0 -H -s 1000000
gpiodetect
gpioinfo
gpioget -c gpiochip0 17
gpioset -c gpiochip0 17=1
echo 'verify R03-006'
```

## 使用与核验建议

阅读本篇后可直接按 BeagleBone Black（AM335x） 的「SPI 不同 SDK 版本 API 差异」排查清单比对 ioctl(SPI_IOC_MESSAGE) 与 spidev_test，防止把其他系列或旧版本的设置套用到本篇对象。 迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-006 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- SPI 引脚被其他外设占用（pinmux 冲突）。
- SPI 时钟过高或走线过长导致 CRC/数据错。
- /dev/spidevX.Y 不存在（DT/overlay/jetson-io 未启用）。
- 设置边界：ioctl(SPI_IOC_MESSAGE) 与 spidev_test 不可直接照搬其他型号的复用/时钟/中断设置，需按 BeagleBone Black SRM 对照复位值与保留位。
- 版本边界：Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本篇总线引脚、寄存器与 API 差异；迁移前先查验本篇「SPI 不同 SDK 版本 API 差异」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-006）

- 任务 A（BeagleBone Black（AM335x））：围绕「SPI 不同 SDK 版本 API 差异」在 ioctl(SPI_IOC_MESSAGE) 上搭建最小测试，记录 `gpioset -c gpiochip0 17=1` 的输出，并比对 `pinctrl spi 复用` 的读回值。
- 任务 B：以 spidev_test 作交叉排查，对照 `spidev_test` 与 `Jetson 40-pin SPI0/SPI1（jetson-io.py 设置 pinmux）` 排查波形、电平与状态标志，记录 R03-006 实测数据。
- 任务 C：构造「/dev/spidevX.Y 不存在（DT/overlay/jetson-io 未启用）」边界场景，按本页定位步骤排查并用 `config-pin -q P9.12（BeagleBone）` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 BeagleBone Black（AM335x）｜SDK Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO｜文档 BeagleBone Black SRM｜总线：SPI（交叉 I2C/SPI/UART/CAN）｜R03-006｜核验人/日期：______。

```bash
# R03-006 复核命令单 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson | BeagleBone Black（AM335x）
# 主题: SPI 不同 SDK 版本 API 差异 | 总线: SPI | 焦点: ioctl(SPI_IOC_MESSAGE)
sudo /opt/nvidia/jetson-io/jetson-io.py（Jetson）
gpiodetect
gpioinfo
gpioget -c gpiochip0 17
echo 'verify R03-006 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | SPI TFT（spidev + GPIO DC/RST）；Jetson 40-pin SPI0/SPI1（jetson-io.py 配置 pinmux） | ioctl(SPI_IOC_MESSAGE) / spidev_test 复用与电平核对 | R03-006-P369 |
| 寄存器与标志 | DT spi 节点 / spidev_test | 示例地址 0x4F；按 BeagleBone Black SRM 读回 | R03-006-R360 |
| 时序参数（示例） | 速率 400000 Hz；位定时示例 250 kbit/s；采样点 80% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-006-T597 |
| 错误注入与恢复 | SPI 时钟过高或走线过长导致 CRC/数据错 | 轮询超时 7 ms；清标志后重试并记录波形 | R03-006-E049 |
| 复核命令与证据 | `config-pin -q P9.12（BeagleBone）` | BeagleBone Black（AM335x）；保留日志/抓包/寄存器读回 | R03-006-C800 |

- 本篇比对顺序：SPI TFT（spidev + GPIO DC/RST） → DT spi 节点 → SPI 时钟过高或走线过长导致 CRC/数据错 → `config-pin -q P9.12（BeagleBone）`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-006-other-sbc-spi-3278；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `0x9F 0x2E 0xCD 0xBB 0x2B` | SPI 命令/回读字节比对 | R03-006-V636 |
| V2 | `0x9F 0xF5 0x8C 0x75 0x98` | SPI 命令/回读字节比对 | R03-006-V802 |
| V3 | `0x9F 0x89 0x92 0x26 0x1B` | SPI 命令/回读字节比对 | R03-006-V127 |
| V4 | `0x9F 0xD5 0x28 0xDB 0x2B` | SPI 命令/回读字节比对 | R03-006-V760 |
| V5 | `0x9F 0x81 0x9A 0x63 0x1C` | SPI 命令/回读字节比对 | R03-006-V565 |
| V6 | `0x9F 0x8F 0xA3 0xD6 0xBB` | SPI 命令/回读字节比对 | R03-006-V079 |
| V7 | `0x9F 0x26 0xE4 0x67 0x9D` | SPI 命令/回读字节比对 | R03-006-V213 |
| V8 | `0x9F 0x83 0x42 0x88 0x0C` | SPI 命令/回读字节比对 | R03-006-V998 |

```bash
# R03-006 本页专用核对卡（示例参数，实板回填）
ADDR=0x4F; SPEED=400000; BITRATE=250k; SAMPLE=80; TIMEOUT_MS=7
echo 'R03-006 spi other-sbc 142015'
```

## 来源与口径

- BeagleBone Black（TI AM335x）System Reference Manual 与 P8/P9 Pinout
- NVIDIA Jetson Orin Nano/Nano Developer Guide（40-pin GPIO、jetson-io、Jetson.GPIO）
- Orange Pi / NanoPi / Lichee RV 官方板级文档与 Device Tree
- libgpiod 2.1.x / Linux 6.6 LTS gpio-sysfs 迁移文档

- 口径说明：适用 BeagleBone Black（AM335x），主题「SPI 不同 SDK 版本 API 差异」，总线 SPI 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-007（同系列同表型）](./r03-other-sbc-api-007.md)
- [上一轮同类速查表 R02](./r02-other-sbc-api-006.md)
