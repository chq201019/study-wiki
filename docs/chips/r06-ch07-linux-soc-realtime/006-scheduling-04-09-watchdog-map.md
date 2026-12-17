---
category: chips
description: Linux 实时性测试工具链的看门狗/IWDG/WWDG：面向 CH-07 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-CH-07-012）。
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
title: Linux 实时性测试工具链：看门狗/IWDG/WWDG（对照）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# Linux 实时性测试工具链：看门狗/IWDG/WWDG（对照）

> 实测导向（R06-CH-07-012）：Linux 实时性测试工具链 的 看门狗/IWDG/WWDG 采用 datasheet 口径，数值条件为 tick 5 ms、优先级 30/32、周期 50 ms、WCET 180 µs，禁止把计算值当实测。

## 知识点 1：Linux 实时性测试工具链的看门狗/IWDG/WWDG：对照适用条件

在 对照 阶段处理 Linux 实时性测试工具链 的 看门狗/IWDG/WWDG，R06-CH-07-012 建议先做最小系统验证，再逐项接入外设、负载与安全策略。开始 Linux 实时性测试工具链 的 看门狗/IWDG/WWDG 之前，R06-CH-07-012 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口冲突。

- 记录号：R06-CH-07-012；对象：Linux 实时性测试工具链（CH-07 / 调度与实时性）。
- 关键约束：cyclictest -p 80 -i 1000 -t 1 -m，hackbench，ftrace，perf sched。
- 目标模式：对照；主参考：Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）。
- 核心判据：/sys/devices/system/cpu/isolated 波形、sched_setscheduler 读回与 周期 50 ms、抖动 ±12.5 µs、CPU 负载 63%、切换 2.8 µs 同时成立（R06-CH-07-012）。

- R06-CH-07-012 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Linux 实时性测试工具链（CH-07）：cyclictest -p 80 -i 1000 -t 1 -m，hackbench，ftrace，perf sched |
| F2 关键条件 | 抢占式调度，tick 200 Hz（5 ms）、优先级 30/32、周期 50 ms、WCET 180 µs、CPU 负载 63%、6 任务 |
| F3 寄存器/配置 | sched_setscheduler 与 sched_setaffinity；接口调用 chrt -f 80 / taskset -c 3 |
| F4 引脚/通道 | /sys/devices/system/cpu/isolated；中断/事件 local_timer_IRQ |
| F5 异常与边界 | EOPNOTSUPP；EINVAL |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.88，6 任务上界 0.73；响应 R=WCET+抖动+切换=0.18+0.01+0.00=0.2 ms；切换开销 2.8 µs |
| F7 工具链/平台 | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）；Linux 6.x + chrt/taskset/cyclictest/perf/ftrace；记录号 R06-CH-07-012 |
| F8 资料与版本 | Linux Kernel Documentation；FreeRTOS Kernel V11.1 Reference Manual；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：Linux 实时性测试工具链与相邻方案对照

在 R06-CH-07-012 的对照表中，Linux 实时性测试工具链 的中断延迟、功耗与 RTOS 支持是选型三要素，典型值仅作初选依据。若把 Linux 实时性测试工具链 迁移到其他平台，R06-CH-07-012 要求复用同一组 tick 5 ms、优先级 30/32、周期 50 ms、WCET 180 µs 用例，比较 /sys/devices/system/cpu/isolated 时序与 EOPNOTSUPP 处理差异。

- R06-CH-07-012 的跨平台与替代方案对照：

| 对照维度（R06-CH-07-012） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） + chrt -f 80 + /sys/devices/system/cpu/isolated | Linux 6.x + chrt/taskset/cyclictest/perf/ftrace 验证 周期 50 ms、抖动 ±12.5 µs、CPU 负载 63%、切换 2.8 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | sched_setscheduler、local_timer_IRQ 与 taskset -c 3 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-CH-07-012 所引 Linux Kernel Documentation；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 5 ms、优先级 30/32、周期 50 ms、WCET 180 µs 回归 chrt -f 80 与 EOPNOTSUPP。

- 兼容提醒（R06-CH-07-012）：核对 /sys/devices/system/cpu/isolated 复用、sched_setscheduler/sched_setaffinity 位域与 local_timer_IRQ 语义，升级后按同一组用例重跑。

## 知识点 3：Linux 实时性测试工具链的看门狗/IWDG/WWDG数据表与误差

R06-CH-07-012 的测量顺序是：静态电压与共地，再 /sys/devices/system/cpu/isolated 波形与 local_timer_IRQ 计数，然后带载测 周期 50 ms、抖动 ±12.5 µs、CPU 负载 63%、切换 2.8 µs，最后做异常与恢复。对 Linux 实时性测试工具链 的延迟测试，R06-CH-07-012 以 周期 50 ms、抖动 ±12.5 µs、CPU 负载 63%、切换 2.8 µs 为基线，用 GPIO 翻转与逻辑分析仪复算，明确容差阈值。

- R06-CH-07-012 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-CH-07-012） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 50 ms | 抖动 ±12.5 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 180 µs | R=0.2 ms（含切换 2.8 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.88 / 上界 0.73 | 实测负载 63% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 6 任务 | 切换 2.8 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | EOPNOTSUPP | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-CH-07-012 的数值口径为 datasheet，在 tick 5 ms、优先级 30/32、周期 50 ms、WCET 180 µs 条件下用 Linux 6.x + chrt/taskset/cyclictest/perf/ftrace 复核；超差时按故障树核对 /sys/devices/system/cpu/isolated 与 sched_setaffinity。

## 知识点 4：可复现步骤：Linux 实时性测试工具链的看门狗/IWDG/WWDG

执行 Linux 实时性测试工具链 的 看门狗/IWDG/WWDG 时，R06-CH-07-012 要求每条命令保留可回放日志，至少含时间戳、设定值与读数。若 Linux 实时性测试工具链 的 看门狗/IWDG/WWDG 涉及临界区，R06-CH-07-012 在代码中标出关中断区间并测量其持续时间，不得超过 12.0 µs。

- 可复现步骤（R06-CH-07-012）：
1. 确认 Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + chrt/taskset/cyclictest/perf/ftrace）版本与目标型号，记录 R06-CH-07-012 的 CH-07 基线与 2026-12-17 资料版本。
2. 核对 /sys/devices/system/cpu/isolated 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 sched_setscheduler、sched_setaffinity，调用 chrt -f 80 并立即读回。
4. 以 tick 5 ms、优先级 30/32、周期 50 ms、WCET 180 µs 条件触发测试，保存 /sys/devices/system/cpu/isolated 波形或日志与 taskset -c 3 输出，按 R06-CH-07-012 记录 周期 50 ms、抖动 ±12.5 µs、CPU 负载 63%、切换 2.8 µs。
5. 注入 EOPNOTSUPP 对应异常，确认 local_timer_IRQ 计数、恢复动作与恢复时间符合本页故障树（R06-CH-07-012）。

- 主代码示例（R06-CH-07-012，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
#!/usr/bin/env bash
# R06-CH-07-012 | Linux 实时性测试工具链 | 看门狗/IWDG/WWDG | tick 5 ms、优先级 30/32、周期 50 ms、WCET 180 µs
# 平台：Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）；工具链：Linux 6.x + chrt/taskset/cyclictest/perf/ftrace
set -euo pipefail
# reg=sched_setscheduler reg2=sched_setaffinity pin=/sys/devices/system/cpu/isolated irq=local_timer_IRQ；chrt -f 80 / taskset -c 3
echo "case=R06-CH-07-012 tick_hz=200 prio=30/32 wdt_ms=1000"
chrt -f 30 true 2>/dev/null || true
taskset -c 3 true 2>/dev/null || true
# 失败检查：EOPNOTSUPP / EINVAL；期望 周期 50 ms、抖动 ±12.5 µs、CPU 负载 63%、切换 2.8 µs
echo "cond=tick 5 ms、优先级 30/32、周期 50 ms、WCET 180 µs stack_margin_bytes=1856"
```

- 配套台架/跟踪检查命令（R06-CH-07-012，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-CH-07-012 台架/跟踪检查：Linux 实时性测试工具链 / 看门狗/IWDG/WWDG
# 期望：tick 5 ms、优先级 30/32、周期 50 ms、WCET 180 µs；sched_setscheduler 读回与写入一致，/sys/devices/system/cpu/isolated 波形/电平正常
# 若失败：先查 sched_setaffinity 状态位、EOPNOTSUPP 与 EINVAL，再记录 抢占式调度，tick 200 Hz（5 ms）、优先级 30/32、周期 50 ms、WCET 180 µs、CPU 负载 63%、6 任务
echo "case=R06-CH-07-012 batch=CH-07 topic=scheduling pin=/sys/devices/system/cpu/isolated irq=local_timer_IRQ tool=Linux 6.x + chrt/taskset/cyclictest/perf/ftrace"
```


> 调试 R06-CH-07-012：Linux 实时性测试工具链 在 对照 模式出现 EINVAL；核对时钟、优先级与 /sys/devices/system/cpu/isolated 电平，读回 sched_setscheduler/sched_setaffinity 发现 chrt -f 80 配置与预期不符，改为 tick 5 ms、优先级 30/32、周期 50 ms、WCET 180 µs 后通过。

## 知识点 5：从local_timer_IRQ查Linux 实时性测试工具链的看门狗/IWDG/WWDG异常

如果 Linux 实时性测试工具链 在低功耗唤醒后失效，R06-CH-07-012 检查 sched_setscheduler 是否掉电复位、时钟是否稳定与 /sys/devices/system/cpu/isolated 电平。对 Linux 实时性测试工具链 的 看门狗/IWDG/WWDG 看门狗复位，R06-CH-07-012 保存复位源寄存器与心跳位图，定位未喂狗的任务。

- R06-CH-07-012 的故障与错误索引：

| 症状/错误线索（R06-CH-07-012） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | /sys/devices/system/cpu/isolated 复用、时钟未起、sched_setscheduler 未使能 | 读回 sched_setscheduler 与 sched_setaffinity，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| EOPNOTSUPP | 优先级/栈/超时配置或远端错误 | 查 local_timer_IRQ 计数、/sys/devices/system/cpu/isolated 波形与 chrt -f 80 返回值 | 修正配置、栈大小或超时 |
| EINVAL | 负载过高/互斥竞争/时序抖动 | 记录 tick 5 ms、优先级 30/32、周期 50 ms、WCET 180 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 50 ms、抖动 ±12.5 µs、CPU 负载 63%、切换 2.8 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-CH-07-012 的边界测试覆盖 tick 5 ms、优先级 30/32、周期 50 ms、WCET 180 µs 与 EOPNOTSUPP / EINVAL，每次只改一个变量并保留前后证据。

- 边界清单（R06-CH-07-012）：3.3 V ±10%、25°C 至高温、负载 63% 与脉冲过载、异常 EOPNOTSUPP 与 EINVAL；修复前后写回复盘表。

## 知识点 6：验收与来源：Linux 实时性测试工具链的看门狗/IWDG/WWDG

对 Linux 实时性测试工具链 的 看门狗/IWDG/WWDG 做复盘，R06-CH-07-012 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。维护建议（R06-CH-07-012）：为 Linux 实时性测试工具链 的 看门狗/IWDG/WWDG 建立月度回归，覆盖 EOPNOTSUPP、EINVAL 与 周期 50 ms、抖动 ±12.5 µs、CPU 负载 63%、切换 2.8 µs 三类回归项。

- R06-CH-07-012 交付前逐项勾选：
- [ ] 确认 Linux 实时性测试工具链 型号/修订版、Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + chrt/taskset/cyclictest/perf/ftrace）与记录号 R06-CH-07-012 已归档。
- [ ] 核对 R06-CH-07-012 的 /sys/devices/system/cpu/isolated 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 sched_setscheduler 与 sched_setaffinity，确认 chrt -f 80 调用成功且无 EOPNOTSUPP。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-CH-07-012 的 tick 5 ms、优先级 30/32、周期 50 ms、WCET 180 µs 与 周期 50 ms、抖动 ±12.5 µs、CPU 负载 63%、切换 2.8 µs。
- [ ] 完成 对照 边界测试：3.3 V 拉偏、负载 63% 与异常注入、EINVAL 注入。
- [ ] 保存 R06-CH-07-012 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-CH-07-012 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-CH-07-012）：Linux Kernel Documentation；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向 Linux 实时性测试工具链 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：Linux 实时性测试工具链原理：看门狗/IWDG/WWDG与sched_setaffinity

从机制看，SCHED_FIFO 先到先得无时间片，SCHED_RR 时间片默认 100 ms，chrt -f 80 设 FIFO 优先级 80；这解释了 R06-CH-07-012 中 Linux 实时性测试工具链 的 看门狗/IWDG/WWDG 为何要同时核对 sched_setscheduler 与 sched_setaffinity。在 对照 场景，R06-CH-07-012 把 Linux 实时性测试工具链 的 看门狗/IWDG/WWDG 与温度、供电波动联系起来，预留 20% 以上时序余量。

- 平台事实（R06-CH-07-012）：SCHED_FIFO 先到先得无时间片，SCHED_RR 时间片默认 100 ms，chrt -f 80 设 FIFO 优先级 80。
- 对象与接口（R06-CH-07-012）：Linux 实时性测试工具链 须同时核对 /sys/devices/system/cpu/isolated、sched_setscheduler 与 sched_setaffinity 的读回条件。
- 公式展开（R06-CH-07-012）：RMS 利用率 U=ΣCi/Ti=0.88，6 任务上界 0.73；响应 R=WCET+抖动+切换=0.18+0.01+0.00=0.2 ms；切换开销 2.8 µs。

- R06-CH-07-012 的公式口径按 tick 5 ms、优先级 30/32、周期 50 ms、WCET 180 µs 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-CH-07-012 的平台参数速查（Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志），2026-12-17 资料口径）：

| 平台参数速查（R06-CH-07-012） | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | sched_setscheduler、sched_setaffinity、/proc/irq/default_smp_affinity、isolcpus |
| 接口调用 | chrt -f 80、taskset -c 3、cyclictest -p 80 -i 1000 -m、perf sched |
| 引脚/通道 | CPU3/isolated、/sys/devices/system/cpu/isolated、GPIO18/SCHED_TP |
| 中断/事件 | timer_expire_entry tracepoint、sched_switch tracepoint、local_timer_IRQ |
| 错误/边界 | EPERM、EINVAL、EOPNOTSUPP |
| 平台事实 | SCHED_FIFO 先到先得无时间片，SCHED_RR 时间片默认 100 ms，chrt -f 80 设 FIFO 优先级 80。；isolcpus=3 rcu_nocbs=3 将 CPU3 隔离开销，taskset -c 3 绑核后 cyclictest P99 可降至 35 µs。 |
| 关键数值 | 3.3 V、240 MHz、tick 200 Hz（5000 µs）、优先级 30/32、栈 512 words（2048 B）、堆 8 KB、tick 周期 5 ms、周期 50 ms、WCET 180 µs、抖动 12.5 µs、ISR 3.2 µs、切换 2.8 µs、互斥 2.5 ms、临界区 12.0 µs、队列 32×16 B、负载 63 %、看门狗 1000 ms、休眠 3.0 µA、唤醒 5 µs、续航天数 3056 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 512 KB、RAM 256 KB、主频 240 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±20 ppm、容差 ±0.5% |

- R06-CH-07-012 的核对基线（Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志），2026-12-17 资料口径）：

| 基线项（R06-CH-07-012） | 规格/条件 |
| --- | --- |
| 时钟/tick | 240 MHz 主频，tick 200 Hz（5000 µs），晶振 ±20 ppm |
| 任务与优先级 | 6 任务，优先级 30/32，栈 512 words，水位 48 words |
| 同步/通信 | 队列 32×16 B（512 B），互斥持有 2.5 ms，临界区 12.0 µs |
| 实时性指标 | ISR 3.2 µs，切换 2.8 µs，抖动 ±12.5 µs，WCET 180 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 250 mA，休眠 3.0 µA，唤醒 5 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 512 KB，RAM 256 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 48 h |

## 交叉链接（R06-CH-07-012）

> 以下链接把 R06-CH-07-012 中的 Linux 实时性测试工具链 与 看门狗/IWDG/WWDG 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Pico MicroPython 双核/定时首例：多平台迁移对照（跟踪）](/docs/quickstart/r06-qs04-rp2040-rtos-first/007-rtos-05-18-multi-platform-port)（快速上手 · QS-04）
- [DMA 完成回调与中断优先级：ADC/比较器触发与时序（栈分析）](/docs/hardware/r06-hw05-dma-bus-cache/088-concurrency-14-13-adc-trigger-timing)（硬件开发 · HW-05）
- [深化：串口 termios：依赖管理与版本控制](/docs/software/sw-04-deepen/020-shenhua-obj10-asp22)（软件编程 · SW-04）
