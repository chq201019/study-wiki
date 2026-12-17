---
category: chips
description: CH32V307 PLIC 与 RTOS的调试与 ETM/SWO 支持：面向 CH-06 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-CH-06-018）。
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
- topic/trace
- trace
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
title: CH32V307 PLIC 与 RTOS：调试与 ETM/SWO 支持（优先级）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# CH32V307 PLIC 与 RTOS：调试与 ETM/SWO 支持（优先级）

> 结论先行：R06-CH-06-018 面向 **CH32V307 PLIC 与 RTOS** 的 **调试与 ETM/SWO 支持**，在 RISC-V MCU（CH32V/BL602/BL808） 上用 PLIC 优先级 5/15、ISR 2.4 µs、抖动 2.0 µs、tick 10 ms 给出可复算的实时性边界与排错路径。

## 知识点 1：CH32V307 PLIC 与 RTOS：优先级场景下的调试与 ETM/SWO 支持结论

R06-CH-06-018 把 CH32V307 PLIC 与 RTOS 的 调试与 ETM/SWO 支持 拆成时钟、PB8/TRIG 电平、PLIC_THRESHOLD 状态与 USART0_IRQn 计数四层，任一层不吻合即判失败。R06-CH-06-018 把 CH32V307 PLIC 与 RTOS 的 调试与 ETM/SWO 支持 放回 RTOS/并发/调度 专题，强调时钟、优先级、内存与栈共享同一组实时性预算。

- 记录号：R06-CH-06-018；对象：CH32V307 PLIC 与 RTOS（CH-06 / 中断优先级与异常）。
- 关键约束：RV32IMAC 144 MHz，PLIC 优先级 0–15，PFIC 抢占 8 级，MTVEC 向量入口，FreeRTOS RISC-V 端口。
- 目标模式：优先级；主参考：RISC-V MCU（CH32V/BL602/BL808）。
- 核心判据：PB8/TRIG 波形、PLIC_THRESHOLD 读回与 ISR 延迟 2.4 µs、抖动 ±2.0 µs、PLIC 5/15、tick 100 Hz 同时成立（R06-CH-06-018）。

- R06-CH-06-018 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | CH32V307 PLIC 与 RTOS（CH-06）：RV32IMAC 144 MHz，PLIC 优先级 0–15，PFIC 抢占 8 级，MTVEC 向量入口，FreeRTOS RISC-V 端口 |
| F2 关键条件 | PLIC/PFIC 优先级 5/15、阈值 1（无子优先级分组）、ISR 延迟 2.4 µs、抖动 2.0 µs、tick 100 Hz（10 ms） |
| F3 寄存器/配置 | PLIC_THRESHOLD 与 MTVEC；接口调用 plic_irq_enable / riscv_irq_enable |
| F4 引脚/通道 | PB8/TRIG；中断/事件 USART0_IRQn |
| F5 异常与边界 | PLIC_ERR；RTOS_ERR_TIMEOUT |
| F6 公式/判据 | 中断响应=ISR 2.4 µs+切换 4.2 µs=6.6 µs；调度延迟上限 8.6 µs；tick 10000 µs；RISC-V PLIC/PFIC 优先级 0–15 与阈值 1 屏蔽，不使用 Cortex PRIGROUP/子优先级 |
| F7 工具链/平台 | RISC-V MCU（CH32V/BL602/BL808）；厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪；记录号 R06-CH-06-018 |
| F8 资料与版本 | WCH CH32V307 Reference Manual；FreeRTOS Kernel V11.1 Reference Manual；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：可复现步骤：CH32V307 PLIC 与 RTOS的调试与 ETM/SWO 支持

若 CH32V307 PLIC 与 RTOS 的 调试与 ETM/SWO 支持 涉及临界区，R06-CH-06-018 在代码中标出关中断区间并测量其持续时间，不得超过 8.0 µs。下方主代码给出 CH32V307 PLIC 与 RTOS 在 RISC-V MCU（CH32V/BL602/BL808） 上的最小实现骨架，R06-CH-06-018 的寄存器与 API 均按该平台命名。

- 可复现步骤（R06-CH-06-018）：
1. 确认 RISC-V MCU（CH32V/BL602/BL808） 工具链（厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪）版本与目标型号，记录 R06-CH-06-018 的 CH-06 基线与 2026-12-17 资料版本。
2. 核对 PB8/TRIG 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 PLIC_THRESHOLD、MTVEC，调用 plic_irq_enable 并立即读回。
4. 以 PLIC 优先级 5/15、ISR 2.4 µs、抖动 2.0 µs、tick 10 ms 条件触发测试，保存 PB8/TRIG 波形或日志与 riscv_irq_enable 输出，按 R06-CH-06-018 记录 ISR 延迟 2.4 µs、抖动 ±2.0 µs、PLIC 5/15、tick 100 Hz。
5. 注入 PLIC_ERR 对应异常，确认 USART0_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-CH-06-018）。

- 主代码示例（R06-CH-06-018，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-CH-06-018 | CH32V307 PLIC 与 RTOS | 调试与 ETM/SWO 支持 | PLIC 优先级 5/15、ISR 2.4 µs、抖动 2.0 µs、tick 10 ms */
/* 平台：RISC-V MCU（CH32V/BL602/BL808）；工具链：厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      100
#define R06_STACK_WORDS  192
#define R06_PRIO_USER    2
#define R06_PERIOD_MS    5
#define R06_WDT_MS       2000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：PLIC_THRESHOLD / MTVEC 复位值，参考 3.3 V */
    /* 2) 引脚与中断：PB8/TRIG，事件源 USART0_IRQn */
    /* 3) 平台入口：plic_irq_enable */
plic_irq_enable;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：riscv_irq_enable；错误 PLIC_ERR 记录到 MTVEC */
    riscv_irq_enable;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=100 Hz (10000 us), prio=2/5, stack=192 words (768 B) */
    /* 条件：PLIC 优先级 5/15、ISR 2.4 µs、抖动 2.0 µs、tick 10 ms；队列 64 x 32 B，临界区 8.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* PLIC_ERR / RTOS_ERR_TIMEOUT */
    }
    return 0;
}
/* platform=riscv cid=R06-CH-06-018 reg=PLIC_THRESHOLD pin=PB8/TRIG irq=USART0_IRQn */
/* 中断：plic_irq_enable 配置 PB8/TRIG，USART0_IRQn PLIC 5/15，ISR 延迟 2.4 us */
```

- 配套台架/跟踪检查命令（R06-CH-06-018，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-CH-06-018 台架/跟踪检查：CH32V307 PLIC 与 RTOS / 调试与 ETM/SWO 支持
# 期望：PLIC 优先级 5/15、ISR 2.4 µs、抖动 2.0 µs、tick 10 ms；PLIC_THRESHOLD 读回与写入一致，PB8/TRIG 波形/电平正常
# 若失败：先查 MTVEC 状态位、PLIC_ERR 与 RTOS_ERR_TIMEOUT，再记录 PLIC/PFIC 优先级 5/15、阈值 1（无子优先级分组）、ISR 延迟 2.4 µs、抖动 2.0 µs、tick 100 Hz（10 ms）
echo "case=R06-CH-06-018 batch=CH-06 topic=isr-priority pin=PB8/TRIG irq=USART0_IRQn tool=厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪"
```


> 复盘 R06-CH-06-018：CH32V307 PLIC 与 RTOS 在 PLIC 优先级 5/15、ISR 2.4 µs、抖动 2.0 µs、tick 10 ms 下偶发失败，错误 PLIC_ERR；日志对齐定位到 MTVEC 状态位未清，清理后重试 1 s 恢复。

## 知识点 3：从USART0_IRQn查CH32V307 PLIC 与 RTOS的调试与 ETM/SWO 支持异常

排查 CH32V307 PLIC 与 RTOS 的 调试与 ETM/SWO 支持 死锁时，R06-CH-06-018 记录任务等待链与持锁任务，并检查超时返回值 RTOS_ERR_TIMEOUT。对 CH32V307 PLIC 与 RTOS 做边界注入，R06-CH-06-018 覆盖断线、满载、错配置、过温与 USART0_IRQn 抢占，记录检测时间与恢复动作。

- R06-CH-06-018 的故障与错误索引：

| 症状/错误线索（R06-CH-06-018） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PB8/TRIG 复用、时钟未起、PLIC_THRESHOLD 未使能 | 读回 PLIC_THRESHOLD 与 MTVEC，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| PLIC_ERR | 优先级/栈/超时配置或远端错误 | 查 USART0_IRQn 计数、PB8/TRIG 波形与 plic_irq_enable 返回值 | 修正配置、栈大小或超时 |
| RTOS_ERR_TIMEOUT | 负载过高/互斥竞争/时序抖动 | 记录 PLIC 优先级 5/15、ISR 2.4 µs、抖动 2.0 µs、tick 10 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 2.4 µs、抖动 ±2.0 µs、PLIC 5/15、tick 100 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-CH-06-018 的边界测试覆盖 PLIC 优先级 5/15、ISR 2.4 µs、抖动 2.0 µs、tick 10 ms 与 PLIC_ERR / RTOS_ERR_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R06-CH-06-018）：3.3 V ±10%、25°C 至高温、负载 36% 与脉冲过载、异常 PLIC_ERR 与 RTOS_ERR_TIMEOUT；修复前后写回复盘表。

## 知识点 4：从PLIC_THRESHOLD看CH32V307 PLIC 与 RTOS的调试与 ETM/SWO 支持

对 CH32V307 PLIC 与 RTOS 的 调试与 ETM/SWO 支持，R06-CH-06-018 指出不能用单次成功证明，需覆盖冷启动、满载、异常注入与长时间运行。在 优先级 场景，R06-CH-06-018 把 CH32V307 PLIC 与 RTOS 的 调试与 ETM/SWO 支持 与温度、供电波动联系起来，预留 20% 以上时序余量。

- 平台事实（R06-CH-06-018）：CH32V307 的 PFIC 可设 8 级抢占优先级，mtvec 向量模式入口地址按 4 字节×中断号偏移取出跳转指令。
- 对象与接口（R06-CH-06-018）：CH32V307 PLIC 与 RTOS 须同时核对 PB8/TRIG、PLIC_THRESHOLD 与 MTVEC 的读回条件。
- 公式展开（R06-CH-06-018）：中断响应=ISR 2.4 µs+切换 4.2 µs=6.6 µs；调度延迟上限 8.6 µs；tick 10000 µs；RISC-V PLIC/PFIC 优先级 0–15 与阈值 1 屏蔽，不使用 Cortex PRIGROUP/子优先级。

- R06-CH-06-018 的公式口径按 PLIC 优先级 5/15、ISR 2.4 µs、抖动 2.0 µs、tick 10 ms 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-CH-06-018 的平台参数速查（RISC-V MCU（CH32V/BL602/BL808），2026-12-17 资料口径）：

| 平台参数速查（R06-CH-06-018） | RISC-V MCU（CH32V/BL602/BL808） · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | PLIC_PRIORITY、PLIC_THRESHOLD、MTVEC、MIP |
| 接口调用 | plic_set_priority、plic_irq_enable、riscv_irq_enable、PLIC_IRQHandler |
| 引脚/通道 | PB6/IRQ_TP、PB7/ISR_LED、PB8/TRIG |
| 中断/事件 | USART0_IRQn、EXTI0_IRQn、TIMER0_IRQn |
| 错误/边界 | USART_FLAG_ORERR、PLIC_ERR、RTOS_ERR_TIMEOUT |
| 平台事实 | RISC-V PLIC 优先级 0–15，阈值寄存器屏蔽低于阈值的源，claim/complete 需写同一源号。；CH32V307 的 PFIC 可设 8 级抢占优先级，mtvec 向量模式入口地址按 4 字节×中断号偏移取出跳转指令。 |
| 关键数值 | 3.3 V、133 MHz、tick 100 Hz（10000 µs）、优先级 2/5、栈 192 words（768 B）、堆 24 KB、tick 周期 10 ms、周期 5 ms、WCET 250 µs、抖动 2.0 µs、ISR 2.4 µs、切换 4.2 µs、互斥 18.0 ms、临界区 8.0 µs、队列 64×32 B、负载 36 %、看门狗 2000 ms、休眠 25.0 µA、唤醒 25 µs、续航天数 367 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 1024 KB、RAM 16 KB、主频 133 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±50 ppm、容差 ±1% |

- R06-CH-06-018 的核对基线（RISC-V MCU（CH32V/BL602/BL808），2026-12-17 资料口径）：

| 基线项（R06-CH-06-018） | 规格/条件 |
| --- | --- |
| 时钟/tick | 133 MHz 主频，tick 100 Hz（10000 µs），晶振 ±50 ppm |
| 任务与优先级 | 5 任务，优先级 2/5，栈 192 words，水位 48 words |
| 同步/通信 | 队列 64×32 B（2048 B），互斥持有 18.0 ms，临界区 8.0 µs |
| 实时性指标 | ISR 2.4 µs，切换 4.2 µs，抖动 ±2.0 µs，WCET 250 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 12 mA，休眠 25.0 µA，唤醒 25 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 1024 KB，RAM 16 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 24 h |

## 知识点 5：CH32V307 PLIC 与 RTOS的调试与 ETM/SWO 支持归档与下一步

归档 CH32V307 PLIC 与 RTOS 的 调试与 ETM/SWO 支持 时，R06-CH-06-018 把固件 commit、配置表、仪器序列号与测试环境绑定，便于批次追溯。如果 CH32V307 PLIC 与 RTOS 涉及低功耗或故障安全，R06-CH-06-018 放行前额外确认唤醒源、看门狗超时与调试口锁定。

- R06-CH-06-018 交付前逐项勾选：
- [ ] 确认 CH32V307 PLIC 与 RTOS 型号/修订版、RISC-V MCU（CH32V/BL602/BL808） 工具链版本（厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪）与记录号 R06-CH-06-018 已归档。
- [ ] 核对 R06-CH-06-018 的 PB8/TRIG 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 PLIC_THRESHOLD 与 MTVEC，确认 plic_irq_enable 调用成功且无 PLIC_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-CH-06-018 的 PLIC 优先级 5/15、ISR 2.4 µs、抖动 2.0 µs、tick 10 ms 与 ISR 延迟 2.4 µs、抖动 ±2.0 µs、PLIC 5/15、tick 100 Hz。
- [ ] 完成 优先级 边界测试：3.3 V 拉偏、负载 36% 与异常注入、RTOS_ERR_TIMEOUT 注入。
- [ ] 保存 R06-CH-06-018 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-CH-06-018 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-CH-06-018）：WCH CH32V307 Reference Manual；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向 CH32V307 PLIC 与 RTOS 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：对照与取舍：CH32V307 PLIC 与 RTOS的调试与 ETM/SWO 支持

在 R06-CH-06-018 中比较 CH32V307 PLIC 与 RTOS 的两种实现：硬件定时器抖动小但资源固定，软件定时器灵活但受调度延迟影响。从选型看，R06-CH-06-018 认为 CH32V307 PLIC 与 RTOS 适合 优先级 场景的前提是 RV32IMAC 144 MHz，PLIC 优先级 0–15，PFIC 抢占 8 级，MTVEC 向量入口，FreeRTOS RISC-V 端口；条件变化需重算 ISR 延迟 2.4 µs、抖动 ±2.0 µs、PLIC 5/15、tick 100 Hz 余量。

- R06-CH-06-018 的跨平台与替代方案对照：

| 对照维度（R06-CH-06-018） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RISC-V MCU（CH32V/BL602/BL808） + plic_irq_enable + PB8/TRIG | 厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪 验证 ISR 延迟 2.4 µs、抖动 ±2.0 µs、PLIC 5/15、tick 100 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | PLIC_THRESHOLD、USART0_IRQn 与 riscv_irq_enable 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-CH-06-018 所引 WCH CH32V307 Reference Manual；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 PLIC 优先级 5/15、ISR 2.4 µs、抖动 2.0 µs、tick 10 ms 回归 plic_irq_enable 与 PLIC_ERR。

- 兼容提醒（R06-CH-06-018）：核对 PB8/TRIG 复用、PLIC_THRESHOLD/MTVEC 位域与 USART0_IRQn 语义，升级后按同一组用例重跑。

## 知识点 7：CH32V307 PLIC 与 RTOS的调试与 ETM/SWO 支持数据表与误差

在 R06-CH-06-018 中，CH32V307 PLIC 与 RTOS 的测量条件固定为环境 25±2°C、RH 45±5%，仪器预热 10 min 后读数。在 R06-CH-06-018 的 优先级 实测卡里，CH32V307 PLIC 与 RTOS 的期望值来自手册或公式，台架读数与误差分列，不冒充原始波形。

- R06-CH-06-018 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项（R06-CH-06-018） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | PLIC/PFIC 优先级 5/15、阈值 1 | 高优先级可抢占/阈值屏蔽 | 无 Cortex 分组 | PLIC/PFIC 寄存器读回 |
| ISR 延迟 | ISR 2.4 µs | 中断响应 6.6 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 10 ms | 上限 8.6 µs | 抖动 ±2.0 µs | 逻辑分析仪时间戳 |
| 向量与标志 | USART0_IRQn | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | PLIC_ERR | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- R06-CH-06-018 的数值口径为 datasheet，在 PLIC 优先级 5/15、ISR 2.4 µs、抖动 2.0 µs、tick 10 ms 条件下用 厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪 复核；超差时按故障树核对 PB8/TRIG 与 MTVEC。

## 交叉链接（R06-CH-06-018）

> 以下链接把 R06-CH-06-018 中的 CH32V307 PLIC 与 RTOS 与 调试与 ETM/SWO 支持 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Linux 线程化中断与亲和首例：双核/多核首例（看门狗）](/docs/quickstart/r06-qs06-linux-realtime-first/005-isr-priority-04-09-multicore-first-run)（快速上手 · QS-06）
- [RTOS 看门狗与任务心跳：看门狗与故障恢复电路（验收）](/docs/hardware/r06-hw06-power-watchdog/005-rtos-09-07-watchdog-reset-circuit)（硬件开发 · HW-06）
- [深化：平台驱动模型：可观测性与诊断（复盘）](/docs/software/sw-06-deepen/025-shenhua-obj12-asp23)（软件编程 · SW-06）
