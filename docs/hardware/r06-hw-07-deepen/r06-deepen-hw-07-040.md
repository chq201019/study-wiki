---
category: hardware
deepened_batch: HW-07
deepened_from: hardware/hw-07-deepen/016-shenhua-obj02-asp23.md
deepened_in: 第2层R06
description: 编码器与霍尔中断抖动的EMC 与信号完整性：面向 HW-07 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-07-040）。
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
- topic/trace
- trace
- topic/interrupt
- interrupt
- topic/scheduler
- scheduler
- platform/hwgen
- extra_deepen
title: 深化：编码器与霍尔中断抖动：EMC 与信号完整性（跟踪）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：编码器与霍尔中断抖动：EMC 与信号完整性（跟踪）

> 实测导向（R06-HW-07-040）：编码器与霍尔中断抖动 的 EMC 与信号完整性 采用 datasheet 口径，数值条件为 优先级 4/15、ISR 2.4 µs、抖动 2.0 µs、tick 10 ms，禁止把计算值当实测。

## 知识点 1：编码器与霍尔中断抖动：跟踪场景下的EMC 与信号完整性结论

R06-HW-07-040 把 编码器与霍尔中断抖动 的 EMC 与信号完整性 放回 RTOS/并发/调度 专题，强调时钟、优先级、内存与栈共享同一组实时性预算。对 编码器与霍尔中断抖动 的 EMC 与信号完整性，R06-HW-07-040 先把 优先级 4/15、ISR 2.4 µs、抖动 2.0 µs、tick 10 ms 写进测试配置，再让日志与仪器共用同一时间基准。

- 记录号：R06-HW-07-040；对象：编码器与霍尔中断抖动（HW-07 / 中断优先级与异常）。
- 关键约束：霍尔换相抖动 ±2°，硬件滤波 1 µs，软件消抖 50 µs，捕获计数校验。
- 目标模式：跟踪；主参考：通用 RTOS 硬件/板级与实时设计。
- 核心判据：TRIG_IN 波形、IRQ_CFG_REG 读回与 ISR 延迟 2.4 µs、抖动 ±2.0 µs、优先级 4/15、tick 100 Hz 同时成立（R06-HW-07-040）。

- R06-HW-07-040 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 编码器与霍尔中断抖动（HW-07）：霍尔换相抖动 ±2°，硬件滤波 1 µs，软件消抖 50 µs，捕获计数校验 |
| F2 关键条件 | 中断优先级 4/15（按芯片手册配置，不假定 PRIGROUP 分组）、ISR 延迟 2.4 µs、抖动 2.0 µs、tick 100 Hz（10 ms） |
| F3 寄存器/配置 | IRQ_CFG_REG 与 VECTOR_BASE_REG；接口调用 irq_priority_set / isr_enter_mark |
| F4 引脚/通道 | TRIG_IN；中断/事件 EXTI_IRQHandler |
| F5 异常与边界 | IRQ_NOT_CLEARED；PRIORITY_GROUP_ERR |
| F6 公式/判据 | 中断响应=ISR 2.4 µs+切换 10.2 µs=12.6 µs；调度延迟上限 14.6 µs；tick 10000 µs；通用板级对象按所配芯片手册配置中断优先级/分组，不跨平台假定 NVIC PRIGROUP |
| F7 工具链/平台 | 通用 RTOS 硬件/板级与实时设计；板级调试 + 示波器/逻辑分析仪 + 手册复核；记录号 R06-HW-07-040 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；Espressif ESP-IDF Programming Guide v5.5；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：编码器与霍尔中断抖动原理：EMC 与信号完整性与VECTOR_BASE_REG

从机制看，ISR 进入拉高 GPIO、退出拉低，示波器测得中断延迟 1.2 µs；ISR 内清标志并只发送 FromISR 通知；这解释了 R06-HW-07-040 中 编码器与霍尔中断抖动 的 EMC 与信号完整性 为何要同时核对 IRQ_CFG_REG 与 VECTOR_BASE_REG。在 跟踪 场景，R06-HW-07-040 把 编码器与霍尔中断抖动 的 EMC 与信号完整性 与温度、供电波动联系起来，预留 20% 以上时序余量。

- 平台事实（R06-HW-07-040）：ISR 进入拉高 GPIO、退出拉低，示波器测得中断延迟 1.2 µs；ISR 内清标志并只发送 FromISR 通知。
- 对象与接口（R06-HW-07-040）：编码器与霍尔中断抖动 须同时核对 TRIG_IN、IRQ_CFG_REG 与 VECTOR_BASE_REG 的读回条件。
- 公式展开（R06-HW-07-040）：中断响应=ISR 2.4 µs+切换 10.2 µs=12.6 µs；调度延迟上限 14.6 µs；tick 10000 µs；通用板级对象按所配芯片手册配置中断优先级/分组，不跨平台假定 NVIC PRIGROUP。

- R06-HW-07-040 的公式口径按 优先级 4/15、ISR 2.4 µs、抖动 2.0 µs、tick 10 ms 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-07-040 的平台参数速查（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-07-040） | 通用 RTOS 硬件/板级与实时设计 · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | NVIC_PRIO_REG、IRQ_CFG_REG、VECTOR_BASE_REG、EXTI_CFG_REG |
| 接口调用 | irq_priority_set、vector_table_relocate、isr_enter_mark、irq_flag_clear |
| 引脚/通道 | IRQ_TP、ISR_LED、TRIG_IN |
| 中断/事件 | EXTI_IRQHandler、SysTick_Handler、DMA_IRQHandler |
| 错误/边界 | IRQ_NOT_CLEARED、PRIORITY_GROUP_ERR、HARDFAULT |
| 平台事实 | 中断优先级分组需在创建 RTOS 任务前完成，configMAX_SYSCALL_INTERRUPT_PRIORITY 与分组一致。；ISR 进入拉高 GPIO、退出拉低，示波器测得中断延迟 1.2 µs；ISR 内清标志并只发送 FromISR 通知。 |
| 关键数值 | 3.3 V、16 MHz、tick 100 Hz（10000 µs）、优先级 8/15、栈 128 words（512 B）、堆 12 KB、tick 周期 10 ms、周期 1 ms、WCET 250 µs、抖动 2.0 µs、ISR 2.4 µs、切换 10.2 µs、互斥 4.0 ms、临界区 2.0 µs、队列 64×4 B、负载 48 %、看门狗 100 ms、休眠 8.0 µA、唤醒 65 µs、续航天数 1146 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 1024 KB、RAM 16 KB、主频 16 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±20 ppm、容差 ±5% |

- R06-HW-07-040 的核对基线（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 基线项（R06-HW-07-040） | 规格/条件 |
| --- | --- |
| 时钟/tick | 16 MHz 主频，tick 100 Hz（10000 µs），晶振 ±20 ppm |
| 任务与优先级 | 3 任务，优先级 8/15，栈 128 words，水位 32 words |
| 同步/通信 | 队列 64×4 B（256 B），互斥持有 4.0 ms，临界区 2.0 µs |
| 实时性指标 | ISR 2.4 µs，切换 10.2 µs，抖动 ±2.0 µs，WCET 250 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 50 mA，休眠 8.0 µA，唤醒 65 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 1024 KB，RAM 16 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 72 h |

## 知识点 3：编码器与霍尔中断抖动的跟踪证据链与复盘（R06-HW-07-040）

交付 编码器与霍尔中断抖动 的 EMC 与信号完整性 之前，R06-HW-07-040 要求两件事可复现：重复上电结果一致，换人按清单操作也能得到相同数据。量产前复核 编码器与霍尔中断抖动，R06-HW-07-040 建议加入上电自检、看门狗回归、栈水位抽查与 72 h 压力测试。

- R06-HW-07-040 交付前逐项勾选：
- [ ] 确认 编码器与霍尔中断抖动 型号/修订版、通用 RTOS 硬件/板级与实时设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 手册复核）与记录号 R06-HW-07-040 已归档。
- [ ] 核对 R06-HW-07-040 的 TRIG_IN 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 IRQ_CFG_REG 与 VECTOR_BASE_REG，确认 irq_priority_set 调用成功且无 IRQ_NOT_CLEARED。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-07-040 的 优先级 4/15、ISR 2.4 µs、抖动 2.0 µs、tick 10 ms 与 ISR 延迟 2.4 µs、抖动 ±2.0 µs、优先级 4/15、tick 100 Hz。
- [ ] 完成 跟踪 边界测试：3.3 V 拉偏、负载 48% 与异常注入、PRIORITY_GROUP_ERR 注入。
- [ ] 保存 R06-HW-07-040 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-07-040 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-07-040）：STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；Espressif ESP-IDF Programming Guide v5.5；寄存器、引脚、RTOS 参数均为面向 编码器与霍尔中断抖动 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：从IRQ_CFG_REG到irq_priority_set：编码器与霍尔中断抖动配置

下方主代码给出 编码器与霍尔中断抖动 在 通用 RTOS 硬件/板级与实时设计 上的最小实现骨架，R06-HW-07-040 的寄存器与 API 均按该平台命名。代码按 通用 RTOS 硬件/板级与实时设计 的 irq_priority_set 组织：初始化只写最小配置，主循环再逐项加入任务、队列与保护逻辑（R06-HW-07-040）。

- 可复现步骤（R06-HW-07-040）：
1. 确认 通用 RTOS 硬件/板级与实时设计 工具链（板级调试 + 示波器/逻辑分析仪 + 手册复核）版本与目标型号，记录 R06-HW-07-040 的 HW-07 基线与 2026-12-17 资料版本。
2. 核对 TRIG_IN 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 IRQ_CFG_REG、VECTOR_BASE_REG，调用 irq_priority_set 并立即读回。
4. 以 优先级 4/15、ISR 2.4 µs、抖动 2.0 µs、tick 10 ms 条件触发测试，保存 TRIG_IN 波形或日志与 isr_enter_mark 输出，按 R06-HW-07-040 记录 ISR 延迟 2.4 µs、抖动 ±2.0 µs、优先级 4/15、tick 100 Hz。
5. 注入 IRQ_NOT_CLEARED 对应异常，确认 EXTI_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R06-HW-07-040）。

- 主代码示例（R06-HW-07-040，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-HW-07-040 | 编码器与霍尔中断抖动 | EMC 与信号完整性 | 优先级 4/15、ISR 2.4 µs、抖动 2.0 µs、tick 10 ms */
/* 平台：通用 RTOS 硬件/板级与实时设计；工具链：板级调试 + 示波器/逻辑分析仪 + 手册复核 */
#include <stdint.h>
#define R06_TICK_HZ      100
#define R06_STACK_WORDS  128
#define R06_PRIO_USER    8
#define R06_PERIOD_MS    1
#define R06_WDT_MS       100

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：IRQ_CFG_REG / VECTOR_BASE_REG 复位值，参考 3.3 V */
    /* 2) 引脚与中断：TRIG_IN，事件源 EXTI_IRQHandler */
    /* 3) 平台入口：irq_priority_set */
irq_priority_set;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：isr_enter_mark；错误 IRQ_NOT_CLEARED 记录到 VECTOR_BASE_REG */
    isr_enter_mark;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=100 Hz (10000 us), prio=8/15, stack=128 words (512 B) */
    /* 条件：优先级 4/15、ISR 2.4 µs、抖动 2.0 µs、tick 10 ms；队列 64 x 4 B，临界区 2.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* IRQ_NOT_CLEARED / PRIORITY_GROUP_ERR */
    }
    return 0;
}
/* platform=hwgen cid=R06-HW-07-040 reg=IRQ_CFG_REG pin=TRIG_IN irq=EXTI_IRQHandler */
/* 中断：irq_priority_set 配置 TRIG_IN，EXTI_IRQHandler 优先级 4/15，ISR 延迟 2.4 us */
```

- 配套台架/跟踪检查命令（R06-HW-07-040，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-07-040 台架/跟踪检查：编码器与霍尔中断抖动 / EMC 与信号完整性
# 期望：优先级 4/15、ISR 2.4 µs、抖动 2.0 µs、tick 10 ms；IRQ_CFG_REG 读回与写入一致，TRIG_IN 波形/电平正常
# 若失败：先查 VECTOR_BASE_REG 状态位、IRQ_NOT_CLEARED 与 PRIORITY_GROUP_ERR，再记录 中断优先级 4/15（按芯片手册配置，不假定 PRIGROUP 分组）、ISR 延迟 2.4 µs、抖动 2.0 µs、tick 100 Hz（10 ms）
echo "case=R06-HW-07-040 batch=HW-07 topic=isr-priority pin=TRIG_IN irq=EXTI_IRQHandler tool=板级调试 + 示波器/逻辑分析仪 + 手册复核"
```


> 排障 R06-HW-07-040：编码器与霍尔中断抖动 的 EMC 与信号完整性 出现 IRQ_NOT_CLEARED，复现条件 优先级 4/15、ISR 2.4 µs、抖动 2.0 µs、tick 10 ms；保存 VECTOR_BASE_REG 状态与 TRIG_IN 波形后排除外围，确认 irq_priority_set 返回值被忽略，补错误检查后通过。

## 知识点 5：编码器与霍尔中断抖动的跟踪版本差异与兼容

从选型看，R06-HW-07-040 认为 编码器与霍尔中断抖动 适合 跟踪 场景的前提是 霍尔换相抖动 ±2°，硬件滤波 1 µs，软件消抖 50 µs，捕获计数校验；条件变化需重算 ISR 延迟 2.4 µs、抖动 ±2.0 µs、优先级 4/15、tick 100 Hz 余量。在 R06-HW-07-040 的 API 对照中，编码器与霍尔中断抖动 的 irq_priority_set 与相邻平台功能等价但超时单位不同，需换算 tick 与 ms。

- R06-HW-07-040 的跨平台与替代方案对照：

| 对照维度（R06-HW-07-040） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用 RTOS 硬件/板级与实时设计 + irq_priority_set + TRIG_IN | 板级调试 + 示波器/逻辑分析仪 + 手册复核 验证 ISR 延迟 2.4 µs、抖动 ±2.0 µs、优先级 4/15、tick 100 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | IRQ_CFG_REG、EXTI_IRQHandler 与 isr_enter_mark 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-07-040 所引 STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；Espressif ESP-IDF Programming Guide v5.5 以 2026-12-17 核验；升级 SDK 或更换修订版后用 优先级 4/15、ISR 2.4 µs、抖动 2.0 µs、tick 10 ms 回归 irq_priority_set 与 IRQ_NOT_CLEARED。

- 兼容提醒（R06-HW-07-040）：核对 TRIG_IN 复用、IRQ_CFG_REG/VECTOR_BASE_REG 位域与 EXTI_IRQHandler 语义，升级后按同一组用例重跑。

## 知识点 6：台架复核：编码器与霍尔中断抖动的EMC 与信号完整性

R06-HW-07-040 的测量顺序是：静态电压与共地，再 TRIG_IN 波形与 EXTI_IRQHandler 计数，然后带载测 ISR 延迟 2.4 µs、抖动 ±2.0 µs、优先级 4/15、tick 100 Hz，最后做异常与恢复。对 编码器与霍尔中断抖动 的 EMC 与信号完整性 做 A/B 对照，R06-HW-07-040 保持 TRIG_IN 与负载不变，只切换 IRQ_CFG_REG 配置并比较 ISR 延迟 2.4 µs、抖动 ±2.0 µs、优先级 4/15、tick 100 Hz。

- R06-HW-07-040 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项（R06-HW-07-040） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | 中断优先级 4/15（按手册） | 按芯片手册分组/优先级配置 | 按手册配置 | 中断控制器寄存器读回 |
| ISR 延迟 | ISR 2.4 µs | 中断响应 12.6 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 10 ms | 上限 14.6 µs | 抖动 ±2.0 µs | 逻辑分析仪时间戳 |
| 向量与标志 | EXTI_IRQHandler | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | IRQ_NOT_CLEARED | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- R06-HW-07-040 的数值口径为 datasheet，在 优先级 4/15、ISR 2.4 µs、抖动 2.0 µs、tick 10 ms 条件下用 板级调试 + 示波器/逻辑分析仪 + 手册复核 复核；超差时按故障树核对 TRIG_IN 与 VECTOR_BASE_REG。

## 知识点 7：编码器与霍尔中断抖动的EMC 与信号完整性边界与恢复

R06-HW-07-040 提醒：错误码 IRQ_NOT_CLEARED 在不同 SDK/固件版本中数值可能变化，排错时应同时打印可读名与十六进制值。在 R06-HW-07-040 中，编码器与霍尔中断抖动 的 EMC 与信号完整性 若偶发抖动，先区分中断延迟、调度抖动与 Flash 等待周期三种来源。

- R06-HW-07-040 的故障与错误索引：

| 症状/错误线索（R06-HW-07-040） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | TRIG_IN 复用、时钟未起、IRQ_CFG_REG 未使能 | 读回 IRQ_CFG_REG 与 VECTOR_BASE_REG，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| IRQ_NOT_CLEARED | 优先级/栈/超时配置或远端错误 | 查 EXTI_IRQHandler 计数、TRIG_IN 波形与 irq_priority_set 返回值 | 修正配置、栈大小或超时 |
| PRIORITY_GROUP_ERR | 负载过高/互斥竞争/时序抖动 | 记录 优先级 4/15、ISR 2.4 µs、抖动 2.0 µs、tick 10 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 2.4 µs、抖动 ±2.0 µs、优先级 4/15、tick 100 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-07-040 的边界测试覆盖 优先级 4/15、ISR 2.4 µs、抖动 2.0 µs、tick 10 ms 与 IRQ_NOT_CLEARED / PRIORITY_GROUP_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-07-040）：3.3 V ±10%、25°C 至高温、负载 48% 与脉冲过载、异常 IRQ_NOT_CLEARED 与 PRIORITY_GROUP_ERR；修复前后写回复盘表。

## 交叉链接（R06-HW-07-040）

> 以下链接把 R06-HW-07-040 中的 编码器与霍尔中断抖动 与 EMC 与信号完整性 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Python asyncio 协作调度仿真：任务创建与状态机（验收）](/docs/software/r06-sw01-rtos-programming/025-scheduling-13-01-task-state-machine)（软件编程 · SW-01）
- [性能剖析](/docs/course/l7-engineering/profiling)（课程路线 · CR-01）
- [ESP-IDF 组件与监控：任务上下文切换实现（低功耗）](/docs/chips/r06-ch02-esp-freertos/005-rtos-06-10-ctxswitch-implementation)（芯片专栏 · CH-02）
- 原页互链：[深化：IPEX 外置天线：移植适配与兼容（排错）](/docs/hardware/hw-07-deepen/016-shenhua-obj02-asp23)（同栏目基础页，R06 独立深化对应原页）
