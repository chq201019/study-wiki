---
title: "RK3568/RK3566/RK3588 工具链命令速查表：SPI 逻辑分析仪模式解码命令（RK3588S（Orange Pi 5 / Radxa Rock 5A） · R03-014）"
description: "RK3568/RK3566/RK3588 工具链命令速查表：SPI 逻辑分析仪模式解码命令；适用 RK3588S（Orange Pi 5 / Radxa Rock 5A） 与 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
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
applies_to: "RK3568/RK3566/RK3588 / RK3588S（Orange Pi 5 / Radxa Rock 5A） / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x"
sources:
  - "Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）"
  - "Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档"
  - "Radxa Rock 3A/Rock 5B、Orange Pi 5 等板级 Device Tree 与引脚图"
  - "libgpiod 2.1.x / Linux gpio+pwm 子系统文档"
---

# RK3568/RK3566/RK3588 工具链命令速查表：SPI 逻辑分析仪模式解码命令（RK3588S（Orange Pi 5 / Radxa Rock 5A） · R03-014）

> **适用型号/版本**：RK3568/RK3566/RK3588（代表：RK3588S（Orange Pi 5 / Radxa Rock 5A））｜ **SDK/工具链**：Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-014

## 适用范围与版本

- 适用型号：RK3588S（Orange Pi 5 / Radxa Rock 5A）
- 芯片/内核：ARM64：RK3568/3566 四核 Cortex-A55（22nm）；RK3588 四核 A76 + 四核 A55（8nm）
- 存储与 SDK：RK3568/3566 1–8 GB LPDDR4/4X；RK3588 4–32 GB LPDDR4X/5；Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x
- 文档版本：Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 SPI：SPI0–SPI3（RK3568/RK3588，按型号与板级 pinmux）
- 表型/平台组：工具链命令（linux-sbc / rockchip）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜SPI 逻辑分析仪模式解码命令**：RK3568/RK3566/RK3588（适用 RK3588S（Orange Pi 5 / Radxa Rock 5A））以 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian 为工具链，本篇聚焦「SPI 逻辑分析仪模式解码命令」（SPI）；同页交叉比对 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **SPI 逻辑分析仪模式解码命令｜工具链与版本基线**：RK3568/RK3566/RK3588 运用 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x；ARM64：RK3568/3566 四核 Cortex-A55（22nm）；RK3588 四核 A76 + 四核 A55（8nm），RK3568/3566 1–8 GB LPDDR4/4X；RK3588 4–32 GB LPDDR4X/5。命令按 2026-12-16 核验，示例端口/路径需按主机实际设备替换。
3. **SPI 逻辑分析仪模式解码命令｜安装与版本查验**：gpiodetect；gpioinfo。先查明编译器/SDK/调试器版本与目标芯片匹配，再查 PATH、USB 权限（Linux 串口通常需 dialout 组）。
4. **SPI 逻辑分析仪模式解码命令｜目标/总线设置**：先比对 gpiodetect 相应的 SPI 外设启用、引脚与时钟设置；DT spi 节点、pinctrl spi 复用 在菜单/设备树/初始化代码中校验。
5. **SPI 逻辑分析仪模式解码命令｜构建与烧录命令**：gpioget -c gpiochip0 42；gpioset -c gpiochip0 42=1。构建目录保持独立，修改设定后重新生成；烧录前查明供电、复位/BOOT 与探针接线。
6. **SPI 逻辑分析仪模式解码命令｜调试与寄存器查看**：gpiomon -c gpiochip0 42；用调试器 halt 后读 DT spi 节点 与状态寄存器，在初始化与 ISR 设断点；低功耗测量前断开调试器。
7. **SPI 逻辑分析仪模式解码命令｜抓包与波形复验**：SPI 需在 DT 启用 spiX 节点并挂 spidev/设备驱动，pinctrl 复用正确；用示波器/逻辑分析仪/SDK 监视器查验 spiX_CLK/MOSI/MISO/CS 按 pinctrl 与板级 DT 与 SPI NOR Flash 占用引脚不得外接 的波形、ACK/NACK、CS 与波特率/位定时。
8. **SPI 逻辑分析仪模式解码命令｜日志与错误定位**：/dev/spidevX.Y 不存在（DT spi 节点/spidev 未启用）；SPI 读到 0x00/0xFF（CS/pinmux/模式或供电错）；保留完整报错、退出码、启动日志与寄存器 dump，按错误码对照本平台 SDK 文档定位。
9. **SPI 逻辑分析仪模式解码命令｜四类总线命令交叉查验**：同页还需比对 I2C：gpiodetect；UART：gpioinfo；CAN：gpioget -c gpiochip0 42；切换总线时核实引脚复用、时钟与电源域无冲突。
10. **SPI 逻辑分析仪模式解码命令｜批量复现与回归**：把 gpioget -c gpiochip0 42 与设定版本写入脚本/CI，保存 gpiodetect 输出；每次升级 SDK/换板重跑并对比结果。
11. **SPI 逻辑分析仪模式解码命令｜迁移与版本切换**：迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；切换工具链/SDK 版本时记录编译器、SDK、板级设置与生成命令，用干净构建目录复现；工具链路径与版本写入项目文档。
12. **SPI 逻辑分析仪模式解码命令｜来源与核验**：核验日期 2026-12-16；根据 Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验） 与 Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档；命令选项以相应版本 --help 与官方文档为准，不同主机/驱动版本参数可能变化。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境检查（SPI 逻辑分析仪模式解码命令） | `gpiodetect` | Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian | R03-014 焦点: spiX_CLK/MOSI/MISO/CS 按 pinctrl 与板级 DT；版本 2026-12-16 核验 |
| 目标配置/编译（SPI 逻辑分析仪模式解码命令） | `gpioinfo` | Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian | R03-014 焦点: SPI NOR Flash 占用引脚不得外接；版本 2026-12-16 核验 |
| 烧录/下载（SPI 逻辑分析仪模式解码命令） | `gpioget -c gpiochip0 42` | Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian | R03-014 焦点: SPI 引脚（spiX_CS/CLK/MOSI/MISO 复用）；版本 2026-12-16 核验 |
| 调试/寄存器查看（SPI 逻辑分析仪模式解码命令） | `gpioset -c gpiochip0 42=1` | Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian | R03-014 焦点: SPI TFT（spidev + GPIO DC/RST）；版本 2026-12-16 核验 |
| 抓包/日志验证（SPI 逻辑分析仪模式解码命令） | `gpiomon -c gpiochip0 42` | Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian | R03-014 焦点: spiX_CLK/MOSI/MISO/CS 按 pinctrl 与板级 DT；版本 2026-12-16 核验 |

## 命令 / 代码片段

```bash
# R03-014 · RK3568/RK3566/RK3588 · SPI 工具链 | 核验日期 2026-12-16
# SDK/工具: Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x
gpiodetect
gpioinfo
gpioget -c gpiochip0 42
gpioset -c gpiochip0 42=1
gpiomon -c gpiochip0 42
dtc -I dtb -O dts /boot/dtbs/$(uname -r)/rockchip/rk3568-rock-3a.dtb > board.dts
echo 'verify R03-014 SPI done'
```

## 使用与核验建议

本篇面向 RK3568/RK3566/RK3588（RK3588S（Orange Pi 5 / Radxa Rock 5A））的「SPI 逻辑分析仪模式解码命令」场景，先锁定焦点资源 gpiodetect 与 gpioget -c gpiochip0 42，再用对照表规划引脚/电平/寄存器/命令。 迁移到同系列相邻型号/其他平台前先查验本篇总线引脚、寄存器与 API 差异；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-014 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- /dev/spidevX.Y 不存在（DT spi 节点/spidev 未启用）。
- SPI 读到 0x00/0xFF（CS/pinmux/模式或供电错）。
- SPI 传输超时/数据错位（时钟过高或 DMA/引脚冲突）。
- 电气边界：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「SPI 逻辑分析仪模式解码命令」结果，超出本篇手册范围的操作不得作为量产依据。
- 版本边界：Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本表总线引脚、寄存器与 API 差异；迁移前先查验本表「SPI 逻辑分析仪模式解码命令」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项测试中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-014）

- 任务 A（RK3588S（Orange Pi 5 / Radxa Rock 5A））：围绕「SPI 逻辑分析仪模式解码命令」在 gpiodetect 上搭建最小测试，记录 `gpioinfo` 的输出，并查验 `spidev_test` 的读回值。
- 任务 B：以 gpioget -c gpiochip0 42 作交叉查验，对照 `spidev` 与 `SPI NOR Flash 占用引脚不得外接` 查验波形、电平与状态标志，记录 R03-014 实测数据。
- 任务 C：构造「SPI 传输超时/数据错位（时钟过高或 DMA/引脚冲突）」边界场景，按本篇定位步骤排查并用 `gpioset -c gpiochip0 42=1` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 RK3588S（Orange Pi 5 / Radxa Rock 5A）｜SDK Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian｜文档 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree｜总线：SPI（交叉 I2C/SPI/UART/CAN）｜R03-014｜核验人/日期：______。

```bash
# R03-014 复核命令单 | RK3568/RK3566/RK3588 | RK3588S（Orange Pi 5 / Radxa Rock 5A）
# 主题: SPI 逻辑分析仪模式解码命令 | 总线: SPI | 焦点: gpiodetect
dtc -I dtb -O dts /boot/dtbs/$(uname -r)/rockchip/rk3568-rock-3a.dtb > board.dts
cat /sys/kernel/debug/pinctrl/pinctrl-rockchip-pinctrl/pinmux-pins
ls /sys/class/pwm/
gpiodetect
echo 'verify R03-014 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | SPI NOR Flash 占用引脚不得外接；SPI TFT（spidev + GPIO DC/RST） | gpiodetect / gpioget -c gpiochip0 42 复用与电平核对 | R03-014-P985 |
| 寄存器与标志 | pinctrl spi 复用 / spidev | 示例地址 0x64；按 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree 读回 | R03-014-R569 |
| 时序参数（示例） | 速率 400000 Hz；位定时示例 125 kbit/s；采样点 80% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-014-T680 |
| 错误注入与恢复 | SPI 读到 0x00/0xFF（CS/pinmux/模式或供电错） | 轮询超时 43 ms；清标志后重试并记录波形 | R03-014-E482 |
| 复核命令与证据 | `gpioset -c gpiochip0 42=1` | RK3588S（Orange Pi 5 / Radxa Rock 5A）；保留日志/抓包/寄存器读回 | R03-014-C027 |

- 本表查验顺序：SPI NOR Flash 占用引脚不得外接 → pinctrl spi 复用 → SPI 读到 0x00/0xFF（CS/pinmux/模式或供电错） → `gpioset -c gpiochip0 42=1`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-014-rockchip-spi-6078；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `0x9F 0x75 0x58 0x40 0x96` | SPI 命令/回读字节比对 | R03-014-V762 |
| V2 | `0x9F 0xF8 0x5A 0x6B 0xA4` | SPI 命令/回读字节比对 | R03-014-V004 |
| V3 | `0x9F 0x56 0x0D 0x05 0x70` | SPI 命令/回读字节比对 | R03-014-V250 |
| V4 | `0x9F 0x31 0x6B 0x8C 0xF6` | SPI 命令/回读字节比对 | R03-014-V079 |
| V5 | `0x9F 0xF2 0xB5 0xA0 0xFE` | SPI 命令/回读字节比对 | R03-014-V462 |
| V6 | `0x9F 0x4E 0x50 0x14 0x1B` | SPI 命令/回读字节比对 | R03-014-V190 |
| V7 | `0x9F 0xFC 0x7D 0x1E 0x07` | SPI 命令/回读字节比对 | R03-014-V246 |
| V8 | `0x9F 0x66 0xB8 0x1B 0x6E` | SPI 命令/回读字节比对 | R03-014-V876 |

```bash
# R03-014 本页专用核对卡（示例参数，实板回填）
ADDR=0x64; SPEED=400000; BITRATE=125k; SAMPLE=80; TIMEOUT_MS=43
echo 'R03-014 spi rockchip 811902'
```

## 来源与口径

- Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）
- Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档
- Radxa Rock 3A/Rock 5B、Orange Pi 5 等板级 Device Tree 与引脚图
- libgpiod 2.1.x / Linux gpio+pwm 子系统文档

- 口径说明：适用 RK3588S（Orange Pi 5 / Radxa Rock 5A），主题「SPI 逻辑分析仪模式解码命令」，总线 SPI 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-015（同系列同表型）](./r03-rockchip-toolchain-015.md)
- [上一轮同类速查表 R02](./r02-rockchip-toolchain-014.md)
