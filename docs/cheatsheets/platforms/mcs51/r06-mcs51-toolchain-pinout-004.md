---
title: "8051 工具链与下载 引脚映射速查表：中断优先级寄存器与抢占（uCsim s51 仿真 · R06-004）"
description: "8051 工具链与下载 引脚映射速查表：中断优先级寄存器与抢占；适用 uCsim s51 仿真 与 SDCC 4.4.0 / Keil C51 9.61 / STC-ISP v6.9x / stcgal 1.6 / uCsim；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/mcs51"
  - "sheet-type/引脚映射"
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
sheet_type: "引脚映射"
series: "mcs51-toolchain"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "8051 工具链与下载 / uCsim s51 仿真 / SDCC 4.4.0 / Keil C51 9.61 / STC-ISP v6.9x / stcgal 1.6 / uCsim"
sources:
  - "SDCC 4.4.0 User Manual（mcs51 编译/链接/__sfr/__interrupt）"
  - "Keil C51 uVision User's Guide（C51 编译器/存储器模型/中断）"
  - "STC-ISP v6.9x User Guide 与 STC-ISP 下载协议"
  - "stcgal 1.6 Documentation（STC89/STC15/STC8 下载协议，2026-12 核验）"
---

# 8051 工具链与下载 引脚映射速查表：中断优先级寄存器与抢占（uCsim s51 仿真 · R06-004）

> **适用型号/版本**：8051 工具链与下载（代表：uCsim s51 仿真）｜ **SDK/工具链**：SDCC 4.4.0 / Keil C51 9.61 / STC-ISP v6.9x / stcgal 1.6 / uCsim ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-004 ｜ **本页**：R06-004-mcs51-toolchain-pinout-interrupt

## 适用范围与版本

- 适用型号：uCsim s51 仿真（本页 R06-004-mcs51-toolchain-pinout-interrupt）
- 芯片/内核：经典 8051 / STC89 / STC15 / STC8（本页 R06-004-mcs51-toolchain-pinout-interrupt）
- 存储与 SDK：按目标芯片 Flash/SRAM/EEPROM；SDCC 4.4.0 / Keil C51 9.61 / STC-ISP v6.9x / stcgal 1.6 / uCsim（本页 R06-004-mcs51-toolchain-pinout-interrupt）
- 文档版本：SDCC 4.4.0 User Manual / Keil C51 User's Guide / STC-ISP v6.9x 说明（本页 R06-004-mcs51-toolchain-pinout-interrupt）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 中断优先级与响应：中断优先级寄存器与抢占（本页 R06-004-mcs51-toolchain-pinout-interrupt）
- 能力口径：8051 工具链与下载 的 中断优先级与响应 口径：前后台/协作式调度或 Keil RTX51 Tiny（资源受限；不适合直接套用大型 RTOS）；8051 工具链页面：中断优先级寄存器（IP/IPH 等）按目标芯片头文件与手册配置，经典 2 级、STC15/STC8 4 级；定时器初值按机器周期计算：经典 12T 下 1 机器周期=12/Fosc，STC15/STC8 可选 1T/6T/12T（按手册与 AUXR 配置）；RTX51 Tiny 节拍按 Keil 配置；经典 8051 无内置看门狗；STC89/STC15/STC8 使用 WDT_CONTR（按型号手册与下载选项）；时钟基线 按目标芯片（11.0592 MHz/12 MHz/内部 IRC）（本页 R06-004-mcs51-toolchain-pinout-interrupt）
- 表型/平台组：引脚映射（mcs51 / mcs51-toolchain）（本页 R06-004-mcs51-toolchain-pinout-interrupt）
- 核验日期：2026-12-17（本页 R06-004-mcs51-toolchain-pinout-interrupt）
- 本页编号：R06-004-mcs51-toolchain-pinout-interrupt

## 12 个核心要点

1. **主题定位与适用范围｜中断优先级寄存器与抢占**：8051 工具链与下载（适用 uCsim s51 仿真）采用 SDCC 4.4.0，本页聚焦「中断优先级寄存器与抢占」（中断优先级与响应，核心关键词 中断优先级），核验日期 2026-12-17，本表编号 R06-004-mcs51-toolchain-pinout-interrupt；同页交叉比对 RTOS、中断优先级、时钟、看门狗与调度五类实时主题的引脚/调试、控制器/寄存器、API/命令、错误与边界；硬件与 SDK/RTOS 版本以 SDCC 4.4.0 User Manual 与页首为准（本表 R06-004-mcs51-toolchain-pinout-interrupt）。
2. **中断优先级与响应 实例与能力口径**：中断体系：工具链需匹配芯片头文件/寄存器定义；SDCC 用 __sfr/__sbit 定义 SFR 与位，中断函数用 `void isr(void) __interrupt(0)` 语法并加 `__using(1)` 指定工作寄存器组；Keil C51 用 `sfr`/`sbit` 与 `interrupt 0 using 1`；链接后向量地址由启动代码/中断序号决定； 8051 工具链页面：中断优先级寄存器（IP/IPH 等）按目标芯片头文件与手册设置，经典 2 级、STC15/STC8 4 级；进入中断后硬件清相应标志位（部分需软件清），中断向量地址固定；同一优先级内按自然查询顺序处理，不能抢占； 本表焦点资源 `串口 RXD/TXD（中断接收/发送）` 与 `TMOD/THx/TLx/TFx（定时器中断）` 用于「中断优先级寄存器与抢占」的最小复验；8051 工具链与下载 的 中断优先级与响应 口径：前后台/协作式调度或 Keil RTX51 Tiny（资源受限；不适合直接套用大型 RTOS）；8051 工具链页面：中断优先级寄存器（IP/IPH 等）按目标芯片头文件与手册设置，经典 2 级、STC15/STC8 4 级；定时器初值按机器周期计算：经典 12T 下 1 机器周期=12/Fosc，STC15/STC8 可选 1T/6T/12T（按手册与 AUXR 设置）；RTX51 Tiny 节拍按 Keil 设置；经典 8051 无内置看门狗；STC89/STC15/STC8 运用 WDT_CONTR（按型号手册与下载选项）；时钟基线 按目标芯片（11.0592 MHz/12 MHz/内部 IRC）；同系列相邻型号或变体的 RTOS 支持、优先级位数与时钟/看门狗资源可能不同，禁止只凭引脚兼容套用初始化代码（本表 R06-004-mcs51-toolchain-pinout-interrupt）。
3. **引脚、调试接口与时钟/复位约束｜中断优先级寄存器与抢占**：串口 RXD/TXD（中断接收/发送）；逻辑分析仪测试点（ISR 入口翻转 P1.0 测响应）；下载器电平 5 V 或 3.3 V 与目标板一致（TX/RX 交叉，共地）；调试探针（SWD/JTAG/ISP/SBW）需共地并比对电平，复位/启动引脚不可被外设强拉，时钟晶振靠近芯片放置并比对负载电容与起振时间（本篇 R06-004-mcs51-toolchain-pinout-interrupt）。
4. **控制器/寄存器/接口设定顺序｜中断优先级寄存器与抢占**：SCON（RI/TI 串口中断标志，需软件清零）；TMOD/THx/TLx/TFx（定时器中断）；本型号中断使能/优先级寄存器（按数据手册比对）；按「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」顺序初始化并逐项回读状态；位域、复位值和保留位以 SDCC 4.4.0 User Manual 与 SDK 头文件比对（本表 R06-004-mcs51-toolchain-pinout-interrupt）。
5. **API/命令与工具链调用｜中断优先级寄存器与抢占**：IP = ...; 优先级设置；EA=0/EA=1 临界区保护（按厂商扩展）；代表性命令 `makebin -p firmware.ihx firmware.bin`；以 SDCC 4.4.0 的返回值/错误码与日志判定每一步，阻塞调用设超时，ISR 只调用允许的 FromISR/中断安全 API，命令选项以相应版本 --help 与官方文档比对（本篇 R06-004-mcs51-toolchain-pinout-interrupt）。
6. **对照表、查验卡与示例向量采用方法**：主对照表给出 5 个场景行，查验卡记录 本型号中断使能/优先级寄存器（按数据手册查验）、EA=0/EA=1 临界区保护（按厂商扩展） 与定位码，快照表列出 10 组引脚/寄存器/API/错误/命令组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）；按 R06-004-mcs51-toolchain-pinout-interrupt 顺序先查验适用型号/版本，再做最小复现并回填实测数据（本篇 R06-004-mcs51-toolchain-pinout-interrupt）。
7. **五类实时主题交叉查验**：除本域 中断优先级与响应（中断优先级）外，同页还需查验 RTOS 内核与并发（RTOS）：通常运用前后台/协作式调度（主循环状态机 + 定时器节拍标志）或 Keil RTX51 Tiny（任务数/栈/代码尺寸受 RAM/ROM 限制），FreeRTOS 等大型 RTOS…；时钟树与定时源（时钟）：时钟：按目标芯片（11.0592 MHz/12 MHz/内部 IRC），经典 8051 为 12T，STC 系列可选 1T/6T/12T（按手册与下载选项），定时器计数频率由时钟模…；看门狗与复位安全（看门狗）：8051 工具链页面：看门狗设置与芯片/下载选项相关——经典 8051 无内置 WDT，STC89/STC15/STC8 运用 WDT_CONTR（STC-ISP 可设下载选项），…；调度与实时性（调度）：的调度以单核前后台为主：定时器节拍中断置标志，主循环按时间片轮询/状态机执行，若运用 RTX51 Tiny 则为协作/时间片任务调度（按 Keil 设置），任务切换由定时器中断驱动…；这些主题共享时钟源、中断优先级、栈/堆、看门狗与调度周期，改一个分频、优先级或任务拆分时要同步回归其余主题并记录版本差异（本表 R06-004-mcs51-toolchain-pinout-interrupt）。
8. **调试探针、仪器与接线/保护**：USB-TTL 串口下载器（STC 冷启动下载或 AT89 ISP 编程器，TX/RX 交叉共地）；逻辑分析仪（测定时器溢出、中断响应与 WDT 复位）；按键 + LED 实验（P1/P2 普通 IO，P0 开漏需上拉排阻）；接线前复核电平（5V↔3.3V 电平转换/分压）、TX/RX 交叉、SWD/调试引脚保留、共地与去耦，示波器/逻辑分析仪探头接地夹最短，测中断/任务切换抖动时用 GPIO 翻转作为时间标记（本篇 R06-004-mcs51-toolchain-pinout-interrupt）。
9. **错误码与现场定位｜中断优先级寄存器与抢占**：stcgal: ERROR: Failed to communicate with the MCU（未冷启动/TX/RX 未交叉/波特率过高）；stcgal: No response, check wiring（P3.0/P3.1 接反或未共地）；中断不进（EA=0、使能位未置、触发方式/引脚复用错）；先保留完整日志/错误码/复位原因/寄存器读回与时间戳，再对照 `本型号中断使能/优先级寄存器（按数据手册复核）` 和 `stcgal -P stc89 -p /dev/ttyUSB0 firmware.hex` 的输出，区分供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗四类原因；修复后用同一最小用例回归（本篇 R06-004-mcs51-toolchain-pinout-interrupt）。
10. **边界条件、版本与低功耗/安全约束**：8051 工具链与下载 的中断优先级数量与寄存器按本型号区分：工具链页面按目标芯片手册设定 2 级或 4 级优先级，同优先级按自然顺序轮询且不可抢占；ISR 中应手动清除须软件清零的标志（如串口 RI/TI）；低功耗场景比对睡眠模式、唤醒源、时钟关断、调试器漏电与看门狗计数，实时性结论需记录测试时长、CPU 频率、负载与温度；安全/量产场景禁用不必要调试接口与默认口令，升级 SDK 或手册版本后重新复验 本型号中断使能/优先级寄存器（按数据手册比对） 与 EA=0/EA=1 临界区保护（按厂商扩展）（本篇 R06-004-mcs51-toolchain-pinout-interrupt）。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先查验 8051 工具链与下载 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例复验； 迁移前按「引脚/调试/电平 → 时钟/中断优先级 → RTOS API/寄存器 → 看门狗/错误码 → 调度/实时性回归」建立对照表，比对 8051 工具链与下载 与目标平台的 中断优先级与响应 能力口径，先跑通最小任务/中断/定时/看门狗用例，再逐项复验周期抖动、栈水位与低功耗；差异与复验清单见跨平台速查表入口（本表 R06-004-mcs51-toolchain-pinout-interrupt）。
12. **来源、核验日期与口径边界**：核验日期 2026-12-17，本篇编号 R06-004-mcs51-toolchain-pinout-interrupt；依据 Keil C51 uVision User's Guide（C51 编译器/存储器模型/中断） 与 STC-ISP v6.9x User Guide 与 STC-ISP 下载协议，并对照 SDCC 4.4.0 User Manual 与 SDCC 4.4.0 相应版本文档；未在官方手册/勘误/SDK/RTOS 文档核到的寄存器、优先级、超时、延迟或吞吐结论不得直接用于量产签核；实板测量须记录板卡版本、供电、时钟源、固件/SDK 版本、环境与仪器条件（本篇 R06-004-mcs51-toolchain-pinout-interrupt）。

## 对照表

| 功能/场景 | 引脚/调试/中断信号（本表焦点） | 复用/电平/时钟约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 调试/烧录引脚（中断优先级寄存器与抢占） | 串口 RXD/TXD（中断接收/发送） | SWD/JTAG/ISP/SBW 与复位/BOOT 保留、共地与电平核对；8051 工具链与下载 的中断优先级数量与寄存器按本型号区分：工具链页面按目标芯片手册配置 2 级或 4 级优先级，同优先级按自然顺序轮询且不可抢占 | 按 SDCC 4.4.0 User Manual 与 uCsim s51 仿真 核对；查 SCON（RI/TI 串口中断标志，需软件清零） / stcgal: ERROR: Failed to communicate with the MCU（未冷启动/TX/RX 未交叉/波特率过高） |
| 中断/GPIO 输入引脚（中断优先级寄存器与抢占） | 逻辑分析仪测试点（ISR 入口翻转 P1.0 测响应） | 边沿触发、上下拉、去抖与中断向量/优先级；ISR 中应手动清除需要软件清零的标志（如串口 RI/TI） | 按 SDCC 4.4.0 User Manual 与 uCsim s51 仿真 核对；查 TMOD/THx/TLx/TFx（定时器中断） / stcgal: No response, check wiring（P3.0/P3.1 接反或未共地） |
| 时钟/晶振/定时引脚（中断优先级寄存器与抢占） | USB-TTL TX → 单片机 P3.0(RXD) | 主晶振/32 kHz/RTC 时钟、负载电容与 MCO/测试点；共享变量需用 EA=0/EA=1 临界区或单字节原子访问保护 | 按 SDCC 4.4.0 User Manual 与 uCsim s51 仿真 核对；查 本型号中断使能/优先级寄存器（按数据手册核对） / 中断不进（EA=0、使能位未置、触发方式/引脚复用错） |
| 供电/去耦/电平引脚（中断优先级寄存器与抢占） | USB-TTL RX → 单片机 P3.1(TXD) | 3.3V/5V 电平转换、10uF+100nF 去耦与复位电路；扩展型号的中断向量与使能位请以对应数据手册为准 | 按 SDCC 4.4.0 User Manual 与 uCsim s51 仿真 核对；查 IE（EA/EX0/ET0/EX1/ET1/ES/ET2，按型号） / 中断反复进入（串口 RI/TI 或定时器 TF 标志未软件清） |
| 测量/心跳/逻辑分析仪测试点（中断优先级寄存器与抢占） | STC8H8K64U USB D-/D+（P3.0/P3.1） | GPIO 翻转标记任务/中断时序，探头最短接地；8051 工具链与下载 的中断优先级数量与寄存器按本型号区分：工具链页面按目标芯片手册配置 2 级或 4 级优先级，同优先级按自然顺序轮询且不可抢占 | 按 SDCC 4.4.0 User Manual 与 uCsim s51 仿真 核对；查 TCON（IT0/IT1 触发方式、IE0/IE1/TF0/TF1/TR0/TR1） / 高优先级中断内重入/共享变量被破坏 |

## 命令 / 代码片段

```c
// SDCC 4.4.0 · 8051 工具链与下载 · uCsim s51 仿真 · R06-004 | SFR/时钟按具体型号手册
// 主题: 中断优先级寄存器与抢占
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

本篇面向 8051 工具链与下载（uCsim s51 仿真）的「中断优先级寄存器与抢占」场景，先锁定焦点接口 本型号中断使能/优先级寄存器（按数据手册比对） 与 EA=0/EA=1 临界区保护（按厂商扩展），再按对照表规划引脚/调试、中断优先级、时钟、API/命令、看门狗与调度复验点（本篇 R06-004-mcs51-toolchain-pinout-interrupt）。 迁移到同系列相邻型号或其他平台前，先比对 8051 工具链与下载 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例复验；宜先按适用范围与版本比对数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小复验；R06-004 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R06-004-mcs51-toolchain-pinout-interrupt）。

## 易错点与边界条件

- stcgal: ERROR: Failed to communicate with the MCU（未冷启动/TX/RX 未交叉/波特率过高）（本表 R06-004-mcs51-toolchain-pinout-interrupt 观察项）。
- stcgal: No response, check wiring（P3.0/P3.1 接反或未共地）（本表 R06-004-mcs51-toolchain-pinout-interrupt 观察项）。
- 中断不进（EA=0、使能位未置、触发方式/引脚复用错）（本表 R06-004-mcs51-toolchain-pinout-interrupt 观察项）。
- 电气边界：下载器电平 5 V 或 3.3 V 与目标板一致（TX/RX 交叉，共地），焦点 本型号中断使能/优先级寄存器（按数据手册查验） 的驱动能力、上下拉、耐压与复位/启动约束按本表数据手册查验，实板异常先断电量测再上电（本表 R06-004-mcs51-toolchain-pinout-interrupt）。
- 版本边界：R06-004-mcs51-toolchain-pinout-interrupt 以 SDCC 4.4.0 为基线；寄存器/API/命令/RTOS 设定在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本篇 R06-004-mcs51-toolchain-pinout-interrupt）。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 8051 工具链与下载 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例验证；本页 R06-004-mcs51-toolchain-pinout-interrupt 迁移前先核对「中断优先级寄存器与抢占」涉及的 RTOS/中断优先级/时钟/看门狗/调度引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 本型号中断使能/优先级寄存器（按数据手册核对） 与 EA=0/EA=1 临界区保护（按厂商扩展）），先跑最小任务/中断/定时/看门狗与日志验证，再逐项验证周期抖动、栈水位与低功耗；差异对照见相关跨平台速查表。

## R06 RTOS/中断/时钟实作任务单（R06-004）

- 任务 A（uCsim s51 仿真）：围绕「中断优先级寄存器与抢占」在 本型号中断使能/优先级寄存器（按数据手册复核） 上搭建最小复验，记录 `sdcc --version` 的输出，并复核 `TMOD/THx/TLx/TFx（定时器中断）` 的读回值（R06-004-mcs51-toolchain-pinout-interrupt）。
- 任务 B：以 EA=0/EA=1 临界区保护（按厂商扩展） 作交叉查验，对照 `本型号中断使能/优先级寄存器（按数据手册比对）` 与 `INT0（P3.2）/ INT1（P3.3）外部中断输入` 查验时钟/电平/中断优先级/看门狗状态标志，记录 R06-004 实测数据与日志（R06-004-mcs51-toolchain-pinout-interrupt）。
- 任务 C：构造「扩展优先级位设置错误导致抢占关系与预期相反」边界场景，按本表定位步骤排查并用 `packihx firmware.ihx > firmware.hex` 复验，保留修改前后寄存器/日志/波形截图（R06-004-mcs51-toolchain-pinout-interrupt）。
- 验收记录：型号 uCsim s51 仿真｜SDK SDCC 4.4.0｜文档 SDCC 4.4.0 User Manual｜主题：中断优先级与响应（交叉五类）｜R06-004｜本篇 R06-004-mcs51-toolchain-pinout-interrupt｜核验人/日期：______。

```bash
# R06-004 复核命令单 | 8051 工具链与下载 | uCsim s51 仿真
# 主题: 中断优先级寄存器与抢占 | 域: 中断优先级与响应 | 焦点: 本型号中断使能/优先级寄存器（按数据手册核对）
stcgal -P stc89 -p /dev/ttyUSB0 firmware.hex
stcgal -P stc15 -p /dev/ttyUSB0 -b 115200 firmware.hex
sdcc --version
sdcc -mmcs51 --model-large -o firmware.ihx main.c
echo 'verify R06-004 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | USB-TTL RX → 单片机 P3.1(TXD)；INT0（P3.2）/ INT1（P3.3）外部中断输入 | SCON（RI/TI 串口中断标志，需软件清零） / 串口 RXD/TXD（中断接收/发送） 的复用、电平、调试口与时钟约束 | R06-004-P275 |
| RTOS/中断/时钟配置（示例） | 优先级示例 5；tick 示例 2 ms；超时示例 2592 ms | IE（EA/EX0/ET0/EX1/ET1/ES/ET2，按型号） / IP / IPH / IP2H（中断优先级，按型号）；示例位域 0x28，按 SDCC 4.4.0 User Manual 读回 | R06-004-R539 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 1798 ms；栈/队列深度示例 10 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-004-T359 |
| 保护/恢复与错误项 | 错误示例：高优先级中断内重入/共享变量被破坏；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-004-E053 |
| 复核命令与证据 | `sdcc --version` | uCsim s51 仿真；保留日志/波形/寄存器读回与版本 | R06-004-C617 |

- 本页核对顺序：USB-TTL RX → 单片机 P3.1(TXD) → IE（EA/EX0/ET0/EX1/ET1/ES/ET2，按型号） → 高优先级中断内重入/共享变量被破坏 → `sdcc --version`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-004-mcs51-toolchain-pinout-interrupt）。
- 本页唯一编号：R06-004-mcs51-toolchain-pinout-interrupt-1993；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 串口 RXD/TXD（中断接收/发送）（本页 R06-004-mcs51-toolchain-pinout-interrupt）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（中断优先级与响应） | USB-TTL RX → 单片机 P3.1(TXD) | IE（EA/EX0/ET0/EX1/ET1/ES/ET2，按型号） | IP = ...; 优先级设置 | 中断不进（EA=0、使能位未置、触发方式/引脚复用错） | `sdcc --version` | R06-004-mcs51-toolchain-pinout-interrupt-S1-0025 |
| 快照 2（中断优先级与响应） | STC8H8K64U USB D-/D+（P3.0/P3.1） | TCON（IT0/IT1 触发方式、IE0/IE1/TF0/TF1/TR0/TR1） | EA=0/EA=1 临界区保护（按厂商扩展） | 中断反复进入（串口 RI/TI 或定时器 TF 标志未软件清） | `sdcc -mmcs51 --model-large -o firmware.ihx main.c` | R06-004-mcs51-toolchain-pinout-interrupt-S2-0411 |
| 快照 3（中断优先级与响应） | INT0（P3.2）/ INT1（P3.3）外部中断输入 | IP / IPH / IP2H（中断优先级，按型号） | void int0_isr(void) interrupt 0 | 高优先级中断内重入/共享变量被破坏 | `packihx firmware.ihx > firmware.hex` | R06-004-mcs51-toolchain-pinout-interrupt-S3-9449 |
| 快照 4（中断优先级与响应） | 定时器溢出/比较输出引脚（按型号 P1/P2 复用） | SCON（RI/TI 串口中断标志，需软件清零） | void timer0_isr(void) interrupt 1 | 中断函数 interrupt 号写错导致跳错向量 | `makebin -p firmware.ihx firmware.bin` | R06-004-mcs51-toolchain-pinout-interrupt-S4-9009 |
| 快照 5（中断优先级与响应） | 串口 RXD/TXD（中断接收/发送） | TMOD/THx/TLx/TFx（定时器中断） | void uart_isr(void) interrupt 4 | 扩展优先级位配置错误导致抢占关系与预期相反 | `stcgal -P stc89 -p /dev/ttyUSB0 firmware.hex` | R06-004-mcs51-toolchain-pinout-interrupt-S5-2819 |
| 快照 6（中断优先级与响应） | 逻辑分析仪测试点（ISR 入口翻转 P1.0 测响应） | 本型号中断使能/优先级寄存器（按数据手册核对） | IT0 = 1; EX0 = 1; EA = 1; | stcgal: ERROR: Failed to communicate with the MCU（未冷启动/TX/RX 未交叉/波特率过高） | `stcgal -P stc15 -p /dev/ttyUSB0 -b 115200 firmware.hex` | R06-004-mcs51-toolchain-pinout-interrupt-S6-3545 |
| 快照 7（中断优先级与响应） | USB-TTL TX → 单片机 P3.0(RXD) | IE（EA/EX0/ET0/EX1/ET1/ES/ET2，按型号） | RI = 0; TI = 0;（串口标志软件清零） | stcgal: No response, check wiring（P3.0/P3.1 接反或未共地） | `sdcc --version` | R06-004-mcs51-toolchain-pinout-interrupt-S7-0699 |
| 快照 8（中断优先级与响应） | USB-TTL RX → 单片机 P3.1(TXD) | TCON（IT0/IT1 触发方式、IE0/IE1/TF0/TF1/TR0/TR1） | IP = ...; 优先级设置 | 中断不进（EA=0、使能位未置、触发方式/引脚复用错） | `sdcc -mmcs51 --model-large -o firmware.ihx main.c` | R06-004-mcs51-toolchain-pinout-interrupt-S8-8219 |
| 快照 9（中断优先级与响应） | STC8H8K64U USB D-/D+（P3.0/P3.1） | IP / IPH / IP2H（中断优先级，按型号） | EA=0/EA=1 临界区保护（按厂商扩展） | 中断反复进入（串口 RI/TI 或定时器 TF 标志未软件清） | `packihx firmware.ihx > firmware.hex` | R06-004-mcs51-toolchain-pinout-interrupt-S9-5215 |
| 快照 10（中断优先级与响应） | INT0（P3.2）/ INT1（P3.3）外部中断输入 | SCON（RI/TI 串口中断标志，需软件清零） | void int0_isr(void) interrupt 0 | 高优先级中断内重入/共享变量被破坏 | `makebin -p firmware.ihx firmware.bin` | R06-004-mcs51-toolchain-pinout-interrupt-S10-2484 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `IRQ=EXTI11 PRIO=3 GROUP=NVIC_3 LAT=26us FLAGS=0xF5` | 中断源/优先级/分组/延迟/标志记录模板 | R06-004-V387 |
| V2 | `IRQ=EXTI2 PRIO=10 GROUP=NVIC_3 LAT=18us FLAGS=0x5E` | 中断源/优先级/分组/延迟/标志记录模板 | R06-004-V304 |
| V3 | `IRQ=EXTI7 PRIO=6 GROUP=NVIC_3 LAT=47us FLAGS=0x48` | 中断源/优先级/分组/延迟/标志记录模板 | R06-004-V532 |
| V4 | `IRQ=EXTI15 PRIO=4 GROUP=NVIC_2 LAT=13us FLAGS=0xAE` | 中断源/优先级/分组/延迟/标志记录模板 | R06-004-V828 |
| V5 | `IRQ=EXTI15 PRIO=3 GROUP=NVIC_2 LAT=37us FLAGS=0xC9` | 中断源/优先级/分组/延迟/标志记录模板 | R06-004-V807 |
| V6 | `IRQ=EXTI6 PRIO=9 GROUP=NVIC_0 LAT=8us FLAGS=0x6B` | 中断源/优先级/分组/延迟/标志记录模板 | R06-004-V521 |
| V7 | `IRQ=EXTI14 PRIO=3 GROUP=NVIC_1 LAT=9us FLAGS=0x2E` | 中断源/优先级/分组/延迟/标志记录模板 | R06-004-V259 |
| V8 | `IRQ=EXTI4 PRIO=2 GROUP=NVIC_2 LAT=30us FLAGS=0x67` | 中断源/优先级/分组/延迟/标志记录模板 | R06-004-V190 |
| V9 | `IRQ=EXTI1 PRIO=9 GROUP=NVIC_3 LAT=34us FLAGS=0xBB` | 中断源/优先级/分组/延迟/标志记录模板 | R06-004-V829 |
| V10 | `IRQ=EXTI10 PRIO=12 GROUP=NVIC_1 LAT=42us FLAGS=0x60` | 中断源/优先级/分组/延迟/标志记录模板 | R06-004-V403 |

## 来源与口径

- SDCC 4.4.0 User Manual（mcs51 编译/链接/__sfr/__interrupt）
- Keil C51 uVision User's Guide（C51 编译器/存储器模型/中断）
- STC-ISP v6.9x User Guide 与 STC-ISP 下载协议
- stcgal 1.6 Documentation（STC89/STC15/STC8 下载协议，2026-12 核验）

- 口径说明（R06-004-mcs51-toolchain-pinout-interrupt）：适用 uCsim s51 仿真，主题「中断优先级寄存器与抢占」，域 中断优先级与响应 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-005（同系列同表型）](./r06-mcs51-toolchain-pinout-005.md)
- [上一轮同类速查表 R05](./r05-mcs51-toolchain-pinout-004.md)
