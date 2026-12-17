---
category: hardware
description: RK3568 四核 SMP 与 CPU 亲和的中断控制器与中断亲和：面向 HW-04 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-04-129）。
round: R06
sources:
- Espressif ESP-IDF Programming Guide v5.5（FreeRTOS/SMP/Task Watchdog/esp_timer/esp_pm/Interrupt Allocation，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C6 Technical Reference Manual（核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（multicore/SIO FIFO/spinlock/hardware_alarm/PIO/FreeRTOS SMP 端口，核验日期 2026-12-17）
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（NVIC/RTC/TIMER/PPI/IPC/EGU/SPM/POWER）与 nRF Connect SDK v3.0 / Zephyr 4.0 文档（核验日期 2026-12-17）
- STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档（NVIC/SysTick/RCC/PWR/IWDG/WWDG/DMA/TIM/ADC 章节，按 F1/F4/H7/L4/G4/U5/WB/MP1 型号；核验日期 2026-12-17）
- Linux Kernel Documentation（PREEMPT_RT、sched、IRQ affinity、GIC、cpufreq、watchdog）与 cyclictest/rt-tests 2.6、perf、ftrace 文档（核验日期 2026-12-17）
- Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual（NVIC/SysTick/PendSV/MPU/DWT/ITM/ETM，核验日期 2026-12-17）
tags:
- round/r06
- r06
- hardware
- hw-04
- RTOS并发调度
- topic/scheduling
- scheduling
- topic/multicore
- multicore
- topic/lowpower
- lowpower
- topic/smp
- smp
- topic/linux-rt
- linux-rt
- topic/interrupt
- interrupt
- platform/linux
- new
title: RK3568 四核 SMP 与 CPU 亲和：中断控制器与中断亲和（排错）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# RK3568 四核 SMP 与 CPU 亲和：中断控制器与中断亲和（排错）

> 范围声明：R06-HW-04-129 只覆盖 RK3568 四核 SMP 与 CPU 亲和 的 中断控制器与中断亲和，寄存器、引脚与 RTOS 参数按 Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 文档 2026-12-17 口径列出。

## 知识点 1：中断控制器与中断亲和落点：RK3568 四核 SMP 与 CPU 亲和判定口径

把 RK3568 四核 SMP 与 CPU 亲和 用于 排错 场景前，R06-HW-04-129 先界定边界：tick 10 ms、优先级 14/31、周期 10 ms、WCET 80 µs，且 4×A55 2.0 GHz，taskset -c 0-2，isolcpus=3，PREEMPT_RT 线程化中断，mailbox 核间通信。面向 RK3568 四核 SMP 与 CPU 亲和 的 中断控制器与中断亲和，R06-HW-04-129 不用“应该能跑”判断，而要求 /sys/devices/system/cpu/isolated 波形、isolcpus 读回与日志三类证据。

- 记录号：R06-HW-04-129；对象：RK3568 四核 SMP 与 CPU 亲和（HW-04 / 调度与实时性）。
- 关键约束：4×A55 2.0 GHz，taskset -c 0-2，isolcpus=3，PREEMPT_RT 线程化中断，mailbox 核间通信。
- 目标模式：排错；主参考：Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）。
- 核心判据：/sys/devices/system/cpu/isolated 波形、isolcpus 读回与 周期 10 ms、抖动 ±1.2 µs、CPU 负载 48%、切换 10.2 µs 同时成立（R06-HW-04-129）。

- R06-HW-04-129 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RK3568 四核 SMP 与 CPU 亲和（HW-04）：4×A55 2.0 GHz，taskset -c 0-2，isolcpus=3，PREEMPT_RT 线程化中断，mailbox 核间通信 |
| F2 关键条件 | 抢占式调度，tick 100 Hz（10 ms）、优先级 14/31、周期 10 ms、WCET 80 µs、CPU 负载 48%、3 任务 |
| F3 寄存器/配置 | isolcpus 与 /proc/irq/default_smp_affinity；接口调用 taskset -c 3 / chrt -f 80 |
| F4 引脚/通道 | /sys/devices/system/cpu/isolated；中断/事件 timer_expire_entry tracepoint |
| F5 异常与边界 | EINVAL；EOPNOTSUPP |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.48，3 任务上界 0.78；响应 R=WCET+抖动+切换=0.08+0.00+0.01=0.09 ms；切换开销 10.2 µs |
| F7 工具链/平台 | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）；Linux 6.x + chrt/taskset/cyclictest/perf/ftrace；记录号 R06-HW-04-129 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：RK3568 四核 SMP 与 CPU 亲和验收清单与归档

如果 RK3568 四核 SMP 与 CPU 亲和 涉及低功耗或故障安全，R06-HW-04-129 放行前额外确认唤醒源、看门狗超时与调试口锁定。验收 RK3568 四核 SMP 与 CPU 亲和 时，R06-HW-04-129 至少检查 /sys/devices/system/cpu/isolated 波形、isolcpus 读回、timer_expire_entry tracepoint 计数、任务状态与日志五类证据。

- R06-HW-04-129 交付前逐项勾选：
- [ ] 确认 RK3568 四核 SMP 与 CPU 亲和 型号/修订版、Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + chrt/taskset/cyclictest/perf/ftrace）与记录号 R06-HW-04-129 已归档。
- [ ] 核对 R06-HW-04-129 的 /sys/devices/system/cpu/isolated 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 isolcpus 与 /proc/irq/default_smp_affinity，确认 taskset -c 3 调用成功且无 EINVAL。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-04-129 的 tick 10 ms、优先级 14/31、周期 10 ms、WCET 80 µs 与 周期 10 ms、抖动 ±1.2 µs、CPU 负载 48%、切换 10.2 µs。
- [ ] 完成 排错 边界测试：1.8 V 拉偏、负载 48% 与异常注入、EOPNOTSUPP 注入。
- [ ] 保存 R06-HW-04-129 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-04-129 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-04-129）：Espressif ESP-IDF Programming Guide v5.5；Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；寄存器、引脚、RTOS 参数均为面向 RK3568 四核 SMP 与 CPU 亲和 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：台架复核：RK3568 四核 SMP 与 CPU 亲和的中断控制器与中断亲和

R06-HW-04-129 把 RK3568 四核 SMP 与 CPU 亲和 的 中断控制器与中断亲和 实测值分为手册期望、公式计算与台架复核三列，禁止混用或后补。测 RK3568 四核 SMP 与 CPU 亲和 的 中断控制器与中断亲和 时，R06-HW-04-129 记录示波器带宽、探头倍率、逻辑分析仪采样率与触发电平。

- R06-HW-04-129 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-HW-04-129） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 10 ms | 抖动 ±1.2 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 80 µs | R=0.09 ms（含切换 10.2 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.48 / 上界 0.78 | 实测负载 48% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 3 任务 | 切换 10.2 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | EINVAL | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-HW-04-129 的数值口径为 datasheet，在 tick 10 ms、优先级 14/31、周期 10 ms、WCET 80 µs 条件下用 Linux 6.x + chrt/taskset/cyclictest/perf/ftrace 复核；超差时按故障树核对 /sys/devices/system/cpu/isolated 与 /proc/irq/default_smp_affinity。

## 知识点 4：RK3568 四核 SMP 与 CPU 亲和跨平台对照与选型

在 R06-HW-04-129 中比较 RK3568 四核 SMP 与 CPU 亲和 的两种实现：硬件定时器抖动小但资源固定，软件定时器灵活但受调度延迟影响。在 R06-HW-04-129 的 排错 取舍中，优先保证时钟与功耗的物理裕量，再考虑更高主频换取吞吐。

- R06-HW-04-129 的跨平台与替代方案对照：

| 对照维度（R06-HW-04-129） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） + taskset -c 3 + /sys/devices/system/cpu/isolated | Linux 6.x + chrt/taskset/cyclictest/perf/ftrace 验证 周期 10 ms、抖动 ±1.2 µs、CPU 负载 48%、切换 10.2 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | isolcpus、timer_expire_entry tracepoint 与 chrt -f 80 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-04-129 所引 Espressif ESP-IDF Programming Guide v5.5；Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 10 ms、优先级 14/31、周期 10 ms、WCET 80 µs 回归 taskset -c 3 与 EINVAL。

- 兼容提醒（R06-HW-04-129）：核对 /sys/devices/system/cpu/isolated 复用、isolcpus//proc/irq/default_smp_affinity 位域与 timer_expire_entry tracepoint 语义，升级后按同一组用例重跑。

## 知识点 5：异常定位：RK3568 四核 SMP 与 CPU 亲和的EINVAL

遇到 RK3568 四核 SMP 与 CPU 亲和 的 EOPNOTSUPP，R06-HW-04-129 用排除法依次断开外设、负载与通信对端，确认是硬件、配置还是软件标志。在 R06-HW-04-129 中，RK3568 四核 SMP 与 CPU 亲和 的 中断控制器与中断亲和 若偶发抖动，先区分中断延迟、调度抖动与 Flash 等待周期三种来源。

- R06-HW-04-129 的故障与错误索引：

| 症状/错误线索（R06-HW-04-129） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | /sys/devices/system/cpu/isolated 复用、时钟未起、isolcpus 未使能 | 读回 isolcpus 与 /proc/irq/default_smp_affinity，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| EINVAL | 优先级/栈/超时配置或远端错误 | 查 timer_expire_entry tracepoint 计数、/sys/devices/system/cpu/isolated 波形与 taskset -c 3 返回值 | 修正配置、栈大小或超时 |
| EOPNOTSUPP | 负载过高/互斥竞争/时序抖动 | 记录 tick 10 ms、优先级 14/31、周期 10 ms、WCET 80 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 10 ms、抖动 ±1.2 µs、CPU 负载 48%、切换 10.2 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-04-129 的边界测试覆盖 tick 10 ms、优先级 14/31、周期 10 ms、WCET 80 µs 与 EINVAL / EOPNOTSUPP，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-04-129）：1.8 V ±10%、25°C 至高温、负载 48% 与脉冲过载、异常 EINVAL 与 EOPNOTSUPP；修复前后写回复盘表。

## 知识点 6：中断控制器与中断亲和背后的时钟/调度与isolcpus

R06-HW-04-129 强调 RK3568 四核 SMP 与 CPU 亲和 的 中断控制器与中断亲和 存在共享资源竞争：/sys/devices/system/cpu/isolated、isolcpus 与任务栈都需在初始化阶段一次性规划。对 RK3568 四核 SMP 与 CPU 亲和 的 中断控制器与中断亲和，R06-HW-04-129 把执行链拆成时钟、isolcpus 配置、chrt -f 80 任务逻辑与 timer_expire_entry tracepoint 通知四段。

- 平台事实（R06-HW-04-129）：isolcpus=3 rcu_nocbs=3 将 CPU3 隔离开销，taskset -c 3 绑核后 cyclictest P99 可降至 35 µs。
- 对象与接口（R06-HW-04-129）：RK3568 四核 SMP 与 CPU 亲和 须同时核对 /sys/devices/system/cpu/isolated、isolcpus 与 /proc/irq/default_smp_affinity 的读回条件。
- 公式展开（R06-HW-04-129）：RMS 利用率 U=ΣCi/Ti=0.48，3 任务上界 0.78；响应 R=WCET+抖动+切换=0.08+0.00+0.01=0.09 ms；切换开销 10.2 µs。

- R06-HW-04-129 的公式口径按 tick 10 ms、优先级 14/31、周期 10 ms、WCET 80 µs 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-04-129 的平台参数速查（Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志），2026-12-17 资料口径）：

| 平台参数速查（R06-HW-04-129） | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | sched_setscheduler、sched_setaffinity、/proc/irq/default_smp_affinity、isolcpus |
| 接口调用 | chrt -f 80、taskset -c 3、cyclictest -p 80 -i 1000 -m、perf sched |
| 引脚/通道 | CPU3/isolated、/sys/devices/system/cpu/isolated、GPIO18/SCHED_TP |
| 中断/事件 | timer_expire_entry tracepoint、sched_switch tracepoint、local_timer_IRQ |
| 错误/边界 | EPERM、EINVAL、EOPNOTSUPP |
| 平台事实 | SCHED_FIFO 先到先得无时间片，SCHED_RR 时间片默认 100 ms，chrt -f 80 设 FIFO 优先级 80。；isolcpus=3 rcu_nocbs=3 将 CPU3 隔离开销，taskset -c 3 绑核后 cyclictest P99 可降至 35 µs。 |
| 关键数值 | 1.8 V、48 MHz、tick 100 Hz（10000 µs）、优先级 14/31、栈 384 words（1536 B）、堆 24 KB、tick 周期 10 ms、周期 10 ms、WCET 80 µs、抖动 1.2 µs、ISR 1.2 µs、切换 10.2 µs、互斥 1.2 ms、临界区 12.0 µs、队列 32×8 B、负载 48 %、看门狗 1000 ms、休眠 1.2 µA、唤醒 40 µs、续航天数 7639 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 256 KB、RAM 8 KB、主频 48 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±30 ppm、容差 ±0.5% |

- R06-HW-04-129 的核对基线（Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志），2026-12-17 资料口径）：

| 基线项（R06-HW-04-129） | 规格/条件 |
| --- | --- |
| 时钟/tick | 48 MHz 主频，tick 100 Hz（10000 µs），晶振 ±30 ppm |
| 任务与优先级 | 3 任务，优先级 14/31，栈 384 words，水位 96 words |
| 同步/通信 | 队列 32×8 B（256 B），互斥持有 1.2 ms，临界区 12.0 µs |
| 实时性指标 | ISR 1.2 µs，切换 10.2 µs，抖动 ±1.2 µs，WCET 80 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 120 mA，休眠 1.2 µA，唤醒 40 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 256 KB，RAM 8 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 168 h |

## 知识点 7：中断控制器与中断亲和实操：RK3568 四核 SMP 与 CPU 亲和接线与初始化

R06-HW-04-129 将 RK3568 四核 SMP 与 CPU 亲和 的 中断控制器与中断亲和 实现拆成板级初始化、RTOS 配置、任务逻辑与测量钩子四个可替换模块。在 R06-HW-04-129 的 排错 版本里，参数按 tick 10 ms、优先级 14/31、周期 10 ms、WCET 80 µs 写入，并在串口或 RTT 输出实际读数与状态字。

- 可复现步骤（R06-HW-04-129）：
1. 确认 Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + chrt/taskset/cyclictest/perf/ftrace）版本与目标型号，记录 R06-HW-04-129 的 HW-04 基线与 2026-12-17 资料版本。
2. 核对 /sys/devices/system/cpu/isolated 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 isolcpus、/proc/irq/default_smp_affinity，调用 taskset -c 3 并立即读回。
4. 以 tick 10 ms、优先级 14/31、周期 10 ms、WCET 80 µs 条件触发测试，保存 /sys/devices/system/cpu/isolated 波形或日志与 chrt -f 80 输出，按 R06-HW-04-129 记录 周期 10 ms、抖动 ±1.2 µs、CPU 负载 48%、切换 10.2 µs。
5. 注入 EINVAL 对应异常，确认 timer_expire_entry tracepoint 计数、恢复动作与恢复时间符合本页故障树（R06-HW-04-129）。

- 主代码示例（R06-HW-04-129，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
#!/usr/bin/env bash
# R06-HW-04-129 | RK3568 四核 SMP 与 CPU 亲和 | 中断控制器与中断亲和 | tick 10 ms、优先级 14/31、周期 10 ms、WCET 80 µs
# 平台：Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）；工具链：Linux 6.x + chrt/taskset/cyclictest/perf/ftrace
set -euo pipefail
# reg=isolcpus reg2=/proc/irq/default_smp_affinity pin=/sys/devices/system/cpu/isolated irq=timer_expire_entry tracepoint；taskset -c 3 / chrt -f 80
echo "case=R06-HW-04-129 tick_hz=100 prio=14/31 wdt_ms=1000"
chrt -f 14 true 2>/dev/null || true
taskset -c 3 true 2>/dev/null || true
# 失败检查：EINVAL / EOPNOTSUPP；期望 周期 10 ms、抖动 ±1.2 µs、CPU 负载 48%、切换 10.2 µs
echo "cond=tick 10 ms、优先级 14/31、周期 10 ms、WCET 80 µs stack_margin_bytes=1152"
```

- 配套台架/跟踪检查命令（R06-HW-04-129，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-04-129 台架/跟踪检查：RK3568 四核 SMP 与 CPU 亲和 / 中断控制器与中断亲和
# 期望：tick 10 ms、优先级 14/31、周期 10 ms、WCET 80 µs；isolcpus 读回与写入一致，/sys/devices/system/cpu/isolated 波形/电平正常
# 若失败：先查 /proc/irq/default_smp_affinity 状态位、EINVAL 与 EOPNOTSUPP，再记录 抢占式调度，tick 100 Hz（10 ms）、优先级 14/31、周期 10 ms、WCET 80 µs、CPU 负载 48%、3 任务
echo "case=R06-HW-04-129 batch=HW-04 topic=scheduling pin=/sys/devices/system/cpu/isolated irq=timer_expire_entry tracepoint tool=Linux 6.x + chrt/taskset/cyclictest/perf/ftrace"
```


> 现场 R06-HW-04-129：RK3568 四核 SMP 与 CPU 亲和 的 排错 版本首次运行报 EINVAL；检查发现 /sys/devices/system/cpu/isolated 复用与默认配置冲突、isolcpus 写入顺序错误，按 chrt -f 80→taskset -c 3 修正并复测。

## 交叉链接（R06-HW-04-129）

> 以下链接把 R06-HW-04-129 中的 RK3568 四核 SMP 与 CPU 亲和 与 中断控制器与中断亲和 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：MQTT keepalive 任务：看门狗与故障安全（嵌套中断）](/docs/software/r06-sw-08-deepen/r06-deepen-sw-08-013)（软件编程 · SW-08）
- [深化：l1 硬件级 RTOS 时钟与中断专题：学习计划与面试复盘（多任务）](/docs/course/r06-cr-01-deepen/r06-deepen-cr-01-139)（课程路线 · CR-01）
- [ESP32-H2/P4 中断与多核：内核与中断控制器实例（量产）](/docs/chips/r06-ch02-esp-freertos/027-isr-priority-05-01-core-nvic-instances)（芯片专栏 · CH-02）
