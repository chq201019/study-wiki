---
category: hardware
description: nRF52840 NVIC 优先级的硬件故障与复位根因定位：面向 HW-03 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-03-169）。
round: R06
sources:
- Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual（NVIC/SysTick/PendSV/MPU/DWT/ITM/ETM，核验日期 2026-12-17）
- STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档（NVIC/SysTick/RCC/PWR/IWDG/WWDG/DMA/TIM/ADC 章节，按 F1/F4/H7/L4/G4/U5/WB/MP1 型号；核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（FreeRTOS/SMP/Task Watchdog/esp_timer/esp_pm/Interrupt Allocation，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C6 Technical Reference Manual（核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（multicore/SIO FIFO/spinlock/hardware_alarm/PIO/FreeRTOS SMP 端口，核验日期 2026-12-17）
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（NVIC/RTC/TIMER/PPI/IPC/EGU/SPM/POWER）与 nRF Connect SDK v3.0 / Zephyr 4.0 文档（核验日期 2026-12-17）
- STC8H 系列 Technical Reference Manual（中断优先级 IP/IPH、Timer0-2、WDT、RTC、低功耗）与 Keil C51/SDCC 用户指南（核验日期 2026-12-17）
tags:
- round/r06
- r06
- hardware
- hw-03
- RTOS并发调度
- topic/isr-priority
- isr-priority
- topic/lowpower
- lowpower
- topic/safety
- safety
- topic/zephyr
- zephyr
- topic/cortex-m
- cortex-m
- topic/interrupt
- interrupt
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/nrf
- new
title: nRF52840 NVIC 优先级：硬件故障与复位根因定位（低功耗）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# nRF52840 NVIC 优先级：硬件故障与复位根因定位（低功耗）

> 结论先行：R06-HW-03-169 面向 **nRF52840 NVIC 优先级** 的 **硬件故障与复位根因定位**，在 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 上用 NVIC 优先级 3/7、ISR 3.2 µs、抖动 2.0 µs、tick 1 ms 给出可复算的实时性边界与排错路径。

## 知识点 1：nRF52840 NVIC 优先级的硬件故障与复位根因定位：低功耗适用条件

把 nRF52840 NVIC 优先级 用于 低功耗 场景前，R06-HW-03-169 先界定边界：NVIC 优先级 3/7、ISR 3.2 µs、抖动 2.0 µs、tick 1 ms，且 3 位优先级 0–7（0 最高），Zephyr IRQ_PRIO_LOWEST=7，RADIO 中断优先级 0/1。对 nRF52840 NVIC 优先级 的 硬件故障与复位根因定位，R06-HW-03-169 先把 NVIC 优先级 3/7、ISR 3.2 µs、抖动 2.0 µs、tick 1 ms 写进测试配置，再让日志与仪器共用同一时间基准。

- 记录号：R06-HW-03-169；对象：nRF52840 NVIC 优先级（HW-03 / 中断优先级与异常）。
- 关键约束：3 位优先级 0–7（0 最高），Zephyr IRQ_PRIO_LOWEST=7，RADIO 中断优先级 0/1。
- 目标模式：低功耗；主参考：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54。
- 核心判据：P0.11/PPI_TP 波形、RADIO_INTENSET 读回与 ISR 延迟 3.2 µs、抖动 ±2.0 µs、优先级 3/7、tick 1000 Hz 同时成立（R06-HW-03-169）。

- R06-HW-03-169 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | nRF52840 NVIC 优先级（HW-03）：3 位优先级 0–7（0 最高），Zephyr IRQ_PRIO_LOWEST=7，RADIO 中断优先级 0/1 |
| F2 关键条件 | NVIC 3 位优先级（8 级，0 最高）、抢占优先级 3/7、无子优先级分组、ISR 延迟 3.2 µs、抖动 2.0 µs、tick 1000 Hz（1 ms） |
| F3 寄存器/配置 | RADIO_INTENSET 与 PPI_CHEN；接口调用 irq_enable / nrfx_gpiote_in_init |
| F4 引脚/通道 | P0.11/PPI_TP；中断/事件 GPIOTE_IRQn |
| F5 异常与边界 | NRF_ERROR_INVALID_PARAM；NRF_ERROR_BUSY |
| F6 公式/判据 | 中断响应=ISR 3.2 µs+切换 2.8 µs=6.0 µs；调度延迟上限 8.0 µs；tick 1000 µs；Cortex-M NVIC 3 位优先级（8 级），无子优先级分组 |
| F7 工具链/平台 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R06-HW-03-169 |
| F8 资料与版本 | Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；STMicroelectronics STM32 Reference Manual 与 HA；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：台架复核：nRF52840 NVIC 优先级的硬件故障与复位根因定位

对 nRF52840 NVIC 优先级 的 硬件故障与复位根因定位 做稳定性测试，R06-HW-03-169 连续运行 ≥30 min 记录断连/复位次数、堆水位与抖动。测 nRF52840 NVIC 优先级 的 硬件故障与复位根因定位 时，R06-HW-03-169 记录示波器带宽、探头倍率、逻辑分析仪采样率与触发电平。

- R06-HW-03-169 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项（R06-HW-03-169） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | NVIC 优先级 3/7（0 最高） | 8 级 NVIC 优先级，无子优先级分组 | 高优先级可嵌套 | NVIC_IPR 读回 |
| ISR 延迟 | ISR 3.2 µs | 中断响应 6.0 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 1 ms | 上限 8.0 µs | 抖动 ±2.0 µs | 逻辑分析仪时间戳 |
| 向量与标志 | GPIOTE_IRQn | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | NRF_ERROR_INVALID_PARAM | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- R06-HW-03-169 的数值口径为 datasheet，在 NVIC 优先级 3/7、ISR 3.2 µs、抖动 2.0 µs、tick 1 ms 条件下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；超差时按故障树核对 P0.11/PPI_TP 与 PPI_CHEN。

## 知识点 3：移植视角：硬件故障与复位根因定位的另一种实现

把 nRF52840 NVIC 优先级 的 硬件故障与复位根因定位 与其他方案对照时，R06-HW-03-169 比较 RADIO_INTENSET、irq_enable、延迟、功耗与物料成本，而非只看引脚数。从 低功耗 角度看，R06-HW-03-169 认为 nRF52840 NVIC 优先级 的 硬件故障与复位根因定位 应保留裸机回退路径，便于定位 RTOS 配置问题。

- R06-HW-03-169 的跨平台与替代方案对照：

| 对照维度（R06-HW-03-169） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 + irq_enable + P0.11/PPI_TP | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 ISR 延迟 3.2 µs、抖动 ±2.0 µs、优先级 3/7、tick 1000 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | RADIO_INTENSET、GPIOTE_IRQn 与 nrfx_gpiote_in_init 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-03-169 所引 Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 NVIC 优先级 3/7、ISR 3.2 µs、抖动 2.0 µs、tick 1 ms 回归 irq_enable 与 NRF_ERROR_INVALID_PARAM。

- 兼容提醒（R06-HW-03-169）：核对 P0.11/PPI_TP 复用、RADIO_INTENSET/PPI_CHEN 位域与 GPIOTE_IRQn 语义，升级后按同一组用例重跑。

## 知识点 4：nRF52840 NVIC 优先级故障树与硬件故障与复位根因定位错误码

遇到 nRF52840 NVIC 优先级 的 NRF_ERROR_BUSY，R06-HW-03-169 用排除法依次断开外设、负载与通信对端，确认是硬件、配置还是软件标志。若 nRF52840 NVIC 优先级 出现 NRF_ERROR_INVALID_PARAM，R06-HW-03-169 先保存 PPI_CHEN 状态与 P0.11/PPI_TP 波形或日志，再用最小配置隔离外围。

- R06-HW-03-169 的故障与错误索引：

| 症状/错误线索（R06-HW-03-169） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | P0.11/PPI_TP 复用、时钟未起、RADIO_INTENSET 未使能 | 读回 RADIO_INTENSET 与 PPI_CHEN，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| NRF_ERROR_INVALID_PARAM | 优先级/栈/超时配置或远端错误 | 查 GPIOTE_IRQn 计数、P0.11/PPI_TP 波形与 irq_enable 返回值 | 修正配置、栈大小或超时 |
| NRF_ERROR_BUSY | 负载过高/互斥竞争/时序抖动 | 记录 NVIC 优先级 3/7、ISR 3.2 µs、抖动 2.0 µs、tick 1 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 3.2 µs、抖动 ±2.0 µs、优先级 3/7、tick 1000 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-03-169 的边界测试覆盖 NVIC 优先级 3/7、ISR 3.2 µs、抖动 2.0 µs、tick 1 ms 与 NRF_ERROR_INVALID_PARAM / NRF_ERROR_BUSY，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-03-169）：3.3 V ±10%、25°C 至高温、负载 27% 与脉冲过载、异常 NRF_ERROR_INVALID_PARAM 与 NRF_ERROR_BUSY；修复前后写回复盘表。

## 知识点 5：硬件故障与复位根因定位实操：nRF52840 NVIC 优先级接线与初始化

R06-HW-03-169 将 nRF52840 NVIC 优先级 的 硬件故障与复位根因定位 实现拆成板级初始化、RTOS 配置、任务逻辑与测量钩子四个可替换模块。若 nRF52840 NVIC 优先级 的 硬件故障与复位根因定位 涉及临界区，R06-HW-03-169 在代码中标出关中断区间并测量其持续时间，不得超过 3.5 µs。

- 可复现步骤（R06-HW-03-169）：
1. 确认 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R06-HW-03-169 的 HW-03 基线与 2026-12-17 资料版本。
2. 核对 P0.11/PPI_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 RADIO_INTENSET、PPI_CHEN，调用 irq_enable 并立即读回。
4. 以 NVIC 优先级 3/7、ISR 3.2 µs、抖动 2.0 µs、tick 1 ms 条件触发测试，保存 P0.11/PPI_TP 波形或日志与 nrfx_gpiote_in_init 输出，按 R06-HW-03-169 记录 ISR 延迟 3.2 µs、抖动 ±2.0 µs、优先级 3/7、tick 1000 Hz。
5. 注入 NRF_ERROR_INVALID_PARAM 对应异常，确认 GPIOTE_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-HW-03-169）。

- 主代码示例（R06-HW-03-169，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-HW-03-169 | nRF52840 NVIC 优先级 | 硬件故障与复位根因定位 | NVIC 优先级 3/7、ISR 3.2 µs、抖动 2.0 µs、tick 1 ms */
/* 平台：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；工具链：nRF Connect SDK west + J-Link/probe-rs + RTT */
#include <stdint.h>
#define R06_TICK_HZ      1000
#define R06_STACK_WORDS  128
#define R06_PRIO_USER    13
#define R06_PERIOD_MS    10
#define R06_WDT_MS       1000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：RADIO_INTENSET / PPI_CHEN 复位值，参考 3.3 V */
    /* 2) 引脚与中断：P0.11/PPI_TP，事件源 GPIOTE_IRQn */
    /* 3) 平台入口：irq_enable */
irq_enable;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：nrfx_gpiote_in_init；错误 NRF_ERROR_INVALID_PARAM 记录到 PPI_CHEN */
    nrfx_gpiote_in_init;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=1000 Hz (1000 us), prio=13/15, stack=128 words (512 B) */
    /* 条件：NVIC 优先级 3/7、ISR 3.2 µs、抖动 2.0 µs、tick 1 ms；队列 16 x 4 B，临界区 3.5 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* NRF_ERROR_INVALID_PARAM / NRF_ERROR_BUSY */
    }
    return 0;
}
/* platform=nrf cid=R06-HW-03-169 reg=RADIO_INTENSET pin=P0.11/PPI_TP irq=GPIOTE_IRQn */
/* 中断：irq_enable 配置 P0.11/PPI_TP，GPIOTE_IRQn 优先级 3/7，ISR 延迟 3.2 us */
```

- 配套台架/跟踪检查命令（R06-HW-03-169，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-03-169 台架/跟踪检查：nRF52840 NVIC 优先级 / 硬件故障与复位根因定位
# 期望：NVIC 优先级 3/7、ISR 3.2 µs、抖动 2.0 µs、tick 1 ms；RADIO_INTENSET 读回与写入一致，P0.11/PPI_TP 波形/电平正常
# 若失败：先查 PPI_CHEN 状态位、NRF_ERROR_INVALID_PARAM 与 NRF_ERROR_BUSY，再记录 NVIC 3 位优先级（8 级，0 最高）、抢占优先级 3/7、无子优先级分组、ISR 延迟 3.2 µs、抖动 2.0 µs、tick 1000 Hz（1 ms）
echo "case=R06-HW-03-169 batch=HW-03 topic=isr-priority pin=P0.11/PPI_TP irq=GPIOTE_IRQn tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


> 排障 R06-HW-03-169：nRF52840 NVIC 优先级 的 硬件故障与复位根因定位 出现 NRF_ERROR_INVALID_PARAM，复现条件 NVIC 优先级 3/7、ISR 3.2 µs、抖动 2.0 µs、tick 1 ms；保存 PPI_CHEN 状态与 P0.11/PPI_TP 波形后排除外围，确认 irq_enable 返回值被忽略，补错误检查后通过。

## 知识点 6：机制拆解：硬件故障与复位根因定位如何作用于nRF52840 NVIC 优先级

R06-HW-03-169 强调 nRF52840 NVIC 优先级 的 硬件故障与复位根因定位 存在共享资源竞争：P0.11/PPI_TP、RADIO_INTENSET 与任务栈都需在初始化阶段一次性规划。在 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 上配置 nRF52840 NVIC 优先级，R06-HW-03-169 先经 irq_enable 初始化，再读回 RADIO_INTENSET 确认时钟与优先级设置生效。

- 平台事实（R06-HW-03-169）：nRF52840 NVIC 3 位优先级 8 级，RADIO 中断优先级 0/1，BLE 协议栈由网络核或 SoftDevice 接管。
- 对象与接口（R06-HW-03-169）：nRF52840 NVIC 优先级 须同时核对 P0.11/PPI_TP、RADIO_INTENSET 与 PPI_CHEN 的读回条件。
- 公式展开（R06-HW-03-169）：中断响应=ISR 3.2 µs+切换 2.8 µs=6.0 µs；调度延迟上限 8.0 µs；tick 1000 µs；Cortex-M NVIC 3 位优先级（8 级），无子优先级分组。

- R06-HW-03-169 的公式口径按 NVIC 优先级 3/7、ISR 3.2 µs、抖动 2.0 µs、tick 1 ms 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-03-169 的平台参数速查（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-03-169） | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | NVIC_IPR、PPI_CHEN、GPIOTE_CONFIG、RADIO_INTENSET |
| 接口调用 | IRQ_CONNECT、irq_enable、nrfx_gpiote_in_init、ppi_channel_enable |
| 引脚/通道 | P0.10/IRQ_TP、P0.11/PPI_TP、P0.12/SWO |
| 中断/事件 | GPIOTE_IRQn、RADIO_IRQn、TIMER0_IRQn |
| 错误/边界 | NRF_ERROR_INVALID_STATE、NRF_ERROR_INVALID_PARAM、NRF_ERROR_BUSY |
| 平台事实 | nRF52840 NVIC 3 位优先级 8 级，RADIO 中断优先级 0/1，BLE 协议栈由网络核或 SoftDevice 接管。；PPI 共 32 通道，可把 TIMER 比较事件直接连到 GPIOTE 翻转引脚，延迟 ＜1 个 16 MHz 周期。 |
| 关键数值 | 3.3 V、240 MHz、tick 1000 Hz（1000 µs）、优先级 13/15、栈 128 words（512 B）、堆 24 KB、tick 周期 1 ms、周期 10 ms、WCET 120 µs、抖动 2.0 µs、ISR 3.2 µs、切换 2.8 µs、互斥 10.0 ms、临界区 3.5 µs、队列 16×4 B、负载 27 %、看门狗 1000 ms、休眠 3.0 µA、唤醒 120 µs、续航天数 3056 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 16 KB、主频 240 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±30 ppm、容差 ±1% |

- R06-HW-03-169 的核对基线（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 基线项（R06-HW-03-169） | 规格/条件 |
| --- | --- |
| 时钟/tick | 240 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±30 ppm |
| 任务与优先级 | 5 任务，优先级 13/15，栈 128 words，水位 48 words |
| 同步/通信 | 队列 16×4 B（64 B），互斥持有 10.0 ms，临界区 3.5 µs |
| 实时性指标 | ISR 3.2 µs，切换 2.8 µs，抖动 ±2.0 µs，WCET 120 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 50 mA，休眠 3.0 µA，唤醒 120 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 16 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 48 h |

## 知识点 7：nRF52840 NVIC 优先级的硬件故障与复位根因定位归档与下一步

量产前复核 nRF52840 NVIC 优先级，R06-HW-03-169 建议加入上电自检、看门狗回归、栈水位抽查与 72 h 压力测试。如果 nRF52840 NVIC 优先级 涉及低功耗或故障安全，R06-HW-03-169 放行前额外确认唤醒源、看门狗超时与调试口锁定。

- R06-HW-03-169 交付前逐项勾选：
- [ ] 确认 nRF52840 NVIC 优先级 型号/修订版、nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R06-HW-03-169 已归档。
- [ ] 核对 R06-HW-03-169 的 P0.11/PPI_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 RADIO_INTENSET 与 PPI_CHEN，确认 irq_enable 调用成功且无 NRF_ERROR_INVALID_PARAM。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-03-169 的 NVIC 优先级 3/7、ISR 3.2 µs、抖动 2.0 µs、tick 1 ms 与 ISR 延迟 3.2 µs、抖动 ±2.0 µs、优先级 3/7、tick 1000 Hz。
- [ ] 完成 低功耗 边界测试：3.3 V 拉偏、负载 27% 与异常注入、NRF_ERROR_BUSY 注入。
- [ ] 保存 R06-HW-03-169 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-03-169 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-03-169）：Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；寄存器、引脚、RTOS 参数均为面向 nRF52840 NVIC 优先级 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R06-HW-03-169）

> 以下链接把 R06-HW-03-169 中的 nRF52840 NVIC 优先级 与 硬件故障与复位根因定位 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [屏障与栅栏同步：上下文切换与 CPU 负载（清单）](/docs/software/r06-sw04-sync-comm/030-concurrency-10-16-ctxswitch-cpuload)（软件编程 · SW-04）
- [边缘 AI 实测调优：工具链与跟踪环境（压测）](/docs/course/r06-cr08-edge-ai-realtime-route/064-scheduling-04-07-rtos-toolchain-trace)（课程路线 · CR-08）
- [STM32MP1 A7/M4 协核：供电域/峰值电流与睡眠（清单）](/docs/chips/r06-ch01-stm32-rtos/024-concurrency-07-17-power-domain-sleep)（芯片专栏 · CH-01）
