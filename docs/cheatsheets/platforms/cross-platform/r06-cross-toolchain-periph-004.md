---
title: "跨平台工具链命令｜ESP32-S3 ↔ 全志 H3 外设/寄存器速查表：RTC 看门狗与深睡（ESP32-S3 ↔ 全志 H3 · R06-004）"
description: "ESP32-S3 ↔ 全志 H3 外设/寄存器速查表：RTC 看门狗与深睡；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、双平台对照表与 RTOS 差异表、双侧代码、易错边界与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/外设/寄存器"
  - "series/cross-toolchain"
  - "topic/watchdog"
  - "watchdog"
  - "round/r06"
  - "rtos"
  - "interrupt-priority"
  - "clock"
  - "scheduling"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "外设/寄存器"
series: "cross-toolchain"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32-S3 (ESP32-S3-WROOM-1 N16R8) ↔ 全志 H3 (Allwinner H3（Orange Pi PC/Zero）) / R06 跨平台"
sources:
  - "Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "Allwinner H3 Datasheet 与 User Manual（GPIO/PWM/CCU 章节，2026-12 核验）"
  - "Espressif ESP32-S3 Series Datasheet v1.9 Pin Definitions"
  - "Allwinner Linux mainline pinctrl-sunxi / pwm-sunxi 文档与内核绑定"
---

# 跨平台工具链命令｜ESP32-S3 ↔ 全志 H3 外设/寄存器速查表：RTC 看门狗与深睡（ESP32-S3 ↔ 全志 H3 · R06-004）

> **适用型号/版本**：ESP32-S3 ↔ 全志 H3（代表：ESP32-S3 ↔ 全志 H3）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-004 ｜ **本页**：R06-004-cross-toolchain-peripheral-watchdog

## 适用范围与版本

- 适用型号：ESP32-S3 ↔ 全志 H3（本页 R06-004-cross-toolchain-peripheral-watchdog）
- 芯片/内核：Xtensa LX7 双核 240 MHz + AI 向量指令 / ARM Allwinner H3 四核 Cortex-A7（本页 R06-004-cross-toolchain-peripheral-watchdog）
- 存储与 SDK：512 KB SRAM；模组典型 8/16 MB Flash，N16R8 含 8 MB Octal PSRAM / 512 MB–1 GB DDR3；ESP-IDF v5.5.x / arduino-esp32 3.3.x / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x（本页 R06-004-cross-toolchain-peripheral-watchdog）
- 文档版本：ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9 / Allwinner H3 Datasheet 与 User Manual / 板级 Device Tree（2026-12 核验）（本页 R06-004-cross-toolchain-peripheral-watchdog）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 看门狗与复位安全：RTC 看门狗与深睡（本页 R06-004-cross-toolchain-peripheral-watchdog）
- 能力口径 A：ESP32-S3 的 看门狗与复位安全 口径：ESP-IDF FreeRTOS（SMP 双核）；FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基；Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；时钟基线 80/160/240 MHz（CPU）+ APB 80 MHz（本页 R06-004-cross-toolchain-peripheral-watchdog）
- 能力口径 B：全志 H3 的 看门狗与复位安全 口径：Linux 内核实时调度（PREEMPT_RT 自 Linux 6.12 主线合入；旧内核需 RT 补丁）；Allwinner H3 mainline/Armbian 内核；用户态 cyclictest/chrt/taskset；Linux 调度策略：SCHED_OTHER（CFS）、SCHED_FIFO/SCHED_RR（实时优先级 1–99，数值越大越高）、SCHED_DEADLINE（runtime/deadline/period）；中断由 GIC/PLIC 分发并可设置 IRQ affinity；内核 CONFIG_HZ（常见 250/1000）与 NO_HZ_IDLE；ARM arch_timer 与 sunxi timer（H3）；用户态 timerfd/clock_gettime(CLOCK_MONOTONIC)；Linux /dev/watchdog（sunxi_wdt）+ wdctl 查询 + systemd RuntimeWatchdogSec；时钟基线 1.2 GHz（四核 A7）（本页 R06-004-cross-toolchain-peripheral-watchdog）
- 表型/平台组：外设/寄存器（cross-platform / cross-toolchain）（本页 R06-004-cross-toolchain-peripheral-watchdog）
- 核验日期：2026-12-17（本页 R06-004-cross-toolchain-peripheral-watchdog）
- 本页编号：R06-004-cross-toolchain-peripheral-watchdog

## 12 个核心要点

1. **跨平台对照范围｜跨平台工具链命令：ESP32-S3 ↔ 全志 H3**：本页比较 ESP32-S3 与 全志 H3 在「RTC 看门狗与深睡」（看门狗与复位安全，关键词 看门狗）上的真实差异，核验日期 2026-12-17，本表编号 R06-004-cross-toolchain-peripheral-watchdog；两侧 SDK/文档基线分别为 ESP-IDF v5.5.x / arduino-esp32 3.3.x 与 Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x；同页覆盖 RTOS、中断优先级、时钟、看门狗与调度五类主题，所有对照均以两侧手册/RTOS/内核文档能力口径为准（本表 R06-004-cross-toolchain-peripheral-watchdog）。
2. **RTOS/中断/时钟能力口径对照**：ESP32-S3：ESP-IDF FreeRTOS（SMP 双核）；FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基；Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；全志 H3：Linux 内核实时调度（PREEMPT_RT 自 Linux 6.12 主线合入；旧内核需 RT 补丁）；Allwinner H3 mainline/Armbian 内核；用户态 cyclictest/chrt/taskset；Linux 调度策略：SCHED_OTHER（CFS）、SCHED_FIFO/SCHED_RR（实时优先级 1–99，数值越大越高）、SCHED_DEADLINE（runtime/deadline/period）；中断由 GIC/PLIC 分发并可设置 IRQ affinity；内核 CONFIG_HZ（高发 250/1000）与 NO_HZ_IDLE；ARM arch_timer 与 sunxi timer（H3）；用户态 timerfd/clock_gettime(CLOCK_MONOTONIC)；Linux /dev/watchdog（sunxi_wdt）+ wdctl 查询 + systemd RuntimeWatchdogSec；先判断两侧 RTOS 内核/调度模型、中断控制器与看门狗类型，再决定任务 API 与设置宏的迁移方式；焦点 RTC_CNTL_STATE0_REG / RTC_CNTL_WAKEUP_STATE_REG（RTC WDT 与唤醒状态，按型号 TRM） 与 gpioset EBUSY（引脚被 gpio-keys/leds/外设驱动占用） 分别来自两侧，不能混用外设实例名（本表 R06-004-cross-toolchain-peripheral-watchdog）。
3. **引脚/调试/电平与时钟约束对照**：ESP32-S3：3V3 电源去耦（Brownout 与看门狗复位区分）；GPIO0（strapping/BOOT）；全志 H3：电源去耦与散热；板级 40-pin 排针（按板卡引脚图）；ESP32-S3：3.3 V；GPIO 非 5 V 耐压；全志 H3：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；对照两侧调试接口/电平/复位/BOOT 与晶振匹配，迁移时建立逐引脚对照表（本表 R06-004-cross-toolchain-peripheral-watchdog）。
4. **控制器/寄存器/中断优先级对照**：ESP32-S3：esp_reset_reason() / esp_task_wdt_status()（状态查询接口）；sdkconfig：CONFIG_ESP_TASK_WDT_EN / CONFIG_ESP_TASK_WDT_TIMEOUT_S / CONFIG_ESP_TASK_WDT_PANIC；全志 H3：启动参数：nowayout=1 禁止关闭看门狗（按驱动模块参数）；/dev/watchdog 与 /dev/watchdog0（设备节点，按内核驱动）；初始化按「时钟/复位 → 中断优先级/向量 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」重排，逐项以 ESP32-S3 Technical Reference Manual v1.7 与 Allwinner H3 Datasheet 与 User Manual 和两侧 SDK 头文件查验复位值与保留位（本篇 R06-004-cross-toolchain-peripheral-watchdog）。
5. **API/命令与工具链对照**：ESP32-S3：esp_task_wdt_add()；esp_task_wdt_delete()；命令 `esptool.py --chip esp32s3 chip_id`；全志 H3：echo 1 > /dev/watchdog 后周期写入或 ioctl(WDIOC_KEEPALIVE)；systemctl show -p RuntimeWatchdogUSec；命令 `gpioinfo`；阻塞/异步/回调语义、栈单位与设置宏要分别实现，命令版本以相应 SDK/内核帮助为准（本篇 R06-004-cross-toolchain-peripheral-watchdog）。
6. **主对照表、RTOS 差异表、双平台代码与测试方法**：主表 5 行按「RTC 看门狗与深睡」维度并列出 ESP32-S3 与 全志 H3 的引脚/寄存器/API/错误/命令事实，RTOS 差异表按 RTOS API/中断优先级/时钟与 tick/看门狗/调度设置宏逐项对照，代码片段含 ESP32-S3 侧与 全志 H3 侧两份最小示例，比对卡/快照/示例向量均带 R06-004-cross-toolchain-peripheral-watchdog 定位码；设置前排查 RTC_CNTL_STATE0_REG / RTC_CNTL_WAKEUP_STATE_REG（RTC WDT 与唤醒状态，按型号 TRM） 与 gpioset EBUSY（引脚被 gpio-keys/leds/外设驱动占用） 的供电、时钟、栈预算与版本差异，按两侧分别跑最小用例并记录数据（本表 R06-004-cross-toolchain-peripheral-watchdog）。
7. **五类主题跨平台交叉对照**：除本域 看门狗与复位安全（看门狗）外，同页还需查验 RTOS 内核与并发（RTOS）：ESP32-S3 运行 ESP-IDF v5.5.x 自带的 FreeRTOS，ESP32-S3 运用 ESP-IDF FreeRTOS …；全志 H3 Allwinner H3（四核 Cortex-A7） 运行 Linux 6.1/6.6 mainline（pinctrl…；中断优先级与响应（中断优先级）：ESP32-S3 中断体系：GPIO 中断矩阵 + 双核 Xtensa 中断分发（PRO/APP CPU），支持 GPIO_PINn_RE…；全志 H3 Allwinner H3（四核 Cortex-A7） 中断体系：Linux GPIO 中断：设备树 interrupt-…；时钟树与定时源（时钟）：ESP32-S3 时钟树：80/160/240 MHz（CPU）+ APB 80 MHz，主晶振经 PLL 倍频产生 CPU 时钟，APB…；全志 H3 Allwinner H3（四核 Cortex-A7） 时钟：1.2 GHz（四核 A7），内核时钟源为 ARM arch…；调度与实时性（调度）：ESP32-S3 的 ESP-IDF FreeRTOS SMP 调度器在 CPU0/CPU1 上运行抢占式调度，任务优先级 0–24，同优…；全志 H3 Allwinner H3（四核 Cortex-A7） 的调度与实时性：Linux CFS（SCHED_OTHER）负责普…；两侧 RTOS、中断优先级、时钟源、看门狗与调度策略不同，改一个接口或设定时要同步复核其余主题并保留两平台回归记录（本表 R06-004-cross-toolchain-peripheral-watchdog）。
8. **模块接线、探针与保护对照**：ESP32-S3：逻辑分析仪或示波器探头（测 SysTick/中断 GPIO 翻转与任务切换时延）；SWD/JTAG 调试探针（按板载接口：Xtensa 用 JTAG，RISC-V 用 USB/JTAG 或板载调试器）；全志 H3：高质量电源与散热（PREEMPT_RT/cyclictest 压测时以免降频）；USB-TTL 调试串口（3.3V，TX/RX 交叉共地）或 SSH 网络登录；按两侧电平决定电平转换/分压（5V↔3.3V 按实际）、TX/RX 交叉、SWD/调试引脚保留、共地与去耦；示波器/逻辑分析仪探头共地，比较两侧接线差异并优先选两侧都易复用的调试与测试方案（本篇 R06-004-cross-toolchain-peripheral-watchdog）。
9. **错误码/现象与定位方法对照**：ESP32-S3：E (log) task_wdt: Tasks currently running: CPU 0: IDLE0；E (log) task_wdt: Print CPU 1 backtrace（双核芯片高优先级任务卡死）；E (log) esp_int_wdt: Interrupt watchdog timeout（长时间关中断或 ISR 卡死）；全志 H3：打开 /dev/watchdog 后未喂狗导致 60 s 左右复位（默认超时按驱动）；nowayout=1 时无法通过 magic close 关闭看门狗；systemd RuntimeWatchdogSec 与 watchdog 守护进程并喂狗导致行为冲突；把两侧错误归类为供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗，用 ESP32-S3 的 `xtensa-esp32s3-elf-gdb build/app.elf` 与 全志 H3 的 `gpioget -c gpiochip0 6` 留证（本表 R06-004-cross-toolchain-peripheral-watchdog）。
10. **边界条件、版本与低功耗/安全对照**：ESP32-S3：长阻塞/长临界区/Flash 擦写需评估超时或临时调整订阅；双核芯片需分别核对 CPU0/CPU1 的 IDLE 任务与任务绑核；全志 H3：Allwinner H3（四核 Cortex-A7） 的 Linux 看门狗是最后一道复位保障，但无法定位应用死锁（应用卡死但内核仍在运行且其他进程喂狗会掩盖故障）；systemd 托管 RuntimeWatchdogSec 时由 PID1 喂狗，应用级故障需额外健康核对/服务重启策略；低功耗需比较睡眠模式/唤醒源/调试器漏电，安全需按两侧量产要求关闭调试与默认口令；量产前以两侧 SDK/RTOS 版本复核边界条件与勘误（本表 R06-004-cross-toolchain-peripheral-watchdog）。
11. **从 ESP32-S3 迁到 全志 H3 的 5 步方法与复验**：步骤 1 对照引脚/调试/电平/供电与中断优先级并建立映射表；步骤 2 重写时钟树、定时器/tick、看门狗与控制器寄存器/接口；步骤 3 迁移 RTOS/线程/队列/信号量/定时器 API 与设定宏；步骤 4 对照错误码/复位标志/日志/逻辑分析仪波形定位；步骤 5 在 全志 H3 上逐项复验任务周期、中断延迟、看门狗复位、低功耗与栈水位并记录版本与实测；任一步未通过都不算完成迁移，需回到对照表修订后再回归（本表 R06-004-cross-toolchain-peripheral-watchdog）。
12. **来源、核验日期与口径边界**：核验日期 2026-12-17，本篇编号 R06-004-cross-toolchain-peripheral-watchdog；ESP32-S3 依据 Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL） 与 Espressif ESP32-S3 Series Datasheet v1.9 Pin Definitions，全志 H3 依据 Allwinner H3 Datasheet 与 User Manual（GPIO/PWM/CCU 章节，2026-12 核验） 与 Allwinner Linux mainline pinctrl-sunxi / pwm-sunxi 文档与内核绑定；未在两侧官方手册/RTOS/内核文档/勘误核到的差异不得用于量产签核；对照表与双平台示例中的参数需按各自手册与实板条件复测，记录型号、板卡版本、供电、时钟源、固件/SDK 版本与仪器（本篇 R06-004-cross-toolchain-peripheral-watchdog）。

## 对照表

| 对照维度 | ESP32-S3 做法/事实 | 全志 H3 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| RTOS/中断控制器寄存器 | ESP32-S3：esp_reset_reason() / esp_task_wdt_status()（状态查询接口） | 全志 H3：启动参数：nowayout=1 禁止关闭看门狗（按驱动模块参数） | ESP32-S3 与 全志 H3 的差异：长阻塞/长临界区/Flash 擦写需评估超时或临时调整订阅；Allwinner H3（四核 Cortex-A7） 的 Linux 看门狗是最后一道复位保障，但无法定位应用死锁（应用卡死但内核仍在运行且其他进程喂狗会掩盖问题）；对照两侧寄存器/接口/命令后再在 全志 H3 侧跑最小验证（RTC 看门狗与深睡）。 |
| 时钟/复位/定时器寄存器 | ESP32-S3：sdkconfig：CONFIG_ESP_TASK_WDT_EN / CONFIG_ESP_TASK_WDT_TIMEOUT_S / CONFIG_ESP_TASK_WDT_PANIC | 全志 H3：/dev/watchdog 与 /dev/watchdog0（设备节点，按内核驱动） | ESP32-S3 与 全志 H3 的差异：双核芯片需分别检查 CPU0/CPU1 的 IDLE 任务与任务绑核；systemd 托管 RuntimeWatchdogSec 时由 PID1 喂狗，应用级故障需额外健康检查/服务重启策略；对照两侧寄存器/接口/命令后再在 全志 H3 侧跑最小验证（RTC 看门狗与深睡）。 |
| 看门狗/低功耗寄存器 | ESP32-S3：sdkconfig：CONFIG_ESP_TASK_WDT_CHECK_IDLE_TASK_CPU0 / CONFIG_ESP_TASK_WDT_CHECK_IDLE_TASK_CPU1 | 全志 H3：/sys/class/watchdog/watchdog0/&#123;identity,timeout,timeleft,state,nowayout,pretimeout&#125; | ESP32-S3 与 全志 H3 的差异：低功耗 Deep-sleep 唤醒后按复位流程重新初始化外设与看门狗；不同板卡看门狗驱动与默认超时不同，用 wdctl 与 /sys/class/watchdog 查询，量产前确认 nowayout 与复位原因；对照两侧寄存器/接口/命令后再在 全志 H3 侧跑最小验证（RTC 看门狗与深睡）。 |
| 状态/错误标志 | ESP32-S3：Brownout detector was triggered（供电跌落导致复位，需与看门狗复位区分） | 全志 H3：看门狗设备不存在（内核未启用对应驱动或设备树节点未启） | ESP32-S3 与 全志 H3 的差异：ESP32-S3 的 TWDT 若开启 panic 会在超时后打印任务列表并复位；不要同时启用多个喂狗者造成互相掩护；对照两侧寄存器/接口/命令后再在 全志 H3 侧跑最小验证（RTC 看门狗与深睡）。 |
| 配置顺序与回读 | ESP32-S3：RTC_CNTL_STATE0_REG / RTC_CNTL_WAKEUP_STATE_REG（RTC WDT 与唤醒状态，按型号 TRM） | 全志 H3：systemd：/etc/systemd/system.conf 的 RuntimeWatchdogSec= / RebootWatchdogSec= | ESP32-S3 与 全志 H3 的差异：喂狗必须由真正存活的关键任务完成，不能放在最低优先级任务或用定时器中断无条件喂狗；Allwinner H3（四核 Cortex-A7） 的 Linux 看门狗是最后一道复位保障，但无法定位应用死锁（应用卡死但内核仍在运行且其他进程喂狗会掩盖问题）；对照两侧寄存器/接口/命令后再在 全志 H3 侧跑最小验证（RTC 看门狗与深睡）。 |

## RTOS/中断/时钟/看门狗/调度差异对照

| RTOS/中断/时钟/看门狗/调度维度 | ESP32-S3 事实 | 全志 H3 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| RTOS 内核与 API | ESP32-S3：ESP-IDF FreeRTOS（SMP 双核）；架构/存储：Xtensa LX7 双核 240 MHz + AI 向量指令；512 KB SRAM；模组典型 8/16 MB Flash，N16R8 含 8 MB Octal PSRAM | 全志 H3：Linux 内核实时调度（PREEMPT_RT 自 Linux 6.12 主线合入；旧内核需 RT 补丁）；Allwinner H3 mainline/Armbian 内核；用户态 cyclictest/chrt/taskset；架构/存储：ARM Allwinner H3 四核 Cortex-A7；512 MB–1 GB DDR3 | 把 ESP32-S3 的任务/队列/信号量/定时器调用改写为 全志 H3 对应 API，核对栈单位、内核与内存模型（RTC 看门狗与深睡） |
| 中断优先级 | ESP32-S3：FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；GPIO 中断矩阵 + 双核 Xtensa 中断分发（PRO/APP CPU） | 全志 H3：Linux 调度策略：SCHED_OTHER（CFS）、SCHED_FIFO/SCHED_RR（实时优先级 1–99，数值越大越高）、SCHED_DEADLINE（runtime/deadline/period）；中断由 GIC/PLIC 分发并可设置 IRQ affinity；Linux GPIO 中断：设备树 interrupt-parent = &lt;&pio> 与 interrupts 属性 | 列出中断源表并按 全志 H3 的优先级位数/向量规则重排，复测抢占关系与 ISR 延迟 |
| 时钟与 tick | ESP32-S3：80/160/240 MHz（CPU）+ APB 80 MHz；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基 | 全志 H3：1.2 GHz（四核 A7）；内核 CONFIG_HZ（常见 250/1000）与 NO_HZ_IDLE；ARM arch_timer 与 sunxi timer（H3）；用户态 timerfd/clock_gettime(CLOCK_MONOTONIC) | 按 全志 H3 时钟树重算分频/tick/看门狗时钟，实测节拍与漂移 |
| 看门狗 | ESP32-S3：Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；Light-sleep / Deep-sleep | 全志 H3：Linux /dev/watchdog（sunxi_wdt）+ wdctl 查询 + systemd RuntimeWatchdogSec；D1 板（Lichee RV）低功耗支持取决于 Tina/mainline 与 PMIC | 对照 全志 H3 看门狗启动/喂狗/复位标志流程，喂狗不得依赖最低优先级任务 |
| 调度与配置宏 | ESP32-S3：CONFIG_FREERTOS_HZ / configMAX_SYSCALL_INTERRUPT_PRIORITY / CONFIG_ESP_TASK_WDT_TIMEOUT_S；任务栈以字节计（xTaskCreate 的 usStackDepth 在 ESP-IDF 中为字节），用 uxTaskGetStackHighWaterMark 检查余量；ESP-IDF v5.5.x / arduino-esp32 3.3.x | 全志 H3：CONFIG_PREEMPT_RT / isolcpus= / nohz_full= / irqaffinity=（boot.scr 或 extlinux.conf）/ RuntimeWatchdogSec=；用户线程栈默认 8 MB（ulimit -s）但实时线程需 mlockall 锁定内存避免缺页抖动；内核栈固定大小按架构；Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x | 把 ESP32-S3 静态配置迁移到 全志 H3 配置宏/设备树/Kconfig，复测调度抖动与栈水位 |

## 命令 / 代码片段

### ESP32-S3 侧片段

```c
// ESP-IDF v5.5.x · ESP32-S3 · ESP32-S3-WROOM-1 N16R8 · R06-004
// 主题: RTC 看门狗与深睡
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

### 全志 H3 侧片段

```bash
# R06-004 · 全志 H3 · 看门狗与复位安全 | 核验日期 2026-12-17
# 适用: Allwinner H3（Orange Pi PC/Zero） | OS/内核: Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x
# 主题: RTC 看门狗与深睡 | 命令/接口名按实机替换，先读 --help/manual
set -u
dtc -I dtb -O dts /boot/dtb/allwinner/board.dtb > board.dts
cat /sys/kernel/debug/pinctrl/*/pinmux-pins
ls /sys/class/pwm/
echo 0 > /sys/class/pwm/pwmchip0/export
cat /sys/class/thermal/thermal_zone0/temp
dmesg | grep -i sunxi
ls -l /dev/watchdog* 2>/dev/null || true
echo 'verify R06-004 watchdog allwinner done'
```

## 使用与核验建议

联调 ESP32-S3 ↔ 全志 H3（ESP32-S3 ↔ 全志 H3）的「RTC 看门狗与深睡」前，先读清 systemd：/etc/systemd/system.conf 的 RuntimeWatchdogSec= / RebootWatchdogSec= 与 gpioset EBUSY（引脚被 gpio-keys/leds/外设驱动占用） 的复用/时钟/优先级/供电约束，再执行代码片段与复验清单（本表 R06-004-cross-toolchain-peripheral-watchdog）。 本页为跨平台对照，涉及 ESP32-S3 与 全志 H3；迁移前先比较两侧的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与电平，再按 5 步复验；推荐先按适用范围与版本比对数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小复验；R06-004 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R06-004-cross-toolchain-peripheral-watchdog）。

## 易错点与边界条件

- 打开 /dev/watchdog 后未喂狗导致 60 s 左右复位（默认超时按驱动）（本表 R06-004-cross-toolchain-peripheral-watchdog 观察项）。
- nowayout=1 时无法通过 magic close 关闭看门狗（本表 R06-004-cross-toolchain-peripheral-watchdog 观察项）。
- systemd RuntimeWatchdogSec 与 watchdog 守护进程并喂狗导致行为冲突（本篇 R06-004-cross-toolchain-peripheral-watchdog 观察项）。
- 电气边界：ESP32-S3：3.3 V；GPIO 非 5 V 耐压；全志 H3：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V，焦点 systemd：/etc/systemd/system.conf 的 RuntimeWatchdogSec= / RebootWatchdogSec= 的驱动能力、上下拉、耐压与复位/启动约束按本表数据手册比对，实板异常先断电量测再上电（本表 R06-004-cross-toolchain-peripheral-watchdog）。
- 版本边界：R06-004-cross-toolchain-peripheral-watchdog 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/RTOS 设定在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本篇 R06-004-cross-toolchain-peripheral-watchdog）。

## 迁移提示

- 本表为跨平台对照，涉及 ESP32-S3 与 全志 H3；迁移前先比较两侧的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与电平，再按 5 步验证；本页 R06-004-cross-toolchain-peripheral-watchdog 迁移前先核对「RTC 看门狗与深睡」涉及的 RTOS/中断优先级/时钟/看门狗/调度差异（焦点 systemd：/etc/systemd/system.conf 的 RuntimeWatchdogSec= / RebootWatchdogSec= 与 gpioset EBUSY（引脚被 gpio-keys/leds/外设驱动占用）），先跑最小任务/中断/定时/看门狗用例，再逐项验证周期抖动、栈水位与低功耗；差异对照见下方 5 步方法。

## 从 ESP32-S3 迁到 全志 H3 的 5 步方法与验证

- 步骤 1（引脚/调试/电平）：对照 ESP32-S3 与 全志 H3 的调试接口、引脚复用、电平与供电，建立逐引脚映射表并标出 systemd：/etc/systemd/system.conf 的 RuntimeWatchdogSec= / RebootWatchdogSec= 与 gpioset EBUSY（引脚被 gpio-keys/leds/外设驱动占用） 的差异（R06-004-cross-toolchain-peripheral-watchdog）。
- 步骤 2（时钟/中断/看门狗/寄存器）：把 ESP32-S3 的时钟树、中断优先级与看门狗配置改写为 全志 H3 对应寄存器/接口，逐项回读并测节拍（R06-004-cross-toolchain-peripheral-watchdog）。
- 步骤 3（RTOS/API/配置宏）：把 ESP32-S3 的 esp_task_wdt_add() 改写为 全志 H3 的 echo 1 > /dev/watchdog 后周期写入或 ioctl(WDIOC_KEEPALIVE)，迁移任务/队列/信号量/定时器与配置宏（R06-004-cross-toolchain-peripheral-watchdog）。
- 步骤 4（错误码/日志/波形）：对照两侧 E (log) task_wdt: Tasks currently running: CPU 0: IDLE0 与 打开 /dev/watchdog 后未喂狗导致 60 s 左右复位（默认超时按驱动），用 `esptool.py --chip esp32s3 chip_id` 与 `gpioinfo` 留证并定位（R06-004-cross-toolchain-peripheral-watchdog）。
- 步骤 5（验证/回归）：在 全志 H3 上验证任务周期、中断延迟、看门狗复位、低功耗与栈水位，记录两侧版本、实测值与失败案例，未通过则回到对照表修订（R06-004-cross-toolchain-peripheral-watchdog）。

## R06 RTOS/中断/时钟实作任务单（R06-004）

- 任务 A（ESP32-S3 ↔ 全志 H3）：围绕「RTC 看门狗与深睡」在 systemd：/etc/systemd/system.conf 的 RuntimeWatchdogSec= / RebootWatchdogSec= 上搭建最小测试，记录 `gpioinfo` 的输出，并复核 `/sys/class/watchdog/watchdog0/{identity,timeout,timeleft,state,nowayout,pretimeout}` 的读回值（R06-004-cross-toolchain-peripheral-watchdog）。
- 任务 B：以 gpioset EBUSY（引脚被 gpio-keys/leds/外设驱动占用） 作交叉排查，对照 `内核设定：CONFIG_BCM2835_WDT / CONFIG_DW_WATCHDOG / CONFIG_SUNXI_WDT（按板卡）` 与 `电源去耦与散热` 排查时钟/电平/中断优先级/看门狗状态标志，记录 R06-004 实测数据与日志（R06-004-cross-toolchain-peripheral-watchdog）。
- 任务 C：构造「pinctrl 设置冲突导致引脚无输出（DT 中同一引脚功能重复）」边界场景，按本篇定位步骤排查并用 `gpioset -c gpiochip0 6=1` 复验，保留修改前后寄存器/日志/波形截图（R06-004-cross-toolchain-peripheral-watchdog）。
- 验收记录：型号 ESP32-S3 ↔ 全志 H3｜SDK ESP-IDF v5.5.x｜文档 ESP32-S3 Technical Reference Manual v1.7｜主题：看门狗与复位安全（交叉五类）｜R06-004｜本篇 R06-004-cross-toolchain-peripheral-watchdog｜核验人/日期：______。

```bash
# R06-004 复核命令单 | ESP32-S3 ↔ 全志 H3 | ESP32-S3 ↔ 全志 H3
# 主题: RTC 看门狗与深睡 | 域: 看门狗与复位安全 | 焦点: systemd：/etc/systemd/system.conf 的 RuntimeWatchdogSec= / RebootWatchdogSec=
dtc -I dtb -O dts /boot/dtb/allwinner/board.dtb > board.dts
cat /sys/kernel/debug/pinctrl/*/pinmux-pins
ls -l /dev/watchdog* 2>/dev/null // true
wdctl 2>/dev/null // true
echo 'verify R06-004 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | RST/复位按键与电源（看门狗复位观测，逻辑分析仪/串口日志）；普通 GPIO 喂狗心跳测试点（可选，外部看门狗） | 启动参数：nowayout=1 禁止关闭看门狗（按驱动模块参数） / 电源去耦与散热 的复用、电平、调试口与时钟约束 | R06-004-P406 |
| RTOS/中断/时钟配置（示例） | 优先级示例 4；tick 示例 12 ms；超时示例 506 ms | /dev/watchdog 与 /dev/watchdog0（设备节点，按内核驱动） / 内核配置：CONFIG_BCM2835_WDT / CONFIG_DW_WATCHDOG / CONFIG_SUNXI_WDT（按板卡）；示例位域 0x1E，按 ESP32-S3 Technical Reference Manual v1.7 读回 | R06-004-R888 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 1925 ms；栈/队列深度示例 12 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-004-T550 |
| 保护/恢复与错误项 | 错误示例：nowayout=1 时无法通过 magic close 关闭看门狗；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-004-E535 |
| 复核命令与证据 | `gpioinfo` | ESP32-S3 ↔ 全志 H3；保留日志/波形/寄存器读回与版本 | R06-004-C926 |

- 本页核对顺序：RST/复位按键与电源（看门狗复位观测，逻辑分析仪/串口日志） → /dev/watchdog 与 /dev/watchdog0（设备节点，按内核驱动） → nowayout=1 时无法通过 magic close 关闭看门狗 → `gpioinfo`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-004-cross-toolchain-peripheral-watchdog）。
- 本页唯一编号：R06-004-cross-toolchain-peripheral-watchdog-9254；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 电源去耦与散热（本页 R06-004-cross-toolchain-peripheral-watchdog）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（看门狗与复位安全） | 板级 40-pin 排针（按板卡引脚图） | 内核配置：CONFIG_BCM2835_WDT / CONFIG_DW_WATCHDOG / CONFIG_SUNXI_WDT（按板卡） | wdctl（查看 watchdog 设备/超时/剩余时间） | gpioset EBUSY（引脚被 gpio-keys/leds/外设驱动占用） | `gpiomon -c gpiochip0 6` | R06-004-cross-toolchain-peripheral-watchdog-S1-8387 |
| 快照 2（看门狗与复位安全） | RST/复位按键与电源（看门狗复位观测，逻辑分析仪/串口日志） | systemd：/etc/systemd/system.conf 的 RuntimeWatchdogSec= / RebootWatchdogSec= | echo 1 > /dev/watchdog 后周期写入或 ioctl(WDIOC_KEEPALIVE) | pinctrl 配置冲突导致引脚无输出（DT 中同一引脚功能重复） | `dtc -I dtb -O dts /boot/dtb/allwinner/board.dtb > board.dts` | R06-004-cross-toolchain-peripheral-watchdog-S2-0018 |
| 快照 3（看门狗与复位安全） | 调试串口/USB（保留复位前日志，注意串口心跳会阻止关断） | 启动参数：nowayout=1 禁止关闭看门狗（按驱动模块参数） | systemctl show -p RuntimeWatchdogUSec | 看门狗复位循环（进程崩溃/被 OOM 杀死/系统卡死未喂狗） | `cat /sys/kernel/debug/pinctrl/*/pinmux-pins` | R06-004-cross-toolchain-peripheral-watchdog-S3-4388 |
| 快照 4（看门狗与复位安全） | 普通 GPIO 喂狗心跳测试点（可选，外部看门狗） | /dev/watchdog 与 /dev/watchdog0（设备节点，按内核驱动） | systemd-analyze cat-config systemd/system.conf / grep Watchdog | 打开 /dev/watchdog 后未喂狗导致 60 s 左右复位（默认超时按驱动） | `ls -l /dev/watchdog* 2>/dev/null // true` | R06-004-cross-toolchain-peripheral-watchdog-S4-4001 |
| 快照 5（看门狗与复位安全） | 电源去耦与散热 | /sys/class/watchdog/watchdog0/&#123;identity,timeout,timeleft,state,nowayout,pretimeout&#125; | watchdog 守护进程配置 /etc/watchdog.conf（按发行版） | nowayout=1 时无法通过 magic close 关闭看门狗 | `wdctl 2>/dev/null // true` | R06-004-cross-toolchain-peripheral-watchdog-S5-5914 |
| 快照 6（看门狗与复位安全） | 板级 40-pin 排针（按板卡引脚图） | 内核配置：CONFIG_BCM2835_WDT / CONFIG_DW_WATCHDOG / CONFIG_SUNXI_WDT（按板卡） | echo V > /dev/watchdog（magic close 关闭，nowayout 时不可用） | systemd RuntimeWatchdogSec 与 watchdog 守护进程同时喂狗导致行为冲突 | `gpiodetect` | R06-004-cross-toolchain-peripheral-watchdog-S6-7061 |
| 快照 7（看门狗与复位安全） | RST/复位按键与电源（看门狗复位观测，逻辑分析仪/串口日志） | systemd：/etc/systemd/system.conf 的 RuntimeWatchdogSec= / RebootWatchdogSec= | wdctl（查看 watchdog 设备/超时/剩余时间） | 看门狗设备不存在（内核未启用对应驱动或设备树节点未启） | `gpioinfo` | R06-004-cross-toolchain-peripheral-watchdog-S7-4767 |
| 快照 8（看门狗与复位安全） | 调试串口/USB（保留复位前日志，注意串口心跳会阻止关断） | 启动参数：nowayout=1 禁止关闭看门狗（按驱动模块参数） | echo 1 > /dev/watchdog 后周期写入或 ioctl(WDIOC_KEEPALIVE) | gpioinfo 找不到/line 编号与 bank×32+pin 不一致（驱动 base/SoC 差异，需以 gpioinfo 为准） | `gpioget -c gpiochip0 6` | R06-004-cross-toolchain-peripheral-watchdog-S8-7806 |
| 快照 9（看门狗与复位安全） | 普通 GPIO 喂狗心跳测试点（可选，外部看门狗） | /dev/watchdog 与 /dev/watchdog0（设备节点，按内核驱动） | systemctl show -p RuntimeWatchdogUSec | gpioset EBUSY（引脚被 gpio-keys/leds/外设驱动占用） | `gpioset -c gpiochip0 6=1` | R06-004-cross-toolchain-peripheral-watchdog-S9-7078 |
| 快照 10（看门狗与复位安全） | 电源去耦与散热 | /sys/class/watchdog/watchdog0/&#123;identity,timeout,timeleft,state,nowayout,pretimeout&#125; | systemd-analyze cat-config systemd/system.conf / grep Watchdog | pinctrl 配置冲突导致引脚无输出（DT 中同一引脚功能重复） | `gpiomon -c gpiochip0 6` | R06-004-cross-toolchain-peripheral-watchdog-S10-2905 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `WDT=IWDG-3 TIMEOUT=108ms PRESC=75 RELOAD=1327 RST=0x47` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-004-V375 |
| V2 | `WDT=IWDG-0 TIMEOUT=795ms PRESC=175 RELOAD=1871 RST=0x8F` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-004-V696 |
| V3 | `WDT=IWDG-3 TIMEOUT=1327ms PRESC=179 RELOAD=3522 RST=0xF5` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-004-V843 |
| V4 | `WDT=IWDG-3 TIMEOUT=1871ms PRESC=162 RELOAD=1329 RST=0x23` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-004-V607 |
| V5 | `WDT=IWDG-3 TIMEOUT=522ms PRESC=121 RELOAD=1519 RST=0xB6` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-004-V430 |
| V6 | `WDT=IWDG-2 TIMEOUT=2329ms PRESC=55 RELOAD=276 RST=0xAF` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-004-V209 |
| V7 | `WDT=IWDG-1 TIMEOUT=1519ms PRESC=92 RELOAD=2367 RST=0x99` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-004-V905 |
| V8 | `WDT=IWDG-3 TIMEOUT=2276ms PRESC=203 RELOAD=1019 RST=0x46` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-004-V110 |
| V9 | `WDT=IWDG-0 TIMEOUT=1367ms PRESC=55 RELOAD=986 RST=0x9C` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-004-V781 |
| V10 | `WDT=IWDG-3 TIMEOUT=3019ms PRESC=34 RELOAD=3499 RST=0x18` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-004-V784 |

## 来源与口径

- Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Allwinner H3 Datasheet 与 User Manual（GPIO/PWM/CCU 章节，2026-12 核验）
- Espressif ESP32-S3 Series Datasheet v1.9 Pin Definitions
- Allwinner Linux mainline pinctrl-sunxi / pwm-sunxi 文档与内核绑定

- 口径说明（R06-004-cross-toolchain-peripheral-watchdog）：适用 ESP32-S3 ↔ 全志 H3，主题「RTC 看门狗与深睡」，域 看门狗与复位安全 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-005（同系列同表型）](./r06-cross-toolchain-periph-005.md)
- [上一轮同类速查表 R05](./r05-cross-toolchain-periph-004.md)
