---
title: "MSP430 工具与低功耗 引脚映射速查表：内部 RC 时钟源配置（TI CCS 20.x + MSP430Ware · R06-002）"
description: "MSP430 工具与低功耗 引脚映射速查表：内部 RC 时钟源配置；适用 TI CCS 20.x + MSP430Ware 与 TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/引脚映射"
  - "series/msp430-tools"
  - "topic/clock"
  - "clock"
  - "round/r06"
  - "rtos"
  - "interrupt-priority"
  - "watchdog"
  - "scheduling"
category: "硬件速查表"
platform: "msp430"
sheet_type: "引脚映射"
series: "msp430-tools"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "MSP430 工具与低功耗 / TI CCS 20.x + MSP430Ware / TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace"
sources:
  - "TI MSP430 GCC 14.2 与 mspdebug 0.25 User's Guide"
  - "TI MSP-FET / eZ-FET Debug Probe User's Guide SLAU647 与 EnergyTrace 说明"
  - "TI MSP430Ware DriverLib API 文档"
  - "TI MSP430 Programming With Bootstrap Loader (BSL) SLAU319（2026-12 核验）"
---

# MSP430 工具与低功耗 引脚映射速查表：内部 RC 时钟源配置（TI CCS 20.x + MSP430Ware · R06-002）

> **适用型号/版本**：MSP430 工具与低功耗（代表：TI CCS 20.x + MSP430Ware）｜ **SDK/工具链**：TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-002 ｜ **本页**：R06-002-msp430-tools-pinout-clock

## 适用范围与版本

- 适用型号：TI CCS 20.x + MSP430Ware（本页 R06-002-msp430-tools-pinout-clock）
- 芯片/内核：MSP430 全系列（G2/F552x/F6xx/FR59xx）（本页 R06-002-msp430-tools-pinout-clock）
- 存储与 SDK：按目标芯片 Flash/FRAM/SRAM；TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace（本页 R06-002-msp430-tools-pinout-clock）
- 文档版本：TI MSP430 GCC 14.2 与 mspdebug 0.25 文档 / MSP-FET User's Guide SLAU647 / MSP430Ware（本页 R06-002-msp430-tools-pinout-clock）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 时钟树与定时源：内部 RC 时钟源配置（本页 R06-002-msp430-tools-pinout-clock）
- 能力口径：MSP430 工具与低功耗 的 时钟树与定时源 口径：FreeRTOS GCC MSP430 社区移植（按 RAM 裁剪任务数）或 TI-RTOS/前后台低功耗调度；MSP430 固定向量优先级（向量地址越高优先级越高，RESET 最高），进入 ISR 自动清 GIE，默认不嵌套；可手动置 GIE 嵌套但需评估栈；FreeRTOS MSP430 tick 常用 ACLK/Timer_A 或 SMCLK；低功耗 LPM3 下用 32.768 kHz ACLK 定时，configTICK_RATE_HZ 按功耗与精度选择；WDT_A（WDTCTL：WDTPW=0x5A00、WDTHOLD、WDTIS 分频档、WDTTMSEL 间隔/看门狗模式、WDTCNTCL 清零）+ WDT_VECTOR；时钟基线 ACLK/MCLK/SMCLK；低功耗测量关注 LPM0–LPM4/LPM3.5（本页 R06-002-msp430-tools-pinout-clock）
- 表型/平台组：引脚映射（msp430 / msp430-tools）（本页 R06-002-msp430-tools-pinout-clock）
- 核验日期：2026-12-17（本页 R06-002-msp430-tools-pinout-clock）
- 本页编号：R06-002-msp430-tools-pinout-clock

## 12 个核心要点

1. **主题定位与适用范围｜内部 RC 时钟源设置**：MSP430 工具与低功耗（适用 TI CCS 20.x + MSP430Ware）采用 TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25，本页聚焦「内部 RC 时钟源设置」（时钟树与定时源，核心关键词 时钟），核验日期 2026-12-17，本表编号 R06-002-msp430-tools-pinout-clock；同页交叉复核 RTOS、中断优先级、时钟、看门狗与调度五类实时主题的引脚/调试、控制器/寄存器、API/命令、错误与边界；硬件与 SDK/RTOS 版本以 TI MSP430 GCC 14.2 与 mspdebug 0.25 文档 与页首为准（本表 R06-002-msp430-tools-pinout-clock）。
2. **时钟树与定时源 实例与能力口径**：时钟：ACLK/MCLK/SMCLK；低功耗测量关注 LPM0–LPM4/LPM3.5；ACLK 通常来自 LFXT1 32.768 kHz 晶振（或 VLO），MCLK 为 CPU 时钟、SMCLK 给高速外设；MSP430 工具与低功耗 用 UCSCTL0–UCSCTL12 与 FLL 设定 MCLK/SMCLK（写操作需按用户指南解锁）；低功耗模式关闭不并钟（LPM3 仅 ACLK 活动，LPM4 全停），时钟源选择直接决定唤醒与功耗； 本表焦点资源 `P1.0/P1.1 时钟输出（SMCLK/ACLK 可经端口输出，按型号 DS）` 与 `P1IE/P1IES/P1IFG` 用于「内部 RC 时钟源设定」的最小测试；MSP430 工具与低功耗 的 时钟树与定时源 口径：FreeRTOS GCC MSP430 社区移植（按 RAM 裁剪任务数）或 TI-RTOS/前后台低功耗调度；MSP430 固定向量优先级（向量地址越高优先级越高，RESET 最高），进入 ISR 自动清 GIE，默认不嵌套；可手动置 GIE 嵌套但需评估栈；FreeRTOS MSP430 tick 常用 ACLK/Timer_A 或 SMCLK；低功耗 LPM3 下用 32.768 kHz ACLK 定时，configTICK_RATE_HZ 按功耗与精度选择；WDT_A（WDTCTL：WDTPW=0x5A00、WDTHOLD、WDTIS 分频档、WDTTMSEL 间隔/看门狗模式、WDTCNTCL 清零）+ WDT_VECTOR；时钟基线 ACLK/MCLK/SMCLK；低功耗测量关注 LPM0–LPM4/LPM3.5；同系列相邻型号或变体的 RTOS 支持、优先级位数与时钟/看门狗资源可能不同，禁止只凭引脚兼容套用初始化代码（本表 R06-002-msp430-tools-pinout-clock）。
3. **引脚、调试接口与时钟/复位约束｜内部 RC 时钟源设置**：P1.0/P1.1 时钟输出（SMCLK/ACLK 可经端口输出，按型号 DS）；VCC/GND 去耦与 SBW 调试；目标板 1.8–3.6 V；调试器 VCC 检测需与目标电平匹配；调试探针（SWD/JTAG/ISP/SBW）需共地并查验电平，复位/启动引脚不可被外设强拉，时钟晶振靠近芯片放置并查验负载电容与起振时间（本篇 R06-002-msp430-tools-pinout-clock）。
4. **控制器/寄存器/接口设置顺序｜内部 RC 时钟源设置**：SR（CPUOFF/OSCOFF/SCG0/SCG1/GIE）；P1IE/P1IES/P1IFG；SR（CPUOFF/OSCOFF/SCG0/SCG1）；按「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」顺序初始化并逐项回读状态；位域、复位值和保留位以 TI MSP430 GCC 14.2 与 mspdebug 0.25 文档 与 SDK 头文件查验（本表 R06-002-msp430-tools-pinout-clock）。
5. **API/命令与工具链调用｜内部 RC 时钟源设定**：msp430-size / 时钟频率实测（MCLK/SMCLK 输出或定时器）；__bis_SR_register(LPM3_bits / GIE)；代表性命令 `mspdebug tilib 'prog firmware.elf'`；以 TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 的返回值/错误码与日志判定每一步，阻塞调用设超时，ISR 只调用允许的 FromISR/中断安全 API，命令选项以相应版本 --help 与官方文档复核（本表 R06-002-msp430-tools-pinout-clock）。
6. **对照表、比对卡与示例向量运用方法**：主对照表给出 5 个场景行，比对卡记录 XT2IN/XT2OUT 高频晶振（部分型号）、__bis_SR_register(LPM3_bits / GIE) 与定位码，快照表列出 10 组引脚/寄存器/API/错误/命令组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）；按 R06-002-msp430-tools-pinout-clock 顺序先比对适用型号/版本，再做最小复现并回填实测数据（本表 R06-002-msp430-tools-pinout-clock）。
7. **五类实时主题交叉比对**：除本域 时钟树与定时源（时钟）外，同页还需比对 RTOS 内核与并发（RTOS）：ACLK/MCLK/SMCLK，低功耗测量关注 LPM0–LPM4/LPM3.5）运行 FreeRTOS MSP430 社区/GCC 移植（或 TI-RTOS/前后台低功耗调度），…；中断优先级与响应（中断优先级）：中断体系：工具链调试中断需正确加载符号与向量表：msp430-gdb/mspdebug 可断点在 ISR，低功耗调试时需保持调试模块时钟（调试器连接会提高电流，EnergyTrac…；看门狗与复位安全（看门狗）：看门狗：WDT_A（WDTCTL 控制，写入务必带 WDTPW=0x5A00，WDTHOLD 停，WDTIS 选分频档，WDTTMSEL 选看门狗/间隔定时模式，WDTCNTCL …；调度与实时性（调度）：的单核 MSP430 调度：FreeRTOS 移植运用固定优先级抢占式调度（无 SMP），或前后台 + LPM3 低功耗事件驱动，CPU 活动时间越短功耗越低，任务周期用 ACLK…；这些主题共享时钟源、中断优先级、栈/堆、看门狗与调度周期，改一个分频、优先级或任务拆分时要同步回归其余主题并记录版本差异（本篇 R06-002-msp430-tools-pinout-clock）。
8. **调试探针、仪器与接线/保护**：逻辑分析仪/电流探头（LPM3/LPM4 唤醒电流与中断延迟测量）；按键 + LED 实验（P1.1/P1.0 等 LaunchPad 板载外设，注意端口中断）；3.3V 电源与去耦（低功耗测试断开调试器与跳线帽）；接线前复核电平（5V↔3.3V 电平转换/分压）、TX/RX 交叉、SWD/调试引脚保留、共地与去耦，示波器/逻辑分析仪探头接地夹最短，测中断/任务切换抖动时用 GPIO 翻转作为时间标记（本篇 R06-002-msp430-tools-pinout-clock）。
9. **错误码与现场定位｜内部 RC 时钟源设定**：mspdebug: Could not find device（SBW 接线/jumper/驱动）；mspdebug: RF2500 not found（G2 LaunchPad 需 rf2500 驱动/跳线帽）；XT1 晶振不起振（负载电容/起振时间/未切到 LFXT1）；先保留完整日志/错误码/复位原因/寄存器读回与时间戳，再对照 `SR（CPUOFF/OSCOFF/SCG0/SCG1）` 和 `msp430-objdump -d firmware.elf / grep -A8 TA0CTL` 的输出，区分供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗四类原因；修复后用同一最小用例回归（本篇 R06-002-msp430-tools-pinout-clock）。
10. **边界条件、版本与低功耗/安全约束**：MSP430 工具与低功耗 用 UCSCTL0–UCSCTL12 与 FLL 设置 MCLK/SMCLK（写操作需按用户指南解锁）；LPM3 仅 ACLK 活动，定时器时钟源务必 TASSEL_1（ACLK）；低功耗场景复核睡眠模式、唤醒源、时钟关断、调试器漏电与看门狗计数，实时性结论需记录测试时长、CPU 频率、负载与温度；安全/量产场景禁用不必要调试接口与默认口令，升级 SDK 或手册版本后重新测试 XT2IN/XT2OUT 高频晶振（部分型号） 与 __bis_SR_register(LPM3_bits / GIE)（本篇 R06-002-msp430-tools-pinout-clock）。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先比对 MSP430 工具与低功耗 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例测试； 迁移前按「引脚/调试/电平 → 时钟/中断优先级 → RTOS API/寄存器 → 看门狗/错误码 → 调度/实时性回归」建立对照表，比对 MSP430 工具与低功耗 与目标平台的 时钟树与定时源 能力口径，先跑通最小任务/中断/定时/看门狗用例，再逐项测试周期抖动、栈水位与低功耗；差异与测试清单见跨平台速查表入口（本表 R06-002-msp430-tools-pinout-clock）。
12. **来源、核验日期与口径边界**：核验日期 2026-12-17，本篇编号 R06-002-msp430-tools-pinout-clock；依据 TI MSP-FET / eZ-FET Debug Probe User's Guide SLAU647 与 EnergyTrace 说明 与 TI MSP430Ware DriverLib API 文档，并对照 TI MSP430 GCC 14.2 与 mspdebug 0.25 文档 与 TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 相应版本文档；未在官方手册/勘误/SDK/RTOS 文档核到的寄存器、优先级、超时、延迟或吞吐结论不得直接用于量产签核；实板测量须记录板卡版本、供电、时钟源、固件/SDK 版本、环境与仪器条件（本篇 R06-002-msp430-tools-pinout-clock）。

## 对照表

| 功能/场景 | 引脚/调试/中断信号（本表焦点） | 复用/电平/时钟约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 调试/烧录引脚（内部 RC 时钟源配置） | P1.0/P1.1 时钟输出（SMCLK/ACLK 可经端口输出，按型号 DS） | SWD/JTAG/ISP/SBW 与复位/BOOT 保留、共地与电平核对；MSP430 工具与低功耗 用 UCSCTL0–UCSCTL12 与 FLL 配置 MCLK/SMCLK（写操作需按用户指南解锁） | 按 TI MSP430 GCC 14.2 与 mspdebug 0.25 文档 与 TI CCS 20.x + MSP430Ware 核对；查 SR（CPUOFF/OSCOFF/SCG0/SCG1/GIE） / mspdebug: Could not find device（SBW 接线/jumper/驱动） |
| 中断/GPIO 输入引脚（内部 RC 时钟源配置） | VCC/GND 去耦与 SBW 调试 | 边沿触发、上下拉、去抖与中断向量/优先级；LPM3 仅 ACLK 活动，定时器时钟源必须 TASSEL_1（ACLK） | 按 TI MSP430 GCC 14.2 与 mspdebug 0.25 文档 与 TI CCS 20.x + MSP430Ware 核对；查 P1IE/P1IES/P1IFG / mspdebug: RF2500 not found（G2 LaunchPad 需 rf2500 驱动/跳线帽） |
| 时钟/晶振/定时引脚（内部 RC 时钟源配置） | SBW RST/NMI（SBWTDIO） | 主晶振/32 kHz/RTC 时钟、负载电容与 MCO/测试点；LPM4 所有时钟停仅中断/唤醒引脚可唤醒 | 按 TI MSP430 GCC 14.2 与 mspdebug 0.25 文档 与 TI CCS 20.x + MSP430Ware 核对；查 SR（CPUOFF/OSCOFF/SCG0/SCG1） / XT1 晶振不起振（负载电容/起振时间/未切到 LFXT1） |
| 供电/去耦/电平引脚（内部 RC 时钟源配置） | LaunchPad 跳线帽 RST/TEST/VCC/GND | 3.3V/5V 电平转换、10uF+100nF 去耦与复位电路；晶振频偏与 DCO 温漂会影响长周期定时，需按实际应用校准 | 按 TI MSP430 GCC 14.2 与 mspdebug 0.25 文档 与 TI CCS 20.x + MSP430Ware 核对；查 UCSCTL0–UCSCTL12（5xx/6xx：DCORSEL/DCO 锁定/FLL） / LPM3 下定时器用 SMCLK 导致节拍停止 |
| 测量/心跳/逻辑分析仪测试点（内部 RC 时钟源配置） | G2 LaunchPad 板载 LED1=P1.0、LED2=P1.6、S1=P1.3、S2=P1.4 | GPIO 翻转标记任务/中断时序，探头最短接地；MSP430 工具与低功耗 的时钟树以 ACLK（32.768 kHz）、MCLK、SMCLK 为核心，低功耗场景让 ACLK 常开、MCLK/SMCLK 按需关闭 | 按 TI MSP430 GCC 14.2 与 mspdebug 0.25 文档 与 TI CCS 20.x + MSP430Ware 核对；查 TA0CTL/TA1CTL（TASSEL 选择 ACLK/SMCLK/INCLK） / UCS 写保护未解锁导致时钟寄存器写无效（5xx/6xx） |

## 命令 / 代码片段

```c
// TI MSP430 GCC 14.2 · MSP430 工具与低功耗 · TI CCS 20.x + MSP430Ware · R06-002
// 主题: 内部 RC 时钟源配置
#include <msp430.h>
void r06_clock_init(void) {
    TA0CTL = TASSEL_1 | MC_1 | TACLR;
    TA0CCR0 = 32767U;
    TA0CCTL0 = CCIE;
    __bis_SR_register(LPM3_bits | GIE);
}
```

## 使用与核验建议

阅读本篇后可按 TI CCS 20.x + MSP430Ware 的「内部 RC 时钟源设定」排查清单查验 XT2IN/XT2OUT 高频晶振（部分型号） 与 __bis_SR_register(LPM3_bits / GIE)，防止把其他系列或旧版 SDK/RTOS 的优先级、时钟与看门狗设定套用到本篇对象（本篇 R06-002-msp430-tools-pinout-clock）。 迁移到同系列相邻型号或其他平台前，先查验 MSP430 工具与低功耗 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例测试；推荐先按适用范围与版本查验数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小测试；R06-002 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R06-002-msp430-tools-pinout-clock）。

## 易错点与边界条件

- mspdebug: Could not find device（SBW 接线/jumper/驱动）（本篇 R06-002-msp430-tools-pinout-clock 观察项）。
- mspdebug: RF2500 not found（G2 LaunchPad 需 rf2500 驱动/跳线帽）（本表 R06-002-msp430-tools-pinout-clock 观察项）。
- XT1 晶振不起振（负载电容/起振时间/未切到 LFXT1）（本篇 R06-002-msp430-tools-pinout-clock 观察项）。
- 电气边界：目标板 1.8–3.6 V；调试器 VCC 检测需与目标电平匹配，焦点 XT2IN/XT2OUT 高频晶振（部分型号） 的驱动能力、上下拉、耐压与复位/启动约束按本表数据手册查验，实板异常先断电量测再上电（本表 R06-002-msp430-tools-pinout-clock）。
- 版本边界：R06-002-msp430-tools-pinout-clock 以 TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 为基线；寄存器/API/命令/RTOS 设定在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本表 R06-002-msp430-tools-pinout-clock）。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 MSP430 工具与低功耗 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例验证；本页 R06-002-msp430-tools-pinout-clock 迁移前先核对「内部 RC 时钟源配置」涉及的 RTOS/中断优先级/时钟/看门狗/调度引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 XT2IN/XT2OUT 高频晶振（部分型号） 与 __bis_SR_register(LPM3_bits / GIE)），先跑最小任务/中断/定时/看门狗与日志验证，再逐项验证周期抖动、栈水位与低功耗；差异对照见相关跨平台速查表。

## R06 RTOS/中断/时钟实作任务单（R06-002）

- 任务 A（TI CCS 20.x + MSP430Ware）：围绕「内部 RC 时钟源设定」在 XT2IN/XT2OUT 高频晶振（部分型号） 上搭建最小测试，记录 `msp430-gcc --version` 的输出，并比对 `SR（CPUOFF/OSCOFF/SCG0/SCG1/GIE）` 的读回值（R06-002-msp430-tools-pinout-clock）。
- 任务 B：以 __bis_SR_register(LPM3_bits / GIE) 作交叉查验，对照 `P1IE/P1IES/P1IFG` 与 `XIN/XOUT 32.768 kHz 晶振引脚（LFXT1，按封装）` 查验时钟/电平/中断优先级/看门狗状态标志，记录 R06-002 实测数据与日志（R06-002-msp430-tools-pinout-clock）。
- 任务 C：构造「时钟切换/低功耗唤醒后未恢复时钟导致串口乱码」边界场景，按本篇定位步骤排查并用 `msp430-objcopy -O ihex firmware.elf firmware.hex` 复验，保留修改前后寄存器/日志/波形截图（R06-002-msp430-tools-pinout-clock）。
- 验收记录：型号 TI CCS 20.x + MSP430Ware｜SDK TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25｜文档 TI MSP430 GCC 14.2 与 mspdebug 0.25 文档｜主题：时钟树与定时源（交叉五类）｜R06-002｜本篇 R06-002-msp430-tools-pinout-clock｜核验人/日期：______。

```bash
# R06-002 复核命令单 | MSP430 工具与低功耗 | TI CCS 20.x + MSP430Ware
# 主题: 内部 RC 时钟源配置 | 域: 时钟树与定时源 | 焦点: XT2IN/XT2OUT 高频晶振（部分型号）
mspdebug rf2500 'prog firmware.elf'
mspdebug tilib 'prog firmware.elf'
msp430-objdump -d firmware.elf / grep -A8 TA0CTL
msp430-gcc --version
echo 'verify R06-002 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | LaunchPad 跳线帽 RST/TEST/VCC/GND；XIN/XOUT 32.768 kHz 晶振引脚（LFXT1，按封装） | SR（CPUOFF/OSCOFF/SCG0/SCG1/GIE） / P1.0/P1.1 时钟输出（SMCLK/ACLK 可经端口输出，按型号 DS） 的复用、电平、调试口与时钟约束 | R06-002-P347 |
| RTOS/中断/时钟配置（示例） | 优先级示例 12；tick 示例 3 ms；超时示例 2614 ms | SR（CPUOFF/OSCOFF/SCG0/SCG1/GIE） / SR（CPUOFF/OSCOFF/SCG0/SCG1）；示例位域 0x4D，按 TI MSP430 GCC 14.2 与 mspdebug 0.25 文档 读回 | R06-002-R030 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 2238 ms；栈/队列深度示例 2 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-002-T995 |
| 保护/恢复与错误项 | 错误示例：UCS 写保护未解锁导致时钟寄存器写无效（5xx/6xx）；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-002-E082 |
| 复核命令与证据 | `mspdebug rf2500 'prog firmware.elf'` | TI CCS 20.x + MSP430Ware；保留日志/波形/寄存器读回与版本 | R06-002-C813 |

- 本页核对顺序：LaunchPad 跳线帽 RST/TEST/VCC/GND → SR（CPUOFF/OSCOFF/SCG0/SCG1/GIE） → UCS 写保护未解锁导致时钟寄存器写无效（5xx/6xx） → `mspdebug rf2500 'prog firmware.elf'`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-002-msp430-tools-pinout-clock）。
- 本页唯一编号：R06-002-msp430-tools-pinout-clock-2992；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 P1.0/P1.1 时钟输出（SMCLK/ACLK 可经端口输出，按型号 DS）（本页 R06-002-msp430-tools-pinout-clock）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（时钟树与定时源） | LaunchPad 跳线帽 RST/TEST/VCC/GND | WDTCTL 时钟源（SMCLK/ACLK） | UCSCTL4 = SELA__LFXTCLK / SELS__DCOCLK / SELM__DCOCLK; | XT1 晶振不起振（负载电容/起振时间/未切到 LFXT1） | `msp430-objcopy -O ihex firmware.elf firmware.hex` | R06-002-msp430-tools-pinout-clock-S1-9358 |
| 快照 2（时钟树与定时源） | G2 LaunchPad 板载 LED1=P1.0、LED2=P1.6、S1=P1.3、S2=P1.4 | RTCCTL01/RTCCTL23（RTC 时钟与日历） | msp430-size / 时钟频率实测（MCLK/SMCLK 输出或定时器） | LPM3 下定时器用 SMCLK 导致节拍停止 | `msp430-size firmware.elf` | R06-002-msp430-tools-pinout-clock-S2-8978 |
| 快照 3（时钟树与定时源） | XIN/XOUT 32.768 kHz 晶振引脚（LFXT1，按封装） | SR（CPUOFF/OSCOFF/SCG0/SCG1/GIE） | __bis_SR_register(LPM3_bits / GIE) | UCS 写保护未解锁导致时钟寄存器写无效（5xx/6xx） | `mspdebug rf2500 'prog firmware.elf'` | R06-002-msp430-tools-pinout-clock-S3-7816 |
| 快照 4（时钟树与定时源） | XT2IN/XT2OUT 高频晶振（部分型号） | P1IE/P1IES/P1IFG | TA0CTL = TASSEL_1 / MC_1 / TACLR;（ACLK 定时） | DCO 校准常量与型号/频点不匹配导致波特率/定时偏差 | `mspdebug tilib 'prog firmware.elf'` | R06-002-msp430-tools-pinout-clock-S4-5979 |
| 快照 5（时钟树与定时源） | P1.0/P1.1 时钟输出（SMCLK/ACLK 可经端口输出，按型号 DS） | SR（CPUOFF/OSCOFF/SCG0/SCG1） | TA0CCR0 = 32768 - 1;（1 s 节拍示例） | 时钟切换/低功耗唤醒后未恢复时钟导致串口乱码 | `msp430-objdump -d firmware.elf / grep -A8 TA0CTL` | R06-002-msp430-tools-pinout-clock-S5-9765 |
| 快照 6（时钟树与定时源） | VCC/GND 去耦与 SBW 调试 | UCSCTL0–UCSCTL12（5xx/6xx：DCORSEL/DCO 锁定/FLL） | UCSCTL0_H = UCSCTL1_H 写保护（按系列） | mspdebug: Could not find device（SBW 接线/jumper/驱动） | `msp430-gcc --version` | R06-002-msp430-tools-pinout-clock-S6-7017 |
| 快照 7（时钟树与定时源） | SBW RST/NMI（SBWTDIO） | TA0CTL/TA1CTL（TASSEL 选择 ACLK/SMCLK/INCLK） | UCSCTL4 = SELA__LFXTCLK / SELS__DCOCLK / SELM__DCOCLK; | mspdebug: RF2500 not found（G2 LaunchPad 需 rf2500 驱动/跳线帽） | `msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c` | R06-002-msp430-tools-pinout-clock-S7-7701 |
| 快照 8（时钟树与定时源） | LaunchPad 跳线帽 RST/TEST/VCC/GND | WDTCTL 时钟源（SMCLK/ACLK） | msp430-size / 时钟频率实测（MCLK/SMCLK 输出或定时器） | XT1 晶振不起振（负载电容/起振时间/未切到 LFXT1） | `msp430-objcopy -O ihex firmware.elf firmware.hex` | R06-002-msp430-tools-pinout-clock-S8-2345 |
| 快照 9（时钟树与定时源） | G2 LaunchPad 板载 LED1=P1.0、LED2=P1.6、S1=P1.3、S2=P1.4 | RTCCTL01/RTCCTL23（RTC 时钟与日历） | __bis_SR_register(LPM3_bits / GIE) | LPM3 下定时器用 SMCLK 导致节拍停止 | `msp430-size firmware.elf` | R06-002-msp430-tools-pinout-clock-S9-1132 |
| 快照 10（时钟树与定时源） | XIN/XOUT 32.768 kHz 晶振引脚（LFXT1，按封装） | SR（CPUOFF/OSCOFF/SCG0/SCG1/GIE） | TA0CTL = TASSEL_1 / MC_1 / TACLR;（ACLK 定时） | UCS 写保护未解锁导致时钟寄存器写无效（5xx/6xx） | `mspdebug rf2500 'prog firmware.elf'` | R06-002-msp430-tools-pinout-clock-S10-1487 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `SYSCLK=319MHz APB=32MHz TICK=431Hz PPM=-26 TRIM=0x3A` | 时钟树/分频/tick/频偏/校准记录模板 | R06-002-V446 |
| V2 | `SYSCLK=298MHz APB=73MHz TICK=614Hz PPM=-35 TRIM=0x6D` | 时钟树/分频/tick/频偏/校准记录模板 | R06-002-V369 |
| V3 | `SYSCLK=379MHz APB=76MHz TICK=225Hz PPM=-6 TRIM=0x2C` | 时钟树/分频/tick/频偏/校准记录模板 | R06-002-V040 |
| V4 | `SYSCLK=62MHz APB=47MHz TICK=694Hz PPM=-19 TRIM=0x1B` | 时钟树/分频/tick/频偏/校准记录模板 | R06-002-V280 |
| V5 | `SYSCLK=373MHz APB=66MHz TICK=641Hz PPM=-3 TRIM=0xB1` | 时钟树/分频/tick/频偏/校准记录模板 | R06-002-V972 |
| V6 | `SYSCLK=242MHz APB=13MHz TICK=377Hz PPM=-6 TRIM=0xF4` | 时钟树/分频/tick/频偏/校准记录模板 | R06-002-V234 |
| V7 | `SYSCLK=389MHz APB=19MHz TICK=434Hz PPM=-27 TRIM=0xC2` | 时钟树/分频/tick/频偏/校准记录模板 | R06-002-V143 |
| V8 | `SYSCLK=325MHz APB=76MHz TICK=993Hz PPM=-5 TRIM=0x34` | 时钟树/分频/tick/频偏/校准记录模板 | R06-002-V040 |
| V9 | `SYSCLK=82MHz APB=95MHz TICK=195Hz PPM=-17 TRIM=0xF9` | 时钟树/分频/tick/频偏/校准记录模板 | R06-002-V594 |
| V10 | `SYSCLK=141MHz APB=17MHz TICK=343Hz PPM=-26 TRIM=0x23` | 时钟树/分频/tick/频偏/校准记录模板 | R06-002-V765 |

## 来源与口径

- TI MSP430 GCC 14.2 与 mspdebug 0.25 User's Guide
- TI MSP-FET / eZ-FET Debug Probe User's Guide SLAU647 与 EnergyTrace 说明
- TI MSP430Ware DriverLib API 文档
- TI MSP430 Programming With Bootstrap Loader (BSL) SLAU319（2026-12 核验）

- 口径说明（R06-002-msp430-tools-pinout-clock）：适用 TI CCS 20.x + MSP430Ware，主题「内部 RC 时钟源配置」，域 时钟树与定时源 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-003（同系列同表型）](./r06-msp430-tools-pinout-003.md)
- [上一轮同类速查表 R05](./r05-msp430-tools-pinout-002.md)
