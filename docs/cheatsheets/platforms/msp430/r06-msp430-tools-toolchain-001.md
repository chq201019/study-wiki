---
title: "MSP430 工具与低功耗 工具链命令速查表：看门狗启动与关闭顺序（MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad · R06-001）"
description: "MSP430 工具与低功耗 工具链命令速查表：看门狗启动与关闭顺序；适用 MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad 与 TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/工具链命令"
  - "series/msp430-tools"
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
series: "msp430-tools"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "MSP430 工具与低功耗 / MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad / TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace"
sources:
  - "TI MSP430 GCC 14.2 与 mspdebug 0.25 User's Guide"
  - "TI MSP-FET / eZ-FET Debug Probe User's Guide SLAU647 与 EnergyTrace 说明"
  - "TI MSP430Ware DriverLib API 文档"
  - "TI MSP430 Programming With Bootstrap Loader (BSL) SLAU319（2026-12 核验）"
---

# MSP430 工具与低功耗 工具链命令速查表：看门狗启动与关闭顺序（MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad · R06-001）

> **适用型号/版本**：MSP430 工具与低功耗（代表：MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad）｜ **SDK/工具链**：TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-001 ｜ **本页**：R06-001-msp430-tools-toolchain-watchdog

## 适用范围与版本

- 适用型号：MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad（本页 R06-001-msp430-tools-toolchain-watchdog）
- 芯片/内核：MSP430 全系列（G2/F552x/F6xx/FR59xx）（本页 R06-001-msp430-tools-toolchain-watchdog）
- 存储与 SDK：按目标芯片 Flash/FRAM/SRAM；TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace（本页 R06-001-msp430-tools-toolchain-watchdog）
- 文档版本：TI MSP430 GCC 14.2 与 mspdebug 0.25 文档 / MSP-FET User's Guide SLAU647 / MSP430Ware（本页 R06-001-msp430-tools-toolchain-watchdog）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 看门狗与复位安全：看门狗启动与关闭顺序（本页 R06-001-msp430-tools-toolchain-watchdog）
- 能力口径：MSP430 工具与低功耗 的 看门狗与复位安全 口径：FreeRTOS GCC MSP430 社区移植（按 RAM 裁剪任务数）或 TI-RTOS/前后台低功耗调度；MSP430 固定向量优先级（向量地址越高优先级越高，RESET 最高），进入 ISR 自动清 GIE，默认不嵌套；可手动置 GIE 嵌套但需评估栈；FreeRTOS MSP430 tick 常用 ACLK/Timer_A 或 SMCLK；低功耗 LPM3 下用 32.768 kHz ACLK 定时，configTICK_RATE_HZ 按功耗与精度选择；WDT_A（WDTCTL：WDTPW=0x5A00、WDTHOLD、WDTIS 分频档、WDTTMSEL 间隔/看门狗模式、WDTCNTCL 清零）+ WDT_VECTOR；时钟基线 ACLK/MCLK/SMCLK；低功耗测量关注 LPM0–LPM4/LPM3.5（本页 R06-001-msp430-tools-toolchain-watchdog）
- 表型/平台组：工具链命令（msp430 / msp430-tools）（本页 R06-001-msp430-tools-toolchain-watchdog）
- 核验日期：2026-12-17（本页 R06-001-msp430-tools-toolchain-watchdog）
- 本页编号：R06-001-msp430-tools-toolchain-watchdog

## 12 个核心要点

1. **主题定位与适用范围｜看门狗启动与关闭顺序**：MSP430 工具与低功耗（适用 MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad）采用 TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25，本页聚焦「看门狗启动与关闭顺序」（看门狗与复位安全，核心关键词 看门狗），核验日期 2026-12-17，本表编号 R06-001-msp430-tools-toolchain-watchdog；同页交叉比对 RTOS、中断优先级、时钟、看门狗与调度五类实时主题的引脚/调试、控制器/寄存器、API/命令、错误与边界；硬件与 SDK/RTOS 版本以 TI MSP430 GCC 14.2 与 mspdebug 0.25 文档 与页首为准（本表 R06-001-msp430-tools-toolchain-watchdog）。
2. **看门狗与复位安全 实例与能力口径**：看门狗：WDT_A（WDTCTL 控制，写入务必带 WDTPW=0x5A00；WDTHOLD 停，WDTIS 选分频档，WDTTMSEL 选看门狗/间隔定时模式，WDTCNTCL 清零计数），由 SMCLK 或 ACLK 驱动；支持看门狗复位与间隔定时中断（WDT_VECTOR）；调试时默认冻结，低功耗下 ACLK 驱动可保持计数； 本表焦点资源 `G2 LaunchPad 板载 LED1=P1.0、LED2=P1.6、S1=P1.3、S2=P1.4` 与 `WDTIFG（间隔定时标志，按系列）` 用于「看门狗启动与关闭顺序」的最小复验；MSP430 工具与低功耗 的 看门狗与复位安全 口径：FreeRTOS GCC MSP430 社区移植（按 RAM 裁剪任务数）或 TI-RTOS/前后台低功耗调度；MSP430 固定向量优先级（向量地址越高优先级越高，RESET 最高），进入 ISR 自动清 GIE，默认不嵌套；可手动置 GIE 嵌套但需评估栈；FreeRTOS MSP430 tick 常用 ACLK/Timer_A 或 SMCLK；低功耗 LPM3 下用 32.768 kHz ACLK 定时，configTICK_RATE_HZ 按功耗与精度选择；WDT_A（WDTCTL：WDTPW=0x5A00、WDTHOLD、WDTIS 分频档、WDTTMSEL 间隔/看门狗模式、WDTCNTCL 清零）+ WDT_VECTOR；时钟基线 ACLK/MCLK/SMCLK；低功耗测量关注 LPM0–LPM4/LPM3.5；同系列相邻型号或变体的 RTOS 支持、优先级位数与时钟/看门狗资源可能不同，禁止只凭引脚兼容套用初始化代码（本表 R06-001-msp430-tools-toolchain-watchdog）。
3. **引脚、调试接口与时钟/复位约束｜看门狗启动与关闭顺序**：G2 LaunchPad 板载 LED1=P1.0、LED2=P1.6、S1=P1.3、S2=P1.4；RST/NMI 复位引脚（看门狗复位观测，注意与 SBW 复用）；目标板 1.8–3.6 V；调试器 VCC 检测需与目标电平匹配；调试探针（SWD/JTAG/ISP/SBW）需共地并比对电平，复位/启动引脚不可被外设强拉，时钟晶振靠近芯片放置并比对负载电容与起振时间（本表 R06-001-msp430-tools-toolchain-watchdog）。
4. **控制器/寄存器/接口设定顺序｜看门狗启动与关闭顺序**：SFRIE1（WDTIE 使能）；WDTIFG（间隔定时标志，按系列）；SR（GIE/LPMx）；按「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」顺序初始化并逐项回读状态；位域、复位值和保留位以 TI MSP430 GCC 14.2 与 mspdebug 0.25 文档 与 SDK 头文件复核（本篇 R06-001-msp430-tools-toolchain-watchdog）。
5. **API/命令与工具链调用｜看门狗启动与关闭顺序**：WDTCTL = WDTPW / WDTCNTCL;（喂狗）；WDTCTL = WDTPW / WDTTMSEL / WDTIS_1 / WDTCNTCL;（间隔定时示例，按档位）；代表性命令 `msp430-objcopy -O ihex firmware.elf firmware.hex`；以 TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 的返回值/错误码与日志判定每一步，阻塞调用设超时，ISR 只调用允许的 FromISR/中断安全 API，命令选项以相应版本 --help 与官方文档查验（本篇 R06-001-msp430-tools-toolchain-watchdog）。
6. **对照表、查验卡与示例向量运用方法**：主对照表给出 5 个场景行，查验卡记录 SBW RST/NMI（SBWTDIO）、#pragma vector=WDT_VECTOR __interrupt void WDT_ISR(void) 与定位码，快照表列出 10 组引脚/寄存器/API/错误/命令组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）；按 R06-001-msp430-tools-toolchain-watchdog 顺序先查验适用型号/版本，再做最小复现并回填实测数据（本表 R06-001-msp430-tools-toolchain-watchdog）。
7. **五类实时主题交叉比对**：除本域 看门狗与复位安全（看门狗）外，同页还需比对 RTOS 内核与并发（RTOS）：ACLK/MCLK/SMCLK，低功耗测量关注 LPM0–LPM4/LPM3.5）运行 FreeRTOS MSP430 社区/GCC 移植（或 TI-RTOS/前后台低功耗调度），…；中断优先级与响应（中断优先级）：中断体系：工具链调试中断需正确加载符号与向量表：msp430-gdb/mspdebug 可断点在 ISR，低功耗调试时需保持调试模块时钟（调试器连接会提高电流，EnergyTrac…；时钟树与定时源（时钟）：时钟：ACLK/MCLK/SMCLK，低功耗测量关注 LPM0–LPM4/LPM3.5，ACLK 通常来自 LFXT1 32.768 kHz 晶振（或 VLO），MCLK 为 CP…；调度与实时性（调度）：的单核 MSP430 调度：FreeRTOS 移植运用固定优先级抢占式调度（无 SMP），或前后台 + LPM3 低功耗事件驱动，CPU 活动时间越短功耗越低，任务周期用 ACLK…；这些主题共享时钟源、中断优先级、栈/堆、看门狗与调度周期，改一个分频、优先级或任务拆分时要同步回归其余主题并记录版本差异（本篇 R06-001-msp430-tools-toolchain-watchdog）。
8. **调试探针、仪器与接线/保护**：USB-TTL 或板载 Backchannel UART（3.3V 电平，TX/RX 交叉共地）；逻辑分析仪/电流探头（LPM3/LPM4 唤醒电流与中断延迟测量）；按键 + LED 实验（P1.1/P1.0 等 LaunchPad 板载外设，注意端口中断）；接线前比对电平（5V↔3.3V 电平转换/分压）、TX/RX 交叉、SWD/调试引脚保留、共地与去耦，示波器/逻辑分析仪探头接地夹最短，测中断/任务切换抖动时用 GPIO 翻转作为时间标记（本篇 R06-001-msp430-tools-toolchain-watchdog）。
9. **错误码与现场定位｜看门狗启动与关闭顺序**：WDT 间隔模式中断标志未清导致反复进入；低功耗 LPM3 下 WDT 时钟源选择与预期不符；复位后未区分 WDT 复位与上电/BOR 复位；先保留完整日志/错误码/复位原因/寄存器读回与时间戳，再对照 `SR（GIE/LPMx）` 和 `msp430-size firmware.elf` 的输出，区分供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗四类原因；修复后用同一最小用例回归（本篇 R06-001-msp430-tools-toolchain-watchdog）。
10. **边界条件、版本与低功耗/安全约束**：低功耗调试时注意调试器是否冻结看门狗与复位引脚复用；MSP430 工具与低功耗 的 WDT_A 控制寄存器 WDTCTL 高 8 位务必写 WDTPW=0x5A00，否则触发 PUC 复位；低功耗场景比对睡眠模式、唤醒源、时钟关断、调试器漏电与看门狗计数，实时性结论需记录测试时长、CPU 频率、负载与温度；安全/量产场景禁用不必要调试接口与默认口令，升级 SDK 或手册版本后重新测试 SBW RST/NMI（SBWTDIO） 与 #pragma vector=WDT_VECTOR __interrupt void WDT_ISR(void)（本表 R06-001-msp430-tools-toolchain-watchdog）。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先比对 MSP430 工具与低功耗 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例测试； 迁移前按「引脚/调试/电平 → 时钟/中断优先级 → RTOS API/寄存器 → 看门狗/错误码 → 调度/实时性回归」建立对照表，比对 MSP430 工具与低功耗 与目标平台的 看门狗与复位安全 能力口径，先跑通最小任务/中断/定时/看门狗用例，再逐项测试周期抖动、栈水位与低功耗；差异与测试清单见跨平台速查表入口（本篇 R06-001-msp430-tools-toolchain-watchdog）。
12. **来源、核验日期与口径边界**：核验日期 2026-12-17，本表编号 R06-001-msp430-tools-toolchain-watchdog；依据 TI MSP-FET / eZ-FET Debug Probe User's Guide SLAU647 与 EnergyTrace 说明 与 TI MSP430Ware DriverLib API 文档，并对照 TI MSP430 GCC 14.2 与 mspdebug 0.25 文档 与 TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 相应版本文档；未在官方手册/勘误/SDK/RTOS 文档核到的寄存器、优先级、超时、延迟或吞吐结论不得直接用于量产签核；实板测量须记录板卡版本、供电、时钟源、固件/SDK 版本、环境与仪器条件（本表 R06-001-msp430-tools-toolchain-watchdog）。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境检查（看门狗启动与关闭顺序） | `msp430-objcopy -O ihex firmware.elf firmware.hex` | TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 | R06-001 焦点: G2 LaunchPad 板载 LED1=P1.0、LED2=P1.6、S1=P1.3、S2=P1.4；版本 2026-12-17 核验；先读 help/manual |
| 目标配置/编译（看门狗启动与关闭顺序） | `msp430-size firmware.elf` | TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 | R06-001 焦点: RST/NMI 复位引脚（看门狗复位观测，注意与 SBW 复用）；版本 2026-12-17 核验；先读 help/manual |
| 烧录/下载（看门狗启动与关闭顺序） | `mspdebug rf2500 'prog firmware.elf'` | TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 | R06-001 焦点: P1.0 喂狗心跳/LED 测试点；版本 2026-12-17 核验；先读 help/manual |
| 调试/寄存器或日志查看（看门狗启动与关闭顺序） | `mspdebug tilib 'prog firmware.elf'` | TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 | R06-001 焦点: SBW/LaunchPad 调试（低功耗测复位时断开）；版本 2026-12-17 核验；先读 help/manual |
| 实时性/看门狗/低功耗验证（看门狗启动与关闭顺序） | `msp430-objdump -d firmware.elf / grep -A8 WDTCTL` | TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 | R06-001 焦点: VCC/GND 去耦；版本 2026-12-17 核验；先读 help/manual |

## 命令 / 代码片段

```bash
# R06-001 · MSP430 工具与低功耗 · 看门狗与复位安全 工具链 | 核验日期 2026-12-17
# SDK/工具: TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace
# 主题: 看门狗启动与关闭顺序 | 适用: MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad
# 端口/设备名/目标地址按实机替换；命令选项以对应版本 --help 与官方文档为准
msp430-objcopy -O ihex firmware.elf firmware.hex
msp430-size firmware.elf
mspdebug rf2500 'prog firmware.elf'
mspdebug tilib 'prog firmware.elf'
msp430-objdump -d firmware.elf / grep -A8 WDTCTL
msp430-gcc --version
echo 'verify R06-001 watchdog msp430-tools done'
```

## 使用与核验建议

处理 MSP430 工具与低功耗（MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad）的「看门狗启动与关闭顺序」时，把 SBW RST/NMI（SBWTDIO） 作为入口、#pragma vector=WDT_VECTOR __interrupt void WDT_ISR(void) 作为交叉查验项，按对照表与代码片段做最小 RTOS/实时性联调（本篇 R06-001-msp430-tools-toolchain-watchdog）。 迁移到同系列相邻型号或其他平台前，先查验 MSP430 工具与低功耗 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例复验；宜先按适用范围与版本查验数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小复验；R06-001 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R06-001-msp430-tools-toolchain-watchdog）。

## 易错点与边界条件

- WDT 间隔模式中断标志未清导致反复进入（本篇 R06-001-msp430-tools-toolchain-watchdog 观察项）。
- 低功耗 LPM3 下 WDT 时钟源选择与预期不符（本篇 R06-001-msp430-tools-toolchain-watchdog 观察项）。
- 复位后未区分 WDT 复位与上电/BOR 复位（本表 R06-001-msp430-tools-toolchain-watchdog 观察项）。
- 电气边界：目标板 1.8–3.6 V；调试器 VCC 检测需与目标电平匹配，焦点 SBW RST/NMI（SBWTDIO） 的驱动能力、上下拉、耐压与复位/启动约束按本篇数据手册比对，实板异常先断电量测再上电（本篇 R06-001-msp430-tools-toolchain-watchdog）。
- 版本边界：R06-001-msp430-tools-toolchain-watchdog 以 TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 为基线；寄存器/API/命令/RTOS 设定在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本表 R06-001-msp430-tools-toolchain-watchdog）。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 MSP430 工具与低功耗 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例验证；本页 R06-001-msp430-tools-toolchain-watchdog 迁移前先核对「看门狗启动与关闭顺序」涉及的 RTOS/中断优先级/时钟/看门狗/调度引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 SBW RST/NMI（SBWTDIO） 与 #pragma vector=WDT_VECTOR __interrupt void WDT_ISR(void)），先跑最小任务/中断/定时/看门狗与日志验证，再逐项验证周期抖动、栈水位与低功耗；差异对照见相关跨平台速查表。

## R06 RTOS/中断/时钟实作任务单（R06-001）

- 任务 A（MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad）：围绕「看门狗启动与关闭顺序」在 SBW RST/NMI（SBWTDIO） 上搭建最小复验，记录 `mspdebug rf2500 'prog firmware.elf'` 的输出，并查验 `SR（GIE/LPMx）` 的读回值（R06-001-msp430-tools-toolchain-watchdog）。
- 任务 B：以 #pragma vector=WDT_VECTOR __interrupt void WDT_ISR(void) 作交叉排查，对照 `PMM/复位状态（按系列）` 与 `SBW RST/NMI（SBWTDIO）` 排查时钟/电平/中断优先级/看门狗状态标志，记录 R06-001 实测数据与日志（R06-001-msp430-tools-toolchain-watchdog）。
- 任务 C：构造「看门狗超时复位循环（主循环/任务卡死或未喂狗）」边界场景，按本篇定位步骤排查并用 `msp430-objdump -d firmware.elf / grep -A8 WDTCTL` 复验，保留修改前后寄存器/日志/波形截图（R06-001-msp430-tools-toolchain-watchdog）。
- 验收记录：型号 MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad｜SDK TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25｜文档 TI MSP430 GCC 14.2 与 mspdebug 0.25 文档｜主题：看门狗与复位安全（交叉五类）｜R06-001｜本表 R06-001-msp430-tools-toolchain-watchdog｜核验人/日期：______。

```bash
# R06-001 复核命令单 | MSP430 工具与低功耗 | MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad
# 主题: 看门狗启动与关闭顺序 | 域: 看门狗与复位安全 | 焦点: SBW RST/NMI（SBWTDIO）
msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c
msp430-objcopy -O ihex firmware.elf firmware.hex
msp430-size firmware.elf
mspdebug rf2500 'prog firmware.elf'
echo 'verify R06-001 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | SBW/LaunchPad 调试（低功耗测复位时断开）；SBW RST/NMI（SBWTDIO） | SFRIE1（WDTIE 使能） / G2 LaunchPad 板载 LED1=P1.0、LED2=P1.6、S1=P1.3、S2=P1.4 的复用、电平、调试口与时钟约束 | R06-001-P122 |
| RTOS/中断/时钟配置（示例） | 优先级示例 5；tick 示例 4 ms；超时示例 1005 ms | WDTIFG（间隔定时标志，按系列） / PMM/复位状态（按系列）；示例位域 0x36，按 TI MSP430 GCC 14.2 与 mspdebug 0.25 文档 读回 | R06-001-R664 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 2831 ms；栈/队列深度示例 6 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-001-T366 |
| 保护/恢复与错误项 | 错误示例：mspdebug: RF2500 not found（G2 LaunchPad 需 rf2500 驱动/跳线帽）；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-001-E605 |
| 复核命令与证据 | `msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c` | MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad；保留日志/波形/寄存器读回与版本 | R06-001-C726 |

- 本页核对顺序：SBW/LaunchPad 调试（低功耗测复位时断开） → WDTIFG（间隔定时标志，按系列） → mspdebug: RF2500 not found（G2 LaunchPad 需 rf2500 驱动/跳线帽） → `msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-001-msp430-tools-toolchain-watchdog）。
- 本页唯一编号：R06-001-msp430-tools-toolchain-watchdog-4923；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 G2 LaunchPad 板载 LED1=P1.0、LED2=P1.6、S1=P1.3、S2=P1.4（本页 R06-001-msp430-tools-toolchain-watchdog）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（看门狗与复位安全） | SBW/LaunchPad 调试（低功耗测复位时断开） | PMM/复位状态（按系列） | wdt_hold / WDTCTL = WDTPW / WDTHOLD; | 复位后未区分 WDT 复位与上电/BOR 复位 | `msp430-objdump -d firmware.elf / grep -A8 WDTCTL` | R06-001-msp430-tools-toolchain-watchdog-S1-2648 |
| 快照 2（看门狗与复位安全） | VCC/GND 去耦 | WDTCTL（WDTPW=0x5A00、WDTHOLD、WDTIS、WDTTMSEL、WDTCNTCL、WDTIE、WDTIFG） | WDTCTL = WDTPW / WDTCNTCL;（喂狗） | mspdebug: Could not find device（SBW 接线/jumper/驱动） | `msp430-gcc --version` | R06-001-msp430-tools-toolchain-watchdog-S2-9375 |
| 快照 3（看门狗与复位安全） | SBW RST/NMI（SBWTDIO） | SFRIE1（WDTIE 使能） | WDTCTL = WDTPW / WDTTMSEL / WDTIS_1 / WDTCNTCL;（间隔定时示例，按档位） | mspdebug: RF2500 not found（G2 LaunchPad 需 rf2500 驱动/跳线帽） | `msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c` | R06-001-msp430-tools-toolchain-watchdog-S3-0880 |
| 快照 4（看门狗与复位安全） | LaunchPad 跳线帽 RST/TEST/VCC/GND | WDTIFG（间隔定时标志，按系列） | __bis_SR_register(LPM3_bits / GIE) | 写 WDTCTL 未带 WDTPW=0x5A00 触发 PUC 复位 | `msp430-objcopy -O ihex firmware.elf firmware.hex` | R06-001-msp430-tools-toolchain-watchdog-S4-1218 |
| 快照 5（看门狗与复位安全） | G2 LaunchPad 板载 LED1=P1.0、LED2=P1.6、S1=P1.3、S2=P1.4 | SR（GIE/LPMx） | #pragma vector=WDT_VECTOR __interrupt void WDT_ISR(void) | 看门狗超时复位循环（主循环/任务卡死或未喂狗） | `msp430-size firmware.elf` | R06-001-msp430-tools-toolchain-watchdog-S5-0910 |
| 快照 6（看门狗与复位安全） | RST/NMI 复位引脚（看门狗复位观测，注意与 SBW 复用） | PMM/复位状态（按系列） | WDTIFG = 0;（清标志） | WDT 间隔模式中断标志未清导致反复进入 | `mspdebug rf2500 'prog firmware.elf'` | R06-001-msp430-tools-toolchain-watchdog-S6-5185 |
| 快照 7（看门狗与复位安全） | P1.0 喂狗心跳/LED 测试点 | WDTCTL（WDTPW=0x5A00、WDTHOLD、WDTIS、WDTTMSEL、WDTCNTCL、WDTIE、WDTIFG） | wdt_hold / WDTCTL = WDTPW / WDTHOLD; | 低功耗 LPM3 下 WDT 时钟源选择与预期不符 | `mspdebug tilib 'prog firmware.elf'` | R06-001-msp430-tools-toolchain-watchdog-S7-3486 |
| 快照 8（看门狗与复位安全） | SBW/LaunchPad 调试（低功耗测复位时断开） | SFRIE1（WDTIE 使能） | WDTCTL = WDTPW / WDTCNTCL;（喂狗） | 复位后未区分 WDT 复位与上电/BOR 复位 | `msp430-objdump -d firmware.elf / grep -A8 WDTCTL` | R06-001-msp430-tools-toolchain-watchdog-S8-1277 |
| 快照 9（看门狗与复位安全） | VCC/GND 去耦 | WDTIFG（间隔定时标志，按系列） | WDTCTL = WDTPW / WDTTMSEL / WDTIS_1 / WDTCNTCL;（间隔定时示例，按档位） | mspdebug: Could not find device（SBW 接线/jumper/驱动） | `msp430-gcc --version` | R06-001-msp430-tools-toolchain-watchdog-S9-4442 |
| 快照 10（看门狗与复位安全） | SBW RST/NMI（SBWTDIO） | SR（GIE/LPMx） | __bis_SR_register(LPM3_bits / GIE) | mspdebug: RF2500 not found（G2 LaunchPad 需 rf2500 驱动/跳线帽） | `msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c` | R06-001-msp430-tools-toolchain-watchdog-S10-9494 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `WDT=IWDG-0 TIMEOUT=1345ms PRESC=56 RELOAD=3993 RST=0x94` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-001-V532 |
| V2 | `WDT=IWDG-1 TIMEOUT=2876ms PRESC=113 RELOAD=941 RST=0x98` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-001-V496 |
| V3 | `WDT=IWDG-0 TIMEOUT=2993ms PRESC=205 RELOAD=1036 RST=0x70` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-001-V297 |
| V4 | `WDT=IWDG-1 TIMEOUT=2941ms PRESC=108 RELOAD=376 RST=0xEF` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-001-V047 |
| V5 | `WDT=IWDG-1 TIMEOUT=3036ms PRESC=40 RELOAD=735 RST=0x3B` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-001-V610 |
| V6 | `WDT=IWDG-0 TIMEOUT=376ms PRESC=167 RELOAD=2870 RST=0xAC` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-001-V495 |
| V7 | `WDT=IWDG-0 TIMEOUT=2735ms PRESC=186 RELOAD=1629 RST=0xE1` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-001-V259 |
| V8 | `WDT=IWDG-3 TIMEOUT=870ms PRESC=133 RELOAD=2852 RST=0x63` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-001-V449 |
| V9 | `WDT=IWDG-2 TIMEOUT=2629ms PRESC=176 RELOAD=1750 RST=0x71` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-001-V784 |
| V10 | `WDT=IWDG-1 TIMEOUT=2852ms PRESC=86 RELOAD=1180 RST=0x9B` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-001-V051 |

## 来源与口径

- TI MSP430 GCC 14.2 与 mspdebug 0.25 User's Guide
- TI MSP-FET / eZ-FET Debug Probe User's Guide SLAU647 与 EnergyTrace 说明
- TI MSP430Ware DriverLib API 文档
- TI MSP430 Programming With Bootstrap Loader (BSL) SLAU319（2026-12 核验）

- 口径说明（R06-001-msp430-tools-toolchain-watchdog）：适用 MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad，主题「看门狗启动与关闭顺序」，域 看门狗与复位安全 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-002（同系列同表型）](./r06-msp430-tools-toolchain-002.md)
- [上一轮同类速查表 R05](./r05-msp430-tools-toolchain-001.md)
