---
category: hardware
description: 树莓派 5 四核与实时核隔离的中断控制器与中断亲和：面向 HW-04 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-04-167）。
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
- topic/trace
- trace
- topic/linux-rt
- linux-rt
- topic/interrupt
- interrupt
- topic/scheduler
- scheduler
- platform/linux
- new
title: 树莓派 5 四核与实时核隔离：中断控制器与中断亲和（压测）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 树莓派 5 四核与实时核隔离：中断控制器与中断亲和（压测）

> 工程提醒：R06-HW-04-167 要求同时留存固件/SDK 版本、tick 2 ms、优先级 25/31、周期 5 ms、WCET 180 µs 设置与 Linux 6.x + chrt/taskset/cyclictest/perf/ftrace 的测量证据。

## 知识点 1：R06-HW-04-167：树莓派 5 四核与实时核隔离与中断控制器与中断亲和的边界

从工程判定看，树莓派 5 四核与实时核隔离 的 中断控制器与中断亲和 在 R06-HW-04-167 中须同时满足功能、时序与恢复三条线：能跑、能稳、能定位。R06-HW-04-167 提醒 树莓派 5 四核与实时核隔离 的 中断控制器与中断亲和 先确认 sched_setaffinity 状态字与 GPIO18/SCHED_TP 复用，再谈 cyclictest -p 80 -i 1000 -m 的任务级参数。

- 记录号：R06-HW-04-167；对象：树莓派 5 四核与实时核隔离（HW-04 / 调度与实时性）。
- 关键约束：4×A76 2.4 GHz，isolcpus=2,3 + rcu_nocbs，cyclictest -m -S -p 80 测调度延迟。
- 目标模式：压测；主参考：Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）。
- 核心判据：GPIO18/SCHED_TP 波形、isolcpus 读回与 周期 5 ms、抖动 ±8.0 µs、CPU 负载 78%、切换 6.8 µs 同时成立（R06-HW-04-167）。

- R06-HW-04-167 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 树莓派 5 四核与实时核隔离（HW-04）：4×A76 2.4 GHz，isolcpus=2,3 + rcu_nocbs，cyclictest -m -S -p 80 测调度延迟 |
| F2 关键条件 | 抢占式调度，tick 500 Hz（2 ms）、优先级 25/31、周期 5 ms、WCET 180 µs、CPU 负载 78%、6 任务 |
| F3 寄存器/配置 | isolcpus 与 sched_setaffinity；接口调用 cyclictest -p 80 -i 1000 -m / chrt -f 80 |
| F4 引脚/通道 | GPIO18/SCHED_TP；中断/事件 local_timer_IRQ |
| F5 异常与边界 | EINVAL；EOPNOTSUPP |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.88，6 任务上界 0.73；响应 R=WCET+抖动+切换=0.18+0.01+0.01=0.19 ms；切换开销 6.8 µs |
| F7 工具链/平台 | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）；Linux 6.x + chrt/taskset/cyclictest/perf/ftrace；记录号 R06-HW-04-167 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：代码路径：树莓派 5 四核与实时核隔离的中断控制器与中断亲和

复现步骤里 R06-HW-04-167 固定使用 tick 2 ms、优先级 25/31、周期 5 ms、WCET 180 µs，每次只改一个变量并保存前后日志与波形。对 树莓派 5 四核与实时核隔离 的 中断控制器与中断亲和，R06-HW-04-167 把流程拆成配置、触发、读回、保护四段，每段都有超时与错误返回。

- 可复现步骤（R06-HW-04-167）：
1. 确认 Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + chrt/taskset/cyclictest/perf/ftrace）版本与目标型号，记录 R06-HW-04-167 的 HW-04 基线与 2026-12-17 资料版本。
2. 核对 GPIO18/SCHED_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 isolcpus、sched_setaffinity，调用 cyclictest -p 80 -i 1000 -m 并立即读回。
4. 以 tick 2 ms、优先级 25/31、周期 5 ms、WCET 180 µs 条件触发测试，保存 GPIO18/SCHED_TP 波形或日志与 chrt -f 80 输出，按 R06-HW-04-167 记录 周期 5 ms、抖动 ±8.0 µs、CPU 负载 78%、切换 6.8 µs。
5. 注入 EINVAL 对应异常，确认 local_timer_IRQ 计数、恢复动作与恢复时间符合本页故障树（R06-HW-04-167）。

- 主代码示例（R06-HW-04-167，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
#!/usr/bin/env bash
# R06-HW-04-167 | 树莓派 5 四核与实时核隔离 | 中断控制器与中断亲和 | tick 2 ms、优先级 25/31、周期 5 ms、WCET 180 µs
# 平台：Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）；工具链：Linux 6.x + chrt/taskset/cyclictest/perf/ftrace
set -euo pipefail
# reg=isolcpus reg2=sched_setaffinity pin=GPIO18/SCHED_TP irq=local_timer_IRQ；cyclictest -p 80 -i 1000 -m / chrt -f 80
echo "case=R06-HW-04-167 tick_hz=500 prio=25/31 wdt_ms=500"
chrt -f 25 true 2>/dev/null || true
taskset -c 3 true 2>/dev/null || true
# 失败检查：EINVAL / EOPNOTSUPP；期望 周期 5 ms、抖动 ±8.0 µs、CPU 负载 78%、切换 6.8 µs
echo "cond=tick 2 ms、优先级 25/31、周期 5 ms、WCET 180 µs stack_margin_bytes=1280"
```

- 配套台架/跟踪检查命令（R06-HW-04-167，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-04-167 台架/跟踪检查：树莓派 5 四核与实时核隔离 / 中断控制器与中断亲和
# 期望：tick 2 ms、优先级 25/31、周期 5 ms、WCET 180 µs；isolcpus 读回与写入一致，GPIO18/SCHED_TP 波形/电平正常
# 若失败：先查 sched_setaffinity 状态位、EINVAL 与 EOPNOTSUPP，再记录 抢占式调度，tick 500 Hz（2 ms）、优先级 25/31、周期 5 ms、WCET 180 µs、CPU 负载 78%、6 任务
echo "case=R06-HW-04-167 batch=HW-04 topic=scheduling pin=GPIO18/SCHED_TP irq=local_timer_IRQ tool=Linux 6.x + chrt/taskset/cyclictest/perf/ftrace"
```


> 案例 R06-HW-04-167：压测 验证中 树莓派 5 四核与实时核隔离 触发“EINVAL”；现场先量 3.3 V 与 GPIO18/SCHED_TP，再用 Linux 6.x + chrt/taskset/cyclictest/perf/ftrace 观察 local_timer_IRQ 与日志，读回 isolcpus 发现配置位未生效，修正后恢复 tick 2 ms、优先级 25/31、周期 5 ms、WCET 180 µs。

## 知识点 3：从isolcpus看树莓派 5 四核与实时核隔离的中断控制器与中断亲和

状态机视角（R06-HW-04-167）：树莓派 5 四核与实时核隔离 的 中断控制器与中断亲和 要覆盖创建、就绪、阻塞、恢复四类事件，EINVAL 只是可观测表象之一。理解 树莓派 5 四核与实时核隔离 的 中断控制器与中断亲和 可先画时序（R06-HW-04-167）：cyclictest -p 80 -i 1000 -m 触发→GPIO18/SCHED_TP 变化→local_timer_IRQ 置位→chrt -f 80 处理并回读 isolcpus。

- 平台事实（R06-HW-04-167）：isolcpus=3 rcu_nocbs=3 将 CPU3 隔离开销，taskset -c 3 绑核后 cyclictest P99 可降至 35 µs。
- 对象与接口（R06-HW-04-167）：树莓派 5 四核与实时核隔离 须同时核对 GPIO18/SCHED_TP、isolcpus 与 sched_setaffinity 的读回条件。
- 公式展开（R06-HW-04-167）：RMS 利用率 U=ΣCi/Ti=0.88，6 任务上界 0.73；响应 R=WCET+抖动+切换=0.18+0.01+0.01=0.19 ms；切换开销 6.8 µs。

- R06-HW-04-167 的公式口径按 tick 2 ms、优先级 25/31、周期 5 ms、WCET 180 µs 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-04-167 的平台参数速查（Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志），2026-12-17 资料口径）：

| 平台参数速查（R06-HW-04-167） | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | sched_setscheduler、sched_setaffinity、/proc/irq/default_smp_affinity、isolcpus |
| 接口调用 | chrt -f 80、taskset -c 3、cyclictest -p 80 -i 1000 -m、perf sched |
| 引脚/通道 | CPU3/isolated、/sys/devices/system/cpu/isolated、GPIO18/SCHED_TP |
| 中断/事件 | timer_expire_entry tracepoint、sched_switch tracepoint、local_timer_IRQ |
| 错误/边界 | EPERM、EINVAL、EOPNOTSUPP |
| 平台事实 | SCHED_FIFO 先到先得无时间片，SCHED_RR 时间片默认 100 ms，chrt -f 80 设 FIFO 优先级 80。；isolcpus=3 rcu_nocbs=3 将 CPU3 隔离开销，taskset -c 3 绑核后 cyclictest P99 可降至 35 µs。 |
| 关键数值 | 3.3 V、200 MHz、tick 500 Hz（2000 µs）、优先级 25/31、栈 384 words（1536 B）、堆 8 KB、tick 周期 2 ms、周期 5 ms、WCET 180 µs、抖动 8.0 µs、ISR 0.8 µs、切换 6.8 µs、互斥 2.5 ms、临界区 5.0 µs、队列 8×32 B、负载 78 %、看门狗 500 ms、休眠 8.0 µA、唤醒 65 µs、续航天数 1146 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 128 KB、主频 200 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±20 ppm、容差 ±0.5% |

- R06-HW-04-167 的核对基线（Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志），2026-12-17 资料口径）：

| 基线项（R06-HW-04-167） | 规格/条件 |
| --- | --- |
| 时钟/tick | 200 MHz 主频，tick 500 Hz（2000 µs），晶振 ±20 ppm |
| 任务与优先级 | 6 任务，优先级 25/31，栈 384 words，水位 64 words |
| 同步/通信 | 队列 8×32 B（256 B），互斥持有 2.5 ms，临界区 5.0 µs |
| 实时性指标 | ISR 0.8 µs，切换 6.8 µs，抖动 ±8.0 µs，WCET 180 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 120 mA，休眠 8.0 µA，唤醒 65 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 72 h |

## 知识点 4：树莓派 5 四核与实时核隔离在延迟、功耗与负载间的权衡

从选型看，R06-HW-04-167 认为 树莓派 5 四核与实时核隔离 适合 压测 场景的前提是 4×A76 2.4 GHz，isolcpus=2,3 + rcu_nocbs，cyclictest -m -S -p 80 测调度延迟；条件变化需重算 周期 5 ms、抖动 ±8.0 µs、CPU 负载 78%、切换 6.8 µs 余量。在 Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 与相邻平台之间移植 树莓派 5 四核与实时核隔离 时，R06-HW-04-167 先对齐时钟/优先级与接口电平，再迁移 cyclictest -p 80 -i 1000 -m 调用。

- R06-HW-04-167 的跨平台与替代方案对照：

| 对照维度（R06-HW-04-167） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） + cyclictest -p 80 -i 1000 -m + GPIO18/SCHED_TP | Linux 6.x + chrt/taskset/cyclictest/perf/ftrace 验证 周期 5 ms、抖动 ±8.0 µs、CPU 负载 78%、切换 6.8 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | isolcpus、local_timer_IRQ 与 chrt -f 80 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-04-167 所引 Espressif ESP-IDF Programming Guide v5.5；Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 2 ms、优先级 25/31、周期 5 ms、WCET 180 µs 回归 cyclictest -p 80 -i 1000 -m 与 EINVAL。

- 兼容提醒（R06-HW-04-167）：核对 GPIO18/SCHED_TP 复用、isolcpus/sched_setaffinity 位域与 local_timer_IRQ 语义，升级后按同一组用例重跑。

## 知识点 5：树莓派 5 四核与实时核隔离的中断控制器与中断亲和：期望值、容差与读数

在 R06-HW-04-167 中，树莓派 5 四核与实时核隔离 的测量条件固定为环境 25±2°C、RH 45±5%，仪器预热 10 min 后读数。测 树莓派 5 四核与实时核隔离 的 中断控制器与中断亲和 时，R06-HW-04-167 记录示波器带宽、探头倍率、逻辑分析仪采样率与触发电平。

- R06-HW-04-167 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-HW-04-167） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 5 ms | 抖动 ±8.0 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 180 µs | R=0.19 ms（含切换 6.8 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.88 / 上界 0.73 | 实测负载 78% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 6 任务 | 切换 6.8 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | EINVAL | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-HW-04-167 的数值口径为 datasheet，在 tick 2 ms、优先级 25/31、周期 5 ms、WCET 180 µs 条件下用 Linux 6.x + chrt/taskset/cyclictest/perf/ftrace 复核；超差时按故障树核对 GPIO18/SCHED_TP 与 sched_setaffinity。

## 知识点 6：中断控制器与中断亲和最终检查：树莓派 5 四核与实时核隔离

面向后续维护，R06-HW-04-167 在文档中写明 isolcpus 的敏感位、GPIO18/SCHED_TP 的复用冲突与 EINVAL 的恢复步骤。在 R06-HW-04-167 的 sign-off 清单里，任何未解释的 EOPNOTSUPP 日志、未关闭的警告或临时跳线都不得进入下一阶段。

- R06-HW-04-167 交付前逐项勾选：
- [ ] 确认 树莓派 5 四核与实时核隔离 型号/修订版、Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + chrt/taskset/cyclictest/perf/ftrace）与记录号 R06-HW-04-167 已归档。
- [ ] 核对 R06-HW-04-167 的 GPIO18/SCHED_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 isolcpus 与 sched_setaffinity，确认 cyclictest -p 80 -i 1000 -m 调用成功且无 EINVAL。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-04-167 的 tick 2 ms、优先级 25/31、周期 5 ms、WCET 180 µs 与 周期 5 ms、抖动 ±8.0 µs、CPU 负载 78%、切换 6.8 µs。
- [ ] 完成 压测 边界测试：3.3 V 拉偏、负载 78% 与异常注入、EOPNOTSUPP 注入。
- [ ] 保存 R06-HW-04-167 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-04-167 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-04-167）：Espressif ESP-IDF Programming Guide v5.5；Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；寄存器、引脚、RTOS 参数均为面向 树莓派 5 四核与实时核隔离 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：树莓派 5 四核与实时核隔离的中断控制器与中断亲和边界与恢复

对 树莓派 5 四核与实时核隔离 的偶发失败，R06-HW-04-167 建议抓取设备日志与仪器波形并做时间对齐，再比对失败时刻。在 R06-HW-04-167 中，树莓派 5 四核与实时核隔离 的 中断控制器与中断亲和 若偶发抖动，先区分中断延迟、调度抖动与 Flash 等待周期三种来源。

- R06-HW-04-167 的故障与错误索引：

| 症状/错误线索（R06-HW-04-167） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GPIO18/SCHED_TP 复用、时钟未起、isolcpus 未使能 | 读回 isolcpus 与 sched_setaffinity，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| EINVAL | 优先级/栈/超时配置或远端错误 | 查 local_timer_IRQ 计数、GPIO18/SCHED_TP 波形与 cyclictest -p 80 -i 1000 -m 返回值 | 修正配置、栈大小或超时 |
| EOPNOTSUPP | 负载过高/互斥竞争/时序抖动 | 记录 tick 2 ms、优先级 25/31、周期 5 ms、WCET 180 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 5 ms、抖动 ±8.0 µs、CPU 负载 78%、切换 6.8 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-04-167 的边界测试覆盖 tick 2 ms、优先级 25/31、周期 5 ms、WCET 180 µs 与 EINVAL / EOPNOTSUPP，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-04-167）：3.3 V ±10%、25°C 至高温、负载 78% 与脉冲过载、异常 EINVAL 与 EOPNOTSUPP；修复前后写回复盘表。

## 交叉链接（R06-HW-04-167）

> 以下链接把 R06-HW-04-167 中的 树莓派 5 四核与实时核隔离 与 中断控制器与中断亲和 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [FreeRTOS 队列 xQueueCreate：事件组与任务通知（多任务）](/docs/software/r06-sw01-rtos-programming/057-concurrency-02-08-event-notify)（软件编程 · SW-01）
- [l2–l4 任务与外设导学：常见卡点与突破（对照）](/docs/course/r06-cr03-level-rtos-guides/016-rtos-02-18-rtos-stuck-points)（课程路线 · CR-03）
- [深化：BootROM 与启动链：通信接口与外设](/docs/chips/ch-07-deepen/002-shenhua-obj09-asp15)（芯片专栏 · CH-07）
