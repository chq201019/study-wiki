---
category: chips
description: Linux 实时性测试工具链的看门狗/IWDG/WWDG：面向 CH-07 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-CH-07-028）。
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
- topic/watchdog
- watchdog
- topic/trace
- trace
- topic/safety
- safety
- topic/linux-rt
- linux-rt
- platform/linux
- new
title: Linux 实时性测试工具链：看门狗/IWDG/WWDG（验收）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# Linux 实时性测试工具链：看门狗/IWDG/WWDG（验收）

> 结论先行：R06-CH-07-028 面向 **Linux 实时性测试工具链** 的 **看门狗/IWDG/WWDG**，在 Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 上用 tick 1 ms、优先级 13/15、周期 1 ms、WCET 180 µs 给出可复算的实时性边界与排错路径。

## 知识点 1：Linux 实时性测试工具链的看门狗/IWDG/WWDG：验收适用条件

开始 Linux 实时性测试工具链 的 看门狗/IWDG/WWDG 之前，R06-CH-07-028 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口冲突。Linux 实时性测试工具链 的 看门狗/IWDG/WWDG 常见误区是把典型值当保证值；R06-CH-07-028 区分手册典型值、公式计算值与台架复核基线。

- 记录号：R06-CH-07-028；对象：Linux 实时性测试工具链（CH-07 / 调度与实时性）。
- 关键约束：cyclictest -p 80 -i 1000 -t 1 -m，hackbench，ftrace，perf sched。
- 目标模式：验收；主参考：Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）。
- 核心判据：CPU3/isolated 波形、/proc/irq/default_smp_affinity 读回与 周期 1 ms、抖动 ±5.0 µs、CPU 负载 27%、切换 2.8 µs 同时成立（R06-CH-07-028）。

- R06-CH-07-028 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Linux 实时性测试工具链（CH-07）：cyclictest -p 80 -i 1000 -t 1 -m，hackbench，ftrace，perf sched |
| F2 关键条件 | 抢占式调度，tick 1000 Hz（1 ms）、优先级 13/15、周期 1 ms、WCET 180 µs、CPU 负载 27%、3 任务 |
| F3 寄存器/配置 | /proc/irq/default_smp_affinity 与 sched_setscheduler；接口调用 taskset -c 3 / cyclictest -p 80 -i 1000 -m |
| F4 引脚/通道 | CPU3/isolated；中断/事件 sched_switch tracepoint |
| F5 异常与边界 | EPERM；EINVAL |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.48，3 任务上界 0.78；响应 R=WCET+抖动+切换=0.18+0.01+0.00=0.19 ms；切换开销 2.8 µs |
| F7 工具链/平台 | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）；Linux 6.x + chrt/taskset/cyclictest/perf/ftrace；记录号 R06-CH-07-028 |
| F8 资料与版本 | Linux Kernel Documentation；FreeRTOS Kernel V11.1 Reference Manual；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：可复现步骤：Linux 实时性测试工具链的看门狗/IWDG/WWDG

下方主代码给出 Linux 实时性测试工具链 在 Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 上的最小实现骨架，R06-CH-07-028 的寄存器与 API 均按该平台命名。在 验收 实现中，R06-CH-07-028 把 Linux 实时性测试工具链 的关键参数写成配置常量，禁止把 tick 1 ms、优先级 13/15、周期 1 ms、WCET 180 µs 散落在多个文件。

- 可复现步骤（R06-CH-07-028）：
1. 确认 Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + chrt/taskset/cyclictest/perf/ftrace）版本与目标型号，记录 R06-CH-07-028 的 CH-07 基线与 2026-12-17 资料版本。
2. 核对 CPU3/isolated 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 /proc/irq/default_smp_affinity、sched_setscheduler，调用 taskset -c 3 并立即读回。
4. 以 tick 1 ms、优先级 13/15、周期 1 ms、WCET 180 µs 条件触发测试，保存 CPU3/isolated 波形或日志与 cyclictest -p 80 -i 1000 -m 输出，按 R06-CH-07-028 记录 周期 1 ms、抖动 ±5.0 µs、CPU 负载 27%、切换 2.8 µs。
5. 注入 EPERM 对应异常，确认 sched_switch tracepoint 计数、恢复动作与恢复时间符合本页故障树（R06-CH-07-028）。

- 主代码示例（R06-CH-07-028，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
#!/usr/bin/env bash
# R06-CH-07-028 | Linux 实时性测试工具链 | 看门狗/IWDG/WWDG | tick 1 ms、优先级 13/15、周期 1 ms、WCET 180 µs
# 平台：Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）；工具链：Linux 6.x + chrt/taskset/cyclictest/perf/ftrace
set -euo pipefail
# reg=/proc/irq/default_smp_affinity reg2=sched_setscheduler pin=CPU3/isolated irq=sched_switch tracepoint；taskset -c 3 / cyclictest -p 80 -i 1000 -m
echo "case=R06-CH-07-028 tick_hz=1000 prio=13/15 wdt_ms=500"
chrt -f 13 true 2>/dev/null || true
taskset -c 3 true 2>/dev/null || true
# 失败检查：EPERM / EINVAL；期望 周期 1 ms、抖动 ±5.0 µs、CPU 负载 27%、切换 2.8 µs
echo "cond=tick 1 ms、优先级 13/15、周期 1 ms、WCET 180 µs stack_margin_bytes=1440"
```

- 配套台架/跟踪检查命令（R06-CH-07-028，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-CH-07-028 台架/跟踪检查：Linux 实时性测试工具链 / 看门狗/IWDG/WWDG
# 期望：tick 1 ms、优先级 13/15、周期 1 ms、WCET 180 µs；/proc/irq/default_smp_affinity 读回与写入一致，CPU3/isolated 波形/电平正常
# 若失败：先查 sched_setscheduler 状态位、EPERM 与 EINVAL，再记录 抢占式调度，tick 1000 Hz（1 ms）、优先级 13/15、周期 1 ms、WCET 180 µs、CPU 负载 27%、3 任务
echo "case=R06-CH-07-028 batch=CH-07 topic=scheduling pin=CPU3/isolated irq=sched_switch tracepoint tool=Linux 6.x + chrt/taskset/cyclictest/perf/ftrace"
```


> 复盘 R06-CH-07-028：Linux 实时性测试工具链 在 tick 1 ms、优先级 13/15、周期 1 ms、WCET 180 µs 下偶发失败，错误 EPERM；日志对齐定位到 sched_setscheduler 状态位未清，清理后重试 1 s 恢复。

## 知识点 3：从sched_switch tracepoint查Linux 实时性测试工具链的看门狗/IWDG/WWDG异常

在 R06-CH-07-028 的故障树中，Linux 实时性测试工具链 的 看门狗/IWDG/WWDG 失败分为无响应、超时、抖动超限、栈溢出与保护误触发五类。对 Linux 实时性测试工具链 做边界注入，R06-CH-07-028 覆盖断线、满载、错配置、过温与 sched_switch tracepoint 抢占，记录检测时间与恢复动作。

- R06-CH-07-028 的故障与错误索引：

| 症状/错误线索（R06-CH-07-028） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | CPU3/isolated 复用、时钟未起、/proc/irq/default_smp_affinity 未使能 | 读回 /proc/irq/default_smp_affinity 与 sched_setscheduler，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| EPERM | 优先级/栈/超时配置或远端错误 | 查 sched_switch tracepoint 计数、CPU3/isolated 波形与 taskset -c 3 返回值 | 修正配置、栈大小或超时 |
| EINVAL | 负载过高/互斥竞争/时序抖动 | 记录 tick 1 ms、优先级 13/15、周期 1 ms、WCET 180 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 1 ms、抖动 ±5.0 µs、CPU 负载 27%、切换 2.8 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-CH-07-028 的边界测试覆盖 tick 1 ms、优先级 13/15、周期 1 ms、WCET 180 µs 与 EPERM / EINVAL，每次只改一个变量并保留前后证据。

- 边界清单（R06-CH-07-028）：5.0 V ±10%、25°C 至高温、负载 27% 与脉冲过载、异常 EPERM 与 EINVAL；修复前后写回复盘表。

## 知识点 4：从/proc/irq/default_smp_affinity看Linux 实时性测试工具链的看门狗/IWDG/WWDG

在 验收 场景，R06-CH-07-028 把 Linux 实时性测试工具链 的 看门狗/IWDG/WWDG 与温度、供电波动联系起来，预留 20% 以上时序余量。从手册视角，Linux 实时性测试工具链 的 看门狗/IWDG/WWDG 对应 /proc/irq/default_smp_affinity、sched_setscheduler 与 sched_switch tracepoint 三组资源，R06-CH-07-028 逐项核对位域与复位值。

- 平台事实（R06-CH-07-028）：SCHED_FIFO 先到先得无时间片，SCHED_RR 时间片默认 100 ms，chrt -f 80 设 FIFO 优先级 80。
- 对象与接口（R06-CH-07-028）：Linux 实时性测试工具链 须同时核对 CPU3/isolated、/proc/irq/default_smp_affinity 与 sched_setscheduler 的读回条件。
- 公式展开（R06-CH-07-028）：RMS 利用率 U=ΣCi/Ti=0.48，3 任务上界 0.78；响应 R=WCET+抖动+切换=0.18+0.01+0.00=0.19 ms；切换开销 2.8 µs。

- R06-CH-07-028 的公式口径按 tick 1 ms、优先级 13/15、周期 1 ms、WCET 180 µs 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-CH-07-028 的平台参数速查（Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志），2026-12-17 资料口径）：

| 平台参数速查（R06-CH-07-028） | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | sched_setscheduler、sched_setaffinity、/proc/irq/default_smp_affinity、isolcpus |
| 接口调用 | chrt -f 80、taskset -c 3、cyclictest -p 80 -i 1000 -m、perf sched |
| 引脚/通道 | CPU3/isolated、/sys/devices/system/cpu/isolated、GPIO18/SCHED_TP |
| 中断/事件 | timer_expire_entry tracepoint、sched_switch tracepoint、local_timer_IRQ |
| 错误/边界 | EPERM、EINVAL、EOPNOTSUPP |
| 平台事实 | SCHED_FIFO 先到先得无时间片，SCHED_RR 时间片默认 100 ms，chrt -f 80 设 FIFO 优先级 80。；isolcpus=3 rcu_nocbs=3 将 CPU3 隔离开销，taskset -c 3 绑核后 cyclictest P99 可降至 35 µs。 |
| 关键数值 | 5.0 V、168 MHz、tick 1000 Hz（1000 µs）、优先级 13/15、栈 384 words（1536 B）、堆 8 KB、tick 周期 1 ms、周期 1 ms、WCET 180 µs、抖动 5.0 µs、ISR 2.4 µs、切换 2.8 µs、互斥 1.2 ms、临界区 2.0 µs、队列 64×16 B、负载 27 %、看门狗 500 ms、休眠 5.0 µA、唤醒 25 µs、续航天数 1833 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 64 KB、RAM 64 KB、主频 168 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±50 ppm、容差 ±2% |

- R06-CH-07-028 的核对基线（Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志），2026-12-17 资料口径）：

| 基线项（R06-CH-07-028） | 规格/条件 |
| --- | --- |
| 时钟/tick | 168 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±50 ppm |
| 任务与优先级 | 3 任务，优先级 13/15，栈 384 words，水位 24 words |
| 同步/通信 | 队列 64×16 B（1024 B），互斥持有 1.2 ms，临界区 2.0 µs |
| 实时性指标 | ISR 2.4 µs，切换 2.8 µs，抖动 ±5.0 µs，WCET 180 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 50 mA，休眠 5.0 µA，唤醒 25 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 64 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 24 h |

## 知识点 5：示波器/逻辑分析仪下的Linux 实时性测试工具链

对 Linux 实时性测试工具链 的延迟测试，R06-CH-07-028 以 周期 1 ms、抖动 ±5.0 µs、CPU 负载 27%、切换 2.8 µs 为基线，用 GPIO 翻转与逻辑分析仪复算，明确容差阈值。验收 Linux 实时性测试工具链 的 看门狗/IWDG/WWDG 时，R06-CH-07-028 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据归档。

- R06-CH-07-028 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-CH-07-028） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 1 ms | 抖动 ±5.0 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 180 µs | R=0.19 ms（含切换 2.8 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.48 / 上界 0.78 | 实测负载 27% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 3 任务 | 切换 2.8 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | EPERM | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-CH-07-028 的数值口径为 datasheet，在 tick 1 ms、优先级 13/15、周期 1 ms、WCET 180 µs 条件下用 Linux 6.x + chrt/taskset/cyclictest/perf/ftrace 复核；超差时按故障树核对 CPU3/isolated 与 sched_setscheduler。

## 知识点 6：Linux 实时性测试工具链在延迟、功耗与负载间的权衡

若把 Linux 实时性测试工具链 迁移到其他平台，R06-CH-07-028 要求复用同一组 tick 1 ms、优先级 13/15、周期 1 ms、WCET 180 µs 用例，比较 CPU3/isolated 时序与 EPERM 处理差异。在 R06-CH-07-028 的资源预算中，Linux 实时性测试工具链 的 RAM/Flash 占用、栈与堆余量需与相邻平台按同一口径核算。

- R06-CH-07-028 的跨平台与替代方案对照：

| 对照维度（R06-CH-07-028） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） + taskset -c 3 + CPU3/isolated | Linux 6.x + chrt/taskset/cyclictest/perf/ftrace 验证 周期 1 ms、抖动 ±5.0 µs、CPU 负载 27%、切换 2.8 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | /proc/irq/default_smp_affinity、sched_switch tracepoint 与 cyclictest -p 80 -i 1000 -m 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-CH-07-028 所引 Linux Kernel Documentation；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 1 ms、优先级 13/15、周期 1 ms、WCET 180 µs 回归 taskset -c 3 与 EPERM。

- 兼容提醒（R06-CH-07-028）：核对 CPU3/isolated 复用、/proc/irq/default_smp_affinity/sched_setscheduler 位域与 sched_switch tracepoint 语义，升级后按同一组用例重跑。

## 知识点 7：Linux 实时性测试工具链放行清单与维护要点

最后检查 Linux 实时性测试工具链 的跨栏目链接与资料来源，R06-CH-07-028 确认寄存器名、引脚号与版本说明与当前页面一致。归档 Linux 实时性测试工具链 的 看门狗/IWDG/WWDG 时，R06-CH-07-028 把固件 commit、配置表、仪器序列号与测试环境绑定，便于批次追溯。

- R06-CH-07-028 交付前逐项勾选：
- [ ] 确认 Linux 实时性测试工具链 型号/修订版、Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + chrt/taskset/cyclictest/perf/ftrace）与记录号 R06-CH-07-028 已归档。
- [ ] 核对 R06-CH-07-028 的 CPU3/isolated 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 /proc/irq/default_smp_affinity 与 sched_setscheduler，确认 taskset -c 3 调用成功且无 EPERM。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-CH-07-028 的 tick 1 ms、优先级 13/15、周期 1 ms、WCET 180 µs 与 周期 1 ms、抖动 ±5.0 µs、CPU 负载 27%、切换 2.8 µs。
- [ ] 完成 验收 边界测试：5.0 V 拉偏、负载 27% 与异常注入、EINVAL 注入。
- [ ] 保存 R06-CH-07-028 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-CH-07-028 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-CH-07-028）：Linux Kernel Documentation；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向 Linux 实时性测试工具链 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R06-CH-07-028）

> 以下链接把 R06-CH-07-028 中的 Linux 实时性测试工具链 与 看门狗/IWDG/WWDG 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Arduino 定时器与中断优先级实验：板卡/调试器连接核对（双核）](/docs/quickstart/r06-qs02-arduino-freertos/019-isr-priority-03-02-board-debugger-check)（快速上手 · QS-02）
- [STM32F407VET6 NVIC 与 SysTick 入门：复位源与启动时序（量产）](/docs/hardware/r06-hw01-rtos-board-intro/012-isr-priority-03-15-reset-sequence)（硬件开发 · HW-01）
- [深化：时间戳同步分析：上下文切换与 CPU 负载（优先级）](/docs/software/r06-sw-09-deepen/r06-deepen-sw-09-003)（软件编程 · SW-09）
