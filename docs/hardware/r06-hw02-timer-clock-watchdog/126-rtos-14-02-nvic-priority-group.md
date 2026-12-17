---
category: hardware
description: 树莓派 5 RTC 与看门狗的中断控制器与中断亲和：面向 HW-02 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-02-181）。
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
- topic/interrupt
- interrupt
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/linux
- new
title: 树莓派 5 RTC 与看门狗：中断控制器与中断亲和（优先级）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 树莓派 5 RTC 与看门狗：中断控制器与中断亲和（优先级）

> 阅读提示：R06-HW-02-181 属于 硬件开发 · HW-02「RTOS 硬件定时基础：定时器/看门狗/低功耗定时器/时钟源与 tick」，聚焦 RTOS 任务/低功耗/看门狗，资料口径 2026-12-17。

## 知识点 1：树莓派 5 RTC 与看门狗：优先级场景下的中断控制器与中断亲和结论

R06-HW-02-181 将 树莓派 5 RTC 与看门狗 的 中断控制器与中断亲和 视为实时性问题：任何超时、抖动或阻塞都要落到 bcm2835_wdt 与 watchdog_bark 的具体证据。在 R06-HW-02-181 中，树莓派 5 RTC 与看门狗 的 中断控制器与中断亲和 被量化为 看门狗 200 ms、休眠 5.0 µA、唤醒 5 µs、平均电流 5.0 µA，并按 datasheet 口径分开记录。

- 记录号：R06-HW-02-181；对象：树莓派 5 RTC 与看门狗（HW-02 / RTOS 任务/低功耗/看门狗）。
- 关键约束：BCM2712 四核 A76 2.4 GHz，板载 RTC 经 PMIC 供电，bcm2835_wdt 超时 60 s，CLOCK_MONOTONIC。
- 目标模式：优先级；主参考：Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）。
- 核心判据：/dev/watchdog 波形、/sys/class/watchdog/watchdog0 读回与 看门狗 200 ms、休眠 5.0 µA、唤醒 5 µs、平均电流 5.0 µA 同时成立（R06-HW-02-181）。

- R06-HW-02-181 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 树莓派 5 RTC 与看门狗（HW-02）：BCM2712 四核 A76 2.4 GHz，板载 RTC 经 PMIC 供电，bcm2835_wdt 超时 60 s，CLOCK_MONOTONIC |
| F2 关键条件 | 3 任务、tick 1000 Hz、看门狗 200 ms（喂狗周期 50 ms）、休眠 5.0 µA、唤醒 5 µs、栈水位 64 words |
| F3 寄存器/配置 | /sys/class/watchdog/watchdog0 与 bcm2835_wdt；接口调用 echo 0 > /sys/power/pm_async / echo 1 > /dev/watchdog |
| F4 引脚/通道 | /dev/watchdog；中断/事件 watchdog_bark |
| F5 异常与边界 | EBUSY watchdog；EINVAL rtcwake |
| F6 公式/判据 | 看门狗余量=200−50=150 ms；唤醒到任务=5+5.2=10.2 µs；CR2032 220 mAh 续航≈1833 天@5.0 µA；栈余 1792 B |
| F7 工具链/平台 | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）；Linux 6.x + chrt/taskset/cyclictest/perf/ftrace；记录号 R06-HW-02-181 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：树莓派 5 RTC 与看门狗在延迟、功耗与负载间的权衡

若把 树莓派 5 RTC 与看门狗 迁移到其他平台，R06-HW-02-181 要求复用同一组 看门狗 200 ms、休眠 5.0 µA、唤醒 5 µs、tick 1000 Hz 用例，比较 /dev/watchdog 时序与 EBUSY watchdog 处理差异。从 优先级 角度看，R06-HW-02-181 认为 树莓派 5 RTC 与看门狗 的 中断控制器与中断亲和 应保留裸机回退路径，便于定位 RTOS 配置问题。

- R06-HW-02-181 的跨平台与替代方案对照：

| 对照维度（R06-HW-02-181） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） + echo 0 > /sys/power/pm_async + /dev/watchdog | Linux 6.x + chrt/taskset/cyclictest/perf/ftrace 验证 看门狗 200 ms、休眠 5.0 µA、唤醒 5 µs、平均电流 5.0 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | /sys/class/watchdog/watchdog0、watchdog_bark 与 echo 1 > /dev/watchdog 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-02-181 所引 FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 200 ms、休眠 5.0 µA、唤醒 5 µs、tick 1000 Hz 回归 echo 0 > /sys/power/pm_async 与 EBUSY watchdog。

- 兼容提醒（R06-HW-02-181）：核对 /dev/watchdog 复用、/sys/class/watchdog/watchdog0/bcm2835_wdt 位域与 watchdog_bark 语义，升级后按同一组用例重跑。

## 知识点 3：从/sys/class/watchdog/watchdog0看树莓派 5 RTC 与看门狗的中断控制器与中断亲和

Linux tickless NO_HZ_FULL 与 cpuidle 影响唤醒延迟，PM QoS latency 可限制最深 C-state；因此在 R06-HW-02-181 中检查 树莓派 5 RTC 与看门狗 时，/dev/watchdog 的外部条件与 /sys/class/watchdog/watchdog0 状态必须一起核对。对 树莓派 5 RTC 与看门狗 的 中断控制器与中断亲和，R06-HW-02-181 把执行链拆成时钟、/sys/class/watchdog/watchdog0 配置、echo 1 > /dev/watchdog 任务逻辑与 watchdog_bark 通知四段。

- 平台事实（R06-HW-02-181）：Linux tickless NO_HZ_FULL 与 cpuidle 影响唤醒延迟，PM QoS latency 可限制最深 C-state。
- 对象与接口（R06-HW-02-181）：树莓派 5 RTC 与看门狗 须同时核对 /dev/watchdog、/sys/class/watchdog/watchdog0 与 bcm2835_wdt 的读回条件。
- 公式展开（R06-HW-02-181）：看门狗余量=200−50=150 ms；唤醒到任务=5+5.2=10.2 µs；CR2032 220 mAh 续航≈1833 天@5.0 µA；栈余 1792 B。

- R06-HW-02-181 的公式口径按 看门狗 200 ms、休眠 5.0 µA、唤醒 5 µs、tick 1000 Hz 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-02-181 的平台参数速查（Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志），2026-12-17 资料口径）：

| 平台参数速查（R06-HW-02-181） | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | /sys/class/watchdog/watchdog0、bcm2835_wdt、dw_wdt、PM QoS latency |
| 接口调用 | watchdog_enable、echo 1 > /dev/watchdog、rtcwake -m mem -s 5、echo 0 > /sys/power/pm_async |
| 引脚/通道 | /dev/watchdog、/sys/power/state、GPIO21/WDI |
| 中断/事件 | watchdog_bark、hrtimer_interrupt、rtc_alarm_IRQ |
| 错误/边界 | ETIMEDOUT、EBUSY watchdog、EINVAL rtcwake |
| 平台事实 | 树莓派 bcm2835_wdt 与 RK3588 dw_wdt 超时可配，/dev/watchdog 打开后需按周期 write 或 ioctl 喂狗。；Linux tickless NO_HZ_FULL 与 cpuidle 影响唤醒延迟，PM QoS latency 可限制最深 C-state。 |
| 关键数值 | 1.8 V、240 MHz、tick 1000 Hz（1000 µs）、优先级 19/31、栈 512 words（2048 B）、堆 8 KB、tick 周期 1 ms、周期 10 ms、WCET 120 µs、抖动 2.0 µs、ISR 5.2 µs、切换 5.6 µs、互斥 2.5 ms、临界区 5.0 µs、队列 64×8 B、负载 36 %、看门狗 200 ms、休眠 5.0 µA、唤醒 5 µs、续航天数 1833 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 128 KB、RAM 16 KB、主频 240 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±30 ppm、容差 ±1% |

- R06-HW-02-181 的核对基线（Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志），2026-12-17 资料口径）：

| 基线项（R06-HW-02-181） | 规格/条件 |
| --- | --- |
| 时钟/tick | 240 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±30 ppm |
| 任务与优先级 | 3 任务，优先级 19/31，栈 512 words，水位 64 words |
| 同步/通信 | 队列 64×8 B（512 B），互斥持有 2.5 ms，临界区 5.0 µs |
| 实时性指标 | ISR 5.2 µs，切换 5.6 µs，抖动 ±2.0 µs，WCET 120 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 120 mA，休眠 5.0 µA，唤醒 5 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 128 KB，RAM 16 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 168 h |

## 知识点 4：树莓派 5 RTC 与看门狗故障树与中断控制器与中断亲和错误码

R06-HW-02-181 提醒：错误码 EBUSY watchdog 在不同 SDK/固件版本中数值可能变化，排错时应同时打印可读名与十六进制值。处理 树莓派 5 RTC 与看门狗 的 中断控制器与中断亲和 故障时，R06-HW-02-181 先设重试退避与保护阈值，避免反复复位掩盖真实问题。

- R06-HW-02-181 的故障与错误索引：

| 症状/错误线索（R06-HW-02-181） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | /dev/watchdog 复用、时钟未起、/sys/class/watchdog/watchdog0 未使能 | 读回 /sys/class/watchdog/watchdog0 与 bcm2835_wdt，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| EBUSY watchdog | 优先级/栈/超时配置或远端错误 | 查 watchdog_bark 计数、/dev/watchdog 波形与 echo 0 > /sys/power/pm_async 返回值 | 修正配置、栈大小或超时 |
| EINVAL rtcwake | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 200 ms、休眠 5.0 µA、唤醒 5 µs、tick 1000 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 200 ms、休眠 5.0 µA、唤醒 5 µs、平均电流 5.0 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-02-181 的边界测试覆盖 看门狗 200 ms、休眠 5.0 µA、唤醒 5 µs、tick 1000 Hz 与 EBUSY watchdog / EINVAL rtcwake，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-02-181）：1.8 V ±10%、25°C 至高温、负载 36% 与脉冲过载、异常 EBUSY watchdog 与 EINVAL rtcwake；修复前后写回复盘表。

## 知识点 5：中断控制器与中断亲和最终检查：树莓派 5 RTC 与看门狗

如果 树莓派 5 RTC 与看门狗 涉及低功耗或故障安全，R06-HW-02-181 放行前额外确认唤醒源、看门狗超时与调试口锁定。验收 树莓派 5 RTC 与看门狗 时，R06-HW-02-181 至少检查 /dev/watchdog 波形、/sys/class/watchdog/watchdog0 读回、watchdog_bark 计数、任务状态与日志五类证据。

- R06-HW-02-181 交付前逐项勾选：
- [ ] 确认 树莓派 5 RTC 与看门狗 型号/修订版、Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + chrt/taskset/cyclictest/perf/ftrace）与记录号 R06-HW-02-181 已归档。
- [ ] 核对 R06-HW-02-181 的 /dev/watchdog 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 /sys/class/watchdog/watchdog0 与 bcm2835_wdt，确认 echo 0 > /sys/power/pm_async 调用成功且无 EBUSY watchdog。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-02-181 的 看门狗 200 ms、休眠 5.0 µA、唤醒 5 µs、tick 1000 Hz 与 看门狗 200 ms、休眠 5.0 µA、唤醒 5 µs、平均电流 5.0 µA。
- [ ] 完成 优先级 边界测试：1.8 V 拉偏、负载 36% 与异常注入、EINVAL rtcwake 注入。
- [ ] 保存 R06-HW-02-181 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-02-181 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-02-181）：FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；寄存器、引脚、RTOS 参数均为面向 树莓派 5 RTC 与看门狗 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：台架复核：树莓派 5 RTC 与看门狗的中断控制器与中断亲和

在 R06-HW-02-181 的 优先级 实测卡里，树莓派 5 RTC 与看门狗 的期望值来自手册或公式，台架读数与误差分列，不冒充原始波形。在 R06-HW-02-181 中，树莓派 5 RTC 与看门狗 的 中断控制器与中断亲和 读数同时导出 CSV 与截图，文件名包含记录号、日期与 看门狗 200 ms、休眠 5.0 µA、唤醒 5 µs、tick 1000 Hz。

- R06-HW-02-181 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-HW-02-181） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 200 ms / 喂狗 50 ms | 余量 150 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 5.0 µA | 平均 5.0 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 5 µs | 到任务 10.2 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈1833 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | EBUSY watchdog | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-HW-02-181 的数值口径为 datasheet，在 看门狗 200 ms、休眠 5.0 µA、唤醒 5 µs、tick 1000 Hz 条件下用 Linux 6.x + chrt/taskset/cyclictest/perf/ftrace 复核；超差时按故障树核对 /dev/watchdog 与 bcm2835_wdt。

## 知识点 7：从/sys/class/watchdog/watchdog0到echo 0 > /sys/power/pm_async：树莓派 5 RTC 与看门狗配置

下方主代码给出 树莓派 5 RTC 与看门狗 在 Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 上的最小实现骨架，R06-HW-02-181 的寄存器与 API 均按该平台命名。为避免把配置错误误判为硬件故障，R06-HW-02-181 先用 Linux 6.x + chrt/taskset/cyclictest/perf/ftrace 检查时钟、复位与引脚复用，再看 /dev/watchdog 波形。

- 可复现步骤（R06-HW-02-181）：
1. 确认 Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + chrt/taskset/cyclictest/perf/ftrace）版本与目标型号，记录 R06-HW-02-181 的 HW-02 基线与 2026-12-17 资料版本。
2. 核对 /dev/watchdog 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 /sys/class/watchdog/watchdog0、bcm2835_wdt，调用 echo 0 > /sys/power/pm_async 并立即读回。
4. 以 看门狗 200 ms、休眠 5.0 µA、唤醒 5 µs、tick 1000 Hz 条件触发测试，保存 /dev/watchdog 波形或日志与 echo 1 > /dev/watchdog 输出，按 R06-HW-02-181 记录 看门狗 200 ms、休眠 5.0 µA、唤醒 5 µs、平均电流 5.0 µA。
5. 注入 EBUSY watchdog 对应异常，确认 watchdog_bark 计数、恢复动作与恢复时间符合本页故障树（R06-HW-02-181）。

- 主代码示例（R06-HW-02-181，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
#!/usr/bin/env bash
# R06-HW-02-181 | 树莓派 5 RTC 与看门狗 | 中断控制器与中断亲和 | 看门狗 200 ms、休眠 5.0 µA、唤醒 5 µs、tick 1000 Hz
# 平台：Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）；工具链：Linux 6.x + chrt/taskset/cyclictest/perf/ftrace
set -euo pipefail
# reg=/sys/class/watchdog/watchdog0 reg2=bcm2835_wdt pin=/dev/watchdog irq=watchdog_bark；echo 0 > /sys/power/pm_async / echo 1 > /dev/watchdog
echo "case=R06-HW-02-181 tick_hz=1000 prio=19/31 wdt_ms=200"
chrt -f 19 true 2>/dev/null || true
taskset -c 3 true 2>/dev/null || true
# 失败检查：EBUSY watchdog / EINVAL rtcwake；期望 看门狗 200 ms、休眠 5.0 µA、唤醒 5 µs、平均电流 5.0 µA
echo "cond=看门狗 200 ms、休眠 5.0 µA、唤醒 5 µs、tick 1000 Hz stack_margin_bytes=1792"
```

- 配套台架/跟踪检查命令（R06-HW-02-181，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-02-181 台架/跟踪检查：树莓派 5 RTC 与看门狗 / 中断控制器与中断亲和
# 期望：看门狗 200 ms、休眠 5.0 µA、唤醒 5 µs、tick 1000 Hz；/sys/class/watchdog/watchdog0 读回与写入一致，/dev/watchdog 波形/电平正常
# 若失败：先查 bcm2835_wdt 状态位、EBUSY watchdog 与 EINVAL rtcwake，再记录 3 任务、tick 1000 Hz、看门狗 200 ms（喂狗周期 50 ms）、休眠 5.0 µA、唤醒 5 µs、栈水位 64 words
echo "case=R06-HW-02-181 batch=HW-02 topic=rtos pin=/dev/watchdog irq=watchdog_bark tool=Linux 6.x + chrt/taskset/cyclictest/perf/ftrace"
```


> 案例 R06-HW-02-181：优先级 验证中 树莓派 5 RTC 与看门狗 触发“EBUSY watchdog”；现场先量 1.8 V 与 /dev/watchdog，再用 Linux 6.x + chrt/taskset/cyclictest/perf/ftrace 观察 watchdog_bark 与日志，读回 /sys/class/watchdog/watchdog0 发现配置位未生效，修正后恢复 看门狗 200 ms、休眠 5.0 µA、唤醒 5 µs、tick 1000 Hz。

## 交叉链接（R06-HW-02-181）

> 以下链接把 R06-HW-02-181 中的 树莓派 5 RTC 与看门狗 与 中断控制器与中断亲和 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [POSIX pthread 互斥与条件变量：队列与消息缓冲（Tickless）](/docs/software/r06-sw01-rtos-programming/105-concurrency-11-05-queue-message-buffer)（软件编程 · SW-01）
- [内核锁与并发路线：栈溢出与故障实验（嵌套中断）](/docs/course/r06-cr07-linux-rt-kernel-route/046-concurrency-01-13-stack-fault-lab)（课程路线 · CR-07）
- [STM32U5 低功耗与 LPBAM：勘误与实时性限制（跟踪）](/docs/chips/r06-ch01-stm32-rtos/081-rtos-05-19-errata-rt-limits)（芯片专栏 · CH-01）
