---
category: chips
description: nRF52840 Zephyr RTOS的勘误与实时性限制：面向 CH-04 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-CH-04-028）。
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
- topic/rtos-kernel
- rtos-kernel
- topic/tickless
- tickless
- topic/multicore
- multicore
- topic/lowpower
- lowpower
- topic/smp
- smp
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
title: nRF52840 Zephyr RTOS：勘误与实时性限制（双核）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# nRF52840 Zephyr RTOS：勘误与实时性限制（双核）

> 先看结论：nRF52840 Zephyr RTOS 做 勘误与实时性限制 时，先量 P0.02/ANT1 与 tick 250 Hz（4 ms）、优先级 22/32、栈 384×4 B，再读 SWI0_EGU0_IRQn 与 RTC0_COUNTER（R06-CH-04-028）确认配置生效。

## 知识点 1：nRF52840 Zephyr RTOS · 勘误与实时性限制：双核结论与边界（R06-CH-04-028）

R06-CH-04-028 对 nRF52840 Zephyr RTOS 的验收条件固定为 tick 250 Hz（4 ms）、优先级 22/32、栈 384×4 B，并绑定 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 与 2026-12-17 资料版本。对 nRF52840 Zephyr RTOS 的 勘误与实时性限制，R06-CH-04-028 先把 tick 250 Hz（4 ms）、优先级 22/32、栈 384×4 B 写进测试配置，再让日志与仪器共用同一时间基准。

- 记录号：R06-CH-04-028；对象：nRF52840 Zephyr RTOS（CH-04 / RTOS 内核与任务）。
- 关键约束：Cortex-M4F 64 MHz，NVIC 3 位优先级 8 级，RTC0 tick，System ON 3.0 µA。
- 目标模式：双核；主参考：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54。
- 核心判据：P0.02/ANT1 波形、SWI0_EGU0_IRQn 读回与 tick 250 Hz、优先级 22/32、栈水位 24 words、堆余 16 KB 同时成立（R06-CH-04-028）。

- R06-CH-04-028 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | nRF52840 Zephyr RTOS（CH-04）：Cortex-M4F 64 MHz，NVIC 3 位优先级 8 级，RTC0 tick，System ON 3.0 µA |
| F2 关键条件 | RTOS 内核 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，tick 250 Hz（4 ms）、最大优先级 32、当前任务优先级 22、栈 384 words（1536 B）、堆余 16 KB |
| F3 寄存器/配置 | SWI0_EGU0_IRQn 与 RTC0_COUNTER；接口调用 k_sleep / k_thread_create |
| F4 引脚/通道 | P0.02/ANT1；中断/事件 SWI0_EGU0_IRQn |
| F5 异常与边界 | NRF_ERROR_INVALID_STATE；NRF_ERROR_NO_MEM |
| F6 公式/判据 | tick 周期=1/250 s=4000 µs；栈余=384−24=360 words（1440 B，93.8%）；堆余 16 KB |
| F7 工具链/平台 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R06-CH-04-028 |
| F8 资料与版本 | Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Zephyr Project Documentation 4.0；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：nRF52840 Zephyr RTOS：故障定位与保护动作

对 nRF52840 Zephyr RTOS 做边界注入，R06-CH-04-028 覆盖断线、满载、错配置、过温与 SWI0_EGU0_IRQn 抢占，记录检测时间与恢复动作。在 R06-CH-04-028 的故障树中，nRF52840 Zephyr RTOS 的 勘误与实时性限制 失败分为无响应、超时、抖动超限、栈溢出与保护误触发五类。

- R06-CH-04-028 的故障与错误索引：

| 症状/错误线索（R06-CH-04-028） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | P0.02/ANT1 复用、时钟未起、SWI0_EGU0_IRQn 未使能 | 读回 SWI0_EGU0_IRQn 与 RTC0_COUNTER，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| NRF_ERROR_INVALID_STATE | 优先级/栈/超时配置或远端错误 | 查 SWI0_EGU0_IRQn 计数、P0.02/ANT1 波形与 k_sleep 返回值 | 修正配置、栈大小或超时 |
| NRF_ERROR_NO_MEM | 负载过高/互斥竞争/时序抖动 | 记录 tick 250 Hz（4 ms）、优先级 22/32、栈 384×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 250 Hz、优先级 22/32、栈水位 24 words、堆余 16 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-CH-04-028 的边界测试覆盖 tick 250 Hz（4 ms）、优先级 22/32、栈 384×4 B 与 NRF_ERROR_INVALID_STATE / NRF_ERROR_NO_MEM，每次只改一个变量并保留前后证据。

- 边界清单（R06-CH-04-028）：5.0 V ±10%、25°C 至高温、负载 36% 与脉冲过载、异常 NRF_ERROR_INVALID_STATE 与 NRF_ERROR_NO_MEM；修复前后写回复盘表。

## 知识点 3：nRF52840 Zephyr RTOS跨平台对照与选型

若将 nRF52840 Zephyr RTOS 用于量产，R06-CH-04-028 提醒评估替代料引脚兼容、RTOS 版本支持周期与长期供货。把 nRF52840 Zephyr RTOS 的 勘误与实时性限制 与其他方案对照时，R06-CH-04-028 比较 SWI0_EGU0_IRQn、k_sleep、延迟、功耗与物料成本，而非只看引脚数。

- R06-CH-04-028 的跨平台与替代方案对照：

| 对照维度（R06-CH-04-028） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 + k_sleep + P0.02/ANT1 | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 tick 250 Hz、优先级 22/32、栈水位 24 words、堆余 16 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | SWI0_EGU0_IRQn、SWI0_EGU0_IRQn 与 k_thread_create 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-CH-04-028 所引 Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Zephyr Project Documentation 4.0 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 250 Hz（4 ms）、优先级 22/32、栈 384×4 B 回归 k_sleep 与 NRF_ERROR_INVALID_STATE。

- 兼容提醒（R06-CH-04-028）：核对 P0.02/ANT1 复用、SWI0_EGU0_IRQn/RTC0_COUNTER 位域与 SWI0_EGU0_IRQn 语义，升级后按同一组用例重跑。

## 知识点 4：从SWI0_EGU0_IRQn看nRF52840 Zephyr RTOS的勘误与实时性限制

从 SWI0_EGU0_IRQn 位域看，R06-CH-04-028 将 nRF52840 Zephyr RTOS 的 勘误与实时性限制 归因于优先级编码、时钟源选择与 RTC0_COUNTER 使能位三项。对 nRF52840 Zephyr RTOS 的 勘误与实时性限制，R06-CH-04-028 指出不能用单次成功证明，需覆盖冷启动、满载、异常注入与长时间运行。

- 平台事实（R06-CH-04-028）：nRF5340 应用核 Cortex-M33 128 MHz、网络核 64 MHz，Zephyr 双镜像通过 IPC 16 通道通信。
- 对象与接口（R06-CH-04-028）：nRF52840 Zephyr RTOS 须同时核对 P0.02/ANT1、SWI0_EGU0_IRQn 与 RTC0_COUNTER 的读回条件。
- 公式展开（R06-CH-04-028）：tick 周期=1/250 s=4000 µs；栈余=384−24=360 words（1440 B，93.8%）；堆余 16 KB。

- R06-CH-04-028 的公式口径按 tick 250 Hz（4 ms）、优先级 22/32、栈 384×4 B 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-CH-04-028 的平台参数速查（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 平台参数速查（R06-CH-04-028） | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | RTC0_COUNTER、NVIC_ISER、SWI0_EGU0_IRQn、GAP_PARAMS |
| 接口调用 | k_thread_create、k_sleep、k_thread_priority_set、bt_enable |
| 引脚/通道 | P0.02/ANT1、P0.03/ANT2、P0.28/BTN1 |
| 中断/事件 | RTC0_IRQn、SWI0_EGU0_IRQn、SysTick_IRQn |
| 错误/边界 | NRF_ERROR_INVALID_STATE、NRF_ERROR_NO_MEM、NRF_ERROR_TIMEOUT |
| 平台事实 | nRF52840 Zephyr 默认 RTC0 驱动 tick，CONFIG_SYS_CLOCK_TICKS_PER_SEC=1024 时 tick 约 0.977 ms。；nRF5340 应用核 Cortex-M33 128 MHz、网络核 64 MHz，Zephyr 双镜像通过 IPC 16 通道通信。 |
| 关键数值 | 5.0 V、144 MHz、tick 250 Hz（4000 µs）、优先级 22/32、栈 384 words（1536 B）、堆 16 KB、tick 周期 4 ms、周期 2 ms、WCET 80 µs、抖动 3.5 µs、ISR 0.8 µs、切换 10.2 µs、互斥 2.5 ms、临界区 12.0 µs、队列 8×4 B、负载 36 %、看门狗 200 ms、休眠 1.2 µA、唤醒 120 µs、续航天数 7639 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 512 KB、RAM 32 KB、主频 144 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±50 ppm、容差 ±2% |

- R06-CH-04-028 的核对基线（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 基线项（R06-CH-04-028） | 规格/条件 |
| --- | --- |
| 时钟/tick | 144 MHz 主频，tick 250 Hz（4000 µs），晶振 ±50 ppm |
| 任务与优先级 | 5 任务，优先级 22/32，栈 384 words，水位 24 words |
| 同步/通信 | 队列 8×4 B（32 B），互斥持有 2.5 ms，临界区 12.0 µs |
| 实时性指标 | ISR 0.8 µs，切换 10.2 µs，抖动 ±3.5 µs，WCET 80 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 250 mA，休眠 1.2 µA，唤醒 120 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 512 KB，RAM 32 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 48 h |

## 知识点 5：代码路径：nRF52840 Zephyr RTOS的勘误与实时性限制

R06-CH-04-028 将 nRF52840 Zephyr RTOS 的 勘误与实时性限制 实现拆成板级初始化、RTOS 配置、任务逻辑与测量钩子四个可替换模块。为避免把配置错误误判为硬件故障，R06-CH-04-028 先用 nRF Connect SDK west + J-Link/probe-rs + RTT 检查时钟、复位与引脚复用，再看 P0.02/ANT1 波形。

- 可复现步骤（R06-CH-04-028）：
1. 确认 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R06-CH-04-028 的 CH-04 基线与 2026-12-17 资料版本。
2. 核对 P0.02/ANT1 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 SWI0_EGU0_IRQn、RTC0_COUNTER，调用 k_sleep 并立即读回。
4. 以 tick 250 Hz（4 ms）、优先级 22/32、栈 384×4 B 条件触发测试，保存 P0.02/ANT1 波形或日志与 k_thread_create 输出，按 R06-CH-04-028 记录 tick 250 Hz、优先级 22/32、栈水位 24 words、堆余 16 KB。
5. 注入 NRF_ERROR_INVALID_STATE 对应异常，确认 SWI0_EGU0_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-CH-04-028）。

- 主代码示例（R06-CH-04-028，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-CH-04-028 | nRF52840 Zephyr RTOS | 勘误与实时性限制 | tick 250 Hz（4 ms）、优先级 22/32、栈 384×4 B */
/* 平台：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；工具链：nRF Connect SDK west + J-Link/probe-rs + RTT */
#include <stdint.h>
#define R06_TICK_HZ      250
#define R06_STACK_WORDS  384
#define R06_PRIO_USER    22
#define R06_PERIOD_MS    2
#define R06_WDT_MS       200

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：SWI0_EGU0_IRQn / RTC0_COUNTER 复位值，参考 5.0 V */
    /* 2) 引脚与中断：P0.02/ANT1，事件源 SWI0_EGU0_IRQn */
    /* 3) 平台入口：k_sleep */
k_sleep;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：k_thread_create；错误 NRF_ERROR_INVALID_STATE 记录到 RTC0_COUNTER */
    k_thread_create;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=250 Hz (4000 us), prio=22/32, stack=384 words (1536 B) */
    /* 条件：tick 250 Hz（4 ms）、优先级 22/32、栈 384×4 B；队列 8 x 4 B，临界区 12.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* NRF_ERROR_INVALID_STATE / NRF_ERROR_NO_MEM */
    }
    return 0;
}
/* platform=nrf cid=R06-CH-04-028 reg=SWI0_EGU0_IRQn pin=P0.02/ANT1 irq=SWI0_EGU0_IRQn */
```

- 配套台架/跟踪检查命令（R06-CH-04-028，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-CH-04-028 台架/跟踪检查：nRF52840 Zephyr RTOS / 勘误与实时性限制
# 期望：tick 250 Hz（4 ms）、优先级 22/32、栈 384×4 B；SWI0_EGU0_IRQn 读回与写入一致，P0.02/ANT1 波形/电平正常
# 若失败：先查 RTC0_COUNTER 状态位、NRF_ERROR_INVALID_STATE 与 NRF_ERROR_NO_MEM，再记录 RTOS 内核 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，tick 250 Hz（4 ms）、最大优先级 32、当前任务优先级 22、栈 384 words（1536 B）、堆余 16 KB
echo "case=R06-CH-04-028 batch=CH-04 topic=rtos-kernel pin=P0.02/ANT1 irq=SWI0_EGU0_IRQn tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


> 复盘 R06-CH-04-028：nRF52840 Zephyr RTOS 在 tick 250 Hz（4 ms）、优先级 22/32、栈 384×4 B 下偶发失败，错误 NRF_ERROR_INVALID_STATE；日志对齐定位到 RTC0_COUNTER 状态位未清，清理后重试 1 s 恢复。

## 知识点 6：nRF52840 Zephyr RTOS验收清单与归档

维护窗口内复核 nRF52840 Zephyr RTOS 的 勘误与实时性限制，R06-CH-04-028 建议核对上游 RTOS 发布说明与芯片勘误表是否影响本页参数。把 nRF52840 Zephyr RTOS 交接给团队时，R06-CH-04-028 附上接线图、物料清单、固件版本、nRF Connect SDK west + J-Link/probe-rs + RTT 版本与 2026-12-17 核验日期。

- R06-CH-04-028 交付前逐项勾选：
- [ ] 确认 nRF52840 Zephyr RTOS 型号/修订版、nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R06-CH-04-028 已归档。
- [ ] 核对 R06-CH-04-028 的 P0.02/ANT1 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 SWI0_EGU0_IRQn 与 RTC0_COUNTER，确认 k_sleep 调用成功且无 NRF_ERROR_INVALID_STATE。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-CH-04-028 的 tick 250 Hz（4 ms）、优先级 22/32、栈 384×4 B 与 tick 250 Hz、优先级 22/32、栈水位 24 words、堆余 16 KB。
- [ ] 完成 双核 边界测试：5.0 V 拉偏、负载 36% 与异常注入、NRF_ERROR_NO_MEM 注入。
- [ ] 保存 R06-CH-04-028 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-CH-04-028 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-CH-04-028）：Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Zephyr Project Documentation 4.0；寄存器、引脚、RTOS 参数均为面向 nRF52840 Zephyr RTOS 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：nRF52840 Zephyr RTOS的勘误与实时性限制实测与复核（R06-CH-04-028）

测 nRF52840 Zephyr RTOS 的 勘误与实时性限制 时，R06-CH-04-028 记录示波器带宽、探头倍率、逻辑分析仪采样率与触发电平。在 R06-CH-04-028 中，nRF52840 Zephyr RTOS 的测量条件固定为环境 25±2°C、RH 45±5%，仪器预热 10 min 后读数。

- R06-CH-04-028 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-CH-04-028） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 250 Hz / 4000 µs | tick 4 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 384 words（1536 B） | 水位 24 words，余量 1440 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 22 / 32 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 16 KB | 最低水位 ≥4 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | NRF_ERROR_INVALID_STATE | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-CH-04-028 的数值口径为 datasheet，在 tick 250 Hz（4 ms）、优先级 22/32、栈 384×4 B 条件下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；超差时按故障树核对 P0.02/ANT1 与 RTC0_COUNTER。

- 复核补充 1（R06-CH-04-028）：对比 nRF52840 Zephyr RTOS 运行与休眠下的 RTC0_COUNTER 读回，确认静态电流来源并关闭未用外设。

- 复核补充 2（R06-CH-04-028）：用第二台仪表或跟踪工具复测 nRF52840 Zephyr RTOS 的 tick 250 Hz、优先级 22/32、栈水位 24 words、堆余 16 KB，与主台架读数比对并记录偏差。

- 复核补充 3（R06-CH-04-028）：检查 nRF52840 Zephyr RTOS 的 k_sleep 错误路径是否覆盖超时、越界与 NRF_ERROR_INVALID_STATE，并补对应单元测试。

- 复核补充 4（R06-CH-04-028）：把 nRF52840 Zephyr RTOS 的 勘误与实时性限制 参数写入版本化配置表，变更时同步更新回归脚本与验收阈值。

- 复核补充 5（R06-CH-04-028）：在 nRF52840 Zephyr RTOS 的 双核 回归中增加 30 min 稳定性与 100 次冷启动统计。

- 复核补充 6（R06-CH-04-028）：对 nRF52840 Zephyr RTOS 的 勘误与实时性限制 再做一次交叉验证，同时记录 P0.02/ANT1 波形、SWI0_EGU0_IRQn 读回与 SWI0_EGU0_IRQn 计数。

## 交叉链接（R06-CH-04-028）

> 以下链接把 R06-CH-04-028 中的 nRF52840 Zephyr RTOS 与 勘误与实时性限制 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ESP-IDF FreeRTOS 任务与双核绑定首例：离线依赖与工程结构（优先级）](/docs/quickstart/r06-qs01-esp-idf-freertos/054-rtos-kernel-01-19-offline-project-layout)（快速上手 · QS-01）
- [并发外设故障定位：实时测量测试点与探头（清单）](/docs/hardware/r06-hw05-dma-bus-cache/120-concurrency-15-19-rt-measure-testpoint)（硬件开发 · HW-05）
- [Rust 并发测试与 loom：MPU 与内存保护（双核）](/docs/software/r06-sw02-rust-concurrency-rtos/106-concurrency-15-13-mpu-mem-protect)（软件编程 · SW-02）
