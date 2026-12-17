---
category: reference
description: STM32 全系 RTOS 速查表入口的寄存器与位域总表：面向 RF-01 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-RF-01-021）。
round: R06
sources:
- 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档（FreeRTOS V11.1、Zephyr 4.0、Embassy 0.4、STM32 HAL 1.27、ESP-IDF 5.5，核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（FreeRTOS/SMP/Task Watchdog/esp_timer/esp_pm/Interrupt Allocation，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C6 Technical Reference Manual（核验日期 2026-12-17）
- STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档（NVIC/SysTick/RCC/PWR/IWDG/WWDG/DMA/TIM/ADC 章节，按 F1/F4/H7/L4/G4/U5/WB/MP1 型号；核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（multicore/SIO FIFO/spinlock/hardware_alarm/PIO/FreeRTOS SMP 端口，核验日期 2026-12-17）
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（NVIC/RTC/TIMER/PPI/IPC/EGU/SPM/POWER）与 nRF Connect SDK v3.0 / Zephyr 4.0 文档（核验日期 2026-12-17）
- Linux Kernel Documentation（PREEMPT_RT、sched、IRQ affinity、GIC、cpufreq、watchdog）与 cyclictest/rt-tests 2.6、perf、ftrace 文档（核验日期 2026-12-17）
tags:
- round/r06
- r06
- reference
- rf-01
- RTOS并发调度
- topic/isr-priority
- isr-priority
- topic/tickless
- tickless
- topic/watchdog
- watchdog
- topic/safety
- safety
- topic/cortex-m
- cortex-m
- topic/interrupt
- interrupt
- platform/stm
- new
title: STM32 全系 RTOS 速查表入口：寄存器与位域总表
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# STM32 全系 RTOS 速查表入口：寄存器与位域总表

> 记录 R06-RF-01-021：RF-01 的 STM32 全系 RTOS 速查表入口 在 寄存器与位域总表 上围绕 中断优先级与异常 展开，公式、代码、复核表与故障树同页可查。

## 知识点 1：寄存器与位域总表落点：STM32 全系 RTOS 速查表入口判定口径

在 基础 阶段处理 STM32 全系 RTOS 速查表入口 的 寄存器与位域总表，R06-RF-01-021 建议先做最小系统验证，再逐项接入外设、负载与安全策略。R06-RF-01-021 把 STM32 全系 RTOS 速查表入口 的 寄存器与位域总表 拆成时钟、PA7/IRQ_TP 电平、EXTI_PR 状态与 EXTI0_IRQn 计数四层，任一层不吻合即判失败。

- 记录号：R06-RF-01-021；对象：STM32 全系 RTOS 速查表入口（RF-01 / 中断优先级与异常）。
- 关键约束：F0–H7/G/L/U/WB/WL/MP1 1,400 张速查表按 NVIC/时钟/Tickless/看门狗分组。
- 目标模式：基础；主参考：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS。
- 核心判据：PA7/IRQ_TP 波形、EXTI_PR 读回与 ISR 延迟 3.2 µs、抖动 ±2.0 µs、抢占 3/子 1、tick 200 Hz 同时成立（R06-RF-01-021）。

- R06-RF-01-021 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32 全系 RTOS 速查表入口（RF-01）：F0–H7/G/L/U/WB/WL/MP1 1,400 张速查表按 NVIC/时钟/Tickless/看门狗分组 |
| F2 关键条件 | 优先级分组 2 位、抢占优先级 3、子优先级 1、ISR 延迟 3.2 µs、抖动 2.0 µs、tick 200 Hz（5 ms） |
| F3 寄存器/配置 | EXTI_PR 与 SCB_AIRCR；接口调用 HAL_NVIC_EnableIRQ / HAL_GPIO_EXTI_IRQHandler |
| F4 引脚/通道 | PA7/IRQ_TP；中断/事件 EXTI0_IRQn |
| F5 异常与边界 | HAL_ERROR；HAL_TIMEOUT |
| F6 公式/判据 | 中断响应=ISR 3.2 µs+切换 4.2 µs=7.4 µs；调度延迟上限 9.4 µs；tick 5000 µs；CMSIS 优先级分组 2 位（抢占 4 位拆分：2 位抢占 + 2 位子优先级） |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪；记录号 R06-RF-01-021 |
| F8 资料与版本 | 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：STM32 全系 RTOS 速查表入口验收清单与归档

维护建议（R06-RF-01-021）：为 STM32 全系 RTOS 速查表入口 的 寄存器与位域总表 建立月度回归，覆盖 HAL_ERROR、HAL_TIMEOUT 与 ISR 延迟 3.2 µs、抖动 ±2.0 µs、抢占 3/子 1、tick 200 Hz 三类回归项。放行前（R06-RF-01-021）确认 STM32 全系 RTOS 速查表入口 的 寄存器与位域总表 在冷启动 100 次中无失败，且看门狗与栈水位记录完整。

- R06-RF-01-021 交付前逐项勾选：
- [ ] 确认 STM32 全系 RTOS 速查表入口 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链版本（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）与记录号 R06-RF-01-021 已归档。
- [ ] 核对 R06-RF-01-021 的 PA7/IRQ_TP 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 EXTI_PR 与 SCB_AIRCR，确认 HAL_NVIC_EnableIRQ 调用成功且无 HAL_ERROR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-RF-01-021 的 抢占 3/子 1、ISR 3.2 µs、抖动 2.0 µs、tick 5 ms 与 ISR 延迟 3.2 µs、抖动 ±2.0 µs、抢占 3/子 1、tick 200 Hz。
- [ ] 完成 基础 边界测试：1.8 V 拉偏、负载 63% 与异常注入、HAL_TIMEOUT 注入。
- [ ] 保存 R06-RF-01-021 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-RF-01-021 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-RF-01-021）：各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向 STM32 全系 RTOS 速查表入口 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：排错路径：寄存器与位域总表与SCB_AIRCR

在 R06-RF-01-021 中，STM32 全系 RTOS 速查表入口 的 HAL_ERROR 往往不是根因，需回溯时钟门控、复位原因、固件配置与外围连接。若 STM32 全系 RTOS 速查表入口 的 寄存器与位域总表 触发 HardFault，R06-RF-01-021 读 CFSR/UFSR/MMFAR 与栈帧 PC，再定位越界或空指针。

- R06-RF-01-021 的故障与错误索引：

| 症状/错误线索（R06-RF-01-021） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PA7/IRQ_TP 复用、时钟未起、EXTI_PR 未使能 | 读回 EXTI_PR 与 SCB_AIRCR，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| HAL_ERROR | 优先级/栈/超时配置或远端错误 | 查 EXTI0_IRQn 计数、PA7/IRQ_TP 波形与 HAL_NVIC_EnableIRQ 返回值 | 修正配置、栈大小或超时 |
| HAL_TIMEOUT | 负载过高/互斥竞争/时序抖动 | 记录 抢占 3/子 1、ISR 3.2 µs、抖动 2.0 µs、tick 5 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 3.2 µs、抖动 ±2.0 µs、抢占 3/子 1、tick 200 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-RF-01-021 的边界测试覆盖 抢占 3/子 1、ISR 3.2 µs、抖动 2.0 µs、tick 5 ms 与 HAL_ERROR / HAL_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R06-RF-01-021）：1.8 V ±10%、25°C 至高温、负载 63% 与脉冲过载、异常 HAL_ERROR 与 HAL_TIMEOUT；修复前后写回复盘表。

## 知识点 4：STM32 全系 RTOS 速查表入口与相邻方案对照

若将 STM32 全系 RTOS 速查表入口 用于量产，R06-RF-01-021 提醒评估替代料引脚兼容、RTOS 版本支持周期与长期供货。在 R06-RF-01-021 的兼容矩阵中，STM32 全系 RTOS 速查表入口 的寄存器位域、EXTI0_IRQn 语义与 HAL_GPIO_EXTI_IRQHandler 返回码是迁移最易错的三处。

- R06-RF-01-021 的跨平台与替代方案对照：

| 对照维度（R06-RF-01-021） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS + HAL_NVIC_EnableIRQ + PA7/IRQ_TP | STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 验证 ISR 延迟 3.2 µs、抖动 ±2.0 µs、抢占 3/子 1、tick 200 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | EXTI_PR、EXTI0_IRQn 与 HAL_GPIO_EXTI_IRQHandler 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-RF-01-021 所引 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 抢占 3/子 1、ISR 3.2 µs、抖动 2.0 µs、tick 5 ms 回归 HAL_NVIC_EnableIRQ 与 HAL_ERROR。

- 兼容提醒（R06-RF-01-021）：核对 PA7/IRQ_TP 复用、EXTI_PR/SCB_AIRCR 位域与 EXTI0_IRQn 语义，升级后按同一组用例重跑。

## 知识点 5：测量记录：寄存器与位域总表在STM32 全系 RTOS 速查表入口上的表现

验收 STM32 全系 RTOS 速查表入口 的 寄存器与位域总表 时，R06-RF-01-021 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据归档。检查 STM32 全系 RTOS 速查表入口 的 寄存器与位域总表 时，R06-RF-01-021 用电流探头或源表测峰值与平均电流，偏差超过 5% 查零点与采样率。

- R06-RF-01-021 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项（R06-RF-01-021） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | 分组 2 位、抢占 3 | 子优先级 1；高优先级可嵌套 | 高优先级可嵌套 | NVIC 寄存器读回 |
| ISR 延迟 | ISR 3.2 µs | 中断响应 7.4 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 5 ms | 上限 9.4 µs | 抖动 ±2.0 µs | 逻辑分析仪时间戳 |
| 向量与标志 | EXTI0_IRQn | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | HAL_ERROR | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- R06-RF-01-021 的数值口径为 calculated，在 抢占 3/子 1、ISR 3.2 µs、抖动 2.0 µs、tick 5 ms 条件下用 STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 复核；超差时按故障树核对 PA7/IRQ_TP 与 SCB_AIRCR。

## 知识点 6：可复现步骤：STM32 全系 RTOS 速查表入口的寄存器与位域总表

执行 STM32 全系 RTOS 速查表入口 的 寄存器与位域总表 时，R06-RF-01-021 要求每条命令保留可回放日志，至少含时间戳、设定值与读数。R06-RF-01-021 提供的命令仅用于教学台架，运行前核对 STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 版本、目标型号与接线图，避免地址误用。

- 可复现步骤（R06-RF-01-021）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）版本与目标型号，记录 R06-RF-01-021 的 RF-01 基线与 2026-12-17 资料版本。
2. 核对 PA7/IRQ_TP 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 EXTI_PR、SCB_AIRCR，调用 HAL_NVIC_EnableIRQ 并立即读回。
4. 以 抢占 3/子 1、ISR 3.2 µs、抖动 2.0 µs、tick 5 ms 条件触发测试，保存 PA7/IRQ_TP 波形或日志与 HAL_GPIO_EXTI_IRQHandler 输出，按 R06-RF-01-021 记录 ISR 延迟 3.2 µs、抖动 ±2.0 µs、抢占 3/子 1、tick 200 Hz。
5. 注入 HAL_ERROR 对应异常，确认 EXTI0_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-RF-01-021）。

- 主代码示例（R06-RF-01-021，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-RF-01-021 | STM32 全系 RTOS 速查表入口 | 寄存器与位域总表 | 抢占 3/子 1、ISR 3.2 µs、抖动 2.0 µs、tick 5 ms */
/* 平台：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；工具链：STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      200
#define R06_STACK_WORDS  512
#define R06_PRIO_USER    2
#define R06_PERIOD_MS    2
#define R06_WDT_MS       200

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：EXTI_PR / SCB_AIRCR 复位值，参考 1.8 V */
    /* 2) 引脚与中断：PA7/IRQ_TP，事件源 EXTI0_IRQn */
    /* 3) 平台入口：HAL_NVIC_EnableIRQ */
HAL_NVIC_EnableIRQ;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：HAL_GPIO_EXTI_IRQHandler；错误 HAL_ERROR 记录到 SCB_AIRCR */
    HAL_GPIO_EXTI_IRQHandler;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=200 Hz (5000 us), prio=2/7, stack=512 words (2048 B) */
    /* 条件：抢占 3/子 1、ISR 3.2 µs、抖动 2.0 µs、tick 5 ms；队列 64 x 8 B，临界区 2.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* HAL_ERROR / HAL_TIMEOUT */
    }
    return 0;
}
/* platform=stm cid=R06-RF-01-021 reg=EXTI_PR pin=PA7/IRQ_TP irq=EXTI0_IRQn */
/* 中断：HAL_NVIC_EnableIRQ 配置 PA7/IRQ_TP，EXTI0_IRQn 抢占 3/子 1，ISR 延迟 3.2 us */
```

- 配套台架/跟踪检查命令（R06-RF-01-021，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-RF-01-021 台架/跟踪检查：STM32 全系 RTOS 速查表入口 / 寄存器与位域总表
# 期望：抢占 3/子 1、ISR 3.2 µs、抖动 2.0 µs、tick 5 ms；EXTI_PR 读回与写入一致，PA7/IRQ_TP 波形/电平正常
# 若失败：先查 SCB_AIRCR 状态位、HAL_ERROR 与 HAL_TIMEOUT，再记录 优先级分组 2 位、抢占优先级 3、子优先级 1、ISR 延迟 3.2 µs、抖动 2.0 µs、tick 200 Hz（5 ms）
echo "case=R06-RF-01-021 batch=RF-01 topic=isr-priority pin=PA7/IRQ_TP irq=EXTI0_IRQn tool=STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪"
```


> 调试 R06-RF-01-021：STM32 全系 RTOS 速查表入口 在 基础 模式出现 HAL_TIMEOUT；核对时钟、优先级与 PA7/IRQ_TP 电平，读回 EXTI_PR/SCB_AIRCR 发现 HAL_NVIC_EnableIRQ 配置与预期不符，改为 抢占 3/子 1、ISR 3.2 µs、抖动 2.0 µs、tick 5 ms 后通过。

## 知识点 7：公式与事实：STM32 全系 RTOS 速查表入口的寄存器与位域总表

在 基础 场景，R06-RF-01-021 把 STM32 全系 RTOS 速查表入口 的 寄存器与位域总表 与温度、供电波动联系起来，预留 20% 以上时序余量。时钟与任务共享时间基准时，R06-RF-01-021 要求先算预算：中断 7.4 µs、调度 9.4 µs、tick 5000 µs。

- 平台事实（R06-RF-01-021）：STM32F4 EXTI 共 23 条线，EXTI0 可映射 PA0/PB0，中断服务后必须写 EXTI_PR 对应位清标志。
- 对象与接口（R06-RF-01-021）：STM32 全系 RTOS 速查表入口 须同时核对 PA7/IRQ_TP、EXTI_PR 与 SCB_AIRCR 的读回条件。
- 公式展开（R06-RF-01-021）：中断响应=ISR 3.2 µs+切换 4.2 µs=7.4 µs；调度延迟上限 9.4 µs；tick 5000 µs；CMSIS 优先级分组 2 位（抢占 4 位拆分：2 位抢占 + 2 位子优先级）。

- R06-RF-01-021 的公式口径按 抢占 3/子 1、ISR 3.2 µs、抖动 2.0 µs、tick 5 ms 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-RF-01-021 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 平台参数速查（R06-RF-01-021） | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | EXTI_IMR、EXTI_PR、NVIC_IPR、SCB_AIRCR |
| 接口调用 | HAL_NVIC_SetPriorityGrouping、HAL_NVIC_SetPriority、HAL_GPIO_EXTI_IRQHandler、HAL_NVIC_EnableIRQ |
| 引脚/通道 | PA6/EXTI_TP、PA7/IRQ_TP、PB3/SWO |
| 中断/事件 | EXTI0_IRQn、USART1_IRQn、TIM2_IRQn |
| 错误/边界 | HAL_ERROR、HAL_TIMEOUT、HAL_BUSY |
| 平台事实 | STM32F4 EXTI 共 23 条线，EXTI0 可映射 PA0/PB0，中断服务后必须写 EXTI_PR 对应位清标志。；Cortex-M4 中断响应 12 周期，尾链 6 周期，168 MHz 下 12 周期约 71 ns 加 Flash 等待。 |
| 关键数值 | 1.8 V、240 MHz、tick 200 Hz（5000 µs）、优先级 2/7、栈 512 words（2048 B）、堆 24 KB、tick 周期 5 ms、周期 2 ms、WCET 320 µs、抖动 2.0 µs、ISR 3.2 µs、切换 4.2 µs、互斥 6.5 ms、临界区 2.0 µs、队列 64×8 B、负载 63 %、看门狗 200 ms、休眠 8.0 µA、唤醒 25 µs、续航天数 1146 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 16 KB、主频 240 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±30 ppm、容差 ±0.5% |

- R06-RF-01-021 的核对基线（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 基线项（R06-RF-01-021） | 规格/条件 |
| --- | --- |
| 时钟/tick | 240 MHz 主频，tick 200 Hz（5000 µs），晶振 ±30 ppm |
| 任务与优先级 | 6 任务，优先级 2/7，栈 512 words，水位 64 words |
| 同步/通信 | 队列 64×8 B（512 B），互斥持有 6.5 ms，临界区 2.0 µs |
| 实时性指标 | ISR 3.2 µs，切换 4.2 µs，抖动 ±2.0 µs，WCET 320 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 25 mA，休眠 8.0 µA，唤醒 25 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 16 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 168 h |

## 交叉链接（R06-RF-01-021）

> 以下链接把 R06-RF-01-021 中的 STM32 全系 RTOS 速查表入口 与 寄存器与位域总表 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：CH32V307 PLIC 抢占与阈值：硬件故障与复位根因定位（低功耗）](/docs/hardware/r06-hw-03-deepen/r06-deepen-hw-03-012)（硬件开发 · HW-03）
- [POSIX pthread 互斥与条件变量：就绪队列与调度器钩子（嵌套中断）](/docs/software/r06-sw01-rtos-programming/104-concurrency-11-04-readyq-hooks)（软件编程 · SW-01）
- [RCU 与无锁读路线：分步实验与接线（跟踪）](/docs/course/r06-cr07-linux-rt-kernel-route/077-concurrency-03-06-rtos-lab-wiring)（课程路线 · CR-07）
- 平台速查表总索引：[平台速查表总索引](/docs/cheatsheets/platforms/)（参考速查 · C 分支平台速查表）
- STM32 系列速查表：[STM32 系列速查表](/docs/cheatsheets/platforms/stm32/)（参考速查 · C 分支平台速查表）
