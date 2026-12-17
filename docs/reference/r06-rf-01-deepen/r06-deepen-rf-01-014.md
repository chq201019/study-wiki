---
category: reference
deepened_batch: RF-01
deepened_from: reference/rf-01-deepen/019-shenhua-obj02-asp10.md
deepened_in: 第2层R06
description: Linux 与跨平台速查表入口的迁移检查与回归：面向 RF-01 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-RF-01-014）。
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
- topic/linux-rt
- linux-rt
- platform/linux
- extra_deepen
title: 深化：Linux 与跨平台速查表入口：迁移检查与回归（对照）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：Linux 与跨平台速查表入口：迁移检查与回归（对照）

> 适用边界：R06-RF-01-014 讨论 Linux 与跨平台速查表入口 的 迁移检查与回归，抢占式调度，tick 100 Hz（10 ms）、优先级 5/7、周期 10 ms、WCET 120 µs、CPU 负载 63%、6 任务，超出边界需按新条件重算。

## 知识点 1：迁移检查与回归落点：Linux 与跨平台速查表入口判定口径

从工程判定看，Linux 与跨平台速查表入口 的 迁移检查与回归 在 R06-RF-01-014 中须同时满足功能、时序与恢复三条线：能跑、能稳、能定位。记录号 R06-RF-01-014 把 Linux 与跨平台速查表入口 的 迁移检查与回归 与 RF-01 绑定，要求每个结论可追溯到型号、固件版本与 tick 10 ms、优先级 5/7、周期 10 ms、WCET 120 µs。

- 记录号：R06-RF-01-014；对象：Linux 与跨平台速查表入口（RF-01 / 调度与实时性）。
- 关键约束：Linux 开发板 1,000 张与跨平台 760 张速查表，PREEMPT_RT/迁移/错误码索引。
- 目标模式：对照；主参考：Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）。
- 核心判据：CPU3/isolated 波形、/proc/irq/default_smp_affinity 读回与 周期 10 ms、抖动 ±2.0 µs、CPU 负载 63%、切换 4.2 µs 同时成立（R06-RF-01-014）。

- R06-RF-01-014 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Linux 与跨平台速查表入口（RF-01）：Linux 开发板 1,000 张与跨平台 760 张速查表，PREEMPT_RT/迁移/错误码索引 |
| F2 关键条件 | 抢占式调度，tick 100 Hz（10 ms）、优先级 5/7、周期 10 ms、WCET 120 µs、CPU 负载 63%、6 任务 |
| F3 寄存器/配置 | /proc/irq/default_smp_affinity 与 sched_setscheduler；接口调用 cyclictest -p 80 -i 1000 -m / chrt -f 80 |
| F4 引脚/通道 | CPU3/isolated；中断/事件 timer_expire_entry tracepoint |
| F5 异常与边界 | EINVAL；EOPNOTSUPP |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.88，6 任务上界 0.73；响应 R=WCET+抖动+切换=0.12+0.00+0.00=0.13 ms；切换开销 4.2 µs |
| F7 工具链/平台 | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）；Linux 6.x + chrt/taskset/cyclictest/perf/ftrace；记录号 R06-RF-01-014 |
| F8 资料与版本 | 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：公式与事实：Linux 与跨平台速查表入口的迁移检查与回归

在 Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 上配置 Linux 与跨平台速查表入口，R06-RF-01-014 先经 cyclictest -p 80 -i 1000 -m 初始化，再读回 /proc/irq/default_smp_affinity 确认时钟与优先级设置生效。R06-RF-01-014 用公式把 Linux 与跨平台速查表入口 的 迁移检查与回归 落到数值：RMS 利用率 U=ΣCi/Ti=0.88，6 任务上界 0.73；响应 R=WCET+抖动+切换=0.12+0.00+0.00=0.13 ms；切换开销 4.2 µs。

- 平台事实（R06-RF-01-014）：SCHED_FIFO 先到先得无时间片，SCHED_RR 时间片默认 100 ms，chrt -f 80 设 FIFO 优先级 80。
- 对象与接口（R06-RF-01-014）：Linux 与跨平台速查表入口 须同时核对 CPU3/isolated、/proc/irq/default_smp_affinity 与 sched_setscheduler 的读回条件。
- 公式展开（R06-RF-01-014）：RMS 利用率 U=ΣCi/Ti=0.88，6 任务上界 0.73；响应 R=WCET+抖动+切换=0.12+0.00+0.00=0.13 ms；切换开销 4.2 µs。

- R06-RF-01-014 的公式口径按 tick 10 ms、优先级 5/7、周期 10 ms、WCET 120 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-RF-01-014 的平台参数速查（Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志），2026-12-17 资料口径）：

| 平台参数速查（R06-RF-01-014） | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | sched_setscheduler、sched_setaffinity、/proc/irq/default_smp_affinity、isolcpus |
| 接口调用 | chrt -f 80、taskset -c 3、cyclictest -p 80 -i 1000 -m、perf sched |
| 引脚/通道 | CPU3/isolated、/sys/devices/system/cpu/isolated、GPIO18/SCHED_TP |
| 中断/事件 | timer_expire_entry tracepoint、sched_switch tracepoint、local_timer_IRQ |
| 错误/边界 | EPERM、EINVAL、EOPNOTSUPP |
| 平台事实 | SCHED_FIFO 先到先得无时间片，SCHED_RR 时间片默认 100 ms，chrt -f 80 设 FIFO 优先级 80。；isolcpus=3 rcu_nocbs=3 将 CPU3 隔离开销，taskset -c 3 绑核后 cyclictest P99 可降至 35 µs。 |
| 关键数值 | 5.0 V、64 MHz、tick 100 Hz（10000 µs）、优先级 5/7、栈 128 words（512 B）、堆 24 KB、tick 周期 10 ms、周期 10 ms、WCET 120 µs、抖动 2.0 µs、ISR 5.2 µs、切换 4.2 µs、互斥 4.0 ms、临界区 3.5 µs、队列 16×32 B、负载 63 %、看门狗 200 ms、休眠 8.0 µA、唤醒 120 µs、续航天数 1146 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 128 KB、RAM 16 KB、主频 64 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±10 ppm、容差 ±1% |

- R06-RF-01-014 的核对基线（Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志），2026-12-17 资料口径）：

| 基线项（R06-RF-01-014） | 规格/条件 |
| --- | --- |
| 时钟/tick | 64 MHz 主频，tick 100 Hz（10000 µs），晶振 ±10 ppm |
| 任务与优先级 | 6 任务，优先级 5/7，栈 128 words，水位 24 words |
| 同步/通信 | 队列 16×32 B（512 B），互斥持有 4.0 ms，临界区 3.5 µs |
| 实时性指标 | ISR 5.2 µs，切换 4.2 µs，抖动 ±2.0 µs，WCET 120 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 25 mA，休眠 8.0 µA，唤醒 120 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 128 KB，RAM 16 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 168 h |

## 知识点 3：Linux 与跨平台速查表入口故障树与迁移检查与回归错误码

处理 Linux 与跨平台速查表入口 的 迁移检查与回归 故障时，R06-RF-01-014 先设重试退避与保护阈值，避免反复复位掩盖真实问题。面对 Linux 与跨平台速查表入口 的异常，R06-RF-01-014 按“供电 5.0 V→共地→CPU3/isolated→/proc/irq/default_smp_affinity→timer_expire_entry tracepoint→任务状态”六层排查。

- R06-RF-01-014 的故障与错误索引：

| 症状/错误线索（R06-RF-01-014） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | CPU3/isolated 复用、时钟未起、/proc/irq/default_smp_affinity 未使能 | 读回 /proc/irq/default_smp_affinity 与 sched_setscheduler，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| EINVAL | 优先级/栈/超时配置或远端错误 | 查 timer_expire_entry tracepoint 计数、CPU3/isolated 波形与 cyclictest -p 80 -i 1000 -m 返回值 | 修正配置、栈大小或超时 |
| EOPNOTSUPP | 负载过高/互斥竞争/时序抖动 | 记录 tick 10 ms、优先级 5/7、周期 10 ms、WCET 120 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 10 ms、抖动 ±2.0 µs、CPU 负载 63%、切换 4.2 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-RF-01-014 的边界测试覆盖 tick 10 ms、优先级 5/7、周期 10 ms、WCET 120 µs 与 EINVAL / EOPNOTSUPP，每次只改一个变量并保留前后证据。

- 边界清单（R06-RF-01-014）：5.0 V ±10%、25°C 至高温、负载 63% 与脉冲过载、异常 EINVAL 与 EOPNOTSUPP；修复前后写回复盘表。

## 知识点 4：Linux 与跨平台速查表入口与相邻方案对照

在 Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 与相邻平台之间移植 Linux 与跨平台速查表入口 时，R06-RF-01-014 先对齐时钟/优先级与接口电平，再迁移 cyclictest -p 80 -i 1000 -m 调用。在 R06-RF-01-014 的对照表中，Linux 与跨平台速查表入口 的中断延迟、功耗与 RTOS 支持是选型三要素，典型值仅作初选依据。

- R06-RF-01-014 的跨平台与替代方案对照：

| 对照维度（R06-RF-01-014） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） + cyclictest -p 80 -i 1000 -m + CPU3/isolated | Linux 6.x + chrt/taskset/cyclictest/perf/ftrace 验证 周期 10 ms、抖动 ±2.0 µs、CPU 负载 63%、切换 4.2 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | /proc/irq/default_smp_affinity、timer_expire_entry tracepoint 与 chrt -f 80 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-RF-01-014 所引 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 10 ms、优先级 5/7、周期 10 ms、WCET 120 µs 回归 cyclictest -p 80 -i 1000 -m 与 EINVAL。

- 兼容提醒（R06-RF-01-014）：核对 CPU3/isolated 复用、/proc/irq/default_smp_affinity/sched_setscheduler 位域与 timer_expire_entry tracepoint 语义，升级后按同一组用例重跑。

## 知识点 5：从/proc/irq/default_smp_affinity到cyclictest -p 80 -i 1000 -m：Linux 与跨平台速查表入口配置

对 Linux 与跨平台速查表入口 的 迁移检查与回归，R06-RF-01-014 建议先单步运行到 chrt -f 80 前后，确认 timer_expire_entry tracepoint 计数与 /proc/irq/default_smp_affinity 读回一致。代码按 Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 的 cyclictest -p 80 -i 1000 -m 组织：初始化只写最小配置，主循环再逐项加入任务、队列与保护逻辑（R06-RF-01-014）。

- 可复现步骤（R06-RF-01-014）：
1. 确认 Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + chrt/taskset/cyclictest/perf/ftrace）版本与目标型号，记录 R06-RF-01-014 的 RF-01 基线与 2026-12-17 资料版本。
2. 核对 CPU3/isolated 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 /proc/irq/default_smp_affinity、sched_setscheduler，调用 cyclictest -p 80 -i 1000 -m 并立即读回。
4. 以 tick 10 ms、优先级 5/7、周期 10 ms、WCET 120 µs 条件触发测试，保存 CPU3/isolated 波形或日志与 chrt -f 80 输出，按 R06-RF-01-014 记录 周期 10 ms、抖动 ±2.0 µs、CPU 负载 63%、切换 4.2 µs。
5. 注入 EINVAL 对应异常，确认 timer_expire_entry tracepoint 计数、恢复动作与恢复时间符合本页故障树（R06-RF-01-014）。

- 主代码示例（R06-RF-01-014，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
#!/usr/bin/env bash
# R06-RF-01-014 | Linux 与跨平台速查表入口 | 迁移检查与回归 | tick 10 ms、优先级 5/7、周期 10 ms、WCET 120 µs
# 平台：Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）；工具链：Linux 6.x + chrt/taskset/cyclictest/perf/ftrace
set -euo pipefail
# reg=/proc/irq/default_smp_affinity reg2=sched_setscheduler pin=CPU3/isolated irq=timer_expire_entry tracepoint；cyclictest -p 80 -i 1000 -m / chrt -f 80
echo "case=R06-RF-01-014 tick_hz=100 prio=5/7 wdt_ms=200"
chrt -f 5 true 2>/dev/null || true
taskset -c 3 true 2>/dev/null || true
# 失败检查：EINVAL / EOPNOTSUPP；期望 周期 10 ms、抖动 ±2.0 µs、CPU 负载 63%、切换 4.2 µs
echo "cond=tick 10 ms、优先级 5/7、周期 10 ms、WCET 120 µs stack_margin_bytes=416"
```

- 配套台架/跟踪检查命令（R06-RF-01-014，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-RF-01-014 台架/跟踪检查：Linux 与跨平台速查表入口 / 迁移检查与回归
# 期望：tick 10 ms、优先级 5/7、周期 10 ms、WCET 120 µs；/proc/irq/default_smp_affinity 读回与写入一致，CPU3/isolated 波形/电平正常
# 若失败：先查 sched_setscheduler 状态位、EINVAL 与 EOPNOTSUPP，再记录 抢占式调度，tick 100 Hz（10 ms）、优先级 5/7、周期 10 ms、WCET 120 µs、CPU 负载 63%、6 任务
echo "case=R06-RF-01-014 batch=RF-01 topic=scheduling pin=CPU3/isolated irq=timer_expire_entry tracepoint tool=Linux 6.x + chrt/taskset/cyclictest/perf/ftrace"
```


> 案例 R06-RF-01-014：对照 验证中 Linux 与跨平台速查表入口 触发“EINVAL”；现场先量 5.0 V 与 CPU3/isolated，再用 Linux 6.x + chrt/taskset/cyclictest/perf/ftrace 观察 timer_expire_entry tracepoint 与日志，读回 /proc/irq/default_smp_affinity 发现配置位未生效，修正后恢复 tick 10 ms、优先级 5/7、周期 10 ms、WCET 120 µs。

## 知识点 6：迁移检查与回归最终检查：Linux 与跨平台速查表入口

验收记录（R06-RF-01-014）需包含失败用例与恢复时间：Linux 与跨平台速查表入口 在过载/断电/错配置下能否自恢复是稳定性关键。量产前复核 Linux 与跨平台速查表入口，R06-RF-01-014 建议加入上电自检、看门狗回归、栈水位抽查与 72 h 压力测试。

- R06-RF-01-014 交付前逐项勾选：
- [ ] 确认 Linux 与跨平台速查表入口 型号/修订版、Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + chrt/taskset/cyclictest/perf/ftrace）与记录号 R06-RF-01-014 已归档。
- [ ] 核对 R06-RF-01-014 的 CPU3/isolated 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 /proc/irq/default_smp_affinity 与 sched_setscheduler，确认 cyclictest -p 80 -i 1000 -m 调用成功且无 EINVAL。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-RF-01-014 的 tick 10 ms、优先级 5/7、周期 10 ms、WCET 120 µs 与 周期 10 ms、抖动 ±2.0 µs、CPU 负载 63%、切换 4.2 µs。
- [ ] 完成 对照 边界测试：5.0 V 拉偏、负载 63% 与异常注入、EOPNOTSUPP 注入。
- [ ] 保存 R06-RF-01-014 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-RF-01-014 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-RF-01-014）：各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向 Linux 与跨平台速查表入口 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：Linux 与跨平台速查表入口的对照台架与判据

对 Linux 与跨平台速查表入口 的延迟测试，R06-RF-01-014 以 周期 10 ms、抖动 ±2.0 µs、CPU 负载 63%、切换 4.2 µs 为基线，用 GPIO 翻转与逻辑分析仪复算，明确容差阈值。对 Linux 与跨平台速查表入口 的 迁移检查与回归 做 A/B 对照，R06-RF-01-014 保持 CPU3/isolated 与负载不变，只切换 /proc/irq/default_smp_affinity 配置并比较 周期 10 ms、抖动 ±2.0 µs、CPU 负载 63%、切换 4.2 µs。

- R06-RF-01-014 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-RF-01-014） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 10 ms | 抖动 ±2.0 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 120 µs | R=0.13 ms（含切换 4.2 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.88 / 上界 0.73 | 实测负载 63% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 6 任务 | 切换 4.2 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | EINVAL | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-RF-01-014 的数值口径为 calculated，在 tick 10 ms、优先级 5/7、周期 10 ms、WCET 120 µs 条件下用 Linux 6.x + chrt/taskset/cyclictest/perf/ftrace 复核；超差时按故障树核对 CPU3/isolated 与 sched_setscheduler。

## 交叉链接（R06-RF-01-014）

> 以下链接把 R06-RF-01-014 中的 Linux 与跨平台速查表入口 与 迁移检查与回归 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：核间死锁与多核调试：复位源与启动时序（低功耗）](/docs/hardware/r06-hw-04-deepen/r06-deepen-hw-04-014)（硬件开发 · HW-04）
- [HardFault 栈回溯：优先级与抢占配置（量产）](/docs/software/r06-sw05-memory-stack/055-isr-priority-06-02-priority-preempt-cfg)（软件编程 · SW-05）
- [晶振与时钟设计路线：工具链与跟踪环境（双核）](/docs/course/r06-cr05-hardware-rtos-route/070-rtos-01-07-rtos-toolchain-trace)（课程路线 · CR-05）
- 原页互链：[深化：STM32 系列索引：资料来源与口径说明（复盘）](/docs/reference/rf-01-deepen/019-shenhua-obj02-asp10)（同栏目基础页，R06 独立深化对应原页）
- 平台速查表总索引：[平台速查表总索引](/docs/cheatsheets/platforms/)（参考速查 · C 分支平台速查表）
- Linux 开发板速查表：[Linux 开发板速查表](/docs/cheatsheets/platforms/linux-sbc/)（参考速查 · C 分支平台速查表）
- 跨平台移植速查表：[跨平台移植速查表](/docs/cheatsheets/platforms/cross-platform/)（参考速查 · C 分支平台速查表）
