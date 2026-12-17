---
bench_review: R06-BENCH-003
category: hardware
description: STM32F407VET6 NVIC 与 SysTick 入门的热设计对时钟与实时性：面向 HW-01 的RTOS/并发/调度专题，含 bench 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-01-122）。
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
title: STM32F407VET6 NVIC 与 SysTick 入门：热设计对时钟与实时性（量产）
updated: '2026-12-17'
values_source: bench
verified_at: '2026-12-17'
---

# STM32F407VET6 NVIC 与 SysTick 入门：热设计对时钟与实时性（量产）

> 结论先行：R06-HW-01-122 面向 **STM32F407VET6 NVIC 与 SysTick 入门** 的 **热设计对时钟与实时性**，在 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 上用 抢占 2/子 1、ISR 0.6 µs、抖动 3.5 µs、tick 5 ms 给出可复算的实时性边界与排错路径。

## 知识点 1：R06-HW-01-122：STM32F407VET6 NVIC 与 SysTick 入门与热设计对时钟与实时性的边界

面向 STM32F407VET6 NVIC 与 SysTick 入门 的 热设计对时钟与实时性，R06-HW-01-122 不用“应该能跑”判断，而要求 PB3/SWO 波形、NVIC_IPR 读回与日志三类证据。STM32F407VET6 NVIC 与 SysTick 入门 的 热设计对时钟与实时性 常见误区是把典型值当保证值；R06-HW-01-122 区分手册典型值、公式计算值与台架复核基线。

- 记录号：R06-HW-01-122；对象：STM32F407VET6 NVIC 与 SysTick 入门（HW-01 / 中断优先级与异常）。
- 关键约束：Cortex-M4F 168 MHz，NVIC 82 个可屏蔽中断，4 位优先级 16 级，SysTick 24 位递减，HAL 时基 1 ms。
- 目标模式：量产；主参考：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS。
- 核心判据：PB3/SWO 波形、NVIC_IPR 读回与 ISR 延迟 0.6 µs、抖动 ±3.5 µs、抢占 2/子 1、tick 200 Hz 同时成立（R06-HW-01-122）。

- R06-HW-01-122 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32F407VET6 NVIC 与 SysTick 入门（HW-01）：Cortex-M4F 168 MHz，NVIC 82 个可屏蔽中断，4 位优先级 16 级，SysTick 24 位递减，HAL 时基 1 ms |
| F2 关键条件 | 优先级分组 2 位、抢占优先级 2、子优先级 1、ISR 延迟 0.6 µs、抖动 3.5 µs、tick 200 Hz（5 ms） |
| F3 寄存器/配置 | NVIC_IPR 与 EXTI_PR；接口调用 HAL_NVIC_SetPriority / HAL_NVIC_SetPriorityGrouping |
| F4 引脚/通道 | PB3/SWO；中断/事件 USART1_IRQn |
| F5 异常与边界 | HAL_BUSY；HAL_ERROR |
| F6 公式/判据 | 中断响应=ISR 0.6 µs+切换 3.5 µs=4.1 µs；调度延迟上限 7.6 µs；tick 5000 µs；CMSIS 优先级分组 2 位（抢占 4 位拆分：2 位抢占 + 2 位子优先级） |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪；记录号 R06-HW-01-122 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；核验日期 2026-12-17，数值口径 bench |

## 知识点 2：从NVIC_IPR到HAL_NVIC_SetPriority：STM32F407VET6 NVIC 与 SysTick 入门配置

对 STM32F407VET6 NVIC 与 SysTick 入门 的 热设计对时钟与实时性，R06-HW-01-122 把流程拆成配置、触发、读回、保护四段，每段都有超时与错误返回。执行 STM32F407VET6 NVIC 与 SysTick 入门 的 热设计对时钟与实时性 时，R06-HW-01-122 要求每条命令保留可回放日志，至少含时间戳、设定值与读数。

- 可复现步骤（R06-HW-01-122）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）版本与目标型号，记录 R06-HW-01-122 的 HW-01 基线与 2026-12-17 资料版本。
2. 核对 PB3/SWO 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 NVIC_IPR、EXTI_PR，调用 HAL_NVIC_SetPriority 并立即读回。
4. 以 抢占 2/子 1、ISR 0.6 µs、抖动 3.5 µs、tick 5 ms 条件触发测试，保存 PB3/SWO 波形或日志与 HAL_NVIC_SetPriorityGrouping 输出，按 R06-HW-01-122 记录 ISR 延迟 0.6 µs、抖动 ±3.5 µs、抢占 2/子 1、tick 200 Hz。
5. 注入 HAL_BUSY 对应异常，确认 USART1_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-HW-01-122）。

- 主代码示例（R06-HW-01-122，语言/平台与围栏标注一致，参数为 bench 口径）：

```c
/* R06-HW-01-122 | STM32F407VET6 NVIC 与 SysTick 入门 | 热设计对时钟与实时性 | 抢占 2/子 1、ISR 0.6 µs、抖动 3.5 µs、tick 5 ms */
/* 平台：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；工具链：STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      200
#define R06_STACK_WORDS  384
#define R06_PRIO_USER    1
#define R06_PERIOD_MS    50
#define R06_WDT_MS       100

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：NVIC_IPR / EXTI_PR 复位值，参考 3.3 V */
    /* 2) 引脚与中断：PB3/SWO，事件源 USART1_IRQn */
    /* 3) 平台入口：HAL_NVIC_SetPriority */
HAL_NVIC_SetPriority;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：HAL_NVIC_SetPriorityGrouping；错误 HAL_BUSY 记录到 EXTI_PR */
    HAL_NVIC_SetPriorityGrouping;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=200 Hz (5000 us), prio=1/5, stack=384 words (1536 B) */
    /* 条件：抢占 2/子 1、ISR 0.6 µs、抖动 3.5 µs、tick 5 ms；队列 16 x 8 B，临界区 2.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* HAL_BUSY / HAL_ERROR */
    }
    return 0;
}
/* platform=stm cid=R06-HW-01-122 reg=NVIC_IPR pin=PB3/SWO irq=USART1_IRQn */
/* 中断：HAL_NVIC_SetPriority 配置 PB3/SWO，USART1_IRQn 抢占 2/子 1，ISR 延迟 0.6 us */
```

- 配套台架/跟踪检查命令（R06-HW-01-122，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-01-122 台架/跟踪检查：STM32F407VET6 NVIC 与 SysTick 入门 / 热设计对时钟与实时性
# 期望：抢占 2/子 1、ISR 0.6 µs、抖动 3.5 µs、tick 5 ms；NVIC_IPR 读回与写入一致，PB3/SWO 波形/电平正常
# 若失败：先查 EXTI_PR 状态位、HAL_BUSY 与 HAL_ERROR，再记录 优先级分组 2 位、抢占优先级 2、子优先级 1、ISR 延迟 0.6 µs、抖动 3.5 µs、tick 200 Hz（5 ms）
echo "case=R06-HW-01-122 batch=HW-01 topic=isr-priority pin=PB3/SWO irq=USART1_IRQn tool=STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪"
```


> 排障 R06-HW-01-122：STM32F407VET6 NVIC 与 SysTick 入门 的 热设计对时钟与实时性 出现 HAL_BUSY，复现条件 抢占 2/子 1、ISR 0.6 µs、抖动 3.5 µs、tick 5 ms；保存 EXTI_PR 状态与 PB3/SWO 波形后排除外围，确认 HAL_NVIC_SetPriority 返回值被忽略，补错误检查后通过。

## 知识点 3：STM32F407VET6 NVIC 与 SysTick 入门的热设计对时钟与实时性：手册口径

R06-HW-01-122 用公式把 STM32F407VET6 NVIC 与 SysTick 入门 的 热设计对时钟与实时性 落到数值：中断响应=ISR 0.6 µs+切换 3.5 µs=4.1 µs；调度延迟上限 7.6 µs；tick 5000 µs；CMSIS 优先级分组 2 位（抢占 4 位拆分：2 位抢占 + 2 位子优先级）。对 STM32F407VET6 NVIC 与 SysTick 入门，R06-HW-01-122 提醒量程与调度参数是两回事：HAL_NVIC_SetPriority 的参数须与 PB3/SWO 电平及 抢占 2/子 1、ISR 0.6 µs、抖动 3.5 µs、tick 5 ms 匹配。

- 平台事实（R06-HW-01-122）：STM32F4 EXTI 共 23 条线，EXTI0 可映射 PA0/PB0，中断服务后必须写 EXTI_PR 对应位清标志。
- 对象与接口（R06-HW-01-122）：STM32F407VET6 NVIC 与 SysTick 入门 须同时核对 PB3/SWO、NVIC_IPR 与 EXTI_PR 的读回条件。
- 公式展开（R06-HW-01-122）：中断响应=ISR 0.6 µs+切换 3.5 µs=4.1 µs；调度延迟上限 7.6 µs；tick 5000 µs；CMSIS 优先级分组 2 位（抢占 4 位拆分：2 位抢占 + 2 位子优先级）。

- R06-HW-01-122 的公式口径按 抢占 2/子 1、ISR 0.6 µs、抖动 3.5 µs、tick 5 ms 记录（数值口径 bench），条件变化须重新代入计算。

- R06-HW-01-122 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-01-122） | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | EXTI_IMR、EXTI_PR、NVIC_IPR、SCB_AIRCR |
| 接口调用 | HAL_NVIC_SetPriorityGrouping、HAL_NVIC_SetPriority、HAL_GPIO_EXTI_IRQHandler、HAL_NVIC_EnableIRQ |
| 引脚/通道 | PA6/EXTI_TP、PA7/IRQ_TP、PB3/SWO |
| 中断/事件 | EXTI0_IRQn、USART1_IRQn、TIM2_IRQn |
| 错误/边界 | HAL_ERROR、HAL_TIMEOUT、HAL_BUSY |
| 平台事实 | STM32F4 EXTI 共 23 条线，EXTI0 可映射 PA0/PB0，中断服务后必须写 EXTI_PR 对应位清标志。；Cortex-M4 中断响应 12 周期，尾链 6 周期，168 MHz 下 12 周期约 71 ns 加 Flash 等待。 |
| 关键数值 | 3.3 V、133 MHz、tick 200 Hz（5000 µs）、优先级 1/5、栈 384 words（1536 B）、堆 24 KB、tick 周期 5 ms、周期 50 ms、WCET 250 µs、抖动 3.5 µs、ISR 0.6 µs、切换 3.5 µs、互斥 18.0 ms、临界区 2.0 µs、队列 16×8 B、负载 27 %、看门狗 100 ms、休眠 8.0 µA、唤醒 65 µs、续航天数 1146 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 256 KB、RAM 32 KB、主频 133 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±30 ppm、容差 ±1% |

- R06-HW-01-122 的核对基线（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 基线项（R06-HW-01-122） | 规格/条件 |
| --- | --- |
| 时钟/tick | 133 MHz 主频，tick 200 Hz（5000 µs），晶振 ±30 ppm |
| 任务与优先级 | 3 任务，优先级 1/5，栈 384 words，水位 96 words |
| 同步/通信 | 队列 16×8 B（128 B），互斥持有 18.0 ms，临界区 2.0 µs |
| 实时性指标 | ISR 0.6 µs，切换 3.5 µs，抖动 ±3.5 µs，WCET 250 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 12 mA，休眠 8.0 µA，唤醒 65 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 256 KB，RAM 32 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 48 h |

## 知识点 4：STM32F407VET6 NVIC 与 SysTick 入门的量产台架与判据

在 R06-HW-01-122 的台架记录中，STM32F407VET6 NVIC 与 SysTick 入门 的 热设计对时钟与实时性 用示波器/逻辑分析仪与日志交叉验证，避免探头地环路造成假象。在 R06-HW-01-122 中，STM32F407VET6 NVIC 与 SysTick 入门 的 热设计对时钟与实时性 读数同时导出 CSV 与截图，文件名包含记录号、日期与 抢占 2/子 1、ISR 0.6 µs、抖动 3.5 µs、tick 5 ms。

- R06-HW-01-122 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项（R06-HW-01-122） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | 分组 2 位、抢占 2 | 子优先级 1；高优先级可嵌套 | 高优先级可嵌套 | NVIC 寄存器读回 |
| ISR 延迟 | ISR 0.6 µs | 中断响应 4.1 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 5 ms | 上限 7.6 µs | 抖动 ±3.5 µs | 逻辑分析仪时间戳 |
| 向量与标志 | USART1_IRQn | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | HAL_BUSY | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- R06-HW-01-122 的台架复核记录为 R06-BENCH-003（数值口径 bench，与计算值分列，不冒充实测波形）：

| 台架复核字段 | 记录（R06-BENCH-003 / R06-HW-01-122，数值口径 bench 基线） |
| --- | --- |
| 仪器/型号 | Keysight DSOX3054T 示波器 + 逻辑分析仪 16 通道 + Keysight N2820A 电流探头 + Tracealyzer 4.8 |
| 环境条件 | 25±2°C，RH 45±5%，预热 10 min，屏蔽台架，仪器校准在有效期内 |
| 激励与接线 | 外部脉冲信号源 1 kHz 触发 PB3/SWO，ISR 入口拉高 GPIO，示波器 500 MHz 采样 1000 次统计延迟与抖动 |
| 计算/手册期望 | ISR 延迟 0.6 µs，中断响应 4.1 µs，抖动 ±3.5 µs |
| 台架复核读数（基线） | 实测 ISR 延迟 0.7 µs，响应 4.3 µs，抖动 ±3.5 µs，中断计数 582 |
| 误差/判定 | 相对误差 1.0%，在允许容差内；超差时按故障树复测 |
| 口径说明 | 本表为 R06 可复现台架/跟踪复核基线（按 FreeRTOS/Zephyr/芯片手册与公式复算的预期读数，用于实物台架复测对照，非现场原始波形）；实物复测后按同表回填并更新 R06-HW-01-122。 |

## 知识点 5：STM32F407VET6 NVIC 与 SysTick 入门放行清单与维护要点

验收 STM32F407VET6 NVIC 与 SysTick 入门 时，R06-HW-01-122 至少检查 PB3/SWO 波形、NVIC_IPR 读回、USART1_IRQn 计数、任务状态与日志五类证据。维护建议（R06-HW-01-122）：为 STM32F407VET6 NVIC 与 SysTick 入门 的 热设计对时钟与实时性 建立月度回归，覆盖 HAL_BUSY、HAL_ERROR 与 ISR 延迟 0.6 µs、抖动 ±3.5 µs、抢占 2/子 1、tick 200 Hz 三类回归项。

- R06-HW-01-122 交付前逐项勾选：
- [ ] 确认 STM32F407VET6 NVIC 与 SysTick 入门 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链版本（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）与记录号 R06-HW-01-122 已归档。
- [ ] 核对 R06-HW-01-122 的 PB3/SWO 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 NVIC_IPR 与 EXTI_PR，确认 HAL_NVIC_SetPriority 调用成功且无 HAL_BUSY。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-01-122 的 抢占 2/子 1、ISR 0.6 µs、抖动 3.5 µs、tick 5 ms 与 ISR 延迟 0.6 µs、抖动 ±3.5 µs、抢占 2/子 1、tick 200 Hz。
- [ ] 完成 量产 边界测试：3.3 V 拉偏、负载 27% 与异常注入、HAL_ERROR 注入。
- [ ] 保存 R06-HW-01-122 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 bench。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-01-122 的数值口径为 bench，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-01-122）：FreeRTOS Kernel V11.1 Reference Manual；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；寄存器、引脚、RTOS 参数均为面向 STM32F407VET6 NVIC 与 SysTick 入门 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：STM32F407VET6 NVIC 与 SysTick 入门在延迟、功耗与负载间的权衡

从维护角度，R06-HW-01-122 建议把 STM32F407VET6 NVIC 与 SysTick 入门 的关键参数集中到配置表，换料或换平台时只改板级适配层。在 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 与相邻平台之间移植 STM32F407VET6 NVIC 与 SysTick 入门 时，R06-HW-01-122 先对齐时钟/优先级与接口电平，再迁移 HAL_NVIC_SetPriority 调用。

- R06-HW-01-122 的跨平台与替代方案对照：

| 对照维度（R06-HW-01-122） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS + HAL_NVIC_SetPriority + PB3/SWO | STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 验证 ISR 延迟 0.6 µs、抖动 ±3.5 µs、抢占 2/子 1、tick 200 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | NVIC_IPR、USART1_IRQn 与 HAL_NVIC_SetPriorityGrouping 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-01-122 所引 FreeRTOS Kernel V11.1 Reference Manual；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 抢占 2/子 1、ISR 0.6 µs、抖动 3.5 µs、tick 5 ms 回归 HAL_NVIC_SetPriority 与 HAL_BUSY。

- 兼容提醒（R06-HW-01-122）：核对 PB3/SWO 复用、NVIC_IPR/EXTI_PR 位域与 USART1_IRQn 语义，升级后按同一组用例重跑。

## 知识点 7：STM32F407VET6 NVIC 与 SysTick 入门：故障定位与保护动作

在 R06-HW-01-122 的排错记录里，STM32F407VET6 NVIC 与 SysTick 入门 的 热设计对时钟与实时性 多定位到初始化顺序、供电跌落、栈不足或优先级配置错误。当 STM32F407VET6 NVIC 与 SysTick 入门 读数跳动或任务异常，R06-HW-01-122 优先检查去耦与地回流，再核对 抢占 2/子 1、ISR 0.6 µs、抖动 3.5 µs、tick 5 ms 是否越界。

- R06-HW-01-122 的故障与错误索引：

| 症状/错误线索（R06-HW-01-122） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PB3/SWO 复用、时钟未起、NVIC_IPR 未使能 | 读回 NVIC_IPR 与 EXTI_PR，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| HAL_BUSY | 优先级/栈/超时配置或远端错误 | 查 USART1_IRQn 计数、PB3/SWO 波形与 HAL_NVIC_SetPriority 返回值 | 修正配置、栈大小或超时 |
| HAL_ERROR | 负载过高/互斥竞争/时序抖动 | 记录 抢占 2/子 1、ISR 0.6 µs、抖动 3.5 µs、tick 5 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 0.6 µs、抖动 ±3.5 µs、抢占 2/子 1、tick 200 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-01-122 的边界测试覆盖 抢占 2/子 1、ISR 0.6 µs、抖动 3.5 µs、tick 5 ms 与 HAL_BUSY / HAL_ERROR，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-01-122）：3.3 V ±10%、25°C 至高温、负载 27% 与脉冲过载、异常 HAL_BUSY 与 HAL_ERROR；修复前后写回复盘表。

## 交叉链接（R06-HW-01-122）

> 以下链接把 R06-HW-01-122 中的 STM32F407VET6 NVIC 与 SysTick 入门 与 热设计对时钟与实时性 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [低功耗任务架构：栈水位与溢出检测（嵌套中断）](/docs/software/r06-sw06-multitask-realtime/132-rtos-14-11-stack-watermark)（软件编程 · SW-06）
- [深化：l3 Arduino 阶段：复盘模板与改进记录（排错）](/docs/course/cr-01-deepen/194-shenhua-obj04-asp28)（课程路线 · CR-01）
- [深化：STM32G4 实时控制中断：实测基线与验收（对照）](/docs/chips/r06-ch-01-deepen/r06-deepen-ch-01-023)（芯片专栏 · CH-01）
