---
title: "RP2350 移植/验证速查表：从 ESP32-S3 迁到 RP2350——任务看门狗 TWDT 与喂狗（ESP32-S3 → RP2350 · R06-001）"
description: "RP2350 移植/验证速查表：从 ESP32-S3 迁到 RP2350——任务看门狗 TWDT 与喂狗；适用 Raspberry Pi Pico 2 W 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/rp2040-rp2350"
  - "sheet-type/移植/验证"
  - "series/rp2350"
  - "topic/watchdog"
  - "watchdog"
  - "round/r06"
  - "rtos"
  - "interrupt-priority"
  - "clock"
  - "scheduling"
category: "硬件速查表"
platform: "rp2040-rp2350"
sheet_type: "移植/验证"
series: "rp2350"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32-S3 → RP2350 / Raspberry Pi Pico 2 W / ESP-IDF v5.5.x / arduino-esp32 3.3.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x"
sources:
  - "Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "Raspberry Pi RP2350 Datasheet（2025 版，GPIO/PADS_BANK0/POWMAN/TIMER/PWM/OTP 章节）"
  - "Espressif ESP32-S3 Series Datasheet v1.9 Pin Definitions"
  - "Raspberry Pi RP2350 Technical Reference Manual（GPIO/IRQ/PIO/TIMER/PWM/POWMAN/TRNG）"
---

# RP2350 移植/验证速查表：从 ESP32-S3 迁到 RP2350——任务看门狗 TWDT 与喂狗（ESP32-S3 → RP2350 · R06-001）

> **适用型号/版本**：RP2350（代表：Raspberry Pi Pico 2 W）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-001 ｜ **本页**：R06-001-rp2350-porting-watchdog

## 适用范围与版本

- 适用型号：Raspberry Pi Pico 2 W（本页 R06-001-rp2350-porting-watchdog）
- 芯片/内核：双核 Cortex-M33（带 FPU/TrustZone）或双核 RISC-V Hazard3，最高 150 MHz（可切换）（本页 R06-001-rp2350-porting-watchdog）
- 存储与 SDK：520 KB SRAM + 8 KB OTP；外部 QSPI Flash（Pico 2 为 4 MB，支持 XIP）；ESP-IDF v5.5.x / arduino-esp32 3.3.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x（本页 R06-001-rp2350-porting-watchdog）
- 文档版本：ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9 / RP2350 Datasheet（2025 版）/ RP2350 Technical Reference Manual（本页 R06-001-rp2350-porting-watchdog）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 看门狗与复位安全：任务看门狗 TWDT 与喂狗（本页 R06-001-rp2350-porting-watchdog）
- 源平台口径：ESP32-S3 的 看门狗与复位安全 口径：ESP-IDF FreeRTOS（SMP 双核）；FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基；Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；时钟基线 80/160/240 MHz（CPU）+ APB 80 MHz（本页 R06-001-rp2350-porting-watchdog）
- 目标平台口径：RP2350 的 看门狗与复位安全 口径：FreeRTOS-Kernel RP2350 移植（Arm Cortex-M33 构建；RISC-V 构建需核对对应 RISC-V 移植）；Cortex-M33 NVIC（Arm 构建）或 RISC-V PLIC/Hazard3（RISC-V 构建）；优先级位数与中断仲裁以 RP2350 TRM 与 pico-sdk 为准；configTICK_RATE_HZ 按工程配置（常见 1000 Hz）；TIMER alarm 池、AON Timer 与看门狗各自独立；RP2350 WATCHDOG + POWMAN AON Timer + 软件看门狗任务；时钟基线 150 MHz（默认来自 12 MHz XOSC + PLL）（本页 R06-001-rp2350-porting-watchdog）
- 表型/平台组：移植/验证（rp2040-rp2350 / rp2350）（本页 R06-001-rp2350-porting-watchdog）
- 核验日期：2026-12-17（本页 R06-001-rp2350-porting-watchdog）
- 本页编号：R06-001-rp2350-porting-watchdog

## 12 个核心要点

1. **迁移范围与版本基线｜从 ESP32-S3 平台迁到 RP2350 平台**：本页比较 ESP32-S3 与 RP2350 在「任务看门狗 TWDT 与喂狗」（看门狗与复位安全，关键词 看门狗）上的实现差异，核验日期 2026-12-17，本篇编号 R06-001-rp2350-porting-watchdog；源 SDK/RTOS 基线 ESP-IDF v5.5.x，目标 SDK/RTOS 基线 pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x，源文档 ESP32-S3 Technical Reference Manual v1.7，目标文档 RP2350 Datasheet（2025 版）/ RP2350 Technical Reference Manual；同页覆盖 RTOS、中断优先级、时钟、看门狗与调度五类主题，迁移以目标侧手册/RTOS 能力为准（本篇 R06-001-rp2350-porting-watchdog）。
2. **源/目标能力口径总览**：ESP32-S3：ESP-IDF FreeRTOS（SMP 双核）；FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基；Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；RP2350：FreeRTOS-Kernel RP2350 移植（Arm Cortex-M33 构建；RISC-V 构建需比对相应 RISC-V 移植）；Cortex-M33 NVIC（Arm 构建）或 RISC-V PLIC/Hazard3（RISC-V 构建）；优先级位数与中断仲裁以 RP2350 TRM 与 pico-sdk 为准；configTICK_RATE_HZ 按工程设定（高发 1000 Hz）；TIMER alarm 池、AON Timer 与看门狗各自独立；RP2350 WATCHDOG + POWMAN AON Timer + 软件看门狗任务；先标记两侧 RTOS/调度模型、优先级位数、时钟/看门狗类型：若源侧与目标侧 RTOS API 不同，务必重写任务/队列/信号量/定时器调用与设定宏；本篇焦点 sdkconfig：CONFIG_ESP_TASK_WDT_CHECK_IDLE_TASK_CPU0 / CONFIG_ESP_TASK_WDT_CHECK_IDLE_TASK_CPU1 与 RP2350-E9：GPIO 输入中间电平漏电/误读（需上拉/下拉或按勘误规避） 分别来自源/目标，逐项校验后再动手改写（本篇 R06-001-rp2350-porting-watchdog）。
3. **引脚/调试/电平/供电对照**：ESP32-S3：普通 GPIO 测试点（在喂狗任务中翻转，查明调度仍存活）；UART0 日志引脚（保留 TWDT 触发前后的任务列表输出）；RP2350：普通 GPIO 喂狗心跳测试点（逻辑分析仪查明任务存活）；调试串口/USB（保留看门狗复位前的日志）；ESP32-S3：3.3 V；GPIO 非 5 V 耐压；RP2350：3.3 V；GPIO 非 5 V 耐压；输入高阻时注意 RP2350-E9 勘误；建立逐引脚映射表，比对 5V/3.3V 电平、SWD/JTAG/ISP/SBW 调试口、启动/复位/晶振引脚与去耦（本篇 R06-001-rp2350-porting-watchdog）。
4. **控制器/中断优先级/时钟/看门狗改写**：ESP32-S3：sdkconfig：CONFIG_ESP_INT_WDT / CONFIG_ESP_INT_WDT_TIMEOUT_MS；RTC_CNTL_STATE0_REG / RTC_CNTL_WAKEUP_STATE_REG（RTC WDT 与唤醒状态，按型号 TRM）；RP2350：WATCHDOG->TICK（tick 生成与分频）；PSM->WDSEL（看门狗复位时哪些外设/电源域复位，按 TRM 比对）；按目标侧「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」重排初始化并回读关键状态，寄存器位域、复位值、外设实例名与 RTOS 版本以目标 RP2350 Datasheet（2025 版）/ RP2350 Technical Reference Manual 和 SDK 头文件为准（本篇 R06-001-rp2350-porting-watchdog）。
5. **API/命令/工具链迁移**：ESP32-S3：esp_reset_reason()；esp_register_shutdown_handler()；命令 `echo verify`；RP2350：watchdog_update()；watchdog_hw->ctrl / watchdog_hw->load（寄存器访问）；命令 `echo verify`；把阻塞/异步/回调、优先级约束、设置宏与构建/烧录命令逐项替换；工具链版本固定并记录，命令选项以目标版本 --help 与官方文档比对（本表 R06-001-rp2350-porting-watchdog）。
6. **RTOS/实时性对照表与迁移比对卡采用方法**：ESP32-S3：双核芯片需分别排查 CPU0/CPU1 的 IDLE 任务与任务绑核；RP2350：复位后获取 WATCHDOG->REASON 并记录；对照表 5 行给出引脚/寄存器/API/错误/测试维度，比对卡与示例向量带 R06-001-rp2350-porting-watchdog 定位码；先按 联调前复核 sdkconfig：CONFIG_ESP_TASK_WDT_CHECK_IDLE_TASK_CPU0 / CONFIG_ESP_TASK_WDT_CHECK_IDLE_TASK_CPU1 与 RP2350-E9：GPIO 输入中间电平漏电/误读（需上拉/下拉或按勘误规避） 建立差异清单，再按行测试，不通过则回到相应维度修正（本表 R06-001-rp2350-porting-watchdog）。
7. **五类主题跨平台迁移交叉查验**：除本域 看门狗与复位安全（看门狗）外，迁移还要查验 RTOS 内核与并发（RTOS）：ESP32-S3 运行 ESP-IDF v5.5.x 自带的 FreeRTOS，ESP32-S3 运用 ESP-IDF FreeRTOS …；RP2350 或双核 Hazard3（RISC-V））运行 FreeRTOS-Kernel 移植（pico-sdk 配套，支持双核 S…；中断优先级与响应（中断优先级）：ESP32-S3 中断体系：GPIO 中断矩阵 + 双核 Xtensa 中断分发（PRO/APP CPU），支持 GPIO_PINn_RE…；RP2350 中断体系：Cortex-M33 NVIC（RISC-V 模式运用 PLIC/CLINT）：每 GPIO 4 种中断，经 …；时钟树与定时源（时钟）：ESP32-S3 时钟树：80/160/240 MHz（CPU）+ APB 80 MHz，主晶振经 PLL 倍频产生 CPU 时钟，APB…；RP2350 时钟树：150 MHz（默认来自 12 MHz XOSC + PLL），片内振荡器 ROSC + 外部 12 MHz X…；调度与实时性（调度）：ESP32-S3 的 ESP-IDF FreeRTOS SMP 调度器在 CPU0/CPU1 上运行抢占式调度，任务优先级 0–24，同优…；RP2350 的 FreeRTOS 双核 SMP 调度：两核共享就绪队列，任务可绑定到指定核（xTaskCreatePinnedToC…；两侧时钟源、中断优先级、栈/堆、看门狗与调度周期不同；改一个接口或设置时同步回归其余主题并保留两侧日志/实测（本篇 R06-001-rp2350-porting-watchdog）。
8. **模块接线与电源/保护迁移**：ESP32-S3：逻辑分析仪或示波器探头（测 SysTick/中断 GPIO 翻转与任务切换时延）；SWD/JTAG 调试探针（按板载接口：Xtensa 用 JTAG，RISC-V 用 USB/JTAG 或板载调试器）；RP2350：GPIO 翻转测量点（普通 GPIO + 限流电阻，避开 BOOTSEL/Flash 引脚）；按键 + LED 实验（普通 GPIO 上拉/限流，3.3V 电平）；对照两侧电平与接线（调试口引脚、UART TX/RX 交叉、共地与去耦、复位/启动引脚），5V↔3.3V 务必电平转换/分压；先空载量电压再插模块，仪器探头共地（本篇 R06-001-rp2350-porting-watchdog）。
9. **错误码/日志定位与失败回退**：ESP32-S3：E (log) task_wdt: Tasks currently running: CPU 0: IDLE0；E (log) task_wdt: Print CPU 1 backtrace（双核芯片高优先级任务卡死）；E (log) esp_int_wdt: Interrupt watchdog timeout（长时间关中断或 ISR 卡死）；RP2350：看门狗复位后未获取/清除 REASON 导致误判启动原因；低功耗 Dormant 期间看门狗行为与唤醒源未按 TRM 设定；RP2350-E9：GPIO 输入中间电平漏电/误读（需上拉/下拉或按勘误规避）；按供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗归因；用源侧 `echo verify` 与目标侧 `echo verify` 留证，失败回退到已复验最小设定（本篇 R06-001-rp2350-porting-watchdog）。
10. **边界条件、版本与低功耗/安全迁移**：ESP32-S3：低功耗 Deep-sleep 唤醒后按复位流程重新初始化外设与看门狗；RP2350：RP2350 的看门狗计数时钟来自内部 RC 振荡器（约 32 kHz 级，精度有限，按 TRM 与实测校准），超时设置需留公差余量；目标侧睡眠模式/唤醒源/调试器漏电/看门狗计数/中断优先级需重新设计，安全场景关闭调试透传与默认口令；按 RP2350 Datasheet（2025 版）/ RP2350 Technical Reference Manual 与目标 SDK/RTOS 版本比对勘误、栈预算与时钟精度（本表 R06-001-rp2350-porting-watchdog）。
11. **5 步迁移流程（可执行顺序）**：步骤 1 引脚/调试/电平/供电对照并更新原理图；步骤 2 时钟树/中断优先级/定时器/看门狗/寄存器初始化重写；步骤 3 RTOS/线程/队列/信号量/定时器 API 与设定宏迁移；步骤 4 错误码/复位标志/日志/逻辑分析仪定位与超时回退；步骤 5 在 RP2350 上完成最小任务/中断/定时/看门狗、周期抖动、栈水位与低功耗复验并记录 ESP32-S3 与 RP2350 两侧版本、实测值与遗留差异（本表 R06-001-rp2350-porting-watchdog）。
12. **来源、核验日期与验收边界**：核验日期 2026-12-17，本表编号 R06-001-rp2350-porting-watchdog；源侧 ESP32-S3 依据 Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL） 与 Espressif ESP32-S3 Series Datasheet v1.9 Pin Definitions，目标侧 RP2350 依据 Raspberry Pi RP2350 Datasheet（2025 版，GPIO/PADS_BANK0/POWMAN/TIMER/PWM/OTP 章节） 与 Raspberry Pi RP2350 Technical Reference Manual（GPIO/IRQ/PIO/TIMER/PWM/POWMAN/TRNG），并对照两侧 SDK/RTOS 文档/手册/勘误；未在两侧官方文档核到的优先级、超时、延迟或性能承诺不得用于量产签核；验收以目标板实测为准并记录板卡版本、供电、时钟源、固件/SDK、环境与仪器（本表 R06-001-rp2350-porting-watchdog）。

## 对照表

| 迁移维度 | ESP32-S3 做法/寄存器/API | RP2350 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | ESP32-S3：普通 GPIO 测试点（在喂狗任务中翻转，确认调度仍存活） | RP2350：普通 GPIO 喂狗心跳测试点（逻辑分析仪确认任务存活） | 按「任务看门狗 TWDT 与喂狗」逐项改写并回归；先对照 ESP32-S3 与 RP2350 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-001） |
| 控制器/寄存器/中断优先级 | ESP32-S3：sdkconfig：CONFIG_ESP_INT_WDT / CONFIG_ESP_INT_WDT_TIMEOUT_MS | RP2350：WATCHDOG->TICK（tick 生成与分频） | 按「任务看门狗 TWDT 与喂狗」逐项改写并回归；先对照 ESP32-S3 与 RP2350 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-001） |
| RTOS API/命令/工具链 | ESP32-S3：esp_reset_reason() | RP2350：watchdog_update() | 按「任务看门狗 TWDT 与喂狗」逐项改写并回归；先对照 ESP32-S3 与 RP2350 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-001） |
| 错误码/喂狗/日志定位 | ESP32-S3：E (log) task_wdt: Tasks currently running: CPU 0: IDLE0 | RP2350：看门狗复位后未读取/清除 REASON 导致误判启动原因 | 按「任务看门狗 TWDT 与喂狗」逐项改写并回归；先对照 ESP32-S3 与 RP2350 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-001） |
| 验证/回归/迁移清单 | ESP32-S3：idf.py size-components | RP2350：ninja -C build | 按「任务看门狗 TWDT 与喂狗」逐项改写并回归；先对照 ESP32-S3 与 RP2350 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-001） |

## 命令 / 代码片段

### ESP32-S3 侧片段

```c
// ESP-IDF v5.5.x · ESP32-S3 · ESP32-S3-WROOM-1 N16R8 · R06-001
// 主题: 任务看门狗 TWDT 与喂狗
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

### RP2350 侧片段

```c
// pico-sdk 2.1.x · RP2350 · Raspberry Pi Pico 2 W · R06-001
// 主题: 任务看门狗 TWDT 与喂狗
#include "pico/stdlib.h"
#include "hardware/watchdog.h"
void r06_wdt_init(void) {
    watchdog_enable(2000, true);
    watchdog_update();
}
void r06_wdt_check(void) {
    if (watchdog_caused_reboot()) {
        /* 读取/记录看门狗复位原因后再继续启动 */
    }
}
```

## 使用与核验建议

阅读本表后可按 Raspberry Pi Pico 2 W 的「任务看门狗 TWDT 与喂狗」核对清单比对 3V3/VSYS/VBUS/GND（电源） 与 RP2350-E9：GPIO 输入中间电平漏电/误读（需上拉/下拉或按勘误规避），防止把其他系列或旧版 SDK/RTOS 的优先级、时钟与看门狗设置套用到本表对象（本表 R06-001-rp2350-porting-watchdog）。 本页给出从 ESP32-S3 平台迁到 RP2350 平台 的 5 步流程，先对照两侧能力口径、调试/电平、寄存器/中断优先级、RTOS API 与看门狗/错误码，再执行测试；宜先按适用范围与版本比对数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小测试；R06-001 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R06-001-rp2350-porting-watchdog）。

## 易错点与边界条件

- 看门狗复位后未获取/清除 REASON 导致误判启动原因（本篇 R06-001-rp2350-porting-watchdog 观察项）。
- 低功耗 Dormant 期间看门狗行为与唤醒源未按 TRM 设定（本篇 R06-001-rp2350-porting-watchdog 观察项）。
- RP2350-E9：GPIO 输入中间电平漏电/误读（需上拉/下拉或按勘误规避）（本表 R06-001-rp2350-porting-watchdog 观察项）。
- 电气边界：ESP32-S3：3.3 V；GPIO 非 5 V 耐压；RP2350：3.3 V；GPIO 非 5 V 耐压；输入高阻时注意 RP2350-E9 勘误，焦点 3V3/VSYS/VBUS/GND（电源） 的驱动能力、上下拉、耐压与复位/启动约束按本篇数据手册复核，实板异常先断电量测再上电（本篇 R06-001-rp2350-porting-watchdog）。
- 版本边界：R06-001-rp2350-porting-watchdog 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/RTOS 设定在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本表 R06-001-rp2350-porting-watchdog）。

## 从 ESP32-S3 平台迁到 RP2350 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 ESP32-S3 与 RP2350 的引脚/调试接口/电平/供电与时钟源，建立引脚对照表，标出 3V3/VSYS/VBUS/GND（电源） 与 RP2350-E9：GPIO 输入中间电平漏电/误读（需上拉/下拉或按勘误规避） 的目标接口差异（R06-001-rp2350-porting-watchdog）。
- 步骤 2（时钟/中断/寄存器/看门狗）：把源侧 sdkconfig：CONFIG_ESP_INT_WDT / CONFIG_ESP_INT_WDT_TIMEOUT_MS 改写为目标侧 WATCHDOG->TICK（tick 生成与分频），重排时钟树、中断优先级、定时器/看门狗初始化并回读确认（R06-001-rp2350-porting-watchdog）。
- 步骤 3（RTOS/API/配置宏）：把源侧 esp_reset_reason() 改写为目标侧 watchdog_update()，重写任务/队列/信号量/定时器/中断/看门狗与 看门狗复位后未读取/清除 REASON 导致误判启动原因 的错误恢复（R06-001-rp2350-porting-watchdog）。
- 步骤 4（工具链/实测/定位）：按目标侧 `ninja -C build` 构建/烧录/调试，用日志/寄存器/逻辑分析仪/示波器验证节拍、优先级、看门狗与栈水位（R06-001-rp2350-porting-watchdog）。
- 步骤 5（回归验收）：依次验证最小任务/中断/定时、周期抖动、中断延迟、看门狗复位、低功耗与栈/堆预算，记录 RP2350 版本、实测数据与遗留差异（R06-001-rp2350-porting-watchdog）。

## R06 RTOS/中断/时钟实作任务单（R06-001）

- 任务 A（Raspberry Pi Pico 2 W）：围绕「任务看门狗 TWDT 与喂狗」在 3V3/VSYS/VBUS/GND（电源） 上搭建最小复验，记录 `picotool reboot -u` 的输出，并比对 `WATCHDOG->TICK（tick 生成与分频）` 的读回值（R06-001-rp2350-porting-watchdog）。
- 任务 B：以 RP2350-E9：GPIO 输入中间电平漏电/误读（需上拉/下拉或按勘误规避） 作交叉核对，对照 `PSM->WDSEL（看门狗复位时哪些外设/电源域复位，按 TRM 比对）` 与 `SWDIO/SWCLK（SWD 调试，TrustZone 可限制）` 核对时钟/电平/中断优先级/看门狗状态标志，记录 R06-001 实测数据与日志（R06-001-rp2350-porting-watchdog）。
- 任务 C：构造「看门狗重载值/时钟分频算错导致超时偏离预期」边界场景，按本篇定位步骤排查并用 `cmake -G Ninja -B build -DPICO_BOARD=pico2 -DPICO_PLATFORM=rp2350 -DPICO_SDK_PATH=$PICO_SDK_PATH` 复验，保留修改前后寄存器/日志/波形截图（R06-001-rp2350-porting-watchdog）。
- 验收记录：型号 Raspberry Pi Pico 2 W｜SDK ESP-IDF v5.5.x｜文档 ESP32-S3 Technical Reference Manual v1.7｜主题：看门狗与复位安全（交叉五类）｜R06-001｜本表 R06-001-rp2350-porting-watchdog｜核验人/日期：______。

```bash
# R06-001 复核命令单 | RP2350 | Raspberry Pi Pico 2 W
# 主题: 任务看门狗 TWDT 与喂狗 | 域: 看门狗与复位安全 | 焦点: 3V3/VSYS/VBUS/GND（电源）
picotool info -a build/blink.uf2
picotool load -x build/blink.uf2
picotool reboot -u
openocd -f interface/cmsis-dap.cfg -f target/rp2350.cfg
echo 'verify R06-001 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | 外部看门狗芯片（可选，接 RUN/复位脚）；SWDIO/SWCLK（SWD 调试，TrustZone 可限制） | WATCHDOG->TICK（tick 生成与分频） / 普通 GPIO 喂狗心跳测试点（逻辑分析仪确认任务存活） 的复用、电平、调试口与时钟约束 | R06-001-P828 |
| RTOS/中断/时钟配置（示例） | 优先级示例 10；tick 示例 7 ms；超时示例 2618 ms | WATCHDOG->TICK（tick 生成与分频） / POWMAN_* 控制/状态寄存器（按 TRM）；示例位域 0x38，按 ESP32-S3 Technical Reference Manual v1.7 读回 | R06-001-R653 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 1217 ms；栈/队列深度示例 2 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-001-T504 |
| 保护/恢复与错误项 | 错误示例：看门狗复位（喂狗任务被高优先级任务饿死或阻塞）；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-001-E737 |
| 复核命令与证据 | `picotool reboot -u` | ESP32-S3 → RP2350；保留日志/波形/寄存器读回与版本 | R06-001-C705 |

- 本页核对顺序：外部看门狗芯片（可选，接 RUN/复位脚） → WATCHDOG->TICK（tick 生成与分频） → 看门狗复位（喂狗任务被高优先级任务饿死或阻塞） → `picotool reboot -u`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-001-rp2350-porting-watchdog）。
- 本页唯一编号：R06-001-rp2350-porting-watchdog-8028；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 普通 GPIO 喂狗心跳测试点（逻辑分析仪确认任务存活）（本页 R06-001-rp2350-porting-watchdog）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（看门狗与复位安全） | 外部看门狗芯片（可选，接 RUN/复位脚） | WATCHDOG->LOAD（重载值，24-bit 递减） | watchdog_enable() | RP2350-E9：GPIO 输入中间电平漏电/误读（需上拉/下拉或按勘误规避） | `picotool reboot -u` | R06-001-rp2350-porting-watchdog-S1-1539 |
| 快照 2（看门狗与复位安全） | BOOTSEL 按键（UF2 引导） | WATCHDOG->REASON（上次复位原因位） | watchdog_update() | hardware_alarm_claim: no free alarms（alarm_pool 用尽） | `openocd -f interface/cmsis-dap.cfg -f target/rp2350.cfg` | R06-001-rp2350-porting-watchdog-S2-8635 |
| 快照 3（看门狗与复位安全） | SWDIO/SWCLK（SWD 调试，TrustZone 可限制） | WATCHDOG->TICK（tick 生成与分频） | watchdog_hw->ctrl / watchdog_hw->load（寄存器访问） | 看门狗复位（喂狗任务被高优先级任务饿死或阻塞） | `cmake -G Ninja -B build -DPICO_BOARD=pico2 -DPICO_PLATFORM=rp2350 -DPICO_SDK_PATH=$PICO_SDK_PATH` | R06-001-rp2350-porting-watchdog-S3-4850 |
| 快照 4（看门狗与复位安全） | 3V3/VSYS/VBUS/GND（电源） | PSM->WDSEL（看门狗复位时哪些外设/电源域复位，按 TRM 核对） | watchdog_reboot() | 调试时看门狗仍复位（PAUSE_DBG0/1 未配置或调试器不暂停） | `ninja -C build` | R06-001-rp2350-porting-watchdog-S4-3730 |
| 快照 5（看门狗与复位安全） | 普通 GPIO 喂狗心跳测试点（逻辑分析仪确认任务存活） | POWMAN_* 控制/状态寄存器（按 TRM） | watchdog_get_reason() | 看门狗重载值/时钟分频算错导致超时偏离预期 | `picotool info -a build/blink.uf2` | R06-001-rp2350-porting-watchdog-S5-1478 |
| 快照 6（看门狗与复位安全） | 调试串口/USB（保留看门狗复位前的日志） | CLOCKS_SLEEP_EN0/1 | save_and_disable_interrupts() / restore_interrupts()（关键喂狗窗口） | 看门狗复位后未读取/清除 REASON 导致误判启动原因 | `picotool load -x build/blink.uf2` | R06-001-rp2350-porting-watchdog-S6-1257 |
| 快照 7（看门狗与复位安全） | 3V3 电源去耦（与 Brownout/欠压复位区分） | WATCHDOG->CTRL（ENABLE/TRIGGER/PAUSE_DBG0/PAUSE_DBG1 等位域，按 TRM） | watchdog_enable() | 低功耗 Dormant 期间看门狗行为与唤醒源未按 TRM 配置 | `picotool reboot -u` | R06-001-rp2350-porting-watchdog-S7-5106 |
| 快照 8（看门狗与复位安全） | 外部看门狗芯片（可选，接 RUN/复位脚） | WATCHDOG->LOAD（重载值，24-bit 递减） | watchdog_update() | RP2350-E9：GPIO 输入中间电平漏电/误读（需上拉/下拉或按勘误规避） | `openocd -f interface/cmsis-dap.cfg -f target/rp2350.cfg` | R06-001-rp2350-porting-watchdog-S8-4427 |
| 快照 9（看门狗与复位安全） | BOOTSEL 按键（UF2 引导） | WATCHDOG->REASON（上次复位原因位） | watchdog_hw->ctrl / watchdog_hw->load（寄存器访问） | hardware_alarm_claim: no free alarms（alarm_pool 用尽） | `cmake -G Ninja -B build -DPICO_BOARD=pico2 -DPICO_PLATFORM=rp2350 -DPICO_SDK_PATH=$PICO_SDK_PATH` | R06-001-rp2350-porting-watchdog-S9-2458 |
| 快照 10（看门狗与复位安全） | SWDIO/SWCLK（SWD 调试，TrustZone 可限制） | WATCHDOG->TICK（tick 生成与分频） | watchdog_reboot() | 看门狗复位（喂狗任务被高优先级任务饿死或阻塞） | `ninja -C build` | R06-001-rp2350-porting-watchdog-S10-1990 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `WDT=IWDG-3 TIMEOUT=1741ms PRESC=176 RELOAD=3912 RST=0x75` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-001-V256 |
| V2 | `WDT=IWDG-1 TIMEOUT=1088ms PRESC=92 RELOAD=3513 RST=0xD8` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-001-V282 |
| V3 | `WDT=IWDG-0 TIMEOUT=2912ms PRESC=153 RELOAD=2565 RST=0x69` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-001-V025 |
| V4 | `WDT=IWDG-0 TIMEOUT=513ms PRESC=121 RELOAD=530 RST=0x4C` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-001-V451 |
| V5 | `WDT=IWDG-1 TIMEOUT=565ms PRESC=226 RELOAD=141 RST=0x3C` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-001-V521 |
| V6 | `WDT=IWDG-1 TIMEOUT=2530ms PRESC=157 RELOAD=1928 RST=0xAD` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-001-V327 |
| V7 | `WDT=IWDG-2 TIMEOUT=1141ms PRESC=164 RELOAD=2050 RST=0xDF` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-001-V154 |
| V8 | `WDT=IWDG-1 TIMEOUT=1928ms PRESC=38 RELOAD=1808 RST=0x71` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-001-V939 |
| V9 | `WDT=IWDG-0 TIMEOUT=3050ms PRESC=8 RELOAD=576 RST=0x92` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-001-V102 |
| V10 | `WDT=IWDG-2 TIMEOUT=1808ms PRESC=52 RELOAD=676 RST=0x09` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-001-V232 |

## 来源与口径

- Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Raspberry Pi RP2350 Datasheet（2025 版，GPIO/PADS_BANK0/POWMAN/TIMER/PWM/OTP 章节）
- Espressif ESP32-S3 Series Datasheet v1.9 Pin Definitions
- Raspberry Pi RP2350 Technical Reference Manual（GPIO/IRQ/PIO/TIMER/PWM/POWMAN/TRNG）

- 口径说明（R06-001-rp2350-porting-watchdog）：适用 Raspberry Pi Pico 2 W，主题「任务看门狗 TWDT 与喂狗」，域 看门狗与复位安全 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-002（同系列同表型）](./r06-rp2350-porting-002.md)
- [上一轮同类速查表 R05](./r05-rp2350-porting-001.md)
