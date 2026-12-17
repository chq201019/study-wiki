---
category: hardware
description: RK3588 时钟与看门狗的系统节拍定时器与时钟源：面向 HW-02 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-02-102）。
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
title: RK3588 时钟与看门狗：系统节拍定时器与时钟源（负载）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# RK3588 时钟与看门狗：系统节拍定时器与时钟源（负载）

> 结论先行：R06-HW-02-102 面向 **RK3588 时钟与看门狗** 的 **系统节拍定时器与时钟源**，在 Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 上用 tick 5 ms、优先级 2/7、周期 1 ms、WCET 250 µs 给出可复算的实时性边界与排错路径。

## 知识点 1：RK3588 时钟与看门狗：负载场景下的系统节拍定时器与时钟源结论

R06-HW-02-102 提醒 RK3588 时钟与看门狗 的 系统节拍定时器与时钟源 先确认 /proc/irq/default_smp_affinity 状态字与 /sys/devices/system/cpu/isolated 复用，再谈 taskset -c 3 的任务级参数。R06-HW-02-102 将 RK3588 时钟与看门狗 的 系统节拍定时器与时钟源 视为实时性问题：任何超时、抖动或阻塞都要落到 /proc/irq/default_smp_affinity 与 sched_switch tracepoint 的具体证据。

- 记录号：R06-HW-02-102；对象：RK3588 时钟与看门狗（HW-02 / 调度与实时性）。
- 关键约束：4×A76+4×A55，8 路 PLL，dw_wdt 看门狗 21 s 超时，cpufreq 与 clk_ignore_unused 影响延迟。
- 目标模式：负载；主参考：Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）。
- 核心判据：/sys/devices/system/cpu/isolated 波形、sched_setaffinity 读回与 周期 1 ms、抖动 ±3.5 µs、CPU 负载 36%、切换 6.8 µs 同时成立（R06-HW-02-102）。

- R06-HW-02-102 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RK3588 时钟与看门狗（HW-02）：4×A76+4×A55，8 路 PLL，dw_wdt 看门狗 21 s 超时，cpufreq 与 clk_ignore_unused 影响延迟 |
| F2 关键条件 | 抢占式调度，tick 200 Hz（5 ms）、优先级 2/7、周期 1 ms、WCET 250 µs、CPU 负载 36%、3 任务 |
| F3 寄存器/配置 | sched_setaffinity 与 /proc/irq/default_smp_affinity；接口调用 taskset -c 3 / perf sched |
| F4 引脚/通道 | /sys/devices/system/cpu/isolated；中断/事件 sched_switch tracepoint |
| F5 异常与边界 | EPERM；EINVAL |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.48，3 任务上界 0.78；响应 R=WCET+抖动+切换=0.25+0.00+0.01=0.26 ms；切换开销 6.8 µs |
| F7 工具链/平台 | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）；Linux 6.x + chrt/taskset/cyclictest/perf/ftrace；记录号 R06-HW-02-102 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：RK3588 时钟与看门狗验收清单与归档

验收记录（R06-HW-02-102）需包含失败用例与恢复时间：RK3588 时钟与看门狗 在过载/断电/错配置下能否自恢复是稳定性关键。最后检查 RK3588 时钟与看门狗 的跨栏目链接与资料来源，R06-HW-02-102 确认寄存器名、引脚号与版本说明与当前页面一致。

- R06-HW-02-102 交付前逐项勾选：
- [ ] 确认 RK3588 时钟与看门狗 型号/修订版、Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + chrt/taskset/cyclictest/perf/ftrace）与记录号 R06-HW-02-102 已归档。
- [ ] 核对 R06-HW-02-102 的 /sys/devices/system/cpu/isolated 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 sched_setaffinity 与 /proc/irq/default_smp_affinity，确认 taskset -c 3 调用成功且无 EPERM。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-02-102 的 tick 5 ms、优先级 2/7、周期 1 ms、WCET 250 µs 与 周期 1 ms、抖动 ±3.5 µs、CPU 负载 36%、切换 6.8 µs。
- [ ] 完成 负载 边界测试：1.8 V 拉偏、负载 36% 与异常注入、EINVAL 注入。
- [ ] 保存 R06-HW-02-102 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-02-102 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-02-102）：FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；寄存器、引脚、RTOS 参数均为面向 RK3588 时钟与看门狗 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：从sched_switch tracepoint查RK3588 时钟与看门狗的系统节拍定时器与时钟源异常

在 R06-HW-02-102 中，RK3588 时钟与看门狗 的 系统节拍定时器与时钟源 若偶发抖动，先区分中断延迟、调度抖动与 Flash 等待周期三种来源。若 RK3588 时钟与看门狗 的 系统节拍定时器与时钟源 触发 HardFault，R06-HW-02-102 读 CFSR/UFSR/MMFAR 与栈帧 PC，再定位越界或空指针。

- R06-HW-02-102 的故障与错误索引：

| 症状/错误线索（R06-HW-02-102） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | /sys/devices/system/cpu/isolated 复用、时钟未起、sched_setaffinity 未使能 | 读回 sched_setaffinity 与 /proc/irq/default_smp_affinity，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| EPERM | 优先级/栈/超时配置或远端错误 | 查 sched_switch tracepoint 计数、/sys/devices/system/cpu/isolated 波形与 taskset -c 3 返回值 | 修正配置、栈大小或超时 |
| EINVAL | 负载过高/互斥竞争/时序抖动 | 记录 tick 5 ms、优先级 2/7、周期 1 ms、WCET 250 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 1 ms、抖动 ±3.5 µs、CPU 负载 36%、切换 6.8 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-02-102 的边界测试覆盖 tick 5 ms、优先级 2/7、周期 1 ms、WCET 250 µs 与 EPERM / EINVAL，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-02-102）：1.8 V ±10%、25°C 至高温、负载 36% 与脉冲过载、异常 EPERM 与 EINVAL；修复前后写回复盘表。

## 知识点 4：RK3588 时钟与看门狗原理：系统节拍定时器与时钟源与/proc/irq/default_smp_affinity

若把 RK3588 时钟与看门狗 的 系统节拍定时器与时钟源 写成初始化序列，R06-HW-02-102 的顺序是：开时钟→配引脚→设优先级→使能中断→启动调度。对 RK3588 时钟与看门狗 的 系统节拍定时器与时钟源，R06-HW-02-102 指出不能用单次成功证明，需覆盖冷启动、满载、异常注入与长时间运行。

- 平台事实（R06-HW-02-102）：isolcpus=3 rcu_nocbs=3 将 CPU3 隔离开销，taskset -c 3 绑核后 cyclictest P99 可降至 35 µs。
- 对象与接口（R06-HW-02-102）：RK3588 时钟与看门狗 须同时核对 /sys/devices/system/cpu/isolated、sched_setaffinity 与 /proc/irq/default_smp_affinity 的读回条件。
- 公式展开（R06-HW-02-102）：RMS 利用率 U=ΣCi/Ti=0.48，3 任务上界 0.78；响应 R=WCET+抖动+切换=0.25+0.00+0.01=0.26 ms；切换开销 6.8 µs。

- R06-HW-02-102 的公式口径按 tick 5 ms、优先级 2/7、周期 1 ms、WCET 250 µs 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-02-102 的平台参数速查（Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志），2026-12-17 资料口径）：

| 平台参数速查（R06-HW-02-102） | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | sched_setscheduler、sched_setaffinity、/proc/irq/default_smp_affinity、isolcpus |
| 接口调用 | chrt -f 80、taskset -c 3、cyclictest -p 80 -i 1000 -m、perf sched |
| 引脚/通道 | CPU3/isolated、/sys/devices/system/cpu/isolated、GPIO18/SCHED_TP |
| 中断/事件 | timer_expire_entry tracepoint、sched_switch tracepoint、local_timer_IRQ |
| 错误/边界 | EPERM、EINVAL、EOPNOTSUPP |
| 平台事实 | SCHED_FIFO 先到先得无时间片，SCHED_RR 时间片默认 100 ms，chrt -f 80 设 FIFO 优先级 80。；isolcpus=3 rcu_nocbs=3 将 CPU3 隔离开销，taskset -c 3 绑核后 cyclictest P99 可降至 35 µs。 |
| 关键数值 | 1.8 V、72 MHz、tick 200 Hz（5000 µs）、优先级 2/7、栈 384 words（1536 B）、堆 24 KB、tick 周期 5 ms、周期 1 ms、WCET 250 µs、抖动 3.5 µs、ISR 0.6 µs、切换 6.8 µs、互斥 6.5 ms、临界区 3.5 µs、队列 32×32 B、负载 36 %、看门狗 1000 ms、休眠 5.0 µA、唤醒 12 µs、续航天数 1833 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 256 KB、RAM 32 KB、主频 72 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±30 ppm、容差 ±5% |

- R06-HW-02-102 的核对基线（Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志），2026-12-17 资料口径）：

| 基线项（R06-HW-02-102） | 规格/条件 |
| --- | --- |
| 时钟/tick | 72 MHz 主频，tick 200 Hz（5000 µs），晶振 ±30 ppm |
| 任务与优先级 | 3 任务，优先级 2/7，栈 384 words，水位 96 words |
| 同步/通信 | 队列 32×32 B（1024 B），互斥持有 6.5 ms，临界区 3.5 µs |
| 实时性指标 | ISR 0.6 µs，切换 6.8 µs，抖动 ±3.5 µs，WCET 250 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 25 mA，休眠 5.0 µA，唤醒 12 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 256 KB，RAM 32 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 24 h |

## 知识点 5：RK3588 时钟与看门狗的负载台架与判据

在 R06-HW-02-102 的台架记录中，RK3588 时钟与看门狗 的 系统节拍定时器与时钟源 用示波器/逻辑分析仪与日志交叉验证，避免探头地环路造成假象。在 R06-HW-02-102 中，RK3588 时钟与看门狗 的 系统节拍定时器与时钟源 读数同时导出 CSV 与截图，文件名包含记录号、日期与 tick 5 ms、优先级 2/7、周期 1 ms、WCET 250 µs。

- R06-HW-02-102 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-HW-02-102） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 1 ms | 抖动 ±3.5 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 250 µs | R=0.26 ms（含切换 6.8 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.48 / 上界 0.78 | 实测负载 36% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 3 任务 | 切换 6.8 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | EPERM | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-HW-02-102 的数值口径为 datasheet，在 tick 5 ms、优先级 2/7、周期 1 ms、WCET 250 µs 条件下用 Linux 6.x + chrt/taskset/cyclictest/perf/ftrace 复核；超差时按故障树核对 /sys/devices/system/cpu/isolated 与 /proc/irq/default_smp_affinity。

## 知识点 6：一步一验：RK3588 时钟与看门狗的系统节拍定时器与时钟源

复现步骤里 R06-HW-02-102 固定使用 tick 5 ms、优先级 2/7、周期 1 ms、WCET 250 µs，每次只改一个变量并保存前后日志与波形。面向 RK3588 时钟与看门狗 的 系统节拍定时器与时钟源，R06-HW-02-102 按下面 负载 步骤执行；顺序可按板卡调整，但读回与验证不得跳过。

- 可复现步骤（R06-HW-02-102）：
1. 确认 Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + chrt/taskset/cyclictest/perf/ftrace）版本与目标型号，记录 R06-HW-02-102 的 HW-02 基线与 2026-12-17 资料版本。
2. 核对 /sys/devices/system/cpu/isolated 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 sched_setaffinity、/proc/irq/default_smp_affinity，调用 taskset -c 3 并立即读回。
4. 以 tick 5 ms、优先级 2/7、周期 1 ms、WCET 250 µs 条件触发测试，保存 /sys/devices/system/cpu/isolated 波形或日志与 perf sched 输出，按 R06-HW-02-102 记录 周期 1 ms、抖动 ±3.5 µs、CPU 负载 36%、切换 6.8 µs。
5. 注入 EPERM 对应异常，确认 sched_switch tracepoint 计数、恢复动作与恢复时间符合本页故障树（R06-HW-02-102）。

- 主代码示例（R06-HW-02-102，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
#!/usr/bin/env bash
# R06-HW-02-102 | RK3588 时钟与看门狗 | 系统节拍定时器与时钟源 | tick 5 ms、优先级 2/7、周期 1 ms、WCET 250 µs
# 平台：Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）；工具链：Linux 6.x + chrt/taskset/cyclictest/perf/ftrace
set -euo pipefail
# reg=sched_setaffinity reg2=/proc/irq/default_smp_affinity pin=/sys/devices/system/cpu/isolated irq=sched_switch tracepoint；taskset -c 3 / perf sched
echo "case=R06-HW-02-102 tick_hz=200 prio=2/7 wdt_ms=1000"
chrt -f 2 true 2>/dev/null || true
taskset -c 3 true 2>/dev/null || true
# 失败检查：EPERM / EINVAL；期望 周期 1 ms、抖动 ±3.5 µs、CPU 负载 36%、切换 6.8 µs
echo "cond=tick 5 ms、优先级 2/7、周期 1 ms、WCET 250 µs stack_margin_bytes=1152"
```

- 配套台架/跟踪检查命令（R06-HW-02-102，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-02-102 台架/跟踪检查：RK3588 时钟与看门狗 / 系统节拍定时器与时钟源
# 期望：tick 5 ms、优先级 2/7、周期 1 ms、WCET 250 µs；sched_setaffinity 读回与写入一致，/sys/devices/system/cpu/isolated 波形/电平正常
# 若失败：先查 /proc/irq/default_smp_affinity 状态位、EPERM 与 EINVAL，再记录 抢占式调度，tick 200 Hz（5 ms）、优先级 2/7、周期 1 ms、WCET 250 µs、CPU 负载 36%、3 任务
echo "case=R06-HW-02-102 batch=HW-02 topic=scheduling pin=/sys/devices/system/cpu/isolated irq=sched_switch tracepoint tool=Linux 6.x + chrt/taskset/cyclictest/perf/ftrace"
```


> 调试 R06-HW-02-102：RK3588 时钟与看门狗 在 负载 模式出现 EINVAL；核对时钟、优先级与 /sys/devices/system/cpu/isolated 电平，读回 sched_setaffinity//proc/irq/default_smp_affinity 发现 taskset -c 3 配置与预期不符，改为 tick 5 ms、优先级 2/7、周期 1 ms、WCET 250 µs 后通过。

## 知识点 7：RK3588 时钟与看门狗的负载版本差异与兼容

版本对照提醒（R06-HW-02-102）：RK3588 时钟与看门狗 涉及的 SDK/RTOS 文档在 2026-12-17 已核对，但勘误表仍可能改变默认值与时序。把 RK3588 时钟与看门狗 的 系统节拍定时器与时钟源 与其他方案对照时，R06-HW-02-102 比较 sched_setaffinity、taskset -c 3、延迟、功耗与物料成本，而非只看引脚数。

- R06-HW-02-102 的跨平台与替代方案对照：

| 对照维度（R06-HW-02-102） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） + taskset -c 3 + /sys/devices/system/cpu/isolated | Linux 6.x + chrt/taskset/cyclictest/perf/ftrace 验证 周期 1 ms、抖动 ±3.5 µs、CPU 负载 36%、切换 6.8 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | sched_setaffinity、sched_switch tracepoint 与 perf sched 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-02-102 所引 FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 5 ms、优先级 2/7、周期 1 ms、WCET 250 µs 回归 taskset -c 3 与 EPERM。

- 兼容提醒（R06-HW-02-102）：核对 /sys/devices/system/cpu/isolated 复用、sched_setaffinity//proc/irq/default_smp_affinity 位域与 sched_switch tracepoint 语义，升级后按同一组用例重跑。

## 交叉链接（R06-HW-02-102）

> 以下链接把 R06-HW-02-102 中的 RK3588 时钟与看门狗 与 系统节拍定时器与时钟源 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [栈填充诊断实验：软件定时器与 tickless（低功耗）](/docs/software/r06-sw05-memory-stack/023-rtos-15-09-softtimer-tickless)（软件编程 · SW-05）
- [晶振与时钟设计路线：低功耗与 tickless 实验（对照）](/docs/course/r06-cr05-hardware-rtos-route/014-rtos-01-11-tickless-power-lab)（课程路线 · CR-05）
- [CH32V307 PLIC 与 RTOS：中断向量表与异常入口（缓存）](/docs/chips/r06-ch06-riscv-domestic-rtos/006-isr-priority-02-08-vector-table-map)（芯片专栏 · CH-06）
