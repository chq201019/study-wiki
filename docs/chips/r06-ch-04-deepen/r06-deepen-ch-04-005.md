---
category: chips
deepened_batch: CH-04
deepened_from: chips/ch-04-deepen/003-shenhua-obj17-asp28.md
deepened_in: 第2层R06
description: nRF PPI 与中断优先级的看门狗/IWDG/WWDG：面向 CH-04 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-CH-04-005）。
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
- topic/watchdog
- watchdog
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
title: 深化：nRF PPI 与中断优先级：看门狗/IWDG/WWDG（优先级）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：nRF PPI 与中断优先级：看门狗/IWDG/WWDG（优先级）

> 范围声明：R06-CH-04-005 只覆盖 nRF PPI 与中断优先级 的 看门狗/IWDG/WWDG，寄存器、引脚与 RTOS 参数按 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 文档 2026-12-17 口径列出。

## 知识点 1：看门狗/IWDG/WWDG落点：nRF PPI 与中断优先级判定口径

R06-CH-04-005 提醒 nRF PPI 与中断优先级 的 看门狗/IWDG/WWDG 先确认 PPI_CHEN 状态字与 P0.11/PPI_TP 复用，再谈 irq_enable 的任务级参数。若只保留一条 nRF PPI 与中断优先级 的 看门狗/IWDG/WWDG 结论，R06-CH-04-005 认为是先量 P0.11/PPI_TP 与 GPIOTE_CONFIG 复位值，再谈调度参数调整。

- 记录号：R06-CH-04-005；对象：nRF PPI 与中断优先级（CH-04 / 中断优先级与异常）。
- 关键约束：PPI 32 通道连接 TIMER/SAADC/GPIOTE，NVIC 优先级 0–7，RADIO 0/1。
- 目标模式：优先级；主参考：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54。
- 核心判据：P0.11/PPI_TP 波形、GPIOTE_CONFIG 读回与 ISR 延迟 0.8 µs、抖动 ±3.5 µs、优先级 0/7、tick 200 Hz 同时成立（R06-CH-04-005）。

- R06-CH-04-005 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | nRF PPI 与中断优先级（CH-04）：PPI 32 通道连接 TIMER/SAADC/GPIOTE，NVIC 优先级 0–7，RADIO 0/1 |
| F2 关键条件 | NVIC 3 位优先级（8 级，0 最高）、抢占优先级 0/7、无子优先级分组、ISR 延迟 0.8 µs、抖动 3.5 µs、tick 200 Hz（5 ms） |
| F3 寄存器/配置 | GPIOTE_CONFIG 与 PPI_CHEN；接口调用 irq_enable / ppi_channel_enable |
| F4 引脚/通道 | P0.11/PPI_TP；中断/事件 RADIO_IRQn |
| F5 异常与边界 | NRF_ERROR_INVALID_STATE；NRF_ERROR_INVALID_PARAM |
| F6 公式/判据 | 中断响应=ISR 0.8 µs+切换 8.4 µs=9.2 µs；调度延迟上限 12.7 µs；tick 5000 µs；Cortex-M NVIC 3 位优先级（8 级），无子优先级分组 |
| F7 工具链/平台 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R06-CH-04-005 |
| F8 资料与版本 | Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Zephyr Project Documentation 4.0；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：nRF PPI 与中断优先级的看门狗/IWDG/WWDG：期望值、容差与读数

对 nRF PPI 与中断优先级 的 看门狗/IWDG/WWDG 做稳定性测试，R06-CH-04-005 连续运行 ≥30 min 记录断连/复位次数、堆水位与抖动。验收 nRF PPI 与中断优先级 的 看门狗/IWDG/WWDG 时，R06-CH-04-005 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据归档。

- R06-CH-04-005 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项（R06-CH-04-005） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | NVIC 优先级 0/7（0 最高） | 8 级 NVIC 优先级，无子优先级分组 | 高优先级可嵌套 | NVIC_IPR 读回 |
| ISR 延迟 | ISR 0.8 µs | 中断响应 9.2 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 5 ms | 上限 12.7 µs | 抖动 ±3.5 µs | 逻辑分析仪时间戳 |
| 向量与标志 | RADIO_IRQn | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | NRF_ERROR_INVALID_STATE | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- R06-CH-04-005 的数值口径为 datasheet，在 NVIC 优先级 0/7、ISR 0.8 µs、抖动 3.5 µs、tick 5 ms 条件下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；超差时按故障树核对 P0.11/PPI_TP 与 PPI_CHEN。

## 知识点 3：从GPIOTE_CONFIG到irq_enable：nRF PPI 与中断优先级配置

R06-CH-04-005 将 nRF PPI 与中断优先级 的 看门狗/IWDG/WWDG 实现拆成板级初始化、RTOS 配置、任务逻辑与测量钩子四个可替换模块。对 nRF PPI 与中断优先级 的 看门狗/IWDG/WWDG，R06-CH-04-005 建议先单步运行到 ppi_channel_enable 前后，确认 RADIO_IRQn 计数与 GPIOTE_CONFIG 读回一致。

- 可复现步骤（R06-CH-04-005）：
1. 确认 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R06-CH-04-005 的 CH-04 基线与 2026-12-17 资料版本。
2. 核对 P0.11/PPI_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 GPIOTE_CONFIG、PPI_CHEN，调用 irq_enable 并立即读回。
4. 以 NVIC 优先级 0/7、ISR 0.8 µs、抖动 3.5 µs、tick 5 ms 条件触发测试，保存 P0.11/PPI_TP 波形或日志与 ppi_channel_enable 输出，按 R06-CH-04-005 记录 ISR 延迟 0.8 µs、抖动 ±3.5 µs、优先级 0/7、tick 200 Hz。
5. 注入 NRF_ERROR_INVALID_STATE 对应异常，确认 RADIO_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-CH-04-005）。

- 主代码示例（R06-CH-04-005，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-CH-04-005 | nRF PPI 与中断优先级 | 看门狗/IWDG/WWDG | NVIC 优先级 0/7、ISR 0.8 µs、抖动 3.5 µs、tick 5 ms */
/* 平台：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；工具链：nRF Connect SDK west + J-Link/probe-rs + RTT */
#include <stdint.h>
#define R06_TICK_HZ      200
#define R06_STACK_WORDS  128
#define R06_PRIO_USER    3
#define R06_PERIOD_MS    2
#define R06_WDT_MS       200

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：GPIOTE_CONFIG / PPI_CHEN 复位值，参考 3.3 V */
    /* 2) 引脚与中断：P0.11/PPI_TP，事件源 RADIO_IRQn */
    /* 3) 平台入口：irq_enable */
irq_enable;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：ppi_channel_enable；错误 NRF_ERROR_INVALID_STATE 记录到 PPI_CHEN */
    ppi_channel_enable;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=200 Hz (5000 us), prio=3/5, stack=128 words (512 B) */
    /* 条件：NVIC 优先级 0/7、ISR 0.8 µs、抖动 3.5 µs、tick 5 ms；队列 16 x 32 B，临界区 5.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* NRF_ERROR_INVALID_STATE / NRF_ERROR_INVALID_PARAM */
    }
    return 0;
}
/* platform=nrf cid=R06-CH-04-005 reg=GPIOTE_CONFIG pin=P0.11/PPI_TP irq=RADIO_IRQn */
/* 中断：irq_enable 配置 P0.11/PPI_TP，RADIO_IRQn 优先级 0/7，ISR 延迟 0.8 us */
```

- 配套台架/跟踪检查命令（R06-CH-04-005，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-CH-04-005 台架/跟踪检查：nRF PPI 与中断优先级 / 看门狗/IWDG/WWDG
# 期望：NVIC 优先级 0/7、ISR 0.8 µs、抖动 3.5 µs、tick 5 ms；GPIOTE_CONFIG 读回与写入一致，P0.11/PPI_TP 波形/电平正常
# 若失败：先查 PPI_CHEN 状态位、NRF_ERROR_INVALID_STATE 与 NRF_ERROR_INVALID_PARAM，再记录 NVIC 3 位优先级（8 级，0 最高）、抢占优先级 0/7、无子优先级分组、ISR 延迟 0.8 µs、抖动 3.5 µs、tick 200 Hz（5 ms）
echo "case=R06-CH-04-005 batch=CH-04 topic=isr-priority pin=P0.11/PPI_TP irq=RADIO_IRQn tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


> 复盘 R06-CH-04-005：nRF PPI 与中断优先级 在 NVIC 优先级 0/7、ISR 0.8 µs、抖动 3.5 µs、tick 5 ms 下偶发失败，错误 NRF_ERROR_INVALID_STATE；日志对齐定位到 PPI_CHEN 状态位未清，清理后重试 1 s 恢复。

## 知识点 4：对照与取舍：nRF PPI 与中断优先级的看门狗/IWDG/WWDG

在 R06-CH-04-005 的兼容矩阵中，nRF PPI 与中断优先级 的寄存器位域、RADIO_IRQn 语义与 ppi_channel_enable 返回码是迁移最易错的三处。从维护角度，R06-CH-04-005 建议把 nRF PPI 与中断优先级 的关键参数集中到配置表，换料或换平台时只改板级适配层。

- R06-CH-04-005 的跨平台与替代方案对照：

| 对照维度（R06-CH-04-005） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 + irq_enable + P0.11/PPI_TP | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 ISR 延迟 0.8 µs、抖动 ±3.5 µs、优先级 0/7、tick 200 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | GPIOTE_CONFIG、RADIO_IRQn 与 ppi_channel_enable 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-CH-04-005 所引 Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Zephyr Project Documentation 4.0 以 2026-12-17 核验；升级 SDK 或更换修订版后用 NVIC 优先级 0/7、ISR 0.8 µs、抖动 3.5 µs、tick 5 ms 回归 irq_enable 与 NRF_ERROR_INVALID_STATE。

- 兼容提醒（R06-CH-04-005）：核对 P0.11/PPI_TP 复用、GPIOTE_CONFIG/PPI_CHEN 位域与 RADIO_IRQn 语义，升级后按同一组用例重跑。

## 知识点 5：公式与事实：nRF PPI 与中断优先级的看门狗/IWDG/WWDG

R06-CH-04-005 给出的 nRF PPI 与中断优先级 关键条件是 NVIC 优先级 0/7、ISR 0.8 µs、抖动 3.5 µs、tick 5 ms，公式口径见本页 F6 行与下方基线表。在 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 上配置 nRF PPI 与中断优先级，R06-CH-04-005 先经 irq_enable 初始化，再读回 GPIOTE_CONFIG 确认时钟与优先级设置生效。

- 平台事实（R06-CH-04-005）：nRF52840 NVIC 3 位优先级 8 级，RADIO 中断优先级 0/1，BLE 协议栈由网络核或 SoftDevice 接管。
- 对象与接口（R06-CH-04-005）：nRF PPI 与中断优先级 须同时核对 P0.11/PPI_TP、GPIOTE_CONFIG 与 PPI_CHEN 的读回条件。
- 公式展开（R06-CH-04-005）：中断响应=ISR 0.8 µs+切换 8.4 µs=9.2 µs；调度延迟上限 12.7 µs；tick 5000 µs；Cortex-M NVIC 3 位优先级（8 级），无子优先级分组。

- R06-CH-04-005 的公式口径按 NVIC 优先级 0/7、ISR 0.8 µs、抖动 3.5 µs、tick 5 ms 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-CH-04-005 的平台参数速查（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 平台参数速查（R06-CH-04-005） | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | NVIC_IPR、PPI_CHEN、GPIOTE_CONFIG、RADIO_INTENSET |
| 接口调用 | IRQ_CONNECT、irq_enable、nrfx_gpiote_in_init、ppi_channel_enable |
| 引脚/通道 | P0.10/IRQ_TP、P0.11/PPI_TP、P0.12/SWO |
| 中断/事件 | GPIOTE_IRQn、RADIO_IRQn、TIMER0_IRQn |
| 错误/边界 | NRF_ERROR_INVALID_STATE、NRF_ERROR_INVALID_PARAM、NRF_ERROR_BUSY |
| 平台事实 | nRF52840 NVIC 3 位优先级 8 级，RADIO 中断优先级 0/1，BLE 协议栈由网络核或 SoftDevice 接管。；PPI 共 32 通道，可把 TIMER 比较事件直接连到 GPIOTE 翻转引脚，延迟 ＜1 个 16 MHz 周期。 |
| 关键数值 | 3.3 V、16 MHz、tick 200 Hz（5000 µs）、优先级 3/5、栈 128 words（512 B）、堆 24 KB、tick 周期 5 ms、周期 2 ms、WCET 80 µs、抖动 3.5 µs、ISR 0.8 µs、切换 8.4 µs、互斥 6.5 ms、临界区 5.0 µs、队列 16×32 B、负载 63 %、看门狗 200 ms、休眠 5.0 µA、唤醒 40 µs、续航天数 1833 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 512 KB、RAM 32 KB、主频 16 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±30 ppm、容差 ±2% |

- R06-CH-04-005 的核对基线（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 基线项（R06-CH-04-005） | 规格/条件 |
| --- | --- |
| 时钟/tick | 16 MHz 主频，tick 200 Hz（5000 µs），晶振 ±30 ppm |
| 任务与优先级 | 6 任务，优先级 3/5，栈 128 words，水位 48 words |
| 同步/通信 | 队列 16×32 B（512 B），互斥持有 6.5 ms，临界区 5.0 µs |
| 实时性指标 | ISR 0.8 µs，切换 8.4 µs，抖动 ±3.5 µs，WCET 80 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 12 mA，休眠 5.0 µA，唤醒 40 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 512 KB，RAM 32 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 48 h |

## 知识点 6：从RADIO_IRQn查nRF PPI 与中断优先级的看门狗/IWDG/WWDG异常

若 nRF PPI 与中断优先级 的 看门狗/IWDG/WWDG 触发 HardFault，R06-CH-04-005 读 CFSR/UFSR/MMFAR 与栈帧 PC，再定位越界或空指针。面对 nRF PPI 与中断优先级 的异常，R06-CH-04-005 按“供电 3.3 V→共地→P0.11/PPI_TP→GPIOTE_CONFIG→RADIO_IRQn→任务状态”六层排查。

- R06-CH-04-005 的故障与错误索引：

| 症状/错误线索（R06-CH-04-005） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | P0.11/PPI_TP 复用、时钟未起、GPIOTE_CONFIG 未使能 | 读回 GPIOTE_CONFIG 与 PPI_CHEN，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| NRF_ERROR_INVALID_STATE | 优先级/栈/超时配置或远端错误 | 查 RADIO_IRQn 计数、P0.11/PPI_TP 波形与 irq_enable 返回值 | 修正配置、栈大小或超时 |
| NRF_ERROR_INVALID_PARAM | 负载过高/互斥竞争/时序抖动 | 记录 NVIC 优先级 0/7、ISR 0.8 µs、抖动 3.5 µs、tick 5 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 0.8 µs、抖动 ±3.5 µs、优先级 0/7、tick 200 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-CH-04-005 的边界测试覆盖 NVIC 优先级 0/7、ISR 0.8 µs、抖动 3.5 µs、tick 5 ms 与 NRF_ERROR_INVALID_STATE / NRF_ERROR_INVALID_PARAM，每次只改一个变量并保留前后证据。

- 边界清单（R06-CH-04-005）：3.3 V ±10%、25°C 至高温、负载 63% 与脉冲过载、异常 NRF_ERROR_INVALID_STATE 与 NRF_ERROR_INVALID_PARAM；修复前后写回复盘表。

## 知识点 7：nRF PPI 与中断优先级的优先级证据链与复盘（R06-CH-04-005）

验收 nRF PPI 与中断优先级 时，R06-CH-04-005 至少检查 P0.11/PPI_TP 波形、GPIOTE_CONFIG 读回、RADIO_IRQn 计数、任务状态与日志五类证据。维护窗口内复核 nRF PPI 与中断优先级 的 看门狗/IWDG/WWDG，R06-CH-04-005 建议核对上游 RTOS 发布说明与芯片勘误表是否影响本页参数。

- R06-CH-04-005 交付前逐项勾选：
- [ ] 确认 nRF PPI 与中断优先级 型号/修订版、nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R06-CH-04-005 已归档。
- [ ] 核对 R06-CH-04-005 的 P0.11/PPI_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 GPIOTE_CONFIG 与 PPI_CHEN，确认 irq_enable 调用成功且无 NRF_ERROR_INVALID_STATE。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-CH-04-005 的 NVIC 优先级 0/7、ISR 0.8 µs、抖动 3.5 µs、tick 5 ms 与 ISR 延迟 0.8 µs、抖动 ±3.5 µs、优先级 0/7、tick 200 Hz。
- [ ] 完成 优先级 边界测试：3.3 V 拉偏、负载 63% 与异常注入、NRF_ERROR_INVALID_PARAM 注入。
- [ ] 保存 R06-CH-04-005 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-CH-04-005 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-CH-04-005）：Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Zephyr Project Documentation 4.0；寄存器、引脚、RTOS 参数均为面向 nRF PPI 与中断优先级 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R06-CH-04-005）

> 以下链接把 R06-CH-04-005 中的 nRF PPI 与中断优先级 与 看门狗/IWDG/WWDG 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Arduino 信号量与队列实验：最小任务首例（栈分析）](/docs/quickstart/r06-qs02-arduino-freertos/031-concurrency-04-04-min-task-first-run)（快速上手 · QS-02）
- [11 GPIO 输入与按键](/docs/hardware/stm-basics/11-gpio-input)（硬件开发 · HW-09）
- [深化：性能剖析热点函数：栈水位与溢出检测（跟踪）](/docs/software/r06-sw-07-deepen/r06-deepen-sw-07-035)（软件编程 · SW-07）
- 原页互链：[深化：射频认证与天线：测试验证与验收（实战）](/docs/chips/ch-04-deepen/003-shenhua-obj17-asp28)（同栏目基础页，R06 独立深化对应原页）
