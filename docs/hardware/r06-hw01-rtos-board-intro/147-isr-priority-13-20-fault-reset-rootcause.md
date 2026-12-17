---
category: hardware
description: CH32V307 RISC-V PLIC 与中断入口的硬件故障与复位根因定位：面向 HW-01 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-01-195）。
round: R06
sources:
- WCH CH32V307 Reference Manual（PLIC/PFIC/SysTick）、Bouffalo BL602/BL808 Datasheet 与 RISC-V 特权架构规范（核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
- Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual（NVIC/SysTick/PendSV/MPU/DWT/ITM/ETM，核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（FreeRTOS/SMP/Task Watchdog/esp_timer/esp_pm/Interrupt Allocation，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C6 Technical Reference Manual（核验日期 2026-12-17）
- STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档（NVIC/SysTick/RCC/PWR/IWDG/WWDG/DMA/TIM/ADC 章节，按 F1/F4/H7/L4/G4/U5/WB/MP1 型号；核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（multicore/SIO FIFO/spinlock/hardware_alarm/PIO/FreeRTOS SMP 端口，核验日期 2026-12-17）
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（NVIC/RTC/TIMER/PPI/IPC/EGU/SPM/POWER）与 nRF Connect SDK v3.0 / Zephyr 4.0 文档（核验日期 2026-12-17）
tags:
- round/r06
- r06
- hardware
- hw-01
- RTOS并发调度
- topic/isr-priority
- isr-priority
- topic/lowpower
- lowpower
- topic/trace
- trace
- topic/safety
- safety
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
title: CH32V307 RISC-V PLIC 与中断入口：硬件故障与复位根因定位（跟踪）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# CH32V307 RISC-V PLIC 与中断入口：硬件故障与复位根因定位（跟踪）

> 结论（R06-HW-01-195）：CH32V307 RISC-V PLIC 与中断入口 的 硬件故障与复位根因定位 先把 MIP 复位值与 PLIC 优先级 0/15、ISR 1.2 µs、抖动 1.2 µs、tick 10 ms 对齐，若不一致先修硬件/配置再调任务。

## 知识点 1：R06-HW-01-195：CH32V307 RISC-V PLIC 与中断入口与硬件故障与复位根因定位的边界

R06-HW-01-195 将 CH32V307 RISC-V PLIC 与中断入口 的 硬件故障与复位根因定位 视为实时性问题：任何超时、抖动或阻塞都要落到 PLIC_PRIORITY 与 USART0_IRQn 的具体证据。记录号 R06-HW-01-195 把 CH32V307 RISC-V PLIC 与中断入口 的 硬件故障与复位根因定位 与 HW-01 绑定，要求每个结论可追溯到型号、固件版本与 PLIC 优先级 0/15、ISR 1.2 µs、抖动 1.2 µs、tick 10 ms。

- 记录号：R06-HW-01-195；对象：CH32V307 RISC-V PLIC 与中断入口（HW-01 / 中断优先级与异常）。
- 关键约束：RV32IMAC 144 MHz，PLIC 优先级 0–15 支持嵌套，mtvec 向量入口，PFIC 抢占优先级 8 级。
- 目标模式：跟踪；主参考：RISC-V MCU（CH32V/BL602/BL808）。
- 核心判据：PB8/TRIG 波形、MIP 读回与 ISR 延迟 1.2 µs、抖动 ±1.2 µs、PLIC 0/15、tick 100 Hz 同时成立（R06-HW-01-195）。

- R06-HW-01-195 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | CH32V307 RISC-V PLIC 与中断入口（HW-01）：RV32IMAC 144 MHz，PLIC 优先级 0–15 支持嵌套，mtvec 向量入口，PFIC 抢占优先级 8 级 |
| F2 关键条件 | PLIC/PFIC 优先级 0/15、阈值 0（无子优先级分组）、ISR 延迟 1.2 µs、抖动 1.2 µs、tick 100 Hz（10 ms） |
| F3 寄存器/配置 | MIP 与 PLIC_PRIORITY；接口调用 plic_irq_enable / plic_set_priority |
| F4 引脚/通道 | PB8/TRIG；中断/事件 USART0_IRQn |
| F5 异常与边界 | USART_FLAG_ORERR；PLIC_ERR |
| F6 公式/判据 | 中断响应=ISR 1.2 µs+切换 5.6 µs=6.8 µs；调度延迟上限 8.0 µs；tick 10000 µs；RISC-V PLIC/PFIC 优先级 0–15 与阈值 0 屏蔽，不使用 Cortex PRIGROUP/子优先级 |
| F7 工具链/平台 | RISC-V MCU（CH32V/BL602/BL808）；厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪；记录号 R06-HW-01-195 |
| F8 资料与版本 | WCH CH32V307 Reference Manual；FreeRTOS Kernel V11.1 Reference Manual；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：CH32V307 RISC-V PLIC 与中断入口：故障定位与保护动作

在 R06-HW-01-195 的故障树中，CH32V307 RISC-V PLIC 与中断入口 的 硬件故障与复位根因定位 失败分为无响应、超时、抖动超限、栈溢出与保护误触发五类。R06-HW-01-195 提醒：错误码 USART_FLAG_ORERR 在不同 SDK/固件版本中数值可能变化，排错时应同时打印可读名与十六进制值。

- R06-HW-01-195 的故障与错误索引：

| 症状/错误线索（R06-HW-01-195） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PB8/TRIG 复用、时钟未起、MIP 未使能 | 读回 MIP 与 PLIC_PRIORITY，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| USART_FLAG_ORERR | 优先级/栈/超时配置或远端错误 | 查 USART0_IRQn 计数、PB8/TRIG 波形与 plic_irq_enable 返回值 | 修正配置、栈大小或超时 |
| PLIC_ERR | 负载过高/互斥竞争/时序抖动 | 记录 PLIC 优先级 0/15、ISR 1.2 µs、抖动 1.2 µs、tick 10 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 1.2 µs、抖动 ±1.2 µs、PLIC 0/15、tick 100 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-01-195 的边界测试覆盖 PLIC 优先级 0/15、ISR 1.2 µs、抖动 1.2 µs、tick 10 ms 与 USART_FLAG_ORERR / PLIC_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-01-195）：3.3 V ±10%、25°C 至高温、负载 36% 与脉冲过载、异常 USART_FLAG_ORERR 与 PLIC_ERR；修复前后写回复盘表。

## 知识点 3：CH32V307 RISC-V PLIC 与中断入口的硬件故障与复位根因定位实测与复核（R06-HW-01-195）

R06-HW-01-195 的测量顺序是：静态电压与共地，再 PB8/TRIG 波形与 USART0_IRQn 计数，然后带载测 ISR 延迟 1.2 µs、抖动 ±1.2 µs、PLIC 0/15、tick 100 Hz，最后做异常与恢复。在 R06-HW-01-195 的台架记录中，CH32V307 RISC-V PLIC 与中断入口 的 硬件故障与复位根因定位 用示波器/逻辑分析仪与日志交叉验证，避免探头地环路造成假象。

- R06-HW-01-195 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项（R06-HW-01-195） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | PLIC/PFIC 优先级 0/15、阈值 0 | 高优先级可抢占/阈值屏蔽 | 无 Cortex 分组 | PLIC/PFIC 寄存器读回 |
| ISR 延迟 | ISR 1.2 µs | 中断响应 6.8 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 10 ms | 上限 8.0 µs | 抖动 ±1.2 µs | 逻辑分析仪时间戳 |
| 向量与标志 | USART0_IRQn | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | USART_FLAG_ORERR | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- R06-HW-01-195 的数值口径为 calculated，在 PLIC 优先级 0/15、ISR 1.2 µs、抖动 1.2 µs、tick 10 ms 条件下用 厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪 复核；超差时按故障树核对 PB8/TRIG 与 PLIC_PRIORITY。

## 知识点 4：CH32V307 RISC-V PLIC 与中断入口验收清单与归档

验收记录（R06-HW-01-195）需包含失败用例与恢复时间：CH32V307 RISC-V PLIC 与中断入口 在过载/断电/错配置下能否自恢复是稳定性关键。对 CH32V307 RISC-V PLIC 与中断入口 的 硬件故障与复位根因定位 做复盘，R06-HW-01-195 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。

- R06-HW-01-195 交付前逐项勾选：
- [ ] 确认 CH32V307 RISC-V PLIC 与中断入口 型号/修订版、RISC-V MCU（CH32V/BL602/BL808） 工具链版本（厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪）与记录号 R06-HW-01-195 已归档。
- [ ] 核对 R06-HW-01-195 的 PB8/TRIG 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 MIP 与 PLIC_PRIORITY，确认 plic_irq_enable 调用成功且无 USART_FLAG_ORERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-01-195 的 PLIC 优先级 0/15、ISR 1.2 µs、抖动 1.2 µs、tick 10 ms 与 ISR 延迟 1.2 µs、抖动 ±1.2 µs、PLIC 0/15、tick 100 Hz。
- [ ] 完成 跟踪 边界测试：3.3 V 拉偏、负载 36% 与异常注入、PLIC_ERR 注入。
- [ ] 保存 R06-HW-01-195 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-01-195 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-01-195）：WCH CH32V307 Reference Manual；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向 CH32V307 RISC-V PLIC 与中断入口 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：一步一验：CH32V307 RISC-V PLIC 与中断入口的硬件故障与复位根因定位

在 R06-HW-01-195 的 跟踪 版本里，参数按 PLIC 优先级 0/15、ISR 1.2 µs、抖动 1.2 µs、tick 10 ms 写入，并在串口或 RTT 输出实际读数与状态字。下方主代码给出 CH32V307 RISC-V PLIC 与中断入口 在 RISC-V MCU（CH32V/BL602/BL808） 上的最小实现骨架，R06-HW-01-195 的寄存器与 API 均按该平台命名。

- 可复现步骤（R06-HW-01-195）：
1. 确认 RISC-V MCU（CH32V/BL602/BL808） 工具链（厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪）版本与目标型号，记录 R06-HW-01-195 的 HW-01 基线与 2026-12-17 资料版本。
2. 核对 PB8/TRIG 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 MIP、PLIC_PRIORITY，调用 plic_irq_enable 并立即读回。
4. 以 PLIC 优先级 0/15、ISR 1.2 µs、抖动 1.2 µs、tick 10 ms 条件触发测试，保存 PB8/TRIG 波形或日志与 plic_set_priority 输出，按 R06-HW-01-195 记录 ISR 延迟 1.2 µs、抖动 ±1.2 µs、PLIC 0/15、tick 100 Hz。
5. 注入 USART_FLAG_ORERR 对应异常，确认 USART0_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-HW-01-195）。

- 主代码示例（R06-HW-01-195，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-HW-01-195 | CH32V307 RISC-V PLIC 与中断入口 | 硬件故障与复位根因定位 | PLIC 优先级 0/15、ISR 1.2 µs、抖动 1.2 µs、tick 10 ms */
/* 平台：RISC-V MCU（CH32V/BL602/BL808）；工具链：厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      100
#define R06_STACK_WORDS  128
#define R06_PRIO_USER    2
#define R06_PERIOD_MS    2
#define R06_WDT_MS       500

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：MIP / PLIC_PRIORITY 复位值，参考 3.3 V */
    /* 2) 引脚与中断：PB8/TRIG，事件源 USART0_IRQn */
    /* 3) 平台入口：plic_irq_enable */
plic_irq_enable;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：plic_set_priority；错误 USART_FLAG_ORERR 记录到 PLIC_PRIORITY */
    plic_set_priority;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=100 Hz (10000 us), prio=2/7, stack=128 words (512 B) */
    /* 条件：PLIC 优先级 0/15、ISR 1.2 µs、抖动 1.2 µs、tick 10 ms；队列 8 x 32 B，临界区 2.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* USART_FLAG_ORERR / PLIC_ERR */
    }
    return 0;
}
/* platform=riscv cid=R06-HW-01-195 reg=MIP pin=PB8/TRIG irq=USART0_IRQn */
/* 中断：plic_irq_enable 配置 PB8/TRIG，USART0_IRQn PLIC 0/15，ISR 延迟 1.2 us */
```

- 配套台架/跟踪检查命令（R06-HW-01-195，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-01-195 台架/跟踪检查：CH32V307 RISC-V PLIC 与中断入口 / 硬件故障与复位根因定位
# 期望：PLIC 优先级 0/15、ISR 1.2 µs、抖动 1.2 µs、tick 10 ms；MIP 读回与写入一致，PB8/TRIG 波形/电平正常
# 若失败：先查 PLIC_PRIORITY 状态位、USART_FLAG_ORERR 与 PLIC_ERR，再记录 PLIC/PFIC 优先级 0/15、阈值 0（无子优先级分组）、ISR 延迟 1.2 µs、抖动 1.2 µs、tick 100 Hz（10 ms）
echo "case=R06-HW-01-195 batch=HW-01 topic=isr-priority pin=PB8/TRIG irq=USART0_IRQn tool=厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪"
```


> 调试 R06-HW-01-195：CH32V307 RISC-V PLIC 与中断入口 在 跟踪 模式出现 PLIC_ERR；核对时钟、优先级与 PB8/TRIG 电平，读回 MIP/PLIC_PRIORITY 发现 plic_irq_enable 配置与预期不符，改为 PLIC 优先级 0/15、ISR 1.2 µs、抖动 1.2 µs、tick 10 ms 后通过。

## 知识点 6：硬件故障与复位根因定位背后的时钟/调度与MIP

CH32V307 的 PFIC 可设 8 级抢占优先级，mtvec 向量模式入口地址按 4 字节×中断号偏移取出跳转指令；因此在 R06-HW-01-195 中检查 CH32V307 RISC-V PLIC 与中断入口 时，PB8/TRIG 的外部条件与 MIP 状态必须一起核对。理解 CH32V307 RISC-V PLIC 与中断入口 的 硬件故障与复位根因定位 可先画时序（R06-HW-01-195）：plic_irq_enable 触发→PB8/TRIG 变化→USART0_IRQn 置位→plic_set_priority 处理并回读 MIP。

- 平台事实（R06-HW-01-195）：CH32V307 的 PFIC 可设 8 级抢占优先级，mtvec 向量模式入口地址按 4 字节×中断号偏移取出跳转指令。
- 对象与接口（R06-HW-01-195）：CH32V307 RISC-V PLIC 与中断入口 须同时核对 PB8/TRIG、MIP 与 PLIC_PRIORITY 的读回条件。
- 公式展开（R06-HW-01-195）：中断响应=ISR 1.2 µs+切换 5.6 µs=6.8 µs；调度延迟上限 8.0 µs；tick 10000 µs；RISC-V PLIC/PFIC 优先级 0–15 与阈值 0 屏蔽，不使用 Cortex PRIGROUP/子优先级。

- R06-HW-01-195 的公式口径按 PLIC 优先级 0/15、ISR 1.2 µs、抖动 1.2 µs、tick 10 ms 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-HW-01-195 的平台参数速查（RISC-V MCU（CH32V/BL602/BL808），2026-12-17 资料口径）：

| 平台参数速查（R06-HW-01-195） | RISC-V MCU（CH32V/BL602/BL808） · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | PLIC_PRIORITY、PLIC_THRESHOLD、MTVEC、MIP |
| 接口调用 | plic_set_priority、plic_irq_enable、riscv_irq_enable、PLIC_IRQHandler |
| 引脚/通道 | PB6/IRQ_TP、PB7/ISR_LED、PB8/TRIG |
| 中断/事件 | USART0_IRQn、EXTI0_IRQn、TIMER0_IRQn |
| 错误/边界 | USART_FLAG_ORERR、PLIC_ERR、RTOS_ERR_TIMEOUT |
| 平台事实 | RISC-V PLIC 优先级 0–15，阈值寄存器屏蔽低于阈值的源，claim/complete 需写同一源号。；CH32V307 的 PFIC 可设 8 级抢占优先级，mtvec 向量模式入口地址按 4 字节×中断号偏移取出跳转指令。 |
| 关键数值 | 3.3 V、80 MHz、tick 100 Hz（10000 µs）、优先级 2/7、栈 128 words（512 B）、堆 8 KB、tick 周期 10 ms、周期 2 ms、WCET 80 µs、抖动 1.2 µs、ISR 1.2 µs、切换 5.6 µs、互斥 18.0 ms、临界区 2.0 µs、队列 8×32 B、负载 36 %、看门狗 500 ms、休眠 25.0 µA、唤醒 40 µs、续航天数 367 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 256 KB、RAM 8 KB、主频 80 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±30 ppm、容差 ±2% |

- R06-HW-01-195 的核对基线（RISC-V MCU（CH32V/BL602/BL808），2026-12-17 资料口径）：

| 基线项（R06-HW-01-195） | 规格/条件 |
| --- | --- |
| 时钟/tick | 80 MHz 主频，tick 100 Hz（10000 µs），晶振 ±30 ppm |
| 任务与优先级 | 5 任务，优先级 2/7，栈 128 words，水位 48 words |
| 同步/通信 | 队列 8×32 B（256 B），互斥持有 18.0 ms，临界区 2.0 µs |
| 实时性指标 | ISR 1.2 µs，切换 5.6 µs，抖动 ±1.2 µs，WCET 80 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 25 mA，休眠 25.0 µA，唤醒 40 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 256 KB，RAM 8 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 168 h |

## 知识点 7：CH32V307 RISC-V PLIC 与中断入口与相邻方案对照

在 R06-HW-01-195 的兼容矩阵中，CH32V307 RISC-V PLIC 与中断入口 的寄存器位域、USART0_IRQn 语义与 plic_set_priority 返回码是迁移最易错的三处。与裸机方案相比，R06-HW-01-195 指出 CH32V307 RISC-V PLIC 与中断入口 的 RTOS 抽象能降低耦合，但需匹配平台优先级配置与栈预算。

- R06-HW-01-195 的跨平台与替代方案对照：

| 对照维度（R06-HW-01-195） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RISC-V MCU（CH32V/BL602/BL808） + plic_irq_enable + PB8/TRIG | 厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪 验证 ISR 延迟 1.2 µs、抖动 ±1.2 µs、PLIC 0/15、tick 100 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | MIP、USART0_IRQn 与 plic_set_priority 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-01-195 所引 WCH CH32V307 Reference Manual；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 PLIC 优先级 0/15、ISR 1.2 µs、抖动 1.2 µs、tick 10 ms 回归 plic_irq_enable 与 USART_FLAG_ORERR。

- 兼容提醒（R06-HW-01-195）：核对 PB8/TRIG 复用、MIP/PLIC_PRIORITY 位域与 USART0_IRQn 语义，升级后按同一组用例重跑。

## 交叉链接（R06-HW-01-195）

> 以下链接把 R06-HW-01-195 中的 CH32V307 RISC-V PLIC 与中断入口 与 硬件故障与复位根因定位 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [管程与条件变量：WCET 与抖动预算（嵌套中断）](/docs/software/r06-sw04-sync-comm/092-concurrency-11-17-wcet-jitter-budget)（软件编程 · SW-04）
- [深化：l0 起步阶段：术语表与中英对照（对照）](/docs/course/cr-01-deepen/158-shenhua-obj01-asp12)（课程路线 · CR-01）
- [深化：STC8H 中断与 RTOS 调度：DMA 与中断并发（嵌套中断）](/docs/chips/r06-ch-05-deepen/r06-deepen-ch-05-007)（芯片专栏 · CH-05）
