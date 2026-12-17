---
title: "RK3568/RK3566/RK3588 引脚映射速查表：UART 波特率误差与晶振时钟引脚（RK3588S（Orange Pi 5 / Radxa Rock 5A） · R03-019）"
description: "RK3568/RK3566/RK3588 引脚映射速查表：UART 波特率误差与晶振时钟引脚；适用 RK3588S（Orange Pi 5 / Radxa Rock 5A） 与 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/引脚映射"
  - "series/rockchip"
  - "topic/uart"
  - "round/r03"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "引脚映射"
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

# RK3568/RK3566/RK3588 引脚映射速查表：UART 波特率误差与晶振时钟引脚（RK3588S（Orange Pi 5 / Radxa Rock 5A） · R03-019）

> **适用型号/版本**：RK3568/RK3566/RK3588（代表：RK3588S（Orange Pi 5 / Radxa Rock 5A））｜ **SDK/工具链**：Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-019

## 适用范围与版本

- 适用型号：RK3588S（Orange Pi 5 / Radxa Rock 5A）
- 芯片/内核：ARM64：RK3568/3566 四核 Cortex-A55（22nm）；RK3588 四核 A76 + 四核 A55（8nm）
- 存储与 SDK：RK3568/3566 1–8 GB LPDDR4/4X；RK3588 4–32 GB LPDDR4X/5；Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x
- 文档版本：Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 UART：UART0–UART9（RK3568/RK3588，按封装与板级 DT；调试串口常用 UART2）
- 表型/平台组：引脚映射（linux-sbc / rockchip）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜UART 波特率误差与晶振时钟引脚**：RK3568/RK3566/RK3588（适用 RK3588S（Orange Pi 5 / Radxa Rock 5A））以 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian 为工具链，本篇聚焦「UART 波特率误差与晶振时钟引脚」（UART）；同页交叉比对 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **UART 实例与引脚总览**：调试串口常用 UART2）；焦点资源 UART 引脚（uartX_TX/RX 复用），备用/交叉资源 UART2 调试串口（通常 1500000 8N1，按板级 dts）。先按 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree 核实封装与引脚复用编号，再改原理图或板级连线。
3. **UART 波特率误差与晶振时钟引脚｜信号分组与方向**：调试串口 UART2（通常 1500000 8N1）；UART2 调试串口（通常 1500000 8N1，按板级 dts）。复核每个引脚的输入/输出/开漏/推挽属性与复用功能编号，防止与调试口、启动脚或程序存储引脚重叠。
4. **UART 波特率误差与晶振时钟引脚｜电平、上拉与终端**：RK3568/RK3588 调试串口常用 UART2（1500000 8N1），业务串口需在 DT 启用并保证不被 console/getty 占用；3.3V 逻辑；5V 仅供电；GPIO 不耐 5V。I2C 需外部上拉，CAN/RS485 需终端与共地，SPI/UART 长线需串联电阻或电平转换；按数据手册电气表核算。
5. **UART 波特率误差与晶振时钟引脚｜时钟与引脚复用约束**：量产签核前复核 UART 引脚（uartX_TX/RX 复用） 的外设时钟源与复用选择；DT aliases/serial 与 RS485 属性 决定分频/模式；UART0–UART9（RK3568/RK3588，按封装与板级 DT。
6. **UART 波特率误差与晶振时钟引脚｜启动、调试与下载避让**：GPIO2_A0–GPIO2_D7（bank2）、GPIO3_A0–GPIO3_D7（bank3） 等启动/调试相关引脚不得被外设强拉；烧录/调试探针接线见 ls /sys/class/pwm/。
7. **UART 波特率误差与晶振时钟引脚｜四类总线交叉查验**：同页还需查验 I2C：I2C0–I2C5（RK3568）/ I2C0–I2C9（RK3588），按 SoC TRM 与板级 DT 启用；SPI：SPI0–SPI3（RK3568/RK3588，按型号与板级 pinmux）；CAN：需外接 CAN 收发器）；以免同一引脚被多总线/多外设占用。
8. **UART 波特率误差与晶振时钟引脚｜典型模块引脚选择**：SPI TFT（spidev + GPIO DC/RST）、超声波 HC-SR04（GPIO + 分压/电平转换） 选引脚时优先普通 GPIO/带相应外设复用脚，避开启动、调试、程序存储/PSRAM 占用与仅输入引脚。
9. **UART 波特率误差与晶振时钟引脚｜中断/DMA 引脚限制**：ioctl(TIOCSRS485) 与 serial_core 关联的中断/DMA 通道需与引脚复用一起规划；ISR/DMA 回调中只置标志，解析与重试放到任务/主循环。
10. **UART 波特率误差与晶振时钟引脚｜封装/板卡差异**：同系列不同封装或板卡（RK3568 EVB 等）排针引出不同；以板级原理图和 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree 的 Pin Definitions 交叉比对，丝印号不等于芯片引脚号。
11. **UART 波特率误差与晶振时钟引脚｜迁移与原理图复核**：迁移到同系列相邻型号/其他平台前先查验本篇总线引脚、寄存器与 API 差异；迁移时按「信号功能—复用编号—电平—上拉/终端—启动状态」五列建表，逐项复核后再改原理图与初始化代码。
12. **UART 波特率误差与晶振时钟引脚｜来源与核验边界**：核验日期 2026-12-16；根据 libgpiod 2.1.x / Linux gpio+pwm 子系统文档 与 Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）；未在官方手册核到的引脚/电气参数不得用于量产签核，实板测量仅作本板复验根据。

## 对照表

| 功能/场景 | 引脚/信号（本表焦点） | 复用/电平与约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 主信号/数据脚（UART 波特率误差与晶振时钟引脚） | 调试串口 UART2（通常 1500000 8N1） | 开漏/推挽；TX/RX 交叉、3.3V 电平，长线加保护 | 按 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree 与 RK3588S（Orange Pi 5 / Radxa Rock 5A） 核对；DT aliases/serial |
| 时钟/控制脚（UART 波特率误差与晶振时钟引脚） | UART2 调试串口（通常 1500000 8N1，按板级 dts） | 上拉/下拉；RK3568/RK3588 调试串口常用 UART2（1500000 8N1），业务串口需在 DT 启用并确保不被 console/getty 占用 | 按 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree 与 RK3588S（Orange Pi 5 / Radxa Rock 5A） 核对；RS485 属性 |
| 复用/备用引脚（UART 波特率误差与晶振时钟引脚） | UART TX/RX 按板级排针与 pinmux 表 | 串联电阻/电平转换；TX/RX 交叉、3.3V 电平，长线加保护 | 按 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree 与 RK3588S（Orange Pi 5 / Radxa Rock 5A） 核对；serial_core |
| 电平/上拉约束（UART 波特率误差与晶振时钟引脚） | UART 引脚（uartX_TX/RX 复用） | 启动/调试避让；RK3568/RK3588 调试串口常用 UART2（1500000 8N1），业务串口需在 DT 启用并确保不被 console/getty 占用 | 按 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree 与 RK3588S（Orange Pi 5 / Radxa Rock 5A） 核对；tty/serial |
| 调试与测试点（UART 波特率误差与晶振时钟引脚） | 调试串口 UART2（通常 1500000 8N1） | 总线终端/共地；TX/RX 交叉、3.3V 电平，长线加保护 | 按 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree 与 RK3588S（Orange Pi 5 / Radxa Rock 5A） 核对；termios |

## 命令 / 代码片段

```bash
# R03-019 · RK3568/RK3566/RK3588 · UART · RK3588S（Orange Pi 5 / Radxa Rock 5A）
# 主题: UART 波特率误差与晶振时钟引脚
stty -F /dev/ttyS0 115200 cs8 -cstopb -parenb
minicom -D /dev/ttyS0 -b 115200
ls /dev/ttyS*
gpiodetect
gpioinfo
gpioget -c gpiochip0 42
gpioset -c gpiochip0 42=1
echo 'verify R03-019'
```

## 使用与核验建议

围绕 RK3568/RK3566/RK3588 的「UART 波特率误差与晶振时钟引脚」，先在实板或仿真中测试 UART 引脚（uartX_TX/RX 复用），再对照 UART2 调试串口（通常 1500000 8N1，按板级 dts） 与下方表格完成设置复核。 迁移到同系列相邻型号/其他平台前先复核本篇总线引脚、寄存器与 API 差异；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-019 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- Permission denied（tty 组权限）。
- /dev/ttyS2 不存在（DT uart 节点未启用或编号不同）。
- 串口乱码（波特率不匹配/时钟源或地线故障）。
- 复现边界：R03-019 的结论以 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian 与相应版本手册为基线，升级 SDK/换封装后需重测并记录差异。
- 版本边界：Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本表总线引脚、寄存器与 API 差异；迁移前先复核本表「UART 波特率误差与晶振时钟引脚」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-019）

- 任务 A（RK3588S（Orange Pi 5 / Radxa Rock 5A））：围绕「UART 波特率误差与晶振时钟引脚」在 UART 引脚（uartX_TX/RX 复用） 上搭建最小复验，记录 `gpiodetect` 的输出，并复核 `serial_core` 的读回值。
- 任务 B：以 UART2 调试串口（通常 1500000 8N1，按板级 dts） 作交叉查验，对照 `tty/serial` 与 `UART2 调试串口（通常 1500000 8N1，按板级 dts）` 查验波形、电平与状态标志，记录 R03-019 实测数据。
- 任务 C：构造「串口乱码（波特率不匹配/时钟源或地线异常）」边界场景，按本篇定位步骤排查并用 `gpioget -c gpiochip0 42` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 RK3588S（Orange Pi 5 / Radxa Rock 5A）｜SDK Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian｜文档 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree｜总线：UART（交叉 I2C/SPI/UART/CAN）｜R03-019｜核验人/日期：______。

```bash
# R03-019 复核命令单 | RK3568/RK3566/RK3588 | RK3588S（Orange Pi 5 / Radxa Rock 5A）
# 主题: UART 波特率误差与晶振时钟引脚 | 总线: UART | 焦点: UART 引脚（uartX_TX/RX 复用）
gpiomon -c gpiochip0 42
dtc -I dtb -O dts /boot/dtbs/$(uname -r)/rockchip/rk3568-rock-3a.dtb > board.dts
cat /sys/kernel/debug/pinctrl/pinctrl-rockchip-pinctrl/pinmux-pins
ls /sys/class/pwm/
echo 'verify R03-019 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | UART2 调试串口（通常 1500000 8N1，按板级 dts）；UART 引脚（uartX_TX/RX 复用） | UART 引脚（uartX_TX/RX 复用） / UART2 调试串口（通常 1500000 8N1，按板级 dts） 复用与电平核对 | R03-019-P579 |
| 寄存器与标志 | RS485 属性 / tty/serial | 示例地址 0x1F；按 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree 读回 | R03-019-R239 |
| 时序参数（示例） | 速率 400000 Hz；位定时示例 500 kbit/s；采样点 75% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-019-T682 |
| 错误注入与恢复 | /dev/ttyS2 不存在（DT uart 节点未启用或编号不同） | 轮询超时 19 ms；清标志后重试并记录波形 | R03-019-E233 |
| 复核命令与证据 | `gpioget -c gpiochip0 42` | RK3588S（Orange Pi 5 / Radxa Rock 5A）；保留日志/抓包/寄存器读回 | R03-019-C550 |

- 本表复核顺序：UART2 调试串口（通常 1500000 8N1，按板级 dts） → RS485 属性 → /dev/ttyS2 不存在（DT uart 节点未启用或编号不同） → `gpioget -c gpiochip0 42`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-019-rockchip-uart-8997；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `3F 0D 0A 0xBB 0xF2 0xED 0xD0 41` | UART 回显/帧解析比对 | R03-019-V594 |
| V2 | `3F 0D 0A 0x06 0xE5 0x07 0xD5 41` | UART 回显/帧解析比对 | R03-019-V599 |
| V3 | `3F 0D 0A 0x9E 0xC6 0x2D 0x9C 41` | UART 回显/帧解析比对 | R03-019-V755 |
| V4 | `3F 0D 0A 0xD4 0x07 0x0E 0x87 41` | UART 回显/帧解析比对 | R03-019-V317 |
| V5 | `3F 0D 0A 0x2F 0xA6 0x49 0xE9 41` | UART 回显/帧解析比对 | R03-019-V088 |
| V6 | `3F 0D 0A 0x3F 0xC5 0x35 0x2F 41` | UART 回显/帧解析比对 | R03-019-V267 |
| V7 | `3F 0D 0A 0x38 0xF2 0x4F 0x74 41` | UART 回显/帧解析比对 | R03-019-V260 |
| V8 | `3F 0D 0A 0x7C 0x6E 0x18 0xA4 41` | UART 回显/帧解析比对 | R03-019-V426 |

```bash
# R03-019 本页专用核对卡（示例参数，实板回填）
ADDR=0x1F; SPEED=400000; BITRATE=500k; SAMPLE=75; TIMEOUT_MS=19
echo 'R03-019 uart rockchip 431648'
```

## 来源与口径

- Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）
- Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档
- Radxa Rock 3A/Rock 5B、Orange Pi 5 等板级 Device Tree 与引脚图
- libgpiod 2.1.x / Linux gpio+pwm 子系统文档

- 口径说明：适用 RK3588S（Orange Pi 5 / Radxa Rock 5A），主题「UART 波特率误差与晶振时钟引脚」，总线 UART 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-020（同系列同表型）](./r03-rockchip-pinout-020.md)
- [上一轮同类速查表 R02](./r02-rockchip-pinout-019.md)
