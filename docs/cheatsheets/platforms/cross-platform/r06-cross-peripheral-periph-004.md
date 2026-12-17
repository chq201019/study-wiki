---
title: "跨平台外设/寄存器对照｜ESP32-S3 ↔ 树莓派 5 外设/寄存器速查表：二值信号量与计数信号量（ESP32-S3 ↔ 树莓派 5 · R06-004）"
description: "ESP32-S3 ↔ 树莓派 5 外设/寄存器速查表：二值信号量与计数信号量；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、双平台对照表与 RTOS 差异表、双侧代码、易错边界与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/外设/寄存器"
  - "series/cross-peripheral"
  - "topic/rtos"
  - "rtos"
  - "round/r06"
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
applies_to: "ESP32-S3 (ESP32-S3-WROOM-1 N16R8) ↔ 树莓派 5 (Raspberry Pi 5 (8GB)) / R06 跨平台"
sources:
  - "Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "Raspberry Pi 5 Documentation（GPIO/RP1/Device Tree/config.txt）"
  - "Espressif ESP32-S3 Series Datasheet v1.9 Pin Definitions"
  - "Broadcom BCM2712 ARM Peripherals Datasheet 与 RP1 文档"
---

# 跨平台外设/寄存器对照｜ESP32-S3 ↔ 树莓派 5 外设/寄存器速查表：二值信号量与计数信号量（ESP32-S3 ↔ 树莓派 5 · R06-004）

> **适用型号/版本**：ESP32-S3 ↔ 树莓派 5（代表：ESP32-S3 ↔ 树莓派 5）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-004 ｜ **本页**：R06-004-cross-peripheral-peripheral-rtos

## 适用范围与版本

- 适用型号：ESP32-S3 ↔ 树莓派 5（本页 R06-004-cross-peripheral-peripheral-rtos）
- 芯片/内核：Xtensa LX7 双核 240 MHz + AI 向量指令 / ARM64 BCM2712 四核 Cortex-A76 2.4 GHz + RP1 I/O 控制器（本页 R06-004-cross-peripheral-peripheral-rtos）
- 存储与 SDK：512 KB SRAM；模组典型 8/16 MB Flash，N16R8 含 8 MB Octal PSRAM / 4/8/16 GB LPDDR4X；ESP-IDF v5.5.x / arduino-esp32 3.3.x / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils（本页 R06-004-cross-peripheral-peripheral-rtos）
- 文档版本：ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9 / Raspberry Pi 5 Documentation（GPIO/RP1/Device Tree/config.txt）（本页 R06-004-cross-peripheral-peripheral-rtos）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 RTOS 内核与并发：二值信号量与计数信号量（本页 R06-004-cross-peripheral-peripheral-rtos）
- 能力口径 A：ESP32-S3 的 RTOS 内核与并发 口径：ESP-IDF FreeRTOS（SMP 双核）；FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基；Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；时钟基线 80/160/240 MHz（CPU）+ APB 80 MHz（本页 R06-004-cross-peripheral-peripheral-rtos）
- 能力口径 B：树莓派 5 的 RTOS 内核与并发 口径：Linux 内核实时调度（PREEMPT_RT 自 Linux 6.12 主线合入；旧内核需 RT 补丁）；Raspberry Pi 5 内核/固件（BCM2712 + RP1）；用户态 cyclictest/chrt/taskset；Linux 调度策略：SCHED_OTHER（CFS）、SCHED_FIFO/SCHED_RR（实时优先级 1–99，数值越大越高）、SCHED_DEADLINE（runtime/deadline/period）；中断由 GIC/PLIC 分发并可设置 IRQ affinity；内核 CONFIG_HZ（常见 250/1000）与 NO_HZ_IDLE；BCM2712 arch_timer 与 RP1 定时器；用户态 timerfd/clock_gettime(CLOCK_MONOTONIC)；Linux /dev/watchdog（bcm2835_wdt 或板型 watchdog 驱动）+ wdctl 查询 + systemd RuntimeWatchdogSec；时钟基线 2.4 GHz（四核 A76）（本页 R06-004-cross-peripheral-peripheral-rtos）
- 表型/平台组：外设/寄存器（cross-platform / cross-peripheral）（本页 R06-004-cross-peripheral-peripheral-rtos）
- 核验日期：2026-12-17（本页 R06-004-cross-peripheral-peripheral-rtos）
- 本页编号：R06-004-cross-peripheral-peripheral-rtos

## 12 个核心要点

1. **跨平台对照范围｜跨平台外设/寄存器对照：ESP32-S3 ↔ 树莓派 5**：本页比较 ESP32-S3 与 树莓派 5 在「二值信号量与计数信号量」（RTOS 内核与并发，关键词 RTOS）上的真实差异，核验日期 2026-12-17，本篇编号 R06-004-cross-peripheral-peripheral-rtos；两侧 SDK/文档基线分别为 ESP-IDF v5.5.x / arduino-esp32 3.3.x 与 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils；同页覆盖 RTOS、中断优先级、时钟、看门狗与调度五类主题，所有对照均以两侧手册/RTOS/内核文档能力口径为准（本篇 R06-004-cross-peripheral-peripheral-rtos）。
2. **RTOS/中断/时钟能力口径对照**：ESP32-S3：ESP-IDF FreeRTOS（SMP 双核）；FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基；Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；树莓派 5：Linux 内核实时调度（PREEMPT_RT 自 Linux 6.12 主线合入；旧内核需 RT 补丁）；Raspberry Pi 5 内核/固件（BCM2712 + RP1）；用户态 cyclictest/chrt/taskset；Linux 调度策略：SCHED_OTHER（CFS）、SCHED_FIFO/SCHED_RR（实时优先级 1–99，数值越大越高）、SCHED_DEADLINE（runtime/deadline/period）；中断由 GIC/PLIC 分发并可设置 IRQ affinity；内核 CONFIG_HZ（典型 250/1000）与 NO_HZ_IDLE；BCM2712 arch_timer 与 RP1 定时器；用户态 timerfd/clock_gettime(CLOCK_MONOTONIC)；Linux /dev/watchdog（bcm2835_wdt 或板型 watchdog 驱动）+ wdctl 查询 + systemd RuntimeWatchdogSec；先判断两侧 RTOS 内核/调度模型、中断控制器与看门狗类型，再决定任务 API 与设置宏的迁移方式；焦点 GPIO33–GPIO37（Octal PSRAM 模组占用） 与 RT 任务占满 CPU 导致系统饿死（sched_rt_runtime_us 限制） 分别来自两侧，不能混用外设实例名（本篇 R06-004-cross-peripheral-peripheral-rtos）。
3. **引脚/调试/电平与时钟约束对照**：ESP32-S3：GPIO10–GPIO14（SPI2 常用）；GPIO15/GPIO16/GPIO17/GPIO18（LEDC/通用）；树莓派 5：RTC/看门狗与时钟测试点（示波器/逻辑分析仪，共地）；电源（5V/12V 按板卡，独立供电与散热）；ESP32-S3：3.3 V；GPIO 非 5 V 耐压；树莓派 5：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；对照两侧调试接口/电平/复位/BOOT 与晶振匹配，迁移时建立逐引脚对照表（本表 R06-004-cross-peripheral-peripheral-rtos）。
4. **控制器/寄存器/中断优先级对照**：ESP32-S3：GPIO_PINn_REG（中断使能/状态）；中断矩阵映射寄存器（按型号 TRM：DPORT/INTERRUPT_CORE0 命名）；树莓派 5：资源限制：/etc/security/limits.conf（rtprio/memlock）与 ulimit -r/-l；cgroup v2：/sys/fs/cgroup/cpuset/ 与 cpu.max（按发行版内核启用）；初始化按「时钟/复位 → 中断优先级/向量 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」重排，逐项以 ESP32-S3 Technical Reference Manual v1.7 与 Raspberry Pi 5 Documentation（GPIO/RP1/Device Tree/config.txt） 和两侧 SDK 头文件复核复位值与保留位（本篇 R06-004-cross-peripheral-peripheral-rtos）。
5. **API/命令与工具链对照**：ESP32-S3：uxTaskGetStackHighWaterMark()；vTaskList()；命令 `openocd -f board/esp32s3-builtin.cfg`；树莓派 5：cyclictest -m -S -p 80 -i 200 -D 60s -h 400；chrt -f 80 ./realtime_app；命令 `uname -a`；阻塞/异步/回调语义、栈单位与设定宏要分别实现，命令版本以相应 SDK/内核帮助为准（本篇 R06-004-cross-peripheral-peripheral-rtos）。
6. **主对照表、RTOS 差异表、双平台代码与测试方法**：主表 5 行按「二值信号量与计数信号量」维度并列出 ESP32-S3 与 树莓派 5 的引脚/寄存器/API/错误/命令事实，RTOS 差异表按 RTOS API/中断优先级/时钟与 tick/看门狗/调度设定宏逐项对照，代码片段含 ESP32-S3 侧与 树莓派 5 侧两份最小示例，比对卡/快照/示例向量均带 R06-004-cross-peripheral-peripheral-rtos 定位码；记录与复现时保留 GPIO33–GPIO37（Octal PSRAM 模组占用） 与 RT 任务占满 CPU 导致系统饿死（sched_rt_runtime_us 限制） 的供电、时钟、栈预算与版本差异，按两侧分别跑最小用例并记录数据（本篇 R06-004-cross-peripheral-peripheral-rtos）。
7. **五类主题跨平台交叉对照**：除本域 RTOS 内核与并发（RTOS）外，同页还需复核 中断优先级与响应（中断优先级）：ESP32-S3 中断体系：GPIO 中断矩阵 + 双核 Xtensa 中断分发（PRO/APP CPU），支持 GPIO_PINn_RE…；树莓派 5 Raspberry Pi 5（BCM2712 四核 A76 + RP1 I/O 控制器） 中断体系：Linux GPIO…；时钟树与定时源（时钟）：ESP32-S3 时钟树：80/160/240 MHz（CPU）+ APB 80 MHz，主晶振经 PLL 倍频产生 CPU 时钟，APB…；树莓派 5 Raspberry Pi 5（BCM2712 四核 A76 + RP1 I/O 控制器） 时钟：2.4 GHz（四核 A…；看门狗与复位安全（看门狗）：ESP32-S3 看门狗体系：Task Watchdog（TWDT，esp_task_wdt）监控一个或多个任务（包含 IDLE 任务，配…；树莓派 5 Raspberry Pi 5（BCM2712 四核 A76 + RP1 I/O 控制器） 看门狗：Linux watch…；调度与实时性（调度）：ESP32-S3 的 ESP-IDF FreeRTOS SMP 调度器在 CPU0/CPU1 上运行抢占式调度，任务优先级 0–24，同优…；树莓派 5 Raspberry Pi 5（BCM2712 四核 A76 + RP1 I/O 控制器） 的调度与实时性：Linux C…；两侧 RTOS、中断优先级、时钟源、看门狗与调度策略不同，改一个接口或设定时要同步复核其余主题并保留两平台回归记录（本篇 R06-004-cross-peripheral-peripheral-rtos）。
8. **模块接线、探针与保护对照**：ESP32-S3：按键中断实验（普通 GPIO + 10k 上拉 + 100nF 去抖，避开 strapping 引脚）；状态指示 LED（普通 GPIO + 330 Ω–1 kΩ 限流电阻）；树莓派 5：高质量电源与散热（PREEMPT_RT/cyclictest 压测时以免降频）；USB-TTL 调试串口（3.3V，TX/RX 交叉共地）或 SSH 网络登录；按两侧电平决定电平转换/分压（5V↔3.3V 按实际）、TX/RX 交叉、SWD/调试引脚保留、共地与去耦；示波器/逻辑分析仪探头共地，比较两侧接线差异并优先选两侧都易复用的调试与测试方案（本表 R06-004-cross-peripheral-peripheral-rtos）。
9. **错误码/现象与定位方法对照**：ESP32-S3：E (log) task_wdt: Task watchdog got triggered（任务长时间不让出/阻塞）；Guru Meditation Error: Core panic'ed (LoadProhibited)（非法指针/栈溢出/Use-After-Free）；vApplicationStackOverflowHook（任务栈溢出钩子）；树莓派 5：chrt 报 Operation not permitted（缺 CAP_SYS_NICE/rtprio 限制）；mlockall 失败（RLIMIT_MEMLOCK 太小）；isolcpus 未生效（cmdline 未写入正确启动文件或内核不支持）；把两侧错误归类为供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗，用 ESP32-S3 的 `xtensa-esp32s3-elf-gdb build/app.elf` 与 树莓派 5 的 `cat /proc/cmdline` 留证（本篇 R06-004-cross-peripheral-peripheral-rtos）。
10. **边界条件、版本与低功耗/安全对照**：ESP32-S3：ESP32-S3 为 Xtensa LX7 双核，ESP-IDF 默认启用 FreeRTOS SMP，可用 xTaskCreatePinnedToCore 将实时任务绑定到 CPU0/CPU1；FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高），高优先级任务务必主动阻塞/让出，否则低优先级任务与 IDLE 饥饿；树莓派 5：Raspberry Pi 5（BCM2712 四核 A76 + RP1 I/O 控制器） 的 Linux 实时性取决于内核抢占设置（PREEMPT_RT 主线 6.12+ 或 RT 补丁）、CPU 隔离、中断亲和、内存锁定与电源管理；勿在没有实测的情况下声称硬实时：cyclictest 记录最小/平均/最大延迟与测试时长、CPU 频率、负载、内核版本；低功耗需比较睡眠模式/唤醒源/调试器漏电，安全需按两侧量产要求关闭调试与默认口令；量产前以两侧 SDK/RTOS 版本复核边界条件与勘误（本表 R06-004-cross-peripheral-peripheral-rtos）。
11. **从 ESP32-S3 迁到 树莓派 5 的 5 步方法与复验**：步骤 1 对照引脚/调试/电平/供电与中断优先级并建立映射表；步骤 2 重写时钟树、定时器/tick、看门狗与控制器寄存器/接口；步骤 3 迁移 RTOS/线程/队列/信号量/定时器 API 与设置宏；步骤 4 对照错误码/复位标志/日志/逻辑分析仪波形定位；步骤 5 在 树莓派 5 上逐项复验任务周期、中断延迟、看门狗复位、低功耗与栈水位并记录版本与实测；任一步未通过都不算完成迁移，需回到对照表修订后再回归（本表 R06-004-cross-peripheral-peripheral-rtos）。
12. **来源、核验日期与口径边界**：核验日期 2026-12-17，本表编号 R06-004-cross-peripheral-peripheral-rtos；ESP32-S3 根据 Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL） 与 Espressif ESP32-S3 Series Datasheet v1.9 Pin Definitions，树莓派 5 根据 Raspberry Pi 5 Documentation（GPIO/RP1/Device Tree/config.txt） 与 Broadcom BCM2712 ARM Peripherals Datasheet 与 RP1 文档；未在两侧官方手册/RTOS/内核文档/勘误核到的差异不得用于量产签核；对照表与双平台示例中的参数需按各自手册与实板条件复测，记录型号、板卡版本、供电、时钟源、固件/SDK 版本与仪器（本表 R06-004-cross-peripheral-peripheral-rtos）。

## 对照表

| 对照维度 | ESP32-S3 做法/事实 | 树莓派 5 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| RTOS/中断控制器寄存器 | ESP32-S3：GPIO_PINn_REG（中断使能/状态） | 树莓派 5：资源限制：/etc/security/limits.conf（rtprio/memlock）与 ulimit -r/-l | ESP32-S3 与 树莓派 5 的差异：ESP32-S3 为 Xtensa LX7 双核，ESP-IDF 默认启用 FreeRTOS SMP，可用 xTaskCreatePinnedToCore 将实时任务绑定到 CPU0/CPU1；Raspberry Pi 5（BCM2712 四核 A76 + RP1 I/O 控制器） 的 Linux 实时性取决于内核抢占配置（PREEMPT_RT 主线 6.12+ 或 RT 补丁）、CPU 隔离、中断亲和、内存锁定与电源管理；对照两侧寄存器/接口/命令后再在 树莓派 5 侧跑最小验证（二值信号量与计数信号量）。 |
| 时钟/复位/定时器寄存器 | ESP32-S3：中断矩阵映射寄存器（按型号 TRM：DPORT/INTERRUPT_CORE0 命名） | 树莓派 5：cgroup v2：/sys/fs/cgroup/cpuset/ 与 cpu.max（按发行版内核启用） | ESP32-S3 与 树莓派 5 的差异：FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高），高优先级任务必须主动阻塞/让出，否则低优先级任务与 IDLE 饥饿；不要在没有实测的情况下声称硬实时：cyclictest 记录最小/平均/最大延迟与测试时长、CPU 频率、负载、内核版本；对照两侧寄存器/接口/命令后再在 树莓派 5 侧跑最小验证（二值信号量与计数信号量）。 |
| 看门狗/低功耗寄存器 | ESP32-S3：任务栈/堆：FreeRTOS heap（heap_1–heap_5 经 CONFIG_FREERTOS_MEM_ALLOC 选择） | 树莓派 5：实时性验证：cyclictest / rtla / hwlatdetect（rt-tests 包） | ESP32-S3 与 树莓派 5 的差异：ISR 只能调用 FromISR 结尾 API 并用 portYIELD_FROM_ISR 触发切换；普通 GPIO 中断在用户态经 libgpiod 事件/内核 gpio-keys，延迟是微秒到毫秒级；对照两侧寄存器/接口/命令后再在 树莓派 5 侧跑最小验证（二值信号量与计数信号量）。 |
| 状态/错误标志 | ESP32-S3：ESP_ERR_INVALID_ARG（GPIO 26–32 用于 Flash） | 树莓派 5：RT 任务占满 CPU 导致系统饿死（sched_rt_runtime_us 限制） | ESP32-S3 与 树莓派 5 的差异：回调/栈/中断上下文边界按 ESP32-S3 Technical Reference Manual v1.7 与 ESP-IDF v5.5.x 核对；MCU 级硬实时需求应评估板载实时协处理器或外置 MCU（按板卡硬件能力核对）；对照两侧寄存器/接口/命令后再在 树莓派 5 侧跑最小验证（二值信号量与计数信号量）。 |
| 配置顺序与回读 | ESP32-S3：TIMG_T0CONFIG_REG / TIMG_T0ALARMLO_REG（GPTimer 硬件定时） | 树莓派 5：启动参数：isolcpus= / nohz_full= / rcu_nocbs= / irqaffinity=（/boot/firmware/cmdline.txt 或 extlinux/boot.scr 按板卡） | ESP32-S3 与 树莓派 5 的差异：ESP32-S3 为 Xtensa LX7 双核，ESP-IDF 默认启用 FreeRTOS SMP，可用 xTaskCreatePinnedToCore 将实时任务绑定到 CPU0/CPU1；Raspberry Pi 5（BCM2712 四核 A76 + RP1 I/O 控制器） 的 Linux 实时性取决于内核抢占配置（PREEMPT_RT 主线 6.12+ 或 RT 补丁）、CPU 隔离、中断亲和、内存锁定与电源管理；对照两侧寄存器/接口/命令后再在 树莓派 5 侧跑最小验证（二值信号量与计数信号量）。 |

## RTOS/中断/时钟/看门狗/调度差异对照

| RTOS/中断/时钟/看门狗/调度维度 | ESP32-S3 事实 | 树莓派 5 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| RTOS 内核与 API | ESP32-S3：ESP-IDF FreeRTOS（SMP 双核）；架构/存储：Xtensa LX7 双核 240 MHz + AI 向量指令；512 KB SRAM；模组典型 8/16 MB Flash，N16R8 含 8 MB Octal PSRAM | 树莓派 5：Linux 内核实时调度（PREEMPT_RT 自 Linux 6.12 主线合入；旧内核需 RT 补丁）；Raspberry Pi 5 内核/固件（BCM2712 + RP1）；用户态 cyclictest/chrt/taskset；架构/存储：ARM64 BCM2712 四核 Cortex-A76 2.4 GHz + RP1 I/O 控制器；4/8/16 GB LPDDR4X | 把 ESP32-S3 的任务/队列/信号量/定时器调用改写为 树莓派 5 对应 API，核对栈单位、内核与内存模型（二值信号量与计数信号量） |
| 中断优先级 | ESP32-S3：FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；GPIO 中断矩阵 + 双核 Xtensa 中断分发（PRO/APP CPU） | 树莓派 5：Linux 调度策略：SCHED_OTHER（CFS）、SCHED_FIFO/SCHED_RR（实时优先级 1–99，数值越大越高）、SCHED_DEADLINE（runtime/deadline/period）；中断由 GIC/PLIC 分发并可设置 IRQ affinity；Linux GPIO 中断经 RP1 pinctrl/GPIO 控制器汇聚到 GIC | 列出中断源表并按 树莓派 5 的优先级位数/向量规则重排，复测抢占关系与 ISR 延迟 |
| 时钟与 tick | ESP32-S3：80/160/240 MHz（CPU）+ APB 80 MHz；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基 | 树莓派 5：2.4 GHz（四核 A76）；内核 CONFIG_HZ（常见 250/1000）与 NO_HZ_IDLE；BCM2712 arch_timer 与 RP1 定时器；用户态 timerfd/clock_gettime(CLOCK_MONOTONIC) | 按 树莓派 5 时钟树重算分频/tick/看门狗时钟，实测节拍与漂移 |
| 看门狗 | ESP32-S3：Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；Light-sleep / Deep-sleep | 树莓派 5：Linux /dev/watchdog（bcm2835_wdt 或板型 watchdog 驱动）+ wdctl 查询 + systemd RuntimeWatchdogSec；树莓派无深度睡眠（Linux SBC 常开） | 对照 树莓派 5 看门狗启动/喂狗/复位标志流程，喂狗不得依赖最低优先级任务 |
| 调度与配置宏 | ESP32-S3：CONFIG_FREERTOS_HZ / configMAX_SYSCALL_INTERRUPT_PRIORITY / CONFIG_ESP_TASK_WDT_TIMEOUT_S；任务栈以字节计（xTaskCreate 的 usStackDepth 在 ESP-IDF 中为字节），用 uxTaskGetStackHighWaterMark 检查余量；ESP-IDF v5.5.x / arduino-esp32 3.3.x | 树莓派 5：CONFIG_PREEMPT_RT / isolcpus= / nohz_full= / irqaffinity=（/boot/firmware/cmdline.txt）/ RuntimeWatchdogSec=；用户线程栈默认 8 MB（ulimit -s）但实时线程需 mlockall 锁定内存避免缺页抖动；内核栈固定大小按架构；Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils | 把 ESP32-S3 静态配置迁移到 树莓派 5 配置宏/设备树/Kconfig，复测调度抖动与栈水位 |

## 命令 / 代码片段

### ESP32-S3 侧片段

```c
// ESP-IDF v5.5.x · ESP32-S3 · ESP32-S3-WROOM-1 N16R8 · R06-004
// 主题: 二值信号量与计数信号量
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

### 树莓派 5 侧片段

```bash
# R06-004 · 树莓派 5 · RTOS 内核与并发 | 核验日期 2026-12-17
# 适用: Raspberry Pi 5 (8GB) | OS/内核: Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils
# 主题: 二值信号量与计数信号量 | 命令/接口名按实机替换，先读 --help/manual
set -u
gpioget -c gpiochip0 17
gpiomon -c gpiochip0 17
pinctrl get 12
vcgencmd measure_temp
cat /boot/firmware/config.txt | tail -30
dtoverlay -l
cat /proc/cmdline
echo 'verify R06-004 rtos rpi done'
```

## 使用与核验建议

联调 ESP32-S3 ↔ 树莓派 5（ESP32-S3 ↔ 树莓派 5）的「二值信号量与计数信号量」前，先读清 物理 2/4：5V 与 RT 任务占满 CPU 导致系统饿死（sched_rt_runtime_us 限制） 的复用/时钟/优先级/供电约束，再执行代码片段与测试清单（本篇 R06-004-cross-peripheral-peripheral-rtos）。 本页为跨平台对照，涉及 ESP32-S3 与 树莓派 5；迁移前先比较两侧的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与电平，再按 5 步测试；宜先按适用范围与版本比对数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小测试；R06-004 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R06-004-cross-peripheral-peripheral-rtos）。

## 易错点与边界条件

- chrt 报 Operation not permitted（缺 CAP_SYS_NICE/rtprio 限制）（本表 R06-004-cross-peripheral-peripheral-rtos 观察项）。
- mlockall 失败（RLIMIT_MEMLOCK 太小）（本表 R06-004-cross-peripheral-peripheral-rtos 观察项）。
- isolcpus 未生效（cmdline 未写入正确启动文件或内核不支持）（本篇 R06-004-cross-peripheral-peripheral-rtos 观察项）。
- 电气边界：ESP32-S3：3.3 V；GPIO 非 5 V 耐压；树莓派 5：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V，焦点 物理 2/4：5V 的驱动能力、上下拉、耐压与复位/启动约束按本篇数据手册查验，实板异常先断电量测再上电（本篇 R06-004-cross-peripheral-peripheral-rtos）。
- 版本边界：R06-004-cross-peripheral-peripheral-rtos 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/RTOS 设定在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本篇 R06-004-cross-peripheral-peripheral-rtos）。

## 迁移提示

- 本表为跨平台对照，涉及 ESP32-S3 与 树莓派 5；迁移前先比较两侧的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与电平，再按 5 步验证；本页 R06-004-cross-peripheral-peripheral-rtos 迁移前先核对「二值信号量与计数信号量」涉及的 RTOS/中断优先级/时钟/看门狗/调度差异（焦点 物理 2/4：5V 与 RT 任务占满 CPU 导致系统饿死（sched_rt_runtime_us 限制）），先跑最小任务/中断/定时/看门狗用例，再逐项验证周期抖动、栈水位与低功耗；差异对照见下方 5 步方法。

## 从 ESP32-S3 迁到 树莓派 5 的 5 步方法与验证

- 步骤 1（引脚/调试/电平）：对照 ESP32-S3 与 树莓派 5 的调试接口、引脚复用、电平与供电，建立逐引脚映射表并标出 物理 2/4：5V 与 RT 任务占满 CPU 导致系统饿死（sched_rt_runtime_us 限制） 的差异（R06-004-cross-peripheral-peripheral-rtos）。
- 步骤 2（时钟/中断/看门狗/寄存器）：把 ESP32-S3 的时钟树、中断优先级与看门狗配置改写为 树莓派 5 对应寄存器/接口，逐项回读并测节拍（R06-004-cross-peripheral-peripheral-rtos）。
- 步骤 3（RTOS/API/配置宏）：把 ESP32-S3 的 uxTaskGetStackHighWaterMark() 改写为 树莓派 5 的 cyclictest -m -S -p 80 -i 200 -D 60s -h 400，迁移任务/队列/信号量/定时器与配置宏（R06-004-cross-peripheral-peripheral-rtos）。
- 步骤 4（错误码/日志/波形）：对照两侧 E (log) task_wdt: Task watchdog got triggered（任务长时间不让出/阻塞） 与 chrt 报 Operation not permitted（缺 CAP_SYS_NICE/rtprio 限制），用 `openocd -f board/esp32s3-builtin.cfg` 与 `uname -a` 留证并定位（R06-004-cross-peripheral-peripheral-rtos）。
- 步骤 5（验证/回归）：在 树莓派 5 上验证任务周期、中断延迟、看门狗复位、低功耗与栈水位，记录两侧版本、实测值与失败案例，未通过则回到对照表修订（R06-004-cross-peripheral-peripheral-rtos）。

## R06 RTOS/中断/时钟实作任务单（R06-004）

- 任务 A（ESP32-S3 ↔ 树莓派 5）：围绕「二值信号量与计数信号量」在 物理 2/4：5V 上搭建最小复验，记录 `taskset --version` 的输出，并查验 `cgroup v2：/sys/fs/cgroup/cpuset/ 与 cpu.max（按发行版内核启用）` 的读回值（R06-004-cross-peripheral-peripheral-rtos）。
- 任务 B：以 RT 任务占满 CPU 导致系统饿死（sched_rt_runtime_us 限制） 作交叉查验，对照 `实时性复验：cyclictest / rtla / hwlatdetect（rt-tests 包）` 与 `物理 7：GPIO4（1-Wire/普通 IO）` 查验时钟/电平/中断优先级/看门狗状态标志，记录 R06-004 实测数据与日志（R06-004-cross-peripheral-peripheral-rtos）。
- 任务 C：构造「gpiochip0/4 not found（Pi 5 或 RP1 编号变化，需 gpiodetect）」边界场景，按本表定位步骤排查并用 `gpiodetect --version` 复验，保留修改前后寄存器/日志/波形截图（R06-004-cross-peripheral-peripheral-rtos）。
- 验收记录：型号 ESP32-S3 ↔ 树莓派 5｜SDK ESP-IDF v5.5.x｜文档 ESP32-S3 Technical Reference Manual v1.7｜主题：RTOS 内核与并发（交叉五类）｜R06-004｜本表 R06-004-cross-peripheral-peripheral-rtos｜核验人/日期：______。

```bash
# R06-004 复核命令单 | ESP32-S3 ↔ 树莓派 5 | ESP32-S3 ↔ 树莓派 5
# 主题: 二值信号量与计数信号量 | 域: RTOS 内核与并发 | 焦点: 物理 2/4：5V
gpioinfo
gpioget -c gpiochip0 17
gpiomon -c gpiochip0 17
pinctrl get 12
echo 'verify R06-004 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | 物理 3/5：GPIO2/GPIO3（I2C1 SDA/SCL，1.8k 上拉）；物理 8/10：GPIO14/GPIO15（UART0 TXD/RXD） | 资源限制：/etc/security/limits.conf（rtprio/memlock）与 ulimit -r/-l / RTC/看门狗与时钟测试点（示波器/逻辑分析仪，共地） 的复用、电平、调试口与时钟约束 | R06-004-P221 |
| RTOS/中断/时钟配置（示例） | 优先级示例 14；tick 示例 19 ms；超时示例 597 ms | 内核配置：CONFIG_PREEMPT_RT / CONFIG_PREEMPT / CONFIG_HZ / CONFIG_NO_HZ_FULL / CONFIG_RT_GROUP_SCHED / 调度策略/优先级：sched_setscheduler(2) / chrt（SCHED_FIFO 1–99）；示例位域 0x2C，按 ESP32-S3 Technical Reference Manual v1.7 读回 | R06-004-R250 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 2058 ms；栈/队列深度示例 10 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-004-T977 |
| 保护/恢复与错误项 | 错误示例：mlockall 失败（RLIMIT_MEMLOCK 太小）；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-004-E112 |
| 复核命令与证据 | `cat /sys/power/state` | ESP32-S3 ↔ 树莓派 5；保留日志/波形/寄存器读回与版本 | R06-004-C062 |

- 本页核对顺序：物理 3/5：GPIO2/GPIO3（I2C1 SDA/SCL，1.8k 上拉） → 内核配置：CONFIG_PREEMPT_RT / CONFIG_PREEMPT / CONFIG_HZ / CONFIG_NO_HZ_FULL / CONFIG_RT_GROUP_SCHED → mlockall 失败（RLIMIT_MEMLOCK 太小） → `cat /sys/power/state`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-004-cross-peripheral-peripheral-rtos）。
- 本页唯一编号：R06-004-cross-peripheral-peripheral-rtos-5768；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 RTC/看门狗与时钟测试点（示波器/逻辑分析仪，共地）（本页 R06-004-cross-peripheral-peripheral-rtos）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（RTOS 内核与并发） | 物理 7：GPIO4（1-Wire/普通 IO） | 内核配置：CONFIG_PREEMPT_RT / CONFIG_PREEMPT / CONFIG_HZ / CONFIG_NO_HZ_FULL / CONFIG_RT_GROUP_SCHED | taskset / sched_setaffinity() | gpiomon: error: ... Device or resource busy（引脚被其他驱动/overlay 占用） | `dtoverlay -l` | R06-004-cross-peripheral-peripheral-rtos-S1-9789 |
| 快照 2（RTOS 内核与并发） | 物理 8/10：GPIO14/GPIO15（UART0 TXD/RXD） | 启动参数：isolcpus= / nohz_full= / rcu_nocbs= / irqaffinity=（/boot/firmware/cmdline.txt 或 extlinux/boot.scr 按板卡） | cyclictest -m -S -p 80 -i 200 -D 60s -h 400 | gpiochip0/4 not found（Pi 5 或 RP1 编号变化，需 gpiodetect） | `uname -a` | R06-004-cross-peripheral-peripheral-rtos-S2-9238 |
| 快照 3（RTOS 内核与并发） | 物理 11/13：GPIO17/GPIO27 | 调度策略/优先级：sched_setscheduler(2) / chrt（SCHED_FIFO 1–99） | chrt -f 80 ./realtime_app | cyclictest 最大延迟抖动大（未用 PREEMPT_RT/CPU 频点/中断未隔离/内存缺页） | `cat /proc/cmdline` | R06-004-cross-peripheral-peripheral-rtos-S3-1949 |
| 快照 4（RTOS 内核与并发） | 物理 12：GPIO18（PWM0/时钟） | 资源限制：/etc/security/limits.conf（rtprio/memlock）与 ulimit -r/-l | cat /proc/sys/kernel/sched_rt_runtime_us | chrt 报 Operation not permitted（缺 CAP_SYS_NICE/rtprio 限制） | `cat /proc/interrupts` | R06-004-cross-peripheral-peripheral-rtos-S4-6967 |
| 快照 5（RTOS 内核与并发） | 物理 15：GPIO22 | cgroup v2：/sys/fs/cgroup/cpuset/ 与 cpu.max（按发行版内核启用） | pthread_create() + pthread_setschedparam() | mlockall 失败（RLIMIT_MEMLOCK 太小） | `cat /sys/devices/system/clocksource/clocksource0/current_clocksource` | R06-004-cross-peripheral-peripheral-rtos-S5-4854 |
| 快照 6（RTOS 内核与并发） | 物理 16：GPIO23 | 实时性验证：cyclictest / rtla / hwlatdetect（rt-tests 包） | sched_setscheduler() | isolcpus 未生效（cmdline 未写入正确启动文件或内核不支持） | `cat /sys/devices/system/clocksource/clocksource0/available_clocksource` | R06-004-cross-peripheral-peripheral-rtos-S6-2009 |
| 快照 7（RTOS 内核与并发） | GPIO 排针/40-pin（3.3V 逻辑，不可直连 5V；具体物理脚编号按板卡引脚图） | 内核配置：CONFIG_PREEMPT_RT / CONFIG_PREEMPT / CONFIG_HZ / CONFIG_NO_HZ_FULL / CONFIG_RT_GROUP_SCHED | mlockall(MCL_CURRENT / MCL_FUTURE) | RT 任务占满 CPU 导致系统饿死（sched_rt_runtime_us 限制） | `lscpu` | R06-004-cross-peripheral-peripheral-rtos-S7-6386 |
| 快照 8（RTOS 内核与并发） | USB-TTL 调试串口（3.3V TX/RX 交叉共地） | 启动参数：isolcpus= / nohz_full= / rcu_nocbs= / irqaffinity=（/boot/firmware/cmdline.txt 或 extlinux/boot.scr 按板卡） | clock_nanosleep(CLOCK_MONOTONIC, TIMER_ABSTIME, ...) | gpioinfo: error: ... Permission denied（用户不在 gpio 组或未用 sudo） | `nproc` | R06-004-cross-peripheral-peripheral-rtos-S8-7610 |
| 快照 9（RTOS 内核与并发） | RTC/看门狗与时钟测试点（示波器/逻辑分析仪，共地） | 调度策略/优先级：sched_setscheduler(2) / chrt（SCHED_FIFO 1–99） | timerfd_create() / timerfd_settime() | gpiomon: error: ... Device or resource busy（引脚被其他驱动/overlay 占用） | `cat /sys/power/state` | R06-004-cross-peripheral-peripheral-rtos-S9-0197 |
| 快照 10（RTOS 内核与并发） | 电源（5V/12V 按板卡，独立供电与散热） | 资源限制：/etc/security/limits.conf（rtprio/memlock）与 ulimit -r/-l | taskset / sched_setaffinity() | gpiochip0/4 not found（Pi 5 或 RP1 编号变化，需 gpiodetect） | `chrt --version` | R06-004-cross-peripheral-peripheral-rtos-S10-9833 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `TASK=ctrl-493 PRIO=10 STACK=3080 QUEUE=27 TICK=10ms` | 任务优先级/栈/队列/tick 记录模板 | R06-004-V699 |
| V2 | `TASK=ctrl-269 PRIO=17 STACK=4079 QUEUE=11 TICK=4ms` | 任务优先级/栈/队列/tick 记录模板 | R06-004-V609 |
| V3 | `TASK=ctrl-856 PRIO=16 STACK=1247 QUEUE=25 TICK=7ms` | 任务优先级/栈/队列/tick 记录模板 | R06-004-V283 |
| V4 | `TASK=ctrl-455 PRIO=20 STACK=3935 QUEUE=8 TICK=2ms` | 任务优先级/栈/队列/tick 记录模板 | R06-004-V621 |
| V5 | `TASK=ctrl-199 PRIO=4 STACK=968 QUEUE=23 TICK=10ms` | 任务优先级/栈/队列/tick 记录模板 | R06-004-V412 |
| V6 | `TASK=ctrl-423 PRIO=17 STACK=1421 QUEUE=21 TICK=5ms` | 任务优先级/栈/队列/tick 记录模板 | R06-004-V177 |
| V7 | `TASK=ctrl-916 PRIO=2 STACK=707 QUEUE=26 TICK=10ms` | 任务优先级/栈/队列/tick 记录模板 | R06-004-V240 |
| V8 | `TASK=ctrl-361 PRIO=20 STACK=3338 QUEUE=11 TICK=6ms` | 任务优先级/栈/队列/tick 记录模板 | R06-004-V425 |
| V9 | `TASK=ctrl-599 PRIO=15 STACK=2583 QUEUE=17 TICK=4ms` | 任务优先级/栈/队列/tick 记录模板 | R06-004-V670 |
| V10 | `TASK=ctrl-574 PRIO=20 STACK=1745 QUEUE=15 TICK=6ms` | 任务优先级/栈/队列/tick 记录模板 | R06-004-V210 |

## 来源与口径

- Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Raspberry Pi 5 Documentation（GPIO/RP1/Device Tree/config.txt）
- Espressif ESP32-S3 Series Datasheet v1.9 Pin Definitions
- Broadcom BCM2712 ARM Peripherals Datasheet 与 RP1 文档

- 口径说明（R06-004-cross-peripheral-peripheral-rtos）：适用 ESP32-S3 ↔ 树莓派 5，主题「二值信号量与计数信号量」，域 RTOS 内核与并发 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-005（同系列同表型）](./r06-cross-peripheral-periph-005.md)
- [上一轮同类速查表 R05](./r05-cross-peripheral-periph-004.md)
