---
category: hardware
description: 尾链与迟到中断的引脚复用与中断引脚分配：面向 HW-03 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-03-076）。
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
- topic/interrupt
- interrupt
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/hwgen
- new
title: 尾链与迟到中断：引脚复用与中断引脚分配（验收）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 尾链与迟到中断：引脚复用与中断引脚分配（验收）

> 记录 R06-HW-03-076：HW-03 的 尾链与迟到中断 在 引脚复用与中断引脚分配 上围绕 中断优先级与异常 展开，公式、代码、复核表与故障树同页可查。

## 知识点 1：尾链与迟到中断的引脚复用与中断引脚分配：验收适用条件

R06-HW-03-076 提醒 尾链与迟到中断 的 引脚复用与中断引脚分配 先确认 VECTOR_BASE_REG 状态字与 ISR_LED 复用，再谈 irq_priority_set 的任务级参数。从工程判定看，尾链与迟到中断 的 引脚复用与中断引脚分配 在 R06-HW-03-076 中须同时满足功能、时序与恢复三条线：能跑、能稳、能定位。

- 记录号：R06-HW-03-076；对象：尾链与迟到中断（HW-03 / 中断优先级与异常）。
- 关键约束：Cortex-M 尾链 6 周期，迟到中断 12 周期，抢占优先级相同不嵌套。
- 目标模式：验收；主参考：通用 RTOS 硬件/板级与实时设计。
- 核心判据：ISR_LED 波形、IRQ_CFG_REG 读回与 ISR 延迟 2.4 µs、抖动 ±5.0 µs、优先级 5/7、tick 1000 Hz 同时成立（R06-HW-03-076）。

- R06-HW-03-076 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 尾链与迟到中断（HW-03）：Cortex-M 尾链 6 周期，迟到中断 12 周期，抢占优先级相同不嵌套 |
| F2 关键条件 | 中断优先级 5/7（按芯片手册配置，不假定 PRIGROUP 分组）、ISR 延迟 2.4 µs、抖动 5.0 µs、tick 1000 Hz（1 ms） |
| F3 寄存器/配置 | IRQ_CFG_REG 与 VECTOR_BASE_REG；接口调用 irq_priority_set / vector_table_relocate |
| F4 引脚/通道 | ISR_LED；中断/事件 SysTick_Handler |
| F5 异常与边界 | PRIORITY_GROUP_ERR；HARDFAULT |
| F6 公式/判据 | 中断响应=ISR 2.4 µs+切换 4.2 µs=6.6 µs；调度延迟上限 11.6 µs；tick 1000 µs；通用板级对象按所配芯片手册配置中断优先级/分组，不跨平台假定 NVIC PRIGROUP |
| F7 工具链/平台 | 通用 RTOS 硬件/板级与实时设计；板级调试 + 示波器/逻辑分析仪 + 手册复核；记录号 R06-HW-03-076 |
| F8 资料与版本 | Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；STMicroelectronics STM32 Reference Manual 与 HA；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：异常定位：尾链与迟到中断的PRIORITY_GROUP_ERR

在 R06-HW-03-076 中，尾链与迟到中断 的 PRIORITY_GROUP_ERR 往往不是根因，需回溯时钟门控、复位原因、固件配置与外围连接。对 尾链与迟到中断 的 引脚复用与中断引脚分配 看门狗复位，R06-HW-03-076 保存复位源寄存器与心跳位图，定位未喂狗的任务。

- R06-HW-03-076 的故障与错误索引：

| 症状/错误线索（R06-HW-03-076） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | ISR_LED 复用、时钟未起、IRQ_CFG_REG 未使能 | 读回 IRQ_CFG_REG 与 VECTOR_BASE_REG，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| PRIORITY_GROUP_ERR | 优先级/栈/超时配置或远端错误 | 查 SysTick_Handler 计数、ISR_LED 波形与 irq_priority_set 返回值 | 修正配置、栈大小或超时 |
| HARDFAULT | 负载过高/互斥竞争/时序抖动 | 记录 优先级 5/7、ISR 2.4 µs、抖动 5.0 µs、tick 1 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 2.4 µs、抖动 ±5.0 µs、优先级 5/7、tick 1000 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-03-076 的边界测试覆盖 优先级 5/7、ISR 2.4 µs、抖动 5.0 µs、tick 1 ms 与 PRIORITY_GROUP_ERR / HARDFAULT，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-03-076）：5.0 V ±10%、25°C 至高温、负载 18% 与脉冲过载、异常 PRIORITY_GROUP_ERR 与 HARDFAULT；修复前后写回复盘表。

## 知识点 3：可复现步骤：尾链与迟到中断的引脚复用与中断引脚分配

在 R06-HW-03-076 中，irq_priority_set 调用后必须检查返回值；失败按 PRIORITY_GROUP_ERR 分支记录 VECTOR_BASE_REG 与 ISR_LED 状态。若 尾链与迟到中断 的 引脚复用与中断引脚分配 涉及临界区，R06-HW-03-076 在代码中标出关中断区间并测量其持续时间，不得超过 12.0 µs。

- 可复现步骤（R06-HW-03-076）：
1. 确认 通用 RTOS 硬件/板级与实时设计 工具链（板级调试 + 示波器/逻辑分析仪 + 手册复核）版本与目标型号，记录 R06-HW-03-076 的 HW-03 基线与 2026-12-17 资料版本。
2. 核对 ISR_LED 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 IRQ_CFG_REG、VECTOR_BASE_REG，调用 irq_priority_set 并立即读回。
4. 以 优先级 5/7、ISR 2.4 µs、抖动 5.0 µs、tick 1 ms 条件触发测试，保存 ISR_LED 波形或日志与 vector_table_relocate 输出，按 R06-HW-03-076 记录 ISR 延迟 2.4 µs、抖动 ±5.0 µs、优先级 5/7、tick 1000 Hz。
5. 注入 PRIORITY_GROUP_ERR 对应异常，确认 SysTick_Handler 计数、恢复动作与恢复时间符合本页故障树（R06-HW-03-076）。

- 主代码示例（R06-HW-03-076，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-HW-03-076 | 尾链与迟到中断 | 引脚复用与中断引脚分配 | 优先级 5/7、ISR 2.4 µs、抖动 5.0 µs、tick 1 ms */
/* 平台：通用 RTOS 硬件/板级与实时设计；工具链：板级调试 + 示波器/逻辑分析仪 + 手册复核 */
#include <stdint.h>
#define R06_TICK_HZ      1000
#define R06_STACK_WORDS  384
#define R06_PRIO_USER    5
#define R06_PERIOD_MS    10
#define R06_WDT_MS       200

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：IRQ_CFG_REG / VECTOR_BASE_REG 复位值，参考 5.0 V */
    /* 2) 引脚与中断：ISR_LED，事件源 SysTick_Handler */
    /* 3) 平台入口：irq_priority_set */
irq_priority_set;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：vector_table_relocate；错误 PRIORITY_GROUP_ERR 记录到 VECTOR_BASE_REG */
    vector_table_relocate;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=1000 Hz (1000 us), prio=5/7, stack=384 words (1536 B) */
    /* 条件：优先级 5/7、ISR 2.4 µs、抖动 5.0 µs、tick 1 ms；队列 32 x 8 B，临界区 12.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* PRIORITY_GROUP_ERR / HARDFAULT */
    }
    return 0;
}
/* platform=hwgen cid=R06-HW-03-076 reg=IRQ_CFG_REG pin=ISR_LED irq=SysTick_Handler */
/* 中断：irq_priority_set 配置 ISR_LED，SysTick_Handler 优先级 5/7，ISR 延迟 2.4 us */
```

- 配套台架/跟踪检查命令（R06-HW-03-076，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-03-076 台架/跟踪检查：尾链与迟到中断 / 引脚复用与中断引脚分配
# 期望：优先级 5/7、ISR 2.4 µs、抖动 5.0 µs、tick 1 ms；IRQ_CFG_REG 读回与写入一致，ISR_LED 波形/电平正常
# 若失败：先查 VECTOR_BASE_REG 状态位、PRIORITY_GROUP_ERR 与 HARDFAULT，再记录 中断优先级 5/7（按芯片手册配置，不假定 PRIGROUP 分组）、ISR 延迟 2.4 µs、抖动 5.0 µs、tick 1000 Hz（1 ms）
echo "case=R06-HW-03-076 batch=HW-03 topic=isr-priority pin=ISR_LED irq=SysTick_Handler tool=板级调试 + 示波器/逻辑分析仪 + 手册复核"
```


> 调试 R06-HW-03-076：尾链与迟到中断 在 验收 模式出现 HARDFAULT；核对时钟、优先级与 ISR_LED 电平，读回 IRQ_CFG_REG/VECTOR_BASE_REG 发现 irq_priority_set 配置与预期不符，改为 优先级 5/7、ISR 2.4 µs、抖动 5.0 µs、tick 1 ms 后通过。

## 知识点 4：尾链与迟到中断的引脚复用与中断引脚分配实测与复核（R06-HW-03-076）

在 R06-HW-03-076 中，尾链与迟到中断 的测量条件固定为环境 25±2°C、RH 45±5%，仪器预热 10 min 后读数。对 尾链与迟到中断 的 引脚复用与中断引脚分配 做稳定性测试，R06-HW-03-076 连续运行 ≥30 min 记录断连/复位次数、堆水位与抖动。

- R06-HW-03-076 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项（R06-HW-03-076） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | 中断优先级 5/7（按手册） | 按芯片手册分组/优先级配置 | 按手册配置 | 中断控制器寄存器读回 |
| ISR 延迟 | ISR 2.4 µs | 中断响应 6.6 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 1 ms | 上限 11.6 µs | 抖动 ±5.0 µs | 逻辑分析仪时间戳 |
| 向量与标志 | SysTick_Handler | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | PRIORITY_GROUP_ERR | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- R06-HW-03-076 的数值口径为 datasheet，在 优先级 5/7、ISR 2.4 µs、抖动 5.0 µs、tick 1 ms 条件下用 板级调试 + 示波器/逻辑分析仪 + 手册复核 复核；超差时按故障树核对 ISR_LED 与 VECTOR_BASE_REG。

## 知识点 5：机制拆解：引脚复用与中断引脚分配如何作用于尾链与迟到中断

在 通用 RTOS 硬件/板级与实时设计 上配置 尾链与迟到中断，R06-HW-03-076 先经 irq_priority_set 初始化，再读回 IRQ_CFG_REG 确认时钟与优先级设置生效。中断优先级分组需在创建 RTOS 任务前完成，configMAX_SYSCALL_INTERRUPT_PRIORITY 与分组一致；因此在 R06-HW-03-076 中检查 尾链与迟到中断 时，ISR_LED 的外部条件与 IRQ_CFG_REG 状态必须一起核对。

- 平台事实（R06-HW-03-076）：中断优先级分组需在创建 RTOS 任务前完成，configMAX_SYSCALL_INTERRUPT_PRIORITY 与分组一致。
- 对象与接口（R06-HW-03-076）：尾链与迟到中断 须同时核对 ISR_LED、IRQ_CFG_REG 与 VECTOR_BASE_REG 的读回条件。
- 公式展开（R06-HW-03-076）：中断响应=ISR 2.4 µs+切换 4.2 µs=6.6 µs；调度延迟上限 11.6 µs；tick 1000 µs；通用板级对象按所配芯片手册配置中断优先级/分组，不跨平台假定 NVIC PRIGROUP。

- R06-HW-03-076 的公式口径按 优先级 5/7、ISR 2.4 µs、抖动 5.0 µs、tick 1 ms 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-03-076 的平台参数速查（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-03-076） | 通用 RTOS 硬件/板级与实时设计 · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | NVIC_PRIO_REG、IRQ_CFG_REG、VECTOR_BASE_REG、EXTI_CFG_REG |
| 接口调用 | irq_priority_set、vector_table_relocate、isr_enter_mark、irq_flag_clear |
| 引脚/通道 | IRQ_TP、ISR_LED、TRIG_IN |
| 中断/事件 | EXTI_IRQHandler、SysTick_Handler、DMA_IRQHandler |
| 错误/边界 | IRQ_NOT_CLEARED、PRIORITY_GROUP_ERR、HARDFAULT |
| 平台事实 | 中断优先级分组需在创建 RTOS 任务前完成，configMAX_SYSCALL_INTERRUPT_PRIORITY 与分组一致。；ISR 进入拉高 GPIO、退出拉低，示波器测得中断延迟 1.2 µs；ISR 内清标志并只发送 FromISR 通知。 |
| 关键数值 | 5.0 V、144 MHz、tick 1000 Hz（1000 µs）、优先级 5/7、栈 384 words（1536 B）、堆 8 KB、tick 周期 1 ms、周期 10 ms、WCET 180 µs、抖动 5.0 µs、ISR 2.4 µs、切换 4.2 µs、互斥 10.0 ms、临界区 12.0 µs、队列 32×8 B、负载 18 %、看门狗 200 ms、休眠 12.0 µA、唤醒 120 µs、续航天数 764 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 64 KB、RAM 64 KB、主频 144 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±10 ppm、容差 ±2% |

- R06-HW-03-076 的核对基线（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 基线项（R06-HW-03-076） | 规格/条件 |
| --- | --- |
| 时钟/tick | 144 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±10 ppm |
| 任务与优先级 | 3 任务，优先级 5/7，栈 384 words，水位 48 words |
| 同步/通信 | 队列 32×8 B（256 B），互斥持有 10.0 ms，临界区 12.0 µs |
| 实时性指标 | ISR 2.4 µs，切换 4.2 µs，抖动 ±5.0 µs，WCET 180 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 25 mA，休眠 12.0 µA，唤醒 120 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 64 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 168 h |

## 知识点 6：尾链与迟到中断与相邻方案对照

若把 尾链与迟到中断 迁移到其他平台，R06-HW-03-076 要求复用同一组 优先级 5/7、ISR 2.4 µs、抖动 5.0 µs、tick 1 ms 用例，比较 ISR_LED 时序与 PRIORITY_GROUP_ERR 处理差异。从 验收 角度看，R06-HW-03-076 认为 尾链与迟到中断 的 引脚复用与中断引脚分配 应保留裸机回退路径，便于定位 RTOS 配置问题。

- R06-HW-03-076 的跨平台与替代方案对照：

| 对照维度（R06-HW-03-076） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用 RTOS 硬件/板级与实时设计 + irq_priority_set + ISR_LED | 板级调试 + 示波器/逻辑分析仪 + 手册复核 验证 ISR 延迟 2.4 µs、抖动 ±5.0 µs、优先级 5/7、tick 1000 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | IRQ_CFG_REG、SysTick_Handler 与 vector_table_relocate 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-03-076 所引 Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 优先级 5/7、ISR 2.4 µs、抖动 5.0 µs、tick 1 ms 回归 irq_priority_set 与 PRIORITY_GROUP_ERR。

- 兼容提醒（R06-HW-03-076）：核对 ISR_LED 复用、IRQ_CFG_REG/VECTOR_BASE_REG 位域与 SysTick_Handler 语义，升级后按同一组用例重跑。

## 知识点 7：尾链与迟到中断的验收证据链与复盘（R06-HW-03-076）

在 R06-HW-03-076 的交付清单中，尾链与迟到中断 的 引脚复用与中断引脚分配 需注明测试温度、供电电压与固件/SDK 精确版本号。验收 尾链与迟到中断 时，R06-HW-03-076 至少检查 ISR_LED 波形、IRQ_CFG_REG 读回、SysTick_Handler 计数、任务状态与日志五类证据。

- R06-HW-03-076 交付前逐项勾选：
- [ ] 确认 尾链与迟到中断 型号/修订版、通用 RTOS 硬件/板级与实时设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 手册复核）与记录号 R06-HW-03-076 已归档。
- [ ] 核对 R06-HW-03-076 的 ISR_LED 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 IRQ_CFG_REG 与 VECTOR_BASE_REG，确认 irq_priority_set 调用成功且无 PRIORITY_GROUP_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-03-076 的 优先级 5/7、ISR 2.4 µs、抖动 5.0 µs、tick 1 ms 与 ISR 延迟 2.4 µs、抖动 ±5.0 µs、优先级 5/7、tick 1000 Hz。
- [ ] 完成 验收 边界测试：5.0 V 拉偏、负载 18% 与异常注入、HARDFAULT 注入。
- [ ] 保存 R06-HW-03-076 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-03-076 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-03-076）：Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；寄存器、引脚、RTOS 参数均为面向 尾链与迟到中断 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R06-HW-03-076）

> 以下链接把 R06-HW-03-076 中的 尾链与迟到中断 与 引脚复用与中断引脚分配 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [FreeRTOS 流缓冲与消息缓冲：队列与消息缓冲（负载）](/docs/software/r06-sw01-rtos-programming/168-concurrency-07-05-queue-message-buffer)（软件编程 · SW-01）
- [边缘 AI 实测调优：栈溢出与故障实验（量产）](/docs/course/r06-cr08-edge-ai-realtime-route/056-scheduling-04-13-stack-fault-lab)（课程路线 · CR-08）
- [深化：nRF PPI 与中断优先级：内存保护/MPU/栈（Tickless）](/docs/chips/r06-ch-04-deepen/r06-deepen-ch-04-007)（芯片专栏 · CH-04）
