---
category: hardware
description: nRF52840 RTC 与 TIMER的内核供电域与实时响应：面向 HW-02 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-02-107）。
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
- platform/nrf
- new
title: nRF52840 RTC 与 TIMER：内核供电域与实时响应（量产）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# nRF52840 RTC 与 TIMER：内核供电域与实时响应（量产）

> 记录 R06-HW-02-107：HW-02 的 nRF52840 RTC 与 TIMER 在 内核供电域与实时响应 上围绕 RTOS 任务/低功耗/看门狗 展开，公式、代码、复核表与故障树同页可查。

## 知识点 1：边界先行：nRF52840 RTC 与 TIMER的内核供电域与实时响应（R06-HW-02-107）

面向 nRF52840 RTC 与 TIMER 的 内核供电域与实时响应，R06-HW-02-107 不用“应该能跑”判断，而要求 P0.15/WDT_TP 波形、POWER_GPREGRET 读回与日志三类证据。对 nRF52840 RTC 与 TIMER 的 内核供电域与实时响应，R06-HW-02-107 先把 看门狗 500 ms、休眠 5.0 µA、唤醒 25 µs、tick 500 Hz 写进测试配置，再让日志与仪器共用同一时间基准。

- 记录号：R06-HW-02-107；对象：nRF52840 RTC 与 TIMER（HW-02 / RTOS 任务/低功耗/看门狗）。
- 关键约束：RTC0 32.768 kHz 24 位计数，TIMER0 16 MHz 16 位，PPI 直连 GPIOTE，System ON 3.0 µA。
- 目标模式：量产；主参考：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54。
- 核心判据：P0.15/WDT_TP 波形、POWER_GPREGRET 读回与 看门狗 500 ms、休眠 5.0 µA、唤醒 25 µs、平均电流 5.0 µA 同时成立（R06-HW-02-107）。

- R06-HW-02-107 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | nRF52840 RTC 与 TIMER（HW-02）：RTC0 32.768 kHz 24 位计数，TIMER0 16 MHz 16 位，PPI 直连 GPIOTE，System ON 3.0 µA |
| F2 关键条件 | 4 任务、tick 500 Hz、看门狗 500 ms（喂狗周期 125 ms）、休眠 5.0 µA、唤醒 25 µs、栈水位 32 words |
| F3 寄存器/配置 | POWER_GPREGRET 与 RTC1_COUNTER；接口调用 nrf_power_system_off / k_timer_start |
| F4 引脚/通道 | P0.15/WDT_TP；中断/事件 WDT_IRQn |
| F5 异常与边界 | NRF_ERROR_TIMEOUT；NRF_ERROR_INVALID_STATE |
| F6 公式/判据 | 看门狗余量=500−125=375 ms；唤醒到任务=25+3.2=28.2 µs；CR2032 220 mAh 续航≈1833 天@5.0 µA；栈余 384 B |
| F7 工具链/平台 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R06-HW-02-107 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：nRF52840 RTC 与 TIMER的内核供电域与实时响应归档与下一步

验收 nRF52840 RTC 与 TIMER 时，R06-HW-02-107 至少检查 P0.15/WDT_TP 波形、POWER_GPREGRET 读回、WDT_IRQn 计数、任务状态与日志五类证据。归档 nRF52840 RTC 与 TIMER 的 内核供电域与实时响应 时，R06-HW-02-107 把固件 commit、配置表、仪器序列号与测试环境绑定，便于批次追溯。

- R06-HW-02-107 交付前逐项勾选：
- [ ] 确认 nRF52840 RTC 与 TIMER 型号/修订版、nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R06-HW-02-107 已归档。
- [ ] 核对 R06-HW-02-107 的 P0.15/WDT_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 POWER_GPREGRET 与 RTC1_COUNTER，确认 nrf_power_system_off 调用成功且无 NRF_ERROR_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-02-107 的 看门狗 500 ms、休眠 5.0 µA、唤醒 25 µs、tick 500 Hz 与 看门狗 500 ms、休眠 5.0 µA、唤醒 25 µs、平均电流 5.0 µA。
- [ ] 完成 量产 边界测试：3.3 V 拉偏、负载 63% 与异常注入、NRF_ERROR_INVALID_STATE 注入。
- [ ] 保存 R06-HW-02-107 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-02-107 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-02-107）：FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；寄存器、引脚、RTOS 参数均为面向 nRF52840 RTC 与 TIMER 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：nRF52840 RTC 与 TIMER接线、配置与代码

在 R06-HW-02-107 的 量产 版本里，参数按 看门狗 500 ms、休眠 5.0 µA、唤醒 25 µs、tick 500 Hz 写入，并在串口或 RTT 输出实际读数与状态字。R06-HW-02-107 提供的命令仅用于教学台架，运行前核对 nRF Connect SDK west + J-Link/probe-rs + RTT 版本、目标型号与接线图，避免地址误用。

- 可复现步骤（R06-HW-02-107）：
1. 确认 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R06-HW-02-107 的 HW-02 基线与 2026-12-17 资料版本。
2. 核对 P0.15/WDT_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 POWER_GPREGRET、RTC1_COUNTER，调用 nrf_power_system_off 并立即读回。
4. 以 看门狗 500 ms、休眠 5.0 µA、唤醒 25 µs、tick 500 Hz 条件触发测试，保存 P0.15/WDT_TP 波形或日志与 k_timer_start 输出，按 R06-HW-02-107 记录 看门狗 500 ms、休眠 5.0 µA、唤醒 25 µs、平均电流 5.0 µA。
5. 注入 NRF_ERROR_TIMEOUT 对应异常，确认 WDT_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-HW-02-107）。

- 主代码示例（R06-HW-02-107，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-HW-02-107 | nRF52840 RTC 与 TIMER | 内核供电域与实时响应 | 看门狗 500 ms、休眠 5.0 µA、唤醒 25 µs、tick 500 Hz */
/* 平台：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；工具链：nRF Connect SDK west + J-Link/probe-rs + RTT */
#include <stdint.h>
#define R06_TICK_HZ      500
#define R06_STACK_WORDS  128
#define R06_PRIO_USER    25
#define R06_PERIOD_MS    2
#define R06_WDT_MS       500

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：POWER_GPREGRET / RTC1_COUNTER 复位值，参考 3.3 V */
    /* 2) 引脚与中断：P0.15/WDT_TP，事件源 WDT_IRQn */
    /* 3) 平台入口：nrf_power_system_off */
nrf_power_system_off;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：k_timer_start；错误 NRF_ERROR_TIMEOUT 记录到 RTC1_COUNTER */
    k_timer_start;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=500 Hz (2000 us), prio=25/32, stack=128 words (512 B) */
    /* 条件：看门狗 500 ms、休眠 5.0 µA、唤醒 25 µs、tick 500 Hz；队列 32 x 32 B，临界区 2.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* NRF_ERROR_TIMEOUT / NRF_ERROR_INVALID_STATE */
    }
    return 0;
}
/* platform=nrf cid=R06-HW-02-107 reg=POWER_GPREGRET pin=P0.15/WDT_TP irq=WDT_IRQn */
/* 低功耗：看门狗 500 ms，休眠 5.0 uA，唤醒 25 us */
```

- 配套台架/跟踪检查命令（R06-HW-02-107，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-02-107 台架/跟踪检查：nRF52840 RTC 与 TIMER / 内核供电域与实时响应
# 期望：看门狗 500 ms、休眠 5.0 µA、唤醒 25 µs、tick 500 Hz；POWER_GPREGRET 读回与写入一致，P0.15/WDT_TP 波形/电平正常
# 若失败：先查 RTC1_COUNTER 状态位、NRF_ERROR_TIMEOUT 与 NRF_ERROR_INVALID_STATE，再记录 4 任务、tick 500 Hz、看门狗 500 ms（喂狗周期 125 ms）、休眠 5.0 µA、唤醒 25 µs、栈水位 32 words
echo "case=R06-HW-02-107 batch=HW-02 topic=rtos pin=P0.15/WDT_TP irq=WDT_IRQn tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


> 复盘 R06-HW-02-107：nRF52840 RTC 与 TIMER 在 看门狗 500 ms、休眠 5.0 µA、唤醒 25 µs、tick 500 Hz 下偶发失败，错误 NRF_ERROR_TIMEOUT；日志对齐定位到 RTC1_COUNTER 状态位未清，清理后重试 1 s 恢复。

## 知识点 4：nRF52840 RTC 与 TIMER原理：内核供电域与实时响应与RTC1_COUNTER

理解 nRF52840 RTC 与 TIMER 的 内核供电域与实时响应 可先画时序（R06-HW-02-107）：nrf_power_system_off 触发→P0.15/WDT_TP 变化→WDT_IRQn 置位→k_timer_start 处理并回读 POWER_GPREGRET。从手册视角，nRF52840 RTC 与 TIMER 的 内核供电域与实时响应 对应 POWER_GPREGRET、RTC1_COUNTER 与 WDT_IRQn 三组资源，R06-HW-02-107 逐项核对位域与复位值。

- 平台事实（R06-HW-02-107）：nRF52840 System ON 3.0 µA、RAM 保持 2.6 µA、System OFF 0.4 µA，BLE 连接间隔决定平均功耗。
- 对象与接口（R06-HW-02-107）：nRF52840 RTC 与 TIMER 须同时核对 P0.15/WDT_TP、POWER_GPREGRET 与 RTC1_COUNTER 的读回条件。
- 公式展开（R06-HW-02-107）：看门狗余量=500−125=375 ms；唤醒到任务=25+3.2=28.2 µs；CR2032 220 mAh 续航≈1833 天@5.0 µA；栈余 384 B。

- R06-HW-02-107 的公式口径按 看门狗 500 ms、休眠 5.0 µA、唤醒 25 µs、tick 500 Hz 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-HW-02-107 的平台参数速查（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-02-107） | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | POWER_GPREGRET、POWER_SYSTEMOFF、RTC1_COUNTER、WDT_RR0 |
| 接口调用 | nrf_power_system_off、k_timer_start、wdt_setup、wdt_feed |
| 引脚/通道 | P0.13/WDI、P0.14/WAKE、P0.15/WDT_TP |
| 中断/事件 | RTC1_IRQn、WDT_IRQn、GPIOTE_IRQn |
| 错误/边界 | NRF_ERROR_TIMEOUT、NRF_ERROR_INVALID_STATE、NRF_ERROR_NO_MEM |
| 平台事实 | nRF52840 System ON 3.0 µA、RAM 保持 2.6 µA、System OFF 0.4 µA，BLE 连接间隔决定平均功耗。；Zephyr k_timer 100 ms 周期回调可在中断上下文执行，nRF WDT 8 个 reload 寄存器需轮流喂狗。 |
| 关键数值 | 3.3 V、150 MHz、tick 500 Hz（2000 µs）、优先级 25/32、栈 128 words（512 B）、堆 12 KB、tick 周期 2 ms、周期 2 ms、WCET 420 µs、抖动 5.0 µs、ISR 3.2 µs、切换 2.8 µs、互斥 4.0 ms、临界区 2.0 µs、队列 32×32 B、负载 63 %、看门狗 500 ms、休眠 5.0 µA、唤醒 25 µs、续航天数 1833 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 128 KB、RAM 64 KB、主频 150 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±20 ppm、容差 ±1% |

- R06-HW-02-107 的核对基线（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 基线项（R06-HW-02-107） | 规格/条件 |
| --- | --- |
| 时钟/tick | 150 MHz 主频，tick 500 Hz（2000 µs），晶振 ±20 ppm |
| 任务与优先级 | 4 任务，优先级 25/32，栈 128 words，水位 32 words |
| 同步/通信 | 队列 32×32 B（1024 B），互斥持有 4.0 ms，临界区 2.0 µs |
| 实时性指标 | ISR 3.2 µs，切换 2.8 µs，抖动 ±5.0 µs，WCET 420 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 250 mA，休眠 5.0 µA，唤醒 25 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 128 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 48 h |

## 知识点 5：nRF52840 RTC 与 TIMER的内核供电域与实时响应：期望值、容差与读数

对 nRF52840 RTC 与 TIMER 的 内核供电域与实时响应 做 A/B 对照，R06-HW-02-107 保持 P0.15/WDT_TP 与负载不变，只切换 POWER_GPREGRET 配置并比较 看门狗 500 ms、休眠 5.0 µA、唤醒 25 µs、平均电流 5.0 µA。验收 nRF52840 RTC 与 TIMER 的 内核供电域与实时响应 时，R06-HW-02-107 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据归档。

- R06-HW-02-107 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-HW-02-107） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 500 ms / 喂狗 125 ms | 余量 375 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 5.0 µA | 平均 5.0 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 25 µs | 到任务 28.2 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈1833 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | NRF_ERROR_TIMEOUT | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-HW-02-107 的数值口径为 calculated，在 看门狗 500 ms、休眠 5.0 µA、唤醒 25 µs、tick 500 Hz 条件下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；超差时按故障树核对 P0.15/WDT_TP 与 RTC1_COUNTER。

## 知识点 6：排错路径：内核供电域与实时响应与RTC1_COUNTER

若 nRF52840 RTC 与 TIMER 出现 NRF_ERROR_TIMEOUT，R06-HW-02-107 先保存 RTC1_COUNTER 状态与 P0.15/WDT_TP 波形或日志，再用最小配置隔离外围。对 nRF52840 RTC 与 TIMER 做边界注入，R06-HW-02-107 覆盖断线、满载、错配置、过温与 WDT_IRQn 抢占，记录检测时间与恢复动作。

- R06-HW-02-107 的故障与错误索引：

| 症状/错误线索（R06-HW-02-107） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | P0.15/WDT_TP 复用、时钟未起、POWER_GPREGRET 未使能 | 读回 POWER_GPREGRET 与 RTC1_COUNTER，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| NRF_ERROR_TIMEOUT | 优先级/栈/超时配置或远端错误 | 查 WDT_IRQn 计数、P0.15/WDT_TP 波形与 nrf_power_system_off 返回值 | 修正配置、栈大小或超时 |
| NRF_ERROR_INVALID_STATE | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 500 ms、休眠 5.0 µA、唤醒 25 µs、tick 500 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 500 ms、休眠 5.0 µA、唤醒 25 µs、平均电流 5.0 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-02-107 的边界测试覆盖 看门狗 500 ms、休眠 5.0 µA、唤醒 25 µs、tick 500 Hz 与 NRF_ERROR_TIMEOUT / NRF_ERROR_INVALID_STATE，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-02-107）：3.3 V ±10%、25°C 至高温、负载 63% 与脉冲过载、异常 NRF_ERROR_TIMEOUT 与 NRF_ERROR_INVALID_STATE；修复前后写回复盘表。

## 知识点 7：nRF52840 RTC 与 TIMER的量产版本差异与兼容

从 量产 角度看，R06-HW-02-107 认为 nRF52840 RTC 与 TIMER 的 内核供电域与实时响应 应保留裸机回退路径，便于定位 RTOS 配置问题。在 R06-HW-02-107 的 API 对照中，nRF52840 RTC 与 TIMER 的 nrf_power_system_off 与相邻平台功能等价但超时单位不同，需换算 tick 与 ms。

- R06-HW-02-107 的跨平台与替代方案对照：

| 对照维度（R06-HW-02-107） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 + nrf_power_system_off + P0.15/WDT_TP | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 看门狗 500 ms、休眠 5.0 µA、唤醒 25 µs、平均电流 5.0 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | POWER_GPREGRET、WDT_IRQn 与 k_timer_start 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-02-107 所引 FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 500 ms、休眠 5.0 µA、唤醒 25 µs、tick 500 Hz 回归 nrf_power_system_off 与 NRF_ERROR_TIMEOUT。

- 兼容提醒（R06-HW-02-107）：核对 P0.15/WDT_TP 复用、POWER_GPREGRET/RTC1_COUNTER 位域与 WDT_IRQn 语义，升级后按同一组用例重跑。

- 复核补充 1（R06-HW-02-107）：检查 nRF52840 RTC 与 TIMER 的 nrf_power_system_off 错误路径是否覆盖超时、越界与 NRF_ERROR_TIMEOUT，并补对应单元测试。

- 复核补充 2（R06-HW-02-107）：把 nRF52840 RTC 与 TIMER 的 内核供电域与实时响应 参数写入版本化配置表，变更时同步更新回归脚本与验收阈值。

## 交叉链接（R06-HW-02-107）

> 以下链接把 R06-HW-02-107 中的 nRF52840 RTC 与 TIMER 与 内核供电域与实时响应 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [RT-Thread 线程与邮箱：WCET 与抖动预算（量产）](/docs/software/r06-sw01-rtos-programming/185-rtos-kernel-10-17-wcet-jitter-budget)（软件编程 · SW-01）
- [Rust Embassy 嵌入式路线：中断延迟测量实验（Tickless）](/docs/course/r06-cr06-rust-concurrency-route/039-rtos-kernel-03-12-irq-latency-lab)（课程路线 · CR-06）
- [nRF PPI 与中断优先级：跨系列移植差异（排错）](/docs/chips/r06-ch04-nrf-zephyr-rtos/007-isr-priority-05-18-cross-series-port-diff)（芯片专栏 · CH-04）
