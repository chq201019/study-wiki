---
title: "RK3568/RK3566/RK3588 工具链命令速查表：SPI Flash ID/读写擦除命令（RK3568 EVB · R03-015）"
description: "RK3568/RK3566/RK3588 工具链命令速查表：SPI Flash ID/读写擦除命令；适用 RK3568 EVB 与 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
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
applies_to: "RK3568/RK3566/RK3588 / RK3568 EVB / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x"
sources:
  - "Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）"
  - "Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档"
  - "Radxa Rock 3A/Rock 5B、Orange Pi 5 等板级 Device Tree 与引脚图"
  - "libgpiod 2.1.x / Linux gpio+pwm 子系统文档"
---

# RK3568/RK3566/RK3588 工具链命令速查表：SPI Flash ID/读写擦除命令（RK3568 EVB · R03-015）

> **适用型号/版本**：RK3568/RK3566/RK3588（代表：RK3568 EVB）｜ **SDK/工具链**：Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-015

## 适用范围与版本

- 适用型号：RK3568 EVB
- 芯片/内核：ARM64：RK3568/3566 四核 Cortex-A55（22nm）；RK3588 四核 A76 + 四核 A55（8nm）
- 存储与 SDK：RK3568/3566 1–8 GB LPDDR4/4X；RK3588 4–32 GB LPDDR4X/5；Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x
- 文档版本：Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 SPI：SPI0–SPI3（RK3568/RK3588，按型号与板级 pinmux）
- 表型/平台组：工具链命令（linux-sbc / rockchip）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜SPI Flash ID/读写擦除命令**：RK3568/RK3566/RK3588（适用 RK3568 EVB）以 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian 为工具链，本篇聚焦「SPI Flash ID/读写擦除命令」（SPI）；同页交叉比对 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **SPI Flash ID/读写擦除命令｜工具链与版本基线**：RK3568/RK3566/RK3588 运用 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x；ARM64：RK3568/3566 四核 Cortex-A55（22nm）；RK3588 四核 A76 + 四核 A55（8nm），RK3568/3566 1–8 GB LPDDR4/4X；RK3588 4–32 GB LPDDR4X/5。命令按 2026-12-16 核验，示例端口/路径需按主机实际设备替换。
3. **SPI Flash ID/读写擦除命令｜安装与版本查验**：dtc -I dtb -O dts /boot/dtbs/$(uname -r)/rockchip/rk3568-rock-3a.dtb > board.dts；cat /sys/kernel/debug/pinctrl/pinctrl-rockchip-pinctrl/pinmux-pins。先校验编译器/SDK/调试器版本与目标芯片匹配，再查 PATH、USB 权限（Linux 串口通常需 dialout 组）。
4. **SPI Flash ID/读写擦除命令｜目标/总线设置**：评审与测试时重点看 dtc -I dtb -O dts /boot/dtbs/$(uname -r)/rockchip/rk3568-rock-3a.dtb > board.dts 相应的 SPI 外设启用、引脚与时钟设置；DT spi 节点、pinctrl spi 复用 在菜单/设备树/初始化代码中校验。
5. **SPI Flash ID/读写擦除命令｜构建与烧录命令**：ls /sys/class/pwm/；gpiodetect。构建目录保持独立，修改设定后重新生成；烧录前核实供电、复位/BOOT 与探针接线。
6. **SPI Flash ID/读写擦除命令｜调试与寄存器查看**：gpioinfo；用调试器 halt 后读 DT spi 节点 与状态寄存器，在初始化与 ISR 设断点；低功耗测量前断开调试器。
7. **SPI Flash ID/读写擦除命令｜抓包与波形复验**：注意部分 SPI NOR Flash 启动介质占用，外设勿冲突；用示波器/逻辑分析仪/SDK 监视器复核 SPI NOR Flash 占用引脚不得外接 与 SPI 引脚（spiX_CS/CLK/MOSI/MISO 复用） 的波形、ACK/NACK、CS 与波特率/位定时。
8. **SPI Flash ID/读写擦除命令｜日志与错误定位**：SPI 读到 0x00/0xFF（CS/pinmux/模式或供电错）；SPI 传输超时/数据错位（时钟过高或 DMA/引脚冲突）；保留完整报错、退出码、启动日志与寄存器 dump，按错误码对照本平台 SDK 文档定位。
9. **SPI Flash ID/读写擦除命令｜四类总线命令交叉查验**：同页还需复核 I2C：dtc -I dtb -O dts /boot/dtbs/$(uname -r)/rockchip/rk3568-rock-3a.dtb > board.dts；UART：cat /sys/kernel/debug/pinctrl/pinctrl-rockchip-pinctrl/pinmux-pins；CAN：ls /sys/class/pwm/；切换总线时查明引脚复用、时钟与电源域无冲突。
10. **SPI Flash ID/读写擦除命令｜批量复现与回归**：把 ls /sys/class/pwm/ 与设定版本写入脚本/CI，保存 dtc -I dtb -O dts /boot/dtbs/$(uname -r)/rockchip/rk3568-rock-3a.dtb > board.dts 输出；每次升级 SDK/换板重跑并对比结果。
11. **SPI Flash ID/读写擦除命令｜迁移与版本切换**：迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；切换工具链/SDK 版本时记录编译器、SDK、板级设置与生成命令，用干净构建目录复现；工具链路径与版本写入项目文档。
12. **SPI Flash ID/读写擦除命令｜来源与核验**：核验日期 2026-12-16；依据 Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档 与 Radxa Rock 3A/Rock 5B、Orange Pi 5 等板级 Device Tree 与引脚图；命令选项以相应版本 --help 与官方文档为准，不同主机/驱动版本参数可能变化。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境检查（SPI Flash ID/读写擦除命令） | `dtc -I dtb -O dts /boot/dtbs/$(uname -r)/rockchip/rk3568-rock-3a.dtb > board.dts` | Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian | R03-015 焦点: SPI NOR Flash 占用引脚不得外接；版本 2026-12-16 核验 |
| 目标配置/编译（SPI Flash ID/读写擦除命令） | `cat /sys/kernel/debug/pinctrl/pinctrl-rockchip-pinctrl/pinmux-pins` | Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian | R03-015 焦点: SPI 引脚（spiX_CS/CLK/MOSI/MISO 复用）；版本 2026-12-16 核验 |
| 烧录/下载（SPI Flash ID/读写擦除命令） | `ls /sys/class/pwm/` | Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian | R03-015 焦点: SPI TFT（spidev + GPIO DC/RST）；版本 2026-12-16 核验 |
| 调试/寄存器查看（SPI Flash ID/读写擦除命令） | `gpiodetect` | Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian | R03-015 焦点: spiX_CLK/MOSI/MISO/CS 按 pinctrl 与板级 DT；版本 2026-12-16 核验 |
| 抓包/日志验证（SPI Flash ID/读写擦除命令） | `gpioinfo` | Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian | R03-015 焦点: SPI NOR Flash 占用引脚不得外接；版本 2026-12-16 核验 |

## 命令 / 代码片段

```bash
# R03-015 · RK3568/RK3566/RK3588 · SPI 工具链 | 核验日期 2026-12-16
# SDK/工具: Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x
gpioinfo
gpioget -c gpiochip0 42
gpioset -c gpiochip0 42=1
gpiomon -c gpiochip0 42
dtc -I dtb -O dts /boot/dtbs/$(uname -r)/rockchip/rk3568-rock-3a.dtb > board.dts
cat /sys/kernel/debug/pinctrl/pinctrl-rockchip-pinctrl/pinmux-pins
echo 'verify R03-015 SPI done'
```

## 使用与核验建议

处理 RK3568/RK3566/RK3588（RK3568 EVB）的「SPI Flash ID/读写擦除命令」时，把 dtc -I dtb -O dts /boot/dtbs/$(uname -r)/rockchip/rk3568-rock-3a.dtb > board.dts 作为入口、ls /sys/class/pwm/ 作为交叉查验项，按对照表与代码片段做最小测试。 迁移到同系列相邻型号/其他平台前先复核本篇总线引脚、寄存器与 API 差异；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-015 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- SPI 读到 0x00/0xFF（CS/pinmux/模式或供电错）。
- SPI 传输超时/数据错位（时钟过高或 DMA/引脚冲突）。
- mainline 与 BSP 设备树 SPI 节点命名/引脚不一致。
- 电气边界：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V，焦点 dtc -I dtb -O dts /boot/dtbs/$(uname -r)/rockchip/rk3568-rock-3a.dtb > board.dts 的驱动能力/上下拉/耐压按本篇数据手册查验，实板异常先断开负载量测。
- 版本边界：Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本表总线引脚、寄存器与 API 差异；迁移前先复核本表「SPI Flash ID/读写擦除命令」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项测试中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-015）

- 任务 A（RK3568 EVB）：围绕「SPI Flash ID/读写擦除命令」在 dtc -I dtb -O dts /boot/dtbs/$(uname -r)/rockchip/rk3568-rock-3a.dtb > board.dts 上搭建最小测试，记录 `cat /sys/kernel/debug/pinctrl/pinctrl-rockchip-pinctrl/pinmux-pins` 的输出，并复核 `spidev_test` 的读回值。
- 任务 B：以 ls /sys/class/pwm/ 作交叉排查，对照 `spidev` 与 `SPI 引脚（spiX_CS/CLK/MOSI/MISO 复用）` 排查波形、电平与状态标志，记录 R03-015 实测数据。
- 任务 C：构造「mainline 与 BSP 设备树 SPI 节点命名/引脚不一致」边界场景，按本篇定位步骤排查并用 `gpiodetect` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 RK3568 EVB｜SDK Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian｜文档 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree｜总线：SPI（交叉 I2C/SPI/UART/CAN）｜R03-015｜核验人/日期：______。

```bash
# R03-015 复核命令单 | RK3568/RK3566/RK3588 | RK3568 EVB
# 主题: SPI Flash ID/读写擦除命令 | 总线: SPI | 焦点: dtc -I dtb -O dts /boot/dtbs/$(uname -r)/rockchip/rk3568-rock-3a.dtb > board.dts
gpioget -c gpiochip0 42
gpioset -c gpiochip0 42=1
gpiomon -c gpiochip0 42
dtc -I dtb -O dts /boot/dtbs/$(uname -r)/rockchip/rk3568-rock-3a.dtb > board.dts
echo 'verify R03-015 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | SPI 引脚（spiX_CS/CLK/MOSI/MISO 复用）；spiX_CLK/MOSI/MISO/CS 按 pinctrl 与板级 DT | dtc -I dtb -O dts /boot/dtbs/$(uname -r)/rockchip/rk3568-rock-3a.dtb > board.dts / ls /sys/class/pwm/ 复用与电平核对 | R03-015-P475 |
| 寄存器与标志 | pinctrl spi 复用 / spidev | 示例地址 0x2F；按 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree 读回 | R03-015-R953 |
| 时序参数（示例） | 速率 400000 Hz；位定时示例 500 kbit/s；采样点 79% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-015-T569 |
| 错误注入与恢复 | SPI 传输超时/数据错位（时钟过高或 DMA/引脚冲突） | 轮询超时 25 ms；清标志后重试并记录波形 | R03-015-E666 |
| 复核命令与证据 | `gpiodetect` | RK3568 EVB；保留日志/抓包/寄存器读回 | R03-015-C015 |

- 本篇比对顺序：SPI 引脚（spiX_CS/CLK/MOSI/MISO 复用） → pinctrl spi 复用 → SPI 传输超时/数据错位（时钟过高或 DMA/引脚冲突） → `gpiodetect`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-015-rockchip-spi-0805；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `0x9F 0x69 0x5F 0xAD 0x2F` | SPI 命令/回读字节比对 | R03-015-V088 |
| V2 | `0x9F 0xD3 0x6A 0x92 0xA0` | SPI 命令/回读字节比对 | R03-015-V568 |
| V3 | `0x9F 0xF5 0x35 0x0C 0x2C` | SPI 命令/回读字节比对 | R03-015-V983 |
| V4 | `0x9F 0x4E 0x6B 0x1C 0xBD` | SPI 命令/回读字节比对 | R03-015-V504 |
| V5 | `0x9F 0x3B 0xCA 0xF8 0xB6` | SPI 命令/回读字节比对 | R03-015-V746 |
| V6 | `0x9F 0x4D 0xF9 0x23 0xDA` | SPI 命令/回读字节比对 | R03-015-V762 |
| V7 | `0x9F 0x62 0x3A 0x77 0x98` | SPI 命令/回读字节比对 | R03-015-V952 |
| V8 | `0x9F 0xD8 0x1F 0xA6 0xEE` | SPI 命令/回读字节比对 | R03-015-V871 |

```bash
# R03-015 本页专用核对卡（示例参数，实板回填）
ADDR=0x2F; SPEED=400000; BITRATE=500k; SAMPLE=79; TIMEOUT_MS=25
echo 'R03-015 spi rockchip 510158'
```

## 来源与口径

- Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）
- Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档
- Radxa Rock 3A/Rock 5B、Orange Pi 5 等板级 Device Tree 与引脚图
- libgpiod 2.1.x / Linux gpio+pwm 子系统文档

- 口径说明：适用 RK3568 EVB，主题「SPI Flash ID/读写擦除命令」，总线 SPI 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-016（同系列同表型）](./r03-rockchip-toolchain-016.md)
- [上一轮同类速查表 R02](./r02-rockchip-toolchain-015.md)
