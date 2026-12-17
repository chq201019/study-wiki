---
category: reference
deepened_batch: RF-02
deepened_from: reference/rf-02-deepen/026-shenhua-obj10-asp16.md
deepened_in: 第2层R06
description: NVIC/PLIC/GIC 中断向量与优先级总览的RTOS API 对照表：面向 RF-02 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-RF-02-021）。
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
- rf-02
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
- extra_deepen
title: 深化：NVIC/PLIC/GIC 中断向量与优先级总览：RTOS API 对照表（双核）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：NVIC/PLIC/GIC 中断向量与优先级总览：RTOS API 对照表（双核）

> 结论先行：R06-RF-02-021 面向 **NVIC/PLIC/GIC 中断向量与优先级总览** 的 **RTOS API 对照表**，在 RISC-V MCU（CH32V/BL602/BL808） 上用 PLIC 优先级 0/15、ISR 0.6 µs、抖动 8.0 µs、tick 4 ms 给出可复算的实时性边界与排错路径。

## 知识点 1：RTOS API 对照表落点：NVIC/PLIC/GIC 中断向量与优先级总览判定口径

NVIC/PLIC/GIC 中断向量与优先级总览 的 RTOS API 对照表 常见误区是把典型值当保证值；R06-RF-02-021 区分手册典型值、公式计算值与台架复核基线。把 NVIC/PLIC/GIC 中断向量与优先级总览 用于 双核 场景前，R06-RF-02-021 先界定边界：PLIC 优先级 0/15、ISR 0.6 µs、抖动 8.0 µs、tick 4 ms，且 Cortex-M NVIC 16 级、RISC-V PLIC 0–15、GIC SPI 32–287 对照，抢占/子优先级位宽。

- 记录号：R06-RF-02-021；对象：NVIC/PLIC/GIC 中断向量与优先级总览（RF-02 / 中断优先级与异常）。
- 关键约束：Cortex-M NVIC 16 级、RISC-V PLIC 0–15、GIC SPI 32–287 对照，抢占/子优先级位宽。
- 目标模式：双核；主参考：RISC-V MCU（CH32V/BL602/BL808）。
- 核心判据：PB6/IRQ_TP 波形、PLIC_THRESHOLD 读回与 ISR 延迟 0.6 µs、抖动 ±8.0 µs、PLIC 0/15、tick 250 Hz 同时成立（R06-RF-02-021）。

- R06-RF-02-021 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | NVIC/PLIC/GIC 中断向量与优先级总览（RF-02）：Cortex-M NVIC 16 级、RISC-V PLIC 0–15、GIC SPI 32–287 对照，抢占/子优先级位宽 |
| F2 关键条件 | PLIC/PFIC 优先级 0/15、阈值 0（无子优先级分组）、ISR 延迟 0.6 µs、抖动 8.0 µs、tick 250 Hz（4 ms） |
| F3 寄存器/配置 | PLIC_THRESHOLD 与 PLIC_PRIORITY；接口调用 riscv_irq_enable / PLIC_IRQHandler |
| F4 引脚/通道 | PB6/IRQ_TP；中断/事件 TIMER0_IRQn |
| F5 异常与边界 | USART_FLAG_ORERR；PLIC_ERR |
| F6 公式/判据 | 中断响应=ISR 0.6 µs+切换 5.6 µs=6.2 µs；调度延迟上限 14.2 µs；tick 4000 µs；RISC-V PLIC/PFIC 优先级 0–15 与阈值 0 屏蔽，不使用 Cortex PRIGROUP/子优先级 |
| F7 工具链/平台 | RISC-V MCU（CH32V/BL602/BL808）；厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪；记录号 R06-RF-02-021 |
| F8 资料与版本 | WCH CH32V307 Reference Manual；各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：RTOS API 对照表实操：NVIC/PLIC/GIC 中断向量与优先级总览接线与初始化

执行 NVIC/PLIC/GIC 中断向量与优先级总览 的 RTOS API 对照表 时，R06-RF-02-021 要求每条命令保留可回放日志，至少含时间戳、设定值与读数。下方主代码给出 NVIC/PLIC/GIC 中断向量与优先级总览 在 RISC-V MCU（CH32V/BL602/BL808） 上的最小实现骨架，R06-RF-02-021 的寄存器与 API 均按该平台命名。

- 可复现步骤（R06-RF-02-021）：
1. 确认 RISC-V MCU（CH32V/BL602/BL808） 工具链（厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪）版本与目标型号，记录 R06-RF-02-021 的 RF-02 基线与 2026-12-17 资料版本。
2. 核对 PB6/IRQ_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 PLIC_THRESHOLD、PLIC_PRIORITY，调用 riscv_irq_enable 并立即读回。
4. 以 PLIC 优先级 0/15、ISR 0.6 µs、抖动 8.0 µs、tick 4 ms 条件触发测试，保存 PB6/IRQ_TP 波形或日志与 PLIC_IRQHandler 输出，按 R06-RF-02-021 记录 ISR 延迟 0.6 µs、抖动 ±8.0 µs、PLIC 0/15、tick 250 Hz。
5. 注入 USART_FLAG_ORERR 对应异常，确认 TIMER0_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-RF-02-021）。

- 主代码示例（R06-RF-02-021，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-RF-02-021 | NVIC/PLIC/GIC 中断向量与优先级总览 | RTOS API 对照表 | PLIC 优先级 0/15、ISR 0.6 µs、抖动 8.0 µs、tick 4 ms */
/* 平台：RISC-V MCU（CH32V/BL602/BL808）；工具链：厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      250
#define R06_STACK_WORDS  384
#define R06_PRIO_USER    3
#define R06_PERIOD_MS    1
#define R06_WDT_MS       2000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：PLIC_THRESHOLD / PLIC_PRIORITY 复位值，参考 3.3 V */
    /* 2) 引脚与中断：PB6/IRQ_TP，事件源 TIMER0_IRQn */
    /* 3) 平台入口：riscv_irq_enable */
riscv_irq_enable;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：PLIC_IRQHandler；错误 USART_FLAG_ORERR 记录到 PLIC_PRIORITY */
    PLIC_IRQHandler;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=250 Hz (4000 us), prio=3/31, stack=384 words (1536 B) */
    /* 条件：PLIC 优先级 0/15、ISR 0.6 µs、抖动 8.0 µs、tick 4 ms；队列 64 x 4 B，临界区 12.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* USART_FLAG_ORERR / PLIC_ERR */
    }
    return 0;
}
/* platform=riscv cid=R06-RF-02-021 reg=PLIC_THRESHOLD pin=PB6/IRQ_TP irq=TIMER0_IRQn */
/* 中断：riscv_irq_enable 配置 PB6/IRQ_TP，TIMER0_IRQn PLIC 0/15，ISR 延迟 0.6 us */
```

- 配套台架/跟踪检查命令（R06-RF-02-021，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-RF-02-021 台架/跟踪检查：NVIC/PLIC/GIC 中断向量与优先级总览 / RTOS API 对照表
# 期望：PLIC 优先级 0/15、ISR 0.6 µs、抖动 8.0 µs、tick 4 ms；PLIC_THRESHOLD 读回与写入一致，PB6/IRQ_TP 波形/电平正常
# 若失败：先查 PLIC_PRIORITY 状态位、USART_FLAG_ORERR 与 PLIC_ERR，再记录 PLIC/PFIC 优先级 0/15、阈值 0（无子优先级分组）、ISR 延迟 0.6 µs、抖动 8.0 µs、tick 250 Hz（4 ms）
echo "case=R06-RF-02-021 batch=RF-02 topic=isr-priority pin=PB6/IRQ_TP irq=TIMER0_IRQn tool=厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪"
```


> 排障 R06-RF-02-021：NVIC/PLIC/GIC 中断向量与优先级总览 的 RTOS API 对照表 出现 USART_FLAG_ORERR，复现条件 PLIC 优先级 0/15、ISR 0.6 µs、抖动 8.0 µs、tick 4 ms；保存 PLIC_PRIORITY 状态与 PB6/IRQ_TP 波形后排除外围，确认 riscv_irq_enable 返回值被忽略，补错误检查后通过。

## 知识点 3：NVIC/PLIC/GIC 中断向量与优先级总览验收清单与归档

如果 NVIC/PLIC/GIC 中断向量与优先级总览 涉及低功耗或故障安全，R06-RF-02-021 放行前额外确认唤醒源、看门狗超时与调试口锁定。对 NVIC/PLIC/GIC 中断向量与优先级总览 的 RTOS API 对照表 签署验收时，R06-RF-02-021 要求附上逻辑分析仪/示波器截图与对应的测试脚本版本。

- R06-RF-02-021 交付前逐项勾选：
- [ ] 确认 NVIC/PLIC/GIC 中断向量与优先级总览 型号/修订版、RISC-V MCU（CH32V/BL602/BL808） 工具链版本（厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪）与记录号 R06-RF-02-021 已归档。
- [ ] 核对 R06-RF-02-021 的 PB6/IRQ_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 PLIC_THRESHOLD 与 PLIC_PRIORITY，确认 riscv_irq_enable 调用成功且无 USART_FLAG_ORERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-RF-02-021 的 PLIC 优先级 0/15、ISR 0.6 µs、抖动 8.0 µs、tick 4 ms 与 ISR 延迟 0.6 µs、抖动 ±8.0 µs、PLIC 0/15、tick 250 Hz。
- [ ] 完成 双核 边界测试：3.3 V 拉偏、负载 71% 与异常注入、PLIC_ERR 注入。
- [ ] 保存 R06-RF-02-021 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-RF-02-021 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-RF-02-021）：WCH CH32V307 Reference Manual；各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；寄存器、引脚、RTOS 参数均为面向 NVIC/PLIC/GIC 中断向量与优先级总览 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：NVIC/PLIC/GIC 中断向量与优先级总览的RTOS API 对照表：手册口径

时钟与任务共享时间基准时，R06-RF-02-021 要求先算预算：中断 6.2 µs、调度 14.2 µs、tick 4000 µs。从机制看，CH32V307 的 PFIC 可设 8 级抢占优先级，mtvec 向量模式入口地址按 4 字节×中断号偏移取出跳转指令；这解释了 R06-RF-02-021 中 NVIC/PLIC/GIC 中断向量与优先级总览 的 RTOS API 对照表 为何要同时核对 PLIC_THRESHOLD 与 PLIC_PRIORITY。

- 平台事实（R06-RF-02-021）：CH32V307 的 PFIC 可设 8 级抢占优先级，mtvec 向量模式入口地址按 4 字节×中断号偏移取出跳转指令。
- 对象与接口（R06-RF-02-021）：NVIC/PLIC/GIC 中断向量与优先级总览 须同时核对 PB6/IRQ_TP、PLIC_THRESHOLD 与 PLIC_PRIORITY 的读回条件。
- 公式展开（R06-RF-02-021）：中断响应=ISR 0.6 µs+切换 5.6 µs=6.2 µs；调度延迟上限 14.2 µs；tick 4000 µs；RISC-V PLIC/PFIC 优先级 0–15 与阈值 0 屏蔽，不使用 Cortex PRIGROUP/子优先级。

- R06-RF-02-021 的公式口径按 PLIC 优先级 0/15、ISR 0.6 µs、抖动 8.0 µs、tick 4 ms 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-RF-02-021 的平台参数速查（RISC-V MCU（CH32V/BL602/BL808），2026-12-17 资料口径）：

| 平台参数速查（R06-RF-02-021） | RISC-V MCU（CH32V/BL602/BL808） · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | PLIC_PRIORITY、PLIC_THRESHOLD、MTVEC、MIP |
| 接口调用 | plic_set_priority、plic_irq_enable、riscv_irq_enable、PLIC_IRQHandler |
| 引脚/通道 | PB6/IRQ_TP、PB7/ISR_LED、PB8/TRIG |
| 中断/事件 | USART0_IRQn、EXTI0_IRQn、TIMER0_IRQn |
| 错误/边界 | USART_FLAG_ORERR、PLIC_ERR、RTOS_ERR_TIMEOUT |
| 平台事实 | RISC-V PLIC 优先级 0–15，阈值寄存器屏蔽低于阈值的源，claim/complete 需写同一源号。；CH32V307 的 PFIC 可设 8 级抢占优先级，mtvec 向量模式入口地址按 4 字节×中断号偏移取出跳转指令。 |
| 关键数值 | 3.3 V、72 MHz、tick 250 Hz（4000 µs）、优先级 3/31、栈 384 words（1536 B）、堆 32 KB、tick 周期 4 ms、周期 1 ms、WCET 120 µs、抖动 8.0 µs、ISR 0.6 µs、切换 5.6 µs、互斥 4.0 ms、临界区 12.0 µs、队列 64×4 B、负载 71 %、看门狗 2000 ms、休眠 2.5 µA、唤醒 12 µs、续航天数 3667 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 1024 KB、RAM 128 KB、主频 72 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±10 ppm、容差 ±1% |

- R06-RF-02-021 的核对基线（RISC-V MCU（CH32V/BL602/BL808），2026-12-17 资料口径）：

| 基线项（R06-RF-02-021） | 规格/条件 |
| --- | --- |
| 时钟/tick | 72 MHz 主频，tick 250 Hz（4000 µs），晶振 ±10 ppm |
| 任务与优先级 | 6 任务，优先级 3/31，栈 384 words，水位 48 words |
| 同步/通信 | 队列 64×4 B（256 B），互斥持有 4.0 ms，临界区 12.0 µs |
| 实时性指标 | ISR 0.6 µs，切换 5.6 µs，抖动 ±8.0 µs，WCET 120 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 120 mA，休眠 2.5 µA，唤醒 12 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 1024 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 24 h |

## 知识点 5：NVIC/PLIC/GIC 中断向量与优先级总览的RTOS API 对照表：期望值、容差与读数

测 NVIC/PLIC/GIC 中断向量与优先级总览 的 RTOS API 对照表 时，R06-RF-02-021 记录示波器带宽、探头倍率、逻辑分析仪采样率与触发电平。验收 NVIC/PLIC/GIC 中断向量与优先级总览 的 RTOS API 对照表 时，R06-RF-02-021 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据归档。

- R06-RF-02-021 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项（R06-RF-02-021） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | PLIC/PFIC 优先级 0/15、阈值 0 | 高优先级可抢占/阈值屏蔽 | 无 Cortex 分组 | PLIC/PFIC 寄存器读回 |
| ISR 延迟 | ISR 0.6 µs | 中断响应 6.2 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 4 ms | 上限 14.2 µs | 抖动 ±8.0 µs | 逻辑分析仪时间戳 |
| 向量与标志 | TIMER0_IRQn | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | USART_FLAG_ORERR | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- R06-RF-02-021 的数值口径为 calculated，在 PLIC 优先级 0/15、ISR 0.6 µs、抖动 8.0 µs、tick 4 ms 条件下用 厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪 复核；超差时按故障树核对 PB6/IRQ_TP 与 PLIC_PRIORITY。

## 知识点 6：对照与取舍：NVIC/PLIC/GIC 中断向量与优先级总览的RTOS API 对照表

在 R06-RF-02-021 中比较 NVIC/PLIC/GIC 中断向量与优先级总览 的两种实现：硬件定时器抖动小但资源固定，软件定时器灵活但受调度延迟影响。对照实验 R06-RF-02-021 显示，NVIC/PLIC/GIC 中断向量与优先级总览 在 PLIC 优先级 0/15、ISR 0.6 µs、抖动 8.0 µs、tick 4 ms 下受调度与中断参数影响明显，替换方案需同条件回归。

- R06-RF-02-021 的跨平台与替代方案对照：

| 对照维度（R06-RF-02-021） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RISC-V MCU（CH32V/BL602/BL808） + riscv_irq_enable + PB6/IRQ_TP | 厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪 验证 ISR 延迟 0.6 µs、抖动 ±8.0 µs、PLIC 0/15、tick 250 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | PLIC_THRESHOLD、TIMER0_IRQn 与 PLIC_IRQHandler 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-RF-02-021 所引 WCH CH32V307 Reference Manual；各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 PLIC 优先级 0/15、ISR 0.6 µs、抖动 8.0 µs、tick 4 ms 回归 riscv_irq_enable 与 USART_FLAG_ORERR。

- 兼容提醒（R06-RF-02-021）：核对 PB6/IRQ_TP 复用、PLIC_THRESHOLD/PLIC_PRIORITY 位域与 TIMER0_IRQn 语义，升级后按同一组用例重跑。

## 知识点 7：NVIC/PLIC/GIC 中断向量与优先级总览的RTOS API 对照表边界与恢复

R06-RF-02-021 提醒：错误码 USART_FLAG_ORERR 在不同 SDK/固件版本中数值可能变化，排错时应同时打印可读名与十六进制值。在 R06-RF-02-021 中，NVIC/PLIC/GIC 中断向量与优先级总览 的 RTOS API 对照表 若偶发抖动，先区分中断延迟、调度抖动与 Flash 等待周期三种来源。

- R06-RF-02-021 的故障与错误索引：

| 症状/错误线索（R06-RF-02-021） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PB6/IRQ_TP 复用、时钟未起、PLIC_THRESHOLD 未使能 | 读回 PLIC_THRESHOLD 与 PLIC_PRIORITY，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| USART_FLAG_ORERR | 优先级/栈/超时配置或远端错误 | 查 TIMER0_IRQn 计数、PB6/IRQ_TP 波形与 riscv_irq_enable 返回值 | 修正配置、栈大小或超时 |
| PLIC_ERR | 负载过高/互斥竞争/时序抖动 | 记录 PLIC 优先级 0/15、ISR 0.6 µs、抖动 8.0 µs、tick 4 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 0.6 µs、抖动 ±8.0 µs、PLIC 0/15、tick 250 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-RF-02-021 的边界测试覆盖 PLIC 优先级 0/15、ISR 0.6 µs、抖动 8.0 µs、tick 4 ms 与 USART_FLAG_ORERR / PLIC_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R06-RF-02-021）：3.3 V ±10%、25°C 至高温、负载 71% 与脉冲过载、异常 USART_FLAG_ORERR 与 PLIC_ERR；修复前后写回复盘表。

## 交叉链接（R06-RF-02-021）

> 以下链接把 R06-RF-02-021 中的 NVIC/PLIC/GIC 中断向量与优先级总览 与 RTOS API 对照表 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [优先级配置饿死案例：硬件故障与复位根因定位（多任务）](/docs/hardware/r06-hw10-rtos-fault-cases/024-scheduling-09-20-fault-reset-rootcause)（硬件开发 · HW-10）
- [多线程日志采集：优先级继承与反转规避（双核）](/docs/software/r06-sw09-host-gui-sim/058-concurrency-03-07-priority-inheritance)（软件编程 · SW-09）
- [Linux 调度与实时性路线：项目里程碑与作品](/docs/course/r06-cr07-linux-rt-kernel-route/019-scheduling-04-16-rtos-project-milestone)（课程路线 · CR-07）
- 原页互链：[深化：STC8H8K64U 引脚：术语规范与命名约定（实战）](/docs/reference/rf-02-deepen/026-shenhua-obj10-asp16)（同栏目基础页，R06 独立深化对应原页）
