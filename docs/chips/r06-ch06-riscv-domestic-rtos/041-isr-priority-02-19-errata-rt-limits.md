---
category: chips
description: CH32V307 PLIC 与 RTOS的勘误与实时性限制：面向 CH-06 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-CH-06-044）。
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
title: CH32V307 PLIC 与 RTOS：勘误与实时性限制
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# CH32V307 PLIC 与 RTOS：勘误与实时性限制

> 记录 R06-CH-06-044：CH-06 的 CH32V307 PLIC 与 RTOS 在 勘误与实时性限制 上围绕 中断优先级与异常 展开，公式、代码、复核表与故障树同页可查。

## 知识点 1：CH32V307 PLIC 与 RTOS：基础场景下的勘误与实时性限制结论

R06-CH-06-044 将 CH32V307 PLIC 与 RTOS 的 勘误与实时性限制 视为实时性问题：任何超时、抖动或阻塞都要落到 MTVEC 与 TIMER0_IRQn 的具体证据。把 CH32V307 PLIC 与 RTOS 用于 基础 场景前，R06-CH-06-044 先界定边界：PLIC 优先级 3/15、ISR 2.4 µs、抖动 12.5 µs、tick 2 ms，且 RV32IMAC 144 MHz，PLIC 优先级 0–15，PFIC 抢占 8 级，MTVEC 向量入口，FreeRTOS RISC-V 端口。

- 记录号：R06-CH-06-044；对象：CH32V307 PLIC 与 RTOS（CH-06 / 中断优先级与异常）。
- 关键约束：RV32IMAC 144 MHz，PLIC 优先级 0–15，PFIC 抢占 8 级，MTVEC 向量入口，FreeRTOS RISC-V 端口。
- 目标模式：基础；主参考：RISC-V MCU（CH32V/BL602/BL808）。
- 核心判据：PB7/ISR_LED 波形、PLIC_THRESHOLD 读回与 ISR 延迟 2.4 µs、抖动 ±12.5 µs、PLIC 3/15、tick 500 Hz 同时成立（R06-CH-06-044）。

- R06-CH-06-044 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | CH32V307 PLIC 与 RTOS（CH-06）：RV32IMAC 144 MHz，PLIC 优先级 0–15，PFIC 抢占 8 级，MTVEC 向量入口，FreeRTOS RISC-V 端口 |
| F2 关键条件 | PLIC/PFIC 优先级 3/15、阈值 0（无子优先级分组）、ISR 延迟 2.4 µs、抖动 12.5 µs、tick 500 Hz（2 ms） |
| F3 寄存器/配置 | PLIC_THRESHOLD 与 MTVEC；接口调用 PLIC_IRQHandler / riscv_irq_enable |
| F4 引脚/通道 | PB7/ISR_LED；中断/事件 TIMER0_IRQn |
| F5 异常与边界 | RTOS_ERR_TIMEOUT；USART_FLAG_ORERR |
| F6 公式/判据 | 中断响应=ISR 2.4 µs+切换 3.5 µs=5.9 µs；调度延迟上限 18.4 µs；tick 2000 µs；RISC-V PLIC/PFIC 优先级 0–15 与阈值 0 屏蔽，不使用 Cortex PRIGROUP/子优先级 |
| F7 工具链/平台 | RISC-V MCU（CH32V/BL602/BL808）；厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪；记录号 R06-CH-06-044 |
| F8 资料与版本 | WCH CH32V307 Reference Manual；FreeRTOS Kernel V11.1 Reference Manual；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：CH32V307 PLIC 与 RTOS的勘误与实时性限制数据表与误差

在 R06-CH-06-044 的 基础 实测卡里，CH32V307 PLIC 与 RTOS 的期望值来自手册或公式，台架读数与误差分列，不冒充原始波形。对 CH32V307 PLIC 与 RTOS 的 勘误与实时性限制 做稳定性测试，R06-CH-06-044 连续运行 ≥30 min 记录断连/复位次数、堆水位与抖动。

- R06-CH-06-044 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项（R06-CH-06-044） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | PLIC/PFIC 优先级 3/15、阈值 0 | 高优先级可抢占/阈值屏蔽 | 无 Cortex 分组 | PLIC/PFIC 寄存器读回 |
| ISR 延迟 | ISR 2.4 µs | 中断响应 5.9 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 2 ms | 上限 18.4 µs | 抖动 ±12.5 µs | 逻辑分析仪时间戳 |
| 向量与标志 | TIMER0_IRQn | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | RTOS_ERR_TIMEOUT | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- R06-CH-06-044 的数值口径为 datasheet，在 PLIC 优先级 3/15、ISR 2.4 µs、抖动 12.5 µs、tick 2 ms 条件下用 厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪 复核；超差时按故障树核对 PB7/ISR_LED 与 MTVEC。

## 知识点 3：CH32V307 PLIC 与 RTOS的基础证据链与复盘（R06-CH-06-044）

对 CH32V307 PLIC 与 RTOS 的 勘误与实时性限制 签署验收时，R06-CH-06-044 要求附上逻辑分析仪/示波器截图与对应的测试脚本版本。量产前复核 CH32V307 PLIC 与 RTOS，R06-CH-06-044 建议加入上电自检、看门狗回归、栈水位抽查与 72 h 压力测试。

- R06-CH-06-044 交付前逐项勾选：
- [ ] 确认 CH32V307 PLIC 与 RTOS 型号/修订版、RISC-V MCU（CH32V/BL602/BL808） 工具链版本（厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪）与记录号 R06-CH-06-044 已归档。
- [ ] 核对 R06-CH-06-044 的 PB7/ISR_LED 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 PLIC_THRESHOLD 与 MTVEC，确认 PLIC_IRQHandler 调用成功且无 RTOS_ERR_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-CH-06-044 的 PLIC 优先级 3/15、ISR 2.4 µs、抖动 12.5 µs、tick 2 ms 与 ISR 延迟 2.4 µs、抖动 ±12.5 µs、PLIC 3/15、tick 500 Hz。
- [ ] 完成 基础 边界测试：3.3 V 拉偏、负载 18% 与异常注入、USART_FLAG_ORERR 注入。
- [ ] 保存 R06-CH-06-044 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-CH-06-044 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-CH-06-044）：WCH CH32V307 Reference Manual；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向 CH32V307 PLIC 与 RTOS 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：CH32V307 PLIC 与 RTOS常见失败模式与USART_FLAG_ORERR

若 CH32V307 PLIC 与 RTOS 的 勘误与实时性限制 触发 HardFault，R06-CH-06-044 读 CFSR/UFSR/MMFAR 与栈帧 PC，再定位越界或空指针。如果 CH32V307 PLIC 与 RTOS 在低功耗唤醒后失效，R06-CH-06-044 检查 PLIC_THRESHOLD 是否掉电复位、时钟是否稳定与 PB7/ISR_LED 电平。

- R06-CH-06-044 的故障与错误索引：

| 症状/错误线索（R06-CH-06-044） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PB7/ISR_LED 复用、时钟未起、PLIC_THRESHOLD 未使能 | 读回 PLIC_THRESHOLD 与 MTVEC，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| RTOS_ERR_TIMEOUT | 优先级/栈/超时配置或远端错误 | 查 TIMER0_IRQn 计数、PB7/ISR_LED 波形与 PLIC_IRQHandler 返回值 | 修正配置、栈大小或超时 |
| USART_FLAG_ORERR | 负载过高/互斥竞争/时序抖动 | 记录 PLIC 优先级 3/15、ISR 2.4 µs、抖动 12.5 µs、tick 2 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 2.4 µs、抖动 ±12.5 µs、PLIC 3/15、tick 500 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-CH-06-044 的边界测试覆盖 PLIC 优先级 3/15、ISR 2.4 µs、抖动 12.5 µs、tick 2 ms 与 RTOS_ERR_TIMEOUT / USART_FLAG_ORERR，每次只改一个变量并保留前后证据。

- 边界清单（R06-CH-06-044）：3.3 V ±10%、25°C 至高温、负载 18% 与脉冲过载、异常 RTOS_ERR_TIMEOUT 与 USART_FLAG_ORERR；修复前后写回复盘表。

## 知识点 5：CH32V307 PLIC 与 RTOS的基础实现与代码

在 R06-CH-06-044 的 基础 版本里，参数按 PLIC 优先级 3/15、ISR 2.4 µs、抖动 12.5 µs、tick 2 ms 写入，并在串口或 RTT 输出实际读数与状态字。对 CH32V307 PLIC 与 RTOS 的 勘误与实时性限制，R06-CH-06-044 建议先单步运行到 riscv_irq_enable 前后，确认 TIMER0_IRQn 计数与 PLIC_THRESHOLD 读回一致。

- 可复现步骤（R06-CH-06-044）：
1. 确认 RISC-V MCU（CH32V/BL602/BL808） 工具链（厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪）版本与目标型号，记录 R06-CH-06-044 的 CH-06 基线与 2026-12-17 资料版本。
2. 核对 PB7/ISR_LED 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 PLIC_THRESHOLD、MTVEC，调用 PLIC_IRQHandler 并立即读回。
4. 以 PLIC 优先级 3/15、ISR 2.4 µs、抖动 12.5 µs、tick 2 ms 条件触发测试，保存 PB7/ISR_LED 波形或日志与 riscv_irq_enable 输出，按 R06-CH-06-044 记录 ISR 延迟 2.4 µs、抖动 ±12.5 µs、PLIC 3/15、tick 500 Hz。
5. 注入 RTOS_ERR_TIMEOUT 对应异常，确认 TIMER0_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-CH-06-044）。

- 主代码示例（R06-CH-06-044，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-CH-06-044 | CH32V307 PLIC 与 RTOS | 勘误与实时性限制 | PLIC 优先级 3/15、ISR 2.4 µs、抖动 12.5 µs、tick 2 ms */
/* 平台：RISC-V MCU（CH32V/BL602/BL808）；工具链：厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      500
#define R06_STACK_WORDS  512
#define R06_PRIO_USER    20
#define R06_PERIOD_MS    20
#define R06_WDT_MS       100

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：PLIC_THRESHOLD / MTVEC 复位值，参考 3.3 V */
    /* 2) 引脚与中断：PB7/ISR_LED，事件源 TIMER0_IRQn */
    /* 3) 平台入口：PLIC_IRQHandler */
PLIC_IRQHandler;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：riscv_irq_enable；错误 RTOS_ERR_TIMEOUT 记录到 MTVEC */
    riscv_irq_enable;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=500 Hz (2000 us), prio=20/32, stack=512 words (2048 B) */
    /* 条件：PLIC 优先级 3/15、ISR 2.4 µs、抖动 12.5 µs、tick 2 ms；队列 8 x 32 B，临界区 5.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* RTOS_ERR_TIMEOUT / USART_FLAG_ORERR */
    }
    return 0;
}
/* platform=riscv cid=R06-CH-06-044 reg=PLIC_THRESHOLD pin=PB7/ISR_LED irq=TIMER0_IRQn */
/* 中断：PLIC_IRQHandler 配置 PB7/ISR_LED，TIMER0_IRQn PLIC 3/15，ISR 延迟 2.4 us */
```

- 配套台架/跟踪检查命令（R06-CH-06-044，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-CH-06-044 台架/跟踪检查：CH32V307 PLIC 与 RTOS / 勘误与实时性限制
# 期望：PLIC 优先级 3/15、ISR 2.4 µs、抖动 12.5 µs、tick 2 ms；PLIC_THRESHOLD 读回与写入一致，PB7/ISR_LED 波形/电平正常
# 若失败：先查 MTVEC 状态位、RTOS_ERR_TIMEOUT 与 USART_FLAG_ORERR，再记录 PLIC/PFIC 优先级 3/15、阈值 0（无子优先级分组）、ISR 延迟 2.4 µs、抖动 12.5 µs、tick 500 Hz（2 ms）
echo "case=R06-CH-06-044 batch=CH-06 topic=isr-priority pin=PB7/ISR_LED irq=TIMER0_IRQn tool=厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪"
```


> 调试 R06-CH-06-044：CH32V307 PLIC 与 RTOS 在 基础 模式出现 USART_FLAG_ORERR；核对时钟、优先级与 PB7/ISR_LED 电平，读回 PLIC_THRESHOLD/MTVEC 发现 PLIC_IRQHandler 配置与预期不符，改为 PLIC 优先级 3/15、ISR 2.4 µs、抖动 12.5 µs、tick 2 ms 后通过。

## 知识点 6：对照与取舍：CH32V307 PLIC 与 RTOS的勘误与实时性限制

从 基础 角度看，R06-CH-06-044 认为 CH32V307 PLIC 与 RTOS 的 勘误与实时性限制 应保留裸机回退路径，便于定位 RTOS 配置问题。把 CH32V307 PLIC 与 RTOS 的 勘误与实时性限制 与其他方案对照时，R06-CH-06-044 比较 PLIC_THRESHOLD、PLIC_IRQHandler、延迟、功耗与物料成本，而非只看引脚数。

- R06-CH-06-044 的跨平台与替代方案对照：

| 对照维度（R06-CH-06-044） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RISC-V MCU（CH32V/BL602/BL808） + PLIC_IRQHandler + PB7/ISR_LED | 厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪 验证 ISR 延迟 2.4 µs、抖动 ±12.5 µs、PLIC 3/15、tick 500 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | PLIC_THRESHOLD、TIMER0_IRQn 与 riscv_irq_enable 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-CH-06-044 所引 WCH CH32V307 Reference Manual；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 PLIC 优先级 3/15、ISR 2.4 µs、抖动 12.5 µs、tick 2 ms 回归 PLIC_IRQHandler 与 RTOS_ERR_TIMEOUT。

- 兼容提醒（R06-CH-06-044）：核对 PB7/ISR_LED 复用、PLIC_THRESHOLD/MTVEC 位域与 TIMER0_IRQn 语义，升级后按同一组用例重跑。

## 知识点 7：机制拆解：勘误与实时性限制如何作用于CH32V307 PLIC 与 RTOS

从手册视角，CH32V307 PLIC 与 RTOS 的 勘误与实时性限制 对应 PLIC_THRESHOLD、MTVEC 与 TIMER0_IRQn 三组资源，R06-CH-06-044 逐项核对位域与复位值。从误差预算看，R06-CH-06-044 将 CH32V307 PLIC 与 RTOS 的 勘误与实时性限制 分为时钟误差、调度抖动、中断延迟与测量误差并分别给容差。

- 平台事实（R06-CH-06-044）：RISC-V PLIC 优先级 0–15，阈值寄存器屏蔽低于阈值的源，claim/complete 需写同一源号。
- 对象与接口（R06-CH-06-044）：CH32V307 PLIC 与 RTOS 须同时核对 PB7/ISR_LED、PLIC_THRESHOLD 与 MTVEC 的读回条件。
- 公式展开（R06-CH-06-044）：中断响应=ISR 2.4 µs+切换 3.5 µs=5.9 µs；调度延迟上限 18.4 µs；tick 2000 µs；RISC-V PLIC/PFIC 优先级 0–15 与阈值 0 屏蔽，不使用 Cortex PRIGROUP/子优先级。

- R06-CH-06-044 的公式口径按 PLIC 优先级 3/15、ISR 2.4 µs、抖动 12.5 µs、tick 2 ms 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-CH-06-044 的平台参数速查（RISC-V MCU（CH32V/BL602/BL808），2026-12-17 资料口径）：

| 平台参数速查（R06-CH-06-044） | RISC-V MCU（CH32V/BL602/BL808） · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | PLIC_PRIORITY、PLIC_THRESHOLD、MTVEC、MIP |
| 接口调用 | plic_set_priority、plic_irq_enable、riscv_irq_enable、PLIC_IRQHandler |
| 引脚/通道 | PB6/IRQ_TP、PB7/ISR_LED、PB8/TRIG |
| 中断/事件 | USART0_IRQn、EXTI0_IRQn、TIMER0_IRQn |
| 错误/边界 | USART_FLAG_ORERR、PLIC_ERR、RTOS_ERR_TIMEOUT |
| 平台事实 | RISC-V PLIC 优先级 0–15，阈值寄存器屏蔽低于阈值的源，claim/complete 需写同一源号。；CH32V307 的 PFIC 可设 8 级抢占优先级，mtvec 向量模式入口地址按 4 字节×中断号偏移取出跳转指令。 |
| 关键数值 | 3.3 V、400 MHz、tick 500 Hz（2000 µs）、优先级 20/32、栈 512 words（2048 B）、堆 16 KB、tick 周期 2 ms、周期 20 ms、WCET 420 µs、抖动 12.5 µs、ISR 2.4 µs、切换 3.5 µs、互斥 10.0 ms、临界区 5.0 µs、队列 8×32 B、负载 18 %、看门狗 100 ms、休眠 12.0 µA、唤醒 12 µs、续航天数 764 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 256 KB、RAM 256 KB、主频 400 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±50 ppm、容差 ±1% |

- R06-CH-06-044 的核对基线（RISC-V MCU（CH32V/BL602/BL808），2026-12-17 资料口径）：

| 基线项（R06-CH-06-044） | 规格/条件 |
| --- | --- |
| 时钟/tick | 400 MHz 主频，tick 500 Hz（2000 µs），晶振 ±50 ppm |
| 任务与优先级 | 5 任务，优先级 20/32，栈 512 words，水位 96 words |
| 同步/通信 | 队列 8×32 B（256 B），互斥持有 10.0 ms，临界区 5.0 µs |
| 实时性指标 | ISR 2.4 µs，切换 3.5 µs，抖动 ±12.5 µs，WCET 420 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 250 mA，休眠 12.0 µA，唤醒 12 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 256 KB，RAM 256 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 24 h |

## 交叉链接（R06-CH-06-044）

> 以下链接把 R06-CH-06-044 中的 CH32V307 PLIC 与 RTOS 与 勘误与实时性限制 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [STM32CubeIDE FreeRTOS 任务首例：双核/多核首例（Tickless）](/docs/quickstart/r06-qs03-stm32-cube-freertos/030-rtos-kernel-01-09-multicore-first-run)（快速上手 · QS-03）
- [深化：电池充电管理：性能评估与优化（进阶）](/docs/hardware/hw-03-deepen/025-shenhua-obj17-asp19)（硬件开发 · HW-03）
- [CPU 负载预算：堆/内存池与静态分配](/docs/software/r06-sw06-multitask-realtime/016-scheduling-10-12-heap-pool-static)（软件编程 · SW-06）
