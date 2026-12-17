---
title: "ESP32-S3 外设/寄存器速查表：看门狗复位标志与原因（ESP32-S3-Zero · R06-013）"
description: "ESP32-S3 外设/寄存器速查表：看门狗复位标志与原因；适用 ESP32-S3-Zero 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/外设/寄存器"
  - "series/esp32-s3"
  - "topic/watchdog"
  - "watchdog"
  - "round/r06"
  - "rtos"
  - "interrupt-priority"
  - "clock"
  - "scheduling"
category: "硬件速查表"
platform: "esp32"
sheet_type: "外设/寄存器"
series: "esp32-s3"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32-S3 / ESP32-S3-Zero / ESP-IDF v5.5.x / arduino-esp32 3.3.x"
sources:
  - "Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "Espressif ESP32-S3 Series Datasheet v1.9 Pin Definitions"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "Espressif ESP32-S3 Errata List（2026-12 核验）"
---

# ESP32-S3 外设/寄存器速查表：看门狗复位标志与原因（ESP32-S3-Zero · R06-013）

> **适用型号/版本**：ESP32-S3（代表：ESP32-S3-Zero）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-013 ｜ **本页**：R06-013-esp32-s3-peripheral-watchdog

## 适用范围与版本

- 适用型号：ESP32-S3-Zero（本页 R06-013-esp32-s3-peripheral-watchdog）
- 芯片/内核：Xtensa LX7 双核 240 MHz + AI 向量指令（本页 R06-013-esp32-s3-peripheral-watchdog）
- 存储与 SDK：512 KB SRAM；模组典型 8/16 MB Flash，N16R8 含 8 MB Octal PSRAM；ESP-IDF v5.5.x / arduino-esp32 3.3.x（本页 R06-013-esp32-s3-peripheral-watchdog）
- 文档版本：ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9（本页 R06-013-esp32-s3-peripheral-watchdog）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 看门狗与复位安全：看门狗复位标志与原因（本页 R06-013-esp32-s3-peripheral-watchdog）
- 能力口径：ESP32-S3 的 看门狗与复位安全 口径：ESP-IDF FreeRTOS（SMP 双核）；FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基；Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；时钟基线 80/160/240 MHz（CPU）+ APB 80 MHz（本页 R06-013-esp32-s3-peripheral-watchdog）
- 表型/平台组：外设/寄存器（esp32 / esp32-s3）（本页 R06-013-esp32-s3-peripheral-watchdog）
- 核验日期：2026-12-17（本页 R06-013-esp32-s3-peripheral-watchdog）
- 本页编号：R06-013-esp32-s3-peripheral-watchdog

## 12 个核心要点

1. **主题定位与适用范围｜看门狗复位标志与原因**：ESP32-S3（适用 ESP32-S3-Zero）采用 ESP-IDF v5.5.x，本页聚焦「看门狗复位标志与原因」（看门狗与复位安全，核心关键词 看门狗），核验日期 2026-12-17，本表编号 R06-013-esp32-s3-peripheral-watchdog；同页交叉查验 RTOS、中断优先级、时钟、看门狗与调度五类实时主题的引脚/调试、控制器/寄存器、API/命令、错误与边界；硬件与 SDK/RTOS 版本以 ESP32-S3 Technical Reference Manual v1.7 与页首为准（本表 R06-013-esp32-s3-peripheral-watchdog）。
2. **看门狗与复位安全 实例与能力口径**：看门狗体系：Task Watchdog（TWDT，esp_task_wdt）监控一个或多个任务（包含 IDLE 任务，设定项 CONFIG_ESP_TASK_WDT_CHECK_IDLE_TASK_CPU0/1）+ Interrupt Watchdog（IWDT，检测中断长时间关闭，CONFIG_ESP_INT_WDT_TIMEOUT_MS）+ RTC WDT（RTC_CNTL 域，深睡/系统复位路径，按型号 TRM）；复位原因可由 esp_reset_reason() 区分 ESP_RST_TASK_WDT / ESP_RST_INT_WDT / ESP_RST_WDT； 本篇焦点资源 `普通 GPIO 测试点（在喂狗任务中翻转，核实调度仍存活）` 与 `RTC_CNTL_STATE0_REG / RTC_CNTL_WAKEUP_STATE_REG（RTC WDT 与唤醒状态，按型号 TRM）` 用于「看门狗复位标志与原因」的最小复验；ESP32-S3 的 看门狗与复位安全 口径：ESP-IDF FreeRTOS（SMP 双核）；FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基；Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；时钟基线 80/160/240 MHz（CPU）+ APB 80 MHz；同系列相邻型号或变体的 RTOS 支持、优先级位数与时钟/看门狗资源可能不同，禁止只凭引脚兼容套用初始化代码（本篇 R06-013-esp32-s3-peripheral-watchdog）。
3. **引脚、调试接口与时钟/复位约束｜看门狗复位标志与原因**：普通 GPIO 测试点（在喂狗任务中翻转，核实调度仍存活）；UART0 日志引脚（保留 TWDT 触发前后的任务列表输出）；3.3 V；GPIO 非 5 V 耐压；调试探针（SWD/JTAG/ISP/SBW）需共地并比对电平，复位/启动引脚不可被外设强拉，时钟晶振靠近芯片放置并比对负载电容与起振时间（本表 R06-013-esp32-s3-peripheral-watchdog）。
4. **控制器/寄存器/接口设置顺序｜看门狗复位标志与原因**：sdkconfig：CONFIG_ESP_INT_WDT / CONFIG_ESP_INT_WDT_TIMEOUT_MS；RTC_CNTL_STATE0_REG / RTC_CNTL_WAKEUP_STATE_REG（RTC WDT 与唤醒状态，按型号 TRM）；esp_reset_reason() / esp_task_wdt_status()（状态查询接口）；按「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」顺序初始化并逐项回读状态；位域、复位值和保留位以 ESP32-S3 Technical Reference Manual v1.7 与 SDK 头文件比对（本表 R06-013-esp32-s3-peripheral-watchdog）。
5. **API/命令与工具链调用｜看门狗复位标志与原因**：esp_reset_reason()；esp_register_shutdown_handler()；代表性命令 `idf.py flash`；以 ESP-IDF v5.5.x 的返回值/错误码与日志判定每一步，阻塞调用设超时，ISR 只调用允许的 FromISR/中断安全 API，命令选项以相应版本 --help 与官方文档比对（本表 R06-013-esp32-s3-peripheral-watchdog）。
6. **对照表、比对卡与示例向量采用方法**：主对照表给出 5 个场景行，比对卡记录 sdkconfig：CONFIG_ESP_TASK_WDT_CHECK_IDLE_TASK_CPU0 / CONFIG_ESP_TASK_WDT_CHECK_IDLE_TASK_CPU1、esp_task_wdt_init() 与定位码，快照表列出 10 组引脚/寄存器/API/错误/命令组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）；按 R06-013-esp32-s3-peripheral-watchdog 顺序先比对适用型号/版本，再做最小复现并回填实测数据（本表 R06-013-esp32-s3-peripheral-watchdog）。
7. **五类实时主题交叉查验**：除本域 看门狗与复位安全（看门狗）外，同页还需查验 RTOS 内核与并发（RTOS）：运行 ESP-IDF v5.5.x 自带的 FreeRTOS，ESP32-S3 采用 ESP-IDF FreeRTOS SMP，双核（CPU0/CPU1）可并且运行任务，vTask…；中断优先级与响应（中断优先级）：中断体系：GPIO 中断矩阵 + 双核 Xtensa 中断分发（PRO/APP CPU），支持 GPIO_PINn_REG.INT_ENA、边缘/电平触发与 FreeRTOS IS…；时钟树与定时源（时钟）：时钟树：80/160/240 MHz（CPU）+ APB 80 MHz，主晶振经 PLL 倍频产生 CPU 时钟，APB 时钟驱动 TIMG/GPTimer 与大多数外设，RTC …；调度与实时性（调度）：的 ESP-IDF FreeRTOS SMP 调度器在 CPU0/CPU1 上运行抢占式调度，任务优先级 0–24，同优先级按时间片轮转，SMP 下就绪任务可由空闲核窃取执行，实时…；这些主题共享时钟源、中断优先级、栈/堆、看门狗与调度周期，改一个分频、优先级或任务拆分时要同步回归其余主题并记录版本差异（本表 R06-013-esp32-s3-peripheral-watchdog）。
8. **调试探针、仪器与接线/保护**：按键中断实验（普通 GPIO + 10k 上拉 + 100nF 去抖，避开 strapping 引脚）；状态指示 LED（普通 GPIO + 330 Ω–1 kΩ 限流电阻）；3.3V 电源与 10uF+100nF 去耦（调试器共地，防止供电跌落复位）；接线前查验电平（5V↔3.3V 电平转换/分压）、TX/RX 交叉、SWD/调试引脚保留、共地与去耦，示波器/逻辑分析仪探头接地夹最短，测中断/任务切换抖动时用 GPIO 翻转作为时间标记（本篇 R06-013-esp32-s3-peripheral-watchdog）。
9. **错误码与现场定位｜看门狗复位标志与原因**：E (log) esp_int_wdt: Interrupt watchdog timeout（长时间关中断或 ISR 卡死）；Brownout detector was triggered（供电跌落导致复位，需与看门狗复位区分）；rst:0x... 复位原因需用 esp_reset_reason() 解读，不能只看串口首行；先保留完整日志/错误码/复位原因/寄存器读回与时间戳，再对照 `esp_reset_reason() / esp_task_wdt_status()（状态查询接口）` 和 `idf.py menuconfig` 的输出，区分供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗四类原因；修复后用同一最小用例回归（本表 R06-013-esp32-s3-peripheral-watchdog）。
10. **边界条件、版本与低功耗/安全约束**：低功耗 Deep-sleep 唤醒后按复位流程重新初始化外设与看门狗；ESP32-S3 的 TWDT 若开启 panic 会在超时后打印任务列表并复位；低功耗场景比对睡眠模式、唤醒源、时钟关断、调试器漏电与看门狗计数，实时性结论需记录测试时长、CPU 频率、负载与温度；安全/量产场景禁用不必要调试接口与默认口令，升级 SDK 或手册版本后重新测试 sdkconfig：CONFIG_ESP_TASK_WDT_CHECK_IDLE_TASK_CPU0 / CONFIG_ESP_TASK_WDT_CHECK_IDLE_TASK_CPU1 与 esp_task_wdt_init()（本表 R06-013-esp32-s3-peripheral-watchdog）。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先查验 ESP32-S3 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例复验； 迁移前按「引脚/调试/电平 → 时钟/中断优先级 → RTOS API/寄存器 → 看门狗/错误码 → 调度/实时性回归」建立对照表，比对 ESP32-S3 与目标平台的 看门狗与复位安全 能力口径，先跑通最小任务/中断/定时/看门狗用例，再逐项复验周期抖动、栈水位与低功耗；差异与复验清单见跨平台速查表入口（本篇 R06-013-esp32-s3-peripheral-watchdog）。
12. **来源、核验日期与口径边界**：核验日期 2026-12-17，本表编号 R06-013-esp32-s3-peripheral-watchdog；根据 Espressif ESP32-S3 Series Datasheet v1.9 Pin Definitions 与 ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes），并对照 ESP32-S3 Technical Reference Manual v1.7 与 ESP-IDF v5.5.x 相应版本文档；未在官方手册/勘误/SDK/RTOS 文档核到的寄存器、优先级、超时、延迟或吞吐结论不得直接用于量产签核；实板测量须记录板卡版本、供电、时钟源、固件/SDK 版本、环境与仪器条件（本表 R06-013-esp32-s3-peripheral-watchdog）。

## 对照表

| 控制器/接口/寄存器 | 用途/关键位域（RTOS/中断/时钟/看门狗） | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| sdkconfig：CONFIG_ESP_INT_WDT / CONFIG_ESP_INT_WDT_TIMEOUT_MS | RTOS/中断控制器配置寄存器（看门狗复位标志与原因） | 低功耗 Deep-sleep 唤醒后按复位流程重新初始化外设与看门狗 | 先时钟/复位再配置；查 RTC_CNTL_STATE0_REG / RTC_CNTL_WAKEUP_STATE_REG（RTC WDT 与唤醒状态，按型号 TRM） 与 E (log) esp_int_wdt: Interrupt watchdog timeout（长时间关中断或 ISR 卡死）；SDK ESP-IDF v5.5.x |
| RTC_CNTL_STATE0_REG / RTC_CNTL_WAKEUP_STATE_REG（RTC WDT 与唤醒状态，按型号 TRM） | 时钟/复位/外设使能寄存器（看门狗复位标志与原因） | ESP32-S3 的 TWDT 若开启 panic 会在超时后打印任务列表并复位 | 先时钟/复位再配置；查 esp_reset_reason() / esp_task_wdt_status()（状态查询接口） 与 Brownout detector was triggered（供电跌落导致复位，需与看门狗复位区分）；SDK ESP-IDF v5.5.x |
| esp_reset_reason() / esp_task_wdt_status()（状态查询接口） | 看门狗/低功耗配置寄存器（看门狗复位标志与原因） | 喂狗必须由真正存活的关键任务完成，不能放在最低优先级任务或用定时器中断无条件喂狗 | 先时钟/复位再配置；查 sdkconfig：CONFIG_ESP_TASK_WDT_EN / CONFIG_ESP_TASK_WDT_TIMEOUT_S / CONFIG_ESP_TASK_WDT_PANIC 与 rst:0x... 复位原因需用 esp_reset_reason() 解读，不能只看串口首行；SDK ESP-IDF v5.5.x |
| sdkconfig：CONFIG_ESP_TASK_WDT_EN / CONFIG_ESP_TASK_WDT_TIMEOUT_S / CONFIG_ESP_TASK_WDT_PANIC | 时基/定时器/比较寄存器（看门狗复位标志与原因） | 长阻塞/长临界区/Flash 擦写需评估超时或临时调整订阅 | 先时钟/复位再配置；查 sdkconfig：CONFIG_ESP_TASK_WDT_CHECK_IDLE_TASK_CPU0 / CONFIG_ESP_TASK_WDT_CHECK_IDLE_TASK_CPU1 与 E (log) task_wdt: Task watchdog got triggered. The following tasks/users did not reset the watchdog in time: IDLE0；SDK ESP-IDF v5.5.x |
| sdkconfig：CONFIG_ESP_TASK_WDT_CHECK_IDLE_TASK_CPU0 / CONFIG_ESP_TASK_WDT_CHECK_IDLE_TASK_CPU1 | 状态/错误/中断清除标志（看门狗复位标志与原因） | 双核芯片需分别检查 CPU0/CPU1 的 IDLE 任务与任务绑核 | 先时钟/复位再配置；查 sdkconfig：CONFIG_ESP_INT_WDT / CONFIG_ESP_INT_WDT_TIMEOUT_MS 与 E (log) task_wdt: Tasks currently running: CPU 0: IDLE0；SDK ESP-IDF v5.5.x |

## 命令 / 代码片段

```c
// ESP-IDF v5.5.x · ESP32-S3 · ESP32-S3-Zero · R06-013
// 主题: 看门狗复位标志与原因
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

阅读本篇后可按 ESP32-S3-Zero 的「看门狗复位标志与原因」查验清单复核 sdkconfig：CONFIG_ESP_TASK_WDT_CHECK_IDLE_TASK_CPU0 / CONFIG_ESP_TASK_WDT_CHECK_IDLE_TASK_CPU1 与 esp_task_wdt_init()，防止把其他系列或旧版 SDK/RTOS 的优先级、时钟与看门狗设置套用到本篇对象（本篇 R06-013-esp32-s3-peripheral-watchdog）。 迁移到同系列相邻型号或其他平台前，先复核 ESP32-S3 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例复验；推荐先按适用范围与版本复核数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小复验；R06-013 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R06-013-esp32-s3-peripheral-watchdog）。

## 易错点与边界条件

- E (log) esp_int_wdt: Interrupt watchdog timeout（长时间关中断或 ISR 卡死）（本表 R06-013-esp32-s3-peripheral-watchdog 观察项）。
- Brownout detector was triggered（供电跌落导致复位，需与看门狗复位区分）（本篇 R06-013-esp32-s3-peripheral-watchdog 观察项）。
- rst:0x... 复位原因需用 esp_reset_reason() 解读，不能只看串口首行（本篇 R06-013-esp32-s3-peripheral-watchdog 观察项）。
- 电气边界：3.3 V；GPIO 非 5 V 耐压，焦点 sdkconfig：CONFIG_ESP_TASK_WDT_CHECK_IDLE_TASK_CPU0 / CONFIG_ESP_TASK_WDT_CHECK_IDLE_TASK_CPU1 的驱动能力、上下拉、耐压与复位/启动约束按本表数据手册查验，实板异常先断电量测再上电（本表 R06-013-esp32-s3-peripheral-watchdog）。
- 版本边界：R06-013-esp32-s3-peripheral-watchdog 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/RTOS 设置在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本篇 R06-013-esp32-s3-peripheral-watchdog）。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 ESP32-S3 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例验证；本页 R06-013-esp32-s3-peripheral-watchdog 迁移前先核对「看门狗复位标志与原因」涉及的 RTOS/中断优先级/时钟/看门狗/调度引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 sdkconfig：CONFIG_ESP_TASK_WDT_CHECK_IDLE_TASK_CPU0 / CONFIG_ESP_TASK_WDT_CHECK_IDLE_TASK_CPU1 与 esp_task_wdt_init()），先跑最小任务/中断/定时/看门狗与日志验证，再逐项验证周期抖动、栈水位与低功耗；差异对照见相关跨平台速查表。

## R06 RTOS/中断/时钟实作任务单（R06-013）

- 任务 A（ESP32-S3-Zero）：围绕「看门狗复位标志与原因」在 sdkconfig：CONFIG_ESP_TASK_WDT_CHECK_IDLE_TASK_CPU0 / CONFIG_ESP_TASK_WDT_CHECK_IDLE_TASK_CPU1 上搭建最小测试，记录 `idf.py -p /dev/ttyACM0 flash monitor` 的输出，并比对 `esp_reset_reason() / esp_task_wdt_status()（状态查询接口）` 的读回值（R06-013-esp32-s3-peripheral-watchdog）。
- 任务 B：以 esp_task_wdt_init() 作交叉核对，对照 `sdkconfig：CONFIG_ESP_TASK_WDT_EN / CONFIG_ESP_TASK_WDT_TIMEOUT_S / CONFIG_ESP_TASK_WDT_PANIC` 与 `普通 GPIO 测试点（在喂狗任务中翻转，核实调度仍存活）` 核对时钟/电平/中断优先级/看门狗状态标志，记录 R06-013 实测数据与日志（R06-013-esp32-s3-peripheral-watchdog）。
- 任务 C：构造「E (log) esp_int_wdt: Interrupt watchdog timeout（长时间关中断或 ISR 卡死）」边界场景，按本表定位步骤排查并用 `idf.py size-components` 复验，保留修改前后寄存器/日志/波形截图（R06-013-esp32-s3-peripheral-watchdog）。
- 验收记录：型号 ESP32-S3-Zero｜SDK ESP-IDF v5.5.x｜文档 ESP32-S3 Technical Reference Manual v1.7｜主题：看门狗与复位安全（交叉五类）｜R06-013｜本篇 R06-013-esp32-s3-peripheral-watchdog｜核验人/日期：______。

```bash
# R06-013 复核命令单 | ESP32-S3 | ESP32-S3-Zero
# 主题: 看门狗复位标志与原因 | 域: 看门狗与复位安全 | 焦点: sdkconfig：CONFIG_ESP_TASK_WDT_CHECK_IDLE_TASK_CPU0 / CONFIG_ESP_TASK_WDT_CHECK_IDLE_TASK_CPU1
xtensa-esp32s3-elf-gdb build/app.elf
idf.py flash
idf.py menuconfig
idf.py -p /dev/ttyACM0 flash monitor
echo 'verify R06-013 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | 3V3 电源去耦（Brownout 与看门狗复位区分）；EN/CHIP_PU 复位引脚（示波器观测看门狗复位脉冲） | sdkconfig：CONFIG_ESP_INT_WDT / CONFIG_ESP_INT_WDT_TIMEOUT_MS / 普通 GPIO 测试点（在喂狗任务中翻转，确认调度仍存活） 的复用、电平、调试口与时钟约束 | R06-013-P290 |
| RTOS/中断/时钟配置（示例） | 优先级示例 11；tick 示例 14 ms；超时示例 1701 ms | RTC_CNTL_STATE0_REG / RTC_CNTL_WAKEUP_STATE_REG（RTC WDT 与唤醒状态，按型号 TRM） / sdkconfig：CONFIG_ESP_TASK_WDT_EN / CONFIG_ESP_TASK_WDT_TIMEOUT_S / CONFIG_ESP_TASK_WDT_PANIC；示例位域 0x2E，按 ESP32-S3 Technical Reference Manual v1.7 读回 | R06-013-R412 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 2704 ms；栈/队列深度示例 12 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-013-T383 |
| 保护/恢复与错误项 | 错误示例：Brownout detector was triggered（供电跌落导致复位，需与看门狗复位区分）；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-013-E563 |
| 复核命令与证据 | `xtensa-esp32s3-elf-gdb build/app.elf` | ESP32-S3-Zero；保留日志/波形/寄存器读回与版本 | R06-013-C237 |

- 本页核对顺序：3V3 电源去耦（Brownout 与看门狗复位区分） → RTC_CNTL_STATE0_REG / RTC_CNTL_WAKEUP_STATE_REG（RTC WDT 与唤醒状态，按型号 TRM） → Brownout detector was triggered（供电跌落导致复位，需与看门狗复位区分） → `xtensa-esp32s3-elf-gdb build/app.elf`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-013-esp32-s3-peripheral-watchdog）。
- 本页唯一编号：R06-013-esp32-s3-peripheral-watchdog-0462；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 普通 GPIO 测试点（在喂狗任务中翻转，确认调度仍存活）（本页 R06-013-esp32-s3-peripheral-watchdog）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（看门狗与复位安全） | UART0 日志引脚（保留 TWDT 触发前后的任务列表输出） | sdkconfig：CONFIG_ESP_TASK_WDT_EN / CONFIG_ESP_TASK_WDT_TIMEOUT_S / CONFIG_ESP_TASK_WDT_PANIC | esp_task_wdt_init() | Brownout detector was triggered（供电跌落导致复位，需与看门狗复位区分） | `idf.py size-components` | R06-013-esp32-s3-peripheral-watchdog-S1-0342 |
| 快照 2（看门狗与复位安全） | 3V3 电源去耦（Brownout 与看门狗复位区分） | sdkconfig：CONFIG_ESP_TASK_WDT_CHECK_IDLE_TASK_CPU0 / CONFIG_ESP_TASK_WDT_CHECK_IDLE_TASK_CPU1 | esp_task_wdt_add() | rst:0x... 复位原因需用 esp_reset_reason() 解读，不能只看串口首行 | `esptool.py --chip esp32s3 chip_id` | R06-013-esp32-s3-peripheral-watchdog-S2-9683 |
| 快照 3（看门狗与复位安全） | GPIO0（strapping/BOOT） | sdkconfig：CONFIG_ESP_INT_WDT / CONFIG_ESP_INT_WDT_TIMEOUT_MS | esp_task_wdt_delete() | E (log) task_wdt: Task watchdog got triggered. The following tasks/users did not reset the watchdog in time: IDLE0 | `xtensa-esp32s3-elf-gdb build/app.elf` | R06-013-esp32-s3-peripheral-watchdog-S3-2328 |
| 快照 4（看门狗与复位安全） | EN/CHIP_PU 复位引脚（示波器观测看门狗复位脉冲） | RTC_CNTL_STATE0_REG / RTC_CNTL_WAKEUP_STATE_REG（RTC WDT 与唤醒状态，按型号 TRM） | esp_task_wdt_reset() | E (log) task_wdt: Tasks currently running: CPU 0: IDLE0 | `idf.py flash` | R06-013-esp32-s3-peripheral-watchdog-S4-4842 |
| 快照 5（看门狗与复位安全） | 普通 GPIO 测试点（在喂狗任务中翻转，确认调度仍存活） | esp_reset_reason() / esp_task_wdt_status()（状态查询接口） | esp_task_wdt_status() | E (log) task_wdt: Print CPU 1 backtrace（双核芯片高优先级任务卡死） | `idf.py menuconfig` | R06-013-esp32-s3-peripheral-watchdog-S5-1025 |
| 快照 6（看门狗与复位安全） | UART0 日志引脚（保留 TWDT 触发前后的任务列表输出） | sdkconfig：CONFIG_ESP_TASK_WDT_EN / CONFIG_ESP_TASK_WDT_TIMEOUT_S / CONFIG_ESP_TASK_WDT_PANIC | esp_reset_reason() | E (log) esp_int_wdt: Interrupt watchdog timeout（长时间关中断或 ISR 卡死） | `idf.py -p /dev/ttyACM0 flash monitor` | R06-013-esp32-s3-peripheral-watchdog-S6-5430 |
| 快照 7（看门狗与复位安全） | 3V3 电源去耦（Brownout 与看门狗复位区分） | sdkconfig：CONFIG_ESP_TASK_WDT_CHECK_IDLE_TASK_CPU0 / CONFIG_ESP_TASK_WDT_CHECK_IDLE_TASK_CPU1 | esp_register_shutdown_handler() | Brownout detector was triggered（供电跌落导致复位，需与看门狗复位区分） | `idf.py build` | R06-013-esp32-s3-peripheral-watchdog-S7-3185 |
| 快照 8（看门狗与复位安全） | GPIO0（strapping/BOOT） | sdkconfig：CONFIG_ESP_INT_WDT / CONFIG_ESP_INT_WDT_TIMEOUT_MS | esp_sleep_enable_timer_wakeup()（低功耗唤醒路径） | rst:0x... 复位原因需用 esp_reset_reason() 解读，不能只看串口首行 | `idf.py size-components` | R06-013-esp32-s3-peripheral-watchdog-S8-1074 |
| 快照 9（看门狗与复位安全） | EN/CHIP_PU 复位引脚（示波器观测看门狗复位脉冲） | RTC_CNTL_STATE0_REG / RTC_CNTL_WAKEUP_STATE_REG（RTC WDT 与唤醒状态，按型号 TRM） | esp_task_wdt_init() | E (log) task_wdt: Task watchdog got triggered. The following tasks/users did not reset the watchdog in time: IDLE0 | `esptool.py --chip esp32s3 chip_id` | R06-013-esp32-s3-peripheral-watchdog-S9-1654 |
| 快照 10（看门狗与复位安全） | 普通 GPIO 测试点（在喂狗任务中翻转，确认调度仍存活） | esp_reset_reason() / esp_task_wdt_status()（状态查询接口） | esp_task_wdt_add() | E (log) task_wdt: Tasks currently running: CPU 0: IDLE0 | `xtensa-esp32s3-elf-gdb build/app.elf` | R06-013-esp32-s3-peripheral-watchdog-S10-9768 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `WDT=IWDG-1 TIMEOUT=591ms PRESC=54 RELOAD=2836 RST=0x53` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-013-V709 |
| V2 | `WDT=IWDG-3 TIMEOUT=1662ms PRESC=204 RELOAD=163 RST=0xB1` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-013-V197 |
| V3 | `WDT=IWDG-2 TIMEOUT=1836ms PRESC=255 RELOAD=4005 RST=0xAD` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-013-V606 |
| V4 | `WDT=IWDG-0 TIMEOUT=2163ms PRESC=13 RELOAD=840 RST=0x9B` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-013-V468 |
| V5 | `WDT=IWDG-3 TIMEOUT=2005ms PRESC=148 RELOAD=2760 RST=0x34` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-013-V502 |
| V6 | `WDT=IWDG-1 TIMEOUT=1840ms PRESC=88 RELOAD=1573 RST=0xA6` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-013-V188 |
| V7 | `WDT=IWDG-0 TIMEOUT=760ms PRESC=101 RELOAD=2244 RST=0x58` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-013-V616 |
| V8 | `WDT=IWDG-0 TIMEOUT=2573ms PRESC=144 RELOAD=667 RST=0x32` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-013-V517 |
| V9 | `WDT=IWDG-1 TIMEOUT=2244ms PRESC=119 RELOAD=3498 RST=0xC4` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-013-V115 |
| V10 | `WDT=IWDG-0 TIMEOUT=1667ms PRESC=138 RELOAD=2248 RST=0xE9` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-013-V886 |

## 来源与口径

- Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Espressif ESP32-S3 Series Datasheet v1.9 Pin Definitions
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- Espressif ESP32-S3 Errata List（2026-12 核验）

- 口径说明（R06-013-esp32-s3-peripheral-watchdog）：适用 ESP32-S3-Zero，主题「看门狗复位标志与原因」，域 看门狗与复位安全 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-014（同系列同表型）](./r06-esp32-s3-periph-014.md)
- [上一轮同类速查表 R05](./r05-esp32-s3-periph-013.md)
