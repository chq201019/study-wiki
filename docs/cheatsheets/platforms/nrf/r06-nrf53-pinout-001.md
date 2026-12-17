---
title: "nRF5340 引脚映射速查表：调度追踪与运行统计（nRF5340-DK · R06-001）"
description: "nRF5340 引脚映射速查表：调度追踪与运行统计；适用 nRF5340-DK 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/引脚映射"
  - "series/nrf53"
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
series: "nrf53"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "nRF5340 / nRF5340-DK / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x"
sources:
  - "Nordic nRF5340 Product Specification v1.8（GPIO/GPIOTE/DPPIC/TIMER/RTC/POWER/CLOCK）"
  - "Nordic nRF5340 DK Hardware Guide（P0–P1 排针映射）"
  - "nRF Connect SDK v3.0.x / nrfx 3.10 GPIOTE/DPPIC/TIMER/RTC API 文档"
  - "Nordic nRF5340 Errata 与 PCN（2026-12 核验）"
---

# nRF5340 引脚映射速查表：调度追踪与运行统计（nRF5340-DK · R06-001）

> **适用型号/版本**：nRF5340（代表：nRF5340-DK）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-001 ｜ **本页**：R06-001-nrf53-pinout-scheduling

## 适用范围与版本

- 适用型号：nRF5340-DK（本页 R06-001-nrf53-pinout-scheduling）
- 芯片/内核：应用核 Cortex-M33 128 MHz（TrustZone + FPU/DSP）+ 网络核 Cortex-M33 64 MHz（本页 R06-001-nrf53-pinout-scheduling）
- 存储与 SDK：应用核 1 MB Flash/512 KB RAM；网络核 256 KB Flash/64 KB RAM；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x（本页 R06-001-nrf53-pinout-scheduling）
- 文档版本：nRF5340 Product Specification v1.8 / nRF5340 Errata（本页 R06-001-nrf53-pinout-scheduling）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 调度与实时性：调度追踪与运行统计（本页 R06-001-nrf53-pinout-scheduling）
- 能力口径：nRF5340 的 调度与实时性 口径：Zephyr RTOS（nRF Connect SDK v3.0.x，应用核 cpuapp + 网络核 cpunet 分别构建）；应用核与网络核各自 Cortex-M33 NVIC（优先级位数按 Zephyr DTS arm,num-irq-priority-bits 与 PS 核对）；Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC（按 app/net 核 defconfig 核对）；双核各有时钟与 RTC/TIMER 域；应用核与网络核各自 WDT + Zephyr wdt 驱动（按核配置）；时钟基线 HFCLK 64 MHz + LFCLK 32.768 kHz；双核各自时钟域（本页 R06-001-nrf53-pinout-scheduling）
- 表型/平台组：引脚映射（nrf / nrf53）（本页 R06-001-nrf53-pinout-scheduling）
- 核验日期：2026-12-17（本页 R06-001-nrf53-pinout-scheduling）
- 本页编号：R06-001-nrf53-pinout-scheduling

## 12 个核心要点

1. **主题定位与适用范围｜调度追踪与运行统计**：nRF5340（适用 nRF5340-DK）运用 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x，本页聚焦「调度追踪与运行统计」（调度与实时性，核心关键词 调度），核验日期 2026-12-17，本篇编号 R06-001-nrf53-pinout-scheduling；同页交叉复核 RTOS、中断优先级、时钟、看门狗与调度五类实时主题的引脚/调试、控制器/寄存器、API/命令、错误与边界；硬件与 SDK/RTOS 版本以 nRF5340 Product Specification v1.8 与页首为准（本篇 R06-001-nrf53-pinout-scheduling）。
2. **调度与实时性 实例与能力口径**：为双核非对称多处理：应用核运行用户 Zephyr 线程调度，网络核运行无线协议栈独立调度；两核负载与实时性分别评估，跨核通信走 ipc_service/MBOX，调度延迟测量需按核区分（RTT/GPIO 心跳）； 本篇焦点资源 `RTT 日志（Zephyr console/RTT，thread analyzer 输出）` 与 `Zephyr Kconfig：CONFIG_SYS_CLOCK_TICKS_PER_SEC / CONFIG_TIMESLICING / CONFIG_NUM_PREEMPT_PRIORITIES / CONFIG_NUM_COOP_PRIORITIES` 用于「调度追踪与运行统计」的最小测试；nRF5340 的 调度与实时性 口径：Zephyr RTOS（nRF Connect SDK v3.0.x，应用核 cpuapp + 网络核 cpunet 分别构建）；应用核与网络核各自 Cortex-M33 NVIC（优先级位数按 Zephyr DTS arm,num-irq-priority-bits 与 PS 查验）；Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC（按 app/net 核 defconfig 查验）；双核各有时钟与 RTC/TIMER 域；应用核与网络核各自 WDT + Zephyr wdt 驱动（按核设置）；时钟基线 HFCLK 64 MHz + LFCLK 32.768 kHz；双核各自时钟域；同系列相邻型号或变体的 RTOS 支持、优先级位数与时钟/看门狗资源可能不同，禁止只凭引脚兼容套用初始化代码（本篇 R06-001-nrf53-pinout-scheduling）。
3. **引脚、调试接口与时钟/复位约束｜调度追踪与运行统计**：RTT 日志（Zephyr console/RTT，thread analyzer 输出）；SWD 调试（J-Link）；1.7–5.5 V 供电（按型号与稳压器模式）；GPIO 电平为 VDD（典型 3.0/3.3 V）；调试探针（SWD/JTAG/ISP/SBW）需共地并查验电平，复位/启动引脚不可被外设强拉，时钟晶振靠近芯片放置并查验负载电容与起振时间（本表 R06-001-nrf53-pinout-scheduling）。
4. **控制器/寄存器/接口设定顺序｜调度追踪与运行统计**：POWER/CLOCK（System ON Idle/System OFF 与唤醒）；Zephyr Kconfig：CONFIG_SYS_CLOCK_TICKS_PER_SEC / CONFIG_TIMESLICING / CONFIG_NUM_PREEMPT_PRIORITIES / CONFIG_NUM_COOP_PRIORITIES；CONFIG_THREAD_ANALYZER / CONFIG_THREAD_NAME / CONFIG_THREAD_STACK_INFO（按 NCS/Zephyr 版本）；按「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」顺序初始化并逐项回读状态；位域、复位值和保留位以 nRF5340 Product Specification v1.8 与 SDK 头文件复核（本篇 R06-001-nrf53-pinout-scheduling）。
5. **API/命令与工具链调用｜调度追踪与运行统计**：k_timer_start() / k_timer_status_sync()；k_work_submit()；代表性命令 `west build -t menuconfig`；以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 的返回值/错误码与日志判定每一步，阻塞调用设超时，ISR 只调用允许的 FromISR/中断安全 API，命令选项以相应版本 --help 与官方文档复核（本表 R06-001-nrf53-pinout-scheduling）。
6. **对照表、比对卡与示例向量采用方法**：主对照表给出 5 个场景行，比对卡记录 CONFIG_THREAD_ANALYZER / CONFIG_THREAD_NAME / CONFIG_THREAD_STACK_INFO（按 NCS/Zephyr 版本）、NRF_ERROR_NO_MEM（GPIOTE/DPPIC 通道耗尽） 与定位码，快照表列出 10 组引脚/寄存器/API/错误/命令组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）；按 R06-001-nrf53-pinout-scheduling 顺序先比对适用型号/版本，再做最小复现并回填实测数据（本表 R06-001-nrf53-pinout-scheduling）。
7. **五类实时主题交叉比对**：除本域 调度与实时性（调度）外，同页还需比对 RTOS 内核与并发（RTOS）：为双核 Cortex-M33（应用核 128 MHz + 网络核 64 MHz），Zephyr RTOS 在应用核（cpuapp）与网络核（cpunet）分别构建镜像，应用核运行用…；中断优先级与响应（中断优先级）：中断体系：应用核 Cortex-M33 NVIC：16 级优先级 + TrustZone（安全/非安全中断），网络核独立 NVIC，外设事件经 DPPIC（分布式可编程外设互连）连…；时钟树与定时源（时钟）：时钟：HFCLK 64 MHz + LFCLK 32.768 kHz，双核各自时钟域，HFCLK 64 MHz 可由内部 RC 或外部晶振提供，LFCLK 32.768 kHz 可…；看门狗与复位安全（看门狗）：看门狗：WDT 外设（32-bit 计数器，WDT_CRV 重载值、WDT_CONFIG 设定、WDT_RREN 通道使能、WDT_RR[n] 喂狗寄存器写入 0x6E524635…；这些主题共享时钟源、中断优先级、栈/堆、看门狗与调度周期，改一个分频、优先级或任务拆分时要同步回归其余主题并记录版本差异（本表 R06-001-nrf53-pinout-scheduling）。
8. **调试探针、仪器与接线/保护**：3.0–3.3V 电源与去耦（System OFF 唤醒实验注意电平）；nRF5340-DK 板载 J-Link（SWD 调试 + RTT 日志）或双核分别烧录；逻辑分析仪（GPIOTE/DPPIC 事件与中断引脚测量）；接线前比对电平（5V↔3.3V 电平转换/分压）、TX/RX 交叉、SWD/调试引脚保留、共地与去耦，示波器/逻辑分析仪探头接地夹最短，测中断/任务切换抖动时用 GPIO 翻转作为时间标记（本表 R06-001-nrf53-pinout-scheduling）。
9. **错误码与现场定位｜调度追踪与运行统计**：NRF_ERROR_NO_MEM（GPIOTE/DPPIC 通道耗尽）；协作线程忙等阻塞所有低优先级线程；线程优先级设置非法触发断言；先保留完整日志/错误码/复位原因/寄存器读回与时间戳，再对照 `CONFIG_THREAD_ANALYZER / CONFIG_THREAD_NAME / CONFIG_THREAD_STACK_INFO（按 NCS/Zephyr 版本）` 和 `west flash --runner nrfjprog` 的输出，区分供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗四类原因；修复后用同一最小用例回归（本篇 R06-001-nrf53-pinout-scheduling）。
10. **边界条件、版本与低功耗/安全约束**：nRF5340 的 Zephyr 调度分析：用 CONFIG_THREAD_ANALYZER/threads shell 命令查看各线程栈与 CPU 占用，用 GPIO 翻转 + 逻辑分析仪/RTT 时间戳测周期抖动；实时线程以免动态内存分配与长临界区（irq_lock 会关中断影响协议栈与定时）；低功耗场景查验睡眠模式、唤醒源、时钟关断、调试器漏电与看门狗计数，实时性结论需记录测试时长、CPU 频率、负载与温度；安全/量产场景禁用不必要调试接口与默认口令，升级 SDK 或手册版本后重新复验 CONFIG_THREAD_ANALYZER / CONFIG_THREAD_NAME / CONFIG_THREAD_STACK_INFO（按 NCS/Zephyr 版本） 与 NRF_ERROR_NO_MEM（GPIOTE/DPPIC 通道耗尽）（本表 R06-001-nrf53-pinout-scheduling）。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先复核 nRF5340 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例复验； 迁移前按「引脚/调试/电平 → 时钟/中断优先级 → RTOS API/寄存器 → 看门狗/错误码 → 调度/实时性回归」建立对照表，比对 nRF5340 与目标平台的 调度与实时性 能力口径，先跑通最小任务/中断/定时/看门狗用例，再逐项复验周期抖动、栈水位与低功耗；差异与复验清单见跨平台速查表入口（本篇 R06-001-nrf53-pinout-scheduling）。
12. **来源、核验日期与口径边界**：核验日期 2026-12-17，本表编号 R06-001-nrf53-pinout-scheduling；依据 nRF Connect SDK v3.0.x / nrfx 3.10 GPIOTE/DPPIC/TIMER/RTC API 文档 与 Nordic nRF5340 Errata 与 PCN（2026-12 核验），并对照 nRF5340 Product Specification v1.8 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 相应版本文档；未在官方手册/勘误/SDK/RTOS 文档核到的寄存器、优先级、超时、延迟或吞吐结论不得直接用于量产签核；实板测量须记录板卡版本、供电、时钟源、固件/SDK 版本、环境与仪器条件（本表 R06-001-nrf53-pinout-scheduling）。

## 对照表

| 功能/场景 | 引脚/调试/中断信号（本表焦点） | 复用/电平/时钟约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 调试/烧录引脚（调度追踪与运行统计） | RTT 日志（Zephyr console/RTT，thread analyzer 输出） | SWD/JTAG/ISP/SBW 与复位/BOOT 保留、共地与电平核对；nRF5340 的 Zephyr 调度分析：用 CONFIG_THREAD_ANALYZER/threads shell 命令查看各线程栈与 CPU 占用，用 GPIO 翻转 + 逻辑分析仪/RTT 时间戳测周期抖动 | 按 nRF5340 Product Specification v1.8 与 nRF5340-DK 核对；查 POWER/CLOCK（System ON Idle/System OFF 与唤醒） / NRF_ERROR_NO_MEM（GPIOTE/DPPIC 通道耗尽） |
| 中断/GPIO 输入引脚（调度追踪与运行统计） | SWD 调试（J-Link） | 边沿触发、上下拉、去抖与中断向量/优先级；实时线程避免动态内存分配与长临界区（irq_lock 会关中断影响协议栈与定时） | 按 nRF5340 Product Specification v1.8 与 nRF5340-DK 核对；查 Zephyr Kconfig：CONFIG_SYS_CLOCK_TICKS_PER_SEC / CONFIG_TIMESLICING / CONFIG_NUM_PREEMPT_PRIORITIES / CONFIG_NUM_COOP_PRIORITIES / 协作线程忙等阻塞所有低优先级线程 |
| 时钟/晶振/定时引脚（调度追踪与运行统计） | P0.00/P0.01（XL1/XL2 32.768 kHz 或 IO） | 主晶振/32 kHz/RTC 时钟、负载电容与 MCO/测试点；nRF5340 需分别评估应用核与网络核负载 | 按 nRF5340 Product Specification v1.8 与 nRF5340-DK 核对；查 CONFIG_THREAD_ANALYZER / CONFIG_THREAD_NAME / CONFIG_THREAD_STACK_INFO（按 NCS/Zephyr 版本） / 线程优先级设置非法触发断言 |
| 供电/去耦/电平引脚（调度追踪与运行统计） | P0.04–P0.07（普通 IO/DK LED 按键） | 3.3V/5V 电平转换、10uF+100nF 去耦与复位电路；nRF5340 的 Zephyr 调度分析：用 CONFIG_THREAD_ANALYZER/threads shell 命令查看各线程栈与 CPU 占用，用 GPIO 翻转 + 逻辑分析仪/RTT 时间戳测周期抖动 | 按 nRF5340 Product Specification v1.8 与 nRF5340-DK 核对；查 k_thread 优先级与状态（k_thread_priority_set/k_thread_state） / 抢占线程栈不足导致内核栈检查失败 |
| 测量/心跳/逻辑分析仪测试点（调度追踪与运行统计） | P0.09/P0.10（NFC 复用） | GPIO 翻转标记任务/中断时序，探头最短接地；实时线程避免动态内存分配与长临界区（irq_lock 会关中断影响协议栈与定时） | 按 nRF5340 Product Specification v1.8 与 nRF5340-DK 核对；查 TIMER/RTC 超时与 tick 源 / k_sleep 时间与 CONFIG_SYS_CLOCK_TICKS_PER_SEC 解析不符导致周期偏差 |

## 命令 / 代码片段

```c
// nRF Connect SDK v3.0.x (Zephyr) · nRF5340 · nRF5340-DK · R06-001
// 主题: 调度追踪与运行统计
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

联调 nRF5340（nRF5340-DK）的「调度追踪与运行统计」前，先读清 CONFIG_THREAD_ANALYZER / CONFIG_THREAD_NAME / CONFIG_THREAD_STACK_INFO（按 NCS/Zephyr 版本） 与 NRF_ERROR_NO_MEM（GPIOTE/DPPIC 通道耗尽） 的复用/时钟/优先级/供电约束，再执行代码片段与复验清单（本表 R06-001-nrf53-pinout-scheduling）。 迁移到同系列相邻型号或其他平台前，先复核 nRF5340 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例复验；宜先按适用范围与版本复核数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小复验；R06-001 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R06-001-nrf53-pinout-scheduling）。

## 易错点与边界条件

- NRF_ERROR_NO_MEM（GPIOTE/DPPIC 通道耗尽）（本篇 R06-001-nrf53-pinout-scheduling 观察项）。
- 协作线程忙等阻塞所有低优先级线程（本表 R06-001-nrf53-pinout-scheduling 观察项）。
- 线程优先级设置非法触发断言（本篇 R06-001-nrf53-pinout-scheduling 观察项）。
- 设置边界：CONFIG_THREAD_ANALYZER / CONFIG_THREAD_NAME / CONFIG_THREAD_STACK_INFO（按 NCS/Zephyr 版本） 与 NRF_ERROR_NO_MEM（GPIOTE/DPPIC 通道耗尽） 不可直接照搬其他型号/RTOS 版本的优先级、时钟、栈或看门狗设置，需按 nRF5340 Product Specification v1.8 对照复位值与保留位（本篇 R06-001-nrf53-pinout-scheduling）。
- 版本边界：R06-001-nrf53-pinout-scheduling 以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为基线；寄存器/API/命令/RTOS 设置在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本篇 R06-001-nrf53-pinout-scheduling）。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 nRF5340 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例验证；本页 R06-001-nrf53-pinout-scheduling 迁移前先核对「调度追踪与运行统计」涉及的 RTOS/中断优先级/时钟/看门狗/调度引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 CONFIG_THREAD_ANALYZER / CONFIG_THREAD_NAME / CONFIG_THREAD_STACK_INFO（按 NCS/Zephyr 版本） 与 NRF_ERROR_NO_MEM（GPIOTE/DPPIC 通道耗尽）），先跑最小任务/中断/定时/看门狗与日志验证，再逐项验证周期抖动、栈水位与低功耗；差异对照见相关跨平台速查表。

## R06 RTOS/中断/时钟实作任务单（R06-001）

- 任务 A（nRF5340-DK）：围绕「调度追踪与运行统计」在 CONFIG_THREAD_ANALYZER / CONFIG_THREAD_NAME / CONFIG_THREAD_STACK_INFO（按 NCS/Zephyr 版本） 上搭建最小测试，记录 `nrfjprog --recover` 的输出，并比对 `CONFIG_THREAD_ANALYZER / CONFIG_THREAD_NAME / CONFIG_THREAD_STACK_INFO（按 NCS/Zephyr 版本）` 的读回值（R06-001-nrf53-pinout-scheduling）。
- 任务 B：以 NRF_ERROR_NO_MEM（GPIOTE/DPPIC 通道耗尽） 作交叉查验，对照 `k_thread 优先级与状态（k_thread_priority_set/k_thread_state）` 与 `P0.11–P0.16（GPIOTE/普通 IO）` 查验时钟/电平/中断优先级/看门狗状态标志，记录 R06-001 实测数据与日志（R06-001-nrf53-pinout-scheduling）。
- 任务 C：构造「NRF_ERROR_INVALID_PARAM（应用核/网络核引脚与通道范围不同）」边界场景，按本篇定位步骤排查并用 `west build -b nrf5340dk/nrf5340/cpuapp -p` 复验，保留修改前后寄存器/日志/波形截图（R06-001-nrf53-pinout-scheduling）。
- 验收记录：型号 nRF5340-DK｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF5340 Product Specification v1.8｜主题：调度与实时性（交叉五类）｜R06-001｜本表 R06-001-nrf53-pinout-scheduling｜核验人/日期：______。

```bash
# R06-001 复核命令单 | nRF5340 | nRF5340-DK
# 主题: 调度追踪与运行统计 | 域: 调度与实时性 | 焦点: CONFIG_THREAD_ANALYZER / CONFIG_THREAD_NAME / CONFIG_THREAD_STACK_INFO（按 NCS/Zephyr 版本）
west flash --runner nrfjprog
nrfjprog --ids
nrfjprog --recover
west --version
echo 'verify R06-001 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | SWD 调试（J-Link）；P0.04–P0.07（普通 IO/DK LED 按键） | POWER/CLOCK（System ON Idle/System OFF 与唤醒） / RTT 日志（Zephyr console/RTT，thread analyzer 输出） 的复用、电平、调试口与时钟约束 | R06-001-P719 |
| RTOS/中断/时钟配置（示例） | 优先级示例 5；tick 示例 11 ms；超时示例 682 ms | Zephyr Kconfig：CONFIG_SYS_CLOCK_TICKS_PER_SEC / CONFIG_TIMESLICING / CONFIG_NUM_PREEMPT_PRIORITIES / CONFIG_NUM_COOP_PRIORITIES / k_thread 优先级与状态（k_thread_priority_set/k_thread_state）；示例位域 0x5A，按 nRF5340 Product Specification v1.8 读回 | R06-001-R974 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 1641 ms；栈/队列深度示例 12 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-001-T525 |
| 保护/恢复与错误项 | 错误示例：k_sleep 时间与 CONFIG_SYS_CLOCK_TICKS_PER_SEC 解析不符导致周期偏差；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-001-E446 |
| 复核命令与证据 | `nrfjprog --recover` | nRF5340-DK；保留日志/波形/寄存器读回与版本 | R06-001-C729 |

- 本页核对顺序：SWD 调试（J-Link） → Zephyr Kconfig：CONFIG_SYS_CLOCK_TICKS_PER_SEC / CONFIG_TIMESLICING / CONFIG_NUM_PREEMPT_PRIORITIES / CONFIG_NUM_COOP_PRIORITIES → k_sleep 时间与 CONFIG_SYS_CLOCK_TICKS_PER_SEC 解析不符导致周期偏差 → `nrfjprog --recover`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-001-nrf53-pinout-scheduling）。
- 本页唯一编号：R06-001-nrf53-pinout-scheduling-9653；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 RTT 日志（Zephyr console/RTT，thread analyzer 输出）（本页 R06-001-nrf53-pinout-scheduling）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（调度与实时性） | 普通 GPIO 线程心跳/切换测试点（DK 排针） | k_thread 优先级与状态（k_thread_priority_set/k_thread_state） | k_thread_runtime_stats_get() | 线程优先级设置非法触发断言 | `nrfjprog --recover` | R06-001-nrf53-pinout-scheduling-S1-4174 |
| 快照 2（调度与实时性） | RTT 日志（Zephyr console/RTT，thread analyzer 输出） | TIMER/RTC 超时与 tick 源 | k_timer_start() / k_timer_status_sync() | 抢占线程栈不足导致内核栈检查失败 | `west --version` | R06-001-nrf53-pinout-scheduling-S2-7482 |
| 快照 3（调度与实时性） | SWD 调试（J-Link） | POWER/CLOCK（System ON Idle/System OFF 与唤醒） | k_work_submit() | k_sleep 时间与 CONFIG_SYS_CLOCK_TICKS_PER_SEC 解析不符导致周期偏差 | `west build -b nrf5340dk/nrf5340/cpuapp -p` | R06-001-nrf53-pinout-scheduling-S3-0598 |
| 快照 4（调度与实时性） | P0.00/P0.01（XL1/XL2 32.768 kHz 或 IO） | Zephyr Kconfig：CONFIG_SYS_CLOCK_TICKS_PER_SEC / CONFIG_TIMESLICING / CONFIG_NUM_PREEMPT_PRIORITIES / CONFIG_NUM_COOP_PRIORITIES | k_sched_lock() / k_sched_unlock() | 低功耗节拍/Tickless 配置与定时唤醒未验证导致休眠过长或过短 | `west build -t menuconfig` | R06-001-nrf53-pinout-scheduling-S4-4758 |
| 快照 5（调度与实时性） | P0.04–P0.07（普通 IO/DK LED 按键） | CONFIG_THREAD_ANALYZER / CONFIG_THREAD_NAME / CONFIG_THREAD_STACK_INFO（按 NCS/Zephyr 版本） | shell_command 注册（threads/kernel 命令，按 NCS 配置） | NRF_ERROR_INVALID_PARAM（应用核/网络核引脚与通道范围不同） | `west flash --runner nrfjprog` | R06-001-nrf53-pinout-scheduling-S5-0368 |
| 快照 6（调度与实时性） | P0.09/P0.10（NFC 复用） | k_thread 优先级与状态（k_thread_priority_set/k_thread_state） | k_sleep() / k_msleep() / k_usleep() | NRF_ERROR_NO_MEM（GPIOTE/DPPIC 通道耗尽） | `nrfjprog --ids` | R06-001-nrf53-pinout-scheduling-S6-1084 |
| 快照 7（调度与实时性） | P0.11–P0.16（GPIOTE/普通 IO） | TIMER/RTC 超时与 tick 源 | k_thread_priority_set() | 协作线程忙等阻塞所有低优先级线程 | `nrfjprog --recover` | R06-001-nrf53-pinout-scheduling-S7-6291 |
| 快照 8（调度与实时性） | P0.18（RESET 复用） | POWER/CLOCK（System ON Idle/System OFF 与唤醒） | k_thread_abort() | 线程优先级设置非法触发断言 | `west --version` | R06-001-nrf53-pinout-scheduling-S8-4178 |
| 快照 9（调度与实时性） | 普通 GPIO 线程心跳/切换测试点（DK 排针） | Zephyr Kconfig：CONFIG_SYS_CLOCK_TICKS_PER_SEC / CONFIG_TIMESLICING / CONFIG_NUM_PREEMPT_PRIORITIES / CONFIG_NUM_COOP_PRIORITIES | k_thread_stack_space_get() | 抢占线程栈不足导致内核栈检查失败 | `west build -b nrf5340dk/nrf5340/cpuapp -p` | R06-001-nrf53-pinout-scheduling-S9-1463 |
| 快照 10（调度与实时性） | RTT 日志（Zephyr console/RTT，thread analyzer 输出） | CONFIG_THREAD_ANALYZER / CONFIG_THREAD_NAME / CONFIG_THREAD_STACK_INFO（按 NCS/Zephyr 版本） | k_thread_runtime_stats_get() | k_sleep 时间与 CONFIG_SYS_CLOCK_TICKS_PER_SEC 解析不符导致周期偏差 | `west build -t menuconfig` | R06-001-nrf53-pinout-scheduling-S10-5721 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `PERIOD=37ms JITTER=65us LOAD=39% SWITCH=19us DL=0xED` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-001-V440 |
| V2 | `PERIOD=15ms JITTER=55us LOAD=53% SWITCH=20us DL=0xF6` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-001-V644 |
| V3 | `PERIOD=5ms JITTER=189us LOAD=54% SWITCH=17us DL=0x38` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-001-V373 |
| V4 | `PERIOD=39ms JITTER=60us LOAD=51% SWITCH=27us DL=0x57` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-001-V511 |
| V5 | `PERIOD=10ms JITTER=197us LOAD=31% SWITCH=10us DL=0xFA` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-001-V263 |
| V6 | `PERIOD=47ms JITTER=17us LOAD=14% SWITCH=8us DL=0x2A` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-001-V552 |
| V7 | `PERIOD=17ms JITTER=150us LOAD=72% SWITCH=2us DL=0xDF` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-001-V548 |
| V8 | `PERIOD=50ms JITTER=148us LOAD=6% SWITCH=15us DL=0xDD` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-001-V086 |
| V9 | `PERIOD=48ms JITTER=182us LOAD=49% SWITCH=21us DL=0xED` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-001-V778 |
| V10 | `PERIOD=32ms JITTER=165us LOAD=55% SWITCH=8us DL=0x3E` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-001-V567 |

## 来源与口径

- Nordic nRF5340 Product Specification v1.8（GPIO/GPIOTE/DPPIC/TIMER/RTC/POWER/CLOCK）
- Nordic nRF5340 DK Hardware Guide（P0–P1 排针映射）
- nRF Connect SDK v3.0.x / nrfx 3.10 GPIOTE/DPPIC/TIMER/RTC API 文档
- Nordic nRF5340 Errata 与 PCN（2026-12 核验）

- 口径说明（R06-001-nrf53-pinout-scheduling）：适用 nRF5340-DK，主题「调度追踪与运行统计」，域 调度与实时性 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-002（同系列同表型）](./r06-nrf53-pinout-002.md)
- [上一轮同类速查表 R05](./r05-nrf53-pinout-001.md)
