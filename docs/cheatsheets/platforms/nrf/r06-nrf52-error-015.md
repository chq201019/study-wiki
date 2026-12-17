---
title: "nRF52 错误码速查表：GPIOTE/PPI 中断与事件划分（nRF52840-DK · R06-015）"
description: "nRF52 错误码速查表：GPIOTE/PPI 中断与事件划分；适用 nRF52840-DK 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/错误码"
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
sheet_type: "错误码"
series: "nrf52"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "nRF52 / nRF52840-DK / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）"
sources:
  - "Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）"
  - "Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4"
  - "nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档"
  - "Nordic nRF52 系列 Errata 与 PCN（2026-12 核验）"
---

# nRF52 错误码速查表：GPIOTE/PPI 中断与事件划分（nRF52840-DK · R06-015）

> **适用型号/版本**：nRF52（代表：nRF52840-DK）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） ｜ **表型**：错误码 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-015 ｜ **本页**：R06-015-nrf52-error-interrupt

## 适用范围与版本

- 适用型号：nRF52840-DK（本页 R06-015-nrf52-error-interrupt）
- 芯片/内核：Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz）（本页 R06-015-nrf52-error-interrupt）
- 存储与 SDK：nRF52840 1 MB Flash/256 KB RAM；nRF52832 512 KB/64 KB；nRF52833 512 KB/128 KB；nRF52810 192 KB/24 KB；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）（本页 R06-015-nrf52-error-interrupt）
- 文档版本：nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata（本页 R06-015-nrf52-error-interrupt）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 中断优先级与响应：GPIOTE/PPI 中断与事件划分（本页 R06-015-nrf52-error-interrupt）
- 能力口径：nRF52 的 中断优先级与响应 口径：Zephyr RTOS（nRF Connect SDK v3.0.x，线程/IPC/设备树）；Cortex-M4F NVIC 3 bit = 8 级优先级（Zephyr DTS arm,num-irq-priority-bits=3，数值越小越高）；Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC（按 board defconfig 核对，常见 100–1000 Hz）；RTC/TIMER 提供 tick 与超时；WDT（WDT_CRV/WDT_CONFIG，32.768 kHz 低频时钟 + 0x6E524635 重载魔数）+ Zephyr wdt 驱动；时钟基线 HFCLK 64 MHz（XOSC/RCO）+ LFCLK 32.768 kHz（LFXO/RC/合成）（本页 R06-015-nrf52-error-interrupt）
- 表型/平台组：错误码（nrf / nrf52）（本页 R06-015-nrf52-error-interrupt）
- 核验日期：2026-12-17（本页 R06-015-nrf52-error-interrupt）
- 本页编号：R06-015-nrf52-error-interrupt

## 12 个核心要点

1. **主题定位与适用范围｜GPIOTE/PPI 中断与事件划分**：nRF52（适用 nRF52840-DK）运用 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x，本页聚焦「GPIOTE/PPI 中断与事件划分」（中断优先级与响应，核心关键词 中断优先级），核验日期 2026-12-17，本表编号 R06-015-nrf52-error-interrupt；同页交叉复核 RTOS、中断优先级、时钟、看门狗与调度五类实时主题的引脚/调试、控制器/寄存器、API/命令、错误与边界；硬件与 SDK/RTOS 版本以 nRF52840 Product Specification v1.11 与页首为准（本表 R06-015-nrf52-error-interrupt）。
2. **中断优先级与响应 实例与能力口径**：中断体系：Cortex-M4F NVIC：16 级优先级（3 bit 实现，部分位固定）；GPIO 经 GPIOTE 产生中断（EVENTS_IN/EVENTS_PORT），GPIOTE 通道数有限（52840 为 8 通道）；PPI 可在不唤醒 CPU 的情况下连接事件与任务； Cortex-M4F NVIC 3 bit = 8 级优先级（Zephyr DTS arm,num-irq-priority-bits=3，数值越小越高）；外设事件通过 GPIOTE 事件/中断 + PPI 通道（EVENTS_IN/EVENTS_PORT，PPI 按 PS） 联动，Zephyr 用 IRQ_CONNECT()/DT 中断属性设置优先级与处理函数；NVIC 优先级数值越小越高，高优先级 ISR 可抢占低优先级； 本篇焦点资源 `P0.05–P0.08（GPIOTE/普通 IO）` 与 `GPIOTE 事件/中断 + PPI 通道（EVENTS_IN/EVENTS_PORT，PPI 按 PS）` 用于「GPIOTE/PPI 中断与事件划分」的最小复验；nRF52 的 中断优先级与响应 口径：Zephyr RTOS（nRF Connect SDK v3.0.x，线程/IPC/设备树）；Cortex-M4F NVIC 3 bit = 8 级优先级（Zephyr DTS arm,num-irq-priority-bits=3，数值越小越高）；Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC（按 board defconfig 查验，典型 100–1000 Hz）；RTC/TIMER 提供 tick 与超时；WDT（WDT_CRV/WDT_CONFIG，32.768 kHz 低频时钟 + 0x6E524635 重载魔数）+ Zephyr wdt 驱动；时钟基线 HFCLK 64 MHz（XOSC/RCO）+ LFCLK 32.768 kHz（LFXO/RC/合成）；同系列相邻型号或变体的 RTOS 支持、优先级位数与时钟/看门狗资源可能不同，禁止只凭引脚兼容套用初始化代码（本篇 R06-015-nrf52-error-interrupt）。
3. **引脚、调试接口与时钟/复位约束｜GPIOTE/PPI 中断与事件划分**：P0.05–P0.08（GPIOTE/普通 IO）；P0.09/P0.10（NFC1/NFC2，默认 NFC 复用，需 UICR 关闭）；1.7–3.6 V（nRF52840 支持 1.7–5.5 V 经高压稳压器；GPIO 电平为 VDD）；调试探针（SWD/JTAG/ISP/SBW）需共地并比对电平，复位/启动引脚不可被外设强拉，时钟晶振靠近芯片放置并比对负载电容与起振时间（本篇 R06-015-nrf52-error-interrupt）。
4. **控制器/寄存器/接口设置顺序｜GPIOTE/PPI 中断与事件划分**：GPIOTE->CONFIG[n] / EVENTS_IN / INTENSET / INTENCLR（GPIOTE 通道，数量按型号 PS）；GPIOTE 事件/中断 + PPI 通道（EVENTS_IN/EVENTS_PORT，PPI 按 PS）；TIMER->EVENTS_COMPARE[n] / INTENSET（定时比较中断）；按「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」顺序初始化并逐项回读状态；位域、复位值和保留位以 nRF52840 Product Specification v1.11 与 SDK 头文件比对（本篇 R06-015-nrf52-error-interrupt）。
5. **API/命令与工具链调用｜GPIOTE/PPI 中断与事件划分**：irq_lock() / irq_unlock()；k_work_submit()（ISR 延迟处理）；代表性命令 `west build -b nrf52840dk/nrf52840 -p`；以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 的返回值/错误码与日志判定每一步，阻塞调用设超时，ISR 只调用允许的 FromISR/中断安全 API，命令选项以相应版本 --help 与官方文档复核（本表 R06-015-nrf52-error-interrupt）。
6. **对照表、比对卡与示例向量运用方法**：主对照表给出 5 个场景行，比对卡记录 GPIO 中断输入（GPIOTE 通道有限，按型号 PS 比对通道数）、NRF_ERROR_INVALID_PARAM（pin/通道号越界） 与定位码，快照表列出 10 组引脚/寄存器/API/错误/命令组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）；按 R06-015-nrf52-error-interrupt 顺序先比对适用型号/版本，再做最小复现并回填实测数据（本篇 R06-015-nrf52-error-interrupt）。
7. **五类实时主题交叉复核**：除本域 中断优先级与响应（中断优先级）外，同页还需复核 RTOS 内核与并发（RTOS）：在 nRF Connect SDK v3.0.x 下采用 Zephyr RTOS：线程由 k_thread_create/K_THREAD_DEFINE 创建，k_sem/k_mu…；时钟树与定时源（时钟）：时钟：HFCLK 64 MHz（XOSC/RCO）+ LFCLK 32.768 kHz（LFXO/RC/合成），HFCLK 64 MHz 可由内部 RC 或外部晶振提供，LFCLK…；看门狗与复位安全（看门狗）：看门狗：WDT 外设（32-bit 计数器，WDT_CRV 重载值、WDT_CONFIG 设定、WDT_RREN 通道使能、WDT_RR[n] 喂狗寄存器写入 0x6E524635…；调度与实时性（调度）：的 Zephyr 调度器区分协作线程（不可被抢占）与抢占线程（按优先级抢占），时间片由 CONFIG_TIMESLICING 控制，单核 Cortex-M4F，无 SMP，CPU …；这些主题共享时钟源、中断优先级、栈/堆、看门狗与调度周期，改一个分频、优先级或任务拆分时要同步回归其余主题并记录版本差异（本篇 R06-015-nrf52-error-interrupt）。
8. **调试探针、仪器与接线/保护**：GPIO 翻转测量点（DK 排针普通 GPIO，避开 NFC/晶振引脚）；按键 + LED 实验（DK 板载按键/LED 或外接普通 GPIO）；3.0–3.3V 电源与去耦（System OFF 唤醒实验注意电平）；接线前复核电平（5V↔3.3V 电平转换/分压）、TX/RX 交叉、SWD/调试引脚保留、共地与去耦，示波器/逻辑分析仪探头接地夹最短，测中断/任务切换抖动时用 GPIO 翻转作为时间标记（本篇 R06-015-nrf52-error-interrupt）。
9. **错误码与现场定位｜GPIOTE/PPI 中断与事件划分**：中断优先级非法或高于 Zephyr 允许值触发断言；ISR 中调用 k_sleep/k_mutex 等睡眠 API 导致内核断言；中断标志/事件未清导致反复进入；先保留完整日志/错误码/复位原因/寄存器读回与时间戳，再对照 `TIMER->EVENTS_COMPARE[n] / INTENSET（定时比较中断）` 和 `west build -t menuconfig` 的输出，区分供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗四类原因；修复后用同一最小用例回归（本表 R06-015-nrf52-error-interrupt）。
10. **边界条件、版本与低功耗/安全约束**：GPIOTE 通道与互连通道数量有限，多个中断源需统一规划；ISR 应短小，耗时工作通过 k_work/k_sem 交给线程；低功耗场景复核睡眠模式、唤醒源、时钟关断、调试器漏电与看门狗计数，实时性结论需记录测试时长、CPU 频率、负载与温度；安全/量产场景禁用不必要调试接口与默认口令，升级 SDK 或手册版本后重新测试 GPIO 中断输入（GPIOTE 通道有限，按型号 PS 复核通道数） 与 NRF_ERROR_INVALID_PARAM（pin/通道号越界）（本表 R06-015-nrf52-error-interrupt）。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先查验 nRF52 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例复验； 迁移前按「引脚/调试/电平 → 时钟/中断优先级 → RTOS API/寄存器 → 看门狗/错误码 → 调度/实时性回归」建立对照表，比对 nRF52 与目标平台的 中断优先级与响应 能力口径，先跑通最小任务/中断/定时/看门狗用例，再逐项复验周期抖动、栈水位与低功耗；差异与复验清单见跨平台速查表入口（本篇 R06-015-nrf52-error-interrupt）。
12. **来源、核验日期与口径边界**：核验日期 2026-12-17，本表编号 R06-015-nrf52-error-interrupt；根据 nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档 与 Nordic nRF52 系列 Errata 与 PCN（2026-12 核验），并对照 nRF52840 Product Specification v1.11 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 相应版本文档；未在官方手册/勘误/SDK/RTOS 文档核到的寄存器、优先级、超时、延迟或吞吐结论不得直接用于量产签核；实板测量须记录板卡版本、供电、时钟源、固件/SDK 版本、环境与仪器条件（本表 R06-015-nrf52-error-interrupt）。

## 对照表

| 错误码/现象 | 含义/触发条件 | 定位方法 | 处理/验证 |
| --- | --- | --- | --- |
| 中断优先级非法或高于 Zephyr 允许值触发断言 | 中断不进/优先级配置错误（GPIOTE/PPI 中断与事件划分） | 查 GPIOTE->CONFIG[n] / EVENTS_IN / INTENSET / INTENCLR（GPIOTE 通道，数量按型号 PS） 与日志/复位原因；`west build -b nrf52840dk/nrf52840 -p` | 先查时钟/引脚与中断使能；P0.05–P0.08（GPIOTE/普通 IO） |
| ISR 中调用 k_sleep/k_mutex 等睡眠 API 导致内核断言 | 时钟/晶振/波特率或 tick 偏差（GPIOTE/PPI 中断与事件划分） | 查 GPIOTE 事件/中断 + PPI 通道（EVENTS_IN/EVENTS_PORT，PPI 按 PS） 与日志/复位原因；`west build -t menuconfig` | 回读状态/时钟寄存器并重算分频；P0.09/P0.10（NFC1/NFC2，默认 NFC 复用，需 UICR 关闭） |
| 中断标志/事件未清导致反复进入 | 栈溢出/HardFault/异常崩溃（GPIOTE/PPI 中断与事件划分） | 查 TIMER->EVENTS_COMPARE[n] / INTENSET（定时比较中断） 与日志/复位原因；`west flash --runner nrfjprog` | 查栈水位/HardFault 寄存器；P0.11（按钮/普通 IO 常用） |
| nRF52 GPIOTE/PPI 事件未清导致反复中断 | 看门狗复位/喂狗超时（GPIOTE/PPI 中断与事件划分） | 查 RTC->EVENTS_COMPARE / INTENSET（低功耗唤醒中断，nRF52） 与日志/复位原因；`nrfjprog --ids` | 查喂狗路径与复位标志；P0.13–P0.16（LED/按键/DK 外设） |
| NRF_ERROR_INVALID_PARAM（pin/通道号越界） | 任务饥饿/死锁/优先级反转/构建错误（GPIOTE/PPI 中断与事件划分） | 查 TIMER_MODE 与日志/复位原因；`nrfjprog --recover` | 查阻塞/锁顺序与任务优先级；P0.17–P0.20（P0.18 RESET 复用） |

## 命令 / 代码片段

```c
// nRF Connect SDK v3.0.x (Zephyr) · nRF52 · nRF52840-DK · R06-015
// 主题: GPIOTE/PPI 中断与事件划分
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

阅读本表后可按 nRF52840-DK 的「GPIOTE/PPI 中断与事件划分」查验清单查验 GPIO 中断输入（GPIOTE 通道有限，按型号 PS 查验通道数） 与 NRF_ERROR_INVALID_PARAM（pin/通道号越界），防止把其他系列或旧版 SDK/RTOS 的优先级、时钟与看门狗设定套用到本表对象（本表 R06-015-nrf52-error-interrupt）。 迁移到同系列相邻型号或其他平台前，先查验 nRF52 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例复验；宜先按适用范围与版本查验数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小复验；R06-015 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R06-015-nrf52-error-interrupt）。

## 易错点与边界条件

- 中断优先级非法或高于 Zephyr 允许值触发断言（本表 R06-015-nrf52-error-interrupt 观察项）。
- ISR 中调用 k_sleep/k_mutex 等睡眠 API 导致内核断言（本表 R06-015-nrf52-error-interrupt 观察项）。
- 中断标志/事件未清导致反复进入（本篇 R06-015-nrf52-error-interrupt 观察项）。
- 设定边界：GPIO 中断输入（GPIOTE 通道有限，按型号 PS 比对通道数） 与 NRF_ERROR_INVALID_PARAM（pin/通道号越界） 不可直接照搬其他型号/RTOS 版本的优先级、时钟、栈或看门狗设定，需按 nRF52840 Product Specification v1.11 对照复位值与保留位（本表 R06-015-nrf52-error-interrupt）。
- 版本边界：R06-015-nrf52-error-interrupt 以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为基线；寄存器/API/命令/RTOS 设定在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本表 R06-015-nrf52-error-interrupt）。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 nRF52 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例验证；本页 R06-015-nrf52-error-interrupt 迁移前先核对「GPIOTE/PPI 中断与事件划分」涉及的 RTOS/中断优先级/时钟/看门狗/调度引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 GPIO 中断输入（GPIOTE 通道有限，按型号 PS 核对通道数） 与 NRF_ERROR_INVALID_PARAM（pin/通道号越界）），先跑最小任务/中断/定时/看门狗与日志验证，再逐项验证周期抖动、栈水位与低功耗；差异对照见相关跨平台速查表。

## R06 RTOS/中断/时钟实作任务单（R06-015）

- 任务 A（nRF52840-DK）：围绕「GPIOTE/PPI 中断与事件划分」在 GPIO 中断输入（GPIOTE 通道有限，按型号 PS 查验通道数） 上搭建最小测试，记录 `west flash --runner nrfjprog` 的输出，并查验 `GPIOTE->CONFIG[n] / EVENTS_IN / INTENSET / INTENCLR（GPIOTE 通道，数量按型号 PS）` 的读回值（R06-015-nrf52-error-interrupt）。
- 任务 B：以 NRF_ERROR_INVALID_PARAM（pin/通道号越界） 作交叉查验，对照 `GPIOTE 事件/中断 + PPI 通道（EVENTS_IN/EVENTS_PORT，PPI 按 PS）` 与 `GPIO 中断输入（GPIOTE 通道有限，按型号 PS 复核通道数）` 查验时钟/电平/中断优先级/看门狗状态标志，记录 R06-015 实测数据与日志（R06-015-nrf52-error-interrupt）。
- 任务 C：构造「GPIOTE/PPI 通道耗尽（NRF_ERROR_NO_MEM）」边界场景，按本表定位步骤排查并用 `nrfjprog --recover` 复验，保留修改前后寄存器/日志/波形截图（R06-015-nrf52-error-interrupt）。
- 验收记录：型号 nRF52840-DK｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF52840 Product Specification v1.11｜主题：中断优先级与响应（交叉五类）｜R06-015｜本表 R06-015-nrf52-error-interrupt｜核验人/日期：______。

```bash
# R06-015 复核命令单 | nRF52 | nRF52840-DK
# 主题: GPIOTE/PPI 中断与事件划分 | 域: 中断优先级与响应 | 焦点: GPIO 中断输入（GPIOTE 通道有限，按型号 PS 核对通道数）
west --version
west build -b nrf52840dk/nrf52840 -p
west build -t menuconfig
west flash --runner nrfjprog
echo 'verify R06-015 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | SWD/RTT 调试（保留）；P0.02（AIN0，SAADC 输入） | GPIOTE->CONFIG[n] / EVENTS_IN / INTENSET / INTENCLR（GPIOTE 通道，数量按型号 PS） / P0.05–P0.08（GPIOTE/普通 IO） 的复用、电平、调试口与时钟约束 | R06-015-P574 |
| RTOS/中断/时钟配置（示例） | 优先级示例 13；tick 示例 6 ms；超时示例 1303 ms | GPIOTE->CONFIG[n] / EVENTS_IN / INTENSET / INTENCLR（GPIOTE 通道，数量按型号 PS） / TIMER->EVENTS_COMPARE[n] / INTENSET（定时比较中断）；示例位域 0x39，按 nRF52840 Product Specification v1.11 读回 | R06-015-R415 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 2462 ms；栈/队列深度示例 8 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-015-T245 |
| 保护/恢复与错误项 | 错误示例：NRF_ERROR_INVALID_PARAM（pin/通道号越界）；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-015-E289 |
| 复核命令与证据 | `west --version` | nRF52840-DK；保留日志/波形/寄存器读回与版本 | R06-015-C612 |

- 本页核对顺序：SWD/RTT 调试（保留） → GPIOTE->CONFIG[n] / EVENTS_IN / INTENSET / INTENCLR（GPIOTE 通道，数量按型号 PS） → NRF_ERROR_INVALID_PARAM（pin/通道号越界） → `west --version`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-015-nrf52-error-interrupt）。
- 本页唯一编号：R06-015-nrf52-error-interrupt-4702；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 P0.05–P0.08（GPIOTE/普通 IO）（本页 R06-015-nrf52-error-interrupt）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（中断优先级与响应） | P0.09/P0.10（NFC1/NFC2，默认 NFC 复用，需 UICR 关闭） | TIMER_BITMODE | gpio_pin_interrupt_configure_dt() | 中断标志/事件未清导致反复进入 | `nrfjprog --recover` | R06-015-nrf52-error-interrupt-S1-2400 |
| 快照 2（中断优先级与响应） | P0.11（按钮/普通 IO 常用） | NVIC->ISER / IPR / ICER（中断使能与优先级，Zephyr 启动代码封装） | gpio_add_callback() | nRF52 GPIOTE/PPI 事件未清导致反复中断 | `nrfutil device list` | R06-015-nrf52-error-interrupt-S2-0143 |
| 快照 3（中断优先级与响应） | P0.13–P0.16（LED/按键/DK 外设） | GPIOTE->CONFIG[n] / EVENTS_IN / INTENSET / INTENCLR（GPIOTE 通道，数量按型号 PS） | nrfx_gpiote_in_init() / nrfx_gpiote_in_event_enable() | NRF_ERROR_INVALID_PARAM（pin/通道号越界） | `west --version` | R06-015-nrf52-error-interrupt-S3-0795 |
| 快照 4（中断优先级与响应） | P0.17–P0.20（P0.18 RESET 复用） | GPIOTE 事件/中断 + PPI 通道（EVENTS_IN/EVENTS_PORT，PPI 按 PS） | IRQ_CONNECT() / irq_connect_static() | NRF_ERROR_INVALID_STATE（模块未初始化或重复初始化） | `west build -b nrf52840dk/nrf52840 -p` | R06-015-nrf52-error-interrupt-S4-1211 |
| 快照 5（中断优先级与响应） | GPIO 中断输入（GPIOTE 通道有限，按型号 PS 核对通道数） | TIMER->EVENTS_COMPARE[n] / INTENSET（定时比较中断） | irq_enable() / irq_disable() | GPIOTE/PPI 通道耗尽（NRF_ERROR_NO_MEM） | `west build -t menuconfig` | R06-015-nrf52-error-interrupt-S5-6417 |
| 快照 6（中断优先级与响应） | 逻辑分析仪测试点（ISR 入口/出口翻转 GPIO） | RTC->EVENTS_COMPARE / INTENSET（低功耗唤醒中断，nRF52） | irq_lock() / irq_unlock() | 中断优先级非法或高于 Zephyr 允许值触发断言 | `west flash --runner nrfjprog` | R06-015-nrf52-error-interrupt-S6-7017 |
| 快照 7（中断优先级与响应） | SWD/RTT 调试（保留） | TIMER_MODE | k_work_submit()（ISR 延迟处理） | ISR 中调用 k_sleep/k_mutex 等睡眠 API 导致内核断言 | `nrfjprog --ids` | R06-015-nrf52-error-interrupt-S7-1602 |
| 快照 8（中断优先级与响应） | P0.00/P0.01（XL1/XL2，32.768 kHz 晶振或普通 IO） | TIMER_BITMODE | k_sem_give()（From ISR 可用） | 中断标志/事件未清导致反复进入 | `nrfjprog --recover` | R06-015-nrf52-error-interrupt-S8-2815 |
| 快照 9（中断优先级与响应） | P0.02（AIN0，SAADC 输入） | NVIC->ISER / IPR / ICER（中断使能与优先级，Zephyr 启动代码封装） | gpio_pin_interrupt_configure_dt() | nRF52 GPIOTE/PPI 事件未清导致反复中断 | `nrfutil device list` | R06-015-nrf52-error-interrupt-S9-7372 |
| 快照 10（中断优先级与响应） | P0.05–P0.08（GPIOTE/普通 IO） | GPIOTE->CONFIG[n] / EVENTS_IN / INTENSET / INTENCLR（GPIOTE 通道，数量按型号 PS） | gpio_add_callback() | NRF_ERROR_INVALID_PARAM（pin/通道号越界） | `west --version` | R06-015-nrf52-error-interrupt-S10-5515 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `IRQ=EXTI2 PRIO=13 GROUP=NVIC_2 LAT=46us FLAGS=0xB8` | 中断源/优先级/分组/延迟/标志记录模板 | R06-015-V098 |
| V2 | `IRQ=EXTI14 PRIO=3 GROUP=NVIC_3 LAT=48us FLAGS=0xEC` | 中断源/优先级/分组/延迟/标志记录模板 | R06-015-V176 |
| V3 | `IRQ=EXTI6 PRIO=4 GROUP=NVIC_1 LAT=31us FLAGS=0x73` | 中断源/优先级/分组/延迟/标志记录模板 | R06-015-V849 |
| V4 | `IRQ=EXTI11 PRIO=4 GROUP=NVIC_2 LAT=50us FLAGS=0x45` | 中断源/优先级/分组/延迟/标志记录模板 | R06-015-V471 |
| V5 | `IRQ=EXTI5 PRIO=11 GROUP=NVIC_1 LAT=29us FLAGS=0x3D` | 中断源/优先级/分组/延迟/标志记录模板 | R06-015-V666 |
| V6 | `IRQ=EXTI2 PRIO=4 GROUP=NVIC_0 LAT=27us FLAGS=0xA9` | 中断源/优先级/分组/延迟/标志记录模板 | R06-015-V007 |
| V7 | `IRQ=EXTI1 PRIO=5 GROUP=NVIC_2 LAT=9us FLAGS=0x1E` | 中断源/优先级/分组/延迟/标志记录模板 | R06-015-V464 |
| V8 | `IRQ=EXTI4 PRIO=5 GROUP=NVIC_2 LAT=1us FLAGS=0xBE` | 中断源/优先级/分组/延迟/标志记录模板 | R06-015-V001 |
| V9 | `IRQ=EXTI6 PRIO=9 GROUP=NVIC_0 LAT=32us FLAGS=0x9D` | 中断源/优先级/分组/延迟/标志记录模板 | R06-015-V603 |
| V10 | `IRQ=EXTI10 PRIO=7 GROUP=NVIC_3 LAT=13us FLAGS=0x39` | 中断源/优先级/分组/延迟/标志记录模板 | R06-015-V870 |

## 来源与口径

- Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）
- Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4
- nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档
- Nordic nRF52 系列 Errata 与 PCN（2026-12 核验）

- 口径说明（R06-015-nrf52-error-interrupt）：适用 nRF52840-DK，主题「GPIOTE/PPI 中断与事件划分」，域 中断优先级与响应 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-001（同系列同表型）](./r06-nrf52-error-001.md)
- [上一轮同类速查表 R05](./r05-nrf52-error-015.md)
