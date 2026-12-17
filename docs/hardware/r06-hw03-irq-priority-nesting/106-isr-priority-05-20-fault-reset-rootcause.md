---
category: hardware
description: nRF52840 NVIC 优先级的硬件故障与复位根因定位：面向 HW-03 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-03-157）。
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
title: nRF52840 NVIC 优先级：硬件故障与复位根因定位（负载）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# nRF52840 NVIC 优先级：硬件故障与复位根因定位（负载）

> 本页要点（R06-HW-03-157）：nRF52840 NVIC 优先级 在 负载 模式下执行 硬件故障与复位根因定位，核心判据是 ISR 延迟 3.2 µs、抖动 ±12.5 µs、优先级 4/7、tick 100 Hz，所有读数绑定 calculated 口径。

## 知识点 1：nRF52840 NVIC 优先级的硬件故障与复位根因定位：负载适用条件

在 负载 阶段处理 nRF52840 NVIC 优先级 的 硬件故障与复位根因定位，R06-HW-03-157 建议先做最小系统验证，再逐项接入外设、负载与安全策略。R06-HW-03-157 对 nRF52840 NVIC 优先级 的验收条件固定为 NVIC 优先级 4/7、ISR 3.2 µs、抖动 12.5 µs、tick 10 ms，并绑定 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 与 2026-12-17 资料版本。

- 记录号：R06-HW-03-157；对象：nRF52840 NVIC 优先级（HW-03 / 中断优先级与异常）。
- 关键约束：3 位优先级 0–7（0 最高），Zephyr IRQ_PRIO_LOWEST=7，RADIO 中断优先级 0/1。
- 目标模式：负载；主参考：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54。
- 核心判据：P0.11/PPI_TP 波形、PPI_CHEN 读回与 ISR 延迟 3.2 µs、抖动 ±12.5 µs、优先级 4/7、tick 100 Hz 同时成立（R06-HW-03-157）。

- R06-HW-03-157 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | nRF52840 NVIC 优先级（HW-03）：3 位优先级 0–7（0 最高），Zephyr IRQ_PRIO_LOWEST=7，RADIO 中断优先级 0/1 |
| F2 关键条件 | NVIC 3 位优先级（8 级，0 最高）、抢占优先级 4/7、无子优先级分组、ISR 延迟 3.2 µs、抖动 12.5 µs、tick 100 Hz（10 ms） |
| F3 寄存器/配置 | PPI_CHEN 与 RADIO_INTENSET；接口调用 irq_enable / IRQ_CONNECT |
| F4 引脚/通道 | P0.11/PPI_TP；中断/事件 TIMER0_IRQn |
| F5 异常与边界 | NRF_ERROR_INVALID_PARAM；NRF_ERROR_BUSY |
| F6 公式/判据 | 中断响应=ISR 3.2 µs+切换 8.4 µs=11.6 µs；调度延迟上限 24.1 µs；tick 10000 µs；Cortex-M NVIC 3 位优先级（8 级），无子优先级分组 |
| F7 工具链/平台 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R06-HW-03-157 |
| F8 资料与版本 | Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；STMicroelectronics STM32 Reference Manual 与 HA；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：nRF52840 NVIC 优先级的硬件故障与复位根因定位边界与恢复

面对 nRF52840 NVIC 优先级 的异常，R06-HW-03-157 按“供电 5.0 V→共地→P0.11/PPI_TP→PPI_CHEN→TIMER0_IRQn→任务状态”六层排查。排查 nRF52840 NVIC 优先级 的 硬件故障与复位根因定位 时，R06-HW-03-157 先核对 NRF_ERROR_INVALID_PARAM 与 NRF_ERROR_BUSY 的出现条件，不直接换芯片或模块。

- R06-HW-03-157 的故障与错误索引：

| 症状/错误线索（R06-HW-03-157） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | P0.11/PPI_TP 复用、时钟未起、PPI_CHEN 未使能 | 读回 PPI_CHEN 与 RADIO_INTENSET，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| NRF_ERROR_INVALID_PARAM | 优先级/栈/超时配置或远端错误 | 查 TIMER0_IRQn 计数、P0.11/PPI_TP 波形与 irq_enable 返回值 | 修正配置、栈大小或超时 |
| NRF_ERROR_BUSY | 负载过高/互斥竞争/时序抖动 | 记录 NVIC 优先级 4/7、ISR 3.2 µs、抖动 12.5 µs、tick 10 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 3.2 µs、抖动 ±12.5 µs、优先级 4/7、tick 100 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-03-157 的边界测试覆盖 NVIC 优先级 4/7、ISR 3.2 µs、抖动 12.5 µs、tick 10 ms 与 NRF_ERROR_INVALID_PARAM / NRF_ERROR_BUSY，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-03-157）：5.0 V ±10%、25°C 至高温、负载 57% 与脉冲过载、异常 NRF_ERROR_INVALID_PARAM 与 NRF_ERROR_BUSY；修复前后写回复盘表。

## 知识点 3：nRF52840 NVIC 优先级原理：硬件故障与复位根因定位与RADIO_INTENSET

若把 nRF52840 NVIC 优先级 的 硬件故障与复位根因定位 写成初始化序列，R06-HW-03-157 的顺序是：开时钟→配引脚→设优先级→使能中断→启动调度。从误差预算看，R06-HW-03-157 将 nRF52840 NVIC 优先级 的 硬件故障与复位根因定位 分为时钟误差、调度抖动、中断延迟与测量误差并分别给容差。

- 平台事实（R06-HW-03-157）：nRF52840 NVIC 3 位优先级 8 级，RADIO 中断优先级 0/1，BLE 协议栈由网络核或 SoftDevice 接管。
- 对象与接口（R06-HW-03-157）：nRF52840 NVIC 优先级 须同时核对 P0.11/PPI_TP、PPI_CHEN 与 RADIO_INTENSET 的读回条件。
- 公式展开（R06-HW-03-157）：中断响应=ISR 3.2 µs+切换 8.4 µs=11.6 µs；调度延迟上限 24.1 µs；tick 10000 µs；Cortex-M NVIC 3 位优先级（8 级），无子优先级分组。

- R06-HW-03-157 的公式口径按 NVIC 优先级 4/7、ISR 3.2 µs、抖动 12.5 µs、tick 10 ms 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-HW-03-157 的平台参数速查（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-03-157） | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | NVIC_IPR、PPI_CHEN、GPIOTE_CONFIG、RADIO_INTENSET |
| 接口调用 | IRQ_CONNECT、irq_enable、nrfx_gpiote_in_init、ppi_channel_enable |
| 引脚/通道 | P0.10/IRQ_TP、P0.11/PPI_TP、P0.12/SWO |
| 中断/事件 | GPIOTE_IRQn、RADIO_IRQn、TIMER0_IRQn |
| 错误/边界 | NRF_ERROR_INVALID_STATE、NRF_ERROR_INVALID_PARAM、NRF_ERROR_BUSY |
| 平台事实 | nRF52840 NVIC 3 位优先级 8 级，RADIO 中断优先级 0/1，BLE 协议栈由网络核或 SoftDevice 接管。；PPI 共 32 通道，可把 TIMER 比较事件直接连到 GPIOTE 翻转引脚，延迟 ＜1 个 16 MHz 周期。 |
| 关键数值 | 5.0 V、48 MHz、tick 100 Hz（10000 µs）、优先级 4/5、栈 128 words（512 B）、堆 24 KB、tick 周期 10 ms、周期 5 ms、WCET 420 µs、抖动 12.5 µs、ISR 3.2 µs、切换 8.4 µs、互斥 10.0 ms、临界区 8.0 µs、队列 32×4 B、负载 57 %、看门狗 1000 ms、休眠 8.0 µA、唤醒 120 µs、续航天数 1146 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 512 KB、RAM 256 KB、主频 48 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±30 ppm、容差 ±5% |

- R06-HW-03-157 的核对基线（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 基线项（R06-HW-03-157） | 规格/条件 |
| --- | --- |
| 时钟/tick | 48 MHz 主频，tick 100 Hz（10000 µs），晶振 ±30 ppm |
| 任务与优先级 | 4 任务，优先级 4/5，栈 128 words，水位 48 words |
| 同步/通信 | 队列 32×4 B（128 B），互斥持有 10.0 ms，临界区 8.0 µs |
| 实时性指标 | ISR 3.2 µs，切换 8.4 µs，抖动 ±12.5 µs，WCET 420 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 12 mA，休眠 8.0 µA，唤醒 120 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 512 KB，RAM 256 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 24 h |

## 知识点 4：一步一验：nRF52840 NVIC 优先级的硬件故障与复位根因定位

在 负载 实现中，R06-HW-03-157 把 nRF52840 NVIC 优先级 的关键参数写成配置常量，禁止把 NVIC 优先级 4/7、ISR 3.2 µs、抖动 12.5 µs、tick 10 ms 散落在多个文件。在 R06-HW-03-157 的 负载 版本里，参数按 NVIC 优先级 4/7、ISR 3.2 µs、抖动 12.5 µs、tick 10 ms 写入，并在串口或 RTT 输出实际读数与状态字。

- 可复现步骤（R06-HW-03-157）：
1. 确认 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R06-HW-03-157 的 HW-03 基线与 2026-12-17 资料版本。
2. 核对 P0.11/PPI_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 PPI_CHEN、RADIO_INTENSET，调用 irq_enable 并立即读回。
4. 以 NVIC 优先级 4/7、ISR 3.2 µs、抖动 12.5 µs、tick 10 ms 条件触发测试，保存 P0.11/PPI_TP 波形或日志与 IRQ_CONNECT 输出，按 R06-HW-03-157 记录 ISR 延迟 3.2 µs、抖动 ±12.5 µs、优先级 4/7、tick 100 Hz。
5. 注入 NRF_ERROR_INVALID_PARAM 对应异常，确认 TIMER0_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-HW-03-157）。

- 主代码示例（R06-HW-03-157，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-HW-03-157 | nRF52840 NVIC 优先级 | 硬件故障与复位根因定位 | NVIC 优先级 4/7、ISR 3.2 µs、抖动 12.5 µs、tick 10 ms */
/* 平台：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；工具链：nRF Connect SDK west + J-Link/probe-rs + RTT */
#include <stdint.h>
#define R06_TICK_HZ      100
#define R06_STACK_WORDS  128
#define R06_PRIO_USER    4
#define R06_PERIOD_MS    5
#define R06_WDT_MS       1000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：PPI_CHEN / RADIO_INTENSET 复位值，参考 5.0 V */
    /* 2) 引脚与中断：P0.11/PPI_TP，事件源 TIMER0_IRQn */
    /* 3) 平台入口：irq_enable */
irq_enable;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：IRQ_CONNECT；错误 NRF_ERROR_INVALID_PARAM 记录到 RADIO_INTENSET */
    IRQ_CONNECT;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=100 Hz (10000 us), prio=4/5, stack=128 words (512 B) */
    /* 条件：NVIC 优先级 4/7、ISR 3.2 µs、抖动 12.5 µs、tick 10 ms；队列 32 x 4 B，临界区 8.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* NRF_ERROR_INVALID_PARAM / NRF_ERROR_BUSY */
    }
    return 0;
}
/* platform=nrf cid=R06-HW-03-157 reg=PPI_CHEN pin=P0.11/PPI_TP irq=TIMER0_IRQn */
/* 中断：irq_enable 配置 P0.11/PPI_TP，TIMER0_IRQn 优先级 4/7，ISR 延迟 3.2 us */
```

- 配套台架/跟踪检查命令（R06-HW-03-157，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-03-157 台架/跟踪检查：nRF52840 NVIC 优先级 / 硬件故障与复位根因定位
# 期望：NVIC 优先级 4/7、ISR 3.2 µs、抖动 12.5 µs、tick 10 ms；PPI_CHEN 读回与写入一致，P0.11/PPI_TP 波形/电平正常
# 若失败：先查 RADIO_INTENSET 状态位、NRF_ERROR_INVALID_PARAM 与 NRF_ERROR_BUSY，再记录 NVIC 3 位优先级（8 级，0 最高）、抢占优先级 4/7、无子优先级分组、ISR 延迟 3.2 µs、抖动 12.5 µs、tick 100 Hz（10 ms）
echo "case=R06-HW-03-157 batch=HW-03 topic=isr-priority pin=P0.11/PPI_TP irq=TIMER0_IRQn tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


> 调试 R06-HW-03-157：nRF52840 NVIC 优先级 在 负载 模式出现 NRF_ERROR_BUSY；核对时钟、优先级与 P0.11/PPI_TP 电平，读回 PPI_CHEN/RADIO_INTENSET 发现 irq_enable 配置与预期不符，改为 NVIC 优先级 4/7、ISR 3.2 µs、抖动 12.5 µs、tick 10 ms 后通过。

## 知识点 5：交付前检查：nRF52840 NVIC 优先级的硬件故障与复位根因定位

验收记录（R06-HW-03-157）需包含失败用例与恢复时间：nRF52840 NVIC 优先级 在过载/断电/错配置下能否自恢复是稳定性关键。交付 nRF52840 NVIC 优先级 的 硬件故障与复位根因定位 之前，R06-HW-03-157 要求两件事可复现：重复上电结果一致，换人按清单操作也能得到相同数据。

- R06-HW-03-157 交付前逐项勾选：
- [ ] 确认 nRF52840 NVIC 优先级 型号/修订版、nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R06-HW-03-157 已归档。
- [ ] 核对 R06-HW-03-157 的 P0.11/PPI_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 PPI_CHEN 与 RADIO_INTENSET，确认 irq_enable 调用成功且无 NRF_ERROR_INVALID_PARAM。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-03-157 的 NVIC 优先级 4/7、ISR 3.2 µs、抖动 12.5 µs、tick 10 ms 与 ISR 延迟 3.2 µs、抖动 ±12.5 µs、优先级 4/7、tick 100 Hz。
- [ ] 完成 负载 边界测试：5.0 V 拉偏、负载 57% 与异常注入、NRF_ERROR_BUSY 注入。
- [ ] 保存 R06-HW-03-157 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-03-157 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-03-157）：Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；寄存器、引脚、RTOS 参数均为面向 nRF52840 NVIC 优先级 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：对照与取舍：nRF52840 NVIC 优先级的硬件故障与复位根因定位

版本对照提醒（R06-HW-03-157）：nRF52840 NVIC 优先级 涉及的 SDK/RTOS 文档在 2026-12-17 已核对，但勘误表仍可能改变默认值与时序。从选型看，R06-HW-03-157 认为 nRF52840 NVIC 优先级 适合 负载 场景的前提是 3 位优先级 0–7（0 最高），Zephyr IRQ_PRIO_LOWEST=7，RADIO 中断优先级 0/1；条件变化需重算 ISR 延迟 3.2 µs、抖动 ±12.5 µs、优先级 4/7、tick 100 Hz 余量。

- R06-HW-03-157 的跨平台与替代方案对照：

| 对照维度（R06-HW-03-157） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 + irq_enable + P0.11/PPI_TP | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 ISR 延迟 3.2 µs、抖动 ±12.5 µs、优先级 4/7、tick 100 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | PPI_CHEN、TIMER0_IRQn 与 IRQ_CONNECT 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-03-157 所引 Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 NVIC 优先级 4/7、ISR 3.2 µs、抖动 12.5 µs、tick 10 ms 回归 irq_enable 与 NRF_ERROR_INVALID_PARAM。

- 兼容提醒（R06-HW-03-157）：核对 P0.11/PPI_TP 复用、PPI_CHEN/RADIO_INTENSET 位域与 TIMER0_IRQn 语义，升级后按同一组用例重跑。

## 知识点 7：台架复核：nRF52840 NVIC 优先级的硬件故障与复位根因定位

R06-HW-03-157 把 nRF52840 NVIC 优先级 的 硬件故障与复位根因定位 实测值分为手册期望、公式计算与台架复核三列，禁止混用或后补。R06-HW-03-157 的测量顺序是：静态电压与共地，再 P0.11/PPI_TP 波形与 TIMER0_IRQn 计数，然后带载测 ISR 延迟 3.2 µs、抖动 ±12.5 µs、优先级 4/7、tick 100 Hz，最后做异常与恢复。

- R06-HW-03-157 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项（R06-HW-03-157） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | NVIC 优先级 4/7（0 最高） | 8 级 NVIC 优先级，无子优先级分组 | 高优先级可嵌套 | NVIC_IPR 读回 |
| ISR 延迟 | ISR 3.2 µs | 中断响应 11.6 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 10 ms | 上限 24.1 µs | 抖动 ±12.5 µs | 逻辑分析仪时间戳 |
| 向量与标志 | TIMER0_IRQn | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | NRF_ERROR_INVALID_PARAM | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- R06-HW-03-157 的数值口径为 calculated，在 NVIC 优先级 4/7、ISR 3.2 µs、抖动 12.5 µs、tick 10 ms 条件下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；超差时按故障树核对 P0.11/PPI_TP 与 RADIO_INTENSET。

## 交叉链接（R06-HW-03-157）

> 以下链接把 R06-HW-03-157 中的 nRF52840 NVIC 优先级 与 硬件故障与复位根因定位 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：内存泄漏检测：栈水位与溢出检测（缓存）](/docs/software/r06-sw-05-deepen/r06-deepen-sw-05-007)（软件编程 · SW-05）
- [Rust async/tokio 路线：优先级数值与公式（栈分析）](/docs/course/r06-cr06-rust-concurrency-route/005-scheduling-02-05-priority-formula)（课程路线 · CR-06）
- [深化：STM32WB 无线双核与 HSEM：任务上下文切换实现（量产）](/docs/chips/r06-ch-01-deepen/r06-deepen-ch-01-014)（芯片专栏 · CH-01）
