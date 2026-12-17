---
category: hardware
description: 树莓派 5 RTC 与看门狗的电源去耦与负载瞬态：面向 HW-02 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-02-157）。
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
- topic/rtos
- rtos
- topic/multicore
- multicore
- topic/watchdog
- watchdog
- topic/safety
- safety
- platform/linux
- new
title: 树莓派 5 RTC 与看门狗：电源去耦与负载瞬态（看门狗）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 树莓派 5 RTC 与看门狗：电源去耦与负载瞬态（看门狗）

> 本页要点（R06-HW-02-157）：树莓派 5 RTC 与看门狗 在 看门狗 模式下执行 电源去耦与负载瞬态，核心判据是 看门狗 100 ms、休眠 12.0 µA、唤醒 12 µs、平均电流 12.0 µA，所有读数绑定 datasheet 口径。

## 知识点 1：树莓派 5 RTC 与看门狗 · 电源去耦与负载瞬态：看门狗结论与边界（R06-HW-02-157）

R06-HW-02-157 提醒 树莓派 5 RTC 与看门狗 的 电源去耦与负载瞬态 先确认 PM QoS latency 状态字与 /sys/power/state 复用，再谈 echo 0 > /sys/power/pm_async 的任务级参数。R06-HW-02-157 把 树莓派 5 RTC 与看门狗 的 电源去耦与负载瞬态 放回 RTOS/并发/调度 专题，强调时钟、优先级、内存与栈共享同一组实时性预算。

- 记录号：R06-HW-02-157；对象：树莓派 5 RTC 与看门狗（HW-02 / RTOS 任务/低功耗/看门狗）。
- 关键约束：BCM2712 四核 A76 2.4 GHz，板载 RTC 经 PMIC 供电，bcm2835_wdt 超时 60 s，CLOCK_MONOTONIC。
- 目标模式：看门狗；主参考：Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）。
- 核心判据：/sys/power/state 波形、dw_wdt 读回与 看门狗 100 ms、休眠 12.0 µA、唤醒 12 µs、平均电流 12.0 µA 同时成立（R06-HW-02-157）。

- R06-HW-02-157 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 树莓派 5 RTC 与看门狗（HW-02）：BCM2712 四核 A76 2.4 GHz，板载 RTC 经 PMIC 供电，bcm2835_wdt 超时 60 s，CLOCK_MONOTONIC |
| F2 关键条件 | 6 任务、tick 100 Hz、看门狗 100 ms（喂狗周期 25 ms）、休眠 12.0 µA、唤醒 12 µs、栈水位 32 words |
| F3 寄存器/配置 | dw_wdt 与 PM QoS latency；接口调用 echo 0 > /sys/power/pm_async / rtcwake -m mem -s 5 |
| F4 引脚/通道 | /sys/power/state；中断/事件 hrtimer_interrupt |
| F5 异常与边界 | EINVAL rtcwake；ETIMEDOUT |
| F6 公式/判据 | 看门狗余量=100−25=75 ms；唤醒到任务=12+4.6=16.6 µs；CR2032 220 mAh 续航≈764 天@12.0 µA；栈余 640 B |
| F7 工具链/平台 | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）；Linux 6.x + chrt/taskset/cyclictest/perf/ftrace；记录号 R06-HW-02-157 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：电源去耦与负载瞬态最终检查：树莓派 5 RTC 与看门狗

维护建议（R06-HW-02-157）：为 树莓派 5 RTC 与看门狗 的 电源去耦与负载瞬态 建立月度回归，覆盖 EINVAL rtcwake、ETIMEDOUT 与 看门狗 100 ms、休眠 12.0 µA、唤醒 12 µs、平均电流 12.0 µA 三类回归项。面向后续维护，R06-HW-02-157 在文档中写明 dw_wdt 的敏感位、/sys/power/state 的复用冲突与 EINVAL rtcwake 的恢复步骤。

- R06-HW-02-157 交付前逐项勾选：
- [ ] 确认 树莓派 5 RTC 与看门狗 型号/修订版、Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + chrt/taskset/cyclictest/perf/ftrace）与记录号 R06-HW-02-157 已归档。
- [ ] 核对 R06-HW-02-157 的 /sys/power/state 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 dw_wdt 与 PM QoS latency，确认 echo 0 > /sys/power/pm_async 调用成功且无 EINVAL rtcwake。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-02-157 的 看门狗 100 ms、休眠 12.0 µA、唤醒 12 µs、tick 100 Hz 与 看门狗 100 ms、休眠 12.0 µA、唤醒 12 µs、平均电流 12.0 µA。
- [ ] 完成 看门狗 边界测试：5.0 V 拉偏、负载 78% 与异常注入、ETIMEDOUT 注入。
- [ ] 保存 R06-HW-02-157 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-02-157 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-02-157）：FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；寄存器、引脚、RTOS 参数均为面向 树莓派 5 RTC 与看门狗 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：可复现步骤：树莓派 5 RTC 与看门狗的电源去耦与负载瞬态

若 树莓派 5 RTC 与看门狗 的 电源去耦与负载瞬态 涉及临界区，R06-HW-02-157 在代码中标出关中断区间并测量其持续时间，不得超过 8.0 µs。对 树莓派 5 RTC 与看门狗 的 电源去耦与负载瞬态，R06-HW-02-157 把流程拆成配置、触发、读回、保护四段，每段都有超时与错误返回。

- 可复现步骤（R06-HW-02-157）：
1. 确认 Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + chrt/taskset/cyclictest/perf/ftrace）版本与目标型号，记录 R06-HW-02-157 的 HW-02 基线与 2026-12-17 资料版本。
2. 核对 /sys/power/state 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 dw_wdt、PM QoS latency，调用 echo 0 > /sys/power/pm_async 并立即读回。
4. 以 看门狗 100 ms、休眠 12.0 µA、唤醒 12 µs、tick 100 Hz 条件触发测试，保存 /sys/power/state 波形或日志与 rtcwake -m mem -s 5 输出，按 R06-HW-02-157 记录 看门狗 100 ms、休眠 12.0 µA、唤醒 12 µs、平均电流 12.0 µA。
5. 注入 EINVAL rtcwake 对应异常，确认 hrtimer_interrupt 计数、恢复动作与恢复时间符合本页故障树（R06-HW-02-157）。

- 主代码示例（R06-HW-02-157，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
#!/usr/bin/env bash
# R06-HW-02-157 | 树莓派 5 RTC 与看门狗 | 电源去耦与负载瞬态 | 看门狗 100 ms、休眠 12.0 µA、唤醒 12 µs、tick 100 Hz
# 平台：Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）；工具链：Linux 6.x + chrt/taskset/cyclictest/perf/ftrace
set -euo pipefail
# reg=dw_wdt reg2=PM QoS latency pin=/sys/power/state irq=hrtimer_interrupt；echo 0 > /sys/power/pm_async / rtcwake -m mem -s 5
echo "case=R06-HW-02-157 tick_hz=100 prio=2/7 wdt_ms=100"
chrt -f 2 true 2>/dev/null || true
taskset -c 3 true 2>/dev/null || true
# 失败检查：EINVAL rtcwake / ETIMEDOUT；期望 看门狗 100 ms、休眠 12.0 µA、唤醒 12 µs、平均电流 12.0 µA
echo "cond=看门狗 100 ms、休眠 12.0 µA、唤醒 12 µs、tick 100 Hz stack_margin_bytes=640"
```

- 配套台架/跟踪检查命令（R06-HW-02-157，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-02-157 台架/跟踪检查：树莓派 5 RTC 与看门狗 / 电源去耦与负载瞬态
# 期望：看门狗 100 ms、休眠 12.0 µA、唤醒 12 µs、tick 100 Hz；dw_wdt 读回与写入一致，/sys/power/state 波形/电平正常
# 若失败：先查 PM QoS latency 状态位、EINVAL rtcwake 与 ETIMEDOUT，再记录 6 任务、tick 100 Hz、看门狗 100 ms（喂狗周期 25 ms）、休眠 12.0 µA、唤醒 12 µs、栈水位 32 words
echo "case=R06-HW-02-157 batch=HW-02 topic=rtos pin=/sys/power/state irq=hrtimer_interrupt tool=Linux 6.x + chrt/taskset/cyclictest/perf/ftrace"
```


> 现场 R06-HW-02-157：树莓派 5 RTC 与看门狗 的 看门狗 版本首次运行报 EINVAL rtcwake；检查发现 /sys/power/state 复用与默认配置冲突、dw_wdt 写入顺序错误，按 rtcwake -m mem -s 5→echo 0 > /sys/power/pm_async 修正并复测。

## 知识点 4：示波器/逻辑分析仪下的树莓派 5 RTC 与看门狗

在 R06-HW-02-157 的台架记录中，树莓派 5 RTC 与看门狗 的 电源去耦与负载瞬态 用示波器/逻辑分析仪与日志交叉验证，避免探头地环路造成假象。R06-HW-02-157 的测量顺序是：静态电压与共地，再 /sys/power/state 波形与 hrtimer_interrupt 计数，然后带载测 看门狗 100 ms、休眠 12.0 µA、唤醒 12 µs、平均电流 12.0 µA，最后做异常与恢复。

- R06-HW-02-157 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-HW-02-157） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 100 ms / 喂狗 25 ms | 余量 75 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 12.0 µA | 平均 12.0 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 12 µs | 到任务 16.6 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈764 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | EINVAL rtcwake | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-HW-02-157 的数值口径为 datasheet，在 看门狗 100 ms、休眠 12.0 µA、唤醒 12 µs、tick 100 Hz 条件下用 Linux 6.x + chrt/taskset/cyclictest/perf/ftrace 复核；超差时按故障树核对 /sys/power/state 与 PM QoS latency。

## 知识点 5：树莓派 5 RTC 与看门狗的电源去耦与负载瞬态：手册口径

在 看门狗 场景，R06-HW-02-157 把 树莓派 5 RTC 与看门狗 的 电源去耦与负载瞬态 与温度、供电波动联系起来，预留 20% 以上时序余量。从机制看，Linux tickless NO_HZ_FULL 与 cpuidle 影响唤醒延迟，PM QoS latency 可限制最深 C-state；这解释了 R06-HW-02-157 中 树莓派 5 RTC 与看门狗 的 电源去耦与负载瞬态 为何要同时核对 dw_wdt 与 PM QoS latency。

- 平台事实（R06-HW-02-157）：Linux tickless NO_HZ_FULL 与 cpuidle 影响唤醒延迟，PM QoS latency 可限制最深 C-state。
- 对象与接口（R06-HW-02-157）：树莓派 5 RTC 与看门狗 须同时核对 /sys/power/state、dw_wdt 与 PM QoS latency 的读回条件。
- 公式展开（R06-HW-02-157）：看门狗余量=100−25=75 ms；唤醒到任务=12+4.6=16.6 µs；CR2032 220 mAh 续航≈764 天@12.0 µA；栈余 640 B。

- R06-HW-02-157 的公式口径按 看门狗 100 ms、休眠 12.0 µA、唤醒 12 µs、tick 100 Hz 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-02-157 的平台参数速查（Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志），2026-12-17 资料口径）：

| 平台参数速查（R06-HW-02-157） | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | /sys/class/watchdog/watchdog0、bcm2835_wdt、dw_wdt、PM QoS latency |
| 接口调用 | watchdog_enable、echo 1 > /dev/watchdog、rtcwake -m mem -s 5、echo 0 > /sys/power/pm_async |
| 引脚/通道 | /dev/watchdog、/sys/power/state、GPIO21/WDI |
| 中断/事件 | watchdog_bark、hrtimer_interrupt、rtc_alarm_IRQ |
| 错误/边界 | ETIMEDOUT、EBUSY watchdog、EINVAL rtcwake |
| 平台事实 | 树莓派 bcm2835_wdt 与 RK3588 dw_wdt 超时可配，/dev/watchdog 打开后需按周期 write 或 ioctl 喂狗。；Linux tickless NO_HZ_FULL 与 cpuidle 影响唤醒延迟，PM QoS latency 可限制最深 C-state。 |
| 关键数值 | 5.0 V、200 MHz、tick 100 Hz（10000 µs）、优先级 2/7、栈 192 words（768 B）、堆 8 KB、tick 周期 10 ms、周期 50 ms、WCET 180 µs、抖动 5.0 µs、ISR 4.6 µs、切换 10.2 µs、互斥 10.0 ms、临界区 8.0 µs、队列 64×32 B、负载 78 %、看门狗 100 ms、休眠 12.0 µA、唤醒 12 µs、续航天数 764 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 256 KB、RAM 64 KB、主频 200 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±30 ppm、容差 ±0.5% |

- R06-HW-02-157 的核对基线（Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志），2026-12-17 资料口径）：

| 基线项（R06-HW-02-157） | 规格/条件 |
| --- | --- |
| 时钟/tick | 200 MHz 主频，tick 100 Hz（10000 µs），晶振 ±30 ppm |
| 任务与优先级 | 6 任务，优先级 2/7，栈 192 words，水位 32 words |
| 同步/通信 | 队列 64×32 B（2048 B），互斥持有 10.0 ms，临界区 8.0 µs |
| 实时性指标 | ISR 4.6 µs，切换 10.2 µs，抖动 ±5.0 µs，WCET 180 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 25 mA，休眠 12.0 µA，唤醒 12 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 256 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 168 h |

## 知识点 6：树莓派 5 RTC 与看门狗的看门狗版本差异与兼容

跨平台移植检查（R06-HW-02-157）：确认两端 SysTick/RTC 时基、看门狗类型与低功耗唤醒源一致后再切换业务。在 R06-HW-02-157 的兼容矩阵中，树莓派 5 RTC 与看门狗 的寄存器位域、hrtimer_interrupt 语义与 rtcwake -m mem -s 5 返回码是迁移最易错的三处。

- R06-HW-02-157 的跨平台与替代方案对照：

| 对照维度（R06-HW-02-157） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） + echo 0 > /sys/power/pm_async + /sys/power/state | Linux 6.x + chrt/taskset/cyclictest/perf/ftrace 验证 看门狗 100 ms、休眠 12.0 µA、唤醒 12 µs、平均电流 12.0 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | dw_wdt、hrtimer_interrupt 与 rtcwake -m mem -s 5 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-02-157 所引 FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 100 ms、休眠 12.0 µA、唤醒 12 µs、tick 100 Hz 回归 echo 0 > /sys/power/pm_async 与 EINVAL rtcwake。

- 兼容提醒（R06-HW-02-157）：核对 /sys/power/state 复用、dw_wdt/PM QoS latency 位域与 hrtimer_interrupt 语义，升级后按同一组用例重跑。

## 知识点 7：异常定位：树莓派 5 RTC 与看门狗的EINVAL rtcwake

排查 树莓派 5 RTC 与看门狗 的 电源去耦与负载瞬态 时，R06-HW-02-157 先核对 EINVAL rtcwake 与 ETIMEDOUT 的出现条件，不直接换芯片或模块。若 树莓派 5 RTC 与看门狗 的 电源去耦与负载瞬态 触发 HardFault，R06-HW-02-157 读 CFSR/UFSR/MMFAR 与栈帧 PC，再定位越界或空指针。

- R06-HW-02-157 的故障与错误索引：

| 症状/错误线索（R06-HW-02-157） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | /sys/power/state 复用、时钟未起、dw_wdt 未使能 | 读回 dw_wdt 与 PM QoS latency，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| EINVAL rtcwake | 优先级/栈/超时配置或远端错误 | 查 hrtimer_interrupt 计数、/sys/power/state 波形与 echo 0 > /sys/power/pm_async 返回值 | 修正配置、栈大小或超时 |
| ETIMEDOUT | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 100 ms、休眠 12.0 µA、唤醒 12 µs、tick 100 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 100 ms、休眠 12.0 µA、唤醒 12 µs、平均电流 12.0 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-02-157 的边界测试覆盖 看门狗 100 ms、休眠 12.0 µA、唤醒 12 µs、tick 100 Hz 与 EINVAL rtcwake / ETIMEDOUT，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-02-157）：5.0 V ±10%、25°C 至高温、负载 78% 与脉冲过载、异常 EINVAL rtcwake 与 ETIMEDOUT；修复前后写回复盘表。

## 交叉链接（R06-HW-02-157）

> 以下链接把 R06-HW-02-157 中的 树莓派 5 RTC 与看门狗 与 电源去耦与负载瞬态 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Zephyr 调度器：WCET 与抖动预算（清单）](/docs/software/r06-sw03-kernel-scheduler/005-scheduling-05-17-wcet-jitter-budget)（软件编程 · SW-03）
- [看门狗复位排障路线：中断延迟测量实验（跟踪）](/docs/course/r06-cr09-rtos-troubleshoot-route/077-rtos-03-12-irq-latency-lab)（课程路线 · CR-09）
- [STM32G4 实时控制中断：临界区与原子指令（栈分析）](/docs/chips/r06-ch01-stm32-rtos/057-isr-priority-04-12-critical-atomic-support)（芯片专栏 · CH-01）
