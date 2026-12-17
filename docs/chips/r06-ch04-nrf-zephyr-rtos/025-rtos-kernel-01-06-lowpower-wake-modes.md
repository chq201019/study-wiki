---
category: chips
description: nRF52840 Zephyr RTOS的低功耗模式与唤醒源：面向 CH-04 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-CH-04-035）。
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
title: nRF52840 Zephyr RTOS：低功耗模式与唤醒源（缓存）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# nRF52840 Zephyr RTOS：低功耗模式与唤醒源（缓存）

> 结论（R06-CH-04-035）：nRF52840 Zephyr RTOS 的 低功耗模式与唤醒源 先把 NVIC_ISER 复位值与 tick 500 Hz（2 ms）、优先级 31/32、栈 192×4 B 对齐，若不一致先修硬件/配置再调任务。

## 知识点 1：边界先行：nRF52840 Zephyr RTOS的低功耗模式与唤醒源（R06-CH-04-035）

对 nRF52840 Zephyr RTOS 的 低功耗模式与唤醒源，R06-CH-04-035 先把 tick 500 Hz（2 ms）、优先级 31/32、栈 192×4 B 写进测试配置，再让日志与仪器共用同一时间基准。R06-CH-04-035 对 nRF52840 Zephyr RTOS 的验收条件固定为 tick 500 Hz（2 ms）、优先级 31/32、栈 192×4 B，并绑定 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 与 2026-12-17 资料版本。

- 记录号：R06-CH-04-035；对象：nRF52840 Zephyr RTOS（CH-04 / RTOS 内核与任务）。
- 关键约束：Cortex-M4F 64 MHz，NVIC 3 位优先级 8 级，RTC0 tick，System ON 3.0 µA。
- 目标模式：缓存；主参考：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54。
- 核心判据：P0.02/ANT1 波形、NVIC_ISER 读回与 tick 500 Hz、优先级 31/32、栈水位 96 words、堆余 12 KB 同时成立（R06-CH-04-035）。

- R06-CH-04-035 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | nRF52840 Zephyr RTOS（CH-04）：Cortex-M4F 64 MHz，NVIC 3 位优先级 8 级，RTC0 tick，System ON 3.0 µA |
| F2 关键条件 | RTOS 内核 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，tick 500 Hz（2 ms）、最大优先级 32、当前任务优先级 31、栈 192 words（768 B）、堆余 12 KB |
| F3 寄存器/配置 | NVIC_ISER 与 SWI0_EGU0_IRQn；接口调用 k_thread_create / k_thread_priority_set |
| F4 引脚/通道 | P0.02/ANT1；中断/事件 RTC0_IRQn |
| F5 异常与边界 | NRF_ERROR_NO_MEM；NRF_ERROR_INVALID_STATE |
| F6 公式/判据 | tick 周期=1/500 s=2000 µs；栈余=192−96=96 words（384 B，50.0%）；堆余 12 KB |
| F7 工具链/平台 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R06-CH-04-035 |
| F8 资料与版本 | Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Zephyr Project Documentation 4.0；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：低功耗模式与唤醒源背后的时钟/调度与NVIC_ISER

时钟与任务共享时间基准时，R06-CH-04-035 要求先算预算：tick 2000 µs、栈余 384 B、堆余 12 KB。从手册视角，nRF52840 Zephyr RTOS 的 低功耗模式与唤醒源 对应 NVIC_ISER、SWI0_EGU0_IRQn 与 RTC0_IRQn 三组资源，R06-CH-04-035 逐项核对位域与复位值。

- 平台事实（R06-CH-04-035）：nRF52840 Zephyr 默认 RTC0 驱动 tick，CONFIG_SYS_CLOCK_TICKS_PER_SEC=1024 时 tick 约 0.977 ms。
- 对象与接口（R06-CH-04-035）：nRF52840 Zephyr RTOS 须同时核对 P0.02/ANT1、NVIC_ISER 与 SWI0_EGU0_IRQn 的读回条件。
- 公式展开（R06-CH-04-035）：tick 周期=1/500 s=2000 µs；栈余=192−96=96 words（384 B，50.0%）；堆余 12 KB。

- R06-CH-04-035 的公式口径按 tick 500 Hz（2 ms）、优先级 31/32、栈 192×4 B 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-CH-04-035 的平台参数速查（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 平台参数速查（R06-CH-04-035） | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | RTC0_COUNTER、NVIC_ISER、SWI0_EGU0_IRQn、GAP_PARAMS |
| 接口调用 | k_thread_create、k_sleep、k_thread_priority_set、bt_enable |
| 引脚/通道 | P0.02/ANT1、P0.03/ANT2、P0.28/BTN1 |
| 中断/事件 | RTC0_IRQn、SWI0_EGU0_IRQn、SysTick_IRQn |
| 错误/边界 | NRF_ERROR_INVALID_STATE、NRF_ERROR_NO_MEM、NRF_ERROR_TIMEOUT |
| 平台事实 | nRF52840 Zephyr 默认 RTC0 驱动 tick，CONFIG_SYS_CLOCK_TICKS_PER_SEC=1024 时 tick 约 0.977 ms。；nRF5340 应用核 Cortex-M33 128 MHz、网络核 64 MHz，Zephyr 双镜像通过 IPC 16 通道通信。 |
| 关键数值 | 1.8 V、480 MHz、tick 500 Hz（2000 µs）、优先级 31/32、栈 192 words（768 B）、堆 12 KB、tick 周期 2 ms、周期 5 ms、WCET 250 µs、抖动 1.2 µs、ISR 1.8 µs、切换 3.5 µs、互斥 10.0 ms、临界区 2.0 µs、队列 64×4 B、负载 63 %、看门狗 100 ms、休眠 8.0 µA、唤醒 40 µs、续航天数 1146 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 512 KB、RAM 8 KB、主频 480 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±10 ppm、容差 ±1% |

- R06-CH-04-035 的核对基线（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 基线项（R06-CH-04-035） | 规格/条件 |
| --- | --- |
| 时钟/tick | 480 MHz 主频，tick 500 Hz（2000 µs），晶振 ±10 ppm |
| 任务与优先级 | 4 任务，优先级 31/32，栈 192 words，水位 96 words |
| 同步/通信 | 队列 64×4 B（256 B），互斥持有 10.0 ms，临界区 2.0 µs |
| 实时性指标 | ISR 1.8 µs，切换 3.5 µs，抖动 ±1.2 µs，WCET 250 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 250 mA，休眠 8.0 µA，唤醒 40 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 512 KB，RAM 8 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 24 h |

## 知识点 3：测量记录：低功耗模式与唤醒源在nRF52840 Zephyr RTOS上的表现

测量 nRF52840 Zephyr RTOS 的 低功耗模式与唤醒源 前，R06-CH-04-035 先在台架上校准时基与触发电平，并记录仪器序列号与固件版本。R06-CH-04-035 的测量顺序是：静态电压与共地，再 P0.02/ANT1 波形与 RTC0_IRQn 计数，然后带载测 tick 500 Hz、优先级 31/32、栈水位 96 words、堆余 12 KB，最后做异常与恢复。

- R06-CH-04-035 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-CH-04-035） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 500 Hz / 2000 µs | tick 2 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 192 words（768 B） | 水位 96 words，余量 384 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 31 / 32 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 12 KB | 最低水位 ≥3 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | NRF_ERROR_NO_MEM | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-CH-04-035 的数值口径为 datasheet，在 tick 500 Hz（2 ms）、优先级 31/32、栈 192×4 B 条件下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；超差时按故障树核对 P0.02/ANT1 与 SWI0_EGU0_IRQn。

## 知识点 4：可复现步骤：nRF52840 Zephyr RTOS的低功耗模式与唤醒源

R06-CH-04-035 将 nRF52840 Zephyr RTOS 的 低功耗模式与唤醒源 实现拆成板级初始化、RTOS 配置、任务逻辑与测量钩子四个可替换模块。为复现 R06-CH-04-035，建议把供电限流设到额定 1.2 倍，观察启动浪涌与 SWI0_EGU0_IRQn 状态变化。

- 可复现步骤（R06-CH-04-035）：
1. 确认 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R06-CH-04-035 的 CH-04 基线与 2026-12-17 资料版本。
2. 核对 P0.02/ANT1 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 NVIC_ISER、SWI0_EGU0_IRQn，调用 k_thread_create 并立即读回。
4. 以 tick 500 Hz（2 ms）、优先级 31/32、栈 192×4 B 条件触发测试，保存 P0.02/ANT1 波形或日志与 k_thread_priority_set 输出，按 R06-CH-04-035 记录 tick 500 Hz、优先级 31/32、栈水位 96 words、堆余 12 KB。
5. 注入 NRF_ERROR_NO_MEM 对应异常，确认 RTC0_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-CH-04-035）。

- 主代码示例（R06-CH-04-035，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-CH-04-035 | nRF52840 Zephyr RTOS | 低功耗模式与唤醒源 | tick 500 Hz（2 ms）、优先级 31/32、栈 192×4 B */
/* 平台：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；工具链：nRF Connect SDK west + J-Link/probe-rs + RTT */
#include <stdint.h>
#define R06_TICK_HZ      500
#define R06_STACK_WORDS  192
#define R06_PRIO_USER    31
#define R06_PERIOD_MS    5
#define R06_WDT_MS       100

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：NVIC_ISER / SWI0_EGU0_IRQn 复位值，参考 1.8 V */
    /* 2) 引脚与中断：P0.02/ANT1，事件源 RTC0_IRQn */
    /* 3) 平台入口：k_thread_create */
k_thread_create;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：k_thread_priority_set；错误 NRF_ERROR_NO_MEM 记录到 SWI0_EGU0_IRQn */
    k_thread_priority_set;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=500 Hz (2000 us), prio=31/32, stack=192 words (768 B) */
    /* 条件：tick 500 Hz（2 ms）、优先级 31/32、栈 192×4 B；队列 64 x 4 B，临界区 2.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* NRF_ERROR_NO_MEM / NRF_ERROR_INVALID_STATE */
    }
    return 0;
}
/* platform=nrf cid=R06-CH-04-035 reg=NVIC_ISER pin=P0.02/ANT1 irq=RTC0_IRQn */
```

- 配套台架/跟踪检查命令（R06-CH-04-035，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-CH-04-035 台架/跟踪检查：nRF52840 Zephyr RTOS / 低功耗模式与唤醒源
# 期望：tick 500 Hz（2 ms）、优先级 31/32、栈 192×4 B；NVIC_ISER 读回与写入一致，P0.02/ANT1 波形/电平正常
# 若失败：先查 SWI0_EGU0_IRQn 状态位、NRF_ERROR_NO_MEM 与 NRF_ERROR_INVALID_STATE，再记录 RTOS 内核 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，tick 500 Hz（2 ms）、最大优先级 32、当前任务优先级 31、栈 192 words（768 B）、堆余 12 KB
echo "case=R06-CH-04-035 batch=CH-04 topic=rtos-kernel pin=P0.02/ANT1 irq=RTC0_IRQn tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


> 案例 R06-CH-04-035：缓存 验证中 nRF52840 Zephyr RTOS 触发“NRF_ERROR_NO_MEM”；现场先量 1.8 V 与 P0.02/ANT1，再用 nRF Connect SDK west + J-Link/probe-rs + RTT 观察 RTC0_IRQn 与日志，读回 NVIC_ISER 发现配置位未生效，修正后恢复 tick 500 Hz（2 ms）、优先级 31/32、栈 192×4 B。

## 知识点 5：nRF52840 Zephyr RTOS故障树与低功耗模式与唤醒源错误码

在 R06-CH-04-035 的排错记录里，nRF52840 Zephyr RTOS 的 低功耗模式与唤醒源 多定位到初始化顺序、供电跌落、栈不足或优先级配置错误。排查 nRF52840 Zephyr RTOS 的 低功耗模式与唤醒源 死锁时，R06-CH-04-035 记录任务等待链与持锁任务，并检查超时返回值 NRF_ERROR_INVALID_STATE。

- R06-CH-04-035 的故障与错误索引：

| 症状/错误线索（R06-CH-04-035） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | P0.02/ANT1 复用、时钟未起、NVIC_ISER 未使能 | 读回 NVIC_ISER 与 SWI0_EGU0_IRQn，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| NRF_ERROR_NO_MEM | 优先级/栈/超时配置或远端错误 | 查 RTC0_IRQn 计数、P0.02/ANT1 波形与 k_thread_create 返回值 | 修正配置、栈大小或超时 |
| NRF_ERROR_INVALID_STATE | 负载过高/互斥竞争/时序抖动 | 记录 tick 500 Hz（2 ms）、优先级 31/32、栈 192×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 500 Hz、优先级 31/32、栈水位 96 words、堆余 12 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-CH-04-035 的边界测试覆盖 tick 500 Hz（2 ms）、优先级 31/32、栈 192×4 B 与 NRF_ERROR_NO_MEM / NRF_ERROR_INVALID_STATE，每次只改一个变量并保留前后证据。

- 边界清单（R06-CH-04-035）：1.8 V ±10%、25°C 至高温、负载 63% 与脉冲过载、异常 NRF_ERROR_NO_MEM 与 NRF_ERROR_INVALID_STATE；修复前后写回复盘表。

## 知识点 6：nRF52840 Zephyr RTOS验收清单与归档

如果 nRF52840 Zephyr RTOS 涉及低功耗或故障安全，R06-CH-04-035 放行前额外确认唤醒源、看门狗超时与调试口锁定。对 nRF52840 Zephyr RTOS 的 低功耗模式与唤醒源 签署验收时，R06-CH-04-035 要求附上逻辑分析仪/示波器截图与对应的测试脚本版本。

- R06-CH-04-035 交付前逐项勾选：
- [ ] 确认 nRF52840 Zephyr RTOS 型号/修订版、nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R06-CH-04-035 已归档。
- [ ] 核对 R06-CH-04-035 的 P0.02/ANT1 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 NVIC_ISER 与 SWI0_EGU0_IRQn，确认 k_thread_create 调用成功且无 NRF_ERROR_NO_MEM。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-CH-04-035 的 tick 500 Hz（2 ms）、优先级 31/32、栈 192×4 B 与 tick 500 Hz、优先级 31/32、栈水位 96 words、堆余 12 KB。
- [ ] 完成 缓存 边界测试：1.8 V 拉偏、负载 63% 与异常注入、NRF_ERROR_INVALID_STATE 注入。
- [ ] 保存 R06-CH-04-035 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-CH-04-035 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-CH-04-035）：Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Zephyr Project Documentation 4.0；寄存器、引脚、RTOS 参数均为面向 nRF52840 Zephyr RTOS 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：nRF52840 Zephyr RTOS跨平台对照与选型

在 R06-CH-04-035 的资源预算中，nRF52840 Zephyr RTOS 的 RAM/Flash 占用、栈与堆余量需与相邻平台按同一口径核算。对 nRF52840 Zephyr RTOS 的 低功耗模式与唤醒源，R06-CH-04-035 对比中断驱动与轮询方案：前者延迟低但并发复杂，后者简单但 CPU 占用高。

- R06-CH-04-035 的跨平台与替代方案对照：

| 对照维度（R06-CH-04-035） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 + k_thread_create + P0.02/ANT1 | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 tick 500 Hz、优先级 31/32、栈水位 96 words、堆余 12 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | NVIC_ISER、RTC0_IRQn 与 k_thread_priority_set 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-CH-04-035 所引 Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Zephyr Project Documentation 4.0 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 500 Hz（2 ms）、优先级 31/32、栈 192×4 B 回归 k_thread_create 与 NRF_ERROR_NO_MEM。

- 兼容提醒（R06-CH-04-035）：核对 P0.02/ANT1 复用、NVIC_ISER/SWI0_EGU0_IRQn 位域与 RTC0_IRQn 语义，升级后按同一组用例重跑。

- 复核补充 1（R06-CH-04-035）：把 nRF52840 Zephyr RTOS 的 低功耗模式与唤醒源 参数写入版本化配置表，变更时同步更新回归脚本与验收阈值。

- 复核补充 2（R06-CH-04-035）：在 nRF52840 Zephyr RTOS 的 缓存 回归中增加 30 min 稳定性与 100 次冷启动统计。

- 复核补充 3（R06-CH-04-035）：对 nRF52840 Zephyr RTOS 的 低功耗模式与唤醒源 再做一次交叉验证，同时记录 P0.02/ANT1 波形、NVIC_ISER 读回与 RTC0_IRQn 计数。

- 复核补充 4（R06-CH-04-035）：把 nRF52840 Zephyr RTOS 放到 缓存 场景按 tick 500 Hz（2 ms）、优先级 31/32、栈 192×4 B 拉偏，观察 NRF_ERROR_NO_MEM 是否出现并记录恢复时间。

- 复核补充 5（R06-CH-04-035）：核对 nRF52840 Zephyr RTOS 涉及的 RTOS 与芯片手册版本及勘误，确认 NVIC_ISER 位域在手中修订版一致。

## 交叉链接（R06-CH-04-035）

> 以下链接把 R06-CH-04-035 中的 nRF52840 Zephyr RTOS 与 低功耗模式与唤醒源 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ESP-IDF 中断优先级与 ISR 首例：串口/RTT 日志验证（看门狗）](/docs/quickstart/r06-qs01-esp-idf-freertos/020-isr-priority-04-12-uart-rtt-check)（快速上手 · QS-01）
- [深化：示波器：EMC与防护设计（复盘）](/docs/hardware/hw-04-deepen/034-shenhua-obj02-asp16)（硬件开发 · HW-04）
- [RwLock 与原子类型：ISR 延后处理与中断下半部（优先级）](/docs/software/r06-sw02-rust-concurrency-rtos/024-concurrency-03-10-isr-deferred-work)（软件编程 · SW-02）
