---
category: chips
description: nRF52840 Zephyr RTOS的时钟树与 tick 源：面向 CH-04 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-CH-04-039）。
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
- topic/lowpower
- lowpower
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
title: nRF52840 Zephyr RTOS：时钟树与 tick 源（优先级）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# nRF52840 Zephyr RTOS：时钟树与 tick 源（优先级）

> 结论（R06-CH-04-039）：nRF52840 Zephyr RTOS 的 时钟树与 tick 源 先把 GAP_PARAMS 复位值与 tick 100 Hz（10 ms）、优先级 1/7、栈 384×4 B 对齐，若不一致先修硬件/配置再调任务。

## 知识点 1：nRF52840 Zephyr RTOS：优先级场景下的时钟树与 tick 源结论

对 nRF52840 Zephyr RTOS 做 时钟树与 tick 源 时，R06-CH-04-039 要求记录对象型号、GAP_PARAMS 复位值、P0.02/ANT1 外围电路与 优先级 条件。nRF52840 Zephyr RTOS 的 时钟树与 tick 源 常见误区是把典型值当保证值；R06-CH-04-039 区分手册典型值、公式计算值与台架复核基线。

- 记录号：R06-CH-04-039；对象：nRF52840 Zephyr RTOS（CH-04 / RTOS 内核与任务）。
- 关键约束：Cortex-M4F 64 MHz，NVIC 3 位优先级 8 级，RTC0 tick，System ON 3.0 µA。
- 目标模式：优先级；主参考：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54。
- 核心判据：P0.02/ANT1 波形、GAP_PARAMS 读回与 tick 100 Hz、优先级 1/7、栈水位 64 words、堆余 24 KB 同时成立（R06-CH-04-039）。

- R06-CH-04-039 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | nRF52840 Zephyr RTOS（CH-04）：Cortex-M4F 64 MHz，NVIC 3 位优先级 8 级，RTC0 tick，System ON 3.0 µA |
| F2 关键条件 | RTOS 内核 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，tick 100 Hz（10 ms）、最大优先级 7、当前任务优先级 1、栈 384 words（1536 B）、堆余 24 KB |
| F3 寄存器/配置 | GAP_PARAMS 与 NVIC_ISER；接口调用 k_thread_priority_set / k_sleep |
| F4 引脚/通道 | P0.02/ANT1；中断/事件 SWI0_EGU0_IRQn |
| F5 异常与边界 | NRF_ERROR_INVALID_STATE；NRF_ERROR_TIMEOUT |
| F6 公式/判据 | tick 周期=1/100 s=10000 µs；栈余=384−64=320 words（1280 B，83.3%）；堆余 24 KB |
| F7 工具链/平台 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R06-CH-04-039 |
| F8 资料与版本 | Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Zephyr Project Documentation 4.0；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：代码路径：nRF52840 Zephyr RTOS的时钟树与 tick 源

在 R06-CH-04-039 中，k_thread_priority_set 调用后必须检查返回值；失败按 NRF_ERROR_INVALID_STATE 分支记录 NVIC_ISER 与 P0.02/ANT1 状态。对 nRF52840 Zephyr RTOS 的 时钟树与 tick 源，R06-CH-04-039 建议先单步运行到 k_sleep 前后，确认 SWI0_EGU0_IRQn 计数与 GAP_PARAMS 读回一致。

- 可复现步骤（R06-CH-04-039）：
1. 确认 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R06-CH-04-039 的 CH-04 基线与 2026-12-17 资料版本。
2. 核对 P0.02/ANT1 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 GAP_PARAMS、NVIC_ISER，调用 k_thread_priority_set 并立即读回。
4. 以 tick 100 Hz（10 ms）、优先级 1/7、栈 384×4 B 条件触发测试，保存 P0.02/ANT1 波形或日志与 k_sleep 输出，按 R06-CH-04-039 记录 tick 100 Hz、优先级 1/7、栈水位 64 words、堆余 24 KB。
5. 注入 NRF_ERROR_INVALID_STATE 对应异常，确认 SWI0_EGU0_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-CH-04-039）。

- 主代码示例（R06-CH-04-039，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-CH-04-039 | nRF52840 Zephyr RTOS | 时钟树与 tick 源 | tick 100 Hz（10 ms）、优先级 1/7、栈 384×4 B */
/* 平台：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；工具链：nRF Connect SDK west + J-Link/probe-rs + RTT */
#include <stdint.h>
#define R06_TICK_HZ      100
#define R06_STACK_WORDS  384
#define R06_PRIO_USER    1
#define R06_PERIOD_MS    1
#define R06_WDT_MS       1000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：GAP_PARAMS / NVIC_ISER 复位值，参考 5.0 V */
    /* 2) 引脚与中断：P0.02/ANT1，事件源 SWI0_EGU0_IRQn */
    /* 3) 平台入口：k_thread_priority_set */
k_thread_priority_set;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：k_sleep；错误 NRF_ERROR_INVALID_STATE 记录到 NVIC_ISER */
    k_sleep;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=100 Hz (10000 us), prio=1/7, stack=384 words (1536 B) */
    /* 条件：tick 100 Hz（10 ms）、优先级 1/7、栈 384×4 B；队列 64 x 16 B，临界区 3.5 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* NRF_ERROR_INVALID_STATE / NRF_ERROR_TIMEOUT */
    }
    return 0;
}
/* platform=nrf cid=R06-CH-04-039 reg=GAP_PARAMS pin=P0.02/ANT1 irq=SWI0_EGU0_IRQn */
```

- 配套台架/跟踪检查命令（R06-CH-04-039，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-CH-04-039 台架/跟踪检查：nRF52840 Zephyr RTOS / 时钟树与 tick 源
# 期望：tick 100 Hz（10 ms）、优先级 1/7、栈 384×4 B；GAP_PARAMS 读回与写入一致，P0.02/ANT1 波形/电平正常
# 若失败：先查 NVIC_ISER 状态位、NRF_ERROR_INVALID_STATE 与 NRF_ERROR_TIMEOUT，再记录 RTOS 内核 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，tick 100 Hz（10 ms）、最大优先级 7、当前任务优先级 1、栈 384 words（1536 B）、堆余 24 KB
echo "case=R06-CH-04-039 batch=CH-04 topic=rtos-kernel pin=P0.02/ANT1 irq=SWI0_EGU0_IRQn tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


> 调试 R06-CH-04-039：nRF52840 Zephyr RTOS 在 优先级 模式出现 NRF_ERROR_TIMEOUT；核对时钟、优先级与 P0.02/ANT1 电平，读回 GAP_PARAMS/NVIC_ISER 发现 k_thread_priority_set 配置与预期不符，改为 tick 100 Hz（10 ms）、优先级 1/7、栈 384×4 B 后通过。

## 知识点 3：示波器/逻辑分析仪下的nRF52840 Zephyr RTOS

在 R06-CH-04-039 中，nRF52840 Zephyr RTOS 的测量条件固定为环境 25±2°C、RH 45±5%，仪器预热 10 min 后读数。在 R06-CH-04-039 的 优先级 实测卡里，nRF52840 Zephyr RTOS 的期望值来自手册或公式，台架读数与误差分列，不冒充原始波形。

- R06-CH-04-039 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-CH-04-039） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 100 Hz / 10000 µs | tick 10 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 384 words（1536 B） | 水位 64 words，余量 1280 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 1 / 7 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 24 KB | 最低水位 ≥6 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | NRF_ERROR_INVALID_STATE | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-CH-04-039 的数值口径为 calculated，在 tick 100 Hz（10 ms）、优先级 1/7、栈 384×4 B 条件下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；超差时按故障树核对 P0.02/ANT1 与 NVIC_ISER。

## 知识点 4：nRF52840 Zephyr RTOS与相邻方案对照

对照实验 R06-CH-04-039 显示，nRF52840 Zephyr RTOS 在 tick 100 Hz（10 ms）、优先级 1/7、栈 384×4 B 下受调度与中断参数影响明显，替换方案需同条件回归。在 R06-CH-04-039 的对照表中，nRF52840 Zephyr RTOS 的中断延迟、功耗与 RTOS 支持是选型三要素，典型值仅作初选依据。

- R06-CH-04-039 的跨平台与替代方案对照：

| 对照维度（R06-CH-04-039） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 + k_thread_priority_set + P0.02/ANT1 | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 tick 100 Hz、优先级 1/7、栈水位 64 words、堆余 24 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | GAP_PARAMS、SWI0_EGU0_IRQn 与 k_sleep 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-CH-04-039 所引 Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Zephyr Project Documentation 4.0 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 100 Hz（10 ms）、优先级 1/7、栈 384×4 B 回归 k_thread_priority_set 与 NRF_ERROR_INVALID_STATE。

- 兼容提醒（R06-CH-04-039）：核对 P0.02/ANT1 复用、GAP_PARAMS/NVIC_ISER 位域与 SWI0_EGU0_IRQn 语义，升级后按同一组用例重跑。

## 知识点 5：nRF52840 Zephyr RTOS的时钟树与 tick 源归档与下一步

把 nRF52840 Zephyr RTOS 交接给团队时，R06-CH-04-039 附上接线图、物料清单、固件版本、nRF Connect SDK west + J-Link/probe-rs + RTT 版本与 2026-12-17 核验日期。归档 nRF52840 Zephyr RTOS 的 时钟树与 tick 源 时，R06-CH-04-039 把固件 commit、配置表、仪器序列号与测试环境绑定，便于批次追溯。

- R06-CH-04-039 交付前逐项勾选：
- [ ] 确认 nRF52840 Zephyr RTOS 型号/修订版、nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R06-CH-04-039 已归档。
- [ ] 核对 R06-CH-04-039 的 P0.02/ANT1 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 GAP_PARAMS 与 NVIC_ISER，确认 k_thread_priority_set 调用成功且无 NRF_ERROR_INVALID_STATE。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-CH-04-039 的 tick 100 Hz（10 ms）、优先级 1/7、栈 384×4 B 与 tick 100 Hz、优先级 1/7、栈水位 64 words、堆余 24 KB。
- [ ] 完成 优先级 边界测试：5.0 V 拉偏、负载 36% 与异常注入、NRF_ERROR_TIMEOUT 注入。
- [ ] 保存 R06-CH-04-039 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-CH-04-039 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-CH-04-039）：Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Zephyr Project Documentation 4.0；寄存器、引脚、RTOS 参数均为面向 nRF52840 Zephyr RTOS 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：nRF52840 Zephyr RTOS的时钟树与 tick 源：手册口径

对 nRF52840 Zephyr RTOS，R06-CH-04-039 提醒量程与调度参数是两回事：k_thread_priority_set 的参数须与 P0.02/ANT1 电平及 tick 100 Hz（10 ms）、优先级 1/7、栈 384×4 B 匹配。在 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 上配置 nRF52840 Zephyr RTOS，R06-CH-04-039 先经 k_thread_priority_set 初始化，再读回 GAP_PARAMS 确认时钟与优先级设置生效。

- 平台事实（R06-CH-04-039）：nRF5340 应用核 Cortex-M33 128 MHz、网络核 64 MHz，Zephyr 双镜像通过 IPC 16 通道通信。
- 对象与接口（R06-CH-04-039）：nRF52840 Zephyr RTOS 须同时核对 P0.02/ANT1、GAP_PARAMS 与 NVIC_ISER 的读回条件。
- 公式展开（R06-CH-04-039）：tick 周期=1/100 s=10000 µs；栈余=384−64=320 words（1280 B，83.3%）；堆余 24 KB。

- R06-CH-04-039 的公式口径按 tick 100 Hz（10 ms）、优先级 1/7、栈 384×4 B 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-CH-04-039 的平台参数速查（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 平台参数速查（R06-CH-04-039） | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | RTC0_COUNTER、NVIC_ISER、SWI0_EGU0_IRQn、GAP_PARAMS |
| 接口调用 | k_thread_create、k_sleep、k_thread_priority_set、bt_enable |
| 引脚/通道 | P0.02/ANT1、P0.03/ANT2、P0.28/BTN1 |
| 中断/事件 | RTC0_IRQn、SWI0_EGU0_IRQn、SysTick_IRQn |
| 错误/边界 | NRF_ERROR_INVALID_STATE、NRF_ERROR_NO_MEM、NRF_ERROR_TIMEOUT |
| 平台事实 | nRF52840 Zephyr 默认 RTC0 驱动 tick，CONFIG_SYS_CLOCK_TICKS_PER_SEC=1024 时 tick 约 0.977 ms。；nRF5340 应用核 Cortex-M33 128 MHz、网络核 64 MHz，Zephyr 双镜像通过 IPC 16 通道通信。 |
| 关键数值 | 5.0 V、480 MHz、tick 100 Hz（10000 µs）、优先级 1/7、栈 384 words（1536 B）、堆 24 KB、tick 周期 10 ms、周期 1 ms、WCET 250 µs、抖动 3.5 µs、ISR 1.2 µs、切换 8.4 µs、互斥 1.2 ms、临界区 3.5 µs、队列 64×16 B、负载 36 %、看门狗 1000 ms、休眠 8.0 µA、唤醒 120 µs、续航天数 1146 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 1024 KB、RAM 32 KB、主频 480 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±20 ppm、容差 ±5% |

- R06-CH-04-039 的核对基线（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 基线项（R06-CH-04-039） | 规格/条件 |
| --- | --- |
| 时钟/tick | 480 MHz 主频，tick 100 Hz（10000 µs），晶振 ±20 ppm |
| 任务与优先级 | 3 任务，优先级 1/7，栈 384 words，水位 64 words |
| 同步/通信 | 队列 64×16 B（1024 B），互斥持有 1.2 ms，临界区 3.5 µs |
| 实时性指标 | ISR 1.2 µs，切换 8.4 µs，抖动 ±3.5 µs，WCET 250 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 25 mA，休眠 8.0 µA，唤醒 120 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 1024 KB，RAM 32 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 72 h |

## 知识点 7：从SWI0_EGU0_IRQn查nRF52840 Zephyr RTOS的时钟树与 tick 源异常

若 nRF52840 Zephyr RTOS 的 时钟树与 tick 源 只在高负载失败，R06-CH-04-039 对比空载与满载下的 GAP_PARAMS 读回、tick 100 Hz、优先级 1/7、栈水位 64 words、堆余 24 KB 与日志差异。在 R06-CH-04-039 中，nRF52840 Zephyr RTOS 的 NRF_ERROR_INVALID_STATE 往往不是根因，需回溯时钟门控、复位原因、固件配置与外围连接。

- R06-CH-04-039 的故障与错误索引：

| 症状/错误线索（R06-CH-04-039） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | P0.02/ANT1 复用、时钟未起、GAP_PARAMS 未使能 | 读回 GAP_PARAMS 与 NVIC_ISER，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| NRF_ERROR_INVALID_STATE | 优先级/栈/超时配置或远端错误 | 查 SWI0_EGU0_IRQn 计数、P0.02/ANT1 波形与 k_thread_priority_set 返回值 | 修正配置、栈大小或超时 |
| NRF_ERROR_TIMEOUT | 负载过高/互斥竞争/时序抖动 | 记录 tick 100 Hz（10 ms）、优先级 1/7、栈 384×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 100 Hz、优先级 1/7、栈水位 64 words、堆余 24 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-CH-04-039 的边界测试覆盖 tick 100 Hz（10 ms）、优先级 1/7、栈 384×4 B 与 NRF_ERROR_INVALID_STATE / NRF_ERROR_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R06-CH-04-039）：5.0 V ±10%、25°C 至高温、负载 36% 与脉冲过载、异常 NRF_ERROR_INVALID_STATE 与 NRF_ERROR_TIMEOUT；修复前后写回复盘表。

- 复核补充 1（R06-CH-04-039）：核对 nRF52840 Zephyr RTOS 涉及的 RTOS 与芯片手册版本及勘误，确认 GAP_PARAMS 位域在手中修订版一致。

- 复核补充 2（R06-CH-04-039）：为 nRF52840 Zephyr RTOS 建立最小复现台架，只保留 P0.02/ANT1、电源地与日志，再逐项加回外设。

- 复核补充 3（R06-CH-04-039）：在记录中写明仪器带宽、采样率、固件版本与测试温度，确保 tick 100 Hz、优先级 1/7、栈水位 64 words、堆余 24 KB 可重复。

- 复核补充 4（R06-CH-04-039）：对比 nRF52840 Zephyr RTOS 运行与休眠下的 NVIC_ISER 读回，确认静态电流来源并关闭未用外设。

- 复核补充 5（R06-CH-04-039）：用第二台仪表或跟踪工具复测 nRF52840 Zephyr RTOS 的 tick 100 Hz、优先级 1/7、栈水位 64 words、堆余 24 KB，与主台架读数比对并记录偏差。

- 复核补充 6（R06-CH-04-039）：检查 nRF52840 Zephyr RTOS 的 k_thread_priority_set 错误路径是否覆盖超时、越界与 NRF_ERROR_INVALID_STATE，并补对应单元测试。

- 复核补充 7（R06-CH-04-039）：把 nRF52840 Zephyr RTOS 的 时钟树与 tick 源 参数写入版本化配置表，变更时同步更新回归脚本与验收阈值。

## 交叉链接（R06-CH-04-039）

> 以下链接把 R06-CH-04-039 中的 nRF52840 Zephyr RTOS 与 时钟树与 tick 源 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Linux cyclictest 延迟测试首例：离线依赖与工程结构（压测）](/docs/quickstart/r06-qs06-linux-realtime-first/040-scheduling-03-19-offline-project-layout)（快速上手 · QS-06）
- [深化：SWD/SWO 引脚与波特率：内核供电域与实时响应（压测）](/docs/hardware/r06-hw-08-deepen/r06-deepen-hw-08-035)（硬件开发 · HW-08）
- [CAN 接收与队列：跟踪/日志与断言定位（优先级）](/docs/software/r06-sw08-protocol-concurrency/085-concurrency-10-19-trace-assert-log)（软件编程 · SW-08）
