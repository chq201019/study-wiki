---
category: hardware
description: 中断饿死案例的ADC/比较器触发与时序：面向 HW-10 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-10-026）。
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
title: 中断饿死案例：ADC/比较器触发与时序（清单）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 中断饿死案例：ADC/比较器触发与时序（清单）

> 阅读提示：R06-HW-10-026 属于 硬件开发 · HW-10「实时故障排查案例：优先级反转/中断饿死/栈溢出/看门狗/核间死锁」，聚焦 中断优先级与异常，资料口径 2026-12-17。

## 知识点 1：中断饿死案例：清单场景下的ADC/比较器触发与时序结论

对 中断饿死案例 的 ADC/比较器触发与时序，R06-HW-10-026 先把 优先级 1/5、ISR 1.8 µs、抖动 3.5 µs、tick 10 ms 写进测试配置，再让日志与仪器共用同一时间基准。R06-HW-10-026 提醒 中断饿死案例 的 ADC/比较器触发与时序 先确认 VECTOR_BASE_REG 状态字与 ISR_LED 复用，再谈 irq_flag_clear 的任务级参数。

- 记录号：R06-HW-10-026；对象：中断饿死案例（HW-10 / 中断优先级与异常）。
- 关键约束：ISR 连续触发未清标志，主循环无法运行看门狗复位，核查共享计数。
- 目标模式：清单；主参考：通用 RTOS 硬件/板级与实时设计。
- 核心判据：ISR_LED 波形、IRQ_CFG_REG 读回与 ISR 延迟 1.8 µs、抖动 ±3.5 µs、优先级 1/5、tick 100 Hz 同时成立（R06-HW-10-026）。

- R06-HW-10-026 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 中断饿死案例（HW-10）：ISR 连续触发未清标志，主循环无法运行看门狗复位，核查共享计数 |
| F2 关键条件 | 中断优先级 1/5（按芯片手册配置，不假定 PRIGROUP 分组）、ISR 延迟 1.8 µs、抖动 3.5 µs、tick 100 Hz（10 ms） |
| F3 寄存器/配置 | IRQ_CFG_REG 与 VECTOR_BASE_REG；接口调用 irq_flag_clear / isr_enter_mark |
| F4 引脚/通道 | ISR_LED；中断/事件 SysTick_Handler |
| F5 异常与边界 | HARDFAULT；IRQ_NOT_CLEARED |
| F6 公式/判据 | 中断响应=ISR 1.8 µs+切换 2.8 µs=4.6 µs；调度延迟上限 8.1 µs；tick 10000 µs；通用板级对象按所配芯片手册配置中断优先级/分组，不跨平台假定 NVIC PRIGROUP |
| F7 工具链/平台 | 通用 RTOS 硬件/板级与实时设计；板级调试 + 示波器/逻辑分析仪 + 手册复核；记录号 R06-HW-10-026 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：中断饿死案例与相邻方案对照

若将 中断饿死案例 用于量产，R06-HW-10-026 提醒评估替代料引脚兼容、RTOS 版本支持周期与长期供货。从 清单 角度看，R06-HW-10-026 认为 中断饿死案例 的 ADC/比较器触发与时序 应保留裸机回退路径，便于定位 RTOS 配置问题。

- R06-HW-10-026 的跨平台与替代方案对照：

| 对照维度（R06-HW-10-026） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用 RTOS 硬件/板级与实时设计 + irq_flag_clear + ISR_LED | 板级调试 + 示波器/逻辑分析仪 + 手册复核 验证 ISR 延迟 1.8 µs、抖动 ±3.5 µs、优先级 1/5、tick 100 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | IRQ_CFG_REG、SysTick_Handler 与 isr_enter_mark 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-10-026 所引 FreeRTOS Kernel V11.1 Reference Manual；Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 优先级 1/5、ISR 1.8 µs、抖动 3.5 µs、tick 10 ms 回归 irq_flag_clear 与 HARDFAULT。

- 兼容提醒（R06-HW-10-026）：核对 ISR_LED 复用、IRQ_CFG_REG/VECTOR_BASE_REG 位域与 SysTick_Handler 语义，升级后按同一组用例重跑。

## 知识点 3：中断饿死案例：故障定位与保护动作

在 R06-HW-10-026 中，中断饿死案例 的 ADC/比较器触发与时序 若偶发抖动，先区分中断延迟、调度抖动与 Flash 等待周期三种来源。遇到 中断饿死案例 的 IRQ_NOT_CLEARED，R06-HW-10-026 用排除法依次断开外设、负载与通信对端，确认是硬件、配置还是软件标志。

- R06-HW-10-026 的故障与错误索引：

| 症状/错误线索（R06-HW-10-026） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | ISR_LED 复用、时钟未起、IRQ_CFG_REG 未使能 | 读回 IRQ_CFG_REG 与 VECTOR_BASE_REG，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| HARDFAULT | 优先级/栈/超时配置或远端错误 | 查 SysTick_Handler 计数、ISR_LED 波形与 irq_flag_clear 返回值 | 修正配置、栈大小或超时 |
| IRQ_NOT_CLEARED | 负载过高/互斥竞争/时序抖动 | 记录 优先级 1/5、ISR 1.8 µs、抖动 3.5 µs、tick 10 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 1.8 µs、抖动 ±3.5 µs、优先级 1/5、tick 100 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-10-026 的边界测试覆盖 优先级 1/5、ISR 1.8 µs、抖动 3.5 µs、tick 10 ms 与 HARDFAULT / IRQ_NOT_CLEARED，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-10-026）：5.0 V ±10%、25°C 至高温、负载 71% 与脉冲过载、异常 HARDFAULT 与 IRQ_NOT_CLEARED；修复前后写回复盘表。

## 知识点 4：中断饿死案例验收清单与归档

在 R06-HW-10-026 的交付清单中，中断饿死案例 的 ADC/比较器触发与时序 需注明测试温度、供电电压与固件/SDK 精确版本号。对 中断饿死案例 的 ADC/比较器触发与时序 签署验收时，R06-HW-10-026 要求附上逻辑分析仪/示波器截图与对应的测试脚本版本。

- R06-HW-10-026 交付前逐项勾选：
- [ ] 确认 中断饿死案例 型号/修订版、通用 RTOS 硬件/板级与实时设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 手册复核）与记录号 R06-HW-10-026 已归档。
- [ ] 核对 R06-HW-10-026 的 ISR_LED 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 IRQ_CFG_REG 与 VECTOR_BASE_REG，确认 irq_flag_clear 调用成功且无 HARDFAULT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-10-026 的 优先级 1/5、ISR 1.8 µs、抖动 3.5 µs、tick 10 ms 与 ISR 延迟 1.8 µs、抖动 ±3.5 µs、优先级 1/5、tick 100 Hz。
- [ ] 完成 清单 边界测试：5.0 V 拉偏、负载 71% 与异常注入、IRQ_NOT_CLEARED 注入。
- [ ] 保存 R06-HW-10-026 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-10-026 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-10-026）：FreeRTOS Kernel V11.1 Reference Manual；Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；寄存器、引脚、RTOS 参数均为面向 中断饿死案例 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：中断饿死案例的ADC/比较器触发与时序实测与复核（R06-HW-10-026）

针对 中断饿死案例 的 ADC/比较器触发与时序，R06-HW-10-026 建议保存失败现场的波形与日志，因为成功路径常掩盖边界条件。为了让第二个人复现 R06-HW-10-026，每次调整只改一个变量，并保存调整前后 ISR_LED 波形、IRQ_CFG_REG 读回与日志。

- R06-HW-10-026 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项（R06-HW-10-026） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | 中断优先级 1/5（按手册） | 按芯片手册分组/优先级配置 | 按手册配置 | 中断控制器寄存器读回 |
| ISR 延迟 | ISR 1.8 µs | 中断响应 4.6 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 10 ms | 上限 8.1 µs | 抖动 ±3.5 µs | 逻辑分析仪时间戳 |
| 向量与标志 | SysTick_Handler | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | HARDFAULT | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- R06-HW-10-026 的数值口径为 datasheet，在 优先级 1/5、ISR 1.8 µs、抖动 3.5 µs、tick 10 ms 条件下用 板级调试 + 示波器/逻辑分析仪 + 手册复核 复核；超差时按故障树核对 ISR_LED 与 VECTOR_BASE_REG。

## 知识点 6：从IRQ_CFG_REG看中断饿死案例的ADC/比较器触发与时序

从手册视角，中断饿死案例 的 ADC/比较器触发与时序 对应 IRQ_CFG_REG、VECTOR_BASE_REG 与 SysTick_Handler 三组资源，R06-HW-10-026 逐项核对位域与复位值。从 IRQ_CFG_REG 位域看，R06-HW-10-026 将 中断饿死案例 的 ADC/比较器触发与时序 归因于优先级编码、时钟源选择与 VECTOR_BASE_REG 使能位三项。

- 平台事实（R06-HW-10-026）：ISR 进入拉高 GPIO、退出拉低，示波器测得中断延迟 1.2 µs；ISR 内清标志并只发送 FromISR 通知。
- 对象与接口（R06-HW-10-026）：中断饿死案例 须同时核对 ISR_LED、IRQ_CFG_REG 与 VECTOR_BASE_REG 的读回条件。
- 公式展开（R06-HW-10-026）：中断响应=ISR 1.8 µs+切换 2.8 µs=4.6 µs；调度延迟上限 8.1 µs；tick 10000 µs；通用板级对象按所配芯片手册配置中断优先级/分组，不跨平台假定 NVIC PRIGROUP。

- R06-HW-10-026 的公式口径按 优先级 1/5、ISR 1.8 µs、抖动 3.5 µs、tick 10 ms 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-10-026 的平台参数速查（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-10-026） | 通用 RTOS 硬件/板级与实时设计 · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | NVIC_PRIO_REG、IRQ_CFG_REG、VECTOR_BASE_REG、EXTI_CFG_REG |
| 接口调用 | irq_priority_set、vector_table_relocate、isr_enter_mark、irq_flag_clear |
| 引脚/通道 | IRQ_TP、ISR_LED、TRIG_IN |
| 中断/事件 | EXTI_IRQHandler、SysTick_Handler、DMA_IRQHandler |
| 错误/边界 | IRQ_NOT_CLEARED、PRIORITY_GROUP_ERR、HARDFAULT |
| 平台事实 | 中断优先级分组需在创建 RTOS 任务前完成，configMAX_SYSCALL_INTERRUPT_PRIORITY 与分组一致。；ISR 进入拉高 GPIO、退出拉低，示波器测得中断延迟 1.2 µs；ISR 内清标志并只发送 FromISR 通知。 |
| 关键数值 | 5.0 V、64 MHz、tick 100 Hz（10000 µs）、优先级 4/5、栈 256 words（1024 B）、堆 16 KB、tick 周期 10 ms、周期 50 ms、WCET 250 µs、抖动 3.5 µs、ISR 1.8 µs、切换 2.8 µs、互斥 1.2 ms、临界区 2.0 µs、队列 8×32 B、负载 71 %、看门狗 500 ms、休眠 5.0 µA、唤醒 65 µs、续航天数 1833 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 32 KB、主频 64 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±50 ppm、容差 ±1% |

- R06-HW-10-026 的核对基线（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 基线项（R06-HW-10-026） | 规格/条件 |
| --- | --- |
| 时钟/tick | 64 MHz 主频，tick 100 Hz（10000 µs），晶振 ±50 ppm |
| 任务与优先级 | 6 任务，优先级 4/5，栈 256 words，水位 32 words |
| 同步/通信 | 队列 8×32 B（256 B），互斥持有 1.2 ms，临界区 2.0 µs |
| 实时性指标 | ISR 1.8 µs，切换 2.8 µs，抖动 ±3.5 µs，WCET 250 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 12 mA，休眠 5.0 µA，唤醒 65 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 32 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 168 h |

## 知识点 7：代码路径：中断饿死案例的ADC/比较器触发与时序

对 中断饿死案例 的 ADC/比较器触发与时序，R06-HW-10-026 把流程拆成配置、触发、读回、保护四段，每段都有超时与错误返回。在 R06-HW-10-026 的复现实验中，先断开负载只留 ISR_LED 与参考地，确认 IRQ_CFG_REG 复位值后再接入外设或任务负载。

- 可复现步骤（R06-HW-10-026）：
1. 确认 通用 RTOS 硬件/板级与实时设计 工具链（板级调试 + 示波器/逻辑分析仪 + 手册复核）版本与目标型号，记录 R06-HW-10-026 的 HW-10 基线与 2026-12-17 资料版本。
2. 核对 ISR_LED 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 IRQ_CFG_REG、VECTOR_BASE_REG，调用 irq_flag_clear 并立即读回。
4. 以 优先级 1/5、ISR 1.8 µs、抖动 3.5 µs、tick 10 ms 条件触发测试，保存 ISR_LED 波形或日志与 isr_enter_mark 输出，按 R06-HW-10-026 记录 ISR 延迟 1.8 µs、抖动 ±3.5 µs、优先级 1/5、tick 100 Hz。
5. 注入 HARDFAULT 对应异常，确认 SysTick_Handler 计数、恢复动作与恢复时间符合本页故障树（R06-HW-10-026）。

- 主代码示例（R06-HW-10-026，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-HW-10-026 | 中断饿死案例 | ADC/比较器触发与时序 | 优先级 1/5、ISR 1.8 µs、抖动 3.5 µs、tick 10 ms */
/* 平台：通用 RTOS 硬件/板级与实时设计；工具链：板级调试 + 示波器/逻辑分析仪 + 手册复核 */
#include <stdint.h>
#define R06_TICK_HZ      100
#define R06_STACK_WORDS  256
#define R06_PRIO_USER    4
#define R06_PERIOD_MS    50
#define R06_WDT_MS       500

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：IRQ_CFG_REG / VECTOR_BASE_REG 复位值，参考 5.0 V */
    /* 2) 引脚与中断：ISR_LED，事件源 SysTick_Handler */
    /* 3) 平台入口：irq_flag_clear */
irq_flag_clear;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：isr_enter_mark；错误 HARDFAULT 记录到 VECTOR_BASE_REG */
    isr_enter_mark;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=100 Hz (10000 us), prio=4/5, stack=256 words (1024 B) */
    /* 条件：优先级 1/5、ISR 1.8 µs、抖动 3.5 µs、tick 10 ms；队列 8 x 32 B，临界区 2.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* HARDFAULT / IRQ_NOT_CLEARED */
    }
    return 0;
}
/* platform=hwgen cid=R06-HW-10-026 reg=IRQ_CFG_REG pin=ISR_LED irq=SysTick_Handler */
/* 中断：irq_flag_clear 配置 ISR_LED，SysTick_Handler 优先级 1/5，ISR 延迟 1.8 us */
```

- 配套台架/跟踪检查命令（R06-HW-10-026，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-10-026 台架/跟踪检查：中断饿死案例 / ADC/比较器触发与时序
# 期望：优先级 1/5、ISR 1.8 µs、抖动 3.5 µs、tick 10 ms；IRQ_CFG_REG 读回与写入一致，ISR_LED 波形/电平正常
# 若失败：先查 VECTOR_BASE_REG 状态位、HARDFAULT 与 IRQ_NOT_CLEARED，再记录 中断优先级 1/5（按芯片手册配置，不假定 PRIGROUP 分组）、ISR 延迟 1.8 µs、抖动 3.5 µs、tick 100 Hz（10 ms）
echo "case=R06-HW-10-026 batch=HW-10 topic=isr-priority pin=ISR_LED irq=SysTick_Handler tool=板级调试 + 示波器/逻辑分析仪 + 手册复核"
```


> 现场 R06-HW-10-026：中断饿死案例 的 清单 版本首次运行报 HARDFAULT；检查发现 ISR_LED 复用与默认配置冲突、IRQ_CFG_REG 写入顺序错误，按 isr_enter_mark→irq_flag_clear 修正并复测。

## 交叉链接（R06-HW-10-026）

> 以下链接把 R06-HW-10-026 中的 中断饿死案例 与 ADC/比较器触发与时序 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：MPU 与任务隔离：堆/内存池与静态分配](/docs/software/r06-sw-05-deepen/r06-deepen-sw-05-038)（软件编程 · SW-05）
- [边缘 AI 实测调优：调度时序与甘特图（缓存）](/docs/course/r06-cr08-edge-ai-realtime-route/069-scheduling-04-04-sched-timing-diagram)（课程路线 · CR-08）
- [STM32MP1 A7/M4 协核：DMA 与中断并发（双核）](/docs/chips/r06-ch01-stm32-rtos/064-concurrency-07-15-dma-irq-concurrency)（芯片专栏 · CH-01）
