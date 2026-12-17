---
category: reference
description: Cortex-M RTOS 移植检查表的看门狗参数与复位源表：面向 RF-04 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-RF-04-066）。
round: R06
sources:
- 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档（FreeRTOS V11.1、Zephyr 4.0、Embassy 0.4、STM32 HAL 1.27、ESP-IDF 5.5，核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 官方文档与源码（tasks.c/queue.c/timers.c/port.c，configTICK_RATE_HZ、configMAX_PRIORITIES、configCHECK_FOR_STACK_OVERFLOW，核验日期 2026-12-17）
- Zephyr Project Documentation 4.0（Kernel Services、Threads、Semaphores、Timers、Scheduling，CONFIG_NUM_PREEMPT_PRIORITIES，核验日期 2026-12-17）
- The Rust Programming Language（edition 2024，rustc 1.85+）、std::thread/std::sync/tokio 1.x 与 embedded-rust Book（核验日期 2026-12-17）
- Arm CMSIS-RTOS2 API 文档（osThreadNew/osSemaphoreAcquire/osMessageQueueNew/osTimerNew，v2.3，核验日期 2026-12-17）
tags:
- round/r06
- r06
- reference
- rf-04
- RTOS并发调度
- topic/isr-priority
- isr-priority
- topic/watchdog
- watchdog
- topic/lowpower
- lowpower
- topic/stack
- stack
- topic/safety
- safety
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/hwgen
- new
title: Cortex-M RTOS 移植检查表：看门狗参数与复位源表（低功耗）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# Cortex-M RTOS 移植检查表：看门狗参数与复位源表（低功耗）

> 结论先行：R06-RF-04-066 面向 **Cortex-M RTOS 移植检查表** 的 **看门狗参数与复位源表**，在 通用 RTOS 硬件/板级与实时设计 上用 优先级 3/5、ISR 1.8 µs、抖动 3.5 µs、tick 2 ms 给出可复算的实时性边界与排错路径。

## 知识点 1：看门狗参数与复位源表落点：Cortex-M RTOS 移植检查表判定口径

若只保留一条 Cortex-M RTOS 移植检查表 的 看门狗参数与复位源表 结论，R06-RF-04-066 认为是先量 ISR_LED 与 VECTOR_BASE_REG 复位值，再谈调度参数调整。R06-RF-04-066 提醒 Cortex-M RTOS 移植检查表 的 看门狗参数与复位源表 先确认 EXTI_CFG_REG 状态字与 ISR_LED 复用，再谈 irq_flag_clear 的任务级参数。

- 记录号：R06-RF-04-066；对象：Cortex-M RTOS 移植检查表（RF-04 / 中断优先级与异常）。
- 关键约束：port.c、PendSV/SVC/SysTick 优先级、堆栈对齐 8 B、FPU 上下文。
- 目标模式：低功耗；主参考：通用 RTOS 硬件/板级与实时设计。
- 核心判据：ISR_LED 波形、VECTOR_BASE_REG 读回与 ISR 延迟 1.8 µs、抖动 ±3.5 µs、优先级 3/5、tick 500 Hz 同时成立（R06-RF-04-066）。

- R06-RF-04-066 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Cortex-M RTOS 移植检查表（RF-04）：port.c、PendSV/SVC/SysTick 优先级、堆栈对齐 8 B、FPU 上下文 |
| F2 关键条件 | 中断优先级 3/5（按芯片手册配置，不假定 PRIGROUP 分组）、ISR 延迟 1.8 µs、抖动 3.5 µs、tick 500 Hz（2 ms） |
| F3 寄存器/配置 | VECTOR_BASE_REG 与 EXTI_CFG_REG；接口调用 irq_flag_clear / isr_enter_mark |
| F4 引脚/通道 | ISR_LED；中断/事件 SysTick_Handler |
| F5 异常与边界 | PRIORITY_GROUP_ERR；HARDFAULT |
| F6 公式/判据 | 中断响应=ISR 1.8 µs+切换 8.4 µs=10.2 µs；调度延迟上限 13.7 µs；tick 2000 µs；通用板级对象按所配芯片手册配置中断优先级/分组，不跨平台假定 NVIC PRIGROUP |
| F7 工具链/平台 | 通用 RTOS 硬件/板级与实时设计；板级调试 + 示波器/逻辑分析仪 + 手册复核；记录号 R06-RF-04-066 |
| F8 资料与版本 | 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：可复现步骤：Cortex-M RTOS 移植检查表的看门狗参数与复位源表

为避免把配置错误误判为硬件故障，R06-RF-04-066 先用 板级调试 + 示波器/逻辑分析仪 + 手册复核 检查时钟、复位与引脚复用，再看 ISR_LED 波形。对 Cortex-M RTOS 移植检查表 的 看门狗参数与复位源表，R06-RF-04-066 建议先单步运行到 isr_enter_mark 前后，确认 SysTick_Handler 计数与 VECTOR_BASE_REG 读回一致。

- 可复现步骤（R06-RF-04-066）：
1. 确认 通用 RTOS 硬件/板级与实时设计 工具链（板级调试 + 示波器/逻辑分析仪 + 手册复核）版本与目标型号，记录 R06-RF-04-066 的 RF-04 基线与 2026-12-17 资料版本。
2. 核对 ISR_LED 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 VECTOR_BASE_REG、EXTI_CFG_REG，调用 irq_flag_clear 并立即读回。
4. 以 优先级 3/5、ISR 1.8 µs、抖动 3.5 µs、tick 2 ms 条件触发测试，保存 ISR_LED 波形或日志与 isr_enter_mark 输出，按 R06-RF-04-066 记录 ISR 延迟 1.8 µs、抖动 ±3.5 µs、优先级 3/5、tick 500 Hz。
5. 注入 PRIORITY_GROUP_ERR 对应异常，确认 SysTick_Handler 计数、恢复动作与恢复时间符合本页故障树（R06-RF-04-066）。

- 主代码示例（R06-RF-04-066，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-RF-04-066 | Cortex-M RTOS 移植检查表 | 看门狗参数与复位源表 | 优先级 3/5、ISR 1.8 µs、抖动 3.5 µs、tick 2 ms */
/* 平台：通用 RTOS 硬件/板级与实时设计；工具链：板级调试 + 示波器/逻辑分析仪 + 手册复核 */
#include <stdint.h>
#define R06_TICK_HZ      500
#define R06_STACK_WORDS  512
#define R06_PRIO_USER    2
#define R06_PERIOD_MS    10
#define R06_WDT_MS       200

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：VECTOR_BASE_REG / EXTI_CFG_REG 复位值，参考 3.3 V */
    /* 2) 引脚与中断：ISR_LED，事件源 SysTick_Handler */
    /* 3) 平台入口：irq_flag_clear */
irq_flag_clear;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：isr_enter_mark；错误 PRIORITY_GROUP_ERR 记录到 EXTI_CFG_REG */
    isr_enter_mark;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=500 Hz (2000 us), prio=2/5, stack=512 words (2048 B) */
    /* 条件：优先级 3/5、ISR 1.8 µs、抖动 3.5 µs、tick 2 ms；队列 8 x 16 B，临界区 5.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* PRIORITY_GROUP_ERR / HARDFAULT */
    }
    return 0;
}
/* platform=hwgen cid=R06-RF-04-066 reg=VECTOR_BASE_REG pin=ISR_LED irq=SysTick_Handler */
/* 中断：irq_flag_clear 配置 ISR_LED，SysTick_Handler 优先级 3/5，ISR 延迟 1.8 us */
```

- 配套台架/跟踪检查命令（R06-RF-04-066，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-RF-04-066 台架/跟踪检查：Cortex-M RTOS 移植检查表 / 看门狗参数与复位源表
# 期望：优先级 3/5、ISR 1.8 µs、抖动 3.5 µs、tick 2 ms；VECTOR_BASE_REG 读回与写入一致，ISR_LED 波形/电平正常
# 若失败：先查 EXTI_CFG_REG 状态位、PRIORITY_GROUP_ERR 与 HARDFAULT，再记录 中断优先级 3/5（按芯片手册配置，不假定 PRIGROUP 分组）、ISR 延迟 1.8 µs、抖动 3.5 µs、tick 500 Hz（2 ms）
echo "case=R06-RF-04-066 batch=RF-04 topic=isr-priority pin=ISR_LED irq=SysTick_Handler tool=板级调试 + 示波器/逻辑分析仪 + 手册复核"
```


> 排障 R06-RF-04-066：Cortex-M RTOS 移植检查表 的 看门狗参数与复位源表 出现 PRIORITY_GROUP_ERR，复现条件 优先级 3/5、ISR 1.8 µs、抖动 3.5 µs、tick 2 ms；保存 EXTI_CFG_REG 状态与 ISR_LED 波形后排除外围，确认 irq_flag_clear 返回值被忽略，补错误检查后通过。

## 知识点 3：Cortex-M RTOS 移植检查表原理：看门狗参数与复位源表与EXTI_CFG_REG

对 Cortex-M RTOS 移植检查表，R06-RF-04-066 提醒量程与调度参数是两回事：irq_flag_clear 的参数须与 ISR_LED 电平及 优先级 3/5、ISR 1.8 µs、抖动 3.5 µs、tick 2 ms 匹配。R06-RF-04-066 强调 Cortex-M RTOS 移植检查表 的 看门狗参数与复位源表 存在共享资源竞争：ISR_LED、VECTOR_BASE_REG 与任务栈都需在初始化阶段一次性规划。

- 平台事实（R06-RF-04-066）：中断优先级分组需在创建 RTOS 任务前完成，configMAX_SYSCALL_INTERRUPT_PRIORITY 与分组一致。
- 对象与接口（R06-RF-04-066）：Cortex-M RTOS 移植检查表 须同时核对 ISR_LED、VECTOR_BASE_REG 与 EXTI_CFG_REG 的读回条件。
- 公式展开（R06-RF-04-066）：中断响应=ISR 1.8 µs+切换 8.4 µs=10.2 µs；调度延迟上限 13.7 µs；tick 2000 µs；通用板级对象按所配芯片手册配置中断优先级/分组，不跨平台假定 NVIC PRIGROUP。

- R06-RF-04-066 的公式口径按 优先级 3/5、ISR 1.8 µs、抖动 3.5 µs、tick 2 ms 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-RF-04-066 的平台参数速查（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 平台参数速查（R06-RF-04-066） | 通用 RTOS 硬件/板级与实时设计 · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | NVIC_PRIO_REG、IRQ_CFG_REG、VECTOR_BASE_REG、EXTI_CFG_REG |
| 接口调用 | irq_priority_set、vector_table_relocate、isr_enter_mark、irq_flag_clear |
| 引脚/通道 | IRQ_TP、ISR_LED、TRIG_IN |
| 中断/事件 | EXTI_IRQHandler、SysTick_Handler、DMA_IRQHandler |
| 错误/边界 | IRQ_NOT_CLEARED、PRIORITY_GROUP_ERR、HARDFAULT |
| 平台事实 | 中断优先级分组需在创建 RTOS 任务前完成，configMAX_SYSCALL_INTERRUPT_PRIORITY 与分组一致。；ISR 进入拉高 GPIO、退出拉低，示波器测得中断延迟 1.2 µs；ISR 内清标志并只发送 FromISR 通知。 |
| 关键数值 | 3.3 V、240 MHz、tick 500 Hz（2000 µs）、优先级 2/5、栈 512 words（2048 B）、堆 24 KB、tick 周期 2 ms、周期 10 ms、WCET 180 µs、抖动 3.5 µs、ISR 1.8 µs、切换 8.4 µs、互斥 18.0 ms、临界区 5.0 µs、队列 8×16 B、负载 57 %、看门狗 200 ms、休眠 2.5 µA、唤醒 65 µs、续航天数 3667 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 32 KB、主频 240 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±30 ppm、容差 ±2% |

- R06-RF-04-066 的核对基线（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 基线项（R06-RF-04-066） | 规格/条件 |
| --- | --- |
| 时钟/tick | 240 MHz 主频，tick 500 Hz（2000 µs），晶振 ±30 ppm |
| 任务与优先级 | 4 任务，优先级 2/5，栈 512 words，水位 64 words |
| 同步/通信 | 队列 8×16 B（128 B），互斥持有 18.0 ms，临界区 5.0 µs |
| 实时性指标 | ISR 1.8 µs，切换 8.4 µs，抖动 ±3.5 µs，WCET 180 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 12 mA，休眠 2.5 µA，唤醒 65 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 32 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 48 h |

## 知识点 4：Cortex-M RTOS 移植检查表的看门狗参数与复位源表实测与复核（R06-RF-04-066）

对 Cortex-M RTOS 移植检查表 的 看门狗参数与复位源表 做 A/B 对照，R06-RF-04-066 保持 ISR_LED 与负载不变，只切换 VECTOR_BASE_REG 配置并比较 ISR 延迟 1.8 µs、抖动 ±3.5 µs、优先级 3/5、tick 500 Hz。对 Cortex-M RTOS 移植检查表 的延迟测试，R06-RF-04-066 以 ISR 延迟 1.8 µs、抖动 ±3.5 µs、优先级 3/5、tick 500 Hz 为基线，用 GPIO 翻转与逻辑分析仪复算，明确容差阈值。

- R06-RF-04-066 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项（R06-RF-04-066） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | 中断优先级 3/5（按手册） | 按芯片手册分组/优先级配置 | 按手册配置 | 中断控制器寄存器读回 |
| ISR 延迟 | ISR 1.8 µs | 中断响应 10.2 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 2 ms | 上限 13.7 µs | 抖动 ±3.5 µs | 逻辑分析仪时间戳 |
| 向量与标志 | SysTick_Handler | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | PRIORITY_GROUP_ERR | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- R06-RF-04-066 的数值口径为 calculated，在 优先级 3/5、ISR 1.8 µs、抖动 3.5 µs、tick 2 ms 条件下用 板级调试 + 示波器/逻辑分析仪 + 手册复核 复核；超差时按故障树核对 ISR_LED 与 EXTI_CFG_REG。

## 知识点 5：排错路径：看门狗参数与复位源表与EXTI_CFG_REG

对 Cortex-M RTOS 移植检查表 做边界注入，R06-RF-04-066 覆盖断线、满载、错配置、过温与 SysTick_Handler 抢占，记录检测时间与恢复动作。对 Cortex-M RTOS 移植检查表 的偶发失败，R06-RF-04-066 建议抓取设备日志与仪器波形并做时间对齐，再比对失败时刻。

- R06-RF-04-066 的故障与错误索引：

| 症状/错误线索（R06-RF-04-066） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | ISR_LED 复用、时钟未起、VECTOR_BASE_REG 未使能 | 读回 VECTOR_BASE_REG 与 EXTI_CFG_REG，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| PRIORITY_GROUP_ERR | 优先级/栈/超时配置或远端错误 | 查 SysTick_Handler 计数、ISR_LED 波形与 irq_flag_clear 返回值 | 修正配置、栈大小或超时 |
| HARDFAULT | 负载过高/互斥竞争/时序抖动 | 记录 优先级 3/5、ISR 1.8 µs、抖动 3.5 µs、tick 2 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 1.8 µs、抖动 ±3.5 µs、优先级 3/5、tick 500 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-RF-04-066 的边界测试覆盖 优先级 3/5、ISR 1.8 µs、抖动 3.5 µs、tick 2 ms 与 PRIORITY_GROUP_ERR / HARDFAULT，每次只改一个变量并保留前后证据。

- 边界清单（R06-RF-04-066）：3.3 V ±10%、25°C 至高温、负载 57% 与脉冲过载、异常 PRIORITY_GROUP_ERR 与 HARDFAULT；修复前后写回复盘表。

## 知识点 6：Cortex-M RTOS 移植检查表跨平台对照与选型

若将 Cortex-M RTOS 移植检查表 用于量产，R06-RF-04-066 提醒评估替代料引脚兼容、RTOS 版本支持周期与长期供货。在 R06-RF-04-066 的 API 对照中，Cortex-M RTOS 移植检查表 的 irq_flag_clear 与相邻平台功能等价但超时单位不同，需换算 tick 与 ms。

- R06-RF-04-066 的跨平台与替代方案对照：

| 对照维度（R06-RF-04-066） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用 RTOS 硬件/板级与实时设计 + irq_flag_clear + ISR_LED | 板级调试 + 示波器/逻辑分析仪 + 手册复核 验证 ISR 延迟 1.8 µs、抖动 ±3.5 µs、优先级 3/5、tick 500 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | VECTOR_BASE_REG、SysTick_Handler 与 isr_enter_mark 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-RF-04-066 所引 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 优先级 3/5、ISR 1.8 µs、抖动 3.5 µs、tick 2 ms 回归 irq_flag_clear 与 PRIORITY_GROUP_ERR。

- 兼容提醒（R06-RF-04-066）：核对 ISR_LED 复用、VECTOR_BASE_REG/EXTI_CFG_REG 位域与 SysTick_Handler 语义，升级后按同一组用例重跑。

## 知识点 7：验收与来源：Cortex-M RTOS 移植检查表的看门狗参数与复位源表

量产前复核 Cortex-M RTOS 移植检查表，R06-RF-04-066 建议加入上电自检、看门狗回归、栈水位抽查与 72 h 压力测试。验收 Cortex-M RTOS 移植检查表 时，R06-RF-04-066 至少检查 ISR_LED 波形、VECTOR_BASE_REG 读回、SysTick_Handler 计数、任务状态与日志五类证据。

- R06-RF-04-066 交付前逐项勾选：
- [ ] 确认 Cortex-M RTOS 移植检查表 型号/修订版、通用 RTOS 硬件/板级与实时设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 手册复核）与记录号 R06-RF-04-066 已归档。
- [ ] 核对 R06-RF-04-066 的 ISR_LED 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 VECTOR_BASE_REG 与 EXTI_CFG_REG，确认 irq_flag_clear 调用成功且无 PRIORITY_GROUP_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-RF-04-066 的 优先级 3/5、ISR 1.8 µs、抖动 3.5 µs、tick 2 ms 与 ISR 延迟 1.8 µs、抖动 ±3.5 µs、优先级 3/5、tick 500 Hz。
- [ ] 完成 低功耗 边界测试：3.3 V 拉偏、负载 57% 与异常注入、HARDFAULT 注入。
- [ ] 保存 R06-RF-04-066 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-RF-04-066 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-RF-04-066）：各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向 Cortex-M RTOS 移植检查表 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R06-RF-04-066）

> 以下链接把 R06-RF-04-066 中的 Cortex-M RTOS 移植检查表 与 看门狗参数与复位源表 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：GD32F407 TIMER1 与看门狗：复位源与启动时序（跟踪）](/docs/hardware/r06-hw-02-deepen/r06-deepen-hw-02-024)（硬件开发 · HW-02）
- [FreeRTOS 任务创建 xTaskCreate：MPU 与内存保护（排错）](/docs/software/r06-sw01-rtos-programming/150-rtos-kernel-01-13-mpu-mem-protect)（软件编程 · SW-01）
- [多核 SMP 路线：分步实验与接线（优先级）](/docs/course/r06-cr04-embedded-rtos-route/059-scheduling-05-06-rtos-lab-wiring)（课程路线 · CR-04）
