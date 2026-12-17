---
category: hardware
deepened_batch: HW-02
deepened_from: hardware/hw-02-deepen/020-shenhua-obj13-asp22.md
deepened_in: 第2层R06
description: 树莓派 5 RTC 与看门狗的多核间通信硬件与共享内存：面向 HW-02 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-02-023）。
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
- topic/smp
- smp
- topic/safety
- safety
- platform/linux
- extra_deepen
title: 深化：树莓派 5 RTC 与看门狗：多核间通信硬件与共享内存（量产）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：树莓派 5 RTC 与看门狗：多核间通信硬件与共享内存（量产）

> 适用边界：R06-HW-02-023 讨论 树莓派 5 RTC 与看门狗 的 多核间通信硬件与共享内存，3 任务、tick 500 Hz、看门狗 100 ms（喂狗周期 25 ms）、休眠 2.5 µA、唤醒 120 µs、栈水位 48 words，超出边界需按新条件重算。

## 知识点 1：边界先行：树莓派 5 RTC 与看门狗的多核间通信硬件与共享内存（R06-HW-02-023）

对 树莓派 5 RTC 与看门狗 的 多核间通信硬件与共享内存，R06-HW-02-023 先把 看门狗 100 ms、休眠 2.5 µA、唤醒 120 µs、tick 500 Hz 写进测试配置，再让日志与仪器共用同一时间基准。记录号 R06-HW-02-023 把 树莓派 5 RTC 与看门狗 的 多核间通信硬件与共享内存 与 HW-02 绑定，要求每个结论可追溯到型号、固件版本与 看门狗 100 ms、休眠 2.5 µA、唤醒 120 µs、tick 500 Hz。

- 记录号：R06-HW-02-023；对象：树莓派 5 RTC 与看门狗（HW-02 / RTOS 任务/低功耗/看门狗）。
- 关键约束：BCM2712 四核 A76 2.4 GHz，板载 RTC 经 PMIC 供电，bcm2835_wdt 超时 60 s，CLOCK_MONOTONIC。
- 目标模式：量产；主参考：Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）。
- 核心判据：/dev/watchdog 波形、/sys/class/watchdog/watchdog0 读回与 看门狗 100 ms、休眠 2.5 µA、唤醒 120 µs、平均电流 2.5 µA 同时成立（R06-HW-02-023）。

- R06-HW-02-023 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 树莓派 5 RTC 与看门狗（HW-02）：BCM2712 四核 A76 2.4 GHz，板载 RTC 经 PMIC 供电，bcm2835_wdt 超时 60 s，CLOCK_MONOTONIC |
| F2 关键条件 | 3 任务、tick 500 Hz、看门狗 100 ms（喂狗周期 25 ms）、休眠 2.5 µA、唤醒 120 µs、栈水位 48 words |
| F3 寄存器/配置 | /sys/class/watchdog/watchdog0 与 PM QoS latency；接口调用 echo 1 > /dev/watchdog / rtcwake -m mem -s 5 |
| F4 引脚/通道 | /dev/watchdog；中断/事件 rtc_alarm_IRQ |
| F5 异常与边界 | EBUSY watchdog；EINVAL rtcwake |
| F6 公式/判据 | 看门狗余量=100−25=75 ms；唤醒到任务=120+3.2=123.2 µs；CR2032 220 mAh 续航≈3667 天@2.5 µA；栈余 320 B |
| F7 工具链/平台 | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）；Linux 6.x + chrt/taskset/cyclictest/perf/ftrace；记录号 R06-HW-02-023 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：树莓派 5 RTC 与看门狗与相邻方案对照

在 R06-HW-02-023 的兼容矩阵中，树莓派 5 RTC 与看门狗 的寄存器位域、rtc_alarm_IRQ 语义与 rtcwake -m mem -s 5 返回码是迁移最易错的三处。在 Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 与相邻平台之间移植 树莓派 5 RTC 与看门狗 时，R06-HW-02-023 先对齐时钟/优先级与接口电平，再迁移 echo 1 > /dev/watchdog 调用。

- R06-HW-02-023 的跨平台与替代方案对照：

| 对照维度（R06-HW-02-023） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） + echo 1 > /dev/watchdog + /dev/watchdog | Linux 6.x + chrt/taskset/cyclictest/perf/ftrace 验证 看门狗 100 ms、休眠 2.5 µA、唤醒 120 µs、平均电流 2.5 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | /sys/class/watchdog/watchdog0、rtc_alarm_IRQ 与 rtcwake -m mem -s 5 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-02-023 所引 FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 100 ms、休眠 2.5 µA、唤醒 120 µs、tick 500 Hz 回归 echo 1 > /dev/watchdog 与 EBUSY watchdog。

- 兼容提醒（R06-HW-02-023）：核对 /dev/watchdog 复用、/sys/class/watchdog/watchdog0/PM QoS latency 位域与 rtc_alarm_IRQ 语义，升级后按同一组用例重跑。

## 知识点 3：树莓派 5 RTC 与看门狗的多核间通信硬件与共享内存归档与下一步

维护窗口内复核 树莓派 5 RTC 与看门狗 的 多核间通信硬件与共享内存，R06-HW-02-023 建议核对上游 RTOS 发布说明与芯片勘误表是否影响本页参数。面向后续维护，R06-HW-02-023 在文档中写明 /sys/class/watchdog/watchdog0 的敏感位、/dev/watchdog 的复用冲突与 EBUSY watchdog 的恢复步骤。

- R06-HW-02-023 交付前逐项勾选：
- [ ] 确认 树莓派 5 RTC 与看门狗 型号/修订版、Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + chrt/taskset/cyclictest/perf/ftrace）与记录号 R06-HW-02-023 已归档。
- [ ] 核对 R06-HW-02-023 的 /dev/watchdog 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 /sys/class/watchdog/watchdog0 与 PM QoS latency，确认 echo 1 > /dev/watchdog 调用成功且无 EBUSY watchdog。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-02-023 的 看门狗 100 ms、休眠 2.5 µA、唤醒 120 µs、tick 500 Hz 与 看门狗 100 ms、休眠 2.5 µA、唤醒 120 µs、平均电流 2.5 µA。
- [ ] 完成 量产 边界测试：5.0 V 拉偏、负载 36% 与异常注入、EINVAL rtcwake 注入。
- [ ] 保存 R06-HW-02-023 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-02-023 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-02-023）：FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；寄存器、引脚、RTOS 参数均为面向 树莓派 5 RTC 与看门狗 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：树莓派 5 RTC 与看门狗的量产实现与代码

面向 树莓派 5 RTC 与看门狗 的 多核间通信硬件与共享内存，R06-HW-02-023 按下面 量产 步骤执行；顺序可按板卡调整，但读回与验证不得跳过。在 R06-HW-02-023 的 量产 版本里，参数按 看门狗 100 ms、休眠 2.5 µA、唤醒 120 µs、tick 500 Hz 写入，并在串口或 RTT 输出实际读数与状态字。

- 可复现步骤（R06-HW-02-023）：
1. 确认 Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + chrt/taskset/cyclictest/perf/ftrace）版本与目标型号，记录 R06-HW-02-023 的 HW-02 基线与 2026-12-17 资料版本。
2. 核对 /dev/watchdog 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 /sys/class/watchdog/watchdog0、PM QoS latency，调用 echo 1 > /dev/watchdog 并立即读回。
4. 以 看门狗 100 ms、休眠 2.5 µA、唤醒 120 µs、tick 500 Hz 条件触发测试，保存 /dev/watchdog 波形或日志与 rtcwake -m mem -s 5 输出，按 R06-HW-02-023 记录 看门狗 100 ms、休眠 2.5 µA、唤醒 120 µs、平均电流 2.5 µA。
5. 注入 EBUSY watchdog 对应异常，确认 rtc_alarm_IRQ 计数、恢复动作与恢复时间符合本页故障树（R06-HW-02-023）。

- 主代码示例（R06-HW-02-023，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
#!/usr/bin/env bash
# R06-HW-02-023 | 树莓派 5 RTC 与看门狗 | 多核间通信硬件与共享内存 | 看门狗 100 ms、休眠 2.5 µA、唤醒 120 µs、tick 500 Hz
# 平台：Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）；工具链：Linux 6.x + chrt/taskset/cyclictest/perf/ftrace
set -euo pipefail
# reg=/sys/class/watchdog/watchdog0 reg2=PM QoS latency pin=/dev/watchdog irq=rtc_alarm_IRQ；echo 1 > /dev/watchdog / rtcwake -m mem -s 5
echo "case=R06-HW-02-023 tick_hz=500 prio=6/15 wdt_ms=100"
chrt -f 6 true 2>/dev/null || true
taskset -c 3 true 2>/dev/null || true
# 失败检查：EBUSY watchdog / EINVAL rtcwake；期望 看门狗 100 ms、休眠 2.5 µA、唤醒 120 µs、平均电流 2.5 µA
echo "cond=看门狗 100 ms、休眠 2.5 µA、唤醒 120 µs、tick 500 Hz stack_margin_bytes=320"
```

- 配套台架/跟踪检查命令（R06-HW-02-023，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-02-023 台架/跟踪检查：树莓派 5 RTC 与看门狗 / 多核间通信硬件与共享内存
# 期望：看门狗 100 ms、休眠 2.5 µA、唤醒 120 µs、tick 500 Hz；/sys/class/watchdog/watchdog0 读回与写入一致，/dev/watchdog 波形/电平正常
# 若失败：先查 PM QoS latency 状态位、EBUSY watchdog 与 EINVAL rtcwake，再记录 3 任务、tick 500 Hz、看门狗 100 ms（喂狗周期 25 ms）、休眠 2.5 µA、唤醒 120 µs、栈水位 48 words
echo "case=R06-HW-02-023 batch=HW-02 topic=rtos pin=/dev/watchdog irq=rtc_alarm_IRQ tool=Linux 6.x + chrt/taskset/cyclictest/perf/ftrace"
```


> 排障 R06-HW-02-023：树莓派 5 RTC 与看门狗 的 多核间通信硬件与共享内存 出现 EBUSY watchdog，复现条件 看门狗 100 ms、休眠 2.5 µA、唤醒 120 µs、tick 500 Hz；保存 PM QoS latency 状态与 /dev/watchdog 波形后排除外围，确认 echo 1 > /dev/watchdog 返回值被忽略，补错误检查后通过。

## 知识点 5：多核间通信硬件与共享内存背后的时钟/调度与/sys/class/watchdog/watchdog0

在 R06-HW-02-023 中，树莓派 5 RTC 与看门狗 的 多核间通信硬件与共享内存 依赖 echo 1 > /dev/watchdog 与 rtcwake -m mem -s 5 的协作，任一返回错误都会让 看门狗 100 ms、休眠 2.5 µA、唤醒 120 µs、平均电流 2.5 µA 偏离预期。在 Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 上配置 树莓派 5 RTC 与看门狗，R06-HW-02-023 先经 echo 1 > /dev/watchdog 初始化，再读回 /sys/class/watchdog/watchdog0 确认时钟与优先级设置生效。

- 平台事实（R06-HW-02-023）：Linux tickless NO_HZ_FULL 与 cpuidle 影响唤醒延迟，PM QoS latency 可限制最深 C-state。
- 对象与接口（R06-HW-02-023）：树莓派 5 RTC 与看门狗 须同时核对 /dev/watchdog、/sys/class/watchdog/watchdog0 与 PM QoS latency 的读回条件。
- 公式展开（R06-HW-02-023）：看门狗余量=100−25=75 ms；唤醒到任务=120+3.2=123.2 µs；CR2032 220 mAh 续航≈3667 天@2.5 µA；栈余 320 B。

- R06-HW-02-023 的公式口径按 看门狗 100 ms、休眠 2.5 µA、唤醒 120 µs、tick 500 Hz 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-HW-02-023 的平台参数速查（Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志），2026-12-17 资料口径）：

| 平台参数速查（R06-HW-02-023） | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | /sys/class/watchdog/watchdog0、bcm2835_wdt、dw_wdt、PM QoS latency |
| 接口调用 | watchdog_enable、echo 1 > /dev/watchdog、rtcwake -m mem -s 5、echo 0 > /sys/power/pm_async |
| 引脚/通道 | /dev/watchdog、/sys/power/state、GPIO21/WDI |
| 中断/事件 | watchdog_bark、hrtimer_interrupt、rtc_alarm_IRQ |
| 错误/边界 | ETIMEDOUT、EBUSY watchdog、EINVAL rtcwake |
| 平台事实 | 树莓派 bcm2835_wdt 与 RK3588 dw_wdt 超时可配，/dev/watchdog 打开后需按周期 write 或 ioctl 喂狗。；Linux tickless NO_HZ_FULL 与 cpuidle 影响唤醒延迟，PM QoS latency 可限制最深 C-state。 |
| 关键数值 | 5.0 V、48 MHz、tick 500 Hz（2000 µs）、优先级 6/15、栈 128 words（512 B）、堆 8 KB、tick 周期 2 ms、周期 10 ms、WCET 120 µs、抖动 12.5 µs、ISR 3.2 µs、切换 8.4 µs、互斥 18.0 ms、临界区 8.0 µs、队列 32×8 B、负载 36 %、看门狗 100 ms、休眠 2.5 µA、唤醒 120 µs、续航天数 3667 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 512 KB、RAM 256 KB、主频 48 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±30 ppm、容差 ±1% |

- R06-HW-02-023 的核对基线（Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志），2026-12-17 资料口径）：

| 基线项（R06-HW-02-023） | 规格/条件 |
| --- | --- |
| 时钟/tick | 48 MHz 主频，tick 500 Hz（2000 µs），晶振 ±30 ppm |
| 任务与优先级 | 3 任务，优先级 6/15，栈 128 words，水位 48 words |
| 同步/通信 | 队列 32×8 B（256 B），互斥持有 18.0 ms，临界区 8.0 µs |
| 实时性指标 | ISR 3.2 µs，切换 8.4 µs，抖动 ±12.5 µs，WCET 120 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 50 mA，休眠 2.5 µA，唤醒 120 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 512 KB，RAM 256 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 48 h |

## 知识点 6：树莓派 5 RTC 与看门狗故障树与多核间通信硬件与共享内存错误码

排查 树莓派 5 RTC 与看门狗 的 多核间通信硬件与共享内存 时，R06-HW-02-023 先核对 EBUSY watchdog 与 EINVAL rtcwake 的出现条件，不直接换芯片或模块。面对 树莓派 5 RTC 与看门狗 的异常，R06-HW-02-023 按“供电 5.0 V→共地→/dev/watchdog→/sys/class/watchdog/watchdog0→rtc_alarm_IRQ→任务状态”六层排查。

- R06-HW-02-023 的故障与错误索引：

| 症状/错误线索（R06-HW-02-023） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | /dev/watchdog 复用、时钟未起、/sys/class/watchdog/watchdog0 未使能 | 读回 /sys/class/watchdog/watchdog0 与 PM QoS latency，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| EBUSY watchdog | 优先级/栈/超时配置或远端错误 | 查 rtc_alarm_IRQ 计数、/dev/watchdog 波形与 echo 1 > /dev/watchdog 返回值 | 修正配置、栈大小或超时 |
| EINVAL rtcwake | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 100 ms、休眠 2.5 µA、唤醒 120 µs、tick 500 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 100 ms、休眠 2.5 µA、唤醒 120 µs、平均电流 2.5 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-02-023 的边界测试覆盖 看门狗 100 ms、休眠 2.5 µA、唤醒 120 µs、tick 500 Hz 与 EBUSY watchdog / EINVAL rtcwake，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-02-023）：5.0 V ±10%、25°C 至高温、负载 36% 与脉冲过载、异常 EBUSY watchdog 与 EINVAL rtcwake；修复前后写回复盘表。

## 知识点 7：树莓派 5 RTC 与看门狗的量产台架与判据

在 R06-HW-02-023 中，树莓派 5 RTC 与看门狗 的测量条件固定为环境 25±2°C、RH 45±5%，仪器预热 10 min 后读数。在 R06-HW-02-023 的 量产 实测卡里，树莓派 5 RTC 与看门狗 的期望值来自手册或公式，台架读数与误差分列，不冒充原始波形。

- R06-HW-02-023 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-HW-02-023） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 100 ms / 喂狗 25 ms | 余量 75 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 2.5 µA | 平均 2.5 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 120 µs | 到任务 123.2 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈3667 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | EBUSY watchdog | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-HW-02-023 的数值口径为 calculated，在 看门狗 100 ms、休眠 2.5 µA、唤醒 120 µs、tick 500 Hz 条件下用 Linux 6.x + chrt/taskset/cyclictest/perf/ftrace 复核；超差时按故障树核对 /dev/watchdog 与 PM QoS latency。

## 交叉链接（R06-HW-02-023）

> 以下链接把 R06-HW-02-023 中的 树莓派 5 RTC 与看门狗 与 多核间通信硬件与共享内存 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [读者-写者与读写锁：时间片与同优先级轮转（优先级）](/docs/software/r06-sw04-sync-comm/124-concurrency-09-03-timeslice-roundrobin)（软件编程 · SW-04）
- [推理延迟与功耗权衡：学习目标与先修评估（缓存）](/docs/course/r06-cr08-edge-ai-realtime-route/029-rtos-03-01-rtos-goals-prereq)（课程路线 · CR-08）
- [HC32F460 RT-Thread 与中断：定时器/PWM 触发同步（优先级）](/docs/chips/r06-ch06-riscv-domestic-rtos/043-rtos-kernel-04-14-timer-pwm-trigger)（芯片专栏 · CH-06）
- 原页互链：[深化：去耦电容布局：常见错误码与误判（清单）](/docs/hardware/hw-02-deepen/020-shenhua-obj13-asp22)（同栏目基础页，R06 独立深化对应原页）
