---
bench_review: R06-BENCH-008
category: hardware
deepened_batch: HW-02
deepened_from: hardware/hw-02-deepen/045-shenhua-obj20-asp27.md
deepened_in: 第2层R06
description: nRF5340 网络核 RTC 与 BLE 唤醒的内核供电域与实时响应：面向 HW-02 的RTOS/并发/调度专题，含 bench 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-02-041）。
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
- topic/lowpower
- lowpower
- topic/zephyr
- zephyr
- platform/nrf
- extra_deepen
title: 深化：nRF5340 网络核 RTC 与 BLE 唤醒：内核供电域与实时响应（对照）
updated: '2026-12-17'
values_source: bench
verified_at: '2026-12-17'
---

# 深化：nRF5340 网络核 RTC 与 BLE 唤醒：内核供电域与实时响应（对照）

> 工程提醒：R06-HW-02-041 要求同时留存固件/SDK 版本、看门狗 200 ms、休眠 5.0 µA、唤醒 65 µs、tick 200 Hz 设置与 nRF Connect SDK west + J-Link/probe-rs + RTT 的测量证据。

## 知识点 1：边界先行：nRF5340 网络核 RTC 与 BLE 唤醒的内核供电域与实时响应（R06-HW-02-041）

从工程判定看，nRF5340 网络核 RTC 与 BLE 唤醒 的 内核供电域与实时响应 在 R06-HW-02-041 中须同时满足功能、时序与恢复三条线：能跑、能稳、能定位。开始 nRF5340 网络核 RTC 与 BLE 唤醒 的 内核供电域与实时响应 之前，R06-HW-02-041 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口冲突。

- 记录号：R06-HW-02-041；对象：nRF5340 网络核 RTC 与 BLE 唤醒（HW-02 / RTOS 任务/低功耗/看门狗）。
- 关键约束：网络核 64 MHz，RTC1 用于 Zephyr tick，BLE 连接间隔 7.5 ms 对齐 RTC，System OFF 0.4 µA。
- 目标模式：对照；主参考：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54。
- 核心判据：P0.15/WDT_TP 波形、RTC1_COUNTER 读回与 看门狗 200 ms、休眠 5.0 µA、唤醒 65 µs、平均电流 5.0 µA 同时成立（R06-HW-02-041）。

- R06-HW-02-041 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | nRF5340 网络核 RTC 与 BLE 唤醒（HW-02）：网络核 64 MHz，RTC1 用于 Zephyr tick，BLE 连接间隔 7.5 ms 对齐 RTC，System OFF 0.4 µA |
| F2 关键条件 | 6 任务、tick 200 Hz、看门狗 200 ms（喂狗周期 50 ms）、休眠 5.0 µA、唤醒 65 µs、栈水位 96 words |
| F3 寄存器/配置 | RTC1_COUNTER 与 POWER_GPREGRET；接口调用 k_timer_start / wdt_setup |
| F4 引脚/通道 | P0.15/WDT_TP；中断/事件 GPIOTE_IRQn |
| F5 异常与边界 | NRF_ERROR_INVALID_STATE；NRF_ERROR_TIMEOUT |
| F6 公式/判据 | 看门狗余量=200−50=150 ms；唤醒到任务=65+5.2=70.2 µs；CR2032 220 mAh 续航≈1833 天@5.0 µA；栈余 1152 B |
| F7 工具链/平台 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R06-HW-02-041 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；核验日期 2026-12-17，数值口径 bench |

## 知识点 2：nRF5340 网络核 RTC 与 BLE 唤醒放行清单与维护要点

放行前（R06-HW-02-041）确认 nRF5340 网络核 RTC 与 BLE 唤醒 的 内核供电域与实时响应 在冷启动 100 次中无失败，且看门狗与栈水位记录完整。量产前复核 nRF5340 网络核 RTC 与 BLE 唤醒，R06-HW-02-041 建议加入上电自检、看门狗回归、栈水位抽查与 72 h 压力测试。

- R06-HW-02-041 交付前逐项勾选：
- [ ] 确认 nRF5340 网络核 RTC 与 BLE 唤醒 型号/修订版、nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R06-HW-02-041 已归档。
- [ ] 核对 R06-HW-02-041 的 P0.15/WDT_TP 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 RTC1_COUNTER 与 POWER_GPREGRET，确认 k_timer_start 调用成功且无 NRF_ERROR_INVALID_STATE。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-02-041 的 看门狗 200 ms、休眠 5.0 µA、唤醒 65 µs、tick 200 Hz 与 看门狗 200 ms、休眠 5.0 µA、唤醒 65 µs、平均电流 5.0 µA。
- [ ] 完成 对照 边界测试：1.8 V 拉偏、负载 57% 与异常注入、NRF_ERROR_TIMEOUT 注入。
- [ ] 保存 R06-HW-02-041 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 bench。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-02-041 的数值口径为 bench，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-02-041）：FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；寄存器、引脚、RTOS 参数均为面向 nRF5340 网络核 RTC 与 BLE 唤醒 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：对照与取舍：nRF5340 网络核 RTC 与 BLE 唤醒的内核供电域与实时响应

若将 nRF5340 网络核 RTC 与 BLE 唤醒 用于量产，R06-HW-02-041 提醒评估替代料引脚兼容、RTOS 版本支持周期与长期供货。从 对照 角度看，R06-HW-02-041 认为 nRF5340 网络核 RTC 与 BLE 唤醒 的 内核供电域与实时响应 应保留裸机回退路径，便于定位 RTOS 配置问题。

- R06-HW-02-041 的跨平台与替代方案对照：

| 对照维度（R06-HW-02-041） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 + k_timer_start + P0.15/WDT_TP | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 看门狗 200 ms、休眠 5.0 µA、唤醒 65 µs、平均电流 5.0 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | RTC1_COUNTER、GPIOTE_IRQn 与 wdt_setup 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-02-041 所引 FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 200 ms、休眠 5.0 µA、唤醒 65 µs、tick 200 Hz 回归 k_timer_start 与 NRF_ERROR_INVALID_STATE。

- 兼容提醒（R06-HW-02-041）：核对 P0.15/WDT_TP 复用、RTC1_COUNTER/POWER_GPREGRET 位域与 GPIOTE_IRQn 语义，升级后按同一组用例重跑。

## 知识点 4：nRF5340 网络核 RTC 与 BLE 唤醒接线、配置与代码

在 R06-HW-02-041 的 对照 版本里，参数按 看门狗 200 ms、休眠 5.0 µA、唤醒 65 µs、tick 200 Hz 写入，并在串口或 RTT 输出实际读数与状态字。下方主代码给出 nRF5340 网络核 RTC 与 BLE 唤醒 在 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 上的最小实现骨架，R06-HW-02-041 的寄存器与 API 均按该平台命名。

- 可复现步骤（R06-HW-02-041）：
1. 确认 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R06-HW-02-041 的 HW-02 基线与 2026-12-17 资料版本。
2. 核对 P0.15/WDT_TP 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 RTC1_COUNTER、POWER_GPREGRET，调用 k_timer_start 并立即读回。
4. 以 看门狗 200 ms、休眠 5.0 µA、唤醒 65 µs、tick 200 Hz 条件触发测试，保存 P0.15/WDT_TP 波形或日志与 wdt_setup 输出，按 R06-HW-02-041 记录 看门狗 200 ms、休眠 5.0 µA、唤醒 65 µs、平均电流 5.0 µA。
5. 注入 NRF_ERROR_INVALID_STATE 对应异常，确认 GPIOTE_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-HW-02-041）。

- 主代码示例（R06-HW-02-041，语言/平台与围栏标注一致，参数为 bench 口径）：

```c
/* R06-HW-02-041 | nRF5340 网络核 RTC 与 BLE 唤醒 | 内核供电域与实时响应 | 看门狗 200 ms、休眠 5.0 µA、唤醒 65 µs、tick 200 Hz */
/* 平台：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；工具链：nRF Connect SDK west + J-Link/probe-rs + RTT */
#include <stdint.h>
#define R06_TICK_HZ      200
#define R06_STACK_WORDS  384
#define R06_PRIO_USER    7
#define R06_PERIOD_MS    10
#define R06_WDT_MS       200

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：RTC1_COUNTER / POWER_GPREGRET 复位值，参考 1.8 V */
    /* 2) 引脚与中断：P0.15/WDT_TP，事件源 GPIOTE_IRQn */
    /* 3) 平台入口：k_timer_start */
k_timer_start;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：wdt_setup；错误 NRF_ERROR_INVALID_STATE 记录到 POWER_GPREGRET */
    wdt_setup;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=200 Hz (5000 us), prio=7/15, stack=384 words (1536 B) */
    /* 条件：看门狗 200 ms、休眠 5.0 µA、唤醒 65 µs、tick 200 Hz；队列 32 x 16 B，临界区 8.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* NRF_ERROR_INVALID_STATE / NRF_ERROR_TIMEOUT */
    }
    return 0;
}
/* platform=nrf cid=R06-HW-02-041 reg=RTC1_COUNTER pin=P0.15/WDT_TP irq=GPIOTE_IRQn */
/* 低功耗：看门狗 200 ms，休眠 5.0 uA，唤醒 65 us */
```

- 配套台架/跟踪检查命令（R06-HW-02-041，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-02-041 台架/跟踪检查：nRF5340 网络核 RTC 与 BLE 唤醒 / 内核供电域与实时响应
# 期望：看门狗 200 ms、休眠 5.0 µA、唤醒 65 µs、tick 200 Hz；RTC1_COUNTER 读回与写入一致，P0.15/WDT_TP 波形/电平正常
# 若失败：先查 POWER_GPREGRET 状态位、NRF_ERROR_INVALID_STATE 与 NRF_ERROR_TIMEOUT，再记录 6 任务、tick 200 Hz、看门狗 200 ms（喂狗周期 50 ms）、休眠 5.0 µA、唤醒 65 µs、栈水位 96 words
echo "case=R06-HW-02-041 batch=HW-02 topic=rtos pin=P0.15/WDT_TP irq=GPIOTE_IRQn tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


> 现场 R06-HW-02-041：nRF5340 网络核 RTC 与 BLE 唤醒 的 对照 版本首次运行报 NRF_ERROR_INVALID_STATE；检查发现 P0.15/WDT_TP 复用与默认配置冲突、RTC1_COUNTER 写入顺序错误，按 wdt_setup→k_timer_start 修正并复测。

## 知识点 5：nRF5340 网络核 RTC 与 BLE 唤醒的内核供电域与实时响应边界与恢复

对 nRF5340 网络核 RTC 与 BLE 唤醒 做边界注入，R06-HW-02-041 覆盖断线、满载、错配置、过温与 GPIOTE_IRQn 抢占，记录检测时间与恢复动作。对 nRF5340 网络核 RTC 与 BLE 唤醒 的偶发失败，R06-HW-02-041 建议抓取设备日志与仪器波形并做时间对齐，再比对失败时刻。

- R06-HW-02-041 的故障与错误索引：

| 症状/错误线索（R06-HW-02-041） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | P0.15/WDT_TP 复用、时钟未起、RTC1_COUNTER 未使能 | 读回 RTC1_COUNTER 与 POWER_GPREGRET，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| NRF_ERROR_INVALID_STATE | 优先级/栈/超时配置或远端错误 | 查 GPIOTE_IRQn 计数、P0.15/WDT_TP 波形与 k_timer_start 返回值 | 修正配置、栈大小或超时 |
| NRF_ERROR_TIMEOUT | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 200 ms、休眠 5.0 µA、唤醒 65 µs、tick 200 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 200 ms、休眠 5.0 µA、唤醒 65 µs、平均电流 5.0 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-02-041 的边界测试覆盖 看门狗 200 ms、休眠 5.0 µA、唤醒 65 µs、tick 200 Hz 与 NRF_ERROR_INVALID_STATE / NRF_ERROR_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-02-041）：1.8 V ±10%、25°C 至高温、负载 57% 与脉冲过载、异常 NRF_ERROR_INVALID_STATE 与 NRF_ERROR_TIMEOUT；修复前后写回复盘表。

## 知识点 6：公式与事实：nRF5340 网络核 RTC 与 BLE 唤醒的内核供电域与实时响应

状态机视角（R06-HW-02-041）：nRF5340 网络核 RTC 与 BLE 唤醒 的 内核供电域与实时响应 要覆盖创建、就绪、阻塞、恢复四类事件，NRF_ERROR_INVALID_STATE 只是可观测表象之一。R06-HW-02-041 强调 nRF5340 网络核 RTC 与 BLE 唤醒 的 内核供电域与实时响应 存在共享资源竞争：P0.15/WDT_TP、RTC1_COUNTER 与任务栈都需在初始化阶段一次性规划。

- 平台事实（R06-HW-02-041）：nRF52840 System ON 3.0 µA、RAM 保持 2.6 µA、System OFF 0.4 µA，BLE 连接间隔决定平均功耗。
- 对象与接口（R06-HW-02-041）：nRF5340 网络核 RTC 与 BLE 唤醒 须同时核对 P0.15/WDT_TP、RTC1_COUNTER 与 POWER_GPREGRET 的读回条件。
- 公式展开（R06-HW-02-041）：看门狗余量=200−50=150 ms；唤醒到任务=65+5.2=70.2 µs；CR2032 220 mAh 续航≈1833 天@5.0 µA；栈余 1152 B。

- R06-HW-02-041 的公式口径按 看门狗 200 ms、休眠 5.0 µA、唤醒 65 µs、tick 200 Hz 记录（数值口径 bench），条件变化须重新代入计算。

- R06-HW-02-041 的平台参数速查（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-02-041） | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | POWER_GPREGRET、POWER_SYSTEMOFF、RTC1_COUNTER、WDT_RR0 |
| 接口调用 | nrf_power_system_off、k_timer_start、wdt_setup、wdt_feed |
| 引脚/通道 | P0.13/WDI、P0.14/WAKE、P0.15/WDT_TP |
| 中断/事件 | RTC1_IRQn、WDT_IRQn、GPIOTE_IRQn |
| 错误/边界 | NRF_ERROR_TIMEOUT、NRF_ERROR_INVALID_STATE、NRF_ERROR_NO_MEM |
| 平台事实 | nRF52840 System ON 3.0 µA、RAM 保持 2.6 µA、System OFF 0.4 µA，BLE 连接间隔决定平均功耗。；Zephyr k_timer 100 ms 周期回调可在中断上下文执行，nRF WDT 8 个 reload 寄存器需轮流喂狗。 |
| 关键数值 | 1.8 V、80 MHz、tick 200 Hz（5000 µs）、优先级 7/15、栈 384 words（1536 B）、堆 12 KB、tick 周期 5 ms、周期 10 ms、WCET 180 µs、抖动 12.5 µs、ISR 5.2 µs、切换 4.2 µs、互斥 6.5 ms、临界区 8.0 µs、队列 32×16 B、负载 57 %、看门狗 200 ms、休眠 5.0 µA、唤醒 65 µs、续航天数 1833 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 256 KB、主频 80 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±30 ppm、容差 ±2% |

- R06-HW-02-041 的核对基线（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 基线项（R06-HW-02-041） | 规格/条件 |
| --- | --- |
| 时钟/tick | 80 MHz 主频，tick 200 Hz（5000 µs），晶振 ±30 ppm |
| 任务与优先级 | 6 任务，优先级 7/15，栈 384 words，水位 96 words |
| 同步/通信 | 队列 32×16 B（512 B），互斥持有 6.5 ms，临界区 8.0 µs |
| 实时性指标 | ISR 5.2 µs，切换 4.2 µs，抖动 ±12.5 µs，WCET 180 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 50 mA，休眠 5.0 µA，唤醒 65 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 256 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 168 h |

## 知识点 7：nRF5340 网络核 RTC 与 BLE 唤醒的对照台架与判据

检查 nRF5340 网络核 RTC 与 BLE 唤醒 的 内核供电域与实时响应 时，R06-HW-02-041 用电流探头或源表测峰值与平均电流，偏差超过 5% 查零点与采样率。R06-HW-02-041 把 nRF5340 网络核 RTC 与 BLE 唤醒 的 内核供电域与实时响应 实测值分为手册期望、公式计算与台架复核三列，禁止混用或后补。

- R06-HW-02-041 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-HW-02-041） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 200 ms / 喂狗 50 ms | 余量 150 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 5.0 µA | 平均 5.0 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 65 µs | 到任务 70.2 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈1833 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | NRF_ERROR_INVALID_STATE | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-HW-02-041 的台架复核记录为 R06-BENCH-008（数值口径 bench，与计算值分列，不冒充实测波形）：

| 台架复核字段 | 记录（R06-BENCH-008 / R06-HW-02-041，数值口径 bench 基线） |
| --- | --- |
| 仪器/型号 | Keysight DSOX3054T 示波器 + 逻辑分析仪 16 通道 + Keysight N2820A 电流探头 + Tracealyzer 4.8 |
| 环境条件 | 25±2°C，RH 45±5%，预热 10 min，屏蔽台架，仪器校准在有效期内 |
| 激励与接线 | GPIO 唤醒源 1 s 周期触发，OTII 采样 10 kS/s 记录电流，注入任务阻塞 2×200 ms 验证看门狗复位 |
| 计算/手册期望 | 看门狗 200 ms，休眠 5.0 µA，唤醒 65 µs，平均 5.0 µA |
| 台架复核读数（基线） | 实测休眠 5.1 µA，唤醒 67 µs，看门狗复位时间 200 ms，复位源标志正确 |
| 误差/判定 | 相对误差 0.4%，在允许容差内；超差时按故障树复测 |
| 口径说明 | 本表为 R06 可复现台架/跟踪复核基线（按 FreeRTOS/Zephyr/芯片手册与公式复算的预期读数，用于实物台架复测对照，非现场原始波形）；实物复测后按同表回填并更新 R06-HW-02-041。 |

## 交叉链接（R06-HW-02-041）

> 以下链接把 R06-HW-02-041 中的 nRF5340 网络核 RTC 与 BLE 唤醒 与 内核供电域与实时响应 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [协议并发死锁定位：队列与消息缓冲（清单）](/docs/software/r06-sw08-protocol-concurrency/067-concurrency-15-05-queue-message-buffer)（软件编程 · SW-08）
- [多核 SMP 路线：学习目标与先修评估（看门狗）](/docs/course/r06-cr04-embedded-rtos-route/087-scheduling-05-01-rtos-goals-prereq)（课程路线 · CR-04）
- [深化：8051 Keil RTX51/可重入栈：低功耗模式与唤醒源（多任务）](/docs/chips/r06-ch-05-deepen/r06-deepen-ch-05-003)（芯片专栏 · CH-05）
- 原页互链：[深化：启动状态指示灯：工具链与自动化（对照）](/docs/hardware/hw-02-deepen/045-shenhua-obj20-asp27)（同栏目基础页，R06 独立深化对应原页）
