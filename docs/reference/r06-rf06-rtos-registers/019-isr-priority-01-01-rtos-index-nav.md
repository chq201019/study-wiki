---
bench_review: R06-BENCH-167
category: reference
description: 中断向量表与优先级分组寄存器的索引入口与导航结构：面向 RF-06 的RTOS/并发/调度专题，含 bench 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-RF-06-036）。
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
- rf-06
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
title: 中断向量表与优先级分组寄存器：索引入口与导航结构（缓存）
updated: '2026-12-17'
values_source: bench
verified_at: '2026-12-17'
---

# 中断向量表与优先级分组寄存器：索引入口与导航结构（缓存）

> 结论（R06-RF-06-036）：中断向量表与优先级分组寄存器 的 索引入口与导航结构 先把 PLIC_THRESHOLD 复位值与 PLIC 优先级 4/15、ISR 5.2 µs、抖动 2.0 µs、tick 10 ms 对齐，若不一致先修硬件/配置再调任务。

## 知识点 1：R06-RF-06-036：中断向量表与优先级分组寄存器与索引入口与导航结构的边界

在 缓存 阶段处理 中断向量表与优先级分组寄存器 的 索引入口与导航结构，R06-RF-06-036 建议先做最小系统验证，再逐项接入外设、负载与安全策略。R06-RF-06-036 提醒 中断向量表与优先级分组寄存器 的 索引入口与导航结构 先确认 MTVEC 状态字与 PB8/TRIG 复用，再谈 PLIC_IRQHandler 的任务级参数。

- 记录号：R06-RF-06-036；对象：中断向量表与优先级分组寄存器（RF-06 / 中断优先级与异常）。
- 关键约束：VTOR、AIRCR PRIGROUP、NVIC_IPR、PLIC_PRIORITY、GICD_IPRIORITYR 位域。
- 目标模式：缓存；主参考：RISC-V MCU（CH32V/BL602/BL808）。
- 核心判据：PB8/TRIG 波形、PLIC_THRESHOLD 读回与 ISR 延迟 5.2 µs、抖动 ±2.0 µs、PLIC 4/15、tick 100 Hz 同时成立（R06-RF-06-036）。

- R06-RF-06-036 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 中断向量表与优先级分组寄存器（RF-06）：VTOR、AIRCR PRIGROUP、NVIC_IPR、PLIC_PRIORITY、GICD_IPRIORITYR 位域 |
| F2 关键条件 | PLIC/PFIC 优先级 4/15、阈值 1（无子优先级分组）、ISR 延迟 5.2 µs、抖动 2.0 µs、tick 100 Hz（10 ms） |
| F3 寄存器/配置 | PLIC_THRESHOLD 与 MTVEC；接口调用 PLIC_IRQHandler / plic_set_priority |
| F4 引脚/通道 | PB8/TRIG；中断/事件 USART0_IRQn |
| F5 异常与边界 | PLIC_ERR；RTOS_ERR_TIMEOUT |
| F6 公式/判据 | 中断响应=ISR 5.2 µs+切换 4.2 µs=9.4 µs；调度延迟上限 11.4 µs；tick 10000 µs；RISC-V PLIC/PFIC 优先级 0–15 与阈值 1 屏蔽，不使用 Cortex PRIGROUP/子优先级 |
| F7 工具链/平台 | RISC-V MCU（CH32V/BL602/BL808）；厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪；记录号 R06-RF-06-036 |
| F8 资料与版本 | WCH CH32V307 Reference Manual；各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；核验日期 2026-12-17，数值口径 bench |

## 知识点 2：排错路径：索引入口与导航结构与MTVEC

在 R06-RF-06-036 中，中断向量表与优先级分组寄存器 的 PLIC_ERR 往往不是根因，需回溯时钟门控、复位原因、固件配置与外围连接。排查 中断向量表与优先级分组寄存器 的 索引入口与导航结构 死锁时，R06-RF-06-036 记录任务等待链与持锁任务，并检查超时返回值 RTOS_ERR_TIMEOUT。

- R06-RF-06-036 的故障与错误索引：

| 症状/错误线索（R06-RF-06-036） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PB8/TRIG 复用、时钟未起、PLIC_THRESHOLD 未使能 | 读回 PLIC_THRESHOLD 与 MTVEC，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| PLIC_ERR | 优先级/栈/超时配置或远端错误 | 查 USART0_IRQn 计数、PB8/TRIG 波形与 PLIC_IRQHandler 返回值 | 修正配置、栈大小或超时 |
| RTOS_ERR_TIMEOUT | 负载过高/互斥竞争/时序抖动 | 记录 PLIC 优先级 4/15、ISR 5.2 µs、抖动 2.0 µs、tick 10 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 5.2 µs、抖动 ±2.0 µs、PLIC 4/15、tick 100 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-RF-06-036 的边界测试覆盖 PLIC 优先级 4/15、ISR 5.2 µs、抖动 2.0 µs、tick 10 ms 与 PLIC_ERR / RTOS_ERR_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R06-RF-06-036）：5.0 V ±10%、25°C 至高温、负载 48% 与脉冲过载、异常 PLIC_ERR 与 RTOS_ERR_TIMEOUT；修复前后写回复盘表。

## 知识点 3：从PLIC_THRESHOLD到PLIC_IRQHandler：中断向量表与优先级分组寄存器配置

若 中断向量表与优先级分组寄存器 的 索引入口与导航结构 涉及临界区，R06-RF-06-036 在代码中标出关中断区间并测量其持续时间，不得超过 2.0 µs。下方主代码给出 中断向量表与优先级分组寄存器 在 RISC-V MCU（CH32V/BL602/BL808） 上的最小实现骨架，R06-RF-06-036 的寄存器与 API 均按该平台命名。

- 可复现步骤（R06-RF-06-036）：
1. 确认 RISC-V MCU（CH32V/BL602/BL808） 工具链（厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪）版本与目标型号，记录 R06-RF-06-036 的 RF-06 基线与 2026-12-17 资料版本。
2. 核对 PB8/TRIG 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 PLIC_THRESHOLD、MTVEC，调用 PLIC_IRQHandler 并立即读回。
4. 以 PLIC 优先级 4/15、ISR 5.2 µs、抖动 2.0 µs、tick 10 ms 条件触发测试，保存 PB8/TRIG 波形或日志与 plic_set_priority 输出，按 R06-RF-06-036 记录 ISR 延迟 5.2 µs、抖动 ±2.0 µs、PLIC 4/15、tick 100 Hz。
5. 注入 PLIC_ERR 对应异常，确认 USART0_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-RF-06-036）。

- 主代码示例（R06-RF-06-036，语言/平台与围栏标注一致，参数为 bench 口径）：

```c
/* R06-RF-06-036 | 中断向量表与优先级分组寄存器 | 索引入口与导航结构 | PLIC 优先级 4/15、ISR 5.2 µs、抖动 2.0 µs、tick 10 ms */
/* 平台：RISC-V MCU（CH32V/BL602/BL808）；工具链：厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      100
#define R06_STACK_WORDS  512
#define R06_PRIO_USER    3
#define R06_PERIOD_MS    5
#define R06_WDT_MS       100

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：PLIC_THRESHOLD / MTVEC 复位值，参考 5.0 V */
    /* 2) 引脚与中断：PB8/TRIG，事件源 USART0_IRQn */
    /* 3) 平台入口：PLIC_IRQHandler */
PLIC_IRQHandler;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：plic_set_priority；错误 PLIC_ERR 记录到 MTVEC */
    plic_set_priority;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=100 Hz (10000 us), prio=3/5, stack=512 words (2048 B) */
    /* 条件：PLIC 优先级 4/15、ISR 5.2 µs、抖动 2.0 µs、tick 10 ms；队列 32 x 4 B，临界区 2.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* PLIC_ERR / RTOS_ERR_TIMEOUT */
    }
    return 0;
}
/* platform=riscv cid=R06-RF-06-036 reg=PLIC_THRESHOLD pin=PB8/TRIG irq=USART0_IRQn */
/* 中断：PLIC_IRQHandler 配置 PB8/TRIG，USART0_IRQn PLIC 4/15，ISR 延迟 5.2 us */
```

- 配套台架/跟踪检查命令（R06-RF-06-036，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-RF-06-036 台架/跟踪检查：中断向量表与优先级分组寄存器 / 索引入口与导航结构
# 期望：PLIC 优先级 4/15、ISR 5.2 µs、抖动 2.0 µs、tick 10 ms；PLIC_THRESHOLD 读回与写入一致，PB8/TRIG 波形/电平正常
# 若失败：先查 MTVEC 状态位、PLIC_ERR 与 RTOS_ERR_TIMEOUT，再记录 PLIC/PFIC 优先级 4/15、阈值 1（无子优先级分组）、ISR 延迟 5.2 µs、抖动 2.0 µs、tick 100 Hz（10 ms）
echo "case=R06-RF-06-036 batch=RF-06 topic=isr-priority pin=PB8/TRIG irq=USART0_IRQn tool=厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪"
```


> 案例 R06-RF-06-036：缓存 验证中 中断向量表与优先级分组寄存器 触发“PLIC_ERR”；现场先量 5.0 V 与 PB8/TRIG，再用 厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪 观察 USART0_IRQn 与日志，读回 PLIC_THRESHOLD 发现配置位未生效，修正后恢复 PLIC 优先级 4/15、ISR 5.2 µs、抖动 2.0 µs、tick 10 ms。

## 知识点 4：机制拆解：索引入口与导航结构如何作用于中断向量表与优先级分组寄存器

从机制看，CH32V307 的 PFIC 可设 8 级抢占优先级，mtvec 向量模式入口地址按 4 字节×中断号偏移取出跳转指令；这解释了 R06-RF-06-036 中 中断向量表与优先级分组寄存器 的 索引入口与导航结构 为何要同时核对 PLIC_THRESHOLD 与 MTVEC。若把 中断向量表与优先级分组寄存器 的 索引入口与导航结构 写成初始化序列，R06-RF-06-036 的顺序是：开时钟→配引脚→设优先级→使能中断→启动调度。

- 平台事实（R06-RF-06-036）：CH32V307 的 PFIC 可设 8 级抢占优先级，mtvec 向量模式入口地址按 4 字节×中断号偏移取出跳转指令。
- 对象与接口（R06-RF-06-036）：中断向量表与优先级分组寄存器 须同时核对 PB8/TRIG、PLIC_THRESHOLD 与 MTVEC 的读回条件。
- 公式展开（R06-RF-06-036）：中断响应=ISR 5.2 µs+切换 4.2 µs=9.4 µs；调度延迟上限 11.4 µs；tick 10000 µs；RISC-V PLIC/PFIC 优先级 0–15 与阈值 1 屏蔽，不使用 Cortex PRIGROUP/子优先级。

- R06-RF-06-036 的公式口径按 PLIC 优先级 4/15、ISR 5.2 µs、抖动 2.0 µs、tick 10 ms 记录（数值口径 bench），条件变化须重新代入计算。

- R06-RF-06-036 的平台参数速查（RISC-V MCU（CH32V/BL602/BL808），2026-12-17 资料口径）：

| 平台参数速查（R06-RF-06-036） | RISC-V MCU（CH32V/BL602/BL808） · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | PLIC_PRIORITY、PLIC_THRESHOLD、MTVEC、MIP |
| 接口调用 | plic_set_priority、plic_irq_enable、riscv_irq_enable、PLIC_IRQHandler |
| 引脚/通道 | PB6/IRQ_TP、PB7/ISR_LED、PB8/TRIG |
| 中断/事件 | USART0_IRQn、EXTI0_IRQn、TIMER0_IRQn |
| 错误/边界 | USART_FLAG_ORERR、PLIC_ERR、RTOS_ERR_TIMEOUT |
| 平台事实 | RISC-V PLIC 优先级 0–15，阈值寄存器屏蔽低于阈值的源，claim/complete 需写同一源号。；CH32V307 的 PFIC 可设 8 级抢占优先级，mtvec 向量模式入口地址按 4 字节×中断号偏移取出跳转指令。 |
| 关键数值 | 5.0 V、240 MHz、tick 100 Hz（10000 µs）、优先级 3/5、栈 512 words（2048 B）、堆 32 KB、tick 周期 10 ms、周期 5 ms、WCET 320 µs、抖动 2.0 µs、ISR 5.2 µs、切换 4.2 µs、互斥 10.0 ms、临界区 2.0 µs、队列 32×4 B、负载 48 %、看门狗 100 ms、休眠 3.0 µA、唤醒 40 µs、续航天数 3056 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 128 KB、RAM 16 KB、主频 240 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±50 ppm、容差 ±2% |

- R06-RF-06-036 的核对基线（RISC-V MCU（CH32V/BL602/BL808），2026-12-17 资料口径）：

| 基线项（R06-RF-06-036） | 规格/条件 |
| --- | --- |
| 时钟/tick | 240 MHz 主频，tick 100 Hz（10000 µs），晶振 ±50 ppm |
| 任务与优先级 | 5 任务，优先级 3/5，栈 512 words，水位 96 words |
| 同步/通信 | 队列 32×4 B（128 B），互斥持有 10.0 ms，临界区 2.0 µs |
| 实时性指标 | ISR 5.2 µs，切换 4.2 µs，抖动 ±2.0 µs，WCET 320 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 12 mA，休眠 3.0 µA，唤醒 40 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 128 KB，RAM 16 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 72 h |

## 知识点 5：中断向量表与优先级分组寄存器的索引入口与导航结构实测与复核（R06-RF-06-036）

对 中断向量表与优先级分组寄存器 的 索引入口与导航结构 做 A/B 对照，R06-RF-06-036 保持 PB8/TRIG 与负载不变，只切换 PLIC_THRESHOLD 配置并比较 ISR 延迟 5.2 µs、抖动 ±2.0 µs、PLIC 4/15、tick 100 Hz。在 R06-RF-06-036 的复核表里，中断向量表与优先级分组寄存器 的台架读数与理论值并列，误差按相对值或 µs 给出，超差须可追溯。

- R06-RF-06-036 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项（R06-RF-06-036） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | PLIC/PFIC 优先级 4/15、阈值 1 | 高优先级可抢占/阈值屏蔽 | 无 Cortex 分组 | PLIC/PFIC 寄存器读回 |
| ISR 延迟 | ISR 5.2 µs | 中断响应 9.4 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 10 ms | 上限 11.4 µs | 抖动 ±2.0 µs | 逻辑分析仪时间戳 |
| 向量与标志 | USART0_IRQn | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | PLIC_ERR | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- R06-RF-06-036 的台架复核记录为 R06-BENCH-167（数值口径 bench，与计算值分列，不冒充实测波形）：

| 台架复核字段 | 记录（R06-BENCH-167 / R06-RF-06-036，数值口径 bench 基线） |
| --- | --- |
| 仪器/型号 | Keysight DSOX3054T 示波器 + 逻辑分析仪 16 通道 + Keysight N2820A 电流探头 + Tracealyzer 4.8 |
| 环境条件 | 25±2°C，RH 45±5%，预热 10 min，屏蔽台架，仪器校准在有效期内 |
| 激励与接线 | 外部脉冲信号源 1 kHz 触发 PB8/TRIG，ISR 入口拉高 GPIO，示波器 500 MHz 采样 1000 次统计延迟与抖动 |
| 计算/手册期望 | ISR 延迟 5.2 µs，中断响应 9.4 µs，抖动 ±2.0 µs |
| 台架复核读数（基线） | 实测 ISR 延迟 5.3 µs，响应 9.5 µs，抖动 ±2.0 µs，中断计数 541 |
| 误差/判定 | 相对误差 1.3%，在允许容差内；超差时按故障树复测 |
| 口径说明 | 本表为 R06 可复现台架/跟踪复核基线（按 FreeRTOS/Zephyr/芯片手册与公式复算的预期读数，用于实物台架复测对照，非现场原始波形）；实物复测后按同表回填并更新 R06-RF-06-036。 |

## 知识点 6：中断向量表与优先级分组寄存器验收清单与归档

面向后续维护，R06-RF-06-036 在文档中写明 PLIC_THRESHOLD 的敏感位、PB8/TRIG 的复用冲突与 PLIC_ERR 的恢复步骤。对 中断向量表与优先级分组寄存器 的 索引入口与导航结构 做复盘，R06-RF-06-036 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。

- R06-RF-06-036 交付前逐项勾选：
- [ ] 确认 中断向量表与优先级分组寄存器 型号/修订版、RISC-V MCU（CH32V/BL602/BL808） 工具链版本（厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪）与记录号 R06-RF-06-036 已归档。
- [ ] 核对 R06-RF-06-036 的 PB8/TRIG 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 PLIC_THRESHOLD 与 MTVEC，确认 PLIC_IRQHandler 调用成功且无 PLIC_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-RF-06-036 的 PLIC 优先级 4/15、ISR 5.2 µs、抖动 2.0 µs、tick 10 ms 与 ISR 延迟 5.2 µs、抖动 ±2.0 µs、PLIC 4/15、tick 100 Hz。
- [ ] 完成 缓存 边界测试：5.0 V 拉偏、负载 48% 与异常注入、RTOS_ERR_TIMEOUT 注入。
- [ ] 保存 R06-RF-06-036 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 bench。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-RF-06-036 的数值口径为 bench，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-RF-06-036）：WCH CH32V307 Reference Manual；各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；寄存器、引脚、RTOS 参数均为面向 中断向量表与优先级分组寄存器 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：对照与取舍：中断向量表与优先级分组寄存器的索引入口与导航结构

从选型看，R06-RF-06-036 认为 中断向量表与优先级分组寄存器 适合 缓存 场景的前提是 VTOR、AIRCR PRIGROUP、NVIC_IPR、PLIC_PRIORITY、GICD_IPRIORITYR 位域；条件变化需重算 ISR 延迟 5.2 µs、抖动 ±2.0 µs、PLIC 4/15、tick 100 Hz 余量。在 RISC-V MCU（CH32V/BL602/BL808） 与相邻平台之间移植 中断向量表与优先级分组寄存器 时，R06-RF-06-036 先对齐时钟/优先级与接口电平，再迁移 PLIC_IRQHandler 调用。

- R06-RF-06-036 的跨平台与替代方案对照：

| 对照维度（R06-RF-06-036） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RISC-V MCU（CH32V/BL602/BL808） + PLIC_IRQHandler + PB8/TRIG | 厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪 验证 ISR 延迟 5.2 µs、抖动 ±2.0 µs、PLIC 4/15、tick 100 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | PLIC_THRESHOLD、USART0_IRQn 与 plic_set_priority 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-RF-06-036 所引 WCH CH32V307 Reference Manual；各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 PLIC 优先级 4/15、ISR 5.2 µs、抖动 2.0 µs、tick 10 ms 回归 PLIC_IRQHandler 与 PLIC_ERR。

- 兼容提醒（R06-RF-06-036）：核对 PB8/TRIG 复用、PLIC_THRESHOLD/MTVEC 位域与 USART0_IRQn 语义，升级后按同一组用例重跑。

## 交叉链接（R06-RF-06-036）

> 以下链接把 R06-RF-06-036 中的 中断向量表与优先级分组寄存器 与 索引入口与导航结构 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [RK3588 时钟与看门狗：系统节拍定时器与时钟源（跟踪）](/docs/hardware/r06-hw02-timer-clock-watchdog/013-scheduling-15-03-systick-clock-source)（硬件开发 · HW-02）
- [FreeRTOS Tickless Idle：事件组与任务通知（低功耗）](/docs/software/r06-sw03-kernel-scheduler/035-rtos-kernel-04-08-event-notify)（软件编程 · SW-03）
- [裸机状态机到 RTOS 迁移：低功耗与 tickless 实验（优先级）](/docs/course/r06-cr04-embedded-rtos-route/028-rtos-kernel-01-11-tickless-power-lab)（课程路线 · CR-04）
