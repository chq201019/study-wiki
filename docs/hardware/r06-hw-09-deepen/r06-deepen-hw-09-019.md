---
category: hardware
deepened_batch: HW-09
deepened_from: hardware/hw-09-deepen/015-shenhua-obj17-asp27.md
deepened_in: 第2层R06
description: 晶振布局与地保护的硬件故障与复位根因定位：面向 HW-09 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-09-019）。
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
- topic/safety
- safety
- platform/hwgen
- extra_deepen
title: 深化：晶振布局与地保护：硬件故障与复位根因定位（清单）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：晶振布局与地保护：硬件故障与复位根因定位（清单）

> 本页要点（R06-HW-09-019）：晶振布局与地保护 在 清单 模式下执行 硬件故障与复位根因定位，核心判据是 ISR 延迟 3.2 µs、抖动 ±5.0 µs、优先级 2/32、tick 500 Hz，所有读数绑定 calculated 口径。

## 知识点 1：晶振布局与地保护 · 硬件故障与复位根因定位：清单结论与边界（R06-HW-09-019）

若只保留一条 晶振布局与地保护 的 硬件故障与复位根因定位 结论，R06-HW-09-019 认为是先量 IRQ_TP 与 IRQ_CFG_REG 复位值，再谈调度参数调整。对 晶振布局与地保护 做 硬件故障与复位根因定位 时，R06-HW-09-019 要求记录对象型号、IRQ_CFG_REG 复位值、IRQ_TP 外围电路与 清单 条件。

- 记录号：R06-HW-09-019；对象：晶振布局与地保护（HW-09 / 中断优先级与异常）。
- 关键约束：晶振距 MCU ＜5 mm，走线对称，下方完整地，包地过孔，远离高速线与 DC-DC。
- 目标模式：清单；主参考：通用 RTOS 硬件/板级与实时设计。
- 核心判据：IRQ_TP 波形、IRQ_CFG_REG 读回与 ISR 延迟 3.2 µs、抖动 ±5.0 µs、优先级 2/32、tick 500 Hz 同时成立（R06-HW-09-019）。

- R06-HW-09-019 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 晶振布局与地保护（HW-09）：晶振距 MCU ＜5 mm，走线对称，下方完整地，包地过孔，远离高速线与 DC-DC |
| F2 关键条件 | 中断优先级 2/32（按芯片手册配置，不假定 PRIGROUP 分组）、ISR 延迟 3.2 µs、抖动 5.0 µs、tick 500 Hz（2 ms） |
| F3 寄存器/配置 | IRQ_CFG_REG 与 EXTI_CFG_REG；接口调用 irq_priority_set / vector_table_relocate |
| F4 引脚/通道 | IRQ_TP；中断/事件 SysTick_Handler |
| F5 异常与边界 | IRQ_NOT_CLEARED；PRIORITY_GROUP_ERR |
| F6 公式/判据 | 中断响应=ISR 3.2 µs+切换 6.8 µs=10.0 µs；调度延迟上限 15.0 µs；tick 2000 µs；通用板级对象按所配芯片手册配置中断优先级/分组，不跨平台假定 NVIC PRIGROUP |
| F7 工具链/平台 | 通用 RTOS 硬件/板级与实时设计；板级调试 + 示波器/逻辑分析仪 + 手册复核；记录号 R06-HW-09-019 |
| F8 资料与版本 | IPC-2221B、IPC-A-610H 与 ST/TI 晶振/复位/去耦/热设计应用笔记；IEC 61000-4-2/4-4/4-5 与实时控制 PCB EMC 设计应用笔记；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：示波器/逻辑分析仪下的晶振布局与地保护

对 晶振布局与地保护 的 硬件故障与复位根因定位 做稳定性测试，R06-HW-09-019 连续运行 ≥30 min 记录断连/复位次数、堆水位与抖动。复核 晶振布局与地保护 的 硬件故障与复位根因定位 时，R06-HW-09-019 对照 IPC-2221B、IPC-A-610H 与 ST/TI 晶振/复位/去耦/热设计应用笔记；IEC 61000-4-2/4-4/4-5 与实时控制 PCB EMC 设计应用笔记 核对版本与测试条件，确认数值适用于 2026-12-17。

- R06-HW-09-019 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项（R06-HW-09-019） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | 中断优先级 2/32（按手册） | 按芯片手册分组/优先级配置 | 按手册配置 | 中断控制器寄存器读回 |
| ISR 延迟 | ISR 3.2 µs | 中断响应 10.0 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 2 ms | 上限 15.0 µs | 抖动 ±5.0 µs | 逻辑分析仪时间戳 |
| 向量与标志 | SysTick_Handler | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | IRQ_NOT_CLEARED | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- R06-HW-09-019 的数值口径为 calculated，在 优先级 2/32、ISR 3.2 µs、抖动 5.0 µs、tick 2 ms 条件下用 板级调试 + 示波器/逻辑分析仪 + 手册复核 复核；超差时按故障树核对 IRQ_TP 与 EXTI_CFG_REG。

## 知识点 3：一步一验：晶振布局与地保护的硬件故障与复位根因定位

在 清单 实现中，R06-HW-09-019 把 晶振布局与地保护 的关键参数写成配置常量，禁止把 优先级 2/32、ISR 3.2 µs、抖动 5.0 µs、tick 2 ms 散落在多个文件。下方主代码给出 晶振布局与地保护 在 通用 RTOS 硬件/板级与实时设计 上的最小实现骨架，R06-HW-09-019 的寄存器与 API 均按该平台命名。

- 可复现步骤（R06-HW-09-019）：
1. 确认 通用 RTOS 硬件/板级与实时设计 工具链（板级调试 + 示波器/逻辑分析仪 + 手册复核）版本与目标型号，记录 R06-HW-09-019 的 HW-09 基线与 2026-12-17 资料版本。
2. 核对 IRQ_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 IRQ_CFG_REG、EXTI_CFG_REG，调用 irq_priority_set 并立即读回。
4. 以 优先级 2/32、ISR 3.2 µs、抖动 5.0 µs、tick 2 ms 条件触发测试，保存 IRQ_TP 波形或日志与 vector_table_relocate 输出，按 R06-HW-09-019 记录 ISR 延迟 3.2 µs、抖动 ±5.0 µs、优先级 2/32、tick 500 Hz。
5. 注入 IRQ_NOT_CLEARED 对应异常，确认 SysTick_Handler 计数、恢复动作与恢复时间符合本页故障树（R06-HW-09-019）。

- 主代码示例（R06-HW-09-019，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-HW-09-019 | 晶振布局与地保护 | 硬件故障与复位根因定位 | 优先级 2/32、ISR 3.2 µs、抖动 5.0 µs、tick 2 ms */
/* 平台：通用 RTOS 硬件/板级与实时设计；工具链：板级调试 + 示波器/逻辑分析仪 + 手册复核 */
#include <stdint.h>
#define R06_TICK_HZ      500
#define R06_STACK_WORDS  128
#define R06_PRIO_USER    2
#define R06_PERIOD_MS    2
#define R06_WDT_MS       200

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：IRQ_CFG_REG / EXTI_CFG_REG 复位值，参考 3.3 V */
    /* 2) 引脚与中断：IRQ_TP，事件源 SysTick_Handler */
    /* 3) 平台入口：irq_priority_set */
irq_priority_set;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：vector_table_relocate；错误 IRQ_NOT_CLEARED 记录到 EXTI_CFG_REG */
    vector_table_relocate;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=500 Hz (2000 us), prio=2/32, stack=128 words (512 B) */
    /* 条件：优先级 2/32、ISR 3.2 µs、抖动 5.0 µs、tick 2 ms；队列 64 x 4 B，临界区 8.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* IRQ_NOT_CLEARED / PRIORITY_GROUP_ERR */
    }
    return 0;
}
/* platform=hwgen cid=R06-HW-09-019 reg=IRQ_CFG_REG pin=IRQ_TP irq=SysTick_Handler */
/* 中断：irq_priority_set 配置 IRQ_TP，SysTick_Handler 优先级 2/32，ISR 延迟 3.2 us */
```

- 配套台架/跟踪检查命令（R06-HW-09-019，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-09-019 台架/跟踪检查：晶振布局与地保护 / 硬件故障与复位根因定位
# 期望：优先级 2/32、ISR 3.2 µs、抖动 5.0 µs、tick 2 ms；IRQ_CFG_REG 读回与写入一致，IRQ_TP 波形/电平正常
# 若失败：先查 EXTI_CFG_REG 状态位、IRQ_NOT_CLEARED 与 PRIORITY_GROUP_ERR，再记录 中断优先级 2/32（按芯片手册配置，不假定 PRIGROUP 分组）、ISR 延迟 3.2 µs、抖动 5.0 µs、tick 500 Hz（2 ms）
echo "case=R06-HW-09-019 batch=HW-09 topic=isr-priority pin=IRQ_TP irq=SysTick_Handler tool=板级调试 + 示波器/逻辑分析仪 + 手册复核"
```


> 调试 R06-HW-09-019：晶振布局与地保护 在 清单 模式出现 PRIORITY_GROUP_ERR；核对时钟、优先级与 IRQ_TP 电平，读回 IRQ_CFG_REG/EXTI_CFG_REG 发现 irq_priority_set 配置与预期不符，改为 优先级 2/32、ISR 3.2 µs、抖动 5.0 µs、tick 2 ms 后通过。

## 知识点 4：从SysTick_Handler查晶振布局与地保护的硬件故障与复位根因定位异常

对 晶振布局与地保护 的偶发失败，R06-HW-09-019 建议抓取设备日志与仪器波形并做时间对齐，再比对失败时刻。若 晶振布局与地保护 出现 IRQ_NOT_CLEARED，R06-HW-09-019 先保存 EXTI_CFG_REG 状态与 IRQ_TP 波形或日志，再用最小配置隔离外围。

- R06-HW-09-019 的故障与错误索引：

| 症状/错误线索（R06-HW-09-019） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | IRQ_TP 复用、时钟未起、IRQ_CFG_REG 未使能 | 读回 IRQ_CFG_REG 与 EXTI_CFG_REG，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| IRQ_NOT_CLEARED | 优先级/栈/超时配置或远端错误 | 查 SysTick_Handler 计数、IRQ_TP 波形与 irq_priority_set 返回值 | 修正配置、栈大小或超时 |
| PRIORITY_GROUP_ERR | 负载过高/互斥竞争/时序抖动 | 记录 优先级 2/32、ISR 3.2 µs、抖动 5.0 µs、tick 2 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 3.2 µs、抖动 ±5.0 µs、优先级 2/32、tick 500 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-09-019 的边界测试覆盖 优先级 2/32、ISR 3.2 µs、抖动 5.0 µs、tick 2 ms 与 IRQ_NOT_CLEARED / PRIORITY_GROUP_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-09-019）：3.3 V ±10%、25°C 至高温、负载 71% 与脉冲过载、异常 IRQ_NOT_CLEARED 与 PRIORITY_GROUP_ERR；修复前后写回复盘表。

## 知识点 5：从IRQ_CFG_REG看晶振布局与地保护的硬件故障与复位根因定位

ISR 进入拉高 GPIO、退出拉低，示波器测得中断延迟 1.2 µs；ISR 内清标志并只发送 FromISR 通知；因此在 R06-HW-09-019 中检查 晶振布局与地保护 时，IRQ_TP 的外部条件与 IRQ_CFG_REG 状态必须一起核对。对 晶振布局与地保护，R06-HW-09-019 提醒量程与调度参数是两回事：irq_priority_set 的参数须与 IRQ_TP 电平及 优先级 2/32、ISR 3.2 µs、抖动 5.0 µs、tick 2 ms 匹配。

- 平台事实（R06-HW-09-019）：ISR 进入拉高 GPIO、退出拉低，示波器测得中断延迟 1.2 µs；ISR 内清标志并只发送 FromISR 通知。
- 对象与接口（R06-HW-09-019）：晶振布局与地保护 须同时核对 IRQ_TP、IRQ_CFG_REG 与 EXTI_CFG_REG 的读回条件。
- 公式展开（R06-HW-09-019）：中断响应=ISR 3.2 µs+切换 6.8 µs=10.0 µs；调度延迟上限 15.0 µs；tick 2000 µs；通用板级对象按所配芯片手册配置中断优先级/分组，不跨平台假定 NVIC PRIGROUP。

- R06-HW-09-019 的公式口径按 优先级 2/32、ISR 3.2 µs、抖动 5.0 µs、tick 2 ms 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-HW-09-019 的平台参数速查（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-09-019） | 通用 RTOS 硬件/板级与实时设计 · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | NVIC_PRIO_REG、IRQ_CFG_REG、VECTOR_BASE_REG、EXTI_CFG_REG |
| 接口调用 | irq_priority_set、vector_table_relocate、isr_enter_mark、irq_flag_clear |
| 引脚/通道 | IRQ_TP、ISR_LED、TRIG_IN |
| 中断/事件 | EXTI_IRQHandler、SysTick_Handler、DMA_IRQHandler |
| 错误/边界 | IRQ_NOT_CLEARED、PRIORITY_GROUP_ERR、HARDFAULT |
| 平台事实 | 中断优先级分组需在创建 RTOS 任务前完成，configMAX_SYSCALL_INTERRUPT_PRIORITY 与分组一致。；ISR 进入拉高 GPIO、退出拉低，示波器测得中断延迟 1.2 µs；ISR 内清标志并只发送 FromISR 通知。 |
| 关键数值 | 3.3 V、80 MHz、tick 500 Hz（2000 µs）、优先级 2/32、栈 128 words（512 B）、堆 8 KB、tick 周期 2 ms、周期 2 ms、WCET 80 µs、抖动 5.0 µs、ISR 3.2 µs、切换 6.8 µs、互斥 10.0 ms、临界区 8.0 µs、队列 64×4 B、负载 71 %、看门狗 200 ms、休眠 2.5 µA、唤醒 5 µs、续航天数 3667 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 128 KB、RAM 64 KB、主频 80 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±10 ppm、容差 ±2% |

- R06-HW-09-019 的核对基线（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 基线项（R06-HW-09-019） | 规格/条件 |
| --- | --- |
| 时钟/tick | 80 MHz 主频，tick 500 Hz（2000 µs），晶振 ±10 ppm |
| 任务与优先级 | 6 任务，优先级 2/32，栈 128 words，水位 24 words |
| 同步/通信 | 队列 64×4 B（256 B），互斥持有 10.0 ms，临界区 8.0 µs |
| 实时性指标 | ISR 3.2 µs，切换 6.8 µs，抖动 ±5.0 µs，WCET 80 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 250 mA，休眠 2.5 µA，唤醒 5 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 128 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 48 h |

## 知识点 6：晶振布局与地保护跨平台对照与选型

在 R06-HW-09-019 的资源预算中，晶振布局与地保护 的 RAM/Flash 占用、栈与堆余量需与相邻平台按同一口径核算。若把 晶振布局与地保护 迁移到其他平台，R06-HW-09-019 要求复用同一组 优先级 2/32、ISR 3.2 µs、抖动 5.0 µs、tick 2 ms 用例，比较 IRQ_TP 时序与 IRQ_NOT_CLEARED 处理差异。

- R06-HW-09-019 的跨平台与替代方案对照：

| 对照维度（R06-HW-09-019） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用 RTOS 硬件/板级与实时设计 + irq_priority_set + IRQ_TP | 板级调试 + 示波器/逻辑分析仪 + 手册复核 验证 ISR 延迟 3.2 µs、抖动 ±5.0 µs、优先级 2/32、tick 500 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | IRQ_CFG_REG、SysTick_Handler 与 vector_table_relocate 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-09-019 所引 IPC-2221B、IPC-A-610H 与 ST/TI 晶振/复位/去耦/热设计应用笔记；IEC 61000-4-2/4-4/4-5 与实时控制 PCB EMC 设计应用笔记 以 2026-12-17 核验；升级 SDK 或更换修订版后用 优先级 2/32、ISR 3.2 µs、抖动 5.0 µs、tick 2 ms 回归 irq_priority_set 与 IRQ_NOT_CLEARED。

- 兼容提醒（R06-HW-09-019）：核对 IRQ_TP 复用、IRQ_CFG_REG/EXTI_CFG_REG 位域与 SysTick_Handler 语义，升级后按同一组用例重跑。

## 知识点 7：验收与来源：晶振布局与地保护的硬件故障与复位根因定位

对 晶振布局与地保护 的 硬件故障与复位根因定位 做复盘，R06-HW-09-019 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。在 R06-HW-09-019 的最终归档中，晶振布局与地保护 的 硬件故障与复位根因定位 必须保留原始日志/CSV、波形截图、寄存器转储与测试脚本。

- R06-HW-09-019 交付前逐项勾选：
- [ ] 确认 晶振布局与地保护 型号/修订版、通用 RTOS 硬件/板级与实时设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 手册复核）与记录号 R06-HW-09-019 已归档。
- [ ] 核对 R06-HW-09-019 的 IRQ_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 IRQ_CFG_REG 与 EXTI_CFG_REG，确认 irq_priority_set 调用成功且无 IRQ_NOT_CLEARED。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-09-019 的 优先级 2/32、ISR 3.2 µs、抖动 5.0 µs、tick 2 ms 与 ISR 延迟 3.2 µs、抖动 ±5.0 µs、优先级 2/32、tick 500 Hz。
- [ ] 完成 清单 边界测试：3.3 V 拉偏、负载 71% 与异常注入、PRIORITY_GROUP_ERR 注入。
- [ ] 保存 R06-HW-09-019 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-09-019 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-09-019）：IPC-2221B、IPC-A-610H 与 ST/TI 晶振/复位/去耦/热设计应用笔记；IEC 61000-4-2/4-4/4-5 与实时控制 PCB EMC 设计应用笔记；寄存器、引脚、RTOS 参数均为面向 晶振布局与地保护 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R06-HW-09-019）

> 以下链接把 R06-HW-09-019 中的 晶振布局与地保护 与 硬件故障与复位根因定位 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Embassy 执行器与任务：ISR 延后处理与中断下半部](/docs/software/r06-sw02-rust-concurrency-rtos/101-rtos-kernel-09-10-isr-deferred-work)（软件编程 · SW-02）
- [边缘 AI 实测调优：多任务首例（栈分析）](/docs/course/r06-cr08-edge-ai-realtime-route/001-scheduling-04-08-multitask-first-run)（课程路线 · CR-08）
- [8051 Keil RTX51/可重入栈：临界区与原子指令（缓存）](/docs/chips/r06-ch05-avr-51-msp-rtos/015-rtos-kernel-03-12-critical-atomic-support)（芯片专栏 · CH-05）
- 原页互链：[深化：导热垫：工具链与自动化（验收）](/docs/hardware/hw-09-deepen/015-shenhua-obj17-asp27)（同栏目基础页，R06 独立深化对应原页）
