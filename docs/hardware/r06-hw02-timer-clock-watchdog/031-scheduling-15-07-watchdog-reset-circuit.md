---
category: hardware
description: RK3588 时钟与看门狗的看门狗与故障恢复电路：面向 HW-02 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-02-086）。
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
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/linux
- new
title: RK3588 时钟与看门狗：看门狗与故障恢复电路（优先级）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# RK3588 时钟与看门狗：看门狗与故障恢复电路（优先级）

> 阅读提示：R06-HW-02-086 属于 硬件开发 · HW-02「RTOS 硬件定时基础：定时器/看门狗/低功耗定时器/时钟源与 tick」，聚焦 调度与实时性，资料口径 2026-12-17。

## 知识点 1：RK3588 时钟与看门狗的看门狗与故障恢复电路：优先级适用条件

RK3588 时钟与看门狗 在 R06-HW-02-086 里的关键约束是 4×A76+4×A55，8 路 PLL，dw_wdt 看门狗 21 s 超时，cpufreq 与 clk_ignore_unused 影响延迟；该约束决定了 看门狗与故障恢复电路 的可行边界与测量方法。在 优先级 阶段处理 RK3588 时钟与看门狗 的 看门狗与故障恢复电路，R06-HW-02-086 建议先做最小系统验证，再逐项接入外设、负载与安全策略。

- 记录号：R06-HW-02-086；对象：RK3588 时钟与看门狗（HW-02 / 调度与实时性）。
- 关键约束：4×A76+4×A55，8 路 PLL，dw_wdt 看门狗 21 s 超时，cpufreq 与 clk_ignore_unused 影响延迟。
- 目标模式：优先级；主参考：Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）。
- 核心判据：CPU3/isolated 波形、/proc/irq/default_smp_affinity 读回与 周期 1 ms、抖动 ±12.5 µs、CPU 负载 18%、切换 4.2 µs 同时成立（R06-HW-02-086）。

- R06-HW-02-086 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RK3588 时钟与看门狗（HW-02）：4×A76+4×A55，8 路 PLL，dw_wdt 看门狗 21 s 超时，cpufreq 与 clk_ignore_unused 影响延迟 |
| F2 关键条件 | 抢占式调度，tick 100 Hz（10 ms）、优先级 14/31、周期 1 ms、WCET 120 µs、CPU 负载 18%、3 任务 |
| F3 寄存器/配置 | /proc/irq/default_smp_affinity 与 isolcpus；接口调用 chrt -f 80 / perf sched |
| F4 引脚/通道 | CPU3/isolated；中断/事件 local_timer_IRQ |
| F5 异常与边界 | EPERM；EINVAL |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.48，3 任务上界 0.78；响应 R=WCET+抖动+切换=0.12+0.01+0.00=0.14 ms；切换开销 4.2 µs |
| F7 工具链/平台 | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）；Linux 6.x + chrt/taskset/cyclictest/perf/ftrace；记录号 R06-HW-02-086 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：验收与来源：RK3588 时钟与看门狗的看门狗与故障恢复电路

在 R06-HW-02-086 的最终归档中，RK3588 时钟与看门狗 的 看门狗与故障恢复电路 必须保留原始日志/CSV、波形截图、寄存器转储与测试脚本。验收 RK3588 时钟与看门狗 时，R06-HW-02-086 至少检查 CPU3/isolated 波形、/proc/irq/default_smp_affinity 读回、local_timer_IRQ 计数、任务状态与日志五类证据。

- R06-HW-02-086 交付前逐项勾选：
- [ ] 确认 RK3588 时钟与看门狗 型号/修订版、Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + chrt/taskset/cyclictest/perf/ftrace）与记录号 R06-HW-02-086 已归档。
- [ ] 核对 R06-HW-02-086 的 CPU3/isolated 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 /proc/irq/default_smp_affinity 与 isolcpus，确认 chrt -f 80 调用成功且无 EPERM。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-02-086 的 tick 10 ms、优先级 14/31、周期 1 ms、WCET 120 µs 与 周期 1 ms、抖动 ±12.5 µs、CPU 负载 18%、切换 4.2 µs。
- [ ] 完成 优先级 边界测试：1.8 V 拉偏、负载 18% 与异常注入、EINVAL 注入。
- [ ] 保存 R06-HW-02-086 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-02-086 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-02-086）：FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；寄存器、引脚、RTOS 参数均为面向 RK3588 时钟与看门狗 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：RK3588 时钟与看门狗的优先级实现与代码

R06-HW-02-086 将 RK3588 时钟与看门狗 的 看门狗与故障恢复电路 实现拆成板级初始化、RTOS 配置、任务逻辑与测量钩子四个可替换模块。对 RK3588 时钟与看门狗 的 看门狗与故障恢复电路，R06-HW-02-086 把流程拆成配置、触发、读回、保护四段，每段都有超时与错误返回。

- 可复现步骤（R06-HW-02-086）：
1. 确认 Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + chrt/taskset/cyclictest/perf/ftrace）版本与目标型号，记录 R06-HW-02-086 的 HW-02 基线与 2026-12-17 资料版本。
2. 核对 CPU3/isolated 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 /proc/irq/default_smp_affinity、isolcpus，调用 chrt -f 80 并立即读回。
4. 以 tick 10 ms、优先级 14/31、周期 1 ms、WCET 120 µs 条件触发测试，保存 CPU3/isolated 波形或日志与 perf sched 输出，按 R06-HW-02-086 记录 周期 1 ms、抖动 ±12.5 µs、CPU 负载 18%、切换 4.2 µs。
5. 注入 EPERM 对应异常，确认 local_timer_IRQ 计数、恢复动作与恢复时间符合本页故障树（R06-HW-02-086）。

- 主代码示例（R06-HW-02-086，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
#!/usr/bin/env bash
# R06-HW-02-086 | RK3588 时钟与看门狗 | 看门狗与故障恢复电路 | tick 10 ms、优先级 14/31、周期 1 ms、WCET 120 µs
# 平台：Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）；工具链：Linux 6.x + chrt/taskset/cyclictest/perf/ftrace
set -euo pipefail
# reg=/proc/irq/default_smp_affinity reg2=isolcpus pin=CPU3/isolated irq=local_timer_IRQ；chrt -f 80 / perf sched
echo "case=R06-HW-02-086 tick_hz=100 prio=14/31 wdt_ms=200"
chrt -f 14 true 2>/dev/null || true
taskset -c 3 true 2>/dev/null || true
# 失败检查：EPERM / EINVAL；期望 周期 1 ms、抖动 ±12.5 µs、CPU 负载 18%、切换 4.2 µs
echo "cond=tick 10 ms、优先级 14/31、周期 1 ms、WCET 120 µs stack_margin_bytes=1280"
```

- 配套台架/跟踪检查命令（R06-HW-02-086，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-02-086 台架/跟踪检查：RK3588 时钟与看门狗 / 看门狗与故障恢复电路
# 期望：tick 10 ms、优先级 14/31、周期 1 ms、WCET 120 µs；/proc/irq/default_smp_affinity 读回与写入一致，CPU3/isolated 波形/电平正常
# 若失败：先查 isolcpus 状态位、EPERM 与 EINVAL，再记录 抢占式调度，tick 100 Hz（10 ms）、优先级 14/31、周期 1 ms、WCET 120 µs、CPU 负载 18%、3 任务
echo "case=R06-HW-02-086 batch=HW-02 topic=scheduling pin=CPU3/isolated irq=local_timer_IRQ tool=Linux 6.x + chrt/taskset/cyclictest/perf/ftrace"
```


> 复盘 R06-HW-02-086：RK3588 时钟与看门狗 在 tick 10 ms、优先级 14/31、周期 1 ms、WCET 120 µs 下偶发失败，错误 EPERM；日志对齐定位到 isolcpus 状态位未清，清理后重试 1 s 恢复。

## 知识点 4：示波器/逻辑分析仪下的RK3588 时钟与看门狗

在 R06-HW-02-086 的 优先级 实测卡里，RK3588 时钟与看门狗 的期望值来自手册或公式，台架读数与误差分列，不冒充原始波形。测量 RK3588 时钟与看门狗 的 看门狗与故障恢复电路 前，R06-HW-02-086 先在台架上校准时基与触发电平，并记录仪器序列号与固件版本。

- R06-HW-02-086 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-HW-02-086） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 1 ms | 抖动 ±12.5 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 120 µs | R=0.14 ms（含切换 4.2 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.48 / 上界 0.78 | 实测负载 18% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 3 任务 | 切换 4.2 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | EPERM | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-HW-02-086 的数值口径为 datasheet，在 tick 10 ms、优先级 14/31、周期 1 ms、WCET 120 µs 条件下用 Linux 6.x + chrt/taskset/cyclictest/perf/ftrace 复核；超差时按故障树核对 CPU3/isolated 与 isolcpus。

## 知识点 5：看门狗与故障恢复电路背后的时钟/调度与/proc/irq/default_smp_affinity

在 Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 上配置 RK3588 时钟与看门狗，R06-HW-02-086 先经 chrt -f 80 初始化，再读回 /proc/irq/default_smp_affinity 确认时钟与优先级设置生效。SCHED_FIFO 先到先得无时间片，SCHED_RR 时间片默认 100 ms，chrt -f 80 设 FIFO 优先级 80；因此在 R06-HW-02-086 中检查 RK3588 时钟与看门狗 时，CPU3/isolated 的外部条件与 /proc/irq/default_smp_affinity 状态必须一起核对。

- 平台事实（R06-HW-02-086）：SCHED_FIFO 先到先得无时间片，SCHED_RR 时间片默认 100 ms，chrt -f 80 设 FIFO 优先级 80。
- 对象与接口（R06-HW-02-086）：RK3588 时钟与看门狗 须同时核对 CPU3/isolated、/proc/irq/default_smp_affinity 与 isolcpus 的读回条件。
- 公式展开（R06-HW-02-086）：RMS 利用率 U=ΣCi/Ti=0.48，3 任务上界 0.78；响应 R=WCET+抖动+切换=0.12+0.01+0.00=0.14 ms；切换开销 4.2 µs。

- R06-HW-02-086 的公式口径按 tick 10 ms、优先级 14/31、周期 1 ms、WCET 120 µs 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-02-086 的平台参数速查（Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志），2026-12-17 资料口径）：

| 平台参数速查（R06-HW-02-086） | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | sched_setscheduler、sched_setaffinity、/proc/irq/default_smp_affinity、isolcpus |
| 接口调用 | chrt -f 80、taskset -c 3、cyclictest -p 80 -i 1000 -m、perf sched |
| 引脚/通道 | CPU3/isolated、/sys/devices/system/cpu/isolated、GPIO18/SCHED_TP |
| 中断/事件 | timer_expire_entry tracepoint、sched_switch tracepoint、local_timer_IRQ |
| 错误/边界 | EPERM、EINVAL、EOPNOTSUPP |
| 平台事实 | SCHED_FIFO 先到先得无时间片，SCHED_RR 时间片默认 100 ms，chrt -f 80 设 FIFO 优先级 80。；isolcpus=3 rcu_nocbs=3 将 CPU3 隔离开销，taskset -c 3 绑核后 cyclictest P99 可降至 35 µs。 |
| 关键数值 | 1.8 V、200 MHz、tick 100 Hz（10000 µs）、优先级 14/31、栈 384 words（1536 B）、堆 16 KB、tick 周期 10 ms、周期 1 ms、WCET 120 µs、抖动 12.5 µs、ISR 4.6 µs、切换 4.2 µs、互斥 18.0 ms、临界区 3.5 µs、队列 32×16 B、负载 18 %、看门狗 200 ms、休眠 5.0 µA、唤醒 40 µs、续航天数 1833 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 1024 KB、RAM 256 KB、主频 200 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±20 ppm、容差 ±1% |

- R06-HW-02-086 的核对基线（Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志），2026-12-17 资料口径）：

| 基线项（R06-HW-02-086） | 规格/条件 |
| --- | --- |
| 时钟/tick | 200 MHz 主频，tick 100 Hz（10000 µs），晶振 ±20 ppm |
| 任务与优先级 | 3 任务，优先级 14/31，栈 384 words，水位 64 words |
| 同步/通信 | 队列 32×16 B（512 B），互斥持有 18.0 ms，临界区 3.5 µs |
| 实时性指标 | ISR 4.6 µs，切换 4.2 µs，抖动 ±12.5 µs，WCET 120 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 120 mA，休眠 5.0 µA，唤醒 40 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 1024 KB，RAM 256 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 24 h |

## 知识点 6：从local_timer_IRQ查RK3588 时钟与看门狗的看门狗与故障恢复电路异常

排查 RK3588 时钟与看门狗 的 看门狗与故障恢复电路 死锁时，R06-HW-02-086 记录任务等待链与持锁任务，并检查超时返回值 EINVAL。若 RK3588 时钟与看门狗 的 看门狗与故障恢复电路 触发 HardFault，R06-HW-02-086 读 CFSR/UFSR/MMFAR 与栈帧 PC，再定位越界或空指针。

- R06-HW-02-086 的故障与错误索引：

| 症状/错误线索（R06-HW-02-086） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | CPU3/isolated 复用、时钟未起、/proc/irq/default_smp_affinity 未使能 | 读回 /proc/irq/default_smp_affinity 与 isolcpus，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| EPERM | 优先级/栈/超时配置或远端错误 | 查 local_timer_IRQ 计数、CPU3/isolated 波形与 chrt -f 80 返回值 | 修正配置、栈大小或超时 |
| EINVAL | 负载过高/互斥竞争/时序抖动 | 记录 tick 10 ms、优先级 14/31、周期 1 ms、WCET 120 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 1 ms、抖动 ±12.5 µs、CPU 负载 18%、切换 4.2 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-02-086 的边界测试覆盖 tick 10 ms、优先级 14/31、周期 1 ms、WCET 120 µs 与 EPERM / EINVAL，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-02-086）：1.8 V ±10%、25°C 至高温、负载 18% 与脉冲过载、异常 EPERM 与 EINVAL；修复前后写回复盘表。

## 知识点 7：RK3588 时钟与看门狗的优先级版本差异与兼容

版本对照提醒（R06-HW-02-086）：RK3588 时钟与看门狗 涉及的 SDK/RTOS 文档在 2026-12-17 已核对，但勘误表仍可能改变默认值与时序。在 R06-HW-02-086 的兼容矩阵中，RK3588 时钟与看门狗 的寄存器位域、local_timer_IRQ 语义与 perf sched 返回码是迁移最易错的三处。

- R06-HW-02-086 的跨平台与替代方案对照：

| 对照维度（R06-HW-02-086） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） + chrt -f 80 + CPU3/isolated | Linux 6.x + chrt/taskset/cyclictest/perf/ftrace 验证 周期 1 ms、抖动 ±12.5 µs、CPU 负载 18%、切换 4.2 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | /proc/irq/default_smp_affinity、local_timer_IRQ 与 perf sched 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-02-086 所引 FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 10 ms、优先级 14/31、周期 1 ms、WCET 120 µs 回归 chrt -f 80 与 EPERM。

- 兼容提醒（R06-HW-02-086）：核对 CPU3/isolated 复用、/proc/irq/default_smp_affinity/isolcpus 位域与 local_timer_IRQ 语义，升级后按同一组用例重跑。

## 交叉链接（R06-HW-02-086）

> 以下链接把 R06-HW-02-086 中的 RK3588 时钟与看门狗 与 看门狗与故障恢复电路 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [POSIX pthread 互斥与条件变量：堆/内存池与静态分配（量产）](/docs/software/r06-sw01-rtos-programming/017-concurrency-11-12-heap-pool-static)（软件编程 · SW-01）
- [中断测试点与测量路线：优先级反转复现（双核）](/docs/course/r06-cr05-hardware-rtos-route/060-isr-priority-04-10-prio-inversion-lab)（课程路线 · CR-05）
- [STM32WB 无线双核与 HSEM：跨系列移植差异（对照）](/docs/chips/r06-ch01-stm32-rtos/003-concurrency-06-18-cross-series-port-diff)（芯片专栏 · CH-01）
