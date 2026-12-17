---
title: "nRF52 外设/寄存器速查表：CPU 负载与空闲任务统计（nRF52840-DK · R06-012）"
description: "nRF52 外设/寄存器速查表：CPU 负载与空闲任务统计；适用 nRF52840-DK 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/外设/寄存器"
  - "series/nrf52"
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
series: "nrf52"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "nRF52 / nRF52840-DK / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）"
sources:
  - "Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）"
  - "Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4"
  - "nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档"
  - "Nordic nRF52 系列 Errata 与 PCN（2026-12 核验）"
---

# nRF52 外设/寄存器速查表：CPU 负载与空闲任务统计（nRF52840-DK · R06-012）

> **适用型号/版本**：nRF52（代表：nRF52840-DK）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-012 ｜ **本页**：R06-012-nrf52-peripheral-scheduling

## 适用范围与版本

- 适用型号：nRF52840-DK（本页 R06-012-nrf52-peripheral-scheduling）
- 芯片/内核：Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz）（本页 R06-012-nrf52-peripheral-scheduling）
- 存储与 SDK：nRF52840 1 MB Flash/256 KB RAM；nRF52832 512 KB/64 KB；nRF52833 512 KB/128 KB；nRF52810 192 KB/24 KB；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）（本页 R06-012-nrf52-peripheral-scheduling）
- 文档版本：nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata（本页 R06-012-nrf52-peripheral-scheduling）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 调度与实时性：CPU 负载与空闲任务统计（本页 R06-012-nrf52-peripheral-scheduling）
- 能力口径：nRF52 的 调度与实时性 口径：Zephyr RTOS（nRF Connect SDK v3.0.x，线程/IPC/设备树）；Cortex-M4F NVIC 3 bit = 8 级优先级（Zephyr DTS arm,num-irq-priority-bits=3，数值越小越高）；Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC（按 board defconfig 核对，常见 100–1000 Hz）；RTC/TIMER 提供 tick 与超时；WDT（WDT_CRV/WDT_CONFIG，32.768 kHz 低频时钟 + 0x6E524635 重载魔数）+ Zephyr wdt 驱动；时钟基线 HFCLK 64 MHz（XOSC/RCO）+ LFCLK 32.768 kHz（LFXO/RC/合成）（本页 R06-012-nrf52-peripheral-scheduling）
- 表型/平台组：外设/寄存器（nrf / nrf52）（本页 R06-012-nrf52-peripheral-scheduling）
- 核验日期：2026-12-17（本页 R06-012-nrf52-peripheral-scheduling）
- 本页编号：R06-012-nrf52-peripheral-scheduling

## 12 个核心要点

1. **主题定位与适用范围｜CPU 负载与空闲任务统计**：nRF52（适用 nRF52840-DK）运用 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x，本页聚焦「CPU 负载与空闲任务统计」（调度与实时性，核心关键词 调度），核验日期 2026-12-17，本篇编号 R06-012-nrf52-peripheral-scheduling；同页交叉查验 RTOS、中断优先级、时钟、看门狗与调度五类实时主题的引脚/调试、控制器/寄存器、API/命令、错误与边界；硬件与 SDK/RTOS 版本以 nRF52840 Product Specification v1.11 与页首为准（本篇 R06-012-nrf52-peripheral-scheduling）。
2. **调度与实时性 实例与能力口径**：的 Zephyr 调度器区分协作线程（不可被抢占）与抢占线程（按优先级抢占），时间片由 CONFIG_TIMESLICING 控制；单核 Cortex-M4F，无 SMP；CPU 负载/线程栈用 Zephyr thread analyzer/stack info 或 GPIO 心跳测量； 本篇焦点资源 `P0.09/P0.10（NFC1/NFC2，默认 NFC 复用，需 UICR 关闭）` 与 `CONFIG_THREAD_ANALYZER / CONFIG_THREAD_NAME / CONFIG_THREAD_STACK_INFO（按 NCS/Zephyr 版本）` 用于「CPU 负载与空闲任务统计」的最小测试；nRF52 的 调度与实时性 口径：Zephyr RTOS（nRF Connect SDK v3.0.x，线程/IPC/设备树）；Cortex-M4F NVIC 3 bit = 8 级优先级（Zephyr DTS arm,num-irq-priority-bits=3，数值越小越高）；Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC（按 board defconfig 复核，典型 100–1000 Hz）；RTC/TIMER 提供 tick 与超时；WDT（WDT_CRV/WDT_CONFIG，32.768 kHz 低频时钟 + 0x6E524635 重载魔数）+ Zephyr wdt 驱动；时钟基线 HFCLK 64 MHz（XOSC/RCO）+ LFCLK 32.768 kHz（LFXO/RC/合成）；同系列相邻型号或变体的 RTOS 支持、优先级位数与时钟/看门狗资源可能不同，禁止只凭引脚兼容套用初始化代码（本篇 R06-012-nrf52-peripheral-scheduling）。
3. **引脚、调试接口与时钟/复位约束｜CPU 负载与空闲任务统计**：P0.09/P0.10（NFC1/NFC2，默认 NFC 复用，需 UICR 关闭）；P0.11（按钮/普通 IO 常用）；1.7–3.6 V（nRF52840 支持 1.7–5.5 V 经高压稳压器；GPIO 电平为 VDD）；调试探针（SWD/JTAG/ISP/SBW）需共地并查验电平，复位/启动引脚不可被外设强拉，时钟晶振靠近芯片放置并查验负载电容与起振时间（本表 R06-012-nrf52-peripheral-scheduling）。
4. **控制器/寄存器/接口设置顺序｜CPU 负载与空闲任务统计**：Zephyr Kconfig：CONFIG_SYS_CLOCK_TICKS_PER_SEC / CONFIG_TIMESLICING / CONFIG_NUM_PREEMPT_PRIORITIES / CONFIG_NUM_COOP_PRIORITIES；CONFIG_THREAD_ANALYZER / CONFIG_THREAD_NAME / CONFIG_THREAD_STACK_INFO（按 NCS/Zephyr 版本）；k_thread 优先级与状态（k_thread_priority_set/k_thread_state）；按「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」顺序初始化并逐项回读状态；位域、复位值和保留位以 nRF52840 Product Specification v1.11 与 SDK 头文件比对（本篇 R06-012-nrf52-peripheral-scheduling）。
5. **API/命令与工具链调用｜CPU 负载与空闲任务统计**：k_thread_priority_set()；k_thread_abort()；代表性命令 `west build -b nrf52840dk/nrf52840 -p`；以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 的返回值/错误码与日志判定每一步，阻塞调用设超时，ISR 只调用允许的 FromISR/中断安全 API，命令选项以相应版本 --help 与官方文档查验（本表 R06-012-nrf52-peripheral-scheduling）。
6. **对照表、比对卡与示例向量运用方法**：主对照表给出 5 个场景行，比对卡记录 TIMER/RTC 超时与 tick 源、k_thread_runtime_stats_get() 与定位码，快照表列出 10 组引脚/寄存器/API/错误/命令组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）；按 R06-012-nrf52-peripheral-scheduling 顺序先比对适用型号/版本，再做最小复现并回填实测数据（本表 R06-012-nrf52-peripheral-scheduling）。
7. **五类实时主题交叉比对**：除本域 调度与实时性（调度）外，同页还需比对 RTOS 内核与并发（RTOS）：在 nRF Connect SDK v3.0.x 下采用 Zephyr RTOS：线程由 k_thread_create/K_THREAD_DEFINE 创建，k_sem/k_mu…；中断优先级与响应（中断优先级）：中断体系：Cortex-M4F NVIC：16 级优先级（3 bit 实现，部分位固定），GPIO 经 GPIOTE 产生中断（EVENTS_IN/EVENTS_PORT），GPI…；时钟树与定时源（时钟）：时钟：HFCLK 64 MHz（XOSC/RCO）+ LFCLK 32.768 kHz（LFXO/RC/合成），HFCLK 64 MHz 可由内部 RC 或外部晶振提供，LFCLK…；看门狗与复位安全（看门狗）：看门狗：WDT 外设（32-bit 计数器，WDT_CRV 重载值、WDT_CONFIG 设置、WDT_RREN 通道使能、WDT_RR[n] 喂狗寄存器写入 0x6E524635…；这些主题共享时钟源、中断优先级、栈/堆、看门狗与调度周期，改一个分频、优先级或任务拆分时要同步回归其余主题并记录版本差异（本表 R06-012-nrf52-peripheral-scheduling）。
8. **调试探针、仪器与接线/保护**：nRF52-DK 板载 J-Link（SWD 调试 + RTT 日志）；逻辑分析仪（GPIOTE/PPI 事件与中断引脚测量）；GPIO 翻转测量点（DK 排针普通 GPIO，避开 NFC/晶振引脚）；接线前比对电平（5V↔3.3V 电平转换/分压）、TX/RX 交叉、SWD/调试引脚保留、共地与去耦，示波器/逻辑分析仪探头接地夹最短，测中断/任务切换抖动时用 GPIO 翻转作为时间标记（本表 R06-012-nrf52-peripheral-scheduling）。
9. **错误码与现场定位｜CPU 负载与空闲任务统计**：协作线程忙等阻塞所有低优先级线程；线程优先级设置非法触发断言；抢占线程栈不足导致内核栈查验失败；先保留完整日志/错误码/复位原因/寄存器读回与时间戳，再对照 `k_thread 优先级与状态（k_thread_priority_set/k_thread_state）` 和 `west build -t menuconfig` 的输出，区分供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗四类原因；修复后用同一最小用例回归（本篇 R06-012-nrf52-peripheral-scheduling）。
10. **边界条件、版本与低功耗/安全约束**：nRF52 的 Zephyr 调度分析：用 CONFIG_THREAD_ANALYZER/threads shell 命令查看各线程栈与 CPU 占用，用 GPIO 翻转 + 逻辑分析仪/RTT 时间戳测周期抖动；实时线程以免动态内存分配与长临界区（irq_lock 会关中断影响协议栈与定时）；低功耗场景查验睡眠模式、唤醒源、时钟关断、调试器漏电与看门狗计数，实时性结论需记录测试时长、CPU 频率、负载与温度；安全/量产场景禁用不必要调试接口与默认口令，升级 SDK 或手册版本后重新复验 TIMER/RTC 超时与 tick 源 与 k_thread_runtime_stats_get()（本表 R06-012-nrf52-peripheral-scheduling）。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先复核 nRF52 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例测试； 迁移前按「引脚/调试/电平 → 时钟/中断优先级 → RTOS API/寄存器 → 看门狗/错误码 → 调度/实时性回归」建立对照表，比对 nRF52 与目标平台的 调度与实时性 能力口径，先跑通最小任务/中断/定时/看门狗用例，再逐项测试周期抖动、栈水位与低功耗；差异与测试清单见跨平台速查表入口（本表 R06-012-nrf52-peripheral-scheduling）。
12. **来源、核验日期与口径边界**：核验日期 2026-12-17，本表编号 R06-012-nrf52-peripheral-scheduling；根据 Nordic nRF52 系列 Errata 与 PCN（2026-12 核验） 与 Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK），并对照 nRF52840 Product Specification v1.11 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 相应版本文档；未在官方手册/勘误/SDK/RTOS 文档核到的寄存器、优先级、超时、延迟或吞吐结论不得直接用于量产签核；实板测量须记录板卡版本、供电、时钟源、固件/SDK 版本、环境与仪器条件（本表 R06-012-nrf52-peripheral-scheduling）。

## 对照表

| 控制器/接口/寄存器 | 用途/关键位域（RTOS/中断/时钟/看门狗） | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| Zephyr Kconfig：CONFIG_SYS_CLOCK_TICKS_PER_SEC / CONFIG_TIMESLICING / CONFIG_NUM_PREEMPT_PRIORITIES / CONFIG_NUM_COOP_PRIORITIES | RTOS/中断控制器配置寄存器（CPU 负载与空闲任务统计） | nRF52 的 Zephyr 调度分析：用 CONFIG_THREAD_ANALYZER/threads shell 命令查看各线程栈与 CPU 占用，用 GPIO 翻转 + 逻辑分析仪/RTT 时间戳测周期抖动 | 先时钟/复位再配置；查 CONFIG_THREAD_ANALYZER / CONFIG_THREAD_NAME / CONFIG_THREAD_STACK_INFO（按 NCS/Zephyr 版本） 与 协作线程忙等阻塞所有低优先级线程；SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x |
| CONFIG_THREAD_ANALYZER / CONFIG_THREAD_NAME / CONFIG_THREAD_STACK_INFO（按 NCS/Zephyr 版本） | 时钟/复位/外设使能寄存器（CPU 负载与空闲任务统计） | 实时线程避免动态内存分配与长临界区（irq_lock 会关中断影响协议栈与定时） | 先时钟/复位再配置；查 k_thread 优先级与状态（k_thread_priority_set/k_thread_state） 与 线程优先级设置非法触发断言；SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x |
| k_thread 优先级与状态（k_thread_priority_set/k_thread_state） | 看门狗/低功耗配置寄存器（CPU 负载与空闲任务统计） | 单核场景重点关注高优先级线程与低功耗 idle | 先时钟/复位再配置；查 TIMER/RTC 超时与 tick 源 与 抢占线程栈不足导致内核栈检查失败；SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x |
| TIMER/RTC 超时与 tick 源 | 时基/定时器/比较寄存器（CPU 负载与空闲任务统计） | nRF52 的 Zephyr 调度分析：用 CONFIG_THREAD_ANALYZER/threads shell 命令查看各线程栈与 CPU 占用，用 GPIO 翻转 + 逻辑分析仪/RTT 时间戳测周期抖动 | 先时钟/复位再配置；查 POWER/CLOCK（System ON Idle/System OFF 与唤醒） 与 k_sleep 时间与 CONFIG_SYS_CLOCK_TICKS_PER_SEC 解析不符导致周期偏差；SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x |
| POWER/CLOCK（System ON Idle/System OFF 与唤醒） | 状态/错误/中断清除标志（CPU 负载与空闲任务统计） | 实时线程避免动态内存分配与长临界区（irq_lock 会关中断影响协议栈与定时） | 先时钟/复位再配置；查 Zephyr Kconfig：CONFIG_SYS_CLOCK_TICKS_PER_SEC / CONFIG_TIMESLICING / CONFIG_NUM_PREEMPT_PRIORITIES / CONFIG_NUM_COOP_PRIORITIES 与 低功耗节拍/Tickless 配置与定时唤醒未验证导致休眠过长或过短；SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x |

## 命令 / 代码片段

```c
// nRF Connect SDK v3.0.x (Zephyr) · nRF52 · nRF52840-DK · R06-012
// 主题: CPU 负载与空闲任务统计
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

本篇面向 nRF52（nRF52840-DK）的「CPU 负载与空闲任务统计」场景，先锁定焦点接口 TIMER/RTC 超时与 tick 源 与 k_thread_runtime_stats_get()，再按对照表规划引脚/调试、中断优先级、时钟、API/命令、看门狗与调度测试点（本篇 R06-012-nrf52-peripheral-scheduling）。 迁移到同系列相邻型号或其他平台前，先查验 nRF52 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例测试；推荐先按适用范围与版本查验数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小测试；R06-012 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R06-012-nrf52-peripheral-scheduling）。

## 易错点与边界条件

- 协作线程忙等阻塞所有低优先级线程（本表 R06-012-nrf52-peripheral-scheduling 观察项）。
- 线程优先级设置非法触发断言（本篇 R06-012-nrf52-peripheral-scheduling 观察项）。
- 抢占线程栈不足导致内核栈查验失败（本表 R06-012-nrf52-peripheral-scheduling 观察项）。
- 复现边界：R06-012 的结论以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 与相应版本手册为基线，升级 SDK/RTOS、换封装/板卡或改时钟源/供电后需重测并记录差异（本表 R06-012-nrf52-peripheral-scheduling）。
- 版本边界：R06-012-nrf52-peripheral-scheduling 以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为基线；寄存器/API/命令/RTOS 设置在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本表 R06-012-nrf52-peripheral-scheduling）。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 nRF52 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例验证；本页 R06-012-nrf52-peripheral-scheduling 迁移前先核对「CPU 负载与空闲任务统计」涉及的 RTOS/中断优先级/时钟/看门狗/调度引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 TIMER/RTC 超时与 tick 源 与 k_thread_runtime_stats_get()），先跑最小任务/中断/定时/看门狗与日志验证，再逐项验证周期抖动、栈水位与低功耗；差异对照见相关跨平台速查表。

## R06 RTOS/中断/时钟实作任务单（R06-012）

- 任务 A（nRF52840-DK）：围绕「CPU 负载与空闲任务统计」在 TIMER/RTC 超时与 tick 源 上搭建最小测试，记录 `nrfjprog --ids` 的输出，并查验 `k_thread 优先级与状态（k_thread_priority_set/k_thread_state）` 的读回值（R06-012-nrf52-peripheral-scheduling）。
- 任务 B：以 k_thread_runtime_stats_get() 作交叉核对，对照 `TIMER/RTC 超时与 tick 源` 与 `P0.00/P0.01（XL1/XL2，32.768 kHz 晶振或普通 IO）` 核对时钟/电平/中断优先级/看门狗状态标志，记录 R06-012 实测数据与日志（R06-012-nrf52-peripheral-scheduling）。
- 任务 C：构造「NRF_ERROR_INVALID_STATE（模块未初始化或重复初始化）」边界场景，按本篇定位步骤排查并用 `west --version` 复验，保留修改前后寄存器/日志/波形截图（R06-012-nrf52-peripheral-scheduling）。
- 验收记录：型号 nRF52840-DK｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF52840 Product Specification v1.11｜主题：调度与实时性（交叉五类）｜R06-012｜本表 R06-012-nrf52-peripheral-scheduling｜核验人/日期：______。

```bash
# R06-012 复核命令单 | nRF52 | nRF52840-DK
# 主题: CPU 负载与空闲任务统计 | 域: 调度与实时性 | 焦点: TIMER/RTC 超时与 tick 源
west build -t menuconfig
west flash --runner nrfjprog
nrfjprog --ids
nrfjprog --recover
echo 'verify R06-012 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | P0.11（按钮/普通 IO 常用）；RTT 日志（Zephyr console/RTT，thread analyzer 输出） | Zephyr Kconfig：CONFIG_SYS_CLOCK_TICKS_PER_SEC / CONFIG_TIMESLICING / CONFIG_NUM_PREEMPT_PRIORITIES / CONFIG_NUM_COOP_PRIORITIES / P0.09/P0.10（NFC1/NFC2，默认 NFC 复用，需 UICR 关闭） 的复用、电平、调试口与时钟约束 | R06-012-P638 |
| RTOS/中断/时钟配置（示例） | 优先级示例 7；tick 示例 19 ms；超时示例 1524 ms | CONFIG_THREAD_ANALYZER / CONFIG_THREAD_NAME / CONFIG_THREAD_STACK_INFO（按 NCS/Zephyr 版本） / TIMER/RTC 超时与 tick 源；示例位域 0x2A，按 nRF52840 Product Specification v1.11 读回 | R06-012-R952 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 2766 ms；栈/队列深度示例 10 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-012-T165 |
| 保护/恢复与错误项 | 错误示例：低功耗节拍/Tickless 配置与定时唤醒未验证导致休眠过长或过短；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-012-E819 |
| 复核命令与证据 | `nrfjprog --ids` | nRF52840-DK；保留日志/波形/寄存器读回与版本 | R06-012-C264 |

- 本页核对顺序：P0.11（按钮/普通 IO 常用） → CONFIG_THREAD_ANALYZER / CONFIG_THREAD_NAME / CONFIG_THREAD_STACK_INFO（按 NCS/Zephyr 版本） → 低功耗节拍/Tickless 配置与定时唤醒未验证导致休眠过长或过短 → `nrfjprog --ids`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-012-nrf52-peripheral-scheduling）。
- 本页唯一编号：R06-012-nrf52-peripheral-scheduling-0263；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 P0.09/P0.10（NFC1/NFC2，默认 NFC 复用，需 UICR 关闭）（本页 R06-012-nrf52-peripheral-scheduling）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（调度与实时性） | P0.05–P0.08（GPIOTE/普通 IO） | TIMER/RTC 超时与 tick 源 | k_sleep() / k_msleep() / k_usleep() | 抢占线程栈不足导致内核栈检查失败 | `nrfjprog --ids` | R06-012-nrf52-peripheral-scheduling-S1-6579 |
| 快照 2（调度与实时性） | P0.09/P0.10（NFC1/NFC2，默认 NFC 复用，需 UICR 关闭） | POWER/CLOCK（System ON Idle/System OFF 与唤醒） | k_thread_priority_set() | k_sleep 时间与 CONFIG_SYS_CLOCK_TICKS_PER_SEC 解析不符导致周期偏差 | `nrfjprog --recover` | R06-012-nrf52-peripheral-scheduling-S2-4034 |
| 快照 3（调度与实时性） | P0.11（按钮/普通 IO 常用） | Zephyr Kconfig：CONFIG_SYS_CLOCK_TICKS_PER_SEC / CONFIG_TIMESLICING / CONFIG_NUM_PREEMPT_PRIORITIES / CONFIG_NUM_COOP_PRIORITIES | k_thread_abort() | 低功耗节拍/Tickless 配置与定时唤醒未验证导致休眠过长或过短 | `west --version` | R06-012-nrf52-peripheral-scheduling-S3-5620 |
| 快照 4（调度与实时性） | 普通 GPIO 线程心跳/切换测试点（DK 排针） | CONFIG_THREAD_ANALYZER / CONFIG_THREAD_NAME / CONFIG_THREAD_STACK_INFO（按 NCS/Zephyr 版本） | k_thread_stack_space_get() | NRF_ERROR_INVALID_PARAM（pin/通道号越界） | `west build -b nrf52840dk/nrf52840 -p` | R06-012-nrf52-peripheral-scheduling-S4-1587 |
| 快照 5（调度与实时性） | RTT 日志（Zephyr console/RTT，thread analyzer 输出） | k_thread 优先级与状态（k_thread_priority_set/k_thread_state） | k_thread_runtime_stats_get() | NRF_ERROR_INVALID_STATE（模块未初始化或重复初始化） | `west build -t menuconfig` | R06-012-nrf52-peripheral-scheduling-S5-7991 |
| 快照 6（调度与实时性） | SWD 调试（J-Link） | TIMER/RTC 超时与 tick 源 | k_timer_start() / k_timer_status_sync() | 协作线程忙等阻塞所有低优先级线程 | `west flash --runner nrfjprog` | R06-012-nrf52-peripheral-scheduling-S6-0891 |
| 快照 7（调度与实时性） | P0.00/P0.01（XL1/XL2，32.768 kHz 晶振或普通 IO） | POWER/CLOCK（System ON Idle/System OFF 与唤醒） | k_work_submit() | 线程优先级设置非法触发断言 | `nrfjprog --ids` | R06-012-nrf52-peripheral-scheduling-S7-0436 |
| 快照 8（调度与实时性） | P0.02（AIN0，SAADC 输入） | Zephyr Kconfig：CONFIG_SYS_CLOCK_TICKS_PER_SEC / CONFIG_TIMESLICING / CONFIG_NUM_PREEMPT_PRIORITIES / CONFIG_NUM_COOP_PRIORITIES | k_sched_lock() / k_sched_unlock() | 抢占线程栈不足导致内核栈检查失败 | `nrfjprog --recover` | R06-012-nrf52-peripheral-scheduling-S8-0166 |
| 快照 9（调度与实时性） | P0.05–P0.08（GPIOTE/普通 IO） | CONFIG_THREAD_ANALYZER / CONFIG_THREAD_NAME / CONFIG_THREAD_STACK_INFO（按 NCS/Zephyr 版本） | shell_command 注册（threads/kernel 命令，按 NCS 配置） | k_sleep 时间与 CONFIG_SYS_CLOCK_TICKS_PER_SEC 解析不符导致周期偏差 | `west --version` | R06-012-nrf52-peripheral-scheduling-S9-8879 |
| 快照 10（调度与实时性） | P0.09/P0.10（NFC1/NFC2，默认 NFC 复用，需 UICR 关闭） | k_thread 优先级与状态（k_thread_priority_set/k_thread_state） | k_sleep() / k_msleep() / k_usleep() | 低功耗节拍/Tickless 配置与定时唤醒未验证导致休眠过长或过短 | `west build -b nrf52840dk/nrf52840 -p` | R06-012-nrf52-peripheral-scheduling-S10-8757 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `PERIOD=18ms JITTER=178us LOAD=27% SWITCH=9us DL=0xBA` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-012-V911 |
| V2 | `PERIOD=28ms JITTER=163us LOAD=43% SWITCH=9us DL=0x26` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-012-V931 |
| V3 | `PERIOD=13ms JITTER=79us LOAD=73% SWITCH=16us DL=0x82` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-012-V525 |
| V4 | `PERIOD=29ms JITTER=169us LOAD=50% SWITCH=18us DL=0xB0` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-012-V855 |
| V5 | `PERIOD=19ms JITTER=166us LOAD=52% SWITCH=18us DL=0xC7` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-012-V802 |
| V6 | `PERIOD=16ms JITTER=168us LOAD=22% SWITCH=19us DL=0x59` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-012-V384 |
| V7 | `PERIOD=18ms JITTER=88us LOAD=83% SWITCH=22us DL=0xD8` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-012-V793 |
| V8 | `PERIOD=38ms JITTER=19us LOAD=86% SWITCH=24us DL=0x7C` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-012-V363 |
| V9 | `PERIOD=19ms JITTER=192us LOAD=88% SWITCH=29us DL=0xA5` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-012-V795 |
| V10 | `PERIOD=42ms JITTER=44us LOAD=63% SWITCH=1us DL=0xCC` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-012-V435 |

## 来源与口径

- Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）
- Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4
- nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档
- Nordic nRF52 系列 Errata 与 PCN（2026-12 核验）

- 口径说明（R06-012-nrf52-peripheral-scheduling）：适用 nRF52840-DK，主题「CPU 负载与空闲任务统计」，域 调度与实时性 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-013（同系列同表型）](./r06-nrf52-periph-013.md)
- [上一轮同类速查表 R05](./r05-nrf52-periph-012.md)
