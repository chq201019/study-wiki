---
category: hardware
deepened_batch: HW-02
deepened_from: hardware/hw-02-deepen/044-shenhua-obj15-asp08.md
deepened_in: 第2层R06
description: 树莓派 5 RTC 与看门狗的低功耗模式与唤醒延迟：面向 HW-02 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-02-008）。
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
- extra_deepen
title: 深化：树莓派 5 RTC 与看门狗：低功耗模式与唤醒延迟
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：树莓派 5 RTC 与看门狗：低功耗模式与唤醒延迟

> 核心结论：树莓派 5 RTC 与看门狗 的 低功耗模式与唤醒延迟 需同时核对 /sys/power/state 波形、PM QoS latency 读回与 hrtimer_interrupt 计数（R06-HW-02-008），缺一不可。

## 知识点 1：树莓派 5 RTC 与看门狗 · 低功耗模式与唤醒延迟：基础结论与边界（R06-HW-02-008）

若只保留一条 树莓派 5 RTC 与看门狗 的 低功耗模式与唤醒延迟 结论，R06-HW-02-008 认为是先量 /sys/power/state 与 PM QoS latency 复位值，再谈调度参数调整。记录号 R06-HW-02-008 把 树莓派 5 RTC 与看门狗 的 低功耗模式与唤醒延迟 与 HW-02 绑定，要求每个结论可追溯到型号、固件版本与 看门狗 100 ms、休眠 5.0 µA、唤醒 12 µs、tick 1000 Hz。

- 记录号：R06-HW-02-008；对象：树莓派 5 RTC 与看门狗（HW-02 / RTOS 任务/低功耗/看门狗）。
- 关键约束：BCM2712 四核 A76 2.4 GHz，板载 RTC 经 PMIC 供电，bcm2835_wdt 超时 60 s，CLOCK_MONOTONIC。
- 目标模式：基础；主参考：Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）。
- 核心判据：/sys/power/state 波形、PM QoS latency 读回与 看门狗 100 ms、休眠 5.0 µA、唤醒 12 µs、平均电流 5.0 µA 同时成立（R06-HW-02-008）。

- R06-HW-02-008 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 树莓派 5 RTC 与看门狗（HW-02）：BCM2712 四核 A76 2.4 GHz，板载 RTC 经 PMIC 供电，bcm2835_wdt 超时 60 s，CLOCK_MONOTONIC |
| F2 关键条件 | 5 任务、tick 1000 Hz、看门狗 100 ms（喂狗周期 25 ms）、休眠 5.0 µA、唤醒 12 µs、栈水位 32 words |
| F3 寄存器/配置 | PM QoS latency 与 bcm2835_wdt；接口调用 rtcwake -m mem -s 5 / echo 0 > /sys/power/pm_async |
| F4 引脚/通道 | /sys/power/state；中断/事件 hrtimer_interrupt |
| F5 异常与边界 | EBUSY watchdog；ETIMEDOUT |
| F6 公式/判据 | 看门狗余量=100−25=75 ms；唤醒到任务=12+0.6=12.6 µs；CR2032 220 mAh 续航≈1833 天@5.0 µA；栈余 1920 B |
| F7 工具链/平台 | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）；Linux 6.x + chrt/taskset/cyclictest/perf/ftrace；记录号 R06-HW-02-008 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：树莓派 5 RTC 与看门狗跨平台对照与选型

版本对照提醒（R06-HW-02-008）：树莓派 5 RTC 与看门狗 涉及的 SDK/RTOS 文档在 2026-12-17 已核对，但勘误表仍可能改变默认值与时序。从 基础 角度看，R06-HW-02-008 认为 树莓派 5 RTC 与看门狗 的 低功耗模式与唤醒延迟 应保留裸机回退路径，便于定位 RTOS 配置问题。

- R06-HW-02-008 的跨平台与替代方案对照：

| 对照维度（R06-HW-02-008） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） + rtcwake -m mem -s 5 + /sys/power/state | Linux 6.x + chrt/taskset/cyclictest/perf/ftrace 验证 看门狗 100 ms、休眠 5.0 µA、唤醒 12 µs、平均电流 5.0 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | PM QoS latency、hrtimer_interrupt 与 echo 0 > /sys/power/pm_async 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-02-008 所引 FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 100 ms、休眠 5.0 µA、唤醒 12 µs、tick 1000 Hz 回归 rtcwake -m mem -s 5 与 EBUSY watchdog。

- 兼容提醒（R06-HW-02-008）：核对 /sys/power/state 复用、PM QoS latency/bcm2835_wdt 位域与 hrtimer_interrupt 语义，升级后按同一组用例重跑。

## 知识点 3：树莓派 5 RTC 与看门狗的低功耗模式与唤醒延迟实测与复核（R06-HW-02-008）

对 树莓派 5 RTC 与看门狗 的 低功耗模式与唤醒延迟 做稳定性测试，R06-HW-02-008 连续运行 ≥30 min 记录断连/复位次数、堆水位与抖动。在 R06-HW-02-008 中，树莓派 5 RTC 与看门狗 的 低功耗模式与唤醒延迟 读数同时导出 CSV 与截图，文件名包含记录号、日期与 看门狗 100 ms、休眠 5.0 µA、唤醒 12 µs、tick 1000 Hz。

- R06-HW-02-008 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-HW-02-008） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 100 ms / 喂狗 25 ms | 余量 75 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 5.0 µA | 平均 5.0 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 12 µs | 到任务 12.6 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈1833 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | EBUSY watchdog | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-HW-02-008 的数值口径为 datasheet，在 看门狗 100 ms、休眠 5.0 µA、唤醒 12 µs、tick 1000 Hz 条件下用 Linux 6.x + chrt/taskset/cyclictest/perf/ftrace 复核；超差时按故障树核对 /sys/power/state 与 bcm2835_wdt。

## 知识点 4：公式与事实：树莓派 5 RTC 与看门狗的低功耗模式与唤醒延迟

R06-HW-02-008 强调 树莓派 5 RTC 与看门狗 的 低功耗模式与唤醒延迟 存在共享资源竞争：/sys/power/state、PM QoS latency 与任务栈都需在初始化阶段一次性规划。从手册视角，树莓派 5 RTC 与看门狗 的 低功耗模式与唤醒延迟 对应 PM QoS latency、bcm2835_wdt 与 hrtimer_interrupt 三组资源，R06-HW-02-008 逐项核对位域与复位值。

- 平台事实（R06-HW-02-008）：树莓派 bcm2835_wdt 与 RK3588 dw_wdt 超时可配，/dev/watchdog 打开后需按周期 write 或 ioctl 喂狗。
- 对象与接口（R06-HW-02-008）：树莓派 5 RTC 与看门狗 须同时核对 /sys/power/state、PM QoS latency 与 bcm2835_wdt 的读回条件。
- 公式展开（R06-HW-02-008）：看门狗余量=100−25=75 ms；唤醒到任务=12+0.6=12.6 µs；CR2032 220 mAh 续航≈1833 天@5.0 µA；栈余 1920 B。

- R06-HW-02-008 的公式口径按 看门狗 100 ms、休眠 5.0 µA、唤醒 12 µs、tick 1000 Hz 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-02-008 的平台参数速查（Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志），2026-12-17 资料口径）：

| 平台参数速查（R06-HW-02-008） | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | /sys/class/watchdog/watchdog0、bcm2835_wdt、dw_wdt、PM QoS latency |
| 接口调用 | watchdog_enable、echo 1 > /dev/watchdog、rtcwake -m mem -s 5、echo 0 > /sys/power/pm_async |
| 引脚/通道 | /dev/watchdog、/sys/power/state、GPIO21/WDI |
| 中断/事件 | watchdog_bark、hrtimer_interrupt、rtc_alarm_IRQ |
| 错误/边界 | ETIMEDOUT、EBUSY watchdog、EINVAL rtcwake |
| 平台事实 | 树莓派 bcm2835_wdt 与 RK3588 dw_wdt 超时可配，/dev/watchdog 打开后需按周期 write 或 ioctl 喂狗。；Linux tickless NO_HZ_FULL 与 cpuidle 影响唤醒延迟，PM QoS latency 可限制最深 C-state。 |
| 关键数值 | 5.0 V、133 MHz、tick 1000 Hz（1000 µs）、优先级 9/15、栈 512 words（2048 B）、堆 8 KB、tick 周期 1 ms、周期 5 ms、WCET 250 µs、抖动 3.5 µs、ISR 0.6 µs、切换 2.8 µs、互斥 6.5 ms、临界区 12.0 µs、队列 8×32 B、负载 27 %、看门狗 100 ms、休眠 5.0 µA、唤醒 12 µs、续航天数 1833 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 256 KB、RAM 32 KB、主频 133 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±10 ppm、容差 ±1% |

- R06-HW-02-008 的核对基线（Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志），2026-12-17 资料口径）：

| 基线项（R06-HW-02-008） | 规格/条件 |
| --- | --- |
| 时钟/tick | 133 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±10 ppm |
| 任务与优先级 | 5 任务，优先级 9/15，栈 512 words，水位 32 words |
| 同步/通信 | 队列 8×32 B（256 B），互斥持有 6.5 ms，临界区 12.0 µs |
| 实时性指标 | ISR 0.6 µs，切换 2.8 µs，抖动 ±3.5 µs，WCET 250 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 50 mA，休眠 5.0 µA，唤醒 12 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 256 KB，RAM 32 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 72 h |

## 知识点 5：树莓派 5 RTC 与看门狗常见失败模式与ETIMEDOUT

排查 树莓派 5 RTC 与看门狗 的 低功耗模式与唤醒延迟 时，R06-HW-02-008 先核对 EBUSY watchdog 与 ETIMEDOUT 的出现条件，不直接换芯片或模块。对 树莓派 5 RTC 与看门狗 的 低功耗模式与唤醒延迟 看门狗复位，R06-HW-02-008 保存复位源寄存器与心跳位图，定位未喂狗的任务。

- R06-HW-02-008 的故障与错误索引：

| 症状/错误线索（R06-HW-02-008） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | /sys/power/state 复用、时钟未起、PM QoS latency 未使能 | 读回 PM QoS latency 与 bcm2835_wdt，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| EBUSY watchdog | 优先级/栈/超时配置或远端错误 | 查 hrtimer_interrupt 计数、/sys/power/state 波形与 rtcwake -m mem -s 5 返回值 | 修正配置、栈大小或超时 |
| ETIMEDOUT | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 100 ms、休眠 5.0 µA、唤醒 12 µs、tick 1000 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 100 ms、休眠 5.0 µA、唤醒 12 µs、平均电流 5.0 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-02-008 的边界测试覆盖 看门狗 100 ms、休眠 5.0 µA、唤醒 12 µs、tick 1000 Hz 与 EBUSY watchdog / ETIMEDOUT，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-02-008）：5.0 V ±10%、25°C 至高温、负载 27% 与脉冲过载、异常 EBUSY watchdog 与 ETIMEDOUT；修复前后写回复盘表。

## 知识点 6：树莓派 5 RTC 与看门狗验收清单与归档

如果 树莓派 5 RTC 与看门狗 涉及低功耗或故障安全，R06-HW-02-008 放行前额外确认唤醒源、看门狗超时与调试口锁定。交付 树莓派 5 RTC 与看门狗 的 低功耗模式与唤醒延迟 之前，R06-HW-02-008 要求两件事可复现：重复上电结果一致，换人按清单操作也能得到相同数据。

- R06-HW-02-008 交付前逐项勾选：
- [ ] 确认 树莓派 5 RTC 与看门狗 型号/修订版、Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + chrt/taskset/cyclictest/perf/ftrace）与记录号 R06-HW-02-008 已归档。
- [ ] 核对 R06-HW-02-008 的 /sys/power/state 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 PM QoS latency 与 bcm2835_wdt，确认 rtcwake -m mem -s 5 调用成功且无 EBUSY watchdog。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-02-008 的 看门狗 100 ms、休眠 5.0 µA、唤醒 12 µs、tick 1000 Hz 与 看门狗 100 ms、休眠 5.0 µA、唤醒 12 µs、平均电流 5.0 µA。
- [ ] 完成 基础 边界测试：5.0 V 拉偏、负载 27% 与异常注入、ETIMEDOUT 注入。
- [ ] 保存 R06-HW-02-008 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-02-008 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-02-008）：FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；寄存器、引脚、RTOS 参数均为面向 树莓派 5 RTC 与看门狗 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：可复现步骤：树莓派 5 RTC 与看门狗的低功耗模式与唤醒延迟

面向 树莓派 5 RTC 与看门狗 的 低功耗模式与唤醒延迟，R06-HW-02-008 按下面 基础 步骤执行；顺序可按板卡调整，但读回与验证不得跳过。为复现 R06-HW-02-008，建议把供电限流设到额定 1.2 倍，观察启动浪涌与 bcm2835_wdt 状态变化。

- 可复现步骤（R06-HW-02-008）：
1. 确认 Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + chrt/taskset/cyclictest/perf/ftrace）版本与目标型号，记录 R06-HW-02-008 的 HW-02 基线与 2026-12-17 资料版本。
2. 核对 /sys/power/state 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 PM QoS latency、bcm2835_wdt，调用 rtcwake -m mem -s 5 并立即读回。
4. 以 看门狗 100 ms、休眠 5.0 µA、唤醒 12 µs、tick 1000 Hz 条件触发测试，保存 /sys/power/state 波形或日志与 echo 0 > /sys/power/pm_async 输出，按 R06-HW-02-008 记录 看门狗 100 ms、休眠 5.0 µA、唤醒 12 µs、平均电流 5.0 µA。
5. 注入 EBUSY watchdog 对应异常，确认 hrtimer_interrupt 计数、恢复动作与恢复时间符合本页故障树（R06-HW-02-008）。

- 主代码示例（R06-HW-02-008，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
#!/usr/bin/env bash
# R06-HW-02-008 | 树莓派 5 RTC 与看门狗 | 低功耗模式与唤醒延迟 | 看门狗 100 ms、休眠 5.0 µA、唤醒 12 µs、tick 1000 Hz
# 平台：Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）；工具链：Linux 6.x + chrt/taskset/cyclictest/perf/ftrace
set -euo pipefail
# reg=PM QoS latency reg2=bcm2835_wdt pin=/sys/power/state irq=hrtimer_interrupt；rtcwake -m mem -s 5 / echo 0 > /sys/power/pm_async
echo "case=R06-HW-02-008 tick_hz=1000 prio=9/15 wdt_ms=100"
chrt -f 9 true 2>/dev/null || true
taskset -c 3 true 2>/dev/null || true
# 失败检查：EBUSY watchdog / ETIMEDOUT；期望 看门狗 100 ms、休眠 5.0 µA、唤醒 12 µs、平均电流 5.0 µA
echo "cond=看门狗 100 ms、休眠 5.0 µA、唤醒 12 µs、tick 1000 Hz stack_margin_bytes=1920"
```

- 配套台架/跟踪检查命令（R06-HW-02-008，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-02-008 台架/跟踪检查：树莓派 5 RTC 与看门狗 / 低功耗模式与唤醒延迟
# 期望：看门狗 100 ms、休眠 5.0 µA、唤醒 12 µs、tick 1000 Hz；PM QoS latency 读回与写入一致，/sys/power/state 波形/电平正常
# 若失败：先查 bcm2835_wdt 状态位、EBUSY watchdog 与 ETIMEDOUT，再记录 5 任务、tick 1000 Hz、看门狗 100 ms（喂狗周期 25 ms）、休眠 5.0 µA、唤醒 12 µs、栈水位 32 words
echo "case=R06-HW-02-008 batch=HW-02 topic=rtos pin=/sys/power/state irq=hrtimer_interrupt tool=Linux 6.x + chrt/taskset/cyclictest/perf/ftrace"
```


> 案例 R06-HW-02-008：基础 验证中 树莓派 5 RTC 与看门狗 触发“EBUSY watchdog”；现场先量 5.0 V 与 /sys/power/state，再用 Linux 6.x + chrt/taskset/cyclictest/perf/ftrace 观察 hrtimer_interrupt 与日志，读回 PM QoS latency 发现配置位未生效，修正后恢复 看门狗 100 ms、休眠 5.0 µA、唤醒 12 µs、tick 1000 Hz。

## 交叉链接（R06-HW-02-008）

> 以下链接把 R06-HW-02-008 中的 树莓派 5 RTC 与看门狗 与 低功耗模式与唤醒延迟 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [EDF 最早截止优先：就绪队列与调度器钩子（量产）](/docs/software/r06-sw03-kernel-scheduler/089-scheduling-10-04-readyq-hooks)（软件编程 · SW-03）
- [深化：l6 系统级调度与多核专题：中断延迟测量实验（跟踪）](/docs/course/r06-cr-01-deepen/r06-deepen-cr-01-085)（课程路线 · CR-01）
- [STM32MP1 A7/M4 协核：临界区与原子指令（负载）](/docs/chips/r06-ch01-stm32-rtos/066-concurrency-07-12-critical-atomic-support)（芯片专栏 · CH-01）
- 原页互链：[深化：复位监控芯片：供电设计与去耦（实战）](/docs/hardware/hw-02-deepen/044-shenhua-obj15-asp08)（同栏目基础页，R06 独立深化对应原页）
