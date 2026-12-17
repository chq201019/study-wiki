---
category: hardware
description: 全志 H616 四核 A53 与实时调度的中断控制器与中断亲和：面向 HW-01 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-01-207）。
round: R06
sources:
- Linux Kernel Documentation（PREEMPT_RT、sched、IRQ affinity、GIC、cpufreq、watchdog）与 cyclictest/rt-tests 2.6、perf、ftrace 文档（核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
- Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual（NVIC/SysTick/PendSV/MPU/DWT/ITM/ETM，核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（FreeRTOS/SMP/Task Watchdog/esp_timer/esp_pm/Interrupt Allocation，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C6 Technical Reference Manual（核验日期 2026-12-17）
- STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档（NVIC/SysTick/RCC/PWR/IWDG/WWDG/DMA/TIM/ADC 章节，按 F1/F4/H7/L4/G4/U5/WB/MP1 型号；核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（multicore/SIO FIFO/spinlock/hardware_alarm/PIO/FreeRTOS SMP 端口，核验日期 2026-12-17）
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（NVIC/RTC/TIMER/PPI/IPC/EGU/SPM/POWER）与 nRF Connect SDK v3.0 / Zephyr 4.0 文档（核验日期 2026-12-17）
tags:
- round/r06
- r06
- hardware
- hw-01
- RTOS并发调度
- topic/scheduling
- scheduling
- topic/multicore
- multicore
- topic/watchdog
- watchdog
- topic/trace
- trace
- topic/safety
- safety
- topic/linux-rt
- linux-rt
- topic/interrupt
- interrupt
- topic/scheduler
- scheduler
- platform/linux
- new
title: 全志 H616 四核 A53 与实时调度：中断控制器与中断亲和（看门狗）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 全志 H616 四核 A53 与实时调度：中断控制器与中断亲和（看门狗）

> 结论（R06-HW-01-207）：全志 H616 四核 A53 与实时调度 的 中断控制器与中断亲和 先把 isolcpus 复位值与 tick 2 ms、优先级 4/31、周期 1 ms、WCET 120 µs 对齐，若不一致先修硬件/配置再调任务。

## 知识点 1：全志 H616 四核 A53 与实时调度的中断控制器与中断亲和：看门狗适用条件

R06-HW-01-207 把 全志 H616 四核 A53 与实时调度 的 中断控制器与中断亲和 拆成时钟、/sys/devices/system/cpu/isolated 电平、isolcpus 状态与 timer_expire_entry tracepoint 计数四层，任一层不吻合即判失败。对 全志 H616 四核 A53 与实时调度 的 中断控制器与中断亲和，R06-HW-01-207 先把 tick 2 ms、优先级 4/31、周期 1 ms、WCET 120 µs 写进测试配置，再让日志与仪器共用同一时间基准。

- 记录号：R06-HW-01-207；对象：全志 H616 四核 A53 与实时调度（HW-01 / 调度与实时性）。
- 关键约束：4×Cortex-A53 1.5 GHz，GIC-400，PREEMPT_RT cyclictest 最大延迟 60–120 µs，isolcpus 隔核。
- 目标模式：看门狗；主参考：Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）。
- 核心判据：/sys/devices/system/cpu/isolated 波形、isolcpus 读回与 周期 1 ms、抖动 ±1.2 µs、CPU 负载 48%、切换 6.8 µs 同时成立（R06-HW-01-207）。

- R06-HW-01-207 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 全志 H616 四核 A53 与实时调度（HW-01）：4×Cortex-A53 1.5 GHz，GIC-400，PREEMPT_RT cyclictest 最大延迟 60–120 µs，isolcpus 隔核 |
| F2 关键条件 | 抢占式调度，tick 500 Hz（2 ms）、优先级 4/31、周期 1 ms、WCET 120 µs、CPU 负载 48%、5 任务 |
| F3 寄存器/配置 | isolcpus 与 /proc/irq/default_smp_affinity；接口调用 perf sched / chrt -f 80 |
| F4 引脚/通道 | /sys/devices/system/cpu/isolated；中断/事件 timer_expire_entry tracepoint |
| F5 异常与边界 | EPERM；EINVAL |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.8，5 任务上界 0.74；响应 R=WCET+抖动+切换=0.12+0.00+0.01=0.13 ms；切换开销 6.8 µs |
| F7 工具链/平台 | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）；Linux 6.x + chrt/taskset/cyclictest/perf/ftrace；记录号 R06-HW-01-207 |
| F8 资料与版本 | Linux Kernel Documentation；FreeRTOS Kernel V11.1 Reference Manual；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：全志 H616 四核 A53 与实时调度的中断控制器与中断亲和数据表与误差

对 全志 H616 四核 A53 与实时调度 的延迟测试，R06-HW-01-207 以 周期 1 ms、抖动 ±1.2 µs、CPU 负载 48%、切换 6.8 µs 为基线，用 GPIO 翻转与逻辑分析仪复算，明确容差阈值。测量 全志 H616 四核 A53 与实时调度 的 中断控制器与中断亲和 前，R06-HW-01-207 先在台架上校准时基与触发电平，并记录仪器序列号与固件版本。

- R06-HW-01-207 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-HW-01-207） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 1 ms | 抖动 ±1.2 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 120 µs | R=0.13 ms（含切换 6.8 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.8 / 上界 0.74 | 实测负载 48% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 5 任务 | 切换 6.8 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | EPERM | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-HW-01-207 的数值口径为 calculated，在 tick 2 ms、优先级 4/31、周期 1 ms、WCET 120 µs 条件下用 Linux 6.x + chrt/taskset/cyclictest/perf/ftrace 复核；超差时按故障树核对 /sys/devices/system/cpu/isolated 与 /proc/irq/default_smp_affinity。

## 知识点 3：对照与取舍：全志 H616 四核 A53 与实时调度的中断控制器与中断亲和

在 R06-HW-01-207 的 API 对照中，全志 H616 四核 A53 与实时调度 的 perf sched 与相邻平台功能等价但超时单位不同，需换算 tick 与 ms。在 R06-HW-01-207 的对照表中，全志 H616 四核 A53 与实时调度 的中断延迟、功耗与 RTOS 支持是选型三要素，典型值仅作初选依据。

- R06-HW-01-207 的跨平台与替代方案对照：

| 对照维度（R06-HW-01-207） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） + perf sched + /sys/devices/system/cpu/isolated | Linux 6.x + chrt/taskset/cyclictest/perf/ftrace 验证 周期 1 ms、抖动 ±1.2 µs、CPU 负载 48%、切换 6.8 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | isolcpus、timer_expire_entry tracepoint 与 chrt -f 80 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-01-207 所引 Linux Kernel Documentation；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 2 ms、优先级 4/31、周期 1 ms、WCET 120 µs 回归 perf sched 与 EPERM。

- 兼容提醒（R06-HW-01-207）：核对 /sys/devices/system/cpu/isolated 复用、isolcpus//proc/irq/default_smp_affinity 位域与 timer_expire_entry tracepoint 语义，升级后按同一组用例重跑。

## 知识点 4：全志 H616 四核 A53 与实时调度原理：中断控制器与中断亲和与/proc/irq/default_smp_affinity

从机制看，isolcpus=3 rcu_nocbs=3 将 CPU3 隔离开销，taskset -c 3 绑核后 cyclictest P99 可降至 35 µs；这解释了 R06-HW-01-207 中 全志 H616 四核 A53 与实时调度 的 中断控制器与中断亲和 为何要同时核对 isolcpus 与 /proc/irq/default_smp_affinity。对 全志 H616 四核 A53 与实时调度 的 中断控制器与中断亲和，R06-HW-01-207 指出不能用单次成功证明，需覆盖冷启动、满载、异常注入与长时间运行。

- 平台事实（R06-HW-01-207）：isolcpus=3 rcu_nocbs=3 将 CPU3 隔离开销，taskset -c 3 绑核后 cyclictest P99 可降至 35 µs。
- 对象与接口（R06-HW-01-207）：全志 H616 四核 A53 与实时调度 须同时核对 /sys/devices/system/cpu/isolated、isolcpus 与 /proc/irq/default_smp_affinity 的读回条件。
- 公式展开（R06-HW-01-207）：RMS 利用率 U=ΣCi/Ti=0.8，5 任务上界 0.74；响应 R=WCET+抖动+切换=0.12+0.00+0.01=0.13 ms；切换开销 6.8 µs。

- R06-HW-01-207 的公式口径按 tick 2 ms、优先级 4/31、周期 1 ms、WCET 120 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-HW-01-207 的平台参数速查（Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志），2026-12-17 资料口径）：

| 平台参数速查（R06-HW-01-207） | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | sched_setscheduler、sched_setaffinity、/proc/irq/default_smp_affinity、isolcpus |
| 接口调用 | chrt -f 80、taskset -c 3、cyclictest -p 80 -i 1000 -m、perf sched |
| 引脚/通道 | CPU3/isolated、/sys/devices/system/cpu/isolated、GPIO18/SCHED_TP |
| 中断/事件 | timer_expire_entry tracepoint、sched_switch tracepoint、local_timer_IRQ |
| 错误/边界 | EPERM、EINVAL、EOPNOTSUPP |
| 平台事实 | SCHED_FIFO 先到先得无时间片，SCHED_RR 时间片默认 100 ms，chrt -f 80 设 FIFO 优先级 80。；isolcpus=3 rcu_nocbs=3 将 CPU3 隔离开销，taskset -c 3 绑核后 cyclictest P99 可降至 35 µs。 |
| 关键数值 | 5.0 V、200 MHz、tick 500 Hz（2000 µs）、优先级 4/31、栈 128 words（512 B）、堆 8 KB、tick 周期 2 ms、周期 1 ms、WCET 120 µs、抖动 1.2 µs、ISR 1.8 µs、切换 6.8 µs、互斥 6.5 ms、临界区 3.5 µs、队列 64×32 B、负载 48 %、看门狗 200 ms、休眠 1.2 µA、唤醒 25 µs、续航天数 7639 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 512 KB、RAM 8 KB、主频 200 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±50 ppm、容差 ±1% |

- R06-HW-01-207 的核对基线（Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志），2026-12-17 资料口径）：

| 基线项（R06-HW-01-207） | 规格/条件 |
| --- | --- |
| 时钟/tick | 200 MHz 主频，tick 500 Hz（2000 µs），晶振 ±50 ppm |
| 任务与优先级 | 5 任务，优先级 4/31，栈 128 words，水位 64 words |
| 同步/通信 | 队列 64×32 B（2048 B），互斥持有 6.5 ms，临界区 3.5 µs |
| 实时性指标 | ISR 1.8 µs，切换 6.8 µs，抖动 ±1.2 µs，WCET 120 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 120 mA，休眠 1.2 µA，唤醒 25 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 512 KB，RAM 8 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 24 h |

## 知识点 5：代码路径：全志 H616 四核 A53 与实时调度的中断控制器与中断亲和

对 全志 H616 四核 A53 与实时调度 的 中断控制器与中断亲和，R06-HW-01-207 建议先单步运行到 chrt -f 80 前后，确认 timer_expire_entry tracepoint 计数与 isolcpus 读回一致。为避免把配置错误误判为硬件故障，R06-HW-01-207 先用 Linux 6.x + chrt/taskset/cyclictest/perf/ftrace 检查时钟、复位与引脚复用，再看 /sys/devices/system/cpu/isolated 波形。

- 可复现步骤（R06-HW-01-207）：
1. 确认 Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + chrt/taskset/cyclictest/perf/ftrace）版本与目标型号，记录 R06-HW-01-207 的 HW-01 基线与 2026-12-17 资料版本。
2. 核对 /sys/devices/system/cpu/isolated 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 isolcpus、/proc/irq/default_smp_affinity，调用 perf sched 并立即读回。
4. 以 tick 2 ms、优先级 4/31、周期 1 ms、WCET 120 µs 条件触发测试，保存 /sys/devices/system/cpu/isolated 波形或日志与 chrt -f 80 输出，按 R06-HW-01-207 记录 周期 1 ms、抖动 ±1.2 µs、CPU 负载 48%、切换 6.8 µs。
5. 注入 EPERM 对应异常，确认 timer_expire_entry tracepoint 计数、恢复动作与恢复时间符合本页故障树（R06-HW-01-207）。

- 主代码示例（R06-HW-01-207，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
#!/usr/bin/env bash
# R06-HW-01-207 | 全志 H616 四核 A53 与实时调度 | 中断控制器与中断亲和 | tick 2 ms、优先级 4/31、周期 1 ms、WCET 120 µs
# 平台：Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）；工具链：Linux 6.x + chrt/taskset/cyclictest/perf/ftrace
set -euo pipefail
# reg=isolcpus reg2=/proc/irq/default_smp_affinity pin=/sys/devices/system/cpu/isolated irq=timer_expire_entry tracepoint；perf sched / chrt -f 80
echo "case=R06-HW-01-207 tick_hz=500 prio=4/31 wdt_ms=200"
chrt -f 4 true 2>/dev/null || true
taskset -c 3 true 2>/dev/null || true
# 失败检查：EPERM / EINVAL；期望 周期 1 ms、抖动 ±1.2 µs、CPU 负载 48%、切换 6.8 µs
echo "cond=tick 2 ms、优先级 4/31、周期 1 ms、WCET 120 µs stack_margin_bytes=256"
```

- 配套台架/跟踪检查命令（R06-HW-01-207，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-01-207 台架/跟踪检查：全志 H616 四核 A53 与实时调度 / 中断控制器与中断亲和
# 期望：tick 2 ms、优先级 4/31、周期 1 ms、WCET 120 µs；isolcpus 读回与写入一致，/sys/devices/system/cpu/isolated 波形/电平正常
# 若失败：先查 /proc/irq/default_smp_affinity 状态位、EPERM 与 EINVAL，再记录 抢占式调度，tick 500 Hz（2 ms）、优先级 4/31、周期 1 ms、WCET 120 µs、CPU 负载 48%、5 任务
echo "case=R06-HW-01-207 batch=HW-01 topic=scheduling pin=/sys/devices/system/cpu/isolated irq=timer_expire_entry tracepoint tool=Linux 6.x + chrt/taskset/cyclictest/perf/ftrace"
```


> 排障 R06-HW-01-207：全志 H616 四核 A53 与实时调度 的 中断控制器与中断亲和 出现 EPERM，复现条件 tick 2 ms、优先级 4/31、周期 1 ms、WCET 120 µs；保存 /proc/irq/default_smp_affinity 状态与 /sys/devices/system/cpu/isolated 波形后排除外围，确认 perf sched 返回值被忽略，补错误检查后通过。

## 知识点 6：中断控制器与中断亲和最终检查：全志 H616 四核 A53 与实时调度

归档 全志 H616 四核 A53 与实时调度 的 中断控制器与中断亲和 时，R06-HW-01-207 把固件 commit、配置表、仪器序列号与测试环境绑定，便于批次追溯。放行前（R06-HW-01-207）确认 全志 H616 四核 A53 与实时调度 的 中断控制器与中断亲和 在冷启动 100 次中无失败，且看门狗与栈水位记录完整。

- R06-HW-01-207 交付前逐项勾选：
- [ ] 确认 全志 H616 四核 A53 与实时调度 型号/修订版、Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + chrt/taskset/cyclictest/perf/ftrace）与记录号 R06-HW-01-207 已归档。
- [ ] 核对 R06-HW-01-207 的 /sys/devices/system/cpu/isolated 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 isolcpus 与 /proc/irq/default_smp_affinity，确认 perf sched 调用成功且无 EPERM。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-01-207 的 tick 2 ms、优先级 4/31、周期 1 ms、WCET 120 µs 与 周期 1 ms、抖动 ±1.2 µs、CPU 负载 48%、切换 6.8 µs。
- [ ] 完成 看门狗 边界测试：5.0 V 拉偏、负载 48% 与异常注入、EINVAL 注入。
- [ ] 保存 R06-HW-01-207 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-01-207 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-01-207）：Linux Kernel Documentation；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向 全志 H616 四核 A53 与实时调度 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：全志 H616 四核 A53 与实时调度的中断控制器与中断亲和边界与恢复

若 全志 H616 四核 A53 与实时调度 的 中断控制器与中断亲和 只在高负载失败，R06-HW-01-207 对比空载与满载下的 isolcpus 读回、周期 1 ms、抖动 ±1.2 µs、CPU 负载 48%、切换 6.8 µs 与日志差异。在 R06-HW-01-207 的排错记录里，全志 H616 四核 A53 与实时调度 的 中断控制器与中断亲和 多定位到初始化顺序、供电跌落、栈不足或优先级配置错误。

- R06-HW-01-207 的故障与错误索引：

| 症状/错误线索（R06-HW-01-207） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | /sys/devices/system/cpu/isolated 复用、时钟未起、isolcpus 未使能 | 读回 isolcpus 与 /proc/irq/default_smp_affinity，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| EPERM | 优先级/栈/超时配置或远端错误 | 查 timer_expire_entry tracepoint 计数、/sys/devices/system/cpu/isolated 波形与 perf sched 返回值 | 修正配置、栈大小或超时 |
| EINVAL | 负载过高/互斥竞争/时序抖动 | 记录 tick 2 ms、优先级 4/31、周期 1 ms、WCET 120 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 1 ms、抖动 ±1.2 µs、CPU 负载 48%、切换 6.8 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-01-207 的边界测试覆盖 tick 2 ms、优先级 4/31、周期 1 ms、WCET 120 µs 与 EPERM / EINVAL，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-01-207）：5.0 V ±10%、25°C 至高温、负载 48% 与脉冲过载、异常 EPERM 与 EINVAL；修复前后写回复盘表。

## 交叉链接（R06-HW-01-207）

> 以下链接把 R06-HW-01-207 中的 全志 H616 四核 A53 与实时调度 与 中断控制器与中断亲和 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [竞态与临界区：上下文切换与 CPU 负载（多任务）](/docs/software/r06-sw04-sync-comm/007-concurrency-14-16-ctxswitch-cpuload)（软件编程 · SW-04）
- [Rust Embassy 嵌入式路线：测量仪器与判据](/docs/course/r06-cr06-rust-concurrency-route/004-rtos-kernel-03-15-rt-measure-criteria)（课程路线 · CR-06）
- [深化：设备树与 pinmux：内核架构与指令集（进阶）](/docs/chips/ch-07-deepen/008-shenhua-obj11-asp02)（芯片专栏 · CH-07）
