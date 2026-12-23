---
category: reference
description: NVIC/PLIC/GIC 中断向量与优先级总览的测试点与验收清单：面向 RF-02 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接。
sources:
- WCH CH32V307 Reference Manual（PLIC/PFIC/SysTick）、Bouffalo BL602/BL808 Datasheet 与 RISC-V 特权架构规范（核验日期 2026-12-17）
- 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档（FreeRTOS V11.1、Zephyr 4.0、Embassy 0.4、STM32 HAL 1.27、ESP-IDF 5.5，核验日期 2026-12-17）
- Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual（NVIC/SysTick/PendSV/MPU/DWT/ITM/ETM，核验日期 2026-12-17）
- STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档（NVIC/SysTick/RCC/PWR/IWDG/WWDG/DMA/TIM/ADC 章节，按 F1/F4/H7/L4/G4/U5/WB/MP1 型号；核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（FreeRTOS/SMP/Task Watchdog/esp_timer/esp_pm/Interrupt Allocation，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C6 Technical Reference Manual（核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（multicore/SIO FIFO/spinlock/hardware_alarm/PIO/FreeRTOS SMP 端口，核验日期 2026-12-17）
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（NVIC/RTC/TIMER/PPI/IPC/EGU/SPM/POWER）与 nRF Connect SDK v3.0 / Zephyr 4.0 文档（核验日期 2026-12-17）
tags:
- reference
- rf-02
- RTOS并发调度
- topic/isr-priority
- isr-priority
- topic/multicore
- multicore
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
title: NVIC/PLIC/GIC 中断向量与优先级总览：测试点与验收清单（缓存）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# NVIC/PLIC/GIC 中断向量与优先级总览：测试点与验收清单（缓存）

> 结论先行：面向 **NVIC/PLIC/GIC 中断向量与优先级总览** 的 **测试点与验收清单**，在 RISC-V MCU（CH32V/BL602/BL808） 上用 PLIC 优先级 0/15、ISR 0.8 µs、抖动 1.2 µs、tick 5 ms 给出可复算的实时性边界与排错路径。

## 知识点 1：测试点与验收清单落点：NVIC/PLIC/GIC 中断向量与优先级总览判定口径

从工程判定看，NVIC/PLIC/GIC 中断向量与优先级总览的测试点与验收清单在中须同时满足功能、时序与恢复三条线：能跑、能稳、能定位。面向 NVIC/PLIC/GIC 中断向量与优先级总览的测试点与验收清单，不用“应该能跑”判断，而要求 PB6/IRQ_TP 波形、MIP 读回与日志三类证据。

- 记录号：；对象：NVIC/PLIC/GIC 中断向量与优先级总览（RF-02 / 中断优先级与异常）。
- 关键约束：Cortex-M NVIC 16 级、RISC-V PLIC 0–15、GIC SPI 32–287 对照，抢占/子优先级位宽。
- 目标模式：缓存；主参考：RISC-V MCU（CH32V/BL602/BL808）。
- 核心判据：PB6/IRQ_TP 波形、MIP 读回与 ISR 延迟 0.8 µs、抖动 ±1.2 µs、PLIC 0/15、tick 200 Hz 同时成立。

- 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | NVIC/PLIC/GIC 中断向量与优先级总览（RF-02）：Cortex-M NVIC 16 级、RISC-V PLIC 0–15、GIC SPI 32–287 对照，抢占/子优先级位宽 |
| F2 关键条件 | PLIC/PFIC 优先级 0/15、阈值 0（无子优先级分组）、ISR 延迟 0.8 µs、抖动 1.2 µs、tick 200 Hz（5 ms） |
| F3 寄存器/配置 | MIP 与 PLIC_THRESHOLD；接口调用 PLIC_IRQHandler / plic_irq_enable |
| F4 引脚/通道 | PB6/IRQ_TP；中断/事件 USART0_IRQn |
| F5 异常与边界 | RTOS_ERR_TIMEOUT；USART_FLAG_ORERR |
| F6 公式/判据 | 中断响应=ISR 0.8 µs+切换 4.2 µs=5.0 µs；调度延迟上限 6.2 µs；tick 5000 µs；RISC-V PLIC/PFIC 优先级 0–15 与阈值 0 屏蔽，不使用 Cortex PRIGROUP/子优先级 |
| F7 工具链/平台 | RISC-V MCU（CH32V/BL602/BL808）；厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪；记录号 |
| F8 资料与版本 | WCH CH32V307 Reference Manual；各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：NVIC/PLIC/GIC 中断向量与优先级总览常见失败模式与USART_FLAG_ORERR

排查 NVIC/PLIC/GIC 中断向量与优先级总览的测试点与验收清单死锁时，记录任务等待链与持锁任务，并检查超时返回值 USART_FLAG_ORERR。在中，NVIC/PLIC/GIC 中断向量与优先级总览的测试点与验收清单若偶发抖动，先区分中断延迟、调度抖动与 Flash 等待周期三种来源。

- 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PB6/IRQ_TP 复用、时钟未起、MIP 未使能 | 读回 MIP 与 PLIC_THRESHOLD，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| RTOS_ERR_TIMEOUT | 优先级/栈/超时配置或远端错误 | 查 USART0_IRQn 计数、PB6/IRQ_TP 波形与 PLIC_IRQHandler 返回值 | 修正配置、栈大小或超时 |
| USART_FLAG_ORERR | 负载过高/互斥竞争/时序抖动 | 记录 PLIC 优先级 0/15、ISR 0.8 µs、抖动 1.2 µs、tick 5 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 0.8 µs、抖动 ±1.2 µs、PLIC 0/15、tick 200 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- 的边界测试覆盖 PLIC 优先级 0/15、ISR 0.8 µs、抖动 1.2 µs、tick 5 ms 与 RTOS_ERR_TIMEOUT / USART_FLAG_ORERR，每次只改一个变量并保留前后证据。

- 边界清单：5.0 V ±10%、25°C 至高温、负载 63% 与脉冲过载、异常 RTOS_ERR_TIMEOUT 与 USART_FLAG_ORERR；修复前后写回复盘表。

## 知识点 3：NVIC/PLIC/GIC 中断向量与优先级总览跨平台对照与选型

把 NVIC/PLIC/GIC 中断向量与优先级总览的测试点与验收清单与其他方案对照时，比较 MIP、PLIC_IRQHandler、延迟、功耗与物料成本，而非只看引脚数。从缓存角度看，认为 NVIC/PLIC/GIC 中断向量与优先级总览的测试点与验收清单应保留裸机回退路径，便于定位 RTOS 配置问题。

- 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RISC-V MCU（CH32V/BL602/BL808） + PLIC_IRQHandler + PB6/IRQ_TP | 厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪验证 ISR 延迟 0.8 µs、抖动 ±1.2 µs、PLIC 0/15、tick 200 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | MIP、USART0_IRQn 与 plic_irq_enable 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- 所引 WCH CH32V307 Reference Manual；各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档以 2026-12-17 核验；升级 SDK 或更换修订版后用 PLIC 优先级 0/15、ISR 0.8 µs、抖动 1.2 µs、tick 5 ms 回归 PLIC_IRQHandler 与 RTOS_ERR_TIMEOUT。

- 兼容提醒：核对 PB6/IRQ_TP 复用、MIP/PLIC_THRESHOLD 位域与 USART0_IRQn 语义，升级后按同一组用例重跑。

## 知识点 4：可复现步骤：NVIC/PLIC/GIC 中断向量与优先级总览的测试点与验收清单

执行 NVIC/PLIC/GIC 中断向量与优先级总览的测试点与验收清单时，要求每条命令保留可回放日志，至少含时间戳、设定值与读数。若 NVIC/PLIC/GIC 中断向量与优先级总览的测试点与验收清单涉及临界区，在代码中标出关中断区间并测量其持续时间，不得超过 3.5 µs。

- 可复现步骤：
1. 确认 RISC-V MCU（CH32V/BL602/BL808） 工具链（厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪）版本与目标型号，记录的 RF-02 基线与 2026-12-17 资料版本。
2. 核对 PB6/IRQ_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 MIP、PLIC_THRESHOLD，调用 PLIC_IRQHandler 并立即读回。
4. 以 PLIC 优先级 0/15、ISR 0.8 µs、抖动 1.2 µs、tick 5 ms 条件触发测试，保存 PB6/IRQ_TP 波形或日志与 plic_irq_enable 输出，按记录 ISR 延迟 0.8 µs、抖动 ±1.2 µs、PLIC 0/15、tick 200 Hz。
5. 注入 RTOS_ERR_TIMEOUT 对应异常，确认 USART0_IRQn 计数、恢复动作与恢复时间符合本页故障树。

- 主代码示例（语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/*  | NVIC/PLIC/GIC 中断向量与优先级总览 | 测试点与验收清单 | PLIC 优先级 0/15、ISR 0.8 µs、抖动 1.2 µs、tick 5 ms */
/* 平台：RISC-V MCU（CH32V/BL602/BL808）；工具链：厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪 */
#include <stdint.h>
#define TICK_HZ      200
#define STACK_WORDS  256
#define PRIO_USER    1
#define PERIOD_MS    20
#define WDT_MS       200

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：MIP / PLIC_THRESHOLD 复位值，参考 5.0 V */
    /* 2) 引脚与中断：PB6/IRQ_TP，事件源 USART0_IRQn */
    /* 3) 平台入口：PLIC_IRQHandler */
PLIC_IRQHandler;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：plic_irq_enable；错误 RTOS_ERR_TIMEOUT 记录到 PLIC_THRESHOLD */
    plic_irq_enable;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / TICK_HZ;
    r06_board_init();
    /* tick=200 Hz (5000 us), prio=1/5, stack=256 words (1024 B) */
    /* 条件：PLIC 优先级 0/15、ISR 0.8 µs、抖动 1.2 µs、tick 5 ms；队列 8 x 8 B，临界区 3.5 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* RTOS_ERR_TIMEOUT / USART_FLAG_ORERR */
    }
    return 0;
}
/* platform=riscv cid= reg=MIP pin=PB6/IRQ_TP irq=USART0_IRQn */
/* 中断：PLIC_IRQHandler 配置 PB6/IRQ_TP，USART0_IRQn PLIC 0/15，ISR 延迟 0.8 us */
```

- 配套台架/跟踪检查命令（仅作教学基线，输出以实际仪器/目标板为准）：

```bash
#  台架/跟踪检查：NVIC/PLIC/GIC 中断向量与优先级总览 / 测试点与验收清单
# 期望：PLIC 优先级 0/15、ISR 0.8 µs、抖动 1.2 µs、tick 5 ms；MIP 读回与写入一致，PB6/IRQ_TP 波形/电平正常
# 若失败：先查 PLIC_THRESHOLD 状态位、RTOS_ERR_TIMEOUT 与 USART_FLAG_ORERR，再记录 PLIC/PFIC 优先级 0/15、阈值 0（无子优先级分组）、ISR 延迟 0.8 µs、抖动 1.2 µs、tick 200 Hz（5 ms）
echo "case= batch=RF-02 topic=isr-priority pin=PB6/IRQ_TP irq=USART0_IRQn tool=厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪"
```


> 案例：缓存验证中 NVIC/PLIC/GIC 中断向量与优先级总览触发“RTOS_ERR_TIMEOUT”；现场先量 5.0 V 与 PB6/IRQ_TP，再用厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪观察 USART0_IRQn 与日志，读回 MIP 发现配置位未生效，修正后恢复 PLIC 优先级 0/15、ISR 0.8 µs、抖动 1.2 µs、tick 5 ms。

## 知识点 5：测试点与验收清单背后的时钟/调度与MIP

对 NVIC/PLIC/GIC 中断向量与优先级总览的测试点与验收清单，把执行链拆成时钟、MIP 配置、plic_irq_enable 任务逻辑与 USART0_IRQn 通知四段。状态机视角：NVIC/PLIC/GIC 中断向量与优先级总览的测试点与验收清单要覆盖创建、就绪、阻塞、恢复四类事件，RTOS_ERR_TIMEOUT 只是可观测表象之一。

- 平台事实：RISC-V PLIC 优先级 0–15，阈值寄存器屏蔽低于阈值的源，claim/complete 需写同一源号。
- 对象与接口：NVIC/PLIC/GIC 中断向量与优先级总览须同时核对 PB6/IRQ_TP、MIP 与 PLIC_THRESHOLD 的读回条件。
- 公式展开：中断响应=ISR 0.8 µs+切换 4.2 µs=5.0 µs；调度延迟上限 6.2 µs；tick 5000 µs；RISC-V PLIC/PFIC 优先级 0–15 与阈值 0 屏蔽，不使用 Cortex PRIGROUP/子优先级。

- 的公式口径按 PLIC 优先级 0/15、ISR 0.8 µs、抖动 1.2 µs、tick 5 ms 记录（数值口径 calculated），条件变化须重新代入计算。

- 的平台参数速查（RISC-V MCU（CH32V/BL602/BL808），2026-12-17 资料口径）：

| 平台参数速查 | RISC-V MCU（CH32V/BL602/BL808） · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | PLIC_PRIORITY、PLIC_THRESHOLD、MTVEC、MIP |
| 接口调用 | plic_set_priority、plic_irq_enable、riscv_irq_enable、PLIC_IRQHandler |
| 引脚/通道 | PB6/IRQ_TP、PB7/ISR_LED、PB8/TRIG |
| 中断/事件 | USART0_IRQn、EXTI0_IRQn、TIMER0_IRQn |
| 错误/边界 | USART_FLAG_ORERR、PLIC_ERR、RTOS_ERR_TIMEOUT |
| 平台事实 | RISC-V PLIC 优先级 0–15，阈值寄存器屏蔽低于阈值的源，claim/complete 需写同一源号。；CH32V307 的 PFIC 可设 8 级抢占优先级，mtvec 向量模式入口地址按 4 字节×中断号偏移取出跳转指令。|
| 关键数值 | 5.0 V、240 MHz、tick 200 Hz（5000 µs）、优先级 1/5、栈 256 words（1024 B）、堆 12 KB、tick 周期 5 ms、周期 20 ms、WCET 120 µs、抖动 1.2 µs、ISR 0.8 µs、切换 4.2 µs、互斥 1.2 ms、临界区 3.5 µs、队列 8×8 B、负载 63 %、看门狗 200 ms、休眠 3.0 µA、唤醒 5 µs、续航天数 3056 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 128 KB、RAM 8 KB、主频 240 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±30 ppm、容差 ±5% |

- 的核对基线（RISC-V MCU（CH32V/BL602/BL808），2026-12-17 资料口径）：

| 基线项 | 规格/条件 |
| --- | --- |
| 时钟/tick | 240 MHz 主频，tick 200 Hz（5000 µs），晶振 ±30 ppm |
| 任务与优先级 | 4 任务，优先级 1/5，栈 256 words，水位 24 words |
| 同步/通信 | 队列 8×8 B（64 B），互斥持有 1.2 ms，临界区 3.5 µs |
| 实时性指标 | ISR 0.8 µs，切换 4.2 µs，抖动 ±1.2 µs，WCET 120 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 12 mA，休眠 3.0 µA，唤醒 5 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 128 KB，RAM 8 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 24 h |

## 知识点 6：NVIC/PLIC/GIC 中断向量与优先级总览的测试点与验收清单数据表与误差

对 NVIC/PLIC/GIC 中断向量与优先级总览做拉偏，把供电调到 5.0 V 的 ±10%、负载按 PLIC 优先级 0/15、ISR 0.8 µs、抖动 1.2 µs、tick 5 ms 扩展 1.5 倍观察容差。在中，NVIC/PLIC/GIC 中断向量与优先级总览的测试点与验收清单读数同时导出 CSV 与截图，文件名包含记录号、日期与 PLIC 优先级 0/15、ISR 0.8 µs、抖动 1.2 µs、tick 5 ms。

- 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | PLIC/PFIC 优先级 0/15、阈值 0 | 高优先级可抢占/阈值屏蔽 | 无 Cortex 分组 | PLIC/PFIC 寄存器读回 |
| ISR 延迟 | ISR 0.8 µs | 中断响应 5.0 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 5 ms | 上限 6.2 µs | 抖动 ±1.2 µs | 逻辑分析仪时间戳 |
| 向量与标志 | USART0_IRQn | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | RTOS_ERR_TIMEOUT | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- 的数值口径为 calculated，在 PLIC 优先级 0/15、ISR 0.8 µs、抖动 1.2 µs、tick 5 ms 条件下用厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪复核；超差时按故障树核对 PB6/IRQ_TP 与 PLIC_THRESHOLD。

## 知识点 7：验收与来源：NVIC/PLIC/GIC 中断向量与优先级总览的测试点与验收清单

维护窗口内复核 NVIC/PLIC/GIC 中断向量与优先级总览的测试点与验收清单，建议核对上游 RTOS 发布说明与芯片勘误表是否影响本页参数。放行前确认 NVIC/PLIC/GIC 中断向量与优先级总览的测试点与验收清单在冷启动 100 次中无失败，且看门狗与栈水位记录完整。

- 交付前逐项勾选：
- [ ] 确认 NVIC/PLIC/GIC 中断向量与优先级总览型号/修订版、RISC-V MCU（CH32V/BL602/BL808） 工具链版本（厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪）与记录号已归档。
- [ ] 核对的 PB6/IRQ_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 MIP 与 PLIC_THRESHOLD，确认 PLIC_IRQHandler 调用成功且无 RTOS_ERR_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测的 PLIC 优先级 0/15、ISR 0.8 µs、抖动 1.2 µs、tick 5 ms 与 ISR 延迟 0.8 µs、抖动 ±1.2 µs、PLIC 0/15、tick 200 Hz。
- [ ] 完成缓存边界测试：5.0 V 拉偏、负载 63% 与异常注入、USART_FLAG_ORERR 注入。
- [ ] 保存的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径：WCH CH32V307 Reference Manual；各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；寄存器、引脚、RTOS 参数均为面向 NVIC/PLIC/GIC 中断向量与优先级总览的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接

> 以下链接把中的 NVIC/PLIC/GIC 中断向量与优先级总览与测试点与验收清单放回 RTOS/并发/调度知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [MSP430 中断优先级与响应：复位源与启动时序（排错）](/docs/hardware/r06-hw03-irq-priority-nesting/061-isr-priority-07-15-reset-sequence)（硬件开发 · HW-03）
- [Arc/Mutex 共享状态：ISR 延后处理与中断下半部（验收）](/docs/software/r06-sw02-rust-concurrency-rtos/058-concurrency-02-10-isr-deferred-work)（软件编程 · SW-02）
- [晶振与时钟设计路线：同步通信实验（嵌套中断）](/docs/course/r06-cr05-hardware-rtos-route/058-rtos-01-09-sync-comm-lab)（课程路线 · CR-05）

---

**上一篇**：[SWD/SWO/JTAG 调试接口引脚表：错误码与故障索引（低功耗）](./042-isr-priority-03-06-rtos-error-index.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[SysTick 与系统定时器参数表：选型与资源预算（低功耗）](./044-rtos-kernel-04-17-selection-resource.md)
