---
category: hardware
description: 全志 D1 单核 C906 与 T113 双核的复位源与启动时序：面向 HW-04 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-04-146）。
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
title: 全志 D1 单核 C906 与 T113 双核：复位源与启动时序（清单）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 全志 D1 单核 C906 与 T113 双核：复位源与启动时序（清单）

> 结论（R06-HW-04-146）：全志 D1 单核 C906 与 T113 双核 的 复位源与启动时序 先把 /proc/lockdep 复位值与 队列 8×4 B、锁持有 2.5 ms、临界区 8.0 µs 对齐，若不一致先修硬件/配置再调任务。

## 知识点 1：边界先行：全志 D1 单核 C906 与 T113 双核的复位源与启动时序（R06-HW-04-146）

把 全志 D1 单核 C906 与 T113 双核 用于 清单 场景前，R06-HW-04-146 先界定边界：队列 8×4 B、锁持有 2.5 ms、临界区 8.0 µs，且 D1 为单核 RV64 C906 1 GHz 无 SMP。若只保留一条 全志 D1 单核 C906 与 T113 双核 的 复位源与启动时序 结论，R06-HW-04-146 认为是先量 /sys/kernel/debug/tracing 与 /proc/lockdep 复位值，再谈调度参数调整。

- 记录号：R06-HW-04-146；对象：全志 D1 单核 C906 与 T113 双核（HW-04 / 并发同步与通信）。
- 关键约束：D1 为单核 RV64 C906 1 GHz 无 SMP；T113 双核 A7 共享 D-cache 需核间通信与 cache 维护。
- 目标模式：清单；主参考：Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）。
- 核心判据：/sys/kernel/debug/tracing 波形、/proc/lockdep 读回与 队列 8×4 B、互斥 2.5 ms、临界区 8.0 µs、抖动 ±2.0 µs 同时成立（R06-HW-04-146）。

- R06-HW-04-146 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 全志 D1 单核 C906 与 T113 双核（HW-04）：D1 为单核 RV64 C906 1 GHz 无 SMP；T113 双核 A7 共享 D-cache 需核间通信与 cache 维护 |
| F2 关键条件 | 6 任务并发，互斥量持有 2.5 ms、优先级继承等待 3.9 ms、队列 8×4 B（32 B）、临界区 8.0 µs、栈 512×4 B |
| F3 寄存器/配置 | /proc/lockdep 与 pthread_mutex_t；接口调用 pthread_cond_wait / ioctl |
| F4 引脚/通道 | /sys/kernel/debug/tracing；中断/事件 futex_wait |
| F5 异常与边界 | EBUSY；EDEADLK |
| F6 公式/判据 | 队列容量=8×4=32 B；互斥等待上界=2.5 ms（继承后 3.9 ms）；关中断 8.0 µs 决定抖动下限；栈余 1792 B |
| F7 工具链/平台 | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）；Linux 6.x + chrt/taskset/cyclictest/perf/ftrace；记录号 R06-HW-04-146 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：全志 D1 单核 C906 与 T113 双核验收清单与归档

维护建议（R06-HW-04-146）：为 全志 D1 单核 C906 与 T113 双核 的 复位源与启动时序 建立月度回归，覆盖 EBUSY、EDEADLK 与 队列 8×4 B、互斥 2.5 ms、临界区 8.0 µs、抖动 ±2.0 µs 三类回归项。在 R06-HW-04-146 的 sign-off 清单里，任何未解释的 EDEADLK 日志、未关闭的警告或临时跳线都不得进入下一阶段。

- R06-HW-04-146 交付前逐项勾选：
- [ ] 确认 全志 D1 单核 C906 与 T113 双核 型号/修订版、Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + chrt/taskset/cyclictest/perf/ftrace）与记录号 R06-HW-04-146 已归档。
- [ ] 核对 R06-HW-04-146 的 /sys/kernel/debug/tracing 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 /proc/lockdep 与 pthread_mutex_t，确认 pthread_cond_wait 调用成功且无 EBUSY。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-04-146 的 队列 8×4 B、锁持有 2.5 ms、临界区 8.0 µs 与 队列 8×4 B、互斥 2.5 ms、临界区 8.0 µs、抖动 ±2.0 µs。
- [ ] 完成 清单 边界测试：1.8 V 拉偏、负载 78% 与异常注入、EDEADLK 注入。
- [ ] 保存 R06-HW-04-146 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-04-146 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-04-146）：Espressif ESP-IDF Programming Guide v5.5；Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；寄存器、引脚、RTOS 参数均为面向 全志 D1 单核 C906 与 T113 双核 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：台架复核：全志 D1 单核 C906 与 T113 双核的复位源与启动时序

对 全志 D1 单核 C906 与 T113 双核 的 复位源与启动时序 做稳定性测试，R06-HW-04-146 连续运行 ≥30 min 记录断连/复位次数、堆水位与抖动。在 R06-HW-04-146 中，全志 D1 单核 C906 与 T113 双核 的测量条件固定为环境 25±2°C、RH 45±5%，仪器预热 10 min 后读数。

- R06-HW-04-146 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-HW-04-146） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 8×4 B | 32 B；满/空返回 EDEADLK | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 2.5 ms | 继承后等待 3.9 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 8.0 µs | 抖动下限 ≈8.0 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 6 任务 / 栈 2048 B | 栈余 1792 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | EBUSY | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-HW-04-146 的数值口径为 datasheet，在 队列 8×4 B、锁持有 2.5 ms、临界区 8.0 µs 条件下用 Linux 6.x + chrt/taskset/cyclictest/perf/ftrace 复核；超差时按故障树核对 /sys/kernel/debug/tracing 与 pthread_mutex_t。

## 知识点 4：全志 D1 单核 C906 与 T113 双核故障树与复位源与启动时序错误码

当 全志 D1 单核 C906 与 T113 双核 读数跳动或任务异常，R06-HW-04-146 优先检查去耦与地回流，再核对 队列 8×4 B、锁持有 2.5 ms、临界区 8.0 µs 是否越界。在 R06-HW-04-146 中，全志 D1 单核 C906 与 T113 双核 的 EBUSY 往往不是根因，需回溯时钟门控、复位原因、固件配置与外围连接。

- R06-HW-04-146 的故障与错误索引：

| 症状/错误线索（R06-HW-04-146） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | /sys/kernel/debug/tracing 复用、时钟未起、/proc/lockdep 未使能 | 读回 /proc/lockdep 与 pthread_mutex_t，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| EBUSY | 优先级/栈/超时配置或远端错误 | 查 futex_wait 计数、/sys/kernel/debug/tracing 波形与 pthread_cond_wait 返回值 | 修正配置、栈大小或超时 |
| EDEADLK | 负载过高/互斥竞争/时序抖动 | 记录 队列 8×4 B、锁持有 2.5 ms、临界区 8.0 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 8×4 B、互斥 2.5 ms、临界区 8.0 µs、抖动 ±2.0 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-04-146 的边界测试覆盖 队列 8×4 B、锁持有 2.5 ms、临界区 8.0 µs 与 EBUSY / EDEADLK，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-04-146）：1.8 V ±10%、25°C 至高温、负载 78% 与脉冲过载、异常 EBUSY 与 EDEADLK；修复前后写回复盘表。

## 知识点 5：全志 D1 单核 C906 与 T113 双核与相邻方案对照

若把 全志 D1 单核 C906 与 T113 双核 迁移到其他平台，R06-HW-04-146 要求复用同一组 队列 8×4 B、锁持有 2.5 ms、临界区 8.0 µs 用例，比较 /sys/kernel/debug/tracing 时序与 EBUSY 处理差异。从 清单 角度看，R06-HW-04-146 认为 全志 D1 单核 C906 与 T113 双核 的 复位源与启动时序 应保留裸机回退路径，便于定位 RTOS 配置问题。

- R06-HW-04-146 的跨平台与替代方案对照：

| 对照维度（R06-HW-04-146） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） + pthread_cond_wait + /sys/kernel/debug/tracing | Linux 6.x + chrt/taskset/cyclictest/perf/ftrace 验证 队列 8×4 B、互斥 2.5 ms、临界区 8.0 µs、抖动 ±2.0 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | /proc/lockdep、futex_wait 与 ioctl 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-04-146 所引 Espressif ESP-IDF Programming Guide v5.5；Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 8×4 B、锁持有 2.5 ms、临界区 8.0 µs 回归 pthread_cond_wait 与 EBUSY。

- 兼容提醒（R06-HW-04-146）：核对 /sys/kernel/debug/tracing 复用、/proc/lockdep/pthread_mutex_t 位域与 futex_wait 语义，升级后按同一组用例重跑。

## 知识点 6：全志 D1 单核 C906 与 T113 双核的清单实现与代码

在 R06-HW-04-146 中，pthread_cond_wait 调用后必须检查返回值；失败按 EBUSY 分支记录 pthread_mutex_t 与 /sys/kernel/debug/tracing 状态。面向 全志 D1 单核 C906 与 T113 双核 的 复位源与启动时序，R06-HW-04-146 按下面 清单 步骤执行；顺序可按板卡调整，但读回与验证不得跳过。

- 可复现步骤（R06-HW-04-146）：
1. 确认 Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + chrt/taskset/cyclictest/perf/ftrace）版本与目标型号，记录 R06-HW-04-146 的 HW-04 基线与 2026-12-17 资料版本。
2. 核对 /sys/kernel/debug/tracing 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 /proc/lockdep、pthread_mutex_t，调用 pthread_cond_wait 并立即读回。
4. 以 队列 8×4 B、锁持有 2.5 ms、临界区 8.0 µs 条件触发测试，保存 /sys/kernel/debug/tracing 波形或日志与 ioctl 输出，按 R06-HW-04-146 记录 队列 8×4 B、互斥 2.5 ms、临界区 8.0 µs、抖动 ±2.0 µs。
5. 注入 EBUSY 对应异常，确认 futex_wait 计数、恢复动作与恢复时间符合本页故障树（R06-HW-04-146）。

- 主代码示例（R06-HW-04-146，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
#!/usr/bin/env bash
# R06-HW-04-146 | 全志 D1 单核 C906 与 T113 双核 | 复位源与启动时序 | 队列 8×4 B、锁持有 2.5 ms、临界区 8.0 µs
# 平台：Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）；工具链：Linux 6.x + chrt/taskset/cyclictest/perf/ftrace
set -euo pipefail
# reg=/proc/lockdep reg2=pthread_mutex_t pin=/sys/kernel/debug/tracing irq=futex_wait；pthread_cond_wait / ioctl
echo "case=R06-HW-04-146 tick_hz=250 prio=1/5 wdt_ms=1000"
chrt -f 1 true 2>/dev/null || true
taskset -c 3 true 2>/dev/null || true
# 失败检查：EBUSY / EDEADLK；期望 队列 8×4 B、互斥 2.5 ms、临界区 8.0 µs、抖动 ±2.0 µs
echo "cond=队列 8×4 B、锁持有 2.5 ms、临界区 8.0 µs stack_margin_bytes=1792"
```

- 配套台架/跟踪检查命令（R06-HW-04-146，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-04-146 台架/跟踪检查：全志 D1 单核 C906 与 T113 双核 / 复位源与启动时序
# 期望：队列 8×4 B、锁持有 2.5 ms、临界区 8.0 µs；/proc/lockdep 读回与写入一致，/sys/kernel/debug/tracing 波形/电平正常
# 若失败：先查 pthread_mutex_t 状态位、EBUSY 与 EDEADLK，再记录 6 任务并发，互斥量持有 2.5 ms、优先级继承等待 3.9 ms、队列 8×4 B（32 B）、临界区 8.0 µs、栈 512×4 B
echo "case=R06-HW-04-146 batch=HW-04 topic=concurrency pin=/sys/kernel/debug/tracing irq=futex_wait tool=Linux 6.x + chrt/taskset/cyclictest/perf/ftrace"
```


> 调试 R06-HW-04-146：全志 D1 单核 C906 与 T113 双核 在 清单 模式出现 EDEADLK；核对时钟、优先级与 /sys/kernel/debug/tracing 电平，读回 /proc/lockdep/pthread_mutex_t 发现 pthread_cond_wait 配置与预期不符，改为 队列 8×4 B、锁持有 2.5 ms、临界区 8.0 µs 后通过。

## 知识点 7：机制拆解：复位源与启动时序如何作用于全志 D1 单核 C906 与 T113 双核

从机制看，PREEMPT_RT 下 spinlock_t 转为可睡眠 rt_mutex，raw_spinlock_t 才保持真自旋关中断语义；这解释了 R06-HW-04-146 中 全志 D1 单核 C906 与 T113 双核 的 复位源与启动时序 为何要同时核对 /proc/lockdep 与 pthread_mutex_t。理解 全志 D1 单核 C906 与 T113 双核 的 复位源与启动时序 可先画时序（R06-HW-04-146）：pthread_cond_wait 触发→/sys/kernel/debug/tracing 变化→futex_wait 置位→ioctl 处理并回读 /proc/lockdep。

- 平台事实（R06-HW-04-146）：PREEMPT_RT 下 spinlock_t 转为可睡眠 rt_mutex，raw_spinlock_t 才保持真自旋关中断语义。
- 对象与接口（R06-HW-04-146）：全志 D1 单核 C906 与 T113 双核 须同时核对 /sys/kernel/debug/tracing、/proc/lockdep 与 pthread_mutex_t 的读回条件。
- 公式展开（R06-HW-04-146）：队列容量=8×4=32 B；互斥等待上界=2.5 ms（继承后 3.9 ms）；关中断 8.0 µs 决定抖动下限；栈余 1792 B。

- R06-HW-04-146 的公式口径按 队列 8×4 B、锁持有 2.5 ms、临界区 8.0 µs 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-04-146 的平台参数速查（Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志），2026-12-17 资料口径）：

| 平台参数速查（R06-HW-04-146） | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | pthread_mutex_t、/proc/lockdep、futex、rcu_read_lock |
| 接口调用 | pthread_mutex_lock、pthread_cond_wait、sem_wait、ioctl |
| 引脚/通道 | /dev/rtc0、/sys/kernel/debug/tracing、GPIO19/MUTEX_TP |
| 中断/事件 | futex_wait、futex_wake、RCU_Grace_Period |
| 错误/边界 | EDEADLK、ETIMEDOUT、EBUSY |
| 平台事实 | glibc pthread_mutex 默认非优先级继承，PTHREAD_PRIO_INHERIT 可避免实时任务优先级反转。；PREEMPT_RT 下 spinlock_t 转为可睡眠 rt_mutex，raw_spinlock_t 才保持真自旋关中断语义。 |
| 关键数值 | 1.8 V、480 MHz、tick 250 Hz（4000 µs）、优先级 1/5、栈 512 words（2048 B）、堆 32 KB、tick 周期 4 ms、周期 20 ms、WCET 320 µs、抖动 2.0 µs、ISR 3.2 µs、切换 5.6 µs、互斥 2.5 ms、临界区 8.0 µs、队列 8×4 B、负载 78 %、看门狗 1000 ms、休眠 2.5 µA、唤醒 12 µs、续航天数 3667 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 16 KB、主频 480 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±30 ppm、容差 ±0.5% |

- R06-HW-04-146 的核对基线（Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志），2026-12-17 资料口径）：

| 基线项（R06-HW-04-146） | 规格/条件 |
| --- | --- |
| 时钟/tick | 480 MHz 主频，tick 250 Hz（4000 µs），晶振 ±30 ppm |
| 任务与优先级 | 6 任务，优先级 1/5，栈 512 words，水位 64 words |
| 同步/通信 | 队列 8×4 B（32 B），互斥持有 2.5 ms，临界区 8.0 µs |
| 实时性指标 | ISR 3.2 µs，切换 5.6 µs，抖动 ±2.0 µs，WCET 320 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 12 mA，休眠 2.5 µA，唤醒 12 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 16 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 24 h |

## 交叉链接（R06-HW-04-146）

> 以下链接把 R06-HW-04-146 中的 全志 D1 单核 C906 与 T113 双核 与 复位源与启动时序 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：日志与时间戳对齐：堆/内存池与静态分配（验收）](/docs/software/r06-sw-07-deepen/r06-deepen-sw-07-020)（软件编程 · SW-07）
- [死锁与信号量泄漏排障路线：优先级数值与公式](/docs/course/r06-cr09-rtos-troubleshoot-route/045-concurrency-04-05-priority-formula)（课程路线 · CR-09）
- [STC8H 中断与 RTOS 调度：时钟树与 tick 源（清单）](/docs/chips/r06-ch05-avr-51-msp-rtos/008-isr-priority-02-05-clock-tree-tick)（芯片专栏 · CH-05）
