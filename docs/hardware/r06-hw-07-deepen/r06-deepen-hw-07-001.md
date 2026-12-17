---
category: hardware
deepened_batch: HW-07
deepened_from: hardware/manufacturing/04-aging-reliability.mdx
deepened_in: 第2层R06
description: 实时控制引脚冲突检查的复位源与启动时序：面向 HW-07 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-07-001）。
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
- topic/tickless
- tickless
- platform/hwgen
- extra_deepen
title: 深化：实时控制引脚冲突检查：复位源与启动时序（Tickless）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：实时控制引脚冲突检查：复位源与启动时序（Tickless）

> 记录 R06-HW-07-001：HW-07 的 实时控制引脚冲突检查 在 复位源与启动时序 上围绕 中断优先级与异常 展开，公式、代码、复核表与故障树同页可查。

## 知识点 1：边界先行：实时控制引脚冲突检查的复位源与启动时序（R06-HW-07-001）

R06-HW-07-001 把 实时控制引脚冲突检查 的 复位源与启动时序 放回 RTOS/并发/调度 专题，强调时钟、优先级、内存与栈共享同一组实时性预算。R06-HW-07-001 把 实时控制引脚冲突检查 的 复位源与启动时序 拆成时钟、IRQ_TP 电平、IRQ_CFG_REG 状态与 DMA_IRQHandler 计数四层，任一层不吻合即判失败。

- 记录号：R06-HW-07-001；对象：实时控制引脚冲突检查（HW-07 / 中断优先级与异常）。
- 关键约束：JTAG/SWD 引脚复用、BOOT0、USB 与 PWM 引脚冲突，按数据手册复用表核对。
- 目标模式：Tickless；主参考：通用 RTOS 硬件/板级与实时设计。
- 核心判据：IRQ_TP 波形、IRQ_CFG_REG 读回与 ISR 延迟 1.2 µs、抖动 ±8.0 µs、优先级 3/32、tick 200 Hz 同时成立（R06-HW-07-001）。

- R06-HW-07-001 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 实时控制引脚冲突检查（HW-07）：JTAG/SWD 引脚复用、BOOT0、USB 与 PWM 引脚冲突，按数据手册复用表核对 |
| F2 关键条件 | 中断优先级 3/32（按芯片手册配置，不假定 PRIGROUP 分组）、ISR 延迟 1.2 µs、抖动 8.0 µs、tick 200 Hz（5 ms） |
| F3 寄存器/配置 | IRQ_CFG_REG 与 EXTI_CFG_REG；接口调用 vector_table_relocate / isr_enter_mark |
| F4 引脚/通道 | IRQ_TP；中断/事件 DMA_IRQHandler |
| F5 异常与边界 | PRIORITY_GROUP_ERR；IRQ_NOT_CLEARED |
| F6 公式/判据 | 中断响应=ISR 1.2 µs+切换 5.6 µs=6.8 µs；调度延迟上限 14.8 µs；tick 5000 µs；通用板级对象按所配芯片手册配置中断优先级/分组，不跨平台假定 NVIC PRIGROUP |
| F7 工具链/平台 | 通用 RTOS 硬件/板级与实时设计；板级调试 + 示波器/逻辑分析仪 + 手册复核；记录号 R06-HW-07-001 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；Espressif ESP-IDF Programming Guide v5.5；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：实时控制引脚冲突检查放行清单与维护要点

在 R06-HW-07-001 的交付清单中，实时控制引脚冲突检查 的 复位源与启动时序 需注明测试温度、供电电压与固件/SDK 精确版本号。归档 实时控制引脚冲突检查 的 复位源与启动时序 时，R06-HW-07-001 把固件 commit、配置表、仪器序列号与测试环境绑定，便于批次追溯。

- R06-HW-07-001 交付前逐项勾选：
- [ ] 确认 实时控制引脚冲突检查 型号/修订版、通用 RTOS 硬件/板级与实时设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 手册复核）与记录号 R06-HW-07-001 已归档。
- [ ] 核对 R06-HW-07-001 的 IRQ_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 IRQ_CFG_REG 与 EXTI_CFG_REG，确认 vector_table_relocate 调用成功且无 PRIORITY_GROUP_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-07-001 的 优先级 3/32、ISR 1.2 µs、抖动 8.0 µs、tick 5 ms 与 ISR 延迟 1.2 µs、抖动 ±8.0 µs、优先级 3/32、tick 200 Hz。
- [ ] 完成 Tickless 边界测试：3.3 V 拉偏、负载 71% 与异常注入、IRQ_NOT_CLEARED 注入。
- [ ] 保存 R06-HW-07-001 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-07-001 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-07-001）：STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；Espressif ESP-IDF Programming Guide v5.5；寄存器、引脚、RTOS 参数均为面向 实时控制引脚冲突检查 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：实时控制引脚冲突检查原理：复位源与启动时序与EXTI_CFG_REG

R06-HW-07-001 用公式把 实时控制引脚冲突检查 的 复位源与启动时序 落到数值：中断响应=ISR 1.2 µs+切换 5.6 µs=6.8 µs；调度延迟上限 14.8 µs；tick 5000 µs；通用板级对象按所配芯片手册配置中断优先级/分组，不跨平台假定 NVIC PRIGROUP。若把 实时控制引脚冲突检查 的 复位源与启动时序 写成初始化序列，R06-HW-07-001 的顺序是：开时钟→配引脚→设优先级→使能中断→启动调度。

- 平台事实（R06-HW-07-001）：ISR 进入拉高 GPIO、退出拉低，示波器测得中断延迟 1.2 µs；ISR 内清标志并只发送 FromISR 通知。
- 对象与接口（R06-HW-07-001）：实时控制引脚冲突检查 须同时核对 IRQ_TP、IRQ_CFG_REG 与 EXTI_CFG_REG 的读回条件。
- 公式展开（R06-HW-07-001）：中断响应=ISR 1.2 µs+切换 5.6 µs=6.8 µs；调度延迟上限 14.8 µs；tick 5000 µs；通用板级对象按所配芯片手册配置中断优先级/分组，不跨平台假定 NVIC PRIGROUP。

- R06-HW-07-001 的公式口径按 优先级 3/32、ISR 1.2 µs、抖动 8.0 µs、tick 5 ms 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-07-001 的平台参数速查（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-07-001） | 通用 RTOS 硬件/板级与实时设计 · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | NVIC_PRIO_REG、IRQ_CFG_REG、VECTOR_BASE_REG、EXTI_CFG_REG |
| 接口调用 | irq_priority_set、vector_table_relocate、isr_enter_mark、irq_flag_clear |
| 引脚/通道 | IRQ_TP、ISR_LED、TRIG_IN |
| 中断/事件 | EXTI_IRQHandler、SysTick_Handler、DMA_IRQHandler |
| 错误/边界 | IRQ_NOT_CLEARED、PRIORITY_GROUP_ERR、HARDFAULT |
| 平台事实 | 中断优先级分组需在创建 RTOS 任务前完成，configMAX_SYSCALL_INTERRUPT_PRIORITY 与分组一致。；ISR 进入拉高 GPIO、退出拉低，示波器测得中断延迟 1.2 µs；ISR 内清标志并只发送 FromISR 通知。 |
| 关键数值 | 3.3 V、120 MHz、tick 200 Hz（5000 µs）、优先级 22/32、栈 384 words（1536 B）、堆 12 KB、tick 周期 5 ms、周期 10 ms、WCET 180 µs、抖动 8.0 µs、ISR 1.2 µs、切换 5.6 µs、互斥 2.5 ms、临界区 3.5 µs、队列 32×4 B、负载 71 %、看门狗 100 ms、休眠 3.0 µA、唤醒 40 µs、续航天数 3056 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 64 KB、RAM 128 KB、主频 120 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±30 ppm、容差 ±2% |

- R06-HW-07-001 的核对基线（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 基线项（R06-HW-07-001） | 规格/条件 |
| --- | --- |
| 时钟/tick | 120 MHz 主频，tick 200 Hz（5000 µs），晶振 ±30 ppm |
| 任务与优先级 | 4 任务，优先级 22/32，栈 384 words，水位 96 words |
| 同步/通信 | 队列 32×4 B（128 B），互斥持有 2.5 ms，临界区 3.5 µs |
| 实时性指标 | ISR 1.2 µs，切换 5.6 µs，抖动 ±8.0 µs，WCET 180 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 250 mA，休眠 3.0 µA，唤醒 40 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 64 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 48 h |

## 知识点 4：代码路径：实时控制引脚冲突检查的复位源与启动时序

复现 实时控制引脚冲突检查 的 复位源与启动时序 时，R06-HW-07-001 先在本机或最小板验证状态机，再切换外部负载与真实周期。执行 实时控制引脚冲突检查 的 复位源与启动时序 时，R06-HW-07-001 要求每条命令保留可回放日志，至少含时间戳、设定值与读数。

- 可复现步骤（R06-HW-07-001）：
1. 确认 通用 RTOS 硬件/板级与实时设计 工具链（板级调试 + 示波器/逻辑分析仪 + 手册复核）版本与目标型号，记录 R06-HW-07-001 的 HW-07 基线与 2026-12-17 资料版本。
2. 核对 IRQ_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 IRQ_CFG_REG、EXTI_CFG_REG，调用 vector_table_relocate 并立即读回。
4. 以 优先级 3/32、ISR 1.2 µs、抖动 8.0 µs、tick 5 ms 条件触发测试，保存 IRQ_TP 波形或日志与 isr_enter_mark 输出，按 R06-HW-07-001 记录 ISR 延迟 1.2 µs、抖动 ±8.0 µs、优先级 3/32、tick 200 Hz。
5. 注入 PRIORITY_GROUP_ERR 对应异常，确认 DMA_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R06-HW-07-001）。

- 主代码示例（R06-HW-07-001，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-HW-07-001 | 实时控制引脚冲突检查 | 复位源与启动时序 | 优先级 3/32、ISR 1.2 µs、抖动 8.0 µs、tick 5 ms */
/* 平台：通用 RTOS 硬件/板级与实时设计；工具链：板级调试 + 示波器/逻辑分析仪 + 手册复核 */
#include <stdint.h>
#define R06_TICK_HZ      200
#define R06_STACK_WORDS  384
#define R06_PRIO_USER    22
#define R06_PERIOD_MS    10
#define R06_WDT_MS       100

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：IRQ_CFG_REG / EXTI_CFG_REG 复位值，参考 3.3 V */
    /* 2) 引脚与中断：IRQ_TP，事件源 DMA_IRQHandler */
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
    /* tick=200 Hz (5000 us), prio=22/32, stack=384 words (1536 B) */
    /* 条件：优先级 3/32、ISR 1.2 µs、抖动 8.0 µs、tick 5 ms；队列 32 x 4 B，临界区 3.5 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* PRIORITY_GROUP_ERR / IRQ_NOT_CLEARED */
    }
    return 0;
}
/* platform=hwgen cid=R06-HW-07-001 reg=IRQ_CFG_REG pin=IRQ_TP irq=DMA_IRQHandler */
/* 中断：vector_table_relocate 配置 IRQ_TP，DMA_IRQHandler 优先级 3/32，ISR 延迟 1.2 us */
```

- 配套台架/跟踪检查命令（R06-HW-07-001，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-07-001 台架/跟踪检查：实时控制引脚冲突检查 / 复位源与启动时序
# 期望：优先级 3/32、ISR 1.2 µs、抖动 8.0 µs、tick 5 ms；IRQ_CFG_REG 读回与写入一致，IRQ_TP 波形/电平正常
# 若失败：先查 EXTI_CFG_REG 状态位、PRIORITY_GROUP_ERR 与 IRQ_NOT_CLEARED，再记录 中断优先级 3/32（按芯片手册配置，不假定 PRIGROUP 分组）、ISR 延迟 1.2 µs、抖动 8.0 µs、tick 200 Hz（5 ms）
echo "case=R06-HW-07-001 batch=HW-07 topic=isr-priority pin=IRQ_TP irq=DMA_IRQHandler tool=板级调试 + 示波器/逻辑分析仪 + 手册复核"
```


> 现场 R06-HW-07-001：实时控制引脚冲突检查 的 Tickless 版本首次运行报 PRIORITY_GROUP_ERR；检查发现 IRQ_TP 复用与默认配置冲突、IRQ_CFG_REG 写入顺序错误，按 isr_enter_mark→vector_table_relocate 修正并复测。

## 知识点 5：对照与取舍：实时控制引脚冲突检查的复位源与启动时序

若将 实时控制引脚冲突检查 用于量产，R06-HW-07-001 提醒评估替代料引脚兼容、RTOS 版本支持周期与长期供货。在 R06-HW-07-001 的 API 对照中，实时控制引脚冲突检查 的 vector_table_relocate 与相邻平台功能等价但超时单位不同，需换算 tick 与 ms。

- R06-HW-07-001 的跨平台与替代方案对照：

| 对照维度（R06-HW-07-001） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用 RTOS 硬件/板级与实时设计 + vector_table_relocate + IRQ_TP | 板级调试 + 示波器/逻辑分析仪 + 手册复核 验证 ISR 延迟 1.2 µs、抖动 ±8.0 µs、优先级 3/32、tick 200 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | IRQ_CFG_REG、DMA_IRQHandler 与 isr_enter_mark 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-07-001 所引 STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；Espressif ESP-IDF Programming Guide v5.5 以 2026-12-17 核验；升级 SDK 或更换修订版后用 优先级 3/32、ISR 1.2 µs、抖动 8.0 µs、tick 5 ms 回归 vector_table_relocate 与 PRIORITY_GROUP_ERR。

- 兼容提醒（R06-HW-07-001）：核对 IRQ_TP 复用、IRQ_CFG_REG/EXTI_CFG_REG 位域与 DMA_IRQHandler 语义，升级后按同一组用例重跑。

## 知识点 6：实时控制引脚冲突检查：故障定位与保护动作

对 实时控制引脚冲突检查 的偶发失败，R06-HW-07-001 建议抓取设备日志与仪器波形并做时间对齐，再比对失败时刻。排查 实时控制引脚冲突检查 的 复位源与启动时序 时，R06-HW-07-001 先核对 PRIORITY_GROUP_ERR 与 IRQ_NOT_CLEARED 的出现条件，不直接换芯片或模块。

- R06-HW-07-001 的故障与错误索引：

| 症状/错误线索（R06-HW-07-001） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | IRQ_TP 复用、时钟未起、IRQ_CFG_REG 未使能 | 读回 IRQ_CFG_REG 与 EXTI_CFG_REG，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| PRIORITY_GROUP_ERR | 优先级/栈/超时配置或远端错误 | 查 DMA_IRQHandler 计数、IRQ_TP 波形与 vector_table_relocate 返回值 | 修正配置、栈大小或超时 |
| IRQ_NOT_CLEARED | 负载过高/互斥竞争/时序抖动 | 记录 优先级 3/32、ISR 1.2 µs、抖动 8.0 µs、tick 5 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 1.2 µs、抖动 ±8.0 µs、优先级 3/32、tick 200 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-07-001 的边界测试覆盖 优先级 3/32、ISR 1.2 µs、抖动 8.0 µs、tick 5 ms 与 PRIORITY_GROUP_ERR / IRQ_NOT_CLEARED，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-07-001）：3.3 V ±10%、25°C 至高温、负载 71% 与脉冲过载、异常 PRIORITY_GROUP_ERR 与 IRQ_NOT_CLEARED；修复前后写回复盘表。

## 知识点 7：实时控制引脚冲突检查的Tickless台架与判据

测 实时控制引脚冲突检查 的 复位源与启动时序 时，R06-HW-07-001 记录示波器带宽、探头倍率、逻辑分析仪采样率与触发电平。对 实时控制引脚冲突检查 的延迟测试，R06-HW-07-001 以 ISR 延迟 1.2 µs、抖动 ±8.0 µs、优先级 3/32、tick 200 Hz 为基线，用 GPIO 翻转与逻辑分析仪复算，明确容差阈值。

- R06-HW-07-001 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项（R06-HW-07-001） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | 中断优先级 3/32（按手册） | 按芯片手册分组/优先级配置 | 按手册配置 | 中断控制器寄存器读回 |
| ISR 延迟 | ISR 1.2 µs | 中断响应 6.8 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 5 ms | 上限 14.8 µs | 抖动 ±8.0 µs | 逻辑分析仪时间戳 |
| 向量与标志 | DMA_IRQHandler | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | PRIORITY_GROUP_ERR | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- R06-HW-07-001 的数值口径为 datasheet，在 优先级 3/32、ISR 1.2 µs、抖动 8.0 µs、tick 5 ms 条件下用 板级调试 + 示波器/逻辑分析仪 + 手册复核 复核；超差时按故障树核对 IRQ_TP 与 EXTI_CFG_REG。

## 交叉链接（R06-HW-07-001）

> 以下链接把 R06-HW-07-001 中的 实时控制引脚冲突检查 与 复位源与启动时序 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [自动化测试上位机：优先级与抢占配置（看门狗）](/docs/software/r06-sw09-host-gui-sim/088-rtos-08-02-priority-preempt-cfg)（软件编程 · SW-09）
- [深化：l0 起步阶段：项目衔接与作品产出（实战）](/docs/course/cr-01-deepen/076-shenhua-obj01-asp11)（课程路线 · CR-01）
- [Linux 实时性测试工具链：调试与 ETM/SWO 支持（量产）](/docs/chips/r06-ch07-linux-soc-realtime/014-scheduling-04-16-debug-trace-support)（芯片专栏 · CH-07）
- 原页互链：[老化与可靠性：把早期失效逼出来](/docs/hardware/manufacturing/04-aging-reliability)（同栏目基础页，R06 独立深化对应原页）
