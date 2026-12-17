---
title: "跨平台外设/寄存器对照｜ESP32-C3 ↔ RP2040 工具链命令速查表：上下文切换时间测量（ESP32-C3 ↔ RP2040 · R06-004）"
description: "ESP32-C3 ↔ RP2040 工具链命令速查表：上下文切换时间测量；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、双平台对照表与 RTOS 差异表、双侧代码、易错边界与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/工具链命令"
  - "series/cross-peripheral"
  - "topic/scheduling"
  - "scheduling"
  - "round/r06"
  - "rtos"
  - "interrupt-priority"
  - "clock"
  - "watchdog"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "工具链命令"
series: "cross-peripheral"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32-C3 (ESP32-C3-WROOM-02) ↔ RP2040 (Raspberry Pi Pico) / R06 跨平台"
sources:
  - "Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）"
  - "Raspberry Pi RP2040 Datasheet（2024-08 版，GPIO/IO_BANK0/PADS_BANK0/TIMER/PWM/CLOCKS/WATCHDOG 章节）"
  - "Espressif ESP32-C3 Series Datasheet v1.4 Pin Definitions"
  - "Raspberry Pi RP2040 Technical Reference Manual（GPIO/IRQ/PIO/TIMER/PWM/WATCHDOG）"
---

# 跨平台外设/寄存器对照｜ESP32-C3 ↔ RP2040 工具链命令速查表：上下文切换时间测量（ESP32-C3 ↔ RP2040 · R06-004）

> **适用型号/版本**：ESP32-C3 ↔ RP2040（代表：ESP32-C3 ↔ RP2040）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-004 ｜ **本页**：R06-004-cross-peripheral-toolchain-scheduling

## 适用范围与版本

- 适用型号：ESP32-C3 ↔ RP2040（本页 R06-004-cross-peripheral-toolchain-scheduling）
- 芯片/内核：RISC-V RV32IMC 单核 160 MHz / 双核 Cortex-M0+ 133 MHz（无 FPU）（本页 R06-004-cross-peripheral-toolchain-scheduling）
- 存储与 SDK：400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口 / 264 KB SRAM（6 banks）+ 外部 QSPI Flash（典型 2 MB，按板卡）；无内部 Flash；ESP-IDF v5.5.x / arduino-esp32 3.3.x / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x（本页 R06-004-cross-peripheral-toolchain-scheduling）
- 文档版本：ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4 / RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual（本页 R06-004-cross-peripheral-toolchain-scheduling）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 调度与实时性：上下文切换时间测量（本页 R06-004-cross-peripheral-toolchain-scheduling）
- 能力口径 A：ESP32-C3 的 调度与实时性 口径：ESP-IDF FreeRTOS（单核）；FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基；Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；时钟基线 160 MHz（CPU）+ APB 80 MHz（本页 R06-004-cross-peripheral-toolchain-scheduling）
- 能力口径 B：RP2040 的 调度与实时性 口径：FreeRTOS-Kernel 的 RP2040 移植（pico-sdk 配套，支持双核 SMP 与单核模式）；Cortex-M0+ NVIC 2 bit = 4 级优先级（数值越小越高）；configTICK_RATE_HZ 按工程配置（常见 1000 Hz）；SDK 用 TIMER alarm 池，两者定时资源需分别分配；RP2040 WATCHDOG（WATCHDOG_CTRL/TICK/LOAD）+ 软件看门狗任务；时钟基线 133 MHz（默认 PLL 来自 12 MHz XOSC）（本页 R06-004-cross-peripheral-toolchain-scheduling）
- 表型/平台组：工具链命令（cross-platform / cross-peripheral）（本页 R06-004-cross-peripheral-toolchain-scheduling）
- 核验日期：2026-12-17（本页 R06-004-cross-peripheral-toolchain-scheduling）
- 本页编号：R06-004-cross-peripheral-toolchain-scheduling

## 12 个核心要点

1. **跨平台对照范围｜跨平台外设/寄存器对照：ESP32-C3 ↔ RP2040**：本页比较 ESP32-C3 与 RP2040 在「上下文切换时间测量」（调度与实时性，关键词 调度）上的真实差异，核验日期 2026-12-17，本表编号 R06-004-cross-peripheral-toolchain-scheduling；两侧 SDK/文档基线分别为 ESP-IDF v5.5.x / arduino-esp32 3.3.x 与 pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x；同页覆盖 RTOS、中断优先级、时钟、看门狗与调度五类主题，所有对照均以两侧手册/RTOS/内核文档能力口径为准（本表 R06-004-cross-peripheral-toolchain-scheduling）。
2. **RTOS/中断/时钟能力口径对照**：ESP32-C3：ESP-IDF FreeRTOS（单核）；FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基；Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；RP2040：FreeRTOS-Kernel 的 RP2040 移植（pico-sdk 配套，支持双核 SMP 与单核模式）；Cortex-M0+ NVIC 2 bit = 4 级优先级（数值越小越高）；configTICK_RATE_HZ 按工程设定（高发 1000 Hz）；SDK 用 TIMER alarm 池，两者定时资源需分别分配；RP2040 WATCHDOG（WATCHDOG_CTRL/TICK/LOAD）+ 软件看门狗任务；先判断两侧 RTOS 内核/调度模型、中断控制器与看门狗类型，再决定任务 API 与设定宏的迁移方式；焦点 GPIO2（strapping，ADC1_CH2） 与 alarm_pool 资源耗尽导致 add_alarm_in_ms 失败 分别来自两侧，不能混用外设实例名（本表 R06-004-cross-peripheral-toolchain-scheduling）。
3. **引脚/调试/电平与时钟约束对照**：ESP32-C3：UART0 日志（vTaskList/vTaskGetRunTimeStats 输出）；GPIO0/GPIO1（ADC1/普通 IO，RTC 域）；RP2040：SWD/USB 调试（断言/日志/panic 输出）；GPIO0/GPIO1（UART0 TX/RX，I2C0 复用）；ESP32-C3：3.3 V；GPIO 非 5 V 耐压；RP2040：3.3 V；GPIO 非 5 V 耐压（ADC 输入 0–3.3 V）；对照两侧调试接口/电平/复位/BOOT 与晶振匹配，迁移时建立逐引脚对照表（本表 R06-004-cross-peripheral-toolchain-scheduling）。
4. **控制器/寄存器/中断优先级对照**：ESP32-C3：任务状态/水位：uxTaskGetStackHighWaterMark() / eTaskGetState() / vTaskGetRunTimeStats()；FreeRTOS 设置：CONFIG_FREERTOS_HZ / CONFIG_FREERTOS_USE_TICKLESS_IDLE / CONFIG_FREERTOS_GENERATE_RUN_TIME_STATS；RP2040：configGENERATE_RUN_TIME_STATS / configUSE_TRACE_FACILITY / configCHECK_FOR_STACK_OVERFLOW；SIO->FIFO_ST / FIFO_WR / FIFO_RD（跨核同步与测量）；初始化按「时钟/复位 → 中断优先级/向量 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」重排，逐项以 ESP32-C3 Technical Reference Manual v1.3 与 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual 和两侧 SDK 头文件复核复位值与保留位（本表 R06-004-cross-peripheral-toolchain-scheduling）。
5. **API/命令与工具链对照**：ESP32-C3：esp_cpu_get_cycle_count()；vTaskDelay()；命令 `idf.py build`；RP2040：taskYIELD()；get_core_num()（SDK 查询当前核）；命令 `arm-none-eabi-objdump -d build/blink.elf / grep -A8 vTaskDelay`；阻塞/异步/回调语义、栈单位与设定宏要分别实现，命令版本以相应 SDK/内核帮助为准（本篇 R06-004-cross-peripheral-toolchain-scheduling）。
6. **主对照表、RTOS 差异表、双平台代码与复验方法**：主表 5 行按「上下文切换时间测量」维度并列出 ESP32-C3 与 RP2040 的引脚/寄存器/API/错误/命令事实，RTOS 差异表按 RTOS API/中断优先级/时钟与 tick/看门狗/调度设置宏逐项对照，代码片段含 ESP32-C3 侧与 RP2040 侧两份最小示例，复核卡/快照/示例向量均带 R06-004-cross-peripheral-toolchain-scheduling 定位码；写代码前先锁定 GPIO2（strapping，ADC1_CH2） 与 alarm_pool 资源耗尽导致 add_alarm_in_ms 失败 的供电、时钟、栈预算与版本差异，按两侧分别跑最小用例并记录数据（本篇 R06-004-cross-peripheral-toolchain-scheduling）。
7. **五类主题跨平台交叉对照**：除本域 调度与实时性（调度）外，同页还需比对 RTOS 内核与并发（RTOS）：ESP32-C3 运行 ESP-IDF v5.5.x 自带的 FreeRTOS，ESP32-C3 运用 ESP-IDF FreeRTOS …；RP2040 运行 FreeRTOS-Kernel 移植（pico-sdk 配套，支持双核 SMP 设置 configNUMBER_O…；中断优先级与响应（中断优先级）：ESP32-C3 中断体系：GPIO 中断矩阵 + RISC-V CLIC 中断控制器（ESP-IDF 封装），GPIO_PINn_REG…；RP2040 中断体系：Cortex-M0+ NVIC：32 个中断向量，4 级优先级（2 bit），GPIO 0–29 各有 4 种…；时钟树与定时源（时钟）：ESP32-C3 时钟树：160 MHz（CPU）+ APB 80 MHz，主晶振经 PLL 倍频产生 CPU 时钟，APB 时钟驱动 T…；RP2040 时钟树：133 MHz（默认 PLL 来自 12 MHz XOSC），片内振荡器 ROSC + 外部 12 MHz XO…；看门狗与复位安全（看门狗）：ESP32-C3 看门狗体系：Task Watchdog（TWDT，esp_task_wdt）监控一个或多个任务（包含 IDLE 任务，配…；RP2040 看门狗：WATCHDOG 外设（WATCHDOG_CTRL 使能/触发、WATCHDOG_TICK 时钟分频、WATCH…；两侧 RTOS、中断优先级、时钟源、看门狗与调度策略不同，改一个接口或设置时要同步复核其余主题并保留两平台回归记录（本表 R06-004-cross-peripheral-toolchain-scheduling）。
8. **模块接线、探针与保护对照**：ESP32-C3：逻辑分析仪或示波器探头（测 SysTick/中断 GPIO 翻转与任务切换时延）；SWD/JTAG 调试探针（按板载接口：Xtensa 用 JTAG，RISC-V 用 USB/JTAG 或板载调试器）；RP2040：3.3V 电源与去耦（双核/无线板卡注意瞬态电流）；RP2040 板卡 USB（BOOTSEL/串口日志）或 CMSIS-DAP 调试探针（SWDIO/SWCLK/GND）；按两侧电平决定电平转换/分压（5V↔3.3V 按实际）、TX/RX 交叉、SWD/调试引脚保留、共地与去耦；示波器/逻辑分析仪探头共地，比较两侧接线差异并优先选两侧都易复用的调试与测试方案（本篇 R06-004-cross-peripheral-toolchain-scheduling）。
9. **错误码/现象与定位方法对照**：ESP32-C3：ESP_ERR_INVALID_ARG（GPIO 大于 21 或 GPIO11–17 为 Flash）；高优先级任务不让出导致低优先级任务/IDLE 饥饿（最终触发 TWDT）；vTaskDelay(0) 只让出同优先级时间片，并非延时 0 ms 的可靠节拍；RP2040：panic: ...（assert/内存越界）；双核负载不均或共享资源竞争导致周期性抖动；任务绑核后目标核被高优先级任务占满；把两侧错误归类为供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗，用 ESP32-C3 的 `idf.py -p /dev/ttyACM0 flash monitor` 与 RP2040 的 `cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH` 留证（本篇 R06-004-cross-peripheral-toolchain-scheduling）。
10. **边界条件、版本与低功耗/安全对照**：ESP32-C3：ESP32-C3 的调度分析以 tick、任务优先级与阻塞原因为核心：通过 CONFIG_FREERTOS_GENERATE_RUN_TIME_STATS + vTaskGetRunTimeStats 观察 CPU 占比，用 uxTaskGetStackHighWaterMark 查栈余量，用 GPIO 翻转 + 逻辑分析仪测任务周期抖动；关闭/开启 Tickless Idle 会改变 tick 与唤醒行为，需重新测量功耗与定时误差；RP2040：RP2040 的双核调度需并关注 SMP 共享队列与核间通信：SMP 模式下两核都可执行任意任务，非 SMP 模式下可用 multicore_launch_core1 启动第二核并只用 FIFO/自旋锁通信；实时任务用固定周期 vTaskDelayUntil 与 GPIO 心跳测量，关闭不必要的调试打印与动态分配；低功耗需比较睡眠模式/唤醒源/调试器漏电，安全需按两侧量产要求关闭调试与默认口令；量产前以两侧 SDK/RTOS 版本复核边界条件与勘误（本表 R06-004-cross-peripheral-toolchain-scheduling）。
11. **从 ESP32-C3 迁到 RP2040 的 5 步方法与复验**：步骤 1 对照引脚/调试/电平/供电与中断优先级并建立映射表；步骤 2 重写时钟树、定时器/tick、看门狗与控制器寄存器/接口；步骤 3 迁移 RTOS/线程/队列/信号量/定时器 API 与设置宏；步骤 4 对照错误码/复位标志/日志/逻辑分析仪波形定位；步骤 5 在 RP2040 上逐项复验任务周期、中断延迟、看门狗复位、低功耗与栈水位并记录版本与实测；任一步未通过都不算完成迁移，需回到对照表修订后再回归（本篇 R06-004-cross-peripheral-toolchain-scheduling）。
12. **来源、核验日期与口径边界**：核验日期 2026-12-17，本篇编号 R06-004-cross-peripheral-toolchain-scheduling；ESP32-C3 依据 Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL） 与 Espressif ESP32-C3 Series Datasheet v1.4 Pin Definitions，RP2040 依据 Raspberry Pi RP2040 Datasheet（2024-08 版，GPIO/IO_BANK0/PADS_BANK0/TIMER/PWM/CLOCKS/WATCHDOG 章节） 与 Raspberry Pi RP2040 Technical Reference Manual（GPIO/IRQ/PIO/TIMER/PWM/WATCHDOG）；未在两侧官方手册/RTOS/内核文档/勘误核到的差异不得用于量产签核；对照表与双平台示例中的参数需按各自手册与实板条件复测，记录型号、板卡版本、供电、时钟源、固件/SDK 版本与仪器（本篇 R06-004-cross-peripheral-toolchain-scheduling）。

## 对照表

| 对照维度 | ESP32-C3 做法/事实 | RP2040 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| SDK/版本检查 | ESP32-C3：idf.py build | RP2040：arm-none-eabi-objdump -d build/blink.elf / grep -A8 vTaskDelay | ESP32-C3 与 RP2040 的差异：ESP32-C3 的调度分析以 tick、任务优先级与阻塞原因为核心：通过 CONFIG_FREERTOS_GENERATE_RUN_TIME_STATS + vTaskGetRunTimeStats 观察 CPU 占比，用 uxTaskGetStackHighWaterMark 查栈余量，用 GPIO 翻转 + 逻辑分析仪测任务周期抖动；RP2040 的双核调度需要同时关注 SMP 共享队列与核间通信：SMP 模式下两核都可执行任意任务，非 SMP 模式下可用 multicore_launch_core1 启动第二核并只用 FIFO/自旋锁通信；对照两侧寄存器/接口/命令后再在 RP2040 侧跑最小验证（上下文切换时间测量）。 |
| 目标配置/编译 | ESP32-C3：idf.py -p /dev/ttyACM0 flash monitor | RP2040：cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH | ESP32-C3 与 RP2040 的差异：关闭/开启 Tickless Idle 会改变 tick 与唤醒行为，需重新测量功耗与定时误差；实时任务用固定周期 vTaskDelayUntil 与 GPIO 心跳测量，关闭不必要的调试打印与动态分配；对照两侧寄存器/接口/命令后再在 RP2040 侧跑最小验证（上下文切换时间测量）。 |
| 烧录/固件下载 | ESP32-C3：idf.py size-components | RP2040：ninja -C build | ESP32-C3 与 RP2040 的差异：高优先级实时任务应使用 vTaskDelayUntil 保持周期并避免动态内存分配；alarm_pool 的 4 个 alarm 资源有限，与 FreeRTOS 定时器/软件定时器需统一规划；对照两侧寄存器/接口/命令后再在 RP2040 侧跑最小验证（上下文切换时间测量）。 |
| 调试/日志/寄存器 | ESP32-C3：idf.py --version | RP2040：picotool info -a build/blink.uf2 | ESP32-C3 与 RP2040 的差异：ESP32-C3 的调度分析以 tick、任务优先级与阻塞原因为核心：通过 CONFIG_FREERTOS_GENERATE_RUN_TIME_STATS + vTaskGetRunTimeStats 观察 CPU 占比，用 uxTaskGetStackHighWaterMark 查栈余量，用 GPIO 翻转 + 逻辑分析仪测任务周期抖动；RP2040 的双核调度需要同时关注 SMP 共享队列与核间通信：SMP 模式下两核都可执行任意任务，非 SMP 模式下可用 multicore_launch_core1 启动第二核并只用 FIFO/自旋锁通信；对照两侧寄存器/接口/命令后再在 RP2040 侧跑最小验证（上下文切换时间测量）。 |
| 实时性/看门狗验证 | ESP32-C3：idf.py set-target esp32c3 | RP2040：picotool load -x build/blink.uf2 | ESP32-C3 与 RP2040 的差异：关闭/开启 Tickless Idle 会改变 tick 与唤醒行为，需重新测量功耗与定时误差；实时任务用固定周期 vTaskDelayUntil 与 GPIO 心跳测量，关闭不必要的调试打印与动态分配；对照两侧寄存器/接口/命令后再在 RP2040 侧跑最小验证（上下文切换时间测量）。 |

## RTOS/中断/时钟/看门狗/调度差异对照

| RTOS/中断/时钟/看门狗/调度维度 | ESP32-C3 事实 | RP2040 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| RTOS 内核与 API | ESP32-C3：ESP-IDF FreeRTOS（单核）；架构/存储：RISC-V RV32IMC 单核 160 MHz；400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口 | RP2040：FreeRTOS-Kernel 的 RP2040 移植（pico-sdk 配套，支持双核 SMP 与单核模式）；架构/存储：双核 Cortex-M0+ 133 MHz（无 FPU）；264 KB SRAM（6 banks）+ 外部 QSPI Flash（典型 2 MB，按板卡）；无内部 Flash | 把 ESP32-C3 的任务/队列/信号量/定时器调用改写为 RP2040 对应 API，核对栈单位、内核与内存模型（上下文切换时间测量） |
| 中断优先级 | ESP32-C3：FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；GPIO 中断矩阵 + RISC-V CLIC 中断控制器（ESP-IDF 封装） | RP2040：Cortex-M0+ NVIC 2 bit = 4 级优先级（数值越小越高）；Cortex-M0+ NVIC：32 个中断向量，4 级优先级（2 bit） | 列出中断源表并按 RP2040 的优先级位数/向量规则重排，复测抢占关系与 ISR 延迟 |
| 时钟与 tick | ESP32-C3：160 MHz（CPU）+ APB 80 MHz；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基 | RP2040：133 MHz（默认 PLL 来自 12 MHz XOSC）；configTICK_RATE_HZ 按工程配置（常见 1000 Hz）；SDK 用 TIMER alarm 池，两者定时资源需分别分配 | 按 RP2040 时钟树重算分频/tick/看门狗时钟，实测节拍与漂移 |
| 看门狗 | ESP32-C3：Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；Light-sleep / Deep-sleep | RP2040：RP2040 WATCHDOG（WATCHDOG_CTRL/TICK/LOAD）+ 软件看门狗任务；Sleep（WFI/WFE）、Dormant（关闭大部分时钟/电源域，仅保留 IO 唤醒、ROSC 与 watchdog）、SLEEP_EN 配置 | 对照 RP2040 看门狗启动/喂狗/复位标志流程，喂狗不得依赖最低优先级任务 |
| 调度与配置宏 | ESP32-C3：CONFIG_FREERTOS_HZ / configMAX_SYSCALL_INTERRUPT_PRIORITY / CONFIG_ESP_TASK_WDT_TIMEOUT_S；任务栈以字节计（xTaskCreate 的 usStackDepth 在 ESP-IDF 中为字节），用 uxTaskGetStackHighWaterMark 检查余量；ESP-IDF v5.5.x / arduino-esp32 3.3.x | RP2040：configNUMBER_OF_CORES=2 / configTICK_RATE_HZ / configUSE_TICKLESS_IDLE；任务栈以字计；RP2040 264 KB SRAM 需同时容纳双核栈、FreeRTOS 堆与 SDK 告警池；pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x | 把 ESP32-C3 静态配置迁移到 RP2040 配置宏/设备树/Kconfig，复测调度抖动与栈水位 |

## 命令 / 代码片段

### ESP32-C3 侧片段

```bash
# R06-004 · ESP32-C3 · 调度与实时性 工具链 | 核验日期 2026-12-17
# SDK/工具: ESP-IDF v5.5.x / arduino-esp32 3.3.x
# 主题: 上下文切换时间测量 | 适用: ESP32-C3-WROOM-02
# 端口/设备名/目标地址按实机替换；命令选项以对应版本 --help 与官方文档为准
idf.py build
idf.py -p /dev/ttyACM0 flash monitor
idf.py size-components
idf.py --version
idf.py set-target esp32c3
idf.py menuconfig
echo 'verify R06-004 scheduling esp32-c3 done'
```

### RP2040 侧片段

```bash
# R06-004 · RP2040 · 调度与实时性 工具链 | 核验日期 2026-12-17
# SDK/工具: pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x
# 主题: 上下文切换时间测量 | 适用: Raspberry Pi Pico
# 端口/设备名/目标地址按实机替换；命令选项以对应版本 --help 与官方文档为准
arm-none-eabi-objdump -d build/blink.elf / grep -A8 vTaskDelay
cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH
ninja -C build
picotool info -a build/blink.uf2
picotool load -x build/blink.uf2
picotool reboot -u
echo 'verify R06-004 scheduling rp2040 done'
```

## 使用与核验建议

联调 ESP32-C3 ↔ RP2040（ESP32-C3 ↔ RP2040）的「上下文切换时间测量」前，先读清 SysTick（RTOS tick）/ SDK alarm_pool（alarm0–3） 与 alarm_pool 资源耗尽导致 add_alarm_in_ms 失败 的复用/时钟/优先级/供电约束，再执行代码片段与复验清单（本表 R06-004-cross-peripheral-toolchain-scheduling）。 本页为跨平台对照，涉及 ESP32-C3 与 RP2040；迁移前先比较两侧的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与电平，再按 5 步复验；推荐先按适用范围与版本比对数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小复验；R06-004 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R06-004-cross-peripheral-toolchain-scheduling）。

## 易错点与边界条件

- panic: ...（assert/内存越界）（本表 R06-004-cross-peripheral-toolchain-scheduling 观察项）。
- 双核负载不均或共享资源竞争导致周期性抖动（本表 R06-004-cross-peripheral-toolchain-scheduling 观察项）。
- 任务绑核后目标核被高优先级任务占满（本篇 R06-004-cross-peripheral-toolchain-scheduling 观察项）。
- 复现边界：R06-004 的结论以 ESP-IDF v5.5.x 与相应版本手册为基线，升级 SDK/RTOS、换封装/板卡或改时钟源/供电后需重测并记录差异（本篇 R06-004-cross-peripheral-toolchain-scheduling）。
- 版本边界：R06-004-cross-peripheral-toolchain-scheduling 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/RTOS 设置在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本篇 R06-004-cross-peripheral-toolchain-scheduling）。

## 迁移提示

- 本表为跨平台对照，涉及 ESP32-C3 与 RP2040；迁移前先比较两侧的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与电平，再按 5 步验证；本页 R06-004-cross-peripheral-toolchain-scheduling 迁移前先核对「上下文切换时间测量」涉及的 RTOS/中断优先级/时钟/看门狗/调度差异（焦点 SysTick（RTOS tick）/ SDK alarm_pool（alarm0–3） 与 alarm_pool 资源耗尽导致 add_alarm_in_ms 失败），先跑最小任务/中断/定时/看门狗用例，再逐项验证周期抖动、栈水位与低功耗；差异对照见下方 5 步方法。

## 从 ESP32-C3 迁到 RP2040 的 5 步方法与验证

- 步骤 1（引脚/调试/电平）：对照 ESP32-C3 与 RP2040 的调试接口、引脚复用、电平与供电，建立逐引脚映射表并标出 SysTick（RTOS tick）/ SDK alarm_pool（alarm0–3） 与 alarm_pool 资源耗尽导致 add_alarm_in_ms 失败 的差异（R06-004-cross-peripheral-toolchain-scheduling）。
- 步骤 2（时钟/中断/看门狗/寄存器）：把 ESP32-C3 的时钟树、中断优先级与看门狗配置改写为 RP2040 对应寄存器/接口，逐项回读并测节拍（R06-004-cross-peripheral-toolchain-scheduling）。
- 步骤 3（RTOS/API/配置宏）：把 ESP32-C3 的 esp_cpu_get_cycle_count() 改写为 RP2040 的 taskYIELD()，迁移任务/队列/信号量/定时器与配置宏（R06-004-cross-peripheral-toolchain-scheduling）。
- 步骤 4（错误码/日志/波形）：对照两侧 ESP_ERR_INVALID_ARG（GPIO 大于 21 或 GPIO11–17 为 Flash） 与 panic: ...（assert/内存越界），用 `idf.py build` 与 `arm-none-eabi-objdump -d build/blink.elf / grep -A8 vTaskDelay` 留证并定位（R06-004-cross-peripheral-toolchain-scheduling）。
- 步骤 5（验证/回归）：在 RP2040 上验证任务周期、中断延迟、看门狗复位、低功耗与栈水位，记录两侧版本、实测值与失败案例，未通过则回到对照表修订（R06-004-cross-peripheral-toolchain-scheduling）。

## R06 RTOS/中断/时钟实作任务单（R06-004）

- 任务 A（ESP32-C3 ↔ RP2040）：围绕「上下文切换时间测量」在 SysTick（RTOS tick）/ SDK alarm_pool（alarm0–3） 上搭建最小测试，记录 `ninja -C build` 的输出，并复核 `SIO->FIFO_ST / FIFO_WR / FIFO_RD（跨核同步与测量）` 的读回值（R06-004-cross-peripheral-toolchain-scheduling）。
- 任务 B：以 alarm_pool 资源耗尽导致 add_alarm_in_ms 失败 作交叉排查，对照 `TIMER->TIMELR/TIMEHR / ALARM（高精度时间戳与微秒测量）` 与 `GPIO10–GPIO13（SPI1）` 排查时钟/电平/中断优先级/看门狗状态标志，记录 R06-004 实测数据与日志（R06-004-cross-peripheral-toolchain-scheduling）。
- 任务 C：构造「hardware_alarm_claim: no free alarms（alarm_pool 用尽）」边界场景，按本篇定位步骤排查并用 `picotool load -x build/blink.uf2` 复验，保留修改前后寄存器/日志/波形截图（R06-004-cross-peripheral-toolchain-scheduling）。
- 验收记录：型号 ESP32-C3 ↔ RP2040｜SDK ESP-IDF v5.5.x｜文档 ESP32-C3 Technical Reference Manual v1.3｜主题：调度与实时性（交叉五类）｜R06-004｜本篇 R06-004-cross-peripheral-toolchain-scheduling｜核验人/日期：______。

```bash
# R06-004 复核命令单 | ESP32-C3 ↔ RP2040 | ESP32-C3 ↔ RP2040
# 主题: 上下文切换时间测量 | 域: 调度与实时性 | 焦点: SysTick（RTOS tick）/ SDK alarm_pool（alarm0–3）
openocd -f interface/cmsis-dap.cfg -f target/rp2040.cfg
arm-none-eabi-objdump -d build/blink.elf / grep -A8 vTaskDelay
cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH
ninja -C build
echo 'verify R06-004 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | GPIO0/GPIO1（UART0 TX/RX，I2C0 复用）；GPIO4/GPIO5（I2C0 SDA/SCL） | configGENERATE_RUN_TIME_STATS / configUSE_TRACE_FACILITY / configCHECK_FOR_STACK_OVERFLOW / SWD/USB 调试（断言/日志/panic 输出） 的复用、电平、调试口与时钟约束 | R06-004-P806 |
| RTOS/中断/时钟配置（示例） | 优先级示例 11；tick 示例 15 ms；超时示例 2763 ms | SysTick（RTOS tick）/ SDK alarm_pool（alarm0–3） / FreeRTOSConfig.h：configNUMBER_OF_CORES / configTICK_RATE_HZ / configUSE_PREEMPTION / configUSE_TIME_SLICING；示例位域 0x47，按 ESP32-C3 Technical Reference Manual v1.3 读回 | R06-004-R726 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 1270 ms；栈/队列深度示例 6 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-004-T026 |
| 保护/恢复与错误项 | 错误示例：alarm_pool 资源耗尽导致 add_alarm_in_ms 失败；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-004-E205 |
| 复核命令与证据 | `openocd -f interface/cmsis-dap.cfg -f target/rp2040.cfg` | ESP32-C3 ↔ RP2040；保留日志/波形/寄存器读回与版本 | R06-004-C066 |

- 本页核对顺序：GPIO0/GPIO1（UART0 TX/RX，I2C0 复用） → SysTick（RTOS tick）/ SDK alarm_pool（alarm0–3） → alarm_pool 资源耗尽导致 add_alarm_in_ms 失败 → `openocd -f interface/cmsis-dap.cfg -f target/rp2040.cfg`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-004-cross-peripheral-toolchain-scheduling）。
- 本页唯一编号：R06-004-cross-peripheral-toolchain-scheduling-3991；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 SWD/USB 调试（断言/日志/panic 输出）（本页 R06-004-cross-peripheral-toolchain-scheduling）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（调度与实时性） | 普通 GPIO 心跳/切换测试点（两核各一个测试点） | SysTick（RTOS tick）/ SDK alarm_pool（alarm0–3） | time_us_64()（TIMER 微秒时间戳） | 任务绑核后目标核被高优先级任务占满 | `picotool load -x build/blink.uf2` | R06-004-cross-peripheral-toolchain-scheduling-S1-4366 |
| 快照 2（调度与实时性） | SWD/USB 调试（断言/日志/panic 输出） | WATCHDOG->CTRL（调度卡死时的最后防线） | multicore_fifo_push_blocking() | SMP 下未使用锁保护共享全局变量/外设导致竞态 | `picotool reboot -u` | R06-004-cross-peripheral-toolchain-scheduling-S2-0107 |
| 快照 3（调度与实时性） | GPIO0/GPIO1（UART0 TX/RX，I2C0 复用） | FreeRTOSConfig.h：configNUMBER_OF_CORES / configTICK_RATE_HZ / configUSE_PREEMPTION / configUSE_TIME_SLICING | vTaskDelay() | alarm_pool 资源耗尽导致 add_alarm_in_ms 失败 | `openocd -f interface/cmsis-dap.cfg -f target/rp2040.cfg` | R06-004-cross-peripheral-toolchain-scheduling-S3-6240 |
| 快照 4（调度与实时性） | GPIO2/GPIO3（I2C1 SDA/SCL/UART0） | configGENERATE_RUN_TIME_STATS / configUSE_TRACE_FACILITY / configCHECK_FOR_STACK_OVERFLOW | vTaskDelayUntil() | 栈水位不足在中断嵌套/打印时溢出 | `arm-none-eabi-objdump -d build/blink.elf / grep -A8 vTaskDelay` | R06-004-cross-peripheral-toolchain-scheduling-S4-5071 |
| 快照 5（调度与实时性） | GPIO4/GPIO5（I2C0 SDA/SCL） | SIO->FIFO_ST / FIFO_WR / FIFO_RD（跨核同步与测量） | xTaskGetTickCount() | hardware_alarm_claim: no free alarms（alarm_pool 用尽） | `cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH` | R06-004-cross-peripheral-toolchain-scheduling-S5-3033 |
| 快照 6（调度与实时性） | GPIO6–GPIO9（SPI0 常用） | TIMER->TIMELR/TIMEHR / ALARM（高精度时间戳与微秒测量） | uxTaskGetStackHighWaterMark() | panic: ...（assert/内存越界） | `ninja -C build` | R06-004-cross-peripheral-toolchain-scheduling-S6-5686 |
| 快照 7（调度与实时性） | GPIO10–GPIO13（SPI1） | SysTick（RTOS tick）/ SDK alarm_pool（alarm0–3） | vTaskGetRunTimeStats() | 双核负载不均或共享资源竞争导致周期性抖动 | `picotool info -a build/blink.uf2` | R06-004-cross-peripheral-toolchain-scheduling-S7-9797 |
| 快照 8（调度与实时性） | GPIO14/GPIO15（UART1/I2C1） | WATCHDOG->CTRL（调度卡死时的最后防线） | vTaskList() | 任务绑核后目标核被高优先级任务占满 | `picotool load -x build/blink.uf2` | R06-004-cross-peripheral-toolchain-scheduling-S8-8415 |
| 快照 9（调度与实时性） | 普通 GPIO 心跳/切换测试点（两核各一个测试点） | FreeRTOSConfig.h：configNUMBER_OF_CORES / configTICK_RATE_HZ / configUSE_PREEMPTION / configUSE_TIME_SLICING | xTaskCreatePinnedToCore() | SMP 下未使用锁保护共享全局变量/外设导致竞态 | `picotool reboot -u` | R06-004-cross-peripheral-toolchain-scheduling-S9-7007 |
| 快照 10（调度与实时性） | SWD/USB 调试（断言/日志/panic 输出） | configGENERATE_RUN_TIME_STATS / configUSE_TRACE_FACILITY / configCHECK_FOR_STACK_OVERFLOW | taskYIELD() | alarm_pool 资源耗尽导致 add_alarm_in_ms 失败 | `openocd -f interface/cmsis-dap.cfg -f target/rp2040.cfg` | R06-004-cross-peripheral-toolchain-scheduling-S10-2320 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `PERIOD=18ms JITTER=73us LOAD=48% SWITCH=11us DL=0x73` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-004-V255 |
| V2 | `PERIOD=23ms JITTER=24us LOAD=15% SWITCH=19us DL=0x40` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-004-V697 |
| V3 | `PERIOD=24ms JITTER=61us LOAD=53% SWITCH=24us DL=0xAB` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-004-V969 |
| V4 | `PERIOD=11ms JITTER=89us LOAD=58% SWITCH=6us DL=0xFC` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-004-V544 |
| V5 | `PERIOD=39ms JITTER=54us LOAD=70% SWITCH=23us DL=0x94` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-004-V473 |
| V6 | `PERIOD=4ms JITTER=166us LOAD=57% SWITCH=3us DL=0xE2` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-004-V627 |
| V7 | `PERIOD=16ms JITTER=113us LOAD=67% SWITCH=29us DL=0xD5` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-004-V109 |
| V8 | `PERIOD=13ms JITTER=103us LOAD=93% SWITCH=16us DL=0xAE` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-004-V693 |
| V9 | `PERIOD=3ms JITTER=189us LOAD=80% SWITCH=20us DL=0xAE` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-004-V610 |
| V10 | `PERIOD=39ms JITTER=136us LOAD=54% SWITCH=16us DL=0xA6` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-004-V740 |

## 来源与口径

- Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）
- Raspberry Pi RP2040 Datasheet（2024-08 版，GPIO/IO_BANK0/PADS_BANK0/TIMER/PWM/CLOCKS/WATCHDOG 章节）
- Espressif ESP32-C3 Series Datasheet v1.4 Pin Definitions
- Raspberry Pi RP2040 Technical Reference Manual（GPIO/IRQ/PIO/TIMER/PWM/WATCHDOG）

- 口径说明（R06-004-cross-peripheral-toolchain-scheduling）：适用 ESP32-C3 ↔ RP2040，主题「上下文切换时间测量」，域 调度与实时性 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-005（同系列同表型）](./r06-cross-peripheral-toolchain-005.md)
- [上一轮同类速查表 R05](./r05-cross-peripheral-toolchain-004.md)
