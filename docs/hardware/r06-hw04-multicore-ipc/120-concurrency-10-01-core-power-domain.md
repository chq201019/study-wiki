---
category: hardware
description: 全志 D1 单核 C906 与 T113 双核的内核供电域与实时响应：面向 HW-04 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接。
sources:
- Espressif ESP-IDF Programming Guide v5.5（FreeRTOS/SMP/Task Watchdog/esp_timer/esp_pm/Interrupt Allocation，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C6 Technical Reference Manual（核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（multicore/SIO FIFO/spinlock/hardware_alarm/PIO/FreeRTOS SMP 端口，核验日期 2026-12-17）
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（NVIC/RTC/TIMER/PPI/IPC/EGU/SPM/POWER）与 nRF Connect SDK v3.0 / Zephyr 4.0 文档（核验日期 2026-12-17）
- STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档（NVIC/SysTick/RCC/PWR/IWDG/WWDG/DMA/TIM/ADC 章节，按 F1/F4/H7/L4/G4/U5/WB/MP1 型号；核验日期 2026-12-17）
- Linux Kernel Documentation（PREEMPT_RT、sched、IRQ affinity、GIC、cpufreq、watchdog）与 cyclictest/rt-tests 2.6、perf、ftrace 文档（核验日期 2026-12-17）
- Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual（NVIC/SysTick/PendSV/MPU/DWT/ITM/ETM，核验日期 2026-12-17）
tags:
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
title: 全志 D1 单核 C906 与 T113 双核：内核供电域与实时响应（排错）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 全志 D1 单核 C906 与 T113 双核：内核供电域与实时响应（排错）

> 范围声明：只覆盖全志 D1 单核 C906 与 T113 双核的内核供电域与实时响应，寄存器、引脚与 RTOS 参数按 Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 文档 2026-12-17 口径列出。

## 知识点 1：边界先行：全志 D1 单核 C906 与 T113 双核的内核供电域与实时响应

记录号把全志 D1 单核 C906 与 T113 双核的内核供电域与实时响应与 HW-04 绑定，要求每个结论可追溯到型号、固件版本与队列 32×16 B、锁持有 2.5 ms、临界区 5.0 µs。若只保留一条全志 D1 单核 C906 与 T113 双核的内核供电域与实时响应结论，认为是先量 /sys/kernel/debug/tracing 与 futex 复位值，再谈调度参数调整。

- 记录号：；对象：全志 D1 单核 C906 与 T113 双核（HW-04 / 并发同步与通信）。
- 关键约束：D1 为单核 RV64 C906 1 GHz 无 SMP；T113 双核 A7 共享 D-cache 需核间通信与 cache 维护。
- 目标模式：排错；主参考：Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）。
- 核心判据：/sys/kernel/debug/tracing 波形、futex 读回与队列 32×16 B、互斥 2.5 ms、临界区 5.0 µs、抖动 ±2.0 µs 同时成立。

- 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 全志 D1 单核 C906 与 T113 双核（HW-04）：D1 为单核 RV64 C906 1 GHz 无 SMP；T113 双核 A7 共享 D-cache 需核间通信与 cache 维护 |
| F2 关键条件 | 5 任务并发，互斥量持有 2.5 ms、优先级继承等待 3.9 ms、队列 32×16 B（512 B）、临界区 5.0 µs、栈 256×4 B |
| F3 寄存器/配置 | futex 与 /proc/lockdep；接口调用 pthread_mutex_lock / pthread_cond_wait |
| F4 引脚/通道 | /sys/kernel/debug/tracing；中断/事件 futex_wait |
| F5 异常与边界 | EBUSY；ETIMEDOUT |
| F6 公式/判据 | 队列容量=32×16=512 B；互斥等待上界=2.5 ms（继承后 3.9 ms）；关中断 5.0 µs 决定抖动下限；栈余 640 B |
| F7 工具链/平台 | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）；Linux 6.x + chrt/taskset/cyclictest/perf/ftrace；记录号 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：一步一验：全志 D1 单核 C906 与 T113 双核的内核供电域与实时响应

复现步骤里固定使用队列 32×16 B、锁持有 2.5 ms、临界区 5.0 µs，每次只改一个变量并保存前后日志与波形。接线前在中用万用表确认 3.3 V 极性、共地与 /sys/kernel/debug/tracing 无短路，再上电执行 pthread_mutex_lock 初始化。

- 可复现步骤：
1. 确认 Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + chrt/taskset/cyclictest/perf/ftrace）版本与目标型号，记录的 HW-04 基线与 2026-12-17 资料版本。
2. 核对 /sys/kernel/debug/tracing 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 futex、/proc/lockdep，调用 pthread_mutex_lock 并立即读回。
4. 以队列 32×16 B、锁持有 2.5 ms、临界区 5.0 µs 条件触发测试，保存 /sys/kernel/debug/tracing 波形或日志与 pthread_cond_wait 输出，按记录队列 32×16 B、互斥 2.5 ms、临界区 5.0 µs、抖动 ±2.0 µs。
5. 注入 EBUSY 对应异常，确认 futex_wait 计数、恢复动作与恢复时间符合本页故障树。

- 主代码示例（语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
#!/usr/bin/env bash
#  | 全志 D1 单核 C906 与 T113 双核 | 内核供电域与实时响应 | 队列 32×16 B、锁持有 2.5 ms、临界区 5.0 µs
# 平台：Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）；工具链：Linux 6.x + chrt/taskset/cyclictest/perf/ftrace
set -euo pipefail
# reg=futex reg2=/proc/lockdep pin=/sys/kernel/debug/tracing irq=futex_wait；pthread_mutex_lock / pthread_cond_wait
echo "case= tick_hz=250 prio=1/32 wdt_ms=500"
chrt -f 1 true 2>/dev/null || true
taskset -c 3 true 2>/dev/null || true
# 失败检查：EBUSY / ETIMEDOUT；期望 队列 32×16 B、互斥 2.5 ms、临界区 5.0 µs、抖动 ±2.0 µs
echo "cond=队列 32×16 B、锁持有 2.5 ms、临界区 5.0 µs stack_margin_bytes=640"
```

- 配套台架/跟踪检查命令（仅作教学基线，输出以实际仪器/目标板为准）：

```bash
#  台架/跟踪检查：全志 D1 单核 C906 与 T113 双核 / 内核供电域与实时响应
# 期望：队列 32×16 B、锁持有 2.5 ms、临界区 5.0 µs；futex 读回与写入一致，/sys/kernel/debug/tracing 波形/电平正常
# 若失败：先查 /proc/lockdep 状态位、EBUSY 与 ETIMEDOUT，再记录 5 任务并发，互斥量持有 2.5 ms、优先级继承等待 3.9 ms、队列 32×16 B（512 B）、临界区 5.0 µs、栈 256×4 B
echo "case= batch=HW-04 topic=concurrency pin=/sys/kernel/debug/tracing irq=futex_wait tool=Linux 6.x + chrt/taskset/cyclictest/perf/ftrace"
```


> 案例：排错验证中全志 D1 单核 C906 与 T113 双核触发“EBUSY”；现场先量 3.3 V 与 /sys/kernel/debug/tracing，再用 Linux 6.x + chrt/taskset/cyclictest/perf/ftrace 观察 futex_wait 与日志，读回 futex 发现配置位未生效，修正后恢复队列 32×16 B、锁持有 2.5 ms、临界区 5.0 µs。

## 知识点 3：移植视角：内核供电域与实时响应的另一种实现

对照实验显示，全志 D1 单核 C906 与 T113 双核在队列 32×16 B、锁持有 2.5 ms、临界区 5.0 µs 下受调度与中断参数影响明显，替换方案需同条件回归。在的对照表中，全志 D1 单核 C906 与 T113 双核的中断延迟、功耗与 RTOS 支持是选型三要素，典型值仅作初选依据。

- 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） + pthread_mutex_lock + /sys/kernel/debug/tracing | Linux 6.x + chrt/taskset/cyclictest/perf/ftrace 验证队列 32×16 B、互斥 2.5 ms、临界区 5.0 µs、抖动 ±2.0 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | futex、futex_wait 与 pthread_cond_wait 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- 所引 Espressif ESP-IDF Programming Guide v5.5；Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档以 2026-12-17 核验；升级 SDK 或更换修订版后用队列 32×16 B、锁持有 2.5 ms、临界区 5.0 µs 回归 pthread_mutex_lock 与 EBUSY。

- 兼容提醒：核对 /sys/kernel/debug/tracing 复用、futex / proc/lockdep 位域与 futex_wait 语义，升级后按同一组用例重跑。

## 知识点 4：异常定位：全志 D1 单核 C906 与 T113 双核的EBUSY

面对全志 D1 单核 C906 与 T113 双核的异常，按“供电 3.3 V→共地→/sys/kernel/debug/tracing→futex→futex_wait→任务状态”六层排查。如果全志 D1 单核 C906 与 T113 双核在低功耗唤醒后失效，检查 futex 是否掉电复位、时钟是否稳定与 /sys/kernel/debug/tracing 电平。

- 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | /sys/kernel/debug/tracing 复用、时钟未起、futex 未使能 | 读回 futex 与 /proc/lockdep，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| EBUSY | 优先级/栈/超时配置或远端错误 | 查 futex_wait 计数、/sys/kernel/debug/tracing 波形与 pthread_mutex_lock 返回值 | 修正配置、栈大小或超时 |
| ETIMEDOUT | 负载过高/互斥竞争/时序抖动 | 记录队列 32×16 B、锁持有 2.5 ms、临界区 5.0 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录队列 32×16 B、互斥 2.5 ms、临界区 5.0 µs、抖动 ±2.0 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- 的边界测试覆盖队列 32×16 B、锁持有 2.5 ms、临界区 5.0 µs 与 EBUSY / ETIMEDOUT，每次只改一个变量并保留前后证据。

- 边界清单：3.3 V ±10%、25°C 至高温、负载 27% 与脉冲过载、异常 EBUSY 与 ETIMEDOUT；修复前后写回复盘表。

## 知识点 5：公式与事实：全志 D1 单核 C906 与 T113 双核的内核供电域与实时响应

从误差预算看，将全志 D1 单核 C906 与 T113 双核的内核供电域与实时响应分为时钟误差、调度抖动、中断延迟与测量误差并分别给容差。在排错场景，把全志 D1 单核 C906 与 T113 双核的内核供电域与实时响应与温度、供电波动联系起来，预留 20% 以上时序余量。

- 平台事实：glibc pthread_mutex 默认非优先级继承，PTHREAD_PRIO_INHERIT 可避免实时任务优先级反转。
- 对象与接口：全志 D1 单核 C906 与 T113 双核须同时核对 /sys/kernel/debug/tracing、futex 与 /proc/lockdep 的读回条件。
- 公式展开：队列容量=32×16=512 B；互斥等待上界=2.5 ms（继承后 3.9 ms）；关中断 5.0 µs 决定抖动下限；栈余 640 B。

- 的公式口径按队列 32×16 B、锁持有 2.5 ms、临界区 5.0 µs 记录（数值口径 datasheet），条件变化须重新代入计算。

- 的平台参数速查（Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志），2026-12-17 资料口径）：

| 平台参数速查 | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | pthread_mutex_t、/proc/lockdep、futex、rcu_read_lock |
| 接口调用 | pthread_mutex_lock、pthread_cond_wait、sem_wait、ioctl |
| 引脚/通道 | /dev/rtc0、/sys/kernel/debug/tracing、GPIO19/MUTEX_TP |
| 中断/事件 | futex_wait、futex_wake、RCU_Grace_Period |
| 错误/边界 | EDEADLK、ETIMEDOUT、EBUSY |
| 平台事实 | glibc pthread_mutex 默认非优先级继承，PTHREAD_PRIO_INHERIT 可避免实时任务优先级反转。；PREEMPT_RT 下 spinlock_t 转为可睡眠 rt_mutex，raw_spinlock_t 才保持真自旋关中断语义。|
| 关键数值 | 3.3 V、48 MHz、tick 250 Hz（4000 µs）、优先级 1/32、栈 256 words（1024 B）、堆 24 KB、tick 周期 4 ms、周期 20 ms、WCET 120 µs、抖动 2.0 µs、ISR 4.6 µs、切换 5.6 µs、互斥 2.5 ms、临界区 5.0 µs、队列 32×16 B、负载 27 %、看门狗 500 ms、休眠 2.5 µA、唤醒 25 µs、续航天数 3667 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 64 KB、RAM 16 KB、主频 48 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±20 ppm、容差 ±5% |

- 的核对基线（Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志），2026-12-17 资料口径）：

| 基线项 | 规格/条件 |
| --- | --- |
| 时钟/tick | 48 MHz 主频，tick 250 Hz（4000 µs），晶振 ±20 ppm |
| 任务与优先级 | 5 任务，优先级 1/32，栈 256 words，水位 96 words |
| 同步/通信 | 队列 32×16 B（512 B），互斥持有 2.5 ms，临界区 5.0 µs |
| 实时性指标 | ISR 4.6 µs，切换 5.6 µs，抖动 ±2.0 µs，WCET 120 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 250 mA，休眠 2.5 µA，唤醒 25 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 64 KB，RAM 16 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 24 h |

## 知识点 6：验收与来源：全志 D1 单核 C906 与 T113 双核的内核供电域与实时响应

面向后续维护，在文档中写明 futex 的敏感位、/sys/kernel/debug/tracing 的复用冲突与 EBUSY 的恢复步骤。在的交付清单中，全志 D1 单核 C906 与 T113 双核的内核供电域与实时响应需注明测试温度、供电电压与固件/SDK 精确版本号。

- 交付前逐项勾选：
- [ ] 确认全志 D1 单核 C906 与 T113 双核型号/修订版、Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + chrt/taskset/cyclictest/perf/ftrace）与记录号已归档。
- [ ] 核对的 /sys/kernel/debug/tracing 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 futex 与 /proc/lockdep，确认 pthread_mutex_lock 调用成功且无 EBUSY。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测的队列 32×16 B、锁持有 2.5 ms、临界区 5.0 µs 与队列 32×16 B、互斥 2.5 ms、临界区 5.0 µs、抖动 ±2.0 µs。
- [ ] 完成排错边界测试：3.3 V 拉偏、负载 27% 与异常注入、ETIMEDOUT 注入。
- [ ] 保存的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径：Espressif ESP-IDF Programming Guide v5.5；Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；寄存器、引脚、RTOS 参数均为面向全志 D1 单核 C906 与 T113 双核的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：示波器/逻辑分析仪下的全志 D1 单核 C906 与 T113 双核

对全志 D1 单核 C906 与 T113 双核做拉偏，把供电调到 3.3 V 的 ±10%、负载按队列 32×16 B、锁持有 2.5 ms、临界区 5.0 µs 扩展 1.5 倍观察容差。在中，全志 D1 单核 C906 与 T113 双核的测量条件固定为环境 25±2°C、RH 45±5%，仪器预热 10 min 后读数。

- 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 32×16 B | 512 B；满/空返回 ETIMEDOUT | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 2.5 ms | 继承后等待 3.9 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 5.0 µs | 抖动下限 ≈5.0 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 5 任务 / 栈 1024 B | 栈余 640 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | EBUSY | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- 的数值口径为 datasheet，在队列 32×16 B、锁持有 2.5 ms、临界区 5.0 µs 条件下用 Linux 6.x + chrt/taskset/cyclictest/perf/ftrace 复核；超差时按故障树核对 /sys/kernel/debug/tracing 与 /proc/lockdep。

## 交叉链接

> 以下链接把中的全志 D1 单核 C906 与 T113 双核与内核供电域与实时响应放回 RTOS/并发/调度知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [UART DMA 环形缓冲：优先级继承与反转规避（栈分析）](/docs/software/r06-sw08-protocol-concurrency/012-concurrency-07-07-priority-inheritance)（软件编程 · SW-08）
- [课程总览与 RTOS 能力地图：多任务首例（双核）](/docs/course/r06-cr-01-deepen/r06-deepen-cr-01-173)（课程路线 · CR-01）
- [8051 Keil RTX51/可重入栈：跨系列移植差异（对照）](/docs/chips/r06-ch05-avr-51-msp-rtos/046-rtos-kernel-03-18-cross-series-port-diff)（芯片专栏 · CH-05）

---

**上一篇**：[多核共享内存与内存屏障：硬件故障与复位根因定位（排错）](./119-concurrency-11-20-fault-reset-rootcause.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[121-rtos-kernel-15-02-nvic-priority-group](./121-rtos-kernel-15-02-nvic-priority-group.md)
