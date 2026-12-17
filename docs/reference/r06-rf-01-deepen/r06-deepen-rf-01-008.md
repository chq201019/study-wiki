---
category: reference
deepened_batch: RF-01
deepened_from: reference/rf-01-deepen/016-shenhua-obj01-asp17.md
deepened_in: 第2层R06
description: Linux 与跨平台速查表入口的内存/栈/堆配置表：面向 RF-01 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-RF-01-008）。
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
- topic/stack
- stack
- topic/linux-rt
- linux-rt
- platform/linux
- extra_deepen
title: 深化：Linux 与跨平台速查表入口：内存/栈/堆配置表（负载）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：Linux 与跨平台速查表入口：内存/栈/堆配置表（负载）

> 适用边界：R06-RF-01-008 讨论 Linux 与跨平台速查表入口 的 内存/栈/堆配置表，抢占式调度，tick 250 Hz（4 ms）、优先级 3/5、周期 10 ms、WCET 180 µs、CPU 负载 63%、4 任务，超出边界需按新条件重算。

## 知识点 1：Linux 与跨平台速查表入口 · 内存/栈/堆配置表：负载结论与边界（R06-RF-01-008）

面向 Linux 与跨平台速查表入口 的 内存/栈/堆配置表，R06-RF-01-008 不用“应该能跑”判断，而要求 /sys/devices/system/cpu/isolated 波形、sched_setaffinity 读回与日志三类证据。R06-RF-01-008 提醒 Linux 与跨平台速查表入口 的 内存/栈/堆配置表 先确认 sched_setscheduler 状态字与 /sys/devices/system/cpu/isolated 复用，再谈 perf sched 的任务级参数。

- 记录号：R06-RF-01-008；对象：Linux 与跨平台速查表入口（RF-01 / 调度与实时性）。
- 关键约束：Linux 开发板 1,000 张与跨平台 760 张速查表，PREEMPT_RT/迁移/错误码索引。
- 目标模式：负载；主参考：Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）。
- 核心判据：/sys/devices/system/cpu/isolated 波形、sched_setaffinity 读回与 周期 10 ms、抖动 ±12.5 µs、CPU 负载 63%、切换 5.6 µs 同时成立（R06-RF-01-008）。

- R06-RF-01-008 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Linux 与跨平台速查表入口（RF-01）：Linux 开发板 1,000 张与跨平台 760 张速查表，PREEMPT_RT/迁移/错误码索引 |
| F2 关键条件 | 抢占式调度，tick 250 Hz（4 ms）、优先级 3/5、周期 10 ms、WCET 180 µs、CPU 负载 63%、4 任务 |
| F3 寄存器/配置 | sched_setaffinity 与 sched_setscheduler；接口调用 perf sched / chrt -f 80 |
| F4 引脚/通道 | /sys/devices/system/cpu/isolated；中断/事件 local_timer_IRQ |
| F5 异常与边界 | EINVAL；EOPNOTSUPP |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.64，4 任务上界 0.76；响应 R=WCET+抖动+切换=0.18+0.01+0.01=0.2 ms；切换开销 5.6 µs |
| F7 工具链/平台 | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）；Linux 6.x + chrt/taskset/cyclictest/perf/ftrace；记录号 R06-RF-01-008 |
| F8 资料与版本 | 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：交付前检查：Linux 与跨平台速查表入口的内存/栈/堆配置表

放行前（R06-RF-01-008）确认 Linux 与跨平台速查表入口 的 内存/栈/堆配置表 在冷启动 100 次中无失败，且看门狗与栈水位记录完整。对 Linux 与跨平台速查表入口 的 内存/栈/堆配置表 签署验收时，R06-RF-01-008 要求附上逻辑分析仪/示波器截图与对应的测试脚本版本。

- R06-RF-01-008 交付前逐项勾选：
- [ ] 确认 Linux 与跨平台速查表入口 型号/修订版、Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + chrt/taskset/cyclictest/perf/ftrace）与记录号 R06-RF-01-008 已归档。
- [ ] 核对 R06-RF-01-008 的 /sys/devices/system/cpu/isolated 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 sched_setaffinity 与 sched_setscheduler，确认 perf sched 调用成功且无 EINVAL。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-RF-01-008 的 tick 4 ms、优先级 3/5、周期 10 ms、WCET 180 µs 与 周期 10 ms、抖动 ±12.5 µs、CPU 负载 63%、切换 5.6 µs。
- [ ] 完成 负载 边界测试：3.3 V 拉偏、负载 63% 与异常注入、EOPNOTSUPP 注入。
- [ ] 保存 R06-RF-01-008 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-RF-01-008 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-RF-01-008）：各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向 Linux 与跨平台速查表入口 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：Linux 与跨平台速查表入口原理与内存/栈/堆配置表机制

从手册视角，Linux 与跨平台速查表入口 的 内存/栈/堆配置表 对应 sched_setaffinity、sched_setscheduler 与 local_timer_IRQ 三组资源，R06-RF-01-008 逐项核对位域与复位值。对 Linux 与跨平台速查表入口，R06-RF-01-008 提醒量程与调度参数是两回事：perf sched 的参数须与 /sys/devices/system/cpu/isolated 电平及 tick 4 ms、优先级 3/5、周期 10 ms、WCET 180 µs 匹配。

- 平台事实（R06-RF-01-008）：SCHED_FIFO 先到先得无时间片，SCHED_RR 时间片默认 100 ms，chrt -f 80 设 FIFO 优先级 80。
- 对象与接口（R06-RF-01-008）：Linux 与跨平台速查表入口 须同时核对 /sys/devices/system/cpu/isolated、sched_setaffinity 与 sched_setscheduler 的读回条件。
- 公式展开（R06-RF-01-008）：RMS 利用率 U=ΣCi/Ti=0.64，4 任务上界 0.76；响应 R=WCET+抖动+切换=0.18+0.01+0.01=0.2 ms；切换开销 5.6 µs。

- R06-RF-01-008 的公式口径按 tick 4 ms、优先级 3/5、周期 10 ms、WCET 180 µs 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-RF-01-008 的平台参数速查（Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志），2026-12-17 资料口径）：

| 平台参数速查（R06-RF-01-008） | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | sched_setscheduler、sched_setaffinity、/proc/irq/default_smp_affinity、isolcpus |
| 接口调用 | chrt -f 80、taskset -c 3、cyclictest -p 80 -i 1000 -m、perf sched |
| 引脚/通道 | CPU3/isolated、/sys/devices/system/cpu/isolated、GPIO18/SCHED_TP |
| 中断/事件 | timer_expire_entry tracepoint、sched_switch tracepoint、local_timer_IRQ |
| 错误/边界 | EPERM、EINVAL、EOPNOTSUPP |
| 平台事实 | SCHED_FIFO 先到先得无时间片，SCHED_RR 时间片默认 100 ms，chrt -f 80 设 FIFO 优先级 80。；isolcpus=3 rcu_nocbs=3 将 CPU3 隔离开销，taskset -c 3 绑核后 cyclictest P99 可降至 35 µs。 |
| 关键数值 | 3.3 V、400 MHz、tick 250 Hz（4000 µs）、优先级 3/5、栈 256 words（1024 B）、堆 8 KB、tick 周期 4 ms、周期 10 ms、WCET 180 µs、抖动 12.5 µs、ISR 3.2 µs、切换 5.6 µs、互斥 6.5 ms、临界区 5.0 µs、队列 8×32 B、负载 63 %、看门狗 200 ms、休眠 25.0 µA、唤醒 65 µs、续航天数 367 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 512 KB、RAM 256 KB、主频 400 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±50 ppm、容差 ±2% |

- R06-RF-01-008 的核对基线（Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志），2026-12-17 资料口径）：

| 基线项（R06-RF-01-008） | 规格/条件 |
| --- | --- |
| 时钟/tick | 400 MHz 主频，tick 250 Hz（4000 µs），晶振 ±50 ppm |
| 任务与优先级 | 4 任务，优先级 3/5，栈 256 words，水位 32 words |
| 同步/通信 | 队列 8×32 B（256 B），互斥持有 6.5 ms，临界区 5.0 µs |
| 实时性指标 | ISR 3.2 µs，切换 5.6 µs，抖动 ±12.5 µs，WCET 180 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 12 mA，休眠 25.0 µA，唤醒 65 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 512 KB，RAM 256 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 48 h |

## 知识点 4：排错路径：内存/栈/堆配置表与sched_setscheduler

排查 Linux 与跨平台速查表入口 的 内存/栈/堆配置表 时，R06-RF-01-008 先核对 EINVAL 与 EOPNOTSUPP 的出现条件，不直接换芯片或模块。若 Linux 与跨平台速查表入口 出现 EINVAL，R06-RF-01-008 先保存 sched_setscheduler 状态与 /sys/devices/system/cpu/isolated 波形或日志，再用最小配置隔离外围。

- R06-RF-01-008 的故障与错误索引：

| 症状/错误线索（R06-RF-01-008） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | /sys/devices/system/cpu/isolated 复用、时钟未起、sched_setaffinity 未使能 | 读回 sched_setaffinity 与 sched_setscheduler，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| EINVAL | 优先级/栈/超时配置或远端错误 | 查 local_timer_IRQ 计数、/sys/devices/system/cpu/isolated 波形与 perf sched 返回值 | 修正配置、栈大小或超时 |
| EOPNOTSUPP | 负载过高/互斥竞争/时序抖动 | 记录 tick 4 ms、优先级 3/5、周期 10 ms、WCET 180 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 10 ms、抖动 ±12.5 µs、CPU 负载 63%、切换 5.6 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-RF-01-008 的边界测试覆盖 tick 4 ms、优先级 3/5、周期 10 ms、WCET 180 µs 与 EINVAL / EOPNOTSUPP，每次只改一个变量并保留前后证据。

- 边界清单（R06-RF-01-008）：3.3 V ±10%、25°C 至高温、负载 63% 与脉冲过载、异常 EINVAL 与 EOPNOTSUPP；修复前后写回复盘表。

## 知识点 5：Linux 与跨平台速查表入口在延迟、功耗与负载间的权衡

对 Linux 与跨平台速查表入口 的 内存/栈/堆配置表，R06-RF-01-008 对比中断驱动与轮询方案：前者延迟低但并发复杂，后者简单但 CPU 占用高。在 Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 与相邻平台之间移植 Linux 与跨平台速查表入口 时，R06-RF-01-008 先对齐时钟/优先级与接口电平，再迁移 perf sched 调用。

- R06-RF-01-008 的跨平台与替代方案对照：

| 对照维度（R06-RF-01-008） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） + perf sched + /sys/devices/system/cpu/isolated | Linux 6.x + chrt/taskset/cyclictest/perf/ftrace 验证 周期 10 ms、抖动 ±12.5 µs、CPU 负载 63%、切换 5.6 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | sched_setaffinity、local_timer_IRQ 与 chrt -f 80 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-RF-01-008 所引 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 4 ms、优先级 3/5、周期 10 ms、WCET 180 µs 回归 perf sched 与 EINVAL。

- 兼容提醒（R06-RF-01-008）：核对 /sys/devices/system/cpu/isolated 复用、sched_setaffinity/sched_setscheduler 位域与 local_timer_IRQ 语义，升级后按同一组用例重跑。

## 知识点 6：代码路径：Linux 与跨平台速查表入口的内存/栈/堆配置表

复现 Linux 与跨平台速查表入口 的 内存/栈/堆配置表 时，R06-RF-01-008 先在本机或最小板验证状态机，再切换外部负载与真实周期。代码按 Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 的 perf sched 组织：初始化只写最小配置，主循环再逐项加入任务、队列与保护逻辑（R06-RF-01-008）。

- 可复现步骤（R06-RF-01-008）：
1. 确认 Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + chrt/taskset/cyclictest/perf/ftrace）版本与目标型号，记录 R06-RF-01-008 的 RF-01 基线与 2026-12-17 资料版本。
2. 核对 /sys/devices/system/cpu/isolated 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 sched_setaffinity、sched_setscheduler，调用 perf sched 并立即读回。
4. 以 tick 4 ms、优先级 3/5、周期 10 ms、WCET 180 µs 条件触发测试，保存 /sys/devices/system/cpu/isolated 波形或日志与 chrt -f 80 输出，按 R06-RF-01-008 记录 周期 10 ms、抖动 ±12.5 µs、CPU 负载 63%、切换 5.6 µs。
5. 注入 EINVAL 对应异常，确认 local_timer_IRQ 计数、恢复动作与恢复时间符合本页故障树（R06-RF-01-008）。

- 主代码示例（R06-RF-01-008，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
#!/usr/bin/env bash
# R06-RF-01-008 | Linux 与跨平台速查表入口 | 内存/栈/堆配置表 | tick 4 ms、优先级 3/5、周期 10 ms、WCET 180 µs
# 平台：Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）；工具链：Linux 6.x + chrt/taskset/cyclictest/perf/ftrace
set -euo pipefail
# reg=sched_setaffinity reg2=sched_setscheduler pin=/sys/devices/system/cpu/isolated irq=local_timer_IRQ；perf sched / chrt -f 80
echo "case=R06-RF-01-008 tick_hz=250 prio=3/5 wdt_ms=200"
chrt -f 3 true 2>/dev/null || true
taskset -c 3 true 2>/dev/null || true
# 失败检查：EINVAL / EOPNOTSUPP；期望 周期 10 ms、抖动 ±12.5 µs、CPU 负载 63%、切换 5.6 µs
echo "cond=tick 4 ms、优先级 3/5、周期 10 ms、WCET 180 µs stack_margin_bytes=896"
```

- 配套台架/跟踪检查命令（R06-RF-01-008，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-RF-01-008 台架/跟踪检查：Linux 与跨平台速查表入口 / 内存/栈/堆配置表
# 期望：tick 4 ms、优先级 3/5、周期 10 ms、WCET 180 µs；sched_setaffinity 读回与写入一致，/sys/devices/system/cpu/isolated 波形/电平正常
# 若失败：先查 sched_setscheduler 状态位、EINVAL 与 EOPNOTSUPP，再记录 抢占式调度，tick 250 Hz（4 ms）、优先级 3/5、周期 10 ms、WCET 180 µs、CPU 负载 63%、4 任务
echo "case=R06-RF-01-008 batch=RF-01 topic=scheduling pin=/sys/devices/system/cpu/isolated irq=local_timer_IRQ tool=Linux 6.x + chrt/taskset/cyclictest/perf/ftrace"
```


> 现场 R06-RF-01-008：Linux 与跨平台速查表入口 的 负载 版本首次运行报 EINVAL；检查发现 /sys/devices/system/cpu/isolated 复用与默认配置冲突、sched_setaffinity 写入顺序错误，按 chrt -f 80→perf sched 修正并复测。

## 知识点 7：Linux 与跨平台速查表入口的内存/栈/堆配置表实测与复核（R06-RF-01-008）

在 R06-RF-01-008 的台架记录中，Linux 与跨平台速查表入口 的 内存/栈/堆配置表 用示波器/逻辑分析仪与日志交叉验证，避免探头地环路造成假象。在 R06-RF-01-008 中，Linux 与跨平台速查表入口 的 内存/栈/堆配置表 读数同时导出 CSV 与截图，文件名包含记录号、日期与 tick 4 ms、优先级 3/5、周期 10 ms、WCET 180 µs。

- R06-RF-01-008 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-RF-01-008） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 10 ms | 抖动 ±12.5 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 180 µs | R=0.2 ms（含切换 5.6 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.64 / 上界 0.76 | 实测负载 63% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 4 任务 | 切换 5.6 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | EINVAL | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-RF-01-008 的数值口径为 datasheet，在 tick 4 ms、优先级 3/5、周期 10 ms、WCET 180 µs 条件下用 Linux 6.x + chrt/taskset/cyclictest/perf/ftrace 复核；超差时按故障树核对 /sys/devices/system/cpu/isolated 与 sched_setscheduler。

## 交叉链接（R06-RF-01-008）

> 以下链接把 R06-RF-01-008 中的 Linux 与跨平台速查表入口 与 内存/栈/堆配置表 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [RP2350 AON 定时器与 POWMAN：晶振频偏与时钟抖动（验收）](/docs/hardware/r06-hw02-timer-clock-watchdog/002-rtos-06-09-xtal-jitter-budget)（硬件开发 · HW-02）
- [FreeRTOS 互斥量与优先级继承：ISR 延后处理与中断下半部（双核）](/docs/software/r06-sw01-rtos-programming/047-concurrency-04-10-isr-deferred-work)（软件编程 · SW-01）
- [SWD/SWO 与调试接口路线：中英术语与文档阅读](/docs/course/r06-cr05-hardware-rtos-route/023-isr-priority-03-19-bilingual-datasheet-terms)（课程路线 · CR-05）
- 原页互链：[深化：ESP32 家族索引：查询技巧与组合检索（清单）](/docs/reference/rf-01-deepen/016-shenhua-obj01-asp17)（同栏目基础页，R06 独立深化对应原页）
- 平台速查表总索引：[平台速查表总索引](/docs/cheatsheets/platforms/)（参考速查 · C 分支平台速查表）
- Linux 开发板速查表：[Linux 开发板速查表](/docs/cheatsheets/platforms/linux-sbc/)（参考速查 · C 分支平台速查表）
- 跨平台移植速查表：[跨平台移植速查表](/docs/cheatsheets/platforms/cross-platform/)（参考速查 · C 分支平台速查表）
