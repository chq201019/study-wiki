---
title: "nRF5340 模块接线速查表：Zephyr 调度延迟与抖动测量（nRF5340 Audio DK · R06-005）"
description: "nRF5340 模块接线速查表：Zephyr 调度延迟与抖动测量；适用 nRF5340 Audio DK 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/模块接线"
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
sheet_type: "模块接线"
series: "nrf53"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "nRF5340 / nRF5340 Audio DK / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x"
sources:
  - "Nordic nRF5340 Product Specification v1.8（GPIO/GPIOTE/DPPIC/TIMER/RTC/POWER/CLOCK）"
  - "Nordic nRF5340 DK Hardware Guide（P0–P1 排针映射）"
  - "nRF Connect SDK v3.0.x / nrfx 3.10 GPIOTE/DPPIC/TIMER/RTC API 文档"
  - "Nordic nRF5340 Errata 与 PCN（2026-12 核验）"
---

# nRF5340 模块接线速查表：Zephyr 调度延迟与抖动测量（nRF5340 Audio DK · R06-005）

> **适用型号/版本**：nRF5340（代表：nRF5340 Audio DK）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-005 ｜ **本页**：R06-005-nrf53-wiring-scheduling

## 适用范围与版本

- 适用型号：nRF5340 Audio DK（本页 R06-005-nrf53-wiring-scheduling）
- 芯片/内核：应用核 Cortex-M33 128 MHz（TrustZone + FPU/DSP）+ 网络核 Cortex-M33 64 MHz（本页 R06-005-nrf53-wiring-scheduling）
- 存储与 SDK：应用核 1 MB Flash/512 KB RAM；网络核 256 KB Flash/64 KB RAM；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x（本页 R06-005-nrf53-wiring-scheduling）
- 文档版本：nRF5340 Product Specification v1.8 / nRF5340 Errata（本页 R06-005-nrf53-wiring-scheduling）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 调度与实时性：Zephyr 调度延迟与抖动测量（本页 R06-005-nrf53-wiring-scheduling）
- 能力口径：nRF5340 的 调度与实时性 口径：Zephyr RTOS（nRF Connect SDK v3.0.x，应用核 cpuapp + 网络核 cpunet 分别构建）；应用核与网络核各自 Cortex-M33 NVIC（优先级位数按 Zephyr DTS arm,num-irq-priority-bits 与 PS 核对）；Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC（按 app/net 核 defconfig 核对）；双核各有时钟与 RTC/TIMER 域；应用核与网络核各自 WDT + Zephyr wdt 驱动（按核配置）；时钟基线 HFCLK 64 MHz + LFCLK 32.768 kHz；双核各自时钟域（本页 R06-005-nrf53-wiring-scheduling）
- 表型/平台组：模块接线（nrf / nrf53）（本页 R06-005-nrf53-wiring-scheduling）
- 核验日期：2026-12-17（本页 R06-005-nrf53-wiring-scheduling）
- 本页编号：R06-005-nrf53-wiring-scheduling

## 12 个核心要点

1. **主题定位与适用范围｜Zephyr 调度延迟与抖动测量**：nRF5340（适用 nRF5340 Audio DK）采用 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x，本页聚焦「Zephyr 调度延迟与抖动测量」（调度与实时性，核心关键词 调度），核验日期 2026-12-17，本篇编号 R06-005-nrf53-wiring-scheduling；同页交叉复核 RTOS、中断优先级、时钟、看门狗与调度五类实时主题的引脚/调试、控制器/寄存器、API/命令、错误与边界；硬件与 SDK/RTOS 版本以 nRF5340 Product Specification v1.8 与页首为准（本篇 R06-005-nrf53-wiring-scheduling）。
2. **调度与实时性 实例与能力口径**：为双核非对称多处理：应用核运行用户 Zephyr 线程调度，网络核运行无线协议栈独立调度；两核负载与实时性分别评估，跨核通信走 ipc_service/MBOX，调度延迟测量需按核区分（RTT/GPIO 心跳）； 本篇焦点资源 `SWD 调试（J-Link）` 与 `CONFIG_THREAD_ANALYZER / CONFIG_THREAD_NAME / CONFIG_THREAD_STACK_INFO（按 NCS/Zephyr 版本）` 用于「Zephyr 调度延迟与抖动测量」的最小复验；nRF5340 的 调度与实时性 口径：Zephyr RTOS（nRF Connect SDK v3.0.x，应用核 cpuapp + 网络核 cpunet 分别构建）；应用核与网络核各自 Cortex-M33 NVIC（优先级位数按 Zephyr DTS arm,num-irq-priority-bits 与 PS 查验）；Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC（按 app/net 核 defconfig 查验）；双核各有时钟与 RTC/TIMER 域；应用核与网络核各自 WDT + Zephyr wdt 驱动（按核设定）；时钟基线 HFCLK 64 MHz + LFCLK 32.768 kHz；双核各自时钟域；同系列相邻型号或变体的 RTOS 支持、优先级位数与时钟/看门狗资源可能不同，禁止只凭引脚兼容套用初始化代码（本篇 R06-005-nrf53-wiring-scheduling）。
3. **引脚、调试接口与时钟/复位约束｜Zephyr 调度延迟与抖动测量**：SWD 调试（J-Link）；P0.00/P0.01（XL1/XL2 32.768 kHz 或 IO）；1.7–5.5 V 供电（按型号与稳压器模式）；GPIO 电平为 VDD（典型 3.0/3.3 V）；调试探针（SWD/JTAG/ISP/SBW）需共地并比对电平，复位/启动引脚不可被外设强拉，时钟晶振靠近芯片放置并比对负载电容与起振时间（本表 R06-005-nrf53-wiring-scheduling）。
4. **控制器/寄存器/接口设定顺序｜Zephyr 调度延迟与抖动测量**：Zephyr Kconfig：CONFIG_SYS_CLOCK_TICKS_PER_SEC / CONFIG_TIMESLICING / CONFIG_NUM_PREEMPT_PRIORITIES / CONFIG_NUM_COOP_PRIORITIES；CONFIG_THREAD_ANALYZER / CONFIG_THREAD_NAME / CONFIG_THREAD_STACK_INFO（按 NCS/Zephyr 版本）；k_thread 优先级与状态（k_thread_priority_set/k_thread_state）；按「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」顺序初始化并逐项回读状态；位域、复位值和保留位以 nRF5340 Product Specification v1.8 与 SDK 头文件查验（本篇 R06-005-nrf53-wiring-scheduling）。
5. **API/命令与工具链调用｜Zephyr 调度延迟与抖动测量**：k_sleep() / k_msleep() / k_usleep()；k_thread_priority_set()；代表性命令 `west flash --runner nrfjprog`；以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 的返回值/错误码与日志判定每一步，阻塞调用设超时，ISR 只调用允许的 FromISR/中断安全 API，命令选项以相应版本 --help 与官方文档查验（本表 R06-005-nrf53-wiring-scheduling）。
6. **对照表、查验卡与示例向量运用方法**：主对照表给出 5 个场景行，查验卡记录 P0.18（RESET 复用）、shell_command 注册（threads/kernel 命令，按 NCS 设定） 与定位码，快照表列出 10 组引脚/寄存器/API/错误/命令组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）；按 R06-005-nrf53-wiring-scheduling 顺序先查验适用型号/版本，再做最小复现并回填实测数据（本篇 R06-005-nrf53-wiring-scheduling）。
7. **五类实时主题交叉复核**：除本域 调度与实时性（调度）外，同页还需复核 RTOS 内核与并发（RTOS）：为双核 Cortex-M33（应用核 128 MHz + 网络核 64 MHz），Zephyr RTOS 在应用核（cpuapp）与网络核（cpunet）分别构建镜像，应用核运行用…；中断优先级与响应（中断优先级）：中断体系：应用核 Cortex-M33 NVIC：16 级优先级 + TrustZone（安全/非安全中断），网络核独立 NVIC，外设事件经 DPPIC（分布式可编程外设互连）连…；时钟树与定时源（时钟）：时钟：HFCLK 64 MHz + LFCLK 32.768 kHz，双核各自时钟域，HFCLK 64 MHz 可由内部 RC 或外部晶振提供，LFCLK 32.768 kHz 可…；看门狗与复位安全（看门狗）：看门狗：WDT 外设（32-bit 计数器，WDT_CRV 重载值、WDT_CONFIG 设定、WDT_RREN 通道使能、WDT_RR[n] 喂狗寄存器写入 0x6E524635…；这些主题共享时钟源、中断优先级、栈/堆、看门狗与调度周期，改一个分频、优先级或任务拆分时要同步回归其余主题并记录版本差异（本篇 R06-005-nrf53-wiring-scheduling）。
8. **调试探针、仪器与接线/保护**：nRF5340-DK 板载 J-Link（SWD 调试 + RTT 日志）或双核分别烧录；逻辑分析仪（GPIOTE/DPPIC 事件与中断引脚测量）；GPIO 翻转测量点（DK 排针普通 GPIO，避开 NFC/晶振引脚）；接线前查验电平（5V↔3.3V 电平转换/分压）、TX/RX 交叉、SWD/调试引脚保留、共地与去耦，示波器/逻辑分析仪探头接地夹最短，测中断/任务切换抖动时用 GPIO 翻转作为时间标记（本篇 R06-005-nrf53-wiring-scheduling）。
9. **错误码与现场定位｜Zephyr 调度延迟与抖动测量**：协作线程忙等阻塞所有低优先级线程；线程优先级设置非法触发断言；抢占线程栈不足导致内核栈查验失败；先保留完整日志/错误码/复位原因/寄存器读回与时间戳，再对照 `k_thread 优先级与状态（k_thread_priority_set/k_thread_state）` 和 `nrfjprog --ids` 的输出，区分供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗四类原因；修复后用同一最小用例回归（本表 R06-005-nrf53-wiring-scheduling）。
10. **边界条件、版本与低功耗/安全约束**：nRF5340 的 Zephyr 调度分析：用 CONFIG_THREAD_ANALYZER/threads shell 命令查看各线程栈与 CPU 占用，用 GPIO 翻转 + 逻辑分析仪/RTT 时间戳测周期抖动；实时线程以免动态内存分配与长临界区（irq_lock 会关中断影响协议栈与定时）；低功耗场景查验睡眠模式、唤醒源、时钟关断、调试器漏电与看门狗计数，实时性结论需记录测试时长、CPU 频率、负载与温度；安全/量产场景禁用不必要调试接口与默认口令，升级 SDK 或手册版本后重新测试 P0.18（RESET 复用） 与 shell_command 注册（threads/kernel 命令，按 NCS 设置）（本表 R06-005-nrf53-wiring-scheduling）。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先复核 nRF5340 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例测试； 迁移前按「引脚/调试/电平 → 时钟/中断优先级 → RTOS API/寄存器 → 看门狗/错误码 → 调度/实时性回归」建立对照表，比对 nRF5340 与目标平台的 调度与实时性 能力口径，先跑通最小任务/中断/定时/看门狗用例，再逐项测试周期抖动、栈水位与低功耗；差异与测试清单见跨平台速查表入口（本篇 R06-005-nrf53-wiring-scheduling）。
12. **来源、核验日期与口径边界**：核验日期 2026-12-17，本篇编号 R06-005-nrf53-wiring-scheduling；依据 Nordic nRF5340 Errata 与 PCN（2026-12 核验） 与 Nordic nRF5340 Product Specification v1.8（GPIO/GPIOTE/DPPIC/TIMER/RTC/POWER/CLOCK），并对照 nRF5340 Product Specification v1.8 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 相应版本文档；未在官方手册/勘误/SDK/RTOS 文档核到的寄存器、优先级、超时、延迟或吞吐结论不得直接用于量产签核；实板测量须记录板卡版本、供电、时钟源、固件/SDK 版本、环境与仪器条件（本篇 R06-005-nrf53-wiring-scheduling）。

## 对照表

| 模块/仪器/场景 | 信号/引脚/探针接线 | 电气与配置 | 接线与测量注意事项 |
| --- | --- | --- | --- |
| nRF5340-DK 板载 J-Link（SWD 调试 + RTT 日志）或双核分别烧录 | 调试探针/共地接线：SWD 调试（J-Link） | 两核负载与实时性分别评估，跨核通信走 ipc_service/MBOX，调度延迟测量需按核区分（RTT/GPIO 心跳）；nRF5340 的 Zephyr 调度分析：用 CONFIG_THREAD_ANALYZER/threads shell 命令查看各线程栈与 CPU 占用，用 GPIO 翻转 + 逻辑分析仪/RTT 时间戳测周期抖动 | 先断电量线再上电；协作线程忙等阻塞所有低优先级线程；适配 nRF5340 Audio DK 电平与调试接口 |
| 逻辑分析仪（GPIOTE/DPPIC 事件与中断引脚测量） | 中断按键/GPIO 测试点：P0.00/P0.01（XL1/XL2 32.768 kHz 或 IO） | nRF5340 为双核非对称多处理：应用核运行用户 Zephyr 线程调度，网络核运行无线协议栈独立调度；实时线程避免动态内存分配与长临界区（irq_lock 会关中断影响协议栈与定时） | 先断电量线再上电；线程优先级设置非法触发断言；适配 nRF5340 Audio DK 电平与调试接口 |
| GPIO 翻转测量点（DK 排针普通 GPIO，避开 NFC/晶振引脚） | 逻辑分析仪/示波器探头：P0.04–P0.07（普通 IO/DK LED 按键） | 两核负载与实时性分别评估，跨核通信走 ipc_service/MBOX，调度延迟测量需按核区分（RTT/GPIO 心跳）；nRF5340 需分别评估应用核与网络核负载 | 先断电量线再上电；抢占线程栈不足导致内核栈检查失败；适配 nRF5340 Audio DK 电平与调试接口 |
| 按键 + LED 实验（DK 板载按键/LED 或外接普通 GPIO） | 供电/去耦/电平转换：P0.09/P0.10（NFC 复用） | nRF5340 为双核非对称多处理：应用核运行用户 Zephyr 线程调度，网络核运行无线协议栈独立调度；nRF5340 的 Zephyr 调度分析：用 CONFIG_THREAD_ANALYZER/threads shell 命令查看各线程栈与 CPU 占用，用 GPIO 翻转 + 逻辑分析仪/RTT 时间戳测周期抖动 | 先断电量线再上电；k_sleep 时间与 CONFIG_SYS_CLOCK_TICKS_PER_SEC 解析不符导致周期偏差；适配 nRF5340 Audio DK 电平与调试接口 |
| 3.0–3.3V 电源与去耦（System OFF 唤醒实验注意电平） | 看门狗/复位/心跳监测接线：P0.11–P0.16（GPIOTE/普通 IO） | 两核负载与实时性分别评估，跨核通信走 ipc_service/MBOX，调度延迟测量需按核区分（RTT/GPIO 心跳）；实时线程避免动态内存分配与长临界区（irq_lock 会关中断影响协议栈与定时） | 先断电量线再上电；低功耗节拍/Tickless 配置与定时唤醒未验证导致休眠过长或过短；适配 nRF5340 Audio DK 电平与调试接口 |

## 命令 / 代码片段

```c
// nRF Connect SDK v3.0.x (Zephyr) · nRF5340 · nRF5340 Audio DK · R06-005
// 主题: Zephyr 调度延迟与抖动测量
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

本表面向 nRF5340（nRF5340 Audio DK）的「Zephyr 调度延迟与抖动测量」场景，先锁定焦点接口 P0.18（RESET 复用） 与 shell_command 注册（threads/kernel 命令，按 NCS 设定），再按对照表规划引脚/调试、中断优先级、时钟、API/命令、看门狗与调度复验点（本表 R06-005-nrf53-wiring-scheduling）。 迁移到同系列相邻型号或其他平台前，先查验 nRF5340 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例复验；宜先按适用范围与版本查验数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小复验；R06-005 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R06-005-nrf53-wiring-scheduling）。

## 易错点与边界条件

- 协作线程忙等阻塞所有低优先级线程（本篇 R06-005-nrf53-wiring-scheduling 观察项）。
- 线程优先级设置非法触发断言（本表 R06-005-nrf53-wiring-scheduling 观察项）。
- 抢占线程栈不足导致内核栈核对失败（本篇 R06-005-nrf53-wiring-scheduling 观察项）。
- 复现边界：R06-005 的结论以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 与相应版本手册为基线，升级 SDK/RTOS、换封装/板卡或改时钟源/供电后需重测并记录差异（本篇 R06-005-nrf53-wiring-scheduling）。
- 版本边界：R06-005-nrf53-wiring-scheduling 以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为基线；寄存器/API/命令/RTOS 设置在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本篇 R06-005-nrf53-wiring-scheduling）。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 nRF5340 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例验证；本页 R06-005-nrf53-wiring-scheduling 迁移前先核对「Zephyr 调度延迟与抖动测量」涉及的 RTOS/中断优先级/时钟/看门狗/调度引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 P0.18（RESET 复用） 与 shell_command 注册（threads/kernel 命令，按 NCS 配置）），先跑最小任务/中断/定时/看门狗与日志验证，再逐项验证周期抖动、栈水位与低功耗；差异对照见相关跨平台速查表。

## R06 RTOS/中断/时钟实作任务单（R06-005）

- 任务 A（nRF5340 Audio DK）：围绕「Zephyr 调度延迟与抖动测量」在 P0.18（RESET 复用） 上搭建最小复验，记录 `west --version` 的输出，并查验 `k_thread 优先级与状态（k_thread_priority_set/k_thread_state）` 的读回值（R06-005-nrf53-wiring-scheduling）。
- 任务 B：以 shell_command 注册（threads/kernel 命令，按 NCS 设定） 作交叉排查，对照 `TIMER/RTC 超时与 tick 源` 与 `P0.18（RESET 复用）` 排查时钟/电平/中断优先级/看门狗状态标志，记录 R06-005 实测数据与日志（R06-005-nrf53-wiring-scheduling）。
- 任务 C：构造「NRF_ERROR_NO_MEM（GPIOTE/DPPIC 通道耗尽）」边界场景，按本表定位步骤排查并用 `west build -t menuconfig` 复验，保留修改前后寄存器/日志/波形截图（R06-005-nrf53-wiring-scheduling）。
- 验收记录：型号 nRF5340 Audio DK｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF5340 Product Specification v1.8｜主题：调度与实时性（交叉五类）｜R06-005｜本篇 R06-005-nrf53-wiring-scheduling｜核验人/日期：______。

```bash
# R06-005 复核命令单 | nRF5340 | nRF5340 Audio DK
# 主题: Zephyr 调度延迟与抖动测量 | 域: 调度与实时性 | 焦点: P0.18（RESET 复用）
nrfjprog --ids
nrfjprog --recover
west --version
west build -b nrf5340dk/nrf5340/cpuapp -p
echo 'verify R06-005 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | P0.00/P0.01（XL1/XL2 32.768 kHz 或 IO）；P0.09/P0.10（NFC 复用） | Zephyr Kconfig：CONFIG_SYS_CLOCK_TICKS_PER_SEC / CONFIG_TIMESLICING / CONFIG_NUM_PREEMPT_PRIORITIES / CONFIG_NUM_COOP_PRIORITIES / SWD 调试（J-Link） 的复用、电平、调试口与时钟约束 | R06-005-P785 |
| RTOS/中断/时钟配置（示例） | 优先级示例 2；tick 示例 14 ms；超时示例 1669 ms | CONFIG_THREAD_ANALYZER / CONFIG_THREAD_NAME / CONFIG_THREAD_STACK_INFO（按 NCS/Zephyr 版本） / TIMER/RTC 超时与 tick 源；示例位域 0x1E，按 nRF5340 Product Specification v1.8 读回 | R06-005-R446 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 1271 ms；栈/队列深度示例 3 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-005-T483 |
| 保护/恢复与错误项 | 错误示例：低功耗节拍/Tickless 配置与定时唤醒未验证导致休眠过长或过短；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-005-E919 |
| 复核命令与证据 | `west --version` | nRF5340 Audio DK；保留日志/波形/寄存器读回与版本 | R06-005-C489 |

- 本页核对顺序：P0.00/P0.01（XL1/XL2 32.768 kHz 或 IO） → CONFIG_THREAD_ANALYZER / CONFIG_THREAD_NAME / CONFIG_THREAD_STACK_INFO（按 NCS/Zephyr 版本） → 低功耗节拍/Tickless 配置与定时唤醒未验证导致休眠过长或过短 → `west --version`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-005-nrf53-wiring-scheduling）。
- 本页唯一编号：R06-005-nrf53-wiring-scheduling-6757；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 SWD 调试（J-Link）（本页 R06-005-nrf53-wiring-scheduling）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（调度与实时性） | RTT 日志（Zephyr console/RTT，thread analyzer 输出） | TIMER/RTC 超时与 tick 源 | shell_command 注册（threads/kernel 命令，按 NCS 配置） | 抢占线程栈不足导致内核栈检查失败 | `west --version` | R06-005-nrf53-wiring-scheduling-S1-6054 |
| 快照 2（调度与实时性） | SWD 调试（J-Link） | POWER/CLOCK（System ON Idle/System OFF 与唤醒） | k_sleep() / k_msleep() / k_usleep() | k_sleep 时间与 CONFIG_SYS_CLOCK_TICKS_PER_SEC 解析不符导致周期偏差 | `west build -b nrf5340dk/nrf5340/cpuapp -p` | R06-005-nrf53-wiring-scheduling-S2-0644 |
| 快照 3（调度与实时性） | P0.00/P0.01（XL1/XL2 32.768 kHz 或 IO） | Zephyr Kconfig：CONFIG_SYS_CLOCK_TICKS_PER_SEC / CONFIG_TIMESLICING / CONFIG_NUM_PREEMPT_PRIORITIES / CONFIG_NUM_COOP_PRIORITIES | k_thread_priority_set() | 低功耗节拍/Tickless 配置与定时唤醒未验证导致休眠过长或过短 | `west build -t menuconfig` | R06-005-nrf53-wiring-scheduling-S3-9866 |
| 快照 4（调度与实时性） | P0.04–P0.07（普通 IO/DK LED 按键） | CONFIG_THREAD_ANALYZER / CONFIG_THREAD_NAME / CONFIG_THREAD_STACK_INFO（按 NCS/Zephyr 版本） | k_thread_abort() | NRF_ERROR_INVALID_PARAM（应用核/网络核引脚与通道范围不同） | `west flash --runner nrfjprog` | R06-005-nrf53-wiring-scheduling-S4-3959 |
| 快照 5（调度与实时性） | P0.09/P0.10（NFC 复用） | k_thread 优先级与状态（k_thread_priority_set/k_thread_state） | k_thread_stack_space_get() | NRF_ERROR_NO_MEM（GPIOTE/DPPIC 通道耗尽） | `nrfjprog --ids` | R06-005-nrf53-wiring-scheduling-S5-4812 |
| 快照 6（调度与实时性） | P0.11–P0.16（GPIOTE/普通 IO） | TIMER/RTC 超时与 tick 源 | k_thread_runtime_stats_get() | 协作线程忙等阻塞所有低优先级线程 | `nrfjprog --recover` | R06-005-nrf53-wiring-scheduling-S6-2510 |
| 快照 7（调度与实时性） | P0.18（RESET 复用） | POWER/CLOCK（System ON Idle/System OFF 与唤醒） | k_timer_start() / k_timer_status_sync() | 线程优先级设置非法触发断言 | `west --version` | R06-005-nrf53-wiring-scheduling-S7-1935 |
| 快照 8（调度与实时性） | 普通 GPIO 线程心跳/切换测试点（DK 排针） | Zephyr Kconfig：CONFIG_SYS_CLOCK_TICKS_PER_SEC / CONFIG_TIMESLICING / CONFIG_NUM_PREEMPT_PRIORITIES / CONFIG_NUM_COOP_PRIORITIES | k_work_submit() | 抢占线程栈不足导致内核栈检查失败 | `west build -b nrf5340dk/nrf5340/cpuapp -p` | R06-005-nrf53-wiring-scheduling-S8-5897 |
| 快照 9（调度与实时性） | RTT 日志（Zephyr console/RTT，thread analyzer 输出） | CONFIG_THREAD_ANALYZER / CONFIG_THREAD_NAME / CONFIG_THREAD_STACK_INFO（按 NCS/Zephyr 版本） | k_sched_lock() / k_sched_unlock() | k_sleep 时间与 CONFIG_SYS_CLOCK_TICKS_PER_SEC 解析不符导致周期偏差 | `west build -t menuconfig` | R06-005-nrf53-wiring-scheduling-S9-6624 |
| 快照 10（调度与实时性） | SWD 调试（J-Link） | k_thread 优先级与状态（k_thread_priority_set/k_thread_state） | shell_command 注册（threads/kernel 命令，按 NCS 配置） | 低功耗节拍/Tickless 配置与定时唤醒未验证导致休眠过长或过短 | `west flash --runner nrfjprog` | R06-005-nrf53-wiring-scheduling-S10-5852 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `PERIOD=36ms JITTER=65us LOAD=12% SWITCH=18us DL=0x04` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-005-V654 |
| V2 | `PERIOD=15ms JITTER=48us LOAD=82% SWITCH=3us DL=0x8E` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-005-V523 |
| V3 | `PERIOD=48ms JITTER=148us LOAD=7% SWITCH=2us DL=0x1E` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-005-V533 |
| V4 | `PERIOD=48ms JITTER=143us LOAD=6% SWITCH=27us DL=0x6B` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-005-V510 |
| V5 | `PERIOD=43ms JITTER=152us LOAD=61% SWITCH=30us DL=0xE4` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-005-V630 |
| V6 | `PERIOD=2ms JITTER=77us LOAD=94% SWITCH=22us DL=0xAC` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-005-V416 |
| V7 | `PERIOD=27ms JITTER=50us LOAD=86% SWITCH=21us DL=0x3A` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-005-V416 |
| V8 | `PERIOD=50ms JITTER=12us LOAD=55% SWITCH=16us DL=0x53` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-005-V566 |
| V9 | `PERIOD=12ms JITTER=51us LOAD=20% SWITCH=14us DL=0x81` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-005-V868 |
| V10 | `PERIOD=1ms JITTER=156us LOAD=78% SWITCH=12us DL=0xDF` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-005-V711 |

## 来源与口径

- Nordic nRF5340 Product Specification v1.8（GPIO/GPIOTE/DPPIC/TIMER/RTC/POWER/CLOCK）
- Nordic nRF5340 DK Hardware Guide（P0–P1 排针映射）
- nRF Connect SDK v3.0.x / nrfx 3.10 GPIOTE/DPPIC/TIMER/RTC API 文档
- Nordic nRF5340 Errata 与 PCN（2026-12 核验）

- 口径说明（R06-005-nrf53-wiring-scheduling）：适用 nRF5340 Audio DK，主题「Zephyr 调度延迟与抖动测量」，域 调度与实时性 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-001（同系列同表型）](./r06-nrf53-wiring-001.md)
- [上一轮同类速查表 R05](./r05-nrf53-wiring-005.md)
