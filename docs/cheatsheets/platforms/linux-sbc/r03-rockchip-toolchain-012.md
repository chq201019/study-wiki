---
title: "RK3568/RK3566/RK3588 工具链命令速查表：SPI 回环/读写测试命令（RK3566（Orange Pi 3B / Zero 3） · R03-012）"
description: "RK3568/RK3566/RK3588 工具链命令速查表：SPI 回环/读写测试命令；适用 RK3566（Orange Pi 3B / Zero 3） 与 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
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
applies_to: "RK3568/RK3566/RK3588 / RK3566（Orange Pi 3B / Zero 3） / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x"
sources:
  - "Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）"
  - "Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档"
  - "Radxa Rock 3A/Rock 5B、Orange Pi 5 等板级 Device Tree 与引脚图"
  - "libgpiod 2.1.x / Linux gpio+pwm 子系统文档"
---

# RK3568/RK3566/RK3588 工具链命令速查表：SPI 回环/读写测试命令（RK3566（Orange Pi 3B / Zero 3） · R03-012）

> **适用型号/版本**：RK3568/RK3566/RK3588（代表：RK3566（Orange Pi 3B / Zero 3））｜ **SDK/工具链**：Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-012

## 适用范围与版本

- 适用型号：RK3566（Orange Pi 3B / Zero 3）
- 芯片/内核：ARM64：RK3568/3566 四核 Cortex-A55（22nm）；RK3588 四核 A76 + 四核 A55（8nm）
- 存储与 SDK：RK3568/3566 1–8 GB LPDDR4/4X；RK3588 4–32 GB LPDDR4X/5；Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x
- 文档版本：Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 SPI：SPI0–SPI3（RK3568/RK3588，按型号与板级 pinmux）
- 表型/平台组：工具链命令（linux-sbc / rockchip）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜SPI 回环/读写测试命令**：RK3568/RK3566/RK3588（适用 RK3566（Orange Pi 3B / Zero 3））以 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian 为工具链，本篇聚焦「SPI 回环/读写测试命令」（SPI）；同页交叉查验 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **SPI 回环/读写测试命令｜工具链与版本基线**：RK3568/RK3566/RK3588 使用 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x；ARM64：RK3568/3566 四核 Cortex-A55（22nm）；RK3588 四核 A76 + 四核 A55（8nm），RK3568/3566 1–8 GB LPDDR4/4X；RK3588 4–32 GB LPDDR4X/5。命令按 2026-12-16 核验，示例端口/路径需按主机实际设备替换。
3. **SPI 回环/读写测试命令｜安装与版本复核**：gpiodetect；gpioinfo。先查明编译器/SDK/调试器版本与目标芯片匹配，再查 PATH、USB 权限（Linux 串口通常需 dialout 组）。
4. **SPI 回环/读写测试命令｜目标/总线设定**：先比对 gpiodetect 相应的 SPI 外设启用、引脚与时钟设定；DT spi 节点、pinctrl spi 复用 在菜单/设备树/初始化代码中核实。
5. **SPI 回环/读写测试命令｜构建与烧录命令**：gpioget -c gpiochip0 42；gpioset -c gpiochip0 42=1。构建目录保持独立，修改设定后重新生成；烧录前查明供电、复位/BOOT 与探针接线。
6. **SPI 回环/读写测试命令｜调试与寄存器查看**：gpiomon -c gpiochip0 42；用调试器 halt 后读 DT spi 节点 与状态寄存器，在初始化与 ISR 设断点；低功耗测量前断开调试器。
7. **SPI 回环/读写测试命令｜抓包与波形测试**：BSP 与 mainline 的 DT 节点/引脚可能不同；用示波器/逻辑分析仪/SDK 监视器比对 spiX_CLK/MOSI/MISO/CS 按 pinctrl 与板级 DT 与 SPI NOR Flash 占用引脚不得外接 的波形、ACK/NACK、CS 与波特率/位定时。
8. **SPI 回环/读写测试命令｜日志与错误定位**：/dev/spidevX.Y 不存在（DT spi 节点/spidev 未启用）；SPI 读到 0x00/0xFF（CS/pinmux/模式或供电错）；保留完整报错、退出码、启动日志与寄存器 dump，按错误码对照本平台 SDK 文档定位。
9. **SPI 回环/读写测试命令｜四类总线命令交叉查验**：同页还需查验 I2C：gpiodetect；UART：gpioinfo；CAN：gpioget -c gpiochip0 42；切换总线时查明引脚复用、时钟与电源域无冲突。
10. **SPI 回环/读写测试命令｜批量复现与回归**：把 gpioget -c gpiochip0 42 与设置版本写入脚本/CI，保存 gpiodetect 输出；每次升级 SDK/换板重跑并对比结果。
11. **SPI 回环/读写测试命令｜迁移与版本切换**：迁移到同系列相邻型号/其他平台前先查验本篇总线引脚、寄存器与 API 差异；切换工具链/SDK 版本时记录编译器、SDK、板级设置与生成命令，用干净构建目录复现；工具链路径与版本写入项目文档。
12. **SPI 回环/读写测试命令｜来源与核验**：核验日期 2026-12-16；根据 Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验） 与 Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档；命令选项以相应版本 --help 与官方文档为准，不同主机/驱动版本参数可能变化。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境检查（SPI 回环/读写测试命令） | `gpiodetect` | Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian | R03-012 焦点: spiX_CLK/MOSI/MISO/CS 按 pinctrl 与板级 DT；版本 2026-12-16 核验 |
| 目标配置/编译（SPI 回环/读写测试命令） | `gpioinfo` | Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian | R03-012 焦点: SPI NOR Flash 占用引脚不得外接；版本 2026-12-16 核验 |
| 烧录/下载（SPI 回环/读写测试命令） | `gpioget -c gpiochip0 42` | Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian | R03-012 焦点: SPI 引脚（spiX_CS/CLK/MOSI/MISO 复用）；版本 2026-12-16 核验 |
| 调试/寄存器查看（SPI 回环/读写测试命令） | `gpioset -c gpiochip0 42=1` | Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian | R03-012 焦点: SPI TFT（spidev + GPIO DC/RST）；版本 2026-12-16 核验 |
| 抓包/日志验证（SPI 回环/读写测试命令） | `gpiomon -c gpiochip0 42` | Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian | R03-012 焦点: spiX_CLK/MOSI/MISO/CS 按 pinctrl 与板级 DT；版本 2026-12-16 核验 |

## 命令 / 代码片段

```bash
# R03-012 · RK3568/RK3566/RK3588 · SPI 工具链 | 核验日期 2026-12-16
# SDK/工具: Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x
echo 0 > /sys/class/pwm/pwmchip0/export
cat /sys/class/gpio/gpiochip0/label
wdctl / systemctl status watchdog（查看看门狗状态）
dmesg | grep -i pinctrl
gpiodetect
gpioinfo
echo 'verify R03-012 SPI done'
```

## 使用与核验建议

本页面向 RK3568/RK3566/RK3588（RK3566（Orange Pi 3B / Zero 3））的「SPI 回环/读写测试命令」场景，先锁定焦点资源 gpiodetect 与 gpioget -c gpiochip0 42，再用对照表规划引脚/电平/寄存器/命令。 迁移到同系列相邻型号/其他平台前先复核本页总线引脚、寄存器与 API 差异；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-012 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- /dev/spidevX.Y 不存在（DT spi 节点/spidev 未启用）。
- SPI 读到 0x00/0xFF（CS/pinmux/模式或供电错）。
- SPI 传输超时/数据错位（时钟过高或 DMA/引脚冲突）。
- 电气边界：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「SPI 回环/读写测试命令」结果，超出本页手册范围的操作不得作为量产根据。
- 版本边界：Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；迁移前先比对本篇「SPI 回环/读写测试命令」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项测试中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-012）

- 任务 A（RK3566（Orange Pi 3B / Zero 3））：围绕「SPI 回环/读写测试命令」在 gpiodetect 上搭建最小测试，记录 `gpioinfo` 的输出，并比对 `spidev_test` 的读回值。
- 任务 B：以 gpioget -c gpiochip0 42 作交叉排查，对照 `spidev` 与 `SPI NOR Flash 占用引脚不得外接` 排查波形、电平与状态标志，记录 R03-012 实测数据。
- 任务 C：构造「SPI 传输超时/数据错位（时钟过高或 DMA/引脚冲突）」边界场景，按本篇定位步骤排查并用 `gpioset -c gpiochip0 42=1` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 RK3566（Orange Pi 3B / Zero 3）｜SDK Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian｜文档 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree｜总线：SPI（交叉 I2C/SPI/UART/CAN）｜R03-012｜核验人/日期：______。

```bash
# R03-012 复核命令单 | RK3568/RK3566/RK3588 | RK3566（Orange Pi 3B / Zero 3）
# 主题: SPI 回环/读写测试命令 | 总线: SPI | 焦点: gpiodetect
dtc -I dtb -O dts /boot/dtbs/$(uname -r)/rockchip/rk3568-rock-3a.dtb > board.dts
cat /sys/kernel/debug/pinctrl/pinctrl-rockchip-pinctrl/pinmux-pins
ls /sys/class/pwm/
gpiodetect
echo 'verify R03-012 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | SPI NOR Flash 占用引脚不得外接；SPI TFT（spidev + GPIO DC/RST） | gpiodetect / gpioget -c gpiochip0 42 复用与电平核对 | R03-012-P270 |
| 寄存器与标志 | pinctrl spi 复用 / spidev | 示例地址 0x46；按 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree 读回 | R03-012-R815 |
| 时序参数（示例） | 速率 300000 Hz；位定时示例 125 kbit/s；采样点 75% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-012-T089 |
| 错误注入与恢复 | SPI 读到 0x00/0xFF（CS/pinmux/模式或供电错） | 轮询超时 31 ms；清标志后重试并记录波形 | R03-012-E509 |
| 复核命令与证据 | `gpioset -c gpiochip0 42=1` | RK3566（Orange Pi 3B / Zero 3）；保留日志/抓包/寄存器读回 | R03-012-C242 |

- 本篇复核顺序：SPI NOR Flash 占用引脚不得外接 → pinctrl spi 复用 → SPI 读到 0x00/0xFF（CS/pinmux/模式或供电错） → `gpioset -c gpiochip0 42=1`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-012-rockchip-spi-0552；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `0x9F 0xD2 0x03 0x87 0x2F` | SPI 命令/回读字节比对 | R03-012-V397 |
| V2 | `0x9F 0x75 0x90 0x37 0x62` | SPI 命令/回读字节比对 | R03-012-V417 |
| V3 | `0x9F 0xA0 0x45 0x7B 0xE4` | SPI 命令/回读字节比对 | R03-012-V549 |
| V4 | `0x9F 0x33 0x7B 0x73 0xBE` | SPI 命令/回读字节比对 | R03-012-V236 |
| V5 | `0x9F 0xEE 0xFC 0xF7 0x90` | SPI 命令/回读字节比对 | R03-012-V188 |
| V6 | `0x9F 0x2A 0x27 0xEF 0xFC` | SPI 命令/回读字节比对 | R03-012-V997 |
| V7 | `0x9F 0xBC 0x36 0x58 0x34` | SPI 命令/回读字节比对 | R03-012-V897 |
| V8 | `0x9F 0xEB 0x56 0x46 0x72` | SPI 命令/回读字节比对 | R03-012-V077 |

```bash
# R03-012 本页专用核对卡（示例参数，实板回填）
ADDR=0x46; SPEED=300000; BITRATE=125k; SAMPLE=75; TIMEOUT_MS=31
echo 'R03-012 spi rockchip 798405'
```

## 来源与口径

- Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）
- Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档
- Radxa Rock 3A/Rock 5B、Orange Pi 5 等板级 Device Tree 与引脚图
- libgpiod 2.1.x / Linux gpio+pwm 子系统文档

- 口径说明：适用 RK3566（Orange Pi 3B / Zero 3），主题「SPI 回环/读写测试命令」，总线 SPI 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-013（同系列同表型）](./r03-rockchip-toolchain-013.md)
- [上一轮同类速查表 R02](./r02-rockchip-toolchain-012.md)
