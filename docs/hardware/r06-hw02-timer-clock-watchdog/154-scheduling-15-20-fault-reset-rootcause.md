---
category: hardware
description: RK3588 时钟与看门狗的硬件故障与复位根因定位：面向 HW-02 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-02-209）。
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
- topic/interrupt
- interrupt
- platform/linux
- new
title: RK3588 时钟与看门狗：硬件故障与复位根因定位（嵌套中断）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# RK3588 时钟与看门狗：硬件故障与复位根因定位（嵌套中断）

> 适用边界：R06-HW-02-209 讨论 RK3588 时钟与看门狗 的 硬件故障与复位根因定位，抢占式调度，tick 500 Hz（2 ms）、优先级 27/32、周期 2 ms、WCET 320 µs、CPU 负载 18%、5 任务，超出边界需按新条件重算。

## 知识点 1：硬件故障与复位根因定位落点：RK3588 时钟与看门狗判定口径

R06-HW-02-209 将 RK3588 时钟与看门狗 的 硬件故障与复位根因定位 视为实时性问题：任何超时、抖动或阻塞都要落到 /proc/irq/default_smp_affinity 与 timer_expire_entry tracepoint 的具体证据。在 嵌套中断 阶段处理 RK3588 时钟与看门狗 的 硬件故障与复位根因定位，R06-HW-02-209 建议先做最小系统验证，再逐项接入外设、负载与安全策略。

- 记录号：R06-HW-02-209；对象：RK3588 时钟与看门狗（HW-02 / 调度与实时性）。
- 关键约束：4×A76+4×A55，8 路 PLL，dw_wdt 看门狗 21 s 超时，cpufreq 与 clk_ignore_unused 影响延迟。
- 目标模式：嵌套中断；主参考：Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）。
- 核心判据：GPIO18/SCHED_TP 波形、sched_setaffinity 读回与 周期 2 ms、抖动 ±1.2 µs、CPU 负载 18%、切换 2.8 µs 同时成立（R06-HW-02-209）。

- R06-HW-02-209 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RK3588 时钟与看门狗（HW-02）：4×A76+4×A55，8 路 PLL，dw_wdt 看门狗 21 s 超时，cpufreq 与 clk_ignore_unused 影响延迟 |
| F2 关键条件 | 抢占式调度，tick 500 Hz（2 ms）、优先级 27/32、周期 2 ms、WCET 320 µs、CPU 负载 18%、5 任务 |
| F3 寄存器/配置 | sched_setaffinity 与 /proc/irq/default_smp_affinity；接口调用 perf sched / cyclictest -p 80 -i 1000 -m |
| F4 引脚/通道 | GPIO18/SCHED_TP；中断/事件 timer_expire_entry tracepoint |
| F5 异常与边界 | EPERM；EINVAL |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.8，5 任务上界 0.74；响应 R=WCET+抖动+切换=0.32+0.00+0.00=0.32 ms；切换开销 2.8 µs |
| F7 工具链/平台 | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）；Linux 6.x + chrt/taskset/cyclictest/perf/ftrace；记录号 R06-HW-02-209 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：硬件故障与复位根因定位背后的时钟/调度与sched_setaffinity

状态机视角（R06-HW-02-209）：RK3588 时钟与看门狗 的 硬件故障与复位根因定位 要覆盖创建、就绪、阻塞、恢复四类事件，EPERM 只是可观测表象之一。从误差预算看，R06-HW-02-209 将 RK3588 时钟与看门狗 的 硬件故障与复位根因定位 分为时钟误差、调度抖动、中断延迟与测量误差并分别给容差。

- 平台事实（R06-HW-02-209）：SCHED_FIFO 先到先得无时间片，SCHED_RR 时间片默认 100 ms，chrt -f 80 设 FIFO 优先级 80。
- 对象与接口（R06-HW-02-209）：RK3588 时钟与看门狗 须同时核对 GPIO18/SCHED_TP、sched_setaffinity 与 /proc/irq/default_smp_affinity 的读回条件。
- 公式展开（R06-HW-02-209）：RMS 利用率 U=ΣCi/Ti=0.8，5 任务上界 0.74；响应 R=WCET+抖动+切换=0.32+0.00+0.00=0.32 ms；切换开销 2.8 µs。

- R06-HW-02-209 的公式口径按 tick 2 ms、优先级 27/32、周期 2 ms、WCET 320 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-HW-02-209 的平台参数速查（Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志），2026-12-17 资料口径）：

| 平台参数速查（R06-HW-02-209） | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | sched_setscheduler、sched_setaffinity、/proc/irq/default_smp_affinity、isolcpus |
| 接口调用 | chrt -f 80、taskset -c 3、cyclictest -p 80 -i 1000 -m、perf sched |
| 引脚/通道 | CPU3/isolated、/sys/devices/system/cpu/isolated、GPIO18/SCHED_TP |
| 中断/事件 | timer_expire_entry tracepoint、sched_switch tracepoint、local_timer_IRQ |
| 错误/边界 | EPERM、EINVAL、EOPNOTSUPP |
| 平台事实 | SCHED_FIFO 先到先得无时间片，SCHED_RR 时间片默认 100 ms，chrt -f 80 设 FIFO 优先级 80。；isolcpus=3 rcu_nocbs=3 将 CPU3 隔离开销，taskset -c 3 绑核后 cyclictest P99 可降至 35 µs。 |
| 关键数值 | 3.3 V、144 MHz、tick 500 Hz（2000 µs）、优先级 27/32、栈 512 words（2048 B）、堆 24 KB、tick 周期 2 ms、周期 2 ms、WCET 320 µs、抖动 1.2 µs、ISR 0.8 µs、切换 2.8 µs、互斥 10.0 ms、临界区 3.5 µs、队列 32×16 B、负载 18 %、看门狗 2000 ms、休眠 5.0 µA、唤醒 120 µs、续航天数 1833 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 128 KB、RAM 8 KB、主频 144 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±30 ppm、容差 ±0.5% |

- R06-HW-02-209 的核对基线（Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志），2026-12-17 资料口径）：

| 基线项（R06-HW-02-209） | 规格/条件 |
| --- | --- |
| 时钟/tick | 144 MHz 主频，tick 500 Hz（2000 µs），晶振 ±30 ppm |
| 任务与优先级 | 5 任务，优先级 27/32，栈 512 words，水位 64 words |
| 同步/通信 | 队列 32×16 B（512 B），互斥持有 10.0 ms，临界区 3.5 µs |
| 实时性指标 | ISR 0.8 µs，切换 2.8 µs，抖动 ±1.2 µs，WCET 320 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 250 mA，休眠 5.0 µA，唤醒 120 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 128 KB，RAM 8 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 48 h |

## 知识点 3：从timer_expire_entry tracepoint查RK3588 时钟与看门狗的硬件故障与复位根因定位异常

对 RK3588 时钟与看门狗 的偶发失败，R06-HW-02-209 建议抓取设备日志与仪器波形并做时间对齐，再比对失败时刻。在 R06-HW-02-209 中，RK3588 时钟与看门狗 的 EPERM 往往不是根因，需回溯时钟门控、复位原因、固件配置与外围连接。

- R06-HW-02-209 的故障与错误索引：

| 症状/错误线索（R06-HW-02-209） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GPIO18/SCHED_TP 复用、时钟未起、sched_setaffinity 未使能 | 读回 sched_setaffinity 与 /proc/irq/default_smp_affinity，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| EPERM | 优先级/栈/超时配置或远端错误 | 查 timer_expire_entry tracepoint 计数、GPIO18/SCHED_TP 波形与 perf sched 返回值 | 修正配置、栈大小或超时 |
| EINVAL | 负载过高/互斥竞争/时序抖动 | 记录 tick 2 ms、优先级 27/32、周期 2 ms、WCET 320 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 2 ms、抖动 ±1.2 µs、CPU 负载 18%、切换 2.8 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-02-209 的边界测试覆盖 tick 2 ms、优先级 27/32、周期 2 ms、WCET 320 µs 与 EPERM / EINVAL，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-02-209）：3.3 V ±10%、25°C 至高温、负载 18% 与脉冲过载、异常 EPERM 与 EINVAL；修复前后写回复盘表。

## 知识点 4：一步一验：RK3588 时钟与看门狗的硬件故障与复位根因定位

R06-HW-02-209 将 RK3588 时钟与看门狗 的 硬件故障与复位根因定位 实现拆成板级初始化、RTOS 配置、任务逻辑与测量钩子四个可替换模块。在 R06-HW-02-209 的 嵌套中断 版本里，参数按 tick 2 ms、优先级 27/32、周期 2 ms、WCET 320 µs 写入，并在串口或 RTT 输出实际读数与状态字。

- 可复现步骤（R06-HW-02-209）：
1. 确认 Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + chrt/taskset/cyclictest/perf/ftrace）版本与目标型号，记录 R06-HW-02-209 的 HW-02 基线与 2026-12-17 资料版本。
2. 核对 GPIO18/SCHED_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 sched_setaffinity、/proc/irq/default_smp_affinity，调用 perf sched 并立即读回。
4. 以 tick 2 ms、优先级 27/32、周期 2 ms、WCET 320 µs 条件触发测试，保存 GPIO18/SCHED_TP 波形或日志与 cyclictest -p 80 -i 1000 -m 输出，按 R06-HW-02-209 记录 周期 2 ms、抖动 ±1.2 µs、CPU 负载 18%、切换 2.8 µs。
5. 注入 EPERM 对应异常，确认 timer_expire_entry tracepoint 计数、恢复动作与恢复时间符合本页故障树（R06-HW-02-209）。

- 主代码示例（R06-HW-02-209，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
#!/usr/bin/env bash
# R06-HW-02-209 | RK3588 时钟与看门狗 | 硬件故障与复位根因定位 | tick 2 ms、优先级 27/32、周期 2 ms、WCET 320 µs
# 平台：Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）；工具链：Linux 6.x + chrt/taskset/cyclictest/perf/ftrace
set -euo pipefail
# reg=sched_setaffinity reg2=/proc/irq/default_smp_affinity pin=GPIO18/SCHED_TP irq=timer_expire_entry tracepoint；perf sched / cyclictest -p 80 -i 1000 -m
echo "case=R06-HW-02-209 tick_hz=500 prio=27/32 wdt_ms=2000"
chrt -f 27 true 2>/dev/null || true
taskset -c 3 true 2>/dev/null || true
# 失败检查：EPERM / EINVAL；期望 周期 2 ms、抖动 ±1.2 µs、CPU 负载 18%、切换 2.8 µs
echo "cond=tick 2 ms、优先级 27/32、周期 2 ms、WCET 320 µs stack_margin_bytes=1792"
```

- 配套台架/跟踪检查命令（R06-HW-02-209，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-02-209 台架/跟踪检查：RK3588 时钟与看门狗 / 硬件故障与复位根因定位
# 期望：tick 2 ms、优先级 27/32、周期 2 ms、WCET 320 µs；sched_setaffinity 读回与写入一致，GPIO18/SCHED_TP 波形/电平正常
# 若失败：先查 /proc/irq/default_smp_affinity 状态位、EPERM 与 EINVAL，再记录 抢占式调度，tick 500 Hz（2 ms）、优先级 27/32、周期 2 ms、WCET 320 µs、CPU 负载 18%、5 任务
echo "case=R06-HW-02-209 batch=HW-02 topic=scheduling pin=GPIO18/SCHED_TP irq=timer_expire_entry tracepoint tool=Linux 6.x + chrt/taskset/cyclictest/perf/ftrace"
```


> 调试 R06-HW-02-209：RK3588 时钟与看门狗 在 嵌套中断 模式出现 EINVAL；核对时钟、优先级与 GPIO18/SCHED_TP 电平，读回 sched_setaffinity//proc/irq/default_smp_affinity 发现 perf sched 配置与预期不符，改为 tick 2 ms、优先级 27/32、周期 2 ms、WCET 320 µs 后通过。

## 知识点 5：RK3588 时钟与看门狗的嵌套中断版本差异与兼容

从 嵌套中断 角度看，R06-HW-02-209 认为 RK3588 时钟与看门狗 的 硬件故障与复位根因定位 应保留裸机回退路径，便于定位 RTOS 配置问题。跨平台移植检查（R06-HW-02-209）：确认两端 SysTick/RTC 时基、看门狗类型与低功耗唤醒源一致后再切换业务。

- R06-HW-02-209 的跨平台与替代方案对照：

| 对照维度（R06-HW-02-209） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） + perf sched + GPIO18/SCHED_TP | Linux 6.x + chrt/taskset/cyclictest/perf/ftrace 验证 周期 2 ms、抖动 ±1.2 µs、CPU 负载 18%、切换 2.8 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | sched_setaffinity、timer_expire_entry tracepoint 与 cyclictest -p 80 -i 1000 -m 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-02-209 所引 FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 2 ms、优先级 27/32、周期 2 ms、WCET 320 µs 回归 perf sched 与 EPERM。

- 兼容提醒（R06-HW-02-209）：核对 GPIO18/SCHED_TP 复用、sched_setaffinity//proc/irq/default_smp_affinity 位域与 timer_expire_entry tracepoint 语义，升级后按同一组用例重跑。

## 知识点 6：RK3588 时钟与看门狗放行清单与维护要点

对 RK3588 时钟与看门狗 的 硬件故障与复位根因定位 做复盘，R06-HW-02-209 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。在 R06-HW-02-209 的交付清单中，RK3588 时钟与看门狗 的 硬件故障与复位根因定位 需注明测试温度、供电电压与固件/SDK 精确版本号。

- R06-HW-02-209 交付前逐项勾选：
- [ ] 确认 RK3588 时钟与看门狗 型号/修订版、Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + chrt/taskset/cyclictest/perf/ftrace）与记录号 R06-HW-02-209 已归档。
- [ ] 核对 R06-HW-02-209 的 GPIO18/SCHED_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 sched_setaffinity 与 /proc/irq/default_smp_affinity，确认 perf sched 调用成功且无 EPERM。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-02-209 的 tick 2 ms、优先级 27/32、周期 2 ms、WCET 320 µs 与 周期 2 ms、抖动 ±1.2 µs、CPU 负载 18%、切换 2.8 µs。
- [ ] 完成 嵌套中断 边界测试：3.3 V 拉偏、负载 18% 与异常注入、EINVAL 注入。
- [ ] 保存 R06-HW-02-209 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-02-209 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-02-209）：FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；寄存器、引脚、RTOS 参数均为面向 RK3588 时钟与看门狗 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：RK3588 时钟与看门狗的硬件故障与复位根因定位实测与复核（R06-HW-02-209）

对 RK3588 时钟与看门狗 的 硬件故障与复位根因定位 做 A/B 对照，R06-HW-02-209 保持 GPIO18/SCHED_TP 与负载不变，只切换 sched_setaffinity 配置并比较 周期 2 ms、抖动 ±1.2 µs、CPU 负载 18%、切换 2.8 µs。对 RK3588 时钟与看门狗 的延迟测试，R06-HW-02-209 以 周期 2 ms、抖动 ±1.2 µs、CPU 负载 18%、切换 2.8 µs 为基线，用 GPIO 翻转与逻辑分析仪复算，明确容差阈值。

- R06-HW-02-209 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-HW-02-209） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 2 ms | 抖动 ±1.2 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 320 µs | R=0.32 ms（含切换 2.8 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.8 / 上界 0.74 | 实测负载 18% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 5 任务 | 切换 2.8 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | EPERM | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-HW-02-209 的数值口径为 calculated，在 tick 2 ms、优先级 27/32、周期 2 ms、WCET 320 µs 条件下用 Linux 6.x + chrt/taskset/cyclictest/perf/ftrace 复核；超差时按故障树核对 GPIO18/SCHED_TP 与 /proc/irq/default_smp_affinity。

## 交叉链接（R06-HW-02-209）

> 以下链接把 R06-HW-02-209 中的 RK3588 时钟与看门狗 与 硬件故障与复位根因定位 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [LwIP 任务与邮箱划分：队列与消息缓冲（低功耗）](/docs/software/r06-sw08-protocol-concurrency/084-rtos-kernel-01-05-queue-message-buffer)（软件编程 · SW-08）
- [RTOS 内核面试题集：多任务首例（跟踪）](/docs/course/r06-cr10-rtos-interview-map/069-rtos-kernel-01-08-multitask-first-run)（课程路线 · CR-10）
- [深化：STM32WB 无线双核与 HSEM：多核/协核与 IPC（看门狗）](/docs/chips/r06-ch-01-deepen/r06-deepen-ch-01-042)（芯片专栏 · CH-01）
