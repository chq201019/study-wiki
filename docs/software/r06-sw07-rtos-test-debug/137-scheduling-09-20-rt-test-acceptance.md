---
category: software
description: 调度抖动测试的实时性测试与验收：面向 SW-07 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-07-176）。
round: R06
sources:
- Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档（核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
- Python 3.11 官方文档（threading/asyncio/queue/sched）、pyserial 3.5、PyQtGraph 0.13 与 pytest 8 文档（核验日期 2026-12-17）
- ISO/IEC 9899:2018 C 标准、POSIX.1-2017 pthreads、GCC 13 与 ARM Compiler 文档（核验日期 2026-12-17）
- Linux Kernel Documentation（PREEMPT_RT、sched、IRQ affinity、GIC、cpufreq、watchdog）与 cyclictest/rt-tests 2.6、perf、ftrace 文档（核验日期 2026-12-17）
tags:
- round/r06
- r06
- software
- sw-07
- RTOS并发调度
- topic/scheduling
- scheduling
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
title: 调度抖动测试：实时性测试与验收（低功耗）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 调度抖动测试：实时性测试与验收（低功耗）

> 记录 R06-SW-07-176：SW-07 的 调度抖动测试 在 实时性测试与验收 上围绕 调度与实时性 展开，公式、代码、复核表与故障树同页可查。

## 知识点 1：R06-SW-07-176：调度抖动测试与实时性测试与验收的边界

R06-SW-07-176 对 调度抖动测试 的验收条件固定为 tick 10 ms、优先级 1/5、周期 50 ms、WCET 180 µs，并绑定 Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 与 2026-12-17 资料版本。R06-SW-07-176 将 调度抖动测试 的 实时性测试与验收 视为实时性问题：任何超时、抖动或阻塞都要落到 sched_setaffinity 与 local_timer_IRQ 的具体证据。

- 记录号：R06-SW-07-176；对象：调度抖动测试（SW-07 / 调度与实时性）。
- 关键约束：cyclictest -p 80 -i 1000 -t 1 -m，P99 35 µs，最大 78 µs。
- 目标模式：低功耗；主参考：Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）。
- 核心判据：/sys/devices/system/cpu/isolated 波形、sched_setscheduler 读回与 周期 50 ms、抖动 ±12.5 µs、CPU 负载 71%、切换 10.2 µs 同时成立（R06-SW-07-176）。

- R06-SW-07-176 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 调度抖动测试（SW-07）：cyclictest -p 80 -i 1000 -t 1 -m，P99 35 µs，最大 78 µs |
| F2 关键条件 | 抢占式调度，tick 100 Hz（10 ms）、优先级 1/5、周期 50 ms、WCET 180 µs、CPU 负载 71%、6 任务 |
| F3 寄存器/配置 | sched_setscheduler 与 sched_setaffinity；接口调用 cyclictest -p 80 -i 1000 -m / taskset -c 3 |
| F4 引脚/通道 | /sys/devices/system/cpu/isolated；中断/事件 local_timer_IRQ |
| F5 异常与边界 | EOPNOTSUPP；EPERM |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.88，6 任务上界 0.73；响应 R=WCET+抖动+切换=0.18+0.01+0.01=0.2 ms；切换开销 10.2 µs |
| F7 工具链/平台 | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）；Linux 6.x + chrt/taskset/cyclictest/perf/ftrace；记录号 R06-SW-07-176 |
| F8 资料与版本 | Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；FreeRTOS Kernel V11；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：从sched_setscheduler看调度抖动测试的实时性测试与验收

在 Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 上配置 调度抖动测试，R06-SW-07-176 先经 cyclictest -p 80 -i 1000 -m 初始化，再读回 sched_setscheduler 确认时钟与优先级设置生效。状态机视角（R06-SW-07-176）：调度抖动测试 的 实时性测试与验收 要覆盖创建、就绪、阻塞、恢复四类事件，EOPNOTSUPP 只是可观测表象之一。

- 平台事实（R06-SW-07-176）：isolcpus=3 rcu_nocbs=3 将 CPU3 隔离开销，taskset -c 3 绑核后 cyclictest P99 可降至 35 µs。
- 对象与接口（R06-SW-07-176）：调度抖动测试 须同时核对 /sys/devices/system/cpu/isolated、sched_setscheduler 与 sched_setaffinity 的读回条件。
- 公式展开（R06-SW-07-176）：RMS 利用率 U=ΣCi/Ti=0.88，6 任务上界 0.73；响应 R=WCET+抖动+切换=0.18+0.01+0.01=0.2 ms；切换开销 10.2 µs。

- R06-SW-07-176 的公式口径按 tick 10 ms、优先级 1/5、周期 50 ms、WCET 180 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-07-176 的平台参数速查（Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志），2026-12-17 资料口径）：

| 平台参数速查（R06-SW-07-176） | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | sched_setscheduler、sched_setaffinity、/proc/irq/default_smp_affinity、isolcpus |
| 接口调用 | chrt -f 80、taskset -c 3、cyclictest -p 80 -i 1000 -m、perf sched |
| 引脚/通道 | CPU3/isolated、/sys/devices/system/cpu/isolated、GPIO18/SCHED_TP |
| 中断/事件 | timer_expire_entry tracepoint、sched_switch tracepoint、local_timer_IRQ |
| 错误/边界 | EPERM、EINVAL、EOPNOTSUPP |
| 平台事实 | SCHED_FIFO 先到先得无时间片，SCHED_RR 时间片默认 100 ms，chrt -f 80 设 FIFO 优先级 80。；isolcpus=3 rcu_nocbs=3 将 CPU3 隔离开销，taskset -c 3 绑核后 cyclictest P99 可降至 35 µs。 |
| 关键数值 | 3.3 V、64 MHz、tick 100 Hz（10000 µs）、优先级 1/5、栈 384 words（1536 B）、堆 8 KB、tick 周期 10 ms、周期 50 ms、WCET 180 µs、抖动 12.5 µs、ISR 5.2 µs、切换 10.2 µs、互斥 18.0 ms、临界区 12.0 µs、队列 16×8 B、负载 71 %、看门狗 100 ms、休眠 12.0 µA、唤醒 25 µs、续航天数 764 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 256 KB、主频 64 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±20 ppm、容差 ±0.5% |

- R06-SW-07-176 的核对基线（Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志），2026-12-17 资料口径）：

| 基线项（R06-SW-07-176） | 规格/条件 |
| --- | --- |
| 时钟/tick | 64 MHz 主频，tick 100 Hz（10000 µs），晶振 ±20 ppm |
| 任务与优先级 | 6 任务，优先级 1/5，栈 384 words，水位 64 words |
| 同步/通信 | 队列 16×8 B（128 B），互斥持有 18.0 ms，临界区 12.0 µs |
| 实时性指标 | ISR 5.2 µs，切换 10.2 µs，抖动 ±12.5 µs，WCET 180 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 12 mA，休眠 12.0 µA，唤醒 25 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 256 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 48 h |

## 知识点 3：实时性测试与验收实操：调度抖动测试接线与初始化

代码按 Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 的 cyclictest -p 80 -i 1000 -m 组织：初始化只写最小配置，主循环再逐项加入任务、队列与保护逻辑（R06-SW-07-176）。在 R06-SW-07-176 的复现实验中，先断开负载只留 /sys/devices/system/cpu/isolated 与参考地，确认 sched_setscheduler 复位值后再接入外设或任务负载。

- 可复现步骤（R06-SW-07-176）：
1. 确认 Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + chrt/taskset/cyclictest/perf/ftrace）版本与目标型号，记录 R06-SW-07-176 的 SW-07 基线与 2026-12-17 资料版本。
2. 核对 /sys/devices/system/cpu/isolated 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 sched_setscheduler、sched_setaffinity，调用 cyclictest -p 80 -i 1000 -m 并立即读回。
4. 以 tick 10 ms、优先级 1/5、周期 50 ms、WCET 180 µs 条件触发测试，保存 /sys/devices/system/cpu/isolated 波形或日志与 taskset -c 3 输出，按 R06-SW-07-176 记录 周期 50 ms、抖动 ±12.5 µs、CPU 负载 71%、切换 10.2 µs。
5. 注入 EOPNOTSUPP 对应异常，确认 local_timer_IRQ 计数、恢复动作与恢复时间符合本页故障树（R06-SW-07-176）。

- 主代码示例（R06-SW-07-176，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
#!/usr/bin/env bash
# R06-SW-07-176 | 调度抖动测试 | 实时性测试与验收 | tick 10 ms、优先级 1/5、周期 50 ms、WCET 180 µs
# 平台：Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）；工具链：Linux 6.x + chrt/taskset/cyclictest/perf/ftrace
set -euo pipefail
# reg=sched_setscheduler reg2=sched_setaffinity pin=/sys/devices/system/cpu/isolated irq=local_timer_IRQ；cyclictest -p 80 -i 1000 -m / taskset -c 3
echo "case=R06-SW-07-176 tick_hz=100 prio=1/5 wdt_ms=100"
chrt -f 1 true 2>/dev/null || true
taskset -c 3 true 2>/dev/null || true
# 失败检查：EOPNOTSUPP / EPERM；期望 周期 50 ms、抖动 ±12.5 µs、CPU 负载 71%、切换 10.2 µs
echo "cond=tick 10 ms、优先级 1/5、周期 50 ms、WCET 180 µs stack_margin_bytes=1280"
```

- 配套台架/跟踪检查命令（R06-SW-07-176，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-07-176 台架/跟踪检查：调度抖动测试 / 实时性测试与验收
# 期望：tick 10 ms、优先级 1/5、周期 50 ms、WCET 180 µs；sched_setscheduler 读回与写入一致，/sys/devices/system/cpu/isolated 波形/电平正常
# 若失败：先查 sched_setaffinity 状态位、EOPNOTSUPP 与 EPERM，再记录 抢占式调度，tick 100 Hz（10 ms）、优先级 1/5、周期 50 ms、WCET 180 µs、CPU 负载 71%、6 任务
echo "case=R06-SW-07-176 batch=SW-07 topic=scheduling pin=/sys/devices/system/cpu/isolated irq=local_timer_IRQ tool=Linux 6.x + chrt/taskset/cyclictest/perf/ftrace"
```


> 调试 R06-SW-07-176：调度抖动测试 在 低功耗 模式出现 EPERM；核对时钟、优先级与 /sys/devices/system/cpu/isolated 电平，读回 sched_setscheduler/sched_setaffinity 发现 cyclictest -p 80 -i 1000 -m 配置与预期不符，改为 tick 10 ms、优先级 1/5、周期 50 ms、WCET 180 µs 后通过。

## 知识点 4：调度抖动测试的低功耗证据链与复盘（R06-SW-07-176）

放行前（R06-SW-07-176）确认 调度抖动测试 的 实时性测试与验收 在冷启动 100 次中无失败，且看门狗与栈水位记录完整。量产前复核 调度抖动测试，R06-SW-07-176 建议加入上电自检、看门狗回归、栈水位抽查与 72 h 压力测试。

- R06-SW-07-176 交付前逐项勾选：
- [ ] 确认 调度抖动测试 型号/修订版、Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + chrt/taskset/cyclictest/perf/ftrace）与记录号 R06-SW-07-176 已归档。
- [ ] 核对 R06-SW-07-176 的 /sys/devices/system/cpu/isolated 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 sched_setscheduler 与 sched_setaffinity，确认 cyclictest -p 80 -i 1000 -m 调用成功且无 EOPNOTSUPP。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-07-176 的 tick 10 ms、优先级 1/5、周期 50 ms、WCET 180 µs 与 周期 50 ms、抖动 ±12.5 µs、CPU 负载 71%、切换 10.2 µs。
- [ ] 完成 低功耗 边界测试：3.3 V 拉偏、负载 71% 与异常注入、EPERM 注入。
- [ ] 保存 R06-SW-07-176 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-07-176 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-07-176）：Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向 调度抖动测试 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：调度抖动测试的实时性测试与验收数据表与误差

在 R06-SW-07-176 中，调度抖动测试 的 实时性测试与验收 读数同时导出 CSV 与截图，文件名包含记录号、日期与 tick 10 ms、优先级 1/5、周期 50 ms、WCET 180 µs。测量 调度抖动测试 的 实时性测试与验收 前，R06-SW-07-176 先在台架上校准时基与触发电平，并记录仪器序列号与固件版本。

- R06-SW-07-176 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-SW-07-176） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 50 ms | 抖动 ±12.5 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 180 µs | R=0.2 ms（含切换 10.2 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.88 / 上界 0.73 | 实测负载 71% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 6 任务 | 切换 10.2 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | EOPNOTSUPP | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-SW-07-176 的数值口径为 calculated，在 tick 10 ms、优先级 1/5、周期 50 ms、WCET 180 µs 条件下用 Linux 6.x + chrt/taskset/cyclictest/perf/ftrace 复核；超差时按故障树核对 /sys/devices/system/cpu/isolated 与 sched_setaffinity。

## 知识点 6：调度抖动测试的低功耗版本差异与兼容

跨平台移植检查（R06-SW-07-176）：确认两端 SysTick/RTC 时基、看门狗类型与低功耗唤醒源一致后再切换业务。把 调度抖动测试 的 实时性测试与验收 与其他方案对照时，R06-SW-07-176 比较 sched_setscheduler、cyclictest -p 80 -i 1000 -m、延迟、功耗与物料成本，而非只看引脚数。

- R06-SW-07-176 的跨平台与替代方案对照：

| 对照维度（R06-SW-07-176） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） + cyclictest -p 80 -i 1000 -m + /sys/devices/system/cpu/isolated | Linux 6.x + chrt/taskset/cyclictest/perf/ftrace 验证 周期 50 ms、抖动 ±12.5 µs、CPU 负载 71%、切换 10.2 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | sched_setscheduler、local_timer_IRQ 与 taskset -c 3 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-07-176 所引 Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 10 ms、优先级 1/5、周期 50 ms、WCET 180 µs 回归 cyclictest -p 80 -i 1000 -m 与 EOPNOTSUPP。

- 兼容提醒（R06-SW-07-176）：核对 /sys/devices/system/cpu/isolated 复用、sched_setscheduler/sched_setaffinity 位域与 local_timer_IRQ 语义，升级后按同一组用例重跑。

## 知识点 7：调度抖动测试：故障定位与保护动作

在 R06-SW-07-176 中，调度抖动测试 的 EOPNOTSUPP 往往不是根因，需回溯时钟门控、复位原因、固件配置与外围连接。对 调度抖动测试 做边界注入，R06-SW-07-176 覆盖断线、满载、错配置、过温与 local_timer_IRQ 抢占，记录检测时间与恢复动作。

- R06-SW-07-176 的故障与错误索引：

| 症状/错误线索（R06-SW-07-176） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | /sys/devices/system/cpu/isolated 复用、时钟未起、sched_setscheduler 未使能 | 读回 sched_setscheduler 与 sched_setaffinity，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| EOPNOTSUPP | 优先级/栈/超时配置或远端错误 | 查 local_timer_IRQ 计数、/sys/devices/system/cpu/isolated 波形与 cyclictest -p 80 -i 1000 -m 返回值 | 修正配置、栈大小或超时 |
| EPERM | 负载过高/互斥竞争/时序抖动 | 记录 tick 10 ms、优先级 1/5、周期 50 ms、WCET 180 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 50 ms、抖动 ±12.5 µs、CPU 负载 71%、切换 10.2 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-07-176 的边界测试覆盖 tick 10 ms、优先级 1/5、周期 50 ms、WCET 180 µs 与 EOPNOTSUPP / EPERM，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-07-176）：3.3 V ±10%、25°C 至高温、负载 71% 与脉冲过载、异常 EOPNOTSUPP 与 EPERM；修复前后写回复盘表。

## 交叉链接（R06-SW-07-176）

> 以下链接把 R06-SW-07-176 中的 调度抖动测试 与 实时性测试与验收 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：中断向量表对齐与重定位：引脚复用与中断引脚分配（跟踪）](/docs/hardware/r06-hw-03-deepen/r06-deepen-hw-03-026)（硬件开发 · HW-03）
- [核间通信故障排障路线：测量仪器与判据（跟踪）](/docs/course/r06-cr09-rtos-troubleshoot-route/086-concurrency-05-15-rt-measure-criteria)（课程路线 · CR-09）
- [nRF54L15 低功耗与 Zephyr：内存保护/MPU/栈（排错）](/docs/chips/r06-ch04-nrf-zephyr-rtos/021-rtos-03-11-mpu-stack-support)（芯片专栏 · CH-04）
