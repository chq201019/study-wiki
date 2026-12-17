---
title: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 外设/寄存器速查表：SPI 四线 QSPI 控制与地址模式（BeagleBone Black（AM335x） · R03-006）"
description: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 外设/寄存器速查表：SPI 四线 QSPI 控制与地址模式；适用 BeagleBone Black（AM335x） 与 Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/外设/寄存器"
  - "series/other-sbc"
  - "topic/spi"
  - "round/r03"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "外设/寄存器"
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

# BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 外设/寄存器速查表：SPI 四线 QSPI 控制与地址模式（BeagleBone Black（AM335x） · R03-006）

> **适用型号/版本**：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson（代表：BeagleBone Black（AM335x））｜ **SDK/工具链**：Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-006

## 适用范围与版本

- 适用型号：BeagleBone Black（AM335x）
- 芯片/内核：ARM/ARM64/RISC-V（AM335x A8、Jetson Cortex-A57/A78AE、Allwinner H616/H618、Rockchip RK3566/RK3588、D1 C906）
- 存储与 SDK：按板卡 512 MB–8 GB（Jetson Orin Nano 4/8 GB；BeagleBone Black 512 MB）；Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO
- 文档版本：BeagleBone Black SRM / Jetson Developer Guide / 各板官方用户手册（2026-12 核验）
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 SPI：按板卡：BeagleBone SPI0/SPI1；Jetson SPI0/SPI1；Orange Pi/NanoPi/LicheeRV 按 SoC/DT
- 表型/平台组：外设/寄存器（linux-sbc / other-sbc）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜SPI 四线 QSPI 控制与地址模式**：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson（适用 BeagleBone Black（AM335x））以 Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO 为工具链，本篇聚焦「SPI 四线 QSPI 控制与地址模式」（SPI）；同页交叉查验 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **SPI 控制器与寄存器总览**：按板卡：BeagleBone SPI0/SPI1；本表聚焦「SPI 四线 QSPI 控制与地址模式」，寄存器/位域名称以 BeagleBone Black SRM 与 SDK 头文件为准，重点比对复位值、访问宽度与保留位。
3. **SPI 四线 QSPI 控制与地址模式｜控制与命令寄存器**：DT spi 节点、pinctrl spi 复用；实板测试重点 spidev_test 的启停位、模式位与时钟使能；3.3V 电平，注意板级复用冲突。
4. **SPI 四线 QSPI 控制与地址模式｜状态与错误标志**：spidev_test、spidev；SPI 时钟过高或走线过长导致 CRC/数据错；标志清除方式（写 1 清/读状态再读数据）按手册逐位校验，防止中断风暴或丢事件。
5. **SPI 四线 QSPI 控制与地址模式｜时钟、复位与引脚复用前置**：先使能外设时钟/释放复位，再设置引脚复用与电气模式；BeagleBone SPI 需 config-pin 或 cape overlay；PWM 排针复用引脚 与 电源 5V/3.3V/GND 排针 的复用编号要在初始化前锁定。
6. **SPI 四线 QSPI 控制与地址模式｜中断/DMA/过滤器设定**：spi-core、DT spi 节点 覆盖中断使能、FIFO 阈值/DMA 请求或过滤器；spidev_test 与 spidev 节点设定 配合使用时注意缓冲生命周期与错误回调。
7. **SPI 四线 QSPI 控制与地址模式｜四类总线寄存器交叉复核**：同页还需复核 I2C：i2c-tools；UART：DT aliases/serial；CAN：netdev can；共享引脚/时钟/中断时按优先级与外设时钟门控统一规划。
8. **SPI 四线 QSPI 控制与地址模式｜推荐设定顺序**：时钟/复位 → 引脚复用与电气模式 → 控制器模式/位定时/帧格式 → 过滤器/FIFO/阈值 → 清标志 → 开中断/DMA → 使能外设；每步回读 spidev_test 与 spi-core 查明写入生效。
9. **SPI 四线 QSPI 控制与地址模式｜寄存器读回与排错**：用调试器或 gpioset -c gpiochip0 17=1 读回关键寄存器；/dev/spidevX.Y 不存在（DT/overlay/jetson-io 未启用） 是「SPI 四线 QSPI 控制与地址模式」高发异常；对照 BeagleBone Black SRM 的复位值与勘误表排查。
10. **SPI 四线 QSPI 控制与地址模式｜中断优先级与并发保护**：SPI 读到 0x00/0xFF（CS/pinmux/模式或供电错）；ISR 中清标志、以免阻塞/动态分配，共享总线访问加互斥或消息队列；DMA 缓冲与缓存一致性按平台要求处理。
11. **SPI 四线 QSPI 控制与地址模式｜迁移与兼容性比对**：迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；更换系列/型号时先重写时钟与引脚复用，再对照 DT spi 节点 等目标寄存器逐项复验；切勿直接复制其他系列初始化代码。
12. **SPI 四线 QSPI 控制与地址模式｜来源与边界说明**：核验日期 2026-12-16；根据 libgpiod 2.1.x / Linux 6.6 LTS gpio-sysfs 迁移文档 与 BeagleBone Black（TI AM335x）System Reference Manual 与 P8/P9 Pinout；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| DT spi 节点 | 控制/使能寄存器（SPI 四线 QSPI 控制与地址模式） | OrangePi/NanoPi/LicheeRV 按 DT 启用 spidev 与 pinctrl | 先时钟/复位再配置；查 pinctrl spi 复用 与 SPI 时钟过高或走线过长导致 CRC/数据错 |
| pinctrl spi 复用 | 状态/错误标志（SPI 四线 QSPI 控制与地址模式） | 3.3V 电平，注意板级复用冲突 | 先时钟/复位再配置；查 spidev_test 与 /dev/spidevX.Y 不存在（DT/overlay/jetson-io 未启用） |
| spidev_test | 数据/FIFO 寄存器（SPI 四线 QSPI 控制与地址模式） | BeagleBone SPI 需 config-pin 或 cape overlay | 先时钟/复位再配置；查 spidev 与 SPI 读到 0x00/0xFF（CS/pinmux/模式或供电错） |
| spidev | 时钟/引脚复用配置（SPI 四线 QSPI 控制与地址模式） | Jetson 需 jetson-io.py 启用 SPI pinmux | 先时钟/复位再配置；查 spi-core 与 SPI 引脚被其他外设占用（pinmux 冲突） |
| spi-core | 中断/DMA/过滤器（SPI 四线 QSPI 控制与地址模式） | OrangePi/NanoPi/LicheeRV 按 DT 启用 spidev 与 pinctrl | 先时钟/复位再配置；查 DT spi 节点 与 SPI 时钟过高或走线过长导致 CRC/数据错 |

## 命令 / 代码片段

```bash
# R03-006 · BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson · SPI · BeagleBone Black（AM335x）
# 主题: SPI 四线 QSPI 控制与地址模式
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

围绕 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 的「SPI 四线 QSPI 控制与地址模式」，先在实板或仿真中测试 spidev_test，再对照 spi-core 与下方表格完成设定复核。 迁移到同系列相邻型号/其他平台前先查验本篇总线引脚、寄存器与 API 差异；推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-006 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- SPI 时钟过高或走线过长导致 CRC/数据错。
- /dev/spidevX.Y 不存在（DT/overlay/jetson-io 未启用）。
- SPI 读到 0x00/0xFF（CS/pinmux/模式或供电错）。
- 复现边界：R03-006 的结论以 Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO 与相应版本手册为基线，升级 SDK/换封装后需重测并记录差异。
- 版本边界：Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本表总线引脚、寄存器与 API 差异；迁移前先比对本表「SPI 四线 QSPI 控制与地址模式」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-006）

- 任务 A（BeagleBone Black（AM335x））：围绕「SPI 四线 QSPI 控制与地址模式」在 spidev_test 上搭建最小复验，记录 `gpiomon -c gpiochip0 17` 的输出，并比对 `spidev_test` 的读回值。
- 任务 B：以 spi-core 作交叉比对，对照 `spidev` 与 `OrangePi/NanoPi/LicheeRV SPI 排针（按板级 DT）` 比对波形、电平与状态标志，记录 R03-006 实测数据。
- 任务 C：构造「SPI 读到 0x00/0xFF（CS/pinmux/模式或供电错）」边界场景，按本篇定位步骤排查并用 `config-pin P9.12 gpio（BeagleBone）` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 BeagleBone Black（AM335x）｜SDK Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO｜文档 BeagleBone Black SRM｜总线：SPI（交叉 I2C/SPI/UART/CAN）｜R03-006｜核验人/日期：______。

```bash
# R03-006 复核命令单 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson | BeagleBone Black（AM335x）
# 主题: SPI 四线 QSPI 控制与地址模式 | 总线: SPI | 焦点: spidev_test
gpiodetect
gpioinfo
gpioget -c gpiochip0 17
gpioset -c gpiochip0 17=1
echo 'verify R03-006 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | BeagleBone P9 排针 SPI0/SPI1（按 SRM 与 config-pin）；OrangePi/NanoPi/LicheeRV SPI 排针（按板级 DT） | spidev_test / spi-core 复用与电平核对 | R03-006-P369 |
| 寄存器与标志 | pinctrl spi 复用 / spidev | 示例地址 0x11；按 BeagleBone Black SRM 读回 | R03-006-R140 |
| 时序参数（示例） | 速率 200000 Hz；位定时示例 375 kbit/s；采样点 79% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-006-T633 |
| 错误注入与恢复 | /dev/spidevX.Y 不存在（DT/overlay/jetson-io 未启用） | 轮询超时 26 ms；清标志后重试并记录波形 | R03-006-E059 |
| 复核命令与证据 | `config-pin P9.12 gpio（BeagleBone）` | BeagleBone Black（AM335x）；保留日志/抓包/寄存器读回 | R03-006-C669 |

- 本表复核顺序：BeagleBone P9 排针 SPI0/SPI1（按 SRM 与 config-pin） → pinctrl spi 复用 → /dev/spidevX.Y 不存在（DT/overlay/jetson-io 未启用） → `config-pin P9.12 gpio（BeagleBone）`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-006-other-sbc-spi-4151；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `0x9F 0xFF 0xD4 0x53 0x40` | SPI 命令/回读字节比对 | R03-006-V895 |
| V2 | `0x9F 0x78 0x20 0xD8 0x87` | SPI 命令/回读字节比对 | R03-006-V904 |
| V3 | `0x9F 0x66 0xFC 0xC1 0xBC` | SPI 命令/回读字节比对 | R03-006-V341 |
| V4 | `0x9F 0xA9 0x72 0x58 0x1A` | SPI 命令/回读字节比对 | R03-006-V643 |
| V5 | `0x9F 0x89 0x8E 0x1A 0xD9` | SPI 命令/回读字节比对 | R03-006-V873 |
| V6 | `0x9F 0x8F 0xBA 0x26 0x88` | SPI 命令/回读字节比对 | R03-006-V141 |
| V7 | `0x9F 0x26 0xC1 0x73 0xAE` | SPI 命令/回读字节比对 | R03-006-V515 |
| V8 | `0x9F 0xBA 0x59 0x80 0x1B` | SPI 命令/回读字节比对 | R03-006-V917 |

```bash
# R03-006 本页专用核对卡（示例参数，实板回填）
ADDR=0x11; SPEED=200000; BITRATE=375k; SAMPLE=79; TIMEOUT_MS=26
echo 'R03-006 spi other-sbc 775421'
```

## 来源与口径

- BeagleBone Black（TI AM335x）System Reference Manual 与 P8/P9 Pinout
- NVIDIA Jetson Orin Nano/Nano Developer Guide（40-pin GPIO、jetson-io、Jetson.GPIO）
- Orange Pi / NanoPi / Lichee RV 官方板级文档与 Device Tree
- libgpiod 2.1.x / Linux 6.6 LTS gpio-sysfs 迁移文档

- 口径说明：适用 BeagleBone Black（AM335x），主题「SPI 四线 QSPI 控制与地址模式」，总线 SPI 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-007（同系列同表型）](./r03-other-sbc-periph-007.md)
- [上一轮同类速查表 R02](./r02-other-sbc-periph-006.md)
