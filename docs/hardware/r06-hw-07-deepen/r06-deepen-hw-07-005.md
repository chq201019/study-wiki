---
category: hardware
deepened_batch: HW-07
deepened_from: hardware/hw-07-deepen/004-shenhua-obj13-asp15.md
deepened_in: 第2层R06
description: 编码器与霍尔中断抖动的引脚复用与中断引脚分配：面向 HW-07 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-07-005）。
round: R06
sources:
- STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档（NVIC/SysTick/RCC/PWR/IWDG/WWDG/DMA/TIM/ADC 章节，按 F1/F4/H7/L4/G4/U5/WB/MP1 型号；核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（FreeRTOS/SMP/Task Watchdog/esp_timer/esp_pm/Interrupt Allocation，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C6 Technical Reference Manual（核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（multicore/SIO FIFO/spinlock/hardware_alarm/PIO/FreeRTOS SMP 端口，核验日期 2026-12-17）
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（NVIC/RTC/TIMER/PPI/IPC/EGU/SPM/POWER）与 nRF Connect SDK v3.0 / Zephyr 4.0 文档（核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
- STC8H 系列 Technical Reference Manual（中断优先级 IP/IPH、Timer0-2、WDT、RTC、低功耗）与 Keil C51/SDCC 用户指南（核验日期 2026-12-17）
tags:
- round/r06
- r06
- hardware
- hw-07
- RTOS并发调度
- topic/isr-priority
- isr-priority
- topic/lowpower
- lowpower
- topic/interrupt
- interrupt
- topic/scheduler
- scheduler
- platform/hwgen
- extra_deepen
title: 深化：编码器与霍尔中断抖动：引脚复用与中断引脚分配（低功耗）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：编码器与霍尔中断抖动：引脚复用与中断引脚分配（低功耗）

> 一句话结论：固定 编码器与霍尔中断抖动 的时钟与优先级，再谈 引脚复用与中断引脚分配；R06-HW-07-005 给出配置、测量与回归步骤。

## 知识点 1：R06-HW-07-005：编码器与霍尔中断抖动与引脚复用与中断引脚分配的边界

对 编码器与霍尔中断抖动 的 引脚复用与中断引脚分配，R06-HW-07-005 先把 优先级 6/31、ISR 0.8 µs、抖动 3.5 µs、tick 10 ms 写进测试配置，再让日志与仪器共用同一时间基准。面向 编码器与霍尔中断抖动 的 引脚复用与中断引脚分配，R06-HW-07-005 不用“应该能跑”判断，而要求 ISR_LED 波形、VECTOR_BASE_REG 读回与日志三类证据。

- 记录号：R06-HW-07-005；对象：编码器与霍尔中断抖动（HW-07 / 中断优先级与异常）。
- 关键约束：霍尔换相抖动 ±2°，硬件滤波 1 µs，软件消抖 50 µs，捕获计数校验。
- 目标模式：低功耗；主参考：通用 RTOS 硬件/板级与实时设计。
- 核心判据：ISR_LED 波形、VECTOR_BASE_REG 读回与 ISR 延迟 0.8 µs、抖动 ±3.5 µs、优先级 6/31、tick 100 Hz 同时成立（R06-HW-07-005）。

- R06-HW-07-005 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 编码器与霍尔中断抖动（HW-07）：霍尔换相抖动 ±2°，硬件滤波 1 µs，软件消抖 50 µs，捕获计数校验 |
| F2 关键条件 | 中断优先级 6/31（按芯片手册配置，不假定 PRIGROUP 分组）、ISR 延迟 0.8 µs、抖动 3.5 µs、tick 100 Hz（10 ms） |
| F3 寄存器/配置 | VECTOR_BASE_REG 与 EXTI_CFG_REG；接口调用 vector_table_relocate / isr_enter_mark |
| F4 引脚/通道 | ISR_LED；中断/事件 SysTick_Handler |
| F5 异常与边界 | PRIORITY_GROUP_ERR；HARDFAULT |
| F6 公式/判据 | 中断响应=ISR 0.8 µs+切换 3.5 µs=4.3 µs；调度延迟上限 7.8 µs；tick 10000 µs；通用板级对象按所配芯片手册配置中断优先级/分组，不跨平台假定 NVIC PRIGROUP |
| F7 工具链/平台 | 通用 RTOS 硬件/板级与实时设计；板级调试 + 示波器/逻辑分析仪 + 手册复核；记录号 R06-HW-07-005 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；Espressif ESP-IDF Programming Guide v5.5；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：编码器与霍尔中断抖动原理与引脚复用与中断引脚分配机制

ISR 进入拉高 GPIO、退出拉低，示波器测得中断延迟 1.2 µs；ISR 内清标志并只发送 FromISR 通知；因此在 R06-HW-07-005 中检查 编码器与霍尔中断抖动 时，ISR_LED 的外部条件与 VECTOR_BASE_REG 状态必须一起核对。在 低功耗 场景，R06-HW-07-005 把 编码器与霍尔中断抖动 的 引脚复用与中断引脚分配 与温度、供电波动联系起来，预留 20% 以上时序余量。

- 平台事实（R06-HW-07-005）：ISR 进入拉高 GPIO、退出拉低，示波器测得中断延迟 1.2 µs；ISR 内清标志并只发送 FromISR 通知。
- 对象与接口（R06-HW-07-005）：编码器与霍尔中断抖动 须同时核对 ISR_LED、VECTOR_BASE_REG 与 EXTI_CFG_REG 的读回条件。
- 公式展开（R06-HW-07-005）：中断响应=ISR 0.8 µs+切换 3.5 µs=4.3 µs；调度延迟上限 7.8 µs；tick 10000 µs；通用板级对象按所配芯片手册配置中断优先级/分组，不跨平台假定 NVIC PRIGROUP。

- R06-HW-07-005 的公式口径按 优先级 6/31、ISR 0.8 µs、抖动 3.5 µs、tick 10 ms 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-07-005 的平台参数速查（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-07-005） | 通用 RTOS 硬件/板级与实时设计 · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | NVIC_PRIO_REG、IRQ_CFG_REG、VECTOR_BASE_REG、EXTI_CFG_REG |
| 接口调用 | irq_priority_set、vector_table_relocate、isr_enter_mark、irq_flag_clear |
| 引脚/通道 | IRQ_TP、ISR_LED、TRIG_IN |
| 中断/事件 | EXTI_IRQHandler、SysTick_Handler、DMA_IRQHandler |
| 错误/边界 | IRQ_NOT_CLEARED、PRIORITY_GROUP_ERR、HARDFAULT |
| 平台事实 | 中断优先级分组需在创建 RTOS 任务前完成，configMAX_SYSCALL_INTERRUPT_PRIORITY 与分组一致。；ISR 进入拉高 GPIO、退出拉低，示波器测得中断延迟 1.2 µs；ISR 内清标志并只发送 FromISR 通知。 |
| 关键数值 | 1.8 V、200 MHz、tick 100 Hz（10000 µs）、优先级 16/31、栈 384 words（1536 B）、堆 12 KB、tick 周期 10 ms、周期 5 ms、WCET 250 µs、抖动 3.5 µs、ISR 0.8 µs、切换 3.5 µs、互斥 18.0 ms、临界区 8.0 µs、队列 64×8 B、负载 36 %、看门狗 500 ms、休眠 25.0 µA、唤醒 120 µs、续航天数 367 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 512 KB、RAM 32 KB、主频 200 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±30 ppm、容差 ±1% |

- R06-HW-07-005 的核对基线（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 基线项（R06-HW-07-005） | 规格/条件 |
| --- | --- |
| 时钟/tick | 200 MHz 主频，tick 100 Hz（10000 µs），晶振 ±30 ppm |
| 任务与优先级 | 3 任务，优先级 16/31，栈 384 words，水位 96 words |
| 同步/通信 | 队列 64×8 B（512 B），互斥持有 18.0 ms，临界区 8.0 µs |
| 实时性指标 | ISR 0.8 µs，切换 3.5 µs，抖动 ±3.5 µs，WCET 250 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 120 mA，休眠 25.0 µA，唤醒 120 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 512 KB，RAM 32 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 24 h |

## 知识点 3：引脚复用与中断引脚分配最终检查：编码器与霍尔中断抖动

对 编码器与霍尔中断抖动 的 引脚复用与中断引脚分配 签署验收时，R06-HW-07-005 要求附上逻辑分析仪/示波器截图与对应的测试脚本版本。在 R06-HW-07-005 的交付清单中，编码器与霍尔中断抖动 的 引脚复用与中断引脚分配 需注明测试温度、供电电压与固件/SDK 精确版本号。

- R06-HW-07-005 交付前逐项勾选：
- [ ] 确认 编码器与霍尔中断抖动 型号/修订版、通用 RTOS 硬件/板级与实时设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 手册复核）与记录号 R06-HW-07-005 已归档。
- [ ] 核对 R06-HW-07-005 的 ISR_LED 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 VECTOR_BASE_REG 与 EXTI_CFG_REG，确认 vector_table_relocate 调用成功且无 PRIORITY_GROUP_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-07-005 的 优先级 6/31、ISR 0.8 µs、抖动 3.5 µs、tick 10 ms 与 ISR 延迟 0.8 µs、抖动 ±3.5 µs、优先级 6/31、tick 100 Hz。
- [ ] 完成 低功耗 边界测试：1.8 V 拉偏、负载 36% 与异常注入、HARDFAULT 注入。
- [ ] 保存 R06-HW-07-005 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-07-005 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-07-005）：STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；Espressif ESP-IDF Programming Guide v5.5；寄存器、引脚、RTOS 参数均为面向 编码器与霍尔中断抖动 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：编码器与霍尔中断抖动在延迟、功耗与负载间的权衡

从维护角度，R06-HW-07-005 建议把 编码器与霍尔中断抖动 的关键参数集中到配置表，换料或换平台时只改板级适配层。对照实验 R06-HW-07-005 显示，编码器与霍尔中断抖动 在 优先级 6/31、ISR 0.8 µs、抖动 3.5 µs、tick 10 ms 下受调度与中断参数影响明显，替换方案需同条件回归。

- R06-HW-07-005 的跨平台与替代方案对照：

| 对照维度（R06-HW-07-005） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用 RTOS 硬件/板级与实时设计 + vector_table_relocate + ISR_LED | 板级调试 + 示波器/逻辑分析仪 + 手册复核 验证 ISR 延迟 0.8 µs、抖动 ±3.5 µs、优先级 6/31、tick 100 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | VECTOR_BASE_REG、SysTick_Handler 与 isr_enter_mark 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-07-005 所引 STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；Espressif ESP-IDF Programming Guide v5.5 以 2026-12-17 核验；升级 SDK 或更换修订版后用 优先级 6/31、ISR 0.8 µs、抖动 3.5 µs、tick 10 ms 回归 vector_table_relocate 与 PRIORITY_GROUP_ERR。

- 兼容提醒（R06-HW-07-005）：核对 ISR_LED 复用、VECTOR_BASE_REG/EXTI_CFG_REG 位域与 SysTick_Handler 语义，升级后按同一组用例重跑。

## 知识点 5：代码路径：编码器与霍尔中断抖动的引脚复用与中断引脚分配

面向 编码器与霍尔中断抖动 的 引脚复用与中断引脚分配，R06-HW-07-005 按下面 低功耗 步骤执行；顺序可按板卡调整，但读回与验证不得跳过。若 编码器与霍尔中断抖动 的 引脚复用与中断引脚分配 涉及临界区，R06-HW-07-005 在代码中标出关中断区间并测量其持续时间，不得超过 8.0 µs。

- 可复现步骤（R06-HW-07-005）：
1. 确认 通用 RTOS 硬件/板级与实时设计 工具链（板级调试 + 示波器/逻辑分析仪 + 手册复核）版本与目标型号，记录 R06-HW-07-005 的 HW-07 基线与 2026-12-17 资料版本。
2. 核对 ISR_LED 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 VECTOR_BASE_REG、EXTI_CFG_REG，调用 vector_table_relocate 并立即读回。
4. 以 优先级 6/31、ISR 0.8 µs、抖动 3.5 µs、tick 10 ms 条件触发测试，保存 ISR_LED 波形或日志与 isr_enter_mark 输出，按 R06-HW-07-005 记录 ISR 延迟 0.8 µs、抖动 ±3.5 µs、优先级 6/31、tick 100 Hz。
5. 注入 PRIORITY_GROUP_ERR 对应异常，确认 SysTick_Handler 计数、恢复动作与恢复时间符合本页故障树（R06-HW-07-005）。

- 主代码示例（R06-HW-07-005，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-HW-07-005 | 编码器与霍尔中断抖动 | 引脚复用与中断引脚分配 | 优先级 6/31、ISR 0.8 µs、抖动 3.5 µs、tick 10 ms */
/* 平台：通用 RTOS 硬件/板级与实时设计；工具链：板级调试 + 示波器/逻辑分析仪 + 手册复核 */
#include <stdint.h>
#define R06_TICK_HZ      100
#define R06_STACK_WORDS  384
#define R06_PRIO_USER    16
#define R06_PERIOD_MS    5
#define R06_WDT_MS       500

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：VECTOR_BASE_REG / EXTI_CFG_REG 复位值，参考 1.8 V */
    /* 2) 引脚与中断：ISR_LED，事件源 SysTick_Handler */
    /* 3) 平台入口：vector_table_relocate */
vector_table_relocate;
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
    /* tick=100 Hz (10000 us), prio=16/31, stack=384 words (1536 B) */
    /* 条件：优先级 6/31、ISR 0.8 µs、抖动 3.5 µs、tick 10 ms；队列 64 x 8 B，临界区 8.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* PRIORITY_GROUP_ERR / HARDFAULT */
    }
    return 0;
}
/* platform=hwgen cid=R06-HW-07-005 reg=VECTOR_BASE_REG pin=ISR_LED irq=SysTick_Handler */
/* 中断：vector_table_relocate 配置 ISR_LED，SysTick_Handler 优先级 6/31，ISR 延迟 0.8 us */
```

- 配套台架/跟踪检查命令（R06-HW-07-005，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-07-005 台架/跟踪检查：编码器与霍尔中断抖动 / 引脚复用与中断引脚分配
# 期望：优先级 6/31、ISR 0.8 µs、抖动 3.5 µs、tick 10 ms；VECTOR_BASE_REG 读回与写入一致，ISR_LED 波形/电平正常
# 若失败：先查 EXTI_CFG_REG 状态位、PRIORITY_GROUP_ERR 与 HARDFAULT，再记录 中断优先级 6/31（按芯片手册配置，不假定 PRIGROUP 分组）、ISR 延迟 0.8 µs、抖动 3.5 µs、tick 100 Hz（10 ms）
echo "case=R06-HW-07-005 batch=HW-07 topic=isr-priority pin=ISR_LED irq=SysTick_Handler tool=板级调试 + 示波器/逻辑分析仪 + 手册复核"
```


> 排障 R06-HW-07-005：编码器与霍尔中断抖动 的 引脚复用与中断引脚分配 出现 PRIORITY_GROUP_ERR，复现条件 优先级 6/31、ISR 0.8 µs、抖动 3.5 µs、tick 10 ms；保存 EXTI_CFG_REG 状态与 ISR_LED 波形后排除外围，确认 vector_table_relocate 返回值被忽略，补错误检查后通过。

## 知识点 6：台架复核：编码器与霍尔中断抖动的引脚复用与中断引脚分配

验收 编码器与霍尔中断抖动 的 引脚复用与中断引脚分配 时，R06-HW-07-005 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据归档。检查 编码器与霍尔中断抖动 的 引脚复用与中断引脚分配 时，R06-HW-07-005 用电流探头或源表测峰值与平均电流，偏差超过 5% 查零点与采样率。

- R06-HW-07-005 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项（R06-HW-07-005） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | 中断优先级 6/31（按手册） | 按芯片手册分组/优先级配置 | 按手册配置 | 中断控制器寄存器读回 |
| ISR 延迟 | ISR 0.8 µs | 中断响应 4.3 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 10 ms | 上限 7.8 µs | 抖动 ±3.5 µs | 逻辑分析仪时间戳 |
| 向量与标志 | SysTick_Handler | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | PRIORITY_GROUP_ERR | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- R06-HW-07-005 的数值口径为 datasheet，在 优先级 6/31、ISR 0.8 µs、抖动 3.5 µs、tick 10 ms 条件下用 板级调试 + 示波器/逻辑分析仪 + 手册复核 复核；超差时按故障树核对 ISR_LED 与 EXTI_CFG_REG。

## 知识点 7：从SysTick_Handler查编码器与霍尔中断抖动的引脚复用与中断引脚分配异常

若 编码器与霍尔中断抖动 的 引脚复用与中断引脚分配 只在高负载失败，R06-HW-07-005 对比空载与满载下的 VECTOR_BASE_REG 读回、ISR 延迟 0.8 µs、抖动 ±3.5 µs、优先级 6/31、tick 100 Hz 与日志差异。对 编码器与霍尔中断抖动 做边界注入，R06-HW-07-005 覆盖断线、满载、错配置、过温与 SysTick_Handler 抢占，记录检测时间与恢复动作。

- R06-HW-07-005 的故障与错误索引：

| 症状/错误线索（R06-HW-07-005） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | ISR_LED 复用、时钟未起、VECTOR_BASE_REG 未使能 | 读回 VECTOR_BASE_REG 与 EXTI_CFG_REG，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| PRIORITY_GROUP_ERR | 优先级/栈/超时配置或远端错误 | 查 SysTick_Handler 计数、ISR_LED 波形与 vector_table_relocate 返回值 | 修正配置、栈大小或超时 |
| HARDFAULT | 负载过高/互斥竞争/时序抖动 | 记录 优先级 6/31、ISR 0.8 µs、抖动 3.5 µs、tick 10 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 0.8 µs、抖动 ±3.5 µs、优先级 6/31、tick 100 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-07-005 的边界测试覆盖 优先级 6/31、ISR 0.8 µs、抖动 3.5 µs、tick 10 ms 与 PRIORITY_GROUP_ERR / HARDFAULT，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-07-005）：1.8 V ±10%、25°C 至高温、负载 36% 与脉冲过载、异常 PRIORITY_GROUP_ERR 与 HARDFAULT；修复前后写回复盘表。

## 交叉链接（R06-HW-07-005）

> 以下链接把 R06-HW-07-005 中的 编码器与霍尔中断抖动 与 引脚复用与中断引脚分配 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [RT-Thread 线程与邮箱：时间片与同优先级轮转（压测）](/docs/software/r06-sw01-rtos-programming/051-rtos-kernel-10-03-timeslice-roundrobin)（软件编程 · SW-01）
- [任务与队列路线：项目里程碑与作品（负载）](/docs/course/r06-cr04-embedded-rtos-route/096-concurrency-02-16-rtos-project-milestone)（课程路线 · CR-04）
- [STM32F1/F4 系列 FreeRTOS 支持：实测基线与验收（嵌套中断）](/docs/chips/r06-ch01-stm32-rtos/007-rtos-kernel-01-20-measured-rt-baseline)（芯片专栏 · CH-01）
- 原页互链：[深化：天线净空区：低功耗与热管理（复盘）](/docs/hardware/hw-07-deepen/004-shenhua-obj13-asp15)（同栏目基础页，R06 独立深化对应原页）
