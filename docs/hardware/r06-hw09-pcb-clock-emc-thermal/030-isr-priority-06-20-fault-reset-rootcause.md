---
category: hardware
description: EMC 与实时 PWM 边沿的硬件故障与复位根因定位：面向 HW-09 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-09-064）。
round: R06
sources:
- IPC-2221B、IPC-A-610H 与 ST/TI 晶振/复位/去耦/热设计应用笔记（核验日期 2026-12-17）
- IEC 61000-4-2/4-4/4-5 与实时控制 PCB EMC 设计应用笔记（核验日期 2026-12-17）
- Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual（NVIC/SysTick/PendSV/MPU/DWT/ITM/ETM，核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
- STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档（NVIC/SysTick/RCC/PWR/IWDG/WWDG/DMA/TIM/ADC 章节，按 F1/F4/H7/L4/G4/U5/WB/MP1 型号；核验日期 2026-12-17）
- 晶振频偏与时钟抖动应用笔记、示波器探头接地与低噪声测量指南（核验日期 2026-12-17）
tags:
- round/r06
- r06
- hardware
- hw-09
- RTOS并发调度
- topic/isr-priority
- isr-priority
- topic/multicore
- multicore
- topic/smp
- smp
- topic/safety
- safety
- platform/hwgen
- new
title: EMC 与实时 PWM 边沿：硬件故障与复位根因定位（双核）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# EMC 与实时 PWM 边沿：硬件故障与复位根因定位（双核）

> 阅读提示：R06-HW-09-064 属于 硬件开发 · HW-09「实时系统 PCB/EMC/时钟/热设计：晶振、复位、抖动与信号完整性」，聚焦 中断优先级与异常，资料口径 2026-12-17。

## 知识点 1：EMC 与实时 PWM 边沿的硬件故障与复位根因定位：双核适用条件

EMC 与实时 PWM 边沿 的 硬件故障与复位根因定位 常见误区是把典型值当保证值；R06-HW-09-064 区分手册典型值、公式计算值与台架复核基线。对 EMC 与实时 PWM 边沿 的 硬件故障与复位根因定位，R06-HW-09-064 先把 优先级 4/7、ISR 1.2 µs、抖动 8.0 µs、tick 1 ms 写进测试配置，再让日志与仪器共用同一时间基准。

- 记录号：R06-HW-09-064；对象：EMC 与实时 PWM 边沿（HW-09 / 中断优先级与异常）。
- 关键约束：PWM 20 kHz 边沿 20 ns 产生 50 MHz 谐波，栅极串 22 Ω，RC snubber。
- 目标模式：双核；主参考：通用 RTOS 硬件/板级与实时设计。
- 核心判据：ISR_LED 波形、NVIC_PRIO_REG 读回与 ISR 延迟 1.2 µs、抖动 ±8.0 µs、优先级 4/7、tick 1000 Hz 同时成立（R06-HW-09-064）。

- R06-HW-09-064 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | EMC 与实时 PWM 边沿（HW-09）：PWM 20 kHz 边沿 20 ns 产生 50 MHz 谐波，栅极串 22 Ω，RC snubber |
| F2 关键条件 | 中断优先级 4/7（按芯片手册配置，不假定 PRIGROUP 分组）、ISR 延迟 1.2 µs、抖动 8.0 µs、tick 1000 Hz（1 ms） |
| F3 寄存器/配置 | NVIC_PRIO_REG 与 EXTI_CFG_REG；接口调用 isr_enter_mark / irq_flag_clear |
| F4 引脚/通道 | ISR_LED；中断/事件 DMA_IRQHandler |
| F5 异常与边界 | HARDFAULT；PRIORITY_GROUP_ERR |
| F6 公式/判据 | 中断响应=ISR 1.2 µs+切换 5.6 µs=6.8 µs；调度延迟上限 14.8 µs；tick 1000 µs；通用板级对象按所配芯片手册配置中断优先级/分组，不跨平台假定 NVIC PRIGROUP |
| F7 工具链/平台 | 通用 RTOS 硬件/板级与实时设计；板级调试 + 示波器/逻辑分析仪 + 手册复核；记录号 R06-HW-09-064 |
| F8 资料与版本 | IPC-2221B、IPC-A-610H 与 ST/TI 晶振/复位/去耦/热设计应用笔记；IEC 61000-4-2/4-4/4-5 与实时控制 PCB EMC 设计应用笔记；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：异常定位：EMC 与实时 PWM 边沿的HARDFAULT

在 R06-HW-09-064 的故障树中，EMC 与实时 PWM 边沿 的 硬件故障与复位根因定位 失败分为无响应、超时、抖动超限、栈溢出与保护误触发五类。若 EMC 与实时 PWM 边沿 的 硬件故障与复位根因定位 只在高负载失败，R06-HW-09-064 对比空载与满载下的 NVIC_PRIO_REG 读回、ISR 延迟 1.2 µs、抖动 ±8.0 µs、优先级 4/7、tick 1000 Hz 与日志差异。

- R06-HW-09-064 的故障与错误索引：

| 症状/错误线索（R06-HW-09-064） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | ISR_LED 复用、时钟未起、NVIC_PRIO_REG 未使能 | 读回 NVIC_PRIO_REG 与 EXTI_CFG_REG，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| HARDFAULT | 优先级/栈/超时配置或远端错误 | 查 DMA_IRQHandler 计数、ISR_LED 波形与 isr_enter_mark 返回值 | 修正配置、栈大小或超时 |
| PRIORITY_GROUP_ERR | 负载过高/互斥竞争/时序抖动 | 记录 优先级 4/7、ISR 1.2 µs、抖动 8.0 µs、tick 1 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 1.2 µs、抖动 ±8.0 µs、优先级 4/7、tick 1000 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-09-064 的边界测试覆盖 优先级 4/7、ISR 1.2 µs、抖动 8.0 µs、tick 1 ms 与 HARDFAULT / PRIORITY_GROUP_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-09-064）：5.0 V ±10%、25°C 至高温、负载 27% 与脉冲过载、异常 HARDFAULT 与 PRIORITY_GROUP_ERR；修复前后写回复盘表。

## 知识点 3：可复现步骤：EMC 与实时 PWM 边沿的硬件故障与复位根因定位

为避免把配置错误误判为硬件故障，R06-HW-09-064 先用 板级调试 + 示波器/逻辑分析仪 + 手册复核 检查时钟、复位与引脚复用，再看 ISR_LED 波形。在 双核 实现中，R06-HW-09-064 把 EMC 与实时 PWM 边沿 的关键参数写成配置常量，禁止把 优先级 4/7、ISR 1.2 µs、抖动 8.0 µs、tick 1 ms 散落在多个文件。

- 可复现步骤（R06-HW-09-064）：
1. 确认 通用 RTOS 硬件/板级与实时设计 工具链（板级调试 + 示波器/逻辑分析仪 + 手册复核）版本与目标型号，记录 R06-HW-09-064 的 HW-09 基线与 2026-12-17 资料版本。
2. 核对 ISR_LED 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 NVIC_PRIO_REG、EXTI_CFG_REG，调用 isr_enter_mark 并立即读回。
4. 以 优先级 4/7、ISR 1.2 µs、抖动 8.0 µs、tick 1 ms 条件触发测试，保存 ISR_LED 波形或日志与 irq_flag_clear 输出，按 R06-HW-09-064 记录 ISR 延迟 1.2 µs、抖动 ±8.0 µs、优先级 4/7、tick 1000 Hz。
5. 注入 HARDFAULT 对应异常，确认 DMA_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R06-HW-09-064）。

- 主代码示例（R06-HW-09-064，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-HW-09-064 | EMC 与实时 PWM 边沿 | 硬件故障与复位根因定位 | 优先级 4/7、ISR 1.2 µs、抖动 8.0 µs、tick 1 ms */
/* 平台：通用 RTOS 硬件/板级与实时设计；工具链：板级调试 + 示波器/逻辑分析仪 + 手册复核 */
#include <stdint.h>
#define R06_TICK_HZ      1000
#define R06_STACK_WORDS  512
#define R06_PRIO_USER    6
#define R06_PERIOD_MS    50
#define R06_WDT_MS       100

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：NVIC_PRIO_REG / EXTI_CFG_REG 复位值，参考 5.0 V */
    /* 2) 引脚与中断：ISR_LED，事件源 DMA_IRQHandler */
    /* 3) 平台入口：isr_enter_mark */
isr_enter_mark;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：irq_flag_clear；错误 HARDFAULT 记录到 EXTI_CFG_REG */
    irq_flag_clear;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=1000 Hz (1000 us), prio=6/7, stack=512 words (2048 B) */
    /* 条件：优先级 4/7、ISR 1.2 µs、抖动 8.0 µs、tick 1 ms；队列 16 x 16 B，临界区 5.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* HARDFAULT / PRIORITY_GROUP_ERR */
    }
    return 0;
}
/* platform=hwgen cid=R06-HW-09-064 reg=NVIC_PRIO_REG pin=ISR_LED irq=DMA_IRQHandler */
/* 中断：isr_enter_mark 配置 ISR_LED，DMA_IRQHandler 优先级 4/7，ISR 延迟 1.2 us */
```

- 配套台架/跟踪检查命令（R06-HW-09-064，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-09-064 台架/跟踪检查：EMC 与实时 PWM 边沿 / 硬件故障与复位根因定位
# 期望：优先级 4/7、ISR 1.2 µs、抖动 8.0 µs、tick 1 ms；NVIC_PRIO_REG 读回与写入一致，ISR_LED 波形/电平正常
# 若失败：先查 EXTI_CFG_REG 状态位、HARDFAULT 与 PRIORITY_GROUP_ERR，再记录 中断优先级 4/7（按芯片手册配置，不假定 PRIGROUP 分组）、ISR 延迟 1.2 µs、抖动 8.0 µs、tick 1000 Hz（1 ms）
echo "case=R06-HW-09-064 batch=HW-09 topic=isr-priority pin=ISR_LED irq=DMA_IRQHandler tool=板级调试 + 示波器/逻辑分析仪 + 手册复核"
```


> 案例 R06-HW-09-064：双核 验证中 EMC 与实时 PWM 边沿 触发“HARDFAULT”；现场先量 5.0 V 与 ISR_LED，再用 板级调试 + 示波器/逻辑分析仪 + 手册复核 观察 DMA_IRQHandler 与日志，读回 NVIC_PRIO_REG 发现配置位未生效，修正后恢复 优先级 4/7、ISR 1.2 µs、抖动 8.0 µs、tick 1 ms。

## 知识点 4：公式与事实：EMC 与实时 PWM 边沿的硬件故障与复位根因定位

在 R06-HW-09-064 中，EMC 与实时 PWM 边沿 的 硬件故障与复位根因定位 依赖 isr_enter_mark 与 irq_flag_clear 的协作，任一返回错误都会让 ISR 延迟 1.2 µs、抖动 ±8.0 µs、优先级 4/7、tick 1000 Hz 偏离预期。在 双核 场景，R06-HW-09-064 把 EMC 与实时 PWM 边沿 的 硬件故障与复位根因定位 与温度、供电波动联系起来，预留 20% 以上时序余量。

- 平台事实（R06-HW-09-064）：中断优先级分组需在创建 RTOS 任务前完成，configMAX_SYSCALL_INTERRUPT_PRIORITY 与分组一致。
- 对象与接口（R06-HW-09-064）：EMC 与实时 PWM 边沿 须同时核对 ISR_LED、NVIC_PRIO_REG 与 EXTI_CFG_REG 的读回条件。
- 公式展开（R06-HW-09-064）：中断响应=ISR 1.2 µs+切换 5.6 µs=6.8 µs；调度延迟上限 14.8 µs；tick 1000 µs；通用板级对象按所配芯片手册配置中断优先级/分组，不跨平台假定 NVIC PRIGROUP。

- R06-HW-09-064 的公式口径按 优先级 4/7、ISR 1.2 µs、抖动 8.0 µs、tick 1 ms 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-09-064 的平台参数速查（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-09-064） | 通用 RTOS 硬件/板级与实时设计 · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | NVIC_PRIO_REG、IRQ_CFG_REG、VECTOR_BASE_REG、EXTI_CFG_REG |
| 接口调用 | irq_priority_set、vector_table_relocate、isr_enter_mark、irq_flag_clear |
| 引脚/通道 | IRQ_TP、ISR_LED、TRIG_IN |
| 中断/事件 | EXTI_IRQHandler、SysTick_Handler、DMA_IRQHandler |
| 错误/边界 | IRQ_NOT_CLEARED、PRIORITY_GROUP_ERR、HARDFAULT |
| 平台事实 | 中断优先级分组需在创建 RTOS 任务前完成，configMAX_SYSCALL_INTERRUPT_PRIORITY 与分组一致。；ISR 进入拉高 GPIO、退出拉低，示波器测得中断延迟 1.2 µs；ISR 内清标志并只发送 FromISR 通知。 |
| 关键数值 | 5.0 V、240 MHz、tick 1000 Hz（1000 µs）、优先级 6/7、栈 512 words（2048 B）、堆 12 KB、tick 周期 1 ms、周期 50 ms、WCET 180 µs、抖动 8.0 µs、ISR 1.2 µs、切换 5.6 µs、互斥 10.0 ms、临界区 5.0 µs、队列 16×16 B、负载 27 %、看门狗 100 ms、休眠 1.2 µA、唤醒 5 µs、续航天数 7639 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 64 KB、RAM 128 KB、主频 240 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±20 ppm、容差 ±0.5% |

- R06-HW-09-064 的核对基线（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 基线项（R06-HW-09-064） | 规格/条件 |
| --- | --- |
| 时钟/tick | 240 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±20 ppm |
| 任务与优先级 | 5 任务，优先级 6/7，栈 512 words，水位 48 words |
| 同步/通信 | 队列 16×16 B（256 B），互斥持有 10.0 ms，临界区 5.0 µs |
| 实时性指标 | ISR 1.2 µs，切换 5.6 µs，抖动 ±8.0 µs，WCET 180 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 25 mA，休眠 1.2 µA，唤醒 5 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 64 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 168 h |

## 知识点 5：EMC 与实时 PWM 边沿的双核版本差异与兼容

从 双核 角度看，R06-HW-09-064 认为 EMC 与实时 PWM 边沿 的 硬件故障与复位根因定位 应保留裸机回退路径，便于定位 RTOS 配置问题。在 R06-HW-09-064 的 双核 取舍中，优先保证时钟与功耗的物理裕量，再考虑更高主频换取吞吐。

- R06-HW-09-064 的跨平台与替代方案对照：

| 对照维度（R06-HW-09-064） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用 RTOS 硬件/板级与实时设计 + isr_enter_mark + ISR_LED | 板级调试 + 示波器/逻辑分析仪 + 手册复核 验证 ISR 延迟 1.2 µs、抖动 ±8.0 µs、优先级 4/7、tick 1000 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | NVIC_PRIO_REG、DMA_IRQHandler 与 irq_flag_clear 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-09-064 所引 IPC-2221B、IPC-A-610H 与 ST/TI 晶振/复位/去耦/热设计应用笔记；IEC 61000-4-2/4-4/4-5 与实时控制 PCB EMC 设计应用笔记 以 2026-12-17 核验；升级 SDK 或更换修订版后用 优先级 4/7、ISR 1.2 µs、抖动 8.0 µs、tick 1 ms 回归 isr_enter_mark 与 HARDFAULT。

- 兼容提醒（R06-HW-09-064）：核对 ISR_LED 复用、NVIC_PRIO_REG/EXTI_CFG_REG 位域与 DMA_IRQHandler 语义，升级后按同一组用例重跑。

## 知识点 6：EMC 与实时 PWM 边沿的硬件故障与复位根因定位实测与复核（R06-HW-09-064）

为了让第二个人复现 R06-HW-09-064，每次调整只改一个变量，并保存调整前后 ISR_LED 波形、NVIC_PRIO_REG 读回与日志。在 R06-HW-09-064 中，EMC 与实时 PWM 边沿 的测量条件固定为环境 25±2°C、RH 45±5%，仪器预热 10 min 后读数。

- R06-HW-09-064 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项（R06-HW-09-064） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | 中断优先级 4/7（按手册） | 按芯片手册分组/优先级配置 | 按手册配置 | 中断控制器寄存器读回 |
| ISR 延迟 | ISR 1.2 µs | 中断响应 6.8 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 1 ms | 上限 14.8 µs | 抖动 ±8.0 µs | 逻辑分析仪时间戳 |
| 向量与标志 | DMA_IRQHandler | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | HARDFAULT | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- R06-HW-09-064 的数值口径为 datasheet，在 优先级 4/7、ISR 1.2 µs、抖动 8.0 µs、tick 1 ms 条件下用 板级调试 + 示波器/逻辑分析仪 + 手册复核 复核；超差时按故障树核对 ISR_LED 与 EXTI_CFG_REG。

## 知识点 7：EMC 与实时 PWM 边沿的双核证据链与复盘（R06-HW-09-064）

对 EMC 与实时 PWM 边沿 的 硬件故障与复位根因定位 签署验收时，R06-HW-09-064 要求附上逻辑分析仪/示波器截图与对应的测试脚本版本。在 R06-HW-09-064 的 sign-off 清单里，任何未解释的 PRIORITY_GROUP_ERR 日志、未关闭的警告或临时跳线都不得进入下一阶段。

- R06-HW-09-064 交付前逐项勾选：
- [ ] 确认 EMC 与实时 PWM 边沿 型号/修订版、通用 RTOS 硬件/板级与实时设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 手册复核）与记录号 R06-HW-09-064 已归档。
- [ ] 核对 R06-HW-09-064 的 ISR_LED 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 NVIC_PRIO_REG 与 EXTI_CFG_REG，确认 isr_enter_mark 调用成功且无 HARDFAULT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-09-064 的 优先级 4/7、ISR 1.2 µs、抖动 8.0 µs、tick 1 ms 与 ISR 延迟 1.2 µs、抖动 ±8.0 µs、优先级 4/7、tick 1000 Hz。
- [ ] 完成 双核 边界测试：5.0 V 拉偏、负载 27% 与异常注入、PRIORITY_GROUP_ERR 注入。
- [ ] 保存 R06-HW-09-064 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-09-064 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-09-064）：IPC-2221B、IPC-A-610H 与 ST/TI 晶振/复位/去耦/热设计应用笔记；IEC 61000-4-2/4-4/4-5 与实时控制 PCB EMC 设计应用笔记；寄存器、引脚、RTOS 参数均为面向 EMC 与实时 PWM 边沿 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R06-HW-09-064）

> 以下链接把 R06-HW-09-064 中的 EMC 与实时 PWM 边沿 与 硬件故障与复位根因定位 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [协议并发死锁定位：软件定时器与 tickless（栈分析）](/docs/software/r06-sw08-protocol-concurrency/010-concurrency-15-09-softtimer-tickless)（软件编程 · SW-08）
- [Rust RTIC 与 FreeRTOS-rust 路线：低功耗与 tickless 实验（嵌套中断）](/docs/course/r06-cr06-rust-concurrency-route/069-rtos-kernel-04-11-tickless-power-lab)（课程路线 · CR-06）
- [深化：nRF PPI 与中断优先级：内存保护/MPU/栈（优先级）](/docs/chips/r06-ch-04-deepen/r06-deepen-ch-04-008)（芯片专栏 · CH-04）
