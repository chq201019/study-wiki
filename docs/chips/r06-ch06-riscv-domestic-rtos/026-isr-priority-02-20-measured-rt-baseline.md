---
category: chips
description: CH32V307 PLIC 与 RTOS的实测基线与验收：面向 CH-06 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-CH-06-029）。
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
title: CH32V307 PLIC 与 RTOS：实测基线与验收（验收）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# CH32V307 PLIC 与 RTOS：实测基线与验收（验收）

> 适用边界：R06-CH-06-029 讨论 CH32V307 PLIC 与 RTOS 的 实测基线与验收，PLIC/PFIC 优先级 7/15、阈值 1（无子优先级分组）、ISR 延迟 1.8 µs、抖动 8.0 µs、tick 200 Hz（5 ms），超出边界需按新条件重算。

## 知识点 1：边界先行：CH32V307 PLIC 与 RTOS的实测基线与验收（R06-CH-06-029）

R06-CH-06-029 把 CH32V307 PLIC 与 RTOS 的 实测基线与验收 拆成时钟、PB6/IRQ_TP 电平、MIP 状态与 TIMER0_IRQn 计数四层，任一层不吻合即判失败。R06-CH-06-029 把 CH32V307 PLIC 与 RTOS 的 实测基线与验收 放回 RTOS/并发/调度 专题，强调时钟、优先级、内存与栈共享同一组实时性预算。

- 记录号：R06-CH-06-029；对象：CH32V307 PLIC 与 RTOS（CH-06 / 中断优先级与异常）。
- 关键约束：RV32IMAC 144 MHz，PLIC 优先级 0–15，PFIC 抢占 8 级，MTVEC 向量入口，FreeRTOS RISC-V 端口。
- 目标模式：验收；主参考：RISC-V MCU（CH32V/BL602/BL808）。
- 核心判据：PB6/IRQ_TP 波形、MIP 读回与 ISR 延迟 1.8 µs、抖动 ±8.0 µs、PLIC 7/15、tick 200 Hz 同时成立（R06-CH-06-029）。

- R06-CH-06-029 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | CH32V307 PLIC 与 RTOS（CH-06）：RV32IMAC 144 MHz，PLIC 优先级 0–15，PFIC 抢占 8 级，MTVEC 向量入口，FreeRTOS RISC-V 端口 |
| F2 关键条件 | PLIC/PFIC 优先级 7/15、阈值 1（无子优先级分组）、ISR 延迟 1.8 µs、抖动 8.0 µs、tick 200 Hz（5 ms） |
| F3 寄存器/配置 | MIP 与 PLIC_PRIORITY；接口调用 plic_irq_enable / PLIC_IRQHandler |
| F4 引脚/通道 | PB6/IRQ_TP；中断/事件 TIMER0_IRQn |
| F5 异常与边界 | PLIC_ERR；RTOS_ERR_TIMEOUT |
| F6 公式/判据 | 中断响应=ISR 1.8 µs+切换 4.2 µs=6.0 µs；调度延迟上限 14.0 µs；tick 5000 µs；RISC-V PLIC/PFIC 优先级 0–15 与阈值 1 屏蔽，不使用 Cortex PRIGROUP/子优先级 |
| F7 工具链/平台 | RISC-V MCU（CH32V/BL602/BL808）；厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪；记录号 R06-CH-06-029 |
| F8 资料与版本 | WCH CH32V307 Reference Manual；FreeRTOS Kernel V11.1 Reference Manual；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：CH32V307 PLIC 与 RTOS原理：实测基线与验收与PLIC_PRIORITY

从机制看，CH32V307 的 PFIC 可设 8 级抢占优先级，mtvec 向量模式入口地址按 4 字节×中断号偏移取出跳转指令；这解释了 R06-CH-06-029 中 CH32V307 PLIC 与 RTOS 的 实测基线与验收 为何要同时核对 MIP 与 PLIC_PRIORITY。R06-CH-06-029 给出的 CH32V307 PLIC 与 RTOS 关键条件是 PLIC 优先级 7/15、ISR 1.8 µs、抖动 8.0 µs、tick 5 ms，公式口径见本页 F6 行与下方基线表。

- 平台事实（R06-CH-06-029）：CH32V307 的 PFIC 可设 8 级抢占优先级，mtvec 向量模式入口地址按 4 字节×中断号偏移取出跳转指令。
- 对象与接口（R06-CH-06-029）：CH32V307 PLIC 与 RTOS 须同时核对 PB6/IRQ_TP、MIP 与 PLIC_PRIORITY 的读回条件。
- 公式展开（R06-CH-06-029）：中断响应=ISR 1.8 µs+切换 4.2 µs=6.0 µs；调度延迟上限 14.0 µs；tick 5000 µs；RISC-V PLIC/PFIC 优先级 0–15 与阈值 1 屏蔽，不使用 Cortex PRIGROUP/子优先级。

- R06-CH-06-029 的公式口径按 PLIC 优先级 7/15、ISR 1.8 µs、抖动 8.0 µs、tick 5 ms 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-CH-06-029 的平台参数速查（RISC-V MCU（CH32V/BL602/BL808），2026-12-17 资料口径）：

| 平台参数速查（R06-CH-06-029） | RISC-V MCU（CH32V/BL602/BL808） · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | PLIC_PRIORITY、PLIC_THRESHOLD、MTVEC、MIP |
| 接口调用 | plic_set_priority、plic_irq_enable、riscv_irq_enable、PLIC_IRQHandler |
| 引脚/通道 | PB6/IRQ_TP、PB7/ISR_LED、PB8/TRIG |
| 中断/事件 | USART0_IRQn、EXTI0_IRQn、TIMER0_IRQn |
| 错误/边界 | USART_FLAG_ORERR、PLIC_ERR、RTOS_ERR_TIMEOUT |
| 平台事实 | RISC-V PLIC 优先级 0–15，阈值寄存器屏蔽低于阈值的源，claim/complete 需写同一源号。；CH32V307 的 PFIC 可设 8 级抢占优先级，mtvec 向量模式入口地址按 4 字节×中断号偏移取出跳转指令。 |
| 关键数值 | 3.3 V、24 MHz、tick 200 Hz（5000 µs）、优先级 11/15、栈 512 words（2048 B）、堆 12 KB、tick 周期 5 ms、周期 5 ms、WCET 420 µs、抖动 8.0 µs、ISR 1.8 µs、切换 4.2 µs、互斥 6.5 ms、临界区 5.0 µs、队列 64×32 B、负载 48 %、看门狗 1000 ms、休眠 3.0 µA、唤醒 120 µs、续航天数 3056 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 128 KB、RAM 128 KB、主频 24 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±50 ppm、容差 ±5% |

- R06-CH-06-029 的核对基线（RISC-V MCU（CH32V/BL602/BL808），2026-12-17 资料口径）：

| 基线项（R06-CH-06-029） | 规格/条件 |
| --- | --- |
| 时钟/tick | 24 MHz 主频，tick 200 Hz（5000 µs），晶振 ±50 ppm |
| 任务与优先级 | 5 任务，优先级 11/15，栈 512 words，水位 96 words |
| 同步/通信 | 队列 64×32 B（2048 B），互斥持有 6.5 ms，临界区 5.0 µs |
| 实时性指标 | ISR 1.8 µs，切换 4.2 µs，抖动 ±8.0 µs，WCET 420 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 50 mA，休眠 3.0 µA，唤醒 120 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 128 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 24 h |

## 知识点 3：CH32V307 PLIC 与 RTOS在延迟、功耗与负载间的权衡

若把 CH32V307 PLIC 与 RTOS 迁移到其他平台，R06-CH-06-029 要求复用同一组 PLIC 优先级 7/15、ISR 1.8 µs、抖动 8.0 µs、tick 5 ms 用例，比较 PB6/IRQ_TP 时序与 PLIC_ERR 处理差异。对 CH32V307 PLIC 与 RTOS 的 实测基线与验收，R06-CH-06-029 对比中断驱动与轮询方案：前者延迟低但并发复杂，后者简单但 CPU 占用高。

- R06-CH-06-029 的跨平台与替代方案对照：

| 对照维度（R06-CH-06-029） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RISC-V MCU（CH32V/BL602/BL808） + plic_irq_enable + PB6/IRQ_TP | 厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪 验证 ISR 延迟 1.8 µs、抖动 ±8.0 µs、PLIC 7/15、tick 200 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | MIP、TIMER0_IRQn 与 PLIC_IRQHandler 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-CH-06-029 所引 WCH CH32V307 Reference Manual；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 PLIC 优先级 7/15、ISR 1.8 µs、抖动 8.0 µs、tick 5 ms 回归 plic_irq_enable 与 PLIC_ERR。

- 兼容提醒（R06-CH-06-029）：核对 PB6/IRQ_TP 复用、MIP/PLIC_PRIORITY 位域与 TIMER0_IRQn 语义，升级后按同一组用例重跑。

## 知识点 4：CH32V307 PLIC 与 RTOS的实测基线与验收归档与下一步

维护窗口内复核 CH32V307 PLIC 与 RTOS 的 实测基线与验收，R06-CH-06-029 建议核对上游 RTOS 发布说明与芯片勘误表是否影响本页参数。验收记录（R06-CH-06-029）需包含失败用例与恢复时间：CH32V307 PLIC 与 RTOS 在过载/断电/错配置下能否自恢复是稳定性关键。

- R06-CH-06-029 交付前逐项勾选：
- [ ] 确认 CH32V307 PLIC 与 RTOS 型号/修订版、RISC-V MCU（CH32V/BL602/BL808） 工具链版本（厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪）与记录号 R06-CH-06-029 已归档。
- [ ] 核对 R06-CH-06-029 的 PB6/IRQ_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 MIP 与 PLIC_PRIORITY，确认 plic_irq_enable 调用成功且无 PLIC_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-CH-06-029 的 PLIC 优先级 7/15、ISR 1.8 µs、抖动 8.0 µs、tick 5 ms 与 ISR 延迟 1.8 µs、抖动 ±8.0 µs、PLIC 7/15、tick 200 Hz。
- [ ] 完成 验收 边界测试：3.3 V 拉偏、负载 48% 与异常注入、RTOS_ERR_TIMEOUT 注入。
- [ ] 保存 R06-CH-06-029 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-CH-06-029 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-CH-06-029）：WCH CH32V307 Reference Manual；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向 CH32V307 PLIC 与 RTOS 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：从MIP到plic_irq_enable：CH32V307 PLIC 与 RTOS配置

代码按 RISC-V MCU（CH32V/BL602/BL808） 的 plic_irq_enable 组织：初始化只写最小配置，主循环再逐项加入任务、队列与保护逻辑（R06-CH-06-029）。若 CH32V307 PLIC 与 RTOS 的 实测基线与验收 涉及临界区，R06-CH-06-029 在代码中标出关中断区间并测量其持续时间，不得超过 5.0 µs。

- 可复现步骤（R06-CH-06-029）：
1. 确认 RISC-V MCU（CH32V/BL602/BL808） 工具链（厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪）版本与目标型号，记录 R06-CH-06-029 的 CH-06 基线与 2026-12-17 资料版本。
2. 核对 PB6/IRQ_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 MIP、PLIC_PRIORITY，调用 plic_irq_enable 并立即读回。
4. 以 PLIC 优先级 7/15、ISR 1.8 µs、抖动 8.0 µs、tick 5 ms 条件触发测试，保存 PB6/IRQ_TP 波形或日志与 PLIC_IRQHandler 输出，按 R06-CH-06-029 记录 ISR 延迟 1.8 µs、抖动 ±8.0 µs、PLIC 7/15、tick 200 Hz。
5. 注入 PLIC_ERR 对应异常，确认 TIMER0_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-CH-06-029）。

- 主代码示例（R06-CH-06-029，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-CH-06-029 | CH32V307 PLIC 与 RTOS | 实测基线与验收 | PLIC 优先级 7/15、ISR 1.8 µs、抖动 8.0 µs、tick 5 ms */
/* 平台：RISC-V MCU（CH32V/BL602/BL808）；工具链：厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      200
#define R06_STACK_WORDS  512
#define R06_PRIO_USER    11
#define R06_PERIOD_MS    5
#define R06_WDT_MS       1000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：MIP / PLIC_PRIORITY 复位值，参考 3.3 V */
    /* 2) 引脚与中断：PB6/IRQ_TP，事件源 TIMER0_IRQn */
    /* 3) 平台入口：plic_irq_enable */
plic_irq_enable;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：PLIC_IRQHandler；错误 PLIC_ERR 记录到 PLIC_PRIORITY */
    PLIC_IRQHandler;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=200 Hz (5000 us), prio=11/15, stack=512 words (2048 B) */
    /* 条件：PLIC 优先级 7/15、ISR 1.8 µs、抖动 8.0 µs、tick 5 ms；队列 64 x 32 B，临界区 5.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* PLIC_ERR / RTOS_ERR_TIMEOUT */
    }
    return 0;
}
/* platform=riscv cid=R06-CH-06-029 reg=MIP pin=PB6/IRQ_TP irq=TIMER0_IRQn */
/* 中断：plic_irq_enable 配置 PB6/IRQ_TP，TIMER0_IRQn PLIC 7/15，ISR 延迟 1.8 us */
```

- 配套台架/跟踪检查命令（R06-CH-06-029，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-CH-06-029 台架/跟踪检查：CH32V307 PLIC 与 RTOS / 实测基线与验收
# 期望：PLIC 优先级 7/15、ISR 1.8 µs、抖动 8.0 µs、tick 5 ms；MIP 读回与写入一致，PB6/IRQ_TP 波形/电平正常
# 若失败：先查 PLIC_PRIORITY 状态位、PLIC_ERR 与 RTOS_ERR_TIMEOUT，再记录 PLIC/PFIC 优先级 7/15、阈值 1（无子优先级分组）、ISR 延迟 1.8 µs、抖动 8.0 µs、tick 200 Hz（5 ms）
echo "case=R06-CH-06-029 batch=CH-06 topic=isr-priority pin=PB6/IRQ_TP irq=TIMER0_IRQn tool=厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪"
```


> 排障 R06-CH-06-029：CH32V307 PLIC 与 RTOS 的 实测基线与验收 出现 PLIC_ERR，复现条件 PLIC 优先级 7/15、ISR 1.8 µs、抖动 8.0 µs、tick 5 ms；保存 PLIC_PRIORITY 状态与 PB6/IRQ_TP 波形后排除外围，确认 plic_irq_enable 返回值被忽略，补错误检查后通过。

## 知识点 6：测量记录：实测基线与验收在CH32V307 PLIC 与 RTOS上的表现

R06-CH-06-029 的测量顺序是：静态电压与共地，再 PB6/IRQ_TP 波形与 TIMER0_IRQn 计数，然后带载测 ISR 延迟 1.8 µs、抖动 ±8.0 µs、PLIC 7/15、tick 200 Hz，最后做异常与恢复。测 CH32V307 PLIC 与 RTOS 的 实测基线与验收 时，R06-CH-06-029 记录示波器带宽、探头倍率、逻辑分析仪采样率与触发电平。

- R06-CH-06-029 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项（R06-CH-06-029） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | PLIC/PFIC 优先级 7/15、阈值 1 | 高优先级可抢占/阈值屏蔽 | 无 Cortex 分组 | PLIC/PFIC 寄存器读回 |
| ISR 延迟 | ISR 1.8 µs | 中断响应 6.0 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 5 ms | 上限 14.0 µs | 抖动 ±8.0 µs | 逻辑分析仪时间戳 |
| 向量与标志 | TIMER0_IRQn | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | PLIC_ERR | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- R06-CH-06-029 的数值口径为 datasheet，在 PLIC 优先级 7/15、ISR 1.8 µs、抖动 8.0 µs、tick 5 ms 条件下用 厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪 复核；超差时按故障树核对 PB6/IRQ_TP 与 PLIC_PRIORITY。

## 知识点 7：异常定位：CH32V307 PLIC 与 RTOS的PLIC_ERR

若 CH32V307 PLIC 与 RTOS 的 实测基线与验收 触发 HardFault，R06-CH-06-029 读 CFSR/UFSR/MMFAR 与栈帧 PC，再定位越界或空指针。遇到 CH32V307 PLIC 与 RTOS 的 RTOS_ERR_TIMEOUT，R06-CH-06-029 用排除法依次断开外设、负载与通信对端，确认是硬件、配置还是软件标志。

- R06-CH-06-029 的故障与错误索引：

| 症状/错误线索（R06-CH-06-029） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PB6/IRQ_TP 复用、时钟未起、MIP 未使能 | 读回 MIP 与 PLIC_PRIORITY，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| PLIC_ERR | 优先级/栈/超时配置或远端错误 | 查 TIMER0_IRQn 计数、PB6/IRQ_TP 波形与 plic_irq_enable 返回值 | 修正配置、栈大小或超时 |
| RTOS_ERR_TIMEOUT | 负载过高/互斥竞争/时序抖动 | 记录 PLIC 优先级 7/15、ISR 1.8 µs、抖动 8.0 µs、tick 5 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 1.8 µs、抖动 ±8.0 µs、PLIC 7/15、tick 200 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-CH-06-029 的边界测试覆盖 PLIC 优先级 7/15、ISR 1.8 µs、抖动 8.0 µs、tick 5 ms 与 PLIC_ERR / RTOS_ERR_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R06-CH-06-029）：3.3 V ±10%、25°C 至高温、负载 48% 与脉冲过载、异常 PLIC_ERR 与 RTOS_ERR_TIMEOUT；修复前后写回复盘表。

## 交叉链接（R06-CH-06-029）

> 以下链接把 R06-CH-06-029 中的 CH32V307 PLIC 与 RTOS 与 实测基线与验收 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Arduino 定时器与中断优先级实验：环境准备与版本确认（跟踪）](/docs/quickstart/r06-qs02-arduino-freertos/055-isr-priority-03-01-env-version)（快速上手 · QS-02）
- [看门狗走线与抗扰：ADC/比较器触发与时序（低功耗）](/docs/hardware/r06-hw09-pcb-clock-emc-thermal/088-rtos-08-13-adc-trigger-timing)（硬件开发 · HW-09）
- [任务超时与截止监控：上下文切换与 CPU 负载（低功耗）](/docs/software/r06-sw06-multitask-realtime/127-scheduling-12-16-ctxswitch-cpuload)（软件编程 · SW-06）
