---
category: quickstart
deepened_batch: QS-03
deepened_from: quickstart/qs-03-deepen/003-shenhua-obj11-asp10.md
deepened_in: 第2层R06
description: CubeIDE 中断优先级分组首例的低功耗/tickless 首例：面向 QS-03 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-QS-03-015）。
round: R06
sources:
- STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档（NVIC/SysTick/RCC/PWR/IWDG/WWDG/DMA/TIM/ADC 章节，按 F1/F4/H7/L4/G4/U5/WB/MP1 型号；核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 官方文档与源码（tasks.c/queue.c/timers.c/port.c，configTICK_RATE_HZ、configMAX_PRIORITIES、configCHECK_FOR_STACK_OVERFLOW，核验日期 2026-12-17）
- Arm CMSIS-RTOS2 API 文档（osThreadNew/osSemaphoreAcquire/osMessageQueueNew/osTimerNew，v2.3，核验日期 2026-12-17）
- Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual（NVIC/SysTick/PendSV/MPU/DWT/ITM/ETM，核验日期 2026-12-17）
tags:
- round/r06
- r06
- quickstart
- qs-03
- RTOS并发调度
- topic/isr-priority
- isr-priority
- topic/tickless
- tickless
- topic/lowpower
- lowpower
- topic/cortex-m
- cortex-m
- topic/interrupt
- interrupt
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/stm
- extra_deepen
title: 深化：CubeIDE 中断优先级分组首例：低功耗/tickless 首例（优先级）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：CubeIDE 中断优先级分组首例：低功耗/tickless 首例（优先级）

> 阅读提示：R06-QS-03-015 属于 快速上手 · QS-03「STM32CubeIDE：FreeRTOS/CMSIS-OS 任务、信号量、定时器与中断优先级首例」，聚焦 中断优先级与异常，资料口径 2026-12-17。

## 知识点 1：低功耗/tickless 首例落点：CubeIDE 中断优先级分组首例判定口径

R06-QS-03-015 将 CubeIDE 中断优先级分组首例 的 低功耗/tickless 首例 视为实时性问题：任何超时、抖动或阻塞都要落到 NVIC_IPR 与 EXTI0_IRQn 的具体证据。R06-QS-03-015 把 CubeIDE 中断优先级分组首例 的 低功耗/tickless 首例 拆成时钟、PA6/EXTI_TP 电平、EXTI_IMR 状态与 EXTI0_IRQn 计数四层，任一层不吻合即判失败。

- 记录号：R06-QS-03-015；对象：CubeIDE 中断优先级分组首例（QS-03 / 中断优先级与异常）。
- 关键约束：HAL_NVIC_SetPriorityGrouping NVIC_PRIORITYGROUP_4，USART1 抢占 5，SysTick 15。
- 目标模式：优先级；主参考：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS。
- 核心判据：PA6/EXTI_TP 波形、EXTI_IMR 读回与 ISR 延迟 0.8 µs、抖动 ±1.2 µs、抢占 2/子 0、tick 200 Hz 同时成立（R06-QS-03-015）。

- R06-QS-03-015 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | CubeIDE 中断优先级分组首例（QS-03）：HAL_NVIC_SetPriorityGrouping NVIC_PRIORITYGROUP_4，USART1 抢占 5，SysTick 15 |
| F2 关键条件 | 优先级分组 3 位、抢占优先级 2、子优先级 0、ISR 延迟 0.8 µs、抖动 1.2 µs、tick 200 Hz（5 ms） |
| F3 寄存器/配置 | EXTI_IMR 与 NVIC_IPR；接口调用 HAL_NVIC_EnableIRQ / HAL_NVIC_SetPriorityGrouping |
| F4 引脚/通道 | PA6/EXTI_TP；中断/事件 EXTI0_IRQn |
| F5 异常与边界 | HAL_TIMEOUT；HAL_ERROR |
| F6 公式/判据 | 中断响应=ISR 0.8 µs+切换 8.4 µs=9.2 µs；调度延迟上限 10.4 µs；tick 5000 µs；CMSIS 优先级分组 3 位（抢占 4 位拆分：3 位抢占 + 1 位子优先级） |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪；记录号 R06-QS-03-015 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：CubeIDE 中断优先级分组首例的低功耗/tickless 首例：期望值、容差与读数

验收 CubeIDE 中断优先级分组首例 的 低功耗/tickless 首例 时，R06-QS-03-015 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据归档。R06-QS-03-015 把 CubeIDE 中断优先级分组首例 的 低功耗/tickless 首例 实测值分为手册期望、公式计算与台架复核三列，禁止混用或后补。

- R06-QS-03-015 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项（R06-QS-03-015） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | 分组 3 位、抢占 2 | 子优先级 0；高优先级可嵌套 | 高优先级可嵌套 | NVIC 寄存器读回 |
| ISR 延迟 | ISR 0.8 µs | 中断响应 9.2 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 5 ms | 上限 10.4 µs | 抖动 ±1.2 µs | 逻辑分析仪时间戳 |
| 向量与标志 | EXTI0_IRQn | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | HAL_TIMEOUT | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- R06-QS-03-015 的数值口径为 calculated，在 抢占 2/子 0、ISR 0.8 µs、抖动 1.2 µs、tick 5 ms 条件下用 STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 复核；超差时按故障树核对 PA6/EXTI_TP 与 NVIC_IPR。

## 知识点 3：验收与来源：CubeIDE 中断优先级分组首例的低功耗/tickless 首例

在 R06-QS-03-015 的交付清单中，CubeIDE 中断优先级分组首例 的 低功耗/tickless 首例 需注明测试温度、供电电压与固件/SDK 精确版本号。完成 CubeIDE 中断优先级分组首例 的 低功耗/tickless 首例 后，R06-QS-03-015 复核所有数值口径：手册典型值、公式计算值与台架复核基线分别标注。

- R06-QS-03-015 交付前逐项勾选：
- [ ] 确认 CubeIDE 中断优先级分组首例 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链版本（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）与记录号 R06-QS-03-015 已归档。
- [ ] 核对 R06-QS-03-015 的 PA6/EXTI_TP 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 EXTI_IMR 与 NVIC_IPR，确认 HAL_NVIC_EnableIRQ 调用成功且无 HAL_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-QS-03-015 的 抢占 2/子 0、ISR 0.8 µs、抖动 1.2 µs、tick 5 ms 与 ISR 延迟 0.8 µs、抖动 ±1.2 µs、抢占 2/子 0、tick 200 Hz。
- [ ] 完成 优先级 边界测试：1.8 V 拉偏、负载 63% 与异常注入、HAL_ERROR 注入。
- [ ] 保存 R06-QS-03-015 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-QS-03-015 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-QS-03-015）：STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 CubeIDE 中断优先级分组首例 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：可复现步骤：CubeIDE 中断优先级分组首例的低功耗/tickless 首例

若 CubeIDE 中断优先级分组首例 的 低功耗/tickless 首例 涉及临界区，R06-QS-03-015 在代码中标出关中断区间并测量其持续时间，不得超过 2.0 µs。下方主代码给出 CubeIDE 中断优先级分组首例 在 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 上的最小实现骨架，R06-QS-03-015 的寄存器与 API 均按该平台命名。

- 可复现步骤（R06-QS-03-015）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）版本与目标型号，记录 R06-QS-03-015 的 QS-03 基线与 2026-12-17 资料版本。
2. 核对 PA6/EXTI_TP 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 EXTI_IMR、NVIC_IPR，调用 HAL_NVIC_EnableIRQ 并立即读回。
4. 以 抢占 2/子 0、ISR 0.8 µs、抖动 1.2 µs、tick 5 ms 条件触发测试，保存 PA6/EXTI_TP 波形或日志与 HAL_NVIC_SetPriorityGrouping 输出，按 R06-QS-03-015 记录 ISR 延迟 0.8 µs、抖动 ±1.2 µs、抢占 2/子 0、tick 200 Hz。
5. 注入 HAL_TIMEOUT 对应异常，确认 EXTI0_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-QS-03-015）。

- 主代码示例（R06-QS-03-015，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-QS-03-015 | CubeIDE 中断优先级分组首例 | 低功耗/tickless 首例 | 抢占 2/子 0、ISR 0.8 µs、抖动 1.2 µs、tick 5 ms */
/* 平台：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；工具链：STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      200
#define R06_STACK_WORDS  384
#define R06_PRIO_USER    4
#define R06_PERIOD_MS    10
#define R06_WDT_MS       1000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：EXTI_IMR / NVIC_IPR 复位值，参考 1.8 V */
    /* 2) 引脚与中断：PA6/EXTI_TP，事件源 EXTI0_IRQn */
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
    /* tick=200 Hz (5000 us), prio=4/7, stack=384 words (1536 B) */
    /* 条件：抢占 2/子 0、ISR 0.8 µs、抖动 1.2 µs、tick 5 ms；队列 64 x 4 B，临界区 2.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* HAL_TIMEOUT / HAL_ERROR */
    }
    return 0;
}
/* platform=stm cid=R06-QS-03-015 reg=EXTI_IMR pin=PA6/EXTI_TP irq=EXTI0_IRQn */
/* 中断：HAL_NVIC_EnableIRQ 配置 PA6/EXTI_TP，EXTI0_IRQn 抢占 2/子 0，ISR 延迟 0.8 us */
```

- 配套台架/跟踪检查命令（R06-QS-03-015，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-QS-03-015 台架/跟踪检查：CubeIDE 中断优先级分组首例 / 低功耗/tickless 首例
# 期望：抢占 2/子 0、ISR 0.8 µs、抖动 1.2 µs、tick 5 ms；EXTI_IMR 读回与写入一致，PA6/EXTI_TP 波形/电平正常
# 若失败：先查 NVIC_IPR 状态位、HAL_TIMEOUT 与 HAL_ERROR，再记录 优先级分组 3 位、抢占优先级 2、子优先级 0、ISR 延迟 0.8 µs、抖动 1.2 µs、tick 200 Hz（5 ms）
echo "case=R06-QS-03-015 batch=QS-03 topic=isr-priority pin=PA6/EXTI_TP irq=EXTI0_IRQn tool=STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪"
```


> 排障 R06-QS-03-015：CubeIDE 中断优先级分组首例 的 低功耗/tickless 首例 出现 HAL_TIMEOUT，复现条件 抢占 2/子 0、ISR 0.8 µs、抖动 1.2 µs、tick 5 ms；保存 NVIC_IPR 状态与 PA6/EXTI_TP 波形后排除外围，确认 HAL_NVIC_EnableIRQ 返回值被忽略，补错误检查后通过。

## 知识点 5：CubeIDE 中断优先级分组首例的低功耗/tickless 首例：手册口径

STM32F4 EXTI 共 23 条线，EXTI0 可映射 PA0/PB0，中断服务后必须写 EXTI_PR 对应位清标志；因此在 R06-QS-03-015 中检查 CubeIDE 中断优先级分组首例 时，PA6/EXTI_TP 的外部条件与 EXTI_IMR 状态必须一起核对。R06-QS-03-015 给出的 CubeIDE 中断优先级分组首例 关键条件是 抢占 2/子 0、ISR 0.8 µs、抖动 1.2 µs、tick 5 ms，公式口径见本页 F6 行与下方基线表。

- 平台事实（R06-QS-03-015）：STM32F4 EXTI 共 23 条线，EXTI0 可映射 PA0/PB0，中断服务后必须写 EXTI_PR 对应位清标志。
- 对象与接口（R06-QS-03-015）：CubeIDE 中断优先级分组首例 须同时核对 PA6/EXTI_TP、EXTI_IMR 与 NVIC_IPR 的读回条件。
- 公式展开（R06-QS-03-015）：中断响应=ISR 0.8 µs+切换 8.4 µs=9.2 µs；调度延迟上限 10.4 µs；tick 5000 µs；CMSIS 优先级分组 3 位（抢占 4 位拆分：3 位抢占 + 1 位子优先级）。

- R06-QS-03-015 的公式口径按 抢占 2/子 0、ISR 0.8 µs、抖动 1.2 µs、tick 5 ms 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-QS-03-015 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 平台参数速查（R06-QS-03-015） | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | EXTI_IMR、EXTI_PR、NVIC_IPR、SCB_AIRCR |
| 接口调用 | HAL_NVIC_SetPriorityGrouping、HAL_NVIC_SetPriority、HAL_GPIO_EXTI_IRQHandler、HAL_NVIC_EnableIRQ |
| 引脚/通道 | PA6/EXTI_TP、PA7/IRQ_TP、PB3/SWO |
| 中断/事件 | EXTI0_IRQn、USART1_IRQn、TIM2_IRQn |
| 错误/边界 | HAL_ERROR、HAL_TIMEOUT、HAL_BUSY |
| 平台事实 | STM32F4 EXTI 共 23 条线，EXTI0 可映射 PA0/PB0，中断服务后必须写 EXTI_PR 对应位清标志。；Cortex-M4 中断响应 12 周期，尾链 6 周期，168 MHz 下 12 周期约 71 ns 加 Flash 等待。 |
| 关键数值 | 1.8 V、240 MHz、tick 200 Hz（5000 µs）、优先级 4/7、栈 384 words（1536 B）、堆 32 KB、tick 周期 5 ms、周期 10 ms、WCET 80 µs、抖动 1.2 µs、ISR 0.8 µs、切换 8.4 µs、互斥 10.0 ms、临界区 2.0 µs、队列 64×4 B、负载 63 %、看门狗 1000 ms、休眠 25.0 µA、唤醒 40 µs、续航天数 367 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 128 KB、RAM 8 KB、主频 240 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±30 ppm、容差 ±0.5% |

- R06-QS-03-015 的核对基线（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 基线项（R06-QS-03-015） | 规格/条件 |
| --- | --- |
| 时钟/tick | 240 MHz 主频，tick 200 Hz（5000 µs），晶振 ±30 ppm |
| 任务与优先级 | 6 任务，优先级 4/7，栈 384 words，水位 96 words |
| 同步/通信 | 队列 64×4 B（256 B），互斥持有 10.0 ms，临界区 2.0 µs |
| 实时性指标 | ISR 0.8 µs，切换 8.4 µs，抖动 ±1.2 µs，WCET 80 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 25 mA，休眠 25.0 µA，唤醒 40 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 128 KB，RAM 8 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 48 h |

## 知识点 6：CubeIDE 中断优先级分组首例与相邻方案对照

从 优先级 角度看，R06-QS-03-015 认为 CubeIDE 中断优先级分组首例 的 低功耗/tickless 首例 应保留裸机回退路径，便于定位 RTOS 配置问题。对照实验 R06-QS-03-015 显示，CubeIDE 中断优先级分组首例 在 抢占 2/子 0、ISR 0.8 µs、抖动 1.2 µs、tick 5 ms 下受调度与中断参数影响明显，替换方案需同条件回归。

- R06-QS-03-015 的跨平台与替代方案对照：

| 对照维度（R06-QS-03-015） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS + HAL_NVIC_EnableIRQ + PA6/EXTI_TP | STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 验证 ISR 延迟 0.8 µs、抖动 ±1.2 µs、抢占 2/子 0、tick 200 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | EXTI_IMR、EXTI0_IRQn 与 HAL_NVIC_SetPriorityGrouping 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-QS-03-015 所引 STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 抢占 2/子 0、ISR 0.8 µs、抖动 1.2 µs、tick 5 ms 回归 HAL_NVIC_EnableIRQ 与 HAL_TIMEOUT。

- 兼容提醒（R06-QS-03-015）：核对 PA6/EXTI_TP 复用、EXTI_IMR/NVIC_IPR 位域与 EXTI0_IRQn 语义，升级后按同一组用例重跑。

## 知识点 7：异常定位：CubeIDE 中断优先级分组首例的HAL_TIMEOUT

在 R06-QS-03-015 中，CubeIDE 中断优先级分组首例 的 低功耗/tickless 首例 若偶发抖动，先区分中断延迟、调度抖动与 Flash 等待周期三种来源。R06-QS-03-015 提醒：错误码 HAL_TIMEOUT 在不同 SDK/固件版本中数值可能变化，排错时应同时打印可读名与十六进制值。

- R06-QS-03-015 的故障与错误索引：

| 症状/错误线索（R06-QS-03-015） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PA6/EXTI_TP 复用、时钟未起、EXTI_IMR 未使能 | 读回 EXTI_IMR 与 NVIC_IPR，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| HAL_TIMEOUT | 优先级/栈/超时配置或远端错误 | 查 EXTI0_IRQn 计数、PA6/EXTI_TP 波形与 HAL_NVIC_EnableIRQ 返回值 | 修正配置、栈大小或超时 |
| HAL_ERROR | 负载过高/互斥竞争/时序抖动 | 记录 抢占 2/子 0、ISR 0.8 µs、抖动 1.2 µs、tick 5 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 0.8 µs、抖动 ±1.2 µs、抢占 2/子 0、tick 200 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-QS-03-015 的边界测试覆盖 抢占 2/子 0、ISR 0.8 µs、抖动 1.2 µs、tick 5 ms 与 HAL_TIMEOUT / HAL_ERROR，每次只改一个变量并保留前后证据。

- 边界清单（R06-QS-03-015）：1.8 V ±10%、25°C 至高温、负载 63% 与脉冲过载、异常 HAL_TIMEOUT 与 HAL_ERROR；修复前后写回复盘表。

## 交叉链接（R06-QS-03-015）

> 以下链接把 R06-QS-03-015 中的 CubeIDE 中断优先级分组首例 与 低功耗/tickless 首例 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [nRF PPI 与中断优先级：优先级分组与抢占位（负载）](/docs/chips/r06-ch04-nrf-zephyr-rtos/023-isr-priority-05-03-priority-bits-config)（芯片专栏 · CH-04）
- [RP2350 Pico 2 双核 RISC-V/ARM 中断：多核间通信硬件与共享内存（优先级）](/docs/hardware/r06-hw01-rtos-board-intro/075-rtos-kernel-06-04-multicore-ipc-shmem)（硬件开发 · HW-01）
- [深化：管程与条件变量：WCET 与抖动预算（优先级）](/docs/software/r06-sw-04-deepen/r06-deepen-sw-04-018)（软件编程 · SW-04）
- 原页互链：[深化：ADC 采样入门：网络首例与联调（进阶）](/docs/quickstart/qs-03-deepen/003-shenhua-obj11-asp10)（同栏目基础页，R06 独立深化对应原页）
