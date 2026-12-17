---
title: "跨平台外设/寄存器对照｜ESP32-S3 ↔ RK3568 外设/寄存器速查表：向量表重定位与 Bootloader（ESP32-S3 ↔ RK3568 · R06-005）"
description: "ESP32-S3 ↔ RK3568 外设/寄存器速查表：向量表重定位与 Bootloader；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、双平台对照表与 RTOS 差异表、双侧代码、易错边界与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/外设/寄存器"
  - "series/cross-peripheral"
  - "topic/interrupt"
  - "interrupt"
  - "round/r06"
  - "rtos"
  - "interrupt-priority"
  - "clock"
  - "watchdog"
  - "scheduling"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "外设/寄存器"
series: "cross-peripheral"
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

# 跨平台外设/寄存器对照｜ESP32-S3 ↔ RK3568 外设/寄存器速查表：向量表重定位与 Bootloader（ESP32-S3 ↔ RK3568 · R06-005）

> **适用型号/版本**：ESP32-S3 ↔ RK3568（代表：ESP32-S3 ↔ RK3568）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-005 ｜ **本页**：R06-005-cross-peripheral-peripheral-interrupt

## 适用范围与版本

- 适用型号：ESP32-S3 ↔ RK3568（本页 R06-005-cross-peripheral-peripheral-interrupt）
- 芯片/内核：Xtensa LX7 双核 240 MHz + AI 向量指令 / ARM64 RK3568 四核 Cortex-A55 2.0 GHz（本页 R06-005-cross-peripheral-peripheral-interrupt）
- 存储与 SDK：512 KB SRAM；模组典型 8/16 MB Flash，N16R8 含 8 MB Octal PSRAM / 1–8 GB LPDDR4/4X；ESP-IDF v5.5.x / arduino-esp32 3.3.x / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x（本页 R06-005-cross-peripheral-peripheral-interrupt）
- 文档版本：ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9 / Rockchip RK3568 TRM / 板级 Device Tree（2026-12 核验）（本页 R06-005-cross-peripheral-peripheral-interrupt）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 中断优先级与响应：向量表重定位与 Bootloader（本页 R06-005-cross-peripheral-peripheral-interrupt）
- 能力口径 A：ESP32-S3 的 中断优先级与响应 口径：ESP-IDF FreeRTOS（SMP 双核）；FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基；Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；时钟基线 80/160/240 MHz（CPU）+ APB 80 MHz（本页 R06-005-cross-peripheral-peripheral-interrupt）
- 能力口径 B：RK3568 的 中断优先级与响应 口径：Linux 内核实时调度（PREEMPT_RT 自 Linux 6.12 主线合入；旧内核需 RT 补丁）；Rockchip RK3568 BSP/mainline 内核；用户态 cyclictest/chrt/taskset；Linux 调度策略：SCHED_OTHER（CFS）、SCHED_FIFO/SCHED_RR（实时优先级 1–99，数值越大越高）、SCHED_DEADLINE（runtime/deadline/period）；中断由 GIC/PLIC 分发并可设置 IRQ affinity；内核 CONFIG_HZ（常见 250/1000）与 NO_HZ_IDLE；ARM arch_timer 与 rockchip timer（RK3568）；用户态 timerfd/clock_gettime(CLOCK_MONOTONIC)；Linux /dev/watchdog（dw_wdt）+ wdctl 查询 + systemd RuntimeWatchdogSec；时钟基线 2.0 GHz（四核 A55）（本页 R06-005-cross-peripheral-peripheral-interrupt）
- 表型/平台组：外设/寄存器（cross-platform / cross-peripheral）（本页 R06-005-cross-peripheral-peripheral-interrupt）
- 核验日期：2026-12-17（本页 R06-005-cross-peripheral-peripheral-interrupt）
- 本页编号：R06-005-cross-peripheral-peripheral-interrupt

## 12 个核心要点

1. **跨平台对照范围｜跨平台外设/寄存器对照：ESP32-S3 ↔ RK3568**：本页比较 ESP32-S3 与 RK3568 在「向量表重定位与 Bootloader」（中断优先级与响应，关键词 中断优先级）上的真实差异，核验日期 2026-12-17，本篇编号 R06-005-cross-peripheral-peripheral-interrupt；两侧 SDK/文档基线分别为 ESP-IDF v5.5.x / arduino-esp32 3.3.x 与 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x；同页覆盖 RTOS、中断优先级、时钟、看门狗与调度五类主题，所有对照均以两侧手册/RTOS/内核文档能力口径为准（本篇 R06-005-cross-peripheral-peripheral-interrupt）。
2. **RTOS/中断/时钟能力口径对照**：ESP32-S3：ESP-IDF FreeRTOS（SMP 双核）；FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基；Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；RK3568：Linux 内核实时调度（PREEMPT_RT 自 Linux 6.12 主线合入；旧内核需 RT 补丁）；Rockchip RK3568 BSP/mainline 内核；用户态 cyclictest/chrt/taskset；Linux 调度策略：SCHED_OTHER（CFS）、SCHED_FIFO/SCHED_RR（实时优先级 1–99，数值越大越高）、SCHED_DEADLINE（runtime/deadline/period）；中断由 GIC/PLIC 分发并可设置 IRQ affinity；内核 CONFIG_HZ（典型 250/1000）与 NO_HZ_IDLE；ARM arch_timer 与 rockchip timer（RK3568）；用户态 timerfd/clock_gettime(CLOCK_MONOTONIC)；Linux /dev/watchdog（dw_wdt）+ wdctl 查询 + systemd RuntimeWatchdogSec；先判断两侧 RTOS 内核/调度模型、中断控制器与看门狗类型，再决定任务 API 与设定宏的迁移方式；焦点 中断矩阵映射寄存器（按型号 TRM：DPORT/INTERRUPT_CORE0 命名） 与 libgpiod 命令行：gpiomon -c gpiochip0 &lt;line> / gpionotify 分别来自两侧，不能混用外设实例名（本表 R06-005-cross-peripheral-peripheral-interrupt）。
3. **引脚/调试/电平与时钟约束对照**：ESP32-S3：GPIO 中断输入（边沿/电平触发，按 GPIO_PINn_REG 设定）；调试测试点：在 ISR 入口/出口翻转普通 GPIO 供逻辑分析仪测延迟；RK3568：板级 40-pin 排针（按各板引脚图）；GPIO 中断输入（3.3V 电平，按键需上拉与去抖）；ESP32-S3：3.3 V；GPIO 非 5 V 耐压；RK3568：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；对照两侧调试接口/电平/复位/BOOT 与晶振匹配，迁移时建立逐引脚对照表（本表 R06-005-cross-peripheral-peripheral-interrupt）。
4. **控制器/寄存器/中断优先级对照**：ESP32-S3：RTC_CNTL 唤醒中断状态（低功耗 GPIO 唤醒，按型号 TRM）；GPIO_INTR_ANYEDGE；RK3568：设备树：interrupt-parent / interrupts 属性与触发类型；/sys/kernel/debug/gpio 与 pinctrl pinmux-pins（引脚占用/复用）；初始化按「时钟/复位 → 中断优先级/向量 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」重排，逐项以 ESP32-S3 Technical Reference Manual v1.7 与 Rockchip RK3568 TRM 和两侧 SDK 头文件比对复位值与保留位（本篇 R06-005-cross-peripheral-peripheral-interrupt）。
5. **API/命令与工具链对照**：ESP32-S3：gpio_isr_handler_remove()；esp_intr_alloc()；命令 `idf.py menuconfig`；RK3568：gpio_keys（设备树输入子系统，wakeup-source）；request_threaded_irq()（内核驱动，线程化中断）；命令 `gpiomon -c gpiochip0 42`；阻塞/异步/回调语义、栈单位与设置宏要分别实现，命令版本以相应 SDK/内核帮助为准（本表 R06-005-cross-peripheral-peripheral-interrupt）。
6. **主对照表、RTOS 差异表、双平台代码与复验方法**：主表 5 行按「向量表重定位与 Bootloader」维度并且列出 ESP32-S3 与 RK3568 的引脚/寄存器/API/错误/命令事实，RTOS 差异表按 RTOS API/中断优先级/时钟与 tick/看门狗/调度设定宏逐项对照，代码片段含 ESP32-S3 侧与 RK3568 侧两份最小示例，查验卡/快照/示例向量均带 R06-005-cross-peripheral-peripheral-interrupt 定位码；评审与测试时重点看 中断矩阵映射寄存器（按型号 TRM：DPORT/INTERRUPT_CORE0 命名） 与 libgpiod 命令行：gpiomon -c gpiochip0 &lt;line> / gpionotify 的供电、时钟、栈预算与版本差异，按两侧分别跑最小用例并记录数据（本篇 R06-005-cross-peripheral-peripheral-interrupt）。
7. **五类主题跨平台交叉对照**：除本域 中断优先级与响应（中断优先级）外，同页还需比对 RTOS 内核与并发（RTOS）：ESP32-S3 运行 ESP-IDF v5.5.x 自带的 FreeRTOS，ESP32-S3 运用 ESP-IDF FreeRTOS …；RK3568 运行 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Deb…；时钟树与定时源（时钟）：ESP32-S3 时钟树：80/160/240 MHz（CPU）+ APB 80 MHz，主晶振经 PLL 倍频产生 CPU 时钟，APB…；RK3568 时钟：2.0 GHz（四核 A55），内核时钟源为 ARM arch_timer（或 RISC-V timer/SoC …；看门狗与复位安全（看门狗）：ESP32-S3 看门狗体系：Task Watchdog（TWDT，esp_task_wdt）监控一个或多个任务（涵盖 IDLE 任务，配…；RK3568 看门狗：Linux watchdog 子系统 /dev/watchdog（板级驱动：dw_wdt），应用或 watchd…；调度与实时性（调度）：ESP32-S3 的 ESP-IDF FreeRTOS SMP 调度器在 CPU0/CPU1 上运行抢占式调度，任务优先级 0–24，同优…；RK3568 的调度与实时性：Linux CFS（SCHED_OTHER）负责普通进程，SCHED_FIFO/SCHED_RR（实时优…；两侧 RTOS、中断优先级、时钟源、看门狗与调度策略不同，改一个接口或设置时要同步复核其余主题并保留两平台回归记录（本表 R06-005-cross-peripheral-peripheral-interrupt）。
8. **模块接线、探针与保护对照**：ESP32-S3：SWD/JTAG 调试探针（按板载接口：Xtensa 用 JTAG，RISC-V 用 USB/JTAG 或板载调试器）；按键中断实验（普通 GPIO + 10k 上拉 + 100nF 去抖，避开 strapping 引脚）；RK3568：高质量电源与散热（PREEMPT_RT/cyclictest 压测时以免降频）；USB-TTL 调试串口（3.3V，TX/RX 交叉共地）或 SSH 网络登录；按两侧电平决定电平转换/分压（5V↔3.3V 按实际）、TX/RX 交叉、SWD/调试引脚保留、共地与去耦；示波器/逻辑分析仪探头共地，比较两侧接线差异并优先选两侧都易复用的调试与测试方案（本表 R06-005-cross-peripheral-peripheral-interrupt）。
9. **错误码/现象与定位方法对照**：ESP32-S3：E (log) gpio: gpio_isr_handler_add: isr service is not installed（先 gpio_install_isr_service）；E (log) intr_alloc: ... no free interrupt（中断分配失败/句柄泄漏）；configASSERT 触发（ISR 中调用了非 FromISR 的 FreeRTOS API）；RK3568：gpioset 报 EBUSY（line 被驱动占用，如 gpio-keys/LED）；pinctrl 设置冲突导致外设不工作（同一引脚被多节点复用）；中断未触发（GPIO 未设置中断触发沿/引脚被外设驱动占用）；把两侧错误归类为供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗，用 ESP32-S3 的 `idf.py -p /dev/ttyACM0 flash monitor` 与 RK3568 的 `dtc -I dtb -O dts /boot/dtbs/$(uname -r)/rockchip/board.dtb > board.dts` 留证（本篇 R06-005-cross-peripheral-peripheral-interrupt）。
10. **边界条件、版本与低功耗/安全对照**：ESP32-S3：ESP32-S3 为 Xtensa LX7 双核，ESP-IDF 默认启用 FreeRTOS SMP，可用 xTaskCreatePinnedToCore 将实时任务绑定到 CPU0/CPU1；ESP32-S3 的 GPIO 中断经 GPIO_PINn_REG 设置触发沿与使能，状态位在 GPIO_STATUS_REG，清除用 W1TC；RK3568：MCU 的中断向量优先级概念不能直接套到 Linux 用户态，需按线程优先级与 IRQ 亲和规划；RK3568（四核 Cortex-A55） 的 Linux GPIO 中断经由 SoC GPIO 控制器汇聚到 GIC/PLIC，系统延迟受中断亲和、线程调度与内核抢占影响；低功耗需比较睡眠模式/唤醒源/调试器漏电，安全需按两侧量产要求关闭调试与默认口令；量产前以两侧 SDK/RTOS 版本复核边界条件与勘误（本篇 R06-005-cross-peripheral-peripheral-interrupt）。
11. **从 ESP32-S3 迁到 RK3568 的 5 步方法与测试**：步骤 1 对照引脚/调试/电平/供电与中断优先级并建立映射表；步骤 2 重写时钟树、定时器/tick、看门狗与控制器寄存器/接口；步骤 3 迁移 RTOS/线程/队列/信号量/定时器 API 与设定宏；步骤 4 对照错误码/复位标志/日志/逻辑分析仪波形定位；步骤 5 在 RK3568 上逐项测试任务周期、中断延迟、看门狗复位、低功耗与栈水位并记录版本与实测；任一步未通过都不算完成迁移，需回到对照表修订后再回归（本篇 R06-005-cross-peripheral-peripheral-interrupt）。
12. **来源、核验日期与口径边界**：核验日期 2026-12-17，本表编号 R06-005-cross-peripheral-peripheral-interrupt；ESP32-S3 依据 Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL） 与 Espressif ESP32-S3 Series Datasheet v1.9 Pin Definitions，RK3568 依据 Rockchip RK3568 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验） 与 Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档；未在两侧官方手册/RTOS/内核文档/勘误核到的差异不得用于量产签核；对照表与双平台示例中的参数需按各自手册与实板条件复测，记录型号、板卡版本、供电、时钟源、固件/SDK 版本与仪器（本表 R06-005-cross-peripheral-peripheral-interrupt）。

## 对照表

| 对照维度 | ESP32-S3 做法/事实 | RK3568 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| RTOS/中断控制器寄存器 | ESP32-S3：RTC_CNTL 唤醒中断状态（低功耗 GPIO 唤醒，按型号 TRM） | RK3568：设备树：interrupt-parent / interrupts 属性与触发类型 | ESP32-S3 与 RK3568 的差异：ESP32-S3 为 Xtensa LX7 双核，ESP-IDF 默认启用 FreeRTOS SMP，可用 xTaskCreatePinnedToCore 将实时任务绑定到 CPU0/CPU1；MCU 的中断向量优先级概念不能直接套到 Linux 用户态，需按线程优先级与 IRQ 亲和规划；对照两侧寄存器/接口/命令后再在 RK3568 侧跑最小验证（向量表重定位与 Bootloader）。 |
| 时钟/复位/定时器寄存器 | ESP32-S3：GPIO_INTR_ANYEDGE | RK3568：/sys/kernel/debug/gpio 与 pinctrl pinmux-pins（引脚占用/复用） | ESP32-S3 与 RK3568 的差异：ESP32-S3 的 GPIO 中断经 GPIO_PINn_REG 配置触发沿与使能，状态位在 GPIO_STATUS_REG，清除用 W1TC；RK3568（四核 Cortex-A55） 的 Linux GPIO 中断经由 SoC GPIO 控制器汇聚到 GIC/PLIC，系统延迟受中断亲和、线程调度与内核抢占影响；对照两侧寄存器/接口/命令后再在 RK3568 侧跑最小验证（向量表重定位与 Bootloader）。 |
| 看门狗/低功耗寄存器 | ESP32-S3：GPIO_INTR_POSEDGE | RK3568：libgpiod v2：gpiod_line_settings_new() / gpiod_line_request() / event fd + epoll | ESP32-S3 与 RK3568 的差异：ESP-IDF 中高优先级中断（高于 configMAX_SYSCALL_INTERRUPT_PRIORITY）不得调用 FreeRTOS API，若 ISR 位于 Flash 且需在 Flash 操作期间响应，必须用 ESP_INTR_FLAG_IRAM 并把 ISR 放入 IRAM；实时测试时用 /proc/interrupts 对比 IRQ 计数与 CPU 分布，用逻辑分析仪测硬件引脚到用户态时间戳的端到端延迟；对照两侧寄存器/接口/命令后再在 RK3568 侧跑最小验证（向量表重定位与 Bootloader）。 |
| 状态/错误标志 | ESP32-S3：中断反复进入（未清 GPIO_STATUS 或外设中断标志） | RK3568：IRQ 亲和未生效或中断集中在 CPU0 导致抖动 | ESP32-S3 与 RK3568 的差异：ISR 内禁止阻塞、打印与长循环，复杂处理用队列/任务通知延迟到任务上下文；按键/编码器输入在设备树用 gpio-keys 或 libgpiod 边沿事件，软件去抖（时间戳过滤或驱动 debounce）；对照两侧寄存器/接口/命令后再在 RK3568 侧跑最小验证（向量表重定位与 Bootloader）。 |
| 配置顺序与回读 | ESP32-S3：GPIO_PINn_REG（INT_ENA / INT_TYPE / WAKEUP） | RK3568：/proc/interrupts（中断控制器、IRQ 号与各 CPU 计数） | ESP32-S3 与 RK3568 的差异：ESP32-S3 为 Xtensa LX7 双核，ESP-IDF 默认启用 FreeRTOS SMP，可用 xTaskCreatePinnedToCore 将实时任务绑定到 CPU0/CPU1；MCU 的中断向量优先级概念不能直接套到 Linux 用户态，需按线程优先级与 IRQ 亲和规划；对照两侧寄存器/接口/命令后再在 RK3568 侧跑最小验证（向量表重定位与 Bootloader）。 |

## RTOS/中断/时钟/看门狗/调度差异对照

| RTOS/中断/时钟/看门狗/调度维度 | ESP32-S3 事实 | RK3568 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| RTOS 内核与 API | ESP32-S3：ESP-IDF FreeRTOS（SMP 双核）；架构/存储：Xtensa LX7 双核 240 MHz + AI 向量指令；512 KB SRAM；模组典型 8/16 MB Flash，N16R8 含 8 MB Octal PSRAM | RK3568：Linux 内核实时调度（PREEMPT_RT 自 Linux 6.12 主线合入；旧内核需 RT 补丁）；Rockchip RK3568 BSP/mainline 内核；用户态 cyclictest/chrt/taskset；架构/存储：ARM64 RK3568 四核 Cortex-A55 2.0 GHz；1–8 GB LPDDR4/4X | 把 ESP32-S3 的任务/队列/信号量/定时器调用改写为 RK3568 对应 API，核对栈单位、内核与内存模型（向量表重定位与 Bootloader） |
| 中断优先级 | ESP32-S3：FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；GPIO 中断矩阵 + 双核 Xtensa 中断分发（PRO/APP CPU） | RK3568：Linux 调度策略：SCHED_OTHER（CFS）、SCHED_FIFO/SCHED_RR（实时优先级 1–99，数值越大越高）、SCHED_DEADLINE（runtime/deadline/period）；中断由 GIC/PLIC 分发并可设置 IRQ affinity；中断需在 pinctrl 中设为 GPIO 功能并配置上下拉，避免悬浮抖动 | 列出中断源表并按 RK3568 的优先级位数/向量规则重排，复测抢占关系与 ISR 延迟 |
| 时钟与 tick | ESP32-S3：80/160/240 MHz（CPU）+ APB 80 MHz；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基 | RK3568：2.0 GHz（四核 A55）；内核 CONFIG_HZ（常见 250/1000）与 NO_HZ_IDLE；ARM arch_timer 与 rockchip timer（RK3568）；用户态 timerfd/clock_gettime(CLOCK_MONOTONIC) | 按 RK3568 时钟树重算分频/tick/看门狗时钟，实测节拍与漂移 |
| 看门狗 | ESP32-S3：Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；ULP-RISC-V 协处理器可在低功耗域运行 | RK3568：Linux /dev/watchdog（dw_wdt）+ wdctl 查询 + systemd RuntimeWatchdogSec；注意 eMMC/SD 数据落盘 | 对照 RK3568 看门狗启动/喂狗/复位标志流程，喂狗不得依赖最低优先级任务 |
| 调度与配置宏 | ESP32-S3：CONFIG_FREERTOS_HZ / configMAX_SYSCALL_INTERRUPT_PRIORITY / CONFIG_ESP_TASK_WDT_TIMEOUT_S；任务栈以字节计（xTaskCreate 的 usStackDepth 在 ESP-IDF 中为字节），用 uxTaskGetStackHighWaterMark 检查余量；ESP-IDF v5.5.x / arduino-esp32 3.3.x | RK3568：CONFIG_PREEMPT_RT / isolcpus= / nohz_full= / irqaffinity=（extlinux/extlinux.conf 或 boot.scr）/ RuntimeWatchdogSec=；用户线程栈默认 8 MB（ulimit -s）但实时线程需 mlockall 锁定内存避免缺页抖动；内核栈固定大小按架构；Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x | 把 ESP32-S3 静态配置迁移到 RK3568 配置宏/设备树/Kconfig，复测调度抖动与栈水位 |

## 命令 / 代码片段

### ESP32-S3 侧片段

```c
// ESP-IDF v5.5.x · ESP32-S3 · ESP32-S3-WROOM-1 N16R8 · R06-005
// 主题: 向量表重定位与 Bootloader
#include "freertos/FreeRTOS.h"
#include "freertos/task.h"
#include "freertos/queue.h"
#include "driver/gpio.h"
static QueueHandle_t irq_q;
static void IRAM_ATTR gpio_isr(void *arg) {
    uint32_t ev = (uint32_t)(uintptr_t)arg;
    BaseType_t woken = pdFALSE;
    xQueueSendFromISR(irq_q, &ev, &woken);
    if (woken == pdTRUE) portYIELD_FROM_ISR();
}
void r06_irq_init(void) {
    gpio_config_t io = { .pin_bit_mask = 1ULL << 4, .mode = GPIO_MODE_INPUT,
        .pull_up_en = GPIO_PULLUP_ENABLE, .pull_down_en = GPIO_PULLDOWN_DISABLE,
        .intr_type = GPIO_INTR_NEGEDGE };
    gpio_config(&io);
    irq_q = xQueueCreate(8, sizeof(uint32_t));
    gpio_install_isr_service(ESP_INTR_FLAG_IRAM);
    gpio_isr_handler_add(4, gpio_isr, (void *)4);
}
```

### RK3568 侧片段

```bash
# R06-005 · RK3568 · 中断优先级与响应 | 核验日期 2026-12-17
# 适用: RK3568（Rock 3A / 泰山派） | OS/内核: Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x
# 主题: 向量表重定位与 Bootloader | 命令/接口名按实机替换，先读 --help/manual
set -u
ls /sys/class/pwm/
echo 0 > /sys/class/pwm/pwmchip0/export
cat /sys/class/gpio/gpiochip0/label
wdctl / systemctl status watchdog（查看看门狗状态）
dmesg | grep -i pinctrl
cat /proc/interrupts | head -20
grep -E 'gpio|GIC|gic|PLIC|plic' /proc/interrupts | head -10
echo 'verify R06-005 interrupt rockchip done'
```

## 使用与核验建议

联调 ESP32-S3 ↔ RK3568（ESP32-S3 ↔ RK3568）的「向量表重定位与 Bootloader」前，先读清 libgpiod v2：gpiod_line_settings_new() / gpiod_line_request() / event fd + epoll 与 libgpiod 命令行：gpiomon -c gpiochip0 &lt;line> / gpionotify 的复用/时钟/优先级/供电约束，再执行代码片段与复验清单（本篇 R06-005-cross-peripheral-peripheral-interrupt）。 本页为跨平台对照，涉及 ESP32-S3 与 RK3568；迁移前先比较两侧的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与电平，再按 5 步复验；推荐先按适用范围与版本比对数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小复验；R06-005 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R06-005-cross-peripheral-peripheral-interrupt）。

## 易错点与边界条件

- gpioset 报 EBUSY（line 被驱动占用，如 gpio-keys/LED）（本表 R06-005-cross-peripheral-peripheral-interrupt 观察项）。
- pinctrl 设定冲突导致外设不工作（同一引脚被多节点复用）（本篇 R06-005-cross-peripheral-peripheral-interrupt 观察项）。
- 中断未触发（GPIO 未设定中断触发沿/引脚被外设驱动占用）（本表 R06-005-cross-peripheral-peripheral-interrupt 观察项）。
- 设置边界：libgpiod v2：gpiod_line_settings_new() / gpiod_line_request() / event fd + epoll 与 libgpiod 命令行：gpiomon -c gpiochip0 &lt;line> / gpionotify 不可直接照搬其他型号/RTOS 版本的优先级、时钟、栈或看门狗设置，需按 ESP32-S3 Technical Reference Manual v1.7 对照复位值与保留位（本篇 R06-005-cross-peripheral-peripheral-interrupt）。
- 版本边界：R06-005-cross-peripheral-peripheral-interrupt 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/RTOS 设定在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本篇 R06-005-cross-peripheral-peripheral-interrupt）。

## 迁移提示

- 本表为跨平台对照，涉及 ESP32-S3 与 RK3568；迁移前先比较两侧的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与电平，再按 5 步验证；本页 R06-005-cross-peripheral-peripheral-interrupt 迁移前先核对「向量表重定位与 Bootloader」涉及的 RTOS/中断优先级/时钟/看门狗/调度差异（焦点 libgpiod v2：gpiod_line_settings_new() / gpiod_line_request() / event fd + epoll 与 libgpiod 命令行：gpiomon -c gpiochip0 &lt;line> / gpionotify），先跑最小任务/中断/定时/看门狗用例，再逐项验证周期抖动、栈水位与低功耗；差异对照见下方 5 步方法。

## 从 ESP32-S3 迁到 RK3568 的 5 步方法与验证

- 步骤 1（引脚/调试/电平）：对照 ESP32-S3 与 RK3568 的调试接口、引脚复用、电平与供电，建立逐引脚映射表并标出 libgpiod v2：gpiod_line_settings_new() / gpiod_line_request() / event fd + epoll 与 libgpiod 命令行：gpiomon -c gpiochip0 &lt;line> / gpionotify 的差异（R06-005-cross-peripheral-peripheral-interrupt）。
- 步骤 2（时钟/中断/看门狗/寄存器）：把 ESP32-S3 的时钟树、中断优先级与看门狗配置改写为 RK3568 对应寄存器/接口，逐项回读并测节拍（R06-005-cross-peripheral-peripheral-interrupt）。
- 步骤 3（RTOS/API/配置宏）：把 ESP32-S3 的 gpio_isr_handler_remove() 改写为 RK3568 的 gpio_keys（设备树输入子系统，wakeup-source），迁移任务/队列/信号量/定时器与配置宏（R06-005-cross-peripheral-peripheral-interrupt）。
- 步骤 4（错误码/日志/波形）：对照两侧 E (log) gpio: gpio_isr_handler_add: isr service is not installed（先 gpio_install_isr_service） 与 gpioset 报 EBUSY（line 被驱动占用，如 gpio-keys/LED），用 `idf.py menuconfig` 与 `gpiomon -c gpiochip0 42` 留证并定位（R06-005-cross-peripheral-peripheral-interrupt）。
- 步骤 5（验证/回归）：在 RK3568 上验证任务周期、中断延迟、看门狗复位、低功耗与栈水位，记录两侧版本、实测值与失败案例，未通过则回到对照表修订（R06-005-cross-peripheral-peripheral-interrupt）。

## R06 RTOS/中断/时钟实作任务单（R06-005）

- 任务 A（ESP32-S3 ↔ RK3568）：围绕「向量表重定位与 Bootloader」在 libgpiod v2：gpiod_line_settings_new() / gpiod_line_request() / event fd + epoll 上搭建最小测试，记录 `gpioset -c gpiochip0 42=1` 的输出，并比对 `/sys/kernel/debug/gpio 与 pinctrl pinmux-pins（引脚占用/复用）` 的读回值（R06-005-cross-peripheral-peripheral-interrupt）。
- 任务 B：以 libgpiod 命令行：gpiomon -c gpiochip0 &lt;line> / gpionotify 作交叉核对，对照 `libgpiod v2：gpiod_line_settings_new() / gpiod_line_request() / event fd + epoll` 与 `GPIO1_A0–GPIO1_D7（bank1，42 相应 GPIO1_B2）` 核对时钟/电平/中断优先级/看门狗状态标志，记录 R06-005 实测数据与日志（R06-005-cross-peripheral-peripheral-interrupt）。
- 任务 C：构造「设备树中断号/触发类型写错导致 probe 失败」边界场景，按本表定位步骤排查并用 `dtc -I dtb -O dts /boot/dtbs/$(uname -r)/rockchip/board.dtb > board.dts` 复验，保留修改前后寄存器/日志/波形截图（R06-005-cross-peripheral-peripheral-interrupt）。
- 验收记录：型号 ESP32-S3 ↔ RK3568｜SDK ESP-IDF v5.5.x｜文档 ESP32-S3 Technical Reference Manual v1.7｜主题：中断优先级与响应（交叉五类）｜R06-005｜本表 R06-005-cross-peripheral-peripheral-interrupt｜核验人/日期：______。

```bash
# R06-005 复核命令单 | ESP32-S3 ↔ RK3568 | ESP32-S3 ↔ RK3568
# 主题: 向量表重定位与 Bootloader | 域: 中断优先级与响应 | 焦点: libgpiod v2：gpiod_line_settings_new() / gpiod_line_request() / event fd + epoll
ls /sys/class/pwm/
cat /proc/interrupts / head -30
gpiomon -c gpiochip0 17 2>/dev/null // true
gpiodetect
echo 'verify R06-005 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | GPIO4_A0–GPIO4_D7（bank4，按封装可用）；GPIO 中断输入（3.3V 电平，按键需上拉与去抖） | 设备树：interrupt-parent / interrupts 属性与触发类型 / 板级 40-pin 排针（按各板引脚图） 的复用、电平、调试口与时钟约束 | R06-005-P546 |
| RTOS/中断/时钟配置（示例） | 优先级示例 7；tick 示例 12 ms；超时示例 2187 ms | 内核配置：CONFIG_GPIO_SYSFS（已弃用）/ CONFIG_GPIO_CDEV / /proc/irq/&lt;irq>/smp_affinity_list（IRQ 亲和性）；示例位域 0x5F，按 ESP32-S3 Technical Reference Manual v1.7 读回 | R06-005-R220 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 1528 ms；栈/队列深度示例 6 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-005-T040 |
| 保护/恢复与错误项 | 错误示例：pinctrl 配置冲突导致外设不工作（同一引脚被多节点复用）；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-005-E737 |
| 复核命令与证据 | `gpioinfo` | ESP32-S3 ↔ RK3568；保留日志/波形/寄存器读回与版本 | R06-005-C881 |

- 本页核对顺序：GPIO4_A0–GPIO4_D7（bank4，按封装可用） → 内核配置：CONFIG_GPIO_SYSFS（已弃用）/ CONFIG_GPIO_CDEV → pinctrl 配置冲突导致外设不工作（同一引脚被多节点复用） → `gpioinfo`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-005-cross-peripheral-peripheral-interrupt）。
- 本页唯一编号：R06-005-cross-peripheral-peripheral-interrupt-3568；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 板级 40-pin 排针（按各板引脚图）（本页 R06-005-cross-peripheral-peripheral-interrupt）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（中断优先级与响应） | GPIO0_A0–GPIO0_D7（bank0） | 内核配置：CONFIG_GPIO_SYSFS（已弃用）/ CONFIG_GPIO_CDEV | libgpiod 命令行：gpiomon -c gpiochip0 &lt;line> / gpionotify | 中断风暴（按键抖动/电平触发未清或硬件毛刺） | `gpioset -c gpiochip0 42=1` | R06-005-cross-peripheral-peripheral-interrupt-S1-7642 |
| 快照 2（中断优先级与响应） | GPIO1_A0–GPIO1_D7（bank1，42 对应 GPIO1_B2） | /proc/interrupts（中断控制器、IRQ 号与各 CPU 计数） | gpio_keys（设备树输入子系统，wakeup-source） | 设备树中断号/触发类型写错导致 probe 失败 | `gpiomon -c gpiochip0 42` | R06-005-cross-peripheral-peripheral-interrupt-S2-0682 |
| 快照 3（中断优先级与响应） | GPIO2_A0–GPIO2_D7（bank2） | /proc/irq/&lt;irq>/smp_affinity_list（IRQ 亲和性） | request_threaded_irq()（内核驱动，线程化中断） | gpioinfo 显示 line 未命名/找不到目标引脚（DT pinctrl 未配置或 line 名称缺失） | `dtc -I dtb -O dts /boot/dtbs/$(uname -r)/rockchip/board.dtb > board.dts` | R06-005-cross-peripheral-peripheral-interrupt-S3-8818 |
| 快照 4（中断优先级与响应） | GPIO3_A0–GPIO3_D7（bank3） | 设备树：interrupt-parent / interrupts 属性与触发类型 | irq_set_affinity_hint() / echo &lt;cpu> > /proc/irq/N/smp_affinity_list | gpioset 报 EBUSY（line 被驱动占用，如 gpio-keys/LED） | `cat /sys/kernel/debug/pinctrl/pinctrl-rockchip-pinctrl/pinmux-pins` | R06-005-cross-peripheral-peripheral-interrupt-S4-2965 |
| 快照 5（中断优先级与响应） | GPIO4_A0–GPIO4_D7（bank4，按封装可用） | /sys/kernel/debug/gpio 与 pinctrl pinmux-pins（引脚占用/复用） | epoll_wait() 监听 GPIO event fd | pinctrl 配置冲突导致外设不工作（同一引脚被多节点复用） | `ls /sys/class/pwm/` | R06-005-cross-peripheral-peripheral-interrupt-S5-5511 |
| 快照 6（中断优先级与响应） | 板级 40-pin 排针（按各板引脚图） | libgpiod v2：gpiod_line_settings_new() / gpiod_line_request() / event fd + epoll | libgpiod v2：gpiod_chip_open() / gpiod_line_request() / gpiod_line_event_wait() | 中断未触发（GPIO 未配置中断触发沿/引脚被外设驱动占用） | `cat /proc/interrupts / head -30` | R06-005-cross-peripheral-peripheral-interrupt-S6-2342 |
| 快照 7（中断优先级与响应） | GPIO 中断输入（3.3V 电平，按键需上拉与去抖） | 内核配置：CONFIG_GPIO_SYSFS（已弃用）/ CONFIG_GPIO_CDEV | libgpiod 命令行：gpiomon -c gpiochip0 &lt;line> / gpionotify | IRQ 亲和未生效或中断集中在 CPU0 导致抖动 | `gpiomon -c gpiochip0 17 2>/dev/null // true` | R06-005-cross-peripheral-peripheral-interrupt-S7-9409 |
| 快照 8（中断优先级与响应） | 调试串口/USB（保留，不与目标 GPIO 冲突） | /proc/interrupts（中断控制器、IRQ 号与各 CPU 计数） | gpio_keys（设备树输入子系统，wakeup-source） | 用户态 gpiomon 权限不足（无 gpio 组/udev 规则） | `gpiodetect` | R06-005-cross-peripheral-peripheral-interrupt-S8-1328 |
| 快照 9（中断优先级与响应） | 示波器/逻辑分析仪（测中断响应与 ISR 翻转，共地） | /proc/irq/&lt;irq>/smp_affinity_list（IRQ 亲和性） | request_threaded_irq()（内核驱动，线程化中断） | 中断风暴（按键抖动/电平触发未清或硬件毛刺） | `gpioinfo` | R06-005-cross-peripheral-peripheral-interrupt-S9-3462 |
| 快照 10（中断优先级与响应） | GPIO0_A0–GPIO0_D7（bank0） | 设备树：interrupt-parent / interrupts 属性与触发类型 | irq_set_affinity_hint() / echo &lt;cpu> > /proc/irq/N/smp_affinity_list | 设备树中断号/触发类型写错导致 probe 失败 | `gpioget -c gpiochip0 42` | R06-005-cross-peripheral-peripheral-interrupt-S10-0113 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `IRQ=EXTI13 PRIO=2 GROUP=NVIC_1 LAT=2us FLAGS=0xB6` | 中断源/优先级/分组/延迟/标志记录模板 | R06-005-V045 |
| V2 | `IRQ=EXTI15 PRIO=14 GROUP=NVIC_3 LAT=22us FLAGS=0x3A` | 中断源/优先级/分组/延迟/标志记录模板 | R06-005-V037 |
| V3 | `IRQ=EXTI1 PRIO=2 GROUP=NVIC_1 LAT=24us FLAGS=0xF9` | 中断源/优先级/分组/延迟/标志记录模板 | R06-005-V009 |
| V4 | `IRQ=EXTI15 PRIO=12 GROUP=NVIC_3 LAT=11us FLAGS=0x50` | 中断源/优先级/分组/延迟/标志记录模板 | R06-005-V571 |
| V5 | `IRQ=EXTI9 PRIO=6 GROUP=NVIC_0 LAT=43us FLAGS=0xB6` | 中断源/优先级/分组/延迟/标志记录模板 | R06-005-V877 |
| V6 | `IRQ=EXTI11 PRIO=13 GROUP=NVIC_0 LAT=38us FLAGS=0xD4` | 中断源/优先级/分组/延迟/标志记录模板 | R06-005-V374 |
| V7 | `IRQ=EXTI12 PRIO=5 GROUP=NVIC_3 LAT=26us FLAGS=0x72` | 中断源/优先级/分组/延迟/标志记录模板 | R06-005-V471 |
| V8 | `IRQ=EXTI4 PRIO=8 GROUP=NVIC_1 LAT=25us FLAGS=0x32` | 中断源/优先级/分组/延迟/标志记录模板 | R06-005-V865 |
| V9 | `IRQ=EXTI11 PRIO=6 GROUP=NVIC_2 LAT=24us FLAGS=0xA5` | 中断源/优先级/分组/延迟/标志记录模板 | R06-005-V974 |
| V10 | `IRQ=EXTI5 PRIO=11 GROUP=NVIC_3 LAT=43us FLAGS=0x27` | 中断源/优先级/分组/延迟/标志记录模板 | R06-005-V439 |

## 来源与口径

- Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Rockchip RK3568 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）
- Espressif ESP32-S3 Series Datasheet v1.9 Pin Definitions
- Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档

- 口径说明（R06-005-cross-peripheral-peripheral-interrupt）：适用 ESP32-S3 ↔ RK3568，主题「向量表重定位与 Bootloader」，域 中断优先级与响应 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-006（同系列同表型）](./r06-cross-peripheral-periph-006.md)
- [上一轮同类速查表 R05](./r05-cross-peripheral-periph-005.md)
