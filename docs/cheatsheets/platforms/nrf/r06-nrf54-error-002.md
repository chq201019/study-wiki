---
title: "nRF54L15 错误码速查表：速率单调调度 RMS（nRF54L15 DK · R06-002）"
description: "nRF54L15 错误码速查表：速率单调调度 RMS；适用 nRF54L15 DK 与 nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/错误码"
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
sheet_type: "错误码"
series: "nrf54"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "nRF54L15 / nRF54L15 DK / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x"
sources:
  - "Nordic nRF54L15 Product Specification（GPIO/GPIOTE/DPPIC/GRTC/TIMER/POWER/CLOCK，2026-12 核验）"
  - "nRF Connect SDK v3.0.x / nrfx 3.10 nRF54L15 驱动与 Devicetree 绑定"
  - "Nordic nRF54L15 DK Hardware Guide（排针映射）"
  - "Nordic nRF54L15 Errata 与 migration guide（2026-12 核验）"
---

# nRF54L15 错误码速查表：速率单调调度 RMS（nRF54L15 DK · R06-002）

> **适用型号/版本**：nRF54L15（代表：nRF54L15 DK）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-002 ｜ **本页**：R06-002-nrf54-error-scheduling

## 适用范围与版本

- 适用型号：nRF54L15 DK（本页 R06-002-nrf54-error-scheduling）
- 芯片/内核：Cortex-M33 128 MHz + RISC-V 协处理器（本页 R06-002-nrf54-error-scheduling）
- 存储与 SDK：1.5 MB NVM + 256 KB RAM；nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x（本页 R06-002-nrf54-error-scheduling）
- 文档版本：Nordic nRF54L15 Product Specification（2026-12 核验）（本页 R06-002-nrf54-error-scheduling）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 调度与实时性：速率单调调度 RMS（本页 R06-002-nrf54-error-scheduling）
- 能力口径：nRF54L15 的 调度与实时性 口径：Zephyr RTOS（nRF Connect SDK v3.0.x，nrf54l15dk/nrf54l15/cpuapp 等目标）；nRF54L15 Cortex-M33 NVIC（TrustZone），优先级位数按 Zephyr DTS 与 PS 核对；Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC（按 defconfig 核对）；GRTC 作为低功耗全局计数时基；nRF54L15 WDT（按实例）+ Zephyr wdt 驱动 + GRTC 低功耗计时；时钟基线 HFCLK 64/128 MHz + LFCLK 32.768 kHz（按型号/DK 板）（本页 R06-002-nrf54-error-scheduling）
- 表型/平台组：错误码（nrf / nrf54）（本页 R06-002-nrf54-error-scheduling）
- 核验日期：2026-12-17（本页 R06-002-nrf54-error-scheduling）
- 本页编号：R06-002-nrf54-error-scheduling

## 12 个核心要点

1. **主题定位与适用范围｜速率单调调度 RMS**：nRF54L15（适用 nRF54L15 DK）采用 nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x，本页聚焦「速率单调调度 RMS」（调度与实时性，核心关键词 调度），核验日期 2026-12-17，本表编号 R06-002-nrf54-error-scheduling；同页交叉查验 RTOS、中断优先级、时钟、看门狗与调度五类实时主题的引脚/调试、控制器/寄存器、API/命令、错误与边界；硬件与 SDK/RTOS 版本以 Nordic nRF54L15 Product Specification（2026-12 核验） 与页首为准（本表 R06-002-nrf54-error-scheduling）。
2. **调度与实时性 实例与能力口径**：nRF54 的 Zephyr 调度器运行在 Cortex-M33（多核/多域型号按 variant 与 PS），区分协作/抢占线程与 GRTC 超时；CPU 负载、线程栈和延迟用 Zephyr 统计与 GPIO/RTT 测量，低功耗时结合 System ON Idle 与 GRTC 唤醒评估； 本篇焦点资源 `GPIO 复位后默认输入高阻（按 PS）` 与 `POWER/CLOCK（System ON Idle/System OFF 与唤醒）` 用于「速率单调调度 RMS」的最小测试；nRF54L15 的 调度与实时性 口径：Zephyr RTOS（nRF Connect SDK v3.0.x，nrf54l15dk/nrf54l15/cpuapp 等目标）；nRF54L15 Cortex-M33 NVIC（TrustZone），优先级位数按 Zephyr DTS 与 PS 查验；Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC（按 defconfig 查验）；GRTC 作为低功耗全局计数时基；nRF54L15 WDT（按实例）+ Zephyr wdt 驱动 + GRTC 低功耗计时；时钟基线 HFCLK 64/128 MHz + LFCLK 32.768 kHz（按型号/DK 板）；同系列相邻型号或变体的 RTOS 支持、优先级位数与时钟/看门狗资源可能不同，禁止只凭引脚兼容套用初始化代码（本篇 R06-002-nrf54-error-scheduling）。
3. **引脚、调试接口与时钟/复位约束｜速率单调调度 RMS**：GPIO 复位后默认输入高阻（按 PS）；GPIOTE 输入/输出通道引脚；1.8–3.6 V（按型号与封装；GPIO 电平随 VDD）；调试探针（SWD/JTAG/ISP/SBW）需共地并比对电平，复位/启动引脚不可被外设强拉，时钟晶振靠近芯片放置并比对负载电容与起振时间（本表 R06-002-nrf54-error-scheduling）。
4. **控制器/寄存器/接口设置顺序｜速率单调调度 RMS**：GRTC 超时与 tick 源；POWER/CLOCK（System ON Idle/System OFF 与唤醒）；Zephyr Kconfig：CONFIG_SYS_CLOCK_TICKS_PER_SEC / CONFIG_TIMESLICING / CONFIG_NUM_PREEMPT_PRIORITIES / CONFIG_NUM_COOP_PRIORITIES；按「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」顺序初始化并逐项回读状态；位域、复位值和保留位以 Nordic nRF54L15 Product Specification（2026-12 核验） 与 SDK 头文件查验（本篇 R06-002-nrf54-error-scheduling）。
5. **API/命令与工具链调用｜速率单调调度 RMS**：k_timer_start() / k_timer_status_sync()；k_work_submit()；代表性命令 `west build -t menuconfig`；以 nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x 的返回值/错误码与日志判定每一步，阻塞调用设超时，ISR 只调用允许的 FromISR/中断安全 API，命令选项以相应版本 --help 与官方文档比对（本表 R06-002-nrf54-error-scheduling）。
6. **对照表、复核卡与示例向量运用方法**：主对照表给出 5 个场景行，复核卡记录 Zephyr Kconfig：CONFIG_SYS_CLOCK_TICKS_PER_SEC / CONFIG_TIMESLICING / CONFIG_NUM_PREEMPT_PRIORITIES / CONFIG_NUM_COOP_PRIORITIES、k_timer_start() / k_timer_status_sync() 与定位码，快照表列出 10 组引脚/寄存器/API/错误/命令组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）；按 R06-002-nrf54-error-scheduling 顺序先复核适用型号/版本，再做最小复现并回填实测数据（本篇 R06-002-nrf54-error-scheduling）。
7. **五类实时主题交叉比对**：除本域 调度与实时性（调度）外，同页还需比对 RTOS 内核与并发（RTOS）：nRF54 在 nRF Connect SDK v3.0.x 下运用 Zephyr RTOS，Cortex-M33 128 MHz + RISC-V 协处理器，GRTC 作为低功耗…；中断优先级与响应（中断优先级）：nRF54 中断体系：Cortex-M33 NVIC + TrustZone（nRF54L15），外设事件经 DPPIC 分发，GRTC/DPPIC 中断需在 Devicetree…；时钟树与定时源（时钟）：nRF54 时钟：HFCLK 64/128 MHz + LFCLK 32.768 kHz（按型号/DK 板），HFCLK 64/128 MHz 与 LFCLK 32.768 kHz…；看门狗与复位安全（看门狗）：nRF54 看门狗：WDT 外设（32-bit 计数器，WDT_CRV 重载值、WDT_CONFIG 设置、WDT_RREN 通道使能、WDT_RR[n] 喂狗寄存器写入 0x6E…；这些主题共享时钟源、中断优先级、栈/堆、看门狗与调度周期，改一个分频、优先级或任务拆分时要同步回归其余主题并记录版本差异（本篇 R06-002-nrf54-error-scheduling）。
8. **调试探针、仪器与接线/保护**：按键 + LED 实验（DK 板载按键/LED 或外接普通 GPIO）；3.0–3.3V 电源与去耦（System OFF 唤醒实验注意电平）；nRF54 DK 板载 J-Link（SWD 调试 + RTT 日志）；接线前比对电平（5V↔3.3V 电平转换/分压）、TX/RX 交叉、SWD/调试引脚保留、共地与去耦，示波器/逻辑分析仪探头接地夹最短，测中断/任务切换抖动时用 GPIO 翻转作为时间标记（本篇 R06-002-nrf54-error-scheduling）。
9. **错误码与现场定位｜速率单调调度 RMS**：线程优先级设置非法触发断言；抢占线程栈不足导致内核栈查验失败；k_sleep 时间与 CONFIG_SYS_CLOCK_TICKS_PER_SEC 解析不符导致周期偏差；先保留完整日志/错误码/复位原因/寄存器读回与时间戳，再对照 `Zephyr Kconfig：CONFIG_SYS_CLOCK_TICKS_PER_SEC / CONFIG_TIMESLICING / CONFIG_NUM_PREEMPT_PRIORITIES / CONFIG_NUM_COOP_PRIORITIES` 和 `west flash --runner nrfjprog` 的输出，区分供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗四类原因；修复后用同一最小用例回归（本篇 R06-002-nrf54-error-scheduling）。
10. **边界条件、版本与低功耗/安全约束**：nRF54 的 Zephyr 调度分析：用 CONFIG_THREAD_ANALYZER/threads shell 命令查看各线程栈与 CPU 占用，用 GPIO 翻转 + 逻辑分析仪/RTT 时间戳测周期抖动；实时线程以免动态内存分配与长临界区（irq_lock 会关中断影响协议栈与定时）；低功耗场景复核睡眠模式、唤醒源、时钟关断、调试器漏电与看门狗计数，实时性结论需记录测试时长、CPU 频率、负载与温度；安全/量产场景禁用不必要调试接口与默认口令，升级 SDK 或手册版本后重新复验 Zephyr Kconfig：CONFIG_SYS_CLOCK_TICKS_PER_SEC / CONFIG_TIMESLICING / CONFIG_NUM_PREEMPT_PRIORITIES / CONFIG_NUM_COOP_PRIORITIES 与 k_timer_start() / k_timer_status_sync()（本篇 R06-002-nrf54-error-scheduling）。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先复核 nRF54L15 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例复验； 迁移前按「引脚/调试/电平 → 时钟/中断优先级 → RTOS API/寄存器 → 看门狗/错误码 → 调度/实时性回归」建立对照表，比对 nRF54L15 与目标平台的 调度与实时性 能力口径，先跑通最小任务/中断/定时/看门狗用例，再逐项复验周期抖动、栈水位与低功耗；差异与复验清单见跨平台速查表入口（本篇 R06-002-nrf54-error-scheduling）。
12. **来源、核验日期与口径边界**：核验日期 2026-12-17，本表编号 R06-002-nrf54-error-scheduling；依据 Nordic nRF54L15 Product Specification（GPIO/GPIOTE/DPPIC/GRTC/TIMER/POWER/CLOCK，2026-12 核验） 与 nRF Connect SDK v3.0.x / nrfx 3.10 nRF54L15 驱动与 Devicetree 绑定，并对照 Nordic nRF54L15 Product Specification（2026-12 核验） 与 nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x 相应版本文档；未在官方手册/勘误/SDK/RTOS 文档核到的寄存器、优先级、超时、延迟或吞吐结论不得直接用于量产签核；实板测量须记录板卡版本、供电、时钟源、固件/SDK 版本、环境与仪器条件（本表 R06-002-nrf54-error-scheduling）。

## 对照表

| 错误码/现象 | 含义/触发条件 | 定位方法 | 处理/验证 |
| --- | --- | --- | --- |
| 线程优先级设置非法触发断言 | 中断不进/优先级配置错误（速率单调调度 RMS） | 查 GRTC 超时与 tick 源 与日志/复位原因；`west build -t menuconfig` | 先查时钟/引脚与中断使能；GPIO 复位后默认输入高阻（按 PS） |
| 抢占线程栈不足导致内核栈检查失败 | 时钟/晶振/波特率或 tick 偏差（速率单调调度 RMS） | 查 POWER/CLOCK（System ON Idle/System OFF 与唤醒） 与日志/复位原因；`west flash --runner nrfjprog` | 回读状态/时钟寄存器并重算分频；GPIOTE 输入/输出通道引脚 |
| k_sleep 时间与 CONFIG_SYS_CLOCK_TICKS_PER_SEC 解析不符导致周期偏差 | 栈溢出/HardFault/异常崩溃（速率单调调度 RMS） | 查 Zephyr Kconfig：CONFIG_SYS_CLOCK_TICKS_PER_SEC / CONFIG_TIMESLICING / CONFIG_NUM_PREEMPT_PRIORITIES / CONFIG_NUM_COOP_PRIORITIES 与日志/复位原因；`nrfjprog --ids` | 查栈水位/HardFault 寄存器；SWDIO/SWCLK 调试与 RESET 引脚（按 DK） |
| 低功耗节拍/Tickless 配置与定时唤醒未验证导致休眠过长或过短 | 看门狗复位/喂狗超时（速率单调调度 RMS） | 查 CONFIG_THREAD_ANALYZER / CONFIG_THREAD_NAME / CONFIG_THREAD_STACK_INFO（按 NCS/Zephyr 版本） 与日志/复位原因；`nrfjprog --recover` | 查喂狗路径与复位标志；普通 GPIO 线程心跳/切换测试点（DK 排针） |
| NRF_ERROR_INVALID_PARAM（nRF54 引脚/通道与旧型号不同） | 任务饥饿/死锁/优先级反转/构建错误（速率单调调度 RMS） | 查 k_thread 优先级与状态（k_thread_priority_set/k_thread_state） 与日志/复位原因；`west --version` | 查阻塞/锁顺序与任务优先级；RTT 日志（Zephyr console/RTT，thread analyzer 输出） |

## 命令 / 代码片段

```c
// nRF Connect SDK v3.0.x (Zephyr) · nRF54 · nRF54L15 DK · R06-002
// 主题: 速率单调调度 RMS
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

围绕 nRF54L15 的「速率单调调度 RMS」，先在实板或仿真中复验 Zephyr Kconfig：CONFIG_SYS_CLOCK_TICKS_PER_SEC / CONFIG_TIMESLICING / CONFIG_NUM_PREEMPT_PRIORITIES / CONFIG_NUM_COOP_PRIORITIES，再对照 k_timer_start() / k_timer_status_sync() 与下方表格完成 RTOS、中断优先级、时钟、看门狗与调度复核（本表 R06-002-nrf54-error-scheduling）。 迁移到同系列相邻型号或其他平台前，先复核 nRF54L15 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例复验；宜先按适用范围与版本复核数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小复验；R06-002 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R06-002-nrf54-error-scheduling）。

## 易错点与边界条件

- 线程优先级设置非法触发断言（本篇 R06-002-nrf54-error-scheduling 观察项）。
- 抢占线程栈不足导致内核栈核对失败（本篇 R06-002-nrf54-error-scheduling 观察项）。
- k_sleep 时间与 CONFIG_SYS_CLOCK_TICKS_PER_SEC 解析不符导致周期偏差（本表 R06-002-nrf54-error-scheduling 观察项）。
- 电气与实时边界：1.8–3.6 V（按型号与封装；GPIO 电平随 VDD）；未用引脚/晶振匹配、调试器连接、电源去耦与中断优先级都会影响「速率单调调度 RMS」结果，超出本篇手册范围的操作不得作为量产根据（本篇 R06-002-nrf54-error-scheduling）。
- 版本边界：R06-002-nrf54-error-scheduling 以 nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x 为基线；寄存器/API/命令/RTOS 设置在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本表 R06-002-nrf54-error-scheduling）。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 nRF54L15 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例验证；本页 R06-002-nrf54-error-scheduling 迁移前先核对「速率单调调度 RMS」涉及的 RTOS/中断优先级/时钟/看门狗/调度引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 Zephyr Kconfig：CONFIG_SYS_CLOCK_TICKS_PER_SEC / CONFIG_TIMESLICING / CONFIG_NUM_PREEMPT_PRIORITIES / CONFIG_NUM_COOP_PRIORITIES 与 k_timer_start() / k_timer_status_sync()），先跑最小任务/中断/定时/看门狗与日志验证，再逐项验证周期抖动、栈水位与低功耗；差异对照见相关跨平台速查表。

## R06 RTOS/中断/时钟实作任务单（R06-002）

- 任务 A（nRF54L15 DK）：围绕「速率单调调度 RMS」在 Zephyr Kconfig：CONFIG_SYS_CLOCK_TICKS_PER_SEC / CONFIG_TIMESLICING / CONFIG_NUM_PREEMPT_PRIORITIES / CONFIG_NUM_COOP_PRIORITIES 上搭建最小测试，记录 `nrfjprog --recover` 的输出，并复核 `Zephyr Kconfig：CONFIG_SYS_CLOCK_TICKS_PER_SEC / CONFIG_TIMESLICING / CONFIG_NUM_PREEMPT_PRIORITIES / CONFIG_NUM_COOP_PRIORITIES` 的读回值（R06-002-nrf54-error-scheduling）。
- 任务 B：以 k_timer_start() / k_timer_status_sync() 作交叉核对，对照 `CONFIG_THREAD_ANALYZER / CONFIG_THREAD_NAME / CONFIG_THREAD_STACK_INFO（按 NCS/Zephyr 版本）` 与 `SWD 调试（J-Link）` 核对时钟/电平/中断优先级/看门狗状态标志，记录 R06-002 实测数据与日志（R06-002-nrf54-error-scheduling）。
- 任务 C：构造「协作线程忙等阻塞所有低优先级线程」边界场景，按本篇定位步骤排查并用 `west build -b nrf54l15dk/nrf54l15/cpuapp -p` 复验，保留修改前后寄存器/日志/波形截图（R06-002-nrf54-error-scheduling）。
- 验收记录：型号 nRF54L15 DK｜SDK nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x｜文档 Nordic nRF54L15 Product Specification（2026-12 核验）｜主题：调度与实时性（交叉五类）｜R06-002｜本篇 R06-002-nrf54-error-scheduling｜核验人/日期：______。

```bash
# R06-002 复核命令单 | nRF54L15 | nRF54L15 DK
# 主题: 速率单调调度 RMS | 域: 调度与实时性 | 焦点: Zephyr Kconfig：CONFIG_SYS_CLOCK_TICKS_PER_SEC / CONFIG_TIMESLICING / CONFIG_NUM_PREEMPT_PRIORITIES / CONFIG_NUM_COOP_PRIORITIES
west flash --runner nrfjprog
nrfjprog --ids
nrfjprog --recover
west --version
echo 'verify R06-002 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | 普通 GPIO 线程心跳/切换测试点（DK 排针）；SWD 调试（J-Link） | GRTC 超时与 tick 源 / GPIO 复位后默认输入高阻（按 PS） 的复用、电平、调试口与时钟约束 | R06-002-P788 |
| RTOS/中断/时钟配置（示例） | 优先级示例 5；tick 示例 11 ms；超时示例 523 ms | POWER/CLOCK（System ON Idle/System OFF 与唤醒） / CONFIG_THREAD_ANALYZER / CONFIG_THREAD_NAME / CONFIG_THREAD_STACK_INFO（按 NCS/Zephyr 版本）；示例位域 0x62，按 Nordic nRF54L15 Product Specification（2026-12 核验） 读回 | R06-002-R653 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 599 ms；栈/队列深度示例 11 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-002-T252 |
| 保护/恢复与错误项 | 错误示例：NRF_ERROR_INVALID_PARAM（nRF54 引脚/通道与旧型号不同）；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-002-E874 |
| 复核命令与证据 | `nrfjprog --recover` | nRF54L15 DK；保留日志/波形/寄存器读回与版本 | R06-002-C667 |

- 本页核对顺序：普通 GPIO 线程心跳/切换测试点（DK 排针） → POWER/CLOCK（System ON Idle/System OFF 与唤醒） → NRF_ERROR_INVALID_PARAM（nRF54 引脚/通道与旧型号不同） → `nrfjprog --recover`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-002-nrf54-error-scheduling）。
- 本页唯一编号：R06-002-nrf54-error-scheduling-0035；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 GPIO 复位后默认输入高阻（按 PS）（本页 R06-002-nrf54-error-scheduling）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（调度与实时性） | 普通 GPIO 线程心跳/切换测试点（DK 排针） | CONFIG_THREAD_ANALYZER / CONFIG_THREAD_NAME / CONFIG_THREAD_STACK_INFO（按 NCS/Zephyr 版本） | k_thread_runtime_stats_get() | k_sleep 时间与 CONFIG_SYS_CLOCK_TICKS_PER_SEC 解析不符导致周期偏差 | `nrfjprog --recover` | R06-002-nrf54-error-scheduling-S1-8093 |
| 快照 2（调度与实时性） | RTT 日志（Zephyr console/RTT，thread analyzer 输出） | k_thread 优先级与状态（k_thread_priority_set/k_thread_state） | k_timer_start() / k_timer_status_sync() | 低功耗节拍/Tickless 配置与定时唤醒未验证导致休眠过长或过短 | `west --version` | R06-002-nrf54-error-scheduling-S2-4376 |
| 快照 3（调度与实时性） | SWD 调试（J-Link） | GRTC 超时与 tick 源 | k_work_submit() | NRF_ERROR_INVALID_PARAM（nRF54 引脚/通道与旧型号不同） | `west build -b nrf54l15dk/nrf54l15/cpuapp -p` | R06-002-nrf54-error-scheduling-S3-4013 |
| 快照 4（调度与实时性） | P0/P1/P2 端口（nRF54L15 按封装可用） | POWER/CLOCK（System ON Idle/System OFF 与唤醒） | k_sched_lock() / k_sched_unlock() | NRF_ERROR_NOT_SUPPORTED（nrfx 版本不支持 nRF54 外设） | `west build -t menuconfig` | R06-002-nrf54-error-scheduling-S4-8147 |
| 快照 5（调度与实时性） | GPIO 复位后默认输入高阻（按 PS） | Zephyr Kconfig：CONFIG_SYS_CLOCK_TICKS_PER_SEC / CONFIG_TIMESLICING / CONFIG_NUM_PREEMPT_PRIORITIES / CONFIG_NUM_COOP_PRIORITIES | shell_command 注册（threads/kernel 命令，按 NCS 配置） | 协作线程忙等阻塞所有低优先级线程 | `west flash --runner nrfjprog` | R06-002-nrf54-error-scheduling-S5-2123 |
| 快照 6（调度与实时性） | GPIOTE 输入/输出通道引脚 | CONFIG_THREAD_ANALYZER / CONFIG_THREAD_NAME / CONFIG_THREAD_STACK_INFO（按 NCS/Zephyr 版本） | k_sleep() / k_msleep() / k_usleep() | 线程优先级设置非法触发断言 | `nrfjprog --ids` | R06-002-nrf54-error-scheduling-S6-9151 |
| 快照 7（调度与实时性） | SWDIO/SWCLK 调试与 RESET 引脚（按 DK） | k_thread 优先级与状态（k_thread_priority_set/k_thread_state） | k_thread_priority_set() | 抢占线程栈不足导致内核栈检查失败 | `nrfjprog --recover` | R06-002-nrf54-error-scheduling-S7-6532 |
| 快照 8（调度与实时性） | 普通 GPIO 线程心跳/切换测试点（DK 排针） | GRTC 超时与 tick 源 | k_thread_abort() | k_sleep 时间与 CONFIG_SYS_CLOCK_TICKS_PER_SEC 解析不符导致周期偏差 | `west --version` | R06-002-nrf54-error-scheduling-S8-6954 |
| 快照 9（调度与实时性） | RTT 日志（Zephyr console/RTT，thread analyzer 输出） | POWER/CLOCK（System ON Idle/System OFF 与唤醒） | k_thread_stack_space_get() | 低功耗节拍/Tickless 配置与定时唤醒未验证导致休眠过长或过短 | `west build -b nrf54l15dk/nrf54l15/cpuapp -p` | R06-002-nrf54-error-scheduling-S9-0082 |
| 快照 10（调度与实时性） | SWD 调试（J-Link） | Zephyr Kconfig：CONFIG_SYS_CLOCK_TICKS_PER_SEC / CONFIG_TIMESLICING / CONFIG_NUM_PREEMPT_PRIORITIES / CONFIG_NUM_COOP_PRIORITIES | k_thread_runtime_stats_get() | NRF_ERROR_INVALID_PARAM（nRF54 引脚/通道与旧型号不同） | `west build -t menuconfig` | R06-002-nrf54-error-scheduling-S10-5731 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `PERIOD=8ms JITTER=74us LOAD=68% SWITCH=8us DL=0xEF` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-002-V556 |
| V2 | `PERIOD=24ms JITTER=84us LOAD=72% SWITCH=18us DL=0xFD` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-002-V720 |
| V3 | `PERIOD=34ms JITTER=118us LOAD=22% SWITCH=18us DL=0x15` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-002-V391 |
| V4 | `PERIOD=18ms JITTER=8us LOAD=82% SWITCH=30us DL=0x7D` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-002-V923 |
| V5 | `PERIOD=8ms JITTER=128us LOAD=34% SWITCH=29us DL=0xE9` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-002-V481 |
| V6 | `PERIOD=28ms JITTER=80us LOAD=33% SWITCH=20us DL=0xEC` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-002-V463 |
| V7 | `PERIOD=30ms JITTER=89us LOAD=24% SWITCH=4us DL=0xF2` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-002-V776 |
| V8 | `PERIOD=39ms JITTER=50us LOAD=38% SWITCH=14us DL=0xE3` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-002-V564 |
| V9 | `PERIOD=50ms JITTER=124us LOAD=48% SWITCH=7us DL=0x30` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-002-V418 |
| V10 | `PERIOD=24ms JITTER=4us LOAD=41% SWITCH=11us DL=0x36` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-002-V373 |

## 来源与口径

- Nordic nRF54L15 Product Specification（GPIO/GPIOTE/DPPIC/GRTC/TIMER/POWER/CLOCK，2026-12 核验）
- nRF Connect SDK v3.0.x / nrfx 3.10 nRF54L15 驱动与 Devicetree 绑定
- Nordic nRF54L15 DK Hardware Guide（排针映射）
- Nordic nRF54L15 Errata 与 migration guide（2026-12 核验）

- 口径说明（R06-002-nrf54-error-scheduling）：适用 nRF54L15 DK，主题「速率单调调度 RMS」，域 调度与实时性 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-003（同系列同表型）](./r06-nrf54-error-003.md)
- [上一轮同类速查表 R05](./r05-nrf54-error-002.md)
