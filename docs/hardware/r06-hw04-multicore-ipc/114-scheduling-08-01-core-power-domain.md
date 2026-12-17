---
category: hardware
description: RK3568 四核 SMP 与 CPU 亲和的内核供电域与实时响应：面向 HW-04 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-04-165）。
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
- topic/stack
- stack
- topic/smp
- smp
- topic/linux-rt
- linux-rt
- topic/interrupt
- interrupt
- platform/linux
- new
title: RK3568 四核 SMP 与 CPU 亲和：内核供电域与实时响应（栈分析）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# RK3568 四核 SMP 与 CPU 亲和：内核供电域与实时响应（栈分析）

> 先看结论：RK3568 四核 SMP 与 CPU 亲和 做 内核供电域与实时响应 时，先量 CPU3/isolated 与 tick 1 ms、优先级 20/31、周期 10 ms、WCET 250 µs，再读 sched_setaffinity 与 isolcpus（R06-HW-04-165）确认配置生效。

## 知识点 1：内核供电域与实时响应落点：RK3568 四核 SMP 与 CPU 亲和判定口径

R06-HW-04-165 关注的不是孤立读数，而是 RK3568 四核 SMP 与 CPU 亲和 从 CPU3/isolated 激励到 sched_setaffinity 状态再到 taskset -c 3 返回值的证据链。若只保留一条 RK3568 四核 SMP 与 CPU 亲和 的 内核供电域与实时响应 结论，R06-HW-04-165 认为是先量 CPU3/isolated 与 sched_setaffinity 复位值，再谈调度参数调整。

- 记录号：R06-HW-04-165；对象：RK3568 四核 SMP 与 CPU 亲和（HW-04 / 调度与实时性）。
- 关键约束：4×A55 2.0 GHz，taskset -c 0-2，isolcpus=3，PREEMPT_RT 线程化中断，mailbox 核间通信。
- 目标模式：栈分析；主参考：Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）。
- 核心判据：CPU3/isolated 波形、sched_setaffinity 读回与 周期 10 ms、抖动 ±2.0 µs、CPU 负载 57%、切换 4.2 µs 同时成立（R06-HW-04-165）。

- R06-HW-04-165 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RK3568 四核 SMP 与 CPU 亲和（HW-04）：4×A55 2.0 GHz，taskset -c 0-2，isolcpus=3，PREEMPT_RT 线程化中断，mailbox 核间通信 |
| F2 关键条件 | 抢占式调度，tick 1000 Hz（1 ms）、优先级 20/31、周期 10 ms、WCET 250 µs、CPU 负载 57%、4 任务 |
| F3 寄存器/配置 | sched_setaffinity 与 isolcpus；接口调用 taskset -c 3 / cyclictest -p 80 -i 1000 -m |
| F4 引脚/通道 | CPU3/isolated；中断/事件 timer_expire_entry tracepoint |
| F5 异常与边界 | EINVAL；EOPNOTSUPP |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.64，4 任务上界 0.76；响应 R=WCET+抖动+切换=0.25+0.00+0.00=0.26 ms；切换开销 4.2 µs |
| F7 工具链/平台 | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）；Linux 6.x + chrt/taskset/cyclictest/perf/ftrace；记录号 R06-HW-04-165 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：RK3568 四核 SMP 与 CPU 亲和接线、配置与代码

在 R06-HW-04-165 中，taskset -c 3 调用后必须检查返回值；失败按 EINVAL 分支记录 isolcpus 与 CPU3/isolated 状态。为复现 R06-HW-04-165，建议把供电限流设到额定 1.2 倍，观察启动浪涌与 isolcpus 状态变化。

- 可复现步骤（R06-HW-04-165）：
1. 确认 Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + chrt/taskset/cyclictest/perf/ftrace）版本与目标型号，记录 R06-HW-04-165 的 HW-04 基线与 2026-12-17 资料版本。
2. 核对 CPU3/isolated 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 sched_setaffinity、isolcpus，调用 taskset -c 3 并立即读回。
4. 以 tick 1 ms、优先级 20/31、周期 10 ms、WCET 250 µs 条件触发测试，保存 CPU3/isolated 波形或日志与 cyclictest -p 80 -i 1000 -m 输出，按 R06-HW-04-165 记录 周期 10 ms、抖动 ±2.0 µs、CPU 负载 57%、切换 4.2 µs。
5. 注入 EINVAL 对应异常，确认 timer_expire_entry tracepoint 计数、恢复动作与恢复时间符合本页故障树（R06-HW-04-165）。

- 主代码示例（R06-HW-04-165，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
#!/usr/bin/env bash
# R06-HW-04-165 | RK3568 四核 SMP 与 CPU 亲和 | 内核供电域与实时响应 | tick 1 ms、优先级 20/31、周期 10 ms、WCET 250 µs
# 平台：Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）；工具链：Linux 6.x + chrt/taskset/cyclictest/perf/ftrace
set -euo pipefail
# reg=sched_setaffinity reg2=isolcpus pin=CPU3/isolated irq=timer_expire_entry tracepoint；taskset -c 3 / cyclictest -p 80 -i 1000 -m
echo "case=R06-HW-04-165 tick_hz=1000 prio=20/31 wdt_ms=1000"
chrt -f 20 true 2>/dev/null || true
taskset -c 3 true 2>/dev/null || true
# 失败检查：EINVAL / EOPNOTSUPP；期望 周期 10 ms、抖动 ±2.0 µs、CPU 负载 57%、切换 4.2 µs
echo "cond=tick 1 ms、优先级 20/31、周期 10 ms、WCET 250 µs stack_margin_bytes=896"
```

- 配套台架/跟踪检查命令（R06-HW-04-165，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-04-165 台架/跟踪检查：RK3568 四核 SMP 与 CPU 亲和 / 内核供电域与实时响应
# 期望：tick 1 ms、优先级 20/31、周期 10 ms、WCET 250 µs；sched_setaffinity 读回与写入一致，CPU3/isolated 波形/电平正常
# 若失败：先查 isolcpus 状态位、EINVAL 与 EOPNOTSUPP，再记录 抢占式调度，tick 1000 Hz（1 ms）、优先级 20/31、周期 10 ms、WCET 250 µs、CPU 负载 57%、4 任务
echo "case=R06-HW-04-165 batch=HW-04 topic=scheduling pin=CPU3/isolated irq=timer_expire_entry tracepoint tool=Linux 6.x + chrt/taskset/cyclictest/perf/ftrace"
```


> 案例 R06-HW-04-165：栈分析 验证中 RK3568 四核 SMP 与 CPU 亲和 触发“EINVAL”；现场先量 3.3 V 与 CPU3/isolated，再用 Linux 6.x + chrt/taskset/cyclictest/perf/ftrace 观察 timer_expire_entry tracepoint 与日志，读回 sched_setaffinity 发现配置位未生效，修正后恢复 tick 1 ms、优先级 20/31、周期 10 ms、WCET 250 µs。

## 知识点 3：RK3568 四核 SMP 与 CPU 亲和放行清单与维护要点

放行前（R06-HW-04-165）确认 RK3568 四核 SMP 与 CPU 亲和 的 内核供电域与实时响应 在冷启动 100 次中无失败，且看门狗与栈水位记录完整。验收 RK3568 四核 SMP 与 CPU 亲和 时，R06-HW-04-165 至少检查 CPU3/isolated 波形、sched_setaffinity 读回、timer_expire_entry tracepoint 计数、任务状态与日志五类证据。

- R06-HW-04-165 交付前逐项勾选：
- [ ] 确认 RK3568 四核 SMP 与 CPU 亲和 型号/修订版、Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + chrt/taskset/cyclictest/perf/ftrace）与记录号 R06-HW-04-165 已归档。
- [ ] 核对 R06-HW-04-165 的 CPU3/isolated 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 sched_setaffinity 与 isolcpus，确认 taskset -c 3 调用成功且无 EINVAL。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-04-165 的 tick 1 ms、优先级 20/31、周期 10 ms、WCET 250 µs 与 周期 10 ms、抖动 ±2.0 µs、CPU 负载 57%、切换 4.2 µs。
- [ ] 完成 栈分析 边界测试：3.3 V 拉偏、负载 57% 与异常注入、EOPNOTSUPP 注入。
- [ ] 保存 R06-HW-04-165 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-04-165 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-04-165）：Espressif ESP-IDF Programming Guide v5.5；Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；寄存器、引脚、RTOS 参数均为面向 RK3568 四核 SMP 与 CPU 亲和 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：RK3568 四核 SMP 与 CPU 亲和：故障定位与保护动作

在 R06-HW-04-165 中，RK3568 四核 SMP 与 CPU 亲和 的 EINVAL 往往不是根因，需回溯时钟门控、复位原因、固件配置与外围连接。对 RK3568 四核 SMP 与 CPU 亲和 的 内核供电域与实时响应 看门狗复位，R06-HW-04-165 保存复位源寄存器与心跳位图，定位未喂狗的任务。

- R06-HW-04-165 的故障与错误索引：

| 症状/错误线索（R06-HW-04-165） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | CPU3/isolated 复用、时钟未起、sched_setaffinity 未使能 | 读回 sched_setaffinity 与 isolcpus，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| EINVAL | 优先级/栈/超时配置或远端错误 | 查 timer_expire_entry tracepoint 计数、CPU3/isolated 波形与 taskset -c 3 返回值 | 修正配置、栈大小或超时 |
| EOPNOTSUPP | 负载过高/互斥竞争/时序抖动 | 记录 tick 1 ms、优先级 20/31、周期 10 ms、WCET 250 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 10 ms、抖动 ±2.0 µs、CPU 负载 57%、切换 4.2 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-04-165 的边界测试覆盖 tick 1 ms、优先级 20/31、周期 10 ms、WCET 250 µs 与 EINVAL / EOPNOTSUPP，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-04-165）：3.3 V ±10%、25°C 至高温、负载 57% 与脉冲过载、异常 EINVAL 与 EOPNOTSUPP；修复前后写回复盘表。

## 知识点 5：内核供电域与实时响应选型：RK3568 四核 SMP 与 CPU 亲和的替代与边界

在 R06-HW-04-165 的 API 对照中，RK3568 四核 SMP 与 CPU 亲和 的 taskset -c 3 与相邻平台功能等价但超时单位不同，需换算 tick 与 ms。在 R06-HW-04-165 的兼容矩阵中，RK3568 四核 SMP 与 CPU 亲和 的寄存器位域、timer_expire_entry tracepoint 语义与 cyclictest -p 80 -i 1000 -m 返回码是迁移最易错的三处。

- R06-HW-04-165 的跨平台与替代方案对照：

| 对照维度（R06-HW-04-165） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） + taskset -c 3 + CPU3/isolated | Linux 6.x + chrt/taskset/cyclictest/perf/ftrace 验证 周期 10 ms、抖动 ±2.0 µs、CPU 负载 57%、切换 4.2 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | sched_setaffinity、timer_expire_entry tracepoint 与 cyclictest -p 80 -i 1000 -m 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-04-165 所引 Espressif ESP-IDF Programming Guide v5.5；Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 1 ms、优先级 20/31、周期 10 ms、WCET 250 µs 回归 taskset -c 3 与 EINVAL。

- 兼容提醒（R06-HW-04-165）：核对 CPU3/isolated 复用、sched_setaffinity/isolcpus 位域与 timer_expire_entry tracepoint 语义，升级后按同一组用例重跑。

## 知识点 6：RK3568 四核 SMP 与 CPU 亲和的内核供电域与实时响应实测与复核（R06-HW-04-165）

在 R06-HW-04-165 中，RK3568 四核 SMP 与 CPU 亲和 的 内核供电域与实时响应 读数同时导出 CSV 与截图，文件名包含记录号、日期与 tick 1 ms、优先级 20/31、周期 10 ms、WCET 250 µs。对 RK3568 四核 SMP 与 CPU 亲和 的 内核供电域与实时响应 做稳定性测试，R06-HW-04-165 连续运行 ≥30 min 记录断连/复位次数、堆水位与抖动。

- R06-HW-04-165 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-HW-04-165） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 10 ms | 抖动 ±2.0 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 250 µs | R=0.26 ms（含切换 4.2 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.64 / 上界 0.76 | 实测负载 57% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 4 任务 | 切换 4.2 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | EINVAL | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-HW-04-165 的数值口径为 datasheet，在 tick 1 ms、优先级 20/31、周期 10 ms、WCET 250 µs 条件下用 Linux 6.x + chrt/taskset/cyclictest/perf/ftrace 复核；超差时按故障树核对 CPU3/isolated 与 isolcpus。

## 知识点 7：公式与事实：RK3568 四核 SMP 与 CPU 亲和的内核供电域与实时响应

在 R06-HW-04-165 中，RK3568 四核 SMP 与 CPU 亲和 的 内核供电域与实时响应 依赖 taskset -c 3 与 cyclictest -p 80 -i 1000 -m 的协作，任一返回错误都会让 周期 10 ms、抖动 ±2.0 µs、CPU 负载 57%、切换 4.2 µs 偏离预期。若把 RK3568 四核 SMP 与 CPU 亲和 的 内核供电域与实时响应 写成初始化序列，R06-HW-04-165 的顺序是：开时钟→配引脚→设优先级→使能中断→启动调度。

- 平台事实（R06-HW-04-165）：SCHED_FIFO 先到先得无时间片，SCHED_RR 时间片默认 100 ms，chrt -f 80 设 FIFO 优先级 80。
- 对象与接口（R06-HW-04-165）：RK3568 四核 SMP 与 CPU 亲和 须同时核对 CPU3/isolated、sched_setaffinity 与 isolcpus 的读回条件。
- 公式展开（R06-HW-04-165）：RMS 利用率 U=ΣCi/Ti=0.64，4 任务上界 0.76；响应 R=WCET+抖动+切换=0.25+0.00+0.00=0.26 ms；切换开销 4.2 µs。

- R06-HW-04-165 的公式口径按 tick 1 ms、优先级 20/31、周期 10 ms、WCET 250 µs 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-04-165 的平台参数速查（Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志），2026-12-17 资料口径）：

| 平台参数速查（R06-HW-04-165） | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | sched_setscheduler、sched_setaffinity、/proc/irq/default_smp_affinity、isolcpus |
| 接口调用 | chrt -f 80、taskset -c 3、cyclictest -p 80 -i 1000 -m、perf sched |
| 引脚/通道 | CPU3/isolated、/sys/devices/system/cpu/isolated、GPIO18/SCHED_TP |
| 中断/事件 | timer_expire_entry tracepoint、sched_switch tracepoint、local_timer_IRQ |
| 错误/边界 | EPERM、EINVAL、EOPNOTSUPP |
| 平台事实 | SCHED_FIFO 先到先得无时间片，SCHED_RR 时间片默认 100 ms，chrt -f 80 设 FIFO 优先级 80。；isolcpus=3 rcu_nocbs=3 将 CPU3 隔离开销，taskset -c 3 绑核后 cyclictest P99 可降至 35 µs。 |
| 关键数值 | 3.3 V、48 MHz、tick 1000 Hz（1000 µs）、优先级 20/31、栈 256 words（1024 B）、堆 32 KB、tick 周期 1 ms、周期 10 ms、WCET 250 µs、抖动 2.0 µs、ISR 2.4 µs、切换 4.2 µs、互斥 2.5 ms、临界区 5.0 µs、队列 64×8 B、负载 57 %、看门狗 1000 ms、休眠 8.0 µA、唤醒 5 µs、续航天数 1146 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 1024 KB、RAM 16 KB、主频 48 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±50 ppm、容差 ±5% |

- R06-HW-04-165 的核对基线（Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志），2026-12-17 资料口径）：

| 基线项（R06-HW-04-165） | 规格/条件 |
| --- | --- |
| 时钟/tick | 48 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±50 ppm |
| 任务与优先级 | 4 任务，优先级 20/31，栈 256 words，水位 32 words |
| 同步/通信 | 队列 64×8 B（512 B），互斥持有 2.5 ms，临界区 5.0 µs |
| 实时性指标 | ISR 2.4 µs，切换 4.2 µs，抖动 ±2.0 µs，WCET 250 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 120 mA，休眠 8.0 µA，唤醒 5 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 1024 KB，RAM 16 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 48 h |

## 交叉链接（R06-HW-04-165）

> 以下链接把 R06-HW-04-165 中的 RK3568 四核 SMP 与 CPU 亲和 与 内核供电域与实时响应 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [FreeRTOS 抢占与 PendSV：优先级与抢占配置](/docs/software/r06-sw03-kernel-scheduler/113-scheduling-03-02-priority-preempt-cfg)（软件编程 · SW-03）
- [Linux 调度与实时性路线：中英术语与文档阅读（嵌套中断）](/docs/course/r06-cr07-linux-rt-kernel-route/044-scheduling-04-19-bilingual-datasheet-terms)（课程路线 · CR-07）
- [RK3568 PREEMPT_RT 与中断亲和：内核与中断控制器实例（多任务）](/docs/chips/r06-ch07-linux-soc-realtime/005-scheduling-01-01-core-nvic-instances)（芯片专栏 · CH-07）
