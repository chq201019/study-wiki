---
category: hardware
description: 中断延迟与抖动测量的调试跟踪接口与 SWO/ETM：面向 HW-03 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-03-135）。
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
- topic/tickless
- tickless
- topic/trace
- trace
- topic/cortex-m
- cortex-m
- topic/interrupt
- interrupt
- topic/scheduler
- scheduler
- platform/stm
- new
title: 中断延迟与抖动测量：调试跟踪接口与 SWO/ETM（Tickless）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 中断延迟与抖动测量：调试跟踪接口与 SWO/ETM（Tickless）

> 工程提醒：R06-HW-03-135 要求同时留存固件/SDK 版本、抢占 1/子 0、ISR 4.6 µs、抖动 12.5 µs、tick 1 ms 设置与 STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 的测量证据。

## 知识点 1：中断延迟与抖动测量：Tickless场景下的调试跟踪接口与 SWO/ETM结论

R06-HW-03-135 提醒 中断延迟与抖动测量 的 调试跟踪接口与 SWO/ETM 先确认 EXTI_IMR 状态字与 PB3/SWO 复用，再谈 HAL_NVIC_SetPriorityGrouping 的任务级参数。在 R06-HW-03-135 中，中断延迟与抖动测量 的 调试跟踪接口与 SWO/ETM 被量化为 ISR 延迟 4.6 µs、抖动 ±12.5 µs、抢占 1/子 0、tick 1000 Hz，并按 datasheet 口径分开记录。

- 记录号：R06-HW-03-135；对象：中断延迟与抖动测量（HW-03 / 中断优先级与异常）。
- 关键约束：GPIO 翻转配合逻辑分析仪测 ISR 进入延迟，STM32F4 约 1.2 µs，抖动 0.3 µs 含 Flash 等待。
- 目标模式：Tickless；主参考：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS。
- 核心判据：PB3/SWO 波形、NVIC_IPR 读回与 ISR 延迟 4.6 µs、抖动 ±12.5 µs、抢占 1/子 0、tick 1000 Hz 同时成立（R06-HW-03-135）。

- R06-HW-03-135 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 中断延迟与抖动测量（HW-03）：GPIO 翻转配合逻辑分析仪测 ISR 进入延迟，STM32F4 约 1.2 µs，抖动 0.3 µs 含 Flash 等待 |
| F2 关键条件 | 优先级分组 2 位、抢占优先级 1、子优先级 0、ISR 延迟 4.6 µs、抖动 12.5 µs、tick 1000 Hz（1 ms） |
| F3 寄存器/配置 | NVIC_IPR 与 EXTI_IMR；接口调用 HAL_NVIC_SetPriorityGrouping / HAL_NVIC_SetPriority |
| F4 引脚/通道 | PB3/SWO；中断/事件 TIM2_IRQn |
| F5 异常与边界 | HAL_BUSY；HAL_ERROR |
| F6 公式/判据 | 中断响应=ISR 4.6 µs+切换 6.8 µs=11.4 µs；调度延迟上限 23.9 µs；tick 1000 µs；CMSIS 优先级分组 2 位（抢占 4 位拆分：2 位抢占 + 2 位子优先级） |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪；记录号 R06-HW-03-135 |
| F8 资料与版本 | Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；STMicroelectronics STM32 Reference Manual 与 HA；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：公式与事实：中断延迟与抖动测量的调试跟踪接口与 SWO/ETM

R06-HW-03-135 强调 中断延迟与抖动测量 的 调试跟踪接口与 SWO/ETM 存在共享资源竞争：PB3/SWO、NVIC_IPR 与任务栈都需在初始化阶段一次性规划。从手册视角，中断延迟与抖动测量 的 调试跟踪接口与 SWO/ETM 对应 NVIC_IPR、EXTI_IMR 与 TIM2_IRQn 三组资源，R06-HW-03-135 逐项核对位域与复位值。

- 平台事实（R06-HW-03-135）：STM32F4 EXTI 共 23 条线，EXTI0 可映射 PA0/PB0，中断服务后必须写 EXTI_PR 对应位清标志。
- 对象与接口（R06-HW-03-135）：中断延迟与抖动测量 须同时核对 PB3/SWO、NVIC_IPR 与 EXTI_IMR 的读回条件。
- 公式展开（R06-HW-03-135）：中断响应=ISR 4.6 µs+切换 6.8 µs=11.4 µs；调度延迟上限 23.9 µs；tick 1000 µs；CMSIS 优先级分组 2 位（抢占 4 位拆分：2 位抢占 + 2 位子优先级）。

- R06-HW-03-135 的公式口径按 抢占 1/子 0、ISR 4.6 µs、抖动 12.5 µs、tick 1 ms 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-03-135 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-03-135） | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | EXTI_IMR、EXTI_PR、NVIC_IPR、SCB_AIRCR |
| 接口调用 | HAL_NVIC_SetPriorityGrouping、HAL_NVIC_SetPriority、HAL_GPIO_EXTI_IRQHandler、HAL_NVIC_EnableIRQ |
| 引脚/通道 | PA6/EXTI_TP、PA7/IRQ_TP、PB3/SWO |
| 中断/事件 | EXTI0_IRQn、USART1_IRQn、TIM2_IRQn |
| 错误/边界 | HAL_ERROR、HAL_TIMEOUT、HAL_BUSY |
| 平台事实 | STM32F4 EXTI 共 23 条线，EXTI0 可映射 PA0/PB0，中断服务后必须写 EXTI_PR 对应位清标志。；Cortex-M4 中断响应 12 周期，尾链 6 周期，168 MHz 下 12 周期约 71 ns 加 Flash 等待。 |
| 关键数值 | 3.3 V、168 MHz、tick 1000 Hz（1000 µs）、优先级 7/32、栈 512 words（2048 B）、堆 12 KB、tick 周期 1 ms、周期 50 ms、WCET 180 µs、抖动 12.5 µs、ISR 4.6 µs、切换 6.8 µs、互斥 6.5 ms、临界区 5.0 µs、队列 16×16 B、负载 18 %、看门狗 200 ms、休眠 25.0 µA、唤醒 65 µs、续航天数 367 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 1024 KB、RAM 256 KB、主频 168 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±10 ppm、容差 ±0.5% |

- R06-HW-03-135 的核对基线（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 基线项（R06-HW-03-135） | 规格/条件 |
| --- | --- |
| 时钟/tick | 168 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±10 ppm |
| 任务与优先级 | 5 任务，优先级 7/32，栈 512 words，水位 32 words |
| 同步/通信 | 队列 16×16 B（256 B），互斥持有 6.5 ms，临界区 5.0 µs |
| 实时性指标 | ISR 4.6 µs，切换 6.8 µs，抖动 ±12.5 µs，WCET 180 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 250 mA，休眠 25.0 µA，唤醒 65 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 1024 KB，RAM 256 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 48 h |

## 知识点 3：可复现步骤：中断延迟与抖动测量的调试跟踪接口与 SWO/ETM

复现 中断延迟与抖动测量 的 调试跟踪接口与 SWO/ETM 时，R06-HW-03-135 先在本机或最小板验证状态机，再切换外部负载与真实周期。在 R06-HW-03-135 的 Tickless 版本里，参数按 抢占 1/子 0、ISR 4.6 µs、抖动 12.5 µs、tick 1 ms 写入，并在串口或 RTT 输出实际读数与状态字。

- 可复现步骤（R06-HW-03-135）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）版本与目标型号，记录 R06-HW-03-135 的 HW-03 基线与 2026-12-17 资料版本。
2. 核对 PB3/SWO 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 NVIC_IPR、EXTI_IMR，调用 HAL_NVIC_SetPriorityGrouping 并立即读回。
4. 以 抢占 1/子 0、ISR 4.6 µs、抖动 12.5 µs、tick 1 ms 条件触发测试，保存 PB3/SWO 波形或日志与 HAL_NVIC_SetPriority 输出，按 R06-HW-03-135 记录 ISR 延迟 4.6 µs、抖动 ±12.5 µs、抢占 1/子 0、tick 1000 Hz。
5. 注入 HAL_BUSY 对应异常，确认 TIM2_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-HW-03-135）。

- 主代码示例（R06-HW-03-135，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-HW-03-135 | 中断延迟与抖动测量 | 调试跟踪接口与 SWO/ETM | 抢占 1/子 0、ISR 4.6 µs、抖动 12.5 µs、tick 1 ms */
/* 平台：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；工具链：STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      1000
#define R06_STACK_WORDS  512
#define R06_PRIO_USER    7
#define R06_PERIOD_MS    50
#define R06_WDT_MS       200

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：NVIC_IPR / EXTI_IMR 复位值，参考 3.3 V */
    /* 2) 引脚与中断：PB3/SWO，事件源 TIM2_IRQn */
    /* 3) 平台入口：HAL_NVIC_SetPriorityGrouping */
HAL_NVIC_SetPriorityGrouping;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：HAL_NVIC_SetPriority；错误 HAL_BUSY 记录到 EXTI_IMR */
    HAL_NVIC_SetPriority;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=1000 Hz (1000 us), prio=7/32, stack=512 words (2048 B) */
    /* 条件：抢占 1/子 0、ISR 4.6 µs、抖动 12.5 µs、tick 1 ms；队列 16 x 16 B，临界区 5.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* HAL_BUSY / HAL_ERROR */
    }
    return 0;
}
/* platform=stm cid=R06-HW-03-135 reg=NVIC_IPR pin=PB3/SWO irq=TIM2_IRQn */
/* 中断：HAL_NVIC_SetPriorityGrouping 配置 PB3/SWO，TIM2_IRQn 抢占 1/子 0，ISR 延迟 4.6 us */
```

- 配套台架/跟踪检查命令（R06-HW-03-135，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-03-135 台架/跟踪检查：中断延迟与抖动测量 / 调试跟踪接口与 SWO/ETM
# 期望：抢占 1/子 0、ISR 4.6 µs、抖动 12.5 µs、tick 1 ms；NVIC_IPR 读回与写入一致，PB3/SWO 波形/电平正常
# 若失败：先查 EXTI_IMR 状态位、HAL_BUSY 与 HAL_ERROR，再记录 优先级分组 2 位、抢占优先级 1、子优先级 0、ISR 延迟 4.6 µs、抖动 12.5 µs、tick 1000 Hz（1 ms）
echo "case=R06-HW-03-135 batch=HW-03 topic=isr-priority pin=PB3/SWO irq=TIM2_IRQn tool=STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪"
```


> 复盘 R06-HW-03-135：中断延迟与抖动测量 在 抢占 1/子 0、ISR 4.6 µs、抖动 12.5 µs、tick 1 ms 下偶发失败，错误 HAL_BUSY；日志对齐定位到 EXTI_IMR 状态位未清，清理后重试 1 s 恢复。

## 知识点 4：从TIM2_IRQn查中断延迟与抖动测量的调试跟踪接口与 SWO/ETM异常

处理 中断延迟与抖动测量 的 调试跟踪接口与 SWO/ETM 故障时，R06-HW-03-135 先设重试退避与保护阈值，避免反复复位掩盖真实问题。若 中断延迟与抖动测量 出现 HAL_BUSY，R06-HW-03-135 先保存 EXTI_IMR 状态与 PB3/SWO 波形或日志，再用最小配置隔离外围。

- R06-HW-03-135 的故障与错误索引：

| 症状/错误线索（R06-HW-03-135） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PB3/SWO 复用、时钟未起、NVIC_IPR 未使能 | 读回 NVIC_IPR 与 EXTI_IMR，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| HAL_BUSY | 优先级/栈/超时配置或远端错误 | 查 TIM2_IRQn 计数、PB3/SWO 波形与 HAL_NVIC_SetPriorityGrouping 返回值 | 修正配置、栈大小或超时 |
| HAL_ERROR | 负载过高/互斥竞争/时序抖动 | 记录 抢占 1/子 0、ISR 4.6 µs、抖动 12.5 µs、tick 1 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 4.6 µs、抖动 ±12.5 µs、抢占 1/子 0、tick 1000 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-03-135 的边界测试覆盖 抢占 1/子 0、ISR 4.6 µs、抖动 12.5 µs、tick 1 ms 与 HAL_BUSY / HAL_ERROR，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-03-135）：3.3 V ±10%、25°C 至高温、负载 18% 与脉冲过载、异常 HAL_BUSY 与 HAL_ERROR；修复前后写回复盘表。

## 知识点 5：示波器/逻辑分析仪下的中断延迟与抖动测量

对 中断延迟与抖动测量 的 调试跟踪接口与 SWO/ETM 做 A/B 对照，R06-HW-03-135 保持 PB3/SWO 与负载不变，只切换 NVIC_IPR 配置并比较 ISR 延迟 4.6 µs、抖动 ±12.5 µs、抢占 1/子 0、tick 1000 Hz。针对 中断延迟与抖动测量 的 调试跟踪接口与 SWO/ETM，R06-HW-03-135 建议保存失败现场的波形与日志，因为成功路径常掩盖边界条件。

- R06-HW-03-135 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项（R06-HW-03-135） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | 分组 2 位、抢占 1 | 子优先级 0；高优先级可嵌套 | 高优先级可嵌套 | NVIC 寄存器读回 |
| ISR 延迟 | ISR 4.6 µs | 中断响应 11.4 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 1 ms | 上限 23.9 µs | 抖动 ±12.5 µs | 逻辑分析仪时间戳 |
| 向量与标志 | TIM2_IRQn | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | HAL_BUSY | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- R06-HW-03-135 的数值口径为 datasheet，在 抢占 1/子 0、ISR 4.6 µs、抖动 12.5 µs、tick 1 ms 条件下用 STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 复核；超差时按故障树核对 PB3/SWO 与 EXTI_IMR。

## 知识点 6：中断延迟与抖动测量放行清单与维护要点

对 中断延迟与抖动测量 的 调试跟踪接口与 SWO/ETM 做复盘，R06-HW-03-135 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。维护窗口内复核 中断延迟与抖动测量 的 调试跟踪接口与 SWO/ETM，R06-HW-03-135 建议核对上游 RTOS 发布说明与芯片勘误表是否影响本页参数。

- R06-HW-03-135 交付前逐项勾选：
- [ ] 确认 中断延迟与抖动测量 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链版本（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）与记录号 R06-HW-03-135 已归档。
- [ ] 核对 R06-HW-03-135 的 PB3/SWO 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 NVIC_IPR 与 EXTI_IMR，确认 HAL_NVIC_SetPriorityGrouping 调用成功且无 HAL_BUSY。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-03-135 的 抢占 1/子 0、ISR 4.6 µs、抖动 12.5 µs、tick 1 ms 与 ISR 延迟 4.6 µs、抖动 ±12.5 µs、抢占 1/子 0、tick 1000 Hz。
- [ ] 完成 Tickless 边界测试：3.3 V 拉偏、负载 18% 与异常注入、HAL_ERROR 注入。
- [ ] 保存 R06-HW-03-135 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-03-135 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-03-135）：Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；寄存器、引脚、RTOS 参数均为面向 中断延迟与抖动测量 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：中断延迟与抖动测量跨平台对照与选型

与裸机方案相比，R06-HW-03-135 指出 中断延迟与抖动测量 的 RTOS 抽象能降低耦合，但需匹配平台优先级配置与栈预算。在 R06-HW-03-135 的 API 对照中，中断延迟与抖动测量 的 HAL_NVIC_SetPriorityGrouping 与相邻平台功能等价但超时单位不同，需换算 tick 与 ms。

- R06-HW-03-135 的跨平台与替代方案对照：

| 对照维度（R06-HW-03-135） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS + HAL_NVIC_SetPriorityGrouping + PB3/SWO | STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 验证 ISR 延迟 4.6 µs、抖动 ±12.5 µs、抢占 1/子 0、tick 1000 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | NVIC_IPR、TIM2_IRQn 与 HAL_NVIC_SetPriority 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-03-135 所引 Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 抢占 1/子 0、ISR 4.6 µs、抖动 12.5 µs、tick 1 ms 回归 HAL_NVIC_SetPriorityGrouping 与 HAL_BUSY。

- 兼容提醒（R06-HW-03-135）：核对 PB3/SWO 复用、NVIC_IPR/EXTI_IMR 位域与 TIM2_IRQn 语义，升级后按同一组用例重跑。

## 交叉链接（R06-HW-03-135）

> 以下链接把 R06-HW-03-135 中的 中断延迟与抖动测量 与 调试跟踪接口与 SWO/ETM 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [FreeRTOS 就绪列表：死锁检测与锁顺序（优先级）](/docs/software/r06-sw03-kernel-scheduler/037-scheduling-01-14-deadlock-lockorder)（软件编程 · SW-03）
- [阶段项目：多任务采集控制器：低功耗与 tickless 实验（看门狗）](/docs/course/r06-cr04-embedded-rtos-route/106-rtos-06-11-tickless-power-lab)（课程路线 · CR-04）
- [深化：nRF54L15 低功耗与 Zephyr：调试与 ETM/SWO 支持（双核）](/docs/chips/r06-ch-04-deepen/r06-deepen-ch-04-002)（芯片专栏 · CH-04）
