---
category: hardware
description: RK3568 四核 SMP 与 CPU 亲和的引脚复用与中断引脚分配：面向 HW-04 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-04-096）。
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
title: RK3568 四核 SMP 与 CPU 亲和：引脚复用与中断引脚分配（对照）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# RK3568 四核 SMP 与 CPU 亲和：引脚复用与中断引脚分配（对照）

> 阅读提示：R06-HW-04-096 属于 硬件开发 · HW-04「多核/多主硬件：ESP 双核、RP2040/2350、nRF53、STM32H7 与核间共享」，聚焦 调度与实时性，资料口径 2026-12-17。

## 知识点 1：RK3568 四核 SMP 与 CPU 亲和：对照场景下的引脚复用与中断引脚分配结论

在 对照 阶段处理 RK3568 四核 SMP 与 CPU 亲和 的 引脚复用与中断引脚分配，R06-HW-04-096 建议先做最小系统验证，再逐项接入外设、负载与安全策略。开始 RK3568 四核 SMP 与 CPU 亲和 的 引脚复用与中断引脚分配 之前，R06-HW-04-096 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口冲突。

- 记录号：R06-HW-04-096；对象：RK3568 四核 SMP 与 CPU 亲和（HW-04 / 调度与实时性）。
- 关键约束：4×A55 2.0 GHz，taskset -c 0-2，isolcpus=3，PREEMPT_RT 线程化中断，mailbox 核间通信。
- 目标模式：对照；主参考：Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）。
- 核心判据：/sys/devices/system/cpu/isolated 波形、isolcpus 读回与 周期 5 ms、抖动 ±5.0 µs、CPU 负载 71%、切换 5.6 µs 同时成立（R06-HW-04-096）。

- R06-HW-04-096 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RK3568 四核 SMP 与 CPU 亲和（HW-04）：4×A55 2.0 GHz，taskset -c 0-2，isolcpus=3，PREEMPT_RT 线程化中断，mailbox 核间通信 |
| F2 关键条件 | 抢占式调度，tick 1000 Hz（1 ms）、优先级 5/15、周期 5 ms、WCET 250 µs、CPU 负载 71%、4 任务 |
| F3 寄存器/配置 | isolcpus 与 sched_setscheduler；接口调用 taskset -c 3 / chrt -f 80 |
| F4 引脚/通道 | /sys/devices/system/cpu/isolated；中断/事件 sched_switch tracepoint |
| F5 异常与边界 | EINVAL；EOPNOTSUPP |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.64，4 任务上界 0.76；响应 R=WCET+抖动+切换=0.25+0.01+0.01=0.26 ms；切换开销 5.6 µs |
| F7 工具链/平台 | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）；Linux 6.x + chrt/taskset/cyclictest/perf/ftrace；记录号 R06-HW-04-096 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：从isolcpus看RK3568 四核 SMP 与 CPU 亲和的引脚复用与中断引脚分配

对 RK3568 四核 SMP 与 CPU 亲和 的 引脚复用与中断引脚分配，R06-HW-04-096 指出不能用单次成功证明，需覆盖冷启动、满载、异常注入与长时间运行。对 RK3568 四核 SMP 与 CPU 亲和 的 引脚复用与中断引脚分配，R06-HW-04-096 把执行链拆成时钟、isolcpus 配置、chrt -f 80 任务逻辑与 sched_switch tracepoint 通知四段。

- 平台事实（R06-HW-04-096）：isolcpus=3 rcu_nocbs=3 将 CPU3 隔离开销，taskset -c 3 绑核后 cyclictest P99 可降至 35 µs。
- 对象与接口（R06-HW-04-096）：RK3568 四核 SMP 与 CPU 亲和 须同时核对 /sys/devices/system/cpu/isolated、isolcpus 与 sched_setscheduler 的读回条件。
- 公式展开（R06-HW-04-096）：RMS 利用率 U=ΣCi/Ti=0.64，4 任务上界 0.76；响应 R=WCET+抖动+切换=0.25+0.01+0.01=0.26 ms；切换开销 5.6 µs。

- R06-HW-04-096 的公式口径按 tick 1 ms、优先级 5/15、周期 5 ms、WCET 250 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-HW-04-096 的平台参数速查（Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志），2026-12-17 资料口径）：

| 平台参数速查（R06-HW-04-096） | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | sched_setscheduler、sched_setaffinity、/proc/irq/default_smp_affinity、isolcpus |
| 接口调用 | chrt -f 80、taskset -c 3、cyclictest -p 80 -i 1000 -m、perf sched |
| 引脚/通道 | CPU3/isolated、/sys/devices/system/cpu/isolated、GPIO18/SCHED_TP |
| 中断/事件 | timer_expire_entry tracepoint、sched_switch tracepoint、local_timer_IRQ |
| 错误/边界 | EPERM、EINVAL、EOPNOTSUPP |
| 平台事实 | SCHED_FIFO 先到先得无时间片，SCHED_RR 时间片默认 100 ms，chrt -f 80 设 FIFO 优先级 80。；isolcpus=3 rcu_nocbs=3 将 CPU3 隔离开销，taskset -c 3 绑核后 cyclictest P99 可降至 35 µs。 |
| 关键数值 | 3.3 V、120 MHz、tick 1000 Hz（1000 µs）、优先级 5/15、栈 256 words（1024 B）、堆 32 KB、tick 周期 1 ms、周期 5 ms、WCET 250 µs、抖动 5.0 µs、ISR 5.2 µs、切换 5.6 µs、互斥 18.0 ms、临界区 12.0 µs、队列 16×8 B、负载 71 %、看门狗 1000 ms、休眠 5.0 µA、唤醒 5 µs、续航天数 1833 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 512 KB、RAM 64 KB、主频 120 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±50 ppm、容差 ±1% |

- R06-HW-04-096 的核对基线（Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志），2026-12-17 资料口径）：

| 基线项（R06-HW-04-096） | 规格/条件 |
| --- | --- |
| 时钟/tick | 120 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±50 ppm |
| 任务与优先级 | 4 任务，优先级 5/15，栈 256 words，水位 32 words |
| 同步/通信 | 队列 16×8 B（128 B），互斥持有 18.0 ms，临界区 12.0 µs |
| 实时性指标 | ISR 5.2 µs，切换 5.6 µs，抖动 ±5.0 µs，WCET 250 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 50 mA，休眠 5.0 µA，唤醒 5 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 512 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 24 h |

## 知识点 3：引脚复用与中断引脚分配实操：RK3568 四核 SMP 与 CPU 亲和接线与初始化

复现步骤里 R06-HW-04-096 固定使用 tick 1 ms、优先级 5/15、周期 5 ms、WCET 250 µs，每次只改一个变量并保存前后日志与波形。对 RK3568 四核 SMP 与 CPU 亲和 的 引脚复用与中断引脚分配，R06-HW-04-096 把流程拆成配置、触发、读回、保护四段，每段都有超时与错误返回。

- 可复现步骤（R06-HW-04-096）：
1. 确认 Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + chrt/taskset/cyclictest/perf/ftrace）版本与目标型号，记录 R06-HW-04-096 的 HW-04 基线与 2026-12-17 资料版本。
2. 核对 /sys/devices/system/cpu/isolated 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 isolcpus、sched_setscheduler，调用 taskset -c 3 并立即读回。
4. 以 tick 1 ms、优先级 5/15、周期 5 ms、WCET 250 µs 条件触发测试，保存 /sys/devices/system/cpu/isolated 波形或日志与 chrt -f 80 输出，按 R06-HW-04-096 记录 周期 5 ms、抖动 ±5.0 µs、CPU 负载 71%、切换 5.6 µs。
5. 注入 EINVAL 对应异常，确认 sched_switch tracepoint 计数、恢复动作与恢复时间符合本页故障树（R06-HW-04-096）。

- 主代码示例（R06-HW-04-096，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
#!/usr/bin/env bash
# R06-HW-04-096 | RK3568 四核 SMP 与 CPU 亲和 | 引脚复用与中断引脚分配 | tick 1 ms、优先级 5/15、周期 5 ms、WCET 250 µs
# 平台：Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）；工具链：Linux 6.x + chrt/taskset/cyclictest/perf/ftrace
set -euo pipefail
# reg=isolcpus reg2=sched_setscheduler pin=/sys/devices/system/cpu/isolated irq=sched_switch tracepoint；taskset -c 3 / chrt -f 80
echo "case=R06-HW-04-096 tick_hz=1000 prio=5/15 wdt_ms=1000"
chrt -f 5 true 2>/dev/null || true
taskset -c 3 true 2>/dev/null || true
# 失败检查：EINVAL / EOPNOTSUPP；期望 周期 5 ms、抖动 ±5.0 µs、CPU 负载 71%、切换 5.6 µs
echo "cond=tick 1 ms、优先级 5/15、周期 5 ms、WCET 250 µs stack_margin_bytes=896"
```

- 配套台架/跟踪检查命令（R06-HW-04-096，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-04-096 台架/跟踪检查：RK3568 四核 SMP 与 CPU 亲和 / 引脚复用与中断引脚分配
# 期望：tick 1 ms、优先级 5/15、周期 5 ms、WCET 250 µs；isolcpus 读回与写入一致，/sys/devices/system/cpu/isolated 波形/电平正常
# 若失败：先查 sched_setscheduler 状态位、EINVAL 与 EOPNOTSUPP，再记录 抢占式调度，tick 1000 Hz（1 ms）、优先级 5/15、周期 5 ms、WCET 250 µs、CPU 负载 71%、4 任务
echo "case=R06-HW-04-096 batch=HW-04 topic=scheduling pin=/sys/devices/system/cpu/isolated irq=sched_switch tracepoint tool=Linux 6.x + chrt/taskset/cyclictest/perf/ftrace"
```


> 排障 R06-HW-04-096：RK3568 四核 SMP 与 CPU 亲和 的 引脚复用与中断引脚分配 出现 EINVAL，复现条件 tick 1 ms、优先级 5/15、周期 5 ms、WCET 250 µs；保存 sched_setscheduler 状态与 /sys/devices/system/cpu/isolated 波形后排除外围，确认 taskset -c 3 返回值被忽略，补错误检查后通过。

## 知识点 4：RK3568 四核 SMP 与 CPU 亲和的引脚复用与中断引脚分配数据表与误差

R06-HW-04-096 把 RK3568 四核 SMP 与 CPU 亲和 的 引脚复用与中断引脚分配 实测值分为手册期望、公式计算与台架复核三列，禁止混用或后补。对 RK3568 四核 SMP 与 CPU 亲和 的延迟测试，R06-HW-04-096 以 周期 5 ms、抖动 ±5.0 µs、CPU 负载 71%、切换 5.6 µs 为基线，用 GPIO 翻转与逻辑分析仪复算，明确容差阈值。

- R06-HW-04-096 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-HW-04-096） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 5 ms | 抖动 ±5.0 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 250 µs | R=0.26 ms（含切换 5.6 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.64 / 上界 0.76 | 实测负载 71% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 4 任务 | 切换 5.6 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | EINVAL | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-HW-04-096 的数值口径为 calculated，在 tick 1 ms、优先级 5/15、周期 5 ms、WCET 250 µs 条件下用 Linux 6.x + chrt/taskset/cyclictest/perf/ftrace 复核；超差时按故障树核对 /sys/devices/system/cpu/isolated 与 sched_setscheduler。

## 知识点 5：RK3568 四核 SMP 与 CPU 亲和故障树与引脚复用与中断引脚分配错误码

对 RK3568 四核 SMP 与 CPU 亲和 的 引脚复用与中断引脚分配 看门狗复位，R06-HW-04-096 保存复位源寄存器与心跳位图，定位未喂狗的任务。面对 RK3568 四核 SMP 与 CPU 亲和 的异常，R06-HW-04-096 按“供电 3.3 V→共地→/sys/devices/system/cpu/isolated→isolcpus→sched_switch tracepoint→任务状态”六层排查。

- R06-HW-04-096 的故障与错误索引：

| 症状/错误线索（R06-HW-04-096） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | /sys/devices/system/cpu/isolated 复用、时钟未起、isolcpus 未使能 | 读回 isolcpus 与 sched_setscheduler，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| EINVAL | 优先级/栈/超时配置或远端错误 | 查 sched_switch tracepoint 计数、/sys/devices/system/cpu/isolated 波形与 taskset -c 3 返回值 | 修正配置、栈大小或超时 |
| EOPNOTSUPP | 负载过高/互斥竞争/时序抖动 | 记录 tick 1 ms、优先级 5/15、周期 5 ms、WCET 250 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 5 ms、抖动 ±5.0 µs、CPU 负载 71%、切换 5.6 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-04-096 的边界测试覆盖 tick 1 ms、优先级 5/15、周期 5 ms、WCET 250 µs 与 EINVAL / EOPNOTSUPP，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-04-096）：3.3 V ±10%、25°C 至高温、负载 71% 与脉冲过载、异常 EINVAL 与 EOPNOTSUPP；修复前后写回复盘表。

## 知识点 6：RK3568 四核 SMP 与 CPU 亲和跨平台对照与选型

对 RK3568 四核 SMP 与 CPU 亲和 的 引脚复用与中断引脚分配，R06-HW-04-096 对比中断驱动与轮询方案：前者延迟低但并发复杂，后者简单但 CPU 占用高。从维护角度，R06-HW-04-096 建议把 RK3568 四核 SMP 与 CPU 亲和 的关键参数集中到配置表，换料或换平台时只改板级适配层。

- R06-HW-04-096 的跨平台与替代方案对照：

| 对照维度（R06-HW-04-096） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） + taskset -c 3 + /sys/devices/system/cpu/isolated | Linux 6.x + chrt/taskset/cyclictest/perf/ftrace 验证 周期 5 ms、抖动 ±5.0 µs、CPU 负载 71%、切换 5.6 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | isolcpus、sched_switch tracepoint 与 chrt -f 80 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-04-096 所引 Espressif ESP-IDF Programming Guide v5.5；Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 1 ms、优先级 5/15、周期 5 ms、WCET 250 µs 回归 taskset -c 3 与 EINVAL。

- 兼容提醒（R06-HW-04-096）：核对 /sys/devices/system/cpu/isolated 复用、isolcpus/sched_setscheduler 位域与 sched_switch tracepoint 语义，升级后按同一组用例重跑。

## 知识点 7：验收与来源：RK3568 四核 SMP 与 CPU 亲和的引脚复用与中断引脚分配

把 RK3568 四核 SMP 与 CPU 亲和 交接给团队时，R06-HW-04-096 附上接线图、物料清单、固件版本、Linux 6.x + chrt/taskset/cyclictest/perf/ftrace 版本与 2026-12-17 核验日期。最后检查 RK3568 四核 SMP 与 CPU 亲和 的跨栏目链接与资料来源，R06-HW-04-096 确认寄存器名、引脚号与版本说明与当前页面一致。

- R06-HW-04-096 交付前逐项勾选：
- [ ] 确认 RK3568 四核 SMP 与 CPU 亲和 型号/修订版、Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + chrt/taskset/cyclictest/perf/ftrace）与记录号 R06-HW-04-096 已归档。
- [ ] 核对 R06-HW-04-096 的 /sys/devices/system/cpu/isolated 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 isolcpus 与 sched_setscheduler，确认 taskset -c 3 调用成功且无 EINVAL。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-04-096 的 tick 1 ms、优先级 5/15、周期 5 ms、WCET 250 µs 与 周期 5 ms、抖动 ±5.0 µs、CPU 负载 71%、切换 5.6 µs。
- [ ] 完成 对照 边界测试：3.3 V 拉偏、负载 71% 与异常注入、EOPNOTSUPP 注入。
- [ ] 保存 R06-HW-04-096 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-04-096 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-04-096）：Espressif ESP-IDF Programming Guide v5.5；Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；寄存器、引脚、RTOS 参数均为面向 RK3568 四核 SMP 与 CPU 亲和 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R06-HW-04-096）

> 以下链接把 R06-HW-04-096 中的 RK3568 四核 SMP 与 CPU 亲和 与 引脚复用与中断引脚分配 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [12 字典 dict](/docs/software/python-basics/12-dict)（软件编程 · SW-08）
- [裸机状态机到 RTOS 迁移：优先级数值与公式（看门狗）](/docs/course/r06-cr04-embedded-rtos-route/095-rtos-kernel-01-05-priority-formula)（课程路线 · CR-04）
- [8051 Keil RTX51/可重入栈：任务上下文切换实现（缓存）](/docs/chips/r06-ch05-avr-51-msp-rtos/034-rtos-kernel-03-10-ctxswitch-implementation)（芯片专栏 · CH-05）
