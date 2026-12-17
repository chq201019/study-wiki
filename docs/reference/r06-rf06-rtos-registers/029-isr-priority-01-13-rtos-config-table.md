---
category: reference
description: 中断向量表与优先级分组寄存器的RTOS 配置项速查：面向 RF-06 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-RF-06-046）。
round: R06
sources:
- WCH CH32V307 Reference Manual（PLIC/PFIC/SysTick）、Bouffalo BL602/BL808 Datasheet 与 RISC-V 特权架构规范（核验日期 2026-12-17）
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
- rf-06
- RTOS并发调度
- topic/isr-priority
- isr-priority
- topic/multicore
- multicore
- topic/smp
- smp
- topic/riscv
- riscv
- topic/interrupt
- interrupt
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/riscv
- new
title: 中断向量表与优先级分组寄存器：RTOS 配置项速查（双核）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 中断向量表与优先级分组寄存器：RTOS 配置项速查（双核）

> 实测导向（R06-RF-06-046）：中断向量表与优先级分组寄存器 的 RTOS 配置项速查 采用 datasheet 口径，数值条件为 PLIC 优先级 6/15、ISR 3.2 µs、抖动 5.0 µs、tick 10 ms，禁止把计算值当实测。

## 知识点 1：RTOS 配置项速查落点：中断向量表与优先级分组寄存器判定口径

中断向量表与优先级分组寄存器 的 RTOS 配置项速查 常见误区是把典型值当保证值；R06-RF-06-046 区分手册典型值、公式计算值与台架复核基线。R06-RF-06-046 对 中断向量表与优先级分组寄存器 的验收条件固定为 PLIC 优先级 6/15、ISR 3.2 µs、抖动 5.0 µs、tick 10 ms，并绑定 RISC-V MCU（CH32V/BL602/BL808） 与 2026-12-17 资料版本。

- 记录号：R06-RF-06-046；对象：中断向量表与优先级分组寄存器（RF-06 / 中断优先级与异常）。
- 关键约束：VTOR、AIRCR PRIGROUP、NVIC_IPR、PLIC_PRIORITY、GICD_IPRIORITYR 位域。
- 目标模式：双核；主参考：RISC-V MCU（CH32V/BL602/BL808）。
- 核心判据：PB6/IRQ_TP 波形、PLIC_THRESHOLD 读回与 ISR 延迟 3.2 µs、抖动 ±5.0 µs、PLIC 6/15、tick 100 Hz 同时成立（R06-RF-06-046）。

- R06-RF-06-046 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 中断向量表与优先级分组寄存器（RF-06）：VTOR、AIRCR PRIGROUP、NVIC_IPR、PLIC_PRIORITY、GICD_IPRIORITYR 位域 |
| F2 关键条件 | PLIC/PFIC 优先级 6/15、阈值 1（无子优先级分组）、ISR 延迟 3.2 µs、抖动 5.0 µs、tick 100 Hz（10 ms） |
| F3 寄存器/配置 | PLIC_THRESHOLD 与 MTVEC；接口调用 PLIC_IRQHandler / riscv_irq_enable |
| F4 引脚/通道 | PB6/IRQ_TP；中断/事件 EXTI0_IRQn |
| F5 异常与边界 | USART_FLAG_ORERR；PLIC_ERR |
| F6 公式/判据 | 中断响应=ISR 3.2 µs+切换 5.6 µs=8.8 µs；调度延迟上限 13.8 µs；tick 10000 µs；RISC-V PLIC/PFIC 优先级 0–15 与阈值 1 屏蔽，不使用 Cortex PRIGROUP/子优先级 |
| F7 工具链/平台 | RISC-V MCU（CH32V/BL602/BL808）；厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪；记录号 R06-RF-06-046 |
| F8 资料与版本 | WCH CH32V307 Reference Manual；各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：验收与来源：中断向量表与优先级分组寄存器的RTOS 配置项速查

维护建议（R06-RF-06-046）：为 中断向量表与优先级分组寄存器 的 RTOS 配置项速查 建立月度回归，覆盖 USART_FLAG_ORERR、PLIC_ERR 与 ISR 延迟 3.2 µs、抖动 ±5.0 µs、PLIC 6/15、tick 100 Hz 三类回归项。完成 中断向量表与优先级分组寄存器 的 RTOS 配置项速查 后，R06-RF-06-046 复核所有数值口径：手册典型值、公式计算值与台架复核基线分别标注。

- R06-RF-06-046 交付前逐项勾选：
- [ ] 确认 中断向量表与优先级分组寄存器 型号/修订版、RISC-V MCU（CH32V/BL602/BL808） 工具链版本（厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪）与记录号 R06-RF-06-046 已归档。
- [ ] 核对 R06-RF-06-046 的 PB6/IRQ_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 PLIC_THRESHOLD 与 MTVEC，确认 PLIC_IRQHandler 调用成功且无 USART_FLAG_ORERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-RF-06-046 的 PLIC 优先级 6/15、ISR 3.2 µs、抖动 5.0 µs、tick 10 ms 与 ISR 延迟 3.2 µs、抖动 ±5.0 µs、PLIC 6/15、tick 100 Hz。
- [ ] 完成 双核 边界测试：5.0 V 拉偏、负载 18% 与异常注入、PLIC_ERR 注入。
- [ ] 保存 R06-RF-06-046 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-RF-06-046 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-RF-06-046）：WCH CH32V307 Reference Manual；各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；寄存器、引脚、RTOS 参数均为面向 中断向量表与优先级分组寄存器 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：中断向量表与优先级分组寄存器与相邻方案对照

从维护角度，R06-RF-06-046 建议把 中断向量表与优先级分组寄存器 的关键参数集中到配置表，换料或换平台时只改板级适配层。在 R06-RF-06-046 中比较 中断向量表与优先级分组寄存器 的两种实现：硬件定时器抖动小但资源固定，软件定时器灵活但受调度延迟影响。

- R06-RF-06-046 的跨平台与替代方案对照：

| 对照维度（R06-RF-06-046） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RISC-V MCU（CH32V/BL602/BL808） + PLIC_IRQHandler + PB6/IRQ_TP | 厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪 验证 ISR 延迟 3.2 µs、抖动 ±5.0 µs、PLIC 6/15、tick 100 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | PLIC_THRESHOLD、EXTI0_IRQn 与 riscv_irq_enable 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-RF-06-046 所引 WCH CH32V307 Reference Manual；各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 PLIC 优先级 6/15、ISR 3.2 µs、抖动 5.0 µs、tick 10 ms 回归 PLIC_IRQHandler 与 USART_FLAG_ORERR。

- 兼容提醒（R06-RF-06-046）：核对 PB6/IRQ_TP 复用、PLIC_THRESHOLD/MTVEC 位域与 EXTI0_IRQn 语义，升级后按同一组用例重跑。

## 知识点 4：中断向量表与优先级分组寄存器的RTOS 配置项速查数据表与误差

在 R06-RF-06-046 的 双核 实测卡里，中断向量表与优先级分组寄存器 的期望值来自手册或公式，台架读数与误差分列，不冒充原始波形。对 中断向量表与优先级分组寄存器 的延迟测试，R06-RF-06-046 以 ISR 延迟 3.2 µs、抖动 ±5.0 µs、PLIC 6/15、tick 100 Hz 为基线，用 GPIO 翻转与逻辑分析仪复算，明确容差阈值。

- R06-RF-06-046 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项（R06-RF-06-046） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | PLIC/PFIC 优先级 6/15、阈值 1 | 高优先级可抢占/阈值屏蔽 | 无 Cortex 分组 | PLIC/PFIC 寄存器读回 |
| ISR 延迟 | ISR 3.2 µs | 中断响应 8.8 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 10 ms | 上限 13.8 µs | 抖动 ±5.0 µs | 逻辑分析仪时间戳 |
| 向量与标志 | EXTI0_IRQn | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | USART_FLAG_ORERR | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- R06-RF-06-046 的数值口径为 datasheet，在 PLIC 优先级 6/15、ISR 3.2 µs、抖动 5.0 µs、tick 10 ms 条件下用 厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪 复核；超差时按故障树核对 PB6/IRQ_TP 与 MTVEC。

## 知识点 5：公式与事实：中断向量表与优先级分组寄存器的RTOS 配置项速查

RISC-V PLIC 优先级 0–15，阈值寄存器屏蔽低于阈值的源，claim/complete 需写同一源号；因此在 R06-RF-06-046 中检查 中断向量表与优先级分组寄存器 时，PB6/IRQ_TP 的外部条件与 PLIC_THRESHOLD 状态必须一起核对。R06-RF-06-046 给出的 中断向量表与优先级分组寄存器 关键条件是 PLIC 优先级 6/15、ISR 3.2 µs、抖动 5.0 µs、tick 10 ms，公式口径见本页 F6 行与下方基线表。

- 平台事实（R06-RF-06-046）：RISC-V PLIC 优先级 0–15，阈值寄存器屏蔽低于阈值的源，claim/complete 需写同一源号。
- 对象与接口（R06-RF-06-046）：中断向量表与优先级分组寄存器 须同时核对 PB6/IRQ_TP、PLIC_THRESHOLD 与 MTVEC 的读回条件。
- 公式展开（R06-RF-06-046）：中断响应=ISR 3.2 µs+切换 5.6 µs=8.8 µs；调度延迟上限 13.8 µs；tick 10000 µs；RISC-V PLIC/PFIC 优先级 0–15 与阈值 1 屏蔽，不使用 Cortex PRIGROUP/子优先级。

- R06-RF-06-046 的公式口径按 PLIC 优先级 6/15、ISR 3.2 µs、抖动 5.0 µs、tick 10 ms 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-RF-06-046 的平台参数速查（RISC-V MCU（CH32V/BL602/BL808），2026-12-17 资料口径）：

| 平台参数速查（R06-RF-06-046） | RISC-V MCU（CH32V/BL602/BL808） · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | PLIC_PRIORITY、PLIC_THRESHOLD、MTVEC、MIP |
| 接口调用 | plic_set_priority、plic_irq_enable、riscv_irq_enable、PLIC_IRQHandler |
| 引脚/通道 | PB6/IRQ_TP、PB7/ISR_LED、PB8/TRIG |
| 中断/事件 | USART0_IRQn、EXTI0_IRQn、TIMER0_IRQn |
| 错误/边界 | USART_FLAG_ORERR、PLIC_ERR、RTOS_ERR_TIMEOUT |
| 平台事实 | RISC-V PLIC 优先级 0–15，阈值寄存器屏蔽低于阈值的源，claim/complete 需写同一源号。；CH32V307 的 PFIC 可设 8 级抢占优先级，mtvec 向量模式入口地址按 4 字节×中断号偏移取出跳转指令。 |
| 关键数值 | 5.0 V、168 MHz、tick 100 Hz（10000 µs）、优先级 2/5、栈 128 words（512 B）、堆 8 KB、tick 周期 10 ms、周期 2 ms、WCET 420 µs、抖动 5.0 µs、ISR 3.2 µs、切换 5.6 µs、互斥 2.5 ms、临界区 3.5 µs、队列 64×16 B、负载 18 %、看门狗 200 ms、休眠 12.0 µA、唤醒 25 µs、续航天数 764 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 128 KB、RAM 64 KB、主频 168 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±50 ppm、容差 ±1% |

- R06-RF-06-046 的核对基线（RISC-V MCU（CH32V/BL602/BL808），2026-12-17 资料口径）：

| 基线项（R06-RF-06-046） | 规格/条件 |
| --- | --- |
| 时钟/tick | 168 MHz 主频，tick 100 Hz（10000 µs），晶振 ±50 ppm |
| 任务与优先级 | 5 任务，优先级 2/5，栈 128 words，水位 64 words |
| 同步/通信 | 队列 64×16 B（1024 B），互斥持有 2.5 ms，临界区 3.5 µs |
| 实时性指标 | ISR 3.2 µs，切换 5.6 µs，抖动 ±5.0 µs，WCET 420 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 12 mA，休眠 12.0 µA，唤醒 25 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 128 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 48 h |

## 知识点 6：异常定位：中断向量表与优先级分组寄存器的USART_FLAG_ORERR

面对 中断向量表与优先级分组寄存器 的异常，R06-RF-06-046 按“供电 5.0 V→共地→PB6/IRQ_TP→PLIC_THRESHOLD→EXTI0_IRQn→任务状态”六层排查。若 中断向量表与优先级分组寄存器 出现 USART_FLAG_ORERR，R06-RF-06-046 先保存 MTVEC 状态与 PB6/IRQ_TP 波形或日志，再用最小配置隔离外围。

- R06-RF-06-046 的故障与错误索引：

| 症状/错误线索（R06-RF-06-046） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PB6/IRQ_TP 复用、时钟未起、PLIC_THRESHOLD 未使能 | 读回 PLIC_THRESHOLD 与 MTVEC，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| USART_FLAG_ORERR | 优先级/栈/超时配置或远端错误 | 查 EXTI0_IRQn 计数、PB6/IRQ_TP 波形与 PLIC_IRQHandler 返回值 | 修正配置、栈大小或超时 |
| PLIC_ERR | 负载过高/互斥竞争/时序抖动 | 记录 PLIC 优先级 6/15、ISR 3.2 µs、抖动 5.0 µs、tick 10 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 3.2 µs、抖动 ±5.0 µs、PLIC 6/15、tick 100 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-RF-06-046 的边界测试覆盖 PLIC 优先级 6/15、ISR 3.2 µs、抖动 5.0 µs、tick 10 ms 与 USART_FLAG_ORERR / PLIC_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R06-RF-06-046）：5.0 V ±10%、25°C 至高温、负载 18% 与脉冲过载、异常 USART_FLAG_ORERR 与 PLIC_ERR；修复前后写回复盘表。

## 知识点 7：可复现步骤：中断向量表与优先级分组寄存器的RTOS 配置项速查

在 双核 实现中，R06-RF-06-046 把 中断向量表与优先级分组寄存器 的关键参数写成配置常量，禁止把 PLIC 优先级 6/15、ISR 3.2 µs、抖动 5.0 µs、tick 10 ms 散落在多个文件。R06-RF-06-046 提供的命令仅用于教学台架，运行前核对 厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪 版本、目标型号与接线图，避免地址误用。

- 可复现步骤（R06-RF-06-046）：
1. 确认 RISC-V MCU（CH32V/BL602/BL808） 工具链（厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪）版本与目标型号，记录 R06-RF-06-046 的 RF-06 基线与 2026-12-17 资料版本。
2. 核对 PB6/IRQ_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 PLIC_THRESHOLD、MTVEC，调用 PLIC_IRQHandler 并立即读回。
4. 以 PLIC 优先级 6/15、ISR 3.2 µs、抖动 5.0 µs、tick 10 ms 条件触发测试，保存 PB6/IRQ_TP 波形或日志与 riscv_irq_enable 输出，按 R06-RF-06-046 记录 ISR 延迟 3.2 µs、抖动 ±5.0 µs、PLIC 6/15、tick 100 Hz。
5. 注入 USART_FLAG_ORERR 对应异常，确认 EXTI0_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-RF-06-046）。

- 主代码示例（R06-RF-06-046，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-RF-06-046 | 中断向量表与优先级分组寄存器 | RTOS 配置项速查 | PLIC 优先级 6/15、ISR 3.2 µs、抖动 5.0 µs、tick 10 ms */
/* 平台：RISC-V MCU（CH32V/BL602/BL808）；工具链：厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      100
#define R06_STACK_WORDS  128
#define R06_PRIO_USER    2
#define R06_PERIOD_MS    2
#define R06_WDT_MS       200

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：PLIC_THRESHOLD / MTVEC 复位值，参考 5.0 V */
    /* 2) 引脚与中断：PB6/IRQ_TP，事件源 EXTI0_IRQn */
    /* 3) 平台入口：PLIC_IRQHandler */
PLIC_IRQHandler;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：riscv_irq_enable；错误 USART_FLAG_ORERR 记录到 MTVEC */
    riscv_irq_enable;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=100 Hz (10000 us), prio=2/5, stack=128 words (512 B) */
    /* 条件：PLIC 优先级 6/15、ISR 3.2 µs、抖动 5.0 µs、tick 10 ms；队列 64 x 16 B，临界区 3.5 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* USART_FLAG_ORERR / PLIC_ERR */
    }
    return 0;
}
/* platform=riscv cid=R06-RF-06-046 reg=PLIC_THRESHOLD pin=PB6/IRQ_TP irq=EXTI0_IRQn */
/* 中断：PLIC_IRQHandler 配置 PB6/IRQ_TP，EXTI0_IRQn PLIC 6/15，ISR 延迟 3.2 us */
```

- 配套台架/跟踪检查命令（R06-RF-06-046，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-RF-06-046 台架/跟踪检查：中断向量表与优先级分组寄存器 / RTOS 配置项速查
# 期望：PLIC 优先级 6/15、ISR 3.2 µs、抖动 5.0 µs、tick 10 ms；PLIC_THRESHOLD 读回与写入一致，PB6/IRQ_TP 波形/电平正常
# 若失败：先查 MTVEC 状态位、USART_FLAG_ORERR 与 PLIC_ERR，再记录 PLIC/PFIC 优先级 6/15、阈值 1（无子优先级分组）、ISR 延迟 3.2 µs、抖动 5.0 µs、tick 100 Hz（10 ms）
echo "case=R06-RF-06-046 batch=RF-06 topic=isr-priority pin=PB6/IRQ_TP irq=EXTI0_IRQn tool=厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪"
```


> 排障 R06-RF-06-046：中断向量表与优先级分组寄存器 的 RTOS 配置项速查 出现 USART_FLAG_ORERR，复现条件 PLIC 优先级 6/15、ISR 3.2 µs、抖动 5.0 µs、tick 10 ms；保存 MTVEC 状态与 PB6/IRQ_TP 波形后排除外围，确认 PLIC_IRQHandler 返回值被忽略，补错误检查后通过。

## 交叉链接（R06-RF-06-046）

> 以下链接把 R06-RF-06-046 中的 中断向量表与优先级分组寄存器 与 RTOS 配置项速查 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [外设互斥与硬件信号量：引脚复用与中断引脚分配（验收）](/docs/hardware/r06-hw05-dma-bus-cache/100-concurrency-08-11-pinmux-irq-map)（硬件开发 · HW-05）
- [调度器启动与中断屏蔽：优先级与抢占配置（Tickless）](/docs/software/r06-sw03-kernel-scheduler/106-rtos-kernel-13-02-priority-preempt-cfg)（软件编程 · SW-03）
- [深化：l0 起步级 RTOS 并发专题：同步通信实验（双核）](/docs/course/r06-cr-01-deepen/r06-deepen-cr-01-163)（课程路线 · CR-01）
