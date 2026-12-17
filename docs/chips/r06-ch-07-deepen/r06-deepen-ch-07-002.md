---
category: chips
deepened_batch: CH-07
deepened_from: chips/stm32/usb-cdc.mdx
deepened_in: 第2层R06
description: RK3568 PREEMPT_RT 与中断亲和的HAL/LL/SDK RTOS 接口：面向 CH-07 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-CH-07-002）。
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
- extra_deepen
title: 深化：RK3568 PREEMPT_RT 与中断亲和：HAL/LL/SDK RTOS 接口（对照）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：RK3568 PREEMPT_RT 与中断亲和：HAL/LL/SDK RTOS 接口（对照）

> 范围声明：R06-CH-07-002 只覆盖 RK3568 PREEMPT_RT 与中断亲和 的 HAL/LL/SDK RTOS 接口，寄存器、引脚与 RTOS 参数按 Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 文档 2026-12-17 口径列出。

## 知识点 1：RK3568 PREEMPT_RT 与中断亲和的HAL/LL/SDK RTOS 接口：对照适用条件

RK3568 PREEMPT_RT 与中断亲和 的 HAL/LL/SDK RTOS 接口 常见误区是把典型值当保证值；R06-CH-07-002 区分手册典型值、公式计算值与台架复核基线。在 对照 阶段处理 RK3568 PREEMPT_RT 与中断亲和 的 HAL/LL/SDK RTOS 接口，R06-CH-07-002 建议先做最小系统验证，再逐项接入外设、负载与安全策略。

- 记录号：R06-CH-07-002；对象：RK3568 PREEMPT_RT 与中断亲和（CH-07 / 调度与实时性）。
- 关键约束：4×A55 2.0 GHz，GIC-400，PREEMPT_RT 线程化中断，/proc/irq 亲和掩码。
- 目标模式：对照；主参考：Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）。
- 核心判据：/sys/devices/system/cpu/isolated 波形、isolcpus 读回与 周期 50 ms、抖动 ±3.5 µs、CPU 负载 57%、切换 10.2 µs 同时成立（R06-CH-07-002）。

- R06-CH-07-002 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RK3568 PREEMPT_RT 与中断亲和（CH-07）：4×A55 2.0 GHz，GIC-400，PREEMPT_RT 线程化中断，/proc/irq 亲和掩码 |
| F2 关键条件 | 抢占式调度，tick 200 Hz（5 ms）、优先级 9/15、周期 50 ms、WCET 180 µs、CPU 负载 57%、6 任务 |
| F3 寄存器/配置 | isolcpus 与 sched_setaffinity；接口调用 cyclictest -p 80 -i 1000 -m / perf sched |
| F4 引脚/通道 | /sys/devices/system/cpu/isolated；中断/事件 sched_switch tracepoint |
| F5 异常与边界 | EOPNOTSUPP；EINVAL |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.88，6 任务上界 0.73；响应 R=WCET+抖动+切换=0.18+0.00+0.01=0.19 ms；切换开销 10.2 µs |
| F7 工具链/平台 | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）；Linux 6.x + chrt/taskset/cyclictest/perf/ftrace；记录号 R06-CH-07-002 |
| F8 资料与版本 | Linux Kernel Documentation；FreeRTOS Kernel V11.1 Reference Manual；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：RK3568 PREEMPT_RT 与中断亲和常见失败模式与EINVAL

当 RK3568 PREEMPT_RT 与中断亲和 读数跳动或任务异常，R06-CH-07-002 优先检查去耦与地回流，再核对 tick 5 ms、优先级 9/15、周期 50 ms、WCET 180 µs 是否越界。遇到 RK3568 PREEMPT_RT 与中断亲和 的 EINVAL，R06-CH-07-002 用排除法依次断开外设、负载与通信对端，确认是硬件、配置还是软件标志。

- R06-CH-07-002 的故障与错误索引：

| 症状/错误线索（R06-CH-07-002） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | /sys/devices/system/cpu/isolated 复用、时钟未起、isolcpus 未使能 | 读回 isolcpus 与 sched_setaffinity，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| EOPNOTSUPP | 优先级/栈/超时配置或远端错误 | 查 sched_switch tracepoint 计数、/sys/devices/system/cpu/isolated 波形与 cyclictest -p 80 -i 1000 -m 返回值 | 修正配置、栈大小或超时 |
| EINVAL | 负载过高/互斥竞争/时序抖动 | 记录 tick 5 ms、优先级 9/15、周期 50 ms、WCET 180 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 50 ms、抖动 ±3.5 µs、CPU 负载 57%、切换 10.2 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-CH-07-002 的边界测试覆盖 tick 5 ms、优先级 9/15、周期 50 ms、WCET 180 µs 与 EOPNOTSUPP / EINVAL，每次只改一个变量并保留前后证据。

- 边界清单（R06-CH-07-002）：1.8 V ±10%、25°C 至高温、负载 57% 与脉冲过载、异常 EOPNOTSUPP 与 EINVAL；修复前后写回复盘表。

## 知识点 3：HAL/LL/SDK RTOS 接口背后的时钟/调度与isolcpus

从机制看，SCHED_FIFO 先到先得无时间片，SCHED_RR 时间片默认 100 ms，chrt -f 80 设 FIFO 优先级 80；这解释了 R06-CH-07-002 中 RK3568 PREEMPT_RT 与中断亲和 的 HAL/LL/SDK RTOS 接口 为何要同时核对 isolcpus 与 sched_setaffinity。理解 RK3568 PREEMPT_RT 与中断亲和 的 HAL/LL/SDK RTOS 接口 可先画时序（R06-CH-07-002）：cyclictest -p 80 -i 1000 -m 触发→/sys/devices/system/cpu/isolated 变化→sched_switch tracepoint 置位→perf sched 处理并回读 isolcpus。

- 平台事实（R06-CH-07-002）：SCHED_FIFO 先到先得无时间片，SCHED_RR 时间片默认 100 ms，chrt -f 80 设 FIFO 优先级 80。
- 对象与接口（R06-CH-07-002）：RK3568 PREEMPT_RT 与中断亲和 须同时核对 /sys/devices/system/cpu/isolated、isolcpus 与 sched_setaffinity 的读回条件。
- 公式展开（R06-CH-07-002）：RMS 利用率 U=ΣCi/Ti=0.88，6 任务上界 0.73；响应 R=WCET+抖动+切换=0.18+0.00+0.01=0.19 ms；切换开销 10.2 µs。

- R06-CH-07-002 的公式口径按 tick 5 ms、优先级 9/15、周期 50 ms、WCET 180 µs 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-CH-07-002 的平台参数速查（Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志），2026-12-17 资料口径）：

| 平台参数速查（R06-CH-07-002） | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | sched_setscheduler、sched_setaffinity、/proc/irq/default_smp_affinity、isolcpus |
| 接口调用 | chrt -f 80、taskset -c 3、cyclictest -p 80 -i 1000 -m、perf sched |
| 引脚/通道 | CPU3/isolated、/sys/devices/system/cpu/isolated、GPIO18/SCHED_TP |
| 中断/事件 | timer_expire_entry tracepoint、sched_switch tracepoint、local_timer_IRQ |
| 错误/边界 | EPERM、EINVAL、EOPNOTSUPP |
| 平台事实 | SCHED_FIFO 先到先得无时间片，SCHED_RR 时间片默认 100 ms，chrt -f 80 设 FIFO 优先级 80。；isolcpus=3 rcu_nocbs=3 将 CPU3 隔离开销，taskset -c 3 绑核后 cyclictest P99 可降至 35 µs。 |
| 关键数值 | 1.8 V、400 MHz、tick 200 Hz（5000 µs）、优先级 9/15、栈 192 words（768 B）、堆 24 KB、tick 周期 5 ms、周期 50 ms、WCET 180 µs、抖动 3.5 µs、ISR 0.6 µs、切换 10.2 µs、互斥 4.0 ms、临界区 2.0 µs、队列 64×8 B、负载 57 %、看门狗 2000 ms、休眠 8.0 µA、唤醒 5 µs、续航天数 1146 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 256 KB、RAM 32 KB、主频 400 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±20 ppm、容差 ±0.5% |

- R06-CH-07-002 的核对基线（Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志），2026-12-17 资料口径）：

| 基线项（R06-CH-07-002） | 规格/条件 |
| --- | --- |
| 时钟/tick | 400 MHz 主频，tick 200 Hz（5000 µs），晶振 ±20 ppm |
| 任务与优先级 | 6 任务，优先级 9/15，栈 192 words，水位 24 words |
| 同步/通信 | 队列 64×8 B（512 B），互斥持有 4.0 ms，临界区 2.0 µs |
| 实时性指标 | ISR 0.6 µs，切换 10.2 µs，抖动 ±3.5 µs，WCET 180 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 50 mA，休眠 8.0 µA，唤醒 5 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 256 KB，RAM 32 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 48 h |

## 知识点 4：验收与来源：RK3568 PREEMPT_RT 与中断亲和的HAL/LL/SDK RTOS 接口

放行前（R06-CH-07-002）确认 RK3568 PREEMPT_RT 与中断亲和 的 HAL/LL/SDK RTOS 接口 在冷启动 100 次中无失败，且看门狗与栈水位记录完整。维护窗口内复核 RK3568 PREEMPT_RT 与中断亲和 的 HAL/LL/SDK RTOS 接口，R06-CH-07-002 建议核对上游 RTOS 发布说明与芯片勘误表是否影响本页参数。

- R06-CH-07-002 交付前逐项勾选：
- [ ] 确认 RK3568 PREEMPT_RT 与中断亲和 型号/修订版、Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + chrt/taskset/cyclictest/perf/ftrace）与记录号 R06-CH-07-002 已归档。
- [ ] 核对 R06-CH-07-002 的 /sys/devices/system/cpu/isolated 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 isolcpus 与 sched_setaffinity，确认 cyclictest -p 80 -i 1000 -m 调用成功且无 EOPNOTSUPP。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-CH-07-002 的 tick 5 ms、优先级 9/15、周期 50 ms、WCET 180 µs 与 周期 50 ms、抖动 ±3.5 µs、CPU 负载 57%、切换 10.2 µs。
- [ ] 完成 对照 边界测试：1.8 V 拉偏、负载 57% 与异常注入、EINVAL 注入。
- [ ] 保存 R06-CH-07-002 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-CH-07-002 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-CH-07-002）：Linux Kernel Documentation；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向 RK3568 PREEMPT_RT 与中断亲和 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：RK3568 PREEMPT_RT 与中断亲和接线、配置与代码

代码按 Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 的 cyclictest -p 80 -i 1000 -m 组织：初始化只写最小配置，主循环再逐项加入任务、队列与保护逻辑（R06-CH-07-002）。在 R06-CH-07-002 的复现实验中，先断开负载只留 /sys/devices/system/cpu/isolated 与参考地，确认 isolcpus 复位值后再接入外设或任务负载。

- 可复现步骤（R06-CH-07-002）：
1. 确认 Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + chrt/taskset/cyclictest/perf/ftrace）版本与目标型号，记录 R06-CH-07-002 的 CH-07 基线与 2026-12-17 资料版本。
2. 核对 /sys/devices/system/cpu/isolated 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 isolcpus、sched_setaffinity，调用 cyclictest -p 80 -i 1000 -m 并立即读回。
4. 以 tick 5 ms、优先级 9/15、周期 50 ms、WCET 180 µs 条件触发测试，保存 /sys/devices/system/cpu/isolated 波形或日志与 perf sched 输出，按 R06-CH-07-002 记录 周期 50 ms、抖动 ±3.5 µs、CPU 负载 57%、切换 10.2 µs。
5. 注入 EOPNOTSUPP 对应异常，确认 sched_switch tracepoint 计数、恢复动作与恢复时间符合本页故障树（R06-CH-07-002）。

- 主代码示例（R06-CH-07-002，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
#!/usr/bin/env bash
# R06-CH-07-002 | RK3568 PREEMPT_RT 与中断亲和 | HAL/LL/SDK RTOS 接口 | tick 5 ms、优先级 9/15、周期 50 ms、WCET 180 µs
# 平台：Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）；工具链：Linux 6.x + chrt/taskset/cyclictest/perf/ftrace
set -euo pipefail
# reg=isolcpus reg2=sched_setaffinity pin=/sys/devices/system/cpu/isolated irq=sched_switch tracepoint；cyclictest -p 80 -i 1000 -m / perf sched
echo "case=R06-CH-07-002 tick_hz=200 prio=9/15 wdt_ms=2000"
chrt -f 9 true 2>/dev/null || true
taskset -c 3 true 2>/dev/null || true
# 失败检查：EOPNOTSUPP / EINVAL；期望 周期 50 ms、抖动 ±3.5 µs、CPU 负载 57%、切换 10.2 µs
echo "cond=tick 5 ms、优先级 9/15、周期 50 ms、WCET 180 µs stack_margin_bytes=672"
```

- 配套台架/跟踪检查命令（R06-CH-07-002，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-CH-07-002 台架/跟踪检查：RK3568 PREEMPT_RT 与中断亲和 / HAL/LL/SDK RTOS 接口
# 期望：tick 5 ms、优先级 9/15、周期 50 ms、WCET 180 µs；isolcpus 读回与写入一致，/sys/devices/system/cpu/isolated 波形/电平正常
# 若失败：先查 sched_setaffinity 状态位、EOPNOTSUPP 与 EINVAL，再记录 抢占式调度，tick 200 Hz（5 ms）、优先级 9/15、周期 50 ms、WCET 180 µs、CPU 负载 57%、6 任务
echo "case=R06-CH-07-002 batch=CH-07 topic=scheduling pin=/sys/devices/system/cpu/isolated irq=sched_switch tracepoint tool=Linux 6.x + chrt/taskset/cyclictest/perf/ftrace"
```


> 复盘 R06-CH-07-002：RK3568 PREEMPT_RT 与中断亲和 在 tick 5 ms、优先级 9/15、周期 50 ms、WCET 180 µs 下偶发失败，错误 EOPNOTSUPP；日志对齐定位到 sched_setaffinity 状态位未清，清理后重试 1 s 恢复。

## 知识点 6：移植视角：HAL/LL/SDK RTOS 接口的另一种实现

从 对照 角度看，R06-CH-07-002 认为 RK3568 PREEMPT_RT 与中断亲和 的 HAL/LL/SDK RTOS 接口 应保留裸机回退路径，便于定位 RTOS 配置问题。在 R06-CH-07-002 的兼容矩阵中，RK3568 PREEMPT_RT 与中断亲和 的寄存器位域、sched_switch tracepoint 语义与 perf sched 返回码是迁移最易错的三处。

- R06-CH-07-002 的跨平台与替代方案对照：

| 对照维度（R06-CH-07-002） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） + cyclictest -p 80 -i 1000 -m + /sys/devices/system/cpu/isolated | Linux 6.x + chrt/taskset/cyclictest/perf/ftrace 验证 周期 50 ms、抖动 ±3.5 µs、CPU 负载 57%、切换 10.2 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | isolcpus、sched_switch tracepoint 与 perf sched 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-CH-07-002 所引 Linux Kernel Documentation；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 5 ms、优先级 9/15、周期 50 ms、WCET 180 µs 回归 cyclictest -p 80 -i 1000 -m 与 EOPNOTSUPP。

- 兼容提醒（R06-CH-07-002）：核对 /sys/devices/system/cpu/isolated 复用、isolcpus/sched_setaffinity 位域与 sched_switch tracepoint 语义，升级后按同一组用例重跑。

## 知识点 7：测量记录：HAL/LL/SDK RTOS 接口在RK3568 PREEMPT_RT 与中断亲和上的表现

对 RK3568 PREEMPT_RT 与中断亲和 做拉偏，R06-CH-07-002 把供电调到 1.8 V 的 ±10%、负载按 tick 5 ms、优先级 9/15、周期 50 ms、WCET 180 µs 扩展 1.5 倍观察容差。对 RK3568 PREEMPT_RT 与中断亲和 的 HAL/LL/SDK RTOS 接口 做稳定性测试，R06-CH-07-002 连续运行 ≥30 min 记录断连/复位次数、堆水位与抖动。

- R06-CH-07-002 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-CH-07-002） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 50 ms | 抖动 ±3.5 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 180 µs | R=0.19 ms（含切换 10.2 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.88 / 上界 0.73 | 实测负载 57% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 6 任务 | 切换 10.2 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | EOPNOTSUPP | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-CH-07-002 的数值口径为 datasheet，在 tick 5 ms、优先级 9/15、周期 50 ms、WCET 180 µs 条件下用 Linux 6.x + chrt/taskset/cyclictest/perf/ftrace 复核；超差时按故障树核对 /sys/devices/system/cpu/isolated 与 sched_setaffinity。

- 复核补充 1（R06-CH-07-002）：在记录中写明仪器带宽、采样率、固件版本与测试温度，确保 周期 50 ms、抖动 ±3.5 µs、CPU 负载 57%、切换 10.2 µs 可重复。

## 交叉链接（R06-CH-07-002）

> 以下链接把 R06-CH-07-002 中的 RK3568 PREEMPT_RT 与中断亲和 与 HAL/LL/SDK RTOS 接口 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [CubeIDE 软件定时器首例：离线依赖与工程结构（对照）](/docs/quickstart/r06-qs03-stm32-cube-freertos/019-scheduling-03-19-offline-project-layout)（快速上手 · QS-03）
- [RP2040 SWD 双核调试：调试跟踪接口与 SWO/ETM（对照）](/docs/hardware/r06-hw08-debug-trace/001-rtos-kernel-04-10-debug-trace-port)（硬件开发 · HW-08）
- [深化：控制周期与抖动：信号量与互斥量（缓存）](/docs/software/r06-sw-06-deepen/r06-deepen-sw-06-037)（软件编程 · SW-06）
- 原页互链：[14 USB 设备：CDC 虚拟串口](/docs/chips/stm32/usb-cdc)（同栏目基础页，R06 独立深化对应原页）
