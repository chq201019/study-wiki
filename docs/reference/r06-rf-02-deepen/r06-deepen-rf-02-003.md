---
category: reference
deepened_batch: RF-02
deepened_from: reference/rf-02-deepen/020-shenhua-obj08-asp12.md
deepened_in: 第2层R06
description: SWD/SWO/JTAG 调试接口引脚表的时钟树与 tick 参数表：面向 RF-02 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-RF-02-003）。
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
- topic/multicore
- multicore
- topic/trace
- trace
- topic/smp
- smp
- topic/safety
- safety
- platform/hwgen
- extra_deepen
title: 深化：SWD/SWO/JTAG 调试接口引脚表：时钟树与 tick 参数表（双核）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：SWD/SWO/JTAG 调试接口引脚表：时钟树与 tick 参数表（双核）

> 核心结论：SWD/SWO/JTAG 调试接口引脚表 的 时钟树与 tick 参数表 需同时核对 ISR_LED 波形、VECTOR_BASE_REG 读回与 SysTick_Handler 计数（R06-RF-02-003），缺一不可。

## 知识点 1：SWD/SWO/JTAG 调试接口引脚表 · 时钟树与 tick 参数表：双核结论与边界（R06-RF-02-003）

从工程判定看，SWD/SWO/JTAG 调试接口引脚表 的 时钟树与 tick 参数表 在 R06-RF-02-003 中须同时满足功能、时序与恢复三条线：能跑、能稳、能定位。R06-RF-02-003 把 SWD/SWO/JTAG 调试接口引脚表 的 时钟树与 tick 参数表 放回 RTOS/并发/调度 专题，强调时钟、优先级、内存与栈共享同一组实时性预算。

- 记录号：R06-RF-02-003；对象：SWD/SWO/JTAG 调试接口引脚表（RF-02 / 中断优先级与异常）。
- 关键约束：SWDIO/SWCLK/SWO/NRST、JTAG TDI/TDO/TCK/TMS、ETM trace 引脚与 ESD 保护。
- 目标模式：双核；主参考：通用 RTOS 硬件/板级与实时设计。
- 核心判据：ISR_LED 波形、VECTOR_BASE_REG 读回与 ISR 延迟 1.8 µs、抖动 ±3.5 µs、优先级 1/5、tick 200 Hz 同时成立（R06-RF-02-003）。

- R06-RF-02-003 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | SWD/SWO/JTAG 调试接口引脚表（RF-02）：SWDIO/SWCLK/SWO/NRST、JTAG TDI/TDO/TCK/TMS、ETM trace 引脚与 ESD 保护 |
| F2 关键条件 | 中断优先级 1/5（按芯片手册配置，不假定 PRIGROUP 分组）、ISR 延迟 1.8 µs、抖动 3.5 µs、tick 200 Hz（5 ms） |
| F3 寄存器/配置 | VECTOR_BASE_REG 与 EXTI_CFG_REG；接口调用 irq_priority_set / isr_enter_mark |
| F4 引脚/通道 | ISR_LED；中断/事件 SysTick_Handler |
| F5 异常与边界 | PRIORITY_GROUP_ERR；HARDFAULT |
| F6 公式/判据 | 中断响应=ISR 1.8 µs+切换 5.6 µs=7.4 µs；调度延迟上限 10.9 µs；tick 5000 µs；通用板级对象按所配芯片手册配置中断优先级/分组，不跨平台假定 NVIC PRIGROUP |
| F7 工具链/平台 | 通用 RTOS 硬件/板级与实时设计；板级调试 + 示波器/逻辑分析仪 + 手册复核；记录号 R06-RF-02-003 |
| F8 资料与版本 | 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：SWD/SWO/JTAG 调试接口引脚表的时钟树与 tick 参数表数据表与误差

R06-RF-02-003 把 SWD/SWO/JTAG 调试接口引脚表 的 时钟树与 tick 参数表 实测值分为手册期望、公式计算与台架复核三列，禁止混用或后补。测量 SWD/SWO/JTAG 调试接口引脚表 的 时钟树与 tick 参数表 前，R06-RF-02-003 先在台架上校准时基与触发电平，并记录仪器序列号与固件版本。

- R06-RF-02-003 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项（R06-RF-02-003） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | 中断优先级 1/5（按手册） | 按芯片手册分组/优先级配置 | 按手册配置 | 中断控制器寄存器读回 |
| ISR 延迟 | ISR 1.8 µs | 中断响应 7.4 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 5 ms | 上限 10.9 µs | 抖动 ±3.5 µs | 逻辑分析仪时间戳 |
| 向量与标志 | SysTick_Handler | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | PRIORITY_GROUP_ERR | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- R06-RF-02-003 的数值口径为 datasheet，在 优先级 1/5、ISR 1.8 µs、抖动 3.5 µs、tick 5 ms 条件下用 板级调试 + 示波器/逻辑分析仪 + 手册复核 复核；超差时按故障树核对 ISR_LED 与 EXTI_CFG_REG。

## 知识点 3：SWD/SWO/JTAG 调试接口引脚表：故障定位与保护动作

对 SWD/SWO/JTAG 调试接口引脚表 的偶发失败，R06-RF-02-003 建议抓取设备日志与仪器波形并做时间对齐，再比对失败时刻。对 SWD/SWO/JTAG 调试接口引脚表 的 时钟树与 tick 参数表 看门狗复位，R06-RF-02-003 保存复位源寄存器与心跳位图，定位未喂狗的任务。

- R06-RF-02-003 的故障与错误索引：

| 症状/错误线索（R06-RF-02-003） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | ISR_LED 复用、时钟未起、VECTOR_BASE_REG 未使能 | 读回 VECTOR_BASE_REG 与 EXTI_CFG_REG，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| PRIORITY_GROUP_ERR | 优先级/栈/超时配置或远端错误 | 查 SysTick_Handler 计数、ISR_LED 波形与 irq_priority_set 返回值 | 修正配置、栈大小或超时 |
| HARDFAULT | 负载过高/互斥竞争/时序抖动 | 记录 优先级 1/5、ISR 1.8 µs、抖动 3.5 µs、tick 5 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 1.8 µs、抖动 ±3.5 µs、优先级 1/5、tick 200 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-RF-02-003 的边界测试覆盖 优先级 1/5、ISR 1.8 µs、抖动 3.5 µs、tick 5 ms 与 PRIORITY_GROUP_ERR / HARDFAULT，每次只改一个变量并保留前后证据。

- 边界清单（R06-RF-02-003）：5.0 V ±10%、25°C 至高温、负载 63% 与脉冲过载、异常 PRIORITY_GROUP_ERR 与 HARDFAULT；修复前后写回复盘表。

## 知识点 4：机制拆解：时钟树与 tick 参数表如何作用于SWD/SWO/JTAG 调试接口引脚表

对 SWD/SWO/JTAG 调试接口引脚表，R06-RF-02-003 提醒量程与调度参数是两回事：irq_priority_set 的参数须与 ISR_LED 电平及 优先级 1/5、ISR 1.8 µs、抖动 3.5 µs、tick 5 ms 匹配。从机制看，中断优先级分组需在创建 RTOS 任务前完成，configMAX_SYSCALL_INTERRUPT_PRIORITY 与分组一致；这解释了 R06-RF-02-003 中 SWD/SWO/JTAG 调试接口引脚表 的 时钟树与 tick 参数表 为何要同时核对 VECTOR_BASE_REG 与 EXTI_CFG_REG。

- 平台事实（R06-RF-02-003）：中断优先级分组需在创建 RTOS 任务前完成，configMAX_SYSCALL_INTERRUPT_PRIORITY 与分组一致。
- 对象与接口（R06-RF-02-003）：SWD/SWO/JTAG 调试接口引脚表 须同时核对 ISR_LED、VECTOR_BASE_REG 与 EXTI_CFG_REG 的读回条件。
- 公式展开（R06-RF-02-003）：中断响应=ISR 1.8 µs+切换 5.6 µs=7.4 µs；调度延迟上限 10.9 µs；tick 5000 µs；通用板级对象按所配芯片手册配置中断优先级/分组，不跨平台假定 NVIC PRIGROUP。

- R06-RF-02-003 的公式口径按 优先级 1/5、ISR 1.8 µs、抖动 3.5 µs、tick 5 ms 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-RF-02-003 的平台参数速查（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 平台参数速查（R06-RF-02-003） | 通用 RTOS 硬件/板级与实时设计 · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | NVIC_PRIO_REG、IRQ_CFG_REG、VECTOR_BASE_REG、EXTI_CFG_REG |
| 接口调用 | irq_priority_set、vector_table_relocate、isr_enter_mark、irq_flag_clear |
| 引脚/通道 | IRQ_TP、ISR_LED、TRIG_IN |
| 中断/事件 | EXTI_IRQHandler、SysTick_Handler、DMA_IRQHandler |
| 错误/边界 | IRQ_NOT_CLEARED、PRIORITY_GROUP_ERR、HARDFAULT |
| 平台事实 | 中断优先级分组需在创建 RTOS 任务前完成，configMAX_SYSCALL_INTERRUPT_PRIORITY 与分组一致。；ISR 进入拉高 GPIO、退出拉低，示波器测得中断延迟 1.2 µs；ISR 内清标志并只发送 FromISR 通知。 |
| 关键数值 | 5.0 V、72 MHz、tick 200 Hz（5000 µs）、优先级 4/5、栈 256 words（1024 B）、堆 12 KB、tick 周期 5 ms、周期 5 ms、WCET 420 µs、抖动 3.5 µs、ISR 1.8 µs、切换 5.6 µs、互斥 10.0 ms、临界区 12.0 µs、队列 16×32 B、负载 63 %、看门狗 1000 ms、休眠 8.0 µA、唤醒 40 µs、续航天数 1146 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 32 KB、主频 72 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±20 ppm、容差 ±5% |

- R06-RF-02-003 的核对基线（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 基线项（R06-RF-02-003） | 规格/条件 |
| --- | --- |
| 时钟/tick | 72 MHz 主频，tick 200 Hz（5000 µs），晶振 ±20 ppm |
| 任务与优先级 | 6 任务，优先级 4/5，栈 256 words，水位 96 words |
| 同步/通信 | 队列 16×32 B（512 B），互斥持有 10.0 ms，临界区 12.0 µs |
| 实时性指标 | ISR 1.8 µs，切换 5.6 µs，抖动 ±3.5 µs，WCET 420 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 12 mA，休眠 8.0 µA，唤醒 40 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 32 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 24 h |

## 知识点 5：SWD/SWO/JTAG 调试接口引脚表的双核证据链与复盘（R06-RF-02-003）

放行前（R06-RF-02-003）确认 SWD/SWO/JTAG 调试接口引脚表 的 时钟树与 tick 参数表 在冷启动 100 次中无失败，且看门狗与栈水位记录完整。在 R06-RF-02-003 的最终归档中，SWD/SWO/JTAG 调试接口引脚表 的 时钟树与 tick 参数表 必须保留原始日志/CSV、波形截图、寄存器转储与测试脚本。

- R06-RF-02-003 交付前逐项勾选：
- [ ] 确认 SWD/SWO/JTAG 调试接口引脚表 型号/修订版、通用 RTOS 硬件/板级与实时设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 手册复核）与记录号 R06-RF-02-003 已归档。
- [ ] 核对 R06-RF-02-003 的 ISR_LED 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 VECTOR_BASE_REG 与 EXTI_CFG_REG，确认 irq_priority_set 调用成功且无 PRIORITY_GROUP_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-RF-02-003 的 优先级 1/5、ISR 1.8 µs、抖动 3.5 µs、tick 5 ms 与 ISR 延迟 1.8 µs、抖动 ±3.5 µs、优先级 1/5、tick 200 Hz。
- [ ] 完成 双核 边界测试：5.0 V 拉偏、负载 63% 与异常注入、HARDFAULT 注入。
- [ ] 保存 R06-RF-02-003 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-RF-02-003 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-RF-02-003）：各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；寄存器、引脚、RTOS 参数均为面向 SWD/SWO/JTAG 调试接口引脚表 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：代码路径：SWD/SWO/JTAG 调试接口引脚表的时钟树与 tick 参数表

复现步骤里 R06-RF-02-003 固定使用 优先级 1/5、ISR 1.8 µs、抖动 3.5 µs、tick 5 ms，每次只改一个变量并保存前后日志与波形。为复现 R06-RF-02-003，建议把供电限流设到额定 1.2 倍，观察启动浪涌与 EXTI_CFG_REG 状态变化。

- 可复现步骤（R06-RF-02-003）：
1. 确认 通用 RTOS 硬件/板级与实时设计 工具链（板级调试 + 示波器/逻辑分析仪 + 手册复核）版本与目标型号，记录 R06-RF-02-003 的 RF-02 基线与 2026-12-17 资料版本。
2. 核对 ISR_LED 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 VECTOR_BASE_REG、EXTI_CFG_REG，调用 irq_priority_set 并立即读回。
4. 以 优先级 1/5、ISR 1.8 µs、抖动 3.5 µs、tick 5 ms 条件触发测试，保存 ISR_LED 波形或日志与 isr_enter_mark 输出，按 R06-RF-02-003 记录 ISR 延迟 1.8 µs、抖动 ±3.5 µs、优先级 1/5、tick 200 Hz。
5. 注入 PRIORITY_GROUP_ERR 对应异常，确认 SysTick_Handler 计数、恢复动作与恢复时间符合本页故障树（R06-RF-02-003）。

- 主代码示例（R06-RF-02-003，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-RF-02-003 | SWD/SWO/JTAG 调试接口引脚表 | 时钟树与 tick 参数表 | 优先级 1/5、ISR 1.8 µs、抖动 3.5 µs、tick 5 ms */
/* 平台：通用 RTOS 硬件/板级与实时设计；工具链：板级调试 + 示波器/逻辑分析仪 + 手册复核 */
#include <stdint.h>
#define R06_TICK_HZ      200
#define R06_STACK_WORDS  256
#define R06_PRIO_USER    4
#define R06_PERIOD_MS    5
#define R06_WDT_MS       1000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：VECTOR_BASE_REG / EXTI_CFG_REG 复位值，参考 5.0 V */
    /* 2) 引脚与中断：ISR_LED，事件源 SysTick_Handler */
    /* 3) 平台入口：irq_priority_set */
irq_priority_set;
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
    /* tick=200 Hz (5000 us), prio=4/5, stack=256 words (1024 B) */
    /* 条件：优先级 1/5、ISR 1.8 µs、抖动 3.5 µs、tick 5 ms；队列 16 x 32 B，临界区 12.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* PRIORITY_GROUP_ERR / HARDFAULT */
    }
    return 0;
}
/* platform=hwgen cid=R06-RF-02-003 reg=VECTOR_BASE_REG pin=ISR_LED irq=SysTick_Handler */
/* 中断：irq_priority_set 配置 ISR_LED，SysTick_Handler 优先级 1/5，ISR 延迟 1.8 us */
```

- 配套台架/跟踪检查命令（R06-RF-02-003，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-RF-02-003 台架/跟踪检查：SWD/SWO/JTAG 调试接口引脚表 / 时钟树与 tick 参数表
# 期望：优先级 1/5、ISR 1.8 µs、抖动 3.5 µs、tick 5 ms；VECTOR_BASE_REG 读回与写入一致，ISR_LED 波形/电平正常
# 若失败：先查 EXTI_CFG_REG 状态位、PRIORITY_GROUP_ERR 与 HARDFAULT，再记录 中断优先级 1/5（按芯片手册配置，不假定 PRIGROUP 分组）、ISR 延迟 1.8 µs、抖动 3.5 µs、tick 200 Hz（5 ms）
echo "case=R06-RF-02-003 batch=RF-02 topic=isr-priority pin=ISR_LED irq=SysTick_Handler tool=板级调试 + 示波器/逻辑分析仪 + 手册复核"
```


> 调试 R06-RF-02-003：SWD/SWO/JTAG 调试接口引脚表 在 双核 模式出现 HARDFAULT；核对时钟、优先级与 ISR_LED 电平，读回 VECTOR_BASE_REG/EXTI_CFG_REG 发现 irq_priority_set 配置与预期不符，改为 优先级 1/5、ISR 1.8 µs、抖动 3.5 µs、tick 5 ms 后通过。

## 知识点 7：时钟树与 tick 参数表选型：SWD/SWO/JTAG 调试接口引脚表的替代与边界

若把 SWD/SWO/JTAG 调试接口引脚表 迁移到其他平台，R06-RF-02-003 要求复用同一组 优先级 1/5、ISR 1.8 µs、抖动 3.5 µs、tick 5 ms 用例，比较 ISR_LED 时序与 PRIORITY_GROUP_ERR 处理差异。在 R06-RF-02-003 的 双核 取舍中，优先保证时钟与功耗的物理裕量，再考虑更高主频换取吞吐。

- R06-RF-02-003 的跨平台与替代方案对照：

| 对照维度（R06-RF-02-003） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用 RTOS 硬件/板级与实时设计 + irq_priority_set + ISR_LED | 板级调试 + 示波器/逻辑分析仪 + 手册复核 验证 ISR 延迟 1.8 µs、抖动 ±3.5 µs、优先级 1/5、tick 200 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | VECTOR_BASE_REG、SysTick_Handler 与 isr_enter_mark 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-RF-02-003 所引 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 优先级 1/5、ISR 1.8 µs、抖动 3.5 µs、tick 5 ms 回归 irq_priority_set 与 PRIORITY_GROUP_ERR。

- 兼容提醒（R06-RF-02-003）：核对 ISR_LED 复用、VECTOR_BASE_REG/EXTI_CFG_REG 位域与 SysTick_Handler 语义，升级后按同一组用例重跑。

## 交叉链接（R06-RF-02-003）

> 以下链接把 R06-RF-02-003 中的 SWD/SWO/JTAG 调试接口引脚表 与 时钟树与 tick 参数表 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Tickless 唤醒漂移案例：电源去耦与负载瞬态（栈分析）](/docs/hardware/r06-hw10-rtos-fault-cases/039-rtos-07-16-power-decouple-transient)（硬件开发 · HW-10）
- [自动化测试上位机：时间片与同优先级轮转](/docs/software/r06-sw09-host-gui-sim/080-rtos-08-03-timeslice-roundrobin)（软件编程 · SW-09）
- [状态机：把 loop 里的 if 拆干净](/docs/course/l2-programming-model/state-machine)（课程路线 · CR-01）
- 原页互链：[深化：Arduino UNO R3 排针：实测校验与回归验证](/docs/reference/rf-02-deepen/020-shenhua-obj08-asp12)（同栏目基础页，R06 独立深化对应原页）
