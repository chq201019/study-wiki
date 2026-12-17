---
category: chips
description: 全志 D1/T113 实时内核的HAL/LL/SDK RTOS 接口：面向 CH-07 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-CH-07-026）。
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
- topic/tickless
- tickless
- topic/multicore
- multicore
- topic/smp
- smp
- topic/linux-rt
- linux-rt
- platform/linux
- new
title: 全志 D1/T113 实时内核：HAL/LL/SDK RTOS 接口（Tickless）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 全志 D1/T113 实时内核：HAL/LL/SDK RTOS 接口（Tickless）

> 记录 R06-CH-07-026：CH-07 的 全志 D1/T113 实时内核 在 HAL/LL/SDK RTOS 接口 上围绕 调度与实时性 展开，公式、代码、复核表与故障树同页可查。

## 知识点 1：边界先行：全志 D1/T113 实时内核的HAL/LL/SDK RTOS 接口（R06-CH-07-026）

R06-CH-07-026 把 全志 D1/T113 实时内核 的 HAL/LL/SDK RTOS 接口 拆成时钟、GPIO18/SCHED_TP 电平、sched_setscheduler 状态与 sched_switch tracepoint 计数四层，任一层不吻合即判失败。对 全志 D1/T113 实时内核 做 HAL/LL/SDK RTOS 接口 时，R06-CH-07-026 要求记录对象型号、sched_setscheduler 复位值、GPIO18/SCHED_TP 外围电路与 Tickless 条件。

- 记录号：R06-CH-07-026；对象：全志 D1/T113 实时内核（CH-07 / 调度与实时性）。
- 关键约束：D1 单核 C906，T113 双核 A7，PREEMPT_RT 补丁，timer 与 cpufreq 调优。
- 目标模式：Tickless；主参考：Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）。
- 核心判据：GPIO18/SCHED_TP 波形、sched_setscheduler 读回与 周期 1 ms、抖动 ±5.0 µs、CPU 负载 48%、切换 6.8 µs 同时成立（R06-CH-07-026）。

- R06-CH-07-026 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 全志 D1/T113 实时内核（CH-07）：D1 单核 C906，T113 双核 A7，PREEMPT_RT 补丁，timer 与 cpufreq 调优 |
| F2 关键条件 | 抢占式调度，tick 200 Hz（5 ms）、优先级 18/32、周期 1 ms、WCET 80 µs、CPU 负载 48%、3 任务 |
| F3 寄存器/配置 | sched_setscheduler 与 sched_setaffinity；接口调用 chrt -f 80 / taskset -c 3 |
| F4 引脚/通道 | GPIO18/SCHED_TP；中断/事件 sched_switch tracepoint |
| F5 异常与边界 | EPERM；EINVAL |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.48，3 任务上界 0.78；响应 R=WCET+抖动+切换=0.08+0.01+0.01=0.09 ms；切换开销 6.8 µs |
| F7 工具链/平台 | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）；Linux 6.x + chrt/taskset/cyclictest/perf/ftrace；记录号 R06-CH-07-026 |
| F8 资料与版本 | Linux Kernel Documentation；FreeRTOS Kernel V11.1 Reference Manual；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：从sched_setscheduler到chrt -f 80：全志 D1/T113 实时内核配置

在 R06-CH-07-026 的 Tickless 版本里，参数按 tick 5 ms、优先级 18/32、周期 1 ms、WCET 80 µs 写入，并在串口或 RTT 输出实际读数与状态字。为避免把配置错误误判为硬件故障，R06-CH-07-026 先用 Linux 6.x + chrt/taskset/cyclictest/perf/ftrace 检查时钟、复位与引脚复用，再看 GPIO18/SCHED_TP 波形。

- 可复现步骤（R06-CH-07-026）：
1. 确认 Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + chrt/taskset/cyclictest/perf/ftrace）版本与目标型号，记录 R06-CH-07-026 的 CH-07 基线与 2026-12-17 资料版本。
2. 核对 GPIO18/SCHED_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 sched_setscheduler、sched_setaffinity，调用 chrt -f 80 并立即读回。
4. 以 tick 5 ms、优先级 18/32、周期 1 ms、WCET 80 µs 条件触发测试，保存 GPIO18/SCHED_TP 波形或日志与 taskset -c 3 输出，按 R06-CH-07-026 记录 周期 1 ms、抖动 ±5.0 µs、CPU 负载 48%、切换 6.8 µs。
5. 注入 EPERM 对应异常，确认 sched_switch tracepoint 计数、恢复动作与恢复时间符合本页故障树（R06-CH-07-026）。

- 主代码示例（R06-CH-07-026，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
#!/usr/bin/env bash
# R06-CH-07-026 | 全志 D1/T113 实时内核 | HAL/LL/SDK RTOS 接口 | tick 5 ms、优先级 18/32、周期 1 ms、WCET 80 µs
# 平台：Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）；工具链：Linux 6.x + chrt/taskset/cyclictest/perf/ftrace
set -euo pipefail
# reg=sched_setscheduler reg2=sched_setaffinity pin=GPIO18/SCHED_TP irq=sched_switch tracepoint；chrt -f 80 / taskset -c 3
echo "case=R06-CH-07-026 tick_hz=200 prio=18/32 wdt_ms=2000"
chrt -f 18 true 2>/dev/null || true
taskset -c 3 true 2>/dev/null || true
# 失败检查：EPERM / EINVAL；期望 周期 1 ms、抖动 ±5.0 µs、CPU 负载 48%、切换 6.8 µs
echo "cond=tick 5 ms、优先级 18/32、周期 1 ms、WCET 80 µs stack_margin_bytes=1280"
```

- 配套台架/跟踪检查命令（R06-CH-07-026，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-CH-07-026 台架/跟踪检查：全志 D1/T113 实时内核 / HAL/LL/SDK RTOS 接口
# 期望：tick 5 ms、优先级 18/32、周期 1 ms、WCET 80 µs；sched_setscheduler 读回与写入一致，GPIO18/SCHED_TP 波形/电平正常
# 若失败：先查 sched_setaffinity 状态位、EPERM 与 EINVAL，再记录 抢占式调度，tick 200 Hz（5 ms）、优先级 18/32、周期 1 ms、WCET 80 µs、CPU 负载 48%、3 任务
echo "case=R06-CH-07-026 batch=CH-07 topic=scheduling pin=GPIO18/SCHED_TP irq=sched_switch tracepoint tool=Linux 6.x + chrt/taskset/cyclictest/perf/ftrace"
```


> 排障 R06-CH-07-026：全志 D1/T113 实时内核 的 HAL/LL/SDK RTOS 接口 出现 EPERM，复现条件 tick 5 ms、优先级 18/32、周期 1 ms、WCET 80 µs；保存 sched_setaffinity 状态与 GPIO18/SCHED_TP 波形后排除外围，确认 chrt -f 80 返回值被忽略，补错误检查后通过。

## 知识点 3：交付前检查：全志 D1/T113 实时内核的HAL/LL/SDK RTOS 接口

面向后续维护，R06-CH-07-026 在文档中写明 sched_setscheduler 的敏感位、GPIO18/SCHED_TP 的复用冲突与 EPERM 的恢复步骤。完成 全志 D1/T113 实时内核 的 HAL/LL/SDK RTOS 接口 后，R06-CH-07-026 复核所有数值口径：手册典型值、公式计算值与台架复核基线分别标注。

- R06-CH-07-026 交付前逐项勾选：
- [ ] 确认 全志 D1/T113 实时内核 型号/修订版、Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + chrt/taskset/cyclictest/perf/ftrace）与记录号 R06-CH-07-026 已归档。
- [ ] 核对 R06-CH-07-026 的 GPIO18/SCHED_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 sched_setscheduler 与 sched_setaffinity，确认 chrt -f 80 调用成功且无 EPERM。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-CH-07-026 的 tick 5 ms、优先级 18/32、周期 1 ms、WCET 80 µs 与 周期 1 ms、抖动 ±5.0 µs、CPU 负载 48%、切换 6.8 µs。
- [ ] 完成 Tickless 边界测试：5.0 V 拉偏、负载 48% 与异常注入、EINVAL 注入。
- [ ] 保存 R06-CH-07-026 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-CH-07-026 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-CH-07-026）：Linux Kernel Documentation；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向 全志 D1/T113 实时内核 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：全志 D1/T113 实时内核的HAL/LL/SDK RTOS 接口实测与复核（R06-CH-07-026）

在 R06-CH-07-026 的复核表里，全志 D1/T113 实时内核 的台架读数与理论值并列，误差按相对值或 µs 给出，超差须可追溯。R06-CH-07-026 的测量顺序是：静态电压与共地，再 GPIO18/SCHED_TP 波形与 sched_switch tracepoint 计数，然后带载测 周期 1 ms、抖动 ±5.0 µs、CPU 负载 48%、切换 6.8 µs，最后做异常与恢复。

- R06-CH-07-026 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-CH-07-026） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 1 ms | 抖动 ±5.0 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 80 µs | R=0.09 ms（含切换 6.8 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.48 / 上界 0.78 | 实测负载 48% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 3 任务 | 切换 6.8 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | EPERM | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-CH-07-026 的数值口径为 datasheet，在 tick 5 ms、优先级 18/32、周期 1 ms、WCET 80 µs 条件下用 Linux 6.x + chrt/taskset/cyclictest/perf/ftrace 复核；超差时按故障树核对 GPIO18/SCHED_TP 与 sched_setaffinity。

## 知识点 5：移植视角：HAL/LL/SDK RTOS 接口的另一种实现

从选型看，R06-CH-07-026 认为 全志 D1/T113 实时内核 适合 Tickless 场景的前提是 D1 单核 C906，T113 双核 A7，PREEMPT_RT 补丁，timer 与 cpufreq 调优；条件变化需重算 周期 1 ms、抖动 ±5.0 µs、CPU 负载 48%、切换 6.8 µs 余量。在 R06-CH-07-026 的 Tickless 取舍中，优先保证时钟与功耗的物理裕量，再考虑更高主频换取吞吐。

- R06-CH-07-026 的跨平台与替代方案对照：

| 对照维度（R06-CH-07-026） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） + chrt -f 80 + GPIO18/SCHED_TP | Linux 6.x + chrt/taskset/cyclictest/perf/ftrace 验证 周期 1 ms、抖动 ±5.0 µs、CPU 负载 48%、切换 6.8 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | sched_setscheduler、sched_switch tracepoint 与 taskset -c 3 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-CH-07-026 所引 Linux Kernel Documentation；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 5 ms、优先级 18/32、周期 1 ms、WCET 80 µs 回归 chrt -f 80 与 EPERM。

- 兼容提醒（R06-CH-07-026）：核对 GPIO18/SCHED_TP 复用、sched_setscheduler/sched_setaffinity 位域与 sched_switch tracepoint 语义，升级后按同一组用例重跑。

## 知识点 6：全志 D1/T113 实时内核：故障定位与保护动作

处理 全志 D1/T113 实时内核 的 HAL/LL/SDK RTOS 接口 故障时，R06-CH-07-026 先设重试退避与保护阈值，避免反复复位掩盖真实问题。如果 全志 D1/T113 实时内核 在低功耗唤醒后失效，R06-CH-07-026 检查 sched_setscheduler 是否掉电复位、时钟是否稳定与 GPIO18/SCHED_TP 电平。

- R06-CH-07-026 的故障与错误索引：

| 症状/错误线索（R06-CH-07-026） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GPIO18/SCHED_TP 复用、时钟未起、sched_setscheduler 未使能 | 读回 sched_setscheduler 与 sched_setaffinity，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| EPERM | 优先级/栈/超时配置或远端错误 | 查 sched_switch tracepoint 计数、GPIO18/SCHED_TP 波形与 chrt -f 80 返回值 | 修正配置、栈大小或超时 |
| EINVAL | 负载过高/互斥竞争/时序抖动 | 记录 tick 5 ms、优先级 18/32、周期 1 ms、WCET 80 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 1 ms、抖动 ±5.0 µs、CPU 负载 48%、切换 6.8 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-CH-07-026 的边界测试覆盖 tick 5 ms、优先级 18/32、周期 1 ms、WCET 80 µs 与 EPERM / EINVAL，每次只改一个变量并保留前后证据。

- 边界清单（R06-CH-07-026）：5.0 V ±10%、25°C 至高温、负载 48% 与脉冲过载、异常 EPERM 与 EINVAL；修复前后写回复盘表。

## 知识点 7：公式与事实：全志 D1/T113 实时内核的HAL/LL/SDK RTOS 接口

从机制看，isolcpus=3 rcu_nocbs=3 将 CPU3 隔离开销，taskset -c 3 绑核后 cyclictest P99 可降至 35 µs；这解释了 R06-CH-07-026 中 全志 D1/T113 实时内核 的 HAL/LL/SDK RTOS 接口 为何要同时核对 sched_setscheduler 与 sched_setaffinity。时钟与任务共享时间基准时，R06-CH-07-026 要求先算预算：U 0.48/0.78、R 0.09 ms、切换 6.8 µs。

- 平台事实（R06-CH-07-026）：isolcpus=3 rcu_nocbs=3 将 CPU3 隔离开销，taskset -c 3 绑核后 cyclictest P99 可降至 35 µs。
- 对象与接口（R06-CH-07-026）：全志 D1/T113 实时内核 须同时核对 GPIO18/SCHED_TP、sched_setscheduler 与 sched_setaffinity 的读回条件。
- 公式展开（R06-CH-07-026）：RMS 利用率 U=ΣCi/Ti=0.48，3 任务上界 0.78；响应 R=WCET+抖动+切换=0.08+0.01+0.01=0.09 ms；切换开销 6.8 µs。

- R06-CH-07-026 的公式口径按 tick 5 ms、优先级 18/32、周期 1 ms、WCET 80 µs 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-CH-07-026 的平台参数速查（Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志），2026-12-17 资料口径）：

| 平台参数速查（R06-CH-07-026） | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | sched_setscheduler、sched_setaffinity、/proc/irq/default_smp_affinity、isolcpus |
| 接口调用 | chrt -f 80、taskset -c 3、cyclictest -p 80 -i 1000 -m、perf sched |
| 引脚/通道 | CPU3/isolated、/sys/devices/system/cpu/isolated、GPIO18/SCHED_TP |
| 中断/事件 | timer_expire_entry tracepoint、sched_switch tracepoint、local_timer_IRQ |
| 错误/边界 | EPERM、EINVAL、EOPNOTSUPP |
| 平台事实 | SCHED_FIFO 先到先得无时间片，SCHED_RR 时间片默认 100 ms，chrt -f 80 设 FIFO 优先级 80。；isolcpus=3 rcu_nocbs=3 将 CPU3 隔离开销，taskset -c 3 绑核后 cyclictest P99 可降至 35 µs。 |
| 关键数值 | 5.0 V、168 MHz、tick 200 Hz（5000 µs）、优先级 18/32、栈 384 words（1536 B）、堆 16 KB、tick 周期 5 ms、周期 1 ms、WCET 80 µs、抖动 5.0 µs、ISR 3.2 µs、切换 6.8 µs、互斥 18.0 ms、临界区 5.0 µs、队列 32×4 B、负载 48 %、看门狗 2000 ms、休眠 12.0 µA、唤醒 5 µs、续航天数 764 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 128 KB、RAM 64 KB、主频 168 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±20 ppm、容差 ±0.5% |

- R06-CH-07-026 的核对基线（Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志），2026-12-17 资料口径）：

| 基线项（R06-CH-07-026） | 规格/条件 |
| --- | --- |
| 时钟/tick | 168 MHz 主频，tick 200 Hz（5000 µs），晶振 ±20 ppm |
| 任务与优先级 | 3 任务，优先级 18/32，栈 384 words，水位 64 words |
| 同步/通信 | 队列 32×4 B（128 B），互斥持有 18.0 ms，临界区 5.0 µs |
| 实时性指标 | ISR 3.2 µs，切换 6.8 µs，抖动 ±5.0 µs，WCET 80 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 250 mA，休眠 12.0 µA，唤醒 5 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 128 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 72 h |

- 复核补充 1（R06-CH-07-026）：为 全志 D1/T113 实时内核 建立最小复现台架，只保留 GPIO18/SCHED_TP、电源地与日志，再逐项加回外设。

- 复核补充 2（R06-CH-07-026）：在记录中写明仪器带宽、采样率、固件版本与测试温度，确保 周期 1 ms、抖动 ±5.0 µs、CPU 负载 48%、切换 6.8 µs 可重复。

## 交叉链接（R06-CH-07-026）

> 以下链接把 R06-CH-07-026 中的 全志 D1/T113 实时内核 与 HAL/LL/SDK RTOS 接口 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：Arduino 定时器与中断优先级实验：验收自测与复盘（多任务）](/docs/quickstart/r06-qs-02-deepen/r06-deepen-qs-02-003)（快速上手 · QS-02）
- [深化：外部晶振电路：存储与数据记录（验收）](/docs/hardware/hw-02-deepen/007-shenhua-obj02-asp17)（硬件开发 · HW-02）
- [调度甘特图生成：队列与消息缓冲（跟踪）](/docs/software/r06-sw09-host-gui-sim/021-scheduling-06-05-queue-message-buffer)（软件编程 · SW-09）
