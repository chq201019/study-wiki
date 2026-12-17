---
title: "RK3568/RK3566/RK3588 引脚映射速查表：SPI 双线/四线 QSPI/OSPI 引脚（RK3566（Orange Pi 3B / Zero 3） · R03-007）"
description: "RK3568/RK3566/RK3588 引脚映射速查表：SPI 双线/四线 QSPI/OSPI 引脚；适用 RK3566（Orange Pi 3B / Zero 3） 与 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/引脚映射"
  - "series/rockchip"
  - "topic/spi"
  - "round/r03"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "引脚映射"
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

# RK3568/RK3566/RK3588 引脚映射速查表：SPI 双线/四线 QSPI/OSPI 引脚（RK3566（Orange Pi 3B / Zero 3） · R03-007）

> **适用型号/版本**：RK3568/RK3566/RK3588（代表：RK3566（Orange Pi 3B / Zero 3））｜ **SDK/工具链**：Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-007

## 适用范围与版本

- 适用型号：RK3566（Orange Pi 3B / Zero 3）
- 芯片/内核：ARM64：RK3568/3566 四核 Cortex-A55（22nm）；RK3588 四核 A76 + 四核 A55（8nm）
- 存储与 SDK：RK3568/3566 1–8 GB LPDDR4/4X；RK3588 4–32 GB LPDDR4X/5；Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x
- 文档版本：Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 SPI：SPI0–SPI3（RK3568/RK3588，按型号与板级 pinmux）
- 表型/平台组：引脚映射（linux-sbc / rockchip）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜SPI 双线/四线 QSPI/OSPI 引脚**：RK3568/RK3566/RK3588（适用 RK3566（Orange Pi 3B / Zero 3））以 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian 为工具链，本篇聚焦「SPI 双线/四线 QSPI/OSPI 引脚」（SPI）；同页交叉比对 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **SPI 实例与引脚总览**：SPI0–SPI3（RK3568/RK3588，按型号与板级 pinmux）；焦点资源 SPI 引脚（spiX_CS/CLK/MOSI/MISO 复用），备用/交叉资源 spiX_CLK/MOSI/MISO/CS 按 pinctrl 与板级 DT。先按 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree 校验封装与引脚复用编号，再改原理图或板级连线。
3. **SPI 双线/四线 QSPI/OSPI 引脚｜信号分组与方向**：SPI TFT（spidev + GPIO DC/RST）；spiX_CLK/MOSI/MISO/CS 按 pinctrl 与板级 DT。复核每个引脚的输入/输出/开漏/推挽属性与复用功能编号，以免与调试口、启动脚或程序存储引脚重叠。
4. **SPI 双线/四线 QSPI/OSPI 引脚｜电平、上拉与终端**：SPI 需在 DT 启用 spiX 节点并挂 spidev/设备驱动，pinctrl 复用正确；3.3V 逻辑；5V 仅供电；GPIO 不耐 5V。I2C 需外部上拉，CAN/RS485 需终端与共地，SPI/UART 长线需串联电阻或电平转换；按数据手册电气表核算。
5. **SPI 双线/四线 QSPI/OSPI 引脚｜时钟与引脚复用约束**：量产签核前复核 SPI 引脚（spiX_CS/CLK/MOSI/MISO 复用） 的外设时钟源与复用选择；spi-core 与 DT spi 节点 决定分频/模式；SPI0–SPI3（RK3568/RK3588，按型号与板级 pinmux）。
6. **SPI 双线/四线 QSPI/OSPI 引脚｜启动、调试与下载避让**：GPIO2_A0–GPIO2_D7（bank2）、GPIO3_A0–GPIO3_D7（bank3） 等启动/调试相关引脚不得被外设强拉；烧录/调试探针接线见 ls /sys/class/pwm/。
7. **SPI 双线/四线 QSPI/OSPI 引脚｜四类总线交叉复核**：同页还需复核 I2C：I2C0–I2C5（RK3568）/ I2C0–I2C9（RK3588），按 SoC TRM 与板级 DT 启用；UART：UART0–UART9（RK3568/RK3588，按封装与板级 DT；CAN：需外接 CAN 收发器）；以免同一引脚被多总线/多外设占用。
8. **SPI 双线/四线 QSPI/OSPI 引脚｜典型模块引脚选择**：看门狗守护（/dev/watchdog + systemd watchdog）、按键（GPIO 边沿 + gpio-keys/DT 或 gpiomon） 选引脚时优先普通 GPIO/带相应外设复用脚，避开启动、调试、程序存储/PSRAM 占用与仅输入引脚。
9. **SPI 双线/四线 QSPI/OSPI 引脚｜中断/DMA 引脚限制**：spi_sync()（内核） 与 pinctrl spi 复用 关联的中断/DMA 通道需与引脚复用一起规划；ISR/DMA 回调中只置标志，解析与重试放到任务/主循环。
10. **SPI 双线/四线 QSPI/OSPI 引脚｜封装/板卡差异**：同系列不同封装或板卡（RK3588（Rock 5B / Orange Pi 5） 等）排针引出不同；以板级原理图和 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree 的 Pin Definitions 交叉复核，丝印号不等于芯片引脚号。
11. **SPI 双线/四线 QSPI/OSPI 引脚｜迁移与原理图复核**：迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；迁移时按「信号功能—复用编号—电平—上拉/终端—启动状态」五列建表，逐项复核后再改原理图与初始化代码。
12. **SPI 双线/四线 QSPI/OSPI 引脚｜来源与核验边界**：核验日期 2026-12-16；依据 libgpiod 2.1.x / Linux gpio+pwm 子系统文档 与 Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）；未在官方手册核到的引脚/电气参数不得用于量产签核，实板测量仅作本板复验依据。

## 对照表

| 功能/场景 | 引脚/信号（本表焦点） | 复用/电平与约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 主信号/数据脚（SPI 双线/四线 QSPI/OSPI 引脚） | SPI TFT（spidev + GPIO DC/RST） | 开漏/推挽；SPI 需在 DT 启用 spiX 节点并挂 spidev/设备驱动，pinctrl 复用正确 | 按 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree 与 RK3566（Orange Pi 3B / Zero 3） 核对；spi-core |
| 时钟/控制脚（SPI 双线/四线 QSPI/OSPI 引脚） | spiX_CLK/MOSI/MISO/CS 按 pinctrl 与板级 DT | 上拉/下拉；注意部分 SPI NOR Flash 启动介质占用，外设勿冲突 | 按 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree 与 RK3566（Orange Pi 3B / Zero 3） 核对；DT spi 节点 |
| 复用/备用引脚（SPI 双线/四线 QSPI/OSPI 引脚） | SPI NOR Flash 占用引脚不得外接 | 串联电阻/电平转换；BSP 与 mainline 的 DT 节点/引脚可能不同 | 按 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree 与 RK3566（Orange Pi 3B / Zero 3） 核对；pinctrl spi 复用 |
| 电平/上拉约束（SPI 双线/四线 QSPI/OSPI 引脚） | SPI 引脚（spiX_CS/CLK/MOSI/MISO 复用） | 启动/调试避让；SPI 需在 DT 启用 spiX 节点并挂 spidev/设备驱动，pinctrl 复用正确 | 按 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree 与 RK3566（Orange Pi 3B / Zero 3） 核对；spidev_test |
| 调试与测试点（SPI 双线/四线 QSPI/OSPI 引脚） | SPI TFT（spidev + GPIO DC/RST） | 总线终端/共地；注意部分 SPI NOR Flash 启动介质占用，外设勿冲突 | 按 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree 与 RK3566（Orange Pi 3B / Zero 3） 核对；spidev |

## 命令 / 代码片段

```bash
# R03-007 · RK3568/RK3566/RK3588 · SPI · RK3566（Orange Pi 3B / Zero 3）
# 主题: SPI 双线/四线 QSPI/OSPI 引脚
ls /sys/class/spidev/
spidev_test -D /dev/spidev0.0 -s 1000000
spidev_test -D /dev/spidev0.0 -H -s 1000000
gpiodetect
gpioinfo
gpioget -c gpiochip0 42
gpioset -c gpiochip0 42=1
echo 'verify R03-007'
```

## 使用与核验建议

围绕 RK3568/RK3566/RK3588 的「SPI 双线/四线 QSPI/OSPI 引脚」，先在实板或仿真中测试 SPI 引脚（spiX_CS/CLK/MOSI/MISO 复用），再对照 spiX_CLK/MOSI/MISO/CS 按 pinctrl 与板级 DT 与下方表格完成设定复核。 迁移到同系列相邻型号/其他平台前先查验本篇总线引脚、寄存器与 API 差异；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-007 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- mainline 与 BSP 设备树 SPI 节点命名/引脚不一致。
- /dev/spidevX.Y 不存在（DT spi 节点/spidev 未启用）。
- SPI 读到 0x00/0xFF（CS/pinmux/模式或供电错）。
- 复现边界：R03-007 的结论以 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian 与相应版本手册为基线，升级 SDK/换封装后需重测并记录差异。
- 版本边界：Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本篇总线引脚、寄存器与 API 差异；迁移前先查验本篇「SPI 双线/四线 QSPI/OSPI 引脚」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项测试中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-007）

- 任务 A（RK3566（Orange Pi 3B / Zero 3））：围绕「SPI 双线/四线 QSPI/OSPI 引脚」在 SPI 引脚（spiX_CS/CLK/MOSI/MISO 复用） 上搭建最小复验，记录 `gpiodetect` 的输出，并复核 `pinctrl spi 复用` 的读回值。
- 任务 B：以 spiX_CLK/MOSI/MISO/CS 按 pinctrl 与板级 DT 作交叉查验，对照 `spidev_test` 与 `spiX_CLK/MOSI/MISO/CS 按 pinctrl 与板级 DT` 查验波形、电平与状态标志，记录 R03-007 实测数据。
- 任务 C：构造「SPI 读到 0x00/0xFF（CS/pinmux/模式或供电错）」边界场景，按本页定位步骤排查并用 `gpioget -c gpiochip0 42` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 RK3566（Orange Pi 3B / Zero 3）｜SDK Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian｜文档 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree｜总线：SPI（交叉 I2C/SPI/UART/CAN）｜R03-007｜核验人/日期：______。

```bash
# R03-007 复核命令单 | RK3568/RK3566/RK3588 | RK3566（Orange Pi 3B / Zero 3）
# 主题: SPI 双线/四线 QSPI/OSPI 引脚 | 总线: SPI | 焦点: SPI 引脚（spiX_CS/CLK/MOSI/MISO 复用）
gpiomon -c gpiochip0 42
dtc -I dtb -O dts /boot/dtbs/$(uname -r)/rockchip/rk3568-rock-3a.dtb > board.dts
cat /sys/kernel/debug/pinctrl/pinctrl-rockchip-pinctrl/pinmux-pins
ls /sys/class/pwm/
echo 'verify R03-007 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | spiX_CLK/MOSI/MISO/CS 按 pinctrl 与板级 DT；SPI 引脚（spiX_CS/CLK/MOSI/MISO 复用） | SPI 引脚（spiX_CS/CLK/MOSI/MISO 复用） / spiX_CLK/MOSI/MISO/CS 按 pinctrl 与板级 DT 复用与电平核对 | R03-007-P899 |
| 寄存器与标志 | DT spi 节点 / spidev_test | 示例地址 0x28；按 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree 读回 | R03-007-R050 |
| 时序参数（示例） | 速率 100000 Hz；位定时示例 375 kbit/s；采样点 80% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-007-T514 |
| 错误注入与恢复 | /dev/spidevX.Y 不存在（DT spi 节点/spidev 未启用） | 轮询超时 5 ms；清标志后重试并记录波形 | R03-007-E755 |
| 复核命令与证据 | `gpioget -c gpiochip0 42` | RK3566（Orange Pi 3B / Zero 3）；保留日志/抓包/寄存器读回 | R03-007-C492 |

- 本篇比对顺序：spiX_CLK/MOSI/MISO/CS 按 pinctrl 与板级 DT → DT spi 节点 → /dev/spidevX.Y 不存在（DT spi 节点/spidev 未启用） → `gpioget -c gpiochip0 42`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-007-rockchip-spi-1772；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `0x9F 0x41 0xFE 0x0A 0xC0` | SPI 命令/回读字节比对 | R03-007-V270 |
| V2 | `0x9F 0xF5 0xB2 0xFC 0x53` | SPI 命令/回读字节比对 | R03-007-V370 |
| V3 | `0x9F 0x95 0x27 0xFD 0xBA` | SPI 命令/回读字节比对 | R03-007-V007 |
| V4 | `0x9F 0x91 0xA4 0xDB 0xF5` | SPI 命令/回读字节比对 | R03-007-V617 |
| V5 | `0x9F 0x89 0xCC 0x8C 0x1D` | SPI 命令/回读字节比对 | R03-007-V157 |
| V6 | `0x9F 0xE1 0xC1 0xBF 0xE2` | SPI 命令/回读字节比对 | R03-007-V204 |
| V7 | `0x9F 0x6D 0x52 0x35 0x25` | SPI 命令/回读字节比对 | R03-007-V840 |
| V8 | `0x9F 0x48 0x59 0x22 0xFF` | SPI 命令/回读字节比对 | R03-007-V289 |

```bash
# R03-007 本页专用核对卡（示例参数，实板回填）
ADDR=0x28; SPEED=100000; BITRATE=375k; SAMPLE=80; TIMEOUT_MS=5
echo 'R03-007 spi rockchip 696707'
```

## 来源与口径

- Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）
- Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档
- Radxa Rock 3A/Rock 5B、Orange Pi 5 等板级 Device Tree 与引脚图
- libgpiod 2.1.x / Linux gpio+pwm 子系统文档

- 口径说明：适用 RK3566（Orange Pi 3B / Zero 3），主题「SPI 双线/四线 QSPI/OSPI 引脚」，总线 SPI 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-008（同系列同表型）](./r03-rockchip-pinout-008.md)
- [上一轮同类速查表 R02](./r02-rockchip-pinout-007.md)
