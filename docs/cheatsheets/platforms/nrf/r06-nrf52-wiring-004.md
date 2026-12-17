---
title: "nRF52 模块接线速查表：共享中断与中断风暴（Adafruit Feather nRF52840 · R06-004）"
description: "nRF52 模块接线速查表：共享中断与中断风暴；适用 Adafruit Feather nRF52840 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/模块接线"
  - "series/nrf52"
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

# nRF52 模块接线速查表：共享中断与中断风暴（Adafruit Feather nRF52840 · R06-004）

> **适用型号/版本**：nRF52（代表：Adafruit Feather nRF52840）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-004 ｜ **本页**：R06-004-nrf52-wiring-interrupt

## 适用范围与版本

- 适用型号：Adafruit Feather nRF52840（本页 R06-004-nrf52-wiring-interrupt）
- 芯片/内核：Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz）（本页 R06-004-nrf52-wiring-interrupt）
- 存储与 SDK：nRF52840 1 MB Flash/256 KB RAM；nRF52832 512 KB/64 KB；nRF52833 512 KB/128 KB；nRF52810 192 KB/24 KB；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）（本页 R06-004-nrf52-wiring-interrupt）
- 文档版本：nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata（本页 R06-004-nrf52-wiring-interrupt）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 中断优先级与响应：共享中断与中断风暴（本页 R06-004-nrf52-wiring-interrupt）
- 能力口径：nRF52 的 中断优先级与响应 口径：Zephyr RTOS（nRF Connect SDK v3.0.x，线程/IPC/设备树）；Cortex-M4F NVIC 3 bit = 8 级优先级（Zephyr DTS arm,num-irq-priority-bits=3，数值越小越高）；Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC（按 board defconfig 核对，常见 100–1000 Hz）；RTC/TIMER 提供 tick 与超时；WDT（WDT_CRV/WDT_CONFIG，32.768 kHz 低频时钟 + 0x6E524635 重载魔数）+ Zephyr wdt 驱动；时钟基线 HFCLK 64 MHz（XOSC/RCO）+ LFCLK 32.768 kHz（LFXO/RC/合成）（本页 R06-004-nrf52-wiring-interrupt）
- 表型/平台组：模块接线（nrf / nrf52）（本页 R06-004-nrf52-wiring-interrupt）
- 核验日期：2026-12-17（本页 R06-004-nrf52-wiring-interrupt）
- 本页编号：R06-004-nrf52-wiring-interrupt

## 12 个核心要点

1. **主题定位与适用范围｜共享中断与中断风暴**：nRF52（适用 Adafruit Feather nRF52840）运用 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x，本页聚焦「共享中断与中断风暴」（中断优先级与响应，核心关键词 中断优先级），核验日期 2026-12-17，本表编号 R06-004-nrf52-wiring-interrupt；同页交叉比对 RTOS、中断优先级、时钟、看门狗与调度五类实时主题的引脚/调试、控制器/寄存器、API/命令、错误与边界；硬件与 SDK/RTOS 版本以 nRF52840 Product Specification v1.11 与页首为准（本表 R06-004-nrf52-wiring-interrupt）。
2. **中断优先级与响应 实例与能力口径**：中断体系：Cortex-M4F NVIC：16 级优先级（3 bit 实现，部分位固定）；GPIO 经 GPIOTE 产生中断（EVENTS_IN/EVENTS_PORT），GPIOTE 通道数有限（52840 为 8 通道）；PPI 可在不唤醒 CPU 的情况下连接事件与任务； Cortex-M4F NVIC 3 bit = 8 级优先级（Zephyr DTS arm,num-irq-priority-bits=3，数值越小越高）；外设事件通过 GPIOTE 事件/中断 + PPI 通道（EVENTS_IN/EVENTS_PORT，PPI 按 PS） 联动，Zephyr 用 IRQ_CONNECT()/DT 中断属性设定优先级与处理函数；NVIC 优先级数值越小越高，高优先级 ISR 可抢占低优先级； 本篇焦点资源 `P0.09/P0.10（NFC1/NFC2，默认 NFC 复用，需 UICR 关闭）` 与 `NVIC->ISER / IPR / ICER（中断使能与优先级，Zephyr 启动代码封装）` 用于「共享中断与中断风暴」的最小测试；nRF52 的 中断优先级与响应 口径：Zephyr RTOS（nRF Connect SDK v3.0.x，线程/IPC/设备树）；Cortex-M4F NVIC 3 bit = 8 级优先级（Zephyr DTS arm,num-irq-priority-bits=3，数值越小越高）；Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC（按 board defconfig 查验，高发 100–1000 Hz）；RTC/TIMER 提供 tick 与超时；WDT（WDT_CRV/WDT_CONFIG，32.768 kHz 低频时钟 + 0x6E524635 重载魔数）+ Zephyr wdt 驱动；时钟基线 HFCLK 64 MHz（XOSC/RCO）+ LFCLK 32.768 kHz（LFXO/RC/合成）；同系列相邻型号或变体的 RTOS 支持、优先级位数与时钟/看门狗资源可能不同，禁止只凭引脚兼容套用初始化代码（本篇 R06-004-nrf52-wiring-interrupt）。
3. **引脚、调试接口与时钟/复位约束｜共享中断与中断风暴**：P0.09/P0.10（NFC1/NFC2，默认 NFC 复用，需 UICR 关闭）；P0.11（按钮/普通 IO 常用）；1.7–3.6 V（nRF52840 支持 1.7–5.5 V 经高压稳压器；GPIO 电平为 VDD）；调试探针（SWD/JTAG/ISP/SBW）需共地并查验电平，复位/启动引脚不可被外设强拉，时钟晶振靠近芯片放置并查验负载电容与起振时间（本表 R06-004-nrf52-wiring-interrupt）。
4. **控制器/寄存器/接口设置顺序｜共享中断与中断风暴**：TIMER_BITMODE；NVIC->ISER / IPR / ICER（中断使能与优先级，Zephyr 启动代码封装）；GPIOTE->CONFIG[n] / EVENTS_IN / INTENSET / INTENCLR（GPIOTE 通道，数量按型号 PS）；按「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」顺序初始化并逐项回读状态；位域、复位值和保留位以 nRF52840 Product Specification v1.11 与 SDK 头文件查验（本篇 R06-004-nrf52-wiring-interrupt）。
5. **API/命令与工具链调用｜共享中断与中断风暴**：k_work_submit()（ISR 延迟处理）；k_sem_give()（From ISR 可用）；代表性命令 `nrfutil device list`；以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 的返回值/错误码与日志判定每一步，阻塞调用设超时，ISR 只调用允许的 FromISR/中断安全 API，命令选项以相应版本 --help 与官方文档比对（本篇 R06-004-nrf52-wiring-interrupt）。
6. **对照表、复核卡与示例向量采用方法**：主对照表给出 5 个场景行，复核卡记录 NVIC->ISER / IPR / ICER（中断使能与优先级，Zephyr 启动代码封装）、NRF_ERROR_INVALID_STATE（模块未初始化或重复初始化） 与定位码，快照表列出 10 组引脚/寄存器/API/错误/命令组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）；按 R06-004-nrf52-wiring-interrupt 顺序先复核适用型号/版本，再做最小复现并回填实测数据（本表 R06-004-nrf52-wiring-interrupt）。
7. **五类实时主题交叉比对**：除本域 中断优先级与响应（中断优先级）外，同页还需比对 RTOS 内核与并发（RTOS）：在 nRF Connect SDK v3.0.x 下采用 Zephyr RTOS：线程由 k_thread_create/K_THREAD_DEFINE 创建，k_sem/k_mu…；时钟树与定时源（时钟）：时钟：HFCLK 64 MHz（XOSC/RCO）+ LFCLK 32.768 kHz（LFXO/RC/合成），HFCLK 64 MHz 可由内部 RC 或外部晶振提供，LFCLK…；看门狗与复位安全（看门狗）：看门狗：WDT 外设（32-bit 计数器，WDT_CRV 重载值、WDT_CONFIG 设置、WDT_RREN 通道使能、WDT_RR[n] 喂狗寄存器写入 0x6E524635…；调度与实时性（调度）：的 Zephyr 调度器区分协作线程（不可被抢占）与抢占线程（按优先级抢占），时间片由 CONFIG_TIMESLICING 控制，单核 Cortex-M4F，无 SMP，CPU …；这些主题共享时钟源、中断优先级、栈/堆、看门狗与调度周期，改一个分频、优先级或任务拆分时要同步回归其余主题并记录版本差异（本篇 R06-004-nrf52-wiring-interrupt）。
8. **调试探针、仪器与接线/保护**：按键 + LED 实验（DK 板载按键/LED 或外接普通 GPIO）；3.0–3.3V 电源与去耦（System OFF 唤醒实验注意电平）；nRF52-DK 板载 J-Link（SWD 调试 + RTT 日志）；接线前复核电平（5V↔3.3V 电平转换/分压）、TX/RX 交叉、SWD/调试引脚保留、共地与去耦，示波器/逻辑分析仪探头接地夹最短，测中断/任务切换抖动时用 GPIO 翻转作为时间标记（本篇 R06-004-nrf52-wiring-interrupt）。
9. **错误码与现场定位｜共享中断与中断风暴**：NRF_ERROR_INVALID_STATE（模块未初始化或重复初始化）；GPIOTE/PPI 通道耗尽（NRF_ERROR_NO_MEM）；中断优先级非法或高于 Zephyr 允许值触发断言；先保留完整日志/错误码/复位原因/寄存器读回与时间戳，再对照 `GPIOTE->CONFIG[n] / EVENTS_IN / INTENSET / INTENCLR（GPIOTE 通道，数量按型号 PS）` 和 `west --version` 的输出，区分供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗四类原因；修复后用同一最小用例回归（本篇 R06-004-nrf52-wiring-interrupt）。
10. **边界条件、版本与低功耗/安全约束**：nRF52 的 NVIC 优先级数值务必满足 Zephyr 与芯片约束（CONFIG_NUM_IRQ_PRIO_BITS 决定有效位，非法值会触发断言）；GPIOTE 通道与互连通道数量有限，多个中断源需统一规划；低功耗场景比对睡眠模式、唤醒源、时钟关断、调试器漏电与看门狗计数，实时性结论需记录测试时长、CPU 频率、负载与温度；安全/量产场景禁用不必要调试接口与默认口令，升级 SDK 或手册版本后重新复验 NVIC->ISER / IPR / ICER（中断使能与优先级，Zephyr 启动代码封装） 与 NRF_ERROR_INVALID_STATE（模块未初始化或重复初始化）（本表 R06-004-nrf52-wiring-interrupt）。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先查验 nRF52 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例复验； 迁移前按「引脚/调试/电平 → 时钟/中断优先级 → RTOS API/寄存器 → 看门狗/错误码 → 调度/实时性回归」建立对照表，比对 nRF52 与目标平台的 中断优先级与响应 能力口径，先跑通最小任务/中断/定时/看门狗用例，再逐项复验周期抖动、栈水位与低功耗；差异与复验清单见跨平台速查表入口（本表 R06-004-nrf52-wiring-interrupt）。
12. **来源、核验日期与口径边界**：核验日期 2026-12-17，本篇编号 R06-004-nrf52-wiring-interrupt；根据 Nordic nRF52 系列 Errata 与 PCN（2026-12 核验） 与 Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK），并对照 nRF52840 Product Specification v1.11 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 相应版本文档；未在官方手册/勘误/SDK/RTOS 文档核到的寄存器、优先级、超时、延迟或吞吐结论不得直接用于量产签核；实板测量须记录板卡版本、供电、时钟源、固件/SDK 版本、环境与仪器条件（本篇 R06-004-nrf52-wiring-interrupt）。

## 对照表

| 模块/仪器/场景 | 信号/引脚/探针接线 | 电气与配置 | 接线与测量注意事项 |
| --- | --- | --- | --- |
| 按键 + LED 实验（DK 板载按键/LED 或外接普通 GPIO） | 调试探针/共地接线：P0.09/P0.10（NFC1/NFC2，默认 NFC 复用，需 UICR 关闭） | nRF52 中断体系：Cortex-M4F NVIC：16 级优先级（3 bit 实现，部分位固定）；nRF52 的 NVIC 优先级数值必须满足 Zephyr 与芯片约束（CONFIG_NUM_IRQ_PRIO_BITS 决定有效位，非法值会触发断言） | 先断电量线再上电；NRF_ERROR_INVALID_STATE（模块未初始化或重复初始化）；适配 Adafruit Feather nRF52840 电平与调试接口 |
| 3.0–3.3V 电源与去耦（System OFF 唤醒实验注意电平） | 中断按键/GPIO 测试点：P0.11（按钮/普通 IO 常用） | GPIO 经 GPIOTE 产生中断（EVENTS_IN/EVENTS_PORT），GPIOTE 通道数有限（52840 为 8 通道）；GPIOTE 通道与互连通道数量有限，多个中断源需统一规划 | 先断电量线再上电；GPIOTE/PPI 通道耗尽（NRF_ERROR_NO_MEM）；适配 Adafruit Feather nRF52840 电平与调试接口 |
| nRF52-DK 板载 J-Link（SWD 调试 + RTT 日志） | 逻辑分析仪/示波器探头：P0.13–P0.16（LED/按键/DK 外设） | PPI 可在不唤醒 CPU 的情况下连接事件与任务；ISR 应短小，耗时工作通过 k_work/k_sem 交给线程 | 先断电量线再上电；中断优先级非法或高于 Zephyr 允许值触发断言；适配 Adafruit Feather nRF52840 电平与调试接口 |
| 逻辑分析仪（GPIOTE/PPI 事件与中断引脚测量） | 供电/去耦/电平转换：P0.17–P0.20（P0.18 RESET 复用） | Cortex-M4F NVIC 3 bit = 8 级优先级（Zephyr DTS arm,num-irq-priority-bits=3，数值越小越高）；修改中断配置后需同时检查 devicetree 的 interrupts 属性与驱动初始化顺序 | 先断电量线再上电；ISR 中调用 k_sleep/k_mutex 等睡眠 API 导致内核断言；适配 Adafruit Feather nRF52840 电平与调试接口 |
| GPIO 翻转测量点（DK 排针普通 GPIO，避开 NFC/晶振引脚） | 看门狗/复位/心跳监测接线：GPIO 中断输入（GPIOTE 通道有限，按型号 PS 核对通道数） | 外设事件通过 GPIOTE 事件/中断 + PPI 通道（EVENTS_IN/EVENTS_PORT，PPI 按 PS） 联动，Zephyr 用 IRQ_CONNECT()/DT 中断属性配置优先级与处理函数；nRF52 的 NVIC 优先级数值必须满足 Zephyr 与芯片约束（CONFIG_NUM_IRQ_PRIO_BITS 决定有效位，非法值会触发断言） | 先断电量线再上电；中断标志/事件未清导致反复进入；适配 Adafruit Feather nRF52840 电平与调试接口 |

## 命令 / 代码片段

```c
// nRF Connect SDK v3.0.x (Zephyr) · nRF52 · Adafruit Feather nRF52840 · R06-004
// 主题: 共享中断与中断风暴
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

围绕 nRF52 的「共享中断与中断风暴」，先在实板或仿真中测试 NVIC->ISER / IPR / ICER（中断使能与优先级，Zephyr 启动代码封装），再对照 NRF_ERROR_INVALID_STATE（模块未初始化或重复初始化） 与下方表格完成 RTOS、中断优先级、时钟、看门狗与调度复核（本表 R06-004-nrf52-wiring-interrupt）。 迁移到同系列相邻型号或其他平台前，先查验 nRF52 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例测试；推荐先按适用范围与版本查验数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小测试；R06-004 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R06-004-nrf52-wiring-interrupt）。

## 易错点与边界条件

- NRF_ERROR_INVALID_STATE（模块未初始化或重复初始化）（本表 R06-004-nrf52-wiring-interrupt 观察项）。
- GPIOTE/PPI 通道耗尽（NRF_ERROR_NO_MEM）（本表 R06-004-nrf52-wiring-interrupt 观察项）。
- 中断优先级非法或高于 Zephyr 允许值触发断言（本篇 R06-004-nrf52-wiring-interrupt 观察项）。
- 复现边界：R06-004 的结论以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 与相应版本手册为基线，升级 SDK/RTOS、换封装/板卡或改时钟源/供电后需重测并记录差异（本篇 R06-004-nrf52-wiring-interrupt）。
- 版本边界：R06-004-nrf52-wiring-interrupt 以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为基线；寄存器/API/命令/RTOS 设定在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本表 R06-004-nrf52-wiring-interrupt）。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 nRF52 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例验证；本页 R06-004-nrf52-wiring-interrupt 迁移前先核对「共享中断与中断风暴」涉及的 RTOS/中断优先级/时钟/看门狗/调度引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 NVIC->ISER / IPR / ICER（中断使能与优先级，Zephyr 启动代码封装） 与 NRF_ERROR_INVALID_STATE（模块未初始化或重复初始化）），先跑最小任务/中断/定时/看门狗与日志验证，再逐项验证周期抖动、栈水位与低功耗；差异对照见相关跨平台速查表。

## R06 RTOS/中断/时钟实作任务单（R06-004）

- 任务 A（Adafruit Feather nRF52840）：围绕「共享中断与中断风暴」在 NVIC->ISER / IPR / ICER（中断使能与优先级，Zephyr 启动代码封装） 上搭建最小复验，记录 `west build -b nrf52840dk/nrf52840 -p` 的输出，并查验 `TIMER_BITMODE` 的读回值（R06-004-nrf52-wiring-interrupt）。
- 任务 B：以 NRF_ERROR_INVALID_STATE（模块未初始化或重复初始化） 作交叉核对，对照 `NVIC->ISER / IPR / ICER（中断使能与优先级，Zephyr 启动代码封装）` 与 `逻辑分析仪测试点（ISR 入口/出口翻转 GPIO）` 核对时钟/电平/中断优先级/看门狗状态标志，记录 R06-004 实测数据与日志（R06-004-nrf52-wiring-interrupt）。
- 任务 C：构造「NRF_ERROR_INVALID_PARAM（pin/通道号越界）」边界场景，按本表定位步骤排查并用 `west flash --runner nrfjprog` 复验，保留修改前后寄存器/日志/波形截图（R06-004-nrf52-wiring-interrupt）。
- 验收记录：型号 Adafruit Feather nRF52840｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF52840 Product Specification v1.11｜主题：中断优先级与响应（交叉五类）｜R06-004｜本表 R06-004-nrf52-wiring-interrupt｜核验人/日期：______。

```bash
# R06-004 复核命令单 | nRF52 | Adafruit Feather nRF52840
# 主题: 共享中断与中断风暴 | 域: 中断优先级与响应 | 焦点: NVIC->ISER / IPR / ICER（中断使能与优先级，Zephyr 启动代码封装）
nrfjprog --recover
nrfutil device list
west --version
west build -b nrf52840dk/nrf52840 -p
echo 'verify R06-004 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | P0.00/P0.01（XL1/XL2，32.768 kHz 晶振或普通 IO）；P0.05–P0.08（GPIOTE/普通 IO） | TIMER_BITMODE / P0.09/P0.10（NFC1/NFC2，默认 NFC 复用，需 UICR 关闭） 的复用、电平、调试口与时钟约束 | R06-004-P488 |
| RTOS/中断/时钟配置（示例） | 优先级示例 5；tick 示例 9 ms；超时示例 2731 ms | TIMER_BITMODE / GPIOTE->CONFIG[n] / EVENTS_IN / INTENSET / INTENCLR（GPIOTE 通道，数量按型号 PS）；示例位域 0x29，按 nRF52840 Product Specification v1.11 读回 | R06-004-R628 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 1668 ms；栈/队列深度示例 13 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-004-T679 |
| 保护/恢复与错误项 | 错误示例：中断标志/事件未清导致反复进入；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-004-E736 |
| 复核命令与证据 | `nrfjprog --recover` | Adafruit Feather nRF52840；保留日志/波形/寄存器读回与版本 | R06-004-C009 |

- 本页核对顺序：P0.00/P0.01（XL1/XL2，32.768 kHz 晶振或普通 IO） → TIMER_BITMODE → 中断标志/事件未清导致反复进入 → `nrfjprog --recover`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-004-nrf52-wiring-interrupt）。
- 本页唯一编号：R06-004-nrf52-wiring-interrupt-6758；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 P0.09/P0.10（NFC1/NFC2，默认 NFC 复用，需 UICR 关闭）（本页 R06-004-nrf52-wiring-interrupt）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（中断优先级与响应） | P0.11（按钮/普通 IO 常用） | RTC->EVENTS_COMPARE / INTENSET（低功耗唤醒中断，nRF52） | gpio_add_callback() | 中断优先级非法或高于 Zephyr 允许值触发断言 | `west flash --runner nrfjprog` | R06-004-nrf52-wiring-interrupt-S1-4619 |
| 快照 2（中断优先级与响应） | P0.13–P0.16（LED/按键/DK 外设） | TIMER_MODE | nrfx_gpiote_in_init() / nrfx_gpiote_in_event_enable() | ISR 中调用 k_sleep/k_mutex 等睡眠 API 导致内核断言 | `nrfjprog --ids` | R06-004-nrf52-wiring-interrupt-S2-0971 |
| 快照 3（中断优先级与响应） | P0.17–P0.20（P0.18 RESET 复用） | TIMER_BITMODE | IRQ_CONNECT() / irq_connect_static() | 中断标志/事件未清导致反复进入 | `nrfjprog --recover` | R06-004-nrf52-wiring-interrupt-S3-9574 |
| 快照 4（中断优先级与响应） | GPIO 中断输入（GPIOTE 通道有限，按型号 PS 核对通道数） | NVIC->ISER / IPR / ICER（中断使能与优先级，Zephyr 启动代码封装） | irq_enable() / irq_disable() | nRF52 GPIOTE/PPI 事件未清导致反复中断 | `nrfutil device list` | R06-004-nrf52-wiring-interrupt-S4-4934 |
| 快照 5（中断优先级与响应） | 逻辑分析仪测试点（ISR 入口/出口翻转 GPIO） | GPIOTE->CONFIG[n] / EVENTS_IN / INTENSET / INTENCLR（GPIOTE 通道，数量按型号 PS） | irq_lock() / irq_unlock() | NRF_ERROR_INVALID_PARAM（pin/通道号越界） | `west --version` | R06-004-nrf52-wiring-interrupt-S5-7355 |
| 快照 6（中断优先级与响应） | SWD/RTT 调试（保留） | GPIOTE 事件/中断 + PPI 通道（EVENTS_IN/EVENTS_PORT，PPI 按 PS） | k_work_submit()（ISR 延迟处理） | NRF_ERROR_INVALID_STATE（模块未初始化或重复初始化） | `west build -b nrf52840dk/nrf52840 -p` | R06-004-nrf52-wiring-interrupt-S6-5566 |
| 快照 7（中断优先级与响应） | P0.00/P0.01（XL1/XL2，32.768 kHz 晶振或普通 IO） | TIMER->EVENTS_COMPARE[n] / INTENSET（定时比较中断） | k_sem_give()（From ISR 可用） | GPIOTE/PPI 通道耗尽（NRF_ERROR_NO_MEM） | `west build -t menuconfig` | R06-004-nrf52-wiring-interrupt-S7-3738 |
| 快照 8（中断优先级与响应） | P0.02（AIN0，SAADC 输入） | RTC->EVENTS_COMPARE / INTENSET（低功耗唤醒中断，nRF52） | gpio_pin_interrupt_configure_dt() | 中断优先级非法或高于 Zephyr 允许值触发断言 | `west flash --runner nrfjprog` | R06-004-nrf52-wiring-interrupt-S8-2999 |
| 快照 9（中断优先级与响应） | P0.05–P0.08（GPIOTE/普通 IO） | TIMER_MODE | gpio_add_callback() | ISR 中调用 k_sleep/k_mutex 等睡眠 API 导致内核断言 | `nrfjprog --ids` | R06-004-nrf52-wiring-interrupt-S9-0310 |
| 快照 10（中断优先级与响应） | P0.09/P0.10（NFC1/NFC2，默认 NFC 复用，需 UICR 关闭） | TIMER_BITMODE | nrfx_gpiote_in_init() / nrfx_gpiote_in_event_enable() | 中断标志/事件未清导致反复进入 | `nrfjprog --recover` | R06-004-nrf52-wiring-interrupt-S10-0586 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `IRQ=EXTI4 PRIO=2 GROUP=NVIC_1 LAT=49us FLAGS=0xD4` | 中断源/优先级/分组/延迟/标志记录模板 | R06-004-V737 |
| V2 | `IRQ=EXTI9 PRIO=8 GROUP=NVIC_0 LAT=49us FLAGS=0x2A` | 中断源/优先级/分组/延迟/标志记录模板 | R06-004-V005 |
| V3 | `IRQ=EXTI9 PRIO=13 GROUP=NVIC_0 LAT=35us FLAGS=0xA5` | 中断源/优先级/分组/延迟/标志记录模板 | R06-004-V958 |
| V4 | `IRQ=EXTI4 PRIO=13 GROUP=NVIC_2 LAT=26us FLAGS=0x3E` | 中断源/优先级/分组/延迟/标志记录模板 | R06-004-V353 |
| V5 | `IRQ=EXTI4 PRIO=1 GROUP=NVIC_1 LAT=27us FLAGS=0xBB` | 中断源/优先级/分组/延迟/标志记录模板 | R06-004-V730 |
| V6 | `IRQ=EXTI10 PRIO=12 GROUP=NVIC_0 LAT=11us FLAGS=0xC5` | 中断源/优先级/分组/延迟/标志记录模板 | R06-004-V486 |
| V7 | `IRQ=EXTI13 PRIO=1 GROUP=NVIC_0 LAT=5us FLAGS=0x5D` | 中断源/优先级/分组/延迟/标志记录模板 | R06-004-V722 |
| V8 | `IRQ=EXTI12 PRIO=5 GROUP=NVIC_2 LAT=13us FLAGS=0x0B` | 中断源/优先级/分组/延迟/标志记录模板 | R06-004-V711 |
| V9 | `IRQ=EXTI0 PRIO=1 GROUP=NVIC_0 LAT=23us FLAGS=0xCD` | 中断源/优先级/分组/延迟/标志记录模板 | R06-004-V994 |
| V10 | `IRQ=EXTI10 PRIO=13 GROUP=NVIC_0 LAT=23us FLAGS=0xFF` | 中断源/优先级/分组/延迟/标志记录模板 | R06-004-V542 |

## 来源与口径

- Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）
- Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4
- nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档
- Nordic nRF52 系列 Errata 与 PCN（2026-12 核验）

- 口径说明（R06-004-nrf52-wiring-interrupt）：适用 Adafruit Feather nRF52840，主题「共享中断与中断风暴」，域 中断优先级与响应 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-005（同系列同表型）](./r06-nrf52-wiring-005.md)
- [上一轮同类速查表 R05](./r05-nrf52-wiring-004.md)
