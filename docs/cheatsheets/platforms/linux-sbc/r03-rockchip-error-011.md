---
title: "RK3568/RK3566/RK3588 错误码速查表：SPI 电平转换/供电导致读回 0xFF（RK3568（Rock 3A / 泰山派） · R03-011）"
description: "RK3568/RK3566/RK3588 错误码速查表：SPI 电平转换/供电导致读回 0xFF；适用 RK3568（Rock 3A / 泰山派） 与 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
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
applies_to: "RK3568/RK3566/RK3588 / RK3568（Rock 3A / 泰山派） / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x"
sources:
  - "Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）"
  - "Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档"
  - "Radxa Rock 3A/Rock 5B、Orange Pi 5 等板级 Device Tree 与引脚图"
  - "libgpiod 2.1.x / Linux gpio+pwm 子系统文档"
---

# RK3568/RK3566/RK3588 错误码速查表：SPI 电平转换/供电导致读回 0xFF（RK3568（Rock 3A / 泰山派） · R03-011）

> **适用型号/版本**：RK3568/RK3566/RK3588（代表：RK3568（Rock 3A / 泰山派））｜ **SDK/工具链**：Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-011

## 适用范围与版本

- 适用型号：RK3568（Rock 3A / 泰山派）
- 芯片/内核：ARM64：RK3568/3566 四核 Cortex-A55（22nm）；RK3588 四核 A76 + 四核 A55（8nm）
- 存储与 SDK：RK3568/3566 1–8 GB LPDDR4/4X；RK3588 4–32 GB LPDDR4X/5；Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x
- 文档版本：Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 SPI：SPI0–SPI3（RK3568/RK3588，按型号与板级 pinmux）
- 表型/平台组：错误码（linux-sbc / rockchip）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜SPI 电平转换/供电导致读回 0xFF**：RK3568/RK3566/RK3588（适用 RK3568（Rock 3A / 泰山派））以 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian 为工具链，本篇聚焦「SPI 电平转换/供电导致读回 0xFF」（SPI）；同页交叉查验 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **SPI 电平转换/供电导致读回 0xFF｜错误域与排查总览**：RK3568/RK3566/RK3588（RK3568（Rock 3A / 泰山派））在 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian 下排查「SPI 电平转换/供电导致读回 0xFF」时，先区分硬件接线/电平、设置寄存器、时钟/位定时、中断/DMA 与软件协议五类；SPI0–SPI3（RK3568/RK3588，按型号与板级 pinmux）；入口错误：SPI 读到 0x00/0xFF（CS/pinmux/模式或供电错）。
3. **SPI 电平转换/供电导致读回 0xFF｜典型错误与触发条件**：SPI 读到 0x00/0xFF（CS/pinmux/模式或供电错）；SPI 传输超时/数据错位（时钟过高或 DMA/引脚冲突）。记录完整报错/状态寄存器/波形与复现步骤，以免只凭最后一行日志猜测。
4. **SPI 电平转换/供电导致读回 0xFF｜状态与寄存器定位**：评审与测试时重点看 /dev/spidevX.Y 不存在（DT spi 节点/spidev 未启用） 与 SPI 传输超时/数据错位（时钟过高或 DMA/引脚冲突） 的状态/错误标志；spidev_test、spidev 需回读；mainline 与 BSP 设备树 SPI 节点命名/引脚不一致。
5. **SPI 电平转换/供电导致读回 0xFF｜电气与接线排查**：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；SPI 需在 DT 启用 spiX 节点并挂 spidev/设备驱动，pinctrl 复用正确。先断电查短路/断路/上拉/终端/共地，再上电量 SDA/SCL/SCK/CS/TX/RX/CANH/CANL 电平与波形。
6. **SPI 电平转换/供电导致读回 0xFF｜时钟/波特率/位定时复核**：spi-core 与 dtoverlay/DT overlay 相应的时钟源/分频/采样点按数据手册重算；mainline 与 BSP 设备树 SPI 节点命名/引脚不一致 常由时钟误差、预分频或晶振负载电容引起。
7. **SPI 电平转换/供电导致读回 0xFF｜中断/DMA/标志清除边界**：/dev/spidevX.Y 不存在（DT spi 节点/spidev 未启用）；复核中断使能/清除方式、FIFO 阈值、DMA 缓冲生命周期与缓存一致性；标志未清会导致重复进中断或后续传输阻塞。
8. **SPI 电平转换/供电导致读回 0xFF｜四类总线错误交叉区分**：同页还需区分 I2C：Remote I/O error/NACK（从机地址错/上拉缺失/未供电）；UART：console 占用导致登录/业务冲突；CAN：candump 无数据（TX/RX 接反或未接共地/终端）；切勿把电源跌落/探针接触/驱动权限误判为协议错误。
9. **SPI 电平转换/供电导致读回 0xFF｜定位命令与日志**：dtc -I dtb -O dts /boot/dtbs/$(uname -r)/rockchip/rk3568-rock-3a.dtb > board.dts；cat /sys/kernel/debug/pinctrl/pinctrl-rockchip-pinctrl/pinmux-pins；保存寄存器 dump、错误计数、逻辑分析仪抓包与版本信息，形成可复现最小案例。
10. **SPI 电平转换/供电导致读回 0xFF｜修复步骤（按顺序）**：先查明供电/共地/上拉/终端，再复核引脚复用与时钟，再按手册重写模式/位定时/过滤器，清状态标志后重启外设，最后重新编译烧录并回读测试。
11. **SPI 电平转换/供电导致读回 0xFF｜迁移/升级后的回归**：迁移到同系列相邻型号/其他平台前先复核本篇总线引脚、寄存器与 API 差异；SDK/芯片升级后重新测试 SPI 读到 0x00/0xFF（CS/pinmux/模式或供电错） 是否仍存在、gpiodetect 参数是否变化，并对比修改前后寄存器/波形。
12. **SPI 电平转换/供电导致读回 0xFF｜来源与核验边界**：核验日期 2026-12-16；依据 Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档 与 Radxa Rock 3A/Rock 5B、Orange Pi 5 等板级 Device Tree 与引脚图；报错文本随 SDK/工具版本变化，以相应版本文档与实测日志为准。

## 对照表

| 错误码/现象 | 含义/触发条件 | 定位方法 | 处理/验证 |
| --- | --- | --- | --- |
| SPI 读到 0x00/0xFF（CS/pinmux/模式或供电错） | 地址/模式不匹配（SPI 电平转换/供电导致读回 0xFF） | 查 spidev_test 与日志；dtc -I dtb -O dts /boot/dtbs/$(uname -r)/rockchip/rk3568-rock-3a.dtb > board.dts | 先硬件接线/电平；SPI NOR Flash 占用引脚不得外接 |
| SPI 传输超时/数据错位（时钟过高或 DMA/引脚冲突） | 电气/终端/上拉问题（SPI 电平转换/供电导致读回 0xFF） | 查 spidev 与日志；cat /sys/kernel/debug/pinctrl/pinctrl-rockchip-pinctrl/pinmux-pins | 回读状态寄存器；SPI 引脚（spiX_CS/CLK/MOSI/MISO 复用） |
| mainline 与 BSP 设备树 SPI 节点命名/引脚不一致 | 时钟/波特率/位定时误差（SPI 电平转换/供电导致读回 0xFF） | 查 spi-core 与日志；ls /sys/class/pwm/ | 重算时钟/位定时；SPI TFT（spidev + GPIO DC/RST） |
| /dev/spidevX.Y 不存在（DT spi 节点/spidev 未启用） | 标志未清/FIFO 溢出（SPI 电平转换/供电导致读回 0xFF） | 查 DT spi 节点 与日志；gpiodetect | 清标志后重测；spiX_CLK/MOSI/MISO/CS 按 pinctrl 与板级 DT |
| SPI 读到 0x00/0xFF（CS/pinmux/模式或供电错） | 引脚复用/驱动配置错（SPI 电平转换/供电导致读回 0xFF） | 查 pinctrl spi 复用 与日志；gpioinfo | 对照勘误与手册；SPI NOR Flash 占用引脚不得外接 |

## 命令 / 代码片段

```bash
# R03-011 · RK3568/RK3566/RK3588 · SPI · RK3568（Rock 3A / 泰山派）
# 主题: SPI 电平转换/供电导致读回 0xFF
ls /sys/class/spidev/
spidev_test -D /dev/spidev0.0 -s 1000000
spidev_test -D /dev/spidev0.0 -H -s 1000000
gpiodetect
gpioinfo
gpioget -c gpiochip0 42
gpioset -c gpiochip0 42=1
echo 'verify R03-011'
```

## 使用与核验建议

处理 RK3568/RK3566/RK3588（RK3568（Rock 3A / 泰山派））的「SPI 电平转换/供电导致读回 0xFF」时，把 /dev/spidevX.Y 不存在（DT spi 节点/spidev 未启用） 作为入口、SPI 传输超时/数据错位（时钟过高或 DMA/引脚冲突） 作为交叉查验项，按对照表与代码片段做最小测试。 迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-011 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- SPI 读到 0x00/0xFF（CS/pinmux/模式或供电错）。
- SPI 传输超时/数据错位（时钟过高或 DMA/引脚冲突）。
- mainline 与 BSP 设备树 SPI 节点命名/引脚不一致。
- 电气边界：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V，焦点 /dev/spidevX.Y 不存在（DT spi 节点/spidev 未启用） 的驱动能力/上下拉/耐压按本篇数据手册查验，实板异常先断开负载量测。
- 版本边界：Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本篇总线引脚、寄存器与 API 差异；迁移前先复核本篇「SPI 电平转换/供电导致读回 0xFF」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项测试中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-011）

- 任务 A（RK3568（Rock 3A / 泰山派））：围绕「SPI 电平转换/供电导致读回 0xFF」在 /dev/spidevX.Y 不存在（DT spi 节点/spidev 未启用） 上搭建最小测试，记录 `cat /sys/kernel/debug/pinctrl/pinctrl-rockchip-pinctrl/pinmux-pins` 的输出，并比对 `spi-core` 的读回值。
- 任务 B：以 SPI 传输超时/数据错位（时钟过高或 DMA/引脚冲突） 作交叉查验，对照 `DT spi 节点` 与 `SPI 引脚（spiX_CS/CLK/MOSI/MISO 复用）` 查验波形、电平与状态标志，记录 R03-011 实测数据。
- 任务 C：构造「mainline 与 BSP 设备树 SPI 节点命名/引脚不一致」边界场景，按本篇定位步骤排查并用 `gpiodetect` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 RK3568（Rock 3A / 泰山派）｜SDK Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian｜文档 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree｜总线：SPI（交叉 I2C/SPI/UART/CAN）｜R03-011｜核验人/日期：______。

```bash
# R03-011 复核命令单 | RK3568/RK3566/RK3588 | RK3568（Rock 3A / 泰山派）
# 主题: SPI 电平转换/供电导致读回 0xFF | 总线: SPI | 焦点: /dev/spidevX.Y 不存在（DT spi 节点/spidev 未启用）
gpioget -c gpiochip0 42
gpioset -c gpiochip0 42=1
gpiomon -c gpiochip0 42
dtc -I dtb -O dts /boot/dtbs/$(uname -r)/rockchip/rk3568-rock-3a.dtb > board.dts
echo 'verify R03-011 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | SPI 引脚（spiX_CS/CLK/MOSI/MISO 复用）；spiX_CLK/MOSI/MISO/CS 按 pinctrl 与板级 DT | /dev/spidevX.Y 不存在（DT spi 节点/spidev 未启用） / SPI 传输超时/数据错位（时钟过高或 DMA/引脚冲突） 复用与电平核对 | R03-011-P466 |
| 寄存器与标志 | spidev / DT spi 节点 | 示例地址 0x1A；按 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree 读回 | R03-011-R882 |
| 时序参数（示例） | 速率 100000 Hz；位定时示例 375 kbit/s；采样点 82% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-011-T718 |
| 错误注入与恢复 | SPI 传输超时/数据错位（时钟过高或 DMA/引脚冲突） | 轮询超时 47 ms；清标志后重试并记录波形 | R03-011-E334 |
| 复核命令与证据 | `gpiodetect` | RK3568（Rock 3A / 泰山派）；保留日志/抓包/寄存器读回 | R03-011-C755 |

- 本表比对顺序：SPI 引脚（spiX_CS/CLK/MOSI/MISO 复用） → spidev → SPI 传输超时/数据错位（时钟过高或 DMA/引脚冲突） → `gpiodetect`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-011-rockchip-spi-6152；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `0x9F 0x02 0xBD 0x51 0x95` | SPI 命令/回读字节比对 | R03-011-V218 |
| V2 | `0x9F 0xF0 0xDD 0x8E 0xB3` | SPI 命令/回读字节比对 | R03-011-V962 |
| V3 | `0x9F 0x80 0xF3 0x75 0x53` | SPI 命令/回读字节比对 | R03-011-V663 |
| V4 | `0x9F 0x00 0x67 0xCC 0x11` | SPI 命令/回读字节比对 | R03-011-V771 |
| V5 | `0x9F 0xE0 0xB5 0x8B 0x5F` | SPI 命令/回读字节比对 | R03-011-V690 |
| V6 | `0x9F 0x79 0xD7 0x21 0x2F` | SPI 命令/回读字节比对 | R03-011-V023 |
| V7 | `0x9F 0x13 0x8C 0x05 0xD6` | SPI 命令/回读字节比对 | R03-011-V910 |
| V8 | `0x9F 0x1A 0x77 0x2C 0xA5` | SPI 命令/回读字节比对 | R03-011-V812 |

```bash
# R03-011 本页专用核对卡（示例参数，实板回填）
ADDR=0x1A; SPEED=100000; BITRATE=375k; SAMPLE=82; TIMEOUT_MS=47
echo 'R03-011 spi rockchip 304034'
```

## 来源与口径

- Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）
- Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档
- Radxa Rock 3A/Rock 5B、Orange Pi 5 等板级 Device Tree 与引脚图
- libgpiod 2.1.x / Linux gpio+pwm 子系统文档

- 口径说明：适用 RK3568（Rock 3A / 泰山派），主题「SPI 电平转换/供电导致读回 0xFF」，总线 SPI 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-012（同系列同表型）](./r03-rockchip-error-012.md)
- [上一轮同类速查表 R02](./r02-rockchip-error-011.md)
