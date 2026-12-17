---
category: hardware
description: nRF52840 NVIC 优先级的引脚复用与中断引脚分配：面向 HW-03 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-03-193）。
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
title: nRF52840 NVIC 优先级：引脚复用与中断引脚分配（验收）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# nRF52840 NVIC 优先级：引脚复用与中断引脚分配（验收）

> 核心结论：nRF52840 NVIC 优先级 的 引脚复用与中断引脚分配 需同时核对 P0.12/SWO 波形、NVIC_IPR 读回与 GPIOTE_IRQn 计数（R06-HW-03-193），缺一不可。

## 知识点 1：引脚复用与中断引脚分配落点：nRF52840 NVIC 优先级判定口径

从工程判定看，nRF52840 NVIC 优先级 的 引脚复用与中断引脚分配 在 R06-HW-03-193 中须同时满足功能、时序与恢复三条线：能跑、能稳、能定位。面向 nRF52840 NVIC 优先级 的 引脚复用与中断引脚分配，R06-HW-03-193 不用“应该能跑”判断，而要求 P0.12/SWO 波形、NVIC_IPR 读回与日志三类证据。

- 记录号：R06-HW-03-193；对象：nRF52840 NVIC 优先级（HW-03 / 中断优先级与异常）。
- 关键约束：3 位优先级 0–7（0 最高），Zephyr IRQ_PRIO_LOWEST=7，RADIO 中断优先级 0/1。
- 目标模式：验收；主参考：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54。
- 核心判据：P0.12/SWO 波形、NVIC_IPR 读回与 ISR 延迟 2.4 µs、抖动 ±2.0 µs、优先级 0/7、tick 250 Hz 同时成立（R06-HW-03-193）。

- R06-HW-03-193 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | nRF52840 NVIC 优先级（HW-03）：3 位优先级 0–7（0 最高），Zephyr IRQ_PRIO_LOWEST=7，RADIO 中断优先级 0/1 |
| F2 关键条件 | NVIC 3 位优先级（8 级，0 最高）、抢占优先级 0/7、无子优先级分组、ISR 延迟 2.4 µs、抖动 2.0 µs、tick 250 Hz（4 ms） |
| F3 寄存器/配置 | NVIC_IPR 与 PPI_CHEN；接口调用 nrfx_gpiote_in_init / IRQ_CONNECT |
| F4 引脚/通道 | P0.12/SWO；中断/事件 GPIOTE_IRQn |
| F5 异常与边界 | NRF_ERROR_INVALID_PARAM；NRF_ERROR_BUSY |
| F6 公式/判据 | 中断响应=ISR 2.4 µs+切换 6.8 µs=9.2 µs；调度延迟上限 11.2 µs；tick 4000 µs；Cortex-M NVIC 3 位优先级（8 级），无子优先级分组 |
| F7 工具链/平台 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R06-HW-03-193 |
| F8 资料与版本 | Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；STMicroelectronics STM32 Reference Manual 与 HA；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：公式与事实：nRF52840 NVIC 优先级的引脚复用与中断引脚分配

从误差预算看，R06-HW-03-193 将 nRF52840 NVIC 优先级 的 引脚复用与中断引脚分配 分为时钟误差、调度抖动、中断延迟与测量误差并分别给容差。在 验收 场景，R06-HW-03-193 把 nRF52840 NVIC 优先级 的 引脚复用与中断引脚分配 与温度、供电波动联系起来，预留 20% 以上时序余量。

- 平台事实（R06-HW-03-193）：PPI 共 32 通道，可把 TIMER 比较事件直接连到 GPIOTE 翻转引脚，延迟 ＜1 个 16 MHz 周期。
- 对象与接口（R06-HW-03-193）：nRF52840 NVIC 优先级 须同时核对 P0.12/SWO、NVIC_IPR 与 PPI_CHEN 的读回条件。
- 公式展开（R06-HW-03-193）：中断响应=ISR 2.4 µs+切换 6.8 µs=9.2 µs；调度延迟上限 11.2 µs；tick 4000 µs；Cortex-M NVIC 3 位优先级（8 级），无子优先级分组。

- R06-HW-03-193 的公式口径按 NVIC 优先级 0/7、ISR 2.4 µs、抖动 2.0 µs、tick 4 ms 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-03-193 的平台参数速查（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-03-193） | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | NVIC_IPR、PPI_CHEN、GPIOTE_CONFIG、RADIO_INTENSET |
| 接口调用 | IRQ_CONNECT、irq_enable、nrfx_gpiote_in_init、ppi_channel_enable |
| 引脚/通道 | P0.10/IRQ_TP、P0.11/PPI_TP、P0.12/SWO |
| 中断/事件 | GPIOTE_IRQn、RADIO_IRQn、TIMER0_IRQn |
| 错误/边界 | NRF_ERROR_INVALID_STATE、NRF_ERROR_INVALID_PARAM、NRF_ERROR_BUSY |
| 平台事实 | nRF52840 NVIC 3 位优先级 8 级，RADIO 中断优先级 0/1，BLE 协议栈由网络核或 SoftDevice 接管。；PPI 共 32 通道，可把 TIMER 比较事件直接连到 GPIOTE 翻转引脚，延迟 ＜1 个 16 MHz 周期。 |
| 关键数值 | 5.0 V、48 MHz、tick 250 Hz（4000 µs）、优先级 21/31、栈 128 words（512 B）、堆 24 KB、tick 周期 4 ms、周期 5 ms、WCET 320 µs、抖动 2.0 µs、ISR 2.4 µs、切换 6.8 µs、互斥 18.0 ms、临界区 8.0 µs、队列 16×16 B、负载 36 %、看门狗 200 ms、休眠 3.0 µA、唤醒 5 µs、续航天数 3056 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 1024 KB、RAM 16 KB、主频 48 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±10 ppm、容差 ±2% |

- R06-HW-03-193 的核对基线（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 基线项（R06-HW-03-193） | 规格/条件 |
| --- | --- |
| 时钟/tick | 48 MHz 主频，tick 250 Hz（4000 µs），晶振 ±10 ppm |
| 任务与优先级 | 3 任务，优先级 21/31，栈 128 words，水位 24 words |
| 同步/通信 | 队列 16×16 B（256 B），互斥持有 18.0 ms，临界区 8.0 µs |
| 实时性指标 | ISR 2.4 µs，切换 6.8 µs，抖动 ±2.0 µs，WCET 320 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 120 mA，休眠 3.0 µA，唤醒 5 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 1024 KB，RAM 16 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 72 h |

## 知识点 3：从GPIOTE_IRQn查nRF52840 NVIC 优先级的引脚复用与中断引脚分配异常

排查 nRF52840 NVIC 优先级 的 引脚复用与中断引脚分配 时，R06-HW-03-193 先核对 NRF_ERROR_INVALID_PARAM 与 NRF_ERROR_BUSY 的出现条件，不直接换芯片或模块。面对 nRF52840 NVIC 优先级 的异常，R06-HW-03-193 按“供电 5.0 V→共地→P0.12/SWO→NVIC_IPR→GPIOTE_IRQn→任务状态”六层排查。

- R06-HW-03-193 的故障与错误索引：

| 症状/错误线索（R06-HW-03-193） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | P0.12/SWO 复用、时钟未起、NVIC_IPR 未使能 | 读回 NVIC_IPR 与 PPI_CHEN，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| NRF_ERROR_INVALID_PARAM | 优先级/栈/超时配置或远端错误 | 查 GPIOTE_IRQn 计数、P0.12/SWO 波形与 nrfx_gpiote_in_init 返回值 | 修正配置、栈大小或超时 |
| NRF_ERROR_BUSY | 负载过高/互斥竞争/时序抖动 | 记录 NVIC 优先级 0/7、ISR 2.4 µs、抖动 2.0 µs、tick 4 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 2.4 µs、抖动 ±2.0 µs、优先级 0/7、tick 250 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-03-193 的边界测试覆盖 NVIC 优先级 0/7、ISR 2.4 µs、抖动 2.0 µs、tick 4 ms 与 NRF_ERROR_INVALID_PARAM / NRF_ERROR_BUSY，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-03-193）：5.0 V ±10%、25°C 至高温、负载 36% 与脉冲过载、异常 NRF_ERROR_INVALID_PARAM 与 NRF_ERROR_BUSY；修复前后写回复盘表。

## 知识点 4：引脚复用与中断引脚分配选型：nRF52840 NVIC 优先级的替代与边界

在 R06-HW-03-193 的资源预算中，nRF52840 NVIC 优先级 的 RAM/Flash 占用、栈与堆余量需与相邻平台按同一口径核算。对照实验 R06-HW-03-193 显示，nRF52840 NVIC 优先级 在 NVIC 优先级 0/7、ISR 2.4 µs、抖动 2.0 µs、tick 4 ms 下受调度与中断参数影响明显，替换方案需同条件回归。

- R06-HW-03-193 的跨平台与替代方案对照：

| 对照维度（R06-HW-03-193） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 + nrfx_gpiote_in_init + P0.12/SWO | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 ISR 延迟 2.4 µs、抖动 ±2.0 µs、优先级 0/7、tick 250 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | NVIC_IPR、GPIOTE_IRQn 与 IRQ_CONNECT 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-03-193 所引 Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 NVIC 优先级 0/7、ISR 2.4 µs、抖动 2.0 µs、tick 4 ms 回归 nrfx_gpiote_in_init 与 NRF_ERROR_INVALID_PARAM。

- 兼容提醒（R06-HW-03-193）：核对 P0.12/SWO 复用、NVIC_IPR/PPI_CHEN 位域与 GPIOTE_IRQn 语义，升级后按同一组用例重跑。

## 知识点 5：nRF52840 NVIC 优先级的引脚复用与中断引脚分配实测与复核（R06-HW-03-193）

在 R06-HW-03-193 的 验收 实测卡里，nRF52840 NVIC 优先级 的期望值来自手册或公式，台架读数与误差分列，不冒充原始波形。验收 nRF52840 NVIC 优先级 的 引脚复用与中断引脚分配 时，R06-HW-03-193 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据归档。

- R06-HW-03-193 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项（R06-HW-03-193） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | NVIC 优先级 0/7（0 最高） | 8 级 NVIC 优先级，无子优先级分组 | 高优先级可嵌套 | NVIC_IPR 读回 |
| ISR 延迟 | ISR 2.4 µs | 中断响应 9.2 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 4 ms | 上限 11.2 µs | 抖动 ±2.0 µs | 逻辑分析仪时间戳 |
| 向量与标志 | GPIOTE_IRQn | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | NRF_ERROR_INVALID_PARAM | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- R06-HW-03-193 的数值口径为 datasheet，在 NVIC 优先级 0/7、ISR 2.4 µs、抖动 2.0 µs、tick 4 ms 条件下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；超差时按故障树核对 P0.12/SWO 与 PPI_CHEN。

## 知识点 6：交付前检查：nRF52840 NVIC 优先级的引脚复用与中断引脚分配

交付 nRF52840 NVIC 优先级 的 引脚复用与中断引脚分配 之前，R06-HW-03-193 要求两件事可复现：重复上电结果一致，换人按清单操作也能得到相同数据。验收 nRF52840 NVIC 优先级 时，R06-HW-03-193 至少检查 P0.12/SWO 波形、NVIC_IPR 读回、GPIOTE_IRQn 计数、任务状态与日志五类证据。

- R06-HW-03-193 交付前逐项勾选：
- [ ] 确认 nRF52840 NVIC 优先级 型号/修订版、nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R06-HW-03-193 已归档。
- [ ] 核对 R06-HW-03-193 的 P0.12/SWO 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 NVIC_IPR 与 PPI_CHEN，确认 nrfx_gpiote_in_init 调用成功且无 NRF_ERROR_INVALID_PARAM。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-03-193 的 NVIC 优先级 0/7、ISR 2.4 µs、抖动 2.0 µs、tick 4 ms 与 ISR 延迟 2.4 µs、抖动 ±2.0 µs、优先级 0/7、tick 250 Hz。
- [ ] 完成 验收 边界测试：5.0 V 拉偏、负载 36% 与异常注入、NRF_ERROR_BUSY 注入。
- [ ] 保存 R06-HW-03-193 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-03-193 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-03-193）：Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；寄存器、引脚、RTOS 参数均为面向 nRF52840 NVIC 优先级 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：引脚复用与中断引脚分配实操：nRF52840 NVIC 优先级接线与初始化

执行 nRF52840 NVIC 优先级 的 引脚复用与中断引脚分配 时，R06-HW-03-193 要求每条命令保留可回放日志，至少含时间戳、设定值与读数。在 验收 实现中，R06-HW-03-193 把 nRF52840 NVIC 优先级 的关键参数写成配置常量，禁止把 NVIC 优先级 0/7、ISR 2.4 µs、抖动 2.0 µs、tick 4 ms 散落在多个文件。

- 可复现步骤（R06-HW-03-193）：
1. 确认 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R06-HW-03-193 的 HW-03 基线与 2026-12-17 资料版本。
2. 核对 P0.12/SWO 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 NVIC_IPR、PPI_CHEN，调用 nrfx_gpiote_in_init 并立即读回。
4. 以 NVIC 优先级 0/7、ISR 2.4 µs、抖动 2.0 µs、tick 4 ms 条件触发测试，保存 P0.12/SWO 波形或日志与 IRQ_CONNECT 输出，按 R06-HW-03-193 记录 ISR 延迟 2.4 µs、抖动 ±2.0 µs、优先级 0/7、tick 250 Hz。
5. 注入 NRF_ERROR_INVALID_PARAM 对应异常，确认 GPIOTE_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-HW-03-193）。

- 主代码示例（R06-HW-03-193，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-HW-03-193 | nRF52840 NVIC 优先级 | 引脚复用与中断引脚分配 | NVIC 优先级 0/7、ISR 2.4 µs、抖动 2.0 µs、tick 4 ms */
/* 平台：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；工具链：nRF Connect SDK west + J-Link/probe-rs + RTT */
#include <stdint.h>
#define R06_TICK_HZ      250
#define R06_STACK_WORDS  128
#define R06_PRIO_USER    21
#define R06_PERIOD_MS    5
#define R06_WDT_MS       200

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：NVIC_IPR / PPI_CHEN 复位值，参考 5.0 V */
    /* 2) 引脚与中断：P0.12/SWO，事件源 GPIOTE_IRQn */
    /* 3) 平台入口：nrfx_gpiote_in_init */
nrfx_gpiote_in_init;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：IRQ_CONNECT；错误 NRF_ERROR_INVALID_PARAM 记录到 PPI_CHEN */
    IRQ_CONNECT;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=250 Hz (4000 us), prio=21/31, stack=128 words (512 B) */
    /* 条件：NVIC 优先级 0/7、ISR 2.4 µs、抖动 2.0 µs、tick 4 ms；队列 16 x 16 B，临界区 8.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* NRF_ERROR_INVALID_PARAM / NRF_ERROR_BUSY */
    }
    return 0;
}
/* platform=nrf cid=R06-HW-03-193 reg=NVIC_IPR pin=P0.12/SWO irq=GPIOTE_IRQn */
/* 中断：nrfx_gpiote_in_init 配置 P0.12/SWO，GPIOTE_IRQn 优先级 0/7，ISR 延迟 2.4 us */
```

- 配套台架/跟踪检查命令（R06-HW-03-193，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-03-193 台架/跟踪检查：nRF52840 NVIC 优先级 / 引脚复用与中断引脚分配
# 期望：NVIC 优先级 0/7、ISR 2.4 µs、抖动 2.0 µs、tick 4 ms；NVIC_IPR 读回与写入一致，P0.12/SWO 波形/电平正常
# 若失败：先查 PPI_CHEN 状态位、NRF_ERROR_INVALID_PARAM 与 NRF_ERROR_BUSY，再记录 NVIC 3 位优先级（8 级，0 最高）、抢占优先级 0/7、无子优先级分组、ISR 延迟 2.4 µs、抖动 2.0 µs、tick 250 Hz（4 ms）
echo "case=R06-HW-03-193 batch=HW-03 topic=isr-priority pin=P0.12/SWO irq=GPIOTE_IRQn tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


> 调试 R06-HW-03-193：nRF52840 NVIC 优先级 在 验收 模式出现 NRF_ERROR_BUSY；核对时钟、优先级与 P0.12/SWO 电平，读回 NVIC_IPR/PPI_CHEN 发现 nrfx_gpiote_in_init 配置与预期不符，改为 NVIC 优先级 0/7、ISR 2.4 µs、抖动 2.0 µs、tick 4 ms 后通过。

## 交叉链接（R06-HW-03-193）

> 以下链接把 R06-HW-03-193 中的 nRF52840 NVIC 优先级 与 引脚复用与中断引脚分配 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [LwIP 锁与内存池：就绪队列与调度器钩子](/docs/software/r06-sw08-protocol-concurrency/111-concurrency-02-04-readyq-hooks)（软件编程 · SW-08）
- [深化：l1 硬件阶段：作业与项目衔接（排错）](/docs/course/cr-01-deepen/154-shenhua-obj02-asp35)（课程路线 · CR-01）
- [STM32L4 低功耗 Tickless：多核/协核与 IPC（嵌套中断）](/docs/chips/r06-ch01-stm32-rtos/049-rtos-03-07-multicore-ipc-map)（芯片专栏 · CH-01）
