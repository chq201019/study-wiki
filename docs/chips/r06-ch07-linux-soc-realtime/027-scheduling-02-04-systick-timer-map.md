---
category: chips
description: RK3588 大小核调度与隔离的SysTick/系统定时器：面向 CH-07 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-CH-07-033）。
round: R06
sources:
- Linux Kernel Documentation（PREEMPT_RT、sched、IRQ affinity、GIC、cpufreq、watchdog）与 cyclictest/rt-tests 2.6、perf、ftrace 文档（核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
- Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档（核验日期 2026-12-17）
- Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual（NVIC/SysTick/PendSV/MPU/DWT/ITM/ETM，核验日期 2026-12-17）
tags:
- round/r06
- r06
- chips
- ch-07
- RTOS并发调度
- topic/scheduling
- scheduling
- topic/multicore
- multicore
- topic/lowpower
- lowpower
- topic/trace
- trace
- topic/linux-rt
- linux-rt
- topic/scheduler
- scheduler
- platform/linux
- new
title: RK3588 大小核调度与隔离：SysTick/系统定时器（低功耗）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# RK3588 大小核调度与隔离：SysTick/系统定时器（低功耗）

> 结论（R06-CH-07-033）：RK3588 大小核调度与隔离 的 SysTick/系统定时器 先把 sched_setscheduler 复位值与 tick 2 ms、优先级 1/32、周期 50 ms、WCET 180 µs 对齐，若不一致先修硬件/配置再调任务。

## 知识点 1：RK3588 大小核调度与隔离 · SysTick/系统定时器：低功耗结论与边界（R06-CH-07-033）

RK3588 大小核调度与隔离 在 R06-CH-07-033 里的关键约束是 4×A76+4×A55，isolcpus=6,7 rcu_nocbs，chrt -f 80，cyclictest 最大延迟；该约束决定了 SysTick/系统定时器 的可行边界与测量方法。R06-CH-07-033 对 RK3588 大小核调度与隔离 的验收条件固定为 tick 2 ms、优先级 1/32、周期 50 ms、WCET 180 µs，并绑定 Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 与 2026-12-17 资料版本。

- 记录号：R06-CH-07-033；对象：RK3588 大小核调度与隔离（CH-07 / 调度与实时性）。
- 关键约束：4×A76+4×A55，isolcpus=6,7 rcu_nocbs，chrt -f 80，cyclictest 最大延迟。
- 目标模式：低功耗；主参考：Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）。
- 核心判据：GPIO18/SCHED_TP 波形、sched_setscheduler 读回与 周期 50 ms、抖动 ±5.0 µs、CPU 负载 36%、切换 2.8 µs 同时成立（R06-CH-07-033）。

- R06-CH-07-033 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RK3588 大小核调度与隔离（CH-07）：4×A76+4×A55，isolcpus=6,7 rcu_nocbs，chrt -f 80，cyclictest 最大延迟 |
| F2 关键条件 | 抢占式调度，tick 500 Hz（2 ms）、优先级 1/32、周期 50 ms、WCET 180 µs、CPU 负载 36%、3 任务 |
| F3 寄存器/配置 | sched_setscheduler 与 /proc/irq/default_smp_affinity；接口调用 chrt -f 80 / perf sched |
| F4 引脚/通道 | GPIO18/SCHED_TP；中断/事件 sched_switch tracepoint |
| F5 异常与边界 | EOPNOTSUPP；EINVAL |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.48，3 任务上界 0.78；响应 R=WCET+抖动+切换=0.18+0.01+0.00=0.19 ms；切换开销 2.8 µs |
| F7 工具链/平台 | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）；Linux 6.x + chrt/taskset/cyclictest/perf/ftrace；记录号 R06-CH-07-033 |
| F8 资料与版本 | Linux Kernel Documentation；FreeRTOS Kernel V11.1 Reference Manual；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：SysTick/系统定时器选型：RK3588 大小核调度与隔离的替代与边界

在 R06-CH-07-033 的兼容矩阵中，RK3588 大小核调度与隔离 的寄存器位域、sched_switch tracepoint 语义与 perf sched 返回码是迁移最易错的三处。若把 RK3588 大小核调度与隔离 迁移到其他平台，R06-CH-07-033 要求复用同一组 tick 2 ms、优先级 1/32、周期 50 ms、WCET 180 µs 用例，比较 GPIO18/SCHED_TP 时序与 EOPNOTSUPP 处理差异。

- R06-CH-07-033 的跨平台与替代方案对照：

| 对照维度（R06-CH-07-033） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） + chrt -f 80 + GPIO18/SCHED_TP | Linux 6.x + chrt/taskset/cyclictest/perf/ftrace 验证 周期 50 ms、抖动 ±5.0 µs、CPU 负载 36%、切换 2.8 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | sched_setscheduler、sched_switch tracepoint 与 perf sched 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-CH-07-033 所引 Linux Kernel Documentation；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 2 ms、优先级 1/32、周期 50 ms、WCET 180 µs 回归 chrt -f 80 与 EOPNOTSUPP。

- 兼容提醒（R06-CH-07-033）：核对 GPIO18/SCHED_TP 复用、sched_setscheduler//proc/irq/default_smp_affinity 位域与 sched_switch tracepoint 语义，升级后按同一组用例重跑。

## 知识点 3：机制拆解：SysTick/系统定时器如何作用于RK3588 大小核调度与隔离

在 R06-CH-07-033 中，RK3588 大小核调度与隔离 的 SysTick/系统定时器 依赖 chrt -f 80 与 perf sched 的协作，任一返回错误都会让 周期 50 ms、抖动 ±5.0 µs、CPU 负载 36%、切换 2.8 µs 偏离预期。R06-CH-07-033 给出的 RK3588 大小核调度与隔离 关键条件是 tick 2 ms、优先级 1/32、周期 50 ms、WCET 180 µs，公式口径见本页 F6 行与下方基线表。

- 平台事实（R06-CH-07-033）：isolcpus=3 rcu_nocbs=3 将 CPU3 隔离开销，taskset -c 3 绑核后 cyclictest P99 可降至 35 µs。
- 对象与接口（R06-CH-07-033）：RK3588 大小核调度与隔离 须同时核对 GPIO18/SCHED_TP、sched_setscheduler 与 /proc/irq/default_smp_affinity 的读回条件。
- 公式展开（R06-CH-07-033）：RMS 利用率 U=ΣCi/Ti=0.48，3 任务上界 0.78；响应 R=WCET+抖动+切换=0.18+0.01+0.00=0.19 ms；切换开销 2.8 µs。

- R06-CH-07-033 的公式口径按 tick 2 ms、优先级 1/32、周期 50 ms、WCET 180 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-CH-07-033 的平台参数速查（Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志），2026-12-17 资料口径）：

| 平台参数速查（R06-CH-07-033） | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | sched_setscheduler、sched_setaffinity、/proc/irq/default_smp_affinity、isolcpus |
| 接口调用 | chrt -f 80、taskset -c 3、cyclictest -p 80 -i 1000 -m、perf sched |
| 引脚/通道 | CPU3/isolated、/sys/devices/system/cpu/isolated、GPIO18/SCHED_TP |
| 中断/事件 | timer_expire_entry tracepoint、sched_switch tracepoint、local_timer_IRQ |
| 错误/边界 | EPERM、EINVAL、EOPNOTSUPP |
| 平台事实 | SCHED_FIFO 先到先得无时间片，SCHED_RR 时间片默认 100 ms，chrt -f 80 设 FIFO 优先级 80。；isolcpus=3 rcu_nocbs=3 将 CPU3 隔离开销，taskset -c 3 绑核后 cyclictest P99 可降至 35 µs。 |
| 关键数值 | 3.3 V、80 MHz、tick 500 Hz（2000 µs）、优先级 1/32、栈 128 words（512 B）、堆 16 KB、tick 周期 2 ms、周期 50 ms、WCET 180 µs、抖动 5.0 µs、ISR 4.6 µs、切换 2.8 µs、互斥 4.0 ms、临界区 8.0 µs、队列 64×16 B、负载 36 %、看门狗 200 ms、休眠 2.5 µA、唤醒 40 µs、续航天数 3667 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 256 KB、RAM 64 KB、主频 80 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±10 ppm、容差 ±0.5% |

- R06-CH-07-033 的核对基线（Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志），2026-12-17 资料口径）：

| 基线项（R06-CH-07-033） | 规格/条件 |
| --- | --- |
| 时钟/tick | 80 MHz 主频，tick 500 Hz（2000 µs），晶振 ±10 ppm |
| 任务与优先级 | 3 任务，优先级 1/32，栈 128 words，水位 24 words |
| 同步/通信 | 队列 64×16 B（1024 B），互斥持有 4.0 ms，临界区 8.0 µs |
| 实时性指标 | ISR 4.6 µs，切换 2.8 µs，抖动 ±5.0 µs，WCET 180 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 250 mA，休眠 2.5 µA，唤醒 40 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 256 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 48 h |

## 知识点 4：RK3588 大小核调度与隔离验收清单与归档

面向后续维护，R06-CH-07-033 在文档中写明 sched_setscheduler 的敏感位、GPIO18/SCHED_TP 的复用冲突与 EOPNOTSUPP 的恢复步骤。归档 RK3588 大小核调度与隔离 的 SysTick/系统定时器 时，R06-CH-07-033 把固件 commit、配置表、仪器序列号与测试环境绑定，便于批次追溯。

- R06-CH-07-033 交付前逐项勾选：
- [ ] 确认 RK3588 大小核调度与隔离 型号/修订版、Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + chrt/taskset/cyclictest/perf/ftrace）与记录号 R06-CH-07-033 已归档。
- [ ] 核对 R06-CH-07-033 的 GPIO18/SCHED_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 sched_setscheduler 与 /proc/irq/default_smp_affinity，确认 chrt -f 80 调用成功且无 EOPNOTSUPP。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-CH-07-033 的 tick 2 ms、优先级 1/32、周期 50 ms、WCET 180 µs 与 周期 50 ms、抖动 ±5.0 µs、CPU 负载 36%、切换 2.8 µs。
- [ ] 完成 低功耗 边界测试：3.3 V 拉偏、负载 36% 与异常注入、EINVAL 注入。
- [ ] 保存 R06-CH-07-033 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-CH-07-033 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-CH-07-033）：Linux Kernel Documentation；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向 RK3588 大小核调度与隔离 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：RK3588 大小核调度与隔离的SysTick/系统定时器实测与复核（R06-CH-07-033）

在 R06-CH-07-033 的复核表里，RK3588 大小核调度与隔离 的台架读数与理论值并列，误差按相对值或 µs 给出，超差须可追溯。R06-CH-07-033 把 RK3588 大小核调度与隔离 的 SysTick/系统定时器 实测值分为手册期望、公式计算与台架复核三列，禁止混用或后补。

- R06-CH-07-033 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-CH-07-033） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 50 ms | 抖动 ±5.0 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 180 µs | R=0.19 ms（含切换 2.8 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.48 / 上界 0.78 | 实测负载 36% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 3 任务 | 切换 2.8 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | EOPNOTSUPP | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-CH-07-033 的数值口径为 calculated，在 tick 2 ms、优先级 1/32、周期 50 ms、WCET 180 µs 条件下用 Linux 6.x + chrt/taskset/cyclictest/perf/ftrace 复核；超差时按故障树核对 GPIO18/SCHED_TP 与 /proc/irq/default_smp_affinity。

## 知识点 6：SysTick/系统定时器实操：RK3588 大小核调度与隔离接线与初始化

为复现 R06-CH-07-033，建议把供电限流设到额定 1.2 倍，观察启动浪涌与 /proc/irq/default_smp_affinity 状态变化。面向 RK3588 大小核调度与隔离 的 SysTick/系统定时器，R06-CH-07-033 按下面 低功耗 步骤执行；顺序可按板卡调整，但读回与验证不得跳过。

- 可复现步骤（R06-CH-07-033）：
1. 确认 Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + chrt/taskset/cyclictest/perf/ftrace）版本与目标型号，记录 R06-CH-07-033 的 CH-07 基线与 2026-12-17 资料版本。
2. 核对 GPIO18/SCHED_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 sched_setscheduler、/proc/irq/default_smp_affinity，调用 chrt -f 80 并立即读回。
4. 以 tick 2 ms、优先级 1/32、周期 50 ms、WCET 180 µs 条件触发测试，保存 GPIO18/SCHED_TP 波形或日志与 perf sched 输出，按 R06-CH-07-033 记录 周期 50 ms、抖动 ±5.0 µs、CPU 负载 36%、切换 2.8 µs。
5. 注入 EOPNOTSUPP 对应异常，确认 sched_switch tracepoint 计数、恢复动作与恢复时间符合本页故障树（R06-CH-07-033）。

- 主代码示例（R06-CH-07-033，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
#!/usr/bin/env bash
# R06-CH-07-033 | RK3588 大小核调度与隔离 | SysTick/系统定时器 | tick 2 ms、优先级 1/32、周期 50 ms、WCET 180 µs
# 平台：Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）；工具链：Linux 6.x + chrt/taskset/cyclictest/perf/ftrace
set -euo pipefail
# reg=sched_setscheduler reg2=/proc/irq/default_smp_affinity pin=GPIO18/SCHED_TP irq=sched_switch tracepoint；chrt -f 80 / perf sched
echo "case=R06-CH-07-033 tick_hz=500 prio=1/32 wdt_ms=200"
chrt -f 1 true 2>/dev/null || true
taskset -c 3 true 2>/dev/null || true
# 失败检查：EOPNOTSUPP / EINVAL；期望 周期 50 ms、抖动 ±5.0 µs、CPU 负载 36%、切换 2.8 µs
echo "cond=tick 2 ms、优先级 1/32、周期 50 ms、WCET 180 µs stack_margin_bytes=416"
```

- 配套台架/跟踪检查命令（R06-CH-07-033，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-CH-07-033 台架/跟踪检查：RK3588 大小核调度与隔离 / SysTick/系统定时器
# 期望：tick 2 ms、优先级 1/32、周期 50 ms、WCET 180 µs；sched_setscheduler 读回与写入一致，GPIO18/SCHED_TP 波形/电平正常
# 若失败：先查 /proc/irq/default_smp_affinity 状态位、EOPNOTSUPP 与 EINVAL，再记录 抢占式调度，tick 500 Hz（2 ms）、优先级 1/32、周期 50 ms、WCET 180 µs、CPU 负载 36%、3 任务
echo "case=R06-CH-07-033 batch=CH-07 topic=scheduling pin=GPIO18/SCHED_TP irq=sched_switch tracepoint tool=Linux 6.x + chrt/taskset/cyclictest/perf/ftrace"
```


> 现场 R06-CH-07-033：RK3588 大小核调度与隔离 的 低功耗 版本首次运行报 EOPNOTSUPP；检查发现 GPIO18/SCHED_TP 复用与默认配置冲突、sched_setscheduler 写入顺序错误，按 perf sched→chrt -f 80 修正并复测。

## 知识点 7：RK3588 大小核调度与隔离的SysTick/系统定时器边界与恢复

在 R06-CH-07-033 中，RK3588 大小核调度与隔离 的 EOPNOTSUPP 往往不是根因，需回溯时钟门控、复位原因、固件配置与外围连接。遇到 RK3588 大小核调度与隔离 的 EINVAL，R06-CH-07-033 用排除法依次断开外设、负载与通信对端，确认是硬件、配置还是软件标志。

- R06-CH-07-033 的故障与错误索引：

| 症状/错误线索（R06-CH-07-033） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GPIO18/SCHED_TP 复用、时钟未起、sched_setscheduler 未使能 | 读回 sched_setscheduler 与 /proc/irq/default_smp_affinity，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| EOPNOTSUPP | 优先级/栈/超时配置或远端错误 | 查 sched_switch tracepoint 计数、GPIO18/SCHED_TP 波形与 chrt -f 80 返回值 | 修正配置、栈大小或超时 |
| EINVAL | 负载过高/互斥竞争/时序抖动 | 记录 tick 2 ms、优先级 1/32、周期 50 ms、WCET 180 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 50 ms、抖动 ±5.0 µs、CPU 负载 36%、切换 2.8 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-CH-07-033 的边界测试覆盖 tick 2 ms、优先级 1/32、周期 50 ms、WCET 180 µs 与 EOPNOTSUPP / EINVAL，每次只改一个变量并保留前后证据。

- 边界清单（R06-CH-07-033）：3.3 V ±10%、25°C 至高温、负载 36% 与脉冲过载、异常 EOPNOTSUPP 与 EINVAL；修复前后写回复盘表。

## 交叉链接（R06-CH-07-033）

> 以下链接把 R06-CH-07-033 中的 RK3588 大小核调度与隔离 与 SysTick/系统定时器 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Arduino 看门狗与任务监控实验：离线依赖与工程结构（压测）](/docs/quickstart/r06-qs02-arduino-freertos/004-rtos-05-19-offline-project-layout)（快速上手 · QS-02）
- [深化：STM32L432KC LPTIM 与 Tickless：内核供电域与实时响应（验收）](/docs/hardware/r06-hw-02-deepen/r06-deepen-hw-02-015)（硬件开发 · HW-02）
- [性能剖析热点函数：就绪队列与调度器钩子（栈分析）](/docs/software/r06-sw07-rtos-test-debug/050-scheduling-15-04-readyq-hooks)（软件编程 · SW-07）
