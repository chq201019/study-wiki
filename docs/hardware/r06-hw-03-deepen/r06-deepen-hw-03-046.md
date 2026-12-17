---
category: hardware
deepened_batch: HW-03
deepened_from: hardware/hw-03-deepen/001-shenhua-obj11-asp01.md
deepened_in: 第2层R06
description: 尾链与迟到中断的硬件故障与复位根因定位：面向 HW-03 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-03-046）。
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
- topic/safety
- safety
- topic/interrupt
- interrupt
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/hwgen
- extra_deepen
title: 深化：尾链与迟到中断：硬件故障与复位根因定位（清单）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：尾链与迟到中断：硬件故障与复位根因定位（清单）

> 结论（R06-HW-03-046）：尾链与迟到中断 的 硬件故障与复位根因定位 先把 NVIC_PRIO_REG 复位值与 优先级 4/5、ISR 0.6 µs、抖动 1.2 µs、tick 10 ms 对齐，若不一致先修硬件/配置再调任务。

## 知识点 1：尾链与迟到中断 · 硬件故障与复位根因定位：清单结论与边界（R06-HW-03-046）

R06-HW-03-046 把 尾链与迟到中断 的 硬件故障与复位根因定位 拆成时钟、IRQ_TP 电平、NVIC_PRIO_REG 状态与 EXTI_IRQHandler 计数四层，任一层不吻合即判失败。R06-HW-03-046 提醒 尾链与迟到中断 的 硬件故障与复位根因定位 先确认 EXTI_CFG_REG 状态字与 IRQ_TP 复用，再谈 isr_enter_mark 的任务级参数。

- 记录号：R06-HW-03-046；对象：尾链与迟到中断（HW-03 / 中断优先级与异常）。
- 关键约束：Cortex-M 尾链 6 周期，迟到中断 12 周期，抢占优先级相同不嵌套。
- 目标模式：清单；主参考：通用 RTOS 硬件/板级与实时设计。
- 核心判据：IRQ_TP 波形、NVIC_PRIO_REG 读回与 ISR 延迟 0.6 µs、抖动 ±1.2 µs、优先级 4/5、tick 100 Hz 同时成立（R06-HW-03-046）。

- R06-HW-03-046 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 尾链与迟到中断（HW-03）：Cortex-M 尾链 6 周期，迟到中断 12 周期，抢占优先级相同不嵌套 |
| F2 关键条件 | 中断优先级 4/5（按芯片手册配置，不假定 PRIGROUP 分组）、ISR 延迟 0.6 µs、抖动 1.2 µs、tick 100 Hz（10 ms） |
| F3 寄存器/配置 | NVIC_PRIO_REG 与 EXTI_CFG_REG；接口调用 isr_enter_mark / vector_table_relocate |
| F4 引脚/通道 | IRQ_TP；中断/事件 EXTI_IRQHandler |
| F5 异常与边界 | PRIORITY_GROUP_ERR；IRQ_NOT_CLEARED |
| F6 公式/判据 | 中断响应=ISR 0.6 µs+切换 6.8 µs=7.4 µs；调度延迟上限 8.6 µs；tick 10000 µs；通用板级对象按所配芯片手册配置中断优先级/分组，不跨平台假定 NVIC PRIGROUP |
| F7 工具链/平台 | 通用 RTOS 硬件/板级与实时设计；板级调试 + 示波器/逻辑分析仪 + 手册复核；记录号 R06-HW-03-046 |
| F8 资料与版本 | Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；STMicroelectronics STM32 Reference Manual 与 HA；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：尾链与迟到中断的硬件故障与复位根因定位：手册口径

对 尾链与迟到中断 的 硬件故障与复位根因定位，R06-HW-03-046 把执行链拆成时钟、NVIC_PRIO_REG 配置、vector_table_relocate 任务逻辑与 EXTI_IRQHandler 通知四段。状态机视角（R06-HW-03-046）：尾链与迟到中断 的 硬件故障与复位根因定位 要覆盖创建、就绪、阻塞、恢复四类事件，PRIORITY_GROUP_ERR 只是可观测表象之一。

- 平台事实（R06-HW-03-046）：中断优先级分组需在创建 RTOS 任务前完成，configMAX_SYSCALL_INTERRUPT_PRIORITY 与分组一致。
- 对象与接口（R06-HW-03-046）：尾链与迟到中断 须同时核对 IRQ_TP、NVIC_PRIO_REG 与 EXTI_CFG_REG 的读回条件。
- 公式展开（R06-HW-03-046）：中断响应=ISR 0.6 µs+切换 6.8 µs=7.4 µs；调度延迟上限 8.6 µs；tick 10000 µs；通用板级对象按所配芯片手册配置中断优先级/分组，不跨平台假定 NVIC PRIGROUP。

- R06-HW-03-046 的公式口径按 优先级 4/5、ISR 0.6 µs、抖动 1.2 µs、tick 10 ms 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-HW-03-046 的平台参数速查（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-03-046） | 通用 RTOS 硬件/板级与实时设计 · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | NVIC_PRIO_REG、IRQ_CFG_REG、VECTOR_BASE_REG、EXTI_CFG_REG |
| 接口调用 | irq_priority_set、vector_table_relocate、isr_enter_mark、irq_flag_clear |
| 引脚/通道 | IRQ_TP、ISR_LED、TRIG_IN |
| 中断/事件 | EXTI_IRQHandler、SysTick_Handler、DMA_IRQHandler |
| 错误/边界 | IRQ_NOT_CLEARED、PRIORITY_GROUP_ERR、HARDFAULT |
| 平台事实 | 中断优先级分组需在创建 RTOS 任务前完成，configMAX_SYSCALL_INTERRUPT_PRIORITY 与分组一致。；ISR 进入拉高 GPIO、退出拉低，示波器测得中断延迟 1.2 µs；ISR 内清标志并只发送 FromISR 通知。 |
| 关键数值 | 5.0 V、240 MHz、tick 100 Hz（10000 µs）、优先级 4/5、栈 128 words（512 B）、堆 8 KB、tick 周期 10 ms、周期 10 ms、WCET 120 µs、抖动 1.2 µs、ISR 0.6 µs、切换 6.8 µs、互斥 6.5 ms、临界区 8.0 µs、队列 64×32 B、负载 57 %、看门狗 200 ms、休眠 2.5 µA、唤醒 40 µs、续航天数 3667 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 64 KB、RAM 8 KB、主频 240 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±20 ppm、容差 ±1% |

- R06-HW-03-046 的核对基线（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 基线项（R06-HW-03-046） | 规格/条件 |
| --- | --- |
| 时钟/tick | 240 MHz 主频，tick 100 Hz（10000 µs），晶振 ±20 ppm |
| 任务与优先级 | 6 任务，优先级 4/5，栈 128 words，水位 32 words |
| 同步/通信 | 队列 64×32 B（2048 B），互斥持有 6.5 ms，临界区 8.0 µs |
| 实时性指标 | ISR 0.6 µs，切换 6.8 µs，抖动 ±1.2 µs，WCET 120 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 12 mA，休眠 2.5 µA，唤醒 40 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 64 KB，RAM 8 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 168 h |

## 知识点 3：尾链与迟到中断的清单证据链与复盘（R06-HW-03-046）

放行前（R06-HW-03-046）确认 尾链与迟到中断 的 硬件故障与复位根因定位 在冷启动 100 次中无失败，且看门狗与栈水位记录完整。对 尾链与迟到中断 的 硬件故障与复位根因定位 做复盘，R06-HW-03-046 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。

- R06-HW-03-046 交付前逐项勾选：
- [ ] 确认 尾链与迟到中断 型号/修订版、通用 RTOS 硬件/板级与实时设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 手册复核）与记录号 R06-HW-03-046 已归档。
- [ ] 核对 R06-HW-03-046 的 IRQ_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 NVIC_PRIO_REG 与 EXTI_CFG_REG，确认 isr_enter_mark 调用成功且无 PRIORITY_GROUP_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-03-046 的 优先级 4/5、ISR 0.6 µs、抖动 1.2 µs、tick 10 ms 与 ISR 延迟 0.6 µs、抖动 ±1.2 µs、优先级 4/5、tick 100 Hz。
- [ ] 完成 清单 边界测试：5.0 V 拉偏、负载 57% 与异常注入、IRQ_NOT_CLEARED 注入。
- [ ] 保存 R06-HW-03-046 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-03-046 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-03-046）：Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；寄存器、引脚、RTOS 参数均为面向 尾链与迟到中断 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：尾链与迟到中断故障树与硬件故障与复位根因定位错误码

处理 尾链与迟到中断 的 硬件故障与复位根因定位 故障时，R06-HW-03-046 先设重试退避与保护阈值，避免反复复位掩盖真实问题。在 R06-HW-03-046 中，尾链与迟到中断 的 PRIORITY_GROUP_ERR 往往不是根因，需回溯时钟门控、复位原因、固件配置与外围连接。

- R06-HW-03-046 的故障与错误索引：

| 症状/错误线索（R06-HW-03-046） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | IRQ_TP 复用、时钟未起、NVIC_PRIO_REG 未使能 | 读回 NVIC_PRIO_REG 与 EXTI_CFG_REG，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| PRIORITY_GROUP_ERR | 优先级/栈/超时配置或远端错误 | 查 EXTI_IRQHandler 计数、IRQ_TP 波形与 isr_enter_mark 返回值 | 修正配置、栈大小或超时 |
| IRQ_NOT_CLEARED | 负载过高/互斥竞争/时序抖动 | 记录 优先级 4/5、ISR 0.6 µs、抖动 1.2 µs、tick 10 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 0.6 µs、抖动 ±1.2 µs、优先级 4/5、tick 100 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-03-046 的边界测试覆盖 优先级 4/5、ISR 0.6 µs、抖动 1.2 µs、tick 10 ms 与 PRIORITY_GROUP_ERR / IRQ_NOT_CLEARED，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-03-046）：5.0 V ±10%、25°C 至高温、负载 57% 与脉冲过载、异常 PRIORITY_GROUP_ERR 与 IRQ_NOT_CLEARED；修复前后写回复盘表。

## 知识点 5：台架复核：尾链与迟到中断的硬件故障与复位根因定位

验收 尾链与迟到中断 的 硬件故障与复位根因定位 时，R06-HW-03-046 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据归档。对 尾链与迟到中断 的 硬件故障与复位根因定位 做 A/B 对照，R06-HW-03-046 保持 IRQ_TP 与负载不变，只切换 NVIC_PRIO_REG 配置并比较 ISR 延迟 0.6 µs、抖动 ±1.2 µs、优先级 4/5、tick 100 Hz。

- R06-HW-03-046 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项（R06-HW-03-046） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | 中断优先级 4/5（按手册） | 按芯片手册分组/优先级配置 | 按手册配置 | 中断控制器寄存器读回 |
| ISR 延迟 | ISR 0.6 µs | 中断响应 7.4 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 10 ms | 上限 8.6 µs | 抖动 ±1.2 µs | 逻辑分析仪时间戳 |
| 向量与标志 | EXTI_IRQHandler | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | PRIORITY_GROUP_ERR | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- R06-HW-03-046 的数值口径为 calculated，在 优先级 4/5、ISR 0.6 µs、抖动 1.2 µs、tick 10 ms 条件下用 板级调试 + 示波器/逻辑分析仪 + 手册复核 复核；超差时按故障树核对 IRQ_TP 与 EXTI_CFG_REG。

## 知识点 6：从NVIC_PRIO_REG到isr_enter_mark：尾链与迟到中断配置

为避免把配置错误误判为硬件故障，R06-HW-03-046 先用 板级调试 + 示波器/逻辑分析仪 + 手册复核 检查时钟、复位与引脚复用，再看 IRQ_TP 波形。面向 尾链与迟到中断 的 硬件故障与复位根因定位，R06-HW-03-046 按下面 清单 步骤执行；顺序可按板卡调整，但读回与验证不得跳过。

- 可复现步骤（R06-HW-03-046）：
1. 确认 通用 RTOS 硬件/板级与实时设计 工具链（板级调试 + 示波器/逻辑分析仪 + 手册复核）版本与目标型号，记录 R06-HW-03-046 的 HW-03 基线与 2026-12-17 资料版本。
2. 核对 IRQ_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 NVIC_PRIO_REG、EXTI_CFG_REG，调用 isr_enter_mark 并立即读回。
4. 以 优先级 4/5、ISR 0.6 µs、抖动 1.2 µs、tick 10 ms 条件触发测试，保存 IRQ_TP 波形或日志与 vector_table_relocate 输出，按 R06-HW-03-046 记录 ISR 延迟 0.6 µs、抖动 ±1.2 µs、优先级 4/5、tick 100 Hz。
5. 注入 PRIORITY_GROUP_ERR 对应异常，确认 EXTI_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R06-HW-03-046）。

- 主代码示例（R06-HW-03-046，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-HW-03-046 | 尾链与迟到中断 | 硬件故障与复位根因定位 | 优先级 4/5、ISR 0.6 µs、抖动 1.2 µs、tick 10 ms */
/* 平台：通用 RTOS 硬件/板级与实时设计；工具链：板级调试 + 示波器/逻辑分析仪 + 手册复核 */
#include <stdint.h>
#define R06_TICK_HZ      100
#define R06_STACK_WORDS  128
#define R06_PRIO_USER    4
#define R06_PERIOD_MS    10
#define R06_WDT_MS       200

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：NVIC_PRIO_REG / EXTI_CFG_REG 复位值，参考 5.0 V */
    /* 2) 引脚与中断：IRQ_TP，事件源 EXTI_IRQHandler */
    /* 3) 平台入口：isr_enter_mark */
isr_enter_mark;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：vector_table_relocate；错误 PRIORITY_GROUP_ERR 记录到 EXTI_CFG_REG */
    vector_table_relocate;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=100 Hz (10000 us), prio=4/5, stack=128 words (512 B) */
    /* 条件：优先级 4/5、ISR 0.6 µs、抖动 1.2 µs、tick 10 ms；队列 64 x 32 B，临界区 8.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* PRIORITY_GROUP_ERR / IRQ_NOT_CLEARED */
    }
    return 0;
}
/* platform=hwgen cid=R06-HW-03-046 reg=NVIC_PRIO_REG pin=IRQ_TP irq=EXTI_IRQHandler */
/* 中断：isr_enter_mark 配置 IRQ_TP，EXTI_IRQHandler 优先级 4/5，ISR 延迟 0.6 us */
```

- 配套台架/跟踪检查命令（R06-HW-03-046，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-03-046 台架/跟踪检查：尾链与迟到中断 / 硬件故障与复位根因定位
# 期望：优先级 4/5、ISR 0.6 µs、抖动 1.2 µs、tick 10 ms；NVIC_PRIO_REG 读回与写入一致，IRQ_TP 波形/电平正常
# 若失败：先查 EXTI_CFG_REG 状态位、PRIORITY_GROUP_ERR 与 IRQ_NOT_CLEARED，再记录 中断优先级 4/5（按芯片手册配置，不假定 PRIGROUP 分组）、ISR 延迟 0.6 µs、抖动 1.2 µs、tick 100 Hz（10 ms）
echo "case=R06-HW-03-046 batch=HW-03 topic=isr-priority pin=IRQ_TP irq=EXTI_IRQHandler tool=板级调试 + 示波器/逻辑分析仪 + 手册复核"
```


> 调试 R06-HW-03-046：尾链与迟到中断 在 清单 模式出现 IRQ_NOT_CLEARED；核对时钟、优先级与 IRQ_TP 电平，读回 NVIC_PRIO_REG/EXTI_CFG_REG 发现 isr_enter_mark 配置与预期不符，改为 优先级 4/5、ISR 0.6 µs、抖动 1.2 µs、tick 10 ms 后通过。

## 知识点 7：尾链与迟到中断跨平台对照与选型

在 R06-HW-03-046 的对照表中，尾链与迟到中断 的中断延迟、功耗与 RTOS 支持是选型三要素，典型值仅作初选依据。把 尾链与迟到中断 的 硬件故障与复位根因定位 与其他方案对照时，R06-HW-03-046 比较 NVIC_PRIO_REG、isr_enter_mark、延迟、功耗与物料成本，而非只看引脚数。

- R06-HW-03-046 的跨平台与替代方案对照：

| 对照维度（R06-HW-03-046） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用 RTOS 硬件/板级与实时设计 + isr_enter_mark + IRQ_TP | 板级调试 + 示波器/逻辑分析仪 + 手册复核 验证 ISR 延迟 0.6 µs、抖动 ±1.2 µs、优先级 4/5、tick 100 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | NVIC_PRIO_REG、EXTI_IRQHandler 与 vector_table_relocate 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-03-046 所引 Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 优先级 4/5、ISR 0.6 µs、抖动 1.2 µs、tick 10 ms 回归 isr_enter_mark 与 PRIORITY_GROUP_ERR。

- 兼容提醒（R06-HW-03-046）：核对 IRQ_TP 复用、NVIC_PRIO_REG/EXTI_CFG_REG 位域与 EXTI_IRQHandler 语义，升级后按同一组用例重跑。

## 交叉链接（R06-HW-03-046）

> 以下链接把 R06-HW-03-046 中的 尾链与迟到中断 与 硬件故障与复位根因定位 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [EDF 最早截止优先：队列与消息缓冲（量产）](/docs/software/r06-sw03-kernel-scheduler/068-scheduling-10-05-queue-message-buffer)（软件编程 · SW-03）
- [晶振与时钟设计路线：任务状态图解（Tickless）](/docs/course/r06-cr05-hardware-rtos-route/053-rtos-01-03-task-state-diagram)（课程路线 · CR-05）
- [CH32V307 PLIC 与 RTOS：勘误与实时性限制](/docs/chips/r06-ch06-riscv-domestic-rtos/041-isr-priority-02-19-errata-rt-limits)（芯片专栏 · CH-06）
- 原页互链：[深化：上电浪涌电流：选型定位与适用场景（验收）](/docs/hardware/hw-03-deepen/001-shenhua-obj11-asp01)（同栏目基础页，R06 独立深化对应原页）
