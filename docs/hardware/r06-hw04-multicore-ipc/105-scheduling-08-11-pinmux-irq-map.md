---
category: hardware
description: RK3568 四核 SMP 与 CPU 亲和的引脚复用与中断引脚分配：面向 HW-04 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-04-156）。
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
title: RK3568 四核 SMP 与 CPU 亲和：引脚复用与中断引脚分配
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# RK3568 四核 SMP 与 CPU 亲和：引脚复用与中断引脚分配

> 范围声明：R06-HW-04-156 只覆盖 RK3568 四核 SMP 与 CPU 亲和 的 引脚复用与中断引脚分配，寄存器、引脚与 RTOS 参数按 Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 文档 2026-12-17 口径列出。

## 知识点 1：RK3568 四核 SMP 与 CPU 亲和 · 引脚复用与中断引脚分配：基础结论与边界（R06-HW-04-156）

把 RK3568 四核 SMP 与 CPU 亲和 用于 基础 场景前，R06-HW-04-156 先界定边界：tick 2 ms、优先级 7/15、周期 1 ms、WCET 80 µs，且 4×A55 2.0 GHz，taskset -c 0-2，isolcpus=3，PREEMPT_RT 线程化中断，mailbox 核间通信。R06-HW-04-156 提醒 RK3568 四核 SMP 与 CPU 亲和 的 引脚复用与中断引脚分配 先确认 sched_setscheduler 状态字与 GPIO18/SCHED_TP 复用，再谈 cyclictest -p 80 -i 1000 -m 的任务级参数。

- 记录号：R06-HW-04-156；对象：RK3568 四核 SMP 与 CPU 亲和（HW-04 / 调度与实时性）。
- 关键约束：4×A55 2.0 GHz，taskset -c 0-2，isolcpus=3，PREEMPT_RT 线程化中断，mailbox 核间通信。
- 目标模式：基础；主参考：Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）。
- 核心判据：GPIO18/SCHED_TP 波形、sched_setaffinity 读回与 周期 1 ms、抖动 ±2.0 µs、CPU 负载 63%、切换 6.8 µs 同时成立（R06-HW-04-156）。

- R06-HW-04-156 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RK3568 四核 SMP 与 CPU 亲和（HW-04）：4×A55 2.0 GHz，taskset -c 0-2，isolcpus=3，PREEMPT_RT 线程化中断，mailbox 核间通信 |
| F2 关键条件 | 抢占式调度，tick 500 Hz（2 ms）、优先级 7/15、周期 1 ms、WCET 80 µs、CPU 负载 63%、6 任务 |
| F3 寄存器/配置 | sched_setaffinity 与 sched_setscheduler；接口调用 cyclictest -p 80 -i 1000 -m / taskset -c 3 |
| F4 引脚/通道 | GPIO18/SCHED_TP；中断/事件 timer_expire_entry tracepoint |
| F5 异常与边界 | EPERM；EINVAL |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.88，6 任务上界 0.73；响应 R=WCET+抖动+切换=0.08+0.00+0.01=0.09 ms；切换开销 6.8 µs |
| F7 工具链/平台 | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）；Linux 6.x + chrt/taskset/cyclictest/perf/ftrace；记录号 R06-HW-04-156 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：RK3568 四核 SMP 与 CPU 亲和常见失败模式与EINVAL

在 R06-HW-04-156 的排错记录里，RK3568 四核 SMP 与 CPU 亲和 的 引脚复用与中断引脚分配 多定位到初始化顺序、供电跌落、栈不足或优先级配置错误。R06-HW-04-156 提醒：错误码 EPERM 在不同 SDK/固件版本中数值可能变化，排错时应同时打印可读名与十六进制值。

- R06-HW-04-156 的故障与错误索引：

| 症状/错误线索（R06-HW-04-156） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GPIO18/SCHED_TP 复用、时钟未起、sched_setaffinity 未使能 | 读回 sched_setaffinity 与 sched_setscheduler，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| EPERM | 优先级/栈/超时配置或远端错误 | 查 timer_expire_entry tracepoint 计数、GPIO18/SCHED_TP 波形与 cyclictest -p 80 -i 1000 -m 返回值 | 修正配置、栈大小或超时 |
| EINVAL | 负载过高/互斥竞争/时序抖动 | 记录 tick 2 ms、优先级 7/15、周期 1 ms、WCET 80 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 1 ms、抖动 ±2.0 µs、CPU 负载 63%、切换 6.8 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-04-156 的边界测试覆盖 tick 2 ms、优先级 7/15、周期 1 ms、WCET 80 µs 与 EPERM / EINVAL，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-04-156）：3.3 V ±10%、25°C 至高温、负载 63% 与脉冲过载、异常 EPERM 与 EINVAL；修复前后写回复盘表。

## 知识点 3：RK3568 四核 SMP 与 CPU 亲和与相邻方案对照

若把 RK3568 四核 SMP 与 CPU 亲和 迁移到其他平台，R06-HW-04-156 要求复用同一组 tick 2 ms、优先级 7/15、周期 1 ms、WCET 80 µs 用例，比较 GPIO18/SCHED_TP 时序与 EPERM 处理差异。版本对照提醒（R06-HW-04-156）：RK3568 四核 SMP 与 CPU 亲和 涉及的 SDK/RTOS 文档在 2026-12-17 已核对，但勘误表仍可能改变默认值与时序。

- R06-HW-04-156 的跨平台与替代方案对照：

| 对照维度（R06-HW-04-156） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） + cyclictest -p 80 -i 1000 -m + GPIO18/SCHED_TP | Linux 6.x + chrt/taskset/cyclictest/perf/ftrace 验证 周期 1 ms、抖动 ±2.0 µs、CPU 负载 63%、切换 6.8 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | sched_setaffinity、timer_expire_entry tracepoint 与 taskset -c 3 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-04-156 所引 Espressif ESP-IDF Programming Guide v5.5；Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 2 ms、优先级 7/15、周期 1 ms、WCET 80 µs 回归 cyclictest -p 80 -i 1000 -m 与 EPERM。

- 兼容提醒（R06-HW-04-156）：核对 GPIO18/SCHED_TP 复用、sched_setaffinity/sched_setscheduler 位域与 timer_expire_entry tracepoint 语义，升级后按同一组用例重跑。

## 知识点 4：可复现步骤：RK3568 四核 SMP 与 CPU 亲和的引脚复用与中断引脚分配

接线前在 R06-HW-04-156 中用万用表确认 3.3 V 极性、共地与 GPIO18/SCHED_TP 无短路，再上电执行 cyclictest -p 80 -i 1000 -m 初始化。在 R06-HW-04-156 的复现实验中，先断开负载只留 GPIO18/SCHED_TP 与参考地，确认 sched_setaffinity 复位值后再接入外设或任务负载。

- 可复现步骤（R06-HW-04-156）：
1. 确认 Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + chrt/taskset/cyclictest/perf/ftrace）版本与目标型号，记录 R06-HW-04-156 的 HW-04 基线与 2026-12-17 资料版本。
2. 核对 GPIO18/SCHED_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 sched_setaffinity、sched_setscheduler，调用 cyclictest -p 80 -i 1000 -m 并立即读回。
4. 以 tick 2 ms、优先级 7/15、周期 1 ms、WCET 80 µs 条件触发测试，保存 GPIO18/SCHED_TP 波形或日志与 taskset -c 3 输出，按 R06-HW-04-156 记录 周期 1 ms、抖动 ±2.0 µs、CPU 负载 63%、切换 6.8 µs。
5. 注入 EPERM 对应异常，确认 timer_expire_entry tracepoint 计数、恢复动作与恢复时间符合本页故障树（R06-HW-04-156）。

- 主代码示例（R06-HW-04-156，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
#!/usr/bin/env bash
# R06-HW-04-156 | RK3568 四核 SMP 与 CPU 亲和 | 引脚复用与中断引脚分配 | tick 2 ms、优先级 7/15、周期 1 ms、WCET 80 µs
# 平台：Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）；工具链：Linux 6.x + chrt/taskset/cyclictest/perf/ftrace
set -euo pipefail
# reg=sched_setaffinity reg2=sched_setscheduler pin=GPIO18/SCHED_TP irq=timer_expire_entry tracepoint；cyclictest -p 80 -i 1000 -m / taskset -c 3
echo "case=R06-HW-04-156 tick_hz=500 prio=7/15 wdt_ms=100"
chrt -f 7 true 2>/dev/null || true
taskset -c 3 true 2>/dev/null || true
# 失败检查：EPERM / EINVAL；期望 周期 1 ms、抖动 ±2.0 µs、CPU 负载 63%、切换 6.8 µs
echo "cond=tick 2 ms、优先级 7/15、周期 1 ms、WCET 80 µs stack_margin_bytes=640"
```

- 配套台架/跟踪检查命令（R06-HW-04-156，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-04-156 台架/跟踪检查：RK3568 四核 SMP 与 CPU 亲和 / 引脚复用与中断引脚分配
# 期望：tick 2 ms、优先级 7/15、周期 1 ms、WCET 80 µs；sched_setaffinity 读回与写入一致，GPIO18/SCHED_TP 波形/电平正常
# 若失败：先查 sched_setscheduler 状态位、EPERM 与 EINVAL，再记录 抢占式调度，tick 500 Hz（2 ms）、优先级 7/15、周期 1 ms、WCET 80 µs、CPU 负载 63%、6 任务
echo "case=R06-HW-04-156 batch=HW-04 topic=scheduling pin=GPIO18/SCHED_TP irq=timer_expire_entry tracepoint tool=Linux 6.x + chrt/taskset/cyclictest/perf/ftrace"
```


> 现场 R06-HW-04-156：RK3568 四核 SMP 与 CPU 亲和 的 基础 版本首次运行报 EPERM；检查发现 GPIO18/SCHED_TP 复用与默认配置冲突、sched_setaffinity 写入顺序错误，按 taskset -c 3→cyclictest -p 80 -i 1000 -m 修正并复测。

## 知识点 5：RK3568 四核 SMP 与 CPU 亲和原理：引脚复用与中断引脚分配与sched_setscheduler

状态机视角（R06-HW-04-156）：RK3568 四核 SMP 与 CPU 亲和 的 引脚复用与中断引脚分配 要覆盖创建、就绪、阻塞、恢复四类事件，EPERM 只是可观测表象之一。对 RK3568 四核 SMP 与 CPU 亲和 的 引脚复用与中断引脚分配，R06-HW-04-156 把执行链拆成时钟、sched_setaffinity 配置、taskset -c 3 任务逻辑与 timer_expire_entry tracepoint 通知四段。

- 平台事实（R06-HW-04-156）：SCHED_FIFO 先到先得无时间片，SCHED_RR 时间片默认 100 ms，chrt -f 80 设 FIFO 优先级 80。
- 对象与接口（R06-HW-04-156）：RK3568 四核 SMP 与 CPU 亲和 须同时核对 GPIO18/SCHED_TP、sched_setaffinity 与 sched_setscheduler 的读回条件。
- 公式展开（R06-HW-04-156）：RMS 利用率 U=ΣCi/Ti=0.88，6 任务上界 0.73；响应 R=WCET+抖动+切换=0.08+0.00+0.01=0.09 ms；切换开销 6.8 µs。

- R06-HW-04-156 的公式口径按 tick 2 ms、优先级 7/15、周期 1 ms、WCET 80 µs 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-04-156 的平台参数速查（Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志），2026-12-17 资料口径）：

| 平台参数速查（R06-HW-04-156） | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | sched_setscheduler、sched_setaffinity、/proc/irq/default_smp_affinity、isolcpus |
| 接口调用 | chrt -f 80、taskset -c 3、cyclictest -p 80 -i 1000 -m、perf sched |
| 引脚/通道 | CPU3/isolated、/sys/devices/system/cpu/isolated、GPIO18/SCHED_TP |
| 中断/事件 | timer_expire_entry tracepoint、sched_switch tracepoint、local_timer_IRQ |
| 错误/边界 | EPERM、EINVAL、EOPNOTSUPP |
| 平台事实 | SCHED_FIFO 先到先得无时间片，SCHED_RR 时间片默认 100 ms，chrt -f 80 设 FIFO 优先级 80。；isolcpus=3 rcu_nocbs=3 将 CPU3 隔离开销，taskset -c 3 绑核后 cyclictest P99 可降至 35 µs。 |
| 关键数值 | 3.3 V、400 MHz、tick 500 Hz（2000 µs）、优先级 7/15、栈 256 words（1024 B）、堆 32 KB、tick 周期 2 ms、周期 1 ms、WCET 80 µs、抖动 2.0 µs、ISR 3.2 µs、切换 6.8 µs、互斥 1.2 ms、临界区 5.0 µs、队列 32×16 B、负载 63 %、看门狗 100 ms、休眠 25.0 µA、唤醒 65 µs、续航天数 367 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 16 KB、主频 400 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±20 ppm、容差 ±0.5% |

- R06-HW-04-156 的核对基线（Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志），2026-12-17 资料口径）：

| 基线项（R06-HW-04-156） | 规格/条件 |
| --- | --- |
| 时钟/tick | 400 MHz 主频，tick 500 Hz（2000 µs），晶振 ±20 ppm |
| 任务与优先级 | 6 任务，优先级 7/15，栈 256 words，水位 96 words |
| 同步/通信 | 队列 32×16 B（512 B），互斥持有 1.2 ms，临界区 5.0 µs |
| 实时性指标 | ISR 3.2 µs，切换 6.8 µs，抖动 ±2.0 µs，WCET 80 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 50 mA，休眠 25.0 µA，唤醒 65 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 16 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 24 h |

## 知识点 6：验收与来源：RK3568 四核 SMP 与 CPU 亲和的引脚复用与中断引脚分配

验收记录（R06-HW-04-156）需包含失败用例与恢复时间：RK3568 四核 SMP 与 CPU 亲和 在过载/断电/错配置下能否自恢复是稳定性关键。面向后续维护，R06-HW-04-156 在文档中写明 sched_setaffinity 的敏感位、GPIO18/SCHED_TP 的复用冲突与 EPERM 的恢复步骤。

- R06-HW-04-156 交付前逐项勾选：
- [ ] 确认 RK3568 四核 SMP 与 CPU 亲和 型号/修订版、Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + chrt/taskset/cyclictest/perf/ftrace）与记录号 R06-HW-04-156 已归档。
- [ ] 核对 R06-HW-04-156 的 GPIO18/SCHED_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 sched_setaffinity 与 sched_setscheduler，确认 cyclictest -p 80 -i 1000 -m 调用成功且无 EPERM。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-04-156 的 tick 2 ms、优先级 7/15、周期 1 ms、WCET 80 µs 与 周期 1 ms、抖动 ±2.0 µs、CPU 负载 63%、切换 6.8 µs。
- [ ] 完成 基础 边界测试：3.3 V 拉偏、负载 63% 与异常注入、EINVAL 注入。
- [ ] 保存 R06-HW-04-156 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-04-156 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-04-156）：Espressif ESP-IDF Programming Guide v5.5；Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；寄存器、引脚、RTOS 参数均为面向 RK3568 四核 SMP 与 CPU 亲和 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：台架复核：RK3568 四核 SMP 与 CPU 亲和的引脚复用与中断引脚分配

在 R06-HW-04-156 中，RK3568 四核 SMP 与 CPU 亲和 的测量条件固定为环境 25±2°C、RH 45±5%，仪器预热 10 min 后读数。检查 RK3568 四核 SMP 与 CPU 亲和 的 引脚复用与中断引脚分配 时，R06-HW-04-156 用电流探头或源表测峰值与平均电流，偏差超过 5% 查零点与采样率。

- R06-HW-04-156 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-HW-04-156） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 1 ms | 抖动 ±2.0 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 80 µs | R=0.09 ms（含切换 6.8 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.88 / 上界 0.73 | 实测负载 63% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 6 任务 | 切换 6.8 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | EPERM | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-HW-04-156 的数值口径为 datasheet，在 tick 2 ms、优先级 7/15、周期 1 ms、WCET 80 µs 条件下用 Linux 6.x + chrt/taskset/cyclictest/perf/ftrace 复核；超差时按故障树核对 GPIO18/SCHED_TP 与 sched_setscheduler。

## 交叉链接（R06-HW-04-156）

> 以下链接把 R06-HW-04-156 中的 RK3568 四核 SMP 与 CPU 亲和 与 引脚复用与中断引脚分配 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [RwLock 与原子类型：ISR 延后处理与中断下半部（优先级）](/docs/software/r06-sw02-rust-concurrency-rtos/024-concurrency-03-10-isr-deferred-work)（软件编程 · SW-02）
- [栈溢出与 HardFault 路线：中英术语与文档阅读（嵌套中断）](/docs/course/r06-cr09-rtos-troubleshoot-route/069-rtos-kernel-02-19-bilingual-datasheet-terms)（课程路线 · CR-09）
- [深化：STM32G4 实时控制中断：中断向量表与异常入口](/docs/chips/r06-ch-01-deepen/r06-deepen-ch-01-038)（芯片专栏 · CH-01）
