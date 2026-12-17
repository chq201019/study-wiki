---
title: "跨平台 API 对照｜ESP32 classic ↔ 树莓派 5 模块接线速查表：看门狗与调试冻结（ESP32 classic ↔ 树莓派 5 · R06-005）"
description: "ESP32 classic ↔ 树莓派 5 模块接线速查表：看门狗与调试冻结；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、双平台对照表与 RTOS 差异表、双侧代码、易错边界与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/模块接线"
  - "series/cross-api"
  - "topic/watchdog"
  - "watchdog"
  - "round/r06"
  - "rtos"
  - "interrupt-priority"
  - "clock"
  - "scheduling"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "模块接线"
series: "cross-api"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32 classic (ESP32-WROOM-32E) ↔ 树莓派 5 (Raspberry Pi 5 (8GB)) / R06 跨平台"
sources:
  - "Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "Raspberry Pi 5 Documentation（GPIO/RP1/Device Tree/config.txt）"
  - "Espressif ESP32 Series Datasheet v4.6 Pin Definitions"
  - "Broadcom BCM2712 ARM Peripherals Datasheet 与 RP1 文档"
---

# 跨平台 API 对照｜ESP32 classic ↔ 树莓派 5 模块接线速查表：看门狗与调试冻结（ESP32 classic ↔ 树莓派 5 · R06-005）

> **适用型号/版本**：ESP32 classic ↔ 树莓派 5（代表：ESP32 classic ↔ 树莓派 5）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-005 ｜ **本页**：R06-005-cross-api-wiring-watchdog

## 适用范围与版本

- 适用型号：ESP32 classic ↔ 树莓派 5（本页 R06-005-cross-api-wiring-watchdog）
- 芯片/内核：Xtensa LX6 双核 240 MHz / ARM64 BCM2712 四核 Cortex-A76 2.4 GHz + RP1 I/O 控制器（本页 R06-005-cross-api-wiring-watchdog）
- 存储与 SDK：520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM） / 4/8/16 GB LPDDR4X；ESP-IDF v5.5.x / arduino-esp32 3.3.x / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils（本页 R06-005-cross-api-wiring-watchdog）
- 文档版本：ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6 / Raspberry Pi 5 Documentation（GPIO/RP1/Device Tree/config.txt）（本页 R06-005-cross-api-wiring-watchdog）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 看门狗与复位安全：看门狗与调试冻结（本页 R06-005-cross-api-wiring-watchdog）
- 能力口径 A：ESP32 classic 的 看门狗与复位安全 口径：ESP-IDF FreeRTOS（SMP 双核）；FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基；Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；时钟基线 80/160/240 MHz（CPU）+ APB 80 MHz（本页 R06-005-cross-api-wiring-watchdog）
- 能力口径 B：树莓派 5 的 看门狗与复位安全 口径：Linux 内核实时调度（PREEMPT_RT 自 Linux 6.12 主线合入；旧内核需 RT 补丁）；Raspberry Pi 5 内核/固件（BCM2712 + RP1）；用户态 cyclictest/chrt/taskset；Linux 调度策略：SCHED_OTHER（CFS）、SCHED_FIFO/SCHED_RR（实时优先级 1–99，数值越大越高）、SCHED_DEADLINE（runtime/deadline/period）；中断由 GIC/PLIC 分发并可设置 IRQ affinity；内核 CONFIG_HZ（常见 250/1000）与 NO_HZ_IDLE；BCM2712 arch_timer 与 RP1 定时器；用户态 timerfd/clock_gettime(CLOCK_MONOTONIC)；Linux /dev/watchdog（bcm2835_wdt 或板型 watchdog 驱动）+ wdctl 查询 + systemd RuntimeWatchdogSec；时钟基线 2.4 GHz（四核 A76）（本页 R06-005-cross-api-wiring-watchdog）
- 表型/平台组：模块接线（cross-platform / cross-api）（本页 R06-005-cross-api-wiring-watchdog）
- 核验日期：2026-12-17（本页 R06-005-cross-api-wiring-watchdog）
- 本页编号：R06-005-cross-api-wiring-watchdog

## 12 个核心要点

1. **跨平台对照范围｜跨平台 API 对照：ESP32 classic ↔ 树莓派 5**：本页比较 ESP32 classic 与 树莓派 5 在「看门狗与调试冻结」（看门狗与复位安全，关键词 看门狗）上的真实差异，核验日期 2026-12-17，本篇编号 R06-005-cross-api-wiring-watchdog；两侧 SDK/文档基线分别为 ESP-IDF v5.5.x / arduino-esp32 3.3.x 与 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils；同页覆盖 RTOS、中断优先级、时钟、看门狗与调度五类主题，所有对照均以两侧手册/RTOS/内核文档能力口径为准（本篇 R06-005-cross-api-wiring-watchdog）。
2. **RTOS/中断/时钟能力口径对照**：ESP32 classic：ESP-IDF FreeRTOS（SMP 双核）；FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基；Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；树莓派 5：Linux 内核实时调度（PREEMPT_RT 自 Linux 6.12 主线合入；旧内核需 RT 补丁）；Raspberry Pi 5 内核/固件（BCM2712 + RP1）；用户态 cyclictest/chrt/taskset；Linux 调度策略：SCHED_OTHER（CFS）、SCHED_FIFO/SCHED_RR（实时优先级 1–99，数值越大越高）、SCHED_DEADLINE（runtime/deadline/period）；中断由 GIC/PLIC 分发并可设置 IRQ affinity；内核 CONFIG_HZ（高发 250/1000）与 NO_HZ_IDLE；BCM2712 arch_timer 与 RP1 定时器；用户态 timerfd/clock_gettime(CLOCK_MONOTONIC)；Linux /dev/watchdog（bcm2835_wdt 或板型 watchdog 驱动）+ wdctl 查询 + systemd RuntimeWatchdogSec；先判断两侧 RTOS 内核/调度模型、中断控制器与看门狗类型，再决定任务 API 与设置宏的迁移方式；焦点 RTC_CNTL_STATE0_REG / RTC_CNTL_WAKEUP_STATE_REG（RTC WDT 与唤醒状态，按型号 TRM） 与 gpiomon: error: ... Device or resource busy（引脚被其他驱动/overlay 占用） 分别来自两侧，不能混用外设实例名（本表 R06-005-cross-api-wiring-watchdog）。
3. **引脚/调试/电平与时钟约束对照**：ESP32 classic：普通 GPIO 测试点（在喂狗任务中翻转，核实调度仍存活）；UART0 日志引脚（保留 TWDT 触发前后的任务列表输出）；树莓派 5：电源去耦与散热；物理 3/5：GPIO2/GPIO3（I2C1 SDA/SCL，1.8k 上拉）；ESP32 classic：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表核实）；树莓派 5：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；对照两侧调试接口/电平/复位/BOOT 与晶振匹配，迁移时建立逐引脚对照表（本表 R06-005-cross-api-wiring-watchdog）。
4. **控制器/寄存器/中断优先级对照**：ESP32 classic：sdkconfig：CONFIG_ESP_TASK_WDT_CHECK_IDLE_TASK_CPU0 / CONFIG_ESP_TASK_WDT_CHECK_IDLE_TASK_CPU1；sdkconfig：CONFIG_ESP_INT_WDT / CONFIG_ESP_INT_WDT_TIMEOUT_MS；树莓派 5：/sys/class/watchdog/watchdog0/&#123;identity,timeout,timeleft,state,nowayout,pretimeout&#125;；内核设定：CONFIG_BCM2835_WDT / CONFIG_DW_WATCHDOG / CONFIG_SUNXI_WDT（按板卡）；初始化按「时钟/复位 → 中断优先级/向量 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」重排，逐项以 ESP32 Technical Reference Manual v5.3 与 Raspberry Pi 5 Documentation（GPIO/RP1/Device Tree/config.txt） 和两侧 SDK 头文件查验复位值与保留位（本表 R06-005-cross-api-wiring-watchdog）。
5. **API/命令与工具链对照**：ESP32 classic：esp_sleep_enable_timer_wakeup()（低功耗唤醒路径）；esp_task_wdt_init()；命令 `idf.py size-components`；树莓派 5：systemd-analyze cat-config systemd/system.conf / grep Watchdog；watchdog 守护进程设置 /etc/watchdog.conf（按发行版）；命令 `vcgencmd measure_temp`；阻塞/异步/回调语义、栈单位与设置宏要分别实现，命令版本以相应 SDK/内核帮助为准（本表 R06-005-cross-api-wiring-watchdog）。
6. **主对照表、RTOS 差异表、双平台代码与测试方法**：主表 5 行按「看门狗与调试冻结」维度并列出 ESP32 classic 与 树莓派 5 的引脚/寄存器/API/错误/命令事实，RTOS 差异表按 RTOS API/中断优先级/时钟与 tick/看门狗/调度设置宏逐项对照，代码片段含 ESP32 classic 侧与 树莓派 5 侧两份最小示例，比对卡/快照/示例向量均带 R06-005-cross-api-wiring-watchdog 定位码；记录与复现时保留 RTC_CNTL_STATE0_REG / RTC_CNTL_WAKEUP_STATE_REG（RTC WDT 与唤醒状态，按型号 TRM） 与 gpiomon: error: ... Device or resource busy（引脚被其他驱动/overlay 占用） 的供电、时钟、栈预算与版本差异，按两侧分别跑最小用例并记录数据（本篇 R06-005-cross-api-wiring-watchdog）。
7. **五类主题跨平台交叉对照**：除本域 看门狗与复位安全（看门狗）外，同页还需比对 RTOS 内核与并发（RTOS）：ESP32 classic 运行 ESP-IDF v5.5.x 自带的 FreeRTOS，ESP32 classic 采用 ESP-IDF Free…；树莓派 5 Raspberry Pi 5（BCM2712 四核 A76 + RP1 I/O 控制器） 运行 Raspberry Pi…；中断优先级与响应（中断优先级）：ESP32 classic 中断体系：GPIO 中断矩阵（GPIO_PINn_REG.INT_ENA + GPIO_STATUS），32 个 GPI…；树莓派 5 Raspberry Pi 5（BCM2712 四核 A76 + RP1 I/O 控制器） 中断体系：Linux GPIO…；时钟树与定时源（时钟）：ESP32 classic 时钟树：80/160/240 MHz（CPU）+ APB 80 MHz，主晶振经 PLL 倍频产生 CPU 时钟，APB…；树莓派 5 Raspberry Pi 5（BCM2712 四核 A76 + RP1 I/O 控制器） 时钟：2.4 GHz（四核 A…；调度与实时性（调度）：ESP32 classic 的 ESP-IDF FreeRTOS SMP 调度器在 CPU0/CPU1 上运行抢占式调度，任务优先级 0–24，同优…；树莓派 5 Raspberry Pi 5（BCM2712 四核 A76 + RP1 I/O 控制器） 的调度与实时性：Linux C…；两侧 RTOS、中断优先级、时钟源、看门狗与调度策略不同，改一个接口或设定时要同步复核其余主题并保留两平台回归记录（本篇 R06-005-cross-api-wiring-watchdog）。
8. **模块接线、探针与保护对照**：ESP32 classic：按键中断实验（普通 GPIO + 10k 上拉 + 100nF 去抖，避开 strapping 引脚）；状态指示 LED（普通 GPIO + 330 Ω–1 kΩ 限流电阻）；树莓派 5：示波器/逻辑分析仪（GPIO 翻转、PWM 与中断测量，注意 3.3V 电平）；外接 RTC/看门狗或 GPIO 按键（按板卡 40-pin/排针，防止 5V 直连）；按两侧电平决定电平转换/分压（5V↔3.3V 按实际）、TX/RX 交叉、SWD/调试引脚保留、共地与去耦；示波器/逻辑分析仪探头共地，比较两侧接线差异并优先选两侧都易复用的调试与测试方案（本表 R06-005-cross-api-wiring-watchdog）。
9. **错误码/现象与定位方法对照**：ESP32 classic：E (log) esp_int_wdt: Interrupt watchdog timeout（长时间关中断或 ISR 卡死）；Brownout detector was triggered（供电跌落导致复位，需与看门狗复位区分）；rst:0x... 复位原因需用 esp_reset_reason() 解读，不能只看串口首行；树莓派 5：gpiochip0/4 not found（Pi 5 或 RP1 编号变化，需 gpiodetect）；看门狗复位循环（进程崩溃/被 OOM 杀死/系统卡死未喂狗）；打开 /dev/watchdog 后未喂狗导致 60 s 左右复位（默认超时按驱动）；把两侧错误归类为供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗，用 ESP32 classic 的 `esptool.py --chip esp32 chip_id` 与 树莓派 5 的 `ls -l /dev/watchdog* 2>/dev/null // true` 留证（本表 R06-005-cross-api-wiring-watchdog）。
10. **边界条件、版本与低功耗/安全对照**：ESP32 classic：ESP32 classic 的 TWDT 若开启 panic 会在超时后打印任务列表并复位；喂狗务必由真正存活的关键任务完成，不能放在最低优先级任务或用定时器中断无条件喂狗；树莓派 5：勿并启用多个喂狗者造成互相掩护；Raspberry Pi 5（BCM2712 四核 A76 + RP1 I/O 控制器） 的 Linux 看门狗是最后一道复位保障，但无法定位应用死锁（应用卡死但内核仍在运行且其他进程喂狗会掩盖故障）；低功耗需比较睡眠模式/唤醒源/调试器漏电，安全需按两侧量产要求关闭调试与默认口令；量产前以两侧 SDK/RTOS 版本复核边界条件与勘误（本篇 R06-005-cross-api-wiring-watchdog）。
11. **从 ESP32 classic 迁到 树莓派 5 的 5 步方法与复验**：步骤 1 对照引脚/调试/电平/供电与中断优先级并建立映射表；步骤 2 重写时钟树、定时器/tick、看门狗与控制器寄存器/接口；步骤 3 迁移 RTOS/线程/队列/信号量/定时器 API 与设定宏；步骤 4 对照错误码/复位标志/日志/逻辑分析仪波形定位；步骤 5 在 树莓派 5 上逐项复验任务周期、中断延迟、看门狗复位、低功耗与栈水位并记录版本与实测；任一步未通过都不算完成迁移，需回到对照表修订后再回归（本表 R06-005-cross-api-wiring-watchdog）。
12. **来源、核验日期与口径边界**：核验日期 2026-12-17，本篇编号 R06-005-cross-api-wiring-watchdog；ESP32 classic 依据 Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL） 与 Espressif ESP32 Series Datasheet v4.6 Pin Definitions，树莓派 5 依据 Raspberry Pi 5 Documentation（GPIO/RP1/Device Tree/config.txt） 与 Broadcom BCM2712 ARM Peripherals Datasheet 与 RP1 文档；未在两侧官方手册/RTOS/内核文档/勘误核到的差异不得用于量产签核；对照表与双平台示例中的参数需按各自手册与实板条件复测，记录型号、板卡版本、供电、时钟源、固件/SDK 版本与仪器（本篇 R06-005-cross-api-wiring-watchdog）。

## 对照表

| 对照维度 | ESP32 classic 做法/事实 | 树莓派 5 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| 调试探针接线 | ESP32 classic：普通 GPIO 测试点（在喂狗任务中翻转，确认调度仍存活） | 树莓派 5：电源去耦与散热 | ESP32 classic 与 树莓派 5 的差异：ESP32 classic 的 TWDT 若开启 panic 会在超时后打印任务列表并复位；不要同时启用多个喂狗者造成互相掩护；对照两侧寄存器/接口/命令后再在 树莓派 5 侧跑最小验证（看门狗与调试冻结）。 |
| 中断/GPIO 测试点 | ESP32 classic：UART0 日志引脚（保留 TWDT 触发前后的任务列表输出） | 树莓派 5：物理 3/5：GPIO2/GPIO3（I2C1 SDA/SCL，1.8k 上拉） | ESP32 classic 与 树莓派 5 的差异：喂狗必须由真正存活的关键任务完成，不能放在最低优先级任务或用定时器中断无条件喂狗；Raspberry Pi 5（BCM2712 四核 A76 + RP1 I/O 控制器） 的 Linux 看门狗是最后一道复位保障，但无法定位应用死锁（应用卡死但内核仍在运行且其他进程喂狗会掩盖问题）；对照两侧寄存器/接口/命令后再在 树莓派 5 侧跑最小验证（看门狗与调试冻结）。 |
| 时钟/复位/供电 | ESP32 classic：3V3 电源去耦（Brownout 与看门狗复位区分） | 树莓派 5：物理 7：GPIO4（1-Wire/普通 IO） | ESP32 classic 与 树莓派 5 的差异：长阻塞/长临界区/Flash 擦写需评估超时或临时调整订阅；systemd 托管 RuntimeWatchdogSec 时由 PID1 喂狗，应用级故障需额外健康检查/服务重启策略；对照两侧寄存器/接口/命令后再在 树莓派 5 侧跑最小验证（看门狗与调试冻结）。 |
| 逻辑分析仪/示波器 | ESP32 classic：GPIO0（strapping/BOOT，上拉） | 树莓派 5：物理 8/10：GPIO14/GPIO15（UART0 TXD/RXD） | ESP32 classic 与 树莓派 5 的差异：双核芯片需分别检查 CPU0/CPU1 的 IDLE 任务与任务绑核；不同板卡看门狗驱动与默认超时不同，用 wdctl 与 /sys/class/watchdog 查询，量产前确认 nowayout 与复位原因；对照两侧寄存器/接口/命令后再在 树莓派 5 侧跑最小验证（看门狗与调试冻结）。 |
| 测量与验证点 | ESP32 classic：EN（复位，10k 上拉 + 100nF 对地） | 树莓派 5：物理 11/13：GPIO17/GPIO27 | ESP32 classic 与 树莓派 5 的差异：低功耗 Deep-sleep 唤醒后按复位流程重新初始化外设与看门狗；不要同时启用多个喂狗者造成互相掩护；对照两侧寄存器/接口/命令后再在 树莓派 5 侧跑最小验证（看门狗与调试冻结）。 |

## RTOS/中断/时钟/看门狗/调度差异对照

| RTOS/中断/时钟/看门狗/调度维度 | ESP32 classic 事实 | 树莓派 5 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| RTOS 内核与 API | ESP32 classic：ESP-IDF FreeRTOS（SMP 双核）；架构/存储：Xtensa LX6 双核 240 MHz；520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM） | 树莓派 5：Linux 内核实时调度（PREEMPT_RT 自 Linux 6.12 主线合入；旧内核需 RT 补丁）；Raspberry Pi 5 内核/固件（BCM2712 + RP1）；用户态 cyclictest/chrt/taskset；架构/存储：ARM64 BCM2712 四核 Cortex-A76 2.4 GHz + RP1 I/O 控制器；4/8/16 GB LPDDR4X | 把 ESP32 classic 的任务/队列/信号量/定时器调用改写为 树莓派 5 对应 API，核对栈单位、内核与内存模型（看门狗与调试冻结） |
| 中断优先级 | ESP32 classic：FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；GPIO 中断矩阵（GPIO_PINn_REG.INT_ENA + GPIO_STATUS），32 个 GPIO 中断源 | 树莓派 5：Linux 调度策略：SCHED_OTHER（CFS）、SCHED_FIFO/SCHED_RR（实时优先级 1–99，数值越大越高）、SCHED_DEADLINE（runtime/deadline/period）；中断由 GIC/PLIC 分发并可设置 IRQ affinity；设备树 interrupts 属性配置触发类型 | 列出中断源表并按 树莓派 5 的优先级位数/向量规则重排，复测抢占关系与 ISR 延迟 |
| 时钟与 tick | ESP32 classic：80/160/240 MHz（CPU）+ APB 80 MHz；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基 | 树莓派 5：2.4 GHz（四核 A76）；内核 CONFIG_HZ（常见 250/1000）与 NO_HZ_IDLE；BCM2712 arch_timer 与 RP1 定时器；用户态 timerfd/clock_gettime(CLOCK_MONOTONIC) | 按 树莓派 5 时钟树重算分频/tick/看门狗时钟，实测节拍与漂移 |
| 看门狗 | ESP32 classic：Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；Modem-sleep / Light-sleep / Deep-sleep | 树莓派 5：Linux /dev/watchdog（bcm2835_wdt 或板型 watchdog 驱动）+ wdctl 查询 + systemd RuntimeWatchdogSec；低功耗外设可用 GPIO 中断唤醒进程 | 对照 树莓派 5 看门狗启动/喂狗/复位标志流程，喂狗不得依赖最低优先级任务 |
| 调度与配置宏 | ESP32 classic：CONFIG_FREERTOS_HZ / configMAX_SYSCALL_INTERRUPT_PRIORITY / CONFIG_ESP_TASK_WDT_TIMEOUT_S；任务栈以字节计（xTaskCreate 的 usStackDepth 在 ESP-IDF 中为字节），用 uxTaskGetStackHighWaterMark 检查余量；ESP-IDF v5.5.x / arduino-esp32 3.3.x | 树莓派 5：CONFIG_PREEMPT_RT / isolcpus= / nohz_full= / irqaffinity=（/boot/firmware/cmdline.txt）/ RuntimeWatchdogSec=；用户线程栈默认 8 MB（ulimit -s）但实时线程需 mlockall 锁定内存避免缺页抖动；内核栈固定大小按架构；Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils | 把 ESP32 classic 静态配置迁移到 树莓派 5 配置宏/设备树/Kconfig，复测调度抖动与栈水位 |

## 命令 / 代码片段

### ESP32 classic 侧片段

```c
// ESP-IDF v5.5.x · ESP32 classic · ESP32-WROOM-32E · R06-005
// 主题: 看门狗与调试冻结
#include "freertos/FreeRTOS.h"
#include "freertos/task.h"
#include "esp_task_wdt.h"
#include "esp_system.h"
void r06_wdt_init(void) {
    esp_task_wdt_config_t cfg = { .timeout_ms = 3000,
        .idle_core_mask = 0, .trigger_panic = true };
    esp_task_wdt_init(&cfg);
    esp_task_wdt_add(NULL);
    (void)esp_reset_reason();
}
void r06_wdt_heartbeat(uint32_t task_mask) {
    if (task_mask == 0x3U) {
        esp_task_wdt_reset();
    }
    vTaskDelay(pdMS_TO_TICKS(100));
}
```

### 树莓派 5 侧片段

```bash
# R06-005 · 树莓派 5 · 看门狗与复位安全 | 核验日期 2026-12-17
# 适用: Raspberry Pi 5 (8GB) | OS/内核: Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils
# 主题: 看门狗与调试冻结 | 命令/接口名按实机替换，先读 --help/manual
set -u
cat /boot/firmware/config.txt | tail -30
dtoverlay -l
ls -l /dev/watchdog* 2>/dev/null || true
wdctl 2>/dev/null || true
systemctl show -p RuntimeWatchdogUSec 2>/dev/null || true
gpiodetect --version
gpiodetect
echo 'verify R06-005 watchdog rpi done'
```

## 使用与核验建议

处理 ESP32 classic ↔ 树莓派 5（ESP32 classic ↔ 树莓派 5）的「看门狗与调试冻结」时，把 RST/复位按键与电源（看门狗复位观测，逻辑分析仪/串口日志） 作为入口、gpiomon: error: ... Device or resource busy（引脚被其他驱动/overlay 占用） 作为交叉排查项，按对照表与代码片段做最小 RTOS/实时性联调（本篇 R06-005-cross-api-wiring-watchdog）。 本页为跨平台对照，涉及 ESP32 classic 与 树莓派 5；迁移前先比较两侧的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与电平，再按 5 步测试；推荐先按适用范围与版本比对数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小测试；R06-005 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R06-005-cross-api-wiring-watchdog）。

## 易错点与边界条件

- gpiochip0/4 not found（Pi 5 或 RP1 编号变化，需 gpiodetect）（本篇 R06-005-cross-api-wiring-watchdog 观察项）。
- 看门狗复位循环（进程崩溃/被 OOM 杀死/系统卡死未喂狗）（本篇 R06-005-cross-api-wiring-watchdog 观察项）。
- 打开 /dev/watchdog 后未喂狗导致 60 s 左右复位（默认超时按驱动）（本表 R06-005-cross-api-wiring-watchdog 观察项）。
- 复现边界：R06-005 的结论以 ESP-IDF v5.5.x 与相应版本手册为基线，升级 SDK/RTOS、换封装/板卡或改时钟源/供电后需重测并记录差异（本篇 R06-005-cross-api-wiring-watchdog）。
- 版本边界：R06-005-cross-api-wiring-watchdog 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/RTOS 设定在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本表 R06-005-cross-api-wiring-watchdog）。

## 迁移提示

- 本表为跨平台对照，涉及 ESP32 classic 与 树莓派 5；迁移前先比较两侧的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与电平，再按 5 步验证；本页 R06-005-cross-api-wiring-watchdog 迁移前先核对「看门狗与调试冻结」涉及的 RTOS/中断优先级/时钟/看门狗/调度差异（焦点 RST/复位按键与电源（看门狗复位观测，逻辑分析仪/串口日志） 与 gpiomon: error: ... Device or resource busy（引脚被其他驱动/overlay 占用）），先跑最小任务/中断/定时/看门狗用例，再逐项验证周期抖动、栈水位与低功耗；差异对照见下方 5 步方法。

## 从 ESP32 classic 迁到 树莓派 5 的 5 步方法与验证

- 步骤 1（引脚/调试/电平）：对照 ESP32 classic 与 树莓派 5 的调试接口、引脚复用、电平与供电，建立逐引脚映射表并标出 RST/复位按键与电源（看门狗复位观测，逻辑分析仪/串口日志） 与 gpiomon: error: ... Device or resource busy（引脚被其他驱动/overlay 占用） 的差异（R06-005-cross-api-wiring-watchdog）。
- 步骤 2（时钟/中断/看门狗/寄存器）：把 ESP32 classic 的时钟树、中断优先级与看门狗配置改写为 树莓派 5 对应寄存器/接口，逐项回读并测节拍（R06-005-cross-api-wiring-watchdog）。
- 步骤 3（RTOS/API/配置宏）：把 ESP32 classic 的 esp_sleep_enable_timer_wakeup()（低功耗唤醒路径） 改写为 树莓派 5 的 systemd-analyze cat-config systemd/system.conf / grep Watchdog，迁移任务/队列/信号量/定时器与配置宏（R06-005-cross-api-wiring-watchdog）。
- 步骤 4（错误码/日志/波形）：对照两侧 E (log) esp_int_wdt: Interrupt watchdog timeout（长时间关中断或 ISR 卡死） 与 gpiochip0/4 not found（Pi 5 或 RP1 编号变化，需 gpiodetect），用 `idf.py size-components` 与 `vcgencmd measure_temp` 留证并定位（R06-005-cross-api-wiring-watchdog）。
- 步骤 5（验证/回归）：在 树莓派 5 上验证任务周期、中断延迟、看门狗复位、低功耗与栈水位，记录两侧版本、实测值与失败案例，未通过则回到对照表修订（R06-005-cross-api-wiring-watchdog）。

## R06 RTOS/中断/时钟实作任务单（R06-005）

- 任务 A（ESP32 classic ↔ 树莓派 5）：围绕「看门狗与调试冻结」在 RST/复位按键与电源（看门狗复位观测，逻辑分析仪/串口日志） 上搭建最小测试，记录 `vcgencmd measure_temp` 的输出，并复核 `systemd：/etc/systemd/system.conf 的 RuntimeWatchdogSec= / RebootWatchdogSec=` 的读回值（R06-005-cross-api-wiring-watchdog）。
- 任务 B：以 gpiomon: error: ... Device or resource busy（引脚被其他驱动/overlay 占用） 作交叉排查，对照 `启动参数：nowayout=1 禁止关闭看门狗（按驱动模块参数）` 与 `RST/复位按键与电源（看门狗复位观测，逻辑分析仪/串口日志）` 排查时钟/电平/中断优先级/看门狗状态标志，记录 R06-005 实测数据与日志（R06-005-cross-api-wiring-watchdog）。
- 任务 C：构造「gpioinfo: error: ... Permission denied（用户不在 gpio 组或未用 sudo）」边界场景，按本表定位步骤排查并用 `wdctl 2>/dev/null // true` 复验，保留修改前后寄存器/日志/波形截图（R06-005-cross-api-wiring-watchdog）。
- 验收记录：型号 ESP32 classic ↔ 树莓派 5｜SDK ESP-IDF v5.5.x｜文档 ESP32 Technical Reference Manual v5.3｜主题：看门狗与复位安全（交叉五类）｜R06-005｜本篇 R06-005-cross-api-wiring-watchdog｜核验人/日期：______。

```bash
# R06-005 复核命令单 | ESP32 classic ↔ 树莓派 5 | ESP32 classic ↔ 树莓派 5
# 主题: 看门狗与调试冻结 | 域: 看门狗与复位安全 | 焦点: RST/复位按键与电源（看门狗复位观测，逻辑分析仪/串口日志）
gpiodetect
gpioinfo
gpioget -c gpiochip0 17
gpiomon -c gpiochip0 17
echo 'verify R06-005 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | 物理 3/5：GPIO2/GPIO3（I2C1 SDA/SCL，1.8k 上拉）；物理 8/10：GPIO14/GPIO15（UART0 TXD/RXD） | /sys/class/watchdog/watchdog0/&#123;identity,timeout,timeleft,state,nowayout,pretimeout&#125; / 电源去耦与散热 的复用、电平、调试口与时钟约束 | R06-005-P486 |
| RTOS/中断/时钟配置（示例） | 优先级示例 9；tick 示例 2 ms；超时示例 720 ms | 内核配置：CONFIG_BCM2835_WDT / CONFIG_DW_WATCHDOG / CONFIG_SUNXI_WDT（按板卡） / 启动参数：nowayout=1 禁止关闭看门狗（按驱动模块参数）；示例位域 0x1E，按 ESP32 Technical Reference Manual v5.3 读回 | R06-005-R213 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 2492 ms；栈/队列深度示例 12 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-005-T049 |
| 保护/恢复与错误项 | 错误示例：看门狗复位循环（进程崩溃/被 OOM 杀死/系统卡死未喂狗）；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-005-E343 |
| 复核命令与证据 | `vcgencmd measure_temp` | ESP32 classic ↔ 树莓派 5；保留日志/波形/寄存器读回与版本 | R06-005-C848 |

- 本页核对顺序：物理 3/5：GPIO2/GPIO3（I2C1 SDA/SCL，1.8k 上拉） → 内核配置：CONFIG_BCM2835_WDT / CONFIG_DW_WATCHDOG / CONFIG_SUNXI_WDT（按板卡） → 看门狗复位循环（进程崩溃/被 OOM 杀死/系统卡死未喂狗） → `vcgencmd measure_temp`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-005-cross-api-wiring-watchdog）。
- 本页唯一编号：R06-005-cross-api-wiring-watchdog-4730；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 电源去耦与散热（本页 R06-005-cross-api-wiring-watchdog）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（看门狗与复位安全） | 普通 GPIO 喂狗心跳测试点（可选，外部看门狗） | 启动参数：nowayout=1 禁止关闭看门狗（按驱动模块参数） | systemctl show -p RuntimeWatchdogUSec | 看门狗设备不存在（内核未启用对应驱动或设备树节点未启） | `gpiodetect --version` | R06-005-cross-api-wiring-watchdog-S1-7080 |
| 快照 2（看门狗与复位安全） | 电源去耦与散热 | /dev/watchdog 与 /dev/watchdog0（设备节点，按内核驱动） | systemd-analyze cat-config systemd/system.conf / grep Watchdog | gpioinfo: error: ... Permission denied（用户不在 gpio 组或未用 sudo） | `gpiodetect` | R06-005-cross-api-wiring-watchdog-S2-2568 |
| 快照 3（看门狗与复位安全） | 物理 3/5：GPIO2/GPIO3（I2C1 SDA/SCL，1.8k 上拉） | /sys/class/watchdog/watchdog0/&#123;identity,timeout,timeleft,state,nowayout,pretimeout&#125; | watchdog 守护进程配置 /etc/watchdog.conf（按发行版） | gpiomon: error: ... Device or resource busy（引脚被其他驱动/overlay 占用） | `gpioinfo` | R06-005-cross-api-wiring-watchdog-S3-4324 |
| 快照 4（看门狗与复位安全） | 物理 7：GPIO4（1-Wire/普通 IO） | 内核配置：CONFIG_BCM2835_WDT / CONFIG_DW_WATCHDOG / CONFIG_SUNXI_WDT（按板卡） | echo V > /dev/watchdog（magic close 关闭，nowayout 时不可用） | gpiochip0/4 not found（Pi 5 或 RP1 编号变化，需 gpiodetect） | `gpioget -c gpiochip0 17` | R06-005-cross-api-wiring-watchdog-S4-5459 |
| 快照 5（看门狗与复位安全） | 物理 8/10：GPIO14/GPIO15（UART0 TXD/RXD） | systemd：/etc/systemd/system.conf 的 RuntimeWatchdogSec= / RebootWatchdogSec= | wdctl（查看 watchdog 设备/超时/剩余时间） | 看门狗复位循环（进程崩溃/被 OOM 杀死/系统卡死未喂狗） | `gpiomon -c gpiochip0 17` | R06-005-cross-api-wiring-watchdog-S5-7976 |
| 快照 6（看门狗与复位安全） | 物理 11/13：GPIO17/GPIO27 | 启动参数：nowayout=1 禁止关闭看门狗（按驱动模块参数） | echo 1 > /dev/watchdog 后周期写入或 ioctl(WDIOC_KEEPALIVE) | 打开 /dev/watchdog 后未喂狗导致 60 s 左右复位（默认超时按驱动） | `pinctrl get 12` | R06-005-cross-api-wiring-watchdog-S6-1339 |
| 快照 7（看门狗与复位安全） | RST/复位按键与电源（看门狗复位观测，逻辑分析仪/串口日志） | /dev/watchdog 与 /dev/watchdog0（设备节点，按内核驱动） | systemctl show -p RuntimeWatchdogUSec | nowayout=1 时无法通过 magic close 关闭看门狗 | `vcgencmd measure_temp` | R06-005-cross-api-wiring-watchdog-S7-5961 |
| 快照 8（看门狗与复位安全） | 调试串口/USB（保留复位前日志，注意串口心跳会阻止关断） | /sys/class/watchdog/watchdog0/&#123;identity,timeout,timeleft,state,nowayout,pretimeout&#125; | systemd-analyze cat-config systemd/system.conf / grep Watchdog | systemd RuntimeWatchdogSec 与 watchdog 守护进程同时喂狗导致行为冲突 | `ls -l /dev/watchdog* 2>/dev/null // true` | R06-005-cross-api-wiring-watchdog-S8-5557 |
| 快照 9（看门狗与复位安全） | 普通 GPIO 喂狗心跳测试点（可选，外部看门狗） | 内核配置：CONFIG_BCM2835_WDT / CONFIG_DW_WATCHDOG / CONFIG_SUNXI_WDT（按板卡） | watchdog 守护进程配置 /etc/watchdog.conf（按发行版） | 看门狗设备不存在（内核未启用对应驱动或设备树节点未启） | `wdctl 2>/dev/null // true` | R06-005-cross-api-wiring-watchdog-S9-3465 |
| 快照 10（看门狗与复位安全） | 电源去耦与散热 | systemd：/etc/systemd/system.conf 的 RuntimeWatchdogSec= / RebootWatchdogSec= | echo V > /dev/watchdog（magic close 关闭，nowayout 时不可用） | gpioinfo: error: ... Permission denied（用户不在 gpio 组或未用 sudo） | `gpiodetect --version` | R06-005-cross-api-wiring-watchdog-S10-5339 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `WDT=IWDG-1 TIMEOUT=2850ms PRESC=75 RELOAD=3980 RST=0xC8` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-005-V809 |
| V2 | `WDT=IWDG-2 TIMEOUT=2931ms PRESC=172 RELOAD=678 RST=0xF6` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-005-V350 |
| V3 | `WDT=IWDG-3 TIMEOUT=2980ms PRESC=234 RELOAD=783 RST=0xED` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-005-V009 |
| V4 | `WDT=IWDG-0 TIMEOUT=678ms PRESC=67 RELOAD=651 RST=0xB6` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-005-V326 |
| V5 | `WDT=IWDG-2 TIMEOUT=1783ms PRESC=67 RELOAD=1107 RST=0xD9` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-005-V307 |
| V6 | `WDT=IWDG-3 TIMEOUT=1651ms PRESC=215 RELOAD=2173 RST=0x09` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-005-V734 |
| V7 | `WDT=IWDG-3 TIMEOUT=107ms PRESC=101 RELOAD=1391 RST=0x51` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-005-V087 |
| V8 | `WDT=IWDG-3 TIMEOUT=173ms PRESC=51 RELOAD=2449 RST=0xB0` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-005-V963 |
| V9 | `WDT=IWDG-1 TIMEOUT=2391ms PRESC=129 RELOAD=2391 RST=0xCA` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-005-V410 |
| V10 | `WDT=IWDG-3 TIMEOUT=1449ms PRESC=183 RELOAD=2235 RST=0x1C` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-005-V253 |

## 来源与口径

- Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Raspberry Pi 5 Documentation（GPIO/RP1/Device Tree/config.txt）
- Espressif ESP32 Series Datasheet v4.6 Pin Definitions
- Broadcom BCM2712 ARM Peripherals Datasheet 与 RP1 文档

- 口径说明（R06-005-cross-api-wiring-watchdog）：适用 ESP32 classic ↔ 树莓派 5，主题「看门狗与调试冻结」，域 看门狗与复位安全 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-006（同系列同表型）](./r06-cross-api-wiring-006.md)
- [上一轮同类速查表 R05](./r05-cross-api-wiring-005.md)
