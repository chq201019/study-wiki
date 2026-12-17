---
title: "nRF5340 移植/验证速查表：从 nRF52 迁到 nRF5340——Zephyr 线程栈与栈水位检查（nRF52 → nRF5340 · R06-003）"
description: "nRF5340 移植/验证速查表：从 nRF52 迁到 nRF5340——Zephyr 线程栈与栈水位检查；适用 Nordic Thingy:53 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/移植/验证"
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
sheet_type: "移植/验证"
series: "nrf53"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "nRF52 → nRF5340 / Nordic Thingy:53 / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x"
sources:
  - "Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）"
  - "Nordic nRF5340 Product Specification v1.8（GPIO/GPIOTE/DPPIC/TIMER/RTC/POWER/CLOCK）"
  - "Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4"
  - "Nordic nRF5340 DK Hardware Guide（P0–P1 排针映射）"
---

# nRF5340 移植/验证速查表：从 nRF52 迁到 nRF5340——Zephyr 线程栈与栈水位检查（nRF52 → nRF5340 · R06-003）

> **适用型号/版本**：nRF5340（代表：Nordic Thingy:53）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-003 ｜ **本页**：R06-003-nrf53-porting-rtos

## 适用范围与版本

- 适用型号：Nordic Thingy:53（本页 R06-003-nrf53-porting-rtos）
- 芯片/内核：应用核 Cortex-M33 128 MHz（TrustZone + FPU/DSP）+ 网络核 Cortex-M33 64 MHz（本页 R06-003-nrf53-porting-rtos）
- 存储与 SDK：应用核 1 MB Flash/512 KB RAM；网络核 256 KB Flash/64 KB RAM；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x（本页 R06-003-nrf53-porting-rtos）
- 文档版本：nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata / nRF5340 Product Specification v1.8 / nRF5340 Errata（本页 R06-003-nrf53-porting-rtos）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 RTOS 内核与并发：Zephyr 线程栈与栈水位检查（本页 R06-003-nrf53-porting-rtos）
- 源平台口径：nRF52 的 RTOS 内核与并发 口径：Zephyr RTOS（nRF Connect SDK v3.0.x，线程/IPC/设备树）；Cortex-M4F NVIC 3 bit = 8 级优先级（Zephyr DTS arm,num-irq-priority-bits=3，数值越小越高）；Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC（按 board defconfig 核对，常见 100–1000 Hz）；RTC/TIMER 提供 tick 与超时；WDT（WDT_CRV/WDT_CONFIG，32.768 kHz 低频时钟 + 0x6E524635 重载魔数）+ Zephyr wdt 驱动；时钟基线 HFCLK 64 MHz（XOSC/RCO）+ LFCLK 32.768 kHz（LFXO/RC/合成）（本页 R06-003-nrf53-porting-rtos）
- 目标平台口径：nRF5340 的 RTOS 内核与并发 口径：Zephyr RTOS（nRF Connect SDK v3.0.x，应用核 cpuapp + 网络核 cpunet 分别构建）；应用核与网络核各自 Cortex-M33 NVIC（优先级位数按 Zephyr DTS arm,num-irq-priority-bits 与 PS 核对）；Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC（按 app/net 核 defconfig 核对）；双核各有时钟与 RTC/TIMER 域；应用核与网络核各自 WDT + Zephyr wdt 驱动（按核配置）；时钟基线 HFCLK 64 MHz + LFCLK 32.768 kHz；双核各自时钟域（本页 R06-003-nrf53-porting-rtos）
- 表型/平台组：移植/验证（nrf / nrf53）（本页 R06-003-nrf53-porting-rtos）
- 核验日期：2026-12-17（本页 R06-003-nrf53-porting-rtos）
- 本页编号：R06-003-nrf53-porting-rtos

## 12 个核心要点

1. **迁移范围与版本基线｜从 nRF52 平台迁到 nRF5340 平台**：本页比较 nRF52 与 nRF5340 在「Zephyr 线程栈与栈水位查验」（RTOS 内核与并发，关键词 RTOS）上的实现差异，核验日期 2026-12-17，本表编号 R06-003-nrf53-porting-rtos；源 SDK/RTOS 基线 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x，目标 SDK/RTOS 基线 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x，源文档 nRF52840 Product Specification v1.11，目标文档 nRF5340 Product Specification v1.8；同页覆盖 RTOS、中断优先级、时钟、看门狗与调度五类主题，迁移以目标侧手册/RTOS 能力为准（本表 R06-003-nrf53-porting-rtos）。
2. **源/目标能力口径总览**：nRF52：Zephyr RTOS（nRF Connect SDK v3.0.x，线程/IPC/设备树）；Cortex-M4F NVIC 3 bit = 8 级优先级（Zephyr DTS arm,num-irq-priority-bits=3，数值越小越高）；Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC（按 board defconfig 复核，高发 100–1000 Hz）；RTC/TIMER 提供 tick 与超时；WDT（WDT_CRV/WDT_CONFIG，32.768 kHz 低频时钟 + 0x6E524635 重载魔数）+ Zephyr wdt 驱动；nRF5340：Zephyr RTOS（nRF Connect SDK v3.0.x，应用核 cpuapp + 网络核 cpunet 分别构建）；应用核与网络核各自 Cortex-M33 NVIC（优先级位数按 Zephyr DTS arm,num-irq-priority-bits 与 PS 复核）；Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC（按 app/net 核 defconfig 复核）；双核各有时钟与 RTC/TIMER 域；应用核与网络核各自 WDT + Zephyr wdt 驱动（按核设定）；先标记两侧 RTOS/调度模型、优先级位数、时钟/看门狗类型：若源侧与目标侧 RTOS API 不同，务必重写任务/队列/信号量/定时器调用与设定宏；本篇焦点 P0.17–P0.20（P0.18 RESET 复用） 与 k_sleep() / k_msleep() 分别来自源/目标，逐项校验后再动手改写（本篇 R06-003-nrf53-porting-rtos）。
3. **引脚/调试/电平/供电对照**：nRF52：VDD/GND 与去耦（1.7–3.6V 按型号，调试器共地）；P0.00/P0.01（XL1/XL2，32.768 kHz 晶振或普通 IO）；nRF5340：VDD/GND 与去耦（1.7–3.6V 按型号，调试器共地）；P0.00/P0.01（XL1/XL2 32.768 kHz 或 IO）；nRF52：1.7–3.6 V（nRF52840 支持 1.7–5.5 V 经高压稳压器；GPIO 电平为 VDD）；nRF5340：1.7–5.5 V 供电（按型号与稳压器模式）；GPIO 电平为 VDD（高发 3.0/3.3 V）；建立逐引脚映射表，复核 5V/3.3V 电平、SWD/JTAG/ISP/SBW 调试口、启动/复位/晶振引脚与去耦（本表 R06-003-nrf53-porting-rtos）。
4. **控制器/中断优先级/时钟/看门狗改写**：nRF52：TIMER_PRESCALER；Zephyr Kconfig：CONFIG_NUM_IRQ_PRIO_BITS / CONFIG_SYS_CLOCK_TICKS_PER_SEC / CONFIG_MAIN_STACK_SIZE；nRF5340：TIMER_PRESCALER；Zephyr Kconfig：CONFIG_NUM_IRQ_PRIO_BITS / CONFIG_SYS_CLOCK_TICKS_PER_SEC / CONFIG_MAIN_STACK_SIZE；按目标侧「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」重排初始化并回读关键状态，寄存器位域、复位值、外设实例名与 RTOS 版本以目标 nRF5340 Product Specification v1.8 和 SDK 头文件为准（本篇 R06-003-nrf53-porting-rtos）。
5. **API/命令/工具链迁移**：nRF52：nrfx_ppi_channel_alloc()；k_thread_create()；命令 `echo verify`；nRF5340：ipc_service_open_instance()；k_thread_create()；命令 `echo verify`；把阻塞/异步/回调、优先级约束、设定宏与构建/烧录命令逐项替换；工具链版本固定并记录，命令选项以目标版本 --help 与官方文档查验（本表 R06-003-nrf53-porting-rtos）。
6. **RTOS/实时性对照表与迁移查验卡运用方法**：nRF52：中断处理用 ISR 直接处理或 k_work 延迟，禁止在 ISR 中调用会睡眠的 API；nRF5340：中断处理用 ISR 直接处理或 k_work 延迟，禁止在 ISR 中调用会睡眠的 API；对照表 5 行给出引脚/寄存器/API/错误/复验维度，查验卡与示例向量带 R06-003-nrf53-porting-rtos 定位码；先按 量产签核前复核 P0.17–P0.20（P0.18 RESET 复用） 与 k_sleep() / k_msleep() 建立差异清单，再按行复验，不通过则回到相应维度修正（本篇 R06-003-nrf53-porting-rtos）。
7. **五类主题跨平台迁移交叉查验**：除本域 RTOS 内核与并发（RTOS）外，迁移还要查验 中断优先级与响应（中断优先级）：nRF52 中断体系：Cortex-M4F NVIC：16 级优先级（3 bit 实现，部分位固定），GPIO 经 GPIOTE 产…；nRF5340 中断体系：应用核 Cortex-M33 NVIC：16 级优先级 + TrustZone（安全/非安全中断），网络核独立…；时钟树与定时源（时钟）：nRF52 时钟：HFCLK 64 MHz（XOSC/RCO）+ LFCLK 32.768 kHz（LFXO/RC/合成），HFCL…；nRF5340 时钟：HFCLK 64 MHz + LFCLK 32.768 kHz，双核各自时钟域，HFCLK 64 MHz 可由内部…；看门狗与复位安全（看门狗）：nRF52 看门狗：WDT 外设（32-bit 计数器，WDT_CRV 重载值、WDT_CONFIG 设定、WDT_RREN 通道使…；nRF5340 看门狗：WDT 外设（32-bit 计数器，WDT_CRV 重载值、WDT_CONFIG 设定、WDT_RREN 通道使…；调度与实时性（调度）：nRF52 的 Zephyr 调度器区分协作线程（不可被抢占）与抢占线程（按优先级抢占），时间片由 CONFIG_TIMESLICI…；nRF5340 为双核非对称多处理：应用核运行用户 Zephyr 线程调度，网络核运行无线协议栈独立调度，两核负载与实时性分别评估，跨核…；两侧时钟源、中断优先级、栈/堆、看门狗与调度周期不同；改一个接口或设定时同步回归其余主题并保留两侧日志/实测（本篇 R06-003-nrf53-porting-rtos）。
8. **模块接线与电源/保护迁移**：nRF52：GPIO 翻转测量点（DK 排针普通 GPIO，避开 NFC/晶振引脚）；按键 + LED 实验（DK 板载按键/LED 或外接普通 GPIO）；nRF5340：GPIO 翻转测量点（DK 排针普通 GPIO，避开 NFC/晶振引脚）；按键 + LED 实验（DK 板载按键/LED 或外接普通 GPIO）；对照两侧电平与接线（调试口引脚、UART TX/RX 交叉、共地与去耦、复位/启动引脚），5V↔3.3V 务必电平转换/分压；先空载量电压再插模块，仪器探头共地（本表 R06-003-nrf53-porting-rtos）。
9. **错误码/日志定位与失败回退**：nRF52：NRF_ERROR_INVALID_PARAM（pin/通道号越界）；NRF_ERROR_INVALID_STATE（模块未初始化或重复初始化）；NRF_ERROR_INVALID_PARAM / NRF_ERROR_NO_MEM（GPIOTE/PPI 通道或内存耗尽）；nRF5340：NRF_ERROR_INVALID_PARAM（应用核/网络核引脚与通道范围不同）；NRF_ERROR_NO_MEM（GPIOTE/DPPIC 通道耗尽）；NRF_ERROR_INVALID_PARAM / NRF_ERROR_NO_MEM（GPIOTE/DPPIC 通道或内存耗尽）；按供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗归因；用源侧 `echo verify` 与目标侧 `echo verify` 留证，失败回退到已复验最小设置（本表 R06-003-nrf53-porting-rtos）。
10. **边界条件、版本与低功耗/安全迁移**：nRF52：GPIO 事件经 GPIOTE（GPIOTE 通道有限（按 PS 复核）），PPI 可在 CPU 睡眠时连接事件与任务；nRF5340：GPIO 事件经 GPIOTE（GPIOTE0/GPIOTE1 实例（按 PS 复核）），双核间用 ipc_service/MBOX 传消息，勿跨核直接访问同一外设；目标侧睡眠模式/唤醒源/调试器漏电/看门狗计数/中断优先级需重新设计，安全场景关闭调试透传与默认口令；按 nRF5340 Product Specification v1.8 与目标 SDK/RTOS 版本复核勘误、栈预算与时钟精度（本表 R06-003-nrf53-porting-rtos）。
11. **5 步迁移流程（可执行顺序）**：步骤 1 引脚/调试/电平/供电对照并更新原理图；步骤 2 时钟树/中断优先级/定时器/看门狗/寄存器初始化重写；步骤 3 RTOS/线程/队列/信号量/定时器 API 与设置宏迁移；步骤 4 错误码/复位标志/日志/逻辑分析仪定位与超时回退；步骤 5 在 nRF5340 上完成最小任务/中断/定时/看门狗、周期抖动、栈水位与低功耗测试并记录 nRF52 与 nRF5340 两侧版本、实测值与遗留差异（本表 R06-003-nrf53-porting-rtos）。
12. **来源、核验日期与验收边界**：核验日期 2026-12-17，本篇编号 R06-003-nrf53-porting-rtos；源侧 nRF52 依据 Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK） 与 Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4，目标侧 nRF5340 依据 Nordic nRF5340 Product Specification v1.8（GPIO/GPIOTE/DPPIC/TIMER/RTC/POWER/CLOCK） 与 Nordic nRF5340 DK Hardware Guide（P0–P1 排针映射），并对照两侧 SDK/RTOS 文档/手册/勘误；未在两侧官方文档核到的优先级、超时、延迟或性能承诺不得用于量产签核；验收以目标板实测为准并记录板卡版本、供电、时钟源、固件/SDK、环境与仪器（本篇 R06-003-nrf53-porting-rtos）。

## 对照表

| 迁移维度 | nRF52 做法/寄存器/API | nRF5340 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | nRF52：VDD/GND 与去耦（1.7–3.6V 按型号，调试器共地） | nRF5340：VDD/GND 与去耦（1.7–3.6V 按型号，调试器共地） | 按「Zephyr 线程栈与栈水位检查」逐项改写并回归；先对照 nRF52 与 nRF5340 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-003） |
| 控制器/寄存器/中断优先级 | nRF52：TIMER_PRESCALER | nRF5340：TIMER_PRESCALER | 按「Zephyr 线程栈与栈水位检查」逐项改写并回归；先对照 nRF52 与 nRF5340 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-003） |
| RTOS API/命令/工具链 | nRF52：nrfx_ppi_channel_alloc() | nRF5340：ipc_service_open_instance() | 按「Zephyr 线程栈与栈水位检查」逐项改写并回归；先对照 nRF52 与 nRF5340 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-003） |
| 错误码/喂狗/日志定位 | nRF52：NRF_ERROR_INVALID_PARAM（pin/通道号越界） | nRF5340：NRF_ERROR_INVALID_PARAM（应用核/网络核引脚与通道范围不同） | 按「Zephyr 线程栈与栈水位检查」逐项改写并回归；先对照 nRF52 与 nRF5340 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-003） |
| 验证/回归/迁移清单 | nRF52：nrfjprog --recover | nRF5340：nrfjprog --recover | 按「Zephyr 线程栈与栈水位检查」逐项改写并回归；先对照 nRF52 与 nRF5340 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-003） |

## 命令 / 代码片段

### nRF52 侧片段

```c
// nRF Connect SDK v3.0.x (Zephyr) · nRF52 · nRF52840-DK · R06-003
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

### nRF5340 侧片段

```c
// nRF Connect SDK v3.0.x (Zephyr) · nRF5340 · Nordic Thingy:53 · R06-003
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

阅读本篇后可按 Nordic Thingy:53 的「Zephyr 线程栈与栈水位查验」查验清单查验 P0.25–P0.29（TWIM/SPI/PWM 常用） 与 k_sleep() / k_msleep()，防止把其他系列或旧版 SDK/RTOS 的优先级、时钟与看门狗设置套用到本篇对象（本篇 R06-003-nrf53-porting-rtos）。 本页给出从 nRF52 平台迁到 nRF5340 平台 的 5 步流程，先对照两侧能力口径、调试/电平、寄存器/中断优先级、RTOS API 与看门狗/错误码，再执行复验；推荐先按适用范围与版本查验数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小复验；R06-003 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R06-003-nrf53-porting-rtos）。

## 易错点与边界条件

- NRF_ERROR_INVALID_PARAM（应用核/网络核引脚与通道范围不同）（本表 R06-003-nrf53-porting-rtos 观察项）。
- NRF_ERROR_NO_MEM（GPIOTE/DPPIC 通道耗尽）（本表 R06-003-nrf53-porting-rtos 观察项）。
- NRF_ERROR_INVALID_PARAM / NRF_ERROR_NO_MEM（GPIOTE/DPPIC 通道或内存耗尽）（本篇 R06-003-nrf53-porting-rtos 观察项）。
- 复现边界：R06-003 的结论以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 与相应版本手册为基线，升级 SDK/RTOS、换封装/板卡或改时钟源/供电后需重测并记录差异（本表 R06-003-nrf53-porting-rtos）。
- 版本边界：R06-003-nrf53-porting-rtos 以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为基线；寄存器/API/命令/RTOS 设定在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本篇 R06-003-nrf53-porting-rtos）。

## 从 nRF52 平台迁到 nRF5340 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 nRF52 与 nRF5340 的引脚/调试接口/电平/供电与时钟源，建立引脚对照表，标出 P0.25–P0.29（TWIM/SPI/PWM 常用） 与 k_sleep() / k_msleep() 的目标接口差异（R06-003-nrf53-porting-rtos）。
- 步骤 2（时钟/中断/寄存器/看门狗）：把源侧 TIMER_PRESCALER 改写为目标侧 TIMER_PRESCALER，重排时钟树、中断优先级、定时器/看门狗初始化并回读确认（R06-003-nrf53-porting-rtos）。
- 步骤 3（RTOS/API/配置宏）：把源侧 nrfx_ppi_channel_alloc() 改写为目标侧 ipc_service_open_instance()，重写任务/队列/信号量/定时器/中断/看门狗与 NRF_ERROR_INVALID_PARAM（应用核/网络核引脚与通道范围不同） 的错误恢复（R06-003-nrf53-porting-rtos）。
- 步骤 4（工具链/实测/定位）：按目标侧 `nrfjprog --recover` 构建/烧录/调试，用日志/寄存器/逻辑分析仪/示波器验证节拍、优先级、看门狗与栈水位（R06-003-nrf53-porting-rtos）。
- 步骤 5（回归验收）：依次验证最小任务/中断/定时、周期抖动、中断延迟、看门狗复位、低功耗与栈/堆预算，记录 nRF5340 版本、实测数据与遗留差异（R06-003-nrf53-porting-rtos）。

## R06 RTOS/中断/时钟实作任务单（R06-003）

- 任务 A（Nordic Thingy:53）：围绕「Zephyr 线程栈与栈水位核对」在 P0.25–P0.29（TWIM/SPI/PWM 常用） 上搭建最小测试，记录 `west flash --runner nrfjprog` 的输出，并查验 `TIMER_BITMODE` 的读回值（R06-003-nrf53-porting-rtos）。
- 任务 B：以 k_sleep() / k_msleep() 作交叉核对，对照 `TIMER_PRESCALER` 与 `P0.18（RESET 复用）` 核对时钟/电平/中断优先级/看门狗状态标志，记录 R06-003 实测数据与日志（R06-003-nrf53-porting-rtos）。
- 任务 C：构造「网络核镜像缺失导致协议栈/ipc_service 不可用」边界场景，按本表定位步骤排查并用 `nrfjprog --recover` 复验，保留修改前后寄存器/日志/波形截图（R06-003-nrf53-porting-rtos）。
- 验收记录：型号 Nordic Thingy:53｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF52840 Product Specification v1.11｜主题：RTOS 内核与并发（交叉五类）｜R06-003｜本表 R06-003-nrf53-porting-rtos｜核验人/日期：______。

```bash
# R06-003 复核命令单 | nRF5340 | Nordic Thingy:53
# 主题: Zephyr 线程栈与栈水位检查 | 域: RTOS 内核与并发 | 焦点: P0.25–P0.29（TWIM/SPI/PWM 常用）
west build -b nrf5340dk/nrf5340/cpunet -p
west debug
west build -t ram_report
west build -t rom_report
echo 'verify R06-003 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | P0.18（RESET 复用）；P0.25–P0.29（TWIM/SPI/PWM 常用） | TIMER_PRESCALER / VDD/GND 与去耦（1.7–3.6V 按型号，调试器共地） 的复用、电平、调试口与时钟约束 | R06-003-P579 |
| RTOS/中断/时钟配置（示例） | 优先级示例 8；tick 示例 17 ms；超时示例 2959 ms | POWER/CLOCK 寄存器（System ON/Idle/System OFF、HFCLK/LFCLK 源） / TIMER_BITMODE；示例位域 0x40，按 nRF52840 Product Specification v1.11 读回 | R06-003-R030 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 805 ms；栈/队列深度示例 13 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-003-T189 |
| 保护/恢复与错误项 | 错误示例：中断优先级配置与 CONFIG_NUM_IRQ_PRIO_BITS 不匹配（HardFault/断言）；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-003-E218 |
| 复核命令与证据 | `west build -t rom_report` | nRF52 → nRF5340；保留日志/波形/寄存器读回与版本 | R06-003-C147 |

- 本页核对顺序：P0.18（RESET 复用） → POWER/CLOCK 寄存器（System ON/Idle/System OFF、HFCLK/LFCLK 源） → 中断优先级配置与 CONFIG_NUM_IRQ_PRIO_BITS 不匹配（HardFault/断言） → `west build -t rom_report`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-003-nrf53-porting-rtos）。
- 本页唯一编号：R06-003-nrf53-porting-rtos-5942；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 VDD/GND 与去耦（1.7–3.6V 按型号，调试器共地）（本页 R06-003-nrf53-porting-rtos）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（RTOS 内核与并发） | P0.25–P0.29（TWIM/SPI/PWM 常用） | Zephyr Kconfig：CONFIG_NUM_IRQ_PRIO_BITS / CONFIG_SYS_CLOCK_TICKS_PER_SEC / CONFIG_MAIN_STACK_SIZE | device_is_ready() / wdt_setup() / wdt_feed() | NRF_ERROR_INVALID_PARAM / NRF_ERROR_NO_MEM（GPIOTE/DPPIC 通道或内存耗尽） | `west --version` | R06-003-nrf53-porting-rtos-S1-5677 |
| 快照 2（RTOS 内核与并发） | P0.28/P0.29（DK 扩展 I2C/普通 IO） | devicetree：chosen 节点（zephyr,console / zephyr,sram / zephyr,flash）与中断/外设节点 | ipc_service_open_instance() | 线程栈溢出/内核 panic（K_ERR_STACK_CHK_FAIL） | `west build -b nrf5340dk/nrf5340/cpuapp -p` | R06-003-nrf53-porting-rtos-S2-7581 |
| 快照 3（RTOS 内核与并发） | P1.00–P1.15（应用核扩展端口 1） | GPIOTE 事件/中断 + DPPIC 通道（EVENTS_IN/EVENTS_PORT，DPPIC 按 PS） | k_thread_create() | 中断优先级配置与 CONFIG_NUM_IRQ_PRIO_BITS 不匹配（HardFault/断言） | `west build -t menuconfig` | R06-003-nrf53-porting-rtos-S3-1219 |
| 快照 4（RTOS 内核与并发） | SWDIO/SWCLK 调试与 RTT 日志（DK 板载 J-Link） | 应用核/网络核 TIMER 与 RTC 时基/比较通道 | K_THREAD_DEFINE() | devicetree 节点 status=disabled 或时钟未就绪导致设备初始化失败 | `west flash --runner nrfjprog` | R06-003-nrf53-porting-rtos-S4-0001 |
| 快照 5（RTOS 内核与并发） | 普通 GPIO（P0/P1 排针，避开 NFC/晶振/调试引脚） | POWER/CLOCK 寄存器（System ON/Idle/System OFF、HFCLK/LFCLK 源） | k_sem_give() / k_sem_take() | 网络核镜像缺失导致协议栈/ipc_service 不可用 | `nrfjprog --ids` | R06-003-nrf53-porting-rtos-S5-1084 |
| 快照 6（RTOS 内核与并发） | VDD/GND 与去耦（1.7–3.6V 按型号，调试器共地） | TIMER_MODE | k_mutex_lock() / k_mutex_unlock() | NRF_ERROR_INVALID_PARAM（应用核/网络核引脚与通道范围不同） | `nrfjprog --recover` | R06-003-nrf53-porting-rtos-S6-7693 |
| 快照 7（RTOS 内核与并发） | P0.00/P0.01（XL1/XL2 32.768 kHz 或 IO） | TIMER_BITMODE | k_msgq_put() / k_msgq_get() | NRF_ERROR_NO_MEM（GPIOTE/DPPIC 通道耗尽） | `nrfutil device list` | R06-003-nrf53-porting-rtos-S7-0783 |
| 快照 8（RTOS 内核与并发） | P0.04–P0.07（普通 IO/DK LED 按键） | TIMER_PRESCALER | k_timer_start() / k_timer_status_sync() | NRF_ERROR_INVALID_PARAM / NRF_ERROR_NO_MEM（GPIOTE/DPPIC 通道或内存耗尽） | `west build -b nrf5340dk/nrf5340/cpunet -p` | R06-003-nrf53-porting-rtos-S8-6002 |
| 快照 9（RTOS 内核与并发） | P0.09/P0.10（NFC 复用） | Zephyr Kconfig：CONFIG_NUM_IRQ_PRIO_BITS / CONFIG_SYS_CLOCK_TICKS_PER_SEC / CONFIG_MAIN_STACK_SIZE | k_work_submit() | 线程栈溢出/内核 panic（K_ERR_STACK_CHK_FAIL） | `west debug` | R06-003-nrf53-porting-rtos-S9-9553 |
| 快照 10（RTOS 内核与并发） | P0.11–P0.16（GPIOTE/普通 IO） | devicetree：chosen 节点（zephyr,console / zephyr,sram / zephyr,flash）与中断/外设节点 | k_sleep() / k_msleep() | 中断优先级配置与 CONFIG_NUM_IRQ_PRIO_BITS 不匹配（HardFault/断言） | `west build -t ram_report` | R06-003-nrf53-porting-rtos-S10-3515 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `TASK=ctrl-647 PRIO=7 STACK=568 QUEUE=13 TICK=8ms` | 任务优先级/栈/队列/tick 记录模板 | R06-003-V633 |
| V2 | `TASK=ctrl-526 PRIO=5 STACK=2019 QUEUE=29 TICK=10ms` | 任务优先级/栈/队列/tick 记录模板 | R06-003-V679 |
| V3 | `TASK=ctrl-964 PRIO=12 STACK=1205 QUEUE=31 TICK=7ms` | 任务优先级/栈/队列/tick 记录模板 | R06-003-V291 |
| V4 | `TASK=ctrl-531 PRIO=18 STACK=1045 QUEUE=28 TICK=5ms` | 任务优先级/栈/队列/tick 记录模板 | R06-003-V542 |
| V5 | `TASK=ctrl-757 PRIO=10 STACK=4002 QUEUE=6 TICK=1ms` | 任务优先级/栈/队列/tick 记录模板 | R06-003-V311 |
| V6 | `TASK=ctrl-549 PRIO=7 STACK=4006 QUEUE=2 TICK=7ms` | 任务优先级/栈/队列/tick 记录模板 | R06-003-V682 |
| V7 | `TASK=ctrl-726 PRIO=15 STACK=1186 QUEUE=8 TICK=6ms` | 任务优先级/栈/队列/tick 记录模板 | R06-003-V622 |
| V8 | `TASK=ctrl-974 PRIO=11 STACK=3630 QUEUE=17 TICK=2ms` | 任务优先级/栈/队列/tick 记录模板 | R06-003-V610 |
| V9 | `TASK=ctrl-850 PRIO=7 STACK=4303 QUEUE=3 TICK=4ms` | 任务优先级/栈/队列/tick 记录模板 | R06-003-V505 |
| V10 | `TASK=ctrl-226 PRIO=16 STACK=4123 QUEUE=5 TICK=3ms` | 任务优先级/栈/队列/tick 记录模板 | R06-003-V412 |

## 来源与口径

- Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）
- Nordic nRF5340 Product Specification v1.8（GPIO/GPIOTE/DPPIC/TIMER/RTC/POWER/CLOCK）
- Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4
- Nordic nRF5340 DK Hardware Guide（P0–P1 排针映射）

- 口径说明（R06-003-nrf53-porting-rtos）：适用 Nordic Thingy:53，主题「Zephyr 线程栈与栈水位检查」，域 RTOS 内核与并发 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-004（同系列同表型）](./r06-nrf53-porting-004.md)
- [上一轮同类速查表 R05](./r05-nrf53-porting-003.md)
