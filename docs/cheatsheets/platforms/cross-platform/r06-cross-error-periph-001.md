---
title: "跨平台错误码对照｜ESP32-S3 ↔ RK3568 外设/寄存器速查表：优先级与亲和性实验方法（ESP32-S3 ↔ RK3568 · R06-001）"
description: "ESP32-S3 ↔ RK3568 外设/寄存器速查表：优先级与亲和性实验方法；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、双平台对照表与 RTOS 差异表、双侧代码、易错边界与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/外设/寄存器"
  - "series/cross-error"
  - "topic/scheduling"
  - "scheduling"
  - "round/r06"
  - "rtos"
  - "interrupt-priority"
  - "clock"
  - "watchdog"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "外设/寄存器"
series: "cross-error"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32-S3 (ESP32-S3-WROOM-1 N16R8) ↔ RK3568 (RK3568（Rock 3A / 泰山派）) / R06 跨平台"
sources:
  - "Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "Rockchip RK3568 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）"
  - "Espressif ESP32-S3 Series Datasheet v1.9 Pin Definitions"
  - "Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档"
---

# 跨平台错误码对照｜ESP32-S3 ↔ RK3568 外设/寄存器速查表：优先级与亲和性实验方法（ESP32-S3 ↔ RK3568 · R06-001）

> **适用型号/版本**：ESP32-S3 ↔ RK3568（代表：ESP32-S3 ↔ RK3568）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-001 ｜ **本页**：R06-001-cross-error-peripheral-scheduling

## 适用范围与版本

- 适用型号：ESP32-S3 ↔ RK3568（本页 R06-001-cross-error-peripheral-scheduling）
- 芯片/内核：Xtensa LX7 双核 240 MHz + AI 向量指令 / ARM64 RK3568 四核 Cortex-A55 2.0 GHz（本页 R06-001-cross-error-peripheral-scheduling）
- 存储与 SDK：512 KB SRAM；模组典型 8/16 MB Flash，N16R8 含 8 MB Octal PSRAM / 1–8 GB LPDDR4/4X；ESP-IDF v5.5.x / arduino-esp32 3.3.x / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x（本页 R06-001-cross-error-peripheral-scheduling）
- 文档版本：ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9 / Rockchip RK3568 TRM / 板级 Device Tree（2026-12 核验）（本页 R06-001-cross-error-peripheral-scheduling）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 调度与实时性：优先级与亲和性实验方法（本页 R06-001-cross-error-peripheral-scheduling）
- 能力口径 A：ESP32-S3 的 调度与实时性 口径：ESP-IDF FreeRTOS（SMP 双核）；FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基；Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；时钟基线 80/160/240 MHz（CPU）+ APB 80 MHz（本页 R06-001-cross-error-peripheral-scheduling）
- 能力口径 B：RK3568 的 调度与实时性 口径：Linux 内核实时调度（PREEMPT_RT 自 Linux 6.12 主线合入；旧内核需 RT 补丁）；Rockchip RK3568 BSP/mainline 内核；用户态 cyclictest/chrt/taskset；Linux 调度策略：SCHED_OTHER（CFS）、SCHED_FIFO/SCHED_RR（实时优先级 1–99，数值越大越高）、SCHED_DEADLINE（runtime/deadline/period）；中断由 GIC/PLIC 分发并可设置 IRQ affinity；内核 CONFIG_HZ（常见 250/1000）与 NO_HZ_IDLE；ARM arch_timer 与 rockchip timer（RK3568）；用户态 timerfd/clock_gettime(CLOCK_MONOTONIC)；Linux /dev/watchdog（dw_wdt）+ wdctl 查询 + systemd RuntimeWatchdogSec；时钟基线 2.0 GHz（四核 A55）（本页 R06-001-cross-error-peripheral-scheduling）
- 表型/平台组：外设/寄存器（cross-platform / cross-error）（本页 R06-001-cross-error-peripheral-scheduling）
- 核验日期：2026-12-17（本页 R06-001-cross-error-peripheral-scheduling）
- 本页编号：R06-001-cross-error-peripheral-scheduling

## 12 个核心要点

1. **跨平台对照范围｜跨平台错误码对照：ESP32-S3 ↔ RK3568**：本页比较 ESP32-S3 与 RK3568 在「优先级与亲和性实验方法」（调度与实时性，关键词 调度）上的真实差异，核验日期 2026-12-17，本表编号 R06-001-cross-error-peripheral-scheduling；两侧 SDK/文档基线分别为 ESP-IDF v5.5.x / arduino-esp32 3.3.x 与 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x；同页覆盖 RTOS、中断优先级、时钟、看门狗与调度五类主题，所有对照均以两侧手册/RTOS/内核文档能力口径为准（本表 R06-001-cross-error-peripheral-scheduling）。
2. **RTOS/中断/时钟能力口径对照**：ESP32-S3：ESP-IDF FreeRTOS（SMP 双核）；FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基；Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；RK3568：Linux 内核实时调度（PREEMPT_RT 自 Linux 6.12 主线合入；旧内核需 RT 补丁）；Rockchip RK3568 BSP/mainline 内核；用户态 cyclictest/chrt/taskset；Linux 调度策略：SCHED_OTHER（CFS）、SCHED_FIFO/SCHED_RR（实时优先级 1–99，数值越大越高）、SCHED_DEADLINE（runtime/deadline/period）；中断由 GIC/PLIC 分发并可设置 IRQ affinity；内核 CONFIG_HZ（高发 250/1000）与 NO_HZ_IDLE；ARM arch_timer 与 rockchip timer（RK3568）；用户态 timerfd/clock_gettime(CLOCK_MONOTONIC)；Linux /dev/watchdog（dw_wdt）+ wdctl 查询 + systemd RuntimeWatchdogSec；先判断两侧 RTOS 内核/调度模型、中断控制器与看门狗类型，再决定任务 API 与设置宏的迁移方式；焦点 esp_timer / esp_cpu_get_cycle_count()（微秒与周期计数） 与 taskset -c 2 ./app（绑定 CPU2） 分别来自两侧，不能混用外设实例名（本表 R06-001-cross-error-peripheral-scheduling）。
3. **引脚/调试/电平与时钟约束对照**：ESP32-S3：GPIO3（strapping，JTAG 选择）；GPIO45/GPIO46（strapping，供电/启动）；RK3568：GPIO1_A0–GPIO1_D7（bank1，42 相应 GPIO1_B2）；GPIO2_A0–GPIO2_D7（bank2）；ESP32-S3：3.3 V；GPIO 非 5 V 耐压；RK3568：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；对照两侧调试接口/电平/复位/BOOT 与晶振匹配，迁移时建立逐引脚对照表（本表 R06-001-cross-error-peripheral-scheduling）。
4. **控制器/寄存器/中断优先级对照**：ESP32-S3：CONFIG_FREERTOS_IDLE_TIME_CORRECTION / CONFIG_FREERTOS_MAX_TASK_NAME_LEN（按 sdkconfig）；esp_timer / esp_cpu_get_cycle_count()（微秒与周期计数）；RK3568：/sys/fs/cgroup/cpuset.cpus.partition（cgroup v2 隔离）；/proc/sys/kernel/sched_rt_runtime_us（RT 带宽限制）；初始化按「时钟/复位 → 中断优先级/向量 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」重排，逐项以 ESP32-S3 Technical Reference Manual v1.7 与 Rockchip RK3568 TRM 和两侧 SDK 头文件查验复位值与保留位（本表 R06-001-cross-error-peripheral-scheduling）。
5. **API/命令与工具链对照**：ESP32-S3：esp_cpu_get_cycle_count()；vTaskDelay()；命令 `idf.py size-components`；RK3568：chrt -r 50 ./app（SCHED_RR）；taskset -c 2 ./app（绑定 CPU2）；命令 `gpiodetect`；阻塞/异步/回调语义、栈单位与设定宏要分别实现，命令版本以相应 SDK/内核帮助为准（本表 R06-001-cross-error-peripheral-scheduling）。
6. **主对照表、RTOS 差异表、双平台代码与复验方法**：主表 5 行按「优先级与亲和性实验方法」维度并列出 ESP32-S3 与 RK3568 的引脚/寄存器/API/错误/命令事实，RTOS 差异表按 RTOS API/中断优先级/时钟与 tick/看门狗/调度设定宏逐项对照，代码片段含 ESP32-S3 侧与 RK3568 侧两份最小示例，比对卡/快照/示例向量均带 R06-001-cross-error-peripheral-scheduling 定位码；先比对 esp_timer / esp_cpu_get_cycle_count()（微秒与周期计数） 与 taskset -c 2 ./app（绑定 CPU2） 的供电、时钟、栈预算与版本差异，按两侧分别跑最小用例并记录数据（本篇 R06-001-cross-error-peripheral-scheduling）。
7. **五类主题跨平台交叉对照**：除本域 调度与实时性（调度）外，同页还需查验 RTOS 内核与并发（RTOS）：ESP32-S3 运行 ESP-IDF v5.5.x 自带的 FreeRTOS，ESP32-S3 运用 ESP-IDF FreeRTOS …；RK3568 运行 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Deb…；中断优先级与响应（中断优先级）：ESP32-S3 中断体系：GPIO 中断矩阵 + 双核 Xtensa 中断分发（PRO/APP CPU），支持 GPIO_PINn_RE…；RK3568 中断体系：Linux GPIO 中断：设备树 gpio-keys/gpio-leds/外设节点设定 interrupt-…；时钟树与定时源（时钟）：ESP32-S3 时钟树：80/160/240 MHz（CPU）+ APB 80 MHz，主晶振经 PLL 倍频产生 CPU 时钟，APB…；RK3568 时钟：2.0 GHz（四核 A55），内核时钟源为 ARM arch_timer（或 RISC-V timer/SoC …；看门狗与复位安全（看门狗）：ESP32-S3 看门狗体系：Task Watchdog（TWDT，esp_task_wdt）监控一个或多个任务（涵盖 IDLE 任务，配…；RK3568 看门狗：Linux watchdog 子系统 /dev/watchdog（板级驱动：dw_wdt），应用或 watchd…；两侧 RTOS、中断优先级、时钟源、看门狗与调度策略不同，改一个接口或设定时要同步复核其余主题并保留两平台回归记录（本表 R06-001-cross-error-peripheral-scheduling）。
8. **模块接线、探针与保护对照**：ESP32-S3：按键中断实验（普通 GPIO + 10k 上拉 + 100nF 去抖，避开 strapping 引脚）；状态指示 LED（普通 GPIO + 330 Ω–1 kΩ 限流电阻）；RK3568：示波器/逻辑分析仪（GPIO 翻转、PWM 与中断测量，注意 3.3V 电平）；外接 RTC/看门狗或 GPIO 按键（按板卡 40-pin/排针，防止 5V 直连）；按两侧电平决定电平转换/分压（5V↔3.3V 按实际）、TX/RX 交叉、SWD/调试引脚保留、共地与去耦；示波器/逻辑分析仪探头共地，比较两侧接线差异并优先选两侧都易复用的调试与测试方案（本篇 R06-001-cross-error-peripheral-scheduling）。
9. **错误码/现象与定位方法对照**：ESP32-S3：ESP_ERR_INVALID_ARG（GPIO 26–32 用于 Flash）；高优先级任务不让出导致低优先级任务/IDLE 饥饿（最终触发 TWDT）；vTaskDelay(0) 只让出同优先级时间片，并非延时 0 ms 的可靠节拍；RK3568：实时线程优先级过高且忙等导致系统无法响应（RT throttling 触发）；CPU 隔离/中断亲和未设置导致抖动大；CPU 降频/热节流导致延迟飙升（需记录温度/频率）；把两侧错误归类为供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗，用 ESP32-S3 的 `idf.py --version` 与 RK3568 的 `gpioinfo` 留证（本表 R06-001-cross-error-peripheral-scheduling）。
10. **边界条件、版本与低功耗/安全对照**：ESP32-S3：ESP32-S3 的调度分析以 tick、任务优先级与阻塞原因为核心：通过 CONFIG_FREERTOS_GENERATE_RUN_TIME_STATS + vTaskGetRunTimeStats 观察 CPU 占比，用 uxTaskGetStackHighWaterMark 查栈余量，用 GPIO 翻转 + 逻辑分析仪测任务周期抖动；关闭/开启 Tickless Idle 会改变 tick 与唤醒行为，需重新测量功耗与定时误差；RK3568：RK3568（四核 Cortex-A55） 的 Linux 调度调优顺序：查明内核抢占型号（PREEMPT_RT/6.12+）、关闭无用服务与功耗管理干扰、isolcpus+nohz_full 隔离核心、将实时线程绑核并设 SCHED_FIFO + mlockall、中断亲和移出实时核、跑 cyclictest 记录 min/avg/max 与温度频率；注意 RT 线程务必阻塞等待事件而非忙等，且需设置 sched_rt_runtime_us 防系统饿死；低功耗需比较睡眠模式/唤醒源/调试器漏电，安全需按两侧量产要求关闭调试与默认口令；量产前以两侧 SDK/RTOS 版本复核边界条件与勘误（本表 R06-001-cross-error-peripheral-scheduling）。
11. **从 ESP32-S3 迁到 RK3568 的 5 步方法与复验**：步骤 1 对照引脚/调试/电平/供电与中断优先级并建立映射表；步骤 2 重写时钟树、定时器/tick、看门狗与控制器寄存器/接口；步骤 3 迁移 RTOS/线程/队列/信号量/定时器 API 与设定宏；步骤 4 对照错误码/复位标志/日志/逻辑分析仪波形定位；步骤 5 在 RK3568 上逐项复验任务周期、中断延迟、看门狗复位、低功耗与栈水位并记录版本与实测；任一步未通过都不算完成迁移，需回到对照表修订后再回归（本篇 R06-001-cross-error-peripheral-scheduling）。
12. **来源、核验日期与口径边界**：核验日期 2026-12-17，本表编号 R06-001-cross-error-peripheral-scheduling；ESP32-S3 依据 Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL） 与 Espressif ESP32-S3 Series Datasheet v1.9 Pin Definitions，RK3568 依据 Rockchip RK3568 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验） 与 Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档；未在两侧官方手册/RTOS/内核文档/勘误核到的差异不得用于量产签核；对照表与双平台示例中的参数需按各自手册与实板条件复测，记录型号、板卡版本、供电、时钟源、固件/SDK 版本与仪器（本表 R06-001-cross-error-peripheral-scheduling）。

## 对照表

| 对照维度 | ESP32-S3 做法/事实 | RK3568 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| RTOS/中断控制器寄存器 | ESP32-S3：CONFIG_FREERTOS_IDLE_TIME_CORRECTION / CONFIG_FREERTOS_MAX_TASK_NAME_LEN（按 sdkconfig） | RK3568：/sys/fs/cgroup/cpuset.cpus.partition（cgroup v2 隔离） | ESP32-S3 与 RK3568 的差异：ESP32-S3 的调度分析以 tick、任务优先级与阻塞原因为核心：通过 CONFIG_FREERTOS_GENERATE_RUN_TIME_STATS + vTaskGetRunTimeStats 观察 CPU 占比，用 uxTaskGetStackHighWaterMark 查栈余量，用 GPIO 翻转 + 逻辑分析仪测任务周期抖动；RK3568（四核 Cortex-A55） 的 Linux 调度调优顺序：确认内核抢占型号（PREEMPT_RT/6.12+）、关闭无用服务与功耗管理干扰、isolcpus+nohz_full 隔离核心、将实时线程绑核并设 SCHED_FIFO + mlockall、中断亲和移出实时核、跑 cyclictest 记录 min/avg/max 与温度频率；对照两侧寄存器/接口/命令后再在 RK3568 侧跑最小验证（优先级与亲和性实验方法）。 |
| 时钟/复位/定时器寄存器 | ESP32-S3：esp_timer / esp_cpu_get_cycle_count()（微秒与周期计数） | RK3568：/proc/sys/kernel/sched_rt_runtime_us（RT 带宽限制） | ESP32-S3 与 RK3568 的差异：关闭/开启 Tickless Idle 会改变 tick 与唤醒行为，需重新测量功耗与定时误差；注意 RT 线程必须阻塞等待事件而非忙等，且需设置 sched_rt_runtime_us 防系统饿死；对照两侧寄存器/接口/命令后再在 RK3568 侧跑最小验证（优先级与亲和性实验方法）。 |
| 看门狗/低功耗寄存器 | ESP32-S3：RTC_CNTL_STATE0_REG（低功耗调度与唤醒） | RK3568：/sys/kernel/tracing/（ftrace 事件开关，按内核配置） | ESP32-S3 与 RK3568 的差异：高优先级实时任务应使用 vTaskDelayUntil 保持周期并避免动态内存分配；PREEMPT_RT 自 Linux 6.12 合入主线，旧版内核需按板卡/发行版确认是否带 RT 补丁；对照两侧寄存器/接口/命令后再在 RK3568 侧跑最小验证（优先级与亲和性实验方法）。 |
| 状态/错误标志 | ESP32-S3：portMAX_DELAY 永久阻塞且无取消/超时，导致任务无法退出或资源不释放 | RK3568：cyclictest 结果未记录内核/负载/时长/频率，无法复现或对比 | ESP32-S3 与 RK3568 的差异：ESP32-S3 的调度分析以 tick、任务优先级与阻塞原因为核心：通过 CONFIG_FREERTOS_GENERATE_RUN_TIME_STATS + vTaskGetRunTimeStats 观察 CPU 占比，用 uxTaskGetStackHighWaterMark 查栈余量，用 GPIO 翻转 + 逻辑分析仪测任务周期抖动；RK3568（四核 Cortex-A55） 的 Linux 调度调优顺序：确认内核抢占型号（PREEMPT_RT/6.12+）、关闭无用服务与功耗管理干扰、isolcpus+nohz_full 隔离核心、将实时线程绑核并设 SCHED_FIFO + mlockall、中断亲和移出实时核、跑 cyclictest 记录 min/avg/max 与温度频率；对照两侧寄存器/接口/命令后再在 RK3568 侧跑最小验证（优先级与亲和性实验方法）。 |
| 配置顺序与回读 | ESP32-S3：FreeRTOS 配置：CONFIG_FREERTOS_HZ / CONFIG_FREERTOS_USE_TICKLESS_IDLE / CONFIG_FREERTOS_GENERATE_RUN_TIME_STATS | RK3568：/sys/kernel/debug/sched/features（按内核版本） | ESP32-S3 与 RK3568 的差异：关闭/开启 Tickless Idle 会改变 tick 与唤醒行为，需重新测量功耗与定时误差；注意 RT 线程必须阻塞等待事件而非忙等，且需设置 sched_rt_runtime_us 防系统饿死；对照两侧寄存器/接口/命令后再在 RK3568 侧跑最小验证（优先级与亲和性实验方法）。 |

## RTOS/中断/时钟/看门狗/调度差异对照

| RTOS/中断/时钟/看门狗/调度维度 | ESP32-S3 事实 | RK3568 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| RTOS 内核与 API | ESP32-S3：ESP-IDF FreeRTOS（SMP 双核）；架构/存储：Xtensa LX7 双核 240 MHz + AI 向量指令；512 KB SRAM；模组典型 8/16 MB Flash，N16R8 含 8 MB Octal PSRAM | RK3568：Linux 内核实时调度（PREEMPT_RT 自 Linux 6.12 主线合入；旧内核需 RT 补丁）；Rockchip RK3568 BSP/mainline 内核；用户态 cyclictest/chrt/taskset；架构/存储：ARM64 RK3568 四核 Cortex-A55 2.0 GHz；1–8 GB LPDDR4/4X | 把 ESP32-S3 的任务/队列/信号量/定时器调用改写为 RK3568 对应 API，核对栈单位、内核与内存模型（优先级与亲和性实验方法） |
| 中断优先级 | ESP32-S3：FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；GPIO 中断矩阵 + 双核 Xtensa 中断分发（PRO/APP CPU） | RK3568：Linux 调度策略：SCHED_OTHER（CFS）、SCHED_FIFO/SCHED_RR（实时优先级 1–99，数值越大越高）、SCHED_DEADLINE（runtime/deadline/period）；中断由 GIC/PLIC 分发并可设置 IRQ affinity；中断需在 pinctrl 中设为 GPIO 功能并配置上下拉，避免悬浮抖动 | 列出中断源表并按 RK3568 的优先级位数/向量规则重排，复测抢占关系与 ISR 延迟 |
| 时钟与 tick | ESP32-S3：80/160/240 MHz（CPU）+ APB 80 MHz；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基 | RK3568：2.0 GHz（四核 A55）；内核 CONFIG_HZ（常见 250/1000）与 NO_HZ_IDLE；ARM arch_timer 与 rockchip timer（RK3568）；用户态 timerfd/clock_gettime(CLOCK_MONOTONIC) | 按 RK3568 时钟树重算分频/tick/看门狗时钟，实测节拍与漂移 |
| 看门狗 | ESP32-S3：Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；ULP-RISC-V 协处理器可在低功耗域运行 | RK3568：Linux /dev/watchdog（dw_wdt）+ wdctl 查询 + systemd RuntimeWatchdogSec；注意 eMMC/SD 数据落盘 | 对照 RK3568 看门狗启动/喂狗/复位标志流程，喂狗不得依赖最低优先级任务 |
| 调度与配置宏 | ESP32-S3：CONFIG_FREERTOS_HZ / configMAX_SYSCALL_INTERRUPT_PRIORITY / CONFIG_ESP_TASK_WDT_TIMEOUT_S；任务栈以字节计（xTaskCreate 的 usStackDepth 在 ESP-IDF 中为字节），用 uxTaskGetStackHighWaterMark 检查余量；ESP-IDF v5.5.x / arduino-esp32 3.3.x | RK3568：CONFIG_PREEMPT_RT / isolcpus= / nohz_full= / irqaffinity=（extlinux/extlinux.conf 或 boot.scr）/ RuntimeWatchdogSec=；用户线程栈默认 8 MB（ulimit -s）但实时线程需 mlockall 锁定内存避免缺页抖动；内核栈固定大小按架构；Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x | 把 ESP32-S3 静态配置迁移到 RK3568 配置宏/设备树/Kconfig，复测调度抖动与栈水位 |

## 命令 / 代码片段

### ESP32-S3 侧片段

```c
// ESP-IDF v5.5.x · ESP32-S3 · ESP32-S3-WROOM-1 N16R8 · R06-001
// 主题: 优先级与亲和性实验方法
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

### RK3568 侧片段

```bash
# R06-001 · RK3568 · 调度与实时性 | 核验日期 2026-12-17
# 适用: RK3568（Rock 3A / 泰山派） | OS/内核: Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x
# 主题: 优先级与亲和性实验方法 | 命令/接口名按实机替换，先读 --help/manual
set -u
cat /proc/sys/kernel/sched_rt_runtime_us
gpiodetect
gpioinfo
gpioget -c gpiochip0 42
gpioset -c gpiochip0 42=1
gpiomon -c gpiochip0 42
dtc -I dtb -O dts /boot/dtbs/$(uname -r)/rockchip/board.dtb > board.dts
echo 'verify R06-001 scheduling rockchip done'
```

## 使用与核验建议

处理 ESP32-S3 ↔ RK3568（ESP32-S3 ↔ RK3568）的「优先级与亲和性实验方法」时，把 /proc/sys/kernel/sched_rt_runtime_us（RT 带宽限制） 作为入口、taskset -c 2 ./app（绑定 CPU2） 作为交叉核对项，按对照表与代码片段做最小 RTOS/实时性联调（本表 R06-001-cross-error-peripheral-scheduling）。 本页为跨平台对照，涉及 ESP32-S3 与 RK3568；迁移前先比较两侧的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与电平，再按 5 步复验；宜先按适用范围与版本比对数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小复验；R06-001 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R06-001-cross-error-peripheral-scheduling）。

## 易错点与边界条件

- 实时线程优先级过高且忙等导致系统无法响应（RT throttling 触发）（本表 R06-001-cross-error-peripheral-scheduling 观察项）。
- CPU 隔离/中断亲和未设置导致抖动大（本篇 R06-001-cross-error-peripheral-scheduling 观察项）。
- CPU 降频/热节流导致延迟飙升（需记录温度/频率）（本篇 R06-001-cross-error-peripheral-scheduling 观察项）。
- 电气边界：ESP32-S3：3.3 V；GPIO 非 5 V 耐压；RK3568：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V，焦点 /proc/sys/kernel/sched_rt_runtime_us（RT 带宽限制） 的驱动能力、上下拉、耐压与复位/启动约束按本表数据手册复核，实板异常先断电量测再上电（本表 R06-001-cross-error-peripheral-scheduling）。
- 版本边界：R06-001-cross-error-peripheral-scheduling 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/RTOS 设定在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本篇 R06-001-cross-error-peripheral-scheduling）。

## 迁移提示

- 本表为跨平台对照，涉及 ESP32-S3 与 RK3568；迁移前先比较两侧的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与电平，再按 5 步验证；本页 R06-001-cross-error-peripheral-scheduling 迁移前先核对「优先级与亲和性实验方法」涉及的 RTOS/中断优先级/时钟/看门狗/调度差异（焦点 /proc/sys/kernel/sched_rt_runtime_us（RT 带宽限制） 与 taskset -c 2 ./app（绑定 CPU2）），先跑最小任务/中断/定时/看门狗用例，再逐项验证周期抖动、栈水位与低功耗；差异对照见下方 5 步方法。

## 从 ESP32-S3 迁到 RK3568 的 5 步方法与验证

- 步骤 1（引脚/调试/电平）：对照 ESP32-S3 与 RK3568 的调试接口、引脚复用、电平与供电，建立逐引脚映射表并标出 /proc/sys/kernel/sched_rt_runtime_us（RT 带宽限制） 与 taskset -c 2 ./app（绑定 CPU2） 的差异（R06-001-cross-error-peripheral-scheduling）。
- 步骤 2（时钟/中断/看门狗/寄存器）：把 ESP32-S3 的时钟树、中断优先级与看门狗配置改写为 RK3568 对应寄存器/接口，逐项回读并测节拍（R06-001-cross-error-peripheral-scheduling）。
- 步骤 3（RTOS/API/配置宏）：把 ESP32-S3 的 esp_cpu_get_cycle_count() 改写为 RK3568 的 chrt -r 50 ./app（SCHED_RR），迁移任务/队列/信号量/定时器与配置宏（R06-001-cross-error-peripheral-scheduling）。
- 步骤 4（错误码/日志/波形）：对照两侧 ESP_ERR_INVALID_ARG（GPIO 26–32 用于 Flash） 与 实时线程优先级过高且忙等导致系统无法响应（RT throttling 触发），用 `idf.py size-components` 与 `gpiodetect` 留证并定位（R06-001-cross-error-peripheral-scheduling）。
- 步骤 5（验证/回归）：在 RK3568 上验证任务周期、中断延迟、看门狗复位、低功耗与栈水位，记录两侧版本、实测值与失败案例，未通过则回到对照表修订（R06-001-cross-error-peripheral-scheduling）。

## R06 RTOS/中断/时钟实作任务单（R06-001）

- 任务 A（ESP32-S3 ↔ RK3568）：围绕「优先级与亲和性实验方法」在 /proc/sys/kernel/sched_rt_runtime_us（RT 带宽限制） 上搭建最小复验，记录 `gpiodetect` 的输出，并复核 `/proc/sys/kernel/sched_rt_runtime_us（RT 带宽限制）` 的读回值（R06-001-cross-error-peripheral-scheduling）。
- 任务 B：以 taskset -c 2 ./app（绑定 CPU2） 作交叉查验，对照 `/sys/kernel/tracing/（ftrace 事件开关，按内核设置）` 与 `调试串口/SSH（监控 CPU/温度/频率）` 查验时钟/电平/中断优先级/看门狗状态标志，记录 R06-001 实测数据与日志（R06-001-cross-error-peripheral-scheduling）。
- 任务 C：构造「pinctrl 设定冲突导致外设不工作（同一引脚被多节点复用）」边界场景，按本表定位步骤排查并用 `gpioget -c gpiochip0 42` 复验，保留修改前后寄存器/日志/波形截图（R06-001-cross-error-peripheral-scheduling）。
- 验收记录：型号 ESP32-S3 ↔ RK3568｜SDK ESP-IDF v5.5.x｜文档 ESP32-S3 Technical Reference Manual v1.7｜主题：调度与实时性（交叉五类）｜R06-001｜本篇 R06-001-cross-error-peripheral-scheduling｜核验人/日期：______。

```bash
# R06-001 复核命令单 | ESP32-S3 ↔ RK3568 | ESP32-S3 ↔ RK3568
# 主题: 优先级与亲和性实验方法 | 域: 调度与实时性 | 焦点: /proc/sys/kernel/sched_rt_runtime_us（RT 带宽限制）
gpiomon -c gpiochip0 42
dtc -I dtb -O dts /boot/dtbs/$(uname -r)/rockchip/board.dtb > board.dts
cat /sys/kernel/debug/pinctrl/pinctrl-rockchip-pinctrl/pinmux-pins
ls /sys/class/pwm/
echo 'verify R06-001 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | GPIO2_A0–GPIO2_D7（bank2）；GPIO4_A0–GPIO4_D7（bank4，按封装可用） | /sys/fs/cgroup/cpuset.cpus.partition（cgroup v2 隔离） / GPIO1_A0–GPIO1_D7（bank1，42 对应 GPIO1_B2） 的复用、电平、调试口与时钟约束 | R06-001-P077 |
| RTOS/中断/时钟配置（示例） | 优先级示例 1；tick 示例 10 ms；超时示例 1291 ms | /proc/sched_debug（调度器调试信息，若启用）与 /proc/schedstat / /sys/devices/system/cpu/cpu*/cpufreq/scaling_governor；示例位域 0x42，按 ESP32-S3 Technical Reference Manual v1.7 读回 | R06-001-R912 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 1922 ms；栈/队列深度示例 4 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-001-T005 |
| 保护/恢复与错误项 | 错误示例：CPU 隔离/中断亲和未配置导致抖动大；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-001-E192 |
| 复核命令与证据 | `gpiodetect` | ESP32-S3 ↔ RK3568；保留日志/波形/寄存器读回与版本 | R06-001-C922 |

- 本页核对顺序：GPIO2_A0–GPIO2_D7（bank2） → /proc/sched_debug（调度器调试信息，若启用）与 /proc/schedstat → CPU 隔离/中断亲和未配置导致抖动大 → `gpiodetect`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-001-cross-error-peripheral-scheduling）。
- 本页唯一编号：R06-001-cross-error-peripheral-scheduling-0109；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 GPIO1_A0–GPIO1_D7（bank1，42 对应 GPIO1_B2）（本页 R06-001-cross-error-peripheral-scheduling）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（调度与实时性） | GPIO0_A0–GPIO0_D7（bank0） | /proc/sched_debug（调度器调试信息，若启用）与 /proc/schedstat | sched_setscheduler(pid, SCHED_FIFO, &param) | gpioset 报 EBUSY（line 被驱动占用，如 gpio-keys/LED） | `gpioset -c gpiochip0 42=1` | R06-001-cross-error-peripheral-scheduling-S1-0067 |
| 快照 2（调度与实时性） | GPIO1_A0–GPIO1_D7（bank1，42 对应 GPIO1_B2） | /sys/kernel/debug/sched/features（按内核版本） | pthread_setschedparam() | pinctrl 配置冲突导致外设不工作（同一引脚被多节点复用） | `gpiomon -c gpiochip0 42` | R06-001-cross-error-peripheral-scheduling-S2-2005 |
| 快照 3（调度与实时性） | GPIO2_A0–GPIO2_D7（bank2） | /sys/devices/system/cpu/cpu*/cpufreq/scaling_governor | perf sched record / perf sched latency | 实时线程未锁内存导致缺页抖动（mlockall 失败/限制不足） | `dtc -I dtb -O dts /boot/dtbs/$(uname -r)/rockchip/board.dtb > board.dts` | R06-001-cross-error-peripheral-scheduling-S3-2427 |
| 快照 4（调度与实时性） | GPIO3_A0–GPIO3_D7（bank3） | /sys/fs/cgroup/cpuset.cpus.partition（cgroup v2 隔离） | trace-cmd record -e sched_switch | 实时线程优先级过高且忙等导致系统无法响应（RT throttling 触发） | `cat /sys/kernel/debug/pinctrl/pinctrl-rockchip-pinctrl/pinmux-pins` | R06-001-cross-error-peripheral-scheduling-S4-8990 |
| 快照 5（调度与实时性） | GPIO4_A0–GPIO4_D7（bank4，按封装可用） | /proc/sys/kernel/sched_rt_runtime_us（RT 带宽限制） | chrt -f 80 ./app（SCHED_FIFO） | CPU 隔离/中断亲和未配置导致抖动大 | `ls /sys/class/pwm/` | R06-001-cross-error-peripheral-scheduling-S5-0600 |
| 快照 6（调度与实时性） | GPIO 心跳测试点（实时任务翻转，示波器/逻辑分析仪测周期抖动） | /sys/kernel/tracing/（ftrace 事件开关，按内核配置） | chrt -r 50 ./app（SCHED_RR） | CPU 降频/热节流导致延迟飙升（需记录温度/频率） | `cyclictest -m -S -p 80 -i 200 -D 10s -h 200 2>/dev/null // echo '需安装 rt-tests'` | R06-001-cross-error-peripheral-scheduling-S6-5469 |
| 快照 7（调度与实时性） | 调试串口/SSH（监控 CPU/温度/频率） | /proc/sched_debug（调度器调试信息，若启用）与 /proc/schedstat | taskset -c 2 ./app（绑定 CPU2） | cyclictest 结果未记录内核/负载/时长/频率，无法复现或对比 | `gpiodetect` | R06-001-cross-error-peripheral-scheduling-S7-6087 |
| 快照 8（调度与实时性） | 电流表/USB 功率计（调频与功耗权衡） | /sys/kernel/debug/sched/features（按内核版本） | cyclictest -m -S -p 80 -i 200 -D 60s -h 400 | gpioinfo 显示 line 未命名/找不到目标引脚（DT pinctrl 未配置或 line 名称缺失） | `gpioinfo` | R06-001-cross-error-peripheral-scheduling-S8-7117 |
| 快照 9（调度与实时性） | GPIO0_A0–GPIO0_D7（bank0） | /sys/devices/system/cpu/cpu*/cpufreq/scaling_governor | sched_setscheduler(pid, SCHED_FIFO, &param) | gpioset 报 EBUSY（line 被驱动占用，如 gpio-keys/LED） | `gpioget -c gpiochip0 42` | R06-001-cross-error-peripheral-scheduling-S9-8674 |
| 快照 10（调度与实时性） | GPIO1_A0–GPIO1_D7（bank1，42 对应 GPIO1_B2） | /sys/fs/cgroup/cpuset.cpus.partition（cgroup v2 隔离） | pthread_setschedparam() | pinctrl 配置冲突导致外设不工作（同一引脚被多节点复用） | `gpioset -c gpiochip0 42=1` | R06-001-cross-error-peripheral-scheduling-S10-3725 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `PERIOD=38ms JITTER=103us LOAD=8% SWITCH=1us DL=0xD0` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-001-V057 |
| V2 | `PERIOD=3ms JITTER=14us LOAD=35% SWITCH=24us DL=0xF8` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-001-V630 |
| V3 | `PERIOD=14ms JITTER=51us LOAD=28% SWITCH=23us DL=0x0F` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-001-V314 |
| V4 | `PERIOD=1ms JITTER=44us LOAD=87% SWITCH=7us DL=0x24` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-001-V658 |
| V5 | `PERIOD=44ms JITTER=53us LOAD=71% SWITCH=8us DL=0xD5` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-001-V523 |
| V6 | `PERIOD=3ms JITTER=147us LOAD=72% SWITCH=24us DL=0xFA` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-001-V429 |
| V7 | `PERIOD=47ms JITTER=108us LOAD=58% SWITCH=12us DL=0x51` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-001-V180 |
| V8 | `PERIOD=8ms JITTER=84us LOAD=16% SWITCH=19us DL=0x0C` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-001-V473 |
| V9 | `PERIOD=34ms JITTER=142us LOAD=53% SWITCH=1us DL=0xEC` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-001-V653 |
| V10 | `PERIOD=42ms JITTER=199us LOAD=5% SWITCH=3us DL=0x1C` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-001-V829 |

## 来源与口径

- Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Rockchip RK3568 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）
- Espressif ESP32-S3 Series Datasheet v1.9 Pin Definitions
- Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档

- 口径说明（R06-001-cross-error-peripheral-scheduling）：适用 ESP32-S3 ↔ RK3568，主题「优先级与亲和性实验方法」，域 调度与实时性 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-002（同系列同表型）](./r06-cross-error-periph-002.md)
- [上一轮同类速查表 R05](./r05-cross-error-periph-001.md)
