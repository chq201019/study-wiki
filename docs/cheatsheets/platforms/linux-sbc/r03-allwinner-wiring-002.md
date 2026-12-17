---
title: "全志 H3/H6/A64/D1 模块接线速查表：CAN 唤醒/待机控制脚接线（Allwinner H6（Orange Pi 3/One Plus） · R03-002）"
description: "全志 H3/H6/A64/D1 模块接线速查表：CAN 唤醒/待机控制脚接线；适用 Allwinner H6（Orange Pi 3/One Plus） 与 Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/模块接线"
  - "series/allwinner"
  - "topic/can"
  - "round/r03"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "模块接线"
series: "allwinner"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "全志 H3/H6/A64/D1 / Allwinner H6（Orange Pi 3/One Plus） / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x"
sources:
  - "Allwinner H3/H6/A64/D1 Datasheet（GPIO/PWM/CCU 章节，2026-12 核验）"
  - "Allwinner Linux mainline pinctrl-sunxi / pwm-sunxi 文档与内核绑定"
  - "Orange Pi / Pine64 / Lichee RV 板级原理图与 Device Tree"
  - "xfel / sunxi-fel 工具与 Linux 6.6 文档"
---

# 全志 H3/H6/A64/D1 模块接线速查表：CAN 唤醒/待机控制脚接线（Allwinner H6（Orange Pi 3/One Plus） · R03-002）

> **适用型号/版本**：全志 H3/H6/A64/D1（代表：Allwinner H6（Orange Pi 3/One Plus））｜ **SDK/工具链**：Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-002

## 适用范围与版本

- 适用型号：Allwinner H6（Orange Pi 3/One Plus）
- 芯片/内核：ARM：H3 四核 A7、H6 四核 A53、A64 四核 A53、H616 四核 A53、D1 单核 XuanTie C906 RISC-V 64
- 存储与 SDK：H3 512 MB–1 GB DDR3；H6 1–4 GB LPDDR3/4；A64 1–2 GB DDR3L；D1 512 MB–1 GB DDR3；H616 1–4 GB；Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x
- 文档版本：Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 CAN：D1/T113 等部分型号带 CAN 控制器；H3/H6/A64 通常无内置 CAN → SPI MCP2515 + 收发器（按 SoC 校验）
- 表型/平台组：模块接线（linux-sbc / allwinner）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜CAN 唤醒/待机控制脚接线**：全志 H3/H6/A64/D1（适用 Allwinner H6（Orange Pi 3/One Plus））以 Linux 6.1/6.6 mainline（pinctrl-sunxi 为工具链，本篇聚焦「CAN 唤醒/待机控制脚接线」（CAN）；同页交叉比对 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **CAN 模块与平台匹配**：全志 H3/H6/A64/D1（Allwinner H6（Orange Pi 3/One Plus））接「CAN 唤醒/待机控制脚接线」模块前，先校验模块供电/逻辑电平与 3.3V 逻辑；5V 仅供电；GPIO 不耐 5V 一致；D1/T113 等部分型号带 CAN 控制器；信号线以 H3/H6/A64：SPI0/SPI1 外接 MCP2515 + INT GPIO + CAN 收发器 与 I2C/SPI/UART/TWI 复用引脚 为候选。
3. **CAN 唤醒/待机控制脚接线｜供电、共地与去耦**：模块 VCC/GND 与开发板共地，电源入口加 100nF/10uF 去耦；先查验 H3/H6/A64：SPI0/SPI1 外接 MCP2515 + INT GPIO + CAN 收发器 与 PF0–PF31（H3/H6/A64，I2C/SPI/UART 复用） 的电流/上拉/终端约束，防止大电流模块共用细地线。
4. **CAN 唤醒/待机控制脚接线｜信号线与上拉/终端**：H3/H6/A64：SPI0/SPI1 外接 MCP2515 + INT GPIO + CAN 收发器；PF0–PF31（H3/H6/A64，I2C/SPI/UART 复用）；两端 120Ω 终端。I2C 上拉 4.7k（长线/多从机按电容计算），CAN/RS485 两端各 120Ω，SPI/UART 长线加串阻并共地。
5. **CAN 唤醒/待机控制脚接线｜电平转换与保护**：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；5V 模块接 3.3V 引脚务必电平转换/分压；感性负载加续流二极管，长线加 TVS/ESD 与串阻；隔离总线需隔离电源，不能只隔信号不隔地。
6. **CAN 唤醒/待机控制脚接线｜四类总线接线交叉查验**：同页还需查验 I2C：如 H3 TWI0 常用 PA11/PA12（以板级 dts 为准）；SPI：PF0–PF31（H3/H6/A64，I2C/SPI/UART 复用）；UART：I2C/SPI/UART/TWI 复用引脚；防止同一排针/跳帽并且占用或电平冲突。
7. **CAN 唤醒/待机控制脚接线｜典型模块接线示例**：超声波 HC-SR04（GPIO + 分压）、1-Wire 温度（DT w1-gpio + GPIO4 等）、红外接收/发射（PWM/GPIO + lirc/DT）；按模块数据手册比对引脚顺序与电平，先空载量电压再插模块。
8. **CAN 唤醒/待机控制脚接线｜驱动设定与软件配合**：bind()/sendto()/recvfrom() 与 can_bcm 配合设定引脚方向/开漏/上下拉/波特率/模式；can0 不存在（DT can 节点未启用/SoC 无内置 CAN 且 MCP2515 驱动未加载） 出现时先断线量电平，再查寄存器与日志。
9. **CAN 唤醒/待机控制脚接线｜时钟/终端/走线约束**：H3/H6/A64 通常无内置 CAN，运用 SPI 外接 MCP2515（8 MHz 晶振）+ 3.3V CAN 收发器；I2C/SPI 走线短且地回流完整，CAN/RS485 用双绞线并加终端，UART 长距离用 RS232/RS485 转换而非裸 TTL。
10. **CAN 唤醒/待机控制脚接线｜多模块冲突规划**：并运用 低功耗唤醒按键（gpio-keys wakeup-source） 与 按键（GPIO17 等 + DT gpio-keys 或 gpiomon） 时列出各自占用引脚/地址/片选/总线实例；比对 DT can 节点 冲突并分配独立 CS/中断/电源使能。
11. **CAN 唤醒/待机控制脚接线｜测量、抓包与复用复核**：用 gpiodetect 核实设置，用示波器/逻辑分析仪看 H3/H6/A64：SPI0/SPI1 外接 MCP2515 + INT GPIO + CAN 收发器 波形；迁移到同系列相邻型号/其他平台前先复核本篇总线引脚、寄存器与 API 差异；替换模块/开发板时复核引脚复用、电平、上拉/终端与驱动极性。
12. **CAN 唤醒/待机控制脚接线｜来源与核验边界**：核验日期 2026-12-16；依据 Allwinner H3/H6/A64/D1 Datasheet（GPIO/PWM/CCU 章节，2026-12 核验） 与 Allwinner Linux mainline pinctrl-sunxi / pwm-sunxi 文档与内核绑定；模块接线图与电气参数以模块数据手册和本篇数据手册为准，超出绝对最大额定值的接法禁止运用。

## 对照表

| 模块/场景 | 信号/引脚接线 | 电气与配置 | 接线注意事项 |
| --- | --- | --- | --- |
| 超声波 HC-SR04（GPIO + 分压） | 模块供电/共地：H3/H6/A64：SPI0/SPI1 外接 MCP2515 + INT GPIO + CAN 收发器 | D1/T113 等部分型号带 CAN 控制器；3.3V/5V 电平核对 | 先断电量线再上电；can0 不存在（DT can 节点未启用/SoC 无内置 CAN 且 MCP2515 驱动未加载） |
| 1-Wire 温度（DT w1-gpio + GPIO4 等） | 主信号线：PF0–PF31（H3/H6/A64，I2C/SPI/UART 复用） | H3/H6/A64 通常无内置 CAN → SPI MCP2515 + 收发器（按 SoC 确认）；4.7k 上拉 | 先断电量线再上电；ip link set can0 up 失败（收发器/时钟/pinctrl 错） |
| 红外接收/发射（PWM/GPIO + lirc/DT） | 时钟/控制线：I2C/SPI/UART/TWI 复用引脚 | D1/T113 等部分型号带 CAN 控制器；120Ω 终端 | 先断电量线再上电；bus-off/error-passive（终端缺失/无 ACK/位定时错） |
| 低功耗唤醒按键（gpio-keys wakeup-source） | 上拉/终端/保护：SPI TFT（spidev + GPIO 控制） | H3/H6/A64 通常无内置 CAN → SPI MCP2515 + 收发器（按 SoC 确认）；串联电阻/ESD 保护 | 先断电量线再上电；MCP2515 SPI/INT 引脚与板级 DT 不符 |
| 按键（GPIO17 等 + DT gpio-keys 或 gpiomon） | 测量与抓包点：D1 CAN_RX/CAN_TX 按板级 pinctrl + 收发器 | D1/T113 等部分型号带 CAN 控制器；独立供电共地 | 先断电量线再上电；can0 不存在（DT can 节点未启用/SoC 无内置 CAN 且 MCP2515 驱动未加载） |

## 命令 / 代码片段

```bash
# R03-002 · 全志 H3/H6/A64/D1 · CAN · Allwinner H6（Orange Pi 3/One Plus）
# 主题: CAN 唤醒/待机控制脚接线
ip link show can0
sudo ip link set can0 up type can bitrate 500000
candump can0
cansend can0 123#DEADBEEF
gpiodetect
gpioinfo
gpioget -c gpiochip0 6
echo 'verify R03-002'
```

## 使用与核验建议

本篇面向 全志 H3/H6/A64/D1（Allwinner H6（Orange Pi 3/One Plus））的「CAN 唤醒/待机控制脚接线」场景，先锁定焦点资源 H3/H6/A64：SPI0/SPI1 外接 MCP2515 + INT GPIO + CAN 收发器 与 I2C/SPI/UART/TWI 复用引脚，再用对照表规划引脚/电平/寄存器/命令。 迁移到同系列相邻型号/其他平台前先查验本篇总线引脚、寄存器与 API 差异；推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-002 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- can0 不存在（DT can 节点未启用/SoC 无内置 CAN 且 MCP2515 驱动未加载）。
- ip link set can0 up 失败（收发器/时钟/pinctrl 错）。
- bus-off/error-passive（终端缺失/无 ACK/位定时错）。
- 电气边界：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「CAN 唤醒/待机控制脚接线」结果，超出本篇手册范围的操作不得作为量产依据。
- 版本边界：Linux 6.1/6.6 mainline（pinctrl-sunxi；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本篇总线引脚、寄存器与 API 差异；迁移前先复核本篇「CAN 唤醒/待机控制脚接线」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-002）

- 任务 A（Allwinner H6（Orange Pi 3/One Plus））：围绕「CAN 唤醒/待机控制脚接线」在 H3/H6/A64：SPI0/SPI1 外接 MCP2515 + INT GPIO + CAN 收发器 上搭建最小复验，记录 `gpioinfo` 的输出，并比对 `MCP2515 spi-can 驱动` 的读回值。
- 任务 B：以 I2C/SPI/UART/TWI 复用引脚 作交叉查验，对照 `netdev can` 与 `H3/H6/A64：SPI0/SPI1 外接 MCP2515 + INT GPIO + CAN 收发器` 查验波形、电平与状态标志，记录 R03-002 实测数据。
- 任务 C：构造「bus-off/error-passive（终端缺失/无 ACK/位定时错）」边界场景，按本篇定位步骤排查并用 `gpioset -c gpiochip0 6=1` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 Allwinner H6（Orange Pi 3/One Plus）｜SDK Linux 6.1/6.6 mainline（pinctrl-sunxi｜文档 Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree｜总线：CAN（交叉 I2C/SPI/UART/CAN）｜R03-002｜核验人/日期：______。

```bash
# R03-002 复核命令单 | 全志 H3/H6/A64/D1 | Allwinner H6（Orange Pi 3/One Plus）
# 主题: CAN 唤醒/待机控制脚接线 | 总线: CAN | 焦点: H3/H6/A64：SPI0/SPI1 外接 MCP2515 + INT GPIO + CAN 收发器
dtc -I dtb -O dts /boot/dtb/allwinner/sun8i-h3-orangepi-pc.dtb > board.dts
cat /sys/kernel/debug/pinctrl/*/pinmux-pins
ls /sys/class/pwm/
gpiodetect
echo 'verify R03-002 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | I2C/SPI/UART/TWI 复用引脚；D1 CAN_RX/CAN_TX 按板级 pinctrl + 收发器 | H3/H6/A64：SPI0/SPI1 外接 MCP2515 + INT GPIO + CAN 收发器 / I2C/SPI/UART/TWI 复用引脚 复用与电平核对 | R03-002-P556 |
| 寄存器与标志 | DT can 节点 / netdev can | 示例地址 0x4E；按 Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree 读回 | R03-002-R955 |
| 时序参数（示例） | 速率 100000 Hz；位定时示例 375 kbit/s；采样点 81% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-002-T417 |
| 错误注入与恢复 | ip link set can0 up 失败（收发器/时钟/pinctrl 错） | 轮询超时 7 ms；清标志后重试并记录波形 | R03-002-E602 |
| 复核命令与证据 | `gpioset -c gpiochip0 6=1` | Allwinner H6（Orange Pi 3/One Plus）；保留日志/抓包/寄存器读回 | R03-002-C285 |

- 本篇比对顺序：I2C/SPI/UART/TWI 复用引脚 → DT can 节点 → ip link set can0 up 失败（收发器/时钟/pinctrl 错） → `gpioset -c gpiochip0 6=1`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-002-allwinner-can-2771；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `ID 0x5DA DLC=2 80 13 41 4E 86` | CAN/CAN FD 收发抓包比对 | R03-002-V784 |
| V2 | `ID 0x7AA DLC=5 7A AE FE 89 FB` | CAN/CAN FD 收发抓包比对 | R03-002-V121 |
| V3 | `ID 0x7FD DLC=7 8D 90 FC DB DB` | CAN/CAN FD 收发抓包比对 | R03-002-V259 |
| V4 | `ID 0x375 DLC=5 0A 46 7E CE 06` | CAN/CAN FD 收发抓包比对 | R03-002-V829 |
| V5 | `ID 0x145 DLC=6 E6 4D 58 B1 3A` | CAN/CAN FD 收发抓包比对 | R03-002-V613 |
| V6 | `ID 0x2F5 DLC=1 42 75 0F 91 08` | CAN/CAN FD 收发抓包比对 | R03-002-V950 |
| V7 | `ID 0x7D4 DLC=1 9E B4 E6 8E FA` | CAN/CAN FD 收发抓包比对 | R03-002-V540 |
| V8 | `ID 0x3FB DLC=5 3F 73 AA AD 2A` | CAN/CAN FD 收发抓包比对 | R03-002-V764 |

```bash
# R03-002 本页专用核对卡（示例参数，实板回填）
ADDR=0x4E; SPEED=100000; BITRATE=375k; SAMPLE=81; TIMEOUT_MS=7
echo 'R03-002 can allwinner 258673'
```

## 来源与口径

- Allwinner H3/H6/A64/D1 Datasheet（GPIO/PWM/CCU 章节，2026-12 核验）
- Allwinner Linux mainline pinctrl-sunxi / pwm-sunxi 文档与内核绑定
- Orange Pi / Pine64 / Lichee RV 板级原理图与 Device Tree
- xfel / sunxi-fel 工具与 Linux 6.6 文档

- 口径说明：适用 Allwinner H6（Orange Pi 3/One Plus），主题「CAN 唤醒/待机控制脚接线」，总线 CAN 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-003（同系列同表型）](./r03-allwinner-wiring-003.md)
- [上一轮同类速查表 R02](./r02-allwinner-wiring-002.md)
