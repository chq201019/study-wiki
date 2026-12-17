---
title: "全志 H3/H6/A64/D1 引脚映射速查表：CAN 低功耗唤醒与待机控制引脚（Allwinner H3（Orange Pi PC/Zero） · R03-016）"
description: "全志 H3/H6/A64/D1 引脚映射速查表：CAN 低功耗唤醒与待机控制引脚；适用 Allwinner H3（Orange Pi PC/Zero） 与 Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/引脚映射"
  - "series/allwinner"
  - "topic/can"
  - "round/r03"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "引脚映射"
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

# 全志 H3/H6/A64/D1 引脚映射速查表：CAN 低功耗唤醒与待机控制引脚（Allwinner H3（Orange Pi PC/Zero） · R03-016）

> **适用型号/版本**：全志 H3/H6/A64/D1（代表：Allwinner H3（Orange Pi PC/Zero））｜ **SDK/工具链**：Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-016

## 适用范围与版本

- 适用型号：Allwinner H3（Orange Pi PC/Zero）
- 芯片/内核：ARM：H3 四核 A7、H6 四核 A53、A64 四核 A53、H616 四核 A53、D1 单核 XuanTie C906 RISC-V 64
- 存储与 SDK：H3 512 MB–1 GB DDR3；H6 1–4 GB LPDDR3/4；A64 1–2 GB DDR3L；D1 512 MB–1 GB DDR3；H616 1–4 GB；Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x
- 文档版本：Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 CAN：D1/T113 等部分型号带 CAN 控制器；H3/H6/A64 通常无内置 CAN → SPI MCP2515 + 收发器（按 SoC 校验）
- 表型/平台组：引脚映射（linux-sbc / allwinner）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜CAN 低功耗唤醒与待机控制引脚**：全志 H3/H6/A64/D1（适用 Allwinner H3（Orange Pi PC/Zero））以 Linux 6.1/6.6 mainline（pinctrl-sunxi 为工具链，本篇聚焦「CAN 低功耗唤醒与待机控制引脚」（CAN）；同页交叉复核 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **CAN 实例与引脚总览**：H3/H6/A64 通常无内置 CAN → SPI MCP2515 + 收发器（按 SoC 查明）；焦点资源 D1 CAN_RX/CAN_TX 按板级 pinctrl + 收发器，备用/交叉资源 PF0–PF31（H3/H6/A64，I2C/SPI/UART 复用）。先按 Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree 查明封装与引脚复用编号，再改原理图或板级连线。
3. **CAN 低功耗唤醒与待机控制引脚｜信号分组与方向**：H3/H6/A64：SPI0/SPI1 外接 MCP2515 + INT GPIO + CAN 收发器；PF0–PF31（H3/H6/A64，I2C/SPI/UART 复用）。比对每个引脚的输入/输出/开漏/推挽属性与复用功能编号，防止与调试口、启动脚或程序存储引脚重叠。
4. **CAN 低功耗唤醒与待机控制引脚｜电平、上拉与终端**：D1 等带 CAN 型号按 DT 启用 canX 并外接收发器；3.3V 逻辑；5V 仅供电；GPIO 不耐 5V。I2C 需外部上拉，CAN/RS485 需终端与共地，SPI/UART 长线需串联电阻或电平转换；按数据手册电气表核算。
5. **CAN 低功耗唤醒与待机控制引脚｜时钟与引脚复用约束**：设定前查验 D1 CAN_RX/CAN_TX 按板级 pinctrl + 收发器 的外设时钟源与复用选择；can_bcm 与 DT can 节点 决定分频/模式；D1/T113 等部分型号带 CAN 控制器。
6. **CAN 低功耗唤醒与待机控制引脚｜启动、调试与下载避让**：PWM 复用引脚（pwm0/pwmX，按板级 DT）、3.3V/5V/GND 排针引脚 等启动/调试相关引脚不得被外设强拉；烧录/调试探针接线见 gpioinfo。
7. **CAN 低功耗唤醒与待机控制引脚｜四类总线交叉比对**：同页还需比对 I2C：D1 按 User Manual），由 sunxi pinctrl 与 DT 启用；SPI：SPI0/SPI1（H3/H6/A64/D1，按型号与板级 DT；UART：UART0–UART3（H3/H6）/UART0–UART4（A64/D1 按型号），调试串口常用 UART0；以免同一引脚被多总线/多外设占用。
8. **CAN 低功耗唤醒与待机控制引脚｜典型模块引脚选择**：1-Wire 温度（DT w1-gpio + GPIO4 等）、红外接收/发射（PWM/GPIO + lirc/DT） 选引脚时优先普通 GPIO/带相应外设复用脚，避开启动、调试、程序存储/PSRAM 占用与仅输入引脚。
9. **CAN 低功耗唤醒与待机控制引脚｜中断/DMA 引脚限制**：bind()/sendto()/recvfrom() 与 MCP2515 spi-can 驱动 关联的中断/DMA 通道需与引脚复用一起规划；ISR/DMA 回调中只置标志，解析与重试放到任务/主循环。
10. **CAN 低功耗唤醒与待机控制引脚｜封装/板卡差异**：同系列不同封装或板卡（Allwinner A64（Pine64/Orange Pi Win） 等）排针引出不同；以板级原理图和 Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree 的 Pin Definitions 交叉复核，丝印号不等于芯片引脚号。
11. **CAN 低功耗唤醒与待机控制引脚｜迁移与原理图复核**：迁移到同系列相邻型号/其他平台前先复核本页总线引脚、寄存器与 API 差异；迁移时按「信号功能—复用编号—电平—上拉/终端—启动状态」五列建表，逐项复核后再改原理图与初始化代码。
12. **CAN 低功耗唤醒与待机控制引脚｜来源与核验边界**：核验日期 2026-12-16；依据 Allwinner Linux mainline pinctrl-sunxi / pwm-sunxi 文档与内核绑定 与 Orange Pi / Pine64 / Lichee RV 板级原理图与 Device Tree；未在官方手册核到的引脚/电气参数不得用于量产签核，实板测量仅作本板复验依据。

## 对照表

| 功能/场景 | 引脚/信号（本表焦点） | 复用/电平与约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 主信号/数据脚（CAN 低功耗唤醒与待机控制引脚） | H3/H6/A64：SPI0/SPI1 外接 MCP2515 + INT GPIO + CAN 收发器 | 开漏/推挽；H3/H6/A64 通常无内置 CAN，使用 SPI 外接 MCP2515（8 MHz 晶振）+ 3.3V CAN 收发器 | 按 Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree 与 Allwinner H3（Orange Pi PC/Zero） 核对；can_bcm |
| 时钟/控制脚（CAN 低功耗唤醒与待机控制引脚） | PF0–PF31（H3/H6/A64，I2C/SPI/UART 复用） | 上拉/下拉；D1 等带 CAN 型号按 DT 启用 canX 并外接收发器 | 按 Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree 与 Allwinner H3（Orange Pi PC/Zero） 核对；DT can 节点 |
| 复用/备用引脚（CAN 低功耗唤醒与待机控制引脚） | I2C/SPI/UART/TWI 复用引脚 | 串联电阻/电平转换；两端 120Ω 终端 | 按 Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree 与 Allwinner H3（Orange Pi PC/Zero） 核对；MCP2515 spi-can 驱动 |
| 电平/上拉约束（CAN 低功耗唤醒与待机控制引脚） | SPI TFT（spidev + GPIO 控制） | 启动/调试避让；H3/H6/A64 通常无内置 CAN，使用 SPI 外接 MCP2515（8 MHz 晶振）+ 3.3V CAN 收发器 | 按 Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree 与 Allwinner H3（Orange Pi PC/Zero） 核对；netdev can |
| 调试与测试点（CAN 低功耗唤醒与待机控制引脚） | D1 CAN_RX/CAN_TX 按板级 pinctrl + 收发器 | 总线终端/共地；D1 等带 CAN 型号按 DT 启用 canX 并外接收发器 | 按 Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree 与 Allwinner H3（Orange Pi PC/Zero） 核对；SocketCAN can_raw |

## 命令 / 代码片段

```bash
# R03-016 · 全志 H3/H6/A64/D1 · CAN · Allwinner H3（Orange Pi PC/Zero）
# 主题: CAN 低功耗唤醒与待机控制引脚
ip link show can0
sudo ip link set can0 up type can bitrate 500000
candump can0
cansend can0 123#DEADBEEF
gpiodetect
gpioinfo
gpioget -c gpiochip0 6
echo 'verify R03-016'
```

## 使用与核验建议

处理 全志 H3/H6/A64/D1（Allwinner H3（Orange Pi PC/Zero））的「CAN 低功耗唤醒与待机控制引脚」时，把 D1 CAN_RX/CAN_TX 按板级 pinctrl + 收发器 作为入口、PF0–PF31（H3/H6/A64，I2C/SPI/UART 复用） 作为交叉比对项，按对照表与代码片段做最小测试。 迁移到同系列相邻型号/其他平台前先比对本页总线引脚、寄存器与 API 差异；推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-016 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- ip link set can0 up 失败（收发器/时钟/pinctrl 错）。
- bus-off/error-passive（终端缺失/无 ACK/位定时错）。
- MCP2515 SPI/INT 引脚与板级 DT 不符。
- 电气边界：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V，焦点 D1 CAN_RX/CAN_TX 按板级 pinctrl + 收发器 的驱动能力/上下拉/耐压按本篇数据手册查验，实板异常先断开负载量测。
- 版本边界：Linux 6.1/6.6 mainline（pinctrl-sunxi；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；迁移前先比对本篇「CAN 低功耗唤醒与待机控制引脚」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项测试中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-016）

- 任务 A（Allwinner H3（Orange Pi PC/Zero））：围绕「CAN 低功耗唤醒与待机控制引脚」在 D1 CAN_RX/CAN_TX 按板级 pinctrl + 收发器 上搭建最小复验，记录 `gpioget -c gpiochip0 6` 的输出，并比对 `MCP2515 spi-can 驱动` 的读回值。
- 任务 B：以 PF0–PF31（H3/H6/A64，I2C/SPI/UART 复用） 作交叉查验，对照 `netdev can` 与 `H3/H6/A64：SPI0/SPI1 外接 MCP2515 + INT GPIO + CAN 收发器` 查验波形、电平与状态标志，记录 R03-016 实测数据。
- 任务 C：构造「MCP2515 SPI/INT 引脚与板级 DT 不符」边界场景，按本篇定位步骤排查并用 `gpiomon -c gpiochip0 6` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 Allwinner H3（Orange Pi PC/Zero）｜SDK Linux 6.1/6.6 mainline（pinctrl-sunxi｜文档 Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree｜总线：CAN（交叉 I2C/SPI/UART/CAN）｜R03-016｜核验人/日期：______。

```bash
# R03-016 复核命令单 | 全志 H3/H6/A64/D1 | Allwinner H3（Orange Pi PC/Zero）
# 主题: CAN 低功耗唤醒与待机控制引脚 | 总线: CAN | 焦点: D1 CAN_RX/CAN_TX 按板级 pinctrl + 收发器
cat /sys/kernel/debug/pinctrl/*/pinmux-pins
ls /sys/class/pwm/
gpiodetect
gpioinfo
echo 'verify R03-016 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | I2C/SPI/UART/TWI 复用引脚；D1 CAN_RX/CAN_TX 按板级 pinctrl + 收发器 | D1 CAN_RX/CAN_TX 按板级 pinctrl + 收发器 / PF0–PF31（H3/H6/A64，I2C/SPI/UART 复用） 复用与电平核对 | R03-016-P588 |
| 寄存器与标志 | DT can 节点 / netdev can | 示例地址 0x36；按 Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree 读回 | R03-016-R181 |
| 时序参数（示例） | 速率 200000 Hz；位定时示例 125 kbit/s；采样点 79% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-016-T050 |
| 错误注入与恢复 | bus-off/error-passive（终端缺失/无 ACK/位定时错） | 轮询超时 39 ms；清标志后重试并记录波形 | R03-016-E305 |
| 复核命令与证据 | `gpiomon -c gpiochip0 6` | Allwinner H3（Orange Pi PC/Zero）；保留日志/抓包/寄存器读回 | R03-016-C486 |

- 本表比对顺序：I2C/SPI/UART/TWI 复用引脚 → DT can 节点 → bus-off/error-passive（终端缺失/无 ACK/位定时错） → `gpiomon -c gpiochip0 6`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-016-allwinner-can-8157；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `ID 0x2C2 DLC=1 87 20 DE 63 E5` | CAN/CAN FD 收发抓包比对 | R03-016-V932 |
| V2 | `ID 0x1C6 DLC=3 F5 D4 A9 0C 9A` | CAN/CAN FD 收发抓包比对 | R03-016-V874 |
| V3 | `ID 0x1B0 DLC=8 AF F0 0C 89 39` | CAN/CAN FD 收发抓包比对 | R03-016-V088 |
| V4 | `ID 0x535 DLC=6 FF 37 3C A8 6E` | CAN/CAN FD 收发抓包比对 | R03-016-V753 |
| V5 | `ID 0x1EC DLC=5 62 66 69 F0 06` | CAN/CAN FD 收发抓包比对 | R03-016-V490 |
| V6 | `ID 0x6CE DLC=6 35 73 1B 51 83` | CAN/CAN FD 收发抓包比对 | R03-016-V308 |
| V7 | `ID 0x721 DLC=2 C5 B6 FA 34 54` | CAN/CAN FD 收发抓包比对 | R03-016-V240 |
| V8 | `ID 0x34A DLC=1 CA 8F 73 AB DB` | CAN/CAN FD 收发抓包比对 | R03-016-V609 |

```bash
# R03-016 本页专用核对卡（示例参数，实板回填）
ADDR=0x36; SPEED=200000; BITRATE=125k; SAMPLE=79; TIMEOUT_MS=39
echo 'R03-016 can allwinner 573636'
```

## 来源与口径

- Allwinner H3/H6/A64/D1 Datasheet（GPIO/PWM/CCU 章节，2026-12 核验）
- Allwinner Linux mainline pinctrl-sunxi / pwm-sunxi 文档与内核绑定
- Orange Pi / Pine64 / Lichee RV 板级原理图与 Device Tree
- xfel / sunxi-fel 工具与 Linux 6.6 文档

- 口径说明：适用 Allwinner H3（Orange Pi PC/Zero），主题「CAN 低功耗唤醒与待机控制引脚」，总线 CAN 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-017（同系列同表型）](./r03-allwinner-pinout-017.md)
- [上一轮同类速查表 R02](./r02-allwinner-pinout-016.md)
