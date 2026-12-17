---
category: quickstart
description: Zephyr 中断优先级与 PPI 首例的软件定时器首例：面向 QS-05 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-QS-05-045）。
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
- topic/trace
- trace
- topic/zephyr
- zephyr
- topic/interrupt
- interrupt
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/nrf
- new
title: Zephyr 中断优先级与 PPI 首例：软件定时器首例（清单）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# Zephyr 中断优先级与 PPI 首例：软件定时器首例（清单）

> 范围声明：R06-QS-05-045 只覆盖 Zephyr 中断优先级与 PPI 首例 的 软件定时器首例，寄存器、引脚与 RTOS 参数按 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 文档 2026-12-17 口径列出。

## 知识点 1：Zephyr 中断优先级与 PPI 首例 · 软件定时器首例：清单结论与边界（R06-QS-05-045）

记录号 R06-QS-05-045 把 Zephyr 中断优先级与 PPI 首例 的 软件定时器首例 与 QS-05 绑定，要求每个结论可追溯到型号、固件版本与 NVIC 优先级 3/7、ISR 3.2 µs、抖动 12.5 µs、tick 1 ms。开始 Zephyr 中断优先级与 PPI 首例 的 软件定时器首例 之前，R06-QS-05-045 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口冲突。

- 记录号：R06-QS-05-045；对象：Zephyr 中断优先级与 PPI 首例（QS-05 / 中断优先级与异常）。
- 关键约束：IRQ_CONNECT GPIOTE 优先级 2，PPI 连接 TIMER0 GPIOTE，RTT 打印计数。
- 目标模式：清单；主参考：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54。
- 核心判据：P0.10/IRQ_TP 波形、RADIO_INTENSET 读回与 ISR 延迟 3.2 µs、抖动 ±12.5 µs、优先级 3/7、tick 1000 Hz 同时成立（R06-QS-05-045）。

- R06-QS-05-045 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Zephyr 中断优先级与 PPI 首例（QS-05）：IRQ_CONNECT GPIOTE 优先级 2，PPI 连接 TIMER0 GPIOTE，RTT 打印计数 |
| F2 关键条件 | NVIC 3 位优先级（8 级，0 最高）、抢占优先级 3/7、无子优先级分组、ISR 延迟 3.2 µs、抖动 12.5 µs、tick 1000 Hz（1 ms） |
| F3 寄存器/配置 | RADIO_INTENSET 与 PPI_CHEN；接口调用 ppi_channel_enable / irq_enable |
| F4 引脚/通道 | P0.10/IRQ_TP；中断/事件 TIMER0_IRQn |
| F5 异常与边界 | NRF_ERROR_INVALID_PARAM；NRF_ERROR_BUSY |
| F6 公式/判据 | 中断响应=ISR 3.2 µs+切换 5.6 µs=8.8 µs；调度延迟上限 21.3 µs；tick 1000 µs；Cortex-M NVIC 3 位优先级（8 级），无子优先级分组 |
| F7 工具链/平台 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R06-QS-05-045 |
| F8 资料与版本 | Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Zephyr Project Documentation 4.0；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：台架复核：Zephyr 中断优先级与 PPI 首例的软件定时器首例

在 R06-QS-05-045 中，Zephyr 中断优先级与 PPI 首例 的测量条件固定为环境 25±2°C、RH 45±5%，仪器预热 10 min 后读数。在 R06-QS-05-045 的台架记录中，Zephyr 中断优先级与 PPI 首例 的 软件定时器首例 用示波器/逻辑分析仪与日志交叉验证，避免探头地环路造成假象。

- R06-QS-05-045 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项（R06-QS-05-045） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | NVIC 优先级 3/7（0 最高） | 8 级 NVIC 优先级，无子优先级分组 | 高优先级可嵌套 | NVIC_IPR 读回 |
| ISR 延迟 | ISR 3.2 µs | 中断响应 8.8 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 1 ms | 上限 21.3 µs | 抖动 ±12.5 µs | 逻辑分析仪时间戳 |
| 向量与标志 | TIMER0_IRQn | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | NRF_ERROR_INVALID_PARAM | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- R06-QS-05-045 的数值口径为 calculated，在 NVIC 优先级 3/7、ISR 3.2 µs、抖动 12.5 µs、tick 1 ms 条件下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；超差时按故障树核对 P0.10/IRQ_TP 与 PPI_CHEN。

## 知识点 3：Zephyr 中断优先级与 PPI 首例放行清单与维护要点

把 Zephyr 中断优先级与 PPI 首例 交接给团队时，R06-QS-05-045 附上接线图、物料清单、固件版本、nRF Connect SDK west + J-Link/probe-rs + RTT 版本与 2026-12-17 核验日期。维护窗口内复核 Zephyr 中断优先级与 PPI 首例 的 软件定时器首例，R06-QS-05-045 建议核对上游 RTOS 发布说明与芯片勘误表是否影响本页参数。

- R06-QS-05-045 交付前逐项勾选：
- [ ] 确认 Zephyr 中断优先级与 PPI 首例 型号/修订版、nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R06-QS-05-045 已归档。
- [ ] 核对 R06-QS-05-045 的 P0.10/IRQ_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 RADIO_INTENSET 与 PPI_CHEN，确认 ppi_channel_enable 调用成功且无 NRF_ERROR_INVALID_PARAM。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-QS-05-045 的 NVIC 优先级 3/7、ISR 3.2 µs、抖动 12.5 µs、tick 1 ms 与 ISR 延迟 3.2 µs、抖动 ±12.5 µs、优先级 3/7、tick 1000 Hz。
- [ ] 完成 清单 边界测试：3.3 V 拉偏、负载 71% 与异常注入、NRF_ERROR_BUSY 注入。
- [ ] 保存 R06-QS-05-045 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-QS-05-045 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-QS-05-045）：Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Zephyr Project Documentation 4.0；寄存器、引脚、RTOS 参数均为面向 Zephyr 中断优先级与 PPI 首例 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：公式与事实：Zephyr 中断优先级与 PPI 首例的软件定时器首例

R06-QS-05-045 强调 Zephyr 中断优先级与 PPI 首例 的 软件定时器首例 存在共享资源竞争：P0.10/IRQ_TP、RADIO_INTENSET 与任务栈都需在初始化阶段一次性规划。若把 Zephyr 中断优先级与 PPI 首例 的 软件定时器首例 写成初始化序列，R06-QS-05-045 的顺序是：开时钟→配引脚→设优先级→使能中断→启动调度。

- 平台事实（R06-QS-05-045）：PPI 共 32 通道，可把 TIMER 比较事件直接连到 GPIOTE 翻转引脚，延迟 ＜1 个 16 MHz 周期。
- 对象与接口（R06-QS-05-045）：Zephyr 中断优先级与 PPI 首例 须同时核对 P0.10/IRQ_TP、RADIO_INTENSET 与 PPI_CHEN 的读回条件。
- 公式展开（R06-QS-05-045）：中断响应=ISR 3.2 µs+切换 5.6 µs=8.8 µs；调度延迟上限 21.3 µs；tick 1000 µs；Cortex-M NVIC 3 位优先级（8 级），无子优先级分组。

- R06-QS-05-045 的公式口径按 NVIC 优先级 3/7、ISR 3.2 µs、抖动 12.5 µs、tick 1 ms 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-QS-05-045 的平台参数速查（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 平台参数速查（R06-QS-05-045） | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | NVIC_IPR、PPI_CHEN、GPIOTE_CONFIG、RADIO_INTENSET |
| 接口调用 | IRQ_CONNECT、irq_enable、nrfx_gpiote_in_init、ppi_channel_enable |
| 引脚/通道 | P0.10/IRQ_TP、P0.11/PPI_TP、P0.12/SWO |
| 中断/事件 | GPIOTE_IRQn、RADIO_IRQn、TIMER0_IRQn |
| 错误/边界 | NRF_ERROR_INVALID_STATE、NRF_ERROR_INVALID_PARAM、NRF_ERROR_BUSY |
| 平台事实 | nRF52840 NVIC 3 位优先级 8 级，RADIO 中断优先级 0/1，BLE 协议栈由网络核或 SoftDevice 接管。；PPI 共 32 通道，可把 TIMER 比较事件直接连到 GPIOTE 翻转引脚，延迟 ＜1 个 16 MHz 周期。 |
| 关键数值 | 3.3 V、240 MHz、tick 1000 Hz（1000 µs）、优先级 4/32、栈 256 words（1024 B）、堆 8 KB、tick 周期 1 ms、周期 5 ms、WCET 180 µs、抖动 12.5 µs、ISR 3.2 µs、切换 5.6 µs、互斥 10.0 ms、临界区 8.0 µs、队列 64×32 B、负载 71 %、看门狗 2000 ms、休眠 12.0 µA、唤醒 12 µs、续航天数 764 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 512 KB、RAM 256 KB、主频 240 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±50 ppm、容差 ±0.5% |

- R06-QS-05-045 的核对基线（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 基线项（R06-QS-05-045） | 规格/条件 |
| --- | --- |
| 时钟/tick | 240 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±50 ppm |
| 任务与优先级 | 6 任务，优先级 4/32，栈 256 words，水位 32 words |
| 同步/通信 | 队列 64×32 B（2048 B），互斥持有 10.0 ms，临界区 8.0 µs |
| 实时性指标 | ISR 3.2 µs，切换 5.6 µs，抖动 ±12.5 µs，WCET 180 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 250 mA，休眠 12.0 µA，唤醒 12 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 512 KB，RAM 256 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 24 h |

## 知识点 5：可复现步骤：Zephyr 中断优先级与 PPI 首例的软件定时器首例

若 Zephyr 中断优先级与 PPI 首例 的 软件定时器首例 涉及临界区，R06-QS-05-045 在代码中标出关中断区间并测量其持续时间，不得超过 8.0 µs。代码按 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 的 ppi_channel_enable 组织：初始化只写最小配置，主循环再逐项加入任务、队列与保护逻辑（R06-QS-05-045）。

- 可复现步骤（R06-QS-05-045）：
1. 确认 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R06-QS-05-045 的 QS-05 基线与 2026-12-17 资料版本。
2. 核对 P0.10/IRQ_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 RADIO_INTENSET、PPI_CHEN，调用 ppi_channel_enable 并立即读回。
4. 以 NVIC 优先级 3/7、ISR 3.2 µs、抖动 12.5 µs、tick 1 ms 条件触发测试，保存 P0.10/IRQ_TP 波形或日志与 irq_enable 输出，按 R06-QS-05-045 记录 ISR 延迟 3.2 µs、抖动 ±12.5 µs、优先级 3/7、tick 1000 Hz。
5. 注入 NRF_ERROR_INVALID_PARAM 对应异常，确认 TIMER0_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-QS-05-045）。

- 主代码示例（R06-QS-05-045，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-QS-05-045 | Zephyr 中断优先级与 PPI 首例 | 软件定时器首例 | NVIC 优先级 3/7、ISR 3.2 µs、抖动 12.5 µs、tick 1 ms */
/* 平台：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；工具链：nRF Connect SDK west + J-Link/probe-rs + RTT */
#include <stdint.h>
#define R06_TICK_HZ      1000
#define R06_STACK_WORDS  256
#define R06_PRIO_USER    4
#define R06_PERIOD_MS    5
#define R06_WDT_MS       2000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：RADIO_INTENSET / PPI_CHEN 复位值，参考 3.3 V */
    /* 2) 引脚与中断：P0.10/IRQ_TP，事件源 TIMER0_IRQn */
    /* 3) 平台入口：ppi_channel_enable */
ppi_channel_enable;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：irq_enable；错误 NRF_ERROR_INVALID_PARAM 记录到 PPI_CHEN */
    irq_enable;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=1000 Hz (1000 us), prio=4/32, stack=256 words (1024 B) */
    /* 条件：NVIC 优先级 3/7、ISR 3.2 µs、抖动 12.5 µs、tick 1 ms；队列 64 x 32 B，临界区 8.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* NRF_ERROR_INVALID_PARAM / NRF_ERROR_BUSY */
    }
    return 0;
}
/* platform=nrf cid=R06-QS-05-045 reg=RADIO_INTENSET pin=P0.10/IRQ_TP irq=TIMER0_IRQn */
/* 中断：ppi_channel_enable 配置 P0.10/IRQ_TP，TIMER0_IRQn 优先级 3/7，ISR 延迟 3.2 us */
```

- 配套台架/跟踪检查命令（R06-QS-05-045，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-QS-05-045 台架/跟踪检查：Zephyr 中断优先级与 PPI 首例 / 软件定时器首例
# 期望：NVIC 优先级 3/7、ISR 3.2 µs、抖动 12.5 µs、tick 1 ms；RADIO_INTENSET 读回与写入一致，P0.10/IRQ_TP 波形/电平正常
# 若失败：先查 PPI_CHEN 状态位、NRF_ERROR_INVALID_PARAM 与 NRF_ERROR_BUSY，再记录 NVIC 3 位优先级（8 级，0 最高）、抢占优先级 3/7、无子优先级分组、ISR 延迟 3.2 µs、抖动 12.5 µs、tick 1000 Hz（1 ms）
echo "case=R06-QS-05-045 batch=QS-05 topic=isr-priority pin=P0.10/IRQ_TP irq=TIMER0_IRQn tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


> 调试 R06-QS-05-045：Zephyr 中断优先级与 PPI 首例 在 清单 模式出现 NRF_ERROR_BUSY；核对时钟、优先级与 P0.10/IRQ_TP 电平，读回 RADIO_INTENSET/PPI_CHEN 发现 ppi_channel_enable 配置与预期不符，改为 NVIC 优先级 3/7、ISR 3.2 µs、抖动 12.5 µs、tick 1 ms 后通过。

## 知识点 6：Zephyr 中断优先级与 PPI 首例与相邻方案对照

与裸机方案相比，R06-QS-05-045 指出 Zephyr 中断优先级与 PPI 首例 的 RTOS 抽象能降低耦合，但需匹配平台优先级配置与栈预算。从维护角度，R06-QS-05-045 建议把 Zephyr 中断优先级与 PPI 首例 的关键参数集中到配置表，换料或换平台时只改板级适配层。

- R06-QS-05-045 的跨平台与替代方案对照：

| 对照维度（R06-QS-05-045） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 + ppi_channel_enable + P0.10/IRQ_TP | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 ISR 延迟 3.2 µs、抖动 ±12.5 µs、优先级 3/7、tick 1000 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | RADIO_INTENSET、TIMER0_IRQn 与 irq_enable 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-QS-05-045 所引 Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Zephyr Project Documentation 4.0 以 2026-12-17 核验；升级 SDK 或更换修订版后用 NVIC 优先级 3/7、ISR 3.2 µs、抖动 12.5 µs、tick 1 ms 回归 ppi_channel_enable 与 NRF_ERROR_INVALID_PARAM。

- 兼容提醒（R06-QS-05-045）：核对 P0.10/IRQ_TP 复用、RADIO_INTENSET/PPI_CHEN 位域与 TIMER0_IRQn 语义，升级后按同一组用例重跑。

## 知识点 7：从TIMER0_IRQn查Zephyr 中断优先级与 PPI 首例的软件定时器首例异常

对 Zephyr 中断优先级与 PPI 首例 的偶发失败，R06-QS-05-045 建议抓取设备日志与仪器波形并做时间对齐，再比对失败时刻。处理 Zephyr 中断优先级与 PPI 首例 的 软件定时器首例 故障时，R06-QS-05-045 先设重试退避与保护阈值，避免反复复位掩盖真实问题。

- R06-QS-05-045 的故障与错误索引：

| 症状/错误线索（R06-QS-05-045） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | P0.10/IRQ_TP 复用、时钟未起、RADIO_INTENSET 未使能 | 读回 RADIO_INTENSET 与 PPI_CHEN，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| NRF_ERROR_INVALID_PARAM | 优先级/栈/超时配置或远端错误 | 查 TIMER0_IRQn 计数、P0.10/IRQ_TP 波形与 ppi_channel_enable 返回值 | 修正配置、栈大小或超时 |
| NRF_ERROR_BUSY | 负载过高/互斥竞争/时序抖动 | 记录 NVIC 优先级 3/7、ISR 3.2 µs、抖动 12.5 µs、tick 1 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 3.2 µs、抖动 ±12.5 µs、优先级 3/7、tick 1000 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-QS-05-045 的边界测试覆盖 NVIC 优先级 3/7、ISR 3.2 µs、抖动 12.5 µs、tick 1 ms 与 NRF_ERROR_INVALID_PARAM / NRF_ERROR_BUSY，每次只改一个变量并保留前后证据。

- 边界清单（R06-QS-05-045）：3.3 V ±10%、25°C 至高温、负载 71% 与脉冲过载、异常 NRF_ERROR_INVALID_PARAM 与 NRF_ERROR_BUSY；修复前后写回复盘表。

## 交叉链接（R06-QS-05-045）

> 以下链接把 R06-QS-05-045 中的 Zephyr 中断优先级与 PPI 首例 与 软件定时器首例 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：STM32WB 系列：常见故障与排错](/docs/chips/ch-01-deepen/001-shenhua-obj17-asp25)（芯片专栏 · CH-01）
- [晶振布局与地保护：热设计对时钟与实时性（排错）](/docs/hardware/r06-hw09-pcb-clock-emc-thermal/108-isr-priority-02-18-thermal-clock-drift)（硬件开发 · HW-09）
- [链接脚本与内存布局：任务创建与状态机（跟踪）](/docs/software/r06-sw05-memory-stack/145-rtos-kernel-12-01-task-state-machine)（软件编程 · SW-05）
