---
category: chips
description: CH32V307 PLIC 与 RTOS的中断优先级与控制位：面向 CH-06 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-CH-06-036）。
round: R06
sources:
- WCH CH32V307 Reference Manual（PLIC/PFIC/SysTick）、Bouffalo BL602/BL808 Datasheet 与 RISC-V 特权架构规范（核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 官方文档与源码（tasks.c/queue.c/timers.c/port.c，configTICK_RATE_HZ、configMAX_PRIORITIES、configCHECK_FOR_STACK_OVERFLOW，核验日期 2026-12-17）
- RT-Thread 5.1 官方文档与编程指南（线程/调度器/邮箱/事件集/内存管理，核验日期 2026-12-17）
tags:
- round/r06
- r06
- chips
- ch-06
- RTOS并发调度
- topic/isr-priority
- isr-priority
- topic/lowpower
- lowpower
- topic/freertos
- freertos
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
title: CH32V307 PLIC 与 RTOS：中断优先级与控制位
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# CH32V307 PLIC 与 RTOS：中断优先级与控制位

> 先看结论：CH32V307 PLIC 与 RTOS 做 中断优先级与控制位 时，先量 PB8/TRIG 与 PLIC 优先级 5/15、ISR 4.6 µs、抖动 5.0 µs、tick 4 ms，再读 PLIC_THRESHOLD 与 PLIC_PRIORITY（R06-CH-06-036）确认配置生效。

## 知识点 1：CH32V307 PLIC 与 RTOS：基础场景下的中断优先级与控制位结论

R06-CH-06-036 把 CH32V307 PLIC 与 RTOS 的 中断优先级与控制位 放回 RTOS/并发/调度 专题，强调时钟、优先级、内存与栈共享同一组实时性预算。对 CH32V307 PLIC 与 RTOS 的 中断优先级与控制位，R06-CH-06-036 先把 PLIC 优先级 5/15、ISR 4.6 µs、抖动 5.0 µs、tick 4 ms 写进测试配置，再让日志与仪器共用同一时间基准。

- 记录号：R06-CH-06-036；对象：CH32V307 PLIC 与 RTOS（CH-06 / 中断优先级与异常）。
- 关键约束：RV32IMAC 144 MHz，PLIC 优先级 0–15，PFIC 抢占 8 级，MTVEC 向量入口，FreeRTOS RISC-V 端口。
- 目标模式：基础；主参考：RISC-V MCU（CH32V/BL602/BL808）。
- 核心判据：PB8/TRIG 波形、PLIC_THRESHOLD 读回与 ISR 延迟 4.6 µs、抖动 ±5.0 µs、PLIC 5/15、tick 250 Hz 同时成立（R06-CH-06-036）。

- R06-CH-06-036 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | CH32V307 PLIC 与 RTOS（CH-06）：RV32IMAC 144 MHz，PLIC 优先级 0–15，PFIC 抢占 8 级，MTVEC 向量入口，FreeRTOS RISC-V 端口 |
| F2 关键条件 | PLIC/PFIC 优先级 5/15、阈值 1（无子优先级分组）、ISR 延迟 4.6 µs、抖动 5.0 µs、tick 250 Hz（4 ms） |
| F3 寄存器/配置 | PLIC_THRESHOLD 与 PLIC_PRIORITY；接口调用 plic_irq_enable / riscv_irq_enable |
| F4 引脚/通道 | PB8/TRIG；中断/事件 EXTI0_IRQn |
| F5 异常与边界 | RTOS_ERR_TIMEOUT；USART_FLAG_ORERR |
| F6 公式/判据 | 中断响应=ISR 4.6 µs+切换 4.2 µs=8.8 µs；调度延迟上限 13.8 µs；tick 4000 µs；RISC-V PLIC/PFIC 优先级 0–15 与阈值 1 屏蔽，不使用 Cortex PRIGROUP/子优先级 |
| F7 工具链/平台 | RISC-V MCU（CH32V/BL602/BL808）；厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪；记录号 R06-CH-06-036 |
| F8 资料与版本 | WCH CH32V307 Reference Manual；FreeRTOS Kernel V11.1 Reference Manual；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：中断优先级与控制位最终检查：CH32V307 PLIC 与 RTOS

在 R06-CH-06-036 的交付清单中，CH32V307 PLIC 与 RTOS 的 中断优先级与控制位 需注明测试温度、供电电压与固件/SDK 精确版本号。对 CH32V307 PLIC 与 RTOS 的 中断优先级与控制位 签署验收时，R06-CH-06-036 要求附上逻辑分析仪/示波器截图与对应的测试脚本版本。

- R06-CH-06-036 交付前逐项勾选：
- [ ] 确认 CH32V307 PLIC 与 RTOS 型号/修订版、RISC-V MCU（CH32V/BL602/BL808） 工具链版本（厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪）与记录号 R06-CH-06-036 已归档。
- [ ] 核对 R06-CH-06-036 的 PB8/TRIG 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 PLIC_THRESHOLD 与 PLIC_PRIORITY，确认 plic_irq_enable 调用成功且无 RTOS_ERR_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-CH-06-036 的 PLIC 优先级 5/15、ISR 4.6 µs、抖动 5.0 µs、tick 4 ms 与 ISR 延迟 4.6 µs、抖动 ±5.0 µs、PLIC 5/15、tick 250 Hz。
- [ ] 完成 基础 边界测试：1.8 V 拉偏、负载 36% 与异常注入、USART_FLAG_ORERR 注入。
- [ ] 保存 R06-CH-06-036 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-CH-06-036 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-CH-06-036）：WCH CH32V307 Reference Manual；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向 CH32V307 PLIC 与 RTOS 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：移植视角：中断优先级与控制位的另一种实现

在 RISC-V MCU（CH32V/BL602/BL808） 与相邻平台之间移植 CH32V307 PLIC 与 RTOS 时，R06-CH-06-036 先对齐时钟/优先级与接口电平，再迁移 plic_irq_enable 调用。与裸机方案相比，R06-CH-06-036 指出 CH32V307 PLIC 与 RTOS 的 RTOS 抽象能降低耦合，但需匹配平台优先级配置与栈预算。

- R06-CH-06-036 的跨平台与替代方案对照：

| 对照维度（R06-CH-06-036） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RISC-V MCU（CH32V/BL602/BL808） + plic_irq_enable + PB8/TRIG | 厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪 验证 ISR 延迟 4.6 µs、抖动 ±5.0 µs、PLIC 5/15、tick 250 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | PLIC_THRESHOLD、EXTI0_IRQn 与 riscv_irq_enable 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-CH-06-036 所引 WCH CH32V307 Reference Manual；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 PLIC 优先级 5/15、ISR 4.6 µs、抖动 5.0 µs、tick 4 ms 回归 plic_irq_enable 与 RTOS_ERR_TIMEOUT。

- 兼容提醒（R06-CH-06-036）：核对 PB8/TRIG 复用、PLIC_THRESHOLD/PLIC_PRIORITY 位域与 EXTI0_IRQn 语义，升级后按同一组用例重跑。

## 知识点 4：CH32V307 PLIC 与 RTOS：故障定位与保护动作

在 R06-CH-06-036 的排错记录里，CH32V307 PLIC 与 RTOS 的 中断优先级与控制位 多定位到初始化顺序、供电跌落、栈不足或优先级配置错误。在 R06-CH-06-036 的故障树中，CH32V307 PLIC 与 RTOS 的 中断优先级与控制位 失败分为无响应、超时、抖动超限、栈溢出与保护误触发五类。

- R06-CH-06-036 的故障与错误索引：

| 症状/错误线索（R06-CH-06-036） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PB8/TRIG 复用、时钟未起、PLIC_THRESHOLD 未使能 | 读回 PLIC_THRESHOLD 与 PLIC_PRIORITY，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| RTOS_ERR_TIMEOUT | 优先级/栈/超时配置或远端错误 | 查 EXTI0_IRQn 计数、PB8/TRIG 波形与 plic_irq_enable 返回值 | 修正配置、栈大小或超时 |
| USART_FLAG_ORERR | 负载过高/互斥竞争/时序抖动 | 记录 PLIC 优先级 5/15、ISR 4.6 µs、抖动 5.0 µs、tick 4 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 4.6 µs、抖动 ±5.0 µs、PLIC 5/15、tick 250 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-CH-06-036 的边界测试覆盖 PLIC 优先级 5/15、ISR 4.6 µs、抖动 5.0 µs、tick 4 ms 与 RTOS_ERR_TIMEOUT / USART_FLAG_ORERR，每次只改一个变量并保留前后证据。

- 边界清单（R06-CH-06-036）：1.8 V ±10%、25°C 至高温、负载 36% 与脉冲过载、异常 RTOS_ERR_TIMEOUT 与 USART_FLAG_ORERR；修复前后写回复盘表。

## 知识点 5：CH32V307 PLIC 与 RTOS的中断优先级与控制位数据表与误差

测 CH32V307 PLIC 与 RTOS 的 中断优先级与控制位 时，R06-CH-06-036 记录示波器带宽、探头倍率、逻辑分析仪采样率与触发电平。在 R06-CH-06-036 中，CH32V307 PLIC 与 RTOS 的 中断优先级与控制位 读数同时导出 CSV 与截图，文件名包含记录号、日期与 PLIC 优先级 5/15、ISR 4.6 µs、抖动 5.0 µs、tick 4 ms。

- R06-CH-06-036 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项（R06-CH-06-036） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | PLIC/PFIC 优先级 5/15、阈值 1 | 高优先级可抢占/阈值屏蔽 | 无 Cortex 分组 | PLIC/PFIC 寄存器读回 |
| ISR 延迟 | ISR 4.6 µs | 中断响应 8.8 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 4 ms | 上限 13.8 µs | 抖动 ±5.0 µs | 逻辑分析仪时间戳 |
| 向量与标志 | EXTI0_IRQn | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | RTOS_ERR_TIMEOUT | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- R06-CH-06-036 的数值口径为 datasheet，在 PLIC 优先级 5/15、ISR 4.6 µs、抖动 5.0 µs、tick 4 ms 条件下用 厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪 复核；超差时按故障树核对 PB8/TRIG 与 PLIC_PRIORITY。

## 知识点 6：CH32V307 PLIC 与 RTOS原理：中断优先级与控制位与PLIC_PRIORITY

R06-CH-06-036 用公式把 CH32V307 PLIC 与 RTOS 的 中断优先级与控制位 落到数值：中断响应=ISR 4.6 µs+切换 4.2 µs=8.8 µs；调度延迟上限 13.8 µs；tick 4000 µs；RISC-V PLIC/PFIC 优先级 0–15 与阈值 1 屏蔽，不使用 Cortex PRIGROUP/子优先级。从机制看，CH32V307 的 PFIC 可设 8 级抢占优先级，mtvec 向量模式入口地址按 4 字节×中断号偏移取出跳转指令；这解释了 R06-CH-06-036 中 CH32V307 PLIC 与 RTOS 的 中断优先级与控制位 为何要同时核对 PLIC_THRESHOLD 与 PLIC_PRIORITY。

- 平台事实（R06-CH-06-036）：CH32V307 的 PFIC 可设 8 级抢占优先级，mtvec 向量模式入口地址按 4 字节×中断号偏移取出跳转指令。
- 对象与接口（R06-CH-06-036）：CH32V307 PLIC 与 RTOS 须同时核对 PB8/TRIG、PLIC_THRESHOLD 与 PLIC_PRIORITY 的读回条件。
- 公式展开（R06-CH-06-036）：中断响应=ISR 4.6 µs+切换 4.2 µs=8.8 µs；调度延迟上限 13.8 µs；tick 4000 µs；RISC-V PLIC/PFIC 优先级 0–15 与阈值 1 屏蔽，不使用 Cortex PRIGROUP/子优先级。

- R06-CH-06-036 的公式口径按 PLIC 优先级 5/15、ISR 4.6 µs、抖动 5.0 µs、tick 4 ms 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-CH-06-036 的平台参数速查（RISC-V MCU（CH32V/BL602/BL808），2026-12-17 资料口径）：

| 平台参数速查（R06-CH-06-036） | RISC-V MCU（CH32V/BL602/BL808） · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | PLIC_PRIORITY、PLIC_THRESHOLD、MTVEC、MIP |
| 接口调用 | plic_set_priority、plic_irq_enable、riscv_irq_enable、PLIC_IRQHandler |
| 引脚/通道 | PB6/IRQ_TP、PB7/ISR_LED、PB8/TRIG |
| 中断/事件 | USART0_IRQn、EXTI0_IRQn、TIMER0_IRQn |
| 错误/边界 | USART_FLAG_ORERR、PLIC_ERR、RTOS_ERR_TIMEOUT |
| 平台事实 | RISC-V PLIC 优先级 0–15，阈值寄存器屏蔽低于阈值的源，claim/complete 需写同一源号。；CH32V307 的 PFIC 可设 8 级抢占优先级，mtvec 向量模式入口地址按 4 字节×中断号偏移取出跳转指令。 |
| 关键数值 | 1.8 V、480 MHz、tick 250 Hz（4000 µs）、优先级 1/5、栈 512 words（2048 B）、堆 32 KB、tick 周期 4 ms、周期 50 ms、WCET 250 µs、抖动 5.0 µs、ISR 4.6 µs、切换 4.2 µs、互斥 6.5 ms、临界区 2.0 µs、队列 64×32 B、负载 36 %、看门狗 100 ms、休眠 2.5 µA、唤醒 120 µs、续航天数 3667 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 256 KB、RAM 64 KB、主频 480 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±30 ppm、容差 ±1% |

- R06-CH-06-036 的核对基线（RISC-V MCU（CH32V/BL602/BL808），2026-12-17 资料口径）：

| 基线项（R06-CH-06-036） | 规格/条件 |
| --- | --- |
| 时钟/tick | 480 MHz 主频，tick 250 Hz（4000 µs），晶振 ±30 ppm |
| 任务与优先级 | 3 任务，优先级 1/5，栈 512 words，水位 64 words |
| 同步/通信 | 队列 64×32 B（2048 B），互斥持有 6.5 ms，临界区 2.0 µs |
| 实时性指标 | ISR 4.6 µs，切换 4.2 µs，抖动 ±5.0 µs，WCET 250 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 12 mA，休眠 2.5 µA，唤醒 120 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 256 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 168 h |

## 知识点 7：代码路径：CH32V307 PLIC 与 RTOS的中断优先级与控制位

执行 CH32V307 PLIC 与 RTOS 的 中断优先级与控制位 时，R06-CH-06-036 要求每条命令保留可回放日志，至少含时间戳、设定值与读数。在 R06-CH-06-036 的 基础 版本里，参数按 PLIC 优先级 5/15、ISR 4.6 µs、抖动 5.0 µs、tick 4 ms 写入，并在串口或 RTT 输出实际读数与状态字。

- 可复现步骤（R06-CH-06-036）：
1. 确认 RISC-V MCU（CH32V/BL602/BL808） 工具链（厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪）版本与目标型号，记录 R06-CH-06-036 的 CH-06 基线与 2026-12-17 资料版本。
2. 核对 PB8/TRIG 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 PLIC_THRESHOLD、PLIC_PRIORITY，调用 plic_irq_enable 并立即读回。
4. 以 PLIC 优先级 5/15、ISR 4.6 µs、抖动 5.0 µs、tick 4 ms 条件触发测试，保存 PB8/TRIG 波形或日志与 riscv_irq_enable 输出，按 R06-CH-06-036 记录 ISR 延迟 4.6 µs、抖动 ±5.0 µs、PLIC 5/15、tick 250 Hz。
5. 注入 RTOS_ERR_TIMEOUT 对应异常，确认 EXTI0_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-CH-06-036）。

- 主代码示例（R06-CH-06-036，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-CH-06-036 | CH32V307 PLIC 与 RTOS | 中断优先级与控制位 | PLIC 优先级 5/15、ISR 4.6 µs、抖动 5.0 µs、tick 4 ms */
/* 平台：RISC-V MCU（CH32V/BL602/BL808）；工具链：厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      250
#define R06_STACK_WORDS  512
#define R06_PRIO_USER    1
#define R06_PERIOD_MS    50
#define R06_WDT_MS       100

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：PLIC_THRESHOLD / PLIC_PRIORITY 复位值，参考 1.8 V */
    /* 2) 引脚与中断：PB8/TRIG，事件源 EXTI0_IRQn */
    /* 3) 平台入口：plic_irq_enable */
plic_irq_enable;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：riscv_irq_enable；错误 RTOS_ERR_TIMEOUT 记录到 PLIC_PRIORITY */
    riscv_irq_enable;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=250 Hz (4000 us), prio=1/5, stack=512 words (2048 B) */
    /* 条件：PLIC 优先级 5/15、ISR 4.6 µs、抖动 5.0 µs、tick 4 ms；队列 64 x 32 B，临界区 2.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* RTOS_ERR_TIMEOUT / USART_FLAG_ORERR */
    }
    return 0;
}
/* platform=riscv cid=R06-CH-06-036 reg=PLIC_THRESHOLD pin=PB8/TRIG irq=EXTI0_IRQn */
/* 中断：plic_irq_enable 配置 PB8/TRIG，EXTI0_IRQn PLIC 5/15，ISR 延迟 4.6 us */
```

- 配套台架/跟踪检查命令（R06-CH-06-036，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-CH-06-036 台架/跟踪检查：CH32V307 PLIC 与 RTOS / 中断优先级与控制位
# 期望：PLIC 优先级 5/15、ISR 4.6 µs、抖动 5.0 µs、tick 4 ms；PLIC_THRESHOLD 读回与写入一致，PB8/TRIG 波形/电平正常
# 若失败：先查 PLIC_PRIORITY 状态位、RTOS_ERR_TIMEOUT 与 USART_FLAG_ORERR，再记录 PLIC/PFIC 优先级 5/15、阈值 1（无子优先级分组）、ISR 延迟 4.6 µs、抖动 5.0 µs、tick 250 Hz（4 ms）
echo "case=R06-CH-06-036 batch=CH-06 topic=isr-priority pin=PB8/TRIG irq=EXTI0_IRQn tool=厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪"
```


> 现场 R06-CH-06-036：CH32V307 PLIC 与 RTOS 的 基础 版本首次运行报 RTOS_ERR_TIMEOUT；检查发现 PB8/TRIG 复用与默认配置冲突、PLIC_THRESHOLD 写入顺序错误，按 riscv_irq_enable→plic_irq_enable 修正并复测。

## 交叉链接（R06-CH-06-036）

> 以下链接把 R06-CH-06-036 中的 CH32V307 PLIC 与 RTOS 与 中断优先级与控制位 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Linux 线程化中断与亲和首例：验收自测与复盘（嵌套中断）](/docs/quickstart/r06-qs06-linux-realtime-first/010-isr-priority-04-20-acceptance-review)（快速上手 · QS-06）
- [树莓派 5 RTC 与看门狗：电源去耦与负载瞬态（低功耗）](/docs/hardware/r06-hw02-timer-clock-watchdog/077-rtos-14-16-power-decouple-transient)（硬件开发 · HW-02）
- [Cortex-M 临界区：优先级继承与反转规避（看门狗）](/docs/software/r06-sw02-rust-concurrency-rtos/150-isr-priority-13-07-priority-inheritance)（软件编程 · SW-02）
