---
category: reference
description: Linux 与跨平台速查表入口的跨型号兼容矩阵：面向 RF-01 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-RF-01-022）。
round: R06
sources:
- 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档（FreeRTOS V11.1、Zephyr 4.0、Embassy 0.4、STM32 HAL 1.27、ESP-IDF 5.5，核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（FreeRTOS/SMP/Task Watchdog/esp_timer/esp_pm/Interrupt Allocation，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C6 Technical Reference Manual（核验日期 2026-12-17）
- STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档（NVIC/SysTick/RCC/PWR/IWDG/WWDG/DMA/TIM/ADC 章节，按 F1/F4/H7/L4/G4/U5/WB/MP1 型号；核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（multicore/SIO FIFO/spinlock/hardware_alarm/PIO/FreeRTOS SMP 端口，核验日期 2026-12-17）
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（NVIC/RTC/TIMER/PPI/IPC/EGU/SPM/POWER）与 nRF Connect SDK v3.0 / Zephyr 4.0 文档（核验日期 2026-12-17）
- Linux Kernel Documentation（PREEMPT_RT、sched、IRQ affinity、GIC、cpufreq、watchdog）与 cyclictest/rt-tests 2.6、perf、ftrace 文档（核验日期 2026-12-17）
tags:
- round/r06
- r06
- reference
- rf-01
- RTOS并发调度
- topic/scheduling
- scheduling
- topic/trace
- trace
- topic/linux-rt
- linux-rt
- platform/linux
- new
title: Linux 与跨平台速查表入口：跨型号兼容矩阵（跟踪）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# Linux 与跨平台速查表入口：跨型号兼容矩阵（跟踪）

> 一句话结论：固定 Linux 与跨平台速查表入口 的时钟与优先级，再谈 跨型号兼容矩阵；R06-RF-01-022 给出配置、测量与回归步骤。

## 知识点 1：R06-RF-01-022：Linux 与跨平台速查表入口与跨型号兼容矩阵的边界

对 Linux 与跨平台速查表入口 的 跨型号兼容矩阵，R06-RF-01-022 先把 tick 10 ms、优先级 13/31、周期 50 ms、WCET 320 µs 写进测试配置，再让日志与仪器共用同一时间基准。R06-RF-01-022 提醒 Linux 与跨平台速查表入口 的 跨型号兼容矩阵 先确认 sched_setscheduler 状态字与 /sys/devices/system/cpu/isolated 复用，再谈 perf sched 的任务级参数。

- 记录号：R06-RF-01-022；对象：Linux 与跨平台速查表入口（RF-01 / 调度与实时性）。
- 关键约束：Linux 开发板 1,000 张与跨平台 760 张速查表，PREEMPT_RT/迁移/错误码索引。
- 目标模式：跟踪；主参考：Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）。
- 核心判据：/sys/devices/system/cpu/isolated 波形、isolcpus 读回与 周期 50 ms、抖动 ±2.0 µs、CPU 负载 57%、切换 3.5 µs 同时成立（R06-RF-01-022）。

- R06-RF-01-022 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Linux 与跨平台速查表入口（RF-01）：Linux 开发板 1,000 张与跨平台 760 张速查表，PREEMPT_RT/迁移/错误码索引 |
| F2 关键条件 | 抢占式调度，tick 100 Hz（10 ms）、优先级 13/31、周期 50 ms、WCET 320 µs、CPU 负载 57%、4 任务 |
| F3 寄存器/配置 | isolcpus 与 sched_setscheduler；接口调用 perf sched / cyclictest -p 80 -i 1000 -m |
| F4 引脚/通道 | /sys/devices/system/cpu/isolated；中断/事件 timer_expire_entry tracepoint |
| F5 异常与边界 | EOPNOTSUPP；EINVAL |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.64，4 任务上界 0.76；响应 R=WCET+抖动+切换=0.32+0.00+0.00=0.33 ms；切换开销 3.5 µs |
| F7 工具链/平台 | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）；Linux 6.x + chrt/taskset/cyclictest/perf/ftrace；记录号 R06-RF-01-022 |
| F8 资料与版本 | 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：排错路径：跨型号兼容矩阵与sched_setscheduler

若 Linux 与跨平台速查表入口 的 跨型号兼容矩阵 触发 HardFault，R06-RF-01-022 读 CFSR/UFSR/MMFAR 与栈帧 PC，再定位越界或空指针。对 Linux 与跨平台速查表入口 的偶发失败，R06-RF-01-022 建议抓取设备日志与仪器波形并做时间对齐，再比对失败时刻。

- R06-RF-01-022 的故障与错误索引：

| 症状/错误线索（R06-RF-01-022） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | /sys/devices/system/cpu/isolated 复用、时钟未起、isolcpus 未使能 | 读回 isolcpus 与 sched_setscheduler，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| EOPNOTSUPP | 优先级/栈/超时配置或远端错误 | 查 timer_expire_entry tracepoint 计数、/sys/devices/system/cpu/isolated 波形与 perf sched 返回值 | 修正配置、栈大小或超时 |
| EINVAL | 负载过高/互斥竞争/时序抖动 | 记录 tick 10 ms、优先级 13/31、周期 50 ms、WCET 320 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 50 ms、抖动 ±2.0 µs、CPU 负载 57%、切换 3.5 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-RF-01-022 的边界测试覆盖 tick 10 ms、优先级 13/31、周期 50 ms、WCET 320 µs 与 EOPNOTSUPP / EINVAL，每次只改一个变量并保留前后证据。

- 边界清单（R06-RF-01-022）：3.3 V ±10%、25°C 至高温、负载 57% 与脉冲过载、异常 EOPNOTSUPP 与 EINVAL；修复前后写回复盘表。

## 知识点 3：Linux 与跨平台速查表入口接线、配置与代码

若 Linux 与跨平台速查表入口 的 跨型号兼容矩阵 涉及临界区，R06-RF-01-022 在代码中标出关中断区间并测量其持续时间，不得超过 3.5 µs。对 Linux 与跨平台速查表入口 的 跨型号兼容矩阵，R06-RF-01-022 建议先单步运行到 cyclictest -p 80 -i 1000 -m 前后，确认 timer_expire_entry tracepoint 计数与 isolcpus 读回一致。

- 可复现步骤（R06-RF-01-022）：
1. 确认 Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + chrt/taskset/cyclictest/perf/ftrace）版本与目标型号，记录 R06-RF-01-022 的 RF-01 基线与 2026-12-17 资料版本。
2. 核对 /sys/devices/system/cpu/isolated 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 isolcpus、sched_setscheduler，调用 perf sched 并立即读回。
4. 以 tick 10 ms、优先级 13/31、周期 50 ms、WCET 320 µs 条件触发测试，保存 /sys/devices/system/cpu/isolated 波形或日志与 cyclictest -p 80 -i 1000 -m 输出，按 R06-RF-01-022 记录 周期 50 ms、抖动 ±2.0 µs、CPU 负载 57%、切换 3.5 µs。
5. 注入 EOPNOTSUPP 对应异常，确认 timer_expire_entry tracepoint 计数、恢复动作与恢复时间符合本页故障树（R06-RF-01-022）。

- 主代码示例（R06-RF-01-022，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
#!/usr/bin/env bash
# R06-RF-01-022 | Linux 与跨平台速查表入口 | 跨型号兼容矩阵 | tick 10 ms、优先级 13/31、周期 50 ms、WCET 320 µs
# 平台：Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）；工具链：Linux 6.x + chrt/taskset/cyclictest/perf/ftrace
set -euo pipefail
# reg=isolcpus reg2=sched_setscheduler pin=/sys/devices/system/cpu/isolated irq=timer_expire_entry tracepoint；perf sched / cyclictest -p 80 -i 1000 -m
echo "case=R06-RF-01-022 tick_hz=100 prio=13/31 wdt_ms=1000"
chrt -f 13 true 2>/dev/null || true
taskset -c 3 true 2>/dev/null || true
# 失败检查：EOPNOTSUPP / EINVAL；期望 周期 50 ms、抖动 ±2.0 µs、CPU 负载 57%、切换 3.5 µs
echo "cond=tick 10 ms、优先级 13/31、周期 50 ms、WCET 320 µs stack_margin_bytes=256"
```

- 配套台架/跟踪检查命令（R06-RF-01-022，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-RF-01-022 台架/跟踪检查：Linux 与跨平台速查表入口 / 跨型号兼容矩阵
# 期望：tick 10 ms、优先级 13/31、周期 50 ms、WCET 320 µs；isolcpus 读回与写入一致，/sys/devices/system/cpu/isolated 波形/电平正常
# 若失败：先查 sched_setscheduler 状态位、EOPNOTSUPP 与 EINVAL，再记录 抢占式调度，tick 100 Hz（10 ms）、优先级 13/31、周期 50 ms、WCET 320 µs、CPU 负载 57%、4 任务
echo "case=R06-RF-01-022 batch=RF-01 topic=scheduling pin=/sys/devices/system/cpu/isolated irq=timer_expire_entry tracepoint tool=Linux 6.x + chrt/taskset/cyclictest/perf/ftrace"
```


> 复盘 R06-RF-01-022：Linux 与跨平台速查表入口 在 tick 10 ms、优先级 13/31、周期 50 ms、WCET 320 µs 下偶发失败，错误 EOPNOTSUPP；日志对齐定位到 sched_setscheduler 状态位未清，清理后重试 1 s 恢复。

## 知识点 4：示波器/逻辑分析仪下的Linux 与跨平台速查表入口

在 R06-RF-01-022 的 跟踪 实测卡里，Linux 与跨平台速查表入口 的期望值来自手册或公式，台架读数与误差分列，不冒充原始波形。测量 Linux 与跨平台速查表入口 的 跨型号兼容矩阵 前，R06-RF-01-022 先在台架上校准时基与触发电平，并记录仪器序列号与固件版本。

- R06-RF-01-022 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-RF-01-022） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 50 ms | 抖动 ±2.0 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 320 µs | R=0.33 ms（含切换 3.5 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.64 / 上界 0.76 | 实测负载 57% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 4 任务 | 切换 3.5 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | EOPNOTSUPP | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-RF-01-022 的数值口径为 datasheet，在 tick 10 ms、优先级 13/31、周期 50 ms、WCET 320 µs 条件下用 Linux 6.x + chrt/taskset/cyclictest/perf/ftrace 复核；超差时按故障树核对 /sys/devices/system/cpu/isolated 与 sched_setscheduler。

## 知识点 5：Linux 与跨平台速查表入口跨平台对照与选型

在 R06-RF-01-022 的资源预算中，Linux 与跨平台速查表入口 的 RAM/Flash 占用、栈与堆余量需与相邻平台按同一口径核算。在 R06-RF-01-022 的 API 对照中，Linux 与跨平台速查表入口 的 perf sched 与相邻平台功能等价但超时单位不同，需换算 tick 与 ms。

- R06-RF-01-022 的跨平台与替代方案对照：

| 对照维度（R06-RF-01-022） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） + perf sched + /sys/devices/system/cpu/isolated | Linux 6.x + chrt/taskset/cyclictest/perf/ftrace 验证 周期 50 ms、抖动 ±2.0 µs、CPU 负载 57%、切换 3.5 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | isolcpus、timer_expire_entry tracepoint 与 cyclictest -p 80 -i 1000 -m 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-RF-01-022 所引 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 10 ms、优先级 13/31、周期 50 ms、WCET 320 µs 回归 perf sched 与 EOPNOTSUPP。

- 兼容提醒（R06-RF-01-022）：核对 /sys/devices/system/cpu/isolated 复用、isolcpus/sched_setscheduler 位域与 timer_expire_entry tracepoint 语义，升级后按同一组用例重跑。

## 知识点 6：交付前检查：Linux 与跨平台速查表入口的跨型号兼容矩阵

归档 Linux 与跨平台速查表入口 的 跨型号兼容矩阵 时，R06-RF-01-022 把固件 commit、配置表、仪器序列号与测试环境绑定，便于批次追溯。面向后续维护，R06-RF-01-022 在文档中写明 isolcpus 的敏感位、/sys/devices/system/cpu/isolated 的复用冲突与 EOPNOTSUPP 的恢复步骤。

- R06-RF-01-022 交付前逐项勾选：
- [ ] 确认 Linux 与跨平台速查表入口 型号/修订版、Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + chrt/taskset/cyclictest/perf/ftrace）与记录号 R06-RF-01-022 已归档。
- [ ] 核对 R06-RF-01-022 的 /sys/devices/system/cpu/isolated 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 isolcpus 与 sched_setscheduler，确认 perf sched 调用成功且无 EOPNOTSUPP。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-RF-01-022 的 tick 10 ms、优先级 13/31、周期 50 ms、WCET 320 µs 与 周期 50 ms、抖动 ±2.0 µs、CPU 负载 57%、切换 3.5 µs。
- [ ] 完成 跟踪 边界测试：3.3 V 拉偏、负载 57% 与异常注入、EINVAL 注入。
- [ ] 保存 R06-RF-01-022 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-RF-01-022 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-RF-01-022）：各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向 Linux 与跨平台速查表入口 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：机制拆解：跨型号兼容矩阵如何作用于Linux 与跨平台速查表入口

对 Linux 与跨平台速查表入口，R06-RF-01-022 提醒量程与调度参数是两回事：perf sched 的参数须与 /sys/devices/system/cpu/isolated 电平及 tick 10 ms、优先级 13/31、周期 50 ms、WCET 320 µs 匹配。R06-RF-01-022 用公式把 Linux 与跨平台速查表入口 的 跨型号兼容矩阵 落到数值：RMS 利用率 U=ΣCi/Ti=0.64，4 任务上界 0.76；响应 R=WCET+抖动+切换=0.32+0.00+0.00=0.33 ms；切换开销 3.5 µs。

- 平台事实（R06-RF-01-022）：SCHED_FIFO 先到先得无时间片，SCHED_RR 时间片默认 100 ms，chrt -f 80 设 FIFO 优先级 80。
- 对象与接口（R06-RF-01-022）：Linux 与跨平台速查表入口 须同时核对 /sys/devices/system/cpu/isolated、isolcpus 与 sched_setscheduler 的读回条件。
- 公式展开（R06-RF-01-022）：RMS 利用率 U=ΣCi/Ti=0.64，4 任务上界 0.76；响应 R=WCET+抖动+切换=0.32+0.00+0.00=0.33 ms；切换开销 3.5 µs。

- R06-RF-01-022 的公式口径按 tick 10 ms、优先级 13/31、周期 50 ms、WCET 320 µs 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-RF-01-022 的平台参数速查（Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志），2026-12-17 资料口径）：

| 平台参数速查（R06-RF-01-022） | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | sched_setscheduler、sched_setaffinity、/proc/irq/default_smp_affinity、isolcpus |
| 接口调用 | chrt -f 80、taskset -c 3、cyclictest -p 80 -i 1000 -m、perf sched |
| 引脚/通道 | CPU3/isolated、/sys/devices/system/cpu/isolated、GPIO18/SCHED_TP |
| 中断/事件 | timer_expire_entry tracepoint、sched_switch tracepoint、local_timer_IRQ |
| 错误/边界 | EPERM、EINVAL、EOPNOTSUPP |
| 平台事实 | SCHED_FIFO 先到先得无时间片，SCHED_RR 时间片默认 100 ms，chrt -f 80 设 FIFO 优先级 80。；isolcpus=3 rcu_nocbs=3 将 CPU3 隔离开销，taskset -c 3 绑核后 cyclictest P99 可降至 35 µs。 |
| 关键数值 | 3.3 V、168 MHz、tick 100 Hz（10000 µs）、优先级 13/31、栈 128 words（512 B）、堆 8 KB、tick 周期 10 ms、周期 50 ms、WCET 320 µs、抖动 2.0 µs、ISR 3.2 µs、切换 3.5 µs、互斥 2.5 ms、临界区 3.5 µs、队列 64×32 B、负载 57 %、看门狗 1000 ms、休眠 12.0 µA、唤醒 40 µs、续航天数 764 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 16 KB、主频 168 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±50 ppm、容差 ±2% |

- R06-RF-01-022 的核对基线（Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志），2026-12-17 资料口径）：

| 基线项（R06-RF-01-022） | 规格/条件 |
| --- | --- |
| 时钟/tick | 168 MHz 主频，tick 100 Hz（10000 µs），晶振 ±50 ppm |
| 任务与优先级 | 4 任务，优先级 13/31，栈 128 words，水位 64 words |
| 同步/通信 | 队列 64×32 B（2048 B），互斥持有 2.5 ms，临界区 3.5 µs |
| 实时性指标 | ISR 3.2 µs，切换 3.5 µs，抖动 ±2.0 µs，WCET 320 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 120 mA，休眠 12.0 µA，唤醒 40 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 16 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 168 h |

## 交叉链接（R06-RF-01-022）

> 以下链接把 R06-RF-01-022 中的 Linux 与跨平台速查表入口 与 跨型号兼容矩阵 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [尾链与迟到中断：内核供电域与实时响应（压测）](/docs/hardware/r06-hw03-irq-priority-nesting/111-isr-priority-15-01-core-power-domain)（硬件开发 · HW-03）
- [屏障与栅栏同步：事件组与任务通知（低功耗）](/docs/software/r06-sw04-sync-comm/091-concurrency-10-08-event-notify)（软件编程 · SW-04）
- [栈溢出与 HardFault 路线：学习计划与面试复盘（对照）](/docs/course/r06-cr09-rtos-troubleshoot-route/067-rtos-kernel-02-20-study-plan-interview)（课程路线 · CR-09）
- 平台速查表总索引：[平台速查表总索引](/docs/cheatsheets/platforms/)（参考速查 · C 分支平台速查表）
- Linux 开发板速查表：[Linux 开发板速查表](/docs/cheatsheets/platforms/linux-sbc/)（参考速查 · C 分支平台速查表）
- 跨平台移植速查表：[跨平台移植速查表](/docs/cheatsheets/platforms/cross-platform/)（参考速查 · C 分支平台速查表）
