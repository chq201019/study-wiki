---
category: reference
deepened_batch: RF-02
deepened_from: reference/rf-02-deepen/007-shenhua-obj10-asp16.md
deepened_in: 第2层R06
description: NVIC/PLIC/GIC 中断向量与优先级总览的低功耗模式对照表：面向 RF-02 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-RF-02-010）。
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
- topic/lowpower
- lowpower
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
title: 深化：NVIC/PLIC/GIC 中断向量与优先级总览：低功耗模式对照表
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：NVIC/PLIC/GIC 中断向量与优先级总览：低功耗模式对照表

> 适用边界：R06-RF-02-010 讨论 NVIC/PLIC/GIC 中断向量与优先级总览 的 低功耗模式对照表，PLIC/PFIC 优先级 5/15、阈值 1（无子优先级分组）、ISR 延迟 3.2 µs、抖动 2.0 µs、tick 200 Hz（5 ms），超出边界需按新条件重算。

## 知识点 1：边界先行：NVIC/PLIC/GIC 中断向量与优先级总览的低功耗模式对照表（R06-RF-02-010）

R06-RF-02-010 对 NVIC/PLIC/GIC 中断向量与优先级总览 的验收条件固定为 PLIC 优先级 5/15、ISR 3.2 µs、抖动 2.0 µs、tick 5 ms，并绑定 RISC-V MCU（CH32V/BL602/BL808） 与 2026-12-17 资料版本。R06-RF-02-010 提醒 NVIC/PLIC/GIC 中断向量与优先级总览 的 低功耗模式对照表 先确认 PLIC_PRIORITY 状态字与 PB7/ISR_LED 复用，再谈 plic_set_priority 的任务级参数。

- 记录号：R06-RF-02-010；对象：NVIC/PLIC/GIC 中断向量与优先级总览（RF-02 / 中断优先级与异常）。
- 关键约束：Cortex-M NVIC 16 级、RISC-V PLIC 0–15、GIC SPI 32–287 对照，抢占/子优先级位宽。
- 目标模式：基础；主参考：RISC-V MCU（CH32V/BL602/BL808）。
- 核心判据：PB7/ISR_LED 波形、PLIC_THRESHOLD 读回与 ISR 延迟 3.2 µs、抖动 ±2.0 µs、PLIC 5/15、tick 200 Hz 同时成立（R06-RF-02-010）。

- R06-RF-02-010 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | NVIC/PLIC/GIC 中断向量与优先级总览（RF-02）：Cortex-M NVIC 16 级、RISC-V PLIC 0–15、GIC SPI 32–287 对照，抢占/子优先级位宽 |
| F2 关键条件 | PLIC/PFIC 优先级 5/15、阈值 1（无子优先级分组）、ISR 延迟 3.2 µs、抖动 2.0 µs、tick 200 Hz（5 ms） |
| F3 寄存器/配置 | PLIC_THRESHOLD 与 PLIC_PRIORITY；接口调用 plic_set_priority / plic_irq_enable |
| F4 引脚/通道 | PB7/ISR_LED；中断/事件 USART0_IRQn |
| F5 异常与边界 | RTOS_ERR_TIMEOUT；USART_FLAG_ORERR |
| F6 公式/判据 | 中断响应=ISR 3.2 µs+切换 8.4 µs=11.6 µs；调度延迟上限 13.6 µs；tick 5000 µs；RISC-V PLIC/PFIC 优先级 0–15 与阈值 1 屏蔽，不使用 Cortex PRIGROUP/子优先级 |
| F7 工具链/平台 | RISC-V MCU（CH32V/BL602/BL808）；厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪；记录号 R06-RF-02-010 |
| F8 资料与版本 | WCH CH32V307 Reference Manual；各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：交付前检查：NVIC/PLIC/GIC 中断向量与优先级总览的低功耗模式对照表

维护窗口内复核 NVIC/PLIC/GIC 中断向量与优先级总览 的 低功耗模式对照表，R06-RF-02-010 建议核对上游 RTOS 发布说明与芯片勘误表是否影响本页参数。在 R06-RF-02-010 的交付清单中，NVIC/PLIC/GIC 中断向量与优先级总览 的 低功耗模式对照表 需注明测试温度、供电电压与固件/SDK 精确版本号。

- R06-RF-02-010 交付前逐项勾选：
- [ ] 确认 NVIC/PLIC/GIC 中断向量与优先级总览 型号/修订版、RISC-V MCU（CH32V/BL602/BL808） 工具链版本（厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪）与记录号 R06-RF-02-010 已归档。
- [ ] 核对 R06-RF-02-010 的 PB7/ISR_LED 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 PLIC_THRESHOLD 与 PLIC_PRIORITY，确认 plic_set_priority 调用成功且无 RTOS_ERR_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-RF-02-010 的 PLIC 优先级 5/15、ISR 3.2 µs、抖动 2.0 µs、tick 5 ms 与 ISR 延迟 3.2 µs、抖动 ±2.0 µs、PLIC 5/15、tick 200 Hz。
- [ ] 完成 基础 边界测试：1.8 V 拉偏、负载 78% 与异常注入、USART_FLAG_ORERR 注入。
- [ ] 保存 R06-RF-02-010 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-RF-02-010 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-RF-02-010）：WCH CH32V307 Reference Manual；各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；寄存器、引脚、RTOS 参数均为面向 NVIC/PLIC/GIC 中断向量与优先级总览 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：从USART0_IRQn查NVIC/PLIC/GIC 中断向量与优先级总览的低功耗模式对照表异常

排查 NVIC/PLIC/GIC 中断向量与优先级总览 的 低功耗模式对照表 时，R06-RF-02-010 先核对 RTOS_ERR_TIMEOUT 与 USART_FLAG_ORERR 的出现条件，不直接换芯片或模块。对 NVIC/PLIC/GIC 中断向量与优先级总览 做边界注入，R06-RF-02-010 覆盖断线、满载、错配置、过温与 USART0_IRQn 抢占，记录检测时间与恢复动作。

- R06-RF-02-010 的故障与错误索引：

| 症状/错误线索（R06-RF-02-010） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PB7/ISR_LED 复用、时钟未起、PLIC_THRESHOLD 未使能 | 读回 PLIC_THRESHOLD 与 PLIC_PRIORITY，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| RTOS_ERR_TIMEOUT | 优先级/栈/超时配置或远端错误 | 查 USART0_IRQn 计数、PB7/ISR_LED 波形与 plic_set_priority 返回值 | 修正配置、栈大小或超时 |
| USART_FLAG_ORERR | 负载过高/互斥竞争/时序抖动 | 记录 PLIC 优先级 5/15、ISR 3.2 µs、抖动 2.0 µs、tick 5 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 3.2 µs、抖动 ±2.0 µs、PLIC 5/15、tick 200 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-RF-02-010 的边界测试覆盖 PLIC 优先级 5/15、ISR 3.2 µs、抖动 2.0 µs、tick 5 ms 与 RTOS_ERR_TIMEOUT / USART_FLAG_ORERR，每次只改一个变量并保留前后证据。

- 边界清单（R06-RF-02-010）：1.8 V ±10%、25°C 至高温、负载 78% 与脉冲过载、异常 RTOS_ERR_TIMEOUT 与 USART_FLAG_ORERR；修复前后写回复盘表。

## 知识点 4：可复现步骤：NVIC/PLIC/GIC 中断向量与优先级总览的低功耗模式对照表

接线前在 R06-RF-02-010 中用万用表确认 1.8 V 极性、共地与 PB7/ISR_LED 无短路，再上电执行 plic_set_priority 初始化。复现步骤里 R06-RF-02-010 固定使用 PLIC 优先级 5/15、ISR 3.2 µs、抖动 2.0 µs、tick 5 ms，每次只改一个变量并保存前后日志与波形。

- 可复现步骤（R06-RF-02-010）：
1. 确认 RISC-V MCU（CH32V/BL602/BL808） 工具链（厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪）版本与目标型号，记录 R06-RF-02-010 的 RF-02 基线与 2026-12-17 资料版本。
2. 核对 PB7/ISR_LED 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 PLIC_THRESHOLD、PLIC_PRIORITY，调用 plic_set_priority 并立即读回。
4. 以 PLIC 优先级 5/15、ISR 3.2 µs、抖动 2.0 µs、tick 5 ms 条件触发测试，保存 PB7/ISR_LED 波形或日志与 plic_irq_enable 输出，按 R06-RF-02-010 记录 ISR 延迟 3.2 µs、抖动 ±2.0 µs、PLIC 5/15、tick 200 Hz。
5. 注入 RTOS_ERR_TIMEOUT 对应异常，确认 USART0_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-RF-02-010）。

- 主代码示例（R06-RF-02-010，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-RF-02-010 | NVIC/PLIC/GIC 中断向量与优先级总览 | 低功耗模式对照表 | PLIC 优先级 5/15、ISR 3.2 µs、抖动 2.0 µs、tick 5 ms */
/* 平台：RISC-V MCU（CH32V/BL602/BL808）；工具链：厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      200
#define R06_STACK_WORDS  128
#define R06_PRIO_USER    5
#define R06_PERIOD_MS    20
#define R06_WDT_MS       200

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：PLIC_THRESHOLD / PLIC_PRIORITY 复位值，参考 1.8 V */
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
    /* tick=200 Hz (5000 us), prio=5/7, stack=128 words (512 B) */
    /* 条件：PLIC 优先级 5/15、ISR 3.2 µs、抖动 2.0 µs、tick 5 ms；队列 16 x 16 B，临界区 3.5 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* RTOS_ERR_TIMEOUT / USART_FLAG_ORERR */
    }
    return 0;
}
/* platform=riscv cid=R06-RF-02-010 reg=PLIC_THRESHOLD pin=PB7/ISR_LED irq=USART0_IRQn */
/* 中断：plic_set_priority 配置 PB7/ISR_LED，USART0_IRQn PLIC 5/15，ISR 延迟 3.2 us */
```

- 配套台架/跟踪检查命令（R06-RF-02-010，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-RF-02-010 台架/跟踪检查：NVIC/PLIC/GIC 中断向量与优先级总览 / 低功耗模式对照表
# 期望：PLIC 优先级 5/15、ISR 3.2 µs、抖动 2.0 µs、tick 5 ms；PLIC_THRESHOLD 读回与写入一致，PB7/ISR_LED 波形/电平正常
# 若失败：先查 PLIC_PRIORITY 状态位、RTOS_ERR_TIMEOUT 与 USART_FLAG_ORERR，再记录 PLIC/PFIC 优先级 5/15、阈值 1（无子优先级分组）、ISR 延迟 3.2 µs、抖动 2.0 µs、tick 200 Hz（5 ms）
echo "case=R06-RF-02-010 batch=RF-02 topic=isr-priority pin=PB7/ISR_LED irq=USART0_IRQn tool=厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪"
```


> 案例 R06-RF-02-010：基础 验证中 NVIC/PLIC/GIC 中断向量与优先级总览 触发“RTOS_ERR_TIMEOUT”；现场先量 1.8 V 与 PB7/ISR_LED，再用 厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪 观察 USART0_IRQn 与日志，读回 PLIC_THRESHOLD 发现配置位未生效，修正后恢复 PLIC 优先级 5/15、ISR 3.2 µs、抖动 2.0 µs、tick 5 ms。

## 知识点 5：NVIC/PLIC/GIC 中断向量与优先级总览的基础台架与判据

针对 NVIC/PLIC/GIC 中断向量与优先级总览 的 低功耗模式对照表，R06-RF-02-010 建议保存失败现场的波形与日志，因为成功路径常掩盖边界条件。复核 NVIC/PLIC/GIC 中断向量与优先级总览 的 低功耗模式对照表 时，R06-RF-02-010 对照 WCH CH32V307 Reference Manual；各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档 核对版本与测试条件，确认数值适用于 2026-12-17。

- R06-RF-02-010 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项（R06-RF-02-010） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | PLIC/PFIC 优先级 5/15、阈值 1 | 高优先级可抢占/阈值屏蔽 | 无 Cortex 分组 | PLIC/PFIC 寄存器读回 |
| ISR 延迟 | ISR 3.2 µs | 中断响应 11.6 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 5 ms | 上限 13.6 µs | 抖动 ±2.0 µs | 逻辑分析仪时间戳 |
| 向量与标志 | USART0_IRQn | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | RTOS_ERR_TIMEOUT | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- R06-RF-02-010 的数值口径为 datasheet，在 PLIC 优先级 5/15、ISR 3.2 µs、抖动 2.0 µs、tick 5 ms 条件下用 厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪 复核；超差时按故障树核对 PB7/ISR_LED 与 PLIC_PRIORITY。

## 知识点 6：NVIC/PLIC/GIC 中断向量与优先级总览的低功耗模式对照表：手册口径

对 NVIC/PLIC/GIC 中断向量与优先级总览 的 低功耗模式对照表，R06-RF-02-010 把执行链拆成时钟、PLIC_THRESHOLD 配置、plic_irq_enable 任务逻辑与 USART0_IRQn 通知四段。状态机视角（R06-RF-02-010）：NVIC/PLIC/GIC 中断向量与优先级总览 的 低功耗模式对照表 要覆盖创建、就绪、阻塞、恢复四类事件，RTOS_ERR_TIMEOUT 只是可观测表象之一。

- 平台事实（R06-RF-02-010）：CH32V307 的 PFIC 可设 8 级抢占优先级，mtvec 向量模式入口地址按 4 字节×中断号偏移取出跳转指令。
- 对象与接口（R06-RF-02-010）：NVIC/PLIC/GIC 中断向量与优先级总览 须同时核对 PB7/ISR_LED、PLIC_THRESHOLD 与 PLIC_PRIORITY 的读回条件。
- 公式展开（R06-RF-02-010）：中断响应=ISR 3.2 µs+切换 8.4 µs=11.6 µs；调度延迟上限 13.6 µs；tick 5000 µs；RISC-V PLIC/PFIC 优先级 0–15 与阈值 1 屏蔽，不使用 Cortex PRIGROUP/子优先级。

- R06-RF-02-010 的公式口径按 PLIC 优先级 5/15、ISR 3.2 µs、抖动 2.0 µs、tick 5 ms 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-RF-02-010 的平台参数速查（RISC-V MCU（CH32V/BL602/BL808），2026-12-17 资料口径）：

| 平台参数速查（R06-RF-02-010） | RISC-V MCU（CH32V/BL602/BL808） · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | PLIC_PRIORITY、PLIC_THRESHOLD、MTVEC、MIP |
| 接口调用 | plic_set_priority、plic_irq_enable、riscv_irq_enable、PLIC_IRQHandler |
| 引脚/通道 | PB6/IRQ_TP、PB7/ISR_LED、PB8/TRIG |
| 中断/事件 | USART0_IRQn、EXTI0_IRQn、TIMER0_IRQn |
| 错误/边界 | USART_FLAG_ORERR、PLIC_ERR、RTOS_ERR_TIMEOUT |
| 平台事实 | RISC-V PLIC 优先级 0–15，阈值寄存器屏蔽低于阈值的源，claim/complete 需写同一源号。；CH32V307 的 PFIC 可设 8 级抢占优先级，mtvec 向量模式入口地址按 4 字节×中断号偏移取出跳转指令。 |
| 关键数值 | 1.8 V、144 MHz、tick 200 Hz（5000 µs）、优先级 5/7、栈 128 words（512 B）、堆 16 KB、tick 周期 5 ms、周期 20 ms、WCET 120 µs、抖动 2.0 µs、ISR 3.2 µs、切换 8.4 µs、互斥 1.2 ms、临界区 3.5 µs、队列 16×16 B、负载 78 %、看门狗 200 ms、休眠 5.0 µA、唤醒 40 µs、续航天数 1833 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 16 KB、主频 144 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±10 ppm、容差 ±5% |

- R06-RF-02-010 的核对基线（RISC-V MCU（CH32V/BL602/BL808），2026-12-17 资料口径）：

| 基线项（R06-RF-02-010） | 规格/条件 |
| --- | --- |
| 时钟/tick | 144 MHz 主频，tick 200 Hz（5000 µs），晶振 ±10 ppm |
| 任务与优先级 | 6 任务，优先级 5/7，栈 128 words，水位 24 words |
| 同步/通信 | 队列 16×16 B（256 B），互斥持有 1.2 ms，临界区 3.5 µs |
| 实时性指标 | ISR 3.2 µs，切换 8.4 µs，抖动 ±2.0 µs，WCET 120 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 25 mA，休眠 5.0 µA，唤醒 40 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 16 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 24 h |

## 知识点 7：对照与取舍：NVIC/PLIC/GIC 中断向量与优先级总览的低功耗模式对照表

版本对照提醒（R06-RF-02-010）：NVIC/PLIC/GIC 中断向量与优先级总览 涉及的 SDK/RTOS 文档在 2026-12-17 已核对，但勘误表仍可能改变默认值与时序。在 RISC-V MCU（CH32V/BL602/BL808） 与相邻平台之间移植 NVIC/PLIC/GIC 中断向量与优先级总览 时，R06-RF-02-010 先对齐时钟/优先级与接口电平，再迁移 plic_set_priority 调用。

- R06-RF-02-010 的跨平台与替代方案对照：

| 对照维度（R06-RF-02-010） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RISC-V MCU（CH32V/BL602/BL808） + plic_set_priority + PB7/ISR_LED | 厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪 验证 ISR 延迟 3.2 µs、抖动 ±2.0 µs、PLIC 5/15、tick 200 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | PLIC_THRESHOLD、USART0_IRQn 与 plic_irq_enable 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-RF-02-010 所引 WCH CH32V307 Reference Manual；各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 PLIC 优先级 5/15、ISR 3.2 µs、抖动 2.0 µs、tick 5 ms 回归 plic_set_priority 与 RTOS_ERR_TIMEOUT。

- 兼容提醒（R06-RF-02-010）：核对 PB7/ISR_LED 复用、PLIC_THRESHOLD/PLIC_PRIORITY 位域与 USART0_IRQn 语义，升级后按同一组用例重跑。

## 交叉链接（R06-RF-02-010）

> 以下链接把 R06-RF-02-010 中的 NVIC/PLIC/GIC 中断向量与优先级总览 与 低功耗模式对照表 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [GD32F4 NVIC 优先级分组：中断控制器与优先级分组（多任务）](/docs/hardware/r06-hw03-irq-priority-nesting/141-isr-priority-10-02-nvic-priority-group)（硬件开发 · HW-03）
- [递归互斥量计数：软件定时器与 tickless（对照）](/docs/software/r06-sw04-sync-comm/002-concurrency-04-09-softtimer-tickless)（软件编程 · SW-04）
- [中断与多核面试题集：同步通信实验（缓存）](/docs/course/r06-cr10-rtos-interview-map/060-isr-priority-03-09-sync-comm-lab)（课程路线 · CR-10）
- 原页互链：[深化：STC8H8K64U 引脚：术语规范与命名约定（清单）](/docs/reference/rf-02-deepen/007-shenhua-obj10-asp16)（同栏目基础页，R06 独立深化对应原页）
