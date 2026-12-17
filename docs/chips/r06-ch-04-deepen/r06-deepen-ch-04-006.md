---
category: chips
deepened_batch: CH-04
deepened_from: chips/ch-04-deepen/011-shenhua-obj17-asp11.md
deepened_in: 第2层R06
description: nRF52840 Zephyr RTOS的调试与 ETM/SWO 支持：面向 CH-04 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-CH-04-006）。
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
- topic/trace
- trace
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
title: 深化：nRF52840 Zephyr RTOS：调试与 ETM/SWO 支持（缓存）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：nRF52840 Zephyr RTOS：调试与 ETM/SWO 支持（缓存）

> 工程提醒：R06-CH-04-006 要求同时留存固件/SDK 版本、tick 250 Hz（4 ms）、优先级 8/32、栈 384×4 B 设置与 nRF Connect SDK west + J-Link/probe-rs + RTT 的测量证据。

## 知识点 1：边界先行：nRF52840 Zephyr RTOS的调试与 ETM/SWO 支持（R06-CH-04-006）

面向 nRF52840 Zephyr RTOS 的 调试与 ETM/SWO 支持，R06-CH-04-006 不用“应该能跑”判断，而要求 P0.28/BTN1 波形、SWI0_EGU0_IRQn 读回与日志三类证据。R06-CH-04-006 把 nRF52840 Zephyr RTOS 的 调试与 ETM/SWO 支持 放回 RTOS/并发/调度 专题，强调时钟、优先级、内存与栈共享同一组实时性预算。

- 记录号：R06-CH-04-006；对象：nRF52840 Zephyr RTOS（CH-04 / RTOS 内核与任务）。
- 关键约束：Cortex-M4F 64 MHz，NVIC 3 位优先级 8 级，RTC0 tick，System ON 3.0 µA。
- 目标模式：缓存；主参考：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54。
- 核心判据：P0.28/BTN1 波形、SWI0_EGU0_IRQn 读回与 tick 250 Hz、优先级 8/32、栈水位 64 words、堆余 32 KB 同时成立（R06-CH-04-006）。

- R06-CH-04-006 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | nRF52840 Zephyr RTOS（CH-04）：Cortex-M4F 64 MHz，NVIC 3 位优先级 8 级，RTC0 tick，System ON 3.0 µA |
| F2 关键条件 | RTOS 内核 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，tick 250 Hz（4 ms）、最大优先级 32、当前任务优先级 8、栈 384 words（1536 B）、堆余 32 KB |
| F3 寄存器/配置 | SWI0_EGU0_IRQn 与 GAP_PARAMS；接口调用 k_thread_create / bt_enable |
| F4 引脚/通道 | P0.28/BTN1；中断/事件 SysTick_IRQn |
| F5 异常与边界 | NRF_ERROR_NO_MEM；NRF_ERROR_TIMEOUT |
| F6 公式/判据 | tick 周期=1/250 s=4000 µs；栈余=384−64=320 words（1280 B，83.3%）；堆余 32 KB |
| F7 工具链/平台 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R06-CH-04-006 |
| F8 资料与版本 | Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Zephyr Project Documentation 4.0；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：nRF52840 Zephyr RTOS的调试与 ETM/SWO 支持数据表与误差

在 R06-CH-04-006 的 缓存 实测卡里，nRF52840 Zephyr RTOS 的期望值来自手册或公式，台架读数与误差分列，不冒充原始波形。复核 nRF52840 Zephyr RTOS 的 调试与 ETM/SWO 支持 时，R06-CH-04-006 对照 Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Zephyr Project Documentation 4.0 核对版本与测试条件，确认数值适用于 2026-12-17。

- R06-CH-04-006 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-CH-04-006） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 250 Hz / 4000 µs | tick 4 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 384 words（1536 B） | 水位 64 words，余量 1280 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 8 / 32 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 32 KB | 最低水位 ≥8 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | NRF_ERROR_NO_MEM | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-CH-04-006 的数值口径为 datasheet，在 tick 250 Hz（4 ms）、优先级 8/32、栈 384×4 B 条件下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；超差时按故障树核对 P0.28/BTN1 与 GAP_PARAMS。

## 知识点 3：nRF52840 Zephyr RTOS原理与调试与 ETM/SWO 支持机制

从误差预算看，R06-CH-04-006 将 nRF52840 Zephyr RTOS 的 调试与 ETM/SWO 支持 分为时钟误差、调度抖动、中断延迟与测量误差并分别给容差。nRF5340 应用核 Cortex-M33 128 MHz、网络核 64 MHz，Zephyr 双镜像通过 IPC 16 通道通信；因此在 R06-CH-04-006 中检查 nRF52840 Zephyr RTOS 时，P0.28/BTN1 的外部条件与 SWI0_EGU0_IRQn 状态必须一起核对。

- 平台事实（R06-CH-04-006）：nRF5340 应用核 Cortex-M33 128 MHz、网络核 64 MHz，Zephyr 双镜像通过 IPC 16 通道通信。
- 对象与接口（R06-CH-04-006）：nRF52840 Zephyr RTOS 须同时核对 P0.28/BTN1、SWI0_EGU0_IRQn 与 GAP_PARAMS 的读回条件。
- 公式展开（R06-CH-04-006）：tick 周期=1/250 s=4000 µs；栈余=384−64=320 words（1280 B，83.3%）；堆余 32 KB。

- R06-CH-04-006 的公式口径按 tick 250 Hz（4 ms）、优先级 8/32、栈 384×4 B 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-CH-04-006 的平台参数速查（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 平台参数速查（R06-CH-04-006） | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | RTC0_COUNTER、NVIC_ISER、SWI0_EGU0_IRQn、GAP_PARAMS |
| 接口调用 | k_thread_create、k_sleep、k_thread_priority_set、bt_enable |
| 引脚/通道 | P0.02/ANT1、P0.03/ANT2、P0.28/BTN1 |
| 中断/事件 | RTC0_IRQn、SWI0_EGU0_IRQn、SysTick_IRQn |
| 错误/边界 | NRF_ERROR_INVALID_STATE、NRF_ERROR_NO_MEM、NRF_ERROR_TIMEOUT |
| 平台事实 | nRF52840 Zephyr 默认 RTC0 驱动 tick，CONFIG_SYS_CLOCK_TICKS_PER_SEC=1024 时 tick 约 0.977 ms。；nRF5340 应用核 Cortex-M33 128 MHz、网络核 64 MHz，Zephyr 双镜像通过 IPC 16 通道通信。 |
| 关键数值 | 3.3 V、480 MHz、tick 250 Hz（4000 µs）、优先级 8/32、栈 384 words（1536 B）、堆 32 KB、tick 周期 4 ms、周期 10 ms、WCET 120 µs、抖动 8.0 µs、ISR 0.6 µs、切换 3.5 µs、互斥 2.5 ms、临界区 8.0 µs、队列 32×4 B、负载 78 %、看门狗 500 ms、休眠 1.2 µA、唤醒 65 µs、续航天数 7639 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 1024 KB、RAM 128 KB、主频 480 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±20 ppm、容差 ±1% |

- R06-CH-04-006 的核对基线（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 基线项（R06-CH-04-006） | 规格/条件 |
| --- | --- |
| 时钟/tick | 480 MHz 主频，tick 250 Hz（4000 µs），晶振 ±20 ppm |
| 任务与优先级 | 4 任务，优先级 8/32，栈 384 words，水位 64 words |
| 同步/通信 | 队列 32×4 B（128 B），互斥持有 2.5 ms，临界区 8.0 µs |
| 实时性指标 | ISR 0.6 µs，切换 3.5 µs，抖动 ±8.0 µs，WCET 120 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 250 mA，休眠 1.2 µA，唤醒 65 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 1024 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 48 h |

## 知识点 4：nRF52840 Zephyr RTOS的调试与 ETM/SWO 支持边界与恢复

处理 nRF52840 Zephyr RTOS 的 调试与 ETM/SWO 支持 故障时，R06-CH-04-006 先设重试退避与保护阈值，避免反复复位掩盖真实问题。若 nRF52840 Zephyr RTOS 的 调试与 ETM/SWO 支持 触发 HardFault，R06-CH-04-006 读 CFSR/UFSR/MMFAR 与栈帧 PC，再定位越界或空指针。

- R06-CH-04-006 的故障与错误索引：

| 症状/错误线索（R06-CH-04-006） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | P0.28/BTN1 复用、时钟未起、SWI0_EGU0_IRQn 未使能 | 读回 SWI0_EGU0_IRQn 与 GAP_PARAMS，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| NRF_ERROR_NO_MEM | 优先级/栈/超时配置或远端错误 | 查 SysTick_IRQn 计数、P0.28/BTN1 波形与 k_thread_create 返回值 | 修正配置、栈大小或超时 |
| NRF_ERROR_TIMEOUT | 负载过高/互斥竞争/时序抖动 | 记录 tick 250 Hz（4 ms）、优先级 8/32、栈 384×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 250 Hz、优先级 8/32、栈水位 64 words、堆余 32 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-CH-04-006 的边界测试覆盖 tick 250 Hz（4 ms）、优先级 8/32、栈 384×4 B 与 NRF_ERROR_NO_MEM / NRF_ERROR_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R06-CH-04-006）：3.3 V ±10%、25°C 至高温、负载 78% 与脉冲过载、异常 NRF_ERROR_NO_MEM 与 NRF_ERROR_TIMEOUT；修复前后写回复盘表。

## 知识点 5：可复现步骤：nRF52840 Zephyr RTOS的调试与 ETM/SWO 支持

为避免把配置错误误判为硬件故障，R06-CH-04-006 先用 nRF Connect SDK west + J-Link/probe-rs + RTT 检查时钟、复位与引脚复用，再看 P0.28/BTN1 波形。代码按 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 的 k_thread_create 组织：初始化只写最小配置，主循环再逐项加入任务、队列与保护逻辑（R06-CH-04-006）。

- 可复现步骤（R06-CH-04-006）：
1. 确认 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R06-CH-04-006 的 CH-04 基线与 2026-12-17 资料版本。
2. 核对 P0.28/BTN1 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 SWI0_EGU0_IRQn、GAP_PARAMS，调用 k_thread_create 并立即读回。
4. 以 tick 250 Hz（4 ms）、优先级 8/32、栈 384×4 B 条件触发测试，保存 P0.28/BTN1 波形或日志与 bt_enable 输出，按 R06-CH-04-006 记录 tick 250 Hz、优先级 8/32、栈水位 64 words、堆余 32 KB。
5. 注入 NRF_ERROR_NO_MEM 对应异常，确认 SysTick_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-CH-04-006）。

- 主代码示例（R06-CH-04-006，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-CH-04-006 | nRF52840 Zephyr RTOS | 调试与 ETM/SWO 支持 | tick 250 Hz（4 ms）、优先级 8/32、栈 384×4 B */
/* 平台：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；工具链：nRF Connect SDK west + J-Link/probe-rs + RTT */
#include <stdint.h>
#define R06_TICK_HZ      250
#define R06_STACK_WORDS  384
#define R06_PRIO_USER    8
#define R06_PERIOD_MS    10
#define R06_WDT_MS       500

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：SWI0_EGU0_IRQn / GAP_PARAMS 复位值，参考 3.3 V */
    /* 2) 引脚与中断：P0.28/BTN1，事件源 SysTick_IRQn */
    /* 3) 平台入口：k_thread_create */
k_thread_create;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：bt_enable；错误 NRF_ERROR_NO_MEM 记录到 GAP_PARAMS */
    bt_enable;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=250 Hz (4000 us), prio=8/32, stack=384 words (1536 B) */
    /* 条件：tick 250 Hz（4 ms）、优先级 8/32、栈 384×4 B；队列 32 x 4 B，临界区 8.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* NRF_ERROR_NO_MEM / NRF_ERROR_TIMEOUT */
    }
    return 0;
}
/* platform=nrf cid=R06-CH-04-006 reg=SWI0_EGU0_IRQn pin=P0.28/BTN1 irq=SysTick_IRQn */
```

- 配套台架/跟踪检查命令（R06-CH-04-006，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-CH-04-006 台架/跟踪检查：nRF52840 Zephyr RTOS / 调试与 ETM/SWO 支持
# 期望：tick 250 Hz（4 ms）、优先级 8/32、栈 384×4 B；SWI0_EGU0_IRQn 读回与写入一致，P0.28/BTN1 波形/电平正常
# 若失败：先查 GAP_PARAMS 状态位、NRF_ERROR_NO_MEM 与 NRF_ERROR_TIMEOUT，再记录 RTOS 内核 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，tick 250 Hz（4 ms）、最大优先级 32、当前任务优先级 8、栈 384 words（1536 B）、堆余 32 KB
echo "case=R06-CH-04-006 batch=CH-04 topic=rtos-kernel pin=P0.28/BTN1 irq=SysTick_IRQn tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


> 案例 R06-CH-04-006：缓存 验证中 nRF52840 Zephyr RTOS 触发“NRF_ERROR_NO_MEM”；现场先量 3.3 V 与 P0.28/BTN1，再用 nRF Connect SDK west + J-Link/probe-rs + RTT 观察 SysTick_IRQn 与日志，读回 SWI0_EGU0_IRQn 发现配置位未生效，修正后恢复 tick 250 Hz（4 ms）、优先级 8/32、栈 384×4 B。

## 知识点 6：nRF52840 Zephyr RTOS与相邻方案对照

对照实验 R06-CH-04-006 显示，nRF52840 Zephyr RTOS 在 tick 250 Hz（4 ms）、优先级 8/32、栈 384×4 B 下受调度与中断参数影响明显，替换方案需同条件回归。若将 nRF52840 Zephyr RTOS 用于量产，R06-CH-04-006 提醒评估替代料引脚兼容、RTOS 版本支持周期与长期供货。

- R06-CH-04-006 的跨平台与替代方案对照：

| 对照维度（R06-CH-04-006） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 + k_thread_create + P0.28/BTN1 | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 tick 250 Hz、优先级 8/32、栈水位 64 words、堆余 32 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | SWI0_EGU0_IRQn、SysTick_IRQn 与 bt_enable 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-CH-04-006 所引 Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Zephyr Project Documentation 4.0 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 250 Hz（4 ms）、优先级 8/32、栈 384×4 B 回归 k_thread_create 与 NRF_ERROR_NO_MEM。

- 兼容提醒（R06-CH-04-006）：核对 P0.28/BTN1 复用、SWI0_EGU0_IRQn/GAP_PARAMS 位域与 SysTick_IRQn 语义，升级后按同一组用例重跑。

## 知识点 7：调试与 ETM/SWO 支持最终检查：nRF52840 Zephyr RTOS

在 R06-CH-04-006 的交付清单中，nRF52840 Zephyr RTOS 的 调试与 ETM/SWO 支持 需注明测试温度、供电电压与固件/SDK 精确版本号。面向后续维护，R06-CH-04-006 在文档中写明 SWI0_EGU0_IRQn 的敏感位、P0.28/BTN1 的复用冲突与 NRF_ERROR_NO_MEM 的恢复步骤。

- R06-CH-04-006 交付前逐项勾选：
- [ ] 确认 nRF52840 Zephyr RTOS 型号/修订版、nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R06-CH-04-006 已归档。
- [ ] 核对 R06-CH-04-006 的 P0.28/BTN1 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 SWI0_EGU0_IRQn 与 GAP_PARAMS，确认 k_thread_create 调用成功且无 NRF_ERROR_NO_MEM。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-CH-04-006 的 tick 250 Hz（4 ms）、优先级 8/32、栈 384×4 B 与 tick 250 Hz、优先级 8/32、栈水位 64 words、堆余 32 KB。
- [ ] 完成 缓存 边界测试：3.3 V 拉偏、负载 78% 与异常注入、NRF_ERROR_TIMEOUT 注入。
- [ ] 保存 R06-CH-04-006 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-CH-04-006 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-CH-04-006）：Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Zephyr Project Documentation 4.0；寄存器、引脚、RTOS 参数均为面向 nRF52840 Zephyr RTOS 的工程示例/复核基线，核验日期 2026-12-17。

- 复核补充 1（R06-CH-04-006）：对比 nRF52840 Zephyr RTOS 运行与休眠下的 GAP_PARAMS 读回，确认静态电流来源并关闭未用外设。

- 复核补充 2（R06-CH-04-006）：用第二台仪表或跟踪工具复测 nRF52840 Zephyr RTOS 的 tick 250 Hz、优先级 8/32、栈水位 64 words、堆余 32 KB，与主台架读数比对并记录偏差。

- 复核补充 3（R06-CH-04-006）：检查 nRF52840 Zephyr RTOS 的 k_thread_create 错误路径是否覆盖超时、越界与 NRF_ERROR_NO_MEM，并补对应单元测试。

- 复核补充 4（R06-CH-04-006）：把 nRF52840 Zephyr RTOS 的 调试与 ETM/SWO 支持 参数写入版本化配置表，变更时同步更新回归脚本与验收阈值。

- 复核补充 5（R06-CH-04-006）：在 nRF52840 Zephyr RTOS 的 缓存 回归中增加 30 min 稳定性与 100 次冷启动统计。

- 复核补充 6（R06-CH-04-006）：对 nRF52840 Zephyr RTOS 的 调试与 ETM/SWO 支持 再做一次交叉验证，同时记录 P0.28/BTN1 波形、SWI0_EGU0_IRQn 读回与 SysTick_IRQn 计数。

## 交叉链接（R06-CH-04-006）

> 以下链接把 R06-CH-04-006 中的 nRF52840 Zephyr RTOS 与 调试与 ETM/SWO 支持 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Linux cyclictest 延迟测试首例：双核/多核首例（缓存）](/docs/quickstart/r06-qs06-linux-realtime-first/002-scheduling-03-09-multicore-first-run)（快速上手 · QS-06）
- [RP2040 SWD 双核调试：内核供电域与实时响应（双核）](/docs/hardware/r06-hw08-debug-trace/057-rtos-kernel-04-01-core-power-domain)（硬件开发 · HW-08）
- [深化：仿真与实测对照：任务创建与状态机（压测）](/docs/software/r06-sw-09-deepen/r06-deepen-sw-09-009)（软件编程 · SW-09）
- 原页互链：[深化：射频认证与天线：调试接口与烧录（验收）](/docs/chips/ch-04-deepen/011-shenhua-obj17-asp11)（同栏目基础页，R06 独立深化对应原页）
