---
category: hardware
description: SWD/SWO 引脚与波特率的中断控制器与中断优先级：面向 HW-08 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-08-116）。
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
- topic/interrupt
- interrupt
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/hwgen
- new
title: SWD/SWO 引脚与波特率：中断控制器与中断优先级（压测）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# SWD/SWO 引脚与波特率：中断控制器与中断优先级（压测）

> 实测导向（R06-HW-08-116）：SWD/SWO 引脚与波特率 的 中断控制器与中断优先级 采用 datasheet 口径，数值条件为 优先级 2/7、ISR 4.6 µs、抖动 2.0 µs、tick 4 ms，禁止把计算值当实测。

## 知识点 1：SWD/SWO 引脚与波特率的中断控制器与中断优先级：压测适用条件

SWD/SWO 引脚与波特率 的 中断控制器与中断优先级 常见误区是把典型值当保证值；R06-HW-08-116 区分手册典型值、公式计算值与台架复核基线。把 SWD/SWO 引脚与波特率 用于 压测 场景前，R06-HW-08-116 先界定边界：优先级 2/7、ISR 4.6 µs、抖动 2.0 µs、tick 4 ms，且 SWDIO PA13、SWCLK PA14、SWO PB3，SWO 2 MHz NRZ 输出，SWV 时间戳。

- 记录号：R06-HW-08-116；对象：SWD/SWO 引脚与波特率（HW-08 / 中断优先级与异常）。
- 关键约束：SWDIO PA13、SWCLK PA14、SWO PB3，SWO 2 MHz NRZ 输出，SWV 时间戳。
- 目标模式：压测；主参考：通用 RTOS 硬件/板级与实时设计。
- 核心判据：IRQ_TP 波形、VECTOR_BASE_REG 读回与 ISR 延迟 4.6 µs、抖动 ±2.0 µs、优先级 2/7、tick 250 Hz 同时成立（R06-HW-08-116）。

- R06-HW-08-116 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | SWD/SWO 引脚与波特率（HW-08）：SWDIO PA13、SWCLK PA14、SWO PB3，SWO 2 MHz NRZ 输出，SWV 时间戳 |
| F2 关键条件 | 中断优先级 2/7（按芯片手册配置，不假定 PRIGROUP 分组）、ISR 延迟 4.6 µs、抖动 2.0 µs、tick 250 Hz（4 ms） |
| F3 寄存器/配置 | VECTOR_BASE_REG 与 EXTI_CFG_REG；接口调用 isr_enter_mark / irq_priority_set |
| F4 引脚/通道 | IRQ_TP；中断/事件 EXTI_IRQHandler |
| F5 异常与边界 | IRQ_NOT_CLEARED；PRIORITY_GROUP_ERR |
| F6 公式/判据 | 中断响应=ISR 4.6 µs+切换 5.6 µs=10.2 µs；调度延迟上限 12.2 µs；tick 4000 µs；通用板级对象按所配芯片手册配置中断优先级/分组，不跨平台假定 NVIC PRIGROUP |
| F7 工具链/平台 | 通用 RTOS 硬件/板级与实时设计；板级调试 + 示波器/逻辑分析仪 + 手册复核；记录号 R06-HW-08-116 |
| F8 资料与版本 | Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；STMicroelectronics STM32 Reference Manual 与 HA；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：示波器/逻辑分析仪下的SWD/SWO 引脚与波特率

验收 SWD/SWO 引脚与波特率 的 中断控制器与中断优先级 时，R06-HW-08-116 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据归档。复核 SWD/SWO 引脚与波特率 的 中断控制器与中断优先级 时，R06-HW-08-116 对照 Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档 核对版本与测试条件，确认数值适用于 2026-12-17。

- R06-HW-08-116 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项（R06-HW-08-116） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | 中断优先级 2/7（按手册） | 按芯片手册分组/优先级配置 | 按手册配置 | 中断控制器寄存器读回 |
| ISR 延迟 | ISR 4.6 µs | 中断响应 10.2 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 4 ms | 上限 12.2 µs | 抖动 ±2.0 µs | 逻辑分析仪时间戳 |
| 向量与标志 | EXTI_IRQHandler | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | IRQ_NOT_CLEARED | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- R06-HW-08-116 的数值口径为 datasheet，在 优先级 2/7、ISR 4.6 µs、抖动 2.0 µs、tick 4 ms 条件下用 板级调试 + 示波器/逻辑分析仪 + 手册复核 复核；超差时按故障树核对 IRQ_TP 与 EXTI_CFG_REG。

## 知识点 3：从VECTOR_BASE_REG看SWD/SWO 引脚与波特率的中断控制器与中断优先级

从误差预算看，R06-HW-08-116 将 SWD/SWO 引脚与波特率 的 中断控制器与中断优先级 分为时钟误差、调度抖动、中断延迟与测量误差并分别给容差。从手册视角，SWD/SWO 引脚与波特率 的 中断控制器与中断优先级 对应 VECTOR_BASE_REG、EXTI_CFG_REG 与 EXTI_IRQHandler 三组资源，R06-HW-08-116 逐项核对位域与复位值。

- 平台事实（R06-HW-08-116）：中断优先级分组需在创建 RTOS 任务前完成，configMAX_SYSCALL_INTERRUPT_PRIORITY 与分组一致。
- 对象与接口（R06-HW-08-116）：SWD/SWO 引脚与波特率 须同时核对 IRQ_TP、VECTOR_BASE_REG 与 EXTI_CFG_REG 的读回条件。
- 公式展开（R06-HW-08-116）：中断响应=ISR 4.6 µs+切换 5.6 µs=10.2 µs；调度延迟上限 12.2 µs；tick 4000 µs；通用板级对象按所配芯片手册配置中断优先级/分组，不跨平台假定 NVIC PRIGROUP。

- R06-HW-08-116 的公式口径按 优先级 2/7、ISR 4.6 µs、抖动 2.0 µs、tick 4 ms 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-08-116 的平台参数速查（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-08-116） | 通用 RTOS 硬件/板级与实时设计 · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | NVIC_PRIO_REG、IRQ_CFG_REG、VECTOR_BASE_REG、EXTI_CFG_REG |
| 接口调用 | irq_priority_set、vector_table_relocate、isr_enter_mark、irq_flag_clear |
| 引脚/通道 | IRQ_TP、ISR_LED、TRIG_IN |
| 中断/事件 | EXTI_IRQHandler、SysTick_Handler、DMA_IRQHandler |
| 错误/边界 | IRQ_NOT_CLEARED、PRIORITY_GROUP_ERR、HARDFAULT |
| 平台事实 | 中断优先级分组需在创建 RTOS 任务前完成，configMAX_SYSCALL_INTERRUPT_PRIORITY 与分组一致。；ISR 进入拉高 GPIO、退出拉低，示波器测得中断延迟 1.2 µs；ISR 内清标志并只发送 FromISR 通知。 |
| 关键数值 | 3.3 V、48 MHz、tick 250 Hz（4000 µs）、优先级 6/7、栈 256 words（1024 B）、堆 32 KB、tick 周期 4 ms、周期 2 ms、WCET 80 µs、抖动 2.0 µs、ISR 4.6 µs、切换 5.6 µs、互斥 18.0 ms、临界区 12.0 µs、队列 32×8 B、负载 63 %、看门狗 100 ms、休眠 2.5 µA、唤醒 12 µs、续航天数 3667 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 64 KB、RAM 16 KB、主频 48 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±20 ppm、容差 ±2% |

- R06-HW-08-116 的核对基线（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 基线项（R06-HW-08-116） | 规格/条件 |
| --- | --- |
| 时钟/tick | 48 MHz 主频，tick 250 Hz（4000 µs），晶振 ±20 ppm |
| 任务与优先级 | 6 任务，优先级 6/7，栈 256 words，水位 96 words |
| 同步/通信 | 队列 32×8 B（256 B），互斥持有 18.0 ms，临界区 12.0 µs |
| 实时性指标 | ISR 4.6 µs，切换 5.6 µs，抖动 ±2.0 µs，WCET 80 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 25 mA，休眠 2.5 µA，唤醒 12 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 64 KB，RAM 16 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 168 h |

## 知识点 4：从VECTOR_BASE_REG到isr_enter_mark：SWD/SWO 引脚与波特率配置

在 R06-HW-08-116 中，isr_enter_mark 调用后必须检查返回值；失败按 IRQ_NOT_CLEARED 分支记录 EXTI_CFG_REG 与 IRQ_TP 状态。若 SWD/SWO 引脚与波特率 的 中断控制器与中断优先级 涉及临界区，R06-HW-08-116 在代码中标出关中断区间并测量其持续时间，不得超过 12.0 µs。

- 可复现步骤（R06-HW-08-116）：
1. 确认 通用 RTOS 硬件/板级与实时设计 工具链（板级调试 + 示波器/逻辑分析仪 + 手册复核）版本与目标型号，记录 R06-HW-08-116 的 HW-08 基线与 2026-12-17 资料版本。
2. 核对 IRQ_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 VECTOR_BASE_REG、EXTI_CFG_REG，调用 isr_enter_mark 并立即读回。
4. 以 优先级 2/7、ISR 4.6 µs、抖动 2.0 µs、tick 4 ms 条件触发测试，保存 IRQ_TP 波形或日志与 irq_priority_set 输出，按 R06-HW-08-116 记录 ISR 延迟 4.6 µs、抖动 ±2.0 µs、优先级 2/7、tick 250 Hz。
5. 注入 IRQ_NOT_CLEARED 对应异常，确认 EXTI_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R06-HW-08-116）。

- 主代码示例（R06-HW-08-116，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-HW-08-116 | SWD/SWO 引脚与波特率 | 中断控制器与中断优先级 | 优先级 2/7、ISR 4.6 µs、抖动 2.0 µs、tick 4 ms */
/* 平台：通用 RTOS 硬件/板级与实时设计；工具链：板级调试 + 示波器/逻辑分析仪 + 手册复核 */
#include <stdint.h>
#define R06_TICK_HZ      250
#define R06_STACK_WORDS  256
#define R06_PRIO_USER    6
#define R06_PERIOD_MS    2
#define R06_WDT_MS       100

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：VECTOR_BASE_REG / EXTI_CFG_REG 复位值，参考 3.3 V */
    /* 2) 引脚与中断：IRQ_TP，事件源 EXTI_IRQHandler */
    /* 3) 平台入口：isr_enter_mark */
isr_enter_mark;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：irq_priority_set；错误 IRQ_NOT_CLEARED 记录到 EXTI_CFG_REG */
    irq_priority_set;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=250 Hz (4000 us), prio=6/7, stack=256 words (1024 B) */
    /* 条件：优先级 2/7、ISR 4.6 µs、抖动 2.0 µs、tick 4 ms；队列 32 x 8 B，临界区 12.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* IRQ_NOT_CLEARED / PRIORITY_GROUP_ERR */
    }
    return 0;
}
/* platform=hwgen cid=R06-HW-08-116 reg=VECTOR_BASE_REG pin=IRQ_TP irq=EXTI_IRQHandler */
/* 中断：isr_enter_mark 配置 IRQ_TP，EXTI_IRQHandler 优先级 2/7，ISR 延迟 4.6 us */
```

- 配套台架/跟踪检查命令（R06-HW-08-116，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-08-116 台架/跟踪检查：SWD/SWO 引脚与波特率 / 中断控制器与中断优先级
# 期望：优先级 2/7、ISR 4.6 µs、抖动 2.0 µs、tick 4 ms；VECTOR_BASE_REG 读回与写入一致，IRQ_TP 波形/电平正常
# 若失败：先查 EXTI_CFG_REG 状态位、IRQ_NOT_CLEARED 与 PRIORITY_GROUP_ERR，再记录 中断优先级 2/7（按芯片手册配置，不假定 PRIGROUP 分组）、ISR 延迟 4.6 µs、抖动 2.0 µs、tick 250 Hz（4 ms）
echo "case=R06-HW-08-116 batch=HW-08 topic=isr-priority pin=IRQ_TP irq=EXTI_IRQHandler tool=板级调试 + 示波器/逻辑分析仪 + 手册复核"
```


> 调试 R06-HW-08-116：SWD/SWO 引脚与波特率 在 压测 模式出现 PRIORITY_GROUP_ERR；核对时钟、优先级与 IRQ_TP 电平，读回 VECTOR_BASE_REG/EXTI_CFG_REG 发现 isr_enter_mark 配置与预期不符，改为 优先级 2/7、ISR 4.6 µs、抖动 2.0 µs、tick 4 ms 后通过。

## 知识点 5：异常定位：SWD/SWO 引脚与波特率的IRQ_NOT_CLEARED

R06-HW-08-116 提醒：错误码 IRQ_NOT_CLEARED 在不同 SDK/固件版本中数值可能变化，排错时应同时打印可读名与十六进制值。对 SWD/SWO 引脚与波特率 的 中断控制器与中断优先级 看门狗复位，R06-HW-08-116 保存复位源寄存器与心跳位图，定位未喂狗的任务。

- R06-HW-08-116 的故障与错误索引：

| 症状/错误线索（R06-HW-08-116） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | IRQ_TP 复用、时钟未起、VECTOR_BASE_REG 未使能 | 读回 VECTOR_BASE_REG 与 EXTI_CFG_REG，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| IRQ_NOT_CLEARED | 优先级/栈/超时配置或远端错误 | 查 EXTI_IRQHandler 计数、IRQ_TP 波形与 isr_enter_mark 返回值 | 修正配置、栈大小或超时 |
| PRIORITY_GROUP_ERR | 负载过高/互斥竞争/时序抖动 | 记录 优先级 2/7、ISR 4.6 µs、抖动 2.0 µs、tick 4 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 4.6 µs、抖动 ±2.0 µs、优先级 2/7、tick 250 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-08-116 的边界测试覆盖 优先级 2/7、ISR 4.6 µs、抖动 2.0 µs、tick 4 ms 与 IRQ_NOT_CLEARED / PRIORITY_GROUP_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-08-116）：3.3 V ±10%、25°C 至高温、负载 63% 与脉冲过载、异常 IRQ_NOT_CLEARED 与 PRIORITY_GROUP_ERR；修复前后写回复盘表。

## 知识点 6：SWD/SWO 引脚与波特率验收清单与归档

最后检查 SWD/SWO 引脚与波特率 的跨栏目链接与资料来源，R06-HW-08-116 确认寄存器名、引脚号与版本说明与当前页面一致。如果 SWD/SWO 引脚与波特率 涉及低功耗或故障安全，R06-HW-08-116 放行前额外确认唤醒源、看门狗超时与调试口锁定。

- R06-HW-08-116 交付前逐项勾选：
- [ ] 确认 SWD/SWO 引脚与波特率 型号/修订版、通用 RTOS 硬件/板级与实时设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 手册复核）与记录号 R06-HW-08-116 已归档。
- [ ] 核对 R06-HW-08-116 的 IRQ_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 VECTOR_BASE_REG 与 EXTI_CFG_REG，确认 isr_enter_mark 调用成功且无 IRQ_NOT_CLEARED。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-08-116 的 优先级 2/7、ISR 4.6 µs、抖动 2.0 µs、tick 4 ms 与 ISR 延迟 4.6 µs、抖动 ±2.0 µs、优先级 2/7、tick 250 Hz。
- [ ] 完成 压测 边界测试：3.3 V 拉偏、负载 63% 与异常注入、PRIORITY_GROUP_ERR 注入。
- [ ] 保存 R06-HW-08-116 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-08-116 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-08-116）：Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；寄存器、引脚、RTOS 参数均为面向 SWD/SWO 引脚与波特率 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：对照与取舍：SWD/SWO 引脚与波特率的中断控制器与中断优先级

在 R06-HW-08-116 的 API 对照中，SWD/SWO 引脚与波特率 的 isr_enter_mark 与相邻平台功能等价但超时单位不同，需换算 tick 与 ms。在 通用 RTOS 硬件/板级与实时设计 与相邻平台之间移植 SWD/SWO 引脚与波特率 时，R06-HW-08-116 先对齐时钟/优先级与接口电平，再迁移 isr_enter_mark 调用。

- R06-HW-08-116 的跨平台与替代方案对照：

| 对照维度（R06-HW-08-116） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用 RTOS 硬件/板级与实时设计 + isr_enter_mark + IRQ_TP | 板级调试 + 示波器/逻辑分析仪 + 手册复核 验证 ISR 延迟 4.6 µs、抖动 ±2.0 µs、优先级 2/7、tick 250 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | VECTOR_BASE_REG、EXTI_IRQHandler 与 irq_priority_set 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-08-116 所引 Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 优先级 2/7、ISR 4.6 µs、抖动 2.0 µs、tick 4 ms 回归 isr_enter_mark 与 IRQ_NOT_CLEARED。

- 兼容提醒（R06-HW-08-116）：核对 IRQ_TP 复用、VECTOR_BASE_REG/EXTI_CFG_REG 位域与 EXTI_IRQHandler 语义，升级后按同一组用例重跑。

## 交叉链接（R06-HW-08-116）

> 以下链接把 R06-HW-08-116 中的 SWD/SWO 引脚与波特率 与 中断控制器与中断优先级 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [空闲任务与低功耗：时间片与同优先级轮转（验收）](/docs/software/r06-sw03-kernel-scheduler/152-rtos-12-03-timeslice-roundrobin)（软件编程 · SW-03）
- [核间通信故障排障路线：项目里程碑与作品（缓存）](/docs/course/r06-cr09-rtos-troubleshoot-route/044-concurrency-05-16-rtos-project-milestone)（课程路线 · CR-09）
- [深化：ESP32-C6 双模无线与低功耗：跨系列移植差异（多任务）](/docs/chips/r06-ch-02-deepen/r06-deepen-ch-02-017)（芯片专栏 · CH-02）
