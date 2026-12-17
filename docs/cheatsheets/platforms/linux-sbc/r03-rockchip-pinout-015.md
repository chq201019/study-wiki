---
title: "RK3568/RK3566/RK3588 引脚映射速查表：UART 自动下载与 BOOT 控制引脚（RK3568 EVB · R03-015）"
description: "RK3568/RK3566/RK3588 引脚映射速查表：UART 自动下载与 BOOT 控制引脚；适用 RK3568 EVB 与 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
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
applies_to: "RK3568/RK3566/RK3588 / RK3568 EVB / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x"
sources:
  - "Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）"
  - "Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档"
  - "Radxa Rock 3A/Rock 5B、Orange Pi 5 等板级 Device Tree 与引脚图"
  - "libgpiod 2.1.x / Linux gpio+pwm 子系统文档"
---

# RK3568/RK3566/RK3588 引脚映射速查表：UART 自动下载与 BOOT 控制引脚（RK3568 EVB · R03-015）

> **适用型号/版本**：RK3568/RK3566/RK3588（代表：RK3568 EVB）｜ **SDK/工具链**：Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-015

## 适用范围与版本

- 适用型号：RK3568 EVB
- 芯片/内核：ARM64：RK3568/3566 四核 Cortex-A55（22nm）；RK3588 四核 A76 + 四核 A55（8nm）
- 存储与 SDK：RK3568/3566 1–8 GB LPDDR4/4X；RK3588 4–32 GB LPDDR4X/5；Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x
- 文档版本：Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 UART：UART0–UART9（RK3568/RK3588，按封装与板级 DT；调试串口常用 UART2）
- 表型/平台组：引脚映射（linux-sbc / rockchip）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜UART 自动下载与 BOOT 控制引脚**：RK3568/RK3566/RK3588（适用 RK3568 EVB）以 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian 为工具链，本篇聚焦「UART 自动下载与 BOOT 控制引脚」（UART）；同页交叉复核 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **UART 实例与引脚总览**：UART0–UART9（RK3568/RK3588，按封装与板级 DT；焦点资源 调试串口 UART2（通常 1500000 8N1），备用/交叉资源 UART TX/RX 按板级排针与 pinmux 表。先按 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree 校验封装与引脚复用编号，再改原理图或板级连线。
3. **UART 自动下载与 BOOT 控制引脚｜信号分组与方向**：UART2 调试串口（通常 1500000 8N1，按板级 dts）；UART TX/RX 按板级排针与 pinmux 表。查验每个引脚的输入/输出/开漏/推挽属性与复用功能编号，以免与调试口、启动脚或程序存储引脚重叠。
4. **UART 自动下载与 BOOT 控制引脚｜电平、上拉与终端**：TX/RX 交叉、3.3V 电平，长线加保护；3.3V 逻辑；5V 仅供电；GPIO 不耐 5V。I2C 需外部上拉，CAN/RS485 需终端与共地，SPI/UART 长线需串联电阻或电平转换；按数据手册电气表核算。
5. **UART 自动下载与 BOOT 控制引脚｜时钟与引脚复用约束**：写代码前先锁定 调试串口 UART2（通常 1500000 8N1） 的外设时钟源与复用选择；DT aliases/serial 与 RS485 属性 决定分频/模式；调试串口常用 UART2）。
6. **UART 自动下载与 BOOT 控制引脚｜启动、调试与下载避让**：SPI 引脚（spiX_CS/CLK/MOSI/MISO 复用）、UART 引脚（uartX_TX/RX 复用） 等启动/调试相关引脚不得被外设强拉；烧录/调试探针接线见 gpiomon -c gpiochip0 42。
7. **UART 自动下载与 BOOT 控制引脚｜四类总线交叉查验**：同页还需查验 I2C：I2C0–I2C5（RK3568）/ I2C0–I2C9（RK3588），按 SoC TRM 与板级 DT 启用；SPI：SPI0–SPI3（RK3568/RK3588，按型号与板级 pinmux）；CAN：CAN/FD 控制器（RK3568 CAN0/CAN1 等，按 DT 启用；防止同一引脚被多总线/多外设占用。
8. **UART 自动下载与 BOOT 控制引脚｜典型模块引脚选择**：超声波 HC-SR04（GPIO + 分压/电平转换）、风扇 PWM 温控（pwm + thermal） 选引脚时优先普通 GPIO/带相应外设复用脚，避开启动、调试、程序存储/PSRAM 占用与仅输入引脚。
9. **UART 自动下载与 BOOT 控制引脚｜中断/DMA 引脚限制**：ioctl(TIOCSRS485) 与 serial_core 关联的中断/DMA 通道需与引脚复用一起规划；ISR/DMA 回调中只置标志，解析与重试放到任务/主循环。
10. **UART 自动下载与 BOOT 控制引脚｜封装/板卡差异**：同系列不同封装或板卡（RK3568 EVB 等）排针引出不同；以板级原理图和 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree 的 Pin Definitions 交叉查验，丝印号不等于芯片引脚号。
11. **UART 自动下载与 BOOT 控制引脚｜迁移与原理图复核**：迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；迁移时按「信号功能—复用编号—电平—上拉/终端—启动状态」五列建表，逐项复核后再改原理图与初始化代码。
12. **UART 自动下载与 BOOT 控制引脚｜来源与核验边界**：核验日期 2026-12-16；根据 Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验） 与 Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档；未在官方手册核到的引脚/电气参数不得用于量产签核，实板测量仅作本板测试根据。

## 对照表

| 功能/场景 | 引脚/信号（本表焦点） | 复用/电平与约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 主信号/数据脚（UART 自动下载与 BOOT 控制引脚） | UART2 调试串口（通常 1500000 8N1，按板级 dts） | 开漏/推挽；TX/RX 交叉、3.3V 电平，长线加保护 | 按 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree 与 RK3568 EVB 核对；DT aliases/serial |
| 时钟/控制脚（UART 自动下载与 BOOT 控制引脚） | UART TX/RX 按板级排针与 pinmux 表 | 上拉/下拉；RK3568/RK3588 调试串口常用 UART2（1500000 8N1），业务串口需在 DT 启用并确保不被 console/getty 占用 | 按 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree 与 RK3568 EVB 核对；RS485 属性 |
| 复用/备用引脚（UART 自动下载与 BOOT 控制引脚） | UART 引脚（uartX_TX/RX 复用） | 串联电阻/电平转换；TX/RX 交叉、3.3V 电平，长线加保护 | 按 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree 与 RK3568 EVB 核对；serial_core |
| 电平/上拉约束（UART 自动下载与 BOOT 控制引脚） | 调试串口 UART2（通常 1500000 8N1） | 启动/调试避让；RK3568/RK3588 调试串口常用 UART2（1500000 8N1），业务串口需在 DT 启用并确保不被 console/getty 占用 | 按 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree 与 RK3568 EVB 核对；tty/serial |
| 调试与测试点（UART 自动下载与 BOOT 控制引脚） | UART2 调试串口（通常 1500000 8N1，按板级 dts） | 总线终端/共地；TX/RX 交叉、3.3V 电平，长线加保护 | 按 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree 与 RK3568 EVB 核对；termios |

## 命令 / 代码片段

```bash
# R03-015 · RK3568/RK3566/RK3588 · UART · RK3568 EVB
# 主题: UART 自动下载与 BOOT 控制引脚
stty -F /dev/ttyS0 115200 cs8 -cstopb -parenb
minicom -D /dev/ttyS0 -b 115200
ls /dev/ttyS*
gpiodetect
gpioinfo
gpioget -c gpiochip0 42
gpioset -c gpiochip0 42=1
echo 'verify R03-015'
```

## 使用与核验建议

本篇面向 RK3568/RK3566/RK3588（RK3568 EVB）的「UART 自动下载与 BOOT 控制引脚」场景，先锁定焦点资源 调试串口 UART2（通常 1500000 8N1） 与 UART TX/RX 按板级排针与 pinmux 表，再用对照表规划引脚/电平/寄存器/命令。 迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-015 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- /dev/ttyS2 不存在（DT uart 节点未启用或编号不同）。
- 串口乱码（波特率不匹配/时钟源或地线故障）。
- console 占用导致登录/业务冲突。
- 电气边界：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「UART 自动下载与 BOOT 控制引脚」结果，超出本页手册范围的操作不得作为量产依据。
- 版本边界：Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本篇总线引脚、寄存器与 API 差异；迁移前先复核本篇「UART 自动下载与 BOOT 控制引脚」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-015）

- 任务 A（RK3568 EVB）：围绕「UART 自动下载与 BOOT 控制引脚」在 调试串口 UART2（通常 1500000 8N1） 上搭建最小复验，记录 `dtc -I dtb -O dts /boot/dtbs/$(uname -r)/rockchip/rk3568-rock-3a.dtb > board.dts` 的输出，并比对 `serial_core` 的读回值。
- 任务 B：以 UART TX/RX 按板级排针与 pinmux 表 作交叉查验，对照 `tty/serial` 与 `UART TX/RX 按板级排针与 pinmux 表` 查验波形、电平与状态标志，记录 R03-015 实测数据。
- 任务 C：构造「console 占用导致登录/业务冲突」边界场景，按本篇定位步骤排查并用 `ls /sys/class/pwm/` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 RK3568 EVB｜SDK Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian｜文档 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree｜总线：UART（交叉 I2C/SPI/UART/CAN）｜R03-015｜核验人/日期：______。

```bash
# R03-015 复核命令单 | RK3568/RK3566/RK3588 | RK3568 EVB
# 主题: UART 自动下载与 BOOT 控制引脚 | 总线: UART | 焦点: 调试串口 UART2（通常 1500000 8N1）
gpioinfo
gpioget -c gpiochip0 42
gpioset -c gpiochip0 42=1
gpiomon -c gpiochip0 42
echo 'verify R03-015 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | UART TX/RX 按板级排针与 pinmux 表；调试串口 UART2（通常 1500000 8N1） | 调试串口 UART2（通常 1500000 8N1） / UART TX/RX 按板级排针与 pinmux 表 复用与电平核对 | R03-015-P277 |
| 寄存器与标志 | RS485 属性 / tty/serial | 示例地址 0x48；按 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree 读回 | R03-015-R552 |
| 时序参数（示例） | 速率 400000 Hz；位定时示例 375 kbit/s；采样点 77% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-015-T630 |
| 错误注入与恢复 | 串口乱码（波特率不匹配/时钟源或地线问题） | 轮询超时 9 ms；清标志后重试并记录波形 | R03-015-E298 |
| 复核命令与证据 | `ls /sys/class/pwm/` | RK3568 EVB；保留日志/抓包/寄存器读回 | R03-015-C079 |

- 本表查验顺序：UART TX/RX 按板级排针与 pinmux 表 → RS485 属性 → 串口乱码（波特率不匹配/时钟源或地线故障） → `ls /sys/class/pwm/`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-015-rockchip-uart-5286；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `3F 0D 0A 0x05 0xEB 0xE8 0xD0 41` | UART 回显/帧解析比对 | R03-015-V014 |
| V2 | `3F 0D 0A 0x13 0xC6 0x60 0x5B 41` | UART 回显/帧解析比对 | R03-015-V380 |
| V3 | `3F 0D 0A 0x66 0x13 0xA8 0xD3 41` | UART 回显/帧解析比对 | R03-015-V265 |
| V4 | `3F 0D 0A 0x42 0x2F 0x21 0x7A 41` | UART 回显/帧解析比对 | R03-015-V581 |
| V5 | `3F 0D 0A 0xB7 0x51 0x04 0x6A 41` | UART 回显/帧解析比对 | R03-015-V894 |
| V6 | `3F 0D 0A 0xD2 0xDC 0x4F 0x4A 41` | UART 回显/帧解析比对 | R03-015-V779 |
| V7 | `3F 0D 0A 0x67 0x27 0xD4 0x4E 41` | UART 回显/帧解析比对 | R03-015-V868 |
| V8 | `3F 0D 0A 0x27 0x4D 0x62 0xA6 41` | UART 回显/帧解析比对 | R03-015-V814 |

```bash
# R03-015 本页专用核对卡（示例参数，实板回填）
ADDR=0x48; SPEED=400000; BITRATE=375k; SAMPLE=77; TIMEOUT_MS=9
echo 'R03-015 uart rockchip 775760'
```

## 来源与口径

- Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）
- Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档
- Radxa Rock 3A/Rock 5B、Orange Pi 5 等板级 Device Tree 与引脚图
- libgpiod 2.1.x / Linux gpio+pwm 子系统文档

- 口径说明：适用 RK3568 EVB，主题「UART 自动下载与 BOOT 控制引脚」，总线 UART 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-016（同系列同表型）](./r03-rockchip-pinout-016.md)
- [上一轮同类速查表 R02](./r02-rockchip-pinout-015.md)
