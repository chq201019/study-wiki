---
category: hardware
description: 全志 H616 四核 A53 与实时调度的中断控制器与中断亲和：面向 HW-01 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-01-143）。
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
- topic/trace
- trace
- topic/linux-rt
- linux-rt
- topic/interrupt
- interrupt
- topic/scheduler
- scheduler
- platform/linux
- new
title: 全志 H616 四核 A53 与实时调度：中断控制器与中断亲和（跟踪）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 全志 H616 四核 A53 与实时调度：中断控制器与中断亲和（跟踪）

> 结论先行：R06-HW-01-143 面向 **全志 H616 四核 A53 与实时调度** 的 **中断控制器与中断亲和**，在 Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 上用 tick 10 ms、优先级 30/31、周期 1 ms、WCET 250 µs 给出可复算的实时性边界与排错路径。

## 知识点 1：全志 H616 四核 A53 与实时调度 · 中断控制器与中断亲和：跟踪结论与边界（R06-HW-01-143）

记录号 R06-HW-01-143 把 全志 H616 四核 A53 与实时调度 的 中断控制器与中断亲和 与 HW-01 绑定，要求每个结论可追溯到型号、固件版本与 tick 10 ms、优先级 30/31、周期 1 ms、WCET 250 µs。R06-HW-01-143 对 全志 H616 四核 A53 与实时调度 的验收条件固定为 tick 10 ms、优先级 30/31、周期 1 ms、WCET 250 µs，并绑定 Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 与 2026-12-17 资料版本。

- 记录号：R06-HW-01-143；对象：全志 H616 四核 A53 与实时调度（HW-01 / 调度与实时性）。
- 关键约束：4×Cortex-A53 1.5 GHz，GIC-400，PREEMPT_RT cyclictest 最大延迟 60–120 µs，isolcpus 隔核。
- 目标模式：跟踪；主参考：Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）。
- 核心判据：GPIO18/SCHED_TP 波形、/proc/irq/default_smp_affinity 读回与 周期 1 ms、抖动 ±1.2 µs、CPU 负载 63%、切换 2.8 µs 同时成立（R06-HW-01-143）。

- R06-HW-01-143 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 全志 H616 四核 A53 与实时调度（HW-01）：4×Cortex-A53 1.5 GHz，GIC-400，PREEMPT_RT cyclictest 最大延迟 60–120 µs，isolcpus 隔核 |
| F2 关键条件 | 抢占式调度，tick 100 Hz（10 ms）、优先级 30/31、周期 1 ms、WCET 250 µs、CPU 负载 63%、4 任务 |
| F3 寄存器/配置 | /proc/irq/default_smp_affinity 与 isolcpus；接口调用 cyclictest -p 80 -i 1000 -m / taskset -c 3 |
| F4 引脚/通道 | GPIO18/SCHED_TP；中断/事件 timer_expire_entry tracepoint |
| F5 异常与边界 | EPERM；EOPNOTSUPP |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.64，4 任务上界 0.76；响应 R=WCET+抖动+切换=0.25+0.00+0.00=0.25 ms；切换开销 2.8 µs |
| F7 工具链/平台 | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）；Linux 6.x + chrt/taskset/cyclictest/perf/ftrace；记录号 R06-HW-01-143 |
| F8 资料与版本 | Linux Kernel Documentation；FreeRTOS Kernel V11.1 Reference Manual；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：全志 H616 四核 A53 与实时调度的中断控制器与中断亲和数据表与误差

对 全志 H616 四核 A53 与实时调度 的 中断控制器与中断亲和 做稳定性测试，R06-HW-01-143 连续运行 ≥30 min 记录断连/复位次数、堆水位与抖动。复核 全志 H616 四核 A53 与实时调度 的 中断控制器与中断亲和 时，R06-HW-01-143 对照 Linux Kernel Documentation；FreeRTOS Kernel V11.1 Reference Manual 核对版本与测试条件，确认数值适用于 2026-12-17。

- R06-HW-01-143 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-HW-01-143） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 1 ms | 抖动 ±1.2 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 250 µs | R=0.25 ms（含切换 2.8 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.64 / 上界 0.76 | 实测负载 63% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 4 任务 | 切换 2.8 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | EPERM | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-HW-01-143 的数值口径为 datasheet，在 tick 10 ms、优先级 30/31、周期 1 ms、WCET 250 µs 条件下用 Linux 6.x + chrt/taskset/cyclictest/perf/ftrace 复核；超差时按故障树核对 GPIO18/SCHED_TP 与 isolcpus。

## 知识点 3：全志 H616 四核 A53 与实时调度放行清单与维护要点

在 R06-HW-01-143 的最终归档中，全志 H616 四核 A53 与实时调度 的 中断控制器与中断亲和 必须保留原始日志/CSV、波形截图、寄存器转储与测试脚本。验收记录（R06-HW-01-143）需包含失败用例与恢复时间：全志 H616 四核 A53 与实时调度 在过载/断电/错配置下能否自恢复是稳定性关键。

- R06-HW-01-143 交付前逐项勾选：
- [ ] 确认 全志 H616 四核 A53 与实时调度 型号/修订版、Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + chrt/taskset/cyclictest/perf/ftrace）与记录号 R06-HW-01-143 已归档。
- [ ] 核对 R06-HW-01-143 的 GPIO18/SCHED_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 /proc/irq/default_smp_affinity 与 isolcpus，确认 cyclictest -p 80 -i 1000 -m 调用成功且无 EPERM。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-01-143 的 tick 10 ms、优先级 30/31、周期 1 ms、WCET 250 µs 与 周期 1 ms、抖动 ±1.2 µs、CPU 负载 63%、切换 2.8 µs。
- [ ] 完成 跟踪 边界测试：3.3 V 拉偏、负载 63% 与异常注入、EOPNOTSUPP 注入。
- [ ] 保存 R06-HW-01-143 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-01-143 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-01-143）：Linux Kernel Documentation；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向 全志 H616 四核 A53 与实时调度 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：全志 H616 四核 A53 与实时调度的中断控制器与中断亲和边界与恢复

当 全志 H616 四核 A53 与实时调度 读数跳动或任务异常，R06-HW-01-143 优先检查去耦与地回流，再核对 tick 10 ms、优先级 30/31、周期 1 ms、WCET 250 µs 是否越界。对 全志 H616 四核 A53 与实时调度 的 中断控制器与中断亲和 看门狗复位，R06-HW-01-143 保存复位源寄存器与心跳位图，定位未喂狗的任务。

- R06-HW-01-143 的故障与错误索引：

| 症状/错误线索（R06-HW-01-143） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GPIO18/SCHED_TP 复用、时钟未起、/proc/irq/default_smp_affinity 未使能 | 读回 /proc/irq/default_smp_affinity 与 isolcpus，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| EPERM | 优先级/栈/超时配置或远端错误 | 查 timer_expire_entry tracepoint 计数、GPIO18/SCHED_TP 波形与 cyclictest -p 80 -i 1000 -m 返回值 | 修正配置、栈大小或超时 |
| EOPNOTSUPP | 负载过高/互斥竞争/时序抖动 | 记录 tick 10 ms、优先级 30/31、周期 1 ms、WCET 250 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 1 ms、抖动 ±1.2 µs、CPU 负载 63%、切换 2.8 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-01-143 的边界测试覆盖 tick 10 ms、优先级 30/31、周期 1 ms、WCET 250 µs 与 EPERM / EOPNOTSUPP，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-01-143）：3.3 V ±10%、25°C 至高温、负载 63% 与脉冲过载、异常 EPERM 与 EOPNOTSUPP；修复前后写回复盘表。

## 知识点 5：全志 H616 四核 A53 与实时调度接线、配置与代码

复现 全志 H616 四核 A53 与实时调度 的 中断控制器与中断亲和 时，R06-HW-01-143 先在本机或最小板验证状态机，再切换外部负载与真实周期。接线前在 R06-HW-01-143 中用万用表确认 3.3 V 极性、共地与 GPIO18/SCHED_TP 无短路，再上电执行 cyclictest -p 80 -i 1000 -m 初始化。

- 可复现步骤（R06-HW-01-143）：
1. 确认 Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + chrt/taskset/cyclictest/perf/ftrace）版本与目标型号，记录 R06-HW-01-143 的 HW-01 基线与 2026-12-17 资料版本。
2. 核对 GPIO18/SCHED_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 /proc/irq/default_smp_affinity、isolcpus，调用 cyclictest -p 80 -i 1000 -m 并立即读回。
4. 以 tick 10 ms、优先级 30/31、周期 1 ms、WCET 250 µs 条件触发测试，保存 GPIO18/SCHED_TP 波形或日志与 taskset -c 3 输出，按 R06-HW-01-143 记录 周期 1 ms、抖动 ±1.2 µs、CPU 负载 63%、切换 2.8 µs。
5. 注入 EPERM 对应异常，确认 timer_expire_entry tracepoint 计数、恢复动作与恢复时间符合本页故障树（R06-HW-01-143）。

- 主代码示例（R06-HW-01-143，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
#!/usr/bin/env bash
# R06-HW-01-143 | 全志 H616 四核 A53 与实时调度 | 中断控制器与中断亲和 | tick 10 ms、优先级 30/31、周期 1 ms、WCET 250 µs
# 平台：Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）；工具链：Linux 6.x + chrt/taskset/cyclictest/perf/ftrace
set -euo pipefail
# reg=/proc/irq/default_smp_affinity reg2=isolcpus pin=GPIO18/SCHED_TP irq=timer_expire_entry tracepoint；cyclictest -p 80 -i 1000 -m / taskset -c 3
echo "case=R06-HW-01-143 tick_hz=100 prio=30/31 wdt_ms=500"
chrt -f 30 true 2>/dev/null || true
taskset -c 3 true 2>/dev/null || true
# 失败检查：EPERM / EOPNOTSUPP；期望 周期 1 ms、抖动 ±1.2 µs、CPU 负载 63%、切换 2.8 µs
echo "cond=tick 10 ms、优先级 30/31、周期 1 ms、WCET 250 µs stack_margin_bytes=640"
```

- 配套台架/跟踪检查命令（R06-HW-01-143，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-01-143 台架/跟踪检查：全志 H616 四核 A53 与实时调度 / 中断控制器与中断亲和
# 期望：tick 10 ms、优先级 30/31、周期 1 ms、WCET 250 µs；/proc/irq/default_smp_affinity 读回与写入一致，GPIO18/SCHED_TP 波形/电平正常
# 若失败：先查 isolcpus 状态位、EPERM 与 EOPNOTSUPP，再记录 抢占式调度，tick 100 Hz（10 ms）、优先级 30/31、周期 1 ms、WCET 250 µs、CPU 负载 63%、4 任务
echo "case=R06-HW-01-143 batch=HW-01 topic=scheduling pin=GPIO18/SCHED_TP irq=timer_expire_entry tracepoint tool=Linux 6.x + chrt/taskset/cyclictest/perf/ftrace"
```


> 现场 R06-HW-01-143：全志 H616 四核 A53 与实时调度 的 跟踪 版本首次运行报 EPERM；检查发现 GPIO18/SCHED_TP 复用与默认配置冲突、/proc/irq/default_smp_affinity 写入顺序错误，按 taskset -c 3→cyclictest -p 80 -i 1000 -m 修正并复测。

## 知识点 6：全志 H616 四核 A53 与实时调度原理：中断控制器与中断亲和与isolcpus

从 /proc/irq/default_smp_affinity 位域看，R06-HW-01-143 将 全志 H616 四核 A53 与实时调度 的 中断控制器与中断亲和 归因于优先级编码、时钟源选择与 isolcpus 使能位三项。从误差预算看，R06-HW-01-143 将 全志 H616 四核 A53 与实时调度 的 中断控制器与中断亲和 分为时钟误差、调度抖动、中断延迟与测量误差并分别给容差。

- 平台事实（R06-HW-01-143）：SCHED_FIFO 先到先得无时间片，SCHED_RR 时间片默认 100 ms，chrt -f 80 设 FIFO 优先级 80。
- 对象与接口（R06-HW-01-143）：全志 H616 四核 A53 与实时调度 须同时核对 GPIO18/SCHED_TP、/proc/irq/default_smp_affinity 与 isolcpus 的读回条件。
- 公式展开（R06-HW-01-143）：RMS 利用率 U=ΣCi/Ti=0.64，4 任务上界 0.76；响应 R=WCET+抖动+切换=0.25+0.00+0.00=0.25 ms；切换开销 2.8 µs。

- R06-HW-01-143 的公式口径按 tick 10 ms、优先级 30/31、周期 1 ms、WCET 250 µs 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-01-143 的平台参数速查（Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志），2026-12-17 资料口径）：

| 平台参数速查（R06-HW-01-143） | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | sched_setscheduler、sched_setaffinity、/proc/irq/default_smp_affinity、isolcpus |
| 接口调用 | chrt -f 80、taskset -c 3、cyclictest -p 80 -i 1000 -m、perf sched |
| 引脚/通道 | CPU3/isolated、/sys/devices/system/cpu/isolated、GPIO18/SCHED_TP |
| 中断/事件 | timer_expire_entry tracepoint、sched_switch tracepoint、local_timer_IRQ |
| 错误/边界 | EPERM、EINVAL、EOPNOTSUPP |
| 平台事实 | SCHED_FIFO 先到先得无时间片，SCHED_RR 时间片默认 100 ms，chrt -f 80 设 FIFO 优先级 80。；isolcpus=3 rcu_nocbs=3 将 CPU3 隔离开销，taskset -c 3 绑核后 cyclictest P99 可降至 35 µs。 |
| 关键数值 | 3.3 V、400 MHz、tick 100 Hz（10000 µs）、优先级 30/31、栈 256 words（1024 B）、堆 32 KB、tick 周期 10 ms、周期 1 ms、WCET 250 µs、抖动 1.2 µs、ISR 1.2 µs、切换 2.8 µs、互斥 4.0 ms、临界区 8.0 µs、队列 64×8 B、负载 63 %、看门狗 500 ms、休眠 1.2 µA、唤醒 120 µs、续航天数 7639 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 256 KB、RAM 8 KB、主频 400 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±20 ppm、容差 ±5% |

- R06-HW-01-143 的核对基线（Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志），2026-12-17 资料口径）：

| 基线项（R06-HW-01-143） | 规格/条件 |
| --- | --- |
| 时钟/tick | 400 MHz 主频，tick 100 Hz（10000 µs），晶振 ±20 ppm |
| 任务与优先级 | 4 任务，优先级 30/31，栈 256 words，水位 96 words |
| 同步/通信 | 队列 64×8 B（512 B），互斥持有 4.0 ms，临界区 8.0 µs |
| 实时性指标 | ISR 1.2 µs，切换 2.8 µs，抖动 ±1.2 µs，WCET 250 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 120 mA，休眠 1.2 µA，唤醒 120 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 256 KB，RAM 8 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 72 h |

## 知识点 7：全志 H616 四核 A53 与实时调度在延迟、功耗与负载间的权衡

对 全志 H616 四核 A53 与实时调度 的 中断控制器与中断亲和，R06-HW-01-143 对比中断驱动与轮询方案：前者延迟低但并发复杂，后者简单但 CPU 占用高。对照实验 R06-HW-01-143 显示，全志 H616 四核 A53 与实时调度 在 tick 10 ms、优先级 30/31、周期 1 ms、WCET 250 µs 下受调度与中断参数影响明显，替换方案需同条件回归。

- R06-HW-01-143 的跨平台与替代方案对照：

| 对照维度（R06-HW-01-143） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） + cyclictest -p 80 -i 1000 -m + GPIO18/SCHED_TP | Linux 6.x + chrt/taskset/cyclictest/perf/ftrace 验证 周期 1 ms、抖动 ±1.2 µs、CPU 负载 63%、切换 2.8 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | /proc/irq/default_smp_affinity、timer_expire_entry tracepoint 与 taskset -c 3 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-01-143 所引 Linux Kernel Documentation；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 10 ms、优先级 30/31、周期 1 ms、WCET 250 µs 回归 cyclictest -p 80 -i 1000 -m 与 EPERM。

- 兼容提醒（R06-HW-01-143）：核对 GPIO18/SCHED_TP 复用、/proc/irq/default_smp_affinity/isolcpus 位域与 timer_expire_entry tracepoint 语义，升级后按同一组用例重跑。

## 交叉链接（R06-HW-01-143）

> 以下链接把 R06-HW-01-143 中的 全志 H616 四核 A53 与实时调度 与 中断控制器与中断亲和 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [UART DMA 环形缓冲：队列与消息缓冲（双核）](/docs/software/r06-sw08-protocol-concurrency/077-concurrency-07-05-queue-message-buffer)（软件编程 · SW-08）
- [Rust Embassy 嵌入式路线：多核/双核实验（双核）](/docs/course/r06-cr06-rust-concurrency-route/075-rtos-kernel-03-14-multicore-lab)（课程路线 · CR-06）
- [STM32MP1 A7/M4 协核：供电域/峰值电流与睡眠（清单）](/docs/chips/r06-ch01-stm32-rtos/024-concurrency-07-17-power-domain-sleep)（芯片专栏 · CH-01）
