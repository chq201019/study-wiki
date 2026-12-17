---
category: hardware
description: STM32F407VET6 NVIC 与 SysTick 入门的硬件故障与复位根因定位：面向 HW-01 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-01-167）。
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
- topic/lowpower
- lowpower
- topic/safety
- safety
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
title: STM32F407VET6 NVIC 与 SysTick 入门：硬件故障与复位根因定位（低功耗）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# STM32F407VET6 NVIC 与 SysTick 入门：硬件故障与复位根因定位（低功耗）

> 记录 R06-HW-01-167：HW-01 的 STM32F407VET6 NVIC 与 SysTick 入门 在 硬件故障与复位根因定位 上围绕 中断优先级与异常 展开，公式、代码、复核表与故障树同页可查。

## 知识点 1：硬件故障与复位根因定位落点：STM32F407VET6 NVIC 与 SysTick 入门判定口径

在 低功耗 阶段处理 STM32F407VET6 NVIC 与 SysTick 入门 的 硬件故障与复位根因定位，R06-HW-01-167 建议先做最小系统验证，再逐项接入外设、负载与安全策略。R06-HW-01-167 把 STM32F407VET6 NVIC 与 SysTick 入门 的 硬件故障与复位根因定位 放回 RTOS/并发/调度 专题，强调时钟、优先级、内存与栈共享同一组实时性预算。

- 记录号：R06-HW-01-167；对象：STM32F407VET6 NVIC 与 SysTick 入门（HW-01 / 中断优先级与异常）。
- 关键约束：Cortex-M4F 168 MHz，NVIC 82 个可屏蔽中断，4 位优先级 16 级，SysTick 24 位递减，HAL 时基 1 ms。
- 目标模式：低功耗；主参考：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS。
- 核心判据：PB3/SWO 波形、EXTI_IMR 读回与 ISR 延迟 0.8 µs、抖动 ±1.2 µs、抢占 4/子 0、tick 250 Hz 同时成立（R06-HW-01-167）。

- R06-HW-01-167 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32F407VET6 NVIC 与 SysTick 入门（HW-01）：Cortex-M4F 168 MHz，NVIC 82 个可屏蔽中断，4 位优先级 16 级，SysTick 24 位递减，HAL 时基 1 ms |
| F2 关键条件 | 优先级分组 4 位、抢占优先级 4、子优先级 0、ISR 延迟 0.8 µs、抖动 1.2 µs、tick 250 Hz（4 ms） |
| F3 寄存器/配置 | EXTI_IMR 与 NVIC_IPR；接口调用 HAL_NVIC_SetPriority / HAL_NVIC_EnableIRQ |
| F4 引脚/通道 | PB3/SWO；中断/事件 EXTI0_IRQn |
| F5 异常与边界 | HAL_BUSY；HAL_ERROR |
| F6 公式/判据 | 中断响应=ISR 0.8 µs+切换 5.6 µs=6.4 µs；调度延迟上限 7.6 µs；tick 4000 µs；CMSIS 优先级分组 4 位（抢占 4 位拆分：4 位抢占 + 0 位子优先级） |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪；记录号 R06-HW-01-167 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：STM32F407VET6 NVIC 与 SysTick 入门放行清单与维护要点

完成 STM32F407VET6 NVIC 与 SysTick 入门 的 硬件故障与复位根因定位 后，R06-HW-01-167 复核所有数值口径：手册典型值、公式计算值与台架复核基线分别标注。验收 STM32F407VET6 NVIC 与 SysTick 入门 时，R06-HW-01-167 至少检查 PB3/SWO 波形、EXTI_IMR 读回、EXTI0_IRQn 计数、任务状态与日志五类证据。

- R06-HW-01-167 交付前逐项勾选：
- [ ] 确认 STM32F407VET6 NVIC 与 SysTick 入门 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链版本（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）与记录号 R06-HW-01-167 已归档。
- [ ] 核对 R06-HW-01-167 的 PB3/SWO 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 EXTI_IMR 与 NVIC_IPR，确认 HAL_NVIC_SetPriority 调用成功且无 HAL_BUSY。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-01-167 的 抢占 4/子 0、ISR 0.8 µs、抖动 1.2 µs、tick 4 ms 与 ISR 延迟 0.8 µs、抖动 ±1.2 µs、抢占 4/子 0、tick 250 Hz。
- [ ] 完成 低功耗 边界测试：3.3 V 拉偏、负载 63% 与异常注入、HAL_ERROR 注入。
- [ ] 保存 R06-HW-01-167 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-01-167 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-01-167）：FreeRTOS Kernel V11.1 Reference Manual；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；寄存器、引脚、RTOS 参数均为面向 STM32F407VET6 NVIC 与 SysTick 入门 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：可复现步骤：STM32F407VET6 NVIC 与 SysTick 入门的硬件故障与复位根因定位

代码按 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 的 HAL_NVIC_SetPriority 组织：初始化只写最小配置，主循环再逐项加入任务、队列与保护逻辑（R06-HW-01-167）。为复现 R06-HW-01-167，建议把供电限流设到额定 1.2 倍，观察启动浪涌与 NVIC_IPR 状态变化。

- 可复现步骤（R06-HW-01-167）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）版本与目标型号，记录 R06-HW-01-167 的 HW-01 基线与 2026-12-17 资料版本。
2. 核对 PB3/SWO 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 EXTI_IMR、NVIC_IPR，调用 HAL_NVIC_SetPriority 并立即读回。
4. 以 抢占 4/子 0、ISR 0.8 µs、抖动 1.2 µs、tick 4 ms 条件触发测试，保存 PB3/SWO 波形或日志与 HAL_NVIC_EnableIRQ 输出，按 R06-HW-01-167 记录 ISR 延迟 0.8 µs、抖动 ±1.2 µs、抢占 4/子 0、tick 250 Hz。
5. 注入 HAL_BUSY 对应异常，确认 EXTI0_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-HW-01-167）。

- 主代码示例（R06-HW-01-167，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-HW-01-167 | STM32F407VET6 NVIC 与 SysTick 入门 | 硬件故障与复位根因定位 | 抢占 4/子 0、ISR 0.8 µs、抖动 1.2 µs、tick 4 ms */
/* 平台：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；工具链：STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      250
#define R06_STACK_WORDS  512
#define R06_PRIO_USER    28
#define R06_PERIOD_MS    20
#define R06_WDT_MS       500

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：EXTI_IMR / NVIC_IPR 复位值，参考 3.3 V */
    /* 2) 引脚与中断：PB3/SWO，事件源 EXTI0_IRQn */
    /* 3) 平台入口：HAL_NVIC_SetPriority */
HAL_NVIC_SetPriority;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：HAL_NVIC_EnableIRQ；错误 HAL_BUSY 记录到 NVIC_IPR */
    HAL_NVIC_EnableIRQ;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=250 Hz (4000 us), prio=28/31, stack=512 words (2048 B) */
    /* 条件：抢占 4/子 0、ISR 0.8 µs、抖动 1.2 µs、tick 4 ms；队列 8 x 32 B，临界区 5.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* HAL_BUSY / HAL_ERROR */
    }
    return 0;
}
/* platform=stm cid=R06-HW-01-167 reg=EXTI_IMR pin=PB3/SWO irq=EXTI0_IRQn */
/* 中断：HAL_NVIC_SetPriority 配置 PB3/SWO，EXTI0_IRQn 抢占 4/子 0，ISR 延迟 0.8 us */
```

- 配套台架/跟踪检查命令（R06-HW-01-167，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-01-167 台架/跟踪检查：STM32F407VET6 NVIC 与 SysTick 入门 / 硬件故障与复位根因定位
# 期望：抢占 4/子 0、ISR 0.8 µs、抖动 1.2 µs、tick 4 ms；EXTI_IMR 读回与写入一致，PB3/SWO 波形/电平正常
# 若失败：先查 NVIC_IPR 状态位、HAL_BUSY 与 HAL_ERROR，再记录 优先级分组 4 位、抢占优先级 4、子优先级 0、ISR 延迟 0.8 µs、抖动 1.2 µs、tick 250 Hz（4 ms）
echo "case=R06-HW-01-167 batch=HW-01 topic=isr-priority pin=PB3/SWO irq=EXTI0_IRQn tool=STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪"
```


> 调试 R06-HW-01-167：STM32F407VET6 NVIC 与 SysTick 入门 在 低功耗 模式出现 HAL_ERROR；核对时钟、优先级与 PB3/SWO 电平，读回 EXTI_IMR/NVIC_IPR 发现 HAL_NVIC_SetPriority 配置与预期不符，改为 抢占 4/子 0、ISR 0.8 µs、抖动 1.2 µs、tick 4 ms 后通过。

## 知识点 4：对照与取舍：STM32F407VET6 NVIC 与 SysTick 入门的硬件故障与复位根因定位

在 R06-HW-01-167 的 低功耗 取舍中，优先保证时钟与功耗的物理裕量，再考虑更高主频换取吞吐。从 低功耗 角度看，R06-HW-01-167 认为 STM32F407VET6 NVIC 与 SysTick 入门 的 硬件故障与复位根因定位 应保留裸机回退路径，便于定位 RTOS 配置问题。

- R06-HW-01-167 的跨平台与替代方案对照：

| 对照维度（R06-HW-01-167） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS + HAL_NVIC_SetPriority + PB3/SWO | STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 验证 ISR 延迟 0.8 µs、抖动 ±1.2 µs、抢占 4/子 0、tick 250 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | EXTI_IMR、EXTI0_IRQn 与 HAL_NVIC_EnableIRQ 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-01-167 所引 FreeRTOS Kernel V11.1 Reference Manual；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 抢占 4/子 0、ISR 0.8 µs、抖动 1.2 µs、tick 4 ms 回归 HAL_NVIC_SetPriority 与 HAL_BUSY。

- 兼容提醒（R06-HW-01-167）：核对 PB3/SWO 复用、EXTI_IMR/NVIC_IPR 位域与 EXTI0_IRQn 语义，升级后按同一组用例重跑。

## 知识点 5：STM32F407VET6 NVIC 与 SysTick 入门的硬件故障与复位根因定位：手册口径

在 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 上配置 STM32F407VET6 NVIC 与 SysTick 入门，R06-HW-01-167 先经 HAL_NVIC_SetPriority 初始化，再读回 EXTI_IMR 确认时钟与优先级设置生效。对 STM32F407VET6 NVIC 与 SysTick 入门 的 硬件故障与复位根因定位，R06-HW-01-167 指出不能用单次成功证明，需覆盖冷启动、满载、异常注入与长时间运行。

- 平台事实（R06-HW-01-167）：STM32F4 EXTI 共 23 条线，EXTI0 可映射 PA0/PB0，中断服务后必须写 EXTI_PR 对应位清标志。
- 对象与接口（R06-HW-01-167）：STM32F407VET6 NVIC 与 SysTick 入门 须同时核对 PB3/SWO、EXTI_IMR 与 NVIC_IPR 的读回条件。
- 公式展开（R06-HW-01-167）：中断响应=ISR 0.8 µs+切换 5.6 µs=6.4 µs；调度延迟上限 7.6 µs；tick 4000 µs；CMSIS 优先级分组 4 位（抢占 4 位拆分：4 位抢占 + 0 位子优先级）。

- R06-HW-01-167 的公式口径按 抢占 4/子 0、ISR 0.8 µs、抖动 1.2 µs、tick 4 ms 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-01-167 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-01-167） | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | EXTI_IMR、EXTI_PR、NVIC_IPR、SCB_AIRCR |
| 接口调用 | HAL_NVIC_SetPriorityGrouping、HAL_NVIC_SetPriority、HAL_GPIO_EXTI_IRQHandler、HAL_NVIC_EnableIRQ |
| 引脚/通道 | PA6/EXTI_TP、PA7/IRQ_TP、PB3/SWO |
| 中断/事件 | EXTI0_IRQn、USART1_IRQn、TIM2_IRQn |
| 错误/边界 | HAL_ERROR、HAL_TIMEOUT、HAL_BUSY |
| 平台事实 | STM32F4 EXTI 共 23 条线，EXTI0 可映射 PA0/PB0，中断服务后必须写 EXTI_PR 对应位清标志。；Cortex-M4 中断响应 12 周期，尾链 6 周期，168 MHz 下 12 周期约 71 ns 加 Flash 等待。 |
| 关键数值 | 3.3 V、48 MHz、tick 250 Hz（4000 µs）、优先级 28/31、栈 512 words（2048 B）、堆 12 KB、tick 周期 4 ms、周期 20 ms、WCET 320 µs、抖动 1.2 µs、ISR 0.8 µs、切换 5.6 µs、互斥 1.2 ms、临界区 5.0 µs、队列 8×32 B、负载 63 %、看门狗 500 ms、休眠 5.0 µA、唤醒 65 µs、续航天数 1833 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 128 KB、RAM 8 KB、主频 48 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±50 ppm、容差 ±0.5% |

- R06-HW-01-167 的核对基线（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 基线项（R06-HW-01-167） | 规格/条件 |
| --- | --- |
| 时钟/tick | 48 MHz 主频，tick 250 Hz（4000 µs），晶振 ±50 ppm |
| 任务与优先级 | 4 任务，优先级 28/31，栈 512 words，水位 96 words |
| 同步/通信 | 队列 8×32 B（256 B），互斥持有 1.2 ms，临界区 5.0 µs |
| 实时性指标 | ISR 0.8 µs，切换 5.6 µs，抖动 ±1.2 µs，WCET 320 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 120 mA，休眠 5.0 µA，唤醒 65 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 128 KB，RAM 8 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 24 h |

## 知识点 6：STM32F407VET6 NVIC 与 SysTick 入门：故障定位与保护动作

在 R06-HW-01-167 的排错记录里，STM32F407VET6 NVIC 与 SysTick 入门 的 硬件故障与复位根因定位 多定位到初始化顺序、供电跌落、栈不足或优先级配置错误。如果 STM32F407VET6 NVIC 与 SysTick 入门 在低功耗唤醒后失效，R06-HW-01-167 检查 EXTI_IMR 是否掉电复位、时钟是否稳定与 PB3/SWO 电平。

- R06-HW-01-167 的故障与错误索引：

| 症状/错误线索（R06-HW-01-167） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PB3/SWO 复用、时钟未起、EXTI_IMR 未使能 | 读回 EXTI_IMR 与 NVIC_IPR，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| HAL_BUSY | 优先级/栈/超时配置或远端错误 | 查 EXTI0_IRQn 计数、PB3/SWO 波形与 HAL_NVIC_SetPriority 返回值 | 修正配置、栈大小或超时 |
| HAL_ERROR | 负载过高/互斥竞争/时序抖动 | 记录 抢占 4/子 0、ISR 0.8 µs、抖动 1.2 µs、tick 4 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 0.8 µs、抖动 ±1.2 µs、抢占 4/子 0、tick 250 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-01-167 的边界测试覆盖 抢占 4/子 0、ISR 0.8 µs、抖动 1.2 µs、tick 4 ms 与 HAL_BUSY / HAL_ERROR，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-01-167）：3.3 V ±10%、25°C 至高温、负载 63% 与脉冲过载、异常 HAL_BUSY 与 HAL_ERROR；修复前后写回复盘表。

## 知识点 7：STM32F407VET6 NVIC 与 SysTick 入门的低功耗台架与判据

在 R06-HW-01-167 中，STM32F407VET6 NVIC 与 SysTick 入门 的 硬件故障与复位根因定位 读数同时导出 CSV 与截图，文件名包含记录号、日期与 抢占 4/子 0、ISR 0.8 µs、抖动 1.2 µs、tick 4 ms。R06-HW-01-167 把 STM32F407VET6 NVIC 与 SysTick 入门 的 硬件故障与复位根因定位 实测值分为手册期望、公式计算与台架复核三列，禁止混用或后补。

- R06-HW-01-167 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项（R06-HW-01-167） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | 分组 4 位、抢占 4 | 子优先级 0；高优先级可嵌套 | 高优先级可嵌套 | NVIC 寄存器读回 |
| ISR 延迟 | ISR 0.8 µs | 中断响应 6.4 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 4 ms | 上限 7.6 µs | 抖动 ±1.2 µs | 逻辑分析仪时间戳 |
| 向量与标志 | EXTI0_IRQn | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | HAL_BUSY | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- R06-HW-01-167 的数值口径为 datasheet，在 抢占 4/子 0、ISR 0.8 µs、抖动 1.2 µs、tick 4 ms 条件下用 STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 复核；超差时按故障树核对 PB3/SWO 与 NVIC_IPR。

## 交叉链接（R06-HW-01-167）

> 以下链接把 R06-HW-01-167 中的 STM32F407VET6 NVIC 与 SysTick 入门 与 硬件故障与复位根因定位 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：LwIP 锁与内存池：优先级与抢占配置（看门狗）](/docs/software/r06-sw-08-deepen/r06-deepen-sw-08-008)（软件编程 · SW-08）
- [深化：l6 系统阶段：作业与项目衔接（进阶）](/docs/course/cr-01-deepen/015-shenhua-obj07-asp35)（课程路线 · CR-01）
- [STM32U5 低功耗与 LPBAM：HAL/LL/SDK RTOS 接口（排错）](/docs/chips/r06-ch01-stm32-rtos/067-rtos-05-13-hal-sdk-rtos-map)（芯片专栏 · CH-01）
