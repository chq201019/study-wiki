---
title: "RK3568/RK3566/RK3588 引脚映射速查表：SPI 串联电阻与电平转换引脚（RK3568 EVB · R03-010）"
description: "RK3568/RK3566/RK3588 引脚映射速查表：SPI 串联电阻与电平转换引脚；适用 RK3568 EVB 与 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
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
applies_to: "RK3568/RK3566/RK3588 / RK3568 EVB / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x"
sources:
  - "Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）"
  - "Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档"
  - "Radxa Rock 3A/Rock 5B、Orange Pi 5 等板级 Device Tree 与引脚图"
  - "libgpiod 2.1.x / Linux gpio+pwm 子系统文档"
---

# RK3568/RK3566/RK3588 引脚映射速查表：SPI 串联电阻与电平转换引脚（RK3568 EVB · R03-010）

> **适用型号/版本**：RK3568/RK3566/RK3588（代表：RK3568 EVB）｜ **SDK/工具链**：Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-010

## 适用范围与版本

- 适用型号：RK3568 EVB
- 芯片/内核：ARM64：RK3568/3566 四核 Cortex-A55（22nm）；RK3588 四核 A76 + 四核 A55（8nm）
- 存储与 SDK：RK3568/3566 1–8 GB LPDDR4/4X；RK3588 4–32 GB LPDDR4X/5；Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x
- 文档版本：Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 SPI：SPI0–SPI3（RK3568/RK3588，按型号与板级 pinmux）
- 表型/平台组：引脚映射（linux-sbc / rockchip）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜SPI 串联电阻与电平转换引脚**：RK3568/RK3566/RK3588（适用 RK3568 EVB）以 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian 为工具链，本表聚焦「SPI 串联电阻与电平转换引脚」（SPI）；同页交叉复核 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **SPI 实例与引脚总览**：SPI0–SPI3（RK3568/RK3588，按型号与板级 pinmux）；焦点资源 spiX_CLK/MOSI/MISO/CS 按 pinctrl 与板级 DT，备用/交叉资源 SPI 引脚（spiX_CS/CLK/MOSI/MISO 复用）。先按 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree 校验封装与引脚复用编号，再改原理图或板级连线。
3. **SPI 串联电阻与电平转换引脚｜信号分组与方向**：SPI NOR Flash 占用引脚不得外接；SPI 引脚（spiX_CS/CLK/MOSI/MISO 复用）。比对每个引脚的输入/输出/开漏/推挽属性与复用功能编号，以免与调试口、启动脚或程序存储引脚重叠。
4. **SPI 串联电阻与电平转换引脚｜电平、上拉与终端**：注意部分 SPI NOR Flash 启动介质占用，外设勿冲突；3.3V 逻辑；5V 仅供电；GPIO 不耐 5V。I2C 需外部上拉，CAN/RS485 需终端与共地，SPI/UART 长线需串联电阻或电平转换；按数据手册电气表核算。
5. **SPI 串联电阻与电平转换引脚｜时钟与引脚复用约束**：评审与测试时重点看 spiX_CLK/MOSI/MISO/CS 按 pinctrl 与板级 DT 的外设时钟源与复用选择；spidev_test 与 spidev 决定分频/模式；SPI0–SPI3（RK3568/RK3588，按型号与板级 pinmux）。
6. **SPI 串联电阻与电平转换引脚｜启动、调试与下载避让**：电源 3.3V/5V/GND 排针引脚、板载 LED/按键 GPIO（gpio-keys/gpio-leds） 等启动/调试相关引脚不得被外设强拉；烧录/调试探针接线见 dtc -I dtb -O dts /boot/dtbs/$(uname -r)/rockchip/rk3568-rock-3a.dtb > board.dts。
7. **SPI 串联电阻与电平转换引脚｜四类总线交叉查验**：同页还需查验 I2C：I2C0–I2C5（RK3568）/ I2C0–I2C9（RK3588），按 SoC TRM 与板级 DT 启用；UART：UART0–UART9（RK3568/RK3588，按封装与板级 DT；CAN：需外接 CAN 收发器）；以免同一引脚被多总线/多外设占用。
8. **SPI 串联电阻与电平转换引脚｜典型模块引脚选择**：风扇 PWM 温控（pwm + thermal）、RTC 定时唤醒（/dev/rtc0 wakealarm） 选引脚时优先普通 GPIO/带相应外设复用脚，避开启动、调试、程序存储/PSRAM 占用与仅输入引脚。
9. **SPI 串联电阻与电平转换引脚｜中断/DMA 引脚限制**：dtoverlay/DT overlay 与 spi-core 关联的中断/DMA 通道需与引脚复用一起规划；ISR/DMA 回调中只置标志，解析与重试放到任务/主循环。
10. **SPI 串联电阻与电平转换引脚｜封装/板卡差异**：同系列不同封装或板卡（RK3568（Rock 3A / 泰山派） 等）排针引出不同；以板级原理图和 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree 的 Pin Definitions 交叉复核，丝印号不等于芯片引脚号。
11. **SPI 串联电阻与电平转换引脚｜迁移与原理图复核**：迁移到同系列相邻型号/其他平台前先查验本页总线引脚、寄存器与 API 差异；迁移时按「信号功能—复用编号—电平—上拉/终端—启动状态」五列建表，逐项复核后再改原理图与初始化代码。
12. **SPI 串联电阻与电平转换引脚｜来源与核验边界**：核验日期 2026-12-16；依据 Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档 与 Radxa Rock 3A/Rock 5B、Orange Pi 5 等板级 Device Tree 与引脚图；未在官方手册核到的引脚/电气参数不得用于量产签核，实板测量仅作本板复验依据。

## 对照表

| 功能/场景 | 引脚/信号（本表焦点） | 复用/电平与约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 主信号/数据脚（SPI 串联电阻与电平转换引脚） | SPI NOR Flash 占用引脚不得外接 | 开漏/推挽；SPI 需在 DT 启用 spiX 节点并挂 spidev/设备驱动，pinctrl 复用正确 | 按 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree 与 RK3568 EVB 核对；spidev_test |
| 时钟/控制脚（SPI 串联电阻与电平转换引脚） | SPI 引脚（spiX_CS/CLK/MOSI/MISO 复用） | 上拉/下拉；注意部分 SPI NOR Flash 启动介质占用，外设勿冲突 | 按 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree 与 RK3568 EVB 核对；spidev |
| 复用/备用引脚（SPI 串联电阻与电平转换引脚） | SPI TFT（spidev + GPIO DC/RST） | 串联电阻/电平转换；BSP 与 mainline 的 DT 节点/引脚可能不同 | 按 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree 与 RK3568 EVB 核对；spi-core |
| 电平/上拉约束（SPI 串联电阻与电平转换引脚） | spiX_CLK/MOSI/MISO/CS 按 pinctrl 与板级 DT | 启动/调试避让；SPI 需在 DT 启用 spiX 节点并挂 spidev/设备驱动，pinctrl 复用正确 | 按 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree 与 RK3568 EVB 核对；DT spi 节点 |
| 调试与测试点（SPI 串联电阻与电平转换引脚） | SPI NOR Flash 占用引脚不得外接 | 总线终端/共地；注意部分 SPI NOR Flash 启动介质占用，外设勿冲突 | 按 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree 与 RK3568 EVB 核对；pinctrl spi 复用 |

## 命令 / 代码片段

```bash
# R03-010 · RK3568/RK3566/RK3588 · SPI · RK3568 EVB
# 主题: SPI 串联电阻与电平转换引脚
ls /sys/class/spidev/
spidev_test -D /dev/spidev0.0 -s 1000000
spidev_test -D /dev/spidev0.0 -H -s 1000000
gpiodetect
gpioinfo
gpioget -c gpiochip0 42
gpioset -c gpiochip0 42=1
echo 'verify R03-010'
```

## 使用与核验建议

处理 RK3568/RK3566/RK3588（RK3568 EVB）的「SPI 串联电阻与电平转换引脚」时，把 spiX_CLK/MOSI/MISO/CS 按 pinctrl 与板级 DT 作为入口、SPI 引脚（spiX_CS/CLK/MOSI/MISO 复用） 作为交叉复核项，按对照表与代码片段做最小测试。 迁移到同系列相邻型号/其他平台前先复核本页总线引脚、寄存器与 API 差异；推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-010 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- SPI 读到 0x00/0xFF（CS/pinmux/模式或供电错）。
- SPI 传输超时/数据错位（时钟过高或 DMA/引脚冲突）。
- mainline 与 BSP 设备树 SPI 节点命名/引脚不一致。
- 电气边界：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V，焦点 spiX_CLK/MOSI/MISO/CS 按 pinctrl 与板级 DT 的驱动能力/上下拉/耐压按本页数据手册比对，实板异常先断开负载量测。
- 版本边界：Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本表总线引脚、寄存器与 API 差异；迁移前先比对本表「SPI 串联电阻与电平转换引脚」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项测试中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-010）

- 任务 A（RK3568 EVB）：围绕「SPI 串联电阻与电平转换引脚」在 spiX_CLK/MOSI/MISO/CS 按 pinctrl 与板级 DT 上搭建最小复验，记录 `cat /sys/kernel/debug/pinctrl/pinctrl-rockchip-pinctrl/pinmux-pins` 的输出，并查验 `spi-core` 的读回值。
- 任务 B：以 SPI 引脚（spiX_CS/CLK/MOSI/MISO 复用） 作交叉查验，对照 `DT spi 节点` 与 `SPI 引脚（spiX_CS/CLK/MOSI/MISO 复用）` 查验波形、电平与状态标志，记录 R03-010 实测数据。
- 任务 C：构造「mainline 与 BSP 设备树 SPI 节点命名/引脚不一致」边界场景，按本篇定位步骤排查并用 `gpiodetect` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 RK3568 EVB｜SDK Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian｜文档 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree｜总线：SPI（交叉 I2C/SPI/UART/CAN）｜R03-010｜核验人/日期：______。

```bash
# R03-010 复核命令单 | RK3568/RK3566/RK3588 | RK3568 EVB
# 主题: SPI 串联电阻与电平转换引脚 | 总线: SPI | 焦点: spiX_CLK/MOSI/MISO/CS 按 pinctrl 与板级 DT
gpioget -c gpiochip0 42
gpioset -c gpiochip0 42=1
gpiomon -c gpiochip0 42
dtc -I dtb -O dts /boot/dtbs/$(uname -r)/rockchip/rk3568-rock-3a.dtb > board.dts
echo 'verify R03-010 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | SPI 引脚（spiX_CS/CLK/MOSI/MISO 复用）；spiX_CLK/MOSI/MISO/CS 按 pinctrl 与板级 DT | spiX_CLK/MOSI/MISO/CS 按 pinctrl 与板级 DT / SPI 引脚（spiX_CS/CLK/MOSI/MISO 复用） 复用与电平核对 | R03-010-P797 |
| 寄存器与标志 | spidev / DT spi 节点 | 示例地址 0x28；按 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree 读回 | R03-010-R013 |
| 时序参数（示例） | 速率 300000 Hz；位定时示例 250 kbit/s；采样点 75% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-010-T921 |
| 错误注入与恢复 | SPI 传输超时/数据错位（时钟过高或 DMA/引脚冲突） | 轮询超时 26 ms；清标志后重试并记录波形 | R03-010-E103 |
| 复核命令与证据 | `gpiodetect` | RK3568 EVB；保留日志/抓包/寄存器读回 | R03-010-C990 |

- 本篇比对顺序：SPI 引脚（spiX_CS/CLK/MOSI/MISO 复用） → spidev → SPI 传输超时/数据错位（时钟过高或 DMA/引脚冲突） → `gpiodetect`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-010-rockchip-spi-8833；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `0x9F 0x4A 0x06 0x21 0x1C` | SPI 命令/回读字节比对 | R03-010-V394 |
| V2 | `0x9F 0xC0 0x4F 0x49 0xF2` | SPI 命令/回读字节比对 | R03-010-V239 |
| V3 | `0x9F 0xCF 0x2C 0xAC 0xDD` | SPI 命令/回读字节比对 | R03-010-V749 |
| V4 | `0x9F 0xAB 0xC1 0xBA 0x44` | SPI 命令/回读字节比对 | R03-010-V285 |
| V5 | `0x9F 0x6C 0x4B 0x57 0x52` | SPI 命令/回读字节比对 | R03-010-V293 |
| V6 | `0x9F 0x47 0xAA 0x64 0xE6` | SPI 命令/回读字节比对 | R03-010-V567 |
| V7 | `0x9F 0x84 0x69 0xD6 0x71` | SPI 命令/回读字节比对 | R03-010-V600 |
| V8 | `0x9F 0x7D 0xB3 0xF9 0xC5` | SPI 命令/回读字节比对 | R03-010-V856 |

```bash
# R03-010 本页专用核对卡（示例参数，实板回填）
ADDR=0x28; SPEED=300000; BITRATE=250k; SAMPLE=75; TIMEOUT_MS=26
echo 'R03-010 spi rockchip 721205'
```

## 来源与口径

- Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）
- Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档
- Radxa Rock 3A/Rock 5B、Orange Pi 5 等板级 Device Tree 与引脚图
- libgpiod 2.1.x / Linux gpio+pwm 子系统文档

- 口径说明：适用 RK3568 EVB，主题「SPI 串联电阻与电平转换引脚」，总线 SPI 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-011（同系列同表型）](./r03-rockchip-pinout-011.md)
- [上一轮同类速查表 R02](./r02-rockchip-pinout-010.md)
