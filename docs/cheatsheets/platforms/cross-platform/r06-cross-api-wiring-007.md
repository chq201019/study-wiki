---
title: "跨平台 API 对照｜ESP32 classic ↔ 全志 H3 模块接线速查表：流缓冲区与消息缓冲区（ESP32 classic ↔ 全志 H3 · R06-007）"
description: "ESP32 classic ↔ 全志 H3 模块接线速查表：流缓冲区与消息缓冲区；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、双平台对照表与 RTOS 差异表、双侧代码、易错边界与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/模块接线"
  - "series/cross-api"
  - "topic/rtos"
  - "rtos"
  - "round/r06"
  - "interrupt-priority"
  - "clock"
  - "watchdog"
  - "scheduling"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "模块接线"
series: "cross-api"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32 classic (ESP32-WROOM-32E) ↔ 全志 H3 (Allwinner H3（Orange Pi PC/Zero）) / R06 跨平台"
sources:
  - "Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "Allwinner H3 Datasheet 与 User Manual（GPIO/PWM/CCU 章节，2026-12 核验）"
  - "Espressif ESP32 Series Datasheet v4.6 Pin Definitions"
  - "Allwinner Linux mainline pinctrl-sunxi / pwm-sunxi 文档与内核绑定"
---

# 跨平台 API 对照｜ESP32 classic ↔ 全志 H3 模块接线速查表：流缓冲区与消息缓冲区（ESP32 classic ↔ 全志 H3 · R06-007）

> **适用型号/版本**：ESP32 classic ↔ 全志 H3（代表：ESP32 classic ↔ 全志 H3）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-007 ｜ **本页**：R06-007-cross-api-wiring-rtos

## 适用范围与版本

- 适用型号：ESP32 classic ↔ 全志 H3（本页 R06-007-cross-api-wiring-rtos）
- 芯片/内核：Xtensa LX6 双核 240 MHz / ARM Allwinner H3 四核 Cortex-A7（本页 R06-007-cross-api-wiring-rtos）
- 存储与 SDK：520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM） / 512 MB–1 GB DDR3；ESP-IDF v5.5.x / arduino-esp32 3.3.x / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x（本页 R06-007-cross-api-wiring-rtos）
- 文档版本：ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6 / Allwinner H3 Datasheet 与 User Manual / 板级 Device Tree（2026-12 核验）（本页 R06-007-cross-api-wiring-rtos）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 RTOS 内核与并发：流缓冲区与消息缓冲区（本页 R06-007-cross-api-wiring-rtos）
- 能力口径 A：ESP32 classic 的 RTOS 内核与并发 口径：ESP-IDF FreeRTOS（SMP 双核）；FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基；Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；时钟基线 80/160/240 MHz（CPU）+ APB 80 MHz（本页 R06-007-cross-api-wiring-rtos）
- 能力口径 B：全志 H3 的 RTOS 内核与并发 口径：Linux 内核实时调度（PREEMPT_RT 自 Linux 6.12 主线合入；旧内核需 RT 补丁）；Allwinner H3 mainline/Armbian 内核；用户态 cyclictest/chrt/taskset；Linux 调度策略：SCHED_OTHER（CFS）、SCHED_FIFO/SCHED_RR（实时优先级 1–99，数值越大越高）、SCHED_DEADLINE（runtime/deadline/period）；中断由 GIC/PLIC 分发并可设置 IRQ affinity；内核 CONFIG_HZ（常见 250/1000）与 NO_HZ_IDLE；ARM arch_timer 与 sunxi timer（H3）；用户态 timerfd/clock_gettime(CLOCK_MONOTONIC)；Linux /dev/watchdog（sunxi_wdt）+ wdctl 查询 + systemd RuntimeWatchdogSec；时钟基线 1.2 GHz（四核 A7）（本页 R06-007-cross-api-wiring-rtos）
- 表型/平台组：模块接线（cross-platform / cross-api）（本页 R06-007-cross-api-wiring-rtos）
- 核验日期：2026-12-17（本页 R06-007-cross-api-wiring-rtos）
- 本页编号：R06-007-cross-api-wiring-rtos

## 12 个核心要点

1. **跨平台对照范围｜跨平台 API 对照：ESP32 classic ↔ 全志 H3**：本页比较 ESP32 classic 与 全志 H3 在「流缓冲区与消息缓冲区」（RTOS 内核与并发，关键词 RTOS）上的真实差异，核验日期 2026-12-17，本篇编号 R06-007-cross-api-wiring-rtos；两侧 SDK/文档基线分别为 ESP-IDF v5.5.x / arduino-esp32 3.3.x 与 Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x；同页覆盖 RTOS、中断优先级、时钟、看门狗与调度五类主题，所有对照均以两侧手册/RTOS/内核文档能力口径为准（本篇 R06-007-cross-api-wiring-rtos）。
2. **RTOS/中断/时钟能力口径对照**：ESP32 classic：ESP-IDF FreeRTOS（SMP 双核）；FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基；Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；全志 H3：Linux 内核实时调度（PREEMPT_RT 自 Linux 6.12 主线合入；旧内核需 RT 补丁）；Allwinner H3 mainline/Armbian 内核；用户态 cyclictest/chrt/taskset；Linux 调度策略：SCHED_OTHER（CFS）、SCHED_FIFO/SCHED_RR（实时优先级 1–99，数值越大越高）、SCHED_DEADLINE（runtime/deadline/period）；中断由 GIC/PLIC 分发并可设置 IRQ affinity；内核 CONFIG_HZ（高发 250/1000）与 NO_HZ_IDLE；ARM arch_timer 与 sunxi timer（H3）；用户态 timerfd/clock_gettime(CLOCK_MONOTONIC)；Linux /dev/watchdog（sunxi_wdt）+ wdctl 查询 + systemd RuntimeWatchdogSec；先判断两侧 RTOS 内核/调度模型、中断控制器与看门狗类型，再决定任务 API 与设置宏的迁移方式；焦点 GPIO39（仅输入 ADC1_CH3/VN） 与 chrt 报 Operation not permitted（缺 CAP_SYS_NICE/rtprio 限制） 分别来自两侧，不能混用外设实例名（本篇 R06-007-cross-api-wiring-rtos）。
3. **引脚/调试/电平与时钟约束对照**：ESP32 classic：GPIO34（仅输入 ADC1_CH6）；GPIO35（仅输入 ADC1_CH7）；全志 H3：板级 40-pin 排针（按板卡引脚图）；I2C/SPI/UART/TWI 复用引脚；ESP32 classic：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表查明）；全志 H3：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；对照两侧调试接口/电平/复位/BOOT 与晶振匹配，迁移时建立逐引脚对照表（本表 R06-007-cross-api-wiring-rtos）。
4. **控制器/寄存器/中断优先级对照**：ESP32 classic：中断矩阵映射寄存器（按型号 TRM：DPORT/INTERRUPT_CORE0 命名）；任务栈/堆：FreeRTOS heap（heap_1–heap_5 经 CONFIG_FREERTOS_MEM_ALLOC 选择）；全志 H3：cgroup v2：/sys/fs/cgroup/cpuset/ 与 cpu.max（按发行版内核启用）；实时性复验：cyclictest / rtla / hwlatdetect（rt-tests 包）；初始化按「时钟/复位 → 中断优先级/向量 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」重排，逐项以 ESP32 Technical Reference Manual v5.3 与 Allwinner H3 Datasheet 与 User Manual 和两侧 SDK 头文件查验复位值与保留位（本篇 R06-007-cross-api-wiring-rtos）。
5. **API/命令与工具链对照**：ESP32 classic：xSemaphoreCreateBinary() / xSemaphoreTake()；xSemaphoreCreateMutex()；命令 `openocd -f board/esp32-wrover-kit-3.3v.cfg`；全志 H3：chrt -f 80 ./realtime_app；cat /proc/sys/kernel/sched_rt_runtime_us；命令 `dmesg / grep -i sunxi`；阻塞/异步/回调语义、栈单位与设置宏要分别实现，命令版本以相应 SDK/内核帮助为准（本篇 R06-007-cross-api-wiring-rtos）。
6. **主对照表、RTOS 差异表、双平台代码与复验方法**：主表 5 行按「流缓冲区与消息缓冲区」维度并列出 ESP32 classic 与 全志 H3 的引脚/寄存器/API/错误/命令事实，RTOS 差异表按 RTOS API/中断优先级/时钟与 tick/看门狗/调度设定宏逐项对照，代码片段含 ESP32 classic 侧与 全志 H3 侧两份最小示例，复核卡/快照/示例向量均带 R06-007-cross-api-wiring-rtos 定位码；联调前复核 GPIO39（仅输入 ADC1_CH3/VN） 与 chrt 报 Operation not permitted（缺 CAP_SYS_NICE/rtprio 限制） 的供电、时钟、栈预算与版本差异，按两侧分别跑最小用例并记录数据（本篇 R06-007-cross-api-wiring-rtos）。
7. **五类主题跨平台交叉对照**：除本域 RTOS 内核与并发（RTOS）外，同页还需查验 中断优先级与响应（中断优先级）：ESP32 classic 中断体系：GPIO 中断矩阵（GPIO_PINn_REG.INT_ENA + GPIO_STATUS），32 个 GPI…；全志 H3 Allwinner H3（四核 Cortex-A7） 中断体系：Linux GPIO 中断：设备树 interrupt-…；时钟树与定时源（时钟）：ESP32 classic 时钟树：80/160/240 MHz（CPU）+ APB 80 MHz，主晶振经 PLL 倍频产生 CPU 时钟，APB…；全志 H3 Allwinner H3（四核 Cortex-A7） 时钟：1.2 GHz（四核 A7），内核时钟源为 ARM arch…；看门狗与复位安全（看门狗）：ESP32 classic 看门狗体系：Task Watchdog（TWDT，esp_task_wdt）监控一个或多个任务（涵盖 IDLE 任务，配…；全志 H3 Allwinner H3（四核 Cortex-A7） 看门狗：Linux watchdog 子系统 /dev/watch…；调度与实时性（调度）：ESP32 classic 的 ESP-IDF FreeRTOS SMP 调度器在 CPU0/CPU1 上运行抢占式调度，任务优先级 0–24，同优…；全志 H3 Allwinner H3（四核 Cortex-A7） 的调度与实时性：Linux CFS（SCHED_OTHER）负责普…；两侧 RTOS、中断优先级、时钟源、看门狗与调度策略不同，改一个接口或设定时要同步复核其余主题并保留两平台回归记录（本表 R06-007-cross-api-wiring-rtos）。
8. **模块接线、探针与保护对照**：ESP32 classic：状态指示 LED（普通 GPIO + 330 Ω–1 kΩ 限流电阻）；3.3V 电源与 10uF+100nF 去耦（调试器共地，防止供电跌落复位）；全志 H3：高质量电源与散热（PREEMPT_RT/cyclictest 压测时防止降频）；USB-TTL 调试串口（3.3V，TX/RX 交叉共地）或 SSH 网络登录；按两侧电平决定电平转换/分压（5V↔3.3V 按实际）、TX/RX 交叉、SWD/调试引脚保留、共地与去耦；示波器/逻辑分析仪探头共地，比较两侧接线差异并优先选两侧都易复用的调试与测试方案（本表 R06-007-cross-api-wiring-rtos）。
9. **错误码/现象与定位方法对照**：ESP32 classic：Guru Meditation Error: Core panic'ed (LoadProhibited)（非法指针/栈溢出/Use-After-Free）；vApplicationStackOverflowHook（任务栈溢出钩子）；ESP_ERR_INVALID_ARG（gpio_config 参数越界）；全志 H3：mlockall 失败（RLIMIT_MEMLOCK 太小）；isolcpus 未生效（cmdline 未写入正确启动文件或内核不支持）；RT 任务占满 CPU 导致系统饿死（sched_rt_runtime_us 限制）；把两侧错误归类为供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗，用 ESP32 classic 的 `xtensa-esp32-elf-gdb build/app.elf` 与 全志 H3 的 `uname -a` 留证（本表 R06-007-cross-api-wiring-rtos）。
10. **边界条件、版本与低功耗/安全对照**：ESP32 classic：FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高），高优先级任务务必主动阻塞/让出，否则低优先级任务与 IDLE 饥饿；ISR 只能调用 FromISR 结尾 API 并用 portYIELD_FROM_ISR 触发切换；全志 H3：切勿在没有实测的情况下声称硬实时：cyclictest 记录最小/平均/最大延迟与测试时长、CPU 频率、负载、内核版本；普通 GPIO 中断在用户态经 libgpiod 事件/内核 gpio-keys，延迟是微秒到毫秒级；低功耗需比较睡眠模式/唤醒源/调试器漏电，安全需按两侧量产要求关闭调试与默认口令；量产前以两侧 SDK/RTOS 版本复核边界条件与勘误（本篇 R06-007-cross-api-wiring-rtos）。
11. **从 ESP32 classic 迁到 全志 H3 的 5 步方法与复验**：步骤 1 对照引脚/调试/电平/供电与中断优先级并建立映射表；步骤 2 重写时钟树、定时器/tick、看门狗与控制器寄存器/接口；步骤 3 迁移 RTOS/线程/队列/信号量/定时器 API 与设定宏；步骤 4 对照错误码/复位标志/日志/逻辑分析仪波形定位；步骤 5 在 全志 H3 上逐项复验任务周期、中断延迟、看门狗复位、低功耗与栈水位并记录版本与实测；任一步未通过都不算完成迁移，需回到对照表修订后再回归（本篇 R06-007-cross-api-wiring-rtos）。
12. **来源、核验日期与口径边界**：核验日期 2026-12-17，本表编号 R06-007-cross-api-wiring-rtos；ESP32 classic 依据 Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL） 与 Espressif ESP32 Series Datasheet v4.6 Pin Definitions，全志 H3 依据 Allwinner H3 Datasheet 与 User Manual（GPIO/PWM/CCU 章节，2026-12 核验） 与 Allwinner Linux mainline pinctrl-sunxi / pwm-sunxi 文档与内核绑定；未在两侧官方手册/RTOS/内核文档/勘误核到的差异不得用于量产签核；对照表与双平台示例中的参数需按各自手册与实板条件复测，记录型号、板卡版本、供电、时钟源、固件/SDK 版本与仪器（本表 R06-007-cross-api-wiring-rtos）。

## 对照表

| 对照维度 | ESP32 classic 做法/事实 | 全志 H3 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| 调试探针接线 | ESP32 classic：GPIO34（仅输入 ADC1_CH6） | 全志 H3：板级 40-pin 排针（按板卡引脚图） | ESP32 classic 与 全志 H3 的差异：FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高），高优先级任务必须主动阻塞/让出，否则低优先级任务与 IDLE 饥饿；不要在没有实测的情况下声称硬实时：cyclictest 记录最小/平均/最大延迟与测试时长、CPU 频率、负载、内核版本；对照两侧寄存器/接口/命令后再在 全志 H3 侧跑最小验证（流缓冲区与消息缓冲区）。 |
| 中断/GPIO 测试点 | ESP32 classic：GPIO35（仅输入 ADC1_CH7） | 全志 H3：I2C/SPI/UART/TWI 复用引脚 | ESP32 classic 与 全志 H3 的差异：ISR 只能调用 FromISR 结尾 API 并用 portYIELD_FROM_ISR 触发切换；普通 GPIO 中断在用户态经 libgpiod 事件/内核 gpio-keys，延迟是微秒到毫秒级；对照两侧寄存器/接口/命令后再在 全志 H3 侧跑最小验证（流缓冲区与消息缓冲区）。 |
| 时钟/复位/供电 | ESP32 classic：GPIO39（仅输入 ADC1_CH3/VN） | 全志 H3：PWM 复用引脚（pwm0/pwmX，按板级 DT） | ESP32 classic 与 全志 H3 的差异：回调/栈/中断上下文边界按 ESP32 Technical Reference Manual v5.3 与 ESP-IDF v5.5.x 核对；MCU 级硬实时需求应评估板载实时协处理器或外置 MCU（按板卡硬件能力核对）；对照两侧寄存器/接口/命令后再在 全志 H3 侧跑最小验证（流缓冲区与消息缓冲区）。 |
| 逻辑分析仪/示波器 | ESP32 classic：GPIO6–GPIO11（SPI Flash 占用） | 全志 H3：3.3V/5V/GND 排针引脚 | ESP32 classic 与 全志 H3 的差异：ESP32 classic 为 Xtensa LX6 双核，ESP-IDF 默认启用 FreeRTOS SMP（两核均可运行任务），保留双核启动流程与 PRO/APP CPU 中断分发；Allwinner H3（四核 Cortex-A7） 的 Linux 实时性取决于内核抢占配置（PREEMPT_RT 主线 6.12+ 或 RT 补丁）、CPU 隔离、中断亲和、内存锁定与电源管理；对照两侧寄存器/接口/命令后再在 全志 H3 侧跑最小验证（流缓冲区与消息缓冲区）。 |
| 测量与验证点 | ESP32 classic：GPIO16/17（UART2，可作普通 IO） | 全志 H3：板载 LED/按键（gpio-leds/gpio-keys） | ESP32 classic 与 全志 H3 的差异：FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高），高优先级任务必须主动阻塞/让出，否则低优先级任务与 IDLE 饥饿；不要在没有实测的情况下声称硬实时：cyclictest 记录最小/平均/最大延迟与测试时长、CPU 频率、负载、内核版本；对照两侧寄存器/接口/命令后再在 全志 H3 侧跑最小验证（流缓冲区与消息缓冲区）。 |

## RTOS/中断/时钟/看门狗/调度差异对照

| RTOS/中断/时钟/看门狗/调度维度 | ESP32 classic 事实 | 全志 H3 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| RTOS 内核与 API | ESP32 classic：ESP-IDF FreeRTOS（SMP 双核）；架构/存储：Xtensa LX6 双核 240 MHz；520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM） | 全志 H3：Linux 内核实时调度（PREEMPT_RT 自 Linux 6.12 主线合入；旧内核需 RT 补丁）；Allwinner H3 mainline/Armbian 内核；用户态 cyclictest/chrt/taskset；架构/存储：ARM Allwinner H3 四核 Cortex-A7；512 MB–1 GB DDR3 | 把 ESP32 classic 的任务/队列/信号量/定时器调用改写为 全志 H3 对应 API，核对栈单位、内核与内存模型（流缓冲区与消息缓冲区） |
| 中断优先级 | ESP32 classic：FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；GPIO 中断矩阵（GPIO_PINn_REG.INT_ENA + GPIO_STATUS），32 个 GPIO 中断源 | 全志 H3：Linux 调度策略：SCHED_OTHER（CFS）、SCHED_FIFO/SCHED_RR（实时优先级 1–99，数值越大越高）、SCHED_DEADLINE（runtime/deadline/period）；中断由 GIC/PLIC 分发并可设置 IRQ affinity；pinctrl-sunxi 配置触发与去抖 | 列出中断源表并按 全志 H3 的优先级位数/向量规则重排，复测抢占关系与 ISR 延迟 |
| 时钟与 tick | ESP32 classic：80/160/240 MHz（CPU）+ APB 80 MHz；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基 | 全志 H3：1.2 GHz（四核 A7）；内核 CONFIG_HZ（常见 250/1000）与 NO_HZ_IDLE；ARM arch_timer 与 sunxi timer（H3）；用户态 timerfd/clock_gettime(CLOCK_MONOTONIC) | 按 全志 H3 时钟树重算分频/tick/看门狗时钟，实测节拍与漂移 |
| 看门狗 | ESP32 classic：Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；Modem-sleep / Light-sleep / Deep-sleep | 全志 H3：Linux /dev/watchdog（sunxi_wdt）+ wdctl 查询 + systemd RuntimeWatchdogSec；AXP PMIC 管理电源与 RTC 唤醒（H3/H6/A64 板） | 对照 全志 H3 看门狗启动/喂狗/复位标志流程，喂狗不得依赖最低优先级任务 |
| 调度与配置宏 | ESP32 classic：CONFIG_FREERTOS_HZ / configMAX_SYSCALL_INTERRUPT_PRIORITY / CONFIG_ESP_TASK_WDT_TIMEOUT_S；任务栈以字节计（xTaskCreate 的 usStackDepth 在 ESP-IDF 中为字节），用 uxTaskGetStackHighWaterMark 检查余量；ESP-IDF v5.5.x / arduino-esp32 3.3.x | 全志 H3：CONFIG_PREEMPT_RT / isolcpus= / nohz_full= / irqaffinity=（boot.scr 或 extlinux.conf）/ RuntimeWatchdogSec=；用户线程栈默认 8 MB（ulimit -s）但实时线程需 mlockall 锁定内存避免缺页抖动；内核栈固定大小按架构；Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x | 把 ESP32 classic 静态配置迁移到 全志 H3 配置宏/设备树/Kconfig，复测调度抖动与栈水位 |

## 命令 / 代码片段

### ESP32 classic 侧片段

```c
// ESP-IDF v5.5.x · ESP32 classic · ESP32-WROOM-32E · R06-007
// 主题: 流缓冲区与消息缓冲区
#include "freertos/FreeRTOS.h"
#include "freertos/task.h"
#include "freertos/queue.h"
#include "freertos/semphr.h"
static QueueHandle_t q;
static SemaphoreHandle_t mtx;
static void ctrl_task(void *arg) {
    (void)arg;
    uint32_t v = 0;
    for (;;) {
        if (xQueueReceive(q, &v, pdMS_TO_TICKS(100)) == pdTRUE) {
            xSemaphoreTake(mtx, portMAX_DELAY);
            xSemaphoreGive(mtx);
        }
        vTaskDelay(pdMS_TO_TICKS(10));
    }
}
void r06_rtos_init(void) {
    q = xQueueCreate(8, sizeof(uint32_t));
    mtx = xSemaphoreCreateMutex();
    xTaskCreatePinnedToCore(ctrl_task, "ctrl", 4096, NULL, 12, NULL, 0);
}
```

### 全志 H3 侧片段

```bash
# R06-007 · 全志 H3 · RTOS 内核与并发 | 核验日期 2026-12-17
# 适用: Allwinner H3（Orange Pi PC/Zero） | OS/内核: Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x
# 主题: 流缓冲区与消息缓冲区 | 命令/接口名按实机替换，先读 --help/manual
set -u
cat /sys/class/thermal/thermal_zone0/temp
dmesg | grep -i sunxi
cat /proc/cmdline
grep -E 'PREEMPT|RT' /boot/config-$(uname -r) 2>/dev/null || true
ulimit -r -l
chrt -f 80 true && echo 'SCHED_FIFO ok' || true
cat /proc/sys/kernel/sched_rt_runtime_us
echo 'verify R06-007 rtos allwinner done'
```

## 使用与核验建议

联调 ESP32 classic ↔ 全志 H3（ESP32 classic ↔ 全志 H3）的「流缓冲区与消息缓冲区」前，先读清 USB-TTL 调试串口（3.3V TX/RX 交叉共地） 与 chrt 报 Operation not permitted（缺 CAP_SYS_NICE/rtprio 限制） 的复用/时钟/优先级/供电约束，再执行代码片段与测试清单（本表 R06-007-cross-api-wiring-rtos）。 本页为跨平台对照，涉及 ESP32 classic 与 全志 H3；迁移前先比较两侧的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与电平，再按 5 步测试；推荐先按适用范围与版本复核数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小测试；R06-007 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R06-007-cross-api-wiring-rtos）。

## 易错点与边界条件

- mlockall 失败（RLIMIT_MEMLOCK 太小）（本篇 R06-007-cross-api-wiring-rtos 观察项）。
- isolcpus 未生效（cmdline 未写入正确启动文件或内核不支持）（本表 R06-007-cross-api-wiring-rtos 观察项）。
- RT 任务占满 CPU 导致系统饿死（sched_rt_runtime_us 限制）（本表 R06-007-cross-api-wiring-rtos 观察项）。
- 设置边界：USB-TTL 调试串口（3.3V TX/RX 交叉共地） 与 chrt 报 Operation not permitted（缺 CAP_SYS_NICE/rtprio 限制） 不可直接照搬其他型号/RTOS 版本的优先级、时钟、栈或看门狗设置，需按 ESP32 Technical Reference Manual v5.3 对照复位值与保留位（本篇 R06-007-cross-api-wiring-rtos）。
- 版本边界：R06-007-cross-api-wiring-rtos 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/RTOS 设置在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本表 R06-007-cross-api-wiring-rtos）。

## 迁移提示

- 本表为跨平台对照，涉及 ESP32 classic 与 全志 H3；迁移前先比较两侧的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与电平，再按 5 步验证；本页 R06-007-cross-api-wiring-rtos 迁移前先核对「流缓冲区与消息缓冲区」涉及的 RTOS/中断优先级/时钟/看门狗/调度差异（焦点 USB-TTL 调试串口（3.3V TX/RX 交叉共地） 与 chrt 报 Operation not permitted（缺 CAP_SYS_NICE/rtprio 限制）），先跑最小任务/中断/定时/看门狗用例，再逐项验证周期抖动、栈水位与低功耗；差异对照见下方 5 步方法。

## 从 ESP32 classic 迁到 全志 H3 的 5 步方法与验证

- 步骤 1（引脚/调试/电平）：对照 ESP32 classic 与 全志 H3 的调试接口、引脚复用、电平与供电，建立逐引脚映射表并标出 USB-TTL 调试串口（3.3V TX/RX 交叉共地） 与 chrt 报 Operation not permitted（缺 CAP_SYS_NICE/rtprio 限制） 的差异（R06-007-cross-api-wiring-rtos）。
- 步骤 2（时钟/中断/看门狗/寄存器）：把 ESP32 classic 的时钟树、中断优先级与看门狗配置改写为 全志 H3 对应寄存器/接口，逐项回读并测节拍（R06-007-cross-api-wiring-rtos）。
- 步骤 3（RTOS/API/配置宏）：把 ESP32 classic 的 xSemaphoreCreateBinary() / xSemaphoreTake() 改写为 全志 H3 的 chrt -f 80 ./realtime_app，迁移任务/队列/信号量/定时器与配置宏（R06-007-cross-api-wiring-rtos）。
- 步骤 4（错误码/日志/波形）：对照两侧 Guru Meditation Error: Core panic'ed (LoadProhibited)（非法指针/栈溢出/Use-After-Free） 与 mlockall 失败（RLIMIT_MEMLOCK 太小），用 `openocd -f board/esp32-wrover-kit-3.3v.cfg` 与 `dmesg / grep -i sunxi` 留证并定位（R06-007-cross-api-wiring-rtos）。
- 步骤 5（验证/回归）：在 全志 H3 上验证任务周期、中断延迟、看门狗复位、低功耗与栈水位，记录两侧版本、实测值与失败案例，未通过则回到对照表修订（R06-007-cross-api-wiring-rtos）。

## R06 RTOS/中断/时钟实作任务单（R06-007）

- 任务 A（ESP32 classic ↔ 全志 H3）：围绕「流缓冲区与消息缓冲区」在 USB-TTL 调试串口（3.3V TX/RX 交叉共地） 上搭建最小复验，记录 `chrt --version` 的输出，并查验 `实时性复验：cyclictest / rtla / hwlatdetect（rt-tests 包）` 的读回值（R06-007-cross-api-wiring-rtos）。
- 任务 B：以 chrt 报 Operation not permitted（缺 CAP_SYS_NICE/rtprio 限制） 作交叉核对，对照 `内核设置：CONFIG_PREEMPT_RT / CONFIG_PREEMPT / CONFIG_HZ / CONFIG_NO_HZ_FULL / CONFIG_RT_GROUP_SCHED` 与 `调试串口 UART0（ttyS0，115200 8N1）` 核对时钟/电平/中断优先级/看门狗状态标志，记录 R06-007 实测数据与日志（R06-007-cross-api-wiring-rtos）。
- 任务 C：构造「cyclictest 最大延迟抖动大（未用 PREEMPT_RT/CPU 频点/中断未隔离/内存缺页）」边界场景，按本篇定位步骤排查并用 `cat /proc/device-tree/model` 复验，保留修改前后寄存器/日志/波形截图（R06-007-cross-api-wiring-rtos）。
- 验收记录：型号 ESP32 classic ↔ 全志 H3｜SDK ESP-IDF v5.5.x｜文档 ESP32 Technical Reference Manual v5.3｜主题：RTOS 内核与并发（交叉五类）｜R06-007｜本表 R06-007-cross-api-wiring-rtos｜核验人/日期：______。

```bash
# R06-007 复核命令单 | ESP32 classic ↔ 全志 H3 | ESP32 classic ↔ 全志 H3
# 主题: 流缓冲区与消息缓冲区 | 域: RTOS 内核与并发 | 焦点: USB-TTL 调试串口（3.3V TX/RX 交叉共地）
dmesg / grep -iE 'sunxi/axp/pwm/watchdog'
gpiodetect
gpioinfo
gpioget -c gpiochip0 6
echo 'verify R06-007 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | GPIO 排针/40-pin（3.3V 逻辑，不可直连 5V；具体物理脚编号按板卡引脚图）；RTC/看门狗与时钟测试点（示波器/逻辑分析仪，共地） | cgroup v2：/sys/fs/cgroup/cpuset/ 与 cpu.max（按发行版内核启用） / 板级 40-pin 排针（按板卡引脚图） 的复用、电平、调试口与时钟约束 | R06-007-P844 |
| RTOS/中断/时钟配置（示例） | 优先级示例 14；tick 示例 10 ms；超时示例 727 ms | 启动参数：isolcpus= / nohz_full= / rcu_nocbs= / irqaffinity=（/boot/firmware/cmdline.txt 或 extlinux/boot.scr 按板卡） / 资源限制：/etc/security/limits.conf（rtprio/memlock）与 ulimit -r/-l；示例位域 0x2B，按 ESP32 Technical Reference Manual v5.3 读回 | R06-007-R549 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 454 ms；栈/队列深度示例 3 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-007-T277 |
| 保护/恢复与错误项 | 错误示例：isolcpus 未生效（cmdline 未写入正确启动文件或内核不支持）；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-007-E017 |
| 复核命令与证据 | `cat /proc/interrupts` | ESP32 classic ↔ 全志 H3；保留日志/波形/寄存器读回与版本 | R06-007-C745 |

- 本页核对顺序：GPIO 排针/40-pin（3.3V 逻辑，不可直连 5V；具体物理脚编号按板卡引脚图） → 启动参数：isolcpus= / nohz_full= / rcu_nocbs= / irqaffinity=（/boot/firmware/cmdline.txt 或 extlinux/boot.scr 按板卡） → isolcpus 未生效（cmdline 未写入正确启动文件或内核不支持） → `cat /proc/interrupts`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-007-cross-api-wiring-rtos）。
- 本页唯一编号：R06-007-cross-api-wiring-rtos-6041；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 板级 40-pin 排针（按板卡引脚图）（本页 R06-007-cross-api-wiring-rtos）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（RTOS 内核与并发） | 电源（5V/12V 按板卡，独立供电与散热） | 启动参数：isolcpus= / nohz_full= / rcu_nocbs= / irqaffinity=（/boot/firmware/cmdline.txt 或 extlinux/boot.scr 按板卡） | cyclictest -m -S -p 80 -i 200 -D 60s -h 400 | pinctrl 配置冲突导致引脚无输出（DT 中同一引脚功能重复） | `gpioinfo` | R06-007-cross-api-wiring-rtos-S1-3919 |
| 快照 2（RTOS 内核与并发） | PA0–PA31 / PC0–PC31 / PD0–PD31 / PE0–PE31 / PF0–PF31 / PG0–PG31 / PL0–PL15（H3 复用按手册） | 调度策略/优先级：sched_setscheduler(2) / chrt（SCHED_FIFO 1–99） | chrt -f 80 ./realtime_app | cyclictest 最大延迟抖动大（未用 PREEMPT_RT/CPU 频点/中断未隔离/内存缺页） | `gpioget -c gpiochip0 6` | R06-007-cross-api-wiring-rtos-S2-9955 |
| 快照 3（RTOS 内核与并发） | 板级 40-pin 排针（按板卡引脚图） | 资源限制：/etc/security/limits.conf（rtprio/memlock）与 ulimit -r/-l | cat /proc/sys/kernel/sched_rt_runtime_us | chrt 报 Operation not permitted（缺 CAP_SYS_NICE/rtprio 限制） | `gpioset -c gpiochip0 6=1` | R06-007-cross-api-wiring-rtos-S3-7627 |
| 快照 4（RTOS 内核与并发） | I2C/SPI/UART/TWI 复用引脚 | cgroup v2：/sys/fs/cgroup/cpuset/ 与 cpu.max（按发行版内核启用） | pthread_create() + pthread_setschedparam() | mlockall 失败（RLIMIT_MEMLOCK 太小） | `gpiomon -c gpiochip0 6` | R06-007-cross-api-wiring-rtos-S4-4391 |
| 快照 5（RTOS 内核与并发） | PWM 复用引脚（pwm0/pwmX，按板级 DT） | 实时性验证：cyclictest / rtla / hwlatdetect（rt-tests 包） | sched_setscheduler() | isolcpus 未生效（cmdline 未写入正确启动文件或内核不支持） | `dtc -I dtb -O dts /boot/dtb/allwinner/board.dtb > board.dts` | R06-007-cross-api-wiring-rtos-S5-9877 |
| 快照 6（RTOS 内核与并发） | 3.3V/5V/GND 排针引脚 | 内核配置：CONFIG_PREEMPT_RT / CONFIG_PREEMPT / CONFIG_HZ / CONFIG_NO_HZ_FULL / CONFIG_RT_GROUP_SCHED | mlockall(MCL_CURRENT / MCL_FUTURE) | RT 任务占满 CPU 导致系统饿死（sched_rt_runtime_us 限制） | `cat /sys/kernel/debug/pinctrl/*/pinmux-pins` | R06-007-cross-api-wiring-rtos-S6-3942 |
| 快照 7（RTOS 内核与并发） | 板载 LED/按键（gpio-leds/gpio-keys） | 启动参数：isolcpus= / nohz_full= / rcu_nocbs= / irqaffinity=（/boot/firmware/cmdline.txt 或 extlinux/boot.scr 按板卡） | clock_nanosleep(CLOCK_MONOTONIC, TIMER_ABSTIME, ...) | gpioinfo 找不到/line 编号与 bank×32+pin 不一致（驱动 base/SoC 差异，需以 gpioinfo 为准） | `ls /sys/class/pwm/` | R06-007-cross-api-wiring-rtos-S7-5467 |
| 快照 8（RTOS 内核与并发） | 调试串口 UART0（ttyS0，115200 8N1） | 调度策略/优先级：sched_setscheduler(2) / chrt（SCHED_FIFO 1–99） | timerfd_create() / timerfd_settime() | gpioset EBUSY（引脚被 gpio-keys/leds/外设驱动占用） | `echo 0 > /sys/class/pwm/pwmchip0/export` | R06-007-cross-api-wiring-rtos-S8-8191 |
| 快照 9（RTOS 内核与并发） | GPIO 排针/40-pin（3.3V 逻辑，不可直连 5V；具体物理脚编号按板卡引脚图） | 资源限制：/etc/security/limits.conf（rtprio/memlock）与 ulimit -r/-l | taskset / sched_setaffinity() | pinctrl 配置冲突导致引脚无输出（DT 中同一引脚功能重复） | `cat /sys/class/thermal/thermal_zone0/temp` | R06-007-cross-api-wiring-rtos-S9-0375 |
| 快照 10（RTOS 内核与并发） | USB-TTL 调试串口（3.3V TX/RX 交叉共地） | cgroup v2：/sys/fs/cgroup/cpuset/ 与 cpu.max（按发行版内核启用） | cyclictest -m -S -p 80 -i 200 -D 60s -h 400 | cyclictest 最大延迟抖动大（未用 PREEMPT_RT/CPU 频点/中断未隔离/内存缺页） | `dmesg / grep -i sunxi` | R06-007-cross-api-wiring-rtos-S10-6043 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `TASK=ctrl-953 PRIO=11 STACK=2588 QUEUE=20 TICK=2ms` | 任务优先级/栈/队列/tick 记录模板 | R06-007-V121 |
| V2 | `TASK=ctrl-230 PRIO=17 STACK=1752 QUEUE=23 TICK=8ms` | 任务优先级/栈/队列/tick 记录模板 | R06-007-V549 |
| V3 | `TASK=ctrl-996 PRIO=9 STACK=2955 QUEUE=29 TICK=9ms` | 任务优先级/栈/队列/tick 记录模板 | R06-007-V451 |
| V4 | `TASK=ctrl-748 PRIO=12 STACK=869 QUEUE=10 TICK=10ms` | 任务优先级/栈/队列/tick 记录模板 | R06-007-V443 |
| V5 | `TASK=ctrl-451 PRIO=18 STACK=2648 QUEUE=11 TICK=3ms` | 任务优先级/栈/队列/tick 记录模板 | R06-007-V977 |
| V6 | `TASK=ctrl-637 PRIO=9 STACK=577 QUEUE=14 TICK=6ms` | 任务优先级/栈/队列/tick 记录模板 | R06-007-V401 |
| V7 | `TASK=ctrl-588 PRIO=10 STACK=2122 QUEUE=17 TICK=4ms` | 任务优先级/栈/队列/tick 记录模板 | R06-007-V125 |
| V8 | `TASK=ctrl-349 PRIO=3 STACK=2649 QUEUE=15 TICK=1ms` | 任务优先级/栈/队列/tick 记录模板 | R06-007-V734 |
| V9 | `TASK=ctrl-922 PRIO=6 STACK=2853 QUEUE=2 TICK=8ms` | 任务优先级/栈/队列/tick 记录模板 | R06-007-V579 |
| V10 | `TASK=ctrl-145 PRIO=14 STACK=2722 QUEUE=9 TICK=6ms` | 任务优先级/栈/队列/tick 记录模板 | R06-007-V086 |

## 来源与口径

- Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Allwinner H3 Datasheet 与 User Manual（GPIO/PWM/CCU 章节，2026-12 核验）
- Espressif ESP32 Series Datasheet v4.6 Pin Definitions
- Allwinner Linux mainline pinctrl-sunxi / pwm-sunxi 文档与内核绑定

- 口径说明（R06-007-cross-api-wiring-rtos）：适用 ESP32 classic ↔ 全志 H3，主题「流缓冲区与消息缓冲区」，域 RTOS 内核与并发 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-008（同系列同表型）](./r06-cross-api-wiring-008.md)
- [上一轮同类速查表 R05](./r05-cross-api-wiring-007.md)
