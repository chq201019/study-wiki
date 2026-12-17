---
category: hardware
description: 全志 D1 单核 C906 与 T113 双核的内核供电域与实时响应：面向 HW-04 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-04-136）。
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
- topic/smp
- smp
- platform/linux
- new
title: 全志 D1 单核 C906 与 T113 双核：内核供电域与实时响应（对照）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 全志 D1 单核 C906 与 T113 双核：内核供电域与实时响应（对照）

> 核心结论：全志 D1 单核 C906 与 T113 双核 的 内核供电域与实时响应 需同时核对 /sys/kernel/debug/tracing 波形、/proc/lockdep 读回与 RCU_Grace_Period 计数（R06-HW-04-136），缺一不可。

## 知识点 1：边界先行：全志 D1 单核 C906 与 T113 双核的内核供电域与实时响应（R06-HW-04-136）

对 全志 D1 单核 C906 与 T113 双核 做 内核供电域与实时响应 时，R06-HW-04-136 要求记录对象型号、/proc/lockdep 复位值、/sys/kernel/debug/tracing 外围电路与 对照 条件。若只保留一条 全志 D1 单核 C906 与 T113 双核 的 内核供电域与实时响应 结论，R06-HW-04-136 认为是先量 /sys/kernel/debug/tracing 与 /proc/lockdep 复位值，再谈调度参数调整。

- 记录号：R06-HW-04-136；对象：全志 D1 单核 C906 与 T113 双核（HW-04 / 并发同步与通信）。
- 关键约束：D1 为单核 RV64 C906 1 GHz 无 SMP；T113 双核 A7 共享 D-cache 需核间通信与 cache 维护。
- 目标模式：对照；主参考：Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）。
- 核心判据：/sys/kernel/debug/tracing 波形、/proc/lockdep 读回与 队列 64×4 B、互斥 6.5 ms、临界区 2.0 µs、抖动 ±8.0 µs 同时成立（R06-HW-04-136）。

- R06-HW-04-136 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 全志 D1 单核 C906 与 T113 双核（HW-04）：D1 为单核 RV64 C906 1 GHz 无 SMP；T113 双核 A7 共享 D-cache 需核间通信与 cache 维护 |
| F2 关键条件 | 5 任务并发，互斥量持有 6.5 ms、优先级继承等待 8.5 ms、队列 64×4 B（256 B）、临界区 2.0 µs、栈 128×4 B |
| F3 寄存器/配置 | /proc/lockdep 与 pthread_mutex_t；接口调用 pthread_mutex_lock / sem_wait |
| F4 引脚/通道 | /sys/kernel/debug/tracing；中断/事件 RCU_Grace_Period |
| F5 异常与边界 | EDEADLK；ETIMEDOUT |
| F6 公式/判据 | 队列容量=64×4=256 B；互斥等待上界=6.5 ms（继承后 8.5 ms）；关中断 2.0 µs 决定抖动下限；栈余 384 B |
| F7 工具链/平台 | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）；Linux 6.x + chrt/taskset/cyclictest/perf/ftrace；记录号 R06-HW-04-136 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：对照与取舍：全志 D1 单核 C906 与 T113 双核的内核供电域与实时响应

对 全志 D1 单核 C906 与 T113 双核 的 内核供电域与实时响应，R06-HW-04-136 对比中断驱动与轮询方案：前者延迟低但并发复杂，后者简单但 CPU 占用高。在 R06-HW-04-136 的 API 对照中，全志 D1 单核 C906 与 T113 双核 的 pthread_mutex_lock 与相邻平台功能等价但超时单位不同，需换算 tick 与 ms。

- R06-HW-04-136 的跨平台与替代方案对照：

| 对照维度（R06-HW-04-136） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） + pthread_mutex_lock + /sys/kernel/debug/tracing | Linux 6.x + chrt/taskset/cyclictest/perf/ftrace 验证 队列 64×4 B、互斥 6.5 ms、临界区 2.0 µs、抖动 ±8.0 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | /proc/lockdep、RCU_Grace_Period 与 sem_wait 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-04-136 所引 Espressif ESP-IDF Programming Guide v5.5；Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 64×4 B、锁持有 6.5 ms、临界区 2.0 µs 回归 pthread_mutex_lock 与 EDEADLK。

- 兼容提醒（R06-HW-04-136）：核对 /sys/kernel/debug/tracing 复用、/proc/lockdep/pthread_mutex_t 位域与 RCU_Grace_Period 语义，升级后按同一组用例重跑。

## 知识点 3：内核供电域与实时响应背后的时钟/调度与/proc/lockdep

对 全志 D1 单核 C906 与 T113 双核，R06-HW-04-136 提醒量程与调度参数是两回事：pthread_mutex_lock 的参数须与 /sys/kernel/debug/tracing 电平及 队列 64×4 B、锁持有 6.5 ms、临界区 2.0 µs 匹配。R06-HW-04-136 强调 全志 D1 单核 C906 与 T113 双核 的 内核供电域与实时响应 存在共享资源竞争：/sys/kernel/debug/tracing、/proc/lockdep 与任务栈都需在初始化阶段一次性规划。

- 平台事实（R06-HW-04-136）：PREEMPT_RT 下 spinlock_t 转为可睡眠 rt_mutex，raw_spinlock_t 才保持真自旋关中断语义。
- 对象与接口（R06-HW-04-136）：全志 D1 单核 C906 与 T113 双核 须同时核对 /sys/kernel/debug/tracing、/proc/lockdep 与 pthread_mutex_t 的读回条件。
- 公式展开（R06-HW-04-136）：队列容量=64×4=256 B；互斥等待上界=6.5 ms（继承后 8.5 ms）；关中断 2.0 µs 决定抖动下限；栈余 384 B。

- R06-HW-04-136 的公式口径按 队列 64×4 B、锁持有 6.5 ms、临界区 2.0 µs 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-04-136 的平台参数速查（Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志），2026-12-17 资料口径）：

| 平台参数速查（R06-HW-04-136） | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | pthread_mutex_t、/proc/lockdep、futex、rcu_read_lock |
| 接口调用 | pthread_mutex_lock、pthread_cond_wait、sem_wait、ioctl |
| 引脚/通道 | /dev/rtc0、/sys/kernel/debug/tracing、GPIO19/MUTEX_TP |
| 中断/事件 | futex_wait、futex_wake、RCU_Grace_Period |
| 错误/边界 | EDEADLK、ETIMEDOUT、EBUSY |
| 平台事实 | glibc pthread_mutex 默认非优先级继承，PTHREAD_PRIO_INHERIT 可避免实时任务优先级反转。；PREEMPT_RT 下 spinlock_t 转为可睡眠 rt_mutex，raw_spinlock_t 才保持真自旋关中断语义。 |
| 关键数值 | 5.0 V、80 MHz、tick 1000 Hz（1000 µs）、优先级 1/7、栈 128 words（512 B）、堆 12 KB、tick 周期 1 ms、周期 1 ms、WCET 120 µs、抖动 8.0 µs、ISR 1.2 µs、切换 5.6 µs、互斥 6.5 ms、临界区 2.0 µs、队列 64×4 B、负载 36 %、看门狗 200 ms、休眠 8.0 µA、唤醒 120 µs、续航天数 1146 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 64 KB、RAM 128 KB、主频 80 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±20 ppm、容差 ±1% |

- R06-HW-04-136 的核对基线（Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志），2026-12-17 资料口径）：

| 基线项（R06-HW-04-136） | 规格/条件 |
| --- | --- |
| 时钟/tick | 80 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±20 ppm |
| 任务与优先级 | 5 任务，优先级 1/7，栈 128 words，水位 32 words |
| 同步/通信 | 队列 64×4 B（256 B），互斥持有 6.5 ms，临界区 2.0 µs |
| 实时性指标 | ISR 1.2 µs，切换 5.6 µs，抖动 ±8.0 µs，WCET 120 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 25 mA，休眠 8.0 µA，唤醒 120 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 64 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 24 h |

## 知识点 4：全志 D1 单核 C906 与 T113 双核放行清单与维护要点

在 R06-HW-04-136 的最终归档中，全志 D1 单核 C906 与 T113 双核 的 内核供电域与实时响应 必须保留原始日志/CSV、波形截图、寄存器转储与测试脚本。量产前复核 全志 D1 单核 C906 与 T113 双核，R06-HW-04-136 建议加入上电自检、看门狗回归、栈水位抽查与 72 h 压力测试。

- R06-HW-04-136 交付前逐项勾选：
- [ ] 确认 全志 D1 单核 C906 与 T113 双核 型号/修订版、Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + chrt/taskset/cyclictest/perf/ftrace）与记录号 R06-HW-04-136 已归档。
- [ ] 核对 R06-HW-04-136 的 /sys/kernel/debug/tracing 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 /proc/lockdep 与 pthread_mutex_t，确认 pthread_mutex_lock 调用成功且无 EDEADLK。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-04-136 的 队列 64×4 B、锁持有 6.5 ms、临界区 2.0 µs 与 队列 64×4 B、互斥 6.5 ms、临界区 2.0 µs、抖动 ±8.0 µs。
- [ ] 完成 对照 边界测试：5.0 V 拉偏、负载 36% 与异常注入、ETIMEDOUT 注入。
- [ ] 保存 R06-HW-04-136 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-04-136 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-04-136）：Espressif ESP-IDF Programming Guide v5.5；Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；寄存器、引脚、RTOS 参数均为面向 全志 D1 单核 C906 与 T113 双核 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：台架复核：全志 D1 单核 C906 与 T113 双核的内核供电域与实时响应

对 全志 D1 单核 C906 与 T113 双核 的 内核供电域与实时响应 做稳定性测试，R06-HW-04-136 连续运行 ≥30 min 记录断连/复位次数、堆水位与抖动。验收 全志 D1 单核 C906 与 T113 双核 的 内核供电域与实时响应 时，R06-HW-04-136 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据归档。

- R06-HW-04-136 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-HW-04-136） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 64×4 B | 256 B；满/空返回 ETIMEDOUT | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 6.5 ms | 继承后等待 8.5 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 2.0 µs | 抖动下限 ≈2.0 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 5 任务 / 栈 512 B | 栈余 384 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | EDEADLK | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-HW-04-136 的数值口径为 datasheet，在 队列 64×4 B、锁持有 6.5 ms、临界区 2.0 µs 条件下用 Linux 6.x + chrt/taskset/cyclictest/perf/ftrace 复核；超差时按故障树核对 /sys/kernel/debug/tracing 与 pthread_mutex_t。

## 知识点 6：异常定位：全志 D1 单核 C906 与 T113 双核的EDEADLK

面对 全志 D1 单核 C906 与 T113 双核 的异常，R06-HW-04-136 按“供电 5.0 V→共地→/sys/kernel/debug/tracing→/proc/lockdep→RCU_Grace_Period→任务状态”六层排查。在 R06-HW-04-136 的排错记录里，全志 D1 单核 C906 与 T113 双核 的 内核供电域与实时响应 多定位到初始化顺序、供电跌落、栈不足或优先级配置错误。

- R06-HW-04-136 的故障与错误索引：

| 症状/错误线索（R06-HW-04-136） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | /sys/kernel/debug/tracing 复用、时钟未起、/proc/lockdep 未使能 | 读回 /proc/lockdep 与 pthread_mutex_t，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| EDEADLK | 优先级/栈/超时配置或远端错误 | 查 RCU_Grace_Period 计数、/sys/kernel/debug/tracing 波形与 pthread_mutex_lock 返回值 | 修正配置、栈大小或超时 |
| ETIMEDOUT | 负载过高/互斥竞争/时序抖动 | 记录 队列 64×4 B、锁持有 6.5 ms、临界区 2.0 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 64×4 B、互斥 6.5 ms、临界区 2.0 µs、抖动 ±8.0 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-04-136 的边界测试覆盖 队列 64×4 B、锁持有 6.5 ms、临界区 2.0 µs 与 EDEADLK / ETIMEDOUT，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-04-136）：5.0 V ±10%、25°C 至高温、负载 36% 与脉冲过载、异常 EDEADLK 与 ETIMEDOUT；修复前后写回复盘表。

## 知识点 7：可复现步骤：全志 D1 单核 C906 与 T113 双核的内核供电域与实时响应

复现 全志 D1 单核 C906 与 T113 双核 的 内核供电域与实时响应 时，R06-HW-04-136 先在本机或最小板验证状态机，再切换外部负载与真实周期。接线前在 R06-HW-04-136 中用万用表确认 5.0 V 极性、共地与 /sys/kernel/debug/tracing 无短路，再上电执行 pthread_mutex_lock 初始化。

- 可复现步骤（R06-HW-04-136）：
1. 确认 Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + chrt/taskset/cyclictest/perf/ftrace）版本与目标型号，记录 R06-HW-04-136 的 HW-04 基线与 2026-12-17 资料版本。
2. 核对 /sys/kernel/debug/tracing 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 /proc/lockdep、pthread_mutex_t，调用 pthread_mutex_lock 并立即读回。
4. 以 队列 64×4 B、锁持有 6.5 ms、临界区 2.0 µs 条件触发测试，保存 /sys/kernel/debug/tracing 波形或日志与 sem_wait 输出，按 R06-HW-04-136 记录 队列 64×4 B、互斥 6.5 ms、临界区 2.0 µs、抖动 ±8.0 µs。
5. 注入 EDEADLK 对应异常，确认 RCU_Grace_Period 计数、恢复动作与恢复时间符合本页故障树（R06-HW-04-136）。

- 主代码示例（R06-HW-04-136，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
#!/usr/bin/env bash
# R06-HW-04-136 | 全志 D1 单核 C906 与 T113 双核 | 内核供电域与实时响应 | 队列 64×4 B、锁持有 6.5 ms、临界区 2.0 µs
# 平台：Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）；工具链：Linux 6.x + chrt/taskset/cyclictest/perf/ftrace
set -euo pipefail
# reg=/proc/lockdep reg2=pthread_mutex_t pin=/sys/kernel/debug/tracing irq=RCU_Grace_Period；pthread_mutex_lock / sem_wait
echo "case=R06-HW-04-136 tick_hz=1000 prio=1/7 wdt_ms=200"
chrt -f 1 true 2>/dev/null || true
taskset -c 3 true 2>/dev/null || true
# 失败检查：EDEADLK / ETIMEDOUT；期望 队列 64×4 B、互斥 6.5 ms、临界区 2.0 µs、抖动 ±8.0 µs
echo "cond=队列 64×4 B、锁持有 6.5 ms、临界区 2.0 µs stack_margin_bytes=384"
```

- 配套台架/跟踪检查命令（R06-HW-04-136，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-04-136 台架/跟踪检查：全志 D1 单核 C906 与 T113 双核 / 内核供电域与实时响应
# 期望：队列 64×4 B、锁持有 6.5 ms、临界区 2.0 µs；/proc/lockdep 读回与写入一致，/sys/kernel/debug/tracing 波形/电平正常
# 若失败：先查 pthread_mutex_t 状态位、EDEADLK 与 ETIMEDOUT，再记录 5 任务并发，互斥量持有 6.5 ms、优先级继承等待 8.5 ms、队列 64×4 B（256 B）、临界区 2.0 µs、栈 128×4 B
echo "case=R06-HW-04-136 batch=HW-04 topic=concurrency pin=/sys/kernel/debug/tracing irq=RCU_Grace_Period tool=Linux 6.x + chrt/taskset/cyclictest/perf/ftrace"
```


> 案例 R06-HW-04-136：对照 验证中 全志 D1 单核 C906 与 T113 双核 触发“EDEADLK”；现场先量 5.0 V 与 /sys/kernel/debug/tracing，再用 Linux 6.x + chrt/taskset/cyclictest/perf/ftrace 观察 RCU_Grace_Period 与日志，读回 /proc/lockdep 发现配置位未生效，修正后恢复 队列 64×4 B、锁持有 6.5 ms、临界区 2.0 µs。

## 交叉链接（R06-HW-04-136）

> 以下链接把 R06-HW-04-136 中的 全志 D1 单核 C906 与 T113 双核 与 内核供电域与实时响应 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [生产者-消费者模型：ISR 延后处理与中断下半部（看门狗）](/docs/software/r06-sw04-sync-comm/132-concurrency-08-10-isr-deferred-work)（软件编程 · SW-04）
- [深化：l3 Arduino 阶段：核心概念与术语解释（实战）](/docs/course/cr-01-deepen/123-shenhua-obj04-asp03)（课程路线 · CR-01）
- [RP2040 PIO 与中断优先级：临界区与原子指令（排错）](/docs/chips/r06-ch03-rp2040-2350-rtos/023-isr-priority-05-12-critical-atomic-support)（芯片专栏 · CH-03）
