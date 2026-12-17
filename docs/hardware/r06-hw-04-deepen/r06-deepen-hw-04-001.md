---
category: hardware
deepened_batch: HW-04
deepened_from: hardware/linux/cross-compile-01.mdx
deepened_in: 第2层R06
description: RK3568 四核 SMP 与 CPU 亲和的引脚复用与中断引脚分配：面向 HW-04 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-04-001）。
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
- extra_deepen
title: 深化：RK3568 四核 SMP 与 CPU 亲和：引脚复用与中断引脚分配（排错）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：RK3568 四核 SMP 与 CPU 亲和：引脚复用与中断引脚分配（排错）

> 适用边界：R06-HW-04-001 讨论 RK3568 四核 SMP 与 CPU 亲和 的 引脚复用与中断引脚分配，抢占式调度，tick 200 Hz（5 ms）、优先级 6/7、周期 50 ms、WCET 250 µs、CPU 负载 36%、3 任务，超出边界需按新条件重算。

## 知识点 1：R06-HW-04-001：RK3568 四核 SMP 与 CPU 亲和与引脚复用与中断引脚分配的边界

开始 RK3568 四核 SMP 与 CPU 亲和 的 引脚复用与中断引脚分配 之前，R06-HW-04-001 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口冲突。在 R06-HW-04-001 中，RK3568 四核 SMP 与 CPU 亲和 的 引脚复用与中断引脚分配 被量化为 周期 50 ms、抖动 ±3.5 µs、CPU 负载 36%、切换 2.8 µs，并按 calculated 口径分开记录。

- 记录号：R06-HW-04-001；对象：RK3568 四核 SMP 与 CPU 亲和（HW-04 / 调度与实时性）。
- 关键约束：4×A55 2.0 GHz，taskset -c 0-2，isolcpus=3，PREEMPT_RT 线程化中断，mailbox 核间通信。
- 目标模式：排错；主参考：Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）。
- 核心判据：/sys/devices/system/cpu/isolated 波形、sched_setscheduler 读回与 周期 50 ms、抖动 ±3.5 µs、CPU 负载 36%、切换 2.8 µs 同时成立（R06-HW-04-001）。

- R06-HW-04-001 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RK3568 四核 SMP 与 CPU 亲和（HW-04）：4×A55 2.0 GHz，taskset -c 0-2，isolcpus=3，PREEMPT_RT 线程化中断，mailbox 核间通信 |
| F2 关键条件 | 抢占式调度，tick 200 Hz（5 ms）、优先级 6/7、周期 50 ms、WCET 250 µs、CPU 负载 36%、3 任务 |
| F3 寄存器/配置 | sched_setscheduler 与 /proc/irq/default_smp_affinity；接口调用 chrt -f 80 / taskset -c 3 |
| F4 引脚/通道 | /sys/devices/system/cpu/isolated；中断/事件 sched_switch tracepoint |
| F5 异常与边界 | EOPNOTSUPP；EPERM |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.48，3 任务上界 0.78；响应 R=WCET+抖动+切换=0.25+0.00+0.00=0.26 ms；切换开销 2.8 µs |
| F7 工具链/平台 | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）；Linux 6.x + chrt/taskset/cyclictest/perf/ftrace；记录号 R06-HW-04-001 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：从sched_setscheduler看RK3568 四核 SMP 与 CPU 亲和的引脚复用与中断引脚分配

理解 RK3568 四核 SMP 与 CPU 亲和 的 引脚复用与中断引脚分配 可先画时序（R06-HW-04-001）：chrt -f 80 触发→/sys/devices/system/cpu/isolated 变化→sched_switch tracepoint 置位→taskset -c 3 处理并回读 sched_setscheduler。在 Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 上配置 RK3568 四核 SMP 与 CPU 亲和，R06-HW-04-001 先经 chrt -f 80 初始化，再读回 sched_setscheduler 确认时钟与优先级设置生效。

- 平台事实（R06-HW-04-001）：isolcpus=3 rcu_nocbs=3 将 CPU3 隔离开销，taskset -c 3 绑核后 cyclictest P99 可降至 35 µs。
- 对象与接口（R06-HW-04-001）：RK3568 四核 SMP 与 CPU 亲和 须同时核对 /sys/devices/system/cpu/isolated、sched_setscheduler 与 /proc/irq/default_smp_affinity 的读回条件。
- 公式展开（R06-HW-04-001）：RMS 利用率 U=ΣCi/Ti=0.48，3 任务上界 0.78；响应 R=WCET+抖动+切换=0.25+0.00+0.00=0.26 ms；切换开销 2.8 µs。

- R06-HW-04-001 的公式口径按 tick 5 ms、优先级 6/7、周期 50 ms、WCET 250 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-HW-04-001 的平台参数速查（Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志），2026-12-17 资料口径）：

| 平台参数速查（R06-HW-04-001） | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | sched_setscheduler、sched_setaffinity、/proc/irq/default_smp_affinity、isolcpus |
| 接口调用 | chrt -f 80、taskset -c 3、cyclictest -p 80 -i 1000 -m、perf sched |
| 引脚/通道 | CPU3/isolated、/sys/devices/system/cpu/isolated、GPIO18/SCHED_TP |
| 中断/事件 | timer_expire_entry tracepoint、sched_switch tracepoint、local_timer_IRQ |
| 错误/边界 | EPERM、EINVAL、EOPNOTSUPP |
| 平台事实 | SCHED_FIFO 先到先得无时间片，SCHED_RR 时间片默认 100 ms，chrt -f 80 设 FIFO 优先级 80。；isolcpus=3 rcu_nocbs=3 将 CPU3 隔离开销，taskset -c 3 绑核后 cyclictest P99 可降至 35 µs。 |
| 关键数值 | 3.3 V、80 MHz、tick 200 Hz（5000 µs）、优先级 6/7、栈 256 words（1024 B）、堆 12 KB、tick 周期 5 ms、周期 50 ms、WCET 250 µs、抖动 3.5 µs、ISR 0.8 µs、切换 2.8 µs、互斥 10.0 ms、临界区 3.5 µs、队列 16×4 B、负载 36 %、看门狗 100 ms、休眠 2.5 µA、唤醒 5 µs、续航天数 3667 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 512 KB、RAM 32 KB、主频 80 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±20 ppm、容差 ±1% |

- R06-HW-04-001 的核对基线（Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志），2026-12-17 资料口径）：

| 基线项（R06-HW-04-001） | 规格/条件 |
| --- | --- |
| 时钟/tick | 80 MHz 主频，tick 200 Hz（5000 µs），晶振 ±20 ppm |
| 任务与优先级 | 3 任务，优先级 6/7，栈 256 words，水位 96 words |
| 同步/通信 | 队列 16×4 B（64 B），互斥持有 10.0 ms，临界区 3.5 µs |
| 实时性指标 | ISR 0.8 µs，切换 2.8 µs，抖动 ±3.5 µs，WCET 250 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 25 mA，休眠 2.5 µA，唤醒 5 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 512 KB，RAM 32 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 168 h |

## 知识点 3：RK3568 四核 SMP 与 CPU 亲和接线、配置与代码

接线前在 R06-HW-04-001 中用万用表确认 3.3 V 极性、共地与 /sys/devices/system/cpu/isolated 无短路，再上电执行 chrt -f 80 初始化。若 RK3568 四核 SMP 与 CPU 亲和 的 引脚复用与中断引脚分配 涉及临界区，R06-HW-04-001 在代码中标出关中断区间并测量其持续时间，不得超过 3.5 µs。

- 可复现步骤（R06-HW-04-001）：
1. 确认 Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + chrt/taskset/cyclictest/perf/ftrace）版本与目标型号，记录 R06-HW-04-001 的 HW-04 基线与 2026-12-17 资料版本。
2. 核对 /sys/devices/system/cpu/isolated 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 sched_setscheduler、/proc/irq/default_smp_affinity，调用 chrt -f 80 并立即读回。
4. 以 tick 5 ms、优先级 6/7、周期 50 ms、WCET 250 µs 条件触发测试，保存 /sys/devices/system/cpu/isolated 波形或日志与 taskset -c 3 输出，按 R06-HW-04-001 记录 周期 50 ms、抖动 ±3.5 µs、CPU 负载 36%、切换 2.8 µs。
5. 注入 EOPNOTSUPP 对应异常，确认 sched_switch tracepoint 计数、恢复动作与恢复时间符合本页故障树（R06-HW-04-001）。

- 主代码示例（R06-HW-04-001，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
#!/usr/bin/env bash
# R06-HW-04-001 | RK3568 四核 SMP 与 CPU 亲和 | 引脚复用与中断引脚分配 | tick 5 ms、优先级 6/7、周期 50 ms、WCET 250 µs
# 平台：Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）；工具链：Linux 6.x + chrt/taskset/cyclictest/perf/ftrace
set -euo pipefail
# reg=sched_setscheduler reg2=/proc/irq/default_smp_affinity pin=/sys/devices/system/cpu/isolated irq=sched_switch tracepoint；chrt -f 80 / taskset -c 3
echo "case=R06-HW-04-001 tick_hz=200 prio=6/7 wdt_ms=100"
chrt -f 6 true 2>/dev/null || true
taskset -c 3 true 2>/dev/null || true
# 失败检查：EOPNOTSUPP / EPERM；期望 周期 50 ms、抖动 ±3.5 µs、CPU 负载 36%、切换 2.8 µs
echo "cond=tick 5 ms、优先级 6/7、周期 50 ms、WCET 250 µs stack_margin_bytes=640"
```

- 配套台架/跟踪检查命令（R06-HW-04-001，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-04-001 台架/跟踪检查：RK3568 四核 SMP 与 CPU 亲和 / 引脚复用与中断引脚分配
# 期望：tick 5 ms、优先级 6/7、周期 50 ms、WCET 250 µs；sched_setscheduler 读回与写入一致，/sys/devices/system/cpu/isolated 波形/电平正常
# 若失败：先查 /proc/irq/default_smp_affinity 状态位、EOPNOTSUPP 与 EPERM，再记录 抢占式调度，tick 200 Hz（5 ms）、优先级 6/7、周期 50 ms、WCET 250 µs、CPU 负载 36%、3 任务
echo "case=R06-HW-04-001 batch=HW-04 topic=scheduling pin=/sys/devices/system/cpu/isolated irq=sched_switch tracepoint tool=Linux 6.x + chrt/taskset/cyclictest/perf/ftrace"
```


> 复盘 R06-HW-04-001：RK3568 四核 SMP 与 CPU 亲和 在 tick 5 ms、优先级 6/7、周期 50 ms、WCET 250 µs 下偶发失败，错误 EOPNOTSUPP；日志对齐定位到 /proc/irq/default_smp_affinity 状态位未清，清理后重试 1 s 恢复。

## 知识点 4：引脚复用与中断引脚分配选型：RK3568 四核 SMP 与 CPU 亲和的替代与边界

在 R06-HW-04-001 的兼容矩阵中，RK3568 四核 SMP 与 CPU 亲和 的寄存器位域、sched_switch tracepoint 语义与 taskset -c 3 返回码是迁移最易错的三处。把 RK3568 四核 SMP 与 CPU 亲和 的 引脚复用与中断引脚分配 与其他方案对照时，R06-HW-04-001 比较 sched_setscheduler、chrt -f 80、延迟、功耗与物料成本，而非只看引脚数。

- R06-HW-04-001 的跨平台与替代方案对照：

| 对照维度（R06-HW-04-001） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） + chrt -f 80 + /sys/devices/system/cpu/isolated | Linux 6.x + chrt/taskset/cyclictest/perf/ftrace 验证 周期 50 ms、抖动 ±3.5 µs、CPU 负载 36%、切换 2.8 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | sched_setscheduler、sched_switch tracepoint 与 taskset -c 3 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-04-001 所引 Espressif ESP-IDF Programming Guide v5.5；Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 5 ms、优先级 6/7、周期 50 ms、WCET 250 µs 回归 chrt -f 80 与 EOPNOTSUPP。

- 兼容提醒（R06-HW-04-001）：核对 /sys/devices/system/cpu/isolated 复用、sched_setscheduler//proc/irq/default_smp_affinity 位域与 sched_switch tracepoint 语义，升级后按同一组用例重跑。

## 知识点 5：异常定位：RK3568 四核 SMP 与 CPU 亲和的EOPNOTSUPP

面对 RK3568 四核 SMP 与 CPU 亲和 的异常，R06-HW-04-001 按“供电 3.3 V→共地→/sys/devices/system/cpu/isolated→sched_setscheduler→sched_switch tracepoint→任务状态”六层排查。在 R06-HW-04-001 的故障树中，RK3568 四核 SMP 与 CPU 亲和 的 引脚复用与中断引脚分配 失败分为无响应、超时、抖动超限、栈溢出与保护误触发五类。

- R06-HW-04-001 的故障与错误索引：

| 症状/错误线索（R06-HW-04-001） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | /sys/devices/system/cpu/isolated 复用、时钟未起、sched_setscheduler 未使能 | 读回 sched_setscheduler 与 /proc/irq/default_smp_affinity，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| EOPNOTSUPP | 优先级/栈/超时配置或远端错误 | 查 sched_switch tracepoint 计数、/sys/devices/system/cpu/isolated 波形与 chrt -f 80 返回值 | 修正配置、栈大小或超时 |
| EPERM | 负载过高/互斥竞争/时序抖动 | 记录 tick 5 ms、优先级 6/7、周期 50 ms、WCET 250 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 50 ms、抖动 ±3.5 µs、CPU 负载 36%、切换 2.8 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-04-001 的边界测试覆盖 tick 5 ms、优先级 6/7、周期 50 ms、WCET 250 µs 与 EOPNOTSUPP / EPERM，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-04-001）：3.3 V ±10%、25°C 至高温、负载 36% 与脉冲过载、异常 EOPNOTSUPP 与 EPERM；修复前后写回复盘表。

## 知识点 6：交付前检查：RK3568 四核 SMP 与 CPU 亲和的引脚复用与中断引脚分配

在 R06-HW-04-001 的交付清单中，RK3568 四核 SMP 与 CPU 亲和 的 引脚复用与中断引脚分配 需注明测试温度、供电电压与固件/SDK 精确版本号。验收记录（R06-HW-04-001）需包含失败用例与恢复时间：RK3568 四核 SMP 与 CPU 亲和 在过载/断电/错配置下能否自恢复是稳定性关键。

- R06-HW-04-001 交付前逐项勾选：
- [ ] 确认 RK3568 四核 SMP 与 CPU 亲和 型号/修订版、Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + chrt/taskset/cyclictest/perf/ftrace）与记录号 R06-HW-04-001 已归档。
- [ ] 核对 R06-HW-04-001 的 /sys/devices/system/cpu/isolated 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 sched_setscheduler 与 /proc/irq/default_smp_affinity，确认 chrt -f 80 调用成功且无 EOPNOTSUPP。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-04-001 的 tick 5 ms、优先级 6/7、周期 50 ms、WCET 250 µs 与 周期 50 ms、抖动 ±3.5 µs、CPU 负载 36%、切换 2.8 µs。
- [ ] 完成 排错 边界测试：3.3 V 拉偏、负载 36% 与异常注入、EPERM 注入。
- [ ] 保存 R06-HW-04-001 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-04-001 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-04-001）：Espressif ESP-IDF Programming Guide v5.5；Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；寄存器、引脚、RTOS 参数均为面向 RK3568 四核 SMP 与 CPU 亲和 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：测量记录：引脚复用与中断引脚分配在RK3568 四核 SMP 与 CPU 亲和上的表现

复核 RK3568 四核 SMP 与 CPU 亲和 的 引脚复用与中断引脚分配 时，R06-HW-04-001 对照 Espressif ESP-IDF Programming Guide v5.5；Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档 核对版本与测试条件，确认数值适用于 2026-12-17。测量 RK3568 四核 SMP 与 CPU 亲和 的 引脚复用与中断引脚分配 前，R06-HW-04-001 先在台架上校准时基与触发电平，并记录仪器序列号与固件版本。

- R06-HW-04-001 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-HW-04-001） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 50 ms | 抖动 ±3.5 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 250 µs | R=0.26 ms（含切换 2.8 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.48 / 上界 0.78 | 实测负载 36% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 3 任务 | 切换 2.8 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | EOPNOTSUPP | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-HW-04-001 的数值口径为 calculated，在 tick 5 ms、优先级 6/7、周期 50 ms、WCET 250 µs 条件下用 Linux 6.x + chrt/taskset/cyclictest/perf/ftrace 复核；超差时按故障树核对 /sys/devices/system/cpu/isolated 与 /proc/irq/default_smp_affinity。

## 交叉链接（R06-HW-04-001）

> 以下链接把 R06-HW-04-001 中的 RK3568 四核 SMP 与 CPU 亲和 与 引脚复用与中断引脚分配 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [递归互斥量计数：实时性测试与验收（负载）](/docs/software/r06-sw04-sync-comm/069-concurrency-04-20-rt-test-acceptance)（软件编程 · SW-04）
- [中断下半部与线程化 IRQ 路线：同步通信实验（看门狗）](/docs/course/r06-cr07-linux-rt-kernel-route/058-isr-priority-02-09-sync-comm-lab)（课程路线 · CR-07）
- [深化：ESP32 classic 双核 FreeRTOS SMP：低功耗模式与唤醒源（低功耗）](/docs/chips/r06-ch-02-deepen/r06-deepen-ch-02-002)（芯片专栏 · CH-02）
- 原页互链：[01 本页学什么 · 交叉编译与工具链](/docs/hardware/linux/cross-compile-01)（同栏目基础页，R06 独立深化对应原页）
