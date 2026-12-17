---
title: "nRF52 引脚映射速查表：Zephyr 协作/抢占线程优先级（nRF52832-DK · R06-015）"
description: "nRF52 引脚映射速查表：Zephyr 协作/抢占线程优先级；适用 nRF52832-DK 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/引脚映射"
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
sheet_type: "引脚映射"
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

# nRF52 引脚映射速查表：Zephyr 协作/抢占线程优先级（nRF52832-DK · R06-015）

> **适用型号/版本**：nRF52（代表：nRF52832-DK）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-015 ｜ **本页**：R06-015-nrf52-pinout-scheduling

## 适用范围与版本

- 适用型号：nRF52832-DK（本页 R06-015-nrf52-pinout-scheduling）
- 芯片/内核：Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz）（本页 R06-015-nrf52-pinout-scheduling）
- 存储与 SDK：nRF52840 1 MB Flash/256 KB RAM；nRF52832 512 KB/64 KB；nRF52833 512 KB/128 KB；nRF52810 192 KB/24 KB；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）（本页 R06-015-nrf52-pinout-scheduling）
- 文档版本：nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata（本页 R06-015-nrf52-pinout-scheduling）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 调度与实时性：Zephyr 协作/抢占线程优先级（本页 R06-015-nrf52-pinout-scheduling）
- 能力口径：nRF52 的 调度与实时性 口径：Zephyr RTOS（nRF Connect SDK v3.0.x，线程/IPC/设备树）；Cortex-M4F NVIC 3 bit = 8 级优先级（Zephyr DTS arm,num-irq-priority-bits=3，数值越小越高）；Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC（按 board defconfig 核对，常见 100–1000 Hz）；RTC/TIMER 提供 tick 与超时；WDT（WDT_CRV/WDT_CONFIG，32.768 kHz 低频时钟 + 0x6E524635 重载魔数）+ Zephyr wdt 驱动；时钟基线 HFCLK 64 MHz（XOSC/RCO）+ LFCLK 32.768 kHz（LFXO/RC/合成）（本页 R06-015-nrf52-pinout-scheduling）
- 表型/平台组：引脚映射（nrf / nrf52）（本页 R06-015-nrf52-pinout-scheduling）
- 核验日期：2026-12-17（本页 R06-015-nrf52-pinout-scheduling）
- 本页编号：R06-015-nrf52-pinout-scheduling

## 12 个核心要点

1. **主题定位与适用范围｜Zephyr 协作/抢占线程优先级**：nRF52（适用 nRF52832-DK）运用 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x，本页聚焦「Zephyr 协作/抢占线程优先级」（调度与实时性，核心关键词 调度），核验日期 2026-12-17，本篇编号 R06-015-nrf52-pinout-scheduling；同页交叉查验 RTOS、中断优先级、时钟、看门狗与调度五类实时主题的引脚/调试、控制器/寄存器、API/命令、错误与边界；硬件与 SDK/RTOS 版本以 nRF52840 Product Specification v1.11 与页首为准（本篇 R06-015-nrf52-pinout-scheduling）。
2. **调度与实时性 实例与能力口径**：的 Zephyr 调度器区分协作线程（不可被抢占）与抢占线程（按优先级抢占），时间片由 CONFIG_TIMESLICING 控制；单核 Cortex-M4F，无 SMP；CPU 负载/线程栈用 Zephyr thread analyzer/stack info 或 GPIO 心跳测量； 本篇焦点资源 `P0.02（AIN0，SAADC 输入）` 与 `k_thread 优先级与状态（k_thread_priority_set/k_thread_state）` 用于「Zephyr 协作/抢占线程优先级」的最小复验；nRF52 的 调度与实时性 口径：Zephyr RTOS（nRF Connect SDK v3.0.x，线程/IPC/设备树）；Cortex-M4F NVIC 3 bit = 8 级优先级（Zephyr DTS arm,num-irq-priority-bits=3，数值越小越高）；Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC（按 board defconfig 查验，高发 100–1000 Hz）；RTC/TIMER 提供 tick 与超时；WDT（WDT_CRV/WDT_CONFIG，32.768 kHz 低频时钟 + 0x6E524635 重载魔数）+ Zephyr wdt 驱动；时钟基线 HFCLK 64 MHz（XOSC/RCO）+ LFCLK 32.768 kHz（LFXO/RC/合成）；同系列相邻型号或变体的 RTOS 支持、优先级位数与时钟/看门狗资源可能不同，禁止只凭引脚兼容套用初始化代码（本篇 R06-015-nrf52-pinout-scheduling）。
3. **引脚、调试接口与时钟/复位约束｜Zephyr 协作/抢占线程优先级**：P0.02（AIN0，SAADC 输入）；P0.05–P0.08（GPIOTE/普通 IO）；1.7–3.6 V（nRF52840 支持 1.7–5.5 V 经高压稳压器；GPIO 电平为 VDD）；调试探针（SWD/JTAG/ISP/SBW）需共地并复核电平，复位/启动引脚不可被外设强拉，时钟晶振靠近芯片放置并复核负载电容与起振时间（本表 R06-015-nrf52-pinout-scheduling）。
4. **控制器/寄存器/接口设置顺序｜Zephyr 协作/抢占线程优先级**：CONFIG_THREAD_ANALYZER / CONFIG_THREAD_NAME / CONFIG_THREAD_STACK_INFO（按 NCS/Zephyr 版本）；k_thread 优先级与状态（k_thread_priority_set/k_thread_state）；TIMER/RTC 超时与 tick 源；按「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」顺序初始化并逐项回读状态；位域、复位值和保留位以 nRF52840 Product Specification v1.11 与 SDK 头文件查验（本表 R06-015-nrf52-pinout-scheduling）。
5. **API/命令与工具链调用｜Zephyr 协作/抢占线程优先级**：k_sleep() / k_msleep() / k_usleep()；k_thread_priority_set()；代表性命令 `west flash --runner nrfjprog`；以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 的返回值/错误码与日志判定每一步，阻塞调用设超时，ISR 只调用允许的 FromISR/中断安全 API，命令选项以相应版本 --help 与官方文档比对（本表 R06-015-nrf52-pinout-scheduling）。
6. **对照表、比对卡与示例向量采用方法**：主对照表给出 5 个场景行，比对卡记录 P0.02（AIN0，SAADC 输入）、线程优先级设置非法触发断言 与定位码，快照表列出 10 组引脚/寄存器/API/错误/命令组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）；按 R06-015-nrf52-pinout-scheduling 顺序先比对适用型号/版本，再做最小复现并回填实测数据（本篇 R06-015-nrf52-pinout-scheduling）。
7. **五类实时主题交叉复核**：除本域 调度与实时性（调度）外，同页还需复核 RTOS 内核与并发（RTOS）：在 nRF Connect SDK v3.0.x 下采用 Zephyr RTOS：线程由 k_thread_create/K_THREAD_DEFINE 创建，k_sem/k_mu…；中断优先级与响应（中断优先级）：中断体系：Cortex-M4F NVIC：16 级优先级（3 bit 实现，部分位固定），GPIO 经 GPIOTE 产生中断（EVENTS_IN/EVENTS_PORT），GPI…；时钟树与定时源（时钟）：时钟：HFCLK 64 MHz（XOSC/RCO）+ LFCLK 32.768 kHz（LFXO/RC/合成），HFCLK 64 MHz 可由内部 RC 或外部晶振提供，LFCLK…；看门狗与复位安全（看门狗）：看门狗：WDT 外设（32-bit 计数器，WDT_CRV 重载值、WDT_CONFIG 设置、WDT_RREN 通道使能、WDT_RR[n] 喂狗寄存器写入 0x6E524635…；这些主题共享时钟源、中断优先级、栈/堆、看门狗与调度周期，改一个分频、优先级或任务拆分时要同步回归其余主题并记录版本差异（本表 R06-015-nrf52-pinout-scheduling）。
8. **调试探针、仪器与接线/保护**：逻辑分析仪（GPIOTE/PPI 事件与中断引脚测量）；GPIO 翻转测量点（DK 排针普通 GPIO，避开 NFC/晶振引脚）；按键 + LED 实验（DK 板载按键/LED 或外接普通 GPIO）；接线前复核电平（5V↔3.3V 电平转换/分压）、TX/RX 交叉、SWD/调试引脚保留、共地与去耦，示波器/逻辑分析仪探头接地夹最短，测中断/任务切换抖动时用 GPIO 翻转作为时间标记（本篇 R06-015-nrf52-pinout-scheduling）。
9. **错误码与现场定位｜Zephyr 协作/抢占线程优先级**：抢占线程栈不足导致内核栈核对失败；k_sleep 时间与 CONFIG_SYS_CLOCK_TICKS_PER_SEC 解析不符导致周期偏差；低功耗节拍/Tickless 设定与定时唤醒未测试导致休眠过长或过短；先保留完整日志/错误码/复位原因/寄存器读回与时间戳，再对照 `TIMER/RTC 超时与 tick 源` 和 `nrfjprog --ids` 的输出，区分供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗四类原因；修复后用同一最小用例回归（本表 R06-015-nrf52-pinout-scheduling）。
10. **边界条件、版本与低功耗/安全约束**：nRF52 的 Zephyr 调度分析：用 CONFIG_THREAD_ANALYZER/threads shell 命令查看各线程栈与 CPU 占用，用 GPIO 翻转 + 逻辑分析仪/RTT 时间戳测周期抖动；实时线程防止动态内存分配与长临界区（irq_lock 会关中断影响协议栈与定时）；低功耗场景复核睡眠模式、唤醒源、时钟关断、调试器漏电与看门狗计数，实时性结论需记录测试时长、CPU 频率、负载与温度；安全/量产场景禁用不必要调试接口与默认口令，升级 SDK 或手册版本后重新测试 P0.02（AIN0，SAADC 输入） 与 线程优先级设置非法触发断言（本表 R06-015-nrf52-pinout-scheduling）。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先查验 nRF52 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例测试； 迁移前按「引脚/调试/电平 → 时钟/中断优先级 → RTOS API/寄存器 → 看门狗/错误码 → 调度/实时性回归」建立对照表，比对 nRF52 与目标平台的 调度与实时性 能力口径，先跑通最小任务/中断/定时/看门狗用例，再逐项测试周期抖动、栈水位与低功耗；差异与测试清单见跨平台速查表入口（本篇 R06-015-nrf52-pinout-scheduling）。
12. **来源、核验日期与口径边界**：核验日期 2026-12-17，本表编号 R06-015-nrf52-pinout-scheduling；依据 Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4 与 nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档，并对照 nRF52840 Product Specification v1.11 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 相应版本文档；未在官方手册/勘误/SDK/RTOS 文档核到的寄存器、优先级、超时、延迟或吞吐结论不得直接用于量产签核；实板测量须记录板卡版本、供电、时钟源、固件/SDK 版本、环境与仪器条件（本表 R06-015-nrf52-pinout-scheduling）。

## 对照表

| 功能/场景 | 引脚/调试/中断信号（本表焦点） | 复用/电平/时钟约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 调试/烧录引脚（Zephyr 协作/抢占线程优先级） | P0.02（AIN0，SAADC 输入） | SWD/JTAG/ISP/SBW 与复位/BOOT 保留、共地与电平核对；nRF52 的 Zephyr 调度分析：用 CONFIG_THREAD_ANALYZER/threads shell 命令查看各线程栈与 CPU 占用，用 GPIO 翻转 + 逻辑分析仪/RTT 时间戳测周期抖动 | 按 nRF52840 Product Specification v1.11 与 nRF52832-DK 核对；查 CONFIG_THREAD_ANALYZER / CONFIG_THREAD_NAME / CONFIG_THREAD_STACK_INFO（按 NCS/Zephyr 版本） / 抢占线程栈不足导致内核栈检查失败 |
| 中断/GPIO 输入引脚（Zephyr 协作/抢占线程优先级） | P0.05–P0.08（GPIOTE/普通 IO） | 边沿触发、上下拉、去抖与中断向量/优先级；实时线程避免动态内存分配与长临界区（irq_lock 会关中断影响协议栈与定时） | 按 nRF52840 Product Specification v1.11 与 nRF52832-DK 核对；查 k_thread 优先级与状态（k_thread_priority_set/k_thread_state） / k_sleep 时间与 CONFIG_SYS_CLOCK_TICKS_PER_SEC 解析不符导致周期偏差 |
| 时钟/晶振/定时引脚（Zephyr 协作/抢占线程优先级） | P0.09/P0.10（NFC1/NFC2，默认 NFC 复用，需 UICR 关闭） | 主晶振/32 kHz/RTC 时钟、负载电容与 MCO/测试点；单核场景重点关注高优先级线程与低功耗 idle | 按 nRF52840 Product Specification v1.11 与 nRF52832-DK 核对；查 TIMER/RTC 超时与 tick 源 / 低功耗节拍/Tickless 配置与定时唤醒未验证导致休眠过长或过短 |
| 供电/去耦/电平引脚（Zephyr 协作/抢占线程优先级） | P0.11（按钮/普通 IO 常用） | 3.3V/5V 电平转换、10uF+100nF 去耦与复位电路；nRF52 的 Zephyr 调度分析：用 CONFIG_THREAD_ANALYZER/threads shell 命令查看各线程栈与 CPU 占用，用 GPIO 翻转 + 逻辑分析仪/RTT 时间戳测周期抖动 | 按 nRF52840 Product Specification v1.11 与 nRF52832-DK 核对；查 POWER/CLOCK（System ON Idle/System OFF 与唤醒） / NRF_ERROR_INVALID_PARAM（pin/通道号越界） |
| 测量/心跳/逻辑分析仪测试点（Zephyr 协作/抢占线程优先级） | 普通 GPIO 线程心跳/切换测试点（DK 排针） | GPIO 翻转标记任务/中断时序，探头最短接地；实时线程避免动态内存分配与长临界区（irq_lock 会关中断影响协议栈与定时） | 按 nRF52840 Product Specification v1.11 与 nRF52832-DK 核对；查 Zephyr Kconfig：CONFIG_SYS_CLOCK_TICKS_PER_SEC / CONFIG_TIMESLICING / CONFIG_NUM_PREEMPT_PRIORITIES / CONFIG_NUM_COOP_PRIORITIES / NRF_ERROR_INVALID_STATE（模块未初始化或重复初始化） |

## 命令 / 代码片段

```c
// nRF Connect SDK v3.0.x (Zephyr) · nRF52 · nRF52832-DK · R06-015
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

处理 nRF52（nRF52832-DK）的「Zephyr 协作/抢占线程优先级」时，把 P0.02（AIN0，SAADC 输入） 作为入口、线程优先级设置非法触发断言 作为交叉排查项，按对照表与代码片段做最小 RTOS/实时性联调（本表 R06-015-nrf52-pinout-scheduling）。 迁移到同系列相邻型号或其他平台前，先比对 nRF52 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例测试；宜先按适用范围与版本比对数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小测试；R06-015 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R06-015-nrf52-pinout-scheduling）。

## 易错点与边界条件

- 抢占线程栈不足导致内核栈排查失败（本篇 R06-015-nrf52-pinout-scheduling 观察项）。
- k_sleep 时间与 CONFIG_SYS_CLOCK_TICKS_PER_SEC 解析不符导致周期偏差（本篇 R06-015-nrf52-pinout-scheduling 观察项）。
- 低功耗节拍/Tickless 设定与定时唤醒未复验导致休眠过长或过短（本表 R06-015-nrf52-pinout-scheduling 观察项）。
- 电气边界：1.7–3.6 V（nRF52840 支持 1.7–5.5 V 经高压稳压器；GPIO 电平为 VDD），焦点 P0.02（AIN0，SAADC 输入） 的驱动能力、上下拉、耐压与复位/启动约束按本表数据手册复核，实板异常先断电量测再上电（本表 R06-015-nrf52-pinout-scheduling）。
- 版本边界：R06-015-nrf52-pinout-scheduling 以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为基线；寄存器/API/命令/RTOS 设置在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本表 R06-015-nrf52-pinout-scheduling）。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 nRF52 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例验证；本页 R06-015-nrf52-pinout-scheduling 迁移前先核对「Zephyr 协作/抢占线程优先级」涉及的 RTOS/中断优先级/时钟/看门狗/调度引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 P0.02（AIN0，SAADC 输入） 与 线程优先级设置非法触发断言），先跑最小任务/中断/定时/看门狗与日志验证，再逐项验证周期抖动、栈水位与低功耗；差异对照见相关跨平台速查表。

## R06 RTOS/中断/时钟实作任务单（R06-015）

- 任务 A（nRF52832-DK）：围绕「Zephyr 协作/抢占线程优先级」在 P0.02（AIN0，SAADC 输入） 上搭建最小复验，记录 `west --version` 的输出，并查验 `TIMER/RTC 超时与 tick 源` 的读回值（R06-015-nrf52-pinout-scheduling）。
- 任务 B：以 线程优先级设置非法触发断言 作交叉查验，对照 `POWER/CLOCK（System ON Idle/System OFF 与唤醒）` 与 `RTT 日志（Zephyr console/RTT，thread analyzer 输出）` 查验时钟/电平/中断优先级/看门狗状态标志，记录 R06-015 实测数据与日志（R06-015-nrf52-pinout-scheduling）。
- 任务 C：构造「线程优先级设置非法触发断言」边界场景，按本表定位步骤排查并用 `west build -t menuconfig` 复验，保留修改前后寄存器/日志/波形截图（R06-015-nrf52-pinout-scheduling）。
- 验收记录：型号 nRF52832-DK｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF52840 Product Specification v1.11｜主题：调度与实时性（交叉五类）｜R06-015｜本表 R06-015-nrf52-pinout-scheduling｜核验人/日期：______。

```bash
# R06-015 复核命令单 | nRF52 | nRF52832-DK
# 主题: Zephyr 协作/抢占线程优先级 | 域: 调度与实时性 | 焦点: P0.02（AIN0，SAADC 输入）
nrfjprog --ids
nrfjprog --recover
west --version
west build -b nrf52832dk/nrf52832 -p
echo 'verify R06-015 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | P0.05–P0.08（GPIOTE/普通 IO）；P0.11（按钮/普通 IO 常用） | CONFIG_THREAD_ANALYZER / CONFIG_THREAD_NAME / CONFIG_THREAD_STACK_INFO（按 NCS/Zephyr 版本） / P0.02（AIN0，SAADC 输入） 的复用、电平、调试口与时钟约束 | R06-015-P302 |
| RTOS/中断/时钟配置（示例） | 优先级示例 14；tick 示例 8 ms；超时示例 1790 ms | k_thread 优先级与状态（k_thread_priority_set/k_thread_state） / POWER/CLOCK（System ON Idle/System OFF 与唤醒）；示例位域 0x58，按 nRF52840 Product Specification v1.11 读回 | R06-015-R685 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 1469 ms；栈/队列深度示例 7 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-015-T162 |
| 保护/恢复与错误项 | 错误示例：NRF_ERROR_INVALID_STATE（模块未初始化或重复初始化）；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-015-E141 |
| 复核命令与证据 | `west --version` | nRF52832-DK；保留日志/波形/寄存器读回与版本 | R06-015-C913 |

- 本页核对顺序：P0.05–P0.08（GPIOTE/普通 IO） → k_thread 优先级与状态（k_thread_priority_set/k_thread_state） → NRF_ERROR_INVALID_STATE（模块未初始化或重复初始化） → `west --version`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-015-nrf52-pinout-scheduling）。
- 本页唯一编号：R06-015-nrf52-pinout-scheduling-6048；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 P0.02（AIN0，SAADC 输入）（本页 R06-015-nrf52-pinout-scheduling）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（调度与实时性） | P0.00/P0.01（XL1/XL2，32.768 kHz 晶振或普通 IO） | POWER/CLOCK（System ON Idle/System OFF 与唤醒） | shell_command 注册（threads/kernel 命令，按 NCS 配置） | 低功耗节拍/Tickless 配置与定时唤醒未验证导致休眠过长或过短 | `west --version` | R06-015-nrf52-pinout-scheduling-S1-6608 |
| 快照 2（调度与实时性） | P0.02（AIN0，SAADC 输入） | Zephyr Kconfig：CONFIG_SYS_CLOCK_TICKS_PER_SEC / CONFIG_TIMESLICING / CONFIG_NUM_PREEMPT_PRIORITIES / CONFIG_NUM_COOP_PRIORITIES | k_sleep() / k_msleep() / k_usleep() | NRF_ERROR_INVALID_PARAM（pin/通道号越界） | `west build -b nrf52832dk/nrf52832 -p` | R06-015-nrf52-pinout-scheduling-S2-6138 |
| 快照 3（调度与实时性） | P0.05–P0.08（GPIOTE/普通 IO） | CONFIG_THREAD_ANALYZER / CONFIG_THREAD_NAME / CONFIG_THREAD_STACK_INFO（按 NCS/Zephyr 版本） | k_thread_priority_set() | NRF_ERROR_INVALID_STATE（模块未初始化或重复初始化） | `west build -t menuconfig` | R06-015-nrf52-pinout-scheduling-S3-6652 |
| 快照 4（调度与实时性） | P0.09/P0.10（NFC1/NFC2，默认 NFC 复用，需 UICR 关闭） | k_thread 优先级与状态（k_thread_priority_set/k_thread_state） | k_thread_abort() | 协作线程忙等阻塞所有低优先级线程 | `west flash --runner nrfjprog` | R06-015-nrf52-pinout-scheduling-S4-6210 |
| 快照 5（调度与实时性） | P0.11（按钮/普通 IO 常用） | TIMER/RTC 超时与 tick 源 | k_thread_stack_space_get() | 线程优先级设置非法触发断言 | `nrfjprog --ids` | R06-015-nrf52-pinout-scheduling-S5-5517 |
| 快照 6（调度与实时性） | 普通 GPIO 线程心跳/切换测试点（DK 排针） | POWER/CLOCK（System ON Idle/System OFF 与唤醒） | k_thread_runtime_stats_get() | 抢占线程栈不足导致内核栈检查失败 | `nrfjprog --recover` | R06-015-nrf52-pinout-scheduling-S6-2880 |
| 快照 7（调度与实时性） | RTT 日志（Zephyr console/RTT，thread analyzer 输出） | Zephyr Kconfig：CONFIG_SYS_CLOCK_TICKS_PER_SEC / CONFIG_TIMESLICING / CONFIG_NUM_PREEMPT_PRIORITIES / CONFIG_NUM_COOP_PRIORITIES | k_timer_start() / k_timer_status_sync() | k_sleep 时间与 CONFIG_SYS_CLOCK_TICKS_PER_SEC 解析不符导致周期偏差 | `west --version` | R06-015-nrf52-pinout-scheduling-S7-6145 |
| 快照 8（调度与实时性） | SWD 调试（J-Link） | CONFIG_THREAD_ANALYZER / CONFIG_THREAD_NAME / CONFIG_THREAD_STACK_INFO（按 NCS/Zephyr 版本） | k_work_submit() | 低功耗节拍/Tickless 配置与定时唤醒未验证导致休眠过长或过短 | `west build -b nrf52832dk/nrf52832 -p` | R06-015-nrf52-pinout-scheduling-S8-4552 |
| 快照 9（调度与实时性） | P0.00/P0.01（XL1/XL2，32.768 kHz 晶振或普通 IO） | k_thread 优先级与状态（k_thread_priority_set/k_thread_state） | k_sched_lock() / k_sched_unlock() | NRF_ERROR_INVALID_PARAM（pin/通道号越界） | `west build -t menuconfig` | R06-015-nrf52-pinout-scheduling-S9-5300 |
| 快照 10（调度与实时性） | P0.02（AIN0，SAADC 输入） | TIMER/RTC 超时与 tick 源 | shell_command 注册（threads/kernel 命令，按 NCS 配置） | NRF_ERROR_INVALID_STATE（模块未初始化或重复初始化） | `west flash --runner nrfjprog` | R06-015-nrf52-pinout-scheduling-S10-4335 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `PERIOD=9ms JITTER=162us LOAD=51% SWITCH=17us DL=0xC1` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-015-V832 |
| V2 | `PERIOD=12ms JITTER=37us LOAD=81% SWITCH=12us DL=0x6B` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-015-V878 |
| V3 | `PERIOD=37ms JITTER=87us LOAD=46% SWITCH=25us DL=0x0A` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-015-V540 |
| V4 | `PERIOD=37ms JITTER=92us LOAD=59% SWITCH=26us DL=0x2F` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-015-V726 |
| V5 | `PERIOD=42ms JITTER=45us LOAD=90% SWITCH=14us DL=0x12` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-015-V789 |
| V6 | `PERIOD=45ms JITTER=86us LOAD=78% SWITCH=7us DL=0xFF` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-015-V655 |
| V7 | `PERIOD=36ms JITTER=64us LOAD=41% SWITCH=25us DL=0xF7` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-015-V163 |
| V8 | `PERIOD=14ms JITTER=77us LOAD=59% SWITCH=8us DL=0xCB` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-015-V746 |
| V9 | `PERIOD=27ms JITTER=115us LOAD=72% SWITCH=21us DL=0x06` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-015-V466 |
| V10 | `PERIOD=15ms JITTER=108us LOAD=55% SWITCH=4us DL=0x1A` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-015-V849 |

## 来源与口径

- Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）
- Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4
- nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档
- Nordic nRF52 系列 Errata 与 PCN（2026-12 核验）

- 口径说明（R06-015-nrf52-pinout-scheduling）：适用 nRF52832-DK，主题「Zephyr 协作/抢占线程优先级」，域 调度与实时性 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-016（同系列同表型）](./r06-nrf52-pinout-016.md)
- [上一轮同类速查表 R05](./r05-nrf52-pinout-015.md)
