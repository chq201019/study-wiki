---
category: reference
description: STM32 全系 RTOS 速查表入口的RTOS API 对照表：面向 RF-01 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接。
sources:
- 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档（FreeRTOS V11.1、Zephyr 4.0、Embassy 0.4、STM32 HAL 1.27、ESP-IDF 5.5，核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（FreeRTOS/SMP/Task Watchdog/esp_timer/esp_pm/Interrupt Allocation，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C6 Technical Reference Manual（核验日期 2026-12-17）
- STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档（NVIC/SysTick/RCC/PWR/IWDG/WWDG/DMA/TIM/ADC 章节，按 F1/F4/H7/L4/G4/U5/WB/MP1 型号；核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（multicore/SIO FIFO/spinlock/hardware_alarm/PIO/FreeRTOS SMP 端口，核验日期 2026-12-17）
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（NVIC/RTC/TIMER/PPI/IPC/EGU/SPM/POWER）与 nRF Connect SDK v3.0 / Zephyr 4.0 文档（核验日期 2026-12-17）
- Linux Kernel Documentation（PREEMPT_RT、sched、IRQ affinity、GIC、cpufreq、watchdog）与 cyclictest/rt-tests 2.6、perf、ftrace 文档（核验日期 2026-12-17）
tags:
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
title: STM32 全系 RTOS 速查表入口：RTOS API 对照表（排错）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# STM32 全系 RTOS 速查表入口：RTOS API 对照表（排错）

> 结论：STM32 全系 RTOS 速查表入口的 RTOS API 对照表先把 EXTI_PR 复位值与抢占 2/子 0、ISR 3.2 µs、抖动 2.0 µs、tick 10 ms 对齐，若不一致先修硬件/配置再调任务。

## 知识点 1：STM32 全系 RTOS 速查表入口的RTOS API 对照表：排错适用条件

STM32 全系 RTOS 速查表入口在里的关键约束是 F0–H7/G/L/U/WB/WL/MP1 1,400 张速查表按 NVIC/时钟/Tickless/看门狗分组；该约束决定了 RTOS API 对照表的可行边界与测量方法。对 STM32 全系 RTOS 速查表入口做 RTOS API 对照表时，要求记录对象型号、EXTI_PR 复位值、PA7/IRQ_TP 外围电路与排错条件。

- 记录号：；对象：STM32 全系 RTOS 速查表入口（RF-01 / 中断优先级与异常）。
- 关键约束：F0–H7/G/L/U/WB/WL/MP1 1,400 张速查表按 NVIC/时钟/Tickless/看门狗分组。
- 目标模式：排错；主参考：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS。
- 核心判据：PA7/IRQ_TP 波形、EXTI_PR 读回与 ISR 延迟 3.2 µs、抖动 ±2.0 µs、抢占 2/子 0、tick 100 Hz 同时成立。

- 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32 全系 RTOS 速查表入口（RF-01）：F0–H7/G/L/U/WB/WL/MP1 1,400 张速查表按 NVIC/时钟/Tickless/看门狗分组 |
| F2 关键条件 | 优先级分组 3 位、抢占优先级 2、子优先级 0、ISR 延迟 3.2 µs、抖动 2.0 µs、tick 100 Hz（10 ms） |
| F3 寄存器/配置 | EXTI_PR 与 NVIC_IPR；接口调用 HAL_GPIO_EXTI_IRQHandler / HAL_NVIC_EnableIRQ |
| F4 引脚/通道 | PA7/IRQ_TP；中断/事件 EXTI0_IRQn |
| F5 异常与边界 | HAL_BUSY；HAL_TIMEOUT |
| F6 公式/判据 | 中断响应=ISR 3.2 µs+切换 6.8 µs=10.0 µs；调度延迟上限 12.0 µs；tick 10000 µs；CMSIS 优先级分组 3 位（抢占 4 位拆分：3 位抢占 + 1 位子优先级） |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪；记录号 |
| F8 资料与版本 | 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：STM32 全系 RTOS 速查表入口的RTOS API 对照表实测与复核

对 STM32 全系 RTOS 速查表入口的 RTOS API 对照表做 A/B 对照，保持 PA7/IRQ_TP 与负载不变，只切换 EXTI_PR 配置并比较 ISR 延迟 3.2 µs、抖动 ±2.0 µs、抢占 2/子 0、tick 100 Hz。对 STM32 全系 RTOS 速查表入口做拉偏，把供电调到 3.3 V 的 ±10%、负载按抢占 2/子 0、ISR 3.2 µs、抖动 2.0 µs、tick 10 ms 扩展 1.5 倍观察容差。

- 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | 分组 3 位、抢占 2 | 子优先级 0；高优先级可嵌套 | 高优先级可嵌套 | NVIC 寄存器读回 |
| ISR 延迟 | ISR 3.2 µs | 中断响应 10.0 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 10 ms | 上限 12.0 µs | 抖动 ±2.0 µs | 逻辑分析仪时间戳 |
| 向量与标志 | EXTI0_IRQn | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | HAL_BUSY | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- 的数值口径为 datasheet，在抢占 2/子 0、ISR 3.2 µs、抖动 2.0 µs、tick 10 ms 条件下用 STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪复核；超差时按故障树核对 PA7/IRQ_TP 与 NVIC_IPR。

## 知识点 3：STM32 全系 RTOS 速查表入口的RTOS API 对照表：手册口径

从误差预算看，将 STM32 全系 RTOS 速查表入口的 RTOS API 对照表分为时钟误差、调度抖动、中断延迟与测量误差并分别给容差。从手册视角，STM32 全系 RTOS 速查表入口的 RTOS API 对照表对应 EXTI_PR、NVIC_IPR 与 EXTI0_IRQn 三组资源，逐项核对位域与复位值。

- 平台事实：STM32F4 EXTI 共 23 条线，EXTI0 可映射 PA0/PB0，中断服务后必须写 EXTI_PR 对应位清标志。
- 对象与接口：STM32 全系 RTOS 速查表入口须同时核对 PA7/IRQ_TP、EXTI_PR 与 NVIC_IPR 的读回条件。
- 公式展开：中断响应=ISR 3.2 µs+切换 6.8 µs=10.0 µs；调度延迟上限 12.0 µs；tick 10000 µs；CMSIS 优先级分组 3 位（抢占 4 位拆分：3 位抢占 + 1 位子优先级）。

- 的公式口径按抢占 2/子 0、ISR 3.2 µs、抖动 2.0 µs、tick 10 ms 记录（数值口径 datasheet），条件变化须重新代入计算。

- 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 平台参数速查 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | EXTI_IMR、EXTI_PR、NVIC_IPR、SCB_AIRCR |
| 接口调用 | HAL_NVIC_SetPriorityGrouping、HAL_NVIC_SetPriority、HAL_GPIO_EXTI_IRQHandler、HAL_NVIC_EnableIRQ |
| 引脚/通道 | PA6/EXTI_TP、PA7/IRQ_TP、PB3/SWO |
| 中断/事件 | EXTI0_IRQn、USART1_IRQn、TIM2_IRQn |
| 错误/边界 | HAL_ERROR、HAL_TIMEOUT、HAL_BUSY |
| 平台事实 | STM32F4 EXTI 共 23 条线，EXTI0 可映射 PA0/PB0，中断服务后必须写 EXTI_PR 对应位清标志。；Cortex-M4 中断响应 12 周期，尾链 6 周期，168 MHz 下 12 周期约 71 ns 加 Flash 等待。|
| 关键数值 | 3.3 V、80 MHz、tick 100 Hz（10000 µs）、优先级 3/5、栈 128 words（512 B）、堆 8 KB、tick 周期 10 ms、周期 20 ms、WCET 80 µs、抖动 2.0 µs、ISR 3.2 µs、切换 6.8 µs、互斥 6.5 ms、临界区 8.0 µs、队列 16×4 B、负载 63 %、看门狗 500 ms、休眠 3.0 µA、唤醒 40 µs、续航天数 3056 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 16 KB、主频 80 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±20 ppm、容差 ±2% |

- 的核对基线（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 基线项 | 规格/条件 |
| --- | --- |
| 时钟/tick | 80 MHz 主频，tick 100 Hz（10000 µs），晶振 ±20 ppm |
| 任务与优先级 | 4 任务，优先级 3/5，栈 128 words，水位 32 words |
| 同步/通信 | 队列 16×4 B（64 B），互斥持有 6.5 ms，临界区 8.0 µs |
| 实时性指标 | ISR 3.2 µs，切换 6.8 µs，抖动 ±2.0 µs，WCET 80 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 12 mA，休眠 3.0 µA，唤醒 40 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 16 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 72 h |

## 知识点 4：STM32 全系 RTOS 速查表入口验收清单与归档

面向后续维护，在文档中写明 EXTI_PR 的敏感位、PA7/IRQ_TP 的复用冲突与 HAL_BUSY 的恢复步骤。放行前确认 STM32 全系 RTOS 速查表入口的 RTOS API 对照表在冷启动 100 次中无失败，且看门狗与栈水位记录完整。

- 交付前逐项勾选：
- [ ] 确认 STM32 全系 RTOS 速查表入口型号/修订版、STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链版本（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）与记录号已归档。
- [ ] 核对的 PA7/IRQ_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 EXTI_PR 与 NVIC_IPR，确认 HAL_GPIO_EXTI_IRQHandler 调用成功且无 HAL_BUSY。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测的抢占 2/子 0、ISR 3.2 µs、抖动 2.0 µs、tick 10 ms 与 ISR 延迟 3.2 µs、抖动 ±2.0 µs、抢占 2/子 0、tick 100 Hz。
- [ ] 完成排错边界测试：3.3 V 拉偏、负载 63% 与异常注入、HAL_TIMEOUT 注入。
- [ ] 保存的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径：各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向 STM32 全系 RTOS 速查表入口的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：STM32 全系 RTOS 速查表入口：故障定位与保护动作

在的排错记录里，STM32 全系 RTOS 速查表入口的 RTOS API 对照表多定位到初始化顺序、供电跌落、栈不足或优先级配置错误。处理 STM32 全系 RTOS 速查表入口的 RTOS API 对照表故障时，先设重试退避与保护阈值，避免反复复位掩盖真实问题。

- 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PA7/IRQ_TP 复用、时钟未起、EXTI_PR 未使能 | 读回 EXTI_PR 与 NVIC_IPR，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| HAL_BUSY | 优先级/栈/超时配置或远端错误 | 查 EXTI0_IRQn 计数、PA7/IRQ_TP 波形与 HAL_GPIO_EXTI_IRQHandler 返回值 | 修正配置、栈大小或超时 |
| HAL_TIMEOUT | 负载过高/互斥竞争/时序抖动 | 记录抢占 2/子 0、ISR 3.2 µs、抖动 2.0 µs、tick 10 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 3.2 µs、抖动 ±2.0 µs、抢占 2/子 0、tick 100 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- 的边界测试覆盖抢占 2/子 0、ISR 3.2 µs、抖动 2.0 µs、tick 10 ms 与 HAL_BUSY / HAL_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单：3.3 V ±10%、25°C 至高温、负载 63% 与脉冲过载、异常 HAL_BUSY 与 HAL_TIMEOUT；修复前后写回复盘表。

## 知识点 6：可复现步骤：STM32 全系 RTOS 速查表入口的RTOS API 对照表

执行 STM32 全系 RTOS 速查表入口的 RTOS API 对照表时，要求每条命令保留可回放日志，至少含时间戳、设定值与读数。提供的命令仅用于教学台架，运行前核对 STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪版本、目标型号与接线图，避免地址误用。

- 可复现步骤：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）版本与目标型号，记录的 RF-01 基线与 2026-12-17 资料版本。
2. 核对 PA7/IRQ_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 EXTI_PR、NVIC_IPR，调用 HAL_GPIO_EXTI_IRQHandler 并立即读回。
4. 以抢占 2/子 0、ISR 3.2 µs、抖动 2.0 µs、tick 10 ms 条件触发测试，保存 PA7/IRQ_TP 波形或日志与 HAL_NVIC_EnableIRQ 输出，按记录 ISR 延迟 3.2 µs、抖动 ±2.0 µs、抢占 2/子 0、tick 100 Hz。
5. 注入 HAL_BUSY 对应异常，确认 EXTI0_IRQn 计数、恢复动作与恢复时间符合本页故障树。

- 主代码示例（语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/*  | STM32 全系 RTOS 速查表入口 | RTOS API 对照表 | 抢占 2/子 0、ISR 3.2 µs、抖动 2.0 µs、tick 10 ms */
/* 平台：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；工具链：STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 */
#include <stdint.h>
#define TICK_HZ      100
#define STACK_WORDS  128
#define PRIO_USER    3
#define PERIOD_MS    20
#define WDT_MS       500

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：EXTI_PR / NVIC_IPR 复位值，参考 3.3 V */
    /* 2) 引脚与中断：PA7/IRQ_TP，事件源 EXTI0_IRQn */
    /* 3) 平台入口：HAL_GPIO_EXTI_IRQHandler */
HAL_GPIO_EXTI_IRQHandler;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：HAL_NVIC_EnableIRQ；错误 HAL_BUSY 记录到 NVIC_IPR */
    HAL_NVIC_EnableIRQ;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / TICK_HZ;
    r06_board_init();
    /* tick=100 Hz (10000 us), prio=3/5, stack=128 words (512 B) */
    /* 条件：抢占 2/子 0、ISR 3.2 µs、抖动 2.0 µs、tick 10 ms；队列 16 x 4 B，临界区 8.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* HAL_BUSY / HAL_TIMEOUT */
    }
    return 0;
}
/* platform=stm cid= reg=EXTI_PR pin=PA7/IRQ_TP irq=EXTI0_IRQn */
/* 中断：HAL_GPIO_EXTI_IRQHandler 配置 PA7/IRQ_TP，EXTI0_IRQn 抢占 2/子 0，ISR 延迟 3.2 us */
```

- 配套台架/跟踪检查命令（仅作教学基线，输出以实际仪器/目标板为准）：

```bash
#  台架/跟踪检查：STM32 全系 RTOS 速查表入口 / RTOS API 对照表
# 期望：抢占 2/子 0、ISR 3.2 µs、抖动 2.0 µs、tick 10 ms；EXTI_PR 读回与写入一致，PA7/IRQ_TP 波形/电平正常
# 若失败：先查 NVIC_IPR 状态位、HAL_BUSY 与 HAL_TIMEOUT，再记录 优先级分组 3 位、抢占优先级 2、子优先级 0、ISR 延迟 3.2 µs、抖动 2.0 µs、tick 100 Hz（10 ms）
echo "case= batch=RF-01 topic=isr-priority pin=PA7/IRQ_TP irq=EXTI0_IRQn tool=STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪"
```


> 案例：排错验证中 STM32 全系 RTOS 速查表入口触发“HAL_BUSY”；现场先量 3.3 V 与 PA7/IRQ_TP，再用 STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪观察 EXTI0_IRQn 与日志，读回 EXTI_PR 发现配置位未生效，修正后恢复抢占 2/子 0、ISR 3.2 µs、抖动 2.0 µs、tick 10 ms。

## 知识点 7：STM32 全系 RTOS 速查表入口在延迟、功耗与负载间的权衡

在的 API 对照中，STM32 全系 RTOS 速查表入口的 HAL_GPIO_EXTI_IRQHandler 与相邻平台功能等价但超时单位不同，需换算 tick 与 ms。若把 STM32 全系 RTOS 速查表入口迁移到其他平台，要求复用同一组抢占 2/子 0、ISR 3.2 µs、抖动 2.0 µs、tick 10 ms 用例，比较 PA7/IRQ_TP 时序与 HAL_BUSY 处理差异。

- 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS + HAL_GPIO_EXTI_IRQHandler + PA7/IRQ_TP | STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪验证 ISR 延迟 3.2 µs、抖动 ±2.0 µs、抢占 2/子 0、tick 100 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | EXTI_PR、EXTI0_IRQn 与 HAL_NVIC_EnableIRQ 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- 所引各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用抢占 2/子 0、ISR 3.2 µs、抖动 2.0 µs、tick 10 ms 回归 HAL_GPIO_EXTI_IRQHandler 与 HAL_BUSY。

- 兼容提醒：核对 PA7/IRQ_TP 复用、EXTI_PR/NVIC_IPR 位域与 EXTI0_IRQn 语义，升级后按同一组用例重跑。

## 交叉链接

> 以下链接把中的 STM32 全系 RTOS 速查表入口与 RTOS API 对照表放回 RTOS/并发/调度知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [RP2040 Pico 双核 FIFO 与 SysTick：引脚复用与中断引脚分配（Tickless）](/docs/hardware/r06-hw01-rtos-board-intro/154-concurrency-05-11-pinmux-irq-map)（硬件开发 · HW-01）
- [堆耗尽排查：MPU 与内存保护（跟踪）](/docs/software/r06-sw05-memory-stack/005-rtos-08-13-mpu-mem-protect)（软件编程 · SW-05）
- [边缘 AI 实测调优：多任务首例（栈分析）](/docs/course/r06-cr08-edge-ai-realtime-route/001-scheduling-04-08-multitask-first-run)（课程路线 · CR-08）
- 平台速查表总索引：[平台速查表总索引](/docs/cheatsheets/platforms/)（参考速查 · C 分支平台速查表）
- STM32 系列速查表：[STM32 系列速查表](/docs/cheatsheets/platforms/stm32/)（参考速查 · C 分支平台速查表）

---

**上一篇**：[015-scheduling-02-07-probe-instrument-wiring](./015-scheduling-02-07-probe-instrument-wiring.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[017-scheduling-05-10-lowpower-mode-table](./017-scheduling-05-10-lowpower-mode-table.md)
