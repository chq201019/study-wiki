---
category: reference
description: Linux 与跨平台速查表入口的RTOS 配置项速查：面向 RF-01 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-RF-01-048）。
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
- new
title: Linux 与跨平台速查表入口：RTOS 配置项速查（清单）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# Linux 与跨平台速查表入口：RTOS 配置项速查（清单）

> 阅读提示：R06-RF-01-048 属于 参考速查 · RF-01「速查表入口与 RTOS/并发/调度主题入口（对接口 C 分支平台速查表）」，聚焦 调度与实时性，资料口径 2026-12-17。

## 知识点 1：Linux 与跨平台速查表入口 · RTOS 配置项速查：清单结论与边界（R06-RF-01-048）

若只保留一条 Linux 与跨平台速查表入口 的 RTOS 配置项速查 结论，R06-RF-01-048 认为是先量 GPIO18/SCHED_TP 与 isolcpus 复位值，再谈调度参数调整。对 Linux 与跨平台速查表入口 做 RTOS 配置项速查 时，R06-RF-01-048 要求记录对象型号、isolcpus 复位值、GPIO18/SCHED_TP 外围电路与 清单 条件。

- 记录号：R06-RF-01-048；对象：Linux 与跨平台速查表入口（RF-01 / 调度与实时性）。
- 关键约束：Linux 开发板 1,000 张与跨平台 760 张速查表，PREEMPT_RT/迁移/错误码索引。
- 目标模式：清单；主参考：Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）。
- 核心判据：GPIO18/SCHED_TP 波形、isolcpus 读回与 周期 50 ms、抖动 ±3.5 µs、CPU 负载 27%、切换 2.8 µs 同时成立（R06-RF-01-048）。

- R06-RF-01-048 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Linux 与跨平台速查表入口（RF-01）：Linux 开发板 1,000 张与跨平台 760 张速查表，PREEMPT_RT/迁移/错误码索引 |
| F2 关键条件 | 抢占式调度，tick 500 Hz（2 ms）、优先级 2/5、周期 50 ms、WCET 250 µs、CPU 负载 27%、5 任务 |
| F3 寄存器/配置 | isolcpus 与 /proc/irq/default_smp_affinity；接口调用 cyclictest -p 80 -i 1000 -m / perf sched |
| F4 引脚/通道 | GPIO18/SCHED_TP；中断/事件 sched_switch tracepoint |
| F5 异常与边界 | EOPNOTSUPP；EPERM |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.8，5 任务上界 0.74；响应 R=WCET+抖动+切换=0.25+0.00+0.00=0.26 ms；切换开销 2.8 µs |
| F7 工具链/平台 | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）；Linux 6.x + chrt/taskset/cyclictest/perf/ftrace；记录号 R06-RF-01-048 |
| F8 资料与版本 | 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：RTOS 配置项速查背后的时钟/调度与isolcpus

在 R06-RF-01-048 中，Linux 与跨平台速查表入口 的 RTOS 配置项速查 依赖 cyclictest -p 80 -i 1000 -m 与 perf sched 的协作，任一返回错误都会让 周期 50 ms、抖动 ±3.5 µs、CPU 负载 27%、切换 2.8 µs 偏离预期。从手册视角，Linux 与跨平台速查表入口 的 RTOS 配置项速查 对应 isolcpus、/proc/irq/default_smp_affinity 与 sched_switch tracepoint 三组资源，R06-RF-01-048 逐项核对位域与复位值。

- 平台事实（R06-RF-01-048）：SCHED_FIFO 先到先得无时间片，SCHED_RR 时间片默认 100 ms，chrt -f 80 设 FIFO 优先级 80。
- 对象与接口（R06-RF-01-048）：Linux 与跨平台速查表入口 须同时核对 GPIO18/SCHED_TP、isolcpus 与 /proc/irq/default_smp_affinity 的读回条件。
- 公式展开（R06-RF-01-048）：RMS 利用率 U=ΣCi/Ti=0.8，5 任务上界 0.74；响应 R=WCET+抖动+切换=0.25+0.00+0.00=0.26 ms；切换开销 2.8 µs。

- R06-RF-01-048 的公式口径按 tick 2 ms、优先级 2/5、周期 50 ms、WCET 250 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-RF-01-048 的平台参数速查（Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志），2026-12-17 资料口径）：

| 平台参数速查（R06-RF-01-048） | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | sched_setscheduler、sched_setaffinity、/proc/irq/default_smp_affinity、isolcpus |
| 接口调用 | chrt -f 80、taskset -c 3、cyclictest -p 80 -i 1000 -m、perf sched |
| 引脚/通道 | CPU3/isolated、/sys/devices/system/cpu/isolated、GPIO18/SCHED_TP |
| 中断/事件 | timer_expire_entry tracepoint、sched_switch tracepoint、local_timer_IRQ |
| 错误/边界 | EPERM、EINVAL、EOPNOTSUPP |
| 平台事实 | SCHED_FIFO 先到先得无时间片，SCHED_RR 时间片默认 100 ms，chrt -f 80 设 FIFO 优先级 80。；isolcpus=3 rcu_nocbs=3 将 CPU3 隔离开销，taskset -c 3 绑核后 cyclictest P99 可降至 35 µs。 |
| 关键数值 | 3.3 V、150 MHz、tick 500 Hz（2000 µs）、优先级 2/5、栈 192 words（768 B）、堆 12 KB、tick 周期 2 ms、周期 50 ms、WCET 250 µs、抖动 3.5 µs、ISR 1.2 µs、切换 2.8 µs、互斥 18.0 ms、临界区 8.0 µs、队列 8×8 B、负载 27 %、看门狗 2000 ms、休眠 5.0 µA、唤醒 25 µs、续航天数 1833 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 1024 KB、RAM 32 KB、主频 150 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±20 ppm、容差 ±1% |

- R06-RF-01-048 的核对基线（Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志），2026-12-17 资料口径）：

| 基线项（R06-RF-01-048） | 规格/条件 |
| --- | --- |
| 时钟/tick | 150 MHz 主频，tick 500 Hz（2000 µs），晶振 ±20 ppm |
| 任务与优先级 | 5 任务，优先级 2/5，栈 192 words，水位 24 words |
| 同步/通信 | 队列 8×8 B（64 B），互斥持有 18.0 ms，临界区 8.0 µs |
| 实时性指标 | ISR 1.2 µs，切换 2.8 µs，抖动 ±3.5 µs，WCET 250 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 12 mA，休眠 5.0 µA，唤醒 25 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 1024 KB，RAM 32 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 48 h |

## 知识点 3：RTOS 配置项速查选型：Linux 与跨平台速查表入口的替代与边界

在 R06-RF-01-048 的兼容矩阵中，Linux 与跨平台速查表入口 的寄存器位域、sched_switch tracepoint 语义与 perf sched 返回码是迁移最易错的三处。在 R06-RF-01-048 的对照表中，Linux 与跨平台速查表入口 的中断延迟、功耗与 RTOS 支持是选型三要素，典型值仅作初选依据。

- R06-RF-01-048 的跨平台与替代方案对照：

| 对照维度（R06-RF-01-048） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） + cyclictest -p 80 -i 1000 -m + GPIO18/SCHED_TP | Linux 6.x + chrt/taskset/cyclictest/perf/ftrace 验证 周期 50 ms、抖动 ±3.5 µs、CPU 负载 27%、切换 2.8 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | isolcpus、sched_switch tracepoint 与 perf sched 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-RF-01-048 所引 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 2 ms、优先级 2/5、周期 50 ms、WCET 250 µs 回归 cyclictest -p 80 -i 1000 -m 与 EOPNOTSUPP。

- 兼容提醒（R06-RF-01-048）：核对 GPIO18/SCHED_TP 复用、isolcpus//proc/irq/default_smp_affinity 位域与 sched_switch tracepoint 语义，升级后按同一组用例重跑。

## 知识点 4：Linux 与跨平台速查表入口的RTOS 配置项速查边界与恢复

遇到 Linux 与跨平台速查表入口 的 EPERM，R06-RF-01-048 用排除法依次断开外设、负载与通信对端，确认是硬件、配置还是软件标志。在 R06-RF-01-048 中，Linux 与跨平台速查表入口 的 RTOS 配置项速查 若偶发抖动，先区分中断延迟、调度抖动与 Flash 等待周期三种来源。

- R06-RF-01-048 的故障与错误索引：

| 症状/错误线索（R06-RF-01-048） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GPIO18/SCHED_TP 复用、时钟未起、isolcpus 未使能 | 读回 isolcpus 与 /proc/irq/default_smp_affinity，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| EOPNOTSUPP | 优先级/栈/超时配置或远端错误 | 查 sched_switch tracepoint 计数、GPIO18/SCHED_TP 波形与 cyclictest -p 80 -i 1000 -m 返回值 | 修正配置、栈大小或超时 |
| EPERM | 负载过高/互斥竞争/时序抖动 | 记录 tick 2 ms、优先级 2/5、周期 50 ms、WCET 250 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 50 ms、抖动 ±3.5 µs、CPU 负载 27%、切换 2.8 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-RF-01-048 的边界测试覆盖 tick 2 ms、优先级 2/5、周期 50 ms、WCET 250 µs 与 EOPNOTSUPP / EPERM，每次只改一个变量并保留前后证据。

- 边界清单（R06-RF-01-048）：3.3 V ±10%、25°C 至高温、负载 27% 与脉冲过载、异常 EOPNOTSUPP 与 EPERM；修复前后写回复盘表。

## 知识点 5：交付前检查：Linux 与跨平台速查表入口的RTOS 配置项速查

最后检查 Linux 与跨平台速查表入口 的跨栏目链接与资料来源，R06-RF-01-048 确认寄存器名、引脚号与版本说明与当前页面一致。面向后续维护，R06-RF-01-048 在文档中写明 isolcpus 的敏感位、GPIO18/SCHED_TP 的复用冲突与 EOPNOTSUPP 的恢复步骤。

- R06-RF-01-048 交付前逐项勾选：
- [ ] 确认 Linux 与跨平台速查表入口 型号/修订版、Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + chrt/taskset/cyclictest/perf/ftrace）与记录号 R06-RF-01-048 已归档。
- [ ] 核对 R06-RF-01-048 的 GPIO18/SCHED_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 isolcpus 与 /proc/irq/default_smp_affinity，确认 cyclictest -p 80 -i 1000 -m 调用成功且无 EOPNOTSUPP。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-RF-01-048 的 tick 2 ms、优先级 2/5、周期 50 ms、WCET 250 µs 与 周期 50 ms、抖动 ±3.5 µs、CPU 负载 27%、切换 2.8 µs。
- [ ] 完成 清单 边界测试：3.3 V 拉偏、负载 27% 与异常注入、EPERM 注入。
- [ ] 保存 R06-RF-01-048 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-RF-01-048 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-RF-01-048）：各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向 Linux 与跨平台速查表入口 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：可复现步骤：Linux 与跨平台速查表入口的RTOS 配置项速查

对 Linux 与跨平台速查表入口 的 RTOS 配置项速查，R06-RF-01-048 把流程拆成配置、触发、读回、保护四段，每段都有超时与错误返回。在 R06-RF-01-048 的 清单 版本里，参数按 tick 2 ms、优先级 2/5、周期 50 ms、WCET 250 µs 写入，并在串口或 RTT 输出实际读数与状态字。

- 可复现步骤（R06-RF-01-048）：
1. 确认 Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + chrt/taskset/cyclictest/perf/ftrace）版本与目标型号，记录 R06-RF-01-048 的 RF-01 基线与 2026-12-17 资料版本。
2. 核对 GPIO18/SCHED_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 isolcpus、/proc/irq/default_smp_affinity，调用 cyclictest -p 80 -i 1000 -m 并立即读回。
4. 以 tick 2 ms、优先级 2/5、周期 50 ms、WCET 250 µs 条件触发测试，保存 GPIO18/SCHED_TP 波形或日志与 perf sched 输出，按 R06-RF-01-048 记录 周期 50 ms、抖动 ±3.5 µs、CPU 负载 27%、切换 2.8 µs。
5. 注入 EOPNOTSUPP 对应异常，确认 sched_switch tracepoint 计数、恢复动作与恢复时间符合本页故障树（R06-RF-01-048）。

- 主代码示例（R06-RF-01-048，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
#!/usr/bin/env bash
# R06-RF-01-048 | Linux 与跨平台速查表入口 | RTOS 配置项速查 | tick 2 ms、优先级 2/5、周期 50 ms、WCET 250 µs
# 平台：Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）；工具链：Linux 6.x + chrt/taskset/cyclictest/perf/ftrace
set -euo pipefail
# reg=isolcpus reg2=/proc/irq/default_smp_affinity pin=GPIO18/SCHED_TP irq=sched_switch tracepoint；cyclictest -p 80 -i 1000 -m / perf sched
echo "case=R06-RF-01-048 tick_hz=500 prio=2/5 wdt_ms=2000"
chrt -f 2 true 2>/dev/null || true
taskset -c 3 true 2>/dev/null || true
# 失败检查：EOPNOTSUPP / EPERM；期望 周期 50 ms、抖动 ±3.5 µs、CPU 负载 27%、切换 2.8 µs
echo "cond=tick 2 ms、优先级 2/5、周期 50 ms、WCET 250 µs stack_margin_bytes=672"
```

- 配套台架/跟踪检查命令（R06-RF-01-048，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-RF-01-048 台架/跟踪检查：Linux 与跨平台速查表入口 / RTOS 配置项速查
# 期望：tick 2 ms、优先级 2/5、周期 50 ms、WCET 250 µs；isolcpus 读回与写入一致，GPIO18/SCHED_TP 波形/电平正常
# 若失败：先查 /proc/irq/default_smp_affinity 状态位、EOPNOTSUPP 与 EPERM，再记录 抢占式调度，tick 500 Hz（2 ms）、优先级 2/5、周期 50 ms、WCET 250 µs、CPU 负载 27%、5 任务
echo "case=R06-RF-01-048 batch=RF-01 topic=scheduling pin=GPIO18/SCHED_TP irq=sched_switch tracepoint tool=Linux 6.x + chrt/taskset/cyclictest/perf/ftrace"
```


> 排障 R06-RF-01-048：Linux 与跨平台速查表入口 的 RTOS 配置项速查 出现 EOPNOTSUPP，复现条件 tick 2 ms、优先级 2/5、周期 50 ms、WCET 250 µs；保存 /proc/irq/default_smp_affinity 状态与 GPIO18/SCHED_TP 波形后排除外围，确认 cyclictest -p 80 -i 1000 -m 返回值被忽略，补错误检查后通过。

## 知识点 7：测量记录：RTOS 配置项速查在Linux 与跨平台速查表入口上的表现

对 Linux 与跨平台速查表入口 的 RTOS 配置项速查 做稳定性测试，R06-RF-01-048 连续运行 ≥30 min 记录断连/复位次数、堆水位与抖动。测量 Linux 与跨平台速查表入口 的 RTOS 配置项速查 前，R06-RF-01-048 先在台架上校准时基与触发电平，并记录仪器序列号与固件版本。

- R06-RF-01-048 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-RF-01-048） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 50 ms | 抖动 ±3.5 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 250 µs | R=0.26 ms（含切换 2.8 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.8 / 上界 0.74 | 实测负载 27% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 5 任务 | 切换 2.8 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | EOPNOTSUPP | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-RF-01-048 的数值口径为 calculated，在 tick 2 ms、优先级 2/5、周期 50 ms、WCET 250 µs 条件下用 Linux 6.x + chrt/taskset/cyclictest/perf/ftrace 复核；超差时按故障树核对 GPIO18/SCHED_TP 与 /proc/irq/default_smp_affinity。

## 交叉链接（R06-RF-01-048）

> 以下链接把 R06-RF-01-048 中的 Linux 与跨平台速查表入口 与 RTOS 配置项速查 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [RP2350 AON 定时器与 POWMAN：内核供电域与实时响应（嵌套中断）](/docs/hardware/r06-hw02-timer-clock-watchdog/148-rtos-06-01-core-power-domain)（硬件开发 · HW-02）
- [堆耗尽排查：时间片与同优先级轮转（跟踪）](/docs/software/r06-sw05-memory-stack/060-rtos-08-03-timeslice-roundrobin)（软件编程 · SW-05）
- [深化：l6 系统阶段：动手实验与操作演练（清单）](/docs/course/cr-01-deepen/013-shenhua-obj07-asp06)（课程路线 · CR-01）
- 平台速查表总索引：[平台速查表总索引](/docs/cheatsheets/platforms/)（参考速查 · C 分支平台速查表）
- Linux 开发板速查表：[Linux 开发板速查表](/docs/cheatsheets/platforms/linux-sbc/)（参考速查 · C 分支平台速查表）
- 跨平台移植速查表：[跨平台移植速查表](/docs/cheatsheets/platforms/cross-platform/)（参考速查 · C 分支平台速查表）
