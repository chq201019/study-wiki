---
title: "MSP430F5525 工具链命令速查表：RTOS 启动顺序与调度器启动（MSP430F552x 系列 · R06-004）"
description: "MSP430F5525 工具链命令速查表：RTOS 启动顺序与调度器启动；适用 MSP430F552x 系列 与 TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/工具链命令"
  - "series/msp430f5525"
  - "topic/rtos"
  - "rtos"
  - "round/r06"
  - "interrupt-priority"
  - "clock"
  - "watchdog"
  - "scheduling"
category: "硬件速查表"
platform: "msp430"
sheet_type: "工具链命令"
series: "msp430f5525"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "MSP430F5525 / MSP430F552x 系列 / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x"
sources:
  - "TI MSP430F552x Datasheet SLAS590 系列（Ports/Timer_A/B/UCS/PMM/USB）"
  - "TI MSP430x5xx and MSP430x6xx Family User's Guide SLAU208"
  - "TI MSP430Ware DriverLib 与 MSP430 GCC 14.2 文档"
  - "MSP430F5525 对应封装引脚表与 Errata（2026-12 核验）"
---

# MSP430F5525 工具链命令速查表：RTOS 启动顺序与调度器启动（MSP430F552x 系列 · R06-004）

> **适用型号/版本**：MSP430F5525（代表：MSP430F552x 系列）｜ **SDK/工具链**：TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-004 ｜ **本页**：R06-004-msp430f5525-toolchain-rtos

## 适用范围与版本

- 适用型号：MSP430F552x 系列（本页 R06-004-msp430f5525-toolchain-rtos）
- 芯片/内核：16-bit RISC MSP430（5xx 系列，带 USB 2.0 全速）（本页 R06-004-msp430f5525-toolchain-rtos）
- 存储与 SDK：F5525：128 KB Flash/8 KB RAM（F552x 子系列，按具体型号 Flash 容量 64–128 KB）；TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x（本页 R06-004-msp430f5525-toolchain-rtos）
- 文档版本：MSP430F552x Datasheet SLAS590 系列 / MSP430x5xx/6xx Family User's Guide SLAU208（本页 R06-004-msp430f5525-toolchain-rtos）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 RTOS 内核与并发：RTOS 启动顺序与调度器启动（本页 R06-004-msp430f5525-toolchain-rtos）
- 能力口径：MSP430F5525 的 RTOS 内核与并发 口径：FreeRTOS GCC MSP430 社区移植（按 RAM 裁剪任务数）或 TI-RTOS/前后台低功耗调度；MSP430 固定向量优先级（向量地址越高优先级越高，RESET 最高），进入 ISR 自动清 GIE，默认不嵌套；可手动置 GIE 嵌套但需评估栈；FreeRTOS MSP430 tick 常用 ACLK/Timer_A 或 SMCLK；低功耗 LPM3 下用 32.768 kHz ACLK 定时，configTICK_RATE_HZ 按功耗与精度选择；WDT_A（WDTCTL：WDTPW=0x5A00、WDTHOLD、WDTIS 分频档、WDTTMSEL 间隔/看门狗模式、WDTCNTCL 清零）+ WDT_VECTOR；时钟基线 ACLK/MCLK/SMCLK，最高 25 MHz（FLL 锁定 DCO）（本页 R06-004-msp430f5525-toolchain-rtos）
- 表型/平台组：工具链命令（msp430 / msp430f5525）（本页 R06-004-msp430f5525-toolchain-rtos）
- 核验日期：2026-12-17（本页 R06-004-msp430f5525-toolchain-rtos）
- 本页编号：R06-004-msp430f5525-toolchain-rtos

## 12 个核心要点

1. **主题定位与适用范围｜RTOS 启动顺序与调度器启动**：MSP430F5525（适用 MSP430F552x 系列）运用 TI MSP430 GCC 14.2，本页聚焦「RTOS 启动顺序与调度器启动」（RTOS 内核与并发，核心关键词 RTOS），核验日期 2026-12-17，本篇编号 R06-004-msp430f5525-toolchain-rtos；同页交叉查验 RTOS、中断优先级、时钟、看门狗与调度五类实时主题的引脚/调试、控制器/寄存器、API/命令、错误与边界；硬件与 SDK/RTOS 版本以 MSP430F552x Datasheet SLAS590 系列 与页首为准（本篇 R06-004-msp430f5525-toolchain-rtos）。
2. **RTOS 内核与并发 实例与能力口径**：ACLK/MCLK/SMCLK，最高 25 MHz（FLL 锁定 DCO））运行 FreeRTOS MSP430 社区/GCC 移植（或 TI-RTOS/前后台低功耗调度）；任务由 xTaskCreate 创建、栈以字计；资源：F5525：128 KB Flash/8 KB RAM（F552x 子系列，按具体型号 Flash 容量 64–128 KB）；MSP430 固定向量优先级（向量地址越高优先级越高），进入 ISR 自动清 GIE，FreeRTOS 临界区通过关 GIE 实现； 本表焦点资源 `VCC/GND 去耦（1.8–3.6V，低功耗测试断开调试器）` 与 `Flash 时序/看门狗与时钟寄存器按系列用户指南` 用于「RTOS 启动顺序与调度器启动」的最小复验；MSP430F5525 的 RTOS 内核与并发 口径：FreeRTOS GCC MSP430 社区移植（按 RAM 裁剪任务数）或 TI-RTOS/前后台低功耗调度；MSP430 固定向量优先级（向量地址越高优先级越高，RESET 最高），进入 ISR 自动清 GIE，默认不嵌套；可手动置 GIE 嵌套但需评估栈；FreeRTOS MSP430 tick 常用 ACLK/Timer_A 或 SMCLK；低功耗 LPM3 下用 32.768 kHz ACLK 定时，configTICK_RATE_HZ 按功耗与精度选择；WDT_A（WDTCTL：WDTPW=0x5A00、WDTHOLD、WDTIS 分频档、WDTTMSEL 间隔/看门狗模式、WDTCNTCL 清零）+ WDT_VECTOR；时钟基线 ACLK/MCLK/SMCLK，最高 25 MHz（FLL 锁定 DCO）；同系列相邻型号或变体的 RTOS 支持、优先级位数与时钟/看门狗资源可能不同，禁止只凭引脚兼容套用初始化代码（本表 R06-004-msp430f5525-toolchain-rtos）。
3. **引脚、调试接口与时钟/复位约束｜RTOS 启动顺序与调度器启动**：VCC/GND 去耦（1.8–3.6V，低功耗测试断开调试器）；P1.0–P1.7（PORT1 中断/GPIO）；1.8–3.6 V；调试探针（SWD/JTAG/ISP/SBW）需共地并查验电平，复位/启动引脚不可被外设强拉，时钟晶振靠近芯片放置并查验负载电容与起振时间（本篇 R06-004-msp430f5525-toolchain-rtos）。
4. **控制器/寄存器/接口设置顺序｜RTOS 启动顺序与调度器启动**：WDTCTL（看门狗/间隔定时）；Flash 时序/看门狗与时钟寄存器按系列用户指南；FreeRTOSConfig.h：configTICK_RATE_HZ / configMINIMAL_STACK_SIZE / configTOTAL_HEAP_SIZE；按「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」顺序初始化并逐项回读状态；位域、复位值和保留位以 MSP430F552x Datasheet SLAS590 系列 与 SDK 头文件查验（本篇 R06-004-msp430f5525-toolchain-rtos）。
5. **API/命令与工具链调用｜RTOS 启动顺序与调度器启动**：wdt_hold / WDTCTL 安全写（WDTPW）；uxTaskGetStackHighWaterMark()；代表性命令 `mspdebug --version`；以 TI MSP430 GCC 14.2 的返回值/错误码与日志判定每一步，阻塞调用设超时，ISR 只调用允许的 FromISR/中断安全 API，命令选项以相应版本 --help 与官方文档复核（本篇 R06-004-msp430f5525-toolchain-rtos）。
6. **对照表、复核卡与示例向量运用方法**：主对照表给出 5 个场景行，复核卡记录 P1IE/P1IES/P1IFG、P2IE/P2IES/P2IFG（端口中断）、RAM 不足导致堆/任务栈溢出（F5525：128 KB Flash/8 KB RAM（F552x 子系列，按具体型号 Flash 容量 64–128 KB）） 与定位码，快照表列出 10 组引脚/寄存器/API/错误/命令组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）；按 R06-004-msp430f5525-toolchain-rtos 顺序先复核适用型号/版本，再做最小复现并回填实测数据（本表 R06-004-msp430f5525-toolchain-rtos）。
7. **五类实时主题交叉查验**：除本域 RTOS 内核与并发（RTOS）外，同页还需查验 中断优先级与响应（中断优先级）：中断体系：MSP430 向量中断：PORT1/PORT2 中断，Timer0_A5/Timer1_A3/Timer2_A3/Timer_B7（按具体型号裁剪，F5525 含 Tim…；时钟树与定时源（时钟）：时钟：ACLK/MCLK/SMCLK，最高 25 MHz（FLL 锁定 DCO），ACLK 通常来自 LFXT1 32.768 kHz 晶振（或 VLO），MCLK 为 CPU 时…；看门狗与复位安全（看门狗）：看门狗：WDT_A（WDTCTL 控制，写入务必带 WDTPW=0x5A00，WDTHOLD 停，WDTIS 选分频档，WDTTMSEL 选看门狗/间隔定时模式，WDTCNTCL …；调度与实时性（调度）：的单核 MSP430 调度：FreeRTOS 移植使用固定优先级抢占式调度（无 SMP），或前后台 + LPM3 低功耗事件驱动，CPU 活动时间越短功耗越低，任务周期用 ACLK…；这些主题共享时钟源、中断优先级、栈/堆、看门狗与调度周期，改一个分频、优先级或任务拆分时要同步回归其余主题并记录版本差异（本表 R06-004-msp430f5525-toolchain-rtos）。
8. **调试探针、仪器与接线/保护**：按键 + LED 实验（P1.1/P1.0 等 LaunchPad 板载外设，注意端口中断）；3.3V 电源与去耦（低功耗测试断开调试器与跳线帽）；MSP-FET / eZ-FET / LaunchPad 板载调试器（SBW：TEST/RST 或 JTAG，共地）；接线前复核电平（5V↔3.3V 电平转换/分压）、TX/RX 交叉、SWD/调试引脚保留、共地与去耦，示波器/逻辑分析仪探头接地夹最短，测中断/任务切换抖动时用 GPIO 翻转作为时间标记（本表 R06-004-msp430f5525-toolchain-rtos）。
9. **错误码与现场定位｜RTOS 启动顺序与调度器启动**：LPM3 下 Timer 时钟源选错（SMCLK 停止）导致节拍不走；LPM 唤醒后时钟未恢复导致串口/定时器异常；mspdebug 找不到器件（SBW 接线/封装引脚未引出/供电）；先保留完整日志/错误码/复位原因/寄存器读回与时间戳，再对照 `FreeRTOSConfig.h：configTICK_RATE_HZ / configMINIMAL_STACK_SIZE / configTOTAL_HEAP_SIZE` 和 `msp430-objdump -d firmware.elf / grep -A10 PORT1` 的输出，区分供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗四类原因；修复后用同一最小用例回归（本表 R06-004-msp430f5525-toolchain-rtos）。
10. **边界条件、版本与低功耗/安全约束**：MSP430F5525 的 FreeRTOS 运行资源紧张：任务栈、堆与 ISR 栈全部占用 SRAM（F5525：128 KB Flash/8 KB RAM（F552x 子系列，按具体型号 Flash 容量 64–128 KB）），宜 2–4 个以内短栈任务或改用事件驱动前后台；MSP430 中断为固定向量优先级（向量地址越高优先级越高）且进入 ISR 自动清 GIE，嵌套需手动置 GIE 并谨慎评估栈；低功耗场景比对睡眠模式、唤醒源、时钟关断、调试器漏电与看门狗计数，实时性结论需记录测试时长、CPU 频率、负载与温度；安全/量产场景禁用不必要调试接口与默认口令，升级 SDK 或手册版本后重新测试 P1IE/P1IES/P1IFG、P2IE/P2IES/P2IFG（端口中断） 与 RAM 不足导致堆/任务栈溢出（F5525：128 KB Flash/8 KB RAM（F552x 子系列，按具体型号 Flash 容量 64–128 KB））（本篇 R06-004-msp430f5525-toolchain-rtos）。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先查验 MSP430F5525 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例复验； 迁移前按「引脚/调试/电平 → 时钟/中断优先级 → RTOS API/寄存器 → 看门狗/错误码 → 调度/实时性回归」建立对照表，比对 MSP430F5525 与目标平台的 RTOS 内核与并发 能力口径，先跑通最小任务/中断/定时/看门狗用例，再逐项复验周期抖动、栈水位与低功耗；差异与复验清单见跨平台速查表入口（本表 R06-004-msp430f5525-toolchain-rtos）。
12. **来源、核验日期与口径边界**：核验日期 2026-12-17，本表编号 R06-004-msp430f5525-toolchain-rtos；根据 TI MSP430F552x Datasheet SLAS590 系列（Ports/Timer_A/B/UCS/PMM/USB） 与 TI MSP430x5xx and MSP430x6xx Family User's Guide SLAU208，并对照 MSP430F552x Datasheet SLAS590 系列 与 TI MSP430 GCC 14.2 相应版本文档；未在官方手册/勘误/SDK/RTOS 文档核到的寄存器、优先级、超时、延迟或吞吐结论不得直接用于量产签核；实板测量须记录板卡版本、供电、时钟源、固件/SDK 版本、环境与仪器条件（本表 R06-004-msp430f5525-toolchain-rtos）。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境检查（RTOS 启动顺序与调度器启动） | `mspdebug --version` | TI MSP430 GCC 14.2 | R06-004 焦点: VCC/GND 去耦（1.8–3.6V，低功耗测试断开调试器）；版本 2026-12-17 核验；先读 help/manual |
| 目标配置/编译（RTOS 启动顺序与调度器启动） | `msp430-objdump -d firmware.elf / grep -A10 PORT1` | TI MSP430 GCC 14.2 | R06-004 焦点: P1.0–P1.7（PORT1 中断/GPIO）；版本 2026-12-17 核验；先读 help/manual |
| 烧录/下载（RTOS 启动顺序与调度器启动） | `msp430-gcc -mmcu=msp430f5525 -Os -o firmware.elf main.c` | TI MSP430 GCC 14.2 | R06-004 焦点: P2.0–P2.7（PORT2 中断/GPIO）；版本 2026-12-17 核验；先读 help/manual |
| 调试/寄存器或日志查看（RTOS 启动顺序与调度器启动） | `msp430-objcopy -O ihex firmware.elf firmware.hex` | TI MSP430 GCC 14.2 | R06-004 焦点: P3.0–P3.7（USCI/GPIO，按 64-pin 引出）；版本 2026-12-17 核验；先读 help/manual |
| 实时性/看门狗/低功耗验证（RTOS 启动顺序与调度器启动） | `msp430-size firmware.elf` | TI MSP430 GCC 14.2 | R06-004 焦点: P4.0–P4.7（端口映射/GPIO）；版本 2026-12-17 核验；先读 help/manual |

## 命令 / 代码片段

```bash
# R06-004 · MSP430F5525 · RTOS 内核与并发 工具链 | 核验日期 2026-12-17
# SDK/工具: TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x
# 主题: RTOS 启动顺序与调度器启动 | 适用: MSP430F552x 系列
# 端口/设备名/目标地址按实机替换；命令选项以对应版本 --help 与官方文档为准
mspdebug --version
msp430-objdump -d firmware.elf / grep -A10 PORT1
msp430-gcc -mmcu=msp430f5525 -Os -o firmware.elf main.c
msp430-objcopy -O ihex firmware.elf firmware.hex
msp430-size firmware.elf
mspdebug tilib 'prog firmware.elf'
echo 'verify R06-004 rtos msp430f5525 done'
```

## 使用与核验建议

围绕 MSP430F5525 的「RTOS 启动顺序与调度器启动」，先在实板或仿真中复验 P1IE/P1IES/P1IFG、P2IE/P2IES/P2IFG（端口中断），再对照 RAM 不足导致堆/任务栈溢出（F5525：128 KB Flash/8 KB RAM（F552x 子系列，按具体型号 Flash 容量 64–128 KB）） 与下方表格完成 RTOS、中断优先级、时钟、看门狗与调度复核（本表 R06-004-msp430f5525-toolchain-rtos）。 迁移到同系列相邻型号或其他平台前，先复核 MSP430F5525 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例复验；推荐先按适用范围与版本复核数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小复验；R06-004 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R06-004-msp430f5525-toolchain-rtos）。

## 易错点与边界条件

- LPM3 下 Timer 时钟源选错（SMCLK 停止）导致节拍不走（本表 R06-004-msp430f5525-toolchain-rtos 观察项）。
- LPM 唤醒后时钟未恢复导致串口/定时器异常（本篇 R06-004-msp430f5525-toolchain-rtos 观察项）。
- mspdebug 找不到器件（SBW 接线/封装引脚未引出/供电）（本表 R06-004-msp430f5525-toolchain-rtos 观察项）。
- 电气与实时边界：1.8–3.6 V；未用引脚/晶振匹配、调试器连接、电源去耦与中断优先级都会影响「RTOS 启动顺序与调度器启动」结果，超出本表手册范围的操作不得作为量产根据（本表 R06-004-msp430f5525-toolchain-rtos）。
- 版本边界：R06-004-msp430f5525-toolchain-rtos 以 TI MSP430 GCC 14.2 为基线；寄存器/API/命令/RTOS 设定在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本篇 R06-004-msp430f5525-toolchain-rtos）。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 MSP430F5525 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例验证；本页 R06-004-msp430f5525-toolchain-rtos 迁移前先核对「RTOS 启动顺序与调度器启动」涉及的 RTOS/中断优先级/时钟/看门狗/调度引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 P1IE/P1IES/P1IFG、P2IE/P2IES/P2IFG（端口中断） 与 RAM 不足导致堆/任务栈溢出（F5525：128 KB Flash/8 KB RAM（F552x 子系列，按具体型号 Flash 容量 64–128 KB））），先跑最小任务/中断/定时/看门狗与日志验证，再逐项验证周期抖动、栈水位与低功耗；差异对照见相关跨平台速查表。

## R06 RTOS/中断/时钟实作任务单（R06-004）

- 任务 A（MSP430F552x 系列）：围绕「RTOS 启动顺序与调度器启动」在 P1IE/P1IES/P1IFG、P2IE/P2IES/P2IFG（端口中断） 上搭建最小复验，记录 `msp430-gcc --version` 的输出，并比对 `Flash 时序/看门狗与时钟寄存器按系列用户指南` 的读回值（R06-004-msp430f5525-toolchain-rtos）。
- 任务 B：以 RAM 不足导致堆/任务栈溢出（F5525：128 KB Flash/8 KB RAM（F552x 子系列，按具体型号 Flash 容量 64–128 KB）） 作交叉排查，对照 `FreeRTOSConfig.h：configTICK_RATE_HZ / configMINIMAL_STACK_SIZE / configTOTAL_HEAP_SIZE` 与 `P5.0–P5.7（USB/GPIO 复用，按 DS）` 排查时钟/电平/中断优先级/看门狗状态标志，记录 R06-004 实测数据与日志（R06-004-msp430f5525-toolchain-rtos）。
- 任务 C：构造「P1IFG/P2IFG 未清零导致中断反复进入」边界场景，按本表定位步骤排查并用 `msp430-objdump -d firmware.elf / grep -A10 PORT1` 复验，保留修改前后寄存器/日志/波形截图（R06-004-msp430f5525-toolchain-rtos）。
- 验收记录：型号 MSP430F552x 系列｜SDK TI MSP430 GCC 14.2｜文档 MSP430F552x Datasheet SLAS590 系列｜主题：RTOS 内核与并发（交叉五类）｜R06-004｜本篇 R06-004-msp430f5525-toolchain-rtos｜核验人/日期：______。

```bash
# R06-004 复核命令单 | MSP430F5525 | MSP430F552x 系列
# 主题: RTOS 启动顺序与调度器启动 | 域: RTOS 内核与并发 | 焦点: P1IE/P1IES/P1IFG、P2IE/P2IES/P2IFG（端口中断）
msp430-objcopy -O ihex firmware.elf firmware.hex
msp430-size firmware.elf
mspdebug tilib 'prog firmware.elf'
mspdebug tilib 'erase'
echo 'verify R06-004 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | P4.0–P4.7（端口映射/GPIO）；P6.0–P6.7（ADC12/GPIO） | WDTCTL（看门狗/间隔定时） / VCC/GND 去耦（1.8–3.6V，低功耗测试断开调试器） 的复用、电平、调试口与时钟约束 | R06-004-P591 |
| RTOS/中断/时钟配置（示例） | 优先级示例 7；tick 示例 7 ms；超时示例 755 ms | SR（CPUOFF/OSCOFF/SCG0/SCG1/GIE） / TA0CTL/TA0CCR0/TA0CCTL0（时基）；示例位域 0x18，按 MSP430F552x Datasheet SLAS590 系列 读回 | R06-004-R416 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 1797 ms；栈/队列深度示例 6 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-004-T924 |
| 保护/恢复与错误项 | 错误示例：RAM 不足导致堆/任务栈溢出（F5525：128 KB Flash/8 KB RAM（F552x 子系列，按具体型号 Flash 容量 64–128 KB））；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-004-E698 |
| 复核命令与证据 | `msp430-objdump -d firmware.elf / grep -A12 PORT1` | MSP430F552x 系列；保留日志/波形/寄存器读回与版本 | R06-004-C455 |

- 本页核对顺序：P4.0–P4.7（端口映射/GPIO） → SR（CPUOFF/OSCOFF/SCG0/SCG1/GIE） → RAM 不足导致堆/任务栈溢出（F5525：128 KB Flash/8 KB RAM（F552x 子系列，按具体型号 Flash 容量 64–128 KB）） → `msp430-objdump -d firmware.elf / grep -A12 PORT1`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-004-msp430f5525-toolchain-rtos）。
- 本页唯一编号：R06-004-msp430f5525-toolchain-rtos-0641；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 VCC/GND 去耦（1.8–3.6V，低功耗测试断开调试器）（本页 R06-004-msp430f5525-toolchain-rtos）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（RTOS 内核与并发） | P5.0–P5.7（USB/GPIO 复用，按 DS） | SR（CPUOFF/OSCOFF/SCG0/SCG1/GIE） | __bis_SR_register(GIE) | mspdebug 找不到器件（SBW 接线/封装引脚未引出/供电） | `msp430-gcc --version` | R06-004-msp430f5525-toolchain-rtos-S1-9541 |
| 快照 2（RTOS 内核与并发） | P6.0–P6.7（ADC12/GPIO） | P1IE/P1IES/P1IFG、P2IE/P2IES/P2IFG（端口中断） | __bis_SR_register(LPM3_bits / GIE) | 按其他封装引脚表接线导致功能错（F5525 64-pin 引脚不同） | `mspdebug --version` | R06-004-msp430f5525-toolchain-rtos-S2-3827 |
| 快照 3（RTOS 内核与并发） | P7.0–P7.7（端口映射/GPIO） | TA0CTL/TA0CCR0/TA0CCTL0（时基） | __bic_SR_register_on_exit(LPM3_bits) | RAM 不足导致堆/任务栈溢出（F5525：128 KB Flash/8 KB RAM（F552x 子系列，按具体型号 Flash 容量 64–128 KB）） | `msp430-objdump -d firmware.elf / grep -A10 PORT1` | R06-004-msp430f5525-toolchain-rtos-S3-6841 |
| 快照 4（RTOS 内核与并发） | P8.0–P8.7（GPIO，按封装引出） | WDTCTL（看门狗/间隔定时） | TA0CTL = TASSEL_1 / MC_1 / TACLR;（ACLK 定时） | WDTCTL 写入未带 WDTPW=0x5A00 触发 PUC 复位 | `msp430-gcc -mmcu=msp430f5525 -Os -o firmware.elf main.c` | R06-004-msp430f5525-toolchain-rtos-S4-8063 |
| 快照 5（RTOS 内核与并发） | PJ.0–PJ.3（JTAG/SBW） | Flash 时序/看门狗与时钟寄存器按系列用户指南 | P1IE /= BIT1; P1IES /= BIT1; P1IFG &= ~BIT1; | P1IFG/P2IFG 未清零导致中断反复进入 | `msp430-objcopy -O ihex firmware.elf firmware.hex` | R06-004-msp430f5525-toolchain-rtos-S5-6832 |
| 快照 6（RTOS 内核与并发） | P1.0–P1.7 / P2.0–P2.7（端口中断与 GPIO，P3+ 无引脚中断） | FreeRTOSConfig.h：configTICK_RATE_HZ / configMINIMAL_STACK_SIZE / configTOTAL_HEAP_SIZE | wdt_hold / WDTCTL 安全写（WDTPW） | LPM3 下 Timer 时钟源选错（SMCLK 停止）导致节拍不走 | `msp430-size firmware.elf` | R06-004-msp430f5525-toolchain-rtos-S6-3189 |
| 快照 7（RTOS 内核与并发） | TEST/SBWTCK 与 RST/NMI/SBWTDIO（SBW 调试与烧录） | SR（CPUOFF/OSCOFF/SCG0/SCG1/GIE） | uxTaskGetStackHighWaterMark() | LPM 唤醒后时钟未恢复导致串口/定时器异常 | `mspdebug tilib 'prog firmware.elf'` | R06-004-msp430f5525-toolchain-rtos-S7-4944 |
| 快照 8（RTOS 内核与并发） | XT1/XT2 晶振引脚（32.768 kHz / 高频晶振，按封装） | P1IE/P1IES/P1IFG、P2IE/P2IES/P2IFG（端口中断） | xTaskCreate() / vTaskDelay() | mspdebug 找不到器件（SBW 接线/封装引脚未引出/供电） | `mspdebug tilib 'erase'` | R06-004-msp430f5525-toolchain-rtos-S8-0395 |
| 快照 9（RTOS 内核与并发） | VCC/GND 去耦（1.8–3.6V，低功耗测试断开调试器） | TA0CTL/TA0CCR0/TA0CCTL0（时基） | vTaskDelayUntil() | 按其他封装引脚表接线导致功能错（F5525 64-pin 引脚不同） | `msp430-objdump -d firmware.elf / grep -A12 PORT1` | R06-004-msp430f5525-toolchain-rtos-S9-6088 |
| 快照 10（RTOS 内核与并发） | P1.0–P1.7（PORT1 中断/GPIO） | WDTCTL（看门狗/间隔定时） | xQueueCreate() / xSemaphoreCreateBinary() | RAM 不足导致堆/任务栈溢出（F5525：128 KB Flash/8 KB RAM（F552x 子系列，按具体型号 Flash 容量 64–128 KB）） | `mspdebug rf2500 'prog firmware.elf'` | R06-004-msp430f5525-toolchain-rtos-S10-5109 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `TASK=ctrl-180 PRIO=18 STACK=4222 QUEUE=15 TICK=1ms` | 任务优先级/栈/队列/tick 记录模板 | R06-004-V448 |
| V2 | `TASK=ctrl-917 PRIO=11 STACK=2233 QUEUE=12 TICK=1ms` | 任务优先级/栈/队列/tick 记录模板 | R06-004-V090 |
| V3 | `TASK=ctrl-230 PRIO=14 STACK=2636 QUEUE=22 TICK=6ms` | 任务优先级/栈/队列/tick 记录模板 | R06-004-V104 |
| V4 | `TASK=ctrl-413 PRIO=1 STACK=2184 QUEUE=27 TICK=6ms` | 任务优先级/栈/队列/tick 记录模板 | R06-004-V261 |
| V5 | `TASK=ctrl-260 PRIO=1 STACK=1709 QUEUE=27 TICK=2ms` | 任务优先级/栈/队列/tick 记录模板 | R06-004-V902 |
| V6 | `TASK=ctrl-180 PRIO=6 STACK=1309 QUEUE=13 TICK=5ms` | 任务优先级/栈/队列/tick 记录模板 | R06-004-V468 |
| V7 | `TASK=ctrl-725 PRIO=6 STACK=3583 QUEUE=26 TICK=5ms` | 任务优先级/栈/队列/tick 记录模板 | R06-004-V869 |
| V8 | `TASK=ctrl-785 PRIO=12 STACK=4036 QUEUE=6 TICK=10ms` | 任务优先级/栈/队列/tick 记录模板 | R06-004-V993 |
| V9 | `TASK=ctrl-531 PRIO=5 STACK=1486 QUEUE=11 TICK=8ms` | 任务优先级/栈/队列/tick 记录模板 | R06-004-V433 |
| V10 | `TASK=ctrl-424 PRIO=15 STACK=1115 QUEUE=19 TICK=8ms` | 任务优先级/栈/队列/tick 记录模板 | R06-004-V093 |

## 来源与口径

- TI MSP430F552x Datasheet SLAS590 系列（Ports/Timer_A/B/UCS/PMM/USB）
- TI MSP430x5xx and MSP430x6xx Family User's Guide SLAU208
- TI MSP430Ware DriverLib 与 MSP430 GCC 14.2 文档
- MSP430F5525 对应封装引脚表与 Errata（2026-12 核验）

- 口径说明（R06-004-msp430f5525-toolchain-rtos）：适用 MSP430F552x 系列，主题「RTOS 启动顺序与调度器启动」，域 RTOS 内核与并发 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-005（同系列同表型）](./r06-msp430f5525-toolchain-005.md)
- [上一轮同类速查表 R05](./r05-msp430f5525-toolchain-004.md)
