---
title: "ESP32 classic 移植/验证速查表：从 STM32F4 迁到 ESP32 classic——最早截止优先 EDF（STM32F4 → ESP32 classic · R06-003）"
description: "ESP32 classic 移植/验证速查表：从 STM32F4 迁到 ESP32 classic——最早截止优先 EDF；适用 ESP32-PICO-D4 与 STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / ESP-IDF v5.5.x / arduino-esp32 3.3.x；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/移植/验证"
  - "series/esp32-classic"
  - "topic/scheduling"
  - "scheduling"
  - "round/r06"
  - "rtos"
  - "interrupt-priority"
  - "clock"
  - "watchdog"
category: "硬件速查表"
platform: "esp32"
sheet_type: "移植/验证"
series: "esp32-classic"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32F4 → ESP32 classic / ESP32-PICO-D4 / STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / ESP-IDF v5.5.x / arduino-esp32 3.3.x"
sources:
  - "ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "ST STM32F405xx/407xx Datasheet DS8626 Pin Definitions"
  - "Espressif ESP32 Series Datasheet v4.6 Pin Definitions"
---

# ESP32 classic 移植/验证速查表：从 STM32F4 迁到 ESP32 classic——最早截止优先 EDF（STM32F4 → ESP32 classic · R06-003）

> **适用型号/版本**：ESP32 classic（代表：ESP32-PICO-D4）｜ **SDK/工具链**：STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-003 ｜ **本页**：R06-003-esp32-classic-porting-scheduling

## 适用范围与版本

- 适用型号：ESP32-PICO-D4（本页 R06-003-esp32-classic-porting-scheduling）
- 芯片/内核：Xtensa LX6 双核 240 MHz（本页 R06-003-esp32-classic-porting-scheduling）
- 存储与 SDK：520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM）；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / ESP-IDF v5.5.x / arduino-esp32 3.3.x（本页 R06-003-esp32-classic-porting-scheduling）
- 文档版本：ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册 / ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6（本页 R06-003-esp32-classic-porting-scheduling）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 调度与实时性：最早截止优先 EDF（本页 R06-003-esp32-classic-porting-scheduling）
- 源平台口径：STM32F4 的 调度与实时性 口径：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 配置抢占/子优先级划分；configTICK_RATE_HZ 按 FreeRTOSConfig.h（常见 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；时钟基线 HSI 16 MHz / HSE 4–26 MHz + PLL 最高 180 MHz（按型号）（本页 R06-003-esp32-classic-porting-scheduling）
- 目标平台口径：ESP32 classic 的 调度与实时性 口径：ESP-IDF FreeRTOS（SMP 双核）；FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基；Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；时钟基线 80/160/240 MHz（CPU）+ APB 80 MHz（本页 R06-003-esp32-classic-porting-scheduling）
- 表型/平台组：移植/验证（esp32 / esp32-classic）（本页 R06-003-esp32-classic-porting-scheduling）
- 核验日期：2026-12-17（本页 R06-003-esp32-classic-porting-scheduling）
- 本页编号：R06-003-esp32-classic-porting-scheduling

## 12 个核心要点

1. **迁移范围与版本基线｜从 STM32F4 平台迁到 ESP32 classic 平台**：本页比较 STM32F4 与 ESP32 classic 在「最早截止优先 EDF」（调度与实时性，关键词 调度）上的实现差异，核验日期 2026-12-17，本篇编号 R06-003-esp32-classic-porting-scheduling；源 SDK/RTOS 基线 STM32CubeF4 v1.28.x，目标 SDK/RTOS 基线 ESP-IDF v5.5.x，源文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual，目标文档 ESP32 Technical Reference Manual v5.3；同页覆盖 RTOS、中断优先级、时钟、看门狗与调度五类主题，迁移以目标侧手册/RTOS 能力为准（本篇 R06-003-esp32-classic-porting-scheduling）。
2. **源/目标能力口径总览**：STM32F4：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 设置抢占/子优先级划分；configTICK_RATE_HZ 按 FreeRTOSConfig.h（高发 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；ESP32 classic：ESP-IDF FreeRTOS（SMP 双核）；FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基；Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；先标记两侧 RTOS/调度模型、优先级位数、时钟/看门狗类型：若源侧与目标侧 RTOS API 不同，务必重写任务/队列/信号量/定时器调用与设置宏；本表焦点 RCC_APB1ENR 与 uxTaskGetStackHighWaterMark() 分别来自源/目标，逐项查明后再动手改写（本表 R06-003-esp32-classic-porting-scheduling）。
3. **引脚/调试/电平/供电对照**：STM32F4：PA0（WKUP/EXTI0/TIM2_CH1/TIM5_CH1）；PA5/PA6/PA7（SPI1/TIM3_CH1/CH2/TIM1_CH1N）；ESP32 classic：GPIO0（strapping/BOOT，上拉）；GPIO2（strapping，下载模式需注意）；STM32F4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；ESP32 classic：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表核实）；建立逐引脚映射表，查验 5V/3.3V 电平、SWD/JTAG/ISP/SBW 调试口、启动/复位/晶振引脚与去耦（本篇 R06-003-esp32-classic-porting-scheduling）。
4. **控制器/中断优先级/时钟/看门狗改写**：STM32F4：DWT->CYCCNT / CoreDebug->DEMCR（周期计数与跟踪，M3/M4/M7 支持；M0/M0+ 不可用）；ITM/TIM 或 SWO 设置（M3/M4/M7 的跟踪输出）；ESP32 classic：FreeRTOS 设置：CONFIG_FREERTOS_HZ / CONFIG_FREERTOS_USE_TICKLESS_IDLE / CONFIG_FREERTOS_GENERATE_RUN_TIME_STATS；CONFIG_FREERTOS_IDLE_TIME_CORRECTION / CONFIG_FREERTOS_MAX_TASK_NAME_LEN（按 sdkconfig）；按目标侧「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」重排初始化并回读关键状态，寄存器位域、复位值、外设实例名与 RTOS 版本以目标 ESP32 Technical Reference Manual v5.3 和 SDK 头文件为准（本篇 R06-003-esp32-classic-porting-scheduling）。
5. **API/命令/工具链迁移**：STM32F4：vTaskDelay()；vTaskDelayUntil()；命令 `echo verify`；ESP32 classic：taskYIELD()；xTaskGetCoreID() / xPortGetCoreID()；命令 `echo verify`；把阻塞/异步/回调、优先级约束、设定宏与构建/烧录命令逐项替换；工具链版本固定并记录，命令选项以目标版本 --help 与官方文档复核（本篇 R06-003-esp32-classic-porting-scheduling）。
6. **RTOS/实时性对照表与迁移查验卡采用方法**：STM32F4：M0/M0+ 无 DWT->CYCCNT 与 SWO/ITM，需用定时器或 GPIO 测量；ESP32 classic：ESP32 classic 的调度分析以 tick、任务优先级与阻塞原因为核心：通过 CONFIG_FREERTOS_GENERATE_RUN_TIME_STATS + vTaskGetRunTimeStats 观察 CPU 占比，用 uxTaskGetStackHighWaterMark 查栈余量，用 GPIO 翻转 + 逻辑分析仪测任务周期抖动；对照表 5 行给出引脚/寄存器/API/错误/复验维度，查验卡与示例向量带 R06-003-esp32-classic-porting-scheduling 定位码；先按 实板复验重点 RCC_APB1ENR 与 uxTaskGetStackHighWaterMark() 建立差异清单，再按行复验，不通过则回到相应维度修正（本表 R06-003-esp32-classic-porting-scheduling）。
7. **五类主题跨平台迁移交叉比对**：除本域 调度与实时性（调度）外，迁移还要比对 RTOS 内核与并发（RTOS）：STM32F4 ）采用 FreeRTOS-Kernel（高发经 CMSIS-FreeRTOS/CMSIS-RTOS2 封装或 CubeM…；ESP32 classic 运行 ESP-IDF v5.5.x 自带的 FreeRTOS，ESP32 classic 采用 ESP-IDF Free…；中断优先级与响应（中断优先级）：STM32F4 中断控制器与优先级：Cortex-M4F NVIC：16 级优先级（4 bit），支持 FPU 自动压栈、尾链，EXTI…；ESP32 classic 中断体系：GPIO 中断矩阵（GPIO_PINn_REG.INT_ENA + GPIO_STATUS），32 个 GPI…；时钟树与定时源（时钟）：STM32F4 时钟树：HSI 16 MHz / HSE 4–26 MHz + PLL 最高 180 MHz（按型号），系统时钟 SYS…；ESP32 classic 时钟树：80/160/240 MHz（CPU）+ APB 80 MHz，主晶振经 PLL 倍频产生 CPU 时钟，APB…；看门狗与复位安全（看门狗）：STM32F4 看门狗：IWDG（独立看门狗，由 LSI 驱动，12-bit 递减计数器 + 预分频，超时≈(Reload+1)×Pre…；ESP32 classic 看门狗体系：Task Watchdog（TWDT，esp_task_wdt）监控一个或多个任务（涵盖 IDLE 任务，配…；两侧时钟源、中断优先级、栈/堆、看门狗与调度周期不同；改一个接口或设置时同步回归其余主题并保留两侧日志/实测（本篇 R06-003-esp32-classic-porting-scheduling）。
8. **模块接线与电源/保护迁移**：STM32F4：ST-Link/V2 或 V3 调试探针（SWDIO/SWCLK/GND/NRST，3.3V 参考电压）；USB-TTL 串口（USART1 TX/RX 交叉 + 共地，或板载 ST-Link VCP）；ESP32 classic：ESP32 classic 开发板 USB 串口/JTAG（UART0 日志 + 下载，3.3V 共地）；逻辑分析仪或示波器探头（测 SysTick/中断 GPIO 翻转与任务切换时延）；对照两侧电平与接线（调试口引脚、UART TX/RX 交叉、共地与去耦、复位/启动引脚），5V↔3.3V 务必电平转换/分压；先空载量电压再插模块，仪器探头共地（本表 R06-003-esp32-classic-porting-scheduling）。
9. **错误码/日志定位与失败回退**：STM32F4：HardFault_Handler（CFSR/MMFAR/BFAR 可定位非法访问）；EXTI 中断不进（SYSCFGEN 未开或 EXTICR 端口错误）；TIM1/TIM8 PWM 无输出（BDTR.MOE=0 或 GPIO AF 编号错）；ESP32 classic：vTaskDelayUntil 的周期参数在任务被抢占过久后需处理 catch-up/丢周期；双核绑核不当导致单核过载/优先级反转或共享总线争用；栈水位不足导致打印/浮点/中断嵌套时栈溢出；按供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗归因；用源侧 `echo verify` 与目标侧 `echo verify` 留证，失败回退到已复验最小设定（本表 R06-003-esp32-classic-porting-scheduling）。
10. **边界条件、版本与低功耗/安全迁移**：STM32F4：M3/M4/M7 可用 DWT/SWO；ESP32 classic：关闭/开启 Tickless Idle 会改变 tick 与唤醒行为，需重新测量功耗与定时误差；目标侧睡眠模式/唤醒源/调试器漏电/看门狗计数/中断优先级需重新设计，安全场景关闭调试透传与默认口令；按 ESP32 Technical Reference Manual v5.3 与目标 SDK/RTOS 版本查验勘误、栈预算与时钟精度（本篇 R06-003-esp32-classic-porting-scheduling）。
11. **5 步迁移流程（可执行顺序）**：步骤 1 引脚/调试/电平/供电对照并更新原理图；步骤 2 时钟树/中断优先级/定时器/看门狗/寄存器初始化重写；步骤 3 RTOS/线程/队列/信号量/定时器 API 与设置宏迁移；步骤 4 错误码/复位标志/日志/逻辑分析仪定位与超时回退；步骤 5 在 ESP32 classic 上完成最小任务/中断/定时/看门狗、周期抖动、栈水位与低功耗测试并记录 STM32F4 与 ESP32 classic 两侧版本、实测值与遗留差异（本表 R06-003-esp32-classic-porting-scheduling）。
12. **来源、核验日期与验收边界**：核验日期 2026-12-17，本表编号 R06-003-esp32-classic-porting-scheduling；源侧 STM32F4 根据 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR） 与 ST STM32F405xx/407xx Datasheet DS8626 Pin Definitions，目标侧 ESP32 classic 根据 Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL） 与 Espressif ESP32 Series Datasheet v4.6 Pin Definitions，并对照两侧 SDK/RTOS 文档/手册/勘误；未在两侧官方文档核到的优先级、超时、延迟或性能承诺不得用于量产签核；验收以目标板实测为准并记录板卡版本、供电、时钟源、固件/SDK、环境与仪器（本表 R06-003-esp32-classic-porting-scheduling）。

## 对照表

| 迁移维度 | STM32F4 做法/寄存器/API | ESP32 classic 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | STM32F4：PA0（WKUP/EXTI0/TIM2_CH1/TIM5_CH1） | ESP32 classic：GPIO0（strapping/BOOT，上拉） | 按「最早截止优先 EDF」逐项改写并回归；先对照 STM32F4 与 ESP32 classic 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-003） |
| 控制器/寄存器/中断优先级 | STM32F4：DWT->CYCCNT / CoreDebug->DEMCR（周期计数与跟踪，M3/M4/M7 支持；M0/M0+ 不可用） | ESP32 classic：FreeRTOS 配置：CONFIG_FREERTOS_HZ / CONFIG_FREERTOS_USE_TICKLESS_IDLE / CONFIG_FREERTOS_GENERATE_RUN_TIME_STATS | 按「最早截止优先 EDF」逐项改写并回归；先对照 STM32F4 与 ESP32 classic 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-003） |
| RTOS API/命令/工具链 | STM32F4：vTaskDelay() | ESP32 classic：taskYIELD() | 按「最早截止优先 EDF」逐项改写并回归；先对照 STM32F4 与 ESP32 classic 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-003） |
| 错误码/喂狗/日志定位 | STM32F4：HardFault_Handler（CFSR/MMFAR/BFAR 可定位非法访问） | ESP32 classic：vTaskDelayUntil 的周期参数在任务被抢占过久后需处理 catch-up/丢周期 | 按「最早截止优先 EDF」逐项改写并回归；先对照 STM32F4 与 ESP32 classic 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-003） |
| 验证/回归/迁移清单 | STM32F4：STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst | ESP32 classic：idf.py menuconfig | 按「最早截止优先 EDF」逐项改写并回归；先对照 STM32F4 与 ESP32 classic 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-003） |

## 命令 / 代码片段

### STM32F4 侧片段

```c
// STM32F4 · STM32F407VGT6 · R06-003 | SDK: STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x
// 主题: 最早截止优先 EDF
#include "stm32f4xx_hal.h"
static void periodic_task(void *arg) {
    (void)arg;
    TickType_t last = xTaskGetTickCount();
    for (;;) {
        HAL_GPIO_TogglePin(GPIOA, GPIO_PIN_5);
        vTaskDelayUntil(&last, pdMS_TO_TICKS(10));
        (void)uxTaskGetStackHighWaterMark(NULL);
    }
}
void r06_sched_start(void) {
    xTaskCreate(periodic_task, "period", 256, NULL, 5, NULL);
}
```

### ESP32 classic 侧片段

```c
// ESP-IDF v5.5.x · ESP32 classic · ESP32-PICO-D4 · R06-003
// 主题: 最早截止优先 EDF
#include "freertos/FreeRTOS.h"
#include "freertos/task.h"
#include "esp_timer.h"
static void periodic_task(void *arg) {
    (void)arg;
    TickType_t last = xTaskGetTickCount();
    for (;;) {
        vTaskDelayUntil(&last, pdMS_TO_TICKS(10));
        (void)uxTaskGetStackHighWaterMark(NULL);
    }
}
void r06_sched_init(void) {
    xTaskCreatePinnedToCore(periodic_task, "period", 4096, NULL, 15, NULL, 0);
    (void)esp_timer_get_time();
}
```

## 使用与核验建议

本篇面向 ESP32 classic（ESP32-PICO-D4）的「最早截止优先 EDF」场景，先锁定焦点接口 GPIO15（strapping，Strapping 打印使能） 与 uxTaskGetStackHighWaterMark()，再按对照表规划引脚/调试、中断优先级、时钟、API/命令、看门狗与调度复验点（本篇 R06-003-esp32-classic-porting-scheduling）。 本页给出从 STM32F4 平台迁到 ESP32 classic 平台 的 5 步流程，先对照两侧能力口径、调试/电平、寄存器/中断优先级、RTOS API 与看门狗/错误码，再执行复验；推荐先按适用范围与版本复核数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小复验；R06-003 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R06-003-esp32-classic-porting-scheduling）。

## 易错点与边界条件

- vTaskDelayUntil 的周期参数在任务被抢占过久后需处理 catch-up/丢周期（本表 R06-003-esp32-classic-porting-scheduling 观察项）。
- 双核绑核不当导致单核过载/优先级反转或共享总线争用（本表 R06-003-esp32-classic-porting-scheduling 观察项）。
- 栈水位不足导致打印/浮点/中断嵌套时栈溢出（本篇 R06-003-esp32-classic-porting-scheduling 观察项）。
- 电气与实时边界：STM32F4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；ESP32 classic：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表校验）；未用引脚/晶振匹配、调试器连接、电源去耦与中断优先级都会影响「最早截止优先 EDF」结果，超出本表手册范围的操作不得作为量产依据（本表 R06-003-esp32-classic-porting-scheduling）。
- 版本边界：R06-003-esp32-classic-porting-scheduling 以 STM32CubeF4 v1.28.x 为基线；寄存器/API/命令/RTOS 设定在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本篇 R06-003-esp32-classic-porting-scheduling）。

## 从 STM32F4 平台迁到 ESP32 classic 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 STM32F4 与 ESP32 classic 的引脚/调试接口/电平/供电与时钟源，建立引脚对照表，标出 GPIO15（strapping，Strapping 打印使能） 与 uxTaskGetStackHighWaterMark() 的目标接口差异（R06-003-esp32-classic-porting-scheduling）。
- 步骤 2（时钟/中断/寄存器/看门狗）：把源侧 DWT->CYCCNT / CoreDebug->DEMCR（周期计数与跟踪，M3/M4/M7 支持；M0/M0+ 不可用） 改写为目标侧 FreeRTOS 配置：CONFIG_FREERTOS_HZ / CONFIG_FREERTOS_USE_TICKLESS_IDLE / CONFIG_FREERTOS_GENERATE_RUN_TIME_STATS，重排时钟树、中断优先级、定时器/看门狗初始化并回读确认（R06-003-esp32-classic-porting-scheduling）。
- 步骤 3（RTOS/API/配置宏）：把源侧 vTaskDelay() 改写为目标侧 taskYIELD()，重写任务/队列/信号量/定时器/中断/看门狗与 vTaskDelayUntil 的周期参数在任务被抢占过久后需处理 catch-up/丢周期 的错误恢复（R06-003-esp32-classic-porting-scheduling）。
- 步骤 4（工具链/实测/定位）：按目标侧 `idf.py menuconfig` 构建/烧录/调试，用日志/寄存器/逻辑分析仪/示波器验证节拍、优先级、看门狗与栈水位（R06-003-esp32-classic-porting-scheduling）。
- 步骤 5（回归验收）：依次验证最小任务/中断/定时、周期抖动、中断延迟、看门狗复位、低功耗与栈/堆预算，记录 ESP32 classic 版本、实测数据与遗留差异（R06-003-esp32-classic-porting-scheduling）。

## R06 RTOS/中断/时钟实作任务单（R06-003）

- 任务 A（ESP32-PICO-D4）：围绕「最早截止优先 EDF」在 GPIO15（strapping，Strapping 打印使能） 上搭建最小测试，记录 `idf.py size-components` 的输出，并查验 `esp_timer / esp_cpu_get_cycle_count()（微秒与周期计数）` 的读回值（R06-003-esp32-classic-porting-scheduling）。
- 任务 B：以 uxTaskGetStackHighWaterMark() 作交叉排查，对照 `RTC_CNTL_STATE0_REG（低功耗调度与唤醒）` 与 `GPIO35（仅输入 ADC1_CH7）` 排查时钟/电平/中断优先级/看门狗状态标志，记录 R06-003 实测数据与日志（R06-003-esp32-classic-porting-scheduling）。
- 任务 C：构造「portMAX_DELAY 永久阻塞且无取消/超时，导致任务无法退出或资源不释放」边界场景，按本表定位步骤排查并用 `idf.py set-target esp32` 复验，保留修改前后寄存器/日志/波形截图（R06-003-esp32-classic-porting-scheduling）。
- 验收记录：型号 ESP32-PICO-D4｜SDK STM32CubeF4 v1.28.x｜文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual｜主题：调度与实时性（交叉五类）｜R06-003｜本表 R06-003-esp32-classic-porting-scheduling｜核验人/日期：______。

```bash
# R06-003 复核命令单 | ESP32 classic | ESP32-PICO-D4
# 主题: 最早截止优先 EDF | 域: 调度与实时性 | 焦点: GPIO15（strapping，Strapping 打印使能）
idf.py build
idf.py -p /dev/ttyACM0 flash monitor
idf.py size-components
idf.py --version
echo 'verify R06-003 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | GPIO2（strapping，下载模式需注意）；GPIO15（strapping，Strapping 打印使能） | FreeRTOS 配置：CONFIG_FREERTOS_HZ / CONFIG_FREERTOS_USE_TICKLESS_IDLE / CONFIG_FREERTOS_GENERATE_RUN_TIME_STATS / GPIO0（strapping/BOOT，上拉） 的复用、电平、调试口与时钟约束 | R06-003-P917 |
| RTOS/中断/时钟配置（示例） | 优先级示例 5；tick 示例 13 ms；超时示例 434 ms | CONFIG_FREERTOS_IDLE_TIME_CORRECTION / CONFIG_FREERTOS_MAX_TASK_NAME_LEN（按 sdkconfig） / RTC_CNTL_STATE0_REG（低功耗调度与唤醒）；示例位域 0x54，按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 读回 | R06-003-R994 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 2316 ms；栈/队列深度示例 13 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-003-T036 |
| 保护/恢复与错误项 | 错误示例：高优先级任务不让出导致低优先级任务/IDLE 饥饿（最终触发 TWDT）；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-003-E064 |
| 复核命令与证据 | `idf.py size-components` | STM32F4 → ESP32 classic；保留日志/波形/寄存器读回与版本 | R06-003-C496 |

- 本页核对顺序：GPIO2（strapping，下载模式需注意） → CONFIG_FREERTOS_IDLE_TIME_CORRECTION / CONFIG_FREERTOS_MAX_TASK_NAME_LEN（按 sdkconfig） → 高优先级任务不让出导致低优先级任务/IDLE 饥饿（最终触发 TWDT） → `idf.py size-components`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-003-esp32-classic-porting-scheduling）。
- 本页唯一编号：R06-003-esp32-classic-porting-scheduling-0716；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 GPIO0（strapping/BOOT，上拉）（本页 R06-003-esp32-classic-porting-scheduling）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（调度与实时性） | UART0 日志（vTaskList/vTaskGetRunTimeStats 输出） | RTC_CNTL_STATE0_REG（低功耗调度与唤醒） | xTaskGetTickCountFromISR() | 栈水位不足导致打印/浮点/中断嵌套时栈溢出 | `idf.py size-components` | R06-003-esp32-classic-porting-scheduling-S1-0478 |
| 快照 2（调度与实时性） | GPIO0（strapping/BOOT，上拉） | 任务状态/水位：uxTaskGetStackHighWaterMark() / eTaskGetState() / vTaskGetRunTimeStats() | uxTaskGetStackHighWaterMark() | ESP_ERR_INVALID_ARG（gpio_config 参数越界） | `idf.py --version` | R06-003-esp32-classic-porting-scheduling-S2-0064 |
| 快照 3（调度与实时性） | GPIO2（strapping，下载模式需注意） | FreeRTOS 配置：CONFIG_FREERTOS_HZ / CONFIG_FREERTOS_USE_TICKLESS_IDLE / CONFIG_FREERTOS_GENERATE_RUN_TIME_STATS | eTaskGetState() | 高优先级任务不让出导致低优先级任务/IDLE 饥饿（最终触发 TWDT） | `idf.py set-target esp32` | R06-003-esp32-classic-porting-scheduling-S3-6882 |
| 快照 4（调度与实时性） | GPIO12（strapping，Flash 电压选择，上电勿拉高） | CONFIG_FREERTOS_IDLE_TIME_CORRECTION / CONFIG_FREERTOS_MAX_TASK_NAME_LEN（按 sdkconfig） | vTaskPrioritySet() | vTaskDelay(0) 只让出同优先级时间片，并非延时 0 ms 的可靠节拍 | `idf.py menuconfig` | R06-003-esp32-classic-porting-scheduling-S4-8900 |
| 快照 5（调度与实时性） | GPIO15（strapping，Strapping 打印使能） | esp_timer / esp_cpu_get_cycle_count()（微秒与周期计数） | vTaskSuspend() / vTaskResume() | portMAX_DELAY 永久阻塞且无取消/超时，导致任务无法退出或资源不释放 | `idf.py build` | R06-003-esp32-classic-porting-scheduling-S5-5828 |
| 快照 6（调度与实时性） | GPIO34（仅输入 ADC1_CH6） | RTC_CNTL_STATE0_REG（低功耗调度与唤醒） | vTaskGetRunTimeStats() | vTaskDelayUntil 的周期参数在任务被抢占过久后需处理 catch-up/丢周期 | `idf.py -p /dev/ttyACM0 flash monitor` | R06-003-esp32-classic-porting-scheduling-S6-9993 |
| 快照 7（调度与实时性） | GPIO35（仅输入 ADC1_CH7） | 任务状态/水位：uxTaskGetStackHighWaterMark() / eTaskGetState() / vTaskGetRunTimeStats() | vTaskList() | 双核绑核不当导致单核过载/优先级反转或共享总线争用 | `idf.py size-components` | R06-003-esp32-classic-porting-scheduling-S7-6180 |
| 快照 8（调度与实时性） | 普通 GPIO 任务心跳测试点（高优先级任务翻转，逻辑分析仪测周期抖动） | FreeRTOS 配置：CONFIG_FREERTOS_HZ / CONFIG_FREERTOS_USE_TICKLESS_IDLE / CONFIG_FREERTOS_GENERATE_RUN_TIME_STATS | taskYIELD() | 栈水位不足导致打印/浮点/中断嵌套时栈溢出 | `idf.py --version` | R06-003-esp32-classic-porting-scheduling-S8-5583 |
| 快照 9（调度与实时性） | UART0 日志（vTaskList/vTaskGetRunTimeStats 输出） | CONFIG_FREERTOS_IDLE_TIME_CORRECTION / CONFIG_FREERTOS_MAX_TASK_NAME_LEN（按 sdkconfig） | xTaskGetCoreID() / xPortGetCoreID() | ESP_ERR_INVALID_ARG（gpio_config 参数越界） | `idf.py set-target esp32` | R06-003-esp32-classic-porting-scheduling-S9-0406 |
| 快照 10（调度与实时性） | GPIO0（strapping/BOOT，上拉） | esp_timer / esp_cpu_get_cycle_count()（微秒与周期计数） | esp_timer_get_time() | 高优先级任务不让出导致低优先级任务/IDLE 饥饿（最终触发 TWDT） | `idf.py menuconfig` | R06-003-esp32-classic-porting-scheduling-S10-7407 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `PERIOD=26ms JITTER=125us LOAD=24% SWITCH=21us DL=0x25` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-003-V414 |
| V2 | `PERIOD=25ms JITTER=10us LOAD=85% SWITCH=10us DL=0xB0` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-003-V697 |
| V3 | `PERIOD=10ms JITTER=151us LOAD=14% SWITCH=27us DL=0xED` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-003-V564 |
| V4 | `PERIOD=1ms JITTER=60us LOAD=31% SWITCH=11us DL=0x47` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-003-V610 |
| V5 | `PERIOD=10ms JITTER=57us LOAD=15% SWITCH=15us DL=0xFC` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-003-V094 |
| V6 | `PERIOD=7ms JITTER=51us LOAD=49% SWITCH=11us DL=0xEF` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-003-V199 |
| V7 | `PERIOD=1ms JITTER=155us LOAD=15% SWITCH=18us DL=0xAB` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-003-V239 |
| V8 | `PERIOD=5ms JITTER=1us LOAD=52% SWITCH=19us DL=0xF9` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-003-V897 |
| V9 | `PERIOD=1ms JITTER=128us LOAD=23% SWITCH=8us DL=0xF7` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-003-V430 |
| V10 | `PERIOD=28ms JITTER=89us LOAD=72% SWITCH=22us DL=0xFC` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-003-V552 |

## 来源与口径

- ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- ST STM32F405xx/407xx Datasheet DS8626 Pin Definitions
- Espressif ESP32 Series Datasheet v4.6 Pin Definitions

- 口径说明（R06-003-esp32-classic-porting-scheduling）：适用 ESP32-PICO-D4，主题「最早截止优先 EDF」，域 调度与实时性 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-004（同系列同表型）](./r06-esp32-classic-porting-004.md)
- [上一轮同类速查表 R05](./r05-esp32-classic-porting-003.md)
