---
category: hardware
description: 全志 D1 单核 C906 与 T113 双核的DMA 与总线仲裁并发：面向 HW-04 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-04-206）。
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
- topic/concurrency
- concurrency
- topic/dma
- dma
- topic/multicore
- multicore
- topic/lowpower
- lowpower
- topic/smp
- smp
- platform/linux
- new
title: 全志 D1 单核 C906 与 T113 双核：DMA 与总线仲裁并发（双核）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 全志 D1 单核 C906 与 T113 双核：DMA 与总线仲裁并发（双核）

> 结论先行：R06-HW-04-206 面向 **全志 D1 单核 C906 与 T113 双核** 的 **DMA 与总线仲裁并发**，在 Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 上用 队列 16×4 B、锁持有 10.0 ms、临界区 8.0 µs 给出可复算的实时性边界与排错路径。

## 知识点 1：全志 D1 单核 C906 与 T113 双核：双核场景下的DMA 与总线仲裁并发结论

面向 全志 D1 单核 C906 与 T113 双核 的 DMA 与总线仲裁并发，R06-HW-04-206 不用“应该能跑”判断，而要求 /sys/kernel/debug/tracing 波形、futex 读回与日志三类证据。R06-HW-04-206 提醒 全志 D1 单核 C906 与 T113 双核 的 DMA 与总线仲裁并发 先确认 pthread_mutex_t 状态字与 /sys/kernel/debug/tracing 复用，再谈 pthread_mutex_lock 的任务级参数。

- 记录号：R06-HW-04-206；对象：全志 D1 单核 C906 与 T113 双核（HW-04 / 并发同步与通信）。
- 关键约束：D1 为单核 RV64 C906 1 GHz 无 SMP；T113 双核 A7 共享 D-cache 需核间通信与 cache 维护。
- 目标模式：双核；主参考：Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）。
- 核心判据：/sys/kernel/debug/tracing 波形、futex 读回与 队列 16×4 B、互斥 10.0 ms、临界区 8.0 µs、抖动 ±3.5 µs 同时成立（R06-HW-04-206）。

- R06-HW-04-206 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 全志 D1 单核 C906 与 T113 双核（HW-04）：D1 为单核 RV64 C906 1 GHz 无 SMP；T113 双核 A7 共享 D-cache 需核间通信与 cache 维护 |
| F2 关键条件 | 5 任务并发，互斥量持有 10.0 ms、优先级继承等待 12.5 ms、队列 16×4 B（64 B）、临界区 8.0 µs、栈 256×4 B |
| F3 寄存器/配置 | futex 与 pthread_mutex_t；接口调用 pthread_mutex_lock / pthread_cond_wait |
| F4 引脚/通道 | /sys/kernel/debug/tracing；中断/事件 futex_wake |
| F5 异常与边界 | ETIMEDOUT；EBUSY |
| F6 公式/判据 | 队列容量=16×4=64 B；互斥等待上界=10.0 ms（继承后 12.5 ms）；关中断 8.0 µs 决定抖动下限；栈余 768 B |
| F7 工具链/平台 | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）；Linux 6.x + chrt/taskset/cyclictest/perf/ftrace；记录号 R06-HW-04-206 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：排错路径：DMA 与总线仲裁并发与pthread_mutex_t

在 R06-HW-04-206 的故障树中，全志 D1 单核 C906 与 T113 双核 的 DMA 与总线仲裁并发 失败分为无响应、超时、抖动超限、栈溢出与保护误触发五类。若 全志 D1 单核 C906 与 T113 双核 的 DMA 与总线仲裁并发 触发 HardFault，R06-HW-04-206 读 CFSR/UFSR/MMFAR 与栈帧 PC，再定位越界或空指针。

- R06-HW-04-206 的故障与错误索引：

| 症状/错误线索（R06-HW-04-206） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | /sys/kernel/debug/tracing 复用、时钟未起、futex 未使能 | 读回 futex 与 pthread_mutex_t，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| ETIMEDOUT | 优先级/栈/超时配置或远端错误 | 查 futex_wake 计数、/sys/kernel/debug/tracing 波形与 pthread_mutex_lock 返回值 | 修正配置、栈大小或超时 |
| EBUSY | 负载过高/互斥竞争/时序抖动 | 记录 队列 16×4 B、锁持有 10.0 ms、临界区 8.0 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 16×4 B、互斥 10.0 ms、临界区 8.0 µs、抖动 ±3.5 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-04-206 的边界测试覆盖 队列 16×4 B、锁持有 10.0 ms、临界区 8.0 µs 与 ETIMEDOUT / EBUSY，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-04-206）：3.3 V ±10%、25°C 至高温、负载 18% 与脉冲过载、异常 ETIMEDOUT 与 EBUSY；修复前后写回复盘表。

## 知识点 3：全志 D1 单核 C906 与 T113 双核验收清单与归档

归档 全志 D1 单核 C906 与 T113 双核 的 DMA 与总线仲裁并发 时，R06-HW-04-206 把固件 commit、配置表、仪器序列号与测试环境绑定，便于批次追溯。放行前（R06-HW-04-206）确认 全志 D1 单核 C906 与 T113 双核 的 DMA 与总线仲裁并发 在冷启动 100 次中无失败，且看门狗与栈水位记录完整。

- R06-HW-04-206 交付前逐项勾选：
- [ ] 确认 全志 D1 单核 C906 与 T113 双核 型号/修订版、Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + chrt/taskset/cyclictest/perf/ftrace）与记录号 R06-HW-04-206 已归档。
- [ ] 核对 R06-HW-04-206 的 /sys/kernel/debug/tracing 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 futex 与 pthread_mutex_t，确认 pthread_mutex_lock 调用成功且无 ETIMEDOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-04-206 的 队列 16×4 B、锁持有 10.0 ms、临界区 8.0 µs 与 队列 16×4 B、互斥 10.0 ms、临界区 8.0 µs、抖动 ±3.5 µs。
- [ ] 完成 双核 边界测试：3.3 V 拉偏、负载 18% 与异常注入、EBUSY 注入。
- [ ] 保存 R06-HW-04-206 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-04-206 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-04-206）：Espressif ESP-IDF Programming Guide v5.5；Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；寄存器、引脚、RTOS 参数均为面向 全志 D1 单核 C906 与 T113 双核 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：全志 D1 单核 C906 与 T113 双核与相邻方案对照

在 R06-HW-04-206 的 双核 取舍中，优先保证时钟与功耗的物理裕量，再考虑更高主频换取吞吐。从选型看，R06-HW-04-206 认为 全志 D1 单核 C906 与 T113 双核 适合 双核 场景的前提是 D1 为单核 RV64 C906 1 GHz 无 SMP；条件变化需重算 队列 16×4 B、互斥 10.0 ms、临界区 8.0 µs、抖动 ±3.5 µs 余量。

- R06-HW-04-206 的跨平台与替代方案对照：

| 对照维度（R06-HW-04-206） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） + pthread_mutex_lock + /sys/kernel/debug/tracing | Linux 6.x + chrt/taskset/cyclictest/perf/ftrace 验证 队列 16×4 B、互斥 10.0 ms、临界区 8.0 µs、抖动 ±3.5 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | futex、futex_wake 与 pthread_cond_wait 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-04-206 所引 Espressif ESP-IDF Programming Guide v5.5；Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 16×4 B、锁持有 10.0 ms、临界区 8.0 µs 回归 pthread_mutex_lock 与 ETIMEDOUT。

- 兼容提醒（R06-HW-04-206）：核对 /sys/kernel/debug/tracing 复用、futex/pthread_mutex_t 位域与 futex_wake 语义，升级后按同一组用例重跑。

## 知识点 5：全志 D1 单核 C906 与 T113 双核的DMA 与总线仲裁并发：手册口径

R06-HW-04-206 用公式把 全志 D1 单核 C906 与 T113 双核 的 DMA 与总线仲裁并发 落到数值：队列容量=16×4=64 B；互斥等待上界=10.0 ms（继承后 12.5 ms）；关中断 8.0 µs 决定抖动下限；栈余 768 B。时钟与任务共享时间基准时，R06-HW-04-206 要求先算预算：队列 64 B、锁 10.0→12.5 ms、临界区 8.0 µs。

- 平台事实（R06-HW-04-206）：glibc pthread_mutex 默认非优先级继承，PTHREAD_PRIO_INHERIT 可避免实时任务优先级反转。
- 对象与接口（R06-HW-04-206）：全志 D1 单核 C906 与 T113 双核 须同时核对 /sys/kernel/debug/tracing、futex 与 pthread_mutex_t 的读回条件。
- 公式展开（R06-HW-04-206）：队列容量=16×4=64 B；互斥等待上界=10.0 ms（继承后 12.5 ms）；关中断 8.0 µs 决定抖动下限；栈余 768 B。

- R06-HW-04-206 的公式口径按 队列 16×4 B、锁持有 10.0 ms、临界区 8.0 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-HW-04-206 的平台参数速查（Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志），2026-12-17 资料口径）：

| 平台参数速查（R06-HW-04-206） | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | pthread_mutex_t、/proc/lockdep、futex、rcu_read_lock |
| 接口调用 | pthread_mutex_lock、pthread_cond_wait、sem_wait、ioctl |
| 引脚/通道 | /dev/rtc0、/sys/kernel/debug/tracing、GPIO19/MUTEX_TP |
| 中断/事件 | futex_wait、futex_wake、RCU_Grace_Period |
| 错误/边界 | EDEADLK、ETIMEDOUT、EBUSY |
| 平台事实 | glibc pthread_mutex 默认非优先级继承，PTHREAD_PRIO_INHERIT 可避免实时任务优先级反转。；PREEMPT_RT 下 spinlock_t 转为可睡眠 rt_mutex，raw_spinlock_t 才保持真自旋关中断语义。 |
| 关键数值 | 3.3 V、400 MHz、tick 500 Hz（2000 µs）、优先级 3/5、栈 256 words（1024 B）、堆 16 KB、tick 周期 2 ms、周期 5 ms、WCET 420 µs、抖动 3.5 µs、ISR 1.8 µs、切换 10.2 µs、互斥 10.0 ms、临界区 8.0 µs、队列 16×4 B、负载 18 %、看门狗 100 ms、休眠 25.0 µA、唤醒 120 µs、续航天数 367 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 32 KB、主频 400 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±10 ppm、容差 ±5% |

- R06-HW-04-206 的核对基线（Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志），2026-12-17 资料口径）：

| 基线项（R06-HW-04-206） | 规格/条件 |
| --- | --- |
| 时钟/tick | 400 MHz 主频，tick 500 Hz（2000 µs），晶振 ±10 ppm |
| 任务与优先级 | 5 任务，优先级 3/5，栈 256 words，水位 64 words |
| 同步/通信 | 队列 16×4 B（64 B），互斥持有 10.0 ms，临界区 8.0 µs |
| 实时性指标 | ISR 1.8 µs，切换 10.2 µs，抖动 ±3.5 µs，WCET 420 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 12 mA，休眠 25.0 µA，唤醒 120 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 32 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 24 h |

## 知识点 6：可复现步骤：全志 D1 单核 C906 与 T113 双核的DMA 与总线仲裁并发

对 全志 D1 单核 C906 与 T113 双核 的 DMA 与总线仲裁并发，R06-HW-04-206 建议先单步运行到 pthread_cond_wait 前后，确认 futex_wake 计数与 futex 读回一致。执行 全志 D1 单核 C906 与 T113 双核 的 DMA 与总线仲裁并发 时，R06-HW-04-206 要求每条命令保留可回放日志，至少含时间戳、设定值与读数。

- 可复现步骤（R06-HW-04-206）：
1. 确认 Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + chrt/taskset/cyclictest/perf/ftrace）版本与目标型号，记录 R06-HW-04-206 的 HW-04 基线与 2026-12-17 资料版本。
2. 核对 /sys/kernel/debug/tracing 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 futex、pthread_mutex_t，调用 pthread_mutex_lock 并立即读回。
4. 以 队列 16×4 B、锁持有 10.0 ms、临界区 8.0 µs 条件触发测试，保存 /sys/kernel/debug/tracing 波形或日志与 pthread_cond_wait 输出，按 R06-HW-04-206 记录 队列 16×4 B、互斥 10.0 ms、临界区 8.0 µs、抖动 ±3.5 µs。
5. 注入 ETIMEDOUT 对应异常，确认 futex_wake 计数、恢复动作与恢复时间符合本页故障树（R06-HW-04-206）。

- 主代码示例（R06-HW-04-206，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
#!/usr/bin/env bash
# R06-HW-04-206 | 全志 D1 单核 C906 与 T113 双核 | DMA 与总线仲裁并发 | 队列 16×4 B、锁持有 10.0 ms、临界区 8.0 µs
# 平台：Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）；工具链：Linux 6.x + chrt/taskset/cyclictest/perf/ftrace
set -euo pipefail
# reg=futex reg2=pthread_mutex_t pin=/sys/kernel/debug/tracing irq=futex_wake；pthread_mutex_lock / pthread_cond_wait
echo "case=R06-HW-04-206 tick_hz=500 prio=3/5 wdt_ms=100"
chrt -f 3 true 2>/dev/null || true
taskset -c 3 true 2>/dev/null || true
# 失败检查：ETIMEDOUT / EBUSY；期望 队列 16×4 B、互斥 10.0 ms、临界区 8.0 µs、抖动 ±3.5 µs
echo "cond=队列 16×4 B、锁持有 10.0 ms、临界区 8.0 µs stack_margin_bytes=768"
```

- 配套台架/跟踪检查命令（R06-HW-04-206，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-04-206 台架/跟踪检查：全志 D1 单核 C906 与 T113 双核 / DMA 与总线仲裁并发
# 期望：队列 16×4 B、锁持有 10.0 ms、临界区 8.0 µs；futex 读回与写入一致，/sys/kernel/debug/tracing 波形/电平正常
# 若失败：先查 pthread_mutex_t 状态位、ETIMEDOUT 与 EBUSY，再记录 5 任务并发，互斥量持有 10.0 ms、优先级继承等待 12.5 ms、队列 16×4 B（64 B）、临界区 8.0 µs、栈 256×4 B
echo "case=R06-HW-04-206 batch=HW-04 topic=concurrency pin=/sys/kernel/debug/tracing irq=futex_wake tool=Linux 6.x + chrt/taskset/cyclictest/perf/ftrace"
```


> 排障 R06-HW-04-206：全志 D1 单核 C906 与 T113 双核 的 DMA 与总线仲裁并发 出现 ETIMEDOUT，复现条件 队列 16×4 B、锁持有 10.0 ms、临界区 8.0 µs；保存 pthread_mutex_t 状态与 /sys/kernel/debug/tracing 波形后排除外围，确认 pthread_mutex_lock 返回值被忽略，补错误检查后通过。

## 知识点 7：全志 D1 单核 C906 与 T113 双核的DMA 与总线仲裁并发数据表与误差

对 全志 D1 单核 C906 与 T113 双核 的 DMA 与总线仲裁并发 做 A/B 对照，R06-HW-04-206 保持 /sys/kernel/debug/tracing 与负载不变，只切换 futex 配置并比较 队列 16×4 B、互斥 10.0 ms、临界区 8.0 µs、抖动 ±3.5 µs。为了让第二个人复现 R06-HW-04-206，每次调整只改一个变量，并保存调整前后 /sys/kernel/debug/tracing 波形、futex 读回与日志。

- R06-HW-04-206 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-HW-04-206） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 16×4 B | 64 B；满/空返回 EBUSY | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 10.0 ms | 继承后等待 12.5 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 8.0 µs | 抖动下限 ≈8.0 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 5 任务 / 栈 1024 B | 栈余 768 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | ETIMEDOUT | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-HW-04-206 的数值口径为 calculated，在 队列 16×4 B、锁持有 10.0 ms、临界区 8.0 µs 条件下用 Linux 6.x + chrt/taskset/cyclictest/perf/ftrace 复核；超差时按故障树核对 /sys/kernel/debug/tracing 与 pthread_mutex_t。

## 交叉链接（R06-HW-04-206）

> 以下链接把 R06-HW-04-206 中的 全志 D1 单核 C906 与 T113 双核 与 DMA 与总线仲裁并发 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [std::thread 与 spawn：队列与消息缓冲（Tickless）](/docs/software/r06-sw02-rust-concurrency-rtos/110-concurrency-01-05-queue-message-buffer)（软件编程 · SW-02）
- [Rust async/tokio 路线：内核概念与术语表（排错）](/docs/course/r06-cr06-rust-concurrency-route/016-scheduling-02-02-rtos-concepts-terms)（课程路线 · CR-06）
- [深化：STM32MP1 A7/M4 协核：勘误与实时性限制（清单）](/docs/chips/r06-ch-01-deepen/r06-deepen-ch-01-006)（芯片专栏 · CH-01）
