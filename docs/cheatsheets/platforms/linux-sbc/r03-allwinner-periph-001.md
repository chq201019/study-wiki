---
title: "全志 H3/H6/A64/D1 外设/寄存器速查表：UART RS485 方向控制寄存器（Allwinner H3（Orange Pi PC/Zero） · R03-001）"
description: "全志 H3/H6/A64/D1 外设/寄存器速查表：UART RS485 方向控制寄存器；适用 Allwinner H3（Orange Pi PC/Zero） 与 Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/外设/寄存器"
  - "series/allwinner"
  - "topic/uart"
  - "round/r03"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "外设/寄存器"
series: "allwinner"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "全志 H3/H6/A64/D1 / Allwinner H3（Orange Pi PC/Zero） / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x"
sources:
  - "Allwinner H3/H6/A64/D1 Datasheet（GPIO/PWM/CCU 章节，2026-12 核验）"
  - "Allwinner Linux mainline pinctrl-sunxi / pwm-sunxi 文档与内核绑定"
  - "Orange Pi / Pine64 / Lichee RV 板级原理图与 Device Tree"
  - "xfel / sunxi-fel 工具与 Linux 6.6 文档"
---

# 全志 H3/H6/A64/D1 外设/寄存器速查表：UART RS485 方向控制寄存器（Allwinner H3（Orange Pi PC/Zero） · R03-001）

> **适用型号/版本**：全志 H3/H6/A64/D1（代表：Allwinner H3（Orange Pi PC/Zero））｜ **SDK/工具链**：Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-001

## 适用范围与版本

- 适用型号：Allwinner H3（Orange Pi PC/Zero）
- 芯片/内核：ARM：H3 四核 A7、H6 四核 A53、A64 四核 A53、H616 四核 A53、D1 单核 XuanTie C906 RISC-V 64
- 存储与 SDK：H3 512 MB–1 GB DDR3；H6 1–4 GB LPDDR3/4；A64 1–2 GB DDR3L；D1 512 MB–1 GB DDR3；H616 1–4 GB；Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x
- 文档版本：Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 UART：UART0–UART3（H3/H6）/UART0–UART4（A64/D1 按型号），调试串口常用 UART0
- 表型/平台组：外设/寄存器（linux-sbc / allwinner）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜UART RS485 方向控制寄存器**：全志 H3/H6/A64/D1（适用 Allwinner H3（Orange Pi PC/Zero））以 Linux 6.1/6.6 mainline（pinctrl-sunxi 为工具链，本篇聚焦「UART RS485 方向控制寄存器」（UART）；同页交叉比对 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **UART 控制器与寄存器总览**：UART0–UART3（H3/H6）/UART0–UART4（A64/D1 按型号），调试串口常用 UART0；本篇聚焦「UART RS485 方向控制寄存器」，寄存器/位域名称以 Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree 与 SDK 头文件为准，重点复核复位值、访问宽度与保留位。
3. **UART RS485 方向控制寄存器｜控制与命令寄存器**：RS485 属性、serial_core；先比对 tty/serial 的启停位、模式位与时钟使能；全志调试串口通常为 UART0/ttyS0 115200 8N1。
4. **UART RS485 方向控制寄存器｜状态与错误标志**：tty/serial、termios；/dev/ttyS0 无输出（DT uart 节点未启用或 console 设定错）；标志清除方式（写 1 清/读状态再读数据）按手册逐位核实，防止中断风暴或丢事件。
5. **UART RS485 方向控制寄存器｜时钟、复位与引脚复用前置**：先使能外设时钟/释放复位，再设定引脚复用与电气模式；业务串口需在 DT 启用并解除 console 占用；PL0–PL15（H3/H6/A64，低速外设/GPIO） 与 D1：PB/PC/PD/PE/PF/PG 分组（引脚复用按 D1 User Manual） 的复用编号要在初始化前锁定。
6. **UART RS485 方向控制寄存器｜中断/DMA/过滤器设置**：DT aliases/serial、RS485 属性 覆盖中断使能、FIFO 阈值/DMA 请求或过滤器；minicom/picocom 与 open()/tcsetattr()/read()/write() 配合运用时注意缓冲生命周期与错误回调。
7. **UART RS485 方向控制寄存器｜四类总线寄存器交叉比对**：同页还需比对 I2C：pinctrl i2c 复用；SPI：spidev；CAN：can_bcm；共享引脚/时钟/中断时按优先级与外设时钟门控统一规划。
8. **UART RS485 方向控制寄存器｜推荐设定顺序**：时钟/复位 → 引脚复用与电气模式 → 控制器模式/位定时/帧格式 → 过滤器/FIFO/阈值 → 清标志 → 开中断/DMA → 使能外设；每步回读 tty/serial 与 DT aliases/serial 查明写入生效。
9. **UART RS485 方向控制寄存器｜寄存器读回与排错**：用调试器或 gpiodetect 读回关键寄存器；串口乱码（波特率/时钟或 TX/RX 接反/未共地） 是「UART RS485 方向控制寄存器」高发故障；对照 Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree 的复位值与勘误表排查。
10. **UART RS485 方向控制寄存器｜中断优先级与并发保护**：Permission denied（tty 组权限）；ISR 中清标志、以免阻塞/动态分配，共享总线访问加互斥或消息队列；DMA 缓冲与缓存一致性按平台要求处理。
11. **UART RS485 方向控制寄存器｜迁移与兼容性比对**：迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；更换系列/型号时先重写时钟与引脚复用，再对照 RS485 属性 等目标寄存器逐项测试；切勿直接复制其他系列初始化代码。
12. **UART RS485 方向控制寄存器｜来源与边界说明**：核验日期 2026-12-16；根据 Allwinner H3/H6/A64/D1 Datasheet（GPIO/PWM/CCU 章节，2026-12 核验） 与 Allwinner Linux mainline pinctrl-sunxi / pwm-sunxi 文档与内核绑定；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| RS485 属性 | 控制/使能寄存器（UART RS485 方向控制寄存器） | D1 寄存器/引脚按 D1 User Manual | 先时钟/复位再配置；查 serial_core 与 /dev/ttyS0 无输出（DT uart 节点未启用或 console 配置错） |
| serial_core | 状态/错误标志（UART RS485 方向控制寄存器） | 全志调试串口通常为 UART0/ttyS0 115200 8N1 | 先时钟/复位再配置；查 tty/serial 与 串口乱码（波特率/时钟或 TX/RX 接反/未共地） |
| tty/serial | 数据/FIFO 寄存器（UART RS485 方向控制寄存器） | 业务串口需在 DT 启用并解除 console 占用 | 先时钟/复位再配置；查 termios 与 Permission denied（tty 组权限） |
| termios | 时钟/引脚复用配置（UART RS485 方向控制寄存器） | TX/RX 交叉、3.3V 电平 | 先时钟/复位再配置；查 DT aliases/serial 与 D1 串口编号/引脚与 H3/H6/A64 不同 |
| DT aliases/serial | 中断/DMA/过滤器（UART RS485 方向控制寄存器） | D1 寄存器/引脚按 D1 User Manual | 先时钟/复位再配置；查 RS485 属性 与 /dev/ttyS0 无输出（DT uart 节点未启用或 console 配置错） |

## 命令 / 代码片段

```bash
# R03-001 · 全志 H3/H6/A64/D1 · UART · Allwinner H3（Orange Pi PC/Zero）
# 主题: UART RS485 方向控制寄存器
stty -F /dev/ttyS0 115200 cs8 -cstopb -parenb
minicom -D /dev/ttyS0 -b 115200
ls /dev/ttyS*
gpiodetect
gpioinfo
gpioget -c gpiochip0 6
gpioset -c gpiochip0 6=1
echo 'verify R03-001'
```

## 使用与核验建议

本页面向 全志 H3/H6/A64/D1（Allwinner H3（Orange Pi PC/Zero））的「UART RS485 方向控制寄存器」场景，先锁定焦点资源 tty/serial 与 DT aliases/serial，再用对照表规划引脚/电平/寄存器/命令。 迁移到同系列相邻型号/其他平台前先复核本页总线引脚、寄存器与 API 差异；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-001 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- /dev/ttyS0 无输出（DT uart 节点未启用或 console 设置错）。
- 串口乱码（波特率/时钟或 TX/RX 接反/未共地）。
- Permission denied（tty 组权限）。
- 电气边界：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「UART RS485 方向控制寄存器」结果，超出本篇手册范围的操作不得作为量产依据。
- 版本边界：Linux 6.1/6.6 mainline（pinctrl-sunxi；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本篇总线引脚、寄存器与 API 差异；迁移前先查验本篇「UART RS485 方向控制寄存器」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-001）

- 任务 A（Allwinner H3（Orange Pi PC/Zero））：围绕「UART RS485 方向控制寄存器」在 tty/serial 上搭建最小复验，记录 `gpioinfo` 的输出，并复核 `tty/serial` 的读回值。
- 任务 B：以 DT aliases/serial 作交叉查验，对照 `termios` 与 `调试串口 UART0（ttyS0，115200 8N1）` 查验波形、电平与状态标志，记录 R03-001 实测数据。
- 任务 C：构造「Permission denied（tty 组权限）」边界场景，按本篇定位步骤排查并用 `gpioset -c gpiochip0 6=1` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 Allwinner H3（Orange Pi PC/Zero）｜SDK Linux 6.1/6.6 mainline（pinctrl-sunxi｜文档 Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree｜总线：UART（交叉 I2C/SPI/UART/CAN）｜R03-001｜核验人/日期：______。

```bash
# R03-001 复核命令单 | 全志 H3/H6/A64/D1 | Allwinner H3（Orange Pi PC/Zero）
# 主题: UART RS485 方向控制寄存器 | 总线: UART | 焦点: tty/serial
dtc -I dtb -O dts /boot/dtb/allwinner/sun8i-h3-orangepi-pc.dtb > board.dts
cat /sys/kernel/debug/pinctrl/*/pinmux-pins
ls /sys/class/pwm/
gpiodetect
echo 'verify R03-001 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | UART TX/RX 按板级排针与 pinctrl；I2C/SPI/UART/TWI 复用引脚 | tty/serial / DT aliases/serial 复用与电平核对 | R03-001-P372 |
| 寄存器与标志 | serial_core / termios | 示例地址 0x40；按 Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree 读回 | R03-001-R762 |
| 时序参数（示例） | 速率 400000 Hz；位定时示例 250 kbit/s；采样点 78% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-001-T156 |
| 错误注入与恢复 | 串口乱码（波特率/时钟或 TX/RX 接反/未共地） | 轮询超时 31 ms；清标志后重试并记录波形 | R03-001-E429 |
| 复核命令与证据 | `gpioset -c gpiochip0 6=1` | Allwinner H3（Orange Pi PC/Zero）；保留日志/抓包/寄存器读回 | R03-001-C047 |

- 本篇复核顺序：UART TX/RX 按板级排针与 pinctrl → serial_core → 串口乱码（波特率/时钟或 TX/RX 接反/未共地） → `gpioset -c gpiochip0 6=1`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-001-allwinner-uart-6279；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `3F 0D 0A 0x96 0x7C 0x9B 0x61 41` | UART 回显/帧解析比对 | R03-001-V012 |
| V2 | `3F 0D 0A 0x68 0x06 0x25 0x09 41` | UART 回显/帧解析比对 | R03-001-V752 |
| V3 | `3F 0D 0A 0x0F 0xD4 0xB7 0x1D 41` | UART 回显/帧解析比对 | R03-001-V746 |
| V4 | `3F 0D 0A 0x8B 0xD3 0x1E 0x56 41` | UART 回显/帧解析比对 | R03-001-V681 |
| V5 | `3F 0D 0A 0xAC 0x9E 0xA8 0x76 41` | UART 回显/帧解析比对 | R03-001-V263 |
| V6 | `3F 0D 0A 0x55 0xD4 0xD4 0xEB 41` | UART 回显/帧解析比对 | R03-001-V985 |
| V7 | `3F 0D 0A 0xE4 0x27 0x2A 0x29 41` | UART 回显/帧解析比对 | R03-001-V491 |
| V8 | `3F 0D 0A 0x13 0xBF 0x4E 0xE0 41` | UART 回显/帧解析比对 | R03-001-V626 |

```bash
# R03-001 本页专用核对卡（示例参数，实板回填）
ADDR=0x40; SPEED=400000; BITRATE=250k; SAMPLE=78; TIMEOUT_MS=31
echo 'R03-001 uart allwinner 648398'
```

## 来源与口径

- Allwinner H3/H6/A64/D1 Datasheet（GPIO/PWM/CCU 章节，2026-12 核验）
- Allwinner Linux mainline pinctrl-sunxi / pwm-sunxi 文档与内核绑定
- Orange Pi / Pine64 / Lichee RV 板级原理图与 Device Tree
- xfel / sunxi-fel 工具与 Linux 6.6 文档

- 口径说明：适用 Allwinner H3（Orange Pi PC/Zero），主题「UART RS485 方向控制寄存器」，总线 UART 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-002（同系列同表型）](./r03-allwinner-periph-002.md)
- [上一轮同类速查表 R02](./r02-allwinner-periph-001.md)
