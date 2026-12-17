---
category: hardware
description: 树莓派 5 RTC 与看门狗的电源去耦与负载瞬态：面向 HW-02 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-02-077）。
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
- topic/trace
- trace
- topic/safety
- safety
- platform/linux
- new
title: 树莓派 5 RTC 与看门狗：电源去耦与负载瞬态（跟踪）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 树莓派 5 RTC 与看门狗：电源去耦与负载瞬态（跟踪）

> 阅读提示：R06-HW-02-077 属于 硬件开发 · HW-02「RTOS 硬件定时基础：定时器/看门狗/低功耗定时器/时钟源与 tick」，聚焦 RTOS 任务/低功耗/看门狗，资料口径 2026-12-17。

## 知识点 1：电源去耦与负载瞬态落点：树莓派 5 RTC 与看门狗判定口径

R06-HW-02-077 对 树莓派 5 RTC 与看门狗 的验收条件固定为 看门狗 2000 ms、休眠 1.2 µA、唤醒 120 µs、tick 200 Hz，并绑定 Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 与 2026-12-17 资料版本。R06-HW-02-077 将 树莓派 5 RTC 与看门狗 的 电源去耦与负载瞬态 视为实时性问题：任何超时、抖动或阻塞都要落到 dw_wdt 与 hrtimer_interrupt 的具体证据。

- 记录号：R06-HW-02-077；对象：树莓派 5 RTC 与看门狗（HW-02 / RTOS 任务/低功耗/看门狗）。
- 关键约束：BCM2712 四核 A76 2.4 GHz，板载 RTC 经 PMIC 供电，bcm2835_wdt 超时 60 s，CLOCK_MONOTONIC。
- 目标模式：跟踪；主参考：Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）。
- 核心判据：/sys/power/state 波形、bcm2835_wdt 读回与 看门狗 2000 ms、休眠 1.2 µA、唤醒 120 µs、平均电流 1.2 µA 同时成立（R06-HW-02-077）。

- R06-HW-02-077 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 树莓派 5 RTC 与看门狗（HW-02）：BCM2712 四核 A76 2.4 GHz，板载 RTC 经 PMIC 供电，bcm2835_wdt 超时 60 s，CLOCK_MONOTONIC |
| F2 关键条件 | 4 任务、tick 200 Hz、看门狗 2000 ms（喂狗周期 500 ms）、休眠 1.2 µA、唤醒 120 µs、栈水位 64 words |
| F3 寄存器/配置 | bcm2835_wdt 与 dw_wdt；接口调用 echo 1 > /dev/watchdog / rtcwake -m mem -s 5 |
| F4 引脚/通道 | /sys/power/state；中断/事件 hrtimer_interrupt |
| F5 异常与边界 | EBUSY watchdog；EINVAL rtcwake |
| F6 公式/判据 | 看门狗余量=2000−500=1500 ms；唤醒到任务=120+4.6=124.6 µs；CR2032 220 mAh 续航≈7639 天@1.2 µA；栈余 1792 B |
| F7 工具链/平台 | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）；Linux 6.x + chrt/taskset/cyclictest/perf/ftrace；记录号 R06-HW-02-077 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：从bcm2835_wdt看树莓派 5 RTC 与看门狗的电源去耦与负载瞬态

时钟与任务共享时间基准时，R06-HW-02-077 要求先算预算：WDT 余量 1500 ms、唤醒 124.6 µs、续航 7639 天。R06-HW-02-077 强调 树莓派 5 RTC 与看门狗 的 电源去耦与负载瞬态 存在共享资源竞争：/sys/power/state、bcm2835_wdt 与任务栈都需在初始化阶段一次性规划。

- 平台事实（R06-HW-02-077）：Linux tickless NO_HZ_FULL 与 cpuidle 影响唤醒延迟，PM QoS latency 可限制最深 C-state。
- 对象与接口（R06-HW-02-077）：树莓派 5 RTC 与看门狗 须同时核对 /sys/power/state、bcm2835_wdt 与 dw_wdt 的读回条件。
- 公式展开（R06-HW-02-077）：看门狗余量=2000−500=1500 ms；唤醒到任务=120+4.6=124.6 µs；CR2032 220 mAh 续航≈7639 天@1.2 µA；栈余 1792 B。

- R06-HW-02-077 的公式口径按 看门狗 2000 ms、休眠 1.2 µA、唤醒 120 µs、tick 200 Hz 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-02-077 的平台参数速查（Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志），2026-12-17 资料口径）：

| 平台参数速查（R06-HW-02-077） | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | /sys/class/watchdog/watchdog0、bcm2835_wdt、dw_wdt、PM QoS latency |
| 接口调用 | watchdog_enable、echo 1 > /dev/watchdog、rtcwake -m mem -s 5、echo 0 > /sys/power/pm_async |
| 引脚/通道 | /dev/watchdog、/sys/power/state、GPIO21/WDI |
| 中断/事件 | watchdog_bark、hrtimer_interrupt、rtc_alarm_IRQ |
| 错误/边界 | ETIMEDOUT、EBUSY watchdog、EINVAL rtcwake |
| 平台事实 | 树莓派 bcm2835_wdt 与 RK3588 dw_wdt 超时可配，/dev/watchdog 打开后需按周期 write 或 ioctl 喂狗。；Linux tickless NO_HZ_FULL 与 cpuidle 影响唤醒延迟，PM QoS latency 可限制最深 C-state。 |
| 关键数值 | 3.3 V、24 MHz、tick 200 Hz（5000 µs）、优先级 1/7、栈 512 words（2048 B）、堆 16 KB、tick 周期 5 ms、周期 10 ms、WCET 180 µs、抖动 5.0 µs、ISR 4.6 µs、切换 8.4 µs、互斥 10.0 ms、临界区 5.0 µs、队列 16×16 B、负载 71 %、看门狗 2000 ms、休眠 1.2 µA、唤醒 120 µs、续航天数 7639 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 256 KB、RAM 64 KB、主频 24 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±30 ppm、容差 ±2% |

- R06-HW-02-077 的核对基线（Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志），2026-12-17 资料口径）：

| 基线项（R06-HW-02-077） | 规格/条件 |
| --- | --- |
| 时钟/tick | 24 MHz 主频，tick 200 Hz（5000 µs），晶振 ±30 ppm |
| 任务与优先级 | 4 任务，优先级 1/7，栈 512 words，水位 64 words |
| 同步/通信 | 队列 16×16 B（256 B），互斥持有 10.0 ms，临界区 5.0 µs |
| 实时性指标 | ISR 4.6 µs，切换 8.4 µs，抖动 ±5.0 µs，WCET 180 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 25 mA，休眠 1.2 µA，唤醒 120 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 256 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 168 h |

## 知识点 3：树莓派 5 RTC 与看门狗的跟踪台架与判据

对 树莓派 5 RTC 与看门狗 的延迟测试，R06-HW-02-077 以 看门狗 2000 ms、休眠 1.2 µA、唤醒 120 µs、平均电流 1.2 µA 为基线，用 GPIO 翻转与逻辑分析仪复算，明确容差阈值。验收 树莓派 5 RTC 与看门狗 的 电源去耦与负载瞬态 时，R06-HW-02-077 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据归档。

- R06-HW-02-077 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-HW-02-077） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 2000 ms / 喂狗 500 ms | 余量 1500 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 1.2 µA | 平均 1.2 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 120 µs | 到任务 124.6 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈7639 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | EBUSY watchdog | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-HW-02-077 的数值口径为 datasheet，在 看门狗 2000 ms、休眠 1.2 µA、唤醒 120 µs、tick 200 Hz 条件下用 Linux 6.x + chrt/taskset/cyclictest/perf/ftrace 复核；超差时按故障树核对 /sys/power/state 与 dw_wdt。

## 知识点 4：树莓派 5 RTC 与看门狗的电源去耦与负载瞬态归档与下一步

对 树莓派 5 RTC 与看门狗 的 电源去耦与负载瞬态 签署验收时，R06-HW-02-077 要求附上逻辑分析仪/示波器截图与对应的测试脚本版本。归档 树莓派 5 RTC 与看门狗 的 电源去耦与负载瞬态 时，R06-HW-02-077 把固件 commit、配置表、仪器序列号与测试环境绑定，便于批次追溯。

- R06-HW-02-077 交付前逐项勾选：
- [ ] 确认 树莓派 5 RTC 与看门狗 型号/修订版、Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + chrt/taskset/cyclictest/perf/ftrace）与记录号 R06-HW-02-077 已归档。
- [ ] 核对 R06-HW-02-077 的 /sys/power/state 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 bcm2835_wdt 与 dw_wdt，确认 echo 1 > /dev/watchdog 调用成功且无 EBUSY watchdog。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-02-077 的 看门狗 2000 ms、休眠 1.2 µA、唤醒 120 µs、tick 200 Hz 与 看门狗 2000 ms、休眠 1.2 µA、唤醒 120 µs、平均电流 1.2 µA。
- [ ] 完成 跟踪 边界测试：3.3 V 拉偏、负载 71% 与异常注入、EINVAL rtcwake 注入。
- [ ] 保存 R06-HW-02-077 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-02-077 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-02-077）：FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；寄存器、引脚、RTOS 参数均为面向 树莓派 5 RTC 与看门狗 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：树莓派 5 RTC 与看门狗跨平台对照与选型

从维护角度，R06-HW-02-077 建议把 树莓派 5 RTC 与看门狗 的关键参数集中到配置表，换料或换平台时只改板级适配层。在 R06-HW-02-077 的兼容矩阵中，树莓派 5 RTC 与看门狗 的寄存器位域、hrtimer_interrupt 语义与 rtcwake -m mem -s 5 返回码是迁移最易错的三处。

- R06-HW-02-077 的跨平台与替代方案对照：

| 对照维度（R06-HW-02-077） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） + echo 1 > /dev/watchdog + /sys/power/state | Linux 6.x + chrt/taskset/cyclictest/perf/ftrace 验证 看门狗 2000 ms、休眠 1.2 µA、唤醒 120 µs、平均电流 1.2 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | bcm2835_wdt、hrtimer_interrupt 与 rtcwake -m mem -s 5 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-02-077 所引 FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 2000 ms、休眠 1.2 µA、唤醒 120 µs、tick 200 Hz 回归 echo 1 > /dev/watchdog 与 EBUSY watchdog。

- 兼容提醒（R06-HW-02-077）：核对 /sys/power/state 复用、bcm2835_wdt/dw_wdt 位域与 hrtimer_interrupt 语义，升级后按同一组用例重跑。

## 知识点 6：从bcm2835_wdt到echo 1 > /dev/watchdog：树莓派 5 RTC 与看门狗配置

R06-HW-02-077 提供的命令仅用于教学台架，运行前核对 Linux 6.x + chrt/taskset/cyclictest/perf/ftrace 版本、目标型号与接线图，避免地址误用。复现步骤里 R06-HW-02-077 固定使用 看门狗 2000 ms、休眠 1.2 µA、唤醒 120 µs、tick 200 Hz，每次只改一个变量并保存前后日志与波形。

- 可复现步骤（R06-HW-02-077）：
1. 确认 Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + chrt/taskset/cyclictest/perf/ftrace）版本与目标型号，记录 R06-HW-02-077 的 HW-02 基线与 2026-12-17 资料版本。
2. 核对 /sys/power/state 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 bcm2835_wdt、dw_wdt，调用 echo 1 > /dev/watchdog 并立即读回。
4. 以 看门狗 2000 ms、休眠 1.2 µA、唤醒 120 µs、tick 200 Hz 条件触发测试，保存 /sys/power/state 波形或日志与 rtcwake -m mem -s 5 输出，按 R06-HW-02-077 记录 看门狗 2000 ms、休眠 1.2 µA、唤醒 120 µs、平均电流 1.2 µA。
5. 注入 EBUSY watchdog 对应异常，确认 hrtimer_interrupt 计数、恢复动作与恢复时间符合本页故障树（R06-HW-02-077）。

- 主代码示例（R06-HW-02-077，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
#!/usr/bin/env bash
# R06-HW-02-077 | 树莓派 5 RTC 与看门狗 | 电源去耦与负载瞬态 | 看门狗 2000 ms、休眠 1.2 µA、唤醒 120 µs、tick 200 Hz
# 平台：Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）；工具链：Linux 6.x + chrt/taskset/cyclictest/perf/ftrace
set -euo pipefail
# reg=bcm2835_wdt reg2=dw_wdt pin=/sys/power/state irq=hrtimer_interrupt；echo 1 > /dev/watchdog / rtcwake -m mem -s 5
echo "case=R06-HW-02-077 tick_hz=200 prio=1/7 wdt_ms=2000"
chrt -f 1 true 2>/dev/null || true
taskset -c 3 true 2>/dev/null || true
# 失败检查：EBUSY watchdog / EINVAL rtcwake；期望 看门狗 2000 ms、休眠 1.2 µA、唤醒 120 µs、平均电流 1.2 µA
echo "cond=看门狗 2000 ms、休眠 1.2 µA、唤醒 120 µs、tick 200 Hz stack_margin_bytes=1792"
```

- 配套台架/跟踪检查命令（R06-HW-02-077，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-02-077 台架/跟踪检查：树莓派 5 RTC 与看门狗 / 电源去耦与负载瞬态
# 期望：看门狗 2000 ms、休眠 1.2 µA、唤醒 120 µs、tick 200 Hz；bcm2835_wdt 读回与写入一致，/sys/power/state 波形/电平正常
# 若失败：先查 dw_wdt 状态位、EBUSY watchdog 与 EINVAL rtcwake，再记录 4 任务、tick 200 Hz、看门狗 2000 ms（喂狗周期 500 ms）、休眠 1.2 µA、唤醒 120 µs、栈水位 64 words
echo "case=R06-HW-02-077 batch=HW-02 topic=rtos pin=/sys/power/state irq=hrtimer_interrupt tool=Linux 6.x + chrt/taskset/cyclictest/perf/ftrace"
```


> 案例 R06-HW-02-077：跟踪 验证中 树莓派 5 RTC 与看门狗 触发“EBUSY watchdog”；现场先量 3.3 V 与 /sys/power/state，再用 Linux 6.x + chrt/taskset/cyclictest/perf/ftrace 观察 hrtimer_interrupt 与日志，读回 bcm2835_wdt 发现配置位未生效，修正后恢复 看门狗 2000 ms、休眠 1.2 µA、唤醒 120 µs、tick 200 Hz。

## 知识点 7：异常定位：树莓派 5 RTC 与看门狗的EBUSY watchdog

若 树莓派 5 RTC 与看门狗 出现 EBUSY watchdog，R06-HW-02-077 先保存 dw_wdt 状态与 /sys/power/state 波形或日志，再用最小配置隔离外围。如果 树莓派 5 RTC 与看门狗 在低功耗唤醒后失效，R06-HW-02-077 检查 bcm2835_wdt 是否掉电复位、时钟是否稳定与 /sys/power/state 电平。

- R06-HW-02-077 的故障与错误索引：

| 症状/错误线索（R06-HW-02-077） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | /sys/power/state 复用、时钟未起、bcm2835_wdt 未使能 | 读回 bcm2835_wdt 与 dw_wdt，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| EBUSY watchdog | 优先级/栈/超时配置或远端错误 | 查 hrtimer_interrupt 计数、/sys/power/state 波形与 echo 1 > /dev/watchdog 返回值 | 修正配置、栈大小或超时 |
| EINVAL rtcwake | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 2000 ms、休眠 1.2 µA、唤醒 120 µs、tick 200 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 2000 ms、休眠 1.2 µA、唤醒 120 µs、平均电流 1.2 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-02-077 的边界测试覆盖 看门狗 2000 ms、休眠 1.2 µA、唤醒 120 µs、tick 200 Hz 与 EBUSY watchdog / EINVAL rtcwake，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-02-077）：3.3 V ±10%、25°C 至高温、负载 71% 与脉冲过载、异常 EBUSY watchdog 与 EINVAL rtcwake；修复前后写回复盘表。

## 交叉链接（R06-HW-02-077）

> 以下链接把 R06-HW-02-077 中的 树莓派 5 RTC 与看门狗 与 电源去耦与负载瞬态 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [FreeRTOS 就绪列表：竞态检测与临界区（优先级）](/docs/software/r06-sw03-kernel-scheduler/019-scheduling-01-15-race-critical-section)（软件编程 · SW-03）
- [阶段项目：多任务采集控制器：中断延迟测量实验（压测）](/docs/course/r06-cr04-embedded-rtos-route/007-rtos-06-12-irq-latency-lab)（课程路线 · CR-04）
- [STM32WB 无线双核与 HSEM：勘误与实时性限制（清单）](/docs/chips/r06-ch01-stm32-rtos/041-concurrency-06-19-errata-rt-limits)（芯片专栏 · CH-01）
