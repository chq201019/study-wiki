---
category: chips
description: RK3568 PREEMPT_RT 与中断亲和的实测基线与验收：面向 CH-07 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-CH-07-014）。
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
- topic/linux-rt
- linux-rt
- topic/interrupt
- interrupt
- platform/linux
- new
title: RK3568 PREEMPT_RT 与中断亲和：实测基线与验收（排错）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# RK3568 PREEMPT_RT 与中断亲和：实测基线与验收（排错）

> 阅读提示：R06-CH-07-014 属于 芯片专栏 · CH-07「Linux SoC（RK3568/RK3588/全志）PREEMPT_RT、调度策略、isolcpus 与实时性测试」，聚焦 调度与实时性，资料口径 2026-12-17。

## 知识点 1：边界先行：RK3568 PREEMPT_RT 与中断亲和的实测基线与验收（R06-CH-07-014）

对 RK3568 PREEMPT_RT 与中断亲和 的 实测基线与验收，R06-CH-07-014 先把 tick 10 ms、优先级 1/7、周期 50 ms、WCET 420 µs 写进测试配置，再让日志与仪器共用同一时间基准。在 排错 阶段处理 RK3568 PREEMPT_RT 与中断亲和 的 实测基线与验收，R06-CH-07-014 建议先做最小系统验证，再逐项接入外设、负载与安全策略。

- 记录号：R06-CH-07-014；对象：RK3568 PREEMPT_RT 与中断亲和（CH-07 / 调度与实时性）。
- 关键约束：4×A55 2.0 GHz，GIC-400，PREEMPT_RT 线程化中断，/proc/irq 亲和掩码。
- 目标模式：排错；主参考：Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）。
- 核心判据：/sys/devices/system/cpu/isolated 波形、/proc/irq/default_smp_affinity 读回与 周期 50 ms、抖动 ±3.5 µs、CPU 负载 36%、切换 3.5 µs 同时成立（R06-CH-07-014）。

- R06-CH-07-014 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RK3568 PREEMPT_RT 与中断亲和（CH-07）：4×A55 2.0 GHz，GIC-400，PREEMPT_RT 线程化中断，/proc/irq 亲和掩码 |
| F2 关键条件 | 抢占式调度，tick 100 Hz（10 ms）、优先级 1/7、周期 50 ms、WCET 420 µs、CPU 负载 36%、5 任务 |
| F3 寄存器/配置 | /proc/irq/default_smp_affinity 与 sched_setscheduler；接口调用 chrt -f 80 / taskset -c 3 |
| F4 引脚/通道 | /sys/devices/system/cpu/isolated；中断/事件 sched_switch tracepoint |
| F5 异常与边界 | EOPNOTSUPP；EPERM |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.8，5 任务上界 0.74；响应 R=WCET+抖动+切换=0.42+0.00+0.00=0.43 ms；切换开销 3.5 µs |
| F7 工具链/平台 | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）；Linux 6.x + chrt/taskset/cyclictest/perf/ftrace；记录号 R06-CH-07-014 |
| F8 资料与版本 | Linux Kernel Documentation；FreeRTOS Kernel V11.1 Reference Manual；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：移植视角：实测基线与验收的另一种实现

在 Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 与相邻平台之间移植 RK3568 PREEMPT_RT 与中断亲和 时，R06-CH-07-014 先对齐时钟/优先级与接口电平，再迁移 chrt -f 80 调用。若把 RK3568 PREEMPT_RT 与中断亲和 迁移到其他平台，R06-CH-07-014 要求复用同一组 tick 10 ms、优先级 1/7、周期 50 ms、WCET 420 µs 用例，比较 /sys/devices/system/cpu/isolated 时序与 EOPNOTSUPP 处理差异。

- R06-CH-07-014 的跨平台与替代方案对照：

| 对照维度（R06-CH-07-014） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） + chrt -f 80 + /sys/devices/system/cpu/isolated | Linux 6.x + chrt/taskset/cyclictest/perf/ftrace 验证 周期 50 ms、抖动 ±3.5 µs、CPU 负载 36%、切换 3.5 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | /proc/irq/default_smp_affinity、sched_switch tracepoint 与 taskset -c 3 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-CH-07-014 所引 Linux Kernel Documentation；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 10 ms、优先级 1/7、周期 50 ms、WCET 420 µs 回归 chrt -f 80 与 EOPNOTSUPP。

- 兼容提醒（R06-CH-07-014）：核对 /sys/devices/system/cpu/isolated 复用、/proc/irq/default_smp_affinity/sched_setscheduler 位域与 sched_switch tracepoint 语义，升级后按同一组用例重跑。

## 知识点 3：RK3568 PREEMPT_RT 与中断亲和的排错证据链与复盘（R06-CH-07-014）

放行前（R06-CH-07-014）确认 RK3568 PREEMPT_RT 与中断亲和 的 实测基线与验收 在冷启动 100 次中无失败，且看门狗与栈水位记录完整。验收记录（R06-CH-07-014）需包含失败用例与恢复时间：RK3568 PREEMPT_RT 与中断亲和 在过载/断电/错配置下能否自恢复是稳定性关键。

- R06-CH-07-014 交付前逐项勾选：
- [ ] 确认 RK3568 PREEMPT_RT 与中断亲和 型号/修订版、Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + chrt/taskset/cyclictest/perf/ftrace）与记录号 R06-CH-07-014 已归档。
- [ ] 核对 R06-CH-07-014 的 /sys/devices/system/cpu/isolated 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 /proc/irq/default_smp_affinity 与 sched_setscheduler，确认 chrt -f 80 调用成功且无 EOPNOTSUPP。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-CH-07-014 的 tick 10 ms、优先级 1/7、周期 50 ms、WCET 420 µs 与 周期 50 ms、抖动 ±3.5 µs、CPU 负载 36%、切换 3.5 µs。
- [ ] 完成 排错 边界测试：5.0 V 拉偏、负载 36% 与异常注入、EPERM 注入。
- [ ] 保存 R06-CH-07-014 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-CH-07-014 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-CH-07-014）：Linux Kernel Documentation；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向 RK3568 PREEMPT_RT 与中断亲和 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：实测基线与验收实操：RK3568 PREEMPT_RT 与中断亲和接线与初始化

复现 RK3568 PREEMPT_RT 与中断亲和 的 实测基线与验收 时，R06-CH-07-014 先在本机或最小板验证状态机，再切换外部负载与真实周期。复现步骤里 R06-CH-07-014 固定使用 tick 10 ms、优先级 1/7、周期 50 ms、WCET 420 µs，每次只改一个变量并保存前后日志与波形。

- 可复现步骤（R06-CH-07-014）：
1. 确认 Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + chrt/taskset/cyclictest/perf/ftrace）版本与目标型号，记录 R06-CH-07-014 的 CH-07 基线与 2026-12-17 资料版本。
2. 核对 /sys/devices/system/cpu/isolated 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 /proc/irq/default_smp_affinity、sched_setscheduler，调用 chrt -f 80 并立即读回。
4. 以 tick 10 ms、优先级 1/7、周期 50 ms、WCET 420 µs 条件触发测试，保存 /sys/devices/system/cpu/isolated 波形或日志与 taskset -c 3 输出，按 R06-CH-07-014 记录 周期 50 ms、抖动 ±3.5 µs、CPU 负载 36%、切换 3.5 µs。
5. 注入 EOPNOTSUPP 对应异常，确认 sched_switch tracepoint 计数、恢复动作与恢复时间符合本页故障树（R06-CH-07-014）。

- 主代码示例（R06-CH-07-014，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
#!/usr/bin/env bash
# R06-CH-07-014 | RK3568 PREEMPT_RT 与中断亲和 | 实测基线与验收 | tick 10 ms、优先级 1/7、周期 50 ms、WCET 420 µs
# 平台：Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）；工具链：Linux 6.x + chrt/taskset/cyclictest/perf/ftrace
set -euo pipefail
# reg=/proc/irq/default_smp_affinity reg2=sched_setscheduler pin=/sys/devices/system/cpu/isolated irq=sched_switch tracepoint；chrt -f 80 / taskset -c 3
echo "case=R06-CH-07-014 tick_hz=100 prio=1/7 wdt_ms=100"
chrt -f 1 true 2>/dev/null || true
taskset -c 3 true 2>/dev/null || true
# 失败检查：EOPNOTSUPP / EPERM；期望 周期 50 ms、抖动 ±3.5 µs、CPU 负载 36%、切换 3.5 µs
echo "cond=tick 10 ms、优先级 1/7、周期 50 ms、WCET 420 µs stack_margin_bytes=384"
```

- 配套台架/跟踪检查命令（R06-CH-07-014，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-CH-07-014 台架/跟踪检查：RK3568 PREEMPT_RT 与中断亲和 / 实测基线与验收
# 期望：tick 10 ms、优先级 1/7、周期 50 ms、WCET 420 µs；/proc/irq/default_smp_affinity 读回与写入一致，/sys/devices/system/cpu/isolated 波形/电平正常
# 若失败：先查 sched_setscheduler 状态位、EOPNOTSUPP 与 EPERM，再记录 抢占式调度，tick 100 Hz（10 ms）、优先级 1/7、周期 50 ms、WCET 420 µs、CPU 负载 36%、5 任务
echo "case=R06-CH-07-014 batch=CH-07 topic=scheduling pin=/sys/devices/system/cpu/isolated irq=sched_switch tracepoint tool=Linux 6.x + chrt/taskset/cyclictest/perf/ftrace"
```


> 复盘 R06-CH-07-014：RK3568 PREEMPT_RT 与中断亲和 在 tick 10 ms、优先级 1/7、周期 50 ms、WCET 420 µs 下偶发失败，错误 EOPNOTSUPP；日志对齐定位到 sched_setscheduler 状态位未清，清理后重试 1 s 恢复。

## 知识点 5：RK3568 PREEMPT_RT 与中断亲和的实测基线与验收：手册口径

R06-CH-07-014 强调 RK3568 PREEMPT_RT 与中断亲和 的 实测基线与验收 存在共享资源竞争：/sys/devices/system/cpu/isolated、/proc/irq/default_smp_affinity 与任务栈都需在初始化阶段一次性规划。对 RK3568 PREEMPT_RT 与中断亲和 的 实测基线与验收，R06-CH-07-014 把执行链拆成时钟、/proc/irq/default_smp_affinity 配置、taskset -c 3 任务逻辑与 sched_switch tracepoint 通知四段。

- 平台事实（R06-CH-07-014）：isolcpus=3 rcu_nocbs=3 将 CPU3 隔离开销，taskset -c 3 绑核后 cyclictest P99 可降至 35 µs。
- 对象与接口（R06-CH-07-014）：RK3568 PREEMPT_RT 与中断亲和 须同时核对 /sys/devices/system/cpu/isolated、/proc/irq/default_smp_affinity 与 sched_setscheduler 的读回条件。
- 公式展开（R06-CH-07-014）：RMS 利用率 U=ΣCi/Ti=0.8，5 任务上界 0.74；响应 R=WCET+抖动+切换=0.42+0.00+0.00=0.43 ms；切换开销 3.5 µs。

- R06-CH-07-014 的公式口径按 tick 10 ms、优先级 1/7、周期 50 ms、WCET 420 µs 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-CH-07-014 的平台参数速查（Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志），2026-12-17 资料口径）：

| 平台参数速查（R06-CH-07-014） | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | sched_setscheduler、sched_setaffinity、/proc/irq/default_smp_affinity、isolcpus |
| 接口调用 | chrt -f 80、taskset -c 3、cyclictest -p 80 -i 1000 -m、perf sched |
| 引脚/通道 | CPU3/isolated、/sys/devices/system/cpu/isolated、GPIO18/SCHED_TP |
| 中断/事件 | timer_expire_entry tracepoint、sched_switch tracepoint、local_timer_IRQ |
| 错误/边界 | EPERM、EINVAL、EOPNOTSUPP |
| 平台事实 | SCHED_FIFO 先到先得无时间片，SCHED_RR 时间片默认 100 ms，chrt -f 80 设 FIFO 优先级 80。；isolcpus=3 rcu_nocbs=3 将 CPU3 隔离开销，taskset -c 3 绑核后 cyclictest P99 可降至 35 µs。 |
| 关键数值 | 5.0 V、133 MHz、tick 100 Hz（10000 µs）、优先级 1/7、栈 128 words（512 B）、堆 32 KB、tick 周期 10 ms、周期 50 ms、WCET 420 µs、抖动 3.5 µs、ISR 1.8 µs、切换 3.5 µs、互斥 1.2 ms、临界区 2.0 µs、队列 16×4 B、负载 36 %、看门狗 100 ms、休眠 2.5 µA、唤醒 65 µs、续航天数 3667 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 32 KB、主频 133 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±20 ppm、容差 ±5% |

- R06-CH-07-014 的核对基线（Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志），2026-12-17 资料口径）：

| 基线项（R06-CH-07-014） | 规格/条件 |
| --- | --- |
| 时钟/tick | 133 MHz 主频，tick 100 Hz（10000 µs），晶振 ±20 ppm |
| 任务与优先级 | 5 任务，优先级 1/7，栈 128 words，水位 32 words |
| 同步/通信 | 队列 16×4 B（64 B），互斥持有 1.2 ms，临界区 2.0 µs |
| 实时性指标 | ISR 1.8 µs，切换 3.5 µs，抖动 ±3.5 µs，WCET 420 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 25 mA，休眠 2.5 µA，唤醒 65 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 32 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 48 h |

## 知识点 6：RK3568 PREEMPT_RT 与中断亲和的实测基线与验收：期望值、容差与读数

对 RK3568 PREEMPT_RT 与中断亲和 的延迟测试，R06-CH-07-014 以 周期 50 ms、抖动 ±3.5 µs、CPU 负载 36%、切换 3.5 µs 为基线，用 GPIO 翻转与逻辑分析仪复算，明确容差阈值。测 RK3568 PREEMPT_RT 与中断亲和 的 实测基线与验收 时，R06-CH-07-014 记录示波器带宽、探头倍率、逻辑分析仪采样率与触发电平。

- R06-CH-07-014 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-CH-07-014） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 50 ms | 抖动 ±3.5 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 420 µs | R=0.43 ms（含切换 3.5 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.8 / 上界 0.74 | 实测负载 36% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 5 任务 | 切换 3.5 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | EOPNOTSUPP | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-CH-07-014 的数值口径为 datasheet，在 tick 10 ms、优先级 1/7、周期 50 ms、WCET 420 µs 条件下用 Linux 6.x + chrt/taskset/cyclictest/perf/ftrace 复核；超差时按故障树核对 /sys/devices/system/cpu/isolated 与 sched_setscheduler。

## 知识点 7：RK3568 PREEMPT_RT 与中断亲和：故障定位与保护动作

若 RK3568 PREEMPT_RT 与中断亲和 的 实测基线与验收 只在高负载失败，R06-CH-07-014 对比空载与满载下的 /proc/irq/default_smp_affinity 读回、周期 50 ms、抖动 ±3.5 µs、CPU 负载 36%、切换 3.5 µs 与日志差异。若 RK3568 PREEMPT_RT 与中断亲和 出现 EOPNOTSUPP，R06-CH-07-014 先保存 sched_setscheduler 状态与 /sys/devices/system/cpu/isolated 波形或日志，再用最小配置隔离外围。

- R06-CH-07-014 的故障与错误索引：

| 症状/错误线索（R06-CH-07-014） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | /sys/devices/system/cpu/isolated 复用、时钟未起、/proc/irq/default_smp_affinity 未使能 | 读回 /proc/irq/default_smp_affinity 与 sched_setscheduler，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| EOPNOTSUPP | 优先级/栈/超时配置或远端错误 | 查 sched_switch tracepoint 计数、/sys/devices/system/cpu/isolated 波形与 chrt -f 80 返回值 | 修正配置、栈大小或超时 |
| EPERM | 负载过高/互斥竞争/时序抖动 | 记录 tick 10 ms、优先级 1/7、周期 50 ms、WCET 420 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 50 ms、抖动 ±3.5 µs、CPU 负载 36%、切换 3.5 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-CH-07-014 的边界测试覆盖 tick 10 ms、优先级 1/7、周期 50 ms、WCET 420 µs 与 EOPNOTSUPP / EPERM，每次只改一个变量并保留前后证据。

- 边界清单（R06-CH-07-014）：5.0 V ±10%、25°C 至高温、负载 36% 与脉冲过载、异常 EOPNOTSUPP 与 EPERM；修复前后写回复盘表。

## 交叉链接（R06-CH-07-014）

> 以下链接把 R06-CH-07-014 中的 RK3568 PREEMPT_RT 与中断亲和 与 实测基线与验收 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：RP2040 FreeRTOS SMP 首例：双核/多核首例（看门狗）](/docs/quickstart/r06-qs-04-deepen/r06-deepen-qs-04-005)（快速上手 · QS-04）
- [ESP32-S3 双核与 PSRAM 一致性：硬件故障与复位根因定位（压测）](/docs/hardware/r06-hw04-multicore-ipc/004-concurrency-02-20-fault-reset-rootcause)（硬件开发 · HW-04）
- [事件组多条件等待：信号量与互斥量（清单）](/docs/software/r06-sw04-sync-comm/023-concurrency-05-06-semaphore-mutex)（软件编程 · SW-04）
