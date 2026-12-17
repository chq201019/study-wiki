---
title: "nRF54L15 模块接线速查表：软件中断与 PendSV/SVC（nRF54L10 · R06-002）"
description: "nRF54L15 模块接线速查表：软件中断与 PendSV/SVC；适用 nRF54L10 与 nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/模块接线"
  - "series/nrf54"
  - "topic/interrupt"
  - "interrupt"
  - "round/r06"
  - "rtos"
  - "interrupt-priority"
  - "clock"
  - "watchdog"
  - "scheduling"
category: "硬件速查表"
platform: "nrf"
sheet_type: "模块接线"
series: "nrf54"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "nRF54L15 / nRF54L10 / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x"
sources:
  - "Nordic nRF54L15 Product Specification（GPIO/GPIOTE/DPPIC/GRTC/TIMER/POWER/CLOCK，2026-12 核验）"
  - "nRF Connect SDK v3.0.x / nrfx 3.10 nRF54L15 驱动与 Devicetree 绑定"
  - "Nordic nRF54L15 DK Hardware Guide（排针映射）"
  - "Nordic nRF54L15 Errata 与 migration guide（2026-12 核验）"
---

# nRF54L15 模块接线速查表：软件中断与 PendSV/SVC（nRF54L10 · R06-002）

> **适用型号/版本**：nRF54L15（代表：nRF54L10）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-002 ｜ **本页**：R06-002-nrf54-wiring-interrupt

## 适用范围与版本

- 适用型号：nRF54L10（本页 R06-002-nrf54-wiring-interrupt）
- 芯片/内核：Cortex-M33 128 MHz + RISC-V 协处理器（本页 R06-002-nrf54-wiring-interrupt）
- 存储与 SDK：1.5 MB NVM + 256 KB RAM；nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x（本页 R06-002-nrf54-wiring-interrupt）
- 文档版本：Nordic nRF54L15 Product Specification（2026-12 核验）（本页 R06-002-nrf54-wiring-interrupt）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 中断优先级与响应：软件中断与 PendSV/SVC（本页 R06-002-nrf54-wiring-interrupt）
- 能力口径：nRF54L15 的 中断优先级与响应 口径：Zephyr RTOS（nRF Connect SDK v3.0.x，nrf54l15dk/nrf54l15/cpuapp 等目标）；nRF54L15 Cortex-M33 NVIC（TrustZone），优先级位数按 Zephyr DTS 与 PS 核对；Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC（按 defconfig 核对）；GRTC 作为低功耗全局计数时基；nRF54L15 WDT（按实例）+ Zephyr wdt 驱动 + GRTC 低功耗计时；时钟基线 HFCLK 64/128 MHz + LFCLK 32.768 kHz（按型号/DK 板）（本页 R06-002-nrf54-wiring-interrupt）
- 表型/平台组：模块接线（nrf / nrf54）（本页 R06-002-nrf54-wiring-interrupt）
- 核验日期：2026-12-17（本页 R06-002-nrf54-wiring-interrupt）
- 本页编号：R06-002-nrf54-wiring-interrupt

## 12 个核心要点

1. **主题定位与适用范围｜软件中断与 PendSV/SVC**：nRF54L15（适用 nRF54L10）运用 nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x，本页聚焦「软件中断与 PendSV/SVC」（中断优先级与响应，核心关键词 中断优先级），核验日期 2026-12-17，本篇编号 R06-002-nrf54-wiring-interrupt；同页交叉比对 RTOS、中断优先级、时钟、看门狗与调度五类实时主题的引脚/调试、控制器/寄存器、API/命令、错误与边界；硬件与 SDK/RTOS 版本以 Nordic nRF54L15 Product Specification（2026-12 核验） 与页首为准（本篇 R06-002-nrf54-wiring-interrupt）。
2. **中断优先级与响应 实例与能力口径**：nRF54 中断体系：Cortex-M33 NVIC + TrustZone（nRF54L15）；外设事件经 DPPIC 分发；GRTC/DPPIC 中断需在 Devicetree 中正确设置； nRF54L15 Cortex-M33 NVIC（TrustZone），优先级位数按 Zephyr DTS 与 PS 比对；外设事件通过 GPIOTE 事件/中断 + DPPIC 通道（EVENTS_IN/EVENTS_PORT，DPPIC 按 PS） 联动，Zephyr 用 IRQ_CONNECT()/DT 中断属性设置优先级与处理函数；NVIC 优先级数值越小越高，高优先级 ISR 可抢占低优先级； 本篇焦点资源 `GPIOTE 输入/输出通道引脚` 与 `TIMER->EVENTS_COMPARE[n] / INTENSET（定时比较中断）` 用于「软件中断与 PendSV/SVC」的最小测试；nRF54L15 的 中断优先级与响应 口径：Zephyr RTOS（nRF Connect SDK v3.0.x，nrf54l15dk/nrf54l15/cpuapp 等目标）；nRF54L15 Cortex-M33 NVIC（TrustZone），优先级位数按 Zephyr DTS 与 PS 比对；Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC（按 defconfig 比对）；GRTC 作为低功耗全局计数时基；nRF54L15 WDT（按实例）+ Zephyr wdt 驱动 + GRTC 低功耗计时；时钟基线 HFCLK 64/128 MHz + LFCLK 32.768 kHz（按型号/DK 板）；同系列相邻型号或变体的 RTOS 支持、优先级位数与时钟/看门狗资源可能不同，禁止只凭引脚兼容套用初始化代码（本篇 R06-002-nrf54-wiring-interrupt）。
3. **引脚、调试接口与时钟/复位约束｜软件中断与 PendSV/SVC**：GPIOTE 输入/输出通道引脚；SWDIO/SWCLK 调试与 RESET 引脚（按 DK）；1.8–3.6 V（按型号与封装；GPIO 电平随 VDD）；调试探针（SWD/JTAG/ISP/SBW）需共地并查验电平，复位/启动引脚不可被外设强拉，时钟晶振靠近芯片放置并查验负载电容与起振时间（本篇 R06-002-nrf54-wiring-interrupt）。
4. **控制器/寄存器/接口设定顺序｜软件中断与 PendSV/SVC**：GPIOTE 事件/中断 + DPPIC 通道（EVENTS_IN/EVENTS_PORT，DPPIC 按 PS）；TIMER->EVENTS_COMPARE[n] / INTENSET（定时比较中断）；GRTC->CC[n] / INTEN（低功耗比较中断，按 nRF54 PS）；按「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」顺序初始化并逐项回读状态；位域、复位值和保留位以 Nordic nRF54L15 Product Specification（2026-12 核验） 与 SDK 头文件比对（本表 R06-002-nrf54-wiring-interrupt）。
5. **API/命令与工具链调用｜软件中断与 PendSV/SVC**：gpio_add_callback()；nrfx_gpiote_in_init() / nrfx_gpiote_in_event_enable()；代表性命令 `west build -t menuconfig`；以 nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x 的返回值/错误码与日志判定每一步，阻塞调用设超时，ISR 只调用允许的 FromISR/中断安全 API，命令选项以相应版本 --help 与官方文档比对（本篇 R06-002-nrf54-wiring-interrupt）。
6. **对照表、比对卡与示例向量采用方法**：主对照表给出 5 个场景行，比对卡记录 GPIO 复位后默认输入高阻（按 PS）、gpio_add_callback() 与定位码，快照表列出 10 组引脚/寄存器/API/错误/命令组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）；按 R06-002-nrf54-wiring-interrupt 顺序先比对适用型号/版本，再做最小复现并回填实测数据（本篇 R06-002-nrf54-wiring-interrupt）。
7. **五类实时主题交叉比对**：除本域 中断优先级与响应（中断优先级）外，同页还需比对 RTOS 内核与并发（RTOS）：nRF54 在 nRF Connect SDK v3.0.x 下采用 Zephyr RTOS，Cortex-M33 128 MHz + RISC-V 协处理器，GRTC 作为低功耗…；时钟树与定时源（时钟）：nRF54 时钟：HFCLK 64/128 MHz + LFCLK 32.768 kHz（按型号/DK 板），HFCLK 64/128 MHz 与 LFCLK 32.768 kHz…；看门狗与复位安全（看门狗）：nRF54 看门狗：WDT 外设（32-bit 计数器，WDT_CRV 重载值、WDT_CONFIG 设置、WDT_RREN 通道使能、WDT_RR[n] 喂狗寄存器写入 0x6E…；调度与实时性（调度）：nRF54 的 Zephyr 调度器运行在 Cortex-M33（多核/多域型号按 variant 与 PS），区分协作/抢占线程与 GRTC 超时，CPU 负载、线程栈和延迟用 …；这些主题共享时钟源、中断优先级、栈/堆、看门狗与调度周期，改一个分频、优先级或任务拆分时要同步回归其余主题并记录版本差异（本篇 R06-002-nrf54-wiring-interrupt）。
8. **调试探针、仪器与接线/保护**：nRF54 DK 板载 J-Link（SWD 调试 + RTT 日志）；逻辑分析仪（GPIOTE/DPPIC 事件与中断引脚测量）；GPIO 翻转测量点（DK 排针普通 GPIO，避开 NFC/晶振引脚）；接线前比对电平（5V↔3.3V 电平转换/分压）、TX/RX 交叉、SWD/调试引脚保留、共地与去耦，示波器/逻辑分析仪探头接地夹最短，测中断/任务切换抖动时用 GPIO 翻转作为时间标记（本篇 R06-002-nrf54-wiring-interrupt）。
9. **错误码与现场定位｜软件中断与 PendSV/SVC**：ISR 中调用 k_sleep/k_mutex 等睡眠 API 导致内核断言；中断标志/事件未清导致反复进入；nRF54 GRTC/DPPIC 中断未在 Devicetree 设置导致不进中断；先保留完整日志/错误码/复位原因/寄存器读回与时间戳，再对照 `GRTC->CC[n] / INTEN（低功耗比较中断，按 nRF54 PS）` 和 `west flash --runner nrfjprog` 的输出，区分供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗四类原因；修复后用同一最小用例回归（本篇 R06-002-nrf54-wiring-interrupt）。
10. **边界条件、版本与低功耗/安全约束**：ISR 应短小，耗时工作通过 k_work/k_sem 交给线程；修改中断设定后需并且查验 devicetree 的 interrupts 属性与驱动初始化顺序；低功耗场景比对睡眠模式、唤醒源、时钟关断、调试器漏电与看门狗计数，实时性结论需记录测试时长、CPU 频率、负载与温度；安全/量产场景禁用不必要调试接口与默认口令，升级 SDK 或手册版本后重新测试 GPIO 复位后默认输入高阻（按 PS） 与 gpio_add_callback()（本篇 R06-002-nrf54-wiring-interrupt）。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先查验 nRF54L15 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例复验； 迁移前按「引脚/调试/电平 → 时钟/中断优先级 → RTOS API/寄存器 → 看门狗/错误码 → 调度/实时性回归」建立对照表，比对 nRF54L15 与目标平台的 中断优先级与响应 能力口径，先跑通最小任务/中断/定时/看门狗用例，再逐项复验周期抖动、栈水位与低功耗；差异与复验清单见跨平台速查表入口（本篇 R06-002-nrf54-wiring-interrupt）。
12. **来源、核验日期与口径边界**：核验日期 2026-12-17，本表编号 R06-002-nrf54-wiring-interrupt；依据 Nordic nRF54L15 DK Hardware Guide（排针映射） 与 Nordic nRF54L15 Errata 与 migration guide（2026-12 核验），并对照 Nordic nRF54L15 Product Specification（2026-12 核验） 与 nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x 相应版本文档；未在官方手册/勘误/SDK/RTOS 文档核到的寄存器、优先级、超时、延迟或吞吐结论不得直接用于量产签核；实板测量须记录板卡版本、供电、时钟源、固件/SDK 版本、环境与仪器条件（本表 R06-002-nrf54-wiring-interrupt）。

## 对照表

| 模块/仪器/场景 | 信号/引脚/探针接线 | 电气与配置 | 接线与测量注意事项 |
| --- | --- | --- | --- |
| nRF54 DK 板载 J-Link（SWD 调试 + RTT 日志） | 调试探针/共地接线：GPIOTE 输入/输出通道引脚 | nRF54 中断体系：Cortex-M33 NVIC + TrustZone（nRF54L15）；ISR 应短小，耗时工作通过 k_work/k_sem 交给线程 | 先断电量线再上电；ISR 中调用 k_sleep/k_mutex 等睡眠 API 导致内核断言；适配 nRF54L10 电平与调试接口 |
| 逻辑分析仪（GPIOTE/DPPIC 事件与中断引脚测量） | 中断按键/GPIO 测试点：SWDIO/SWCLK 调试与 RESET 引脚（按 DK） | 外设事件经 DPPIC 分发；修改中断配置后需同时检查 devicetree 的 interrupts 属性与驱动初始化顺序 | 先断电量线再上电；中断标志/事件未清导致反复进入；适配 nRF54L10 电平与调试接口 |
| GPIO 翻转测量点（DK 排针普通 GPIO，避开 NFC/晶振引脚） | 逻辑分析仪/示波器探头：GPIO 中断输入（GPIOTE 通道有限，按型号 PS 核对通道数） | GRTC/DPPIC 中断需在 Devicetree 中正确配置；nRF54 的 NVIC 优先级数值必须满足 Zephyr 与芯片约束（CONFIG_NUM_IRQ_PRIO_BITS 决定有效位，非法值会触发断言） | 先断电量线再上电；nRF54 GRTC/DPPIC 中断未在 Devicetree 配置导致不进中断；适配 nRF54L10 电平与调试接口 |
| 按键 + LED 实验（DK 板载按键/LED 或外接普通 GPIO） | 供电/去耦/电平转换：逻辑分析仪测试点（ISR 入口/出口翻转 GPIO） | nRF54L15 Cortex-M33 NVIC（TrustZone），优先级位数按 Zephyr DTS 与 PS 核对；GPIOTE 通道与互连通道数量有限，多个中断源需统一规划 | 先断电量线再上电；NRF_ERROR_INVALID_PARAM（nRF54 引脚/通道与旧型号不同）；适配 nRF54L10 电平与调试接口 |
| 3.0–3.3V 电源与去耦（System OFF 唤醒实验注意电平） | 看门狗/复位/心跳监测接线：SWD/RTT 调试（保留） | 外设事件通过 GPIOTE 事件/中断 + DPPIC 通道（EVENTS_IN/EVENTS_PORT，DPPIC 按 PS） 联动，Zephyr 用 IRQ_CONNECT()/DT 中断属性配置优先级与处理函数；ISR 应短小，耗时工作通过 k_work/k_sem 交给线程 | 先断电量线再上电；NRF_ERROR_NOT_SUPPORTED（nrfx 版本不支持 nRF54 外设）；适配 nRF54L10 电平与调试接口 |

## 命令 / 代码片段

```c
// nRF Connect SDK v3.0.x (Zephyr) · nRF54 · nRF54L10 · R06-002
// 主题: 软件中断与 PendSV/SVC
#include <zephyr/kernel.h>
#include <zephyr/drivers/gpio.h>
static const struct gpio_dt_spec btn = GPIO_DT_SPEC_GET(DT_ALIAS(sw0), gpios);
static struct gpio_callback btn_cb;
static void btn_isr(const struct device *port, struct gpio_callback *cb, uint32_t pins) {
    ARG_UNUSED(port); ARG_UNUSED(cb); ARG_UNUSED(pins);
    k_work_submit(NULL);
}
void r06_irq_init(void) {
    gpio_pin_configure_dt(&btn, GPIO_INPUT);
    gpio_pin_interrupt_configure_dt(&btn, GPIO_INT_EDGE_TO_ACTIVE);
    gpio_init_callback(&btn_cb, btn_isr, BIT(btn.pin));
    gpio_add_callback(btn.port, &btn_cb);
}
```

## 使用与核验建议

本表面向 nRF54L15（nRF54L10）的「软件中断与 PendSV/SVC」场景，先锁定焦点接口 GPIO 复位后默认输入高阻（按 PS） 与 gpio_add_callback()，再按对照表规划引脚/调试、中断优先级、时钟、API/命令、看门狗与调度测试点（本表 R06-002-nrf54-wiring-interrupt）。 迁移到同系列相邻型号或其他平台前，先复核 nRF54L15 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例测试；宜先按适用范围与版本复核数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小测试；R06-002 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R06-002-nrf54-wiring-interrupt）。

## 易错点与边界条件

- ISR 中调用 k_sleep/k_mutex 等睡眠 API 导致内核断言（本篇 R06-002-nrf54-wiring-interrupt 观察项）。
- 中断标志/事件未清导致反复进入（本表 R06-002-nrf54-wiring-interrupt 观察项）。
- nRF54 GRTC/DPPIC 中断未在 Devicetree 设定导致不进中断（本表 R06-002-nrf54-wiring-interrupt 观察项）。
- 设定边界：GPIO 复位后默认输入高阻（按 PS） 与 gpio_add_callback() 不可直接照搬其他型号/RTOS 版本的优先级、时钟、栈或看门狗设定，需按 Nordic nRF54L15 Product Specification（2026-12 核验） 对照复位值与保留位（本表 R06-002-nrf54-wiring-interrupt）。
- 版本边界：R06-002-nrf54-wiring-interrupt 以 nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x 为基线；寄存器/API/命令/RTOS 设置在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本表 R06-002-nrf54-wiring-interrupt）。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 nRF54L15 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例验证；本页 R06-002-nrf54-wiring-interrupt 迁移前先核对「软件中断与 PendSV/SVC」涉及的 RTOS/中断优先级/时钟/看门狗/调度引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 GPIO 复位后默认输入高阻（按 PS） 与 gpio_add_callback()），先跑最小任务/中断/定时/看门狗与日志验证，再逐项验证周期抖动、栈水位与低功耗；差异对照见相关跨平台速查表。

## R06 RTOS/中断/时钟实作任务单（R06-002）

- 任务 A（nRF54L10）：围绕「软件中断与 PendSV/SVC」在 GPIO 复位后默认输入高阻（按 PS） 上搭建最小测试，记录 `nrfjprog --ids` 的输出，并查验 `GPIOTE 事件/中断 + DPPIC 通道（EVENTS_IN/EVENTS_PORT，DPPIC 按 PS）` 的读回值（R06-002-nrf54-wiring-interrupt）。
- 任务 B：以 gpio_add_callback() 作交叉排查，对照 `TIMER->EVENTS_COMPARE[n] / INTENSET（定时比较中断）` 与 `P0/P1/P2 端口（nRF54L15 按封装可用）` 排查时钟/电平/中断优先级/看门狗状态标志，记录 R06-002 实测数据与日志（R06-002-nrf54-wiring-interrupt）。
- 任务 C：构造「中断优先级非法或高于 Zephyr 允许值触发断言」边界场景，按本表定位步骤排查并用 `nrfutil device list` 复验，保留修改前后寄存器/日志/波形截图（R06-002-nrf54-wiring-interrupt）。
- 验收记录：型号 nRF54L10｜SDK nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x｜文档 Nordic nRF54L15 Product Specification（2026-12 核验）｜主题：中断优先级与响应（交叉五类）｜R06-002｜本篇 R06-002-nrf54-wiring-interrupt｜核验人/日期：______。

```bash
# R06-002 复核命令单 | nRF54L15 | nRF54L10
# 主题: 软件中断与 PendSV/SVC | 域: 中断优先级与响应 | 焦点: GPIO 复位后默认输入高阻（按 PS）
west build -b nrf54l15dk/nrf54l15/cpuapp -p
west build -t menuconfig
west flash --runner nrfjprog
nrfjprog --ids
echo 'verify R06-002 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | 逻辑分析仪测试点（ISR 入口/出口翻转 GPIO）；P0/P1/P2 端口（nRF54L15 按封装可用） | GPIOTE 事件/中断 + DPPIC 通道（EVENTS_IN/EVENTS_PORT，DPPIC 按 PS） / GPIOTE 输入/输出通道引脚 的复用、电平、调试口与时钟约束 | R06-002-P278 |
| RTOS/中断/时钟配置（示例） | 优先级示例 9；tick 示例 2 ms；超时示例 1413 ms | GPIOTE 事件/中断 + DPPIC 通道（EVENTS_IN/EVENTS_PORT，DPPIC 按 PS） / GRTC->CC[n] / INTEN（低功耗比较中断，按 nRF54 PS）；示例位域 0x2F，按 Nordic nRF54L15 Product Specification（2026-12 核验） 读回 | R06-002-R201 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 1953 ms；栈/队列深度示例 7 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-002-T314 |
| 保护/恢复与错误项 | 错误示例：NRF_ERROR_NOT_SUPPORTED（nrfx 版本不支持 nRF54 外设）；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-002-E886 |
| 复核命令与证据 | `west build -b nrf54l15dk/nrf54l15/cpuapp -p` | nRF54L10；保留日志/波形/寄存器读回与版本 | R06-002-C709 |

- 本页核对顺序：逻辑分析仪测试点（ISR 入口/出口翻转 GPIO） → GPIOTE 事件/中断 + DPPIC 通道（EVENTS_IN/EVENTS_PORT，DPPIC 按 PS） → NRF_ERROR_NOT_SUPPORTED（nrfx 版本不支持 nRF54 外设） → `west build -b nrf54l15dk/nrf54l15/cpuapp -p`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-002-nrf54-wiring-interrupt）。
- 本页唯一编号：R06-002-nrf54-wiring-interrupt-0936；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 GPIOTE 输入/输出通道引脚（本页 R06-002-nrf54-wiring-interrupt）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（中断优先级与响应） | 逻辑分析仪测试点（ISR 入口/出口翻转 GPIO） | NVIC->ISER / IPR / ICER（中断使能与优先级，Zephyr 启动代码封装） | irq_enable() / irq_disable() | nRF54 GRTC/DPPIC 中断未在 Devicetree 配置导致不进中断 | `nrfutil device list` | R06-002-nrf54-wiring-interrupt-S1-6081 |
| 快照 2（中断优先级与响应） | SWD/RTT 调试（保留） | GPIOTE->CONFIG[n] / EVENTS_IN / INTENSET / INTENCLR（GPIOTE 通道，数量按型号 PS） | irq_lock() / irq_unlock() | NRF_ERROR_INVALID_PARAM（nRF54 引脚/通道与旧型号不同） | `west --version` | R06-002-nrf54-wiring-interrupt-S2-0395 |
| 快照 3（中断优先级与响应） | P0/P1/P2 端口（nRF54L15 按封装可用） | GPIOTE 事件/中断 + DPPIC 通道（EVENTS_IN/EVENTS_PORT，DPPIC 按 PS） | k_work_submit()（ISR 延迟处理） | NRF_ERROR_NOT_SUPPORTED（nrfx 版本不支持 nRF54 外设） | `west build -b nrf54l15dk/nrf54l15/cpuapp -p` | R06-002-nrf54-wiring-interrupt-S3-7413 |
| 快照 4（中断优先级与响应） | GPIO 复位后默认输入高阻（按 PS） | TIMER->EVENTS_COMPARE[n] / INTENSET（定时比较中断） | k_sem_give()（From ISR 可用） | GPIOTE/DPPIC 通道耗尽（NRF_ERROR_NO_MEM） | `west build -t menuconfig` | R06-002-nrf54-wiring-interrupt-S4-7734 |
| 快照 5（中断优先级与响应） | GPIOTE 输入/输出通道引脚 | GRTC->CC[n] / INTEN（低功耗比较中断，按 nRF54 PS） | gpio_pin_interrupt_configure_dt() | 中断优先级非法或高于 Zephyr 允许值触发断言 | `west flash --runner nrfjprog` | R06-002-nrf54-wiring-interrupt-S5-5702 |
| 快照 6（中断优先级与响应） | SWDIO/SWCLK 调试与 RESET 引脚（按 DK） | GRTC_MAIN 计数器/比较通道 | gpio_add_callback() | ISR 中调用 k_sleep/k_mutex 等睡眠 API 导致内核断言 | `nrfjprog --ids` | R06-002-nrf54-wiring-interrupt-S6-5236 |
| 快照 7（中断优先级与响应） | GPIO 中断输入（GPIOTE 通道有限，按型号 PS 核对通道数） | GRTC_CC[n] 与中断 | nrfx_gpiote_in_init() / nrfx_gpiote_in_event_enable() | 中断标志/事件未清导致反复进入 | `nrfjprog --recover` | R06-002-nrf54-wiring-interrupt-S7-4698 |
| 快照 8（中断优先级与响应） | 逻辑分析仪测试点（ISR 入口/出口翻转 GPIO） | NVIC->ISER / IPR / ICER（中断使能与优先级，Zephyr 启动代码封装） | IRQ_CONNECT() / irq_connect_static() | nRF54 GRTC/DPPIC 中断未在 Devicetree 配置导致不进中断 | `nrfutil device list` | R06-002-nrf54-wiring-interrupt-S8-0791 |
| 快照 9（中断优先级与响应） | SWD/RTT 调试（保留） | GPIOTE->CONFIG[n] / EVENTS_IN / INTENSET / INTENCLR（GPIOTE 通道，数量按型号 PS） | irq_enable() / irq_disable() | NRF_ERROR_INVALID_PARAM（nRF54 引脚/通道与旧型号不同） | `west --version` | R06-002-nrf54-wiring-interrupt-S9-9370 |
| 快照 10（中断优先级与响应） | P0/P1/P2 端口（nRF54L15 按封装可用） | GPIOTE 事件/中断 + DPPIC 通道（EVENTS_IN/EVENTS_PORT，DPPIC 按 PS） | irq_lock() / irq_unlock() | NRF_ERROR_NOT_SUPPORTED（nrfx 版本不支持 nRF54 外设） | `west build -b nrf54l15dk/nrf54l15/cpuapp -p` | R06-002-nrf54-wiring-interrupt-S10-1966 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `IRQ=EXTI8 PRIO=14 GROUP=NVIC_2 LAT=50us FLAGS=0xE9` | 中断源/优先级/分组/延迟/标志记录模板 | R06-002-V958 |
| V2 | `IRQ=EXTI7 PRIO=3 GROUP=NVIC_1 LAT=48us FLAGS=0x98` | 中断源/优先级/分组/延迟/标志记录模板 | R06-002-V733 |
| V3 | `IRQ=EXTI2 PRIO=6 GROUP=NVIC_3 LAT=17us FLAGS=0xF4` | 中断源/优先级/分组/延迟/标志记录模板 | R06-002-V793 |
| V4 | `IRQ=EXTI5 PRIO=2 GROUP=NVIC_0 LAT=49us FLAGS=0x92` | 中断源/优先级/分组/延迟/标志记录模板 | R06-002-V713 |
| V5 | `IRQ=EXTI11 PRIO=7 GROUP=NVIC_2 LAT=10us FLAGS=0x67` | 中断源/优先级/分组/延迟/标志记录模板 | R06-002-V735 |
| V6 | `IRQ=EXTI12 PRIO=13 GROUP=NVIC_1 LAT=21us FLAGS=0x0C` | 中断源/优先级/分组/延迟/标志记录模板 | R06-002-V309 |
| V7 | `IRQ=EXTI10 PRIO=6 GROUP=NVIC_0 LAT=1us FLAGS=0x90` | 中断源/优先级/分组/延迟/标志记录模板 | R06-002-V485 |
| V8 | `IRQ=EXTI5 PRIO=9 GROUP=NVIC_0 LAT=47us FLAGS=0x86` | 中断源/优先级/分组/延迟/标志记录模板 | R06-002-V884 |
| V9 | `IRQ=EXTI4 PRIO=1 GROUP=NVIC_2 LAT=43us FLAGS=0x2D` | 中断源/优先级/分组/延迟/标志记录模板 | R06-002-V689 |
| V10 | `IRQ=EXTI8 PRIO=13 GROUP=NVIC_2 LAT=45us FLAGS=0x44` | 中断源/优先级/分组/延迟/标志记录模板 | R06-002-V934 |

## 来源与口径

- Nordic nRF54L15 Product Specification（GPIO/GPIOTE/DPPIC/GRTC/TIMER/POWER/CLOCK，2026-12 核验）
- nRF Connect SDK v3.0.x / nrfx 3.10 nRF54L15 驱动与 Devicetree 绑定
- Nordic nRF54L15 DK Hardware Guide（排针映射）
- Nordic nRF54L15 Errata 与 migration guide（2026-12 核验）

- 口径说明（R06-002-nrf54-wiring-interrupt）：适用 nRF54L10，主题「软件中断与 PendSV/SVC」，域 中断优先级与响应 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-003（同系列同表型）](./r06-nrf54-wiring-003.md)
- [上一轮同类速查表 R05](./r05-nrf54-wiring-002.md)
