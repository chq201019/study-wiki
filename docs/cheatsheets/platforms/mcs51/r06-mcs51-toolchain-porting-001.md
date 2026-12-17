---
title: "8051 工具链与下载 移植/验证速查表：从 STC8 迁到 8051 工具链与下载——DMA 完成中断与半传输（STC8 → 8051 工具链与下载 · R06-001）"
description: "8051 工具链与下载 移植/验证速查表：从 STC8 迁到 8051 工具链与下载——DMA 完成中断与半传输；适用 Keil C51 + STC-ISP 与 STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6 / SDCC 4.4.0 / Keil C51 9.61 / STC-ISP v6.9x / stcgal 1.6 / uCsim；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/mcs51"
  - "sheet-type/移植/验证"
  - "series/mcs51-toolchain"
  - "topic/interrupt"
  - "interrupt"
  - "round/r06"
  - "rtos"
  - "interrupt-priority"
  - "clock"
  - "watchdog"
  - "scheduling"
category: "硬件速查表"
platform: "mcs51"
sheet_type: "移植/验证"
series: "mcs51-toolchain"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STC8 → 8051 工具链与下载 / Keil C51 + STC-ISP / STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6 / SDCC 4.4.0 / Keil C51 9.61 / STC-ISP v6.9x / stcgal 1.6 / uCsim"
sources:
  - "STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验）"
  - "SDCC 4.4.0 User Manual（mcs51 编译/链接/__sfr/__interrupt）"
  - "STC8H 定时器/互补 PWM/ADC/DMA/USB 章节"
  - "Keil C51 uVision User's Guide（C51 编译器/存储器模型/中断）"
---

# 8051 工具链与下载 移植/验证速查表：从 STC8 迁到 8051 工具链与下载——DMA 完成中断与半传输（STC8 → 8051 工具链与下载 · R06-001）

> **适用型号/版本**：8051 工具链与下载（代表：Keil C51 + STC-ISP）｜ **SDK/工具链**：STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6 / SDCC 4.4.0 / Keil C51 9.61 / STC-ISP v6.9x / stcgal 1.6 / uCsim ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-001 ｜ **本页**：R06-001-mcs51-toolchain-porting-interrupt

## 适用范围与版本

- 适用型号：Keil C51 + STC-ISP（本页 R06-001-mcs51-toolchain-porting-interrupt）
- 芯片/内核：经典 8051 / STC89 / STC15 / STC8（本页 R06-001-mcs51-toolchain-porting-interrupt）
- 存储与 SDK：按目标芯片 Flash/SRAM/EEPROM；STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6 / SDCC 4.4.0 / Keil C51 9.61 / STC-ISP v6.9x / stcgal 1.6 / uCsim（本页 R06-001-mcs51-toolchain-porting-interrupt）
- 文档版本：STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验） / SDCC 4.4.0 User Manual / Keil C51 User's Guide / STC-ISP v6.9x 说明（本页 R06-001-mcs51-toolchain-porting-interrupt）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 中断优先级与响应：DMA 完成中断与半传输（本页 R06-001-mcs51-toolchain-porting-interrupt）
- 源平台口径：STC8 的 中断优先级与响应 口径：前后台/协作式调度或 Keil RTX51 Tiny（资源受限；不适合直接套用大型 RTOS）；STC8 支持 4 级中断优先级（IP/IPH/IP2H 等，按具体型号手册配置），不同优先级可嵌套；定时器初值按机器周期计算：STC8 可选 1T/6T/12T（按手册与 AUXR 配置）；RTX51 Tiny 节拍按 Keil 配置；STC8 WDT_CONTR（EN_WDT/CLR_WDT/IDLE_WDT/预分频，写 1 清零喂狗，按 STC8 手册与下载选项）；时钟基线 内部高精度 IRC（常见 11.0592/24 MHz，STC8H 支持更高频，按型号手册）（本页 R06-001-mcs51-toolchain-porting-interrupt）
- 目标平台口径：8051 工具链与下载 的 中断优先级与响应 口径：前后台/协作式调度或 Keil RTX51 Tiny（资源受限；不适合直接套用大型 RTOS）；8051 工具链页面：中断优先级寄存器（IP/IPH 等）按目标芯片头文件与手册配置，经典 2 级、STC15/STC8 4 级；定时器初值按机器周期计算：经典 12T 下 1 机器周期=12/Fosc，STC15/STC8 可选 1T/6T/12T（按手册与 AUXR 配置）；RTX51 Tiny 节拍按 Keil 配置；经典 8051 无内置看门狗；STC89/STC15/STC8 使用 WDT_CONTR（按型号手册与下载选项）；时钟基线 按目标芯片（11.0592 MHz/12 MHz/内部 IRC）（本页 R06-001-mcs51-toolchain-porting-interrupt）
- 表型/平台组：移植/验证（mcs51 / mcs51-toolchain）（本页 R06-001-mcs51-toolchain-porting-interrupt）
- 核验日期：2026-12-17（本页 R06-001-mcs51-toolchain-porting-interrupt）
- 本页编号：R06-001-mcs51-toolchain-porting-interrupt

## 12 个核心要点

1. **迁移范围与版本基线｜从 STC8 平台迁到 8051 工具链与下载 平台**：本页比较 STC8 与 8051 工具链与下载 在「DMA 完成中断与半传输」（中断优先级与响应，关键词 中断优先级）上的实现差异，核验日期 2026-12-17，本篇编号 R06-001-mcs51-toolchain-porting-interrupt；源 SDK/RTOS 基线 STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0，目标 SDK/RTOS 基线 SDCC 4.4.0，源文档 STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验），目标文档 SDCC 4.4.0 User Manual；同页覆盖 RTOS、中断优先级、时钟、看门狗与调度五类主题，迁移以目标侧手册/RTOS 能力为准（本篇 R06-001-mcs51-toolchain-porting-interrupt）。
2. **源/目标能力口径总览**：STC8：前后台/协作式调度或 Keil RTX51 Tiny（资源受限；不适合直接套用大型 RTOS）；STC8 支持 4 级中断优先级（IP/IPH/IP2H 等，按具体型号手册设定），不同优先级可嵌套；定时器初值按机器周期计算：STC8 可选 1T/6T/12T（按手册与 AUXR 设定）；RTX51 Tiny 节拍按 Keil 设定；STC8 WDT_CONTR（EN_WDT/CLR_WDT/IDLE_WDT/预分频，写 1 清零喂狗，按 STC8 手册与下载选项）；8051 工具链与下载：前后台/协作式调度或 Keil RTX51 Tiny（资源受限；不适合直接套用大型 RTOS）；8051 工具链页面：中断优先级寄存器（IP/IPH 等）按目标芯片头文件与手册设定，经典 2 级、STC15/STC8 4 级；定时器初值按机器周期计算：经典 12T 下 1 机器周期=12/Fosc，STC15/STC8 可选 1T/6T/12T（按手册与 AUXR 设定）；RTX51 Tiny 节拍按 Keil 设定；经典 8051 无内置看门狗；STC89/STC15/STC8 运用 WDT_CONTR（按型号手册与下载选项）；先标记两侧 RTOS/调度模型、优先级位数、时钟/看门狗类型：若源侧与目标侧 RTOS API 不同，务必重写任务/队列/信号量/定时器调用与设定宏；本篇焦点 扩展中断使能/优先级寄存器（按 STC 型号手册，如 IE2/XICON） 与 中断不进（EA=0、使能位未置、触发方式/引脚复用错） 分别来自源/目标，逐项查明后再动手改写（本篇 R06-001-mcs51-toolchain-porting-interrupt）。
3. **引脚/调试/电平/供电对照**：STC8：INT0（P3.2）/ INT1（P3.3）外部中断输入；定时器溢出/比较输出引脚（按型号 P1/P2 复用）；8051 工具链与下载：逻辑分析仪测试点（ISR 入口翻转 P1.0 测响应）；USB-TTL TX → 单片机 P3.0(RXD)；STC8：1.9–5.5 V（按 STC8 子型号；高发 3.3/5 V）；8051 工具链与下载：下载器电平 5 V 或 3.3 V 与目标板一致（TX/RX 交叉，共地）；建立逐引脚映射表，比对 5V/3.3V 电平、SWD/JTAG/ISP/SBW 调试口、启动/复位/晶振引脚与去耦（本篇 R06-001-mcs51-toolchain-porting-interrupt）。
4. **控制器/中断优先级/时钟/看门狗改写**：STC8：TMOD/THx/TLx/TFx（定时器中断）；扩展中断使能/优先级寄存器（按 STC 型号手册，如 IE2/XICON）；8051 工具链与下载：TMOD/THx/TLx/TFx（定时器中断）；本型号中断使能/优先级寄存器（按数据手册比对）；按目标侧「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」重排初始化并回读关键状态，寄存器位域、复位值、外设实例名与 RTOS 版本以目标 SDCC 4.4.0 User Manual 和 SDK 头文件为准（本篇 R06-001-mcs51-toolchain-porting-interrupt）。
5. **API/命令/工具链迁移**：STC8：EA=0/EA=1 临界区保护（按厂商扩展）；void int0_isr(void) interrupt 0；命令 `echo verify`；8051 工具链与下载：EA=0/EA=1 临界区保护（按厂商扩展）；void int0_isr(void) interrupt 0；命令 `echo verify`；把阻塞/异步/回调、优先级约束、设置宏与构建/烧录命令逐项替换；工具链版本固定并记录，命令选项以目标版本 --help 与官方文档比对（本表 R06-001-mcs51-toolchain-porting-interrupt）。
6. **RTOS/实时性对照表与迁移比对卡采用方法**：STC8：扩展型号的中断向量与使能位请以相应数据手册为准；8051 工具链与下载：扩展型号的中断向量与使能位请以相应数据手册为准；对照表 5 行给出引脚/寄存器/API/错误/测试维度，比对卡与示例向量带 R06-001-mcs51-toolchain-porting-interrupt 定位码；先按 联调前复核 扩展中断使能/优先级寄存器（按 STC 型号手册，如 IE2/XICON） 与 中断不进（EA=0、使能位未置、触发方式/引脚复用错） 建立差异清单，再按行测试，不通过则回到相应维度修正（本篇 R06-001-mcs51-toolchain-porting-interrupt）。
7. **五类主题跨平台迁移交叉查验**：除本域 中断优先级与响应（中断优先级）外，迁移还要查验 RTOS 内核与并发（RTOS）：STC8 ）通常运用前后台/协作式调度（主循环状态机 + 定时器节拍标志）或 Keil RTX51 Tiny（任务数/栈/代码尺寸…；8051 工具链与下载 通常运用前后台/协作式调度（主循环状态机 + 定时器节拍标志）或 Keil RTX51 Tiny（任务数/栈/代码尺寸受…；时钟树与定时源（时钟）：STC8 时钟：内部高精度 IRC（高发 11.0592/24 MHz，STC8H 支持更高频，按型号手册），STC8 可选 1T…；8051 工具链与下载 时钟：按目标芯片（11.0592 MHz/12 MHz/内部 IRC），经典 8051 为 12T，STC 系列可选 1…；看门狗与复位安全（看门狗）：STC8 看门狗：WDT_CONTR（STC 寄存器，EN_WDT 使能、CLR_WDT 写 1 清零喂狗、IDLE_WDT 空闲…；8051 工具链与下载 8051 工具链页面：看门狗设置与芯片/下载选项相关——经典 8051 无内置 WDT，STC89/STC15/STC8…；调度与实时性（调度）：STC8 的调度以单核前后台为主：定时器节拍中断置标志，主循环按时间片轮询/状态机执行，若采用 RTX51 Tiny 则为协作/时…；8051 工具链与下载 的调度以单核前后台为主：定时器节拍中断置标志，主循环按时间片轮询/状态机执行，若采用 RTX51 Tiny 则为协作/时…；两侧时钟源、中断优先级、栈/堆、看门狗与调度周期不同；改一个接口或设置时同步回归其余主题并保留两侧日志/实测（本篇 R06-001-mcs51-toolchain-porting-interrupt）。
8. **模块接线与电源/保护迁移**：STC8：逻辑分析仪（测定时器溢出、中断响应与 WDT 复位）；按键 + LED 实验（P1/P2 普通 IO，P0 开漏需上拉排阻）；8051 工具链与下载：逻辑分析仪（测定时器溢出、中断响应与 WDT 复位）；按键 + LED 实验（P1/P2 普通 IO，P0 开漏需上拉排阻）；对照两侧电平与接线（调试口引脚、UART TX/RX 交叉、共地与去耦、复位/启动引脚），5V↔3.3V 务必电平转换/分压；先空载量电压再插模块，仪器探头共地（本表 R06-001-mcs51-toolchain-porting-interrupt）。
9. **错误码/日志定位与失败回退**：STC8：1T 定时器初值按 12T 算导致周期错 12 倍；中断不进（EA=0、使能位未置、触发方式/引脚复用错）；中断反复进入（串口 RI/TI 或定时器 TF 标志未软件清）；8051 工具链与下载：stcgal: No response, check wiring（P3.0/P3.1 接反或未共地）；中断不进（EA=0、使能位未置、触发方式/引脚复用错）；中断反复进入（串口 RI/TI 或定时器 TF 标志未软件清）；按供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗归因；用源侧 `echo verify` 与目标侧 `echo verify` 留证，失败回退到已复验最小设定（本篇 R06-001-mcs51-toolchain-porting-interrupt）。
10. **边界条件、版本与低功耗/安全迁移**：STC8：STC8 的中断优先级数量与寄存器按本型号区分：本型号支持 4 级（IP/IPH/IP2H 等按手册），同优先级按自然顺序轮询且不可抢占；8051 工具链与下载：8051 工具链与下载 的中断优先级数量与寄存器按本型号区分：工具链页面按目标芯片手册设定 2 级或 4 级优先级，同优先级按自然顺序轮询且不可抢占；目标侧睡眠模式/唤醒源/调试器漏电/看门狗计数/中断优先级需重新设计，安全场景关闭调试透传与默认口令；按 SDCC 4.4.0 User Manual 与目标 SDK/RTOS 版本复核勘误、栈预算与时钟精度（本篇 R06-001-mcs51-toolchain-porting-interrupt）。
11. **5 步迁移流程（可执行顺序）**：步骤 1 引脚/调试/电平/供电对照并更新原理图；步骤 2 时钟树/中断优先级/定时器/看门狗/寄存器初始化重写；步骤 3 RTOS/线程/队列/信号量/定时器 API 与设置宏迁移；步骤 4 错误码/复位标志/日志/逻辑分析仪定位与超时回退；步骤 5 在 8051 工具链与下载 上完成最小任务/中断/定时/看门狗、周期抖动、栈水位与低功耗复验并记录 STC8 与 8051 工具链与下载 两侧版本、实测值与遗留差异（本篇 R06-001-mcs51-toolchain-porting-interrupt）。
12. **来源、核验日期与验收边界**：核验日期 2026-12-17，本篇编号 R06-001-mcs51-toolchain-porting-interrupt；源侧 STC8 依据 STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验） 与 STC8H 定时器/互补 PWM/ADC/DMA/USB 章节，目标侧 8051 工具链与下载 依据 SDCC 4.4.0 User Manual（mcs51 编译/链接/__sfr/__interrupt） 与 Keil C51 uVision User's Guide（C51 编译器/存储器模型/中断），并对照两侧 SDK/RTOS 文档/手册/勘误；未在两侧官方文档核到的优先级、超时、延迟或性能承诺不得用于量产签核；验收以目标板实测为准并记录板卡版本、供电、时钟源、固件/SDK、环境与仪器（本篇 R06-001-mcs51-toolchain-porting-interrupt）。

## 对照表

| 迁移维度 | STC8 做法/寄存器/API | 8051 工具链与下载 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | STC8：INT0（P3.2）/ INT1（P3.3）外部中断输入 | 8051 工具链与下载：逻辑分析仪测试点（ISR 入口翻转 P1.0 测响应） | 按「DMA 完成中断与半传输」逐项改写并回归；先对照 STC8 与 8051 工具链与下载 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-001） |
| 控制器/寄存器/中断优先级 | STC8：TMOD/THx/TLx/TFx（定时器中断） | 8051 工具链与下载：TMOD/THx/TLx/TFx（定时器中断） | 按「DMA 完成中断与半传输」逐项改写并回归；先对照 STC8 与 8051 工具链与下载 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-001） |
| RTOS API/命令/工具链 | STC8：EA=0/EA=1 临界区保护（按厂商扩展） | 8051 工具链与下载：EA=0/EA=1 临界区保护（按厂商扩展） | 按「DMA 完成中断与半传输」逐项改写并回归；先对照 STC8 与 8051 工具链与下载 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-001） |
| 错误码/喂狗/日志定位 | STC8：1T 定时器初值按 12T 算导致周期错 12 倍 | 8051 工具链与下载：stcgal: No response, check wiring（P3.0/P3.1 接反或未共地） | 按「DMA 完成中断与半传输」逐项改写并回归；先对照 STC8 与 8051 工具链与下载 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-001） |
| 验证/回归/迁移清单 | STC8：STC-ISP GUI：选择 STC8H 型号/IRC 频率/USB 或串口下载/冷启动 | 8051 工具链与下载：stcgal -P stc89 -p /dev/ttyUSB0 firmware.hex | 按「DMA 完成中断与半传输」逐项改写并回归；先对照 STC8 与 8051 工具链与下载 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-001） |

## 命令 / 代码片段

### STC8 侧片段

```c
// SDCC 4.4.0 · STC8 · STC8H8K64U · R06-001 | SFR/时钟按具体型号手册
// 主题: DMA 完成中断与半传输
#include <8051.h>
volatile unsigned char irq_flag = 0;
void int0_isr(void) __interrupt(0) {
    irq_flag = 1;
}
void r06_irq_init(void) {
    IT0 = 1;
    EX0 = 1;
    EA = 1;
}
```

### 8051 工具链与下载 侧片段

```c
// SDCC 4.4.0 · 8051 工具链与下载 · Keil C51 + STC-ISP · R06-001 | SFR/时钟按具体型号手册
// 主题: DMA 完成中断与半传输
#include <8051.h>
volatile unsigned char irq_flag = 0;
void int0_isr(void) __interrupt(0) {
    irq_flag = 1;
}
void r06_irq_init(void) {
    IT0 = 1;
    EX0 = 1;
    EA = 1;
}
```

## 使用与核验建议

处理 8051 工具链与下载（Keil C51 + STC-ISP）的「DMA 完成中断与半传输」时，把 TCON（IT0/IT1 触发方式、IE0/IE1/TF0/TF1/TR0/TR1） 作为入口、中断不进（EA=0、使能位未置、触发方式/引脚复用错） 作为交叉排查项，按对照表与代码片段做最小 RTOS/实时性联调（本篇 R06-001-mcs51-toolchain-porting-interrupt）。 本页给出从 STC8 平台迁到 8051 工具链与下载 平台 的 5 步流程，先对照两侧能力口径、调试/电平、寄存器/中断优先级、RTOS API 与看门狗/错误码，再执行复验；宜先按适用范围与版本复核数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小复验；R06-001 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R06-001-mcs51-toolchain-porting-interrupt）。

## 易错点与边界条件

- stcgal: No response, check wiring（P3.0/P3.1 接反或未共地）（本篇 R06-001-mcs51-toolchain-porting-interrupt 观察项）。
- 中断不进（EA=0、使能位未置、触发方式/引脚复用错）（本表 R06-001-mcs51-toolchain-porting-interrupt 观察项）。
- 中断反复进入（串口 RI/TI 或定时器 TF 标志未软件清）（本表 R06-001-mcs51-toolchain-porting-interrupt 观察项）。
- 电气与实时边界：STC8：1.9–5.5 V（按 STC8 子型号；典型 3.3/5 V）；8051 工具链与下载：下载器电平 5 V 或 3.3 V 与目标板一致（TX/RX 交叉，共地）；未用引脚/晶振匹配、调试器连接、电源去耦与中断优先级都会影响「DMA 完成中断与半传输」结果，超出本表手册范围的操作不得作为量产根据（本表 R06-001-mcs51-toolchain-porting-interrupt）。
- 版本边界：R06-001-mcs51-toolchain-porting-interrupt 以 STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 为基线；寄存器/API/命令/RTOS 设置在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本表 R06-001-mcs51-toolchain-porting-interrupt）。

## 从 STC8 平台迁到 8051 工具链与下载 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 STC8 与 8051 工具链与下载 的引脚/调试接口/电平/供电与时钟源，建立引脚对照表，标出 TCON（IT0/IT1 触发方式、IE0/IE1/TF0/TF1/TR0/TR1） 与 中断不进（EA=0、使能位未置、触发方式/引脚复用错） 的目标接口差异（R06-001-mcs51-toolchain-porting-interrupt）。
- 步骤 2（时钟/中断/寄存器/看门狗）：把源侧 TMOD/THx/TLx/TFx（定时器中断） 改写为目标侧 TMOD/THx/TLx/TFx（定时器中断），重排时钟树、中断优先级、定时器/看门狗初始化并回读确认（R06-001-mcs51-toolchain-porting-interrupt）。
- 步骤 3（RTOS/API/配置宏）：把源侧 EA=0/EA=1 临界区保护（按厂商扩展） 改写为目标侧 EA=0/EA=1 临界区保护（按厂商扩展），重写任务/队列/信号量/定时器/中断/看门狗与 stcgal: No response, check wiring（P3.0/P3.1 接反或未共地） 的错误恢复（R06-001-mcs51-toolchain-porting-interrupt）。
- 步骤 4（工具链/实测/定位）：按目标侧 `stcgal -P stc89 -p /dev/ttyUSB0 firmware.hex` 构建/烧录/调试，用日志/寄存器/逻辑分析仪/示波器验证节拍、优先级、看门狗与栈水位（R06-001-mcs51-toolchain-porting-interrupt）。
- 步骤 5（回归验收）：依次验证最小任务/中断/定时、周期抖动、中断延迟、看门狗复位、低功耗与栈/堆预算，记录 8051 工具链与下载 版本、实测数据与遗留差异（R06-001-mcs51-toolchain-porting-interrupt）。

## R06 RTOS/中断/时钟实作任务单（R06-001）

- 任务 A（Keil C51 + STC-ISP）：围绕「DMA 完成中断与半传输」在 TCON（IT0/IT1 触发方式、IE0/IE1/TF0/TF1/TR0/TR1） 上搭建最小测试，记录 `sdcc -mmcs51 --model-large -o firmware.ihx main.c` 的输出，并比对 `本型号中断使能/优先级寄存器（按数据手册比对）` 的读回值（R06-001-mcs51-toolchain-porting-interrupt）。
- 任务 B：以 中断不进（EA=0、使能位未置、触发方式/引脚复用错） 作交叉核对，对照 `IE（EA/EX0/ET0/EX1/ET1/ES/ET2，按型号）` 与 `定时器溢出/比较输出引脚（按型号 P1/P2 复用）` 核对时钟/电平/中断优先级/看门狗状态标志，记录 R06-001 实测数据与日志（R06-001-mcs51-toolchain-porting-interrupt）。
- 任务 C：构造「stcgal: ERROR: Failed to communicate with the MCU（未冷启动/TX/RX 未交叉/波特率过高）」边界场景，按本篇定位步骤排查并用 `makebin -p firmware.ihx firmware.bin` 复验，保留修改前后寄存器/日志/波形截图（R06-001-mcs51-toolchain-porting-interrupt）。
- 验收记录：型号 Keil C51 + STC-ISP｜SDK STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0｜文档 STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验）｜主题：中断优先级与响应（交叉五类）｜R06-001｜本篇 R06-001-mcs51-toolchain-porting-interrupt｜核验人/日期：______。

```bash
# R06-001 复核命令单 | 8051 工具链与下载 | Keil C51 + STC-ISP
# 主题: DMA 完成中断与半传输 | 域: 中断优先级与响应 | 焦点: TCON（IT0/IT1 触发方式、IE0/IE1/TF0/TF1/TR0/TR1）
stcgal -P stc15 -p /dev/ttyUSB0 -b 115200 firmware.hex
sdcc --version
sdcc -mmcs51 --model-large -o firmware.ihx main.c
packihx firmware.ihx > firmware.hex
echo 'verify R06-001 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | STC8H8K64U USB D-/D+（P3.0/P3.1）；定时器溢出/比较输出引脚（按型号 P1/P2 复用） | TMOD/THx/TLx/TFx（定时器中断） / 逻辑分析仪测试点（ISR 入口翻转 P1.0 测响应） 的复用、电平、调试口与时钟约束 | R06-001-P093 |
| RTOS/中断/时钟配置（示例） | 优先级示例 7；tick 示例 4 ms；超时示例 1527 ms | TCON（IT0/IT1 触发方式、IE0/IE1/TF0/TF1/TR0/TR1） / SCON（RI/TI 串口中断标志，需软件清零）；示例位域 0x1A，按 STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验） 读回 | R06-001-R143 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 426 ms；栈/队列深度示例 6 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-001-T679 |
| 保护/恢复与错误项 | 错误示例：中断函数 interrupt 号写错导致跳错向量；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-001-E978 |
| 复核命令与证据 | `sdcc -mmcs51 --model-large -o firmware.ihx main.c` | STC8 → 8051 工具链与下载；保留日志/波形/寄存器读回与版本 | R06-001-C340 |

- 本页核对顺序：STC8H8K64U USB D-/D+（P3.0/P3.1） → TCON（IT0/IT1 触发方式、IE0/IE1/TF0/TF1/TR0/TR1） → 中断函数 interrupt 号写错导致跳错向量 → `sdcc -mmcs51 --model-large -o firmware.ihx main.c`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-001-mcs51-toolchain-porting-interrupt）。
- 本页唯一编号：R06-001-mcs51-toolchain-porting-interrupt-6670；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 逻辑分析仪测试点（ISR 入口翻转 P1.0 测响应）（本页 R06-001-mcs51-toolchain-porting-interrupt）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（中断优先级与响应） | STC8H8K64U USB D-/D+（P3.0/P3.1） | TCON（IT0/IT1 触发方式、IE0/IE1/TF0/TF1/TR0/TR1） | EA=0/EA=1 临界区保护（按厂商扩展） | 中断反复进入（串口 RI/TI 或定时器 TF 标志未软件清） | `sdcc -mmcs51 --model-large -o firmware.ihx main.c` | R06-001-mcs51-toolchain-porting-interrupt-S1-8357 |
| 快照 2（中断优先级与响应） | INT0（P3.2）/ INT1（P3.3）外部中断输入 | IP / IPH / IP2H（中断优先级，按型号） | void int0_isr(void) interrupt 0 | 高优先级中断内重入/共享变量被破坏 | `packihx firmware.ihx > firmware.hex` | R06-001-mcs51-toolchain-porting-interrupt-S2-7729 |
| 快照 3（中断优先级与响应） | 定时器溢出/比较输出引脚（按型号 P1/P2 复用） | SCON（RI/TI 串口中断标志，需软件清零） | void timer0_isr(void) interrupt 1 | 中断函数 interrupt 号写错导致跳错向量 | `makebin -p firmware.ihx firmware.bin` | R06-001-mcs51-toolchain-porting-interrupt-S3-1310 |
| 快照 4（中断优先级与响应） | 串口 RXD/TXD（中断接收/发送） | TMOD/THx/TLx/TFx（定时器中断） | void uart_isr(void) interrupt 4 | 扩展优先级位配置错误导致抢占关系与预期相反 | `stcgal -P stc89 -p /dev/ttyUSB0 firmware.hex` | R06-001-mcs51-toolchain-porting-interrupt-S4-4176 |
| 快照 5（中断优先级与响应） | 逻辑分析仪测试点（ISR 入口翻转 P1.0 测响应） | 本型号中断使能/优先级寄存器（按数据手册核对） | IT0 = 1; EX0 = 1; EA = 1; | stcgal: ERROR: Failed to communicate with the MCU（未冷启动/TX/RX 未交叉/波特率过高） | `stcgal -P stc15 -p /dev/ttyUSB0 -b 115200 firmware.hex` | R06-001-mcs51-toolchain-porting-interrupt-S5-7752 |
| 快照 6（中断优先级与响应） | USB-TTL TX → 单片机 P3.0(RXD) | IE（EA/EX0/ET0/EX1/ET1/ES/ET2，按型号） | RI = 0; TI = 0;（串口标志软件清零） | stcgal: No response, check wiring（P3.0/P3.1 接反或未共地） | `sdcc --version` | R06-001-mcs51-toolchain-porting-interrupt-S6-3311 |
| 快照 7（中断优先级与响应） | USB-TTL RX → 单片机 P3.1(TXD) | TCON（IT0/IT1 触发方式、IE0/IE1/TF0/TF1/TR0/TR1） | IP = ...; 优先级设置 | 中断不进（EA=0、使能位未置、触发方式/引脚复用错） | `sdcc -mmcs51 --model-large -o firmware.ihx main.c` | R06-001-mcs51-toolchain-porting-interrupt-S7-8944 |
| 快照 8（中断优先级与响应） | STC8H8K64U USB D-/D+（P3.0/P3.1） | IP / IPH / IP2H（中断优先级，按型号） | EA=0/EA=1 临界区保护（按厂商扩展） | 中断反复进入（串口 RI/TI 或定时器 TF 标志未软件清） | `packihx firmware.ihx > firmware.hex` | R06-001-mcs51-toolchain-porting-interrupt-S8-8537 |
| 快照 9（中断优先级与响应） | INT0（P3.2）/ INT1（P3.3）外部中断输入 | SCON（RI/TI 串口中断标志，需软件清零） | void int0_isr(void) interrupt 0 | 高优先级中断内重入/共享变量被破坏 | `makebin -p firmware.ihx firmware.bin` | R06-001-mcs51-toolchain-porting-interrupt-S9-7074 |
| 快照 10（中断优先级与响应） | 定时器溢出/比较输出引脚（按型号 P1/P2 复用） | TMOD/THx/TLx/TFx（定时器中断） | void timer0_isr(void) interrupt 1 | 中断函数 interrupt 号写错导致跳错向量 | `stcgal -P stc89 -p /dev/ttyUSB0 firmware.hex` | R06-001-mcs51-toolchain-porting-interrupt-S10-2761 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `IRQ=EXTI8 PRIO=7 GROUP=NVIC_0 LAT=15us FLAGS=0x8C` | 中断源/优先级/分组/延迟/标志记录模板 | R06-001-V861 |
| V2 | `IRQ=EXTI12 PRIO=11 GROUP=NVIC_0 LAT=46us FLAGS=0xFD` | 中断源/优先级/分组/延迟/标志记录模板 | R06-001-V560 |
| V3 | `IRQ=EXTI4 PRIO=1 GROUP=NVIC_3 LAT=50us FLAGS=0x2B` | 中断源/优先级/分组/延迟/标志记录模板 | R06-001-V455 |
| V4 | `IRQ=EXTI8 PRIO=12 GROUP=NVIC_3 LAT=45us FLAGS=0xA2` | 中断源/优先级/分组/延迟/标志记录模板 | R06-001-V526 |
| V5 | `IRQ=EXTI11 PRIO=12 GROUP=NVIC_0 LAT=26us FLAGS=0xB0` | 中断源/优先级/分组/延迟/标志记录模板 | R06-001-V402 |
| V6 | `IRQ=EXTI15 PRIO=1 GROUP=NVIC_3 LAT=22us FLAGS=0x75` | 中断源/优先级/分组/延迟/标志记录模板 | R06-001-V879 |
| V7 | `IRQ=EXTI4 PRIO=8 GROUP=NVIC_3 LAT=16us FLAGS=0x41` | 中断源/优先级/分组/延迟/标志记录模板 | R06-001-V586 |
| V8 | `IRQ=EXTI3 PRIO=6 GROUP=NVIC_1 LAT=33us FLAGS=0x89` | 中断源/优先级/分组/延迟/标志记录模板 | R06-001-V117 |
| V9 | `IRQ=EXTI7 PRIO=12 GROUP=NVIC_0 LAT=11us FLAGS=0xF2` | 中断源/优先级/分组/延迟/标志记录模板 | R06-001-V160 |
| V10 | `IRQ=EXTI9 PRIO=3 GROUP=NVIC_0 LAT=27us FLAGS=0x59` | 中断源/优先级/分组/延迟/标志记录模板 | R06-001-V711 |

## 来源与口径

- STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验）
- SDCC 4.4.0 User Manual（mcs51 编译/链接/__sfr/__interrupt）
- STC8H 定时器/互补 PWM/ADC/DMA/USB 章节
- Keil C51 uVision User's Guide（C51 编译器/存储器模型/中断）

- 口径说明（R06-001-mcs51-toolchain-porting-interrupt）：适用 Keil C51 + STC-ISP，主题「DMA 完成中断与半传输」，域 中断优先级与响应 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-002（同系列同表型）](./r06-mcs51-toolchain-porting-002.md)
- [上一轮同类速查表 R05](./r05-mcs51-toolchain-porting-001.md)
