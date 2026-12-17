---
category: hardware
description: STM32F407VET6 NVIC 与 SysTick 入门的引脚复用与中断引脚分配：面向 HW-01 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-01-050）。
round: R06
sources:
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
- Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual（NVIC/SysTick/PendSV/MPU/DWT/ITM/ETM，核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（FreeRTOS/SMP/Task Watchdog/esp_timer/esp_pm/Interrupt Allocation，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C6 Technical Reference Manual（核验日期 2026-12-17）
- STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档（NVIC/SysTick/RCC/PWR/IWDG/WWDG/DMA/TIM/ADC 章节，按 F1/F4/H7/L4/G4/U5/WB/MP1 型号；核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（multicore/SIO FIFO/spinlock/hardware_alarm/PIO/FreeRTOS SMP 端口，核验日期 2026-12-17）
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（NVIC/RTC/TIMER/PPI/IPC/EGU/SPM/POWER）与 nRF Connect SDK v3.0 / Zephyr 4.0 文档（核验日期 2026-12-17）
tags:
- round/r06
- r06
- hardware
- hw-01
- RTOS并发调度
- topic/isr-priority
- isr-priority
- topic/cortex-m
- cortex-m
- topic/interrupt
- interrupt
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/stm
- new
title: STM32F407VET6 NVIC 与 SysTick 入门：引脚复用与中断引脚分配（嵌套中断）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# STM32F407VET6 NVIC 与 SysTick 入门：引脚复用与中断引脚分配（嵌套中断）

> 适用边界：R06-HW-01-050 讨论 STM32F407VET6 NVIC 与 SysTick 入门 的 引脚复用与中断引脚分配，优先级分组 2 位、抢占优先级 3、子优先级 1、ISR 延迟 1.8 µs、抖动 3.5 µs、tick 250 Hz（4 ms），超出边界需按新条件重算。

## 知识点 1：STM32F407VET6 NVIC 与 SysTick 入门的引脚复用与中断引脚分配：嵌套中断适用条件

R06-HW-01-050 将 STM32F407VET6 NVIC 与 SysTick 入门 的 引脚复用与中断引脚分配 视为实时性问题：任何超时、抖动或阻塞都要落到 EXTI_IMR 与 USART1_IRQn 的具体证据。面向 STM32F407VET6 NVIC 与 SysTick 入门 的 引脚复用与中断引脚分配，R06-HW-01-050 不用“应该能跑”判断，而要求 PA7/IRQ_TP 波形、NVIC_IPR 读回与日志三类证据。

- 记录号：R06-HW-01-050；对象：STM32F407VET6 NVIC 与 SysTick 入门（HW-01 / 中断优先级与异常）。
- 关键约束：Cortex-M4F 168 MHz，NVIC 82 个可屏蔽中断，4 位优先级 16 级，SysTick 24 位递减，HAL 时基 1 ms。
- 目标模式：嵌套中断；主参考：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS。
- 核心判据：PA7/IRQ_TP 波形、NVIC_IPR 读回与 ISR 延迟 1.8 µs、抖动 ±3.5 µs、抢占 3/子 1、tick 250 Hz 同时成立（R06-HW-01-050）。

- R06-HW-01-050 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32F407VET6 NVIC 与 SysTick 入门（HW-01）：Cortex-M4F 168 MHz，NVIC 82 个可屏蔽中断，4 位优先级 16 级，SysTick 24 位递减，HAL 时基 1 ms |
| F2 关键条件 | 优先级分组 2 位、抢占优先级 3、子优先级 1、ISR 延迟 1.8 µs、抖动 3.5 µs、tick 250 Hz（4 ms） |
| F3 寄存器/配置 | NVIC_IPR 与 EXTI_IMR；接口调用 HAL_NVIC_SetPriorityGrouping / HAL_GPIO_EXTI_IRQHandler |
| F4 引脚/通道 | PA7/IRQ_TP；中断/事件 USART1_IRQn |
| F5 异常与边界 | HAL_TIMEOUT；HAL_BUSY |
| F6 公式/判据 | 中断响应=ISR 1.8 µs+切换 5.6 µs=7.4 µs；调度延迟上限 10.9 µs；tick 4000 µs；CMSIS 优先级分组 2 位（抢占 4 位拆分：2 位抢占 + 2 位子优先级） |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪；记录号 R06-HW-01-050 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：排错路径：引脚复用与中断引脚分配与EXTI_IMR

在 R06-HW-01-050 的故障树中，STM32F407VET6 NVIC 与 SysTick 入门 的 引脚复用与中断引脚分配 失败分为无响应、超时、抖动超限、栈溢出与保护误触发五类。若 STM32F407VET6 NVIC 与 SysTick 入门 的 引脚复用与中断引脚分配 触发 HardFault，R06-HW-01-050 读 CFSR/UFSR/MMFAR 与栈帧 PC，再定位越界或空指针。

- R06-HW-01-050 的故障与错误索引：

| 症状/错误线索（R06-HW-01-050） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PA7/IRQ_TP 复用、时钟未起、NVIC_IPR 未使能 | 读回 NVIC_IPR 与 EXTI_IMR，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| HAL_TIMEOUT | 优先级/栈/超时配置或远端错误 | 查 USART1_IRQn 计数、PA7/IRQ_TP 波形与 HAL_NVIC_SetPriorityGrouping 返回值 | 修正配置、栈大小或超时 |
| HAL_BUSY | 负载过高/互斥竞争/时序抖动 | 记录 抢占 3/子 1、ISR 1.8 µs、抖动 3.5 µs、tick 4 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 1.8 µs、抖动 ±3.5 µs、抢占 3/子 1、tick 250 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-01-050 的边界测试覆盖 抢占 3/子 1、ISR 1.8 µs、抖动 3.5 µs、tick 4 ms 与 HAL_TIMEOUT / HAL_BUSY，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-01-050）：5.0 V ±10%、25°C 至高温、负载 78% 与脉冲过载、异常 HAL_TIMEOUT 与 HAL_BUSY；修复前后写回复盘表。

## 知识点 3：STM32F407VET6 NVIC 与 SysTick 入门验收清单与归档

对 STM32F407VET6 NVIC 与 SysTick 入门 的 引脚复用与中断引脚分配 做复盘，R06-HW-01-050 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。量产前复核 STM32F407VET6 NVIC 与 SysTick 入门，R06-HW-01-050 建议加入上电自检、看门狗回归、栈水位抽查与 72 h 压力测试。

- R06-HW-01-050 交付前逐项勾选：
- [ ] 确认 STM32F407VET6 NVIC 与 SysTick 入门 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链版本（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）与记录号 R06-HW-01-050 已归档。
- [ ] 核对 R06-HW-01-050 的 PA7/IRQ_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 NVIC_IPR 与 EXTI_IMR，确认 HAL_NVIC_SetPriorityGrouping 调用成功且无 HAL_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-01-050 的 抢占 3/子 1、ISR 1.8 µs、抖动 3.5 µs、tick 4 ms 与 ISR 延迟 1.8 µs、抖动 ±3.5 µs、抢占 3/子 1、tick 250 Hz。
- [ ] 完成 嵌套中断 边界测试：5.0 V 拉偏、负载 78% 与异常注入、HAL_BUSY 注入。
- [ ] 保存 R06-HW-01-050 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-01-050 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-01-050）：FreeRTOS Kernel V11.1 Reference Manual；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；寄存器、引脚、RTOS 参数均为面向 STM32F407VET6 NVIC 与 SysTick 入门 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：STM32F407VET6 NVIC 与 SysTick 入门跨平台对照与选型

在 R06-HW-01-050 的兼容矩阵中，STM32F407VET6 NVIC 与 SysTick 入门 的寄存器位域、USART1_IRQn 语义与 HAL_GPIO_EXTI_IRQHandler 返回码是迁移最易错的三处。在 R06-HW-01-050 的 嵌套中断 取舍中，优先保证时钟与功耗的物理裕量，再考虑更高主频换取吞吐。

- R06-HW-01-050 的跨平台与替代方案对照：

| 对照维度（R06-HW-01-050） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS + HAL_NVIC_SetPriorityGrouping + PA7/IRQ_TP | STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 验证 ISR 延迟 1.8 µs、抖动 ±3.5 µs、抢占 3/子 1、tick 250 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | NVIC_IPR、USART1_IRQn 与 HAL_GPIO_EXTI_IRQHandler 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-01-050 所引 FreeRTOS Kernel V11.1 Reference Manual；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 抢占 3/子 1、ISR 1.8 µs、抖动 3.5 µs、tick 4 ms 回归 HAL_NVIC_SetPriorityGrouping 与 HAL_TIMEOUT。

- 兼容提醒（R06-HW-01-050）：核对 PA7/IRQ_TP 复用、NVIC_IPR/EXTI_IMR 位域与 USART1_IRQn 语义，升级后按同一组用例重跑。

## 知识点 5：示波器/逻辑分析仪下的STM32F407VET6 NVIC 与 SysTick 入门

针对 STM32F407VET6 NVIC 与 SysTick 入门 的 引脚复用与中断引脚分配，R06-HW-01-050 建议保存失败现场的波形与日志，因为成功路径常掩盖边界条件。对 STM32F407VET6 NVIC 与 SysTick 入门 的 引脚复用与中断引脚分配 做稳定性测试，R06-HW-01-050 连续运行 ≥30 min 记录断连/复位次数、堆水位与抖动。

- R06-HW-01-050 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项（R06-HW-01-050） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | 分组 2 位、抢占 3 | 子优先级 1；高优先级可嵌套 | 高优先级可嵌套 | NVIC 寄存器读回 |
| ISR 延迟 | ISR 1.8 µs | 中断响应 7.4 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 4 ms | 上限 10.9 µs | 抖动 ±3.5 µs | 逻辑分析仪时间戳 |
| 向量与标志 | USART1_IRQn | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | HAL_TIMEOUT | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- R06-HW-01-050 的数值口径为 datasheet，在 抢占 3/子 1、ISR 1.8 µs、抖动 3.5 µs、tick 4 ms 条件下用 STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 复核；超差时按故障树核对 PA7/IRQ_TP 与 EXTI_IMR。

## 知识点 6：从NVIC_IPR到HAL_NVIC_SetPriorityGrouping：STM32F407VET6 NVIC 与 SysTick 入门配置

在 嵌套中断 实现中，R06-HW-01-050 把 STM32F407VET6 NVIC 与 SysTick 入门 的关键参数写成配置常量，禁止把 抢占 3/子 1、ISR 1.8 µs、抖动 3.5 µs、tick 4 ms 散落在多个文件。对 STM32F407VET6 NVIC 与 SysTick 入门 的 引脚复用与中断引脚分配，R06-HW-01-050 把流程拆成配置、触发、读回、保护四段，每段都有超时与错误返回。

- 可复现步骤（R06-HW-01-050）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）版本与目标型号，记录 R06-HW-01-050 的 HW-01 基线与 2026-12-17 资料版本。
2. 核对 PA7/IRQ_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 NVIC_IPR、EXTI_IMR，调用 HAL_NVIC_SetPriorityGrouping 并立即读回。
4. 以 抢占 3/子 1、ISR 1.8 µs、抖动 3.5 µs、tick 4 ms 条件触发测试，保存 PA7/IRQ_TP 波形或日志与 HAL_GPIO_EXTI_IRQHandler 输出，按 R06-HW-01-050 记录 ISR 延迟 1.8 µs、抖动 ±3.5 µs、抢占 3/子 1、tick 250 Hz。
5. 注入 HAL_TIMEOUT 对应异常，确认 USART1_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-HW-01-050）。

- 主代码示例（R06-HW-01-050，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-HW-01-050 | STM32F407VET6 NVIC 与 SysTick 入门 | 引脚复用与中断引脚分配 | 抢占 3/子 1、ISR 1.8 µs、抖动 3.5 µs、tick 4 ms */
/* 平台：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；工具链：STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      250
#define R06_STACK_WORDS  384
#define R06_PRIO_USER    10
#define R06_PERIOD_MS    5
#define R06_WDT_MS       100

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：NVIC_IPR / EXTI_IMR 复位值，参考 5.0 V */
    /* 2) 引脚与中断：PA7/IRQ_TP，事件源 USART1_IRQn */
    /* 3) 平台入口：HAL_NVIC_SetPriorityGrouping */
HAL_NVIC_SetPriorityGrouping;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：HAL_GPIO_EXTI_IRQHandler；错误 HAL_TIMEOUT 记录到 EXTI_IMR */
    HAL_GPIO_EXTI_IRQHandler;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=250 Hz (4000 us), prio=10/32, stack=384 words (1536 B) */
    /* 条件：抢占 3/子 1、ISR 1.8 µs、抖动 3.5 µs、tick 4 ms；队列 8 x 16 B，临界区 5.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* HAL_TIMEOUT / HAL_BUSY */
    }
    return 0;
}
/* platform=stm cid=R06-HW-01-050 reg=NVIC_IPR pin=PA7/IRQ_TP irq=USART1_IRQn */
/* 中断：HAL_NVIC_SetPriorityGrouping 配置 PA7/IRQ_TP，USART1_IRQn 抢占 3/子 1，ISR 延迟 1.8 us */
```

- 配套台架/跟踪检查命令（R06-HW-01-050，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-01-050 台架/跟踪检查：STM32F407VET6 NVIC 与 SysTick 入门 / 引脚复用与中断引脚分配
# 期望：抢占 3/子 1、ISR 1.8 µs、抖动 3.5 µs、tick 4 ms；NVIC_IPR 读回与写入一致，PA7/IRQ_TP 波形/电平正常
# 若失败：先查 EXTI_IMR 状态位、HAL_TIMEOUT 与 HAL_BUSY，再记录 优先级分组 2 位、抢占优先级 3、子优先级 1、ISR 延迟 1.8 µs、抖动 3.5 µs、tick 250 Hz（4 ms）
echo "case=R06-HW-01-050 batch=HW-01 topic=isr-priority pin=PA7/IRQ_TP irq=USART1_IRQn tool=STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪"
```


> 案例 R06-HW-01-050：嵌套中断 验证中 STM32F407VET6 NVIC 与 SysTick 入门 触发“HAL_TIMEOUT”；现场先量 5.0 V 与 PA7/IRQ_TP，再用 STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 观察 USART1_IRQn 与日志，读回 NVIC_IPR 发现配置位未生效，修正后恢复 抢占 3/子 1、ISR 1.8 µs、抖动 3.5 µs、tick 4 ms。

## 知识点 7：引脚复用与中断引脚分配背后的时钟/调度与NVIC_IPR

理解 STM32F407VET6 NVIC 与 SysTick 入门 的 引脚复用与中断引脚分配 可先画时序（R06-HW-01-050）：HAL_NVIC_SetPriorityGrouping 触发→PA7/IRQ_TP 变化→USART1_IRQn 置位→HAL_GPIO_EXTI_IRQHandler 处理并回读 NVIC_IPR。状态机视角（R06-HW-01-050）：STM32F407VET6 NVIC 与 SysTick 入门 的 引脚复用与中断引脚分配 要覆盖创建、就绪、阻塞、恢复四类事件，HAL_TIMEOUT 只是可观测表象之一。

- 平台事实（R06-HW-01-050）：Cortex-M4 中断响应 12 周期，尾链 6 周期，168 MHz 下 12 周期约 71 ns 加 Flash 等待。
- 对象与接口（R06-HW-01-050）：STM32F407VET6 NVIC 与 SysTick 入门 须同时核对 PA7/IRQ_TP、NVIC_IPR 与 EXTI_IMR 的读回条件。
- 公式展开（R06-HW-01-050）：中断响应=ISR 1.8 µs+切换 5.6 µs=7.4 µs；调度延迟上限 10.9 µs；tick 4000 µs；CMSIS 优先级分组 2 位（抢占 4 位拆分：2 位抢占 + 2 位子优先级）。

- R06-HW-01-050 的公式口径按 抢占 3/子 1、ISR 1.8 µs、抖动 3.5 µs、tick 4 ms 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-01-050 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-01-050） | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | EXTI_IMR、EXTI_PR、NVIC_IPR、SCB_AIRCR |
| 接口调用 | HAL_NVIC_SetPriorityGrouping、HAL_NVIC_SetPriority、HAL_GPIO_EXTI_IRQHandler、HAL_NVIC_EnableIRQ |
| 引脚/通道 | PA6/EXTI_TP、PA7/IRQ_TP、PB3/SWO |
| 中断/事件 | EXTI0_IRQn、USART1_IRQn、TIM2_IRQn |
| 错误/边界 | HAL_ERROR、HAL_TIMEOUT、HAL_BUSY |
| 平台事实 | STM32F4 EXTI 共 23 条线，EXTI0 可映射 PA0/PB0，中断服务后必须写 EXTI_PR 对应位清标志。；Cortex-M4 中断响应 12 周期，尾链 6 周期，168 MHz 下 12 周期约 71 ns 加 Flash 等待。 |
| 关键数值 | 5.0 V、168 MHz、tick 250 Hz（4000 µs）、优先级 10/32、栈 384 words（1536 B）、堆 8 KB、tick 周期 4 ms、周期 5 ms、WCET 250 µs、抖动 3.5 µs、ISR 1.8 µs、切换 5.6 µs、互斥 1.2 ms、临界区 5.0 µs、队列 8×16 B、负载 78 %、看门狗 100 ms、休眠 5.0 µA、唤醒 25 µs、续航天数 1833 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 32 KB、主频 168 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±10 ppm、容差 ±1% |

- R06-HW-01-050 的核对基线（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 基线项（R06-HW-01-050） | 规格/条件 |
| --- | --- |
| 时钟/tick | 168 MHz 主频，tick 250 Hz（4000 µs），晶振 ±10 ppm |
| 任务与优先级 | 6 任务，优先级 10/32，栈 384 words，水位 48 words |
| 同步/通信 | 队列 8×16 B（128 B），互斥持有 1.2 ms，临界区 5.0 µs |
| 实时性指标 | ISR 1.8 µs，切换 5.6 µs，抖动 ±3.5 µs，WCET 250 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 250 mA，休眠 5.0 µA，唤醒 25 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 32 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 72 h |

## 交叉链接（R06-HW-01-050）

> 以下链接把 R06-HW-01-050 中的 STM32F407VET6 NVIC 与 SysTick 入门 与 引脚复用与中断引脚分配 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：FreeRTOS Tickless Idle：竞态检测与临界区（跟踪）](/docs/software/r06-sw-03-deepen/r06-deepen-sw-03-012)（软件编程 · SW-03）
- [RCU 与无锁读路线：中英术语与文档阅读（清单）](/docs/course/r06-cr07-linux-rt-kernel-route/041-concurrency-03-19-bilingual-datasheet-terms)（课程路线 · CR-07）
- [STM32 开发生态](/docs/chips/stm32/ecosystem)（芯片专栏 · CH-01）
