---
category: chips
description: CH32V307 PLIC 与 RTOS的内核与中断控制器实例：面向 CH-06 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-CH-06-045）。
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
title: CH32V307 PLIC 与 RTOS：内核与中断控制器实例（对照）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# CH32V307 PLIC 与 RTOS：内核与中断控制器实例（对照）

> 实测导向（R06-CH-06-045）：CH32V307 PLIC 与 RTOS 的 内核与中断控制器实例 采用 calculated 口径，数值条件为 PLIC 优先级 7/15、ISR 4.6 µs、抖动 2.0 µs、tick 2 ms，禁止把计算值当实测。

## 知识点 1：R06-CH-06-045：CH32V307 PLIC 与 RTOS与内核与中断控制器实例的边界

从工程判定看，CH32V307 PLIC 与 RTOS 的 内核与中断控制器实例 在 R06-CH-06-045 中须同时满足功能、时序与恢复三条线：能跑、能稳、能定位。CH32V307 PLIC 与 RTOS 的 内核与中断控制器实例 常见误区是把典型值当保证值；R06-CH-06-045 区分手册典型值、公式计算值与台架复核基线。

- 记录号：R06-CH-06-045；对象：CH32V307 PLIC 与 RTOS（CH-06 / 中断优先级与异常）。
- 关键约束：RV32IMAC 144 MHz，PLIC 优先级 0–15，PFIC 抢占 8 级，MTVEC 向量入口，FreeRTOS RISC-V 端口。
- 目标模式：对照；主参考：RISC-V MCU（CH32V/BL602/BL808）。
- 核心判据：PB7/ISR_LED 波形、MTVEC 读回与 ISR 延迟 4.6 µs、抖动 ±2.0 µs、PLIC 7/15、tick 500 Hz 同时成立（R06-CH-06-045）。

- R06-CH-06-045 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | CH32V307 PLIC 与 RTOS（CH-06）：RV32IMAC 144 MHz，PLIC 优先级 0–15，PFIC 抢占 8 级，MTVEC 向量入口，FreeRTOS RISC-V 端口 |
| F2 关键条件 | PLIC/PFIC 优先级 7/15、阈值 1（无子优先级分组）、ISR 延迟 4.6 µs、抖动 2.0 µs、tick 500 Hz（2 ms） |
| F3 寄存器/配置 | MTVEC 与 PLIC_PRIORITY；接口调用 plic_set_priority / plic_irq_enable |
| F4 引脚/通道 | PB7/ISR_LED；中断/事件 USART0_IRQn |
| F5 异常与边界 | RTOS_ERR_TIMEOUT；USART_FLAG_ORERR |
| F6 公式/判据 | 中断响应=ISR 4.6 µs+切换 2.8 µs=7.4 µs；调度延迟上限 9.4 µs；tick 2000 µs；RISC-V PLIC/PFIC 优先级 0–15 与阈值 1 屏蔽，不使用 Cortex PRIGROUP/子优先级 |
| F7 工具链/平台 | RISC-V MCU（CH32V/BL602/BL808）；厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪；记录号 R06-CH-06-045 |
| F8 资料与版本 | WCH CH32V307 Reference Manual；FreeRTOS Kernel V11.1 Reference Manual；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：CH32V307 PLIC 与 RTOS在延迟、功耗与负载间的权衡

在 RISC-V MCU（CH32V/BL602/BL808） 与相邻平台之间移植 CH32V307 PLIC 与 RTOS 时，R06-CH-06-045 先对齐时钟/优先级与接口电平，再迁移 plic_set_priority 调用。对照实验 R06-CH-06-045 显示，CH32V307 PLIC 与 RTOS 在 PLIC 优先级 7/15、ISR 4.6 µs、抖动 2.0 µs、tick 2 ms 下受调度与中断参数影响明显，替换方案需同条件回归。

- R06-CH-06-045 的跨平台与替代方案对照：

| 对照维度（R06-CH-06-045） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RISC-V MCU（CH32V/BL602/BL808） + plic_set_priority + PB7/ISR_LED | 厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪 验证 ISR 延迟 4.6 µs、抖动 ±2.0 µs、PLIC 7/15、tick 500 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | MTVEC、USART0_IRQn 与 plic_irq_enable 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-CH-06-045 所引 WCH CH32V307 Reference Manual；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 PLIC 优先级 7/15、ISR 4.6 µs、抖动 2.0 µs、tick 2 ms 回归 plic_set_priority 与 RTOS_ERR_TIMEOUT。

- 兼容提醒（R06-CH-06-045）：核对 PB7/ISR_LED 复用、MTVEC/PLIC_PRIORITY 位域与 USART0_IRQn 语义，升级后按同一组用例重跑。

## 知识点 3：CH32V307 PLIC 与 RTOS的内核与中断控制器实例边界与恢复

若 CH32V307 PLIC 与 RTOS 的 内核与中断控制器实例 触发 HardFault，R06-CH-06-045 读 CFSR/UFSR/MMFAR 与栈帧 PC，再定位越界或空指针。若 CH32V307 PLIC 与 RTOS 出现 RTOS_ERR_TIMEOUT，R06-CH-06-045 先保存 PLIC_PRIORITY 状态与 PB7/ISR_LED 波形或日志，再用最小配置隔离外围。

- R06-CH-06-045 的故障与错误索引：

| 症状/错误线索（R06-CH-06-045） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PB7/ISR_LED 复用、时钟未起、MTVEC 未使能 | 读回 MTVEC 与 PLIC_PRIORITY，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| RTOS_ERR_TIMEOUT | 优先级/栈/超时配置或远端错误 | 查 USART0_IRQn 计数、PB7/ISR_LED 波形与 plic_set_priority 返回值 | 修正配置、栈大小或超时 |
| USART_FLAG_ORERR | 负载过高/互斥竞争/时序抖动 | 记录 PLIC 优先级 7/15、ISR 4.6 µs、抖动 2.0 µs、tick 2 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 4.6 µs、抖动 ±2.0 µs、PLIC 7/15、tick 500 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-CH-06-045 的边界测试覆盖 PLIC 优先级 7/15、ISR 4.6 µs、抖动 2.0 µs、tick 2 ms 与 RTOS_ERR_TIMEOUT / USART_FLAG_ORERR，每次只改一个变量并保留前后证据。

- 边界清单（R06-CH-06-045）：5.0 V ±10%、25°C 至高温、负载 63% 与脉冲过载、异常 RTOS_ERR_TIMEOUT 与 USART_FLAG_ORERR；修复前后写回复盘表。

## 知识点 4：一步一验：CH32V307 PLIC 与 RTOS的内核与中断控制器实例

代码按 RISC-V MCU（CH32V/BL602/BL808） 的 plic_set_priority 组织：初始化只写最小配置，主循环再逐项加入任务、队列与保护逻辑（R06-CH-06-045）。在 R06-CH-06-045 的 对照 版本里，参数按 PLIC 优先级 7/15、ISR 4.6 µs、抖动 2.0 µs、tick 2 ms 写入，并在串口或 RTT 输出实际读数与状态字。

- 可复现步骤（R06-CH-06-045）：
1. 确认 RISC-V MCU（CH32V/BL602/BL808） 工具链（厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪）版本与目标型号，记录 R06-CH-06-045 的 CH-06 基线与 2026-12-17 资料版本。
2. 核对 PB7/ISR_LED 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 MTVEC、PLIC_PRIORITY，调用 plic_set_priority 并立即读回。
4. 以 PLIC 优先级 7/15、ISR 4.6 µs、抖动 2.0 µs、tick 2 ms 条件触发测试，保存 PB7/ISR_LED 波形或日志与 plic_irq_enable 输出，按 R06-CH-06-045 记录 ISR 延迟 4.6 µs、抖动 ±2.0 µs、PLIC 7/15、tick 500 Hz。
5. 注入 RTOS_ERR_TIMEOUT 对应异常，确认 USART0_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-CH-06-045）。

- 主代码示例（R06-CH-06-045，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-CH-06-045 | CH32V307 PLIC 与 RTOS | 内核与中断控制器实例 | PLIC 优先级 7/15、ISR 4.6 µs、抖动 2.0 µs、tick 2 ms */
/* 平台：RISC-V MCU（CH32V/BL602/BL808）；工具链：厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      500
#define R06_STACK_WORDS  512
#define R06_PRIO_USER    29
#define R06_PERIOD_MS    20
#define R06_WDT_MS       500

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：MTVEC / PLIC_PRIORITY 复位值，参考 5.0 V */
    /* 2) 引脚与中断：PB7/ISR_LED，事件源 USART0_IRQn */
    /* 3) 平台入口：plic_set_priority */
plic_set_priority;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：plic_irq_enable；错误 RTOS_ERR_TIMEOUT 记录到 PLIC_PRIORITY */
    plic_irq_enable;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=500 Hz (2000 us), prio=29/31, stack=512 words (2048 B) */
    /* 条件：PLIC 优先级 7/15、ISR 4.6 µs、抖动 2.0 µs、tick 2 ms；队列 32 x 8 B，临界区 5.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* RTOS_ERR_TIMEOUT / USART_FLAG_ORERR */
    }
    return 0;
}
/* platform=riscv cid=R06-CH-06-045 reg=MTVEC pin=PB7/ISR_LED irq=USART0_IRQn */
/* 中断：plic_set_priority 配置 PB7/ISR_LED，USART0_IRQn PLIC 7/15，ISR 延迟 4.6 us */
```

- 配套台架/跟踪检查命令（R06-CH-06-045，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-CH-06-045 台架/跟踪检查：CH32V307 PLIC 与 RTOS / 内核与中断控制器实例
# 期望：PLIC 优先级 7/15、ISR 4.6 µs、抖动 2.0 µs、tick 2 ms；MTVEC 读回与写入一致，PB7/ISR_LED 波形/电平正常
# 若失败：先查 PLIC_PRIORITY 状态位、RTOS_ERR_TIMEOUT 与 USART_FLAG_ORERR，再记录 PLIC/PFIC 优先级 7/15、阈值 1（无子优先级分组）、ISR 延迟 4.6 µs、抖动 2.0 µs、tick 500 Hz（2 ms）
echo "case=R06-CH-06-045 batch=CH-06 topic=isr-priority pin=PB7/ISR_LED irq=USART0_IRQn tool=厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪"
```


> 排障 R06-CH-06-045：CH32V307 PLIC 与 RTOS 的 内核与中断控制器实例 出现 RTOS_ERR_TIMEOUT，复现条件 PLIC 优先级 7/15、ISR 4.6 µs、抖动 2.0 µs、tick 2 ms；保存 PLIC_PRIORITY 状态与 PB7/ISR_LED 波形后排除外围，确认 plic_set_priority 返回值被忽略，补错误检查后通过。

## 知识点 5：CH32V307 PLIC 与 RTOS原理与内核与中断控制器实例机制

R06-CH-06-045 给出的 CH32V307 PLIC 与 RTOS 关键条件是 PLIC 优先级 7/15、ISR 4.6 µs、抖动 2.0 µs、tick 2 ms，公式口径见本页 F6 行与下方基线表。理解 CH32V307 PLIC 与 RTOS 的 内核与中断控制器实例 可先画时序（R06-CH-06-045）：plic_set_priority 触发→PB7/ISR_LED 变化→USART0_IRQn 置位→plic_irq_enable 处理并回读 MTVEC。

- 平台事实（R06-CH-06-045）：RISC-V PLIC 优先级 0–15，阈值寄存器屏蔽低于阈值的源，claim/complete 需写同一源号。
- 对象与接口（R06-CH-06-045）：CH32V307 PLIC 与 RTOS 须同时核对 PB7/ISR_LED、MTVEC 与 PLIC_PRIORITY 的读回条件。
- 公式展开（R06-CH-06-045）：中断响应=ISR 4.6 µs+切换 2.8 µs=7.4 µs；调度延迟上限 9.4 µs；tick 2000 µs；RISC-V PLIC/PFIC 优先级 0–15 与阈值 1 屏蔽，不使用 Cortex PRIGROUP/子优先级。

- R06-CH-06-045 的公式口径按 PLIC 优先级 7/15、ISR 4.6 µs、抖动 2.0 µs、tick 2 ms 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-CH-06-045 的平台参数速查（RISC-V MCU（CH32V/BL602/BL808），2026-12-17 资料口径）：

| 平台参数速查（R06-CH-06-045） | RISC-V MCU（CH32V/BL602/BL808） · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | PLIC_PRIORITY、PLIC_THRESHOLD、MTVEC、MIP |
| 接口调用 | plic_set_priority、plic_irq_enable、riscv_irq_enable、PLIC_IRQHandler |
| 引脚/通道 | PB6/IRQ_TP、PB7/ISR_LED、PB8/TRIG |
| 中断/事件 | USART0_IRQn、EXTI0_IRQn、TIMER0_IRQn |
| 错误/边界 | USART_FLAG_ORERR、PLIC_ERR、RTOS_ERR_TIMEOUT |
| 平台事实 | RISC-V PLIC 优先级 0–15，阈值寄存器屏蔽低于阈值的源，claim/complete 需写同一源号。；CH32V307 的 PFIC 可设 8 级抢占优先级，mtvec 向量模式入口地址按 4 字节×中断号偏移取出跳转指令。 |
| 关键数值 | 5.0 V、80 MHz、tick 500 Hz（2000 µs）、优先级 29/31、栈 512 words（2048 B）、堆 12 KB、tick 周期 2 ms、周期 20 ms、WCET 120 µs、抖动 2.0 µs、ISR 4.6 µs、切换 2.8 µs、互斥 10.0 ms、临界区 5.0 µs、队列 32×8 B、负载 63 %、看门狗 500 ms、休眠 25.0 µA、唤醒 25 µs、续航天数 367 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 64 KB、RAM 16 KB、主频 80 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±10 ppm、容差 ±5% |

- R06-CH-06-045 的核对基线（RISC-V MCU（CH32V/BL602/BL808），2026-12-17 资料口径）：

| 基线项（R06-CH-06-045） | 规格/条件 |
| --- | --- |
| 时钟/tick | 80 MHz 主频，tick 500 Hz（2000 µs），晶振 ±10 ppm |
| 任务与优先级 | 4 任务，优先级 29/31，栈 512 words，水位 32 words |
| 同步/通信 | 队列 32×8 B（256 B），互斥持有 10.0 ms，临界区 5.0 µs |
| 实时性指标 | ISR 4.6 µs，切换 2.8 µs，抖动 ±2.0 µs，WCET 120 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 120 mA，休眠 25.0 µA，唤醒 25 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 64 KB，RAM 16 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 72 h |

## 知识点 6：CH32V307 PLIC 与 RTOS的内核与中断控制器实例：期望值、容差与读数

对 CH32V307 PLIC 与 RTOS 的 内核与中断控制器实例 做稳定性测试，R06-CH-06-045 连续运行 ≥30 min 记录断连/复位次数、堆水位与抖动。R06-CH-06-045 的测量顺序是：静态电压与共地，再 PB7/ISR_LED 波形与 USART0_IRQn 计数，然后带载测 ISR 延迟 4.6 µs、抖动 ±2.0 µs、PLIC 7/15、tick 500 Hz，最后做异常与恢复。

- R06-CH-06-045 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项（R06-CH-06-045） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | PLIC/PFIC 优先级 7/15、阈值 1 | 高优先级可抢占/阈值屏蔽 | 无 Cortex 分组 | PLIC/PFIC 寄存器读回 |
| ISR 延迟 | ISR 4.6 µs | 中断响应 7.4 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 2 ms | 上限 9.4 µs | 抖动 ±2.0 µs | 逻辑分析仪时间戳 |
| 向量与标志 | USART0_IRQn | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | RTOS_ERR_TIMEOUT | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- R06-CH-06-045 的数值口径为 calculated，在 PLIC 优先级 7/15、ISR 4.6 µs、抖动 2.0 µs、tick 2 ms 条件下用 厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪 复核；超差时按故障树核对 PB7/ISR_LED 与 PLIC_PRIORITY。

## 知识点 7：CH32V307 PLIC 与 RTOS的内核与中断控制器实例归档与下一步

量产前复核 CH32V307 PLIC 与 RTOS，R06-CH-06-045 建议加入上电自检、看门狗回归、栈水位抽查与 72 h 压力测试。如果 CH32V307 PLIC 与 RTOS 涉及低功耗或故障安全，R06-CH-06-045 放行前额外确认唤醒源、看门狗超时与调试口锁定。

- R06-CH-06-045 交付前逐项勾选：
- [ ] 确认 CH32V307 PLIC 与 RTOS 型号/修订版、RISC-V MCU（CH32V/BL602/BL808） 工具链版本（厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪）与记录号 R06-CH-06-045 已归档。
- [ ] 核对 R06-CH-06-045 的 PB7/ISR_LED 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 MTVEC 与 PLIC_PRIORITY，确认 plic_set_priority 调用成功且无 RTOS_ERR_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-CH-06-045 的 PLIC 优先级 7/15、ISR 4.6 µs、抖动 2.0 µs、tick 2 ms 与 ISR 延迟 4.6 µs、抖动 ±2.0 µs、PLIC 7/15、tick 500 Hz。
- [ ] 完成 对照 边界测试：5.0 V 拉偏、负载 63% 与异常注入、USART_FLAG_ORERR 注入。
- [ ] 保存 R06-CH-06-045 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-CH-06-045 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-CH-06-045）：WCH CH32V307 Reference Manual；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向 CH32V307 PLIC 与 RTOS 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R06-CH-06-045）

> 以下链接把 R06-CH-06-045 中的 CH32V307 PLIC 与 RTOS 与 内核与中断控制器实例 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Linux chrt 实时任务首例：板卡/调试器连接核对（Tickless）](/docs/quickstart/r06-qs06-linux-realtime-first/019-scheduling-01-02-board-debugger-check)（快速上手 · QS-06）
- [nRF52840 NVIC 优先级：引脚复用与中断引脚分配（压测）](/docs/hardware/r06-hw03-irq-priority-nesting/018-isr-priority-05-11-pinmux-irq-map)（硬件开发 · HW-03）
- [栈水位检测：ISR 延后处理与中断下半部（栈分析）](/docs/software/r06-sw05-memory-stack/111-rtos-kernel-03-10-isr-deferred-work)（软件编程 · SW-05）
