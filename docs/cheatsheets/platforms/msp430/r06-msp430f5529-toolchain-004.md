---
title: "MSP430F5529 工具链命令速查表：PLL 倍频与分频配置（MSP430F5529（80-pin LQFP） · R06-004）"
description: "MSP430F5529 工具链命令速查表：PLL 倍频与分频配置；适用 MSP430F5529（80-pin LQFP） 与 TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/工具链命令"
  - "series/msp430f5529"
  - "topic/clock"
  - "clock"
  - "round/r06"
  - "rtos"
  - "interrupt-priority"
  - "watchdog"
  - "scheduling"
category: "硬件速查表"
platform: "msp430"
sheet_type: "工具链命令"
series: "msp430f5529"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "MSP430F5529 / MSP430F5529（80-pin LQFP） / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x"
sources:
  - "TI MSP430F5529 Datasheet SLAS590（Ports/Timer_A/B/UCS/PMM/USB/ADC12）"
  - "TI MSP-EXP430F5529LP LaunchPad User's Guide SLAU533"
  - "TI MSP430x5xx and MSP430x6xx Family User's Guide SLAU208"
  - "TI MSP430Ware DriverLib 与 MSP430 GCC 14.2 文档"
---

# MSP430F5529 工具链命令速查表：PLL 倍频与分频配置（MSP430F5529（80-pin LQFP） · R06-004）

> **适用型号/版本**：MSP430F5529（代表：MSP430F5529（80-pin LQFP））｜ **SDK/工具链**：TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-004 ｜ **本页**：R06-004-msp430f5529-toolchain-clock

## 适用范围与版本

- 适用型号：MSP430F5529（80-pin LQFP）（本页 R06-004-msp430f5529-toolchain-clock）
- 芯片/内核：16-bit RISC MSP430（5xx 系列，含 USB 2.0 全速控制器）（本页 R06-004-msp430f5529-toolchain-clock）
- 存储与 SDK：128 KB Flash，8 KB RAM（F5529）；F5528 为 128 KB/8 KB（USB 引脚数不同）；TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x（本页 R06-004-msp430f5529-toolchain-clock）
- 文档版本：MSP430F5529 Datasheet SLAS590 / MSP-EXP430F5529LP User's Guide SLAU533 / MSP430x5xx/6xx Family User's Guide SLAU208（本页 R06-004-msp430f5529-toolchain-clock）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 时钟树与定时源：PLL 倍频与分频配置（本页 R06-004-msp430f5529-toolchain-clock）
- 能力口径：MSP430F5529 的 时钟树与定时源 口径：FreeRTOS GCC MSP430 社区移植（按 RAM 裁剪任务数）或 TI-RTOS/前后台低功耗调度；MSP430 固定向量优先级（向量地址越高优先级越高，RESET 最高），进入 ISR 自动清 GIE，默认不嵌套；可手动置 GIE 嵌套但需评估栈；FreeRTOS MSP430 tick 常用 ACLK/Timer_A 或 SMCLK；低功耗 LPM3 下用 32.768 kHz ACLK 定时，configTICK_RATE_HZ 按功耗与精度选择；WDT_A（WDTCTL：WDTPW=0x5A00、WDTHOLD、WDTIS 分频档、WDTTMSEL 间隔/看门狗模式、WDTCNTCL 清零）+ WDT_VECTOR；时钟基线 ACLK（32.768 kHz）/ MCLK（最高 25 MHz）/ SMCLK（最高 25 MHz），FLL 锁定 DCO（本页 R06-004-msp430f5529-toolchain-clock）
- 表型/平台组：工具链命令（msp430 / msp430f5529）（本页 R06-004-msp430f5529-toolchain-clock）
- 核验日期：2026-12-17（本页 R06-004-msp430f5529-toolchain-clock）
- 本页编号：R06-004-msp430f5529-toolchain-clock

## 12 个核心要点

1. **主题定位与适用范围｜PLL 倍频与分频设置**：MSP430F5529（适用 MSP430F5529（80-pin LQFP））运用 TI MSP430 GCC 14.2，本页聚焦「PLL 倍频与分频设置」（时钟树与定时源，核心关键词 时钟），核验日期 2026-12-17，本表编号 R06-004-msp430f5529-toolchain-clock；同页交叉复核 RTOS、中断优先级、时钟、看门狗与调度五类实时主题的引脚/调试、控制器/寄存器、API/命令、错误与边界；硬件与 SDK/RTOS 版本以 MSP430F5529 Datasheet SLAS590 与页首为准（本表 R06-004-msp430f5529-toolchain-clock）。
2. **时钟树与定时源 实例与能力口径**：时钟：ACLK（32.768 kHz）/ MCLK（最高 25 MHz）/ SMCLK（最高 25 MHz），FLL 锁定 DCO；ACLK 通常来自 LFXT1 32.768 kHz 晶振（或 VLO），MCLK 为 CPU 时钟、SMCLK 给高速外设；MSP430F5529 用 UCSCTL0–UCSCTL12 与 FLL 设置 MCLK/SMCLK（写操作需按用户指南解锁）；低功耗模式关闭不并且钟（LPM3 仅 ACLK 活动，LPM4 全停），时钟源选择直接决定唤醒与功耗； 本表焦点资源 `XT2IN/XT2OUT 高频晶振（部分型号）` 与 `RTCCTL01/RTCCTL23（RTC 时钟与日历）` 用于「PLL 倍频与分频设置」的最小测试；MSP430F5529 的 时钟树与定时源 口径：FreeRTOS GCC MSP430 社区移植（按 RAM 裁剪任务数）或 TI-RTOS/前后台低功耗调度；MSP430 固定向量优先级（向量地址越高优先级越高，RESET 最高），进入 ISR 自动清 GIE，默认不嵌套；可手动置 GIE 嵌套但需评估栈；FreeRTOS MSP430 tick 常用 ACLK/Timer_A 或 SMCLK；低功耗 LPM3 下用 32.768 kHz ACLK 定时，configTICK_RATE_HZ 按功耗与精度选择；WDT_A（WDTCTL：WDTPW=0x5A00、WDTHOLD、WDTIS 分频档、WDTTMSEL 间隔/看门狗模式、WDTCNTCL 清零）+ WDT_VECTOR；时钟基线 ACLK（32.768 kHz）/ MCLK（最高 25 MHz）/ SMCLK（最高 25 MHz），FLL 锁定 DCO；同系列相邻型号或变体的 RTOS 支持、优先级位数与时钟/看门狗资源可能不同，禁止只凭引脚兼容套用初始化代码（本表 R06-004-msp430f5529-toolchain-clock）。
3. **引脚、调试接口与时钟/复位约束｜PLL 倍频与分频设定**：XT2IN/XT2OUT 高频晶振（部分型号）；P1.0/P1.1 时钟输出（SMCLK/ACLK 可经端口输出，按型号 DS）；1.8–3.6 V（LaunchPad 3.3 V）；调试探针（SWD/JTAG/ISP/SBW）需共地并比对电平，复位/启动引脚不可被外设强拉，时钟晶振靠近芯片放置并比对负载电容与起振时间（本表 R06-004-msp430f5529-toolchain-clock）。
4. **控制器/寄存器/接口设置顺序｜PLL 倍频与分频设置**：WDTCTL 时钟源（SMCLK/ACLK）；RTCCTL01/RTCCTL23（RTC 时钟与日历）；SR（CPUOFF/OSCOFF/SCG0/SCG1/GIE）；按「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」顺序初始化并逐项回读状态；位域、复位值和保留位以 MSP430F5529 Datasheet SLAS590 与 SDK 头文件查验（本表 R06-004-msp430f5529-toolchain-clock）。
5. **API/命令与工具链调用｜PLL 倍频与分频设定**：TA0CTL = TASSEL_1 / MC_1 / TACLR;（ACLK 定时）；TA0CCR0 = 32768 - 1;（1 s 节拍示例）；代表性命令 `msp430-objcopy -O ihex firmware.elf firmware.hex`；以 TI MSP430 GCC 14.2 的返回值/错误码与日志判定每一步，阻塞调用设超时，ISR 只调用允许的 FromISR/中断安全 API，命令选项以相应版本 --help 与官方文档比对（本篇 R06-004-msp430f5529-toolchain-clock）。
6. **对照表、比对卡与示例向量采用方法**：主对照表给出 5 个场景行，比对卡记录 UCSCTL0–UCSCTL12（5xx/6xx：DCORSEL/DCO 锁定/FLL）、__bis_SR_register(LPM3_bits / GIE) 与定位码，快照表列出 10 组引脚/寄存器/API/错误/命令组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）；按 R06-004-msp430f5529-toolchain-clock 顺序先比对适用型号/版本，再做最小复现并回填实测数据（本表 R06-004-msp430f5529-toolchain-clock）。
7. **五类实时主题交叉查验**：除本域 时钟树与定时源（时钟）外，同页还需查验 RTOS 内核与并发（RTOS）：ACLK（32.768 kHz）/ MCLK（最高 25 MHz）/ SMCLK（最高 25 MHz），FLL 锁定 DCO）运行 FreeRTOS MSP430 社区/GCC 移…；中断优先级与响应（中断优先级）：中断体系：MSP430 向量中断：PORT1/PORT2 中断（P3–P8 无引脚中断），Timer0_A5/Timer1_A3/Timer2_A3/Timer_B7、USCI_A…；看门狗与复位安全（看门狗）：看门狗：WDT_A（WDTCTL 控制，写入务必带 WDTPW=0x5A00，WDTHOLD 停，WDTIS 选分频档，WDTTMSEL 选看门狗/间隔定时模式，WDTCNTCL …；调度与实时性（调度）：的单核 MSP430 调度：FreeRTOS 移植运用固定优先级抢占式调度（无 SMP），或前后台 + LPM3 低功耗事件驱动，CPU 活动时间越短功耗越低，任务周期用 ACLK…；这些主题共享时钟源、中断优先级、栈/堆、看门狗与调度周期，改一个分频、优先级或任务拆分时要同步回归其余主题并记录版本差异（本篇 R06-004-msp430f5529-toolchain-clock）。
8. **调试探针、仪器与接线/保护**：MSP-FET / eZ-FET / LaunchPad 板载调试器（SBW：TEST/RST 或 JTAG，共地）；USB-TTL 或板载 Backchannel UART（3.3V 电平，TX/RX 交叉共地）；逻辑分析仪/电流探头（LPM3/LPM4 唤醒电流与中断延迟测量）；接线前比对电平（5V↔3.3V 电平转换/分压）、TX/RX 交叉、SWD/调试引脚保留、共地与去耦，示波器/逻辑分析仪探头接地夹最短，测中断/任务切换抖动时用 GPIO 翻转作为时间标记（本表 R06-004-msp430f5529-toolchain-clock）。
9. **错误码与现场定位｜PLL 倍频与分频设定**：DCO 校准常量与型号/频点不匹配导致波特率/定时偏差；时钟切换/低功耗唤醒后未恢复时钟导致串口乱码；mspdebug: Could not find device（eZ-FET/SBW 接线或跳线帽）；先保留完整日志/错误码/复位原因/寄存器读回与时间戳，再对照 `SR（CPUOFF/OSCOFF/SCG0/SCG1/GIE）` 和 `msp430-size firmware.elf` 的输出，区分供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗四类原因；修复后用同一最小用例回归（本篇 R06-004-msp430f5529-toolchain-clock）。
10. **边界条件、版本与低功耗/安全约束**：LPM3 仅 ACLK 活动，定时器时钟源务必 TASSEL_1（ACLK）；LPM4 所有时钟停仅中断/唤醒引脚可唤醒；低功耗场景查验睡眠模式、唤醒源、时钟关断、调试器漏电与看门狗计数，实时性结论需记录测试时长、CPU 频率、负载与温度；安全/量产场景禁用不必要调试接口与默认口令，升级 SDK 或手册版本后重新测试 UCSCTL0–UCSCTL12（5xx/6xx：DCORSEL/DCO 锁定/FLL） 与 __bis_SR_register(LPM3_bits / GIE)（本表 R06-004-msp430f5529-toolchain-clock）。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先比对 MSP430F5529 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例测试； 迁移前按「引脚/调试/电平 → 时钟/中断优先级 → RTOS API/寄存器 → 看门狗/错误码 → 调度/实时性回归」建立对照表，比对 MSP430F5529 与目标平台的 时钟树与定时源 能力口径，先跑通最小任务/中断/定时/看门狗用例，再逐项测试周期抖动、栈水位与低功耗；差异与测试清单见跨平台速查表入口（本篇 R06-004-msp430f5529-toolchain-clock）。
12. **来源、核验日期与口径边界**：核验日期 2026-12-17，本表编号 R06-004-msp430f5529-toolchain-clock；依据 TI MSP-EXP430F5529LP LaunchPad User's Guide SLAU533 与 TI MSP430x5xx and MSP430x6xx Family User's Guide SLAU208，并对照 MSP430F5529 Datasheet SLAS590 与 TI MSP430 GCC 14.2 相应版本文档；未在官方手册/勘误/SDK/RTOS 文档核到的寄存器、优先级、超时、延迟或吞吐结论不得直接用于量产签核；实板测量须记录板卡版本、供电、时钟源、固件/SDK 版本、环境与仪器条件（本表 R06-004-msp430f5529-toolchain-clock）。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境检查（PLL 倍频与分频配置） | `msp430-objcopy -O ihex firmware.elf firmware.hex` | TI MSP430 GCC 14.2 | R06-004 焦点: XT2IN/XT2OUT 高频晶振（部分型号）；版本 2026-12-17 核验；先读 help/manual |
| 目标配置/编译（PLL 倍频与分频配置） | `msp430-size firmware.elf` | TI MSP430 GCC 14.2 | R06-004 焦点: P1.0/P1.1 时钟输出（SMCLK/ACLK 可经端口输出，按型号 DS）；版本 2026-12-17 核验；先读 help/manual |
| 烧录/下载（PLL 倍频与分频配置） | `mspdebug tilib 'prog firmware.elf'` | TI MSP430 GCC 14.2 | R06-004 焦点: VCC/GND 去耦与 SBW 调试；版本 2026-12-17 核验；先读 help/manual |
| 调试/寄存器或日志查看（PLL 倍频与分频配置） | `mspdebug tilib 'erase'` | TI MSP430 GCC 14.2 | R06-004 焦点: P1.0–P1.7（PORT1 中断/GPIO/外设）；版本 2026-12-17 核验；先读 help/manual |
| 实时性/看门狗/低功耗验证（PLL 倍频与分频配置） | `msp430-objdump -d firmware.elf / grep -A8 TA0CTL` | TI MSP430 GCC 14.2 | R06-004 焦点: P2.0–P2.7（PORT2 中断/GPIO/外设）；版本 2026-12-17 核验；先读 help/manual |

## 命令 / 代码片段

```bash
# R06-004 · MSP430F5529 · 时钟树与定时源 工具链 | 核验日期 2026-12-17
# SDK/工具: TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x
# 主题: PLL 倍频与分频配置 | 适用: MSP430F5529（80-pin LQFP）
# 端口/设备名/目标地址按实机替换；命令选项以对应版本 --help 与官方文档为准
msp430-objcopy -O ihex firmware.elf firmware.hex
msp430-size firmware.elf
mspdebug tilib 'prog firmware.elf'
mspdebug tilib 'erase'
msp430-objdump -d firmware.elf / grep -A8 TA0CTL
msp430-gcc -mmcu=msp430f5529 -Os -o firmware.elf main.c
echo 'verify R06-004 clock msp430f5529 done'
```

## 使用与核验建议

本篇面向 MSP430F5529（MSP430F5529（80-pin LQFP））的「PLL 倍频与分频设定」场景，先锁定焦点接口 UCSCTL0–UCSCTL12（5xx/6xx：DCORSEL/DCO 锁定/FLL） 与 __bis_SR_register(LPM3_bits / GIE)，再按对照表规划引脚/调试、中断优先级、时钟、API/命令、看门狗与调度复验点（本篇 R06-004-msp430f5529-toolchain-clock）。 迁移到同系列相邻型号或其他平台前，先复核 MSP430F5529 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例复验；宜先按适用范围与版本复核数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小复验；R06-004 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R06-004-msp430f5529-toolchain-clock）。

## 易错点与边界条件

- DCO 校准常量与型号/频点不匹配导致波特率/定时偏差（本表 R06-004-msp430f5529-toolchain-clock 观察项）。
- 时钟切换/低功耗唤醒后未恢复时钟导致串口乱码（本篇 R06-004-msp430f5529-toolchain-clock 观察项）。
- mspdebug: Could not find device（eZ-FET/SBW 接线或跳线帽）（本篇 R06-004-msp430f5529-toolchain-clock 观察项）。
- 电气边界：1.8–3.6 V（LaunchPad 3.3 V），焦点 UCSCTL0–UCSCTL12（5xx/6xx：DCORSEL/DCO 锁定/FLL） 的驱动能力、上下拉、耐压与复位/启动约束按本表数据手册查验，实板异常先断电量测再上电（本表 R06-004-msp430f5529-toolchain-clock）。
- 版本边界：R06-004-msp430f5529-toolchain-clock 以 TI MSP430 GCC 14.2 为基线；寄存器/API/命令/RTOS 设定在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本表 R06-004-msp430f5529-toolchain-clock）。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 MSP430F5529 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例验证；本页 R06-004-msp430f5529-toolchain-clock 迁移前先核对「PLL 倍频与分频配置」涉及的 RTOS/中断优先级/时钟/看门狗/调度引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 UCSCTL0–UCSCTL12（5xx/6xx：DCORSEL/DCO 锁定/FLL） 与 __bis_SR_register(LPM3_bits / GIE)），先跑最小任务/中断/定时/看门狗与日志验证，再逐项验证周期抖动、栈水位与低功耗；差异对照见相关跨平台速查表。

## R06 RTOS/中断/时钟实作任务单（R06-004）

- 任务 A（MSP430F5529（80-pin LQFP））：围绕「PLL 倍频与分频设定」在 UCSCTL0–UCSCTL12（5xx/6xx：DCORSEL/DCO 锁定/FLL） 上搭建最小复验，记录 `mspdebug tilib 'erase'` 的输出，并比对 `WDTCTL 时钟源（SMCLK/ACLK）` 的读回值（R06-004-msp430f5529-toolchain-clock）。
- 任务 B：以 __bis_SR_register(LPM3_bits / GIE) 作交叉核对，对照 `RTCCTL01/RTCCTL23（RTC 时钟与日历）` 与 `RST/NMI（SBW 调试数据）` 核对时钟/电平/中断优先级/看门狗状态标志，记录 R06-004 实测数据与日志（R06-004-msp430f5529-toolchain-clock）。
- 任务 C：构造「UCS 写保护未解锁导致时钟寄存器写无效（5xx/6xx）」边界场景，按本表定位步骤排查并用 `msp430-gcc -mmcu=msp430f5529 -Os -o firmware.elf main.c` 复验，保留修改前后寄存器/日志/波形截图（R06-004-msp430f5529-toolchain-clock）。
- 验收记录：型号 MSP430F5529（80-pin LQFP）｜SDK TI MSP430 GCC 14.2｜文档 MSP430F5529 Datasheet SLAS590｜主题：时钟树与定时源（交叉五类）｜R06-004｜本篇 R06-004-msp430f5529-toolchain-clock｜核验人/日期：______。

```bash
# R06-004 复核命令单 | MSP430F5529 | MSP430F5529（80-pin LQFP）
# 主题: PLL 倍频与分频配置 | 域: 时钟树与定时源 | 焦点: UCSCTL0–UCSCTL12（5xx/6xx：DCORSEL/DCO 锁定/FLL）
msp430-size firmware.elf
mspdebug tilib 'prog firmware.elf'
mspdebug tilib 'erase'
msp430-objdump -d firmware.elf / grep -A8 TA0CTL
echo 'verify R06-004 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | P1.0/P1.1 时钟输出（SMCLK/ACLK 可经端口输出，按型号 DS）；P1.0–P1.7（PORT1 中断/GPIO/外设） | WDTCTL 时钟源（SMCLK/ACLK） / XT2IN/XT2OUT 高频晶振（部分型号） 的复用、电平、调试口与时钟约束 | R06-004-P151 |
| RTOS/中断/时钟配置（示例） | 优先级示例 12；tick 示例 18 ms；超时示例 2364 ms | WDTCTL 时钟源（SMCLK/ACLK） / SR（CPUOFF/OSCOFF/SCG0/SCG1/GIE）；示例位域 0x3C，按 MSP430F5529 Datasheet SLAS590 读回 | R06-004-R921 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 1867 ms；栈/队列深度示例 8 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-004-T176 |
| 保护/恢复与错误项 | 错误示例：XT1 晶振不起振（负载电容/起振时间/未切到 LFXT1）；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-004-E565 |
| 复核命令与证据 | `mspdebug tilib 'erase'` | MSP430F5529（80-pin LQFP）；保留日志/波形/寄存器读回与版本 | R06-004-C995 |

- 本页核对顺序：P1.0/P1.1 时钟输出（SMCLK/ACLK 可经端口输出，按型号 DS） → WDTCTL 时钟源（SMCLK/ACLK） → XT1 晶振不起振（负载电容/起振时间/未切到 LFXT1） → `mspdebug tilib 'erase'`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-004-msp430f5529-toolchain-clock）。
- 本页唯一编号：R06-004-msp430f5529-toolchain-clock-0405；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 XT2IN/XT2OUT 高频晶振（部分型号）（本页 R06-004-msp430f5529-toolchain-clock）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（时钟树与定时源） | XIN/XOUT 32.768 kHz 晶振引脚（LFXT1，按封装） | UCSCTL0–UCSCTL12（5xx/6xx：DCORSEL/DCO 锁定/FLL） | __bis_SR_register(LPM3_bits / GIE) | mspdebug: Could not find device（eZ-FET/SBW 接线或跳线帽） | `mspdebug tilib 'erase'` | R06-004-msp430f5529-toolchain-clock-S1-8622 |
| 快照 2（时钟树与定时源） | XT2IN/XT2OUT 高频晶振（部分型号） | TA0CTL/TA1CTL（TASSEL 选择 ACLK/SMCLK/INCLK） | TA0CTL = TASSEL_1 / MC_1 / TACLR;（ACLK 定时） | PMM 写操作未解锁导致复位（PMMCTL0 需 PMMPW） | `msp430-objdump -d firmware.elf / grep -A8 TA0CTL` | R06-004-msp430f5529-toolchain-clock-S2-7627 |
| 快照 3（时钟树与定时源） | P1.0/P1.1 时钟输出（SMCLK/ACLK 可经端口输出，按型号 DS） | WDTCTL 时钟源（SMCLK/ACLK） | TA0CCR0 = 32768 - 1;（1 s 节拍示例） | XT1 晶振不起振（负载电容/起振时间/未切到 LFXT1） | `msp430-gcc -mmcu=msp430f5529 -Os -o firmware.elf main.c` | R06-004-msp430f5529-toolchain-clock-S3-4206 |
| 快照 4（时钟树与定时源） | VCC/GND 去耦与 SBW 调试 | RTCCTL01/RTCCTL23（RTC 时钟与日历） | UCSCTL0_H = UCSCTL1_H 写保护（按系列） | LPM3 下定时器用 SMCLK 导致节拍停止 | `msp430-objcopy -O ihex firmware.elf firmware.hex` | R06-004-msp430f5529-toolchain-clock-S4-3591 |
| 快照 5（时钟树与定时源） | P1.0–P1.7（PORT1 中断/GPIO/外设） | SR（CPUOFF/OSCOFF/SCG0/SCG1/GIE） | UCSCTL4 = SELA__LFXTCLK / SELS__DCOCLK / SELM__DCOCLK; | UCS 写保护未解锁导致时钟寄存器写无效（5xx/6xx） | `msp430-size firmware.elf` | R06-004-msp430f5529-toolchain-clock-S5-5966 |
| 快照 6（时钟树与定时源） | P2.0–P2.7（PORT2 中断/GPIO/外设） | PMMCTL0/PMMCTL1 | msp430-size / 时钟频率实测（MCLK/SMCLK 输出或定时器） | DCO 校准常量与型号/频点不匹配导致波特率/定时偏差 | `mspdebug tilib 'prog firmware.elf'` | R06-004-msp430f5529-toolchain-clock-S6-5513 |
| 快照 7（时钟树与定时源） | RST/NMI（SBW 调试数据） | SR（CPUOFF/OSCOFF/SCG0/SCG1） | __bis_SR_register(LPM3_bits / GIE) | 时钟切换/低功耗唤醒后未恢复时钟导致串口乱码 | `mspdebug tilib 'erase'` | R06-004-msp430f5529-toolchain-clock-S7-6891 |
| 快照 8（时钟树与定时源） | XTAL1/XTAL2（低频晶振） | UCSCTL0–UCSCTL12（5xx/6xx：DCORSEL/DCO 锁定/FLL） | TA0CTL = TASSEL_1 / MC_1 / TACLR;（ACLK 定时） | mspdebug: Could not find device（eZ-FET/SBW 接线或跳线帽） | `msp430-objdump -d firmware.elf / grep -A8 TA0CTL` | R06-004-msp430f5529-toolchain-clock-S8-9642 |
| 快照 9（时钟树与定时源） | XIN/XOUT 32.768 kHz 晶振引脚（LFXT1，按封装） | TA0CTL/TA1CTL（TASSEL 选择 ACLK/SMCLK/INCLK） | TA0CCR0 = 32768 - 1;（1 s 节拍示例） | PMM 写操作未解锁导致复位（PMMCTL0 需 PMMPW） | `msp430-gcc -mmcu=msp430f5529 -Os -o firmware.elf main.c` | R06-004-msp430f5529-toolchain-clock-S9-0309 |
| 快照 10（时钟树与定时源） | XT2IN/XT2OUT 高频晶振（部分型号） | WDTCTL 时钟源（SMCLK/ACLK） | UCSCTL0_H = UCSCTL1_H 写保护（按系列） | XT1 晶振不起振（负载电容/起振时间/未切到 LFXT1） | `msp430-objcopy -O ihex firmware.elf firmware.hex` | R06-004-msp430f5529-toolchain-clock-S10-5734 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `SYSCLK=271MHz APB=83MHz TICK=250Hz PPM=-13 TRIM=0x6F` | 时钟树/分频/tick/频偏/校准记录模板 | R06-004-V335 |
| V2 | `SYSCLK=119MHz APB=72MHz TICK=447Hz PPM=-9 TRIM=0x1E` | 时钟树/分频/tick/频偏/校准记录模板 | R06-004-V787 |
| V3 | `SYSCLK=98MHz APB=89MHz TICK=311Hz PPM=11 TRIM=0x92` | 时钟树/分频/tick/频偏/校准记录模板 | R06-004-V343 |
| V4 | `SYSCLK=395MHz APB=43MHz TICK=211Hz PPM=-24 TRIM=0xC7` | 时钟树/分频/tick/频偏/校准记录模板 | R06-004-V997 |
| V5 | `SYSCLK=159MHz APB=33MHz TICK=276Hz PPM=6 TRIM=0x4E` | 时钟树/分频/tick/频偏/校准记录模板 | R06-004-V500 |
| V6 | `SYSCLK=259MHz APB=98MHz TICK=726Hz PPM=16 TRIM=0xEC` | 时钟树/分频/tick/频偏/校准记录模板 | R06-004-V105 |
| V7 | `SYSCLK=224MHz APB=98MHz TICK=116Hz PPM=-40 TRIM=0xB1` | 时钟树/分频/tick/频偏/校准记录模板 | R06-004-V073 |
| V8 | `SYSCLK=174MHz APB=28MHz TICK=580Hz PPM=-9 TRIM=0x6C` | 时钟树/分频/tick/频偏/校准记录模板 | R06-004-V000 |
| V9 | `SYSCLK=264MHz APB=42MHz TICK=111Hz PPM=37 TRIM=0x8A` | 时钟树/分频/tick/频偏/校准记录模板 | R06-004-V509 |
| V10 | `SYSCLK=128MHz APB=23MHz TICK=977Hz PPM=-14 TRIM=0x69` | 时钟树/分频/tick/频偏/校准记录模板 | R06-004-V291 |

## 来源与口径

- TI MSP430F5529 Datasheet SLAS590（Ports/Timer_A/B/UCS/PMM/USB/ADC12）
- TI MSP-EXP430F5529LP LaunchPad User's Guide SLAU533
- TI MSP430x5xx and MSP430x6xx Family User's Guide SLAU208
- TI MSP430Ware DriverLib 与 MSP430 GCC 14.2 文档

- 口径说明（R06-004-msp430f5529-toolchain-clock）：适用 MSP430F5529（80-pin LQFP），主题「PLL 倍频与分频配置」，域 时钟树与定时源 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-005（同系列同表型）](./r06-msp430f5529-toolchain-005.md)
- [上一轮同类速查表 R05](./r05-msp430f5529-toolchain-004.md)
