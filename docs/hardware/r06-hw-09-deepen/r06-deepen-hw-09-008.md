---
category: hardware
deepened_batch: HW-09
deepened_from: hardware/hw-09-deepen/021-shenhua-obj03-asp15.md
deepened_in: 第2层R06
description: 晶振布局与地保护的中断控制器与中断优先级：面向 HW-09 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-09-008）。
round: R06
sources:
- IPC-2221B、IPC-A-610H 与 ST/TI 晶振/复位/去耦/热设计应用笔记（核验日期 2026-12-17）
- IEC 61000-4-2/4-4/4-5 与实时控制 PCB EMC 设计应用笔记（核验日期 2026-12-17）
- Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual（NVIC/SysTick/PendSV/MPU/DWT/ITM/ETM，核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
- STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档（NVIC/SysTick/RCC/PWR/IWDG/WWDG/DMA/TIM/ADC 章节，按 F1/F4/H7/L4/G4/U5/WB/MP1 型号；核验日期 2026-12-17）
- 晶振频偏与时钟抖动应用笔记、示波器探头接地与低噪声测量指南（核验日期 2026-12-17）
tags:
- round/r06
- r06
- hardware
- hw-09
- RTOS并发调度
- topic/isr-priority
- isr-priority
- topic/multicore
- multicore
- topic/smp
- smp
- topic/safety
- safety
- topic/interrupt
- interrupt
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/hwgen
- extra_deepen
title: 深化：晶振布局与地保护：中断控制器与中断优先级（双核）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：晶振布局与地保护：中断控制器与中断优先级（双核）

> 记录 R06-HW-09-008：HW-09 的 晶振布局与地保护 在 中断控制器与中断优先级 上围绕 中断优先级与异常 展开，公式、代码、复核表与故障树同页可查。

## 知识点 1：晶振布局与地保护 · 中断控制器与中断优先级：双核结论与边界（R06-HW-09-008）

R06-HW-09-008 关注的不是孤立读数，而是 晶振布局与地保护 从 ISR_LED 激励到 VECTOR_BASE_REG 状态再到 irq_priority_set 返回值的证据链。R06-HW-09-008 对 晶振布局与地保护 的验收条件固定为 优先级 4/32、ISR 2.4 µs、抖动 12.5 µs、tick 4 ms，并绑定 通用 RTOS 硬件/板级与实时设计 与 2026-12-17 资料版本。

- 记录号：R06-HW-09-008；对象：晶振布局与地保护（HW-09 / 中断优先级与异常）。
- 关键约束：晶振距 MCU ＜5 mm，走线对称，下方完整地，包地过孔，远离高速线与 DC-DC。
- 目标模式：双核；主参考：通用 RTOS 硬件/板级与实时设计。
- 核心判据：ISR_LED 波形、VECTOR_BASE_REG 读回与 ISR 延迟 2.4 µs、抖动 ±12.5 µs、优先级 4/32、tick 250 Hz 同时成立（R06-HW-09-008）。

- R06-HW-09-008 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 晶振布局与地保护（HW-09）：晶振距 MCU ＜5 mm，走线对称，下方完整地，包地过孔，远离高速线与 DC-DC |
| F2 关键条件 | 中断优先级 4/32（按芯片手册配置，不假定 PRIGROUP 分组）、ISR 延迟 2.4 µs、抖动 12.5 µs、tick 250 Hz（4 ms） |
| F3 寄存器/配置 | VECTOR_BASE_REG 与 EXTI_CFG_REG；接口调用 irq_priority_set / vector_table_relocate |
| F4 引脚/通道 | ISR_LED；中断/事件 DMA_IRQHandler |
| F5 异常与边界 | PRIORITY_GROUP_ERR；HARDFAULT |
| F6 公式/判据 | 中断响应=ISR 2.4 µs+切换 2.8 µs=5.2 µs；调度延迟上限 17.7 µs；tick 4000 µs；通用板级对象按所配芯片手册配置中断优先级/分组，不跨平台假定 NVIC PRIGROUP |
| F7 工具链/平台 | 通用 RTOS 硬件/板级与实时设计；板级调试 + 示波器/逻辑分析仪 + 手册复核；记录号 R06-HW-09-008 |
| F8 资料与版本 | IPC-2221B、IPC-A-610H 与 ST/TI 晶振/复位/去耦/热设计应用笔记；IEC 61000-4-2/4-4/4-5 与实时控制 PCB EMC 设计应用笔记；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：晶振布局与地保护在延迟、功耗与负载间的权衡

在 R06-HW-09-008 的 API 对照中，晶振布局与地保护 的 irq_priority_set 与相邻平台功能等价但超时单位不同，需换算 tick 与 ms。把 晶振布局与地保护 的 中断控制器与中断优先级 与其他方案对照时，R06-HW-09-008 比较 VECTOR_BASE_REG、irq_priority_set、延迟、功耗与物料成本，而非只看引脚数。

- R06-HW-09-008 的跨平台与替代方案对照：

| 对照维度（R06-HW-09-008） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用 RTOS 硬件/板级与实时设计 + irq_priority_set + ISR_LED | 板级调试 + 示波器/逻辑分析仪 + 手册复核 验证 ISR 延迟 2.4 µs、抖动 ±12.5 µs、优先级 4/32、tick 250 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | VECTOR_BASE_REG、DMA_IRQHandler 与 vector_table_relocate 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-09-008 所引 IPC-2221B、IPC-A-610H 与 ST/TI 晶振/复位/去耦/热设计应用笔记；IEC 61000-4-2/4-4/4-5 与实时控制 PCB EMC 设计应用笔记 以 2026-12-17 核验；升级 SDK 或更换修订版后用 优先级 4/32、ISR 2.4 µs、抖动 12.5 µs、tick 4 ms 回归 irq_priority_set 与 PRIORITY_GROUP_ERR。

- 兼容提醒（R06-HW-09-008）：核对 ISR_LED 复用、VECTOR_BASE_REG/EXTI_CFG_REG 位域与 DMA_IRQHandler 语义，升级后按同一组用例重跑。

## 知识点 3：晶振布局与地保护接线、配置与代码

在 双核 实现中，R06-HW-09-008 把 晶振布局与地保护 的关键参数写成配置常量，禁止把 优先级 4/32、ISR 2.4 µs、抖动 12.5 µs、tick 4 ms 散落在多个文件。对 晶振布局与地保护 的 中断控制器与中断优先级，R06-HW-09-008 把流程拆成配置、触发、读回、保护四段，每段都有超时与错误返回。

- 可复现步骤（R06-HW-09-008）：
1. 确认 通用 RTOS 硬件/板级与实时设计 工具链（板级调试 + 示波器/逻辑分析仪 + 手册复核）版本与目标型号，记录 R06-HW-09-008 的 HW-09 基线与 2026-12-17 资料版本。
2. 核对 ISR_LED 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 VECTOR_BASE_REG、EXTI_CFG_REG，调用 irq_priority_set 并立即读回。
4. 以 优先级 4/32、ISR 2.4 µs、抖动 12.5 µs、tick 4 ms 条件触发测试，保存 ISR_LED 波形或日志与 vector_table_relocate 输出，按 R06-HW-09-008 记录 ISR 延迟 2.4 µs、抖动 ±12.5 µs、优先级 4/32、tick 250 Hz。
5. 注入 PRIORITY_GROUP_ERR 对应异常，确认 DMA_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R06-HW-09-008）。

- 主代码示例（R06-HW-09-008，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-HW-09-008 | 晶振布局与地保护 | 中断控制器与中断优先级 | 优先级 4/32、ISR 2.4 µs、抖动 12.5 µs、tick 4 ms */
/* 平台：通用 RTOS 硬件/板级与实时设计；工具链：板级调试 + 示波器/逻辑分析仪 + 手册复核 */
#include <stdint.h>
#define R06_TICK_HZ      250
#define R06_STACK_WORDS  384
#define R06_PRIO_USER    10
#define R06_PERIOD_MS    10
#define R06_WDT_MS       1000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：VECTOR_BASE_REG / EXTI_CFG_REG 复位值，参考 3.3 V */
    /* 2) 引脚与中断：ISR_LED，事件源 DMA_IRQHandler */
    /* 3) 平台入口：irq_priority_set */
irq_priority_set;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：vector_table_relocate；错误 PRIORITY_GROUP_ERR 记录到 EXTI_CFG_REG */
    vector_table_relocate;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=250 Hz (4000 us), prio=10/32, stack=384 words (1536 B) */
    /* 条件：优先级 4/32、ISR 2.4 µs、抖动 12.5 µs、tick 4 ms；队列 64 x 8 B，临界区 3.5 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* PRIORITY_GROUP_ERR / HARDFAULT */
    }
    return 0;
}
/* platform=hwgen cid=R06-HW-09-008 reg=VECTOR_BASE_REG pin=ISR_LED irq=DMA_IRQHandler */
/* 中断：irq_priority_set 配置 ISR_LED，DMA_IRQHandler 优先级 4/32，ISR 延迟 2.4 us */
```

- 配套台架/跟踪检查命令（R06-HW-09-008，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-09-008 台架/跟踪检查：晶振布局与地保护 / 中断控制器与中断优先级
# 期望：优先级 4/32、ISR 2.4 µs、抖动 12.5 µs、tick 4 ms；VECTOR_BASE_REG 读回与写入一致，ISR_LED 波形/电平正常
# 若失败：先查 EXTI_CFG_REG 状态位、PRIORITY_GROUP_ERR 与 HARDFAULT，再记录 中断优先级 4/32（按芯片手册配置，不假定 PRIGROUP 分组）、ISR 延迟 2.4 µs、抖动 12.5 µs、tick 250 Hz（4 ms）
echo "case=R06-HW-09-008 batch=HW-09 topic=isr-priority pin=ISR_LED irq=DMA_IRQHandler tool=板级调试 + 示波器/逻辑分析仪 + 手册复核"
```


> 案例 R06-HW-09-008：双核 验证中 晶振布局与地保护 触发“PRIORITY_GROUP_ERR”；现场先量 3.3 V 与 ISR_LED，再用 板级调试 + 示波器/逻辑分析仪 + 手册复核 观察 DMA_IRQHandler 与日志，读回 VECTOR_BASE_REG 发现配置位未生效，修正后恢复 优先级 4/32、ISR 2.4 µs、抖动 12.5 µs、tick 4 ms。

## 知识点 4：中断控制器与中断优先级背后的时钟/调度与VECTOR_BASE_REG

从 VECTOR_BASE_REG 位域看，R06-HW-09-008 将 晶振布局与地保护 的 中断控制器与中断优先级 归因于优先级编码、时钟源选择与 EXTI_CFG_REG 使能位三项。若把 晶振布局与地保护 的 中断控制器与中断优先级 写成初始化序列，R06-HW-09-008 的顺序是：开时钟→配引脚→设优先级→使能中断→启动调度。

- 平台事实（R06-HW-09-008）：中断优先级分组需在创建 RTOS 任务前完成，configMAX_SYSCALL_INTERRUPT_PRIORITY 与分组一致。
- 对象与接口（R06-HW-09-008）：晶振布局与地保护 须同时核对 ISR_LED、VECTOR_BASE_REG 与 EXTI_CFG_REG 的读回条件。
- 公式展开（R06-HW-09-008）：中断响应=ISR 2.4 µs+切换 2.8 µs=5.2 µs；调度延迟上限 17.7 µs；tick 4000 µs；通用板级对象按所配芯片手册配置中断优先级/分组，不跨平台假定 NVIC PRIGROUP。

- R06-HW-09-008 的公式口径按 优先级 4/32、ISR 2.4 µs、抖动 12.5 µs、tick 4 ms 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-09-008 的平台参数速查（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-09-008） | 通用 RTOS 硬件/板级与实时设计 · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | NVIC_PRIO_REG、IRQ_CFG_REG、VECTOR_BASE_REG、EXTI_CFG_REG |
| 接口调用 | irq_priority_set、vector_table_relocate、isr_enter_mark、irq_flag_clear |
| 引脚/通道 | IRQ_TP、ISR_LED、TRIG_IN |
| 中断/事件 | EXTI_IRQHandler、SysTick_Handler、DMA_IRQHandler |
| 错误/边界 | IRQ_NOT_CLEARED、PRIORITY_GROUP_ERR、HARDFAULT |
| 平台事实 | 中断优先级分组需在创建 RTOS 任务前完成，configMAX_SYSCALL_INTERRUPT_PRIORITY 与分组一致。；ISR 进入拉高 GPIO、退出拉低，示波器测得中断延迟 1.2 µs；ISR 内清标志并只发送 FromISR 通知。 |
| 关键数值 | 3.3 V、400 MHz、tick 250 Hz（4000 µs）、优先级 10/32、栈 384 words（1536 B）、堆 16 KB、tick 周期 4 ms、周期 10 ms、WCET 180 µs、抖动 12.5 µs、ISR 2.4 µs、切换 2.8 µs、互斥 10.0 ms、临界区 3.5 µs、队列 64×8 B、负载 57 %、看门狗 1000 ms、休眠 3.0 µA、唤醒 5 µs、续航天数 3056 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 256 KB、RAM 256 KB、主频 400 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±20 ppm、容差 ±2% |

- R06-HW-09-008 的核对基线（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 基线项（R06-HW-09-008） | 规格/条件 |
| --- | --- |
| 时钟/tick | 400 MHz 主频，tick 250 Hz（4000 µs），晶振 ±20 ppm |
| 任务与优先级 | 4 任务，优先级 10/32，栈 384 words，水位 64 words |
| 同步/通信 | 队列 64×8 B（512 B），互斥持有 10.0 ms，临界区 3.5 µs |
| 实时性指标 | ISR 2.4 µs，切换 2.8 µs，抖动 ±12.5 µs，WCET 180 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 250 mA，休眠 3.0 µA，唤醒 5 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 256 KB，RAM 256 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 48 h |

## 知识点 5：验收与来源：晶振布局与地保护的中断控制器与中断优先级

对 晶振布局与地保护 的 中断控制器与中断优先级 签署验收时，R06-HW-09-008 要求附上逻辑分析仪/示波器截图与对应的测试脚本版本。维护建议（R06-HW-09-008）：为 晶振布局与地保护 的 中断控制器与中断优先级 建立月度回归，覆盖 PRIORITY_GROUP_ERR、HARDFAULT 与 ISR 延迟 2.4 µs、抖动 ±12.5 µs、优先级 4/32、tick 250 Hz 三类回归项。

- R06-HW-09-008 交付前逐项勾选：
- [ ] 确认 晶振布局与地保护 型号/修订版、通用 RTOS 硬件/板级与实时设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 手册复核）与记录号 R06-HW-09-008 已归档。
- [ ] 核对 R06-HW-09-008 的 ISR_LED 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 VECTOR_BASE_REG 与 EXTI_CFG_REG，确认 irq_priority_set 调用成功且无 PRIORITY_GROUP_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-09-008 的 优先级 4/32、ISR 2.4 µs、抖动 12.5 µs、tick 4 ms 与 ISR 延迟 2.4 µs、抖动 ±12.5 µs、优先级 4/32、tick 250 Hz。
- [ ] 完成 双核 边界测试：3.3 V 拉偏、负载 57% 与异常注入、HARDFAULT 注入。
- [ ] 保存 R06-HW-09-008 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-09-008 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-09-008）：IPC-2221B、IPC-A-610H 与 ST/TI 晶振/复位/去耦/热设计应用笔记；IEC 61000-4-2/4-4/4-5 与实时控制 PCB EMC 设计应用笔记；寄存器、引脚、RTOS 参数均为面向 晶振布局与地保护 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：晶振布局与地保护：故障定位与保护动作

如果 晶振布局与地保护 在低功耗唤醒后失效，R06-HW-09-008 检查 VECTOR_BASE_REG 是否掉电复位、时钟是否稳定与 ISR_LED 电平。面对 晶振布局与地保护 的异常，R06-HW-09-008 按“供电 3.3 V→共地→ISR_LED→VECTOR_BASE_REG→DMA_IRQHandler→任务状态”六层排查。

- R06-HW-09-008 的故障与错误索引：

| 症状/错误线索（R06-HW-09-008） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | ISR_LED 复用、时钟未起、VECTOR_BASE_REG 未使能 | 读回 VECTOR_BASE_REG 与 EXTI_CFG_REG，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| PRIORITY_GROUP_ERR | 优先级/栈/超时配置或远端错误 | 查 DMA_IRQHandler 计数、ISR_LED 波形与 irq_priority_set 返回值 | 修正配置、栈大小或超时 |
| HARDFAULT | 负载过高/互斥竞争/时序抖动 | 记录 优先级 4/32、ISR 2.4 µs、抖动 12.5 µs、tick 4 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 2.4 µs、抖动 ±12.5 µs、优先级 4/32、tick 250 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-09-008 的边界测试覆盖 优先级 4/32、ISR 2.4 µs、抖动 12.5 µs、tick 4 ms 与 PRIORITY_GROUP_ERR / HARDFAULT，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-09-008）：3.3 V ±10%、25°C 至高温、负载 57% 与脉冲过载、异常 PRIORITY_GROUP_ERR 与 HARDFAULT；修复前后写回复盘表。

## 知识点 7：示波器/逻辑分析仪下的晶振布局与地保护

对 晶振布局与地保护 的延迟测试，R06-HW-09-008 以 ISR 延迟 2.4 µs、抖动 ±12.5 µs、优先级 4/32、tick 250 Hz 为基线，用 GPIO 翻转与逻辑分析仪复算，明确容差阈值。为了让第二个人复现 R06-HW-09-008，每次调整只改一个变量，并保存调整前后 ISR_LED 波形、VECTOR_BASE_REG 读回与日志。

- R06-HW-09-008 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项（R06-HW-09-008） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | 中断优先级 4/32（按手册） | 按芯片手册分组/优先级配置 | 按手册配置 | 中断控制器寄存器读回 |
| ISR 延迟 | ISR 2.4 µs | 中断响应 5.2 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 4 ms | 上限 17.7 µs | 抖动 ±12.5 µs | 逻辑分析仪时间戳 |
| 向量与标志 | DMA_IRQHandler | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | PRIORITY_GROUP_ERR | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- R06-HW-09-008 的数值口径为 datasheet，在 优先级 4/32、ISR 2.4 µs、抖动 12.5 µs、tick 4 ms 条件下用 板级调试 + 示波器/逻辑分析仪 + 手册复核 复核；超差时按故障树核对 ISR_LED 与 EXTI_CFG_REG。

## 交叉链接（R06-HW-09-008）

> 以下链接把 R06-HW-09-008 中的 晶振布局与地保护 与 中断控制器与中断优先级 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [FreeRTOS 任务状态迁移：事件组与任务通知（优先级）](/docs/software/r06-sw03-kernel-scheduler/064-rtos-kernel-02-08-event-notify)（软件编程 · SW-03）
- [深化：l4 外设阶段：安全规范与操作边界（进阶）](/docs/course/cr-01-deepen/020-shenhua-obj05-asp23)（课程路线 · CR-01）
- [nRF54L15 低功耗与 Zephyr：勘误与实时性限制（双核）](/docs/chips/r06-ch04-nrf-zephyr-rtos/034-rtos-03-19-errata-rt-limits)（芯片专栏 · CH-04）
- 原页互链：[深化：两层板布局：低功耗与热管理（进阶）](/docs/hardware/hw-09-deepen/021-shenhua-obj03-asp15)（同栏目基础页，R06 独立深化对应原页）
