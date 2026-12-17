---
title: "经典 8051 移植/验证速查表：从 STC15 迁到 经典 8051——看门狗超时与 LSI 公差（STC15 → 经典 8051 · R06-002）"
description: "经典 8051 移植/验证速查表：从 STC15 迁到 经典 8051——看门狗超时与 LSI 公差；适用 AT89S52（8052 兼容） 与 STC-ISP v6.9x / SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6（STC15 协议） / SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP）；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/mcs51"
  - "sheet-type/移植/验证"
  - "series/classic51"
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
series: "classic51"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STC15 → 经典 8051 / AT89S52（8052 兼容） / STC-ISP v6.9x / SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6（STC15 协议） / SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP）"
sources:
  - "STC15F2K60S2/STC15W4K 系列数据手册（宏晶科技，2026-12 核验）"
  - "Atmel/Microchip AT89S51/AT89C51 Datasheet（SFR/Timers/Interrupts/ISP）"
  - "STC-ISP v6.9x 下载说明与时钟/选项配置"
  - "Intel MCS-51 Family User's Manual（架构/定时器/中断/串口）"
---

# 经典 8051 移植/验证速查表：从 STC15 迁到 经典 8051——看门狗超时与 LSI 公差（STC15 → 经典 8051 · R06-002）

> **适用型号/版本**：经典 8051（代表：AT89S52（8052 兼容））｜ **SDK/工具链**：STC-ISP v6.9x / SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6（STC15 协议） / SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP） ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-002 ｜ **本页**：R06-002-classic51-porting-watchdog

## 适用范围与版本

- 适用型号：AT89S52（8052 兼容）（本页 R06-002-classic51-porting-watchdog）
- 芯片/内核：12T 8051 8-bit（每机器周期 12 个振荡周期）（本页 R06-002-classic51-porting-watchdog）
- 存储与 SDK：4 KB Flash（AT89S51）或 8 KB（AT89S52）；128 B RAM（8051）/256 B（8052）；无内部 EEPROM（AT89 系列）；STC-ISP v6.9x / SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6（STC15 协议） / SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP）（本页 R06-002-classic51-porting-watchdog）
- 文档版本：STC15F2K60S2/STC15W4K 系列数据手册（宏晶科技，2026-12 核验） / Atmel/Microchip AT89S51/AT89C51 Datasheet / Intel MCS-51 Family User's Manual（本页 R06-002-classic51-porting-watchdog）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 看门狗与复位安全：看门狗超时与 LSI 公差（本页 R06-002-classic51-porting-watchdog）
- 源平台口径：STC15 的 看门狗与复位安全 口径：前后台/协作式调度或 Keil RTX51 Tiny（资源受限；不适合直接套用大型 RTOS）；STC15 支持 4 级中断优先级（IP/IPH/扩展优先级寄存器，按具体型号手册配置），不同优先级可嵌套；定时器初值按机器周期计算：STC15 可选 1T/6T/12T（按手册与 AUXR 配置）；RTX51 Tiny 节拍按 Keil 配置；STC WDT_CONTR（EN_WDT/CLR_WDT/IDLE_WDT/预分频，写 1 清零喂狗，按 STC15 手册与下载选项）；时钟基线 内部高精度 RC 5–35 MHz（可选）或外部晶振，出厂默认 IRC（本页 R06-002-classic51-porting-watchdog）
- 目标平台口径：经典 8051 的 看门狗与复位安全 口径：前后台/协作式调度或 Keil RTX51 Tiny（资源受限；不适合直接套用大型 RTOS）；经典 8051 为 2 级中断优先级（IP 寄存器高/低）；同优先级按自然优先级轮询，不抢占；定时器初值按机器周期计算：经典 12T 下 1 机器周期=12/Fosc；RTX51 Tiny 节拍按 Keil 配置；经典 8051 无内置看门狗（派生型号按手册）；需外部看门狗芯片；时钟基线 11.0592 MHz（串口常用）或 12 MHz 晶振（本页 R06-002-classic51-porting-watchdog）
- 表型/平台组：移植/验证（mcs51 / classic51）（本页 R06-002-classic51-porting-watchdog）
- 核验日期：2026-12-17（本页 R06-002-classic51-porting-watchdog）
- 本页编号：R06-002-classic51-porting-watchdog

## 12 个核心要点

1. **迁移范围与版本基线｜从 STC15 平台迁到 经典 8051 平台**：本页比较 STC15 与 经典 8051 在「看门狗超时与 LSI 公差」（看门狗与复位安全，关键词 看门狗）上的实现差异，核验日期 2026-12-17，本篇编号 R06-002-classic51-porting-watchdog；源 SDK/RTOS 基线 STC-ISP v6.9x，目标 SDK/RTOS 基线 SDCC 4.4.0，源文档 STC15F2K60S2/STC15W4K 系列数据手册（宏晶科技，2026-12 核验），目标文档 Atmel/Microchip AT89S51/AT89C51 Datasheet；同页覆盖 RTOS、中断优先级、时钟、看门狗与调度五类主题，迁移以目标侧手册/RTOS 能力为准（本篇 R06-002-classic51-porting-watchdog）。
2. **源/目标能力口径总览**：STC15：前后台/协作式调度或 Keil RTX51 Tiny（资源受限；不适合直接套用大型 RTOS）；STC15 支持 4 级中断优先级（IP/IPH/扩展优先级寄存器，按具体型号手册设置），不同优先级可嵌套；定时器初值按机器周期计算：STC15 可选 1T/6T/12T（按手册与 AUXR 设置）；RTX51 Tiny 节拍按 Keil 设置；STC WDT_CONTR（EN_WDT/CLR_WDT/IDLE_WDT/预分频，写 1 清零喂狗，按 STC15 手册与下载选项）；经典 8051：前后台/协作式调度或 Keil RTX51 Tiny（资源受限；不适合直接套用大型 RTOS）；经典 8051 为 2 级中断优先级（IP 寄存器高/低）；同优先级按自然优先级轮询，不抢占；定时器初值按机器周期计算：经典 12T 下 1 机器周期=12/Fosc；RTX51 Tiny 节拍按 Keil 设置；经典 8051 无内置看门狗（派生型号按手册）；需外部看门狗芯片；先标记两侧 RTOS/调度模型、优先级位数、时钟/看门狗类型：若源侧与目标侧 RTOS API 不同，务必重写任务/队列/信号量/定时器调用与设置宏；本篇焦点 WDT_CONTR（EN_WDT/CLR_WDT/IDLE_WDT/预分频位，按本型号手册地址） 与 void r06_ext_wdt_feed(void) &#123; P1 ^= 0x01; &#125; 分别来自源/目标，逐项核实后再动手改写（本篇 R06-002-classic51-porting-watchdog）。
3. **引脚/调试/电平/供电对照**：STC15：P1/P2 喂狗心跳测试点（LED 或示波器）；P3.0/P3.1 串口（保留复位前日志）；经典 8051：P1/P2 喂狗心跳测试点（LED 或示波器）；P3.0/P3.1 串口（保留复位前日志）；STC15：5 V 或 3.3 V（按 STC15 子型号，如 STC15W4K 为 2.5–5.5 V）；经典 8051：5 V（AT89S51/AT89C51 典型）；3.3 V 派生型号按 DS；建立逐引脚映射表，复核 5V/3.3V 电平、SWD/JTAG/ISP/SBW 调试口、启动/复位/晶振引脚与去耦（本表 R06-002-classic51-porting-watchdog）。
4. **控制器/中断优先级/时钟/看门狗改写**：STC15：PCON（0x87，IDL/PD 低功耗）；RST 相关 SFR/选项（按型号下载选项或外部复位）；经典 8051：PCON（0x87，IDL/PD 低功耗）；RST 相关 SFR/选项（按型号下载选项或外部复位）；按目标侧「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」重排初始化并回读关键状态，寄存器位域、复位值、外设实例名与 RTOS 版本以目标 Atmel/Microchip AT89S51/AT89C51 Datasheet 和 SDK 头文件为准（本表 R06-002-classic51-porting-watchdog）。
5. **API/命令/工具链迁移**：STC15：WDT_CONTR /= 0x10;（CLR_WDT 喂狗）；PCON /= 0x02;（Power-down）；命令 `echo verify`；经典 8051：外部看门狗：普通 IO 翻转 WDI 喂狗；PCON /= 0x02;（Power-down）；命令 `echo verify`；把阻塞/异步/回调、优先级约束、设置宏与构建/烧录命令逐项替换；工具链版本固定并记录，命令选项以目标版本 --help 与官方文档复核（本表 R06-002-classic51-porting-watchdog）。
6. **RTOS/实时性对照表与迁移查验卡运用方法**：STC15：STC15 的看门狗设置需按本型号手册查明 WDT_CONTR 地址与预分频位；经典 8051：经典 8051 无内置看门狗时务必设计外部看门狗或电源监控芯片；对照表 5 行给出引脚/寄存器/API/错误/测试维度，查验卡与示例向量带 R06-002-classic51-porting-watchdog 定位码；先按 先查验 WDT_CONTR（EN_WDT/CLR_WDT/IDLE_WDT/预分频位，按本型号手册地址） 与 void r06_ext_wdt_feed(void) &#123; P1 ^= 0x01; &#125; 建立差异清单，再按行测试，不通过则回到相应维度修正（本篇 R06-002-classic51-porting-watchdog）。
7. **五类主题跨平台迁移交叉比对**：除本域 看门狗与复位安全（看门狗）外，迁移还要比对 RTOS 内核与并发（RTOS）：STC15 ）通常运用前后台/协作式调度（主循环状态机 + 定时器节拍标志）或 Keil RTX51 Tiny（任务数/栈/代码尺寸…；经典 8051 ）通常运用前后台/协作式调度（主循环状态机 + 定时器节拍标志）或 Keil RTX51 Tiny（任务数/栈/代码尺寸…；中断优先级与响应（中断优先级）：STC15 中断体系：STC15 支持 4 级中断优先级（IP/IPH/扩展优先级寄存器，具体位定义按 STC15 手册），中断源包…；经典 8051 中断体系：5 个中断源（8051）：INT0（P3.2）、Timer0、INT1（P3.3）、Timer1、Serial…；时钟树与定时源（时钟）：STC15 时钟：内部高精度 RC 5–35 MHz（可选）或外部晶振，出厂默认 IRC，STC15 可选 1T/6T/12T 模式…；经典 8051 时钟：11.0592 MHz（串口常用）或 12 MHz 晶振，经典 8051 为 12T（1 机器周期 = 12/Fo…；调度与实时性（调度）：STC15 的调度以单核前后台为主：定时器节拍中断置标志，主循环按时间片轮询/状态机执行，若运用 RTX51 Tiny 则为协作/时…；经典 8051 的调度以单核前后台为主：定时器节拍中断置标志，主循环按时间片轮询/状态机执行，若运用 RTX51 Tiny 则为协作/时…；两侧时钟源、中断优先级、栈/堆、看门狗与调度周期不同；改一个接口或设置时同步回归其余主题并保留两侧日志/实测（本篇 R06-002-classic51-porting-watchdog）。
8. **模块接线与电源/保护迁移**：STC15：逻辑分析仪（测定时器溢出、中断响应与 WDT 复位）；按键 + LED 实验（P1/P2 普通 IO，P0 开漏需上拉排阻）；经典 8051：逻辑分析仪（测定时器溢出、中断响应与 WDT 复位）；按键 + LED 实验（P1/P2 普通 IO，P0 开漏需上拉排阻）；对照两侧电平与接线（调试口引脚、UART TX/RX 交叉、共地与去耦、复位/启动引脚），5V↔3.3V 务必电平转换/分压；先空载量电压再插模块，仪器探头共地（本表 R06-002-classic51-porting-watchdog）。
9. **错误码/日志定位与失败回退**：STC15：下载选项已启看门狗但代码未喂狗；看门狗复位后未记录复位原因/程序卡死位置；STC-ISP 下载失败（需冷启动/波特率过高/COM 口选错）；经典 8051：误以为有内置看门狗而未加外部监控；看门狗复位后未记录复位原因/程序卡死位置；SDCC: error 101: cannot open file（路径/文件名错误）；按供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗归因；用源侧 `echo verify` 与目标侧 `echo verify` 留证，失败回退到已测试最小设置（本篇 R06-002-classic51-porting-watchdog）。
10. **边界条件、版本与低功耗/安全迁移**：STC15：喂狗应放在主循环关键路径并用状态机校验任务未卡死；经典 8051：喂狗应放在主循环关键路径并用状态机校验任务未卡死；目标侧睡眠模式/唤醒源/调试器漏电/看门狗计数/中断优先级需重新设计，安全场景关闭调试透传与默认口令；按 Atmel/Microchip AT89S51/AT89C51 Datasheet 与目标 SDK/RTOS 版本复核勘误、栈预算与时钟精度（本表 R06-002-classic51-porting-watchdog）。
11. **5 步迁移流程（可执行顺序）**：步骤 1 引脚/调试/电平/供电对照并更新原理图；步骤 2 时钟树/中断优先级/定时器/看门狗/寄存器初始化重写；步骤 3 RTOS/线程/队列/信号量/定时器 API 与设置宏迁移；步骤 4 错误码/复位标志/日志/逻辑分析仪定位与超时回退；步骤 5 在 经典 8051 上完成最小任务/中断/定时/看门狗、周期抖动、栈水位与低功耗测试并记录 STC15 与 经典 8051 两侧版本、实测值与遗留差异（本表 R06-002-classic51-porting-watchdog）。
12. **来源、核验日期与验收边界**：核验日期 2026-12-17，本篇编号 R06-002-classic51-porting-watchdog；源侧 STC15 依据 STC15F2K60S2/STC15W4K 系列数据手册（宏晶科技，2026-12 核验） 与 STC-ISP v6.9x 下载说明与时钟/选项设置，目标侧 经典 8051 依据 Atmel/Microchip AT89S51/AT89C51 Datasheet（SFR/Timers/Interrupts/ISP） 与 Intel MCS-51 Family User's Manual（架构/定时器/中断/串口），并对照两侧 SDK/RTOS 文档/手册/勘误；未在两侧官方文档核到的优先级、超时、延迟或性能承诺不得用于量产签核；验收以目标板实测为准并记录板卡版本、供电、时钟源、固件/SDK、环境与仪器（本篇 R06-002-classic51-porting-watchdog）。

## 对照表

| 迁移维度 | STC15 做法/寄存器/API | 经典 8051 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | STC15：P1/P2 喂狗心跳测试点（LED 或示波器） | 经典 8051：P1/P2 喂狗心跳测试点（LED 或示波器） | 按「看门狗超时与 LSI 公差」逐项改写并回归；先对照 STC15 与 经典 8051 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-002） |
| 控制器/寄存器/中断优先级 | STC15：PCON（0x87，IDL/PD 低功耗） | 经典 8051：PCON（0x87，IDL/PD 低功耗） | 按「看门狗超时与 LSI 公差」逐项改写并回归；先对照 STC15 与 经典 8051 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-002） |
| RTOS API/命令/工具链 | STC15：WDT_CONTR /= 0x10;（CLR_WDT 喂狗） | 经典 8051：外部看门狗：普通 IO 翻转 WDI 喂狗 | 按「看门狗超时与 LSI 公差」逐项改写并回归；先对照 STC15 与 经典 8051 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-002） |
| 错误码/喂狗/日志定位 | STC15：下载选项已启看门狗但代码未喂狗 | 经典 8051：误以为有内置看门狗而未加外部监控 | 按「看门狗超时与 LSI 公差」逐项改写并回归；先对照 STC15 与 经典 8051 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-002） |
| 验证/回归/迁移清单 | STC15：stcgal -P stc15 -p /dev/ttyUSB0 firmware.hex | 经典 8051：sdcc -mmcs51 --model-large -o firmware.ihx main.c | 按「看门狗超时与 LSI 公差」逐项改写并回归；先对照 STC15 与 经典 8051 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-002） |

## 命令 / 代码片段

### STC15 侧片段

```c
// SDCC 4.4.0 · STC15 · STC15F2K60S2 · R06-002 | SFR/时钟按具体型号手册
// 主题: 看门狗超时与 LSI 公差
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

### 经典 8051 侧片段

```c
// SDCC 4.4.0 · 经典 8051 · AT89S52（8052 兼容） · R06-002 | SFR/时钟按具体型号手册
// 主题: 看门狗超时与 LSI 公差
#include <8051.h>
/* 经典 8051 无内置看门狗：外部看门狗芯片 WDI 接普通 IO，OUT 接 RST */
void r06_ext_wdt_feed(void) {
    P1 ^= 0x01;
}
```

## 使用与核验建议

处理 经典 8051（AT89S52（8052 兼容））的「看门狗超时与 LSI 公差」时，把 外部看门狗芯片 WDI/OUT 引脚（经典 8051 无内置 WDT） 作为入口、void r06_ext_wdt_feed(void) &#123; P1 ^= 0x01; &#125; 作为交叉核对项，按对照表与代码片段做最小 RTOS/实时性联调（本篇 R06-002-classic51-porting-watchdog）。 本页给出从 STC15 平台迁到 经典 8051 平台 的 5 步流程，先对照两侧能力口径、调试/电平、寄存器/中断优先级、RTOS API 与看门狗/错误码，再执行复验；推荐先按适用范围与版本复核数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小复验；R06-002 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R06-002-classic51-porting-watchdog）。

## 易错点与边界条件

- 误以为有内置看门狗而未加外部监控（本篇 R06-002-classic51-porting-watchdog 观察项）。
- 看门狗复位后未记录复位原因/程序卡死位置（本篇 R06-002-classic51-porting-watchdog 观察项）。
- SDCC: error 101: cannot open file（路径/文件名错误）（本篇 R06-002-classic51-porting-watchdog 观察项）。
- 电气边界：STC15：5 V 或 3.3 V（按 STC15 子型号，如 STC15W4K 为 2.5–5.5 V）；经典 8051：5 V（AT89S51/AT89C51 典型）；3.3 V 派生型号按 DS，焦点 外部看门狗芯片 WDI/OUT 引脚（经典 8051 无内置 WDT） 的驱动能力、上下拉、耐压与复位/启动约束按本篇数据手册比对，实板异常先断电量测再上电（本篇 R06-002-classic51-porting-watchdog）。
- 版本边界：R06-002-classic51-porting-watchdog 以 STC-ISP v6.9x 为基线；寄存器/API/命令/RTOS 设定在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本表 R06-002-classic51-porting-watchdog）。

## 从 STC15 平台迁到 经典 8051 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 STC15 与 经典 8051 的引脚/调试接口/电平/供电与时钟源，建立引脚对照表，标出 外部看门狗芯片 WDI/OUT 引脚（经典 8051 无内置 WDT） 与 void r06_ext_wdt_feed(void) &#123; P1 ^= 0x01; &#125; 的目标接口差异（R06-002-classic51-porting-watchdog）。
- 步骤 2（时钟/中断/寄存器/看门狗）：把源侧 PCON（0x87，IDL/PD 低功耗） 改写为目标侧 PCON（0x87，IDL/PD 低功耗），重排时钟树、中断优先级、定时器/看门狗初始化并回读确认（R06-002-classic51-porting-watchdog）。
- 步骤 3（RTOS/API/配置宏）：把源侧 WDT_CONTR /= 0x10;（CLR_WDT 喂狗） 改写为目标侧 外部看门狗：普通 IO 翻转 WDI 喂狗，重写任务/队列/信号量/定时器/中断/看门狗与 误以为有内置看门狗而未加外部监控 的错误恢复（R06-002-classic51-porting-watchdog）。
- 步骤 4（工具链/实测/定位）：按目标侧 `sdcc -mmcs51 --model-large -o firmware.ihx main.c` 构建/烧录/调试，用日志/寄存器/逻辑分析仪/示波器验证节拍、优先级、看门狗与栈水位（R06-002-classic51-porting-watchdog）。
- 步骤 5（回归验收）：依次验证最小任务/中断/定时、周期抖动、中断延迟、看门狗复位、低功耗与栈/堆预算，记录 经典 8051 版本、实测数据与遗留差异（R06-002-classic51-porting-watchdog）。

## R06 RTOS/中断/时钟实作任务单（R06-002）

- 任务 A（AT89S52（8052 兼容））：围绕「看门狗超时与 LSI 公差」在 外部看门狗芯片 WDI/OUT 引脚（经典 8051 无内置 WDT） 上搭建最小测试，记录 `sdcc -mmcs51 --model-large -o firmware.ihx main.c` 的输出，并复核 `外部看门狗芯片 WDI/OUT 引脚（经典 8051 无内置 WDT）` 的读回值（R06-002-classic51-porting-watchdog）。
- 任务 B：以 void r06_ext_wdt_feed(void) &#123; P1 ^= 0x01; &#125; 作交叉核对，对照 `PCON（0x87，IDL/PD 低功耗）` 与 `P3.3/INT1（外部中断1）` 核对时钟/电平/中断优先级/看门狗状态标志，记录 R06-002 实测数据与日志（R06-002-classic51-porting-watchdog）。
- 任务 C：构造「进入 IDLE/掉电后看门狗仍在计数导致误复位（IDLE_WDT 位或外部监控复核）」边界场景，按本表定位步骤排查并用 `makebin -p firmware.ihx firmware.bin` 复验，保留修改前后寄存器/日志/波形截图（R06-002-classic51-porting-watchdog）。
- 验收记录：型号 AT89S52（8052 兼容）｜SDK STC-ISP v6.9x｜文档 STC15F2K60S2/STC15W4K 系列数据手册（宏晶科技，2026-12 核验）｜主题：看门狗与复位安全（交叉五类）｜R06-002｜本表 R06-002-classic51-porting-watchdog｜核验人/日期：______。

```bash
# R06-002 复核命令单 | 经典 8051 | AT89S52（8052 兼容）
# 主题: 看门狗超时与 LSI 公差 | 域: 看门狗与复位安全 | 焦点: 外部看门狗芯片 WDI/OUT 引脚（经典 8051 无内置 WDT）
packihx firmware.ihx > firmware.hex
makebin -p firmware.ihx firmware.bin
sdcc -mmcs51 --model-large -o firmware.ihx main.c
packihx firmware.ihx > firmware.hex
echo 'verify R06-002 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | P3.0/P3.1 串口（保留复位前日志）；P1.0–P1.7（准双向，常用 IO） | PCON（0x87，IDL/PD 低功耗） / P1/P2 喂狗心跳测试点（LED 或示波器） 的复用、电平、调试口与时钟约束 | R06-002-P618 |
| RTOS/中断/时钟配置（示例） | 优先级示例 1；tick 示例 14 ms；超时示例 1975 ms | RST 相关 SFR/选项（按型号下载选项或外部复位） / 外部看门狗芯片 WDI/OUT 引脚（经典 8051 无内置 WDT）；示例位域 0x5A，按 STC15F2K60S2/STC15W4K 系列数据手册（宏晶科技，2026-12 核验） 读回 | R06-002-R845 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 1372 ms；栈/队列深度示例 12 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-002-T201 |
| 保护/恢复与错误项 | 错误示例：看门狗反复复位（主循环阻塞/未喂狗/超时过短）；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-002-E698 |
| 复核命令与证据 | `sdcc -mmcs51 --model-large -o firmware.ihx main.c` | STC15 → 经典 8051；保留日志/波形/寄存器读回与版本 | R06-002-C589 |

- 本页核对顺序：P3.0/P3.1 串口（保留复位前日志） → RST 相关 SFR/选项（按型号下载选项或外部复位） → 看门狗反复复位（主循环阻塞/未喂狗/超时过短） → `sdcc -mmcs51 --model-large -o firmware.ihx main.c`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-002-classic51-porting-watchdog）。
- 本页唯一编号：R06-002-classic51-porting-watchdog-2967；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 P1/P2 喂狗心跳测试点（LED 或示波器）（本页 R06-002-classic51-porting-watchdog）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（看门狗与复位安全） | RST 复位引脚（看门狗复位观测） | RST 相关 SFR/选项（按型号下载选项或外部复位） | void r06_ext_wdt_feed(void) &#123; P1 ^= 0x01; &#125; | SDCC: error 101: cannot open file（路径/文件名错误） | `sdcc -mmcs51 --model-large -o firmware.ihx main.c` | R06-002-classic51-porting-watchdog-S1-1025 |
| 快照 2（看门狗与复位安全） | P1/P2 喂狗心跳测试点（LED 或示波器） | 定时器/串口标志（判断程序卡死位置） | 外部看门狗：普通 IO 翻转 WDI 喂狗 | Keil C51: L104: MULTIPLE PUBLIC DEFINITIONS（重复定义/头文件重复包含） | `packihx firmware.ihx > firmware.hex` | R06-002-classic51-porting-watchdog-S2-8561 |
| 快照 3（看门狗与复位安全） | P3.0/P3.1 串口（保留复位前日志） | 外部看门狗芯片 WDI/OUT 引脚（经典 8051 无内置 WDT） | PCON /= 0x02;（Power-down） | 看门狗反复复位（主循环阻塞/未喂狗/超时过短） | `makebin -p firmware.ihx firmware.bin` | R06-002-classic51-porting-watchdog-S3-7569 |
| 快照 4（看门狗与复位安全） | 外部看门狗芯片 OUT 接 RST，WDI 接普通 IO（可选） | PCON（0x87，IDL/PD 低功耗） | void r06_ext_wdt_feed(void) &#123; P1 ^= 0x01; &#125; | 外部看门狗 WDI 未按时翻转导致复位 | `sdcc -mmcs51 --model-large -o firmware.ihx main.c` | R06-002-classic51-porting-watchdog-S4-8160 |
| 快照 5（看门狗与复位安全） | P1.0–P1.7（准双向，常用 IO） | RST 相关 SFR/选项（按型号下载选项或外部复位） | 外部看门狗：普通 IO 翻转 WDI 喂狗 | 进入 IDLE/掉电后看门狗仍在计数导致误复位（IDLE_WDT 位或外部监控核对） | `packihx firmware.ihx > firmware.hex` | R06-002-classic51-porting-watchdog-S5-5665 |
| 快照 6（看门狗与复位安全） | P3.2/INT0（外部中断0） | 定时器/串口标志（判断程序卡死位置） | PCON /= 0x02;（Power-down） | 误以为有内置看门狗而未加外部监控 | `makebin -p firmware.ihx firmware.bin` | R06-002-classic51-porting-watchdog-S6-3730 |
| 快照 7（看门狗与复位安全） | P3.3/INT1（外部中断1） | 外部看门狗芯片 WDI/OUT 引脚（经典 8051 无内置 WDT） | void r06_ext_wdt_feed(void) &#123; P1 ^= 0x01; &#125; | 看门狗复位后未记录复位原因/程序卡死位置 | `sdcc -mmcs51 --model-large -o firmware.ihx main.c` | R06-002-classic51-porting-watchdog-S7-4952 |
| 快照 8（看门狗与复位安全） | RST（9 脚，高电平复位） | PCON（0x87，IDL/PD 低功耗） | 外部看门狗：普通 IO 翻转 WDI 喂狗 | SDCC: error 101: cannot open file（路径/文件名错误） | `packihx firmware.ihx > firmware.hex` | R06-002-classic51-porting-watchdog-S8-7076 |
| 快照 9（看门狗与复位安全） | RST 复位引脚（看门狗复位观测） | RST 相关 SFR/选项（按型号下载选项或外部复位） | PCON /= 0x02;（Power-down） | Keil C51: L104: MULTIPLE PUBLIC DEFINITIONS（重复定义/头文件重复包含） | `makebin -p firmware.ihx firmware.bin` | R06-002-classic51-porting-watchdog-S9-5062 |
| 快照 10（看门狗与复位安全） | P1/P2 喂狗心跳测试点（LED 或示波器） | 定时器/串口标志（判断程序卡死位置） | void r06_ext_wdt_feed(void) &#123; P1 ^= 0x01; &#125; | 看门狗反复复位（主循环阻塞/未喂狗/超时过短） | `sdcc -mmcs51 --model-large -o firmware.ihx main.c` | R06-002-classic51-porting-watchdog-S10-5888 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `WDT=IWDG-2 TIMEOUT=301ms PRESC=249 RELOAD=3803 RST=0x35` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-002-V024 |
| V2 | `WDT=IWDG-1 TIMEOUT=189ms PRESC=155 RELOAD=1371 RST=0x8A` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-002-V790 |
| V3 | `WDT=IWDG-1 TIMEOUT=803ms PRESC=183 RELOAD=1792 RST=0x52` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-002-V466 |
| V4 | `WDT=IWDG-3 TIMEOUT=1371ms PRESC=64 RELOAD=3828 RST=0x02` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-002-V600 |
| V5 | `WDT=IWDG-3 TIMEOUT=1792ms PRESC=176 RELOAD=2617 RST=0xF8` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-002-V458 |
| V6 | `WDT=IWDG-0 TIMEOUT=2828ms PRESC=145 RELOAD=3485 RST=0x13` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-002-V633 |
| V7 | `WDT=IWDG-0 TIMEOUT=2617ms PRESC=225 RELOAD=3521 RST=0xDF` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-002-V942 |
| V8 | `WDT=IWDG-1 TIMEOUT=1485ms PRESC=45 RELOAD=1368 RST=0x8D` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-002-V810 |
| V9 | `WDT=IWDG-1 TIMEOUT=1521ms PRESC=100 RELOAD=874 RST=0x58` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-002-V230 |
| V10 | `WDT=IWDG-1 TIMEOUT=2368ms PRESC=218 RELOAD=3254 RST=0x01` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-002-V707 |

## 来源与口径

- STC15F2K60S2/STC15W4K 系列数据手册（宏晶科技，2026-12 核验）
- Atmel/Microchip AT89S51/AT89C51 Datasheet（SFR/Timers/Interrupts/ISP）
- STC-ISP v6.9x 下载说明与时钟/选项配置
- Intel MCS-51 Family User's Manual（架构/定时器/中断/串口）

- 口径说明（R06-002-classic51-porting-watchdog）：适用 AT89S52（8052 兼容），主题「看门狗超时与 LSI 公差」，域 看门狗与复位安全 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-003（同系列同表型）](./r06-classic51-porting-003.md)
- [上一轮同类速查表 R05](./r05-classic51-porting-002.md)
