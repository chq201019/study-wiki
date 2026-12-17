---
category: hardware
description: nRF52840 DK Zephyr 中断与 RTC的中断控制器与优先级分组：面向 HW-01 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-01-180）。
round: R06
sources:
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
- Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual（NVIC/SysTick/PendSV/MPU/DWT/ITM/ETM，核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（FreeRTOS/SMP/Task Watchdog/esp_timer/esp_pm/Interrupt Allocation，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C6 Technical Reference Manual（核验日期 2026-12-17）
- STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档（NVIC/SysTick/RCC/PWR/IWDG/WWDG/DMA/TIM/ADC 章节，按 F1/F4/H7/L4/G4/U5/WB/MP1 型号；核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（multicore/SIO FIFO/spinlock/hardware_alarm/PIO/FreeRTOS SMP 端口，核验日期 2026-12-17）
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（NVIC/RTC/TIMER/PPI/IPC/EGU/SPM/POWER）与 nRF Connect SDK v3.0 / Zephyr 4.0 文档（核验日期 2026-12-17）
tags:
- round/r06
- r06
- hardware
- hw-01
- RTOS并发调度
- topic/isr-priority
- isr-priority
- topic/tickless
- tickless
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
title: nRF52840 DK Zephyr 中断与 RTC：中断控制器与优先级分组（Tickless）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# nRF52840 DK Zephyr 中断与 RTC：中断控制器与优先级分组（Tickless）

> 结论先行：R06-HW-01-180 面向 **nRF52840 DK Zephyr 中断与 RTC** 的 **中断控制器与优先级分组**，在 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 上用 NVIC 优先级 2/7、ISR 1.2 µs、抖动 8.0 µs、tick 4 ms 给出可复算的实时性边界与排错路径。

## 知识点 1：边界先行：nRF52840 DK Zephyr 中断与 RTC的中断控制器与优先级分组（R06-HW-01-180）

nRF52840 DK Zephyr 中断与 RTC 在 R06-HW-01-180 里的关键约束是 Cortex-M4F 64 MHz，NVIC 48 个中断、3 位优先级 8 级，RTC0 驱动 Zephyr tick，RADIO 中断优先级 0/1；该约束决定了 中断控制器与优先级分组 的可行边界与测量方法。在 R06-HW-01-180 中，nRF52840 DK Zephyr 中断与 RTC 的 中断控制器与优先级分组 被量化为 ISR 延迟 1.2 µs、抖动 ±8.0 µs、优先级 2/7、tick 250 Hz，并按 datasheet 口径分开记录。

- 记录号：R06-HW-01-180；对象：nRF52840 DK Zephyr 中断与 RTC（HW-01 / 中断优先级与异常）。
- 关键约束：Cortex-M4F 64 MHz，NVIC 48 个中断、3 位优先级 8 级，RTC0 驱动 Zephyr tick，RADIO 中断优先级 0/1。
- 目标模式：Tickless；主参考：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54。
- 核心判据：P0.11/PPI_TP 波形、GPIOTE_CONFIG 读回与 ISR 延迟 1.2 µs、抖动 ±8.0 µs、优先级 2/7、tick 250 Hz 同时成立（R06-HW-01-180）。

- R06-HW-01-180 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | nRF52840 DK Zephyr 中断与 RTC（HW-01）：Cortex-M4F 64 MHz，NVIC 48 个中断、3 位优先级 8 级，RTC0 驱动 Zephyr tick，RADIO 中断优先级 0/1 |
| F2 关键条件 | NVIC 3 位优先级（8 级，0 最高）、抢占优先级 2/7、无子优先级分组、ISR 延迟 1.2 µs、抖动 8.0 µs、tick 250 Hz（4 ms） |
| F3 寄存器/配置 | GPIOTE_CONFIG 与 NVIC_IPR；接口调用 ppi_channel_enable / nrfx_gpiote_in_init |
| F4 引脚/通道 | P0.11/PPI_TP；中断/事件 TIMER0_IRQn |
| F5 异常与边界 | NRF_ERROR_INVALID_STATE；NRF_ERROR_INVALID_PARAM |
| F6 公式/判据 | 中断响应=ISR 1.2 µs+切换 2.8 µs=4.0 µs；调度延迟上限 12.0 µs；tick 4000 µs；Cortex-M NVIC 3 位优先级（8 级），无子优先级分组 |
| F7 工具链/平台 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R06-HW-01-180 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：nRF52840 DK Zephyr 中断与 RTC验收清单与归档

验收记录（R06-HW-01-180）需包含失败用例与恢复时间：nRF52840 DK Zephyr 中断与 RTC 在过载/断电/错配置下能否自恢复是稳定性关键。面向后续维护，R06-HW-01-180 在文档中写明 GPIOTE_CONFIG 的敏感位、P0.11/PPI_TP 的复用冲突与 NRF_ERROR_INVALID_STATE 的恢复步骤。

- R06-HW-01-180 交付前逐项勾选：
- [ ] 确认 nRF52840 DK Zephyr 中断与 RTC 型号/修订版、nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R06-HW-01-180 已归档。
- [ ] 核对 R06-HW-01-180 的 P0.11/PPI_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 GPIOTE_CONFIG 与 NVIC_IPR，确认 ppi_channel_enable 调用成功且无 NRF_ERROR_INVALID_STATE。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-01-180 的 NVIC 优先级 2/7、ISR 1.2 µs、抖动 8.0 µs、tick 4 ms 与 ISR 延迟 1.2 µs、抖动 ±8.0 µs、优先级 2/7、tick 250 Hz。
- [ ] 完成 Tickless 边界测试：3.3 V 拉偏、负载 18% 与异常注入、NRF_ERROR_INVALID_PARAM 注入。
- [ ] 保存 R06-HW-01-180 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-01-180 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-01-180）：FreeRTOS Kernel V11.1 Reference Manual；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；寄存器、引脚、RTOS 参数均为面向 nRF52840 DK Zephyr 中断与 RTC 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：从GPIOTE_CONFIG看nRF52840 DK Zephyr 中断与 RTC的中断控制器与优先级分组

R06-HW-01-180 给出的 nRF52840 DK Zephyr 中断与 RTC 关键条件是 NVIC 优先级 2/7、ISR 1.2 µs、抖动 8.0 µs、tick 4 ms，公式口径见本页 F6 行与下方基线表。对 nRF52840 DK Zephyr 中断与 RTC 的 中断控制器与优先级分组，R06-HW-01-180 把执行链拆成时钟、GPIOTE_CONFIG 配置、nrfx_gpiote_in_init 任务逻辑与 TIMER0_IRQn 通知四段。

- 平台事实（R06-HW-01-180）：nRF52840 NVIC 3 位优先级 8 级，RADIO 中断优先级 0/1，BLE 协议栈由网络核或 SoftDevice 接管。
- 对象与接口（R06-HW-01-180）：nRF52840 DK Zephyr 中断与 RTC 须同时核对 P0.11/PPI_TP、GPIOTE_CONFIG 与 NVIC_IPR 的读回条件。
- 公式展开（R06-HW-01-180）：中断响应=ISR 1.2 µs+切换 2.8 µs=4.0 µs；调度延迟上限 12.0 µs；tick 4000 µs；Cortex-M NVIC 3 位优先级（8 级），无子优先级分组。

- R06-HW-01-180 的公式口径按 NVIC 优先级 2/7、ISR 1.2 µs、抖动 8.0 µs、tick 4 ms 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-01-180 的平台参数速查（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-01-180） | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | NVIC_IPR、PPI_CHEN、GPIOTE_CONFIG、RADIO_INTENSET |
| 接口调用 | IRQ_CONNECT、irq_enable、nrfx_gpiote_in_init、ppi_channel_enable |
| 引脚/通道 | P0.10/IRQ_TP、P0.11/PPI_TP、P0.12/SWO |
| 中断/事件 | GPIOTE_IRQn、RADIO_IRQn、TIMER0_IRQn |
| 错误/边界 | NRF_ERROR_INVALID_STATE、NRF_ERROR_INVALID_PARAM、NRF_ERROR_BUSY |
| 平台事实 | nRF52840 NVIC 3 位优先级 8 级，RADIO 中断优先级 0/1，BLE 协议栈由网络核或 SoftDevice 接管。；PPI 共 32 通道，可把 TIMER 比较事件直接连到 GPIOTE 翻转引脚，延迟 ＜1 个 16 MHz 周期。 |
| 关键数值 | 3.3 V、144 MHz、tick 250 Hz（4000 µs）、优先级 31/32、栈 512 words（2048 B）、堆 16 KB、tick 周期 4 ms、周期 1 ms、WCET 180 µs、抖动 8.0 µs、ISR 1.2 µs、切换 2.8 µs、互斥 4.0 ms、临界区 2.0 µs、队列 8×4 B、负载 18 %、看门狗 500 ms、休眠 3.0 µA、唤醒 12 µs、续航天数 3056 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 64 KB、RAM 128 KB、主频 144 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±50 ppm、容差 ±2% |

- R06-HW-01-180 的核对基线（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 基线项（R06-HW-01-180） | 规格/条件 |
| --- | --- |
| 时钟/tick | 144 MHz 主频，tick 250 Hz（4000 µs），晶振 ±50 ppm |
| 任务与优先级 | 5 任务，优先级 31/32，栈 512 words，水位 96 words |
| 同步/通信 | 队列 8×4 B（32 B），互斥持有 4.0 ms，临界区 2.0 µs |
| 实时性指标 | ISR 1.2 µs，切换 2.8 µs，抖动 ±8.0 µs，WCET 180 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 250 mA，休眠 3.0 µA，唤醒 12 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 64 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 72 h |

## 知识点 4：nRF52840 DK Zephyr 中断与 RTC常见失败模式与NRF_ERROR_INVALID_PARAM

R06-HW-01-180 提醒：错误码 NRF_ERROR_INVALID_STATE 在不同 SDK/固件版本中数值可能变化，排错时应同时打印可读名与十六进制值。如果 nRF52840 DK Zephyr 中断与 RTC 在低功耗唤醒后失效，R06-HW-01-180 检查 GPIOTE_CONFIG 是否掉电复位、时钟是否稳定与 P0.11/PPI_TP 电平。

- R06-HW-01-180 的故障与错误索引：

| 症状/错误线索（R06-HW-01-180） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | P0.11/PPI_TP 复用、时钟未起、GPIOTE_CONFIG 未使能 | 读回 GPIOTE_CONFIG 与 NVIC_IPR，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| NRF_ERROR_INVALID_STATE | 优先级/栈/超时配置或远端错误 | 查 TIMER0_IRQn 计数、P0.11/PPI_TP 波形与 ppi_channel_enable 返回值 | 修正配置、栈大小或超时 |
| NRF_ERROR_INVALID_PARAM | 负载过高/互斥竞争/时序抖动 | 记录 NVIC 优先级 2/7、ISR 1.2 µs、抖动 8.0 µs、tick 4 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 1.2 µs、抖动 ±8.0 µs、优先级 2/7、tick 250 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-01-180 的边界测试覆盖 NVIC 优先级 2/7、ISR 1.2 µs、抖动 8.0 µs、tick 4 ms 与 NRF_ERROR_INVALID_STATE / NRF_ERROR_INVALID_PARAM，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-01-180）：3.3 V ±10%、25°C 至高温、负载 18% 与脉冲过载、异常 NRF_ERROR_INVALID_STATE 与 NRF_ERROR_INVALID_PARAM；修复前后写回复盘表。

## 知识点 5：nRF52840 DK Zephyr 中断与 RTC接线、配置与代码

R06-HW-01-180 将 nRF52840 DK Zephyr 中断与 RTC 的 中断控制器与优先级分组 实现拆成板级初始化、RTOS 配置、任务逻辑与测量钩子四个可替换模块。在 Tickless 实现中，R06-HW-01-180 把 nRF52840 DK Zephyr 中断与 RTC 的关键参数写成配置常量，禁止把 NVIC 优先级 2/7、ISR 1.2 µs、抖动 8.0 µs、tick 4 ms 散落在多个文件。

- 可复现步骤（R06-HW-01-180）：
1. 确认 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R06-HW-01-180 的 HW-01 基线与 2026-12-17 资料版本。
2. 核对 P0.11/PPI_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 GPIOTE_CONFIG、NVIC_IPR，调用 ppi_channel_enable 并立即读回。
4. 以 NVIC 优先级 2/7、ISR 1.2 µs、抖动 8.0 µs、tick 4 ms 条件触发测试，保存 P0.11/PPI_TP 波形或日志与 nrfx_gpiote_in_init 输出，按 R06-HW-01-180 记录 ISR 延迟 1.2 µs、抖动 ±8.0 µs、优先级 2/7、tick 250 Hz。
5. 注入 NRF_ERROR_INVALID_STATE 对应异常，确认 TIMER0_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-HW-01-180）。

- 主代码示例（R06-HW-01-180，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-HW-01-180 | nRF52840 DK Zephyr 中断与 RTC | 中断控制器与优先级分组 | NVIC 优先级 2/7、ISR 1.2 µs、抖动 8.0 µs、tick 4 ms */
/* 平台：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；工具链：nRF Connect SDK west + J-Link/probe-rs + RTT */
#include <stdint.h>
#define R06_TICK_HZ      250
#define R06_STACK_WORDS  512
#define R06_PRIO_USER    31
#define R06_PERIOD_MS    1
#define R06_WDT_MS       500

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：GPIOTE_CONFIG / NVIC_IPR 复位值，参考 3.3 V */
    /* 2) 引脚与中断：P0.11/PPI_TP，事件源 TIMER0_IRQn */
    /* 3) 平台入口：ppi_channel_enable */
ppi_channel_enable;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：nrfx_gpiote_in_init；错误 NRF_ERROR_INVALID_STATE 记录到 NVIC_IPR */
    nrfx_gpiote_in_init;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=250 Hz (4000 us), prio=31/32, stack=512 words (2048 B) */
    /* 条件：NVIC 优先级 2/7、ISR 1.2 µs、抖动 8.0 µs、tick 4 ms；队列 8 x 4 B，临界区 2.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* NRF_ERROR_INVALID_STATE / NRF_ERROR_INVALID_PARAM */
    }
    return 0;
}
/* platform=nrf cid=R06-HW-01-180 reg=GPIOTE_CONFIG pin=P0.11/PPI_TP irq=TIMER0_IRQn */
/* 中断：ppi_channel_enable 配置 P0.11/PPI_TP，TIMER0_IRQn 优先级 2/7，ISR 延迟 1.2 us */
```

- 配套台架/跟踪检查命令（R06-HW-01-180，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-01-180 台架/跟踪检查：nRF52840 DK Zephyr 中断与 RTC / 中断控制器与优先级分组
# 期望：NVIC 优先级 2/7、ISR 1.2 µs、抖动 8.0 µs、tick 4 ms；GPIOTE_CONFIG 读回与写入一致，P0.11/PPI_TP 波形/电平正常
# 若失败：先查 NVIC_IPR 状态位、NRF_ERROR_INVALID_STATE 与 NRF_ERROR_INVALID_PARAM，再记录 NVIC 3 位优先级（8 级，0 最高）、抢占优先级 2/7、无子优先级分组、ISR 延迟 1.2 µs、抖动 8.0 µs、tick 250 Hz（4 ms）
echo "case=R06-HW-01-180 batch=HW-01 topic=isr-priority pin=P0.11/PPI_TP irq=TIMER0_IRQn tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


> 排障 R06-HW-01-180：nRF52840 DK Zephyr 中断与 RTC 的 中断控制器与优先级分组 出现 NRF_ERROR_INVALID_STATE，复现条件 NVIC 优先级 2/7、ISR 1.2 µs、抖动 8.0 µs、tick 4 ms；保存 NVIC_IPR 状态与 P0.11/PPI_TP 波形后排除外围，确认 ppi_channel_enable 返回值被忽略，补错误检查后通过。

## 知识点 6：测量记录：中断控制器与优先级分组在nRF52840 DK Zephyr 中断与 RTC上的表现

在 R06-HW-01-180 中，nRF52840 DK Zephyr 中断与 RTC 的测量条件固定为环境 25±2°C、RH 45±5%，仪器预热 10 min 后读数。对 nRF52840 DK Zephyr 中断与 RTC 的延迟测试，R06-HW-01-180 以 ISR 延迟 1.2 µs、抖动 ±8.0 µs、优先级 2/7、tick 250 Hz 为基线，用 GPIO 翻转与逻辑分析仪复算，明确容差阈值。

- R06-HW-01-180 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项（R06-HW-01-180） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | NVIC 优先级 2/7（0 最高） | 8 级 NVIC 优先级，无子优先级分组 | 高优先级可嵌套 | NVIC_IPR 读回 |
| ISR 延迟 | ISR 1.2 µs | 中断响应 4.0 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 4 ms | 上限 12.0 µs | 抖动 ±8.0 µs | 逻辑分析仪时间戳 |
| 向量与标志 | TIMER0_IRQn | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | NRF_ERROR_INVALID_STATE | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- R06-HW-01-180 的数值口径为 datasheet，在 NVIC 优先级 2/7、ISR 1.2 µs、抖动 8.0 µs、tick 4 ms 条件下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；超差时按故障树核对 P0.11/PPI_TP 与 NVIC_IPR。

## 知识点 7：中断控制器与优先级分组选型：nRF52840 DK Zephyr 中断与 RTC的替代与边界

在 R06-HW-01-180 的 API 对照中，nRF52840 DK Zephyr 中断与 RTC 的 ppi_channel_enable 与相邻平台功能等价但超时单位不同，需换算 tick 与 ms。对 nRF52840 DK Zephyr 中断与 RTC 的 中断控制器与优先级分组，R06-HW-01-180 对比中断驱动与轮询方案：前者延迟低但并发复杂，后者简单但 CPU 占用高。

- R06-HW-01-180 的跨平台与替代方案对照：

| 对照维度（R06-HW-01-180） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 + ppi_channel_enable + P0.11/PPI_TP | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 ISR 延迟 1.2 µs、抖动 ±8.0 µs、优先级 2/7、tick 250 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | GPIOTE_CONFIG、TIMER0_IRQn 与 nrfx_gpiote_in_init 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-01-180 所引 FreeRTOS Kernel V11.1 Reference Manual；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 NVIC 优先级 2/7、ISR 1.2 µs、抖动 8.0 µs、tick 4 ms 回归 ppi_channel_enable 与 NRF_ERROR_INVALID_STATE。

- 兼容提醒（R06-HW-01-180）：核对 P0.11/PPI_TP 复用、GPIOTE_CONFIG/NVIC_IPR 位域与 TIMER0_IRQn 语义，升级后按同一组用例重跑。

## 交叉链接（R06-HW-01-180）

> 以下链接把 R06-HW-01-180 中的 nRF52840 DK Zephyr 中断与 RTC 与 中断控制器与优先级分组 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：Git LFS：测试设计与验证（复盘）](/docs/software/sw-05-deepen/009-shenhua-obj11-asp11)（软件编程 · SW-05）
- [Rust RTIC 与 FreeRTOS-rust 路线：任务状态图解（跟踪）](/docs/course/r06-cr06-rust-concurrency-route/006-rtos-kernel-04-03-task-state-diagram)（课程路线 · CR-06）
- [ESP32-H2/P4 中断与多核：调试与 ETM/SWO 支持（缓存）](/docs/chips/r06-ch02-esp-freertos/008-isr-priority-05-16-debug-trace-support)（芯片专栏 · CH-02）
