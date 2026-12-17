---
title: "跨平台外设/寄存器对照｜ESP32-C3 ↔ 全志 H3 错误码速查表：看门狗与调度健康监控（ESP32-C3 ↔ 全志 H3 · R06-004）"
description: "ESP32-C3 ↔ 全志 H3 错误码速查表：看门狗与调度健康监控；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、双平台对照表与 RTOS 差异表、双侧代码、易错边界与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/错误码"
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
sheet_type: "错误码"
series: "cross-peripheral"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32-C3 (ESP32-C3-WROOM-02) ↔ 全志 H3 (Allwinner H3（Orange Pi PC/Zero）) / R06 跨平台"
sources:
  - "Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）"
  - "Allwinner H3 Datasheet 与 User Manual（GPIO/PWM/CCU 章节，2026-12 核验）"
  - "Espressif ESP32-C3 Series Datasheet v1.4 Pin Definitions"
  - "Allwinner Linux mainline pinctrl-sunxi / pwm-sunxi 文档与内核绑定"
---

# 跨平台外设/寄存器对照｜ESP32-C3 ↔ 全志 H3 错误码速查表：看门狗与调度健康监控（ESP32-C3 ↔ 全志 H3 · R06-004）

> **适用型号/版本**：ESP32-C3 ↔ 全志 H3（代表：ESP32-C3 ↔ 全志 H3）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-004 ｜ **本页**：R06-004-cross-peripheral-error-scheduling

## 适用范围与版本

- 适用型号：ESP32-C3 ↔ 全志 H3（本页 R06-004-cross-peripheral-error-scheduling）
- 芯片/内核：RISC-V RV32IMC 单核 160 MHz / ARM Allwinner H3 四核 Cortex-A7（本页 R06-004-cross-peripheral-error-scheduling）
- 存储与 SDK：400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口 / 512 MB–1 GB DDR3；ESP-IDF v5.5.x / arduino-esp32 3.3.x / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x（本页 R06-004-cross-peripheral-error-scheduling）
- 文档版本：ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4 / Allwinner H3 Datasheet 与 User Manual / 板级 Device Tree（2026-12 核验）（本页 R06-004-cross-peripheral-error-scheduling）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 调度与实时性：看门狗与调度健康监控（本页 R06-004-cross-peripheral-error-scheduling）
- 能力口径 A：ESP32-C3 的 调度与实时性 口径：ESP-IDF FreeRTOS（单核）；FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基；Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；时钟基线 160 MHz（CPU）+ APB 80 MHz（本页 R06-004-cross-peripheral-error-scheduling）
- 能力口径 B：全志 H3 的 调度与实时性 口径：Linux 内核实时调度（PREEMPT_RT 自 Linux 6.12 主线合入；旧内核需 RT 补丁）；Allwinner H3 mainline/Armbian 内核；用户态 cyclictest/chrt/taskset；Linux 调度策略：SCHED_OTHER（CFS）、SCHED_FIFO/SCHED_RR（实时优先级 1–99，数值越大越高）、SCHED_DEADLINE（runtime/deadline/period）；中断由 GIC/PLIC 分发并可设置 IRQ affinity；内核 CONFIG_HZ（常见 250/1000）与 NO_HZ_IDLE；ARM arch_timer 与 sunxi timer（H3）；用户态 timerfd/clock_gettime(CLOCK_MONOTONIC)；Linux /dev/watchdog（sunxi_wdt）+ wdctl 查询 + systemd RuntimeWatchdogSec；时钟基线 1.2 GHz（四核 A7）（本页 R06-004-cross-peripheral-error-scheduling）
- 表型/平台组：错误码（cross-platform / cross-peripheral）（本页 R06-004-cross-peripheral-error-scheduling）
- 核验日期：2026-12-17（本页 R06-004-cross-peripheral-error-scheduling）
- 本页编号：R06-004-cross-peripheral-error-scheduling

## 12 个核心要点

1. **跨平台对照范围｜跨平台外设/寄存器对照：ESP32-C3 ↔ 全志 H3**：本页比较 ESP32-C3 与 全志 H3 在「看门狗与调度健康监控」（调度与实时性，关键词 调度）上的真实差异，核验日期 2026-12-17，本篇编号 R06-004-cross-peripheral-error-scheduling；两侧 SDK/文档基线分别为 ESP-IDF v5.5.x / arduino-esp32 3.3.x 与 Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x；同页覆盖 RTOS、中断优先级、时钟、看门狗与调度五类主题，所有对照均以两侧手册/RTOS/内核文档能力口径为准（本篇 R06-004-cross-peripheral-error-scheduling）。
2. **RTOS/中断/时钟能力口径对照**：ESP32-C3：ESP-IDF FreeRTOS（单核）；FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基；Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；全志 H3：Linux 内核实时调度（PREEMPT_RT 自 Linux 6.12 主线合入；旧内核需 RT 补丁）；Allwinner H3 mainline/Armbian 内核；用户态 cyclictest/chrt/taskset；Linux 调度策略：SCHED_OTHER（CFS）、SCHED_FIFO/SCHED_RR（实时优先级 1–99，数值越大越高）、SCHED_DEADLINE（runtime/deadline/period）；中断由 GIC/PLIC 分发并可设置 IRQ affinity；内核 CONFIG_HZ（高发 250/1000）与 NO_HZ_IDLE；ARM arch_timer 与 sunxi timer（H3）；用户态 timerfd/clock_gettime(CLOCK_MONOTONIC)；Linux /dev/watchdog（sunxi_wdt）+ wdctl 查询 + systemd RuntimeWatchdogSec；先判断两侧 RTOS 内核/调度模型、中断控制器与看门狗类型，再决定任务 API 与设置宏的迁移方式；焦点 CONFIG_FREERTOS_IDLE_TIME_CORRECTION / CONFIG_FREERTOS_MAX_TASK_NAME_LEN（按 sdkconfig） 与 pinctrl 设置冲突导致引脚无输出（DT 中同一引脚功能重复） 分别来自两侧，不能混用外设实例名（本表 R06-004-cross-peripheral-error-scheduling）。
3. **引脚/调试/电平与时钟约束对照**：ESP32-C3：普通 GPIO 任务心跳测试点（高优先级任务翻转，逻辑分析仪测周期抖动）；UART0 日志（vTaskList/vTaskGetRunTimeStats 输出）；全志 H3：板级 40-pin 排针（按板卡引脚图）；板载 LED/按键（gpio-leds/gpio-keys）；ESP32-C3：3.3 V；GPIO 非 5 V 耐压；全志 H3：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；对照两侧调试接口/电平/复位/BOOT 与晶振匹配，迁移时建立逐引脚对照表（本篇 R06-004-cross-peripheral-error-scheduling）。
4. **控制器/寄存器/中断优先级对照**：ESP32-C3：任务状态/水位：uxTaskGetStackHighWaterMark() / eTaskGetState() / vTaskGetRunTimeStats()；FreeRTOS 设定：CONFIG_FREERTOS_HZ / CONFIG_FREERTOS_USE_TICKLESS_IDLE / CONFIG_FREERTOS_GENERATE_RUN_TIME_STATS；全志 H3：/proc/sched_debug（调度器调试信息，若启用）与 /proc/schedstat；/sys/kernel/debug/sched/features（按内核版本）；初始化按「时钟/复位 → 中断优先级/向量 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」重排，逐项以 ESP32-C3 Technical Reference Manual v1.3 与 Allwinner H3 Datasheet 与 User Manual 和两侧 SDK 头文件查验复位值与保留位（本表 R06-004-cross-peripheral-error-scheduling）。
5. **API/命令与工具链对照**：ESP32-C3：uxTaskGetStackHighWaterMark()；eTaskGetState()；命令 `idf.py menuconfig`；全志 H3：perf sched record / perf sched latency；trace-cmd record -e sched_switch；命令 `gpiodetect`；阻塞/异步/回调语义、栈单位与设置宏要分别实现，命令版本以相应 SDK/内核帮助为准（本篇 R06-004-cross-peripheral-error-scheduling）。
6. **主对照表、RTOS 差异表、双平台代码与测试方法**：主表 5 行按「看门狗与调度健康监控」维度并且列出 ESP32-C3 与 全志 H3 的引脚/寄存器/API/错误/命令事实，RTOS 差异表按 RTOS API/中断优先级/时钟与 tick/看门狗/调度设置宏逐项对照，代码片段含 ESP32-C3 侧与 全志 H3 侧两份最小示例，复核卡/快照/示例向量均带 R06-004-cross-peripheral-error-scheduling 定位码；先复核 CONFIG_FREERTOS_IDLE_TIME_CORRECTION / CONFIG_FREERTOS_MAX_TASK_NAME_LEN（按 sdkconfig） 与 pinctrl 设置冲突导致引脚无输出（DT 中同一引脚功能重复） 的供电、时钟、栈预算与版本差异，按两侧分别跑最小用例并记录数据（本表 R06-004-cross-peripheral-error-scheduling）。
7. **五类主题跨平台交叉对照**：除本域 调度与实时性（调度）外，同页还需查验 RTOS 内核与并发（RTOS）：ESP32-C3 运行 ESP-IDF v5.5.x 自带的 FreeRTOS，ESP32-C3 采用 ESP-IDF FreeRTOS …；全志 H3 Allwinner H3（四核 Cortex-A7） 运行 Linux 6.1/6.6 mainline（pinctrl…；中断优先级与响应（中断优先级）：ESP32-C3 中断体系：GPIO 中断矩阵 + RISC-V CLIC 中断控制器（ESP-IDF 封装），GPIO_PINn_REG…；全志 H3 Allwinner H3（四核 Cortex-A7） 中断体系：Linux GPIO 中断：设备树 interrupt-…；时钟树与定时源（时钟）：ESP32-C3 时钟树：160 MHz（CPU）+ APB 80 MHz，主晶振经 PLL 倍频产生 CPU 时钟，APB 时钟驱动 T…；全志 H3 Allwinner H3（四核 Cortex-A7） 时钟：1.2 GHz（四核 A7），内核时钟源为 ARM arch…；看门狗与复位安全（看门狗）：ESP32-C3 看门狗体系：Task Watchdog（TWDT，esp_task_wdt）监控一个或多个任务（涵盖 IDLE 任务，配…；全志 H3 Allwinner H3（四核 Cortex-A7） 看门狗：Linux watchdog 子系统 /dev/watch…；两侧 RTOS、中断优先级、时钟源、看门狗与调度策略不同，改一个接口或设置时要同步复核其余主题并保留两平台回归记录（本篇 R06-004-cross-peripheral-error-scheduling）。
8. **模块接线、探针与保护对照**：ESP32-C3：ESP32-C3 开发板 USB 串口/JTAG（UART0 日志 + 下载，3.3V 共地）；逻辑分析仪或示波器探头（测 SysTick/中断 GPIO 翻转与任务切换时延）；全志 H3：高质量电源与散热（PREEMPT_RT/cyclictest 压测时防止降频）；USB-TTL 调试串口（3.3V，TX/RX 交叉共地）或 SSH 网络登录；按两侧电平决定电平转换/分压（5V↔3.3V 按实际）、TX/RX 交叉、SWD/调试引脚保留、共地与去耦；示波器/逻辑分析仪探头共地，比较两侧接线差异并优先选两侧都易复用的调试与测试方案（本表 R06-004-cross-peripheral-error-scheduling）。
9. **错误码/现象与定位方法对照**：ESP32-C3：单核任务优先级/时间片设置不当导致任务饥饿或周期抖动；栈水位不足导致打印/浮点/中断嵌套时栈溢出；ESP_ERR_INVALID_ARG（GPIO 大于 21 或 GPIO11–17 为 Flash）；全志 H3：gpioset EBUSY（引脚被 gpio-keys/leds/外设驱动占用）；pinctrl 设置冲突导致引脚无输出（DT 中同一引脚功能重复）；实时线程未锁内存导致缺页抖动（mlockall 失败/限制不足）；把两侧错误归类为供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗，用 ESP32-C3 的 `idf.py build` 与 全志 H3 的 `gpioinfo` 留证（本表 R06-004-cross-peripheral-error-scheduling）。
10. **边界条件、版本与低功耗/安全对照**：ESP32-C3：ESP32-C3 的调度分析以 tick、任务优先级与阻塞原因为核心：通过 CONFIG_FREERTOS_GENERATE_RUN_TIME_STATS + vTaskGetRunTimeStats 观察 CPU 占比，用 uxTaskGetStackHighWaterMark 查栈余量，用 GPIO 翻转 + 逻辑分析仪测任务周期抖动；关闭/开启 Tickless Idle 会改变 tick 与唤醒行为，需重新测量功耗与定时误差；全志 H3：Allwinner H3（四核 Cortex-A7） 的 Linux 调度调优顺序：查明内核抢占型号（PREEMPT_RT/6.12+）、关闭无用服务与功耗管理干扰、isolcpus+nohz_full 隔离核心、将实时线程绑核并设 SCHED_FIFO + mlockall、中断亲和移出实时核、跑 cyclictest 记录 min/avg/max 与温度频率；注意 RT 线程务必阻塞等待事件而非忙等，且需设置 sched_rt_runtime_us 防系统饿死；低功耗需比较睡眠模式/唤醒源/调试器漏电，安全需按两侧量产要求关闭调试与默认口令；量产前以两侧 SDK/RTOS 版本复核边界条件与勘误（本表 R06-004-cross-peripheral-error-scheduling）。
11. **从 ESP32-C3 迁到 全志 H3 的 5 步方法与测试**：步骤 1 对照引脚/调试/电平/供电与中断优先级并建立映射表；步骤 2 重写时钟树、定时器/tick、看门狗与控制器寄存器/接口；步骤 3 迁移 RTOS/线程/队列/信号量/定时器 API 与设定宏；步骤 4 对照错误码/复位标志/日志/逻辑分析仪波形定位；步骤 5 在 全志 H3 上逐项测试任务周期、中断延迟、看门狗复位、低功耗与栈水位并记录版本与实测；任一步未通过都不算完成迁移，需回到对照表修订后再回归（本篇 R06-004-cross-peripheral-error-scheduling）。
12. **来源、核验日期与口径边界**：核验日期 2026-12-17，本篇编号 R06-004-cross-peripheral-error-scheduling；ESP32-C3 根据 Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL） 与 Espressif ESP32-C3 Series Datasheet v1.4 Pin Definitions，全志 H3 根据 Allwinner H3 Datasheet 与 User Manual（GPIO/PWM/CCU 章节，2026-12 核验） 与 Allwinner Linux mainline pinctrl-sunxi / pwm-sunxi 文档与内核绑定；未在两侧官方手册/RTOS/内核文档/勘误核到的差异不得用于量产签核；对照表与双平台示例中的参数需按各自手册与实板条件复测，记录型号、板卡版本、供电、时钟源、固件/SDK 版本与仪器（本篇 R06-004-cross-peripheral-error-scheduling）。

## 对照表

| 对照维度 | ESP32-C3 做法/事实 | 全志 H3 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| 中断/优先级错误 | ESP32-C3：单核任务优先级/时间片配置不当导致任务饥饿或周期抖动 | 全志 H3：gpioset EBUSY（引脚被 gpio-keys/leds/外设驱动占用） | ESP32-C3 与 全志 H3 的差异：ESP32-C3 的调度分析以 tick、任务优先级与阻塞原因为核心：通过 CONFIG_FREERTOS_GENERATE_RUN_TIME_STATS + vTaskGetRunTimeStats 观察 CPU 占比，用 uxTaskGetStackHighWaterMark 查栈余量，用 GPIO 翻转 + 逻辑分析仪测任务周期抖动；Allwinner H3（四核 Cortex-A7） 的 Linux 调度调优顺序：确认内核抢占型号（PREEMPT_RT/6.12+）、关闭无用服务与功耗管理干扰、isolcpus+nohz_full 隔离核心、将实时线程绑核并设 SCHED_FIFO + mlockall、中断亲和移出实时核、跑 cyclictest 记录 min/avg/max 与温度频率；对照两侧寄存器/接口/命令后再在 全志 H3 侧跑最小验证（看门狗与调度健康监控）。 |
| 时钟/时基错误 | ESP32-C3：栈水位不足导致打印/浮点/中断嵌套时栈溢出 | 全志 H3：pinctrl 配置冲突导致引脚无输出（DT 中同一引脚功能重复） | ESP32-C3 与 全志 H3 的差异：关闭/开启 Tickless Idle 会改变 tick 与唤醒行为，需重新测量功耗与定时误差；注意 RT 线程必须阻塞等待事件而非忙等，且需设置 sched_rt_runtime_us 防系统饿死；对照两侧寄存器/接口/命令后再在 全志 H3 侧跑最小验证（看门狗与调度健康监控）。 |
| 栈/异常崩溃 | ESP32-C3：ESP_ERR_INVALID_ARG（GPIO 大于 21 或 GPIO11–17 为 Flash） | 全志 H3：实时线程未锁内存导致缺页抖动（mlockall 失败/限制不足） | ESP32-C3 与 全志 H3 的差异：高优先级实时任务应使用 vTaskDelayUntil 保持周期并避免动态内存分配；PREEMPT_RT 自 Linux 6.12 合入主线，旧版内核需按板卡/发行版确认是否带 RT 补丁；对照两侧寄存器/接口/命令后再在 全志 H3 侧跑最小验证（看门狗与调度健康监控）。 |
| 看门狗复位 | ESP32-C3：高优先级任务不让出导致低优先级任务/IDLE 饥饿（最终触发 TWDT） | 全志 H3：实时线程优先级过高且忙等导致系统无法响应（RT throttling 触发） | ESP32-C3 与 全志 H3 的差异：ESP32-C3 的调度分析以 tick、任务优先级与阻塞原因为核心：通过 CONFIG_FREERTOS_GENERATE_RUN_TIME_STATS + vTaskGetRunTimeStats 观察 CPU 占比，用 uxTaskGetStackHighWaterMark 查栈余量，用 GPIO 翻转 + 逻辑分析仪测任务周期抖动；Allwinner H3（四核 Cortex-A7） 的 Linux 调度调优顺序：确认内核抢占型号（PREEMPT_RT/6.12+）、关闭无用服务与功耗管理干扰、isolcpus+nohz_full 隔离核心、将实时线程绑核并设 SCHED_FIFO + mlockall、中断亲和移出实时核、跑 cyclictest 记录 min/avg/max 与温度频率；对照两侧寄存器/接口/命令后再在 全志 H3 侧跑最小验证（看门狗与调度健康监控）。 |
| 任务/调度错误 | ESP32-C3：vTaskDelay(0) 只让出同优先级时间片，并非延时 0 ms 的可靠节拍 | 全志 H3：CPU 隔离/中断亲和未配置导致抖动大 | ESP32-C3 与 全志 H3 的差异：关闭/开启 Tickless Idle 会改变 tick 与唤醒行为，需重新测量功耗与定时误差；注意 RT 线程必须阻塞等待事件而非忙等，且需设置 sched_rt_runtime_us 防系统饿死；对照两侧寄存器/接口/命令后再在 全志 H3 侧跑最小验证（看门狗与调度健康监控）。 |

## RTOS/中断/时钟/看门狗/调度差异对照

| RTOS/中断/时钟/看门狗/调度维度 | ESP32-C3 事实 | 全志 H3 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| RTOS 内核与 API | ESP32-C3：ESP-IDF FreeRTOS（单核）；架构/存储：RISC-V RV32IMC 单核 160 MHz；400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口 | 全志 H3：Linux 内核实时调度（PREEMPT_RT 自 Linux 6.12 主线合入；旧内核需 RT 补丁）；Allwinner H3 mainline/Armbian 内核；用户态 cyclictest/chrt/taskset；架构/存储：ARM Allwinner H3 四核 Cortex-A7；512 MB–1 GB DDR3 | 把 ESP32-C3 的任务/队列/信号量/定时器调用改写为 全志 H3 对应 API，核对栈单位、内核与内存模型（看门狗与调度健康监控） |
| 中断优先级 | ESP32-C3：FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；GPIO 中断矩阵 + RISC-V CLIC 中断控制器（ESP-IDF 封装） | 全志 H3：Linux 调度策略：SCHED_OTHER（CFS）、SCHED_FIFO/SCHED_RR（实时优先级 1–99，数值越大越高）、SCHED_DEADLINE（runtime/deadline/period）；中断由 GIC/PLIC 分发并可设置 IRQ affinity；Linux GPIO 中断：设备树 interrupt-parent = &lt;&pio> 与 interrupts 属性 | 列出中断源表并按 全志 H3 的优先级位数/向量规则重排，复测抢占关系与 ISR 延迟 |
| 时钟与 tick | ESP32-C3：160 MHz（CPU）+ APB 80 MHz；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基 | 全志 H3：1.2 GHz（四核 A7）；内核 CONFIG_HZ（常见 250/1000）与 NO_HZ_IDLE；ARM arch_timer 与 sunxi timer（H3）；用户态 timerfd/clock_gettime(CLOCK_MONOTONIC) | 按 全志 H3 时钟树重算分频/tick/看门狗时钟，实测节拍与漂移 |
| 看门狗 | ESP32-C3：Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；Light-sleep / Deep-sleep | 全志 H3：Linux /dev/watchdog（sunxi_wdt）+ wdctl 查询 + systemd RuntimeWatchdogSec；D1 板（Lichee RV）低功耗支持取决于 Tina/mainline 与 PMIC | 对照 全志 H3 看门狗启动/喂狗/复位标志流程，喂狗不得依赖最低优先级任务 |
| 调度与配置宏 | ESP32-C3：CONFIG_FREERTOS_HZ / configMAX_SYSCALL_INTERRUPT_PRIORITY / CONFIG_ESP_TASK_WDT_TIMEOUT_S；任务栈以字节计（xTaskCreate 的 usStackDepth 在 ESP-IDF 中为字节），用 uxTaskGetStackHighWaterMark 检查余量；ESP-IDF v5.5.x / arduino-esp32 3.3.x | 全志 H3：CONFIG_PREEMPT_RT / isolcpus= / nohz_full= / irqaffinity=（boot.scr 或 extlinux.conf）/ RuntimeWatchdogSec=；用户线程栈默认 8 MB（ulimit -s）但实时线程需 mlockall 锁定内存避免缺页抖动；内核栈固定大小按架构；Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x | 把 ESP32-C3 静态配置迁移到 全志 H3 配置宏/设备树/Kconfig，复测调度抖动与栈水位 |

## 命令 / 代码片段

### ESP32-C3 侧片段

```c
// ESP-IDF v5.5.x · ESP32-C3 · ESP32-C3-WROOM-02 · R06-004
// 主题: 看门狗与调度健康监控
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
    xTaskCreate(periodic_task, "period", 4096, NULL, 15, NULL);
    (void)esp_timer_get_time();
}
```

### 全志 H3 侧片段

```bash
# R06-004 · 全志 H3 · 调度与实时性 | 核验日期 2026-12-17
# 适用: Allwinner H3（Orange Pi PC/Zero） | OS/内核: Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x
# 主题: 看门狗与调度健康监控 | 命令/接口名按实机替换，先读 --help/manual
set -u
dtc -I dtb -O dts /boot/dtb/allwinner/board.dtb > board.dts
cat /sys/kernel/debug/pinctrl/*/pinmux-pins
ls /sys/class/pwm/
echo 0 > /sys/class/pwm/pwmchip0/export
cat /sys/class/thermal/thermal_zone0/temp
dmesg | grep -i sunxi
cyclictest -m -S -p 80 -i 200 -D 10s -h 200 2>/dev/null || echo '需安装 rt-tests'
echo 'verify R06-004 scheduling allwinner done'
```

## 使用与核验建议

联调 ESP32-C3 ↔ 全志 H3（ESP32-C3 ↔ 全志 H3）的「看门狗与调度健康监控」前，先读清 散热片/风扇（持续 RT 压测防止降频） 与 pinctrl 设置冲突导致引脚无输出（DT 中同一引脚功能重复） 的复用/时钟/优先级/供电约束，再执行代码片段与测试清单（本表 R06-004-cross-peripheral-error-scheduling）。 本页为跨平台对照，涉及 ESP32-C3 与 全志 H3；迁移前先比较两侧的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与电平，再按 5 步测试；宜先按适用范围与版本查验数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小测试；R06-004 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R06-004-cross-peripheral-error-scheduling）。

## 易错点与边界条件

- gpioset EBUSY（引脚被 gpio-keys/leds/外设驱动占用）（本篇 R06-004-cross-peripheral-error-scheduling 观察项）。
- pinctrl 设置冲突导致引脚无输出（DT 中同一引脚功能重复）（本表 R06-004-cross-peripheral-error-scheduling 观察项）。
- 实时线程未锁内存导致缺页抖动（mlockall 失败/限制不足）（本表 R06-004-cross-peripheral-error-scheduling 观察项）。
- 设置边界：散热片/风扇（持续 RT 压测以免降频） 与 pinctrl 设置冲突导致引脚无输出（DT 中同一引脚功能重复） 不可直接照搬其他型号/RTOS 版本的优先级、时钟、栈或看门狗设置，需按 ESP32-C3 Technical Reference Manual v1.3 对照复位值与保留位（本篇 R06-004-cross-peripheral-error-scheduling）。
- 版本边界：R06-004-cross-peripheral-error-scheduling 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/RTOS 设置在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本篇 R06-004-cross-peripheral-error-scheduling）。

## 迁移提示

- 本表为跨平台对照，涉及 ESP32-C3 与 全志 H3；迁移前先比较两侧的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与电平，再按 5 步验证；本页 R06-004-cross-peripheral-error-scheduling 迁移前先核对「看门狗与调度健康监控」涉及的 RTOS/中断优先级/时钟/看门狗/调度差异（焦点 散热片/风扇（持续 RT 压测避免降频） 与 pinctrl 配置冲突导致引脚无输出（DT 中同一引脚功能重复）），先跑最小任务/中断/定时/看门狗用例，再逐项验证周期抖动、栈水位与低功耗；差异对照见下方 5 步方法。

## 从 ESP32-C3 迁到 全志 H3 的 5 步方法与验证

- 步骤 1（引脚/调试/电平）：对照 ESP32-C3 与 全志 H3 的调试接口、引脚复用、电平与供电，建立逐引脚映射表并标出 散热片/风扇（持续 RT 压测避免降频） 与 pinctrl 配置冲突导致引脚无输出（DT 中同一引脚功能重复） 的差异（R06-004-cross-peripheral-error-scheduling）。
- 步骤 2（时钟/中断/看门狗/寄存器）：把 ESP32-C3 的时钟树、中断优先级与看门狗配置改写为 全志 H3 对应寄存器/接口，逐项回读并测节拍（R06-004-cross-peripheral-error-scheduling）。
- 步骤 3（RTOS/API/配置宏）：把 ESP32-C3 的 uxTaskGetStackHighWaterMark() 改写为 全志 H3 的 perf sched record / perf sched latency，迁移任务/队列/信号量/定时器与配置宏（R06-004-cross-peripheral-error-scheduling）。
- 步骤 4（错误码/日志/波形）：对照两侧 单核任务优先级/时间片配置不当导致任务饥饿或周期抖动 与 gpioset EBUSY（引脚被 gpio-keys/leds/外设驱动占用），用 `idf.py menuconfig` 与 `gpiodetect` 留证并定位（R06-004-cross-peripheral-error-scheduling）。
- 步骤 5（验证/回归）：在 全志 H3 上验证任务周期、中断延迟、看门狗复位、低功耗与栈水位，记录两侧版本、实测值与失败案例，未通过则回到对照表修订（R06-004-cross-peripheral-error-scheduling）。

## R06 RTOS/中断/时钟实作任务单（R06-004）

- 任务 A（ESP32-C3 ↔ 全志 H3）：围绕「看门狗与调度健康监控」在 散热片/风扇（持续 RT 压测以免降频） 上搭建最小测试，记录 `gpiodetect` 的输出，并查验 `/sys/kernel/debug/sched/features（按内核版本）` 的读回值（R06-004-cross-peripheral-error-scheduling）。
- 任务 B：以 pinctrl 设置冲突导致引脚无输出（DT 中同一引脚功能重复） 作交叉核对，对照 `/sys/devices/system/cpu/cpu*/cpufreq/scaling_governor` 与 `散热片/风扇（持续 RT 压测以免降频）` 核对时钟/电平/中断优先级/看门狗状态标志，记录 R06-004 实测数据与日志（R06-004-cross-peripheral-error-scheduling）。
- 任务 C：构造「cyclictest 结果未记录内核/负载/时长/频率，无法复现或对比」边界场景，按本篇定位步骤排查并用 `gpioget -c gpiochip0 6` 复验，保留修改前后寄存器/日志/波形截图（R06-004-cross-peripheral-error-scheduling）。
- 验收记录：型号 ESP32-C3 ↔ 全志 H3｜SDK ESP-IDF v5.5.x｜文档 ESP32-C3 Technical Reference Manual v1.3｜主题：调度与实时性（交叉五类）｜R06-004｜本表 R06-004-cross-peripheral-error-scheduling｜核验人/日期：______。

```bash
# R06-004 复核命令单 | ESP32-C3 ↔ 全志 H3 | ESP32-C3 ↔ 全志 H3
# 主题: 看门狗与调度健康监控 | 域: 调度与实时性 | 焦点: 散热片/风扇（持续 RT 压测避免降频）
gpiomon -c gpiochip0 6
dtc -I dtb -O dts /boot/dtb/allwinner/board.dtb > board.dts
cat /sys/kernel/debug/pinctrl/*/pinmux-pins
ls /sys/class/pwm/
echo 'verify R06-004 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | 散热片/风扇（持续 RT 压测避免降频）；板载 LED/按键（gpio-leds/gpio-keys） | /proc/sched_debug（调度器调试信息，若启用）与 /proc/schedstat / 板级 40-pin 排针（按板卡引脚图） 的复用、电平、调试口与时钟约束 | R06-004-P424 |
| RTOS/中断/时钟配置（示例） | 优先级示例 14；tick 示例 10 ms；超时示例 1864 ms | /sys/fs/cgroup/cpuset.cpus.partition（cgroup v2 隔离） / /sys/kernel/tracing/（ftrace 事件开关，按内核配置）；示例位域 0x11，按 ESP32-C3 Technical Reference Manual v1.3 读回 | R06-004-R865 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 1785 ms；栈/队列深度示例 4 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-004-T146 |
| 保护/恢复与错误项 | 错误示例：pinctrl 配置冲突导致引脚无输出（DT 中同一引脚功能重复）；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-004-E893 |
| 复核命令与证据 | `gpiodetect` | ESP32-C3 ↔ 全志 H3；保留日志/波形/寄存器读回与版本 | R06-004-C923 |

- 本页核对顺序：散热片/风扇（持续 RT 压测避免降频） → /sys/fs/cgroup/cpuset.cpus.partition（cgroup v2 隔离） → pinctrl 配置冲突导致引脚无输出（DT 中同一引脚功能重复） → `gpiodetect`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-004-cross-peripheral-error-scheduling）。
- 本页唯一编号：R06-004-cross-peripheral-error-scheduling-6719；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 板级 40-pin 排针（按板卡引脚图）（本页 R06-004-cross-peripheral-error-scheduling）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（调度与实时性） | 板载 LED/按键（gpio-leds/gpio-keys） | /sys/fs/cgroup/cpuset.cpus.partition（cgroup v2 隔离） | chrt -r 50 ./app（SCHED_RR） | CPU 降频/热节流导致延迟飙升（需记录温度/频率） | `gpioset -c gpiochip0 6=1` | R06-004-cross-peripheral-error-scheduling-S1-3596 |
| 快照 2（调度与实时性） | GPIO 心跳测试点（实时任务翻转，示波器/逻辑分析仪测周期抖动） | /proc/sys/kernel/sched_rt_runtime_us（RT 带宽限制） | taskset -c 2 ./app（绑定 CPU2） | cyclictest 结果未记录内核/负载/时长/频率，无法复现或对比 | `gpiomon -c gpiochip0 6` | R06-004-cross-peripheral-error-scheduling-S2-1638 |
| 快照 3（调度与实时性） | 调试串口/SSH（监控 CPU/温度/频率） | /sys/kernel/tracing/（ftrace 事件开关，按内核配置） | cyclictest -m -S -p 80 -i 200 -D 60s -h 400 | gpioinfo 找不到/line 编号与 bank×32+pin 不一致（驱动 base/SoC 差异，需以 gpioinfo 为准） | `dtc -I dtb -O dts /boot/dtb/allwinner/board.dtb > board.dts` | R06-004-cross-peripheral-error-scheduling-S3-9893 |
| 快照 4（调度与实时性） | 电流表/USB 功率计（调频与功耗权衡） | /proc/sched_debug（调度器调试信息，若启用）与 /proc/schedstat | sched_setscheduler(pid, SCHED_FIFO, &param) | gpioset EBUSY（引脚被 gpio-keys/leds/外设驱动占用） | `cat /sys/kernel/debug/pinctrl/*/pinmux-pins` | R06-004-cross-peripheral-error-scheduling-S4-5220 |
| 快照 5（调度与实时性） | 散热片/风扇（持续 RT 压测避免降频） | /sys/kernel/debug/sched/features（按内核版本） | pthread_setschedparam() | pinctrl 配置冲突导致引脚无输出（DT 中同一引脚功能重复） | `ls /sys/class/pwm/` | R06-004-cross-peripheral-error-scheduling-S5-1179 |
| 快照 6（调度与实时性） | 板级 40-pin 排针（按板卡引脚图） | /sys/devices/system/cpu/cpu*/cpufreq/scaling_governor | perf sched record / perf sched latency | 实时线程未锁内存导致缺页抖动（mlockall 失败/限制不足） | `cyclictest -m -S -p 80 -i 200 -D 10s -h 200 2>/dev/null // echo '需安装 rt-tests'` | R06-004-cross-peripheral-error-scheduling-S6-9590 |
| 快照 7（调度与实时性） | 板载 LED/按键（gpio-leds/gpio-keys） | /sys/fs/cgroup/cpuset.cpus.partition（cgroup v2 隔离） | trace-cmd record -e sched_switch | 实时线程优先级过高且忙等导致系统无法响应（RT throttling 触发） | `gpiodetect` | R06-004-cross-peripheral-error-scheduling-S7-3440 |
| 快照 8（调度与实时性） | GPIO 心跳测试点（实时任务翻转，示波器/逻辑分析仪测周期抖动） | /proc/sys/kernel/sched_rt_runtime_us（RT 带宽限制） | chrt -f 80 ./app（SCHED_FIFO） | CPU 隔离/中断亲和未配置导致抖动大 | `gpioinfo` | R06-004-cross-peripheral-error-scheduling-S8-7589 |
| 快照 9（调度与实时性） | 调试串口/SSH（监控 CPU/温度/频率） | /sys/kernel/tracing/（ftrace 事件开关，按内核配置） | chrt -r 50 ./app（SCHED_RR） | CPU 降频/热节流导致延迟飙升（需记录温度/频率） | `gpioget -c gpiochip0 6` | R06-004-cross-peripheral-error-scheduling-S9-8514 |
| 快照 10（调度与实时性） | 电流表/USB 功率计（调频与功耗权衡） | /proc/sched_debug（调度器调试信息，若启用）与 /proc/schedstat | taskset -c 2 ./app（绑定 CPU2） | cyclictest 结果未记录内核/负载/时长/频率，无法复现或对比 | `gpioset -c gpiochip0 6=1` | R06-004-cross-peripheral-error-scheduling-S10-3787 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `PERIOD=16ms JITTER=153us LOAD=85% SWITCH=17us DL=0xE7` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-004-V636 |
| V2 | `PERIOD=3ms JITTER=91us LOAD=81% SWITCH=13us DL=0xAA` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-004-V368 |
| V3 | `PERIOD=41ms JITTER=107us LOAD=77% SWITCH=1us DL=0x0C` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-004-V378 |
| V4 | `PERIOD=7ms JITTER=73us LOAD=5% SWITCH=6us DL=0x76` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-004-V608 |
| V5 | `PERIOD=23ms JITTER=81us LOAD=70% SWITCH=20us DL=0xD7` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-004-V760 |
| V6 | `PERIOD=31ms JITTER=186us LOAD=54% SWITCH=27us DL=0x25` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-004-V583 |
| V7 | `PERIOD=36ms JITTER=160us LOAD=31% SWITCH=4us DL=0xF1` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-004-V249 |
| V8 | `PERIOD=10ms JITTER=87us LOAD=8% SWITCH=10us DL=0x5D` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-004-V490 |
| V9 | `PERIOD=37ms JITTER=64us LOAD=74% SWITCH=24us DL=0xFE` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-004-V179 |
| V10 | `PERIOD=14ms JITTER=120us LOAD=58% SWITCH=13us DL=0xC5` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-004-V610 |

## 来源与口径

- Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）
- Allwinner H3 Datasheet 与 User Manual（GPIO/PWM/CCU 章节，2026-12 核验）
- Espressif ESP32-C3 Series Datasheet v1.4 Pin Definitions
- Allwinner Linux mainline pinctrl-sunxi / pwm-sunxi 文档与内核绑定

- 口径说明（R06-004-cross-peripheral-error-scheduling）：适用 ESP32-C3 ↔ 全志 H3，主题「看门狗与调度健康监控」，域 调度与实时性 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-005（同系列同表型）](./r06-cross-peripheral-error-005.md)
- [上一轮同类速查表 R05](./r05-cross-peripheral-error-004.md)
