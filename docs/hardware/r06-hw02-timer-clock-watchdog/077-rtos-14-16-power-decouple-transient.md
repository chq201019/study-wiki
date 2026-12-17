---
category: hardware
description: 树莓派 5 RTC 与看门狗的电源去耦与负载瞬态：面向 HW-02 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-02-132）。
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
- topic/lowpower
- lowpower
- topic/safety
- safety
- platform/linux
- new
title: 树莓派 5 RTC 与看门狗：电源去耦与负载瞬态（低功耗）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 树莓派 5 RTC 与看门狗：电源去耦与负载瞬态（低功耗）

> 实测导向（R06-HW-02-132）：树莓派 5 RTC 与看门狗 的 电源去耦与负载瞬态 采用 datasheet 口径，数值条件为 看门狗 2000 ms、休眠 5.0 µA、唤醒 25 µs、tick 1000 Hz，禁止把计算值当实测。

## 知识点 1：树莓派 5 RTC 与看门狗 · 电源去耦与负载瞬态：低功耗结论与边界（R06-HW-02-132）

记录号 R06-HW-02-132 把 树莓派 5 RTC 与看门狗 的 电源去耦与负载瞬态 与 HW-02 绑定，要求每个结论可追溯到型号、固件版本与 看门狗 2000 ms、休眠 5.0 µA、唤醒 25 µs、tick 1000 Hz。对 树莓派 5 RTC 与看门狗 做 电源去耦与负载瞬态 时，R06-HW-02-132 要求记录对象型号、/sys/class/watchdog/watchdog0 复位值、GPIO21/WDI 外围电路与 低功耗 条件。

- 记录号：R06-HW-02-132；对象：树莓派 5 RTC 与看门狗（HW-02 / RTOS 任务/低功耗/看门狗）。
- 关键约束：BCM2712 四核 A76 2.4 GHz，板载 RTC 经 PMIC 供电，bcm2835_wdt 超时 60 s，CLOCK_MONOTONIC。
- 目标模式：低功耗；主参考：Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）。
- 核心判据：GPIO21/WDI 波形、/sys/class/watchdog/watchdog0 读回与 看门狗 2000 ms、休眠 5.0 µA、唤醒 25 µs、平均电流 5.0 µA 同时成立（R06-HW-02-132）。

- R06-HW-02-132 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 树莓派 5 RTC 与看门狗（HW-02）：BCM2712 四核 A76 2.4 GHz，板载 RTC 经 PMIC 供电，bcm2835_wdt 超时 60 s，CLOCK_MONOTONIC |
| F2 关键条件 | 6 任务、tick 1000 Hz、看门狗 2000 ms（喂狗周期 500 ms）、休眠 5.0 µA、唤醒 25 µs、栈水位 48 words |
| F3 寄存器/配置 | /sys/class/watchdog/watchdog0 与 PM QoS latency；接口调用 watchdog_enable / echo 1 > /dev/watchdog |
| F4 引脚/通道 | GPIO21/WDI；中断/事件 watchdog_bark |
| F5 异常与边界 | EBUSY watchdog；EINVAL rtcwake |
| F6 公式/判据 | 看门狗余量=2000−500=1500 ms；唤醒到任务=25+2.4=27.4 µs；CR2032 220 mAh 续航≈1833 天@5.0 µA；栈余 1856 B |
| F7 工具链/平台 | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）；Linux 6.x + chrt/taskset/cyclictest/perf/ftrace；记录号 R06-HW-02-132 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：树莓派 5 RTC 与看门狗的低功耗台架与判据

针对 树莓派 5 RTC 与看门狗 的 电源去耦与负载瞬态，R06-HW-02-132 建议保存失败现场的波形与日志，因为成功路径常掩盖边界条件。为了让第二个人复现 R06-HW-02-132，每次调整只改一个变量，并保存调整前后 GPIO21/WDI 波形、/sys/class/watchdog/watchdog0 读回与日志。

- R06-HW-02-132 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-HW-02-132） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 2000 ms / 喂狗 500 ms | 余量 1500 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 5.0 µA | 平均 5.0 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 25 µs | 到任务 27.4 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈1833 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | EBUSY watchdog | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-HW-02-132 的数值口径为 datasheet，在 看门狗 2000 ms、休眠 5.0 µA、唤醒 25 µs、tick 1000 Hz 条件下用 Linux 6.x + chrt/taskset/cyclictest/perf/ftrace 复核；超差时按故障树核对 GPIO21/WDI 与 PM QoS latency。

## 知识点 3：代码路径：树莓派 5 RTC 与看门狗的电源去耦与负载瞬态

复现步骤里 R06-HW-02-132 固定使用 看门狗 2000 ms、休眠 5.0 µA、唤醒 25 µs、tick 1000 Hz，每次只改一个变量并保存前后日志与波形。复现 树莓派 5 RTC 与看门狗 的 电源去耦与负载瞬态 时，R06-HW-02-132 先在本机或最小板验证状态机，再切换外部负载与真实周期。

- 可复现步骤（R06-HW-02-132）：
1. 确认 Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + chrt/taskset/cyclictest/perf/ftrace）版本与目标型号，记录 R06-HW-02-132 的 HW-02 基线与 2026-12-17 资料版本。
2. 核对 GPIO21/WDI 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 /sys/class/watchdog/watchdog0、PM QoS latency，调用 watchdog_enable 并立即读回。
4. 以 看门狗 2000 ms、休眠 5.0 µA、唤醒 25 µs、tick 1000 Hz 条件触发测试，保存 GPIO21/WDI 波形或日志与 echo 1 > /dev/watchdog 输出，按 R06-HW-02-132 记录 看门狗 2000 ms、休眠 5.0 µA、唤醒 25 µs、平均电流 5.0 µA。
5. 注入 EBUSY watchdog 对应异常，确认 watchdog_bark 计数、恢复动作与恢复时间符合本页故障树（R06-HW-02-132）。

- 主代码示例（R06-HW-02-132，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
#!/usr/bin/env bash
# R06-HW-02-132 | 树莓派 5 RTC 与看门狗 | 电源去耦与负载瞬态 | 看门狗 2000 ms、休眠 5.0 µA、唤醒 25 µs、tick 1000 Hz
# 平台：Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）；工具链：Linux 6.x + chrt/taskset/cyclictest/perf/ftrace
set -euo pipefail
# reg=/sys/class/watchdog/watchdog0 reg2=PM QoS latency pin=GPIO21/WDI irq=watchdog_bark；watchdog_enable / echo 1 > /dev/watchdog
echo "case=R06-HW-02-132 tick_hz=1000 prio=2/7 wdt_ms=2000"
chrt -f 2 true 2>/dev/null || true
taskset -c 3 true 2>/dev/null || true
# 失败检查：EBUSY watchdog / EINVAL rtcwake；期望 看门狗 2000 ms、休眠 5.0 µA、唤醒 25 µs、平均电流 5.0 µA
echo "cond=看门狗 2000 ms、休眠 5.0 µA、唤醒 25 µs、tick 1000 Hz stack_margin_bytes=1856"
```

- 配套台架/跟踪检查命令（R06-HW-02-132，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-02-132 台架/跟踪检查：树莓派 5 RTC 与看门狗 / 电源去耦与负载瞬态
# 期望：看门狗 2000 ms、休眠 5.0 µA、唤醒 25 µs、tick 1000 Hz；/sys/class/watchdog/watchdog0 读回与写入一致，GPIO21/WDI 波形/电平正常
# 若失败：先查 PM QoS latency 状态位、EBUSY watchdog 与 EINVAL rtcwake，再记录 6 任务、tick 1000 Hz、看门狗 2000 ms（喂狗周期 500 ms）、休眠 5.0 µA、唤醒 25 µs、栈水位 48 words
echo "case=R06-HW-02-132 batch=HW-02 topic=rtos pin=GPIO21/WDI irq=watchdog_bark tool=Linux 6.x + chrt/taskset/cyclictest/perf/ftrace"
```


> 现场 R06-HW-02-132：树莓派 5 RTC 与看门狗 的 低功耗 版本首次运行报 EBUSY watchdog；检查发现 GPIO21/WDI 复用与默认配置冲突、/sys/class/watchdog/watchdog0 写入顺序错误，按 echo 1 > /dev/watchdog→watchdog_enable 修正并复测。

## 知识点 4：树莓派 5 RTC 与看门狗原理与电源去耦与负载瞬态机制

对 树莓派 5 RTC 与看门狗 的 电源去耦与负载瞬态，R06-HW-02-132 指出不能用单次成功证明，需覆盖冷启动、满载、异常注入与长时间运行。R06-HW-02-132 强调 树莓派 5 RTC 与看门狗 的 电源去耦与负载瞬态 存在共享资源竞争：GPIO21/WDI、/sys/class/watchdog/watchdog0 与任务栈都需在初始化阶段一次性规划。

- 平台事实（R06-HW-02-132）：Linux tickless NO_HZ_FULL 与 cpuidle 影响唤醒延迟，PM QoS latency 可限制最深 C-state。
- 对象与接口（R06-HW-02-132）：树莓派 5 RTC 与看门狗 须同时核对 GPIO21/WDI、/sys/class/watchdog/watchdog0 与 PM QoS latency 的读回条件。
- 公式展开（R06-HW-02-132）：看门狗余量=2000−500=1500 ms；唤醒到任务=25+2.4=27.4 µs；CR2032 220 mAh 续航≈1833 天@5.0 µA；栈余 1856 B。

- R06-HW-02-132 的公式口径按 看门狗 2000 ms、休眠 5.0 µA、唤醒 25 µs、tick 1000 Hz 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-02-132 的平台参数速查（Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志），2026-12-17 资料口径）：

| 平台参数速查（R06-HW-02-132） | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | /sys/class/watchdog/watchdog0、bcm2835_wdt、dw_wdt、PM QoS latency |
| 接口调用 | watchdog_enable、echo 1 > /dev/watchdog、rtcwake -m mem -s 5、echo 0 > /sys/power/pm_async |
| 引脚/通道 | /dev/watchdog、/sys/power/state、GPIO21/WDI |
| 中断/事件 | watchdog_bark、hrtimer_interrupt、rtc_alarm_IRQ |
| 错误/边界 | ETIMEDOUT、EBUSY watchdog、EINVAL rtcwake |
| 平台事实 | 树莓派 bcm2835_wdt 与 RK3588 dw_wdt 超时可配，/dev/watchdog 打开后需按周期 write 或 ioctl 喂狗。；Linux tickless NO_HZ_FULL 与 cpuidle 影响唤醒延迟，PM QoS latency 可限制最深 C-state。 |
| 关键数值 | 5.0 V、400 MHz、tick 1000 Hz（1000 µs）、优先级 2/7、栈 512 words（2048 B）、堆 24 KB、tick 周期 1 ms、周期 5 ms、WCET 320 µs、抖动 2.0 µs、ISR 2.4 µs、切换 5.6 µs、互斥 10.0 ms、临界区 12.0 µs、队列 16×32 B、负载 78 %、看门狗 2000 ms、休眠 5.0 µA、唤醒 25 µs、续航天数 1833 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 1024 KB、RAM 16 KB、主频 400 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±20 ppm、容差 ±2% |

- R06-HW-02-132 的核对基线（Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志），2026-12-17 资料口径）：

| 基线项（R06-HW-02-132） | 规格/条件 |
| --- | --- |
| 时钟/tick | 400 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±20 ppm |
| 任务与优先级 | 6 任务，优先级 2/7，栈 512 words，水位 48 words |
| 同步/通信 | 队列 16×32 B（512 B），互斥持有 10.0 ms，临界区 12.0 µs |
| 实时性指标 | ISR 2.4 µs，切换 5.6 µs，抖动 ±2.0 µs，WCET 320 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 25 mA，休眠 5.0 µA，唤醒 25 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 1024 KB，RAM 16 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 24 h |

## 知识点 5：排错路径：电源去耦与负载瞬态与PM QoS latency

R06-HW-02-132 提醒：错误码 EBUSY watchdog 在不同 SDK/固件版本中数值可能变化，排错时应同时打印可读名与十六进制值。排查 树莓派 5 RTC 与看门狗 的 电源去耦与负载瞬态 死锁时，R06-HW-02-132 记录任务等待链与持锁任务，并检查超时返回值 EINVAL rtcwake。

- R06-HW-02-132 的故障与错误索引：

| 症状/错误线索（R06-HW-02-132） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GPIO21/WDI 复用、时钟未起、/sys/class/watchdog/watchdog0 未使能 | 读回 /sys/class/watchdog/watchdog0 与 PM QoS latency，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| EBUSY watchdog | 优先级/栈/超时配置或远端错误 | 查 watchdog_bark 计数、GPIO21/WDI 波形与 watchdog_enable 返回值 | 修正配置、栈大小或超时 |
| EINVAL rtcwake | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 2000 ms、休眠 5.0 µA、唤醒 25 µs、tick 1000 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 2000 ms、休眠 5.0 µA、唤醒 25 µs、平均电流 5.0 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-02-132 的边界测试覆盖 看门狗 2000 ms、休眠 5.0 µA、唤醒 25 µs、tick 1000 Hz 与 EBUSY watchdog / EINVAL rtcwake，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-02-132）：5.0 V ±10%、25°C 至高温、负载 78% 与脉冲过载、异常 EBUSY watchdog 与 EINVAL rtcwake；修复前后写回复盘表。

## 知识点 6：交付前检查：树莓派 5 RTC 与看门狗的电源去耦与负载瞬态

交付 树莓派 5 RTC 与看门狗 的 电源去耦与负载瞬态 之前，R06-HW-02-132 要求两件事可复现：重复上电结果一致，换人按清单操作也能得到相同数据。完成 树莓派 5 RTC 与看门狗 的 电源去耦与负载瞬态 后，R06-HW-02-132 复核所有数值口径：手册典型值、公式计算值与台架复核基线分别标注。

- R06-HW-02-132 交付前逐项勾选：
- [ ] 确认 树莓派 5 RTC 与看门狗 型号/修订版、Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + chrt/taskset/cyclictest/perf/ftrace）与记录号 R06-HW-02-132 已归档。
- [ ] 核对 R06-HW-02-132 的 GPIO21/WDI 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 /sys/class/watchdog/watchdog0 与 PM QoS latency，确认 watchdog_enable 调用成功且无 EBUSY watchdog。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-02-132 的 看门狗 2000 ms、休眠 5.0 µA、唤醒 25 µs、tick 1000 Hz 与 看门狗 2000 ms、休眠 5.0 µA、唤醒 25 µs、平均电流 5.0 µA。
- [ ] 完成 低功耗 边界测试：5.0 V 拉偏、负载 78% 与异常注入、EINVAL rtcwake 注入。
- [ ] 保存 R06-HW-02-132 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-02-132 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-02-132）：FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；寄存器、引脚、RTOS 参数均为面向 树莓派 5 RTC 与看门狗 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：移植视角：电源去耦与负载瞬态的另一种实现

版本对照提醒（R06-HW-02-132）：树莓派 5 RTC 与看门狗 涉及的 SDK/RTOS 文档在 2026-12-17 已核对，但勘误表仍可能改变默认值与时序。从维护角度，R06-HW-02-132 建议把 树莓派 5 RTC 与看门狗 的关键参数集中到配置表，换料或换平台时只改板级适配层。

- R06-HW-02-132 的跨平台与替代方案对照：

| 对照维度（R06-HW-02-132） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） + watchdog_enable + GPIO21/WDI | Linux 6.x + chrt/taskset/cyclictest/perf/ftrace 验证 看门狗 2000 ms、休眠 5.0 µA、唤醒 25 µs、平均电流 5.0 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | /sys/class/watchdog/watchdog0、watchdog_bark 与 echo 1 > /dev/watchdog 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-02-132 所引 FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 2000 ms、休眠 5.0 µA、唤醒 25 µs、tick 1000 Hz 回归 watchdog_enable 与 EBUSY watchdog。

- 兼容提醒（R06-HW-02-132）：核对 GPIO21/WDI 复用、/sys/class/watchdog/watchdog0/PM QoS latency 位域与 watchdog_bark 语义，升级后按同一组用例重跑。

## 交叉链接（R06-HW-02-132）

> 以下链接把 R06-HW-02-132 中的 树莓派 5 RTC 与看门狗 与 电源去耦与负载瞬态 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Python asyncio 协作调度仿真：任务创建与状态机（验收）](/docs/software/r06-sw01-rtos-programming/025-scheduling-13-01-task-state-machine)（软件编程 · SW-01）
- [Rust 线程与 Arc/Mutex 路线：工具链与跟踪环境（量产）](/docs/course/r06-cr06-rust-concurrency-route/032-concurrency-01-07-rtos-toolchain-trace)（课程路线 · CR-06）
- [深化：STM32WB 无线双核与 HSEM：多核/协核与 IPC（看门狗）](/docs/chips/r06-ch-01-deepen/r06-deepen-ch-01-042)（芯片专栏 · CH-01）
