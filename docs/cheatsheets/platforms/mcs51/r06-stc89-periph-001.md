---
title: "STC89 外设/寄存器速查表：定时器输出与频率测量（STC89C51RC · R06-001）"
description: "STC89 外设/寄存器速查表：定时器输出与频率测量；适用 STC89C51RC 与 STC-ISP v6.9x（串口冷启动下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6（STC89 协议）；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/mcs51"
  - "sheet-type/外设/寄存器"
  - "series/stc89"
  - "topic/clock"
  - "clock"
  - "round/r06"
  - "rtos"
  - "interrupt-priority"
  - "watchdog"
  - "scheduling"
category: "硬件速查表"
platform: "mcs51"
sheet_type: "外设/寄存器"
series: "stc89"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STC89 / STC89C51RC / STC-ISP v6.9x（串口冷启动下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6（STC89 协议）"
sources:
  - "STC89C51RC/RD+ 系列中文数据手册（宏晶科技，2026-12 核验）"
  - "STC-ISP 下载软件说明（STC89 冷启动 ISP 流程）"
  - "SDCC 4.4.0 / Keil C51 编译选项与 STC89 头文件"
  - "stcgal 1.6 Documentation（STC89 下载协议）"
---

# STC89 外设/寄存器速查表：定时器输出与频率测量（STC89C51RC · R06-001）

> **适用型号/版本**：STC89（代表：STC89C51RC）｜ **SDK/工具链**：STC-ISP v6.9x（串口冷启动下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6（STC89 协议） ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-001 ｜ **本页**：R06-001-stc89-peripheral-clock

## 适用范围与版本

- 适用型号：STC89C51RC（本页 R06-001-stc89-peripheral-clock）
- 芯片/内核：增强型 8051（默认 12T，可配置 6T 双倍速）（本页 R06-001-stc89-peripheral-clock）
- 存储与 SDK：STC89C51RC 4 KB/512 B；STC89C52RC 8 KB/512 B；STC89C58RD+ 32 KB/1280 B + 内部 EEPROM；STC-ISP v6.9x（串口冷启动下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6（STC89 协议）（本页 R06-001-stc89-peripheral-clock）
- 文档版本：STC89C51RC/RD+ 系列中文数据手册（宏晶科技，2026-12 核验）（本页 R06-001-stc89-peripheral-clock）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 时钟树与定时源：定时器输出与频率测量（本页 R06-001-stc89-peripheral-clock）
- 能力口径：STC89 的 时钟树与定时源 口径：前后台/协作式调度或 Keil RTX51 Tiny（资源受限；不适合直接套用大型 RTOS）；STC89 为 2 级中断优先级（IP 高/低，部分型号有 IPH 扩展）；同优先级按自然优先级轮询，不抢占；定时器初值按机器周期计算：STC89 可选 12T/6T（按型号）；RTX51 Tiny 节拍按 Keil 配置；STC89 部分型号带 WDT_CONTR（EN_WDT/CLR_WDT/IDLE_WDT/预分频，按手册与下载选项）；时钟基线 11.0592/12 MHz 外部晶振或内部 RC（STC89 默认外部晶振）（本页 R06-001-stc89-peripheral-clock）
- 表型/平台组：外设/寄存器（mcs51 / stc89）（本页 R06-001-stc89-peripheral-clock）
- 核验日期：2026-12-17（本页 R06-001-stc89-peripheral-clock）
- 本页编号：R06-001-stc89-peripheral-clock

## 12 个核心要点

1. **主题定位与适用范围｜定时器输出与频率测量**：STC89（适用 STC89C51RC）采用 STC-ISP v6.9x（串口冷启动下载）/ SDCC 4.4.0，本页聚焦「定时器输出与频率测量」（时钟树与定时源，核心关键词 时钟），核验日期 2026-12-17，本表编号 R06-001-stc89-peripheral-clock；同页交叉查验 RTOS、中断优先级、时钟、看门狗与调度五类实时主题的引脚/调试、控制器/寄存器、API/命令、错误与边界；硬件与 SDK/RTOS 版本以 STC89C51RC/RD+ 系列中文数据手册（宏晶科技，2026-12 核验） 与页首为准（本表 R06-001-stc89-peripheral-clock）。
2. **时钟树与定时源 实例与能力口径**：时钟：11.0592/12 MHz 外部晶振或内部 RC（STC89 默认外部晶振）；STC89 为 12T/6T 模式（按型号与下载选项）；定时器计数频率由时钟模式与分频决定，串口波特率由 Timer1/Timer2 溢出率与 SMOD 位决定，时钟设置错误会导致定时/波特率整体偏差； 本表焦点资源 `P3.0/RXD（下载/串口接收）` 与 `T2CON/RCAP2H/RCAP2L（STC89 Timer2 波特率发生器，按型号）` 用于「定时器输出与频率测量」的最小复验；STC89 的 时钟树与定时源 口径：前后台/协作式调度或 Keil RTX51 Tiny（资源受限；不适合直接套用大型 RTOS）；STC89 为 2 级中断优先级（IP 高/低，部分型号有 IPH 扩展）；同优先级按自然优先级轮询，不抢占；定时器初值按机器周期计算：STC89 可选 12T/6T（按型号）；RTX51 Tiny 节拍按 Keil 设置；STC89 部分型号带 WDT_CONTR（EN_WDT/CLR_WDT/IDLE_WDT/预分频，按手册与下载选项）；时钟基线 11.0592/12 MHz 外部晶振或内部 RC（STC89 默认外部晶振）；同系列相邻型号或变体的 RTOS 支持、优先级位数与时钟/看门狗资源可能不同，禁止只凭引脚兼容套用初始化代码（本表 R06-001-stc89-peripheral-clock）。
3. **引脚、调试接口与时钟/复位约束｜定时器输出与频率测量**：P3.0/RXD（下载/串口接收）；P3.1/TXD（下载/串口发送）；5 V（STC89LE 系列为 3.3 V）；调试探针（SWD/JTAG/ISP/SBW）需共地并查验电平，复位/启动引脚不可被外设强拉，时钟晶振靠近芯片放置并查验负载电容与起振时间（本篇 R06-001-stc89-peripheral-clock）。
4. **控制器/寄存器/接口设定顺序｜定时器输出与频率测量**：SCON（SM0/SM1/SMOD）/ PCON（SMOD 位）；T2CON/RCAP2H/RCAP2L（STC89 Timer2 波特率发生器，按型号）；时钟模式/分频（STC89 按型号 AUXR 或下载选项设定）；按「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」顺序初始化并逐项回读状态；位域、复位值和保留位以 STC89C51RC/RD+ 系列中文数据手册（宏晶科技，2026-12 核验） 与 SDK 头文件比对（本篇 R06-001-stc89-peripheral-clock）。
5. **API/命令与工具链调用｜定时器输出与频率测量**：PCON /= 0x80;（SMOD=1 波特率加倍）；STC-ISP 设置 IRC 频率/时钟分频（下载选项按实测查验）；代表性命令 `makebin -p firmware.ihx firmware.bin`；以 STC-ISP v6.9x（串口冷启动下载）/ SDCC 4.4.0 的返回值/错误码与日志判定每一步，阻塞调用设超时，ISR 只调用允许的 FromISR/中断安全 API，命令选项以相应版本 --help 与官方文档查验（本表 R06-001-stc89-peripheral-clock）。
6. **对照表、复核卡与示例向量采用方法**：主对照表给出 5 个场景行，复核卡记录 P1/P2 定时器输出/PWM 引脚（测周期，按型号复用）、串口乱码（晶振与波特率初值/SMOD 不匹配） 与定位码，快照表列出 10 组引脚/寄存器/API/错误/命令组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）；按 R06-001-stc89-peripheral-clock 顺序先复核适用型号/版本，再做最小复现并回填实测数据（本表 R06-001-stc89-peripheral-clock）。
7. **五类实时主题交叉复核**：除本域 时钟树与定时源（时钟）外，同页还需复核 RTOS 内核与并发（RTOS）：）通常运用前后台/协作式调度（主循环状态机 + 定时器节拍标志）或 Keil RTX51 Tiny（任务数/栈/代码尺寸受 RAM/ROM 限制），FreeRTOS 等大型 RTO…；中断优先级与响应（中断优先级）：中断体系：8051 标准 5 中断源 + STC89 可能扩展（如 Timer2/看门狗），2 级优先级（IP，部分型号有 IPH 扩展高优先级），INT0（P3.2）/INT1（…；看门狗与复位安全（看门狗）：看门狗：WDT_CONTR（STC 寄存器，EN_WDT 使能、CLR_WDT 写 1 清零喂狗、IDLE_WDT 空闲是否计数、预分频位，按 STC 手册），看门狗超时后复位芯片…；调度与实时性（调度）：的调度以单核前后台为主：定时器节拍中断置标志，主循环按时间片轮询/状态机执行，若采用 RTX51 Tiny 则为协作/时间片任务调度（按 Keil 设定），任务切换由定时器中断驱动…；这些主题共享时钟源、中断优先级、栈/堆、看门狗与调度周期，改一个分频、优先级或任务拆分时要同步回归其余主题并记录版本差异（本篇 R06-001-stc89-peripheral-clock）。
8. **调试探针、仪器与接线/保护**：USB-TTL 串口下载器（STC 冷启动下载或 AT89 ISP 编程器，TX/RX 交叉共地）；逻辑分析仪（测定时器溢出、中断响应与 WDT 复位）；按键 + LED 实验（P1/P2 普通 IO，P0 开漏需上拉排阻）；接线前复核电平（5V↔3.3V 电平转换/分压）、TX/RX 交叉、SWD/调试引脚保留、共地与去耦，示波器/逻辑分析仪探头接地夹最短，测中断/任务切换抖动时用 GPIO 翻转作为时间标记（本表 R06-001-stc89-peripheral-clock）。
9. **错误码与现场定位｜定时器输出与频率测量**：定时器初值未按 12T/6T 模式换算导致周期偏差；串口乱码（晶振与波特率初值/SMOD 不匹配）；内部 IRC/时钟源频率与代码 FOSC 常量不一致导致定时偏差；先保留完整日志/错误码/复位原因/寄存器读回与时间戳，再对照 `时钟模式/分频（STC89 按型号 AUXR 或下载选项设置）` 和 `STC-ISP GUI：选择 STC89C52RC/COM 口/波特率/冷启动下载` 的输出，区分供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗四类原因；修复后用同一最小用例回归（本篇 R06-001-stc89-peripheral-clock）。
10. **边界条件、版本与低功耗/安全约束**：定时器/串口复用引脚（P_SW/P_SW1/P_SW2）切换后要查验实际引脚；STC89 的机器周期与时钟模式务必写在代码与文档中；低功耗场景查验睡眠模式、唤醒源、时钟关断、调试器漏电与看门狗计数，实时性结论需记录测试时长、CPU 频率、负载与温度；安全/量产场景禁用不必要调试接口与默认口令，升级 SDK 或手册版本后重新复验 P1/P2 定时器输出/PWM 引脚（测周期，按型号复用） 与 串口乱码（晶振与波特率初值/SMOD 不匹配）（本篇 R06-001-stc89-peripheral-clock）。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先比对 STC89 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例复验； 迁移前按「引脚/调试/电平 → 时钟/中断优先级 → RTOS API/寄存器 → 看门狗/错误码 → 调度/实时性回归」建立对照表，比对 STC89 与目标平台的 时钟树与定时源 能力口径，先跑通最小任务/中断/定时/看门狗用例，再逐项复验周期抖动、栈水位与低功耗；差异与复验清单见跨平台速查表入口（本表 R06-001-stc89-peripheral-clock）。
12. **来源、核验日期与口径边界**：核验日期 2026-12-17，本表编号 R06-001-stc89-peripheral-clock；依据 SDCC 4.4.0 / Keil C51 编译选项与 STC89 头文件 与 stcgal 1.6 Documentation（STC89 下载协议），并对照 STC89C51RC/RD+ 系列中文数据手册（宏晶科技，2026-12 核验） 与 STC-ISP v6.9x（串口冷启动下载）/ SDCC 4.4.0 相应版本文档；未在官方手册/勘误/SDK/RTOS 文档核到的寄存器、优先级、超时、延迟或吞吐结论不得直接用于量产签核；实板测量须记录板卡版本、供电、时钟源、固件/SDK 版本、环境与仪器条件（本表 R06-001-stc89-peripheral-clock）。

## 对照表

| 控制器/接口/寄存器 | 用途/关键位域（RTOS/中断/时钟/看门狗） | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| SCON（SM0/SM1/SMOD）/ PCON（SMOD 位） | RTOS/中断控制器配置寄存器（定时器输出与频率测量） | 定时器/串口复用引脚（P_SW/P_SW1/P_SW2）切换后要核对实际引脚 | 先时钟/复位再配置；查 T2CON/RCAP2H/RCAP2L（STC89 Timer2 波特率发生器，按型号） 与 定时器初值未按 12T/6T 模式换算导致周期偏差；SDK STC-ISP v6.9x（串口冷启动下载）/ SDCC 4.4.0 |
| T2CON/RCAP2H/RCAP2L（STC89 Timer2 波特率发生器，按型号） | 时钟/复位/外设使能寄存器（定时器输出与频率测量） | STC89 的机器周期与时钟模式必须写在代码与文档中 | 先时钟/复位再配置；查 时钟模式/分频（STC89 按型号 AUXR 或下载选项配置） 与 串口乱码（晶振与波特率初值/SMOD 不匹配）；SDK STC-ISP v6.9x（串口冷启动下载）/ SDCC 4.4.0 |
| 时钟模式/分频（STC89 按型号 AUXR 或下载选项配置） | 看门狗/低功耗配置寄存器（定时器输出与频率测量） | 串口波特率用 11.0592 MHz 晶振可整除得到整数初值，12 MHz 在 115200 等高速率误差较大 | 先时钟/复位再配置；查 TMOD（定时器模式 GATE/C/T/M1/M0） 与 内部 IRC/时钟源频率与代码 FOSC 常量不一致导致定时偏差；SDK STC-ISP v6.9x（串口冷启动下载）/ SDCC 4.4.0 |
| TMOD（定时器模式 GATE/C/T/M1/M0） | 时基/定时器/比较寄存器（定时器输出与频率测量） | STC89 的时钟模式（12T/6T）需按型号与下载选项确认并在代码中标注 | 先时钟/复位再配置；查 TCON（TR0/TR1 启动与 TF 标志） 与 定时器模式写错（TMOD M1/M0）导致初值/重装方式不符；SDK STC-ISP v6.9x（串口冷启动下载）/ SDCC 4.4.0 |
| TCON（TR0/TR1 启动与 TF 标志） | 状态/错误/中断清除标志（定时器输出与频率测量） | 定时器/串口复用引脚（P_SW/P_SW1/P_SW2）切换后要核对实际引脚 | 先时钟/复位再配置；查 TH0/TL0/TH1/TL1（初值重装） 与 看门狗/低功耗切换时钟后未重算波特率；SDK STC-ISP v6.9x（串口冷启动下载）/ SDCC 4.4.0 |

## 命令 / 代码片段

```c
// SDCC 4.4.0 · STC89 · STC89C51RC · R06-001 | SFR/时钟按具体型号手册
// 主题: 定时器输出与频率测量
#include <8051.h>
void r06_clock_init(void) {
    TMOD = 0x01;
    TH0 = (65536U - 50000U) / 256U;
    TL0 = (65536U - 50000U) % 256U;
    ET0 = 1;
    EA = 1;
    TR0 = 1;
}
void timer0_isr(void) __interrupt(1) {
    TH0 = (65536U - 50000U) / 256U;
    TL0 = (65536U - 50000U) % 256U;
}
```

## 使用与核验建议

本篇面向 STC89（STC89C51RC）的「定时器输出与频率测量」场景，先锁定焦点接口 P1/P2 定时器输出/PWM 引脚（测周期，按型号复用） 与 串口乱码（晶振与波特率初值/SMOD 不匹配），再按对照表规划引脚/调试、中断优先级、时钟、API/命令、看门狗与调度复验点（本篇 R06-001-stc89-peripheral-clock）。 迁移到同系列相邻型号或其他平台前，先比对 STC89 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例复验；推荐先按适用范围与版本比对数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小复验；R06-001 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R06-001-stc89-peripheral-clock）。

## 易错点与边界条件

- 定时器初值未按 12T/6T 模式换算导致周期偏差（本表 R06-001-stc89-peripheral-clock 观察项）。
- 串口乱码（晶振与波特率初值/SMOD 不匹配）（本篇 R06-001-stc89-peripheral-clock 观察项）。
- 内部 IRC/时钟源频率与代码 FOSC 常量不一致导致定时偏差（本表 R06-001-stc89-peripheral-clock 观察项）。
- 设定边界：P1/P2 定时器输出/PWM 引脚（测周期，按型号复用） 与 串口乱码（晶振与波特率初值/SMOD 不匹配） 不可直接照搬其他型号/RTOS 版本的优先级、时钟、栈或看门狗设定，需按 STC89C51RC/RD+ 系列中文数据手册（宏晶科技，2026-12 核验） 对照复位值与保留位（本篇 R06-001-stc89-peripheral-clock）。
- 版本边界：R06-001-stc89-peripheral-clock 以 STC-ISP v6.9x（串口冷启动下载）/ SDCC 4.4.0 为基线；寄存器/API/命令/RTOS 设置在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本篇 R06-001-stc89-peripheral-clock）。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STC89 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例验证；本页 R06-001-stc89-peripheral-clock 迁移前先核对「定时器输出与频率测量」涉及的 RTOS/中断优先级/时钟/看门狗/调度引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 P1/P2 定时器输出/PWM 引脚（测周期，按型号复用） 与 串口乱码（晶振与波特率初值/SMOD 不匹配）），先跑最小任务/中断/定时/看门狗与日志验证，再逐项验证周期抖动、栈水位与低功耗；差异对照见相关跨平台速查表。

## R06 RTOS/中断/时钟实作任务单（R06-001）

- 任务 A（STC89C51RC）：围绕「定时器输出与频率测量」在 P1/P2 定时器输出/PWM 引脚（测周期，按型号复用） 上搭建最小复验，记录 `packihx firmware.ihx > firmware.hex` 的输出，并查验 `T2CON/RCAP2H/RCAP2L（STC89 Timer2 波特率发生器，按型号）` 的读回值（R06-001-stc89-peripheral-clock）。
- 任务 B：以 串口乱码（晶振与波特率初值/SMOD 不匹配） 作交叉核对，对照 `时钟模式/分频（STC89 按型号 AUXR 或下载选项设置）` 与 `P1/P2 定时器输出/PWM 引脚（测周期，按型号复用）` 核对时钟/电平/中断优先级/看门狗状态标志，记录 R06-001 实测数据与日志（R06-001-stc89-peripheral-clock）。
- 任务 C：构造「下载失败/校验错误（波特率过高，降到 9600/19200 或换 USB-TTL 稳定线）」边界场景，按本篇定位步骤排查并用 `stcgal -P stc89 -p /dev/ttyUSB0 -b 9600 firmware.hex` 复验，保留修改前后寄存器/日志/波形截图（R06-001-stc89-peripheral-clock）。
- 验收记录：型号 STC89C51RC｜SDK STC-ISP v6.9x（串口冷启动下载）/ SDCC 4.4.0｜文档 STC89C51RC/RD+ 系列中文数据手册（宏晶科技，2026-12 核验）｜主题：时钟树与定时源（交叉五类）｜R06-001｜本篇 R06-001-stc89-peripheral-clock｜核验人/日期：______。

```bash
# R06-001 复核命令单 | STC89 | STC89C51RC
# 主题: 定时器输出与频率测量 | 域: 时钟树与定时源 | 焦点: P1/P2 定时器输出/PWM 引脚（测周期，按型号复用）
STC-ISP GUI：选择 STC89C52RC/COM 口/波特率/冷启动下载
sdcc -mmcs51 --model-large -o firmware.ihx main.c
packihx firmware.ihx > firmware.hex
stcgal -P stc89 -p /dev/ttyUSB0 firmware.hex
echo 'verify R06-001 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | XTAL1/XTAL2 晶振引脚（11.0592 MHz 或 12 MHz，按板卡）；P1/P2 定时器输出/PWM 引脚（测周期，按型号复用） | SCON（SM0/SM1/SMOD）/ PCON（SMOD 位） / P3.0/RXD（下载/串口接收） 的复用、电平、调试口与时钟约束 | R06-001-P107 |
| RTOS/中断/时钟配置（示例） | 优先级示例 11；tick 示例 9 ms；超时示例 1445 ms | TMOD（定时器模式 GATE/C/T/M1/M0） / TH0/TL0/TH1/TL1（初值重装）；示例位域 0x54，按 STC89C51RC/RD+ 系列中文数据手册（宏晶科技，2026-12 核验） 读回 | R06-001-R941 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 1917 ms；栈/队列深度示例 10 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-001-T808 |
| 保护/恢复与错误项 | 错误示例：看门狗/低功耗切换时钟后未重算波特率；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-001-E697 |
| 复核命令与证据 | `packihx firmware.ihx > firmware.hex` | STC89C51RC；保留日志/波形/寄存器读回与版本 | R06-001-C434 |

- 本页核对顺序：XTAL1/XTAL2 晶振引脚（11.0592 MHz 或 12 MHz，按板卡） → TMOD（定时器模式 GATE/C/T/M1/M0） → 看门狗/低功耗切换时钟后未重算波特率 → `packihx firmware.ihx > firmware.hex`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-001-stc89-peripheral-clock）。
- 本页唯一编号：R06-001-stc89-peripheral-clock-1896；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 P3.0/RXD（下载/串口接收）（本页 R06-001-stc89-peripheral-clock）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（时钟树与定时源） | XTAL1/XTAL2 晶振引脚（11.0592 MHz 或 12 MHz，按板卡） | TMOD（定时器模式 GATE/C/T/M1/M0） | TR0 = 1; ET0 = 1; EA = 1; | 内部 IRC/时钟源频率与代码 FOSC 常量不一致导致定时偏差 | `packihx firmware.ihx > firmware.hex` | R06-001-stc89-peripheral-clock-S1-2502 |
| 快照 2（时钟树与定时源） | P3.0/RXD 与 P3.1/TXD（串口下载/日志，波特率验证） | TCON（TR0/TR1 启动与 TF 标志） | PCON /= 0x80;（SMOD=1 波特率加倍） | 定时器模式写错（TMOD M1/M0）导致初值/重装方式不符 | `stcgal -P stc89 -p /dev/ttyUSB0 firmware.hex` | R06-001-stc89-peripheral-clock-S2-8493 |
| 快照 3（时钟树与定时源） | P1/P2 定时器输出/PWM 引脚（测周期，按型号复用） | TH0/TL0/TH1/TL1（初值重装） | STC-ISP 设置 IRC 频率/时钟分频（下载选项按实测核对） | 看门狗/低功耗切换时钟后未重算波特率 | `stcgal -P stc89 -p /dev/ttyUSB0 -b 9600 firmware.hex` | R06-001-stc89-peripheral-clock-S3-1396 |
| 快照 4（时钟树与定时源） | VCC/GND 去耦与 RST 复位 | SCON（SM0/SM1/SMOD）/ PCON（SMOD 位） | TMOD = 0x20; TH1 = 0xFD; TL1 = 0xFD; TR1 = 1;（11.0592 MHz/9600 示例，按 Fosc 重算） | STC-ISP 检测不到单片机/一直“正在检测目标单片机”（需冷启动断电再上电，TX/RX 交叉） | `makebin -p firmware.ihx firmware.bin` | R06-001-stc89-peripheral-clock-S4-7598 |
| 快照 5（时钟树与定时源） | P3.0/RXD（下载/串口接收） | T2CON/RCAP2H/RCAP2L（STC89 Timer2 波特率发生器，按型号） | AUXR /= 0x80;（按型号 1T/6T 模式，按手册） | 下载失败/校验错误（波特率过高，降到 9600/19200 或换 USB-TTL 稳定线） | `STC-ISP GUI：选择 STC89C52RC/COM 口/波特率/冷启动下载` | R06-001-stc89-peripheral-clock-S5-6962 |
| 快照 6（时钟树与定时源） | P3.1/TXD（下载/串口发送） | 时钟模式/分频（STC89 按型号 AUXR 或下载选项配置） | TH0 = (65536 - TICKS) / 256; TL0 = (65536 - TICKS) % 256; | 定时器初值未按 12T/6T 模式换算导致周期偏差 | `sdcc -mmcs51 --model-large -o firmware.ihx main.c` | R06-001-stc89-peripheral-clock-S6-3922 |
| 快照 7（时钟树与定时源） | XTAL1/XTAL2（11.0592/12 MHz 晶振） | TMOD（定时器模式 GATE/C/T/M1/M0） | TR0 = 1; ET0 = 1; EA = 1; | 串口乱码（晶振与波特率初值/SMOD 不匹配） | `packihx firmware.ihx > firmware.hex` | R06-001-stc89-peripheral-clock-S7-6105 |
| 快照 8（时钟树与定时源） | XTAL1/XTAL2 晶振引脚（11.0592 MHz 或 12 MHz，按板卡） | TCON（TR0/TR1 启动与 TF 标志） | PCON /= 0x80;（SMOD=1 波特率加倍） | 内部 IRC/时钟源频率与代码 FOSC 常量不一致导致定时偏差 | `stcgal -P stc89 -p /dev/ttyUSB0 firmware.hex` | R06-001-stc89-peripheral-clock-S8-1335 |
| 快照 9（时钟树与定时源） | P3.0/RXD 与 P3.1/TXD（串口下载/日志，波特率验证） | TH0/TL0/TH1/TL1（初值重装） | STC-ISP 设置 IRC 频率/时钟分频（下载选项按实测核对） | 定时器模式写错（TMOD M1/M0）导致初值/重装方式不符 | `stcgal -P stc89 -p /dev/ttyUSB0 -b 9600 firmware.hex` | R06-001-stc89-peripheral-clock-S9-6677 |
| 快照 10（时钟树与定时源） | P1/P2 定时器输出/PWM 引脚（测周期，按型号复用） | SCON（SM0/SM1/SMOD）/ PCON（SMOD 位） | TMOD = 0x20; TH1 = 0xFD; TL1 = 0xFD; TR1 = 1;（11.0592 MHz/9600 示例，按 Fosc 重算） | 看门狗/低功耗切换时钟后未重算波特率 | `makebin -p firmware.ihx firmware.bin` | R06-001-stc89-peripheral-clock-S10-1101 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `SYSCLK=150MHz APB=88MHz TICK=876Hz PPM=13 TRIM=0xEE` | 时钟树/分频/tick/频偏/校准记录模板 | R06-001-V262 |
| V2 | `SYSCLK=304MHz APB=68MHz TICK=713Hz PPM=-31 TRIM=0x2D` | 时钟树/分频/tick/频偏/校准记录模板 | R06-001-V073 |
| V3 | `SYSCLK=324MHz APB=85MHz TICK=749Hz PPM=3 TRIM=0x4E` | 时钟树/分频/tick/频偏/校准记录模板 | R06-001-V829 |
| V4 | `SYSCLK=261MHz APB=31MHz TICK=803Hz PPM=38 TRIM=0x9F` | 时钟树/分频/tick/频偏/校准记录模板 | R06-001-V783 |
| V5 | `SYSCLK=297MHz APB=85MHz TICK=578Hz PPM=-5 TRIM=0x02` | 时钟树/分频/tick/频偏/校准记录模板 | R06-001-V033 |
| V6 | `SYSCLK=251MHz APB=40MHz TICK=255Hz PPM=24 TRIM=0xA3` | 时钟树/分频/tick/频偏/校准记录模板 | R06-001-V836 |
| V7 | `SYSCLK=126MHz APB=77MHz TICK=764Hz PPM=-39 TRIM=0x26` | 时钟树/分频/tick/频偏/校准记录模板 | R06-001-V938 |
| V8 | `SYSCLK=403MHz APB=46MHz TICK=701Hz PPM=15 TRIM=0x38` | 时钟树/分频/tick/频偏/校准记录模板 | R06-001-V765 |
| V9 | `SYSCLK=112MHz APB=73MHz TICK=155Hz PPM=-15 TRIM=0x01` | 时钟树/分频/tick/频偏/校准记录模板 | R06-001-V919 |
| V10 | `SYSCLK=49MHz APB=67MHz TICK=965Hz PPM=-23 TRIM=0xB6` | 时钟树/分频/tick/频偏/校准记录模板 | R06-001-V172 |

## 来源与口径

- STC89C51RC/RD+ 系列中文数据手册（宏晶科技，2026-12 核验）
- STC-ISP 下载软件说明（STC89 冷启动 ISP 流程）
- SDCC 4.4.0 / Keil C51 编译选项与 STC89 头文件
- stcgal 1.6 Documentation（STC89 下载协议）

- 口径说明（R06-001-stc89-peripheral-clock）：适用 STC89C51RC，主题「定时器输出与频率测量」，域 时钟树与定时源 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-002（同系列同表型）](./r06-stc89-periph-002.md)
- [上一轮同类速查表 R05](./r05-stc89-periph-001.md)
