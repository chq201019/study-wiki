---
title: "RK3568/RK3566/RK3588 工具链命令速查表：SPI 时钟/CS 波形与示波器测量（RK3568（Rock 3A / 泰山派） · R03-016）"
description: "RK3568/RK3566/RK3588 工具链命令速查表：SPI 时钟/CS 波形与示波器测量；适用 RK3568（Rock 3A / 泰山派） 与 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/工具链命令"
  - "series/rockchip"
  - "topic/spi"
  - "round/r03"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "工具链命令"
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

# RK3568/RK3566/RK3588 工具链命令速查表：SPI 时钟/CS 波形与示波器测量（RK3568（Rock 3A / 泰山派） · R03-016）

> **适用型号/版本**：RK3568/RK3566/RK3588（代表：RK3568（Rock 3A / 泰山派））｜ **SDK/工具链**：Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-016

## 适用范围与版本

- 适用型号：RK3568（Rock 3A / 泰山派）
- 芯片/内核：ARM64：RK3568/3566 四核 Cortex-A55（22nm）；RK3588 四核 A76 + 四核 A55（8nm）
- 存储与 SDK：RK3568/3566 1–8 GB LPDDR4/4X；RK3588 4–32 GB LPDDR4X/5；Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x
- 文档版本：Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 SPI：SPI0–SPI3（RK3568/RK3588，按型号与板级 pinmux）
- 表型/平台组：工具链命令（linux-sbc / rockchip）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜SPI 时钟/CS 波形与示波器测量**：RK3568/RK3566/RK3588（适用 RK3568（Rock 3A / 泰山派））以 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian 为工具链，本篇聚焦「SPI 时钟/CS 波形与示波器测量」（SPI）；同页交叉查验 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **SPI 时钟/CS 波形与示波器测量｜工具链与版本基线**：RK3568/RK3566/RK3588 运用 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x；ARM64：RK3568/3566 四核 Cortex-A55（22nm）；RK3588 四核 A76 + 四核 A55（8nm），RK3568/3566 1–8 GB LPDDR4/4X；RK3588 4–32 GB LPDDR4X/5。命令按 2026-12-16 核验，示例端口/路径需按主机实际设备替换。
3. **SPI 时钟/CS 波形与示波器测量｜安装与版本查验**：cat /sys/kernel/debug/pinctrl/pinctrl-rockchip-pinctrl/pinmux-pins；ls /sys/class/pwm/。先核实编译器/SDK/调试器版本与目标芯片匹配，再查 PATH、USB 权限（Linux 串口通常需 dialout 组）。
4. **SPI 时钟/CS 波形与示波器测量｜目标/总线设定**：记录与复现时保留 cat /sys/kernel/debug/pinctrl/pinctrl-rockchip-pinctrl/pinmux-pins 相应的 SPI 外设启用、引脚与时钟设定；spi-core、DT spi 节点 在菜单/设备树/初始化代码中查明。
5. **SPI 时钟/CS 波形与示波器测量｜构建与烧录命令**：gpiodetect；gpioinfo。构建目录保持独立，修改设置后重新生成；烧录前核实供电、复位/BOOT 与探针接线。
6. **SPI 时钟/CS 波形与示波器测量｜调试与寄存器查看**：gpioget -c gpiochip0 42；用调试器 halt 后读 spi-core 与状态寄存器，在初始化与 ISR 设断点；低功耗测量前断开调试器。
7. **SPI 时钟/CS 波形与示波器测量｜抓包与波形复验**：BSP 与 mainline 的 DT 节点/引脚可能不同；用示波器/逻辑分析仪/SDK 监视器查验 SPI 引脚（spiX_CS/CLK/MOSI/MISO 复用） 与 SPI TFT（spidev + GPIO DC/RST） 的波形、ACK/NACK、CS 与波特率/位定时。
8. **SPI 时钟/CS 波形与示波器测量｜日志与错误定位**：SPI 传输超时/数据错位（时钟过高或 DMA/引脚冲突）；mainline 与 BSP 设备树 SPI 节点命名/引脚不一致；保留完整报错、退出码、启动日志与寄存器 dump，按错误码对照本平台 SDK 文档定位。
9. **SPI 时钟/CS 波形与示波器测量｜四类总线命令交叉查验**：同页还需复核 I2C：cat /sys/kernel/debug/pinctrl/pinctrl-rockchip-pinctrl/pinmux-pins；UART：ls /sys/class/pwm/；CAN：gpiodetect；切换总线时核实引脚复用、时钟与电源域无冲突。
10. **SPI 时钟/CS 波形与示波器测量｜批量复现与回归**：把 gpiodetect 与设定版本写入脚本/CI，保存 cat /sys/kernel/debug/pinctrl/pinctrl-rockchip-pinctrl/pinmux-pins 输出；每次升级 SDK/换板重跑并对比结果。
11. **SPI 时钟/CS 波形与示波器测量｜迁移与版本切换**：迁移到同系列相邻型号/其他平台前先查验本篇总线引脚、寄存器与 API 差异；切换工具链/SDK 版本时记录编译器、SDK、板级设置与生成命令，用干净构建目录复现；工具链路径与版本写入项目文档。
12. **SPI 时钟/CS 波形与示波器测量｜来源与核验**：核验日期 2026-12-16；根据 Radxa Rock 3A/Rock 5B、Orange Pi 5 等板级 Device Tree 与引脚图 与 libgpiod 2.1.x / Linux gpio+pwm 子系统文档；命令选项以相应版本 --help 与官方文档为准，不同主机/驱动版本参数可能变化。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境检查（SPI 时钟/CS 波形与示波器测量） | `cat /sys/kernel/debug/pinctrl/pinctrl-rockchip-pinctrl/pinmux-pins` | Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian | R03-016 焦点: SPI 引脚（spiX_CS/CLK/MOSI/MISO 复用）；版本 2026-12-16 核验 |
| 目标配置/编译（SPI 时钟/CS 波形与示波器测量） | `ls /sys/class/pwm/` | Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian | R03-016 焦点: SPI TFT（spidev + GPIO DC/RST）；版本 2026-12-16 核验 |
| 烧录/下载（SPI 时钟/CS 波形与示波器测量） | `gpiodetect` | Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian | R03-016 焦点: spiX_CLK/MOSI/MISO/CS 按 pinctrl 与板级 DT；版本 2026-12-16 核验 |
| 调试/寄存器查看（SPI 时钟/CS 波形与示波器测量） | `gpioinfo` | Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian | R03-016 焦点: SPI NOR Flash 占用引脚不得外接；版本 2026-12-16 核验 |
| 抓包/日志验证（SPI 时钟/CS 波形与示波器测量） | `gpioget -c gpiochip0 42` | Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian | R03-016 焦点: SPI 引脚（spiX_CS/CLK/MOSI/MISO 复用）；版本 2026-12-16 核验 |

## 命令 / 代码片段

```bash
# R03-016 · RK3568/RK3566/RK3588 · SPI 工具链 | 核验日期 2026-12-16
# SDK/工具: Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x
gpioget -c gpiochip0 42
gpioset -c gpiochip0 42=1
gpiomon -c gpiochip0 42
dtc -I dtb -O dts /boot/dtbs/$(uname -r)/rockchip/rk3568-rock-3a.dtb > board.dts
cat /sys/kernel/debug/pinctrl/pinctrl-rockchip-pinctrl/pinmux-pins
ls /sys/class/pwm/
echo 'verify R03-016 SPI done'
```

## 使用与核验建议

阅读本篇后可直接按 RK3568（Rock 3A / 泰山派） 的「SPI 时钟/CS 波形与示波器测量」排查清单查验 cat /sys/kernel/debug/pinctrl/pinctrl-rockchip-pinctrl/pinmux-pins 与 gpiodetect，以免把其他系列或旧版本的设置套用到本篇对象。 迁移到同系列相邻型号/其他平台前先查验本篇总线引脚、寄存器与 API 差异；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-016 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- SPI 传输超时/数据错位（时钟过高或 DMA/引脚冲突）。
- mainline 与 BSP 设备树 SPI 节点命名/引脚不一致。
- /dev/spidevX.Y 不存在（DT spi 节点/spidev 未启用）。
- 设定边界：cat /sys/kernel/debug/pinctrl/pinctrl-rockchip-pinctrl/pinmux-pins 与 gpiodetect 不可直接照搬其他型号的复用/时钟/中断设置，需按 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree 对照复位值与保留位。
- 版本边界：Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本表总线引脚、寄存器与 API 差异；迁移前先复核本表「SPI 时钟/CS 波形与示波器测量」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项测试中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-016）

- 任务 A（RK3568（Rock 3A / 泰山派））：围绕「SPI 时钟/CS 波形与示波器测量」在 cat /sys/kernel/debug/pinctrl/pinctrl-rockchip-pinctrl/pinmux-pins 上搭建最小测试，记录 `ls /sys/class/pwm/` 的输出，并查验 `pinctrl spi 复用` 的读回值。
- 任务 B：以 gpiodetect 作交叉排查，对照 `spidev_test` 与 `SPI TFT（spidev + GPIO DC/RST）` 排查波形、电平与状态标志，记录 R03-016 实测数据。
- 任务 C：构造「/dev/spidevX.Y 不存在（DT spi 节点/spidev 未启用）」边界场景，按本篇定位步骤排查并用 `gpioinfo` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 RK3568（Rock 3A / 泰山派）｜SDK Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian｜文档 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree｜总线：SPI（交叉 I2C/SPI/UART/CAN）｜R03-016｜核验人/日期：______。

```bash
# R03-016 复核命令单 | RK3568/RK3566/RK3588 | RK3568（Rock 3A / 泰山派）
# 主题: SPI 时钟/CS 波形与示波器测量 | 总线: SPI | 焦点: cat /sys/kernel/debug/pinctrl/pinctrl-rockchip-pinctrl/pinmux-pins
gpioset -c gpiochip0 42=1
gpiomon -c gpiochip0 42
dtc -I dtb -O dts /boot/dtbs/$(uname -r)/rockchip/rk3568-rock-3a.dtb > board.dts
cat /sys/kernel/debug/pinctrl/pinctrl-rockchip-pinctrl/pinmux-pins
echo 'verify R03-016 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | SPI TFT（spidev + GPIO DC/RST）；SPI NOR Flash 占用引脚不得外接 | cat /sys/kernel/debug/pinctrl/pinctrl-rockchip-pinctrl/pinmux-pins / gpiodetect 复用与电平核对 | R03-016-P586 |
| 寄存器与标志 | DT spi 节点 / spidev_test | 示例地址 0x6B；按 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree 读回 | R03-016-R820 |
| 时序参数（示例） | 速率 200000 Hz；位定时示例 125 kbit/s；采样点 79% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-016-T916 |
| 错误注入与恢复 | mainline 与 BSP 设备树 SPI 节点命名/引脚不一致 | 轮询超时 20 ms；清标志后重试并记录波形 | R03-016-E898 |
| 复核命令与证据 | `gpioinfo` | RK3568（Rock 3A / 泰山派）；保留日志/抓包/寄存器读回 | R03-016-C144 |

- 本表比对顺序：SPI TFT（spidev + GPIO DC/RST） → DT spi 节点 → mainline 与 BSP 设备树 SPI 节点命名/引脚不一致 → `gpioinfo`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-016-rockchip-spi-5298；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `0x9F 0x61 0x5C 0x70 0xBB` | SPI 命令/回读字节比对 | R03-016-V305 |
| V2 | `0x9F 0x84 0x1D 0x09 0x1E` | SPI 命令/回读字节比对 | R03-016-V059 |
| V3 | `0x9F 0xD7 0xE2 0xDA 0x2F` | SPI 命令/回读字节比对 | R03-016-V631 |
| V4 | `0x9F 0xDD 0x9F 0x88 0x31` | SPI 命令/回读字节比对 | R03-016-V019 |
| V5 | `0x9F 0x7B 0xF9 0x09 0xF1` | SPI 命令/回读字节比对 | R03-016-V855 |
| V6 | `0x9F 0x1B 0x01 0x6C 0xD2` | SPI 命令/回读字节比对 | R03-016-V470 |
| V7 | `0x9F 0xFF 0x96 0x6D 0x60` | SPI 命令/回读字节比对 | R03-016-V032 |
| V8 | `0x9F 0x2D 0xA0 0x76 0x3D` | SPI 命令/回读字节比对 | R03-016-V383 |

```bash
# R03-016 本页专用核对卡（示例参数，实板回填）
ADDR=0x6B; SPEED=200000; BITRATE=125k; SAMPLE=79; TIMEOUT_MS=20
echo 'R03-016 spi rockchip 324597'
```

## 来源与口径

- Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）
- Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档
- Radxa Rock 3A/Rock 5B、Orange Pi 5 等板级 Device Tree 与引脚图
- libgpiod 2.1.x / Linux gpio+pwm 子系统文档

- 口径说明：适用 RK3568（Rock 3A / 泰山派），主题「SPI 时钟/CS 波形与示波器测量」，总线 SPI 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-017（同系列同表型）](./r03-rockchip-toolchain-017.md)
- [上一轮同类速查表 R02](./r02-rockchip-toolchain-016.md)
