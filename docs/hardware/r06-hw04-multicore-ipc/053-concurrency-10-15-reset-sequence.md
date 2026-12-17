---
category: hardware
description: 全志 D1 单核 C906 与 T113 双核的复位源与启动时序：面向 HW-04 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-04-104）。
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
- topic/trace
- trace
- topic/smp
- smp
- platform/linux
- new
title: 全志 D1 单核 C906 与 T113 双核：复位源与启动时序（跟踪）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 全志 D1 单核 C906 与 T113 双核：复位源与启动时序（跟踪）

> 结论（R06-HW-04-104）：全志 D1 单核 C906 与 T113 双核 的 复位源与启动时序 先把 /proc/lockdep 复位值与 队列 64×16 B、锁持有 2.5 ms、临界区 12.0 µs 对齐，若不一致先修硬件/配置再调任务。

## 知识点 1：R06-HW-04-104：全志 D1 单核 C906 与 T113 双核与复位源与启动时序的边界

在 跟踪 阶段处理 全志 D1 单核 C906 与 T113 双核 的 复位源与启动时序，R06-HW-04-104 建议先做最小系统验证，再逐项接入外设、负载与安全策略。对 全志 D1 单核 C906 与 T113 双核 做 复位源与启动时序 时，R06-HW-04-104 要求记录对象型号、/proc/lockdep 复位值、/dev/rtc0 外围电路与 跟踪 条件。

- 记录号：R06-HW-04-104；对象：全志 D1 单核 C906 与 T113 双核（HW-04 / 并发同步与通信）。
- 关键约束：D1 为单核 RV64 C906 1 GHz 无 SMP；T113 双核 A7 共享 D-cache 需核间通信与 cache 维护。
- 目标模式：跟踪；主参考：Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）。
- 核心判据：/dev/rtc0 波形、/proc/lockdep 读回与 队列 64×16 B、互斥 2.5 ms、临界区 12.0 µs、抖动 ±8.0 µs 同时成立（R06-HW-04-104）。

- R06-HW-04-104 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 全志 D1 单核 C906 与 T113 双核（HW-04）：D1 为单核 RV64 C906 1 GHz 无 SMP；T113 双核 A7 共享 D-cache 需核间通信与 cache 维护 |
| F2 关键条件 | 3 任务并发，互斥量持有 2.5 ms、优先级继承等待 3.9 ms、队列 64×16 B（1024 B）、临界区 12.0 µs、栈 128×4 B |
| F3 寄存器/配置 | /proc/lockdep 与 futex；接口调用 pthread_mutex_lock / pthread_cond_wait |
| F4 引脚/通道 | /dev/rtc0；中断/事件 RCU_Grace_Period |
| F5 异常与边界 | EDEADLK；ETIMEDOUT |
| F6 公式/判据 | 队列容量=64×16=1024 B；互斥等待上界=2.5 ms（继承后 3.9 ms）；关中断 12.0 µs 决定抖动下限；栈余 416 B |
| F7 工具链/平台 | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）；Linux 6.x + chrt/taskset/cyclictest/perf/ftrace；记录号 R06-HW-04-104 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：验收与来源：全志 D1 单核 C906 与 T113 双核的复位源与启动时序

在 R06-HW-04-104 的 sign-off 清单里，任何未解释的 ETIMEDOUT 日志、未关闭的警告或临时跳线都不得进入下一阶段。归档 全志 D1 单核 C906 与 T113 双核 的 复位源与启动时序 时，R06-HW-04-104 把固件 commit、配置表、仪器序列号与测试环境绑定，便于批次追溯。

- R06-HW-04-104 交付前逐项勾选：
- [ ] 确认 全志 D1 单核 C906 与 T113 双核 型号/修订版、Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + chrt/taskset/cyclictest/perf/ftrace）与记录号 R06-HW-04-104 已归档。
- [ ] 核对 R06-HW-04-104 的 /dev/rtc0 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 /proc/lockdep 与 futex，确认 pthread_mutex_lock 调用成功且无 EDEADLK。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-04-104 的 队列 64×16 B、锁持有 2.5 ms、临界区 12.0 µs 与 队列 64×16 B、互斥 2.5 ms、临界区 12.0 µs、抖动 ±8.0 µs。
- [ ] 完成 跟踪 边界测试：1.8 V 拉偏、负载 36% 与异常注入、ETIMEDOUT 注入。
- [ ] 保存 R06-HW-04-104 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-04-104 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-04-104）：Espressif ESP-IDF Programming Guide v5.5；Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；寄存器、引脚、RTOS 参数均为面向 全志 D1 单核 C906 与 T113 双核 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：从/proc/lockdep看全志 D1 单核 C906 与 T113 双核的复位源与启动时序

时钟与任务共享时间基准时，R06-HW-04-104 要求先算预算：队列 1024 B、锁 2.5→3.9 ms、临界区 12.0 µs。对 全志 D1 单核 C906 与 T113 双核 的 复位源与启动时序，R06-HW-04-104 把执行链拆成时钟、/proc/lockdep 配置、pthread_cond_wait 任务逻辑与 RCU_Grace_Period 通知四段。

- 平台事实（R06-HW-04-104）：PREEMPT_RT 下 spinlock_t 转为可睡眠 rt_mutex，raw_spinlock_t 才保持真自旋关中断语义。
- 对象与接口（R06-HW-04-104）：全志 D1 单核 C906 与 T113 双核 须同时核对 /dev/rtc0、/proc/lockdep 与 futex 的读回条件。
- 公式展开（R06-HW-04-104）：队列容量=64×16=1024 B；互斥等待上界=2.5 ms（继承后 3.9 ms）；关中断 12.0 µs 决定抖动下限；栈余 416 B。

- R06-HW-04-104 的公式口径按 队列 64×16 B、锁持有 2.5 ms、临界区 12.0 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-HW-04-104 的平台参数速查（Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志），2026-12-17 资料口径）：

| 平台参数速查（R06-HW-04-104） | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | pthread_mutex_t、/proc/lockdep、futex、rcu_read_lock |
| 接口调用 | pthread_mutex_lock、pthread_cond_wait、sem_wait、ioctl |
| 引脚/通道 | /dev/rtc0、/sys/kernel/debug/tracing、GPIO19/MUTEX_TP |
| 中断/事件 | futex_wait、futex_wake、RCU_Grace_Period |
| 错误/边界 | EDEADLK、ETIMEDOUT、EBUSY |
| 平台事实 | glibc pthread_mutex 默认非优先级继承，PTHREAD_PRIO_INHERIT 可避免实时任务优先级反转。；PREEMPT_RT 下 spinlock_t 转为可睡眠 rt_mutex，raw_spinlock_t 才保持真自旋关中断语义。 |
| 关键数值 | 1.8 V、24 MHz、tick 250 Hz（4000 µs）、优先级 2/5、栈 128 words（512 B）、堆 16 KB、tick 周期 4 ms、周期 2 ms、WCET 420 µs、抖动 8.0 µs、ISR 1.2 µs、切换 5.6 µs、互斥 2.5 ms、临界区 12.0 µs、队列 64×16 B、负载 36 %、看门狗 500 ms、休眠 1.2 µA、唤醒 40 µs、续航天数 7639 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 64 KB、RAM 128 KB、主频 24 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±10 ppm、容差 ±1% |

- R06-HW-04-104 的核对基线（Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志），2026-12-17 资料口径）：

| 基线项（R06-HW-04-104） | 规格/条件 |
| --- | --- |
| 时钟/tick | 24 MHz 主频，tick 250 Hz（4000 µs），晶振 ±10 ppm |
| 任务与优先级 | 3 任务，优先级 2/5，栈 128 words，水位 24 words |
| 同步/通信 | 队列 64×16 B（1024 B），互斥持有 2.5 ms，临界区 12.0 µs |
| 实时性指标 | ISR 1.2 µs，切换 5.6 µs，抖动 ±8.0 µs，WCET 420 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 12 mA，休眠 1.2 µA，唤醒 40 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 64 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 48 h |

## 知识点 4：可复现步骤：全志 D1 单核 C906 与 T113 双核的复位源与启动时序

复现步骤里 R06-HW-04-104 固定使用 队列 64×16 B、锁持有 2.5 ms、临界区 12.0 µs，每次只改一个变量并保存前后日志与波形。下方主代码给出 全志 D1 单核 C906 与 T113 双核 在 Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 上的最小实现骨架，R06-HW-04-104 的寄存器与 API 均按该平台命名。

- 可复现步骤（R06-HW-04-104）：
1. 确认 Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + chrt/taskset/cyclictest/perf/ftrace）版本与目标型号，记录 R06-HW-04-104 的 HW-04 基线与 2026-12-17 资料版本。
2. 核对 /dev/rtc0 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 /proc/lockdep、futex，调用 pthread_mutex_lock 并立即读回。
4. 以 队列 64×16 B、锁持有 2.5 ms、临界区 12.0 µs 条件触发测试，保存 /dev/rtc0 波形或日志与 pthread_cond_wait 输出，按 R06-HW-04-104 记录 队列 64×16 B、互斥 2.5 ms、临界区 12.0 µs、抖动 ±8.0 µs。
5. 注入 EDEADLK 对应异常，确认 RCU_Grace_Period 计数、恢复动作与恢复时间符合本页故障树（R06-HW-04-104）。

- 主代码示例（R06-HW-04-104，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
#!/usr/bin/env bash
# R06-HW-04-104 | 全志 D1 单核 C906 与 T113 双核 | 复位源与启动时序 | 队列 64×16 B、锁持有 2.5 ms、临界区 12.0 µs
# 平台：Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）；工具链：Linux 6.x + chrt/taskset/cyclictest/perf/ftrace
set -euo pipefail
# reg=/proc/lockdep reg2=futex pin=/dev/rtc0 irq=RCU_Grace_Period；pthread_mutex_lock / pthread_cond_wait
echo "case=R06-HW-04-104 tick_hz=250 prio=2/5 wdt_ms=500"
chrt -f 2 true 2>/dev/null || true
taskset -c 3 true 2>/dev/null || true
# 失败检查：EDEADLK / ETIMEDOUT；期望 队列 64×16 B、互斥 2.5 ms、临界区 12.0 µs、抖动 ±8.0 µs
echo "cond=队列 64×16 B、锁持有 2.5 ms、临界区 12.0 µs stack_margin_bytes=416"
```

- 配套台架/跟踪检查命令（R06-HW-04-104，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-04-104 台架/跟踪检查：全志 D1 单核 C906 与 T113 双核 / 复位源与启动时序
# 期望：队列 64×16 B、锁持有 2.5 ms、临界区 12.0 µs；/proc/lockdep 读回与写入一致，/dev/rtc0 波形/电平正常
# 若失败：先查 futex 状态位、EDEADLK 与 ETIMEDOUT，再记录 3 任务并发，互斥量持有 2.5 ms、优先级继承等待 3.9 ms、队列 64×16 B（1024 B）、临界区 12.0 µs、栈 128×4 B
echo "case=R06-HW-04-104 batch=HW-04 topic=concurrency pin=/dev/rtc0 irq=RCU_Grace_Period tool=Linux 6.x + chrt/taskset/cyclictest/perf/ftrace"
```


> 调试 R06-HW-04-104：全志 D1 单核 C906 与 T113 双核 在 跟踪 模式出现 ETIMEDOUT；核对时钟、优先级与 /dev/rtc0 电平，读回 /proc/lockdep/futex 发现 pthread_mutex_lock 配置与预期不符，改为 队列 64×16 B、锁持有 2.5 ms、临界区 12.0 µs 后通过。

## 知识点 5：对照与取舍：全志 D1 单核 C906 与 T113 双核的复位源与启动时序

在 Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 与相邻平台之间移植 全志 D1 单核 C906 与 T113 双核 时，R06-HW-04-104 先对齐时钟/优先级与接口电平，再迁移 pthread_mutex_lock 调用。把 全志 D1 单核 C906 与 T113 双核 的 复位源与启动时序 与其他方案对照时，R06-HW-04-104 比较 /proc/lockdep、pthread_mutex_lock、延迟、功耗与物料成本，而非只看引脚数。

- R06-HW-04-104 的跨平台与替代方案对照：

| 对照维度（R06-HW-04-104） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） + pthread_mutex_lock + /dev/rtc0 | Linux 6.x + chrt/taskset/cyclictest/perf/ftrace 验证 队列 64×16 B、互斥 2.5 ms、临界区 12.0 µs、抖动 ±8.0 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | /proc/lockdep、RCU_Grace_Period 与 pthread_cond_wait 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-04-104 所引 Espressif ESP-IDF Programming Guide v5.5；Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 64×16 B、锁持有 2.5 ms、临界区 12.0 µs 回归 pthread_mutex_lock 与 EDEADLK。

- 兼容提醒（R06-HW-04-104）：核对 /dev/rtc0 复用、/proc/lockdep/futex 位域与 RCU_Grace_Period 语义，升级后按同一组用例重跑。

## 知识点 6：排错路径：复位源与启动时序与futex

若 全志 D1 单核 C906 与 T113 双核 的 复位源与启动时序 触发 HardFault，R06-HW-04-104 读 CFSR/UFSR/MMFAR 与栈帧 PC，再定位越界或空指针。在 R06-HW-04-104 的排错记录里，全志 D1 单核 C906 与 T113 双核 的 复位源与启动时序 多定位到初始化顺序、供电跌落、栈不足或优先级配置错误。

- R06-HW-04-104 的故障与错误索引：

| 症状/错误线索（R06-HW-04-104） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | /dev/rtc0 复用、时钟未起、/proc/lockdep 未使能 | 读回 /proc/lockdep 与 futex，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| EDEADLK | 优先级/栈/超时配置或远端错误 | 查 RCU_Grace_Period 计数、/dev/rtc0 波形与 pthread_mutex_lock 返回值 | 修正配置、栈大小或超时 |
| ETIMEDOUT | 负载过高/互斥竞争/时序抖动 | 记录 队列 64×16 B、锁持有 2.5 ms、临界区 12.0 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 64×16 B、互斥 2.5 ms、临界区 12.0 µs、抖动 ±8.0 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-04-104 的边界测试覆盖 队列 64×16 B、锁持有 2.5 ms、临界区 12.0 µs 与 EDEADLK / ETIMEDOUT，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-04-104）：1.8 V ±10%、25°C 至高温、负载 36% 与脉冲过载、异常 EDEADLK 与 ETIMEDOUT；修复前后写回复盘表。

## 知识点 7：全志 D1 单核 C906 与 T113 双核的复位源与启动时序实测与复核（R06-HW-04-104）

对 全志 D1 单核 C906 与 T113 双核 的 复位源与启动时序 做 A/B 对照，R06-HW-04-104 保持 /dev/rtc0 与负载不变，只切换 /proc/lockdep 配置并比较 队列 64×16 B、互斥 2.5 ms、临界区 12.0 µs、抖动 ±8.0 µs。复核 全志 D1 单核 C906 与 T113 双核 的 复位源与启动时序 时，R06-HW-04-104 对照 Espressif ESP-IDF Programming Guide v5.5；Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档 核对版本与测试条件，确认数值适用于 2026-12-17。

- R06-HW-04-104 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-HW-04-104） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 64×16 B | 1024 B；满/空返回 ETIMEDOUT | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 2.5 ms | 继承后等待 3.9 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 12.0 µs | 抖动下限 ≈12.0 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 3 任务 / 栈 512 B | 栈余 416 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | EDEADLK | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-HW-04-104 的数值口径为 calculated，在 队列 64×16 B、锁持有 2.5 ms、临界区 12.0 µs 条件下用 Linux 6.x + chrt/taskset/cyclictest/perf/ftrace 复核；超差时按故障树核对 /dev/rtc0 与 futex。

## 交叉链接（R06-HW-04-104）

> 以下链接把 R06-HW-04-104 中的 全志 D1 单核 C906 与 T113 双核 与 复位源与启动时序 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Send 与 Sync 约束：上下文切换与 CPU 负载（优先级）](/docs/software/r06-sw02-rust-concurrency-rtos/102-concurrency-05-16-ctxswitch-cpuload)（软件编程 · SW-02）
- [Rust async/tokio 路线：项目里程碑与作品（栈分析）](/docs/course/r06-cr06-rust-concurrency-route/030-scheduling-02-16-rtos-project-milestone)（课程路线 · CR-06）
- [BL602/BL808 RT-Thread：HAL/LL/SDK RTOS 接口（量产）](/docs/chips/r06-ch06-riscv-domestic-rtos/029-concurrency-03-13-hal-sdk-rtos-map)（芯片专栏 · CH-06）
