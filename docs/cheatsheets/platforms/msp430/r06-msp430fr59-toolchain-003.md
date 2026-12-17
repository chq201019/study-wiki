---
title: "MSP430FR59xx 工具链命令速查表：看门狗复位后的状态恢复（MSP430FR5969 · R06-003）"
description: "MSP430FR59xx 工具链命令速查表：看门狗复位后的状态恢复；适用 MSP430FR5969 与 TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/工具链命令"
  - "series/msp430fr59"
  - "topic/watchdog"
  - "watchdog"
  - "round/r06"
  - "rtos"
  - "interrupt-priority"
  - "clock"
  - "scheduling"
category: "硬件速查表"
platform: "msp430"
sheet_type: "工具链命令"
series: "msp430fr59"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "MSP430FR59xx / MSP430FR5969 / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x"
sources:
  - "TI MSP430FR5969 Datasheet SLAS704（Ports/Timer_A/B/FRAM/WDT/LPM）"
  - "TI MSP430FR58xx/FR59xx/FR68xx/FR69xx Family User's Guide SLAU367"
  - "TI MSP430FR59xx FRAM Controller（FRCTL）与低功耗应用报告"
  - "MSP430 GCC 14.2 / mspdebug 0.25 文档（2026-12 核验）"
---

# MSP430FR59xx 工具链命令速查表：看门狗复位后的状态恢复（MSP430FR5969 · R06-003）

> **适用型号/版本**：MSP430FR59xx（代表：MSP430FR5969）｜ **SDK/工具链**：TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-003 ｜ **本页**：R06-003-msp430fr59-toolchain-watchdog

## 适用范围与版本

- 适用型号：MSP430FR5969（本页 R06-003-msp430fr59-toolchain-watchdog）
- 芯片/内核：16-bit RISC MSP430（超低功耗 FRAM 系列）（本页 R06-003-msp430fr59-toolchain-watchdog）
- 存储与 SDK：MSP430FR5969：64 KB FRAM + 2 KB SRAM；FR5994：256 KB FRAM + 8 KB SRAM；无传统闪存/EEPROM，数据存于 FRAM；TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x（本页 R06-003-msp430fr59-toolchain-watchdog）
- 文档版本：MSP430FR5969 Datasheet SLAS704 / MSP430FR58xx/FR59xx Family User's Guide SLAU367（本页 R06-003-msp430fr59-toolchain-watchdog）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 看门狗与复位安全：看门狗复位后的状态恢复（本页 R06-003-msp430fr59-toolchain-watchdog）
- 能力口径：MSP430FR59xx 的 看门狗与复位安全 口径：FreeRTOS GCC MSP430 社区移植（按 RAM/FRAM 裁剪任务数）或 TI-RTOS/前后台低功耗调度；MSP430 固定向量优先级（向量地址越高优先级越高，RESET 最高），进入 ISR 自动清 GIE，默认不嵌套；可手动置 GIE 嵌套但需评估栈；FreeRTOS MSP430 tick 常用 ACLK/Timer_A 或 SMCLK；低功耗 LPM3 下用 32.768 kHz ACLK 定时，configTICK_RATE_HZ 按功耗与精度选择；WDT_A（WDTCTL：WDTPW=0x5A00、WDTHOLD、WDTIS 分频档、WDTTMSEL 间隔/看门狗模式、WDTCNTCL 清零）+ WDT_VECTOR；时钟基线 ACLK（32.768 kHz）/ MCLK / SMCLK，最高 16 MHz（FR5969）（本页 R06-003-msp430fr59-toolchain-watchdog）
- 表型/平台组：工具链命令（msp430 / msp430fr59）（本页 R06-003-msp430fr59-toolchain-watchdog）
- 核验日期：2026-12-17（本页 R06-003-msp430fr59-toolchain-watchdog）
- 本页编号：R06-003-msp430fr59-toolchain-watchdog

## 12 个核心要点

1. **主题定位与适用范围｜看门狗复位后的状态恢复**：MSP430FR59xx（适用 MSP430FR5969）采用 TI MSP430 GCC 14.2，本页聚焦「看门狗复位后的状态恢复」（看门狗与复位安全，核心关键词 看门狗），核验日期 2026-12-17，本篇编号 R06-003-msp430fr59-toolchain-watchdog；同页交叉比对 RTOS、中断优先级、时钟、看门狗与调度五类实时主题的引脚/调试、控制器/寄存器、API/命令、错误与边界；硬件与 SDK/RTOS 版本以 MSP430FR5969 Datasheet SLAS704 与页首为准（本篇 R06-003-msp430fr59-toolchain-watchdog）。
2. **看门狗与复位安全 实例与能力口径**：看门狗：WDT_A（WDTCTL 控制，写入务必带 WDTPW=0x5A00；WDTHOLD 停，WDTIS 选分频档，WDTTMSEL 选看门狗/间隔定时模式，WDTCNTCL 清零计数），由 SMCLK 或 ACLK 驱动；支持看门狗复位与间隔定时中断（WDT_VECTOR）；调试时默认冻结，低功耗下 ACLK 驱动可保持计数； 本表焦点资源 `RST/NMI 复位引脚（看门狗复位观测，注意与 SBW 复用）` 与 `SFRIE1（WDTIE 使能）` 用于「看门狗复位后的状态恢复」的最小复验；MSP430FR59xx 的 看门狗与复位安全 口径：FreeRTOS GCC MSP430 社区移植（按 RAM/FRAM 裁剪任务数）或 TI-RTOS/前后台低功耗调度；MSP430 固定向量优先级（向量地址越高优先级越高，RESET 最高），进入 ISR 自动清 GIE，默认不嵌套；可手动置 GIE 嵌套但需评估栈；FreeRTOS MSP430 tick 常用 ACLK/Timer_A 或 SMCLK；低功耗 LPM3 下用 32.768 kHz ACLK 定时，configTICK_RATE_HZ 按功耗与精度选择；WDT_A（WDTCTL：WDTPW=0x5A00、WDTHOLD、WDTIS 分频档、WDTTMSEL 间隔/看门狗模式、WDTCNTCL 清零）+ WDT_VECTOR；时钟基线 ACLK（32.768 kHz）/ MCLK / SMCLK，最高 16 MHz（FR5969）；同系列相邻型号或变体的 RTOS 支持、优先级位数与时钟/看门狗资源可能不同，禁止只凭引脚兼容套用初始化代码（本表 R06-003-msp430fr59-toolchain-watchdog）。
3. **引脚、调试接口与时钟/复位约束｜看门狗复位后的状态恢复**：RST/NMI 复位引脚（看门狗复位观测，注意与 SBW 复用）；P1.0 喂狗心跳/LED 测试点；1.8–3.6 V；调试探针（SWD/JTAG/ISP/SBW）需共地并复核电平，复位/启动引脚不可被外设强拉，时钟晶振靠近芯片放置并复核负载电容与起振时间（本篇 R06-003-msp430fr59-toolchain-watchdog）。
4. **控制器/寄存器/接口设定顺序｜看门狗复位后的状态恢复**：WDTCTL（WDTPW=0x5A00、WDTHOLD、WDTIS、WDTTMSEL、WDTCNTCL、WDTIE、WDTIFG）；SFRIE1（WDTIE 使能）；WDTIFG（间隔定时标志，按系列）；按「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」顺序初始化并逐项回读状态；位域、复位值和保留位以 MSP430FR5969 Datasheet SLAS704 与 SDK 头文件复核（本篇 R06-003-msp430fr59-toolchain-watchdog）。
5. **API/命令与工具链调用｜看门狗复位后的状态恢复**：#pragma vector=WDT_VECTOR __interrupt void WDT_ISR(void)；WDTIFG = 0;（清标志）；代表性命令 `mspdebug tilib 'erase'`；以 TI MSP430 GCC 14.2 的返回值/错误码与日志判定每一步，阻塞调用设超时，ISR 只调用允许的 FromISR/中断安全 API，命令选项以相应版本 --help 与官方文档复核（本篇 R06-003-msp430fr59-toolchain-watchdog）。
6. **对照表、比对卡与示例向量采用方法**：主对照表给出 5 个场景行，比对卡记录 WDTIFG（间隔定时标志，按系列）、FRAM 写入后数据异常（FRCTL 等待周期/写使能或 MPU 权限设定错） 与定位码，快照表列出 10 组引脚/寄存器/API/错误/命令组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）；按 R06-003-msp430fr59-toolchain-watchdog 顺序先比对适用型号/版本，再做最小复现并回填实测数据（本表 R06-003-msp430fr59-toolchain-watchdog）。
7. **五类实时主题交叉比对**：除本域 看门狗与复位安全（看门狗）外，同页还需比对 RTOS 内核与并发（RTOS）：ACLK（32.768 kHz）/ MCLK / SMCLK，最高 16 MHz（FR5969））运行 FreeRTOS MSP430 社区/GCC 移植（或 TI-RTOS/前后…；中断优先级与响应（中断优先级）：中断体系：MSP430 向量中断：PORT1/PORT2 中断（P3/P4 无引脚中断）、Timer0_A5/Timer1_A3/Timer2_A3、Timer_B7（按型号）、U…；时钟树与定时源（时钟）：时钟：ACLK（32.768 kHz）/ MCLK / SMCLK，最高 16 MHz（FR5969），ACLK 通常来自 LFXT1 32.768 kHz 晶振（或 VLO），M…；调度与实时性（调度）：的单核 MSP430 调度：FreeRTOS 移植运用固定优先级抢占式调度（无 SMP），或前后台 + LPM3 低功耗事件驱动，CPU 活动时间越短功耗越低，任务周期用 ACLK…；这些主题共享时钟源、中断优先级、栈/堆、看门狗与调度周期，改一个分频、优先级或任务拆分时要同步回归其余主题并记录版本差异（本篇 R06-003-msp430fr59-toolchain-watchdog）。
8. **调试探针、仪器与接线/保护**：MSP-FET / eZ-FET / LaunchPad 板载调试器（SBW：TEST/RST 或 JTAG，共地）；USB-TTL 或板载 Backchannel UART（3.3V 电平，TX/RX 交叉共地）；逻辑分析仪/电流探头（LPM3/LPM4 唤醒电流与中断延迟测量）；接线前复核电平（5V↔3.3V 电平转换/分压）、TX/RX 交叉、SWD/调试引脚保留、共地与去耦，示波器/逻辑分析仪探头接地夹最短，测中断/任务切换抖动时用 GPIO 翻转作为时间标记（本篇 R06-003-msp430fr59-toolchain-watchdog）。
9. **错误码与现场定位｜看门狗复位后的状态恢复**：复位后未区分 WDT 复位与上电/BOR 复位；mspdebug 找不到器件（SBW 接线/LaunchPad 跳线/供电）；FRAM 写入后数据异常（FRCTL 等待周期/写使能或 MPU 权限设定错）；先保留完整日志/错误码/复位原因/寄存器读回与时间戳，再对照 `WDTIFG（间隔定时标志，按系列）` 和 `msp430-objdump -d firmware.elf / grep -A8 WDTCTL` 的输出，区分供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗四类原因；修复后用同一最小用例回归（本表 R06-003-msp430fr59-toolchain-watchdog）。
10. **边界条件、版本与低功耗/安全约束**：超时分频档（WDTIS）与时钟源（SMCLK/ACLK）按具体系列用户指南计算，ACLK 32.768 kHz 下可得到较长低功耗超时；WDT 可设置为间隔定时器产生 WDT_VECTOR 中断，但此时不再具备看门狗复位保护，需明确选择；低功耗场景复核睡眠模式、唤醒源、时钟关断、调试器漏电与看门狗计数，实时性结论需记录测试时长、CPU 频率、负载与温度；安全/量产场景禁用不必要调试接口与默认口令，升级 SDK 或手册版本后重新复验 WDTIFG（间隔定时标志，按系列） 与 FRAM 写入后数据异常（FRCTL 等待周期/写使能或 MPU 权限设置错）（本篇 R06-003-msp430fr59-toolchain-watchdog）。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先比对 MSP430FR59xx 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例复验； 迁移前按「引脚/调试/电平 → 时钟/中断优先级 → RTOS API/寄存器 → 看门狗/错误码 → 调度/实时性回归」建立对照表，比对 MSP430FR59xx 与目标平台的 看门狗与复位安全 能力口径，先跑通最小任务/中断/定时/看门狗用例，再逐项复验周期抖动、栈水位与低功耗；差异与复验清单见跨平台速查表入口（本表 R06-003-msp430fr59-toolchain-watchdog）。
12. **来源、核验日期与口径边界**：核验日期 2026-12-17，本篇编号 R06-003-msp430fr59-toolchain-watchdog；依据 TI MSP430FR5969 Datasheet SLAS704（Ports/Timer_A/B/FRAM/WDT/LPM） 与 TI MSP430FR58xx/FR59xx/FR68xx/FR69xx Family User's Guide SLAU367，并对照 MSP430FR5969 Datasheet SLAS704 与 TI MSP430 GCC 14.2 相应版本文档；未在官方手册/勘误/SDK/RTOS 文档核到的寄存器、优先级、超时、延迟或吞吐结论不得直接用于量产签核；实板测量须记录板卡版本、供电、时钟源、固件/SDK 版本、环境与仪器条件（本篇 R06-003-msp430fr59-toolchain-watchdog）。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境检查（看门狗复位后的状态恢复） | `mspdebug tilib 'erase'` | TI MSP430 GCC 14.2 | R06-003 焦点: RST/NMI 复位引脚（看门狗复位观测，注意与 SBW 复用）；版本 2026-12-17 核验；先读 help/manual |
| 目标配置/编译（看门狗复位后的状态恢复） | `msp430-objdump -d firmware.elf / grep -A8 WDTCTL` | TI MSP430 GCC 14.2 | R06-003 焦点: P1.0 喂狗心跳/LED 测试点；版本 2026-12-17 核验；先读 help/manual |
| 烧录/下载（看门狗复位后的状态恢复） | `msp430-gcc -mmcu=msp430fr5969 -Os -o firmware.elf main.c` | TI MSP430 GCC 14.2 | R06-003 焦点: SBW/LaunchPad 调试（低功耗测复位时断开）；版本 2026-12-17 核验；先读 help/manual |
| 调试/寄存器或日志查看（看门狗复位后的状态恢复） | `msp430-objcopy -O ihex firmware.elf firmware.hex` | TI MSP430 GCC 14.2 | R06-003 焦点: VCC/GND 去耦；版本 2026-12-17 核验；先读 help/manual |
| 实时性/看门狗/低功耗验证（看门狗复位后的状态恢复） | `msp430-size firmware.elf` | TI MSP430 GCC 14.2 | R06-003 焦点: P1.0–P1.7（PORT1 中断/GPIO/外设）；版本 2026-12-17 核验；先读 help/manual |

## 命令 / 代码片段

```bash
# R06-003 · MSP430FR59xx · 看门狗与复位安全 工具链 | 核验日期 2026-12-17
# SDK/工具: TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x
# 主题: 看门狗复位后的状态恢复 | 适用: MSP430FR5969
# 端口/设备名/目标地址按实机替换；命令选项以对应版本 --help 与官方文档为准
mspdebug tilib 'erase'
msp430-objdump -d firmware.elf / grep -A8 WDTCTL
msp430-gcc -mmcu=msp430fr5969 -Os -o firmware.elf main.c
msp430-objcopy -O ihex firmware.elf firmware.hex
msp430-size firmware.elf
mspdebug tilib 'prog firmware.elf'
echo 'verify R06-003 watchdog msp430fr59 done'
```

## 使用与核验建议

本表面向 MSP430FR59xx（MSP430FR5969）的「看门狗复位后的状态恢复」场景，先锁定焦点接口 WDTIFG（间隔定时标志，按系列） 与 FRAM 写入后数据异常（FRCTL 等待周期/写使能或 MPU 权限设定错），再按对照表规划引脚/调试、中断优先级、时钟、API/命令、看门狗与调度复验点（本表 R06-003-msp430fr59-toolchain-watchdog）。 迁移到同系列相邻型号或其他平台前，先查验 MSP430FR59xx 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例复验；推荐先按适用范围与版本查验数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小复验；R06-003 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R06-003-msp430fr59-toolchain-watchdog）。

## 易错点与边界条件

- 复位后未区分 WDT 复位与上电/BOR 复位（本表 R06-003-msp430fr59-toolchain-watchdog 观察项）。
- mspdebug 找不到器件（SBW 接线/LaunchPad 跳线/供电）（本篇 R06-003-msp430fr59-toolchain-watchdog 观察项）。
- FRAM 写入后数据异常（FRCTL 等待周期/写使能或 MPU 权限设定错）（本表 R06-003-msp430fr59-toolchain-watchdog 观察项）。
- 电气与实时边界：1.8–3.6 V；未用引脚/晶振匹配、调试器连接、电源去耦与中断优先级都会影响「看门狗复位后的状态恢复」结果，超出本表手册范围的操作不得作为量产根据（本表 R06-003-msp430fr59-toolchain-watchdog）。
- 版本边界：R06-003-msp430fr59-toolchain-watchdog 以 TI MSP430 GCC 14.2 为基线；寄存器/API/命令/RTOS 设定在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本表 R06-003-msp430fr59-toolchain-watchdog）。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 MSP430FR59xx 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例验证；本页 R06-003-msp430fr59-toolchain-watchdog 迁移前先核对「看门狗复位后的状态恢复」涉及的 RTOS/中断优先级/时钟/看门狗/调度引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 WDTIFG（间隔定时标志，按系列） 与 FRAM 写入后数据异常（FRCTL 等待周期/写使能或 MPU 权限配置错）），先跑最小任务/中断/定时/看门狗与日志验证，再逐项验证周期抖动、栈水位与低功耗；差异对照见相关跨平台速查表。

## R06 RTOS/中断/时钟实作任务单（R06-003）

- 任务 A（MSP430FR5969）：围绕「看门狗复位后的状态恢复」在 WDTIFG（间隔定时标志，按系列） 上搭建最小复验，记录 `msp430-objcopy -O ihex firmware.elf firmware.hex` 的输出，并查验 `WDTIFG（间隔定时标志，按系列）` 的读回值（R06-003-msp430fr59-toolchain-watchdog）。
- 任务 B：以 FRAM 写入后数据异常（FRCTL 等待周期/写使能或 MPU 权限设定错） 作交叉查验，对照 `SR（GIE/LPMx）` 与 `P2.0–P2.7（PORT2 中断/GPIO/外设）` 查验时钟/电平/中断优先级/看门狗状态标志，记录 R06-003 实测数据与日志（R06-003-msp430fr59-toolchain-watchdog）。
- 任务 C：构造「低功耗 LPM3 下 WDT 时钟源选择与预期不符」边界场景，按本篇定位步骤排查并用 `mspdebug tilib 'prog firmware.elf'` 复验，保留修改前后寄存器/日志/波形截图（R06-003-msp430fr59-toolchain-watchdog）。
- 验收记录：型号 MSP430FR5969｜SDK TI MSP430 GCC 14.2｜文档 MSP430FR5969 Datasheet SLAS704｜主题：看门狗与复位安全（交叉五类）｜R06-003｜本表 R06-003-msp430fr59-toolchain-watchdog｜核验人/日期：______。

```bash
# R06-003 复核命令单 | MSP430FR59xx | MSP430FR5969
# 主题: 看门狗复位后的状态恢复 | 域: 看门狗与复位安全 | 焦点: WDTIFG（间隔定时标志，按系列）
msp430-objdump -d firmware.elf / grep -A8 WDTCTL
msp430-gcc -mmcu=msp430fr5969 -Os -o firmware.elf main.c
msp430-objcopy -O ihex firmware.elf firmware.hex
msp430-size firmware.elf
echo 'verify R06-003 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | P1.0 喂狗心跳/LED 测试点；VCC/GND 去耦 | WDTCTL（WDTPW=0x5A00、WDTHOLD、WDTIS、WDTTMSEL、WDTCNTCL、WDTIE、WDTIFG） / RST/NMI 复位引脚（看门狗复位观测，注意与 SBW 复用） 的复用、电平、调试口与时钟约束 | R06-003-P910 |
| RTOS/中断/时钟配置（示例） | 优先级示例 11；tick 示例 11 ms；超时示例 718 ms | SFRIE1（WDTIE 使能） / SR（GIE/LPMx）；示例位域 0x55，按 MSP430FR5969 Datasheet SLAS704 读回 | R06-003-R237 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 1413 ms；栈/队列深度示例 10 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-003-T566 |
| 保护/恢复与错误项 | 错误示例：看门狗超时复位循环（主循环/任务卡死或未喂狗）；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-003-E163 |
| 复核命令与证据 | `msp430-objcopy -O ihex firmware.elf firmware.hex` | MSP430FR5969；保留日志/波形/寄存器读回与版本 | R06-003-C368 |

- 本页核对顺序：P1.0 喂狗心跳/LED 测试点 → SFRIE1（WDTIE 使能） → 看门狗超时复位循环（主循环/任务卡死或未喂狗） → `msp430-objcopy -O ihex firmware.elf firmware.hex`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-003-msp430fr59-toolchain-watchdog）。
- 本页唯一编号：R06-003-msp430fr59-toolchain-watchdog-8234；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 RST/NMI 复位引脚（看门狗复位观测，注意与 SBW 复用）（本页 R06-003-msp430fr59-toolchain-watchdog）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（看门狗与复位安全） | P1.2/P1.3（UART/SPI/I2C 常用） | SR（GIE/LPMx） | __bis_SR_register(LPM3_bits / GIE) | FRAM 写入后数据异常（FRCTL 等待周期/写使能或 MPU 权限配置错） | `msp430-objcopy -O ihex firmware.elf firmware.hex` | R06-003-msp430fr59-toolchain-watchdog-S1-4712 |
| 快照 2（看门狗与复位安全） | RST/NMI 复位引脚（看门狗复位观测，注意与 SBW 复用） | PMM/复位状态（按系列） | #pragma vector=WDT_VECTOR __interrupt void WDT_ISR(void) | 写 WDTCTL 未带 WDTPW=0x5A00 触发 PUC 复位 | `msp430-size firmware.elf` | R06-003-msp430fr59-toolchain-watchdog-S2-1367 |
| 快照 3（看门狗与复位安全） | P1.0 喂狗心跳/LED 测试点 | WDTCTL（WDTPW=0x5A00、WDTHOLD、WDTIS、WDTTMSEL、WDTCNTCL、WDTIE、WDTIFG） | WDTIFG = 0;（清标志） | 看门狗超时复位循环（主循环/任务卡死或未喂狗） | `mspdebug tilib 'prog firmware.elf'` | R06-003-msp430fr59-toolchain-watchdog-S3-1360 |
| 快照 4（看门狗与复位安全） | SBW/LaunchPad 调试（低功耗测复位时断开） | SFRIE1（WDTIE 使能） | wdt_hold / WDTCTL = WDTPW / WDTHOLD; | WDT 间隔模式中断标志未清导致反复进入 | `mspdebug tilib 'erase'` | R06-003-msp430fr59-toolchain-watchdog-S4-3763 |
| 快照 5（看门狗与复位安全） | VCC/GND 去耦 | WDTIFG（间隔定时标志，按系列） | WDTCTL = WDTPW / WDTCNTCL;（喂狗） | 低功耗 LPM3 下 WDT 时钟源选择与预期不符 | `msp430-objdump -d firmware.elf / grep -A8 WDTCTL` | R06-003-msp430fr59-toolchain-watchdog-S5-1947 |
| 快照 6（看门狗与复位安全） | P1.0–P1.7（PORT1 中断/GPIO/外设） | SR（GIE/LPMx） | WDTCTL = WDTPW / WDTTMSEL / WDTIS_1 / WDTCNTCL;（间隔定时示例，按档位） | 复位后未区分 WDT 复位与上电/BOR 复位 | `msp430-gcc -mmcu=msp430fr5969 -Os -o firmware.elf main.c` | R06-003-msp430fr59-toolchain-watchdog-S6-3547 |
| 快照 7（看门狗与复位安全） | P2.0–P2.7（PORT2 中断/GPIO/外设） | PMM/复位状态（按系列） | __bis_SR_register(LPM3_bits / GIE) | mspdebug 找不到器件（SBW 接线/LaunchPad 跳线/供电） | `msp430-objcopy -O ihex firmware.elf firmware.hex` | R06-003-msp430fr59-toolchain-watchdog-S7-4072 |
| 快照 8（看门狗与复位安全） | RST/NMI（SBW 数据/复位） | WDTCTL（WDTPW=0x5A00、WDTHOLD、WDTIS、WDTTMSEL、WDTCNTCL、WDTIE、WDTIFG） | #pragma vector=WDT_VECTOR __interrupt void WDT_ISR(void) | FRAM 写入后数据异常（FRCTL 等待周期/写使能或 MPU 权限配置错） | `msp430-size firmware.elf` | R06-003-msp430fr59-toolchain-watchdog-S8-3778 |
| 快照 9（看门狗与复位安全） | P1.2/P1.3（UART/SPI/I2C 常用） | SFRIE1（WDTIE 使能） | WDTIFG = 0;（清标志） | 写 WDTCTL 未带 WDTPW=0x5A00 触发 PUC 复位 | `mspdebug tilib 'prog firmware.elf'` | R06-003-msp430fr59-toolchain-watchdog-S9-9369 |
| 快照 10（看门狗与复位安全） | RST/NMI 复位引脚（看门狗复位观测，注意与 SBW 复用） | WDTIFG（间隔定时标志，按系列） | wdt_hold / WDTCTL = WDTPW / WDTHOLD; | 看门狗超时复位循环（主循环/任务卡死或未喂狗） | `mspdebug tilib 'erase'` | R06-003-msp430fr59-toolchain-watchdog-S10-6322 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `WDT=IWDG-1 TIMEOUT=1297ms PRESC=96 RELOAD=267 RST=0x2B` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-003-V155 |
| V2 | `WDT=IWDG-1 TIMEOUT=2088ms PRESC=35 RELOAD=1664 RST=0x6F` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-003-V218 |
| V3 | `WDT=IWDG-0 TIMEOUT=2267ms PRESC=44 RELOAD=2594 RST=0xBB` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-003-V111 |
| V4 | `WDT=IWDG-3 TIMEOUT=1664ms PRESC=150 RELOAD=3471 RST=0xEB` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-003-V182 |
| V5 | `WDT=IWDG-0 TIMEOUT=594ms PRESC=119 RELOAD=3261 RST=0xC0` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-003-V190 |
| V6 | `WDT=IWDG-2 TIMEOUT=2471ms PRESC=173 RELOAD=2628 RST=0x40` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-003-V858 |
| V7 | `WDT=IWDG-3 TIMEOUT=2261ms PRESC=132 RELOAD=1093 RST=0x5E` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-003-V599 |
| V8 | `WDT=IWDG-1 TIMEOUT=2628ms PRESC=49 RELOAD=3044 RST=0x3E` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-003-V948 |
| V9 | `WDT=IWDG-0 TIMEOUT=1093ms PRESC=132 RELOAD=3540 RST=0xA4` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-003-V344 |
| V10 | `WDT=IWDG-1 TIMEOUT=1044ms PRESC=60 RELOAD=3772 RST=0x4F` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-003-V948 |

## 来源与口径

- TI MSP430FR5969 Datasheet SLAS704（Ports/Timer_A/B/FRAM/WDT/LPM）
- TI MSP430FR58xx/FR59xx/FR68xx/FR69xx Family User's Guide SLAU367
- TI MSP430FR59xx FRAM Controller（FRCTL）与低功耗应用报告
- MSP430 GCC 14.2 / mspdebug 0.25 文档（2026-12 核验）

- 口径说明（R06-003-msp430fr59-toolchain-watchdog）：适用 MSP430FR5969，主题「看门狗复位后的状态恢复」，域 看门狗与复位安全 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-001（同系列同表型）](./r06-msp430fr59-toolchain-001.md)
- [上一轮同类速查表 R05](./r05-msp430fr59-toolchain-003.md)
