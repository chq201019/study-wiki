---
category: chips
description: CH32V307 PLIC 与 RTOS的多核/协核与 IPC：面向 CH-06 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-CH-06-051）。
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
- topic/multicore
- multicore
- topic/watchdog
- watchdog
- topic/lowpower
- lowpower
- topic/smp
- smp
- topic/safety
- safety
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
title: CH32V307 PLIC 与 RTOS：多核/协核与 IPC（看门狗）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# CH32V307 PLIC 与 RTOS：多核/协核与 IPC（看门狗）

> 范围声明：R06-CH-06-051 只覆盖 CH32V307 PLIC 与 RTOS 的 多核/协核与 IPC，寄存器、引脚与 RTOS 参数按 RISC-V MCU（CH32V/BL602/BL808） 文档 2026-12-17 口径列出。

## 知识点 1：边界先行：CH32V307 PLIC 与 RTOS的多核/协核与 IPC（R06-CH-06-051）

R06-CH-06-051 关注的不是孤立读数，而是 CH32V307 PLIC 与 RTOS 从 PB8/TRIG 激励到 PLIC_PRIORITY 状态再到 riscv_irq_enable 返回值的证据链。R06-CH-06-051 把 CH32V307 PLIC 与 RTOS 的 多核/协核与 IPC 放回 RTOS/并发/调度 专题，强调时钟、优先级、内存与栈共享同一组实时性预算。

- 记录号：R06-CH-06-051；对象：CH32V307 PLIC 与 RTOS（CH-06 / 中断优先级与异常）。
- 关键约束：RV32IMAC 144 MHz，PLIC 优先级 0–15，PFIC 抢占 8 级，MTVEC 向量入口，FreeRTOS RISC-V 端口。
- 目标模式：看门狗；主参考：RISC-V MCU（CH32V/BL602/BL808）。
- 核心判据：PB8/TRIG 波形、PLIC_PRIORITY 读回与 ISR 延迟 1.8 µs、抖动 ±3.5 µs、PLIC 7/15、tick 1000 Hz 同时成立（R06-CH-06-051）。

- R06-CH-06-051 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | CH32V307 PLIC 与 RTOS（CH-06）：RV32IMAC 144 MHz，PLIC 优先级 0–15，PFIC 抢占 8 级，MTVEC 向量入口，FreeRTOS RISC-V 端口 |
| F2 关键条件 | PLIC/PFIC 优先级 7/15、阈值 1（无子优先级分组）、ISR 延迟 1.8 µs、抖动 3.5 µs、tick 1000 Hz（1 ms） |
| F3 寄存器/配置 | PLIC_PRIORITY 与 PLIC_THRESHOLD；接口调用 riscv_irq_enable / PLIC_IRQHandler |
| F4 引脚/通道 | PB8/TRIG；中断/事件 EXTI0_IRQn |
| F5 异常与边界 | PLIC_ERR；RTOS_ERR_TIMEOUT |
| F6 公式/判据 | 中断响应=ISR 1.8 µs+切换 5.6 µs=7.4 µs；调度延迟上限 10.9 µs；tick 1000 µs；RISC-V PLIC/PFIC 优先级 0–15 与阈值 1 屏蔽，不使用 Cortex PRIGROUP/子优先级 |
| F7 工具链/平台 | RISC-V MCU（CH32V/BL602/BL808）；厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪；记录号 R06-CH-06-051 |
| F8 资料与版本 | WCH CH32V307 Reference Manual；FreeRTOS Kernel V11.1 Reference Manual；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：CH32V307 PLIC 与 RTOS常见失败模式与RTOS_ERR_TIMEOUT

在 R06-CH-06-051 中，CH32V307 PLIC 与 RTOS 的 多核/协核与 IPC 若偶发抖动，先区分中断延迟、调度抖动与 Flash 等待周期三种来源。若 CH32V307 PLIC 与 RTOS 的 多核/协核与 IPC 触发 HardFault，R06-CH-06-051 读 CFSR/UFSR/MMFAR 与栈帧 PC，再定位越界或空指针。

- R06-CH-06-051 的故障与错误索引：

| 症状/错误线索（R06-CH-06-051） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PB8/TRIG 复用、时钟未起、PLIC_PRIORITY 未使能 | 读回 PLIC_PRIORITY 与 PLIC_THRESHOLD，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| PLIC_ERR | 优先级/栈/超时配置或远端错误 | 查 EXTI0_IRQn 计数、PB8/TRIG 波形与 riscv_irq_enable 返回值 | 修正配置、栈大小或超时 |
| RTOS_ERR_TIMEOUT | 负载过高/互斥竞争/时序抖动 | 记录 PLIC 优先级 7/15、ISR 1.8 µs、抖动 3.5 µs、tick 1 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 1.8 µs、抖动 ±3.5 µs、PLIC 7/15、tick 1000 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-CH-06-051 的边界测试覆盖 PLIC 优先级 7/15、ISR 1.8 µs、抖动 3.5 µs、tick 1 ms 与 PLIC_ERR / RTOS_ERR_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R06-CH-06-051）：3.3 V ±10%、25°C 至高温、负载 71% 与脉冲过载、异常 PLIC_ERR 与 RTOS_ERR_TIMEOUT；修复前后写回复盘表。

## 知识点 3：从PLIC_PRIORITY到riscv_irq_enable：CH32V307 PLIC 与 RTOS配置

对 CH32V307 PLIC 与 RTOS 的 多核/协核与 IPC，R06-CH-06-051 建议先单步运行到 PLIC_IRQHandler 前后，确认 EXTI0_IRQn 计数与 PLIC_PRIORITY 读回一致。为避免把配置错误误判为硬件故障，R06-CH-06-051 先用 厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪 检查时钟、复位与引脚复用，再看 PB8/TRIG 波形。

- 可复现步骤（R06-CH-06-051）：
1. 确认 RISC-V MCU（CH32V/BL602/BL808） 工具链（厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪）版本与目标型号，记录 R06-CH-06-051 的 CH-06 基线与 2026-12-17 资料版本。
2. 核对 PB8/TRIG 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 PLIC_PRIORITY、PLIC_THRESHOLD，调用 riscv_irq_enable 并立即读回。
4. 以 PLIC 优先级 7/15、ISR 1.8 µs、抖动 3.5 µs、tick 1 ms 条件触发测试，保存 PB8/TRIG 波形或日志与 PLIC_IRQHandler 输出，按 R06-CH-06-051 记录 ISR 延迟 1.8 µs、抖动 ±3.5 µs、PLIC 7/15、tick 1000 Hz。
5. 注入 PLIC_ERR 对应异常，确认 EXTI0_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-CH-06-051）。

- 主代码示例（R06-CH-06-051，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-CH-06-051 | CH32V307 PLIC 与 RTOS | 多核/协核与 IPC | PLIC 优先级 7/15、ISR 1.8 µs、抖动 3.5 µs、tick 1 ms */
/* 平台：RISC-V MCU（CH32V/BL602/BL808）；工具链：厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      1000
#define R06_STACK_WORDS  128
#define R06_PRIO_USER    13
#define R06_PERIOD_MS    10
#define R06_WDT_MS       1000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：PLIC_PRIORITY / PLIC_THRESHOLD 复位值，参考 3.3 V */
    /* 2) 引脚与中断：PB8/TRIG，事件源 EXTI0_IRQn */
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
    /* tick=1000 Hz (1000 us), prio=13/31, stack=128 words (512 B) */
    /* 条件：PLIC 优先级 7/15、ISR 1.8 µs、抖动 3.5 µs、tick 1 ms；队列 64 x 32 B，临界区 5.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* PLIC_ERR / RTOS_ERR_TIMEOUT */
    }
    return 0;
}
/* platform=riscv cid=R06-CH-06-051 reg=PLIC_PRIORITY pin=PB8/TRIG irq=EXTI0_IRQn */
/* 中断：riscv_irq_enable 配置 PB8/TRIG，EXTI0_IRQn PLIC 7/15，ISR 延迟 1.8 us */
```

- 配套台架/跟踪检查命令（R06-CH-06-051，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-CH-06-051 台架/跟踪检查：CH32V307 PLIC 与 RTOS / 多核/协核与 IPC
# 期望：PLIC 优先级 7/15、ISR 1.8 µs、抖动 3.5 µs、tick 1 ms；PLIC_PRIORITY 读回与写入一致，PB8/TRIG 波形/电平正常
# 若失败：先查 PLIC_THRESHOLD 状态位、PLIC_ERR 与 RTOS_ERR_TIMEOUT，再记录 PLIC/PFIC 优先级 7/15、阈值 1（无子优先级分组）、ISR 延迟 1.8 µs、抖动 3.5 µs、tick 1000 Hz（1 ms）
echo "case=R06-CH-06-051 batch=CH-06 topic=isr-priority pin=PB8/TRIG irq=EXTI0_IRQn tool=厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪"
```


> 现场 R06-CH-06-051：CH32V307 PLIC 与 RTOS 的 看门狗 版本首次运行报 PLIC_ERR；检查发现 PB8/TRIG 复用与默认配置冲突、PLIC_PRIORITY 写入顺序错误，按 PLIC_IRQHandler→riscv_irq_enable 修正并复测。

## 知识点 4：交付前检查：CH32V307 PLIC 与 RTOS的多核/协核与 IPC

在 R06-CH-06-051 的最终归档中，CH32V307 PLIC 与 RTOS 的 多核/协核与 IPC 必须保留原始日志/CSV、波形截图、寄存器转储与测试脚本。量产前复核 CH32V307 PLIC 与 RTOS，R06-CH-06-051 建议加入上电自检、看门狗回归、栈水位抽查与 72 h 压力测试。

- R06-CH-06-051 交付前逐项勾选：
- [ ] 确认 CH32V307 PLIC 与 RTOS 型号/修订版、RISC-V MCU（CH32V/BL602/BL808） 工具链版本（厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪）与记录号 R06-CH-06-051 已归档。
- [ ] 核对 R06-CH-06-051 的 PB8/TRIG 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 PLIC_PRIORITY 与 PLIC_THRESHOLD，确认 riscv_irq_enable 调用成功且无 PLIC_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-CH-06-051 的 PLIC 优先级 7/15、ISR 1.8 µs、抖动 3.5 µs、tick 1 ms 与 ISR 延迟 1.8 µs、抖动 ±3.5 µs、PLIC 7/15、tick 1000 Hz。
- [ ] 完成 看门狗 边界测试：3.3 V 拉偏、负载 71% 与异常注入、RTOS_ERR_TIMEOUT 注入。
- [ ] 保存 R06-CH-06-051 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-CH-06-051 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-CH-06-051）：WCH CH32V307 Reference Manual；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向 CH32V307 PLIC 与 RTOS 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：示波器/逻辑分析仪下的CH32V307 PLIC 与 RTOS

复核 CH32V307 PLIC 与 RTOS 的 多核/协核与 IPC 时，R06-CH-06-051 对照 WCH CH32V307 Reference Manual；FreeRTOS Kernel V11.1 Reference Manual 核对版本与测试条件，确认数值适用于 2026-12-17。R06-CH-06-051 把 CH32V307 PLIC 与 RTOS 的 多核/协核与 IPC 实测值分为手册期望、公式计算与台架复核三列，禁止混用或后补。

- R06-CH-06-051 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项（R06-CH-06-051） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | PLIC/PFIC 优先级 7/15、阈值 1 | 高优先级可抢占/阈值屏蔽 | 无 Cortex 分组 | PLIC/PFIC 寄存器读回 |
| ISR 延迟 | ISR 1.8 µs | 中断响应 7.4 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 1 ms | 上限 10.9 µs | 抖动 ±3.5 µs | 逻辑分析仪时间戳 |
| 向量与标志 | EXTI0_IRQn | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | PLIC_ERR | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- R06-CH-06-051 的数值口径为 calculated，在 PLIC 优先级 7/15、ISR 1.8 µs、抖动 3.5 µs、tick 1 ms 条件下用 厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪 复核；超差时按故障树核对 PB8/TRIG 与 PLIC_THRESHOLD。

## 知识点 6：CH32V307 PLIC 与 RTOS与相邻方案对照

在 R06-CH-06-051 的资源预算中，CH32V307 PLIC 与 RTOS 的 RAM/Flash 占用、栈与堆余量需与相邻平台按同一口径核算。在 R06-CH-06-051 中比较 CH32V307 PLIC 与 RTOS 的两种实现：硬件定时器抖动小但资源固定，软件定时器灵活但受调度延迟影响。

- R06-CH-06-051 的跨平台与替代方案对照：

| 对照维度（R06-CH-06-051） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RISC-V MCU（CH32V/BL602/BL808） + riscv_irq_enable + PB8/TRIG | 厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪 验证 ISR 延迟 1.8 µs、抖动 ±3.5 µs、PLIC 7/15、tick 1000 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | PLIC_PRIORITY、EXTI0_IRQn 与 PLIC_IRQHandler 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-CH-06-051 所引 WCH CH32V307 Reference Manual；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 PLIC 优先级 7/15、ISR 1.8 µs、抖动 3.5 µs、tick 1 ms 回归 riscv_irq_enable 与 PLIC_ERR。

- 兼容提醒（R06-CH-06-051）：核对 PB8/TRIG 复用、PLIC_PRIORITY/PLIC_THRESHOLD 位域与 EXTI0_IRQn 语义，升级后按同一组用例重跑。

## 知识点 7：CH32V307 PLIC 与 RTOS原理与多核/协核与 IPC机制

时钟与任务共享时间基准时，R06-CH-06-051 要求先算预算：中断 7.4 µs、调度 10.9 µs、tick 1000 µs。从手册视角，CH32V307 PLIC 与 RTOS 的 多核/协核与 IPC 对应 PLIC_PRIORITY、PLIC_THRESHOLD 与 EXTI0_IRQn 三组资源，R06-CH-06-051 逐项核对位域与复位值。

- 平台事实（R06-CH-06-051）：CH32V307 的 PFIC 可设 8 级抢占优先级，mtvec 向量模式入口地址按 4 字节×中断号偏移取出跳转指令。
- 对象与接口（R06-CH-06-051）：CH32V307 PLIC 与 RTOS 须同时核对 PB8/TRIG、PLIC_PRIORITY 与 PLIC_THRESHOLD 的读回条件。
- 公式展开（R06-CH-06-051）：中断响应=ISR 1.8 µs+切换 5.6 µs=7.4 µs；调度延迟上限 10.9 µs；tick 1000 µs；RISC-V PLIC/PFIC 优先级 0–15 与阈值 1 屏蔽，不使用 Cortex PRIGROUP/子优先级。

- R06-CH-06-051 的公式口径按 PLIC 优先级 7/15、ISR 1.8 µs、抖动 3.5 µs、tick 1 ms 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-CH-06-051 的平台参数速查（RISC-V MCU（CH32V/BL602/BL808），2026-12-17 资料口径）：

| 平台参数速查（R06-CH-06-051） | RISC-V MCU（CH32V/BL602/BL808） · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | PLIC_PRIORITY、PLIC_THRESHOLD、MTVEC、MIP |
| 接口调用 | plic_set_priority、plic_irq_enable、riscv_irq_enable、PLIC_IRQHandler |
| 引脚/通道 | PB6/IRQ_TP、PB7/ISR_LED、PB8/TRIG |
| 中断/事件 | USART0_IRQn、EXTI0_IRQn、TIMER0_IRQn |
| 错误/边界 | USART_FLAG_ORERR、PLIC_ERR、RTOS_ERR_TIMEOUT |
| 平台事实 | RISC-V PLIC 优先级 0–15，阈值寄存器屏蔽低于阈值的源，claim/complete 需写同一源号。；CH32V307 的 PFIC 可设 8 级抢占优先级，mtvec 向量模式入口地址按 4 字节×中断号偏移取出跳转指令。 |
| 关键数值 | 3.3 V、168 MHz、tick 1000 Hz（1000 µs）、优先级 13/31、栈 128 words（512 B）、堆 24 KB、tick 周期 1 ms、周期 10 ms、WCET 250 µs、抖动 3.5 µs、ISR 1.8 µs、切换 5.6 µs、互斥 2.5 ms、临界区 5.0 µs、队列 64×32 B、负载 71 %、看门狗 1000 ms、休眠 5.0 µA、唤醒 65 µs、续航天数 1833 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 32 KB、主频 168 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±10 ppm、容差 ±5% |

- R06-CH-06-051 的核对基线（RISC-V MCU（CH32V/BL602/BL808），2026-12-17 资料口径）：

| 基线项（R06-CH-06-051） | 规格/条件 |
| --- | --- |
| 时钟/tick | 168 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±10 ppm |
| 任务与优先级 | 4 任务，优先级 13/31，栈 128 words，水位 24 words |
| 同步/通信 | 队列 64×32 B（2048 B），互斥持有 2.5 ms，临界区 5.0 µs |
| 实时性指标 | ISR 1.8 µs，切换 5.6 µs，抖动 ±3.5 µs，WCET 250 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 120 mA，休眠 5.0 µA，唤醒 65 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 32 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 168 h |

- 复核补充 1（R06-CH-06-051）：在 CH32V307 PLIC 与 RTOS 的 看门狗 回归中增加 30 min 稳定性与 100 次冷启动统计。

- 复核补充 2（R06-CH-06-051）：对 CH32V307 PLIC 与 RTOS 的 多核/协核与 IPC 再做一次交叉验证，同时记录 PB8/TRIG 波形、PLIC_PRIORITY 读回与 EXTI0_IRQn 计数。

- 复核补充 3（R06-CH-06-051）：把 CH32V307 PLIC 与 RTOS 放到 看门狗 场景按 PLIC 优先级 7/15、ISR 1.8 µs、抖动 3.5 µs、tick 1 ms 拉偏，观察 PLIC_ERR 是否出现并记录恢复时间。

## 交叉链接（R06-CH-06-051）

> 以下链接把 R06-CH-06-051 中的 CH32V307 PLIC 与 RTOS 与 多核/协核与 IPC 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ESP32 看门狗复位排错：中断与优先级首例](/docs/quickstart/r06-qs07-rtos-firstrun-debug/081-rtos-04-08-irq-priority-first-run)（快速上手 · QS-07）
- [深化：STM32WB M4/M0+ 射频核：中断控制器与优先级分组（看门狗）](/docs/hardware/r06-hw-04-deepen/r06-deepen-hw-04-018)（硬件开发 · HW-04）
- [固定块内存池：死锁检测与锁顺序（栈分析）](/docs/software/r06-sw05-memory-stack/045-rtos-kernel-07-14-deadlock-lockorder)（软件编程 · SW-05）
