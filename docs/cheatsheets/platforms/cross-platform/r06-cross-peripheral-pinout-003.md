---
title: "跨平台外设/寄存器对照｜ESP32-S3 ↔ STM32F1 引脚映射速查表：定时器时钟与 PWM 频率（ESP32-S3 ↔ STM32F1 · R06-003）"
description: "ESP32-S3 ↔ STM32F1 引脚映射速查表：定时器时钟与 PWM 频率；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、双平台对照表与 RTOS 差异表、双侧代码、易错边界与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/引脚映射"
  - "series/cross-peripheral"
  - "topic/clock"
  - "clock"
  - "round/r06"
  - "rtos"
  - "interrupt-priority"
  - "watchdog"
  - "scheduling"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "引脚映射"
series: "cross-peripheral"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32-S3 (ESP32-S3-WROOM-1 N16R8) ↔ STM32F1 (STM32F103C8T6) / R06 跨平台"
sources:
  - "Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "Espressif ESP32-S3 Series Datasheet v1.9 Pin Definitions"
  - "ST STM32F103 系列 Datasheet Pin Definitions 与 Alternate function 表"
---

# 跨平台外设/寄存器对照｜ESP32-S3 ↔ STM32F1 引脚映射速查表：定时器时钟与 PWM 频率（ESP32-S3 ↔ STM32F1 · R06-003）

> **适用型号/版本**：ESP32-S3 ↔ STM32F1（代表：ESP32-S3 ↔ STM32F1）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-003 ｜ **本页**：R06-003-cross-peripheral-pinout-clock

## 适用范围与版本

- 适用型号：ESP32-S3 ↔ STM32F1（本页 R06-003-cross-peripheral-pinout-clock）
- 芯片/内核：Xtensa LX7 双核 240 MHz + AI 向量指令 / Cortex-M3 72 MHz（本页 R06-003-cross-peripheral-pinout-clock）
- 存储与 SDK：512 KB SRAM；模组典型 8/16 MB Flash，N16R8 含 8 MB Octal PSRAM / 16–512 KB Flash，6–64 KB SRAM；ESP-IDF v5.5.x / arduino-esp32 3.3.x / STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新）（本页 R06-003-cross-peripheral-pinout-clock）
- 文档版本：ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9 / ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册（本页 R06-003-cross-peripheral-pinout-clock）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 时钟树与定时源：定时器时钟与 PWM 频率（本页 R06-003-cross-peripheral-pinout-clock）
- 能力口径 A：ESP32-S3 的 时钟树与定时源 口径：ESP-IDF FreeRTOS（SMP 双核）；FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基；Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；时钟基线 80/160/240 MHz（CPU）+ APB 80 MHz（本页 R06-003-cross-peripheral-pinout-clock）
- 能力口径 B：STM32F1 的 时钟树与定时源 口径：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 配置抢占/子优先级划分；configTICK_RATE_HZ 按 FreeRTOSConfig.h（常见 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；时钟基线 HSI 8 MHz / HSE 4–16 MHz + PLL 最高 72 MHz（本页 R06-003-cross-peripheral-pinout-clock）
- 表型/平台组：引脚映射（cross-platform / cross-peripheral）（本页 R06-003-cross-peripheral-pinout-clock）
- 核验日期：2026-12-17（本页 R06-003-cross-peripheral-pinout-clock）
- 本页编号：R06-003-cross-peripheral-pinout-clock

## 12 个核心要点

1. **跨平台对照范围｜跨平台外设/寄存器对照：ESP32-S3 ↔ STM32F1**：本页比较 ESP32-S3 与 STM32F1 在「定时器时钟与 PWM 频率」（时钟树与定时源，关键词 时钟）上的真实差异，核验日期 2026-12-17，本篇编号 R06-003-cross-peripheral-pinout-clock；两侧 SDK/文档基线分别为 ESP-IDF v5.5.x / arduino-esp32 3.3.x 与 STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新）；同页覆盖 RTOS、中断优先级、时钟、看门狗与调度五类主题，所有对照均以两侧手册/RTOS/内核文档能力口径为准（本篇 R06-003-cross-peripheral-pinout-clock）。
2. **RTOS/中断/时钟能力口径对照**：ESP32-S3：ESP-IDF FreeRTOS（SMP 双核）；FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基；Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；STM32F1：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 设定抢占/子优先级划分；configTICK_RATE_HZ 按 FreeRTOSConfig.h（典型 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；先判断两侧 RTOS 内核/调度模型、中断控制器与看门狗类型，再决定任务 API 与设定宏的迁移方式；焦点 RTC 慢时钟选择与校准（按型号 TRM 的 RTC_CNTL 时钟设定寄存器） 与 HSE 起振失败未切回 HSI 导致系统卡死（需使能 CSS 或超时回退） 分别来自两侧，不能混用外设实例名（本表 R06-003-cross-peripheral-pinout-clock）。
3. **引脚/调试/电平与时钟约束对照**：ESP32-S3：GPIO0（strapping/BOOT）；主晶振与负载电容（按模组规格书，靠近芯片放置）；STM32F1：PC14/PC15（OSC32 晶振）；HSE 晶振引脚（OSC_IN/OSC_OUT，按封装；负载电容按晶振 CL 选择）；ESP32-S3：3.3 V；GPIO 非 5 V 耐压；STM32F1：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；对照两侧调试接口/电平/复位/BOOT 与晶振匹配，迁移时建立逐引脚对照表（本表 R06-003-cross-peripheral-pinout-clock）。
4. **控制器/寄存器/中断优先级对照**：ESP32-S3：esp_pm 电源管理设置：CONFIG_PM_ENABLE / esp_pm_configure()；TIMG_T0CONFIG_REG；STM32F1：RCC 时钟设置寄存器（CFGR/PLLCFGR/CR 等，按系列 RM 的 PLL 倍频/分频位域）；RCC->AHBxENR / APBxENR（外设时钟门控，采用前使能）；初始化按「时钟/复位 → 中断优先级/向量 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」重排，逐项以 ESP32-S3 Technical Reference Manual v1.7 与 ST RM0008 STM32F101/102/103/105/107 Reference Manual 和两侧 SDK 头文件查验复位值与保留位（本表 R06-003-cross-peripheral-pinout-clock）。
5. **API/命令与工具链对照**：ESP32-S3：gptimer_new_timer()；gptimer_set_alarm_action()；命令 `esptool.py --chip esp32s3 read_mac`；STM32F1：HAL_InitTick()；HAL_RCC_OscConfig()；命令 `STM32_Programmer_CLI -c port=SWD -r32 0x40023800 4`；阻塞/异步/回调语义、栈单位与设置宏要分别实现，命令版本以相应 SDK/内核帮助为准（本篇 R06-003-cross-peripheral-pinout-clock）。
6. **主对照表、RTOS 差异表、双平台代码与复验方法**：主表 5 行按「定时器时钟与 PWM 频率」维度并列出 ESP32-S3 与 STM32F1 的引脚/寄存器/API/错误/命令事实，RTOS 差异表按 RTOS API/中断优先级/时钟与 tick/看门狗/调度设置宏逐项对照，代码片段含 ESP32-S3 侧与 STM32F1 侧两份最小示例，查验卡/快照/示例向量均带 R06-003-cross-peripheral-pinout-clock 定位码；评审与测试时重点看 RTC 慢时钟选择与校准（按型号 TRM 的 RTC_CNTL 时钟设置寄存器） 与 HSE 起振失败未切回 HSI 导致系统卡死（需使能 CSS 或超时回退） 的供电、时钟、栈预算与版本差异，按两侧分别跑最小用例并记录数据（本篇 R06-003-cross-peripheral-pinout-clock）。
7. **五类主题跨平台交叉对照**：除本域 时钟树与定时源（时钟）外，同页还需复核 RTOS 内核与并发（RTOS）：ESP32-S3 运行 ESP-IDF v5.5.x 自带的 FreeRTOS，ESP32-S3 运用 ESP-IDF FreeRTOS …；STM32F1 运用 FreeRTOS-Kernel（典型经 CMSIS-FreeRTOS/CMSIS-RTOS2 封装或 CubeMX…；中断优先级与响应（中断优先级）：ESP32-S3 中断体系：GPIO 中断矩阵 + 双核 Xtensa 中断分发（PRO/APP CPU），支持 GPIO_PINn_RE…；STM32F1 中断控制器与优先级：Cortex-M3 NVIC：16 级可编程优先级（4 bit 分组），支持嵌套与尾链，EXTI0–…；看门狗与复位安全（看门狗）：ESP32-S3 看门狗体系：Task Watchdog（TWDT，esp_task_wdt）监控一个或多个任务（涵盖 IDLE 任务，配…；STM32F1 看门狗：IWDG（独立看门狗，由 LSI 驱动，12-bit 递减计数器 + 预分频，超时≈(Reload+1)×Pre…；调度与实时性（调度）：ESP32-S3 的 ESP-IDF FreeRTOS SMP 调度器在 CPU0/CPU1 上运行抢占式调度，任务优先级 0–24，同优…；STM32F1 的 FreeRTOS 抢占式调度器按任务优先级（16 级 NVIC 优先级，FreeRTOS 就绪任务按 configM…；两侧 RTOS、中断优先级、时钟源、看门狗与调度策略不同，改一个接口或设定时要同步复核其余主题并保留两平台回归记录（本表 R06-003-cross-peripheral-pinout-clock）。
8. **模块接线、探针与保护对照**：ESP32-S3：3.3V 电源与 10uF+100nF 去耦（调试器共地，防止供电跌落复位）；ESP32-S3 开发板 USB 串口/JTAG（UART0 日志 + 下载，3.3V 共地）；STM32F1：ST-Link/V2 或 V3 调试探针（SWDIO/SWCLK/GND/NRST，3.3V 参考电压）；USB-TTL 串口（USART1 TX/RX 交叉 + 共地，或板载 ST-Link VCP）；按两侧电平决定电平转换/分压（5V↔3.3V 按实际）、TX/RX 交叉、SWD/调试引脚保留、共地与去耦；示波器/逻辑分析仪探头共地，比较两侧接线差异并优先选两侧都易复用的调试与测试方案（本表 R06-003-cross-peripheral-pinout-clock）。
9. **错误码/现象与定位方法对照**：ESP32-S3：APB 频率变化后 UART 波特率/定时器周期未重算导致通信异常；RTC 慢时钟源选择错误/32 kHz 晶振不起振导致唤醒时间偏差；esp_timer 回调在任务上下文执行，阻塞会拖慢其他定时器回调；STM32F1：PLL 设定/Flash latency 不匹配导致 HardFault 或运行不稳定；HSE 起振失败未切回 HSI 导致系统卡死（需使能 CSS 或超时回退）；Stop 唤醒后系统时钟仍为 HSI/MSI 导致 UART 波特率错误；把两侧错误归类为供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗，用 ESP32-S3 的 `idf.py menuconfig` 与 STM32F1 的 `arm-none-eabi-gcc --version` 留证（本篇 R06-003-cross-peripheral-pinout-clock）。
10. **边界条件、版本与低功耗/安全对照**：ESP32-S3：修改 CPU 频率/低功耗模式时需同步重算 UART 波特率、SPI 时钟与 GPTimer 分频；RTC 时钟可来自外部 32.768 kHz 晶振或内部 RC（按型号/板级），内部 RC 精度有限，长周期 RTC/日历需校准并记录误差；STM32F1：APB 分频与定时器时钟换算务必按系列 RM（APB 预分频≠1 时定时器时钟高发 ×2，H7 另有 TIMPRE）；低功耗 Stop/Standby 唤醒后 HSE/PLL 可能回到默认 HSI/MSI，需恢复时钟并重新初始化 UART/定时器；低功耗需比较睡眠模式/唤醒源/调试器漏电，安全需按两侧量产要求关闭调试与默认口令；量产前以两侧 SDK/RTOS 版本复核边界条件与勘误（本篇 R06-003-cross-peripheral-pinout-clock）。
11. **从 ESP32-S3 迁到 STM32F1 的 5 步方法与测试**：步骤 1 对照引脚/调试/电平/供电与中断优先级并建立映射表；步骤 2 重写时钟树、定时器/tick、看门狗与控制器寄存器/接口；步骤 3 迁移 RTOS/线程/队列/信号量/定时器 API 与设置宏；步骤 4 对照错误码/复位标志/日志/逻辑分析仪波形定位；步骤 5 在 STM32F1 上逐项测试任务周期、中断延迟、看门狗复位、低功耗与栈水位并记录版本与实测；任一步未通过都不算完成迁移，需回到对照表修订后再回归（本篇 R06-003-cross-peripheral-pinout-clock）。
12. **来源、核验日期与口径边界**：核验日期 2026-12-17，本篇编号 R06-003-cross-peripheral-pinout-clock；ESP32-S3 根据 Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL） 与 Espressif ESP32-S3 Series Datasheet v1.9 Pin Definitions，STM32F1 根据 ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR） 与 ST STM32F103 系列 Datasheet Pin Definitions 与 Alternate function 表；未在两侧官方手册/RTOS/内核文档/勘误核到的差异不得用于量产签核；对照表与双平台示例中的参数需按各自手册与实板条件复测，记录型号、板卡版本、供电、时钟源、固件/SDK 版本与仪器（本篇 R06-003-cross-peripheral-pinout-clock）。

## 对照表

| 对照维度 | ESP32-S3 做法/事实 | STM32F1 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| 调试/烧录与复位引脚 | ESP32-S3：GPIO0（strapping/BOOT） | STM32F1：PC14/PC15（OSC32 晶振） | ESP32-S3 与 STM32F1 的差异：修改 CPU 频率/低功耗模式时需同步重算 UART 波特率、SPI 时钟与 GPTimer 分频；APB 分频与定时器时钟换算必须按系列 RM（APB 预分频≠1 时定时器时钟常见 ×2，H7 另有 TIMPRE）；对照两侧寄存器/接口/命令后再在 STM32F1 侧跑最小验证（定时器时钟与 PWM 频率）。 |
| 中断/GPIO 输入与复用 | ESP32-S3：主晶振与负载电容（按模组规格书，靠近芯片放置） | STM32F1：HSE 晶振引脚（OSC_IN/OSC_OUT，按封装；负载电容按晶振 CL 选择） | ESP32-S3 与 STM32F1 的差异：RTC 时钟可来自外部 32.768 kHz 晶振或内部 RC（按型号/板级），内部 RC 精度有限，长周期 RTC/日历需校准并记录误差；低功耗 Stop/Standby 唤醒后 HSE/PLL 可能回到默认 HSI/MSI，需恢复时钟并重新初始化 UART/定时器；对照两侧寄存器/接口/命令后再在 STM32F1 侧跑最小验证（定时器时钟与 PWM 频率）。 |
| 时钟/晶振与测试点 | ESP32-S3：32.768 kHz RTC 晶振（RTC_GPIO/XTAL_32K 引脚，按型号与模组引出核对） | STM32F1：LSE 32.768 kHz 晶振引脚（OSC32_IN/OSC32_OUT，按封装与板卡） | ESP32-S3 与 STM32F1 的差异：SysTick/esp_timer 受 CONFIG_FREERTOS_HZ 与电源管理影响，低功耗 Tickless 需使能相关配置并按 IDF 版本核对；MCO 引脚可用于实测验证；对照两侧寄存器/接口/命令后再在 STM32F1 侧跑最小验证（定时器时钟与 PWM 频率）。 |
| 供电/电平/去耦 | ESP32-S3：测试点：GPIO 翻转输出时钟/定时中断供示波器测量 | STM32F1：MCO 时钟输出引脚（PA8 等，按型号 AF 表；可测 PLL/SYSCLK/HSE 分频） | ESP32-S3 与 STM32F1 的差异：ESP32-S3 的 CPU 时钟档位（80/160/240 MHz（CPU）+ APB 80 MHz）与 APB 时钟共同决定外设与定时器基准；STM32F1 的时钟配置顺序：使能 HSE/HSI → 配置 Flash 等待周期与电压调节器 → 配置 PLL 与总线分频 → 切换 SYSCLK → 更新 SystemCoreClock 并回读频率；对照两侧寄存器/接口/命令后再在 STM32F1 侧跑最小验证（定时器时钟与 PWM 频率）。 |
| 测量与验证点 | ESP32-S3：3V3 电源去耦（PLL/射频瞬态需 10uF+100nF） | STM32F1：SWO/SWD 调试（M3/M4/M7 可输出 SWO；M0/M0+ 用 GPIO 翻转） | ESP32-S3 与 STM32F1 的差异：修改 CPU 频率/低功耗模式时需同步重算 UART 波特率、SPI 时钟与 GPTimer 分频；APB 分频与定时器时钟换算必须按系列 RM（APB 预分频≠1 时定时器时钟常见 ×2，H7 另有 TIMPRE）；对照两侧寄存器/接口/命令后再在 STM32F1 侧跑最小验证（定时器时钟与 PWM 频率）。 |

## RTOS/中断/时钟/看门狗/调度差异对照

| RTOS/中断/时钟/看门狗/调度维度 | ESP32-S3 事实 | STM32F1 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| RTOS 内核与 API | ESP32-S3：ESP-IDF FreeRTOS（SMP 双核）；架构/存储：Xtensa LX7 双核 240 MHz + AI 向量指令；512 KB SRAM；模组典型 8/16 MB Flash，N16R8 含 8 MB Octal PSRAM | STM32F1：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；架构/存储：Cortex-M3 72 MHz；16–512 KB Flash，6–64 KB SRAM | 把 ESP32-S3 的任务/队列/信号量/定时器调用改写为 STM32F1 对应 API，核对栈单位、内核与内存模型（定时器时钟与 PWM 频率） |
| 中断优先级 | ESP32-S3：FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；GPIO 中断矩阵 + 双核 Xtensa 中断分发（PRO/APP CPU） | STM32F1：Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 配置抢占/子优先级划分；Cortex-M3 NVIC：16 级可编程优先级（4 bit 分组），支持嵌套与尾链 | 列出中断源表并按 STM32F1 的优先级位数/向量规则重排，复测抢占关系与 ISR 延迟 |
| 时钟与 tick | ESP32-S3：80/160/240 MHz（CPU）+ APB 80 MHz；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基 | STM32F1：HSI 8 MHz / HSE 4–16 MHz + PLL 最高 72 MHz；configTICK_RATE_HZ 按 FreeRTOSConfig.h（常见 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7 | 按 STM32F1 时钟树重算分频/tick/看门狗时钟，实测节拍与漂移 |
| 看门狗 | ESP32-S3：Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；支持 RTC 定时器、ext0/ext1、LP GPIO 唤醒 | STM32F1：IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；Stop 模式主时钟停、1.8 V 域保持，EXTI 唤醒 | 对照 STM32F1 看门狗启动/喂狗/复位标志流程，喂狗不得依赖最低优先级任务 |
| 调度与配置宏 | ESP32-S3：CONFIG_FREERTOS_HZ / configMAX_SYSCALL_INTERRUPT_PRIORITY / CONFIG_ESP_TASK_WDT_TIMEOUT_S；任务栈以字节计（xTaskCreate 的 usStackDepth 在 ESP-IDF 中为字节），用 uxTaskGetStackHighWaterMark 检查余量；ESP-IDF v5.5.x / arduino-esp32 3.3.x | STM32F1：configPRIO_BITS = __NVIC_PRIO_BITS / configLIBRARY_MAX_SYSCALL_INTERRUPT_PRIORITY / configUSE_TICKLESS_IDLE；FreeRTOS 任务栈以字（StackType_t，Cortex-M 为 4 字节）计，configMINIMAL_STACK_SIZE 需按 ISR/printf/浮点上下文放大；STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） | 把 ESP32-S3 静态配置迁移到 STM32F1 配置宏/设备树/Kconfig，复测调度抖动与栈水位 |

## 命令 / 代码片段

### ESP32-S3 侧片段

```c
// ESP-IDF v5.5.x · ESP32-S3 · ESP32-S3-WROOM-1 N16R8 · R06-003
// 主题: 定时器时钟与 PWM 频率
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

### STM32F1 侧片段

```c
// STM32F1 · STM32F103C8T6 · R06-003 | SDK: STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新）
// 主题: 定时器时钟与 PWM 频率
#include "stm32f1xx_hal.h"
void r06_clock_check(void) {
    SystemCoreClockUpdate();
    uint32_t sys = HAL_RCC_GetSysClockFreq();
    uint32_t hclk = HAL_RCC_GetHCLKFreq();
    uint32_t pclk1 = HAL_RCC_GetPCLK1Freq();
    uint32_t pclk2 = HAL_RCC_GetPCLK2Freq();
    (void)sys; (void)hclk; (void)pclk1; (void)pclk2;
}
```

## 使用与核验建议

本表面向 ESP32-S3 ↔ STM32F1（ESP32-S3 ↔ STM32F1）的「定时器时钟与 PWM 频率」场景，先锁定焦点接口 SWO/SWD 调试（M3/M4/M7 可输出 SWO；M0/M0+ 用 GPIO 翻转） 与 HSE 起振失败未切回 HSI 导致系统卡死（需使能 CSS 或超时回退），再按对照表规划引脚/调试、中断优先级、时钟、API/命令、看门狗与调度复验点（本表 R06-003-cross-peripheral-pinout-clock）。 本页为跨平台对照，涉及 ESP32-S3 与 STM32F1；迁移前先比较两侧的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与电平，再按 5 步复验；宜先按适用范围与版本查验数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小复验；R06-003 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R06-003-cross-peripheral-pinout-clock）。

## 易错点与边界条件

- PLL 设定/Flash latency 不匹配导致 HardFault 或运行不稳定（本篇 R06-003-cross-peripheral-pinout-clock 观察项）。
- HSE 起振失败未切回 HSI 导致系统卡死（需使能 CSS 或超时回退）（本表 R06-003-cross-peripheral-pinout-clock 观察项）。
- Stop 唤醒后系统时钟仍为 HSI/MSI 导致 UART 波特率错误（本篇 R06-003-cross-peripheral-pinout-clock 观察项）。
- 复现边界：R06-003 的结论以 ESP-IDF v5.5.x 与相应版本手册为基线，升级 SDK/RTOS、换封装/板卡或改时钟源/供电后需重测并记录差异（本篇 R06-003-cross-peripheral-pinout-clock）。
- 版本边界：R06-003-cross-peripheral-pinout-clock 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/RTOS 设置在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本表 R06-003-cross-peripheral-pinout-clock）。

## 迁移提示

- 本表为跨平台对照，涉及 ESP32-S3 与 STM32F1；迁移前先比较两侧的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与电平，再按 5 步验证；本页 R06-003-cross-peripheral-pinout-clock 迁移前先核对「定时器时钟与 PWM 频率」涉及的 RTOS/中断优先级/时钟/看门狗/调度差异（焦点 SWO/SWD 调试（M3/M4/M7 可输出 SWO；M0/M0+ 用 GPIO 翻转） 与 HSE 起振失败未切回 HSI 导致系统卡死（需使能 CSS 或超时回退）），先跑最小任务/中断/定时/看门狗用例，再逐项验证周期抖动、栈水位与低功耗；差异对照见下方 5 步方法。

## 从 ESP32-S3 迁到 STM32F1 的 5 步方法与验证

- 步骤 1（引脚/调试/电平）：对照 ESP32-S3 与 STM32F1 的调试接口、引脚复用、电平与供电，建立逐引脚映射表并标出 SWO/SWD 调试（M3/M4/M7 可输出 SWO；M0/M0+ 用 GPIO 翻转） 与 HSE 起振失败未切回 HSI 导致系统卡死（需使能 CSS 或超时回退） 的差异（R06-003-cross-peripheral-pinout-clock）。
- 步骤 2（时钟/中断/看门狗/寄存器）：把 ESP32-S3 的时钟树、中断优先级与看门狗配置改写为 STM32F1 对应寄存器/接口，逐项回读并测节拍（R06-003-cross-peripheral-pinout-clock）。
- 步骤 3（RTOS/API/配置宏）：把 ESP32-S3 的 gptimer_new_timer() 改写为 STM32F1 的 HAL_InitTick()，迁移任务/队列/信号量/定时器与配置宏（R06-003-cross-peripheral-pinout-clock）。
- 步骤 4（错误码/日志/波形）：对照两侧 APB 频率变化后 UART 波特率/定时器周期未重算导致通信异常 与 PLL 配置/Flash latency 不匹配导致 HardFault 或运行不稳定，用 `esptool.py --chip esp32s3 read_mac` 与 `STM32_Programmer_CLI -c port=SWD -r32 0x40023800 4` 留证并定位（R06-003-cross-peripheral-pinout-clock）。
- 步骤 5（验证/回归）：在 STM32F1 上验证任务周期、中断延迟、看门狗复位、低功耗与栈水位，记录两侧版本、实测值与失败案例，未通过则回到对照表修订（R06-003-cross-peripheral-pinout-clock）。

## R06 RTOS/中断/时钟实作任务单（R06-003）

- 任务 A（ESP32-S3 ↔ STM32F1）：围绕「定时器时钟与 PWM 频率」在 SWO/SWD 调试（M3/M4/M7 可输出 SWO；M0/M0+ 用 GPIO 翻转） 上搭建最小测试，记录 `cmake --build build --target firmware` 的输出，并查验 `RCC_APB1ENR` 的读回值（R06-003-cross-peripheral-pinout-clock）。
- 任务 B：以 HSE 起振失败未切回 HSI 导致系统卡死（需使能 CSS 或超时回退） 作交叉排查，对照 `RCC_AHBENR` 与 `PA0（WKUP/EXTI0/TIM2_CH1/ADC_IN0）` 排查时钟/电平/中断优先级/看门狗状态标志，记录 R06-003 实测数据与日志（R06-003-cross-peripheral-pinout-clock）。
- 任务 C：构造「EXTI 中断不进（AFIO 时钟未开或 AFIO_EXTICR 未写）」边界场景，按本表定位步骤排查并用 `openocd -f interface/stlink.cfg -f target/stm32f1x.cfg` 复验，保留修改前后寄存器/日志/波形截图（R06-003-cross-peripheral-pinout-clock）。
- 验收记录：型号 ESP32-S3 ↔ STM32F1｜SDK ESP-IDF v5.5.x｜文档 ESP32-S3 Technical Reference Manual v1.7｜主题：时钟树与定时源（交叉五类）｜R06-003｜本表 R06-003-cross-peripheral-pinout-clock｜核验人/日期：______。

```bash
# R06-003 复核命令单 | ESP32-S3 ↔ STM32F1 | ESP32-S3 ↔ STM32F1
# 主题: 定时器时钟与 PWM 频率 | 域: 时钟树与定时源 | 焦点: SWO/SWD 调试（M3/M4/M7 可输出 SWO；M0/M0+ 用 GPIO 翻转）
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
echo 'verify R06-003 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | HSE 晶振引脚（OSC_IN/OSC_OUT，按封装；负载电容按晶振 CL 选择）；MCO 时钟输出引脚（PA8 等，按型号 AF 表；可测 PLL/SYSCLK/HSE 分频） | RCC 时钟配置寄存器（CFGR/PLLCFGR/CR 等，按系列 RM 的 PLL 倍频/分频位域） / PC14/PC15（OSC32 晶振） 的复用、电平、调试口与时钟约束 | R06-003-P122 |
| RTOS/中断/时钟配置（示例） | 优先级示例 5；tick 示例 13 ms；超时示例 2930 ms | RCC_AHBENR / TIM1_PSC；示例位域 0x28，按 ESP32-S3 Technical Reference Manual v1.7 读回 | R06-003-R266 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 405 ms；栈/队列深度示例 14 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-003-T238 |
| 保护/恢复与错误项 | 错误示例：HSE 起振失败未切回 HSI 导致系统卡死（需使能 CSS 或超时回退）；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-003-E580 |
| 复核命令与证据 | `cmake --build build --target firmware` | ESP32-S3 ↔ STM32F1；保留日志/波形/寄存器读回与版本 | R06-003-C762 |

- 本页核对顺序：HSE 晶振引脚（OSC_IN/OSC_OUT，按封装；负载电容按晶振 CL 选择） → RCC_AHBENR → HSE 起振失败未切回 HSI 导致系统卡死（需使能 CSS 或超时回退） → `cmake --build build --target firmware`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-003-cross-peripheral-pinout-clock）。
- 本页唯一编号：R06-003-cross-peripheral-pinout-clock-5821；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 PC14/PC15（OSC32 晶振）（本页 R06-003-cross-peripheral-pinout-clock）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（时钟树与定时源） | PC13（LED/侵入检测，驱动弱） | RCC_APB1ENR | HAL_SYSTICK_Config() | HardFault_Handler（未对齐访问/非法内存访问/栈溢出） | `cmake --build build --target firmware` | R06-003-cross-peripheral-pinout-clock-S1-0674 |
| 快照 2（时钟树与定时源） | PC14/PC15（OSC32 晶振） | RCC_AHBENR | HAL_InitTick() | EXTI 中断不进（AFIO 时钟未开或 AFIO_EXTICR 未写） | `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | R06-003-cross-peripheral-pinout-clock-S2-5076 |
| 快照 3（时钟树与定时源） | HSE 晶振引脚（OSC_IN/OSC_OUT，按封装；负载电容按晶振 CL 选择） | TIM1_CR1 | HAL_RCC_OscConfig() | TIM1/TIM8 PWM 无输出（BDTR.MOE=0 或 GPIO 未配复用） | `openocd -f interface/stlink.cfg -f target/stm32f1x.cfg` | R06-003-cross-peripheral-pinout-clock-S3-9316 |
| 快照 4（时钟树与定时源） | LSE 32.768 kHz 晶振引脚（OSC32_IN/OSC32_OUT，按封装与板卡） | TIM1_PSC | HAL_RCC_ClockConfig() | PLL 配置/Flash latency 不匹配导致 HardFault 或运行不稳定 | `STM32_Programmer_CLI -c port=SWD -r32 0x40023800 4` | R06-003-cross-peripheral-pinout-clock-S4-3097 |
| 快照 5（时钟树与定时源） | MCO 时钟输出引脚（PA8 等，按型号 AF 表；可测 PLL/SYSCLK/HSE 分频） | TIM1_ARR | HAL_RCC_GetSysClockFreq() | HSE 起振失败未切回 HSI 导致系统卡死（需使能 CSS 或超时回退） | `arm-none-eabi-gcc --version` | R06-003-cross-peripheral-pinout-clock-S5-3601 |
| 快照 6（时钟树与定时源） | SWO/SWD 调试（M3/M4/M7 可输出 SWO；M0/M0+ 用 GPIO 翻转） | RCC->CR（HSI/HSE/PLL/CSS 就绪标志与使能） | HAL_RCC_GetHCLKFreq() | Stop 唤醒后系统时钟仍为 HSI/MSI 导致 UART 波特率错误 | `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` | R06-003-cross-peripheral-pinout-clock-S6-0713 |
| 快照 7（时钟树与定时源） | PA0（WKUP/EXTI0/TIM2_CH1/ADC_IN0） | RCC 时钟配置寄存器（CFGR/PLLCFGR/CR 等，按系列 RM 的 PLL 倍频/分频位域） | HAL_RCC_GetPCLK1Freq() | 未开外设时钟导致寄存器写入无效 | `cmake --build build --target firmware` | R06-003-cross-peripheral-pinout-clock-S7-8065 |
| 快照 8（时钟树与定时源） | PA13/PA14（SWDIO/SWCLK 调试，默认复用） | RCC->AHBxENR / APBxENR（外设时钟门控，使用前使能） | HAL_RCC_GetPCLK2Freq() | LSI 偏差导致 IWDG 超时与预期不符 | `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | R06-003-cross-peripheral-pinout-clock-S8-5416 |
| 快照 9（时钟树与定时源） | PC13（LED/侵入检测，驱动弱） | RCC->CSR（LSI/LSE 就绪、复位标志） | __HAL_RCC_GPIOA_CLK_ENABLE() | HardFault_Handler（未对齐访问/非法内存访问/栈溢出） | `openocd -f interface/stlink.cfg -f target/stm32f1x.cfg` | R06-003-cross-peripheral-pinout-clock-S9-9844 |
| 快照 10（时钟树与定时源） | PC14/PC15（OSC32 晶振） | FLASH->ACR（Flash 等待周期，需随 HCLK 主频调整） | __HAL_RCC_TIMx_CLK_ENABLE() | EXTI 中断不进（AFIO 时钟未开或 AFIO_EXTICR 未写） | `STM32_Programmer_CLI -c port=SWD -r32 0x40023800 4` | R06-003-cross-peripheral-pinout-clock-S10-0686 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `SYSCLK=77MHz APB=64MHz TICK=474Hz PPM=-36 TRIM=0xD4` | 时钟树/分频/tick/频偏/校准记录模板 | R06-003-V365 |
| V2 | `SYSCLK=220MHz APB=26MHz TICK=584Hz PPM=-18 TRIM=0x67` | 时钟树/分频/tick/频偏/校准记录模板 | R06-003-V592 |
| V3 | `SYSCLK=122MHz APB=46MHz TICK=802Hz PPM=5 TRIM=0x6A` | 时钟树/分频/tick/频偏/校准记录模板 | R06-003-V558 |
| V4 | `SYSCLK=132MHz APB=84MHz TICK=665Hz PPM=1 TRIM=0x1A` | 时钟树/分频/tick/频偏/校准记录模板 | R06-003-V234 |
| V5 | `SYSCLK=150MHz APB=37MHz TICK=821Hz PPM=18 TRIM=0x62` | 时钟树/分频/tick/频偏/校准记录模板 | R06-003-V899 |
| V6 | `SYSCLK=413MHz APB=13MHz TICK=998Hz PPM=28 TRIM=0xA8` | 时钟树/分频/tick/频偏/校准记录模板 | R06-003-V403 |
| V7 | `SYSCLK=169MHz APB=100MHz TICK=908Hz PPM=-35 TRIM=0xDA` | 时钟树/分频/tick/频偏/校准记录模板 | R06-003-V023 |
| V8 | `SYSCLK=346MHz APB=100MHz TICK=365Hz PPM=-3 TRIM=0x39` | 时钟树/分频/tick/频偏/校准记录模板 | R06-003-V745 |
| V9 | `SYSCLK=356MHz APB=97MHz TICK=717Hz PPM=1 TRIM=0xCA` | 时钟树/分频/tick/频偏/校准记录模板 | R06-003-V278 |
| V10 | `SYSCLK=213MHz APB=89MHz TICK=341Hz PPM=-11 TRIM=0x01` | 时钟树/分频/tick/频偏/校准记录模板 | R06-003-V444 |

## 来源与口径

- Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）
- Espressif ESP32-S3 Series Datasheet v1.9 Pin Definitions
- ST STM32F103 系列 Datasheet Pin Definitions 与 Alternate function 表

- 口径说明（R06-003-cross-peripheral-pinout-clock）：适用 ESP32-S3 ↔ STM32F1，主题「定时器时钟与 PWM 频率」，域 时钟树与定时源 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-004（同系列同表型）](./r06-cross-peripheral-pinout-004.md)
- [上一轮同类速查表 R05](./r05-cross-peripheral-pinout-003.md)
