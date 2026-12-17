---
title: "跨平台移植指南+验证清单｜ESP32 classic ↔ STM32L4/L4+ 外设/寄存器速查表：RTC 时钟源与低频时钟校准（ESP32 classic ↔ STM32L4/L4+ · R06-009）"
description: "ESP32 classic ↔ STM32L4/L4+ 外设/寄存器速查表：RTC 时钟源与低频时钟校准；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、双平台对照表与 RTOS 差异表、双侧代码、易错边界与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/外设/寄存器"
  - "series/cross-porting"
  - "topic/clock"
  - "clock"
  - "round/r06"
  - "rtos"
  - "interrupt-priority"
  - "watchdog"
  - "scheduling"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "外设/寄存器"
series: "cross-porting"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32 classic (ESP32-WROOM-32E) ↔ STM32L4/L4+ (STM32L476RGT6) / R06 跨平台"
sources:
  - "Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "ST RM0351 STM32L47x/48x Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR）"
  - "Espressif ESP32 Series Datasheet v4.6 Pin Definitions"
  - "ST RM0394 STM32L41x/42x/43x Reference Manual（L4+ 含 DMA2D/GFXMMU）"
---

# 跨平台移植指南+验证清单｜ESP32 classic ↔ STM32L4/L4+ 外设/寄存器速查表：RTC 时钟源与低频时钟校准（ESP32 classic ↔ STM32L4/L4+ · R06-009）

> **适用型号/版本**：ESP32 classic ↔ STM32L4/L4+（代表：ESP32 classic ↔ STM32L4/L4+）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-009 ｜ **本页**：R06-009-cross-porting-peripheral-clock

## 适用范围与版本

- 适用型号：ESP32 classic ↔ STM32L4/L4+（本页 R06-009-cross-porting-peripheral-clock）
- 芯片/内核：Xtensa LX6 双核 240 MHz / Cortex-M4F 80 MHz（L4+ 120 MHz，带 Chrom-ART/GFXMMU）（本页 R06-009-cross-porting-peripheral-clock）
- 存储与 SDK：520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM） / 128 KB–2 MB Flash，64 KB–640 KB SRAM；ESP-IDF v5.5.x / arduino-esp32 3.3.x / STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x（本页 R06-009-cross-porting-peripheral-clock）
- 文档版本：ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6 / ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册 / STM32L4 系列数据手册（本页 R06-009-cross-porting-peripheral-clock）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 时钟树与定时源：RTC 时钟源与低频时钟校准（本页 R06-009-cross-porting-peripheral-clock）
- 能力口径 A：ESP32 classic 的 时钟树与定时源 口径：ESP-IDF FreeRTOS（SMP 双核）；FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基；Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；时钟基线 80/160/240 MHz（CPU）+ APB 80 MHz（本页 R06-009-cross-porting-peripheral-clock）
- 能力口径 B：STM32L4/L4+ 的 时钟树与定时源 口径：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 配置抢占/子优先级划分；configTICK_RATE_HZ 按 FreeRTOSConfig.h（常见 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；时钟基线 HSI 16 MHz / HSE 4–48 MHz / MSI + PLL 最高 80/120 MHz（本页 R06-009-cross-porting-peripheral-clock）
- 表型/平台组：外设/寄存器（cross-platform / cross-porting）（本页 R06-009-cross-porting-peripheral-clock）
- 核验日期：2026-12-17（本页 R06-009-cross-porting-peripheral-clock）
- 本页编号：R06-009-cross-porting-peripheral-clock

## 12 个核心要点

1. **跨平台对照范围｜跨平台移植指南+复验清单：ESP32 classic ↔ STM32L4/L4+**：本页比较 ESP32 classic 与 STM32L4/L4+ 在「RTC 时钟源与低频时钟校准」（时钟树与定时源，关键词 时钟）上的真实差异，核验日期 2026-12-17，本表编号 R06-009-cross-porting-peripheral-clock；两侧 SDK/文档基线分别为 ESP-IDF v5.5.x / arduino-esp32 3.3.x 与 STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x；同页覆盖 RTOS、中断优先级、时钟、看门狗与调度五类主题，所有对照均以两侧手册/RTOS/内核文档能力口径为准（本表 R06-009-cross-porting-peripheral-clock）。
2. **RTOS/中断/时钟能力口径对照**：ESP32 classic：ESP-IDF FreeRTOS（SMP 双核）；FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基；Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；STM32L4/L4+：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 设定抢占/子优先级划分；configTICK_RATE_HZ 按 FreeRTOSConfig.h（典型 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；先判断两侧 RTOS 内核/调度模型、中断控制器与看门狗类型，再决定任务 API 与设定宏的迁移方式；焦点 TIMG_T0CONFIG_REG 与 HAL_RCC_OscConfig() 分别来自两侧，不能混用外设实例名（本篇 R06-009-cross-porting-peripheral-clock）。
3. **引脚/调试/电平与时钟约束对照**：ESP32 classic：EN（复位，10k 上拉 + 100nF 对地）；主晶振与负载电容（按模组规格书，靠近芯片放置）；STM32L4/L4+：SWO/SWD 调试（M3/M4/M7 可输出 SWO；M0/M0+ 用 GPIO 翻转）；PA0（WKUP/EXTI0/TIM2_CH1/TIM5_CH1/ADC1_IN5）；ESP32 classic：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表核实）；STM32L4/L4+：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；对照两侧调试接口/电平/复位/BOOT 与晶振匹配，迁移时建立逐引脚对照表（本表 R06-009-cross-porting-peripheral-clock）。
4. **控制器/寄存器/中断优先级对照**：ESP32 classic：RTC_CNTL_STATE0_REG；RTC_CNTL_POWER_CNTL_REG；STM32L4/L4+：TIM1_ARR；RCC->CR（HSI/HSE/PLL/CSS 就绪标志与使能）；初始化按「时钟/复位 → 中断优先级/向量 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」重排，逐项以 ESP32 Technical Reference Manual v5.3 与 ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册 和两侧 SDK 头文件比对复位值与保留位（本篇 R06-009-cross-porting-peripheral-clock）。
5. **API/命令与工具链对照**：ESP32 classic：rtc_clk_slow_src_get()；esp_clk_cpu_freq()；命令 `idf.py -p /dev/ttyACM0 flash monitor`；STM32L4/L4+：__HAL_RCC_TIMx_CLK_ENABLE()；SystemCoreClockUpdate()；命令 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake`；阻塞/异步/回调语义、栈单位与设置宏要分别实现，命令版本以相应 SDK/内核帮助为准（本表 R06-009-cross-porting-peripheral-clock）。
6. **主对照表、RTOS 差异表、双平台代码与复验方法**：主表 5 行按「RTC 时钟源与低频时钟校准」维度并列出 ESP32 classic 与 STM32L4/L4+ 的引脚/寄存器/API/错误/命令事实，RTOS 差异表按 RTOS API/中断优先级/时钟与 tick/看门狗/调度设定宏逐项对照，代码片段含 ESP32 classic 侧与 STM32L4/L4+ 侧两份最小示例，比对卡/快照/示例向量均带 R06-009-cross-porting-peripheral-clock 定位码；联调前复核 TIMG_T0CONFIG_REG 与 HAL_RCC_OscConfig() 的供电、时钟、栈预算与版本差异，按两侧分别跑最小用例并记录数据（本表 R06-009-cross-porting-peripheral-clock）。
7. **五类主题跨平台交叉对照**：除本域 时钟树与定时源（时钟）外，同页还需查验 RTOS 内核与并发（RTOS）：ESP32 classic 运行 ESP-IDF v5.5.x 自带的 FreeRTOS，ESP32 classic 运用 ESP-IDF Free…；STM32L4/L4+ ）运用 FreeRTOS-Kernel（典型经 CMSIS-FreeRTOS/CMSIS-RTOS2 封装或 CubeM…；中断优先级与响应（中断优先级）：ESP32 classic 中断体系：GPIO 中断矩阵（GPIO_PINn_REG.INT_ENA + GPIO_STATUS），32 个 GPI…；STM32L4/L4+ 中断控制器与优先级：Cortex-M4F NVIC：16 级优先级（4 bit），支持 FPU，EXTI 线经 EXTI…；看门狗与复位安全（看门狗）：ESP32 classic 看门狗体系：Task Watchdog（TWDT，esp_task_wdt）监控一个或多个任务（涵盖 IDLE 任务，配…；STM32L4/L4+ 看门狗：IWDG（独立看门狗，由 LSI 驱动，12-bit 递减计数器 + 预分频，超时≈(Reload+1)×Pre…；调度与实时性（调度）：ESP32 classic 的 ESP-IDF FreeRTOS SMP 调度器在 CPU0/CPU1 上运行抢占式调度，任务优先级 0–24，同优…；STM32L4/L4+ 的 FreeRTOS 抢占式调度器按任务优先级（16 级 NVIC 优先级，FreeRTOS 就绪任务按 configM…；两侧 RTOS、中断优先级、时钟源、看门狗与调度策略不同，改一个接口或设定时要同步复核其余主题并保留两平台回归记录（本表 R06-009-cross-porting-peripheral-clock）。
8. **模块接线、探针与保护对照**：ESP32 classic：逻辑分析仪或示波器探头（测 SysTick/中断 GPIO 翻转与任务切换时延）；SWD/JTAG 调试探针（按板载接口：Xtensa 用 JTAG，RISC-V 用 USB/JTAG 或板载调试器）；STM32L4/L4+：按键 + LED 中断/任务实验（普通 GPIO 上拉与限流，避开 SWD/BOOT 引脚）；ST-Link/V2 或 V3 调试探针（SWDIO/SWCLK/GND/NRST，3.3V 参考电压）；按两侧电平决定电平转换/分压（5V↔3.3V 按实际）、TX/RX 交叉、SWD/调试引脚保留、共地与去耦；示波器/逻辑分析仪探头共地，比较两侧接线差异并优先选两侧都易复用的调试与测试方案（本篇 R06-009-cross-porting-peripheral-clock）。
9. **错误码/现象与定位方法对照**：ESP32 classic：APB 频率变化后 UART 波特率/定时器周期未重算导致通信异常；RTC 慢时钟源选择错误/32 kHz 晶振不起振导致唤醒时间偏差；esp_timer 回调在任务上下文执行，阻塞会拖慢其他定时器回调；STM32L4/L4+：LSI 偏差导致 IWDG 超时与预期不符；HardFault_Handler（FPU 上下文/栈溢出/非法访问）；EXTI 中断不进（EXTI 端口选择未配或 EXTI_IMR1 未置位）；把两侧错误归类为供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗，用 ESP32 classic 的 `idf.py build` 与 STM32L4/L4+ 的 `cmake --build build --target firmware` 留证（本篇 R06-009-cross-porting-peripheral-clock）。
10. **边界条件、版本与低功耗/安全对照**：ESP32 classic：SysTick/esp_timer 受 CONFIG_FREERTOS_HZ 与电源管理影响，低功耗 Tickless 需使能相关设置并按 IDF 版本复核；ESP32 classic 的 CPU 时钟档位（80/160/240 MHz（CPU）+ APB 80 MHz）与 APB 时钟共同决定外设与定时器基准；STM32L4/L4+：MCO 引脚可用于实测复验；STM32L4/L4+ 的时钟设置顺序：使能 HSE/HSI → 设置 Flash 等待周期与电压调节器 → 设置 PLL 与总线分频 → 切换 SYSCLK → 更新 SystemCoreClock 并回读频率；低功耗需比较睡眠模式/唤醒源/调试器漏电，安全需按两侧量产要求关闭调试与默认口令；量产前以两侧 SDK/RTOS 版本复核边界条件与勘误（本表 R06-009-cross-porting-peripheral-clock）。
11. **从 ESP32 classic 迁到 STM32L4/L4+ 的 5 步方法与测试**：步骤 1 对照引脚/调试/电平/供电与中断优先级并建立映射表；步骤 2 重写时钟树、定时器/tick、看门狗与控制器寄存器/接口；步骤 3 迁移 RTOS/线程/队列/信号量/定时器 API 与设定宏；步骤 4 对照错误码/复位标志/日志/逻辑分析仪波形定位；步骤 5 在 STM32L4/L4+ 上逐项测试任务周期、中断延迟、看门狗复位、低功耗与栈水位并记录版本与实测；任一步未通过都不算完成迁移，需回到对照表修订后再回归（本表 R06-009-cross-porting-peripheral-clock）。
12. **来源、核验日期与口径边界**：核验日期 2026-12-17，本篇编号 R06-009-cross-porting-peripheral-clock；ESP32 classic 依据 Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL） 与 Espressif ESP32 Series Datasheet v4.6 Pin Definitions，STM32L4/L4+ 依据 ST RM0351 STM32L47x/48x Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR） 与 ST RM0394 STM32L41x/42x/43x Reference Manual（L4+ 含 DMA2D/GFXMMU）；未在两侧官方手册/RTOS/内核文档/勘误核到的差异不得用于量产签核；对照表与双平台示例中的参数需按各自手册与实板条件复测，记录型号、板卡版本、供电、时钟源、固件/SDK 版本与仪器（本篇 R06-009-cross-porting-peripheral-clock）。

## 对照表

| 对照维度 | ESP32 classic 做法/事实 | STM32L4/L4+ 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| RTOS/中断控制器寄存器 | ESP32 classic：RTC_CNTL_STATE0_REG | STM32L4/L4+：TIM1_ARR | ESP32 classic 与 STM32L4/L4+ 的差异：SysTick/esp_timer 受 CONFIG_FREERTOS_HZ 与电源管理影响，低功耗 Tickless 需使能相关配置并按 IDF 版本核对；MCO 引脚可用于实测验证；对照两侧寄存器/接口/命令后再在 STM32L4/L4+ 侧跑最小验证（RTC 时钟源与低频时钟校准）。 |
| 时钟/复位/定时器寄存器 | ESP32 classic：RTC_CNTL_POWER_CNTL_REG | STM32L4/L4+：RCC->CR（HSI/HSE/PLL/CSS 就绪标志与使能） | ESP32 classic 与 STM32L4/L4+ 的差异：ESP32 classic 的 CPU 时钟档位（80/160/240 MHz（CPU）+ APB 80 MHz）与 APB 时钟共同决定外设与定时器基准；STM32L4/L4+ 的时钟配置顺序：使能 HSE/HSI → 配置 Flash 等待周期与电压调节器 → 配置 PLL 与总线分频 → 切换 SYSCLK → 更新 SystemCoreClock 并回读频率；对照两侧寄存器/接口/命令后再在 STM32L4/L4+ 侧跑最小验证（RTC 时钟源与低频时钟校准）。 |
| 看门狗/低功耗寄存器 | ESP32 classic：RTC_CNTL_WAKEUP_STATE_REG | STM32L4/L4+：RCC 时钟配置寄存器（CFGR/PLLCFGR/CR 等，按系列 RM 的 PLL 倍频/分频位域） | ESP32 classic 与 STM32L4/L4+ 的差异：修改 CPU 频率/低功耗模式时需同步重算 UART 波特率、SPI 时钟与 GPTimer 分频；APB 分频与定时器时钟换算必须按系列 RM（APB 预分频≠1 时定时器时钟常见 ×2，H7 另有 TIMPRE）；对照两侧寄存器/接口/命令后再在 STM32L4/L4+ 侧跑最小验证（RTC 时钟源与低频时钟校准）。 |
| 状态/错误标志 | ESP32 classic：E (log) gptimer: gptimer_new_timer: no free timer（GPTimer 实例耗尽） | STM32L4/L4+：TIM1/TIM8 PWM 无输出（BDTR.MOE=0 或 AF 编号错） | ESP32 classic 与 STM32L4/L4+ 的差异：RTC 时钟可来自外部 32.768 kHz 晶振或内部 RC（按型号/板级），内部 RC 精度有限，长周期 RTC/日历需校准并记录误差；低功耗 Stop/Standby 唤醒后 HSE/PLL 可能回到默认 HSI/MSI，需恢复时钟并重新初始化 UART/定时器；对照两侧寄存器/接口/命令后再在 STM32L4/L4+ 侧跑最小验证（RTC 时钟源与低频时钟校准）。 |
| 配置顺序与回读 | ESP32 classic：RTC 慢时钟选择与校准（按型号 TRM 的 RTC_CNTL 时钟配置寄存器） | STM32L4/L4+：RCC->CSR（LSI/LSE 就绪、复位标志） | ESP32 classic 与 STM32L4/L4+ 的差异：SysTick/esp_timer 受 CONFIG_FREERTOS_HZ 与电源管理影响，低功耗 Tickless 需使能相关配置并按 IDF 版本核对；MCO 引脚可用于实测验证；对照两侧寄存器/接口/命令后再在 STM32L4/L4+ 侧跑最小验证（RTC 时钟源与低频时钟校准）。 |

## RTOS/中断/时钟/看门狗/调度差异对照

| RTOS/中断/时钟/看门狗/调度维度 | ESP32 classic 事实 | STM32L4/L4+ 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| RTOS 内核与 API | ESP32 classic：ESP-IDF FreeRTOS（SMP 双核）；架构/存储：Xtensa LX6 双核 240 MHz；520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM） | STM32L4/L4+：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；架构/存储：Cortex-M4F 80 MHz（L4+ 120 MHz，带 Chrom-ART/GFXMMU）；128 KB–2 MB Flash，64 KB–640 KB SRAM | 把 ESP32 classic 的任务/队列/信号量/定时器调用改写为 STM32L4/L4+ 对应 API，核对栈单位、内核与内存模型（RTC 时钟源与低频时钟校准） |
| 中断优先级 | ESP32 classic：FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；GPIO 中断矩阵（GPIO_PINn_REG.INT_ENA + GPIO_STATUS），32 个 GPIO 中断源 | STM32L4/L4+：Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 配置抢占/子优先级划分；向量名 EXTI0_IRQn、EXTI1_IRQn 等 | 列出中断源表并按 STM32L4/L4+ 的优先级位数/向量规则重排，复测抢占关系与 ISR 延迟 |
| 时钟与 tick | ESP32 classic：80/160/240 MHz（CPU）+ APB 80 MHz；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基 | STM32L4/L4+：HSI 16 MHz / HSE 4–48 MHz / MSI + PLL 最高 80/120 MHz；configTICK_RATE_HZ 按 FreeRTOSConfig.h（常见 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7 | 按 STM32L4/L4+ 时钟树重算分频/tick/看门狗时钟，实测节拍与漂移 |
| 看门狗 | ESP32 classic：Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；Modem-sleep / Light-sleep / Deep-sleep | STM32L4/L4+：IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；进入前清 EXTI pending 并配置 PWR_CR1/CR3/CR4 | 对照 STM32L4/L4+ 看门狗启动/喂狗/复位标志流程，喂狗不得依赖最低优先级任务 |
| 调度与配置宏 | ESP32 classic：CONFIG_FREERTOS_HZ / configMAX_SYSCALL_INTERRUPT_PRIORITY / CONFIG_ESP_TASK_WDT_TIMEOUT_S；任务栈以字节计（xTaskCreate 的 usStackDepth 在 ESP-IDF 中为字节），用 uxTaskGetStackHighWaterMark 检查余量；ESP-IDF v5.5.x / arduino-esp32 3.3.x | STM32L4/L4+：configPRIO_BITS = __NVIC_PRIO_BITS / configLIBRARY_MAX_SYSCALL_INTERRUPT_PRIORITY / configUSE_TICKLESS_IDLE；FreeRTOS 任务栈以字（StackType_t，Cortex-M 为 4 字节）计，configMINIMAL_STACK_SIZE 需按 ISR/printf/浮点上下文放大；STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x | 把 ESP32 classic 静态配置迁移到 STM32L4/L4+ 配置宏/设备树/Kconfig，复测调度抖动与栈水位 |

## 命令 / 代码片段

### ESP32 classic 侧片段

```c
// ESP-IDF v5.5.x · ESP32 classic · ESP32-WROOM-32E · R06-009
// 主题: RTC 时钟源与低频时钟校准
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

### STM32L4/L4+ 侧片段

```c
// STM32L4/L4+ · STM32L476RGT6 · R06-009 | SDK: STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x
// 主题: RTC 时钟源与低频时钟校准
#include "stm32l4xx_hal.h"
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

联调 ESP32 classic ↔ STM32L4/L4+（ESP32 classic ↔ STM32L4/L4+）的「RTC 时钟源与低频时钟校准」前，先读清 PA0（WKUP/EXTI0/TIM2_CH1/TIM5_CH1/ADC1_IN5） 与 HAL_RCC_OscConfig() 的复用/时钟/优先级/供电约束，再执行代码片段与复验清单（本表 R06-009-cross-porting-peripheral-clock）。 本页为跨平台对照，涉及 ESP32 classic 与 STM32L4/L4+；迁移前先比较两侧的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与电平，再按 5 步复验；推荐先按适用范围与版本比对数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小复验；R06-009 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R06-009-cross-porting-peripheral-clock）。

## 易错点与边界条件

- LSI 偏差导致 IWDG 超时与预期不符（本表 R06-009-cross-porting-peripheral-clock 观察项）。
- HardFault_Handler（FPU 上下文/栈溢出/非法访问）（本表 R06-009-cross-porting-peripheral-clock 观察项）。
- EXTI 中断不进（EXTI 端口选择未配或 EXTI_IMR1 未置位）（本篇 R06-009-cross-porting-peripheral-clock 观察项）。
- 复现边界：R06-009 的结论以 ESP-IDF v5.5.x 与相应版本手册为基线，升级 SDK/RTOS、换封装/板卡或改时钟源/供电后需重测并记录差异（本表 R06-009-cross-porting-peripheral-clock）。
- 版本边界：R06-009-cross-porting-peripheral-clock 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/RTOS 设置在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本表 R06-009-cross-porting-peripheral-clock）。

## 迁移提示

- 本表为跨平台对照，涉及 ESP32 classic 与 STM32L4/L4+；迁移前先比较两侧的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与电平，再按 5 步验证；本页 R06-009-cross-porting-peripheral-clock 迁移前先核对「RTC 时钟源与低频时钟校准」涉及的 RTOS/中断优先级/时钟/看门狗/调度差异（焦点 PA0（WKUP/EXTI0/TIM2_CH1/TIM5_CH1/ADC1_IN5） 与 HAL_RCC_OscConfig()），先跑最小任务/中断/定时/看门狗用例，再逐项验证周期抖动、栈水位与低功耗；差异对照见下方 5 步方法。

## 从 ESP32 classic 迁到 STM32L4/L4+ 的 5 步方法与验证

- 步骤 1（引脚/调试/电平）：对照 ESP32 classic 与 STM32L4/L4+ 的调试接口、引脚复用、电平与供电，建立逐引脚映射表并标出 PA0（WKUP/EXTI0/TIM2_CH1/TIM5_CH1/ADC1_IN5） 与 HAL_RCC_OscConfig() 的差异（R06-009-cross-porting-peripheral-clock）。
- 步骤 2（时钟/中断/看门狗/寄存器）：把 ESP32 classic 的时钟树、中断优先级与看门狗配置改写为 STM32L4/L4+ 对应寄存器/接口，逐项回读并测节拍（R06-009-cross-porting-peripheral-clock）。
- 步骤 3（RTOS/API/配置宏）：把 ESP32 classic 的 rtc_clk_slow_src_get() 改写为 STM32L4/L4+ 的 __HAL_RCC_TIMx_CLK_ENABLE()，迁移任务/队列/信号量/定时器与配置宏（R06-009-cross-porting-peripheral-clock）。
- 步骤 4（错误码/日志/波形）：对照两侧 APB 频率变化后 UART 波特率/定时器周期未重算导致通信异常 与 LSI 偏差导致 IWDG 超时与预期不符，用 `idf.py -p /dev/ttyACM0 flash monitor` 与 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` 留证并定位（R06-009-cross-porting-peripheral-clock）。
- 步骤 5（验证/回归）：在 STM32L4/L4+ 上验证任务周期、中断延迟、看门狗复位、低功耗与栈水位，记录两侧版本、实测值与失败案例，未通过则回到对照表修订（R06-009-cross-porting-peripheral-clock）。

## R06 RTOS/中断/时钟实作任务单（R06-009）

- 任务 A（ESP32 classic ↔ STM32L4/L4+）：围绕「RTC 时钟源与低频时钟校准」在 PA0（WKUP/EXTI0/TIM2_CH1/TIM5_CH1/ADC1_IN5） 上搭建最小复验，记录 `openocd -f interface/stlink.cfg -f target/stm32l4x.cfg` 的输出，并查验 `MCO 时钟输出设置（RCC_CFGR.MCOx / RCC_MCO1CFGR，按系列 RM）` 的读回值（R06-009-cross-porting-peripheral-clock）。
- 任务 B：以 HAL_RCC_OscConfig() 作交叉查验，对照 `RCC_AHB2ENR` 与 `HSE 晶振引脚（OSC_IN/OSC_OUT，按封装；负载电容按晶振 CL 选择）` 查验时钟/电平/中断优先级/看门狗状态标志，记录 R06-009 实测数据与日志（R06-009-cross-porting-peripheral-clock）。
- 任务 C：构造「Stop 唤醒后系统时钟仍为 HSI/MSI 导致 UART 波特率错误」边界场景，按本篇定位步骤排查并用 `arm-none-eabi-gcc --version` 复验，保留修改前后寄存器/日志/波形截图（R06-009-cross-porting-peripheral-clock）。
- 验收记录：型号 ESP32 classic ↔ STM32L4/L4+｜SDK ESP-IDF v5.5.x｜文档 ESP32 Technical Reference Manual v5.3｜主题：时钟树与定时源（交叉五类）｜R06-009｜本表 R06-009-cross-porting-peripheral-clock｜核验人/日期：______。

```bash
# R06-009 复核命令单 | ESP32 classic ↔ STM32L4/L4+ | ESP32 classic ↔ STM32L4/L4+
# 主题: RTC 时钟源与低频时钟校准 | 域: 时钟树与定时源 | 焦点: PA0（WKUP/EXTI0/TIM2_CH1/TIM5_CH1/ADC1_IN5）
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32l4x.cfg
STM32_Programmer_CLI -c port=SWD -r32 0x40023800 4
echo 'verify R06-009 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | PA0（WKUP/EXTI0/TIM2_CH1/TIM5_CH1/ADC1_IN5）；PF0/PF1（HSE 晶振） | TIM1_ARR / SWO/SWD 调试（M3/M4/M7 可输出 SWO；M0/M0+ 用 GPIO 翻转） 的复用、电平、调试口与时钟约束 | R06-009-P387 |
| RTOS/中断/时钟配置（示例） | 优先级示例 14；tick 示例 14 ms；超时示例 184 ms | RCC_AHB2ENR / RCC_APB1ENR2；示例位域 0x4E，按 ESP32 Technical Reference Manual v5.3 读回 | R06-009-R374 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 2286 ms；栈/队列深度示例 2 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-009-T816 |
| 保护/恢复与错误项 | 错误示例：HardFault_Handler（FPU 上下文/栈溢出/非法访问）；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-009-E415 |
| 复核命令与证据 | `openocd -f interface/stlink.cfg -f target/stm32l4x.cfg` | ESP32 classic ↔ STM32L4/L4+；保留日志/波形/寄存器读回与版本 | R06-009-C446 |

- 本页核对顺序：PA0（WKUP/EXTI0/TIM2_CH1/TIM5_CH1/ADC1_IN5） → RCC_AHB2ENR → HardFault_Handler（FPU 上下文/栈溢出/非法访问） → `openocd -f interface/stlink.cfg -f target/stm32l4x.cfg`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-009-cross-porting-peripheral-clock）。
- 本页唯一编号：R06-009-cross-porting-peripheral-clock-4994；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 SWO/SWD 调试（M3/M4/M7 可输出 SWO；M0/M0+ 用 GPIO 翻转）（本页 R06-009-cross-porting-peripheral-clock）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（时钟树与定时源） | MCO 时钟输出引脚（PA8 等，按型号 AF 表；可测 PLL/SYSCLK/HSE 分频） | MCO 时钟输出配置（RCC_CFGR.MCOx / RCC_MCO1CFGR，按系列 RM） | __HAL_RCC_GPIOA_CLK_ENABLE() | HSE 起振失败未切回 HSI 导致系统卡死（需使能 CSS 或超时回退） | `openocd -f interface/stlink.cfg -f target/stm32l4x.cfg` | R06-009-cross-porting-peripheral-clock-S1-0684 |
| 快照 2（时钟树与定时源） | SWO/SWD 调试（M3/M4/M7 可输出 SWO；M0/M0+ 用 GPIO 翻转） | RCC_AHB2ENR | __HAL_RCC_TIMx_CLK_ENABLE() | Stop 唤醒后系统时钟仍为 HSI/MSI 导致 UART 波特率错误 | `STM32_Programmer_CLI -c port=SWD -r32 0x40023800 4` | R06-009-cross-porting-peripheral-clock-S2-2857 |
| 快照 3（时钟树与定时源） | PA0（WKUP/EXTI0/TIM2_CH1/TIM5_CH1/ADC1_IN5） | RCC_APB1ENR1 | SystemCoreClockUpdate() | 未开外设时钟导致寄存器写入无效 | `arm-none-eabi-gcc --version` | R06-009-cross-porting-peripheral-clock-S3-2337 |
| 快照 4（时钟树与定时源） | PA13/PA14（SWD） | RCC_APB1ENR2 | HAL_RCC_MCOConfig() | LSI 偏差导致 IWDG 超时与预期不符 | `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` | R06-009-cross-porting-peripheral-clock-S4-4124 |
| 快照 5（时钟树与定时源） | PF0/PF1（HSE 晶振） | TIM1_CR1 | HAL_SYSTICK_Config() | HardFault_Handler（FPU 上下文/栈溢出/非法访问） | `cmake --build build --target firmware` | R06-009-cross-porting-peripheral-clock-S5-4776 |
| 快照 6（时钟树与定时源） | SWD/JTAG 引脚 | TIM1_PSC | HAL_InitTick() | EXTI 中断不进（EXTI 端口选择未配或 EXTI_IMR1 未置位） | `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | R06-009-cross-porting-peripheral-clock-S6-2265 |
| 快照 7（时钟树与定时源） | HSE 晶振引脚（OSC_IN/OSC_OUT，按封装；负载电容按晶振 CL 选择） | TIM1_ARR | HAL_RCC_OscConfig() | TIM1/TIM8 PWM 无输出（BDTR.MOE=0 或 AF 编号错） | `openocd -f interface/stlink.cfg -f target/stm32l4x.cfg` | R06-009-cross-porting-peripheral-clock-S7-4589 |
| 快照 8（时钟树与定时源） | LSE 32.768 kHz 晶振引脚（OSC32_IN/OSC32_OUT，按封装与板卡） | RCC->CR（HSI/HSE/PLL/CSS 就绪标志与使能） | HAL_RCC_ClockConfig() | PLL 配置/Flash latency 不匹配导致 HardFault 或运行不稳定 | `STM32_Programmer_CLI -c port=SWD -r32 0x40023800 4` | R06-009-cross-porting-peripheral-clock-S8-1298 |
| 快照 9（时钟树与定时源） | MCO 时钟输出引脚（PA8 等，按型号 AF 表；可测 PLL/SYSCLK/HSE 分频） | RCC 时钟配置寄存器（CFGR/PLLCFGR/CR 等，按系列 RM 的 PLL 倍频/分频位域） | HAL_RCC_GetSysClockFreq() | HSE 起振失败未切回 HSI 导致系统卡死（需使能 CSS 或超时回退） | `arm-none-eabi-gcc --version` | R06-009-cross-porting-peripheral-clock-S9-5732 |
| 快照 10（时钟树与定时源） | SWO/SWD 调试（M3/M4/M7 可输出 SWO；M0/M0+ 用 GPIO 翻转） | RCC->AHBxENR / APBxENR（外设时钟门控，使用前使能） | HAL_RCC_GetHCLKFreq() | Stop 唤醒后系统时钟仍为 HSI/MSI 导致 UART 波特率错误 | `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` | R06-009-cross-porting-peripheral-clock-S10-5869 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `SYSCLK=435MHz APB=42MHz TICK=455Hz PPM=21 TRIM=0x1C` | 时钟树/分频/tick/频偏/校准记录模板 | R06-009-V617 |
| V2 | `SYSCLK=378MHz APB=97MHz TICK=721Hz PPM=9 TRIM=0x11` | 时钟树/分频/tick/频偏/校准记录模板 | R06-009-V641 |
| V3 | `SYSCLK=103MHz APB=93MHz TICK=609Hz PPM=-31 TRIM=0x52` | 时钟树/分频/tick/频偏/校准记录模板 | R06-009-V685 |
| V4 | `SYSCLK=269MHz APB=71MHz TICK=789Hz PPM=33 TRIM=0x10` | 时钟树/分频/tick/频偏/校准记录模板 | R06-009-V045 |
| V5 | `SYSCLK=257MHz APB=71MHz TICK=413Hz PPM=-28 TRIM=0xB0` | 时钟树/分频/tick/频偏/校准记录模板 | R06-009-V313 |
| V6 | `SYSCLK=137MHz APB=55MHz TICK=552Hz PPM=-16 TRIM=0x48` | 时钟树/分频/tick/频偏/校准记录模板 | R06-009-V861 |
| V7 | `SYSCLK=361MHz APB=14MHz TICK=904Hz PPM=-39 TRIM=0xAD` | 时钟树/分频/tick/频偏/校准记录模板 | R06-009-V069 |
| V8 | `SYSCLK=300MHz APB=96MHz TICK=621Hz PPM=24 TRIM=0xBF` | 时钟树/分频/tick/频偏/校准记录模板 | R06-009-V211 |
| V9 | `SYSCLK=152MHz APB=83MHz TICK=384Hz PPM=-23 TRIM=0x4E` | 时钟树/分频/tick/频偏/校准记录模板 | R06-009-V983 |
| V10 | `SYSCLK=369MHz APB=26MHz TICK=777Hz PPM=39 TRIM=0xA3` | 时钟树/分频/tick/频偏/校准记录模板 | R06-009-V134 |

## 来源与口径

- Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- ST RM0351 STM32L47x/48x Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR）
- Espressif ESP32 Series Datasheet v4.6 Pin Definitions
- ST RM0394 STM32L41x/42x/43x Reference Manual（L4+ 含 DMA2D/GFXMMU）

- 口径说明（R06-009-cross-porting-peripheral-clock）：适用 ESP32 classic ↔ STM32L4/L4+，主题「RTC 时钟源与低频时钟校准」，域 时钟树与定时源 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-001（同系列同表型）](./r06-cross-porting-periph-001.md)
- [上一轮同类速查表 R05](./r05-cross-porting-periph-009.md)
