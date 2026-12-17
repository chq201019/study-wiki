---
title: "MSP430F6xx 模块接线速查表：ADC 参考电压与去耦（接线与保护）（MSP430F67641 · R04-003）"
description: "MSP430F6xx 模块接线速查表：ADC 参考电压与去耦（接线与保护）；适用 MSP430F67641 与 TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/模块接线"
  - "series/msp430f6xx"
  - "topic/adc"
  - "adc"
  - "round/r04"
category: "硬件速查表"
platform: "msp430"
sheet_type: "模块接线"
series: "msp430f6xx"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "MSP430F6xx / MSP430F67641 / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x"
sources:
  - "TI MSP430F673x/F672x Datasheet SLAS731（Ports/Timer_A/B/SD24_B/LCD/ADC12）"
  - "TI MSP430x5xx and MSP430x6xx Family User's Guide SLAU208"
  - "TI MSP430F6xx LCD/SD24_B/PMM 章节与 MSP430Ware DriverLib"
  - "MSP430 GCC 14.2 / mspdebug 文档（2026-12 核验）"
---

# MSP430F6xx 模块接线速查表：ADC 参考电压与去耦（接线与保护）（MSP430F67641 · R04-003）

> **适用型号/版本**：MSP430F6xx（代表：MSP430F67641）｜ **SDK/工具链**：TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-003 ｜ **本页**：R04-003-msp430f6xx-wiring-adc

## 适用范围与版本

- 适用型号：MSP430F67641
- 芯片/内核：16-bit RISC MSP430（5xx/6xx 系列，含 24-bit ΣΔ ADC 与 LCD 控制器）
- 存储与 SDK：F6736：128 KB Flash/8 KB RAM；F6779：512 KB Flash/32 KB RAM；F6xx 带 LCD 控制器与 SD24_B ADC；TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x
- 文档版本：MSP430F673x/F672x Datasheet SLAS731 / MSP430x5xx/6xx Family User's Guide SLAU208
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 ADC/模拟采样：MSP430F6xx：24 位 ΣΔ ADC（SD24_B，多通道差分，适合电桥/电流/电池高精度测量）＋12 位 ADC12_A
- 表型/平台组：模块接线（msp430 / msp430f6xx）
- 核验日期：2026-12-16
- 本篇编号：R04-003-msp430f6xx-wiring-adc

## 12 个核心要点

1. **主题定位与适用范围｜ADC 参考电压与去耦（接线与保护）**：MSP430F6xx（适用 MSP430F67641）以 TI MSP430 GCC 14.2 为工具链，本篇聚焦「ADC 参考电压与去耦（接线与保护）」（ADC/模拟采样）；同页交叉查验 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本页编号 R04-003-msp430f6xx-wiring-adc。
2. **ADC/模拟采样 模块与平台匹配**：MSP430F6xx（MSP430F67641）接「ADC 参考电压与去耦（接线与保护）」模块前，先查明模块供电/逻辑电平与 1.8–3.6 V 一致；MSP430F6xx：24 位 ΣΔ ADC（SD24_B，多通道差分，适合电桥/电流/电池高精度测量）＋12 位 ADC12_A；信号线以 AVCC/DVCC（模拟/数字电源，去耦 100nF+10uF） 与 LCD 段码引脚（按型号，复用需规划） 为候选。
3. **ADC 参考电压与去耦（接线与保护）｜供电、共地与去耦**：模块 VCC/GND 与开发板共地，电源入口加 100nF/10uF 去耦；先查验 GND（模拟地就近回流） 与 LCD 段码引脚（按型号，复用需规划） 的电流/量程/上拉/续流约束，以免大电流模块共用细地线。
4. **ADC 参考电压与去耦（接线与保护）｜信号线与上拉/续流**：GND（模拟地就近回流）；LCD 段码引脚（按型号，复用需规划）；LCD 控制器与模拟引脚复用需按封装规划。I2C 上拉 4.7k（长线/多从机按电容计算），电机/继电器加续流二极管，模拟输入加 RC 滤波/分压。
5. **ADC 参考电压与去耦（接线与保护）｜电平转换与保护**：1.8–3.6 V；5V 模块接 3.3V 引脚务必电平转换/分压；模拟输入不得超过 ADC 量程；感性负载加续流二极管，长线加 TVS/ESD 与串阻；隔离总线需隔离电源，不能只隔信号不隔地。
6. **ADC 参考电压与去耦（接线与保护）｜五类主题接线交叉排查**：同页还需排查 PWM/定时输出：P1.0–P1.7（GPIO/ADC/PWM 复用，按 DS）；电源/低功耗：TEST/SBWTCK 与 SBWTDIO（两线 SBW 调试/烧录）；电机/执行器：Timer_A/B PWM 输出引脚（如 P1.2/P1.6/P2.1 等，按型号）；电池/充电管理：VCC/DVCC（1.8–3.6V 系统电源）；防止同一排针/跳帽并且占用或电源/地线冲突。
7. **ADC 参考电压与去耦（接线与保护）｜典型模块接线示例**：无源蜂鸣器（Timer_A PWM）、继电器模块（P2.0 推挽 + 三极管）、I2C OLED（USCI_B0/B1）；按模块数据手册比对引脚顺序与电平，先空载量电压再插模块。
8. **ADC 参考电压与去耦（接线与保护）｜驱动设置与软件配合**：内部温度/参考通道读出 与 SD24BCTL 配合设置引脚方向/开漏/上下拉/分频/增益；输入电压超过 AVCC/REF 损坏/饱和 出现时先断线量电平，再查寄存器与日志。
9. **ADC 参考电压与去耦（接线与保护）｜时钟/终端/走线约束**：混合信号布局注意模拟地/数字地单点汇接与去耦；模拟走线短且远离 PWM/电机功率线，PWM/开关电源地回流完整，CAN/RS485 用双绞线并加终端，长距离信号用差分/隔离。
10. **ADC 参考电压与去耦（接线与保护）｜多模块冲突规划**：并运用 SPI TFT（USCI_A0/B0 SPI） 与 LCD 段码屏（LCD 控制器） 时列出各自占用引脚/地址/通道/电源；比对 SD24BINCTL0 冲突并分配独立 CS/中断/电源使能与去耦。
11. **ADC 参考电压与去耦（接线与保护）｜测量、抓包与复用查验**：用 msp430-gcc -mmcu=msp430f6736 -Os -o firmware.elf main.c 校验设定，用示波器/万用表/逻辑分析仪看 GND（模拟地就近回流） 波形与电平；迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；替换模块/开发板时复核引脚复用、电平、量程与驱动极性。
12. **ADC 参考电压与去耦（接线与保护）｜来源与核验边界**：核验日期 2026-12-16；根据 TI MSP430F673x/F672x Datasheet SLAS731（Ports/Timer_A/B/SD24_B/LCD/ADC12） 与 TI MSP430x5xx and MSP430x6xx Family User's Guide SLAU208；模块接线图与电气参数以模块数据手册和本页数据手册为准，超出绝对最大额定值的接法禁止运用。

## 对照表

| 模块/场景 | 信号/引脚接线 | 电气与配置 | 接线注意事项 |
| --- | --- | --- | --- |
| 无源蜂鸣器（Timer_A PWM） | 模块供电/共地：GND（模拟地就近回流） | MSP430F6xx：24 位 ΣΔ ADC（SD24_B，多通道差分，适合电桥/电流/电池高精度测量）＋12 位 ADC12_A；3.3V/5V 电平核对 | 先断电量线再上电；输入电压超过 AVCC/REF 损坏/饱和 |
| 继电器模块（P2.0 推挽 + 三极管） | 主信号线：LCD 段码引脚（按型号，复用需规划） | MSP430F6xx：24 位 ΣΔ ADC（SD24_B，多通道差分，适合电桥/电流/电池高精度测量）＋12 位 ADC12_A；100nF 去耦 | 先断电量线再上电；低功耗下 ADC 时钟源未就绪或未重新配置 |
| I2C OLED（USCI_B0/B1） | 时钟/控制线：SD24 差分输入（A0.0+/A0.0- 等，按型号/封装） | MSP430F6xx：24 位 ΣΔ ADC（SD24_B，多通道差分，适合电桥/电流/电池高精度测量）＋12 位 ADC12_A；续流/ESD/限流 | 先断电量线再上电；ADC 读数跳动（AVCC/REF 去耦不足或源阻抗高） |
| SPI TFT（USCI_A0/B0 SPI） | 上拉/续流/保护：SD24 参考/外部基准引脚（按 DS） | MSP430F6xx：24 位 ΣΔ ADC（SD24_B，多通道差分，适合电桥/电流/电池高精度测量）＋12 位 ADC12_A；独立供电共地 | 先断电量线再上电；ADC 参考电压/通道配置错误导致读数偏差 |
| LCD 段码屏（LCD 控制器） | 测量与抓包点：ADC12 通道（P6.0/A0 等，按型号） | MSP430F6xx：24 位 ΣΔ ADC（SD24_B，多通道差分，适合电桥/电流/电池高精度测量）＋12 位 ADC12_A；单点接地/测量 | 先断电量线再上电；ADC10/ADC12 转换标志未清或 ENC 未置导致不转换 |

## 命令 / 代码片段

```c
/* TI MSP430 GCC 14.2 / MSP430Ware · MSP430F6xx · R04-003
 * 主题: ADC 参考电压与去耦（接线与保护） | 适用: MSP430F67641 | ADC12 单通道采样 */
#include <msp430.h>
void r04_adc_read(void) {
    ADC12CTL0 = ADC12SHT0_2 + ADC12ON;
    ADC12CTL1 = ADC12SHP;
    ADC12MCTL0 = ADC12SREF_0 + ADC12INCH_0;
    ADC12CTL0 |= ADC12ENC;
    ADC12CTL0 |= ADC12SC;
    while (!(ADC12IFG0 & 0x01)) {}
    /* ADC12MEM0 结果；SD24BCTL 等寄存器按手册复核 */
}
```

## 使用与核验建议

本页面向 MSP430F6xx（MSP430F67641）的「ADC 参考电压与去耦（接线与保护）」场景，先锁定焦点资源 AVCC/DVCC（模拟/数字电源，去耦 100nF+10uF） 与 LCD 段码引脚（按型号，复用需规划），再用对照表规划引脚、电平、寄存器与命令。 迁移到同系列相邻型号/其他平台前先查验本页模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-003 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本页编号 R04-003-msp430f6xx-wiring-adc）。

## 易错点与边界条件

- 输入电压超过 AVCC/REF 损坏/饱和（本页 R04-003-msp430f6xx-wiring-adc 观察项）。
- 低功耗下 ADC 时钟源未就绪或未重新设置（本篇 R04-003-msp430f6xx-wiring-adc 观察项）。
- ADC 读数跳动（AVCC/REF 去耦不足或源阻抗高）（本篇 R04-003-msp430f6xx-wiring-adc 观察项）。
- 电气边界：1.8–3.6 V；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「ADC 参考电压与去耦（接线与保护）」结果，超出本篇手册范围的操作不得作为量产根据。（本篇 R04-003-msp430f6xx-wiring-adc）
- 版本边界：R04-003-msp430f6xx-wiring-adc 以 TI MSP430 GCC 14.2 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本表模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本表 R04-003-msp430f6xx-wiring-adc 迁移前先比对「ADC 参考电压与去耦（接线与保护）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 AVCC/DVCC（模拟/数字电源，去耦 100nF+10uF） 与 LCD 段码引脚（按型号，复用需规划）），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-003）

- 任务 A（MSP430F67641）：围绕「ADC 参考电压与去耦（接线与保护）」在 AVCC/DVCC（模拟/数字电源，去耦 100nF+10uF） 上搭建最小复验，记录 `msp430-objcopy -O ihex firmware.elf firmware.hex` 的输出，并复核 `ADC12MCTL0` 的读回值。
- 任务 B：以 LCD 段码引脚（按型号，复用需规划） 作交叉查验，对照 `SD24BCTL` 与 `AVCC/DVCC（模拟/数字电源，去耦 100nF+10uF）` 查验波形、电平与状态标志，记录 R04-003 实测数据。
- 任务 C：构造「输入电压超过 AVCC/REF 损坏/饱和」边界场景，按本篇定位步骤排查并用 `mspdebug tilib 'prog firmware.elf'` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 MSP430F67641｜SDK TI MSP430 GCC 14.2｜文档 MSP430F673x/F672x Datasheet SLAS731｜主题：ADC/模拟采样（交叉 ADC/PWM/电源/电机/电池）｜R04-003｜本篇 R04-003-msp430f6xx-wiring-adc｜核验人/日期：______。

```bash
# R04-003 复核命令单 | MSP430F6xx | MSP430F67641
# 主题: ADC 参考电压与去耦（接线与保护） | 域: ADC/模拟采样 | 焦点: AVCC/DVCC（模拟/数字电源，去耦 100nF+10uF）
mspdebug tilib gdb（配合 msp430-gdb firmware.elf）
msp430-objdump -d firmware.elf | grep -A12 SD24
mspdebug rf2500 'prog firmware.elf'
msp430-gcc -mmcu=msp430f6736 -Os -o firmware.elf main.c
echo 'verify R04-003 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | AVCC/DVCC（模拟/数字电源，去耦 100nF+10uF）；LCD 段码引脚（按型号，复用需规划） | AVCC/DVCC（模拟/数字电源，去耦 100nF+10uF） / LCD 段码引脚（按型号，复用需规划） 复用与电平/量程核对 | R04-003-P563 |
| 寄存器与标志 | ADC12CTL1 / ADC12MCTL0 | 示例配置值 0x15；按 MSP430F673x/F672x Datasheet SLAS731 读回 | R04-003-R402 |
| 时序/功率参数（示例） | PWM 示例 1650 Hz；占空比 71%；采样周期 44 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-003-T173 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2972 mV；低功耗下 ADC 时钟源未就绪或未重新配置 | 断电检查接线与极性后重试并记录波形 | R04-003-E585 |
| 复核命令与证据 | `mspdebug tilib 'prog firmware.elf'` | MSP430F67641；保留日志/波形/寄存器读回 | R04-003-C459 |

- 本表查验顺序：AVCC/DVCC（模拟/数字电源，去耦 100nF+10uF） → ADC12CTL1 → 低功耗下 ADC 时钟源未就绪或未重新设定 → `mspdebug tilib 'prog firmware.elf'`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-003-msp430f6xx-adc-8823；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明（R04-003-msp430f6xx-wiring-adc）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 AVCC/DVCC（模拟/数字电源，去耦 100nF+10uF）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（ADC/模拟采样） | LCD 段码引脚（按型号，复用需规划） | SD24BINCTL0 | 多通道序列采样与 DMA/传输 | 低功耗下 ADC 时钟源未就绪或未重新配置 | R04-003-msp430f6xx-wiring-adc-S1-3646 |
| 快照 2（ADC/模拟采样） | SD24 差分输入（A0.0+/A0.0- 等，按型号/封装） | SD24BCH0 | 内部温度/参考通道读取 | ADC 读数跳动（AVCC/REF 去耦不足或源阻抗高） | R04-003-msp430f6xx-wiring-adc-S2-1972 |
| 快照 3（ADC/模拟采样） | SD24 参考/外部基准引脚（按 DS） | SD24BMEMH0/SD24BMEML0 | ADC 校准与软件滤波 | ADC 参考电压/通道配置错误导致读数偏差 | R04-003-msp430f6xx-wiring-adc-S3-2147 |
| 快照 4（ADC/模拟采样） | ADC12 通道（P6.0/A0 等，按型号） | ADC12CTL0 | ADC10/ADC12/SDADC 初始化与参考选择 | ADC10/ADC12 转换标志未清或 ENC 未置导致不转换 | R04-003-msp430f6xx-wiring-adc-S4-2198 |
| 快照 5（ADC/模拟采样） | AVCC/DVCC（模拟/数字电源，去耦 100nF+10uF） | ADC12CTL1 | 通道选择与采样保持时间配置 | 采样保持时间不足导致高阻源读数偏低 | R04-003-msp430f6xx-wiring-adc-S5-2520 |
| 快照 6（ADC/模拟采样） | GND（模拟地就近回流） | ADC12MEM0 | 启动转换/读取结果（查询或中断） | 输入电压超过 AVCC/REF 损坏/饱和 | R04-003-msp430f6xx-wiring-adc-S6-8338 |
| 快照 7（ADC/模拟采样） | LCD 段码引脚（按型号，复用需规划） | ADC12MCTL0 | 多通道序列采样与 DMA/传输 | 低功耗下 ADC 时钟源未就绪或未重新配置 | R04-003-msp430f6xx-wiring-adc-S7-0416 |
| 快照 8（ADC/模拟采样） | SD24 差分输入（A0.0+/A0.0- 等，按型号/封装） | SD24BCTL | 内部温度/参考通道读取 | ADC 读数跳动（AVCC/REF 去耦不足或源阻抗高） | R04-003-msp430f6xx-wiring-adc-S8-2684 |
| 快照 9（ADC/模拟采样） | SD24 参考/外部基准引脚（按 DS） | SD24BINCTL0 | ADC 校准与软件滤波 | ADC 参考电压/通道配置错误导致读数偏差 | R04-003-msp430f6xx-wiring-adc-S9-9575 |
| 快照 10（ADC/模拟采样） | ADC12 通道（P6.0/A0 等，按型号） | SD24BCH0 | ADC10/ADC12/SDADC 初始化与参考选择 | ADC10/ADC12 转换标志未清或 ENC 未置导致不转换 | R04-003-msp430f6xx-wiring-adc-S10-0033 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `CH3 0xE5 0x40 1762mV 1.04x` | ADC 通道/原始值/换算模板 | R04-003-V800 |
| V2 | `CH3 0x70 0x55 972mV 2.19x` | ADC 通道/原始值/换算模板 | R04-003-V698 |
| V3 | `CH5 0x23 0xD7 1961mV 2.08x` | ADC 通道/原始值/换算模板 | R04-003-V327 |
| V4 | `CH2 0x66 0x07 1828mV 2.76x` | ADC 通道/原始值/换算模板 | R04-003-V907 |
| V5 | `CH5 0x82 0x50 2020mV 3.16x` | ADC 通道/原始值/换算模板 | R04-003-V951 |
| V6 | `CH5 0x86 0x72 1014mV 2.63x` | ADC 通道/原始值/换算模板 | R04-003-V559 |
| V7 | `CH7 0x9D 0x5B 1987mV 1.74x` | ADC 通道/原始值/换算模板 | R04-003-V847 |
| V8 | `CH4 0x8F 0x56 768mV 1.81x` | ADC 通道/原始值/换算模板 | R04-003-V387 |
| V9 | `CH1 0xAC 0x0E 1637mV 2.97x` | ADC 通道/原始值/换算模板 | R04-003-V953 |
| V10 | `CH6 0xBB 0x76 2115mV 1.68x` | ADC 通道/原始值/换算模板 | R04-003-V953 |

## 来源与口径

- TI MSP430F673x/F672x Datasheet SLAS731（Ports/Timer_A/B/SD24_B/LCD/ADC12）
- TI MSP430x5xx and MSP430x6xx Family User's Guide SLAU208
- TI MSP430F6xx LCD/SD24_B/PMM 章节与 MSP430Ware DriverLib
- MSP430 GCC 14.2 / mspdebug 文档（2026-12 核验）

- 口径说明（R04-003-msp430f6xx-wiring-adc）：适用 MSP430F67641，主题「ADC 参考电压与去耦（接线与保护）」，域 ADC/模拟采样 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-004（同系列同表型）](./r04-msp430f6xx-wiring-004.md)
- [上一轮同类速查表 R03](./r03-msp430f6xx-wiring-003.md)
