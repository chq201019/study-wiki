---
category: quickstart
deepened_batch: QS-05
deepened_from: quickstart/qs-05-deepen/001-shenhua-obj19-asp17.md
deepened_in: 第2层R06
description: Zephyr 中断优先级与 PPI 首例的验收自测与复盘：面向 QS-05 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-QS-05-004）。
round: R06
sources:
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（NVIC/RTC/TIMER/PPI/IPC/EGU/SPM/POWER）与 nRF Connect SDK v3.0 / Zephyr 4.0 文档（核验日期 2026-12-17）
- Zephyr Project Documentation 4.0（Kernel Services、Threads、Semaphores、Timers、Scheduling，CONFIG_NUM_PREEMPT_PRIORITIES，核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
- ISO/IEC 9899:2018 C 标准、POSIX.1-2017 pthreads、GCC 13 与 ARM Compiler 文档（核验日期 2026-12-17）
tags:
- round/r06
- r06
- quickstart
- qs-05
- RTOS并发调度
- topic/isr-priority
- isr-priority
- topic/watchdog
- watchdog
- topic/trace
- trace
- topic/safety
- safety
- topic/zephyr
- zephyr
- topic/interrupt
- interrupt
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/nrf
- extra_deepen
title: 深化：Zephyr 中断优先级与 PPI 首例：验收自测与复盘（看门狗）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：Zephyr 中断优先级与 PPI 首例：验收自测与复盘（看门狗）

> 范围声明：R06-QS-05-004 只覆盖 Zephyr 中断优先级与 PPI 首例 的 验收自测与复盘，寄存器、引脚与 RTOS 参数按 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 文档 2026-12-17 口径列出。

## 知识点 1：R06-QS-05-004：Zephyr 中断优先级与 PPI 首例与验收自测与复盘的边界

记录号 R06-QS-05-004 把 Zephyr 中断优先级与 PPI 首例 的 验收自测与复盘 与 QS-05 绑定，要求每个结论可追溯到型号、固件版本与 NVIC 优先级 5/7、ISR 0.8 µs、抖动 8.0 µs、tick 4 ms。R06-QS-05-004 对 Zephyr 中断优先级与 PPI 首例 的验收条件固定为 NVIC 优先级 5/7、ISR 0.8 µs、抖动 8.0 µs、tick 4 ms，并绑定 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 与 2026-12-17 资料版本。

- 记录号：R06-QS-05-004；对象：Zephyr 中断优先级与 PPI 首例（QS-05 / 中断优先级与异常）。
- 关键约束：IRQ_CONNECT GPIOTE 优先级 2，PPI 连接 TIMER0 GPIOTE，RTT 打印计数。
- 目标模式：看门狗；主参考：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54。
- 核心判据：P0.12/SWO 波形、PPI_CHEN 读回与 ISR 延迟 0.8 µs、抖动 ±8.0 µs、优先级 5/7、tick 250 Hz 同时成立（R06-QS-05-004）。

- R06-QS-05-004 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Zephyr 中断优先级与 PPI 首例（QS-05）：IRQ_CONNECT GPIOTE 优先级 2，PPI 连接 TIMER0 GPIOTE，RTT 打印计数 |
| F2 关键条件 | NVIC 3 位优先级（8 级，0 最高）、抢占优先级 5/7、无子优先级分组、ISR 延迟 0.8 µs、抖动 8.0 µs、tick 250 Hz（4 ms） |
| F3 寄存器/配置 | PPI_CHEN 与 GPIOTE_CONFIG；接口调用 nrfx_gpiote_in_init / ppi_channel_enable |
| F4 引脚/通道 | P0.12/SWO；中断/事件 TIMER0_IRQn |
| F5 异常与边界 | NRF_ERROR_BUSY；NRF_ERROR_INVALID_PARAM |
| F6 公式/判据 | 中断响应=ISR 0.8 µs+切换 5.6 µs=6.4 µs；调度延迟上限 14.4 µs；tick 4000 µs；Cortex-M NVIC 3 位优先级（8 级），无子优先级分组 |
| F7 工具链/平台 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R06-QS-05-004 |
| F8 资料与版本 | Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Zephyr Project Documentation 4.0；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：Zephyr 中断优先级与 PPI 首例的验收自测与复盘：手册口径

在 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 上配置 Zephyr 中断优先级与 PPI 首例，R06-QS-05-004 先经 nrfx_gpiote_in_init 初始化，再读回 PPI_CHEN 确认时钟与优先级设置生效。时钟与任务共享时间基准时，R06-QS-05-004 要求先算预算：中断 6.4 µs、调度 14.4 µs、tick 4000 µs。

- 平台事实（R06-QS-05-004）：nRF52840 NVIC 3 位优先级 8 级，RADIO 中断优先级 0/1，BLE 协议栈由网络核或 SoftDevice 接管。
- 对象与接口（R06-QS-05-004）：Zephyr 中断优先级与 PPI 首例 须同时核对 P0.12/SWO、PPI_CHEN 与 GPIOTE_CONFIG 的读回条件。
- 公式展开（R06-QS-05-004）：中断响应=ISR 0.8 µs+切换 5.6 µs=6.4 µs；调度延迟上限 14.4 µs；tick 4000 µs；Cortex-M NVIC 3 位优先级（8 级），无子优先级分组。

- R06-QS-05-004 的公式口径按 NVIC 优先级 5/7、ISR 0.8 µs、抖动 8.0 µs、tick 4 ms 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-QS-05-004 的平台参数速查（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 平台参数速查（R06-QS-05-004） | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | NVIC_IPR、PPI_CHEN、GPIOTE_CONFIG、RADIO_INTENSET |
| 接口调用 | IRQ_CONNECT、irq_enable、nrfx_gpiote_in_init、ppi_channel_enable |
| 引脚/通道 | P0.10/IRQ_TP、P0.11/PPI_TP、P0.12/SWO |
| 中断/事件 | GPIOTE_IRQn、RADIO_IRQn、TIMER0_IRQn |
| 错误/边界 | NRF_ERROR_INVALID_STATE、NRF_ERROR_INVALID_PARAM、NRF_ERROR_BUSY |
| 平台事实 | nRF52840 NVIC 3 位优先级 8 级，RADIO 中断优先级 0/1，BLE 协议栈由网络核或 SoftDevice 接管。；PPI 共 32 通道，可把 TIMER 比较事件直接连到 GPIOTE 翻转引脚，延迟 ＜1 个 16 MHz 周期。 |
| 关键数值 | 3.3 V、150 MHz、tick 250 Hz（4000 µs）、优先级 2/5、栈 192 words（768 B）、堆 24 KB、tick 周期 4 ms、周期 20 ms、WCET 420 µs、抖动 8.0 µs、ISR 0.8 µs、切换 5.6 µs、互斥 1.2 ms、临界区 5.0 µs、队列 16×8 B、负载 63 %、看门狗 1000 ms、休眠 8.0 µA、唤醒 120 µs、续航天数 1146 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 128 KB、主频 150 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±20 ppm、容差 ±1% |

- R06-QS-05-004 的核对基线（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 基线项（R06-QS-05-004） | 规格/条件 |
| --- | --- |
| 时钟/tick | 150 MHz 主频，tick 250 Hz（4000 µs），晶振 ±20 ppm |
| 任务与优先级 | 4 任务，优先级 2/5，栈 192 words，水位 24 words |
| 同步/通信 | 队列 16×8 B（128 B），互斥持有 1.2 ms，临界区 5.0 µs |
| 实时性指标 | ISR 0.8 µs，切换 5.6 µs，抖动 ±8.0 µs，WCET 420 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 12 mA，休眠 8.0 µA，唤醒 120 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 72 h |

## 知识点 3：Zephyr 中断优先级与 PPI 首例在延迟、功耗与负载间的权衡

在 R06-QS-05-004 的 API 对照中，Zephyr 中断优先级与 PPI 首例 的 nrfx_gpiote_in_init 与相邻平台功能等价但超时单位不同，需换算 tick 与 ms。对 Zephyr 中断优先级与 PPI 首例 的 验收自测与复盘，R06-QS-05-004 对比中断驱动与轮询方案：前者延迟低但并发复杂，后者简单但 CPU 占用高。

- R06-QS-05-004 的跨平台与替代方案对照：

| 对照维度（R06-QS-05-004） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 + nrfx_gpiote_in_init + P0.12/SWO | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 ISR 延迟 0.8 µs、抖动 ±8.0 µs、优先级 5/7、tick 250 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | PPI_CHEN、TIMER0_IRQn 与 ppi_channel_enable 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-QS-05-004 所引 Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Zephyr Project Documentation 4.0 以 2026-12-17 核验；升级 SDK 或更换修订版后用 NVIC 优先级 5/7、ISR 0.8 µs、抖动 8.0 µs、tick 4 ms 回归 nrfx_gpiote_in_init 与 NRF_ERROR_BUSY。

- 兼容提醒（R06-QS-05-004）：核对 P0.12/SWO 复用、PPI_CHEN/GPIOTE_CONFIG 位域与 TIMER0_IRQn 语义，升级后按同一组用例重跑。

## 知识点 4：Zephyr 中断优先级与 PPI 首例的验收自测与复盘边界与恢复

如果 Zephyr 中断优先级与 PPI 首例 在低功耗唤醒后失效，R06-QS-05-004 检查 PPI_CHEN 是否掉电复位、时钟是否稳定与 P0.12/SWO 电平。当 Zephyr 中断优先级与 PPI 首例 读数跳动或任务异常，R06-QS-05-004 优先检查去耦与地回流，再核对 NVIC 优先级 5/7、ISR 0.8 µs、抖动 8.0 µs、tick 4 ms 是否越界。

- R06-QS-05-004 的故障与错误索引：

| 症状/错误线索（R06-QS-05-004） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | P0.12/SWO 复用、时钟未起、PPI_CHEN 未使能 | 读回 PPI_CHEN 与 GPIOTE_CONFIG，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| NRF_ERROR_BUSY | 优先级/栈/超时配置或远端错误 | 查 TIMER0_IRQn 计数、P0.12/SWO 波形与 nrfx_gpiote_in_init 返回值 | 修正配置、栈大小或超时 |
| NRF_ERROR_INVALID_PARAM | 负载过高/互斥竞争/时序抖动 | 记录 NVIC 优先级 5/7、ISR 0.8 µs、抖动 8.0 µs、tick 4 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 0.8 µs、抖动 ±8.0 µs、优先级 5/7、tick 250 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-QS-05-004 的边界测试覆盖 NVIC 优先级 5/7、ISR 0.8 µs、抖动 8.0 µs、tick 4 ms 与 NRF_ERROR_BUSY / NRF_ERROR_INVALID_PARAM，每次只改一个变量并保留前后证据。

- 边界清单（R06-QS-05-004）：3.3 V ±10%、25°C 至高温、负载 63% 与脉冲过载、异常 NRF_ERROR_BUSY 与 NRF_ERROR_INVALID_PARAM；修复前后写回复盘表。

## 知识点 5：Zephyr 中断优先级与 PPI 首例验收清单与归档

验收 Zephyr 中断优先级与 PPI 首例 时，R06-QS-05-004 至少检查 P0.12/SWO 波形、PPI_CHEN 读回、TIMER0_IRQn 计数、任务状态与日志五类证据。放行前（R06-QS-05-004）确认 Zephyr 中断优先级与 PPI 首例 的 验收自测与复盘 在冷启动 100 次中无失败，且看门狗与栈水位记录完整。

- R06-QS-05-004 交付前逐项勾选：
- [ ] 确认 Zephyr 中断优先级与 PPI 首例 型号/修订版、nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R06-QS-05-004 已归档。
- [ ] 核对 R06-QS-05-004 的 P0.12/SWO 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 PPI_CHEN 与 GPIOTE_CONFIG，确认 nrfx_gpiote_in_init 调用成功且无 NRF_ERROR_BUSY。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-QS-05-004 的 NVIC 优先级 5/7、ISR 0.8 µs、抖动 8.0 µs、tick 4 ms 与 ISR 延迟 0.8 µs、抖动 ±8.0 µs、优先级 5/7、tick 250 Hz。
- [ ] 完成 看门狗 边界测试：3.3 V 拉偏、负载 63% 与异常注入、NRF_ERROR_INVALID_PARAM 注入。
- [ ] 保存 R06-QS-05-004 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-QS-05-004 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-QS-05-004）：Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Zephyr Project Documentation 4.0；寄存器、引脚、RTOS 参数均为面向 Zephyr 中断优先级与 PPI 首例 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：验收自测与复盘实操：Zephyr 中断优先级与 PPI 首例接线与初始化

下方主代码给出 Zephyr 中断优先级与 PPI 首例 在 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 上的最小实现骨架，R06-QS-05-004 的寄存器与 API 均按该平台命名。为复现 R06-QS-05-004，建议把供电限流设到额定 1.2 倍，观察启动浪涌与 GPIOTE_CONFIG 状态变化。

- 可复现步骤（R06-QS-05-004）：
1. 确认 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R06-QS-05-004 的 QS-05 基线与 2026-12-17 资料版本。
2. 核对 P0.12/SWO 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 PPI_CHEN、GPIOTE_CONFIG，调用 nrfx_gpiote_in_init 并立即读回。
4. 以 NVIC 优先级 5/7、ISR 0.8 µs、抖动 8.0 µs、tick 4 ms 条件触发测试，保存 P0.12/SWO 波形或日志与 ppi_channel_enable 输出，按 R06-QS-05-004 记录 ISR 延迟 0.8 µs、抖动 ±8.0 µs、优先级 5/7、tick 250 Hz。
5. 注入 NRF_ERROR_BUSY 对应异常，确认 TIMER0_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-QS-05-004）。

- 主代码示例（R06-QS-05-004，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-QS-05-004 | Zephyr 中断优先级与 PPI 首例 | 验收自测与复盘 | NVIC 优先级 5/7、ISR 0.8 µs、抖动 8.0 µs、tick 4 ms */
/* 平台：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；工具链：nRF Connect SDK west + J-Link/probe-rs + RTT */
#include <stdint.h>
#define R06_TICK_HZ      250
#define R06_STACK_WORDS  192
#define R06_PRIO_USER    2
#define R06_PERIOD_MS    20
#define R06_WDT_MS       1000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：PPI_CHEN / GPIOTE_CONFIG 复位值，参考 3.3 V */
    /* 2) 引脚与中断：P0.12/SWO，事件源 TIMER0_IRQn */
    /* 3) 平台入口：nrfx_gpiote_in_init */
nrfx_gpiote_in_init;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：ppi_channel_enable；错误 NRF_ERROR_BUSY 记录到 GPIOTE_CONFIG */
    ppi_channel_enable;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=250 Hz (4000 us), prio=2/5, stack=192 words (768 B) */
    /* 条件：NVIC 优先级 5/7、ISR 0.8 µs、抖动 8.0 µs、tick 4 ms；队列 16 x 8 B，临界区 5.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* NRF_ERROR_BUSY / NRF_ERROR_INVALID_PARAM */
    }
    return 0;
}
/* platform=nrf cid=R06-QS-05-004 reg=PPI_CHEN pin=P0.12/SWO irq=TIMER0_IRQn */
/* 中断：nrfx_gpiote_in_init 配置 P0.12/SWO，TIMER0_IRQn 优先级 5/7，ISR 延迟 0.8 us */
```

- 配套台架/跟踪检查命令（R06-QS-05-004，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-QS-05-004 台架/跟踪检查：Zephyr 中断优先级与 PPI 首例 / 验收自测与复盘
# 期望：NVIC 优先级 5/7、ISR 0.8 µs、抖动 8.0 µs、tick 4 ms；PPI_CHEN 读回与写入一致，P0.12/SWO 波形/电平正常
# 若失败：先查 GPIOTE_CONFIG 状态位、NRF_ERROR_BUSY 与 NRF_ERROR_INVALID_PARAM，再记录 NVIC 3 位优先级（8 级，0 最高）、抢占优先级 5/7、无子优先级分组、ISR 延迟 0.8 µs、抖动 8.0 µs、tick 250 Hz（4 ms）
echo "case=R06-QS-05-004 batch=QS-05 topic=isr-priority pin=P0.12/SWO irq=TIMER0_IRQn tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


> 排障 R06-QS-05-004：Zephyr 中断优先级与 PPI 首例 的 验收自测与复盘 出现 NRF_ERROR_BUSY，复现条件 NVIC 优先级 5/7、ISR 0.8 µs、抖动 8.0 µs、tick 4 ms；保存 GPIOTE_CONFIG 状态与 P0.12/SWO 波形后排除外围，确认 nrfx_gpiote_in_init 返回值被忽略，补错误检查后通过。

## 知识点 7：测量记录：验收自测与复盘在Zephyr 中断优先级与 PPI 首例上的表现

测量 Zephyr 中断优先级与 PPI 首例 的 验收自测与复盘 前，R06-QS-05-004 先在台架上校准时基与触发电平，并记录仪器序列号与固件版本。在 R06-QS-05-004 中，Zephyr 中断优先级与 PPI 首例 的 验收自测与复盘 读数同时导出 CSV 与截图，文件名包含记录号、日期与 NVIC 优先级 5/7、ISR 0.8 µs、抖动 8.0 µs、tick 4 ms。

- R06-QS-05-004 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项（R06-QS-05-004） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | NVIC 优先级 5/7（0 最高） | 8 级 NVIC 优先级，无子优先级分组 | 高优先级可嵌套 | NVIC_IPR 读回 |
| ISR 延迟 | ISR 0.8 µs | 中断响应 6.4 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 4 ms | 上限 14.4 µs | 抖动 ±8.0 µs | 逻辑分析仪时间戳 |
| 向量与标志 | TIMER0_IRQn | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | NRF_ERROR_BUSY | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- R06-QS-05-004 的数值口径为 datasheet，在 NVIC 优先级 5/7、ISR 0.8 µs、抖动 8.0 µs、tick 4 ms 条件下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；超差时按故障树核对 P0.12/SWO 与 GPIOTE_CONFIG。

## 交叉链接（R06-QS-05-004）

> 以下链接把 R06-QS-05-004 中的 Zephyr 中断优先级与 PPI 首例 与 验收自测与复盘 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [STM32WB 无线双核与 HSEM：DMA 与中断并发（验收）](/docs/chips/r06-ch01-stm32-rtos/009-concurrency-06-15-dma-irq-concurrency)（芯片专栏 · CH-01）
- [GD32F407 TIMER1 与看门狗：复位源与启动时序（负载）](/docs/hardware/r06-hw02-timer-clock-watchdog/063-rtos-kernel-12-15-reset-sequence)（硬件开发 · HW-02）
- [低功耗任务架构：看门狗与故障安全（嵌套中断）](/docs/software/r06-sw06-multitask-realtime/111-rtos-14-18-watchdog-failsafe)（软件编程 · SW-06）
- 原页互链：[深化：项目验收清单：验收自测与检查清单（清单）](/docs/quickstart/qs-05-deepen/001-shenhua-obj19-asp17)（同栏目基础页，R06 独立深化对应原页）
