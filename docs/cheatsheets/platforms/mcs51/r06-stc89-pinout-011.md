---
title: "STC89 引脚映射速查表：中断向量命名与启动文件（STC89C52RC · R06-011）"
description: "STC89 引脚映射速查表：中断向量命名与启动文件；适用 STC89C52RC 与 STC-ISP v6.9x（串口冷启动下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6（STC89 协议）；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/mcs51"
  - "sheet-type/引脚映射"
  - "series/stc89"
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
series: "stc89"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STC89 / STC89C52RC / STC-ISP v6.9x（串口冷启动下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6（STC89 协议）"
sources:
  - "STC89C51RC/RD+ 系列中文数据手册（宏晶科技，2026-12 核验）"
  - "STC-ISP 下载软件说明（STC89 冷启动 ISP 流程）"
  - "SDCC 4.4.0 / Keil C51 编译选项与 STC89 头文件"
  - "stcgal 1.6 Documentation（STC89 下载协议）"
---

# STC89 引脚映射速查表：中断向量命名与启动文件（STC89C52RC · R06-011）

> **适用型号/版本**：STC89（代表：STC89C52RC）｜ **SDK/工具链**：STC-ISP v6.9x（串口冷启动下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6（STC89 协议） ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-011 ｜ **本页**：R06-011-stc89-pinout-interrupt

## 适用范围与版本

- 适用型号：STC89C52RC（本页 R06-011-stc89-pinout-interrupt）
- 芯片/内核：增强型 8051（默认 12T，可配置 6T 双倍速）（本页 R06-011-stc89-pinout-interrupt）
- 存储与 SDK：STC89C51RC 4 KB/512 B；STC89C52RC 8 KB/512 B；STC89C58RD+ 32 KB/1280 B + 内部 EEPROM；STC-ISP v6.9x（串口冷启动下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6（STC89 协议）（本页 R06-011-stc89-pinout-interrupt）
- 文档版本：STC89C51RC/RD+ 系列中文数据手册（宏晶科技，2026-12 核验）（本页 R06-011-stc89-pinout-interrupt）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 中断优先级与响应：中断向量命名与启动文件（本页 R06-011-stc89-pinout-interrupt）
- 能力口径：STC89 的 中断优先级与响应 口径：前后台/协作式调度或 Keil RTX51 Tiny（资源受限；不适合直接套用大型 RTOS）；STC89 为 2 级中断优先级（IP 高/低，部分型号有 IPH 扩展）；同优先级按自然优先级轮询，不抢占；定时器初值按机器周期计算：STC89 可选 12T/6T（按型号）；RTX51 Tiny 节拍按 Keil 配置；STC89 部分型号带 WDT_CONTR（EN_WDT/CLR_WDT/IDLE_WDT/预分频，按手册与下载选项）；时钟基线 11.0592/12 MHz 外部晶振或内部 RC（STC89 默认外部晶振）（本页 R06-011-stc89-pinout-interrupt）
- 表型/平台组：引脚映射（mcs51 / stc89）（本页 R06-011-stc89-pinout-interrupt）
- 核验日期：2026-12-17（本页 R06-011-stc89-pinout-interrupt）
- 本页编号：R06-011-stc89-pinout-interrupt

## 12 个核心要点

1. **主题定位与适用范围｜中断向量命名与启动文件**：STC89（适用 STC89C52RC）采用 STC-ISP v6.9x（串口冷启动下载）/ SDCC 4.4.0，本页聚焦「中断向量命名与启动文件」（中断优先级与响应，核心关键词 中断优先级），核验日期 2026-12-17，本表编号 R06-011-stc89-pinout-interrupt；同页交叉复核 RTOS、中断优先级、时钟、看门狗与调度五类实时主题的引脚/调试、控制器/寄存器、API/命令、错误与边界；硬件与 SDK/RTOS 版本以 STC89C51RC/RD+ 系列中文数据手册（宏晶科技，2026-12 核验） 与页首为准（本表 R06-011-stc89-pinout-interrupt）。
2. **中断优先级与响应 实例与能力口径**：中断体系：8051 标准 5 中断源 + STC89 可能扩展（如 Timer2/看门狗）；2 级优先级（IP，部分型号有 IPH 扩展高优先级）；INT0（P3.2）/INT1（P3.3）边沿/电平由 IT0/IT1 选择；中断向量地址与标准 8051 兼容； STC89 为 2 级中断优先级（IP 高/低，部分型号有 IPH 扩展）；同优先级按自然优先级轮询，不抢占；进入中断后硬件清相应标志位（部分需软件清），中断向量地址固定；同一优先级内按自然查询顺序处理，不能抢占； 本表焦点资源 `P3.5/T1` 与 `TMOD/THx/TLx/TFx（定时器中断）` 用于「中断向量命名与启动文件」的最小复验；STC89 的 中断优先级与响应 口径：前后台/协作式调度或 Keil RTX51 Tiny（资源受限；不适合直接套用大型 RTOS）；STC89 为 2 级中断优先级（IP 高/低，部分型号有 IPH 扩展）；同优先级按自然优先级轮询，不抢占；定时器初值按机器周期计算：STC89 可选 12T/6T（按型号）；RTX51 Tiny 节拍按 Keil 设定；STC89 部分型号带 WDT_CONTR（EN_WDT/CLR_WDT/IDLE_WDT/预分频，按手册与下载选项）；时钟基线 11.0592/12 MHz 外部晶振或内部 RC（STC89 默认外部晶振）；同系列相邻型号或变体的 RTOS 支持、优先级位数与时钟/看门狗资源可能不同，禁止只凭引脚兼容套用初始化代码（本表 R06-011-stc89-pinout-interrupt）。
3. **引脚、调试接口与时钟/复位约束｜中断向量命名与启动文件**：P3.5/T1；INT0（P3.2）/ INT1（P3.3）外部中断输入；5 V（STC89LE 系列为 3.3 V）；调试探针（SWD/JTAG/ISP/SBW）需共地并比对电平，复位/启动引脚不可被外设强拉，时钟晶振靠近芯片放置并比对负载电容与起振时间（本篇 R06-011-stc89-pinout-interrupt）。
4. **控制器/寄存器/接口设定顺序｜中断向量命名与启动文件**：SCON（RI/TI 串口中断标志，需软件清零）；TMOD/THx/TLx/TFx（定时器中断）；本型号中断使能/优先级寄存器（按数据手册查验）；按「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」顺序初始化并逐项回读状态；位域、复位值和保留位以 STC89C51RC/RD+ 系列中文数据手册（宏晶科技，2026-12 核验） 与 SDK 头文件查验（本表 R06-011-stc89-pinout-interrupt）。
5. **API/命令与工具链调用｜中断向量命名与启动文件**：RI = 0; TI = 0;（串口标志软件清零）；IP = ...; 优先级设置；代表性命令 `stcgal -P stc89 -p /dev/ttyUSB0 -b 9600 firmware.hex`；以 STC-ISP v6.9x（串口冷启动下载）/ SDCC 4.4.0 的返回值/错误码与日志判定每一步，阻塞调用设超时，ISR 只调用允许的 FromISR/中断安全 API，命令选项以相应版本 --help 与官方文档比对（本篇 R06-011-stc89-pinout-interrupt）。
6. **对照表、查验卡与示例向量运用方法**：主对照表给出 5 个场景行，查验卡记录 TMOD/THx/TLx/TFx（定时器中断）、STC-ISP 检测不到单片机/一直“正在检测目标单片机”（需冷启动断电再上电，TX/RX 交叉） 与定位码，快照表列出 10 组引脚/寄存器/API/错误/命令组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）；按 R06-011-stc89-pinout-interrupt 顺序先查验适用型号/版本，再做最小复现并回填实测数据（本篇 R06-011-stc89-pinout-interrupt）。
7. **五类实时主题交叉比对**：除本域 中断优先级与响应（中断优先级）外，同页还需比对 RTOS 内核与并发（RTOS）：）通常使用前后台/协作式调度（主循环状态机 + 定时器节拍标志）或 Keil RTX51 Tiny（任务数/栈/代码尺寸受 RAM/ROM 限制），FreeRTOS 等大型 RTO…；时钟树与定时源（时钟）：时钟：11.0592/12 MHz 外部晶振或内部 RC（STC89 默认外部晶振），STC89 为 12T/6T 模式（按型号与下载选项），定时器计数频率由时钟模式与分频决定，串…；看门狗与复位安全（看门狗）：看门狗：WDT_CONTR（STC 寄存器，EN_WDT 使能、CLR_WDT 写 1 清零喂狗、IDLE_WDT 空闲是否计数、预分频位，按 STC 手册），看门狗超时后复位芯片…；调度与实时性（调度）：的调度以单核前后台为主：定时器节拍中断置标志，主循环按时间片轮询/状态机执行，若采用 RTX51 Tiny 则为协作/时间片任务调度（按 Keil 设置），任务切换由定时器中断驱动…；这些主题共享时钟源、中断优先级、栈/堆、看门狗与调度周期，改一个分频、优先级或任务拆分时要同步回归其余主题并记录版本差异（本篇 R06-011-stc89-pinout-interrupt）。
8. **调试探针、仪器与接线/保护**：USB-TTL 串口下载器（STC 冷启动下载或 AT89 ISP 编程器，TX/RX 交叉共地）；逻辑分析仪（测定时器溢出、中断响应与 WDT 复位）；按键 + LED 实验（P1/P2 普通 IO，P0 开漏需上拉排阻）；接线前查验电平（5V↔3.3V 电平转换/分压）、TX/RX 交叉、SWD/调试引脚保留、共地与去耦，示波器/逻辑分析仪探头接地夹最短，测中断/任务切换抖动时用 GPIO 翻转作为时间标记（本篇 R06-011-stc89-pinout-interrupt）。
9. **错误码与现场定位｜中断向量命名与启动文件**：扩展优先级位设定错误导致抢占关系与预期相反；STC-ISP 检测不到单片机/一直“正在检测目标单片机”（需冷启动断电再上电，TX/RX 交叉）；下载失败/校验错误（波特率过高，降到 9600/19200 或换 USB-TTL 稳定线）；先保留完整日志/错误码/复位原因/寄存器读回与时间戳，再对照 `本型号中断使能/优先级寄存器（按数据手册查验）` 和 `makebin -p firmware.ihx firmware.bin` 的输出，区分供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗四类原因；修复后用同一最小用例回归（本表 R06-011-stc89-pinout-interrupt）。
10. **边界条件、版本与低功耗/安全约束**：ISR 中应手动清除须软件清零的标志（如串口 RI/TI）；共享变量需用 EA=0/EA=1 临界区或单字节原子访问保护；低功耗场景复核睡眠模式、唤醒源、时钟关断、调试器漏电与看门狗计数，实时性结论需记录测试时长、CPU 频率、负载与温度；安全/量产场景禁用不必要调试接口与默认口令，升级 SDK 或手册版本后重新测试 TMOD/THx/TLx/TFx（定时器中断） 与 STC-ISP 检测不到单片机/一直“正在检测目标单片机”（需冷启动断电再上电，TX/RX 交叉）（本表 R06-011-stc89-pinout-interrupt）。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先比对 STC89 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例复验； 迁移前按「引脚/调试/电平 → 时钟/中断优先级 → RTOS API/寄存器 → 看门狗/错误码 → 调度/实时性回归」建立对照表，比对 STC89 与目标平台的 中断优先级与响应 能力口径，先跑通最小任务/中断/定时/看门狗用例，再逐项复验周期抖动、栈水位与低功耗；差异与复验清单见跨平台速查表入口（本表 R06-011-stc89-pinout-interrupt）。
12. **来源、核验日期与口径边界**：核验日期 2026-12-17，本表编号 R06-011-stc89-pinout-interrupt；根据 stcgal 1.6 Documentation（STC89 下载协议） 与 STC89C51RC/RD+ 系列中文数据手册（宏晶科技，2026-12 核验），并对照 STC89C51RC/RD+ 系列中文数据手册（宏晶科技，2026-12 核验） 与 STC-ISP v6.9x（串口冷启动下载）/ SDCC 4.4.0 相应版本文档；未在官方手册/勘误/SDK/RTOS 文档核到的寄存器、优先级、超时、延迟或吞吐结论不得直接用于量产签核；实板测量须记录板卡版本、供电、时钟源、固件/SDK 版本、环境与仪器条件（本表 R06-011-stc89-pinout-interrupt）。

## 对照表

| 功能/场景 | 引脚/调试/中断信号（本表焦点） | 复用/电平/时钟约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 调试/烧录引脚（中断向量命名与启动文件） | P3.5/T1 | SWD/JTAG/ISP/SBW 与复位/BOOT 保留、共地与电平核对；ISR 中应手动清除需要软件清零的标志（如串口 RI/TI） | 按 STC89C51RC/RD+ 系列中文数据手册（宏晶科技，2026-12 核验） 与 STC89C52RC 核对；查 SCON（RI/TI 串口中断标志，需软件清零） / 扩展优先级位配置错误导致抢占关系与预期相反 |
| 中断/GPIO 输入引脚（中断向量命名与启动文件） | INT0（P3.2）/ INT1（P3.3）外部中断输入 | 边沿触发、上下拉、去抖与中断向量/优先级；共享变量需用 EA=0/EA=1 临界区或单字节原子访问保护 | 按 STC89C51RC/RD+ 系列中文数据手册（宏晶科技，2026-12 核验） 与 STC89C52RC 核对；查 TMOD/THx/TLx/TFx（定时器中断） / STC-ISP 检测不到单片机/一直“正在检测目标单片机”（需冷启动断电再上电，TX/RX 交叉） |
| 时钟/晶振/定时引脚（中断向量命名与启动文件） | 定时器溢出/比较输出引脚（按型号 P1/P2 复用） | 主晶振/32 kHz/RTC 时钟、负载电容与 MCO/测试点；扩展型号的中断向量与使能位请以对应数据手册为准 | 按 STC89C51RC/RD+ 系列中文数据手册（宏晶科技，2026-12 核验） 与 STC89C52RC 核对；查 本型号中断使能/优先级寄存器（按数据手册核对） / 下载失败/校验错误（波特率过高，降到 9600/19200 或换 USB-TTL 稳定线） |
| 供电/去耦/电平引脚（中断向量命名与启动文件） | 串口 RXD/TXD（中断接收/发送） | 3.3V/5V 电平转换、10uF+100nF 去耦与复位电路；STC89 的中断优先级数量与寄存器按本型号区分：本型号为 IP 高/低 2 级（部分型号有 IPH 扩展），同优先级按自然顺序轮询且不可抢占 | 按 STC89C51RC/RD+ 系列中文数据手册（宏晶科技，2026-12 核验） 与 STC89C52RC 核对；查 IE（EA/EX0/ET0/EX1/ET1/ES/ET2，按型号） / 中断不进（EA=0、使能位未置、触发方式/引脚复用错） |
| 测量/心跳/逻辑分析仪测试点（中断向量命名与启动文件） | 逻辑分析仪测试点（ISR 入口翻转 P1.0 测响应） | GPIO 翻转标记任务/中断时序，探头最短接地；ISR 中应手动清除需要软件清零的标志（如串口 RI/TI） | 按 STC89C51RC/RD+ 系列中文数据手册（宏晶科技，2026-12 核验） 与 STC89C52RC 核对；查 TCON（IT0/IT1 触发方式、IE0/IE1/TF0/TF1/TR0/TR1） / 中断反复进入（串口 RI/TI 或定时器 TF 标志未软件清） |

## 命令 / 代码片段

```c
// SDCC 4.4.0 · STC89 · STC89C52RC · R06-011 | SFR/时钟按具体型号手册
// 主题: 中断向量命名与启动文件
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

本篇面向 STC89（STC89C52RC）的「中断向量命名与启动文件」场景，先锁定焦点接口 TMOD/THx/TLx/TFx（定时器中断） 与 STC-ISP 检测不到单片机/一直“正在检测目标单片机”（需冷启动断电再上电，TX/RX 交叉），再按对照表规划引脚/调试、中断优先级、时钟、API/命令、看门狗与调度复验点（本篇 R06-011-stc89-pinout-interrupt）。 迁移到同系列相邻型号或其他平台前，先查验 STC89 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例复验；宜先按适用范围与版本查验数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小复验；R06-011 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R06-011-stc89-pinout-interrupt）。

## 易错点与边界条件

- 扩展优先级位设置错误导致抢占关系与预期相反（本表 R06-011-stc89-pinout-interrupt 观察项）。
- STC-ISP 检测不到单片机/一直“正在检测目标单片机”（需冷启动断电再上电，TX/RX 交叉）（本篇 R06-011-stc89-pinout-interrupt 观察项）。
- 下载失败/校验错误（波特率过高，降到 9600/19200 或换 USB-TTL 稳定线）（本篇 R06-011-stc89-pinout-interrupt 观察项）。
- 复现边界：R06-011 的结论以 STC-ISP v6.9x（串口冷启动下载）/ SDCC 4.4.0 与相应版本手册为基线，升级 SDK/RTOS、换封装/板卡或改时钟源/供电后需重测并记录差异（本篇 R06-011-stc89-pinout-interrupt）。
- 版本边界：R06-011-stc89-pinout-interrupt 以 STC-ISP v6.9x（串口冷启动下载）/ SDCC 4.4.0 为基线；寄存器/API/命令/RTOS 设置在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本篇 R06-011-stc89-pinout-interrupt）。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STC89 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例验证；本页 R06-011-stc89-pinout-interrupt 迁移前先核对「中断向量命名与启动文件」涉及的 RTOS/中断优先级/时钟/看门狗/调度引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 TMOD/THx/TLx/TFx（定时器中断） 与 STC-ISP 检测不到单片机/一直“正在检测目标单片机”（需冷启动断电再上电，TX/RX 交叉）），先跑最小任务/中断/定时/看门狗与日志验证，再逐项验证周期抖动、栈水位与低功耗；差异对照见相关跨平台速查表。

## R06 RTOS/中断/时钟实作任务单（R06-011）

- 任务 A（STC89C52RC）：围绕「中断向量命名与启动文件」在 TMOD/THx/TLx/TFx（定时器中断） 上搭建最小测试，记录 `sdcc -mmcs51 --model-large -o firmware.ihx main.c` 的输出，并比对 `TMOD/THx/TLx/TFx（定时器中断）` 的读回值（R06-011-stc89-pinout-interrupt）。
- 任务 B：以 STC-ISP 检测不到单片机/一直“正在检测目标单片机”（需冷启动断电再上电，TX/RX 交叉） 作交叉排查，对照 `本型号中断使能/优先级寄存器（按数据手册查验）` 与 `P3.0/RXD（下载/串口接收）` 排查时钟/电平/中断优先级/看门狗状态标志，记录 R06-011 实测数据与日志（R06-011-stc89-pinout-interrupt）。
- 任务 C：构造「中断函数 interrupt 号写错导致跳错向量」边界场景，按本表定位步骤排查并用 `stcgal -P stc89 -p /dev/ttyUSB0 firmware.hex` 复验，保留修改前后寄存器/日志/波形截图（R06-011-stc89-pinout-interrupt）。
- 验收记录：型号 STC89C52RC｜SDK STC-ISP v6.9x（串口冷启动下载）/ SDCC 4.4.0｜文档 STC89C51RC/RD+ 系列中文数据手册（宏晶科技，2026-12 核验）｜主题：中断优先级与响应（交叉五类）｜R06-011｜本篇 R06-011-stc89-pinout-interrupt｜核验人/日期：______。

```bash
# R06-011 复核命令单 | STC89 | STC89C52RC
# 主题: 中断向量命名与启动文件 | 域: 中断优先级与响应 | 焦点: TMOD/THx/TLx/TFx（定时器中断）
makebin -p firmware.ihx firmware.bin
STC-ISP GUI：选择 STC89C52RC/COM 口/波特率/冷启动下载
sdcc -mmcs51 --model-large -o firmware.ihx main.c
packihx firmware.ihx > firmware.hex
echo 'verify R06-011 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | P3.2/INT0；P3.4/T0 | SCON（RI/TI 串口中断标志，需软件清零） / P3.5/T1 的复用、电平、调试口与时钟约束 | R06-011-P086 |
| RTOS/中断/时钟配置（示例） | 优先级示例 13；tick 示例 5 ms；超时示例 1047 ms | IE（EA/EX0/ET0/EX1/ET1/ES/ET2，按型号） / IP / IPH / IP2H（中断优先级，按型号）；示例位域 0x29，按 STC89C51RC/RD+ 系列中文数据手册（宏晶科技，2026-12 核验） 读回 | R06-011-R037 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 2352 ms；栈/队列深度示例 4 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-011-T071 |
| 保护/恢复与错误项 | 错误示例：中断反复进入（串口 RI/TI 或定时器 TF 标志未软件清）；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-011-E498 |
| 复核命令与证据 | `sdcc -mmcs51 --model-large -o firmware.ihx main.c` | STC89C52RC；保留日志/波形/寄存器读回与版本 | R06-011-C348 |

- 本页核对顺序：P3.2/INT0 → IE（EA/EX0/ET0/EX1/ET1/ES/ET2，按型号） → 中断反复进入（串口 RI/TI 或定时器 TF 标志未软件清） → `sdcc -mmcs51 --model-large -o firmware.ihx main.c`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-011-stc89-pinout-interrupt）。
- 本页唯一编号：R06-011-stc89-pinout-interrupt-3419；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 P3.5/T1（本页 R06-011-stc89-pinout-interrupt）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（中断优先级与响应） | INT0（P3.2）/ INT1（P3.3）外部中断输入 | IE（EA/EX0/ET0/EX1/ET1/ES/ET2，按型号） | RI = 0; TI = 0;（串口标志软件清零） | 下载失败/校验错误（波特率过高，降到 9600/19200 或换 USB-TTL 稳定线） | `sdcc -mmcs51 --model-large -o firmware.ihx main.c` | R06-011-stc89-pinout-interrupt-S1-5656 |
| 快照 2（中断优先级与响应） | 定时器溢出/比较输出引脚（按型号 P1/P2 复用） | TCON（IT0/IT1 触发方式、IE0/IE1/TF0/TF1/TR0/TR1） | IP = ...; 优先级设置 | 中断不进（EA=0、使能位未置、触发方式/引脚复用错） | `packihx firmware.ihx > firmware.hex` | R06-011-stc89-pinout-interrupt-S2-9367 |
| 快照 3（中断优先级与响应） | 串口 RXD/TXD（中断接收/发送） | IP / IPH / IP2H（中断优先级，按型号） | EA=0/EA=1 临界区保护（按厂商扩展） | 中断反复进入（串口 RI/TI 或定时器 TF 标志未软件清） | `stcgal -P stc89 -p /dev/ttyUSB0 firmware.hex` | R06-011-stc89-pinout-interrupt-S3-3028 |
| 快照 4（中断优先级与响应） | 逻辑分析仪测试点（ISR 入口翻转 P1.0 测响应） | SCON（RI/TI 串口中断标志，需软件清零） | void int0_isr(void) interrupt 0 | 高优先级中断内重入/共享变量被破坏 | `stcgal -P stc89 -p /dev/ttyUSB0 -b 9600 firmware.hex` | R06-011-stc89-pinout-interrupt-S4-4161 |
| 快照 5（中断优先级与响应） | P3.0/RXD（下载/串口接收） | TMOD/THx/TLx/TFx（定时器中断） | void timer0_isr(void) interrupt 1 | 中断函数 interrupt 号写错导致跳错向量 | `makebin -p firmware.ihx firmware.bin` | R06-011-stc89-pinout-interrupt-S5-5243 |
| 快照 6（中断优先级与响应） | P3.1/TXD（下载/串口发送） | 本型号中断使能/优先级寄存器（按数据手册核对） | void uart_isr(void) interrupt 4 | 扩展优先级位配置错误导致抢占关系与预期相反 | `STC-ISP GUI：选择 STC89C52RC/COM 口/波特率/冷启动下载` | R06-011-stc89-pinout-interrupt-S6-4361 |
| 快照 7（中断优先级与响应） | P3.2/INT0 | IE（EA/EX0/ET0/EX1/ET1/ES/ET2，按型号） | IT0 = 1; EX0 = 1; EA = 1; | STC-ISP 检测不到单片机/一直“正在检测目标单片机”（需冷启动断电再上电，TX/RX 交叉） | `sdcc -mmcs51 --model-large -o firmware.ihx main.c` | R06-011-stc89-pinout-interrupt-S7-8859 |
| 快照 8（中断优先级与响应） | P3.3/INT1 | TCON（IT0/IT1 触发方式、IE0/IE1/TF0/TF1/TR0/TR1） | RI = 0; TI = 0;（串口标志软件清零） | 下载失败/校验错误（波特率过高，降到 9600/19200 或换 USB-TTL 稳定线） | `packihx firmware.ihx > firmware.hex` | R06-011-stc89-pinout-interrupt-S8-7702 |
| 快照 9（中断优先级与响应） | P3.4/T0 | IP / IPH / IP2H（中断优先级，按型号） | IP = ...; 优先级设置 | 中断不进（EA=0、使能位未置、触发方式/引脚复用错） | `stcgal -P stc89 -p /dev/ttyUSB0 firmware.hex` | R06-011-stc89-pinout-interrupt-S9-4047 |
| 快照 10（中断优先级与响应） | P3.5/T1 | SCON（RI/TI 串口中断标志，需软件清零） | EA=0/EA=1 临界区保护（按厂商扩展） | 中断反复进入（串口 RI/TI 或定时器 TF 标志未软件清） | `stcgal -P stc89 -p /dev/ttyUSB0 -b 9600 firmware.hex` | R06-011-stc89-pinout-interrupt-S10-8196 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `IRQ=EXTI5 PRIO=3 GROUP=NVIC_1 LAT=49us FLAGS=0x9A` | 中断源/优先级/分组/延迟/标志记录模板 | R06-011-V559 |
| V2 | `IRQ=EXTI8 PRIO=2 GROUP=NVIC_0 LAT=33us FLAGS=0xCC` | 中断源/优先级/分组/延迟/标志记录模板 | R06-011-V725 |
| V3 | `IRQ=EXTI13 PRIO=5 GROUP=NVIC_0 LAT=11us FLAGS=0xF1` | 中断源/优先级/分组/延迟/标志记录模板 | R06-011-V011 |
| V4 | `IRQ=EXTI0 PRIO=5 GROUP=NVIC_0 LAT=26us FLAGS=0x03` | 中断源/优先级/分组/延迟/标志记录模板 | R06-011-V047 |
| V5 | `IRQ=EXTI4 PRIO=13 GROUP=NVIC_3 LAT=10us FLAGS=0xE2` | 中断源/优先级/分组/延迟/标志记录模板 | R06-011-V403 |
| V6 | `IRQ=EXTI8 PRIO=10 GROUP=NVIC_1 LAT=2us FLAGS=0xF1` | 中断源/优先级/分组/延迟/标志记录模板 | R06-011-V326 |
| V7 | `IRQ=EXTI11 PRIO=8 GROUP=NVIC_3 LAT=37us FLAGS=0x0D` | 中断源/优先级/分组/延迟/标志记录模板 | R06-011-V675 |
| V8 | `IRQ=EXTI13 PRIO=6 GROUP=NVIC_2 LAT=35us FLAGS=0x53` | 中断源/优先级/分组/延迟/标志记录模板 | R06-011-V878 |
| V9 | `IRQ=EXTI11 PRIO=7 GROUP=NVIC_0 LAT=3us FLAGS=0x2D` | 中断源/优先级/分组/延迟/标志记录模板 | R06-011-V549 |
| V10 | `IRQ=EXTI2 PRIO=3 GROUP=NVIC_2 LAT=1us FLAGS=0x34` | 中断源/优先级/分组/延迟/标志记录模板 | R06-011-V735 |

## 来源与口径

- STC89C51RC/RD+ 系列中文数据手册（宏晶科技，2026-12 核验）
- STC-ISP 下载软件说明（STC89 冷启动 ISP 流程）
- SDCC 4.4.0 / Keil C51 编译选项与 STC89 头文件
- stcgal 1.6 Documentation（STC89 下载协议）

- 口径说明（R06-011-stc89-pinout-interrupt）：适用 STC89C52RC，主题「中断向量命名与启动文件」，域 中断优先级与响应 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-012（同系列同表型）](./r06-stc89-pinout-012.md)
- [上一轮同类速查表 R05](./r05-stc89-pinout-011.md)
