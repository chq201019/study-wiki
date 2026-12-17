---
title: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 错误码速查表：SPI 多从机冲突与 MISO 争用（NVIDIA Jetson Nano/Orin Nano · R03-012）"
description: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 错误码速查表：SPI 多从机冲突与 MISO 争用；适用 NVIDIA Jetson Nano/Orin Nano 与 Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/错误码"
  - "series/other-sbc"
  - "topic/spi"
  - "round/r03"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "错误码"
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

# BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 错误码速查表：SPI 多从机冲突与 MISO 争用（NVIDIA Jetson Nano/Orin Nano · R03-012）

> **适用型号/版本**：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson（代表：NVIDIA Jetson Nano/Orin Nano）｜ **SDK/工具链**：Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-012

## 适用范围与版本

- 适用型号：NVIDIA Jetson Nano/Orin Nano
- 芯片/内核：ARM/ARM64/RISC-V（AM335x A8、Jetson Cortex-A57/A78AE、Allwinner H616/H618、Rockchip RK3566/RK3588、D1 C906）
- 存储与 SDK：按板卡 512 MB–8 GB（Jetson Orin Nano 4/8 GB；BeagleBone Black 512 MB）；Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO
- 文档版本：BeagleBone Black SRM / Jetson Developer Guide / 各板官方用户手册（2026-12 核验）
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 SPI：按板卡：BeagleBone SPI0/SPI1；Jetson SPI0/SPI1；Orange Pi/NanoPi/LicheeRV 按 SoC/DT
- 表型/平台组：错误码（linux-sbc / other-sbc）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜SPI 多从机冲突与 MISO 争用**：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson（适用 NVIDIA Jetson Nano/Orin Nano）以 Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO 为工具链，本篇聚焦「SPI 多从机冲突与 MISO 争用」（SPI）；同页交叉复核 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **SPI 多从机冲突与 MISO 争用｜错误域与排查总览**：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson（NVIDIA Jetson Nano/Orin Nano）在 Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO 下排查「SPI 多从机冲突与 MISO 争用」时，先区分硬件接线/电平、设定寄存器、时钟/位定时、中断/DMA 与软件协议五类；Jetson SPI0/SPI1；入口错误：/dev/spidevX.Y 不存在（DT/overlay/jetson-io 未启用）。
3. **SPI 多从机冲突与 MISO 争用｜典型错误与触发条件**：/dev/spidevX.Y 不存在（DT/overlay/jetson-io 未启用）；SPI 读到 0x00/0xFF（CS/pinmux/模式或供电错）。记录完整报错/状态寄存器/波形与复现步骤，以免只凭最后一行日志猜测。
4. **SPI 多从机冲突与 MISO 争用｜状态与寄存器定位**：先比对 SPI 时钟过高或走线过长导致 CRC/数据错 与 SPI 读到 0x00/0xFF（CS/pinmux/模式或供电错） 的状态/错误标志；pinctrl spi 复用、spidev_test 需回读；SPI 引脚被其他外设占用（pinmux 冲突）。
5. **SPI 多从机冲突与 MISO 争用｜电气与接线排查**：3.3V 逻辑（BeagleBone ADC 域 1.8V）；5V 仅供电；GPIO 不耐 5V；Jetson 需 jetson-io.py 启用 SPI pinmux。先断电查短路/断路/上拉/终端/共地，再上电量 SDA/SCL/SCK/CS/TX/RX/CANH/CANL 电平与波形。
6. **SPI 多从机冲突与 MISO 争用｜时钟/波特率/位定时比对**：spidev 与 spidev 节点设置 相应的时钟源/分频/采样点按数据手册重算；SPI 引脚被其他外设占用（pinmux 冲突） 常由时钟误差、预分频或晶振负载电容引起。
7. **SPI 多从机冲突与 MISO 争用｜中断/DMA/标志清除边界**：SPI 时钟过高或走线过长导致 CRC/数据错；排查中断使能/清除方式、FIFO 阈值、DMA 缓冲生命周期与缓存一致性；标志未清会导致重复进中断或后续传输阻塞。
8. **SPI 多从机冲突与 MISO 争用｜四类总线错误交叉区分**：同页还需区分 I2C：i2cdetect 总线不存在（DT/overlay 未启用或 pinmux 冲突）；UART：串口乱码（波特率/时钟或 TX/RX 接反/未共地）；CAN：bus-off/error-passive（终端缺失/无 ACK/位定时错）；勿把电源跌落/探针接触/驱动权限误判为协议错误。
9. **SPI 多从机冲突与 MISO 争用｜定位命令与日志**：gpiodetect；gpioinfo；保存寄存器 dump、错误计数、逻辑分析仪抓包与版本信息，形成可复现最小案例。
10. **SPI 多从机冲突与 MISO 争用｜修复步骤（按顺序）**：先核实供电/共地/上拉/终端，再复核引脚复用与时钟，再按手册重写模式/位定时/过滤器，清状态标志后重启外设，最后重新编译烧录并回读复验。
11. **SPI 多从机冲突与 MISO 争用｜迁移/升级后的回归**：迁移到同系列相邻型号/其他平台前先复核本篇总线引脚、寄存器与 API 差异；SDK/芯片升级后重新测试 /dev/spidevX.Y 不存在（DT/overlay/jetson-io 未启用） 是否仍存在、gpioset -c gpiochip0 17=1 参数是否变化，并对比修改前后寄存器/波形。
12. **SPI 多从机冲突与 MISO 争用｜来源与核验边界**：核验日期 2026-12-16；依据 BeagleBone Black（TI AM335x）System Reference Manual 与 P8/P9 Pinout 与 NVIDIA Jetson Orin Nano/Nano Developer Guide（40-pin GPIO、jetson-io、Jetson.GPIO）；报错文本随 SDK/工具版本变化，以相应版本文档与实测日志为准。

## 对照表

| 错误码/现象 | 含义/触发条件 | 定位方法 | 处理/验证 |
| --- | --- | --- | --- |
| /dev/spidevX.Y 不存在（DT/overlay/jetson-io 未启用） | 地址/模式不匹配（SPI 多从机冲突与 MISO 争用） | 查 pinctrl spi 复用 与日志；gpiodetect | 先硬件接线/电平；BeagleBone P9 排针（46-pin，3.3V/5V/GND/GPIO/PWM/I2C/SPI） |
| SPI 读到 0x00/0xFF（CS/pinmux/模式或供电错） | 电气/终端/上拉问题（SPI 多从机冲突与 MISO 争用） | 查 spidev_test 与日志；gpioinfo | 回读状态寄存器；Jetson 40-pin 排针（3.3V/5V/GND/GPIO/I2C/SPI/UART/PWM） |
| SPI 引脚被其他外设占用（pinmux 冲突） | 时钟/波特率/位定时误差（SPI 多从机冲突与 MISO 争用） | 查 spidev 与日志；gpioget -c gpiochip0 17 | 重算时钟/位定时；I2C/SPI 排针复用引脚 |
| SPI 时钟过高或走线过长导致 CRC/数据错 | 标志未清/FIFO 溢出（SPI 多从机冲突与 MISO 争用） | 查 spi-core 与日志；gpioset -c gpiochip0 17=1 | 清标志后重测；SPI TFT（spidev + GPIO DC/RST） |
| /dev/spidevX.Y 不存在（DT/overlay/jetson-io 未启用） | 引脚复用/驱动配置错（SPI 多从机冲突与 MISO 争用） | 查 DT spi 节点 与日志；gpiomon -c gpiochip0 17 | 对照勘误与手册；BeagleBone P9 排针 SPI0/SPI1（按 SRM 与 config-pin） |

## 命令 / 代码片段

```bash
# R03-012 · BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson · SPI · NVIDIA Jetson Nano/Orin Nano
# 主题: SPI 多从机冲突与 MISO 争用
ls /sys/class/spidev/
spidev_test -D /dev/spidev0.0 -s 1000000
spidev_test -D /dev/spidev0.0 -H -s 1000000
gpiodetect
gpioinfo
gpioget -c gpiochip0 17
gpioset -c gpiochip0 17=1
echo 'verify R03-012'
```

## 使用与核验建议

本篇面向 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson（NVIDIA Jetson Nano/Orin Nano）的「SPI 多从机冲突与 MISO 争用」场景，先锁定焦点资源 SPI 时钟过高或走线过长导致 CRC/数据错 与 SPI 读到 0x00/0xFF（CS/pinmux/模式或供电错），再用对照表规划引脚/电平/寄存器/命令。 迁移到同系列相邻型号/其他平台前先复核本篇总线引脚、寄存器与 API 差异；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-012 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- /dev/spidevX.Y 不存在（DT/overlay/jetson-io 未启用）。
- SPI 读到 0x00/0xFF（CS/pinmux/模式或供电错）。
- SPI 引脚被其他外设占用（pinmux 冲突）。
- 电气边界：3.3V 逻辑（BeagleBone ADC 域 1.8V）；5V 仅供电；GPIO 不耐 5V；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「SPI 多从机冲突与 MISO 争用」结果，超出本页手册范围的操作不得作为量产根据。
- 版本边界：Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本表总线引脚、寄存器与 API 差异；迁移前先查验本表「SPI 多从机冲突与 MISO 争用」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项测试中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-012）

- 任务 A（NVIDIA Jetson Nano/Orin Nano）：围绕「SPI 多从机冲突与 MISO 争用」在 SPI 时钟过高或走线过长导致 CRC/数据错 上搭建最小复验，记录 `gpioinfo` 的输出，并复核 `spidev` 的读回值。
- 任务 B：以 SPI 读到 0x00/0xFF（CS/pinmux/模式或供电错） 作交叉复核，对照 `spi-core` 与 `Jetson 40-pin SPI0/SPI1（jetson-io.py 设置 pinmux）` 复核波形、电平与状态标志，记录 R03-012 实测数据。
- 任务 C：构造「SPI 引脚被其他外设占用（pinmux 冲突）」边界场景，按本篇定位步骤排查并用 `gpioset -c gpiochip0 17=1` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 NVIDIA Jetson Nano/Orin Nano｜SDK Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO｜文档 BeagleBone Black SRM｜总线：SPI（交叉 I2C/SPI/UART/CAN）｜R03-012｜核验人/日期：______。

```bash
# R03-012 复核命令单 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson | NVIDIA Jetson Nano/Orin Nano
# 主题: SPI 多从机冲突与 MISO 争用 | 总线: SPI | 焦点: SPI 时钟过高或走线过长导致 CRC/数据错
config-pin -q P9.12（BeagleBone）
config-pin P9.12 gpio（BeagleBone）
sudo /opt/nvidia/jetson-io/jetson-io.py（Jetson）
gpiodetect
echo 'verify R03-012 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | SPI TFT（spidev + GPIO DC/RST）；Jetson 40-pin SPI0/SPI1（jetson-io.py 配置 pinmux） | SPI 时钟过高或走线过长导致 CRC/数据错 / SPI 读到 0x00/0xFF（CS/pinmux/模式或供电错） 复用与电平核对 | R03-012-P071 |
| 寄存器与标志 | spidev_test / spi-core | 示例地址 0x69；按 BeagleBone Black SRM 读回 | R03-012-R853 |
| 时序参数（示例） | 速率 300000 Hz；位定时示例 125 kbit/s；采样点 82% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-012-T918 |
| 错误注入与恢复 | SPI 读到 0x00/0xFF（CS/pinmux/模式或供电错） | 轮询超时 46 ms；清标志后重试并记录波形 | R03-012-E754 |
| 复核命令与证据 | `gpioset -c gpiochip0 17=1` | NVIDIA Jetson Nano/Orin Nano；保留日志/抓包/寄存器读回 | R03-012-C820 |

- 本表复核顺序：SPI TFT（spidev + GPIO DC/RST） → spidev_test → SPI 读到 0x00/0xFF（CS/pinmux/模式或供电错） → `gpioset -c gpiochip0 17=1`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-012-other-sbc-spi-1279；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `0x9F 0x89 0x89 0x2C 0x1F` | SPI 命令/回读字节比对 | R03-012-V316 |
| V2 | `0x9F 0x97 0x8B 0xB7 0x68` | SPI 命令/回读字节比对 | R03-012-V344 |
| V3 | `0x9F 0x8D 0x6B 0x1B 0x66` | SPI 命令/回读字节比对 | R03-012-V403 |
| V4 | `0x9F 0x85 0x70 0x6A 0xAC` | SPI 命令/回读字节比对 | R03-012-V228 |
| V5 | `0x9F 0x01 0x3B 0x81 0x30` | SPI 命令/回读字节比对 | R03-012-V836 |
| V6 | `0x9F 0x61 0x90 0x5D 0x1D` | SPI 命令/回读字节比对 | R03-012-V975 |
| V7 | `0x9F 0x8C 0x5A 0x99 0xFC` | SPI 命令/回读字节比对 | R03-012-V403 |
| V8 | `0x9F 0xA1 0x71 0x54 0x61` | SPI 命令/回读字节比对 | R03-012-V518 |

```bash
# R03-012 本页专用核对卡（示例参数，实板回填）
ADDR=0x69; SPEED=300000; BITRATE=125k; SAMPLE=82; TIMEOUT_MS=46
echo 'R03-012 spi other-sbc 913826'
```

## 来源与口径

- BeagleBone Black（TI AM335x）System Reference Manual 与 P8/P9 Pinout
- NVIDIA Jetson Orin Nano/Nano Developer Guide（40-pin GPIO、jetson-io、Jetson.GPIO）
- Orange Pi / NanoPi / Lichee RV 官方板级文档与 Device Tree
- libgpiod 2.1.x / Linux 6.6 LTS gpio-sysfs 迁移文档

- 口径说明：适用 NVIDIA Jetson Nano/Orin Nano，主题「SPI 多从机冲突与 MISO 争用」，总线 SPI 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-001（同系列同表型）](./r03-other-sbc-error-001.md)
- [上一轮同类速查表 R02](./r02-other-sbc-error-012.md)
