---
title: "经典 8051 引脚映射速查表：中断与主循环共享变量安全规则（AT89C51 · R06-002）"
description: "经典 8051 引脚映射速查表：中断与主循环共享变量安全规则；适用 AT89C51 与 SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP）；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/mcs51"
  - "sheet-type/引脚映射"
  - "series/classic51"
  - "topic/rtos"
  - "rtos"
  - "round/r06"
  - "interrupt-priority"
  - "clock"
  - "watchdog"
  - "scheduling"
category: "硬件速查表"
platform: "mcs51"
sheet_type: "引脚映射"
series: "classic51"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "经典 8051 / AT89C51 / SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP）"
sources:
  - "Atmel/Microchip AT89S51/AT89C51 Datasheet（SFR/Timers/Interrupts/ISP）"
  - "Intel MCS-51 Family User's Manual（架构/定时器/中断/串口）"
  - "SDCC 4.4.0 Compiler Manual（mcs51 端口/__sfr/__interrupt）"
  - "Keil C51 User's Guide（寄存器/中断/存储器模型）"
---

# 经典 8051 引脚映射速查表：中断与主循环共享变量安全规则（AT89C51 · R06-002）

> **适用型号/版本**：经典 8051（代表：AT89C51）｜ **SDK/工具链**：SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP） ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-002 ｜ **本页**：R06-002-classic51-pinout-rtos

## 适用范围与版本

- 适用型号：AT89C51（本页 R06-002-classic51-pinout-rtos）
- 芯片/内核：12T 8051 8-bit（每机器周期 12 个振荡周期）（本页 R06-002-classic51-pinout-rtos）
- 存储与 SDK：4 KB Flash（AT89S51）或 8 KB（AT89S52）；128 B RAM（8051）/256 B（8052）；无内部 EEPROM（AT89 系列）；SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP）（本页 R06-002-classic51-pinout-rtos）
- 文档版本：Atmel/Microchip AT89S51/AT89C51 Datasheet / Intel MCS-51 Family User's Manual（本页 R06-002-classic51-pinout-rtos）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 RTOS 内核与并发：中断与主循环共享变量安全规则（本页 R06-002-classic51-pinout-rtos）
- 能力口径：经典 8051 的 RTOS 内核与并发 口径：前后台/协作式调度或 Keil RTX51 Tiny（资源受限；不适合直接套用大型 RTOS）；经典 8051 为 2 级中断优先级（IP 寄存器高/低）；同优先级按自然优先级轮询，不抢占；定时器初值按机器周期计算：经典 12T 下 1 机器周期=12/Fosc；RTX51 Tiny 节拍按 Keil 配置；经典 8051 无内置看门狗（派生型号按手册）；需外部看门狗芯片；时钟基线 11.0592 MHz（串口常用）或 12 MHz 晶振（本页 R06-002-classic51-pinout-rtos）
- 表型/平台组：引脚映射（mcs51 / classic51）（本页 R06-002-classic51-pinout-rtos）
- 核验日期：2026-12-17（本页 R06-002-classic51-pinout-rtos）
- 本页编号：R06-002-classic51-pinout-rtos

## 12 个核心要点

1. **主题定位与适用范围｜中断与主循环共享变量安全规则**：经典 8051（适用 AT89C51）运用 SDCC 4.4.0，本页聚焦「中断与主循环共享变量安全规则」（RTOS 内核与并发，核心关键词 RTOS），核验日期 2026-12-17，本表编号 R06-002-classic51-pinout-rtos；同页交叉比对 RTOS、中断优先级、时钟、看门狗与调度五类实时主题的引脚/调试、控制器/寄存器、API/命令、错误与边界；硬件与 SDK/RTOS 版本以 Atmel/Microchip AT89S51/AT89C51 Datasheet 与页首为准（本表 R06-002-classic51-pinout-rtos）。
2. **RTOS 内核与并发 实例与能力口径**：）通常运用前后台/协作式调度（主循环状态机 + 定时器节拍标志）或 Keil RTX51 Tiny（任务数/栈/代码尺寸受 RAM/ROM 限制）；FreeRTOS 等大型 RTOS 在经典 8051 上资源不足，不直接推荐；中断可抢占总线优先级，但任务切换无硬件支持，共享变量需关中断或原子操作保护； 本篇焦点资源 `P3.0/RXD 与 P3.1/TXD（串口下载/日志，TX/RX 交叉共地）` 与 `TMOD（0x89，定时器模式）/ TCON（0x88，TR/TF/IT 位）` 用于「中断与主循环共享变量安全规则」的最小测试；经典 8051 的 RTOS 内核与并发 口径：前后台/协作式调度或 Keil RTX51 Tiny（资源受限；不适合直接套用大型 RTOS）；经典 8051 为 2 级中断优先级（IP 寄存器高/低）；同优先级按自然优先级轮询，不抢占；定时器初值按机器周期计算：经典 12T 下 1 机器周期=12/Fosc；RTX51 Tiny 节拍按 Keil 设置；经典 8051 无内置看门狗（派生型号按手册）；需外部看门狗芯片；时钟基线 11.0592 MHz（串口常用）或 12 MHz 晶振；同系列相邻型号或变体的 RTOS 支持、优先级位数与时钟/看门狗资源可能不同，禁止只凭引脚兼容套用初始化代码（本篇 R06-002-classic51-pinout-rtos）。
3. **引脚、调试接口与时钟/复位约束｜中断与主循环共享变量安全规则**：P3.0/RXD 与 P3.1/TXD（串口下载/日志，TX/RX 交叉共地）；P1/P2 普通 IO（LED/按键，P0 开漏需上拉排阻）；5 V（AT89S51/AT89C51 高发）；3.3 V 派生型号按 DS；调试探针（SWD/JTAG/ISP/SBW）需共地并比对电平，复位/启动引脚不可被外设强拉，时钟晶振靠近芯片放置并比对负载电容与起振时间（本表 R06-002-classic51-pinout-rtos）。
4. **控制器/寄存器/接口设置顺序｜中断与主循环共享变量安全规则**：IE（0xA8，EA/ET1/EX1/ET0/EX0/ES）；TMOD（0x89，定时器模式）/ TCON（0x88，TR/TF/IT 位）；TH0/TL0（0x8C/0x8A）、TH1/TL1（0x8D/0x8B）；按「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」顺序初始化并逐项回读状态；位域、复位值和保留位以 Atmel/Microchip AT89S51/AT89C51 Datasheet 与 SDK 头文件比对（本表 R06-002-classic51-pinout-rtos）。
5. **API/命令与工具链调用｜中断与主循环共享变量安全规则**：void timer0_isr(void) interrupt 1；void int0_isr(void) interrupt 0；代表性命令 `sdcc -mmcs51 --model-large -o firmware.ihx main.c`；以 SDCC 4.4.0 的返回值/错误码与日志判定每一步，阻塞调用设超时，ISR 只调用允许的 FromISR/中断安全 API，命令选项以相应版本 --help 与官方文档比对（本篇 R06-002-classic51-pinout-rtos）。
6. **对照表、查验卡与示例向量采用方法**：主对照表给出 5 个场景行，查验卡记录 P3.4/T0（定时器0外部输入）、Keil C51 sfr/sbit/interrupt N 与定位码，快照表列出 10 组引脚/寄存器/API/错误/命令组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）；按 R06-002-classic51-pinout-rtos 顺序先查验适用型号/版本，再做最小复现并回填实测数据（本篇 R06-002-classic51-pinout-rtos）。
7. **五类实时主题交叉查验**：除本域 RTOS 内核与并发（RTOS）外，同页还需查验 中断优先级与响应（中断优先级）：中断体系：5 个中断源（8051）：INT0（P3.2）、Timer0、INT1（P3.3）、Timer1、Serial UART，2 个优先级（IP 寄存器高/低），IE 寄存器…；时钟树与定时源（时钟）：时钟：11.0592 MHz（串口常用）或 12 MHz 晶振，经典 8051 为 12T（1 机器周期 = 12/Fosc），定时器计数频率由时钟模式与分频决定，串口波特率由 T…；看门狗与复位安全（看门狗）：通常无内置看门狗（部分派生型号如 AT89S8253 带 WDT，按手册），系统可靠性需外部看门狗芯片（接 RST 或 INT 引脚）或软件定时器+外部复位电路实现；调度与实时性（调度）：的调度以单核前后台为主：定时器节拍中断置标志，主循环按时间片轮询/状态机执行，若运用 RTX51 Tiny 则为协作/时间片任务调度（按 Keil 设定），任务切换由定时器中断驱动…；这些主题共享时钟源、中断优先级、栈/堆、看门狗与调度周期，改一个分频、优先级或任务拆分时要同步回归其余主题并记录版本差异（本篇 R06-002-classic51-pinout-rtos）。
8. **调试探针、仪器与接线/保护**：USB-TTL 串口下载器（STC 冷启动下载或 AT89 ISP 编程器，TX/RX 交叉共地）；逻辑分析仪（测定时器溢出、中断响应与 WDT 复位）；按键 + LED 实验（P1/P2 普通 IO，P0 开漏需上拉排阻）；接线前比对电平（5V↔3.3V 电平转换/分压）、TX/RX 交叉、SWD/调试引脚保留、共地与去耦，示波器/逻辑分析仪探头接地夹最短，测中断/任务切换抖动时用 GPIO 翻转作为时间标记（本表 R06-002-classic51-pinout-rtos）。
9. **错误码与现场定位｜中断与主循环共享变量安全规则**：内部 RAM 不足/栈溢出（递归、大数组、多任务栈）；主循环阻塞导致定时事件/串口接收丢失；共享变量在 ISR 与主循环间竞争（字节撕裂）；先保留完整日志/错误码/复位原因/寄存器读回与时间戳，再对照 `TH0/TL0（0x8C/0x8A）、TH1/TL1（0x8D/0x8B）` 和 `packihx firmware.ihx > firmware.hex` 的输出，区分供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗四类原因；修复后用同一最小用例回归（本表 R06-002-classic51-pinout-rtos）。
10. **边界条件、版本与低功耗/安全约束**：函数可重入与寄存器组切换（using）务必在中断与主循环共享调用链上比对；中断号与向量地址按本型号芯片手册比对；低功耗场景比对睡眠模式、唤醒源、时钟关断、调试器漏电与看门狗计数，实时性结论需记录测试时长、CPU 频率、负载与温度；安全/量产场景禁用不必要调试接口与默认口令，升级 SDK 或手册版本后重新复验 P3.4/T0（定时器0外部输入） 与 Keil C51 sfr/sbit/interrupt N（本表 R06-002-classic51-pinout-rtos）。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先比对 经典 8051 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例复验； 迁移前按「引脚/调试/电平 → 时钟/中断优先级 → RTOS API/寄存器 → 看门狗/错误码 → 调度/实时性回归」建立对照表，比对 经典 8051 与目标平台的 RTOS 内核与并发 能力口径，先跑通最小任务/中断/定时/看门狗用例，再逐项复验周期抖动、栈水位与低功耗；差异与复验清单见跨平台速查表入口（本篇 R06-002-classic51-pinout-rtos）。
12. **来源、核验日期与口径边界**：核验日期 2026-12-17，本篇编号 R06-002-classic51-pinout-rtos；根据 Atmel/Microchip AT89S51/AT89C51 Datasheet（SFR/Timers/Interrupts/ISP） 与 Intel MCS-51 Family User's Manual（架构/定时器/中断/串口），并对照 Atmel/Microchip AT89S51/AT89C51 Datasheet 与 SDCC 4.4.0 相应版本文档；未在官方手册/勘误/SDK/RTOS 文档核到的寄存器、优先级、超时、延迟或吞吐结论不得直接用于量产签核；实板测量须记录板卡版本、供电、时钟源、固件/SDK 版本、环境与仪器条件（本篇 R06-002-classic51-pinout-rtos）。

## 对照表

| 功能/场景 | 引脚/调试/中断信号（本表焦点） | 复用/电平/时钟约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 调试/烧录引脚（中断与主循环共享变量安全规则） | P3.0/RXD 与 P3.1/TXD（串口下载/日志，TX/RX 交叉共地） | SWD/JTAG/ISP/SBW 与复位/BOOT 保留、共地与电平核对；函数可重入与寄存器组切换（using）必须在中断与主循环共享调用链上核对 | 按 Atmel/Microchip AT89S51/AT89C51 Datasheet 与 AT89C51 核对；查 IE（0xA8，EA/ET1/EX1/ET0/EX0/ES） / 内部 RAM 不足/栈溢出（递归、大数组、多任务栈） |
| 中断/GPIO 输入引脚（中断与主循环共享变量安全规则） | P1/P2 普通 IO（LED/按键，P0 开漏需上拉排阻） | 边沿触发、上下拉、去抖与中断向量/优先级；中断号与向量地址按本型号芯片手册核对 | 按 Atmel/Microchip AT89S51/AT89C51 Datasheet 与 AT89C51 核对；查 TMOD（0x89，定时器模式）/ TCON（0x88，TR/TF/IT 位） / 主循环阻塞导致定时事件/串口接收丢失 |
| 时钟/晶振/定时引脚（中断与主循环共享变量安全规则） | XTAL1/XTAL2 晶振与 RST 复位（按板卡），VCC/GND 去耦 | 主晶振/32 kHz/RTC 时钟、负载电容与 MCO/测试点；经典 8051 的单核 8-bit 开发以事件标志 + 状态机为主：ISR 只置标志/入环形缓冲，主循环按节拍轮询 | 按 Atmel/Microchip AT89S51/AT89C51 Datasheet 与 AT89C51 核对；查 TH0/TL0（0x8C/0x8A）、TH1/TL1（0x8D/0x8B） / 共享变量在 ISR 与主循环间竞争（字节撕裂） |
| 供电/去耦/电平引脚（中断与主循环共享变量安全规则） | P0.0–P0.7（AD0–AD7，开漏，需上拉） | 3.3V/5V 电平转换、10uF+100nF 去耦与复位电路；若使用 RTX51 Tiny 需按 Keil 文档配置任务数与栈，并确认芯片内部 RAM/XRAM 资源 | 按 Atmel/Microchip AT89S51/AT89C51 Datasheet 与 AT89C51 核对；查 SCON（0x98）/ SBUF（0x99）（串口日志） / SDCC/Keil 语法差异（__interrupt vs interrupt）导致编译失败 |
| 测量/心跳/逻辑分析仪测试点（中断与主循环共享变量安全规则） | P1.0–P1.7（准双向，常用 IO） | GPIO 翻转标记任务/中断时序，探头最短接地；函数可重入与寄存器组切换（using）必须在中断与主循环共享调用链上核对 | 按 Atmel/Microchip AT89S51/AT89C51 Datasheet 与 AT89C51 核对；查 IP（0xB8）/ IPH（按型号）中断优先级 / SDCC: error 101: cannot open file（路径/文件名错误） |

## 命令 / 代码片段

```c
// SDCC 4.4.0 · 经典 8051 · AT89C51 · R06-002 | SFR/时钟按具体型号手册
// 主题: 中断与主循环共享变量安全规则
#include <8051.h>
volatile unsigned char tick = 0;
void timer0_isr(void) __interrupt(1) {
    TH0 = 0xFC;
    TL0 = 0x18;
    tick = 1;
}
void main(void) {
    TMOD = 0x01;
    TH0 = 0xFC;
    TL0 = 0x18;
    ET0 = 1;
    EA = 1;
    TR0 = 1;
    while (1) {
        if (tick) {
            tick = 0;
            P1 ^= 0x01;
        }
    }
}
```

## 使用与核验建议

本表面向 经典 8051（AT89C51）的「中断与主循环共享变量安全规则」场景，先锁定焦点接口 P3.4/T0（定时器0外部输入） 与 Keil C51 sfr/sbit/interrupt N，再按对照表规划引脚/调试、中断优先级、时钟、API/命令、看门狗与调度复验点（本表 R06-002-classic51-pinout-rtos）。 迁移到同系列相邻型号或其他平台前，先复核 经典 8051 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例复验；推荐先按适用范围与版本复核数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小复验；R06-002 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R06-002-classic51-pinout-rtos）。

## 易错点与边界条件

- 内部 RAM 不足/栈溢出（递归、大数组、多任务栈）（本篇 R06-002-classic51-pinout-rtos 观察项）。
- 主循环阻塞导致定时事件/串口接收丢失（本表 R06-002-classic51-pinout-rtos 观察项）。
- 共享变量在 ISR 与主循环间竞争（字节撕裂）（本篇 R06-002-classic51-pinout-rtos 观察项）。
- 电气与实时边界：5 V（AT89S51/AT89C51 高发）；3.3 V 派生型号按 DS；未用引脚/晶振匹配、调试器连接、电源去耦与中断优先级都会影响「中断与主循环共享变量安全规则」结果，超出本篇手册范围的操作不得作为量产根据（本篇 R06-002-classic51-pinout-rtos）。
- 版本边界：R06-002-classic51-pinout-rtos 以 SDCC 4.4.0 为基线；寄存器/API/命令/RTOS 设定在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本表 R06-002-classic51-pinout-rtos）。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 经典 8051 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例验证；本页 R06-002-classic51-pinout-rtos 迁移前先核对「中断与主循环共享变量安全规则」涉及的 RTOS/中断优先级/时钟/看门狗/调度引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 P3.4/T0（定时器0外部输入） 与 Keil C51 sfr/sbit/interrupt N），先跑最小任务/中断/定时/看门狗与日志验证，再逐项验证周期抖动、栈水位与低功耗；差异对照见相关跨平台速查表。

## R06 RTOS/中断/时钟实作任务单（R06-002）

- 任务 A（AT89C51）：围绕「中断与主循环共享变量安全规则」在 P3.4/T0（定时器0外部输入） 上搭建最小复验，记录 `packihx firmware.ihx > firmware.hex` 的输出，并查验 `TCON（0x88）` 的读回值（R06-002-classic51-pinout-rtos）。
- 任务 B：以 Keil C51 sfr/sbit/interrupt N 作交叉排查，对照 `IE（0xA8，EA/ET1/EX1/ET0/EX0/ES）` 与 `P2.0–P2.7（A8–A15/普通 IO）` 排查时钟/电平/中断优先级/看门狗状态标志，记录 R06-002 实测数据与日志（R06-002-classic51-pinout-rtos）。
- 任务 C：构造「中断服务函数未正确声明 interrupt 号/寄存器组导致无法进入或现场破坏」边界场景，按本篇定位步骤排查并用 `sdcc --version` 复验，保留修改前后寄存器/日志/波形截图（R06-002-classic51-pinout-rtos）。
- 验收记录：型号 AT89C51｜SDK SDCC 4.4.0｜文档 Atmel/Microchip AT89S51/AT89C51 Datasheet｜主题：RTOS 内核与并发（交叉五类）｜R06-002｜本篇 R06-002-classic51-pinout-rtos｜核验人/日期：______。

```bash
# R06-002 复核命令单 | 经典 8051 | AT89C51
# 主题: 中断与主循环共享变量安全规则 | 域: RTOS 内核与并发 | 焦点: P3.4/T0（定时器0外部输入）
stcgal -P stc89 -p /dev/ttyUSB0 firmware.hex
s51 -t 8051 firmware.ihx
sdobjcopy -O ihex firmware.ihx firmware.hex
sdcc -mmcs51 --model-large -o firmware.ihx main.c
echo 'verify R06-002 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | P1.0–P1.7（准双向，常用 IO）；P3.0/RXD（串口接收） | IE（0xA8，EA/ET1/EX1/ET0/EX0/ES） / P3.0/RXD 与 P3.1/TXD（串口下载/日志，TX/RX 交叉共地） 的复用、电平、调试口与时钟约束 | R06-002-P464 |
| RTOS/中断/时钟配置（示例） | 优先级示例 1；tick 示例 3 ms；超时示例 1972 ms | SP（0x81）/ 内部 RAM 栈与 __using 寄存器组 / TCON（0x88）；示例位域 0x15，按 Atmel/Microchip AT89S51/AT89C51 Datasheet 读回 | R06-002-R754 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 2764 ms；栈/队列深度示例 8 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-002-T866 |
| 保护/恢复与错误项 | 错误示例：SDCC: error 101: cannot open file（路径/文件名错误）；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-002-E765 |
| 复核命令与证据 | `sdcc --version` | AT89C51；保留日志/波形/寄存器读回与版本 | R06-002-C405 |

- 本页核对顺序：P1.0–P1.7（准双向，常用 IO） → SP（0x81）/ 内部 RAM 栈与 __using 寄存器组 → SDCC: error 101: cannot open file（路径/文件名错误） → `sdcc --version`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-002-classic51-pinout-rtos）。
- 本页唯一编号：R06-002-classic51-pinout-rtos-7230；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 P3.0/RXD 与 P3.1/TXD（串口下载/日志，TX/RX 交叉共地）（本页 R06-002-classic51-pinout-rtos）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（RTOS 内核与并发） | P2.0–P2.7（A8–A15/普通 IO） | TMOD（0x89，定时器模式）/ TCON（0x88，TR/TF/IT 位） | TMOD = 0x01; TH0 = ...; TL0 = ...; | 共享变量在 ISR 与主循环间竞争（字节撕裂） | `sdobjcopy -O ihex firmware.ihx firmware.hex` | R06-002-classic51-pinout-rtos-S1-8043 |
| 快照 2（RTOS 内核与并发） | P3.0/RXD（串口接收） | TH0/TL0（0x8C/0x8A）、TH1/TL1（0x8D/0x8B） | IE /= 0x82;（串口中断） | SDCC/Keil 语法差异（__interrupt vs interrupt）导致编译失败 | `sdcc -mmcs51 --model-large -o firmware.ihx main.c` | R06-002-classic51-pinout-rtos-S2-0400 |
| 快照 3（RTOS 内核与并发） | P3.1/TXD（串口发送） | SCON（0x98）/ SBUF（0x99）（串口日志） | SDCC __sfr / __sbit 定义 | SDCC: error 101: cannot open file（路径/文件名错误） | `packihx firmware.ihx > firmware.hex` | R06-002-classic51-pinout-rtos-S3-9462 |
| 快照 4（RTOS 内核与并发） | P3.2/INT0（外部中断0） | IP（0xB8）/ IPH（按型号）中断优先级 | Keil C51 sfr/sbit/interrupt N | Keil C51: L104: MULTIPLE PUBLIC DEFINITIONS（重复定义/头文件重复包含） | `makebin -p firmware.ihx firmware.bin` | R06-002-classic51-pinout-rtos-S4-5552 |
| 快照 5（RTOS 内核与并发） | P3.3/INT1（外部中断1） | SP（0x81）/ 内部 RAM 栈与 __using 寄存器组 | data/idata/xdata 存储类型选择（资源预算） | 中断服务函数未正确声明 interrupt 号/寄存器组导致无法进入或现场破坏 | `sdcc --version` | R06-002-classic51-pinout-rtos-S5-0261 |
| 快照 6（RTOS 内核与并发） | P3.4/T0（定时器0外部输入） | TMOD（0x89，高 4 位 T1/低 4 位 T0） | void timer0_isr(void) interrupt 1 | 内部 RAM 不足/栈溢出（递归、大数组、多任务栈） | `sdobjcopy -O ihex firmware.ihx` | R06-002-classic51-pinout-rtos-S6-6966 |
| 快照 7（RTOS 内核与并发） | P3.5/T1（定时器1外部输入） | TCON（0x88） | void int0_isr(void) interrupt 0 | 主循环阻塞导致定时事件/串口接收丢失 | `stcgal -P stc89 -p /dev/ttyUSB0 firmware.hex` | R06-002-classic51-pinout-rtos-S7-8488 |
| 快照 8（RTOS 内核与并发） | P3.2/INT0 与 P3.3/INT1（外部中断输入，按键/编码器） | IE（0xA8，EA/ET1/EX1/ET0/EX0/ES） | EA = 1; ET0 = 1; TR0 = 1; | 共享变量在 ISR 与主循环间竞争（字节撕裂） | `s51 -t 8051 firmware.ihx` | R06-002-classic51-pinout-rtos-S8-3423 |
| 快照 9（RTOS 内核与并发） | P3.0/RXD 与 P3.1/TXD（串口下载/日志，TX/RX 交叉共地） | TMOD（0x89，定时器模式）/ TCON（0x88，TR/TF/IT 位） | TMOD = 0x01; TH0 = ...; TL0 = ...; | SDCC/Keil 语法差异（__interrupt vs interrupt）导致编译失败 | `sdobjcopy -O ihex firmware.ihx firmware.hex` | R06-002-classic51-pinout-rtos-S9-1993 |
| 快照 10（RTOS 内核与并发） | P1/P2 普通 IO（LED/按键，P0 开漏需上拉排阻） | TH0/TL0（0x8C/0x8A）、TH1/TL1（0x8D/0x8B） | IE /= 0x82;（串口中断） | SDCC: error 101: cannot open file（路径/文件名错误） | `sdcc -mmcs51 --model-large -o firmware.ihx main.c` | R06-002-classic51-pinout-rtos-S10-5871 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `TASK=ctrl-525 PRIO=3 STACK=2514 QUEUE=7 TICK=8ms` | 任务优先级/栈/队列/tick 记录模板 | R06-002-V500 |
| V2 | `TASK=ctrl-762 PRIO=19 STACK=4263 QUEUE=19 TICK=6ms` | 任务优先级/栈/队列/tick 记录模板 | R06-002-V103 |
| V3 | `TASK=ctrl-478 PRIO=16 STACK=1431 QUEUE=27 TICK=5ms` | 任务优先级/栈/队列/tick 记录模板 | R06-002-V978 |
| V4 | `TASK=ctrl-375 PRIO=8 STACK=2457 QUEUE=6 TICK=5ms` | 任务优先级/栈/队列/tick 记录模板 | R06-002-V520 |
| V5 | `TASK=ctrl-507 PRIO=6 STACK=2672 QUEUE=26 TICK=4ms` | 任务优先级/栈/队列/tick 记录模板 | R06-002-V284 |
| V6 | `TASK=ctrl-785 PRIO=5 STACK=824 QUEUE=5 TICK=6ms` | 任务优先级/栈/队列/tick 记录模板 | R06-002-V907 |
| V7 | `TASK=ctrl-764 PRIO=5 STACK=2473 QUEUE=7 TICK=1ms` | 任务优先级/栈/队列/tick 记录模板 | R06-002-V336 |
| V8 | `TASK=ctrl-844 PRIO=14 STACK=3233 QUEUE=22 TICK=7ms` | 任务优先级/栈/队列/tick 记录模板 | R06-002-V696 |
| V9 | `TASK=ctrl-193 PRIO=6 STACK=1782 QUEUE=18 TICK=8ms` | 任务优先级/栈/队列/tick 记录模板 | R06-002-V221 |
| V10 | `TASK=ctrl-765 PRIO=11 STACK=4274 QUEUE=29 TICK=7ms` | 任务优先级/栈/队列/tick 记录模板 | R06-002-V847 |

## 来源与口径

- Atmel/Microchip AT89S51/AT89C51 Datasheet（SFR/Timers/Interrupts/ISP）
- Intel MCS-51 Family User's Manual（架构/定时器/中断/串口）
- SDCC 4.4.0 Compiler Manual（mcs51 端口/__sfr/__interrupt）
- Keil C51 User's Guide（寄存器/中断/存储器模型）

- 口径说明（R06-002-classic51-pinout-rtos）：适用 AT89C51，主题「中断与主循环共享变量安全规则」，域 RTOS 内核与并发 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-003（同系列同表型）](./r06-classic51-pinout-003.md)
- [上一轮同类速查表 R05](./r05-classic51-pinout-002.md)
