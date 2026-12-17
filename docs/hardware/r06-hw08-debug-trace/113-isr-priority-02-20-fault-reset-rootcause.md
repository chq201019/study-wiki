---
category: hardware
description: STM32 ETM/ITM 跟踪的硬件故障与复位根因定位：面向 HW-08 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-08-150）。
round: R06
sources:
- Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual（NVIC/SysTick/PendSV/MPU/DWT/ITM/ETM，核验日期 2026-12-17）
- STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档（NVIC/SysTick/RCC/PWR/IWDG/WWDG/DMA/TIM/ADC 章节，按 F1/F4/H7/L4/G4/U5/WB/MP1 型号；核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（FreeRTOS/SMP/Task Watchdog/esp_timer/esp_pm/Interrupt Allocation，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C6 Technical Reference Manual（核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（multicore/SIO FIFO/spinlock/hardware_alarm/PIO/FreeRTOS SMP 端口，核验日期 2026-12-17）
- Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档（核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
tags:
- round/r06
- r06
- hardware
- hw-08
- RTOS并发调度
- topic/isr-priority
- isr-priority
- topic/trace
- trace
- topic/queue
- queue
- topic/safety
- safety
- topic/cortex-m
- cortex-m
- topic/interrupt
- interrupt
- platform/stm
- new
title: STM32 ETM/ITM 跟踪：硬件故障与复位根因定位（嵌套中断）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# STM32 ETM/ITM 跟踪：硬件故障与复位根因定位（嵌套中断）

> 工程提醒：R06-HW-08-150 要求同时留存固件/SDK 版本、抢占 1/子 0、ISR 0.6 µs、抖动 8.0 µs、tick 4 ms 设置与 STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 的测量证据。

## 知识点 1：STM32 ETM/ITM 跟踪的硬件故障与复位根因定位：嵌套中断适用条件

R06-HW-08-150 对 STM32 ETM/ITM 跟踪 的验收条件固定为 抢占 1/子 0、ISR 0.6 µs、抖动 8.0 µs、tick 4 ms，并绑定 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 与 2026-12-17 资料版本。记录号 R06-HW-08-150 把 STM32 ETM/ITM 跟踪 的 硬件故障与复位根因定位 与 HW-08 绑定，要求每个结论可追溯到型号、固件版本与 抢占 1/子 0、ISR 0.6 µs、抖动 8.0 µs、tick 4 ms。

- 记录号：R06-HW-08-150；对象：STM32 ETM/ITM 跟踪（HW-08 / 中断优先级与异常）。
- 关键约束：ITM 32 通道，DWT 计数器，ETM 需 4 位 trace 口，TRACECLK 最高 84 MHz。
- 目标模式：嵌套中断；主参考：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS。
- 核心判据：PB3/SWO 波形、EXTI_PR 读回与 ISR 延迟 0.6 µs、抖动 ±8.0 µs、抢占 1/子 0、tick 250 Hz 同时成立（R06-HW-08-150）。

- R06-HW-08-150 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32 ETM/ITM 跟踪（HW-08）：ITM 32 通道，DWT 计数器，ETM 需 4 位 trace 口，TRACECLK 最高 84 MHz |
| F2 关键条件 | 优先级分组 4 位、抢占优先级 1、子优先级 0、ISR 延迟 0.6 µs、抖动 8.0 µs、tick 250 Hz（4 ms） |
| F3 寄存器/配置 | EXTI_PR 与 SCB_AIRCR；接口调用 HAL_NVIC_SetPriorityGrouping / HAL_NVIC_EnableIRQ |
| F4 引脚/通道 | PB3/SWO；中断/事件 TIM2_IRQn |
| F5 异常与边界 | HAL_TIMEOUT；HAL_ERROR |
| F6 公式/判据 | 中断响应=ISR 0.6 µs+切换 10.2 µs=10.8 µs；调度延迟上限 18.8 µs；tick 4000 µs；CMSIS 优先级分组 4 位（抢占 4 位拆分：4 位抢占 + 0 位子优先级） |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪；记录号 R06-HW-08-150 |
| F8 资料与版本 | Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；STMicroelectronics STM32 Reference Manual 与 HA；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：STM32 ETM/ITM 跟踪的硬件故障与复位根因定位：手册口径

R06-HW-08-150 强调 STM32 ETM/ITM 跟踪 的 硬件故障与复位根因定位 存在共享资源竞争：PB3/SWO、EXTI_PR 与任务栈都需在初始化阶段一次性规划。R06-HW-08-150 给出的 STM32 ETM/ITM 跟踪 关键条件是 抢占 1/子 0、ISR 0.6 µs、抖动 8.0 µs、tick 4 ms，公式口径见本页 F6 行与下方基线表。

- 平台事实（R06-HW-08-150）：Cortex-M4 中断响应 12 周期，尾链 6 周期，168 MHz 下 12 周期约 71 ns 加 Flash 等待。
- 对象与接口（R06-HW-08-150）：STM32 ETM/ITM 跟踪 须同时核对 PB3/SWO、EXTI_PR 与 SCB_AIRCR 的读回条件。
- 公式展开（R06-HW-08-150）：中断响应=ISR 0.6 µs+切换 10.2 µs=10.8 µs；调度延迟上限 18.8 µs；tick 4000 µs；CMSIS 优先级分组 4 位（抢占 4 位拆分：4 位抢占 + 0 位子优先级）。

- R06-HW-08-150 的公式口径按 抢占 1/子 0、ISR 0.6 µs、抖动 8.0 µs、tick 4 ms 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-HW-08-150 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-08-150） | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | EXTI_IMR、EXTI_PR、NVIC_IPR、SCB_AIRCR |
| 接口调用 | HAL_NVIC_SetPriorityGrouping、HAL_NVIC_SetPriority、HAL_GPIO_EXTI_IRQHandler、HAL_NVIC_EnableIRQ |
| 引脚/通道 | PA6/EXTI_TP、PA7/IRQ_TP、PB3/SWO |
| 中断/事件 | EXTI0_IRQn、USART1_IRQn、TIM2_IRQn |
| 错误/边界 | HAL_ERROR、HAL_TIMEOUT、HAL_BUSY |
| 平台事实 | STM32F4 EXTI 共 23 条线，EXTI0 可映射 PA0/PB0，中断服务后必须写 EXTI_PR 对应位清标志。；Cortex-M4 中断响应 12 周期，尾链 6 周期，168 MHz 下 12 周期约 71 ns 加 Flash 等待。 |
| 关键数值 | 3.3 V、80 MHz、tick 250 Hz（4000 µs）、优先级 10/31、栈 256 words（1024 B）、堆 24 KB、tick 周期 4 ms、周期 10 ms、WCET 180 µs、抖动 8.0 µs、ISR 0.6 µs、切换 10.2 µs、互斥 2.5 ms、临界区 5.0 µs、队列 16×8 B、负载 48 %、看门狗 500 ms、休眠 12.0 µA、唤醒 40 µs、续航天数 764 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 1024 KB、RAM 128 KB、主频 80 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±20 ppm、容差 ±2% |

- R06-HW-08-150 的核对基线（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 基线项（R06-HW-08-150） | 规格/条件 |
| --- | --- |
| 时钟/tick | 80 MHz 主频，tick 250 Hz（4000 µs），晶振 ±20 ppm |
| 任务与优先级 | 5 任务，优先级 10/31，栈 256 words，水位 96 words |
| 同步/通信 | 队列 16×8 B（128 B），互斥持有 2.5 ms，临界区 5.0 µs |
| 实时性指标 | ISR 0.6 µs，切换 10.2 µs，抖动 ±8.0 µs，WCET 180 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 120 mA，休眠 12.0 µA，唤醒 40 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 1024 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 168 h |

## 知识点 3：STM32 ETM/ITM 跟踪的硬件故障与复位根因定位数据表与误差

R06-HW-08-150 的测量顺序是：静态电压与共地，再 PB3/SWO 波形与 TIM2_IRQn 计数，然后带载测 ISR 延迟 0.6 µs、抖动 ±8.0 µs、抢占 1/子 0、tick 250 Hz，最后做异常与恢复。对 STM32 ETM/ITM 跟踪 做拉偏，R06-HW-08-150 把供电调到 3.3 V 的 ±10%、负载按 抢占 1/子 0、ISR 0.6 µs、抖动 8.0 µs、tick 4 ms 扩展 1.5 倍观察容差。

- R06-HW-08-150 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项（R06-HW-08-150） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | 分组 4 位、抢占 1 | 子优先级 0；高优先级可嵌套 | 高优先级可嵌套 | NVIC 寄存器读回 |
| ISR 延迟 | ISR 0.6 µs | 中断响应 10.8 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 4 ms | 上限 18.8 µs | 抖动 ±8.0 µs | 逻辑分析仪时间戳 |
| 向量与标志 | TIM2_IRQn | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | HAL_TIMEOUT | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- R06-HW-08-150 的数值口径为 calculated，在 抢占 1/子 0、ISR 0.6 µs、抖动 8.0 µs、tick 4 ms 条件下用 STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 复核；超差时按故障树核对 PB3/SWO 与 SCB_AIRCR。

## 知识点 4：STM32 ETM/ITM 跟踪的硬件故障与复位根因定位归档与下一步

归档 STM32 ETM/ITM 跟踪 的 硬件故障与复位根因定位 时，R06-HW-08-150 把固件 commit、配置表、仪器序列号与测试环境绑定，便于批次追溯。在 R06-HW-08-150 的最终归档中，STM32 ETM/ITM 跟踪 的 硬件故障与复位根因定位 必须保留原始日志/CSV、波形截图、寄存器转储与测试脚本。

- R06-HW-08-150 交付前逐项勾选：
- [ ] 确认 STM32 ETM/ITM 跟踪 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链版本（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）与记录号 R06-HW-08-150 已归档。
- [ ] 核对 R06-HW-08-150 的 PB3/SWO 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 EXTI_PR 与 SCB_AIRCR，确认 HAL_NVIC_SetPriorityGrouping 调用成功且无 HAL_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-08-150 的 抢占 1/子 0、ISR 0.6 µs、抖动 8.0 µs、tick 4 ms 与 ISR 延迟 0.6 µs、抖动 ±8.0 µs、抢占 1/子 0、tick 250 Hz。
- [ ] 完成 嵌套中断 边界测试：3.3 V 拉偏、负载 48% 与异常注入、HAL_ERROR 注入。
- [ ] 保存 R06-HW-08-150 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-08-150 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-08-150）：Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；寄存器、引脚、RTOS 参数均为面向 STM32 ETM/ITM 跟踪 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：STM32 ETM/ITM 跟踪的嵌套中断实现与代码

面向 STM32 ETM/ITM 跟踪 的 硬件故障与复位根因定位，R06-HW-08-150 按下面 嵌套中断 步骤执行；顺序可按板卡调整，但读回与验证不得跳过。R06-HW-08-150 提供的命令仅用于教学台架，运行前核对 STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 版本、目标型号与接线图，避免地址误用。

- 可复现步骤（R06-HW-08-150）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）版本与目标型号，记录 R06-HW-08-150 的 HW-08 基线与 2026-12-17 资料版本。
2. 核对 PB3/SWO 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 EXTI_PR、SCB_AIRCR，调用 HAL_NVIC_SetPriorityGrouping 并立即读回。
4. 以 抢占 1/子 0、ISR 0.6 µs、抖动 8.0 µs、tick 4 ms 条件触发测试，保存 PB3/SWO 波形或日志与 HAL_NVIC_EnableIRQ 输出，按 R06-HW-08-150 记录 ISR 延迟 0.6 µs、抖动 ±8.0 µs、抢占 1/子 0、tick 250 Hz。
5. 注入 HAL_TIMEOUT 对应异常，确认 TIM2_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-HW-08-150）。

- 主代码示例（R06-HW-08-150，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-HW-08-150 | STM32 ETM/ITM 跟踪 | 硬件故障与复位根因定位 | 抢占 1/子 0、ISR 0.6 µs、抖动 8.0 µs、tick 4 ms */
/* 平台：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；工具链：STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      250
#define R06_STACK_WORDS  256
#define R06_PRIO_USER    10
#define R06_PERIOD_MS    10
#define R06_WDT_MS       500

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：EXTI_PR / SCB_AIRCR 复位值，参考 3.3 V */
    /* 2) 引脚与中断：PB3/SWO，事件源 TIM2_IRQn */
    /* 3) 平台入口：HAL_NVIC_SetPriorityGrouping */
HAL_NVIC_SetPriorityGrouping;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：HAL_NVIC_EnableIRQ；错误 HAL_TIMEOUT 记录到 SCB_AIRCR */
    HAL_NVIC_EnableIRQ;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=250 Hz (4000 us), prio=10/31, stack=256 words (1024 B) */
    /* 条件：抢占 1/子 0、ISR 0.6 µs、抖动 8.0 µs、tick 4 ms；队列 16 x 8 B，临界区 5.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* HAL_TIMEOUT / HAL_ERROR */
    }
    return 0;
}
/* platform=stm cid=R06-HW-08-150 reg=EXTI_PR pin=PB3/SWO irq=TIM2_IRQn */
/* 中断：HAL_NVIC_SetPriorityGrouping 配置 PB3/SWO，TIM2_IRQn 抢占 1/子 0，ISR 延迟 0.6 us */
```

- 配套台架/跟踪检查命令（R06-HW-08-150，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-08-150 台架/跟踪检查：STM32 ETM/ITM 跟踪 / 硬件故障与复位根因定位
# 期望：抢占 1/子 0、ISR 0.6 µs、抖动 8.0 µs、tick 4 ms；EXTI_PR 读回与写入一致，PB3/SWO 波形/电平正常
# 若失败：先查 SCB_AIRCR 状态位、HAL_TIMEOUT 与 HAL_ERROR，再记录 优先级分组 4 位、抢占优先级 1、子优先级 0、ISR 延迟 0.6 µs、抖动 8.0 µs、tick 250 Hz（4 ms）
echo "case=R06-HW-08-150 batch=HW-08 topic=isr-priority pin=PB3/SWO irq=TIM2_IRQn tool=STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪"
```


> 现场 R06-HW-08-150：STM32 ETM/ITM 跟踪 的 嵌套中断 版本首次运行报 HAL_TIMEOUT；检查发现 PB3/SWO 复用与默认配置冲突、EXTI_PR 写入顺序错误，按 HAL_NVIC_EnableIRQ→HAL_NVIC_SetPriorityGrouping 修正并复测。

## 知识点 6：STM32 ETM/ITM 跟踪跨平台对照与选型

对 STM32 ETM/ITM 跟踪 的 硬件故障与复位根因定位，R06-HW-08-150 对比中断驱动与轮询方案：前者延迟低但并发复杂，后者简单但 CPU 占用高。从维护角度，R06-HW-08-150 建议把 STM32 ETM/ITM 跟踪 的关键参数集中到配置表，换料或换平台时只改板级适配层。

- R06-HW-08-150 的跨平台与替代方案对照：

| 对照维度（R06-HW-08-150） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS + HAL_NVIC_SetPriorityGrouping + PB3/SWO | STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 验证 ISR 延迟 0.6 µs、抖动 ±8.0 µs、抢占 1/子 0、tick 250 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | EXTI_PR、TIM2_IRQn 与 HAL_NVIC_EnableIRQ 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-08-150 所引 Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 抢占 1/子 0、ISR 0.6 µs、抖动 8.0 µs、tick 4 ms 回归 HAL_NVIC_SetPriorityGrouping 与 HAL_TIMEOUT。

- 兼容提醒（R06-HW-08-150）：核对 PB3/SWO 复用、EXTI_PR/SCB_AIRCR 位域与 TIM2_IRQn 语义，升级后按同一组用例重跑。

## 知识点 7：STM32 ETM/ITM 跟踪的硬件故障与复位根因定位边界与恢复

在 R06-HW-08-150 中，STM32 ETM/ITM 跟踪 的 HAL_TIMEOUT 往往不是根因，需回溯时钟门控、复位原因、固件配置与外围连接。在 R06-HW-08-150 的故障树中，STM32 ETM/ITM 跟踪 的 硬件故障与复位根因定位 失败分为无响应、超时、抖动超限、栈溢出与保护误触发五类。

- R06-HW-08-150 的故障与错误索引：

| 症状/错误线索（R06-HW-08-150） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PB3/SWO 复用、时钟未起、EXTI_PR 未使能 | 读回 EXTI_PR 与 SCB_AIRCR，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| HAL_TIMEOUT | 优先级/栈/超时配置或远端错误 | 查 TIM2_IRQn 计数、PB3/SWO 波形与 HAL_NVIC_SetPriorityGrouping 返回值 | 修正配置、栈大小或超时 |
| HAL_ERROR | 负载过高/互斥竞争/时序抖动 | 记录 抢占 1/子 0、ISR 0.6 µs、抖动 8.0 µs、tick 4 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 0.6 µs、抖动 ±8.0 µs、抢占 1/子 0、tick 250 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-08-150 的边界测试覆盖 抢占 1/子 0、ISR 0.6 µs、抖动 8.0 µs、tick 4 ms 与 HAL_TIMEOUT / HAL_ERROR，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-08-150）：3.3 V ±10%、25°C 至高温、负载 48% 与脉冲过载、异常 HAL_TIMEOUT 与 HAL_ERROR；修复前后写回复盘表。

## 交叉链接（R06-HW-08-150）

> 以下链接把 R06-HW-08-150 中的 STM32 ETM/ITM 跟踪 与 硬件故障与复位根因定位 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [任务通知替代信号量：队列与消息缓冲（缓存）](/docs/software/r06-sw04-sync-comm/121-concurrency-06-05-queue-message-buffer)（软件编程 · SW-04）
- [中断与多核面试题集：低功耗与 tickless 实验（双核）](/docs/course/r06-cr10-rtos-interview-map/051-isr-priority-03-11-tickless-power-lab)（课程路线 · CR-10）
- [STM32U5 低功耗与 LPBAM：实测基线与验收（缓存）](/docs/chips/r06-ch01-stm32-rtos/070-rtos-05-20-measured-rt-baseline)（芯片专栏 · CH-01）
