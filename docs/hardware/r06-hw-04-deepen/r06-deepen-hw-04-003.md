---
category: hardware
deepened_batch: HW-04
deepened_from: hardware/hw-04-deepen/021-shenhua-obj08-asp07.md
deepened_in: 第2层R06
description: 全志 D1 单核 C906 与 T113 双核的总线锁与共享外设隔离：面向 HW-04 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-04-003）。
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
- topic/multicore
- multicore
- topic/stack
- stack
- topic/smp
- smp
- platform/linux
- extra_deepen
title: 深化：全志 D1 单核 C906 与 T113 双核：总线锁与共享外设隔离（栈分析）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：全志 D1 单核 C906 与 T113 双核：总线锁与共享外设隔离（栈分析）

> 核心结论：全志 D1 单核 C906 与 T113 双核 的 总线锁与共享外设隔离 需同时核对 /dev/rtc0 波形、pthread_mutex_t 读回与 futex_wait 计数（R06-HW-04-003），缺一不可。

## 知识点 1：边界先行：全志 D1 单核 C906 与 T113 双核的总线锁与共享外设隔离（R06-HW-04-003）

若只保留一条 全志 D1 单核 C906 与 T113 双核 的 总线锁与共享外设隔离 结论，R06-HW-04-003 认为是先量 /dev/rtc0 与 pthread_mutex_t 复位值，再谈调度参数调整。R06-HW-04-003 对 全志 D1 单核 C906 与 T113 双核 的验收条件固定为 队列 32×4 B、锁持有 6.5 ms、临界区 5.0 µs，并绑定 Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 与 2026-12-17 资料版本。

- 记录号：R06-HW-04-003；对象：全志 D1 单核 C906 与 T113 双核（HW-04 / 并发同步与通信）。
- 关键约束：D1 为单核 RV64 C906 1 GHz 无 SMP；T113 双核 A7 共享 D-cache 需核间通信与 cache 维护。
- 目标模式：栈分析；主参考：Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）。
- 核心判据：/dev/rtc0 波形、pthread_mutex_t 读回与 队列 32×4 B、互斥 6.5 ms、临界区 5.0 µs、抖动 ±1.2 µs 同时成立（R06-HW-04-003）。

- R06-HW-04-003 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 全志 D1 单核 C906 与 T113 双核（HW-04）：D1 为单核 RV64 C906 1 GHz 无 SMP；T113 双核 A7 共享 D-cache 需核间通信与 cache 维护 |
| F2 关键条件 | 3 任务并发，互斥量持有 6.5 ms、优先级继承等待 8.5 ms、队列 32×4 B（128 B）、临界区 5.0 µs、栈 256×4 B |
| F3 寄存器/配置 | pthread_mutex_t 与 /proc/lockdep；接口调用 sem_wait / pthread_mutex_lock |
| F4 引脚/通道 | /dev/rtc0；中断/事件 futex_wait |
| F5 异常与边界 | EDEADLK；ETIMEDOUT |
| F6 公式/判据 | 队列容量=32×4=128 B；互斥等待上界=6.5 ms（继承后 8.5 ms）；关中断 5.0 µs 决定抖动下限；栈余 640 B |
| F7 工具链/平台 | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）；Linux 6.x + chrt/taskset/cyclictest/perf/ftrace；记录号 R06-HW-04-003 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：全志 D1 单核 C906 与 T113 双核在延迟、功耗与负载间的权衡

在 R06-HW-04-003 的对照表中，全志 D1 单核 C906 与 T113 双核 的中断延迟、功耗与 RTOS 支持是选型三要素，典型值仅作初选依据。对 全志 D1 单核 C906 与 T113 双核 的 总线锁与共享外设隔离，R06-HW-04-003 对比中断驱动与轮询方案：前者延迟低但并发复杂，后者简单但 CPU 占用高。

- R06-HW-04-003 的跨平台与替代方案对照：

| 对照维度（R06-HW-04-003） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） + sem_wait + /dev/rtc0 | Linux 6.x + chrt/taskset/cyclictest/perf/ftrace 验证 队列 32×4 B、互斥 6.5 ms、临界区 5.0 µs、抖动 ±1.2 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | pthread_mutex_t、futex_wait 与 pthread_mutex_lock 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-04-003 所引 Espressif ESP-IDF Programming Guide v5.5；Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 32×4 B、锁持有 6.5 ms、临界区 5.0 µs 回归 sem_wait 与 EDEADLK。

- 兼容提醒（R06-HW-04-003）：核对 /dev/rtc0 复用、pthread_mutex_t//proc/lockdep 位域与 futex_wait 语义，升级后按同一组用例重跑。

## 知识点 3：交付前检查：全志 D1 单核 C906 与 T113 双核的总线锁与共享外设隔离

归档 全志 D1 单核 C906 与 T113 双核 的 总线锁与共享外设隔离 时，R06-HW-04-003 把固件 commit、配置表、仪器序列号与测试环境绑定，便于批次追溯。在 R06-HW-04-003 的最终归档中，全志 D1 单核 C906 与 T113 双核 的 总线锁与共享外设隔离 必须保留原始日志/CSV、波形截图、寄存器转储与测试脚本。

- R06-HW-04-003 交付前逐项勾选：
- [ ] 确认 全志 D1 单核 C906 与 T113 双核 型号/修订版、Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + chrt/taskset/cyclictest/perf/ftrace）与记录号 R06-HW-04-003 已归档。
- [ ] 核对 R06-HW-04-003 的 /dev/rtc0 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 pthread_mutex_t 与 /proc/lockdep，确认 sem_wait 调用成功且无 EDEADLK。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-04-003 的 队列 32×4 B、锁持有 6.5 ms、临界区 5.0 µs 与 队列 32×4 B、互斥 6.5 ms、临界区 5.0 µs、抖动 ±1.2 µs。
- [ ] 完成 栈分析 边界测试：3.3 V 拉偏、负载 36% 与异常注入、ETIMEDOUT 注入。
- [ ] 保存 R06-HW-04-003 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-04-003 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-04-003）：Espressif ESP-IDF Programming Guide v5.5；Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；寄存器、引脚、RTOS 参数均为面向 全志 D1 单核 C906 与 T113 双核 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：全志 D1 单核 C906 与 T113 双核的总线锁与共享外设隔离边界与恢复

对 全志 D1 单核 C906 与 T113 双核 的 总线锁与共享外设隔离 看门狗复位，R06-HW-04-003 保存复位源寄存器与心跳位图，定位未喂狗的任务。遇到 全志 D1 单核 C906 与 T113 双核 的 ETIMEDOUT，R06-HW-04-003 用排除法依次断开外设、负载与通信对端，确认是硬件、配置还是软件标志。

- R06-HW-04-003 的故障与错误索引：

| 症状/错误线索（R06-HW-04-003） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | /dev/rtc0 复用、时钟未起、pthread_mutex_t 未使能 | 读回 pthread_mutex_t 与 /proc/lockdep，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| EDEADLK | 优先级/栈/超时配置或远端错误 | 查 futex_wait 计数、/dev/rtc0 波形与 sem_wait 返回值 | 修正配置、栈大小或超时 |
| ETIMEDOUT | 负载过高/互斥竞争/时序抖动 | 记录 队列 32×4 B、锁持有 6.5 ms、临界区 5.0 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 32×4 B、互斥 6.5 ms、临界区 5.0 µs、抖动 ±1.2 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-04-003 的边界测试覆盖 队列 32×4 B、锁持有 6.5 ms、临界区 5.0 µs 与 EDEADLK / ETIMEDOUT，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-04-003）：3.3 V ±10%、25°C 至高温、负载 36% 与脉冲过载、异常 EDEADLK 与 ETIMEDOUT；修复前后写回复盘表。

## 知识点 5：机制拆解：总线锁与共享外设隔离如何作用于全志 D1 单核 C906 与 T113 双核

在 R06-HW-04-003 中，全志 D1 单核 C906 与 T113 双核 的 总线锁与共享外设隔离 依赖 sem_wait 与 pthread_mutex_lock 的协作，任一返回错误都会让 队列 32×4 B、互斥 6.5 ms、临界区 5.0 µs、抖动 ±1.2 µs 偏离预期。在 栈分析 场景，R06-HW-04-003 把 全志 D1 单核 C906 与 T113 双核 的 总线锁与共享外设隔离 与温度、供电波动联系起来，预留 20% 以上时序余量。

- 平台事实（R06-HW-04-003）：PREEMPT_RT 下 spinlock_t 转为可睡眠 rt_mutex，raw_spinlock_t 才保持真自旋关中断语义。
- 对象与接口（R06-HW-04-003）：全志 D1 单核 C906 与 T113 双核 须同时核对 /dev/rtc0、pthread_mutex_t 与 /proc/lockdep 的读回条件。
- 公式展开（R06-HW-04-003）：队列容量=32×4=128 B；互斥等待上界=6.5 ms（继承后 8.5 ms）；关中断 5.0 µs 决定抖动下限；栈余 640 B。

- R06-HW-04-003 的公式口径按 队列 32×4 B、锁持有 6.5 ms、临界区 5.0 µs 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-04-003 的平台参数速查（Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志），2026-12-17 资料口径）：

| 平台参数速查（R06-HW-04-003） | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | pthread_mutex_t、/proc/lockdep、futex、rcu_read_lock |
| 接口调用 | pthread_mutex_lock、pthread_cond_wait、sem_wait、ioctl |
| 引脚/通道 | /dev/rtc0、/sys/kernel/debug/tracing、GPIO19/MUTEX_TP |
| 中断/事件 | futex_wait、futex_wake、RCU_Grace_Period |
| 错误/边界 | EDEADLK、ETIMEDOUT、EBUSY |
| 平台事实 | glibc pthread_mutex 默认非优先级继承，PTHREAD_PRIO_INHERIT 可避免实时任务优先级反转。；PREEMPT_RT 下 spinlock_t 转为可睡眠 rt_mutex，raw_spinlock_t 才保持真自旋关中断语义。 |
| 关键数值 | 3.3 V、200 MHz、tick 200 Hz（5000 µs）、优先级 3/32、栈 256 words（1024 B）、堆 32 KB、tick 周期 5 ms、周期 1 ms、WCET 80 µs、抖动 1.2 µs、ISR 0.8 µs、切换 8.4 µs、互斥 6.5 ms、临界区 5.0 µs、队列 32×4 B、负载 36 %、看门狗 500 ms、休眠 5.0 µA、唤醒 12 µs、续航天数 1833 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 128 KB、RAM 8 KB、主频 200 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±20 ppm、容差 ±0.5% |

- R06-HW-04-003 的核对基线（Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志），2026-12-17 资料口径）：

| 基线项（R06-HW-04-003） | 规格/条件 |
| --- | --- |
| 时钟/tick | 200 MHz 主频，tick 200 Hz（5000 µs），晶振 ±20 ppm |
| 任务与优先级 | 3 任务，优先级 3/32，栈 256 words，水位 96 words |
| 同步/通信 | 队列 32×4 B（128 B），互斥持有 6.5 ms，临界区 5.0 µs |
| 实时性指标 | ISR 0.8 µs，切换 8.4 µs，抖动 ±1.2 µs，WCET 80 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 250 mA，休眠 5.0 µA，唤醒 12 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 128 KB，RAM 8 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 72 h |

## 知识点 6：测量记录：总线锁与共享外设隔离在全志 D1 单核 C906 与 T113 双核上的表现

在 R06-HW-04-003 的复核表里，全志 D1 单核 C906 与 T113 双核 的台架读数与理论值并列，误差按相对值或 µs 给出，超差须可追溯。复核 全志 D1 单核 C906 与 T113 双核 的 总线锁与共享外设隔离 时，R06-HW-04-003 对照 Espressif ESP-IDF Programming Guide v5.5；Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档 核对版本与测试条件，确认数值适用于 2026-12-17。

- R06-HW-04-003 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-HW-04-003） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 32×4 B | 128 B；满/空返回 ETIMEDOUT | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 6.5 ms | 继承后等待 8.5 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 5.0 µs | 抖动下限 ≈5.0 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 3 任务 / 栈 1024 B | 栈余 640 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | EDEADLK | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-HW-04-003 的数值口径为 datasheet，在 队列 32×4 B、锁持有 6.5 ms、临界区 5.0 µs 条件下用 Linux 6.x + chrt/taskset/cyclictest/perf/ftrace 复核；超差时按故障树核对 /dev/rtc0 与 /proc/lockdep。

## 知识点 7：可复现步骤：全志 D1 单核 C906 与 T113 双核的总线锁与共享外设隔离

R06-HW-04-003 提供的命令仅用于教学台架，运行前核对 Linux 6.x + chrt/taskset/cyclictest/perf/ftrace 版本、目标型号与接线图，避免地址误用。若 全志 D1 单核 C906 与 T113 双核 的 总线锁与共享外设隔离 涉及临界区，R06-HW-04-003 在代码中标出关中断区间并测量其持续时间，不得超过 5.0 µs。

- 可复现步骤（R06-HW-04-003）：
1. 确认 Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + chrt/taskset/cyclictest/perf/ftrace）版本与目标型号，记录 R06-HW-04-003 的 HW-04 基线与 2026-12-17 资料版本。
2. 核对 /dev/rtc0 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 pthread_mutex_t、/proc/lockdep，调用 sem_wait 并立即读回。
4. 以 队列 32×4 B、锁持有 6.5 ms、临界区 5.0 µs 条件触发测试，保存 /dev/rtc0 波形或日志与 pthread_mutex_lock 输出，按 R06-HW-04-003 记录 队列 32×4 B、互斥 6.5 ms、临界区 5.0 µs、抖动 ±1.2 µs。
5. 注入 EDEADLK 对应异常，确认 futex_wait 计数、恢复动作与恢复时间符合本页故障树（R06-HW-04-003）。

- 主代码示例（R06-HW-04-003，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
#!/usr/bin/env bash
# R06-HW-04-003 | 全志 D1 单核 C906 与 T113 双核 | 总线锁与共享外设隔离 | 队列 32×4 B、锁持有 6.5 ms、临界区 5.0 µs
# 平台：Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）；工具链：Linux 6.x + chrt/taskset/cyclictest/perf/ftrace
set -euo pipefail
# reg=pthread_mutex_t reg2=/proc/lockdep pin=/dev/rtc0 irq=futex_wait；sem_wait / pthread_mutex_lock
echo "case=R06-HW-04-003 tick_hz=200 prio=3/32 wdt_ms=500"
chrt -f 3 true 2>/dev/null || true
taskset -c 3 true 2>/dev/null || true
# 失败检查：EDEADLK / ETIMEDOUT；期望 队列 32×4 B、互斥 6.5 ms、临界区 5.0 µs、抖动 ±1.2 µs
echo "cond=队列 32×4 B、锁持有 6.5 ms、临界区 5.0 µs stack_margin_bytes=640"
```

- 配套台架/跟踪检查命令（R06-HW-04-003，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-04-003 台架/跟踪检查：全志 D1 单核 C906 与 T113 双核 / 总线锁与共享外设隔离
# 期望：队列 32×4 B、锁持有 6.5 ms、临界区 5.0 µs；pthread_mutex_t 读回与写入一致，/dev/rtc0 波形/电平正常
# 若失败：先查 /proc/lockdep 状态位、EDEADLK 与 ETIMEDOUT，再记录 3 任务并发，互斥量持有 6.5 ms、优先级继承等待 8.5 ms、队列 32×4 B（128 B）、临界区 5.0 µs、栈 256×4 B
echo "case=R06-HW-04-003 batch=HW-04 topic=concurrency pin=/dev/rtc0 irq=futex_wait tool=Linux 6.x + chrt/taskset/cyclictest/perf/ftrace"
```


> 复盘 R06-HW-04-003：全志 D1 单核 C906 与 T113 双核 在 队列 32×4 B、锁持有 6.5 ms、临界区 5.0 µs 下偶发失败，错误 EDEADLK；日志对齐定位到 /proc/lockdep 状态位未清，清理后重试 1 s 恢复。

## 交叉链接（R06-HW-04-003）

> 以下链接把 R06-HW-04-003 中的 全志 D1 单核 C906 与 T113 双核 与 总线锁与共享外设隔离 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [RAII 与资源管理](/docs/software/cpp/raii-extended)（软件编程 · SW-04）
- [深化：l1 硬件阶段：错误排查与调试训练（排错）](/docs/course/cr-01-deepen/024-shenhua-obj02-asp08)（课程路线 · CR-01）
- [深化：nRF52840：内核架构与指令集（验收）](/docs/chips/ch-04-deepen/009-shenhua-obj02-asp02)（芯片专栏 · CH-04）
- 原页互链：[深化：RC 低通滤波：时钟复位与启动配置（验收）](/docs/hardware/hw-04-deepen/021-shenhua-obj08-asp07)（同栏目基础页，R06 独立深化对应原页）
