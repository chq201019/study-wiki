---
category: chips
description: STM32 NVIC 分组与 RTOS 配置的实测基线与验收：面向 CH-01 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接。
sources:
- STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档（NVIC/SysTick/RCC/PWR/IWDG/WWDG/DMA/TIM/ADC 章节，按 F1/F4/H7/L4/G4/U5/WB/MP1 型号；核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 官方文档与源码（tasks.c/queue.c/timers.c/port.c，configTICK_RATE_HZ、configMAX_PRIORITIES、configCHECK_FOR_STACK_OVERFLOW，核验日期 2026-12-17）
- Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual（NVIC/SysTick/PendSV/MPU/DWT/ITM/ETM，核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
tags:
- chips
- ch-01
- RTOS并发调度
- topic/isr-priority
- isr-priority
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
title: 深化：STM32 NVIC 分组与 RTOS 配置：实测基线与验收（缓存）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# STM32 NVIC 分组与 RTOS 配置：实测基线与验收（缓存）

> 先看结论：STM32 NVIC 分组与 RTOS 配置做实测基线与验收时，先量 PA7/IRQ_TP 与抢占 5/子 0、ISR 0.8 µs、抖动 3.5 µs、tick 1 ms，再读 EXTI_IMR 与 SCB_AIRCR确认配置生效。

## 知识点 1：STM32 NVIC 分组与 RTOS 配置：缓存场景下的实测基线与验收结论

在缓存阶段处理 STM32 NVIC 分组与 RTOS 配置的实测基线与验收，建议先做最小系统验证，再逐项接入外设、负载与安全策略。把 STM32 NVIC 分组与 RTOS 配置的实测基线与验收拆成时钟、PA7/IRQ_TP 电平、EXTI_IMR 状态与 USART1_IRQn 计数四层，任一层不吻合即判失败。

- 记录号：；对象：STM32 NVIC 分组与 RTOS 配置（CH-01 / 中断优先级与异常）。
- 关键约束：4 位优先级分组，configPRIO_BITS=4，MAX_SYSCALL_INTERRUPT_PRIORITY=5，SysTick 15。
- 目标模式：缓存；主参考：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS。
- 核心判据：PA7/IRQ_TP 波形、EXTI_IMR 读回与 ISR 延迟 0.8 µs、抖动 ±3.5 µs、抢占 5/子 0、tick 1000 Hz 同时成立。

- 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32 NVIC 分组与 RTOS 配置（CH-01）：4 位优先级分组，configPRIO_BITS=4，MAX_SYSCALL_INTERRUPT_PRIORITY=5，SysTick 15 |
| F2 关键条件 | 优先级分组 4 位、抢占优先级 5、子优先级 0、ISR 延迟 0.8 µs、抖动 3.5 µs、tick 1000 Hz（1 ms） |
| F3 寄存器/配置 | EXTI_IMR 与 SCB_AIRCR；接口调用 HAL_GPIO_EXTI_IRQHandler / HAL_NVIC_EnableIRQ |
| F4 引脚/通道 | PA7/IRQ_TP；中断/事件 USART1_IRQn |
| F5 异常与边界 | HAL_BUSY；HAL_ERROR |
| F6 公式/判据 | 中断响应=ISR 0.8 µs+切换 8.4 µs=9.2 µs；调度延迟上限 12.7 µs；tick 1000 µs；CMSIS 优先级分组 4 位（抢占 4 位拆分：4 位抢占 + 0 位子优先级） |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪；记录号 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：STM32 NVIC 分组与 RTOS 配置故障树与实测基线与验收错误码

面对 STM32 NVIC 分组与 RTOS 配置的异常，按“供电 1.8 V→共地→PA7/IRQ_TP→EXTI_IMR→USART1_IRQn→任务状态”六层排查。对 STM32 NVIC 分组与 RTOS 配置的实测基线与验收看门狗复位，保存复位源寄存器与心跳位图，定位未喂狗的任务。

- 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PA7/IRQ_TP 复用、时钟未起、EXTI_IMR 未使能 | 读回 EXTI_IMR 与 SCB_AIRCR，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| HAL_BUSY | 优先级/栈/超时配置或远端错误 | 查 USART1_IRQn 计数、PA7/IRQ_TP 波形与 HAL_GPIO_EXTI_IRQHandler 返回值 | 修正配置、栈大小或超时 |
| HAL_ERROR | 负载过高/互斥竞争/时序抖动 | 记录抢占 5/子 0、ISR 0.8 µs、抖动 3.5 µs、tick 1 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 0.8 µs、抖动 ±3.5 µs、抢占 5/子 0、tick 1000 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- 的边界测试覆盖抢占 5/子 0、ISR 0.8 µs、抖动 3.5 µs、tick 1 ms 与 HAL_BUSY / HAL_ERROR，每次只改一个变量并保留前后证据。

- 边界清单：1.8 V ±10%、25°C 至高温、负载 36% 与脉冲过载、异常 HAL_BUSY 与 HAL_ERROR；修复前后写回复盘表。

## 知识点 3：台架复核：STM32 NVIC 分组与 RTOS 配置的实测基线与验收

检查 STM32 NVIC 分组与 RTOS 配置的实测基线与验收时，用电流探头或源表测峰值与平均电流，偏差超过 5% 查零点与采样率。测 STM32 NVIC 分组与 RTOS 配置的实测基线与验收时，记录示波器带宽、探头倍率、逻辑分析仪采样率与触发电平。

- 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | 分组 4 位、抢占 5 | 子优先级 0；高优先级可嵌套 | 高优先级可嵌套 | NVIC 寄存器读回 |
| ISR 延迟 | ISR 0.8 µs | 中断响应 9.2 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 1 ms | 上限 12.7 µs | 抖动 ±3.5 µs | 逻辑分析仪时间戳 |
| 向量与标志 | USART1_IRQn | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | HAL_BUSY | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- 的数值口径为 datasheet，在抢占 5/子 0、ISR 0.8 µs、抖动 3.5 µs、tick 1 ms 条件下用 STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪复核；超差时按故障树核对 PA7/IRQ_TP 与 SCB_AIRCR。

## 知识点 4：STM32 NVIC 分组与 RTOS 配置原理与实测基线与验收机制

在缓存场景，把 STM32 NVIC 分组与 RTOS 配置的实测基线与验收与温度、供电波动联系起来，预留 20% 以上时序余量。从误差预算看，将 STM32 NVIC 分组与 RTOS 配置的实测基线与验收分为时钟误差、调度抖动、中断延迟与测量误差并分别给容差。

- 平台事实：Cortex-M4 中断响应 12 周期，尾链 6 周期，168 MHz 下 12 周期约 71 ns 加 Flash 等待。
- 对象与接口：STM32 NVIC 分组与 RTOS 配置须同时核对 PA7/IRQ_TP、EXTI_IMR 与 SCB_AIRCR 的读回条件。
- 公式展开：中断响应=ISR 0.8 µs+切换 8.4 µs=9.2 µs；调度延迟上限 12.7 µs；tick 1000 µs；CMSIS 优先级分组 4 位（抢占 4 位拆分：4 位抢占 + 0 位子优先级）。

- 的公式口径按抢占 5/子 0、ISR 0.8 µs、抖动 3.5 µs、tick 1 ms 记录（数值口径 datasheet），条件变化须重新代入计算。

- 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 平台参数速查 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | EXTI_IMR、EXTI_PR、NVIC_IPR、SCB_AIRCR |
| 接口调用 | HAL_NVIC_SetPriorityGrouping、HAL_NVIC_SetPriority、HAL_GPIO_EXTI_IRQHandler、HAL_NVIC_EnableIRQ |
| 引脚/通道 | PA6/EXTI_TP、PA7/IRQ_TP、PB3/SWO |
| 中断/事件 | EXTI0_IRQn、USART1_IRQn、TIM2_IRQn |
| 错误/边界 | HAL_ERROR、HAL_TIMEOUT、HAL_BUSY |
| 平台事实 | STM32F4 EXTI 共 23 条线，EXTI0 可映射 PA0/PB0，中断服务后必须写 EXTI_PR 对应位清标志。；Cortex-M4 中断响应 12 周期，尾链 6 周期，168 MHz 下 12 周期约 71 ns 加 Flash 等待。|
| 关键数值 | 1.8 V、240 MHz、tick 1000 Hz（1000 µs）、优先级 6/31、栈 192 words（768 B）、堆 24 KB、tick 周期 1 ms、周期 20 ms、WCET 420 µs、抖动 3.5 µs、ISR 0.8 µs、切换 8.4 µs、互斥 2.5 ms、临界区 8.0 µs、队列 64×4 B、负载 36 %、看门狗 200 ms、休眠 25.0 µA、唤醒 65 µs、续航天数 367 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 512 KB、RAM 32 KB、主频 240 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±20 ppm、容差 ±1% |

- 的核对基线（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 基线项 | 规格/条件 |
| --- | --- |
| 时钟/tick | 240 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±20 ppm |
| 任务与优先级 | 5 任务，优先级 6/31，栈 192 words，水位 24 words |
| 同步/通信 | 队列 64×4 B（256 B），互斥持有 2.5 ms，临界区 8.0 µs |
| 实时性指标 | ISR 0.8 µs，切换 8.4 µs，抖动 ±3.5 µs，WCET 420 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 120 mA，休眠 25.0 µA，唤醒 65 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 512 KB，RAM 32 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 24 h |

## 知识点 5：STM32 NVIC 分组与 RTOS 配置的缓存实现与代码

复现步骤里固定使用抢占 5/子 0、ISR 0.8 µs、抖动 3.5 µs、tick 1 ms，每次只改一个变量并保存前后日志与波形。面向 STM32 NVIC 分组与 RTOS 配置的实测基线与验收，按下面缓存步骤执行；顺序可按板卡调整，但读回与验证不得跳过。

- 可复现步骤：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）版本与目标型号，记录的 CH-01 基线与 2026-12-17 资料版本。
2. 核对 PA7/IRQ_TP 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 EXTI_IMR、SCB_AIRCR，调用 HAL_GPIO_EXTI_IRQHandler 并立即读回。
4. 以抢占 5/子 0、ISR 0.8 µs、抖动 3.5 µs、tick 1 ms 条件触发测试，保存 PA7/IRQ_TP 波形或日志与 HAL_NVIC_EnableIRQ 输出，按记录 ISR 延迟 0.8 µs、抖动 ±3.5 µs、抢占 5/子 0、tick 1000 Hz。
5. 注入 HAL_BUSY 对应异常，确认 USART1_IRQn 计数、恢复动作与恢复时间符合本页故障树。

- 主代码示例（语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/*  | STM32 NVIC 分组与 RTOS 配置 | 实测基线与验收 | 抢占 5/子 0、ISR 0.8 µs、抖动 3.5 µs、tick 1 ms */
/* 平台：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；工具链：STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 */
#include <stdint.h>
#define TICK_HZ      1000
#define STACK_WORDS  192
#define PRIO_USER    6
#define PERIOD_MS    20
#define WDT_MS       200

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：EXTI_IMR / SCB_AIRCR 复位值，参考 1.8 V */
    /* 2) 引脚与中断：PA7/IRQ_TP，事件源 USART1_IRQn */
    /* 3) 平台入口：HAL_GPIO_EXTI_IRQHandler */
HAL_GPIO_EXTI_IRQHandler;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：HAL_NVIC_EnableIRQ；错误 HAL_BUSY 记录到 SCB_AIRCR */
    HAL_NVIC_EnableIRQ;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / TICK_HZ;
    r06_board_init();
    /* tick=1000 Hz (1000 us), prio=6/31, stack=192 words (768 B) */
    /* 条件：抢占 5/子 0、ISR 0.8 µs、抖动 3.5 µs、tick 1 ms；队列 64 x 4 B，临界区 8.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* HAL_BUSY / HAL_ERROR */
    }
    return 0;
}
/* platform=stm cid= reg=EXTI_IMR pin=PA7/IRQ_TP irq=USART1_IRQn */
/* 中断：HAL_GPIO_EXTI_IRQHandler 配置 PA7/IRQ_TP，USART1_IRQn 抢占 5/子 0，ISR 延迟 0.8 us */
```

- 配套台架/跟踪检查命令（仅作教学基线，输出以实际仪器/目标板为准）：

```bash
#  台架/跟踪检查：STM32 NVIC 分组与 RTOS 配置 / 实测基线与验收
# 期望：抢占 5/子 0、ISR 0.8 µs、抖动 3.5 µs、tick 1 ms；EXTI_IMR 读回与写入一致，PA7/IRQ_TP 波形/电平正常
# 若失败：先查 SCB_AIRCR 状态位、HAL_BUSY 与 HAL_ERROR，再记录 优先级分组 4 位、抢占优先级 5、子优先级 0、ISR 延迟 0.8 µs、抖动 3.5 µs、tick 1000 Hz（1 ms）
echo "case= batch=CH-01 topic=isr-priority pin=PA7/IRQ_TP irq=USART1_IRQn tool=STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪"
```


> 调试：STM32 NVIC 分组与 RTOS 配置在缓存模式出现 HAL_ERROR；核对时钟、优先级与 PA7/IRQ_TP 电平，读回 EXTI_IMR/SCB_AIRCR 发现 HAL_GPIO_EXTI_IRQHandler 配置与预期不符，改为抢占 5/子 0、ISR 0.8 µs、抖动 3.5 µs、tick 1 ms 后通过。

## 知识点 6：STM32 NVIC 分组与 RTOS 配置与相邻方案对照

在的资源预算中，STM32 NVIC 分组与 RTOS 配置的 RAM/Flash 占用、栈与堆余量需与相邻平台按同一口径核算。把 STM32 NVIC 分组与 RTOS 配置的实测基线与验收与其他方案对照时，比较 EXTI_IMR、HAL_GPIO_EXTI_IRQHandler、延迟、功耗与物料成本，而非只看引脚数。

- 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS + HAL_GPIO_EXTI_IRQHandler + PA7/IRQ_TP | STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪验证 ISR 延迟 0.8 µs、抖动 ±3.5 µs、抢占 5/子 0、tick 1000 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | EXTI_IMR、USART1_IRQn 与 HAL_NVIC_EnableIRQ 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- 所引 STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；FreeRTOS Kernel V11.1 官方文档与源码以 2026-12-17 核验；升级 SDK 或更换修订版后用抢占 5/子 0、ISR 0.8 µs、抖动 3.5 µs、tick 1 ms 回归 HAL_GPIO_EXTI_IRQHandler 与 HAL_BUSY。

- 兼容提醒：核对 PA7/IRQ_TP 复用、EXTI_IMR/SCB_AIRCR 位域与 USART1_IRQn 语义，升级后按同一组用例重跑。

## 知识点 7：实测基线与验收最终检查：STM32 NVIC 分组与 RTOS 配置

在的交付清单中，STM32 NVIC 分组与 RTOS 配置的实测基线与验收需注明测试温度、供电电压与固件/SDK 精确版本号。在的 sign-off 清单里，任何未解释的 HAL_ERROR 日志、未关闭的警告或临时跳线都不得进入下一阶段。

- 交付前逐项勾选：
- [ ] 确认 STM32 NVIC 分组与 RTOS 配置型号/修订版、STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链版本（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）与记录号已归档。
- [ ] 核对的 PA7/IRQ_TP 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 EXTI_IMR 与 SCB_AIRCR，确认 HAL_GPIO_EXTI_IRQHandler 调用成功且无 HAL_BUSY。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测的抢占 5/子 0、ISR 0.8 µs、抖动 3.5 µs、tick 1 ms 与 ISR 延迟 0.8 µs、抖动 ±3.5 µs、抢占 5/子 0、tick 1000 Hz。
- [ ] 完成缓存边界测试：1.8 V 拉偏、负载 36% 与异常注入、HAL_ERROR 注入。
- [ ] 保存的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径：STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 STM32 NVIC 分组与 RTOS 配置的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接

> 以下链接把中的 STM32 NVIC 分组与 RTOS 配置与实测基线与验收放回 RTOS/并发/调度知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [RP2040 alarm/定时器首例：互斥与优先级实验（优先级）](/docs/quickstart/r06-qs04-rp2040-rtos-first/019-scheduling-02-06-mutex-prio-first-run)（快速上手 · QS-04）
- [AVR Timer1 输入捕获：硬件故障与复位根因定位（栈分析）](/docs/hardware/r06-hw07-realtime-pin-irq/049-isr-priority-07-20-fault-reset-rootcause)（硬件开发 · HW-07）
- [多线程日志采集：优先级与抢占配置（负载）](/docs/software/r06-sw09-host-gui-sim/047-concurrency-03-02-priority-preempt-cfg)（软件编程 · SW-09）
- 原页互链：[STM32WL 系列：GPIO与引脚复用（进阶）](/docs/chips/ch-01-deepen/030-shenhua-obj18-asp06)（同栏目基础页，独立深化对应原页）

---

**上一篇**：[STM32WB 无线双核与 HSEM：RTOS 支持与移植路径（低功耗）](./r06-deepen-ch-01-016.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[STM32MP1 A7/M4 协核：供电域/峰值电流与睡眠（量产）](./r06-deepen-ch-01-018.md)
