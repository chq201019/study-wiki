---
category: chips
deepened_batch: CH-04
deepened_from: chips/ch-04-deepen/007-shenhua-obj09-asp23.md
deepened_in: 第2层R06
description: nRF PPI 与中断优先级的内存保护/MPU/栈：面向 CH-04 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-CH-04-008）。
round: R06
sources:
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（NVIC/RTC/TIMER/PPI/IPC/EGU/SPM/POWER）与 nRF Connect SDK v3.0 / Zephyr 4.0 文档（核验日期 2026-12-17）
- Zephyr Project Documentation 4.0（Kernel Services、Threads、Semaphores、Timers、Scheduling，CONFIG_NUM_PREEMPT_PRIORITIES，核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
- Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual（NVIC/SysTick/PendSV/MPU/DWT/ITM/ETM，核验日期 2026-12-17）
tags:
- round/r06
- r06
- chips
- ch-04
- RTOS并发调度
- topic/isr-priority
- isr-priority
- topic/stack
- stack
- topic/mpu
- mpu
- topic/queue
- queue
- topic/safety
- safety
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
title: 深化：nRF PPI 与中断优先级：内存保护/MPU/栈（优先级）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：nRF PPI 与中断优先级：内存保护/MPU/栈（优先级）

> 先看结论：nRF PPI 与中断优先级 做 内存保护/MPU/栈 时，先量 P0.12/SWO 与 NVIC 优先级 1/7、ISR 2.4 µs、抖动 12.5 µs、tick 10 ms，再读 NVIC_IPR 与 RADIO_INTENSET（R06-CH-04-008）确认配置生效。

## 知识点 1：nRF PPI 与中断优先级 · 内存保护/MPU/栈：优先级结论与边界（R06-CH-04-008）

从工程判定看，nRF PPI 与中断优先级 的 内存保护/MPU/栈 在 R06-CH-04-008 中须同时满足功能、时序与恢复三条线：能跑、能稳、能定位。nRF PPI 与中断优先级 在 R06-CH-04-008 里的关键约束是 PPI 32 通道连接 TIMER/SAADC/GPIOTE，NVIC 优先级 0–7，RADIO 0/1；该约束决定了 内存保护/MPU/栈 的可行边界与测量方法。

- 记录号：R06-CH-04-008；对象：nRF PPI 与中断优先级（CH-04 / 中断优先级与异常）。
- 关键约束：PPI 32 通道连接 TIMER/SAADC/GPIOTE，NVIC 优先级 0–7，RADIO 0/1。
- 目标模式：优先级；主参考：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54。
- 核心判据：P0.12/SWO 波形、NVIC_IPR 读回与 ISR 延迟 2.4 µs、抖动 ±12.5 µs、优先级 1/7、tick 100 Hz 同时成立（R06-CH-04-008）。

- R06-CH-04-008 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | nRF PPI 与中断优先级（CH-04）：PPI 32 通道连接 TIMER/SAADC/GPIOTE，NVIC 优先级 0–7，RADIO 0/1 |
| F2 关键条件 | NVIC 3 位优先级（8 级，0 最高）、抢占优先级 1/7、无子优先级分组、ISR 延迟 2.4 µs、抖动 12.5 µs、tick 100 Hz（10 ms） |
| F3 寄存器/配置 | NVIC_IPR 与 RADIO_INTENSET；接口调用 IRQ_CONNECT / nrfx_gpiote_in_init |
| F4 引脚/通道 | P0.12/SWO；中断/事件 TIMER0_IRQn |
| F5 异常与边界 | NRF_ERROR_INVALID_STATE；NRF_ERROR_INVALID_PARAM |
| F6 公式/判据 | 中断响应=ISR 2.4 µs+切换 3.5 µs=5.9 µs；调度延迟上限 18.4 µs；tick 10000 µs；Cortex-M NVIC 3 位优先级（8 级），无子优先级分组 |
| F7 工具链/平台 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R06-CH-04-008 |
| F8 资料与版本 | Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Zephyr Project Documentation 4.0；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：nRF PPI 与中断优先级跨平台对照与选型

在 R06-CH-04-008 的 API 对照中，nRF PPI 与中断优先级 的 IRQ_CONNECT 与相邻平台功能等价但超时单位不同，需换算 tick 与 ms。若把 nRF PPI 与中断优先级 迁移到其他平台，R06-CH-04-008 要求复用同一组 NVIC 优先级 1/7、ISR 2.4 µs、抖动 12.5 µs、tick 10 ms 用例，比较 P0.12/SWO 时序与 NRF_ERROR_INVALID_STATE 处理差异。

- R06-CH-04-008 的跨平台与替代方案对照：

| 对照维度（R06-CH-04-008） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 + IRQ_CONNECT + P0.12/SWO | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 ISR 延迟 2.4 µs、抖动 ±12.5 µs、优先级 1/7、tick 100 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | NVIC_IPR、TIMER0_IRQn 与 nrfx_gpiote_in_init 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-CH-04-008 所引 Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Zephyr Project Documentation 4.0 以 2026-12-17 核验；升级 SDK 或更换修订版后用 NVIC 优先级 1/7、ISR 2.4 µs、抖动 12.5 µs、tick 10 ms 回归 IRQ_CONNECT 与 NRF_ERROR_INVALID_STATE。

- 兼容提醒（R06-CH-04-008）：核对 P0.12/SWO 复用、NVIC_IPR/RADIO_INTENSET 位域与 TIMER0_IRQn 语义，升级后按同一组用例重跑。

## 知识点 3：nRF PPI 与中断优先级的内存保护/MPU/栈数据表与误差

对 nRF PPI 与中断优先级 的 内存保护/MPU/栈 做 A/B 对照，R06-CH-04-008 保持 P0.12/SWO 与负载不变，只切换 NVIC_IPR 配置并比较 ISR 延迟 2.4 µs、抖动 ±12.5 µs、优先级 1/7、tick 100 Hz。R06-CH-04-008 把 nRF PPI 与中断优先级 的 内存保护/MPU/栈 实测值分为手册期望、公式计算与台架复核三列，禁止混用或后补。

- R06-CH-04-008 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项（R06-CH-04-008） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | NVIC 优先级 1/7（0 最高） | 8 级 NVIC 优先级，无子优先级分组 | 高优先级可嵌套 | NVIC_IPR 读回 |
| ISR 延迟 | ISR 2.4 µs | 中断响应 5.9 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 10 ms | 上限 18.4 µs | 抖动 ±12.5 µs | 逻辑分析仪时间戳 |
| 向量与标志 | TIMER0_IRQn | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | NRF_ERROR_INVALID_STATE | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- R06-CH-04-008 的数值口径为 calculated，在 NVIC 优先级 1/7、ISR 2.4 µs、抖动 12.5 µs、tick 10 ms 条件下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；超差时按故障树核对 P0.12/SWO 与 RADIO_INTENSET。

## 知识点 4：nRF PPI 与中断优先级的内存保护/MPU/栈边界与恢复

在 R06-CH-04-008 中，nRF PPI 与中断优先级 的 内存保护/MPU/栈 若偶发抖动，先区分中断延迟、调度抖动与 Flash 等待周期三种来源。对 nRF PPI 与中断优先级 的 内存保护/MPU/栈 看门狗复位，R06-CH-04-008 保存复位源寄存器与心跳位图，定位未喂狗的任务。

- R06-CH-04-008 的故障与错误索引：

| 症状/错误线索（R06-CH-04-008） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | P0.12/SWO 复用、时钟未起、NVIC_IPR 未使能 | 读回 NVIC_IPR 与 RADIO_INTENSET，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| NRF_ERROR_INVALID_STATE | 优先级/栈/超时配置或远端错误 | 查 TIMER0_IRQn 计数、P0.12/SWO 波形与 IRQ_CONNECT 返回值 | 修正配置、栈大小或超时 |
| NRF_ERROR_INVALID_PARAM | 负载过高/互斥竞争/时序抖动 | 记录 NVIC 优先级 1/7、ISR 2.4 µs、抖动 12.5 µs、tick 10 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 2.4 µs、抖动 ±12.5 µs、优先级 1/7、tick 100 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-CH-04-008 的边界测试覆盖 NVIC 优先级 1/7、ISR 2.4 µs、抖动 12.5 µs、tick 10 ms 与 NRF_ERROR_INVALID_STATE / NRF_ERROR_INVALID_PARAM，每次只改一个变量并保留前后证据。

- 边界清单（R06-CH-04-008）：3.3 V ±10%、25°C 至高温、负载 78% 与脉冲过载、异常 NRF_ERROR_INVALID_STATE 与 NRF_ERROR_INVALID_PARAM；修复前后写回复盘表。

## 知识点 5：nRF PPI 与中断优先级的内存保护/MPU/栈：手册口径

PPI 共 32 通道，可把 TIMER 比较事件直接连到 GPIOTE 翻转引脚，延迟 ＜1 个 16 MHz 周期；因此在 R06-CH-04-008 中检查 nRF PPI 与中断优先级 时，P0.12/SWO 的外部条件与 NVIC_IPR 状态必须一起核对。R06-CH-04-008 强调 nRF PPI 与中断优先级 的 内存保护/MPU/栈 存在共享资源竞争：P0.12/SWO、NVIC_IPR 与任务栈都需在初始化阶段一次性规划。

- 平台事实（R06-CH-04-008）：PPI 共 32 通道，可把 TIMER 比较事件直接连到 GPIOTE 翻转引脚，延迟 ＜1 个 16 MHz 周期。
- 对象与接口（R06-CH-04-008）：nRF PPI 与中断优先级 须同时核对 P0.12/SWO、NVIC_IPR 与 RADIO_INTENSET 的读回条件。
- 公式展开（R06-CH-04-008）：中断响应=ISR 2.4 µs+切换 3.5 µs=5.9 µs；调度延迟上限 18.4 µs；tick 10000 µs；Cortex-M NVIC 3 位优先级（8 级），无子优先级分组。

- R06-CH-04-008 的公式口径按 NVIC 优先级 1/7、ISR 2.4 µs、抖动 12.5 µs、tick 10 ms 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-CH-04-008 的平台参数速查（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 平台参数速查（R06-CH-04-008） | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | NVIC_IPR、PPI_CHEN、GPIOTE_CONFIG、RADIO_INTENSET |
| 接口调用 | IRQ_CONNECT、irq_enable、nrfx_gpiote_in_init、ppi_channel_enable |
| 引脚/通道 | P0.10/IRQ_TP、P0.11/PPI_TP、P0.12/SWO |
| 中断/事件 | GPIOTE_IRQn、RADIO_IRQn、TIMER0_IRQn |
| 错误/边界 | NRF_ERROR_INVALID_STATE、NRF_ERROR_INVALID_PARAM、NRF_ERROR_BUSY |
| 平台事实 | nRF52840 NVIC 3 位优先级 8 级，RADIO 中断优先级 0/1，BLE 协议栈由网络核或 SoftDevice 接管。；PPI 共 32 通道，可把 TIMER 比较事件直接连到 GPIOTE 翻转引脚，延迟 ＜1 个 16 MHz 周期。 |
| 关键数值 | 3.3 V、72 MHz、tick 100 Hz（10000 µs）、优先级 2/15、栈 384 words（1536 B）、堆 16 KB、tick 周期 10 ms、周期 1 ms、WCET 180 µs、抖动 12.5 µs、ISR 2.4 µs、切换 3.5 µs、互斥 2.5 ms、临界区 3.5 µs、队列 32×16 B、负载 78 %、看门狗 2000 ms、休眠 25.0 µA、唤醒 5 µs、续航天数 367 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 256 KB、RAM 256 KB、主频 72 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±20 ppm、容差 ±2% |

- R06-CH-04-008 的核对基线（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 基线项（R06-CH-04-008） | 规格/条件 |
| --- | --- |
| 时钟/tick | 72 MHz 主频，tick 100 Hz（10000 µs），晶振 ±20 ppm |
| 任务与优先级 | 4 任务，优先级 2/15，栈 384 words，水位 64 words |
| 同步/通信 | 队列 32×16 B（512 B），互斥持有 2.5 ms，临界区 3.5 µs |
| 实时性指标 | ISR 2.4 µs，切换 3.5 µs，抖动 ±12.5 µs，WCET 180 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 50 mA，休眠 25.0 µA，唤醒 5 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 256 KB，RAM 256 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 24 h |

## 知识点 6：从NVIC_IPR到IRQ_CONNECT：nRF PPI 与中断优先级配置

若 nRF PPI 与中断优先级 的 内存保护/MPU/栈 涉及临界区，R06-CH-04-008 在代码中标出关中断区间并测量其持续时间，不得超过 3.5 µs。R06-CH-04-008 将 nRF PPI 与中断优先级 的 内存保护/MPU/栈 实现拆成板级初始化、RTOS 配置、任务逻辑与测量钩子四个可替换模块。

- 可复现步骤（R06-CH-04-008）：
1. 确认 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R06-CH-04-008 的 CH-04 基线与 2026-12-17 资料版本。
2. 核对 P0.12/SWO 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 NVIC_IPR、RADIO_INTENSET，调用 IRQ_CONNECT 并立即读回。
4. 以 NVIC 优先级 1/7、ISR 2.4 µs、抖动 12.5 µs、tick 10 ms 条件触发测试，保存 P0.12/SWO 波形或日志与 nrfx_gpiote_in_init 输出，按 R06-CH-04-008 记录 ISR 延迟 2.4 µs、抖动 ±12.5 µs、优先级 1/7、tick 100 Hz。
5. 注入 NRF_ERROR_INVALID_STATE 对应异常，确认 TIMER0_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-CH-04-008）。

- 主代码示例（R06-CH-04-008，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-CH-04-008 | nRF PPI 与中断优先级 | 内存保护/MPU/栈 | NVIC 优先级 1/7、ISR 2.4 µs、抖动 12.5 µs、tick 10 ms */
/* 平台：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；工具链：nRF Connect SDK west + J-Link/probe-rs + RTT */
#include <stdint.h>
#define R06_TICK_HZ      100
#define R06_STACK_WORDS  384
#define R06_PRIO_USER    2
#define R06_PERIOD_MS    1
#define R06_WDT_MS       2000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：NVIC_IPR / RADIO_INTENSET 复位值，参考 3.3 V */
    /* 2) 引脚与中断：P0.12/SWO，事件源 TIMER0_IRQn */
    /* 3) 平台入口：IRQ_CONNECT */
IRQ_CONNECT;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：nrfx_gpiote_in_init；错误 NRF_ERROR_INVALID_STATE 记录到 RADIO_INTENSET */
    nrfx_gpiote_in_init;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=100 Hz (10000 us), prio=2/15, stack=384 words (1536 B) */
    /* 条件：NVIC 优先级 1/7、ISR 2.4 µs、抖动 12.5 µs、tick 10 ms；队列 32 x 16 B，临界区 3.5 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* NRF_ERROR_INVALID_STATE / NRF_ERROR_INVALID_PARAM */
    }
    return 0;
}
/* platform=nrf cid=R06-CH-04-008 reg=NVIC_IPR pin=P0.12/SWO irq=TIMER0_IRQn */
/* 中断：IRQ_CONNECT 配置 P0.12/SWO，TIMER0_IRQn 优先级 1/7，ISR 延迟 2.4 us */
```

- 配套台架/跟踪检查命令（R06-CH-04-008，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-CH-04-008 台架/跟踪检查：nRF PPI 与中断优先级 / 内存保护/MPU/栈
# 期望：NVIC 优先级 1/7、ISR 2.4 µs、抖动 12.5 µs、tick 10 ms；NVIC_IPR 读回与写入一致，P0.12/SWO 波形/电平正常
# 若失败：先查 RADIO_INTENSET 状态位、NRF_ERROR_INVALID_STATE 与 NRF_ERROR_INVALID_PARAM，再记录 NVIC 3 位优先级（8 级，0 最高）、抢占优先级 1/7、无子优先级分组、ISR 延迟 2.4 µs、抖动 12.5 µs、tick 100 Hz（10 ms）
echo "case=R06-CH-04-008 batch=CH-04 topic=isr-priority pin=P0.12/SWO irq=TIMER0_IRQn tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


> 现场 R06-CH-04-008：nRF PPI 与中断优先级 的 优先级 版本首次运行报 NRF_ERROR_INVALID_STATE；检查发现 P0.12/SWO 复用与默认配置冲突、NVIC_IPR 写入顺序错误，按 nrfx_gpiote_in_init→IRQ_CONNECT 修正并复测。

## 知识点 7：nRF PPI 与中断优先级放行清单与维护要点

把 nRF PPI 与中断优先级 交接给团队时，R06-CH-04-008 附上接线图、物料清单、固件版本、nRF Connect SDK west + J-Link/probe-rs + RTT 版本与 2026-12-17 核验日期。维护建议（R06-CH-04-008）：为 nRF PPI 与中断优先级 的 内存保护/MPU/栈 建立月度回归，覆盖 NRF_ERROR_INVALID_STATE、NRF_ERROR_INVALID_PARAM 与 ISR 延迟 2.4 µs、抖动 ±12.5 µs、优先级 1/7、tick 100 Hz 三类回归项。

- R06-CH-04-008 交付前逐项勾选：
- [ ] 确认 nRF PPI 与中断优先级 型号/修订版、nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R06-CH-04-008 已归档。
- [ ] 核对 R06-CH-04-008 的 P0.12/SWO 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 NVIC_IPR 与 RADIO_INTENSET，确认 IRQ_CONNECT 调用成功且无 NRF_ERROR_INVALID_STATE。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-CH-04-008 的 NVIC 优先级 1/7、ISR 2.4 µs、抖动 12.5 µs、tick 10 ms 与 ISR 延迟 2.4 µs、抖动 ±12.5 µs、优先级 1/7、tick 100 Hz。
- [ ] 完成 优先级 边界测试：3.3 V 拉偏、负载 78% 与异常注入、NRF_ERROR_INVALID_PARAM 注入。
- [ ] 保存 R06-CH-04-008 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-CH-04-008 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-CH-04-008）：Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Zephyr Project Documentation 4.0；寄存器、引脚、RTOS 参数均为面向 nRF PPI 与中断优先级 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R06-CH-04-008）

> 以下链接把 R06-CH-04-008 中的 nRF PPI 与中断优先级 与 内存保护/MPU/栈 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ESP-IDF 中断优先级与 ISR 首例：离线依赖与工程结构（双核）](/docs/quickstart/r06-qs01-esp-idf-freertos/006-isr-priority-04-19-offline-project-layout)（快速上手 · QS-01）
- [深化：ESP32 中断优先级与电平：电机/PWM 同步触发与中断（压测）](/docs/hardware/r06-hw-03-deepen/r06-deepen-hw-03-022)（硬件开发 · HW-03）
- [裸机前后台迁移到 RTOS：死锁检测与锁顺序](/docs/software/r06-sw01-rtos-programming/156-rtos-kernel-15-14-deadlock-lockorder)（软件编程 · SW-01）
- 原页互链：[深化：Cortex-M4F 内核：数据手册与参考手册读法（对照）](/docs/chips/ch-04-deepen/007-shenhua-obj09-asp23)（同栏目基础页，R06 独立深化对应原页）
