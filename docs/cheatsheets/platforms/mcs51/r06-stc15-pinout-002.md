---
title: "STC15 引脚映射速查表：PLIC 与 CLIC 中断控制器（STC15W4K58S4 · R06-002）"
description: "STC15 引脚映射速查表：PLIC 与 CLIC 中断控制器；适用 STC15W4K58S4 与 STC-ISP v6.9x / SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6（STC15 协议）；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/mcs51"
  - "sheet-type/引脚映射"
  - "series/stc15"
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
sheet_type: "引脚映射"
series: "stc15"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STC15 / STC15W4K58S4 / STC-ISP v6.9x / SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6（STC15 协议）"
sources:
  - "STC15F2K60S2/STC15W4K 系列数据手册（宏晶科技，2026-12 核验）"
  - "STC-ISP v6.9x 下载说明与时钟/选项配置"
  - "STC15 定时器/PCA/PWM/ADC/串口章节"
  - "stcgal 1.6 Documentation（STC15 协议支持）"
---

# STC15 引脚映射速查表：PLIC 与 CLIC 中断控制器（STC15W4K58S4 · R06-002）

> **适用型号/版本**：STC15（代表：STC15W4K58S4）｜ **SDK/工具链**：STC-ISP v6.9x / SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6（STC15 协议） ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-002 ｜ **本页**：R06-002-stc15-pinout-interrupt

## 适用范围与版本

- 适用型号：STC15W4K58S4（本页 R06-002-stc15-pinout-interrupt）
- 芯片/内核：1T 增强型 8051（单时钟机器周期，比传统 12T 快约 12 倍）（本页 R06-002-stc15-pinout-interrupt）
- 存储与 SDK：STC15F2K60S2：2 KB SRAM + 60 KB Flash + 内部 EEPROM；STC15W4K58S4：4 KB SRAM + 58 KB Flash；STC-ISP v6.9x / SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6（STC15 协议）（本页 R06-002-stc15-pinout-interrupt）
- 文档版本：STC15F2K60S2/STC15W4K 系列数据手册（宏晶科技，2026-12 核验）（本页 R06-002-stc15-pinout-interrupt）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 中断优先级与响应：PLIC 与 CLIC 中断控制器（本页 R06-002-stc15-pinout-interrupt）
- 能力口径：STC15 的 中断优先级与响应 口径：前后台/协作式调度或 Keil RTX51 Tiny（资源受限；不适合直接套用大型 RTOS）；STC15 支持 4 级中断优先级（IP/IPH/扩展优先级寄存器，按具体型号手册配置），不同优先级可嵌套；定时器初值按机器周期计算：STC15 可选 1T/6T/12T（按手册与 AUXR 配置）；RTX51 Tiny 节拍按 Keil 配置；STC WDT_CONTR（EN_WDT/CLR_WDT/IDLE_WDT/预分频，写 1 清零喂狗，按 STC15 手册与下载选项）；时钟基线 内部高精度 RC 5–35 MHz（可选）或外部晶振，出厂默认 IRC（本页 R06-002-stc15-pinout-interrupt）
- 表型/平台组：引脚映射（mcs51 / stc15）（本页 R06-002-stc15-pinout-interrupt）
- 核验日期：2026-12-17（本页 R06-002-stc15-pinout-interrupt）
- 本页编号：R06-002-stc15-pinout-interrupt

## 12 个核心要点

1. **主题定位与适用范围｜PLIC 与 CLIC 中断控制器**：STC15（适用 STC15W4K58S4）采用 STC-ISP v6.9x，本页聚焦「PLIC 与 CLIC 中断控制器」（中断优先级与响应，核心关键词 中断优先级），核验日期 2026-12-17，本篇编号 R06-002-stc15-pinout-interrupt；同页交叉比对 RTOS、中断优先级、时钟、看门狗与调度五类实时主题的引脚/调试、控制器/寄存器、API/命令、错误与边界；硬件与 SDK/RTOS 版本以 STC15F2K60S2/STC15W4K 系列数据手册（宏晶科技，2026-12 核验） 与页首为准（本篇 R06-002-stc15-pinout-interrupt）。
2. **中断优先级与响应 实例与能力口径**：中断体系：STC15 支持 4 级中断优先级（IP/IPH/扩展优先级寄存器，具体位定义按 STC15 手册）；中断源涵盖 INT0–INT4、Timer0–Timer4、UART1–UART4、ADC、PCA、LVD、SPI 等；每个中断有独立使能/优先级位，向量地址在传统 8051 基础上扩展； STC15 支持 4 级中断优先级（IP/IPH/扩展优先级寄存器，按具体型号手册设置），不同优先级可嵌套；进入中断后硬件清相应标志位（部分需软件清），中断向量地址固定；同一优先级内按自然查询顺序处理，不能抢占； 本表焦点资源 `P3.0/RXD、P3.1/TXD（UART1 下载串口）` 与 `TCON（IT0/IT1 触发方式、IE0/IE1/TF0/TF1/TR0/TR1）` 用于「PLIC 与 CLIC 中断控制器」的最小复验；STC15 的 中断优先级与响应 口径：前后台/协作式调度或 Keil RTX51 Tiny（资源受限；不适合直接套用大型 RTOS）；STC15 支持 4 级中断优先级（IP/IPH/扩展优先级寄存器，按具体型号手册设置），不同优先级可嵌套；定时器初值按机器周期计算：STC15 可选 1T/6T/12T（按手册与 AUXR 设置）；RTX51 Tiny 节拍按 Keil 设置；STC WDT_CONTR（EN_WDT/CLR_WDT/IDLE_WDT/预分频，写 1 清零喂狗，按 STC15 手册与下载选项）；时钟基线 内部高精度 RC 5–35 MHz（可选）或外部晶振，出厂默认 IRC；同系列相邻型号或变体的 RTOS 支持、优先级位数与时钟/看门狗资源可能不同，禁止只凭引脚兼容套用初始化代码（本表 R06-002-stc15-pinout-interrupt）。
3. **引脚、调试接口与时钟/复位约束｜PLIC 与 CLIC 中断控制器**：P3.0/RXD、P3.1/TXD（UART1 下载串口）；P3.2/INT0、P3.3/INT1；5 V 或 3.3 V（按 STC15 子型号，如 STC15W4K 为 2.5–5.5 V）；调试探针（SWD/JTAG/ISP/SBW）需共地并比对电平，复位/启动引脚不可被外设强拉，时钟晶振靠近芯片放置并比对负载电容与起振时间（本表 R06-002-stc15-pinout-interrupt）。
4. **控制器/寄存器/接口设置顺序｜PLIC 与 CLIC 中断控制器**：IE（EA/EX0/ET0/EX1/ET1/ES/ET2，按型号）；TCON（IT0/IT1 触发方式、IE0/IE1/TF0/TF1/TR0/TR1）；IP / IPH / IP2H（中断优先级，按型号）；按「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」顺序初始化并逐项回读状态；位域、复位值和保留位以 STC15F2K60S2/STC15W4K 系列数据手册（宏晶科技，2026-12 核验） 与 SDK 头文件比对（本篇 R06-002-stc15-pinout-interrupt）。
5. **API/命令与工具链调用｜PLIC 与 CLIC 中断控制器**：EA=0/EA=1 临界区保护（按厂商扩展）；void int0_isr(void) interrupt 0；代表性命令 `sdcc -mmcs51 --model-large -o firmware.ihx main.c`；以 STC-ISP v6.9x 的返回值/错误码与日志判定每一步，阻塞调用设超时，ISR 只调用允许的 FromISR/中断安全 API，命令选项以相应版本 --help 与官方文档复核（本篇 R06-002-stc15-pinout-interrupt）。
6. **对照表、比对卡与示例向量采用方法**：主对照表给出 5 个场景行，比对卡记录 定时器溢出/比较输出引脚（按型号 P1/P2 复用）、中断不进（EA=0、使能位未置、触发方式/引脚复用错） 与定位码，快照表列出 10 组引脚/寄存器/API/错误/命令组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）；按 R06-002-stc15-pinout-interrupt 顺序先比对适用型号/版本，再做最小复现并回填实测数据（本表 R06-002-stc15-pinout-interrupt）。
7. **五类实时主题交叉查验**：除本域 中断优先级与响应（中断优先级）外，同页还需查验 RTOS 内核与并发（RTOS）：）通常使用前后台/协作式调度（主循环状态机 + 定时器节拍标志）或 Keil RTX51 Tiny（任务数/栈/代码尺寸受 RAM/ROM 限制），FreeRTOS 等大型 RTO…；时钟树与定时源（时钟）：时钟：内部高精度 RC 5–35 MHz（可选）或外部晶振，出厂默认 IRC，STC15 可选 1T/6T/12T 模式（按手册与 AUXR 设置），定时器计数频率由时钟模式与分频…；看门狗与复位安全（看门狗）：看门狗：WDT_CONTR（STC 寄存器，EN_WDT 使能、CLR_WDT 写 1 清零喂狗、IDLE_WDT 空闲是否计数、预分频位，按 STC 手册），看门狗超时后复位芯片…；调度与实时性（调度）：的调度以单核前后台为主：定时器节拍中断置标志，主循环按时间片轮询/状态机执行，若运用 RTX51 Tiny 则为协作/时间片任务调度（按 Keil 设置），任务切换由定时器中断驱动…；这些主题共享时钟源、中断优先级、栈/堆、看门狗与调度周期，改一个分频、优先级或任务拆分时要同步回归其余主题并记录版本差异（本表 R06-002-stc15-pinout-interrupt）。
8. **调试探针、仪器与接线/保护**：逻辑分析仪（测定时器溢出、中断响应与 WDT 复位）；按键 + LED 实验（P1/P2 普通 IO，P0 开漏需上拉排阻）；5V/3.3V 电平与电源去耦（按 STC/AT89 型号与板卡比对）；接线前比对电平（5V↔3.3V 电平转换/分压）、TX/RX 交叉、SWD/调试引脚保留、共地与去耦，示波器/逻辑分析仪探头接地夹最短，测中断/任务切换抖动时用 GPIO 翻转作为时间标记（本表 R06-002-stc15-pinout-interrupt）。
9. **错误码与现场定位｜PLIC 与 CLIC 中断控制器**：1T 模式下定时初值按 12T 计算导致时间快 12 倍；中断不进（EA=0、使能位未置、触发方式/引脚复用错）；中断反复进入（串口 RI/TI 或定时器 TF 标志未软件清）；先保留完整日志/错误码/复位原因/寄存器读回与时间戳，再对照 `IP / IPH / IP2H（中断优先级，按型号）` 和 `packihx firmware.ihx > firmware.hex` 的输出，区分供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗四类原因；修复后用同一最小用例回归（本表 R06-002-stc15-pinout-interrupt）。
10. **边界条件、版本与低功耗/安全约束**：共享变量需用 EA=0/EA=1 临界区或单字节原子访问保护；扩展型号的中断向量与使能位请以相应数据手册为准；低功耗场景复核睡眠模式、唤醒源、时钟关断、调试器漏电与看门狗计数，实时性结论需记录测试时长、CPU 频率、负载与温度；安全/量产场景禁用不必要调试接口与默认口令，升级 SDK 或手册版本后重新复验 定时器溢出/比较输出引脚（按型号 P1/P2 复用） 与 中断不进（EA=0、使能位未置、触发方式/引脚复用错）（本表 R06-002-stc15-pinout-interrupt）。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先复核 STC15 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例复验； 迁移前按「引脚/调试/电平 → 时钟/中断优先级 → RTOS API/寄存器 → 看门狗/错误码 → 调度/实时性回归」建立对照表，比对 STC15 与目标平台的 中断优先级与响应 能力口径，先跑通最小任务/中断/定时/看门狗用例，再逐项复验周期抖动、栈水位与低功耗；差异与复验清单见跨平台速查表入口（本表 R06-002-stc15-pinout-interrupt）。
12. **来源、核验日期与口径边界**：核验日期 2026-12-17，本篇编号 R06-002-stc15-pinout-interrupt；根据 STC15F2K60S2/STC15W4K 系列数据手册（宏晶科技，2026-12 核验） 与 STC-ISP v6.9x 下载说明与时钟/选项设定，并对照 STC15F2K60S2/STC15W4K 系列数据手册（宏晶科技，2026-12 核验） 与 STC-ISP v6.9x 相应版本文档；未在官方手册/勘误/SDK/RTOS 文档核到的寄存器、优先级、超时、延迟或吞吐结论不得直接用于量产签核；实板测量须记录板卡版本、供电、时钟源、固件/SDK 版本、环境与仪器条件（本篇 R06-002-stc15-pinout-interrupt）。

## 对照表

| 功能/场景 | 引脚/调试/中断信号（本表焦点） | 复用/电平/时钟约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 调试/烧录引脚（PLIC 与 CLIC 中断控制器） | P3.0/RXD、P3.1/TXD（UART1 下载串口） | SWD/JTAG/ISP/SBW 与复位/BOOT 保留、共地与电平核对；共享变量需用 EA=0/EA=1 临界区或单字节原子访问保护 | 按 STC15F2K60S2/STC15W4K 系列数据手册（宏晶科技，2026-12 核验） 与 STC15W4K58S4 核对；查 IE（EA/EX0/ET0/EX1/ET1/ES/ET2，按型号） / 1T 模式下定时初值按 12T 计算导致时间快 12 倍 |
| 中断/GPIO 输入引脚（PLIC 与 CLIC 中断控制器） | P3.2/INT0、P3.3/INT1 | 边沿触发、上下拉、去抖与中断向量/优先级；扩展型号的中断向量与使能位请以对应数据手册为准 | 按 STC15F2K60S2/STC15W4K 系列数据手册（宏晶科技，2026-12 核验） 与 STC15W4K58S4 核对；查 TCON（IT0/IT1 触发方式、IE0/IE1/TF0/TF1/TR0/TR1） / 中断不进（EA=0、使能位未置、触发方式/引脚复用错） |
| 时钟/晶振/定时引脚（PLIC 与 CLIC 中断控制器） | P3.4/T0、P3.5/T1 | 主晶振/32 kHz/RTC 时钟、负载电容与 MCO/测试点；STC15 的中断优先级数量与寄存器按本型号区分：本型号支持 4 级（IP/IPH/IP2H 等按手册），同优先级按自然顺序轮询且不可抢占 | 按 STC15F2K60S2/STC15W4K 系列数据手册（宏晶科技，2026-12 核验） 与 STC15W4K58S4 核对；查 IP / IPH / IP2H（中断优先级，按型号） / 中断反复进入（串口 RI/TI 或定时器 TF 标志未软件清） |
| 供电/去耦/电平引脚（PLIC 与 CLIC 中断控制器） | P3.6/INT2、P3.7/PCA（按型号复用表） | 3.3V/5V 电平转换、10uF+100nF 去耦与复位电路；ISR 中应手动清除需要软件清零的标志（如串口 RI/TI） | 按 STC15F2K60S2/STC15W4K 系列数据手册（宏晶科技，2026-12 核验） 与 STC15W4K58S4 核对；查 SCON（RI/TI 串口中断标志，需软件清零） / 高优先级中断内重入/共享变量被破坏 |
| 测量/心跳/逻辑分析仪测试点（PLIC 与 CLIC 中断控制器） | INT0（P3.2）/ INT1（P3.3）外部中断输入 | GPIO 翻转标记任务/中断时序，探头最短接地；共享变量需用 EA=0/EA=1 临界区或单字节原子访问保护 | 按 STC15F2K60S2/STC15W4K 系列数据手册（宏晶科技，2026-12 核验） 与 STC15W4K58S4 核对；查 TMOD/THx/TLx/TFx（定时器中断） / 中断函数 interrupt 号写错导致跳错向量 |

## 命令 / 代码片段

```c
// SDCC 4.4.0 · STC15 · STC15W4K58S4 · R06-002 | SFR/时钟按具体型号手册
// 主题: PLIC 与 CLIC 中断控制器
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

处理 STC15（STC15W4K58S4）的「PLIC 与 CLIC 中断控制器」时，把 定时器溢出/比较输出引脚（按型号 P1/P2 复用） 作为入口、中断不进（EA=0、使能位未置、触发方式/引脚复用错） 作为交叉排查项，按对照表与代码片段做最小 RTOS/实时性联调（本表 R06-002-stc15-pinout-interrupt）。 迁移到同系列相邻型号或其他平台前，先查验 STC15 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例测试；推荐先按适用范围与版本查验数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小测试；R06-002 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R06-002-stc15-pinout-interrupt）。

## 易错点与边界条件

- 1T 模式下定时初值按 12T 计算导致时间快 12 倍（本篇 R06-002-stc15-pinout-interrupt 观察项）。
- 中断不进（EA=0、使能位未置、触发方式/引脚复用错）（本表 R06-002-stc15-pinout-interrupt 观察项）。
- 中断反复进入（串口 RI/TI 或定时器 TF 标志未软件清）（本篇 R06-002-stc15-pinout-interrupt 观察项）。
- 电气与实时边界：5 V 或 3.3 V（按 STC15 子型号，如 STC15W4K 为 2.5–5.5 V）；未用引脚/晶振匹配、调试器连接、电源去耦与中断优先级都会影响「PLIC 与 CLIC 中断控制器」结果，超出本表手册范围的操作不得作为量产根据（本表 R06-002-stc15-pinout-interrupt）。
- 版本边界：R06-002-stc15-pinout-interrupt 以 STC-ISP v6.9x 为基线；寄存器/API/命令/RTOS 设定在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本篇 R06-002-stc15-pinout-interrupt）。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STC15 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例验证；本页 R06-002-stc15-pinout-interrupt 迁移前先核对「PLIC 与 CLIC 中断控制器」涉及的 RTOS/中断优先级/时钟/看门狗/调度引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 定时器溢出/比较输出引脚（按型号 P1/P2 复用） 与 中断不进（EA=0、使能位未置、触发方式/引脚复用错）），先跑最小任务/中断/定时/看门狗与日志验证，再逐项验证周期抖动、栈水位与低功耗；差异对照见相关跨平台速查表。

## R06 RTOS/中断/时钟实作任务单（R06-002）

- 任务 A（STC15W4K58S4）：围绕「PLIC 与 CLIC 中断控制器」在 定时器溢出/比较输出引脚（按型号 P1/P2 复用） 上搭建最小测试，记录 `stcgal -P stc15 -p /dev/ttyUSB0 firmware.hex` 的输出，并比对 `TCON（IT0/IT1 触发方式、IE0/IE1/TF0/TF1/TR0/TR1）` 的读回值（R06-002-stc15-pinout-interrupt）。
- 任务 B：以 中断不进（EA=0、使能位未置、触发方式/引脚复用错） 作交叉查验，对照 `IP / IPH / IP2H（中断优先级，按型号）` 与 `定时器溢出/比较输出引脚（按型号 P1/P2 复用）` 查验时钟/电平/中断优先级/看门狗状态标志，记录 R06-002 实测数据与日志（R06-002-stc15-pinout-interrupt）。
- 任务 C：构造「STC-ISP 下载失败（需冷启动/波特率过高/COM 口选错）」边界场景，按本篇定位步骤排查并用 `makebin -p firmware.ihx firmware.bin` 复验，保留修改前后寄存器/日志/波形截图（R06-002-stc15-pinout-interrupt）。
- 验收记录：型号 STC15W4K58S4｜SDK STC-ISP v6.9x｜文档 STC15F2K60S2/STC15W4K 系列数据手册（宏晶科技，2026-12 核验）｜主题：中断优先级与响应（交叉五类）｜R06-002｜本篇 R06-002-stc15-pinout-interrupt｜核验人/日期：______。

```bash
# R06-002 复核命令单 | STC15 | STC15W4K58S4
# 主题: PLIC 与 CLIC 中断控制器 | 域: 中断优先级与响应 | 焦点: 定时器溢出/比较输出引脚（按型号 P1/P2 复用）
packihx firmware.ihx > firmware.hex
stcgal -P stc15 -p /dev/ttyUSB0 -b 115200 firmware.hex
stcgal -P stc15 -p /dev/ttyUSB0 firmware.hex
STC-ISP GUI：选择 STC15 型号/IRC 频率/PCA/PWM 选项/冷启动下载
echo 'verify R06-002 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | P3.2/INT0、P3.3/INT1；P3.6/INT2、P3.7/PCA（按型号复用表） | IE（EA/EX0/ET0/EX1/ET1/ES/ET2，按型号） / P3.0/RXD、P3.1/TXD（UART1 下载串口） 的复用、电平、调试口与时钟约束 | R06-002-P029 |
| RTOS/中断/时钟配置（示例） | 优先级示例 4；tick 示例 15 ms；超时示例 342 ms | SCON（RI/TI 串口中断标志，需软件清零） / 扩展中断使能/优先级寄存器（按 STC 型号手册，如 IE2/XICON）；示例位域 0x48，按 STC15F2K60S2/STC15W4K 系列数据手册（宏晶科技，2026-12 核验） 读回 | R06-002-R775 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 2596 ms；栈/队列深度示例 3 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-002-T142 |
| 保护/恢复与错误项 | 错误示例：中断函数 interrupt 号写错导致跳错向量；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-002-E021 |
| 复核命令与证据 | `stcgal -P stc15 -p /dev/ttyUSB0 firmware.hex` | STC15W4K58S4；保留日志/波形/寄存器读回与版本 | R06-002-C305 |

- 本页核对顺序：P3.2/INT0、P3.3/INT1 → SCON（RI/TI 串口中断标志，需软件清零） → 中断函数 interrupt 号写错导致跳错向量 → `stcgal -P stc15 -p /dev/ttyUSB0 firmware.hex`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-002-stc15-pinout-interrupt）。
- 本页唯一编号：R06-002-stc15-pinout-interrupt-9331；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 P3.0/RXD、P3.1/TXD（UART1 下载串口）（本页 R06-002-stc15-pinout-interrupt）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（中断优先级与响应） | 逻辑分析仪测试点（ISR 入口翻转 P1.0 测响应） | SCON（RI/TI 串口中断标志，需软件清零） | EA=0/EA=1 临界区保护（按厂商扩展） | 中断反复进入（串口 RI/TI 或定时器 TF 标志未软件清） | `stcgal -P stc15 -p /dev/ttyUSB0 firmware.hex` | R06-002-stc15-pinout-interrupt-S1-0115 |
| 快照 2（中断优先级与响应） | P3.0/RXD、P3.1/TXD（UART1 下载串口） | TMOD/THx/TLx/TFx（定时器中断） | void int0_isr(void) interrupt 0 | 高优先级中断内重入/共享变量被破坏 | `STC-ISP GUI：选择 STC15 型号/IRC 频率/PCA/PWM 选项/冷启动下载` | R06-002-stc15-pinout-interrupt-S2-6849 |
| 快照 3（中断优先级与响应） | P3.2/INT0、P3.3/INT1 | 扩展中断使能/优先级寄存器（按 STC 型号手册，如 IE2/XICON） | void timer0_isr(void) interrupt 1 | 中断函数 interrupt 号写错导致跳错向量 | `makebin -p firmware.ihx firmware.bin` | R06-002-stc15-pinout-interrupt-S3-1209 |
| 快照 4（中断优先级与响应） | P3.4/T0、P3.5/T1 | IE（EA/EX0/ET0/EX1/ET1/ES/ET2，按型号） | void uart_isr(void) interrupt 4 | 扩展优先级位配置错误导致抢占关系与预期相反 | `sdcc -mmcs51 --model-large -o firmware.ihx main.c` | R06-002-stc15-pinout-interrupt-S4-1179 |
| 快照 5（中断优先级与响应） | P3.6/INT2、P3.7/PCA（按型号复用表） | TCON（IT0/IT1 触发方式、IE0/IE1/TF0/TF1/TR0/TR1） | IT0 = 1; EX0 = 1; EA = 1; | STC-ISP 下载失败（需冷启动/波特率过高/COM 口选错） | `packihx firmware.ihx > firmware.hex` | R06-002-stc15-pinout-interrupt-S5-2700 |
| 快照 6（中断优先级与响应） | INT0（P3.2）/ INT1（P3.3）外部中断输入 | IP / IPH / IP2H（中断优先级，按型号） | RI = 0; TI = 0;（串口标志软件清零） | 1T 模式下定时初值按 12T 计算导致时间快 12 倍 | `stcgal -P stc15 -p /dev/ttyUSB0 -b 115200 firmware.hex` | R06-002-stc15-pinout-interrupt-S6-2958 |
| 快照 7（中断优先级与响应） | 定时器溢出/比较输出引脚（按型号 P1/P2 复用） | SCON（RI/TI 串口中断标志，需软件清零） | IP = ...; 优先级设置 | 中断不进（EA=0、使能位未置、触发方式/引脚复用错） | `stcgal -P stc15 -p /dev/ttyUSB0 firmware.hex` | R06-002-stc15-pinout-interrupt-S7-0621 |
| 快照 8（中断优先级与响应） | 串口 RXD/TXD（中断接收/发送） | TMOD/THx/TLx/TFx（定时器中断） | EA=0/EA=1 临界区保护（按厂商扩展） | 中断反复进入（串口 RI/TI 或定时器 TF 标志未软件清） | `STC-ISP GUI：选择 STC15 型号/IRC 频率/PCA/PWM 选项/冷启动下载` | R06-002-stc15-pinout-interrupt-S8-6919 |
| 快照 9（中断优先级与响应） | 逻辑分析仪测试点（ISR 入口翻转 P1.0 测响应） | 扩展中断使能/优先级寄存器（按 STC 型号手册，如 IE2/XICON） | void int0_isr(void) interrupt 0 | 高优先级中断内重入/共享变量被破坏 | `makebin -p firmware.ihx firmware.bin` | R06-002-stc15-pinout-interrupt-S9-8433 |
| 快照 10（中断优先级与响应） | P3.0/RXD、P3.1/TXD（UART1 下载串口） | IE（EA/EX0/ET0/EX1/ET1/ES/ET2，按型号） | void timer0_isr(void) interrupt 1 | 中断函数 interrupt 号写错导致跳错向量 | `sdcc -mmcs51 --model-large -o firmware.ihx main.c` | R06-002-stc15-pinout-interrupt-S10-4804 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `IRQ=EXTI5 PRIO=9 GROUP=NVIC_1 LAT=7us FLAGS=0xD1` | 中断源/优先级/分组/延迟/标志记录模板 | R06-002-V511 |
| V2 | `IRQ=EXTI12 PRIO=2 GROUP=NVIC_2 LAT=32us FLAGS=0xC2` | 中断源/优先级/分组/延迟/标志记录模板 | R06-002-V399 |
| V3 | `IRQ=EXTI9 PRIO=13 GROUP=NVIC_3 LAT=42us FLAGS=0xC0` | 中断源/优先级/分组/延迟/标志记录模板 | R06-002-V219 |
| V4 | `IRQ=EXTI6 PRIO=2 GROUP=NVIC_3 LAT=24us FLAGS=0xC3` | 中断源/优先级/分组/延迟/标志记录模板 | R06-002-V832 |
| V5 | `IRQ=EXTI15 PRIO=6 GROUP=NVIC_1 LAT=29us FLAGS=0x51` | 中断源/优先级/分组/延迟/标志记录模板 | R06-002-V201 |
| V6 | `IRQ=EXTI3 PRIO=8 GROUP=NVIC_2 LAT=11us FLAGS=0x10` | 中断源/优先级/分组/延迟/标志记录模板 | R06-002-V281 |
| V7 | `IRQ=EXTI5 PRIO=3 GROUP=NVIC_0 LAT=36us FLAGS=0x37` | 中断源/优先级/分组/延迟/标志记录模板 | R06-002-V630 |
| V8 | `IRQ=EXTI14 PRIO=3 GROUP=NVIC_1 LAT=17us FLAGS=0x0A` | 中断源/优先级/分组/延迟/标志记录模板 | R06-002-V677 |
| V9 | `IRQ=EXTI0 PRIO=6 GROUP=NVIC_0 LAT=39us FLAGS=0x19` | 中断源/优先级/分组/延迟/标志记录模板 | R06-002-V434 |
| V10 | `IRQ=EXTI9 PRIO=5 GROUP=NVIC_2 LAT=7us FLAGS=0x86` | 中断源/优先级/分组/延迟/标志记录模板 | R06-002-V788 |

## 来源与口径

- STC15F2K60S2/STC15W4K 系列数据手册（宏晶科技，2026-12 核验）
- STC-ISP v6.9x 下载说明与时钟/选项配置
- STC15 定时器/PCA/PWM/ADC/串口章节
- stcgal 1.6 Documentation（STC15 协议支持）

- 口径说明（R06-002-stc15-pinout-interrupt）：适用 STC15W4K58S4，主题「PLIC 与 CLIC 中断控制器」，域 中断优先级与响应 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-003（同系列同表型）](./r06-stc15-pinout-003.md)
- [上一轮同类速查表 R05](./r05-stc15-pinout-002.md)
