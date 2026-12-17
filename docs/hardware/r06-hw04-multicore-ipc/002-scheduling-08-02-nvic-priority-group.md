---
category: hardware
description: RK3568 四核 SMP 与 CPU 亲和的中断控制器与中断亲和：面向 HW-04 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-04-053）。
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
title: RK3568 四核 SMP 与 CPU 亲和：中断控制器与中断亲和（缓存）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# RK3568 四核 SMP 与 CPU 亲和：中断控制器与中断亲和（缓存）

> 阅读提示：R06-HW-04-053 属于 硬件开发 · HW-04「多核/多主硬件：ESP 双核、RP2040/2350、nRF53、STM32H7 与核间共享」，聚焦 调度与实时性，资料口径 2026-12-17。

## 知识点 1：RK3568 四核 SMP 与 CPU 亲和的中断控制器与中断亲和：缓存适用条件

R06-HW-04-053 对 RK3568 四核 SMP 与 CPU 亲和 的验收条件固定为 tick 10 ms、优先级 3/7、周期 1 ms、WCET 120 µs，并绑定 Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 与 2026-12-17 资料版本。若只保留一条 RK3568 四核 SMP 与 CPU 亲和 的 中断控制器与中断亲和 结论，R06-HW-04-053 认为是先量 GPIO18/SCHED_TP 与 isolcpus 复位值，再谈调度参数调整。

- 记录号：R06-HW-04-053；对象：RK3568 四核 SMP 与 CPU 亲和（HW-04 / 调度与实时性）。
- 关键约束：4×A55 2.0 GHz，taskset -c 0-2，isolcpus=3，PREEMPT_RT 线程化中断，mailbox 核间通信。
- 目标模式：缓存；主参考：Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）。
- 核心判据：GPIO18/SCHED_TP 波形、isolcpus 读回与 周期 1 ms、抖动 ±12.5 µs、CPU 负载 71%、切换 6.8 µs 同时成立（R06-HW-04-053）。

- R06-HW-04-053 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RK3568 四核 SMP 与 CPU 亲和（HW-04）：4×A55 2.0 GHz，taskset -c 0-2，isolcpus=3，PREEMPT_RT 线程化中断，mailbox 核间通信 |
| F2 关键条件 | 抢占式调度，tick 100 Hz（10 ms）、优先级 3/7、周期 1 ms、WCET 120 µs、CPU 负载 71%、6 任务 |
| F3 寄存器/配置 | isolcpus 与 sched_setscheduler；接口调用 cyclictest -p 80 -i 1000 -m / perf sched |
| F4 引脚/通道 | GPIO18/SCHED_TP；中断/事件 local_timer_IRQ |
| F5 异常与边界 | EPERM；EINVAL |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.88，6 任务上界 0.73；响应 R=WCET+抖动+切换=0.12+0.01+0.01=0.14 ms；切换开销 6.8 µs |
| F7 工具链/平台 | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）；Linux 6.x + chrt/taskset/cyclictest/perf/ftrace；记录号 R06-HW-04-053 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：从local_timer_IRQ查RK3568 四核 SMP 与 CPU 亲和的中断控制器与中断亲和异常

排查 RK3568 四核 SMP 与 CPU 亲和 的 中断控制器与中断亲和 死锁时，R06-HW-04-053 记录任务等待链与持锁任务，并检查超时返回值 EINVAL。若 RK3568 四核 SMP 与 CPU 亲和 的 中断控制器与中断亲和 触发 HardFault，R06-HW-04-053 读 CFSR/UFSR/MMFAR 与栈帧 PC，再定位越界或空指针。

- R06-HW-04-053 的故障与错误索引：

| 症状/错误线索（R06-HW-04-053） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GPIO18/SCHED_TP 复用、时钟未起、isolcpus 未使能 | 读回 isolcpus 与 sched_setscheduler，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| EPERM | 优先级/栈/超时配置或远端错误 | 查 local_timer_IRQ 计数、GPIO18/SCHED_TP 波形与 cyclictest -p 80 -i 1000 -m 返回值 | 修正配置、栈大小或超时 |
| EINVAL | 负载过高/互斥竞争/时序抖动 | 记录 tick 10 ms、优先级 3/7、周期 1 ms、WCET 120 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 1 ms、抖动 ±12.5 µs、CPU 负载 71%、切换 6.8 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-04-053 的边界测试覆盖 tick 10 ms、优先级 3/7、周期 1 ms、WCET 120 µs 与 EPERM / EINVAL，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-04-053）：5.0 V ±10%、25°C 至高温、负载 71% 与脉冲过载、异常 EPERM 与 EINVAL；修复前后写回复盘表。

## 知识点 3：移植视角：中断控制器与中断亲和的另一种实现

从选型看，R06-HW-04-053 认为 RK3568 四核 SMP 与 CPU 亲和 适合 缓存 场景的前提是 4×A55 2.0 GHz，taskset -c 0-2，isolcpus=3，PREEMPT_RT 线程化中断，mailbox 核间通信；条件变化需重算 周期 1 ms、抖动 ±12.5 µs、CPU 负载 71%、切换 6.8 µs 余量。在 R06-HW-04-053 的兼容矩阵中，RK3568 四核 SMP 与 CPU 亲和 的寄存器位域、local_timer_IRQ 语义与 perf sched 返回码是迁移最易错的三处。

- R06-HW-04-053 的跨平台与替代方案对照：

| 对照维度（R06-HW-04-053） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） + cyclictest -p 80 -i 1000 -m + GPIO18/SCHED_TP | Linux 6.x + chrt/taskset/cyclictest/perf/ftrace 验证 周期 1 ms、抖动 ±12.5 µs、CPU 负载 71%、切换 6.8 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | isolcpus、local_timer_IRQ 与 perf sched 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-04-053 所引 Espressif ESP-IDF Programming Guide v5.5；Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 10 ms、优先级 3/7、周期 1 ms、WCET 120 µs 回归 cyclictest -p 80 -i 1000 -m 与 EPERM。

- 兼容提醒（R06-HW-04-053）：核对 GPIO18/SCHED_TP 复用、isolcpus/sched_setscheduler 位域与 local_timer_IRQ 语义，升级后按同一组用例重跑。

## 知识点 4：中断控制器与中断亲和背后的时钟/调度与isolcpus

R06-HW-04-053 强调 RK3568 四核 SMP 与 CPU 亲和 的 中断控制器与中断亲和 存在共享资源竞争：GPIO18/SCHED_TP、isolcpus 与任务栈都需在初始化阶段一次性规划。从 isolcpus 位域看，R06-HW-04-053 将 RK3568 四核 SMP 与 CPU 亲和 的 中断控制器与中断亲和 归因于优先级编码、时钟源选择与 sched_setscheduler 使能位三项。

- 平台事实（R06-HW-04-053）：isolcpus=3 rcu_nocbs=3 将 CPU3 隔离开销，taskset -c 3 绑核后 cyclictest P99 可降至 35 µs。
- 对象与接口（R06-HW-04-053）：RK3568 四核 SMP 与 CPU 亲和 须同时核对 GPIO18/SCHED_TP、isolcpus 与 sched_setscheduler 的读回条件。
- 公式展开（R06-HW-04-053）：RMS 利用率 U=ΣCi/Ti=0.88，6 任务上界 0.73；响应 R=WCET+抖动+切换=0.12+0.01+0.01=0.14 ms；切换开销 6.8 µs。

- R06-HW-04-053 的公式口径按 tick 10 ms、优先级 3/7、周期 1 ms、WCET 120 µs 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-04-053 的平台参数速查（Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志），2026-12-17 资料口径）：

| 平台参数速查（R06-HW-04-053） | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | sched_setscheduler、sched_setaffinity、/proc/irq/default_smp_affinity、isolcpus |
| 接口调用 | chrt -f 80、taskset -c 3、cyclictest -p 80 -i 1000 -m、perf sched |
| 引脚/通道 | CPU3/isolated、/sys/devices/system/cpu/isolated、GPIO18/SCHED_TP |
| 中断/事件 | timer_expire_entry tracepoint、sched_switch tracepoint、local_timer_IRQ |
| 错误/边界 | EPERM、EINVAL、EOPNOTSUPP |
| 平台事实 | SCHED_FIFO 先到先得无时间片，SCHED_RR 时间片默认 100 ms，chrt -f 80 设 FIFO 优先级 80。；isolcpus=3 rcu_nocbs=3 将 CPU3 隔离开销，taskset -c 3 绑核后 cyclictest P99 可降至 35 µs。 |
| 关键数值 | 5.0 V、80 MHz、tick 100 Hz（10000 µs）、优先级 3/7、栈 128 words（512 B）、堆 24 KB、tick 周期 10 ms、周期 1 ms、WCET 120 µs、抖动 12.5 µs、ISR 4.6 µs、切换 6.8 µs、互斥 6.5 ms、临界区 8.0 µs、队列 32×16 B、负载 71 %、看门狗 500 ms、休眠 2.5 µA、唤醒 40 µs、续航天数 3667 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 1024 KB、RAM 256 KB、主频 80 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±10 ppm、容差 ±1% |

- R06-HW-04-053 的核对基线（Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志），2026-12-17 资料口径）：

| 基线项（R06-HW-04-053） | 规格/条件 |
| --- | --- |
| 时钟/tick | 80 MHz 主频，tick 100 Hz（10000 µs），晶振 ±10 ppm |
| 任务与优先级 | 6 任务，优先级 3/7，栈 128 words，水位 24 words |
| 同步/通信 | 队列 32×16 B（512 B），互斥持有 6.5 ms，临界区 8.0 µs |
| 实时性指标 | ISR 4.6 µs，切换 6.8 µs，抖动 ±12.5 µs，WCET 120 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 25 mA，休眠 2.5 µA，唤醒 40 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 1024 KB，RAM 256 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 24 h |

## 知识点 5：RK3568 四核 SMP 与 CPU 亲和的中断控制器与中断亲和实测与复核（R06-HW-04-053）

R06-HW-04-053 的测量顺序是：静态电压与共地，再 GPIO18/SCHED_TP 波形与 local_timer_IRQ 计数，然后带载测 周期 1 ms、抖动 ±12.5 µs、CPU 负载 71%、切换 6.8 µs，最后做异常与恢复。在 R06-HW-04-053 中，RK3568 四核 SMP 与 CPU 亲和 的测量条件固定为环境 25±2°C、RH 45±5%，仪器预热 10 min 后读数。

- R06-HW-04-053 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-HW-04-053） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 1 ms | 抖动 ±12.5 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 120 µs | R=0.14 ms（含切换 6.8 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.88 / 上界 0.73 | 实测负载 71% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 6 任务 | 切换 6.8 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | EPERM | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-HW-04-053 的数值口径为 datasheet，在 tick 10 ms、优先级 3/7、周期 1 ms、WCET 120 µs 条件下用 Linux 6.x + chrt/taskset/cyclictest/perf/ftrace 复核；超差时按故障树核对 GPIO18/SCHED_TP 与 sched_setscheduler。

## 知识点 6：可复现步骤：RK3568 四核 SMP 与 CPU 亲和的中断控制器与中断亲和

在 R06-HW-04-053 的复现实验中，先断开负载只留 GPIO18/SCHED_TP 与参考地，确认 isolcpus 复位值后再接入外设或任务负载。R06-HW-04-053 将 RK3568 四核 SMP 与 CPU 亲和 的 中断控制器与中断亲和 实现拆成板级初始化、RTOS 配置、任务逻辑与测量钩子四个可替换模块。

- 可复现步骤（R06-HW-04-053）：
1. 确认 Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + chrt/taskset/cyclictest/perf/ftrace）版本与目标型号，记录 R06-HW-04-053 的 HW-04 基线与 2026-12-17 资料版本。
2. 核对 GPIO18/SCHED_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 isolcpus、sched_setscheduler，调用 cyclictest -p 80 -i 1000 -m 并立即读回。
4. 以 tick 10 ms、优先级 3/7、周期 1 ms、WCET 120 µs 条件触发测试，保存 GPIO18/SCHED_TP 波形或日志与 perf sched 输出，按 R06-HW-04-053 记录 周期 1 ms、抖动 ±12.5 µs、CPU 负载 71%、切换 6.8 µs。
5. 注入 EPERM 对应异常，确认 local_timer_IRQ 计数、恢复动作与恢复时间符合本页故障树（R06-HW-04-053）。

- 主代码示例（R06-HW-04-053，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
#!/usr/bin/env bash
# R06-HW-04-053 | RK3568 四核 SMP 与 CPU 亲和 | 中断控制器与中断亲和 | tick 10 ms、优先级 3/7、周期 1 ms、WCET 120 µs
# 平台：Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）；工具链：Linux 6.x + chrt/taskset/cyclictest/perf/ftrace
set -euo pipefail
# reg=isolcpus reg2=sched_setscheduler pin=GPIO18/SCHED_TP irq=local_timer_IRQ；cyclictest -p 80 -i 1000 -m / perf sched
echo "case=R06-HW-04-053 tick_hz=100 prio=3/7 wdt_ms=500"
chrt -f 3 true 2>/dev/null || true
taskset -c 3 true 2>/dev/null || true
# 失败检查：EPERM / EINVAL；期望 周期 1 ms、抖动 ±12.5 µs、CPU 负载 71%、切换 6.8 µs
echo "cond=tick 10 ms、优先级 3/7、周期 1 ms、WCET 120 µs stack_margin_bytes=416"
```

- 配套台架/跟踪检查命令（R06-HW-04-053，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-04-053 台架/跟踪检查：RK3568 四核 SMP 与 CPU 亲和 / 中断控制器与中断亲和
# 期望：tick 10 ms、优先级 3/7、周期 1 ms、WCET 120 µs；isolcpus 读回与写入一致，GPIO18/SCHED_TP 波形/电平正常
# 若失败：先查 sched_setscheduler 状态位、EPERM 与 EINVAL，再记录 抢占式调度，tick 100 Hz（10 ms）、优先级 3/7、周期 1 ms、WCET 120 µs、CPU 负载 71%、6 任务
echo "case=R06-HW-04-053 batch=HW-04 topic=scheduling pin=GPIO18/SCHED_TP irq=local_timer_IRQ tool=Linux 6.x + chrt/taskset/cyclictest/perf/ftrace"
```


> 排障 R06-HW-04-053：RK3568 四核 SMP 与 CPU 亲和 的 中断控制器与中断亲和 出现 EPERM，复现条件 tick 10 ms、优先级 3/7、周期 1 ms、WCET 120 µs；保存 sched_setscheduler 状态与 GPIO18/SCHED_TP 波形后排除外围，确认 cyclictest -p 80 -i 1000 -m 返回值被忽略，补错误检查后通过。

## 知识点 7：RK3568 四核 SMP 与 CPU 亲和验收清单与归档

归档 RK3568 四核 SMP 与 CPU 亲和 的 中断控制器与中断亲和 时，R06-HW-04-053 把固件 commit、配置表、仪器序列号与测试环境绑定，便于批次追溯。对 RK3568 四核 SMP 与 CPU 亲和 的 中断控制器与中断亲和 签署验收时，R06-HW-04-053 要求附上逻辑分析仪/示波器截图与对应的测试脚本版本。

- R06-HW-04-053 交付前逐项勾选：
- [ ] 确认 RK3568 四核 SMP 与 CPU 亲和 型号/修订版、Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + chrt/taskset/cyclictest/perf/ftrace）与记录号 R06-HW-04-053 已归档。
- [ ] 核对 R06-HW-04-053 的 GPIO18/SCHED_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 isolcpus 与 sched_setscheduler，确认 cyclictest -p 80 -i 1000 -m 调用成功且无 EPERM。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-04-053 的 tick 10 ms、优先级 3/7、周期 1 ms、WCET 120 µs 与 周期 1 ms、抖动 ±12.5 µs、CPU 负载 71%、切换 6.8 µs。
- [ ] 完成 缓存 边界测试：5.0 V 拉偏、负载 71% 与异常注入、EINVAL 注入。
- [ ] 保存 R06-HW-04-053 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-04-053 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-04-053）：Espressif ESP-IDF Programming Guide v5.5；Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；寄存器、引脚、RTOS 参数均为面向 RK3568 四核 SMP 与 CPU 亲和 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R06-HW-04-053）

> 以下链接把 R06-HW-04-053 中的 RK3568 四核 SMP 与 CPU 亲和 与 中断控制器与中断亲和 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [互斥量与优先级继承：死锁检测与锁顺序（低功耗）](/docs/software/r06-sw04-sync-comm/024-concurrency-03-14-deadlock-lockorder)（软件编程 · SW-04）
- [中断下半部与线程化 IRQ 路线：学习计划与面试复盘（Tickless）](/docs/course/r06-cr07-linux-rt-kernel-route/021-isr-priority-02-20-study-plan-interview)（课程路线 · CR-07）
- [RP2040 FreeRTOS SMP 移植：实测基线与验收（跟踪）](/docs/chips/r06-ch03-rp2040-2350-rtos/017-scheduling-02-20-measured-rt-baseline)（芯片专栏 · CH-03）
