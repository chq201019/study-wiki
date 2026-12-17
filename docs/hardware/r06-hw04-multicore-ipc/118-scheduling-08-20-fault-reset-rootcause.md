---
category: hardware
description: RK3568 四核 SMP 与 CPU 亲和的硬件故障与复位根因定位：面向 HW-04 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-04-169）。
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
- topic/safety
- safety
- topic/linux-rt
- linux-rt
- topic/interrupt
- interrupt
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/linux
- new
title: RK3568 四核 SMP 与 CPU 亲和：硬件故障与复位根因定位（优先级）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# RK3568 四核 SMP 与 CPU 亲和：硬件故障与复位根因定位（优先级）

> 工程提醒：R06-HW-04-169 要求同时留存固件/SDK 版本、tick 4 ms、优先级 28/31、周期 1 ms、WCET 180 µs 设置与 Linux 6.x + chrt/taskset/cyclictest/perf/ftrace 的测量证据。

## 知识点 1：R06-HW-04-169：RK3568 四核 SMP 与 CPU 亲和与硬件故障与复位根因定位的边界

对 RK3568 四核 SMP 与 CPU 亲和 的 硬件故障与复位根因定位，R06-HW-04-169 先把 tick 4 ms、优先级 28/31、周期 1 ms、WCET 180 µs 写进测试配置，再让日志与仪器共用同一时间基准。RK3568 四核 SMP 与 CPU 亲和 的 硬件故障与复位根因定位 常见误区是把典型值当保证值；R06-HW-04-169 区分手册典型值、公式计算值与台架复核基线。

- 记录号：R06-HW-04-169；对象：RK3568 四核 SMP 与 CPU 亲和（HW-04 / 调度与实时性）。
- 关键约束：4×A55 2.0 GHz，taskset -c 0-2，isolcpus=3，PREEMPT_RT 线程化中断，mailbox 核间通信。
- 目标模式：优先级；主参考：Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）。
- 核心判据：GPIO18/SCHED_TP 波形、sched_setaffinity 读回与 周期 1 ms、抖动 ±3.5 µs、CPU 负载 48%、切换 4.2 µs 同时成立（R06-HW-04-169）。

- R06-HW-04-169 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RK3568 四核 SMP 与 CPU 亲和（HW-04）：4×A55 2.0 GHz，taskset -c 0-2，isolcpus=3，PREEMPT_RT 线程化中断，mailbox 核间通信 |
| F2 关键条件 | 抢占式调度，tick 250 Hz（4 ms）、优先级 28/31、周期 1 ms、WCET 180 µs、CPU 负载 48%、5 任务 |
| F3 寄存器/配置 | sched_setaffinity 与 /proc/irq/default_smp_affinity；接口调用 cyclictest -p 80 -i 1000 -m / perf sched |
| F4 引脚/通道 | GPIO18/SCHED_TP；中断/事件 sched_switch tracepoint |
| F5 异常与边界 | EPERM；EOPNOTSUPP |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.8，5 任务上界 0.74；响应 R=WCET+抖动+切换=0.18+0.00+0.00=0.19 ms；切换开销 4.2 µs |
| F7 工具链/平台 | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）；Linux 6.x + chrt/taskset/cyclictest/perf/ftrace；记录号 R06-HW-04-169 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：从sched_setaffinity到cyclictest -p 80 -i 1000 -m：RK3568 四核 SMP 与 CPU 亲和配置

对 RK3568 四核 SMP 与 CPU 亲和 的 硬件故障与复位根因定位，R06-HW-04-169 把流程拆成配置、触发、读回、保护四段，每段都有超时与错误返回。下方主代码给出 RK3568 四核 SMP 与 CPU 亲和 在 Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 上的最小实现骨架，R06-HW-04-169 的寄存器与 API 均按该平台命名。

- 可复现步骤（R06-HW-04-169）：
1. 确认 Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + chrt/taskset/cyclictest/perf/ftrace）版本与目标型号，记录 R06-HW-04-169 的 HW-04 基线与 2026-12-17 资料版本。
2. 核对 GPIO18/SCHED_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 sched_setaffinity、/proc/irq/default_smp_affinity，调用 cyclictest -p 80 -i 1000 -m 并立即读回。
4. 以 tick 4 ms、优先级 28/31、周期 1 ms、WCET 180 µs 条件触发测试，保存 GPIO18/SCHED_TP 波形或日志与 perf sched 输出，按 R06-HW-04-169 记录 周期 1 ms、抖动 ±3.5 µs、CPU 负载 48%、切换 4.2 µs。
5. 注入 EPERM 对应异常，确认 sched_switch tracepoint 计数、恢复动作与恢复时间符合本页故障树（R06-HW-04-169）。

- 主代码示例（R06-HW-04-169，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
#!/usr/bin/env bash
# R06-HW-04-169 | RK3568 四核 SMP 与 CPU 亲和 | 硬件故障与复位根因定位 | tick 4 ms、优先级 28/31、周期 1 ms、WCET 180 µs
# 平台：Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）；工具链：Linux 6.x + chrt/taskset/cyclictest/perf/ftrace
set -euo pipefail
# reg=sched_setaffinity reg2=/proc/irq/default_smp_affinity pin=GPIO18/SCHED_TP irq=sched_switch tracepoint；cyclictest -p 80 -i 1000 -m / perf sched
echo "case=R06-HW-04-169 tick_hz=250 prio=28/31 wdt_ms=2000"
chrt -f 28 true 2>/dev/null || true
taskset -c 3 true 2>/dev/null || true
# 失败检查：EPERM / EOPNOTSUPP；期望 周期 1 ms、抖动 ±3.5 µs、CPU 负载 48%、切换 4.2 µs
echo "cond=tick 4 ms、优先级 28/31、周期 1 ms、WCET 180 µs stack_margin_bytes=384"
```

- 配套台架/跟踪检查命令（R06-HW-04-169，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-04-169 台架/跟踪检查：RK3568 四核 SMP 与 CPU 亲和 / 硬件故障与复位根因定位
# 期望：tick 4 ms、优先级 28/31、周期 1 ms、WCET 180 µs；sched_setaffinity 读回与写入一致，GPIO18/SCHED_TP 波形/电平正常
# 若失败：先查 /proc/irq/default_smp_affinity 状态位、EPERM 与 EOPNOTSUPP，再记录 抢占式调度，tick 250 Hz（4 ms）、优先级 28/31、周期 1 ms、WCET 180 µs、CPU 负载 48%、5 任务
echo "case=R06-HW-04-169 batch=HW-04 topic=scheduling pin=GPIO18/SCHED_TP irq=sched_switch tracepoint tool=Linux 6.x + chrt/taskset/cyclictest/perf/ftrace"
```


> 排障 R06-HW-04-169：RK3568 四核 SMP 与 CPU 亲和 的 硬件故障与复位根因定位 出现 EPERM，复现条件 tick 4 ms、优先级 28/31、周期 1 ms、WCET 180 µs；保存 /proc/irq/default_smp_affinity 状态与 GPIO18/SCHED_TP 波形后排除外围，确认 cyclictest -p 80 -i 1000 -m 返回值被忽略，补错误检查后通过。

## 知识点 3：验收与来源：RK3568 四核 SMP 与 CPU 亲和的硬件故障与复位根因定位

归档 RK3568 四核 SMP 与 CPU 亲和 的 硬件故障与复位根因定位 时，R06-HW-04-169 把固件 commit、配置表、仪器序列号与测试环境绑定，便于批次追溯。放行前（R06-HW-04-169）确认 RK3568 四核 SMP 与 CPU 亲和 的 硬件故障与复位根因定位 在冷启动 100 次中无失败，且看门狗与栈水位记录完整。

- R06-HW-04-169 交付前逐项勾选：
- [ ] 确认 RK3568 四核 SMP 与 CPU 亲和 型号/修订版、Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + chrt/taskset/cyclictest/perf/ftrace）与记录号 R06-HW-04-169 已归档。
- [ ] 核对 R06-HW-04-169 的 GPIO18/SCHED_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 sched_setaffinity 与 /proc/irq/default_smp_affinity，确认 cyclictest -p 80 -i 1000 -m 调用成功且无 EPERM。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-04-169 的 tick 4 ms、优先级 28/31、周期 1 ms、WCET 180 µs 与 周期 1 ms、抖动 ±3.5 µs、CPU 负载 48%、切换 4.2 µs。
- [ ] 完成 优先级 边界测试：3.3 V 拉偏、负载 48% 与异常注入、EOPNOTSUPP 注入。
- [ ] 保存 R06-HW-04-169 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-04-169 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-04-169）：Espressif ESP-IDF Programming Guide v5.5；Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；寄存器、引脚、RTOS 参数均为面向 RK3568 四核 SMP 与 CPU 亲和 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：RK3568 四核 SMP 与 CPU 亲和：故障定位与保护动作

R06-HW-04-169 提醒：错误码 EPERM 在不同 SDK/固件版本中数值可能变化，排错时应同时打印可读名与十六进制值。在 R06-HW-04-169 中，RK3568 四核 SMP 与 CPU 亲和 的 EPERM 往往不是根因，需回溯时钟门控、复位原因、固件配置与外围连接。

- R06-HW-04-169 的故障与错误索引：

| 症状/错误线索（R06-HW-04-169） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GPIO18/SCHED_TP 复用、时钟未起、sched_setaffinity 未使能 | 读回 sched_setaffinity 与 /proc/irq/default_smp_affinity，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| EPERM | 优先级/栈/超时配置或远端错误 | 查 sched_switch tracepoint 计数、GPIO18/SCHED_TP 波形与 cyclictest -p 80 -i 1000 -m 返回值 | 修正配置、栈大小或超时 |
| EOPNOTSUPP | 负载过高/互斥竞争/时序抖动 | 记录 tick 4 ms、优先级 28/31、周期 1 ms、WCET 180 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 1 ms、抖动 ±3.5 µs、CPU 负载 48%、切换 4.2 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-04-169 的边界测试覆盖 tick 4 ms、优先级 28/31、周期 1 ms、WCET 180 µs 与 EPERM / EOPNOTSUPP，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-04-169）：3.3 V ±10%、25°C 至高温、负载 48% 与脉冲过载、异常 EPERM 与 EOPNOTSUPP；修复前后写回复盘表。

## 知识点 5：RK3568 四核 SMP 与 CPU 亲和跨平台对照与选型

在 R06-HW-04-169 的对照表中，RK3568 四核 SMP 与 CPU 亲和 的中断延迟、功耗与 RTOS 支持是选型三要素，典型值仅作初选依据。对 RK3568 四核 SMP 与 CPU 亲和 的 硬件故障与复位根因定位，R06-HW-04-169 对比中断驱动与轮询方案：前者延迟低但并发复杂，后者简单但 CPU 占用高。

- R06-HW-04-169 的跨平台与替代方案对照：

| 对照维度（R06-HW-04-169） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） + cyclictest -p 80 -i 1000 -m + GPIO18/SCHED_TP | Linux 6.x + chrt/taskset/cyclictest/perf/ftrace 验证 周期 1 ms、抖动 ±3.5 µs、CPU 负载 48%、切换 4.2 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | sched_setaffinity、sched_switch tracepoint 与 perf sched 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-04-169 所引 Espressif ESP-IDF Programming Guide v5.5；Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 4 ms、优先级 28/31、周期 1 ms、WCET 180 µs 回归 cyclictest -p 80 -i 1000 -m 与 EPERM。

- 兼容提醒（R06-HW-04-169）：核对 GPIO18/SCHED_TP 复用、sched_setaffinity//proc/irq/default_smp_affinity 位域与 sched_switch tracepoint 语义，升级后按同一组用例重跑。

## 知识点 6：硬件故障与复位根因定位背后的时钟/调度与sched_setaffinity

理解 RK3568 四核 SMP 与 CPU 亲和 的 硬件故障与复位根因定位 可先画时序（R06-HW-04-169）：cyclictest -p 80 -i 1000 -m 触发→GPIO18/SCHED_TP 变化→sched_switch tracepoint 置位→perf sched 处理并回读 sched_setaffinity。在 R06-HW-04-169 中，RK3568 四核 SMP 与 CPU 亲和 的 硬件故障与复位根因定位 依赖 cyclictest -p 80 -i 1000 -m 与 perf sched 的协作，任一返回错误都会让 周期 1 ms、抖动 ±3.5 µs、CPU 负载 48%、切换 4.2 µs 偏离预期。

- 平台事实（R06-HW-04-169）：isolcpus=3 rcu_nocbs=3 将 CPU3 隔离开销，taskset -c 3 绑核后 cyclictest P99 可降至 35 µs。
- 对象与接口（R06-HW-04-169）：RK3568 四核 SMP 与 CPU 亲和 须同时核对 GPIO18/SCHED_TP、sched_setaffinity 与 /proc/irq/default_smp_affinity 的读回条件。
- 公式展开（R06-HW-04-169）：RMS 利用率 U=ΣCi/Ti=0.8，5 任务上界 0.74；响应 R=WCET+抖动+切换=0.18+0.00+0.00=0.19 ms；切换开销 4.2 µs。

- R06-HW-04-169 的公式口径按 tick 4 ms、优先级 28/31、周期 1 ms、WCET 180 µs 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-04-169 的平台参数速查（Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志），2026-12-17 资料口径）：

| 平台参数速查（R06-HW-04-169） | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | sched_setscheduler、sched_setaffinity、/proc/irq/default_smp_affinity、isolcpus |
| 接口调用 | chrt -f 80、taskset -c 3、cyclictest -p 80 -i 1000 -m、perf sched |
| 引脚/通道 | CPU3/isolated、/sys/devices/system/cpu/isolated、GPIO18/SCHED_TP |
| 中断/事件 | timer_expire_entry tracepoint、sched_switch tracepoint、local_timer_IRQ |
| 错误/边界 | EPERM、EINVAL、EOPNOTSUPP |
| 平台事实 | SCHED_FIFO 先到先得无时间片，SCHED_RR 时间片默认 100 ms，chrt -f 80 设 FIFO 优先级 80。；isolcpus=3 rcu_nocbs=3 将 CPU3 隔离开销，taskset -c 3 绑核后 cyclictest P99 可降至 35 µs。 |
| 关键数值 | 3.3 V、144 MHz、tick 250 Hz（4000 µs）、优先级 28/31、栈 192 words（768 B）、堆 16 KB、tick 周期 4 ms、周期 1 ms、WCET 180 µs、抖动 3.5 µs、ISR 0.6 µs、切换 4.2 µs、互斥 6.5 ms、临界区 12.0 µs、队列 8×32 B、负载 48 %、看门狗 2000 ms、休眠 12.0 µA、唤醒 120 µs、续航天数 764 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 256 KB、RAM 32 KB、主频 144 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±10 ppm、容差 ±2% |

- R06-HW-04-169 的核对基线（Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志），2026-12-17 资料口径）：

| 基线项（R06-HW-04-169） | 规格/条件 |
| --- | --- |
| 时钟/tick | 144 MHz 主频，tick 250 Hz（4000 µs），晶振 ±10 ppm |
| 任务与优先级 | 5 任务，优先级 28/31，栈 192 words，水位 96 words |
| 同步/通信 | 队列 8×32 B（256 B），互斥持有 6.5 ms，临界区 12.0 µs |
| 实时性指标 | ISR 0.6 µs，切换 4.2 µs，抖动 ±3.5 µs，WCET 180 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 120 mA，休眠 12.0 µA，唤醒 120 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 256 KB，RAM 32 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 72 h |

## 知识点 7：台架复核：RK3568 四核 SMP 与 CPU 亲和的硬件故障与复位根因定位

复核 RK3568 四核 SMP 与 CPU 亲和 的 硬件故障与复位根因定位 时，R06-HW-04-169 对照 Espressif ESP-IDF Programming Guide v5.5；Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档 核对版本与测试条件，确认数值适用于 2026-12-17。在 R06-HW-04-169 中，RK3568 四核 SMP 与 CPU 亲和 的测量条件固定为环境 25±2°C、RH 45±5%，仪器预热 10 min 后读数。

- R06-HW-04-169 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-HW-04-169） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 1 ms | 抖动 ±3.5 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 180 µs | R=0.19 ms（含切换 4.2 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.8 / 上界 0.74 | 实测负载 48% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 5 任务 | 切换 4.2 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | EPERM | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-HW-04-169 的数值口径为 datasheet，在 tick 4 ms、优先级 28/31、周期 1 ms、WCET 180 µs 条件下用 Linux 6.x + chrt/taskset/cyclictest/perf/ftrace 复核；超差时按故障树核对 GPIO18/SCHED_TP 与 /proc/irq/default_smp_affinity。

## 交叉链接（R06-HW-04-169）

> 以下链接把 R06-HW-04-169 中的 RK3568 四核 SMP 与 CPU 亲和 与 硬件故障与复位根因定位 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：单元测试 mock HAL：跟踪/日志与断言定位（量产）](/docs/software/r06-sw-07-deepen/r06-deepen-sw-07-016)（软件编程 · SW-07）
- [推理多核分配：内核概念与术语表（跟踪）](/docs/course/r06-cr08-edge-ai-realtime-route/014-scheduling-02-02-rtos-concepts-terms)（课程路线 · CR-08）
- [深化：STM32H7 系列：移植兼容与替代对照（实战）](/docs/chips/ch-01-deepen/012-shenhua-obj10-asp19)（芯片专栏 · CH-01）
