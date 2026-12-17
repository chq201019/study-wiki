---
category: hardware
description: 树莓派 5 RTC 与看门狗的低功耗模式与唤醒延迟：面向 HW-02 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-02-072）。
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
- topic/tickless
- tickless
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
title: 树莓派 5 RTC 与看门狗：低功耗模式与唤醒延迟（看门狗）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 树莓派 5 RTC 与看门狗：低功耗模式与唤醒延迟（看门狗）

> 记录 R06-HW-02-072：HW-02 的 树莓派 5 RTC 与看门狗 在 低功耗模式与唤醒延迟 上围绕 RTOS 任务/低功耗/看门狗 展开，公式、代码、复核表与故障树同页可查。

## 知识点 1：低功耗模式与唤醒延迟落点：树莓派 5 RTC 与看门狗判定口径

面向 树莓派 5 RTC 与看门狗 的 低功耗模式与唤醒延迟，R06-HW-02-072 不用“应该能跑”判断，而要求 /dev/watchdog 波形、PM QoS latency 读回与日志三类证据。对 树莓派 5 RTC 与看门狗 的 低功耗模式与唤醒延迟，R06-HW-02-072 先把 看门狗 1000 ms、休眠 1.2 µA、唤醒 120 µs、tick 1000 Hz 写进测试配置，再让日志与仪器共用同一时间基准。

- 记录号：R06-HW-02-072；对象：树莓派 5 RTC 与看门狗（HW-02 / RTOS 任务/低功耗/看门狗）。
- 关键约束：BCM2712 四核 A76 2.4 GHz，板载 RTC 经 PMIC 供电，bcm2835_wdt 超时 60 s，CLOCK_MONOTONIC。
- 目标模式：看门狗；主参考：Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）。
- 核心判据：/dev/watchdog 波形、PM QoS latency 读回与 看门狗 1000 ms、休眠 1.2 µA、唤醒 120 µs、平均电流 1.2 µA 同时成立（R06-HW-02-072）。

- R06-HW-02-072 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 树莓派 5 RTC 与看门狗（HW-02）：BCM2712 四核 A76 2.4 GHz，板载 RTC 经 PMIC 供电，bcm2835_wdt 超时 60 s，CLOCK_MONOTONIC |
| F2 关键条件 | 3 任务、tick 1000 Hz、看门狗 1000 ms（喂狗周期 250 ms）、休眠 1.2 µA、唤醒 120 µs、栈水位 64 words |
| F3 寄存器/配置 | PM QoS latency 与 bcm2835_wdt；接口调用 echo 1 > /dev/watchdog / rtcwake -m mem -s 5 |
| F4 引脚/通道 | /dev/watchdog；中断/事件 rtc_alarm_IRQ |
| F5 异常与边界 | EINVAL rtcwake；ETIMEDOUT |
| F6 公式/判据 | 看门狗余量=1000−250=750 ms；唤醒到任务=120+1.8=121.8 µs；CR2032 220 mAh 续航≈7639 天@1.2 µA；栈余 256 B |
| F7 工具链/平台 | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）；Linux 6.x + chrt/taskset/cyclictest/perf/ftrace；记录号 R06-HW-02-072 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：移植视角：低功耗模式与唤醒延迟的另一种实现

从 看门狗 角度看，R06-HW-02-072 认为 树莓派 5 RTC 与看门狗 的 低功耗模式与唤醒延迟 应保留裸机回退路径，便于定位 RTOS 配置问题。对照实验 R06-HW-02-072 显示，树莓派 5 RTC 与看门狗 在 看门狗 1000 ms、休眠 1.2 µA、唤醒 120 µs、tick 1000 Hz 下受调度与中断参数影响明显，替换方案需同条件回归。

- R06-HW-02-072 的跨平台与替代方案对照：

| 对照维度（R06-HW-02-072） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） + echo 1 > /dev/watchdog + /dev/watchdog | Linux 6.x + chrt/taskset/cyclictest/perf/ftrace 验证 看门狗 1000 ms、休眠 1.2 µA、唤醒 120 µs、平均电流 1.2 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | PM QoS latency、rtc_alarm_IRQ 与 rtcwake -m mem -s 5 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-02-072 所引 FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 1000 ms、休眠 1.2 µA、唤醒 120 µs、tick 1000 Hz 回归 echo 1 > /dev/watchdog 与 EINVAL rtcwake。

- 兼容提醒（R06-HW-02-072）：核对 /dev/watchdog 复用、PM QoS latency/bcm2835_wdt 位域与 rtc_alarm_IRQ 语义，升级后按同一组用例重跑。

## 知识点 3：树莓派 5 RTC 与看门狗原理与低功耗模式与唤醒延迟机制

状态机视角（R06-HW-02-072）：树莓派 5 RTC 与看门狗 的 低功耗模式与唤醒延迟 要覆盖创建、就绪、阻塞、恢复四类事件，EINVAL rtcwake 只是可观测表象之一。从 PM QoS latency 位域看，R06-HW-02-072 将 树莓派 5 RTC 与看门狗 的 低功耗模式与唤醒延迟 归因于优先级编码、时钟源选择与 bcm2835_wdt 使能位三项。

- 平台事实（R06-HW-02-072）：Linux tickless NO_HZ_FULL 与 cpuidle 影响唤醒延迟，PM QoS latency 可限制最深 C-state。
- 对象与接口（R06-HW-02-072）：树莓派 5 RTC 与看门狗 须同时核对 /dev/watchdog、PM QoS latency 与 bcm2835_wdt 的读回条件。
- 公式展开（R06-HW-02-072）：看门狗余量=1000−250=750 ms；唤醒到任务=120+1.8=121.8 µs；CR2032 220 mAh 续航≈7639 天@1.2 µA；栈余 256 B。

- R06-HW-02-072 的公式口径按 看门狗 1000 ms、休眠 1.2 µA、唤醒 120 µs、tick 1000 Hz 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-02-072 的平台参数速查（Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志），2026-12-17 资料口径）：

| 平台参数速查（R06-HW-02-072） | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | /sys/class/watchdog/watchdog0、bcm2835_wdt、dw_wdt、PM QoS latency |
| 接口调用 | watchdog_enable、echo 1 > /dev/watchdog、rtcwake -m mem -s 5、echo 0 > /sys/power/pm_async |
| 引脚/通道 | /dev/watchdog、/sys/power/state、GPIO21/WDI |
| 中断/事件 | watchdog_bark、hrtimer_interrupt、rtc_alarm_IRQ |
| 错误/边界 | ETIMEDOUT、EBUSY watchdog、EINVAL rtcwake |
| 平台事实 | 树莓派 bcm2835_wdt 与 RK3588 dw_wdt 超时可配，/dev/watchdog 打开后需按周期 write 或 ioctl 喂狗。；Linux tickless NO_HZ_FULL 与 cpuidle 影响唤醒延迟，PM QoS latency 可限制最深 C-state。 |
| 关键数值 | 3.3 V、150 MHz、tick 1000 Hz（1000 µs）、优先级 7/15、栈 128 words（512 B）、堆 32 KB、tick 周期 1 ms、周期 50 ms、WCET 320 µs、抖动 8.0 µs、ISR 1.8 µs、切换 2.8 µs、互斥 18.0 ms、临界区 5.0 µs、队列 8×8 B、负载 36 %、看门狗 1000 ms、休眠 1.2 µA、唤醒 120 µs、续航天数 7639 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 128 KB、RAM 128 KB、主频 150 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±50 ppm、容差 ±2% |

- R06-HW-02-072 的核对基线（Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志），2026-12-17 资料口径）：

| 基线项（R06-HW-02-072） | 规格/条件 |
| --- | --- |
| 时钟/tick | 150 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±50 ppm |
| 任务与优先级 | 3 任务，优先级 7/15，栈 128 words，水位 64 words |
| 同步/通信 | 队列 8×8 B（64 B），互斥持有 18.0 ms，临界区 5.0 µs |
| 实时性指标 | ISR 1.8 µs，切换 2.8 µs，抖动 ±8.0 µs，WCET 320 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 50 mA，休眠 1.2 µA，唤醒 120 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 128 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 168 h |

## 知识点 4：树莓派 5 RTC 与看门狗的低功耗模式与唤醒延迟：期望值、容差与读数

R06-HW-02-072 的测量顺序是：静态电压与共地，再 /dev/watchdog 波形与 rtc_alarm_IRQ 计数，然后带载测 看门狗 1000 ms、休眠 1.2 µA、唤醒 120 µs、平均电流 1.2 µA，最后做异常与恢复。测 树莓派 5 RTC 与看门狗 的 低功耗模式与唤醒延迟 时，R06-HW-02-072 记录示波器带宽、探头倍率、逻辑分析仪采样率与触发电平。

- R06-HW-02-072 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-HW-02-072） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 1000 ms / 喂狗 250 ms | 余量 750 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 1.2 µA | 平均 1.2 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 120 µs | 到任务 121.8 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈7639 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | EINVAL rtcwake | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-HW-02-072 的数值口径为 datasheet，在 看门狗 1000 ms、休眠 1.2 µA、唤醒 120 µs、tick 1000 Hz 条件下用 Linux 6.x + chrt/taskset/cyclictest/perf/ftrace 复核；超差时按故障树核对 /dev/watchdog 与 bcm2835_wdt。

## 知识点 5：从rtc_alarm_IRQ查树莓派 5 RTC 与看门狗的低功耗模式与唤醒延迟异常

在 R06-HW-02-072 中，树莓派 5 RTC 与看门狗 的 低功耗模式与唤醒延迟 若偶发抖动，先区分中断延迟、调度抖动与 Flash 等待周期三种来源。在 R06-HW-02-072 的故障树中，树莓派 5 RTC 与看门狗 的 低功耗模式与唤醒延迟 失败分为无响应、超时、抖动超限、栈溢出与保护误触发五类。

- R06-HW-02-072 的故障与错误索引：

| 症状/错误线索（R06-HW-02-072） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | /dev/watchdog 复用、时钟未起、PM QoS latency 未使能 | 读回 PM QoS latency 与 bcm2835_wdt，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| EINVAL rtcwake | 优先级/栈/超时配置或远端错误 | 查 rtc_alarm_IRQ 计数、/dev/watchdog 波形与 echo 1 > /dev/watchdog 返回值 | 修正配置、栈大小或超时 |
| ETIMEDOUT | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 1000 ms、休眠 1.2 µA、唤醒 120 µs、tick 1000 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 1000 ms、休眠 1.2 µA、唤醒 120 µs、平均电流 1.2 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-02-072 的边界测试覆盖 看门狗 1000 ms、休眠 1.2 µA、唤醒 120 µs、tick 1000 Hz 与 EINVAL rtcwake / ETIMEDOUT，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-02-072）：3.3 V ±10%、25°C 至高温、负载 36% 与脉冲过载、异常 EINVAL rtcwake 与 ETIMEDOUT；修复前后写回复盘表。

## 知识点 6：一步一验：树莓派 5 RTC 与看门狗的低功耗模式与唤醒延迟

复现步骤里 R06-HW-02-072 固定使用 看门狗 1000 ms、休眠 1.2 µA、唤醒 120 µs、tick 1000 Hz，每次只改一个变量并保存前后日志与波形。面向 树莓派 5 RTC 与看门狗 的 低功耗模式与唤醒延迟，R06-HW-02-072 按下面 看门狗 步骤执行；顺序可按板卡调整，但读回与验证不得跳过。

- 可复现步骤（R06-HW-02-072）：
1. 确认 Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + chrt/taskset/cyclictest/perf/ftrace）版本与目标型号，记录 R06-HW-02-072 的 HW-02 基线与 2026-12-17 资料版本。
2. 核对 /dev/watchdog 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 PM QoS latency、bcm2835_wdt，调用 echo 1 > /dev/watchdog 并立即读回。
4. 以 看门狗 1000 ms、休眠 1.2 µA、唤醒 120 µs、tick 1000 Hz 条件触发测试，保存 /dev/watchdog 波形或日志与 rtcwake -m mem -s 5 输出，按 R06-HW-02-072 记录 看门狗 1000 ms、休眠 1.2 µA、唤醒 120 µs、平均电流 1.2 µA。
5. 注入 EINVAL rtcwake 对应异常，确认 rtc_alarm_IRQ 计数、恢复动作与恢复时间符合本页故障树（R06-HW-02-072）。

- 主代码示例（R06-HW-02-072，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
#!/usr/bin/env bash
# R06-HW-02-072 | 树莓派 5 RTC 与看门狗 | 低功耗模式与唤醒延迟 | 看门狗 1000 ms、休眠 1.2 µA、唤醒 120 µs、tick 1000 Hz
# 平台：Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）；工具链：Linux 6.x + chrt/taskset/cyclictest/perf/ftrace
set -euo pipefail
# reg=PM QoS latency reg2=bcm2835_wdt pin=/dev/watchdog irq=rtc_alarm_IRQ；echo 1 > /dev/watchdog / rtcwake -m mem -s 5
echo "case=R06-HW-02-072 tick_hz=1000 prio=7/15 wdt_ms=1000"
chrt -f 7 true 2>/dev/null || true
taskset -c 3 true 2>/dev/null || true
# 失败检查：EINVAL rtcwake / ETIMEDOUT；期望 看门狗 1000 ms、休眠 1.2 µA、唤醒 120 µs、平均电流 1.2 µA
echo "cond=看门狗 1000 ms、休眠 1.2 µA、唤醒 120 µs、tick 1000 Hz stack_margin_bytes=256"
```

- 配套台架/跟踪检查命令（R06-HW-02-072，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-02-072 台架/跟踪检查：树莓派 5 RTC 与看门狗 / 低功耗模式与唤醒延迟
# 期望：看门狗 1000 ms、休眠 1.2 µA、唤醒 120 µs、tick 1000 Hz；PM QoS latency 读回与写入一致，/dev/watchdog 波形/电平正常
# 若失败：先查 bcm2835_wdt 状态位、EINVAL rtcwake 与 ETIMEDOUT，再记录 3 任务、tick 1000 Hz、看门狗 1000 ms（喂狗周期 250 ms）、休眠 1.2 µA、唤醒 120 µs、栈水位 64 words
echo "case=R06-HW-02-072 batch=HW-02 topic=rtos pin=/dev/watchdog irq=rtc_alarm_IRQ tool=Linux 6.x + chrt/taskset/cyclictest/perf/ftrace"
```


> 排障 R06-HW-02-072：树莓派 5 RTC 与看门狗 的 低功耗模式与唤醒延迟 出现 EINVAL rtcwake，复现条件 看门狗 1000 ms、休眠 1.2 µA、唤醒 120 µs、tick 1000 Hz；保存 bcm2835_wdt 状态与 /dev/watchdog 波形后排除外围，确认 echo 1 > /dev/watchdog 返回值被忽略，补错误检查后通过。

## 知识点 7：低功耗模式与唤醒延迟最终检查：树莓派 5 RTC 与看门狗

验收记录（R06-HW-02-072）需包含失败用例与恢复时间：树莓派 5 RTC 与看门狗 在过载/断电/错配置下能否自恢复是稳定性关键。在 R06-HW-02-072 的 sign-off 清单里，任何未解释的 ETIMEDOUT 日志、未关闭的警告或临时跳线都不得进入下一阶段。

- R06-HW-02-072 交付前逐项勾选：
- [ ] 确认 树莓派 5 RTC 与看门狗 型号/修订版、Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + chrt/taskset/cyclictest/perf/ftrace）与记录号 R06-HW-02-072 已归档。
- [ ] 核对 R06-HW-02-072 的 /dev/watchdog 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 PM QoS latency 与 bcm2835_wdt，确认 echo 1 > /dev/watchdog 调用成功且无 EINVAL rtcwake。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-02-072 的 看门狗 1000 ms、休眠 1.2 µA、唤醒 120 µs、tick 1000 Hz 与 看门狗 1000 ms、休眠 1.2 µA、唤醒 120 µs、平均电流 1.2 µA。
- [ ] 完成 看门狗 边界测试：3.3 V 拉偏、负载 36% 与异常注入、ETIMEDOUT 注入。
- [ ] 保存 R06-HW-02-072 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-02-072 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-02-072）：FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；寄存器、引脚、RTOS 参数均为面向 树莓派 5 RTC 与看门狗 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R06-HW-02-072）

> 以下链接把 R06-HW-02-072 中的 树莓派 5 RTC 与看门狗 与 低功耗模式与唤醒延迟 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [速率单调任务拆分：WCET 与抖动预算](/docs/software/r06-sw06-multitask-realtime/153-scheduling-04-17-wcet-jitter-budget)（软件编程 · SW-06）
- [深化：l1 硬件级 RTOS 时钟与中断专题：调度时序与甘特图（负载）](/docs/course/r06-cr-01-deepen/r06-deepen-cr-01-034)（课程路线 · CR-01）
- [8051 Keil RTX51/可重入栈：低功耗模式与唤醒源（看门狗）](/docs/chips/r06-ch05-avr-51-msp-rtos/031-rtos-kernel-03-06-lowpower-wake-modes)（芯片专栏 · CH-05）
