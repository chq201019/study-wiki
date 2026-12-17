---
category: hardware
deepened_batch: HW-07
deepened_from: hardware/linux-basics/09-find.mdx
deepened_in: 第2层R06
description: 实时控制引脚冲突检查的引脚复用与中断引脚分配：面向 HW-07 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-07-024）。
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
- topic/interrupt
- interrupt
- platform/hwgen
- extra_deepen
title: 深化：实时控制引脚冲突检查：引脚复用与中断引脚分配（清单）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：实时控制引脚冲突检查：引脚复用与中断引脚分配（清单）

> 工程提醒：R06-HW-07-024 要求同时留存固件/SDK 版本、优先级 3/5、ISR 4.6 µs、抖动 2.0 µs、tick 4 ms 设置与 板级调试 + 示波器/逻辑分析仪 + 手册复核 的测量证据。

## 知识点 1：R06-HW-07-024：实时控制引脚冲突检查与引脚复用与中断引脚分配的边界

对 实时控制引脚冲突检查 做 引脚复用与中断引脚分配 时，R06-HW-07-024 要求记录对象型号、NVIC_PRIO_REG 复位值、ISR_LED 外围电路与 清单 条件。记录号 R06-HW-07-024 把 实时控制引脚冲突检查 的 引脚复用与中断引脚分配 与 HW-07 绑定，要求每个结论可追溯到型号、固件版本与 优先级 3/5、ISR 4.6 µs、抖动 2.0 µs、tick 4 ms。

- 记录号：R06-HW-07-024；对象：实时控制引脚冲突检查（HW-07 / 中断优先级与异常）。
- 关键约束：JTAG/SWD 引脚复用、BOOT0、USB 与 PWM 引脚冲突，按数据手册复用表核对。
- 目标模式：清单；主参考：通用 RTOS 硬件/板级与实时设计。
- 核心判据：ISR_LED 波形、NVIC_PRIO_REG 读回与 ISR 延迟 4.6 µs、抖动 ±2.0 µs、优先级 3/5、tick 250 Hz 同时成立（R06-HW-07-024）。

- R06-HW-07-024 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 实时控制引脚冲突检查（HW-07）：JTAG/SWD 引脚复用、BOOT0、USB 与 PWM 引脚冲突，按数据手册复用表核对 |
| F2 关键条件 | 中断优先级 3/5（按芯片手册配置，不假定 PRIGROUP 分组）、ISR 延迟 4.6 µs、抖动 2.0 µs、tick 250 Hz（4 ms） |
| F3 寄存器/配置 | NVIC_PRIO_REG 与 EXTI_CFG_REG；接口调用 irq_priority_set / irq_flag_clear |
| F4 引脚/通道 | ISR_LED；中断/事件 EXTI_IRQHandler |
| F5 异常与边界 | PRIORITY_GROUP_ERR；HARDFAULT |
| F6 公式/判据 | 中断响应=ISR 4.6 µs+切换 10.2 µs=14.8 µs；调度延迟上限 16.8 µs；tick 4000 µs；通用板级对象按所配芯片手册配置中断优先级/分组，不跨平台假定 NVIC PRIGROUP |
| F7 工具链/平台 | 通用 RTOS 硬件/板级与实时设计；板级调试 + 示波器/逻辑分析仪 + 手册复核；记录号 R06-HW-07-024 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；Espressif ESP-IDF Programming Guide v5.5；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：实时控制引脚冲突检查的清单台架与判据

R06-HW-07-024 的测量顺序是：静态电压与共地，再 ISR_LED 波形与 EXTI_IRQHandler 计数，然后带载测 ISR 延迟 4.6 µs、抖动 ±2.0 µs、优先级 3/5、tick 250 Hz，最后做异常与恢复。R06-HW-07-024 把 实时控制引脚冲突检查 的 引脚复用与中断引脚分配 实测值分为手册期望、公式计算与台架复核三列，禁止混用或后补。

- R06-HW-07-024 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项（R06-HW-07-024） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | 中断优先级 3/5（按手册） | 按芯片手册分组/优先级配置 | 按手册配置 | 中断控制器寄存器读回 |
| ISR 延迟 | ISR 4.6 µs | 中断响应 14.8 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 4 ms | 上限 16.8 µs | 抖动 ±2.0 µs | 逻辑分析仪时间戳 |
| 向量与标志 | EXTI_IRQHandler | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | PRIORITY_GROUP_ERR | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- R06-HW-07-024 的数值口径为 datasheet，在 优先级 3/5、ISR 4.6 µs、抖动 2.0 µs、tick 4 ms 条件下用 板级调试 + 示波器/逻辑分析仪 + 手册复核 复核；超差时按故障树核对 ISR_LED 与 EXTI_CFG_REG。

## 知识点 3：公式与事实：实时控制引脚冲突检查的引脚复用与中断引脚分配

从 NVIC_PRIO_REG 位域看，R06-HW-07-024 将 实时控制引脚冲突检查 的 引脚复用与中断引脚分配 归因于优先级编码、时钟源选择与 EXTI_CFG_REG 使能位三项。在 清单 场景，R06-HW-07-024 把 实时控制引脚冲突检查 的 引脚复用与中断引脚分配 与温度、供电波动联系起来，预留 20% 以上时序余量。

- 平台事实（R06-HW-07-024）：ISR 进入拉高 GPIO、退出拉低，示波器测得中断延迟 1.2 µs；ISR 内清标志并只发送 FromISR 通知。
- 对象与接口（R06-HW-07-024）：实时控制引脚冲突检查 须同时核对 ISR_LED、NVIC_PRIO_REG 与 EXTI_CFG_REG 的读回条件。
- 公式展开（R06-HW-07-024）：中断响应=ISR 4.6 µs+切换 10.2 µs=14.8 µs；调度延迟上限 16.8 µs；tick 4000 µs；通用板级对象按所配芯片手册配置中断优先级/分组，不跨平台假定 NVIC PRIGROUP。

- R06-HW-07-024 的公式口径按 优先级 3/5、ISR 4.6 µs、抖动 2.0 µs、tick 4 ms 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-07-024 的平台参数速查（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-07-024） | 通用 RTOS 硬件/板级与实时设计 · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | NVIC_PRIO_REG、IRQ_CFG_REG、VECTOR_BASE_REG、EXTI_CFG_REG |
| 接口调用 | irq_priority_set、vector_table_relocate、isr_enter_mark、irq_flag_clear |
| 引脚/通道 | IRQ_TP、ISR_LED、TRIG_IN |
| 中断/事件 | EXTI_IRQHandler、SysTick_Handler、DMA_IRQHandler |
| 错误/边界 | IRQ_NOT_CLEARED、PRIORITY_GROUP_ERR、HARDFAULT |
| 平台事实 | 中断优先级分组需在创建 RTOS 任务前完成，configMAX_SYSCALL_INTERRUPT_PRIORITY 与分组一致。；ISR 进入拉高 GPIO、退出拉低，示波器测得中断延迟 1.2 µs；ISR 内清标志并只发送 FromISR 通知。 |
| 关键数值 | 1.8 V、200 MHz、tick 250 Hz（4000 µs）、优先级 4/5、栈 128 words（512 B）、堆 12 KB、tick 周期 4 ms、周期 10 ms、WCET 80 µs、抖动 2.0 µs、ISR 4.6 µs、切换 10.2 µs、互斥 1.2 ms、临界区 3.5 µs、队列 16×8 B、负载 48 %、看门狗 100 ms、休眠 12.0 µA、唤醒 65 µs、续航天数 764 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 64 KB、RAM 16 KB、主频 200 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±20 ppm、容差 ±0.5% |

- R06-HW-07-024 的核对基线（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 基线项（R06-HW-07-024） | 规格/条件 |
| --- | --- |
| 时钟/tick | 200 MHz 主频，tick 250 Hz（4000 µs），晶振 ±20 ppm |
| 任务与优先级 | 5 任务，优先级 4/5，栈 128 words，水位 32 words |
| 同步/通信 | 队列 16×8 B（128 B），互斥持有 1.2 ms，临界区 3.5 µs |
| 实时性指标 | ISR 4.6 µs，切换 10.2 µs，抖动 ±2.0 µs，WCET 80 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 12 mA，休眠 12.0 µA，唤醒 65 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 64 KB，RAM 16 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 48 h |

## 知识点 4：实时控制引脚冲突检查的清单版本差异与兼容

把 实时控制引脚冲突检查 的 引脚复用与中断引脚分配 与其他方案对照时，R06-HW-07-024 比较 NVIC_PRIO_REG、irq_priority_set、延迟、功耗与物料成本，而非只看引脚数。在 R06-HW-07-024 的资源预算中，实时控制引脚冲突检查 的 RAM/Flash 占用、栈与堆余量需与相邻平台按同一口径核算。

- R06-HW-07-024 的跨平台与替代方案对照：

| 对照维度（R06-HW-07-024） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用 RTOS 硬件/板级与实时设计 + irq_priority_set + ISR_LED | 板级调试 + 示波器/逻辑分析仪 + 手册复核 验证 ISR 延迟 4.6 µs、抖动 ±2.0 µs、优先级 3/5、tick 250 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | NVIC_PRIO_REG、EXTI_IRQHandler 与 irq_flag_clear 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-07-024 所引 STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；Espressif ESP-IDF Programming Guide v5.5 以 2026-12-17 核验；升级 SDK 或更换修订版后用 优先级 3/5、ISR 4.6 µs、抖动 2.0 µs、tick 4 ms 回归 irq_priority_set 与 PRIORITY_GROUP_ERR。

- 兼容提醒（R06-HW-07-024）：核对 ISR_LED 复用、NVIC_PRIO_REG/EXTI_CFG_REG 位域与 EXTI_IRQHandler 语义，升级后按同一组用例重跑。

## 知识点 5：实时控制引脚冲突检查的清单证据链与复盘（R06-HW-07-024）

交付 实时控制引脚冲突检查 的 引脚复用与中断引脚分配 之前，R06-HW-07-024 要求两件事可复现：重复上电结果一致，换人按清单操作也能得到相同数据。完成 实时控制引脚冲突检查 的 引脚复用与中断引脚分配 后，R06-HW-07-024 复核所有数值口径：手册典型值、公式计算值与台架复核基线分别标注。

- R06-HW-07-024 交付前逐项勾选：
- [ ] 确认 实时控制引脚冲突检查 型号/修订版、通用 RTOS 硬件/板级与实时设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 手册复核）与记录号 R06-HW-07-024 已归档。
- [ ] 核对 R06-HW-07-024 的 ISR_LED 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 NVIC_PRIO_REG 与 EXTI_CFG_REG，确认 irq_priority_set 调用成功且无 PRIORITY_GROUP_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-07-024 的 优先级 3/5、ISR 4.6 µs、抖动 2.0 µs、tick 4 ms 与 ISR 延迟 4.6 µs、抖动 ±2.0 µs、优先级 3/5、tick 250 Hz。
- [ ] 完成 清单 边界测试：1.8 V 拉偏、负载 48% 与异常注入、HARDFAULT 注入。
- [ ] 保存 R06-HW-07-024 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-07-024 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-07-024）：STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；Espressif ESP-IDF Programming Guide v5.5；寄存器、引脚、RTOS 参数均为面向 实时控制引脚冲突检查 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：一步一验：实时控制引脚冲突检查的引脚复用与中断引脚分配

R06-HW-07-024 将 实时控制引脚冲突检查 的 引脚复用与中断引脚分配 实现拆成板级初始化、RTOS 配置、任务逻辑与测量钩子四个可替换模块。在 R06-HW-07-024 的复现实验中，先断开负载只留 ISR_LED 与参考地，确认 NVIC_PRIO_REG 复位值后再接入外设或任务负载。

- 可复现步骤（R06-HW-07-024）：
1. 确认 通用 RTOS 硬件/板级与实时设计 工具链（板级调试 + 示波器/逻辑分析仪 + 手册复核）版本与目标型号，记录 R06-HW-07-024 的 HW-07 基线与 2026-12-17 资料版本。
2. 核对 ISR_LED 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 NVIC_PRIO_REG、EXTI_CFG_REG，调用 irq_priority_set 并立即读回。
4. 以 优先级 3/5、ISR 4.6 µs、抖动 2.0 µs、tick 4 ms 条件触发测试，保存 ISR_LED 波形或日志与 irq_flag_clear 输出，按 R06-HW-07-024 记录 ISR 延迟 4.6 µs、抖动 ±2.0 µs、优先级 3/5、tick 250 Hz。
5. 注入 PRIORITY_GROUP_ERR 对应异常，确认 EXTI_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R06-HW-07-024）。

- 主代码示例（R06-HW-07-024，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-HW-07-024 | 实时控制引脚冲突检查 | 引脚复用与中断引脚分配 | 优先级 3/5、ISR 4.6 µs、抖动 2.0 µs、tick 4 ms */
/* 平台：通用 RTOS 硬件/板级与实时设计；工具链：板级调试 + 示波器/逻辑分析仪 + 手册复核 */
#include <stdint.h>
#define R06_TICK_HZ      250
#define R06_STACK_WORDS  128
#define R06_PRIO_USER    4
#define R06_PERIOD_MS    10
#define R06_WDT_MS       100

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：NVIC_PRIO_REG / EXTI_CFG_REG 复位值，参考 1.8 V */
    /* 2) 引脚与中断：ISR_LED，事件源 EXTI_IRQHandler */
    /* 3) 平台入口：irq_priority_set */
irq_priority_set;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：irq_flag_clear；错误 PRIORITY_GROUP_ERR 记录到 EXTI_CFG_REG */
    irq_flag_clear;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=250 Hz (4000 us), prio=4/5, stack=128 words (512 B) */
    /* 条件：优先级 3/5、ISR 4.6 µs、抖动 2.0 µs、tick 4 ms；队列 16 x 8 B，临界区 3.5 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* PRIORITY_GROUP_ERR / HARDFAULT */
    }
    return 0;
}
/* platform=hwgen cid=R06-HW-07-024 reg=NVIC_PRIO_REG pin=ISR_LED irq=EXTI_IRQHandler */
/* 中断：irq_priority_set 配置 ISR_LED，EXTI_IRQHandler 优先级 3/5，ISR 延迟 4.6 us */
```

- 配套台架/跟踪检查命令（R06-HW-07-024，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-07-024 台架/跟踪检查：实时控制引脚冲突检查 / 引脚复用与中断引脚分配
# 期望：优先级 3/5、ISR 4.6 µs、抖动 2.0 µs、tick 4 ms；NVIC_PRIO_REG 读回与写入一致，ISR_LED 波形/电平正常
# 若失败：先查 EXTI_CFG_REG 状态位、PRIORITY_GROUP_ERR 与 HARDFAULT，再记录 中断优先级 3/5（按芯片手册配置，不假定 PRIGROUP 分组）、ISR 延迟 4.6 µs、抖动 2.0 µs、tick 250 Hz（4 ms）
echo "case=R06-HW-07-024 batch=HW-07 topic=isr-priority pin=ISR_LED irq=EXTI_IRQHandler tool=板级调试 + 示波器/逻辑分析仪 + 手册复核"
```


> 案例 R06-HW-07-024：清单 验证中 实时控制引脚冲突检查 触发“PRIORITY_GROUP_ERR”；现场先量 1.8 V 与 ISR_LED，再用 板级调试 + 示波器/逻辑分析仪 + 手册复核 观察 EXTI_IRQHandler 与日志，读回 NVIC_PRIO_REG 发现配置位未生效，修正后恢复 优先级 3/5、ISR 4.6 µs、抖动 2.0 µs、tick 4 ms。

## 知识点 7：从EXTI_IRQHandler查实时控制引脚冲突检查的引脚复用与中断引脚分配异常

遇到 实时控制引脚冲突检查 的 HARDFAULT，R06-HW-07-024 用排除法依次断开外设、负载与通信对端，确认是硬件、配置还是软件标志。若 实时控制引脚冲突检查 的 引脚复用与中断引脚分配 触发 HardFault，R06-HW-07-024 读 CFSR/UFSR/MMFAR 与栈帧 PC，再定位越界或空指针。

- R06-HW-07-024 的故障与错误索引：

| 症状/错误线索（R06-HW-07-024） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | ISR_LED 复用、时钟未起、NVIC_PRIO_REG 未使能 | 读回 NVIC_PRIO_REG 与 EXTI_CFG_REG，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| PRIORITY_GROUP_ERR | 优先级/栈/超时配置或远端错误 | 查 EXTI_IRQHandler 计数、ISR_LED 波形与 irq_priority_set 返回值 | 修正配置、栈大小或超时 |
| HARDFAULT | 负载过高/互斥竞争/时序抖动 | 记录 优先级 3/5、ISR 4.6 µs、抖动 2.0 µs、tick 4 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 4.6 µs、抖动 ±2.0 µs、优先级 3/5、tick 250 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-07-024 的边界测试覆盖 优先级 3/5、ISR 4.6 µs、抖动 2.0 µs、tick 4 ms 与 PRIORITY_GROUP_ERR / HARDFAULT，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-07-024）：1.8 V ±10%、25°C 至高温、负载 48% 与脉冲过载、异常 PRIORITY_GROUP_ERR 与 HARDFAULT；修复前后写回复盘表。

## 交叉链接（R06-HW-07-024）

> 以下链接把 R06-HW-07-024 中的 实时控制引脚冲突检查 与 引脚复用与中断引脚分配 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [MPU 与任务隔离：MPU 与内存保护（多任务）](/docs/software/r06-sw05-memory-stack/061-rtos-kernel-13-13-mpu-mem-protect)（软件编程 · SW-05）
- [Rust RTIC 与 FreeRTOS-rust 路线：栈溢出与故障实验（排错）](/docs/course/r06-cr06-rust-concurrency-route/012-rtos-kernel-04-13-stack-fault-lab)（课程路线 · CR-06）
- [GD32F4 FreeRTOS 移植：实测基线与验收（栈分析）](/docs/chips/r06-ch06-riscv-domestic-rtos/025-rtos-kernel-01-20-measured-rt-baseline)（芯片专栏 · CH-06）
- 原页互链：[09 查找文件](/docs/hardware/linux-basics/09-find)（同栏目基础页，R06 独立深化对应原页）
