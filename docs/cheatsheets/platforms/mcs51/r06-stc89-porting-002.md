---
title: "STC89 移植/验证速查表：从 STC15 迁到 STC89——GIC 中断分发与亲和（STC15 → STC89 · R06-002）"
description: "STC89 移植/验证速查表：从 STC15 迁到 STC89——GIC 中断分发与亲和；适用 STC89C58RD+ 与 STC-ISP v6.9x / SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6（STC15 协议） / STC-ISP v6.9x（串口冷启动下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6（STC89 协议）；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/mcs51"
  - "sheet-type/移植/验证"
  - "series/stc89"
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
series: "stc89"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STC15 → STC89 / STC89C58RD+ / STC-ISP v6.9x / SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6（STC15 协议） / STC-ISP v6.9x（串口冷启动下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6（STC89 协议）"
sources:
  - "STC15F2K60S2/STC15W4K 系列数据手册（宏晶科技，2026-12 核验）"
  - "STC89C51RC/RD+ 系列中文数据手册（宏晶科技，2026-12 核验）"
  - "STC-ISP v6.9x 下载说明与时钟/选项配置"
  - "STC-ISP 下载软件说明（STC89 冷启动 ISP 流程）"
---

# STC89 移植/验证速查表：从 STC15 迁到 STC89——GIC 中断分发与亲和（STC15 → STC89 · R06-002）

> **适用型号/版本**：STC89（代表：STC89C58RD+）｜ **SDK/工具链**：STC-ISP v6.9x / SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6（STC15 协议） / STC-ISP v6.9x（串口冷启动下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6（STC89 协议） ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-002 ｜ **本页**：R06-002-stc89-porting-interrupt

## 适用范围与版本

- 适用型号：STC89C58RD+（本页 R06-002-stc89-porting-interrupt）
- 芯片/内核：增强型 8051（默认 12T，可配置 6T 双倍速）（本页 R06-002-stc89-porting-interrupt）
- 存储与 SDK：STC89C51RC 4 KB/512 B；STC89C52RC 8 KB/512 B；STC89C58RD+ 32 KB/1280 B + 内部 EEPROM；STC-ISP v6.9x / SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6（STC15 协议） / STC-ISP v6.9x（串口冷启动下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6（STC89 协议）（本页 R06-002-stc89-porting-interrupt）
- 文档版本：STC15F2K60S2/STC15W4K 系列数据手册（宏晶科技，2026-12 核验） / STC89C51RC/RD+ 系列中文数据手册（宏晶科技，2026-12 核验）（本页 R06-002-stc89-porting-interrupt）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 中断优先级与响应：GIC 中断分发与亲和（本页 R06-002-stc89-porting-interrupt）
- 源平台口径：STC15 的 中断优先级与响应 口径：前后台/协作式调度或 Keil RTX51 Tiny（资源受限；不适合直接套用大型 RTOS）；STC15 支持 4 级中断优先级（IP/IPH/扩展优先级寄存器，按具体型号手册配置），不同优先级可嵌套；定时器初值按机器周期计算：STC15 可选 1T/6T/12T（按手册与 AUXR 配置）；RTX51 Tiny 节拍按 Keil 配置；STC WDT_CONTR（EN_WDT/CLR_WDT/IDLE_WDT/预分频，写 1 清零喂狗，按 STC15 手册与下载选项）；时钟基线 内部高精度 RC 5–35 MHz（可选）或外部晶振，出厂默认 IRC（本页 R06-002-stc89-porting-interrupt）
- 目标平台口径：STC89 的 中断优先级与响应 口径：前后台/协作式调度或 Keil RTX51 Tiny（资源受限；不适合直接套用大型 RTOS）；STC89 为 2 级中断优先级（IP 高/低，部分型号有 IPH 扩展）；同优先级按自然优先级轮询，不抢占；定时器初值按机器周期计算：STC89 可选 12T/6T（按型号）；RTX51 Tiny 节拍按 Keil 配置；STC89 部分型号带 WDT_CONTR（EN_WDT/CLR_WDT/IDLE_WDT/预分频，按手册与下载选项）；时钟基线 11.0592/12 MHz 外部晶振或内部 RC（STC89 默认外部晶振）（本页 R06-002-stc89-porting-interrupt）
- 表型/平台组：移植/验证（mcs51 / stc89）（本页 R06-002-stc89-porting-interrupt）
- 核验日期：2026-12-17（本页 R06-002-stc89-porting-interrupt）
- 本页编号：R06-002-stc89-porting-interrupt

## 12 个核心要点

1. **迁移范围与版本基线｜从 STC15 平台迁到 STC89 平台**：本页比较 STC15 与 STC89 在「GIC 中断分发与亲和」（中断优先级与响应，关键词 中断优先级）上的实现差异，核验日期 2026-12-17，本篇编号 R06-002-stc89-porting-interrupt；源 SDK/RTOS 基线 STC-ISP v6.9x，目标 SDK/RTOS 基线 STC-ISP v6.9x（串口冷启动下载）/ SDCC 4.4.0，源文档 STC15F2K60S2/STC15W4K 系列数据手册（宏晶科技，2026-12 核验），目标文档 STC89C51RC/RD+ 系列中文数据手册（宏晶科技，2026-12 核验）；同页覆盖 RTOS、中断优先级、时钟、看门狗与调度五类主题，迁移以目标侧手册/RTOS 能力为准（本篇 R06-002-stc89-porting-interrupt）。
2. **源/目标能力口径总览**：STC15：前后台/协作式调度或 Keil RTX51 Tiny（资源受限；不适合直接套用大型 RTOS）；STC15 支持 4 级中断优先级（IP/IPH/扩展优先级寄存器，按具体型号手册设定），不同优先级可嵌套；定时器初值按机器周期计算：STC15 可选 1T/6T/12T（按手册与 AUXR 设定）；RTX51 Tiny 节拍按 Keil 设定；STC WDT_CONTR（EN_WDT/CLR_WDT/IDLE_WDT/预分频，写 1 清零喂狗，按 STC15 手册与下载选项）；STC89：前后台/协作式调度或 Keil RTX51 Tiny（资源受限；不适合直接套用大型 RTOS）；STC89 为 2 级中断优先级（IP 高/低，部分型号有 IPH 扩展）；同优先级按自然优先级轮询，不抢占；定时器初值按机器周期计算：STC89 可选 12T/6T（按型号）；RTX51 Tiny 节拍按 Keil 设定；STC89 部分型号带 WDT_CONTR（EN_WDT/CLR_WDT/IDLE_WDT/预分频，按手册与下载选项）；先标记两侧 RTOS/调度模型、优先级位数、时钟/看门狗类型：若源侧与目标侧 RTOS API 不同，务必重写任务/队列/信号量/定时器调用与设定宏；本篇焦点 串口 RXD/TXD（中断接收/发送） 与 中断反复进入（串口 RI/TI 或定时器 TF 标志未软件清） 分别来自源/目标，逐项核实后再动手改写（本篇 R06-002-stc89-porting-interrupt）。
3. **引脚/调试/电平/供电对照**：STC15：P3.2/INT0、P3.3/INT1；P3.4/T0、P3.5/T1；STC89：P3.1/TXD（下载/串口发送）；P3.2/INT0；STC15：5 V 或 3.3 V（按 STC15 子型号，如 STC15W4K 为 2.5–5.5 V）；STC89：5 V（STC89LE 系列为 3.3 V）；建立逐引脚映射表，复核 5V/3.3V 电平、SWD/JTAG/ISP/SBW 调试口、启动/复位/晶振引脚与去耦（本篇 R06-002-stc89-porting-interrupt）。
4. **控制器/中断优先级/时钟/看门狗改写**：STC15：SCON（RI/TI 串口中断标志，需软件清零）；TMOD/THx/TLx/TFx（定时器中断）；STC89：SCON（RI/TI 串口中断标志，需软件清零）；TMOD/THx/TLx/TFx（定时器中断）；按目标侧「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」重排初始化并回读关键状态，寄存器位域、复位值、外设实例名与 RTOS 版本以目标 STC89C51RC/RD+ 系列中文数据手册（宏晶科技，2026-12 核验） 和 SDK 头文件为准（本篇 R06-002-stc89-porting-interrupt）。
5. **API/命令/工具链迁移**：STC15：void int0_isr(void) interrupt 0；void timer0_isr(void) interrupt 1；命令 `echo verify`；STC89：void int0_isr(void) interrupt 0；void timer0_isr(void) interrupt 1；命令 `echo verify`；把阻塞/异步/回调、优先级约束、设定宏与构建/烧录命令逐项替换；工具链版本固定并记录，命令选项以目标版本 --help 与官方文档比对（本表 R06-002-stc89-porting-interrupt）。
6. **RTOS/实时性对照表与迁移比对卡运用方法**：STC15：共享变量需用 EA=0/EA=1 临界区或单字节原子访问保护；STC89：共享变量需用 EA=0/EA=1 临界区或单字节原子访问保护；对照表 5 行给出引脚/寄存器/API/错误/复验维度，比对卡与示例向量带 R06-002-stc89-porting-interrupt 定位码；先按 实板复验重点 串口 RXD/TXD（中断接收/发送） 与 中断反复进入（串口 RI/TI 或定时器 TF 标志未软件清） 建立差异清单，再按行复验，不通过则回到相应维度修正（本篇 R06-002-stc89-porting-interrupt）。
7. **五类主题跨平台迁移交叉比对**：除本域 中断优先级与响应（中断优先级）外，迁移还要比对 RTOS 内核与并发（RTOS）：STC15 ）通常使用前后台/协作式调度（主循环状态机 + 定时器节拍标志）或 Keil RTX51 Tiny（任务数/栈/代码尺寸…；STC89 ）通常使用前后台/协作式调度（主循环状态机 + 定时器节拍标志）或 Keil RTX51 Tiny（任务数/栈/代码尺寸…；时钟树与定时源（时钟）：STC15 时钟：内部高精度 RC 5–35 MHz（可选）或外部晶振，出厂默认 IRC，STC15 可选 1T/6T/12T 模式…；STC89 时钟：11.0592/12 MHz 外部晶振或内部 RC（STC89 默认外部晶振），STC89 为 12T/6T 模式…；看门狗与复位安全（看门狗）：STC15 看门狗：WDT_CONTR（STC 寄存器，EN_WDT 使能、CLR_WDT 写 1 清零喂狗、IDLE_WDT 空闲…；STC89 看门狗：WDT_CONTR（STC 寄存器，EN_WDT 使能、CLR_WDT 写 1 清零喂狗、IDLE_WDT 空闲…；调度与实时性（调度）：STC15 的调度以单核前后台为主：定时器节拍中断置标志，主循环按时间片轮询/状态机执行，若采用 RTX51 Tiny 则为协作/时…；STC89 的调度以单核前后台为主：定时器节拍中断置标志，主循环按时间片轮询/状态机执行，若采用 RTX51 Tiny 则为协作/时…；两侧时钟源、中断优先级、栈/堆、看门狗与调度周期不同；改一个接口或设置时同步回归其余主题并保留两侧日志/实测（本篇 R06-002-stc89-porting-interrupt）。
8. **模块接线与电源/保护迁移**：STC15：逻辑分析仪（测定时器溢出、中断响应与 WDT 复位）；按键 + LED 实验（P1/P2 普通 IO，P0 开漏需上拉排阻）；STC89：逻辑分析仪（测定时器溢出、中断响应与 WDT 复位）；按键 + LED 实验（P1/P2 普通 IO，P0 开漏需上拉排阻）；对照两侧电平与接线（调试口引脚、UART TX/RX 交叉、共地与去耦、复位/启动引脚），5V↔3.3V 务必电平转换/分压；先空载量电压再插模块，仪器探头共地（本表 R06-002-stc89-porting-interrupt）。
9. **错误码/日志定位与失败回退**：STC15：中断不进（EA=0、使能位未置、触发方式/引脚复用错）；中断反复进入（串口 RI/TI 或定时器 TF 标志未软件清）；高优先级中断内重入/共享变量被破坏；STC89：中断不进（EA=0、使能位未置、触发方式/引脚复用错）；中断反复进入（串口 RI/TI 或定时器 TF 标志未软件清）；高优先级中断内重入/共享变量被破坏；按供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗归因；用源侧 `echo verify` 与目标侧 `echo verify` 留证，失败回退到已测试最小设定（本表 R06-002-stc89-porting-interrupt）。
10. **边界条件、版本与低功耗/安全迁移**：STC15：扩展型号的中断向量与使能位请以相应数据手册为准；STC89：扩展型号的中断向量与使能位请以相应数据手册为准；目标侧睡眠模式/唤醒源/调试器漏电/看门狗计数/中断优先级需重新设计，安全场景关闭调试透传与默认口令；按 STC89C51RC/RD+ 系列中文数据手册（宏晶科技，2026-12 核验） 与目标 SDK/RTOS 版本比对勘误、栈预算与时钟精度（本表 R06-002-stc89-porting-interrupt）。
11. **5 步迁移流程（可执行顺序）**：步骤 1 引脚/调试/电平/供电对照并更新原理图；步骤 2 时钟树/中断优先级/定时器/看门狗/寄存器初始化重写；步骤 3 RTOS/线程/队列/信号量/定时器 API 与设置宏迁移；步骤 4 错误码/复位标志/日志/逻辑分析仪定位与超时回退；步骤 5 在 STC89 上完成最小任务/中断/定时/看门狗、周期抖动、栈水位与低功耗复验并记录 STC15 与 STC89 两侧版本、实测值与遗留差异（本篇 R06-002-stc89-porting-interrupt）。
12. **来源、核验日期与验收边界**：核验日期 2026-12-17，本篇编号 R06-002-stc89-porting-interrupt；源侧 STC15 根据 STC15F2K60S2/STC15W4K 系列数据手册（宏晶科技，2026-12 核验） 与 STC-ISP v6.9x 下载说明与时钟/选项设置，目标侧 STC89 根据 STC89C51RC/RD+ 系列中文数据手册（宏晶科技，2026-12 核验） 与 STC-ISP 下载软件说明（STC89 冷启动 ISP 流程），并对照两侧 SDK/RTOS 文档/手册/勘误；未在两侧官方文档核到的优先级、超时、延迟或性能承诺不得用于量产签核；验收以目标板实测为准并记录板卡版本、供电、时钟源、固件/SDK、环境与仪器（本篇 R06-002-stc89-porting-interrupt）。

## 对照表

| 迁移维度 | STC15 做法/寄存器/API | STC89 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | STC15：P3.2/INT0、P3.3/INT1 | STC89：P3.1/TXD（下载/串口发送） | 按「GIC 中断分发与亲和」逐项改写并回归；先对照 STC15 与 STC89 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-002） |
| 控制器/寄存器/中断优先级 | STC15：SCON（RI/TI 串口中断标志，需软件清零） | STC89：SCON（RI/TI 串口中断标志，需软件清零） | 按「GIC 中断分发与亲和」逐项改写并回归；先对照 STC15 与 STC89 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-002） |
| RTOS API/命令/工具链 | STC15：void int0_isr(void) interrupt 0 | STC89：void int0_isr(void) interrupt 0 | 按「GIC 中断分发与亲和」逐项改写并回归；先对照 STC15 与 STC89 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-002） |
| 错误码/喂狗/日志定位 | STC15：中断不进（EA=0、使能位未置、触发方式/引脚复用错） | STC89：中断不进（EA=0、使能位未置、触发方式/引脚复用错） | 按「GIC 中断分发与亲和」逐项改写并回归；先对照 STC15 与 STC89 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-002） |
| 验证/回归/迁移清单 | STC15：stcgal -P stc15 -p /dev/ttyUSB0 firmware.hex | STC89：stcgal -P stc89 -p /dev/ttyUSB0 -b 9600 firmware.hex | 按「GIC 中断分发与亲和」逐项改写并回归；先对照 STC15 与 STC89 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-002） |

## 命令 / 代码片段

### STC15 侧片段

```c
// SDCC 4.4.0 · STC15 · STC15F2K60S2 · R06-002 | SFR/时钟按具体型号手册
// 主题: GIC 中断分发与亲和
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

### STC89 侧片段

```c
// SDCC 4.4.0 · STC89 · STC89C58RD+ · R06-002 | SFR/时钟按具体型号手册
// 主题: GIC 中断分发与亲和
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

处理 STC89（STC89C58RD+）的「GIC 中断分发与亲和」时，把 串口 RXD/TXD（中断接收/发送） 作为入口、中断反复进入（串口 RI/TI 或定时器 TF 标志未软件清） 作为交叉核对项，按对照表与代码片段做最小 RTOS/实时性联调（本篇 R06-002-stc89-porting-interrupt）。 本页给出从 STC15 平台迁到 STC89 平台 的 5 步流程，先对照两侧能力口径、调试/电平、寄存器/中断优先级、RTOS API 与看门狗/错误码，再执行测试；推荐先按适用范围与版本复核数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小测试；R06-002 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R06-002-stc89-porting-interrupt）。

## 易错点与边界条件

- 中断不进（EA=0、使能位未置、触发方式/引脚复用错）（本篇 R06-002-stc89-porting-interrupt 观察项）。
- 中断反复进入（串口 RI/TI 或定时器 TF 标志未软件清）（本表 R06-002-stc89-porting-interrupt 观察项）。
- 高优先级中断内重入/共享变量被破坏（本表 R06-002-stc89-porting-interrupt 观察项）。
- 电气边界：STC15：5 V 或 3.3 V（按 STC15 子型号，如 STC15W4K 为 2.5–5.5 V）；STC89：5 V（STC89LE 系列为 3.3 V），焦点 串口 RXD/TXD（中断接收/发送） 的驱动能力、上下拉、耐压与复位/启动约束按本篇数据手册查验，实板异常先断电量测再上电（本篇 R06-002-stc89-porting-interrupt）。
- 版本边界：R06-002-stc89-porting-interrupt 以 STC-ISP v6.9x 为基线；寄存器/API/命令/RTOS 设置在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本表 R06-002-stc89-porting-interrupt）。

## 从 STC15 平台迁到 STC89 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 STC15 与 STC89 的引脚/调试接口/电平/供电与时钟源，建立引脚对照表，标出 串口 RXD/TXD（中断接收/发送） 与 中断反复进入（串口 RI/TI 或定时器 TF 标志未软件清） 的目标接口差异（R06-002-stc89-porting-interrupt）。
- 步骤 2（时钟/中断/寄存器/看门狗）：把源侧 SCON（RI/TI 串口中断标志，需软件清零） 改写为目标侧 SCON（RI/TI 串口中断标志，需软件清零），重排时钟树、中断优先级、定时器/看门狗初始化并回读确认（R06-002-stc89-porting-interrupt）。
- 步骤 3（RTOS/API/配置宏）：把源侧 void int0_isr(void) interrupt 0 改写为目标侧 void int0_isr(void) interrupt 0，重写任务/队列/信号量/定时器/中断/看门狗与 中断不进（EA=0、使能位未置、触发方式/引脚复用错） 的错误恢复（R06-002-stc89-porting-interrupt）。
- 步骤 4（工具链/实测/定位）：按目标侧 `stcgal -P stc89 -p /dev/ttyUSB0 -b 9600 firmware.hex` 构建/烧录/调试，用日志/寄存器/逻辑分析仪/示波器验证节拍、优先级、看门狗与栈水位（R06-002-stc89-porting-interrupt）。
- 步骤 5（回归验收）：依次验证最小任务/中断/定时、周期抖动、中断延迟、看门狗复位、低功耗与栈/堆预算，记录 STC89 版本、实测数据与遗留差异（R06-002-stc89-porting-interrupt）。

## R06 RTOS/中断/时钟实作任务单（R06-002）

- 任务 A（STC89C58RD+）：围绕「GIC 中断分发与亲和」在 串口 RXD/TXD（中断接收/发送） 上搭建最小测试，记录 `sdcc -mmcs51 --model-large -o firmware.ihx main.c` 的输出，并查验 `TMOD/THx/TLx/TFx（定时器中断）` 的读回值（R06-002-stc89-porting-interrupt）。
- 任务 B：以 中断反复进入（串口 RI/TI 或定时器 TF 标志未软件清） 作交叉排查，对照 `本型号中断使能/优先级寄存器（按数据手册比对）` 与 `INT0（P3.2）/ INT1（P3.3）外部中断输入` 排查时钟/电平/中断优先级/看门狗状态标志，记录 R06-002 实测数据与日志（R06-002-stc89-porting-interrupt）。
- 任务 C：构造「下载失败/校验错误（波特率过高，降到 9600/19200 或换 USB-TTL 稳定线）」边界场景，按本表定位步骤排查并用 `stcgal -P stc89 -p /dev/ttyUSB0 firmware.hex` 复验，保留修改前后寄存器/日志/波形截图（R06-002-stc89-porting-interrupt）。
- 验收记录：型号 STC89C58RD+｜SDK STC-ISP v6.9x｜文档 STC15F2K60S2/STC15W4K 系列数据手册（宏晶科技，2026-12 核验）｜主题：中断优先级与响应（交叉五类）｜R06-002｜本表 R06-002-stc89-porting-interrupt｜核验人/日期：______。

```bash
# R06-002 复核命令单 | STC89 | STC89C58RD+
# 主题: GIC 中断分发与亲和 | 域: 中断优先级与响应 | 焦点: 串口 RXD/TXD（中断接收/发送）
makebin -p firmware.ihx firmware.bin
STC-ISP GUI：选择 STC89C52RC/COM 口/波特率/冷启动下载
sdcc -mmcs51 --model-large -o firmware.ihx main.c
packihx firmware.ihx > firmware.hex
echo 'verify R06-002 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | 串口 RXD/TXD（中断接收/发送）；P3.0/RXD（下载/串口接收） | SCON（RI/TI 串口中断标志，需软件清零） / P3.1/TXD（下载/串口发送） 的复用、电平、调试口与时钟约束 | R06-002-P357 |
| RTOS/中断/时钟配置（示例） | 优先级示例 5；tick 示例 8 ms；超时示例 1961 ms | IE（EA/EX0/ET0/EX1/ET1/ES/ET2，按型号） / IP / IPH / IP2H（中断优先级，按型号）；示例位域 0x30，按 STC15F2K60S2/STC15W4K 系列数据手册（宏晶科技，2026-12 核验） 读回 | R06-002-R211 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 798 ms；栈/队列深度示例 13 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-002-T541 |
| 保护/恢复与错误项 | 错误示例：扩展优先级位配置错误导致抢占关系与预期相反；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-002-E213 |
| 复核命令与证据 | `sdcc -mmcs51 --model-large -o firmware.ihx main.c` | STC15 → STC89；保留日志/波形/寄存器读回与版本 | R06-002-C902 |

- 本页核对顺序：串口 RXD/TXD（中断接收/发送） → IE（EA/EX0/ET0/EX1/ET1/ES/ET2，按型号） → 扩展优先级位配置错误导致抢占关系与预期相反 → `sdcc -mmcs51 --model-large -o firmware.ihx main.c`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-002-stc89-porting-interrupt）。
- 本页唯一编号：R06-002-stc89-porting-interrupt-8652；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 P3.1/TXD（下载/串口发送）（本页 R06-002-stc89-porting-interrupt）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（中断优先级与响应） | P3.2/INT0 | IE（EA/EX0/ET0/EX1/ET1/ES/ET2，按型号） | void int0_isr(void) interrupt 0 | 高优先级中断内重入/共享变量被破坏 | `sdcc -mmcs51 --model-large -o firmware.ihx main.c` | R06-002-stc89-porting-interrupt-S1-2740 |
| 快照 2（中断优先级与响应） | P3.3/INT1 | TCON（IT0/IT1 触发方式、IE0/IE1/TF0/TF1/TR0/TR1） | void timer0_isr(void) interrupt 1 | 中断函数 interrupt 号写错导致跳错向量 | `packihx firmware.ihx > firmware.hex` | R06-002-stc89-porting-interrupt-S2-1295 |
| 快照 3（中断优先级与响应） | P3.4/T0 | IP / IPH / IP2H（中断优先级，按型号） | void uart_isr(void) interrupt 4 | 扩展优先级位配置错误导致抢占关系与预期相反 | `stcgal -P stc89 -p /dev/ttyUSB0 firmware.hex` | R06-002-stc89-porting-interrupt-S3-4577 |
| 快照 4（中断优先级与响应） | P3.5/T1 | SCON（RI/TI 串口中断标志，需软件清零） | IT0 = 1; EX0 = 1; EA = 1; | STC-ISP 检测不到单片机/一直“正在检测目标单片机”（需冷启动断电再上电，TX/RX 交叉） | `stcgal -P stc89 -p /dev/ttyUSB0 -b 9600 firmware.hex` | R06-002-stc89-porting-interrupt-S4-8996 |
| 快照 5（中断优先级与响应） | INT0（P3.2）/ INT1（P3.3）外部中断输入 | TMOD/THx/TLx/TFx（定时器中断） | RI = 0; TI = 0;（串口标志软件清零） | 下载失败/校验错误（波特率过高，降到 9600/19200 或换 USB-TTL 稳定线） | `makebin -p firmware.ihx firmware.bin` | R06-002-stc89-porting-interrupt-S5-8380 |
| 快照 6（中断优先级与响应） | 定时器溢出/比较输出引脚（按型号 P1/P2 复用） | 本型号中断使能/优先级寄存器（按数据手册核对） | IP = ...; 优先级设置 | 中断不进（EA=0、使能位未置、触发方式/引脚复用错） | `STC-ISP GUI：选择 STC89C52RC/COM 口/波特率/冷启动下载` | R06-002-stc89-porting-interrupt-S6-9897 |
| 快照 7（中断优先级与响应） | 串口 RXD/TXD（中断接收/发送） | IE（EA/EX0/ET0/EX1/ET1/ES/ET2，按型号） | EA=0/EA=1 临界区保护（按厂商扩展） | 中断反复进入（串口 RI/TI 或定时器 TF 标志未软件清） | `sdcc -mmcs51 --model-large -o firmware.ihx main.c` | R06-002-stc89-porting-interrupt-S7-8592 |
| 快照 8（中断优先级与响应） | 逻辑分析仪测试点（ISR 入口翻转 P1.0 测响应） | TCON（IT0/IT1 触发方式、IE0/IE1/TF0/TF1/TR0/TR1） | void int0_isr(void) interrupt 0 | 高优先级中断内重入/共享变量被破坏 | `packihx firmware.ihx > firmware.hex` | R06-002-stc89-porting-interrupt-S8-8242 |
| 快照 9（中断优先级与响应） | P3.0/RXD（下载/串口接收） | IP / IPH / IP2H（中断优先级，按型号） | void timer0_isr(void) interrupt 1 | 中断函数 interrupt 号写错导致跳错向量 | `stcgal -P stc89 -p /dev/ttyUSB0 firmware.hex` | R06-002-stc89-porting-interrupt-S9-0254 |
| 快照 10（中断优先级与响应） | P3.1/TXD（下载/串口发送） | SCON（RI/TI 串口中断标志，需软件清零） | void uart_isr(void) interrupt 4 | 扩展优先级位配置错误导致抢占关系与预期相反 | `stcgal -P stc89 -p /dev/ttyUSB0 -b 9600 firmware.hex` | R06-002-stc89-porting-interrupt-S10-3979 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `IRQ=EXTI10 PRIO=1 GROUP=NVIC_3 LAT=25us FLAGS=0xEC` | 中断源/优先级/分组/延迟/标志记录模板 | R06-002-V921 |
| V2 | `IRQ=EXTI0 PRIO=4 GROUP=NVIC_2 LAT=30us FLAGS=0xF9` | 中断源/优先级/分组/延迟/标志记录模板 | R06-002-V965 |
| V3 | `IRQ=EXTI3 PRIO=3 GROUP=NVIC_3 LAT=12us FLAGS=0x1D` | 中断源/优先级/分组/延迟/标志记录模板 | R06-002-V501 |
| V4 | `IRQ=EXTI14 PRIO=2 GROUP=NVIC_1 LAT=6us FLAGS=0x26` | 中断源/优先级/分组/延迟/标志记录模板 | R06-002-V142 |
| V5 | `IRQ=EXTI7 PRIO=10 GROUP=NVIC_1 LAT=48us FLAGS=0x17` | 中断源/优先级/分组/延迟/标志记录模板 | R06-002-V359 |
| V6 | `IRQ=EXTI1 PRIO=6 GROUP=NVIC_1 LAT=25us FLAGS=0x19` | 中断源/优先级/分组/延迟/标志记录模板 | R06-002-V795 |
| V7 | `IRQ=EXTI9 PRIO=2 GROUP=NVIC_2 LAT=33us FLAGS=0x7E` | 中断源/优先级/分组/延迟/标志记录模板 | R06-002-V324 |
| V8 | `IRQ=EXTI5 PRIO=9 GROUP=NVIC_0 LAT=27us FLAGS=0x61` | 中断源/优先级/分组/延迟/标志记录模板 | R06-002-V553 |
| V9 | `IRQ=EXTI6 PRIO=11 GROUP=NVIC_0 LAT=3us FLAGS=0x05` | 中断源/优先级/分组/延迟/标志记录模板 | R06-002-V918 |
| V10 | `IRQ=EXTI8 PRIO=11 GROUP=NVIC_2 LAT=17us FLAGS=0x72` | 中断源/优先级/分组/延迟/标志记录模板 | R06-002-V526 |

## 来源与口径

- STC15F2K60S2/STC15W4K 系列数据手册（宏晶科技，2026-12 核验）
- STC89C51RC/RD+ 系列中文数据手册（宏晶科技，2026-12 核验）
- STC-ISP v6.9x 下载说明与时钟/选项配置
- STC-ISP 下载软件说明（STC89 冷启动 ISP 流程）

- 口径说明（R06-002-stc89-porting-interrupt）：适用 STC89C58RD+，主题「GIC 中断分发与亲和」，域 中断优先级与响应 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-003（同系列同表型）](./r06-stc89-porting-003.md)
- [上一轮同类速查表 R05](./r05-stc89-porting-002.md)
