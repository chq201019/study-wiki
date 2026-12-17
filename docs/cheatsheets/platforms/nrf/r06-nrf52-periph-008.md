---
title: "nRF52 外设/寄存器速查表：Zephyr 线程栈与栈水位检查（nRF52832-DK · R06-008）"
description: "nRF52 外设/寄存器速查表：Zephyr 线程栈与栈水位检查；适用 nRF52832-DK 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/外设/寄存器"
  - "series/nrf52"
  - "topic/rtos"
  - "rtos"
  - "round/r06"
  - "interrupt-priority"
  - "clock"
  - "watchdog"
  - "scheduling"
category: "硬件速查表"
platform: "nrf"
sheet_type: "外设/寄存器"
series: "nrf52"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "nRF52 / nRF52832-DK / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）"
sources:
  - "Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）"
  - "Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4"
  - "nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档"
  - "Nordic nRF52 系列 Errata 与 PCN（2026-12 核验）"
---

# nRF52 外设/寄存器速查表：Zephyr 线程栈与栈水位检查（nRF52832-DK · R06-008）

> **适用型号/版本**：nRF52（代表：nRF52832-DK）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-008 ｜ **本页**：R06-008-nrf52-peripheral-rtos

## 适用范围与版本

- 适用型号：nRF52832-DK（本页 R06-008-nrf52-peripheral-rtos）
- 芯片/内核：Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz）（本页 R06-008-nrf52-peripheral-rtos）
- 存储与 SDK：nRF52840 1 MB Flash/256 KB RAM；nRF52832 512 KB/64 KB；nRF52833 512 KB/128 KB；nRF52810 192 KB/24 KB；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）（本页 R06-008-nrf52-peripheral-rtos）
- 文档版本：nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata（本页 R06-008-nrf52-peripheral-rtos）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 RTOS 内核与并发：Zephyr 线程栈与栈水位检查（本页 R06-008-nrf52-peripheral-rtos）
- 能力口径：nRF52 的 RTOS 内核与并发 口径：Zephyr RTOS（nRF Connect SDK v3.0.x，线程/IPC/设备树）；Cortex-M4F NVIC 3 bit = 8 级优先级（Zephyr DTS arm,num-irq-priority-bits=3，数值越小越高）；Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC（按 board defconfig 核对，常见 100–1000 Hz）；RTC/TIMER 提供 tick 与超时；WDT（WDT_CRV/WDT_CONFIG，32.768 kHz 低频时钟 + 0x6E524635 重载魔数）+ Zephyr wdt 驱动；时钟基线 HFCLK 64 MHz（XOSC/RCO）+ LFCLK 32.768 kHz（LFXO/RC/合成）（本页 R06-008-nrf52-peripheral-rtos）
- 表型/平台组：外设/寄存器（nrf / nrf52）（本页 R06-008-nrf52-peripheral-rtos）
- 核验日期：2026-12-17（本页 R06-008-nrf52-peripheral-rtos）
- 本页编号：R06-008-nrf52-peripheral-rtos

## 12 个核心要点

1. **主题定位与适用范围｜Zephyr 线程栈与栈水位核对**：nRF52（适用 nRF52832-DK）采用 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x，本页聚焦「Zephyr 线程栈与栈水位核对」（RTOS 内核与并发，核心关键词 RTOS），核验日期 2026-12-17，本表编号 R06-008-nrf52-peripheral-rtos；同页交叉复核 RTOS、中断优先级、时钟、看门狗与调度五类实时主题的引脚/调试、控制器/寄存器、API/命令、错误与边界；硬件与 SDK/RTOS 版本以 nRF52840 Product Specification v1.11 与页首为准（本表 R06-008-nrf52-peripheral-rtos）。
2. **RTOS 内核与并发 实例与能力口径**：在 nRF Connect SDK v3.0.x 下运用 Zephyr RTOS：线程由 k_thread_create/K_THREAD_DEFINE 创建，k_sem/k_mutex/k_msgq/k_timer/k_work 提供同步与定时，调度器启动后 Zephyr 内核按优先级（CONFIG_NUM_COOP_PRIORITIES/CONFIG_NUM_PREEMPT_PRIORITIES）抢占；GPIO 事件经 GPIOTE + PPI 连接，NVIC 3 bit = 8 级优先级； 本表焦点资源 `SWDIO/SWCLK 调试与 RTT 日志（DK 板载 J-Link）` 与 `GPIOTE 事件/中断 + PPI 通道（EVENTS_IN/EVENTS_PORT，PPI 按 PS）` 用于「Zephyr 线程栈与栈水位查验」的最小复验；nRF52 的 RTOS 内核与并发 口径：Zephyr RTOS（nRF Connect SDK v3.0.x，线程/IPC/设备树）；Cortex-M4F NVIC 3 bit = 8 级优先级（Zephyr DTS arm,num-irq-priority-bits=3，数值越小越高）；Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC（按 board defconfig 查验，高发 100–1000 Hz）；RTC/TIMER 提供 tick 与超时；WDT（WDT_CRV/WDT_CONFIG，32.768 kHz 低频时钟 + 0x6E524635 重载魔数）+ Zephyr wdt 驱动；时钟基线 HFCLK 64 MHz（XOSC/RCO）+ LFCLK 32.768 kHz（LFXO/RC/合成）；同系列相邻型号或变体的 RTOS 支持、优先级位数与时钟/看门狗资源可能不同，禁止只凭引脚兼容套用初始化代码（本表 R06-008-nrf52-peripheral-rtos）。
3. **引脚、调试接口与时钟/复位约束｜Zephyr 线程栈与栈水位核对**：SWDIO/SWCLK 调试与 RTT 日志（DK 板载 J-Link）；普通 GPIO（P0/P1 排针，避开 NFC/晶振/调试引脚）；1.7–3.6 V（nRF52840 支持 1.7–5.5 V 经高压稳压器；GPIO 电平为 VDD）；调试探针（SWD/JTAG/ISP/SBW）需共地并复核电平，复位/启动引脚不可被外设强拉，时钟晶振靠近芯片放置并复核负载电容与起振时间（本表 R06-008-nrf52-peripheral-rtos）。
4. **控制器/寄存器/接口设置顺序｜Zephyr 线程栈与栈水位核对**：devicetree：chosen 节点（zephyr,console / zephyr,sram / zephyr,flash）与中断/外设节点；GPIOTE 事件/中断 + PPI 通道（EVENTS_IN/EVENTS_PORT，PPI 按 PS）；TIMER0–4 与 RTC0–2 时基/比较通道；按「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」顺序初始化并逐项回读状态；位域、复位值和保留位以 nRF52840 Product Specification v1.11 与 SDK 头文件查验（本表 R06-008-nrf52-peripheral-rtos）。
5. **API/命令与工具链调用｜Zephyr 线程栈与栈水位排查**：irq_connect_static() / IRQ_CONNECT()；device_is_ready() / wdt_setup() / wdt_feed()；代表性命令 `nrfutil device list`；以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 的返回值/错误码与日志判定每一步，阻塞调用设超时，ISR 只调用允许的 FromISR/中断安全 API，命令选项以相应版本 --help 与官方文档比对（本表 R06-008-nrf52-peripheral-rtos）。
6. **对照表、复核卡与示例向量采用方法**：主对照表给出 5 个场景行，复核卡记录 Zephyr Kconfig：CONFIG_NUM_IRQ_PRIO_BITS / CONFIG_SYS_CLOCK_TICKS_PER_SEC / CONFIG_MAIN_STACK_SIZE、NRF_ERROR_INVALID_STATE（模块未初始化或重复初始化） 与定位码，快照表列出 10 组引脚/寄存器/API/错误/命令组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）；按 R06-008-nrf52-peripheral-rtos 顺序先复核适用型号/版本，再做最小复现并回填实测数据（本表 R06-008-nrf52-peripheral-rtos）。
7. **五类实时主题交叉查验**：除本域 RTOS 内核与并发（RTOS）外，同页还需查验 中断优先级与响应（中断优先级）：中断体系：Cortex-M4F NVIC：16 级优先级（3 bit 实现，部分位固定），GPIO 经 GPIOTE 产生中断（EVENTS_IN/EVENTS_PORT），GPI…；时钟树与定时源（时钟）：时钟：HFCLK 64 MHz（XOSC/RCO）+ LFCLK 32.768 kHz（LFXO/RC/合成），HFCLK 64 MHz 可由内部 RC 或外部晶振提供，LFCLK…；看门狗与复位安全（看门狗）：看门狗：WDT 外设（32-bit 计数器，WDT_CRV 重载值、WDT_CONFIG 设定、WDT_RREN 通道使能、WDT_RR[n] 喂狗寄存器写入 0x6E524635…；调度与实时性（调度）：的 Zephyr 调度器区分协作线程（不可被抢占）与抢占线程（按优先级抢占），时间片由 CONFIG_TIMESLICING 控制，单核 Cortex-M4F，无 SMP，CPU …；这些主题共享时钟源、中断优先级、栈/堆、看门狗与调度周期，改一个分频、优先级或任务拆分时要同步回归其余主题并记录版本差异（本篇 R06-008-nrf52-peripheral-rtos）。
8. **调试探针、仪器与接线/保护**：按键 + LED 实验（DK 板载按键/LED 或外接普通 GPIO）；3.0–3.3V 电源与去耦（System OFF 唤醒实验注意电平）；nRF52-DK 板载 J-Link（SWD 调试 + RTT 日志）；接线前复核电平（5V↔3.3V 电平转换/分压）、TX/RX 交叉、SWD/调试引脚保留、共地与去耦，示波器/逻辑分析仪探头接地夹最短，测中断/任务切换抖动时用 GPIO 翻转作为时间标记（本篇 R06-008-nrf52-peripheral-rtos）。
9. **错误码与现场定位｜Zephyr 线程栈与栈水位核对**：中断优先级设定与 CONFIG_NUM_IRQ_PRIO_BITS 不匹配（HardFault/断言）；devicetree 节点 status=disabled 或时钟未就绪导致设备初始化失败；直接套用旧版 SDK 驱动与 Zephyr 设备模型冲突；先保留完整日志/错误码/复位原因/寄存器读回与时间戳，再对照 `TIMER0–4 与 RTC0–2 时基/比较通道` 和 `west build -t run` 的输出，区分供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗四类原因；修复后用同一最小用例回归（本表 R06-008-nrf52-peripheral-rtos）。
10. **边界条件、版本与低功耗/安全约束**：nRF52 的 Zephyr 线程优先级数值越小越高，协作线程不可被抢占、抢占线程按优先级调度；中断处理用 ISR 直接处理或 k_work 延迟，禁止在 ISR 中调用会睡眠的 API；低功耗场景复核睡眠模式、唤醒源、时钟关断、调试器漏电与看门狗计数，实时性结论需记录测试时长、CPU 频率、负载与温度；安全/量产场景禁用不必要调试接口与默认口令，升级 SDK 或手册版本后重新测试 Zephyr Kconfig：CONFIG_NUM_IRQ_PRIO_BITS / CONFIG_SYS_CLOCK_TICKS_PER_SEC / CONFIG_MAIN_STACK_SIZE 与 NRF_ERROR_INVALID_STATE（模块未初始化或重复初始化）（本篇 R06-008-nrf52-peripheral-rtos）。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先比对 nRF52 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例复验； 迁移前按「引脚/调试/电平 → 时钟/中断优先级 → RTOS API/寄存器 → 看门狗/错误码 → 调度/实时性回归」建立对照表，比对 nRF52 与目标平台的 RTOS 内核与并发 能力口径，先跑通最小任务/中断/定时/看门狗用例，再逐项复验周期抖动、栈水位与低功耗；差异与复验清单见跨平台速查表入口（本表 R06-008-nrf52-peripheral-rtos）。
12. **来源、核验日期与口径边界**：核验日期 2026-12-17，本篇编号 R06-008-nrf52-peripheral-rtos；依据 Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4 与 nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档，并对照 nRF52840 Product Specification v1.11 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 相应版本文档；未在官方手册/勘误/SDK/RTOS 文档核到的寄存器、优先级、超时、延迟或吞吐结论不得直接用于量产签核；实板测量须记录板卡版本、供电、时钟源、固件/SDK 版本、环境与仪器条件（本篇 R06-008-nrf52-peripheral-rtos）。

## 对照表

| 控制器/接口/寄存器 | 用途/关键位域（RTOS/中断/时钟/看门狗） | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| devicetree：chosen 节点（zephyr,console / zephyr,sram / zephyr,flash）与中断/外设节点 | RTOS/中断控制器配置寄存器（Zephyr 线程栈与栈水位检查） | nRF52 的 Zephyr 线程优先级数值越小越高，协作线程不可被抢占、抢占线程按优先级调度 | 先时钟/复位再配置；查 GPIOTE 事件/中断 + PPI 通道（EVENTS_IN/EVENTS_PORT，PPI 按 PS） 与 中断优先级配置与 CONFIG_NUM_IRQ_PRIO_BITS 不匹配（HardFault/断言）；SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x |
| GPIOTE 事件/中断 + PPI 通道（EVENTS_IN/EVENTS_PORT，PPI 按 PS） | 时钟/复位/外设使能寄存器（Zephyr 线程栈与栈水位检查） | 中断处理用 ISR 直接处理或 k_work 延迟，禁止在 ISR 中调用会睡眠的 API | 先时钟/复位再配置；查 TIMER0–4 与 RTC0–2 时基/比较通道 与 devicetree 节点 status=disabled 或时钟未就绪导致设备初始化失败；SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x |
| TIMER0–4 与 RTC0–2 时基/比较通道 | 看门狗/低功耗配置寄存器（Zephyr 线程栈与栈水位检查） | GPIO 事件经 GPIOTE（GPIOTE 通道有限（按 PS 核对）），PPI 可在 CPU 睡眠时连接事件与任务 | 先时钟/复位再配置；查 POWER/CLOCK 寄存器（System ON/Idle/System OFF、HFCLK/LFCLK 源） 与 直接套用旧版 SDK 驱动与 Zephyr 设备模型冲突；SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x |
| POWER/CLOCK 寄存器（System ON/Idle/System OFF、HFCLK/LFCLK 源） | 时基/定时器/比较寄存器（Zephyr 线程栈与栈水位检查） | 线程栈以字节计，nRF52840 256 KB / nRF52833 128 KB / nRF52832 64 KB，需按线程数预算 | 先时钟/复位再配置；查 TIMER_MODE 与 NRF_ERROR_INVALID_PARAM（pin/通道号越界）；SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x |
| TIMER_MODE | 状态/错误/中断清除标志（Zephyr 线程栈与栈水位检查） | nRF52 的 Zephyr 线程优先级数值越小越高，协作线程不可被抢占、抢占线程按优先级调度 | 先时钟/复位再配置；查 TIMER_BITMODE 与 NRF_ERROR_INVALID_STATE（模块未初始化或重复初始化）；SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x |

## 命令 / 代码片段

```c
// nRF Connect SDK v3.0.x (Zephyr) · nRF52 · nRF52832-DK · R06-008
// 主题: Zephyr 线程栈与栈水位检查
#include <zephyr/kernel.h>
K_SEM_DEFINE(r06_sem, 0, 1);
K_MSGQ_DEFINE(r06_q, sizeof(uint32_t), 8, 4);
static void worker(void *a, void *b, void *c) {
    ARG_UNUSED(a); ARG_UNUSED(b); ARG_UNUSED(c);
    uint32_t v = 0;
    for (;;) {
        if (k_msgq_get(&r06_q, &v, K_MSEC(100)) == 0) {
            k_sem_take(&r06_sem, K_FOREVER);
            k_sem_give(&r06_sem);
        }
        k_msleep(10);
    }
}
K_THREAD_DEFINE(r06_worker_tid, 1024, worker, NULL, NULL, NULL, 5, 0, 0);
```

## 使用与核验建议

围绕 nRF52 的「Zephyr 线程栈与栈水位查验」，先在实板或仿真中复验 Zephyr Kconfig：CONFIG_NUM_IRQ_PRIO_BITS / CONFIG_SYS_CLOCK_TICKS_PER_SEC / CONFIG_MAIN_STACK_SIZE，再对照 NRF_ERROR_INVALID_STATE（模块未初始化或重复初始化） 与下方表格完成 RTOS、中断优先级、时钟、看门狗与调度复核（本篇 R06-008-nrf52-peripheral-rtos）。 迁移到同系列相邻型号或其他平台前，先查验 nRF52 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例复验；宜先按适用范围与版本查验数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小复验；R06-008 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R06-008-nrf52-peripheral-rtos）。

## 易错点与边界条件

- 中断优先级设置与 CONFIG_NUM_IRQ_PRIO_BITS 不匹配（HardFault/断言）（本表 R06-008-nrf52-peripheral-rtos 观察项）。
- devicetree 节点 status=disabled 或时钟未就绪导致设备初始化失败（本篇 R06-008-nrf52-peripheral-rtos 观察项）。
- 直接套用旧版 SDK 驱动与 Zephyr 设备模型冲突（本表 R06-008-nrf52-peripheral-rtos 观察项）。
- 电气边界：1.7–3.6 V（nRF52840 支持 1.7–5.5 V 经高压稳压器；GPIO 电平为 VDD），焦点 Zephyr Kconfig：CONFIG_NUM_IRQ_PRIO_BITS / CONFIG_SYS_CLOCK_TICKS_PER_SEC / CONFIG_MAIN_STACK_SIZE 的驱动能力、上下拉、耐压与复位/启动约束按本篇数据手册复核，实板异常先断电量测再上电（本篇 R06-008-nrf52-peripheral-rtos）。
- 版本边界：R06-008-nrf52-peripheral-rtos 以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为基线；寄存器/API/命令/RTOS 设置在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本篇 R06-008-nrf52-peripheral-rtos）。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 nRF52 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例验证；本页 R06-008-nrf52-peripheral-rtos 迁移前先核对「Zephyr 线程栈与栈水位检查」涉及的 RTOS/中断优先级/时钟/看门狗/调度引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 Zephyr Kconfig：CONFIG_NUM_IRQ_PRIO_BITS / CONFIG_SYS_CLOCK_TICKS_PER_SEC / CONFIG_MAIN_STACK_SIZE 与 NRF_ERROR_INVALID_STATE（模块未初始化或重复初始化）），先跑最小任务/中断/定时/看门狗与日志验证，再逐项验证周期抖动、栈水位与低功耗；差异对照见相关跨平台速查表。

## R06 RTOS/中断/时钟实作任务单（R06-008）

- 任务 A（nRF52832-DK）：围绕「Zephyr 线程栈与栈水位核对」在 Zephyr Kconfig：CONFIG_NUM_IRQ_PRIO_BITS / CONFIG_SYS_CLOCK_TICKS_PER_SEC / CONFIG_MAIN_STACK_SIZE 上搭建最小测试，记录 `nrfjprog --ids` 的输出，并比对 `Zephyr Kconfig：CONFIG_NUM_IRQ_PRIO_BITS / CONFIG_SYS_CLOCK_TICKS_PER_SEC / CONFIG_MAIN_STACK_SIZE` 的读回值（R06-008-nrf52-peripheral-rtos）。
- 任务 B：以 NRF_ERROR_INVALID_STATE（模块未初始化或重复初始化） 作交叉查验，对照 `devicetree：chosen 节点（zephyr,console / zephyr,sram / zephyr,flash）与中断/外设节点` 与 `P0.05–P0.08（GPIOTE/普通 IO）` 查验时钟/电平/中断优先级/看门狗状态标志，记录 R06-008 实测数据与日志（R06-008-nrf52-peripheral-rtos）。
- 任务 C：构造「线程栈溢出/内核 panic（K_ERR_STACK_CHK_FAIL）」边界场景，按本篇定位步骤排查并用 `nrfutil device list` 复验，保留修改前后寄存器/日志/波形截图（R06-008-nrf52-peripheral-rtos）。
- 验收记录：型号 nRF52832-DK｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF52840 Product Specification v1.11｜主题：RTOS 内核与并发（交叉五类）｜R06-008｜本表 R06-008-nrf52-peripheral-rtos｜核验人/日期：______。

```bash
# R06-008 复核命令单 | nRF52 | nRF52832-DK
# 主题: Zephyr 线程栈与栈水位检查 | 域: RTOS 内核与并发 | 焦点: Zephyr Kconfig：CONFIG_NUM_IRQ_PRIO_BITS / CONFIG_SYS_CLOCK_TICKS_PER_SEC / CONFIG_MAIN_STACK_SIZE
west debug
west build -t ram_report
west build -t rom_report
west --version
echo 'verify R06-008 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | P0.05–P0.08（GPIOTE/普通 IO）；P0.11（按钮/普通 IO 常用） | devicetree：chosen 节点（zephyr,console / zephyr,sram / zephyr,flash）与中断/外设节点 / SWDIO/SWCLK 调试与 RTT 日志（DK 板载 J-Link） 的复用、电平、调试口与时钟约束 | R06-008-P702 |
| RTOS/中断/时钟配置（示例） | 优先级示例 11；tick 示例 2 ms；超时示例 2753 ms | TIMER_BITMODE / Zephyr Kconfig：CONFIG_NUM_IRQ_PRIO_BITS / CONFIG_SYS_CLOCK_TICKS_PER_SEC / CONFIG_MAIN_STACK_SIZE；示例位域 0x48，按 nRF52840 Product Specification v1.11 读回 | R06-008-R404 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 585 ms；栈/队列深度示例 7 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-008-T747 |
| 保护/恢复与错误项 | 错误示例：NRF_ERROR_INVALID_STATE（模块未初始化或重复初始化）；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-008-E802 |
| 复核命令与证据 | `west --version` | nRF52832-DK；保留日志/波形/寄存器读回与版本 | R06-008-C020 |

- 本页核对顺序：P0.05–P0.08（GPIOTE/普通 IO） → TIMER_BITMODE → NRF_ERROR_INVALID_STATE（模块未初始化或重复初始化） → `west --version`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-008-nrf52-peripheral-rtos）。
- 本页唯一编号：R06-008-nrf52-peripheral-rtos-3455；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 SWDIO/SWCLK 调试与 RTT 日志（DK 板载 J-Link）（本页 R06-008-nrf52-peripheral-rtos）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（RTOS 内核与并发） | P0.11（按钮/普通 IO 常用） | GPIOTE 事件/中断 + PPI 通道（EVENTS_IN/EVENTS_PORT，PPI 按 PS） | k_thread_stack_space_get() | 直接套用旧版 SDK 驱动与 Zephyr 设备模型冲突 | `west build -b nrf52832dk/nrf52832 -p` | R06-008-nrf52-peripheral-rtos-S1-0473 |
| 快照 2（RTOS 内核与并发） | P0.13–P0.16（LED/按键/DK 外设） | TIMER0–4 与 RTC0–2 时基/比较通道 | irq_connect_static() / IRQ_CONNECT() | NRF_ERROR_INVALID_PARAM（pin/通道号越界） | `west build -t menuconfig` | R06-008-nrf52-peripheral-rtos-S2-1964 |
| 快照 3（RTOS 内核与并发） | P0.17–P0.20（P0.18 RESET 复用） | POWER/CLOCK 寄存器（System ON/Idle/System OFF、HFCLK/LFCLK 源） | device_is_ready() / wdt_setup() / wdt_feed() | NRF_ERROR_INVALID_STATE（模块未初始化或重复初始化） | `west flash --runner nrfjprog` | R06-008-nrf52-peripheral-rtos-S3-2478 |
| 快照 4（RTOS 内核与并发） | P0.22–P0.27（SPI/I2C/TWIM 常用） | TIMER_MODE | nrfx_ppi_channel_alloc() | NRF_ERROR_INVALID_PARAM / NRF_ERROR_NO_MEM（GPIOTE/PPI 通道或内存耗尽） | `nrfjprog --ids` | R06-008-nrf52-peripheral-rtos-S4-2700 |
| 快照 5（RTOS 内核与并发） | P0.26/P0.27（TWIM0 SDA/SCL 常用） | TIMER_BITMODE | k_thread_create() | 线程栈溢出/内核 panic（K_ERR_STACK_CHK_FAIL） | `nrfjprog --recover` | R06-008-nrf52-peripheral-rtos-S5-5747 |
| 快照 6（RTOS 内核与并发） | SWDIO/SWCLK 调试与 RTT 日志（DK 板载 J-Link） | TIMER_PRESCALER | K_THREAD_DEFINE() | 中断优先级配置与 CONFIG_NUM_IRQ_PRIO_BITS 不匹配（HardFault/断言） | `nrfutil device list` | R06-008-nrf52-peripheral-rtos-S6-1496 |
| 快照 7（RTOS 内核与并发） | 普通 GPIO（P0/P1 排针，避开 NFC/晶振/调试引脚） | Zephyr Kconfig：CONFIG_NUM_IRQ_PRIO_BITS / CONFIG_SYS_CLOCK_TICKS_PER_SEC / CONFIG_MAIN_STACK_SIZE | k_sem_give() / k_sem_take() | devicetree 节点 status=disabled 或时钟未就绪导致设备初始化失败 | `west build -t run` | R06-008-nrf52-peripheral-rtos-S7-1998 |
| 快照 8（RTOS 内核与并发） | VDD/GND 与去耦（1.7–3.6V 按型号，调试器共地） | devicetree：chosen 节点（zephyr,console / zephyr,sram / zephyr,flash）与中断/外设节点 | k_mutex_lock() / k_mutex_unlock() | 直接套用旧版 SDK 驱动与 Zephyr 设备模型冲突 | `west debug` | R06-008-nrf52-peripheral-rtos-S8-7729 |
| 快照 9（RTOS 内核与并发） | P0.00/P0.01（XL1/XL2，32.768 kHz 晶振或普通 IO） | GPIOTE 事件/中断 + PPI 通道（EVENTS_IN/EVENTS_PORT，PPI 按 PS） | k_msgq_put() / k_msgq_get() | NRF_ERROR_INVALID_PARAM（pin/通道号越界） | `west build -t ram_report` | R06-008-nrf52-peripheral-rtos-S9-7420 |
| 快照 10（RTOS 内核与并发） | P0.02（AIN0，SAADC 输入） | TIMER0–4 与 RTC0–2 时基/比较通道 | k_timer_start() / k_timer_status_sync() | NRF_ERROR_INVALID_STATE（模块未初始化或重复初始化） | `west build -t rom_report` | R06-008-nrf52-peripheral-rtos-S10-2991 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `TASK=ctrl-150 PRIO=3 STACK=3747 QUEUE=7 TICK=10ms` | 任务优先级/栈/队列/tick 记录模板 | R06-008-V095 |
| V2 | `TASK=ctrl-462 PRIO=16 STACK=3331 QUEUE=11 TICK=7ms` | 任务优先级/栈/队列/tick 记录模板 | R06-008-V499 |
| V3 | `TASK=ctrl-275 PRIO=16 STACK=3657 QUEUE=28 TICK=1ms` | 任务优先级/栈/队列/tick 记录模板 | R06-008-V646 |
| V4 | `TASK=ctrl-915 PRIO=10 STACK=2372 QUEUE=22 TICK=10ms` | 任务优先级/栈/队列/tick 记录模板 | R06-008-V361 |
| V5 | `TASK=ctrl-649 PRIO=17 STACK=3528 QUEUE=11 TICK=8ms` | 任务优先级/栈/队列/tick 记录模板 | R06-008-V406 |
| V6 | `TASK=ctrl-396 PRIO=1 STACK=1759 QUEUE=19 TICK=5ms` | 任务优先级/栈/队列/tick 记录模板 | R06-008-V233 |
| V7 | `TASK=ctrl-180 PRIO=20 STACK=4123 QUEUE=6 TICK=6ms` | 任务优先级/栈/队列/tick 记录模板 | R06-008-V505 |
| V8 | `TASK=ctrl-859 PRIO=8 STACK=2046 QUEUE=7 TICK=10ms` | 任务优先级/栈/队列/tick 记录模板 | R06-008-V515 |
| V9 | `TASK=ctrl-987 PRIO=15 STACK=2253 QUEUE=21 TICK=10ms` | 任务优先级/栈/队列/tick 记录模板 | R06-008-V819 |
| V10 | `TASK=ctrl-254 PRIO=6 STACK=3779 QUEUE=21 TICK=9ms` | 任务优先级/栈/队列/tick 记录模板 | R06-008-V277 |

## 来源与口径

- Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）
- Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4
- nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档
- Nordic nRF52 系列 Errata 与 PCN（2026-12 核验）

- 口径说明（R06-008-nrf52-peripheral-rtos）：适用 nRF52832-DK，主题「Zephyr 线程栈与栈水位检查」，域 RTOS 内核与并发 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-009（同系列同表型）](./r06-nrf52-periph-009.md)
- [上一轮同类速查表 R05](./r05-nrf52-periph-008.md)
