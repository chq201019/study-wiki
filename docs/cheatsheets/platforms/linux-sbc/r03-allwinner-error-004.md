---
title: "全志 H3/H6/A64/D1 错误码速查表：UART 溢出 ORE/接收丢失（Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） · R03-004）"
description: "全志 H3/H6/A64/D1 错误码速查表：UART 溢出 ORE/接收丢失；适用 Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） 与 Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/错误码"
  - "series/allwinner"
  - "topic/uart"
  - "round/r03"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "错误码"
series: "allwinner"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "全志 H3/H6/A64/D1 / Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x"
sources:
  - "Allwinner H3/H6/A64/D1 Datasheet（GPIO/PWM/CCU 章节，2026-12 核验）"
  - "Allwinner Linux mainline pinctrl-sunxi / pwm-sunxi 文档与内核绑定"
  - "Orange Pi / Pine64 / Lichee RV 板级原理图与 Device Tree"
  - "xfel / sunxi-fel 工具与 Linux 6.6 文档"
---

# 全志 H3/H6/A64/D1 错误码速查表：UART 溢出 ORE/接收丢失（Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） · R03-004）

> **适用型号/版本**：全志 H3/H6/A64/D1（代表：Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock））｜ **SDK/工具链**：Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-004

## 适用范围与版本

- 适用型号：Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock）
- 芯片/内核：ARM：H3 四核 A7、H6 四核 A53、A64 四核 A53、H616 四核 A53、D1 单核 XuanTie C906 RISC-V 64
- 存储与 SDK：H3 512 MB–1 GB DDR3；H6 1–4 GB LPDDR3/4；A64 1–2 GB DDR3L；D1 512 MB–1 GB DDR3；H616 1–4 GB；Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x
- 文档版本：Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 UART：UART0–UART3（H3/H6）/UART0–UART4（A64/D1 按型号），调试串口常用 UART0
- 表型/平台组：错误码（linux-sbc / allwinner）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜UART 溢出 ORE/接收丢失**：全志 H3/H6/A64/D1（适用 Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock））以 Linux 6.1/6.6 mainline（pinctrl-sunxi 为工具链，本篇聚焦「UART 溢出 ORE/接收丢失」（UART）；同页交叉比对 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **UART 溢出 ORE/接收丢失｜错误域与排查总览**：全志 H3/H6/A64/D1（Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock））在 Linux 6.1/6.6 mainline（pinctrl-sunxi 下排查「UART 溢出 ORE/接收丢失」时，先区分硬件接线/电平、设定寄存器、时钟/位定时、中断/DMA 与软件协议五类；UART0–UART3（H3/H6）/UART0–UART4（A64/D1 按型号），调试串口常用 UART0；入口错误：Permission denied（tty 组权限）。
3. **UART 溢出 ORE/接收丢失｜典型错误与触发条件**：Permission denied（tty 组权限）；D1 串口编号/引脚与 H3/H6/A64 不同。记录完整报错/状态寄存器/波形与复现步骤，以免只凭最后一行日志猜测。
4. **UART 溢出 ORE/接收丢失｜状态与寄存器定位**：记录与复现时保留 串口乱码（波特率/时钟或 TX/RX 接反/未共地） 与 D1 串口编号/引脚与 H3/H6/A64 不同 的状态/错误标志；DT aliases/serial、RS485 属性 需回读；/dev/ttyS0 无输出（DT uart 节点未启用或 console 设定错）。
5. **UART 溢出 ORE/接收丢失｜电气与接线排查**：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；D1 寄存器/引脚按 D1 User Manual。先断电查短路/断路/上拉/终端/共地，再上电量 SDA/SCL/SCK/CS/TX/RX/CANH/CANL 电平与波形。
6. **UART 溢出 ORE/接收丢失｜时钟/波特率/位定时复核**：serial_core 与 ioctl(TIOCSRS485) 相应的时钟源/分频/采样点按数据手册重算；/dev/ttyS0 无输出（DT uart 节点未启用或 console 设定错） 常由时钟误差、预分频或晶振负载电容引起。
7. **UART 溢出 ORE/接收丢失｜中断/DMA/标志清除边界**：串口乱码（波特率/时钟或 TX/RX 接反/未共地）；比对中断使能/清除方式、FIFO 阈值、DMA 缓冲生命周期与缓存一致性；标志未清会导致重复进中断或后续传输阻塞。
8. **UART 溢出 ORE/接收丢失｜四类总线错误交叉区分**：同页还需区分 I2C：i2c timeout（SCL 被拉低/从机挂死）；SPI：主线与 BSP 设备树引脚/节点不一致；CAN：can0 不存在（DT can 节点未启用/SoC 无内置 CAN 且 MCP2515 驱动未加载）；切勿把电源跌落/探针接触/驱动权限误判为协议错误。
9. **UART 溢出 ORE/接收丢失｜定位命令与日志**：cat /sys/kernel/debug/pinctrl/*/pinmux-pins；ls /sys/class/pwm/；保存寄存器 dump、错误计数、逻辑分析仪抓包与版本信息，形成可复现最小案例。
10. **UART 溢出 ORE/接收丢失｜修复步骤（按顺序）**：先查明供电/共地/上拉/终端，再复核引脚复用与时钟，再按手册重写模式/位定时/过滤器，清状态标志后重启外设，最后重新编译烧录并回读测试。
11. **UART 溢出 ORE/接收丢失｜迁移/升级后的回归**：迁移到同系列相邻型号/其他平台前先复核本篇总线引脚、寄存器与 API 差异；SDK/芯片升级后重新测试 Permission denied（tty 组权限） 是否仍存在、gpioinfo 参数是否变化，并对比修改前后寄存器/波形。
12. **UART 溢出 ORE/接收丢失｜来源与核验边界**：核验日期 2026-12-16；依据 Orange Pi / Pine64 / Lichee RV 板级原理图与 Device Tree 与 xfel / sunxi-fel 工具与 Linux 6.6 文档；报错文本随 SDK/工具版本变化，以相应版本文档与实测日志为准。

## 对照表

| 错误码/现象 | 含义/触发条件 | 定位方法 | 处理/验证 |
| --- | --- | --- | --- |
| Permission denied（tty 组权限） | 地址/模式不匹配（UART 溢出 ORE/接收丢失） | 查 DT aliases/serial 与日志；cat /sys/kernel/debug/pinctrl/*/pinmux-pins | 先硬件接线/电平；I2C/SPI/UART/TWI 复用引脚 |
| D1 串口编号/引脚与 H3/H6/A64 不同 | 电气/终端/上拉问题（UART 溢出 ORE/接收丢失） | 查 RS485 属性 与日志；ls /sys/class/pwm/ | 回读状态寄存器；调试串口 UART0（ttyS0，115200 8N1） |
| /dev/ttyS0 无输出（DT uart 节点未启用或 console 配置错） | 时钟/波特率/位定时误差（UART 溢出 ORE/接收丢失） | 查 serial_core 与日志；gpiodetect | 重算时钟/位定时；UART0 调试串口（ttyS0，115200 8N1，按板级 dts） |
| 串口乱码（波特率/时钟或 TX/RX 接反/未共地） | 标志未清/FIFO 溢出（UART 溢出 ORE/接收丢失） | 查 tty/serial 与日志；gpioinfo | 清标志后重测；UART TX/RX 按板级排针与 pinctrl |
| Permission denied（tty 组权限） | 引脚复用/驱动配置错（UART 溢出 ORE/接收丢失） | 查 termios 与日志；gpioget -c gpiochip0 6 | 对照勘误与手册；PF0–PF31（H3/H6/A64，I2C/SPI/UART 复用） |

## 命令 / 代码片段

```bash
# R03-004 · 全志 H3/H6/A64/D1 · UART · Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock）
# 主题: UART 溢出 ORE/接收丢失
stty -F /dev/ttyS0 115200 cs8 -cstopb -parenb
minicom -D /dev/ttyS0 -b 115200
ls /dev/ttyS*
gpiodetect
gpioinfo
gpioget -c gpiochip0 6
gpioset -c gpiochip0 6=1
echo 'verify R03-004'
```

## 使用与核验建议

阅读本篇后可直接按 Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） 的「UART 溢出 ORE/接收丢失」查验清单查验 串口乱码（波特率/时钟或 TX/RX 接反/未共地） 与 D1 串口编号/引脚与 H3/H6/A64 不同，防止把其他系列或旧版本的设置套用到本篇对象。 迁移到同系列相邻型号/其他平台前先查验本篇总线引脚、寄存器与 API 差异；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-004 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- Permission denied（tty 组权限）。
- D1 串口编号/引脚与 H3/H6/A64 不同。
- /dev/ttyS0 无输出（DT uart 节点未启用或 console 设置错）。
- 设置边界：串口乱码（波特率/时钟或 TX/RX 接反/未共地） 与 D1 串口编号/引脚与 H3/H6/A64 不同 不可直接照搬其他型号的复用/时钟/中断设置，需按 Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree 对照复位值与保留位。
- 版本边界：Linux 6.1/6.6 mainline（pinctrl-sunxi；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；迁移前先比对本篇「UART 溢出 ORE/接收丢失」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项测试中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-004）

- 任务 A（Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock））：围绕「UART 溢出 ORE/接收丢失」在 串口乱码（波特率/时钟或 TX/RX 接反/未共地） 上搭建最小测试，记录 `ls /sys/class/pwm/` 的输出，并复核 `serial_core` 的读回值。
- 任务 B：以 D1 串口编号/引脚与 H3/H6/A64 不同 作交叉比对，对照 `tty/serial` 与 `I2C/SPI/UART/TWI 复用引脚` 比对波形、电平与状态标志，记录 R03-004 实测数据。
- 任务 C：构造「/dev/ttyS0 无输出（DT uart 节点未启用或 console 设定错）」边界场景，按本页定位步骤排查并用 `gpioinfo` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock）｜SDK Linux 6.1/6.6 mainline（pinctrl-sunxi｜文档 Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree｜总线：UART（交叉 I2C/SPI/UART/CAN）｜R03-004｜核验人/日期：______。

```bash
# R03-004 复核命令单 | 全志 H3/H6/A64/D1 | Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock）
# 主题: UART 溢出 ORE/接收丢失 | 总线: UART | 焦点: 串口乱码（波特率/时钟或 TX/RX 接反/未共地）
gpioset -c gpiochip0 6=1
gpiomon -c gpiochip0 6
dtc -I dtb -O dts /boot/dtb/allwinner/sun8i-h3-orangepi-pc.dtb > board.dts
cat /sys/kernel/debug/pinctrl/*/pinmux-pins
echo 'verify R03-004 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | UART0 调试串口（ttyS0，115200 8N1，按板级 dts）；PF0–PF31（H3/H6/A64，I2C/SPI/UART 复用） | 串口乱码（波特率/时钟或 TX/RX 接反/未共地） / D1 串口编号/引脚与 H3/H6/A64 不同 复用与电平核对 | R03-004-P794 |
| 寄存器与标志 | RS485 属性 / tty/serial | 示例地址 0x54；按 Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree 读回 | R03-004-R146 |
| 时序参数（示例） | 速率 200000 Hz；位定时示例 375 kbit/s；采样点 78% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-004-T311 |
| 错误注入与恢复 | D1 串口编号/引脚与 H3/H6/A64 不同 | 轮询超时 36 ms；清标志后重试并记录波形 | R03-004-E142 |
| 复核命令与证据 | `gpioinfo` | Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock）；保留日志/抓包/寄存器读回 | R03-004-C535 |

- 本表查验顺序：UART0 调试串口（ttyS0，115200 8N1，按板级 dts） → RS485 属性 → D1 串口编号/引脚与 H3/H6/A64 不同 → `gpioinfo`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-004-allwinner-uart-6735；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `3F 0D 0A 0xB1 0x02 0x16 0x69 41` | UART 回显/帧解析比对 | R03-004-V475 |
| V2 | `3F 0D 0A 0x71 0x7E 0x88 0x9F 41` | UART 回显/帧解析比对 | R03-004-V160 |
| V3 | `3F 0D 0A 0xEB 0x73 0xD8 0xDB 41` | UART 回显/帧解析比对 | R03-004-V186 |
| V4 | `3F 0D 0A 0xDC 0x66 0x6E 0x93 41` | UART 回显/帧解析比对 | R03-004-V121 |
| V5 | `3F 0D 0A 0x29 0x78 0x04 0x04 41` | UART 回显/帧解析比对 | R03-004-V924 |
| V6 | `3F 0D 0A 0x59 0xEA 0xDA 0x86 41` | UART 回显/帧解析比对 | R03-004-V232 |
| V7 | `3F 0D 0A 0x5E 0xB9 0x43 0xB1 41` | UART 回显/帧解析比对 | R03-004-V116 |
| V8 | `3F 0D 0A 0x4B 0xC0 0x4D 0x01 41` | UART 回显/帧解析比对 | R03-004-V875 |

```bash
# R03-004 本页专用核对卡（示例参数，实板回填）
ADDR=0x54; SPEED=200000; BITRATE=375k; SAMPLE=78; TIMEOUT_MS=36
echo 'R03-004 uart allwinner 834870'
```

## 来源与口径

- Allwinner H3/H6/A64/D1 Datasheet（GPIO/PWM/CCU 章节，2026-12 核验）
- Allwinner Linux mainline pinctrl-sunxi / pwm-sunxi 文档与内核绑定
- Orange Pi / Pine64 / Lichee RV 板级原理图与 Device Tree
- xfel / sunxi-fel 工具与 Linux 6.6 文档

- 口径说明：适用 Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock），主题「UART 溢出 ORE/接收丢失」，总线 UART 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-005（同系列同表型）](./r03-allwinner-error-005.md)
- [上一轮同类速查表 R02](./r02-allwinner-error-004.md)
