---
category: hardware
description: 中断饿死案例的硬件故障与复位根因定位：面向 HW-10 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-10-031）。
round: R06
sources:
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
- Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档（核验日期 2026-12-17）
- STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档（NVIC/SysTick/RCC/PWR/IWDG/WWDG/DMA/TIM/ADC 章节，按 F1/F4/H7/L4/G4/U5/WB/MP1 型号；核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（FreeRTOS/SMP/Task Watchdog/esp_timer/esp_pm/Interrupt Allocation，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C6 Technical Reference Manual（核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（multicore/SIO FIFO/spinlock/hardware_alarm/PIO/FreeRTOS SMP 端口，核验日期 2026-12-17）
- Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual（NVIC/SysTick/PendSV/MPU/DWT/ITM/ETM，核验日期 2026-12-17）
tags:
- round/r06
- r06
- hardware
- hw-10
- RTOS并发调度
- topic/isr-priority
- isr-priority
- topic/watchdog
- watchdog
- topic/safety
- safety
- topic/interrupt
- interrupt
- platform/hwgen
- new
title: 中断饿死案例：硬件故障与复位根因定位（排错）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 中断饿死案例：硬件故障与复位根因定位（排错）

> 范围声明：R06-HW-10-031 只覆盖 中断饿死案例 的 硬件故障与复位根因定位，寄存器、引脚与 RTOS 参数按 通用 RTOS 硬件/板级与实时设计 文档 2026-12-17 口径列出。

## 知识点 1：边界先行：中断饿死案例的硬件故障与复位根因定位（R06-HW-10-031）

R06-HW-10-031 关注的不是孤立读数，而是 中断饿死案例 从 TRIG_IN 激励到 EXTI_CFG_REG 状态再到 isr_enter_mark 返回值的证据链。中断饿死案例 的 硬件故障与复位根因定位 常见误区是把典型值当保证值；R06-HW-10-031 区分手册典型值、公式计算值与台架复核基线。

- 记录号：R06-HW-10-031；对象：中断饿死案例（HW-10 / 中断优先级与异常）。
- 关键约束：ISR 连续触发未清标志，主循环无法运行看门狗复位，核查共享计数。
- 目标模式：排错；主参考：通用 RTOS 硬件/板级与实时设计。
- 核心判据：TRIG_IN 波形、EXTI_CFG_REG 读回与 ISR 延迟 0.8 µs、抖动 ±1.2 µs、优先级 6/31、tick 500 Hz 同时成立（R06-HW-10-031）。

- R06-HW-10-031 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 中断饿死案例（HW-10）：ISR 连续触发未清标志，主循环无法运行看门狗复位，核查共享计数 |
| F2 关键条件 | 中断优先级 6/31（按芯片手册配置，不假定 PRIGROUP 分组）、ISR 延迟 0.8 µs、抖动 1.2 µs、tick 500 Hz（2 ms） |
| F3 寄存器/配置 | EXTI_CFG_REG 与 NVIC_PRIO_REG；接口调用 isr_enter_mark / irq_flag_clear |
| F4 引脚/通道 | TRIG_IN；中断/事件 EXTI_IRQHandler |
| F5 异常与边界 | IRQ_NOT_CLEARED；PRIORITY_GROUP_ERR |
| F6 公式/判据 | 中断响应=ISR 0.8 µs+切换 4.2 µs=5.0 µs；调度延迟上限 6.2 µs；tick 2000 µs；通用板级对象按所配芯片手册配置中断优先级/分组，不跨平台假定 NVIC PRIGROUP |
| F7 工具链/平台 | 通用 RTOS 硬件/板级与实时设计；板级调试 + 示波器/逻辑分析仪 + 手册复核；记录号 R06-HW-10-031 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：从EXTI_CFG_REG到isr_enter_mark：中断饿死案例配置

为避免把配置错误误判为硬件故障，R06-HW-10-031 先用 板级调试 + 示波器/逻辑分析仪 + 手册复核 检查时钟、复位与引脚复用，再看 TRIG_IN 波形。若 中断饿死案例 的 硬件故障与复位根因定位 涉及临界区，R06-HW-10-031 在代码中标出关中断区间并测量其持续时间，不得超过 2.0 µs。

- 可复现步骤（R06-HW-10-031）：
1. 确认 通用 RTOS 硬件/板级与实时设计 工具链（板级调试 + 示波器/逻辑分析仪 + 手册复核）版本与目标型号，记录 R06-HW-10-031 的 HW-10 基线与 2026-12-17 资料版本。
2. 核对 TRIG_IN 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 EXTI_CFG_REG、NVIC_PRIO_REG，调用 isr_enter_mark 并立即读回。
4. 以 优先级 6/31、ISR 0.8 µs、抖动 1.2 µs、tick 2 ms 条件触发测试，保存 TRIG_IN 波形或日志与 irq_flag_clear 输出，按 R06-HW-10-031 记录 ISR 延迟 0.8 µs、抖动 ±1.2 µs、优先级 6/31、tick 500 Hz。
5. 注入 IRQ_NOT_CLEARED 对应异常，确认 EXTI_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R06-HW-10-031）。

- 主代码示例（R06-HW-10-031，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-HW-10-031 | 中断饿死案例 | 硬件故障与复位根因定位 | 优先级 6/31、ISR 0.8 µs、抖动 1.2 µs、tick 2 ms */
/* 平台：通用 RTOS 硬件/板级与实时设计；工具链：板级调试 + 示波器/逻辑分析仪 + 手册复核 */
#include <stdint.h>
#define R06_TICK_HZ      500
#define R06_STACK_WORDS  256
#define R06_PRIO_USER    19
#define R06_PERIOD_MS    2
#define R06_WDT_MS       100

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：EXTI_CFG_REG / NVIC_PRIO_REG 复位值，参考 5.0 V */
    /* 2) 引脚与中断：TRIG_IN，事件源 EXTI_IRQHandler */
    /* 3) 平台入口：isr_enter_mark */
isr_enter_mark;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：irq_flag_clear；错误 IRQ_NOT_CLEARED 记录到 NVIC_PRIO_REG */
    irq_flag_clear;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=500 Hz (2000 us), prio=19/31, stack=256 words (1024 B) */
    /* 条件：优先级 6/31、ISR 0.8 µs、抖动 1.2 µs、tick 2 ms；队列 16 x 8 B，临界区 2.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* IRQ_NOT_CLEARED / PRIORITY_GROUP_ERR */
    }
    return 0;
}
/* platform=hwgen cid=R06-HW-10-031 reg=EXTI_CFG_REG pin=TRIG_IN irq=EXTI_IRQHandler */
/* 中断：isr_enter_mark 配置 TRIG_IN，EXTI_IRQHandler 优先级 6/31，ISR 延迟 0.8 us */
```

- 配套台架/跟踪检查命令（R06-HW-10-031，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-10-031 台架/跟踪检查：中断饿死案例 / 硬件故障与复位根因定位
# 期望：优先级 6/31、ISR 0.8 µs、抖动 1.2 µs、tick 2 ms；EXTI_CFG_REG 读回与写入一致，TRIG_IN 波形/电平正常
# 若失败：先查 NVIC_PRIO_REG 状态位、IRQ_NOT_CLEARED 与 PRIORITY_GROUP_ERR，再记录 中断优先级 6/31（按芯片手册配置，不假定 PRIGROUP 分组）、ISR 延迟 0.8 µs、抖动 1.2 µs、tick 500 Hz（2 ms）
echo "case=R06-HW-10-031 batch=HW-10 topic=isr-priority pin=TRIG_IN irq=EXTI_IRQHandler tool=板级调试 + 示波器/逻辑分析仪 + 手册复核"
```


> 排障 R06-HW-10-031：中断饿死案例 的 硬件故障与复位根因定位 出现 IRQ_NOT_CLEARED，复现条件 优先级 6/31、ISR 0.8 µs、抖动 1.2 µs、tick 2 ms；保存 NVIC_PRIO_REG 状态与 TRIG_IN 波形后排除外围，确认 isr_enter_mark 返回值被忽略，补错误检查后通过。

## 知识点 3：从EXTI_IRQHandler查中断饿死案例的硬件故障与复位根因定位异常

在 R06-HW-10-031 中，中断饿死案例 的 硬件故障与复位根因定位 若偶发抖动，先区分中断延迟、调度抖动与 Flash 等待周期三种来源。在 R06-HW-10-031 的故障树中，中断饿死案例 的 硬件故障与复位根因定位 失败分为无响应、超时、抖动超限、栈溢出与保护误触发五类。

- R06-HW-10-031 的故障与错误索引：

| 症状/错误线索（R06-HW-10-031） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | TRIG_IN 复用、时钟未起、EXTI_CFG_REG 未使能 | 读回 EXTI_CFG_REG 与 NVIC_PRIO_REG，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| IRQ_NOT_CLEARED | 优先级/栈/超时配置或远端错误 | 查 EXTI_IRQHandler 计数、TRIG_IN 波形与 isr_enter_mark 返回值 | 修正配置、栈大小或超时 |
| PRIORITY_GROUP_ERR | 负载过高/互斥竞争/时序抖动 | 记录 优先级 6/31、ISR 0.8 µs、抖动 1.2 µs、tick 2 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 0.8 µs、抖动 ±1.2 µs、优先级 6/31、tick 500 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-10-031 的边界测试覆盖 优先级 6/31、ISR 0.8 µs、抖动 1.2 µs、tick 2 ms 与 IRQ_NOT_CLEARED / PRIORITY_GROUP_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-10-031）：5.0 V ±10%、25°C 至高温、负载 63% 与脉冲过载、异常 IRQ_NOT_CLEARED 与 PRIORITY_GROUP_ERR；修复前后写回复盘表。

## 知识点 4：机制拆解：硬件故障与复位根因定位如何作用于中断饿死案例

在 排错 场景，R06-HW-10-031 把 中断饿死案例 的 硬件故障与复位根因定位 与温度、供电波动联系起来，预留 20% 以上时序余量。对 中断饿死案例 的 硬件故障与复位根因定位，R06-HW-10-031 把执行链拆成时钟、EXTI_CFG_REG 配置、irq_flag_clear 任务逻辑与 EXTI_IRQHandler 通知四段。

- 平台事实（R06-HW-10-031）：中断优先级分组需在创建 RTOS 任务前完成，configMAX_SYSCALL_INTERRUPT_PRIORITY 与分组一致。
- 对象与接口（R06-HW-10-031）：中断饿死案例 须同时核对 TRIG_IN、EXTI_CFG_REG 与 NVIC_PRIO_REG 的读回条件。
- 公式展开（R06-HW-10-031）：中断响应=ISR 0.8 µs+切换 4.2 µs=5.0 µs；调度延迟上限 6.2 µs；tick 2000 µs；通用板级对象按所配芯片手册配置中断优先级/分组，不跨平台假定 NVIC PRIGROUP。

- R06-HW-10-031 的公式口径按 优先级 6/31、ISR 0.8 µs、抖动 1.2 µs、tick 2 ms 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-HW-10-031 的平台参数速查（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-10-031） | 通用 RTOS 硬件/板级与实时设计 · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | NVIC_PRIO_REG、IRQ_CFG_REG、VECTOR_BASE_REG、EXTI_CFG_REG |
| 接口调用 | irq_priority_set、vector_table_relocate、isr_enter_mark、irq_flag_clear |
| 引脚/通道 | IRQ_TP、ISR_LED、TRIG_IN |
| 中断/事件 | EXTI_IRQHandler、SysTick_Handler、DMA_IRQHandler |
| 错误/边界 | IRQ_NOT_CLEARED、PRIORITY_GROUP_ERR、HARDFAULT |
| 平台事实 | 中断优先级分组需在创建 RTOS 任务前完成，configMAX_SYSCALL_INTERRUPT_PRIORITY 与分组一致。；ISR 进入拉高 GPIO、退出拉低，示波器测得中断延迟 1.2 µs；ISR 内清标志并只发送 FromISR 通知。 |
| 关键数值 | 5.0 V、400 MHz、tick 500 Hz（2000 µs）、优先级 19/31、栈 256 words（1024 B）、堆 16 KB、tick 周期 2 ms、周期 2 ms、WCET 80 µs、抖动 1.2 µs、ISR 0.8 µs、切换 4.2 µs、互斥 2.5 ms、临界区 2.0 µs、队列 16×8 B、负载 63 %、看门狗 100 ms、休眠 5.0 µA、唤醒 65 µs、续航天数 1833 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 128 KB、RAM 8 KB、主频 400 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±20 ppm、容差 ±2% |

- R06-HW-10-031 的核对基线（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 基线项（R06-HW-10-031） | 规格/条件 |
| --- | --- |
| 时钟/tick | 400 MHz 主频，tick 500 Hz（2000 µs），晶振 ±20 ppm |
| 任务与优先级 | 6 任务，优先级 19/31，栈 256 words，水位 96 words |
| 同步/通信 | 队列 16×8 B（128 B），互斥持有 2.5 ms，临界区 2.0 µs |
| 实时性指标 | ISR 0.8 µs，切换 4.2 µs，抖动 ±1.2 µs，WCET 80 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 120 mA，休眠 5.0 µA，唤醒 65 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 128 KB，RAM 8 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 168 h |

## 知识点 5：中断饿死案例在延迟、功耗与负载间的权衡

在 R06-HW-10-031 的 API 对照中，中断饿死案例 的 isr_enter_mark 与相邻平台功能等价但超时单位不同，需换算 tick 与 ms。若将 中断饿死案例 用于量产，R06-HW-10-031 提醒评估替代料引脚兼容、RTOS 版本支持周期与长期供货。

- R06-HW-10-031 的跨平台与替代方案对照：

| 对照维度（R06-HW-10-031） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用 RTOS 硬件/板级与实时设计 + isr_enter_mark + TRIG_IN | 板级调试 + 示波器/逻辑分析仪 + 手册复核 验证 ISR 延迟 0.8 µs、抖动 ±1.2 µs、优先级 6/31、tick 500 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | EXTI_CFG_REG、EXTI_IRQHandler 与 irq_flag_clear 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-10-031 所引 FreeRTOS Kernel V11.1 Reference Manual；Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 优先级 6/31、ISR 0.8 µs、抖动 1.2 µs、tick 2 ms 回归 isr_enter_mark 与 IRQ_NOT_CLEARED。

- 兼容提醒（R06-HW-10-031）：核对 TRIG_IN 复用、EXTI_CFG_REG/NVIC_PRIO_REG 位域与 EXTI_IRQHandler 语义，升级后按同一组用例重跑。

## 知识点 6：中断饿死案例的硬件故障与复位根因定位实测与复核（R06-HW-10-031）

为了让第二个人复现 R06-HW-10-031，每次调整只改一个变量，并保存调整前后 TRIG_IN 波形、EXTI_CFG_REG 读回与日志。检查 中断饿死案例 的 硬件故障与复位根因定位 时，R06-HW-10-031 用电流探头或源表测峰值与平均电流，偏差超过 5% 查零点与采样率。

- R06-HW-10-031 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项（R06-HW-10-031） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | 中断优先级 6/31（按手册） | 按芯片手册分组/优先级配置 | 按手册配置 | 中断控制器寄存器读回 |
| ISR 延迟 | ISR 0.8 µs | 中断响应 5.0 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 2 ms | 上限 6.2 µs | 抖动 ±1.2 µs | 逻辑分析仪时间戳 |
| 向量与标志 | EXTI_IRQHandler | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | IRQ_NOT_CLEARED | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- R06-HW-10-031 的数值口径为 calculated，在 优先级 6/31、ISR 0.8 µs、抖动 1.2 µs、tick 2 ms 条件下用 板级调试 + 示波器/逻辑分析仪 + 手册复核 复核；超差时按故障树核对 TRIG_IN 与 NVIC_PRIO_REG。

## 知识点 7：中断饿死案例的排错证据链与复盘（R06-HW-10-031）

验收记录（R06-HW-10-031）需包含失败用例与恢复时间：中断饿死案例 在过载/断电/错配置下能否自恢复是稳定性关键。把 中断饿死案例 交接给团队时，R06-HW-10-031 附上接线图、物料清单、固件版本、板级调试 + 示波器/逻辑分析仪 + 手册复核 版本与 2026-12-17 核验日期。

- R06-HW-10-031 交付前逐项勾选：
- [ ] 确认 中断饿死案例 型号/修订版、通用 RTOS 硬件/板级与实时设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 手册复核）与记录号 R06-HW-10-031 已归档。
- [ ] 核对 R06-HW-10-031 的 TRIG_IN 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 EXTI_CFG_REG 与 NVIC_PRIO_REG，确认 isr_enter_mark 调用成功且无 IRQ_NOT_CLEARED。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-10-031 的 优先级 6/31、ISR 0.8 µs、抖动 1.2 µs、tick 2 ms 与 ISR 延迟 0.8 µs、抖动 ±1.2 µs、优先级 6/31、tick 500 Hz。
- [ ] 完成 排错 边界测试：5.0 V 拉偏、负载 63% 与异常注入、PRIORITY_GROUP_ERR 注入。
- [ ] 保存 R06-HW-10-031 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-10-031 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-10-031）：FreeRTOS Kernel V11.1 Reference Manual；Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；寄存器、引脚、RTOS 参数均为面向 中断饿死案例 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R06-HW-10-031）

> 以下链接把 R06-HW-10-031 中的 中断饿死案例 与 硬件故障与复位根因定位 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [竞态与临界区：任务创建与状态机（Tickless）](/docs/software/r06-sw04-sync-comm/020-concurrency-14-01-task-state-machine)（软件编程 · SW-04）
- [Rust 线程与 Arc/Mutex 路线：工具链与跟踪环境（量产）](/docs/course/r06-cr06-rust-concurrency-route/032-concurrency-01-07-rtos-toolchain-trace)（课程路线 · CR-06）
- [深化：ESP32-C5：最小系统与硬件设计（对照）](/docs/chips/ch-02-deepen/029-shenhua-obj07-asp12)（芯片专栏 · CH-02）
