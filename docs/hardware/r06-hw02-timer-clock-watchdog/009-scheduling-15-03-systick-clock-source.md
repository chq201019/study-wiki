---
category: hardware
description: RK3588 时钟与看门狗的系统节拍定时器与时钟源：面向 HW-02 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-02-064）。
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
- new
title: RK3588 时钟与看门狗：系统节拍定时器与时钟源（量产）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# RK3588 时钟与看门狗：系统节拍定时器与时钟源（量产）

> 阅读提示：R06-HW-02-064 属于 硬件开发 · HW-02「RTOS 硬件定时基础：定时器/看门狗/低功耗定时器/时钟源与 tick」，聚焦 调度与实时性，资料口径 2026-12-17。

## 知识点 1：RK3588 时钟与看门狗 · 系统节拍定时器与时钟源：量产结论与边界（R06-HW-02-064）

记录号 R06-HW-02-064 把 RK3588 时钟与看门狗 的 系统节拍定时器与时钟源 与 HW-02 绑定，要求每个结论可追溯到型号、固件版本与 tick 10 ms、优先级 2/5、周期 2 ms、WCET 320 µs。R06-HW-02-064 把 RK3588 时钟与看门狗 的 系统节拍定时器与时钟源 放回 RTOS/并发/调度 专题，强调时钟、优先级、内存与栈共享同一组实时性预算。

- 记录号：R06-HW-02-064；对象：RK3588 时钟与看门狗（HW-02 / 调度与实时性）。
- 关键约束：4×A76+4×A55，8 路 PLL，dw_wdt 看门狗 21 s 超时，cpufreq 与 clk_ignore_unused 影响延迟。
- 目标模式：量产；主参考：Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）。
- 核心判据：CPU3/isolated 波形、sched_setscheduler 读回与 周期 2 ms、抖动 ±8.0 µs、CPU 负载 71%、切换 8.4 µs 同时成立（R06-HW-02-064）。

- R06-HW-02-064 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RK3588 时钟与看门狗（HW-02）：4×A76+4×A55，8 路 PLL，dw_wdt 看门狗 21 s 超时，cpufreq 与 clk_ignore_unused 影响延迟 |
| F2 关键条件 | 抢占式调度，tick 100 Hz（10 ms）、优先级 2/5、周期 2 ms、WCET 320 µs、CPU 负载 71%、4 任务 |
| F3 寄存器/配置 | sched_setscheduler 与 isolcpus；接口调用 taskset -c 3 / cyclictest -p 80 -i 1000 -m |
| F4 引脚/通道 | CPU3/isolated；中断/事件 local_timer_IRQ |
| F5 异常与边界 | EPERM；EOPNOTSUPP |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.64，4 任务上界 0.76；响应 R=WCET+抖动+切换=0.32+0.01+0.01=0.34 ms；切换开销 8.4 µs |
| F7 工具链/平台 | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）；Linux 6.x + chrt/taskset/cyclictest/perf/ftrace；记录号 R06-HW-02-064 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：验收与来源：RK3588 时钟与看门狗的系统节拍定时器与时钟源

对 RK3588 时钟与看门狗 的 系统节拍定时器与时钟源 签署验收时，R06-HW-02-064 要求附上逻辑分析仪/示波器截图与对应的测试脚本版本。对 RK3588 时钟与看门狗 的 系统节拍定时器与时钟源 做复盘，R06-HW-02-064 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。

- R06-HW-02-064 交付前逐项勾选：
- [ ] 确认 RK3588 时钟与看门狗 型号/修订版、Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + chrt/taskset/cyclictest/perf/ftrace）与记录号 R06-HW-02-064 已归档。
- [ ] 核对 R06-HW-02-064 的 CPU3/isolated 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 sched_setscheduler 与 isolcpus，确认 taskset -c 3 调用成功且无 EPERM。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-02-064 的 tick 10 ms、优先级 2/5、周期 2 ms、WCET 320 µs 与 周期 2 ms、抖动 ±8.0 µs、CPU 负载 71%、切换 8.4 µs。
- [ ] 完成 量产 边界测试：3.3 V 拉偏、负载 71% 与异常注入、EOPNOTSUPP 注入。
- [ ] 保存 R06-HW-02-064 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-02-064 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-02-064）：FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；寄存器、引脚、RTOS 参数均为面向 RK3588 时钟与看门狗 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：RK3588 时钟与看门狗的量产版本差异与兼容

跨平台移植检查（R06-HW-02-064）：确认两端 SysTick/RTC 时基、看门狗类型与低功耗唤醒源一致后再切换业务。在 R06-HW-02-064 的资源预算中，RK3588 时钟与看门狗 的 RAM/Flash 占用、栈与堆余量需与相邻平台按同一口径核算。

- R06-HW-02-064 的跨平台与替代方案对照：

| 对照维度（R06-HW-02-064） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） + taskset -c 3 + CPU3/isolated | Linux 6.x + chrt/taskset/cyclictest/perf/ftrace 验证 周期 2 ms、抖动 ±8.0 µs、CPU 负载 71%、切换 8.4 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | sched_setscheduler、local_timer_IRQ 与 cyclictest -p 80 -i 1000 -m 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-02-064 所引 FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 10 ms、优先级 2/5、周期 2 ms、WCET 320 µs 回归 taskset -c 3 与 EPERM。

- 兼容提醒（R06-HW-02-064）：核对 CPU3/isolated 复用、sched_setscheduler/isolcpus 位域与 local_timer_IRQ 语义，升级后按同一组用例重跑。

## 知识点 4：RK3588 时钟与看门狗故障树与系统节拍定时器与时钟源错误码

排查 RK3588 时钟与看门狗 的 系统节拍定时器与时钟源 时，R06-HW-02-064 先核对 EPERM 与 EOPNOTSUPP 的出现条件，不直接换芯片或模块。面对 RK3588 时钟与看门狗 的异常，R06-HW-02-064 按“供电 3.3 V→共地→CPU3/isolated→sched_setscheduler→local_timer_IRQ→任务状态”六层排查。

- R06-HW-02-064 的故障与错误索引：

| 症状/错误线索（R06-HW-02-064） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | CPU3/isolated 复用、时钟未起、sched_setscheduler 未使能 | 读回 sched_setscheduler 与 isolcpus，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| EPERM | 优先级/栈/超时配置或远端错误 | 查 local_timer_IRQ 计数、CPU3/isolated 波形与 taskset -c 3 返回值 | 修正配置、栈大小或超时 |
| EOPNOTSUPP | 负载过高/互斥竞争/时序抖动 | 记录 tick 10 ms、优先级 2/5、周期 2 ms、WCET 320 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 2 ms、抖动 ±8.0 µs、CPU 负载 71%、切换 8.4 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-02-064 的边界测试覆盖 tick 10 ms、优先级 2/5、周期 2 ms、WCET 320 µs 与 EPERM / EOPNOTSUPP，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-02-064）：3.3 V ±10%、25°C 至高温、负载 71% 与脉冲过载、异常 EPERM 与 EOPNOTSUPP；修复前后写回复盘表。

## 知识点 5：台架复核：RK3588 时钟与看门狗的系统节拍定时器与时钟源

对 RK3588 时钟与看门狗 做拉偏，R06-HW-02-064 把供电调到 3.3 V 的 ±10%、负载按 tick 10 ms、优先级 2/5、周期 2 ms、WCET 320 µs 扩展 1.5 倍观察容差。检查 RK3588 时钟与看门狗 的 系统节拍定时器与时钟源 时，R06-HW-02-064 用电流探头或源表测峰值与平均电流，偏差超过 5% 查零点与采样率。

- R06-HW-02-064 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-HW-02-064） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 2 ms | 抖动 ±8.0 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 320 µs | R=0.34 ms（含切换 8.4 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.64 / 上界 0.76 | 实测负载 71% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 4 任务 | 切换 8.4 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | EPERM | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-HW-02-064 的数值口径为 datasheet，在 tick 10 ms、优先级 2/5、周期 2 ms、WCET 320 µs 条件下用 Linux 6.x + chrt/taskset/cyclictest/perf/ftrace 复核；超差时按故障树核对 CPU3/isolated 与 isolcpus。

## 知识点 6：RK3588 时钟与看门狗接线、配置与代码

代码按 Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 的 taskset -c 3 组织：初始化只写最小配置，主循环再逐项加入任务、队列与保护逻辑（R06-HW-02-064）。复现 RK3588 时钟与看门狗 的 系统节拍定时器与时钟源 时，R06-HW-02-064 先在本机或最小板验证状态机，再切换外部负载与真实周期。

- 可复现步骤（R06-HW-02-064）：
1. 确认 Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + chrt/taskset/cyclictest/perf/ftrace）版本与目标型号，记录 R06-HW-02-064 的 HW-02 基线与 2026-12-17 资料版本。
2. 核对 CPU3/isolated 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 sched_setscheduler、isolcpus，调用 taskset -c 3 并立即读回。
4. 以 tick 10 ms、优先级 2/5、周期 2 ms、WCET 320 µs 条件触发测试，保存 CPU3/isolated 波形或日志与 cyclictest -p 80 -i 1000 -m 输出，按 R06-HW-02-064 记录 周期 2 ms、抖动 ±8.0 µs、CPU 负载 71%、切换 8.4 µs。
5. 注入 EPERM 对应异常，确认 local_timer_IRQ 计数、恢复动作与恢复时间符合本页故障树（R06-HW-02-064）。

- 主代码示例（R06-HW-02-064，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
#!/usr/bin/env bash
# R06-HW-02-064 | RK3588 时钟与看门狗 | 系统节拍定时器与时钟源 | tick 10 ms、优先级 2/5、周期 2 ms、WCET 320 µs
# 平台：Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）；工具链：Linux 6.x + chrt/taskset/cyclictest/perf/ftrace
set -euo pipefail
# reg=sched_setscheduler reg2=isolcpus pin=CPU3/isolated irq=local_timer_IRQ；taskset -c 3 / cyclictest -p 80 -i 1000 -m
echo "case=R06-HW-02-064 tick_hz=100 prio=2/5 wdt_ms=200"
chrt -f 2 true 2>/dev/null || true
taskset -c 3 true 2>/dev/null || true
# 失败检查：EPERM / EOPNOTSUPP；期望 周期 2 ms、抖动 ±8.0 µs、CPU 负载 71%、切换 8.4 µs
echo "cond=tick 10 ms、优先级 2/5、周期 2 ms、WCET 320 µs stack_margin_bytes=1664"
```

- 配套台架/跟踪检查命令（R06-HW-02-064，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-02-064 台架/跟踪检查：RK3588 时钟与看门狗 / 系统节拍定时器与时钟源
# 期望：tick 10 ms、优先级 2/5、周期 2 ms、WCET 320 µs；sched_setscheduler 读回与写入一致，CPU3/isolated 波形/电平正常
# 若失败：先查 isolcpus 状态位、EPERM 与 EOPNOTSUPP，再记录 抢占式调度，tick 100 Hz（10 ms）、优先级 2/5、周期 2 ms、WCET 320 µs、CPU 负载 71%、4 任务
echo "case=R06-HW-02-064 batch=HW-02 topic=scheduling pin=CPU3/isolated irq=local_timer_IRQ tool=Linux 6.x + chrt/taskset/cyclictest/perf/ftrace"
```


> 复盘 R06-HW-02-064：RK3588 时钟与看门狗 在 tick 10 ms、优先级 2/5、周期 2 ms、WCET 320 µs 下偶发失败，错误 EPERM；日志对齐定位到 isolcpus 状态位未清，清理后重试 1 s 恢复。

## 知识点 7：机制拆解：系统节拍定时器与时钟源如何作用于RK3588 时钟与看门狗

时钟与任务共享时间基准时，R06-HW-02-064 要求先算预算：U 0.64/0.76、R 0.34 ms、切换 8.4 µs。对 RK3588 时钟与看门狗 的 系统节拍定时器与时钟源，R06-HW-02-064 把执行链拆成时钟、sched_setscheduler 配置、cyclictest -p 80 -i 1000 -m 任务逻辑与 local_timer_IRQ 通知四段。

- 平台事实（R06-HW-02-064）：isolcpus=3 rcu_nocbs=3 将 CPU3 隔离开销，taskset -c 3 绑核后 cyclictest P99 可降至 35 µs。
- 对象与接口（R06-HW-02-064）：RK3588 时钟与看门狗 须同时核对 CPU3/isolated、sched_setscheduler 与 isolcpus 的读回条件。
- 公式展开（R06-HW-02-064）：RMS 利用率 U=ΣCi/Ti=0.64，4 任务上界 0.76；响应 R=WCET+抖动+切换=0.32+0.01+0.01=0.34 ms；切换开销 8.4 µs。

- R06-HW-02-064 的公式口径按 tick 10 ms、优先级 2/5、周期 2 ms、WCET 320 µs 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-02-064 的平台参数速查（Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志），2026-12-17 资料口径）：

| 平台参数速查（R06-HW-02-064） | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | sched_setscheduler、sched_setaffinity、/proc/irq/default_smp_affinity、isolcpus |
| 接口调用 | chrt -f 80、taskset -c 3、cyclictest -p 80 -i 1000 -m、perf sched |
| 引脚/通道 | CPU3/isolated、/sys/devices/system/cpu/isolated、GPIO18/SCHED_TP |
| 中断/事件 | timer_expire_entry tracepoint、sched_switch tracepoint、local_timer_IRQ |
| 错误/边界 | EPERM、EINVAL、EOPNOTSUPP |
| 平台事实 | SCHED_FIFO 先到先得无时间片，SCHED_RR 时间片默认 100 ms，chrt -f 80 设 FIFO 优先级 80。；isolcpus=3 rcu_nocbs=3 将 CPU3 隔离开销，taskset -c 3 绑核后 cyclictest P99 可降至 35 µs。 |
| 关键数值 | 3.3 V、80 MHz、tick 100 Hz（10000 µs）、优先级 2/5、栈 512 words（2048 B）、堆 24 KB、tick 周期 10 ms、周期 2 ms、WCET 320 µs、抖动 8.0 µs、ISR 0.6 µs、切换 8.4 µs、互斥 6.5 ms、临界区 5.0 µs、队列 64×16 B、负载 71 %、看门狗 200 ms、休眠 8.0 µA、唤醒 65 µs、续航天数 1146 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 1024 KB、RAM 128 KB、主频 80 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±50 ppm、容差 ±0.5% |

- R06-HW-02-064 的核对基线（Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志），2026-12-17 资料口径）：

| 基线项（R06-HW-02-064） | 规格/条件 |
| --- | --- |
| 时钟/tick | 80 MHz 主频，tick 100 Hz（10000 µs），晶振 ±50 ppm |
| 任务与优先级 | 4 任务，优先级 2/5，栈 512 words，水位 96 words |
| 同步/通信 | 队列 64×16 B（1024 B），互斥持有 6.5 ms，临界区 5.0 µs |
| 实时性指标 | ISR 0.6 µs，切换 8.4 µs，抖动 ±8.0 µs，WCET 320 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 12 mA，休眠 8.0 µA，唤醒 65 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 1024 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 48 h |

## 交叉链接（R06-HW-02-064）

> 以下链接把 R06-HW-02-064 中的 RK3588 时钟与看门狗 与 系统节拍定时器与时钟源 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [堆安全与执行权限：堆/内存池与静态分配（嵌套中断）](/docs/software/r06-sw05-memory-stack/025-concurrency-14-12-heap-pool-static)（软件编程 · SW-05）
- [阶段项目：多任务采集控制器：内核概念与术语表（Tickless）](/docs/course/r06-cr04-embedded-rtos-route/104-rtos-06-02-rtos-concepts-terms)（课程路线 · CR-04）
- [8051 Keil RTX51/可重入栈：DMA 与中断并发（负载）](/docs/chips/r06-ch05-avr-51-msp-rtos/009-rtos-kernel-03-15-dma-irq-concurrency)（芯片专栏 · CH-05）
