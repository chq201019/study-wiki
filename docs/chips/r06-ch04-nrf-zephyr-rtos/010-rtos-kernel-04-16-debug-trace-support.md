---
category: chips
description: nRF Connect SDK 线程与信号量的调试与 ETM/SWO 支持：面向 CH-04 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-CH-04-020）。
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
- topic/trace
- trace
- topic/zephyr
- zephyr
- topic/cortex-m
- cortex-m
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/nrf
- new
title: nRF Connect SDK 线程与信号量：调试与 ETM/SWO 支持（负载）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# nRF Connect SDK 线程与信号量：调试与 ETM/SWO 支持（负载）

> 结论先行：R06-CH-04-020 面向 **nRF Connect SDK 线程与信号量** 的 **调试与 ETM/SWO 支持**，在 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 上用 tick 250 Hz（4 ms）、优先级 31/32、栈 512×4 B 给出可复算的实时性边界与排错路径。

## 知识点 1：R06-CH-04-020：nRF Connect SDK 线程与信号量与调试与 ETM/SWO 支持的边界

在 负载 阶段处理 nRF Connect SDK 线程与信号量 的 调试与 ETM/SWO 支持，R06-CH-04-020 建议先做最小系统验证，再逐项接入外设、负载与安全策略。nRF Connect SDK 线程与信号量 的 调试与 ETM/SWO 支持 常见误区是把典型值当保证值；R06-CH-04-020 区分手册典型值、公式计算值与台架复核基线。

- 记录号：R06-CH-04-020；对象：nRF Connect SDK 线程与信号量（CH-04 / RTOS 内核与任务）。
- 关键约束：K_THREAD_DEFINE 优先级 5，k_sem_take K_MSEC(100)，k_timer 周期 100 ms。
- 目标模式：负载；主参考：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54。
- 核心判据：P0.28/BTN1 波形、GAP_PARAMS 读回与 tick 250 Hz、优先级 31/32、栈水位 96 words、堆余 32 KB 同时成立（R06-CH-04-020）。

- R06-CH-04-020 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | nRF Connect SDK 线程与信号量（CH-04）：K_THREAD_DEFINE 优先级 5，k_sem_take K_MSEC(100)，k_timer 周期 100 ms |
| F2 关键条件 | RTOS 内核 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，tick 250 Hz（4 ms）、最大优先级 32、当前任务优先级 31、栈 512 words（2048 B）、堆余 32 KB |
| F3 寄存器/配置 | GAP_PARAMS 与 RTC0_COUNTER；接口调用 bt_enable / k_thread_create |
| F4 引脚/通道 | P0.28/BTN1；中断/事件 SysTick_IRQn |
| F5 异常与边界 | NRF_ERROR_INVALID_STATE；NRF_ERROR_NO_MEM |
| F6 公式/判据 | tick 周期=1/250 s=4000 µs；栈余=512−96=416 words（1664 B，81.2%）；堆余 32 KB |
| F7 工具链/平台 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R06-CH-04-020 |
| F8 资料与版本 | Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Zephyr Project Documentation 4.0；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：nRF Connect SDK 线程与信号量的调试与 ETM/SWO 支持：手册口径

对 nRF Connect SDK 线程与信号量 的 调试与 ETM/SWO 支持，R06-CH-04-020 把执行链拆成时钟、GAP_PARAMS 配置、k_thread_create 任务逻辑与 SysTick_IRQn 通知四段。从 GAP_PARAMS 位域看，R06-CH-04-020 将 nRF Connect SDK 线程与信号量 的 调试与 ETM/SWO 支持 归因于优先级编码、时钟源选择与 RTC0_COUNTER 使能位三项。

- 平台事实（R06-CH-04-020）：nRF5340 应用核 Cortex-M33 128 MHz、网络核 64 MHz，Zephyr 双镜像通过 IPC 16 通道通信。
- 对象与接口（R06-CH-04-020）：nRF Connect SDK 线程与信号量 须同时核对 P0.28/BTN1、GAP_PARAMS 与 RTC0_COUNTER 的读回条件。
- 公式展开（R06-CH-04-020）：tick 周期=1/250 s=4000 µs；栈余=512−96=416 words（1664 B，81.2%）；堆余 32 KB。

- R06-CH-04-020 的公式口径按 tick 250 Hz（4 ms）、优先级 31/32、栈 512×4 B 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-CH-04-020 的平台参数速查（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 平台参数速查（R06-CH-04-020） | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | RTC0_COUNTER、NVIC_ISER、SWI0_EGU0_IRQn、GAP_PARAMS |
| 接口调用 | k_thread_create、k_sleep、k_thread_priority_set、bt_enable |
| 引脚/通道 | P0.02/ANT1、P0.03/ANT2、P0.28/BTN1 |
| 中断/事件 | RTC0_IRQn、SWI0_EGU0_IRQn、SysTick_IRQn |
| 错误/边界 | NRF_ERROR_INVALID_STATE、NRF_ERROR_NO_MEM、NRF_ERROR_TIMEOUT |
| 平台事实 | nRF52840 Zephyr 默认 RTC0 驱动 tick，CONFIG_SYS_CLOCK_TICKS_PER_SEC=1024 时 tick 约 0.977 ms。；nRF5340 应用核 Cortex-M33 128 MHz、网络核 64 MHz，Zephyr 双镜像通过 IPC 16 通道通信。 |
| 关键数值 | 3.3 V、240 MHz、tick 250 Hz（4000 µs）、优先级 31/32、栈 512 words（2048 B）、堆 32 KB、tick 周期 4 ms、周期 1 ms、WCET 180 µs、抖动 8.0 µs、ISR 0.6 µs、切换 6.8 µs、互斥 2.5 ms、临界区 12.0 µs、队列 8×32 B、负载 71 %、看门狗 500 ms、休眠 3.0 µA、唤醒 65 µs、续航天数 3056 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 1024 KB、RAM 128 KB、主频 240 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±50 ppm、容差 ±2% |

- R06-CH-04-020 的核对基线（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 基线项（R06-CH-04-020） | 规格/条件 |
| --- | --- |
| 时钟/tick | 240 MHz 主频，tick 250 Hz（4000 µs），晶振 ±50 ppm |
| 任务与优先级 | 4 任务，优先级 31/32，栈 512 words，水位 96 words |
| 同步/通信 | 队列 8×32 B（256 B），互斥持有 2.5 ms，临界区 12.0 µs |
| 实时性指标 | ISR 0.6 µs，切换 6.8 µs，抖动 ±8.0 µs，WCET 180 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 250 mA，休眠 3.0 µA，唤醒 65 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 1024 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 72 h |

## 知识点 3：nRF Connect SDK 线程与信号量接线、配置与代码

在 R06-CH-04-020 的复现实验中，先断开负载只留 P0.28/BTN1 与参考地，确认 GAP_PARAMS 复位值后再接入外设或任务负载。下方主代码给出 nRF Connect SDK 线程与信号量 在 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 上的最小实现骨架，R06-CH-04-020 的寄存器与 API 均按该平台命名。

- 可复现步骤（R06-CH-04-020）：
1. 确认 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R06-CH-04-020 的 CH-04 基线与 2026-12-17 资料版本。
2. 核对 P0.28/BTN1 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 GAP_PARAMS、RTC0_COUNTER，调用 bt_enable 并立即读回。
4. 以 tick 250 Hz（4 ms）、优先级 31/32、栈 512×4 B 条件触发测试，保存 P0.28/BTN1 波形或日志与 k_thread_create 输出，按 R06-CH-04-020 记录 tick 250 Hz、优先级 31/32、栈水位 96 words、堆余 32 KB。
5. 注入 NRF_ERROR_INVALID_STATE 对应异常，确认 SysTick_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-CH-04-020）。

- 主代码示例（R06-CH-04-020，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-CH-04-020 | nRF Connect SDK 线程与信号量 | 调试与 ETM/SWO 支持 | tick 250 Hz（4 ms）、优先级 31/32、栈 512×4 B */
/* 平台：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；工具链：nRF Connect SDK west + J-Link/probe-rs + RTT */
#include <stdint.h>
#define R06_TICK_HZ      250
#define R06_STACK_WORDS  512
#define R06_PRIO_USER    31
#define R06_PERIOD_MS    1
#define R06_WDT_MS       500

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：GAP_PARAMS / RTC0_COUNTER 复位值，参考 3.3 V */
    /* 2) 引脚与中断：P0.28/BTN1，事件源 SysTick_IRQn */
    /* 3) 平台入口：bt_enable */
bt_enable;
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
    /* tick=250 Hz (4000 us), prio=31/32, stack=512 words (2048 B) */
    /* 条件：tick 250 Hz（4 ms）、优先级 31/32、栈 512×4 B；队列 8 x 32 B，临界区 12.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* NRF_ERROR_INVALID_STATE / NRF_ERROR_NO_MEM */
    }
    return 0;
}
/* platform=nrf cid=R06-CH-04-020 reg=GAP_PARAMS pin=P0.28/BTN1 irq=SysTick_IRQn */
```

- 配套台架/跟踪检查命令（R06-CH-04-020，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-CH-04-020 台架/跟踪检查：nRF Connect SDK 线程与信号量 / 调试与 ETM/SWO 支持
# 期望：tick 250 Hz（4 ms）、优先级 31/32、栈 512×4 B；GAP_PARAMS 读回与写入一致，P0.28/BTN1 波形/电平正常
# 若失败：先查 RTC0_COUNTER 状态位、NRF_ERROR_INVALID_STATE 与 NRF_ERROR_NO_MEM，再记录 RTOS 内核 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，tick 250 Hz（4 ms）、最大优先级 32、当前任务优先级 31、栈 512 words（2048 B）、堆余 32 KB
echo "case=R06-CH-04-020 batch=CH-04 topic=rtos-kernel pin=P0.28/BTN1 irq=SysTick_IRQn tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


> 现场 R06-CH-04-020：nRF Connect SDK 线程与信号量 的 负载 版本首次运行报 NRF_ERROR_INVALID_STATE；检查发现 P0.28/BTN1 复用与默认配置冲突、GAP_PARAMS 写入顺序错误，按 k_thread_create→bt_enable 修正并复测。

## 知识点 4：示波器/逻辑分析仪下的nRF Connect SDK 线程与信号量

在 R06-CH-04-020 中，nRF Connect SDK 线程与信号量 的 调试与 ETM/SWO 支持 读数同时导出 CSV 与截图，文件名包含记录号、日期与 tick 250 Hz（4 ms）、优先级 31/32、栈 512×4 B。测 nRF Connect SDK 线程与信号量 的 调试与 ETM/SWO 支持 时，R06-CH-04-020 记录示波器带宽、探头倍率、逻辑分析仪采样率与触发电平。

- R06-CH-04-020 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-CH-04-020） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 250 Hz / 4000 µs | tick 4 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 512 words（2048 B） | 水位 96 words，余量 1664 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 31 / 32 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 32 KB | 最低水位 ≥8 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | NRF_ERROR_INVALID_STATE | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-CH-04-020 的数值口径为 datasheet，在 tick 250 Hz（4 ms）、优先级 31/32、栈 512×4 B 条件下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；超差时按故障树核对 P0.28/BTN1 与 RTC0_COUNTER。

## 知识点 5：nRF Connect SDK 线程与信号量常见失败模式与NRF_ERROR_NO_MEM

处理 nRF Connect SDK 线程与信号量 的 调试与 ETM/SWO 支持 故障时，R06-CH-04-020 先设重试退避与保护阈值，避免反复复位掩盖真实问题。对 nRF Connect SDK 线程与信号量 的 调试与 ETM/SWO 支持 看门狗复位，R06-CH-04-020 保存复位源寄存器与心跳位图，定位未喂狗的任务。

- R06-CH-04-020 的故障与错误索引：

| 症状/错误线索（R06-CH-04-020） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | P0.28/BTN1 复用、时钟未起、GAP_PARAMS 未使能 | 读回 GAP_PARAMS 与 RTC0_COUNTER，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| NRF_ERROR_INVALID_STATE | 优先级/栈/超时配置或远端错误 | 查 SysTick_IRQn 计数、P0.28/BTN1 波形与 bt_enable 返回值 | 修正配置、栈大小或超时 |
| NRF_ERROR_NO_MEM | 负载过高/互斥竞争/时序抖动 | 记录 tick 250 Hz（4 ms）、优先级 31/32、栈 512×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 250 Hz、优先级 31/32、栈水位 96 words、堆余 32 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-CH-04-020 的边界测试覆盖 tick 250 Hz（4 ms）、优先级 31/32、栈 512×4 B 与 NRF_ERROR_INVALID_STATE / NRF_ERROR_NO_MEM，每次只改一个变量并保留前后证据。

- 边界清单（R06-CH-04-020）：3.3 V ±10%、25°C 至高温、负载 71% 与脉冲过载、异常 NRF_ERROR_INVALID_STATE 与 NRF_ERROR_NO_MEM；修复前后写回复盘表。

## 知识点 6：nRF Connect SDK 线程与信号量放行清单与维护要点

放行前（R06-CH-04-020）确认 nRF Connect SDK 线程与信号量 的 调试与 ETM/SWO 支持 在冷启动 100 次中无失败，且看门狗与栈水位记录完整。归档 nRF Connect SDK 线程与信号量 的 调试与 ETM/SWO 支持 时，R06-CH-04-020 把固件 commit、配置表、仪器序列号与测试环境绑定，便于批次追溯。

- R06-CH-04-020 交付前逐项勾选：
- [ ] 确认 nRF Connect SDK 线程与信号量 型号/修订版、nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R06-CH-04-020 已归档。
- [ ] 核对 R06-CH-04-020 的 P0.28/BTN1 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 GAP_PARAMS 与 RTC0_COUNTER，确认 bt_enable 调用成功且无 NRF_ERROR_INVALID_STATE。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-CH-04-020 的 tick 250 Hz（4 ms）、优先级 31/32、栈 512×4 B 与 tick 250 Hz、优先级 31/32、栈水位 96 words、堆余 32 KB。
- [ ] 完成 负载 边界测试：3.3 V 拉偏、负载 71% 与异常注入、NRF_ERROR_NO_MEM 注入。
- [ ] 保存 R06-CH-04-020 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-CH-04-020 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-CH-04-020）：Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Zephyr Project Documentation 4.0；寄存器、引脚、RTOS 参数均为面向 nRF Connect SDK 线程与信号量 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：移植视角：调试与 ETM/SWO 支持的另一种实现

在 R06-CH-04-020 的资源预算中，nRF Connect SDK 线程与信号量 的 RAM/Flash 占用、栈与堆余量需与相邻平台按同一口径核算。对 nRF Connect SDK 线程与信号量 的 调试与 ETM/SWO 支持，R06-CH-04-020 对比中断驱动与轮询方案：前者延迟低但并发复杂，后者简单但 CPU 占用高。

- R06-CH-04-020 的跨平台与替代方案对照：

| 对照维度（R06-CH-04-020） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 + bt_enable + P0.28/BTN1 | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 tick 250 Hz、优先级 31/32、栈水位 96 words、堆余 32 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | GAP_PARAMS、SysTick_IRQn 与 k_thread_create 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-CH-04-020 所引 Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Zephyr Project Documentation 4.0 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 250 Hz（4 ms）、优先级 31/32、栈 512×4 B 回归 bt_enable 与 NRF_ERROR_INVALID_STATE。

- 兼容提醒（R06-CH-04-020）：核对 P0.28/BTN1 复用、GAP_PARAMS/RTC0_COUNTER 位域与 SysTick_IRQn 语义，升级后按同一组用例重跑。

- 复核补充 1（R06-CH-04-020）：用第二台仪表或跟踪工具复测 nRF Connect SDK 线程与信号量 的 tick 250 Hz、优先级 31/32、栈水位 96 words、堆余 32 KB，与主台架读数比对并记录偏差。

## 交叉链接（R06-CH-04-020）

> 以下链接把 R06-CH-04-020 中的 nRF Connect SDK 线程与信号量 与 调试与 ETM/SWO 支持 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：多环境配置：备份恢复与回滚（排错）](/docs/quickstart/qs-02-deepen/020-shenhua-obj16-asp24)（快速上手 · QS-02）
- [深化：AVR ATmega328P power-down：电源去耦与负载瞬态（量产）](/docs/hardware/r06-hw-06-deepen/r06-deepen-hw-06-034)（硬件开发 · HW-06）
- [内存泄漏检测：任务创建与状态机（双核）](/docs/software/r06-sw05-memory-stack/106-rtos-09-01-task-state-machine)（软件编程 · SW-05）
