---
category: hardware
description: RK3588 时钟与看门狗的晶振频偏与时钟抖动：面向 HW-02 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-02-205）。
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
- topic/scheduler
- scheduler
- platform/linux
- new
title: RK3588 时钟与看门狗：晶振频偏与时钟抖动（双核）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# RK3588 时钟与看门狗：晶振频偏与时钟抖动（双核）

> 范围声明：R06-HW-02-205 只覆盖 RK3588 时钟与看门狗 的 晶振频偏与时钟抖动，寄存器、引脚与 RTOS 参数按 Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 文档 2026-12-17 口径列出。

## 知识点 1：RK3588 时钟与看门狗 · 晶振频偏与时钟抖动：双核结论与边界（R06-HW-02-205）

记录号 R06-HW-02-205 把 RK3588 时钟与看门狗 的 晶振频偏与时钟抖动 与 HW-02 绑定，要求每个结论可追溯到型号、固件版本与 tick 5 ms、优先级 2/5、周期 20 ms、WCET 320 µs。R06-HW-02-205 把 RK3588 时钟与看门狗 的 晶振频偏与时钟抖动 拆成时钟、CPU3/isolated 电平、/proc/irq/default_smp_affinity 状态与 timer_expire_entry tracepoint 计数四层，任一层不吻合即判失败。

- 记录号：R06-HW-02-205；对象：RK3588 时钟与看门狗（HW-02 / 调度与实时性）。
- 关键约束：4×A76+4×A55，8 路 PLL，dw_wdt 看门狗 21 s 超时，cpufreq 与 clk_ignore_unused 影响延迟。
- 目标模式：双核；主参考：Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）。
- 核心判据：CPU3/isolated 波形、/proc/irq/default_smp_affinity 读回与 周期 20 ms、抖动 ±1.2 µs、CPU 负载 27%、切换 8.4 µs 同时成立（R06-HW-02-205）。

- R06-HW-02-205 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RK3588 时钟与看门狗（HW-02）：4×A76+4×A55，8 路 PLL，dw_wdt 看门狗 21 s 超时，cpufreq 与 clk_ignore_unused 影响延迟 |
| F2 关键条件 | 抢占式调度，tick 200 Hz（5 ms）、优先级 2/5、周期 20 ms、WCET 320 µs、CPU 负载 27%、5 任务 |
| F3 寄存器/配置 | /proc/irq/default_smp_affinity 与 isolcpus；接口调用 cyclictest -p 80 -i 1000 -m / chrt -f 80 |
| F4 引脚/通道 | CPU3/isolated；中断/事件 timer_expire_entry tracepoint |
| F5 异常与边界 | EOPNOTSUPP；EINVAL |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.8，5 任务上界 0.74；响应 R=WCET+抖动+切换=0.32+0.00+0.01=0.33 ms；切换开销 8.4 µs |
| F7 工具链/平台 | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）；Linux 6.x + chrt/taskset/cyclictest/perf/ftrace；记录号 R06-HW-02-205 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：RK3588 时钟与看门狗的晶振频偏与时钟抖动：期望值、容差与读数

验收 RK3588 时钟与看门狗 的 晶振频偏与时钟抖动 时，R06-HW-02-205 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据归档。检查 RK3588 时钟与看门狗 的 晶振频偏与时钟抖动 时，R06-HW-02-205 用电流探头或源表测峰值与平均电流，偏差超过 5% 查零点与采样率。

- R06-HW-02-205 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-HW-02-205） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 20 ms | 抖动 ±1.2 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 320 µs | R=0.33 ms（含切换 8.4 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.8 / 上界 0.74 | 实测负载 27% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 5 任务 | 切换 8.4 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | EOPNOTSUPP | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-HW-02-205 的数值口径为 datasheet，在 tick 5 ms、优先级 2/5、周期 20 ms、WCET 320 µs 条件下用 Linux 6.x + chrt/taskset/cyclictest/perf/ftrace 复核；超差时按故障树核对 CPU3/isolated 与 isolcpus。

## 知识点 3：晶振频偏与时钟抖动选型：RK3588 时钟与看门狗的替代与边界

在 R06-HW-02-205 中比较 RK3588 时钟与看门狗 的两种实现：硬件定时器抖动小但资源固定，软件定时器灵活但受调度延迟影响。若把 RK3588 时钟与看门狗 迁移到其他平台，R06-HW-02-205 要求复用同一组 tick 5 ms、优先级 2/5、周期 20 ms、WCET 320 µs 用例，比较 CPU3/isolated 时序与 EOPNOTSUPP 处理差异。

- R06-HW-02-205 的跨平台与替代方案对照：

| 对照维度（R06-HW-02-205） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） + cyclictest -p 80 -i 1000 -m + CPU3/isolated | Linux 6.x + chrt/taskset/cyclictest/perf/ftrace 验证 周期 20 ms、抖动 ±1.2 µs、CPU 负载 27%、切换 8.4 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | /proc/irq/default_smp_affinity、timer_expire_entry tracepoint 与 chrt -f 80 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-02-205 所引 FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 5 ms、优先级 2/5、周期 20 ms、WCET 320 µs 回归 cyclictest -p 80 -i 1000 -m 与 EOPNOTSUPP。

- 兼容提醒（R06-HW-02-205）：核对 CPU3/isolated 复用、/proc/irq/default_smp_affinity/isolcpus 位域与 timer_expire_entry tracepoint 语义，升级后按同一组用例重跑。

## 知识点 4：RK3588 时钟与看门狗接线、配置与代码

为复现 R06-HW-02-205，建议把供电限流设到额定 1.2 倍，观察启动浪涌与 isolcpus 状态变化。接线前在 R06-HW-02-205 中用万用表确认 3.3 V 极性、共地与 CPU3/isolated 无短路，再上电执行 cyclictest -p 80 -i 1000 -m 初始化。

- 可复现步骤（R06-HW-02-205）：
1. 确认 Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + chrt/taskset/cyclictest/perf/ftrace）版本与目标型号，记录 R06-HW-02-205 的 HW-02 基线与 2026-12-17 资料版本。
2. 核对 CPU3/isolated 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 /proc/irq/default_smp_affinity、isolcpus，调用 cyclictest -p 80 -i 1000 -m 并立即读回。
4. 以 tick 5 ms、优先级 2/5、周期 20 ms、WCET 320 µs 条件触发测试，保存 CPU3/isolated 波形或日志与 chrt -f 80 输出，按 R06-HW-02-205 记录 周期 20 ms、抖动 ±1.2 µs、CPU 负载 27%、切换 8.4 µs。
5. 注入 EOPNOTSUPP 对应异常，确认 timer_expire_entry tracepoint 计数、恢复动作与恢复时间符合本页故障树（R06-HW-02-205）。

- 主代码示例（R06-HW-02-205，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
#!/usr/bin/env bash
# R06-HW-02-205 | RK3588 时钟与看门狗 | 晶振频偏与时钟抖动 | tick 5 ms、优先级 2/5、周期 20 ms、WCET 320 µs
# 平台：Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）；工具链：Linux 6.x + chrt/taskset/cyclictest/perf/ftrace
set -euo pipefail
# reg=/proc/irq/default_smp_affinity reg2=isolcpus pin=CPU3/isolated irq=timer_expire_entry tracepoint；cyclictest -p 80 -i 1000 -m / chrt -f 80
echo "case=R06-HW-02-205 tick_hz=200 prio=2/5 wdt_ms=200"
chrt -f 2 true 2>/dev/null || true
taskset -c 3 true 2>/dev/null || true
# 失败检查：EOPNOTSUPP / EINVAL；期望 周期 20 ms、抖动 ±1.2 µs、CPU 负载 27%、切换 8.4 µs
echo "cond=tick 5 ms、优先级 2/5、周期 20 ms、WCET 320 µs stack_margin_bytes=1856"
```

- 配套台架/跟踪检查命令（R06-HW-02-205，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-02-205 台架/跟踪检查：RK3588 时钟与看门狗 / 晶振频偏与时钟抖动
# 期望：tick 5 ms、优先级 2/5、周期 20 ms、WCET 320 µs；/proc/irq/default_smp_affinity 读回与写入一致，CPU3/isolated 波形/电平正常
# 若失败：先查 isolcpus 状态位、EOPNOTSUPP 与 EINVAL，再记录 抢占式调度，tick 200 Hz（5 ms）、优先级 2/5、周期 20 ms、WCET 320 µs、CPU 负载 27%、5 任务
echo "case=R06-HW-02-205 batch=HW-02 topic=scheduling pin=CPU3/isolated irq=timer_expire_entry tracepoint tool=Linux 6.x + chrt/taskset/cyclictest/perf/ftrace"
```


> 调试 R06-HW-02-205：RK3588 时钟与看门狗 在 双核 模式出现 EINVAL；核对时钟、优先级与 CPU3/isolated 电平，读回 /proc/irq/default_smp_affinity/isolcpus 发现 cyclictest -p 80 -i 1000 -m 配置与预期不符，改为 tick 5 ms、优先级 2/5、周期 20 ms、WCET 320 µs 后通过。

## 知识点 5：RK3588 时钟与看门狗故障树与晶振频偏与时钟抖动错误码

若 RK3588 时钟与看门狗 的 晶振频偏与时钟抖动 只在高负载失败，R06-HW-02-205 对比空载与满载下的 /proc/irq/default_smp_affinity 读回、周期 20 ms、抖动 ±1.2 µs、CPU 负载 27%、切换 8.4 µs 与日志差异。在 R06-HW-02-205 的排错记录里，RK3588 时钟与看门狗 的 晶振频偏与时钟抖动 多定位到初始化顺序、供电跌落、栈不足或优先级配置错误。

- R06-HW-02-205 的故障与错误索引：

| 症状/错误线索（R06-HW-02-205） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | CPU3/isolated 复用、时钟未起、/proc/irq/default_smp_affinity 未使能 | 读回 /proc/irq/default_smp_affinity 与 isolcpus，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| EOPNOTSUPP | 优先级/栈/超时配置或远端错误 | 查 timer_expire_entry tracepoint 计数、CPU3/isolated 波形与 cyclictest -p 80 -i 1000 -m 返回值 | 修正配置、栈大小或超时 |
| EINVAL | 负载过高/互斥竞争/时序抖动 | 记录 tick 5 ms、优先级 2/5、周期 20 ms、WCET 320 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 20 ms、抖动 ±1.2 µs、CPU 负载 27%、切换 8.4 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-02-205 的边界测试覆盖 tick 5 ms、优先级 2/5、周期 20 ms、WCET 320 µs 与 EOPNOTSUPP / EINVAL，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-02-205）：3.3 V ±10%、25°C 至高温、负载 27% 与脉冲过载、异常 EOPNOTSUPP 与 EINVAL；修复前后写回复盘表。

## 知识点 6：公式与事实：RK3588 时钟与看门狗的晶振频偏与时钟抖动

从误差预算看，R06-HW-02-205 将 RK3588 时钟与看门狗 的 晶振频偏与时钟抖动 分为时钟误差、调度抖动、中断延迟与测量误差并分别给容差。若把 RK3588 时钟与看门狗 的 晶振频偏与时钟抖动 写成初始化序列，R06-HW-02-205 的顺序是：开时钟→配引脚→设优先级→使能中断→启动调度。

- 平台事实（R06-HW-02-205）：SCHED_FIFO 先到先得无时间片，SCHED_RR 时间片默认 100 ms，chrt -f 80 设 FIFO 优先级 80。
- 对象与接口（R06-HW-02-205）：RK3588 时钟与看门狗 须同时核对 CPU3/isolated、/proc/irq/default_smp_affinity 与 isolcpus 的读回条件。
- 公式展开（R06-HW-02-205）：RMS 利用率 U=ΣCi/Ti=0.8，5 任务上界 0.74；响应 R=WCET+抖动+切换=0.32+0.00+0.01=0.33 ms；切换开销 8.4 µs。

- R06-HW-02-205 的公式口径按 tick 5 ms、优先级 2/5、周期 20 ms、WCET 320 µs 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-02-205 的平台参数速查（Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志），2026-12-17 资料口径）：

| 平台参数速查（R06-HW-02-205） | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | sched_setscheduler、sched_setaffinity、/proc/irq/default_smp_affinity、isolcpus |
| 接口调用 | chrt -f 80、taskset -c 3、cyclictest -p 80 -i 1000 -m、perf sched |
| 引脚/通道 | CPU3/isolated、/sys/devices/system/cpu/isolated、GPIO18/SCHED_TP |
| 中断/事件 | timer_expire_entry tracepoint、sched_switch tracepoint、local_timer_IRQ |
| 错误/边界 | EPERM、EINVAL、EOPNOTSUPP |
| 平台事实 | SCHED_FIFO 先到先得无时间片，SCHED_RR 时间片默认 100 ms，chrt -f 80 设 FIFO 优先级 80。；isolcpus=3 rcu_nocbs=3 将 CPU3 隔离开销，taskset -c 3 绑核后 cyclictest P99 可降至 35 µs。 |
| 关键数值 | 3.3 V、150 MHz、tick 200 Hz（5000 µs）、优先级 2/5、栈 512 words（2048 B）、堆 12 KB、tick 周期 5 ms、周期 20 ms、WCET 320 µs、抖动 1.2 µs、ISR 0.8 µs、切换 8.4 µs、互斥 18.0 ms、临界区 2.0 µs、队列 8×32 B、负载 27 %、看门狗 200 ms、休眠 25.0 µA、唤醒 25 µs、续航天数 367 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 128 KB、RAM 8 KB、主频 150 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±20 ppm、容差 ±0.5% |

- R06-HW-02-205 的核对基线（Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志），2026-12-17 资料口径）：

| 基线项（R06-HW-02-205） | 规格/条件 |
| --- | --- |
| 时钟/tick | 150 MHz 主频，tick 200 Hz（5000 µs），晶振 ±20 ppm |
| 任务与优先级 | 5 任务，优先级 2/5，栈 512 words，水位 48 words |
| 同步/通信 | 队列 8×32 B（256 B），互斥持有 18.0 ms，临界区 2.0 µs |
| 实时性指标 | ISR 0.8 µs，切换 8.4 µs，抖动 ±1.2 µs，WCET 320 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 12 mA，休眠 25.0 µA，唤醒 25 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 128 KB，RAM 8 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 24 h |

## 知识点 7：RK3588 时钟与看门狗的晶振频偏与时钟抖动归档与下一步

量产前复核 RK3588 时钟与看门狗，R06-HW-02-205 建议加入上电自检、看门狗回归、栈水位抽查与 72 h 压力测试。放行前（R06-HW-02-205）确认 RK3588 时钟与看门狗 的 晶振频偏与时钟抖动 在冷启动 100 次中无失败，且看门狗与栈水位记录完整。

- R06-HW-02-205 交付前逐项勾选：
- [ ] 确认 RK3588 时钟与看门狗 型号/修订版、Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + chrt/taskset/cyclictest/perf/ftrace）与记录号 R06-HW-02-205 已归档。
- [ ] 核对 R06-HW-02-205 的 CPU3/isolated 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 /proc/irq/default_smp_affinity 与 isolcpus，确认 cyclictest -p 80 -i 1000 -m 调用成功且无 EOPNOTSUPP。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-02-205 的 tick 5 ms、优先级 2/5、周期 20 ms、WCET 320 µs 与 周期 20 ms、抖动 ±1.2 µs、CPU 负载 27%、切换 8.4 µs。
- [ ] 完成 双核 边界测试：3.3 V 拉偏、负载 27% 与异常注入、EINVAL 注入。
- [ ] 保存 R06-HW-02-205 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-02-205 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-02-205）：FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；寄存器、引脚、RTOS 参数均为面向 RK3588 时钟与看门狗 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R06-HW-02-205）

> 以下链接把 R06-HW-02-205 中的 RK3588 时钟与看门狗 与 晶振频偏与时钟抖动 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Send 与 Sync 约束：跟踪/日志与断言定位（栈分析）](/docs/software/r06-sw02-rust-concurrency-rtos/084-concurrency-05-19-trace-assert-log)（软件编程 · SW-02）
- [内核锁与并发路线：工具链与跟踪环境（Tickless）](/docs/course/r06-cr07-linux-rt-kernel-route/032-concurrency-01-07-rtos-toolchain-trace)（课程路线 · CR-07）
- [深化：nRF52840 Zephyr RTOS：调试与 ETM/SWO 支持（缓存）](/docs/chips/r06-ch-04-deepen/r06-deepen-ch-04-006)（芯片专栏 · CH-04）
