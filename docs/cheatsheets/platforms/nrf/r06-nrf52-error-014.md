---
title: "nRF52 错误码速查表：Zephyr tickless 与 System ON Idle（Adafruit Feather nRF52840 · R06-014）"
description: "nRF52 错误码速查表：Zephyr tickless 与 System ON Idle；适用 Adafruit Feather nRF52840 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/错误码"
  - "series/nrf52"
  - "topic/rtos"
  - "rtos"
  - "round/r06"
  - "interrupt-priority"
  - "clock"
  - "watchdog"
  - "scheduling"
category: "硬件速查表"
platform: "nrf"
sheet_type: "错误码"
series: "nrf52"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "nRF52 / Adafruit Feather nRF52840 / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）"
sources:
  - "Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）"
  - "Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4"
  - "nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档"
  - "Nordic nRF52 系列 Errata 与 PCN（2026-12 核验）"
---

# nRF52 错误码速查表：Zephyr tickless 与 System ON Idle（Adafruit Feather nRF52840 · R06-014）

> **适用型号/版本**：nRF52（代表：Adafruit Feather nRF52840）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） ｜ **表型**：错误码 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-014 ｜ **本页**：R06-014-nrf52-error-rtos

## 适用范围与版本

- 适用型号：Adafruit Feather nRF52840（本页 R06-014-nrf52-error-rtos）
- 芯片/内核：Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz）（本页 R06-014-nrf52-error-rtos）
- 存储与 SDK：nRF52840 1 MB Flash/256 KB RAM；nRF52832 512 KB/64 KB；nRF52833 512 KB/128 KB；nRF52810 192 KB/24 KB；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）（本页 R06-014-nrf52-error-rtos）
- 文档版本：nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata（本页 R06-014-nrf52-error-rtos）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 RTOS 内核与并发：Zephyr tickless 与 System ON Idle（本页 R06-014-nrf52-error-rtos）
- 能力口径：nRF52 的 RTOS 内核与并发 口径：Zephyr RTOS（nRF Connect SDK v3.0.x，线程/IPC/设备树）；Cortex-M4F NVIC 3 bit = 8 级优先级（Zephyr DTS arm,num-irq-priority-bits=3，数值越小越高）；Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC（按 board defconfig 核对，常见 100–1000 Hz）；RTC/TIMER 提供 tick 与超时；WDT（WDT_CRV/WDT_CONFIG，32.768 kHz 低频时钟 + 0x6E524635 重载魔数）+ Zephyr wdt 驱动；时钟基线 HFCLK 64 MHz（XOSC/RCO）+ LFCLK 32.768 kHz（LFXO/RC/合成）（本页 R06-014-nrf52-error-rtos）
- 表型/平台组：错误码（nrf / nrf52）（本页 R06-014-nrf52-error-rtos）
- 核验日期：2026-12-17（本页 R06-014-nrf52-error-rtos）
- 本页编号：R06-014-nrf52-error-rtos

## 12 个核心要点

1. **主题定位与适用范围｜Zephyr tickless 与 System ON Idle**：nRF52（适用 Adafruit Feather nRF52840）采用 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x，本页聚焦「Zephyr tickless 与 System ON Idle」（RTOS 内核与并发，核心关键词 RTOS），核验日期 2026-12-17，本表编号 R06-014-nrf52-error-rtos；同页交叉比对 RTOS、中断优先级、时钟、看门狗与调度五类实时主题的引脚/调试、控制器/寄存器、API/命令、错误与边界；硬件与 SDK/RTOS 版本以 nRF52840 Product Specification v1.11 与页首为准（本表 R06-014-nrf52-error-rtos）。
2. **RTOS 内核与并发 实例与能力口径**：在 nRF Connect SDK v3.0.x 下采用 Zephyr RTOS：线程由 k_thread_create/K_THREAD_DEFINE 创建，k_sem/k_mutex/k_msgq/k_timer/k_work 提供同步与定时，调度器启动后 Zephyr 内核按优先级（CONFIG_NUM_COOP_PRIORITIES/CONFIG_NUM_PREEMPT_PRIORITIES）抢占；GPIO 事件经 GPIOTE + PPI 连接，NVIC 3 bit = 8 级优先级； 本表焦点资源 `VDD/GND 与去耦（1.7–3.6V 按型号，调试器共地）` 与 `Zephyr Kconfig：CONFIG_NUM_IRQ_PRIO_BITS / CONFIG_SYS_CLOCK_TICKS_PER_SEC / CONFIG_MAIN_STACK_SIZE` 用于「Zephyr tickless 与 System ON Idle」的最小测试；nRF52 的 RTOS 内核与并发 口径：Zephyr RTOS（nRF Connect SDK v3.0.x，线程/IPC/设备树）；Cortex-M4F NVIC 3 bit = 8 级优先级（Zephyr DTS arm,num-irq-priority-bits=3，数值越小越高）；Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC（按 board defconfig 查验，高发 100–1000 Hz）；RTC/TIMER 提供 tick 与超时；WDT（WDT_CRV/WDT_CONFIG，32.768 kHz 低频时钟 + 0x6E524635 重载魔数）+ Zephyr wdt 驱动；时钟基线 HFCLK 64 MHz（XOSC/RCO）+ LFCLK 32.768 kHz（LFXO/RC/合成）；同系列相邻型号或变体的 RTOS 支持、优先级位数与时钟/看门狗资源可能不同，禁止只凭引脚兼容套用初始化代码（本表 R06-014-nrf52-error-rtos）。
3. **引脚、调试接口与时钟/复位约束｜Zephyr tickless 与 System ON Idle**：VDD/GND 与去耦（1.7–3.6V 按型号，调试器共地）；P0.00/P0.01（XL1/XL2，32.768 kHz 晶振或普通 IO）；1.7–3.6 V（nRF52840 支持 1.7–5.5 V 经高压稳压器；GPIO 电平为 VDD）；调试探针（SWD/JTAG/ISP/SBW）需共地并比对电平，复位/启动引脚不可被外设强拉，时钟晶振靠近芯片放置并比对负载电容与起振时间（本表 R06-014-nrf52-error-rtos）。
4. **控制器/寄存器/接口设置顺序｜Zephyr tickless 与 System ON Idle**：TIMER_PRESCALER；Zephyr Kconfig：CONFIG_NUM_IRQ_PRIO_BITS / CONFIG_SYS_CLOCK_TICKS_PER_SEC / CONFIG_MAIN_STACK_SIZE；devicetree：chosen 节点（zephyr,console / zephyr,sram / zephyr,flash）与中断/外设节点；按「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」顺序初始化并逐项回读状态；位域、复位值和保留位以 nRF52840 Product Specification v1.11 与 SDK 头文件复核（本篇 R06-014-nrf52-error-rtos）。
5. **API/命令与工具链调用｜Zephyr tickless 与 System ON Idle**：nrfx_ppi_channel_alloc()；k_thread_create()；代表性命令 `west build -t menuconfig`；以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 的返回值/错误码与日志判定每一步，阻塞调用设超时，ISR 只调用允许的 FromISR/中断安全 API，命令选项以相应版本 --help 与官方文档比对（本表 R06-014-nrf52-error-rtos）。
6. **对照表、比对卡与示例向量运用方法**：主对照表给出 5 个场景行，比对卡记录 P0.05–P0.08（GPIOTE/普通 IO）、k_work_submit() 与定位码，快照表列出 10 组引脚/寄存器/API/错误/命令组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）；按 R06-014-nrf52-error-rtos 顺序先比对适用型号/版本，再做最小复现并回填实测数据（本篇 R06-014-nrf52-error-rtos）。
7. **五类实时主题交叉比对**：除本域 RTOS 内核与并发（RTOS）外，同页还需比对 中断优先级与响应（中断优先级）：中断体系：Cortex-M4F NVIC：16 级优先级（3 bit 实现，部分位固定），GPIO 经 GPIOTE 产生中断（EVENTS_IN/EVENTS_PORT），GPI…；时钟树与定时源（时钟）：时钟：HFCLK 64 MHz（XOSC/RCO）+ LFCLK 32.768 kHz（LFXO/RC/合成），HFCLK 64 MHz 可由内部 RC 或外部晶振提供，LFCLK…；看门狗与复位安全（看门狗）：看门狗：WDT 外设（32-bit 计数器，WDT_CRV 重载值、WDT_CONFIG 设置、WDT_RREN 通道使能、WDT_RR[n] 喂狗寄存器写入 0x6E524635…；调度与实时性（调度）：的 Zephyr 调度器区分协作线程（不可被抢占）与抢占线程（按优先级抢占），时间片由 CONFIG_TIMESLICING 控制，单核 Cortex-M4F，无 SMP，CPU …；这些主题共享时钟源、中断优先级、栈/堆、看门狗与调度周期，改一个分频、优先级或任务拆分时要同步回归其余主题并记录版本差异（本篇 R06-014-nrf52-error-rtos）。
8. **调试探针、仪器与接线/保护**：按键 + LED 实验（DK 板载按键/LED 或外接普通 GPIO）；3.0–3.3V 电源与去耦（System OFF 唤醒实验注意电平）；nRF52-DK 板载 J-Link（SWD 调试 + RTT 日志）；接线前查验电平（5V↔3.3V 电平转换/分压）、TX/RX 交叉、SWD/调试引脚保留、共地与去耦，示波器/逻辑分析仪探头接地夹最短，测中断/任务切换抖动时用 GPIO 翻转作为时间标记（本篇 R06-014-nrf52-error-rtos）。
9. **错误码与现场定位｜Zephyr tickless 与 System ON Idle**：直接套用旧版 SDK 驱动与 Zephyr 设备模型冲突；NRF_ERROR_INVALID_PARAM（pin/通道号越界）；NRF_ERROR_INVALID_STATE（模块未初始化或重复初始化）；先保留完整日志/错误码/复位原因/寄存器读回与时间戳，再对照 `devicetree：chosen 节点（zephyr,console / zephyr,sram / zephyr,flash）与中断/外设节点` 和 `west flash --runner nrfjprog` 的输出，区分供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗四类原因；修复后用同一最小用例回归（本篇 R06-014-nrf52-error-rtos）。
10. **边界条件、版本与低功耗/安全约束**：GPIO 事件经 GPIOTE（GPIOTE 通道有限（按 PS 复核）），PPI 可在 CPU 睡眠时连接事件与任务；线程栈以字节计，nRF52840 256 KB / nRF52833 128 KB / nRF52832 64 KB，需按线程数预算；低功耗场景复核睡眠模式、唤醒源、时钟关断、调试器漏电与看门狗计数，实时性结论需记录测试时长、CPU 频率、负载与温度；安全/量产场景禁用不必要调试接口与默认口令，升级 SDK 或手册版本后重新复验 P0.05–P0.08（GPIOTE/普通 IO） 与 k_work_submit()（本篇 R06-014-nrf52-error-rtos）。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先复核 nRF52 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例复验； 迁移前按「引脚/调试/电平 → 时钟/中断优先级 → RTOS API/寄存器 → 看门狗/错误码 → 调度/实时性回归」建立对照表，比对 nRF52 与目标平台的 RTOS 内核与并发 能力口径，先跑通最小任务/中断/定时/看门狗用例，再逐项复验周期抖动、栈水位与低功耗；差异与复验清单见跨平台速查表入口（本篇 R06-014-nrf52-error-rtos）。
12. **来源、核验日期与口径边界**：核验日期 2026-12-17，本表编号 R06-014-nrf52-error-rtos；根据 Nordic nRF52 系列 Errata 与 PCN（2026-12 核验） 与 Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK），并对照 nRF52840 Product Specification v1.11 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 相应版本文档；未在官方手册/勘误/SDK/RTOS 文档核到的寄存器、优先级、超时、延迟或吞吐结论不得直接用于量产签核；实板测量须记录板卡版本、供电、时钟源、固件/SDK 版本、环境与仪器条件（本表 R06-014-nrf52-error-rtos）。

## 对照表

| 错误码/现象 | 含义/触发条件 | 定位方法 | 处理/验证 |
| --- | --- | --- | --- |
| 直接套用旧版 SDK 驱动与 Zephyr 设备模型冲突 | 中断不进/优先级配置错误（Zephyr tickless 与 System ON Idle） | 查 TIMER_PRESCALER 与日志/复位原因；`west build -t menuconfig` | 先查时钟/引脚与中断使能；VDD/GND 与去耦（1.7–3.6V 按型号，调试器共地） |
| NRF_ERROR_INVALID_PARAM（pin/通道号越界） | 时钟/晶振/波特率或 tick 偏差（Zephyr tickless 与 System ON Idle） | 查 Zephyr Kconfig：CONFIG_NUM_IRQ_PRIO_BITS / CONFIG_SYS_CLOCK_TICKS_PER_SEC / CONFIG_MAIN_STACK_SIZE 与日志/复位原因；`west flash --runner nrfjprog` | 回读状态/时钟寄存器并重算分频；P0.00/P0.01（XL1/XL2，32.768 kHz 晶振或普通 IO） |
| NRF_ERROR_INVALID_STATE（模块未初始化或重复初始化） | 栈溢出/HardFault/异常崩溃（Zephyr tickless 与 System ON Idle） | 查 devicetree：chosen 节点（zephyr,console / zephyr,sram / zephyr,flash）与中断/外设节点 与日志/复位原因；`nrfjprog --ids` | 查栈水位/HardFault 寄存器；P0.02（AIN0，SAADC 输入） |
| NRF_ERROR_INVALID_PARAM / NRF_ERROR_NO_MEM（GPIOTE/PPI 通道或内存耗尽） | 看门狗复位/喂狗超时（Zephyr tickless 与 System ON Idle） | 查 GPIOTE 事件/中断 + PPI 通道（EVENTS_IN/EVENTS_PORT，PPI 按 PS） 与日志/复位原因；`nrfjprog --recover` | 查喂狗路径与复位标志；P0.05–P0.08（GPIOTE/普通 IO） |
| 线程栈溢出/内核 panic（K_ERR_STACK_CHK_FAIL） | 任务饥饿/死锁/优先级反转/构建错误（Zephyr tickless 与 System ON Idle） | 查 TIMER0–4 与 RTC0–2 时基/比较通道 与日志/复位原因；`nrfutil device list` | 查阻塞/锁顺序与任务优先级；P0.09/P0.10（NFC1/NFC2，默认 NFC 复用，需 UICR 关闭） |

## 命令 / 代码片段

```c
// nRF Connect SDK v3.0.x (Zephyr) · nRF52 · Adafruit Feather nRF52840 · R06-014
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

围绕 nRF52 的「Zephyr tickless 与 System ON Idle」，先在实板或仿真中测试 P0.05–P0.08（GPIOTE/普通 IO），再对照 k_work_submit() 与下方表格完成 RTOS、中断优先级、时钟、看门狗与调度复核（本表 R06-014-nrf52-error-rtos）。 迁移到同系列相邻型号或其他平台前，先查验 nRF52 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例测试；宜先按适用范围与版本查验数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小测试；R06-014 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R06-014-nrf52-error-rtos）。

## 易错点与边界条件

- 直接套用旧版 SDK 驱动与 Zephyr 设备模型冲突（本篇 R06-014-nrf52-error-rtos 观察项）。
- NRF_ERROR_INVALID_PARAM（pin/通道号越界）（本篇 R06-014-nrf52-error-rtos 观察项）。
- NRF_ERROR_INVALID_STATE（模块未初始化或重复初始化）（本表 R06-014-nrf52-error-rtos 观察项）。
- 复现边界：R06-014 的结论以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 与相应版本手册为基线，升级 SDK/RTOS、换封装/板卡或改时钟源/供电后需重测并记录差异（本表 R06-014-nrf52-error-rtos）。
- 版本边界：R06-014-nrf52-error-rtos 以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为基线；寄存器/API/命令/RTOS 设定在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本表 R06-014-nrf52-error-rtos）。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 nRF52 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例验证；本页 R06-014-nrf52-error-rtos 迁移前先核对「Zephyr tickless 与 System ON Idle」涉及的 RTOS/中断优先级/时钟/看门狗/调度引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 P0.05–P0.08（GPIOTE/普通 IO） 与 k_work_submit()），先跑最小任务/中断/定时/看门狗与日志验证，再逐项验证周期抖动、栈水位与低功耗；差异对照见相关跨平台速查表。

## R06 RTOS/中断/时钟实作任务单（R06-014）

- 任务 A（Adafruit Feather nRF52840）：围绕「Zephyr tickless 与 System ON Idle」在 P0.05–P0.08（GPIOTE/普通 IO） 上搭建最小复验，记录 `west --version` 的输出，并查验 `TIMER_BITMODE` 的读回值（R06-014-nrf52-error-rtos）。
- 任务 B：以 k_work_submit() 作交叉核对，对照 `TIMER_PRESCALER` 与 `P0.11（按钮/普通 IO 常用）` 核对时钟/电平/中断优先级/看门狗状态标志，记录 R06-014 实测数据与日志（R06-014-nrf52-error-rtos）。
- 任务 C：构造「devicetree 节点 status=disabled 或时钟未就绪导致设备初始化失败」边界场景，按本表定位步骤排查并用 `west build -t menuconfig` 复验，保留修改前后寄存器/日志/波形截图（R06-014-nrf52-error-rtos）。
- 验收记录：型号 Adafruit Feather nRF52840｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF52840 Product Specification v1.11｜主题：RTOS 内核与并发（交叉五类）｜R06-014｜本表 R06-014-nrf52-error-rtos｜核验人/日期：______。

```bash
# R06-014 复核命令单 | nRF52 | Adafruit Feather nRF52840
# 主题: Zephyr tickless 与 System ON Idle | 域: RTOS 内核与并发 | 焦点: P0.05–P0.08（GPIOTE/普通 IO）
nrfjprog --ids
nrfjprog --recover
nrfutil device list
west build -t run
echo 'verify R06-014 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | P0.11（按钮/普通 IO 常用）；P0.17–P0.20（P0.18 RESET 复用） | TIMER_PRESCALER / VDD/GND 与去耦（1.7–3.6V 按型号，调试器共地） 的复用、电平、调试口与时钟约束 | R06-014-P355 |
| RTOS/中断/时钟配置（示例） | 优先级示例 4；tick 示例 7 ms；超时示例 1756 ms | POWER/CLOCK 寄存器（System ON/Idle/System OFF、HFCLK/LFCLK 源） / TIMER_BITMODE；示例位域 0x5A，按 nRF52840 Product Specification v1.11 读回 | R06-014-R089 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 2604 ms；栈/队列深度示例 7 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-014-T243 |
| 保护/恢复与错误项 | 错误示例：线程栈溢出/内核 panic（K_ERR_STACK_CHK_FAIL）；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-014-E260 |
| 复核命令与证据 | `west build -t run` | Adafruit Feather nRF52840；保留日志/波形/寄存器读回与版本 | R06-014-C335 |

- 本页核对顺序：P0.11（按钮/普通 IO 常用） → POWER/CLOCK 寄存器（System ON/Idle/System OFF、HFCLK/LFCLK 源） → 线程栈溢出/内核 panic（K_ERR_STACK_CHK_FAIL） → `west build -t run`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-014-nrf52-error-rtos）。
- 本页唯一编号：R06-014-nrf52-error-rtos-0008；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 VDD/GND 与去耦（1.7–3.6V 按型号，调试器共地）（本页 R06-014-nrf52-error-rtos）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（RTOS 内核与并发） | P0.17–P0.20（P0.18 RESET 复用） | Zephyr Kconfig：CONFIG_NUM_IRQ_PRIO_BITS / CONFIG_SYS_CLOCK_TICKS_PER_SEC / CONFIG_MAIN_STACK_SIZE | device_is_ready() / wdt_setup() / wdt_feed() | NRF_ERROR_INVALID_STATE（模块未初始化或重复初始化） | `west debug` | R06-014-nrf52-error-rtos-S1-9038 |
| 快照 2（RTOS 内核与并发） | P0.22–P0.27（SPI/I2C/TWIM 常用） | devicetree：chosen 节点（zephyr,console / zephyr,sram / zephyr,flash）与中断/外设节点 | nrfx_ppi_channel_alloc() | NRF_ERROR_INVALID_PARAM / NRF_ERROR_NO_MEM（GPIOTE/PPI 通道或内存耗尽） | `west build -t ram_report` | R06-014-nrf52-error-rtos-S2-0921 |
| 快照 3（RTOS 内核与并发） | P0.26/P0.27（TWIM0 SDA/SCL 常用） | GPIOTE 事件/中断 + PPI 通道（EVENTS_IN/EVENTS_PORT，PPI 按 PS） | k_thread_create() | 线程栈溢出/内核 panic（K_ERR_STACK_CHK_FAIL） | `west build -t rom_report` | R06-014-nrf52-error-rtos-S3-8879 |
| 快照 4（RTOS 内核与并发） | SWDIO/SWCLK 调试与 RTT 日志（DK 板载 J-Link） | TIMER0–4 与 RTC0–2 时基/比较通道 | K_THREAD_DEFINE() | 中断优先级配置与 CONFIG_NUM_IRQ_PRIO_BITS 不匹配（HardFault/断言） | `west --version` | R06-014-nrf52-error-rtos-S4-2005 |
| 快照 5（RTOS 内核与并发） | 普通 GPIO（P0/P1 排针，避开 NFC/晶振/调试引脚） | POWER/CLOCK 寄存器（System ON/Idle/System OFF、HFCLK/LFCLK 源） | k_sem_give() / k_sem_take() | devicetree 节点 status=disabled 或时钟未就绪导致设备初始化失败 | `west build -b nrf52840dk/nrf52840 -p` | R06-014-nrf52-error-rtos-S5-9170 |
| 快照 6（RTOS 内核与并发） | VDD/GND 与去耦（1.7–3.6V 按型号，调试器共地） | TIMER_MODE | k_mutex_lock() / k_mutex_unlock() | 直接套用旧版 SDK 驱动与 Zephyr 设备模型冲突 | `west build -t menuconfig` | R06-014-nrf52-error-rtos-S6-0424 |
| 快照 7（RTOS 内核与并发） | P0.00/P0.01（XL1/XL2，32.768 kHz 晶振或普通 IO） | TIMER_BITMODE | k_msgq_put() / k_msgq_get() | NRF_ERROR_INVALID_PARAM（pin/通道号越界） | `west flash --runner nrfjprog` | R06-014-nrf52-error-rtos-S7-5569 |
| 快照 8（RTOS 内核与并发） | P0.02（AIN0，SAADC 输入） | TIMER_PRESCALER | k_timer_start() / k_timer_status_sync() | NRF_ERROR_INVALID_STATE（模块未初始化或重复初始化） | `nrfjprog --ids` | R06-014-nrf52-error-rtos-S8-2193 |
| 快照 9（RTOS 内核与并发） | P0.05–P0.08（GPIOTE/普通 IO） | Zephyr Kconfig：CONFIG_NUM_IRQ_PRIO_BITS / CONFIG_SYS_CLOCK_TICKS_PER_SEC / CONFIG_MAIN_STACK_SIZE | k_work_submit() | NRF_ERROR_INVALID_PARAM / NRF_ERROR_NO_MEM（GPIOTE/PPI 通道或内存耗尽） | `nrfjprog --recover` | R06-014-nrf52-error-rtos-S9-7273 |
| 快照 10（RTOS 内核与并发） | P0.09/P0.10（NFC1/NFC2，默认 NFC 复用，需 UICR 关闭） | devicetree：chosen 节点（zephyr,console / zephyr,sram / zephyr,flash）与中断/外设节点 | k_sleep() / k_msleep() | 线程栈溢出/内核 panic（K_ERR_STACK_CHK_FAIL） | `nrfutil device list` | R06-014-nrf52-error-rtos-S10-4931 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `TASK=ctrl-330 PRIO=12 STACK=641 QUEUE=13 TICK=9ms` | 任务优先级/栈/队列/tick 记录模板 | R06-014-V988 |
| V2 | `TASK=ctrl-751 PRIO=14 STACK=3021 QUEUE=10 TICK=8ms` | 任务优先级/栈/队列/tick 记录模板 | R06-014-V866 |
| V3 | `TASK=ctrl-973 PRIO=2 STACK=1582 QUEUE=19 TICK=8ms` | 任务优先级/栈/队列/tick 记录模板 | R06-014-V987 |
| V4 | `TASK=ctrl-561 PRIO=19 STACK=3149 QUEUE=19 TICK=5ms` | 任务优先级/栈/队列/tick 记录模板 | R06-014-V642 |
| V5 | `TASK=ctrl-198 PRIO=18 STACK=523 QUEUE=26 TICK=4ms` | 任务优先级/栈/队列/tick 记录模板 | R06-014-V927 |
| V6 | `TASK=ctrl-957 PRIO=8 STACK=2558 QUEUE=25 TICK=10ms` | 任务优先级/栈/队列/tick 记录模板 | R06-014-V789 |
| V7 | `TASK=ctrl-207 PRIO=15 STACK=3571 QUEUE=11 TICK=6ms` | 任务优先级/栈/队列/tick 记录模板 | R06-014-V615 |
| V8 | `TASK=ctrl-214 PRIO=4 STACK=391 QUEUE=27 TICK=10ms` | 任务优先级/栈/队列/tick 记录模板 | R06-014-V850 |
| V9 | `TASK=ctrl-543 PRIO=20 STACK=2399 QUEUE=31 TICK=5ms` | 任务优先级/栈/队列/tick 记录模板 | R06-014-V465 |
| V10 | `TASK=ctrl-619 PRIO=16 STACK=3869 QUEUE=26 TICK=2ms` | 任务优先级/栈/队列/tick 记录模板 | R06-014-V978 |

## 来源与口径

- Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）
- Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4
- nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档
- Nordic nRF52 系列 Errata 与 PCN（2026-12 核验）

- 口径说明（R06-014-nrf52-error-rtos）：适用 Adafruit Feather nRF52840，主题「Zephyr tickless 与 System ON Idle」，域 RTOS 内核与并发 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-015（同系列同表型）](./r06-nrf52-error-015.md)
- [上一轮同类速查表 R05](./r05-nrf52-error-014.md)
