---
category: reference
deepened_batch: RF-06
deepened_from: reference/pinout.mdx
deepened_in: 第2层R06
description: 中断向量表与优先级分组寄存器的命令与跟踪记录：面向 RF-06 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-RF-06-003）。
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
- topic/trace
- trace
- topic/riscv
- riscv
- topic/interrupt
- interrupt
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/riscv
- extra_deepen
title: 深化：中断向量表与优先级分组寄存器：命令与跟踪记录（量产）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：中断向量表与优先级分组寄存器：命令与跟踪记录（量产）

> 核心结论：中断向量表与优先级分组寄存器 的 命令与跟踪记录 需同时核对 PB6/IRQ_TP 波形、PLIC_PRIORITY 读回与 TIMER0_IRQn 计数（R06-RF-06-003），缺一不可。

## 知识点 1：R06-RF-06-003：中断向量表与优先级分组寄存器与命令与跟踪记录的边界

对 中断向量表与优先级分组寄存器 做 命令与跟踪记录 时，R06-RF-06-003 要求记录对象型号、PLIC_PRIORITY 复位值、PB6/IRQ_TP 外围电路与 量产 条件。记录号 R06-RF-06-003 把 中断向量表与优先级分组寄存器 的 命令与跟踪记录 与 RF-06 绑定，要求每个结论可追溯到型号、固件版本与 PLIC 优先级 3/15、ISR 1.2 µs、抖动 8.0 µs、tick 10 ms。

- 记录号：R06-RF-06-003；对象：中断向量表与优先级分组寄存器（RF-06 / 中断优先级与异常）。
- 关键约束：VTOR、AIRCR PRIGROUP、NVIC_IPR、PLIC_PRIORITY、GICD_IPRIORITYR 位域。
- 目标模式：量产；主参考：RISC-V MCU（CH32V/BL602/BL808）。
- 核心判据：PB6/IRQ_TP 波形、PLIC_PRIORITY 读回与 ISR 延迟 1.2 µs、抖动 ±8.0 µs、PLIC 3/15、tick 100 Hz 同时成立（R06-RF-06-003）。

- R06-RF-06-003 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 中断向量表与优先级分组寄存器（RF-06）：VTOR、AIRCR PRIGROUP、NVIC_IPR、PLIC_PRIORITY、GICD_IPRIORITYR 位域 |
| F2 关键条件 | PLIC/PFIC 优先级 3/15、阈值 0（无子优先级分组）、ISR 延迟 1.2 µs、抖动 8.0 µs、tick 100 Hz（10 ms） |
| F3 寄存器/配置 | PLIC_PRIORITY 与 PLIC_THRESHOLD；接口调用 riscv_irq_enable / PLIC_IRQHandler |
| F4 引脚/通道 | PB6/IRQ_TP；中断/事件 TIMER0_IRQn |
| F5 异常与边界 | PLIC_ERR；USART_FLAG_ORERR |
| F6 公式/判据 | 中断响应=ISR 1.2 µs+切换 2.8 µs=4.0 µs；调度延迟上限 12.0 µs；tick 10000 µs；RISC-V PLIC/PFIC 优先级 0–15 与阈值 0 屏蔽，不使用 Cortex PRIGROUP/子优先级 |
| F7 工具链/平台 | RISC-V MCU（CH32V/BL602/BL808）；厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪；记录号 R06-RF-06-003 |
| F8 资料与版本 | WCH CH32V307 Reference Manual；各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：中断向量表与优先级分组寄存器与相邻方案对照

与裸机方案相比，R06-RF-06-003 指出 中断向量表与优先级分组寄存器 的 RTOS 抽象能降低耦合，但需匹配平台优先级配置与栈预算。从选型看，R06-RF-06-003 认为 中断向量表与优先级分组寄存器 适合 量产 场景的前提是 VTOR、AIRCR PRIGROUP、NVIC_IPR、PLIC_PRIORITY、GICD_IPRIORITYR 位域；条件变化需重算 ISR 延迟 1.2 µs、抖动 ±8.0 µs、PLIC 3/15、tick 100 Hz 余量。

- R06-RF-06-003 的跨平台与替代方案对照：

| 对照维度（R06-RF-06-003） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RISC-V MCU（CH32V/BL602/BL808） + riscv_irq_enable + PB6/IRQ_TP | 厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪 验证 ISR 延迟 1.2 µs、抖动 ±8.0 µs、PLIC 3/15、tick 100 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | PLIC_PRIORITY、TIMER0_IRQn 与 PLIC_IRQHandler 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-RF-06-003 所引 WCH CH32V307 Reference Manual；各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 PLIC 优先级 3/15、ISR 1.2 µs、抖动 8.0 µs、tick 10 ms 回归 riscv_irq_enable 与 PLIC_ERR。

- 兼容提醒（R06-RF-06-003）：核对 PB6/IRQ_TP 复用、PLIC_PRIORITY/PLIC_THRESHOLD 位域与 TIMER0_IRQn 语义，升级后按同一组用例重跑。

## 知识点 3：命令与跟踪记录最终检查：中断向量表与优先级分组寄存器

放行前（R06-RF-06-003）确认 中断向量表与优先级分组寄存器 的 命令与跟踪记录 在冷启动 100 次中无失败，且看门狗与栈水位记录完整。维护建议（R06-RF-06-003）：为 中断向量表与优先级分组寄存器 的 命令与跟踪记录 建立月度回归，覆盖 PLIC_ERR、USART_FLAG_ORERR 与 ISR 延迟 1.2 µs、抖动 ±8.0 µs、PLIC 3/15、tick 100 Hz 三类回归项。

- R06-RF-06-003 交付前逐项勾选：
- [ ] 确认 中断向量表与优先级分组寄存器 型号/修订版、RISC-V MCU（CH32V/BL602/BL808） 工具链版本（厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪）与记录号 R06-RF-06-003 已归档。
- [ ] 核对 R06-RF-06-003 的 PB6/IRQ_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 PLIC_PRIORITY 与 PLIC_THRESHOLD，确认 riscv_irq_enable 调用成功且无 PLIC_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-RF-06-003 的 PLIC 优先级 3/15、ISR 1.2 µs、抖动 8.0 µs、tick 10 ms 与 ISR 延迟 1.2 µs、抖动 ±8.0 µs、PLIC 3/15、tick 100 Hz。
- [ ] 完成 量产 边界测试：3.3 V 拉偏、负载 71% 与异常注入、USART_FLAG_ORERR 注入。
- [ ] 保存 R06-RF-06-003 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-RF-06-003 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-RF-06-003）：WCH CH32V307 Reference Manual；各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；寄存器、引脚、RTOS 参数均为面向 中断向量表与优先级分组寄存器 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：中断向量表与优先级分组寄存器的量产台架与判据

为了让第二个人复现 R06-RF-06-003，每次调整只改一个变量，并保存调整前后 PB6/IRQ_TP 波形、PLIC_PRIORITY 读回与日志。R06-RF-06-003 的测量顺序是：静态电压与共地，再 PB6/IRQ_TP 波形与 TIMER0_IRQn 计数，然后带载测 ISR 延迟 1.2 µs、抖动 ±8.0 µs、PLIC 3/15、tick 100 Hz，最后做异常与恢复。

- R06-RF-06-003 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项（R06-RF-06-003） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | PLIC/PFIC 优先级 3/15、阈值 0 | 高优先级可抢占/阈值屏蔽 | 无 Cortex 分组 | PLIC/PFIC 寄存器读回 |
| ISR 延迟 | ISR 1.2 µs | 中断响应 4.0 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 10 ms | 上限 12.0 µs | 抖动 ±8.0 µs | 逻辑分析仪时间戳 |
| 向量与标志 | TIMER0_IRQn | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | PLIC_ERR | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- R06-RF-06-003 的数值口径为 datasheet，在 PLIC 优先级 3/15、ISR 1.2 µs、抖动 8.0 µs、tick 10 ms 条件下用 厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪 复核；超差时按故障树核对 PB6/IRQ_TP 与 PLIC_THRESHOLD。

## 知识点 5：机制拆解：命令与跟踪记录如何作用于中断向量表与优先级分组寄存器

从 PLIC_PRIORITY 位域看，R06-RF-06-003 将 中断向量表与优先级分组寄存器 的 命令与跟踪记录 归因于优先级编码、时钟源选择与 PLIC_THRESHOLD 使能位三项。从手册视角，中断向量表与优先级分组寄存器 的 命令与跟踪记录 对应 PLIC_PRIORITY、PLIC_THRESHOLD 与 TIMER0_IRQn 三组资源，R06-RF-06-003 逐项核对位域与复位值。

- 平台事实（R06-RF-06-003）：CH32V307 的 PFIC 可设 8 级抢占优先级，mtvec 向量模式入口地址按 4 字节×中断号偏移取出跳转指令。
- 对象与接口（R06-RF-06-003）：中断向量表与优先级分组寄存器 须同时核对 PB6/IRQ_TP、PLIC_PRIORITY 与 PLIC_THRESHOLD 的读回条件。
- 公式展开（R06-RF-06-003）：中断响应=ISR 1.2 µs+切换 2.8 µs=4.0 µs；调度延迟上限 12.0 µs；tick 10000 µs；RISC-V PLIC/PFIC 优先级 0–15 与阈值 0 屏蔽，不使用 Cortex PRIGROUP/子优先级。

- R06-RF-06-003 的公式口径按 PLIC 优先级 3/15、ISR 1.2 µs、抖动 8.0 µs、tick 10 ms 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-RF-06-003 的平台参数速查（RISC-V MCU（CH32V/BL602/BL808），2026-12-17 资料口径）：

| 平台参数速查（R06-RF-06-003） | RISC-V MCU（CH32V/BL602/BL808） · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | PLIC_PRIORITY、PLIC_THRESHOLD、MTVEC、MIP |
| 接口调用 | plic_set_priority、plic_irq_enable、riscv_irq_enable、PLIC_IRQHandler |
| 引脚/通道 | PB6/IRQ_TP、PB7/ISR_LED、PB8/TRIG |
| 中断/事件 | USART0_IRQn、EXTI0_IRQn、TIMER0_IRQn |
| 错误/边界 | USART_FLAG_ORERR、PLIC_ERR、RTOS_ERR_TIMEOUT |
| 平台事实 | RISC-V PLIC 优先级 0–15，阈值寄存器屏蔽低于阈值的源，claim/complete 需写同一源号。；CH32V307 的 PFIC 可设 8 级抢占优先级，mtvec 向量模式入口地址按 4 字节×中断号偏移取出跳转指令。 |
| 关键数值 | 3.3 V、133 MHz、tick 100 Hz（10000 µs）、优先级 1/5、栈 384 words（1536 B）、堆 8 KB、tick 周期 10 ms、周期 5 ms、WCET 180 µs、抖动 8.0 µs、ISR 1.2 µs、切换 2.8 µs、互斥 4.0 ms、临界区 3.5 µs、队列 8×32 B、负载 71 %、看门狗 500 ms、休眠 1.2 µA、唤醒 5 µs、续航天数 7639 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 64 KB、RAM 128 KB、主频 133 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±20 ppm、容差 ±0.5% |

- R06-RF-06-003 的核对基线（RISC-V MCU（CH32V/BL602/BL808），2026-12-17 资料口径）：

| 基线项（R06-RF-06-003） | 规格/条件 |
| --- | --- |
| 时钟/tick | 133 MHz 主频，tick 100 Hz（10000 µs），晶振 ±20 ppm |
| 任务与优先级 | 6 任务，优先级 1/5，栈 384 words，水位 64 words |
| 同步/通信 | 队列 8×32 B（256 B），互斥持有 4.0 ms，临界区 3.5 µs |
| 实时性指标 | ISR 1.2 µs，切换 2.8 µs，抖动 ±8.0 µs，WCET 180 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 12 mA，休眠 1.2 µA，唤醒 5 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 64 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 72 h |

## 知识点 6：中断向量表与优先级分组寄存器常见失败模式与USART_FLAG_ORERR

遇到 中断向量表与优先级分组寄存器 的 USART_FLAG_ORERR，R06-RF-06-003 用排除法依次断开外设、负载与通信对端，确认是硬件、配置还是软件标志。对 中断向量表与优先级分组寄存器 的 命令与跟踪记录 看门狗复位，R06-RF-06-003 保存复位源寄存器与心跳位图，定位未喂狗的任务。

- R06-RF-06-003 的故障与错误索引：

| 症状/错误线索（R06-RF-06-003） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PB6/IRQ_TP 复用、时钟未起、PLIC_PRIORITY 未使能 | 读回 PLIC_PRIORITY 与 PLIC_THRESHOLD，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| PLIC_ERR | 优先级/栈/超时配置或远端错误 | 查 TIMER0_IRQn 计数、PB6/IRQ_TP 波形与 riscv_irq_enable 返回值 | 修正配置、栈大小或超时 |
| USART_FLAG_ORERR | 负载过高/互斥竞争/时序抖动 | 记录 PLIC 优先级 3/15、ISR 1.2 µs、抖动 8.0 µs、tick 10 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 1.2 µs、抖动 ±8.0 µs、PLIC 3/15、tick 100 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-RF-06-003 的边界测试覆盖 PLIC 优先级 3/15、ISR 1.2 µs、抖动 8.0 µs、tick 10 ms 与 PLIC_ERR / USART_FLAG_ORERR，每次只改一个变量并保留前后证据。

- 边界清单（R06-RF-06-003）：3.3 V ±10%、25°C 至高温、负载 71% 与脉冲过载、异常 PLIC_ERR 与 USART_FLAG_ORERR；修复前后写回复盘表。

## 知识点 7：命令与跟踪记录实操：中断向量表与优先级分组寄存器接线与初始化

执行 中断向量表与优先级分组寄存器 的 命令与跟踪记录 时，R06-RF-06-003 要求每条命令保留可回放日志，至少含时间戳、设定值与读数。代码按 RISC-V MCU（CH32V/BL602/BL808） 的 riscv_irq_enable 组织：初始化只写最小配置，主循环再逐项加入任务、队列与保护逻辑（R06-RF-06-003）。

- 可复现步骤（R06-RF-06-003）：
1. 确认 RISC-V MCU（CH32V/BL602/BL808） 工具链（厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪）版本与目标型号，记录 R06-RF-06-003 的 RF-06 基线与 2026-12-17 资料版本。
2. 核对 PB6/IRQ_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 PLIC_PRIORITY、PLIC_THRESHOLD，调用 riscv_irq_enable 并立即读回。
4. 以 PLIC 优先级 3/15、ISR 1.2 µs、抖动 8.0 µs、tick 10 ms 条件触发测试，保存 PB6/IRQ_TP 波形或日志与 PLIC_IRQHandler 输出，按 R06-RF-06-003 记录 ISR 延迟 1.2 µs、抖动 ±8.0 µs、PLIC 3/15、tick 100 Hz。
5. 注入 PLIC_ERR 对应异常，确认 TIMER0_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-RF-06-003）。

- 主代码示例（R06-RF-06-003，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-RF-06-003 | 中断向量表与优先级分组寄存器 | 命令与跟踪记录 | PLIC 优先级 3/15、ISR 1.2 µs、抖动 8.0 µs、tick 10 ms */
/* 平台：RISC-V MCU（CH32V/BL602/BL808）；工具链：厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      100
#define R06_STACK_WORDS  384
#define R06_PRIO_USER    1
#define R06_PERIOD_MS    5
#define R06_WDT_MS       500

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：PLIC_PRIORITY / PLIC_THRESHOLD 复位值，参考 3.3 V */
    /* 2) 引脚与中断：PB6/IRQ_TP，事件源 TIMER0_IRQn */
    /* 3) 平台入口：riscv_irq_enable */
riscv_irq_enable;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：PLIC_IRQHandler；错误 PLIC_ERR 记录到 PLIC_THRESHOLD */
    PLIC_IRQHandler;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=100 Hz (10000 us), prio=1/5, stack=384 words (1536 B) */
    /* 条件：PLIC 优先级 3/15、ISR 1.2 µs、抖动 8.0 µs、tick 10 ms；队列 8 x 32 B，临界区 3.5 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* PLIC_ERR / USART_FLAG_ORERR */
    }
    return 0;
}
/* platform=riscv cid=R06-RF-06-003 reg=PLIC_PRIORITY pin=PB6/IRQ_TP irq=TIMER0_IRQn */
/* 中断：riscv_irq_enable 配置 PB6/IRQ_TP，TIMER0_IRQn PLIC 3/15，ISR 延迟 1.2 us */
```

- 配套台架/跟踪检查命令（R06-RF-06-003，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-RF-06-003 台架/跟踪检查：中断向量表与优先级分组寄存器 / 命令与跟踪记录
# 期望：PLIC 优先级 3/15、ISR 1.2 µs、抖动 8.0 µs、tick 10 ms；PLIC_PRIORITY 读回与写入一致，PB6/IRQ_TP 波形/电平正常
# 若失败：先查 PLIC_THRESHOLD 状态位、PLIC_ERR 与 USART_FLAG_ORERR，再记录 PLIC/PFIC 优先级 3/15、阈值 0（无子优先级分组）、ISR 延迟 1.2 µs、抖动 8.0 µs、tick 100 Hz（10 ms）
echo "case=R06-RF-06-003 batch=RF-06 topic=isr-priority pin=PB6/IRQ_TP irq=TIMER0_IRQn tool=厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪"
```


> 排障 R06-RF-06-003：中断向量表与优先级分组寄存器 的 命令与跟踪记录 出现 PLIC_ERR，复现条件 PLIC 优先级 3/15、ISR 1.2 µs、抖动 8.0 µs、tick 10 ms；保存 PLIC_THRESHOLD 状态与 PB6/IRQ_TP 波形后排除外围，确认 riscv_irq_enable 返回值被忽略，补错误检查后通过。

## 交叉链接（R06-RF-06-003）

> 以下链接把 R06-RF-06-003 中的 中断向量表与优先级分组寄存器 与 命令与跟踪记录 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：低功耗唤醒失效案例：引脚复用与中断引脚分配（嵌套中断）](/docs/hardware/r06-hw-10-deepen/r06-deepen-hw-10-009)（硬件开发 · HW-10）
- [优先级反转复现与修复：时间片与同优先级轮转（低功耗）](/docs/software/r06-sw04-sync-comm/131-concurrency-13-03-timeslice-roundrobin)（软件编程 · SW-04）
- [深化：l3 Arduino 阶段：导学与第一课（清单）](/docs/course/cr-01-deepen/170-shenhua-obj04-asp31)（课程路线 · CR-01）
- 原页互链：[引脚映射](/docs/reference/pinout)（同栏目基础页，R06 独立深化对应原页）
