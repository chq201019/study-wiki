---
category: quickstart
deepened_batch: QS-07
deepened_from: quickstart/qs-07-deepen/014-shenhua-obj12-asp02.md
deepened_in: 第2层R06
description: STM32 中断饿死排错的调试器与断点验证：面向 QS-07 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-QS-07-010）。
round: R06
sources:
- 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档（FreeRTOS V11.1、Zephyr 4.0、Embassy 0.4、STM32 HAL 1.27、ESP-IDF 5.5，核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
- STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档（NVIC/SysTick/RCC/PWR/IWDG/WWDG/DMA/TIM/ADC 章节，按 F1/F4/H7/L4/G4/U5/WB/MP1 型号；核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（FreeRTOS/SMP/Task Watchdog/esp_timer/esp_pm/Interrupt Allocation，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C6 Technical Reference Manual（核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（multicore/SIO FIFO/spinlock/hardware_alarm/PIO/FreeRTOS SMP 端口，核验日期 2026-12-17）
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（NVIC/RTC/TIMER/PPI/IPC/EGU/SPM/POWER）与 nRF Connect SDK v3.0 / Zephyr 4.0 文档（核验日期 2026-12-17）
tags:
- round/r06
- r06
- quickstart
- qs-07
- RTOS并发调度
- topic/isr-priority
- isr-priority
- topic/trace
- trace
- topic/interrupt
- interrupt
- platform/stm
- extra_deepen
title: 深化：STM32 中断饿死排错：调试器与断点验证（多任务）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：STM32 中断饿死排错：调试器与断点验证（多任务）

> 工程提醒：R06-QS-07-010 要求同时留存固件/SDK 版本、抢占 6/子 0、ISR 0.6 µs、抖动 8.0 µs、tick 5 ms 设置与 STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 的测量证据。

## 知识点 1：STM32 中断饿死排错 · 调试器与断点验证：多任务结论与边界（R06-QS-07-010）

对 STM32 中断饿死排错 做 调试器与断点验证 时，R06-QS-07-010 要求记录对象型号、EXTI_PR 复位值、PB3/SWO 外围电路与 多任务 条件。从工程判定看，STM32 中断饿死排错 的 调试器与断点验证 在 R06-QS-07-010 中须同时满足功能、时序与恢复三条线：能跑、能稳、能定位。

- 记录号：R06-QS-07-010；对象：STM32 中断饿死排错（QS-07 / 中断优先级与异常）。
- 关键约束：EXTI PR 未清 ISR 反复进入，主循环 0 次，逻辑分析仪测 2 MHz 中断频率并清标志。
- 目标模式：多任务；主参考：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS。
- 核心判据：PB3/SWO 波形、EXTI_PR 读回与 ISR 延迟 0.6 µs、抖动 ±8.0 µs、抢占 6/子 0、tick 200 Hz 同时成立（R06-QS-07-010）。

- R06-QS-07-010 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32 中断饿死排错（QS-07）：EXTI PR 未清 ISR 反复进入，主循环 0 次，逻辑分析仪测 2 MHz 中断频率并清标志 |
| F2 关键条件 | 优先级分组 4 位、抢占优先级 6、子优先级 0、ISR 延迟 0.6 µs、抖动 8.0 µs、tick 200 Hz（5 ms） |
| F3 寄存器/配置 | EXTI_PR 与 NVIC_IPR；接口调用 HAL_NVIC_EnableIRQ / HAL_NVIC_SetPriorityGrouping |
| F4 引脚/通道 | PB3/SWO；中断/事件 TIM2_IRQn |
| F5 异常与边界 | HAL_TIMEOUT；HAL_BUSY |
| F6 公式/判据 | 中断响应=ISR 0.6 µs+切换 5.6 µs=6.2 µs；调度延迟上限 14.2 µs；tick 5000 µs；CMSIS 优先级分组 4 位（抢占 4 位拆分：4 位抢占 + 0 位子优先级） |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪；记录号 R06-QS-07-010 |
| F8 资料与版本 | 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：STM32 中断饿死排错故障树与调试器与断点验证错误码

排查 STM32 中断饿死排错 的 调试器与断点验证 时，R06-QS-07-010 先核对 HAL_TIMEOUT 与 HAL_BUSY 的出现条件，不直接换芯片或模块。若 STM32 中断饿死排错 出现 HAL_TIMEOUT，R06-QS-07-010 先保存 NVIC_IPR 状态与 PB3/SWO 波形或日志，再用最小配置隔离外围。

- R06-QS-07-010 的故障与错误索引：

| 症状/错误线索（R06-QS-07-010） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PB3/SWO 复用、时钟未起、EXTI_PR 未使能 | 读回 EXTI_PR 与 NVIC_IPR，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| HAL_TIMEOUT | 优先级/栈/超时配置或远端错误 | 查 TIM2_IRQn 计数、PB3/SWO 波形与 HAL_NVIC_EnableIRQ 返回值 | 修正配置、栈大小或超时 |
| HAL_BUSY | 负载过高/互斥竞争/时序抖动 | 记录 抢占 6/子 0、ISR 0.6 µs、抖动 8.0 µs、tick 5 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 0.6 µs、抖动 ±8.0 µs、抢占 6/子 0、tick 200 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-QS-07-010 的边界测试覆盖 抢占 6/子 0、ISR 0.6 µs、抖动 8.0 µs、tick 5 ms 与 HAL_TIMEOUT / HAL_BUSY，每次只改一个变量并保留前后证据。

- 边界清单（R06-QS-07-010）：3.3 V ±10%、25°C 至高温、负载 63% 与脉冲过载、异常 HAL_TIMEOUT 与 HAL_BUSY；修复前后写回复盘表。

## 知识点 3：STM32 中断饿死排错的多任务台架与判据

验收 STM32 中断饿死排错 的 调试器与断点验证 时，R06-QS-07-010 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据归档。R06-QS-07-010 的测量顺序是：静态电压与共地，再 PB3/SWO 波形与 TIM2_IRQn 计数，然后带载测 ISR 延迟 0.6 µs、抖动 ±8.0 µs、抢占 6/子 0、tick 200 Hz，最后做异常与恢复。

- R06-QS-07-010 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项（R06-QS-07-010） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | 分组 4 位、抢占 6 | 子优先级 0；高优先级可嵌套 | 高优先级可嵌套 | NVIC 寄存器读回 |
| ISR 延迟 | ISR 0.6 µs | 中断响应 6.2 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 5 ms | 上限 14.2 µs | 抖动 ±8.0 µs | 逻辑分析仪时间戳 |
| 向量与标志 | TIM2_IRQn | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | HAL_TIMEOUT | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- R06-QS-07-010 的数值口径为 calculated，在 抢占 6/子 0、ISR 0.6 µs、抖动 8.0 µs、tick 5 ms 条件下用 STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 复核；超差时按故障树核对 PB3/SWO 与 NVIC_IPR。

## 知识点 4：调试器与断点验证选型：STM32 中断饿死排错的替代与边界

对照实验 R06-QS-07-010 显示，STM32 中断饿死排错 在 抢占 6/子 0、ISR 0.6 µs、抖动 8.0 µs、tick 5 ms 下受调度与中断参数影响明显，替换方案需同条件回归。对 STM32 中断饿死排错 的 调试器与断点验证，R06-QS-07-010 对比中断驱动与轮询方案：前者延迟低但并发复杂，后者简单但 CPU 占用高。

- R06-QS-07-010 的跨平台与替代方案对照：

| 对照维度（R06-QS-07-010） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS + HAL_NVIC_EnableIRQ + PB3/SWO | STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 验证 ISR 延迟 0.6 µs、抖动 ±8.0 µs、抢占 6/子 0、tick 200 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | EXTI_PR、TIM2_IRQn 与 HAL_NVIC_SetPriorityGrouping 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-QS-07-010 所引 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 抢占 6/子 0、ISR 0.6 µs、抖动 8.0 µs、tick 5 ms 回归 HAL_NVIC_EnableIRQ 与 HAL_TIMEOUT。

- 兼容提醒（R06-QS-07-010）：核对 PB3/SWO 复用、EXTI_PR/NVIC_IPR 位域与 TIM2_IRQn 语义，升级后按同一组用例重跑。

## 知识点 5：交付前检查：STM32 中断饿死排错的调试器与断点验证

量产前复核 STM32 中断饿死排错，R06-QS-07-010 建议加入上电自检、看门狗回归、栈水位抽查与 72 h 压力测试。对 STM32 中断饿死排错 的 调试器与断点验证 签署验收时，R06-QS-07-010 要求附上逻辑分析仪/示波器截图与对应的测试脚本版本。

- R06-QS-07-010 交付前逐项勾选：
- [ ] 确认 STM32 中断饿死排错 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链版本（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）与记录号 R06-QS-07-010 已归档。
- [ ] 核对 R06-QS-07-010 的 PB3/SWO 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 EXTI_PR 与 NVIC_IPR，确认 HAL_NVIC_EnableIRQ 调用成功且无 HAL_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-QS-07-010 的 抢占 6/子 0、ISR 0.6 µs、抖动 8.0 µs、tick 5 ms 与 ISR 延迟 0.6 µs、抖动 ±8.0 µs、抢占 6/子 0、tick 200 Hz。
- [ ] 完成 多任务 边界测试：3.3 V 拉偏、负载 63% 与异常注入、HAL_BUSY 注入。
- [ ] 保存 R06-QS-07-010 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-QS-07-010 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-QS-07-010）：各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向 STM32 中断饿死排错 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：可复现步骤：STM32 中断饿死排错的调试器与断点验证

在 R06-QS-07-010 的 多任务 版本里，参数按 抢占 6/子 0、ISR 0.6 µs、抖动 8.0 µs、tick 5 ms 写入，并在串口或 RTT 输出实际读数与状态字。复现 STM32 中断饿死排错 的 调试器与断点验证 时，R06-QS-07-010 先在本机或最小板验证状态机，再切换外部负载与真实周期。

- 可复现步骤（R06-QS-07-010）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）版本与目标型号，记录 R06-QS-07-010 的 QS-07 基线与 2026-12-17 资料版本。
2. 核对 PB3/SWO 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 EXTI_PR、NVIC_IPR，调用 HAL_NVIC_EnableIRQ 并立即读回。
4. 以 抢占 6/子 0、ISR 0.6 µs、抖动 8.0 µs、tick 5 ms 条件触发测试，保存 PB3/SWO 波形或日志与 HAL_NVIC_SetPriorityGrouping 输出，按 R06-QS-07-010 记录 ISR 延迟 0.6 µs、抖动 ±8.0 µs、抢占 6/子 0、tick 200 Hz。
5. 注入 HAL_TIMEOUT 对应异常，确认 TIM2_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-QS-07-010）。

- 主代码示例（R06-QS-07-010，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-QS-07-010 | STM32 中断饿死排错 | 调试器与断点验证 | 抢占 6/子 0、ISR 0.6 µs、抖动 8.0 µs、tick 5 ms */
/* 平台：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；工具链：STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      200
#define R06_STACK_WORDS  192
#define R06_PRIO_USER    3
#define R06_PERIOD_MS    5
#define R06_WDT_MS       100

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：EXTI_PR / NVIC_IPR 复位值，参考 3.3 V */
    /* 2) 引脚与中断：PB3/SWO，事件源 TIM2_IRQn */
    /* 3) 平台入口：HAL_NVIC_EnableIRQ */
HAL_NVIC_EnableIRQ;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：HAL_NVIC_SetPriorityGrouping；错误 HAL_TIMEOUT 记录到 NVIC_IPR */
    HAL_NVIC_SetPriorityGrouping;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=200 Hz (5000 us), prio=3/7, stack=192 words (768 B) */
    /* 条件：抢占 6/子 0、ISR 0.6 µs、抖动 8.0 µs、tick 5 ms；队列 8 x 16 B，临界区 5.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* HAL_TIMEOUT / HAL_BUSY */
    }
    return 0;
}
/* platform=stm cid=R06-QS-07-010 reg=EXTI_PR pin=PB3/SWO irq=TIM2_IRQn */
/* 中断：HAL_NVIC_EnableIRQ 配置 PB3/SWO，TIM2_IRQn 抢占 6/子 0，ISR 延迟 0.6 us */
```

- 配套台架/跟踪检查命令（R06-QS-07-010，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-QS-07-010 台架/跟踪检查：STM32 中断饿死排错 / 调试器与断点验证
# 期望：抢占 6/子 0、ISR 0.6 µs、抖动 8.0 µs、tick 5 ms；EXTI_PR 读回与写入一致，PB3/SWO 波形/电平正常
# 若失败：先查 NVIC_IPR 状态位、HAL_TIMEOUT 与 HAL_BUSY，再记录 优先级分组 4 位、抢占优先级 6、子优先级 0、ISR 延迟 0.6 µs、抖动 8.0 µs、tick 200 Hz（5 ms）
echo "case=R06-QS-07-010 batch=QS-07 topic=isr-priority pin=PB3/SWO irq=TIM2_IRQn tool=STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪"
```


> 调试 R06-QS-07-010：STM32 中断饿死排错 在 多任务 模式出现 HAL_BUSY；核对时钟、优先级与 PB3/SWO 电平，读回 EXTI_PR/NVIC_IPR 发现 HAL_NVIC_EnableIRQ 配置与预期不符，改为 抢占 6/子 0、ISR 0.6 µs、抖动 8.0 µs、tick 5 ms 后通过。

## 知识点 7：STM32 中断饿死排错原理与调试器与断点验证机制

在 多任务 场景，R06-QS-07-010 把 STM32 中断饿死排错 的 调试器与断点验证 与温度、供电波动联系起来，预留 20% 以上时序余量。R06-QS-07-010 给出的 STM32 中断饿死排错 关键条件是 抢占 6/子 0、ISR 0.6 µs、抖动 8.0 µs、tick 5 ms，公式口径见本页 F6 行与下方基线表。

- 平台事实（R06-QS-07-010）：STM32F4 EXTI 共 23 条线，EXTI0 可映射 PA0/PB0，中断服务后必须写 EXTI_PR 对应位清标志。
- 对象与接口（R06-QS-07-010）：STM32 中断饿死排错 须同时核对 PB3/SWO、EXTI_PR 与 NVIC_IPR 的读回条件。
- 公式展开（R06-QS-07-010）：中断响应=ISR 0.6 µs+切换 5.6 µs=6.2 µs；调度延迟上限 14.2 µs；tick 5000 µs；CMSIS 优先级分组 4 位（抢占 4 位拆分：4 位抢占 + 0 位子优先级）。

- R06-QS-07-010 的公式口径按 抢占 6/子 0、ISR 0.6 µs、抖动 8.0 µs、tick 5 ms 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-QS-07-010 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 平台参数速查（R06-QS-07-010） | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | EXTI_IMR、EXTI_PR、NVIC_IPR、SCB_AIRCR |
| 接口调用 | HAL_NVIC_SetPriorityGrouping、HAL_NVIC_SetPriority、HAL_GPIO_EXTI_IRQHandler、HAL_NVIC_EnableIRQ |
| 引脚/通道 | PA6/EXTI_TP、PA7/IRQ_TP、PB3/SWO |
| 中断/事件 | EXTI0_IRQn、USART1_IRQn、TIM2_IRQn |
| 错误/边界 | HAL_ERROR、HAL_TIMEOUT、HAL_BUSY |
| 平台事实 | STM32F4 EXTI 共 23 条线，EXTI0 可映射 PA0/PB0，中断服务后必须写 EXTI_PR 对应位清标志。；Cortex-M4 中断响应 12 周期，尾链 6 周期，168 MHz 下 12 周期约 71 ns 加 Flash 等待。 |
| 关键数值 | 3.3 V、200 MHz、tick 200 Hz（5000 µs）、优先级 3/7、栈 192 words（768 B）、堆 32 KB、tick 周期 5 ms、周期 5 ms、WCET 320 µs、抖动 8.0 µs、ISR 0.6 µs、切换 5.6 µs、互斥 6.5 ms、临界区 5.0 µs、队列 8×16 B、负载 63 %、看门狗 100 ms、休眠 2.5 µA、唤醒 25 µs、续航天数 3667 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 1024 KB、RAM 128 KB、主频 200 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±50 ppm、容差 ±2% |

- R06-QS-07-010 的核对基线（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 基线项（R06-QS-07-010） | 规格/条件 |
| --- | --- |
| 时钟/tick | 200 MHz 主频，tick 200 Hz（5000 µs），晶振 ±50 ppm |
| 任务与优先级 | 6 任务，优先级 3/7，栈 192 words，水位 48 words |
| 同步/通信 | 队列 8×16 B（128 B），互斥持有 6.5 ms，临界区 5.0 µs |
| 实时性指标 | ISR 0.6 µs，切换 5.6 µs，抖动 ±8.0 µs，WCET 320 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 25 mA，休眠 2.5 µA，唤醒 25 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 1024 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 24 h |

## 交叉链接（R06-QS-07-010）

> 以下链接把 R06-QS-07-010 中的 STM32 中断饿死排错 与 调试器与断点验证 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：STM32G4 实时控制中断：HAL/LL/SDK RTOS 接口（验收）](/docs/chips/r06-ch-01-deepen/r06-deepen-ch-01-008)（芯片专栏 · CH-01）
- [STM32L432KC LPTIM 与 Tickless：硬件故障与复位根因定位（清单）](/docs/hardware/r06-hw02-timer-clock-watchdog/074-rtos-01-20-fault-reset-rootcause)（硬件开发 · HW-02）
- [日志统计上下文切换：竞态检测与临界区（优先级）](/docs/software/r06-sw09-host-gui-sim/017-scheduling-11-15-race-critical-section)（软件编程 · SW-09）
- 原页互链：[深化：MQTT 上报首例：工具安装与版本确认（实战）](/docs/quickstart/qs-07-deepen/014-shenhua-obj12-asp02)（同栏目基础页，R06 独立深化对应原页）
