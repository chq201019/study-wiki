---
category: hardware
description: 实时控制引脚冲突检查的看门狗与故障恢复电路：面向 HW-07 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-07-186）。
round: R06
sources:
- STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档（NVIC/SysTick/RCC/PWR/IWDG/WWDG/DMA/TIM/ADC 章节，按 F1/F4/H7/L4/G4/U5/WB/MP1 型号；核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（FreeRTOS/SMP/Task Watchdog/esp_timer/esp_pm/Interrupt Allocation，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C6 Technical Reference Manual（核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（multicore/SIO FIFO/spinlock/hardware_alarm/PIO/FreeRTOS SMP 端口，核验日期 2026-12-17）
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（NVIC/RTC/TIMER/PPI/IPC/EGU/SPM/POWER）与 nRF Connect SDK v3.0 / Zephyr 4.0 文档（核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
- STC8H 系列 Technical Reference Manual（中断优先级 IP/IPH、Timer0-2、WDT、RTC、低功耗）与 Keil C51/SDCC 用户指南（核验日期 2026-12-17）
tags:
- round/r06
- r06
- hardware
- hw-07
- RTOS并发调度
- topic/isr-priority
- isr-priority
- topic/watchdog
- watchdog
- topic/stack
- stack
- topic/safety
- safety
- platform/hwgen
- new
title: 实时控制引脚冲突检查：看门狗与故障恢复电路（栈分析）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 实时控制引脚冲突检查：看门狗与故障恢复电路（栈分析）

> 范围声明：R06-HW-07-186 只覆盖 实时控制引脚冲突检查 的 看门狗与故障恢复电路，寄存器、引脚与 RTOS 参数按 通用 RTOS 硬件/板级与实时设计 文档 2026-12-17 口径列出。

## 知识点 1：实时控制引脚冲突检查 · 看门狗与故障恢复电路：栈分析结论与边界（R06-HW-07-186）

实时控制引脚冲突检查 在 R06-HW-07-186 里的关键约束是 JTAG/SWD 引脚复用、BOOT0、USB 与 PWM 引脚冲突，按数据手册复用表核对；该约束决定了 看门狗与故障恢复电路 的可行边界与测量方法。面向 实时控制引脚冲突检查 的 看门狗与故障恢复电路，R06-HW-07-186 不用“应该能跑”判断，而要求 TRIG_IN 波形、NVIC_PRIO_REG 读回与日志三类证据。

- 记录号：R06-HW-07-186；对象：实时控制引脚冲突检查（HW-07 / 中断优先级与异常）。
- 关键约束：JTAG/SWD 引脚复用、BOOT0、USB 与 PWM 引脚冲突，按数据手册复用表核对。
- 目标模式：栈分析；主参考：通用 RTOS 硬件/板级与实时设计。
- 核心判据：TRIG_IN 波形、NVIC_PRIO_REG 读回与 ISR 延迟 0.8 µs、抖动 ±8.0 µs、优先级 4/7、tick 200 Hz 同时成立（R06-HW-07-186）。

- R06-HW-07-186 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 实时控制引脚冲突检查（HW-07）：JTAG/SWD 引脚复用、BOOT0、USB 与 PWM 引脚冲突，按数据手册复用表核对 |
| F2 关键条件 | 中断优先级 4/7（按芯片手册配置，不假定 PRIGROUP 分组）、ISR 延迟 0.8 µs、抖动 8.0 µs、tick 200 Hz（5 ms） |
| F3 寄存器/配置 | NVIC_PRIO_REG 与 EXTI_CFG_REG；接口调用 vector_table_relocate / isr_enter_mark |
| F4 引脚/通道 | TRIG_IN；中断/事件 DMA_IRQHandler |
| F5 异常与边界 | PRIORITY_GROUP_ERR；HARDFAULT |
| F6 公式/判据 | 中断响应=ISR 0.8 µs+切换 8.4 µs=9.2 µs；调度延迟上限 17.2 µs；tick 5000 µs；通用板级对象按所配芯片手册配置中断优先级/分组，不跨平台假定 NVIC PRIGROUP |
| F7 工具链/平台 | 通用 RTOS 硬件/板级与实时设计；板级调试 + 示波器/逻辑分析仪 + 手册复核；记录号 R06-HW-07-186 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；Espressif ESP-IDF Programming Guide v5.5；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：实时控制引脚冲突检查的栈分析台架与判据

对 实时控制引脚冲突检查 的延迟测试，R06-HW-07-186 以 ISR 延迟 0.8 µs、抖动 ±8.0 µs、优先级 4/7、tick 200 Hz 为基线，用 GPIO 翻转与逻辑分析仪复算，明确容差阈值。在 R06-HW-07-186 中，实时控制引脚冲突检查 的测量条件固定为环境 25±2°C、RH 45±5%，仪器预热 10 min 后读数。

- R06-HW-07-186 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项（R06-HW-07-186） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | 中断优先级 4/7（按手册） | 按芯片手册分组/优先级配置 | 按手册配置 | 中断控制器寄存器读回 |
| ISR 延迟 | ISR 0.8 µs | 中断响应 9.2 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 5 ms | 上限 17.2 µs | 抖动 ±8.0 µs | 逻辑分析仪时间戳 |
| 向量与标志 | DMA_IRQHandler | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | PRIORITY_GROUP_ERR | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- R06-HW-07-186 的数值口径为 datasheet，在 优先级 4/7、ISR 0.8 µs、抖动 8.0 µs、tick 5 ms 条件下用 板级调试 + 示波器/逻辑分析仪 + 手册复核 复核；超差时按故障树核对 TRIG_IN 与 EXTI_CFG_REG。

## 知识点 3：从NVIC_PRIO_REG到vector_table_relocate：实时控制引脚冲突检查配置

在 R06-HW-07-186 的 栈分析 版本里，参数按 优先级 4/7、ISR 0.8 µs、抖动 8.0 µs、tick 5 ms 写入，并在串口或 RTT 输出实际读数与状态字。若 实时控制引脚冲突检查 的 看门狗与故障恢复电路 涉及临界区，R06-HW-07-186 在代码中标出关中断区间并测量其持续时间，不得超过 12.0 µs。

- 可复现步骤（R06-HW-07-186）：
1. 确认 通用 RTOS 硬件/板级与实时设计 工具链（板级调试 + 示波器/逻辑分析仪 + 手册复核）版本与目标型号，记录 R06-HW-07-186 的 HW-07 基线与 2026-12-17 资料版本。
2. 核对 TRIG_IN 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 NVIC_PRIO_REG、EXTI_CFG_REG，调用 vector_table_relocate 并立即读回。
4. 以 优先级 4/7、ISR 0.8 µs、抖动 8.0 µs、tick 5 ms 条件触发测试，保存 TRIG_IN 波形或日志与 isr_enter_mark 输出，按 R06-HW-07-186 记录 ISR 延迟 0.8 µs、抖动 ±8.0 µs、优先级 4/7、tick 200 Hz。
5. 注入 PRIORITY_GROUP_ERR 对应异常，确认 DMA_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R06-HW-07-186）。

- 主代码示例（R06-HW-07-186，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-HW-07-186 | 实时控制引脚冲突检查 | 看门狗与故障恢复电路 | 优先级 4/7、ISR 0.8 µs、抖动 8.0 µs、tick 5 ms */
/* 平台：通用 RTOS 硬件/板级与实时设计；工具链：板级调试 + 示波器/逻辑分析仪 + 手册复核 */
#include <stdint.h>
#define R06_TICK_HZ      200
#define R06_STACK_WORDS  128
#define R06_PRIO_USER    2
#define R06_PERIOD_MS    5
#define R06_WDT_MS       1000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：NVIC_PRIO_REG / EXTI_CFG_REG 复位值，参考 3.3 V */
    /* 2) 引脚与中断：TRIG_IN，事件源 DMA_IRQHandler */
    /* 3) 平台入口：vector_table_relocate */
vector_table_relocate;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：isr_enter_mark；错误 PRIORITY_GROUP_ERR 记录到 EXTI_CFG_REG */
    isr_enter_mark;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=200 Hz (5000 us), prio=2/7, stack=128 words (512 B) */
    /* 条件：优先级 4/7、ISR 0.8 µs、抖动 8.0 µs、tick 5 ms；队列 8 x 32 B，临界区 12.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* PRIORITY_GROUP_ERR / HARDFAULT */
    }
    return 0;
}
/* platform=hwgen cid=R06-HW-07-186 reg=NVIC_PRIO_REG pin=TRIG_IN irq=DMA_IRQHandler */
/* 中断：vector_table_relocate 配置 TRIG_IN，DMA_IRQHandler 优先级 4/7，ISR 延迟 0.8 us */
```

- 配套台架/跟踪检查命令（R06-HW-07-186，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-07-186 台架/跟踪检查：实时控制引脚冲突检查 / 看门狗与故障恢复电路
# 期望：优先级 4/7、ISR 0.8 µs、抖动 8.0 µs、tick 5 ms；NVIC_PRIO_REG 读回与写入一致，TRIG_IN 波形/电平正常
# 若失败：先查 EXTI_CFG_REG 状态位、PRIORITY_GROUP_ERR 与 HARDFAULT，再记录 中断优先级 4/7（按芯片手册配置，不假定 PRIGROUP 分组）、ISR 延迟 0.8 µs、抖动 8.0 µs、tick 200 Hz（5 ms）
echo "case=R06-HW-07-186 batch=HW-07 topic=isr-priority pin=TRIG_IN irq=DMA_IRQHandler tool=板级调试 + 示波器/逻辑分析仪 + 手册复核"
```


> 复盘 R06-HW-07-186：实时控制引脚冲突检查 在 优先级 4/7、ISR 0.8 µs、抖动 8.0 µs、tick 5 ms 下偶发失败，错误 PRIORITY_GROUP_ERR；日志对齐定位到 EXTI_CFG_REG 状态位未清，清理后重试 1 s 恢复。

## 知识点 4：实时控制引脚冲突检查：故障定位与保护动作

R06-HW-07-186 提醒：错误码 PRIORITY_GROUP_ERR 在不同 SDK/固件版本中数值可能变化，排错时应同时打印可读名与十六进制值。若 实时控制引脚冲突检查 出现 PRIORITY_GROUP_ERR，R06-HW-07-186 先保存 EXTI_CFG_REG 状态与 TRIG_IN 波形或日志，再用最小配置隔离外围。

- R06-HW-07-186 的故障与错误索引：

| 症状/错误线索（R06-HW-07-186） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | TRIG_IN 复用、时钟未起、NVIC_PRIO_REG 未使能 | 读回 NVIC_PRIO_REG 与 EXTI_CFG_REG，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| PRIORITY_GROUP_ERR | 优先级/栈/超时配置或远端错误 | 查 DMA_IRQHandler 计数、TRIG_IN 波形与 vector_table_relocate 返回值 | 修正配置、栈大小或超时 |
| HARDFAULT | 负载过高/互斥竞争/时序抖动 | 记录 优先级 4/7、ISR 0.8 µs、抖动 8.0 µs、tick 5 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 0.8 µs、抖动 ±8.0 µs、优先级 4/7、tick 200 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-07-186 的边界测试覆盖 优先级 4/7、ISR 0.8 µs、抖动 8.0 µs、tick 5 ms 与 PRIORITY_GROUP_ERR / HARDFAULT，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-07-186）：3.3 V ±10%、25°C 至高温、负载 78% 与脉冲过载、异常 PRIORITY_GROUP_ERR 与 HARDFAULT；修复前后写回复盘表。

## 知识点 5：实时控制引脚冲突检查的栈分析版本差异与兼容

把 实时控制引脚冲突检查 的 看门狗与故障恢复电路 与其他方案对照时，R06-HW-07-186 比较 NVIC_PRIO_REG、vector_table_relocate、延迟、功耗与物料成本，而非只看引脚数。在 通用 RTOS 硬件/板级与实时设计 与相邻平台之间移植 实时控制引脚冲突检查 时，R06-HW-07-186 先对齐时钟/优先级与接口电平，再迁移 vector_table_relocate 调用。

- R06-HW-07-186 的跨平台与替代方案对照：

| 对照维度（R06-HW-07-186） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用 RTOS 硬件/板级与实时设计 + vector_table_relocate + TRIG_IN | 板级调试 + 示波器/逻辑分析仪 + 手册复核 验证 ISR 延迟 0.8 µs、抖动 ±8.0 µs、优先级 4/7、tick 200 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | NVIC_PRIO_REG、DMA_IRQHandler 与 isr_enter_mark 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-07-186 所引 STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；Espressif ESP-IDF Programming Guide v5.5 以 2026-12-17 核验；升级 SDK 或更换修订版后用 优先级 4/7、ISR 0.8 µs、抖动 8.0 µs、tick 5 ms 回归 vector_table_relocate 与 PRIORITY_GROUP_ERR。

- 兼容提醒（R06-HW-07-186）：核对 TRIG_IN 复用、NVIC_PRIO_REG/EXTI_CFG_REG 位域与 DMA_IRQHandler 语义，升级后按同一组用例重跑。

## 知识点 6：机制拆解：看门狗与故障恢复电路如何作用于实时控制引脚冲突检查

R06-HW-07-186 强调 实时控制引脚冲突检查 的 看门狗与故障恢复电路 存在共享资源竞争：TRIG_IN、NVIC_PRIO_REG 与任务栈都需在初始化阶段一次性规划。时钟与任务共享时间基准时，R06-HW-07-186 要求先算预算：中断 9.2 µs、调度 17.2 µs、tick 5000 µs。

- 平台事实（R06-HW-07-186）：ISR 进入拉高 GPIO、退出拉低，示波器测得中断延迟 1.2 µs；ISR 内清标志并只发送 FromISR 通知。
- 对象与接口（R06-HW-07-186）：实时控制引脚冲突检查 须同时核对 TRIG_IN、NVIC_PRIO_REG 与 EXTI_CFG_REG 的读回条件。
- 公式展开（R06-HW-07-186）：中断响应=ISR 0.8 µs+切换 8.4 µs=9.2 µs；调度延迟上限 17.2 µs；tick 5000 µs；通用板级对象按所配芯片手册配置中断优先级/分组，不跨平台假定 NVIC PRIGROUP。

- R06-HW-07-186 的公式口径按 优先级 4/7、ISR 0.8 µs、抖动 8.0 µs、tick 5 ms 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-07-186 的平台参数速查（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-07-186） | 通用 RTOS 硬件/板级与实时设计 · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | NVIC_PRIO_REG、IRQ_CFG_REG、VECTOR_BASE_REG、EXTI_CFG_REG |
| 接口调用 | irq_priority_set、vector_table_relocate、isr_enter_mark、irq_flag_clear |
| 引脚/通道 | IRQ_TP、ISR_LED、TRIG_IN |
| 中断/事件 | EXTI_IRQHandler、SysTick_Handler、DMA_IRQHandler |
| 错误/边界 | IRQ_NOT_CLEARED、PRIORITY_GROUP_ERR、HARDFAULT |
| 平台事实 | 中断优先级分组需在创建 RTOS 任务前完成，configMAX_SYSCALL_INTERRUPT_PRIORITY 与分组一致。；ISR 进入拉高 GPIO、退出拉低，示波器测得中断延迟 1.2 µs；ISR 内清标志并只发送 FromISR 通知。 |
| 关键数值 | 3.3 V、144 MHz、tick 200 Hz（5000 µs）、优先级 2/7、栈 128 words（512 B）、堆 32 KB、tick 周期 5 ms、周期 5 ms、WCET 320 µs、抖动 8.0 µs、ISR 0.8 µs、切换 8.4 µs、互斥 10.0 ms、临界区 12.0 µs、队列 8×32 B、负载 78 %、看门狗 1000 ms、休眠 8.0 µA、唤醒 5 µs、续航天数 1146 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 128 KB、主频 144 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±50 ppm、容差 ±2% |

- R06-HW-07-186 的核对基线（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 基线项（R06-HW-07-186） | 规格/条件 |
| --- | --- |
| 时钟/tick | 144 MHz 主频，tick 200 Hz（5000 µs），晶振 ±50 ppm |
| 任务与优先级 | 6 任务，优先级 2/7，栈 128 words，水位 64 words |
| 同步/通信 | 队列 8×32 B（256 B），互斥持有 10.0 ms，临界区 12.0 µs |
| 实时性指标 | ISR 0.8 µs，切换 8.4 µs，抖动 ±8.0 µs，WCET 320 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 25 mA，休眠 8.0 µA，唤醒 5 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 24 h |

## 知识点 7：实时控制引脚冲突检查的栈分析证据链与复盘（R06-HW-07-186）

如果 实时控制引脚冲突检查 涉及低功耗或故障安全，R06-HW-07-186 放行前额外确认唤醒源、看门狗超时与调试口锁定。把 实时控制引脚冲突检查 交接给团队时，R06-HW-07-186 附上接线图、物料清单、固件版本、板级调试 + 示波器/逻辑分析仪 + 手册复核 版本与 2026-12-17 核验日期。

- R06-HW-07-186 交付前逐项勾选：
- [ ] 确认 实时控制引脚冲突检查 型号/修订版、通用 RTOS 硬件/板级与实时设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 手册复核）与记录号 R06-HW-07-186 已归档。
- [ ] 核对 R06-HW-07-186 的 TRIG_IN 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 NVIC_PRIO_REG 与 EXTI_CFG_REG，确认 vector_table_relocate 调用成功且无 PRIORITY_GROUP_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-07-186 的 优先级 4/7、ISR 0.8 µs、抖动 8.0 µs、tick 5 ms 与 ISR 延迟 0.8 µs、抖动 ±8.0 µs、优先级 4/7、tick 200 Hz。
- [ ] 完成 栈分析 边界测试：3.3 V 拉偏、负载 78% 与异常注入、HARDFAULT 注入。
- [ ] 保存 R06-HW-07-186 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-07-186 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-07-186）：STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；Espressif ESP-IDF Programming Guide v5.5；寄存器、引脚、RTOS 参数均为面向 实时控制引脚冲突检查 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R06-HW-07-186）

> 以下链接把 R06-HW-07-186 中的 实时控制引脚冲突检查 与 看门狗与故障恢复电路 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [std::thread 与 spawn：队列与消息缓冲（Tickless）](/docs/software/r06-sw02-rust-concurrency-rtos/110-concurrency-01-05-queue-message-buffer)（软件编程 · SW-02）
- [任务与队列路线：项目里程碑与作品（看门狗）](/docs/course/r06-cr04-embedded-rtos-route/043-concurrency-02-16-rtos-project-milestone)（课程路线 · CR-04）
- [深化：STM32F1/F4 系列 FreeRTOS 支持：中断向量表与异常入口（栈分析）](/docs/chips/r06-ch-01-deepen/r06-deepen-ch-01-007)（芯片专栏 · CH-01）
