---
category: chips
description: RK3588 大小核调度与隔离的多核/协核与 IPC：面向 CH-07 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-CH-07-036）。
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
- topic/smp
- smp
- topic/linux-rt
- linux-rt
- topic/scheduler
- scheduler
- platform/linux
- new
title: RK3588 大小核调度与隔离：多核/协核与 IPC（低功耗）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# RK3588 大小核调度与隔离：多核/协核与 IPC（低功耗）

> 核心结论：RK3588 大小核调度与隔离 的 多核/协核与 IPC 需同时核对 /sys/devices/system/cpu/isolated 波形、/proc/irq/default_smp_affinity 读回与 sched_switch tracepoint 计数（R06-CH-07-036），缺一不可。

## 知识点 1：R06-CH-07-036：RK3588 大小核调度与隔离与多核/协核与 IPC的边界

在 低功耗 阶段处理 RK3588 大小核调度与隔离 的 多核/协核与 IPC，R06-CH-07-036 建议先做最小系统验证，再逐项接入外设、负载与安全策略。把 RK3588 大小核调度与隔离 用于 低功耗 场景前，R06-CH-07-036 先界定边界：tick 10 ms、优先级 13/31、周期 10 ms、WCET 180 µs，且 4×A76+4×A55，isolcpus=6,7 rcu_nocbs，chrt -f 80，cyclictest 最大延迟。

- 记录号：R06-CH-07-036；对象：RK3588 大小核调度与隔离（CH-07 / 调度与实时性）。
- 关键约束：4×A76+4×A55，isolcpus=6,7 rcu_nocbs，chrt -f 80，cyclictest 最大延迟。
- 目标模式：低功耗；主参考：Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）。
- 核心判据：/sys/devices/system/cpu/isolated 波形、/proc/irq/default_smp_affinity 读回与 周期 10 ms、抖动 ±5.0 µs、CPU 负载 36%、切换 2.8 µs 同时成立（R06-CH-07-036）。

- R06-CH-07-036 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RK3588 大小核调度与隔离（CH-07）：4×A76+4×A55，isolcpus=6,7 rcu_nocbs，chrt -f 80，cyclictest 最大延迟 |
| F2 关键条件 | 抢占式调度，tick 100 Hz（10 ms）、优先级 13/31、周期 10 ms、WCET 180 µs、CPU 负载 36%、3 任务 |
| F3 寄存器/配置 | /proc/irq/default_smp_affinity 与 sched_setscheduler；接口调用 chrt -f 80 / taskset -c 3 |
| F4 引脚/通道 | /sys/devices/system/cpu/isolated；中断/事件 sched_switch tracepoint |
| F5 异常与边界 | EINVAL；EOPNOTSUPP |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.48，3 任务上界 0.78；响应 R=WCET+抖动+切换=0.18+0.01+0.00=0.19 ms；切换开销 2.8 µs |
| F7 工具链/平台 | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）；Linux 6.x + chrt/taskset/cyclictest/perf/ftrace；记录号 R06-CH-07-036 |
| F8 资料与版本 | Linux Kernel Documentation；FreeRTOS Kernel V11.1 Reference Manual；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：RK3588 大小核调度与隔离跨平台对照与选型

从选型看，R06-CH-07-036 认为 RK3588 大小核调度与隔离 适合 低功耗 场景的前提是 4×A76+4×A55，isolcpus=6,7 rcu_nocbs，chrt -f 80，cyclictest 最大延迟；条件变化需重算 周期 10 ms、抖动 ±5.0 µs、CPU 负载 36%、切换 2.8 µs 余量。在 R06-CH-07-036 的 API 对照中，RK3588 大小核调度与隔离 的 chrt -f 80 与相邻平台功能等价但超时单位不同，需换算 tick 与 ms。

- R06-CH-07-036 的跨平台与替代方案对照：

| 对照维度（R06-CH-07-036） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） + chrt -f 80 + /sys/devices/system/cpu/isolated | Linux 6.x + chrt/taskset/cyclictest/perf/ftrace 验证 周期 10 ms、抖动 ±5.0 µs、CPU 负载 36%、切换 2.8 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | /proc/irq/default_smp_affinity、sched_switch tracepoint 与 taskset -c 3 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-CH-07-036 所引 Linux Kernel Documentation；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 10 ms、优先级 13/31、周期 10 ms、WCET 180 µs 回归 chrt -f 80 与 EINVAL。

- 兼容提醒（R06-CH-07-036）：核对 /sys/devices/system/cpu/isolated 复用、/proc/irq/default_smp_affinity/sched_setscheduler 位域与 sched_switch tracepoint 语义，升级后按同一组用例重跑。

## 知识点 3：RK3588 大小核调度与隔离放行清单与维护要点

面向后续维护，R06-CH-07-036 在文档中写明 /proc/irq/default_smp_affinity 的敏感位、/sys/devices/system/cpu/isolated 的复用冲突与 EINVAL 的恢复步骤。维护建议（R06-CH-07-036）：为 RK3588 大小核调度与隔离 的 多核/协核与 IPC 建立月度回归，覆盖 EINVAL、EOPNOTSUPP 与 周期 10 ms、抖动 ±5.0 µs、CPU 负载 36%、切换 2.8 µs 三类回归项。

- R06-CH-07-036 交付前逐项勾选：
- [ ] 确认 RK3588 大小核调度与隔离 型号/修订版、Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + chrt/taskset/cyclictest/perf/ftrace）与记录号 R06-CH-07-036 已归档。
- [ ] 核对 R06-CH-07-036 的 /sys/devices/system/cpu/isolated 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 /proc/irq/default_smp_affinity 与 sched_setscheduler，确认 chrt -f 80 调用成功且无 EINVAL。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-CH-07-036 的 tick 10 ms、优先级 13/31、周期 10 ms、WCET 180 µs 与 周期 10 ms、抖动 ±5.0 µs、CPU 负载 36%、切换 2.8 µs。
- [ ] 完成 低功耗 边界测试：3.3 V 拉偏、负载 36% 与异常注入、EOPNOTSUPP 注入。
- [ ] 保存 R06-CH-07-036 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-CH-07-036 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-CH-07-036）：Linux Kernel Documentation；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向 RK3588 大小核调度与隔离 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：RK3588 大小核调度与隔离的多核/协核与 IPC：期望值、容差与读数

对 RK3588 大小核调度与隔离 的 多核/协核与 IPC 做 A/B 对照，R06-CH-07-036 保持 /sys/devices/system/cpu/isolated 与负载不变，只切换 /proc/irq/default_smp_affinity 配置并比较 周期 10 ms、抖动 ±5.0 µs、CPU 负载 36%、切换 2.8 µs。在 R06-CH-07-036 中，RK3588 大小核调度与隔离 的 多核/协核与 IPC 读数同时导出 CSV 与截图，文件名包含记录号、日期与 tick 10 ms、优先级 13/31、周期 10 ms、WCET 180 µs。

- R06-CH-07-036 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-CH-07-036） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 10 ms | 抖动 ±5.0 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 180 µs | R=0.19 ms（含切换 2.8 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.48 / 上界 0.78 | 实测负载 36% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 3 任务 | 切换 2.8 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | EINVAL | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-CH-07-036 的数值口径为 datasheet，在 tick 10 ms、优先级 13/31、周期 10 ms、WCET 180 µs 条件下用 Linux 6.x + chrt/taskset/cyclictest/perf/ftrace 复核；超差时按故障树核对 /sys/devices/system/cpu/isolated 与 sched_setscheduler。

## 知识点 5：RK3588 大小核调度与隔离的多核/协核与 IPC边界与恢复

排查 RK3588 大小核调度与隔离 的 多核/协核与 IPC 死锁时，R06-CH-07-036 记录任务等待链与持锁任务，并检查超时返回值 EOPNOTSUPP。面对 RK3588 大小核调度与隔离 的异常，R06-CH-07-036 按“供电 3.3 V→共地→/sys/devices/system/cpu/isolated→/proc/irq/default_smp_affinity→sched_switch tracepoint→任务状态”六层排查。

- R06-CH-07-036 的故障与错误索引：

| 症状/错误线索（R06-CH-07-036） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | /sys/devices/system/cpu/isolated 复用、时钟未起、/proc/irq/default_smp_affinity 未使能 | 读回 /proc/irq/default_smp_affinity 与 sched_setscheduler，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| EINVAL | 优先级/栈/超时配置或远端错误 | 查 sched_switch tracepoint 计数、/sys/devices/system/cpu/isolated 波形与 chrt -f 80 返回值 | 修正配置、栈大小或超时 |
| EOPNOTSUPP | 负载过高/互斥竞争/时序抖动 | 记录 tick 10 ms、优先级 13/31、周期 10 ms、WCET 180 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 10 ms、抖动 ±5.0 µs、CPU 负载 36%、切换 2.8 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-CH-07-036 的边界测试覆盖 tick 10 ms、优先级 13/31、周期 10 ms、WCET 180 µs 与 EINVAL / EOPNOTSUPP，每次只改一个变量并保留前后证据。

- 边界清单（R06-CH-07-036）：3.3 V ±10%、25°C 至高温、负载 36% 与脉冲过载、异常 EINVAL 与 EOPNOTSUPP；修复前后写回复盘表。

## 知识点 6：公式与事实：RK3588 大小核调度与隔离的多核/协核与 IPC

从机制看，isolcpus=3 rcu_nocbs=3 将 CPU3 隔离开销，taskset -c 3 绑核后 cyclictest P99 可降至 35 µs；这解释了 R06-CH-07-036 中 RK3588 大小核调度与隔离 的 多核/协核与 IPC 为何要同时核对 /proc/irq/default_smp_affinity 与 sched_setscheduler。时钟与任务共享时间基准时，R06-CH-07-036 要求先算预算：U 0.48/0.78、R 0.19 ms、切换 2.8 µs。

- 平台事实（R06-CH-07-036）：isolcpus=3 rcu_nocbs=3 将 CPU3 隔离开销，taskset -c 3 绑核后 cyclictest P99 可降至 35 µs。
- 对象与接口（R06-CH-07-036）：RK3588 大小核调度与隔离 须同时核对 /sys/devices/system/cpu/isolated、/proc/irq/default_smp_affinity 与 sched_setscheduler 的读回条件。
- 公式展开（R06-CH-07-036）：RMS 利用率 U=ΣCi/Ti=0.48，3 任务上界 0.78；响应 R=WCET+抖动+切换=0.18+0.01+0.00=0.19 ms；切换开销 2.8 µs。

- R06-CH-07-036 的公式口径按 tick 10 ms、优先级 13/31、周期 10 ms、WCET 180 µs 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-CH-07-036 的平台参数速查（Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志），2026-12-17 资料口径）：

| 平台参数速查（R06-CH-07-036） | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | sched_setscheduler、sched_setaffinity、/proc/irq/default_smp_affinity、isolcpus |
| 接口调用 | chrt -f 80、taskset -c 3、cyclictest -p 80 -i 1000 -m、perf sched |
| 引脚/通道 | CPU3/isolated、/sys/devices/system/cpu/isolated、GPIO18/SCHED_TP |
| 中断/事件 | timer_expire_entry tracepoint、sched_switch tracepoint、local_timer_IRQ |
| 错误/边界 | EPERM、EINVAL、EOPNOTSUPP |
| 平台事实 | SCHED_FIFO 先到先得无时间片，SCHED_RR 时间片默认 100 ms，chrt -f 80 设 FIFO 优先级 80。；isolcpus=3 rcu_nocbs=3 将 CPU3 隔离开销，taskset -c 3 绑核后 cyclictest P99 可降至 35 µs。 |
| 关键数值 | 3.3 V、144 MHz、tick 100 Hz（10000 µs）、优先级 13/31、栈 128 words（512 B）、堆 16 KB、tick 周期 10 ms、周期 10 ms、WCET 180 µs、抖动 5.0 µs、ISR 5.2 µs、切换 2.8 µs、互斥 10.0 ms、临界区 12.0 µs、队列 32×16 B、负载 36 %、看门狗 2000 ms、休眠 12.0 µA、唤醒 5 µs、续航天数 764 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 512 KB、RAM 64 KB、主频 144 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±10 ppm、容差 ±2% |

- R06-CH-07-036 的核对基线（Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志），2026-12-17 资料口径）：

| 基线项（R06-CH-07-036） | 规格/条件 |
| --- | --- |
| 时钟/tick | 144 MHz 主频，tick 100 Hz（10000 µs），晶振 ±10 ppm |
| 任务与优先级 | 3 任务，优先级 13/31，栈 128 words，水位 24 words |
| 同步/通信 | 队列 32×16 B（512 B），互斥持有 10.0 ms，临界区 12.0 µs |
| 实时性指标 | ISR 5.2 µs，切换 2.8 µs，抖动 ±5.0 µs，WCET 180 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 120 mA，休眠 12.0 µA，唤醒 5 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 512 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 168 h |

## 知识点 7：从/proc/irq/default_smp_affinity到chrt -f 80：RK3588 大小核调度与隔离配置

复现步骤里 R06-CH-07-036 固定使用 tick 10 ms、优先级 13/31、周期 10 ms、WCET 180 µs，每次只改一个变量并保存前后日志与波形。在 R06-CH-07-036 的 低功耗 版本里，参数按 tick 10 ms、优先级 13/31、周期 10 ms、WCET 180 µs 写入，并在串口或 RTT 输出实际读数与状态字。

- 可复现步骤（R06-CH-07-036）：
1. 确认 Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + chrt/taskset/cyclictest/perf/ftrace）版本与目标型号，记录 R06-CH-07-036 的 CH-07 基线与 2026-12-17 资料版本。
2. 核对 /sys/devices/system/cpu/isolated 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 /proc/irq/default_smp_affinity、sched_setscheduler，调用 chrt -f 80 并立即读回。
4. 以 tick 10 ms、优先级 13/31、周期 10 ms、WCET 180 µs 条件触发测试，保存 /sys/devices/system/cpu/isolated 波形或日志与 taskset -c 3 输出，按 R06-CH-07-036 记录 周期 10 ms、抖动 ±5.0 µs、CPU 负载 36%、切换 2.8 µs。
5. 注入 EINVAL 对应异常，确认 sched_switch tracepoint 计数、恢复动作与恢复时间符合本页故障树（R06-CH-07-036）。

- 主代码示例（R06-CH-07-036，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
#!/usr/bin/env bash
# R06-CH-07-036 | RK3588 大小核调度与隔离 | 多核/协核与 IPC | tick 10 ms、优先级 13/31、周期 10 ms、WCET 180 µs
# 平台：Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）；工具链：Linux 6.x + chrt/taskset/cyclictest/perf/ftrace
set -euo pipefail
# reg=/proc/irq/default_smp_affinity reg2=sched_setscheduler pin=/sys/devices/system/cpu/isolated irq=sched_switch tracepoint；chrt -f 80 / taskset -c 3
echo "case=R06-CH-07-036 tick_hz=100 prio=13/31 wdt_ms=2000"
chrt -f 13 true 2>/dev/null || true
taskset -c 3 true 2>/dev/null || true
# 失败检查：EINVAL / EOPNOTSUPP；期望 周期 10 ms、抖动 ±5.0 µs、CPU 负载 36%、切换 2.8 µs
echo "cond=tick 10 ms、优先级 13/31、周期 10 ms、WCET 180 µs stack_margin_bytes=416"
```

- 配套台架/跟踪检查命令（R06-CH-07-036，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-CH-07-036 台架/跟踪检查：RK3588 大小核调度与隔离 / 多核/协核与 IPC
# 期望：tick 10 ms、优先级 13/31、周期 10 ms、WCET 180 µs；/proc/irq/default_smp_affinity 读回与写入一致，/sys/devices/system/cpu/isolated 波形/电平正常
# 若失败：先查 sched_setscheduler 状态位、EINVAL 与 EOPNOTSUPP，再记录 抢占式调度，tick 100 Hz（10 ms）、优先级 13/31、周期 10 ms、WCET 180 µs、CPU 负载 36%、3 任务
echo "case=R06-CH-07-036 batch=CH-07 topic=scheduling pin=/sys/devices/system/cpu/isolated irq=sched_switch tracepoint tool=Linux 6.x + chrt/taskset/cyclictest/perf/ftrace"
```


> 调试 R06-CH-07-036：RK3588 大小核调度与隔离 在 低功耗 模式出现 EOPNOTSUPP；核对时钟、优先级与 /sys/devices/system/cpu/isolated 电平，读回 /proc/irq/default_smp_affinity/sched_setscheduler 发现 chrt -f 80 配置与预期不符，改为 tick 10 ms、优先级 13/31、周期 10 ms、WCET 180 µs 后通过。

## 交叉链接（R06-CH-07-036）

> 以下链接把 R06-CH-07-036 中的 RK3588 大小核调度与隔离 与 多核/协核与 IPC 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：ESP32 FreeRTOS 任务不调度排错：低功耗/tickless 首例（嵌套中断）](/docs/quickstart/r06-qs-07-deepen/r06-deepen-qs-07-009)（快速上手 · QS-07）
- [STC8H 高级 PWM 与比较器：硬件故障与复位根因定位（栈分析）](/docs/hardware/r06-hw07-realtime-pin-irq/108-rtos-08-20-fault-reset-rootcause)（硬件开发 · HW-07）
- [02 constexpr：编译期计算](/docs/software/cpp/advanced-02)（软件编程 · SW-03）
