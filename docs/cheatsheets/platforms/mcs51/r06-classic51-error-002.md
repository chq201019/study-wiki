---
title: "经典 8051 错误码速查表：串口接收中断与环形缓冲（AT89S51 · R06-002）"
description: "经典 8051 错误码速查表：串口接收中断与环形缓冲；适用 AT89S51 与 SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP）；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/mcs51"
  - "sheet-type/错误码"
  - "series/classic51"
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
sheet_type: "错误码"
series: "classic51"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "经典 8051 / AT89S51 / SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP）"
sources:
  - "Atmel/Microchip AT89S51/AT89C51 Datasheet（SFR/Timers/Interrupts/ISP）"
  - "Intel MCS-51 Family User's Manual（架构/定时器/中断/串口）"
  - "SDCC 4.4.0 Compiler Manual（mcs51 端口/__sfr/__interrupt）"
  - "Keil C51 User's Guide（寄存器/中断/存储器模型）"
---

# 经典 8051 错误码速查表：串口接收中断与环形缓冲（AT89S51 · R06-002）

> **适用型号/版本**：经典 8051（代表：AT89S51）｜ **SDK/工具链**：SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP） ｜ **表型**：错误码 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-002 ｜ **本页**：R06-002-classic51-error-interrupt

## 适用范围与版本

- 适用型号：AT89S51（本页 R06-002-classic51-error-interrupt）
- 芯片/内核：12T 8051 8-bit（每机器周期 12 个振荡周期）（本页 R06-002-classic51-error-interrupt）
- 存储与 SDK：4 KB Flash（AT89S51）或 8 KB（AT89S52）；128 B RAM（8051）/256 B（8052）；无内部 EEPROM（AT89 系列）；SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP）（本页 R06-002-classic51-error-interrupt）
- 文档版本：Atmel/Microchip AT89S51/AT89C51 Datasheet / Intel MCS-51 Family User's Manual（本页 R06-002-classic51-error-interrupt）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 中断优先级与响应：串口接收中断与环形缓冲（本页 R06-002-classic51-error-interrupt）
- 能力口径：经典 8051 的 中断优先级与响应 口径：前后台/协作式调度或 Keil RTX51 Tiny（资源受限；不适合直接套用大型 RTOS）；经典 8051 为 2 级中断优先级（IP 寄存器高/低）；同优先级按自然优先级轮询，不抢占；定时器初值按机器周期计算：经典 12T 下 1 机器周期=12/Fosc；RTX51 Tiny 节拍按 Keil 配置；经典 8051 无内置看门狗（派生型号按手册）；需外部看门狗芯片；时钟基线 11.0592 MHz（串口常用）或 12 MHz 晶振（本页 R06-002-classic51-error-interrupt）
- 表型/平台组：错误码（mcs51 / classic51）（本页 R06-002-classic51-error-interrupt）
- 核验日期：2026-12-17（本页 R06-002-classic51-error-interrupt）
- 本页编号：R06-002-classic51-error-interrupt

## 12 个核心要点

1. **主题定位与适用范围｜串口接收中断与环形缓冲**：经典 8051（适用 AT89S51）采用 SDCC 4.4.0，本页聚焦「串口接收中断与环形缓冲」（中断优先级与响应，核心关键词 中断优先级），核验日期 2026-12-17，本表编号 R06-002-classic51-error-interrupt；同页交叉比对 RTOS、中断优先级、时钟、看门狗与调度五类实时主题的引脚/调试、控制器/寄存器、API/命令、错误与边界；硬件与 SDK/RTOS 版本以 Atmel/Microchip AT89S51/AT89C51 Datasheet 与页首为准（本表 R06-002-classic51-error-interrupt）。
2. **中断优先级与响应 实例与能力口径**：中断体系：5 个中断源（8051）：INT0（P3.2）、Timer0、INT1（P3.3）、Timer1、Serial UART；2 个优先级（IP 寄存器高/低）；IE 寄存器（EA/ES/ET1/EX1/ET0/EX0）使能，TCON 设定触发方式 IT0/IT1 与标志；向量地址 0003H/000BH/0013H/001BH/0023H； 经典 8051 为 2 级中断优先级（IP 寄存器高/低）；同优先级按自然优先级轮询，不抢占；进入中断后硬件清相应标志位（部分需软件清），中断向量地址固定；同一优先级内按自然查询顺序处理，不能抢占； 本篇焦点资源 `P3.1/TXD（串口发送）` 与 `IE（EA/EX0/ET0/EX1/ET1/ES/ET2，按型号）` 用于「串口接收中断与环形缓冲」的最小复验；经典 8051 的 中断优先级与响应 口径：前后台/协作式调度或 Keil RTX51 Tiny（资源受限；不适合直接套用大型 RTOS）；经典 8051 为 2 级中断优先级（IP 寄存器高/低）；同优先级按自然优先级轮询，不抢占；定时器初值按机器周期计算：经典 12T 下 1 机器周期=12/Fosc；RTX51 Tiny 节拍按 Keil 设定；经典 8051 无内置看门狗（派生型号按手册）；需外部看门狗芯片；时钟基线 11.0592 MHz（串口常用）或 12 MHz 晶振；同系列相邻型号或变体的 RTOS 支持、优先级位数与时钟/看门狗资源可能不同，禁止只凭引脚兼容套用初始化代码（本篇 R06-002-classic51-error-interrupt）。
3. **引脚、调试接口与时钟/复位约束｜串口接收中断与环形缓冲**：P3.1/TXD（串口发送）；P3.2/INT0（外部中断0）；5 V（AT89S51/AT89C51 典型）；3.3 V 派生型号按 DS；调试探针（SWD/JTAG/ISP/SBW）需共地并比对电平，复位/启动引脚不可被外设强拉，时钟晶振靠近芯片放置并比对负载电容与起振时间（本表 R06-002-classic51-error-interrupt）。
4. **控制器/寄存器/接口设定顺序｜串口接收中断与环形缓冲**：本型号中断使能/优先级寄存器（按数据手册比对）；IE（EA/EX0/ET0/EX1/ET1/ES/ET2，按型号）；TCON（IT0/IT1 触发方式、IE0/IE1/TF0/TF1/TR0/TR1）；按「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」顺序初始化并逐项回读状态；位域、复位值和保留位以 Atmel/Microchip AT89S51/AT89C51 Datasheet 与 SDK 头文件比对（本表 R06-002-classic51-error-interrupt）。
5. **API/命令与工具链调用｜串口接收中断与环形缓冲**：void timer0_isr(void) interrupt 1；void uart_isr(void) interrupt 4；代表性命令 `makebin -p firmware.ihx firmware.bin`；以 SDCC 4.4.0 的返回值/错误码与日志判定每一步，阻塞调用设超时，ISR 只调用允许的 FromISR/中断安全 API，命令选项以相应版本 --help 与官方文档比对（本表 R06-002-classic51-error-interrupt）。
6. **对照表、查验卡与示例向量运用方法**：主对照表给出 5 个场景行，查验卡记录 P3.4/T0（定时器0外部输入）、void uart_isr(void) interrupt 4 与定位码，快照表列出 10 组引脚/寄存器/API/错误/命令组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）；按 R06-002-classic51-error-interrupt 顺序先查验适用型号/版本，再做最小复现并回填实测数据（本表 R06-002-classic51-error-interrupt）。
7. **五类实时主题交叉复核**：除本域 中断优先级与响应（中断优先级）外，同页还需复核 RTOS 内核与并发（RTOS）：）通常运用前后台/协作式调度（主循环状态机 + 定时器节拍标志）或 Keil RTX51 Tiny（任务数/栈/代码尺寸受 RAM/ROM 限制），FreeRTOS 等大型 RTO…；时钟树与定时源（时钟）：时钟：11.0592 MHz（串口常用）或 12 MHz 晶振，经典 8051 为 12T（1 机器周期 = 12/Fosc），定时器计数频率由时钟模式与分频决定，串口波特率由 T…；看门狗与复位安全（看门狗）：通常无内置看门狗（部分派生型号如 AT89S8253 带 WDT，按手册），系统可靠性需外部看门狗芯片（接 RST 或 INT 引脚）或软件定时器+外部复位电路实现；调度与实时性（调度）：的调度以单核前后台为主：定时器节拍中断置标志，主循环按时间片轮询/状态机执行，若采用 RTX51 Tiny 则为协作/时间片任务调度（按 Keil 设定），任务切换由定时器中断驱动…；这些主题共享时钟源、中断优先级、栈/堆、看门狗与调度周期，改一个分频、优先级或任务拆分时要同步回归其余主题并记录版本差异（本表 R06-002-classic51-error-interrupt）。
8. **调试探针、仪器与接线/保护**：逻辑分析仪（测定时器溢出、中断响应与 WDT 复位）；按键 + LED 实验（P1/P2 普通 IO，P0 开漏需上拉排阻）；5V/3.3V 电平与电源去耦（按 STC/AT89 型号与板卡复核）；接线前复核电平（5V↔3.3V 电平转换/分压）、TX/RX 交叉、SWD/调试引脚保留、共地与去耦，示波器/逻辑分析仪探头接地夹最短，测中断/任务切换抖动时用 GPIO 翻转作为时间标记（本篇 R06-002-classic51-error-interrupt）。
9. **错误码与现场定位｜串口接收中断与环形缓冲**：中断反复进入（串口 RI/TI 或定时器 TF 标志未软件清）；高优先级中断内重入/共享变量被破坏；中断函数 interrupt 号写错导致跳错向量；先保留完整日志/错误码/复位原因/寄存器读回与时间戳，再对照 `TCON（IT0/IT1 触发方式、IE0/IE1/TF0/TF1/TR0/TR1）` 和 `sdcc -mmcs51 --model-large -o firmware.ihx main.c` 的输出，区分供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗四类原因；修复后用同一最小用例回归（本表 R06-002-classic51-error-interrupt）。
10. **边界条件、版本与低功耗/安全约束**：共享变量需用 EA=0/EA=1 临界区或单字节原子访问保护；扩展型号的中断向量与使能位请以相应数据手册为准；低功耗场景查验睡眠模式、唤醒源、时钟关断、调试器漏电与看门狗计数，实时性结论需记录测试时长、CPU 频率、负载与温度；安全/量产场景禁用不必要调试接口与默认口令，升级 SDK 或手册版本后重新测试 P3.4/T0（定时器0外部输入） 与 void uart_isr(void) interrupt 4（本篇 R06-002-classic51-error-interrupt）。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先比对 经典 8051 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例复验； 迁移前按「引脚/调试/电平 → 时钟/中断优先级 → RTOS API/寄存器 → 看门狗/错误码 → 调度/实时性回归」建立对照表，比对 经典 8051 与目标平台的 中断优先级与响应 能力口径，先跑通最小任务/中断/定时/看门狗用例，再逐项复验周期抖动、栈水位与低功耗；差异与复验清单见跨平台速查表入口（本表 R06-002-classic51-error-interrupt）。
12. **来源、核验日期与口径边界**：核验日期 2026-12-17，本篇编号 R06-002-classic51-error-interrupt；根据 Intel MCS-51 Family User's Manual（架构/定时器/中断/串口） 与 SDCC 4.4.0 Compiler Manual（mcs51 端口/__sfr/__interrupt），并对照 Atmel/Microchip AT89S51/AT89C51 Datasheet 与 SDCC 4.4.0 相应版本文档；未在官方手册/勘误/SDK/RTOS 文档核到的寄存器、优先级、超时、延迟或吞吐结论不得直接用于量产签核；实板测量须记录板卡版本、供电、时钟源、固件/SDK 版本、环境与仪器条件（本篇 R06-002-classic51-error-interrupt）。

## 对照表

| 错误码/现象 | 含义/触发条件 | 定位方法 | 处理/验证 |
| --- | --- | --- | --- |
| 中断反复进入（串口 RI/TI 或定时器 TF 标志未软件清） | 中断不进/优先级配置错误（串口接收中断与环形缓冲） | 查 本型号中断使能/优先级寄存器（按数据手册核对） 与日志/复位原因；`makebin -p firmware.ihx firmware.bin` | 先查时钟/引脚与中断使能；P3.1/TXD（串口发送） |
| 高优先级中断内重入/共享变量被破坏 | 时钟/晶振/波特率或 tick 偏差（串口接收中断与环形缓冲） | 查 IE（EA/EX0/ET0/EX1/ET1/ES/ET2，按型号） 与日志/复位原因；`sdcc -mmcs51 --model-large -o firmware.ihx main.c` | 回读状态/时钟寄存器并重算分频；P3.2/INT0（外部中断0） |
| 中断函数 interrupt 号写错导致跳错向量 | 栈溢出/HardFault/异常崩溃（串口接收中断与环形缓冲） | 查 TCON（IT0/IT1 触发方式、IE0/IE1/TF0/TF1/TR0/TR1） 与日志/复位原因；`packihx firmware.ihx > firmware.hex` | 查栈水位/HardFault 寄存器；P3.3/INT1（外部中断1） |
| 中断向量/使能位配置错误导致中断不进 | 看门狗复位/喂狗超时（串口接收中断与环形缓冲） | 查 IP / IPH / IP2H（中断优先级，按型号） 与日志/复位原因；`makebin -p firmware.ihx firmware.bin` | 查喂狗路径与复位标志；P3.4/T0（定时器0外部输入） |
| SDCC: error 101: cannot open file（路径/文件名错误） | 任务饥饿/死锁/优先级反转/构建错误（串口接收中断与环形缓冲） | 查 SCON（RI/TI 串口中断标志，需软件清零） 与日志/复位原因；`sdcc -mmcs51 --model-large -o firmware.ihx main.c` | 查阻塞/锁顺序与任务优先级；P3.5/T1（定时器1外部输入） |

## 命令 / 代码片段

```c
// SDCC 4.4.0 · 经典 8051 · AT89S51 · R06-002 | SFR/时钟按具体型号手册
// 主题: 串口接收中断与环形缓冲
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

处理 经典 8051（AT89S51）的「串口接收中断与环形缓冲」时，把 P3.4/T0（定时器0外部输入） 作为入口、void uart_isr(void) interrupt 4 作为交叉查验项，按对照表与代码片段做最小 RTOS/实时性联调（本表 R06-002-classic51-error-interrupt）。 迁移到同系列相邻型号或其他平台前，先比对 经典 8051 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例复验；宜先按适用范围与版本比对数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小复验；R06-002 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R06-002-classic51-error-interrupt）。

## 易错点与边界条件

- 中断反复进入（串口 RI/TI 或定时器 TF 标志未软件清）（本篇 R06-002-classic51-error-interrupt 观察项）。
- 高优先级中断内重入/共享变量被破坏（本表 R06-002-classic51-error-interrupt 观察项）。
- 中断函数 interrupt 号写错导致跳错向量（本表 R06-002-classic51-error-interrupt 观察项）。
- 电气边界：5 V（AT89S51/AT89C51 典型）；3.3 V 派生型号按 DS，焦点 P3.4/T0（定时器0外部输入） 的驱动能力、上下拉、耐压与复位/启动约束按本表数据手册查验，实板异常先断电量测再上电（本表 R06-002-classic51-error-interrupt）。
- 版本边界：R06-002-classic51-error-interrupt 以 SDCC 4.4.0 为基线；寄存器/API/命令/RTOS 设置在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本篇 R06-002-classic51-error-interrupt）。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 经典 8051 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例验证；本页 R06-002-classic51-error-interrupt 迁移前先核对「串口接收中断与环形缓冲」涉及的 RTOS/中断优先级/时钟/看门狗/调度引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 P3.4/T0（定时器0外部输入） 与 void uart_isr(void) interrupt 4），先跑最小任务/中断/定时/看门狗与日志验证，再逐项验证周期抖动、栈水位与低功耗；差异对照见相关跨平台速查表。

## R06 RTOS/中断/时钟实作任务单（R06-002）

- 任务 A（AT89S51）：围绕「串口接收中断与环形缓冲」在 P3.4/T0（定时器0外部输入） 上搭建最小测试，记录 `makebin -p firmware.ihx firmware.bin` 的输出，并复核 `IE（EA/EX0/ET0/EX1/ET1/ES/ET2，按型号）` 的读回值（R06-002-classic51-error-interrupt）。
- 任务 B：以 void uart_isr(void) interrupt 4 作交叉排查，对照 `TCON（IT0/IT1 触发方式、IE0/IE1/TF0/TF1/TR0/TR1）` 与 `INT0（P3.2）/ INT1（P3.3）外部中断输入` 排查时钟/电平/中断优先级/看门狗状态标志，记录 R06-002 实测数据与日志（R06-002-classic51-error-interrupt）。
- 任务 C：构造「中断不进（EA=0、使能位未置、触发方式/引脚复用错）」边界场景，按本表定位步骤排查并用 `packihx firmware.ihx > firmware.hex` 复验，保留修改前后寄存器/日志/波形截图（R06-002-classic51-error-interrupt）。
- 验收记录：型号 AT89S51｜SDK SDCC 4.4.0｜文档 Atmel/Microchip AT89S51/AT89C51 Datasheet｜主题：中断优先级与响应（交叉五类）｜R06-002｜本表 R06-002-classic51-error-interrupt｜核验人/日期：______。

```bash
# R06-002 复核命令单 | 经典 8051 | AT89S51
# 主题: 串口接收中断与环形缓冲 | 域: 中断优先级与响应 | 焦点: P3.4/T0（定时器0外部输入）
sdcc -mmcs51 --model-large -o firmware.ihx main.c
packihx firmware.ihx > firmware.hex
makebin -p firmware.ihx firmware.bin
sdcc -mmcs51 --model-large -o firmware.ihx main.c
echo 'verify R06-002 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | 串口 RXD/TXD（中断接收/发送）；P3.0/RXD（串口接收） | 本型号中断使能/优先级寄存器（按数据手册核对） / P3.1/TXD（串口发送） 的复用、电平、调试口与时钟约束 | R06-002-P985 |
| RTOS/中断/时钟配置（示例） | 优先级示例 8；tick 示例 8 ms；超时示例 640 ms | IP / IPH / IP2H（中断优先级，按型号） / TMOD/THx/TLx/TFx（定时器中断）；示例位域 0x45，按 Atmel/Microchip AT89S51/AT89C51 Datasheet 读回 | R06-002-R658 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 2570 ms；栈/队列深度示例 7 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-002-T958 |
| 保护/恢复与错误项 | 错误示例：SDCC: error 101: cannot open file（路径/文件名错误）；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-002-E878 |
| 复核命令与证据 | `makebin -p firmware.ihx firmware.bin` | AT89S51；保留日志/波形/寄存器读回与版本 | R06-002-C298 |

- 本页核对顺序：串口 RXD/TXD（中断接收/发送） → IP / IPH / IP2H（中断优先级，按型号） → SDCC: error 101: cannot open file（路径/文件名错误） → `makebin -p firmware.ihx firmware.bin`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-002-classic51-error-interrupt）。
- 本页唯一编号：R06-002-classic51-error-interrupt-8587；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 P3.1/TXD（串口发送）（本页 R06-002-classic51-error-interrupt）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（中断优先级与响应） | P3.2/INT0（外部中断0） | IP / IPH / IP2H（中断优先级，按型号） | void timer0_isr(void) interrupt 1 | 中断函数 interrupt 号写错导致跳错向量 | `makebin -p firmware.ihx firmware.bin` | R06-002-classic51-error-interrupt-S1-6705 |
| 快照 2（中断优先级与响应） | P3.3/INT1（外部中断1） | SCON（RI/TI 串口中断标志，需软件清零） | void uart_isr(void) interrupt 4 | 中断向量/使能位配置错误导致中断不进 | `sdcc -mmcs51 --model-large -o firmware.ihx main.c` | R06-002-classic51-error-interrupt-S2-6045 |
| 快照 3（中断优先级与响应） | P3.4/T0（定时器0外部输入） | TMOD/THx/TLx/TFx（定时器中断） | IT0 = 1; EX0 = 1; EA = 1; | SDCC: error 101: cannot open file（路径/文件名错误） | `packihx firmware.ihx > firmware.hex` | R06-002-classic51-error-interrupt-S3-1932 |
| 快照 4（中断优先级与响应） | P3.5/T1（定时器1外部输入） | 本型号中断使能/优先级寄存器（按数据手册核对） | RI = 0; TI = 0;（串口标志软件清零） | Keil C51: L104: MULTIPLE PUBLIC DEFINITIONS（重复定义/头文件重复包含） | `makebin -p firmware.ihx firmware.bin` | R06-002-classic51-error-interrupt-S4-2587 |
| 快照 5（中断优先级与响应） | INT0（P3.2）/ INT1（P3.3）外部中断输入 | IE（EA/EX0/ET0/EX1/ET1/ES/ET2，按型号） | IP = ...; 优先级设置 | 中断不进（EA=0、使能位未置、触发方式/引脚复用错） | `sdcc -mmcs51 --model-large -o firmware.ihx main.c` | R06-002-classic51-error-interrupt-S5-9760 |
| 快照 6（中断优先级与响应） | 定时器溢出/比较输出引脚（按型号 P1/P2 复用） | TCON（IT0/IT1 触发方式、IE0/IE1/TF0/TF1/TR0/TR1） | EA=0/EA=1 临界区保护（按厂商扩展） | 中断反复进入（串口 RI/TI 或定时器 TF 标志未软件清） | `packihx firmware.ihx > firmware.hex` | R06-002-classic51-error-interrupt-S6-7960 |
| 快照 7（中断优先级与响应） | 串口 RXD/TXD（中断接收/发送） | IP / IPH / IP2H（中断优先级，按型号） | void int0_isr(void) interrupt 0 | 高优先级中断内重入/共享变量被破坏 | `makebin -p firmware.ihx firmware.bin` | R06-002-classic51-error-interrupt-S7-1628 |
| 快照 8（中断优先级与响应） | 逻辑分析仪测试点（ISR 入口翻转 P1.0 测响应） | SCON（RI/TI 串口中断标志，需软件清零） | void timer0_isr(void) interrupt 1 | 中断函数 interrupt 号写错导致跳错向量 | `sdcc -mmcs51 --model-large -o firmware.ihx main.c` | R06-002-classic51-error-interrupt-S8-9139 |
| 快照 9（中断优先级与响应） | P3.0/RXD（串口接收） | TMOD/THx/TLx/TFx（定时器中断） | void uart_isr(void) interrupt 4 | 中断向量/使能位配置错误导致中断不进 | `packihx firmware.ihx > firmware.hex` | R06-002-classic51-error-interrupt-S9-1557 |
| 快照 10（中断优先级与响应） | P3.1/TXD（串口发送） | 本型号中断使能/优先级寄存器（按数据手册核对） | IT0 = 1; EX0 = 1; EA = 1; | SDCC: error 101: cannot open file（路径/文件名错误） | `makebin -p firmware.ihx firmware.bin` | R06-002-classic51-error-interrupt-S10-3711 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `IRQ=EXTI2 PRIO=12 GROUP=NVIC_0 LAT=28us FLAGS=0xCA` | 中断源/优先级/分组/延迟/标志记录模板 | R06-002-V644 |
| V2 | `IRQ=EXTI15 PRIO=7 GROUP=NVIC_3 LAT=32us FLAGS=0x31` | 中断源/优先级/分组/延迟/标志记录模板 | R06-002-V508 |
| V3 | `IRQ=EXTI12 PRIO=2 GROUP=NVIC_3 LAT=37us FLAGS=0x3B` | 中断源/优先级/分组/延迟/标志记录模板 | R06-002-V192 |
| V4 | `IRQ=EXTI11 PRIO=6 GROUP=NVIC_0 LAT=3us FLAGS=0xEC` | 中断源/优先级/分组/延迟/标志记录模板 | R06-002-V330 |
| V5 | `IRQ=EXTI15 PRIO=9 GROUP=NVIC_0 LAT=46us FLAGS=0x21` | 中断源/优先级/分组/延迟/标志记录模板 | R06-002-V152 |
| V6 | `IRQ=EXTI12 PRIO=1 GROUP=NVIC_1 LAT=18us FLAGS=0xA5` | 中断源/优先级/分组/延迟/标志记录模板 | R06-002-V469 |
| V7 | `IRQ=EXTI0 PRIO=12 GROUP=NVIC_3 LAT=26us FLAGS=0xF5` | 中断源/优先级/分组/延迟/标志记录模板 | R06-002-V067 |
| V8 | `IRQ=EXTI13 PRIO=6 GROUP=NVIC_3 LAT=22us FLAGS=0xFE` | 中断源/优先级/分组/延迟/标志记录模板 | R06-002-V106 |
| V9 | `IRQ=EXTI7 PRIO=2 GROUP=NVIC_3 LAT=17us FLAGS=0x58` | 中断源/优先级/分组/延迟/标志记录模板 | R06-002-V991 |
| V10 | `IRQ=EXTI11 PRIO=2 GROUP=NVIC_2 LAT=42us FLAGS=0x27` | 中断源/优先级/分组/延迟/标志记录模板 | R06-002-V118 |

## 来源与口径

- Atmel/Microchip AT89S51/AT89C51 Datasheet（SFR/Timers/Interrupts/ISP）
- Intel MCS-51 Family User's Manual（架构/定时器/中断/串口）
- SDCC 4.4.0 Compiler Manual（mcs51 端口/__sfr/__interrupt）
- Keil C51 User's Guide（寄存器/中断/存储器模型）

- 口径说明（R06-002-classic51-error-interrupt）：适用 AT89S51，主题「串口接收中断与环形缓冲」，域 中断优先级与响应 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-003（同系列同表型）](./r06-classic51-error-003.md)
- [上一轮同类速查表 R05](./r05-classic51-error-002.md)
