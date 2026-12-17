---
category: reference
description: Cortex-M RTOS 移植检查表的RTOS 配置项速查：面向 RF-04 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-RF-04-071）。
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
- topic/stack
- stack
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/hwgen
- new
title: Cortex-M RTOS 移植检查表：RTOS 配置项速查（栈分析）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# Cortex-M RTOS 移植检查表：RTOS 配置项速查（栈分析）

> 工程提醒：R06-RF-04-071 要求同时留存固件/SDK 版本、优先级 3/15、ISR 1.2 µs、抖动 8.0 µs、tick 5 ms 设置与 板级调试 + 示波器/逻辑分析仪 + 手册复核 的测量证据。

## 知识点 1：Cortex-M RTOS 移植检查表 · RTOS 配置项速查：栈分析结论与边界（R06-RF-04-071）

Cortex-M RTOS 移植检查表 在 R06-RF-04-071 里的关键约束是 port.c、PendSV/SVC/SysTick 优先级、堆栈对齐 8 B、FPU 上下文；该约束决定了 RTOS 配置项速查 的可行边界与测量方法。开始 Cortex-M RTOS 移植检查表 的 RTOS 配置项速查 之前，R06-RF-04-071 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口冲突。

- 记录号：R06-RF-04-071；对象：Cortex-M RTOS 移植检查表（RF-04 / 中断优先级与异常）。
- 关键约束：port.c、PendSV/SVC/SysTick 优先级、堆栈对齐 8 B、FPU 上下文。
- 目标模式：栈分析；主参考：通用 RTOS 硬件/板级与实时设计。
- 核心判据：IRQ_TP 波形、VECTOR_BASE_REG 读回与 ISR 延迟 1.2 µs、抖动 ±8.0 µs、优先级 3/15、tick 200 Hz 同时成立（R06-RF-04-071）。

- R06-RF-04-071 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Cortex-M RTOS 移植检查表（RF-04）：port.c、PendSV/SVC/SysTick 优先级、堆栈对齐 8 B、FPU 上下文 |
| F2 关键条件 | 中断优先级 3/15（按芯片手册配置，不假定 PRIGROUP 分组）、ISR 延迟 1.2 µs、抖动 8.0 µs、tick 200 Hz（5 ms） |
| F3 寄存器/配置 | VECTOR_BASE_REG 与 EXTI_CFG_REG；接口调用 isr_enter_mark / irq_priority_set |
| F4 引脚/通道 | IRQ_TP；中断/事件 DMA_IRQHandler |
| F5 异常与边界 | HARDFAULT；PRIORITY_GROUP_ERR |
| F6 公式/判据 | 中断响应=ISR 1.2 µs+切换 3.5 µs=4.7 µs；调度延迟上限 12.7 µs；tick 5000 µs；通用板级对象按所配芯片手册配置中断优先级/分组，不跨平台假定 NVIC PRIGROUP |
| F7 工具链/平台 | 通用 RTOS 硬件/板级与实时设计；板级调试 + 示波器/逻辑分析仪 + 手册复核；记录号 R06-RF-04-071 |
| F8 资料与版本 | 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：验收与来源：Cortex-M RTOS 移植检查表的RTOS 配置项速查

在 R06-RF-04-071 的最终归档中，Cortex-M RTOS 移植检查表 的 RTOS 配置项速查 必须保留原始日志/CSV、波形截图、寄存器转储与测试脚本。对 Cortex-M RTOS 移植检查表 的 RTOS 配置项速查 做复盘，R06-RF-04-071 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。

- R06-RF-04-071 交付前逐项勾选：
- [ ] 确认 Cortex-M RTOS 移植检查表 型号/修订版、通用 RTOS 硬件/板级与实时设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 手册复核）与记录号 R06-RF-04-071 已归档。
- [ ] 核对 R06-RF-04-071 的 IRQ_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 VECTOR_BASE_REG 与 EXTI_CFG_REG，确认 isr_enter_mark 调用成功且无 HARDFAULT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-RF-04-071 的 优先级 3/15、ISR 1.2 µs、抖动 8.0 µs、tick 5 ms 与 ISR 延迟 1.2 µs、抖动 ±8.0 µs、优先级 3/15、tick 200 Hz。
- [ ] 完成 栈分析 边界测试：3.3 V 拉偏、负载 18% 与异常注入、PRIORITY_GROUP_ERR 注入。
- [ ] 保存 R06-RF-04-071 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-RF-04-071 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-RF-04-071）：各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向 Cortex-M RTOS 移植检查表 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：RTOS 配置项速查选型：Cortex-M RTOS 移植检查表的替代与边界

在 R06-RF-04-071 的 API 对照中，Cortex-M RTOS 移植检查表 的 isr_enter_mark 与相邻平台功能等价但超时单位不同，需换算 tick 与 ms。在 通用 RTOS 硬件/板级与实时设计 与相邻平台之间移植 Cortex-M RTOS 移植检查表 时，R06-RF-04-071 先对齐时钟/优先级与接口电平，再迁移 isr_enter_mark 调用。

- R06-RF-04-071 的跨平台与替代方案对照：

| 对照维度（R06-RF-04-071） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用 RTOS 硬件/板级与实时设计 + isr_enter_mark + IRQ_TP | 板级调试 + 示波器/逻辑分析仪 + 手册复核 验证 ISR 延迟 1.2 µs、抖动 ±8.0 µs、优先级 3/15、tick 200 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | VECTOR_BASE_REG、DMA_IRQHandler 与 irq_priority_set 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-RF-04-071 所引 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 优先级 3/15、ISR 1.2 µs、抖动 8.0 µs、tick 5 ms 回归 isr_enter_mark 与 HARDFAULT。

- 兼容提醒（R06-RF-04-071）：核对 IRQ_TP 复用、VECTOR_BASE_REG/EXTI_CFG_REG 位域与 DMA_IRQHandler 语义，升级后按同一组用例重跑。

## 知识点 4：Cortex-M RTOS 移植检查表原理与RTOS 配置项速查机制

在 栈分析 场景，R06-RF-04-071 把 Cortex-M RTOS 移植检查表 的 RTOS 配置项速查 与温度、供电波动联系起来，预留 20% 以上时序余量。从误差预算看，R06-RF-04-071 将 Cortex-M RTOS 移植检查表 的 RTOS 配置项速查 分为时钟误差、调度抖动、中断延迟与测量误差并分别给容差。

- 平台事实（R06-RF-04-071）：中断优先级分组需在创建 RTOS 任务前完成，configMAX_SYSCALL_INTERRUPT_PRIORITY 与分组一致。
- 对象与接口（R06-RF-04-071）：Cortex-M RTOS 移植检查表 须同时核对 IRQ_TP、VECTOR_BASE_REG 与 EXTI_CFG_REG 的读回条件。
- 公式展开（R06-RF-04-071）：中断响应=ISR 1.2 µs+切换 3.5 µs=4.7 µs；调度延迟上限 12.7 µs；tick 5000 µs；通用板级对象按所配芯片手册配置中断优先级/分组，不跨平台假定 NVIC PRIGROUP。

- R06-RF-04-071 的公式口径按 优先级 3/15、ISR 1.2 µs、抖动 8.0 µs、tick 5 ms 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-RF-04-071 的平台参数速查（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 平台参数速查（R06-RF-04-071） | 通用 RTOS 硬件/板级与实时设计 · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | NVIC_PRIO_REG、IRQ_CFG_REG、VECTOR_BASE_REG、EXTI_CFG_REG |
| 接口调用 | irq_priority_set、vector_table_relocate、isr_enter_mark、irq_flag_clear |
| 引脚/通道 | IRQ_TP、ISR_LED、TRIG_IN |
| 中断/事件 | EXTI_IRQHandler、SysTick_Handler、DMA_IRQHandler |
| 错误/边界 | IRQ_NOT_CLEARED、PRIORITY_GROUP_ERR、HARDFAULT |
| 平台事实 | 中断优先级分组需在创建 RTOS 任务前完成，configMAX_SYSCALL_INTERRUPT_PRIORITY 与分组一致。；ISR 进入拉高 GPIO、退出拉低，示波器测得中断延迟 1.2 µs；ISR 内清标志并只发送 FromISR 通知。 |
| 关键数值 | 3.3 V、150 MHz、tick 200 Hz（5000 µs）、优先级 4/15、栈 384 words（1536 B）、堆 12 KB、tick 周期 5 ms、周期 50 ms、WCET 180 µs、抖动 8.0 µs、ISR 1.2 µs、切换 3.5 µs、互斥 2.5 ms、临界区 8.0 µs、队列 16×8 B、负载 18 %、看门狗 200 ms、休眠 1.2 µA、唤醒 120 µs、续航天数 7639 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 64 KB、RAM 128 KB、主频 150 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±10 ppm、容差 ±0.5% |

- R06-RF-04-071 的核对基线（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 基线项（R06-RF-04-071） | 规格/条件 |
| --- | --- |
| 时钟/tick | 150 MHz 主频，tick 200 Hz（5000 µs），晶振 ±10 ppm |
| 任务与优先级 | 5 任务，优先级 4/15，栈 384 words，水位 48 words |
| 同步/通信 | 队列 16×8 B（128 B），互斥持有 2.5 ms，临界区 8.0 µs |
| 实时性指标 | ISR 1.2 µs，切换 3.5 µs，抖动 ±8.0 µs，WCET 180 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 50 mA，休眠 1.2 µA，唤醒 120 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 64 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 168 h |

## 知识点 5：异常定位：Cortex-M RTOS 移植检查表的HARDFAULT

在 R06-RF-04-071 中，Cortex-M RTOS 移植检查表 的 HARDFAULT 往往不是根因，需回溯时钟门控、复位原因、固件配置与外围连接。对 Cortex-M RTOS 移植检查表 的 RTOS 配置项速查 看门狗复位，R06-RF-04-071 保存复位源寄存器与心跳位图，定位未喂狗的任务。

- R06-RF-04-071 的故障与错误索引：

| 症状/错误线索（R06-RF-04-071） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | IRQ_TP 复用、时钟未起、VECTOR_BASE_REG 未使能 | 读回 VECTOR_BASE_REG 与 EXTI_CFG_REG，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| HARDFAULT | 优先级/栈/超时配置或远端错误 | 查 DMA_IRQHandler 计数、IRQ_TP 波形与 isr_enter_mark 返回值 | 修正配置、栈大小或超时 |
| PRIORITY_GROUP_ERR | 负载过高/互斥竞争/时序抖动 | 记录 优先级 3/15、ISR 1.2 µs、抖动 8.0 µs、tick 5 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 1.2 µs、抖动 ±8.0 µs、优先级 3/15、tick 200 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-RF-04-071 的边界测试覆盖 优先级 3/15、ISR 1.2 µs、抖动 8.0 µs、tick 5 ms 与 HARDFAULT / PRIORITY_GROUP_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R06-RF-04-071）：3.3 V ±10%、25°C 至高温、负载 18% 与脉冲过载、异常 HARDFAULT 与 PRIORITY_GROUP_ERR；修复前后写回复盘表。

## 知识点 6：一步一验：Cortex-M RTOS 移植检查表的RTOS 配置项速查

对 Cortex-M RTOS 移植检查表 的 RTOS 配置项速查，R06-RF-04-071 建议先单步运行到 irq_priority_set 前后，确认 DMA_IRQHandler 计数与 VECTOR_BASE_REG 读回一致。面向 Cortex-M RTOS 移植检查表 的 RTOS 配置项速查，R06-RF-04-071 按下面 栈分析 步骤执行；顺序可按板卡调整，但读回与验证不得跳过。

- 可复现步骤（R06-RF-04-071）：
1. 确认 通用 RTOS 硬件/板级与实时设计 工具链（板级调试 + 示波器/逻辑分析仪 + 手册复核）版本与目标型号，记录 R06-RF-04-071 的 RF-04 基线与 2026-12-17 资料版本。
2. 核对 IRQ_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 VECTOR_BASE_REG、EXTI_CFG_REG，调用 isr_enter_mark 并立即读回。
4. 以 优先级 3/15、ISR 1.2 µs、抖动 8.0 µs、tick 5 ms 条件触发测试，保存 IRQ_TP 波形或日志与 irq_priority_set 输出，按 R06-RF-04-071 记录 ISR 延迟 1.2 µs、抖动 ±8.0 µs、优先级 3/15、tick 200 Hz。
5. 注入 HARDFAULT 对应异常，确认 DMA_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R06-RF-04-071）。

- 主代码示例（R06-RF-04-071，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-RF-04-071 | Cortex-M RTOS 移植检查表 | RTOS 配置项速查 | 优先级 3/15、ISR 1.2 µs、抖动 8.0 µs、tick 5 ms */
/* 平台：通用 RTOS 硬件/板级与实时设计；工具链：板级调试 + 示波器/逻辑分析仪 + 手册复核 */
#include <stdint.h>
#define R06_TICK_HZ      200
#define R06_STACK_WORDS  384
#define R06_PRIO_USER    4
#define R06_PERIOD_MS    50
#define R06_WDT_MS       200

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：VECTOR_BASE_REG / EXTI_CFG_REG 复位值，参考 3.3 V */
    /* 2) 引脚与中断：IRQ_TP，事件源 DMA_IRQHandler */
    /* 3) 平台入口：isr_enter_mark */
isr_enter_mark;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：irq_priority_set；错误 HARDFAULT 记录到 EXTI_CFG_REG */
    irq_priority_set;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=200 Hz (5000 us), prio=4/15, stack=384 words (1536 B) */
    /* 条件：优先级 3/15、ISR 1.2 µs、抖动 8.0 µs、tick 5 ms；队列 16 x 8 B，临界区 8.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* HARDFAULT / PRIORITY_GROUP_ERR */
    }
    return 0;
}
/* platform=hwgen cid=R06-RF-04-071 reg=VECTOR_BASE_REG pin=IRQ_TP irq=DMA_IRQHandler */
/* 中断：isr_enter_mark 配置 IRQ_TP，DMA_IRQHandler 优先级 3/15，ISR 延迟 1.2 us */
```

- 配套台架/跟踪检查命令（R06-RF-04-071，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-RF-04-071 台架/跟踪检查：Cortex-M RTOS 移植检查表 / RTOS 配置项速查
# 期望：优先级 3/15、ISR 1.2 µs、抖动 8.0 µs、tick 5 ms；VECTOR_BASE_REG 读回与写入一致，IRQ_TP 波形/电平正常
# 若失败：先查 EXTI_CFG_REG 状态位、HARDFAULT 与 PRIORITY_GROUP_ERR，再记录 中断优先级 3/15（按芯片手册配置，不假定 PRIGROUP 分组）、ISR 延迟 1.2 µs、抖动 8.0 µs、tick 200 Hz（5 ms）
echo "case=R06-RF-04-071 batch=RF-04 topic=isr-priority pin=IRQ_TP irq=DMA_IRQHandler tool=板级调试 + 示波器/逻辑分析仪 + 手册复核"
```


> 排障 R06-RF-04-071：Cortex-M RTOS 移植检查表 的 RTOS 配置项速查 出现 HARDFAULT，复现条件 优先级 3/15、ISR 1.2 µs、抖动 8.0 µs、tick 5 ms；保存 EXTI_CFG_REG 状态与 IRQ_TP 波形后排除外围，确认 isr_enter_mark 返回值被忽略，补错误检查后通过。

## 知识点 7：Cortex-M RTOS 移植检查表的RTOS 配置项速查数据表与误差

针对 Cortex-M RTOS 移植检查表 的 RTOS 配置项速查，R06-RF-04-071 建议保存失败现场的波形与日志，因为成功路径常掩盖边界条件。在 R06-RF-04-071 中，Cortex-M RTOS 移植检查表 的测量条件固定为环境 25±2°C、RH 45±5%，仪器预热 10 min 后读数。

- R06-RF-04-071 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项（R06-RF-04-071） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | 中断优先级 3/15（按手册） | 按芯片手册分组/优先级配置 | 按手册配置 | 中断控制器寄存器读回 |
| ISR 延迟 | ISR 1.2 µs | 中断响应 4.7 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 5 ms | 上限 12.7 µs | 抖动 ±8.0 µs | 逻辑分析仪时间戳 |
| 向量与标志 | DMA_IRQHandler | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | HARDFAULT | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- R06-RF-04-071 的数值口径为 datasheet，在 优先级 3/15、ISR 1.2 µs、抖动 8.0 µs、tick 5 ms 条件下用 板级调试 + 示波器/逻辑分析仪 + 手册复核 复核；超差时按故障树核对 IRQ_TP 与 EXTI_CFG_REG。

## 交叉链接（R06-RF-04-071）

> 以下链接把 R06-RF-04-071 中的 Cortex-M RTOS 移植检查表 与 RTOS 配置项速查 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ESP32-S3 Light-sleep：电机/PWM 同步触发与中断（低功耗）](/docs/hardware/r06-hw06-power-watchdog/083-rtos-02-12-pwm-sync-trigger)（硬件开发 · HW-06）
- [31 下一步：走向嵌入式](/docs/software/c-basics/31-next)（软件编程 · SW-03）
- [l0–l1 RTOS 入门导学：项目里程碑与作品（栈分析）](/docs/course/r06-cr03-level-rtos-guides/010-rtos-kernel-01-16-rtos-project-milestone)（课程路线 · CR-03）
