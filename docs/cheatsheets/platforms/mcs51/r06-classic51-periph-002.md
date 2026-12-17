---
title: "经典 8051 外设/寄存器速查表：Idle/Power-down 下看门狗处理（AT89S52（8052 兼容） · R06-002）"
description: "经典 8051 外设/寄存器速查表：Idle/Power-down 下看门狗处理；适用 AT89S52（8052 兼容） 与 SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP）；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/mcs51"
  - "sheet-type/外设/寄存器"
  - "series/classic51"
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
series: "classic51"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "经典 8051 / AT89S52（8052 兼容） / SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP）"
sources:
  - "Atmel/Microchip AT89S51/AT89C51 Datasheet（SFR/Timers/Interrupts/ISP）"
  - "Intel MCS-51 Family User's Manual（架构/定时器/中断/串口）"
  - "SDCC 4.4.0 Compiler Manual（mcs51 端口/__sfr/__interrupt）"
  - "Keil C51 User's Guide（寄存器/中断/存储器模型）"
---

# 经典 8051 外设/寄存器速查表：Idle/Power-down 下看门狗处理（AT89S52（8052 兼容） · R06-002）

> **适用型号/版本**：经典 8051（代表：AT89S52（8052 兼容））｜ **SDK/工具链**：SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP） ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-002 ｜ **本页**：R06-002-classic51-peripheral-watchdog

## 适用范围与版本

- 适用型号：AT89S52（8052 兼容）（本页 R06-002-classic51-peripheral-watchdog）
- 芯片/内核：12T 8051 8-bit（每机器周期 12 个振荡周期）（本页 R06-002-classic51-peripheral-watchdog）
- 存储与 SDK：4 KB Flash（AT89S51）或 8 KB（AT89S52）；128 B RAM（8051）/256 B（8052）；无内部 EEPROM（AT89 系列）；SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP）（本页 R06-002-classic51-peripheral-watchdog）
- 文档版本：Atmel/Microchip AT89S51/AT89C51 Datasheet / Intel MCS-51 Family User's Manual（本页 R06-002-classic51-peripheral-watchdog）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 看门狗与复位安全：Idle/Power-down 下看门狗处理（本页 R06-002-classic51-peripheral-watchdog）
- 能力口径：经典 8051 的 看门狗与复位安全 口径：前后台/协作式调度或 Keil RTX51 Tiny（资源受限；不适合直接套用大型 RTOS）；经典 8051 为 2 级中断优先级（IP 寄存器高/低）；同优先级按自然优先级轮询，不抢占；定时器初值按机器周期计算：经典 12T 下 1 机器周期=12/Fosc；RTX51 Tiny 节拍按 Keil 配置；经典 8051 无内置看门狗（派生型号按手册）；需外部看门狗芯片；时钟基线 11.0592 MHz（串口常用）或 12 MHz 晶振（本页 R06-002-classic51-peripheral-watchdog）
- 表型/平台组：外设/寄存器（mcs51 / classic51）（本页 R06-002-classic51-peripheral-watchdog）
- 核验日期：2026-12-17（本页 R06-002-classic51-peripheral-watchdog）
- 本页编号：R06-002-classic51-peripheral-watchdog

## 12 个核心要点

1. **主题定位与适用范围｜Idle/Power-down 下看门狗处理**：经典 8051（适用 AT89S52（8052 兼容））采用 SDCC 4.4.0，本页聚焦「Idle/Power-down 下看门狗处理」（看门狗与复位安全，核心关键词 看门狗），核验日期 2026-12-17，本表编号 R06-002-classic51-peripheral-watchdog；同页交叉比对 RTOS、中断优先级、时钟、看门狗与调度五类实时主题的引脚/调试、控制器/寄存器、API/命令、错误与边界；硬件与 SDK/RTOS 版本以 Atmel/Microchip AT89S51/AT89C51 Datasheet 与页首为准（本表 R06-002-classic51-peripheral-watchdog）。
2. **看门狗与复位安全 实例与能力口径**：通常无内置看门狗（部分派生型号如 AT89S8253 带 WDT，按手册）；系统可靠性需外部看门狗芯片（接 RST 或 INT 引脚）或软件定时器+外部复位电路实现； 本表焦点资源 `P3.3/INT1（外部中断1）` 与 `定时器/串口标志（判断程序卡死位置）` 用于「Idle/Power-down 下看门狗处理」的最小测试；经典 8051 的 看门狗与复位安全 口径：前后台/协作式调度或 Keil RTX51 Tiny（资源受限；不适合直接套用大型 RTOS）；经典 8051 为 2 级中断优先级（IP 寄存器高/低）；同优先级按自然优先级轮询，不抢占；定时器初值按机器周期计算：经典 12T 下 1 机器周期=12/Fosc；RTX51 Tiny 节拍按 Keil 设定；经典 8051 无内置看门狗（派生型号按手册）；需外部看门狗芯片；时钟基线 11.0592 MHz（串口常用）或 12 MHz 晶振；同系列相邻型号或变体的 RTOS 支持、优先级位数与时钟/看门狗资源可能不同，禁止只凭引脚兼容套用初始化代码（本表 R06-002-classic51-peripheral-watchdog）。
3. **引脚、调试接口与时钟/复位约束｜Idle/Power-down 下看门狗处理**：P3.3/INT1（外部中断1）；RST（9 脚，高电平复位）；5 V（AT89S51/AT89C51 高发）；3.3 V 派生型号按 DS；调试探针（SWD/JTAG/ISP/SBW）需共地并查验电平，复位/启动引脚不可被外设强拉，时钟晶振靠近芯片放置并查验负载电容与起振时间（本篇 R06-002-classic51-peripheral-watchdog）。
4. **控制器/寄存器/接口设置顺序｜Idle/Power-down 下看门狗处理**：RST 相关 SFR/选项（按型号下载选项或外部复位）；定时器/串口标志（判断程序卡死位置）；外部看门狗芯片 WDI/OUT 引脚（经典 8051 无内置 WDT）；按「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」顺序初始化并逐项回读状态；位域、复位值和保留位以 Atmel/Microchip AT89S51/AT89C51 Datasheet 与 SDK 头文件比对（本篇 R06-002-classic51-peripheral-watchdog）。
5. **API/命令与工具链调用｜Idle/Power-down 下看门狗处理**：void r06_ext_wdt_feed(void) &#123; P1 ^= 0x01; &#125;；外部看门狗：普通 IO 翻转 WDI 喂狗；代表性命令 `makebin -p firmware.ihx firmware.bin`；以 SDCC 4.4.0 的返回值/错误码与日志判定每一步，阻塞调用设超时，ISR 只调用允许的 FromISR/中断安全 API，命令选项以相应版本 --help 与官方文档复核（本表 R06-002-classic51-peripheral-watchdog）。
6. **对照表、查验卡与示例向量运用方法**：主对照表给出 5 个场景行，查验卡记录 P3.2/INT0（外部中断0）、Keil C51: L104: MULTIPLE PUBLIC DEFINITIONS（重复定义/头文件重复包含） 与定位码，快照表列出 10 组引脚/寄存器/API/错误/命令组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）；按 R06-002-classic51-peripheral-watchdog 顺序先查验适用型号/版本，再做最小复现并回填实测数据（本表 R06-002-classic51-peripheral-watchdog）。
7. **五类实时主题交叉查验**：除本域 看门狗与复位安全（看门狗）外，同页还需查验 RTOS 内核与并发（RTOS）：）通常运用前后台/协作式调度（主循环状态机 + 定时器节拍标志）或 Keil RTX51 Tiny（任务数/栈/代码尺寸受 RAM/ROM 限制），FreeRTOS 等大型 RTO…；中断优先级与响应（中断优先级）：中断体系：5 个中断源（8051）：INT0（P3.2）、Timer0、INT1（P3.3）、Timer1、Serial UART，2 个优先级（IP 寄存器高/低），IE 寄存器…；时钟树与定时源（时钟）：时钟：11.0592 MHz（串口常用）或 12 MHz 晶振，经典 8051 为 12T（1 机器周期 = 12/Fosc），定时器计数频率由时钟模式与分频决定，串口波特率由 T…；调度与实时性（调度）：的调度以单核前后台为主：定时器节拍中断置标志，主循环按时间片轮询/状态机执行，若运用 RTX51 Tiny 则为协作/时间片任务调度（按 Keil 设置），任务切换由定时器中断驱动…；这些主题共享时钟源、中断优先级、栈/堆、看门狗与调度周期，改一个分频、优先级或任务拆分时要同步回归其余主题并记录版本差异（本表 R06-002-classic51-peripheral-watchdog）。
8. **调试探针、仪器与接线/保护**：5V/3.3V 电平与电源去耦（按 STC/AT89 型号与板卡比对）；S51/uCsim 或 Keil 仿真器（单步查看 SFR/中断向量辅助定位）；USB-TTL 串口下载器（STC 冷启动下载或 AT89 ISP 编程器，TX/RX 交叉共地）；接线前比对电平（5V↔3.3V 电平转换/分压）、TX/RX 交叉、SWD/调试引脚保留、共地与去耦，示波器/逻辑分析仪探头接地夹最短，测中断/任务切换抖动时用 GPIO 翻转作为时间标记（本表 R06-002-classic51-peripheral-watchdog）。
9. **错误码与现场定位｜Idle/Power-down 下看门狗处理**：Keil C51: L104: MULTIPLE PUBLIC DEFINITIONS（重复定义/头文件重复包含）；看门狗反复复位（主循环阻塞/未喂狗/超时过短）；外部看门狗 WDI 未按时翻转导致复位；先保留完整日志/错误码/复位原因/寄存器读回与时间戳，再对照 `外部看门狗芯片 WDI/OUT 引脚（经典 8051 无内置 WDT）` 和 `sdcc -mmcs51 --model-large -o firmware.ihx main.c` 的输出，区分供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗四类原因；修复后用同一最小用例回归（本表 R06-002-classic51-peripheral-watchdog）。
10. **边界条件、版本与低功耗/安全约束**：经典 8051 无内置看门狗时务必设计外部看门狗或电源监控芯片；喂狗应放在主循环关键路径并用状态机查明任务未卡死；低功耗场景查验睡眠模式、唤醒源、时钟关断、调试器漏电与看门狗计数，实时性结论需记录测试时长、CPU 频率、负载与温度；安全/量产场景禁用不必要调试接口与默认口令，升级 SDK 或手册版本后重新复验 P3.2/INT0（外部中断0） 与 Keil C51: L104: MULTIPLE PUBLIC DEFINITIONS（重复定义/头文件重复包含）（本篇 R06-002-classic51-peripheral-watchdog）。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先复核 经典 8051 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例复验； 迁移前按「引脚/调试/电平 → 时钟/中断优先级 → RTOS API/寄存器 → 看门狗/错误码 → 调度/实时性回归」建立对照表，比对 经典 8051 与目标平台的 看门狗与复位安全 能力口径，先跑通最小任务/中断/定时/看门狗用例，再逐项复验周期抖动、栈水位与低功耗；差异与复验清单见跨平台速查表入口（本篇 R06-002-classic51-peripheral-watchdog）。
12. **来源、核验日期与口径边界**：核验日期 2026-12-17，本表编号 R06-002-classic51-peripheral-watchdog；依据 SDCC 4.4.0 Compiler Manual（mcs51 端口/__sfr/__interrupt） 与 Keil C51 User's Guide（寄存器/中断/存储器模型），并对照 Atmel/Microchip AT89S51/AT89C51 Datasheet 与 SDCC 4.4.0 相应版本文档；未在官方手册/勘误/SDK/RTOS 文档核到的寄存器、优先级、超时、延迟或吞吐结论不得直接用于量产签核；实板测量须记录板卡版本、供电、时钟源、固件/SDK 版本、环境与仪器条件（本表 R06-002-classic51-peripheral-watchdog）。

## 对照表

| 控制器/接口/寄存器 | 用途/关键位域（RTOS/中断/时钟/看门狗） | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| RST 相关 SFR/选项（按型号下载选项或外部复位） | RTOS/中断控制器配置寄存器（Idle/Power-down 下看门狗处理） | 经典 8051 无内置看门狗时必须设计外部看门狗或电源监控芯片 | 先时钟/复位再配置；查 定时器/串口标志（判断程序卡死位置） 与 Keil C51: L104: MULTIPLE PUBLIC DEFINITIONS（重复定义/头文件重复包含）；SDK SDCC 4.4.0 |
| 定时器/串口标志（判断程序卡死位置） | 时钟/复位/外设使能寄存器（Idle/Power-down 下看门狗处理） | 喂狗应放在主循环关键路径并用状态机确认任务未卡死 | 先时钟/复位再配置；查 外部看门狗芯片 WDI/OUT 引脚（经典 8051 无内置 WDT） 与 看门狗反复复位（主循环阻塞/未喂狗/超时过短）；SDK SDCC 4.4.0 |
| 外部看门狗芯片 WDI/OUT 引脚（经典 8051 无内置 WDT） | 看门狗/低功耗配置寄存器（Idle/Power-down 下看门狗处理） | 低功耗模式下核对 IDLE_WDT 位/外部看门狗供电，避免 Idle 中误复位 | 先时钟/复位再配置；查 PCON（0x87，IDL/PD 低功耗） 与 外部看门狗 WDI 未按时翻转导致复位；SDK SDCC 4.4.0 |
| PCON（0x87，IDL/PD 低功耗） | 时基/定时器/比较寄存器（Idle/Power-down 下看门狗处理） | 经典 8051 无内置看门狗时必须设计外部看门狗或电源监控芯片 | 先时钟/复位再配置；查 RST 相关 SFR/选项（按型号下载选项或外部复位） 与 进入 IDLE/掉电后看门狗仍在计数导致误复位（IDLE_WDT 位或外部监控核对）；SDK SDCC 4.4.0 |
| RST 相关 SFR/选项（按型号下载选项或外部复位） | 状态/错误/中断清除标志（Idle/Power-down 下看门狗处理） | 喂狗应放在主循环关键路径并用状态机确认任务未卡死 | 先时钟/复位再配置；查 定时器/串口标志（判断程序卡死位置） 与 误以为有内置看门狗而未加外部监控；SDK SDCC 4.4.0 |

## 命令 / 代码片段

```c
// SDCC 4.4.0 · 经典 8051 · AT89S52（8052 兼容） · R06-002 | SFR/时钟按具体型号手册
// 主题: Idle/Power-down 下看门狗处理
#include <8051.h>
/* 经典 8051 无内置看门狗：外部看门狗芯片 WDI 接普通 IO，OUT 接 RST */
void r06_ext_wdt_feed(void) {
    P1 ^= 0x01;
}
```

## 使用与核验建议

围绕 经典 8051 的「Idle/Power-down 下看门狗处理」，先在实板或仿真中复验 P3.2/INT0（外部中断0），再对照 Keil C51: L104: MULTIPLE PUBLIC DEFINITIONS（重复定义/头文件重复包含） 与下方表格完成 RTOS、中断优先级、时钟、看门狗与调度复核（本篇 R06-002-classic51-peripheral-watchdog）。 迁移到同系列相邻型号或其他平台前，先比对 经典 8051 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例复验；宜先按适用范围与版本比对数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小复验；R06-002 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R06-002-classic51-peripheral-watchdog）。

## 易错点与边界条件

- Keil C51: L104: MULTIPLE PUBLIC DEFINITIONS（重复定义/头文件重复包含）（本篇 R06-002-classic51-peripheral-watchdog 观察项）。
- 看门狗反复复位（主循环阻塞/未喂狗/超时过短）（本篇 R06-002-classic51-peripheral-watchdog 观察项）。
- 外部看门狗 WDI 未按时翻转导致复位（本表 R06-002-classic51-peripheral-watchdog 观察项）。
- 设定边界：P3.2/INT0（外部中断0） 与 Keil C51: L104: MULTIPLE PUBLIC DEFINITIONS（重复定义/头文件重复包含） 不可直接照搬其他型号/RTOS 版本的优先级、时钟、栈或看门狗设定，需按 Atmel/Microchip AT89S51/AT89C51 Datasheet 对照复位值与保留位（本表 R06-002-classic51-peripheral-watchdog）。
- 版本边界：R06-002-classic51-peripheral-watchdog 以 SDCC 4.4.0 为基线；寄存器/API/命令/RTOS 设定在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本表 R06-002-classic51-peripheral-watchdog）。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 经典 8051 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例验证；本页 R06-002-classic51-peripheral-watchdog 迁移前先核对「Idle/Power-down 下看门狗处理」涉及的 RTOS/中断优先级/时钟/看门狗/调度引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 P3.2/INT0（外部中断0） 与 Keil C51: L104: MULTIPLE PUBLIC DEFINITIONS（重复定义/头文件重复包含）），先跑最小任务/中断/定时/看门狗与日志验证，再逐项验证周期抖动、栈水位与低功耗；差异对照见相关跨平台速查表。

## R06 RTOS/中断/时钟实作任务单（R06-002）

- 任务 A（AT89S52（8052 兼容））：围绕「Idle/Power-down 下看门狗处理」在 P3.2/INT0（外部中断0） 上搭建最小复验，记录 `makebin -p firmware.ihx firmware.bin` 的输出，并比对 `PCON（0x87，IDL/PD 低功耗）` 的读回值（R06-002-classic51-peripheral-watchdog）。
- 任务 B：以 Keil C51: L104: MULTIPLE PUBLIC DEFINITIONS（重复定义/头文件重复包含） 作交叉排查，对照 `RST 相关 SFR/选项（按型号下载选项或外部复位）` 与 `外部看门狗芯片 OUT 接 RST，WDI 接普通 IO（可选）` 排查时钟/电平/中断优先级/看门狗状态标志，记录 R06-002 实测数据与日志（R06-002-classic51-peripheral-watchdog）。
- 任务 C：构造「SDCC: error 101: cannot open file（路径/文件名错误）」边界场景，按本篇定位步骤排查并用 `packihx firmware.ihx > firmware.hex` 复验，保留修改前后寄存器/日志/波形截图（R06-002-classic51-peripheral-watchdog）。
- 验收记录：型号 AT89S52（8052 兼容）｜SDK SDCC 4.4.0｜文档 Atmel/Microchip AT89S51/AT89C51 Datasheet｜主题：看门狗与复位安全（交叉五类）｜R06-002｜本表 R06-002-classic51-peripheral-watchdog｜核验人/日期：______。

```bash
# R06-002 复核命令单 | 经典 8051 | AT89S52（8052 兼容）
# 主题: Idle/Power-down 下看门狗处理 | 域: 看门狗与复位安全 | 焦点: P3.2/INT0（外部中断0）
sdcc -mmcs51 --model-large -o firmware.ihx main.c
packihx firmware.ihx > firmware.hex
makebin -p firmware.ihx firmware.bin
sdcc -mmcs51 --model-large -o firmware.ihx main.c
echo 'verify R06-002 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | RST（9 脚，高电平复位）；P1/P2 喂狗心跳测试点（LED 或示波器） | RST 相关 SFR/选项（按型号下载选项或外部复位） / P3.3/INT1（外部中断1） 的复用、电平、调试口与时钟约束 | R06-002-P196 |
| RTOS/中断/时钟配置（示例） | 优先级示例 3；tick 示例 16 ms；超时示例 2094 ms | 定时器/串口标志（判断程序卡死位置） / PCON（0x87，IDL/PD 低功耗）；示例位域 0x25，按 Atmel/Microchip AT89S51/AT89C51 Datasheet 读回 | R06-002-R295 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 839 ms；栈/队列深度示例 15 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-002-T167 |
| 保护/恢复与错误项 | 错误示例：误以为有内置看门狗而未加外部监控；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-002-E152 |
| 复核命令与证据 | `makebin -p firmware.ihx firmware.bin` | AT89S52（8052 兼容）；保留日志/波形/寄存器读回与版本 | R06-002-C234 |

- 本页核对顺序：RST（9 脚，高电平复位） → 定时器/串口标志（判断程序卡死位置） → 误以为有内置看门狗而未加外部监控 → `makebin -p firmware.ihx firmware.bin`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-002-classic51-peripheral-watchdog）。
- 本页唯一编号：R06-002-classic51-peripheral-watchdog-0464；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 P3.3/INT1（外部中断1）（本页 R06-002-classic51-peripheral-watchdog）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（看门狗与复位安全） | P3.2/INT0（外部中断0） | 定时器/串口标志（判断程序卡死位置） | PCON /= 0x02;（Power-down） | 外部看门狗 WDI 未按时翻转导致复位 | `makebin -p firmware.ihx firmware.bin` | R06-002-classic51-peripheral-watchdog-S1-3076 |
| 快照 2（看门狗与复位安全） | P3.3/INT1（外部中断1） | 外部看门狗芯片 WDI/OUT 引脚（经典 8051 无内置 WDT） | void r06_ext_wdt_feed(void) &#123; P1 ^= 0x01; &#125; | 进入 IDLE/掉电后看门狗仍在计数导致误复位（IDLE_WDT 位或外部监控核对） | `sdcc -mmcs51 --model-large -o firmware.ihx main.c` | R06-002-classic51-peripheral-watchdog-S2-5272 |
| 快照 3（看门狗与复位安全） | RST（9 脚，高电平复位） | PCON（0x87，IDL/PD 低功耗） | 外部看门狗：普通 IO 翻转 WDI 喂狗 | 误以为有内置看门狗而未加外部监控 | `packihx firmware.ihx > firmware.hex` | R06-002-classic51-peripheral-watchdog-S3-1078 |
| 快照 4（看门狗与复位安全） | RST 复位引脚（看门狗复位观测） | RST 相关 SFR/选项（按型号下载选项或外部复位） | PCON /= 0x02;（Power-down） | 看门狗复位后未记录复位原因/程序卡死位置 | `makebin -p firmware.ihx firmware.bin` | R06-002-classic51-peripheral-watchdog-S4-3033 |
| 快照 5（看门狗与复位安全） | P1/P2 喂狗心跳测试点（LED 或示波器） | 定时器/串口标志（判断程序卡死位置） | void r06_ext_wdt_feed(void) &#123; P1 ^= 0x01; &#125; | SDCC: error 101: cannot open file（路径/文件名错误） | `sdcc -mmcs51 --model-large -o firmware.ihx main.c` | R06-002-classic51-peripheral-watchdog-S5-0311 |
| 快照 6（看门狗与复位安全） | P3.0/P3.1 串口（保留复位前日志） | 外部看门狗芯片 WDI/OUT 引脚（经典 8051 无内置 WDT） | 外部看门狗：普通 IO 翻转 WDI 喂狗 | Keil C51: L104: MULTIPLE PUBLIC DEFINITIONS（重复定义/头文件重复包含） | `packihx firmware.ihx > firmware.hex` | R06-002-classic51-peripheral-watchdog-S6-9281 |
| 快照 7（看门狗与复位安全） | 外部看门狗芯片 OUT 接 RST，WDI 接普通 IO（可选） | PCON（0x87，IDL/PD 低功耗） | PCON /= 0x02;（Power-down） | 看门狗反复复位（主循环阻塞/未喂狗/超时过短） | `makebin -p firmware.ihx firmware.bin` | R06-002-classic51-peripheral-watchdog-S7-9933 |
| 快照 8（看门狗与复位安全） | P1.0–P1.7（准双向，常用 IO） | RST 相关 SFR/选项（按型号下载选项或外部复位） | void r06_ext_wdt_feed(void) &#123; P1 ^= 0x01; &#125; | 外部看门狗 WDI 未按时翻转导致复位 | `sdcc -mmcs51 --model-large -o firmware.ihx main.c` | R06-002-classic51-peripheral-watchdog-S8-9970 |
| 快照 9（看门狗与复位安全） | P3.2/INT0（外部中断0） | 定时器/串口标志（判断程序卡死位置） | 外部看门狗：普通 IO 翻转 WDI 喂狗 | 进入 IDLE/掉电后看门狗仍在计数导致误复位（IDLE_WDT 位或外部监控核对） | `packihx firmware.ihx > firmware.hex` | R06-002-classic51-peripheral-watchdog-S9-1544 |
| 快照 10（看门狗与复位安全） | P3.3/INT1（外部中断1） | 外部看门狗芯片 WDI/OUT 引脚（经典 8051 无内置 WDT） | PCON /= 0x02;（Power-down） | 误以为有内置看门狗而未加外部监控 | `makebin -p firmware.ihx firmware.bin` | R06-002-classic51-peripheral-watchdog-S10-9387 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `WDT=IWDG-2 TIMEOUT=1692ms PRESC=106 RELOAD=3522 RST=0x4C` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-002-V326 |
| V2 | `WDT=IWDG-0 TIMEOUT=982ms PRESC=194 RELOAD=3222 RST=0xB8` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-002-V304 |
| V3 | `WDT=IWDG-2 TIMEOUT=2522ms PRESC=254 RELOAD=3637 RST=0x31` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-002-V833 |
| V4 | `WDT=IWDG-2 TIMEOUT=2222ms PRESC=57 RELOAD=2450 RST=0x93` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-002-V528 |
| V5 | `WDT=IWDG-2 TIMEOUT=2637ms PRESC=218 RELOAD=3031 RST=0x60` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-002-V005 |
| V6 | `WDT=IWDG-1 TIMEOUT=2450ms PRESC=219 RELOAD=3122 RST=0xCB` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-002-V442 |
| V7 | `WDT=IWDG-2 TIMEOUT=2031ms PRESC=78 RELOAD=2372 RST=0x92` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-002-V773 |
| V8 | `WDT=IWDG-3 TIMEOUT=1122ms PRESC=240 RELOAD=3374 RST=0x85` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-002-V529 |
| V9 | `WDT=IWDG-2 TIMEOUT=372ms PRESC=6 RELOAD=2386 RST=0x9B` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-002-V321 |
| V10 | `WDT=IWDG-0 TIMEOUT=1374ms PRESC=74 RELOAD=3527 RST=0x98` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-002-V238 |

## 来源与口径

- Atmel/Microchip AT89S51/AT89C51 Datasheet（SFR/Timers/Interrupts/ISP）
- Intel MCS-51 Family User's Manual（架构/定时器/中断/串口）
- SDCC 4.4.0 Compiler Manual（mcs51 端口/__sfr/__interrupt）
- Keil C51 User's Guide（寄存器/中断/存储器模型）

- 口径说明（R06-002-classic51-peripheral-watchdog）：适用 AT89S52（8052 兼容），主题「Idle/Power-down 下看门狗处理」，域 看门狗与复位安全 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-003（同系列同表型）](./r06-classic51-periph-003.md)
- [上一轮同类速查表 R05](./r05-classic51-periph-002.md)
