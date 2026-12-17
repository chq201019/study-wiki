---
title: "nRF54L15 移植/验证速查表：从 nRF52 迁到 nRF54L15——Zephyr 协作/抢占线程优先级（nRF52 → nRF54L15 · R06-001）"
description: "nRF54L15 移植/验证速查表：从 nRF52 迁到 nRF54L15——Zephyr 协作/抢占线程优先级；适用 nRF54L15（QFN/USB） 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/移植/验证"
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
sheet_type: "移植/验证"
series: "nrf54"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "nRF52 → nRF54L15 / nRF54L15（QFN/USB） / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x"
sources:
  - "Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）"
  - "Nordic nRF54L15 Product Specification（GPIO/GPIOTE/DPPIC/GRTC/TIMER/POWER/CLOCK，2026-12 核验）"
  - "Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4"
  - "nRF Connect SDK v3.0.x / nrfx 3.10 nRF54L15 驱动与 Devicetree 绑定"
---

# nRF54L15 移植/验证速查表：从 nRF52 迁到 nRF54L15——Zephyr 协作/抢占线程优先级（nRF52 → nRF54L15 · R06-001）

> **适用型号/版本**：nRF54L15（代表：nRF54L15（QFN/USB））｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-001 ｜ **本页**：R06-001-nrf54-porting-scheduling

## 适用范围与版本

- 适用型号：nRF54L15（QFN/USB）（本页 R06-001-nrf54-porting-scheduling）
- 芯片/内核：Cortex-M33 128 MHz + RISC-V 协处理器（本页 R06-001-nrf54-porting-scheduling）
- 存储与 SDK：1.5 MB NVM + 256 KB RAM；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x（本页 R06-001-nrf54-porting-scheduling）
- 文档版本：nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata / Nordic nRF54L15 Product Specification（2026-12 核验）（本页 R06-001-nrf54-porting-scheduling）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 调度与实时性：Zephyr 协作/抢占线程优先级（本页 R06-001-nrf54-porting-scheduling）
- 源平台口径：nRF52 的 调度与实时性 口径：Zephyr RTOS（nRF Connect SDK v3.0.x，线程/IPC/设备树）；Cortex-M4F NVIC 3 bit = 8 级优先级（Zephyr DTS arm,num-irq-priority-bits=3，数值越小越高）；Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC（按 board defconfig 核对，常见 100–1000 Hz）；RTC/TIMER 提供 tick 与超时；WDT（WDT_CRV/WDT_CONFIG，32.768 kHz 低频时钟 + 0x6E524635 重载魔数）+ Zephyr wdt 驱动；时钟基线 HFCLK 64 MHz（XOSC/RCO）+ LFCLK 32.768 kHz（LFXO/RC/合成）（本页 R06-001-nrf54-porting-scheduling）
- 目标平台口径：nRF54L15 的 调度与实时性 口径：Zephyr RTOS（nRF Connect SDK v3.0.x，nrf54l15dk/nrf54l15/cpuapp 等目标）；nRF54L15 Cortex-M33 NVIC（TrustZone），优先级位数按 Zephyr DTS 与 PS 核对；Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC（按 defconfig 核对）；GRTC 作为低功耗全局计数时基；nRF54L15 WDT（按实例）+ Zephyr wdt 驱动 + GRTC 低功耗计时；时钟基线 HFCLK 64/128 MHz + LFCLK 32.768 kHz（按型号/DK 板）（本页 R06-001-nrf54-porting-scheduling）
- 表型/平台组：移植/验证（nrf / nrf54）（本页 R06-001-nrf54-porting-scheduling）
- 核验日期：2026-12-17（本页 R06-001-nrf54-porting-scheduling）
- 本页编号：R06-001-nrf54-porting-scheduling

## 12 个核心要点

1. **迁移范围与版本基线｜从 nRF52 平台迁到 nRF54L15 平台**：本页比较 nRF52 与 nRF54L15 在「Zephyr 协作/抢占线程优先级」（调度与实时性，关键词 调度）上的实现差异，核验日期 2026-12-17，本表编号 R06-001-nrf54-porting-scheduling；源 SDK/RTOS 基线 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x，目标 SDK/RTOS 基线 nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x，源文档 nRF52840 Product Specification v1.11，目标文档 Nordic nRF54L15 Product Specification（2026-12 核验）；同页覆盖 RTOS、中断优先级、时钟、看门狗与调度五类主题，迁移以目标侧手册/RTOS 能力为准（本表 R06-001-nrf54-porting-scheduling）。
2. **源/目标能力口径总览**：nRF52：Zephyr RTOS（nRF Connect SDK v3.0.x，线程/IPC/设备树）；Cortex-M4F NVIC 3 bit = 8 级优先级（Zephyr DTS arm,num-irq-priority-bits=3，数值越小越高）；Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC（按 board defconfig 比对，典型 100–1000 Hz）；RTC/TIMER 提供 tick 与超时；WDT（WDT_CRV/WDT_CONFIG，32.768 kHz 低频时钟 + 0x6E524635 重载魔数）+ Zephyr wdt 驱动；nRF54L15：Zephyr RTOS（nRF Connect SDK v3.0.x，nrf54l15dk/nrf54l15/cpuapp 等目标）；nRF54L15 Cortex-M33 NVIC（TrustZone），优先级位数按 Zephyr DTS 与 PS 比对；Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC（按 defconfig 比对）；GRTC 作为低功耗全局计数时基；nRF54L15 WDT（按实例）+ Zephyr wdt 驱动 + GRTC 低功耗计时；先标记两侧 RTOS/调度模型、优先级位数、时钟/看门狗类型：若源侧与目标侧 RTOS API 不同，务必重写任务/队列/信号量/定时器调用与设定宏；本表焦点 P0.11（按钮/普通 IO 常用） 与 k_thread_runtime_stats_get() 分别来自源/目标，逐项核实后再动手改写（本表 R06-001-nrf54-porting-scheduling）。
3. **引脚/调试/电平/供电对照**：nRF52：P0.09/P0.10（NFC1/NFC2，默认 NFC 复用，需 UICR 关闭）；P0.11（按钮/普通 IO 常用）；nRF54L15：GPIO 复位后默认输入高阻（按 PS）；GPIOTE 输入/输出通道引脚；nRF52：1.7–3.6 V（nRF52840 支持 1.7–5.5 V 经高压稳压器；GPIO 电平为 VDD）；nRF54L15：1.8–3.6 V（按型号与封装；GPIO 电平随 VDD）；建立逐引脚映射表，查验 5V/3.3V 电平、SWD/JTAG/ISP/SBW 调试口、启动/复位/晶振引脚与去耦（本篇 R06-001-nrf54-porting-scheduling）。
4. **控制器/中断优先级/时钟/看门狗改写**：nRF52：Zephyr Kconfig：CONFIG_SYS_CLOCK_TICKS_PER_SEC / CONFIG_TIMESLICING / CONFIG_NUM_PREEMPT_PRIORITIES / CONFIG_NUM_COOP_PRIORITIES；CONFIG_THREAD_ANALYZER / CONFIG_THREAD_NAME / CONFIG_THREAD_STACK_INFO（按 NCS/Zephyr 版本）；nRF54L15：Zephyr Kconfig：CONFIG_SYS_CLOCK_TICKS_PER_SEC / CONFIG_TIMESLICING / CONFIG_NUM_PREEMPT_PRIORITIES / CONFIG_NUM_COOP_PRIORITIES；CONFIG_THREAD_ANALYZER / CONFIG_THREAD_NAME / CONFIG_THREAD_STACK_INFO（按 NCS/Zephyr 版本）；按目标侧「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」重排初始化并回读关键状态，寄存器位域、复位值、外设实例名与 RTOS 版本以目标 Nordic nRF54L15 Product Specification（2026-12 核验） 和 SDK 头文件为准（本表 R06-001-nrf54-porting-scheduling）。
5. **API/命令/工具链迁移**：nRF52：shell_command 注册（threads/kernel 命令，按 NCS 设定）；k_sleep() / k_msleep() / k_usleep()；命令 `echo verify`；nRF54L15：shell_command 注册（threads/kernel 命令，按 NCS 设定）；k_sleep() / k_msleep() / k_usleep()；命令 `echo verify`；把阻塞/异步/回调、优先级约束、设定宏与构建/烧录命令逐项替换；工具链版本固定并记录，命令选项以目标版本 --help 与官方文档比对（本篇 R06-001-nrf54-porting-scheduling）。
6. **RTOS/实时性对照表与迁移复核卡采用方法**：nRF52：nRF52 的 Zephyr 调度分析：用 CONFIG_THREAD_ANALYZER/threads shell 命令查看各线程栈与 CPU 占用，用 GPIO 翻转 + 逻辑分析仪/RTT 时间戳测周期抖动；nRF54L15：nRF54 的 Zephyr 调度分析：用 CONFIG_THREAD_ANALYZER/threads shell 命令查看各线程栈与 CPU 占用，用 GPIO 翻转 + 逻辑分析仪/RTT 时间戳测周期抖动；对照表 5 行给出引脚/寄存器/API/错误/复验维度，复核卡与示例向量带 R06-001-nrf54-porting-scheduling 定位码；先按 量产签核前复核 P0.11（按钮/普通 IO 常用） 与 k_thread_runtime_stats_get() 建立差异清单，再按行复验，不通过则回到相应维度修正（本篇 R06-001-nrf54-porting-scheduling）。
7. **五类主题跨平台迁移交叉复核**：除本域 调度与实时性（调度）外，迁移还要复核 RTOS 内核与并发（RTOS）：nRF52 在 nRF Connect SDK v3.0.x 下采用 Zephyr RTOS：线程由 k_thread_create…；nRF54L15 nRF54 在 nRF Connect SDK v3.0.x 下采用 Zephyr RTOS，Cortex-M33 12…；中断优先级与响应（中断优先级）：nRF52 中断体系：Cortex-M4F NVIC：16 级优先级（3 bit 实现，部分位固定），GPIO 经 GPIOTE 产…；nRF54L15 nRF54 中断体系：Cortex-M33 NVIC + TrustZone（nRF54L15），外设事件经 DPPIC…；时钟树与定时源（时钟）：nRF52 时钟：HFCLK 64 MHz（XOSC/RCO）+ LFCLK 32.768 kHz（LFXO/RC/合成），HFCL…；nRF54L15 nRF54 时钟：HFCLK 64/128 MHz + LFCLK 32.768 kHz（按型号/DK 板），HFCLK…；看门狗与复位安全（看门狗）：nRF52 看门狗：WDT 外设（32-bit 计数器，WDT_CRV 重载值、WDT_CONFIG 设置、WDT_RREN 通道使…；nRF54L15 nRF54 看门狗：WDT 外设（32-bit 计数器，WDT_CRV 重载值、WDT_CONFIG 设置、WDT_RR…；两侧时钟源、中断优先级、栈/堆、看门狗与调度周期不同；改一个接口或设置时同步回归其余主题并保留两侧日志/实测（本篇 R06-001-nrf54-porting-scheduling）。
8. **模块接线与电源/保护迁移**：nRF52：nRF52-DK 板载 J-Link（SWD 调试 + RTT 日志）；逻辑分析仪（GPIOTE/PPI 事件与中断引脚测量）；nRF54L15：nRF54 DK 板载 J-Link（SWD 调试 + RTT 日志）；逻辑分析仪（GPIOTE/DPPIC 事件与中断引脚测量）；对照两侧电平与接线（调试口引脚、UART TX/RX 交叉、共地与去耦、复位/启动引脚），5V↔3.3V 务必电平转换/分压；先空载量电压再插模块，仪器探头共地（本篇 R06-001-nrf54-porting-scheduling）。
9. **错误码/日志定位与失败回退**：nRF52：线程优先级设置非法触发断言；抢占线程栈不足导致内核栈核对失败；k_sleep 时间与 CONFIG_SYS_CLOCK_TICKS_PER_SEC 解析不符导致周期偏差；nRF54L15：线程优先级设置非法触发断言；抢占线程栈不足导致内核栈核对失败；k_sleep 时间与 CONFIG_SYS_CLOCK_TICKS_PER_SEC 解析不符导致周期偏差；按供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗归因；用源侧 `echo verify` 与目标侧 `echo verify` 留证，失败回退到已复验最小设置（本篇 R06-001-nrf54-porting-scheduling）。
10. **边界条件、版本与低功耗/安全迁移**：nRF52：实时线程防止动态内存分配与长临界区（irq_lock 会关中断影响协议栈与定时）；nRF54L15：实时线程防止动态内存分配与长临界区（irq_lock 会关中断影响协议栈与定时）；目标侧睡眠模式/唤醒源/调试器漏电/看门狗计数/中断优先级需重新设计，安全场景关闭调试透传与默认口令；按 Nordic nRF54L15 Product Specification（2026-12 核验） 与目标 SDK/RTOS 版本比对勘误、栈预算与时钟精度（本表 R06-001-nrf54-porting-scheduling）。
11. **5 步迁移流程（可执行顺序）**：步骤 1 引脚/调试/电平/供电对照并更新原理图；步骤 2 时钟树/中断优先级/定时器/看门狗/寄存器初始化重写；步骤 3 RTOS/线程/队列/信号量/定时器 API 与设定宏迁移；步骤 4 错误码/复位标志/日志/逻辑分析仪定位与超时回退；步骤 5 在 nRF54L15 上完成最小任务/中断/定时/看门狗、周期抖动、栈水位与低功耗复验并记录 nRF52 与 nRF54L15 两侧版本、实测值与遗留差异（本表 R06-001-nrf54-porting-scheduling）。
12. **来源、核验日期与验收边界**：核验日期 2026-12-17，本表编号 R06-001-nrf54-porting-scheduling；源侧 nRF52 依据 Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK） 与 Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4，目标侧 nRF54L15 依据 Nordic nRF54L15 Product Specification（GPIO/GPIOTE/DPPIC/GRTC/TIMER/POWER/CLOCK，2026-12 核验） 与 nRF Connect SDK v3.0.x / nrfx 3.10 nRF54L15 驱动与 Devicetree 绑定，并对照两侧 SDK/RTOS 文档/手册/勘误；未在两侧官方文档核到的优先级、超时、延迟或性能承诺不得用于量产签核；验收以目标板实测为准并记录板卡版本、供电、时钟源、固件/SDK、环境与仪器（本表 R06-001-nrf54-porting-scheduling）。

## 对照表

| 迁移维度 | nRF52 做法/寄存器/API | nRF54L15 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | nRF52：P0.09/P0.10（NFC1/NFC2，默认 NFC 复用，需 UICR 关闭） | nRF54L15：GPIO 复位后默认输入高阻（按 PS） | 按「Zephyr 协作/抢占线程优先级」逐项改写并回归；先对照 nRF52 与 nRF54L15 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-001） |
| 控制器/寄存器/中断优先级 | nRF52：Zephyr Kconfig：CONFIG_SYS_CLOCK_TICKS_PER_SEC / CONFIG_TIMESLICING / CONFIG_NUM_PREEMPT_PRIORITIES / CONFIG_NUM_COOP_PRIORITIES | nRF54L15：Zephyr Kconfig：CONFIG_SYS_CLOCK_TICKS_PER_SEC / CONFIG_TIMESLICING / CONFIG_NUM_PREEMPT_PRIORITIES / CONFIG_NUM_COOP_PRIORITIES | 按「Zephyr 协作/抢占线程优先级」逐项改写并回归；先对照 nRF52 与 nRF54L15 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-001） |
| RTOS API/命令/工具链 | nRF52：shell_command 注册（threads/kernel 命令，按 NCS 配置） | nRF54L15：shell_command 注册（threads/kernel 命令，按 NCS 配置） | 按「Zephyr 协作/抢占线程优先级」逐项改写并回归；先对照 nRF52 与 nRF54L15 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-001） |
| 错误码/喂狗/日志定位 | nRF52：线程优先级设置非法触发断言 | nRF54L15：线程优先级设置非法触发断言 | 按「Zephyr 协作/抢占线程优先级」逐项改写并回归；先对照 nRF52 与 nRF54L15 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-001） |
| 验证/回归/迁移清单 | nRF52：nrfjprog --recover | nRF54L15：nrfjprog --recover | 按「Zephyr 协作/抢占线程优先级」逐项改写并回归；先对照 nRF52 与 nRF54L15 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-001） |

## 命令 / 代码片段

### nRF52 侧片段

```c
// nRF Connect SDK v3.0.x (Zephyr) · nRF52 · nRF52840-DK · R06-001
// 主题: Zephyr 协作/抢占线程优先级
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

### nRF54L15 侧片段

```c
// nRF Connect SDK v3.0.x (Zephyr) · nRF54 · nRF54L15（QFN/USB） · R06-001
// 主题: Zephyr 协作/抢占线程优先级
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

本表面向 nRF54L15（nRF54L15（QFN/USB））的「Zephyr 协作/抢占线程优先级」场景，先锁定焦点接口 GRTC 超时与 tick 源 与 k_thread_runtime_stats_get()，再按对照表规划引脚/调试、中断优先级、时钟、API/命令、看门狗与调度复验点（本表 R06-001-nrf54-porting-scheduling）。 本页给出从 nRF52 平台迁到 nRF54L15 平台 的 5 步流程，先对照两侧能力口径、调试/电平、寄存器/中断优先级、RTOS API 与看门狗/错误码，再执行复验；宜先按适用范围与版本复核数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小复验；R06-001 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R06-001-nrf54-porting-scheduling）。

## 易错点与边界条件

- 线程优先级设置非法触发断言（本篇 R06-001-nrf54-porting-scheduling 观察项）。
- 抢占线程栈不足导致内核栈查验失败（本篇 R06-001-nrf54-porting-scheduling 观察项）。
- k_sleep 时间与 CONFIG_SYS_CLOCK_TICKS_PER_SEC 解析不符导致周期偏差（本表 R06-001-nrf54-porting-scheduling 观察项）。
- 复现边界：R06-001 的结论以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 与相应版本手册为基线，升级 SDK/RTOS、换封装/板卡或改时钟源/供电后需重测并记录差异（本篇 R06-001-nrf54-porting-scheduling）。
- 版本边界：R06-001-nrf54-porting-scheduling 以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为基线；寄存器/API/命令/RTOS 设定在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本篇 R06-001-nrf54-porting-scheduling）。

## 从 nRF52 平台迁到 nRF54L15 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 nRF52 与 nRF54L15 的引脚/调试接口/电平/供电与时钟源，建立引脚对照表，标出 GRTC 超时与 tick 源 与 k_thread_runtime_stats_get() 的目标接口差异（R06-001-nrf54-porting-scheduling）。
- 步骤 2（时钟/中断/寄存器/看门狗）：把源侧 Zephyr Kconfig：CONFIG_SYS_CLOCK_TICKS_PER_SEC / CONFIG_TIMESLICING / CONFIG_NUM_PREEMPT_PRIORITIES / CONFIG_NUM_COOP_PRIORITIES 改写为目标侧 Zephyr Kconfig：CONFIG_SYS_CLOCK_TICKS_PER_SEC / CONFIG_TIMESLICING / CONFIG_NUM_PREEMPT_PRIORITIES / CONFIG_NUM_COOP_PRIORITIES，重排时钟树、中断优先级、定时器/看门狗初始化并回读确认（R06-001-nrf54-porting-scheduling）。
- 步骤 3（RTOS/API/配置宏）：把源侧 shell_command 注册（threads/kernel 命令，按 NCS 配置） 改写为目标侧 shell_command 注册（threads/kernel 命令，按 NCS 配置），重写任务/队列/信号量/定时器/中断/看门狗与 线程优先级设置非法触发断言 的错误恢复（R06-001-nrf54-porting-scheduling）。
- 步骤 4（工具链/实测/定位）：按目标侧 `nrfjprog --recover` 构建/烧录/调试，用日志/寄存器/逻辑分析仪/示波器验证节拍、优先级、看门狗与栈水位（R06-001-nrf54-porting-scheduling）。
- 步骤 5（回归验收）：依次验证最小任务/中断/定时、周期抖动、中断延迟、看门狗复位、低功耗与栈/堆预算，记录 nRF54L15 版本、实测数据与遗留差异（R06-001-nrf54-porting-scheduling）。

## R06 RTOS/中断/时钟实作任务单（R06-001）

- 任务 A（nRF54L15（QFN/USB））：围绕「Zephyr 协作/抢占线程优先级」在 GRTC 超时与 tick 源 上搭建最小复验，记录 `west build -t menuconfig` 的输出，并查验 `k_thread 优先级与状态（k_thread_priority_set/k_thread_state）` 的读回值（R06-001-nrf54-porting-scheduling）。
- 任务 B：以 k_thread_runtime_stats_get() 作交叉核对，对照 `GRTC 超时与 tick 源` 与 `SWD 调试（J-Link）` 核对时钟/电平/中断优先级/看门狗状态标志，记录 R06-001 实测数据与日志（R06-001-nrf54-porting-scheduling）。
- 任务 C：构造「协作线程忙等阻塞所有低优先级线程」边界场景，按本表定位步骤排查并用 `nrfjprog --ids` 复验，保留修改前后寄存器/日志/波形截图（R06-001-nrf54-porting-scheduling）。
- 验收记录：型号 nRF54L15（QFN/USB）｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF52840 Product Specification v1.11｜主题：调度与实时性（交叉五类）｜R06-001｜本篇 R06-001-nrf54-porting-scheduling｜核验人/日期：______。

```bash
# R06-001 复核命令单 | nRF54L15 | nRF54L15（QFN/USB）
# 主题: Zephyr 协作/抢占线程优先级 | 域: 调度与实时性 | 焦点: GRTC 超时与 tick 源
west --version
west build -b nrf54l15dk/nrf54l15/cpuapp -p
west build -t menuconfig
west flash --runner nrfjprog
echo 'verify R06-001 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | 普通 GPIO 线程心跳/切换测试点（DK 排针）；SWD 调试（J-Link） | Zephyr Kconfig：CONFIG_SYS_CLOCK_TICKS_PER_SEC / CONFIG_TIMESLICING / CONFIG_NUM_PREEMPT_PRIORITIES / CONFIG_NUM_COOP_PRIORITIES / GPIO 复位后默认输入高阻（按 PS） 的复用、电平、调试口与时钟约束 | R06-001-P781 |
| RTOS/中断/时钟配置（示例） | 优先级示例 5；tick 示例 2 ms；超时示例 726 ms | CONFIG_THREAD_ANALYZER / CONFIG_THREAD_NAME / CONFIG_THREAD_STACK_INFO（按 NCS/Zephyr 版本） / GRTC 超时与 tick 源；示例位域 0x39，按 nRF52840 Product Specification v1.11 读回 | R06-001-R675 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 2698 ms；栈/队列深度示例 13 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-001-T467 |
| 保护/恢复与错误项 | 错误示例：NRF_ERROR_INVALID_PARAM（nRF54 引脚/通道与旧型号不同）；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-001-E731 |
| 复核命令与证据 | `west build -t menuconfig` | nRF52 → nRF54L15；保留日志/波形/寄存器读回与版本 | R06-001-C840 |

- 本页核对顺序：普通 GPIO 线程心跳/切换测试点（DK 排针） → CONFIG_THREAD_ANALYZER / CONFIG_THREAD_NAME / CONFIG_THREAD_STACK_INFO（按 NCS/Zephyr 版本） → NRF_ERROR_INVALID_PARAM（nRF54 引脚/通道与旧型号不同） → `west build -t menuconfig`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-001-nrf54-porting-scheduling）。
- 本页唯一编号：R06-001-nrf54-porting-scheduling-9870；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 GPIO 复位后默认输入高阻（按 PS）（本页 R06-001-nrf54-porting-scheduling）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（调度与实时性） | 普通 GPIO 线程心跳/切换测试点（DK 排针） | GRTC 超时与 tick 源 | k_sched_lock() / k_sched_unlock() | k_sleep 时间与 CONFIG_SYS_CLOCK_TICKS_PER_SEC 解析不符导致周期偏差 | `west build -t menuconfig` | R06-001-nrf54-porting-scheduling-S1-4362 |
| 快照 2（调度与实时性） | RTT 日志（Zephyr console/RTT，thread analyzer 输出） | POWER/CLOCK（System ON Idle/System OFF 与唤醒） | shell_command 注册（threads/kernel 命令，按 NCS 配置） | 低功耗节拍/Tickless 配置与定时唤醒未验证导致休眠过长或过短 | `west flash --runner nrfjprog` | R06-001-nrf54-porting-scheduling-S2-1651 |
| 快照 3（调度与实时性） | SWD 调试（J-Link） | Zephyr Kconfig：CONFIG_SYS_CLOCK_TICKS_PER_SEC / CONFIG_TIMESLICING / CONFIG_NUM_PREEMPT_PRIORITIES / CONFIG_NUM_COOP_PRIORITIES | k_sleep() / k_msleep() / k_usleep() | NRF_ERROR_INVALID_PARAM（nRF54 引脚/通道与旧型号不同） | `nrfjprog --ids` | R06-001-nrf54-porting-scheduling-S3-6604 |
| 快照 4（调度与实时性） | P0/P1/P2 端口（nRF54L15 按封装可用） | CONFIG_THREAD_ANALYZER / CONFIG_THREAD_NAME / CONFIG_THREAD_STACK_INFO（按 NCS/Zephyr 版本） | k_thread_priority_set() | NRF_ERROR_NOT_SUPPORTED（nrfx 版本不支持 nRF54 外设） | `nrfjprog --recover` | R06-001-nrf54-porting-scheduling-S4-5485 |
| 快照 5（调度与实时性） | GPIO 复位后默认输入高阻（按 PS） | k_thread 优先级与状态（k_thread_priority_set/k_thread_state） | k_thread_abort() | 协作线程忙等阻塞所有低优先级线程 | `west --version` | R06-001-nrf54-porting-scheduling-S5-0952 |
| 快照 6（调度与实时性） | GPIOTE 输入/输出通道引脚 | GRTC 超时与 tick 源 | k_thread_stack_space_get() | 线程优先级设置非法触发断言 | `west build -b nrf54l15dk/nrf54l15/cpuapp -p` | R06-001-nrf54-porting-scheduling-S6-3866 |
| 快照 7（调度与实时性） | SWDIO/SWCLK 调试与 RESET 引脚（按 DK） | POWER/CLOCK（System ON Idle/System OFF 与唤醒） | k_thread_runtime_stats_get() | 抢占线程栈不足导致内核栈检查失败 | `west build -t menuconfig` | R06-001-nrf54-porting-scheduling-S7-7701 |
| 快照 8（调度与实时性） | 普通 GPIO 线程心跳/切换测试点（DK 排针） | Zephyr Kconfig：CONFIG_SYS_CLOCK_TICKS_PER_SEC / CONFIG_TIMESLICING / CONFIG_NUM_PREEMPT_PRIORITIES / CONFIG_NUM_COOP_PRIORITIES | k_timer_start() / k_timer_status_sync() | k_sleep 时间与 CONFIG_SYS_CLOCK_TICKS_PER_SEC 解析不符导致周期偏差 | `west flash --runner nrfjprog` | R06-001-nrf54-porting-scheduling-S8-2777 |
| 快照 9（调度与实时性） | RTT 日志（Zephyr console/RTT，thread analyzer 输出） | CONFIG_THREAD_ANALYZER / CONFIG_THREAD_NAME / CONFIG_THREAD_STACK_INFO（按 NCS/Zephyr 版本） | k_work_submit() | 低功耗节拍/Tickless 配置与定时唤醒未验证导致休眠过长或过短 | `nrfjprog --ids` | R06-001-nrf54-porting-scheduling-S9-5670 |
| 快照 10（调度与实时性） | SWD 调试（J-Link） | k_thread 优先级与状态（k_thread_priority_set/k_thread_state） | k_sched_lock() / k_sched_unlock() | NRF_ERROR_INVALID_PARAM（nRF54 引脚/通道与旧型号不同） | `nrfjprog --recover` | R06-001-nrf54-porting-scheduling-S10-5118 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `PERIOD=6ms JITTER=116us LOAD=34% SWITCH=6us DL=0x12` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-001-V515 |
| V2 | `PERIOD=16ms JITTER=50us LOAD=10% SWITCH=3us DL=0x22` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-001-V668 |
| V3 | `PERIOD=50ms JITTER=46us LOAD=7% SWITCH=27us DL=0x56` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-001-V025 |
| V4 | `PERIOD=46ms JITTER=23us LOAD=31% SWITCH=18us DL=0xB8` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-001-V594 |
| V5 | `PERIOD=23ms JITTER=47us LOAD=22% SWITCH=14us DL=0x79` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-001-V081 |
| V6 | `PERIOD=47ms JITTER=118us LOAD=18% SWITCH=12us DL=0x3E` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-001-V642 |
| V7 | `PERIOD=18ms JITTER=134us LOAD=46% SWITCH=26us DL=0x53` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-001-V665 |
| V8 | `PERIOD=34ms JITTER=32us LOAD=90% SWITCH=24us DL=0xA3` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-001-V156 |
| V9 | `PERIOD=32ms JITTER=106us LOAD=88% SWITCH=30us DL=0x05` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-001-V268 |
| V10 | `PERIOD=6ms JITTER=94us LOAD=34% SWITCH=11us DL=0x51` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-001-V733 |

## 来源与口径

- Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）
- Nordic nRF54L15 Product Specification（GPIO/GPIOTE/DPPIC/GRTC/TIMER/POWER/CLOCK，2026-12 核验）
- Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4
- nRF Connect SDK v3.0.x / nrfx 3.10 nRF54L15 驱动与 Devicetree 绑定

- 口径说明（R06-001-nrf54-porting-scheduling）：适用 nRF54L15（QFN/USB），主题「Zephyr 协作/抢占线程优先级」，域 调度与实时性 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-002（同系列同表型）](./r06-nrf54-porting-002.md)
- [上一轮同类速查表 R05](./r05-nrf54-porting-001.md)
