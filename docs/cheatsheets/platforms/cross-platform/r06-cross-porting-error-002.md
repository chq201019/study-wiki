---
title: "跨平台移植指南+验证清单｜ESP32-C3 ↔ 全志 H3 错误码速查表：ISR 最小化与延迟处理（ESP32-C3 ↔ 全志 H3 · R06-002）"
description: "ESP32-C3 ↔ 全志 H3 错误码速查表：ISR 最小化与延迟处理；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、双平台对照表与 RTOS 差异表、双侧代码、易错边界与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/错误码"
  - "series/cross-porting"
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
sheet_type: "错误码"
series: "cross-porting"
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

# 跨平台移植指南+验证清单｜ESP32-C3 ↔ 全志 H3 错误码速查表：ISR 最小化与延迟处理（ESP32-C3 ↔ 全志 H3 · R06-002）

> **适用型号/版本**：ESP32-C3 ↔ 全志 H3（代表：ESP32-C3 ↔ 全志 H3）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-002 ｜ **本页**：R06-002-cross-porting-error-interrupt

## 适用范围与版本

- 适用型号：ESP32-C3 ↔ 全志 H3（本页 R06-002-cross-porting-error-interrupt）
- 芯片/内核：RISC-V RV32IMC 单核 160 MHz / ARM Allwinner H3 四核 Cortex-A7（本页 R06-002-cross-porting-error-interrupt）
- 存储与 SDK：400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口 / 512 MB–1 GB DDR3；ESP-IDF v5.5.x / arduino-esp32 3.3.x / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x（本页 R06-002-cross-porting-error-interrupt）
- 文档版本：ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4 / Allwinner H3 Datasheet 与 User Manual / 板级 Device Tree（2026-12 核验）（本页 R06-002-cross-porting-error-interrupt）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 中断优先级与响应：ISR 最小化与延迟处理（本页 R06-002-cross-porting-error-interrupt）
- 能力口径 A：ESP32-C3 的 中断优先级与响应 口径：ESP-IDF FreeRTOS（单核）；FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基；Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；时钟基线 160 MHz（CPU）+ APB 80 MHz（本页 R06-002-cross-porting-error-interrupt）
- 能力口径 B：全志 H3 的 中断优先级与响应 口径：Linux 内核实时调度（PREEMPT_RT 自 Linux 6.12 主线合入；旧内核需 RT 补丁）；Allwinner H3 mainline/Armbian 内核；用户态 cyclictest/chrt/taskset；Linux 调度策略：SCHED_OTHER（CFS）、SCHED_FIFO/SCHED_RR（实时优先级 1–99，数值越大越高）、SCHED_DEADLINE（runtime/deadline/period）；中断由 GIC/PLIC 分发并可设置 IRQ affinity；内核 CONFIG_HZ（常见 250/1000）与 NO_HZ_IDLE；ARM arch_timer 与 sunxi timer（H3）；用户态 timerfd/clock_gettime(CLOCK_MONOTONIC)；Linux /dev/watchdog（sunxi_wdt）+ wdctl 查询 + systemd RuntimeWatchdogSec；时钟基线 1.2 GHz（四核 A7）（本页 R06-002-cross-porting-error-interrupt）
- 表型/平台组：错误码（cross-platform / cross-porting）（本页 R06-002-cross-porting-error-interrupt）
- 核验日期：2026-12-17（本页 R06-002-cross-porting-error-interrupt）
- 本页编号：R06-002-cross-porting-error-interrupt

## 12 个核心要点

1. **跨平台对照范围｜跨平台移植指南+测试清单：ESP32-C3 ↔ 全志 H3**：本页比较 ESP32-C3 与 全志 H3 在「ISR 最小化与延迟处理」（中断优先级与响应，关键词 中断优先级）上的真实差异，核验日期 2026-12-17，本篇编号 R06-002-cross-porting-error-interrupt；两侧 SDK/文档基线分别为 ESP-IDF v5.5.x / arduino-esp32 3.3.x 与 Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x；同页覆盖 RTOS、中断优先级、时钟、看门狗与调度五类主题，所有对照均以两侧手册/RTOS/内核文档能力口径为准（本篇 R06-002-cross-porting-error-interrupt）。
2. **RTOS/中断/时钟能力口径对照**：ESP32-C3：ESP-IDF FreeRTOS（单核）；FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基；Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；全志 H3：Linux 内核实时调度（PREEMPT_RT 自 Linux 6.12 主线合入；旧内核需 RT 补丁）；Allwinner H3 mainline/Armbian 内核；用户态 cyclictest/chrt/taskset；Linux 调度策略：SCHED_OTHER（CFS）、SCHED_FIFO/SCHED_RR（实时优先级 1–99，数值越大越高）、SCHED_DEADLINE（runtime/deadline/period）；中断由 GIC/PLIC 分发并可设置 IRQ affinity；内核 CONFIG_HZ（高发 250/1000）与 NO_HZ_IDLE；ARM arch_timer 与 sunxi timer（H3）；用户态 timerfd/clock_gettime(CLOCK_MONOTONIC)；Linux /dev/watchdog（sunxi_wdt）+ wdctl 查询 + systemd RuntimeWatchdogSec；先判断两侧 RTOS 内核/调度模型、中断控制器与看门狗类型，再决定任务 API 与设置宏的迁移方式；焦点 FreeRTOS 设置：configMAX_SYSCALL_INTERRUPT_PRIORITY / portENTER_CRITICAL() 与 request_threaded_irq()（内核驱动，线程化中断） 分别来自两侧，不能混用外设实例名（本篇 R06-002-cross-porting-error-interrupt）。
3. **引脚/调试/电平与时钟约束对照**：ESP32-C3：调试测试点：在 ISR 入口/出口翻转普通 GPIO 供逻辑分析仪测延迟；UART0 日志/下载与 EN 复位（中断调试时保留串口日志）；全志 H3：3.3V/5V/GND 排针引脚；GPIO 中断输入（3.3V 电平，按键需上拉与去抖）；ESP32-C3：3.3 V；GPIO 非 5 V 耐压；全志 H3：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；对照两侧调试接口/电平/复位/BOOT 与晶振匹配，迁移时建立逐引脚对照表（本篇 R06-002-cross-porting-error-interrupt）。
4. **控制器/寄存器/中断优先级对照**：ESP32-C3：中断矩阵映射寄存器（按型号 TRM：DPORT/INTERRUPT_CORE0 命名）；中断分配 flags：ESP_INTR_FLAG_LEVEL1–3 / ESP_INTR_FLAG_IRAM / ESP_INTR_FLAG_EDGE（按 IDF 与芯片限制）；全志 H3：设备树：interrupt-parent / interrupts 属性与触发类型；/sys/kernel/debug/gpio 与 pinctrl pinmux-pins（引脚占用/复用）；初始化按「时钟/复位 → 中断优先级/向量 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」重排，逐项以 ESP32-C3 Technical Reference Manual v1.3 与 Allwinner H3 Datasheet 与 User Manual 和两侧 SDK 头文件复核复位值与保留位（本篇 R06-002-cross-porting-error-interrupt）。
5. **API/命令与工具链对照**：ESP32-C3：portYIELD_FROM_ISR()；portENTER_CRITICAL_ISR() / portEXIT_CRITICAL_ISR()；命令 `idf.py build`；全志 H3：gpio_keys（设备树输入子系统，wakeup-source）；request_threaded_irq()（内核驱动，线程化中断）；命令 `cat /sys/kernel/debug/pinctrl/*/pinmux-pins`；阻塞/异步/回调语义、栈单位与设定宏要分别实现，命令版本以相应 SDK/内核帮助为准（本篇 R06-002-cross-porting-error-interrupt）。
6. **主对照表、RTOS 差异表、双平台代码与复验方法**：主表 5 行按「ISR 最小化与延迟处理」维度并且列出 ESP32-C3 与 全志 H3 的引脚/寄存器/API/错误/命令事实，RTOS 差异表按 RTOS API/中断优先级/时钟与 tick/看门狗/调度设定宏逐项对照，代码片段含 ESP32-C3 侧与 全志 H3 侧两份最小示例，查验卡/快照/示例向量均带 R06-002-cross-porting-error-interrupt 定位码；调试时优先查明 FreeRTOS 设定：configMAX_SYSCALL_INTERRUPT_PRIORITY / portENTER_CRITICAL() 与 request_threaded_irq()（内核驱动，线程化中断） 的供电、时钟、栈预算与版本差异，按两侧分别跑最小用例并记录数据（本篇 R06-002-cross-porting-error-interrupt）。
7. **五类主题跨平台交叉对照**：除本域 中断优先级与响应（中断优先级）外，同页还需复核 RTOS 内核与并发（RTOS）：ESP32-C3 运行 ESP-IDF v5.5.x 自带的 FreeRTOS，ESP32-C3 采用 ESP-IDF FreeRTOS …；全志 H3 Allwinner H3（四核 Cortex-A7） 运行 Linux 6.1/6.6 mainline（pinctrl…；时钟树与定时源（时钟）：ESP32-C3 时钟树：160 MHz（CPU）+ APB 80 MHz，主晶振经 PLL 倍频产生 CPU 时钟，APB 时钟驱动 T…；全志 H3 Allwinner H3（四核 Cortex-A7） 时钟：1.2 GHz（四核 A7），内核时钟源为 ARM arch…；看门狗与复位安全（看门狗）：ESP32-C3 看门狗体系：Task Watchdog（TWDT，esp_task_wdt）监控一个或多个任务（涵盖 IDLE 任务，配…；全志 H3 Allwinner H3（四核 Cortex-A7） 看门狗：Linux watchdog 子系统 /dev/watch…；调度与实时性（调度）：ESP32-C3 的 ESP-IDF FreeRTOS 单核调度器运行抢占式调度，任务优先级 0–24，同优先级按时间片轮转，无 SMP …；全志 H3 Allwinner H3（四核 Cortex-A7） 的调度与实时性：Linux CFS（SCHED_OTHER）负责普…；两侧 RTOS、中断优先级、时钟源、看门狗与调度策略不同，改一个接口或设置时要同步复核其余主题并保留两平台回归记录（本篇 R06-002-cross-porting-error-interrupt）。
8. **模块接线、探针与保护对照**：ESP32-C3：SWD/JTAG 调试探针（按板载接口：Xtensa 用 JTAG，RISC-V 用 USB/JTAG 或板载调试器）；按键中断实验（普通 GPIO + 10k 上拉 + 100nF 去抖，避开 strapping 引脚）；全志 H3：示波器/逻辑分析仪（GPIO 翻转、PWM 与中断测量，注意 3.3V 电平）；外接 RTC/看门狗或 GPIO 按键（按板卡 40-pin/排针，以免 5V 直连）；按两侧电平决定电平转换/分压（5V↔3.3V 按实际）、TX/RX 交叉、SWD/调试引脚保留、共地与去耦；示波器/逻辑分析仪探头共地，比较两侧接线差异并优先选两侧都易复用的调试与测试方案（本表 R06-002-cross-porting-error-interrupt）。
9. **错误码/现象与定位方法对照**：ESP32-C3：configASSERT 触发（ISR 中调用了非 FromISR 的 FreeRTOS API）；中断反复进入（未清 GPIO_STATUS 或外设中断标志）；Brownout detector was triggered（ISR 大电流/供电跌落）；全志 H3：中断未触发（GPIO 未设置中断触发沿/引脚被外设驱动占用）；IRQ 亲和未生效或中断集中在 CPU0 导致抖动；用户态 gpiomon 权限不足（无 gpio 组/udev 规则）；把两侧错误归类为供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗，用 ESP32-C3 的 `riscv32-esp-elf-gdb build/c3.elf` 与 全志 H3 的 `ls /sys/class/pwm/` 留证（本表 R06-002-cross-porting-error-interrupt）。
10. **边界条件、版本与低功耗/安全对照**：ESP32-C3：ISR 内禁止阻塞、打印与长循环，复杂处理用队列/任务通知延迟到任务上下文；ESP32-C3 为 RISC-V 单核 160 MHz，运用 FreeRTOS 单核移植与 RISC-V CLIC 中断控制器，无 SMP 多核调度；全志 H3：按键/编码器输入在设备树用 gpio-keys 或 libgpiod 边沿事件，软件去抖（时间戳过滤或驱动 debounce）；MCU 的中断向量优先级概念不能直接套到 Linux 用户态，需按线程优先级与 IRQ 亲和规划；低功耗需比较睡眠模式/唤醒源/调试器漏电，安全需按两侧量产要求关闭调试与默认口令；量产前以两侧 SDK/RTOS 版本复核边界条件与勘误（本表 R06-002-cross-porting-error-interrupt）。
11. **从 ESP32-C3 迁到 全志 H3 的 5 步方法与测试**：步骤 1 对照引脚/调试/电平/供电与中断优先级并建立映射表；步骤 2 重写时钟树、定时器/tick、看门狗与控制器寄存器/接口；步骤 3 迁移 RTOS/线程/队列/信号量/定时器 API 与设定宏；步骤 4 对照错误码/复位标志/日志/逻辑分析仪波形定位；步骤 5 在 全志 H3 上逐项测试任务周期、中断延迟、看门狗复位、低功耗与栈水位并记录版本与实测；任一步未通过都不算完成迁移，需回到对照表修订后再回归（本表 R06-002-cross-porting-error-interrupt）。
12. **来源、核验日期与口径边界**：核验日期 2026-12-17，本篇编号 R06-002-cross-porting-error-interrupt；ESP32-C3 根据 Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL） 与 Espressif ESP32-C3 Series Datasheet v1.4 Pin Definitions，全志 H3 根据 Allwinner H3 Datasheet 与 User Manual（GPIO/PWM/CCU 章节，2026-12 核验） 与 Allwinner Linux mainline pinctrl-sunxi / pwm-sunxi 文档与内核绑定；未在两侧官方手册/RTOS/内核文档/勘误核到的差异不得用于量产签核；对照表与双平台示例中的参数需按各自手册与实板条件复测，记录型号、板卡版本、供电、时钟源、固件/SDK 版本与仪器（本篇 R06-002-cross-porting-error-interrupt）。

## 对照表

| 对照维度 | ESP32-C3 做法/事实 | 全志 H3 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| 中断/优先级错误 | ESP32-C3：configASSERT 触发（ISR 中调用了非 FromISR 的 FreeRTOS API） | 全志 H3：中断未触发（GPIO 未配置中断触发沿/引脚被外设驱动占用） | ESP32-C3 与 全志 H3 的差异：ISR 内禁止阻塞、打印与长循环，复杂处理用队列/任务通知延迟到任务上下文；按键/编码器输入在设备树用 gpio-keys 或 libgpiod 边沿事件，软件去抖（时间戳过滤或驱动 debounce）；对照两侧寄存器/接口/命令后再在 全志 H3 侧跑最小验证（ISR 最小化与延迟处理）。 |
| 时钟/时基错误 | ESP32-C3：中断反复进入（未清 GPIO_STATUS 或外设中断标志） | 全志 H3：IRQ 亲和未生效或中断集中在 CPU0 导致抖动 | ESP32-C3 与 全志 H3 的差异：ESP32-C3 为 RISC-V 单核 160 MHz，采用 FreeRTOS 单核移植与 RISC-V CLIC 中断控制器，无 SMP 多核调度；MCU 的中断向量优先级概念不能直接套到 Linux 用户态，需按线程优先级与 IRQ 亲和规划；对照两侧寄存器/接口/命令后再在 全志 H3 侧跑最小验证（ISR 最小化与延迟处理）。 |
| 栈/异常崩溃 | ESP32-C3：Brownout detector was triggered（ISR 大电流/供电跌落） | 全志 H3：用户态 gpiomon 权限不足（无 gpio 组/udev 规则） | ESP32-C3 与 全志 H3 的差异：ESP32-C3 的 GPIO 中断经 GPIO_PINn_REG 配置触发沿与使能，状态位在 GPIO_STATUS_REG，清除用 W1TC；Allwinner H3（四核 Cortex-A7） 的 Linux GPIO 中断经由 SoC GPIO 控制器汇聚到 GIC/PLIC，系统延迟受中断亲和、线程调度与内核抢占影响；对照两侧寄存器/接口/命令后再在 全志 H3 侧跑最小验证（ISR 最小化与延迟处理）。 |
| 看门狗复位 | ESP32-C3：ESP_ERR_INVALID_ARG（GPIO 大于 21 或 GPIO11–17 为 Flash） | 全志 H3：中断风暴（按键抖动/电平触发未清或硬件毛刺） | ESP32-C3 与 全志 H3 的差异：ESP-IDF 中高优先级中断（高于 configMAX_SYSCALL_INTERRUPT_PRIORITY）不得调用 FreeRTOS API，若 ISR 位于 Flash 且需在 Flash 操作期间响应，必须用 ESP_INTR_FLAG_IRAM 并把 ISR 放入 IRAM；实时测试时用 /proc/interrupts 对比 IRQ 计数与 CPU 分布，用逻辑分析仪测硬件引脚到用户态时间戳的端到端延迟；对照两侧寄存器/接口/命令后再在 全志 H3 侧跑最小验证（ISR 最小化与延迟处理）。 |
| 任务/调度错误 | ESP32-C3：E (log) gpio: gpio_set_level: GPIO output not enabled | 全志 H3：设备树中断号/触发类型写错导致 probe 失败 | ESP32-C3 与 全志 H3 的差异：ISR 内禁止阻塞、打印与长循环，复杂处理用队列/任务通知延迟到任务上下文；按键/编码器输入在设备树用 gpio-keys 或 libgpiod 边沿事件，软件去抖（时间戳过滤或驱动 debounce）；对照两侧寄存器/接口/命令后再在 全志 H3 侧跑最小验证（ISR 最小化与延迟处理）。 |

## RTOS/中断/时钟/看门狗/调度差异对照

| RTOS/中断/时钟/看门狗/调度维度 | ESP32-C3 事实 | 全志 H3 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| RTOS 内核与 API | ESP32-C3：ESP-IDF FreeRTOS（单核）；架构/存储：RISC-V RV32IMC 单核 160 MHz；400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口 | 全志 H3：Linux 内核实时调度（PREEMPT_RT 自 Linux 6.12 主线合入；旧内核需 RT 补丁）；Allwinner H3 mainline/Armbian 内核；用户态 cyclictest/chrt/taskset；架构/存储：ARM Allwinner H3 四核 Cortex-A7；512 MB–1 GB DDR3 | 把 ESP32-C3 的任务/队列/信号量/定时器调用改写为 全志 H3 对应 API，核对栈单位、内核与内存模型（ISR 最小化与延迟处理） |
| 中断优先级 | ESP32-C3：FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；GPIO 中断矩阵 + RISC-V CLIC 中断控制器（ESP-IDF 封装） | 全志 H3：Linux 调度策略：SCHED_OTHER（CFS）、SCHED_FIFO/SCHED_RR（实时优先级 1–99，数值越大越高）、SCHED_DEADLINE（runtime/deadline/period）；中断由 GIC/PLIC 分发并可设置 IRQ affinity；GIC（ARM）接收 PIO 中断 | 列出中断源表并按 全志 H3 的优先级位数/向量规则重排，复测抢占关系与 ISR 延迟 |
| 时钟与 tick | ESP32-C3：160 MHz（CPU）+ APB 80 MHz；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基 | 全志 H3：1.2 GHz（四核 A7）；内核 CONFIG_HZ（常见 250/1000）与 NO_HZ_IDLE；ARM arch_timer 与 sunxi timer（H3）；用户态 timerfd/clock_gettime(CLOCK_MONOTONIC) | 按 全志 H3 时钟树重算分频/tick/看门狗时钟，实测节拍与漂移 |
| 看门狗 | ESP32-C3：Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；Deep-sleep 下 RTC 内存保持 | 全志 H3：Linux /dev/watchdog（sunxi_wdt）+ wdctl 查询 + systemd RuntimeWatchdogSec；AXP PMIC 管理电源与 RTC 唤醒（H3/H6/A64 板） | 对照 全志 H3 看门狗启动/喂狗/复位标志流程，喂狗不得依赖最低优先级任务 |
| 调度与配置宏 | ESP32-C3：CONFIG_FREERTOS_HZ / configMAX_SYSCALL_INTERRUPT_PRIORITY / CONFIG_ESP_TASK_WDT_TIMEOUT_S；任务栈以字节计（xTaskCreate 的 usStackDepth 在 ESP-IDF 中为字节），用 uxTaskGetStackHighWaterMark 检查余量；ESP-IDF v5.5.x / arduino-esp32 3.3.x | 全志 H3：CONFIG_PREEMPT_RT / isolcpus= / nohz_full= / irqaffinity=（boot.scr 或 extlinux.conf）/ RuntimeWatchdogSec=；用户线程栈默认 8 MB（ulimit -s）但实时线程需 mlockall 锁定内存避免缺页抖动；内核栈固定大小按架构；Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x | 把 ESP32-C3 静态配置迁移到 全志 H3 配置宏/设备树/Kconfig，复测调度抖动与栈水位 |

## 命令 / 代码片段

### ESP32-C3 侧片段

```c
// ESP-IDF v5.5.x · ESP32-C3 · ESP32-C3-WROOM-02 · R06-002
// 主题: ISR 最小化与延迟处理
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

### 全志 H3 侧片段

```bash
# R06-002 · 全志 H3 · 中断优先级与响应 | 核验日期 2026-12-17
# 适用: Allwinner H3（Orange Pi PC/Zero） | OS/内核: Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x
# 主题: ISR 最小化与延迟处理 | 命令/接口名按实机替换，先读 --help/manual
set -u
gpioinfo
gpioget -c gpiochip0 6
gpioset -c gpiochip0 6=1
gpiomon -c gpiochip0 6
dtc -I dtb -O dts /boot/dtb/allwinner/board.dtb > board.dts
cat /sys/kernel/debug/pinctrl/*/pinmux-pins
ls /sys/class/pwm/
echo 'verify R06-002 interrupt allwinner done'
```

## 使用与核验建议

处理 ESP32-C3 ↔ 全志 H3（ESP32-C3 ↔ 全志 H3）的「ISR 最小化与延迟处理」时，把 /sys/kernel/debug/gpio 与 pinctrl pinmux-pins（引脚占用/复用） 作为入口、request_threaded_irq()（内核驱动，线程化中断） 作为交叉查验项，按对照表与代码片段做最小 RTOS/实时性联调（本篇 R06-002-cross-porting-error-interrupt）。 本页为跨平台对照，涉及 ESP32-C3 与 全志 H3；迁移前先比较两侧的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与电平，再按 5 步复验；宜先按适用范围与版本查验数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小复验；R06-002 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R06-002-cross-porting-error-interrupt）。

## 易错点与边界条件

- 中断未触发（GPIO 未设定中断触发沿/引脚被外设驱动占用）（本表 R06-002-cross-porting-error-interrupt 观察项）。
- IRQ 亲和未生效或中断集中在 CPU0 导致抖动（本篇 R06-002-cross-porting-error-interrupt 观察项）。
- 用户态 gpiomon 权限不足（无 gpio 组/udev 规则）（本篇 R06-002-cross-porting-error-interrupt 观察项）。
- 电气与实时边界：ESP32-C3：3.3 V；GPIO 非 5 V 耐压；全志 H3：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；未用引脚/晶振匹配、调试器连接、电源去耦与中断优先级都会影响「ISR 最小化与延迟处理」结果，超出本篇手册范围的操作不得作为量产依据（本篇 R06-002-cross-porting-error-interrupt）。
- 版本边界：R06-002-cross-porting-error-interrupt 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/RTOS 设定在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本表 R06-002-cross-porting-error-interrupt）。

## 迁移提示

- 本表为跨平台对照，涉及 ESP32-C3 与 全志 H3；迁移前先比较两侧的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与电平，再按 5 步验证；本页 R06-002-cross-porting-error-interrupt 迁移前先核对「ISR 最小化与延迟处理」涉及的 RTOS/中断优先级/时钟/看门狗/调度差异（焦点 /sys/kernel/debug/gpio 与 pinctrl pinmux-pins（引脚占用/复用） 与 request_threaded_irq()（内核驱动，线程化中断）），先跑最小任务/中断/定时/看门狗用例，再逐项验证周期抖动、栈水位与低功耗；差异对照见下方 5 步方法。

## 从 ESP32-C3 迁到 全志 H3 的 5 步方法与验证

- 步骤 1（引脚/调试/电平）：对照 ESP32-C3 与 全志 H3 的调试接口、引脚复用、电平与供电，建立逐引脚映射表并标出 /sys/kernel/debug/gpio 与 pinctrl pinmux-pins（引脚占用/复用） 与 request_threaded_irq()（内核驱动，线程化中断） 的差异（R06-002-cross-porting-error-interrupt）。
- 步骤 2（时钟/中断/看门狗/寄存器）：把 ESP32-C3 的时钟树、中断优先级与看门狗配置改写为 全志 H3 对应寄存器/接口，逐项回读并测节拍（R06-002-cross-porting-error-interrupt）。
- 步骤 3（RTOS/API/配置宏）：把 ESP32-C3 的 portYIELD_FROM_ISR() 改写为 全志 H3 的 gpio_keys（设备树输入子系统，wakeup-source），迁移任务/队列/信号量/定时器与配置宏（R06-002-cross-porting-error-interrupt）。
- 步骤 4（错误码/日志/波形）：对照两侧 configASSERT 触发（ISR 中调用了非 FromISR 的 FreeRTOS API） 与 中断未触发（GPIO 未配置中断触发沿/引脚被外设驱动占用），用 `idf.py build` 与 `cat /sys/kernel/debug/pinctrl/*/pinmux-pins` 留证并定位（R06-002-cross-porting-error-interrupt）。
- 步骤 5（验证/回归）：在 全志 H3 上验证任务周期、中断延迟、看门狗复位、低功耗与栈水位，记录两侧版本、实测值与失败案例，未通过则回到对照表修订（R06-002-cross-porting-error-interrupt）。

## R06 RTOS/中断/时钟实作任务单（R06-002）

- 任务 A（ESP32-C3 ↔ 全志 H3）：围绕「ISR 最小化与延迟处理」在 /sys/kernel/debug/gpio 与 pinctrl pinmux-pins（引脚占用/复用） 上搭建最小复验，记录 `dtc -I dtb -O dts /boot/dtb/allwinner/board.dtb > board.dts` 的输出，并比对 `/sys/kernel/debug/gpio 与 pinctrl pinmux-pins（引脚占用/复用）` 的读回值（R06-002-cross-porting-error-interrupt）。
- 任务 B：以 request_threaded_irq()（内核驱动，线程化中断） 作交叉排查，对照 `libgpiod v2：gpiod_line_settings_new() / gpiod_line_request() / event fd + epoll` 与 `3.3V/5V/GND 排针引脚` 排查时钟/电平/中断优先级/看门狗状态标志，记录 R06-002 实测数据与日志（R06-002-cross-porting-error-interrupt）。
- 任务 C：构造「gpioset EBUSY（引脚被 gpio-keys/leds/外设驱动占用）」边界场景，按本表定位步骤排查并用 `ls /sys/class/pwm/` 复验，保留修改前后寄存器/日志/波形截图（R06-002-cross-porting-error-interrupt）。
- 验收记录：型号 ESP32-C3 ↔ 全志 H3｜SDK ESP-IDF v5.5.x｜文档 ESP32-C3 Technical Reference Manual v1.3｜主题：中断优先级与响应（交叉五类）｜R06-002｜本表 R06-002-cross-porting-error-interrupt｜核验人/日期：______。

```bash
# R06-002 复核命令单 | ESP32-C3 ↔ 全志 H3 | ESP32-C3 ↔ 全志 H3
# 主题: ISR 最小化与延迟处理 | 域: 中断优先级与响应 | 焦点: /sys/kernel/debug/gpio 与 pinctrl pinmux-pins（引脚占用/复用）
gpiomon -c gpiochip0 17 2>/dev/null // true
gpiodetect
gpioinfo
gpioget -c gpiochip0 6
echo 'verify R06-002 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | 调试串口/USB（保留，不与目标 GPIO 冲突）；板级 40-pin 排针（按板卡引脚图） | 设备树：interrupt-parent / interrupts 属性与触发类型 / 3.3V/5V/GND 排针引脚 的复用、电平、调试口与时钟约束 | R06-002-P784 |
| RTOS/中断/时钟配置（示例） | 优先级示例 9；tick 示例 6 ms；超时示例 1874 ms | 内核配置：CONFIG_GPIO_SYSFS（已弃用）/ CONFIG_GPIO_CDEV / /proc/irq/&lt;irq>/smp_affinity_list（IRQ 亲和性）；示例位域 0x19，按 ESP32-C3 Technical Reference Manual v1.3 读回 | R06-002-R794 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 640 ms；栈/队列深度示例 3 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-002-T531 |
| 保护/恢复与错误项 | 错误示例：IRQ 亲和未生效或中断集中在 CPU0 导致抖动；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-002-E114 |
| 复核命令与证据 | `gpioset -c gpiochip0 6=1` | ESP32-C3 ↔ 全志 H3；保留日志/波形/寄存器读回与版本 | R06-002-C774 |

- 本页核对顺序：调试串口/USB（保留，不与目标 GPIO 冲突） → 内核配置：CONFIG_GPIO_SYSFS（已弃用）/ CONFIG_GPIO_CDEV → IRQ 亲和未生效或中断集中在 CPU0 导致抖动 → `gpioset -c gpiochip0 6=1`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-002-cross-porting-error-interrupt）。
- 本页唯一编号：R06-002-cross-porting-error-interrupt-3503；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 3.3V/5V/GND 排针引脚（本页 R06-002-cross-porting-error-interrupt）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（中断优先级与响应） | GPIO 中断输入（3.3V 电平，按键需上拉与去抖） | 内核配置：CONFIG_GPIO_SYSFS（已弃用）/ CONFIG_GPIO_CDEV | libgpiod 命令行：gpiomon -c gpiochip0 &lt;line> / gpionotify | gpioinfo 找不到/line 编号与 bank×32+pin 不一致（驱动 base/SoC 差异，需以 gpioinfo 为准） | `dtc -I dtb -O dts /boot/dtb/allwinner/board.dtb > board.dts` | R06-002-cross-porting-error-interrupt-S1-2183 |
| 快照 2（中断优先级与响应） | 调试串口/USB（保留，不与目标 GPIO 冲突） | /proc/interrupts（中断控制器、IRQ 号与各 CPU 计数） | gpio_keys（设备树输入子系统，wakeup-source） | gpioset EBUSY（引脚被 gpio-keys/leds/外设驱动占用） | `cat /sys/kernel/debug/pinctrl/*/pinmux-pins` | R06-002-cross-porting-error-interrupt-S2-4232 |
| 快照 3（中断优先级与响应） | 示波器/逻辑分析仪（测中断响应与 ISR 翻转，共地） | /proc/irq/&lt;irq>/smp_affinity_list（IRQ 亲和性） | request_threaded_irq()（内核驱动，线程化中断） | pinctrl 配置冲突导致引脚无输出（DT 中同一引脚功能重复） | `ls /sys/class/pwm/` | R06-002-cross-porting-error-interrupt-S3-1339 |
| 快照 4（中断优先级与响应） | 板级 40-pin 排针（按板卡引脚图） | 设备树：interrupt-parent / interrupts 属性与触发类型 | irq_set_affinity_hint() / echo &lt;cpu> > /proc/irq/N/smp_affinity_list | 中断未触发（GPIO 未配置中断触发沿/引脚被外设驱动占用） | `cat /proc/interrupts / head -30` | R06-002-cross-porting-error-interrupt-S4-3548 |
| 快照 5（中断优先级与响应） | 3.3V/5V/GND 排针引脚 | /sys/kernel/debug/gpio 与 pinctrl pinmux-pins（引脚占用/复用） | epoll_wait() 监听 GPIO event fd | IRQ 亲和未生效或中断集中在 CPU0 导致抖动 | `gpiomon -c gpiochip0 17 2>/dev/null // true` | R06-002-cross-porting-error-interrupt-S5-3136 |
| 快照 6（中断优先级与响应） | GPIO 中断输入（3.3V 电平，按键需上拉与去抖） | libgpiod v2：gpiod_line_settings_new() / gpiod_line_request() / event fd + epoll | libgpiod v2：gpiod_chip_open() / gpiod_line_request() / gpiod_line_event_wait() | 用户态 gpiomon 权限不足（无 gpio 组/udev 规则） | `gpiodetect` | R06-002-cross-porting-error-interrupt-S6-3344 |
| 快照 7（中断优先级与响应） | 调试串口/USB（保留，不与目标 GPIO 冲突） | 内核配置：CONFIG_GPIO_SYSFS（已弃用）/ CONFIG_GPIO_CDEV | libgpiod 命令行：gpiomon -c gpiochip0 &lt;line> / gpionotify | 中断风暴（按键抖动/电平触发未清或硬件毛刺） | `gpioinfo` | R06-002-cross-porting-error-interrupt-S7-6569 |
| 快照 8（中断优先级与响应） | 示波器/逻辑分析仪（测中断响应与 ISR 翻转，共地） | /proc/interrupts（中断控制器、IRQ 号与各 CPU 计数） | gpio_keys（设备树输入子系统，wakeup-source） | 设备树中断号/触发类型写错导致 probe 失败 | `gpioget -c gpiochip0 6` | R06-002-cross-porting-error-interrupt-S8-6667 |
| 快照 9（中断优先级与响应） | 板级 40-pin 排针（按板卡引脚图） | /proc/irq/&lt;irq>/smp_affinity_list（IRQ 亲和性） | request_threaded_irq()（内核驱动，线程化中断） | gpioinfo 找不到/line 编号与 bank×32+pin 不一致（驱动 base/SoC 差异，需以 gpioinfo 为准） | `gpioset -c gpiochip0 6=1` | R06-002-cross-porting-error-interrupt-S9-5361 |
| 快照 10（中断优先级与响应） | 3.3V/5V/GND 排针引脚 | 设备树：interrupt-parent / interrupts 属性与触发类型 | irq_set_affinity_hint() / echo &lt;cpu> > /proc/irq/N/smp_affinity_list | gpioset EBUSY（引脚被 gpio-keys/leds/外设驱动占用） | `gpiomon -c gpiochip0 6` | R06-002-cross-porting-error-interrupt-S10-7817 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `IRQ=EXTI14 PRIO=3 GROUP=NVIC_1 LAT=27us FLAGS=0x05` | 中断源/优先级/分组/延迟/标志记录模板 | R06-002-V266 |
| V2 | `IRQ=EXTI6 PRIO=8 GROUP=NVIC_2 LAT=48us FLAGS=0x0D` | 中断源/优先级/分组/延迟/标志记录模板 | R06-002-V746 |
| V3 | `IRQ=EXTI13 PRIO=5 GROUP=NVIC_3 LAT=8us FLAGS=0x86` | 中断源/优先级/分组/延迟/标志记录模板 | R06-002-V113 |
| V4 | `IRQ=EXTI14 PRIO=14 GROUP=NVIC_3 LAT=42us FLAGS=0xD5` | 中断源/优先级/分组/延迟/标志记录模板 | R06-002-V732 |
| V5 | `IRQ=EXTI7 PRIO=12 GROUP=NVIC_3 LAT=17us FLAGS=0x03` | 中断源/优先级/分组/延迟/标志记录模板 | R06-002-V676 |
| V6 | `IRQ=EXTI15 PRIO=4 GROUP=NVIC_2 LAT=48us FLAGS=0xF1` | 中断源/优先级/分组/延迟/标志记录模板 | R06-002-V076 |
| V7 | `IRQ=EXTI7 PRIO=13 GROUP=NVIC_3 LAT=29us FLAGS=0xC5` | 中断源/优先级/分组/延迟/标志记录模板 | R06-002-V986 |
| V8 | `IRQ=EXTI2 PRIO=8 GROUP=NVIC_0 LAT=24us FLAGS=0x0D` | 中断源/优先级/分组/延迟/标志记录模板 | R06-002-V137 |
| V9 | `IRQ=EXTI15 PRIO=3 GROUP=NVIC_3 LAT=47us FLAGS=0x4F` | 中断源/优先级/分组/延迟/标志记录模板 | R06-002-V288 |
| V10 | `IRQ=EXTI4 PRIO=6 GROUP=NVIC_2 LAT=2us FLAGS=0x56` | 中断源/优先级/分组/延迟/标志记录模板 | R06-002-V011 |

## 来源与口径

- Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）
- Allwinner H3 Datasheet 与 User Manual（GPIO/PWM/CCU 章节，2026-12 核验）
- Espressif ESP32-C3 Series Datasheet v1.4 Pin Definitions
- Allwinner Linux mainline pinctrl-sunxi / pwm-sunxi 文档与内核绑定

- 口径说明（R06-002-cross-porting-error-interrupt）：适用 ESP32-C3 ↔ 全志 H3，主题「ISR 最小化与延迟处理」，域 中断优先级与响应 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-003（同系列同表型）](./r06-cross-porting-error-003.md)
- [上一轮同类速查表 R05](./r05-cross-porting-error-002.md)
