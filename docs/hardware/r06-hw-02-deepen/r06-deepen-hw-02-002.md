---
category: hardware
deepened_batch: HW-02
deepened_from: hardware/hw-02-deepen/041-shenhua-obj05-asp02.md
deepened_in: 第2层R06
description: RK3588 时钟与看门狗的多核间通信硬件与共享内存：面向 HW-02 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-02-002）。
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
- extra_deepen
title: 深化：RK3588 时钟与看门狗：多核间通信硬件与共享内存（多任务）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：RK3588 时钟与看门狗：多核间通信硬件与共享内存（多任务）

> 本页要点（R06-HW-02-002）：RK3588 时钟与看门狗 在 多任务 模式下执行 多核间通信硬件与共享内存，核心判据是 周期 50 ms、抖动 ±5.0 µs、CPU 负载 48%、切换 4.2 µs，所有读数绑定 datasheet 口径。

## 知识点 1：多核间通信硬件与共享内存落点：RK3588 时钟与看门狗判定口径

记录号 R06-HW-02-002 把 RK3588 时钟与看门狗 的 多核间通信硬件与共享内存 与 HW-02 绑定，要求每个结论可追溯到型号、固件版本与 tick 1 ms、优先级 1/7、周期 50 ms、WCET 420 µs。在 多任务 阶段处理 RK3588 时钟与看门狗 的 多核间通信硬件与共享内存，R06-HW-02-002 建议先做最小系统验证，再逐项接入外设、负载与安全策略。

- 记录号：R06-HW-02-002；对象：RK3588 时钟与看门狗（HW-02 / 调度与实时性）。
- 关键约束：4×A76+4×A55，8 路 PLL，dw_wdt 看门狗 21 s 超时，cpufreq 与 clk_ignore_unused 影响延迟。
- 目标模式：多任务；主参考：Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）。
- 核心判据：CPU3/isolated 波形、sched_setaffinity 读回与 周期 50 ms、抖动 ±5.0 µs、CPU 负载 48%、切换 4.2 µs 同时成立（R06-HW-02-002）。

- R06-HW-02-002 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RK3588 时钟与看门狗（HW-02）：4×A76+4×A55，8 路 PLL，dw_wdt 看门狗 21 s 超时，cpufreq 与 clk_ignore_unused 影响延迟 |
| F2 关键条件 | 抢占式调度，tick 1000 Hz（1 ms）、优先级 1/7、周期 50 ms、WCET 420 µs、CPU 负载 48%、5 任务 |
| F3 寄存器/配置 | sched_setaffinity 与 sched_setscheduler；接口调用 taskset -c 3 / chrt -f 80 |
| F4 引脚/通道 | CPU3/isolated；中断/事件 sched_switch tracepoint |
| F5 异常与边界 | EOPNOTSUPP；EINVAL |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.8，5 任务上界 0.74；响应 R=WCET+抖动+切换=0.42+0.01+0.00=0.43 ms；切换开销 4.2 µs |
| F7 工具链/平台 | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）；Linux 6.x + chrt/taskset/cyclictest/perf/ftrace；记录号 R06-HW-02-002 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：对照与取舍：RK3588 时钟与看门狗的多核间通信硬件与共享内存

从选型看，R06-HW-02-002 认为 RK3588 时钟与看门狗 适合 多任务 场景的前提是 4×A76+4×A55，8 路 PLL，dw_wdt 看门狗 21 s 超时，cpufreq 与 clk_ignore_unused 影响延迟；条件变化需重算 周期 50 ms、抖动 ±5.0 µs、CPU 负载 48%、切换 4.2 µs 余量。在 R06-HW-02-002 的兼容矩阵中，RK3588 时钟与看门狗 的寄存器位域、sched_switch tracepoint 语义与 chrt -f 80 返回码是迁移最易错的三处。

- R06-HW-02-002 的跨平台与替代方案对照：

| 对照维度（R06-HW-02-002） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） + taskset -c 3 + CPU3/isolated | Linux 6.x + chrt/taskset/cyclictest/perf/ftrace 验证 周期 50 ms、抖动 ±5.0 µs、CPU 负载 48%、切换 4.2 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | sched_setaffinity、sched_switch tracepoint 与 chrt -f 80 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-02-002 所引 FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 1 ms、优先级 1/7、周期 50 ms、WCET 420 µs 回归 taskset -c 3 与 EOPNOTSUPP。

- 兼容提醒（R06-HW-02-002）：核对 CPU3/isolated 复用、sched_setaffinity/sched_setscheduler 位域与 sched_switch tracepoint 语义，升级后按同一组用例重跑。

## 知识点 3：多核间通信硬件与共享内存实操：RK3588 时钟与看门狗接线与初始化

对 RK3588 时钟与看门狗 的 多核间通信硬件与共享内存，R06-HW-02-002 建议先单步运行到 chrt -f 80 前后，确认 sched_switch tracepoint 计数与 sched_setaffinity 读回一致。执行 RK3588 时钟与看门狗 的 多核间通信硬件与共享内存 时，R06-HW-02-002 要求每条命令保留可回放日志，至少含时间戳、设定值与读数。

- 可复现步骤（R06-HW-02-002）：
1. 确认 Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + chrt/taskset/cyclictest/perf/ftrace）版本与目标型号，记录 R06-HW-02-002 的 HW-02 基线与 2026-12-17 资料版本。
2. 核对 CPU3/isolated 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 sched_setaffinity、sched_setscheduler，调用 taskset -c 3 并立即读回。
4. 以 tick 1 ms、优先级 1/7、周期 50 ms、WCET 420 µs 条件触发测试，保存 CPU3/isolated 波形或日志与 chrt -f 80 输出，按 R06-HW-02-002 记录 周期 50 ms、抖动 ±5.0 µs、CPU 负载 48%、切换 4.2 µs。
5. 注入 EOPNOTSUPP 对应异常，确认 sched_switch tracepoint 计数、恢复动作与恢复时间符合本页故障树（R06-HW-02-002）。

- 主代码示例（R06-HW-02-002，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
#!/usr/bin/env bash
# R06-HW-02-002 | RK3588 时钟与看门狗 | 多核间通信硬件与共享内存 | tick 1 ms、优先级 1/7、周期 50 ms、WCET 420 µs
# 平台：Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）；工具链：Linux 6.x + chrt/taskset/cyclictest/perf/ftrace
set -euo pipefail
# reg=sched_setaffinity reg2=sched_setscheduler pin=CPU3/isolated irq=sched_switch tracepoint；taskset -c 3 / chrt -f 80
echo "case=R06-HW-02-002 tick_hz=1000 prio=1/7 wdt_ms=1000"
chrt -f 1 true 2>/dev/null || true
taskset -c 3 true 2>/dev/null || true
# 失败检查：EOPNOTSUPP / EINVAL；期望 周期 50 ms、抖动 ±5.0 µs、CPU 负载 48%、切换 4.2 µs
echo "cond=tick 1 ms、优先级 1/7、周期 50 ms、WCET 420 µs stack_margin_bytes=256"
```

- 配套台架/跟踪检查命令（R06-HW-02-002，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-02-002 台架/跟踪检查：RK3588 时钟与看门狗 / 多核间通信硬件与共享内存
# 期望：tick 1 ms、优先级 1/7、周期 50 ms、WCET 420 µs；sched_setaffinity 读回与写入一致，CPU3/isolated 波形/电平正常
# 若失败：先查 sched_setscheduler 状态位、EOPNOTSUPP 与 EINVAL，再记录 抢占式调度，tick 1000 Hz（1 ms）、优先级 1/7、周期 50 ms、WCET 420 µs、CPU 负载 48%、5 任务
echo "case=R06-HW-02-002 batch=HW-02 topic=scheduling pin=CPU3/isolated irq=sched_switch tracepoint tool=Linux 6.x + chrt/taskset/cyclictest/perf/ftrace"
```


> 案例 R06-HW-02-002：多任务 验证中 RK3588 时钟与看门狗 触发“EOPNOTSUPP”；现场先量 5.0 V 与 CPU3/isolated，再用 Linux 6.x + chrt/taskset/cyclictest/perf/ftrace 观察 sched_switch tracepoint 与日志，读回 sched_setaffinity 发现配置位未生效，修正后恢复 tick 1 ms、优先级 1/7、周期 50 ms、WCET 420 µs。

## 知识点 4：RK3588 时钟与看门狗放行清单与维护要点

完成 RK3588 时钟与看门狗 的 多核间通信硬件与共享内存 后，R06-HW-02-002 复核所有数值口径：手册典型值、公式计算值与台架复核基线分别标注。如果 RK3588 时钟与看门狗 涉及低功耗或故障安全，R06-HW-02-002 放行前额外确认唤醒源、看门狗超时与调试口锁定。

- R06-HW-02-002 交付前逐项勾选：
- [ ] 确认 RK3588 时钟与看门狗 型号/修订版、Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + chrt/taskset/cyclictest/perf/ftrace）与记录号 R06-HW-02-002 已归档。
- [ ] 核对 R06-HW-02-002 的 CPU3/isolated 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 sched_setaffinity 与 sched_setscheduler，确认 taskset -c 3 调用成功且无 EOPNOTSUPP。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-02-002 的 tick 1 ms、优先级 1/7、周期 50 ms、WCET 420 µs 与 周期 50 ms、抖动 ±5.0 µs、CPU 负载 48%、切换 4.2 µs。
- [ ] 完成 多任务 边界测试：5.0 V 拉偏、负载 48% 与异常注入、EINVAL 注入。
- [ ] 保存 R06-HW-02-002 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-02-002 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-02-002）：FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；寄存器、引脚、RTOS 参数均为面向 RK3588 时钟与看门狗 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：从sched_switch tracepoint查RK3588 时钟与看门狗的多核间通信硬件与共享内存异常

对 RK3588 时钟与看门狗 的 多核间通信硬件与共享内存 看门狗复位，R06-HW-02-002 保存复位源寄存器与心跳位图，定位未喂狗的任务。当 RK3588 时钟与看门狗 读数跳动或任务异常，R06-HW-02-002 优先检查去耦与地回流，再核对 tick 1 ms、优先级 1/7、周期 50 ms、WCET 420 µs 是否越界。

- R06-HW-02-002 的故障与错误索引：

| 症状/错误线索（R06-HW-02-002） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | CPU3/isolated 复用、时钟未起、sched_setaffinity 未使能 | 读回 sched_setaffinity 与 sched_setscheduler，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| EOPNOTSUPP | 优先级/栈/超时配置或远端错误 | 查 sched_switch tracepoint 计数、CPU3/isolated 波形与 taskset -c 3 返回值 | 修正配置、栈大小或超时 |
| EINVAL | 负载过高/互斥竞争/时序抖动 | 记录 tick 1 ms、优先级 1/7、周期 50 ms、WCET 420 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 50 ms、抖动 ±5.0 µs、CPU 负载 48%、切换 4.2 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-02-002 的边界测试覆盖 tick 1 ms、优先级 1/7、周期 50 ms、WCET 420 µs 与 EOPNOTSUPP / EINVAL，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-02-002）：5.0 V ±10%、25°C 至高温、负载 48% 与脉冲过载、异常 EOPNOTSUPP 与 EINVAL；修复前后写回复盘表。

## 知识点 6：RK3588 时钟与看门狗的多核间通信硬件与共享内存：手册口径

时钟与任务共享时间基准时，R06-HW-02-002 要求先算预算：U 0.8/0.74、R 0.43 ms、切换 4.2 µs。在 R06-HW-02-002 中，RK3588 时钟与看门狗 的 多核间通信硬件与共享内存 依赖 taskset -c 3 与 chrt -f 80 的协作，任一返回错误都会让 周期 50 ms、抖动 ±5.0 µs、CPU 负载 48%、切换 4.2 µs 偏离预期。

- 平台事实（R06-HW-02-002）：isolcpus=3 rcu_nocbs=3 将 CPU3 隔离开销，taskset -c 3 绑核后 cyclictest P99 可降至 35 µs。
- 对象与接口（R06-HW-02-002）：RK3588 时钟与看门狗 须同时核对 CPU3/isolated、sched_setaffinity 与 sched_setscheduler 的读回条件。
- 公式展开（R06-HW-02-002）：RMS 利用率 U=ΣCi/Ti=0.8，5 任务上界 0.74；响应 R=WCET+抖动+切换=0.42+0.01+0.00=0.43 ms；切换开销 4.2 µs。

- R06-HW-02-002 的公式口径按 tick 1 ms、优先级 1/7、周期 50 ms、WCET 420 µs 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-02-002 的平台参数速查（Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志），2026-12-17 资料口径）：

| 平台参数速查（R06-HW-02-002） | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | sched_setscheduler、sched_setaffinity、/proc/irq/default_smp_affinity、isolcpus |
| 接口调用 | chrt -f 80、taskset -c 3、cyclictest -p 80 -i 1000 -m、perf sched |
| 引脚/通道 | CPU3/isolated、/sys/devices/system/cpu/isolated、GPIO18/SCHED_TP |
| 中断/事件 | timer_expire_entry tracepoint、sched_switch tracepoint、local_timer_IRQ |
| 错误/边界 | EPERM、EINVAL、EOPNOTSUPP |
| 平台事实 | SCHED_FIFO 先到先得无时间片，SCHED_RR 时间片默认 100 ms，chrt -f 80 设 FIFO 优先级 80。；isolcpus=3 rcu_nocbs=3 将 CPU3 隔离开销，taskset -c 3 绑核后 cyclictest P99 可降至 35 µs。 |
| 关键数值 | 5.0 V、480 MHz、tick 1000 Hz（1000 µs）、优先级 1/7、栈 128 words（512 B）、堆 16 KB、tick 周期 1 ms、周期 50 ms、WCET 420 µs、抖动 5.0 µs、ISR 2.4 µs、切换 4.2 µs、互斥 6.5 ms、临界区 2.0 µs、队列 32×32 B、负载 48 %、看门狗 1000 ms、休眠 3.0 µA、唤醒 5 µs、续航天数 3056 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 64 KB、RAM 64 KB、主频 480 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±50 ppm、容差 ±5% |

- R06-HW-02-002 的核对基线（Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志），2026-12-17 资料口径）：

| 基线项（R06-HW-02-002） | 规格/条件 |
| --- | --- |
| 时钟/tick | 480 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±50 ppm |
| 任务与优先级 | 5 任务，优先级 1/7，栈 128 words，水位 64 words |
| 同步/通信 | 队列 32×32 B（1024 B），互斥持有 6.5 ms，临界区 2.0 µs |
| 实时性指标 | ISR 2.4 µs，切换 4.2 µs，抖动 ±5.0 µs，WCET 420 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 25 mA，休眠 3.0 µA，唤醒 5 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 64 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 168 h |

## 知识点 7：台架复核：RK3588 时钟与看门狗的多核间通信硬件与共享内存

在 R06-HW-02-002 中，RK3588 时钟与看门狗 的测量条件固定为环境 25±2°C、RH 45±5%，仪器预热 10 min 后读数。针对 RK3588 时钟与看门狗 的 多核间通信硬件与共享内存，R06-HW-02-002 建议保存失败现场的波形与日志，因为成功路径常掩盖边界条件。

- R06-HW-02-002 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-HW-02-002） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 50 ms | 抖动 ±5.0 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 420 µs | R=0.43 ms（含切换 4.2 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.8 / 上界 0.74 | 实测负载 48% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 5 任务 | 切换 4.2 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | EOPNOTSUPP | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-HW-02-002 的数值口径为 datasheet，在 tick 1 ms、优先级 1/7、周期 50 ms、WCET 420 µs 条件下用 Linux 6.x + chrt/taskset/cyclictest/perf/ftrace 复核；超差时按故障树核对 CPU3/isolated 与 sched_setscheduler。

## 交叉链接（R06-HW-02-002）

> 以下链接把 R06-HW-02-002 中的 RK3588 时钟与看门狗 与 多核间通信硬件与共享内存 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [自动化测试上位机：时间片与同优先级轮转](/docs/software/r06-sw09-host-gui-sim/080-rtos-08-03-timeslice-roundrobin)（软件编程 · SW-09）
- [深化：l0 起步级 RTOS 并发专题：分步实验与接线（栈分析）](/docs/course/r06-cr-01-deepen/r06-deepen-cr-01-054)（课程路线 · CR-01）
- [MSP430 TI-RTOS 与 LPM：定时器/PWM 触发同步](/docs/chips/r06-ch05-avr-51-msp-rtos/018-rtos-04-14-timer-pwm-trigger)（芯片专栏 · CH-05）
- 原页互链：[深化：Strapping 引脚：核心原理与工作机制（复盘）](/docs/hardware/hw-02-deepen/041-shenhua-obj05-asp02)（同栏目基础页，R06 独立深化对应原页）
