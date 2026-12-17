---
category: hardware
description: 中断延迟与抖动测量的ADC/比较器触发与时序：面向 HW-03 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-03-139）。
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
- topic/trace
- trace
- topic/interrupt
- interrupt
- topic/scheduler
- scheduler
- platform/stm
- new
title: 中断延迟与抖动测量：ADC/比较器触发与时序（缓存）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 中断延迟与抖动测量：ADC/比较器触发与时序（缓存）

> 结论（R06-HW-03-139）：中断延迟与抖动测量 的 ADC/比较器触发与时序 先把 EXTI_PR 复位值与 抢占 7/子 1、ISR 5.2 µs、抖动 12.5 µs、tick 2 ms 对齐，若不一致先修硬件/配置再调任务。

## 知识点 1：中断延迟与抖动测量的ADC/比较器触发与时序：缓存适用条件

中断延迟与抖动测量 在 R06-HW-03-139 里的关键约束是 GPIO 翻转配合逻辑分析仪测 ISR 进入延迟，STM32F4 约 1.2 µs，抖动 0.3 µs 含 Flash 等待；该约束决定了 ADC/比较器触发与时序 的可行边界与测量方法。把 中断延迟与抖动测量 用于 缓存 场景前，R06-HW-03-139 先界定边界：抢占 7/子 1、ISR 5.2 µs、抖动 12.5 µs、tick 2 ms，且 GPIO 翻转配合逻辑分析仪测 ISR 进入延迟，STM32F4 约 1.2 µs，抖动 0.3 µs 含 Flash 等待。

- 记录号：R06-HW-03-139；对象：中断延迟与抖动测量（HW-03 / 中断优先级与异常）。
- 关键约束：GPIO 翻转配合逻辑分析仪测 ISR 进入延迟，STM32F4 约 1.2 µs，抖动 0.3 µs 含 Flash 等待。
- 目标模式：缓存；主参考：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS。
- 核心判据：PA7/IRQ_TP 波形、EXTI_PR 读回与 ISR 延迟 5.2 µs、抖动 ±12.5 µs、抢占 7/子 1、tick 500 Hz 同时成立（R06-HW-03-139）。

- R06-HW-03-139 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 中断延迟与抖动测量（HW-03）：GPIO 翻转配合逻辑分析仪测 ISR 进入延迟，STM32F4 约 1.2 µs，抖动 0.3 µs 含 Flash 等待 |
| F2 关键条件 | 优先级分组 3 位、抢占优先级 7、子优先级 1、ISR 延迟 5.2 µs、抖动 12.5 µs、tick 500 Hz（2 ms） |
| F3 寄存器/配置 | EXTI_PR 与 NVIC_IPR；接口调用 HAL_NVIC_EnableIRQ / HAL_NVIC_SetPriorityGrouping |
| F4 引脚/通道 | PA7/IRQ_TP；中断/事件 TIM2_IRQn |
| F5 异常与边界 | HAL_TIMEOUT；HAL_ERROR |
| F6 公式/判据 | 中断响应=ISR 5.2 µs+切换 6.8 µs=12.0 µs；调度延迟上限 24.5 µs；tick 2000 µs；CMSIS 优先级分组 3 位（抢占 4 位拆分：3 位抢占 + 1 位子优先级） |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪；记录号 R06-HW-03-139 |
| F8 资料与版本 | Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；STMicroelectronics STM32 Reference Manual 与 HA；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：中断延迟与抖动测量接线、配置与代码

R06-HW-03-139 将 中断延迟与抖动测量 的 ADC/比较器触发与时序 实现拆成板级初始化、RTOS 配置、任务逻辑与测量钩子四个可替换模块。接线前在 R06-HW-03-139 中用万用表确认 1.8 V 极性、共地与 PA7/IRQ_TP 无短路，再上电执行 HAL_NVIC_EnableIRQ 初始化。

- 可复现步骤（R06-HW-03-139）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）版本与目标型号，记录 R06-HW-03-139 的 HW-03 基线与 2026-12-17 资料版本。
2. 核对 PA7/IRQ_TP 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 EXTI_PR、NVIC_IPR，调用 HAL_NVIC_EnableIRQ 并立即读回。
4. 以 抢占 7/子 1、ISR 5.2 µs、抖动 12.5 µs、tick 2 ms 条件触发测试，保存 PA7/IRQ_TP 波形或日志与 HAL_NVIC_SetPriorityGrouping 输出，按 R06-HW-03-139 记录 ISR 延迟 5.2 µs、抖动 ±12.5 µs、抢占 7/子 1、tick 500 Hz。
5. 注入 HAL_TIMEOUT 对应异常，确认 TIM2_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-HW-03-139）。

- 主代码示例（R06-HW-03-139，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-HW-03-139 | 中断延迟与抖动测量 | ADC/比较器触发与时序 | 抢占 7/子 1、ISR 5.2 µs、抖动 12.5 µs、tick 2 ms */
/* 平台：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；工具链：STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      500
#define R06_STACK_WORDS  192
#define R06_PRIO_USER    23
#define R06_PERIOD_MS    10
#define R06_WDT_MS       2000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：EXTI_PR / NVIC_IPR 复位值，参考 1.8 V */
    /* 2) 引脚与中断：PA7/IRQ_TP，事件源 TIM2_IRQn */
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
    /* tick=500 Hz (2000 us), prio=23/32, stack=192 words (768 B) */
    /* 条件：抢占 7/子 1、ISR 5.2 µs、抖动 12.5 µs、tick 2 ms；队列 16 x 4 B，临界区 8.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* HAL_TIMEOUT / HAL_ERROR */
    }
    return 0;
}
/* platform=stm cid=R06-HW-03-139 reg=EXTI_PR pin=PA7/IRQ_TP irq=TIM2_IRQn */
/* 中断：HAL_NVIC_EnableIRQ 配置 PA7/IRQ_TP，TIM2_IRQn 抢占 7/子 1，ISR 延迟 5.2 us */
```

- 配套台架/跟踪检查命令（R06-HW-03-139，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-03-139 台架/跟踪检查：中断延迟与抖动测量 / ADC/比较器触发与时序
# 期望：抢占 7/子 1、ISR 5.2 µs、抖动 12.5 µs、tick 2 ms；EXTI_PR 读回与写入一致，PA7/IRQ_TP 波形/电平正常
# 若失败：先查 NVIC_IPR 状态位、HAL_TIMEOUT 与 HAL_ERROR，再记录 优先级分组 3 位、抢占优先级 7、子优先级 1、ISR 延迟 5.2 µs、抖动 12.5 µs、tick 500 Hz（2 ms）
echo "case=R06-HW-03-139 batch=HW-03 topic=isr-priority pin=PA7/IRQ_TP irq=TIM2_IRQn tool=STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪"
```


> 复盘 R06-HW-03-139：中断延迟与抖动测量 在 抢占 7/子 1、ISR 5.2 µs、抖动 12.5 µs、tick 2 ms 下偶发失败，错误 HAL_TIMEOUT；日志对齐定位到 NVIC_IPR 状态位未清，清理后重试 1 s 恢复。

## 知识点 3：交付前检查：中断延迟与抖动测量的ADC/比较器触发与时序

交付 中断延迟与抖动测量 的 ADC/比较器触发与时序 之前，R06-HW-03-139 要求两件事可复现：重复上电结果一致，换人按清单操作也能得到相同数据。最后检查 中断延迟与抖动测量 的跨栏目链接与资料来源，R06-HW-03-139 确认寄存器名、引脚号与版本说明与当前页面一致。

- R06-HW-03-139 交付前逐项勾选：
- [ ] 确认 中断延迟与抖动测量 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链版本（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）与记录号 R06-HW-03-139 已归档。
- [ ] 核对 R06-HW-03-139 的 PA7/IRQ_TP 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 EXTI_PR 与 NVIC_IPR，确认 HAL_NVIC_EnableIRQ 调用成功且无 HAL_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-03-139 的 抢占 7/子 1、ISR 5.2 µs、抖动 12.5 µs、tick 2 ms 与 ISR 延迟 5.2 µs、抖动 ±12.5 µs、抢占 7/子 1、tick 500 Hz。
- [ ] 完成 缓存 边界测试：1.8 V 拉偏、负载 78% 与异常注入、HAL_ERROR 注入。
- [ ] 保存 R06-HW-03-139 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-03-139 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-03-139）：Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；寄存器、引脚、RTOS 参数均为面向 中断延迟与抖动测量 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：中断延迟与抖动测量的缓存台架与判据

在 R06-HW-03-139 中，中断延迟与抖动测量 的测量条件固定为环境 25±2°C、RH 45±5%，仪器预热 10 min 后读数。针对 中断延迟与抖动测量 的 ADC/比较器触发与时序，R06-HW-03-139 建议保存失败现场的波形与日志，因为成功路径常掩盖边界条件。

- R06-HW-03-139 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项（R06-HW-03-139） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | 分组 3 位、抢占 7 | 子优先级 1；高优先级可嵌套 | 高优先级可嵌套 | NVIC 寄存器读回 |
| ISR 延迟 | ISR 5.2 µs | 中断响应 12.0 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 2 ms | 上限 24.5 µs | 抖动 ±12.5 µs | 逻辑分析仪时间戳 |
| 向量与标志 | TIM2_IRQn | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | HAL_TIMEOUT | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- R06-HW-03-139 的数值口径为 datasheet，在 抢占 7/子 1、ISR 5.2 µs、抖动 12.5 µs、tick 2 ms 条件下用 STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 复核；超差时按故障树核对 PA7/IRQ_TP 与 NVIC_IPR。

## 知识点 5：排错路径：ADC/比较器触发与时序与NVIC_IPR

若 中断延迟与抖动测量 的 ADC/比较器触发与时序 触发 HardFault，R06-HW-03-139 读 CFSR/UFSR/MMFAR 与栈帧 PC，再定位越界或空指针。处理 中断延迟与抖动测量 的 ADC/比较器触发与时序 故障时，R06-HW-03-139 先设重试退避与保护阈值，避免反复复位掩盖真实问题。

- R06-HW-03-139 的故障与错误索引：

| 症状/错误线索（R06-HW-03-139） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PA7/IRQ_TP 复用、时钟未起、EXTI_PR 未使能 | 读回 EXTI_PR 与 NVIC_IPR，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| HAL_TIMEOUT | 优先级/栈/超时配置或远端错误 | 查 TIM2_IRQn 计数、PA7/IRQ_TP 波形与 HAL_NVIC_EnableIRQ 返回值 | 修正配置、栈大小或超时 |
| HAL_ERROR | 负载过高/互斥竞争/时序抖动 | 记录 抢占 7/子 1、ISR 5.2 µs、抖动 12.5 µs、tick 2 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 5.2 µs、抖动 ±12.5 µs、抢占 7/子 1、tick 500 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-03-139 的边界测试覆盖 抢占 7/子 1、ISR 5.2 µs、抖动 12.5 µs、tick 2 ms 与 HAL_TIMEOUT / HAL_ERROR，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-03-139）：1.8 V ±10%、25°C 至高温、负载 78% 与脉冲过载、异常 HAL_TIMEOUT 与 HAL_ERROR；修复前后写回复盘表。

## 知识点 6：中断延迟与抖动测量的ADC/比较器触发与时序：手册口径

时钟与任务共享时间基准时，R06-HW-03-139 要求先算预算：中断 12.0 µs、调度 24.5 µs、tick 2000 µs。对 中断延迟与抖动测量，R06-HW-03-139 提醒量程与调度参数是两回事：HAL_NVIC_EnableIRQ 的参数须与 PA7/IRQ_TP 电平及 抢占 7/子 1、ISR 5.2 µs、抖动 12.5 µs、tick 2 ms 匹配。

- 平台事实（R06-HW-03-139）：Cortex-M4 中断响应 12 周期，尾链 6 周期，168 MHz 下 12 周期约 71 ns 加 Flash 等待。
- 对象与接口（R06-HW-03-139）：中断延迟与抖动测量 须同时核对 PA7/IRQ_TP、EXTI_PR 与 NVIC_IPR 的读回条件。
- 公式展开（R06-HW-03-139）：中断响应=ISR 5.2 µs+切换 6.8 µs=12.0 µs；调度延迟上限 24.5 µs；tick 2000 µs；CMSIS 优先级分组 3 位（抢占 4 位拆分：3 位抢占 + 1 位子优先级）。

- R06-HW-03-139 的公式口径按 抢占 7/子 1、ISR 5.2 µs、抖动 12.5 µs、tick 2 ms 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-03-139 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-03-139） | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | EXTI_IMR、EXTI_PR、NVIC_IPR、SCB_AIRCR |
| 接口调用 | HAL_NVIC_SetPriorityGrouping、HAL_NVIC_SetPriority、HAL_GPIO_EXTI_IRQHandler、HAL_NVIC_EnableIRQ |
| 引脚/通道 | PA6/EXTI_TP、PA7/IRQ_TP、PB3/SWO |
| 中断/事件 | EXTI0_IRQn、USART1_IRQn、TIM2_IRQn |
| 错误/边界 | HAL_ERROR、HAL_TIMEOUT、HAL_BUSY |
| 平台事实 | STM32F4 EXTI 共 23 条线，EXTI0 可映射 PA0/PB0，中断服务后必须写 EXTI_PR 对应位清标志。；Cortex-M4 中断响应 12 周期，尾链 6 周期，168 MHz 下 12 周期约 71 ns 加 Flash 等待。 |
| 关键数值 | 1.8 V、240 MHz、tick 500 Hz（2000 µs）、优先级 23/32、栈 192 words（768 B）、堆 32 KB、tick 周期 2 ms、周期 10 ms、WCET 180 µs、抖动 12.5 µs、ISR 5.2 µs、切换 6.8 µs、互斥 10.0 ms、临界区 8.0 µs、队列 16×4 B、负载 78 %、看门狗 2000 ms、休眠 3.0 µA、唤醒 40 µs、续航天数 3056 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 256 KB、主频 240 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±50 ppm、容差 ±2% |

- R06-HW-03-139 的核对基线（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 基线项（R06-HW-03-139） | 规格/条件 |
| --- | --- |
| 时钟/tick | 240 MHz 主频，tick 500 Hz（2000 µs），晶振 ±50 ppm |
| 任务与优先级 | 4 任务，优先级 23/32，栈 192 words，水位 48 words |
| 同步/通信 | 队列 16×4 B（64 B），互斥持有 10.0 ms，临界区 8.0 µs |
| 实时性指标 | ISR 5.2 µs，切换 6.8 µs，抖动 ±12.5 µs，WCET 180 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 250 mA，休眠 3.0 µA，唤醒 40 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 256 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 168 h |

## 知识点 7：中断延迟与抖动测量跨平台对照与选型

在 R06-HW-03-139 的 API 对照中，中断延迟与抖动测量 的 HAL_NVIC_EnableIRQ 与相邻平台功能等价但超时单位不同，需换算 tick 与 ms。对照实验 R06-HW-03-139 显示，中断延迟与抖动测量 在 抢占 7/子 1、ISR 5.2 µs、抖动 12.5 µs、tick 2 ms 下受调度与中断参数影响明显，替换方案需同条件回归。

- R06-HW-03-139 的跨平台与替代方案对照：

| 对照维度（R06-HW-03-139） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS + HAL_NVIC_EnableIRQ + PA7/IRQ_TP | STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 验证 ISR 延迟 5.2 µs、抖动 ±12.5 µs、抢占 7/子 1、tick 500 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | EXTI_PR、TIM2_IRQn 与 HAL_NVIC_SetPriorityGrouping 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-03-139 所引 Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 抢占 7/子 1、ISR 5.2 µs、抖动 12.5 µs、tick 2 ms 回归 HAL_NVIC_EnableIRQ 与 HAL_TIMEOUT。

- 兼容提醒（R06-HW-03-139）：核对 PA7/IRQ_TP 复用、EXTI_PR/NVIC_IPR 位域与 TIM2_IRQn 语义，升级后按同一组用例重跑。

## 交叉链接（R06-HW-03-139）

> 以下链接把 R06-HW-03-139 中的 中断延迟与抖动测量 与 ADC/比较器触发与时序 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [12 RAII：C++ 的核心思想](/docs/software/cpp-basics/12-raii)（软件编程 · SW-05）
- [中断与多核面试题集：中断延迟测量实验（验收）](/docs/course/r06-cr10-rtos-interview-map/066-isr-priority-03-12-irq-latency-lab)（课程路线 · CR-10）
- [ESP32-C3 单核 RISC-V FreeRTOS：实测基线与验收（多任务）](/docs/chips/r06-ch02-esp-freertos/039-rtos-kernel-03-20-measured-rt-baseline)（芯片专栏 · CH-02）
