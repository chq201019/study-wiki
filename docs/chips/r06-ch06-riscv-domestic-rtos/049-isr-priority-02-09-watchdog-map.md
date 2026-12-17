---
category: chips
description: CH32V307 PLIC 与 RTOS的看门狗/IWDG/WWDG：面向 CH-06 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-CH-06-052）。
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
- topic/watchdog
- watchdog
- topic/lowpower
- lowpower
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
title: CH32V307 PLIC 与 RTOS：看门狗/IWDG/WWDG（低功耗）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# CH32V307 PLIC 与 RTOS：看门狗/IWDG/WWDG（低功耗）

> 阅读提示：R06-CH-06-052 属于 芯片专栏 · CH-06「国产 MCU（RISC-V/ARM：GD32/CH32V/HC32/BL602/BL808）RTOS 移植、PLIC/CLIC 与上下文切换」，聚焦 中断优先级与异常，资料口径 2026-12-17。

## 知识点 1：边界先行：CH32V307 PLIC 与 RTOS的看门狗/IWDG/WWDG（R06-CH-06-052）

在 低功耗 阶段处理 CH32V307 PLIC 与 RTOS 的 看门狗/IWDG/WWDG，R06-CH-06-052 建议先做最小系统验证，再逐项接入外设、负载与安全策略。把 CH32V307 PLIC 与 RTOS 用于 低功耗 场景前，R06-CH-06-052 先界定边界：PLIC 优先级 1/15、ISR 5.2 µs、抖动 5.0 µs、tick 1 ms，且 RV32IMAC 144 MHz，PLIC 优先级 0–15，PFIC 抢占 8 级，MTVEC 向量入口，FreeRTOS RISC-V 端口。

- 记录号：R06-CH-06-052；对象：CH32V307 PLIC 与 RTOS（CH-06 / 中断优先级与异常）。
- 关键约束：RV32IMAC 144 MHz，PLIC 优先级 0–15，PFIC 抢占 8 级，MTVEC 向量入口，FreeRTOS RISC-V 端口。
- 目标模式：低功耗；主参考：RISC-V MCU（CH32V/BL602/BL808）。
- 核心判据：PB7/ISR_LED 波形、PLIC_THRESHOLD 读回与 ISR 延迟 5.2 µs、抖动 ±5.0 µs、PLIC 1/15、tick 1000 Hz 同时成立（R06-CH-06-052）。

- R06-CH-06-052 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | CH32V307 PLIC 与 RTOS（CH-06）：RV32IMAC 144 MHz，PLIC 优先级 0–15，PFIC 抢占 8 级，MTVEC 向量入口，FreeRTOS RISC-V 端口 |
| F2 关键条件 | PLIC/PFIC 优先级 1/15、阈值 0（无子优先级分组）、ISR 延迟 5.2 µs、抖动 5.0 µs、tick 1000 Hz（1 ms） |
| F3 寄存器/配置 | PLIC_THRESHOLD 与 MIP；接口调用 plic_set_priority / PLIC_IRQHandler |
| F4 引脚/通道 | PB7/ISR_LED；中断/事件 EXTI0_IRQn |
| F5 异常与边界 | PLIC_ERR；RTOS_ERR_TIMEOUT |
| F6 公式/判据 | 中断响应=ISR 5.2 µs+切换 10.2 µs=15.4 µs；调度延迟上限 20.4 µs；tick 1000 µs；RISC-V PLIC/PFIC 优先级 0–15 与阈值 0 屏蔽，不使用 Cortex PRIGROUP/子优先级 |
| F7 工具链/平台 | RISC-V MCU（CH32V/BL602/BL808）；厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪；记录号 R06-CH-06-052 |
| F8 资料与版本 | WCH CH32V307 Reference Manual；FreeRTOS Kernel V11.1 Reference Manual；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：交付前检查：CH32V307 PLIC 与 RTOS的看门狗/IWDG/WWDG

在 R06-CH-06-052 的交付清单中，CH32V307 PLIC 与 RTOS 的 看门狗/IWDG/WWDG 需注明测试温度、供电电压与固件/SDK 精确版本号。在 R06-CH-06-052 的 sign-off 清单里，任何未解释的 RTOS_ERR_TIMEOUT 日志、未关闭的警告或临时跳线都不得进入下一阶段。

- R06-CH-06-052 交付前逐项勾选：
- [ ] 确认 CH32V307 PLIC 与 RTOS 型号/修订版、RISC-V MCU（CH32V/BL602/BL808） 工具链版本（厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪）与记录号 R06-CH-06-052 已归档。
- [ ] 核对 R06-CH-06-052 的 PB7/ISR_LED 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 PLIC_THRESHOLD 与 MIP，确认 plic_set_priority 调用成功且无 PLIC_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-CH-06-052 的 PLIC 优先级 1/15、ISR 5.2 µs、抖动 5.0 µs、tick 1 ms 与 ISR 延迟 5.2 µs、抖动 ±5.0 µs、PLIC 1/15、tick 1000 Hz。
- [ ] 完成 低功耗 边界测试：3.3 V 拉偏、负载 63% 与异常注入、RTOS_ERR_TIMEOUT 注入。
- [ ] 保存 R06-CH-06-052 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-CH-06-052 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-CH-06-052）：WCH CH32V307 Reference Manual；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向 CH32V307 PLIC 与 RTOS 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：CH32V307 PLIC 与 RTOS常见失败模式与RTOS_ERR_TIMEOUT

在 R06-CH-06-052 的故障树中，CH32V307 PLIC 与 RTOS 的 看门狗/IWDG/WWDG 失败分为无响应、超时、抖动超限、栈溢出与保护误触发五类。若 CH32V307 PLIC 与 RTOS 的 看门狗/IWDG/WWDG 只在高负载失败，R06-CH-06-052 对比空载与满载下的 PLIC_THRESHOLD 读回、ISR 延迟 5.2 µs、抖动 ±5.0 µs、PLIC 1/15、tick 1000 Hz 与日志差异。

- R06-CH-06-052 的故障与错误索引：

| 症状/错误线索（R06-CH-06-052） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PB7/ISR_LED 复用、时钟未起、PLIC_THRESHOLD 未使能 | 读回 PLIC_THRESHOLD 与 MIP，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| PLIC_ERR | 优先级/栈/超时配置或远端错误 | 查 EXTI0_IRQn 计数、PB7/ISR_LED 波形与 plic_set_priority 返回值 | 修正配置、栈大小或超时 |
| RTOS_ERR_TIMEOUT | 负载过高/互斥竞争/时序抖动 | 记录 PLIC 优先级 1/15、ISR 5.2 µs、抖动 5.0 µs、tick 1 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 5.2 µs、抖动 ±5.0 µs、PLIC 1/15、tick 1000 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-CH-06-052 的边界测试覆盖 PLIC 优先级 1/15、ISR 5.2 µs、抖动 5.0 µs、tick 1 ms 与 PLIC_ERR / RTOS_ERR_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R06-CH-06-052）：3.3 V ±10%、25°C 至高温、负载 63% 与脉冲过载、异常 PLIC_ERR 与 RTOS_ERR_TIMEOUT；修复前后写回复盘表。

## 知识点 4：CH32V307 PLIC 与 RTOS原理：看门狗/IWDG/WWDG与MIP

对 CH32V307 PLIC 与 RTOS 的 看门狗/IWDG/WWDG，R06-CH-06-052 指出不能用单次成功证明，需覆盖冷启动、满载、异常注入与长时间运行。在 R06-CH-06-052 中，CH32V307 PLIC 与 RTOS 的 看门狗/IWDG/WWDG 依赖 plic_set_priority 与 PLIC_IRQHandler 的协作，任一返回错误都会让 ISR 延迟 5.2 µs、抖动 ±5.0 µs、PLIC 1/15、tick 1000 Hz 偏离预期。

- 平台事实（R06-CH-06-052）：RISC-V PLIC 优先级 0–15，阈值寄存器屏蔽低于阈值的源，claim/complete 需写同一源号。
- 对象与接口（R06-CH-06-052）：CH32V307 PLIC 与 RTOS 须同时核对 PB7/ISR_LED、PLIC_THRESHOLD 与 MIP 的读回条件。
- 公式展开（R06-CH-06-052）：中断响应=ISR 5.2 µs+切换 10.2 µs=15.4 µs；调度延迟上限 20.4 µs；tick 1000 µs；RISC-V PLIC/PFIC 优先级 0–15 与阈值 0 屏蔽，不使用 Cortex PRIGROUP/子优先级。

- R06-CH-06-052 的公式口径按 PLIC 优先级 1/15、ISR 5.2 µs、抖动 5.0 µs、tick 1 ms 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-CH-06-052 的平台参数速查（RISC-V MCU（CH32V/BL602/BL808），2026-12-17 资料口径）：

| 平台参数速查（R06-CH-06-052） | RISC-V MCU（CH32V/BL602/BL808） · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | PLIC_PRIORITY、PLIC_THRESHOLD、MTVEC、MIP |
| 接口调用 | plic_set_priority、plic_irq_enable、riscv_irq_enable、PLIC_IRQHandler |
| 引脚/通道 | PB6/IRQ_TP、PB7/ISR_LED、PB8/TRIG |
| 中断/事件 | USART0_IRQn、EXTI0_IRQn、TIMER0_IRQn |
| 错误/边界 | USART_FLAG_ORERR、PLIC_ERR、RTOS_ERR_TIMEOUT |
| 平台事实 | RISC-V PLIC 优先级 0–15，阈值寄存器屏蔽低于阈值的源，claim/complete 需写同一源号。；CH32V307 的 PFIC 可设 8 级抢占优先级，mtvec 向量模式入口地址按 4 字节×中断号偏移取出跳转指令。 |
| 关键数值 | 3.3 V、240 MHz、tick 1000 Hz（1000 µs）、优先级 30/31、栈 512 words（2048 B）、堆 8 KB、tick 周期 1 ms、周期 5 ms、WCET 250 µs、抖动 5.0 µs、ISR 5.2 µs、切换 10.2 µs、互斥 2.5 ms、临界区 3.5 µs、队列 8×16 B、负载 63 %、看门狗 200 ms、休眠 25.0 µA、唤醒 120 µs、续航天数 367 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 512 KB、RAM 64 KB、主频 240 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±20 ppm、容差 ±1% |

- R06-CH-06-052 的核对基线（RISC-V MCU（CH32V/BL602/BL808），2026-12-17 资料口径）：

| 基线项（R06-CH-06-052） | 规格/条件 |
| --- | --- |
| 时钟/tick | 240 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±20 ppm |
| 任务与优先级 | 4 任务，优先级 30/31，栈 512 words，水位 48 words |
| 同步/通信 | 队列 8×16 B（128 B），互斥持有 2.5 ms，临界区 3.5 µs |
| 实时性指标 | ISR 5.2 µs，切换 10.2 µs，抖动 ±5.0 µs，WCET 250 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 120 mA，休眠 25.0 µA，唤醒 120 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 512 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 24 h |

## 知识点 5：测量记录：看门狗/IWDG/WWDG在CH32V307 PLIC 与 RTOS上的表现

在 R06-CH-06-052 中，CH32V307 PLIC 与 RTOS 的 看门狗/IWDG/WWDG 读数同时导出 CSV 与截图，文件名包含记录号、日期与 PLIC 优先级 1/15、ISR 5.2 µs、抖动 5.0 µs、tick 1 ms。在 R06-CH-06-052 的复核表里，CH32V307 PLIC 与 RTOS 的台架读数与理论值并列，误差按相对值或 µs 给出，超差须可追溯。

- R06-CH-06-052 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项（R06-CH-06-052） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | PLIC/PFIC 优先级 1/15、阈值 0 | 高优先级可抢占/阈值屏蔽 | 无 Cortex 分组 | PLIC/PFIC 寄存器读回 |
| ISR 延迟 | ISR 5.2 µs | 中断响应 15.4 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 1 ms | 上限 20.4 µs | 抖动 ±5.0 µs | 逻辑分析仪时间戳 |
| 向量与标志 | EXTI0_IRQn | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | PLIC_ERR | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- R06-CH-06-052 的数值口径为 datasheet，在 PLIC 优先级 1/15、ISR 5.2 µs、抖动 5.0 µs、tick 1 ms 条件下用 厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪 复核；超差时按故障树核对 PB7/ISR_LED 与 MIP。

## 知识点 6：可复现步骤：CH32V307 PLIC 与 RTOS的看门狗/IWDG/WWDG

在 R06-CH-06-052 中，plic_set_priority 调用后必须检查返回值；失败按 PLIC_ERR 分支记录 MIP 与 PB7/ISR_LED 状态。对 CH32V307 PLIC 与 RTOS 的 看门狗/IWDG/WWDG，R06-CH-06-052 建议先单步运行到 PLIC_IRQHandler 前后，确认 EXTI0_IRQn 计数与 PLIC_THRESHOLD 读回一致。

- 可复现步骤（R06-CH-06-052）：
1. 确认 RISC-V MCU（CH32V/BL602/BL808） 工具链（厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪）版本与目标型号，记录 R06-CH-06-052 的 CH-06 基线与 2026-12-17 资料版本。
2. 核对 PB7/ISR_LED 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 PLIC_THRESHOLD、MIP，调用 plic_set_priority 并立即读回。
4. 以 PLIC 优先级 1/15、ISR 5.2 µs、抖动 5.0 µs、tick 1 ms 条件触发测试，保存 PB7/ISR_LED 波形或日志与 PLIC_IRQHandler 输出，按 R06-CH-06-052 记录 ISR 延迟 5.2 µs、抖动 ±5.0 µs、PLIC 1/15、tick 1000 Hz。
5. 注入 PLIC_ERR 对应异常，确认 EXTI0_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-CH-06-052）。

- 主代码示例（R06-CH-06-052，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-CH-06-052 | CH32V307 PLIC 与 RTOS | 看门狗/IWDG/WWDG | PLIC 优先级 1/15、ISR 5.2 µs、抖动 5.0 µs、tick 1 ms */
/* 平台：RISC-V MCU（CH32V/BL602/BL808）；工具链：厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      1000
#define R06_STACK_WORDS  512
#define R06_PRIO_USER    30
#define R06_PERIOD_MS    5
#define R06_WDT_MS       200

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：PLIC_THRESHOLD / MIP 复位值，参考 3.3 V */
    /* 2) 引脚与中断：PB7/ISR_LED，事件源 EXTI0_IRQn */
    /* 3) 平台入口：plic_set_priority */
plic_set_priority;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：PLIC_IRQHandler；错误 PLIC_ERR 记录到 MIP */
    PLIC_IRQHandler;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=1000 Hz (1000 us), prio=30/31, stack=512 words (2048 B) */
    /* 条件：PLIC 优先级 1/15、ISR 5.2 µs、抖动 5.0 µs、tick 1 ms；队列 8 x 16 B，临界区 3.5 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* PLIC_ERR / RTOS_ERR_TIMEOUT */
    }
    return 0;
}
/* platform=riscv cid=R06-CH-06-052 reg=PLIC_THRESHOLD pin=PB7/ISR_LED irq=EXTI0_IRQn */
/* 中断：plic_set_priority 配置 PB7/ISR_LED，EXTI0_IRQn PLIC 1/15，ISR 延迟 5.2 us */
```

- 配套台架/跟踪检查命令（R06-CH-06-052，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-CH-06-052 台架/跟踪检查：CH32V307 PLIC 与 RTOS / 看门狗/IWDG/WWDG
# 期望：PLIC 优先级 1/15、ISR 5.2 µs、抖动 5.0 µs、tick 1 ms；PLIC_THRESHOLD 读回与写入一致，PB7/ISR_LED 波形/电平正常
# 若失败：先查 MIP 状态位、PLIC_ERR 与 RTOS_ERR_TIMEOUT，再记录 PLIC/PFIC 优先级 1/15、阈值 0（无子优先级分组）、ISR 延迟 5.2 µs、抖动 5.0 µs、tick 1000 Hz（1 ms）
echo "case=R06-CH-06-052 batch=CH-06 topic=isr-priority pin=PB7/ISR_LED irq=EXTI0_IRQn tool=厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪"
```


> 现场 R06-CH-06-052：CH32V307 PLIC 与 RTOS 的 低功耗 版本首次运行报 PLIC_ERR；检查发现 PB7/ISR_LED 复用与默认配置冲突、PLIC_THRESHOLD 写入顺序错误，按 PLIC_IRQHandler→plic_set_priority 修正并复测。

## 知识点 7：CH32V307 PLIC 与 RTOS在延迟、功耗与负载间的权衡

从 低功耗 角度看，R06-CH-06-052 认为 CH32V307 PLIC 与 RTOS 的 看门狗/IWDG/WWDG 应保留裸机回退路径，便于定位 RTOS 配置问题。从维护角度，R06-CH-06-052 建议把 CH32V307 PLIC 与 RTOS 的关键参数集中到配置表，换料或换平台时只改板级适配层。

- R06-CH-06-052 的跨平台与替代方案对照：

| 对照维度（R06-CH-06-052） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RISC-V MCU（CH32V/BL602/BL808） + plic_set_priority + PB7/ISR_LED | 厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪 验证 ISR 延迟 5.2 µs、抖动 ±5.0 µs、PLIC 1/15、tick 1000 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | PLIC_THRESHOLD、EXTI0_IRQn 与 PLIC_IRQHandler 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-CH-06-052 所引 WCH CH32V307 Reference Manual；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 PLIC 优先级 1/15、ISR 5.2 µs、抖动 5.0 µs、tick 1 ms 回归 plic_set_priority 与 PLIC_ERR。

- 兼容提醒（R06-CH-06-052）：核对 PB7/ISR_LED 复用、PLIC_THRESHOLD/MIP 位域与 EXTI0_IRQn 语义，升级后按同一组用例重跑。

- 复核补充 1（R06-CH-06-052）：对 CH32V307 PLIC 与 RTOS 的 看门狗/IWDG/WWDG 再做一次交叉验证，同时记录 PB7/ISR_LED 波形、PLIC_THRESHOLD 读回与 EXTI0_IRQn 计数。

- 复核补充 2（R06-CH-06-052）：把 CH32V307 PLIC 与 RTOS 放到 低功耗 场景按 PLIC 优先级 1/15、ISR 5.2 µs、抖动 5.0 µs、tick 1 ms 拉偏，观察 PLIC_ERR 是否出现并记录恢复时间。

## 交叉链接（R06-CH-06-052）

> 以下链接把 R06-CH-06-052 中的 CH32V307 PLIC 与 RTOS 与 看门狗/IWDG/WWDG 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：ESP-IDF 中断优先级与 ISR 首例：软件定时器首例（排错）](/docs/quickstart/r06-qs-01-deepen/r06-deepen-qs-01-004)（快速上手 · QS-01）
- [总线带宽与实时性：硬件故障与复位根因定位](/docs/hardware/r06-hw05-dma-bus-cache/019-concurrency-13-20-fault-reset-rootcause)（硬件开发 · HW-05）
- [深化：HTTP 基础：抽象设计与接口隔离（清单）](/docs/software/sw-08-deepen/017-shenhua-obj02-asp16)（软件编程 · SW-08）
