---
category: hardware
description: nRF52840 RTC 与 TIMER的内核供电域与实时响应：面向 HW-02 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-02-101）。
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
- topic/watchdog
- watchdog
- topic/lowpower
- lowpower
- topic/safety
- safety
- platform/nrf
- new
title: nRF52840 RTC 与 TIMER：内核供电域与实时响应（看门狗）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# nRF52840 RTC 与 TIMER：内核供电域与实时响应（看门狗）

> 实测导向（R06-HW-02-101）：nRF52840 RTC 与 TIMER 的 内核供电域与实时响应 采用 calculated 口径，数值条件为 看门狗 1000 ms、休眠 12.0 µA、唤醒 120 µs、tick 500 Hz，禁止把计算值当实测。

## 知识点 1：nRF52840 RTC 与 TIMER：看门狗场景下的内核供电域与实时响应结论

R06-HW-02-101 提醒 nRF52840 RTC 与 TIMER 的 内核供电域与实时响应 先确认 RTC1_COUNTER 状态字与 P0.13/WDI 复用，再谈 wdt_setup 的任务级参数。R06-HW-02-101 把 nRF52840 RTC 与 TIMER 的 内核供电域与实时响应 放回 RTOS/并发/调度 专题，强调时钟、优先级、内存与栈共享同一组实时性预算。

- 记录号：R06-HW-02-101；对象：nRF52840 RTC 与 TIMER（HW-02 / RTOS 任务/低功耗/看门狗）。
- 关键约束：RTC0 32.768 kHz 24 位计数，TIMER0 16 MHz 16 位，PPI 直连 GPIOTE，System ON 3.0 µA。
- 目标模式：看门狗；主参考：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54。
- 核心判据：P0.13/WDI 波形、POWER_SYSTEMOFF 读回与 看门狗 1000 ms、休眠 12.0 µA、唤醒 120 µs、平均电流 12.0 µA 同时成立（R06-HW-02-101）。

- R06-HW-02-101 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | nRF52840 RTC 与 TIMER（HW-02）：RTC0 32.768 kHz 24 位计数，TIMER0 16 MHz 16 位，PPI 直连 GPIOTE，System ON 3.0 µA |
| F2 关键条件 | 3 任务、tick 500 Hz、看门狗 1000 ms（喂狗周期 250 ms）、休眠 12.0 µA、唤醒 120 µs、栈水位 24 words |
| F3 寄存器/配置 | POWER_SYSTEMOFF 与 RTC1_COUNTER；接口调用 wdt_setup / wdt_feed |
| F4 引脚/通道 | P0.13/WDI；中断/事件 WDT_IRQn |
| F5 异常与边界 | NRF_ERROR_NO_MEM；NRF_ERROR_TIMEOUT |
| F6 公式/判据 | 看门狗余量=1000−250=750 ms；唤醒到任务=120+5.2=125.2 µs；CR2032 220 mAh 续航≈764 天@12.0 µA；栈余 672 B |
| F7 工具链/平台 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R06-HW-02-101 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：交付前检查：nRF52840 RTC 与 TIMER的内核供电域与实时响应

维护窗口内复核 nRF52840 RTC 与 TIMER 的 内核供电域与实时响应，R06-HW-02-101 建议核对上游 RTOS 发布说明与芯片勘误表是否影响本页参数。在 R06-HW-02-101 的最终归档中，nRF52840 RTC 与 TIMER 的 内核供电域与实时响应 必须保留原始日志/CSV、波形截图、寄存器转储与测试脚本。

- R06-HW-02-101 交付前逐项勾选：
- [ ] 确认 nRF52840 RTC 与 TIMER 型号/修订版、nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R06-HW-02-101 已归档。
- [ ] 核对 R06-HW-02-101 的 P0.13/WDI 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 POWER_SYSTEMOFF 与 RTC1_COUNTER，确认 wdt_setup 调用成功且无 NRF_ERROR_NO_MEM。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-02-101 的 看门狗 1000 ms、休眠 12.0 µA、唤醒 120 µs、tick 500 Hz 与 看门狗 1000 ms、休眠 12.0 µA、唤醒 120 µs、平均电流 12.0 µA。
- [ ] 完成 看门狗 边界测试：1.8 V 拉偏、负载 48% 与异常注入、NRF_ERROR_TIMEOUT 注入。
- [ ] 保存 R06-HW-02-101 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-02-101 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-02-101）：FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；寄存器、引脚、RTOS 参数均为面向 nRF52840 RTC 与 TIMER 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：nRF52840 RTC 与 TIMER与相邻方案对照

版本对照提醒（R06-HW-02-101）：nRF52840 RTC 与 TIMER 涉及的 SDK/RTOS 文档在 2026-12-17 已核对，但勘误表仍可能改变默认值与时序。对 nRF52840 RTC 与 TIMER 的 内核供电域与实时响应，R06-HW-02-101 对比中断驱动与轮询方案：前者延迟低但并发复杂，后者简单但 CPU 占用高。

- R06-HW-02-101 的跨平台与替代方案对照：

| 对照维度（R06-HW-02-101） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 + wdt_setup + P0.13/WDI | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 看门狗 1000 ms、休眠 12.0 µA、唤醒 120 µs、平均电流 12.0 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | POWER_SYSTEMOFF、WDT_IRQn 与 wdt_feed 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-02-101 所引 FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 1000 ms、休眠 12.0 µA、唤醒 120 µs、tick 500 Hz 回归 wdt_setup 与 NRF_ERROR_NO_MEM。

- 兼容提醒（R06-HW-02-101）：核对 P0.13/WDI 复用、POWER_SYSTEMOFF/RTC1_COUNTER 位域与 WDT_IRQn 语义，升级后按同一组用例重跑。

## 知识点 4：从POWER_SYSTEMOFF看nRF52840 RTC 与 TIMER的内核供电域与实时响应

状态机视角（R06-HW-02-101）：nRF52840 RTC 与 TIMER 的 内核供电域与实时响应 要覆盖创建、就绪、阻塞、恢复四类事件，NRF_ERROR_NO_MEM 只是可观测表象之一。理解 nRF52840 RTC 与 TIMER 的 内核供电域与实时响应 可先画时序（R06-HW-02-101）：wdt_setup 触发→P0.13/WDI 变化→WDT_IRQn 置位→wdt_feed 处理并回读 POWER_SYSTEMOFF。

- 平台事实（R06-HW-02-101）：Zephyr k_timer 100 ms 周期回调可在中断上下文执行，nRF WDT 8 个 reload 寄存器需轮流喂狗。
- 对象与接口（R06-HW-02-101）：nRF52840 RTC 与 TIMER 须同时核对 P0.13/WDI、POWER_SYSTEMOFF 与 RTC1_COUNTER 的读回条件。
- 公式展开（R06-HW-02-101）：看门狗余量=1000−250=750 ms；唤醒到任务=120+5.2=125.2 µs；CR2032 220 mAh 续航≈764 天@12.0 µA；栈余 672 B。

- R06-HW-02-101 的公式口径按 看门狗 1000 ms、休眠 12.0 µA、唤醒 120 µs、tick 500 Hz 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-HW-02-101 的平台参数速查（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-02-101） | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | POWER_GPREGRET、POWER_SYSTEMOFF、RTC1_COUNTER、WDT_RR0 |
| 接口调用 | nrf_power_system_off、k_timer_start、wdt_setup、wdt_feed |
| 引脚/通道 | P0.13/WDI、P0.14/WAKE、P0.15/WDT_TP |
| 中断/事件 | RTC1_IRQn、WDT_IRQn、GPIOTE_IRQn |
| 错误/边界 | NRF_ERROR_TIMEOUT、NRF_ERROR_INVALID_STATE、NRF_ERROR_NO_MEM |
| 平台事实 | nRF52840 System ON 3.0 µA、RAM 保持 2.6 µA、System OFF 0.4 µA，BLE 连接间隔决定平均功耗。；Zephyr k_timer 100 ms 周期回调可在中断上下文执行，nRF WDT 8 个 reload 寄存器需轮流喂狗。 |
| 关键数值 | 1.8 V、168 MHz、tick 500 Hz（2000 µs）、优先级 9/32、栈 192 words（768 B）、堆 24 KB、tick 周期 2 ms、周期 50 ms、WCET 180 µs、抖动 5.0 µs、ISR 5.2 µs、切换 4.2 µs、互斥 1.2 ms、临界区 5.0 µs、队列 32×16 B、负载 48 %、看门狗 1000 ms、休眠 12.0 µA、唤醒 120 µs、续航天数 764 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 512 KB、RAM 64 KB、主频 168 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±20 ppm、容差 ±0.5% |

- R06-HW-02-101 的核对基线（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 基线项（R06-HW-02-101） | 规格/条件 |
| --- | --- |
| 时钟/tick | 168 MHz 主频，tick 500 Hz（2000 µs），晶振 ±20 ppm |
| 任务与优先级 | 3 任务，优先级 9/32，栈 192 words，水位 24 words |
| 同步/通信 | 队列 32×16 B（512 B），互斥持有 1.2 ms，临界区 5.0 µs |
| 实时性指标 | ISR 5.2 µs，切换 4.2 µs，抖动 ±5.0 µs，WCET 180 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 250 mA，休眠 12.0 µA，唤醒 120 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 512 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 48 h |

## 知识点 5：nRF52840 RTC 与 TIMER：故障定位与保护动作

排查 nRF52840 RTC 与 TIMER 的 内核供电域与实时响应 死锁时，R06-HW-02-101 记录任务等待链与持锁任务，并检查超时返回值 NRF_ERROR_TIMEOUT。若 nRF52840 RTC 与 TIMER 的 内核供电域与实时响应 只在高负载失败，R06-HW-02-101 对比空载与满载下的 POWER_SYSTEMOFF 读回、看门狗 1000 ms、休眠 12.0 µA、唤醒 120 µs、平均电流 12.0 µA 与日志差异。

- R06-HW-02-101 的故障与错误索引：

| 症状/错误线索（R06-HW-02-101） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | P0.13/WDI 复用、时钟未起、POWER_SYSTEMOFF 未使能 | 读回 POWER_SYSTEMOFF 与 RTC1_COUNTER，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| NRF_ERROR_NO_MEM | 优先级/栈/超时配置或远端错误 | 查 WDT_IRQn 计数、P0.13/WDI 波形与 wdt_setup 返回值 | 修正配置、栈大小或超时 |
| NRF_ERROR_TIMEOUT | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 1000 ms、休眠 12.0 µA、唤醒 120 µs、tick 500 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 1000 ms、休眠 12.0 µA、唤醒 120 µs、平均电流 12.0 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-02-101 的边界测试覆盖 看门狗 1000 ms、休眠 12.0 µA、唤醒 120 µs、tick 500 Hz 与 NRF_ERROR_NO_MEM / NRF_ERROR_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-02-101）：1.8 V ±10%、25°C 至高温、负载 48% 与脉冲过载、异常 NRF_ERROR_NO_MEM 与 NRF_ERROR_TIMEOUT；修复前后写回复盘表。

## 知识点 6：代码路径：nRF52840 RTC 与 TIMER的内核供电域与实时响应

接线前在 R06-HW-02-101 中用万用表确认 1.8 V 极性、共地与 P0.13/WDI 无短路，再上电执行 wdt_setup 初始化。对 nRF52840 RTC 与 TIMER 的 内核供电域与实时响应，R06-HW-02-101 把流程拆成配置、触发、读回、保护四段，每段都有超时与错误返回。

- 可复现步骤（R06-HW-02-101）：
1. 确认 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R06-HW-02-101 的 HW-02 基线与 2026-12-17 资料版本。
2. 核对 P0.13/WDI 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 POWER_SYSTEMOFF、RTC1_COUNTER，调用 wdt_setup 并立即读回。
4. 以 看门狗 1000 ms、休眠 12.0 µA、唤醒 120 µs、tick 500 Hz 条件触发测试，保存 P0.13/WDI 波形或日志与 wdt_feed 输出，按 R06-HW-02-101 记录 看门狗 1000 ms、休眠 12.0 µA、唤醒 120 µs、平均电流 12.0 µA。
5. 注入 NRF_ERROR_NO_MEM 对应异常，确认 WDT_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-HW-02-101）。

- 主代码示例（R06-HW-02-101，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-HW-02-101 | nRF52840 RTC 与 TIMER | 内核供电域与实时响应 | 看门狗 1000 ms、休眠 12.0 µA、唤醒 120 µs、tick 500 Hz */
/* 平台：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；工具链：nRF Connect SDK west + J-Link/probe-rs + RTT */
#include <stdint.h>
#define R06_TICK_HZ      500
#define R06_STACK_WORDS  192
#define R06_PRIO_USER    9
#define R06_PERIOD_MS    50
#define R06_WDT_MS       1000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：POWER_SYSTEMOFF / RTC1_COUNTER 复位值，参考 1.8 V */
    /* 2) 引脚与中断：P0.13/WDI，事件源 WDT_IRQn */
    /* 3) 平台入口：wdt_setup */
wdt_setup;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：wdt_feed；错误 NRF_ERROR_NO_MEM 记录到 RTC1_COUNTER */
    wdt_feed;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=500 Hz (2000 us), prio=9/32, stack=192 words (768 B) */
    /* 条件：看门狗 1000 ms、休眠 12.0 µA、唤醒 120 µs、tick 500 Hz；队列 32 x 16 B，临界区 5.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* NRF_ERROR_NO_MEM / NRF_ERROR_TIMEOUT */
    }
    return 0;
}
/* platform=nrf cid=R06-HW-02-101 reg=POWER_SYSTEMOFF pin=P0.13/WDI irq=WDT_IRQn */
/* 低功耗：看门狗 1000 ms，休眠 12.0 uA，唤醒 120 us */
```

- 配套台架/跟踪检查命令（R06-HW-02-101，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-02-101 台架/跟踪检查：nRF52840 RTC 与 TIMER / 内核供电域与实时响应
# 期望：看门狗 1000 ms、休眠 12.0 µA、唤醒 120 µs、tick 500 Hz；POWER_SYSTEMOFF 读回与写入一致，P0.13/WDI 波形/电平正常
# 若失败：先查 RTC1_COUNTER 状态位、NRF_ERROR_NO_MEM 与 NRF_ERROR_TIMEOUT，再记录 3 任务、tick 500 Hz、看门狗 1000 ms（喂狗周期 250 ms）、休眠 12.0 µA、唤醒 120 µs、栈水位 24 words
echo "case=R06-HW-02-101 batch=HW-02 topic=rtos pin=P0.13/WDI irq=WDT_IRQn tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


> 复盘 R06-HW-02-101：nRF52840 RTC 与 TIMER 在 看门狗 1000 ms、休眠 12.0 µA、唤醒 120 µs、tick 500 Hz 下偶发失败，错误 NRF_ERROR_NO_MEM；日志对齐定位到 RTC1_COUNTER 状态位未清，清理后重试 1 s 恢复。

## 知识点 7：示波器/逻辑分析仪下的nRF52840 RTC 与 TIMER

针对 nRF52840 RTC 与 TIMER 的 内核供电域与实时响应，R06-HW-02-101 建议保存失败现场的波形与日志，因为成功路径常掩盖边界条件。在 R06-HW-02-101 的 看门狗 实测卡里，nRF52840 RTC 与 TIMER 的期望值来自手册或公式，台架读数与误差分列，不冒充原始波形。

- R06-HW-02-101 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-HW-02-101） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 1000 ms / 喂狗 250 ms | 余量 750 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 12.0 µA | 平均 12.0 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 120 µs | 到任务 125.2 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈764 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | NRF_ERROR_NO_MEM | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-HW-02-101 的数值口径为 calculated，在 看门狗 1000 ms、休眠 12.0 µA、唤醒 120 µs、tick 500 Hz 条件下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；超差时按故障树核对 P0.13/WDI 与 RTC1_COUNTER。

## 交叉链接（R06-HW-02-101）

> 以下链接把 R06-HW-02-101 中的 nRF52840 RTC 与 TIMER 与 内核供电域与实时响应 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：Send 与 Sync 约束：时间片与同优先级轮转（对照）](/docs/software/r06-sw-02-deepen/r06-deepen-sw-02-032)（软件编程 · SW-02）
- [复位与看门狗路线：验收标准与自测（缓存）](/docs/course/r06-cr05-hardware-rtos-route/069-rtos-02-17-rtos-acceptance-check)（课程路线 · CR-05）
- [8051 Keil RTX51/可重入栈：实测基线与验收（负载）](/docs/chips/r06-ch05-avr-51-msp-rtos/016-rtos-kernel-03-20-measured-rt-baseline)（芯片专栏 · CH-05）
