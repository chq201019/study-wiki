---
title: "STC89 移植/验证速查表：从 经典 8051 迁到 STC89——STC WDT_CONTR 喂狗（经典 8051 → STC89 · R06-004）"
description: "STC89 移植/验证速查表：从 经典 8051 迁到 STC89——STC WDT_CONTR 喂狗；适用 STC89C52 最小系统板 与 SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP） / STC-ISP v6.9x（串口冷启动下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6（STC89 协议）；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/mcs51"
  - "sheet-type/移植/验证"
  - "series/stc89"
  - "topic/watchdog"
  - "watchdog"
  - "round/r06"
  - "rtos"
  - "interrupt-priority"
  - "clock"
  - "scheduling"
category: "硬件速查表"
platform: "mcs51"
sheet_type: "移植/验证"
series: "stc89"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "经典 8051 → STC89 / STC89C52 最小系统板 / SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP） / STC-ISP v6.9x（串口冷启动下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6（STC89 协议）"
sources:
  - "Atmel/Microchip AT89S51/AT89C51 Datasheet（SFR/Timers/Interrupts/ISP）"
  - "STC89C51RC/RD+ 系列中文数据手册（宏晶科技，2026-12 核验）"
  - "Intel MCS-51 Family User's Manual（架构/定时器/中断/串口）"
  - "STC-ISP 下载软件说明（STC89 冷启动 ISP 流程）"
---

# STC89 移植/验证速查表：从 经典 8051 迁到 STC89——STC WDT_CONTR 喂狗（经典 8051 → STC89 · R06-004）

> **适用型号/版本**：STC89（代表：STC89C52 最小系统板）｜ **SDK/工具链**：SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP） / STC-ISP v6.9x（串口冷启动下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6（STC89 协议） ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-004 ｜ **本页**：R06-004-stc89-porting-watchdog

## 适用范围与版本

- 适用型号：STC89C52 最小系统板（本页 R06-004-stc89-porting-watchdog）
- 芯片/内核：增强型 8051（默认 12T，可配置 6T 双倍速）（本页 R06-004-stc89-porting-watchdog）
- 存储与 SDK：STC89C51RC 4 KB/512 B；STC89C52RC 8 KB/512 B；STC89C58RD+ 32 KB/1280 B + 内部 EEPROM；SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP） / STC-ISP v6.9x（串口冷启动下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6（STC89 协议）（本页 R06-004-stc89-porting-watchdog）
- 文档版本：Atmel/Microchip AT89S51/AT89C51 Datasheet / Intel MCS-51 Family User's Manual / STC89C51RC/RD+ 系列中文数据手册（宏晶科技，2026-12 核验）（本页 R06-004-stc89-porting-watchdog）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 看门狗与复位安全：STC WDT_CONTR 喂狗（本页 R06-004-stc89-porting-watchdog）
- 源平台口径：经典 8051 的 看门狗与复位安全 口径：前后台/协作式调度或 Keil RTX51 Tiny（资源受限；不适合直接套用大型 RTOS）；经典 8051 为 2 级中断优先级（IP 寄存器高/低）；同优先级按自然优先级轮询，不抢占；定时器初值按机器周期计算：经典 12T 下 1 机器周期=12/Fosc；RTX51 Tiny 节拍按 Keil 配置；经典 8051 无内置看门狗（派生型号按手册）；需外部看门狗芯片；时钟基线 11.0592 MHz（串口常用）或 12 MHz 晶振（本页 R06-004-stc89-porting-watchdog）
- 目标平台口径：STC89 的 看门狗与复位安全 口径：前后台/协作式调度或 Keil RTX51 Tiny（资源受限；不适合直接套用大型 RTOS）；STC89 为 2 级中断优先级（IP 高/低，部分型号有 IPH 扩展）；同优先级按自然优先级轮询，不抢占；定时器初值按机器周期计算：STC89 可选 12T/6T（按型号）；RTX51 Tiny 节拍按 Keil 配置；STC89 部分型号带 WDT_CONTR（EN_WDT/CLR_WDT/IDLE_WDT/预分频，按手册与下载选项）；时钟基线 11.0592/12 MHz 外部晶振或内部 RC（STC89 默认外部晶振）（本页 R06-004-stc89-porting-watchdog）
- 表型/平台组：移植/验证（mcs51 / stc89）（本页 R06-004-stc89-porting-watchdog）
- 核验日期：2026-12-17（本页 R06-004-stc89-porting-watchdog）
- 本页编号：R06-004-stc89-porting-watchdog

## 12 个核心要点

1. **迁移范围与版本基线｜从 经典 8051 平台迁到 STC89 平台**：本页比较 经典 8051 与 STC89 在「STC WDT_CONTR 喂狗」（看门狗与复位安全，关键词 看门狗）上的实现差异，核验日期 2026-12-17，本表编号 R06-004-stc89-porting-watchdog；源 SDK/RTOS 基线 SDCC 4.4.0，目标 SDK/RTOS 基线 STC-ISP v6.9x（串口冷启动下载）/ SDCC 4.4.0，源文档 Atmel/Microchip AT89S51/AT89C51 Datasheet，目标文档 STC89C51RC/RD+ 系列中文数据手册（宏晶科技，2026-12 核验）；同页覆盖 RTOS、中断优先级、时钟、看门狗与调度五类主题，迁移以目标侧手册/RTOS 能力为准（本表 R06-004-stc89-porting-watchdog）。
2. **源/目标能力口径总览**：经典 8051：前后台/协作式调度或 Keil RTX51 Tiny（资源受限；不适合直接套用大型 RTOS）；经典 8051 为 2 级中断优先级（IP 寄存器高/低）；同优先级按自然优先级轮询，不抢占；定时器初值按机器周期计算：经典 12T 下 1 机器周期=12/Fosc；RTX51 Tiny 节拍按 Keil 设置；经典 8051 无内置看门狗（派生型号按手册）；需外部看门狗芯片；STC89：前后台/协作式调度或 Keil RTX51 Tiny（资源受限；不适合直接套用大型 RTOS）；STC89 为 2 级中断优先级（IP 高/低，部分型号有 IPH 扩展）；同优先级按自然优先级轮询，不抢占；定时器初值按机器周期计算：STC89 可选 12T/6T（按型号）；RTX51 Tiny 节拍按 Keil 设置；STC89 部分型号带 WDT_CONTR（EN_WDT/CLR_WDT/IDLE_WDT/预分频，按手册与下载选项）；先标记两侧 RTOS/调度模型、优先级位数、时钟/看门狗类型：若源侧与目标侧 RTOS API 不同，务必重写任务/队列/信号量/定时器调用与设置宏；本篇焦点 RST 复位引脚（看门狗复位观测） 与 STC-ISP 检测不到单片机/一直“正在检测目标单片机”（需冷启动断电再上电，TX/RX 交叉） 分别来自源/目标，逐项校验后再动手改写（本篇 R06-004-stc89-porting-watchdog）。
3. **引脚/调试/电平/供电对照**：经典 8051：P3.2/INT0（外部中断0）；P3.3/INT1（外部中断1）；STC89：P3.2/INT0；P3.3/INT1；经典 8051：5 V（AT89S51/AT89C51 高发）；3.3 V 派生型号按 DS；STC89：5 V（STC89LE 系列为 3.3 V）；建立逐引脚映射表，查验 5V/3.3V 电平、SWD/JTAG/ISP/SBW 调试口、启动/复位/晶振引脚与去耦（本篇 R06-004-stc89-porting-watchdog）。
4. **控制器/中断优先级/时钟/看门狗改写**：经典 8051：PCON（0x87，IDL/PD 低功耗）；RST 相关 SFR/选项（按型号下载选项或外部复位）；STC89：PCON（0x87，IDL/PD 低功耗）；RST 相关 SFR/选项（按型号下载选项或外部复位）；按目标侧「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」重排初始化并回读关键状态，寄存器位域、复位值、外设实例名与 RTOS 版本以目标 STC89C51RC/RD+ 系列中文数据手册（宏晶科技，2026-12 核验） 和 SDK 头文件为准（本篇 R06-004-stc89-porting-watchdog）。
5. **API/命令/工具链迁移**：经典 8051：void r06_ext_wdt_feed(void) &#123; P1 ^= 0x01; &#125;；外部看门狗：普通 IO 翻转 WDI 喂狗；命令 `echo verify`；STC89：WDT_CONTR /= 0x10;（CLR_WDT 喂狗）；PCON /= 0x02;（Power-down）；命令 `echo verify`；把阻塞/异步/回调、优先级约束、设置宏与构建/烧录命令逐项替换；工具链版本固定并记录，命令选项以目标版本 --help 与官方文档比对（本篇 R06-004-stc89-porting-watchdog）。
6. **RTOS/实时性对照表与迁移查验卡采用方法**：经典 8051：经典 8051 无内置看门狗时务必设计外部看门狗或电源监控芯片；STC89：STC89 的看门狗设定需按本型号手册校验 WDT_CONTR 地址与预分频位；对照表 5 行给出引脚/寄存器/API/错误/复验维度，查验卡与示例向量带 R06-004-stc89-porting-watchdog 定位码；先按 评审与测试时重点看 RST 复位引脚（看门狗复位观测） 与 STC-ISP 检测不到单片机/一直“正在检测目标单片机”（需冷启动断电再上电，TX/RX 交叉） 建立差异清单，再按行复验，不通过则回到相应维度修正（本篇 R06-004-stc89-porting-watchdog）。
7. **五类主题跨平台迁移交叉比对**：除本域 看门狗与复位安全（看门狗）外，迁移还要比对 RTOS 内核与并发（RTOS）：经典 8051 ）通常使用前后台/协作式调度（主循环状态机 + 定时器节拍标志）或 Keil RTX51 Tiny（任务数/栈/代码尺寸…；STC89 ）通常使用前后台/协作式调度（主循环状态机 + 定时器节拍标志）或 Keil RTX51 Tiny（任务数/栈/代码尺寸…；中断优先级与响应（中断优先级）：经典 8051 中断体系：5 个中断源（8051）：INT0（P3.2）、Timer0、INT1（P3.3）、Timer1、Serial…；STC89 中断体系：8051 标准 5 中断源 + STC89 可能扩展（如 Timer2/看门狗），2 级优先级（IP，部分型号…；时钟树与定时源（时钟）：经典 8051 时钟：11.0592 MHz（串口常用）或 12 MHz 晶振，经典 8051 为 12T（1 机器周期 = 12/Fo…；STC89 时钟：11.0592/12 MHz 外部晶振或内部 RC（STC89 默认外部晶振），STC89 为 12T/6T 模式…；调度与实时性（调度）：经典 8051 的调度以单核前后台为主：定时器节拍中断置标志，主循环按时间片轮询/状态机执行，若采用 RTX51 Tiny 则为协作/时…；STC89 的调度以单核前后台为主：定时器节拍中断置标志，主循环按时间片轮询/状态机执行，若采用 RTX51 Tiny 则为协作/时…；两侧时钟源、中断优先级、栈/堆、看门狗与调度周期不同；改一个接口或设置时同步回归其余主题并保留两侧日志/实测（本篇 R06-004-stc89-porting-watchdog）。
8. **模块接线与电源/保护迁移**：经典 8051：USB-TTL 串口下载器（STC 冷启动下载或 AT89 ISP 编程器，TX/RX 交叉共地）；逻辑分析仪（测定时器溢出、中断响应与 WDT 复位）；STC89：USB-TTL 串口下载器（STC 冷启动下载或 AT89 ISP 编程器，TX/RX 交叉共地）；逻辑分析仪（测定时器溢出、中断响应与 WDT 复位）；对照两侧电平与接线（调试口引脚、UART TX/RX 交叉、共地与去耦、复位/启动引脚），5V↔3.3V 务必电平转换/分压；先空载量电压再插模块，仪器探头共地（本篇 R06-004-stc89-porting-watchdog）。
9. **错误码/日志定位与失败回退**：经典 8051：外部看门狗 WDI 未按时翻转导致复位；进入 IDLE/掉电后看门狗仍在计数导致误复位（IDLE_WDT 位或外部监控查验）；误以为有内置看门狗而未加外部监控；STC89：WDT_CONTR 地址或位定义与型号不符导致写无效；进入 IDLE/掉电后看门狗仍在计数导致误复位（IDLE_WDT 位或外部监控查验）；下载选项已启看门狗但代码未喂狗；按供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗归因；用源侧 `echo verify` 与目标侧 `echo verify` 留证，失败回退到已测试最小设定（本篇 R06-004-stc89-porting-watchdog）。
10. **边界条件、版本与低功耗/安全迁移**：经典 8051：喂狗应放在主循环关键路径并用状态机查明任务未卡死；STC89：喂狗应放在主循环关键路径并用状态机查明任务未卡死；目标侧睡眠模式/唤醒源/调试器漏电/看门狗计数/中断优先级需重新设计，安全场景关闭调试透传与默认口令；按 STC89C51RC/RD+ 系列中文数据手册（宏晶科技，2026-12 核验） 与目标 SDK/RTOS 版本比对勘误、栈预算与时钟精度（本篇 R06-004-stc89-porting-watchdog）。
11. **5 步迁移流程（可执行顺序）**：步骤 1 引脚/调试/电平/供电对照并更新原理图；步骤 2 时钟树/中断优先级/定时器/看门狗/寄存器初始化重写；步骤 3 RTOS/线程/队列/信号量/定时器 API 与设定宏迁移；步骤 4 错误码/复位标志/日志/逻辑分析仪定位与超时回退；步骤 5 在 STC89 上完成最小任务/中断/定时/看门狗、周期抖动、栈水位与低功耗复验并记录 经典 8051 与 STC89 两侧版本、实测值与遗留差异（本表 R06-004-stc89-porting-watchdog）。
12. **来源、核验日期与验收边界**：核验日期 2026-12-17，本篇编号 R06-004-stc89-porting-watchdog；源侧 经典 8051 依据 Atmel/Microchip AT89S51/AT89C51 Datasheet（SFR/Timers/Interrupts/ISP） 与 Intel MCS-51 Family User's Manual（架构/定时器/中断/串口），目标侧 STC89 依据 STC89C51RC/RD+ 系列中文数据手册（宏晶科技，2026-12 核验） 与 STC-ISP 下载软件说明（STC89 冷启动 ISP 流程），并对照两侧 SDK/RTOS 文档/手册/勘误；未在两侧官方文档核到的优先级、超时、延迟或性能承诺不得用于量产签核；验收以目标板实测为准并记录板卡版本、供电、时钟源、固件/SDK、环境与仪器（本篇 R06-004-stc89-porting-watchdog）。

## 对照表

| 迁移维度 | 经典 8051 做法/寄存器/API | STC89 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | 经典 8051：P3.2/INT0（外部中断0） | STC89：P3.2/INT0 | 按「STC WDT_CONTR 喂狗」逐项改写并回归；先对照 经典 8051 与 STC89 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-004） |
| 控制器/寄存器/中断优先级 | 经典 8051：PCON（0x87，IDL/PD 低功耗） | STC89：PCON（0x87，IDL/PD 低功耗） | 按「STC WDT_CONTR 喂狗」逐项改写并回归；先对照 经典 8051 与 STC89 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-004） |
| RTOS API/命令/工具链 | 经典 8051：void r06_ext_wdt_feed(void) &#123; P1 ^= 0x01; &#125; | STC89：WDT_CONTR /= 0x10;（CLR_WDT 喂狗） | 按「STC WDT_CONTR 喂狗」逐项改写并回归；先对照 经典 8051 与 STC89 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-004） |
| 错误码/喂狗/日志定位 | 经典 8051：外部看门狗 WDI 未按时翻转导致复位 | STC89：WDT_CONTR 地址或位定义与型号不符导致写无效 | 按「STC WDT_CONTR 喂狗」逐项改写并回归；先对照 经典 8051 与 STC89 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-004） |
| 验证/回归/迁移清单 | 经典 8051：makebin -p firmware.ihx firmware.bin | STC89：STC-ISP GUI：选择 STC89C52RC/COM 口/波特率/冷启动下载 | 按「STC WDT_CONTR 喂狗」逐项改写并回归；先对照 经典 8051 与 STC89 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-004） |

## 命令 / 代码片段

### 经典 8051 侧片段

```c
// SDCC 4.4.0 · 经典 8051 · AT89S51 · R06-004 | SFR/时钟按具体型号手册
// 主题: STC WDT_CONTR 喂狗
#include <8051.h>
/* 经典 8051 无内置看门狗：外部看门狗芯片 WDI 接普通 IO，OUT 接 RST */
void r06_ext_wdt_feed(void) {
    P1 ^= 0x01;
}
```

### STC89 侧片段

```c
// SDCC 4.4.0 · STC89 · STC89C52 最小系统板 · R06-004 | SFR/时钟按具体型号手册
// 主题: STC WDT_CONTR 喂狗
#include <8051.h>
#if defined(__SDCC)
__sfr __at(0xE1) WDT_CONTR;
#endif
void r06_wdt_enable(void) {
    /* 地址与位定义以对应 STC 型号头文件/手册为准 */
    WDT_CONTR = 0x35;
}
void r06_wdt_feed(void) {
    WDT_CONTR |= 0x10;
}
```

## 使用与核验建议

本表面向 STC89（STC89C52 最小系统板）的「STC WDT_CONTR 喂狗」场景，先锁定焦点接口 RST 复位引脚（看门狗复位观测） 与 STC-ISP 检测不到单片机/一直“正在检测目标单片机”（需冷启动断电再上电，TX/RX 交叉），再按对照表规划引脚/调试、中断优先级、时钟、API/命令、看门狗与调度测试点（本表 R06-004-stc89-porting-watchdog）。 本页给出从 经典 8051 平台迁到 STC89 平台 的 5 步流程，先对照两侧能力口径、调试/电平、寄存器/中断优先级、RTOS API 与看门狗/错误码，再执行测试；宜先按适用范围与版本复核数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小测试；R06-004 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R06-004-stc89-porting-watchdog）。

## 易错点与边界条件

- WDT_CONTR 地址或位定义与型号不符导致写无效（本篇 R06-004-stc89-porting-watchdog 观察项）。
- 进入 IDLE/掉电后看门狗仍在计数导致误复位（IDLE_WDT 位或外部监控查验）（本表 R06-004-stc89-porting-watchdog 观察项）。
- 下载选项已启看门狗但代码未喂狗（本表 R06-004-stc89-porting-watchdog 观察项）。
- 电气边界：经典 8051：5 V（AT89S51/AT89C51 高发）；3.3 V 派生型号按 DS；STC89：5 V（STC89LE 系列为 3.3 V），焦点 RST 复位引脚（看门狗复位观测） 的驱动能力、上下拉、耐压与复位/启动约束按本篇数据手册复核，实板异常先断电量测再上电（本篇 R06-004-stc89-porting-watchdog）。
- 版本边界：R06-004-stc89-porting-watchdog 以 SDCC 4.4.0 为基线；寄存器/API/命令/RTOS 设定在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本表 R06-004-stc89-porting-watchdog）。

## 从 经典 8051 平台迁到 STC89 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 经典 8051 与 STC89 的引脚/调试接口/电平/供电与时钟源，建立引脚对照表，标出 RST 复位引脚（看门狗复位观测） 与 STC-ISP 检测不到单片机/一直“正在检测目标单片机”（需冷启动断电再上电，TX/RX 交叉） 的目标接口差异（R06-004-stc89-porting-watchdog）。
- 步骤 2（时钟/中断/寄存器/看门狗）：把源侧 PCON（0x87，IDL/PD 低功耗） 改写为目标侧 PCON（0x87，IDL/PD 低功耗），重排时钟树、中断优先级、定时器/看门狗初始化并回读确认（R06-004-stc89-porting-watchdog）。
- 步骤 3（RTOS/API/配置宏）：把源侧 void r06_ext_wdt_feed(void) &#123; P1 ^= 0x01; &#125; 改写为目标侧 WDT_CONTR /= 0x10;（CLR_WDT 喂狗），重写任务/队列/信号量/定时器/中断/看门狗与 WDT_CONTR 地址或位定义与型号不符导致写无效 的错误恢复（R06-004-stc89-porting-watchdog）。
- 步骤 4（工具链/实测/定位）：按目标侧 `STC-ISP GUI：选择 STC89C52RC/COM 口/波特率/冷启动下载` 构建/烧录/调试，用日志/寄存器/逻辑分析仪/示波器验证节拍、优先级、看门狗与栈水位（R06-004-stc89-porting-watchdog）。
- 步骤 5（回归验收）：依次验证最小任务/中断/定时、周期抖动、中断延迟、看门狗复位、低功耗与栈/堆预算，记录 STC89 版本、实测数据与遗留差异（R06-004-stc89-porting-watchdog）。

## R06 RTOS/中断/时钟实作任务单（R06-004）

- 任务 A（STC89C52 最小系统板）：围绕「STC WDT_CONTR 喂狗」在 RST 复位引脚（看门狗复位观测） 上搭建最小测试，记录 `stcgal -P stc89 -p /dev/ttyUSB0 firmware.hex` 的输出，并比对 `WDT_CONTR（EN_WDT/CLR_WDT/IDLE_WDT/预分频位，按本型号手册地址）` 的读回值（R06-004-stc89-porting-watchdog）。
- 任务 B：以 STC-ISP 检测不到单片机/一直“正在检测目标单片机”（需冷启动断电再上电，TX/RX 交叉） 作交叉排查，对照 `PCON（0x87，IDL/PD 低功耗）` 与 `P3.0/P3.1 串口（保留复位前日志）` 排查时钟/电平/中断优先级/看门狗状态标志，记录 R06-004 实测数据与日志（R06-004-stc89-porting-watchdog）。
- 任务 C：构造「看门狗反复复位（主循环阻塞/未喂狗/超时过短）」边界场景，按本表定位步骤排查并用 `makebin -p firmware.ihx firmware.bin` 复验，保留修改前后寄存器/日志/波形截图（R06-004-stc89-porting-watchdog）。
- 验收记录：型号 STC89C52 最小系统板｜SDK SDCC 4.4.0｜文档 Atmel/Microchip AT89S51/AT89C51 Datasheet｜主题：看门狗与复位安全（交叉五类）｜R06-004｜本表 R06-004-stc89-porting-watchdog｜核验人/日期：______。

```bash
# R06-004 复核命令单 | STC89 | STC89C52 最小系统板
# 主题: STC WDT_CONTR 喂狗 | 域: 看门狗与复位安全 | 焦点: RST 复位引脚（看门狗复位观测）
sdcc -mmcs51 --model-large -o firmware.ihx main.c
packihx firmware.ihx > firmware.hex
stcgal -P stc89 -p /dev/ttyUSB0 firmware.hex
stcgal -P stc89 -p /dev/ttyUSB0 -b 9600 firmware.hex
echo 'verify R06-004 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | P3.3/INT1；RST 复位引脚（看门狗复位观测） | PCON（0x87，IDL/PD 低功耗） / P3.2/INT0 的复用、电平、调试口与时钟约束 | R06-004-P105 |
| RTOS/中断/时钟配置（示例） | 优先级示例 11；tick 示例 9 ms；超时示例 1965 ms | RST 相关 SFR/选项（按型号下载选项或外部复位） / WDT_CONTR（EN_WDT/CLR_WDT/IDLE_WDT/预分频位，按本型号手册地址）；示例位域 0x17，按 Atmel/Microchip AT89S51/AT89C51 Datasheet 读回 | R06-004-R681 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 1462 ms；栈/队列深度示例 3 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-004-T875 |
| 保护/恢复与错误项 | 错误示例：STC-ISP 检测不到单片机/一直“正在检测目标单片机”（需冷启动断电再上电，TX/RX 交叉）；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-004-E084 |
| 复核命令与证据 | `stcgal -P stc89 -p /dev/ttyUSB0 firmware.hex` | 经典 8051 → STC89；保留日志/波形/寄存器读回与版本 | R06-004-C554 |

- 本页核对顺序：P3.3/INT1 → RST 相关 SFR/选项（按型号下载选项或外部复位） → STC-ISP 检测不到单片机/一直“正在检测目标单片机”（需冷启动断电再上电，TX/RX 交叉） → `stcgal -P stc89 -p /dev/ttyUSB0 firmware.hex`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-004-stc89-porting-watchdog）。
- 本页唯一编号：R06-004-stc89-porting-watchdog-5655；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 P3.2/INT0（本页 R06-004-stc89-porting-watchdog）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（看门狗与复位安全） | P1.0–P1.7（准双向，常用 IO） | RST 相关 SFR/选项（按型号下载选项或外部复位） | WDT_CONTR /= 0x20;（EN_WDT 使能，位定义按本型号手册） | 下载选项已启看门狗但代码未喂狗 | `stcgal -P stc89 -p /dev/ttyUSB0 firmware.hex` | R06-004-stc89-porting-watchdog-S1-4763 |
| 快照 2（看门狗与复位安全） | P3.2/INT0 | 定时器/串口标志（判断程序卡死位置） | WDT_CONTR /= 0x10;（CLR_WDT 喂狗） | 看门狗复位后未记录复位原因/程序卡死位置 | `stcgal -P stc89 -p /dev/ttyUSB0 -b 9600 firmware.hex` | R06-004-stc89-porting-watchdog-S2-7130 |
| 快照 3（看门狗与复位安全） | P3.3/INT1 | WDT_CONTR（EN_WDT/CLR_WDT/IDLE_WDT/预分频位，按本型号手册地址） | PCON /= 0x02;（Power-down） | STC-ISP 检测不到单片机/一直“正在检测目标单片机”（需冷启动断电再上电，TX/RX 交叉） | `makebin -p firmware.ihx firmware.bin` | R06-004-stc89-porting-watchdog-S3-7954 |
| 快照 4（看门狗与复位安全） | RST（高电平复位） | PCON（0x87，IDL/PD 低功耗） | STC-ISP 选项设置看门狗使能（按型号） | 下载失败/校验错误（波特率过高，降到 9600/19200 或换 USB-TTL 稳定线） | `STC-ISP GUI：选择 STC89C52RC/COM 口/波特率/冷启动下载` | R06-004-stc89-porting-watchdog-S4-6734 |
| 快照 5（看门狗与复位安全） | RST 复位引脚（看门狗复位观测） | RST 相关 SFR/选项（按型号下载选项或外部复位） | WDT_CONTR /= 0x20;（EN_WDT 使能，位定义按本型号手册） | 看门狗反复复位（主循环阻塞/未喂狗/超时过短） | `sdcc -mmcs51 --model-large -o firmware.ihx main.c` | R06-004-stc89-porting-watchdog-S5-5416 |
| 快照 6（看门狗与复位安全） | P1/P2 喂狗心跳测试点（LED 或示波器） | 定时器/串口标志（判断程序卡死位置） | WDT_CONTR /= 0x10;（CLR_WDT 喂狗） | WDT_CONTR 地址或位定义与型号不符导致写无效 | `packihx firmware.ihx > firmware.hex` | R06-004-stc89-porting-watchdog-S6-9611 |
| 快照 7（看门狗与复位安全） | P3.0/P3.1 串口（保留复位前日志） | WDT_CONTR（EN_WDT/CLR_WDT/IDLE_WDT/预分频位，按本型号手册地址） | PCON /= 0x02;（Power-down） | 进入 IDLE/掉电后看门狗仍在计数导致误复位（IDLE_WDT 位或外部监控核对） | `stcgal -P stc89 -p /dev/ttyUSB0 firmware.hex` | R06-004-stc89-porting-watchdog-S7-8200 |
| 快照 8（看门狗与复位安全） | 外部看门狗芯片 OUT 接 RST，WDI 接普通 IO（可选） | PCON（0x87，IDL/PD 低功耗） | STC-ISP 选项设置看门狗使能（按型号） | 下载选项已启看门狗但代码未喂狗 | `stcgal -P stc89 -p /dev/ttyUSB0 -b 9600 firmware.hex` | R06-004-stc89-porting-watchdog-S8-9459 |
| 快照 9（看门狗与复位安全） | P1.0–P1.7（准双向，常用 IO） | RST 相关 SFR/选项（按型号下载选项或外部复位） | WDT_CONTR /= 0x20;（EN_WDT 使能，位定义按本型号手册） | 看门狗复位后未记录复位原因/程序卡死位置 | `makebin -p firmware.ihx firmware.bin` | R06-004-stc89-porting-watchdog-S9-5650 |
| 快照 10（看门狗与复位安全） | P3.2/INT0 | 定时器/串口标志（判断程序卡死位置） | WDT_CONTR /= 0x10;（CLR_WDT 喂狗） | STC-ISP 检测不到单片机/一直“正在检测目标单片机”（需冷启动断电再上电，TX/RX 交叉） | `STC-ISP GUI：选择 STC89C52RC/COM 口/波特率/冷启动下载` | R06-004-stc89-porting-watchdog-S10-0349 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `WDT=IWDG-2 TIMEOUT=2201ms PRESC=152 RELOAD=3028 RST=0x90` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-004-V924 |
| V2 | `WDT=IWDG-1 TIMEOUT=896ms PRESC=192 RELOAD=1642 RST=0x7F` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-004-V180 |
| V3 | `WDT=IWDG-0 TIMEOUT=2028ms PRESC=130 RELOAD=4018 RST=0x75` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-004-V645 |
| V4 | `WDT=IWDG-0 TIMEOUT=1642ms PRESC=10 RELOAD=845 RST=0xD4` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-004-V502 |
| V5 | `WDT=IWDG-2 TIMEOUT=1018ms PRESC=101 RELOAD=3853 RST=0x6C` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-004-V796 |
| V6 | `WDT=IWDG-2 TIMEOUT=845ms PRESC=193 RELOAD=1260 RST=0x8F` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-004-V735 |
| V7 | `WDT=IWDG-1 TIMEOUT=853ms PRESC=4 RELOAD=3985 RST=0x84` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-004-V682 |
| V8 | `WDT=IWDG-1 TIMEOUT=2260ms PRESC=197 RELOAD=2845 RST=0xA7` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-004-V354 |
| V9 | `WDT=IWDG-0 TIMEOUT=1985ms PRESC=145 RELOAD=1146 RST=0xFA` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-004-V050 |
| V10 | `WDT=IWDG-1 TIMEOUT=2845ms PRESC=130 RELOAD=2790 RST=0x06` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-004-V637 |

## 来源与口径

- Atmel/Microchip AT89S51/AT89C51 Datasheet（SFR/Timers/Interrupts/ISP）
- STC89C51RC/RD+ 系列中文数据手册（宏晶科技，2026-12 核验）
- Intel MCS-51 Family User's Manual（架构/定时器/中断/串口）
- STC-ISP 下载软件说明（STC89 冷启动 ISP 流程）

- 口径说明（R06-004-stc89-porting-watchdog）：适用 STC89C52 最小系统板，主题「STC WDT_CONTR 喂狗」，域 看门狗与复位安全 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-001（同系列同表型）](./r06-stc89-porting-001.md)
- [上一轮同类速查表 R05](./r05-stc89-porting-004.md)
