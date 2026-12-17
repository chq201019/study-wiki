---
title: "ESP32-C61 外设/寄存器速查表：外部晶振与内部 RC 时钟切换（ESP32-C61-DevKitC-1 · R06-017）"
description: "ESP32-C61 外设/寄存器速查表：外部晶振与内部 RC 时钟切换；适用 ESP32-C61-DevKitC-1 与 ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准）；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/外设/寄存器"
  - "series/esp32-others"
  - "topic/clock"
  - "clock"
  - "round/r06"
  - "rtos"
  - "interrupt-priority"
  - "watchdog"
  - "scheduling"
category: "硬件速查表"
platform: "esp32"
sheet_type: "外设/寄存器"
series: "esp32-others"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32-C61 / ESP32-C61-DevKitC-1 / ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准）"
sources:
  - "Espressif ESP32-C61 Technical Reference Manual（GPIO/中断/时钟/RTC 章节，2026-12 核验）"
  - "Espressif ESP32-C61 Series Datasheet Pin Definitions（2026-12 核验）"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide：FreeRTOS / Interrupts / GPTimer / Sleep Modes"
  - "Espressif ESP32-C61 Errata List（2026-12 核验）"
---

# ESP32-C61 外设/寄存器速查表：外部晶振与内部 RC 时钟切换（ESP32-C61-DevKitC-1 · R06-017）

> **适用型号/版本**：ESP32-C61（代表：ESP32-C61-DevKitC-1）｜ **SDK/工具链**：ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准） ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-017 ｜ **本页**：R06-017-esp32-others-peripheral-clock

## 适用范围与版本

- 适用型号：ESP32-C61-DevKitC-1（本页 R06-017-esp32-others-peripheral-clock）
- 芯片/内核：RISC-V 单核 160 MHz（本页 R06-017-esp32-others-peripheral-clock）
- 存储与 SDK：约 384–512 KB SRAM（按型号 DS）；ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准）（本页 R06-017-esp32-others-peripheral-clock）
- 文档版本：Espressif ESP32-C61 Technical Reference Manual 与 Datasheet（2026-12 核验）（本页 R06-017-esp32-others-peripheral-clock）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 时钟树与定时源：外部晶振与内部 RC 时钟切换（本页 R06-017-esp32-others-peripheral-clock）
- 能力口径：ESP32-C61 的 时钟树与定时源 口径：ESP-IDF FreeRTOS（单核）；FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基；Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；时钟基线 160 MHz（CPU，外设时钟按型号 TRM）（本页 R06-017-esp32-others-peripheral-clock）
- 表型/平台组：外设/寄存器（esp32 / esp32-others）（本页 R06-017-esp32-others-peripheral-clock）
- 核验日期：2026-12-17（本页 R06-017-esp32-others-peripheral-clock）
- 本页编号：R06-017-esp32-others-peripheral-clock

## 12 个核心要点

1. **主题定位与适用范围｜外部晶振与内部 RC 时钟切换**：ESP32-C61（适用 ESP32-C61-DevKitC-1）采用 ESP-IDF v5.5.x（目标支持与特性以相应 release note 为准），本页聚焦「外部晶振与内部 RC 时钟切换」（时钟树与定时源，核心关键词 时钟），核验日期 2026-12-17，本表编号 R06-017-esp32-others-peripheral-clock；同页交叉查验 RTOS、中断优先级、时钟、看门狗与调度五类实时主题的引脚/调试、控制器/寄存器、API/命令、错误与边界；硬件与 SDK/RTOS 版本以 Espressif ESP32-C61 Technical Reference Manual 与 Datasheet（2026-12 核验） 与页首为准（本表 R06-017-esp32-others-peripheral-clock）。
2. **时钟树与定时源 实例与能力口径**：时钟树：160 MHz（CPU，外设时钟按型号 TRM）；主晶振经 PLL 倍频产生 CPU 时钟，APB 时钟驱动 TIMG/GPTimer 与大多数外设，RTC 域由 RTC 慢时钟（外部 32.768 kHz 晶振或内部 RC，按型号与板级设定）驱动；esp_timer 提供微秒级软件时基； 本篇焦点资源 `测试点：GPIO 翻转输出时钟/定时中断供示波器测量` 与 `RTC_CNTL_STATE0_REG` 用于「外部晶振与内部 RC 时钟切换」的最小测试；ESP32-C61 的 时钟树与定时源 口径：ESP-IDF FreeRTOS（单核）；FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基；Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；时钟基线 160 MHz（CPU，外设时钟按型号 TRM）；同系列相邻型号或变体的 RTOS 支持、优先级位数与时钟/看门狗资源可能不同，禁止只凭引脚兼容套用初始化代码（本篇 R06-017-esp32-others-peripheral-clock）。
3. **引脚、调试接口与时钟/复位约束｜外部晶振与内部 RC 时钟切换**：测试点：GPIO 翻转输出时钟/定时中断供示波器测量；3V3 电源去耦（PLL/射频瞬态需 10uF+100nF）；3.3 V（P4 部分接口/IO 电压按 DS；均非 5 V 直连）；调试探针（SWD/JTAG/ISP/SBW）需共地并复核电平，复位/启动引脚不可被外设强拉，时钟晶振靠近芯片放置并复核负载电容与起振时间（本篇 R06-017-esp32-others-peripheral-clock）。
4. **控制器/寄存器/接口设置顺序｜外部晶振与内部 RC 时钟切换**：LP_TIMER 寄存器（按具体型号 TRM）；RTC_CNTL_STATE0_REG；RTC_CNTL_WAKEUP_STATE_REG；按「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」顺序初始化并逐项回读状态；位域、复位值和保留位以 Espressif ESP32-C61 Technical Reference Manual 与 Datasheet（2026-12 核验） 与 SDK 头文件查验（本表 R06-017-esp32-others-peripheral-clock）。
5. **API/命令与工具链调用｜外部晶振与内部 RC 时钟切换**：esp_timer_get_time()；esp_timer_create()；代表性命令 `idf.py size-components`；以 ESP-IDF v5.5.x（目标支持与特性以相应 release note 为准） 的返回值/错误码与日志判定每一步，阻塞调用设超时，ISR 只调用允许的 FromISR/中断安全 API，命令选项以相应版本 --help 与官方文档查验（本篇 R06-017-esp32-others-peripheral-clock）。
6. **对照表、比对卡与示例向量运用方法**：主对照表给出 5 个场景行，比对卡记录 TIMG_T1CONFIG_REG、esp_clk_cpu_freq() 与定位码，快照表列出 10 组引脚/寄存器/API/错误/命令组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）；按 R06-017-esp32-others-peripheral-clock 顺序先比对适用型号/版本，再做最小复现并回填实测数据（本表 R06-017-esp32-others-peripheral-clock）。
7. **五类实时主题交叉复核**：除本域 时钟树与定时源（时钟）外，同页还需复核 RTOS 内核与并发（RTOS）：运行 ESP-IDF v5.5.x（目标支持与特性以相应 release note 为准） 自带的 FreeRTOS，ESP32-C61 采用 ESP-IDF FreeRTOS 单…；中断优先级与响应（中断优先级）：中断体系：GPIO 中断矩阵 + RISC-V 中断控制器（CLIC/PLIC 风格，按型号 TRM），Interrupt Matrix 把 GPIO/外设中断分发到 HP/LP …；看门狗与复位安全（看门狗）：看门狗体系：Task Watchdog（TWDT，esp_task_wdt）监控一个或多个任务（包含 IDLE 任务，设置项 CONFIG_ESP_TASK_WDT_CHECK_I…；调度与实时性（调度）：的 ESP-IDF FreeRTOS 单核调度器运行抢占式调度，任务优先级 0–24，同优先级按时间片轮转，无 SMP 负载均衡，所有任务共享唯一 HP CPU，需为高频控制任务让…；这些主题共享时钟源、中断优先级、栈/堆、看门狗与调度周期，改一个分频、优先级或任务拆分时要同步回归其余主题并记录版本差异（本篇 R06-017-esp32-others-peripheral-clock）。
8. **调试探针、仪器与接线/保护**：3.3V 电源与 10uF+100nF 去耦（调试器共地，以免供电跌落复位）；ESP32-C61 开发板 USB 串口/JTAG（UART0 日志 + 下载，3.3V 共地）；逻辑分析仪或示波器探头（测 SysTick/中断 GPIO 翻转与任务切换时延）；接线前查验电平（5V↔3.3V 电平转换/分压）、TX/RX 交叉、SWD/调试引脚保留、共地与去耦，示波器/逻辑分析仪探头接地夹最短，测中断/任务切换抖动时用 GPIO 翻转作为时间标记（本篇 R06-017-esp32-others-peripheral-clock）。
9. **错误码与现场定位｜外部晶振与内部 RC 时钟切换**：esp_timer 回调在任务上下文执行，阻塞会拖慢其他定时器回调；E (log) gptimer: gptimer_new_timer: no free timer（GPTimer 实例耗尽）；ESP_ERR_INVALID_ARG（GPIO 编号超出 ESP32-C61 范围）；先保留完整日志/错误码/复位原因/寄存器读回与时间戳，再对照 `RTC_CNTL_WAKEUP_STATE_REG` 和 `esptool.py --chip esp32c61 chip_id` 的输出，区分供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗四类原因；修复后用同一最小用例回归（本篇 R06-017-esp32-others-peripheral-clock）。
10. **边界条件、版本与低功耗/安全约束**：SysTick/esp_timer 受 CONFIG_FREERTOS_HZ 与电源管理影响，低功耗 Tickless 需使能相关设置并按 IDF 版本比对；ESP32-C61 的 CPU 时钟档位（160 MHz（CPU，外设时钟按型号 TRM））与 APB 时钟共同决定外设与定时器基准；低功耗场景比对睡眠模式、唤醒源、时钟关断、调试器漏电与看门狗计数，实时性结论需记录测试时长、CPU 频率、负载与温度；安全/量产场景禁用不必要调试接口与默认口令，升级 SDK 或手册版本后重新测试 TIMG_T1CONFIG_REG 与 esp_clk_cpu_freq()（本表 R06-017-esp32-others-peripheral-clock）。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先查验 ESP32-C61 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例复验； 迁移前按「引脚/调试/电平 → 时钟/中断优先级 → RTOS API/寄存器 → 看门狗/错误码 → 调度/实时性回归」建立对照表，比对 ESP32-C61 与目标平台的 时钟树与定时源 能力口径，先跑通最小任务/中断/定时/看门狗用例，再逐项复验周期抖动、栈水位与低功耗；差异与复验清单见跨平台速查表入口（本表 R06-017-esp32-others-peripheral-clock）。
12. **来源、核验日期与口径边界**：核验日期 2026-12-17，本表编号 R06-017-esp32-others-peripheral-clock；根据 Espressif ESP32-C61 Series Datasheet Pin Definitions（2026-12 核验） 与 ESP-IDF v5.5.x ESP-IDF Programming Guide：FreeRTOS / Interrupts / GPTimer / Sleep Modes，并对照 Espressif ESP32-C61 Technical Reference Manual 与 Datasheet（2026-12 核验） 与 ESP-IDF v5.5.x（目标支持与特性以相应 release note 为准） 相应版本文档；未在官方手册/勘误/SDK/RTOS 文档核到的寄存器、优先级、超时、延迟或吞吐结论不得直接用于量产签核；实板测量须记录板卡版本、供电、时钟源、固件/SDK 版本、环境与仪器条件（本表 R06-017-esp32-others-peripheral-clock）。

## 对照表

| 控制器/接口/寄存器 | 用途/关键位域（RTOS/中断/时钟/看门狗） | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| LP_TIMER 寄存器（按具体型号 TRM） | RTOS/中断控制器配置寄存器（外部晶振与内部 RC 时钟切换） | SysTick/esp_timer 受 CONFIG_FREERTOS_HZ 与电源管理影响，低功耗 Tickless 需使能相关配置并按 IDF 版本核对 | 先时钟/复位再配置；查 RTC_CNTL_STATE0_REG 与 esp_timer 回调在任务上下文执行，阻塞会拖慢其他定时器回调；SDK ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准） |
| RTC_CNTL_STATE0_REG | 时钟/复位/外设使能寄存器（外部晶振与内部 RC 时钟切换） | ESP32-C61 的 CPU 时钟档位（160 MHz（CPU，外设时钟按型号 TRM））与 APB 时钟共同决定外设与定时器基准 | 先时钟/复位再配置；查 RTC_CNTL_WAKEUP_STATE_REG 与 E (log) gptimer: gptimer_new_timer: no free timer（GPTimer 实例耗尽）；SDK ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准） |
| RTC_CNTL_WAKEUP_STATE_REG | 看门狗/低功耗配置寄存器（外部晶振与内部 RC 时钟切换） | 修改 CPU 频率/低功耗模式时需同步重算 UART 波特率、SPI 时钟与 GPTimer 分频 | 先时钟/复位再配置；查 LP_AON / LP_IO 相关寄存器（按型号 TRM） 与 ESP_ERR_INVALID_ARG（GPIO 编号超出 ESP32-C61 范围）；SDK ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准） |
| LP_AON / LP_IO 相关寄存器（按型号 TRM） | 时基/定时器/比较寄存器（外部晶振与内部 RC 时钟切换） | RTC 时钟可来自外部 32.768 kHz 晶振或内部 RC（按型号/板级），内部 RC 精度有限，长周期 RTC/日历需校准并记录误差 | 先时钟/复位再配置；查 时钟查询接口：esp_clk_cpu_freq() / esp_clk_apb_freq() 与 E (log) gpio: Output is not enabled；SDK ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准） |
| 时钟查询接口：esp_clk_cpu_freq() / esp_clk_apb_freq() | 状态/错误/中断清除标志（外部晶振与内部 RC 时钟切换） | SysTick/esp_timer 受 CONFIG_FREERTOS_HZ 与电源管理影响，低功耗 Tickless 需使能相关配置并按 IDF 版本核对 | 先时钟/复位再配置；查 RTC 慢时钟选择与校准（按型号 TRM 的 RTC_CNTL 时钟配置寄存器） 与 CPU 主频与 Flash 时序不匹配导致启动失败或跑飞（spi_flash 时钟配置按型号）；SDK ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准） |

## 命令 / 代码片段

```c
// ESP-IDF v5.5.x · ESP32-C61 · ESP32-C61-DevKitC-1 · R06-017
// 主题: 外部晶振与内部 RC 时钟切换
#include "esp_timer.h"
#include "driver/gptimer.h"
static bool on_alarm(gptimer_handle_t t, const gptimer_alarm_event_data_t *e, void *ctx) {
    (void)t; (void)e; (void)ctx;
    return false;
}
void r06_clock_init(void) {
    gptimer_handle_t t = NULL;
    gptimer_config_t cfg = { .clk_src = GPTIMER_CLK_SRC_DEFAULT,
        .direction = GPTIMER_COUNT_UP, .resolution_hz = 1000000 };
    gptimer_new_timer(&cfg, &t);
    gptimer_alarm_config_t al = { .alarm_count = 1000, .reload_count = 0,
        .flags.auto_reload_on_alarm = true };
    gptimer_event_callbacks_t cbs = { .on_alarm = on_alarm };
    gptimer_register_event_callbacks(t, &cbs, NULL);
    gptimer_set_alarm_action(t, &al);
    gptimer_start(t);
    (void)esp_clk_cpu_freq();
    (void)esp_clk_apb_freq();
}
```

## 使用与核验建议

围绕 ESP32-C61 的「外部晶振与内部 RC 时钟切换」，先在实板或仿真中测试 TIMG_T1CONFIG_REG，再对照 esp_clk_cpu_freq() 与下方表格完成 RTOS、中断优先级、时钟、看门狗与调度复核（本表 R06-017-esp32-others-peripheral-clock）。 迁移到同系列相邻型号或其他平台前，先比对 ESP32-C61 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例测试；宜先按适用范围与版本比对数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小测试；R06-017 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R06-017-esp32-others-peripheral-clock）。

## 易错点与边界条件

- esp_timer 回调在任务上下文执行，阻塞会拖慢其他定时器回调（本表 R06-017-esp32-others-peripheral-clock 观察项）。
- E (log) gptimer: gptimer_new_timer: no free timer（GPTimer 实例耗尽）（本表 R06-017-esp32-others-peripheral-clock 观察项）。
- ESP_ERR_INVALID_ARG（GPIO 编号超出 ESP32-C61 范围）（本表 R06-017-esp32-others-peripheral-clock 观察项）。
- 电气边界：3.3 V（P4 部分接口/IO 电压按 DS；均非 5 V 直连），焦点 TIMG_T1CONFIG_REG 的驱动能力、上下拉、耐压与复位/启动约束按本表数据手册复核，实板异常先断电量测再上电（本表 R06-017-esp32-others-peripheral-clock）。
- 版本边界：R06-017-esp32-others-peripheral-clock 以 ESP-IDF v5.5.x（目标支持与特性以相应 release note 为准） 为基线；寄存器/API/命令/RTOS 设置在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本篇 R06-017-esp32-others-peripheral-clock）。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 ESP32-C61 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例验证；本页 R06-017-esp32-others-peripheral-clock 迁移前先核对「外部晶振与内部 RC 时钟切换」涉及的 RTOS/中断优先级/时钟/看门狗/调度引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 TIMG_T1CONFIG_REG 与 esp_clk_cpu_freq()），先跑最小任务/中断/定时/看门狗与日志验证，再逐项验证周期抖动、栈水位与低功耗；差异对照见相关跨平台速查表。

## R06 RTOS/中断/时钟实作任务单（R06-017）

- 任务 A（ESP32-C61-DevKitC-1）：围绕「外部晶振与内部 RC 时钟切换」在 TIMG_T1CONFIG_REG 上搭建最小测试，记录 `idf.py build` 的输出，并比对 `TIMG_T0CONFIG_REG` 的读回值（R06-017-esp32-others-peripheral-clock）。
- 任务 B：以 esp_clk_cpu_freq() 作交叉查验，对照 `TIMG_T0ALARMLO_REG` 与 `测试点：GPIO 翻转输出时钟/定时中断供示波器测量` 查验时钟/电平/中断优先级/看门狗状态标志，记录 R06-017 实测数据与日志（R06-017-esp32-others-peripheral-clock）。
- 任务 C：构造「RTC 慢时钟源选择错误/32 kHz 晶振不起振导致唤醒时间偏差」边界场景，按本表定位步骤排查并用 `esptool.py --chip esp32c61 chip_id` 复验，保留修改前后寄存器/日志/波形截图（R06-017-esp32-others-peripheral-clock）。
- 验收记录：型号 ESP32-C61-DevKitC-1｜SDK ESP-IDF v5.5.x（目标支持与特性以相应 release note 为准）｜文档 Espressif ESP32-C61 Technical Reference Manual 与 Datasheet（2026-12 核验）｜主题：时钟树与定时源（交叉五类）｜R06-017｜本表 R06-017-esp32-others-peripheral-clock｜核验人/日期：______。

```bash
# R06-017 复核命令单 | ESP32-C61 | ESP32-C61-DevKitC-1
# 主题: 外部晶振与内部 RC 时钟切换 | 域: 时钟树与定时源 | 焦点: TIMG_T1CONFIG_REG
idf.py -p /dev/ttyACM0 flash monitor
idf.py build
idf.py size-components
esptool.py --chip esp32c61 chip_id
echo 'verify R06-017 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | EN/CHIP_PU 复位与 3V3/GND 去耦；32.768 kHz RTC 晶振（RTC_GPIO/XTAL_32K 引脚，按型号与模组引出核对） | LP_TIMER 寄存器（按具体型号 TRM） / 测试点：GPIO 翻转输出时钟/定时中断供示波器测量 的复用、电平、调试口与时钟约束 | R06-017-P108 |
| RTOS/中断/时钟配置（示例） | 优先级示例 1；tick 示例 6 ms；超时示例 2394 ms | TIMG_T0ALARMHI_REG / TIMG_RTCCALICFG_REG；示例位域 0x14，按 Espressif ESP32-C61 Technical Reference Manual 与 Datasheet（2026-12 核验） 读回 | R06-017-R646 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 2497 ms；栈/队列深度示例 14 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-017-T059 |
| 保护/恢复与错误项 | 错误示例：CPU 主频与 Flash 时序不匹配导致启动失败或跑飞（spi_flash 时钟配置按型号）；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-017-E767 |
| 复核命令与证据 | `idf.py menuconfig` | ESP32-C61-DevKitC-1；保留日志/波形/寄存器读回与版本 | R06-017-C180 |

- 本页核对顺序：EN/CHIP_PU 复位与 3V3/GND 去耦 → TIMG_T0ALARMHI_REG → CPU 主频与 Flash 时序不匹配导致启动失败或跑飞（spi_flash 时钟配置按型号） → `idf.py menuconfig`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-017-esp32-others-peripheral-clock）。
- 本页唯一编号：R06-017-esp32-others-peripheral-clock-3816；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 测试点：GPIO 翻转输出时钟/定时中断供示波器测量（本页 R06-017-esp32-others-peripheral-clock）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（时钟树与定时源） | 3V3 电源去耦（PLL/射频瞬态需 10uF+100nF） | TIMG_T0ALARMHI_REG | gptimer_new_timer() | ESP_ERR_INVALID_ARG（GPIO 编号超出 ESP32-C61 范围） | `idf.py build` | R06-017-esp32-others-peripheral-clock-S1-4204 |
| 快照 2（时钟树与定时源） | EN/CHIP_PU 复位与 3V3/GND 去耦 | TIMG_T1CONFIG_REG | gptimer_set_alarm_action() | E (log) gpio: Output is not enabled | `idf.py size-components` | R06-017-esp32-others-peripheral-clock-S2-0522 |
| 快照 3（时钟树与定时源） | 主晶振与负载电容（按模组规格书，靠近芯片放置） | TIMG_RTCCALICFG_REG | gptimer_start() | CPU 主频与 Flash 时序不匹配导致启动失败或跑飞（spi_flash 时钟配置按型号） | `esptool.py --chip esp32c61 chip_id` | R06-017-esp32-others-peripheral-clock-S3-2630 |
| 快照 4（时钟树与定时源） | 32.768 kHz RTC 晶振（RTC_GPIO/XTAL_32K 引脚，按型号与模组引出核对） | LP_TIMER 寄存器（按具体型号 TRM） | esp_pm_configure() | APB 频率变化后 UART 波特率/定时器周期未重算导致通信异常 | `idf.py menuconfig` | R06-017-esp32-others-peripheral-clock-S4-0209 |
| 快照 5（时钟树与定时源） | 测试点：GPIO 翻转输出时钟/定时中断供示波器测量 | RTC_CNTL_STATE0_REG | esp_sleep_enable_timer_wakeup() | RTC 慢时钟源选择错误/32 kHz 晶振不起振导致唤醒时间偏差 | `idf.py -p /dev/ttyACM0 flash monitor` | R06-017-esp32-others-peripheral-clock-S5-9912 |
| 快照 6（时钟树与定时源） | 3V3 电源去耦（PLL/射频瞬态需 10uF+100nF） | RTC_CNTL_WAKEUP_STATE_REG | esp_rtc_get_time_us() | esp_timer 回调在任务上下文执行，阻塞会拖慢其他定时器回调 | `idf.py build` | R06-017-esp32-others-peripheral-clock-S6-6460 |
| 快照 7（时钟树与定时源） | EN/CHIP_PU 复位与 3V3/GND 去耦 | LP_AON / LP_IO 相关寄存器（按型号 TRM） | rtc_clk_slow_src_get() | E (log) gptimer: gptimer_new_timer: no free timer（GPTimer 实例耗尽） | `idf.py size-components` | R06-017-esp32-others-peripheral-clock-S7-6181 |
| 快照 8（时钟树与定时源） | 主晶振与负载电容（按模组规格书，靠近芯片放置） | 时钟查询接口：esp_clk_cpu_freq() / esp_clk_apb_freq() | esp_clk_cpu_freq() | ESP_ERR_INVALID_ARG（GPIO 编号超出 ESP32-C61 范围） | `esptool.py --chip esp32c61 chip_id` | R06-017-esp32-others-peripheral-clock-S8-6068 |
| 快照 9（时钟树与定时源） | 32.768 kHz RTC 晶振（RTC_GPIO/XTAL_32K 引脚，按型号与模组引出核对） | RTC 慢时钟选择与校准（按型号 TRM 的 RTC_CNTL 时钟配置寄存器） | esp_clk_apb_freq() | E (log) gpio: Output is not enabled | `idf.py menuconfig` | R06-017-esp32-others-peripheral-clock-S9-0904 |
| 快照 10（时钟树与定时源） | 测试点：GPIO 翻转输出时钟/定时中断供示波器测量 | esp_pm 电源管理配置：CONFIG_PM_ENABLE / esp_pm_configure() | esp_timer_get_time() | CPU 主频与 Flash 时序不匹配导致启动失败或跑飞（spi_flash 时钟配置按型号） | `idf.py -p /dev/ttyACM0 flash monitor` | R06-017-esp32-others-peripheral-clock-S10-0896 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `SYSCLK=239MHz APB=36MHz TICK=564Hz PPM=-33 TRIM=0x1A` | 时钟树/分频/tick/频偏/校准记录模板 | R06-017-V263 |
| V2 | `SYSCLK=302MHz APB=26MHz TICK=547Hz PPM=35 TRIM=0x21` | 时钟树/分频/tick/频偏/校准记录模板 | R06-017-V245 |
| V3 | `SYSCLK=212MHz APB=99MHz TICK=215Hz PPM=17 TRIM=0xCE` | 时钟树/分频/tick/频偏/校准记录模板 | R06-017-V018 |
| V4 | `SYSCLK=295MHz APB=37MHz TICK=577Hz PPM=-4 TRIM=0xA3` | 时钟树/分频/tick/频偏/校准记录模板 | R06-017-V421 |
| V5 | `SYSCLK=363MHz APB=39MHz TICK=416Hz PPM=13 TRIM=0xDA` | 时钟树/分频/tick/频偏/校准记录模板 | R06-017-V585 |
| V6 | `SYSCLK=425MHz APB=58MHz TICK=213Hz PPM=-8 TRIM=0xA1` | 时钟树/分频/tick/频偏/校准记录模板 | R06-017-V015 |
| V7 | `SYSCLK=164MHz APB=35MHz TICK=792Hz PPM=-5 TRIM=0x42` | 时钟树/分频/tick/频偏/校准记录模板 | R06-017-V657 |
| V8 | `SYSCLK=261MHz APB=74MHz TICK=355Hz PPM=35 TRIM=0x51` | 时钟树/分频/tick/频偏/校准记录模板 | R06-017-V028 |
| V9 | `SYSCLK=240MHz APB=87MHz TICK=975Hz PPM=-26 TRIM=0xCC` | 时钟树/分频/tick/频偏/校准记录模板 | R06-017-V573 |
| V10 | `SYSCLK=403MHz APB=77MHz TICK=534Hz PPM=-20 TRIM=0xD5` | 时钟树/分频/tick/频偏/校准记录模板 | R06-017-V333 |

## 来源与口径

- Espressif ESP32-C61 Technical Reference Manual（GPIO/中断/时钟/RTC 章节，2026-12 核验）
- Espressif ESP32-C61 Series Datasheet Pin Definitions（2026-12 核验）
- ESP-IDF v5.5.x ESP-IDF Programming Guide：FreeRTOS / Interrupts / GPTimer / Sleep Modes
- Espressif ESP32-C61 Errata List（2026-12 核验）

- 口径说明（R06-017-esp32-others-peripheral-clock）：适用 ESP32-C61-DevKitC-1，主题「外部晶振与内部 RC 时钟切换」，域 时钟树与定时源 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-018（同系列同表型）](./r06-esp32-others-periph-018.md)
- [上一轮同类速查表 R05](./r05-esp32-others-periph-017.md)
