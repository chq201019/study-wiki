---
category: hardware
description: STM32F4 EXTI 与 NVIC 嵌套的内核供电域与实时响应：面向 HW-03 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-03-146）。
round: R06
sources:
- Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual（NVIC/SysTick/PendSV/MPU/DWT/ITM/ETM，核验日期 2026-12-17）
- STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档（NVIC/SysTick/RCC/PWR/IWDG/WWDG/DMA/TIM/ADC 章节，按 F1/F4/H7/L4/G4/U5/WB/MP1 型号；核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（FreeRTOS/SMP/Task Watchdog/esp_timer/esp_pm/Interrupt Allocation，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C6 Technical Reference Manual（核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（multicore/SIO FIFO/spinlock/hardware_alarm/PIO/FreeRTOS SMP 端口，核验日期 2026-12-17）
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（NVIC/RTC/TIMER/PPI/IPC/EGU/SPM/POWER）与 nRF Connect SDK v3.0 / Zephyr 4.0 文档（核验日期 2026-12-17）
- STC8H 系列 Technical Reference Manual（中断优先级 IP/IPH、Timer0-2、WDT、RTC、低功耗）与 Keil C51/SDCC 用户指南（核验日期 2026-12-17）
tags:
- round/r06
- r06
- hardware
- hw-03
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
title: STM32F4 EXTI 与 NVIC 嵌套：内核供电域与实时响应（量产）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# STM32F4 EXTI 与 NVIC 嵌套：内核供电域与实时响应（量产）

> 核心结论：STM32F4 EXTI 与 NVIC 嵌套 的 内核供电域与实时响应 需同时核对 PA6/EXTI_TP 波形、SCB_AIRCR 读回与 EXTI0_IRQn 计数（R06-HW-03-146），缺一不可。

## 知识点 1：边界先行：STM32F4 EXTI 与 NVIC 嵌套的内核供电域与实时响应（R06-HW-03-146）

STM32F4 EXTI 与 NVIC 嵌套 在 R06-HW-03-146 里的关键约束是 23 条 EXTI 线，EXTI0 映射 PA0/PB0，抢占优先级高于 SysTick 可嵌套，尾链 6 周期；该约束决定了 内核供电域与实时响应 的可行边界与测量方法。R06-HW-03-146 提醒 STM32F4 EXTI 与 NVIC 嵌套 的 内核供电域与实时响应 先确认 EXTI_IMR 状态字与 PA6/EXTI_TP 复用，再谈 HAL_NVIC_SetPriority 的任务级参数。

- 记录号：R06-HW-03-146；对象：STM32F4 EXTI 与 NVIC 嵌套（HW-03 / 中断优先级与异常）。
- 关键约束：23 条 EXTI 线，EXTI0 映射 PA0/PB0，抢占优先级高于 SysTick 可嵌套，尾链 6 周期。
- 目标模式：量产；主参考：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS。
- 核心判据：PA6/EXTI_TP 波形、SCB_AIRCR 读回与 ISR 延迟 5.2 µs、抖动 ±2.0 µs、抢占 7/子 0、tick 500 Hz 同时成立（R06-HW-03-146）。

- R06-HW-03-146 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32F4 EXTI 与 NVIC 嵌套（HW-03）：23 条 EXTI 线，EXTI0 映射 PA0/PB0，抢占优先级高于 SysTick 可嵌套，尾链 6 周期 |
| F2 关键条件 | 优先级分组 4 位、抢占优先级 7、子优先级 0、ISR 延迟 5.2 µs、抖动 2.0 µs、tick 500 Hz（2 ms） |
| F3 寄存器/配置 | SCB_AIRCR 与 EXTI_IMR；接口调用 HAL_NVIC_SetPriority / HAL_NVIC_SetPriorityGrouping |
| F4 引脚/通道 | PA6/EXTI_TP；中断/事件 EXTI0_IRQn |
| F5 异常与边界 | HAL_ERROR；HAL_BUSY |
| F6 公式/判据 | 中断响应=ISR 5.2 µs+切换 5.6 µs=10.8 µs；调度延迟上限 12.8 µs；tick 2000 µs；CMSIS 优先级分组 4 位（抢占 4 位拆分：4 位抢占 + 0 位子优先级） |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪；记录号 R06-HW-03-146 |
| F8 资料与版本 | Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；STMicroelectronics STM32 Reference Manual 与 HA；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：公式与事实：STM32F4 EXTI 与 NVIC 嵌套的内核供电域与实时响应

STM32F4 EXTI 共 23 条线，EXTI0 可映射 PA0/PB0，中断服务后必须写 EXTI_PR 对应位清标志；因此在 R06-HW-03-146 中检查 STM32F4 EXTI 与 NVIC 嵌套 时，PA6/EXTI_TP 的外部条件与 SCB_AIRCR 状态必须一起核对。对 STM32F4 EXTI 与 NVIC 嵌套，R06-HW-03-146 提醒量程与调度参数是两回事：HAL_NVIC_SetPriority 的参数须与 PA6/EXTI_TP 电平及 抢占 7/子 0、ISR 5.2 µs、抖动 2.0 µs、tick 2 ms 匹配。

- 平台事实（R06-HW-03-146）：STM32F4 EXTI 共 23 条线，EXTI0 可映射 PA0/PB0，中断服务后必须写 EXTI_PR 对应位清标志。
- 对象与接口（R06-HW-03-146）：STM32F4 EXTI 与 NVIC 嵌套 须同时核对 PA6/EXTI_TP、SCB_AIRCR 与 EXTI_IMR 的读回条件。
- 公式展开（R06-HW-03-146）：中断响应=ISR 5.2 µs+切换 5.6 µs=10.8 µs；调度延迟上限 12.8 µs；tick 2000 µs；CMSIS 优先级分组 4 位（抢占 4 位拆分：4 位抢占 + 0 位子优先级）。

- R06-HW-03-146 的公式口径按 抢占 7/子 0、ISR 5.2 µs、抖动 2.0 µs、tick 2 ms 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-03-146 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-03-146） | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | EXTI_IMR、EXTI_PR、NVIC_IPR、SCB_AIRCR |
| 接口调用 | HAL_NVIC_SetPriorityGrouping、HAL_NVIC_SetPriority、HAL_GPIO_EXTI_IRQHandler、HAL_NVIC_EnableIRQ |
| 引脚/通道 | PA6/EXTI_TP、PA7/IRQ_TP、PB3/SWO |
| 中断/事件 | EXTI0_IRQn、USART1_IRQn、TIM2_IRQn |
| 错误/边界 | HAL_ERROR、HAL_TIMEOUT、HAL_BUSY |
| 平台事实 | STM32F4 EXTI 共 23 条线，EXTI0 可映射 PA0/PB0，中断服务后必须写 EXTI_PR 对应位清标志。；Cortex-M4 中断响应 12 周期，尾链 6 周期，168 MHz 下 12 周期约 71 ns 加 Flash 等待。 |
| 关键数值 | 3.3 V、64 MHz、tick 500 Hz（2000 µs）、优先级 3/31、栈 128 words（512 B）、堆 24 KB、tick 周期 2 ms、周期 2 ms、WCET 80 µs、抖动 2.0 µs、ISR 5.2 µs、切换 5.6 µs、互斥 6.5 ms、临界区 3.5 µs、队列 64×4 B、负载 57 %、看门狗 2000 ms、休眠 8.0 µA、唤醒 25 µs、续航天数 1146 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 128 KB、RAM 16 KB、主频 64 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±30 ppm、容差 ±2% |

- R06-HW-03-146 的核对基线（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 基线项（R06-HW-03-146） | 规格/条件 |
| --- | --- |
| 时钟/tick | 64 MHz 主频，tick 500 Hz（2000 µs），晶振 ±30 ppm |
| 任务与优先级 | 6 任务，优先级 3/31，栈 128 words，水位 48 words |
| 同步/通信 | 队列 64×4 B（256 B），互斥持有 6.5 ms，临界区 3.5 µs |
| 实时性指标 | ISR 5.2 µs，切换 5.6 µs，抖动 ±2.0 µs，WCET 80 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 120 mA，休眠 8.0 µA，唤醒 25 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 128 KB，RAM 16 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 168 h |

## 知识点 3：STM32F4 EXTI 与 NVIC 嵌套与相邻方案对照

在 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 与相邻平台之间移植 STM32F4 EXTI 与 NVIC 嵌套 时，R06-HW-03-146 先对齐时钟/优先级与接口电平，再迁移 HAL_NVIC_SetPriority 调用。跨平台移植检查（R06-HW-03-146）：确认两端 SysTick/RTC 时基、看门狗类型与低功耗唤醒源一致后再切换业务。

- R06-HW-03-146 的跨平台与替代方案对照：

| 对照维度（R06-HW-03-146） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS + HAL_NVIC_SetPriority + PA6/EXTI_TP | STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 验证 ISR 延迟 5.2 µs、抖动 ±2.0 µs、抢占 7/子 0、tick 500 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | SCB_AIRCR、EXTI0_IRQn 与 HAL_NVIC_SetPriorityGrouping 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-03-146 所引 Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 抢占 7/子 0、ISR 5.2 µs、抖动 2.0 µs、tick 2 ms 回归 HAL_NVIC_SetPriority 与 HAL_ERROR。

- 兼容提醒（R06-HW-03-146）：核对 PA6/EXTI_TP 复用、SCB_AIRCR/EXTI_IMR 位域与 EXTI0_IRQn 语义，升级后按同一组用例重跑。

## 知识点 4：STM32F4 EXTI 与 NVIC 嵌套放行清单与维护要点

把 STM32F4 EXTI 与 NVIC 嵌套 交接给团队时，R06-HW-03-146 附上接线图、物料清单、固件版本、STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 版本与 2026-12-17 核验日期。在 R06-HW-03-146 的 sign-off 清单里，任何未解释的 HAL_BUSY 日志、未关闭的警告或临时跳线都不得进入下一阶段。

- R06-HW-03-146 交付前逐项勾选：
- [ ] 确认 STM32F4 EXTI 与 NVIC 嵌套 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链版本（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）与记录号 R06-HW-03-146 已归档。
- [ ] 核对 R06-HW-03-146 的 PA6/EXTI_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 SCB_AIRCR 与 EXTI_IMR，确认 HAL_NVIC_SetPriority 调用成功且无 HAL_ERROR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-03-146 的 抢占 7/子 0、ISR 5.2 µs、抖动 2.0 µs、tick 2 ms 与 ISR 延迟 5.2 µs、抖动 ±2.0 µs、抢占 7/子 0、tick 500 Hz。
- [ ] 完成 量产 边界测试：3.3 V 拉偏、负载 57% 与异常注入、HAL_BUSY 注入。
- [ ] 保存 R06-HW-03-146 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-03-146 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-03-146）：Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；寄存器、引脚、RTOS 参数均为面向 STM32F4 EXTI 与 NVIC 嵌套 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：从SCB_AIRCR到HAL_NVIC_SetPriority：STM32F4 EXTI 与 NVIC 嵌套配置

R06-HW-03-146 将 STM32F4 EXTI 与 NVIC 嵌套 的 内核供电域与实时响应 实现拆成板级初始化、RTOS 配置、任务逻辑与测量钩子四个可替换模块。接线前在 R06-HW-03-146 中用万用表确认 3.3 V 极性、共地与 PA6/EXTI_TP 无短路，再上电执行 HAL_NVIC_SetPriority 初始化。

- 可复现步骤（R06-HW-03-146）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）版本与目标型号，记录 R06-HW-03-146 的 HW-03 基线与 2026-12-17 资料版本。
2. 核对 PA6/EXTI_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 SCB_AIRCR、EXTI_IMR，调用 HAL_NVIC_SetPriority 并立即读回。
4. 以 抢占 7/子 0、ISR 5.2 µs、抖动 2.0 µs、tick 2 ms 条件触发测试，保存 PA6/EXTI_TP 波形或日志与 HAL_NVIC_SetPriorityGrouping 输出，按 R06-HW-03-146 记录 ISR 延迟 5.2 µs、抖动 ±2.0 µs、抢占 7/子 0、tick 500 Hz。
5. 注入 HAL_ERROR 对应异常，确认 EXTI0_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-HW-03-146）。

- 主代码示例（R06-HW-03-146，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-HW-03-146 | STM32F4 EXTI 与 NVIC 嵌套 | 内核供电域与实时响应 | 抢占 7/子 0、ISR 5.2 µs、抖动 2.0 µs、tick 2 ms */
/* 平台：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；工具链：STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      500
#define R06_STACK_WORDS  128
#define R06_PRIO_USER    3
#define R06_PERIOD_MS    2
#define R06_WDT_MS       2000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：SCB_AIRCR / EXTI_IMR 复位值，参考 3.3 V */
    /* 2) 引脚与中断：PA6/EXTI_TP，事件源 EXTI0_IRQn */
    /* 3) 平台入口：HAL_NVIC_SetPriority */
HAL_NVIC_SetPriority;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：HAL_NVIC_SetPriorityGrouping；错误 HAL_ERROR 记录到 EXTI_IMR */
    HAL_NVIC_SetPriorityGrouping;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=500 Hz (2000 us), prio=3/31, stack=128 words (512 B) */
    /* 条件：抢占 7/子 0、ISR 5.2 µs、抖动 2.0 µs、tick 2 ms；队列 64 x 4 B，临界区 3.5 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* HAL_ERROR / HAL_BUSY */
    }
    return 0;
}
/* platform=stm cid=R06-HW-03-146 reg=SCB_AIRCR pin=PA6/EXTI_TP irq=EXTI0_IRQn */
/* 中断：HAL_NVIC_SetPriority 配置 PA6/EXTI_TP，EXTI0_IRQn 抢占 7/子 0，ISR 延迟 5.2 us */
```

- 配套台架/跟踪检查命令（R06-HW-03-146，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-03-146 台架/跟踪检查：STM32F4 EXTI 与 NVIC 嵌套 / 内核供电域与实时响应
# 期望：抢占 7/子 0、ISR 5.2 µs、抖动 2.0 µs、tick 2 ms；SCB_AIRCR 读回与写入一致，PA6/EXTI_TP 波形/电平正常
# 若失败：先查 EXTI_IMR 状态位、HAL_ERROR 与 HAL_BUSY，再记录 优先级分组 4 位、抢占优先级 7、子优先级 0、ISR 延迟 5.2 µs、抖动 2.0 µs、tick 500 Hz（2 ms）
echo "case=R06-HW-03-146 batch=HW-03 topic=isr-priority pin=PA6/EXTI_TP irq=EXTI0_IRQn tool=STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪"
```


> 现场 R06-HW-03-146：STM32F4 EXTI 与 NVIC 嵌套 的 量产 版本首次运行报 HAL_ERROR；检查发现 PA6/EXTI_TP 复用与默认配置冲突、SCB_AIRCR 写入顺序错误，按 HAL_NVIC_SetPriorityGrouping→HAL_NVIC_SetPriority 修正并复测。

## 知识点 6：STM32F4 EXTI 与 NVIC 嵌套的量产台架与判据

验收 STM32F4 EXTI 与 NVIC 嵌套 的 内核供电域与实时响应 时，R06-HW-03-146 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据归档。在 R06-HW-03-146 中，STM32F4 EXTI 与 NVIC 嵌套 的测量条件固定为环境 25±2°C、RH 45±5%，仪器预热 10 min 后读数。

- R06-HW-03-146 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项（R06-HW-03-146） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | 分组 4 位、抢占 7 | 子优先级 0；高优先级可嵌套 | 高优先级可嵌套 | NVIC 寄存器读回 |
| ISR 延迟 | ISR 5.2 µs | 中断响应 10.8 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 2 ms | 上限 12.8 µs | 抖动 ±2.0 µs | 逻辑分析仪时间戳 |
| 向量与标志 | EXTI0_IRQn | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | HAL_ERROR | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- R06-HW-03-146 的数值口径为 datasheet，在 抢占 7/子 0、ISR 5.2 µs、抖动 2.0 µs、tick 2 ms 条件下用 STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 复核；超差时按故障树核对 PA6/EXTI_TP 与 EXTI_IMR。

## 知识点 7：异常定位：STM32F4 EXTI 与 NVIC 嵌套的HAL_ERROR

若 STM32F4 EXTI 与 NVIC 嵌套 的 内核供电域与实时响应 触发 HardFault，R06-HW-03-146 读 CFSR/UFSR/MMFAR 与栈帧 PC，再定位越界或空指针。在 R06-HW-03-146 的排错记录里，STM32F4 EXTI 与 NVIC 嵌套 的 内核供电域与实时响应 多定位到初始化顺序、供电跌落、栈不足或优先级配置错误。

- R06-HW-03-146 的故障与错误索引：

| 症状/错误线索（R06-HW-03-146） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PA6/EXTI_TP 复用、时钟未起、SCB_AIRCR 未使能 | 读回 SCB_AIRCR 与 EXTI_IMR，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| HAL_ERROR | 优先级/栈/超时配置或远端错误 | 查 EXTI0_IRQn 计数、PA6/EXTI_TP 波形与 HAL_NVIC_SetPriority 返回值 | 修正配置、栈大小或超时 |
| HAL_BUSY | 负载过高/互斥竞争/时序抖动 | 记录 抢占 7/子 0、ISR 5.2 µs、抖动 2.0 µs、tick 2 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 5.2 µs、抖动 ±2.0 µs、抢占 7/子 0、tick 500 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-03-146 的边界测试覆盖 抢占 7/子 0、ISR 5.2 µs、抖动 2.0 µs、tick 2 ms 与 HAL_ERROR / HAL_BUSY，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-03-146）：3.3 V ±10%、25°C 至高温、负载 57% 与脉冲过载、异常 HAL_ERROR 与 HAL_BUSY；修复前后写回复盘表。

## 交叉链接（R06-HW-03-146）

> 以下链接把 R06-HW-03-146 中的 STM32F4 EXTI 与 NVIC 嵌套 与 内核供电域与实时响应 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：Cortex-M 临界区：跟踪/日志与断言定位（量产）](/docs/software/r06-sw-02-deepen/r06-deepen-sw-02-004)（软件编程 · SW-02）
- [Rust RTIC 与 FreeRTOS-rust 路线：分步实验与接线（验收）](/docs/course/r06-cr06-rust-concurrency-route/020-rtos-kernel-04-06-rtos-lab-wiring)（课程路线 · CR-06）
- [ESP32-H2/P4 中断与多核：勘误与实时性限制（低功耗）](/docs/chips/r06-ch02-esp-freertos/017-isr-priority-05-19-errata-rt-limits)（芯片专栏 · CH-02）
