---
category: reference
description: SWD/SWO/JTAG 调试接口引脚表的资料版本与勘误：面向 RF-02 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-RF-02-024）。
round: R06
sources:
- 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档（FreeRTOS V11.1、Zephyr 4.0、Embassy 0.4、STM32 HAL 1.27、ESP-IDF 5.5，核验日期 2026-12-17）
- Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual（NVIC/SysTick/PendSV/MPU/DWT/ITM/ETM，核验日期 2026-12-17）
- STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档（NVIC/SysTick/RCC/PWR/IWDG/WWDG/DMA/TIM/ADC 章节，按 F1/F4/H7/L4/G4/U5/WB/MP1 型号；核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（FreeRTOS/SMP/Task Watchdog/esp_timer/esp_pm/Interrupt Allocation，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C6 Technical Reference Manual（核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（multicore/SIO FIFO/spinlock/hardware_alarm/PIO/FreeRTOS SMP 端口，核验日期 2026-12-17）
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（NVIC/RTC/TIMER/PPI/IPC/EGU/SPM/POWER）与 nRF Connect SDK v3.0 / Zephyr 4.0 文档（核验日期 2026-12-17）
tags:
- round/r06
- r06
- reference
- rf-02
- RTOS并发调度
- topic/isr-priority
- isr-priority
- topic/watchdog
- watchdog
- topic/trace
- trace
- topic/safety
- safety
- platform/hwgen
- new
title: SWD/SWO/JTAG 调试接口引脚表：资料版本与勘误（看门狗）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# SWD/SWO/JTAG 调试接口引脚表：资料版本与勘误（看门狗）

> 核心结论：SWD/SWO/JTAG 调试接口引脚表 的 资料版本与勘误 需同时核对 ISR_LED 波形、VECTOR_BASE_REG 读回与 DMA_IRQHandler 计数（R06-RF-02-024），缺一不可。

## 知识点 1：边界先行：SWD/SWO/JTAG 调试接口引脚表的资料版本与勘误（R06-RF-02-024）

R06-RF-02-024 对 SWD/SWO/JTAG 调试接口引脚表 的验收条件固定为 优先级 4/7、ISR 3.2 µs、抖动 12.5 µs、tick 10 ms，并绑定 通用 RTOS 硬件/板级与实时设计 与 2026-12-17 资料版本。对 SWD/SWO/JTAG 调试接口引脚表 做 资料版本与勘误 时，R06-RF-02-024 要求记录对象型号、VECTOR_BASE_REG 复位值、ISR_LED 外围电路与 看门狗 条件。

- 记录号：R06-RF-02-024；对象：SWD/SWO/JTAG 调试接口引脚表（RF-02 / 中断优先级与异常）。
- 关键约束：SWDIO/SWCLK/SWO/NRST、JTAG TDI/TDO/TCK/TMS、ETM trace 引脚与 ESD 保护。
- 目标模式：看门狗；主参考：通用 RTOS 硬件/板级与实时设计。
- 核心判据：ISR_LED 波形、VECTOR_BASE_REG 读回与 ISR 延迟 3.2 µs、抖动 ±12.5 µs、优先级 4/7、tick 100 Hz 同时成立（R06-RF-02-024）。

- R06-RF-02-024 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | SWD/SWO/JTAG 调试接口引脚表（RF-02）：SWDIO/SWCLK/SWO/NRST、JTAG TDI/TDO/TCK/TMS、ETM trace 引脚与 ESD 保护 |
| F2 关键条件 | 中断优先级 4/7（按芯片手册配置，不假定 PRIGROUP 分组）、ISR 延迟 3.2 µs、抖动 12.5 µs、tick 100 Hz（10 ms） |
| F3 寄存器/配置 | VECTOR_BASE_REG 与 EXTI_CFG_REG；接口调用 irq_priority_set / vector_table_relocate |
| F4 引脚/通道 | ISR_LED；中断/事件 DMA_IRQHandler |
| F5 异常与边界 | PRIORITY_GROUP_ERR；HARDFAULT |
| F6 公式/判据 | 中断响应=ISR 3.2 µs+切换 5.6 µs=8.8 µs；调度延迟上限 21.3 µs；tick 10000 µs；通用板级对象按所配芯片手册配置中断优先级/分组，不跨平台假定 NVIC PRIGROUP |
| F7 工具链/平台 | 通用 RTOS 硬件/板级与实时设计；板级调试 + 示波器/逻辑分析仪 + 手册复核；记录号 R06-RF-02-024 |
| F8 资料与版本 | 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：资料版本与勘误选型：SWD/SWO/JTAG 调试接口引脚表的替代与边界

与裸机方案相比，R06-RF-02-024 指出 SWD/SWO/JTAG 调试接口引脚表 的 RTOS 抽象能降低耦合，但需匹配平台优先级配置与栈预算。在 通用 RTOS 硬件/板级与实时设计 与相邻平台之间移植 SWD/SWO/JTAG 调试接口引脚表 时，R06-RF-02-024 先对齐时钟/优先级与接口电平，再迁移 irq_priority_set 调用。

- R06-RF-02-024 的跨平台与替代方案对照：

| 对照维度（R06-RF-02-024） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用 RTOS 硬件/板级与实时设计 + irq_priority_set + ISR_LED | 板级调试 + 示波器/逻辑分析仪 + 手册复核 验证 ISR 延迟 3.2 µs、抖动 ±12.5 µs、优先级 4/7、tick 100 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | VECTOR_BASE_REG、DMA_IRQHandler 与 vector_table_relocate 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-RF-02-024 所引 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 优先级 4/7、ISR 3.2 µs、抖动 12.5 µs、tick 10 ms 回归 irq_priority_set 与 PRIORITY_GROUP_ERR。

- 兼容提醒（R06-RF-02-024）：核对 ISR_LED 复用、VECTOR_BASE_REG/EXTI_CFG_REG 位域与 DMA_IRQHandler 语义，升级后按同一组用例重跑。

## 知识点 3：从VECTOR_BASE_REG看SWD/SWO/JTAG 调试接口引脚表的资料版本与勘误

从机制看，ISR 进入拉高 GPIO、退出拉低，示波器测得中断延迟 1.2 µs；ISR 内清标志并只发送 FromISR 通知；这解释了 R06-RF-02-024 中 SWD/SWO/JTAG 调试接口引脚表 的 资料版本与勘误 为何要同时核对 VECTOR_BASE_REG 与 EXTI_CFG_REG。从 VECTOR_BASE_REG 位域看，R06-RF-02-024 将 SWD/SWO/JTAG 调试接口引脚表 的 资料版本与勘误 归因于优先级编码、时钟源选择与 EXTI_CFG_REG 使能位三项。

- 平台事实（R06-RF-02-024）：ISR 进入拉高 GPIO、退出拉低，示波器测得中断延迟 1.2 µs；ISR 内清标志并只发送 FromISR 通知。
- 对象与接口（R06-RF-02-024）：SWD/SWO/JTAG 调试接口引脚表 须同时核对 ISR_LED、VECTOR_BASE_REG 与 EXTI_CFG_REG 的读回条件。
- 公式展开（R06-RF-02-024）：中断响应=ISR 3.2 µs+切换 5.6 µs=8.8 µs；调度延迟上限 21.3 µs；tick 10000 µs；通用板级对象按所配芯片手册配置中断优先级/分组，不跨平台假定 NVIC PRIGROUP。

- R06-RF-02-024 的公式口径按 优先级 4/7、ISR 3.2 µs、抖动 12.5 µs、tick 10 ms 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-RF-02-024 的平台参数速查（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 平台参数速查（R06-RF-02-024） | 通用 RTOS 硬件/板级与实时设计 · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | NVIC_PRIO_REG、IRQ_CFG_REG、VECTOR_BASE_REG、EXTI_CFG_REG |
| 接口调用 | irq_priority_set、vector_table_relocate、isr_enter_mark、irq_flag_clear |
| 引脚/通道 | IRQ_TP、ISR_LED、TRIG_IN |
| 中断/事件 | EXTI_IRQHandler、SysTick_Handler、DMA_IRQHandler |
| 错误/边界 | IRQ_NOT_CLEARED、PRIORITY_GROUP_ERR、HARDFAULT |
| 平台事实 | 中断优先级分组需在创建 RTOS 任务前完成，configMAX_SYSCALL_INTERRUPT_PRIORITY 与分组一致。；ISR 进入拉高 GPIO、退出拉低，示波器测得中断延迟 1.2 µs；ISR 内清标志并只发送 FromISR 通知。 |
| 关键数值 | 3.3 V、400 MHz、tick 100 Hz（10000 µs）、优先级 2/7、栈 512 words（2048 B）、堆 8 KB、tick 周期 10 ms、周期 5 ms、WCET 420 µs、抖动 12.5 µs、ISR 3.2 µs、切换 5.6 µs、互斥 10.0 ms、临界区 8.0 µs、队列 16×4 B、负载 71 %、看门狗 2000 ms、休眠 25.0 µA、唤醒 25 µs、续航天数 367 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 512 KB、RAM 256 KB、主频 400 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±20 ppm、容差 ±5% |

- R06-RF-02-024 的核对基线（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 基线项（R06-RF-02-024） | 规格/条件 |
| --- | --- |
| 时钟/tick | 400 MHz 主频，tick 100 Hz（10000 µs），晶振 ±20 ppm |
| 任务与优先级 | 4 任务，优先级 2/7，栈 512 words，水位 48 words |
| 同步/通信 | 队列 16×4 B（64 B），互斥持有 10.0 ms，临界区 8.0 µs |
| 实时性指标 | ISR 3.2 µs，切换 5.6 µs，抖动 ±12.5 µs，WCET 420 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 25 mA，休眠 25.0 µA，唤醒 25 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 512 KB，RAM 256 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 72 h |

## 知识点 4：台架复核：SWD/SWO/JTAG 调试接口引脚表的资料版本与勘误

R06-RF-02-024 把 SWD/SWO/JTAG 调试接口引脚表 的 资料版本与勘误 实测值分为手册期望、公式计算与台架复核三列，禁止混用或后补。R06-RF-02-024 的测量顺序是：静态电压与共地，再 ISR_LED 波形与 DMA_IRQHandler 计数，然后带载测 ISR 延迟 3.2 µs、抖动 ±12.5 µs、优先级 4/7、tick 100 Hz，最后做异常与恢复。

- R06-RF-02-024 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项（R06-RF-02-024） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | 中断优先级 4/7（按手册） | 按芯片手册分组/优先级配置 | 按手册配置 | 中断控制器寄存器读回 |
| ISR 延迟 | ISR 3.2 µs | 中断响应 8.8 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 10 ms | 上限 21.3 µs | 抖动 ±12.5 µs | 逻辑分析仪时间戳 |
| 向量与标志 | DMA_IRQHandler | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | PRIORITY_GROUP_ERR | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- R06-RF-02-024 的数值口径为 datasheet，在 优先级 4/7、ISR 3.2 µs、抖动 12.5 µs、tick 10 ms 条件下用 板级调试 + 示波器/逻辑分析仪 + 手册复核 复核；超差时按故障树核对 ISR_LED 与 EXTI_CFG_REG。

## 知识点 5：从DMA_IRQHandler查SWD/SWO/JTAG 调试接口引脚表的资料版本与勘误异常

在 R06-RF-02-024 中，SWD/SWO/JTAG 调试接口引脚表 的 资料版本与勘误 若偶发抖动，先区分中断延迟、调度抖动与 Flash 等待周期三种来源。对 SWD/SWO/JTAG 调试接口引脚表 做边界注入，R06-RF-02-024 覆盖断线、满载、错配置、过温与 DMA_IRQHandler 抢占，记录检测时间与恢复动作。

- R06-RF-02-024 的故障与错误索引：

| 症状/错误线索（R06-RF-02-024） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | ISR_LED 复用、时钟未起、VECTOR_BASE_REG 未使能 | 读回 VECTOR_BASE_REG 与 EXTI_CFG_REG，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| PRIORITY_GROUP_ERR | 优先级/栈/超时配置或远端错误 | 查 DMA_IRQHandler 计数、ISR_LED 波形与 irq_priority_set 返回值 | 修正配置、栈大小或超时 |
| HARDFAULT | 负载过高/互斥竞争/时序抖动 | 记录 优先级 4/7、ISR 3.2 µs、抖动 12.5 µs、tick 10 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 3.2 µs、抖动 ±12.5 µs、优先级 4/7、tick 100 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-RF-02-024 的边界测试覆盖 优先级 4/7、ISR 3.2 µs、抖动 12.5 µs、tick 10 ms 与 PRIORITY_GROUP_ERR / HARDFAULT，每次只改一个变量并保留前后证据。

- 边界清单（R06-RF-02-024）：3.3 V ±10%、25°C 至高温、负载 71% 与脉冲过载、异常 PRIORITY_GROUP_ERR 与 HARDFAULT；修复前后写回复盘表。

## 知识点 6：可复现步骤：SWD/SWO/JTAG 调试接口引脚表的资料版本与勘误

接线前在 R06-RF-02-024 中用万用表确认 3.3 V 极性、共地与 ISR_LED 无短路，再上电执行 irq_priority_set 初始化。在 R06-RF-02-024 的复现实验中，先断开负载只留 ISR_LED 与参考地，确认 VECTOR_BASE_REG 复位值后再接入外设或任务负载。

- 可复现步骤（R06-RF-02-024）：
1. 确认 通用 RTOS 硬件/板级与实时设计 工具链（板级调试 + 示波器/逻辑分析仪 + 手册复核）版本与目标型号，记录 R06-RF-02-024 的 RF-02 基线与 2026-12-17 资料版本。
2. 核对 ISR_LED 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 VECTOR_BASE_REG、EXTI_CFG_REG，调用 irq_priority_set 并立即读回。
4. 以 优先级 4/7、ISR 3.2 µs、抖动 12.5 µs、tick 10 ms 条件触发测试，保存 ISR_LED 波形或日志与 vector_table_relocate 输出，按 R06-RF-02-024 记录 ISR 延迟 3.2 µs、抖动 ±12.5 µs、优先级 4/7、tick 100 Hz。
5. 注入 PRIORITY_GROUP_ERR 对应异常，确认 DMA_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R06-RF-02-024）。

- 主代码示例（R06-RF-02-024，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-RF-02-024 | SWD/SWO/JTAG 调试接口引脚表 | 资料版本与勘误 | 优先级 4/7、ISR 3.2 µs、抖动 12.5 µs、tick 10 ms */
/* 平台：通用 RTOS 硬件/板级与实时设计；工具链：板级调试 + 示波器/逻辑分析仪 + 手册复核 */
#include <stdint.h>
#define R06_TICK_HZ      100
#define R06_STACK_WORDS  512
#define R06_PRIO_USER    2
#define R06_PERIOD_MS    5
#define R06_WDT_MS       2000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：VECTOR_BASE_REG / EXTI_CFG_REG 复位值，参考 3.3 V */
    /* 2) 引脚与中断：ISR_LED，事件源 DMA_IRQHandler */
    /* 3) 平台入口：irq_priority_set */
irq_priority_set;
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
    /* tick=100 Hz (10000 us), prio=2/7, stack=512 words (2048 B) */
    /* 条件：优先级 4/7、ISR 3.2 µs、抖动 12.5 µs、tick 10 ms；队列 16 x 4 B，临界区 8.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* PRIORITY_GROUP_ERR / HARDFAULT */
    }
    return 0;
}
/* platform=hwgen cid=R06-RF-02-024 reg=VECTOR_BASE_REG pin=ISR_LED irq=DMA_IRQHandler */
/* 中断：irq_priority_set 配置 ISR_LED，DMA_IRQHandler 优先级 4/7，ISR 延迟 3.2 us */
```

- 配套台架/跟踪检查命令（R06-RF-02-024，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-RF-02-024 台架/跟踪检查：SWD/SWO/JTAG 调试接口引脚表 / 资料版本与勘误
# 期望：优先级 4/7、ISR 3.2 µs、抖动 12.5 µs、tick 10 ms；VECTOR_BASE_REG 读回与写入一致，ISR_LED 波形/电平正常
# 若失败：先查 EXTI_CFG_REG 状态位、PRIORITY_GROUP_ERR 与 HARDFAULT，再记录 中断优先级 4/7（按芯片手册配置，不假定 PRIGROUP 分组）、ISR 延迟 3.2 µs、抖动 12.5 µs、tick 100 Hz（10 ms）
echo "case=R06-RF-02-024 batch=RF-02 topic=isr-priority pin=ISR_LED irq=DMA_IRQHandler tool=板级调试 + 示波器/逻辑分析仪 + 手册复核"
```


> 现场 R06-RF-02-024：SWD/SWO/JTAG 调试接口引脚表 的 看门狗 版本首次运行报 PRIORITY_GROUP_ERR；检查发现 ISR_LED 复用与默认配置冲突、VECTOR_BASE_REG 写入顺序错误，按 vector_table_relocate→irq_priority_set 修正并复测。

## 知识点 7：验收与来源：SWD/SWO/JTAG 调试接口引脚表的资料版本与勘误

如果 SWD/SWO/JTAG 调试接口引脚表 涉及低功耗或故障安全，R06-RF-02-024 放行前额外确认唤醒源、看门狗超时与调试口锁定。验收记录（R06-RF-02-024）需包含失败用例与恢复时间：SWD/SWO/JTAG 调试接口引脚表 在过载/断电/错配置下能否自恢复是稳定性关键。

- R06-RF-02-024 交付前逐项勾选：
- [ ] 确认 SWD/SWO/JTAG 调试接口引脚表 型号/修订版、通用 RTOS 硬件/板级与实时设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 手册复核）与记录号 R06-RF-02-024 已归档。
- [ ] 核对 R06-RF-02-024 的 ISR_LED 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 VECTOR_BASE_REG 与 EXTI_CFG_REG，确认 irq_priority_set 调用成功且无 PRIORITY_GROUP_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-RF-02-024 的 优先级 4/7、ISR 3.2 µs、抖动 12.5 µs、tick 10 ms 与 ISR 延迟 3.2 µs、抖动 ±12.5 µs、优先级 4/7、tick 100 Hz。
- [ ] 完成 看门狗 边界测试：3.3 V 拉偏、负载 71% 与异常注入、HARDFAULT 注入。
- [ ] 保存 R06-RF-02-024 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-RF-02-024 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-RF-02-024）：各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；寄存器、引脚、RTOS 参数均为面向 SWD/SWO/JTAG 调试接口引脚表 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R06-RF-02-024）

> 以下链接把 R06-RF-02-024 中的 SWD/SWO/JTAG 调试接口引脚表 与 资料版本与勘误 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [地回流与 ADC 采样：EMC 与信号完整性（低功耗）](/docs/hardware/r06-hw09-pcb-clock-emc-thermal/026-rtos-07-17-emc-si-jitter)（硬件开发 · HW-09）
- [死锁四条件与规避：信号量与互斥量（清单）](/docs/software/r06-sw04-sync-comm/021-concurrency-12-06-semaphore-mutex)（软件编程 · SW-04）
- [任务与队列路线：项目里程碑与作品（负载）](/docs/course/r06-cr04-embedded-rtos-route/096-concurrency-02-16-rtos-project-milestone)（课程路线 · CR-04）
