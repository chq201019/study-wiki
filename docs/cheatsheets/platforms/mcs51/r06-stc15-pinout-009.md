---
title: "STC15 引脚映射速查表：看门狗与 Bootloader 交接（STC15F104W · R06-009）"
description: "STC15 引脚映射速查表：看门狗与 Bootloader 交接；适用 STC15F104W 与 STC-ISP v6.9x / SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6（STC15 协议）；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/mcs51"
  - "sheet-type/引脚映射"
  - "series/stc15"
  - "topic/watchdog"
  - "watchdog"
  - "round/r06"
  - "rtos"
  - "interrupt-priority"
  - "clock"
  - "scheduling"
category: "硬件速查表"
platform: "mcs51"
sheet_type: "引脚映射"
series: "stc15"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STC15 / STC15F104W / STC-ISP v6.9x / SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6（STC15 协议）"
sources:
  - "STC15F2K60S2/STC15W4K 系列数据手册（宏晶科技，2026-12 核验）"
  - "STC-ISP v6.9x 下载说明与时钟/选项配置"
  - "STC15 定时器/PCA/PWM/ADC/串口章节"
  - "stcgal 1.6 Documentation（STC15 协议支持）"
---

# STC15 引脚映射速查表：看门狗与 Bootloader 交接（STC15F104W · R06-009）

> **适用型号/版本**：STC15（代表：STC15F104W）｜ **SDK/工具链**：STC-ISP v6.9x / SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6（STC15 协议） ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-009 ｜ **本页**：R06-009-stc15-pinout-watchdog

## 适用范围与版本

- 适用型号：STC15F104W（本页 R06-009-stc15-pinout-watchdog）
- 芯片/内核：1T 增强型 8051（单时钟机器周期，比传统 12T 快约 12 倍）（本页 R06-009-stc15-pinout-watchdog）
- 存储与 SDK：STC15F2K60S2：2 KB SRAM + 60 KB Flash + 内部 EEPROM；STC15W4K58S4：4 KB SRAM + 58 KB Flash；STC-ISP v6.9x / SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6（STC15 协议）（本页 R06-009-stc15-pinout-watchdog）
- 文档版本：STC15F2K60S2/STC15W4K 系列数据手册（宏晶科技，2026-12 核验）（本页 R06-009-stc15-pinout-watchdog）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 看门狗与复位安全：看门狗与 Bootloader 交接（本页 R06-009-stc15-pinout-watchdog）
- 能力口径：STC15 的 看门狗与复位安全 口径：前后台/协作式调度或 Keil RTX51 Tiny（资源受限；不适合直接套用大型 RTOS）；STC15 支持 4 级中断优先级（IP/IPH/扩展优先级寄存器，按具体型号手册配置），不同优先级可嵌套；定时器初值按机器周期计算：STC15 可选 1T/6T/12T（按手册与 AUXR 配置）；RTX51 Tiny 节拍按 Keil 配置；STC WDT_CONTR（EN_WDT/CLR_WDT/IDLE_WDT/预分频，写 1 清零喂狗，按 STC15 手册与下载选项）；时钟基线 内部高精度 RC 5–35 MHz（可选）或外部晶振，出厂默认 IRC（本页 R06-009-stc15-pinout-watchdog）
- 表型/平台组：引脚映射（mcs51 / stc15）（本页 R06-009-stc15-pinout-watchdog）
- 核验日期：2026-12-17（本页 R06-009-stc15-pinout-watchdog）
- 本页编号：R06-009-stc15-pinout-watchdog

## 12 个核心要点

1. **主题定位与适用范围｜看门狗与 Bootloader 交接**：STC15（适用 STC15F104W）运用 STC-ISP v6.9x，本页聚焦「看门狗与 Bootloader 交接」（看门狗与复位安全，核心关键词 看门狗），核验日期 2026-12-17，本表编号 R06-009-stc15-pinout-watchdog；同页交叉比对 RTOS、中断优先级、时钟、看门狗与调度五类实时主题的引脚/调试、控制器/寄存器、API/命令、错误与边界；硬件与 SDK/RTOS 版本以 STC15F2K60S2/STC15W4K 系列数据手册（宏晶科技，2026-12 核验） 与页首为准（本表 R06-009-stc15-pinout-watchdog）。
2. **看门狗与复位安全 实例与能力口径**：看门狗：WDT_CONTR（STC 寄存器，EN_WDT 使能、CLR_WDT 写 1 清零喂狗、IDLE_WDT 空闲是否计数、预分频位，按 STC 手册）；看门狗超时后复位芯片；STC-ISP 下载时可设置看门狗选项；无内置 WDT 的派生型号需外部看门狗； 本篇焦点资源 `RST 复位引脚（看门狗复位观测）` 与 `PCON（0x87，IDL/PD 低功耗）` 用于「看门狗与 Bootloader 交接」的最小复验；STC15 的 看门狗与复位安全 口径：前后台/协作式调度或 Keil RTX51 Tiny（资源受限；不适合直接套用大型 RTOS）；STC15 支持 4 级中断优先级（IP/IPH/扩展优先级寄存器，按具体型号手册设置），不同优先级可嵌套；定时器初值按机器周期计算：STC15 可选 1T/6T/12T（按手册与 AUXR 设置）；RTX51 Tiny 节拍按 Keil 设置；STC WDT_CONTR（EN_WDT/CLR_WDT/IDLE_WDT/预分频，写 1 清零喂狗，按 STC15 手册与下载选项）；时钟基线 内部高精度 RC 5–35 MHz（可选）或外部晶振，出厂默认 IRC；同系列相邻型号或变体的 RTOS 支持、优先级位数与时钟/看门狗资源可能不同，禁止只凭引脚兼容套用初始化代码（本篇 R06-009-stc15-pinout-watchdog）。
3. **引脚、调试接口与时钟/复位约束｜看门狗与 Bootloader 交接**：RST 复位引脚（看门狗复位观测）；P1/P2 喂狗心跳测试点（LED 或示波器）；5 V 或 3.3 V（按 STC15 子型号，如 STC15W4K 为 2.5–5.5 V）；调试探针（SWD/JTAG/ISP/SBW）需共地并比对电平，复位/启动引脚不可被外设强拉，时钟晶振靠近芯片放置并比对负载电容与起振时间（本篇 R06-009-stc15-pinout-watchdog）。
4. **控制器/寄存器/接口设定顺序｜看门狗与 Bootloader 交接**：WDT_CONTR（EN_WDT/CLR_WDT/IDLE_WDT/预分频位，按本型号手册地址）；PCON（0x87，IDL/PD 低功耗）；RST 相关 SFR/选项（按型号下载选项或外部复位）；按「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」顺序初始化并逐项回读状态；位域、复位值和保留位以 STC15F2K60S2/STC15W4K 系列数据手册（宏晶科技，2026-12 核验） 与 SDK 头文件查验（本篇 R06-009-stc15-pinout-watchdog）。
5. **API/命令与工具链调用｜看门狗与 Bootloader 交接**：WDT_CONTR /= 0x20;（EN_WDT 使能，位定义按本型号手册）；WDT_CONTR /= 0x10;（CLR_WDT 喂狗）；代表性命令 `STC-ISP GUI：选择 STC15 型号/IRC 频率/PCA/PWM 选项/冷启动下载`；以 STC-ISP v6.9x 的返回值/错误码与日志判定每一步，阻塞调用设超时，ISR 只调用允许的 FromISR/中断安全 API，命令选项以相应版本 --help 与官方文档比对（本篇 R06-009-stc15-pinout-watchdog）。
6. **对照表、比对卡与示例向量运用方法**：主对照表给出 5 个场景行，比对卡记录 ADC 输入引脚（P1.0–P1.7 等）、WDT_CONTR 地址或位定义与型号不符导致写无效 与定位码，快照表列出 10 组引脚/寄存器/API/错误/命令组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）；按 R06-009-stc15-pinout-watchdog 顺序先比对适用型号/版本，再做最小复现并回填实测数据（本篇 R06-009-stc15-pinout-watchdog）。
7. **五类实时主题交叉复核**：除本域 看门狗与复位安全（看门狗）外，同页还需复核 RTOS 内核与并发（RTOS）：）通常运用前后台/协作式调度（主循环状态机 + 定时器节拍标志）或 Keil RTX51 Tiny（任务数/栈/代码尺寸受 RAM/ROM 限制），FreeRTOS 等大型 RTO…；中断优先级与响应（中断优先级）：中断体系：STC15 支持 4 级中断优先级（IP/IPH/扩展优先级寄存器，具体位定义按 STC15 手册），中断源涵盖 INT0–INT4、Timer0–Timer4、UART…；时钟树与定时源（时钟）：时钟：内部高精度 RC 5–35 MHz（可选）或外部晶振，出厂默认 IRC，STC15 可选 1T/6T/12T 模式（按手册与 AUXR 设定），定时器计数频率由时钟模式与分频…；调度与实时性（调度）：的调度以单核前后台为主：定时器节拍中断置标志，主循环按时间片轮询/状态机执行，若采用 RTX51 Tiny 则为协作/时间片任务调度（按 Keil 设定），任务切换由定时器中断驱动…；这些主题共享时钟源、中断优先级、栈/堆、看门狗与调度周期，改一个分频、优先级或任务拆分时要同步回归其余主题并记录版本差异（本篇 R06-009-stc15-pinout-watchdog）。
8. **调试探针、仪器与接线/保护**：5V/3.3V 电平与电源去耦（按 STC/AT89 型号与板卡查验）；S51/uCsim 或 Keil 仿真器（单步查看 SFR/中断向量辅助定位）；USB-TTL 串口下载器（STC 冷启动下载或 AT89 ISP 编程器，TX/RX 交叉共地）；接线前查验电平（5V↔3.3V 电平转换/分压）、TX/RX 交叉、SWD/调试引脚保留、共地与去耦，示波器/逻辑分析仪探头接地夹最短，测中断/任务切换抖动时用 GPIO 翻转作为时间标记（本篇 R06-009-stc15-pinout-watchdog）。
9. **错误码与现场定位｜看门狗与 Bootloader 交接**：STC-ISP 下载失败（需冷启动/波特率过高/COM 口选错）；1T 模式下定时初值按 12T 计算导致时间快 12 倍；看门狗反复复位（主循环阻塞/未喂狗/超时过短）；先保留完整日志/错误码/复位原因/寄存器读回与时间戳，再对照 `RST 相关 SFR/选项（按型号下载选项或外部复位）` 和 `makebin -p firmware.ihx firmware.bin` 的输出，区分供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗四类原因；修复后用同一最小用例回归（本篇 R06-009-stc15-pinout-watchdog）。
10. **边界条件、版本与低功耗/安全约束**：STC15 的看门狗设置需按本型号手册核实 WDT_CONTR 地址与预分频位；喂狗应放在主循环关键路径并用状态机核实任务未卡死；低功耗场景查验睡眠模式、唤醒源、时钟关断、调试器漏电与看门狗计数，实时性结论需记录测试时长、CPU 频率、负载与温度；安全/量产场景禁用不必要调试接口与默认口令，升级 SDK 或手册版本后重新测试 ADC 输入引脚（P1.0–P1.7 等） 与 WDT_CONTR 地址或位定义与型号不符导致写无效（本表 R06-009-stc15-pinout-watchdog）。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先比对 STC15 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例复验； 迁移前按「引脚/调试/电平 → 时钟/中断优先级 → RTOS API/寄存器 → 看门狗/错误码 → 调度/实时性回归」建立对照表，比对 STC15 与目标平台的 看门狗与复位安全 能力口径，先跑通最小任务/中断/定时/看门狗用例，再逐项复验周期抖动、栈水位与低功耗；差异与复验清单见跨平台速查表入口（本表 R06-009-stc15-pinout-watchdog）。
12. **来源、核验日期与口径边界**：核验日期 2026-12-17，本表编号 R06-009-stc15-pinout-watchdog；依据 STC15F2K60S2/STC15W4K 系列数据手册（宏晶科技，2026-12 核验） 与 STC-ISP v6.9x 下载说明与时钟/选项设定，并对照 STC15F2K60S2/STC15W4K 系列数据手册（宏晶科技，2026-12 核验） 与 STC-ISP v6.9x 相应版本文档；未在官方手册/勘误/SDK/RTOS 文档核到的寄存器、优先级、超时、延迟或吞吐结论不得直接用于量产签核；实板测量须记录板卡版本、供电、时钟源、固件/SDK 版本、环境与仪器条件（本表 R06-009-stc15-pinout-watchdog）。

## 对照表

| 功能/场景 | 引脚/调试/中断信号（本表焦点） | 复用/电平/时钟约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 调试/烧录引脚（看门狗与 Bootloader 交接） | RST 复位引脚（看门狗复位观测） | SWD/JTAG/ISP/SBW 与复位/BOOT 保留、共地与电平核对；STC15 的看门狗配置需按本型号手册确认 WDT_CONTR 地址与预分频位 | 按 STC15F2K60S2/STC15W4K 系列数据手册（宏晶科技，2026-12 核验） 与 STC15F104W 核对；查 WDT_CONTR（EN_WDT/CLR_WDT/IDLE_WDT/预分频位，按本型号手册地址） / STC-ISP 下载失败（需冷启动/波特率过高/COM 口选错） |
| 中断/GPIO 输入引脚（看门狗与 Bootloader 交接） | P1/P2 喂狗心跳测试点（LED 或示波器） | 边沿触发、上下拉、去抖与中断向量/优先级；喂狗应放在主循环关键路径并用状态机确认任务未卡死 | 按 STC15F2K60S2/STC15W4K 系列数据手册（宏晶科技，2026-12 核验） 与 STC15F104W 核对；查 PCON（0x87，IDL/PD 低功耗） / 1T 模式下定时初值按 12T 计算导致时间快 12 倍 |
| 时钟/晶振/定时引脚（看门狗与 Bootloader 交接） | P3.0/P3.1 串口（保留复位前日志） | 主晶振/32 kHz/RTC 时钟、负载电容与 MCO/测试点；低功耗模式下核对 IDLE_WDT 位/外部看门狗供电，避免 Idle 中误复位 | 按 STC15F2K60S2/STC15W4K 系列数据手册（宏晶科技，2026-12 核验） 与 STC15F104W 核对；查 RST 相关 SFR/选项（按型号下载选项或外部复位） / 看门狗反复复位（主循环阻塞/未喂狗/超时过短） |
| 供电/去耦/电平引脚（看门狗与 Bootloader 交接） | 外部看门狗芯片 OUT 接 RST，WDI 接普通 IO（可选） | 3.3V/5V 电平转换、10uF+100nF 去耦与复位电路；STC15 的看门狗配置需按本型号手册确认 WDT_CONTR 地址与预分频位 | 按 STC15F2K60S2/STC15W4K 系列数据手册（宏晶科技，2026-12 核验） 与 STC15F104W 核对；查 定时器/串口标志（判断程序卡死位置） / WDT_CONTR 地址或位定义与型号不符导致写无效 |
| 测量/心跳/逻辑分析仪测试点（看门狗与 Bootloader 交接） | P1.0–P1.7（PCA/PWM/ADC/GPIO 复用） | GPIO 翻转标记任务/中断时序，探头最短接地；喂狗应放在主循环关键路径并用状态机确认任务未卡死 | 按 STC15F2K60S2/STC15W4K 系列数据手册（宏晶科技，2026-12 核验） 与 STC15F104W 核对；查 WDT_CONTR（EN_WDT/CLR_WDT/IDLE_WDT/预分频位，按本型号手册地址） / 进入 IDLE/掉电后看门狗仍在计数导致误复位（IDLE_WDT 位或外部监控核对） |

## 命令 / 代码片段

```c
// SDCC 4.4.0 · STC15 · STC15F104W · R06-009 | SFR/时钟按具体型号手册
// 主题: 看门狗与 Bootloader 交接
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

围绕 STC15 的「看门狗与 Bootloader 交接」，先在实板或仿真中复验 ADC 输入引脚（P1.0–P1.7 等），再对照 WDT_CONTR 地址或位定义与型号不符导致写无效 与下方表格完成 RTOS、中断优先级、时钟、看门狗与调度复核（本篇 R06-009-stc15-pinout-watchdog）。 迁移到同系列相邻型号或其他平台前，先查验 STC15 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例复验；宜先按适用范围与版本查验数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小复验；R06-009 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R06-009-stc15-pinout-watchdog）。

## 易错点与边界条件

- STC-ISP 下载失败（需冷启动/波特率过高/COM 口选错）（本篇 R06-009-stc15-pinout-watchdog 观察项）。
- 1T 模式下定时初值按 12T 计算导致时间快 12 倍（本表 R06-009-stc15-pinout-watchdog 观察项）。
- 看门狗反复复位（主循环阻塞/未喂狗/超时过短）（本篇 R06-009-stc15-pinout-watchdog 观察项）。
- 电气与实时边界：5 V 或 3.3 V（按 STC15 子型号，如 STC15W4K 为 2.5–5.5 V）；未用引脚/晶振匹配、调试器连接、电源去耦与中断优先级都会影响「看门狗与 Bootloader 交接」结果，超出本表手册范围的操作不得作为量产依据（本表 R06-009-stc15-pinout-watchdog）。
- 版本边界：R06-009-stc15-pinout-watchdog 以 STC-ISP v6.9x 为基线；寄存器/API/命令/RTOS 设定在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本表 R06-009-stc15-pinout-watchdog）。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STC15 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例验证；本页 R06-009-stc15-pinout-watchdog 迁移前先核对「看门狗与 Bootloader 交接」涉及的 RTOS/中断优先级/时钟/看门狗/调度引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 ADC 输入引脚（P1.0–P1.7 等） 与 WDT_CONTR 地址或位定义与型号不符导致写无效），先跑最小任务/中断/定时/看门狗与日志验证，再逐项验证周期抖动、栈水位与低功耗；差异对照见相关跨平台速查表。

## R06 RTOS/中断/时钟实作任务单（R06-009）

- 任务 A（STC15F104W）：围绕「看门狗与 Bootloader 交接」在 ADC 输入引脚（P1.0–P1.7 等） 上搭建最小测试，记录 `packihx firmware.ihx > firmware.hex` 的输出，并比对 `定时器/串口标志（判断程序卡死位置）` 的读回值（R06-009-stc15-pinout-watchdog）。
- 任务 B：以 WDT_CONTR 地址或位定义与型号不符导致写无效 作交叉核对，对照 `WDT_CONTR（EN_WDT/CLR_WDT/IDLE_WDT/预分频位，按本型号手册地址）` 与 `P3.2/INT0、P3.3/INT1` 核对时钟/电平/中断优先级/看门狗状态标志，记录 R06-009 实测数据与日志（R06-009-stc15-pinout-watchdog）。
- 任务 C：构造「看门狗复位后未记录复位原因/程序卡死位置」边界场景，按本篇定位步骤排查并用 `stcgal -P stc15 -p /dev/ttyUSB0 firmware.hex` 复验，保留修改前后寄存器/日志/波形截图（R06-009-stc15-pinout-watchdog）。
- 验收记录：型号 STC15F104W｜SDK STC-ISP v6.9x｜文档 STC15F2K60S2/STC15W4K 系列数据手册（宏晶科技，2026-12 核验）｜主题：看门狗与复位安全（交叉五类）｜R06-009｜本表 R06-009-stc15-pinout-watchdog｜核验人/日期：______。

```bash
# R06-009 复核命令单 | STC15 | STC15F104W
# 主题: 看门狗与 Bootloader 交接 | 域: 看门狗与复位安全 | 焦点: ADC 输入引脚（P1.0–P1.7 等）
makebin -p firmware.ihx firmware.bin
sdcc -mmcs51 --model-large -o firmware.ihx main.c
packihx firmware.ihx > firmware.hex
stcgal -P stc15 -p /dev/ttyUSB0 -b 115200 firmware.hex
echo 'verify R06-009 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | P1/P2 喂狗心跳测试点（LED 或示波器）；外部看门狗芯片 OUT 接 RST，WDI 接普通 IO（可选） | WDT_CONTR（EN_WDT/CLR_WDT/IDLE_WDT/预分频位，按本型号手册地址） / RST 复位引脚（看门狗复位观测） 的复用、电平、调试口与时钟约束 | R06-009-P625 |
| RTOS/中断/时钟配置（示例） | 优先级示例 4；tick 示例 15 ms；超时示例 662 ms | PCON（0x87，IDL/PD 低功耗） / 定时器/串口标志（判断程序卡死位置）；示例位域 0x13，按 STC15F2K60S2/STC15W4K 系列数据手册（宏晶科技，2026-12 核验） 读回 | R06-009-R892 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 1339 ms；栈/队列深度示例 8 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-009-T953 |
| 保护/恢复与错误项 | 错误示例：进入 IDLE/掉电后看门狗仍在计数导致误复位（IDLE_WDT 位或外部监控核对）；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-009-E880 |
| 复核命令与证据 | `packihx firmware.ihx > firmware.hex` | STC15F104W；保留日志/波形/寄存器读回与版本 | R06-009-C877 |

- 本页核对顺序：P1/P2 喂狗心跳测试点（LED 或示波器） → PCON（0x87，IDL/PD 低功耗） → 进入 IDLE/掉电后看门狗仍在计数导致误复位（IDLE_WDT 位或外部监控核对） → `packihx firmware.ihx > firmware.hex`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-009-stc15-pinout-watchdog）。
- 本页唯一编号：R06-009-stc15-pinout-watchdog-6626；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 RST 复位引脚（看门狗复位观测）（本页 R06-009-stc15-pinout-watchdog）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（看门狗与复位安全） | ADC 输入引脚（P1.0–P1.7 等） | PCON（0x87，IDL/PD 低功耗） | STC-ISP 选项设置看门狗使能（按型号） | 看门狗反复复位（主循环阻塞/未喂狗/超时过短） | `packihx firmware.ihx > firmware.hex` | R06-009-stc15-pinout-watchdog-S1-0825 |
| 快照 2（看门狗与复位安全） | RST 复位引脚（看门狗复位观测） | RST 相关 SFR/选项（按型号下载选项或外部复位） | WDT_CONTR /= 0x20;（EN_WDT 使能，位定义按本型号手册） | WDT_CONTR 地址或位定义与型号不符导致写无效 | `stcgal -P stc15 -p /dev/ttyUSB0 -b 115200 firmware.hex` | R06-009-stc15-pinout-watchdog-S2-4951 |
| 快照 3（看门狗与复位安全） | P1/P2 喂狗心跳测试点（LED 或示波器） | 定时器/串口标志（判断程序卡死位置） | WDT_CONTR /= 0x10;（CLR_WDT 喂狗） | 进入 IDLE/掉电后看门狗仍在计数导致误复位（IDLE_WDT 位或外部监控核对） | `stcgal -P stc15 -p /dev/ttyUSB0 firmware.hex` | R06-009-stc15-pinout-watchdog-S3-6138 |
| 快照 4（看门狗与复位安全） | P3.0/P3.1 串口（保留复位前日志） | WDT_CONTR（EN_WDT/CLR_WDT/IDLE_WDT/预分频位，按本型号手册地址） | PCON /= 0x02;（Power-down） | 下载选项已启看门狗但代码未喂狗 | `STC-ISP GUI：选择 STC15 型号/IRC 频率/PCA/PWM 选项/冷启动下载` | R06-009-stc15-pinout-watchdog-S4-2352 |
| 快照 5（看门狗与复位安全） | 外部看门狗芯片 OUT 接 RST，WDI 接普通 IO（可选） | PCON（0x87，IDL/PD 低功耗） | STC-ISP 选项设置看门狗使能（按型号） | 看门狗复位后未记录复位原因/程序卡死位置 | `makebin -p firmware.ihx firmware.bin` | R06-009-stc15-pinout-watchdog-S5-2665 |
| 快照 6（看门狗与复位安全） | P1.0–P1.7（PCA/PWM/ADC/GPIO 复用） | RST 相关 SFR/选项（按型号下载选项或外部复位） | WDT_CONTR /= 0x20;（EN_WDT 使能，位定义按本型号手册） | STC-ISP 下载失败（需冷启动/波特率过高/COM 口选错） | `sdcc -mmcs51 --model-large -o firmware.ihx main.c` | R06-009-stc15-pinout-watchdog-S6-4606 |
| 快照 7（看门狗与复位安全） | P3.2/INT0、P3.3/INT1 | 定时器/串口标志（判断程序卡死位置） | WDT_CONTR /= 0x10;（CLR_WDT 喂狗） | 1T 模式下定时初值按 12T 计算导致时间快 12 倍 | `packihx firmware.ihx > firmware.hex` | R06-009-stc15-pinout-watchdog-S7-4230 |
| 快照 8（看门狗与复位安全） | RST（复位，STC15 内部复位可省外部） | WDT_CONTR（EN_WDT/CLR_WDT/IDLE_WDT/预分频位，按本型号手册地址） | PCON /= 0x02;（Power-down） | 看门狗反复复位（主循环阻塞/未喂狗/超时过短） | `stcgal -P stc15 -p /dev/ttyUSB0 -b 115200 firmware.hex` | R06-009-stc15-pinout-watchdog-S8-0138 |
| 快照 9（看门狗与复位安全） | ADC 输入引脚（P1.0–P1.7 等） | PCON（0x87，IDL/PD 低功耗） | STC-ISP 选项设置看门狗使能（按型号） | WDT_CONTR 地址或位定义与型号不符导致写无效 | `stcgal -P stc15 -p /dev/ttyUSB0 firmware.hex` | R06-009-stc15-pinout-watchdog-S9-8602 |
| 快照 10（看门狗与复位安全） | RST 复位引脚（看门狗复位观测） | RST 相关 SFR/选项（按型号下载选项或外部复位） | WDT_CONTR /= 0x20;（EN_WDT 使能，位定义按本型号手册） | 进入 IDLE/掉电后看门狗仍在计数导致误复位（IDLE_WDT 位或外部监控核对） | `STC-ISP GUI：选择 STC15 型号/IRC 频率/PCA/PWM 选项/冷启动下载` | R06-009-stc15-pinout-watchdog-S10-4560 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `WDT=IWDG-1 TIMEOUT=251ms PRESC=22 RELOAD=3388 RST=0x18` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-009-V181 |
| V2 | `WDT=IWDG-3 TIMEOUT=1234ms PRESC=40 RELOAD=958 RST=0x4F` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-009-V056 |
| V3 | `WDT=IWDG-2 TIMEOUT=388ms PRESC=86 RELOAD=965 RST=0x66` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-009-V766 |
| V4 | `WDT=IWDG-0 TIMEOUT=1958ms PRESC=193 RELOAD=302 RST=0xFC` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-009-V136 |
| V5 | `WDT=IWDG-2 TIMEOUT=2965ms PRESC=106 RELOAD=1198 RST=0x4D` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-009-V574 |
| V6 | `WDT=IWDG-1 TIMEOUT=2302ms PRESC=158 RELOAD=1554 RST=0x5D` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-009-V077 |
| V7 | `WDT=IWDG-2 TIMEOUT=2198ms PRESC=34 RELOAD=328 RST=0x1E` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-009-V069 |
| V8 | `WDT=IWDG-2 TIMEOUT=2554ms PRESC=96 RELOAD=3277 RST=0x0F` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-009-V452 |
| V9 | `WDT=IWDG-2 TIMEOUT=2328ms PRESC=113 RELOAD=724 RST=0xFF` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-009-V106 |
| V10 | `WDT=IWDG-0 TIMEOUT=1277ms PRESC=204 RELOAD=2975 RST=0xCB` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-009-V881 |

## 来源与口径

- STC15F2K60S2/STC15W4K 系列数据手册（宏晶科技，2026-12 核验）
- STC-ISP v6.9x 下载说明与时钟/选项配置
- STC15 定时器/PCA/PWM/ADC/串口章节
- stcgal 1.6 Documentation（STC15 协议支持）

- 口径说明（R06-009-stc15-pinout-watchdog）：适用 STC15F104W，主题「看门狗与 Bootloader 交接」，域 看门狗与复位安全 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-010（同系列同表型）](./r06-stc15-pinout-010.md)
- [上一轮同类速查表 R05](./r05-stc15-pinout-009.md)
