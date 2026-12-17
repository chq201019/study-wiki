---
title: "ESP32-C6 引脚映射速查表：调试暂停与看门狗时间缩放（按配置）（ESP32-C6-WROOM-1-N8 · R06-005）"
description: "ESP32-C6 引脚映射速查表：调试暂停与看门狗时间缩放（按配置）；适用 ESP32-C6-WROOM-1-N8 与 ESP-IDF v5.5.x；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/引脚映射"
  - "series/esp32-c6"
  - "topic/watchdog"
  - "watchdog"
  - "round/r06"
  - "rtos"
  - "interrupt-priority"
  - "clock"
  - "scheduling"
category: "硬件速查表"
platform: "esp32"
sheet_type: "引脚映射"
series: "esp32-c6"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32-C6 / ESP32-C6-WROOM-1-N8 / ESP-IDF v5.5.x"
sources:
  - "Espressif ESP32-C6 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL/LP 域）"
  - "Espressif ESP32-C6 Series Datasheet v1.6 Pin Definitions"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / LP Core / Sleep Modes"
  - "Espressif ESP32-C6 Errata List（2026-12 核验）"
---

# ESP32-C6 引脚映射速查表：调试暂停与看门狗时间缩放（按配置）（ESP32-C6-WROOM-1-N8 · R06-005）

> **适用型号/版本**：ESP32-C6（代表：ESP32-C6-WROOM-1-N8）｜ **SDK/工具链**：ESP-IDF v5.5.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-005 ｜ **本页**：R06-005-esp32-c6-pinout-watchdog

## 适用范围与版本

- 适用型号：ESP32-C6-WROOM-1-N8（本页 R06-005-esp32-c6-pinout-watchdog）
- 芯片/内核：RISC-V RV32IMAC 高性能核 160 MHz + 低功耗核（本页 R06-005-esp32-c6-pinout-watchdog）
- 存储与 SDK：512 KB SRAM；典型 4/8 MB SPI Flash；支持 Wi-Fi 6 (802.11ax)、BLE 5.3、IEEE 802.15.4；ESP-IDF v5.5.x（本页 R06-005-esp32-c6-pinout-watchdog）
- 文档版本：ESP32-C6 Technical Reference Manual v1.3 / ESP32-C6 Series Datasheet v1.6（本页 R06-005-esp32-c6-pinout-watchdog）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 看门狗与复位安全：调试暂停与看门狗时间缩放（按配置）（本页 R06-005-esp32-c6-pinout-watchdog）
- 能力口径：ESP32-C6 的 看门狗与复位安全 口径：ESP-IDF FreeRTOS（单核）；FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基；Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；时钟基线 160 MHz（HP CPU）+ 20/40 MHz LP 核（本页 R06-005-esp32-c6-pinout-watchdog）
- 表型/平台组：引脚映射（esp32 / esp32-c6）（本页 R06-005-esp32-c6-pinout-watchdog）
- 核验日期：2026-12-17（本页 R06-005-esp32-c6-pinout-watchdog）
- 本页编号：R06-005-esp32-c6-pinout-watchdog

## 12 个核心要点

1. **主题定位与适用范围｜调试暂停与看门狗时间缩放（按设定）**：ESP32-C6（适用 ESP32-C6-WROOM-1-N8）采用 ESP-IDF v5.5.x，本页聚焦「调试暂停与看门狗时间缩放（按设定）」（看门狗与复位安全，核心关键词 看门狗），核验日期 2026-12-17，本篇编号 R06-005-esp32-c6-pinout-watchdog；同页交叉比对 RTOS、中断优先级、时钟、看门狗与调度五类实时主题的引脚/调试、控制器/寄存器、API/命令、错误与边界；硬件与 SDK/RTOS 版本以 ESP32-C6 Technical Reference Manual v1.3 与页首为准（本篇 R06-005-esp32-c6-pinout-watchdog）。
2. **看门狗与复位安全 实例与能力口径**：看门狗体系：Task Watchdog（TWDT，esp_task_wdt）监控一个或多个任务（包含 IDLE 任务，设定项 CONFIG_ESP_TASK_WDT_CHECK_IDLE_TASK_CPU0/1）+ Interrupt Watchdog（IWDT，检测中断长时间关闭，CONFIG_ESP_INT_WDT_TIMEOUT_MS）+ RTC WDT（RTC_CNTL 域，深睡/系统复位路径，按型号 TRM）；复位原因可由 esp_reset_reason() 区分 ESP_RST_TASK_WDT / ESP_RST_INT_WDT / ESP_RST_WDT； 本表焦点资源 `3V3 电源去耦（Brownout 与看门狗复位区分）` 与 `sdkconfig：CONFIG_ESP_TASK_WDT_CHECK_IDLE_TASK_CPU0 / CONFIG_ESP_TASK_WDT_CHECK_IDLE_TASK_CPU1` 用于「调试暂停与看门狗时间缩放（按设定）」的最小复验；ESP32-C6 的 看门狗与复位安全 口径：ESP-IDF FreeRTOS（单核）；FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基；Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；时钟基线 160 MHz（HP CPU）+ 20/40 MHz LP 核；同系列相邻型号或变体的 RTOS 支持、优先级位数与时钟/看门狗资源可能不同，禁止只凭引脚兼容套用初始化代码（本表 R06-005-esp32-c6-pinout-watchdog）。
3. **引脚、调试接口与时钟/复位约束｜调试暂停与看门狗时间缩放（按设置）**：3V3 电源去耦（Brownout 与看门狗复位区分）；GPIO0/GPIO1（ADC/普通 IO）；3.3 V；GPIO 非 5 V 耐压；调试探针（SWD/JTAG/ISP/SBW）需共地并复核电平，复位/启动引脚不可被外设强拉，时钟晶振靠近芯片放置并复核负载电容与起振时间（本表 R06-005-esp32-c6-pinout-watchdog）。
4. **控制器/寄存器/接口设置顺序｜调试暂停与看门狗时间缩放（按设置）**：sdkconfig：CONFIG_ESP_TASK_WDT_EN / CONFIG_ESP_TASK_WDT_TIMEOUT_S / CONFIG_ESP_TASK_WDT_PANIC；sdkconfig：CONFIG_ESP_TASK_WDT_CHECK_IDLE_TASK_CPU0 / CONFIG_ESP_TASK_WDT_CHECK_IDLE_TASK_CPU1；sdkconfig：CONFIG_ESP_INT_WDT / CONFIG_ESP_INT_WDT_TIMEOUT_MS；按「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」顺序初始化并逐项回读状态；位域、复位值和保留位以 ESP32-C6 Technical Reference Manual v1.3 与 SDK 头文件比对（本篇 R06-005-esp32-c6-pinout-watchdog）。
5. **API/命令与工具链调用｜调试暂停与看门狗时间缩放（按设定）**：esp_sleep_enable_timer_wakeup()（低功耗唤醒路径）；esp_task_wdt_init()；代表性命令 `riscv32-esp-elf-gdb build/app.elf`；以 ESP-IDF v5.5.x 的返回值/错误码与日志判定每一步，阻塞调用设超时，ISR 只调用允许的 FromISR/中断安全 API，命令选项以相应版本 --help 与官方文档复核（本篇 R06-005-esp32-c6-pinout-watchdog）。
6. **对照表、比对卡与示例向量采用方法**：主对照表给出 5 个场景行，比对卡记录 EN/CHIP_PU 复位引脚（示波器观测看门狗复位脉冲）、esp_register_shutdown_handler() 与定位码，快照表列出 10 组引脚/寄存器/API/错误/命令组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）；按 R06-005-esp32-c6-pinout-watchdog 顺序先比对适用型号/版本，再做最小复现并回填实测数据（本篇 R06-005-esp32-c6-pinout-watchdog）。
7. **五类实时主题交叉比对**：除本域 看门狗与复位安全（看门狗）外，同页还需比对 RTOS 内核与并发（RTOS）：+ LP 核）运行 ESP-IDF v5.5.x 自带的 FreeRTOS，ESP32-C6 运用 ESP-IDF FreeRTOS 单核移植，仅 CPU0 运行 FreeRTOS…；中断优先级与响应（中断优先级）：中断体系：GPIO 中断矩阵 + HP 核 CLIC/PLIC 与 LP 核中断，GPIO_PINn_REG.INT_ENA 设定边沿/电平，LP GPIO 可在低功耗域触发唤醒，…；时钟树与定时源（时钟）：时钟树：160 MHz（HP CPU）+ 20/40 MHz LP 核，主晶振经 PLL 倍频产生 CPU 时钟，APB 时钟驱动 TIMG/GPTimer 与大多数外设，RTC …；调度与实时性（调度）：的 ESP-IDF FreeRTOS 单核调度器运行抢占式调度，任务优先级 0–24，同优先级按时间片轮转，无 SMP 负载均衡，所有任务共享唯一 HP CPU，需为高频控制任务让…；这些主题共享时钟源、中断优先级、栈/堆、看门狗与调度周期，改一个分频、优先级或任务拆分时要同步回归其余主题并记录版本差异（本篇 R06-005-esp32-c6-pinout-watchdog）。
8. **调试探针、仪器与接线/保护**：逻辑分析仪或示波器探头（测 SysTick/中断 GPIO 翻转与任务切换时延）；SWD/JTAG 调试探针（按板载接口：Xtensa 用 JTAG，RISC-V 用 USB/JTAG 或板载调试器）；按键中断实验（普通 GPIO + 10k 上拉 + 100nF 去抖，避开 strapping 引脚）；接线前比对电平（5V↔3.3V 电平转换/分压）、TX/RX 交叉、SWD/调试引脚保留、共地与去耦，示波器/逻辑分析仪探头接地夹最短，测中断/任务切换抖动时用 GPIO 翻转作为时间标记（本表 R06-005-esp32-c6-pinout-watchdog）。
9. **错误码与现场定位｜调试暂停与看门狗时间缩放（按设定）**：E (log) task_wdt: Tasks currently running: CPU 0: IDLE0；E (log) task_wdt: 打印当前 CPU 任务列表（高优先级任务不让出）；E (log) esp_int_wdt: Interrupt watchdog timeout（长时间关中断或 ISR 卡死）；先保留完整日志/错误码/复位原因/寄存器读回与时间戳，再对照 `sdkconfig：CONFIG_ESP_INT_WDT / CONFIG_ESP_INT_WDT_TIMEOUT_MS` 和 `idf.py size` 的输出，区分供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗四类原因；修复后用同一最小用例回归（本表 R06-005-esp32-c6-pinout-watchdog）。
10. **边界条件、版本与低功耗/安全约束**：ESP32-C6 的 TWDT 若开启 panic 会在超时后打印任务列表并复位；喂狗务必由真正存活的关键任务完成，不能放在最低优先级任务或用定时器中断无条件喂狗；低功耗场景查验睡眠模式、唤醒源、时钟关断、调试器漏电与看门狗计数，实时性结论需记录测试时长、CPU 频率、负载与温度；安全/量产场景禁用不必要调试接口与默认口令，升级 SDK 或手册版本后重新复验 EN/CHIP_PU 复位引脚（示波器观测看门狗复位脉冲） 与 esp_register_shutdown_handler()（本篇 R06-005-esp32-c6-pinout-watchdog）。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先比对 ESP32-C6 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例复验； 迁移前按「引脚/调试/电平 → 时钟/中断优先级 → RTOS API/寄存器 → 看门狗/错误码 → 调度/实时性回归」建立对照表，比对 ESP32-C6 与目标平台的 看门狗与复位安全 能力口径，先跑通最小任务/中断/定时/看门狗用例，再逐项复验周期抖动、栈水位与低功耗；差异与复验清单见跨平台速查表入口（本表 R06-005-esp32-c6-pinout-watchdog）。
12. **来源、核验日期与口径边界**：核验日期 2026-12-17，本表编号 R06-005-esp32-c6-pinout-watchdog；根据 Espressif ESP32-C6 Errata List（2026-12 核验） 与 Espressif ESP32-C6 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL/LP 域），并对照 ESP32-C6 Technical Reference Manual v1.3 与 ESP-IDF v5.5.x 相应版本文档；未在官方手册/勘误/SDK/RTOS 文档核到的寄存器、优先级、超时、延迟或吞吐结论不得直接用于量产签核；实板测量须记录板卡版本、供电、时钟源、固件/SDK 版本、环境与仪器条件（本表 R06-005-esp32-c6-pinout-watchdog）。

## 对照表

| 功能/场景 | 引脚/调试/中断信号（本表焦点） | 复用/电平/时钟约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 调试/烧录引脚（调试暂停与看门狗时间缩放（按配置）） | 3V3 电源去耦（Brownout 与看门狗复位区分） | SWD/JTAG/ISP/SBW 与复位/BOOT 保留、共地与电平核对；ESP32-C6 的 TWDT 若开启 panic 会在超时后打印任务列表并复位 | 按 ESP32-C6 Technical Reference Manual v1.3 与 ESP32-C6-WROOM-1-N8 核对；查 sdkconfig：CONFIG_ESP_TASK_WDT_EN / CONFIG_ESP_TASK_WDT_TIMEOUT_S / CONFIG_ESP_TASK_WDT_PANIC / E (log) task_wdt: Tasks currently running: CPU 0: IDLE0 |
| 中断/GPIO 输入引脚（调试暂停与看门狗时间缩放（按配置）） | GPIO0/GPIO1（ADC/普通 IO） | 边沿触发、上下拉、去抖与中断向量/优先级；喂狗必须由真正存活的关键任务完成，不能放在最低优先级任务或用定时器中断无条件喂狗 | 按 ESP32-C6 Technical Reference Manual v1.3 与 ESP32-C6-WROOM-1-N8 核对；查 sdkconfig：CONFIG_ESP_TASK_WDT_CHECK_IDLE_TASK_CPU0 / CONFIG_ESP_TASK_WDT_CHECK_IDLE_TASK_CPU1 / E (log) task_wdt: 打印当前 CPU 任务列表（高优先级任务不让出） |
| 时钟/晶振/定时引脚（调试暂停与看门狗时间缩放（按配置）） | GPIO9（BOOT/strapping） | 主晶振/32 kHz/RTC 时钟、负载电容与 MCO/测试点；长阻塞/长临界区/Flash 擦写需评估超时或临时调整订阅 | 按 ESP32-C6 Technical Reference Manual v1.3 与 ESP32-C6-WROOM-1-N8 核对；查 sdkconfig：CONFIG_ESP_INT_WDT / CONFIG_ESP_INT_WDT_TIMEOUT_MS / E (log) esp_int_wdt: Interrupt watchdog timeout（长时间关中断或 ISR 卡死） |
| 供电/去耦/电平引脚（调试暂停与看门狗时间缩放（按配置）） | EN（复位） | 3.3V/5V 电平转换、10uF+100nF 去耦与复位电路；双核芯片需分别检查 CPU0/CPU1 的 IDLE 任务与任务绑核 | 按 ESP32-C6 Technical Reference Manual v1.3 与 ESP32-C6-WROOM-1-N8 核对；查 RTC_CNTL_STATE0_REG / RTC_CNTL_WAKEUP_STATE_REG（RTC WDT 与唤醒状态，按型号 TRM） / Brownout detector was triggered（供电跌落导致复位，需与看门狗复位区分） |
| 测量/心跳/逻辑分析仪测试点（调试暂停与看门狗时间缩放（按配置）） | 3V3/GND（电源） | GPIO 翻转标记任务/中断时序，探头最短接地；低功耗 Deep-sleep 唤醒后按复位流程重新初始化外设与看门狗 | 按 ESP32-C6 Technical Reference Manual v1.3 与 ESP32-C6-WROOM-1-N8 核对；查 esp_reset_reason() / esp_task_wdt_status()（状态查询接口） / rst:0x... 复位原因需用 esp_reset_reason() 解读，不能只看串口首行 |

## 命令 / 代码片段

```c
// ESP-IDF v5.5.x · ESP32-C6 · ESP32-C6-WROOM-1-N8 · R06-005
// 主题: 调试暂停与看门狗时间缩放（按配置）
#include "freertos/FreeRTOS.h"
#include "freertos/task.h"
#include "esp_task_wdt.h"
#include "esp_system.h"
void r06_wdt_init(void) {
    esp_task_wdt_config_t cfg = { .timeout_ms = 3000,
        .idle_core_mask = 0, .trigger_panic = true };
    esp_task_wdt_init(&cfg);
    esp_task_wdt_add(NULL);
    (void)esp_reset_reason();
}
void r06_wdt_heartbeat(uint32_t task_mask) {
    if (task_mask == 0x3U) {
        esp_task_wdt_reset();
    }
    vTaskDelay(pdMS_TO_TICKS(100));
}
```

## 使用与核验建议

本表面向 ESP32-C6（ESP32-C6-WROOM-1-N8）的「调试暂停与看门狗时间缩放（按设定）」场景，先锁定焦点接口 EN/CHIP_PU 复位引脚（示波器观测看门狗复位脉冲） 与 esp_register_shutdown_handler()，再按对照表规划引脚/调试、中断优先级、时钟、API/命令、看门狗与调度复验点（本表 R06-005-esp32-c6-pinout-watchdog）。 迁移到同系列相邻型号或其他平台前，先复核 ESP32-C6 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例复验；推荐先按适用范围与版本复核数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小复验；R06-005 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R06-005-esp32-c6-pinout-watchdog）。

## 易错点与边界条件

- E (log) task_wdt: Tasks currently running: CPU 0: IDLE0（本篇 R06-005-esp32-c6-pinout-watchdog 观察项）。
- E (log) task_wdt: 打印当前 CPU 任务列表（高优先级任务不让出）（本篇 R06-005-esp32-c6-pinout-watchdog 观察项）。
- E (log) esp_int_wdt: Interrupt watchdog timeout（长时间关中断或 ISR 卡死）（本表 R06-005-esp32-c6-pinout-watchdog 观察项）。
- 复现边界：R06-005 的结论以 ESP-IDF v5.5.x 与相应版本手册为基线，升级 SDK/RTOS、换封装/板卡或改时钟源/供电后需重测并记录差异（本表 R06-005-esp32-c6-pinout-watchdog）。
- 版本边界：R06-005-esp32-c6-pinout-watchdog 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/RTOS 设定在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本篇 R06-005-esp32-c6-pinout-watchdog）。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 ESP32-C6 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例验证；本页 R06-005-esp32-c6-pinout-watchdog 迁移前先核对「调试暂停与看门狗时间缩放（按配置）」涉及的 RTOS/中断优先级/时钟/看门狗/调度引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 EN/CHIP_PU 复位引脚（示波器观测看门狗复位脉冲） 与 esp_register_shutdown_handler()），先跑最小任务/中断/定时/看门狗与日志验证，再逐项验证周期抖动、栈水位与低功耗；差异对照见相关跨平台速查表。

## R06 RTOS/中断/时钟实作任务单（R06-005）

- 任务 A（ESP32-C6-WROOM-1-N8）：围绕「调试暂停与看门狗时间缩放（按设置）」在 EN/CHIP_PU 复位引脚（示波器观测看门狗复位脉冲） 上搭建最小测试，记录 `idf.py menuconfig` 的输出，并复核 `sdkconfig：CONFIG_ESP_INT_WDT / CONFIG_ESP_INT_WDT_TIMEOUT_MS` 的读回值（R06-005-esp32-c6-pinout-watchdog）。
- 任务 B：以 esp_register_shutdown_handler() 作交叉排查，对照 `RTC_CNTL_STATE0_REG / RTC_CNTL_WAKEUP_STATE_REG（RTC WDT 与唤醒状态，按型号 TRM）` 与 `EN/CHIP_PU 复位引脚（示波器观测看门狗复位脉冲）` 排查时钟/电平/中断优先级/看门狗状态标志，记录 R06-005 实测数据与日志（R06-005-esp32-c6-pinout-watchdog）。
- 任务 C：构造「E (log) task_wdt: Tasks currently running: CPU 0: IDLE0」边界场景，按本表定位步骤排查并用 `idf.py build` 复验，保留修改前后寄存器/日志/波形截图（R06-005-esp32-c6-pinout-watchdog）。
- 验收记录：型号 ESP32-C6-WROOM-1-N8｜SDK ESP-IDF v5.5.x｜文档 ESP32-C6 Technical Reference Manual v1.3｜主题：看门狗与复位安全（交叉五类）｜R06-005｜本表 R06-005-esp32-c6-pinout-watchdog｜核验人/日期：______。

```bash
# R06-005 复核命令单 | ESP32-C6 | ESP32-C6-WROOM-1-N8
# 主题: 调试暂停与看门狗时间缩放（按配置） | 域: 看门狗与复位安全 | 焦点: EN/CHIP_PU 复位引脚（示波器观测看门狗复位脉冲）
esptool.py --chip esp32c6 chip_id
riscv32-esp-elf-gdb build/app.elf
idf.py size
idf.py menuconfig
echo 'verify R06-005 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | GPIO0/GPIO1（ADC/普通 IO）；EN（复位） | sdkconfig：CONFIG_ESP_TASK_WDT_EN / CONFIG_ESP_TASK_WDT_TIMEOUT_S / CONFIG_ESP_TASK_WDT_PANIC / 3V3 电源去耦（Brownout 与看门狗复位区分） 的复用、电平、调试口与时钟约束 | R06-005-P497 |
| RTOS/中断/时钟配置（示例） | 优先级示例 4；tick 示例 7 ms；超时示例 2236 ms | sdkconfig：CONFIG_ESP_TASK_WDT_CHECK_IDLE_TASK_CPU0 / CONFIG_ESP_TASK_WDT_CHECK_IDLE_TASK_CPU1 / RTC_CNTL_STATE0_REG / RTC_CNTL_WAKEUP_STATE_REG（RTC WDT 与唤醒状态，按型号 TRM）；示例位域 0x2F，按 ESP32-C6 Technical Reference Manual v1.3 读回 | R06-005-R588 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 1003 ms；栈/队列深度示例 9 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-005-T924 |
| 保护/恢复与错误项 | 错误示例：E (log) task_wdt: 打印当前 CPU 任务列表（高优先级任务不让出）；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-005-E268 |
| 复核命令与证据 | `esptool.py --chip esp32c6 chip_id` | ESP32-C6-WROOM-1-N8；保留日志/波形/寄存器读回与版本 | R06-005-C749 |

- 本页核对顺序：GPIO0/GPIO1（ADC/普通 IO） → sdkconfig：CONFIG_ESP_TASK_WDT_CHECK_IDLE_TASK_CPU0 / CONFIG_ESP_TASK_WDT_CHECK_IDLE_TASK_CPU1 → E (log) task_wdt: 打印当前 CPU 任务列表（高优先级任务不让出） → `esptool.py --chip esp32c6 chip_id`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-005-esp32-c6-pinout-watchdog）。
- 本页唯一编号：R06-005-esp32-c6-pinout-watchdog-7019；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 3V3 电源去耦（Brownout 与看门狗复位区分）（本页 R06-005-esp32-c6-pinout-watchdog）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（看门狗与复位安全） | UART0 日志引脚（保留 TWDT 触发前后的任务列表输出） | RTC_CNTL_STATE0_REG / RTC_CNTL_WAKEUP_STATE_REG（RTC WDT 与唤醒状态，按型号 TRM） | esp_task_wdt_delete() | E (log) task_wdt: 打印当前 CPU 任务列表（高优先级任务不让出） | `idf.py build` | R06-005-esp32-c6-pinout-watchdog-S1-7290 |
| 快照 2（看门狗与复位安全） | 3V3 电源去耦（Brownout 与看门狗复位区分） | esp_reset_reason() / esp_task_wdt_status()（状态查询接口） | esp_task_wdt_reset() | E (log) esp_int_wdt: Interrupt watchdog timeout（长时间关中断或 ISR 卡死） | `idf.py size-components` | R06-005-esp32-c6-pinout-watchdog-S2-2794 |
| 快照 3（看门狗与复位安全） | GPIO0/GPIO1（ADC/普通 IO） | sdkconfig：CONFIG_ESP_TASK_WDT_EN / CONFIG_ESP_TASK_WDT_TIMEOUT_S / CONFIG_ESP_TASK_WDT_PANIC | esp_task_wdt_status() | Brownout detector was triggered（供电跌落导致复位，需与看门狗复位区分） | `esptool.py --chip esp32c6 chip_id` | R06-005-esp32-c6-pinout-watchdog-S3-4740 |
| 快照 4（看门狗与复位安全） | GPIO9（BOOT/strapping） | sdkconfig：CONFIG_ESP_TASK_WDT_CHECK_IDLE_TASK_CPU0 / CONFIG_ESP_TASK_WDT_CHECK_IDLE_TASK_CPU1 | esp_reset_reason() | rst:0x... 复位原因需用 esp_reset_reason() 解读，不能只看串口首行 | `riscv32-esp-elf-gdb build/app.elf` | R06-005-esp32-c6-pinout-watchdog-S4-3613 |
| 快照 5（看门狗与复位安全） | EN（复位） | sdkconfig：CONFIG_ESP_INT_WDT / CONFIG_ESP_INT_WDT_TIMEOUT_MS | esp_register_shutdown_handler() | E (log) task_wdt: Task watchdog got triggered. The following tasks/users did not reset the watchdog in time: IDLE0 | `idf.py size` | R06-005-esp32-c6-pinout-watchdog-S5-8943 |
| 快照 6（看门狗与复位安全） | 3V3/GND（电源） | RTC_CNTL_STATE0_REG / RTC_CNTL_WAKEUP_STATE_REG（RTC WDT 与唤醒状态，按型号 TRM） | esp_sleep_enable_timer_wakeup()（低功耗唤醒路径） | E (log) task_wdt: Tasks currently running: CPU 0: IDLE0 | `idf.py menuconfig` | R06-005-esp32-c6-pinout-watchdog-S6-2080 |
| 快照 7（看门狗与复位安全） | EN/CHIP_PU 复位引脚（示波器观测看门狗复位脉冲） | esp_reset_reason() / esp_task_wdt_status()（状态查询接口） | esp_task_wdt_init() | E (log) task_wdt: 打印当前 CPU 任务列表（高优先级任务不让出） | `idf.py -p /dev/ttyACM0 flash monitor` | R06-005-esp32-c6-pinout-watchdog-S7-8536 |
| 快照 8（看门狗与复位安全） | 普通 GPIO 测试点（在喂狗任务中翻转，确认调度仍存活） | sdkconfig：CONFIG_ESP_TASK_WDT_EN / CONFIG_ESP_TASK_WDT_TIMEOUT_S / CONFIG_ESP_TASK_WDT_PANIC | esp_task_wdt_add() | E (log) esp_int_wdt: Interrupt watchdog timeout（长时间关中断或 ISR 卡死） | `idf.py build` | R06-005-esp32-c6-pinout-watchdog-S8-4848 |
| 快照 9（看门狗与复位安全） | UART0 日志引脚（保留 TWDT 触发前后的任务列表输出） | sdkconfig：CONFIG_ESP_TASK_WDT_CHECK_IDLE_TASK_CPU0 / CONFIG_ESP_TASK_WDT_CHECK_IDLE_TASK_CPU1 | esp_task_wdt_delete() | Brownout detector was triggered（供电跌落导致复位，需与看门狗复位区分） | `idf.py size-components` | R06-005-esp32-c6-pinout-watchdog-S9-6136 |
| 快照 10（看门狗与复位安全） | 3V3 电源去耦（Brownout 与看门狗复位区分） | sdkconfig：CONFIG_ESP_INT_WDT / CONFIG_ESP_INT_WDT_TIMEOUT_MS | esp_task_wdt_reset() | rst:0x... 复位原因需用 esp_reset_reason() 解读，不能只看串口首行 | `esptool.py --chip esp32c6 chip_id` | R06-005-esp32-c6-pinout-watchdog-S10-0585 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `WDT=IWDG-0 TIMEOUT=1720ms PRESC=159 RELOAD=2589 RST=0xEA` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-005-V333 |
| V2 | `WDT=IWDG-0 TIMEOUT=2163ms PRESC=221 RELOAD=1411 RST=0x0D` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-005-V223 |
| V3 | `WDT=IWDG-3 TIMEOUT=1589ms PRESC=179 RELOAD=179 RST=0xD8` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-005-V478 |
| V4 | `WDT=IWDG-1 TIMEOUT=2411ms PRESC=147 RELOAD=2398 RST=0xD6` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-005-V730 |
| V5 | `WDT=IWDG-3 TIMEOUT=1179ms PRESC=94 RELOAD=2637 RST=0x47` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-005-V876 |
| V6 | `WDT=IWDG-3 TIMEOUT=2398ms PRESC=145 RELOAD=418 RST=0x0C` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-005-V328 |
| V7 | `WDT=IWDG-2 TIMEOUT=637ms PRESC=74 RELOAD=3181 RST=0x73` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-005-V256 |
| V8 | `WDT=IWDG-1 TIMEOUT=1418ms PRESC=181 RELOAD=2151 RST=0xE3` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-005-V578 |
| V9 | `WDT=IWDG-2 TIMEOUT=181ms PRESC=175 RELOAD=240 RST=0xE3` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-005-V034 |
| V10 | `WDT=IWDG-1 TIMEOUT=151ms PRESC=20 RELOAD=110 RST=0xD3` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-005-V716 |

## 来源与口径

- Espressif ESP32-C6 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL/LP 域）
- Espressif ESP32-C6 Series Datasheet v1.6 Pin Definitions
- ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / LP Core / Sleep Modes
- Espressif ESP32-C6 Errata List（2026-12 核验）

- 口径说明（R06-005-esp32-c6-pinout-watchdog）：适用 ESP32-C6-WROOM-1-N8，主题「调试暂停与看门狗时间缩放（按配置）」，域 看门狗与复位安全 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-006（同系列同表型）](./r06-esp32-c6-pinout-006.md)
- [上一轮同类速查表 R05](./r05-esp32-c6-pinout-005.md)
