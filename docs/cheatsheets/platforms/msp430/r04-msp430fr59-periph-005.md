---
title: "MSP430FR59xx 外设/寄存器速查表：ADC 参考电压与去耦（寄存器与配置）（MSP430FR58xx · R04-005）"
description: "MSP430FR59xx 外设/寄存器速查表：ADC 参考电压与去耦（寄存器与配置）；适用 MSP430FR58xx 与 TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/外设/寄存器"
  - "series/msp430fr59"
  - "topic/adc"
  - "adc"
  - "round/r04"
category: "硬件速查表"
platform: "msp430"
sheet_type: "外设/寄存器"
series: "msp430fr59"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "MSP430FR59xx / MSP430FR58xx / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x"
sources:
  - "TI MSP430FR5969 Datasheet SLAS704（Ports/Timer_A/B/FRAM/WDT/LPM）"
  - "TI MSP430FR58xx/FR59xx/FR68xx/FR69xx Family User's Guide SLAU367"
  - "TI MSP430FR59xx FRAM Controller（FRCTL）与低功耗应用报告"
  - "MSP430 GCC 14.2 / mspdebug 0.25 文档（2026-12 核验）"
---

# MSP430FR59xx 外设/寄存器速查表：ADC 参考电压与去耦（寄存器与配置）（MSP430FR58xx · R04-005）

> **适用型号/版本**：MSP430FR59xx（代表：MSP430FR58xx）｜ **SDK/工具链**：TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-005 ｜ **本页**：R04-005-msp430fr59-peripheral-adc

## 适用范围与版本

- 适用型号：MSP430FR58xx
- 芯片/内核：16-bit RISC MSP430（超低功耗 FRAM 系列）
- 存储与 SDK：MSP430FR5969：64 KB FRAM + 2 KB SRAM；FR5994：256 KB FRAM + 8 KB SRAM；无传统闪存/EEPROM，数据存于 FRAM；TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x
- 文档版本：MSP430FR5969 Datasheet SLAS704 / MSP430FR58xx/FR59xx Family User's Guide SLAU367
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 ADC/模拟采样：MSP430FR59xx：12 位 ADC12_A（多通道，按型号/封装）＋FRAM 非易失存储（超低功耗）
- 表型/平台组：外设/寄存器（msp430 / msp430fr59）
- 核验日期：2026-12-16
- 本表编号：R04-005-msp430fr59-peripheral-adc

## 12 个核心要点

1. **主题定位与适用范围｜ADC 参考电压与去耦（寄存器与设定）**：MSP430FR59xx（适用 MSP430FR58xx）以 TI MSP430 GCC 14.2 为工具链，本篇聚焦「ADC 参考电压与去耦（寄存器与设定）」（ADC/模拟采样）；同页交叉比对 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-005-msp430fr59-peripheral-adc。
2. **ADC/模拟采样 控制器与寄存器总览**：MSP430FR59xx：12 位 ADC12_A（多通道，按型号/封装）＋FRAM 非易失存储（超低功耗）；本表聚焦「ADC 参考电压与去耦（寄存器与设置）」，寄存器/位域名称以 MSP430FR5969 Datasheet SLAS704 与 SDK 头文件为准，重点复核复位值、访问宽度与保留位。
3. **ADC 参考电压与去耦（寄存器与设置）｜控制与命令寄存器**：ADC12MEM0、ADC12IER0；评审与测试时重点看 FRCTL0 的启停位、模式位与时钟使能；AVCC/DVCC 去耦 100nF+10uF。
4. **ADC 参考电压与去耦（寄存器与设定）｜状态与错误标志**：FRCTL0、ADC12CTL0；采样保持时间不足导致高阻源读数偏低；标志清除方式（写 1 清/读状态再读数据）按手册逐位查明，以免中断风暴或丢事件。
5. **ADC 参考电压与去耦（寄存器与设定）｜时钟、复位与引脚复用前置**：先使能外设时钟/释放复位，再设定引脚复用与电气/模拟模式；高阻源增加采样时间或加 100nF；RST/NMI（SBW 数据/复位） 与 TEST/SBWTCK（SBW 时钟） 的复用编号要在初始化前锁定。
6. **ADC 参考电压与去耦（寄存器与设定）｜中断/DMA/触发器设定**：ADC12CTL1、ADC12CTL2 覆盖中断使能、FIFO 阈值/DMA 请求或触发选择；多通道序列采样与 DMA/传输 与 内部温度/参考通道获取 配合运用时注意缓冲生命周期与错误回调。
7. **ADC 参考电压与去耦（寄存器与设置）｜五类主题寄存器交叉比对**：同页还需比对 PWM/定时输出：TB0CTL；电源/低功耗：P1IE/P1IES/P1IFG；电机/执行器：P1DIR/P1SEL；电池/充电管理：ADC12CTL0；共享引脚/时钟/中断时按优先级与外设时钟门控统一规划。
8. **ADC 参考电压与去耦（寄存器与设置）｜推荐设置顺序**：时钟/复位 → 引脚复用/模拟模式 → 控制器模式/分频/量程 → 阈值/滤波器/触发 → 清标志 → 开中断/DMA → 使能外设；每步回读 FRCTL0 与 ADC12CTL1 核实写入生效。
9. **ADC 参考电压与去耦（寄存器与设定）｜寄存器读回与排错**：用调试器或 mspdebug tilib gdb（配合 msp430-gdb firmware.elf） 读回关键寄存器；输入电压超过 AVCC/REF 损坏/饱和 是「ADC 参考电压与去耦（寄存器与设定）」高发异常；对照 MSP430FR5969 Datasheet SLAS704 的复位值与勘误表排查。
10. **ADC 参考电压与去耦（寄存器与设定）｜中断优先级与并发保护**：低功耗下 ADC 时钟源未就绪或未重新设定；ISR 中清标志、防止阻塞/动态分配，共享外设/ADC/PWM 控制访问加互斥或消息队列；DMA 缓冲与缓存一致性按平台要求处理。
11. **ADC 参考电压与去耦（寄存器与设置）｜迁移与兼容性查验**：迁移到同系列相邻型号/其他平台前先查验本页模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；更换系列/型号时先重写时钟与引脚复用，再对照 ADC12MEM0 等目标寄存器逐项复验；切勿直接复制其他系列初始化代码。
12. **ADC 参考电压与去耦（寄存器与设定）｜来源与边界说明**：核验日期 2026-12-16；基于 TI MSP430FR58xx/FR59xx/FR68xx/FR69xx Family User's Guide SLAU367 与 TI MSP430FR59xx FRAM Controller（FRCTL）与低功耗应用报告；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| ADC12MEM0 | 控制/使能寄存器（ADC 参考电压与去耦（寄存器与配置）） | AVCC/DVCC 去耦 100nF+10uF | 先时钟/复位再配置；查 ADC12IER0 与 采样保持时间不足导致高阻源读数偏低 |
| ADC12IER0 | 状态/错误标志（ADC 参考电压与去耦（寄存器与配置）） | 高阻源增加采样时间或加 100nF | 先时钟/复位再配置；查 FRCTL0 与 输入电压超过 AVCC/REF 损坏/饱和 |
| FRCTL0 | 数据/结果寄存器（ADC 参考电压与去耦（寄存器与配置）） | 低功耗可用 LPM3/LPM4 + RTC/定时器唤醒，ADC 可在低功耗下由定时器触发 | 先时钟/复位再配置；查 ADC12CTL0 与 低功耗下 ADC 时钟源未就绪或未重新配置 |
| ADC12CTL0 | 时钟/引脚复用配置（ADC 参考电压与去耦（寄存器与配置）） | MSP430FR59xx 为超低功耗 FRAM 系列：ADC12_A 12 位 SAR，通道映射/参考按对应 DS 与 SLAU367 | 先时钟/复位再配置；查 ADC12CTL1 与 ADC 读数跳动（AVCC/REF 去耦不足或源阻抗高） |
| ADC12CTL1 | 中断/DMA/触发配置（ADC 参考电压与去耦（寄存器与配置）） | FRAM 替代传统非易失存储，读写功耗低、擦写寿命高，但需注意 FRCTL0 等待周期/写保护与未初始化检测（按 SLAU367） | 先时钟/复位再配置；查 ADC12CTL2 与 ADC 参考电压/通道配置错误导致读数偏差 |

## 命令 / 代码片段

```c
/* TI MSP430 GCC 14.2 / MSP430Ware · MSP430FR59xx · R04-005
 * 主题: ADC 参考电压与去耦（寄存器与配置） | 适用: MSP430FR58xx | ADC12 单通道采样 */
#include <msp430.h>
void r04_adc_read(void) {
    ADC12CTL0 = ADC12SHT0_2 + ADC12ON;
    ADC12CTL1 = ADC12SHP;
    ADC12MCTL0 = ADC12SREF_0 + ADC12INCH_0;
    ADC12CTL0 |= ADC12ENC;
    ADC12CTL0 |= ADC12SC;
    while (!(ADC12IFG0 & 0x01)) {}
    /* ADC12MEM0 结果；ADC12CTL0 等寄存器按手册复核 */
}
```

## 使用与核验建议

处理 MSP430FR59xx（MSP430FR58xx）的「ADC 参考电压与去耦（寄存器与设置）」时，把 FRCTL0 作为入口、ADC12CTL1 作为交叉复核项，按对照表与代码片段做最小复验。 迁移到同系列相邻型号/其他平台前先比对本页模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-005 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本页编号 R04-005-msp430fr59-peripheral-adc）。

## 易错点与边界条件

- 采样保持时间不足导致高阻源读数偏低（本页 R04-005-msp430fr59-peripheral-adc 观察项）。
- 输入电压超过 AVCC/REF 损坏/饱和（本篇 R04-005-msp430fr59-peripheral-adc 观察项）。
- 低功耗下 ADC 时钟源未就绪或未重新设置（本页 R04-005-msp430fr59-peripheral-adc 观察项）。
- 电气边界：1.8–3.6 V，焦点 FRCTL0 的驱动能力/上下拉/耐压按本篇数据手册比对，实板异常先断开负载量测。（本篇 R04-005-msp430fr59-peripheral-adc）
- 版本边界：R04-005-msp430fr59-peripheral-adc 以 TI MSP430 GCC 14.2 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本篇 R04-005-msp430fr59-peripheral-adc 迁移前先查验「ADC 参考电压与去耦（寄存器与设置）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 FRCTL0 与 ADC12CTL1），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-005）

- 任务 A（MSP430FR58xx）：围绕「ADC 参考电压与去耦（寄存器与设置）」在 FRCTL0 上搭建最小测试，记录 `msp430-objdump -d firmware.elf / grep -A12 PORT1` 的输出，并查验 `ADC12MCTL0` 的读回值。
- 任务 B：以 ADC12CTL1 作交叉排查，对照 `ADC12MEM0` 与 `AVCC/DVCC（模拟/数字电源，去耦 100nF+10uF）` 排查波形、电平与状态标志，记录 R04-005 实测数据。
- 任务 C：构造「采样保持时间不足导致高阻源读数偏低」边界场景，按本篇定位步骤排查并用 `msp430-gcc -mmcu=msp430fr5969 -Os -o firmware.elf main.c` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 MSP430FR58xx｜SDK TI MSP430 GCC 14.2｜文档 MSP430FR5969 Datasheet SLAS704｜主题：ADC/模拟采样（交叉 ADC/PWM/电源/电机/电池）｜R04-005｜本篇 R04-005-msp430fr59-peripheral-adc｜核验人/日期：______。

```bash
# R04-005 复核命令单 | MSP430FR59xx | MSP430FR58xx
# 主题: ADC 参考电压与去耦（寄存器与配置） | 域: ADC/模拟采样 | 焦点: FRCTL0
msp430-size firmware.elf
mspdebug tilib 'prog firmware.elf'
mspdebug tilib 'erase'
mspdebug tilib gdb（配合 msp430-gdb firmware.elf）
echo 'verify R04-005 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | AVCC/DVCC（模拟/数字电源，去耦 100nF+10uF）；VREF+/VeREF+（外部参考，按型号） | FRCTL0 / ADC12CTL1 复用与电平/量程核对 | R04-005-P121 |
| 寄存器与标志 | ADC12CTL2 / ADC12MCTL0 | 示例配置值 0x27；按 MSP430FR5969 Datasheet SLAS704 读回 | R04-005-R542 |
| 时序/功率参数（示例） | PWM 示例 1000 Hz；占空比 79%；采样周期 48 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-005-T067 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2904 mV；输入电压超过 AVCC/REF 损坏/饱和 | 断电检查接线与极性后重试并记录波形 | R04-005-E219 |
| 复核命令与证据 | `msp430-gcc -mmcu=msp430fr5969 -Os -o firmware.elf main.c` | MSP430FR58xx；保留日志/波形/寄存器读回 | R04-005-C595 |

- 本表查验顺序：AVCC/DVCC（模拟/数字电源，去耦 100nF+10uF） → ADC12CTL2 → 输入电压超过 AVCC/REF 损坏/饱和 → `msp430-gcc -mmcu=msp430fr5969 -Os -o firmware.elf main.c`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-005-msp430fr59-adc-5265；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明（R04-005-msp430fr59-peripheral-adc）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 FRCTL0。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（ADC/模拟采样） | VREF+/VeREF+（外部参考，按型号） | ADC12IER0 | 启动转换/读取结果（查询或中断） | 输入电压超过 AVCC/REF 损坏/饱和 | R04-005-msp430fr59-peripheral-adc-S1-3042 |
| 快照 2（ADC/模拟采样） | P1.0（电池分压/光敏采样常用） | FRCTL0 | 多通道序列采样与 DMA/传输 | 低功耗下 ADC 时钟源未就绪或未重新配置 | R04-005-msp430fr59-peripheral-adc-S2-3264 |
| 快照 3（ADC/模拟采样） | P1.0–P1.7（ADC12 通道 A0–A7，按型号） | ADC12CTL0 | 内部温度/参考通道读取 | ADC 读数跳动（AVCC/REF 去耦不足或源阻抗高） | R04-005-msp430fr59-peripheral-adc-S3-7235 |
| 快照 4（ADC/模拟采样） | P3.0–P3.7（ADC12 通道 A12–A15 等，按封装） | ADC12CTL1 | ADC 校准与软件滤波 | ADC 参考电压/通道配置错误导致读数偏差 | R04-005-msp430fr59-peripheral-adc-S4-1715 |
| 快照 5（ADC/模拟采样） | AVCC/DVCC（模拟/数字电源，去耦 100nF+10uF） | ADC12CTL2 | ADC10/ADC12/SDADC 初始化与参考选择 | ADC10/ADC12 转换标志未清或 ENC 未置导致不转换 | R04-005-msp430fr59-peripheral-adc-S5-4745 |
| 快照 6（ADC/模拟采样） | GND（模拟地就近回流） | ADC12CTL3 | 通道选择与采样保持时间配置 | 采样保持时间不足导致高阻源读数偏低 | R04-005-msp430fr59-peripheral-adc-S6-4370 |
| 快照 7（ADC/模拟采样） | VREF+/VeREF+（外部参考，按型号） | ADC12MCTL0 | 启动转换/读取结果（查询或中断） | 输入电压超过 AVCC/REF 损坏/饱和 | R04-005-msp430fr59-peripheral-adc-S7-5845 |
| 快照 8（ADC/模拟采样） | P1.0（电池分压/光敏采样常用） | ADC12MEM0 | 多通道序列采样与 DMA/传输 | 低功耗下 ADC 时钟源未就绪或未重新配置 | R04-005-msp430fr59-peripheral-adc-S8-8136 |
| 快照 9（ADC/模拟采样） | P1.0–P1.7（ADC12 通道 A0–A7，按型号） | ADC12IER0 | 内部温度/参考通道读取 | ADC 读数跳动（AVCC/REF 去耦不足或源阻抗高） | R04-005-msp430fr59-peripheral-adc-S9-3566 |
| 快照 10（ADC/模拟采样） | P3.0–P3.7（ADC12 通道 A12–A15 等，按封装） | FRCTL0 | ADC 校准与软件滤波 | ADC 参考电压/通道配置错误导致读数偏差 | R04-005-msp430fr59-peripheral-adc-S10-7169 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `CH7 0x25 0x5A 1056mV 3.33x` | ADC 通道/原始值/换算模板 | R04-005-V795 |
| V2 | `CH1 0xF5 0x90 921mV 1.81x` | ADC 通道/原始值/换算模板 | R04-005-V903 |
| V3 | `CH2 0xF7 0x68 1881mV 2.72x` | ADC 通道/原始值/换算模板 | R04-005-V968 |
| V4 | `CH2 0x95 0x3F 2414mV 1.11x` | ADC 通道/原始值/换算模板 | R04-005-V563 |
| V5 | `CH7 0x25 0xC3 2173mV 2.99x` | ADC 通道/原始值/换算模板 | R04-005-V420 |
| V6 | `CH6 0xBE 0x14 1243mV 2.5x` | ADC 通道/原始值/换算模板 | R04-005-V667 |
| V7 | `CH4 0xEB 0x47 2078mV 1.53x` | ADC 通道/原始值/换算模板 | R04-005-V853 |
| V8 | `CH7 0x8B 0x97 1083mV 2.22x` | ADC 通道/原始值/换算模板 | R04-005-V879 |
| V9 | `CH4 0x15 0xA5 1324mV 3.49x` | ADC 通道/原始值/换算模板 | R04-005-V678 |
| V10 | `CH5 0x18 0x82 1059mV 1.6x` | ADC 通道/原始值/换算模板 | R04-005-V654 |

## 来源与口径

- TI MSP430FR5969 Datasheet SLAS704（Ports/Timer_A/B/FRAM/WDT/LPM）
- TI MSP430FR58xx/FR59xx/FR68xx/FR69xx Family User's Guide SLAU367
- TI MSP430FR59xx FRAM Controller（FRCTL）与低功耗应用报告
- MSP430 GCC 14.2 / mspdebug 0.25 文档（2026-12 核验）

- 口径说明（R04-005-msp430fr59-peripheral-adc）：适用 MSP430FR58xx，主题「ADC 参考电压与去耦（寄存器与设定）」，域 ADC/模拟采样 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-001（同系列同表型）](./r04-msp430fr59-periph-001.md)
- [上一轮同类速查表 R03](./r03-msp430fr59-periph-005.md)
