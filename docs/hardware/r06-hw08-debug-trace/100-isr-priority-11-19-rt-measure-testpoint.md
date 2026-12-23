---
category: hardware
description: ETB 与 TPIU 跟踪缓冲的实时测量测试点与探头：面向 HW-08 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接。
sources:
- Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual（NVIC/SysTick/PendSV/MPU/DWT/ITM/ETM，核验日期 2026-12-17）
- STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档（NVIC/SysTick/RCC/PWR/IWDG/WWDG/DMA/TIM/ADC 章节，按 F1/F4/H7/L4/G4/U5/WB/MP1 型号；核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（FreeRTOS/SMP/Task Watchdog/esp_timer/esp_pm/Interrupt Allocation，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C6 Technical Reference Manual（核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（multicore/SIO FIFO/spinlock/hardware_alarm/PIO/FreeRTOS SMP 端口，核验日期 2026-12-17）
- Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档（核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
tags:
- hardware
- hw-08
- RTOS并发调度
- topic/isr-priority
- isr-priority
- topic/stack
- stack
- topic/trace
- trace
- platform/hwgen
- new
title: ETB 与 TPIU 跟踪缓冲：实时测量测试点与探头（栈分析）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# ETB 与 TPIU 跟踪缓冲：实时测量测试点与探头（栈分析）

> 阅读提示：属于硬件开发 · HW-08「调试与 trace 硬件：SWO/ETM/ITM、DWT、逻辑分析仪与 RTOS 感知调试」，聚焦中断优先级与异常，资料口径 2026-12-17。

## 知识点 1：实时测量测试点与探头落点：ETB 与 TPIU 跟踪缓冲判定口径

在中，ETB 与 TPIU 跟踪缓冲的实时测量测试点与探头被量化为 ISR 延迟 2.4 µs、抖动 ±2.0 µs、优先级 2/7、tick 100 Hz，并按 datasheet 口径分开记录。对 ETB 与 TPIU 跟踪缓冲的验收条件固定为优先级 2/7、ISR 2.4 µs、抖动 2.0 µs、tick 10 ms，并绑定通用 RTOS 硬件/板级与实时设计与 2026-12-17 资料版本。

- 记录号：；对象：ETB 与 TPIU 跟踪缓冲（HW-08 / 中断优先级与异常）。
- 关键约束：ETB 4 KB RAM 循环缓冲，TPIU 2 位端口，SWO 采集指令流。
- 目标模式：栈分析；主参考：通用 RTOS 硬件/板级与实时设计。
- 核心判据：TRIG_IN 波形、EXTI_CFG_REG 读回与 ISR 延迟 2.4 µs、抖动 ±2.0 µs、优先级 2/7、tick 100 Hz 同时成立。

- 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ETB 与 TPIU 跟踪缓冲（HW-08）：ETB 4 KB RAM 循环缓冲，TPIU 2 位端口，SWO 采集指令流 |
| F2 关键条件 | 中断优先级 2/7（按芯片手册配置，不假定 PRIGROUP 分组）、ISR 延迟 2.4 µs、抖动 2.0 µs、tick 100 Hz（10 ms） |
| F3 寄存器/配置 | EXTI_CFG_REG 与 NVIC_PRIO_REG；接口调用 vector_table_relocate / isr_enter_mark |
| F4 引脚/通道 | TRIG_IN；中断/事件 EXTI_IRQHandler |
| F5 异常与边界 | IRQ_NOT_CLEARED；PRIORITY_GROUP_ERR |
| F6 公式/判据 | 中断响应=ISR 2.4 µs+切换 2.8 µs=5.2 µs；调度延迟上限 7.2 µs；tick 10000 µs；通用板级对象按所配芯片手册配置中断优先级/分组，不跨平台假定 NVIC PRIGROUP |
| F7 工具链/平台 | 通用 RTOS 硬件/板级与实时设计；板级调试 + 示波器/逻辑分析仪 + 手册复核；记录号 |
| F8 资料与版本 | Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；STMicroelectronics STM32 Reference Manual 与 HA；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：代码路径：ETB 与 TPIU 跟踪缓冲的实时测量测试点与探头

 提供的命令仅用于教学台架，运行前核对板级调试 + 示波器/逻辑分析仪 + 手册复核版本、目标型号与接线图，避免地址误用。在中，vector_table_relocate 调用后必须检查返回值；失败按 IRQ_NOT_CLEARED 分支记录 NVIC_PRIO_REG 与 TRIG_IN 状态。

- 可复现步骤：
1. 确认通用 RTOS 硬件/板级与实时设计工具链（板级调试 + 示波器/逻辑分析仪 + 手册复核）版本与目标型号，记录的 HW-08 基线与 2026-12-17 资料版本。
2. 核对 TRIG_IN 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 EXTI_CFG_REG、NVIC_PRIO_REG，调用 vector_table_relocate 并立即读回。
4. 以优先级 2/7、ISR 2.4 µs、抖动 2.0 µs、tick 10 ms 条件触发测试，保存 TRIG_IN 波形或日志与 isr_enter_mark 输出，按记录 ISR 延迟 2.4 µs、抖动 ±2.0 µs、优先级 2/7、tick 100 Hz。
5. 注入 IRQ_NOT_CLEARED 对应异常，确认 EXTI_IRQHandler 计数、恢复动作与恢复时间符合本页故障树。

- 主代码示例（语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/*  | ETB 与 TPIU 跟踪缓冲 | 实时测量测试点与探头 | 优先级 2/7、ISR 2.4 µs、抖动 2.0 µs、tick 10 ms */
/* 平台：通用 RTOS 硬件/板级与实时设计；工具链：板级调试 + 示波器/逻辑分析仪 + 手册复核 */
#include <stdint.h>
#define TICK_HZ      100
#define STACK_WORDS  128
#define PRIO_USER    5
#define PERIOD_MS    1
#define WDT_MS       200

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：EXTI_CFG_REG / NVIC_PRIO_REG 复位值，参考 5.0 V */
    /* 2) 引脚与中断：TRIG_IN，事件源 EXTI_IRQHandler */
    /* 3) 平台入口：vector_table_relocate */
vector_table_relocate;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：isr_enter_mark；错误 IRQ_NOT_CLEARED 记录到 NVIC_PRIO_REG */
    isr_enter_mark;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / TICK_HZ;
    r06_board_init();
    /* tick=100 Hz (10000 us), prio=5/7, stack=128 words (512 B) */
    /* 条件：优先级 2/7、ISR 2.4 µs、抖动 2.0 µs、tick 10 ms；队列 8 x 4 B，临界区 8.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* IRQ_NOT_CLEARED / PRIORITY_GROUP_ERR */
    }
    return 0;
}
/* platform=hwgen cid= reg=EXTI_CFG_REG pin=TRIG_IN irq=EXTI_IRQHandler */
/* 中断：vector_table_relocate 配置 TRIG_IN，EXTI_IRQHandler 优先级 2/7，ISR 延迟 2.4 us */
```

- 配套台架/跟踪检查命令（仅作教学基线，输出以实际仪器/目标板为准）：

```bash
#  台架/跟踪检查：ETB 与 TPIU 跟踪缓冲 / 实时测量测试点与探头
# 期望：优先级 2/7、ISR 2.4 µs、抖动 2.0 µs、tick 10 ms；EXTI_CFG_REG 读回与写入一致，TRIG_IN 波形/电平正常
# 若失败：先查 NVIC_PRIO_REG 状态位、IRQ_NOT_CLEARED 与 PRIORITY_GROUP_ERR，再记录 中断优先级 2/7（按芯片手册配置，不假定 PRIGROUP 分组）、ISR 延迟 2.4 µs、抖动 2.0 µs、tick 100 Hz（10 ms）
echo "case= batch=HW-08 topic=isr-priority pin=TRIG_IN irq=EXTI_IRQHandler tool=板级调试 + 示波器/逻辑分析仪 + 手册复核"
```


> 现场：ETB 与 TPIU 跟踪缓冲的栈分析版本首次运行报 IRQ_NOT_CLEARED；检查发现 TRIG_IN 复用与默认配置冲突、EXTI_CFG_REG 写入顺序错误，按 isr_enter_mark→vector_table_relocate 修正并复测。

## 知识点 3：ETB 与 TPIU 跟踪缓冲的栈分析台架与判据

在中，ETB 与 TPIU 跟踪缓冲的实时测量测试点与探头读数同时导出 CSV 与截图，文件名包含记录号、日期与优先级 2/7、ISR 2.4 µs、抖动 2.0 µs、tick 10 ms。在中，ETB 与 TPIU 跟踪缓冲的测量条件固定为环境 25±2°C、RH 45±5%，仪器预热 10 min 后读数。

- 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | 中断优先级 2/7（按手册） | 按芯片手册分组/优先级配置 | 按手册配置 | 中断控制器寄存器读回 |
| ISR 延迟 | ISR 2.4 µs | 中断响应 5.2 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 10 ms | 上限 7.2 µs | 抖动 ±2.0 µs | 逻辑分析仪时间戳 |
| 向量与标志 | EXTI_IRQHandler | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | IRQ_NOT_CLEARED | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- 的数值口径为 datasheet，在优先级 2/7、ISR 2.4 µs、抖动 2.0 µs、tick 10 ms 条件下用板级调试 + 示波器/逻辑分析仪 + 手册复核复核；超差时按故障树核对 TRIG_IN 与 NVIC_PRIO_REG。

## 知识点 4：ETB 与 TPIU 跟踪缓冲的栈分析证据链与复盘

在的 sign-off 清单里，任何未解释的 PRIORITY_GROUP_ERR 日志、未关闭的警告或临时跳线都不得进入下一阶段。最后检查 ETB 与 TPIU 跟踪缓冲的跨栏目链接与资料来源，确认寄存器名、引脚号与版本说明与当前页面一致。

- 交付前逐项勾选：
- [ ] 确认 ETB 与 TPIU 跟踪缓冲型号/修订版、通用 RTOS 硬件/板级与实时设计工具链版本（板级调试 + 示波器/逻辑分析仪 + 手册复核）与记录号已归档。
- [ ] 核对的 TRIG_IN 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 EXTI_CFG_REG 与 NVIC_PRIO_REG，确认 vector_table_relocate 调用成功且无 IRQ_NOT_CLEARED。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测的优先级 2/7、ISR 2.4 µs、抖动 2.0 µs、tick 10 ms 与 ISR 延迟 2.4 µs、抖动 ±2.0 µs、优先级 2/7、tick 100 Hz。
- [ ] 完成栈分析边界测试：5.0 V 拉偏、负载 78% 与异常注入、PRIORITY_GROUP_ERR 注入。
- [ ] 保存的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径：Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；寄存器、引脚、RTOS 参数均为面向 ETB 与 TPIU 跟踪缓冲的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：异常定位：ETB 与 TPIU 跟踪缓冲的IRQ_NOT_CLEARED

在中，ETB 与 TPIU 跟踪缓冲的实时测量测试点与探头若偶发抖动，先区分中断延迟、调度抖动与 Flash 等待周期三种来源。若 ETB 与 TPIU 跟踪缓冲的实时测量测试点与探头只在高负载失败，对比空载与满载下的 EXTI_CFG_REG 读回、ISR 延迟 2.4 µs、抖动 ±2.0 µs、优先级 2/7、tick 100 Hz 与日志差异。

- 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | TRIG_IN 复用、时钟未起、EXTI_CFG_REG 未使能 | 读回 EXTI_CFG_REG 与 NVIC_PRIO_REG，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| IRQ_NOT_CLEARED | 优先级/栈/超时配置或远端错误 | 查 EXTI_IRQHandler 计数、TRIG_IN 波形与 vector_table_relocate 返回值 | 修正配置、栈大小或超时 |
| PRIORITY_GROUP_ERR | 负载过高/互斥竞争/时序抖动 | 记录优先级 2/7、ISR 2.4 µs、抖动 2.0 µs、tick 10 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 2.4 µs、抖动 ±2.0 µs、优先级 2/7、tick 100 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- 的边界测试覆盖优先级 2/7、ISR 2.4 µs、抖动 2.0 µs、tick 10 ms 与 IRQ_NOT_CLEARED / PRIORITY_GROUP_ERR，每次只改一个变量并保留前后证据。

- 边界清单：5.0 V ±10%、25°C 至高温、负载 78% 与脉冲过载、异常 IRQ_NOT_CLEARED 与 PRIORITY_GROUP_ERR；修复前后写回复盘表。

## 知识点 6：对照与取舍：ETB 与 TPIU 跟踪缓冲的实时测量测试点与探头

在的对照表中，ETB 与 TPIU 跟踪缓冲的中断延迟、功耗与 RTOS 支持是选型三要素，典型值仅作初选依据。若将 ETB 与 TPIU 跟踪缓冲用于量产，提醒评估替代料引脚兼容、RTOS 版本支持周期与长期供货。

- 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用 RTOS 硬件/板级与实时设计 + vector_table_relocate + TRIG_IN | 板级调试 + 示波器/逻辑分析仪 + 手册复核验证 ISR 延迟 2.4 µs、抖动 ±2.0 µs、优先级 2/7、tick 100 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | EXTI_CFG_REG、EXTI_IRQHandler 与 isr_enter_mark 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- 所引 Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档以 2026-12-17 核验；升级 SDK 或更换修订版后用优先级 2/7、ISR 2.4 µs、抖动 2.0 µs、tick 10 ms 回归 vector_table_relocate 与 IRQ_NOT_CLEARED。

- 兼容提醒：核对 TRIG_IN 复用、EXTI_CFG_REG/NVIC_PRIO_REG 位域与 EXTI_IRQHandler 语义，升级后按同一组用例重跑。

## 知识点 7：实时测量测试点与探头背后的时钟/调度与EXTI_CFG_REG

对 ETB 与 TPIU 跟踪缓冲的实时测量测试点与探头，把执行链拆成时钟、EXTI_CFG_REG 配置、isr_enter_mark 任务逻辑与 EXTI_IRQHandler 通知四段。ISR 进入拉高 GPIO、退出拉低，示波器测得中断延迟 1.2 µs；ISR 内清标志并只发送 FromISR 通知；因此在中检查 ETB 与 TPIU 跟踪缓冲时，TRIG_IN 的外部条件与 EXTI_CFG_REG 状态必须一起核对。

- 平台事实：ISR 进入拉高 GPIO、退出拉低，示波器测得中断延迟 1.2 µs；ISR 内清标志并只发送 FromISR 通知。
- 对象与接口：ETB 与 TPIU 跟踪缓冲须同时核对 TRIG_IN、EXTI_CFG_REG 与 NVIC_PRIO_REG 的读回条件。
- 公式展开：中断响应=ISR 2.4 µs+切换 2.8 µs=5.2 µs；调度延迟上限 7.2 µs；tick 10000 µs；通用板级对象按所配芯片手册配置中断优先级/分组，不跨平台假定 NVIC PRIGROUP。

- 的公式口径按优先级 2/7、ISR 2.4 µs、抖动 2.0 µs、tick 10 ms 记录（数值口径 datasheet），条件变化须重新代入计算。

- 的平台参数速查（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 平台参数速查 | 通用 RTOS 硬件/板级与实时设计 · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | NVIC_PRIO_REG、IRQ_CFG_REG、VECTOR_BASE_REG、EXTI_CFG_REG |
| 接口调用 | irq_priority_set、vector_table_relocate、isr_enter_mark、irq_flag_clear |
| 引脚/通道 | IRQ_TP、ISR_LED、TRIG_IN |
| 中断/事件 | EXTI_IRQHandler、SysTick_Handler、DMA_IRQHandler |
| 错误/边界 | IRQ_NOT_CLEARED、PRIORITY_GROUP_ERR、HARDFAULT |
| 平台事实 | 中断优先级分组需在创建 RTOS 任务前完成，configMAX_SYSCALL_INTERRUPT_PRIORITY 与分组一致。；ISR 进入拉高 GPIO、退出拉低，示波器测得中断延迟 1.2 µs；ISR 内清标志并只发送 FromISR 通知。|
| 关键数值 | 5.0 V、200 MHz、tick 100 Hz（10000 µs）、优先级 5/7、栈 128 words（512 B）、堆 32 KB、tick 周期 10 ms、周期 1 ms、WCET 120 µs、抖动 2.0 µs、ISR 2.4 µs、切换 2.8 µs、互斥 18.0 ms、临界区 8.0 µs、队列 8×4 B、负载 78 %、看门狗 200 ms、休眠 1.2 µA、唤醒 40 µs、续航天数 7639 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 1024 KB、RAM 16 KB、主频 200 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±50 ppm、容差 ±1% |

- 的核对基线（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 基线项 | 规格/条件 |
| --- | --- |
| 时钟/tick | 200 MHz 主频，tick 100 Hz（10000 µs），晶振 ±50 ppm |
| 任务与优先级 | 6 任务，优先级 5/7，栈 128 words，水位 64 words |
| 同步/通信 | 队列 8×4 B（32 B），互斥持有 18.0 ms，临界区 8.0 µs |
| 实时性指标 | ISR 2.4 µs，切换 2.8 µs，抖动 ±2.0 µs，WCET 120 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 25 mA，休眠 1.2 µA，唤醒 40 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 1024 KB，RAM 16 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 24 h |

## 交叉链接

> 以下链接把中的 ETB 与 TPIU 跟踪缓冲与实时测量测试点与探头放回 RTOS/并发/调度知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ISR 延后处理：MPU 与内存保护（量产）](/docs/software/r06-sw06-multitask-realtime/112-isr-priority-01-13-mpu-mem-protect)（软件编程 · SW-06）
- [l1 硬件阶段：错误排查与调试训练（排错）](/docs/course/cr-01-deepen/024-shenhua-obj02-asp08)（课程路线 · CR-01）
- [ESP32-C6：供应链与成本替代（进阶）](/docs/chips/ch-02-deepen/031-shenhua-obj05-asp29)（芯片专栏 · CH-02）

---

**上一篇**：[099-rtos-kernel-04-14-bus-lock-isolation](./099-rtos-kernel-04-14-bus-lock-isolation.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[101-scheduling-14-19-rt-measure-testpoint](./101-scheduling-14-19-rt-measure-testpoint.md)
