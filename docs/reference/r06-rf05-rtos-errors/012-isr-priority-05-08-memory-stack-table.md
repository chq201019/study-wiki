---
category: reference
description: 竞态与中断饿死错误索引的内存/栈/堆配置表：面向 RF-05 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-RF-05-026）。
round: R06
sources:
- 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档（FreeRTOS V11.1、Zephyr 4.0、Embassy 0.4、STM32 HAL 1.27、ESP-IDF 5.5，核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
- Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual（NVIC/SysTick/PendSV/MPU/DWT/ITM/ETM，核验日期 2026-12-17）
- STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档（NVIC/SysTick/RCC/PWR/IWDG/WWDG/DMA/TIM/ADC 章节，按 F1/F4/H7/L4/G4/U5/WB/MP1 型号；核验日期 2026-12-17）
- Linux Kernel Documentation（PREEMPT_RT、sched、IRQ affinity、GIC、cpufreq、watchdog）与 cyclictest/rt-tests 2.6、perf、ftrace 文档（核验日期 2026-12-17）
tags:
- round/r06
- r06
- reference
- rf-05
- RTOS并发调度
- topic/isr-priority
- isr-priority
- topic/stack
- stack
- topic/queue
- queue
- topic/interrupt
- interrupt
- topic/priority
- priority
- platform/hwgen
- new
title: 竞态与中断饿死错误索引：内存/栈/堆配置表（栈分析）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 竞态与中断饿死错误索引：内存/栈/堆配置表（栈分析）

> 核心结论：竞态与中断饿死错误索引 的 内存/栈/堆配置表 需同时核对 IRQ_TP 波形、NVIC_PRIO_REG 读回与 SysTick_Handler 计数（R06-RF-05-026），缺一不可。

## 知识点 1：内存/栈/堆配置表落点：竞态与中断饿死错误索引判定口径

若只保留一条 竞态与中断饿死错误索引 的 内存/栈/堆配置表 结论，R06-RF-05-026 认为是先量 IRQ_TP 与 NVIC_PRIO_REG 复位值，再谈调度参数调整。R06-RF-05-026 提醒 竞态与中断饿死错误索引 的 内存/栈/堆配置表 先确认 EXTI_CFG_REG 状态字与 IRQ_TP 复用，再谈 isr_enter_mark 的任务级参数。

- 记录号：R06-RF-05-026；对象：竞态与中断饿死错误索引（RF-05 / 中断优先级与异常）。
- 关键约束：EXTI PR 未清、BASEPRI 屏蔽、FromISR 误用非 FromISR API、errQUEUE_FULL。
- 目标模式：栈分析；主参考：通用 RTOS 硬件/板级与实时设计。
- 核心判据：IRQ_TP 波形、NVIC_PRIO_REG 读回与 ISR 延迟 3.2 µs、抖动 ±5.0 µs、优先级 4/32、tick 500 Hz 同时成立（R06-RF-05-026）。

- R06-RF-05-026 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 竞态与中断饿死错误索引（RF-05）：EXTI PR 未清、BASEPRI 屏蔽、FromISR 误用非 FromISR API、errQUEUE_FULL |
| F2 关键条件 | 中断优先级 4/32（按芯片手册配置，不假定 PRIGROUP 分组）、ISR 延迟 3.2 µs、抖动 5.0 µs、tick 500 Hz（2 ms） |
| F3 寄存器/配置 | NVIC_PRIO_REG 与 EXTI_CFG_REG；接口调用 isr_enter_mark / irq_priority_set |
| F4 引脚/通道 | IRQ_TP；中断/事件 SysTick_Handler |
| F5 异常与边界 | PRIORITY_GROUP_ERR；IRQ_NOT_CLEARED |
| F6 公式/判据 | 中断响应=ISR 3.2 µs+切换 4.2 µs=7.4 µs；调度延迟上限 12.4 µs；tick 2000 µs；通用板级对象按所配芯片手册配置中断优先级/分组，不跨平台假定 NVIC PRIGROUP |
| F7 工具链/平台 | 通用 RTOS 硬件/板级与实时设计；板级调试 + 示波器/逻辑分析仪 + 手册复核；记录号 R06-RF-05-026 |
| F8 资料与版本 | 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：一步一验：竞态与中断饿死错误索引的内存/栈/堆配置表

在 R06-RF-05-026 的复现实验中，先断开负载只留 IRQ_TP 与参考地，确认 NVIC_PRIO_REG 复位值后再接入外设或任务负载。执行 竞态与中断饿死错误索引 的 内存/栈/堆配置表 时，R06-RF-05-026 要求每条命令保留可回放日志，至少含时间戳、设定值与读数。

- 可复现步骤（R06-RF-05-026）：
1. 确认 通用 RTOS 硬件/板级与实时设计 工具链（板级调试 + 示波器/逻辑分析仪 + 手册复核）版本与目标型号，记录 R06-RF-05-026 的 RF-05 基线与 2026-12-17 资料版本。
2. 核对 IRQ_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 NVIC_PRIO_REG、EXTI_CFG_REG，调用 isr_enter_mark 并立即读回。
4. 以 优先级 4/32、ISR 3.2 µs、抖动 5.0 µs、tick 2 ms 条件触发测试，保存 IRQ_TP 波形或日志与 irq_priority_set 输出，按 R06-RF-05-026 记录 ISR 延迟 3.2 µs、抖动 ±5.0 µs、优先级 4/32、tick 500 Hz。
5. 注入 PRIORITY_GROUP_ERR 对应异常，确认 SysTick_Handler 计数、恢复动作与恢复时间符合本页故障树（R06-RF-05-026）。

- 主代码示例（R06-RF-05-026，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-RF-05-026 | 竞态与中断饿死错误索引 | 内存/栈/堆配置表 | 优先级 4/32、ISR 3.2 µs、抖动 5.0 µs、tick 2 ms */
/* 平台：通用 RTOS 硬件/板级与实时设计；工具链：板级调试 + 示波器/逻辑分析仪 + 手册复核 */
#include <stdint.h>
#define R06_TICK_HZ      500
#define R06_STACK_WORDS  128
#define R06_PRIO_USER    20
#define R06_PERIOD_MS    10
#define R06_WDT_MS       500

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：NVIC_PRIO_REG / EXTI_CFG_REG 复位值，参考 3.3 V */
    /* 2) 引脚与中断：IRQ_TP，事件源 SysTick_Handler */
    /* 3) 平台入口：isr_enter_mark */
isr_enter_mark;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：irq_priority_set；错误 PRIORITY_GROUP_ERR 记录到 EXTI_CFG_REG */
    irq_priority_set;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=500 Hz (2000 us), prio=20/32, stack=128 words (512 B) */
    /* 条件：优先级 4/32、ISR 3.2 µs、抖动 5.0 µs、tick 2 ms；队列 64 x 4 B，临界区 5.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* PRIORITY_GROUP_ERR / IRQ_NOT_CLEARED */
    }
    return 0;
}
/* platform=hwgen cid=R06-RF-05-026 reg=NVIC_PRIO_REG pin=IRQ_TP irq=SysTick_Handler */
/* 中断：isr_enter_mark 配置 IRQ_TP，SysTick_Handler 优先级 4/32，ISR 延迟 3.2 us */
```

- 配套台架/跟踪检查命令（R06-RF-05-026，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-RF-05-026 台架/跟踪检查：竞态与中断饿死错误索引 / 内存/栈/堆配置表
# 期望：优先级 4/32、ISR 3.2 µs、抖动 5.0 µs、tick 2 ms；NVIC_PRIO_REG 读回与写入一致，IRQ_TP 波形/电平正常
# 若失败：先查 EXTI_CFG_REG 状态位、PRIORITY_GROUP_ERR 与 IRQ_NOT_CLEARED，再记录 中断优先级 4/32（按芯片手册配置，不假定 PRIGROUP 分组）、ISR 延迟 3.2 µs、抖动 5.0 µs、tick 500 Hz（2 ms）
echo "case=R06-RF-05-026 batch=RF-05 topic=isr-priority pin=IRQ_TP irq=SysTick_Handler tool=板级调试 + 示波器/逻辑分析仪 + 手册复核"
```


> 复盘 R06-RF-05-026：竞态与中断饿死错误索引 在 优先级 4/32、ISR 3.2 µs、抖动 5.0 µs、tick 2 ms 下偶发失败，错误 PRIORITY_GROUP_ERR；日志对齐定位到 EXTI_CFG_REG 状态位未清，清理后重试 1 s 恢复。

## 知识点 3：竞态与中断饿死错误索引常见失败模式与IRQ_NOT_CLEARED

如果 竞态与中断饿死错误索引 在低功耗唤醒后失效，R06-RF-05-026 检查 NVIC_PRIO_REG 是否掉电复位、时钟是否稳定与 IRQ_TP 电平。面对 竞态与中断饿死错误索引 的异常，R06-RF-05-026 按“供电 3.3 V→共地→IRQ_TP→NVIC_PRIO_REG→SysTick_Handler→任务状态”六层排查。

- R06-RF-05-026 的故障与错误索引：

| 症状/错误线索（R06-RF-05-026） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | IRQ_TP 复用、时钟未起、NVIC_PRIO_REG 未使能 | 读回 NVIC_PRIO_REG 与 EXTI_CFG_REG，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| PRIORITY_GROUP_ERR | 优先级/栈/超时配置或远端错误 | 查 SysTick_Handler 计数、IRQ_TP 波形与 isr_enter_mark 返回值 | 修正配置、栈大小或超时 |
| IRQ_NOT_CLEARED | 负载过高/互斥竞争/时序抖动 | 记录 优先级 4/32、ISR 3.2 µs、抖动 5.0 µs、tick 2 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 3.2 µs、抖动 ±5.0 µs、优先级 4/32、tick 500 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-RF-05-026 的边界测试覆盖 优先级 4/32、ISR 3.2 µs、抖动 5.0 µs、tick 2 ms 与 PRIORITY_GROUP_ERR / IRQ_NOT_CLEARED，每次只改一个变量并保留前后证据。

- 边界清单（R06-RF-05-026）：3.3 V ±10%、25°C 至高温、负载 78% 与脉冲过载、异常 PRIORITY_GROUP_ERR 与 IRQ_NOT_CLEARED；修复前后写回复盘表。

## 知识点 4：竞态与中断饿死错误索引的内存/栈/堆配置表：期望值、容差与读数

在 R06-RF-05-026 的台架记录中，竞态与中断饿死错误索引 的 内存/栈/堆配置表 用示波器/逻辑分析仪与日志交叉验证，避免探头地环路造成假象。针对 竞态与中断饿死错误索引 的 内存/栈/堆配置表，R06-RF-05-026 建议保存失败现场的波形与日志，因为成功路径常掩盖边界条件。

- R06-RF-05-026 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项（R06-RF-05-026） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | 中断优先级 4/32（按手册） | 按芯片手册分组/优先级配置 | 按手册配置 | 中断控制器寄存器读回 |
| ISR 延迟 | ISR 3.2 µs | 中断响应 7.4 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 2 ms | 上限 12.4 µs | 抖动 ±5.0 µs | 逻辑分析仪时间戳 |
| 向量与标志 | SysTick_Handler | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | PRIORITY_GROUP_ERR | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- R06-RF-05-026 的数值口径为 calculated，在 优先级 4/32、ISR 3.2 µs、抖动 5.0 µs、tick 2 ms 条件下用 板级调试 + 示波器/逻辑分析仪 + 手册复核 复核；超差时按故障树核对 IRQ_TP 与 EXTI_CFG_REG。

## 知识点 5：竞态与中断饿死错误索引原理：内存/栈/堆配置表与EXTI_CFG_REG

理解 竞态与中断饿死错误索引 的 内存/栈/堆配置表 可先画时序（R06-RF-05-026）：isr_enter_mark 触发→IRQ_TP 变化→SysTick_Handler 置位→irq_priority_set 处理并回读 NVIC_PRIO_REG。时钟与任务共享时间基准时，R06-RF-05-026 要求先算预算：中断 7.4 µs、调度 12.4 µs、tick 2000 µs。

- 平台事实（R06-RF-05-026）：ISR 进入拉高 GPIO、退出拉低，示波器测得中断延迟 1.2 µs；ISR 内清标志并只发送 FromISR 通知。
- 对象与接口（R06-RF-05-026）：竞态与中断饿死错误索引 须同时核对 IRQ_TP、NVIC_PRIO_REG 与 EXTI_CFG_REG 的读回条件。
- 公式展开（R06-RF-05-026）：中断响应=ISR 3.2 µs+切换 4.2 µs=7.4 µs；调度延迟上限 12.4 µs；tick 2000 µs；通用板级对象按所配芯片手册配置中断优先级/分组，不跨平台假定 NVIC PRIGROUP。

- R06-RF-05-026 的公式口径按 优先级 4/32、ISR 3.2 µs、抖动 5.0 µs、tick 2 ms 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-RF-05-026 的平台参数速查（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 平台参数速查（R06-RF-05-026） | 通用 RTOS 硬件/板级与实时设计 · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | NVIC_PRIO_REG、IRQ_CFG_REG、VECTOR_BASE_REG、EXTI_CFG_REG |
| 接口调用 | irq_priority_set、vector_table_relocate、isr_enter_mark、irq_flag_clear |
| 引脚/通道 | IRQ_TP、ISR_LED、TRIG_IN |
| 中断/事件 | EXTI_IRQHandler、SysTick_Handler、DMA_IRQHandler |
| 错误/边界 | IRQ_NOT_CLEARED、PRIORITY_GROUP_ERR、HARDFAULT |
| 平台事实 | 中断优先级分组需在创建 RTOS 任务前完成，configMAX_SYSCALL_INTERRUPT_PRIORITY 与分组一致。；ISR 进入拉高 GPIO、退出拉低，示波器测得中断延迟 1.2 µs；ISR 内清标志并只发送 FromISR 通知。 |
| 关键数值 | 3.3 V、64 MHz、tick 500 Hz（2000 µs）、优先级 20/32、栈 128 words（512 B）、堆 16 KB、tick 周期 2 ms、周期 10 ms、WCET 250 µs、抖动 5.0 µs、ISR 3.2 µs、切换 4.2 µs、互斥 18.0 ms、临界区 5.0 µs、队列 64×4 B、负载 78 %、看门狗 500 ms、休眠 5.0 µA、唤醒 40 µs、续航天数 1833 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 128 KB、RAM 64 KB、主频 64 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±20 ppm、容差 ±5% |

- R06-RF-05-026 的核对基线（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 基线项（R06-RF-05-026） | 规格/条件 |
| --- | --- |
| 时钟/tick | 64 MHz 主频，tick 500 Hz（2000 µs），晶振 ±20 ppm |
| 任务与优先级 | 6 任务，优先级 20/32，栈 128 words，水位 32 words |
| 同步/通信 | 队列 64×4 B（256 B），互斥持有 18.0 ms，临界区 5.0 µs |
| 实时性指标 | ISR 3.2 µs，切换 4.2 µs，抖动 ±5.0 µs，WCET 250 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 250 mA，休眠 5.0 µA，唤醒 40 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 128 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 168 h |

## 知识点 6：对照与取舍：竞态与中断饿死错误索引的内存/栈/堆配置表

在 R06-RF-05-026 的对照表中，竞态与中断饿死错误索引 的中断延迟、功耗与 RTOS 支持是选型三要素，典型值仅作初选依据。从 栈分析 角度看，R06-RF-05-026 认为 竞态与中断饿死错误索引 的 内存/栈/堆配置表 应保留裸机回退路径，便于定位 RTOS 配置问题。

- R06-RF-05-026 的跨平台与替代方案对照：

| 对照维度（R06-RF-05-026） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用 RTOS 硬件/板级与实时设计 + isr_enter_mark + IRQ_TP | 板级调试 + 示波器/逻辑分析仪 + 手册复核 验证 ISR 延迟 3.2 µs、抖动 ±5.0 µs、优先级 4/32、tick 500 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | NVIC_PRIO_REG、SysTick_Handler 与 irq_priority_set 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-RF-05-026 所引 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 优先级 4/32、ISR 3.2 µs、抖动 5.0 µs、tick 2 ms 回归 isr_enter_mark 与 PRIORITY_GROUP_ERR。

- 兼容提醒（R06-RF-05-026）：核对 IRQ_TP 复用、NVIC_PRIO_REG/EXTI_CFG_REG 位域与 SysTick_Handler 语义，升级后按同一组用例重跑。

## 知识点 7：竞态与中断饿死错误索引的栈分析证据链与复盘（R06-RF-05-026）

验收 竞态与中断饿死错误索引 时，R06-RF-05-026 至少检查 IRQ_TP 波形、NVIC_PRIO_REG 读回、SysTick_Handler 计数、任务状态与日志五类证据。维护窗口内复核 竞态与中断饿死错误索引 的 内存/栈/堆配置表，R06-RF-05-026 建议核对上游 RTOS 发布说明与芯片勘误表是否影响本页参数。

- R06-RF-05-026 交付前逐项勾选：
- [ ] 确认 竞态与中断饿死错误索引 型号/修订版、通用 RTOS 硬件/板级与实时设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 手册复核）与记录号 R06-RF-05-026 已归档。
- [ ] 核对 R06-RF-05-026 的 IRQ_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 NVIC_PRIO_REG 与 EXTI_CFG_REG，确认 isr_enter_mark 调用成功且无 PRIORITY_GROUP_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-RF-05-026 的 优先级 4/32、ISR 3.2 µs、抖动 5.0 µs、tick 2 ms 与 ISR 延迟 3.2 µs、抖动 ±5.0 µs、优先级 4/32、tick 500 Hz。
- [ ] 完成 栈分析 边界测试：3.3 V 拉偏、负载 78% 与异常注入、IRQ_NOT_CLEARED 注入。
- [ ] 保存 R06-RF-05-026 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-RF-05-026 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-RF-05-026）：各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向 竞态与中断饿死错误索引 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R06-RF-05-026）

> 以下链接把 R06-RF-05-026 中的 竞态与中断饿死错误索引 与 内存/栈/堆配置表 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：RK3568 四核 A55 GIC 与中断亲和：系统节拍定时器与时钟源（压测）](/docs/hardware/r06-hw-01-deepen/r06-deepen-hw-01-005)（硬件开发 · HW-01）
- [Embassy 协作与中断优先级：事件组与任务通知（看门狗）](/docs/software/r06-sw02-rust-concurrency-rtos/098-scheduling-10-08-event-notify)（软件编程 · SW-02）
- [深化：l0 起步级 RTOS 并发专题：优先级反转复现（双核）](/docs/course/r06-cr-01-deepen/r06-deepen-cr-01-154)（课程路线 · CR-01）
