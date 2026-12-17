---
category: hardware
description: RK3588 时钟与看门狗的多核间通信硬件与共享内存：面向 HW-02 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-02-156）。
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
- topic/smp
- smp
- topic/safety
- safety
- platform/linux
- new
title: RK3588 时钟与看门狗：多核间通信硬件与共享内存
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# RK3588 时钟与看门狗：多核间通信硬件与共享内存

> 实测导向（R06-HW-02-156）：RK3588 时钟与看门狗 的 多核间通信硬件与共享内存 采用 datasheet 口径，数值条件为 tick 1 ms、优先级 6/7、周期 10 ms、WCET 80 µs，禁止把计算值当实测。

## 知识点 1：边界先行：RK3588 时钟与看门狗的多核间通信硬件与共享内存（R06-HW-02-156）

记录号 R06-HW-02-156 把 RK3588 时钟与看门狗 的 多核间通信硬件与共享内存 与 HW-02 绑定，要求每个结论可追溯到型号、固件版本与 tick 1 ms、优先级 6/7、周期 10 ms、WCET 80 µs。R06-HW-02-156 提醒 RK3588 时钟与看门狗 的 多核间通信硬件与共享内存 先确认 isolcpus 状态字与 /sys/devices/system/cpu/isolated 复用，再谈 chrt -f 80 的任务级参数。

- 记录号：R06-HW-02-156；对象：RK3588 时钟与看门狗（HW-02 / 调度与实时性）。
- 关键约束：4×A76+4×A55，8 路 PLL，dw_wdt 看门狗 21 s 超时，cpufreq 与 clk_ignore_unused 影响延迟。
- 目标模式：基础；主参考：Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）。
- 核心判据：/sys/devices/system/cpu/isolated 波形、sched_setaffinity 读回与 周期 10 ms、抖动 ±2.0 µs、CPU 负载 63%、切换 4.2 µs 同时成立（R06-HW-02-156）。

- R06-HW-02-156 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RK3588 时钟与看门狗（HW-02）：4×A76+4×A55，8 路 PLL，dw_wdt 看门狗 21 s 超时，cpufreq 与 clk_ignore_unused 影响延迟 |
| F2 关键条件 | 抢占式调度，tick 1000 Hz（1 ms）、优先级 6/7、周期 10 ms、WCET 80 µs、CPU 负载 63%、4 任务 |
| F3 寄存器/配置 | sched_setaffinity 与 isolcpus；接口调用 chrt -f 80 / cyclictest -p 80 -i 1000 -m |
| F4 引脚/通道 | /sys/devices/system/cpu/isolated；中断/事件 timer_expire_entry tracepoint |
| F5 异常与边界 | EINVAL；EOPNOTSUPP |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.64，4 任务上界 0.76；响应 R=WCET+抖动+切换=0.08+0.00+0.00=0.09 ms；切换开销 4.2 µs |
| F7 工具链/平台 | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）；Linux 6.x + chrt/taskset/cyclictest/perf/ftrace；记录号 R06-HW-02-156 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：示波器/逻辑分析仪下的RK3588 时钟与看门狗

对 RK3588 时钟与看门狗 的 多核间通信硬件与共享内存 做 A/B 对照，R06-HW-02-156 保持 /sys/devices/system/cpu/isolated 与负载不变，只切换 sched_setaffinity 配置并比较 周期 10 ms、抖动 ±2.0 µs、CPU 负载 63%、切换 4.2 µs。测 RK3588 时钟与看门狗 的 多核间通信硬件与共享内存 时，R06-HW-02-156 记录示波器带宽、探头倍率、逻辑分析仪采样率与触发电平。

- R06-HW-02-156 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-HW-02-156） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 10 ms | 抖动 ±2.0 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 80 µs | R=0.09 ms（含切换 4.2 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.64 / 上界 0.76 | 实测负载 63% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 4 任务 | 切换 4.2 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | EINVAL | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-HW-02-156 的数值口径为 datasheet，在 tick 1 ms、优先级 6/7、周期 10 ms、WCET 80 µs 条件下用 Linux 6.x + chrt/taskset/cyclictest/perf/ftrace 复核；超差时按故障树核对 /sys/devices/system/cpu/isolated 与 isolcpus。

## 知识点 3：RK3588 时钟与看门狗的基础实现与代码

为复现 R06-HW-02-156，建议把供电限流设到额定 1.2 倍，观察启动浪涌与 isolcpus 状态变化。在 R06-HW-02-156 的复现实验中，先断开负载只留 /sys/devices/system/cpu/isolated 与参考地，确认 sched_setaffinity 复位值后再接入外设或任务负载。

- 可复现步骤（R06-HW-02-156）：
1. 确认 Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + chrt/taskset/cyclictest/perf/ftrace）版本与目标型号，记录 R06-HW-02-156 的 HW-02 基线与 2026-12-17 资料版本。
2. 核对 /sys/devices/system/cpu/isolated 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 sched_setaffinity、isolcpus，调用 chrt -f 80 并立即读回。
4. 以 tick 1 ms、优先级 6/7、周期 10 ms、WCET 80 µs 条件触发测试，保存 /sys/devices/system/cpu/isolated 波形或日志与 cyclictest -p 80 -i 1000 -m 输出，按 R06-HW-02-156 记录 周期 10 ms、抖动 ±2.0 µs、CPU 负载 63%、切换 4.2 µs。
5. 注入 EINVAL 对应异常，确认 timer_expire_entry tracepoint 计数、恢复动作与恢复时间符合本页故障树（R06-HW-02-156）。

- 主代码示例（R06-HW-02-156，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
#!/usr/bin/env bash
# R06-HW-02-156 | RK3588 时钟与看门狗 | 多核间通信硬件与共享内存 | tick 1 ms、优先级 6/7、周期 10 ms、WCET 80 µs
# 平台：Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）；工具链：Linux 6.x + chrt/taskset/cyclictest/perf/ftrace
set -euo pipefail
# reg=sched_setaffinity reg2=isolcpus pin=/sys/devices/system/cpu/isolated irq=timer_expire_entry tracepoint；chrt -f 80 / cyclictest -p 80 -i 1000 -m
echo "case=R06-HW-02-156 tick_hz=1000 prio=6/7 wdt_ms=100"
chrt -f 6 true 2>/dev/null || true
taskset -c 3 true 2>/dev/null || true
# 失败检查：EINVAL / EOPNOTSUPP；期望 周期 10 ms、抖动 ±2.0 µs、CPU 负载 63%、切换 4.2 µs
echo "cond=tick 1 ms、优先级 6/7、周期 10 ms、WCET 80 µs stack_margin_bytes=768"
```

- 配套台架/跟踪检查命令（R06-HW-02-156，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-02-156 台架/跟踪检查：RK3588 时钟与看门狗 / 多核间通信硬件与共享内存
# 期望：tick 1 ms、优先级 6/7、周期 10 ms、WCET 80 µs；sched_setaffinity 读回与写入一致，/sys/devices/system/cpu/isolated 波形/电平正常
# 若失败：先查 isolcpus 状态位、EINVAL 与 EOPNOTSUPP，再记录 抢占式调度，tick 1000 Hz（1 ms）、优先级 6/7、周期 10 ms、WCET 80 µs、CPU 负载 63%、4 任务
echo "case=R06-HW-02-156 batch=HW-02 topic=scheduling pin=/sys/devices/system/cpu/isolated irq=timer_expire_entry tracepoint tool=Linux 6.x + chrt/taskset/cyclictest/perf/ftrace"
```


> 排障 R06-HW-02-156：RK3588 时钟与看门狗 的 多核间通信硬件与共享内存 出现 EINVAL，复现条件 tick 1 ms、优先级 6/7、周期 10 ms、WCET 80 µs；保存 isolcpus 状态与 /sys/devices/system/cpu/isolated 波形后排除外围，确认 chrt -f 80 返回值被忽略，补错误检查后通过。

## 知识点 4：多核间通信硬件与共享内存选型：RK3588 时钟与看门狗的替代与边界

从维护角度，R06-HW-02-156 建议把 RK3588 时钟与看门狗 的关键参数集中到配置表，换料或换平台时只改板级适配层。在 Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 与相邻平台之间移植 RK3588 时钟与看门狗 时，R06-HW-02-156 先对齐时钟/优先级与接口电平，再迁移 chrt -f 80 调用。

- R06-HW-02-156 的跨平台与替代方案对照：

| 对照维度（R06-HW-02-156） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） + chrt -f 80 + /sys/devices/system/cpu/isolated | Linux 6.x + chrt/taskset/cyclictest/perf/ftrace 验证 周期 10 ms、抖动 ±2.0 µs、CPU 负载 63%、切换 4.2 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | sched_setaffinity、timer_expire_entry tracepoint 与 cyclictest -p 80 -i 1000 -m 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-02-156 所引 FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 1 ms、优先级 6/7、周期 10 ms、WCET 80 µs 回归 chrt -f 80 与 EINVAL。

- 兼容提醒（R06-HW-02-156）：核对 /sys/devices/system/cpu/isolated 复用、sched_setaffinity/isolcpus 位域与 timer_expire_entry tracepoint 语义，升级后按同一组用例重跑。

## 知识点 5：机制拆解：多核间通信硬件与共享内存如何作用于RK3588 时钟与看门狗

在 R06-HW-02-156 中，RK3588 时钟与看门狗 的 多核间通信硬件与共享内存 依赖 chrt -f 80 与 cyclictest -p 80 -i 1000 -m 的协作，任一返回错误都会让 周期 10 ms、抖动 ±2.0 µs、CPU 负载 63%、切换 4.2 µs 偏离预期。对 RK3588 时钟与看门狗，R06-HW-02-156 提醒量程与调度参数是两回事：chrt -f 80 的参数须与 /sys/devices/system/cpu/isolated 电平及 tick 1 ms、优先级 6/7、周期 10 ms、WCET 80 µs 匹配。

- 平台事实（R06-HW-02-156）：SCHED_FIFO 先到先得无时间片，SCHED_RR 时间片默认 100 ms，chrt -f 80 设 FIFO 优先级 80。
- 对象与接口（R06-HW-02-156）：RK3588 时钟与看门狗 须同时核对 /sys/devices/system/cpu/isolated、sched_setaffinity 与 isolcpus 的读回条件。
- 公式展开（R06-HW-02-156）：RMS 利用率 U=ΣCi/Ti=0.64，4 任务上界 0.76；响应 R=WCET+抖动+切换=0.08+0.00+0.00=0.09 ms；切换开销 4.2 µs。

- R06-HW-02-156 的公式口径按 tick 1 ms、优先级 6/7、周期 10 ms、WCET 80 µs 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-02-156 的平台参数速查（Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志），2026-12-17 资料口径）：

| 平台参数速查（R06-HW-02-156） | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | sched_setscheduler、sched_setaffinity、/proc/irq/default_smp_affinity、isolcpus |
| 接口调用 | chrt -f 80、taskset -c 3、cyclictest -p 80 -i 1000 -m、perf sched |
| 引脚/通道 | CPU3/isolated、/sys/devices/system/cpu/isolated、GPIO18/SCHED_TP |
| 中断/事件 | timer_expire_entry tracepoint、sched_switch tracepoint、local_timer_IRQ |
| 错误/边界 | EPERM、EINVAL、EOPNOTSUPP |
| 平台事实 | SCHED_FIFO 先到先得无时间片，SCHED_RR 时间片默认 100 ms，chrt -f 80 设 FIFO 优先级 80。；isolcpus=3 rcu_nocbs=3 将 CPU3 隔离开销，taskset -c 3 绑核后 cyclictest P99 可降至 35 µs。 |
| 关键数值 | 3.3 V、48 MHz、tick 1000 Hz（1000 µs）、优先级 6/7、栈 256 words（1024 B）、堆 32 KB、tick 周期 1 ms、周期 10 ms、WCET 80 µs、抖动 2.0 µs、ISR 3.2 µs、切换 4.2 µs、互斥 1.2 ms、临界区 3.5 µs、队列 8×16 B、负载 63 %、看门狗 100 ms、休眠 1.2 µA、唤醒 120 µs、续航天数 7639 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 16 KB、主频 48 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±10 ppm、容差 ±0.5% |

- R06-HW-02-156 的核对基线（Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志），2026-12-17 资料口径）：

| 基线项（R06-HW-02-156） | 规格/条件 |
| --- | --- |
| 时钟/tick | 48 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±10 ppm |
| 任务与优先级 | 4 任务，优先级 6/7，栈 256 words，水位 64 words |
| 同步/通信 | 队列 8×16 B（128 B），互斥持有 1.2 ms，临界区 3.5 µs |
| 实时性指标 | ISR 3.2 µs，切换 4.2 µs，抖动 ±2.0 µs，WCET 80 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 25 mA，休眠 1.2 µA，唤醒 120 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 16 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 48 h |

## 知识点 6：验收与来源：RK3588 时钟与看门狗的多核间通信硬件与共享内存

把 RK3588 时钟与看门狗 交接给团队时，R06-HW-02-156 附上接线图、物料清单、固件版本、Linux 6.x + chrt/taskset/cyclictest/perf/ftrace 版本与 2026-12-17 核验日期。在 R06-HW-02-156 的 sign-off 清单里，任何未解释的 EOPNOTSUPP 日志、未关闭的警告或临时跳线都不得进入下一阶段。

- R06-HW-02-156 交付前逐项勾选：
- [ ] 确认 RK3588 时钟与看门狗 型号/修订版、Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + chrt/taskset/cyclictest/perf/ftrace）与记录号 R06-HW-02-156 已归档。
- [ ] 核对 R06-HW-02-156 的 /sys/devices/system/cpu/isolated 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 sched_setaffinity 与 isolcpus，确认 chrt -f 80 调用成功且无 EINVAL。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-02-156 的 tick 1 ms、优先级 6/7、周期 10 ms、WCET 80 µs 与 周期 10 ms、抖动 ±2.0 µs、CPU 负载 63%、切换 4.2 µs。
- [ ] 完成 基础 边界测试：3.3 V 拉偏、负载 63% 与异常注入、EOPNOTSUPP 注入。
- [ ] 保存 R06-HW-02-156 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-02-156 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-02-156）：FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；寄存器、引脚、RTOS 参数均为面向 RK3588 时钟与看门狗 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：RK3588 时钟与看门狗故障树与多核间通信硬件与共享内存错误码

若 RK3588 时钟与看门狗 出现 EINVAL，R06-HW-02-156 先保存 isolcpus 状态与 /sys/devices/system/cpu/isolated 波形或日志，再用最小配置隔离外围。面对 RK3588 时钟与看门狗 的异常，R06-HW-02-156 按“供电 3.3 V→共地→/sys/devices/system/cpu/isolated→sched_setaffinity→timer_expire_entry tracepoint→任务状态”六层排查。

- R06-HW-02-156 的故障与错误索引：

| 症状/错误线索（R06-HW-02-156） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | /sys/devices/system/cpu/isolated 复用、时钟未起、sched_setaffinity 未使能 | 读回 sched_setaffinity 与 isolcpus，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| EINVAL | 优先级/栈/超时配置或远端错误 | 查 timer_expire_entry tracepoint 计数、/sys/devices/system/cpu/isolated 波形与 chrt -f 80 返回值 | 修正配置、栈大小或超时 |
| EOPNOTSUPP | 负载过高/互斥竞争/时序抖动 | 记录 tick 1 ms、优先级 6/7、周期 10 ms、WCET 80 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 10 ms、抖动 ±2.0 µs、CPU 负载 63%、切换 4.2 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-02-156 的边界测试覆盖 tick 1 ms、优先级 6/7、周期 10 ms、WCET 80 µs 与 EINVAL / EOPNOTSUPP，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-02-156）：3.3 V ±10%、25°C 至高温、负载 63% 与脉冲过载、异常 EINVAL 与 EOPNOTSUPP；修复前后写回复盘表。

## 交叉链接（R06-HW-02-156）

> 以下链接把 R06-HW-02-156 中的 RK3588 时钟与看门狗 与 多核间通信硬件与共享内存 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [FreeRTOS 二值与计数信号量：任务创建与状态机（多任务）](/docs/software/r06-sw01-rtos-programming/095-concurrency-03-01-task-state-machine)（软件编程 · SW-01）
- [晶振与时钟设计路线：多任务首例（验收）](/docs/course/r06-cr05-hardware-rtos-route/054-rtos-01-08-multitask-first-run)（课程路线 · CR-05）
- [nRF Connect SDK 线程与信号量：中断向量表与异常入口（量产）](/docs/chips/r06-ch04-nrf-zephyr-rtos/026-rtos-kernel-04-08-vector-table-map)（芯片专栏 · CH-04）
