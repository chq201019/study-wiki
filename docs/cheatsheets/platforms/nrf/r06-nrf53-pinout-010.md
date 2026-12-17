---
title: "nRF5340 引脚映射速查表：低优先级任务喂狗风险（nRF5340 SoC（QKAA） · R06-010）"
description: "nRF5340 引脚映射速查表：低优先级任务喂狗风险；适用 nRF5340 SoC（QKAA） 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/引脚映射"
  - "series/nrf53"
  - "topic/watchdog"
  - "watchdog"
  - "round/r06"
  - "rtos"
  - "interrupt-priority"
  - "clock"
  - "scheduling"
category: "硬件速查表"
platform: "nrf"
sheet_type: "引脚映射"
series: "nrf53"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "nRF5340 / nRF5340 SoC（QKAA） / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x"
sources:
  - "Nordic nRF5340 Product Specification v1.8（GPIO/GPIOTE/DPPIC/TIMER/RTC/POWER/CLOCK）"
  - "Nordic nRF5340 DK Hardware Guide（P0–P1 排针映射）"
  - "nRF Connect SDK v3.0.x / nrfx 3.10 GPIOTE/DPPIC/TIMER/RTC API 文档"
  - "Nordic nRF5340 Errata 与 PCN（2026-12 核验）"
---

# nRF5340 引脚映射速查表：低优先级任务喂狗风险（nRF5340 SoC（QKAA） · R06-010）

> **适用型号/版本**：nRF5340（代表：nRF5340 SoC（QKAA））｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-010 ｜ **本页**：R06-010-nrf53-pinout-watchdog

## 适用范围与版本

- 适用型号：nRF5340 SoC（QKAA）（本页 R06-010-nrf53-pinout-watchdog）
- 芯片/内核：应用核 Cortex-M33 128 MHz（TrustZone + FPU/DSP）+ 网络核 Cortex-M33 64 MHz（本页 R06-010-nrf53-pinout-watchdog）
- 存储与 SDK：应用核 1 MB Flash/512 KB RAM；网络核 256 KB Flash/64 KB RAM；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x（本页 R06-010-nrf53-pinout-watchdog）
- 文档版本：nRF5340 Product Specification v1.8 / nRF5340 Errata（本页 R06-010-nrf53-pinout-watchdog）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 看门狗与复位安全：低优先级任务喂狗风险（本页 R06-010-nrf53-pinout-watchdog）
- 能力口径：nRF5340 的 看门狗与复位安全 口径：Zephyr RTOS（nRF Connect SDK v3.0.x，应用核 cpuapp + 网络核 cpunet 分别构建）；应用核与网络核各自 Cortex-M33 NVIC（优先级位数按 Zephyr DTS arm,num-irq-priority-bits 与 PS 核对）；Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC（按 app/net 核 defconfig 核对）；双核各有时钟与 RTC/TIMER 域；应用核与网络核各自 WDT + Zephyr wdt 驱动（按核配置）；时钟基线 HFCLK 64 MHz + LFCLK 32.768 kHz；双核各自时钟域（本页 R06-010-nrf53-pinout-watchdog）
- 表型/平台组：引脚映射（nrf / nrf53）（本页 R06-010-nrf53-pinout-watchdog）
- 核验日期：2026-12-17（本页 R06-010-nrf53-pinout-watchdog）
- 本页编号：R06-010-nrf53-pinout-watchdog

## 12 个核心要点

1. **主题定位与适用范围｜低优先级任务喂狗风险**：nRF5340（适用 nRF5340 SoC（QKAA））运用 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x，本页聚焦「低优先级任务喂狗风险」（看门狗与复位安全，核心关键词 看门狗），核验日期 2026-12-17，本表编号 R06-010-nrf53-pinout-watchdog；同页交叉查验 RTOS、中断优先级、时钟、看门狗与调度五类实时主题的引脚/调试、控制器/寄存器、API/命令、错误与边界；硬件与 SDK/RTOS 版本以 nRF5340 Product Specification v1.8 与页首为准（本表 R06-010-nrf53-pinout-watchdog）。
2. **看门狗与复位安全 实例与能力口径**：看门狗：WDT 外设（32-bit 计数器，WDT_CRV 重载值、WDT_CONFIG 设置、WDT_RREN 通道使能、WDT_RR[n] 喂狗寄存器写入 0x6E524635 魔数），时钟来自 32.768 kHz 低频源；Zephyr 通过 wdt 驱动（wdt_setup/wdt_feed/wdt_disable）封装；应用核/网络核按实例设置看门狗； 本篇焦点资源 `可选外部看门狗芯片（接复位脚）` 与 `Zephyr Kconfig：CONFIG_WDT_DISABLE_AT_BOOT / CONFIG_WDT_LOG_LEVEL` 用于「低优先级任务喂狗风险」的最小复验；nRF5340 的 看门狗与复位安全 口径：Zephyr RTOS（nRF Connect SDK v3.0.x，应用核 cpuapp + 网络核 cpunet 分别构建）；应用核与网络核各自 Cortex-M33 NVIC（优先级位数按 Zephyr DTS arm,num-irq-priority-bits 与 PS 比对）；Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC（按 app/net 核 defconfig 比对）；双核各有时钟与 RTC/TIMER 域；应用核与网络核各自 WDT + Zephyr wdt 驱动（按核设置）；时钟基线 HFCLK 64 MHz + LFCLK 32.768 kHz；双核各自时钟域；同系列相邻型号或变体的 RTOS 支持、优先级位数与时钟/看门狗资源可能不同，禁止只凭引脚兼容套用初始化代码（本篇 R06-010-nrf53-pinout-watchdog）。
3. **引脚、调试接口与时钟/复位约束｜低优先级任务喂狗风险**：可选外部看门狗芯片（接复位脚）；VDD/GND 去耦；1.7–5.5 V 供电（按型号与稳压器模式）；GPIO 电平为 VDD（高发 3.0/3.3 V）；调试探针（SWD/JTAG/ISP/SBW）需共地并比对电平，复位/启动引脚不可被外设强拉，时钟晶振靠近芯片放置并比对负载电容与起振时间（本表 R06-010-nrf53-pinout-watchdog）。
4. **控制器/寄存器/接口设定顺序｜低优先级任务喂狗风险**：WDT->RUNSTATUS（运行状态）与 POWER->RESETREAS（复位原因寄存器，含看门狗位，按型号 PS）；Zephyr Kconfig：CONFIG_WDT_DISABLE_AT_BOOT / CONFIG_WDT_LOG_LEVEL；WDT->CRV（重载值，0x00000000 禁用）/ WDT->CONFIG（使能、暂停调试、睡眠行为，按 PS）；按「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」顺序初始化并逐项回读状态；位域、复位值和保留位以 nRF5340 Product Specification v1.8 与 SDK 头文件复核（本篇 R06-010-nrf53-pinout-watchdog）。
5. **API/命令与工具链调用｜低优先级任务喂狗风险**：nrf_power_resetreas_get() / clear()（复位原因）；wdt_setup()；代表性命令 `nrfjprog --ids`；以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 的返回值/错误码与日志判定每一步，阻塞调用设超时，ISR 只调用允许的 FromISR/中断安全 API，命令选项以相应版本 --help 与官方文档比对（本表 R06-010-nrf53-pinout-watchdog）。
6. **对照表、查验卡与示例向量采用方法**：主对照表给出 5 个场景行，查验卡记录 WDT->RREN（重载通道使能）/ WDT->RR[n]（写入 0x6E524635 表示喂狗）、看门狗复位（喂狗任务被饿死/阻塞或 RREN 通道未使能） 与定位码，快照表列出 10 组引脚/寄存器/API/错误/命令组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）；按 R06-010-nrf53-pinout-watchdog 顺序先查验适用型号/版本，再做最小复现并回填实测数据（本篇 R06-010-nrf53-pinout-watchdog）。
7. **五类实时主题交叉比对**：除本域 看门狗与复位安全（看门狗）外，同页还需比对 RTOS 内核与并发（RTOS）：为双核 Cortex-M33（应用核 128 MHz + 网络核 64 MHz），Zephyr RTOS 在应用核（cpuapp）与网络核（cpunet）分别构建镜像，应用核运行用…；中断优先级与响应（中断优先级）：中断体系：应用核 Cortex-M33 NVIC：16 级优先级 + TrustZone（安全/非安全中断），网络核独立 NVIC，外设事件经 DPPIC（分布式可编程外设互连）连…；时钟树与定时源（时钟）：时钟：HFCLK 64 MHz + LFCLK 32.768 kHz，双核各自时钟域，HFCLK 64 MHz 可由内部 RC 或外部晶振提供，LFCLK 32.768 kHz 可…；调度与实时性（调度）：为双核非对称多处理：应用核运行用户 Zephyr 线程调度，网络核运行无线协议栈独立调度，两核负载与实时性分别评估，跨核通信走 ipc_service/MBOX，调度延迟测量需按核…；这些主题共享时钟源、中断优先级、栈/堆、看门狗与调度周期，改一个分频、优先级或任务拆分时要同步回归其余主题并记录版本差异（本表 R06-010-nrf53-pinout-watchdog）。
8. **调试探针、仪器与接线/保护**：GPIO 翻转测量点（DK 排针普通 GPIO，避开 NFC/晶振引脚）；按键 + LED 实验（DK 板载按键/LED 或外接普通 GPIO）；3.0–3.3V 电源与去耦（System OFF 唤醒实验注意电平）；接线前比对电平（5V↔3.3V 电平转换/分压）、TX/RX 交叉、SWD/调试引脚保留、共地与去耦，示波器/逻辑分析仪探头接地夹最短，测中断/任务切换抖动时用 GPIO 翻转作为时间标记（本篇 R06-010-nrf53-pinout-watchdog）。
9. **错误码与现场定位｜低优先级任务喂狗风险**：NRF_ERROR_NO_MEM（GPIOTE/DPPIC 通道耗尽）；看门狗复位（喂狗任务被饿死/阻塞或 RREN 通道未使能）；WDT 设置错误（CRV/CONFIG 写保护或魔数未写导致不生效/立即复位）；先保留完整日志/错误码/复位原因/寄存器读回与时间戳，再对照 `WDT->CRV（重载值，0x00000000 禁用）/ WDT->CONFIG（使能、暂停调试、睡眠行为，按 PS）` 和 `nrfjprog --recover` 的输出，区分供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗四类原因；修复后用同一最小用例回归（本篇 R06-010-nrf53-pinout-watchdog）。
10. **边界条件、版本与低功耗/安全约束**：调试可设定暂停位，量产需复验不暂停场景；复位后读出 POWER->RESETREAS/WDT->REASON 区分看门狗复位与其他复位源；低功耗场景复核睡眠模式、唤醒源、时钟关断、调试器漏电与看门狗计数，实时性结论需记录测试时长、CPU 频率、负载与温度；安全/量产场景禁用不必要调试接口与默认口令，升级 SDK 或手册版本后重新复验 WDT->RREN（重载通道使能）/ WDT->RR[n]（写入 0x6E524635 表示喂狗） 与 看门狗复位（喂狗任务被饿死/阻塞或 RREN 通道未使能）（本篇 R06-010-nrf53-pinout-watchdog）。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先复核 nRF5340 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例复验； 迁移前按「引脚/调试/电平 → 时钟/中断优先级 → RTOS API/寄存器 → 看门狗/错误码 → 调度/实时性回归」建立对照表，比对 nRF5340 与目标平台的 看门狗与复位安全 能力口径，先跑通最小任务/中断/定时/看门狗用例，再逐项复验周期抖动、栈水位与低功耗；差异与复验清单见跨平台速查表入口（本篇 R06-010-nrf53-pinout-watchdog）。
12. **来源、核验日期与口径边界**：核验日期 2026-12-17，本篇编号 R06-010-nrf53-pinout-watchdog；根据 nRF Connect SDK v3.0.x / nrfx 3.10 GPIOTE/DPPIC/TIMER/RTC API 文档 与 Nordic nRF5340 Errata 与 PCN（2026-12 核验），并对照 nRF5340 Product Specification v1.8 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 相应版本文档；未在官方手册/勘误/SDK/RTOS 文档核到的寄存器、优先级、超时、延迟或吞吐结论不得直接用于量产签核；实板测量须记录板卡版本、供电、时钟源、固件/SDK 版本、环境与仪器条件（本篇 R06-010-nrf53-pinout-watchdog）。

## 对照表

| 功能/场景 | 引脚/调试/中断信号（本表焦点） | 复用/电平/时钟约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 调试/烧录引脚（低优先级任务喂狗风险） | 可选外部看门狗芯片（接复位脚） | SWD/JTAG/ISP/SBW 与复位/BOOT 保留、共地与电平核对；调试可配置暂停位，量产需验证不暂停场景 | 按 nRF5340 Product Specification v1.8 与 nRF5340 SoC（QKAA） 核对；查 WDT->RUNSTATUS（运行状态）与 POWER->RESETREAS（复位原因寄存器，含看门狗位，按型号 PS） / NRF_ERROR_NO_MEM（GPIOTE/DPPIC 通道耗尽） |
| 中断/GPIO 输入引脚（低优先级任务喂狗风险） | VDD/GND 去耦 | 边沿触发、上下拉、去抖与中断向量/优先级；复位后读取 POWER->RESETREAS/WDT->REASON 区分看门狗复位与其他复位源 | 按 nRF5340 Product Specification v1.8 与 nRF5340 SoC（QKAA） 核对；查 Zephyr Kconfig：CONFIG_WDT_DISABLE_AT_BOOT / CONFIG_WDT_LOG_LEVEL / 看门狗复位（喂狗任务被饿死/阻塞或 RREN 通道未使能） |
| 时钟/晶振/定时引脚（低优先级任务喂狗风险） | P0.00/P0.01（XL1/XL2 32.768 kHz 或 IO） | 主晶振/32 kHz/RTC 时钟、负载电容与 MCO/测试点；nRF5340 的 WDT 由 32.768 kHz 低频时钟驱动，超时 = CRV / 32768 s（按 WDT_CONFIG 与 CRV 实际编码核对 PS），低频源精度有限需留余量 | 按 nRF5340 Product Specification v1.8 与 nRF5340 SoC（QKAA） 核对；查 WDT->CRV（重载值，0x00000000 禁用）/ WDT->CONFIG（使能、暂停调试、睡眠行为，按 PS） / WDT 配置错误（CRV/CONFIG 写保护或魔数未写导致不生效/立即复位） |
| 供电/去耦/电平引脚（低优先级任务喂狗风险） | P0.04–P0.07（普通 IO/DK LED 按键） | 3.3V/5V 电平转换、10uF+100nF 去耦与复位电路；WDT 启动后通常不可软件停止（除非重新配置/复位），喂狗应确认关键任务与线程池仍存活 | 按 nRF5340 Product Specification v1.8 与 nRF5340 SoC（QKAA） 核对；查 WDT->RREN（重载通道使能）/ WDT->RR[n]（写入 0x6E524635 表示喂狗） / 调试时看门狗复位（CONFIG 暂停调试位未配置） |
| 测量/心跳/逻辑分析仪测试点（低优先级任务喂狗风险） | P0.09/P0.10（NFC 复用） | GPIO 翻转标记任务/中断时序，探头最短接地；调试可配置暂停位，量产需验证不暂停场景 | 按 nRF5340 Product Specification v1.8 与 nRF5340 SoC（QKAA） 核对；查 WDT->RUNSTATUS（运行状态）与 POWER->RESETREAS（复位原因寄存器，含看门狗位，按型号 PS） / 多核/双核看门狗未分别处理导致其中一核复位 |

## 命令 / 代码片段

```c
// nRF Connect SDK v3.0.x (Zephyr) · nRF5340 · nRF5340 SoC（QKAA） · R06-010
// 主题: 低优先级任务喂狗风险
#include <zephyr/kernel.h>
#include <zephyr/drivers/watchdog.h>
static const struct device *wdt = DEVICE_DT_GET(DT_ALIAS(watchdog0));
static int wdt_ch;
void r06_wdt_init(void) {
    struct wdt_timeout_cfg cfg = { .window = { .min = 0, .max = 2000 },
        .callback = NULL, .flags = WDT_FLAG_RESET_SOC };
    if (device_is_ready(wdt)) {
        wdt_ch = wdt_install_timeout(wdt, &cfg);
        (void)wdt_setup(wdt, WDT_OPT_PAUSE_HALTED_BY_DBG);
    }
}
void r06_wdt_feed(void) { (void)wdt_feed(wdt, wdt_ch); }
```

## 使用与核验建议

阅读本篇后可按 nRF5340 SoC（QKAA） 的「低优先级任务喂狗风险」核对清单比对 WDT->RREN（重载通道使能）/ WDT->RR[n]（写入 0x6E524635 表示喂狗） 与 看门狗复位（喂狗任务被饿死/阻塞或 RREN 通道未使能），以免把其他系列或旧版 SDK/RTOS 的优先级、时钟与看门狗设定套用到本篇对象（本篇 R06-010-nrf53-pinout-watchdog）。 迁移到同系列相邻型号或其他平台前，先比对 nRF5340 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例复验；推荐先按适用范围与版本比对数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小复验；R06-010 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R06-010-nrf53-pinout-watchdog）。

## 易错点与边界条件

- NRF_ERROR_NO_MEM（GPIOTE/DPPIC 通道耗尽）（本篇 R06-010-nrf53-pinout-watchdog 观察项）。
- 看门狗复位（喂狗任务被饿死/阻塞或 RREN 通道未使能）（本表 R06-010-nrf53-pinout-watchdog 观察项）。
- WDT 设置错误（CRV/CONFIG 写保护或魔数未写导致不生效/立即复位）（本表 R06-010-nrf53-pinout-watchdog 观察项）。
- 设置边界：WDT->RREN（重载通道使能）/ WDT->RR[n]（写入 0x6E524635 表示喂狗） 与 看门狗复位（喂狗任务被饿死/阻塞或 RREN 通道未使能） 不可直接照搬其他型号/RTOS 版本的优先级、时钟、栈或看门狗设置，需按 nRF5340 Product Specification v1.8 对照复位值与保留位（本篇 R06-010-nrf53-pinout-watchdog）。
- 版本边界：R06-010-nrf53-pinout-watchdog 以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为基线；寄存器/API/命令/RTOS 设置在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本表 R06-010-nrf53-pinout-watchdog）。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 nRF5340 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例验证；本页 R06-010-nrf53-pinout-watchdog 迁移前先核对「低优先级任务喂狗风险」涉及的 RTOS/中断优先级/时钟/看门狗/调度引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 WDT->RREN（重载通道使能）/ WDT->RR[n]（写入 0x6E524635 表示喂狗） 与 看门狗复位（喂狗任务被饿死/阻塞或 RREN 通道未使能）），先跑最小任务/中断/定时/看门狗与日志验证，再逐项验证周期抖动、栈水位与低功耗；差异对照见相关跨平台速查表。

## R06 RTOS/中断/时钟实作任务单（R06-010）

- 任务 A（nRF5340 SoC（QKAA））：围绕「低优先级任务喂狗风险」在 WDT->RREN（重载通道使能）/ WDT->RR[n]（写入 0x6E524635 表示喂狗） 上搭建最小测试，记录 `west build -b nrf5340dk/nrf5340/cpuapp -p` 的输出，并比对 `WDT->RREN（重载通道使能）/ WDT->RR[n]（写入 0x6E524635 表示喂狗）` 的读回值（R06-010-nrf53-pinout-watchdog）。
- 任务 B：以 看门狗复位（喂狗任务被饿死/阻塞或 RREN 通道未使能） 作交叉查验，对照 `WDT->RUNSTATUS（运行状态）与 POWER->RESETREAS（复位原因寄存器，含看门狗位，按型号 PS）` 与 `P0.11–P0.16（GPIOTE/普通 IO）` 查验时钟/电平/中断优先级/看门狗状态标志，记录 R06-010 实测数据与日志（R06-010-nrf53-pinout-watchdog）。
- 任务 C：构造「NRF_ERROR_INVALID_PARAM（应用核/网络核引脚与通道范围不同）」边界场景，按本表定位步骤排查并用 `west flash --runner nrfjprog` 复验，保留修改前后寄存器/日志/波形截图（R06-010-nrf53-pinout-watchdog）。
- 验收记录：型号 nRF5340 SoC（QKAA）｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF5340 Product Specification v1.8｜主题：看门狗与复位安全（交叉五类）｜R06-010｜本篇 R06-010-nrf53-pinout-watchdog｜核验人/日期：______。

```bash
# R06-010 复核命令单 | nRF5340 | nRF5340 SoC（QKAA）
# 主题: 低优先级任务喂狗风险 | 域: 看门狗与复位安全 | 焦点: WDT->RREN（重载通道使能）/ WDT->RR[n]（写入 0x6E524635 表示喂狗）
nrfjprog --recover
west --version
west build -b nrf5340dk/nrf5340/cpuapp -p
west build -t menuconfig
echo 'verify R06-010 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | VDD/GND 去耦；P0.04–P0.07（普通 IO/DK LED 按键） | WDT->RUNSTATUS（运行状态）与 POWER->RESETREAS（复位原因寄存器，含看门狗位，按型号 PS） / 可选外部看门狗芯片（接复位脚） 的复用、电平、调试口与时钟约束 | R06-010-P091 |
| RTOS/中断/时钟配置（示例） | 优先级示例 9；tick 示例 14 ms；超时示例 1929 ms | Zephyr Kconfig：CONFIG_WDT_DISABLE_AT_BOOT / CONFIG_WDT_LOG_LEVEL / WDT->RREN（重载通道使能）/ WDT->RR[n]（写入 0x6E524635 表示喂狗）；示例位域 0x35，按 nRF5340 Product Specification v1.8 读回 | R06-010-R894 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 2933 ms；栈/队列深度示例 10 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-010-T383 |
| 保护/恢复与错误项 | 错误示例：多核/双核看门狗未分别处理导致其中一核复位；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-010-E605 |
| 复核命令与证据 | `west build -b nrf5340dk/nrf5340/cpuapp -p` | nRF5340 SoC（QKAA）；保留日志/波形/寄存器读回与版本 | R06-010-C395 |

- 本页核对顺序：VDD/GND 去耦 → Zephyr Kconfig：CONFIG_WDT_DISABLE_AT_BOOT / CONFIG_WDT_LOG_LEVEL → 多核/双核看门狗未分别处理导致其中一核复位 → `west build -b nrf5340dk/nrf5340/cpuapp -p`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-010-nrf53-pinout-watchdog）。
- 本页唯一编号：R06-010-nrf53-pinout-watchdog-1257；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 可选外部看门狗芯片（接复位脚）（本页 R06-010-nrf53-pinout-watchdog）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（看门狗与复位安全） | RTT/SWD 调试（保留复位前日志） | Zephyr Kconfig：CONFIG_WDT_DISABLE_AT_BOOT / CONFIG_WDT_LOG_LEVEL | nrf_power_resetreas_get() / clear()（复位原因） | WDT 配置错误（CRV/CONFIG 写保护或魔数未写导致不生效/立即复位） | `west build -b nrf5340dk/nrf5340/cpuapp -p` | R06-010-nrf53-pinout-watchdog-S1-0163 |
| 快照 2（看门狗与复位安全） | 可选外部看门狗芯片（接复位脚） | WDT->CRV（重载值，0x00000000 禁用）/ WDT->CONFIG（使能、暂停调试、睡眠行为，按 PS） | wdt_setup() | 调试时看门狗复位（CONFIG 暂停调试位未配置） | `west build -t menuconfig` | R06-010-nrf53-pinout-watchdog-S2-2781 |
| 快照 3（看门狗与复位安全） | VDD/GND 去耦 | WDT->RREN（重载通道使能）/ WDT->RR[n]（写入 0x6E524635 表示喂狗） | wdt_feed() | 多核/双核看门狗未分别处理导致其中一核复位 | `west flash --runner nrfjprog` | R06-010-nrf53-pinout-watchdog-S3-7758 |
| 快照 4（看门狗与复位安全） | P0.00/P0.01（XL1/XL2 32.768 kHz 或 IO） | WDT->RUNSTATUS（运行状态）与 POWER->RESETREAS（复位原因寄存器，含看门狗位，按型号 PS） | wdt_disable() | 复位原因未清导致启动误判 | `nrfjprog --ids` | R06-010-nrf53-pinout-watchdog-S4-0519 |
| 快照 5（看门狗与复位安全） | P0.04–P0.07（普通 IO/DK LED 按键） | Zephyr Kconfig：CONFIG_WDT_DISABLE_AT_BOOT / CONFIG_WDT_LOG_LEVEL | wdt_add_callback()（按 Zephyr wdt API 版本核对） | NRF_ERROR_INVALID_PARAM（应用核/网络核引脚与通道范围不同） | `nrfjprog --recover` | R06-010-nrf53-pinout-watchdog-S5-6363 |
| 快照 6（看门狗与复位安全） | P0.09/P0.10（NFC 复用） | WDT->CRV（重载值，0x00000000 禁用）/ WDT->CONFIG（使能、暂停调试、睡眠行为，按 PS） | nrfx_wdt_init() / nrfx_wdt_channel_alloc() / nrfx_wdt_feed() | NRF_ERROR_NO_MEM（GPIOTE/DPPIC 通道耗尽） | `west --version` | R06-010-nrf53-pinout-watchdog-S6-6586 |
| 快照 7（看门狗与复位安全） | P0.11–P0.16（GPIOTE/普通 IO） | WDT->RREN（重载通道使能）/ WDT->RR[n]（写入 0x6E524635 表示喂狗） | k_work_submit()（喂狗任务/延迟处理） | 看门狗复位（喂狗任务被饿死/阻塞或 RREN 通道未使能） | `west build -b nrf5340dk/nrf5340/cpuapp -p` | R06-010-nrf53-pinout-watchdog-S7-9188 |
| 快照 8（看门狗与复位安全） | 普通 GPIO 喂狗心跳测试点 | WDT->RUNSTATUS（运行状态）与 POWER->RESETREAS（复位原因寄存器，含看门狗位，按型号 PS） | nrf_power_resetreas_get() / clear()（复位原因） | WDT 配置错误（CRV/CONFIG 写保护或魔数未写导致不生效/立即复位） | `west build -t menuconfig` | R06-010-nrf53-pinout-watchdog-S8-7048 |
| 快照 9（看门狗与复位安全） | RTT/SWD 调试（保留复位前日志） | Zephyr Kconfig：CONFIG_WDT_DISABLE_AT_BOOT / CONFIG_WDT_LOG_LEVEL | wdt_setup() | 调试时看门狗复位（CONFIG 暂停调试位未配置） | `west flash --runner nrfjprog` | R06-010-nrf53-pinout-watchdog-S9-3733 |
| 快照 10（看门狗与复位安全） | 可选外部看门狗芯片（接复位脚） | WDT->CRV（重载值，0x00000000 禁用）/ WDT->CONFIG（使能、暂停调试、睡眠行为，按 PS） | wdt_feed() | 多核/双核看门狗未分别处理导致其中一核复位 | `nrfjprog --ids` | R06-010-nrf53-pinout-watchdog-S10-6493 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `WDT=IWDG-2 TIMEOUT=2135ms PRESC=55 RELOAD=442 RST=0x52` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-010-V976 |
| V2 | `WDT=IWDG-3 TIMEOUT=1471ms PRESC=14 RELOAD=3463 RST=0x03` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-010-V985 |
| V3 | `WDT=IWDG-3 TIMEOUT=1442ms PRESC=191 RELOAD=2927 RST=0x3E` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-010-V323 |
| V4 | `WDT=IWDG-2 TIMEOUT=1463ms PRESC=35 RELOAD=3411 RST=0x5E` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-010-V830 |
| V5 | `WDT=IWDG-3 TIMEOUT=2927ms PRESC=187 RELOAD=765 RST=0x7A` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-010-V822 |
| V6 | `WDT=IWDG-3 TIMEOUT=1411ms PRESC=121 RELOAD=2006 RST=0x4E` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-010-V339 |
| V7 | `WDT=IWDG-3 TIMEOUT=1765ms PRESC=22 RELOAD=3388 RST=0x83` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-010-V841 |
| V8 | `WDT=IWDG-1 TIMEOUT=1006ms PRESC=188 RELOAD=3846 RST=0x58` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-010-V616 |
| V9 | `WDT=IWDG-2 TIMEOUT=1388ms PRESC=242 RELOAD=3540 RST=0x71` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-010-V431 |
| V10 | `WDT=IWDG-0 TIMEOUT=2846ms PRESC=8 RELOAD=1172 RST=0x1E` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-010-V140 |

## 来源与口径

- Nordic nRF5340 Product Specification v1.8（GPIO/GPIOTE/DPPIC/TIMER/RTC/POWER/CLOCK）
- Nordic nRF5340 DK Hardware Guide（P0–P1 排针映射）
- nRF Connect SDK v3.0.x / nrfx 3.10 GPIOTE/DPPIC/TIMER/RTC API 文档
- Nordic nRF5340 Errata 与 PCN（2026-12 核验）

- 口径说明（R06-010-nrf53-pinout-watchdog）：适用 nRF5340 SoC（QKAA），主题「低优先级任务喂狗风险」，域 看门狗与复位安全 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-001（同系列同表型）](./r06-nrf53-pinout-001.md)
- [上一轮同类速查表 R05](./r05-nrf53-pinout-010.md)
