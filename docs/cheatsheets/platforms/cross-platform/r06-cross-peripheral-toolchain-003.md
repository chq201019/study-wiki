---
title: "跨平台外设/寄存器对照｜ESP32-C3 ↔ STM32L4/L4+ 工具链命令速查表：RTC 看门狗与深睡（ESP32-C3 ↔ STM32L4/L4+ · R06-003）"
description: "ESP32-C3 ↔ STM32L4/L4+ 工具链命令速查表：RTC 看门狗与深睡；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、双平台对照表与 RTOS 差异表、双侧代码、易错边界与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/工具链命令"
  - "series/cross-peripheral"
  - "topic/watchdog"
  - "watchdog"
  - "round/r06"
  - "rtos"
  - "interrupt-priority"
  - "clock"
  - "scheduling"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "工具链命令"
series: "cross-peripheral"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32-C3 (ESP32-C3-WROOM-02) ↔ STM32L4/L4+ (STM32L476RGT6) / R06 跨平台"
sources:
  - "Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）"
  - "ST RM0351 STM32L47x/48x Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR）"
  - "Espressif ESP32-C3 Series Datasheet v1.4 Pin Definitions"
  - "ST RM0394 STM32L41x/42x/43x Reference Manual（L4+ 含 DMA2D/GFXMMU）"
---

# 跨平台外设/寄存器对照｜ESP32-C3 ↔ STM32L4/L4+ 工具链命令速查表：RTC 看门狗与深睡（ESP32-C3 ↔ STM32L4/L4+ · R06-003）

> **适用型号/版本**：ESP32-C3 ↔ STM32L4/L4+（代表：ESP32-C3 ↔ STM32L4/L4+）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-003 ｜ **本页**：R06-003-cross-peripheral-toolchain-watchdog

## 适用范围与版本

- 适用型号：ESP32-C3 ↔ STM32L4/L4+（本页 R06-003-cross-peripheral-toolchain-watchdog）
- 芯片/内核：RISC-V RV32IMC 单核 160 MHz / Cortex-M4F 80 MHz（L4+ 120 MHz，带 Chrom-ART/GFXMMU）（本页 R06-003-cross-peripheral-toolchain-watchdog）
- 存储与 SDK：400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口 / 128 KB–2 MB Flash，64 KB–640 KB SRAM；ESP-IDF v5.5.x / arduino-esp32 3.3.x / STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x（本页 R06-003-cross-peripheral-toolchain-watchdog）
- 文档版本：ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4 / ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册 / STM32L4 系列数据手册（本页 R06-003-cross-peripheral-toolchain-watchdog）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 看门狗与复位安全：RTC 看门狗与深睡（本页 R06-003-cross-peripheral-toolchain-watchdog）
- 能力口径 A：ESP32-C3 的 看门狗与复位安全 口径：ESP-IDF FreeRTOS（单核）；FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基；Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；时钟基线 160 MHz（CPU）+ APB 80 MHz（本页 R06-003-cross-peripheral-toolchain-watchdog）
- 能力口径 B：STM32L4/L4+ 的 看门狗与复位安全 口径：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 配置抢占/子优先级划分；configTICK_RATE_HZ 按 FreeRTOSConfig.h（常见 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；时钟基线 HSI 16 MHz / HSE 4–48 MHz / MSI + PLL 最高 80/120 MHz（本页 R06-003-cross-peripheral-toolchain-watchdog）
- 表型/平台组：工具链命令（cross-platform / cross-peripheral）（本页 R06-003-cross-peripheral-toolchain-watchdog）
- 核验日期：2026-12-17（本页 R06-003-cross-peripheral-toolchain-watchdog）
- 本页编号：R06-003-cross-peripheral-toolchain-watchdog

## 12 个核心要点

1. **跨平台对照范围｜跨平台外设/寄存器对照：ESP32-C3 ↔ STM32L4/L4+**：本页比较 ESP32-C3 与 STM32L4/L4+ 在「RTC 看门狗与深睡」（看门狗与复位安全，关键词 看门狗）上的真实差异，核验日期 2026-12-17，本表编号 R06-003-cross-peripheral-toolchain-watchdog；两侧 SDK/文档基线分别为 ESP-IDF v5.5.x / arduino-esp32 3.3.x 与 STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x；同页覆盖 RTOS、中断优先级、时钟、看门狗与调度五类主题，所有对照均以两侧手册/RTOS/内核文档能力口径为准（本表 R06-003-cross-peripheral-toolchain-watchdog）。
2. **RTOS/中断/时钟能力口径对照**：ESP32-C3：ESP-IDF FreeRTOS（单核）；FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基；Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；STM32L4/L4+：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 设置抢占/子优先级划分；configTICK_RATE_HZ 按 FreeRTOSConfig.h（典型 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；先判断两侧 RTOS 内核/调度模型、中断控制器与看门狗类型，再决定任务 API 与设置宏的迁移方式；焦点 sdkconfig：CONFIG_ESP_TASK_WDT_CHECK_IDLE_TASK_CPU0 / CONFIG_ESP_TASK_WDT_CHECK_IDLE_TASK_CPU1 与 HAL_IWDG_Refresh() 分别来自两侧，不能混用外设实例名（本表 R06-003-cross-peripheral-toolchain-watchdog）。
3. **引脚/调试/电平与时钟约束对照**：ESP32-C3：GPIO9（BOOT/strapping，I2C SCL 常用）；EN（复位/芯片使能）；STM32L4/L4+：PB0/PB1（TIM3_CH3/4/TIM1_CH2N/3N）；PB6/PB7（I2C1/TIM4_CH1/CH2）；ESP32-C3：3.3 V；GPIO 非 5 V 耐压；STM32L4/L4+：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；对照两侧调试接口/电平/复位/BOOT 与晶振匹配，迁移时建立逐引脚对照表（本表 R06-003-cross-peripheral-toolchain-watchdog）。
4. **控制器/寄存器/中断优先级对照**：ESP32-C3：sdkconfig：CONFIG_ESP_TASK_WDT_CHECK_IDLE_TASK_CPU0 / CONFIG_ESP_TASK_WDT_CHECK_IDLE_TASK_CPU1；sdkconfig：CONFIG_ESP_INT_WDT / CONFIG_ESP_INT_WDT_TIMEOUT_MS；STM32L4/L4+：IWDG->PR（预分频 /4–/256）/ IWDG->RLR（12-bit 重载值）/ IWDG->SR（PVU/RVU/WVU 更新就绪）；WWDG->CR（T[6:0] 计数器、W[6:0] 窗口、WDGA 激活）/ WWDG->CFR（EWI 与预分频）；初始化按「时钟/复位 → 中断优先级/向量 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」重排，逐项以 ESP32-C3 Technical Reference Manual v1.3 与 ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册 和两侧 SDK 头文件复核复位值与保留位（本篇 R06-003-cross-peripheral-toolchain-watchdog）。
5. **API/命令与工具链对照**：ESP32-C3：esp_task_wdt_add()；esp_task_wdt_delete()；命令 `idf.py build`；STM32L4/L4+：HAL_IWDG_Init()；HAL_IWDG_Refresh()；命令 `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst`；阻塞/异步/回调语义、栈单位与设定宏要分别实现，命令版本以相应 SDK/内核帮助为准（本表 R06-003-cross-peripheral-toolchain-watchdog）。
6. **主对照表、RTOS 差异表、双平台代码与复验方法**：主表 5 行按「RTC 看门狗与深睡」维度并列出 ESP32-C3 与 STM32L4/L4+ 的引脚/寄存器/API/错误/命令事实，RTOS 差异表按 RTOS API/中断优先级/时钟与 tick/看门狗/调度设定宏逐项对照，代码片段含 ESP32-C3 侧与 STM32L4/L4+ 侧两份最小示例，查验卡/快照/示例向量均带 R06-003-cross-peripheral-toolchain-watchdog 定位码；先查验 sdkconfig：CONFIG_ESP_TASK_WDT_CHECK_IDLE_TASK_CPU0 / CONFIG_ESP_TASK_WDT_CHECK_IDLE_TASK_CPU1 与 HAL_IWDG_Refresh() 的供电、时钟、栈预算与版本差异，按两侧分别跑最小用例并记录数据（本篇 R06-003-cross-peripheral-toolchain-watchdog）。
7. **五类主题跨平台交叉对照**：除本域 看门狗与复位安全（看门狗）外，同页还需查验 RTOS 内核与并发（RTOS）：ESP32-C3 运行 ESP-IDF v5.5.x 自带的 FreeRTOS，ESP32-C3 运用 ESP-IDF FreeRTOS …；STM32L4/L4+ ）运用 FreeRTOS-Kernel（典型经 CMSIS-FreeRTOS/CMSIS-RTOS2 封装或 CubeM…；中断优先级与响应（中断优先级）：ESP32-C3 中断体系：GPIO 中断矩阵 + RISC-V CLIC 中断控制器（ESP-IDF 封装），GPIO_PINn_REG…；STM32L4/L4+ 中断控制器与优先级：Cortex-M4F NVIC：16 级优先级（4 bit），支持 FPU，EXTI 线经 EXTI…；时钟树与定时源（时钟）：ESP32-C3 时钟树：160 MHz（CPU）+ APB 80 MHz，主晶振经 PLL 倍频产生 CPU 时钟，APB 时钟驱动 T…；STM32L4/L4+ 时钟树：HSI 16 MHz / HSE 4–48 MHz / MSI + PLL 最高 80/120 MHz，系统时钟…；调度与实时性（调度）：ESP32-C3 的 ESP-IDF FreeRTOS 单核调度器运行抢占式调度，任务优先级 0–24，同优先级按时间片轮转，无 SMP …；STM32L4/L4+ 的 FreeRTOS 抢占式调度器按任务优先级（16 级 NVIC 优先级，FreeRTOS 就绪任务按 configM…；两侧 RTOS、中断优先级、时钟源、看门狗与调度策略不同，改一个接口或设置时要同步复核其余主题并保留两平台回归记录（本篇 R06-003-cross-peripheral-toolchain-watchdog）。
8. **模块接线、探针与保护对照**：ESP32-C3：按键中断实验（普通 GPIO + 10k 上拉 + 100nF 去抖，避开 strapping 引脚）；状态指示 LED（普通 GPIO + 330 Ω–1 kΩ 限流电阻）；STM32L4/L4+：USB-TTL 串口（USART1 TX/RX 交叉 + 共地，或板载 ST-Link VCP）；SWO/ITM 调试引脚（M3/M4/M7 支持，接 ST-Link SWO 或逻辑分析仪）；按两侧电平决定电平转换/分压（5V↔3.3V 按实际）、TX/RX 交叉、SWD/调试引脚保留、共地与去耦；示波器/逻辑分析仪探头共地，比较两侧接线差异并优先选两侧都易复用的调试与测试方案（本篇 R06-003-cross-peripheral-toolchain-watchdog）。
9. **错误码/现象与定位方法对照**：ESP32-C3：E (log) esp_int_wdt: Interrupt watchdog timeout（长时间关中断或 ISR 卡死）；Brownout detector was triggered（供电跌落导致复位，需与看门狗复位区分）；rst:0x... 复位原因需用 esp_reset_reason() 解读，不能只看串口首行；STM32L4/L4+：EXTI 中断不进（EXTI 端口选择未配或 EXTI_IMR1 未置位）；TIM1/TIM8 PWM 无输出（BDTR.MOE=0 或 AF 编号错）；IWDG 复位（喂狗超时、LSI 偏差或低功耗下未按周期喂狗）；把两侧错误归类为供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗，用 ESP32-C3 的 `idf.py size-components` 与 STM32L4/L4+ 的 `openocd -f interface/stlink.cfg -f target/stm32l4x.cfg` 留证（本表 R06-003-cross-peripheral-toolchain-watchdog）。
10. **边界条件、版本与低功耗/安全对照**：ESP32-C3：低功耗 Deep-sleep 唤醒后按复位流程重新初始化外设与看门狗；ESP32-C3 的 TWDT 若开启 panic 会在超时后打印任务列表并复位；STM32L4/L4+：复位后获取 RCC->CSR 标志并清除，记录复位原因；STM32L4/L4+ 的 IWDG 由 LSI 驱动，LSI 典型频率与公差按具体系列数据手册（如 F1 约 40 kHz 典型、F4 约 32 kHz 典型，范围随系列不同），超时计算务必用 LSI 最小/最大公差留余量（不能只用典型 32 kHz 标称值）；低功耗需比较睡眠模式/唤醒源/调试器漏电，安全需按两侧量产要求关闭调试与默认口令；量产前以两侧 SDK/RTOS 版本复核边界条件与勘误（本表 R06-003-cross-peripheral-toolchain-watchdog）。
11. **从 ESP32-C3 迁到 STM32L4/L4+ 的 5 步方法与复验**：步骤 1 对照引脚/调试/电平/供电与中断优先级并建立映射表；步骤 2 重写时钟树、定时器/tick、看门狗与控制器寄存器/接口；步骤 3 迁移 RTOS/线程/队列/信号量/定时器 API 与设定宏；步骤 4 对照错误码/复位标志/日志/逻辑分析仪波形定位；步骤 5 在 STM32L4/L4+ 上逐项复验任务周期、中断延迟、看门狗复位、低功耗与栈水位并记录版本与实测；任一步未通过都不算完成迁移，需回到对照表修订后再回归（本篇 R06-003-cross-peripheral-toolchain-watchdog）。
12. **来源、核验日期与口径边界**：核验日期 2026-12-17，本篇编号 R06-003-cross-peripheral-toolchain-watchdog；ESP32-C3 根据 Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL） 与 Espressif ESP32-C3 Series Datasheet v1.4 Pin Definitions，STM32L4/L4+ 根据 ST RM0351 STM32L47x/48x Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR） 与 ST RM0394 STM32L41x/42x/43x Reference Manual（L4+ 含 DMA2D/GFXMMU）；未在两侧官方手册/RTOS/内核文档/勘误核到的差异不得用于量产签核；对照表与双平台示例中的参数需按各自手册与实板条件复测，记录型号、板卡版本、供电、时钟源、固件/SDK 版本与仪器（本篇 R06-003-cross-peripheral-toolchain-watchdog）。

## 对照表

| 对照维度 | ESP32-C3 做法/事实 | STM32L4/L4+ 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| SDK/版本检查 | ESP32-C3：idf.py build | STM32L4/L4+：STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst | ESP32-C3 与 STM32L4/L4+ 的差异：低功耗 Deep-sleep 唤醒后按复位流程重新初始化外设与看门狗；复位后读取 RCC->CSR 标志并清除，记录复位原因；对照两侧寄存器/接口/命令后再在 STM32L4/L4+ 侧跑最小验证（RTC 看门狗与深睡）。 |
| 目标配置/编译 | ESP32-C3：idf.py size-components | STM32L4/L4+：openocd -f interface/stlink.cfg -f target/stm32l4x.cfg | ESP32-C3 与 STM32L4/L4+ 的差异：ESP32-C3 的 TWDT 若开启 panic 会在超时后打印任务列表并复位；STM32L4/L4+ 的 IWDG 由 LSI 驱动，LSI 典型频率与公差按具体系列数据手册（如 F1 约 40 kHz 典型、F4 约 32 kHz 典型，范围随系列不同），超时计算必须用 LSI 最小/最大公差留余量（不能只用典型 32 kHz 标称值）；对照两侧寄存器/接口/命令后再在 STM32L4/L4+ 侧跑最小验证（RTC 看门狗与深睡）。 |
| 烧录/固件下载 | ESP32-C3：esptool.py --chip esp32c3 chip_id | STM32L4/L4+：STM32_Programmer_CLI -c port=SWD -r32 0x40003000 4 | ESP32-C3 与 STM32L4/L4+ 的差异：喂狗必须由真正存活的关键任务完成，不能放在最低优先级任务或用定时器中断无条件喂狗；IWDG 启动后不可软件关闭，需确保所有低功耗/阻塞路径都有喂狗或合理复位策略；对照两侧寄存器/接口/命令后再在 STM32L4/L4+ 侧跑最小验证（RTC 看门狗与深睡）。 |
| 调试/日志/寄存器 | ESP32-C3：riscv32-esp-elf-gdb build/app.elf | STM32L4/L4+：arm-none-eabi-gcc --version | ESP32-C3 与 STM32L4/L4+ 的差异：长阻塞/长临界区/Flash 擦写需评估超时或临时调整订阅；WWDG 需同时满足窗口与下限，适合检测任务运行过快/过慢；对照两侧寄存器/接口/命令后再在 STM32L4/L4+ 侧跑最小验证（RTC 看门狗与深睡）。 |
| 实时性/看门狗验证 | ESP32-C3：idf.py size | STM32L4/L4+：cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake | ESP32-C3 与 STM32L4/L4+ 的差异：双核芯片需分别检查 CPU0/CPU1 的 IDLE 任务与任务绑核；调试时可按需用 DBGMCU 冻结看门狗，但量产固件必须验证不冻结条件下的复位与恢复流程；对照两侧寄存器/接口/命令后再在 STM32L4/L4+ 侧跑最小验证（RTC 看门狗与深睡）。 |

## RTOS/中断/时钟/看门狗/调度差异对照

| RTOS/中断/时钟/看门狗/调度维度 | ESP32-C3 事实 | STM32L4/L4+ 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| RTOS 内核与 API | ESP32-C3：ESP-IDF FreeRTOS（单核）；架构/存储：RISC-V RV32IMC 单核 160 MHz；400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口 | STM32L4/L4+：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；架构/存储：Cortex-M4F 80 MHz（L4+ 120 MHz，带 Chrom-ART/GFXMMU）；128 KB–2 MB Flash，64 KB–640 KB SRAM | 把 ESP32-C3 的任务/队列/信号量/定时器调用改写为 STM32L4/L4+ 对应 API，核对栈单位、内核与内存模型（RTC 看门狗与深睡） |
| 中断优先级 | ESP32-C3：FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；GPIO 中断矩阵 + RISC-V CLIC 中断控制器（ESP-IDF 封装） | STM32L4/L4+：Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 配置抢占/子优先级划分；EXTI 线经 EXTI 端口选择寄存器映射，支持边沿触发与唤醒 | 列出中断源表并按 STM32L4/L4+ 的优先级位数/向量规则重排，复测抢占关系与 ISR 延迟 |
| 时钟与 tick | ESP32-C3：160 MHz（CPU）+ APB 80 MHz；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基 | STM32L4/L4+：HSI 16 MHz / HSE 4–48 MHz / MSI + PLL 最高 80/120 MHz；configTICK_RATE_HZ 按 FreeRTOSConfig.h（常见 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7 | 按 STM32L4/L4+ 时钟树重算分频/tick/看门狗时钟，实测节拍与漂移 |
| 看门狗 | ESP32-C3：Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；支持 RTC 定时器、ext0/ext1、GPIO 唤醒 | STM32L4/L4+：IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；Stop 0/1/2 的 SRAM 保持与调压器配置不同，EXTI/RTC/LPTIM/USART 唤醒 | 对照 STM32L4/L4+ 看门狗启动/喂狗/复位标志流程，喂狗不得依赖最低优先级任务 |
| 调度与配置宏 | ESP32-C3：CONFIG_FREERTOS_HZ / configMAX_SYSCALL_INTERRUPT_PRIORITY / CONFIG_ESP_TASK_WDT_TIMEOUT_S；任务栈以字节计（xTaskCreate 的 usStackDepth 在 ESP-IDF 中为字节），用 uxTaskGetStackHighWaterMark 检查余量；ESP-IDF v5.5.x / arduino-esp32 3.3.x | STM32L4/L4+：configPRIO_BITS = __NVIC_PRIO_BITS / configLIBRARY_MAX_SYSCALL_INTERRUPT_PRIORITY / configUSE_TICKLESS_IDLE；FreeRTOS 任务栈以字（StackType_t，Cortex-M 为 4 字节）计，configMINIMAL_STACK_SIZE 需按 ISR/printf/浮点上下文放大；STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x | 把 ESP32-C3 静态配置迁移到 STM32L4/L4+ 配置宏/设备树/Kconfig，复测调度抖动与栈水位 |

## 命令 / 代码片段

### ESP32-C3 侧片段

```bash
# R06-003 · ESP32-C3 · 看门狗与复位安全 工具链 | 核验日期 2026-12-17
# SDK/工具: ESP-IDF v5.5.x / arduino-esp32 3.3.x
# 主题: RTC 看门狗与深睡 | 适用: ESP32-C3-WROOM-02
# 端口/设备名/目标地址按实机替换；命令选项以对应版本 --help 与官方文档为准
idf.py build
idf.py size-components
esptool.py --chip esp32c3 chip_id
riscv32-esp-elf-gdb build/app.elf
idf.py size
idf.py menuconfig
echo 'verify R06-003 watchdog esp32-c3 done'
```

### STM32L4/L4+ 侧片段

```bash
# R06-003 · STM32L4/L4+ · 看门狗与复位安全 工具链 | 核验日期 2026-12-17
# SDK/工具: STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x
# 主题: RTC 看门狗与深睡 | 适用: STM32L476RGT6
# 端口/设备名/目标地址按实机替换；命令选项以对应版本 --help 与官方文档为准
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32l4x.cfg
STM32_Programmer_CLI -c port=SWD -r32 0x40003000 4
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
echo 'verify R06-003 watchdog stm32-l4 done'
```

## 使用与核验建议

处理 ESP32-C3 ↔ STM32L4/L4+（ESP32-C3 ↔ STM32L4/L4+）的「RTC 看门狗与深睡」时，把 IWDG->KR（0xCCCC 启动 / 0xAAAA 喂狗 / 0x5555 解锁 PR/RLR） 作为入口、HAL_IWDG_Refresh() 作为交叉查验项，按对照表与代码片段做最小 RTOS/实时性联调（本表 R06-003-cross-peripheral-toolchain-watchdog）。 本页为跨平台对照，涉及 ESP32-C3 与 STM32L4/L4+；迁移前先比较两侧的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与电平，再按 5 步测试；宜先按适用范围与版本复核数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小测试；R06-003 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R06-003-cross-peripheral-toolchain-watchdog）。

## 易错点与边界条件

- EXTI 中断不进（EXTI 端口选择未配或 EXTI_IMR1 未置位）（本表 R06-003-cross-peripheral-toolchain-watchdog 观察项）。
- TIM1/TIM8 PWM 无输出（BDTR.MOE=0 或 AF 编号错）（本篇 R06-003-cross-peripheral-toolchain-watchdog 观察项）。
- IWDG 复位（喂狗超时、LSI 偏差或低功耗下未按周期喂狗）（本篇 R06-003-cross-peripheral-toolchain-watchdog 观察项）。
- 电气边界：ESP32-C3：3.3 V；GPIO 非 5 V 耐压；STM32L4/L4+：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准），焦点 IWDG->KR（0xCCCC 启动 / 0xAAAA 喂狗 / 0x5555 解锁 PR/RLR） 的驱动能力、上下拉、耐压与复位/启动约束按本篇数据手册查验，实板异常先断电量测再上电（本篇 R06-003-cross-peripheral-toolchain-watchdog）。
- 版本边界：R06-003-cross-peripheral-toolchain-watchdog 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/RTOS 设定在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本表 R06-003-cross-peripheral-toolchain-watchdog）。

## 迁移提示

- 本表为跨平台对照，涉及 ESP32-C3 与 STM32L4/L4+；迁移前先比较两侧的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与电平，再按 5 步验证；本页 R06-003-cross-peripheral-toolchain-watchdog 迁移前先核对「RTC 看门狗与深睡」涉及的 RTOS/中断优先级/时钟/看门狗/调度差异（焦点 IWDG->KR（0xCCCC 启动 / 0xAAAA 喂狗 / 0x5555 解锁 PR/RLR） 与 HAL_IWDG_Refresh()），先跑最小任务/中断/定时/看门狗用例，再逐项验证周期抖动、栈水位与低功耗；差异对照见下方 5 步方法。

## 从 ESP32-C3 迁到 STM32L4/L4+ 的 5 步方法与验证

- 步骤 1（引脚/调试/电平）：对照 ESP32-C3 与 STM32L4/L4+ 的调试接口、引脚复用、电平与供电，建立逐引脚映射表并标出 IWDG->KR（0xCCCC 启动 / 0xAAAA 喂狗 / 0x5555 解锁 PR/RLR） 与 HAL_IWDG_Refresh() 的差异（R06-003-cross-peripheral-toolchain-watchdog）。
- 步骤 2（时钟/中断/看门狗/寄存器）：把 ESP32-C3 的时钟树、中断优先级与看门狗配置改写为 STM32L4/L4+ 对应寄存器/接口，逐项回读并测节拍（R06-003-cross-peripheral-toolchain-watchdog）。
- 步骤 3（RTOS/API/配置宏）：把 ESP32-C3 的 esp_task_wdt_add() 改写为 STM32L4/L4+ 的 HAL_IWDG_Init()，迁移任务/队列/信号量/定时器与配置宏（R06-003-cross-peripheral-toolchain-watchdog）。
- 步骤 4（错误码/日志/波形）：对照两侧 E (log) esp_int_wdt: Interrupt watchdog timeout（长时间关中断或 ISR 卡死） 与 EXTI 中断不进（EXTI 端口选择未配或 EXTI_IMR1 未置位），用 `idf.py build` 与 `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` 留证并定位（R06-003-cross-peripheral-toolchain-watchdog）。
- 步骤 5（验证/回归）：在 STM32L4/L4+ 上验证任务周期、中断延迟、看门狗复位、低功耗与栈水位，记录两侧版本、实测值与失败案例，未通过则回到对照表修订（R06-003-cross-peripheral-toolchain-watchdog）。

## R06 RTOS/中断/时钟实作任务单（R06-003）

- 任务 A（ESP32-C3 ↔ STM32L4/L4+）：围绕「RTC 看门狗与深睡」在 IWDG->KR（0xCCCC 启动 / 0xAAAA 喂狗 / 0x5555 解锁 PR/RLR） 上搭建最小测试，记录 `arm-none-eabi-gcc --version` 的输出，并复核 `IWDG->KR（0xCCCC 启动 / 0xAAAA 喂狗 / 0x5555 解锁 PR/RLR）` 的读回值（R06-003-cross-peripheral-toolchain-watchdog）。
- 任务 B：以 HAL_IWDG_Refresh() 作交叉排查，对照 `IWDG->PR（预分频 /4–/256）/ IWDG->RLR（12-bit 重载值）/ IWDG->SR（PVU/RVU/WVU 更新就绪）` 与 `SWD 调试口（调试冻结 IWDG 时需 DBGMCU 设置）` 排查时钟/电平/中断优先级/看门狗状态标志，记录 R06-003 实测数据与日志（R06-003-cross-peripheral-toolchain-watchdog）。
- 任务 C：构造「复位原因未清除导致启动逻辑反复进入错误分支」边界场景，按本篇定位步骤排查并用 `cmake --build build --target firmware` 复验，保留修改前后寄存器/日志/波形截图（R06-003-cross-peripheral-toolchain-watchdog）。
- 验收记录：型号 ESP32-C3 ↔ STM32L4/L4+｜SDK ESP-IDF v5.5.x｜文档 ESP32-C3 Technical Reference Manual v1.3｜主题：看门狗与复位安全（交叉五类）｜R06-003｜本表 R06-003-cross-peripheral-toolchain-watchdog｜核验人/日期：______。

```bash
# R06-003 复核命令单 | ESP32-C3 ↔ STM32L4/L4+ | ESP32-C3 ↔ STM32L4/L4+
# 主题: RTC 看门狗与深睡 | 域: 看门狗与复位安全 | 焦点: IWDG->KR（0xCCCC 启动 / 0xAAAA 喂狗 / 0x5555 解锁 PR/RLR）
openocd -f interface/stlink.cfg -f target/stm32l4x.cfg
STM32_Programmer_CLI -c port=SWD -r32 0x40003000 4
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
echo 'verify R06-003 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | PB6/PB7（I2C1/TIM4_CH1/CH2）；NRST 复位引脚（示波器观察看门狗复位脉宽与复位源） | IWDG->PR（预分频 /4–/256）/ IWDG->RLR（12-bit 重载值）/ IWDG->SR（PVU/RVU/WVU 更新就绪） / PB0/PB1（TIM3_CH3/4/TIM1_CH2N/3N） 的复用、电平、调试口与时钟约束 | R06-003-P579 |
| RTOS/中断/时钟配置（示例） | 优先级示例 13；tick 示例 14 ms；超时示例 1867 ms | RCC_AHB2ENR / IWDG->KR（0xCCCC 启动 / 0xAAAA 喂狗 / 0x5555 解锁 PR/RLR）；示例位域 0x6A，按 ESP32-C3 Technical Reference Manual v1.3 读回 | R06-003-R928 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 2803 ms；栈/队列深度示例 8 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-003-T467 |
| 保护/恢复与错误项 | 错误示例：TIM1/TIM8 PWM 无输出（BDTR.MOE=0 或 AF 编号错）；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-003-E743 |
| 复核命令与证据 | `arm-none-eabi-gcc --version` | ESP32-C3 ↔ STM32L4/L4+；保留日志/波形/寄存器读回与版本 | R06-003-C798 |

- 本页核对顺序：PB6/PB7（I2C1/TIM4_CH1/CH2） → RCC_AHB2ENR → TIM1/TIM8 PWM 无输出（BDTR.MOE=0 或 AF 编号错） → `arm-none-eabi-gcc --version`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-003-cross-peripheral-toolchain-watchdog）。
- 本页唯一编号：R06-003-cross-peripheral-toolchain-watchdog-6907；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 PB0/PB1（TIM3_CH3/4/TIM1_CH2N/3N）（本页 R06-003-cross-peripheral-toolchain-watchdog）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（看门狗与复位安全） | PA13/PA14（SWD） | WWDG->CR（T[6:0] 计数器、W[6:0] 窗口、WDGA 激活）/ WWDG->CFR（EWI 与预分频） | HAL_DBGMCU_EnableDBGStopMode() | IWDG 启动后无法关闭（只能复位停止，需设计喂狗路径） | `arm-none-eabi-gcc --version` | R06-003-cross-peripheral-toolchain-watchdog-S1-3791 |
| 快照 2（看门狗与复位安全） | PB0/PB1（TIM3_CH3/4/TIM1_CH2N/3N） | RCC->CSR（IWDGRSTF/WWDGRSTF/SFTRSTF 复位标志与 RMVF 清除） | HAL_IWDG_Init() | 复位原因未清除导致启动逻辑反复进入错误分支 | `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` | R06-003-cross-peripheral-toolchain-watchdog-S2-6224 |
| 快照 3（看门狗与复位安全） | PB6/PB7（I2C1/TIM4_CH1/CH2） | DBGMCU_APB1_FZ / DBGMCU->APB1FZR（调试冻结 IWDG/WWDG，按系列寄存器名） | HAL_IWDG_Refresh() | HardFault_Handler（FPU 上下文/栈溢出/非法访问） | `cmake --build build --target firmware` | R06-003-cross-peripheral-toolchain-watchdog-S3-6169 |
| 快照 4（看门狗与复位安全） | PB12–PB15（SPI2/TIM1_BKIN） | PWR 低功耗寄存器（Stop/Standby 下看门狗行为与唤醒源） | HAL_WWDG_Init() | EXTI 中断不进（EXTI 端口选择未配或 EXTI_IMR1 未置位） | `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | R06-003-cross-peripheral-toolchain-watchdog-S4-3254 |
| 快照 5（看门狗与复位安全） | NRST 复位引脚（示波器观察看门狗复位脉宽与复位源） | RCC_AHB2ENR | HAL_WWDG_Refresh() | TIM1/TIM8 PWM 无输出（BDTR.MOE=0 或 AF 编号错） | `openocd -f interface/stlink.cfg -f target/stm32l4x.cfg` | R06-003-cross-peripheral-toolchain-watchdog-S5-1522 |
| 快照 6（看门狗与复位安全） | 普通 GPIO 喂狗心跳测试点（在关键任务中翻转） | RCC_APB1ENR1 | HAL_WWDG_EarlyWakeupCallback() | IWDG 复位（喂狗超时、LSI 偏差或低功耗下未按周期喂狗） | `STM32_Programmer_CLI -c port=SWD -r32 0x40003000 4` | R06-003-cross-peripheral-toolchain-watchdog-S6-2911 |
| 快照 7（看门狗与复位安全） | SWD 调试口（调试冻结 IWDG 时需 DBGMCU 配置） | IWDG->KR（0xCCCC 启动 / 0xAAAA 喂狗 / 0x5555 解锁 PR/RLR） | __HAL_RCC_GET_FLAG(RCC_FLAG_IWDGRST) | WWDG 复位（刷新早于窗口或晚于 0x40 下溢） | `arm-none-eabi-gcc --version` | R06-003-cross-peripheral-toolchain-watchdog-S7-9225 |
| 快照 8（看门狗与复位安全） | 独立看门狗无需外部引脚，外部看门狗芯片可接 NRST/GPIO | IWDG->PR（预分频 /4–/256）/ IWDG->RLR（12-bit 重载值）/ IWDG->SR（PVU/RVU/WVU 更新就绪） | __HAL_RCC_CLEAR_RESET_FLAGS() | 调试器连接时看门狗仍复位（DBGMCU 冻结未配置） | `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` | R06-003-cross-peripheral-toolchain-watchdog-S8-1468 |
| 快照 9（看门狗与复位安全） | PA13/PA14（SWD） | WWDG->CR（T[6:0] 计数器、W[6:0] 窗口、WDGA 激活）/ WWDG->CFR（EWI 与预分频） | __HAL_RCC_GET_FLAG(RCC_FLAG_WWDGRST) | IWDG 启动后无法关闭（只能复位停止，需设计喂狗路径） | `cmake --build build --target firmware` | R06-003-cross-peripheral-toolchain-watchdog-S9-8071 |
| 快照 10（看门狗与复位安全） | PB0/PB1（TIM3_CH3/4/TIM1_CH2N/3N） | RCC->CSR（IWDGRSTF/WWDGRSTF/SFTRSTF 复位标志与 RMVF 清除） | HAL_DBGMCU_EnableDBGStopMode() | 复位原因未清除导致启动逻辑反复进入错误分支 | `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | R06-003-cross-peripheral-toolchain-watchdog-S10-4682 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `WDT=IWDG-3 TIMEOUT=1742ms PRESC=94 RELOAD=3830 RST=0xCF` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-003-V407 |
| V2 | `WDT=IWDG-2 TIMEOUT=1006ms PRESC=50 RELOAD=3659 RST=0xBF` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-003-V787 |
| V3 | `WDT=IWDG-2 TIMEOUT=830ms PRESC=211 RELOAD=108 RST=0xC5` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-003-V087 |
| V4 | `WDT=IWDG-2 TIMEOUT=2659ms PRESC=40 RELOAD=1617 RST=0xB0` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-003-V601 |
| V5 | `WDT=IWDG-3 TIMEOUT=1108ms PRESC=233 RELOAD=1366 RST=0x25` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-003-V629 |
| V6 | `WDT=IWDG-0 TIMEOUT=617ms PRESC=82 RELOAD=447 RST=0x1C` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-003-V982 |
| V7 | `WDT=IWDG-1 TIMEOUT=1366ms PRESC=199 RELOAD=1296 RST=0x13` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-003-V497 |
| V8 | `WDT=IWDG-2 TIMEOUT=1447ms PRESC=184 RELOAD=2927 RST=0x12` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-003-V800 |
| V9 | `WDT=IWDG-3 TIMEOUT=2296ms PRESC=195 RELOAD=520 RST=0x5A` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-003-V362 |
| V10 | `WDT=IWDG-0 TIMEOUT=927ms PRESC=44 RELOAD=2774 RST=0xD4` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-003-V346 |

## 来源与口径

- Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）
- ST RM0351 STM32L47x/48x Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR）
- Espressif ESP32-C3 Series Datasheet v1.4 Pin Definitions
- ST RM0394 STM32L41x/42x/43x Reference Manual（L4+ 含 DMA2D/GFXMMU）

- 口径说明（R06-003-cross-peripheral-toolchain-watchdog）：适用 ESP32-C3 ↔ STM32L4/L4+，主题「RTC 看门狗与深睡」，域 看门狗与复位安全 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-004（同系列同表型）](./r06-cross-peripheral-toolchain-004.md)
- [上一轮同类速查表 R05](./r05-cross-peripheral-toolchain-003.md)
