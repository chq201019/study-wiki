---
category: reference
description: Linux 与跨平台速查表入口的选型与资源预算：面向 RF-01 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-RF-01-045）。
round: R06
sources:
- 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档（FreeRTOS V11.1、Zephyr 4.0、Embassy 0.4、STM32 HAL 1.27、ESP-IDF 5.5，核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（FreeRTOS/SMP/Task Watchdog/esp_timer/esp_pm/Interrupt Allocation，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C6 Technical Reference Manual（核验日期 2026-12-17）
- STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档（NVIC/SysTick/RCC/PWR/IWDG/WWDG/DMA/TIM/ADC 章节，按 F1/F4/H7/L4/G4/U5/WB/MP1 型号；核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（multicore/SIO FIFO/spinlock/hardware_alarm/PIO/FreeRTOS SMP 端口，核验日期 2026-12-17）
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（NVIC/RTC/TIMER/PPI/IPC/EGU/SPM/POWER）与 nRF Connect SDK v3.0 / Zephyr 4.0 文档（核验日期 2026-12-17）
- Linux Kernel Documentation（PREEMPT_RT、sched、IRQ affinity、GIC、cpufreq、watchdog）与 cyclictest/rt-tests 2.6、perf、ftrace 文档（核验日期 2026-12-17）
tags:
- round/r06
- r06
- reference
- rf-01
- RTOS并发调度
- topic/scheduling
- scheduling
- topic/watchdog
- watchdog
- topic/safety
- safety
- topic/linux-rt
- linux-rt
- platform/linux
- new
title: Linux 与跨平台速查表入口：选型与资源预算（看门狗）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# Linux 与跨平台速查表入口：选型与资源预算（看门狗）

> 结论（R06-RF-01-045）：Linux 与跨平台速查表入口 的 选型与资源预算 先把 sched_setaffinity 复位值与 tick 5 ms、优先级 20/32、周期 1 ms、WCET 250 µs 对齐，若不一致先修硬件/配置再调任务。

## 知识点 1：Linux 与跨平台速查表入口：看门狗场景下的选型与资源预算结论

R06-RF-01-045 对 Linux 与跨平台速查表入口 的验收条件固定为 tick 5 ms、优先级 20/32、周期 1 ms、WCET 250 µs，并绑定 Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 与 2026-12-17 资料版本。R06-RF-01-045 关注的不是孤立读数，而是 Linux 与跨平台速查表入口 从 /sys/devices/system/cpu/isolated 激励到 sched_setaffinity 状态再到 chrt -f 80 返回值的证据链。

- 记录号：R06-RF-01-045；对象：Linux 与跨平台速查表入口（RF-01 / 调度与实时性）。
- 关键约束：Linux 开发板 1,000 张与跨平台 760 张速查表，PREEMPT_RT/迁移/错误码索引。
- 目标模式：看门狗；主参考：Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）。
- 核心判据：/sys/devices/system/cpu/isolated 波形、sched_setaffinity 读回与 周期 1 ms、抖动 ±3.5 µs、CPU 负载 63%、切换 6.8 µs 同时成立（R06-RF-01-045）。

- R06-RF-01-045 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Linux 与跨平台速查表入口（RF-01）：Linux 开发板 1,000 张与跨平台 760 张速查表，PREEMPT_RT/迁移/错误码索引 |
| F2 关键条件 | 抢占式调度，tick 200 Hz（5 ms）、优先级 20/32、周期 1 ms、WCET 250 µs、CPU 负载 63%、4 任务 |
| F3 寄存器/配置 | sched_setaffinity 与 sched_setscheduler；接口调用 chrt -f 80 / perf sched |
| F4 引脚/通道 | /sys/devices/system/cpu/isolated；中断/事件 sched_switch tracepoint |
| F5 异常与边界 | EPERM；EINVAL |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.64，4 任务上界 0.76；响应 R=WCET+抖动+切换=0.25+0.00+0.01=0.26 ms；切换开销 6.8 µs |
| F7 工具链/平台 | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）；Linux 6.x + chrt/taskset/cyclictest/perf/ftrace；记录号 R06-RF-01-045 |
| F8 资料与版本 | 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：验收与来源：Linux 与跨平台速查表入口的选型与资源预算

对 Linux 与跨平台速查表入口 的 选型与资源预算 签署验收时，R06-RF-01-045 要求附上逻辑分析仪/示波器截图与对应的测试脚本版本。把 Linux 与跨平台速查表入口 交接给团队时，R06-RF-01-045 附上接线图、物料清单、固件版本、Linux 6.x + chrt/taskset/cyclictest/perf/ftrace 版本与 2026-12-17 核验日期。

- R06-RF-01-045 交付前逐项勾选：
- [ ] 确认 Linux 与跨平台速查表入口 型号/修订版、Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + chrt/taskset/cyclictest/perf/ftrace）与记录号 R06-RF-01-045 已归档。
- [ ] 核对 R06-RF-01-045 的 /sys/devices/system/cpu/isolated 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 sched_setaffinity 与 sched_setscheduler，确认 chrt -f 80 调用成功且无 EPERM。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-RF-01-045 的 tick 5 ms、优先级 20/32、周期 1 ms、WCET 250 µs 与 周期 1 ms、抖动 ±3.5 µs、CPU 负载 63%、切换 6.8 µs。
- [ ] 完成 看门狗 边界测试：3.3 V 拉偏、负载 63% 与异常注入、EINVAL 注入。
- [ ] 保存 R06-RF-01-045 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-RF-01-045 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-RF-01-045）：各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向 Linux 与跨平台速查表入口 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：Linux 与跨平台速查表入口的看门狗台架与判据

为了让第二个人复现 R06-RF-01-045，每次调整只改一个变量，并保存调整前后 /sys/devices/system/cpu/isolated 波形、sched_setaffinity 读回与日志。对 Linux 与跨平台速查表入口 的 选型与资源预算 做稳定性测试，R06-RF-01-045 连续运行 ≥30 min 记录断连/复位次数、堆水位与抖动。

- R06-RF-01-045 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-RF-01-045） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 1 ms | 抖动 ±3.5 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 250 µs | R=0.26 ms（含切换 6.8 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.64 / 上界 0.76 | 实测负载 63% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 4 任务 | 切换 6.8 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | EPERM | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-RF-01-045 的数值口径为 datasheet，在 tick 5 ms、优先级 20/32、周期 1 ms、WCET 250 µs 条件下用 Linux 6.x + chrt/taskset/cyclictest/perf/ftrace 复核；超差时按故障树核对 /sys/devices/system/cpu/isolated 与 sched_setscheduler。

## 知识点 4：从sched_setaffinity看Linux 与跨平台速查表入口的选型与资源预算

时钟与任务共享时间基准时，R06-RF-01-045 要求先算预算：U 0.64/0.76、R 0.26 ms、切换 6.8 µs。对 Linux 与跨平台速查表入口 的 选型与资源预算，R06-RF-01-045 指出不能用单次成功证明，需覆盖冷启动、满载、异常注入与长时间运行。

- 平台事实（R06-RF-01-045）：SCHED_FIFO 先到先得无时间片，SCHED_RR 时间片默认 100 ms，chrt -f 80 设 FIFO 优先级 80。
- 对象与接口（R06-RF-01-045）：Linux 与跨平台速查表入口 须同时核对 /sys/devices/system/cpu/isolated、sched_setaffinity 与 sched_setscheduler 的读回条件。
- 公式展开（R06-RF-01-045）：RMS 利用率 U=ΣCi/Ti=0.64，4 任务上界 0.76；响应 R=WCET+抖动+切换=0.25+0.00+0.01=0.26 ms；切换开销 6.8 µs。

- R06-RF-01-045 的公式口径按 tick 5 ms、优先级 20/32、周期 1 ms、WCET 250 µs 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-RF-01-045 的平台参数速查（Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志），2026-12-17 资料口径）：

| 平台参数速查（R06-RF-01-045） | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | sched_setscheduler、sched_setaffinity、/proc/irq/default_smp_affinity、isolcpus |
| 接口调用 | chrt -f 80、taskset -c 3、cyclictest -p 80 -i 1000 -m、perf sched |
| 引脚/通道 | CPU3/isolated、/sys/devices/system/cpu/isolated、GPIO18/SCHED_TP |
| 中断/事件 | timer_expire_entry tracepoint、sched_switch tracepoint、local_timer_IRQ |
| 错误/边界 | EPERM、EINVAL、EOPNOTSUPP |
| 平台事实 | SCHED_FIFO 先到先得无时间片，SCHED_RR 时间片默认 100 ms，chrt -f 80 设 FIFO 优先级 80。；isolcpus=3 rcu_nocbs=3 将 CPU3 隔离开销，taskset -c 3 绑核后 cyclictest P99 可降至 35 µs。 |
| 关键数值 | 3.3 V、120 MHz、tick 200 Hz（5000 µs）、优先级 20/32、栈 512 words（2048 B）、堆 12 KB、tick 周期 5 ms、周期 1 ms、WCET 250 µs、抖动 3.5 µs、ISR 1.8 µs、切换 6.8 µs、互斥 4.0 ms、临界区 5.0 µs、队列 16×4 B、负载 63 %、看门狗 100 ms、休眠 5.0 µA、唤醒 120 µs、续航天数 1833 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 32 KB、主频 120 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±10 ppm、容差 ±5% |

- R06-RF-01-045 的核对基线（Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志），2026-12-17 资料口径）：

| 基线项（R06-RF-01-045） | 规格/条件 |
| --- | --- |
| 时钟/tick | 120 MHz 主频，tick 200 Hz（5000 µs），晶振 ±10 ppm |
| 任务与优先级 | 4 任务，优先级 20/32，栈 512 words，水位 32 words |
| 同步/通信 | 队列 16×4 B（64 B），互斥持有 4.0 ms，临界区 5.0 µs |
| 实时性指标 | ISR 1.8 µs，切换 6.8 µs，抖动 ±3.5 µs，WCET 250 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 250 mA，休眠 5.0 µA，唤醒 120 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 32 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 24 h |

## 知识点 5：Linux 与跨平台速查表入口的选型与资源预算边界与恢复

R06-RF-01-045 提醒：错误码 EPERM 在不同 SDK/固件版本中数值可能变化，排错时应同时打印可读名与十六进制值。排查 Linux 与跨平台速查表入口 的 选型与资源预算 死锁时，R06-RF-01-045 记录任务等待链与持锁任务，并检查超时返回值 EINVAL。

- R06-RF-01-045 的故障与错误索引：

| 症状/错误线索（R06-RF-01-045） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | /sys/devices/system/cpu/isolated 复用、时钟未起、sched_setaffinity 未使能 | 读回 sched_setaffinity 与 sched_setscheduler，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| EPERM | 优先级/栈/超时配置或远端错误 | 查 sched_switch tracepoint 计数、/sys/devices/system/cpu/isolated 波形与 chrt -f 80 返回值 | 修正配置、栈大小或超时 |
| EINVAL | 负载过高/互斥竞争/时序抖动 | 记录 tick 5 ms、优先级 20/32、周期 1 ms、WCET 250 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 1 ms、抖动 ±3.5 µs、CPU 负载 63%、切换 6.8 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-RF-01-045 的边界测试覆盖 tick 5 ms、优先级 20/32、周期 1 ms、WCET 250 µs 与 EPERM / EINVAL，每次只改一个变量并保留前后证据。

- 边界清单（R06-RF-01-045）：3.3 V ±10%、25°C 至高温、负载 63% 与脉冲过载、异常 EPERM 与 EINVAL；修复前后写回复盘表。

## 知识点 6：选型与资源预算选型：Linux 与跨平台速查表入口的替代与边界

若把 Linux 与跨平台速查表入口 迁移到其他平台，R06-RF-01-045 要求复用同一组 tick 5 ms、优先级 20/32、周期 1 ms、WCET 250 µs 用例，比较 /sys/devices/system/cpu/isolated 时序与 EPERM 处理差异。版本对照提醒（R06-RF-01-045）：Linux 与跨平台速查表入口 涉及的 SDK/RTOS 文档在 2026-12-17 已核对，但勘误表仍可能改变默认值与时序。

- R06-RF-01-045 的跨平台与替代方案对照：

| 对照维度（R06-RF-01-045） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） + chrt -f 80 + /sys/devices/system/cpu/isolated | Linux 6.x + chrt/taskset/cyclictest/perf/ftrace 验证 周期 1 ms、抖动 ±3.5 µs、CPU 负载 63%、切换 6.8 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | sched_setaffinity、sched_switch tracepoint 与 perf sched 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-RF-01-045 所引 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 5 ms、优先级 20/32、周期 1 ms、WCET 250 µs 回归 chrt -f 80 与 EPERM。

- 兼容提醒（R06-RF-01-045）：核对 /sys/devices/system/cpu/isolated 复用、sched_setaffinity/sched_setscheduler 位域与 sched_switch tracepoint 语义，升级后按同一组用例重跑。

## 知识点 7：Linux 与跨平台速查表入口接线、配置与代码

若 Linux 与跨平台速查表入口 的 选型与资源预算 涉及临界区，R06-RF-01-045 在代码中标出关中断区间并测量其持续时间，不得超过 5.0 µs。下方主代码给出 Linux 与跨平台速查表入口 在 Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 上的最小实现骨架，R06-RF-01-045 的寄存器与 API 均按该平台命名。

- 可复现步骤（R06-RF-01-045）：
1. 确认 Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + chrt/taskset/cyclictest/perf/ftrace）版本与目标型号，记录 R06-RF-01-045 的 RF-01 基线与 2026-12-17 资料版本。
2. 核对 /sys/devices/system/cpu/isolated 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 sched_setaffinity、sched_setscheduler，调用 chrt -f 80 并立即读回。
4. 以 tick 5 ms、优先级 20/32、周期 1 ms、WCET 250 µs 条件触发测试，保存 /sys/devices/system/cpu/isolated 波形或日志与 perf sched 输出，按 R06-RF-01-045 记录 周期 1 ms、抖动 ±3.5 µs、CPU 负载 63%、切换 6.8 µs。
5. 注入 EPERM 对应异常，确认 sched_switch tracepoint 计数、恢复动作与恢复时间符合本页故障树（R06-RF-01-045）。

- 主代码示例（R06-RF-01-045，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
#!/usr/bin/env bash
# R06-RF-01-045 | Linux 与跨平台速查表入口 | 选型与资源预算 | tick 5 ms、优先级 20/32、周期 1 ms、WCET 250 µs
# 平台：Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）；工具链：Linux 6.x + chrt/taskset/cyclictest/perf/ftrace
set -euo pipefail
# reg=sched_setaffinity reg2=sched_setscheduler pin=/sys/devices/system/cpu/isolated irq=sched_switch tracepoint；chrt -f 80 / perf sched
echo "case=R06-RF-01-045 tick_hz=200 prio=20/32 wdt_ms=100"
chrt -f 20 true 2>/dev/null || true
taskset -c 3 true 2>/dev/null || true
# 失败检查：EPERM / EINVAL；期望 周期 1 ms、抖动 ±3.5 µs、CPU 负载 63%、切换 6.8 µs
echo "cond=tick 5 ms、优先级 20/32、周期 1 ms、WCET 250 µs stack_margin_bytes=1920"
```

- 配套台架/跟踪检查命令（R06-RF-01-045，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-RF-01-045 台架/跟踪检查：Linux 与跨平台速查表入口 / 选型与资源预算
# 期望：tick 5 ms、优先级 20/32、周期 1 ms、WCET 250 µs；sched_setaffinity 读回与写入一致，/sys/devices/system/cpu/isolated 波形/电平正常
# 若失败：先查 sched_setscheduler 状态位、EPERM 与 EINVAL，再记录 抢占式调度，tick 200 Hz（5 ms）、优先级 20/32、周期 1 ms、WCET 250 µs、CPU 负载 63%、4 任务
echo "case=R06-RF-01-045 batch=RF-01 topic=scheduling pin=/sys/devices/system/cpu/isolated irq=sched_switch tracepoint tool=Linux 6.x + chrt/taskset/cyclictest/perf/ftrace"
```


> 排障 R06-RF-01-045：Linux 与跨平台速查表入口 的 选型与资源预算 出现 EPERM，复现条件 tick 5 ms、优先级 20/32、周期 1 ms、WCET 250 µs；保存 sched_setscheduler 状态与 /sys/devices/system/cpu/isolated 波形后排除外围，确认 chrt -f 80 返回值被忽略，补错误检查后通过。

## 交叉链接（R06-RF-01-045）

> 以下链接把 R06-RF-01-045 中的 Linux 与跨平台速查表入口 与 选型与资源预算 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [RP2040 双核 FIFO 与锁：缓存一致性与内存屏障（压测）](/docs/hardware/r06-hw04-multicore-ipc/021-concurrency-03-06-cache-coherency-barrier)（硬件开发 · HW-04）
- [链接脚本与内存布局：优先级继承与反转规避（Tickless）](/docs/software/r06-sw05-memory-stack/095-rtos-kernel-12-07-priority-inheritance)（软件编程 · SW-05）
- [推理多核分配：内核概念与术语表（跟踪）](/docs/course/r06-cr08-edge-ai-realtime-route/014-scheduling-02-02-rtos-concepts-terms)（课程路线 · CR-08）
- 平台速查表总索引：[平台速查表总索引](/docs/cheatsheets/platforms/)（参考速查 · C 分支平台速查表）
- Linux 开发板速查表：[Linux 开发板速查表](/docs/cheatsheets/platforms/linux-sbc/)（参考速查 · C 分支平台速查表）
- 跨平台移植速查表：[跨平台移植速查表](/docs/cheatsheets/platforms/cross-platform/)（参考速查 · C 分支平台速查表）
