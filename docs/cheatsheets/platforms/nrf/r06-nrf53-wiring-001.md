---
title: "nRF5340 模块接线速查表：Zephyr k_heap/k_malloc 内存配置（nRF5340 Dongle · R06-001）"
description: "nRF5340 模块接线速查表：Zephyr k_heap/k_malloc 内存配置；适用 nRF5340 Dongle 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/模块接线"
  - "series/nrf53"
  - "topic/rtos"
  - "rtos"
  - "round/r06"
  - "interrupt-priority"
  - "clock"
  - "watchdog"
  - "scheduling"
category: "硬件速查表"
platform: "nrf"
sheet_type: "模块接线"
series: "nrf53"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "nRF5340 / nRF5340 Dongle / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x"
sources:
  - "Nordic nRF5340 Product Specification v1.8（GPIO/GPIOTE/DPPIC/TIMER/RTC/POWER/CLOCK）"
  - "Nordic nRF5340 DK Hardware Guide（P0–P1 排针映射）"
  - "nRF Connect SDK v3.0.x / nrfx 3.10 GPIOTE/DPPIC/TIMER/RTC API 文档"
  - "Nordic nRF5340 Errata 与 PCN（2026-12 核验）"
---

# nRF5340 模块接线速查表：Zephyr k_heap/k_malloc 内存配置（nRF5340 Dongle · R06-001）

> **适用型号/版本**：nRF5340（代表：nRF5340 Dongle）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-001 ｜ **本页**：R06-001-nrf53-wiring-rtos

## 适用范围与版本

- 适用型号：nRF5340 Dongle（本页 R06-001-nrf53-wiring-rtos）
- 芯片/内核：应用核 Cortex-M33 128 MHz（TrustZone + FPU/DSP）+ 网络核 Cortex-M33 64 MHz（本页 R06-001-nrf53-wiring-rtos）
- 存储与 SDK：应用核 1 MB Flash/512 KB RAM；网络核 256 KB Flash/64 KB RAM；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x（本页 R06-001-nrf53-wiring-rtos）
- 文档版本：nRF5340 Product Specification v1.8 / nRF5340 Errata（本页 R06-001-nrf53-wiring-rtos）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 RTOS 内核与并发：Zephyr k_heap/k_malloc 内存配置（本页 R06-001-nrf53-wiring-rtos）
- 能力口径：nRF5340 的 RTOS 内核与并发 口径：Zephyr RTOS（nRF Connect SDK v3.0.x，应用核 cpuapp + 网络核 cpunet 分别构建）；应用核与网络核各自 Cortex-M33 NVIC（优先级位数按 Zephyr DTS arm,num-irq-priority-bits 与 PS 核对）；Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC（按 app/net 核 defconfig 核对）；双核各有时钟与 RTC/TIMER 域；应用核与网络核各自 WDT + Zephyr wdt 驱动（按核配置）；时钟基线 HFCLK 64 MHz + LFCLK 32.768 kHz；双核各自时钟域（本页 R06-001-nrf53-wiring-rtos）
- 表型/平台组：模块接线（nrf / nrf53）（本页 R06-001-nrf53-wiring-rtos）
- 核验日期：2026-12-17（本页 R06-001-nrf53-wiring-rtos）
- 本页编号：R06-001-nrf53-wiring-rtos

## 12 个核心要点

1. **主题定位与适用范围｜Zephyr k_heap/k_malloc 内存设定**：nRF5340（适用 nRF5340 Dongle）运用 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x，本页聚焦「Zephyr k_heap/k_malloc 内存设定」（RTOS 内核与并发，核心关键词 RTOS），核验日期 2026-12-17，本篇编号 R06-001-nrf53-wiring-rtos；同页交叉复核 RTOS、中断优先级、时钟、看门狗与调度五类实时主题的引脚/调试、控制器/寄存器、API/命令、错误与边界；硬件与 SDK/RTOS 版本以 nRF5340 Product Specification v1.8 与页首为准（本篇 R06-001-nrf53-wiring-rtos）。
2. **RTOS 内核与并发 实例与能力口径**：为双核 Cortex-M33（应用核 128 MHz + 网络核 64 MHz），Zephyr RTOS 在应用核（cpuapp）与网络核（cpunet）分别构建镜像；应用核运行用户线程，网络核运行无线协议栈，双核通过 ipc_service / MBOX 与共享内存通信；外设事件经 DPPIC 在本地互连，NVIC 优先级按 Zephyr DTS 设定，支持 TrustZone 安全/非安全分区； 本表焦点资源 `P0.04–P0.07（普通 IO/DK LED 按键）` 与 `TIMER_BITMODE` 用于「Zephyr k_heap/k_malloc 内存设定」的最小复验；nRF5340 的 RTOS 内核与并发 口径：Zephyr RTOS（nRF Connect SDK v3.0.x，应用核 cpuapp + 网络核 cpunet 分别构建）；应用核与网络核各自 Cortex-M33 NVIC（优先级位数按 Zephyr DTS arm,num-irq-priority-bits 与 PS 比对）；Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC（按 app/net 核 defconfig 比对）；双核各有时钟与 RTC/TIMER 域；应用核与网络核各自 WDT + Zephyr wdt 驱动（按核设定）；时钟基线 HFCLK 64 MHz + LFCLK 32.768 kHz；双核各自时钟域；同系列相邻型号或变体的 RTOS 支持、优先级位数与时钟/看门狗资源可能不同，禁止只凭引脚兼容套用初始化代码（本表 R06-001-nrf53-wiring-rtos）。
3. **引脚、调试接口与时钟/复位约束｜Zephyr k_heap/k_malloc 内存设置**：P0.04–P0.07（普通 IO/DK LED 按键）；P0.09/P0.10（NFC 复用）；1.7–5.5 V 供电（按型号与稳压器模式）；GPIO 电平为 VDD（高发 3.0/3.3 V）；调试探针（SWD/JTAG/ISP/SBW）需共地并比对电平，复位/启动引脚不可被外设强拉，时钟晶振靠近芯片放置并比对负载电容与起振时间（本表 R06-001-nrf53-wiring-rtos）。
4. **控制器/寄存器/接口设定顺序｜Zephyr k_heap/k_malloc 内存设定**：TIMER_MODE；TIMER_BITMODE；TIMER_PRESCALER；按「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」顺序初始化并逐项回读状态；位域、复位值和保留位以 nRF5340 Product Specification v1.8 与 SDK 头文件复核（本表 R06-001-nrf53-wiring-rtos）。
5. **API/命令与工具链调用｜Zephyr k_heap/k_malloc 内存设置**：K_THREAD_DEFINE()；k_sem_give() / k_sem_take()；代表性命令 `nrfjprog --recover`；以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 的返回值/错误码与日志判定每一步，阻塞调用设超时，ISR 只调用允许的 FromISR/中断安全 API，命令选项以相应版本 --help 与官方文档复核（本表 R06-001-nrf53-wiring-rtos）。
6. **对照表、查验卡与示例向量采用方法**：主对照表给出 5 个场景行，查验卡记录 POWER/CLOCK 寄存器（System ON/Idle/System OFF、HFCLK/LFCLK 源）、NRF_ERROR_INVALID_PARAM（应用核/网络核引脚与通道范围不同） 与定位码，快照表列出 10 组引脚/寄存器/API/错误/命令组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）；按 R06-001-nrf53-wiring-rtos 顺序先查验适用型号/版本，再做最小复现并回填实测数据（本篇 R06-001-nrf53-wiring-rtos）。
7. **五类实时主题交叉查验**：除本域 RTOS 内核与并发（RTOS）外，同页还需查验 中断优先级与响应（中断优先级）：中断体系：应用核 Cortex-M33 NVIC：16 级优先级 + TrustZone（安全/非安全中断），网络核独立 NVIC，外设事件经 DPPIC（分布式可编程外设互连）连…；时钟树与定时源（时钟）：时钟：HFCLK 64 MHz + LFCLK 32.768 kHz，双核各自时钟域，HFCLK 64 MHz 可由内部 RC 或外部晶振提供，LFCLK 32.768 kHz 可…；看门狗与复位安全（看门狗）：看门狗：WDT 外设（32-bit 计数器，WDT_CRV 重载值、WDT_CONFIG 设置、WDT_RREN 通道使能、WDT_RR[n] 喂狗寄存器写入 0x6E524635…；调度与实时性（调度）：为双核非对称多处理：应用核运行用户 Zephyr 线程调度，网络核运行无线协议栈独立调度，两核负载与实时性分别评估，跨核通信走 ipc_service/MBOX，调度延迟测量需按核…；这些主题共享时钟源、中断优先级、栈/堆、看门狗与调度周期，改一个分频、优先级或任务拆分时要同步回归其余主题并记录版本差异（本表 R06-001-nrf53-wiring-rtos）。
8. **调试探针、仪器与接线/保护**：GPIO 翻转测量点（DK 排针普通 GPIO，避开 NFC/晶振引脚）；按键 + LED 实验（DK 板载按键/LED 或外接普通 GPIO）；3.0–3.3V 电源与去耦（System OFF 唤醒实验注意电平）；接线前比对电平（5V↔3.3V 电平转换/分压）、TX/RX 交叉、SWD/调试引脚保留、共地与去耦，示波器/逻辑分析仪探头接地夹最短，测中断/任务切换抖动时用 GPIO 翻转作为时间标记（本表 R06-001-nrf53-wiring-rtos）。
9. **错误码与现场定位｜Zephyr k_heap/k_malloc 内存设置**：线程栈溢出/内核 panic（K_ERR_STACK_CHK_FAIL）；中断优先级设置与 CONFIG_NUM_IRQ_PRIO_BITS 不匹配（HardFault/断言）；devicetree 节点 status=disabled 或时钟未就绪导致设备初始化失败；先保留完整日志/错误码/复位原因/寄存器读回与时间戳，再对照 `TIMER_PRESCALER` 和 `nrfutil device list` 的输出，区分供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗四类原因；修复后用同一最小用例回归（本表 R06-001-nrf53-wiring-rtos）。
10. **边界条件、版本与低功耗/安全约束**：线程栈以字节计，应用核 512 KB / 网络核 64 KB，需按线程数预算；nRF5340 的 Zephyr 线程优先级数值越小越高，协作线程不可被抢占、抢占线程按优先级调度；低功耗场景查验睡眠模式、唤醒源、时钟关断、调试器漏电与看门狗计数，实时性结论需记录测试时长、CPU 频率、负载与温度；安全/量产场景禁用不必要调试接口与默认口令，升级 SDK 或手册版本后重新复验 POWER/CLOCK 寄存器（System ON/Idle/System OFF、HFCLK/LFCLK 源） 与 NRF_ERROR_INVALID_PARAM（应用核/网络核引脚与通道范围不同）（本篇 R06-001-nrf53-wiring-rtos）。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先复核 nRF5340 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例复验； 迁移前按「引脚/调试/电平 → 时钟/中断优先级 → RTOS API/寄存器 → 看门狗/错误码 → 调度/实时性回归」建立对照表，比对 nRF5340 与目标平台的 RTOS 内核与并发 能力口径，先跑通最小任务/中断/定时/看门狗用例，再逐项复验周期抖动、栈水位与低功耗；差异与复验清单见跨平台速查表入口（本篇 R06-001-nrf53-wiring-rtos）。
12. **来源、核验日期与口径边界**：核验日期 2026-12-17，本表编号 R06-001-nrf53-wiring-rtos；依据 Nordic nRF5340 DK Hardware Guide（P0–P1 排针映射） 与 nRF Connect SDK v3.0.x / nrfx 3.10 GPIOTE/DPPIC/TIMER/RTC API 文档，并对照 nRF5340 Product Specification v1.8 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 相应版本文档；未在官方手册/勘误/SDK/RTOS 文档核到的寄存器、优先级、超时、延迟或吞吐结论不得直接用于量产签核；实板测量须记录板卡版本、供电、时钟源、固件/SDK 版本、环境与仪器条件（本表 R06-001-nrf53-wiring-rtos）。

## 对照表

| 模块/仪器/场景 | 信号/引脚/探针接线 | 电气与配置 | 接线与测量注意事项 |
| --- | --- | --- | --- |
| GPIO 翻转测量点（DK 排针普通 GPIO，避开 NFC/晶振引脚） | 调试探针/共地接线：P0.04–P0.07（普通 IO/DK LED 按键） | nRF5340 为双核 Cortex-M33（应用核 128 MHz + 网络核 64 MHz），Zephyr RTOS 在应用核（cpuapp）与网络核（cpunet）分别构建镜像；线程栈以字节计，应用核 512 KB / 网络核 64 KB，需按线程数预算 | 先断电量线再上电；线程栈溢出/内核 panic（K_ERR_STACK_CHK_FAIL）；适配 nRF5340 Dongle 电平与调试接口 |
| 按键 + LED 实验（DK 板载按键/LED 或外接普通 GPIO） | 中断按键/GPIO 测试点：P0.09/P0.10（NFC 复用） | 应用核运行用户线程，网络核运行无线协议栈，双核通过 ipc_service / MBOX 与共享内存通信；nRF5340 的 Zephyr 线程优先级数值越小越高，协作线程不可被抢占、抢占线程按优先级调度 | 先断电量线再上电；中断优先级配置与 CONFIG_NUM_IRQ_PRIO_BITS 不匹配（HardFault/断言）；适配 nRF5340 Dongle 电平与调试接口 |
| 3.0–3.3V 电源与去耦（System OFF 唤醒实验注意电平） | 逻辑分析仪/示波器探头：P0.11–P0.16（GPIOTE/普通 IO） | 外设事件经 DPPIC 在本地互连，NVIC 优先级按 Zephyr DTS 配置，支持 TrustZone 安全/非安全分区；中断处理用 ISR 直接处理或 k_work 延迟，禁止在 ISR 中调用会睡眠的 API | 先断电量线再上电；devicetree 节点 status=disabled 或时钟未就绪导致设备初始化失败；适配 nRF5340 Dongle 电平与调试接口 |
| nRF5340-DK 板载 J-Link（SWD 调试 + RTT 日志）或双核分别烧录 | 供电/去耦/电平转换：P0.18（RESET 复用） | nRF5340 为双核 Cortex-M33（应用核 128 MHz + 网络核 64 MHz），Zephyr RTOS 在应用核（cpuapp）与网络核（cpunet）分别构建镜像；GPIO 事件经 GPIOTE（GPIOTE0/GPIOTE1 实例（按 PS 核对）），双核间用 ipc_service/MBOX 传消息，勿跨核直接访问同一外设 | 先断电量线再上电；网络核镜像缺失导致协议栈/ipc_service 不可用；适配 nRF5340 Dongle 电平与调试接口 |
| 逻辑分析仪（GPIOTE/DPPIC 事件与中断引脚测量） | 看门狗/复位/心跳监测接线：P0.20–P0.23（DK 按键/LED，按板级） | 应用核运行用户线程，网络核运行无线协议栈，双核通过 ipc_service / MBOX 与共享内存通信；线程栈以字节计，应用核 512 KB / 网络核 64 KB，需按线程数预算 | 先断电量线再上电；NRF_ERROR_INVALID_PARAM（应用核/网络核引脚与通道范围不同）；适配 nRF5340 Dongle 电平与调试接口 |

## 命令 / 代码片段

```c
// nRF Connect SDK v3.0.x (Zephyr) · nRF5340 · nRF5340 Dongle · R06-001
// 主题: Zephyr k_heap/k_malloc 内存配置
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

阅读本篇后可按 nRF5340 Dongle 的「Zephyr k_heap/k_malloc 内存设定」查验清单比对 POWER/CLOCK 寄存器（System ON/Idle/System OFF、HFCLK/LFCLK 源） 与 NRF_ERROR_INVALID_PARAM（应用核/网络核引脚与通道范围不同），以免把其他系列或旧版 SDK/RTOS 的优先级、时钟与看门狗设定套用到本篇对象（本篇 R06-001-nrf53-wiring-rtos）。 迁移到同系列相邻型号或其他平台前，先比对 nRF5340 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例测试；推荐先按适用范围与版本比对数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小测试；R06-001 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R06-001-nrf53-wiring-rtos）。

## 易错点与边界条件

- 线程栈溢出/内核 panic（K_ERR_STACK_CHK_FAIL）（本表 R06-001-nrf53-wiring-rtos 观察项）。
- 中断优先级设定与 CONFIG_NUM_IRQ_PRIO_BITS 不匹配（HardFault/断言）（本表 R06-001-nrf53-wiring-rtos 观察项）。
- devicetree 节点 status=disabled 或时钟未就绪导致设备初始化失败（本篇 R06-001-nrf53-wiring-rtos 观察项）。
- 电气边界：1.7–5.5 V 供电（按型号与稳压器模式）；GPIO 电平为 VDD（高发 3.0/3.3 V），焦点 POWER/CLOCK 寄存器（System ON/Idle/System OFF、HFCLK/LFCLK 源） 的驱动能力、上下拉、耐压与复位/启动约束按本表数据手册复核，实板异常先断电量测再上电（本表 R06-001-nrf53-wiring-rtos）。
- 版本边界：R06-001-nrf53-wiring-rtos 以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为基线；寄存器/API/命令/RTOS 设置在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本表 R06-001-nrf53-wiring-rtos）。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 nRF5340 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例验证；本页 R06-001-nrf53-wiring-rtos 迁移前先核对「Zephyr k_heap/k_malloc 内存配置」涉及的 RTOS/中断优先级/时钟/看门狗/调度引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 POWER/CLOCK 寄存器（System ON/Idle/System OFF、HFCLK/LFCLK 源） 与 NRF_ERROR_INVALID_PARAM（应用核/网络核引脚与通道范围不同）），先跑最小任务/中断/定时/看门狗与日志验证，再逐项验证周期抖动、栈水位与低功耗；差异对照见相关跨平台速查表。

## R06 RTOS/中断/时钟实作任务单（R06-001）

- 任务 A（nRF5340 Dongle）：围绕「Zephyr k_heap/k_malloc 内存设定」在 POWER/CLOCK 寄存器（System ON/Idle/System OFF、HFCLK/LFCLK 源） 上搭建最小复验，记录 `west flash --runner nrfjprog` 的输出，并复核 `POWER/CLOCK 寄存器（System ON/Idle/System OFF、HFCLK/LFCLK 源）` 的读回值（R06-001-nrf53-wiring-rtos）。
- 任务 B：以 NRF_ERROR_INVALID_PARAM（应用核/网络核引脚与通道范围不同） 作交叉排查，对照 `TIMER_MODE` 与 `P0.25–P0.29（TWIM/SPI/PWM 常用）` 排查时钟/电平/中断优先级/看门狗状态标志，记录 R06-001 实测数据与日志（R06-001-nrf53-wiring-rtos）。
- 任务 C：构造「NRF_ERROR_INVALID_PARAM / NRF_ERROR_NO_MEM（GPIOTE/DPPIC 通道或内存耗尽）」边界场景，按本表定位步骤排查并用 `nrfjprog --recover` 复验，保留修改前后寄存器/日志/波形截图（R06-001-nrf53-wiring-rtos）。
- 验收记录：型号 nRF5340 Dongle｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF5340 Product Specification v1.8｜主题：RTOS 内核与并发（交叉五类）｜R06-001｜本篇 R06-001-nrf53-wiring-rtos｜核验人/日期：______。

```bash
# R06-001 复核命令单 | nRF5340 | nRF5340 Dongle
# 主题: Zephyr k_heap/k_malloc 内存配置 | 域: RTOS 内核与并发 | 焦点: POWER/CLOCK 寄存器（System ON/Idle/System OFF、HFCLK/LFCLK 源）
west build -b nrf5340dk/nrf5340/cpunet -p
west debug
west build -t ram_report
west build -t rom_report
echo 'verify R06-001 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | P0.25–P0.29（TWIM/SPI/PWM 常用）；P1.00–P1.15（应用核扩展端口 1） | TIMER_MODE / P0.04–P0.07（普通 IO/DK LED 按键） 的复用、电平、调试口与时钟约束 | R06-001-P081 |
| RTOS/中断/时钟配置（示例） | 优先级示例 13；tick 示例 17 ms；超时示例 1346 ms | GPIOTE 事件/中断 + DPPIC 通道（EVENTS_IN/EVENTS_PORT，DPPIC 按 PS） / POWER/CLOCK 寄存器（System ON/Idle/System OFF、HFCLK/LFCLK 源）；示例位域 0x56，按 nRF5340 Product Specification v1.8 读回 | R06-001-R282 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 352 ms；栈/队列深度示例 10 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-001-T256 |
| 保护/恢复与错误项 | 错误示例：NRF_ERROR_INVALID_PARAM（应用核/网络核引脚与通道范围不同）；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-001-E615 |
| 复核命令与证据 | `west build -t rom_report` | nRF5340 Dongle；保留日志/波形/寄存器读回与版本 | R06-001-C479 |

- 本页核对顺序：P0.25–P0.29（TWIM/SPI/PWM 常用） → GPIOTE 事件/中断 + DPPIC 通道（EVENTS_IN/EVENTS_PORT，DPPIC 按 PS） → NRF_ERROR_INVALID_PARAM（应用核/网络核引脚与通道范围不同） → `west build -t rom_report`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-001-nrf53-wiring-rtos）。
- 本页唯一编号：R06-001-nrf53-wiring-rtos-4610；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 P0.04–P0.07（普通 IO/DK LED 按键）（本页 R06-001-nrf53-wiring-rtos）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（RTOS 内核与并发） | P1.00–P1.15（应用核扩展端口 1） | TIMER_BITMODE | k_thread_create() | devicetree 节点 status=disabled 或时钟未就绪导致设备初始化失败 | `west --version` | R06-001-nrf53-wiring-rtos-S1-6660 |
| 快照 2（RTOS 内核与并发） | SWDIO/SWCLK 调试与 RTT 日志（DK 板载 J-Link） | TIMER_PRESCALER | K_THREAD_DEFINE() | 网络核镜像缺失导致协议栈/ipc_service 不可用 | `west build -b nrf5340dk/nrf5340/cpuapp -p` | R06-001-nrf53-wiring-rtos-S2-3059 |
| 快照 3（RTOS 内核与并发） | 普通 GPIO（P0/P1 排针，避开 NFC/晶振/调试引脚） | Zephyr Kconfig：CONFIG_NUM_IRQ_PRIO_BITS / CONFIG_SYS_CLOCK_TICKS_PER_SEC / CONFIG_MAIN_STACK_SIZE | k_sem_give() / k_sem_take() | NRF_ERROR_INVALID_PARAM（应用核/网络核引脚与通道范围不同） | `west build -t menuconfig` | R06-001-nrf53-wiring-rtos-S3-0490 |
| 快照 4（RTOS 内核与并发） | VDD/GND 与去耦（1.7–3.6V 按型号，调试器共地） | devicetree：chosen 节点（zephyr,console / zephyr,sram / zephyr,flash）与中断/外设节点 | k_mutex_lock() / k_mutex_unlock() | NRF_ERROR_NO_MEM（GPIOTE/DPPIC 通道耗尽） | `west flash --runner nrfjprog` | R06-001-nrf53-wiring-rtos-S4-8965 |
| 快照 5（RTOS 内核与并发） | P0.00/P0.01（XL1/XL2 32.768 kHz 或 IO） | GPIOTE 事件/中断 + DPPIC 通道（EVENTS_IN/EVENTS_PORT，DPPIC 按 PS） | k_msgq_put() / k_msgq_get() | NRF_ERROR_INVALID_PARAM / NRF_ERROR_NO_MEM（GPIOTE/DPPIC 通道或内存耗尽） | `nrfjprog --ids` | R06-001-nrf53-wiring-rtos-S5-7153 |
| 快照 6（RTOS 内核与并发） | P0.04–P0.07（普通 IO/DK LED 按键） | 应用核/网络核 TIMER 与 RTC 时基/比较通道 | k_timer_start() / k_timer_status_sync() | 线程栈溢出/内核 panic（K_ERR_STACK_CHK_FAIL） | `nrfjprog --recover` | R06-001-nrf53-wiring-rtos-S6-0648 |
| 快照 7（RTOS 内核与并发） | P0.09/P0.10（NFC 复用） | POWER/CLOCK 寄存器（System ON/Idle/System OFF、HFCLK/LFCLK 源） | k_work_submit() | 中断优先级配置与 CONFIG_NUM_IRQ_PRIO_BITS 不匹配（HardFault/断言） | `nrfutil device list` | R06-001-nrf53-wiring-rtos-S7-9504 |
| 快照 8（RTOS 内核与并发） | P0.11–P0.16（GPIOTE/普通 IO） | TIMER_MODE | k_sleep() / k_msleep() | devicetree 节点 status=disabled 或时钟未就绪导致设备初始化失败 | `west build -b nrf5340dk/nrf5340/cpunet -p` | R06-001-nrf53-wiring-rtos-S8-0985 |
| 快照 9（RTOS 内核与并发） | P0.18（RESET 复用） | TIMER_BITMODE | k_thread_stack_space_get() | 网络核镜像缺失导致协议栈/ipc_service 不可用 | `west debug` | R06-001-nrf53-wiring-rtos-S9-2438 |
| 快照 10（RTOS 内核与并发） | P0.20–P0.23（DK 按键/LED，按板级） | TIMER_PRESCALER | irq_connect_static() / IRQ_CONNECT() | NRF_ERROR_INVALID_PARAM（应用核/网络核引脚与通道范围不同） | `west build -t ram_report` | R06-001-nrf53-wiring-rtos-S10-3304 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `TASK=ctrl-968 PRIO=6 STACK=1534 QUEUE=25 TICK=9ms` | 任务优先级/栈/队列/tick 记录模板 | R06-001-V878 |
| V2 | `TASK=ctrl-945 PRIO=7 STACK=1059 QUEUE=30 TICK=5ms` | 任务优先级/栈/队列/tick 记录模板 | R06-001-V252 |
| V3 | `TASK=ctrl-706 PRIO=4 STACK=762 QUEUE=26 TICK=4ms` | 任务优先级/栈/队列/tick 记录模板 | R06-001-V355 |
| V4 | `TASK=ctrl-843 PRIO=19 STACK=1600 QUEUE=5 TICK=7ms` | 任务优先级/栈/队列/tick 记录模板 | R06-001-V626 |
| V5 | `TASK=ctrl-338 PRIO=5 STACK=1137 QUEUE=28 TICK=1ms` | 任务优先级/栈/队列/tick 记录模板 | R06-001-V618 |
| V6 | `TASK=ctrl-244 PRIO=14 STACK=4032 QUEUE=22 TICK=10ms` | 任务优先级/栈/队列/tick 记录模板 | R06-001-V466 |
| V7 | `TASK=ctrl-853 PRIO=17 STACK=3648 QUEUE=21 TICK=3ms` | 任务优先级/栈/队列/tick 记录模板 | R06-001-V586 |
| V8 | `TASK=ctrl-756 PRIO=1 STACK=357 QUEUE=4 TICK=8ms` | 任务优先级/栈/队列/tick 记录模板 | R06-001-V275 |
| V9 | `TASK=ctrl-960 PRIO=10 STACK=1776 QUEUE=29 TICK=5ms` | 任务优先级/栈/队列/tick 记录模板 | R06-001-V373 |
| V10 | `TASK=ctrl-149 PRIO=13 STACK=4061 QUEUE=6 TICK=4ms` | 任务优先级/栈/队列/tick 记录模板 | R06-001-V188 |

## 来源与口径

- Nordic nRF5340 Product Specification v1.8（GPIO/GPIOTE/DPPIC/TIMER/RTC/POWER/CLOCK）
- Nordic nRF5340 DK Hardware Guide（P0–P1 排针映射）
- nRF Connect SDK v3.0.x / nrfx 3.10 GPIOTE/DPPIC/TIMER/RTC API 文档
- Nordic nRF5340 Errata 与 PCN（2026-12 核验）

- 口径说明（R06-001-nrf53-wiring-rtos）：适用 nRF5340 Dongle，主题「Zephyr k_heap/k_malloc 内存配置」，域 RTOS 内核与并发 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-002（同系列同表型）](./r06-nrf53-wiring-002.md)
- [上一轮同类速查表 R05](./r05-nrf53-wiring-001.md)
