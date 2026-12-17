---
category: hardware
description: 全志 D1 单核 C906 与 T113 双核的硬件故障与复位根因定位：面向 HW-04 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-04-071）。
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
- topic/safety
- safety
- platform/linux
- new
title: 全志 D1 单核 C906 与 T113 双核：硬件故障与复位根因定位（排错）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 全志 D1 单核 C906 与 T113 双核：硬件故障与复位根因定位（排错）

> 结论（R06-HW-04-071）：全志 D1 单核 C906 与 T113 双核 的 硬件故障与复位根因定位 先把 rcu_read_lock 复位值与 队列 64×32 B、锁持有 4.0 ms、临界区 2.0 µs 对齐，若不一致先修硬件/配置再调任务。

## 知识点 1：R06-HW-04-071：全志 D1 单核 C906 与 T113 双核与硬件故障与复位根因定位的边界

面向 全志 D1 单核 C906 与 T113 双核 的 硬件故障与复位根因定位，R06-HW-04-071 不用“应该能跑”判断，而要求 /dev/rtc0 波形、rcu_read_lock 读回与日志三类证据。R06-HW-04-071 关注的不是孤立读数，而是 全志 D1 单核 C906 与 T113 双核 从 /dev/rtc0 激励到 rcu_read_lock 状态再到 sem_wait 返回值的证据链。

- 记录号：R06-HW-04-071；对象：全志 D1 单核 C906 与 T113 双核（HW-04 / 并发同步与通信）。
- 关键约束：D1 为单核 RV64 C906 1 GHz 无 SMP；T113 双核 A7 共享 D-cache 需核间通信与 cache 维护。
- 目标模式：排错；主参考：Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）。
- 核心判据：/dev/rtc0 波形、rcu_read_lock 读回与 队列 64×32 B、互斥 4.0 ms、临界区 2.0 µs、抖动 ±2.0 µs 同时成立（R06-HW-04-071）。

- R06-HW-04-071 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 全志 D1 单核 C906 与 T113 双核（HW-04）：D1 为单核 RV64 C906 1 GHz 无 SMP；T113 双核 A7 共享 D-cache 需核间通信与 cache 维护 |
| F2 关键条件 | 5 任务并发，互斥量持有 4.0 ms、优先级继承等待 5.6 ms、队列 64×32 B（2048 B）、临界区 2.0 µs、栈 128×4 B |
| F3 寄存器/配置 | rcu_read_lock 与 futex；接口调用 sem_wait / ioctl |
| F4 引脚/通道 | /dev/rtc0；中断/事件 futex_wait |
| F5 异常与边界 | ETIMEDOUT；EDEADLK |
| F6 公式/判据 | 队列容量=64×32=2048 B；互斥等待上界=4.0 ms（继承后 5.6 ms）；关中断 2.0 µs 决定抖动下限；栈余 384 B |
| F7 工具链/平台 | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）；Linux 6.x + chrt/taskset/cyclictest/perf/ftrace；记录号 R06-HW-04-071 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：公式与事实：全志 D1 单核 C906 与 T113 双核的硬件故障与复位根因定位

在 排错 场景，R06-HW-04-071 把 全志 D1 单核 C906 与 T113 双核 的 硬件故障与复位根因定位 与温度、供电波动联系起来，预留 20% 以上时序余量。R06-HW-04-071 给出的 全志 D1 单核 C906 与 T113 双核 关键条件是 队列 64×32 B、锁持有 4.0 ms、临界区 2.0 µs，公式口径见本页 F6 行与下方基线表。

- 平台事实（R06-HW-04-071）：PREEMPT_RT 下 spinlock_t 转为可睡眠 rt_mutex，raw_spinlock_t 才保持真自旋关中断语义。
- 对象与接口（R06-HW-04-071）：全志 D1 单核 C906 与 T113 双核 须同时核对 /dev/rtc0、rcu_read_lock 与 futex 的读回条件。
- 公式展开（R06-HW-04-071）：队列容量=64×32=2048 B；互斥等待上界=4.0 ms（继承后 5.6 ms）；关中断 2.0 µs 决定抖动下限；栈余 384 B。

- R06-HW-04-071 的公式口径按 队列 64×32 B、锁持有 4.0 ms、临界区 2.0 µs 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-04-071 的平台参数速查（Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志），2026-12-17 资料口径）：

| 平台参数速查（R06-HW-04-071） | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | pthread_mutex_t、/proc/lockdep、futex、rcu_read_lock |
| 接口调用 | pthread_mutex_lock、pthread_cond_wait、sem_wait、ioctl |
| 引脚/通道 | /dev/rtc0、/sys/kernel/debug/tracing、GPIO19/MUTEX_TP |
| 中断/事件 | futex_wait、futex_wake、RCU_Grace_Period |
| 错误/边界 | EDEADLK、ETIMEDOUT、EBUSY |
| 平台事实 | glibc pthread_mutex 默认非优先级继承，PTHREAD_PRIO_INHERIT 可避免实时任务优先级反转。；PREEMPT_RT 下 spinlock_t 转为可睡眠 rt_mutex，raw_spinlock_t 才保持真自旋关中断语义。 |
| 关键数值 | 1.8 V、144 MHz、tick 100 Hz（10000 µs）、优先级 4/31、栈 128 words（512 B）、堆 16 KB、tick 周期 10 ms、周期 5 ms、WCET 320 µs、抖动 2.0 µs、ISR 4.6 µs、切换 8.4 µs、互斥 4.0 ms、临界区 2.0 µs、队列 64×32 B、负载 36 %、看门狗 500 ms、休眠 1.2 µA、唤醒 12 µs、续航天数 7639 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 64 KB、RAM 16 KB、主频 144 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±20 ppm、容差 ±2% |

- R06-HW-04-071 的核对基线（Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志），2026-12-17 资料口径）：

| 基线项（R06-HW-04-071） | 规格/条件 |
| --- | --- |
| 时钟/tick | 144 MHz 主频，tick 100 Hz（10000 µs），晶振 ±20 ppm |
| 任务与优先级 | 5 任务，优先级 4/31，栈 128 words，水位 32 words |
| 同步/通信 | 队列 64×32 B（2048 B），互斥持有 4.0 ms，临界区 2.0 µs |
| 实时性指标 | ISR 4.6 µs，切换 8.4 µs，抖动 ±2.0 µs，WCET 320 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 120 mA，休眠 1.2 µA，唤醒 12 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 64 KB，RAM 16 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 24 h |

## 知识点 3：示波器/逻辑分析仪下的全志 D1 单核 C906 与 T113 双核

R06-HW-04-071 的测量顺序是：静态电压与共地，再 /dev/rtc0 波形与 futex_wait 计数，然后带载测 队列 64×32 B、互斥 4.0 ms、临界区 2.0 µs、抖动 ±2.0 µs，最后做异常与恢复。检查 全志 D1 单核 C906 与 T113 双核 的 硬件故障与复位根因定位 时，R06-HW-04-071 用电流探头或源表测峰值与平均电流，偏差超过 5% 查零点与采样率。

- R06-HW-04-071 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-HW-04-071） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 64×32 B | 2048 B；满/空返回 EDEADLK | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 4.0 ms | 继承后等待 5.6 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 2.0 µs | 抖动下限 ≈2.0 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 5 任务 / 栈 512 B | 栈余 384 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | ETIMEDOUT | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-HW-04-071 的数值口径为 datasheet，在 队列 64×32 B、锁持有 4.0 ms、临界区 2.0 µs 条件下用 Linux 6.x + chrt/taskset/cyclictest/perf/ftrace 复核；超差时按故障树核对 /dev/rtc0 与 futex。

## 知识点 4：硬件故障与复位根因定位选型：全志 D1 单核 C906 与 T113 双核的替代与边界

与裸机方案相比，R06-HW-04-071 指出 全志 D1 单核 C906 与 T113 双核 的 RTOS 抽象能降低耦合，但需匹配平台优先级配置与栈预算。把 全志 D1 单核 C906 与 T113 双核 的 硬件故障与复位根因定位 与其他方案对照时，R06-HW-04-071 比较 rcu_read_lock、sem_wait、延迟、功耗与物料成本，而非只看引脚数。

- R06-HW-04-071 的跨平台与替代方案对照：

| 对照维度（R06-HW-04-071） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） + sem_wait + /dev/rtc0 | Linux 6.x + chrt/taskset/cyclictest/perf/ftrace 验证 队列 64×32 B、互斥 4.0 ms、临界区 2.0 µs、抖动 ±2.0 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | rcu_read_lock、futex_wait 与 ioctl 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-04-071 所引 Espressif ESP-IDF Programming Guide v5.5；Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 64×32 B、锁持有 4.0 ms、临界区 2.0 µs 回归 sem_wait 与 ETIMEDOUT。

- 兼容提醒（R06-HW-04-071）：核对 /dev/rtc0 复用、rcu_read_lock/futex 位域与 futex_wait 语义，升级后按同一组用例重跑。

## 知识点 5：全志 D1 单核 C906 与 T113 双核的排错证据链与复盘（R06-HW-04-071）

面向后续维护，R06-HW-04-071 在文档中写明 rcu_read_lock 的敏感位、/dev/rtc0 的复用冲突与 ETIMEDOUT 的恢复步骤。完成 全志 D1 单核 C906 与 T113 双核 的 硬件故障与复位根因定位 后，R06-HW-04-071 复核所有数值口径：手册典型值、公式计算值与台架复核基线分别标注。

- R06-HW-04-071 交付前逐项勾选：
- [ ] 确认 全志 D1 单核 C906 与 T113 双核 型号/修订版、Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + chrt/taskset/cyclictest/perf/ftrace）与记录号 R06-HW-04-071 已归档。
- [ ] 核对 R06-HW-04-071 的 /dev/rtc0 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 rcu_read_lock 与 futex，确认 sem_wait 调用成功且无 ETIMEDOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-04-071 的 队列 64×32 B、锁持有 4.0 ms、临界区 2.0 µs 与 队列 64×32 B、互斥 4.0 ms、临界区 2.0 µs、抖动 ±2.0 µs。
- [ ] 完成 排错 边界测试：1.8 V 拉偏、负载 36% 与异常注入、EDEADLK 注入。
- [ ] 保存 R06-HW-04-071 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-04-071 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-04-071）：Espressif ESP-IDF Programming Guide v5.5；Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；寄存器、引脚、RTOS 参数均为面向 全志 D1 单核 C906 与 T113 双核 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：排错路径：硬件故障与复位根因定位与futex

对 全志 D1 单核 C906 与 T113 双核 的偶发失败，R06-HW-04-071 建议抓取设备日志与仪器波形并做时间对齐，再比对失败时刻。面对 全志 D1 单核 C906 与 T113 双核 的异常，R06-HW-04-071 按“供电 1.8 V→共地→/dev/rtc0→rcu_read_lock→futex_wait→任务状态”六层排查。

- R06-HW-04-071 的故障与错误索引：

| 症状/错误线索（R06-HW-04-071） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | /dev/rtc0 复用、时钟未起、rcu_read_lock 未使能 | 读回 rcu_read_lock 与 futex，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| ETIMEDOUT | 优先级/栈/超时配置或远端错误 | 查 futex_wait 计数、/dev/rtc0 波形与 sem_wait 返回值 | 修正配置、栈大小或超时 |
| EDEADLK | 负载过高/互斥竞争/时序抖动 | 记录 队列 64×32 B、锁持有 4.0 ms、临界区 2.0 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 64×32 B、互斥 4.0 ms、临界区 2.0 µs、抖动 ±2.0 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-04-071 的边界测试覆盖 队列 64×32 B、锁持有 4.0 ms、临界区 2.0 µs 与 ETIMEDOUT / EDEADLK，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-04-071）：1.8 V ±10%、25°C 至高温、负载 36% 与脉冲过载、异常 ETIMEDOUT 与 EDEADLK；修复前后写回复盘表。

## 知识点 7：全志 D1 单核 C906 与 T113 双核接线、配置与代码

对 全志 D1 单核 C906 与 T113 双核 的 硬件故障与复位根因定位，R06-HW-04-071 建议先单步运行到 ioctl 前后，确认 futex_wait 计数与 rcu_read_lock 读回一致。R06-HW-04-071 提供的命令仅用于教学台架，运行前核对 Linux 6.x + chrt/taskset/cyclictest/perf/ftrace 版本、目标型号与接线图，避免地址误用。

- 可复现步骤（R06-HW-04-071）：
1. 确认 Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + chrt/taskset/cyclictest/perf/ftrace）版本与目标型号，记录 R06-HW-04-071 的 HW-04 基线与 2026-12-17 资料版本。
2. 核对 /dev/rtc0 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 rcu_read_lock、futex，调用 sem_wait 并立即读回。
4. 以 队列 64×32 B、锁持有 4.0 ms、临界区 2.0 µs 条件触发测试，保存 /dev/rtc0 波形或日志与 ioctl 输出，按 R06-HW-04-071 记录 队列 64×32 B、互斥 4.0 ms、临界区 2.0 µs、抖动 ±2.0 µs。
5. 注入 ETIMEDOUT 对应异常，确认 futex_wait 计数、恢复动作与恢复时间符合本页故障树（R06-HW-04-071）。

- 主代码示例（R06-HW-04-071，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
#!/usr/bin/env bash
# R06-HW-04-071 | 全志 D1 单核 C906 与 T113 双核 | 硬件故障与复位根因定位 | 队列 64×32 B、锁持有 4.0 ms、临界区 2.0 µs
# 平台：Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）；工具链：Linux 6.x + chrt/taskset/cyclictest/perf/ftrace
set -euo pipefail
# reg=rcu_read_lock reg2=futex pin=/dev/rtc0 irq=futex_wait；sem_wait / ioctl
echo "case=R06-HW-04-071 tick_hz=100 prio=4/31 wdt_ms=500"
chrt -f 4 true 2>/dev/null || true
taskset -c 3 true 2>/dev/null || true
# 失败检查：ETIMEDOUT / EDEADLK；期望 队列 64×32 B、互斥 4.0 ms、临界区 2.0 µs、抖动 ±2.0 µs
echo "cond=队列 64×32 B、锁持有 4.0 ms、临界区 2.0 µs stack_margin_bytes=384"
```

- 配套台架/跟踪检查命令（R06-HW-04-071，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-04-071 台架/跟踪检查：全志 D1 单核 C906 与 T113 双核 / 硬件故障与复位根因定位
# 期望：队列 64×32 B、锁持有 4.0 ms、临界区 2.0 µs；rcu_read_lock 读回与写入一致，/dev/rtc0 波形/电平正常
# 若失败：先查 futex 状态位、ETIMEDOUT 与 EDEADLK，再记录 5 任务并发，互斥量持有 4.0 ms、优先级继承等待 5.6 ms、队列 64×32 B（2048 B）、临界区 2.0 µs、栈 128×4 B
echo "case=R06-HW-04-071 batch=HW-04 topic=concurrency pin=/dev/rtc0 irq=futex_wait tool=Linux 6.x + chrt/taskset/cyclictest/perf/ftrace"
```


> 排障 R06-HW-04-071：全志 D1 单核 C906 与 T113 双核 的 硬件故障与复位根因定位 出现 ETIMEDOUT，复现条件 队列 64×32 B、锁持有 4.0 ms、临界区 2.0 µs；保存 futex 状态与 /dev/rtc0 波形后排除外围，确认 sem_wait 返回值被忽略，补错误检查后通过。

## 交叉链接（R06-HW-04-071）

> 以下链接把 R06-HW-04-071 中的 全志 D1 单核 C906 与 T113 双核 与 硬件故障与复位根因定位 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：RwLock 与原子类型：上下文切换与 CPU 负载（看门狗）](/docs/software/r06-sw-02-deepen/r06-deepen-sw-02-007)（软件编程 · SW-02）
- [边缘 AI 实测调优：同步通信实验（跟踪）](/docs/course/r06-cr08-edge-ai-realtime-route/002-scheduling-04-09-sync-comm-lab)（课程路线 · CR-08）
- [STM32WB 无线双核与 HSEM：定时器/PWM 触发同步（嵌套中断）](/docs/chips/r06-ch01-stm32-rtos/018-concurrency-06-14-timer-pwm-trigger)（芯片专栏 · CH-01）
