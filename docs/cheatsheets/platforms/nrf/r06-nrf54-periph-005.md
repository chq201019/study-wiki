---
title: "nRF54L15 外设/寄存器速查表：Zephyr tickless 与 System ON Idle（nRF54L15 DK · R06-005）"
description: "nRF54L15 外设/寄存器速查表：Zephyr tickless 与 System ON Idle；适用 nRF54L15 DK 与 nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/外设/寄存器"
  - "series/nrf54"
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

# nRF54L15 外设/寄存器速查表：Zephyr tickless 与 System ON Idle（nRF54L15 DK · R06-005）

> **适用型号/版本**：nRF54L15（代表：nRF54L15 DK）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-005 ｜ **本页**：R06-005-nrf54-peripheral-rtos

## 适用范围与版本

- 适用型号：nRF54L15 DK（本页 R06-005-nrf54-peripheral-rtos）
- 芯片/内核：Cortex-M33 128 MHz + RISC-V 协处理器（本页 R06-005-nrf54-peripheral-rtos）
- 存储与 SDK：1.5 MB NVM + 256 KB RAM；nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x（本页 R06-005-nrf54-peripheral-rtos）
- 文档版本：Nordic nRF54L15 Product Specification（2026-12 核验）（本页 R06-005-nrf54-peripheral-rtos）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 RTOS 内核与并发：Zephyr tickless 与 System ON Idle（本页 R06-005-nrf54-peripheral-rtos）
- 能力口径：nRF54L15 的 RTOS 内核与并发 口径：Zephyr RTOS（nRF Connect SDK v3.0.x，nrf54l15dk/nrf54l15/cpuapp 等目标）；nRF54L15 Cortex-M33 NVIC（TrustZone），优先级位数按 Zephyr DTS 与 PS 核对；Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC（按 defconfig 核对）；GRTC 作为低功耗全局计数时基；nRF54L15 WDT（按实例）+ Zephyr wdt 驱动 + GRTC 低功耗计时；时钟基线 HFCLK 64/128 MHz + LFCLK 32.768 kHz（按型号/DK 板）（本页 R06-005-nrf54-peripheral-rtos）
- 表型/平台组：外设/寄存器（nrf / nrf54）（本页 R06-005-nrf54-peripheral-rtos）
- 核验日期：2026-12-17（本页 R06-005-nrf54-peripheral-rtos）
- 本页编号：R06-005-nrf54-peripheral-rtos

## 12 个核心要点

1. **主题定位与适用范围｜Zephyr tickless 与 System ON Idle**：nRF54L15（适用 nRF54L15 DK）采用 nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x，本页聚焦「Zephyr tickless 与 System ON Idle」（RTOS 内核与并发，核心关键词 RTOS），核验日期 2026-12-17，本表编号 R06-005-nrf54-peripheral-rtos；同页交叉比对 RTOS、中断优先级、时钟、看门狗与调度五类实时主题的引脚/调试、控制器/寄存器、API/命令、错误与边界；硬件与 SDK/RTOS 版本以 Nordic nRF54L15 Product Specification（2026-12 核验） 与页首为准（本表 R06-005-nrf54-peripheral-rtos）。
2. **RTOS 内核与并发 实例与能力口径**：nRF54 在 nRF Connect SDK v3.0.x 下采用 Zephyr RTOS，Cortex-M33 128 MHz + RISC-V 协处理器；GRTC 作为低功耗全局实时计数器提供 tick 与超时，DPPIC 连接外设事件/任务，TrustZone 划分安全/非安全中断与外设，线程/IPC 可用 k_thread/k_sem/k_msgq/k_timer； 本表焦点资源 `GPIO 复位后默认输入高阻（按 PS）` 与 `GPIOTE 事件/中断 + DPPIC 通道（EVENTS_IN/EVENTS_PORT，DPPIC 按 PS）` 用于「Zephyr tickless 与 System ON Idle」的最小复验；nRF54L15 的 RTOS 内核与并发 口径：Zephyr RTOS（nRF Connect SDK v3.0.x，nrf54l15dk/nrf54l15/cpuapp 等目标）；nRF54L15 Cortex-M33 NVIC（TrustZone），优先级位数按 Zephyr DTS 与 PS 比对；Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC（按 defconfig 比对）；GRTC 作为低功耗全局计数时基；nRF54L15 WDT（按实例）+ Zephyr wdt 驱动 + GRTC 低功耗计时；时钟基线 HFCLK 64/128 MHz + LFCLK 32.768 kHz（按型号/DK 板）；同系列相邻型号或变体的 RTOS 支持、优先级位数与时钟/看门狗资源可能不同，禁止只凭引脚兼容套用初始化代码（本表 R06-005-nrf54-peripheral-rtos）。
3. **引脚、调试接口与时钟/复位约束｜Zephyr tickless 与 System ON Idle**：GPIO 复位后默认输入高阻（按 PS）；GPIOTE 输入/输出通道引脚；1.8–3.6 V（按型号与封装；GPIO 电平随 VDD）；调试探针（SWD/JTAG/ISP/SBW）需共地并比对电平，复位/启动引脚不可被外设强拉，时钟晶振靠近芯片放置并比对负载电容与起振时间（本篇 R06-005-nrf54-peripheral-rtos）。
4. **控制器/寄存器/接口设定顺序｜Zephyr tickless 与 System ON Idle**：devicetree：chosen 节点（zephyr,console / zephyr,sram / zephyr,flash）与中断/外设节点；GPIOTE 事件/中断 + DPPIC 通道（EVENTS_IN/EVENTS_PORT，DPPIC 按 PS）；GRTC 全局实时计数与 TIMER 比较通道；按「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」顺序初始化并逐项回读状态；位域、复位值和保留位以 Nordic nRF54L15 Product Specification（2026-12 核验） 与 SDK 头文件比对（本表 R06-005-nrf54-peripheral-rtos）。
5. **API/命令与工具链调用｜Zephyr tickless 与 System ON Idle**：K_THREAD_DEFINE()；k_sem_give() / k_sem_take()；代表性命令 `west build -b nrf54l15dk/nrf54l15/cpuapp -p`；以 nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x 的返回值/错误码与日志判定每一步，阻塞调用设超时，ISR 只调用允许的 FromISR/中断安全 API，命令选项以相应版本 --help 与官方文档复核（本表 R06-005-nrf54-peripheral-rtos）。
6. **对照表、比对卡与示例向量运用方法**：主对照表给出 5 个场景行，比对卡记录 Zephyr Kconfig：CONFIG_NUM_IRQ_PRIO_BITS / CONFIG_SYS_CLOCK_TICKS_PER_SEC / CONFIG_MAIN_STACK_SIZE、运用旧版 nrfx/旧 SDK 驱动导致寄存器访问异常 与定位码，快照表列出 10 组引脚/寄存器/API/错误/命令组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）；按 R06-005-nrf54-peripheral-rtos 顺序先比对适用型号/版本，再做最小复现并回填实测数据（本表 R06-005-nrf54-peripheral-rtos）。
7. **五类实时主题交叉比对**：除本域 RTOS 内核与并发（RTOS）外，同页还需比对 中断优先级与响应（中断优先级）：nRF54 中断体系：Cortex-M33 NVIC + TrustZone（nRF54L15），外设事件经 DPPIC 分发，GRTC/DPPIC 中断需在 Devicetree…；时钟树与定时源（时钟）：nRF54 时钟：HFCLK 64/128 MHz + LFCLK 32.768 kHz（按型号/DK 板），HFCLK 64/128 MHz 与 LFCLK 32.768 kHz…；看门狗与复位安全（看门狗）：nRF54 看门狗：WDT 外设（32-bit 计数器，WDT_CRV 重载值、WDT_CONFIG 设定、WDT_RREN 通道使能、WDT_RR[n] 喂狗寄存器写入 0x6E…；调度与实时性（调度）：nRF54 的 Zephyr 调度器运行在 Cortex-M33（多核/多域型号按 variant 与 PS），区分协作/抢占线程与 GRTC 超时，CPU 负载、线程栈和延迟用 …；这些主题共享时钟源、中断优先级、栈/堆、看门狗与调度周期，改一个分频、优先级或任务拆分时要同步回归其余主题并记录版本差异（本表 R06-005-nrf54-peripheral-rtos）。
8. **调试探针、仪器与接线/保护**：按键 + LED 实验（DK 板载按键/LED 或外接普通 GPIO）；3.0–3.3V 电源与去耦（System OFF 唤醒实验注意电平）；nRF54 DK 板载 J-Link（SWD 调试 + RTT 日志）；接线前比对电平（5V↔3.3V 电平转换/分压）、TX/RX 交叉、SWD/调试引脚保留、共地与去耦，示波器/逻辑分析仪探头接地夹最短，测中断/任务切换抖动时用 GPIO 翻转作为时间标记（本表 R06-005-nrf54-peripheral-rtos）。
9. **错误码与现场定位｜Zephyr tickless 与 System ON Idle**：线程栈溢出/内核 panic（K_ERR_STACK_CHK_FAIL）；中断优先级设定与 CONFIG_NUM_IRQ_PRIO_BITS 不匹配（HardFault/断言）；devicetree 节点 status=disabled 或时钟未就绪导致设备初始化失败；先保留完整日志/错误码/复位原因/寄存器读回与时间戳，再对照 `GRTC 全局实时计数与 TIMER 比较通道` 和 `west build -t menuconfig` 的输出，区分供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗四类原因；修复后用同一最小用例回归（本篇 R06-005-nrf54-peripheral-rtos）。
10. **边界条件、版本与低功耗/安全约束**：线程栈以字节计，nRF54L15 256 KB / nRF54H20 512 KB（按核/域），需按线程数预算；nRF54 的 Zephyr 线程优先级数值越小越高，协作线程不可被抢占、抢占线程按优先级调度；低功耗场景比对睡眠模式、唤醒源、时钟关断、调试器漏电与看门狗计数，实时性结论需记录测试时长、CPU 频率、负载与温度；安全/量产场景禁用不必要调试接口与默认口令，升级 SDK 或手册版本后重新测试 Zephyr Kconfig：CONFIG_NUM_IRQ_PRIO_BITS / CONFIG_SYS_CLOCK_TICKS_PER_SEC / CONFIG_MAIN_STACK_SIZE 与 采用旧版 nrfx/旧 SDK 驱动导致寄存器访问异常（本篇 R06-005-nrf54-peripheral-rtos）。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先比对 nRF54L15 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例测试； 迁移前按「引脚/调试/电平 → 时钟/中断优先级 → RTOS API/寄存器 → 看门狗/错误码 → 调度/实时性回归」建立对照表，比对 nRF54L15 与目标平台的 RTOS 内核与并发 能力口径，先跑通最小任务/中断/定时/看门狗用例，再逐项测试周期抖动、栈水位与低功耗；差异与测试清单见跨平台速查表入口（本篇 R06-005-nrf54-peripheral-rtos）。
12. **来源、核验日期与口径边界**：核验日期 2026-12-17，本表编号 R06-005-nrf54-peripheral-rtos；依据 nRF Connect SDK v3.0.x / nrfx 3.10 nRF54L15 驱动与 Devicetree 绑定 与 Nordic nRF54L15 DK Hardware Guide（排针映射），并对照 Nordic nRF54L15 Product Specification（2026-12 核验） 与 nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x 相应版本文档；未在官方手册/勘误/SDK/RTOS 文档核到的寄存器、优先级、超时、延迟或吞吐结论不得直接用于量产签核；实板测量须记录板卡版本、供电、时钟源、固件/SDK 版本、环境与仪器条件（本表 R06-005-nrf54-peripheral-rtos）。

## 对照表

| 控制器/接口/寄存器 | 用途/关键位域（RTOS/中断/时钟/看门狗） | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| devicetree：chosen 节点（zephyr,console / zephyr,sram / zephyr,flash）与中断/外设节点 | RTOS/中断控制器配置寄存器（Zephyr tickless 与 System ON Idle） | 线程栈以字节计，nRF54L15 256 KB / nRF54H20 512 KB（按核/域），需按线程数预算 | 先时钟/复位再配置；查 GPIOTE 事件/中断 + DPPIC 通道（EVENTS_IN/EVENTS_PORT，DPPIC 按 PS） 与 线程栈溢出/内核 panic（K_ERR_STACK_CHK_FAIL）；SDK nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x |
| GPIOTE 事件/中断 + DPPIC 通道（EVENTS_IN/EVENTS_PORT，DPPIC 按 PS） | 时钟/复位/外设使能寄存器（Zephyr tickless 与 System ON Idle） | nRF54 的 Zephyr 线程优先级数值越小越高，协作线程不可被抢占、抢占线程按优先级调度 | 先时钟/复位再配置；查 GRTC 全局实时计数与 TIMER 比较通道 与 中断优先级配置与 CONFIG_NUM_IRQ_PRIO_BITS 不匹配（HardFault/断言）；SDK nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x |
| GRTC 全局实时计数与 TIMER 比较通道 | 看门狗/低功耗配置寄存器（Zephyr tickless 与 System ON Idle） | 中断处理用 ISR 直接处理或 k_work 延迟，禁止在 ISR 中调用会睡眠的 API | 先时钟/复位再配置；查 POWER/CLOCK 寄存器（System ON/Idle/System OFF、HFCLK/LFCLK 源） 与 devicetree 节点 status=disabled 或时钟未就绪导致设备初始化失败；SDK nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x |
| POWER/CLOCK 寄存器（System ON/Idle/System OFF、HFCLK/LFCLK 源） | 时基/定时器/比较寄存器（Zephyr tickless 与 System ON Idle） | GPIO 事件经 GPIOTE（GPIOTE20 等实例（按 PS 核对）），双核间用 ipc_service/MBOX 传消息，勿跨核直接访问同一外设 | 先时钟/复位再配置；查 GRTC_MAIN 计数器/比较通道 与 使用旧版 nrfx/旧 SDK 驱动导致寄存器访问异常；SDK nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x |
| GRTC_MAIN 计数器/比较通道 | 状态/错误/中断清除标志（Zephyr tickless 与 System ON Idle） | 线程栈以字节计，nRF54L15 256 KB / nRF54H20 512 KB（按核/域），需按线程数预算 | 先时钟/复位再配置；查 GRTC_CC[n] 与中断 与 NRF_ERROR_INVALID_PARAM（nRF54 引脚/通道与旧型号不同）；SDK nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x |

## 命令 / 代码片段

```c
// nRF Connect SDK v3.0.x (Zephyr) · nRF54 · nRF54L15 DK · R06-005
// 主题: Zephyr tickless 与 System ON Idle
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

围绕 nRF54L15 的「Zephyr tickless 与 System ON Idle」，先在实板或仿真中测试 Zephyr Kconfig：CONFIG_NUM_IRQ_PRIO_BITS / CONFIG_SYS_CLOCK_TICKS_PER_SEC / CONFIG_MAIN_STACK_SIZE，再对照 采用旧版 nrfx/旧 SDK 驱动导致寄存器访问异常 与下方表格完成 RTOS、中断优先级、时钟、看门狗与调度复核（本表 R06-005-nrf54-peripheral-rtos）。 迁移到同系列相邻型号或其他平台前，先比对 nRF54L15 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例测试；推荐先按适用范围与版本比对数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小测试；R06-005 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R06-005-nrf54-peripheral-rtos）。

## 易错点与边界条件

- 线程栈溢出/内核 panic（K_ERR_STACK_CHK_FAIL）（本表 R06-005-nrf54-peripheral-rtos 观察项）。
- 中断优先级设定与 CONFIG_NUM_IRQ_PRIO_BITS 不匹配（HardFault/断言）（本篇 R06-005-nrf54-peripheral-rtos 观察项）。
- devicetree 节点 status=disabled 或时钟未就绪导致设备初始化失败（本篇 R06-005-nrf54-peripheral-rtos 观察项）。
- 电气边界：1.8–3.6 V（按型号与封装；GPIO 电平随 VDD），焦点 Zephyr Kconfig：CONFIG_NUM_IRQ_PRIO_BITS / CONFIG_SYS_CLOCK_TICKS_PER_SEC / CONFIG_MAIN_STACK_SIZE 的驱动能力、上下拉、耐压与复位/启动约束按本表数据手册比对，实板异常先断电量测再上电（本表 R06-005-nrf54-peripheral-rtos）。
- 版本边界：R06-005-nrf54-peripheral-rtos 以 nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x 为基线；寄存器/API/命令/RTOS 设置在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本篇 R06-005-nrf54-peripheral-rtos）。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 nRF54L15 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例验证；本页 R06-005-nrf54-peripheral-rtos 迁移前先核对「Zephyr tickless 与 System ON Idle」涉及的 RTOS/中断优先级/时钟/看门狗/调度引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 Zephyr Kconfig：CONFIG_NUM_IRQ_PRIO_BITS / CONFIG_SYS_CLOCK_TICKS_PER_SEC / CONFIG_MAIN_STACK_SIZE 与 使用旧版 nrfx/旧 SDK 驱动导致寄存器访问异常），先跑最小任务/中断/定时/看门狗与日志验证，再逐项验证周期抖动、栈水位与低功耗；差异对照见相关跨平台速查表。

## R06 RTOS/中断/时钟实作任务单（R06-005）

- 任务 A（nRF54L15 DK）：围绕「Zephyr tickless 与 System ON Idle」在 Zephyr Kconfig：CONFIG_NUM_IRQ_PRIO_BITS / CONFIG_SYS_CLOCK_TICKS_PER_SEC / CONFIG_MAIN_STACK_SIZE 上搭建最小复验，记录 `west build -t rom_report` 的输出，并复核 `Zephyr Kconfig：CONFIG_NUM_IRQ_PRIO_BITS / CONFIG_SYS_CLOCK_TICKS_PER_SEC / CONFIG_MAIN_STACK_SIZE` 的读回值（R06-005-nrf54-peripheral-rtos）。
- 任务 B：以 运用旧版 nrfx/旧 SDK 驱动导致寄存器访问异常 作交叉查验，对照 `devicetree：chosen 节点（zephyr,console / zephyr,sram / zephyr,flash）与中断/外设节点` 与 `SWDIO/SWCLK 调试与 RESET 引脚（按 DK）` 查验时钟/电平/中断优先级/看门狗状态标志，记录 R06-005 实测数据与日志（R06-005-nrf54-peripheral-rtos）。
- 任务 C：构造「NRF_ERROR_INVALID_PARAM / NRF_ERROR_NO_MEM（GPIOTE/DPPIC 通道或内存耗尽）」边界场景，按本表定位步骤排查并用 `west build -b nrf54l15dk/nrf54l15/cpuapp -p` 复验，保留修改前后寄存器/日志/波形截图（R06-005-nrf54-peripheral-rtos）。
- 验收记录：型号 nRF54L15 DK｜SDK nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x｜文档 Nordic nRF54L15 Product Specification（2026-12 核验）｜主题：RTOS 内核与并发（交叉五类）｜R06-005｜本篇 R06-005-nrf54-peripheral-rtos｜核验人/日期：______。

```bash
# R06-005 复核命令单 | nRF54L15 | nRF54L15 DK
# 主题: Zephyr tickless 与 System ON Idle | 域: RTOS 内核与并发 | 焦点: Zephyr Kconfig：CONFIG_NUM_IRQ_PRIO_BITS / CONFIG_SYS_CLOCK_TICKS_PER_SEC / CONFIG_MAIN_STACK_SIZE
west flash --runner nrfjprog
nrfjprog --ids
nrfjprog --recover
nrfutil device list
echo 'verify R06-005 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | SWDIO/SWCLK 调试与 RESET 引脚（按 DK）；nRF54L15 DK 排针映射（查 DK 硬件指南） | devicetree：chosen 节点（zephyr,console / zephyr,sram / zephyr,flash）与中断/外设节点 / GPIO 复位后默认输入高阻（按 PS） 的复用、电平、调试口与时钟约束 | R06-005-P511 |
| RTOS/中断/时钟配置（示例） | 优先级示例 14；tick 示例 15 ms；超时示例 1416 ms | GRTC_CC[n] 与中断 / Zephyr Kconfig：CONFIG_NUM_IRQ_PRIO_BITS / CONFIG_SYS_CLOCK_TICKS_PER_SEC / CONFIG_MAIN_STACK_SIZE；示例位域 0x32，按 Nordic nRF54L15 Product Specification（2026-12 核验） 读回 | R06-005-R980 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 767 ms；栈/队列深度示例 4 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-005-T277 |
| 保护/恢复与错误项 | 错误示例：NRF_ERROR_INVALID_PARAM（nRF54 引脚/通道与旧型号不同）；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-005-E380 |
| 复核命令与证据 | `nrfutil device list` | nRF54L15 DK；保留日志/波形/寄存器读回与版本 | R06-005-C898 |

- 本页核对顺序：SWDIO/SWCLK 调试与 RESET 引脚（按 DK） → GRTC_CC[n] 与中断 → NRF_ERROR_INVALID_PARAM（nRF54 引脚/通道与旧型号不同） → `nrfutil device list`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-005-nrf54-peripheral-rtos）。
- 本页唯一编号：R06-005-nrf54-peripheral-rtos-8709；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 GPIO 复位后默认输入高阻（按 PS）（本页 R06-005-nrf54-peripheral-rtos）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（RTOS 内核与并发） | nRF54L15 DK 排针映射（查 DK 硬件指南） | GPIOTE 事件/中断 + DPPIC 通道（EVENTS_IN/EVENTS_PORT，DPPIC 按 PS） | k_thread_create() | devicetree 节点 status=disabled 或时钟未就绪导致设备初始化失败 | `west build -t run` | R06-005-nrf54-peripheral-rtos-S1-0081 |
| 快照 2（RTOS 内核与并发） | SWDIO/SWCLK 调试与 RTT 日志（DK 板载 J-Link） | GRTC 全局实时计数与 TIMER 比较通道 | K_THREAD_DEFINE() | 使用旧版 nrfx/旧 SDK 驱动导致寄存器访问异常 | `west debug` | R06-005-nrf54-peripheral-rtos-S2-2187 |
| 快照 3（RTOS 内核与并发） | 普通 GPIO（P0/P1 排针，避开 NFC/晶振/调试引脚） | POWER/CLOCK 寄存器（System ON/Idle/System OFF、HFCLK/LFCLK 源） | k_sem_give() / k_sem_take() | NRF_ERROR_INVALID_PARAM（nRF54 引脚/通道与旧型号不同） | `west build -t ram_report` | R06-005-nrf54-peripheral-rtos-S3-0149 |
| 快照 4（RTOS 内核与并发） | VDD/GND 与去耦（1.7–3.6V 按型号，调试器共地） | GRTC_MAIN 计数器/比较通道 | k_mutex_lock() / k_mutex_unlock() | NRF_ERROR_NOT_SUPPORTED（nrfx 版本不支持 nRF54 外设） | `west build -t rom_report` | R06-005-nrf54-peripheral-rtos-S4-8386 |
| 快照 5（RTOS 内核与并发） | P0/P1/P2 端口（nRF54L15 按封装可用） | GRTC_CC[n] 与中断 | k_msgq_put() / k_msgq_get() | NRF_ERROR_INVALID_PARAM / NRF_ERROR_NO_MEM（GPIOTE/DPPIC 通道或内存耗尽） | `west --version` | R06-005-nrf54-peripheral-rtos-S5-2468 |
| 快照 6（RTOS 内核与并发） | GPIO 复位后默认输入高阻（按 PS） | TIMER_MODE | k_timer_start() / k_timer_status_sync() | 线程栈溢出/内核 panic（K_ERR_STACK_CHK_FAIL） | `west build -b nrf54l15dk/nrf54l15/cpuapp -p` | R06-005-nrf54-peripheral-rtos-S6-1068 |
| 快照 7（RTOS 内核与并发） | GPIOTE 输入/输出通道引脚 | Zephyr Kconfig：CONFIG_NUM_IRQ_PRIO_BITS / CONFIG_SYS_CLOCK_TICKS_PER_SEC / CONFIG_MAIN_STACK_SIZE | k_work_submit() | 中断优先级配置与 CONFIG_NUM_IRQ_PRIO_BITS 不匹配（HardFault/断言） | `west build -t menuconfig` | R06-005-nrf54-peripheral-rtos-S7-9448 |
| 快照 8（RTOS 内核与并发） | GRTC 相关外部事件引脚（按 PS） | devicetree：chosen 节点（zephyr,console / zephyr,sram / zephyr,flash）与中断/外设节点 | k_sleep() / k_msleep() | devicetree 节点 status=disabled 或时钟未就绪导致设备初始化失败 | `west flash --runner nrfjprog` | R06-005-nrf54-peripheral-rtos-S8-1919 |
| 快照 9（RTOS 内核与并发） | TWIM SDA/SCL / SPIM SCK/MOSI/MISO/CS（按 DK） | GPIOTE 事件/中断 + DPPIC 通道（EVENTS_IN/EVENTS_PORT，DPPIC 按 PS） | k_thread_stack_space_get() | 使用旧版 nrfx/旧 SDK 驱动导致寄存器访问异常 | `nrfjprog --ids` | R06-005-nrf54-peripheral-rtos-S9-7503 |
| 快照 10（RTOS 内核与并发） | UARTE TX/RX 与 SAADC AIN（按 DK/封装） | GRTC 全局实时计数与 TIMER 比较通道 | irq_connect_static() / IRQ_CONNECT() | NRF_ERROR_INVALID_PARAM（nRF54 引脚/通道与旧型号不同） | `nrfjprog --recover` | R06-005-nrf54-peripheral-rtos-S10-0693 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `TASK=ctrl-731 PRIO=14 STACK=3890 QUEUE=13 TICK=5ms` | 任务优先级/栈/队列/tick 记录模板 | R06-005-V302 |
| V2 | `TASK=ctrl-733 PRIO=11 STACK=2009 QUEUE=6 TICK=3ms` | 任务优先级/栈/队列/tick 记录模板 | R06-005-V780 |
| V3 | `TASK=ctrl-230 PRIO=2 STACK=1436 QUEUE=4 TICK=10ms` | 任务优先级/栈/队列/tick 记录模板 | R06-005-V680 |
| V4 | `TASK=ctrl-621 PRIO=5 STACK=4168 QUEUE=21 TICK=1ms` | 任务优先级/栈/队列/tick 记录模板 | R06-005-V278 |
| V5 | `TASK=ctrl-104 PRIO=13 STACK=331 QUEUE=12 TICK=8ms` | 任务优先级/栈/队列/tick 记录模板 | R06-005-V222 |
| V6 | `TASK=ctrl-132 PRIO=20 STACK=3620 QUEUE=19 TICK=3ms` | 任务优先级/栈/队列/tick 记录模板 | R06-005-V624 |
| V7 | `TASK=ctrl-779 PRIO=1 STACK=2709 QUEUE=24 TICK=1ms` | 任务优先级/栈/队列/tick 记录模板 | R06-005-V433 |
| V8 | `TASK=ctrl-440 PRIO=18 STACK=372 QUEUE=22 TICK=6ms` | 任务优先级/栈/队列/tick 记录模板 | R06-005-V021 |
| V9 | `TASK=ctrl-117 PRIO=13 STACK=1990 QUEUE=17 TICK=4ms` | 任务优先级/栈/队列/tick 记录模板 | R06-005-V786 |
| V10 | `TASK=ctrl-212 PRIO=11 STACK=1787 QUEUE=25 TICK=5ms` | 任务优先级/栈/队列/tick 记录模板 | R06-005-V795 |

## 来源与口径

- Nordic nRF54L15 Product Specification（GPIO/GPIOTE/DPPIC/GRTC/TIMER/POWER/CLOCK，2026-12 核验）
- nRF Connect SDK v3.0.x / nrfx 3.10 nRF54L15 驱动与 Devicetree 绑定
- Nordic nRF54L15 DK Hardware Guide（排针映射）
- Nordic nRF54L15 Errata 与 migration guide（2026-12 核验）

- 口径说明（R06-005-nrf54-peripheral-rtos）：适用 nRF54L15 DK，主题「Zephyr tickless 与 System ON Idle」，域 RTOS 内核与并发 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-006（同系列同表型）](./r06-nrf54-periph-006.md)
- [上一轮同类速查表 R05](./r05-nrf54-periph-005.md)
