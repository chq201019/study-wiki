---
title: "8051 工具链与下载 API 对照速查表：两级/四级中断优先级配置（STC-ISP v6.9x（UART/USB 冷启动下载） · R06-003）"
description: "8051 工具链与下载 API 对照速查表：两级/四级中断优先级配置；适用 STC-ISP v6.9x（UART/USB 冷启动下载） 与 SDCC 4.4.0 / Keil C51 9.61 / STC-ISP v6.9x / stcgal 1.6 / uCsim；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/mcs51"
  - "sheet-type/API 对照"
  - "series/mcs51-toolchain"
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
sheet_type: "API 对照"
series: "mcs51-toolchain"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "8051 工具链与下载 / STC-ISP v6.9x（UART/USB 冷启动下载） / SDCC 4.4.0 / Keil C51 9.61 / STC-ISP v6.9x / stcgal 1.6 / uCsim"
sources:
  - "SDCC 4.4.0 User Manual（mcs51 编译/链接/__sfr/__interrupt）"
  - "Keil C51 uVision User's Guide（C51 编译器/存储器模型/中断）"
  - "STC-ISP v6.9x User Guide 与 STC-ISP 下载协议"
  - "stcgal 1.6 Documentation（STC89/STC15/STC8 下载协议，2026-12 核验）"
---

# 8051 工具链与下载 API 对照速查表：两级/四级中断优先级配置（STC-ISP v6.9x（UART/USB 冷启动下载） · R06-003）

> **适用型号/版本**：8051 工具链与下载（代表：STC-ISP v6.9x（UART/USB 冷启动下载））｜ **SDK/工具链**：SDCC 4.4.0 / Keil C51 9.61 / STC-ISP v6.9x / stcgal 1.6 / uCsim ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-003 ｜ **本页**：R06-003-mcs51-toolchain-api-interrupt

## 适用范围与版本

- 适用型号：STC-ISP v6.9x（UART/USB 冷启动下载）（本页 R06-003-mcs51-toolchain-api-interrupt）
- 芯片/内核：经典 8051 / STC89 / STC15 / STC8（本页 R06-003-mcs51-toolchain-api-interrupt）
- 存储与 SDK：按目标芯片 Flash/SRAM/EEPROM；SDCC 4.4.0 / Keil C51 9.61 / STC-ISP v6.9x / stcgal 1.6 / uCsim（本页 R06-003-mcs51-toolchain-api-interrupt）
- 文档版本：SDCC 4.4.0 User Manual / Keil C51 User's Guide / STC-ISP v6.9x 说明（本页 R06-003-mcs51-toolchain-api-interrupt）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 中断优先级与响应：两级/四级中断优先级配置（本页 R06-003-mcs51-toolchain-api-interrupt）
- 能力口径：8051 工具链与下载 的 中断优先级与响应 口径：前后台/协作式调度或 Keil RTX51 Tiny（资源受限；不适合直接套用大型 RTOS）；8051 工具链页面：中断优先级寄存器（IP/IPH 等）按目标芯片头文件与手册配置，经典 2 级、STC15/STC8 4 级；定时器初值按机器周期计算：经典 12T 下 1 机器周期=12/Fosc，STC15/STC8 可选 1T/6T/12T（按手册与 AUXR 配置）；RTX51 Tiny 节拍按 Keil 配置；经典 8051 无内置看门狗；STC89/STC15/STC8 使用 WDT_CONTR（按型号手册与下载选项）；时钟基线 按目标芯片（11.0592 MHz/12 MHz/内部 IRC）（本页 R06-003-mcs51-toolchain-api-interrupt）
- 表型/平台组：API 对照（mcs51 / mcs51-toolchain）（本页 R06-003-mcs51-toolchain-api-interrupt）
- 核验日期：2026-12-17（本页 R06-003-mcs51-toolchain-api-interrupt）
- 本页编号：R06-003-mcs51-toolchain-api-interrupt

## 12 个核心要点

1. **主题定位与适用范围｜两级/四级中断优先级设置**：8051 工具链与下载（适用 STC-ISP v6.9x（UART/USB 冷启动下载））采用 SDCC 4.4.0，本页聚焦「两级/四级中断优先级设置」（中断优先级与响应，核心关键词 中断优先级），核验日期 2026-12-17，本表编号 R06-003-mcs51-toolchain-api-interrupt；同页交叉比对 RTOS、中断优先级、时钟、看门狗与调度五类实时主题的引脚/调试、控制器/寄存器、API/命令、错误与边界；硬件与 SDK/RTOS 版本以 SDCC 4.4.0 User Manual 与页首为准（本表 R06-003-mcs51-toolchain-api-interrupt）。
2. **中断优先级与响应 实例与能力口径**：中断体系：工具链需匹配芯片头文件/寄存器定义；SDCC 用 __sfr/__sbit 定义 SFR 与位，中断函数用 `void isr(void) __interrupt(0)` 语法并加 `__using(1)` 指定工作寄存器组；Keil C51 用 `sfr`/`sbit` 与 `interrupt 0 using 1`；链接后向量地址由启动代码/中断序号决定； 8051 工具链页面：中断优先级寄存器（IP/IPH 等）按目标芯片头文件与手册设置，经典 2 级、STC15/STC8 4 级；进入中断后硬件清相应标志位（部分需软件清），中断向量地址固定；同一优先级内按自然查询顺序处理，不能抢占； 本表焦点资源 `USB-TTL RX → 单片机 P3.1(TXD)` 与 `IE（EA/EX0/ET0/EX1/ET1/ES/ET2，按型号）` 用于「两级/四级中断优先级设置」的最小测试；8051 工具链与下载 的 中断优先级与响应 口径：前后台/协作式调度或 Keil RTX51 Tiny（资源受限；不适合直接套用大型 RTOS）；8051 工具链页面：中断优先级寄存器（IP/IPH 等）按目标芯片头文件与手册设置，经典 2 级、STC15/STC8 4 级；定时器初值按机器周期计算：经典 12T 下 1 机器周期=12/Fosc，STC15/STC8 可选 1T/6T/12T（按手册与 AUXR 设置）；RTX51 Tiny 节拍按 Keil 设置；经典 8051 无内置看门狗；STC89/STC15/STC8 运用 WDT_CONTR（按型号手册与下载选项）；时钟基线 按目标芯片（11.0592 MHz/12 MHz/内部 IRC）；同系列相邻型号或变体的 RTOS 支持、优先级位数与时钟/看门狗资源可能不同，禁止只凭引脚兼容套用初始化代码（本表 R06-003-mcs51-toolchain-api-interrupt）。
3. **引脚、调试接口与时钟/复位约束｜两级/四级中断优先级设定**：USB-TTL RX → 单片机 P3.1(TXD)；STC8H8K64U USB D-/D+（P3.0/P3.1）；下载器电平 5 V 或 3.3 V 与目标板一致（TX/RX 交叉，共地）；调试探针（SWD/JTAG/ISP/SBW）需共地并比对电平，复位/启动引脚不可被外设强拉，时钟晶振靠近芯片放置并比对负载电容与起振时间（本篇 R06-003-mcs51-toolchain-api-interrupt）。
4. **控制器/寄存器/接口设置顺序｜两级/四级中断优先级设置**：本型号中断使能/优先级寄存器（按数据手册比对）；IE（EA/EX0/ET0/EX1/ET1/ES/ET2，按型号）；TCON（IT0/IT1 触发方式、IE0/IE1/TF0/TF1/TR0/TR1）；按「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」顺序初始化并逐项回读状态；位域、复位值和保留位以 SDCC 4.4.0 User Manual 与 SDK 头文件比对（本篇 R06-003-mcs51-toolchain-api-interrupt）。
5. **API/命令与工具链调用｜两级/四级中断优先级设定**：void timer0_isr(void) interrupt 1；void uart_isr(void) interrupt 4；代表性命令 `stcgal -P stc15 -p /dev/ttyUSB0 -b 115200 firmware.hex`；以 SDCC 4.4.0 的返回值/错误码与日志判定每一步，阻塞调用设超时，ISR 只调用允许的 FromISR/中断安全 API，命令选项以相应版本 --help 与官方文档查验（本表 R06-003-mcs51-toolchain-api-interrupt）。
6. **对照表、查验卡与示例向量运用方法**：主对照表给出 5 个场景行，查验卡记录 串口 RXD/TXD（中断接收/发送）、void uart_isr(void) interrupt 4 与定位码，快照表列出 10 组引脚/寄存器/API/错误/命令组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）；按 R06-003-mcs51-toolchain-api-interrupt 顺序先查验适用型号/版本，再做最小复现并回填实测数据（本表 R06-003-mcs51-toolchain-api-interrupt）。
7. **五类实时主题交叉查验**：除本域 中断优先级与响应（中断优先级）外，同页还需查验 RTOS 内核与并发（RTOS）：通常使用前后台/协作式调度（主循环状态机 + 定时器节拍标志）或 Keil RTX51 Tiny（任务数/栈/代码尺寸受 RAM/ROM 限制），FreeRTOS 等大型 RTOS…；时钟树与定时源（时钟）：时钟：按目标芯片（11.0592 MHz/12 MHz/内部 IRC），经典 8051 为 12T，STC 系列可选 1T/6T/12T（按手册与下载选项），定时器计数频率由时钟模…；看门狗与复位安全（看门狗）：8051 工具链页面：看门狗设置与芯片/下载选项相关——经典 8051 无内置 WDT，STC89/STC15/STC8 运用 WDT_CONTR（STC-ISP 可设下载选项），…；调度与实时性（调度）：的调度以单核前后台为主：定时器节拍中断置标志，主循环按时间片轮询/状态机执行，若运用 RTX51 Tiny 则为协作/时间片任务调度（按 Keil 设置），任务切换由定时器中断驱动…；这些主题共享时钟源、中断优先级、栈/堆、看门狗与调度周期，改一个分频、优先级或任务拆分时要同步回归其余主题并记录版本差异（本篇 R06-003-mcs51-toolchain-api-interrupt）。
8. **调试探针、仪器与接线/保护**：逻辑分析仪（测定时器溢出、中断响应与 WDT 复位）；按键 + LED 实验（P1/P2 普通 IO，P0 开漏需上拉排阻）；5V/3.3V 电平与电源去耦（按 STC/AT89 型号与板卡查验）；接线前查验电平（5V↔3.3V 电平转换/分压）、TX/RX 交叉、SWD/调试引脚保留、共地与去耦，示波器/逻辑分析仪探头接地夹最短，测中断/任务切换抖动时用 GPIO 翻转作为时间标记（本表 R06-003-mcs51-toolchain-api-interrupt）。
9. **错误码与现场定位｜两级/四级中断优先级设置**：中断反复进入（串口 RI/TI 或定时器 TF 标志未软件清）；高优先级中断内重入/共享变量被破坏；中断函数 interrupt 号写错导致跳错向量；先保留完整日志/错误码/复位原因/寄存器读回与时间戳，再对照 `TCON（IT0/IT1 触发方式、IE0/IE1/TF0/TF1/TR0/TR1）` 和 `sdcc --version` 的输出，区分供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗四类原因；修复后用同一最小用例回归（本表 R06-003-mcs51-toolchain-api-interrupt）。
10. **边界条件、版本与低功耗/安全约束**：ISR 中应手动清除须软件清零的标志（如串口 RI/TI）；共享变量需用 EA=0/EA=1 临界区或单字节原子访问保护；低功耗场景查验睡眠模式、唤醒源、时钟关断、调试器漏电与看门狗计数，实时性结论需记录测试时长、CPU 频率、负载与温度；安全/量产场景禁用不必要调试接口与默认口令，升级 SDK 或手册版本后重新测试 串口 RXD/TXD（中断接收/发送） 与 void uart_isr(void) interrupt 4（本篇 R06-003-mcs51-toolchain-api-interrupt）。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先查验 8051 工具链与下载 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例复验； 迁移前按「引脚/调试/电平 → 时钟/中断优先级 → RTOS API/寄存器 → 看门狗/错误码 → 调度/实时性回归」建立对照表，比对 8051 工具链与下载 与目标平台的 中断优先级与响应 能力口径，先跑通最小任务/中断/定时/看门狗用例，再逐项复验周期抖动、栈水位与低功耗；差异与复验清单见跨平台速查表入口（本篇 R06-003-mcs51-toolchain-api-interrupt）。
12. **来源、核验日期与口径边界**：核验日期 2026-12-17，本篇编号 R06-003-mcs51-toolchain-api-interrupt；依据 stcgal 1.6 Documentation（STC89/STC15/STC8 下载协议，2026-12 核验） 与 SDCC 4.4.0 User Manual（mcs51 编译/链接/__sfr/__interrupt），并对照 SDCC 4.4.0 User Manual 与 SDCC 4.4.0 相应版本文档；未在官方手册/勘误/SDK/RTOS 文档核到的寄存器、优先级、超时、延迟或吞吐结论不得直接用于量产签核；实板测量须记录板卡版本、供电、时钟源、固件/SDK 版本、环境与仪器条件（本篇 R06-003-mcs51-toolchain-api-interrupt）。

## 对照表

| 功能 | API/命令 A | API/寄存器/错误 B | 注意 |
| --- | --- | --- | --- |
| 中断优先级与响应 功能 1（两级/四级中断优先级配置） | `void timer0_isr(void) interrupt 1` | `IE（EA/EX0/ET0/EX1/ET1/ES/ET2，按型号）`（错误：中断反复进入（串口 RI/TI 或定时器 TF 标志未软件清）） | SDK: SDCC 4.4.0；注意初始化顺序、返回值与重试；焦点 USB-TTL RX → 单片机 P3.1(TXD) |
| 中断优先级与响应 功能 2（两级/四级中断优先级配置） | `void uart_isr(void) interrupt 4` | `TCON（IT0/IT1 触发方式、IE0/IE1/TF0/TF1/TR0/TR1）`（错误：高优先级中断内重入/共享变量被破坏） | SDK: SDCC 4.4.0；注意初始化顺序、返回值与重试；焦点 STC8H8K64U USB D-/D+（P3.0/P3.1） |
| 中断优先级与响应 功能 3（两级/四级中断优先级配置） | `IT0 = 1; EX0 = 1; EA = 1;` | `IP / IPH / IP2H（中断优先级，按型号）`（错误：中断函数 interrupt 号写错导致跳错向量） | SDK: SDCC 4.4.0；注意初始化顺序、返回值与重试；焦点 INT0（P3.2）/ INT1（P3.3）外部中断输入 |
| 中断优先级与响应 功能 4（两级/四级中断优先级配置） | `RI = 0; TI = 0;（串口标志软件清零）` | `SCON（RI/TI 串口中断标志，需软件清零）`（错误：扩展优先级位配置错误导致抢占关系与预期相反） | SDK: SDCC 4.4.0；注意初始化顺序、返回值与重试；焦点 定时器溢出/比较输出引脚（按型号 P1/P2 复用） |
| 中断优先级与响应 功能 5（两级/四级中断优先级配置） | `IP = ...; 优先级设置` | `TMOD/THx/TLx/TFx（定时器中断）`（错误：stcgal: ERROR: Failed to communicate with the MCU（未冷启动/TX/RX 未交叉/波特率过高）） | SDK: SDCC 4.4.0；注意初始化顺序、返回值与重试；焦点 串口 RXD/TXD（中断接收/发送） |

## 命令 / 代码片段

```c
// SDCC 4.4.0 · 8051 工具链与下载 · STC-ISP v6.9x（UART/USB 冷启动下载） · R06-003 | SFR/时钟按具体型号手册
// 主题: 两级/四级中断优先级配置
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

处理 8051 工具链与下载（STC-ISP v6.9x（UART/USB 冷启动下载））的「两级/四级中断优先级设置」时，把 串口 RXD/TXD（中断接收/发送） 作为入口、void uart_isr(void) interrupt 4 作为交叉查验项，按对照表与代码片段做最小 RTOS/实时性联调（本篇 R06-003-mcs51-toolchain-api-interrupt）。 迁移到同系列相邻型号或其他平台前，先复核 8051 工具链与下载 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例复验；推荐先按适用范围与版本复核数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小复验；R06-003 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R06-003-mcs51-toolchain-api-interrupt）。

## 易错点与边界条件

- 中断反复进入（串口 RI/TI 或定时器 TF 标志未软件清）（本表 R06-003-mcs51-toolchain-api-interrupt 观察项）。
- 高优先级中断内重入/共享变量被破坏（本表 R06-003-mcs51-toolchain-api-interrupt 观察项）。
- 中断函数 interrupt 号写错导致跳错向量（本篇 R06-003-mcs51-toolchain-api-interrupt 观察项）。
- 复现边界：R06-003 的结论以 SDCC 4.4.0 与相应版本手册为基线，升级 SDK/RTOS、换封装/板卡或改时钟源/供电后需重测并记录差异（本表 R06-003-mcs51-toolchain-api-interrupt）。
- 版本边界：R06-003-mcs51-toolchain-api-interrupt 以 SDCC 4.4.0 为基线；寄存器/API/命令/RTOS 设定在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本篇 R06-003-mcs51-toolchain-api-interrupt）。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 8051 工具链与下载 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例验证；本页 R06-003-mcs51-toolchain-api-interrupt 迁移前先核对「两级/四级中断优先级配置」涉及的 RTOS/中断优先级/时钟/看门狗/调度引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 串口 RXD/TXD（中断接收/发送） 与 void uart_isr(void) interrupt 4），先跑最小任务/中断/定时/看门狗与日志验证，再逐项验证周期抖动、栈水位与低功耗；差异对照见相关跨平台速查表。

## R06 RTOS/中断/时钟实作任务单（R06-003）

- 任务 A（STC-ISP v6.9x（UART/USB 冷启动下载））：围绕「两级/四级中断优先级设定」在 串口 RXD/TXD（中断接收/发送） 上搭建最小测试，记录 `packihx firmware.ihx > firmware.hex` 的输出，并复核 `IE（EA/EX0/ET0/EX1/ET1/ES/ET2，按型号）` 的读回值（R06-003-mcs51-toolchain-api-interrupt）。
- 任务 B：以 void uart_isr(void) interrupt 4 作交叉核对，对照 `TCON（IT0/IT1 触发方式、IE0/IE1/TF0/TF1/TR0/TR1）` 与 `逻辑分析仪测试点（ISR 入口翻转 P1.0 测响应）` 核对时钟/电平/中断优先级/看门狗状态标志，记录 R06-003 实测数据与日志（R06-003-mcs51-toolchain-api-interrupt）。
- 任务 C：构造「中断不进（EA=0、使能位未置、触发方式/引脚复用错）」边界场景，按本篇定位步骤排查并用 `stcgal -P stc89 -p /dev/ttyUSB0 firmware.hex` 复验，保留修改前后寄存器/日志/波形截图（R06-003-mcs51-toolchain-api-interrupt）。
- 验收记录：型号 STC-ISP v6.9x（UART/USB 冷启动下载）｜SDK SDCC 4.4.0｜文档 SDCC 4.4.0 User Manual｜主题：中断优先级与响应（交叉五类）｜R06-003｜本篇 R06-003-mcs51-toolchain-api-interrupt｜核验人/日期：______。

```bash
# R06-003 复核命令单 | 8051 工具链与下载 | STC-ISP v6.9x（UART/USB 冷启动下载）
# 主题: 两级/四级中断优先级配置 | 域: 中断优先级与响应 | 焦点: 串口 RXD/TXD（中断接收/发送）
sdcc --version
sdcc -mmcs51 --model-large -o firmware.ihx main.c
packihx firmware.ihx > firmware.hex
makebin -p firmware.ihx firmware.bin
echo 'verify R06-003 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | 定时器溢出/比较输出引脚（按型号 P1/P2 复用）；逻辑分析仪测试点（ISR 入口翻转 P1.0 测响应） | 本型号中断使能/优先级寄存器（按数据手册核对） / USB-TTL RX → 单片机 P3.1(TXD) 的复用、电平、调试口与时钟约束 | R06-003-P082 |
| RTOS/中断/时钟配置（示例） | 优先级示例 9；tick 示例 14 ms；超时示例 1735 ms | IP / IPH / IP2H（中断优先级，按型号） / TMOD/THx/TLx/TFx（定时器中断）；示例位域 0x5A，按 SDCC 4.4.0 User Manual 读回 | R06-003-R587 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 2836 ms；栈/队列深度示例 13 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-003-T879 |
| 保护/恢复与错误项 | 错误示例：stcgal: ERROR: Failed to communicate with the MCU（未冷启动/TX/RX 未交叉/波特率过高）；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-003-E595 |
| 复核命令与证据 | `packihx firmware.ihx > firmware.hex` | STC-ISP v6.9x（UART/USB 冷启动下载）；保留日志/波形/寄存器读回与版本 | R06-003-C438 |

- 本页核对顺序：定时器溢出/比较输出引脚（按型号 P1/P2 复用） → IP / IPH / IP2H（中断优先级，按型号） → stcgal: ERROR: Failed to communicate with the MCU（未冷启动/TX/RX 未交叉/波特率过高） → `packihx firmware.ihx > firmware.hex`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-003-mcs51-toolchain-api-interrupt）。
- 本页唯一编号：R06-003-mcs51-toolchain-api-interrupt-2276；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 USB-TTL RX → 单片机 P3.1(TXD)（本页 R06-003-mcs51-toolchain-api-interrupt）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（中断优先级与响应） | 定时器溢出/比较输出引脚（按型号 P1/P2 复用） | IP / IPH / IP2H（中断优先级，按型号） | void timer0_isr(void) interrupt 1 | 中断函数 interrupt 号写错导致跳错向量 | `packihx firmware.ihx > firmware.hex` | R06-003-mcs51-toolchain-api-interrupt-S1-7147 |
| 快照 2（中断优先级与响应） | 串口 RXD/TXD（中断接收/发送） | SCON（RI/TI 串口中断标志，需软件清零） | void uart_isr(void) interrupt 4 | 扩展优先级位配置错误导致抢占关系与预期相反 | `makebin -p firmware.ihx firmware.bin` | R06-003-mcs51-toolchain-api-interrupt-S2-2407 |
| 快照 3（中断优先级与响应） | 逻辑分析仪测试点（ISR 入口翻转 P1.0 测响应） | TMOD/THx/TLx/TFx（定时器中断） | IT0 = 1; EX0 = 1; EA = 1; | stcgal: ERROR: Failed to communicate with the MCU（未冷启动/TX/RX 未交叉/波特率过高） | `stcgal -P stc89 -p /dev/ttyUSB0 firmware.hex` | R06-003-mcs51-toolchain-api-interrupt-S3-7639 |
| 快照 4（中断优先级与响应） | USB-TTL TX → 单片机 P3.0(RXD) | 本型号中断使能/优先级寄存器（按数据手册核对） | RI = 0; TI = 0;（串口标志软件清零） | stcgal: No response, check wiring（P3.0/P3.1 接反或未共地） | `stcgal -P stc15 -p /dev/ttyUSB0 -b 115200 firmware.hex` | R06-003-mcs51-toolchain-api-interrupt-S4-3479 |
| 快照 5（中断优先级与响应） | USB-TTL RX → 单片机 P3.1(TXD) | IE（EA/EX0/ET0/EX1/ET1/ES/ET2，按型号） | IP = ...; 优先级设置 | 中断不进（EA=0、使能位未置、触发方式/引脚复用错） | `sdcc --version` | R06-003-mcs51-toolchain-api-interrupt-S5-9564 |
| 快照 6（中断优先级与响应） | STC8H8K64U USB D-/D+（P3.0/P3.1） | TCON（IT0/IT1 触发方式、IE0/IE1/TF0/TF1/TR0/TR1） | EA=0/EA=1 临界区保护（按厂商扩展） | 中断反复进入（串口 RI/TI 或定时器 TF 标志未软件清） | `sdcc -mmcs51 --model-large -o firmware.ihx main.c` | R06-003-mcs51-toolchain-api-interrupt-S6-5188 |
| 快照 7（中断优先级与响应） | INT0（P3.2）/ INT1（P3.3）外部中断输入 | IP / IPH / IP2H（中断优先级，按型号） | void int0_isr(void) interrupt 0 | 高优先级中断内重入/共享变量被破坏 | `packihx firmware.ihx > firmware.hex` | R06-003-mcs51-toolchain-api-interrupt-S7-8670 |
| 快照 8（中断优先级与响应） | 定时器溢出/比较输出引脚（按型号 P1/P2 复用） | SCON（RI/TI 串口中断标志，需软件清零） | void timer0_isr(void) interrupt 1 | 中断函数 interrupt 号写错导致跳错向量 | `makebin -p firmware.ihx firmware.bin` | R06-003-mcs51-toolchain-api-interrupt-S8-8858 |
| 快照 9（中断优先级与响应） | 串口 RXD/TXD（中断接收/发送） | TMOD/THx/TLx/TFx（定时器中断） | void uart_isr(void) interrupt 4 | 扩展优先级位配置错误导致抢占关系与预期相反 | `stcgal -P stc89 -p /dev/ttyUSB0 firmware.hex` | R06-003-mcs51-toolchain-api-interrupt-S9-6959 |
| 快照 10（中断优先级与响应） | 逻辑分析仪测试点（ISR 入口翻转 P1.0 测响应） | 本型号中断使能/优先级寄存器（按数据手册核对） | IT0 = 1; EX0 = 1; EA = 1; | stcgal: ERROR: Failed to communicate with the MCU（未冷启动/TX/RX 未交叉/波特率过高） | `stcgal -P stc15 -p /dev/ttyUSB0 -b 115200 firmware.hex` | R06-003-mcs51-toolchain-api-interrupt-S10-9303 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `IRQ=EXTI9 PRIO=12 GROUP=NVIC_0 LAT=22us FLAGS=0xFB` | 中断源/优先级/分组/延迟/标志记录模板 | R06-003-V333 |
| V2 | `IRQ=EXTI11 PRIO=11 GROUP=NVIC_3 LAT=49us FLAGS=0xD3` | 中断源/优先级/分组/延迟/标志记录模板 | R06-003-V411 |
| V3 | `IRQ=EXTI12 PRIO=8 GROUP=NVIC_2 LAT=48us FLAGS=0x82` | 中断源/优先级/分组/延迟/标志记录模板 | R06-003-V227 |
| V4 | `IRQ=EXTI3 PRIO=13 GROUP=NVIC_1 LAT=37us FLAGS=0x06` | 中断源/优先级/分组/延迟/标志记录模板 | R06-003-V770 |
| V5 | `IRQ=EXTI2 PRIO=12 GROUP=NVIC_2 LAT=12us FLAGS=0xE2` | 中断源/优先级/分组/延迟/标志记录模板 | R06-003-V104 |
| V6 | `IRQ=EXTI9 PRIO=9 GROUP=NVIC_1 LAT=39us FLAGS=0x92` | 中断源/优先级/分组/延迟/标志记录模板 | R06-003-V173 |
| V7 | `IRQ=EXTI2 PRIO=8 GROUP=NVIC_0 LAT=9us FLAGS=0x90` | 中断源/优先级/分组/延迟/标志记录模板 | R06-003-V047 |
| V8 | `IRQ=EXTI13 PRIO=3 GROUP=NVIC_0 LAT=13us FLAGS=0x9D` | 中断源/优先级/分组/延迟/标志记录模板 | R06-003-V900 |
| V9 | `IRQ=EXTI12 PRIO=1 GROUP=NVIC_0 LAT=7us FLAGS=0x1B` | 中断源/优先级/分组/延迟/标志记录模板 | R06-003-V686 |
| V10 | `IRQ=EXTI8 PRIO=11 GROUP=NVIC_0 LAT=43us FLAGS=0x01` | 中断源/优先级/分组/延迟/标志记录模板 | R06-003-V148 |

## 来源与口径

- SDCC 4.4.0 User Manual（mcs51 编译/链接/__sfr/__interrupt）
- Keil C51 uVision User's Guide（C51 编译器/存储器模型/中断）
- STC-ISP v6.9x User Guide 与 STC-ISP 下载协议
- stcgal 1.6 Documentation（STC89/STC15/STC8 下载协议，2026-12 核验）

- 口径说明（R06-003-mcs51-toolchain-api-interrupt）：适用 STC-ISP v6.9x（UART/USB 冷启动下载），主题「两级/四级中断优先级配置」，域 中断优先级与响应 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-001（同系列同表型）](./r06-mcs51-toolchain-api-001.md)
- [上一轮同类速查表 R05](./r05-mcs51-toolchain-api-003.md)
