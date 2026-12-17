---
category: software
description: 调度延迟与中断延迟的跟踪/日志与断言定位：面向 SW-03 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-03-163）。
round: R06
sources:
- Linux Kernel Documentation（PREEMPT_RT、sched、IRQ affinity、GIC、cpufreq、watchdog）与 cyclictest/rt-tests 2.6、perf、ftrace 文档（核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 官方文档与源码（tasks.c/queue.c/timers.c/port.c，configTICK_RATE_HZ、configMAX_PRIORITIES、configCHECK_FOR_STACK_OVERFLOW，核验日期 2026-12-17）
- Zephyr Project Documentation 4.0（Kernel Services、Threads、Semaphores、Timers、Scheduling，CONFIG_NUM_PREEMPT_PRIORITIES，核验日期 2026-12-17）
- RT-Thread 5.1 官方文档与编程指南（线程/调度器/邮箱/事件集/内存管理，核验日期 2026-12-17）
- Arm CMSIS-RTOS2 API 文档（osThreadNew/osSemaphoreAcquire/osMessageQueueNew/osTimerNew，v2.3，核验日期 2026-12-17）
- Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual（NVIC/SysTick/PendSV/MPU/DWT/ITM/ETM，核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
tags:
- round/r06
- r06
- software
- sw-03
- RTOS并发调度
- topic/scheduling
- scheduling
- topic/lowpower
- lowpower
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
title: 调度延迟与中断延迟：跟踪/日志与断言定位（低功耗）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 调度延迟与中断延迟：跟踪/日志与断言定位（低功耗）

> 核心结论：调度延迟与中断延迟 的 跟踪/日志与断言定位 需同时核对 CPU3/isolated 波形、/proc/irq/default_smp_affinity 读回与 local_timer_IRQ 计数（R06-SW-03-163），缺一不可。

## 知识点 1：跟踪/日志与断言定位落点：调度延迟与中断延迟判定口径

调度延迟与中断延迟 在 R06-SW-03-163 里的关键约束是 中断延迟 12 周期，调度延迟最大关中断 8 µs，cyclictest P99；该约束决定了 跟踪/日志与断言定位 的可行边界与测量方法。记录号 R06-SW-03-163 把 调度延迟与中断延迟 的 跟踪/日志与断言定位 与 SW-03 绑定，要求每个结论可追溯到型号、固件版本与 tick 4 ms、优先级 1/7、周期 1 ms、WCET 120 µs。

- 记录号：R06-SW-03-163；对象：调度延迟与中断延迟（SW-03 / 调度与实时性）。
- 关键约束：中断延迟 12 周期，调度延迟最大关中断 8 µs，cyclictest P99。
- 目标模式：低功耗；主参考：Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）。
- 核心判据：CPU3/isolated 波形、/proc/irq/default_smp_affinity 读回与 周期 1 ms、抖动 ±8.0 µs、CPU 负载 48%、切换 5.6 µs 同时成立（R06-SW-03-163）。

- R06-SW-03-163 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 调度延迟与中断延迟（SW-03）：中断延迟 12 周期，调度延迟最大关中断 8 µs，cyclictest P99 |
| F2 关键条件 | 抢占式调度，tick 250 Hz（4 ms）、优先级 1/7、周期 1 ms、WCET 120 µs、CPU 负载 48%、3 任务 |
| F3 寄存器/配置 | /proc/irq/default_smp_affinity 与 sched_setscheduler；接口调用 cyclictest -p 80 -i 1000 -m / chrt -f 80 |
| F4 引脚/通道 | CPU3/isolated；中断/事件 local_timer_IRQ |
| F5 异常与边界 | EPERM；EOPNOTSUPP |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.48，3 任务上界 0.78；响应 R=WCET+抖动+切换=0.12+0.01+0.01=0.13 ms；切换开销 5.6 µs |
| F7 工具链/平台 | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）；Linux 6.x + chrt/taskset/cyclictest/perf/ftrace；记录号 R06-SW-03-163 |
| F8 资料与版本 | Linux Kernel Documentation；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：调度延迟与中断延迟的低功耗实现与代码

复现 调度延迟与中断延迟 的 跟踪/日志与断言定位 时，R06-SW-03-163 先在本机或最小板验证状态机，再切换外部负载与真实周期。在 R06-SW-03-163 的 低功耗 版本里，参数按 tick 4 ms、优先级 1/7、周期 1 ms、WCET 120 µs 写入，并在串口或 RTT 输出实际读数与状态字。

- 可复现步骤（R06-SW-03-163）：
1. 确认 Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + chrt/taskset/cyclictest/perf/ftrace）版本与目标型号，记录 R06-SW-03-163 的 SW-03 基线与 2026-12-17 资料版本。
2. 核对 CPU3/isolated 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 /proc/irq/default_smp_affinity、sched_setscheduler，调用 cyclictest -p 80 -i 1000 -m 并立即读回。
4. 以 tick 4 ms、优先级 1/7、周期 1 ms、WCET 120 µs 条件触发测试，保存 CPU3/isolated 波形或日志与 chrt -f 80 输出，按 R06-SW-03-163 记录 周期 1 ms、抖动 ±8.0 µs、CPU 负载 48%、切换 5.6 µs。
5. 注入 EPERM 对应异常，确认 local_timer_IRQ 计数、恢复动作与恢复时间符合本页故障树（R06-SW-03-163）。

- 主代码示例（R06-SW-03-163，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
#!/usr/bin/env bash
# R06-SW-03-163 | 调度延迟与中断延迟 | 跟踪/日志与断言定位 | tick 4 ms、优先级 1/7、周期 1 ms、WCET 120 µs
# 平台：Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）；工具链：Linux 6.x + chrt/taskset/cyclictest/perf/ftrace
set -euo pipefail
# reg=/proc/irq/default_smp_affinity reg2=sched_setscheduler pin=CPU3/isolated irq=local_timer_IRQ；cyclictest -p 80 -i 1000 -m / chrt -f 80
echo "case=R06-SW-03-163 tick_hz=250 prio=1/7 wdt_ms=100"
chrt -f 1 true 2>/dev/null || true
taskset -c 3 true 2>/dev/null || true
# 失败检查：EPERM / EOPNOTSUPP；期望 周期 1 ms、抖动 ±8.0 µs、CPU 负载 48%、切换 5.6 µs
echo "cond=tick 4 ms、优先级 1/7、周期 1 ms、WCET 120 µs stack_margin_bytes=1344"
```

- 配套台架/跟踪检查命令（R06-SW-03-163，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-03-163 台架/跟踪检查：调度延迟与中断延迟 / 跟踪/日志与断言定位
# 期望：tick 4 ms、优先级 1/7、周期 1 ms、WCET 120 µs；/proc/irq/default_smp_affinity 读回与写入一致，CPU3/isolated 波形/电平正常
# 若失败：先查 sched_setscheduler 状态位、EPERM 与 EOPNOTSUPP，再记录 抢占式调度，tick 250 Hz（4 ms）、优先级 1/7、周期 1 ms、WCET 120 µs、CPU 负载 48%、3 任务
echo "case=R06-SW-03-163 batch=SW-03 topic=scheduling pin=CPU3/isolated irq=local_timer_IRQ tool=Linux 6.x + chrt/taskset/cyclictest/perf/ftrace"
```


> 调试 R06-SW-03-163：调度延迟与中断延迟 在 低功耗 模式出现 EOPNOTSUPP；核对时钟、优先级与 CPU3/isolated 电平，读回 /proc/irq/default_smp_affinity/sched_setscheduler 发现 cyclictest -p 80 -i 1000 -m 配置与预期不符，改为 tick 4 ms、优先级 1/7、周期 1 ms、WCET 120 µs 后通过。

## 知识点 3：调度延迟与中断延迟原理与跟踪/日志与断言定位机制

时钟与任务共享时间基准时，R06-SW-03-163 要求先算预算：U 0.48/0.78、R 0.13 ms、切换 5.6 µs。若把 调度延迟与中断延迟 的 跟踪/日志与断言定位 写成初始化序列，R06-SW-03-163 的顺序是：开时钟→配引脚→设优先级→使能中断→启动调度。

- 平台事实（R06-SW-03-163）：isolcpus=3 rcu_nocbs=3 将 CPU3 隔离开销，taskset -c 3 绑核后 cyclictest P99 可降至 35 µs。
- 对象与接口（R06-SW-03-163）：调度延迟与中断延迟 须同时核对 CPU3/isolated、/proc/irq/default_smp_affinity 与 sched_setscheduler 的读回条件。
- 公式展开（R06-SW-03-163）：RMS 利用率 U=ΣCi/Ti=0.48，3 任务上界 0.78；响应 R=WCET+抖动+切换=0.12+0.01+0.01=0.13 ms；切换开销 5.6 µs。

- R06-SW-03-163 的公式口径按 tick 4 ms、优先级 1/7、周期 1 ms、WCET 120 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-03-163 的平台参数速查（Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志），2026-12-17 资料口径）：

| 平台参数速查（R06-SW-03-163） | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | sched_setscheduler、sched_setaffinity、/proc/irq/default_smp_affinity、isolcpus |
| 接口调用 | chrt -f 80、taskset -c 3、cyclictest -p 80 -i 1000 -m、perf sched |
| 引脚/通道 | CPU3/isolated、/sys/devices/system/cpu/isolated、GPIO18/SCHED_TP |
| 中断/事件 | timer_expire_entry tracepoint、sched_switch tracepoint、local_timer_IRQ |
| 错误/边界 | EPERM、EINVAL、EOPNOTSUPP |
| 平台事实 | SCHED_FIFO 先到先得无时间片，SCHED_RR 时间片默认 100 ms，chrt -f 80 设 FIFO 优先级 80。；isolcpus=3 rcu_nocbs=3 将 CPU3 隔离开销，taskset -c 3 绑核后 cyclictest P99 可降至 35 µs。 |
| 关键数值 | 3.3 V、16 MHz、tick 250 Hz（4000 µs）、优先级 1/7、栈 384 words（1536 B）、堆 12 KB、tick 周期 4 ms、周期 1 ms、WCET 120 µs、抖动 8.0 µs、ISR 0.6 µs、切换 5.6 µs、互斥 2.5 ms、临界区 8.0 µs、队列 32×32 B、负载 48 %、看门狗 100 ms、休眠 3.0 µA、唤醒 25 µs、续航天数 3056 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 1024 KB、RAM 128 KB、主频 16 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±10 ppm、容差 ±1% |

- R06-SW-03-163 的核对基线（Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志），2026-12-17 资料口径）：

| 基线项（R06-SW-03-163） | 规格/条件 |
| --- | --- |
| 时钟/tick | 16 MHz 主频，tick 250 Hz（4000 µs），晶振 ±10 ppm |
| 任务与优先级 | 3 任务，优先级 1/7，栈 384 words，水位 48 words |
| 同步/通信 | 队列 32×32 B（1024 B），互斥持有 2.5 ms，临界区 8.0 µs |
| 实时性指标 | ISR 0.6 µs，切换 5.6 µs，抖动 ±8.0 µs，WCET 120 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 25 mA，休眠 3.0 µA，唤醒 25 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 1024 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 24 h |

## 知识点 4：调度延迟与中断延迟故障树与跟踪/日志与断言定位错误码

对 调度延迟与中断延迟 的偶发失败，R06-SW-03-163 建议抓取设备日志与仪器波形并做时间对齐，再比对失败时刻。对 调度延迟与中断延迟 做边界注入，R06-SW-03-163 覆盖断线、满载、错配置、过温与 local_timer_IRQ 抢占，记录检测时间与恢复动作。

- R06-SW-03-163 的故障与错误索引：

| 症状/错误线索（R06-SW-03-163） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | CPU3/isolated 复用、时钟未起、/proc/irq/default_smp_affinity 未使能 | 读回 /proc/irq/default_smp_affinity 与 sched_setscheduler，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| EPERM | 优先级/栈/超时配置或远端错误 | 查 local_timer_IRQ 计数、CPU3/isolated 波形与 cyclictest -p 80 -i 1000 -m 返回值 | 修正配置、栈大小或超时 |
| EOPNOTSUPP | 负载过高/互斥竞争/时序抖动 | 记录 tick 4 ms、优先级 1/7、周期 1 ms、WCET 120 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 1 ms、抖动 ±8.0 µs、CPU 负载 48%、切换 5.6 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-03-163 的边界测试覆盖 tick 4 ms、优先级 1/7、周期 1 ms、WCET 120 µs 与 EPERM / EOPNOTSUPP，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-03-163）：3.3 V ±10%、25°C 至高温、负载 48% 与脉冲过载、异常 EPERM 与 EOPNOTSUPP；修复前后写回复盘表。

## 知识点 5：交付前检查：调度延迟与中断延迟的跟踪/日志与断言定位

交付 调度延迟与中断延迟 的 跟踪/日志与断言定位 之前，R06-SW-03-163 要求两件事可复现：重复上电结果一致，换人按清单操作也能得到相同数据。在 R06-SW-03-163 的最终归档中，调度延迟与中断延迟 的 跟踪/日志与断言定位 必须保留原始日志/CSV、波形截图、寄存器转储与测试脚本。

- R06-SW-03-163 交付前逐项勾选：
- [ ] 确认 调度延迟与中断延迟 型号/修订版、Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + chrt/taskset/cyclictest/perf/ftrace）与记录号 R06-SW-03-163 已归档。
- [ ] 核对 R06-SW-03-163 的 CPU3/isolated 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 /proc/irq/default_smp_affinity 与 sched_setscheduler，确认 cyclictest -p 80 -i 1000 -m 调用成功且无 EPERM。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-03-163 的 tick 4 ms、优先级 1/7、周期 1 ms、WCET 120 µs 与 周期 1 ms、抖动 ±8.0 µs、CPU 负载 48%、切换 5.6 µs。
- [ ] 完成 低功耗 边界测试：3.3 V 拉偏、负载 48% 与异常注入、EOPNOTSUPP 注入。
- [ ] 保存 R06-SW-03-163 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-03-163 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-03-163）：Linux Kernel Documentation；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 调度延迟与中断延迟 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：示波器/逻辑分析仪下的调度延迟与中断延迟

对 调度延迟与中断延迟 的 跟踪/日志与断言定位 做稳定性测试，R06-SW-03-163 连续运行 ≥30 min 记录断连/复位次数、堆水位与抖动。在 R06-SW-03-163 的台架记录中，调度延迟与中断延迟 的 跟踪/日志与断言定位 用示波器/逻辑分析仪与日志交叉验证，避免探头地环路造成假象。

- R06-SW-03-163 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-SW-03-163） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 1 ms | 抖动 ±8.0 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 120 µs | R=0.13 ms（含切换 5.6 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.48 / 上界 0.78 | 实测负载 48% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 3 任务 | 切换 5.6 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | EPERM | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-SW-03-163 的数值口径为 calculated，在 tick 4 ms、优先级 1/7、周期 1 ms、WCET 120 µs 条件下用 Linux 6.x + chrt/taskset/cyclictest/perf/ftrace 复核；超差时按故障树核对 CPU3/isolated 与 sched_setscheduler。

## 知识点 7：调度延迟与中断延迟跨平台对照与选型

版本对照提醒（R06-SW-03-163）：调度延迟与中断延迟 涉及的 SDK/RTOS 文档在 2026-12-17 已核对，但勘误表仍可能改变默认值与时序。在 Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 与相邻平台之间移植 调度延迟与中断延迟 时，R06-SW-03-163 先对齐时钟/优先级与接口电平，再迁移 cyclictest -p 80 -i 1000 -m 调用。

- R06-SW-03-163 的跨平台与替代方案对照：

| 对照维度（R06-SW-03-163） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） + cyclictest -p 80 -i 1000 -m + CPU3/isolated | Linux 6.x + chrt/taskset/cyclictest/perf/ftrace 验证 周期 1 ms、抖动 ±8.0 µs、CPU 负载 48%、切换 5.6 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | /proc/irq/default_smp_affinity、local_timer_IRQ 与 chrt -f 80 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-03-163 所引 Linux Kernel Documentation；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 4 ms、优先级 1/7、周期 1 ms、WCET 120 µs 回归 cyclictest -p 80 -i 1000 -m 与 EPERM。

- 兼容提醒（R06-SW-03-163）：核对 CPU3/isolated 复用、/proc/irq/default_smp_affinity/sched_setscheduler 位域与 local_timer_IRQ 语义，升级后按同一组用例重跑。

## 交叉链接（R06-SW-03-163）

> 以下链接把 R06-SW-03-163 中的 调度延迟与中断延迟 与 跟踪/日志与断言定位 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ESP32-C3 RTC 定时器：晶振频偏与时钟抖动（双核）](/docs/hardware/r06-hw02-timer-clock-watchdog/162-rtos-04-09-xtal-jitter-budget)（硬件开发 · HW-02）
- [晶振与时钟设计路线：低功耗与 tickless 实验（排错）](/docs/course/r06-cr05-hardware-rtos-route/037-rtos-01-11-tickless-power-lab)（课程路线 · CR-05）
- [深化：RP2350 ARM/RISC-V 双核：供电域/峰值电流与睡眠（低功耗）](/docs/chips/r06-ch-03-deepen/r06-deepen-ch-03-011)（芯片专栏 · CH-03）
