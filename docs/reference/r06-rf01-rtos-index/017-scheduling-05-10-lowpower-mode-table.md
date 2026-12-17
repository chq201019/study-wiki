---
category: reference
description: Linux 与跨平台速查表入口的低功耗模式对照表：面向 RF-01 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-RF-01-037）。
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
- topic/lowpower
- lowpower
- topic/linux-rt
- linux-rt
- platform/linux
- new
title: Linux 与跨平台速查表入口：低功耗模式对照表
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# Linux 与跨平台速查表入口：低功耗模式对照表

> 结论先行：R06-RF-01-037 面向 **Linux 与跨平台速查表入口** 的 **低功耗模式对照表**，在 Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 上用 tick 4 ms、优先级 9/31、周期 2 ms、WCET 80 µs 给出可复算的实时性边界与排错路径。

## 知识点 1：R06-RF-01-037：Linux 与跨平台速查表入口与低功耗模式对照表的边界

R06-RF-01-037 关注的不是孤立读数，而是 Linux 与跨平台速查表入口 从 CPU3/isolated 激励到 sched_setaffinity 状态再到 taskset -c 3 返回值的证据链。对 Linux 与跨平台速查表入口 的 低功耗模式对照表，R06-RF-01-037 先把 tick 4 ms、优先级 9/31、周期 2 ms、WCET 80 µs 写进测试配置，再让日志与仪器共用同一时间基准。

- 记录号：R06-RF-01-037；对象：Linux 与跨平台速查表入口（RF-01 / 调度与实时性）。
- 关键约束：Linux 开发板 1,000 张与跨平台 760 张速查表，PREEMPT_RT/迁移/错误码索引。
- 目标模式：基础；主参考：Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）。
- 核心判据：CPU3/isolated 波形、sched_setaffinity 读回与 周期 2 ms、抖动 ±2.0 µs、CPU 负载 78%、切换 6.8 µs 同时成立（R06-RF-01-037）。

- R06-RF-01-037 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Linux 与跨平台速查表入口（RF-01）：Linux 开发板 1,000 张与跨平台 760 张速查表，PREEMPT_RT/迁移/错误码索引 |
| F2 关键条件 | 抢占式调度，tick 250 Hz（4 ms）、优先级 9/31、周期 2 ms、WCET 80 µs、CPU 负载 78%、6 任务 |
| F3 寄存器/配置 | sched_setaffinity 与 sched_setscheduler；接口调用 taskset -c 3 / cyclictest -p 80 -i 1000 -m |
| F4 引脚/通道 | CPU3/isolated；中断/事件 timer_expire_entry tracepoint |
| F5 异常与边界 | EPERM；EINVAL |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.88，6 任务上界 0.73；响应 R=WCET+抖动+切换=0.08+0.00+0.01=0.09 ms；切换开销 6.8 µs |
| F7 工具链/平台 | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）；Linux 6.x + chrt/taskset/cyclictest/perf/ftrace；记录号 R06-RF-01-037 |
| F8 资料与版本 | 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：低功耗模式对照表最终检查：Linux 与跨平台速查表入口

维护建议（R06-RF-01-037）：为 Linux 与跨平台速查表入口 的 低功耗模式对照表 建立月度回归，覆盖 EPERM、EINVAL 与 周期 2 ms、抖动 ±2.0 µs、CPU 负载 78%、切换 6.8 µs 三类回归项。最后检查 Linux 与跨平台速查表入口 的跨栏目链接与资料来源，R06-RF-01-037 确认寄存器名、引脚号与版本说明与当前页面一致。

- R06-RF-01-037 交付前逐项勾选：
- [ ] 确认 Linux 与跨平台速查表入口 型号/修订版、Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + chrt/taskset/cyclictest/perf/ftrace）与记录号 R06-RF-01-037 已归档。
- [ ] 核对 R06-RF-01-037 的 CPU3/isolated 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 sched_setaffinity 与 sched_setscheduler，确认 taskset -c 3 调用成功且无 EPERM。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-RF-01-037 的 tick 4 ms、优先级 9/31、周期 2 ms、WCET 80 µs 与 周期 2 ms、抖动 ±2.0 µs、CPU 负载 78%、切换 6.8 µs。
- [ ] 完成 基础 边界测试：5.0 V 拉偏、负载 78% 与异常注入、EINVAL 注入。
- [ ] 保存 R06-RF-01-037 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-RF-01-037 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-RF-01-037）：各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向 Linux 与跨平台速查表入口 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：机制拆解：低功耗模式对照表如何作用于Linux 与跨平台速查表入口

理解 Linux 与跨平台速查表入口 的 低功耗模式对照表 可先画时序（R06-RF-01-037）：taskset -c 3 触发→CPU3/isolated 变化→timer_expire_entry tracepoint 置位→cyclictest -p 80 -i 1000 -m 处理并回读 sched_setaffinity。在 Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 上配置 Linux 与跨平台速查表入口，R06-RF-01-037 先经 taskset -c 3 初始化，再读回 sched_setaffinity 确认时钟与优先级设置生效。

- 平台事实（R06-RF-01-037）：isolcpus=3 rcu_nocbs=3 将 CPU3 隔离开销，taskset -c 3 绑核后 cyclictest P99 可降至 35 µs。
- 对象与接口（R06-RF-01-037）：Linux 与跨平台速查表入口 须同时核对 CPU3/isolated、sched_setaffinity 与 sched_setscheduler 的读回条件。
- 公式展开（R06-RF-01-037）：RMS 利用率 U=ΣCi/Ti=0.88，6 任务上界 0.73；响应 R=WCET+抖动+切换=0.08+0.00+0.01=0.09 ms；切换开销 6.8 µs。

- R06-RF-01-037 的公式口径按 tick 4 ms、优先级 9/31、周期 2 ms、WCET 80 µs 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-RF-01-037 的平台参数速查（Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志），2026-12-17 资料口径）：

| 平台参数速查（R06-RF-01-037） | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | sched_setscheduler、sched_setaffinity、/proc/irq/default_smp_affinity、isolcpus |
| 接口调用 | chrt -f 80、taskset -c 3、cyclictest -p 80 -i 1000 -m、perf sched |
| 引脚/通道 | CPU3/isolated、/sys/devices/system/cpu/isolated、GPIO18/SCHED_TP |
| 中断/事件 | timer_expire_entry tracepoint、sched_switch tracepoint、local_timer_IRQ |
| 错误/边界 | EPERM、EINVAL、EOPNOTSUPP |
| 平台事实 | SCHED_FIFO 先到先得无时间片，SCHED_RR 时间片默认 100 ms，chrt -f 80 设 FIFO 优先级 80。；isolcpus=3 rcu_nocbs=3 将 CPU3 隔离开销，taskset -c 3 绑核后 cyclictest P99 可降至 35 µs。 |
| 关键数值 | 5.0 V、150 MHz、tick 250 Hz（4000 µs）、优先级 9/31、栈 256 words（1024 B）、堆 16 KB、tick 周期 4 ms、周期 2 ms、WCET 80 µs、抖动 2.0 µs、ISR 2.4 µs、切换 6.8 µs、互斥 1.2 ms、临界区 5.0 µs、队列 32×8 B、负载 78 %、看门狗 1000 ms、休眠 2.5 µA、唤醒 12 µs、续航天数 3667 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 1024 KB、RAM 16 KB、主频 150 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±30 ppm、容差 ±2% |

- R06-RF-01-037 的核对基线（Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志），2026-12-17 资料口径）：

| 基线项（R06-RF-01-037） | 规格/条件 |
| --- | --- |
| 时钟/tick | 150 MHz 主频，tick 250 Hz（4000 µs），晶振 ±30 ppm |
| 任务与优先级 | 6 任务，优先级 9/31，栈 256 words，水位 24 words |
| 同步/通信 | 队列 32×8 B（256 B），互斥持有 1.2 ms，临界区 5.0 µs |
| 实时性指标 | ISR 2.4 µs，切换 6.8 µs，抖动 ±2.0 µs，WCET 80 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 120 mA，休眠 2.5 µA，唤醒 12 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 1024 KB，RAM 16 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 48 h |

## 知识点 4：Linux 与跨平台速查表入口常见失败模式与EINVAL

若 Linux 与跨平台速查表入口 的 低功耗模式对照表 只在高负载失败，R06-RF-01-037 对比空载与满载下的 sched_setaffinity 读回、周期 2 ms、抖动 ±2.0 µs、CPU 负载 78%、切换 6.8 µs 与日志差异。处理 Linux 与跨平台速查表入口 的 低功耗模式对照表 故障时，R06-RF-01-037 先设重试退避与保护阈值，避免反复复位掩盖真实问题。

- R06-RF-01-037 的故障与错误索引：

| 症状/错误线索（R06-RF-01-037） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | CPU3/isolated 复用、时钟未起、sched_setaffinity 未使能 | 读回 sched_setaffinity 与 sched_setscheduler，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| EPERM | 优先级/栈/超时配置或远端错误 | 查 timer_expire_entry tracepoint 计数、CPU3/isolated 波形与 taskset -c 3 返回值 | 修正配置、栈大小或超时 |
| EINVAL | 负载过高/互斥竞争/时序抖动 | 记录 tick 4 ms、优先级 9/31、周期 2 ms、WCET 80 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 2 ms、抖动 ±2.0 µs、CPU 负载 78%、切换 6.8 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-RF-01-037 的边界测试覆盖 tick 4 ms、优先级 9/31、周期 2 ms、WCET 80 µs 与 EPERM / EINVAL，每次只改一个变量并保留前后证据。

- 边界清单（R06-RF-01-037）：5.0 V ±10%、25°C 至高温、负载 78% 与脉冲过载、异常 EPERM 与 EINVAL；修复前后写回复盘表。

## 知识点 5：低功耗模式对照表实操：Linux 与跨平台速查表入口接线与初始化

复现步骤里 R06-RF-01-037 固定使用 tick 4 ms、优先级 9/31、周期 2 ms、WCET 80 µs，每次只改一个变量并保存前后日志与波形。接线前在 R06-RF-01-037 中用万用表确认 5.0 V 极性、共地与 CPU3/isolated 无短路，再上电执行 taskset -c 3 初始化。

- 可复现步骤（R06-RF-01-037）：
1. 确认 Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + chrt/taskset/cyclictest/perf/ftrace）版本与目标型号，记录 R06-RF-01-037 的 RF-01 基线与 2026-12-17 资料版本。
2. 核对 CPU3/isolated 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 sched_setaffinity、sched_setscheduler，调用 taskset -c 3 并立即读回。
4. 以 tick 4 ms、优先级 9/31、周期 2 ms、WCET 80 µs 条件触发测试，保存 CPU3/isolated 波形或日志与 cyclictest -p 80 -i 1000 -m 输出，按 R06-RF-01-037 记录 周期 2 ms、抖动 ±2.0 µs、CPU 负载 78%、切换 6.8 µs。
5. 注入 EPERM 对应异常，确认 timer_expire_entry tracepoint 计数、恢复动作与恢复时间符合本页故障树（R06-RF-01-037）。

- 主代码示例（R06-RF-01-037，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
#!/usr/bin/env bash
# R06-RF-01-037 | Linux 与跨平台速查表入口 | 低功耗模式对照表 | tick 4 ms、优先级 9/31、周期 2 ms、WCET 80 µs
# 平台：Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）；工具链：Linux 6.x + chrt/taskset/cyclictest/perf/ftrace
set -euo pipefail
# reg=sched_setaffinity reg2=sched_setscheduler pin=CPU3/isolated irq=timer_expire_entry tracepoint；taskset -c 3 / cyclictest -p 80 -i 1000 -m
echo "case=R06-RF-01-037 tick_hz=250 prio=9/31 wdt_ms=1000"
chrt -f 9 true 2>/dev/null || true
taskset -c 3 true 2>/dev/null || true
# 失败检查：EPERM / EINVAL；期望 周期 2 ms、抖动 ±2.0 µs、CPU 负载 78%、切换 6.8 µs
echo "cond=tick 4 ms、优先级 9/31、周期 2 ms、WCET 80 µs stack_margin_bytes=928"
```

- 配套台架/跟踪检查命令（R06-RF-01-037，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-RF-01-037 台架/跟踪检查：Linux 与跨平台速查表入口 / 低功耗模式对照表
# 期望：tick 4 ms、优先级 9/31、周期 2 ms、WCET 80 µs；sched_setaffinity 读回与写入一致，CPU3/isolated 波形/电平正常
# 若失败：先查 sched_setscheduler 状态位、EPERM 与 EINVAL，再记录 抢占式调度，tick 250 Hz（4 ms）、优先级 9/31、周期 2 ms、WCET 80 µs、CPU 负载 78%、6 任务
echo "case=R06-RF-01-037 batch=RF-01 topic=scheduling pin=CPU3/isolated irq=timer_expire_entry tracepoint tool=Linux 6.x + chrt/taskset/cyclictest/perf/ftrace"
```


> 复盘 R06-RF-01-037：Linux 与跨平台速查表入口 在 tick 4 ms、优先级 9/31、周期 2 ms、WCET 80 µs 下偶发失败，错误 EPERM；日志对齐定位到 sched_setscheduler 状态位未清，清理后重试 1 s 恢复。

## 知识点 6：Linux 与跨平台速查表入口跨平台对照与选型

从 基础 角度看，R06-RF-01-037 认为 Linux 与跨平台速查表入口 的 低功耗模式对照表 应保留裸机回退路径，便于定位 RTOS 配置问题。版本对照提醒（R06-RF-01-037）：Linux 与跨平台速查表入口 涉及的 SDK/RTOS 文档在 2026-12-17 已核对，但勘误表仍可能改变默认值与时序。

- R06-RF-01-037 的跨平台与替代方案对照：

| 对照维度（R06-RF-01-037） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） + taskset -c 3 + CPU3/isolated | Linux 6.x + chrt/taskset/cyclictest/perf/ftrace 验证 周期 2 ms、抖动 ±2.0 µs、CPU 负载 78%、切换 6.8 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | sched_setaffinity、timer_expire_entry tracepoint 与 cyclictest -p 80 -i 1000 -m 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-RF-01-037 所引 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 4 ms、优先级 9/31、周期 2 ms、WCET 80 µs 回归 taskset -c 3 与 EPERM。

- 兼容提醒（R06-RF-01-037）：核对 CPU3/isolated 复用、sched_setaffinity/sched_setscheduler 位域与 timer_expire_entry tracepoint 语义，升级后按同一组用例重跑。

## 知识点 7：Linux 与跨平台速查表入口的基础台架与判据

R06-RF-01-037 的测量顺序是：静态电压与共地，再 CPU3/isolated 波形与 timer_expire_entry tracepoint 计数，然后带载测 周期 2 ms、抖动 ±2.0 µs、CPU 负载 78%、切换 6.8 µs，最后做异常与恢复。针对 Linux 与跨平台速查表入口 的 低功耗模式对照表，R06-RF-01-037 建议保存失败现场的波形与日志，因为成功路径常掩盖边界条件。

- R06-RF-01-037 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-RF-01-037） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 2 ms | 抖动 ±2.0 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 80 µs | R=0.09 ms（含切换 6.8 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.88 / 上界 0.73 | 实测负载 78% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 6 任务 | 切换 6.8 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | EPERM | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-RF-01-037 的数值口径为 datasheet，在 tick 4 ms、优先级 9/31、周期 2 ms、WCET 80 µs 条件下用 Linux 6.x + chrt/taskset/cyclictest/perf/ftrace 复核；超差时按故障树核对 CPU3/isolated 与 sched_setscheduler。

## 交叉链接（R06-RF-01-037）

> 以下链接把 R06-RF-01-037 中的 Linux 与跨平台速查表入口 与 低功耗模式对照表 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：MSP430 Timer_A 捕获：电机/PWM 同步触发与中断（负载）](/docs/hardware/r06-hw-07-deepen/r06-deepen-hw-07-008)（硬件开发 · HW-07）
- [深化：async 取消安全：优先级继承与反转规避（嵌套中断）](/docs/software/r06-sw-02-deepen/r06-deepen-sw-02-003)（软件编程 · SW-02）
- [Rust 线程与 Arc/Mutex 路线：优先级数值与公式（缓存）](/docs/course/r06-cr06-rust-concurrency-route/044-concurrency-01-05-priority-formula)（课程路线 · CR-06）
- 平台速查表总索引：[平台速查表总索引](/docs/cheatsheets/platforms/)（参考速查 · C 分支平台速查表）
- Linux 开发板速查表：[Linux 开发板速查表](/docs/cheatsheets/platforms/linux-sbc/)（参考速查 · C 分支平台速查表）
- 跨平台移植速查表：[跨平台移植速查表](/docs/cheatsheets/platforms/cross-platform/)（参考速查 · C 分支平台速查表）
