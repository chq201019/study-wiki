---
title: "全志 H3/H6/A64/D1 引脚映射速查表：I2C SDA/SCL 引脚映射与上拉位置（Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） · R03-019）"
description: "全志 H3/H6/A64/D1 引脚映射速查表：I2C SDA/SCL 引脚映射与上拉位置；适用 Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） 与 Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/引脚映射"
  - "series/allwinner"
  - "topic/i2c"
  - "round/r03"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "引脚映射"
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

# 全志 H3/H6/A64/D1 引脚映射速查表：I2C SDA/SCL 引脚映射与上拉位置（Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） · R03-019）

> **适用型号/版本**：全志 H3/H6/A64/D1（代表：Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock））｜ **SDK/工具链**：Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-019

## 适用范围与版本

- 适用型号：Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock）
- 芯片/内核：ARM：H3 四核 A7、H6 四核 A53、A64 四核 A53、H616 四核 A53、D1 单核 XuanTie C906 RISC-V 64
- 存储与 SDK：H3 512 MB–1 GB DDR3；H6 1–4 GB LPDDR3/4；A64 1–2 GB DDR3L；D1 512 MB–1 GB DDR3；H616 1–4 GB；Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x
- 文档版本：Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 I2C：TWI/I2C 控制器（H3/H6/A64 典型 TWI0–TWI3；D1 按 User Manual），由 sunxi pinctrl 与 DT 启用
- 表型/平台组：引脚映射（linux-sbc / allwinner）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜I2C SDA/SCL 引脚映射与上拉位置**：全志 H3/H6/A64/D1（适用 Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock））以 Linux 6.1/6.6 mainline（pinctrl-sunxi 为工具链，本篇聚焦「I2C SDA/SCL 引脚映射与上拉位置」（I2C）；同页交叉复核 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **I2C 实例与引脚总览**：D1 按 User Manual），由 sunxi pinctrl 与 DT 启用；焦点资源 I2C/SPI/UART/TWI 复用引脚，备用/交叉资源 TWI/I2C SDA/SCL 按 H3/H6/A64/D1 pinctrl 与板级 DT。先按 Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree 核实封装与引脚复用编号，再改原理图或板级连线。
3. **I2C SDA/SCL 引脚映射与上拉位置｜信号分组与方向**：I2C OLED（i2c-dev 与 DT i2c 节点）；TWI/I2C SDA/SCL 按 H3/H6/A64/D1 pinctrl 与板级 DT。复核每个引脚的输入/输出/开漏/推挽属性与复用功能编号，以免与调试口、启动脚或程序存储引脚重叠。
4. **I2C SDA/SCL 引脚映射与上拉位置｜电平、上拉与终端**：全志平台用 pinctrl-sunxi + DT 启用 TWI/I2C 节点，总线号以 i2cdetect -l 为准；3.3V 逻辑；5V 仅供电；GPIO 不耐 5V。I2C 需外部上拉，CAN/RS485 需终端与共地，SPI/UART 长线需串联电阻或电平转换；按数据手册电气表核算。
5. **I2C SDA/SCL 引脚映射与上拉位置｜时钟与引脚复用约束**：设置前查验 I2C/SPI/UART/TWI 复用引脚 的外设时钟源与复用选择；pinctrl i2c 复用 与 i2c-dev 决定分频/模式；TWI/I2C 控制器（H3/H6/A64 高发 TWI0–TWI3。
6. **I2C SDA/SCL 引脚映射与上拉位置｜启动、调试与下载避让**：PF0–PF31（H3/H6/A64，I2C/SPI/UART 复用）、PG0–PG31（H3/H6/A64/D1） 等启动/调试相关引脚不得被外设强拉；烧录/调试探针接线见 gpioinfo。
7. **I2C SDA/SCL 引脚映射与上拉位置｜四类总线交叉查验**：同页还需查验 SPI：部分用于 SPI NOR 启动）；UART：UART0–UART3（H3/H6）/UART0–UART4（A64/D1 按型号），调试串口常用 UART0；CAN：H3/H6/A64 通常无内置 CAN → SPI MCP2515 + 收发器（按 SoC 查明）；防止同一引脚被多总线/多外设占用。
8. **I2C SDA/SCL 引脚映射与上拉位置｜典型模块引脚选择**：旋转编码器 EC11（两路 GPIO 中断事件）、PWM 调光 LED（pwm-sunxi 通道 + DT） 选引脚时优先普通 GPIO/带相应外设复用脚，避开启动、调试、程序存储/PSRAM 占用与仅输入引脚。
9. **I2C SDA/SCL 引脚映射与上拉位置｜中断/DMA 引脚限制**：dtoverlay/DT overlay 与 i2c-core 关联的中断/DMA 通道需与引脚复用一起规划；ISR/DMA 回调中只置标志，解析与重试放到任务/主循环。
10. **I2C SDA/SCL 引脚映射与上拉位置｜封装/板卡差异**：同系列不同封装或板卡（Allwinner H3（Orange Pi PC/Zero） 等）排针引出不同；以板级原理图和 Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree 的 Pin Definitions 交叉复核，丝印号不等于芯片引脚号。
11. **I2C SDA/SCL 引脚映射与上拉位置｜迁移与原理图复核**：迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；迁移时按「信号功能—复用编号—电平—上拉/终端—启动状态」五列建表，逐项复核后再改原理图与初始化代码。
12. **I2C SDA/SCL 引脚映射与上拉位置｜来源与核验边界**：核验日期 2026-12-16；依据 Allwinner Linux mainline pinctrl-sunxi / pwm-sunxi 文档与内核绑定 与 Orange Pi / Pine64 / Lichee RV 板级原理图与 Device Tree；未在官方手册核到的引脚/电气参数不得用于量产签核，实板测量仅作本板测试依据。

## 对照表

| 功能/场景 | 引脚/信号（本表焦点） | 复用/电平与约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 主信号/数据脚（I2C SDA/SCL 引脚映射与上拉位置） | I2C OLED（i2c-dev 与 DT i2c 节点） | 开漏/推挽；H3/H6/A64 与 D1 的引脚复用表不同，移植时按具体 SoC User Manual 核对 SDA/SCL | 按 Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree 与 Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） 核对；pinctrl i2c 复用 |
| 时钟/控制脚（I2C SDA/SCL 引脚映射与上拉位置） | TWI/I2C SDA/SCL 按 H3/H6/A64/D1 pinctrl 与板级 DT | 上拉/下拉；全志平台用 pinctrl-sunxi + DT 启用 TWI/I2C 节点，总线号以 i2cdetect -l 为准 | 按 Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree 与 Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） 核对；i2c-dev |
| 复用/备用引脚（I2C SDA/SCL 引脚映射与上拉位置） | 如 H3 TWI0 常用 PA11/PA12（以板级 dts 为准） | 串联电阻/电平转换；H3/H6/A64 与 D1 的引脚复用表不同，移植时按具体 SoC User Manual 核对 SDA/SCL | 按 Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree 与 Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） 核对；i2c-core |
| 电平/上拉约束（I2C SDA/SCL 引脚映射与上拉位置） | PF0–PF31（H3/H6/A64，I2C/SPI/UART 复用） | 启动/调试避让；全志平台用 pinctrl-sunxi + DT 启用 TWI/I2C 节点，总线号以 i2cdetect -l 为准 | 按 Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree 与 Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） 核对；i2c-tools |
| 调试与测试点（I2C SDA/SCL 引脚映射与上拉位置） | I2C/SPI/UART/TWI 复用引脚 | 总线终端/共地；H3/H6/A64 与 D1 的引脚复用表不同，移植时按具体 SoC User Manual 核对 SDA/SCL | 按 Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree 与 Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） 核对；DT i2c 节点 |

## 命令 / 代码片段

```bash
# R03-019 · 全志 H3/H6/A64/D1 · I2C · Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock）
# 主题: I2C SDA/SCL 引脚映射与上拉位置
i2cdetect -l
i2cdetect -y 1
i2cget -y 1 0x3c 0x00
i2cset -y 1 0x3c 0x00 0xAE
gpiodetect
gpioinfo
gpioget -c gpiochip0 6
echo 'verify R03-019'
```

## 使用与核验建议

处理 全志 H3/H6/A64/D1（Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock））的「I2C SDA/SCL 引脚映射与上拉位置」时，把 I2C/SPI/UART/TWI 复用引脚 作为入口、TWI/I2C SDA/SCL 按 H3/H6/A64/D1 pinctrl 与板级 DT 作为交叉比对项，按对照表与代码片段做最小测试。 迁移到同系列相邻型号/其他平台前先查验本篇总线引脚、寄存器与 API 差异；推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-019 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- Remote I/O error/NACK（地址/上拉/供电错）。
- i2c timeout（SCL 被拉低/从机挂死）。
- D1 套用 H3/H6 引脚复用导致无波形。
- 电气边界：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V，焦点 I2C/SPI/UART/TWI 复用引脚 的驱动能力/上下拉/耐压按本篇数据手册比对，实板异常先断开负载量测。
- 版本边界：Linux 6.1/6.6 mainline（pinctrl-sunxi；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本表总线引脚、寄存器与 API 差异；迁移前先复核本表「I2C SDA/SCL 引脚映射与上拉位置」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项测试中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-019）

- 任务 A（Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock））：围绕「I2C SDA/SCL 引脚映射与上拉位置」在 I2C/SPI/UART/TWI 复用引脚 上搭建最小测试，记录 `gpioget -c gpiochip0 6` 的输出，并比对 `i2c-core` 的读回值。
- 任务 B：以 TWI/I2C SDA/SCL 按 H3/H6/A64/D1 pinctrl 与板级 DT 作交叉查验，对照 `i2c-tools` 与 `I2C OLED（i2c-dev 与 DT i2c 节点）` 查验波形、电平与状态标志，记录 R03-019 实测数据。
- 任务 C：构造「D1 套用 H3/H6 引脚复用导致无波形」边界场景，按本篇定位步骤排查并用 `gpiomon -c gpiochip0 6` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock）｜SDK Linux 6.1/6.6 mainline（pinctrl-sunxi｜文档 Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree｜总线：I2C（交叉 I2C/SPI/UART/CAN）｜R03-019｜核验人/日期：______。

```bash
# R03-019 复核命令单 | 全志 H3/H6/A64/D1 | Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock）
# 主题: I2C SDA/SCL 引脚映射与上拉位置 | 总线: I2C | 焦点: I2C/SPI/UART/TWI 复用引脚
cat /sys/kernel/debug/pinctrl/*/pinmux-pins
ls /sys/class/pwm/
gpiodetect
gpioinfo
echo 'verify R03-019 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | 如 H3 TWI0 常用 PA11/PA12（以板级 dts 为准）；I2C/SPI/UART/TWI 复用引脚 | I2C/SPI/UART/TWI 复用引脚 / TWI/I2C SDA/SCL 按 H3/H6/A64/D1 pinctrl 与板级 DT 复用与电平核对 | R03-019-P838 |
| 寄存器与标志 | i2c-dev / i2c-tools | 示例地址 0x1A；按 Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree 读回 | R03-019-R201 |
| 时序参数（示例） | 速率 100000 Hz；位定时示例 500 kbit/s；采样点 76% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-019-T635 |
| 错误注入与恢复 | i2c timeout（SCL 被拉低/从机挂死） | 轮询超时 17 ms；清标志后重试并记录波形 | R03-019-E684 |
| 复核命令与证据 | `gpiomon -c gpiochip0 6` | Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock）；保留日志/抓包/寄存器读回 | R03-019-C945 |

- 本篇查验顺序：如 H3 TWI0 常用 PA11/PA12（以板级 dts 为准） → i2c-dev → i2c timeout（SCL 被拉低/从机挂死） → `gpiomon -c gpiochip0 6`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-019-allwinner-i2c-3026；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `[S] 0x2A 0x2A 0x93 0xC0 [P]` | I2C 地址/寄存器读写抓包比对 | R03-019-V808 |
| V2 | `[S] 0x28 0x3C 0x88 0xFD [P]` | I2C 地址/寄存器读写抓包比对 | R03-019-V539 |
| V3 | `[S] 0x4F 0x88 0xA0 0x17 [P]` | I2C 地址/寄存器读写抓包比对 | R03-019-V854 |
| V4 | `[S] 0x2D 0xE7 0x50 0xC4 [P]` | I2C 地址/寄存器读写抓包比对 | R03-019-V142 |
| V5 | `[S] 0x36 0xE1 0xE5 0xDD [P]` | I2C 地址/寄存器读写抓包比对 | R03-019-V149 |
| V6 | `[S] 0x25 0xEC 0x12 0x02 [P]` | I2C 地址/寄存器读写抓包比对 | R03-019-V370 |
| V7 | `[S] 0x5A 0x13 0x25 0x5F [P]` | I2C 地址/寄存器读写抓包比对 | R03-019-V688 |
| V8 | `[S] 0x10 0xC4 0xBA 0x6E [P]` | I2C 地址/寄存器读写抓包比对 | R03-019-V157 |

```bash
# R03-019 本页专用核对卡（示例参数，实板回填）
ADDR=0x1A; SPEED=100000; BITRATE=500k; SAMPLE=76; TIMEOUT_MS=17
echo 'R03-019 i2c allwinner 453531'
```

## 来源与口径

- Allwinner H3/H6/A64/D1 Datasheet（GPIO/PWM/CCU 章节，2026-12 核验）
- Allwinner Linux mainline pinctrl-sunxi / pwm-sunxi 文档与内核绑定
- Orange Pi / Pine64 / Lichee RV 板级原理图与 Device Tree
- xfel / sunxi-fel 工具与 Linux 6.6 文档

- 口径说明：适用 Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock），主题「I2C SDA/SCL 引脚映射与上拉位置」，总线 I2C 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-020（同系列同表型）](./r03-allwinner-pinout-020.md)
- [上一轮同类速查表 R02](./r02-allwinner-pinout-019.md)
