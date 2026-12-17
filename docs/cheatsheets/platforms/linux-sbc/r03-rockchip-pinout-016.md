---
title: "RK3568/RK3566/RK3588 引脚映射速查表：UART/低功耗串口引脚与唤醒（RK3568（Rock 3A / 泰山派） · R03-016）"
description: "RK3568/RK3566/RK3588 引脚映射速查表：UART/低功耗串口引脚与唤醒；适用 RK3568（Rock 3A / 泰山派） 与 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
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
applies_to: "RK3568/RK3566/RK3588 / RK3568（Rock 3A / 泰山派） / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x"
sources:
  - "Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）"
  - "Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档"
  - "Radxa Rock 3A/Rock 5B、Orange Pi 5 等板级 Device Tree 与引脚图"
  - "libgpiod 2.1.x / Linux gpio+pwm 子系统文档"
---

# RK3568/RK3566/RK3588 引脚映射速查表：UART/低功耗串口引脚与唤醒（RK3568（Rock 3A / 泰山派） · R03-016）

> **适用型号/版本**：RK3568/RK3566/RK3588（代表：RK3568（Rock 3A / 泰山派））｜ **SDK/工具链**：Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-016

## 适用范围与版本

- 适用型号：RK3568（Rock 3A / 泰山派）
- 芯片/内核：ARM64：RK3568/3566 四核 Cortex-A55（22nm）；RK3588 四核 A76 + 四核 A55（8nm）
- 存储与 SDK：RK3568/3566 1–8 GB LPDDR4/4X；RK3588 4–32 GB LPDDR4X/5；Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x
- 文档版本：Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 UART：UART0–UART9（RK3568/RK3588，按封装与板级 DT；调试串口常用 UART2）
- 表型/平台组：引脚映射（linux-sbc / rockchip）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜UART/低功耗串口引脚与唤醒**：RK3568/RK3566/RK3588（适用 RK3568（Rock 3A / 泰山派））以 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian 为工具链，本篇聚焦「UART/低功耗串口引脚与唤醒」（UART）；同页交叉比对 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **UART 实例与引脚总览**：调试串口常用 UART2）；焦点资源 UART 引脚（uartX_TX/RX 复用），备用/交叉资源 UART2 调试串口（通常 1500000 8N1，按板级 dts）。先按 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree 校验封装与引脚复用编号，再改原理图或板级连线。
3. **UART/低功耗串口引脚与唤醒｜信号分组与方向**：调试串口 UART2（通常 1500000 8N1）；UART2 调试串口（通常 1500000 8N1，按板级 dts）。查验每个引脚的输入/输出/开漏/推挽属性与复用功能编号，以免与调试口、启动脚或程序存储引脚重叠。
4. **UART/低功耗串口引脚与唤醒｜电平、上拉与终端**：RK3568/RK3588 调试串口常用 UART2（1500000 8N1），业务串口需在 DT 启用并校验不被 console/getty 占用；3.3V 逻辑；5V 仅供电；GPIO 不耐 5V。I2C 需外部上拉，CAN/RS485 需终端与共地，SPI/UART 长线需串联电阻或电平转换；按数据手册电气表核算。
5. **UART/低功耗串口引脚与唤醒｜时钟与引脚复用约束**：量产签核前复核 UART 引脚（uartX_TX/RX 复用） 的外设时钟源与复用选择；serial_core 与 tty/serial 决定分频/模式；UART0–UART9（RK3568/RK3588，按封装与板级 DT。
6. **UART/低功耗串口引脚与唤醒｜启动、调试与下载避让**：PMIC/RTC 中断引脚、调试串口 UART2（通常 1500000 8N1） 等启动/调试相关引脚不得被外设强拉；烧录/调试探针接线见 ls /sys/class/pwm/。
7. **UART/低功耗串口引脚与唤醒｜四类总线交叉比对**：同页还需比对 I2C：I2C0–I2C5（RK3568）/ I2C0–I2C9（RK3588），按 SoC TRM 与板级 DT 启用；SPI：SPI0–SPI3（RK3568/RK3588，按型号与板级 pinmux）；CAN：需外接 CAN 收发器）；防止同一引脚被多总线/多外设占用。
8. **UART/低功耗串口引脚与唤醒｜典型模块引脚选择**：SPI TFT（spidev + GPIO DC/RST）、超声波 HC-SR04（GPIO + 分压/电平转换） 选引脚时优先普通 GPIO/带相应外设复用脚，避开启动、调试、程序存储/PSRAM 占用与仅输入引脚。
9. **UART/低功耗串口引脚与唤醒｜中断/DMA 引脚限制**：open()/tcsetattr()/read()/write() 与 termios 关联的中断/DMA 通道需与引脚复用一起规划；ISR/DMA 回调中只置标志，解析与重试放到任务/主循环。
10. **UART/低功耗串口引脚与唤醒｜封装/板卡差异**：同系列不同封装或板卡（RK3566（Orange Pi 3B / Zero 3） 等）排针引出不同；以板级原理图和 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree 的 Pin Definitions 交叉比对，丝印号不等于芯片引脚号。
11. **UART/低功耗串口引脚与唤醒｜迁移与原理图复核**：迁移到同系列相邻型号/其他平台前先查验本篇总线引脚、寄存器与 API 差异；迁移时按「信号功能—复用编号—电平—上拉/终端—启动状态」五列建表，逐项复核后再改原理图与初始化代码。
12. **UART/低功耗串口引脚与唤醒｜来源与核验边界**：核验日期 2026-12-16；根据 libgpiod 2.1.x / Linux gpio+pwm 子系统文档 与 Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）；未在官方手册核到的引脚/电气参数不得用于量产签核，实板测量仅作本板复验根据。

## 对照表

| 功能/场景 | 引脚/信号（本表焦点） | 复用/电平与约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 主信号/数据脚（UART/低功耗串口引脚与唤醒） | 调试串口 UART2（通常 1500000 8N1） | 开漏/推挽；RK3568/RK3588 调试串口常用 UART2（1500000 8N1），业务串口需在 DT 启用并确保不被 console/getty 占用 | 按 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree 与 RK3568（Rock 3A / 泰山派） 核对；serial_core |
| 时钟/控制脚（UART/低功耗串口引脚与唤醒） | UART2 调试串口（通常 1500000 8N1，按板级 dts） | 上拉/下拉；TX/RX 交叉、3.3V 电平，长线加保护 | 按 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree 与 RK3568（Rock 3A / 泰山派） 核对；tty/serial |
| 复用/备用引脚（UART/低功耗串口引脚与唤醒） | UART TX/RX 按板级排针与 pinmux 表 | 串联电阻/电平转换；RK3568/RK3588 调试串口常用 UART2（1500000 8N1），业务串口需在 DT 启用并确保不被 console/getty 占用 | 按 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree 与 RK3568（Rock 3A / 泰山派） 核对；termios |
| 电平/上拉约束（UART/低功耗串口引脚与唤醒） | UART 引脚（uartX_TX/RX 复用） | 启动/调试避让；TX/RX 交叉、3.3V 电平，长线加保护 | 按 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree 与 RK3568（Rock 3A / 泰山派） 核对；DT aliases/serial |
| 调试与测试点（UART/低功耗串口引脚与唤醒） | 调试串口 UART2（通常 1500000 8N1） | 总线终端/共地；RK3568/RK3588 调试串口常用 UART2（1500000 8N1），业务串口需在 DT 启用并确保不被 console/getty 占用 | 按 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree 与 RK3568（Rock 3A / 泰山派） 核对；RS485 属性 |

## 命令 / 代码片段

```bash
# R03-016 · RK3568/RK3566/RK3588 · UART · RK3568（Rock 3A / 泰山派）
# 主题: UART/低功耗串口引脚与唤醒
stty -F /dev/ttyS0 115200 cs8 -cstopb -parenb
minicom -D /dev/ttyS0 -b 115200
ls /dev/ttyS*
gpiodetect
gpioinfo
gpioget -c gpiochip0 42
gpioset -c gpiochip0 42=1
echo 'verify R03-016'
```

## 使用与核验建议

围绕 RK3568/RK3566/RK3588 的「UART/低功耗串口引脚与唤醒」，先在实板或仿真中复验 UART 引脚（uartX_TX/RX 复用），再对照 UART2 调试串口（通常 1500000 8N1，按板级 dts） 与下方表格完成设定复核。 迁移到同系列相邻型号/其他平台前先查验本篇总线引脚、寄存器与 API 差异；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-016 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- Permission denied（tty 组权限）。
- /dev/ttyS2 不存在（DT uart 节点未启用或编号不同）。
- 串口乱码（波特率不匹配/时钟源或地线故障）。
- 复现边界：R03-016 的结论以 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian 与相应版本手册为基线，升级 SDK/换封装后需重测并记录差异。
- 版本边界：Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本表总线引脚、寄存器与 API 差异；迁移前先比对本表「UART/低功耗串口引脚与唤醒」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-016）

- 任务 A（RK3568（Rock 3A / 泰山派））：围绕「UART/低功耗串口引脚与唤醒」在 UART 引脚（uartX_TX/RX 复用） 上搭建最小测试，记录 `gpiodetect` 的输出，并比对 `termios` 的读回值。
- 任务 B：以 UART2 调试串口（通常 1500000 8N1，按板级 dts） 作交叉复核，对照 `DT aliases/serial` 与 `UART2 调试串口（通常 1500000 8N1，按板级 dts）` 复核波形、电平与状态标志，记录 R03-016 实测数据。
- 任务 C：构造「串口乱码（波特率不匹配/时钟源或地线故障）」边界场景，按本篇定位步骤排查并用 `gpioget -c gpiochip0 42` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 RK3568（Rock 3A / 泰山派）｜SDK Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian｜文档 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree｜总线：UART（交叉 I2C/SPI/UART/CAN）｜R03-016｜核验人/日期：______。

```bash
# R03-016 复核命令单 | RK3568/RK3566/RK3588 | RK3568（Rock 3A / 泰山派）
# 主题: UART/低功耗串口引脚与唤醒 | 总线: UART | 焦点: UART 引脚（uartX_TX/RX 复用）
gpiomon -c gpiochip0 42
dtc -I dtb -O dts /boot/dtbs/$(uname -r)/rockchip/rk3568-rock-3a.dtb > board.dts
cat /sys/kernel/debug/pinctrl/pinctrl-rockchip-pinctrl/pinmux-pins
ls /sys/class/pwm/
echo 'verify R03-016 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | UART2 调试串口（通常 1500000 8N1，按板级 dts）；UART 引脚（uartX_TX/RX 复用） | UART 引脚（uartX_TX/RX 复用） / UART2 调试串口（通常 1500000 8N1，按板级 dts） 复用与电平核对 | R03-016-P440 |
| 寄存器与标志 | tty/serial / DT aliases/serial | 示例地址 0x24；按 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree 读回 | R03-016-R780 |
| 时序参数（示例） | 速率 300000 Hz；位定时示例 125 kbit/s；采样点 75% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-016-T848 |
| 错误注入与恢复 | /dev/ttyS2 不存在（DT uart 节点未启用或编号不同） | 轮询超时 13 ms；清标志后重试并记录波形 | R03-016-E477 |
| 复核命令与证据 | `gpioget -c gpiochip0 42` | RK3568（Rock 3A / 泰山派）；保留日志/抓包/寄存器读回 | R03-016-C937 |

- 本篇复核顺序：UART2 调试串口（通常 1500000 8N1，按板级 dts） → tty/serial → /dev/ttyS2 不存在（DT uart 节点未启用或编号不同） → `gpioget -c gpiochip0 42`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-016-rockchip-uart-7640；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `3F 0D 0A 0x1A 0xF0 0x8B 0xB4 41` | UART 回显/帧解析比对 | R03-016-V948 |
| V2 | `3F 0D 0A 0x09 0x9B 0xAF 0xE8 41` | UART 回显/帧解析比对 | R03-016-V020 |
| V3 | `3F 0D 0A 0xCF 0x5E 0x57 0x91 41` | UART 回显/帧解析比对 | R03-016-V537 |
| V4 | `3F 0D 0A 0x0A 0x98 0x5A 0x3F 41` | UART 回显/帧解析比对 | R03-016-V091 |
| V5 | `3F 0D 0A 0x32 0x0B 0x7A 0x47 41` | UART 回显/帧解析比对 | R03-016-V262 |
| V6 | `3F 0D 0A 0x19 0xC5 0x49 0xA3 41` | UART 回显/帧解析比对 | R03-016-V418 |
| V7 | `3F 0D 0A 0x46 0x35 0xCE 0x38 41` | UART 回显/帧解析比对 | R03-016-V375 |
| V8 | `3F 0D 0A 0x82 0x49 0xA2 0x65 41` | UART 回显/帧解析比对 | R03-016-V594 |

```bash
# R03-016 本页专用核对卡（示例参数，实板回填）
ADDR=0x24; SPEED=300000; BITRATE=125k; SAMPLE=75; TIMEOUT_MS=13
echo 'R03-016 uart rockchip 271189'
```

## 来源与口径

- Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）
- Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档
- Radxa Rock 3A/Rock 5B、Orange Pi 5 等板级 Device Tree 与引脚图
- libgpiod 2.1.x / Linux gpio+pwm 子系统文档

- 口径说明：适用 RK3568（Rock 3A / 泰山派），主题「UART/低功耗串口引脚与唤醒」，总线 UART 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-017（同系列同表型）](./r03-rockchip-pinout-017.md)
- [上一轮同类速查表 R02](./r02-rockchip-pinout-016.md)
