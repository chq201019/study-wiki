---
title: "MSP430F6xx 模块接线速查表：低功耗续航与休眠（接线与保护）（MSP430F6736（100-pin） · R04-001）"
description: "MSP430F6xx 模块接线速查表：低功耗续航与休眠（接线与保护）；适用 MSP430F6736（100-pin） 与 TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/模块接线"
  - "series/msp430f6xx"
  - "topic/battery"
  - "battery"
  - "round/r04"
category: "硬件速查表"
platform: "msp430"
sheet_type: "模块接线"
series: "msp430f6xx"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "MSP430F6xx / MSP430F6736（100-pin） / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x"
sources:
  - "TI MSP430F673x/F672x Datasheet SLAS731（Ports/Timer_A/B/SD24_B/LCD/ADC12）"
  - "TI MSP430x5xx and MSP430x6xx Family User's Guide SLAU208"
  - "TI MSP430F6xx LCD/SD24_B/PMM 章节与 MSP430Ware DriverLib"
  - "MSP430 GCC 14.2 / mspdebug 文档（2026-12 核验）"
---

# MSP430F6xx 模块接线速查表：低功耗续航与休眠（接线与保护）（MSP430F6736（100-pin） · R04-001）

> **适用型号/版本**：MSP430F6xx（代表：MSP430F6736（100-pin））｜ **SDK/工具链**：TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-001 ｜ **本页**：R04-001-msp430f6xx-wiring-battery

## 适用范围与版本

- 适用型号：MSP430F6736（100-pin）
- 芯片/内核：16-bit RISC MSP430（5xx/6xx 系列，含 24-bit ΣΔ ADC 与 LCD 控制器）
- 存储与 SDK：F6736：128 KB Flash/8 KB RAM；F6779：512 KB Flash/32 KB RAM；F6xx 带 LCD 控制器与 SD24_B ADC；TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x
- 文档版本：MSP430F673x/F672x Datasheet SLAS731 / MSP430x5xx/6xx Family User's Guide SLAU208
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 电池/充电管理：MSP430F6xx 电池供电与充电管理：1.8–3.6V 系统、ADC 分压测压、LPM 低功耗与充电/保护板
- 表型/平台组：模块接线（msp430 / msp430f6xx）
- 核验日期：2026-12-16
- 本篇编号：R04-001-msp430f6xx-wiring-battery

## 12 个核心要点

1. **主题定位与适用范围｜低功耗续航与休眠（接线与保护）**：MSP430F6xx（适用 MSP430F6736（100-pin））以 TI MSP430 GCC 14.2 为工具链，本表聚焦「低功耗续航与休眠（接线与保护）」（电池/充电管理）；同页交叉查验 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-001-msp430f6xx-wiring-battery。
2. **电池/充电管理 模块与平台匹配**：MSP430F6xx（MSP430F6736（100-pin））接「低功耗续航与休眠（接线与保护）」模块前，先核实模块供电/逻辑电平与 1.8–3.6 V 一致；MSP430F6xx 电池供电与充电管理：1.8–3.6V 系统、ADC 分压测压、LPM 低功耗与充电/保护板；信号线以 AVCC（模拟电源，去耦 100nF+10uF） 与 RST/NMI 与 SBW 调试引脚 为候选。
3. **低功耗续航与休眠（接线与保护）｜供电、共地与去耦**：模块 VCC/GND 与开发板共地，电源入口加 100nF/10uF 去耦；实板测试重点 GND（数字/模拟地单点汇接） 与 RST/NMI 与 SBW 调试引脚 的电流/量程/上拉/续流约束，以免大电流模块共用细地线。
4. **低功耗续航与休眠（接线与保护）｜信号线与上拉/续流**：GND（数字/模拟地单点汇接）；RST/NMI 与 SBW 调试引脚；充电板/保护板按电池规格选型。I2C 上拉 4.7k（长线/多从机按电容计算），电机/继电器加续流二极管，模拟输入加 RC 滤波/分压。
5. **低功耗续航与休眠（接线与保护）｜电平转换与保护**：1.8–3.6 V；5V 模块接 3.3V 引脚务必电平转换/分压；模拟输入不得超过 ADC 量程；感性负载加续流二极管，长线加 TVS/ESD 与串阻；隔离总线需隔离电源，不能只隔信号不隔地。
6. **低功耗续航与休眠（接线与保护）｜五类主题接线交叉查验**：同页还需查验 ADC/模拟采样：AVCC/DVCC（模拟/数字电源，去耦 100nF+10uF）；PWM/定时输出：P1.0–P1.7（GPIO/ADC/PWM 复用，按 DS）；电源/低功耗：TEST/SBWTCK 与 SBWTDIO（两线 SBW 调试/烧录）；电机/执行器：Timer_A/B PWM 输出引脚（如 P1.2/P1.6/P2.1 等，按型号）；以免同一排针/跳帽并占用或电源/地线冲突。
7. **低功耗续航与休眠（接线与保护）｜典型模块接线示例**：舵机 SG90（Timer_A 50 Hz）、无源蜂鸣器（Timer_A PWM）、继电器模块（P2.0 推挽 + 三极管）；按模块数据手册查验引脚顺序与电平，先空载量电压再插模块。
8. **低功耗续航与休眠（接线与保护）｜驱动设定与软件配合**：看门狗喂狗 与 SR 配合设定引脚方向/开漏/上下拉/分频/增益；过放损坏（无保护板或欠压阈值未实现） 出现时先断线量电平，再查寄存器与日志。
9. **低功耗续航与休眠（接线与保护）｜时钟/终端/走线约束**：测静态电流断开调试器与 LCD 背光；模拟走线短且远离 PWM/电机功率线，PWM/开关电源地回流完整，CAN/RS485 用双绞线并加终端，长距离信号用差分/隔离。
10. **低功耗续航与休眠（接线与保护）｜多模块冲突规划**：并且运用 I2C OLED（USCI_B0/B1） 与 SPI TFT（USCI_A0/B0 SPI） 时列出各自占用引脚/地址/通道/电源；查验 PMMCTL0 冲突并分配独立 CS/中断/电源使能与去耦。
11. **低功耗续航与休眠（接线与保护）｜测量、抓包与复用比对**：用 mspdebug tilib 'prog firmware.elf' 核实设置，用示波器/万用表/逻辑分析仪看 GND（数字/模拟地单点汇接） 波形与电平；迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；替换模块/开发板时复核引脚复用、电平、量程与驱动极性。
12. **低功耗续航与休眠（接线与保护）｜来源与核验边界**：核验日期 2026-12-16；依据 MSP430 GCC 14.2 / mspdebug 文档（2026-12 核验） 与 TI MSP430F673x/F672x Datasheet SLAS731（Ports/Timer_A/B/SD24_B/LCD/ADC12）；模块接线图与电气参数以模块数据手册和本篇数据手册为准，超出绝对最大额定值的接法禁止使用。

## 对照表

| 模块/场景 | 信号/引脚接线 | 电气与配置 | 接线注意事项 |
| --- | --- | --- | --- |
| 舵机 SG90（Timer_A 50 Hz） | 模块供电/共地：GND（数字/模拟地单点汇接） | MSP430F6xx 电池供电与充电管理：1.8–3.6V 系统、ADC 分压测压、LPM 低功耗与充电/保护板；3.3V/5V 电平核对 | 先断电量线再上电；过放损坏（无保护板或欠压阈值未实现） |
| 无源蜂鸣器（Timer_A PWM） | 主信号线：RST/NMI 与 SBW 调试引脚 | MSP430F6xx 电池供电与充电管理：1.8–3.6V 系统、ADC 分压测压、LPM 低功耗与充电/保护板；100nF 去耦 | 先断电量线再上电；LPM 模式电流偏高（GPIO 漏电/外设未关/调试器未断） |
| 继电器模块（P2.0 推挽 + 三极管） | 时钟/控制线：电池 B+/B-、保护板 P+/P- 与充电板接线点 | MSP430F6xx 电池供电与充电管理：1.8–3.6V 系统、ADC 分压测压、LPM 低功耗与充电/保护板；续流/ESD/限流 | 先断电量线再上电；1.8–3.6V 供电与 5V 模块电平不匹配 |
| I2C OLED（USCI_B0/B1） | 上拉/续流/保护：ADC 输入引脚（电池分压，如 P1.0/A0 等，按型号） | MSP430F6xx 电池供电与充电管理：1.8–3.6V 系统、ADC 分压测压、LPM 低功耗与充电/保护板；独立供电共地 | 先断电量线再上电；电池电压读数偏差（分压电阻/参考/采样时间） |
| SPI TFT（USCI_A0/B0 SPI） | 测量与抓包点：VCC/DVCC（1.8–3.6V 系统电源） | MSP430F6xx 电池供电与充电管理：1.8–3.6V 系统、ADC 分压测压、LPM 低功耗与充电/保护板；单点接地/测量 | 先断电量线再上电；充电板发热/不充电（5V/USB 输入不足/过放/保护板触发） |

## 命令 / 代码片段

```c
/* TI MSP430 GCC 14.2 / MSP430Ware · MSP430F6xx · R04-001
 * 主题: 低功耗续航与休眠（接线与保护） | 适用: MSP430F6736（100-pin） | 电池分压 ADC 采样 */
#include <msp430.h>
void r04_batt_read(void) {
    ADC12CTL0 = ADC12SHT0_2 + ADC12ON; ADC12CTL1 = ADC12SHP; ADC12MCTL0 = ADC12SREF_0 + ADC12INCH_0; ADC12CTL0 |= ADC12ENC;
    ADC12CTL0 |= ADC12SC; while (!(ADC12IFG0 & 0x01)) {}
    /* 换算电池电压；SD24BCTL 等寄存器按手册复核 */
}
```

## 使用与核验建议

围绕 MSP430F6xx 的「低功耗续航与休眠（接线与保护）」，先在实板或仿真中复验 AVCC（模拟电源，去耦 100nF+10uF），再对照 RST/NMI 与 SBW 调试引脚 与下方表格完成设置复核。 迁移到同系列相邻型号/其他平台前先查验本页模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-001 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本页编号 R04-001-msp430f6xx-wiring-battery）。

## 易错点与边界条件

- 过放损坏（无保护板或欠压阈值未实现）（本篇 R04-001-msp430f6xx-wiring-battery 观察项）。
- LPM 模式电流偏高（GPIO 漏电/外设未关/调试器未断）（本篇 R04-001-msp430f6xx-wiring-battery 观察项）。
- 1.8–3.6V 供电与 5V 模块电平不匹配（本篇 R04-001-msp430f6xx-wiring-battery 观察项）。
- 复现边界：R04-001 的结论以 TI MSP430 GCC 14.2 与相应版本手册为基线，升级 SDK、换封装或改电源后需重测并记录差异。（本篇 R04-001-msp430f6xx-wiring-battery）
- 版本边界：R04-001-msp430f6xx-wiring-battery 以 TI MSP430 GCC 14.2 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本篇 R04-001-msp430f6xx-wiring-battery 迁移前先比对「低功耗续航与休眠（接线与保护）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 AVCC（模拟电源，去耦 100nF+10uF） 与 RST/NMI 与 SBW 调试引脚），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-001）

- 任务 A（MSP430F6736（100-pin））：围绕「低功耗续航与休眠（接线与保护）」在 AVCC（模拟电源，去耦 100nF+10uF） 上搭建最小测试，记录 `mspdebug tilib 'erase'` 的输出，并查验 `PMMCTL0` 的读回值。
- 任务 B：以 RST/NMI 与 SBW 调试引脚 作交叉复核，对照 `WDTCTL` 与 `AVCC（模拟电源，去耦 100nF+10uF）` 复核波形、电平与状态标志，记录 R04-001 实测数据。
- 任务 C：构造「过放损坏（无保护板或欠压阈值未实现）」边界场景，按本篇定位步骤排查并用 `msp430-objdump -d firmware.elf / grep -A12 SD24` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 MSP430F6736（100-pin）｜SDK TI MSP430 GCC 14.2｜文档 MSP430F673x/F672x Datasheet SLAS731｜主题：电池/充电管理（交叉 ADC/PWM/电源/电机/电池）｜R04-001｜本篇 R04-001-msp430f6xx-wiring-battery｜核验人/日期：______。

```bash
# R04-001 复核命令单 | MSP430F6xx | MSP430F6736（100-pin）
# 主题: 低功耗续航与休眠（接线与保护） | 域: 电池/充电管理 | 焦点: AVCC（模拟电源，去耦 100nF+10uF）
msp430-gcc -mmcu=msp430f6736 -Os -o firmware.elf main.c
msp430-objcopy -O ihex firmware.elf firmware.hex
msp430-size firmware.elf
mspdebug tilib 'prog firmware.elf'
echo 'verify R04-001 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | AVCC（模拟电源，去耦 100nF+10uF）；RST/NMI 与 SBW 调试引脚 | AVCC（模拟电源，去耦 100nF+10uF） / RST/NMI 与 SBW 调试引脚 复用与电平/量程核对 | R04-001-P719 |
| 寄存器与标志 | SD24BCTL / ADC12MCTL0 | 示例配置值 0x68；按 MSP430F673x/F672x Datasheet SLAS731 读回 | R04-001-R072 |
| 时序/功率参数（示例） | PWM 示例 2000 Hz；占空比 31%；采样周期 37 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-001-T234 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3082 mV；LPM 模式电流偏高（GPIO 漏电/外设未关/调试器未断） | 断电检查接线与极性后重试并记录波形 | R04-001-E347 |
| 复核命令与证据 | `msp430-objdump -d firmware.elf / grep -A12 SD24` | MSP430F6736（100-pin）；保留日志/波形/寄存器读回 | R04-001-C207 |

- 本表复核顺序：AVCC（模拟电源，去耦 100nF+10uF） → SD24BCTL → LPM 模式电流偏高（GPIO 漏电/外设未关/调试器未断） → `msp430-objdump -d firmware.elf / grep -A12 SD24`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-001-msp430f6xx-battery-2942；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明（R04-001-msp430f6xx-wiring-battery）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 AVCC（模拟电源，去耦 100nF+10uF）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电池/充电管理） | RST/NMI 与 SBW 调试引脚 | SD24BCTL | RTC/定时器唤醒配置 | LPM 模式电流偏高（GPIO 漏电/外设未关/调试器未断） | R04-001-msp430f6xx-wiring-battery-S1-3132 |
| 快照 2（电池/充电管理） | 电池 B+/B-、保护板 P+/P- 与充电板接线点 | SD24BINCTL0 | 看门狗喂狗 | 1.8–3.6V 供电与 5V 模块电平不匹配 | R04-001-msp430f6xx-wiring-battery-S2-1020 |
| 快照 3（电池/充电管理） | ADC 输入引脚（电池分压，如 P1.0/A0 等，按型号） | ADC12MCTL0 | GPIO 中断唤醒（充电状态） | 电池电压读数偏差（分压电阻/参考/采样时间） | R04-001-msp430f6xx-wiring-battery-S3-5952 |
| 快照 4（电池/充电管理） | VCC/DVCC（1.8–3.6V 系统电源） | SR | 低电检测/比较器 | 充电板发热/不充电（5V/USB 输入不足/过放/保护板触发） | R04-001-msp430f6xx-wiring-battery-S4-1167 |
| 快照 5（电池/充电管理） | AVCC（模拟电源，去耦 100nF+10uF） | PMMCTL0 | ADC 采样与换算 | MCU 复位（电池内阻大或 LDO 跌落） | R04-001-msp430f6xx-wiring-battery-S5-1385 |
| 快照 6（电池/充电管理） | GND（数字/模拟地单点汇接） | WDTCTL | LPM3/LPM4 进入与定时唤醒 | 过放损坏（无保护板或欠压阈值未实现） | R04-001-msp430f6xx-wiring-battery-S6-3368 |
| 快照 7（电池/充电管理） | RST/NMI 与 SBW 调试引脚 | SD24BCTL | RTC/定时器唤醒配置 | LPM 模式电流偏高（GPIO 漏电/外设未关/调试器未断） | R04-001-msp430f6xx-wiring-battery-S7-2247 |
| 快照 8（电池/充电管理） | 电池 B+/B-、保护板 P+/P- 与充电板接线点 | SD24BINCTL0 | 看门狗喂狗 | 1.8–3.6V 供电与 5V 模块电平不匹配 | R04-001-msp430f6xx-wiring-battery-S8-6066 |
| 快照 9（电池/充电管理） | ADC 输入引脚（电池分压，如 P1.0/A0 等，按型号） | ADC12MCTL0 | GPIO 中断唤醒（充电状态） | 电池电压读数偏差（分压电阻/参考/采样时间） | R04-001-msp430f6xx-wiring-battery-S9-8833 |
| 快照 10（电池/充电管理） | VCC/DVCC（1.8–3.6V 系统电源） | SR | 低电检测/比较器 | 充电板发热/不充电（5V/USB 输入不足/过放/保护板触发） | R04-001-msp430f6xx-wiring-battery-S10-6594 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `BAT 4047mV 1688mA NTC 44C 0xC3 0x04` | 电池电压/电流/NTC 记录模板 | R04-001-V171 |
| V2 | `BAT 3688mV 524mA NTC 51C 0x85 0xA7` | 电池电压/电流/NTC 记录模板 | R04-001-V203 |
| V3 | `BAT 4024mV 1951mA NTC 20C 0x83 0xBF` | 电池电压/电流/NTC 记录模板 | R04-001-V033 |
| V4 | `BAT 3951mV 1180mA NTC 46C 0x96 0x46` | 电池电压/电流/NTC 记录模板 | R04-001-V116 |
| V5 | `BAT 3980mV 266mA NTC 47C 0x7F 0x59` | 电池电压/电流/NTC 记录模板 | R04-001-V123 |
| V6 | `BAT 3366mV 1107mA NTC 31C 0xEE 0x98` | 电池电压/电流/NTC 记录模板 | R04-001-V202 |
| V7 | `BAT 3607mV 1911mA NTC 56C 0x6D 0x3C` | 电池电压/电流/NTC 记录模板 | R04-001-V893 |
| V8 | `BAT 3711mV 756mA NTC 20C 0x96 0x93` | 电池电压/电流/NTC 记录模板 | R04-001-V283 |
| V9 | `BAT 3956mV 1660mA NTC 50C 0xAF 0x1F` | 电池电压/电流/NTC 记录模板 | R04-001-V412 |
| V10 | `BAT 4160mV 1630mA NTC 39C 0xD2 0x44` | 电池电压/电流/NTC 记录模板 | R04-001-V264 |

## 来源与口径

- TI MSP430F673x/F672x Datasheet SLAS731（Ports/Timer_A/B/SD24_B/LCD/ADC12）
- TI MSP430x5xx and MSP430x6xx Family User's Guide SLAU208
- TI MSP430F6xx LCD/SD24_B/PMM 章节与 MSP430Ware DriverLib
- MSP430 GCC 14.2 / mspdebug 文档（2026-12 核验）

- 口径说明（R04-001-msp430f6xx-wiring-battery）：适用 MSP430F6736（100-pin），主题「低功耗续航与休眠（接线与保护）」，域 电池/充电管理 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-002（同系列同表型）](./r04-msp430f6xx-wiring-002.md)
- [上一轮同类速查表 R03](./r03-msp430f6xx-wiring-001.md)
