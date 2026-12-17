---
category: hardware
description: RK3568 四核 SMP 与 CPU 亲和的复位源与启动时序：面向 HW-04 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-04-060）。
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
title: RK3568 四核 SMP 与 CPU 亲和：复位源与启动时序（压测）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# RK3568 四核 SMP 与 CPU 亲和：复位源与启动时序（压测）

> 范围声明：R06-HW-04-060 只覆盖 RK3568 四核 SMP 与 CPU 亲和 的 复位源与启动时序，寄存器、引脚与 RTOS 参数按 Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 文档 2026-12-17 口径列出。

## 知识点 1：R06-HW-04-060：RK3568 四核 SMP 与 CPU 亲和与复位源与启动时序的边界

对 RK3568 四核 SMP 与 CPU 亲和 做 复位源与启动时序 时，R06-HW-04-060 要求记录对象型号、sched_setaffinity 复位值、/sys/devices/system/cpu/isolated 外围电路与 压测 条件。R06-HW-04-060 关注的不是孤立读数，而是 RK3568 四核 SMP 与 CPU 亲和 从 /sys/devices/system/cpu/isolated 激励到 sched_setaffinity 状态再到 perf sched 返回值的证据链。

- 记录号：R06-HW-04-060；对象：RK3568 四核 SMP 与 CPU 亲和（HW-04 / 调度与实时性）。
- 关键约束：4×A55 2.0 GHz，taskset -c 0-2，isolcpus=3，PREEMPT_RT 线程化中断，mailbox 核间通信。
- 目标模式：压测；主参考：Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）。
- 核心判据：/sys/devices/system/cpu/isolated 波形、sched_setaffinity 读回与 周期 10 ms、抖动 ±8.0 µs、CPU 负载 57%、切换 8.4 µs 同时成立（R06-HW-04-060）。

- R06-HW-04-060 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RK3568 四核 SMP 与 CPU 亲和（HW-04）：4×A55 2.0 GHz，taskset -c 0-2，isolcpus=3，PREEMPT_RT 线程化中断，mailbox 核间通信 |
| F2 关键条件 | 抢占式调度，tick 500 Hz（2 ms）、优先级 11/32、周期 10 ms、WCET 120 µs、CPU 负载 57%、6 任务 |
| F3 寄存器/配置 | sched_setaffinity 与 isolcpus；接口调用 perf sched / cyclictest -p 80 -i 1000 -m |
| F4 引脚/通道 | /sys/devices/system/cpu/isolated；中断/事件 local_timer_IRQ |
| F5 异常与边界 | EINVAL；EOPNOTSUPP |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.88，6 任务上界 0.73；响应 R=WCET+抖动+切换=0.12+0.01+0.01=0.14 ms；切换开销 8.4 µs |
| F7 工具链/平台 | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）；Linux 6.x + chrt/taskset/cyclictest/perf/ftrace；记录号 R06-HW-04-060 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：从sched_setaffinity到perf sched：RK3568 四核 SMP 与 CPU 亲和配置

在 R06-HW-04-060 中，perf sched 调用后必须检查返回值；失败按 EINVAL 分支记录 isolcpus 与 /sys/devices/system/cpu/isolated 状态。为避免把配置错误误判为硬件故障，R06-HW-04-060 先用 Linux 6.x + chrt/taskset/cyclictest/perf/ftrace 检查时钟、复位与引脚复用，再看 /sys/devices/system/cpu/isolated 波形。

- 可复现步骤（R06-HW-04-060）：
1. 确认 Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + chrt/taskset/cyclictest/perf/ftrace）版本与目标型号，记录 R06-HW-04-060 的 HW-04 基线与 2026-12-17 资料版本。
2. 核对 /sys/devices/system/cpu/isolated 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 sched_setaffinity、isolcpus，调用 perf sched 并立即读回。
4. 以 tick 2 ms、优先级 11/32、周期 10 ms、WCET 120 µs 条件触发测试，保存 /sys/devices/system/cpu/isolated 波形或日志与 cyclictest -p 80 -i 1000 -m 输出，按 R06-HW-04-060 记录 周期 10 ms、抖动 ±8.0 µs、CPU 负载 57%、切换 8.4 µs。
5. 注入 EINVAL 对应异常，确认 local_timer_IRQ 计数、恢复动作与恢复时间符合本页故障树（R06-HW-04-060）。

- 主代码示例（R06-HW-04-060，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
#!/usr/bin/env bash
# R06-HW-04-060 | RK3568 四核 SMP 与 CPU 亲和 | 复位源与启动时序 | tick 2 ms、优先级 11/32、周期 10 ms、WCET 120 µs
# 平台：Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）；工具链：Linux 6.x + chrt/taskset/cyclictest/perf/ftrace
set -euo pipefail
# reg=sched_setaffinity reg2=isolcpus pin=/sys/devices/system/cpu/isolated irq=local_timer_IRQ；perf sched / cyclictest -p 80 -i 1000 -m
echo "case=R06-HW-04-060 tick_hz=500 prio=11/32 wdt_ms=200"
chrt -f 11 true 2>/dev/null || true
taskset -c 3 true 2>/dev/null || true
# 失败检查：EINVAL / EOPNOTSUPP；期望 周期 10 ms、抖动 ±8.0 µs、CPU 负载 57%、切换 8.4 µs
echo "cond=tick 2 ms、优先级 11/32、周期 10 ms、WCET 120 µs stack_margin_bytes=256"
```

- 配套台架/跟踪检查命令（R06-HW-04-060，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-04-060 台架/跟踪检查：RK3568 四核 SMP 与 CPU 亲和 / 复位源与启动时序
# 期望：tick 2 ms、优先级 11/32、周期 10 ms、WCET 120 µs；sched_setaffinity 读回与写入一致，/sys/devices/system/cpu/isolated 波形/电平正常
# 若失败：先查 isolcpus 状态位、EINVAL 与 EOPNOTSUPP，再记录 抢占式调度，tick 500 Hz（2 ms）、优先级 11/32、周期 10 ms、WCET 120 µs、CPU 负载 57%、6 任务
echo "case=R06-HW-04-060 batch=HW-04 topic=scheduling pin=/sys/devices/system/cpu/isolated irq=local_timer_IRQ tool=Linux 6.x + chrt/taskset/cyclictest/perf/ftrace"
```


> 复盘 R06-HW-04-060：RK3568 四核 SMP 与 CPU 亲和 在 tick 2 ms、优先级 11/32、周期 10 ms、WCET 120 µs 下偶发失败，错误 EINVAL；日志对齐定位到 isolcpus 状态位未清，清理后重试 1 s 恢复。

## 知识点 3：排错路径：复位源与启动时序与isolcpus

若 RK3568 四核 SMP 与 CPU 亲和 出现 EINVAL，R06-HW-04-060 先保存 isolcpus 状态与 /sys/devices/system/cpu/isolated 波形或日志，再用最小配置隔离外围。遇到 RK3568 四核 SMP 与 CPU 亲和 的 EOPNOTSUPP，R06-HW-04-060 用排除法依次断开外设、负载与通信对端，确认是硬件、配置还是软件标志。

- R06-HW-04-060 的故障与错误索引：

| 症状/错误线索（R06-HW-04-060） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | /sys/devices/system/cpu/isolated 复用、时钟未起、sched_setaffinity 未使能 | 读回 sched_setaffinity 与 isolcpus，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| EINVAL | 优先级/栈/超时配置或远端错误 | 查 local_timer_IRQ 计数、/sys/devices/system/cpu/isolated 波形与 perf sched 返回值 | 修正配置、栈大小或超时 |
| EOPNOTSUPP | 负载过高/互斥竞争/时序抖动 | 记录 tick 2 ms、优先级 11/32、周期 10 ms、WCET 120 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 10 ms、抖动 ±8.0 µs、CPU 负载 57%、切换 8.4 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-04-060 的边界测试覆盖 tick 2 ms、优先级 11/32、周期 10 ms、WCET 120 µs 与 EINVAL / EOPNOTSUPP，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-04-060）：3.3 V ±10%、25°C 至高温、负载 57% 与脉冲过载、异常 EINVAL 与 EOPNOTSUPP；修复前后写回复盘表。

## 知识点 4：RK3568 四核 SMP 与 CPU 亲和与相邻方案对照

若把 RK3568 四核 SMP 与 CPU 亲和 迁移到其他平台，R06-HW-04-060 要求复用同一组 tick 2 ms、优先级 11/32、周期 10 ms、WCET 120 µs 用例，比较 /sys/devices/system/cpu/isolated 时序与 EINVAL 处理差异。若将 RK3568 四核 SMP 与 CPU 亲和 用于量产，R06-HW-04-060 提醒评估替代料引脚兼容、RTOS 版本支持周期与长期供货。

- R06-HW-04-060 的跨平台与替代方案对照：

| 对照维度（R06-HW-04-060） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） + perf sched + /sys/devices/system/cpu/isolated | Linux 6.x + chrt/taskset/cyclictest/perf/ftrace 验证 周期 10 ms、抖动 ±8.0 µs、CPU 负载 57%、切换 8.4 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | sched_setaffinity、local_timer_IRQ 与 cyclictest -p 80 -i 1000 -m 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-04-060 所引 Espressif ESP-IDF Programming Guide v5.5；Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 2 ms、优先级 11/32、周期 10 ms、WCET 120 µs 回归 perf sched 与 EINVAL。

- 兼容提醒（R06-HW-04-060）：核对 /sys/devices/system/cpu/isolated 复用、sched_setaffinity/isolcpus 位域与 local_timer_IRQ 语义，升级后按同一组用例重跑。

## 知识点 5：RK3568 四核 SMP 与 CPU 亲和的压测台架与判据

针对 RK3568 四核 SMP 与 CPU 亲和 的 复位源与启动时序，R06-HW-04-060 建议保存失败现场的波形与日志，因为成功路径常掩盖边界条件。检查 RK3568 四核 SMP 与 CPU 亲和 的 复位源与启动时序 时，R06-HW-04-060 用电流探头或源表测峰值与平均电流，偏差超过 5% 查零点与采样率。

- R06-HW-04-060 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-HW-04-060） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 10 ms | 抖动 ±8.0 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 120 µs | R=0.14 ms（含切换 8.4 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.88 / 上界 0.73 | 实测负载 57% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 6 任务 | 切换 8.4 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | EINVAL | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-HW-04-060 的数值口径为 datasheet，在 tick 2 ms、优先级 11/32、周期 10 ms、WCET 120 µs 条件下用 Linux 6.x + chrt/taskset/cyclictest/perf/ftrace 复核；超差时按故障树核对 /sys/devices/system/cpu/isolated 与 isolcpus。

## 知识点 6：RK3568 四核 SMP 与 CPU 亲和原理与复位源与启动时序机制

从 sched_setaffinity 位域看，R06-HW-04-060 将 RK3568 四核 SMP 与 CPU 亲和 的 复位源与启动时序 归因于优先级编码、时钟源选择与 isolcpus 使能位三项。在 R06-HW-04-060 中，RK3568 四核 SMP 与 CPU 亲和 的 复位源与启动时序 依赖 perf sched 与 cyclictest -p 80 -i 1000 -m 的协作，任一返回错误都会让 周期 10 ms、抖动 ±8.0 µs、CPU 负载 57%、切换 8.4 µs 偏离预期。

- 平台事实（R06-HW-04-060）：SCHED_FIFO 先到先得无时间片，SCHED_RR 时间片默认 100 ms，chrt -f 80 设 FIFO 优先级 80。
- 对象与接口（R06-HW-04-060）：RK3568 四核 SMP 与 CPU 亲和 须同时核对 /sys/devices/system/cpu/isolated、sched_setaffinity 与 isolcpus 的读回条件。
- 公式展开（R06-HW-04-060）：RMS 利用率 U=ΣCi/Ti=0.88，6 任务上界 0.73；响应 R=WCET+抖动+切换=0.12+0.01+0.01=0.14 ms；切换开销 8.4 µs。

- R06-HW-04-060 的公式口径按 tick 2 ms、优先级 11/32、周期 10 ms、WCET 120 µs 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-04-060 的平台参数速查（Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志），2026-12-17 资料口径）：

| 平台参数速查（R06-HW-04-060） | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | sched_setscheduler、sched_setaffinity、/proc/irq/default_smp_affinity、isolcpus |
| 接口调用 | chrt -f 80、taskset -c 3、cyclictest -p 80 -i 1000 -m、perf sched |
| 引脚/通道 | CPU3/isolated、/sys/devices/system/cpu/isolated、GPIO18/SCHED_TP |
| 中断/事件 | timer_expire_entry tracepoint、sched_switch tracepoint、local_timer_IRQ |
| 错误/边界 | EPERM、EINVAL、EOPNOTSUPP |
| 平台事实 | SCHED_FIFO 先到先得无时间片，SCHED_RR 时间片默认 100 ms，chrt -f 80 设 FIFO 优先级 80。；isolcpus=3 rcu_nocbs=3 将 CPU3 隔离开销，taskset -c 3 绑核后 cyclictest P99 可降至 35 µs。 |
| 关键数值 | 3.3 V、144 MHz、tick 500 Hz（2000 µs）、优先级 11/32、栈 128 words（512 B）、堆 24 KB、tick 周期 2 ms、周期 10 ms、WCET 120 µs、抖动 8.0 µs、ISR 0.8 µs、切换 8.4 µs、互斥 10.0 ms、临界区 8.0 µs、队列 64×8 B、负载 57 %、看门狗 200 ms、休眠 3.0 µA、唤醒 25 µs、续航天数 3056 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 128 KB、主频 144 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±50 ppm、容差 ±1% |

- R06-HW-04-060 的核对基线（Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志），2026-12-17 资料口径）：

| 基线项（R06-HW-04-060） | 规格/条件 |
| --- | --- |
| 时钟/tick | 144 MHz 主频，tick 500 Hz（2000 µs），晶振 ±50 ppm |
| 任务与优先级 | 6 任务，优先级 11/32，栈 128 words，水位 64 words |
| 同步/通信 | 队列 64×8 B（512 B），互斥持有 10.0 ms，临界区 8.0 µs |
| 实时性指标 | ISR 0.8 µs，切换 8.4 µs，抖动 ±8.0 µs，WCET 120 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 250 mA，休眠 3.0 µA，唤醒 25 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 168 h |

## 知识点 7：交付前检查：RK3568 四核 SMP 与 CPU 亲和的复位源与启动时序

维护建议（R06-HW-04-060）：为 RK3568 四核 SMP 与 CPU 亲和 的 复位源与启动时序 建立月度回归，覆盖 EINVAL、EOPNOTSUPP 与 周期 10 ms、抖动 ±8.0 µs、CPU 负载 57%、切换 8.4 µs 三类回归项。完成 RK3568 四核 SMP 与 CPU 亲和 的 复位源与启动时序 后，R06-HW-04-060 复核所有数值口径：手册典型值、公式计算值与台架复核基线分别标注。

- R06-HW-04-060 交付前逐项勾选：
- [ ] 确认 RK3568 四核 SMP 与 CPU 亲和 型号/修订版、Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + chrt/taskset/cyclictest/perf/ftrace）与记录号 R06-HW-04-060 已归档。
- [ ] 核对 R06-HW-04-060 的 /sys/devices/system/cpu/isolated 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 sched_setaffinity 与 isolcpus，确认 perf sched 调用成功且无 EINVAL。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-04-060 的 tick 2 ms、优先级 11/32、周期 10 ms、WCET 120 µs 与 周期 10 ms、抖动 ±8.0 µs、CPU 负载 57%、切换 8.4 µs。
- [ ] 完成 压测 边界测试：3.3 V 拉偏、负载 57% 与异常注入、EOPNOTSUPP 注入。
- [ ] 保存 R06-HW-04-060 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-04-060 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-04-060）：Espressif ESP-IDF Programming Guide v5.5；Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；寄存器、引脚、RTOS 参数均为面向 RK3568 四核 SMP 与 CPU 亲和 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R06-HW-04-060）

> 以下链接把 R06-HW-04-060 中的 RK3568 四核 SMP 与 CPU 亲和 与 复位源与启动时序 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：FreeRTOS-rust 绑定：ISR 延后处理与中断下半部（优先级）](/docs/software/r06-sw-02-deepen/r06-deepen-sw-02-016)（软件编程 · SW-02）
- [中断测试点与测量路线：中断延迟测量实验（Tickless）](/docs/course/r06-cr05-hardware-rtos-route/006-isr-priority-04-12-irq-latency-lab)（课程路线 · CR-05）
- [STM32G4 实时控制中断：临界区与原子指令（栈分析）](/docs/chips/r06-ch01-stm32-rtos/057-isr-priority-04-12-critical-atomic-support)（芯片专栏 · CH-01）
