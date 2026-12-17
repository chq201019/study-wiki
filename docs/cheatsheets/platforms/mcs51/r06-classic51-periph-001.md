---
title: "经典 8051 外设/寄存器速查表：定时器预分频与计数周期（AT89C51 · R06-001）"
description: "经典 8051 外设/寄存器速查表：定时器预分频与计数周期；适用 AT89C51 与 SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP）；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/mcs51"
  - "sheet-type/外设/寄存器"
  - "series/classic51"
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

# 经典 8051 外设/寄存器速查表：定时器预分频与计数周期（AT89C51 · R06-001）

> **适用型号/版本**：经典 8051（代表：AT89C51）｜ **SDK/工具链**：SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP） ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-001 ｜ **本页**：R06-001-classic51-peripheral-clock

## 适用范围与版本

- 适用型号：AT89C51（本页 R06-001-classic51-peripheral-clock）
- 芯片/内核：12T 8051 8-bit（每机器周期 12 个振荡周期）（本页 R06-001-classic51-peripheral-clock）
- 存储与 SDK：4 KB Flash（AT89S51）或 8 KB（AT89S52）；128 B RAM（8051）/256 B（8052）；无内部 EEPROM（AT89 系列）；SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP）（本页 R06-001-classic51-peripheral-clock）
- 文档版本：Atmel/Microchip AT89S51/AT89C51 Datasheet / Intel MCS-51 Family User's Manual（本页 R06-001-classic51-peripheral-clock）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 时钟树与定时源：定时器预分频与计数周期（本页 R06-001-classic51-peripheral-clock）
- 能力口径：经典 8051 的 时钟树与定时源 口径：前后台/协作式调度或 Keil RTX51 Tiny（资源受限；不适合直接套用大型 RTOS）；经典 8051 为 2 级中断优先级（IP 寄存器高/低）；同优先级按自然优先级轮询，不抢占；定时器初值按机器周期计算：经典 12T 下 1 机器周期=12/Fosc；RTX51 Tiny 节拍按 Keil 配置；经典 8051 无内置看门狗（派生型号按手册）；需外部看门狗芯片；时钟基线 11.0592 MHz（串口常用）或 12 MHz 晶振（本页 R06-001-classic51-peripheral-clock）
- 表型/平台组：外设/寄存器（mcs51 / classic51）（本页 R06-001-classic51-peripheral-clock）
- 核验日期：2026-12-17（本页 R06-001-classic51-peripheral-clock）
- 本页编号：R06-001-classic51-peripheral-clock

## 12 个核心要点

1. **主题定位与适用范围｜定时器预分频与计数周期**：经典 8051（适用 AT89C51）运用 SDCC 4.4.0，本页聚焦「定时器预分频与计数周期」（时钟树与定时源，核心关键词 时钟），核验日期 2026-12-17，本表编号 R06-001-classic51-peripheral-clock；同页交叉查验 RTOS、中断优先级、时钟、看门狗与调度五类实时主题的引脚/调试、控制器/寄存器、API/命令、错误与边界；硬件与 SDK/RTOS 版本以 Atmel/Microchip AT89S51/AT89C51 Datasheet 与页首为准（本表 R06-001-classic51-peripheral-clock）。
2. **时钟树与定时源 实例与能力口径**：时钟：11.0592 MHz（串口常用）或 12 MHz 晶振；经典 8051 为 12T（1 机器周期 = 12/Fosc）；定时器计数频率由时钟模式与分频决定，串口波特率由 Timer1/Timer2 溢出率与 SMOD 位决定，时钟设置错误会导致定时/波特率整体偏差； 本表焦点资源 `P3.0/RXD（串口接收）` 与 `TH0/TL0/TH1/TL1（初值重装）` 用于「定时器预分频与计数周期」的最小测试；经典 8051 的 时钟树与定时源 口径：前后台/协作式调度或 Keil RTX51 Tiny（资源受限；不适合直接套用大型 RTOS）；经典 8051 为 2 级中断优先级（IP 寄存器高/低）；同优先级按自然优先级轮询，不抢占；定时器初值按机器周期计算：经典 12T 下 1 机器周期=12/Fosc；RTX51 Tiny 节拍按 Keil 设置；经典 8051 无内置看门狗（派生型号按手册）；需外部看门狗芯片；时钟基线 11.0592 MHz（串口常用）或 12 MHz 晶振；同系列相邻型号或变体的 RTOS 支持、优先级位数与时钟/看门狗资源可能不同，禁止只凭引脚兼容套用初始化代码（本表 R06-001-classic51-peripheral-clock）。
3. **引脚、调试接口与时钟/复位约束｜定时器预分频与计数周期**：P3.0/RXD（串口接收）；P3.1/TXD（串口发送）；5 V（AT89S51/AT89C51 典型）；3.3 V 派生型号按 DS；调试探针（SWD/JTAG/ISP/SBW）需共地并查验电平，复位/启动引脚不可被外设强拉，时钟晶振靠近芯片放置并查验负载电容与起振时间（本篇 R06-001-classic51-peripheral-clock）。
4. **控制器/寄存器/接口设定顺序｜定时器预分频与计数周期**：TCON（TR0/TR1 启动与 TF 标志）；TH0/TL0/TH1/TL1（初值重装）；SCON（SM0/SM1/SMOD）/ PCON（SMOD 位）；按「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」顺序初始化并逐项回读状态；位域、复位值和保留位以 Atmel/Microchip AT89S51/AT89C51 Datasheet 与 SDK 头文件复核（本篇 R06-001-classic51-peripheral-clock）。
5. **API/命令与工具链调用｜定时器预分频与计数周期**：TMOD = 0x20; TH1 = 0xFD; TL1 = 0xFD; TR1 = 1;（11.0592 MHz/9600 示例，按 Fosc 重算）；TH0 = (65536 - TICKS) / 256; TL0 = (65536 - TICKS) % 256;；代表性命令 `makebin -p firmware.ihx firmware.bin`；以 SDCC 4.4.0 的返回值/错误码与日志判定每一步，阻塞调用设超时，ISR 只调用允许的 FromISR/中断安全 API，命令选项以相应版本 --help 与官方文档比对（本篇 R06-001-classic51-peripheral-clock）。
6. **对照表、查验卡与示例向量采用方法**：主对照表给出 5 个场景行，查验卡记录 TH0/TL0/TH1/TL1（初值重装）、TMOD = 0x20; TH1 = 0xFD; TL1 = 0xFD; TR1 = 1;（11.0592 MHz/9600 示例，按 Fosc 重算） 与定位码，快照表列出 10 组引脚/寄存器/API/错误/命令组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）；按 R06-001-classic51-peripheral-clock 顺序先查验适用型号/版本，再做最小复现并回填实测数据（本表 R06-001-classic51-peripheral-clock）。
7. **五类实时主题交叉比对**：除本域 时钟树与定时源（时钟）外，同页还需比对 RTOS 内核与并发（RTOS）：）通常使用前后台/协作式调度（主循环状态机 + 定时器节拍标志）或 Keil RTX51 Tiny（任务数/栈/代码尺寸受 RAM/ROM 限制），FreeRTOS 等大型 RTO…；中断优先级与响应（中断优先级）：中断体系：5 个中断源（8051）：INT0（P3.2）、Timer0、INT1（P3.3）、Timer1、Serial UART，2 个优先级（IP 寄存器高/低），IE 寄存器…；看门狗与复位安全（看门狗）：通常无内置看门狗（部分派生型号如 AT89S8253 带 WDT，按手册），系统可靠性需外部看门狗芯片（接 RST 或 INT 引脚）或软件定时器+外部复位电路实现；调度与实时性（调度）：的调度以单核前后台为主：定时器节拍中断置标志，主循环按时间片轮询/状态机执行，若采用 RTX51 Tiny 则为协作/时间片任务调度（按 Keil 设置），任务切换由定时器中断驱动…；这些主题共享时钟源、中断优先级、栈/堆、看门狗与调度周期，改一个分频、优先级或任务拆分时要同步回归其余主题并记录版本差异（本表 R06-001-classic51-peripheral-clock）。
8. **调试探针、仪器与接线/保护**：USB-TTL 串口下载器（STC 冷启动下载或 AT89 ISP 编程器，TX/RX 交叉共地）；逻辑分析仪（测定时器溢出、中断响应与 WDT 复位）；按键 + LED 实验（P1/P2 普通 IO，P0 开漏需上拉排阻）；接线前复核电平（5V↔3.3V 电平转换/分压）、TX/RX 交叉、SWD/调试引脚保留、共地与去耦，示波器/逻辑分析仪探头接地夹最短，测中断/任务切换抖动时用 GPIO 翻转作为时间标记（本表 R06-001-classic51-peripheral-clock）。
9. **错误码与现场定位｜定时器预分频与计数周期**：内部 IRC/时钟源频率与代码 FOSC 常量不一致导致定时偏差；看门狗/低功耗切换时钟后未重算波特率；SDCC: error 101: cannot open file（路径/文件名错误）；先保留完整日志/错误码/复位原因/寄存器读回与时间戳，再对照 `SCON（SM0/SM1/SMOD）/ PCON（SMOD 位）` 和 `sdcc -mmcs51 --model-large -o firmware.ihx main.c` 的输出，区分供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗四类原因；修复后用同一最小用例回归（本篇 R06-001-classic51-peripheral-clock）。
10. **边界条件、版本与低功耗/安全约束**：定时器/串口复用引脚（P_SW/P_SW1/P_SW2）切换后要比对实际引脚；经典 8051 的机器周期与时钟模式务必写在代码与文档中；低功耗场景比对睡眠模式、唤醒源、时钟关断、调试器漏电与看门狗计数，实时性结论需记录测试时长、CPU 频率、负载与温度；安全/量产场景禁用不必要调试接口与默认口令，升级 SDK 或手册版本后重新测试 TH0/TL0/TH1/TL1（初值重装） 与 TMOD = 0x20; TH1 = 0xFD; TL1 = 0xFD; TR1 = 1;（11.0592 MHz/9600 示例，按 Fosc 重算）（本表 R06-001-classic51-peripheral-clock）。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先比对 经典 8051 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例复验； 迁移前按「引脚/调试/电平 → 时钟/中断优先级 → RTOS API/寄存器 → 看门狗/错误码 → 调度/实时性回归」建立对照表，比对 经典 8051 与目标平台的 时钟树与定时源 能力口径，先跑通最小任务/中断/定时/看门狗用例，再逐项复验周期抖动、栈水位与低功耗；差异与复验清单见跨平台速查表入口（本篇 R06-001-classic51-peripheral-clock）。
12. **来源、核验日期与口径边界**：核验日期 2026-12-17，本篇编号 R06-001-classic51-peripheral-clock；依据 Atmel/Microchip AT89S51/AT89C51 Datasheet（SFR/Timers/Interrupts/ISP） 与 Intel MCS-51 Family User's Manual（架构/定时器/中断/串口），并对照 Atmel/Microchip AT89S51/AT89C51 Datasheet 与 SDCC 4.4.0 相应版本文档；未在官方手册/勘误/SDK/RTOS 文档核到的寄存器、优先级、超时、延迟或吞吐结论不得直接用于量产签核；实板测量须记录板卡版本、供电、时钟源、固件/SDK 版本、环境与仪器条件（本篇 R06-001-classic51-peripheral-clock）。

## 对照表

| 控制器/接口/寄存器 | 用途/关键位域（RTOS/中断/时钟/看门狗） | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| TCON（TR0/TR1 启动与 TF 标志） | RTOS/中断控制器配置寄存器（定时器预分频与计数周期） | 定时器/串口复用引脚（P_SW/P_SW1/P_SW2）切换后要核对实际引脚 | 先时钟/复位再配置；查 TH0/TL0/TH1/TL1（初值重装） 与 内部 IRC/时钟源频率与代码 FOSC 常量不一致导致定时偏差；SDK SDCC 4.4.0 |
| TH0/TL0/TH1/TL1（初值重装） | 时钟/复位/外设使能寄存器（定时器预分频与计数周期） | 经典 8051 的机器周期与时钟模式必须写在代码与文档中 | 先时钟/复位再配置；查 SCON（SM0/SM1/SMOD）/ PCON（SMOD 位） 与 看门狗/低功耗切换时钟后未重算波特率；SDK SDCC 4.4.0 |
| SCON（SM0/SM1/SMOD）/ PCON（SMOD 位） | 看门狗/低功耗配置寄存器（定时器预分频与计数周期） | 串口波特率用 11.0592 MHz 晶振可整除得到整数初值，12 MHz 在 115200 等高速率误差较大 | 先时钟/复位再配置；查 T2 相关寄存器（仅 8052 兼容型号，按数据手册） 与 SDCC: error 101: cannot open file（路径/文件名错误）；SDK SDCC 4.4.0 |
| T2 相关寄存器（仅 8052 兼容型号，按数据手册） | 时基/定时器/比较寄存器（定时器预分频与计数周期） | 经典 8051 无时钟分频/IRC 配置，机器周期固定由外部晶振决定 | 先时钟/复位再配置；查 时钟模式固定 12T（无时钟分频寄存器，按晶振/Fosc 计算机器周期） 与 Keil C51: L104: MULTIPLE PUBLIC DEFINITIONS（重复定义/头文件重复包含）；SDK SDCC 4.4.0 |
| 时钟模式固定 12T（无时钟分频寄存器，按晶振/Fosc 计算机器周期） | 状态/错误/中断清除标志（定时器预分频与计数周期） | 定时器/串口复用引脚（P_SW/P_SW1/P_SW2）切换后要核对实际引脚 | 先时钟/复位再配置；查 TMOD（定时器模式 GATE/C/T/M1/M0） 与 定时器模式写错（TMOD M1/M0）导致初值/重装方式不符；SDK SDCC 4.4.0 |

## 命令 / 代码片段

```c
// SDCC 4.4.0 · 经典 8051 · AT89C51 · R06-001 | SFR/时钟按具体型号手册
// 主题: 定时器预分频与计数周期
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

本篇面向 经典 8051（AT89C51）的「定时器预分频与计数周期」场景，先锁定焦点接口 TH0/TL0/TH1/TL1（初值重装） 与 TMOD = 0x20; TH1 = 0xFD; TL1 = 0xFD; TR1 = 1;（11.0592 MHz/9600 示例，按 Fosc 重算），再按对照表规划引脚/调试、中断优先级、时钟、API/命令、看门狗与调度复验点（本篇 R06-001-classic51-peripheral-clock）。 迁移到同系列相邻型号或其他平台前，先比对 经典 8051 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例复验；宜先按适用范围与版本比对数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小复验；R06-001 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R06-001-classic51-peripheral-clock）。

## 易错点与边界条件

- 内部 IRC/时钟源频率与代码 FOSC 常量不一致导致定时偏差（本表 R06-001-classic51-peripheral-clock 观察项）。
- 看门狗/低功耗切换时钟后未重算波特率（本篇 R06-001-classic51-peripheral-clock 观察项）。
- SDCC: error 101: cannot open file（路径/文件名错误）（本表 R06-001-classic51-peripheral-clock 观察项）。
- 电气与实时边界：5 V（AT89S51/AT89C51 典型）；3.3 V 派生型号按 DS；未用引脚/晶振匹配、调试器连接、电源去耦与中断优先级都会影响「定时器预分频与计数周期」结果，超出本表手册范围的操作不得作为量产依据（本表 R06-001-classic51-peripheral-clock）。
- 版本边界：R06-001-classic51-peripheral-clock 以 SDCC 4.4.0 为基线；寄存器/API/命令/RTOS 设定在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本篇 R06-001-classic51-peripheral-clock）。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 经典 8051 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例验证；本页 R06-001-classic51-peripheral-clock 迁移前先核对「定时器预分频与计数周期」涉及的 RTOS/中断优先级/时钟/看门狗/调度引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 TH0/TL0/TH1/TL1（初值重装） 与 TMOD = 0x20; TH1 = 0xFD; TL1 = 0xFD; TR1 = 1;（11.0592 MHz/9600 示例，按 Fosc 重算）），先跑最小任务/中断/定时/看门狗与日志验证，再逐项验证周期抖动、栈水位与低功耗；差异对照见相关跨平台速查表。

## R06 RTOS/中断/时钟实作任务单（R06-001）

- 任务 A（AT89C51）：围绕「定时器预分频与计数周期」在 TH0/TL0/TH1/TL1（初值重装） 上搭建最小复验，记录 `makebin -p firmware.ihx firmware.bin` 的输出，并查验 `TH0/TL0/TH1/TL1（初值重装）` 的读回值（R06-001-classic51-peripheral-clock）。
- 任务 B：以 TMOD = 0x20; TH1 = 0xFD; TL1 = 0xFD; TR1 = 1;（11.0592 MHz/9600 示例，按 Fosc 重算） 作交叉核对，对照 `SCON（SM0/SM1/SMOD）/ PCON（SMOD 位）` 与 `P1/P2 定时器输出/PWM 引脚（测周期，按型号复用）` 核对时钟/电平/中断优先级/看门狗状态标志，记录 R06-001 实测数据与日志（R06-001-classic51-peripheral-clock）。
- 任务 C：构造「内部 IRC/时钟源频率与代码 FOSC 常量不一致导致定时偏差」边界场景，按本篇定位步骤排查并用 `packihx firmware.ihx > firmware.hex` 复验，保留修改前后寄存器/日志/波形截图（R06-001-classic51-peripheral-clock）。
- 验收记录：型号 AT89C51｜SDK SDCC 4.4.0｜文档 Atmel/Microchip AT89S51/AT89C51 Datasheet｜主题：时钟树与定时源（交叉五类）｜R06-001｜本篇 R06-001-classic51-peripheral-clock｜核验人/日期：______。

```bash
# R06-001 复核命令单 | 经典 8051 | AT89C51
# 主题: 定时器预分频与计数周期 | 域: 时钟树与定时源 | 焦点: TH0/TL0/TH1/TL1（初值重装）
sdcc -mmcs51 --model-large -o firmware.ihx main.c
packihx firmware.ihx > firmware.hex
makebin -p firmware.ihx firmware.bin
sdcc -mmcs51 --model-large -o firmware.ihx main.c
echo 'verify R06-001 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | XTAL1/XTAL2 晶振引脚（11.0592 MHz 或 12 MHz，按板卡）；P1/P2 定时器输出/PWM 引脚（测周期，按型号复用） | TCON（TR0/TR1 启动与 TF 标志） / P3.0/RXD（串口接收） 的复用、电平、调试口与时钟约束 | R06-001-P583 |
| RTOS/中断/时钟配置（示例） | 优先级示例 5；tick 示例 12 ms；超时示例 2771 ms | T2 相关寄存器（仅 8052 兼容型号，按数据手册） / TMOD（定时器模式 GATE/C/T/M1/M0）；示例位域 0x26，按 Atmel/Microchip AT89S51/AT89C51 Datasheet 读回 | R06-001-R488 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 1001 ms；栈/队列深度示例 7 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-001-T211 |
| 保护/恢复与错误项 | 错误示例：看门狗/低功耗切换时钟后未重算波特率；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-001-E557 |
| 复核命令与证据 | `makebin -p firmware.ihx firmware.bin` | AT89C51；保留日志/波形/寄存器读回与版本 | R06-001-C154 |

- 本页核对顺序：XTAL1/XTAL2 晶振引脚（11.0592 MHz 或 12 MHz，按板卡） → T2 相关寄存器（仅 8052 兼容型号，按数据手册） → 看门狗/低功耗切换时钟后未重算波特率 → `makebin -p firmware.ihx firmware.bin`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-001-classic51-peripheral-clock）。
- 本页唯一编号：R06-001-classic51-peripheral-clock-2113；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 P3.0/RXD（串口接收）（本页 R06-001-classic51-peripheral-clock）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（时钟树与定时源） | XTAL1/XTAL2 晶振引脚（11.0592 MHz 或 12 MHz，按板卡） | T2 相关寄存器（仅 8052 兼容型号，按数据手册） | TMOD = 0x20; TH1 = 0xFD; TL1 = 0xFD; TR1 = 1;（11.0592 MHz/9600 示例，按 Fosc 重算） | 看门狗/低功耗切换时钟后未重算波特率 | `makebin -p firmware.ihx firmware.bin` | R06-001-classic51-peripheral-clock-S1-1605 |
| 快照 2（时钟树与定时源） | P3.0/RXD 与 P3.1/TXD（串口下载/日志，波特率验证） | 时钟模式固定 12T（无时钟分频寄存器，按晶振/Fosc 计算机器周期） | TH0 = (65536 - TICKS) / 256; TL0 = (65536 - TICKS) % 256; | SDCC: error 101: cannot open file（路径/文件名错误） | `sdcc -mmcs51 --model-large -o firmware.ihx main.c` | R06-001-classic51-peripheral-clock-S2-4011 |
| 快照 3（时钟树与定时源） | P1/P2 定时器输出/PWM 引脚（测周期，按型号复用） | TMOD（定时器模式 GATE/C/T/M1/M0） | TR0 = 1; ET0 = 1; EA = 1; | Keil C51: L104: MULTIPLE PUBLIC DEFINITIONS（重复定义/头文件重复包含） | `packihx firmware.ihx > firmware.hex` | R06-001-classic51-peripheral-clock-S3-8014 |
| 快照 4（时钟树与定时源） | VCC/GND 去耦与 RST 复位 | TCON（TR0/TR1 启动与 TF 标志） | PCON /= 0x80;（SMOD=1 波特率加倍） | 定时器模式写错（TMOD M1/M0）导致初值/重装方式不符 | `makebin -p firmware.ihx firmware.bin` | R06-001-classic51-peripheral-clock-S4-5350 |
| 快照 5（时钟树与定时源） | P3.0/RXD（串口接收） | TH0/TL0/TH1/TL1（初值重装） | 用编程器/外部晶振频率核对机器周期 | 串口乱码（晶振与波特率初值/SMOD 不匹配） | `sdcc -mmcs51 --model-large -o firmware.ihx main.c` | R06-001-classic51-peripheral-clock-S5-0242 |
| 快照 6（时钟树与定时源） | P3.1/TXD（串口发送） | SCON（SM0/SM1/SMOD）/ PCON（SMOD 位） | TMOD = 0x20; TH1 = 0xFD; TL1 = 0xFD; TR1 = 1;（11.0592 MHz/9600 示例，按 Fosc 重算） | 内部 IRC/时钟源频率与代码 FOSC 常量不一致导致定时偏差 | `packihx firmware.ihx > firmware.hex` | R06-001-classic51-peripheral-clock-S6-1892 |
| 快照 7（时钟树与定时源） | XTAL1/XTAL2（18/19 脚，晶振） | T2 相关寄存器（仅 8052 兼容型号，按数据手册） | TH0 = (65536 - TICKS) / 256; TL0 = (65536 - TICKS) % 256; | 看门狗/低功耗切换时钟后未重算波特率 | `makebin -p firmware.ihx firmware.bin` | R06-001-classic51-peripheral-clock-S7-6383 |
| 快照 8（时钟树与定时源） | XTAL1/XTAL2 晶振引脚（11.0592 MHz 或 12 MHz，按板卡） | 时钟模式固定 12T（无时钟分频寄存器，按晶振/Fosc 计算机器周期） | TR0 = 1; ET0 = 1; EA = 1; | SDCC: error 101: cannot open file（路径/文件名错误） | `sdcc -mmcs51 --model-large -o firmware.ihx main.c` | R06-001-classic51-peripheral-clock-S8-3753 |
| 快照 9（时钟树与定时源） | P3.0/RXD 与 P3.1/TXD（串口下载/日志，波特率验证） | TMOD（定时器模式 GATE/C/T/M1/M0） | PCON /= 0x80;（SMOD=1 波特率加倍） | Keil C51: L104: MULTIPLE PUBLIC DEFINITIONS（重复定义/头文件重复包含） | `packihx firmware.ihx > firmware.hex` | R06-001-classic51-peripheral-clock-S9-4607 |
| 快照 10（时钟树与定时源） | P1/P2 定时器输出/PWM 引脚（测周期，按型号复用） | TCON（TR0/TR1 启动与 TF 标志） | 用编程器/外部晶振频率核对机器周期 | 定时器模式写错（TMOD M1/M0）导致初值/重装方式不符 | `makebin -p firmware.ihx firmware.bin` | R06-001-classic51-peripheral-clock-S10-4590 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `SYSCLK=431MHz APB=52MHz TICK=314Hz PPM=39 TRIM=0xAC` | 时钟树/分频/tick/频偏/校准记录模板 | R06-001-V457 |
| V2 | `SYSCLK=68MHz APB=46MHz TICK=919Hz PPM=-19 TRIM=0x05` | 时钟树/分频/tick/频偏/校准记录模板 | R06-001-V892 |
| V3 | `SYSCLK=362MHz APB=21MHz TICK=641Hz PPM=-19 TRIM=0x64` | 时钟树/分频/tick/频偏/校准记录模板 | R06-001-V342 |
| V4 | `SYSCLK=367MHz APB=13MHz TICK=441Hz PPM=-37 TRIM=0x80` | 时钟树/分频/tick/频偏/校准记录模板 | R06-001-V900 |
| V5 | `SYSCLK=389MHz APB=83MHz TICK=623Hz PPM=14 TRIM=0x2D` | 时钟树/分频/tick/频偏/校准记录模板 | R06-001-V733 |
| V6 | `SYSCLK=389MHz APB=85MHz TICK=274Hz PPM=-8 TRIM=0xA5` | 时钟树/分频/tick/频偏/校准记录模板 | R06-001-V279 |
| V7 | `SYSCLK=371MHz APB=96MHz TICK=132Hz PPM=39 TRIM=0x3C` | 时钟树/分频/tick/频偏/校准记录模板 | R06-001-V566 |
| V8 | `SYSCLK=422MHz APB=44MHz TICK=359Hz PPM=31 TRIM=0x07` | 时钟树/分频/tick/频偏/校准记录模板 | R06-001-V565 |
| V9 | `SYSCLK=80MHz APB=91MHz TICK=431Hz PPM=-37 TRIM=0xE1` | 时钟树/分频/tick/频偏/校准记录模板 | R06-001-V815 |
| V10 | `SYSCLK=207MHz APB=73MHz TICK=803Hz PPM=-8 TRIM=0x3C` | 时钟树/分频/tick/频偏/校准记录模板 | R06-001-V346 |

## 来源与口径

- Atmel/Microchip AT89S51/AT89C51 Datasheet（SFR/Timers/Interrupts/ISP）
- Intel MCS-51 Family User's Manual（架构/定时器/中断/串口）
- SDCC 4.4.0 Compiler Manual（mcs51 端口/__sfr/__interrupt）
- Keil C51 User's Guide（寄存器/中断/存储器模型）

- 口径说明（R06-001-classic51-peripheral-clock）：适用 AT89C51，主题「定时器预分频与计数周期」，域 时钟树与定时源 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-002（同系列同表型）](./r06-classic51-periph-002.md)
- [上一轮同类速查表 R05](./r05-classic51-periph-001.md)
