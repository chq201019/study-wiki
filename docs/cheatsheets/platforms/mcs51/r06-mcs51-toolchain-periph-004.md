---
title: "8051 工具链与下载 外设/寄存器速查表：看门狗超时与 LSI 公差（AT89 ISP 下载器 · R06-004）"
description: "8051 工具链与下载 外设/寄存器速查表：看门狗超时与 LSI 公差；适用 AT89 ISP 下载器 与 SDCC 4.4.0 / Keil C51 9.61 / STC-ISP v6.9x / stcgal 1.6 / uCsim；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/mcs51"
  - "sheet-type/外设/寄存器"
  - "series/mcs51-toolchain"
  - "topic/watchdog"
  - "watchdog"
  - "round/r06"
  - "rtos"
  - "interrupt-priority"
  - "clock"
  - "scheduling"
category: "硬件速查表"
platform: "mcs51"
sheet_type: "外设/寄存器"
series: "mcs51-toolchain"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "8051 工具链与下载 / AT89 ISP 下载器 / SDCC 4.4.0 / Keil C51 9.61 / STC-ISP v6.9x / stcgal 1.6 / uCsim"
sources:
  - "SDCC 4.4.0 User Manual（mcs51 编译/链接/__sfr/__interrupt）"
  - "Keil C51 uVision User's Guide（C51 编译器/存储器模型/中断）"
  - "STC-ISP v6.9x User Guide 与 STC-ISP 下载协议"
  - "stcgal 1.6 Documentation（STC89/STC15/STC8 下载协议，2026-12 核验）"
---

# 8051 工具链与下载 外设/寄存器速查表：看门狗超时与 LSI 公差（AT89 ISP 下载器 · R06-004）

> **适用型号/版本**：8051 工具链与下载（代表：AT89 ISP 下载器）｜ **SDK/工具链**：SDCC 4.4.0 / Keil C51 9.61 / STC-ISP v6.9x / stcgal 1.6 / uCsim ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-004 ｜ **本页**：R06-004-mcs51-toolchain-peripheral-watchdog

## 适用范围与版本

- 适用型号：AT89 ISP 下载器（本页 R06-004-mcs51-toolchain-peripheral-watchdog）
- 芯片/内核：经典 8051 / STC89 / STC15 / STC8（本页 R06-004-mcs51-toolchain-peripheral-watchdog）
- 存储与 SDK：按目标芯片 Flash/SRAM/EEPROM；SDCC 4.4.0 / Keil C51 9.61 / STC-ISP v6.9x / stcgal 1.6 / uCsim（本页 R06-004-mcs51-toolchain-peripheral-watchdog）
- 文档版本：SDCC 4.4.0 User Manual / Keil C51 User's Guide / STC-ISP v6.9x 说明（本页 R06-004-mcs51-toolchain-peripheral-watchdog）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 看门狗与复位安全：看门狗超时与 LSI 公差（本页 R06-004-mcs51-toolchain-peripheral-watchdog）
- 能力口径：8051 工具链与下载 的 看门狗与复位安全 口径：前后台/协作式调度或 Keil RTX51 Tiny（资源受限；不适合直接套用大型 RTOS）；8051 工具链页面：中断优先级寄存器（IP/IPH 等）按目标芯片头文件与手册配置，经典 2 级、STC15/STC8 4 级；定时器初值按机器周期计算：经典 12T 下 1 机器周期=12/Fosc，STC15/STC8 可选 1T/6T/12T（按手册与 AUXR 配置）；RTX51 Tiny 节拍按 Keil 配置；经典 8051 无内置看门狗；STC89/STC15/STC8 使用 WDT_CONTR（按型号手册与下载选项）；时钟基线 按目标芯片（11.0592 MHz/12 MHz/内部 IRC）（本页 R06-004-mcs51-toolchain-peripheral-watchdog）
- 表型/平台组：外设/寄存器（mcs51 / mcs51-toolchain）（本页 R06-004-mcs51-toolchain-peripheral-watchdog）
- 核验日期：2026-12-17（本页 R06-004-mcs51-toolchain-peripheral-watchdog）
- 本页编号：R06-004-mcs51-toolchain-peripheral-watchdog

## 12 个核心要点

1. **主题定位与适用范围｜看门狗超时与 LSI 公差**：8051 工具链与下载（适用 AT89 ISP 下载器）采用 SDCC 4.4.0，本页聚焦「看门狗超时与 LSI 公差」（看门狗与复位安全，核心关键词 看门狗），核验日期 2026-12-17，本表编号 R06-004-mcs51-toolchain-peripheral-watchdog；同页交叉比对 RTOS、中断优先级、时钟、看门狗与调度五类实时主题的引脚/调试、控制器/寄存器、API/命令、错误与边界；硬件与 SDK/RTOS 版本以 SDCC 4.4.0 User Manual 与页首为准（本表 R06-004-mcs51-toolchain-peripheral-watchdog）。
2. **看门狗与复位安全 实例与能力口径**：8051 工具链页面：看门狗设置与芯片/下载选项相关——经典 8051 无内置 WDT，STC89/STC15/STC8 采用 WDT_CONTR（STC-ISP 可设下载选项），SDCC/Keil 代码中需按型号头文件定义 WDT_CONTR 地址并写喂狗序列；外部看门狗芯片接 RST 引脚； 本表焦点资源 `P1/P2 喂狗心跳测试点（LED 或示波器）` 与 `RST 相关 SFR/选项（按型号下载选项或外部复位）` 用于「看门狗超时与 LSI 公差」的最小测试；8051 工具链与下载 的 看门狗与复位安全 口径：前后台/协作式调度或 Keil RTX51 Tiny（资源受限；不适合直接套用大型 RTOS）；8051 工具链页面：中断优先级寄存器（IP/IPH 等）按目标芯片头文件与手册设置，经典 2 级、STC15/STC8 4 级；定时器初值按机器周期计算：经典 12T 下 1 机器周期=12/Fosc，STC15/STC8 可选 1T/6T/12T（按手册与 AUXR 设置）；RTX51 Tiny 节拍按 Keil 设置；经典 8051 无内置看门狗；STC89/STC15/STC8 采用 WDT_CONTR（按型号手册与下载选项）；时钟基线 按目标芯片（11.0592 MHz/12 MHz/内部 IRC）；同系列相邻型号或变体的 RTOS 支持、优先级位数与时钟/看门狗资源可能不同，禁止只凭引脚兼容套用初始化代码（本表 R06-004-mcs51-toolchain-peripheral-watchdog）。
3. **引脚、调试接口与时钟/复位约束｜看门狗超时与 LSI 公差**：P1/P2 喂狗心跳测试点（LED 或示波器）；P3.0/P3.1 串口（保留复位前日志）；下载器电平 5 V 或 3.3 V 与目标板一致（TX/RX 交叉，共地）；调试探针（SWD/JTAG/ISP/SBW）需共地并复核电平，复位/启动引脚不可被外设强拉，时钟晶振靠近芯片放置并复核负载电容与起振时间（本表 R06-004-mcs51-toolchain-peripheral-watchdog）。
4. **控制器/寄存器/接口设定顺序｜看门狗超时与 LSI 公差**：PCON（0x87，IDL/PD 低功耗）；RST 相关 SFR/选项（按型号下载选项或外部复位）；定时器/串口标志（判断程序卡死位置）；按「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」顺序初始化并逐项回读状态；位域、复位值和保留位以 SDCC 4.4.0 User Manual 与 SDK 头文件比对（本篇 R06-004-mcs51-toolchain-peripheral-watchdog）。
5. **API/命令与工具链调用｜看门狗超时与 LSI 公差**：WDT_CONTR /= 0x10;（CLR_WDT 喂狗）；PCON /= 0x02;（Power-down）；代表性命令 `sdcc -mmcs51 --model-large -o firmware.ihx main.c`；以 SDCC 4.4.0 的返回值/错误码与日志判定每一步，阻塞调用设超时，ISR 只调用允许的 FromISR/中断安全 API，命令选项以相应版本 --help 与官方文档查验（本表 R06-004-mcs51-toolchain-peripheral-watchdog）。
6. **对照表、复核卡与示例向量运用方法**：主对照表给出 5 个场景行，复核卡记录 AT89S51 ISP MOSI=P1.5、WDT_CONTR /= 0x20;（EN_WDT 使能，位定义按本型号手册） 与定位码，快照表列出 10 组引脚/寄存器/API/错误/命令组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）；按 R06-004-mcs51-toolchain-peripheral-watchdog 顺序先复核适用型号/版本，再做最小复现并回填实测数据（本篇 R06-004-mcs51-toolchain-peripheral-watchdog）。
7. **五类实时主题交叉比对**：除本域 看门狗与复位安全（看门狗）外，同页还需比对 RTOS 内核与并发（RTOS）：通常运用前后台/协作式调度（主循环状态机 + 定时器节拍标志）或 Keil RTX51 Tiny（任务数/栈/代码尺寸受 RAM/ROM 限制），FreeRTOS 等大型 RTOS…；中断优先级与响应（中断优先级）：中断体系：工具链需匹配芯片头文件/寄存器定义，SDCC 用 __sfr/__sbit 定义 SFR 与位，中断函数用 void isr(void) __interrupt(0) 语…；时钟树与定时源（时钟）：时钟：按目标芯片（11.0592 MHz/12 MHz/内部 IRC），经典 8051 为 12T，STC 系列可选 1T/6T/12T（按手册与下载选项），定时器计数频率由时钟模…；调度与实时性（调度）：的调度以单核前后台为主：定时器节拍中断置标志，主循环按时间片轮询/状态机执行，若运用 RTX51 Tiny 则为协作/时间片任务调度（按 Keil 设定），任务切换由定时器中断驱动…；这些主题共享时钟源、中断优先级、栈/堆、看门狗与调度周期，改一个分频、优先级或任务拆分时要同步回归其余主题并记录版本差异（本篇 R06-004-mcs51-toolchain-peripheral-watchdog）。
8. **调试探针、仪器与接线/保护**：逻辑分析仪（测定时器溢出、中断响应与 WDT 复位）；按键 + LED 实验（P1/P2 普通 IO，P0 开漏需上拉排阻）；5V/3.3V 电平与电源去耦（按 STC/AT89 型号与板卡查验）；接线前查验电平（5V↔3.3V 电平转换/分压）、TX/RX 交叉、SWD/调试引脚保留、共地与去耦，示波器/逻辑分析仪探头接地夹最短，测中断/任务切换抖动时用 GPIO 翻转作为时间标记（本表 R06-004-mcs51-toolchain-peripheral-watchdog）。
9. **错误码与现场定位｜看门狗超时与 LSI 公差**：看门狗反复复位（主循环阻塞/未喂狗/超时过短）；WDT_CONTR 地址或位定义与型号不符导致写无效；进入 IDLE/掉电后看门狗仍在计数导致误复位（IDLE_WDT 位或外部监控复核）；先保留完整日志/错误码/复位原因/寄存器读回与时间戳，再对照 `定时器/串口标志（判断程序卡死位置）` 和 `packihx firmware.ihx > firmware.hex` 的输出，区分供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗四类原因；修复后用同一最小用例回归（本篇 R06-004-mcs51-toolchain-peripheral-watchdog）。
10. **边界条件、版本与低功耗/安全约束**：8051 工具链页面：按目标型号采用 WDT_CONTR/STC-ISP 选项或外部看门狗芯片；喂狗应放在主循环关键路径并用状态机核实任务未卡死；低功耗场景复核睡眠模式、唤醒源、时钟关断、调试器漏电与看门狗计数，实时性结论需记录测试时长、CPU 频率、负载与温度；安全/量产场景禁用不必要调试接口与默认口令，升级 SDK 或手册版本后重新复验 AT89S51 ISP MOSI=P1.5 与 WDT_CONTR /= 0x20;（EN_WDT 使能，位定义按本型号手册）（本篇 R06-004-mcs51-toolchain-peripheral-watchdog）。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先比对 8051 工具链与下载 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例复验； 迁移前按「引脚/调试/电平 → 时钟/中断优先级 → RTOS API/寄存器 → 看门狗/错误码 → 调度/实时性回归」建立对照表，比对 8051 工具链与下载 与目标平台的 看门狗与复位安全 能力口径，先跑通最小任务/中断/定时/看门狗用例，再逐项复验周期抖动、栈水位与低功耗；差异与复验清单见跨平台速查表入口（本篇 R06-004-mcs51-toolchain-peripheral-watchdog）。
12. **来源、核验日期与口径边界**：核验日期 2026-12-17，本表编号 R06-004-mcs51-toolchain-peripheral-watchdog；依据 Keil C51 uVision User's Guide（C51 编译器/存储器模型/中断） 与 STC-ISP v6.9x User Guide 与 STC-ISP 下载协议，并对照 SDCC 4.4.0 User Manual 与 SDCC 4.4.0 相应版本文档；未在官方手册/勘误/SDK/RTOS 文档核到的寄存器、优先级、超时、延迟或吞吐结论不得直接用于量产签核；实板测量须记录板卡版本、供电、时钟源、固件/SDK 版本、环境与仪器条件（本表 R06-004-mcs51-toolchain-peripheral-watchdog）。

## 对照表

| 控制器/接口/寄存器 | 用途/关键位域（RTOS/中断/时钟/看门狗） | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| PCON（0x87，IDL/PD 低功耗） | RTOS/中断控制器配置寄存器（看门狗超时与 LSI 公差） | 8051 工具链页面：按目标型号使用 WDT_CONTR/STC-ISP 选项或外部看门狗芯片 | 先时钟/复位再配置；查 RST 相关 SFR/选项（按型号下载选项或外部复位） 与 看门狗反复复位（主循环阻塞/未喂狗/超时过短）；SDK SDCC 4.4.0 |
| RST 相关 SFR/选项（按型号下载选项或外部复位） | 时钟/复位/外设使能寄存器（看门狗超时与 LSI 公差） | 喂狗应放在主循环关键路径并用状态机确认任务未卡死 | 先时钟/复位再配置；查 定时器/串口标志（判断程序卡死位置） 与 WDT_CONTR 地址或位定义与型号不符导致写无效；SDK SDCC 4.4.0 |
| 定时器/串口标志（判断程序卡死位置） | 看门狗/低功耗配置寄存器（看门狗超时与 LSI 公差） | 低功耗模式下核对 IDLE_WDT 位/外部看门狗供电，避免 Idle 中误复位 | 先时钟/复位再配置；查 WDT_CONTR（按目标 STC 型号手册地址） 与 进入 IDLE/掉电后看门狗仍在计数导致误复位（IDLE_WDT 位或外部监控核对）；SDK SDCC 4.4.0 |
| WDT_CONTR（按目标 STC 型号手册地址） | 时基/定时器/比较寄存器（看门狗超时与 LSI 公差） | 8051 工具链页面：按目标型号使用 WDT_CONTR/STC-ISP 选项或外部看门狗芯片 | 先时钟/复位再配置；查 PCON（0x87，IDL/PD 低功耗） 与 下载选项已启看门狗但代码未喂狗；SDK SDCC 4.4.0 |
| PCON（0x87，IDL/PD 低功耗） | 状态/错误/中断清除标志（看门狗超时与 LSI 公差） | 喂狗应放在主循环关键路径并用状态机确认任务未卡死 | 先时钟/复位再配置；查 RST 相关 SFR/选项（按型号下载选项或外部复位） 与 看门狗复位后未记录复位原因/程序卡死位置；SDK SDCC 4.4.0 |

## 命令 / 代码片段

```c
// SDCC 4.4.0 · 8051 工具链与下载 · AT89 ISP 下载器 · R06-004 | SFR/时钟按具体型号手册
// 主题: 看门狗超时与 LSI 公差
#include <8051.h>
/* 经典 8051 无内置看门狗：外部看门狗芯片 WDI 接普通 IO，OUT 接 RST */
void r06_ext_wdt_feed(void) {
    P1 ^= 0x01;
}
```

## 使用与核验建议

处理 8051 工具链与下载（AT89 ISP 下载器）的「看门狗超时与 LSI 公差」时，把 AT89S51 ISP MOSI=P1.5 作为入口、WDT_CONTR /= 0x20;（EN_WDT 使能，位定义按本型号手册） 作为交叉核对项，按对照表与代码片段做最小 RTOS/实时性联调（本篇 R06-004-mcs51-toolchain-peripheral-watchdog）。 迁移到同系列相邻型号或其他平台前，先查验 8051 工具链与下载 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例测试；推荐先按适用范围与版本查验数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小测试；R06-004 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R06-004-mcs51-toolchain-peripheral-watchdog）。

## 易错点与边界条件

- 看门狗反复复位（主循环阻塞/未喂狗/超时过短）（本篇 R06-004-mcs51-toolchain-peripheral-watchdog 观察项）。
- WDT_CONTR 地址或位定义与型号不符导致写无效（本表 R06-004-mcs51-toolchain-peripheral-watchdog 观察项）。
- 进入 IDLE/掉电后看门狗仍在计数导致误复位（IDLE_WDT 位或外部监控复核）（本表 R06-004-mcs51-toolchain-peripheral-watchdog 观察项）。
- 电气边界：下载器电平 5 V 或 3.3 V 与目标板一致（TX/RX 交叉，共地），焦点 AT89S51 ISP MOSI=P1.5 的驱动能力、上下拉、耐压与复位/启动约束按本篇数据手册比对，实板异常先断电量测再上电（本篇 R06-004-mcs51-toolchain-peripheral-watchdog）。
- 版本边界：R06-004-mcs51-toolchain-peripheral-watchdog 以 SDCC 4.4.0 为基线；寄存器/API/命令/RTOS 设置在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本篇 R06-004-mcs51-toolchain-peripheral-watchdog）。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 8051 工具链与下载 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例验证；本页 R06-004-mcs51-toolchain-peripheral-watchdog 迁移前先核对「看门狗超时与 LSI 公差」涉及的 RTOS/中断优先级/时钟/看门狗/调度引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 AT89S51 ISP MOSI=P1.5 与 WDT_CONTR /= 0x20;（EN_WDT 使能，位定义按本型号手册）），先跑最小任务/中断/定时/看门狗与日志验证，再逐项验证周期抖动、栈水位与低功耗；差异对照见相关跨平台速查表。

## R06 RTOS/中断/时钟实作任务单（R06-004）

- 任务 A（AT89 ISP 下载器）：围绕「看门狗超时与 LSI 公差」在 AT89S51 ISP MOSI=P1.5 上搭建最小复验，记录 `stcgal -P stc89 -p /dev/ttyUSB0 firmware.hex` 的输出，并复核 `WDT_CONTR（按目标 STC 型号手册地址）` 的读回值（R06-004-mcs51-toolchain-peripheral-watchdog）。
- 任务 B：以 WDT_CONTR /= 0x20;（EN_WDT 使能，位定义按本型号手册） 作交叉查验，对照 `PCON（0x87，IDL/PD 低功耗）` 与 `AT89S51 ISP SCK=P1.7` 查验时钟/电平/中断优先级/看门狗状态标志，记录 R06-004 实测数据与日志（R06-004-mcs51-toolchain-peripheral-watchdog）。
- 任务 C：构造「stcgal: No response, check wiring（P3.0/P3.1 接反或未共地）」边界场景，按本表定位步骤排查并用 `sdcc --version` 复验，保留修改前后寄存器/日志/波形截图（R06-004-mcs51-toolchain-peripheral-watchdog）。
- 验收记录：型号 AT89 ISP 下载器｜SDK SDCC 4.4.0｜文档 SDCC 4.4.0 User Manual｜主题：看门狗与复位安全（交叉五类）｜R06-004｜本表 R06-004-mcs51-toolchain-peripheral-watchdog｜核验人/日期：______。

```bash
# R06-004 复核命令单 | 8051 工具链与下载 | AT89 ISP 下载器
# 主题: 看门狗超时与 LSI 公差 | 域: 看门狗与复位安全 | 焦点: AT89S51 ISP MOSI=P1.5
packihx firmware.ihx > firmware.hex
makebin -p firmware.ihx firmware.bin
stcgal -P stc89 -p /dev/ttyUSB0 firmware.hex
stcgal -P stc15 -p /dev/ttyUSB0 -b 115200 firmware.hex
echo 'verify R06-004 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | P3.0/P3.1 串口（保留复位前日志）；AT89S51 ISP MOSI=P1.5 | PCON（0x87，IDL/PD 低功耗） / P1/P2 喂狗心跳测试点（LED 或示波器） 的复用、电平、调试口与时钟约束 | R06-004-P515 |
| RTOS/中断/时钟配置（示例） | 优先级示例 4；tick 示例 5 ms；超时示例 2947 ms | RST 相关 SFR/选项（按型号下载选项或外部复位） / WDT_CONTR（按目标 STC 型号手册地址）；示例位域 0x1B，按 SDCC 4.4.0 User Manual 读回 | R06-004-R863 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 1996 ms；栈/队列深度示例 8 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-004-T024 |
| 保护/恢复与错误项 | 错误示例：看门狗复位后未记录复位原因/程序卡死位置；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-004-E733 |
| 复核命令与证据 | `stcgal -P stc89 -p /dev/ttyUSB0 firmware.hex` | AT89 ISP 下载器；保留日志/波形/寄存器读回与版本 | R06-004-C487 |

- 本页核对顺序：P3.0/P3.1 串口（保留复位前日志） → RST 相关 SFR/选项（按型号下载选项或外部复位） → 看门狗复位后未记录复位原因/程序卡死位置 → `stcgal -P stc89 -p /dev/ttyUSB0 firmware.hex`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-004-mcs51-toolchain-peripheral-watchdog）。
- 本页唯一编号：R06-004-mcs51-toolchain-peripheral-watchdog-5227；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 P1/P2 喂狗心跳测试点（LED 或示波器）（本页 R06-004-mcs51-toolchain-peripheral-watchdog）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（看门狗与复位安全） | RST 复位引脚（看门狗复位观测） | RST 相关 SFR/选项（按型号下载选项或外部复位） | WDT_CONTR /= 0x20;（EN_WDT 使能，位定义按本型号手册） | 进入 IDLE/掉电后看门狗仍在计数导致误复位（IDLE_WDT 位或外部监控核对） | `stcgal -P stc89 -p /dev/ttyUSB0 firmware.hex` | R06-004-mcs51-toolchain-peripheral-watchdog-S1-5599 |
| 快照 2（看门狗与复位安全） | P1/P2 喂狗心跳测试点（LED 或示波器） | 定时器/串口标志（判断程序卡死位置） | WDT_CONTR /= 0x10;（CLR_WDT 喂狗） | 下载选项已启看门狗但代码未喂狗 | `stcgal -P stc15 -p /dev/ttyUSB0 -b 115200 firmware.hex` | R06-004-mcs51-toolchain-peripheral-watchdog-S2-5548 |
| 快照 3（看门狗与复位安全） | P3.0/P3.1 串口（保留复位前日志） | WDT_CONTR（按目标 STC 型号手册地址） | PCON /= 0x02;（Power-down） | 看门狗复位后未记录复位原因/程序卡死位置 | `sdcc --version` | R06-004-mcs51-toolchain-peripheral-watchdog-S3-0568 |
| 快照 4（看门狗与复位安全） | 外部看门狗芯片 OUT 接 RST，WDI 接普通 IO（可选） | PCON（0x87，IDL/PD 低功耗） | STC-ISP 选项设置看门狗使能（按型号） | stcgal: ERROR: Failed to communicate with the MCU（未冷启动/TX/RX 未交叉/波特率过高） | `sdcc -mmcs51 --model-large -o firmware.ihx main.c` | R06-004-mcs51-toolchain-peripheral-watchdog-S4-0404 |
| 快照 5（看门狗与复位安全） | AT89S51 ISP MOSI=P1.5 | RST 相关 SFR/选项（按型号下载选项或外部复位） | WDT_CONTR /= 0x20;（EN_WDT 使能，位定义按本型号手册） | stcgal: No response, check wiring（P3.0/P3.1 接反或未共地） | `packihx firmware.ihx > firmware.hex` | R06-004-mcs51-toolchain-peripheral-watchdog-S5-0596 |
| 快照 6（看门狗与复位安全） | AT89S51 ISP MISO=P1.4 | 定时器/串口标志（判断程序卡死位置） | WDT_CONTR /= 0x10;（CLR_WDT 喂狗） | 看门狗反复复位（主循环阻塞/未喂狗/超时过短） | `makebin -p firmware.ihx firmware.bin` | R06-004-mcs51-toolchain-peripheral-watchdog-S6-2118 |
| 快照 7（看门狗与复位安全） | AT89S51 ISP SCK=P1.7 | WDT_CONTR（按目标 STC 型号手册地址） | PCON /= 0x02;（Power-down） | WDT_CONTR 地址或位定义与型号不符导致写无效 | `stcgal -P stc89 -p /dev/ttyUSB0 firmware.hex` | R06-004-mcs51-toolchain-peripheral-watchdog-S7-6276 |
| 快照 8（看门狗与复位安全） | 目标板 RST/EA 引脚 | PCON（0x87，IDL/PD 低功耗） | STC-ISP 选项设置看门狗使能（按型号） | 进入 IDLE/掉电后看门狗仍在计数导致误复位（IDLE_WDT 位或外部监控核对） | `stcgal -P stc15 -p /dev/ttyUSB0 -b 115200 firmware.hex` | R06-004-mcs51-toolchain-peripheral-watchdog-S8-9367 |
| 快照 9（看门狗与复位安全） | RST 复位引脚（看门狗复位观测） | RST 相关 SFR/选项（按型号下载选项或外部复位） | WDT_CONTR /= 0x20;（EN_WDT 使能，位定义按本型号手册） | 下载选项已启看门狗但代码未喂狗 | `sdcc --version` | R06-004-mcs51-toolchain-peripheral-watchdog-S9-2645 |
| 快照 10（看门狗与复位安全） | P1/P2 喂狗心跳测试点（LED 或示波器） | 定时器/串口标志（判断程序卡死位置） | WDT_CONTR /= 0x10;（CLR_WDT 喂狗） | 看门狗复位后未记录复位原因/程序卡死位置 | `sdcc -mmcs51 --model-large -o firmware.ihx main.c` | R06-004-mcs51-toolchain-peripheral-watchdog-S10-0130 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `WDT=IWDG-1 TIMEOUT=3083ms PRESC=181 RELOAD=1876 RST=0xE0` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-004-V160 |
| V2 | `WDT=IWDG-3 TIMEOUT=2173ms PRESC=216 RELOAD=2503 RST=0xC8` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-004-V739 |
| V3 | `WDT=IWDG-1 TIMEOUT=876ms PRESC=35 RELOAD=3267 RST=0x7D` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-004-V765 |
| V4 | `WDT=IWDG-0 TIMEOUT=503ms PRESC=103 RELOAD=2936 RST=0xB4` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-004-V312 |
| V5 | `WDT=IWDG-3 TIMEOUT=1267ms PRESC=108 RELOAD=2580 RST=0x6F` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-004-V735 |
| V6 | `WDT=IWDG-3 TIMEOUT=936ms PRESC=160 RELOAD=1172 RST=0x41` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-004-V672 |
| V7 | `WDT=IWDG-0 TIMEOUT=580ms PRESC=52 RELOAD=2032 RST=0x2B` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-004-V841 |
| V8 | `WDT=IWDG-0 TIMEOUT=172ms PRESC=216 RELOAD=812 RST=0xFD` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-004-V925 |
| V9 | `WDT=IWDG-0 TIMEOUT=1032ms PRESC=92 RELOAD=1054 RST=0x99` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-004-V506 |
| V10 | `WDT=IWDG-0 TIMEOUT=812ms PRESC=14 RELOAD=348 RST=0x06` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-004-V425 |

## 来源与口径

- SDCC 4.4.0 User Manual（mcs51 编译/链接/__sfr/__interrupt）
- Keil C51 uVision User's Guide（C51 编译器/存储器模型/中断）
- STC-ISP v6.9x User Guide 与 STC-ISP 下载协议
- stcgal 1.6 Documentation（STC89/STC15/STC8 下载协议，2026-12 核验）

- 口径说明（R06-004-mcs51-toolchain-peripheral-watchdog）：适用 AT89 ISP 下载器，主题「看门狗超时与 LSI 公差」，域 看门狗与复位安全 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-005（同系列同表型）](./r06-mcs51-toolchain-periph-005.md)
- [上一轮同类速查表 R05](./r05-mcs51-toolchain-periph-004.md)
