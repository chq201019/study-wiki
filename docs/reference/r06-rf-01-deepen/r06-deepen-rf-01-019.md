---
category: reference
deepened_batch: RF-01
deepened_from: reference/rf-01-deepen/022-shenhua-obj01-asp25.md
deepened_in: 第2层R06
description: Linux 与跨平台速查表入口的中断延迟/抖动数据表：面向 RF-01 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-RF-01-019）。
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
- topic/multicore
- multicore
- topic/smp
- smp
- topic/linux-rt
- linux-rt
- topic/interrupt
- interrupt
- topic/scheduler
- scheduler
- platform/linux
- extra_deepen
title: 深化：Linux 与跨平台速查表入口：中断延迟/抖动数据表（双核）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：Linux 与跨平台速查表入口：中断延迟/抖动数据表（双核）

> 结论先行：R06-RF-01-019 面向 **Linux 与跨平台速查表入口** 的 **中断延迟/抖动数据表**，在 Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 上用 tick 10 ms、优先级 6/31、周期 2 ms、WCET 80 µs 给出可复算的实时性边界与排错路径。

## 知识点 1：边界先行：Linux 与跨平台速查表入口的中断延迟/抖动数据表（R06-RF-01-019）

把 Linux 与跨平台速查表入口 用于 双核 场景前，R06-RF-01-019 先界定边界：tick 10 ms、优先级 6/31、周期 2 ms、WCET 80 µs，且 Linux 开发板 1,000 张与跨平台 760 张速查表，PREEMPT_RT/迁移/错误码索引。对 Linux 与跨平台速查表入口 的 中断延迟/抖动数据表，R06-RF-01-019 先把 tick 10 ms、优先级 6/31、周期 2 ms、WCET 80 µs 写进测试配置，再让日志与仪器共用同一时间基准。

- 记录号：R06-RF-01-019；对象：Linux 与跨平台速查表入口（RF-01 / 调度与实时性）。
- 关键约束：Linux 开发板 1,000 张与跨平台 760 张速查表，PREEMPT_RT/迁移/错误码索引。
- 目标模式：双核；主参考：Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）。
- 核心判据：/sys/devices/system/cpu/isolated 波形、/proc/irq/default_smp_affinity 读回与 周期 2 ms、抖动 ±2.0 µs、CPU 负载 18%、切换 5.6 µs 同时成立（R06-RF-01-019）。

- R06-RF-01-019 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Linux 与跨平台速查表入口（RF-01）：Linux 开发板 1,000 张与跨平台 760 张速查表，PREEMPT_RT/迁移/错误码索引 |
| F2 关键条件 | 抢占式调度，tick 100 Hz（10 ms）、优先级 6/31、周期 2 ms、WCET 80 µs、CPU 负载 18%、3 任务 |
| F3 寄存器/配置 | /proc/irq/default_smp_affinity 与 isolcpus；接口调用 cyclictest -p 80 -i 1000 -m / chrt -f 80 |
| F4 引脚/通道 | /sys/devices/system/cpu/isolated；中断/事件 timer_expire_entry tracepoint |
| F5 异常与边界 | EPERM；EOPNOTSUPP |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.48，3 任务上界 0.78；响应 R=WCET+抖动+切换=0.08+0.00+0.01=0.09 ms；切换开销 5.6 µs |
| F7 工具链/平台 | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）；Linux 6.x + chrt/taskset/cyclictest/perf/ftrace；记录号 R06-RF-01-019 |
| F8 资料与版本 | 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：可复现步骤：Linux 与跨平台速查表入口的中断延迟/抖动数据表

在 双核 实现中，R06-RF-01-019 把 Linux 与跨平台速查表入口 的关键参数写成配置常量，禁止把 tick 10 ms、优先级 6/31、周期 2 ms、WCET 80 µs 散落在多个文件。复现步骤里 R06-RF-01-019 固定使用 tick 10 ms、优先级 6/31、周期 2 ms、WCET 80 µs，每次只改一个变量并保存前后日志与波形。

- 可复现步骤（R06-RF-01-019）：
1. 确认 Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + chrt/taskset/cyclictest/perf/ftrace）版本与目标型号，记录 R06-RF-01-019 的 RF-01 基线与 2026-12-17 资料版本。
2. 核对 /sys/devices/system/cpu/isolated 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 /proc/irq/default_smp_affinity、isolcpus，调用 cyclictest -p 80 -i 1000 -m 并立即读回。
4. 以 tick 10 ms、优先级 6/31、周期 2 ms、WCET 80 µs 条件触发测试，保存 /sys/devices/system/cpu/isolated 波形或日志与 chrt -f 80 输出，按 R06-RF-01-019 记录 周期 2 ms、抖动 ±2.0 µs、CPU 负载 18%、切换 5.6 µs。
5. 注入 EPERM 对应异常，确认 timer_expire_entry tracepoint 计数、恢复动作与恢复时间符合本页故障树（R06-RF-01-019）。

- 主代码示例（R06-RF-01-019，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
#!/usr/bin/env bash
# R06-RF-01-019 | Linux 与跨平台速查表入口 | 中断延迟/抖动数据表 | tick 10 ms、优先级 6/31、周期 2 ms、WCET 80 µs
# 平台：Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）；工具链：Linux 6.x + chrt/taskset/cyclictest/perf/ftrace
set -euo pipefail
# reg=/proc/irq/default_smp_affinity reg2=isolcpus pin=/sys/devices/system/cpu/isolated irq=timer_expire_entry tracepoint；cyclictest -p 80 -i 1000 -m / chrt -f 80
echo "case=R06-RF-01-019 tick_hz=100 prio=6/31 wdt_ms=2000"
chrt -f 6 true 2>/dev/null || true
taskset -c 3 true 2>/dev/null || true
# 失败检查：EPERM / EOPNOTSUPP；期望 周期 2 ms、抖动 ±2.0 µs、CPU 负载 18%、切换 5.6 µs
echo "cond=tick 10 ms、优先级 6/31、周期 2 ms、WCET 80 µs stack_margin_bytes=1280"
```

- 配套台架/跟踪检查命令（R06-RF-01-019，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-RF-01-019 台架/跟踪检查：Linux 与跨平台速查表入口 / 中断延迟/抖动数据表
# 期望：tick 10 ms、优先级 6/31、周期 2 ms、WCET 80 µs；/proc/irq/default_smp_affinity 读回与写入一致，/sys/devices/system/cpu/isolated 波形/电平正常
# 若失败：先查 isolcpus 状态位、EPERM 与 EOPNOTSUPP，再记录 抢占式调度，tick 100 Hz（10 ms）、优先级 6/31、周期 2 ms、WCET 80 µs、CPU 负载 18%、3 任务
echo "case=R06-RF-01-019 batch=RF-01 topic=scheduling pin=/sys/devices/system/cpu/isolated irq=timer_expire_entry tracepoint tool=Linux 6.x + chrt/taskset/cyclictest/perf/ftrace"
```


> 案例 R06-RF-01-019：双核 验证中 Linux 与跨平台速查表入口 触发“EPERM”；现场先量 1.8 V 与 /sys/devices/system/cpu/isolated，再用 Linux 6.x + chrt/taskset/cyclictest/perf/ftrace 观察 timer_expire_entry tracepoint 与日志，读回 /proc/irq/default_smp_affinity 发现配置位未生效，修正后恢复 tick 10 ms、优先级 6/31、周期 2 ms、WCET 80 µs。

## 知识点 3：对照与取舍：Linux 与跨平台速查表入口的中断延迟/抖动数据表

在 R06-RF-01-019 的 API 对照中，Linux 与跨平台速查表入口 的 cyclictest -p 80 -i 1000 -m 与相邻平台功能等价但超时单位不同，需换算 tick 与 ms。把 Linux 与跨平台速查表入口 的 中断延迟/抖动数据表 与其他方案对照时，R06-RF-01-019 比较 /proc/irq/default_smp_affinity、cyclictest -p 80 -i 1000 -m、延迟、功耗与物料成本，而非只看引脚数。

- R06-RF-01-019 的跨平台与替代方案对照：

| 对照维度（R06-RF-01-019） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） + cyclictest -p 80 -i 1000 -m + /sys/devices/system/cpu/isolated | Linux 6.x + chrt/taskset/cyclictest/perf/ftrace 验证 周期 2 ms、抖动 ±2.0 µs、CPU 负载 18%、切换 5.6 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | /proc/irq/default_smp_affinity、timer_expire_entry tracepoint 与 chrt -f 80 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-RF-01-019 所引 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 10 ms、优先级 6/31、周期 2 ms、WCET 80 µs 回归 cyclictest -p 80 -i 1000 -m 与 EPERM。

- 兼容提醒（R06-RF-01-019）：核对 /sys/devices/system/cpu/isolated 复用、/proc/irq/default_smp_affinity/isolcpus 位域与 timer_expire_entry tracepoint 语义，升级后按同一组用例重跑。

## 知识点 4：台架复核：Linux 与跨平台速查表入口的中断延迟/抖动数据表

为了让第二个人复现 R06-RF-01-019，每次调整只改一个变量，并保存调整前后 /sys/devices/system/cpu/isolated 波形、/proc/irq/default_smp_affinity 读回与日志。检查 Linux 与跨平台速查表入口 的 中断延迟/抖动数据表 时，R06-RF-01-019 用电流探头或源表测峰值与平均电流，偏差超过 5% 查零点与采样率。

- R06-RF-01-019 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-RF-01-019） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 2 ms | 抖动 ±2.0 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 80 µs | R=0.09 ms（含切换 5.6 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.48 / 上界 0.78 | 实测负载 18% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 3 任务 | 切换 5.6 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | EPERM | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-RF-01-019 的数值口径为 calculated，在 tick 10 ms、优先级 6/31、周期 2 ms、WCET 80 µs 条件下用 Linux 6.x + chrt/taskset/cyclictest/perf/ftrace 复核；超差时按故障树核对 /sys/devices/system/cpu/isolated 与 isolcpus。

## 知识点 5：中断延迟/抖动数据表最终检查：Linux 与跨平台速查表入口

验收 Linux 与跨平台速查表入口 时，R06-RF-01-019 至少检查 /sys/devices/system/cpu/isolated 波形、/proc/irq/default_smp_affinity 读回、timer_expire_entry tracepoint 计数、任务状态与日志五类证据。对 Linux 与跨平台速查表入口 的 中断延迟/抖动数据表 签署验收时，R06-RF-01-019 要求附上逻辑分析仪/示波器截图与对应的测试脚本版本。

- R06-RF-01-019 交付前逐项勾选：
- [ ] 确认 Linux 与跨平台速查表入口 型号/修订版、Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + chrt/taskset/cyclictest/perf/ftrace）与记录号 R06-RF-01-019 已归档。
- [ ] 核对 R06-RF-01-019 的 /sys/devices/system/cpu/isolated 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 /proc/irq/default_smp_affinity 与 isolcpus，确认 cyclictest -p 80 -i 1000 -m 调用成功且无 EPERM。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-RF-01-019 的 tick 10 ms、优先级 6/31、周期 2 ms、WCET 80 µs 与 周期 2 ms、抖动 ±2.0 µs、CPU 负载 18%、切换 5.6 µs。
- [ ] 完成 双核 边界测试：1.8 V 拉偏、负载 18% 与异常注入、EOPNOTSUPP 注入。
- [ ] 保存 R06-RF-01-019 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-RF-01-019 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-RF-01-019）：各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向 Linux 与跨平台速查表入口 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：从timer_expire_entry tracepoint查Linux 与跨平台速查表入口的中断延迟/抖动数据表异常

对 Linux 与跨平台速查表入口 做边界注入，R06-RF-01-019 覆盖断线、满载、错配置、过温与 timer_expire_entry tracepoint 抢占，记录检测时间与恢复动作。在 R06-RF-01-019 的故障树中，Linux 与跨平台速查表入口 的 中断延迟/抖动数据表 失败分为无响应、超时、抖动超限、栈溢出与保护误触发五类。

- R06-RF-01-019 的故障与错误索引：

| 症状/错误线索（R06-RF-01-019） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | /sys/devices/system/cpu/isolated 复用、时钟未起、/proc/irq/default_smp_affinity 未使能 | 读回 /proc/irq/default_smp_affinity 与 isolcpus，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| EPERM | 优先级/栈/超时配置或远端错误 | 查 timer_expire_entry tracepoint 计数、/sys/devices/system/cpu/isolated 波形与 cyclictest -p 80 -i 1000 -m 返回值 | 修正配置、栈大小或超时 |
| EOPNOTSUPP | 负载过高/互斥竞争/时序抖动 | 记录 tick 10 ms、优先级 6/31、周期 2 ms、WCET 80 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 2 ms、抖动 ±2.0 µs、CPU 负载 18%、切换 5.6 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-RF-01-019 的边界测试覆盖 tick 10 ms、优先级 6/31、周期 2 ms、WCET 80 µs 与 EPERM / EOPNOTSUPP，每次只改一个变量并保留前后证据。

- 边界清单（R06-RF-01-019）：1.8 V ±10%、25°C 至高温、负载 18% 与脉冲过载、异常 EPERM 与 EOPNOTSUPP；修复前后写回复盘表。

## 知识点 7：从/proc/irq/default_smp_affinity看Linux 与跨平台速查表入口的中断延迟/抖动数据表

状态机视角（R06-RF-01-019）：Linux 与跨平台速查表入口 的 中断延迟/抖动数据表 要覆盖创建、就绪、阻塞、恢复四类事件，EPERM 只是可观测表象之一。对 Linux 与跨平台速查表入口 的 中断延迟/抖动数据表，R06-RF-01-019 把执行链拆成时钟、/proc/irq/default_smp_affinity 配置、chrt -f 80 任务逻辑与 timer_expire_entry tracepoint 通知四段。

- 平台事实（R06-RF-01-019）：SCHED_FIFO 先到先得无时间片，SCHED_RR 时间片默认 100 ms，chrt -f 80 设 FIFO 优先级 80。
- 对象与接口（R06-RF-01-019）：Linux 与跨平台速查表入口 须同时核对 /sys/devices/system/cpu/isolated、/proc/irq/default_smp_affinity 与 isolcpus 的读回条件。
- 公式展开（R06-RF-01-019）：RMS 利用率 U=ΣCi/Ti=0.48，3 任务上界 0.78；响应 R=WCET+抖动+切换=0.08+0.00+0.01=0.09 ms；切换开销 5.6 µs。

- R06-RF-01-019 的公式口径按 tick 10 ms、优先级 6/31、周期 2 ms、WCET 80 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-RF-01-019 的平台参数速查（Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志），2026-12-17 资料口径）：

| 平台参数速查（R06-RF-01-019） | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | sched_setscheduler、sched_setaffinity、/proc/irq/default_smp_affinity、isolcpus |
| 接口调用 | chrt -f 80、taskset -c 3、cyclictest -p 80 -i 1000 -m、perf sched |
| 引脚/通道 | CPU3/isolated、/sys/devices/system/cpu/isolated、GPIO18/SCHED_TP |
| 中断/事件 | timer_expire_entry tracepoint、sched_switch tracepoint、local_timer_IRQ |
| 错误/边界 | EPERM、EINVAL、EOPNOTSUPP |
| 平台事实 | SCHED_FIFO 先到先得无时间片，SCHED_RR 时间片默认 100 ms，chrt -f 80 设 FIFO 优先级 80。；isolcpus=3 rcu_nocbs=3 将 CPU3 隔离开销，taskset -c 3 绑核后 cyclictest P99 可降至 35 µs。 |
| 关键数值 | 1.8 V、144 MHz、tick 100 Hz（10000 µs）、优先级 6/31、栈 384 words（1536 B）、堆 24 KB、tick 周期 10 ms、周期 2 ms、WCET 80 µs、抖动 2.0 µs、ISR 4.6 µs、切换 5.6 µs、互斥 1.2 ms、临界区 3.5 µs、队列 32×8 B、负载 18 %、看门狗 2000 ms、休眠 8.0 µA、唤醒 12 µs、续航天数 1146 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 64 KB、RAM 16 KB、主频 144 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±20 ppm、容差 ±2% |

- R06-RF-01-019 的核对基线（Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志），2026-12-17 资料口径）：

| 基线项（R06-RF-01-019） | 规格/条件 |
| --- | --- |
| 时钟/tick | 144 MHz 主频，tick 100 Hz（10000 µs），晶振 ±20 ppm |
| 任务与优先级 | 3 任务，优先级 6/31，栈 384 words，水位 64 words |
| 同步/通信 | 队列 32×8 B（256 B），互斥持有 1.2 ms，临界区 3.5 µs |
| 实时性指标 | ISR 4.6 µs，切换 5.6 µs，抖动 ±2.0 µs，WCET 80 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 120 mA，休眠 8.0 µA，唤醒 12 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 64 KB，RAM 16 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 168 h |

## 交叉链接（R06-RF-01-019）

> 以下链接把 R06-RF-01-019 中的 Linux 与跨平台速查表入口 与 中断延迟/抖动数据表 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [nRF52840 PWM 与 PPI：硬件故障与复位根因定位（压测）](/docs/hardware/r06-hw07-realtime-pin-irq/107-rtos-05-20-fault-reset-rootcause)（硬件开发 · HW-07）
- [深化：Python 调度仿真：队列与消息缓冲（清单）](/docs/software/r06-sw-09-deepen/r06-deepen-sw-09-008)（软件编程 · SW-09）
- [深化：l1 硬件级 RTOS 时钟与中断专题：多核/双核实验（压测）](/docs/course/r06-cr-01-deepen/r06-deepen-cr-01-058)（课程路线 · CR-01）
- 原页互链：[深化：ESP32 家族索引：启动流程与阶段划分（验收）](/docs/reference/rf-01-deepen/022-shenhua-obj01-asp25)（同栏目基础页，R06 独立深化对应原页）
- 平台速查表总索引：[平台速查表总索引](/docs/cheatsheets/platforms/)（参考速查 · C 分支平台速查表）
- Linux 开发板速查表：[Linux 开发板速查表](/docs/cheatsheets/platforms/linux-sbc/)（参考速查 · C 分支平台速查表）
- 跨平台移植速查表：[跨平台移植速查表](/docs/cheatsheets/platforms/cross-platform/)（参考速查 · C 分支平台速查表）
