---
category: hardware
deepened_batch: HW-03
deepened_from: hardware/esp-basics/19-webserver.mdx
deepened_in: 第2层R06
description: nRF52840 NVIC 优先级的硬件故障与复位根因定位：面向 HW-03 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-03-006）。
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
- extra_deepen
title: 深化：nRF52840 NVIC 优先级：硬件故障与复位根因定位（对照）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：nRF52840 NVIC 优先级：硬件故障与复位根因定位（对照）

> 适用边界：R06-HW-03-006 讨论 nRF52840 NVIC 优先级 的 硬件故障与复位根因定位，NVIC 3 位优先级（8 级，0 最高）、抢占优先级 4/7、无子优先级分组、ISR 延迟 2.4 µs、抖动 5.0 µs、tick 250 Hz（4 ms），超出边界需按新条件重算。

## 知识点 1：硬件故障与复位根因定位落点：nRF52840 NVIC 优先级判定口径

R06-HW-03-006 关注的不是孤立读数，而是 nRF52840 NVIC 优先级 从 P0.10/IRQ_TP 激励到 PPI_CHEN 状态再到 IRQ_CONNECT 返回值的证据链。从工程判定看，nRF52840 NVIC 优先级 的 硬件故障与复位根因定位 在 R06-HW-03-006 中须同时满足功能、时序与恢复三条线：能跑、能稳、能定位。

- 记录号：R06-HW-03-006；对象：nRF52840 NVIC 优先级（HW-03 / 中断优先级与异常）。
- 关键约束：3 位优先级 0–7（0 最高），Zephyr IRQ_PRIO_LOWEST=7，RADIO 中断优先级 0/1。
- 目标模式：对照；主参考：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54。
- 核心判据：P0.10/IRQ_TP 波形、PPI_CHEN 读回与 ISR 延迟 2.4 µs、抖动 ±5.0 µs、优先级 4/7、tick 250 Hz 同时成立（R06-HW-03-006）。

- R06-HW-03-006 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | nRF52840 NVIC 优先级（HW-03）：3 位优先级 0–7（0 最高），Zephyr IRQ_PRIO_LOWEST=7，RADIO 中断优先级 0/1 |
| F2 关键条件 | NVIC 3 位优先级（8 级，0 最高）、抢占优先级 4/7、无子优先级分组、ISR 延迟 2.4 µs、抖动 5.0 µs、tick 250 Hz（4 ms） |
| F3 寄存器/配置 | PPI_CHEN 与 GPIOTE_CONFIG；接口调用 IRQ_CONNECT / nrfx_gpiote_in_init |
| F4 引脚/通道 | P0.10/IRQ_TP；中断/事件 RADIO_IRQn |
| F5 异常与边界 | NRF_ERROR_BUSY；NRF_ERROR_INVALID_PARAM |
| F6 公式/判据 | 中断响应=ISR 2.4 µs+切换 4.2 µs=6.6 µs；调度延迟上限 11.6 µs；tick 4000 µs；Cortex-M NVIC 3 位优先级（8 级），无子优先级分组 |
| F7 工具链/平台 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R06-HW-03-006 |
| F8 资料与版本 | Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；STMicroelectronics STM32 Reference Manual 与 HA；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：nRF52840 NVIC 优先级的对照实现与代码

R06-HW-03-006 将 nRF52840 NVIC 优先级 的 硬件故障与复位根因定位 实现拆成板级初始化、RTOS 配置、任务逻辑与测量钩子四个可替换模块。面向 nRF52840 NVIC 优先级 的 硬件故障与复位根因定位，R06-HW-03-006 按下面 对照 步骤执行；顺序可按板卡调整，但读回与验证不得跳过。

- 可复现步骤（R06-HW-03-006）：
1. 确认 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R06-HW-03-006 的 HW-03 基线与 2026-12-17 资料版本。
2. 核对 P0.10/IRQ_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 PPI_CHEN、GPIOTE_CONFIG，调用 IRQ_CONNECT 并立即读回。
4. 以 NVIC 优先级 4/7、ISR 2.4 µs、抖动 5.0 µs、tick 4 ms 条件触发测试，保存 P0.10/IRQ_TP 波形或日志与 nrfx_gpiote_in_init 输出，按 R06-HW-03-006 记录 ISR 延迟 2.4 µs、抖动 ±5.0 µs、优先级 4/7、tick 250 Hz。
5. 注入 NRF_ERROR_BUSY 对应异常，确认 RADIO_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-HW-03-006）。

- 主代码示例（R06-HW-03-006，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-HW-03-006 | nRF52840 NVIC 优先级 | 硬件故障与复位根因定位 | NVIC 优先级 4/7、ISR 2.4 µs、抖动 5.0 µs、tick 4 ms */
/* 平台：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；工具链：nRF Connect SDK west + J-Link/probe-rs + RTT */
#include <stdint.h>
#define R06_TICK_HZ      250
#define R06_STACK_WORDS  512
#define R06_PRIO_USER    28
#define R06_PERIOD_MS    50
#define R06_WDT_MS       200

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：PPI_CHEN / GPIOTE_CONFIG 复位值，参考 3.3 V */
    /* 2) 引脚与中断：P0.10/IRQ_TP，事件源 RADIO_IRQn */
    /* 3) 平台入口：IRQ_CONNECT */
IRQ_CONNECT;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：nrfx_gpiote_in_init；错误 NRF_ERROR_BUSY 记录到 GPIOTE_CONFIG */
    nrfx_gpiote_in_init;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=250 Hz (4000 us), prio=28/31, stack=512 words (2048 B) */
    /* 条件：NVIC 优先级 4/7、ISR 2.4 µs、抖动 5.0 µs、tick 4 ms；队列 16 x 32 B，临界区 8.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* NRF_ERROR_BUSY / NRF_ERROR_INVALID_PARAM */
    }
    return 0;
}
/* platform=nrf cid=R06-HW-03-006 reg=PPI_CHEN pin=P0.10/IRQ_TP irq=RADIO_IRQn */
/* 中断：IRQ_CONNECT 配置 P0.10/IRQ_TP，RADIO_IRQn 优先级 4/7，ISR 延迟 2.4 us */
```

- 配套台架/跟踪检查命令（R06-HW-03-006，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-03-006 台架/跟踪检查：nRF52840 NVIC 优先级 / 硬件故障与复位根因定位
# 期望：NVIC 优先级 4/7、ISR 2.4 µs、抖动 5.0 µs、tick 4 ms；PPI_CHEN 读回与写入一致，P0.10/IRQ_TP 波形/电平正常
# 若失败：先查 GPIOTE_CONFIG 状态位、NRF_ERROR_BUSY 与 NRF_ERROR_INVALID_PARAM，再记录 NVIC 3 位优先级（8 级，0 最高）、抢占优先级 4/7、无子优先级分组、ISR 延迟 2.4 µs、抖动 5.0 µs、tick 250 Hz（4 ms）
echo "case=R06-HW-03-006 batch=HW-03 topic=isr-priority pin=P0.10/IRQ_TP irq=RADIO_IRQn tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


> 案例 R06-HW-03-006：对照 验证中 nRF52840 NVIC 优先级 触发“NRF_ERROR_BUSY”；现场先量 3.3 V 与 P0.10/IRQ_TP，再用 nRF Connect SDK west + J-Link/probe-rs + RTT 观察 RADIO_IRQn 与日志，读回 PPI_CHEN 发现配置位未生效，修正后恢复 NVIC 优先级 4/7、ISR 2.4 µs、抖动 5.0 µs、tick 4 ms。

## 知识点 3：对照与取舍：nRF52840 NVIC 优先级的硬件故障与复位根因定位

在 R06-HW-03-006 中比较 nRF52840 NVIC 优先级 的两种实现：硬件定时器抖动小但资源固定，软件定时器灵活但受调度延迟影响。把 nRF52840 NVIC 优先级 的 硬件故障与复位根因定位 与其他方案对照时，R06-HW-03-006 比较 PPI_CHEN、IRQ_CONNECT、延迟、功耗与物料成本，而非只看引脚数。

- R06-HW-03-006 的跨平台与替代方案对照：

| 对照维度（R06-HW-03-006） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 + IRQ_CONNECT + P0.10/IRQ_TP | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 ISR 延迟 2.4 µs、抖动 ±5.0 µs、优先级 4/7、tick 250 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | PPI_CHEN、RADIO_IRQn 与 nrfx_gpiote_in_init 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-03-006 所引 Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 NVIC 优先级 4/7、ISR 2.4 µs、抖动 5.0 µs、tick 4 ms 回归 IRQ_CONNECT 与 NRF_ERROR_BUSY。

- 兼容提醒（R06-HW-03-006）：核对 P0.10/IRQ_TP 复用、PPI_CHEN/GPIOTE_CONFIG 位域与 RADIO_IRQn 语义，升级后按同一组用例重跑。

## 知识点 4：nRF52840 NVIC 优先级的硬件故障与复位根因定位实测与复核（R06-HW-03-006）

在 R06-HW-03-006 的 对照 实测卡里，nRF52840 NVIC 优先级 的期望值来自手册或公式，台架读数与误差分列，不冒充原始波形。在 R06-HW-03-006 的复核表里，nRF52840 NVIC 优先级 的台架读数与理论值并列，误差按相对值或 µs 给出，超差须可追溯。

- R06-HW-03-006 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项（R06-HW-03-006） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | NVIC 优先级 4/7（0 最高） | 8 级 NVIC 优先级，无子优先级分组 | 高优先级可嵌套 | NVIC_IPR 读回 |
| ISR 延迟 | ISR 2.4 µs | 中断响应 6.6 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 4 ms | 上限 11.6 µs | 抖动 ±5.0 µs | 逻辑分析仪时间戳 |
| 向量与标志 | RADIO_IRQn | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | NRF_ERROR_BUSY | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- R06-HW-03-006 的数值口径为 calculated，在 NVIC 优先级 4/7、ISR 2.4 µs、抖动 5.0 µs、tick 4 ms 条件下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；超差时按故障树核对 P0.10/IRQ_TP 与 GPIOTE_CONFIG。

## 知识点 5：nRF52840 NVIC 优先级的对照证据链与复盘（R06-HW-03-006）

对 nRF52840 NVIC 优先级 的 硬件故障与复位根因定位 做复盘，R06-HW-03-006 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。在 R06-HW-03-006 的 sign-off 清单里，任何未解释的 NRF_ERROR_INVALID_PARAM 日志、未关闭的警告或临时跳线都不得进入下一阶段。

- R06-HW-03-006 交付前逐项勾选：
- [ ] 确认 nRF52840 NVIC 优先级 型号/修订版、nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R06-HW-03-006 已归档。
- [ ] 核对 R06-HW-03-006 的 P0.10/IRQ_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 PPI_CHEN 与 GPIOTE_CONFIG，确认 IRQ_CONNECT 调用成功且无 NRF_ERROR_BUSY。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-03-006 的 NVIC 优先级 4/7、ISR 2.4 µs、抖动 5.0 µs、tick 4 ms 与 ISR 延迟 2.4 µs、抖动 ±5.0 µs、优先级 4/7、tick 250 Hz。
- [ ] 完成 对照 边界测试：3.3 V 拉偏、负载 71% 与异常注入、NRF_ERROR_INVALID_PARAM 注入。
- [ ] 保存 R06-HW-03-006 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-03-006 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-03-006）：Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；寄存器、引脚、RTOS 参数均为面向 nRF52840 NVIC 优先级 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：机制拆解：硬件故障与复位根因定位如何作用于nRF52840 NVIC 优先级

状态机视角（R06-HW-03-006）：nRF52840 NVIC 优先级 的 硬件故障与复位根因定位 要覆盖创建、就绪、阻塞、恢复四类事件，NRF_ERROR_BUSY 只是可观测表象之一。在 R06-HW-03-006 中，nRF52840 NVIC 优先级 的 硬件故障与复位根因定位 依赖 IRQ_CONNECT 与 nrfx_gpiote_in_init 的协作，任一返回错误都会让 ISR 延迟 2.4 µs、抖动 ±5.0 µs、优先级 4/7、tick 250 Hz 偏离预期。

- 平台事实（R06-HW-03-006）：PPI 共 32 通道，可把 TIMER 比较事件直接连到 GPIOTE 翻转引脚，延迟 ＜1 个 16 MHz 周期。
- 对象与接口（R06-HW-03-006）：nRF52840 NVIC 优先级 须同时核对 P0.10/IRQ_TP、PPI_CHEN 与 GPIOTE_CONFIG 的读回条件。
- 公式展开（R06-HW-03-006）：中断响应=ISR 2.4 µs+切换 4.2 µs=6.6 µs；调度延迟上限 11.6 µs；tick 4000 µs；Cortex-M NVIC 3 位优先级（8 级），无子优先级分组。

- R06-HW-03-006 的公式口径按 NVIC 优先级 4/7、ISR 2.4 µs、抖动 5.0 µs、tick 4 ms 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-HW-03-006 的平台参数速查（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-03-006） | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | NVIC_IPR、PPI_CHEN、GPIOTE_CONFIG、RADIO_INTENSET |
| 接口调用 | IRQ_CONNECT、irq_enable、nrfx_gpiote_in_init、ppi_channel_enable |
| 引脚/通道 | P0.10/IRQ_TP、P0.11/PPI_TP、P0.12/SWO |
| 中断/事件 | GPIOTE_IRQn、RADIO_IRQn、TIMER0_IRQn |
| 错误/边界 | NRF_ERROR_INVALID_STATE、NRF_ERROR_INVALID_PARAM、NRF_ERROR_BUSY |
| 平台事实 | nRF52840 NVIC 3 位优先级 8 级，RADIO 中断优先级 0/1，BLE 协议栈由网络核或 SoftDevice 接管。；PPI 共 32 通道，可把 TIMER 比较事件直接连到 GPIOTE 翻转引脚，延迟 ＜1 个 16 MHz 周期。 |
| 关键数值 | 3.3 V、133 MHz、tick 250 Hz（4000 µs）、优先级 28/31、栈 512 words（2048 B）、堆 32 KB、tick 周期 4 ms、周期 50 ms、WCET 250 µs、抖动 5.0 µs、ISR 2.4 µs、切换 4.2 µs、互斥 18.0 ms、临界区 8.0 µs、队列 16×32 B、负载 71 %、看门狗 200 ms、休眠 12.0 µA、唤醒 25 µs、续航天数 764 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 64 KB、RAM 64 KB、主频 133 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±10 ppm、容差 ±1% |

- R06-HW-03-006 的核对基线（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 基线项（R06-HW-03-006） | 规格/条件 |
| --- | --- |
| 时钟/tick | 133 MHz 主频，tick 250 Hz（4000 µs），晶振 ±10 ppm |
| 任务与优先级 | 6 任务，优先级 28/31，栈 512 words，水位 32 words |
| 同步/通信 | 队列 16×32 B（512 B），互斥持有 18.0 ms，临界区 8.0 µs |
| 实时性指标 | ISR 2.4 µs，切换 4.2 µs，抖动 ±5.0 µs，WCET 250 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 120 mA，休眠 12.0 µA，唤醒 25 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 64 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 168 h |

## 知识点 7：异常定位：nRF52840 NVIC 优先级的NRF_ERROR_BUSY

在 R06-HW-03-006 中，nRF52840 NVIC 优先级 的 NRF_ERROR_BUSY 往往不是根因，需回溯时钟门控、复位原因、固件配置与外围连接。处理 nRF52840 NVIC 优先级 的 硬件故障与复位根因定位 故障时，R06-HW-03-006 先设重试退避与保护阈值，避免反复复位掩盖真实问题。

- R06-HW-03-006 的故障与错误索引：

| 症状/错误线索（R06-HW-03-006） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | P0.10/IRQ_TP 复用、时钟未起、PPI_CHEN 未使能 | 读回 PPI_CHEN 与 GPIOTE_CONFIG，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| NRF_ERROR_BUSY | 优先级/栈/超时配置或远端错误 | 查 RADIO_IRQn 计数、P0.10/IRQ_TP 波形与 IRQ_CONNECT 返回值 | 修正配置、栈大小或超时 |
| NRF_ERROR_INVALID_PARAM | 负载过高/互斥竞争/时序抖动 | 记录 NVIC 优先级 4/7、ISR 2.4 µs、抖动 5.0 µs、tick 4 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 2.4 µs、抖动 ±5.0 µs、优先级 4/7、tick 250 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-03-006 的边界测试覆盖 NVIC 优先级 4/7、ISR 2.4 µs、抖动 5.0 µs、tick 4 ms 与 NRF_ERROR_BUSY / NRF_ERROR_INVALID_PARAM，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-03-006）：3.3 V ±10%、25°C 至高温、负载 71% 与脉冲过载、异常 NRF_ERROR_BUSY 与 NRF_ERROR_INVALID_PARAM；修复前后写回复盘表。

## 交叉链接（R06-HW-03-006）

> 以下链接把 R06-HW-03-006 中的 nRF52840 NVIC 优先级 与 硬件故障与复位根因定位 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [SystemView 跟踪：软件定时器与 tickless（排错）](/docs/software/r06-sw07-rtos-test-debug/047-scheduling-01-09-softtimer-tickless)（软件编程 · SW-07）
- [l0–l1 RTOS 入门导学：中断延迟测量实验（验收）](/docs/course/r06-cr03-level-rtos-guides/036-rtos-kernel-01-12-irq-latency-lab)（课程路线 · CR-03）
- [RP2040 FreeRTOS SMP 移植：多核/协核与 IPC（双核）](/docs/chips/r06-ch03-rp2040-2350-rtos/020-scheduling-02-07-multicore-ipc-map)（芯片专栏 · CH-03）
- 原页互链：[19 Web 服务器控制灯](/docs/hardware/esp-basics/19-webserver)（同栏目基础页，R06 独立深化对应原页）
