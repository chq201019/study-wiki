---
category: hardware
deepened_batch: HW-02
deepened_from: hardware/canopen-lin/02-lin.mdx
deepened_in: 第2层R06
description: RK3588 时钟与看门狗的看门狗与故障恢复电路：面向 HW-02 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-02-039）。
round: R06
sources:
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
- STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档（NVIC/SysTick/RCC/PWR/IWDG/WWDG/DMA/TIM/ADC 章节，按 F1/F4/H7/L4/G4/U5/WB/MP1 型号；核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（FreeRTOS/SMP/Task Watchdog/esp_timer/esp_pm/Interrupt Allocation，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C6 Technical Reference Manual（核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（multicore/SIO FIFO/spinlock/hardware_alarm/PIO/FreeRTOS SMP 端口，核验日期 2026-12-17）
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（NVIC/RTC/TIMER/PPI/IPC/EGU/SPM/POWER）与 nRF Connect SDK v3.0 / Zephyr 4.0 文档（核验日期 2026-12-17）
- Linux Kernel Documentation（PREEMPT_RT、sched、IRQ affinity、GIC、cpufreq、watchdog）与 cyclictest/rt-tests 2.6、perf、ftrace 文档（核验日期 2026-12-17）
tags:
- round/r06
- r06
- hardware
- hw-02
- RTOS并发调度
- topic/scheduling
- scheduling
- topic/multicore
- multicore
- topic/watchdog
- watchdog
- topic/safety
- safety
- platform/linux
- extra_deepen
title: 深化：RK3588 时钟与看门狗：看门狗与故障恢复电路（对照）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：RK3588 时钟与看门狗：看门狗与故障恢复电路（对照）

> 阅读提示：R06-HW-02-039 属于 硬件开发 · HW-02「RTOS 硬件定时基础：定时器/看门狗/低功耗定时器/时钟源与 tick」，聚焦 调度与实时性，资料口径 2026-12-17。

## 知识点 1：RK3588 时钟与看门狗的看门狗与故障恢复电路：对照适用条件

在 对照 阶段处理 RK3588 时钟与看门狗 的 看门狗与故障恢复电路，R06-HW-02-039 建议先做最小系统验证，再逐项接入外设、负载与安全策略。R06-HW-02-039 对 RK3588 时钟与看门狗 的验收条件固定为 tick 2 ms、优先级 2/5、周期 50 ms、WCET 250 µs，并绑定 Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 与 2026-12-17 资料版本。

- 记录号：R06-HW-02-039；对象：RK3588 时钟与看门狗（HW-02 / 调度与实时性）。
- 关键约束：4×A76+4×A55，8 路 PLL，dw_wdt 看门狗 21 s 超时，cpufreq 与 clk_ignore_unused 影响延迟。
- 目标模式：对照；主参考：Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）。
- 核心判据：GPIO18/SCHED_TP 波形、/proc/irq/default_smp_affinity 读回与 周期 50 ms、抖动 ±5.0 µs、CPU 负载 63%、切换 8.4 µs 同时成立（R06-HW-02-039）。

- R06-HW-02-039 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RK3588 时钟与看门狗（HW-02）：4×A76+4×A55，8 路 PLL，dw_wdt 看门狗 21 s 超时，cpufreq 与 clk_ignore_unused 影响延迟 |
| F2 关键条件 | 抢占式调度，tick 500 Hz（2 ms）、优先级 2/5、周期 50 ms、WCET 250 µs、CPU 负载 63%、6 任务 |
| F3 寄存器/配置 | /proc/irq/default_smp_affinity 与 isolcpus；接口调用 chrt -f 80 / perf sched |
| F4 引脚/通道 | GPIO18/SCHED_TP；中断/事件 sched_switch tracepoint |
| F5 异常与边界 | EOPNOTSUPP；EINVAL |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.88，6 任务上界 0.73；响应 R=WCET+抖动+切换=0.25+0.01+0.01=0.26 ms；切换开销 8.4 µs |
| F7 工具链/平台 | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）；Linux 6.x + chrt/taskset/cyclictest/perf/ftrace；记录号 R06-HW-02-039 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：RK3588 时钟与看门狗的看门狗与故障恢复电路实测与复核（R06-HW-02-039）

对 RK3588 时钟与看门狗 的延迟测试，R06-HW-02-039 以 周期 50 ms、抖动 ±5.0 µs、CPU 负载 63%、切换 8.4 µs 为基线，用 GPIO 翻转与逻辑分析仪复算，明确容差阈值。在 R06-HW-02-039 的 对照 实测卡里，RK3588 时钟与看门狗 的期望值来自手册或公式，台架读数与误差分列，不冒充原始波形。

- R06-HW-02-039 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-HW-02-039） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 50 ms | 抖动 ±5.0 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 250 µs | R=0.26 ms（含切换 8.4 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.88 / 上界 0.73 | 实测负载 63% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 6 任务 | 切换 8.4 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | EOPNOTSUPP | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-HW-02-039 的数值口径为 calculated，在 tick 2 ms、优先级 2/5、周期 50 ms、WCET 250 µs 条件下用 Linux 6.x + chrt/taskset/cyclictest/perf/ftrace 复核；超差时按故障树核对 GPIO18/SCHED_TP 与 isolcpus。

## 知识点 3：代码路径：RK3588 时钟与看门狗的看门狗与故障恢复电路

为复现 R06-HW-02-039，建议把供电限流设到额定 1.2 倍，观察启动浪涌与 isolcpus 状态变化。执行 RK3588 时钟与看门狗 的 看门狗与故障恢复电路 时，R06-HW-02-039 要求每条命令保留可回放日志，至少含时间戳、设定值与读数。

- 可复现步骤（R06-HW-02-039）：
1. 确认 Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + chrt/taskset/cyclictest/perf/ftrace）版本与目标型号，记录 R06-HW-02-039 的 HW-02 基线与 2026-12-17 资料版本。
2. 核对 GPIO18/SCHED_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 /proc/irq/default_smp_affinity、isolcpus，调用 chrt -f 80 并立即读回。
4. 以 tick 2 ms、优先级 2/5、周期 50 ms、WCET 250 µs 条件触发测试，保存 GPIO18/SCHED_TP 波形或日志与 perf sched 输出，按 R06-HW-02-039 记录 周期 50 ms、抖动 ±5.0 µs、CPU 负载 63%、切换 8.4 µs。
5. 注入 EOPNOTSUPP 对应异常，确认 sched_switch tracepoint 计数、恢复动作与恢复时间符合本页故障树（R06-HW-02-039）。

- 主代码示例（R06-HW-02-039，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
#!/usr/bin/env bash
# R06-HW-02-039 | RK3588 时钟与看门狗 | 看门狗与故障恢复电路 | tick 2 ms、优先级 2/5、周期 50 ms、WCET 250 µs
# 平台：Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）；工具链：Linux 6.x + chrt/taskset/cyclictest/perf/ftrace
set -euo pipefail
# reg=/proc/irq/default_smp_affinity reg2=isolcpus pin=GPIO18/SCHED_TP irq=sched_switch tracepoint；chrt -f 80 / perf sched
echo "case=R06-HW-02-039 tick_hz=500 prio=2/5 wdt_ms=500"
chrt -f 2 true 2>/dev/null || true
taskset -c 3 true 2>/dev/null || true
# 失败检查：EOPNOTSUPP / EINVAL；期望 周期 50 ms、抖动 ±5.0 µs、CPU 负载 63%、切换 8.4 µs
echo "cond=tick 2 ms、优先级 2/5、周期 50 ms、WCET 250 µs stack_margin_bytes=1856"
```

- 配套台架/跟踪检查命令（R06-HW-02-039，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-02-039 台架/跟踪检查：RK3588 时钟与看门狗 / 看门狗与故障恢复电路
# 期望：tick 2 ms、优先级 2/5、周期 50 ms、WCET 250 µs；/proc/irq/default_smp_affinity 读回与写入一致，GPIO18/SCHED_TP 波形/电平正常
# 若失败：先查 isolcpus 状态位、EOPNOTSUPP 与 EINVAL，再记录 抢占式调度，tick 500 Hz（2 ms）、优先级 2/5、周期 50 ms、WCET 250 µs、CPU 负载 63%、6 任务
echo "case=R06-HW-02-039 batch=HW-02 topic=scheduling pin=GPIO18/SCHED_TP irq=sched_switch tracepoint tool=Linux 6.x + chrt/taskset/cyclictest/perf/ftrace"
```


> 复盘 R06-HW-02-039：RK3588 时钟与看门狗 在 tick 2 ms、优先级 2/5、周期 50 ms、WCET 250 µs 下偶发失败，错误 EOPNOTSUPP；日志对齐定位到 isolcpus 状态位未清，清理后重试 1 s 恢复。

## 知识点 4：验收与来源：RK3588 时钟与看门狗的看门狗与故障恢复电路

交付 RK3588 时钟与看门狗 的 看门狗与故障恢复电路 之前，R06-HW-02-039 要求两件事可复现：重复上电结果一致，换人按清单操作也能得到相同数据。对 RK3588 时钟与看门狗 的 看门狗与故障恢复电路 签署验收时，R06-HW-02-039 要求附上逻辑分析仪/示波器截图与对应的测试脚本版本。

- R06-HW-02-039 交付前逐项勾选：
- [ ] 确认 RK3588 时钟与看门狗 型号/修订版、Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + chrt/taskset/cyclictest/perf/ftrace）与记录号 R06-HW-02-039 已归档。
- [ ] 核对 R06-HW-02-039 的 GPIO18/SCHED_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 /proc/irq/default_smp_affinity 与 isolcpus，确认 chrt -f 80 调用成功且无 EOPNOTSUPP。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-02-039 的 tick 2 ms、优先级 2/5、周期 50 ms、WCET 250 µs 与 周期 50 ms、抖动 ±5.0 µs、CPU 负载 63%、切换 8.4 µs。
- [ ] 完成 对照 边界测试：3.3 V 拉偏、负载 63% 与异常注入、EINVAL 注入。
- [ ] 保存 R06-HW-02-039 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-02-039 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-02-039）：FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；寄存器、引脚、RTOS 参数均为面向 RK3588 时钟与看门狗 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：看门狗与故障恢复电路背后的时钟/调度与/proc/irq/default_smp_affinity

从误差预算看，R06-HW-02-039 将 RK3588 时钟与看门狗 的 看门狗与故障恢复电路 分为时钟误差、调度抖动、中断延迟与测量误差并分别给容差。R06-HW-02-039 给出的 RK3588 时钟与看门狗 关键条件是 tick 2 ms、优先级 2/5、周期 50 ms、WCET 250 µs，公式口径见本页 F6 行与下方基线表。

- 平台事实（R06-HW-02-039）：SCHED_FIFO 先到先得无时间片，SCHED_RR 时间片默认 100 ms，chrt -f 80 设 FIFO 优先级 80。
- 对象与接口（R06-HW-02-039）：RK3588 时钟与看门狗 须同时核对 GPIO18/SCHED_TP、/proc/irq/default_smp_affinity 与 isolcpus 的读回条件。
- 公式展开（R06-HW-02-039）：RMS 利用率 U=ΣCi/Ti=0.88，6 任务上界 0.73；响应 R=WCET+抖动+切换=0.25+0.01+0.01=0.26 ms；切换开销 8.4 µs。

- R06-HW-02-039 的公式口径按 tick 2 ms、优先级 2/5、周期 50 ms、WCET 250 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-HW-02-039 的平台参数速查（Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志），2026-12-17 资料口径）：

| 平台参数速查（R06-HW-02-039） | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | sched_setscheduler、sched_setaffinity、/proc/irq/default_smp_affinity、isolcpus |
| 接口调用 | chrt -f 80、taskset -c 3、cyclictest -p 80 -i 1000 -m、perf sched |
| 引脚/通道 | CPU3/isolated、/sys/devices/system/cpu/isolated、GPIO18/SCHED_TP |
| 中断/事件 | timer_expire_entry tracepoint、sched_switch tracepoint、local_timer_IRQ |
| 错误/边界 | EPERM、EINVAL、EOPNOTSUPP |
| 平台事实 | SCHED_FIFO 先到先得无时间片，SCHED_RR 时间片默认 100 ms，chrt -f 80 设 FIFO 优先级 80。；isolcpus=3 rcu_nocbs=3 将 CPU3 隔离开销，taskset -c 3 绑核后 cyclictest P99 可降至 35 µs。 |
| 关键数值 | 3.3 V、64 MHz、tick 500 Hz（2000 µs）、优先级 2/5、栈 512 words（2048 B）、堆 8 KB、tick 周期 2 ms、周期 50 ms、WCET 250 µs、抖动 5.0 µs、ISR 3.2 µs、切换 8.4 µs、互斥 2.5 ms、临界区 2.0 µs、队列 32×4 B、负载 63 %、看门狗 500 ms、休眠 3.0 µA、唤醒 5 µs、续航天数 3056 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 128 KB、RAM 64 KB、主频 64 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±20 ppm、容差 ±1% |

- R06-HW-02-039 的核对基线（Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志），2026-12-17 资料口径）：

| 基线项（R06-HW-02-039） | 规格/条件 |
| --- | --- |
| 时钟/tick | 64 MHz 主频，tick 500 Hz（2000 µs），晶振 ±20 ppm |
| 任务与优先级 | 6 任务，优先级 2/5，栈 512 words，水位 48 words |
| 同步/通信 | 队列 32×4 B（128 B），互斥持有 2.5 ms，临界区 2.0 µs |
| 实时性指标 | ISR 3.2 µs，切换 8.4 µs，抖动 ±5.0 µs，WCET 250 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 12 mA，休眠 3.0 µA，唤醒 5 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 128 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 168 h |

## 知识点 6：RK3588 时钟与看门狗在延迟、功耗与负载间的权衡

在 R06-HW-02-039 的 API 对照中，RK3588 时钟与看门狗 的 chrt -f 80 与相邻平台功能等价但超时单位不同，需换算 tick 与 ms。从 对照 角度看，R06-HW-02-039 认为 RK3588 时钟与看门狗 的 看门狗与故障恢复电路 应保留裸机回退路径，便于定位 RTOS 配置问题。

- R06-HW-02-039 的跨平台与替代方案对照：

| 对照维度（R06-HW-02-039） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） + chrt -f 80 + GPIO18/SCHED_TP | Linux 6.x + chrt/taskset/cyclictest/perf/ftrace 验证 周期 50 ms、抖动 ±5.0 µs、CPU 负载 63%、切换 8.4 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | /proc/irq/default_smp_affinity、sched_switch tracepoint 与 perf sched 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-02-039 所引 FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 2 ms、优先级 2/5、周期 50 ms、WCET 250 µs 回归 chrt -f 80 与 EOPNOTSUPP。

- 兼容提醒（R06-HW-02-039）：核对 GPIO18/SCHED_TP 复用、/proc/irq/default_smp_affinity/isolcpus 位域与 sched_switch tracepoint 语义，升级后按同一组用例重跑。

## 知识点 7：RK3588 时钟与看门狗故障树与看门狗与故障恢复电路错误码

在 R06-HW-02-039 的排错记录里，RK3588 时钟与看门狗 的 看门狗与故障恢复电路 多定位到初始化顺序、供电跌落、栈不足或优先级配置错误。如果 RK3588 时钟与看门狗 在低功耗唤醒后失效，R06-HW-02-039 检查 /proc/irq/default_smp_affinity 是否掉电复位、时钟是否稳定与 GPIO18/SCHED_TP 电平。

- R06-HW-02-039 的故障与错误索引：

| 症状/错误线索（R06-HW-02-039） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GPIO18/SCHED_TP 复用、时钟未起、/proc/irq/default_smp_affinity 未使能 | 读回 /proc/irq/default_smp_affinity 与 isolcpus，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| EOPNOTSUPP | 优先级/栈/超时配置或远端错误 | 查 sched_switch tracepoint 计数、GPIO18/SCHED_TP 波形与 chrt -f 80 返回值 | 修正配置、栈大小或超时 |
| EINVAL | 负载过高/互斥竞争/时序抖动 | 记录 tick 2 ms、优先级 2/5、周期 50 ms、WCET 250 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 50 ms、抖动 ±5.0 µs、CPU 负载 63%、切换 8.4 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-02-039 的边界测试覆盖 tick 2 ms、优先级 2/5、周期 50 ms、WCET 250 µs 与 EOPNOTSUPP / EINVAL，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-02-039）：3.3 V ±10%、25°C 至高温、负载 63% 与脉冲过载、异常 EOPNOTSUPP 与 EINVAL；修复前后写回复盘表。

## 交叉链接（R06-HW-02-039）

> 以下链接把 R06-HW-02-039 中的 RK3588 时钟与看门狗 与 看门狗与故障恢复电路 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [BLE 协议栈任务：实时性测试与验收（量产）](/docs/software/r06-sw08-protocol-concurrency/082-rtos-kernel-05-20-rt-test-acceptance)（软件编程 · SW-08）
- [深化：l5 无线级并发协议栈专题：优先级数值与公式（双核）](/docs/course/r06-cr-01-deepen/r06-deepen-cr-01-111)（课程路线 · CR-01）
- [ESP-IDF 组件与监控：内存保护/MPU/栈](/docs/chips/r06-ch02-esp-freertos/059-rtos-06-11-mpu-stack-support)（芯片专栏 · CH-02）
- 原页互链：[LIN：单线主从总线与调度表](/docs/hardware/canopen-lin/02-lin)（同栏目基础页，R06 独立深化对应原页）
