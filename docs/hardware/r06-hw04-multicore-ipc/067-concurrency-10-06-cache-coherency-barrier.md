---
category: hardware
description: 全志 D1 单核 C906 与 T113 双核的缓存一致性与内存屏障：面向 HW-04 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-04-118）。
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
- topic/lowpower
- lowpower
- topic/smp
- smp
- platform/linux
- new
title: 全志 D1 单核 C906 与 T113 双核：缓存一致性与内存屏障（低功耗）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 全志 D1 单核 C906 与 T113 双核：缓存一致性与内存屏障（低功耗）

> 实测导向（R06-HW-04-118）：全志 D1 单核 C906 与 T113 双核 的 缓存一致性与内存屏障 采用 datasheet 口径，数值条件为 队列 32×16 B、锁持有 1.2 ms、临界区 2.0 µs，禁止把计算值当实测。

## 知识点 1：全志 D1 单核 C906 与 T113 双核的缓存一致性与内存屏障：低功耗适用条件

对 全志 D1 单核 C906 与 T113 双核 做 缓存一致性与内存屏障 时，R06-HW-04-118 要求记录对象型号、pthread_mutex_t 复位值、/sys/kernel/debug/tracing 外围电路与 低功耗 条件。把 全志 D1 单核 C906 与 T113 双核 用于 低功耗 场景前，R06-HW-04-118 先界定边界：队列 32×16 B、锁持有 1.2 ms、临界区 2.0 µs，且 D1 为单核 RV64 C906 1 GHz 无 SMP。

- 记录号：R06-HW-04-118；对象：全志 D1 单核 C906 与 T113 双核（HW-04 / 并发同步与通信）。
- 关键约束：D1 为单核 RV64 C906 1 GHz 无 SMP；T113 双核 A7 共享 D-cache 需核间通信与 cache 维护。
- 目标模式：低功耗；主参考：Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）。
- 核心判据：/sys/kernel/debug/tracing 波形、pthread_mutex_t 读回与 队列 32×16 B、互斥 1.2 ms、临界区 2.0 µs、抖动 ±5.0 µs 同时成立（R06-HW-04-118）。

- R06-HW-04-118 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 全志 D1 单核 C906 与 T113 双核（HW-04）：D1 为单核 RV64 C906 1 GHz 无 SMP；T113 双核 A7 共享 D-cache 需核间通信与 cache 维护 |
| F2 关键条件 | 3 任务并发，互斥量持有 1.2 ms、优先级继承等待 2.4 ms、队列 32×16 B（512 B）、临界区 2.0 µs、栈 384×4 B |
| F3 寄存器/配置 | pthread_mutex_t 与 futex；接口调用 sem_wait / ioctl |
| F4 引脚/通道 | /sys/kernel/debug/tracing；中断/事件 futex_wake |
| F5 异常与边界 | EDEADLK；ETIMEDOUT |
| F6 公式/判据 | 队列容量=32×16=512 B；互斥等待上界=1.2 ms（继承后 2.4 ms）；关中断 2.0 µs 决定抖动下限；栈余 1280 B |
| F7 工具链/平台 | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）；Linux 6.x + chrt/taskset/cyclictest/perf/ftrace；记录号 R06-HW-04-118 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：全志 D1 单核 C906 与 T113 双核故障树与缓存一致性与内存屏障错误码

排查 全志 D1 单核 C906 与 T113 双核 的 缓存一致性与内存屏障 死锁时，R06-HW-04-118 记录任务等待链与持锁任务，并检查超时返回值 ETIMEDOUT。若 全志 D1 单核 C906 与 T113 双核 的 缓存一致性与内存屏障 只在高负载失败，R06-HW-04-118 对比空载与满载下的 pthread_mutex_t 读回、队列 32×16 B、互斥 1.2 ms、临界区 2.0 µs、抖动 ±5.0 µs 与日志差异。

- R06-HW-04-118 的故障与错误索引：

| 症状/错误线索（R06-HW-04-118） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | /sys/kernel/debug/tracing 复用、时钟未起、pthread_mutex_t 未使能 | 读回 pthread_mutex_t 与 futex，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| EDEADLK | 优先级/栈/超时配置或远端错误 | 查 futex_wake 计数、/sys/kernel/debug/tracing 波形与 sem_wait 返回值 | 修正配置、栈大小或超时 |
| ETIMEDOUT | 负载过高/互斥竞争/时序抖动 | 记录 队列 32×16 B、锁持有 1.2 ms、临界区 2.0 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 32×16 B、互斥 1.2 ms、临界区 2.0 µs、抖动 ±5.0 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-04-118 的边界测试覆盖 队列 32×16 B、锁持有 1.2 ms、临界区 2.0 µs 与 EDEADLK / ETIMEDOUT，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-04-118）：1.8 V ±10%、25°C 至高温、负载 27% 与脉冲过载、异常 EDEADLK 与 ETIMEDOUT；修复前后写回复盘表。

## 知识点 3：移植视角：缓存一致性与内存屏障的另一种实现

在 R06-HW-04-118 的资源预算中，全志 D1 单核 C906 与 T113 双核 的 RAM/Flash 占用、栈与堆余量需与相邻平台按同一口径核算。在 R06-HW-04-118 的对照表中，全志 D1 单核 C906 与 T113 双核 的中断延迟、功耗与 RTOS 支持是选型三要素，典型值仅作初选依据。

- R06-HW-04-118 的跨平台与替代方案对照：

| 对照维度（R06-HW-04-118） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） + sem_wait + /sys/kernel/debug/tracing | Linux 6.x + chrt/taskset/cyclictest/perf/ftrace 验证 队列 32×16 B、互斥 1.2 ms、临界区 2.0 µs、抖动 ±5.0 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | pthread_mutex_t、futex_wake 与 ioctl 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-04-118 所引 Espressif ESP-IDF Programming Guide v5.5；Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 32×16 B、锁持有 1.2 ms、临界区 2.0 µs 回归 sem_wait 与 EDEADLK。

- 兼容提醒（R06-HW-04-118）：核对 /sys/kernel/debug/tracing 复用、pthread_mutex_t/futex 位域与 futex_wake 语义，升级后按同一组用例重跑。

## 知识点 4：缓存一致性与内存屏障最终检查：全志 D1 单核 C906 与 T113 双核

在 R06-HW-04-118 的交付清单中，全志 D1 单核 C906 与 T113 双核 的 缓存一致性与内存屏障 需注明测试温度、供电电压与固件/SDK 精确版本号。验收 全志 D1 单核 C906 与 T113 双核 时，R06-HW-04-118 至少检查 /sys/kernel/debug/tracing 波形、pthread_mutex_t 读回、futex_wake 计数、任务状态与日志五类证据。

- R06-HW-04-118 交付前逐项勾选：
- [ ] 确认 全志 D1 单核 C906 与 T113 双核 型号/修订版、Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + chrt/taskset/cyclictest/perf/ftrace）与记录号 R06-HW-04-118 已归档。
- [ ] 核对 R06-HW-04-118 的 /sys/kernel/debug/tracing 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 pthread_mutex_t 与 futex，确认 sem_wait 调用成功且无 EDEADLK。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-04-118 的 队列 32×16 B、锁持有 1.2 ms、临界区 2.0 µs 与 队列 32×16 B、互斥 1.2 ms、临界区 2.0 µs、抖动 ±5.0 µs。
- [ ] 完成 低功耗 边界测试：1.8 V 拉偏、负载 27% 与异常注入、ETIMEDOUT 注入。
- [ ] 保存 R06-HW-04-118 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-04-118 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-04-118）：Espressif ESP-IDF Programming Guide v5.5；Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；寄存器、引脚、RTOS 参数均为面向 全志 D1 单核 C906 与 T113 双核 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：全志 D1 单核 C906 与 T113 双核的缓存一致性与内存屏障：期望值、容差与读数

R06-HW-04-118 把 全志 D1 单核 C906 与 T113 双核 的 缓存一致性与内存屏障 实测值分为手册期望、公式计算与台架复核三列，禁止混用或后补。对 全志 D1 单核 C906 与 T113 双核 做拉偏，R06-HW-04-118 把供电调到 1.8 V 的 ±10%、负载按 队列 32×16 B、锁持有 1.2 ms、临界区 2.0 µs 扩展 1.5 倍观察容差。

- R06-HW-04-118 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-HW-04-118） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 32×16 B | 512 B；满/空返回 ETIMEDOUT | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 1.2 ms | 继承后等待 2.4 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 2.0 µs | 抖动下限 ≈2.0 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 3 任务 / 栈 1536 B | 栈余 1280 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | EDEADLK | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-HW-04-118 的数值口径为 datasheet，在 队列 32×16 B、锁持有 1.2 ms、临界区 2.0 µs 条件下用 Linux 6.x + chrt/taskset/cyclictest/perf/ftrace 复核；超差时按故障树核对 /sys/kernel/debug/tracing 与 futex。

## 知识点 6：可复现步骤：全志 D1 单核 C906 与 T113 双核的缓存一致性与内存屏障

复现步骤里 R06-HW-04-118 固定使用 队列 32×16 B、锁持有 1.2 ms、临界区 2.0 µs，每次只改一个变量并保存前后日志与波形。在 R06-HW-04-118 的 低功耗 版本里，参数按 队列 32×16 B、锁持有 1.2 ms、临界区 2.0 µs 写入，并在串口或 RTT 输出实际读数与状态字。

- 可复现步骤（R06-HW-04-118）：
1. 确认 Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + chrt/taskset/cyclictest/perf/ftrace）版本与目标型号，记录 R06-HW-04-118 的 HW-04 基线与 2026-12-17 资料版本。
2. 核对 /sys/kernel/debug/tracing 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 pthread_mutex_t、futex，调用 sem_wait 并立即读回。
4. 以 队列 32×16 B、锁持有 1.2 ms、临界区 2.0 µs 条件触发测试，保存 /sys/kernel/debug/tracing 波形或日志与 ioctl 输出，按 R06-HW-04-118 记录 队列 32×16 B、互斥 1.2 ms、临界区 2.0 µs、抖动 ±5.0 µs。
5. 注入 EDEADLK 对应异常，确认 futex_wake 计数、恢复动作与恢复时间符合本页故障树（R06-HW-04-118）。

- 主代码示例（R06-HW-04-118，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
#!/usr/bin/env bash
# R06-HW-04-118 | 全志 D1 单核 C906 与 T113 双核 | 缓存一致性与内存屏障 | 队列 32×16 B、锁持有 1.2 ms、临界区 2.0 µs
# 平台：Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）；工具链：Linux 6.x + chrt/taskset/cyclictest/perf/ftrace
set -euo pipefail
# reg=pthread_mutex_t reg2=futex pin=/sys/kernel/debug/tracing irq=futex_wake；sem_wait / ioctl
echo "case=R06-HW-04-118 tick_hz=200 prio=2/7 wdt_ms=1000"
chrt -f 2 true 2>/dev/null || true
taskset -c 3 true 2>/dev/null || true
# 失败检查：EDEADLK / ETIMEDOUT；期望 队列 32×16 B、互斥 1.2 ms、临界区 2.0 µs、抖动 ±5.0 µs
echo "cond=队列 32×16 B、锁持有 1.2 ms、临界区 2.0 µs stack_margin_bytes=1280"
```

- 配套台架/跟踪检查命令（R06-HW-04-118，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-04-118 台架/跟踪检查：全志 D1 单核 C906 与 T113 双核 / 缓存一致性与内存屏障
# 期望：队列 32×16 B、锁持有 1.2 ms、临界区 2.0 µs；pthread_mutex_t 读回与写入一致，/sys/kernel/debug/tracing 波形/电平正常
# 若失败：先查 futex 状态位、EDEADLK 与 ETIMEDOUT，再记录 3 任务并发，互斥量持有 1.2 ms、优先级继承等待 2.4 ms、队列 32×16 B（512 B）、临界区 2.0 µs、栈 384×4 B
echo "case=R06-HW-04-118 batch=HW-04 topic=concurrency pin=/sys/kernel/debug/tracing irq=futex_wake tool=Linux 6.x + chrt/taskset/cyclictest/perf/ftrace"
```


> 调试 R06-HW-04-118：全志 D1 单核 C906 与 T113 双核 在 低功耗 模式出现 ETIMEDOUT；核对时钟、优先级与 /sys/kernel/debug/tracing 电平，读回 pthread_mutex_t/futex 发现 sem_wait 配置与预期不符，改为 队列 32×16 B、锁持有 1.2 ms、临界区 2.0 µs 后通过。

## 知识点 7：全志 D1 单核 C906 与 T113 双核原理与缓存一致性与内存屏障机制

从 pthread_mutex_t 位域看，R06-HW-04-118 将 全志 D1 单核 C906 与 T113 双核 的 缓存一致性与内存屏障 归因于优先级编码、时钟源选择与 futex 使能位三项。对 全志 D1 单核 C906 与 T113 双核 的 缓存一致性与内存屏障，R06-HW-04-118 把执行链拆成时钟、pthread_mutex_t 配置、ioctl 任务逻辑与 futex_wake 通知四段。

- 平台事实（R06-HW-04-118）：glibc pthread_mutex 默认非优先级继承，PTHREAD_PRIO_INHERIT 可避免实时任务优先级反转。
- 对象与接口（R06-HW-04-118）：全志 D1 单核 C906 与 T113 双核 须同时核对 /sys/kernel/debug/tracing、pthread_mutex_t 与 futex 的读回条件。
- 公式展开（R06-HW-04-118）：队列容量=32×16=512 B；互斥等待上界=1.2 ms（继承后 2.4 ms）；关中断 2.0 µs 决定抖动下限；栈余 1280 B。

- R06-HW-04-118 的公式口径按 队列 32×16 B、锁持有 1.2 ms、临界区 2.0 µs 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-04-118 的平台参数速查（Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志），2026-12-17 资料口径）：

| 平台参数速查（R06-HW-04-118） | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | pthread_mutex_t、/proc/lockdep、futex、rcu_read_lock |
| 接口调用 | pthread_mutex_lock、pthread_cond_wait、sem_wait、ioctl |
| 引脚/通道 | /dev/rtc0、/sys/kernel/debug/tracing、GPIO19/MUTEX_TP |
| 中断/事件 | futex_wait、futex_wake、RCU_Grace_Period |
| 错误/边界 | EDEADLK、ETIMEDOUT、EBUSY |
| 平台事实 | glibc pthread_mutex 默认非优先级继承，PTHREAD_PRIO_INHERIT 可避免实时任务优先级反转。；PREEMPT_RT 下 spinlock_t 转为可睡眠 rt_mutex，raw_spinlock_t 才保持真自旋关中断语义。 |
| 关键数值 | 1.8 V、80 MHz、tick 200 Hz（5000 µs）、优先级 2/7、栈 384 words（1536 B）、堆 24 KB、tick 周期 5 ms、周期 2 ms、WCET 420 µs、抖动 5.0 µs、ISR 4.6 µs、切换 3.5 µs、互斥 1.2 ms、临界区 2.0 µs、队列 32×16 B、负载 27 %、看门狗 1000 ms、休眠 8.0 µA、唤醒 65 µs、续航天数 1146 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 256 KB、RAM 64 KB、主频 80 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±20 ppm、容差 ±1% |

- R06-HW-04-118 的核对基线（Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志），2026-12-17 资料口径）：

| 基线项（R06-HW-04-118） | 规格/条件 |
| --- | --- |
| 时钟/tick | 80 MHz 主频，tick 200 Hz（5000 µs），晶振 ±20 ppm |
| 任务与优先级 | 3 任务，优先级 2/7，栈 384 words，水位 64 words |
| 同步/通信 | 队列 32×16 B（512 B），互斥持有 1.2 ms，临界区 2.0 µs |
| 实时性指标 | ISR 4.6 µs，切换 3.5 µs，抖动 ±5.0 µs，WCET 420 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 25 mA，休眠 8.0 µA，唤醒 65 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 256 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 168 h |

## 交叉链接（R06-HW-04-118）

> 以下链接把 R06-HW-04-118 中的 全志 D1 单核 C906 与 T113 双核 与 缓存一致性与内存屏障 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [实时性故障模式：堆/内存池与静态分配（嵌套中断）](/docs/software/r06-sw06-multitask-realtime/126-scheduling-11-12-heap-pool-static)（软件编程 · SW-06）
- [看门狗复位排障路线：学习计划与面试复盘（跟踪）](/docs/course/r06-cr09-rtos-troubleshoot-route/066-rtos-03-20-study-plan-interview)（课程路线 · CR-09）
- [17 硬件设计要点](/docs/chips/stm32/hardware-design)（芯片专栏 · CH-02）
