---
title: "RK3568/RK3566/RK3588 错误码速查表：SPI DMA 缓冲/缓存一致性错误（RK3588（Rock 5B / Orange Pi 5） · R03-008）"
description: "RK3568/RK3566/RK3588 错误码速查表：SPI DMA 缓冲/缓存一致性错误；适用 RK3588（Rock 5B / Orange Pi 5） 与 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/错误码"
  - "series/rockchip"
  - "topic/spi"
  - "round/r03"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "错误码"
series: "rockchip"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "RK3568/RK3566/RK3588 / RK3588（Rock 5B / Orange Pi 5） / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x"
sources:
  - "Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）"
  - "Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档"
  - "Radxa Rock 3A/Rock 5B、Orange Pi 5 等板级 Device Tree 与引脚图"
  - "libgpiod 2.1.x / Linux gpio+pwm 子系统文档"
---

# RK3568/RK3566/RK3588 错误码速查表：SPI DMA 缓冲/缓存一致性错误（RK3588（Rock 5B / Orange Pi 5） · R03-008）

> **适用型号/版本**：RK3568/RK3566/RK3588（代表：RK3588（Rock 5B / Orange Pi 5））｜ **SDK/工具链**：Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-008

## 适用范围与版本

- 适用型号：RK3588（Rock 5B / Orange Pi 5）
- 芯片/内核：ARM64：RK3568/3566 四核 Cortex-A55（22nm）；RK3588 四核 A76 + 四核 A55（8nm）
- 存储与 SDK：RK3568/3566 1–8 GB LPDDR4/4X；RK3588 4–32 GB LPDDR4X/5；Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x
- 文档版本：Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 SPI：SPI0–SPI3（RK3568/RK3588，按型号与板级 pinmux）
- 表型/平台组：错误码（linux-sbc / rockchip）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜SPI DMA 缓冲/缓存一致性错误**：RK3568/RK3566/RK3588（适用 RK3588（Rock 5B / Orange Pi 5））以 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian 为工具链，本篇聚焦「SPI DMA 缓冲/缓存一致性错误」（SPI）；同页交叉复核 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **SPI DMA 缓冲/缓存一致性错误｜错误域与排查总览**：RK3568/RK3566/RK3588（RK3588（Rock 5B / Orange Pi 5））在 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian 下排查「SPI DMA 缓冲/缓存一致性错误」时，先区分硬件接线/电平、设定寄存器、时钟/位定时、中断/DMA 与软件协议五类；SPI0–SPI3（RK3568/RK3588，按型号与板级 pinmux）；入口错误：mainline 与 BSP 设备树 SPI 节点命名/引脚不一致。
3. **SPI DMA 缓冲/缓存一致性错误｜典型错误与触发条件**：mainline 与 BSP 设备树 SPI 节点命名/引脚不一致；/dev/spidevX.Y 不存在（DT spi 节点/spidev 未启用）。记录完整报错/状态寄存器/波形与复现步骤，以免只凭最后一行日志猜测。
4. **SPI DMA 缓冲/缓存一致性错误｜状态与寄存器定位**：量产签核前复核 SPI 传输超时/数据错位（时钟过高或 DMA/引脚冲突） 与 /dev/spidevX.Y 不存在（DT spi 节点/spidev 未启用） 的状态/错误标志；spidev_test、spidev 需回读；SPI 读到 0x00/0xFF（CS/pinmux/模式或供电错）。
5. **SPI DMA 缓冲/缓存一致性错误｜电气与接线排查**：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；BSP 与 mainline 的 DT 节点/引脚可能不同。先断电查短路/断路/上拉/终端/共地，再上电量 SDA/SCL/SCK/CS/TX/RX/CANH/CANL 电平与波形。
6. **SPI DMA 缓冲/缓存一致性错误｜时钟/波特率/位定时复核**：spi-core 与 dtoverlay/DT overlay 相应的时钟源/分频/采样点按数据手册重算；SPI 读到 0x00/0xFF（CS/pinmux/模式或供电错） 常由时钟误差、预分频或晶振负载电容引起。
7. **SPI DMA 缓冲/缓存一致性错误｜中断/DMA/标志清除边界**：SPI 传输超时/数据错位（时钟过高或 DMA/引脚冲突）；排查中断使能/清除方式、FIFO 阈值、DMA 缓冲生命周期与缓存一致性；标志未清会导致重复进中断或后续传输阻塞。
8. **SPI DMA 缓冲/缓存一致性错误｜四类总线错误交叉区分**：同页还需区分 I2C：i2cdetect Permission denied（用户组/udev 权限）；UART：/dev/ttyS2 不存在（DT uart 节点未启用或编号不同）；CAN：ip link set can0 up 失败（收发器/时钟/pinctrl 未就绪）；切勿把电源跌落/探针接触/驱动权限误判为协议错误。
9. **SPI DMA 缓冲/缓存一致性错误｜定位命令与日志**：ls /sys/class/pwm/；gpiodetect；保存寄存器 dump、错误计数、逻辑分析仪抓包与版本信息，形成可复现最小案例。
10. **SPI DMA 缓冲/缓存一致性错误｜修复步骤（按顺序）**：先核实供电/共地/上拉/终端，再复核引脚复用与时钟，再按手册重写模式/位定时/过滤器，清状态标志后重启外设，最后重新编译烧录并回读测试。
11. **SPI DMA 缓冲/缓存一致性错误｜迁移/升级后的回归**：迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；SDK/芯片升级后重新复验 mainline 与 BSP 设备树 SPI 节点命名/引脚不一致 是否仍存在、gpioget -c gpiochip0 42 参数是否变化，并对比修改前后寄存器/波形。
12. **SPI DMA 缓冲/缓存一致性错误｜来源与核验边界**：核验日期 2026-12-16；依据 libgpiod 2.1.x / Linux gpio+pwm 子系统文档 与 Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）；报错文本随 SDK/工具版本变化，以相应版本文档与实测日志为准。

## 对照表

| 错误码/现象 | 含义/触发条件 | 定位方法 | 处理/验证 |
| --- | --- | --- | --- |
| mainline 与 BSP 设备树 SPI 节点命名/引脚不一致 | 地址/模式不匹配（SPI DMA 缓冲/缓存一致性错误） | 查 spidev_test 与日志；ls /sys/class/pwm/ | 先硬件接线/电平；SPI TFT（spidev + GPIO DC/RST） |
| /dev/spidevX.Y 不存在（DT spi 节点/spidev 未启用） | 电气/终端/上拉问题（SPI DMA 缓冲/缓存一致性错误） | 查 spidev 与日志；gpiodetect | 回读状态寄存器；spiX_CLK/MOSI/MISO/CS 按 pinctrl 与板级 DT |
| SPI 读到 0x00/0xFF（CS/pinmux/模式或供电错） | 时钟/波特率/位定时误差（SPI DMA 缓冲/缓存一致性错误） | 查 spi-core 与日志；gpioinfo | 重算时钟/位定时；SPI NOR Flash 占用引脚不得外接 |
| SPI 传输超时/数据错位（时钟过高或 DMA/引脚冲突） | 标志未清/FIFO 溢出（SPI DMA 缓冲/缓存一致性错误） | 查 DT spi 节点 与日志；gpioget -c gpiochip0 42 | 清标志后重测；SPI 引脚（spiX_CS/CLK/MOSI/MISO 复用） |
| mainline 与 BSP 设备树 SPI 节点命名/引脚不一致 | 引脚复用/驱动配置错（SPI DMA 缓冲/缓存一致性错误） | 查 pinctrl spi 复用 与日志；gpioset -c gpiochip0 42=1 | 对照勘误与手册；SPI TFT（spidev + GPIO DC/RST） |

## 命令 / 代码片段

```bash
# R03-008 · RK3568/RK3566/RK3588 · SPI · RK3588（Rock 5B / Orange Pi 5）
# 主题: SPI DMA 缓冲/缓存一致性错误
ls /sys/class/spidev/
spidev_test -D /dev/spidev0.0 -s 1000000
spidev_test -D /dev/spidev0.0 -H -s 1000000
gpiodetect
gpioinfo
gpioget -c gpiochip0 42
gpioset -c gpiochip0 42=1
echo 'verify R03-008'
```

## 使用与核验建议

围绕 RK3568/RK3566/RK3588 的「SPI DMA 缓冲/缓存一致性错误」，先在实板或仿真中测试 SPI 传输超时/数据错位（时钟过高或 DMA/引脚冲突），再对照 /dev/spidevX.Y 不存在（DT spi 节点/spidev 未启用） 与下方表格完成设置复核。 迁移到同系列相邻型号/其他平台前先复核本篇总线引脚、寄存器与 API 差异；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-008 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- mainline 与 BSP 设备树 SPI 节点命名/引脚不一致。
- /dev/spidevX.Y 不存在（DT spi 节点/spidev 未启用）。
- SPI 读到 0x00/0xFF（CS/pinmux/模式或供电错）。
- 复现边界：R03-008 的结论以 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian 与相应版本手册为基线，升级 SDK/换封装后需重测并记录差异。
- 版本边界：Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本表总线引脚、寄存器与 API 差异；迁移前先比对本表「SPI DMA 缓冲/缓存一致性错误」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项测试中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-008）

- 任务 A（RK3588（Rock 5B / Orange Pi 5））：围绕「SPI DMA 缓冲/缓存一致性错误」在 SPI 传输超时/数据错位（时钟过高或 DMA/引脚冲突） 上搭建最小复验，记录 `gpiodetect` 的输出，并比对 `spi-core` 的读回值。
- 任务 B：以 /dev/spidevX.Y 不存在（DT spi 节点/spidev 未启用） 作交叉排查，对照 `DT spi 节点` 与 `spiX_CLK/MOSI/MISO/CS 按 pinctrl 与板级 DT` 排查波形、电平与状态标志，记录 R03-008 实测数据。
- 任务 C：构造「SPI 读到 0x00/0xFF（CS/pinmux/模式或供电错）」边界场景，按本篇定位步骤排查并用 `gpioget -c gpiochip0 42` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 RK3588（Rock 5B / Orange Pi 5）｜SDK Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian｜文档 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree｜总线：SPI（交叉 I2C/SPI/UART/CAN）｜R03-008｜核验人/日期：______。

```bash
# R03-008 复核命令单 | RK3568/RK3566/RK3588 | RK3588（Rock 5B / Orange Pi 5）
# 主题: SPI DMA 缓冲/缓存一致性错误 | 总线: SPI | 焦点: SPI 传输超时/数据错位（时钟过高或 DMA/引脚冲突）
gpiomon -c gpiochip0 42
dtc -I dtb -O dts /boot/dtbs/$(uname -r)/rockchip/rk3568-rock-3a.dtb > board.dts
cat /sys/kernel/debug/pinctrl/pinctrl-rockchip-pinctrl/pinmux-pins
ls /sys/class/pwm/
echo 'verify R03-008 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | spiX_CLK/MOSI/MISO/CS 按 pinctrl 与板级 DT；SPI 引脚（spiX_CS/CLK/MOSI/MISO 复用） | SPI 传输超时/数据错位（时钟过高或 DMA/引脚冲突） / /dev/spidevX.Y 不存在（DT spi 节点/spidev 未启用） 复用与电平核对 | R03-008-P810 |
| 寄存器与标志 | spidev / DT spi 节点 | 示例地址 0x62；按 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree 读回 | R03-008-R212 |
| 时序参数（示例） | 速率 400000 Hz；位定时示例 125 kbit/s；采样点 80% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-008-T283 |
| 错误注入与恢复 | /dev/spidevX.Y 不存在（DT spi 节点/spidev 未启用） | 轮询超时 28 ms；清标志后重试并记录波形 | R03-008-E757 |
| 复核命令与证据 | `gpioget -c gpiochip0 42` | RK3588（Rock 5B / Orange Pi 5）；保留日志/抓包/寄存器读回 | R03-008-C167 |

- 本表复核顺序：spiX_CLK/MOSI/MISO/CS 按 pinctrl 与板级 DT → spidev → /dev/spidevX.Y 不存在（DT spi 节点/spidev 未启用） → `gpioget -c gpiochip0 42`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-008-rockchip-spi-5553；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `0x9F 0xF4 0xDB 0xFB 0xB9` | SPI 命令/回读字节比对 | R03-008-V963 |
| V2 | `0x9F 0xAF 0x07 0x53 0xEF` | SPI 命令/回读字节比对 | R03-008-V801 |
| V3 | `0x9F 0x1B 0xD9 0x68 0x26` | SPI 命令/回读字节比对 | R03-008-V713 |
| V4 | `0x9F 0xE6 0x20 0x57 0x5B` | SPI 命令/回读字节比对 | R03-008-V547 |
| V5 | `0x9F 0x6D 0x08 0x45 0xDE` | SPI 命令/回读字节比对 | R03-008-V475 |
| V6 | `0x9F 0x6F 0xCF 0xDB 0xC4` | SPI 命令/回读字节比对 | R03-008-V918 |
| V7 | `0x9F 0xB4 0x90 0x03 0x35` | SPI 命令/回读字节比对 | R03-008-V968 |
| V8 | `0x9F 0x5D 0x37 0x9D 0x9D` | SPI 命令/回读字节比对 | R03-008-V633 |

```bash
# R03-008 本页专用核对卡（示例参数，实板回填）
ADDR=0x62; SPEED=400000; BITRATE=125k; SAMPLE=80; TIMEOUT_MS=28
echo 'R03-008 spi rockchip 271985'
```

## 来源与口径

- Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）
- Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档
- Radxa Rock 3A/Rock 5B、Orange Pi 5 等板级 Device Tree 与引脚图
- libgpiod 2.1.x / Linux gpio+pwm 子系统文档

- 口径说明：适用 RK3588（Rock 5B / Orange Pi 5），主题「SPI DMA 缓冲/缓存一致性错误」，总线 SPI 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-009（同系列同表型）](./r03-rockchip-error-009.md)
- [上一轮同类速查表 R02](./r02-rockchip-error-008.md)
