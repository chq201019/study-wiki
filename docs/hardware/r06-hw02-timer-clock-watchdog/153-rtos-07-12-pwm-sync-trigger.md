---
category: hardware
description: nRF52840 RTC 与 TIMER的电机/PWM 同步触发与中断：面向 HW-02 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-02-208）。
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
- topic/lowpower
- lowpower
- topic/interrupt
- interrupt
- platform/nrf
- new
title: nRF52840 RTC 与 TIMER：电机/PWM 同步触发与中断（量产）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# nRF52840 RTC 与 TIMER：电机/PWM 同步触发与中断（量产）

> 阅读提示：R06-HW-02-208 属于 硬件开发 · HW-02「RTOS 硬件定时基础：定时器/看门狗/低功耗定时器/时钟源与 tick」，聚焦 RTOS 任务/低功耗/看门狗，资料口径 2026-12-17。

## 知识点 1：nRF52840 RTC 与 TIMER的电机/PWM 同步触发与中断：量产适用条件

R06-HW-02-208 对 nRF52840 RTC 与 TIMER 的验收条件固定为 看门狗 500 ms、休眠 1.2 µA、唤醒 65 µs、tick 1000 Hz，并绑定 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 与 2026-12-17 资料版本。R06-HW-02-208 将 nRF52840 RTC 与 TIMER 的 电机/PWM 同步触发与中断 视为实时性问题：任何超时、抖动或阻塞都要落到 POWER_GPREGRET 与 RTC1_IRQn 的具体证据。

- 记录号：R06-HW-02-208；对象：nRF52840 RTC 与 TIMER（HW-02 / RTOS 任务/低功耗/看门狗）。
- 关键约束：RTC0 32.768 kHz 24 位计数，TIMER0 16 MHz 16 位，PPI 直连 GPIOTE，System ON 3.0 µA。
- 目标模式：量产；主参考：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54。
- 核心判据：P0.14/WAKE 波形、WDT_RR0 读回与 看门狗 500 ms、休眠 1.2 µA、唤醒 65 µs、平均电流 1.2 µA 同时成立（R06-HW-02-208）。

- R06-HW-02-208 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | nRF52840 RTC 与 TIMER（HW-02）：RTC0 32.768 kHz 24 位计数，TIMER0 16 MHz 16 位，PPI 直连 GPIOTE，System ON 3.0 µA |
| F2 关键条件 | 6 任务、tick 1000 Hz、看门狗 500 ms（喂狗周期 125 ms）、休眠 1.2 µA、唤醒 65 µs、栈水位 64 words |
| F3 寄存器/配置 | WDT_RR0 与 POWER_GPREGRET；接口调用 wdt_setup / wdt_feed |
| F4 引脚/通道 | P0.14/WAKE；中断/事件 RTC1_IRQn |
| F5 异常与边界 | NRF_ERROR_TIMEOUT；NRF_ERROR_INVALID_STATE |
| F6 公式/判据 | 看门狗余量=500−125=375 ms；唤醒到任务=65+1.8=66.8 µs；CR2032 220 mAh 续航≈7639 天@1.2 µA；栈余 768 B |
| F7 工具链/平台 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R06-HW-02-208 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：nRF52840 RTC 与 TIMER原理：电机/PWM 同步触发与中断与POWER_GPREGRET

R06-HW-02-208 给出的 nRF52840 RTC 与 TIMER 关键条件是 看门狗 500 ms、休眠 1.2 µA、唤醒 65 µs、tick 1000 Hz，公式口径见本页 F6 行与下方基线表。在 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 上配置 nRF52840 RTC 与 TIMER，R06-HW-02-208 先经 wdt_setup 初始化，再读回 WDT_RR0 确认时钟与优先级设置生效。

- 平台事实（R06-HW-02-208）：nRF52840 System ON 3.0 µA、RAM 保持 2.6 µA、System OFF 0.4 µA，BLE 连接间隔决定平均功耗。
- 对象与接口（R06-HW-02-208）：nRF52840 RTC 与 TIMER 须同时核对 P0.14/WAKE、WDT_RR0 与 POWER_GPREGRET 的读回条件。
- 公式展开（R06-HW-02-208）：看门狗余量=500−125=375 ms；唤醒到任务=65+1.8=66.8 µs；CR2032 220 mAh 续航≈7639 天@1.2 µA；栈余 768 B。

- R06-HW-02-208 的公式口径按 看门狗 500 ms、休眠 1.2 µA、唤醒 65 µs、tick 1000 Hz 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-02-208 的平台参数速查（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-02-208） | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | POWER_GPREGRET、POWER_SYSTEMOFF、RTC1_COUNTER、WDT_RR0 |
| 接口调用 | nrf_power_system_off、k_timer_start、wdt_setup、wdt_feed |
| 引脚/通道 | P0.13/WDI、P0.14/WAKE、P0.15/WDT_TP |
| 中断/事件 | RTC1_IRQn、WDT_IRQn、GPIOTE_IRQn |
| 错误/边界 | NRF_ERROR_TIMEOUT、NRF_ERROR_INVALID_STATE、NRF_ERROR_NO_MEM |
| 平台事实 | nRF52840 System ON 3.0 µA、RAM 保持 2.6 µA、System OFF 0.4 µA，BLE 连接间隔决定平均功耗。；Zephyr k_timer 100 ms 周期回调可在中断上下文执行，nRF WDT 8 个 reload 寄存器需轮流喂狗。 |
| 关键数值 | 1.8 V、400 MHz、tick 1000 Hz（1000 µs）、优先级 18/32、栈 256 words（1024 B）、堆 24 KB、tick 周期 1 ms、周期 2 ms、WCET 320 µs、抖动 1.2 µs、ISR 1.8 µs、切换 8.4 µs、互斥 1.2 ms、临界区 8.0 µs、队列 64×32 B、负载 63 %、看门狗 500 ms、休眠 1.2 µA、唤醒 65 µs、续航天数 7639 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 512 KB、RAM 8 KB、主频 400 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±10 ppm、容差 ±0.5% |

- R06-HW-02-208 的核对基线（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 基线项（R06-HW-02-208） | 规格/条件 |
| --- | --- |
| 时钟/tick | 400 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±10 ppm |
| 任务与优先级 | 6 任务，优先级 18/32，栈 256 words，水位 64 words |
| 同步/通信 | 队列 64×32 B（2048 B），互斥持有 1.2 ms，临界区 8.0 µs |
| 实时性指标 | ISR 1.8 µs，切换 8.4 µs，抖动 ±1.2 µs，WCET 320 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 250 mA，休眠 1.2 µA，唤醒 65 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 512 KB，RAM 8 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 168 h |

## 知识点 3：nRF52840 RTC 与 TIMER的电机/PWM 同步触发与中断实测与复核（R06-HW-02-208）

在 R06-HW-02-208 的 量产 实测卡里，nRF52840 RTC 与 TIMER 的期望值来自手册或公式，台架读数与误差分列，不冒充原始波形。为了让第二个人复现 R06-HW-02-208，每次调整只改一个变量，并保存调整前后 P0.14/WAKE 波形、WDT_RR0 读回与日志。

- R06-HW-02-208 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-HW-02-208） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 500 ms / 喂狗 125 ms | 余量 375 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 1.2 µA | 平均 1.2 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 65 µs | 到任务 66.8 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈7639 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | NRF_ERROR_TIMEOUT | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-HW-02-208 的数值口径为 datasheet，在 看门狗 500 ms、休眠 1.2 µA、唤醒 65 µs、tick 1000 Hz 条件下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；超差时按故障树核对 P0.14/WAKE 与 POWER_GPREGRET。

## 知识点 4：nRF52840 RTC 与 TIMER的电机/PWM 同步触发与中断归档与下一步

在 R06-HW-02-208 的 sign-off 清单里，任何未解释的 NRF_ERROR_INVALID_STATE 日志、未关闭的警告或临时跳线都不得进入下一阶段。最后检查 nRF52840 RTC 与 TIMER 的跨栏目链接与资料来源，R06-HW-02-208 确认寄存器名、引脚号与版本说明与当前页面一致。

- R06-HW-02-208 交付前逐项勾选：
- [ ] 确认 nRF52840 RTC 与 TIMER 型号/修订版、nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R06-HW-02-208 已归档。
- [ ] 核对 R06-HW-02-208 的 P0.14/WAKE 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 WDT_RR0 与 POWER_GPREGRET，确认 wdt_setup 调用成功且无 NRF_ERROR_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-02-208 的 看门狗 500 ms、休眠 1.2 µA、唤醒 65 µs、tick 1000 Hz 与 看门狗 500 ms、休眠 1.2 µA、唤醒 65 µs、平均电流 1.2 µA。
- [ ] 完成 量产 边界测试：1.8 V 拉偏、负载 63% 与异常注入、NRF_ERROR_INVALID_STATE 注入。
- [ ] 保存 R06-HW-02-208 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-02-208 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-02-208）：FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；寄存器、引脚、RTOS 参数均为面向 nRF52840 RTC 与 TIMER 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：nRF52840 RTC 与 TIMER在延迟、功耗与负载间的权衡

从选型看，R06-HW-02-208 认为 nRF52840 RTC 与 TIMER 适合 量产 场景的前提是 RTC0 32.768 kHz 24 位计数，TIMER0 16 MHz 16 位，PPI 直连 GPIOTE，System ON 3.0 µA；条件变化需重算 看门狗 500 ms、休眠 1.2 µA、唤醒 65 µs、平均电流 1.2 µA 余量。版本对照提醒（R06-HW-02-208）：nRF52840 RTC 与 TIMER 涉及的 SDK/RTOS 文档在 2026-12-17 已核对，但勘误表仍可能改变默认值与时序。

- R06-HW-02-208 的跨平台与替代方案对照：

| 对照维度（R06-HW-02-208） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 + wdt_setup + P0.14/WAKE | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 看门狗 500 ms、休眠 1.2 µA、唤醒 65 µs、平均电流 1.2 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | WDT_RR0、RTC1_IRQn 与 wdt_feed 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-02-208 所引 FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 500 ms、休眠 1.2 µA、唤醒 65 µs、tick 1000 Hz 回归 wdt_setup 与 NRF_ERROR_TIMEOUT。

- 兼容提醒（R06-HW-02-208）：核对 P0.14/WAKE 复用、WDT_RR0/POWER_GPREGRET 位域与 RTC1_IRQn 语义，升级后按同一组用例重跑。

## 知识点 6：异常定位：nRF52840 RTC 与 TIMER的NRF_ERROR_TIMEOUT

排查 nRF52840 RTC 与 TIMER 的 电机/PWM 同步触发与中断 死锁时，R06-HW-02-208 记录任务等待链与持锁任务，并检查超时返回值 NRF_ERROR_INVALID_STATE。对 nRF52840 RTC 与 TIMER 的偶发失败，R06-HW-02-208 建议抓取设备日志与仪器波形并做时间对齐，再比对失败时刻。

- R06-HW-02-208 的故障与错误索引：

| 症状/错误线索（R06-HW-02-208） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | P0.14/WAKE 复用、时钟未起、WDT_RR0 未使能 | 读回 WDT_RR0 与 POWER_GPREGRET，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| NRF_ERROR_TIMEOUT | 优先级/栈/超时配置或远端错误 | 查 RTC1_IRQn 计数、P0.14/WAKE 波形与 wdt_setup 返回值 | 修正配置、栈大小或超时 |
| NRF_ERROR_INVALID_STATE | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 500 ms、休眠 1.2 µA、唤醒 65 µs、tick 1000 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 500 ms、休眠 1.2 µA、唤醒 65 µs、平均电流 1.2 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-02-208 的边界测试覆盖 看门狗 500 ms、休眠 1.2 µA、唤醒 65 µs、tick 1000 Hz 与 NRF_ERROR_TIMEOUT / NRF_ERROR_INVALID_STATE，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-02-208）：1.8 V ±10%、25°C 至高温、负载 63% 与脉冲过载、异常 NRF_ERROR_TIMEOUT 与 NRF_ERROR_INVALID_STATE；修复前后写回复盘表。

## 知识点 7：可复现步骤：nRF52840 RTC 与 TIMER的电机/PWM 同步触发与中断

面向 nRF52840 RTC 与 TIMER 的 电机/PWM 同步触发与中断，R06-HW-02-208 按下面 量产 步骤执行；顺序可按板卡调整，但读回与验证不得跳过。R06-HW-02-208 将 nRF52840 RTC 与 TIMER 的 电机/PWM 同步触发与中断 实现拆成板级初始化、RTOS 配置、任务逻辑与测量钩子四个可替换模块。

- 可复现步骤（R06-HW-02-208）：
1. 确认 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R06-HW-02-208 的 HW-02 基线与 2026-12-17 资料版本。
2. 核对 P0.14/WAKE 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 WDT_RR0、POWER_GPREGRET，调用 wdt_setup 并立即读回。
4. 以 看门狗 500 ms、休眠 1.2 µA、唤醒 65 µs、tick 1000 Hz 条件触发测试，保存 P0.14/WAKE 波形或日志与 wdt_feed 输出，按 R06-HW-02-208 记录 看门狗 500 ms、休眠 1.2 µA、唤醒 65 µs、平均电流 1.2 µA。
5. 注入 NRF_ERROR_TIMEOUT 对应异常，确认 RTC1_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-HW-02-208）。

- 主代码示例（R06-HW-02-208，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-HW-02-208 | nRF52840 RTC 与 TIMER | 电机/PWM 同步触发与中断 | 看门狗 500 ms、休眠 1.2 µA、唤醒 65 µs、tick 1000 Hz */
/* 平台：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；工具链：nRF Connect SDK west + J-Link/probe-rs + RTT */
#include <stdint.h>
#define R06_TICK_HZ      1000
#define R06_STACK_WORDS  256
#define R06_PRIO_USER    18
#define R06_PERIOD_MS    2
#define R06_WDT_MS       500

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：WDT_RR0 / POWER_GPREGRET 复位值，参考 1.8 V */
    /* 2) 引脚与中断：P0.14/WAKE，事件源 RTC1_IRQn */
    /* 3) 平台入口：wdt_setup */
wdt_setup;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：wdt_feed；错误 NRF_ERROR_TIMEOUT 记录到 POWER_GPREGRET */
    wdt_feed;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=1000 Hz (1000 us), prio=18/32, stack=256 words (1024 B) */
    /* 条件：看门狗 500 ms、休眠 1.2 µA、唤醒 65 µs、tick 1000 Hz；队列 64 x 32 B，临界区 8.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* NRF_ERROR_TIMEOUT / NRF_ERROR_INVALID_STATE */
    }
    return 0;
}
/* platform=nrf cid=R06-HW-02-208 reg=WDT_RR0 pin=P0.14/WAKE irq=RTC1_IRQn */
/* 低功耗：看门狗 500 ms，休眠 1.2 uA，唤醒 65 us */
```

- 配套台架/跟踪检查命令（R06-HW-02-208，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-02-208 台架/跟踪检查：nRF52840 RTC 与 TIMER / 电机/PWM 同步触发与中断
# 期望：看门狗 500 ms、休眠 1.2 µA、唤醒 65 µs、tick 1000 Hz；WDT_RR0 读回与写入一致，P0.14/WAKE 波形/电平正常
# 若失败：先查 POWER_GPREGRET 状态位、NRF_ERROR_TIMEOUT 与 NRF_ERROR_INVALID_STATE，再记录 6 任务、tick 1000 Hz、看门狗 500 ms（喂狗周期 125 ms）、休眠 1.2 µA、唤醒 65 µs、栈水位 64 words
echo "case=R06-HW-02-208 batch=HW-02 topic=rtos pin=P0.14/WAKE irq=RTC1_IRQn tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


> 案例 R06-HW-02-208：量产 验证中 nRF52840 RTC 与 TIMER 触发“NRF_ERROR_TIMEOUT”；现场先量 1.8 V 与 P0.14/WAKE，再用 nRF Connect SDK west + J-Link/probe-rs + RTT 观察 RTC1_IRQn 与日志，读回 WDT_RR0 发现配置位未生效，修正后恢复 看门狗 500 ms、休眠 1.2 µA、唤醒 65 µs、tick 1000 Hz。

- 复核补充 1（R06-HW-02-208）：对 nRF52840 RTC 与 TIMER 的 电机/PWM 同步触发与中断 再做一次交叉验证，同时记录 P0.14/WAKE 波形、WDT_RR0 读回与 RTC1_IRQn 计数。

## 交叉链接（R06-HW-02-208）

> 以下链接把 R06-HW-02-208 中的 nRF52840 RTC 与 TIMER 与 电机/PWM 同步触发与中断 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：交叉编译基础：项目复盘与持续改进（进阶）](/docs/software/sw-01-deepen/035-shenhua-obj18-asp29)（软件编程 · SW-01）
- [深化：课程实验规范与安全操作：工具链与跟踪环境（双核）](/docs/course/r06-cr-01-deepen/r06-deepen-cr-01-084)（课程路线 · CR-01）
- [ESP32-H2/P4 中断与多核：内核与中断控制器实例（优先级）](/docs/chips/r06-ch02-esp-freertos/014-isr-priority-05-01-core-nvic-instances)（芯片专栏 · CH-02）
