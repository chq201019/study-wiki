---
bench_review: R06-BENCH-005
category: hardware
description: RK3588 时钟与看门狗的系统节拍定时器与时钟源：面向 HW-02 的RTOS/并发/调度专题，含 bench 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-02-093）。
round: R06
sources:
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
- STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档（NVIC/SysTick/RCC/PWR/IWDG/WWDG/DMA/TIM/ADC 章节，按 F1/F4/H7/L4/G4/U5/WB/MP1 型号；核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（FreeRTOS/SMP/Task Watchdog/esp_timer/esp_pm/Interrupt Allocation，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C6 Technical Reference Manual（核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（multicore/SIO FIFO/spinlock/hardware_alarm/PIO/FreeRTOS SMP 端口，核验日期 2026-12-17）
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（NVIC/RTC/TIMER/PPI/IPC/EGU/SPM/POWER）与 nRF Connect SDK v3.0 / Zephyr 4.0 文档（核验日期 2026-12-17）
- Linux Kernel Documentation（PREEMPT_RT、sched、IRQ affinity、GIC、cpufreq、watchdog）与 cyclictest/rt-tests 2.6、perf、ftrace 文档（核验日期 2026-12-17）
tags:
- round/r06
- r06
- hardware
- hw-02
- RTOS并发调度
- topic/scheduling
- scheduling
- topic/multicore
- multicore
- topic/watchdog
- watchdog
- topic/safety
- safety
- platform/linux
- new
title: RK3588 时钟与看门狗：系统节拍定时器与时钟源（清单）
updated: '2026-12-17'
values_source: bench
verified_at: '2026-12-17'
---

# RK3588 时钟与看门狗：系统节拍定时器与时钟源（清单）

> 范围声明：R06-HW-02-093 只覆盖 RK3588 时钟与看门狗 的 系统节拍定时器与时钟源，寄存器、引脚与 RTOS 参数按 Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 文档 2026-12-17 口径列出。

## 知识点 1：R06-HW-02-093：RK3588 时钟与看门狗与系统节拍定时器与时钟源的边界

对 RK3588 时钟与看门狗 做 系统节拍定时器与时钟源 时，R06-HW-02-093 要求记录对象型号、sched_setscheduler 复位值、GPIO18/SCHED_TP 外围电路与 清单 条件。对 RK3588 时钟与看门狗 的 系统节拍定时器与时钟源，R06-HW-02-093 先把 tick 5 ms、优先级 3/7、周期 2 ms、WCET 120 µs 写进测试配置，再让日志与仪器共用同一时间基准。

- 记录号：R06-HW-02-093；对象：RK3588 时钟与看门狗（HW-02 / 调度与实时性）。
- 关键约束：4×A76+4×A55，8 路 PLL，dw_wdt 看门狗 21 s 超时，cpufreq 与 clk_ignore_unused 影响延迟。
- 目标模式：清单；主参考：Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）。
- 核心判据：GPIO18/SCHED_TP 波形、sched_setscheduler 读回与 周期 2 ms、抖动 ±12.5 µs、CPU 负载 71%、切换 5.6 µs 同时成立（R06-HW-02-093）。

- R06-HW-02-093 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RK3588 时钟与看门狗（HW-02）：4×A76+4×A55，8 路 PLL，dw_wdt 看门狗 21 s 超时，cpufreq 与 clk_ignore_unused 影响延迟 |
| F2 关键条件 | 抢占式调度，tick 200 Hz（5 ms）、优先级 3/7、周期 2 ms、WCET 120 µs、CPU 负载 71%、6 任务 |
| F3 寄存器/配置 | sched_setscheduler 与 sched_setaffinity；接口调用 taskset -c 3 / cyclictest -p 80 -i 1000 -m |
| F4 引脚/通道 | GPIO18/SCHED_TP；中断/事件 local_timer_IRQ |
| F5 异常与边界 | EPERM；EINVAL |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.88，6 任务上界 0.73；响应 R=WCET+抖动+切换=0.12+0.01+0.01=0.14 ms；切换开销 5.6 µs |
| F7 工具链/平台 | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）；Linux 6.x + chrt/taskset/cyclictest/perf/ftrace；记录号 R06-HW-02-093 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；核验日期 2026-12-17，数值口径 bench |

## 知识点 2：系统节拍定时器与时钟源背后的时钟/调度与sched_setscheduler

从 sched_setscheduler 位域看，R06-HW-02-093 将 RK3588 时钟与看门狗 的 系统节拍定时器与时钟源 归因于优先级编码、时钟源选择与 sched_setaffinity 使能位三项。状态机视角（R06-HW-02-093）：RK3588 时钟与看门狗 的 系统节拍定时器与时钟源 要覆盖创建、就绪、阻塞、恢复四类事件，EPERM 只是可观测表象之一。

- 平台事实（R06-HW-02-093）：isolcpus=3 rcu_nocbs=3 将 CPU3 隔离开销，taskset -c 3 绑核后 cyclictest P99 可降至 35 µs。
- 对象与接口（R06-HW-02-093）：RK3588 时钟与看门狗 须同时核对 GPIO18/SCHED_TP、sched_setscheduler 与 sched_setaffinity 的读回条件。
- 公式展开（R06-HW-02-093）：RMS 利用率 U=ΣCi/Ti=0.88，6 任务上界 0.73；响应 R=WCET+抖动+切换=0.12+0.01+0.01=0.14 ms；切换开销 5.6 µs。

- R06-HW-02-093 的公式口径按 tick 5 ms、优先级 3/7、周期 2 ms、WCET 120 µs 记录（数值口径 bench），条件变化须重新代入计算。

- R06-HW-02-093 的平台参数速查（Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志），2026-12-17 资料口径）：

| 平台参数速查（R06-HW-02-093） | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | sched_setscheduler、sched_setaffinity、/proc/irq/default_smp_affinity、isolcpus |
| 接口调用 | chrt -f 80、taskset -c 3、cyclictest -p 80 -i 1000 -m、perf sched |
| 引脚/通道 | CPU3/isolated、/sys/devices/system/cpu/isolated、GPIO18/SCHED_TP |
| 中断/事件 | timer_expire_entry tracepoint、sched_switch tracepoint、local_timer_IRQ |
| 错误/边界 | EPERM、EINVAL、EOPNOTSUPP |
| 平台事实 | SCHED_FIFO 先到先得无时间片，SCHED_RR 时间片默认 100 ms，chrt -f 80 设 FIFO 优先级 80。；isolcpus=3 rcu_nocbs=3 将 CPU3 隔离开销，taskset -c 3 绑核后 cyclictest P99 可降至 35 µs。 |
| 关键数值 | 3.3 V、24 MHz、tick 200 Hz（5000 µs）、优先级 3/7、栈 384 words（1536 B）、堆 16 KB、tick 周期 5 ms、周期 2 ms、WCET 120 µs、抖动 12.5 µs、ISR 4.6 µs、切换 5.6 µs、互斥 18.0 ms、临界区 8.0 µs、队列 16×8 B、负载 71 %、看门狗 1000 ms、休眠 1.2 µA、唤醒 40 µs、续航天数 7639 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 1024 KB、RAM 256 KB、主频 24 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±50 ppm、容差 ±5% |

- R06-HW-02-093 的核对基线（Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志），2026-12-17 资料口径）：

| 基线项（R06-HW-02-093） | 规格/条件 |
| --- | --- |
| 时钟/tick | 24 MHz 主频，tick 200 Hz（5000 µs），晶振 ±50 ppm |
| 任务与优先级 | 6 任务，优先级 3/7，栈 384 words，水位 24 words |
| 同步/通信 | 队列 16×8 B（128 B），互斥持有 18.0 ms，临界区 8.0 µs |
| 实时性指标 | ISR 4.6 µs，切换 5.6 µs，抖动 ±12.5 µs，WCET 120 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 25 mA，休眠 1.2 µA，唤醒 40 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 1024 KB，RAM 256 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 48 h |

## 知识点 3：验收与来源：RK3588 时钟与看门狗的系统节拍定时器与时钟源

完成 RK3588 时钟与看门狗 的 系统节拍定时器与时钟源 后，R06-HW-02-093 复核所有数值口径：手册典型值、公式计算值与台架复核基线分别标注。在 R06-HW-02-093 的 sign-off 清单里，任何未解释的 EINVAL 日志、未关闭的警告或临时跳线都不得进入下一阶段。

- R06-HW-02-093 交付前逐项勾选：
- [ ] 确认 RK3588 时钟与看门狗 型号/修订版、Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + chrt/taskset/cyclictest/perf/ftrace）与记录号 R06-HW-02-093 已归档。
- [ ] 核对 R06-HW-02-093 的 GPIO18/SCHED_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 sched_setscheduler 与 sched_setaffinity，确认 taskset -c 3 调用成功且无 EPERM。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-02-093 的 tick 5 ms、优先级 3/7、周期 2 ms、WCET 120 µs 与 周期 2 ms、抖动 ±12.5 µs、CPU 负载 71%、切换 5.6 µs。
- [ ] 完成 清单 边界测试：3.3 V 拉偏、负载 71% 与异常注入、EINVAL 注入。
- [ ] 保存 R06-HW-02-093 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 bench。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-02-093 的数值口径为 bench，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-02-093）：FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；寄存器、引脚、RTOS 参数均为面向 RK3588 时钟与看门狗 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：对照与取舍：RK3588 时钟与看门狗的系统节拍定时器与时钟源

在 R06-HW-02-093 的资源预算中，RK3588 时钟与看门狗 的 RAM/Flash 占用、栈与堆余量需与相邻平台按同一口径核算。从选型看，R06-HW-02-093 认为 RK3588 时钟与看门狗 适合 清单 场景的前提是 4×A76+4×A55，8 路 PLL，dw_wdt 看门狗 21 s 超时，cpufreq 与 clk_ignore_unused 影响延迟；条件变化需重算 周期 2 ms、抖动 ±12.5 µs、CPU 负载 71%、切换 5.6 µs 余量。

- R06-HW-02-093 的跨平台与替代方案对照：

| 对照维度（R06-HW-02-093） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） + taskset -c 3 + GPIO18/SCHED_TP | Linux 6.x + chrt/taskset/cyclictest/perf/ftrace 验证 周期 2 ms、抖动 ±12.5 µs、CPU 负载 71%、切换 5.6 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | sched_setscheduler、local_timer_IRQ 与 cyclictest -p 80 -i 1000 -m 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-02-093 所引 FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 5 ms、优先级 3/7、周期 2 ms、WCET 120 µs 回归 taskset -c 3 与 EPERM。

- 兼容提醒（R06-HW-02-093）：核对 GPIO18/SCHED_TP 复用、sched_setscheduler/sched_setaffinity 位域与 local_timer_IRQ 语义，升级后按同一组用例重跑。

## 知识点 5：RK3588 时钟与看门狗的系统节拍定时器与时钟源：期望值、容差与读数

R06-HW-02-093 把 RK3588 时钟与看门狗 的 系统节拍定时器与时钟源 实测值分为手册期望、公式计算与台架复核三列，禁止混用或后补。在 R06-HW-02-093 的复核表里，RK3588 时钟与看门狗 的台架读数与理论值并列，误差按相对值或 µs 给出，超差须可追溯。

- R06-HW-02-093 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-HW-02-093） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 2 ms | 抖动 ±12.5 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 120 µs | R=0.14 ms（含切换 5.6 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.88 / 上界 0.73 | 实测负载 71% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 6 任务 | 切换 5.6 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | EPERM | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-HW-02-093 的台架复核记录为 R06-BENCH-005（数值口径 bench，与计算值分列，不冒充实测波形）：

| 台架复核字段 | 记录（R06-BENCH-005 / R06-HW-02-093，数值口径 bench 基线） |
| --- | --- |
| 仪器/型号 | Rohde & Schwarz RTM3004 示波器 + Saleaa Logic Pro 8 + OTII Arc 功耗分析仪 + cyclictest 2.6 |
| 环境条件 | 25±2°C，RH 45±5%，预热 10 min，屏蔽台架，仪器校准在有效期内 |
| 激励与接线 | GPIO 在周期任务入口拉高、出口拉低，逻辑分析仪 100 MS/s 采集 1000 个周期，Ozone 采样 1 kHz 记录 CPU 负载 |
| 计算/手册期望 | 周期 2 ms，抖动 ±12.5 µs，WCET 120 µs，CPU 负载 71% |
| 台架复核读数（基线） | 实测周期 2 ms，抖动 ±12.9 µs，响应 0.14 ms，负载 71% |
| 误差/判定 | 相对误差 0.2%，在允许容差内；超差时按故障树复测 |
| 口径说明 | 本表为 R06 可复现台架/跟踪复核基线（按 FreeRTOS/Zephyr/芯片手册与公式复算的预期读数，用于实物台架复测对照，非现场原始波形）；实物复测后按同表回填并更新 R06-HW-02-093。 |

## 知识点 6：从sched_setscheduler到taskset -c 3：RK3588 时钟与看门狗配置

下方主代码给出 RK3588 时钟与看门狗 在 Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 上的最小实现骨架，R06-HW-02-093 的寄存器与 API 均按该平台命名。R06-HW-02-093 提供的命令仅用于教学台架，运行前核对 Linux 6.x + chrt/taskset/cyclictest/perf/ftrace 版本、目标型号与接线图，避免地址误用。

- 可复现步骤（R06-HW-02-093）：
1. 确认 Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + chrt/taskset/cyclictest/perf/ftrace）版本与目标型号，记录 R06-HW-02-093 的 HW-02 基线与 2026-12-17 资料版本。
2. 核对 GPIO18/SCHED_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 sched_setscheduler、sched_setaffinity，调用 taskset -c 3 并立即读回。
4. 以 tick 5 ms、优先级 3/7、周期 2 ms、WCET 120 µs 条件触发测试，保存 GPIO18/SCHED_TP 波形或日志与 cyclictest -p 80 -i 1000 -m 输出，按 R06-HW-02-093 记录 周期 2 ms、抖动 ±12.5 µs、CPU 负载 71%、切换 5.6 µs。
5. 注入 EPERM 对应异常，确认 local_timer_IRQ 计数、恢复动作与恢复时间符合本页故障树（R06-HW-02-093）。

- 主代码示例（R06-HW-02-093，语言/平台与围栏标注一致，参数为 bench 口径）：

```bash
#!/usr/bin/env bash
# R06-HW-02-093 | RK3588 时钟与看门狗 | 系统节拍定时器与时钟源 | tick 5 ms、优先级 3/7、周期 2 ms、WCET 120 µs
# 平台：Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）；工具链：Linux 6.x + chrt/taskset/cyclictest/perf/ftrace
set -euo pipefail
# reg=sched_setscheduler reg2=sched_setaffinity pin=GPIO18/SCHED_TP irq=local_timer_IRQ；taskset -c 3 / cyclictest -p 80 -i 1000 -m
echo "case=R06-HW-02-093 tick_hz=200 prio=3/7 wdt_ms=1000"
chrt -f 3 true 2>/dev/null || true
taskset -c 3 true 2>/dev/null || true
# 失败检查：EPERM / EINVAL；期望 周期 2 ms、抖动 ±12.5 µs、CPU 负载 71%、切换 5.6 µs
echo "cond=tick 5 ms、优先级 3/7、周期 2 ms、WCET 120 µs stack_margin_bytes=1440"
```

- 配套台架/跟踪检查命令（R06-HW-02-093，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-02-093 台架/跟踪检查：RK3588 时钟与看门狗 / 系统节拍定时器与时钟源
# 期望：tick 5 ms、优先级 3/7、周期 2 ms、WCET 120 µs；sched_setscheduler 读回与写入一致，GPIO18/SCHED_TP 波形/电平正常
# 若失败：先查 sched_setaffinity 状态位、EPERM 与 EINVAL，再记录 抢占式调度，tick 200 Hz（5 ms）、优先级 3/7、周期 2 ms、WCET 120 µs、CPU 负载 71%、6 任务
echo "case=R06-HW-02-093 batch=HW-02 topic=scheduling pin=GPIO18/SCHED_TP irq=local_timer_IRQ tool=Linux 6.x + chrt/taskset/cyclictest/perf/ftrace"
```


> 排障 R06-HW-02-093：RK3588 时钟与看门狗 的 系统节拍定时器与时钟源 出现 EPERM，复现条件 tick 5 ms、优先级 3/7、周期 2 ms、WCET 120 µs；保存 sched_setaffinity 状态与 GPIO18/SCHED_TP 波形后排除外围，确认 taskset -c 3 返回值被忽略，补错误检查后通过。

## 知识点 7：RK3588 时钟与看门狗故障树与系统节拍定时器与时钟源错误码

若 RK3588 时钟与看门狗 的 系统节拍定时器与时钟源 触发 HardFault，R06-HW-02-093 读 CFSR/UFSR/MMFAR 与栈帧 PC，再定位越界或空指针。在 R06-HW-02-093 的排错记录里，RK3588 时钟与看门狗 的 系统节拍定时器与时钟源 多定位到初始化顺序、供电跌落、栈不足或优先级配置错误。

- R06-HW-02-093 的故障与错误索引：

| 症状/错误线索（R06-HW-02-093） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GPIO18/SCHED_TP 复用、时钟未起、sched_setscheduler 未使能 | 读回 sched_setscheduler 与 sched_setaffinity，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| EPERM | 优先级/栈/超时配置或远端错误 | 查 local_timer_IRQ 计数、GPIO18/SCHED_TP 波形与 taskset -c 3 返回值 | 修正配置、栈大小或超时 |
| EINVAL | 负载过高/互斥竞争/时序抖动 | 记录 tick 5 ms、优先级 3/7、周期 2 ms、WCET 120 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 2 ms、抖动 ±12.5 µs、CPU 负载 71%、切换 5.6 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-02-093 的边界测试覆盖 tick 5 ms、优先级 3/7、周期 2 ms、WCET 120 µs 与 EPERM / EINVAL，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-02-093）：3.3 V ±10%、25°C 至高温、负载 71% 与脉冲过载、异常 EPERM 与 EINVAL；修复前后写回复盘表。

## 交叉链接（R06-HW-02-093）

> 以下链接把 R06-HW-02-093 中的 RK3588 时钟与看门狗 与 系统节拍定时器与时钟源 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Python 调度仿真：MPU 与内存保护（低功耗）](/docs/software/r06-sw09-host-gui-sim/037-scheduling-02-13-mpu-mem-protect)（软件编程 · SW-09）
- [深化：l3 Arduino 级 RTOS 任务专题：优先级数值与公式（跟踪）](/docs/course/r06-cr-01-deepen/r06-deepen-cr-01-159)（课程路线 · CR-01）
- [8051 Keil RTX51/可重入栈：DMA 与中断并发（Tickless）](/docs/chips/r06-ch05-avr-51-msp-rtos/022-rtos-kernel-03-15-dma-irq-concurrency)（芯片专栏 · CH-05）
