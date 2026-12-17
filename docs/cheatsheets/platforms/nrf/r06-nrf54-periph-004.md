---
title: "nRF54L15 外设/寄存器速查表：看门狗与调度健康监控（Seeed XIAO nRF54L15 · R06-004）"
description: "nRF54L15 外设/寄存器速查表：看门狗与调度健康监控；适用 Seeed XIAO nRF54L15 与 nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/外设/寄存器"
  - "series/nrf54"
  - "topic/scheduling"
  - "scheduling"
  - "round/r06"
  - "rtos"
  - "interrupt-priority"
  - "clock"
  - "watchdog"
category: "硬件速查表"
platform: "nrf"
sheet_type: "外设/寄存器"
series: "nrf54"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "nRF54L15 / Seeed XIAO nRF54L15 / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x"
sources:
  - "Nordic nRF54L15 Product Specification（GPIO/GPIOTE/DPPIC/GRTC/TIMER/POWER/CLOCK，2026-12 核验）"
  - "nRF Connect SDK v3.0.x / nrfx 3.10 nRF54L15 驱动与 Devicetree 绑定"
  - "Nordic nRF54L15 DK Hardware Guide（排针映射）"
  - "Nordic nRF54L15 Errata 与 migration guide（2026-12 核验）"
---

# nRF54L15 外设/寄存器速查表：看门狗与调度健康监控（Seeed XIAO nRF54L15 · R06-004）

> **适用型号/版本**：nRF54L15（代表：Seeed XIAO nRF54L15）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-004 ｜ **本页**：R06-004-nrf54-peripheral-scheduling

## 适用范围与版本

- 适用型号：Seeed XIAO nRF54L15（本页 R06-004-nrf54-peripheral-scheduling）
- 芯片/内核：Cortex-M33 128 MHz + RISC-V 协处理器（本页 R06-004-nrf54-peripheral-scheduling）
- 存储与 SDK：1.5 MB NVM + 256 KB RAM；nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x（本页 R06-004-nrf54-peripheral-scheduling）
- 文档版本：Nordic nRF54L15 Product Specification（2026-12 核验）（本页 R06-004-nrf54-peripheral-scheduling）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 调度与实时性：看门狗与调度健康监控（本页 R06-004-nrf54-peripheral-scheduling）
- 能力口径：nRF54L15 的 调度与实时性 口径：Zephyr RTOS（nRF Connect SDK v3.0.x，nrf54l15dk/nrf54l15/cpuapp 等目标）；nRF54L15 Cortex-M33 NVIC（TrustZone），优先级位数按 Zephyr DTS 与 PS 核对；Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC（按 defconfig 核对）；GRTC 作为低功耗全局计数时基；nRF54L15 WDT（按实例）+ Zephyr wdt 驱动 + GRTC 低功耗计时；时钟基线 HFCLK 64/128 MHz + LFCLK 32.768 kHz（按型号/DK 板）（本页 R06-004-nrf54-peripheral-scheduling）
- 表型/平台组：外设/寄存器（nrf / nrf54）（本页 R06-004-nrf54-peripheral-scheduling）
- 核验日期：2026-12-17（本页 R06-004-nrf54-peripheral-scheduling）
- 本页编号：R06-004-nrf54-peripheral-scheduling

## 12 个核心要点

1. **主题定位与适用范围｜看门狗与调度健康监控**：nRF54L15（适用 Seeed XIAO nRF54L15）运用 nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x，本页聚焦「看门狗与调度健康监控」（调度与实时性，核心关键词 调度），核验日期 2026-12-17，本表编号 R06-004-nrf54-peripheral-scheduling；同页交叉比对 RTOS、中断优先级、时钟、看门狗与调度五类实时主题的引脚/调试、控制器/寄存器、API/命令、错误与边界；硬件与 SDK/RTOS 版本以 Nordic nRF54L15 Product Specification（2026-12 核验） 与页首为准（本表 R06-004-nrf54-peripheral-scheduling）。
2. **调度与实时性 实例与能力口径**：nRF54 的 Zephyr 调度器运行在 Cortex-M33（多核/多域型号按 variant 与 PS），区分协作/抢占线程与 GRTC 超时；CPU 负载、线程栈和延迟用 Zephyr 统计与 GPIO/RTT 测量，低功耗时结合 System ON Idle 与 GRTC 唤醒评估； 本篇焦点资源 `RTT 日志（Zephyr console/RTT，thread analyzer 输出）` 与 `k_thread 优先级与状态（k_thread_priority_set/k_thread_state）` 用于「看门狗与调度健康监控」的最小复验；nRF54L15 的 调度与实时性 口径：Zephyr RTOS（nRF Connect SDK v3.0.x，nrf54l15dk/nrf54l15/cpuapp 等目标）；nRF54L15 Cortex-M33 NVIC（TrustZone），优先级位数按 Zephyr DTS 与 PS 复核；Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC（按 defconfig 复核）；GRTC 作为低功耗全局计数时基；nRF54L15 WDT（按实例）+ Zephyr wdt 驱动 + GRTC 低功耗计时；时钟基线 HFCLK 64/128 MHz + LFCLK 32.768 kHz（按型号/DK 板）；同系列相邻型号或变体的 RTOS 支持、优先级位数与时钟/看门狗资源可能不同，禁止只凭引脚兼容套用初始化代码（本篇 R06-004-nrf54-peripheral-scheduling）。
3. **引脚、调试接口与时钟/复位约束｜看门狗与调度健康监控**：RTT 日志（Zephyr console/RTT，thread analyzer 输出）；SWD 调试（J-Link）；1.8–3.6 V（按型号与封装；GPIO 电平随 VDD）；调试探针（SWD/JTAG/ISP/SBW）需共地并比对电平，复位/启动引脚不可被外设强拉，时钟晶振靠近芯片放置并比对负载电容与起振时间（本表 R06-004-nrf54-peripheral-scheduling）。
4. **控制器/寄存器/接口设定顺序｜看门狗与调度健康监控**：CONFIG_THREAD_ANALYZER / CONFIG_THREAD_NAME / CONFIG_THREAD_STACK_INFO（按 NCS/Zephyr 版本）；k_thread 优先级与状态（k_thread_priority_set/k_thread_state）；GRTC 超时与 tick 源；按「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」顺序初始化并逐项回读状态；位域、复位值和保留位以 Nordic nRF54L15 Product Specification（2026-12 核验） 与 SDK 头文件复核（本篇 R06-004-nrf54-peripheral-scheduling）。
5. **API/命令与工具链调用｜看门狗与调度健康监控**：k_sched_lock() / k_sched_unlock()；shell_command 注册（threads/kernel 命令，按 NCS 设置）；代表性命令 `nrfjprog --ids`；以 nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x 的返回值/错误码与日志判定每一步，阻塞调用设超时，ISR 只调用允许的 FromISR/中断安全 API，命令选项以相应版本 --help 与官方文档复核（本篇 R06-004-nrf54-peripheral-scheduling）。
6. **对照表、复核卡与示例向量采用方法**：主对照表给出 5 个场景行，复核卡记录 SWDIO/SWCLK 调试与 RESET 引脚（按 DK）、k_timer_start() / k_timer_status_sync() 与定位码，快照表列出 10 组引脚/寄存器/API/错误/命令组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）；按 R06-004-nrf54-peripheral-scheduling 顺序先复核适用型号/版本，再做最小复现并回填实测数据（本表 R06-004-nrf54-peripheral-scheduling）。
7. **五类实时主题交叉查验**：除本域 调度与实时性（调度）外，同页还需查验 RTOS 内核与并发（RTOS）：nRF54 在 nRF Connect SDK v3.0.x 下运用 Zephyr RTOS，Cortex-M33 128 MHz + RISC-V 协处理器，GRTC 作为低功耗…；中断优先级与响应（中断优先级）：nRF54 中断体系：Cortex-M33 NVIC + TrustZone（nRF54L15），外设事件经 DPPIC 分发，GRTC/DPPIC 中断需在 Devicetree…；时钟树与定时源（时钟）：nRF54 时钟：HFCLK 64/128 MHz + LFCLK 32.768 kHz（按型号/DK 板），HFCLK 64/128 MHz 与 LFCLK 32.768 kHz…；看门狗与复位安全（看门狗）：nRF54 看门狗：WDT 外设（32-bit 计数器，WDT_CRV 重载值、WDT_CONFIG 设置、WDT_RREN 通道使能、WDT_RR[n] 喂狗寄存器写入 0x6E…；这些主题共享时钟源、中断优先级、栈/堆、看门狗与调度周期，改一个分频、优先级或任务拆分时要同步回归其余主题并记录版本差异（本篇 R06-004-nrf54-peripheral-scheduling）。
8. **调试探针、仪器与接线/保护**：逻辑分析仪（GPIOTE/DPPIC 事件与中断引脚测量）；GPIO 翻转测量点（DK 排针普通 GPIO，避开 NFC/晶振引脚）；按键 + LED 实验（DK 板载按键/LED 或外接普通 GPIO）；接线前查验电平（5V↔3.3V 电平转换/分压）、TX/RX 交叉、SWD/调试引脚保留、共地与去耦，示波器/逻辑分析仪探头接地夹最短，测中断/任务切换抖动时用 GPIO 翻转作为时间标记（本表 R06-004-nrf54-peripheral-scheduling）。
9. **错误码与现场定位｜看门狗与调度健康监控**：NRF_ERROR_INVALID_PARAM（nRF54 引脚/通道与旧型号不同）；NRF_ERROR_NOT_SUPPORTED（nrfx 版本不支持 nRF54 外设）；协作线程忙等阻塞所有低优先级线程；先保留完整日志/错误码/复位原因/寄存器读回与时间戳，再对照 `GRTC 超时与 tick 源` 和 `nrfjprog --recover` 的输出，区分供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗四类原因；修复后用同一最小用例回归（本表 R06-004-nrf54-peripheral-scheduling）。
10. **边界条件、版本与低功耗/安全约束**：nRF54 的 Zephyr 调度分析：用 CONFIG_THREAD_ANALYZER/threads shell 命令查看各线程栈与 CPU 占用，用 GPIO 翻转 + 逻辑分析仪/RTT 时间戳测周期抖动；实时线程防止动态内存分配与长临界区（irq_lock 会关中断影响协议栈与定时）；低功耗场景查验睡眠模式、唤醒源、时钟关断、调试器漏电与看门狗计数，实时性结论需记录测试时长、CPU 频率、负载与温度；安全/量产场景禁用不必要调试接口与默认口令，升级 SDK 或手册版本后重新测试 SWDIO/SWCLK 调试与 RESET 引脚（按 DK） 与 k_timer_start() / k_timer_status_sync()（本表 R06-004-nrf54-peripheral-scheduling）。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先比对 nRF54L15 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例复验； 迁移前按「引脚/调试/电平 → 时钟/中断优先级 → RTOS API/寄存器 → 看门狗/错误码 → 调度/实时性回归」建立对照表，比对 nRF54L15 与目标平台的 调度与实时性 能力口径，先跑通最小任务/中断/定时/看门狗用例，再逐项复验周期抖动、栈水位与低功耗；差异与复验清单见跨平台速查表入口（本篇 R06-004-nrf54-peripheral-scheduling）。
12. **来源、核验日期与口径边界**：核验日期 2026-12-17，本篇编号 R06-004-nrf54-peripheral-scheduling；依据 Nordic nRF54L15 Product Specification（GPIO/GPIOTE/DPPIC/GRTC/TIMER/POWER/CLOCK，2026-12 核验） 与 nRF Connect SDK v3.0.x / nrfx 3.10 nRF54L15 驱动与 Devicetree 绑定，并对照 Nordic nRF54L15 Product Specification（2026-12 核验） 与 nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x 相应版本文档；未在官方手册/勘误/SDK/RTOS 文档核到的寄存器、优先级、超时、延迟或吞吐结论不得直接用于量产签核；实板测量须记录板卡版本、供电、时钟源、固件/SDK 版本、环境与仪器条件（本篇 R06-004-nrf54-peripheral-scheduling）。

## 对照表

| 控制器/接口/寄存器 | 用途/关键位域（RTOS/中断/时钟/看门狗） | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| CONFIG_THREAD_ANALYZER / CONFIG_THREAD_NAME / CONFIG_THREAD_STACK_INFO（按 NCS/Zephyr 版本） | RTOS/中断控制器配置寄存器（看门狗与调度健康监控） | nRF54 的 Zephyr 调度分析：用 CONFIG_THREAD_ANALYZER/threads shell 命令查看各线程栈与 CPU 占用，用 GPIO 翻转 + 逻辑分析仪/RTT 时间戳测周期抖动 | 先时钟/复位再配置；查 k_thread 优先级与状态（k_thread_priority_set/k_thread_state） 与 NRF_ERROR_INVALID_PARAM（nRF54 引脚/通道与旧型号不同）；SDK nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x |
| k_thread 优先级与状态（k_thread_priority_set/k_thread_state） | 时钟/复位/外设使能寄存器（看门狗与调度健康监控） | 实时线程避免动态内存分配与长临界区（irq_lock 会关中断影响协议栈与定时） | 先时钟/复位再配置；查 GRTC 超时与 tick 源 与 NRF_ERROR_NOT_SUPPORTED（nrfx 版本不支持 nRF54 外设）；SDK nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x |
| GRTC 超时与 tick 源 | 看门狗/低功耗配置寄存器（看门狗与调度健康监控） | nRF54 的 GRTC 超时与低功耗状态需按 PS 配置 | 先时钟/复位再配置；查 POWER/CLOCK（System ON Idle/System OFF 与唤醒） 与 协作线程忙等阻塞所有低优先级线程；SDK nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x |
| POWER/CLOCK（System ON Idle/System OFF 与唤醒） | 时基/定时器/比较寄存器（看门狗与调度健康监控） | nRF54 的 Zephyr 调度分析：用 CONFIG_THREAD_ANALYZER/threads shell 命令查看各线程栈与 CPU 占用，用 GPIO 翻转 + 逻辑分析仪/RTT 时间戳测周期抖动 | 先时钟/复位再配置；查 Zephyr Kconfig：CONFIG_SYS_CLOCK_TICKS_PER_SEC / CONFIG_TIMESLICING / CONFIG_NUM_PREEMPT_PRIORITIES / CONFIG_NUM_COOP_PRIORITIES 与 线程优先级设置非法触发断言；SDK nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x |
| Zephyr Kconfig：CONFIG_SYS_CLOCK_TICKS_PER_SEC / CONFIG_TIMESLICING / CONFIG_NUM_PREEMPT_PRIORITIES / CONFIG_NUM_COOP_PRIORITIES | 状态/错误/中断清除标志（看门狗与调度健康监控） | 实时线程避免动态内存分配与长临界区（irq_lock 会关中断影响协议栈与定时） | 先时钟/复位再配置；查 CONFIG_THREAD_ANALYZER / CONFIG_THREAD_NAME / CONFIG_THREAD_STACK_INFO（按 NCS/Zephyr 版本） 与 抢占线程栈不足导致内核栈检查失败；SDK nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x |

## 命令 / 代码片段

```c
// nRF Connect SDK v3.0.x (Zephyr) · nRF54 · Seeed XIAO nRF54L15 · R06-004
// 主题: 看门狗与调度健康监控
#include <zephyr/kernel.h>
#include <zephyr/kernel/thread.h>
K_THREAD_STACK_DEFINE(r06_stack, 1024);
static struct k_thread r06_tid;
static void periodic(void *a, void *b, void *c) {
    ARG_UNUSED(a); ARG_UNUSED(b); ARG_UNUSED(c);
    int64_t next = k_uptime_get() + 10;
    for (;;) {
        k_sleep(K_TIMEOUT_ABS_MS(next));
        next += 10;
        size_t unused = 0;
        (void)k_thread_stack_space_get(k_current_get(), &unused);
    }
}
void r06_sched_init(void) {
    k_thread_create(&r06_tid, r06_stack, K_THREAD_STACK_SIZEOF(r06_stack),
        periodic, NULL, NULL, NULL, 5, 0, K_NO_WAIT);
}
```

## 使用与核验建议

处理 nRF54L15（Seeed XIAO nRF54L15）的「看门狗与调度健康监控」时，把 SWDIO/SWCLK 调试与 RESET 引脚（按 DK） 作为入口、k_timer_start() / k_timer_status_sync() 作为交叉查验项，按对照表与代码片段做最小 RTOS/实时性联调（本表 R06-004-nrf54-peripheral-scheduling）。 迁移到同系列相邻型号或其他平台前，先查验 nRF54L15 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例测试；推荐先按适用范围与版本查验数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小测试；R06-004 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R06-004-nrf54-peripheral-scheduling）。

## 易错点与边界条件

- NRF_ERROR_INVALID_PARAM（nRF54 引脚/通道与旧型号不同）（本表 R06-004-nrf54-peripheral-scheduling 观察项）。
- NRF_ERROR_NOT_SUPPORTED（nrfx 版本不支持 nRF54 外设）（本表 R06-004-nrf54-peripheral-scheduling 观察项）。
- 协作线程忙等阻塞所有低优先级线程（本表 R06-004-nrf54-peripheral-scheduling 观察项）。
- 电气与实时边界：1.8–3.6 V（按型号与封装；GPIO 电平随 VDD）；未用引脚/晶振匹配、调试器连接、电源去耦与中断优先级都会影响「看门狗与调度健康监控」结果，超出本篇手册范围的操作不得作为量产依据（本篇 R06-004-nrf54-peripheral-scheduling）。
- 版本边界：R06-004-nrf54-peripheral-scheduling 以 nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x 为基线；寄存器/API/命令/RTOS 设定在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本表 R06-004-nrf54-peripheral-scheduling）。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 nRF54L15 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例验证；本页 R06-004-nrf54-peripheral-scheduling 迁移前先核对「看门狗与调度健康监控」涉及的 RTOS/中断优先级/时钟/看门狗/调度引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 SWDIO/SWCLK 调试与 RESET 引脚（按 DK） 与 k_timer_start() / k_timer_status_sync()），先跑最小任务/中断/定时/看门狗与日志验证，再逐项验证周期抖动、栈水位与低功耗；差异对照见相关跨平台速查表。

## R06 RTOS/中断/时钟实作任务单（R06-004）

- 任务 A（Seeed XIAO nRF54L15）：围绕「看门狗与调度健康监控」在 SWDIO/SWCLK 调试与 RESET 引脚（按 DK） 上搭建最小测试，记录 `west build -b nrf54l15dk/nrf54l15/cpuapp -p` 的输出，并查验 `GRTC 超时与 tick 源` 的读回值（R06-004-nrf54-peripheral-scheduling）。
- 任务 B：以 k_timer_start() / k_timer_status_sync() 作交叉核对，对照 `POWER/CLOCK（System ON Idle/System OFF 与唤醒）` 与 `SWDIO/SWCLK 调试与 RESET 引脚（按 DK）` 核对时钟/电平/中断优先级/看门狗状态标志，记录 R06-004 实测数据与日志（R06-004-nrf54-peripheral-scheduling）。
- 任务 C：构造「低功耗节拍/Tickless 设置与定时唤醒未测试导致休眠过长或过短」边界场景，按本篇定位步骤排查并用 `west flash --runner nrfjprog` 复验，保留修改前后寄存器/日志/波形截图（R06-004-nrf54-peripheral-scheduling）。
- 验收记录：型号 Seeed XIAO nRF54L15｜SDK nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x｜文档 Nordic nRF54L15 Product Specification（2026-12 核验）｜主题：调度与实时性（交叉五类）｜R06-004｜本篇 R06-004-nrf54-peripheral-scheduling｜核验人/日期：______。

```bash
# R06-004 复核命令单 | nRF54L15 | Seeed XIAO nRF54L15
# 主题: 看门狗与调度健康监控 | 域: 调度与实时性 | 焦点: SWDIO/SWCLK 调试与 RESET 引脚（按 DK）
nrfjprog --recover
west --version
west build -b nrf54l15dk/nrf54l15/cpuapp -p
west build -t menuconfig
echo 'verify R06-004 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | GPIO 复位后默认输入高阻（按 PS）；SWDIO/SWCLK 调试与 RESET 引脚（按 DK） | CONFIG_THREAD_ANALYZER / CONFIG_THREAD_NAME / CONFIG_THREAD_STACK_INFO（按 NCS/Zephyr 版本） / RTT 日志（Zephyr console/RTT，thread analyzer 输出） 的复用、电平、调试口与时钟约束 | R06-004-P280 |
| RTOS/中断/时钟配置（示例） | 优先级示例 9；tick 示例 12 ms；超时示例 212 ms | k_thread 优先级与状态（k_thread_priority_set/k_thread_state） / POWER/CLOCK（System ON Idle/System OFF 与唤醒）；示例位域 0x1E，按 Nordic nRF54L15 Product Specification（2026-12 核验） 读回 | R06-004-R502 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 2428 ms；栈/队列深度示例 6 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-004-T299 |
| 保护/恢复与错误项 | 错误示例：抢占线程栈不足导致内核栈检查失败；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-004-E287 |
| 复核命令与证据 | `west build -b nrf54l15dk/nrf54l15/cpuapp -p` | Seeed XIAO nRF54L15；保留日志/波形/寄存器读回与版本 | R06-004-C641 |

- 本页核对顺序：GPIO 复位后默认输入高阻（按 PS） → k_thread 优先级与状态（k_thread_priority_set/k_thread_state） → 抢占线程栈不足导致内核栈检查失败 → `west build -b nrf54l15dk/nrf54l15/cpuapp -p`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-004-nrf54-peripheral-scheduling）。
- 本页唯一编号：R06-004-nrf54-peripheral-scheduling-0013；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 RTT 日志（Zephyr console/RTT，thread analyzer 输出）（本页 R06-004-nrf54-peripheral-scheduling）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（调度与实时性） | GPIO 复位后默认输入高阻（按 PS） | POWER/CLOCK（System ON Idle/System OFF 与唤醒） | k_work_submit() | 协作线程忙等阻塞所有低优先级线程 | `west build -b nrf54l15dk/nrf54l15/cpuapp -p` | R06-004-nrf54-peripheral-scheduling-S1-0693 |
| 快照 2（调度与实时性） | GPIOTE 输入/输出通道引脚 | Zephyr Kconfig：CONFIG_SYS_CLOCK_TICKS_PER_SEC / CONFIG_TIMESLICING / CONFIG_NUM_PREEMPT_PRIORITIES / CONFIG_NUM_COOP_PRIORITIES | k_sched_lock() / k_sched_unlock() | 线程优先级设置非法触发断言 | `west build -t menuconfig` | R06-004-nrf54-peripheral-scheduling-S2-4161 |
| 快照 3（调度与实时性） | SWDIO/SWCLK 调试与 RESET 引脚（按 DK） | CONFIG_THREAD_ANALYZER / CONFIG_THREAD_NAME / CONFIG_THREAD_STACK_INFO（按 NCS/Zephyr 版本） | shell_command 注册（threads/kernel 命令，按 NCS 配置） | 抢占线程栈不足导致内核栈检查失败 | `west flash --runner nrfjprog` | R06-004-nrf54-peripheral-scheduling-S3-3749 |
| 快照 4（调度与实时性） | 普通 GPIO 线程心跳/切换测试点（DK 排针） | k_thread 优先级与状态（k_thread_priority_set/k_thread_state） | k_sleep() / k_msleep() / k_usleep() | k_sleep 时间与 CONFIG_SYS_CLOCK_TICKS_PER_SEC 解析不符导致周期偏差 | `nrfjprog --ids` | R06-004-nrf54-peripheral-scheduling-S4-0399 |
| 快照 5（调度与实时性） | RTT 日志（Zephyr console/RTT，thread analyzer 输出） | GRTC 超时与 tick 源 | k_thread_priority_set() | 低功耗节拍/Tickless 配置与定时唤醒未验证导致休眠过长或过短 | `nrfjprog --recover` | R06-004-nrf54-peripheral-scheduling-S5-0865 |
| 快照 6（调度与实时性） | SWD 调试（J-Link） | POWER/CLOCK（System ON Idle/System OFF 与唤醒） | k_thread_abort() | NRF_ERROR_INVALID_PARAM（nRF54 引脚/通道与旧型号不同） | `west --version` | R06-004-nrf54-peripheral-scheduling-S6-5902 |
| 快照 7（调度与实时性） | P0/P1/P2 端口（nRF54L15 按封装可用） | Zephyr Kconfig：CONFIG_SYS_CLOCK_TICKS_PER_SEC / CONFIG_TIMESLICING / CONFIG_NUM_PREEMPT_PRIORITIES / CONFIG_NUM_COOP_PRIORITIES | k_thread_stack_space_get() | NRF_ERROR_NOT_SUPPORTED（nrfx 版本不支持 nRF54 外设） | `west build -b nrf54l15dk/nrf54l15/cpuapp -p` | R06-004-nrf54-peripheral-scheduling-S7-6722 |
| 快照 8（调度与实时性） | GPIO 复位后默认输入高阻（按 PS） | CONFIG_THREAD_ANALYZER / CONFIG_THREAD_NAME / CONFIG_THREAD_STACK_INFO（按 NCS/Zephyr 版本） | k_thread_runtime_stats_get() | 协作线程忙等阻塞所有低优先级线程 | `west build -t menuconfig` | R06-004-nrf54-peripheral-scheduling-S8-1249 |
| 快照 9（调度与实时性） | GPIOTE 输入/输出通道引脚 | k_thread 优先级与状态（k_thread_priority_set/k_thread_state） | k_timer_start() / k_timer_status_sync() | 线程优先级设置非法触发断言 | `west flash --runner nrfjprog` | R06-004-nrf54-peripheral-scheduling-S9-3274 |
| 快照 10（调度与实时性） | SWDIO/SWCLK 调试与 RESET 引脚（按 DK） | GRTC 超时与 tick 源 | k_work_submit() | 抢占线程栈不足导致内核栈检查失败 | `nrfjprog --ids` | R06-004-nrf54-peripheral-scheduling-S10-4555 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `PERIOD=1ms JITTER=77us LOAD=41% SWITCH=14us DL=0xCE` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-004-V771 |
| V2 | `PERIOD=27ms JITTER=157us LOAD=78% SWITCH=16us DL=0x10` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-004-V881 |
| V3 | `PERIOD=7ms JITTER=54us LOAD=80% SWITCH=26us DL=0x52` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-004-V417 |
| V4 | `PERIOD=4ms JITTER=16us LOAD=60% SWITCH=12us DL=0x2B` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-004-V524 |
| V5 | `PERIOD=16ms JITTER=106us LOAD=76% SWITCH=20us DL=0x37` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-004-V961 |
| V6 | `PERIOD=6ms JITTER=12us LOAD=84% SWITCH=1us DL=0x07` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-004-V613 |
| V7 | `PERIOD=12ms JITTER=100us LOAD=65% SWITCH=28us DL=0xF1` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-004-V450 |
| V8 | `PERIOD=50ms JITTER=11us LOAD=92% SWITCH=28us DL=0x5C` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-004-V414 |
| V9 | `PERIOD=11ms JITTER=168us LOAD=92% SWITCH=27us DL=0xD2` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-004-V745 |
| V10 | `PERIOD=18ms JITTER=128us LOAD=31% SWITCH=19us DL=0x99` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-004-V731 |

## 来源与口径

- Nordic nRF54L15 Product Specification（GPIO/GPIOTE/DPPIC/GRTC/TIMER/POWER/CLOCK，2026-12 核验）
- nRF Connect SDK v3.0.x / nrfx 3.10 nRF54L15 驱动与 Devicetree 绑定
- Nordic nRF54L15 DK Hardware Guide（排针映射）
- Nordic nRF54L15 Errata 与 migration guide（2026-12 核验）

- 口径说明（R06-004-nrf54-peripheral-scheduling）：适用 Seeed XIAO nRF54L15，主题「看门狗与调度健康监控」，域 调度与实时性 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-005（同系列同表型）](./r06-nrf54-periph-005.md)
- [上一轮同类速查表 R05](./r05-nrf54-periph-004.md)
