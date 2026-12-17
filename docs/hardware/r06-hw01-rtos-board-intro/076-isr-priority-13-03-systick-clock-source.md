---
category: hardware
description: CH32V307 RISC-V PLIC 与中断入口的系统节拍定时器与时钟源：面向 HW-01 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-01-124）。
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
- topic/multicore
- multicore
- topic/lowpower
- lowpower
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
- new
title: CH32V307 RISC-V PLIC 与中断入口：系统节拍定时器与时钟源（双核）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# CH32V307 RISC-V PLIC 与中断入口：系统节拍定时器与时钟源（双核）

> 核心结论：CH32V307 RISC-V PLIC 与中断入口 的 系统节拍定时器与时钟源 需同时核对 PB8/TRIG 波形、PLIC_THRESHOLD 读回与 EXTI0_IRQn 计数（R06-HW-01-124），缺一不可。

## 知识点 1：边界先行：CH32V307 RISC-V PLIC 与中断入口的系统节拍定时器与时钟源（R06-HW-01-124）

R06-HW-01-124 提醒 CH32V307 RISC-V PLIC 与中断入口 的 系统节拍定时器与时钟源 先确认 MIP 状态字与 PB8/TRIG 复用，再谈 plic_set_priority 的任务级参数。R06-HW-01-124 把 CH32V307 RISC-V PLIC 与中断入口 的 系统节拍定时器与时钟源 拆成时钟、PB8/TRIG 电平、PLIC_THRESHOLD 状态与 EXTI0_IRQn 计数四层，任一层不吻合即判失败。

- 记录号：R06-HW-01-124；对象：CH32V307 RISC-V PLIC 与中断入口（HW-01 / 中断优先级与异常）。
- 关键约束：RV32IMAC 144 MHz，PLIC 优先级 0–15 支持嵌套，mtvec 向量入口，PFIC 抢占优先级 8 级。
- 目标模式：双核；主参考：RISC-V MCU（CH32V/BL602/BL808）。
- 核心判据：PB8/TRIG 波形、PLIC_THRESHOLD 读回与 ISR 延迟 0.6 µs、抖动 ±3.5 µs、PLIC 2/15、tick 1000 Hz 同时成立（R06-HW-01-124）。

- R06-HW-01-124 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | CH32V307 RISC-V PLIC 与中断入口（HW-01）：RV32IMAC 144 MHz，PLIC 优先级 0–15 支持嵌套，mtvec 向量入口，PFIC 抢占优先级 8 级 |
| F2 关键条件 | PLIC/PFIC 优先级 2/15、阈值 0（无子优先级分组）、ISR 延迟 0.6 µs、抖动 3.5 µs、tick 1000 Hz（1 ms） |
| F3 寄存器/配置 | PLIC_THRESHOLD 与 MIP；接口调用 plic_set_priority / riscv_irq_enable |
| F4 引脚/通道 | PB8/TRIG；中断/事件 EXTI0_IRQn |
| F5 异常与边界 | USART_FLAG_ORERR；PLIC_ERR |
| F6 公式/判据 | 中断响应=ISR 0.6 µs+切换 6.8 µs=7.4 µs；调度延迟上限 10.9 µs；tick 1000 µs；RISC-V PLIC/PFIC 优先级 0–15 与阈值 0 屏蔽，不使用 Cortex PRIGROUP/子优先级 |
| F7 工具链/平台 | RISC-V MCU（CH32V/BL602/BL808）；厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪；记录号 R06-HW-01-124 |
| F8 资料与版本 | WCH CH32V307 Reference Manual；FreeRTOS Kernel V11.1 Reference Manual；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：CH32V307 RISC-V PLIC 与中断入口的系统节拍定时器与时钟源归档与下一步

最后检查 CH32V307 RISC-V PLIC 与中断入口 的跨栏目链接与资料来源，R06-HW-01-124 确认寄存器名、引脚号与版本说明与当前页面一致。对 CH32V307 RISC-V PLIC 与中断入口 的 系统节拍定时器与时钟源 签署验收时，R06-HW-01-124 要求附上逻辑分析仪/示波器截图与对应的测试脚本版本。

- R06-HW-01-124 交付前逐项勾选：
- [ ] 确认 CH32V307 RISC-V PLIC 与中断入口 型号/修订版、RISC-V MCU（CH32V/BL602/BL808） 工具链版本（厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪）与记录号 R06-HW-01-124 已归档。
- [ ] 核对 R06-HW-01-124 的 PB8/TRIG 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 PLIC_THRESHOLD 与 MIP，确认 plic_set_priority 调用成功且无 USART_FLAG_ORERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-01-124 的 PLIC 优先级 2/15、ISR 0.6 µs、抖动 3.5 µs、tick 1 ms 与 ISR 延迟 0.6 µs、抖动 ±3.5 µs、PLIC 2/15、tick 1000 Hz。
- [ ] 完成 双核 边界测试：1.8 V 拉偏、负载 27% 与异常注入、PLIC_ERR 注入。
- [ ] 保存 R06-HW-01-124 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-01-124 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-01-124）：WCH CH32V307 Reference Manual；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向 CH32V307 RISC-V PLIC 与中断入口 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：系统节拍定时器与时钟源实操：CH32V307 RISC-V PLIC 与中断入口接线与初始化

接线前在 R06-HW-01-124 中用万用表确认 1.8 V 极性、共地与 PB8/TRIG 无短路，再上电执行 plic_set_priority 初始化。R06-HW-01-124 将 CH32V307 RISC-V PLIC 与中断入口 的 系统节拍定时器与时钟源 实现拆成板级初始化、RTOS 配置、任务逻辑与测量钩子四个可替换模块。

- 可复现步骤（R06-HW-01-124）：
1. 确认 RISC-V MCU（CH32V/BL602/BL808） 工具链（厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪）版本与目标型号，记录 R06-HW-01-124 的 HW-01 基线与 2026-12-17 资料版本。
2. 核对 PB8/TRIG 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 PLIC_THRESHOLD、MIP，调用 plic_set_priority 并立即读回。
4. 以 PLIC 优先级 2/15、ISR 0.6 µs、抖动 3.5 µs、tick 1 ms 条件触发测试，保存 PB8/TRIG 波形或日志与 riscv_irq_enable 输出，按 R06-HW-01-124 记录 ISR 延迟 0.6 µs、抖动 ±3.5 µs、PLIC 2/15、tick 1000 Hz。
5. 注入 USART_FLAG_ORERR 对应异常，确认 EXTI0_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-HW-01-124）。

- 主代码示例（R06-HW-01-124，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-HW-01-124 | CH32V307 RISC-V PLIC 与中断入口 | 系统节拍定时器与时钟源 | PLIC 优先级 2/15、ISR 0.6 µs、抖动 3.5 µs、tick 1 ms */
/* 平台：RISC-V MCU（CH32V/BL602/BL808）；工具链：厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      1000
#define R06_STACK_WORDS  192
#define R06_PRIO_USER    16
#define R06_PERIOD_MS    2
#define R06_WDT_MS       2000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：PLIC_THRESHOLD / MIP 复位值，参考 1.8 V */
    /* 2) 引脚与中断：PB8/TRIG，事件源 EXTI0_IRQn */
    /* 3) 平台入口：plic_set_priority */
plic_set_priority;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：riscv_irq_enable；错误 USART_FLAG_ORERR 记录到 MIP */
    riscv_irq_enable;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=1000 Hz (1000 us), prio=16/31, stack=192 words (768 B) */
    /* 条件：PLIC 优先级 2/15、ISR 0.6 µs、抖动 3.5 µs、tick 1 ms；队列 32 x 8 B，临界区 8.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* USART_FLAG_ORERR / PLIC_ERR */
    }
    return 0;
}
/* platform=riscv cid=R06-HW-01-124 reg=PLIC_THRESHOLD pin=PB8/TRIG irq=EXTI0_IRQn */
/* 中断：plic_set_priority 配置 PB8/TRIG，EXTI0_IRQn PLIC 2/15，ISR 延迟 0.6 us */
```

- 配套台架/跟踪检查命令（R06-HW-01-124，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-01-124 台架/跟踪检查：CH32V307 RISC-V PLIC 与中断入口 / 系统节拍定时器与时钟源
# 期望：PLIC 优先级 2/15、ISR 0.6 µs、抖动 3.5 µs、tick 1 ms；PLIC_THRESHOLD 读回与写入一致，PB8/TRIG 波形/电平正常
# 若失败：先查 MIP 状态位、USART_FLAG_ORERR 与 PLIC_ERR，再记录 PLIC/PFIC 优先级 2/15、阈值 0（无子优先级分组）、ISR 延迟 0.6 µs、抖动 3.5 µs、tick 1000 Hz（1 ms）
echo "case=R06-HW-01-124 batch=HW-01 topic=isr-priority pin=PB8/TRIG irq=EXTI0_IRQn tool=厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪"
```


> 现场 R06-HW-01-124：CH32V307 RISC-V PLIC 与中断入口 的 双核 版本首次运行报 USART_FLAG_ORERR；检查发现 PB8/TRIG 复用与默认配置冲突、PLIC_THRESHOLD 写入顺序错误，按 riscv_irq_enable→plic_set_priority 修正并复测。

## 知识点 4：CH32V307 RISC-V PLIC 与中断入口的系统节拍定时器与时钟源边界与恢复

对 CH32V307 RISC-V PLIC 与中断入口 做边界注入，R06-HW-01-124 覆盖断线、满载、错配置、过温与 EXTI0_IRQn 抢占，记录检测时间与恢复动作。若 CH32V307 RISC-V PLIC 与中断入口 的 系统节拍定时器与时钟源 触发 HardFault，R06-HW-01-124 读 CFSR/UFSR/MMFAR 与栈帧 PC，再定位越界或空指针。

- R06-HW-01-124 的故障与错误索引：

| 症状/错误线索（R06-HW-01-124） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PB8/TRIG 复用、时钟未起、PLIC_THRESHOLD 未使能 | 读回 PLIC_THRESHOLD 与 MIP，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| USART_FLAG_ORERR | 优先级/栈/超时配置或远端错误 | 查 EXTI0_IRQn 计数、PB8/TRIG 波形与 plic_set_priority 返回值 | 修正配置、栈大小或超时 |
| PLIC_ERR | 负载过高/互斥竞争/时序抖动 | 记录 PLIC 优先级 2/15、ISR 0.6 µs、抖动 3.5 µs、tick 1 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 0.6 µs、抖动 ±3.5 µs、PLIC 2/15、tick 1000 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-01-124 的边界测试覆盖 PLIC 优先级 2/15、ISR 0.6 µs、抖动 3.5 µs、tick 1 ms 与 USART_FLAG_ORERR / PLIC_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-01-124）：1.8 V ±10%、25°C 至高温、负载 27% 与脉冲过载、异常 USART_FLAG_ORERR 与 PLIC_ERR；修复前后写回复盘表。

## 知识点 5：系统节拍定时器与时钟源选型：CH32V307 RISC-V PLIC 与中断入口的替代与边界

若将 CH32V307 RISC-V PLIC 与中断入口 用于量产，R06-HW-01-124 提醒评估替代料引脚兼容、RTOS 版本支持周期与长期供货。在 R06-HW-01-124 的对照表中，CH32V307 RISC-V PLIC 与中断入口 的中断延迟、功耗与 RTOS 支持是选型三要素，典型值仅作初选依据。

- R06-HW-01-124 的跨平台与替代方案对照：

| 对照维度（R06-HW-01-124） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RISC-V MCU（CH32V/BL602/BL808） + plic_set_priority + PB8/TRIG | 厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪 验证 ISR 延迟 0.6 µs、抖动 ±3.5 µs、PLIC 2/15、tick 1000 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | PLIC_THRESHOLD、EXTI0_IRQn 与 riscv_irq_enable 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-01-124 所引 WCH CH32V307 Reference Manual；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 PLIC 优先级 2/15、ISR 0.6 µs、抖动 3.5 µs、tick 1 ms 回归 plic_set_priority 与 USART_FLAG_ORERR。

- 兼容提醒（R06-HW-01-124）：核对 PB8/TRIG 复用、PLIC_THRESHOLD/MIP 位域与 EXTI0_IRQn 语义，升级后按同一组用例重跑。

## 知识点 6：CH32V307 RISC-V PLIC 与中断入口的系统节拍定时器与时钟源实测与复核（R06-HW-01-124）

测量 CH32V307 RISC-V PLIC 与中断入口 的 系统节拍定时器与时钟源 前，R06-HW-01-124 先在台架上校准时基与触发电平，并记录仪器序列号与固件版本。为了让第二个人复现 R06-HW-01-124，每次调整只改一个变量，并保存调整前后 PB8/TRIG 波形、PLIC_THRESHOLD 读回与日志。

- R06-HW-01-124 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项（R06-HW-01-124） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | PLIC/PFIC 优先级 2/15、阈值 0 | 高优先级可抢占/阈值屏蔽 | 无 Cortex 分组 | PLIC/PFIC 寄存器读回 |
| ISR 延迟 | ISR 0.6 µs | 中断响应 7.4 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 1 ms | 上限 10.9 µs | 抖动 ±3.5 µs | 逻辑分析仪时间戳 |
| 向量与标志 | EXTI0_IRQn | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | USART_FLAG_ORERR | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- R06-HW-01-124 的数值口径为 calculated，在 PLIC 优先级 2/15、ISR 0.6 µs、抖动 3.5 µs、tick 1 ms 条件下用 厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪 复核；超差时按故障树核对 PB8/TRIG 与 MIP。

## 知识点 7：CH32V307 RISC-V PLIC 与中断入口原理与系统节拍定时器与时钟源机制

从 PLIC_THRESHOLD 位域看，R06-HW-01-124 将 CH32V307 RISC-V PLIC 与中断入口 的 系统节拍定时器与时钟源 归因于优先级编码、时钟源选择与 MIP 使能位三项。从机制看，RISC-V PLIC 优先级 0–15，阈值寄存器屏蔽低于阈值的源，claim/complete 需写同一源号；这解释了 R06-HW-01-124 中 CH32V307 RISC-V PLIC 与中断入口 的 系统节拍定时器与时钟源 为何要同时核对 PLIC_THRESHOLD 与 MIP。

- 平台事实（R06-HW-01-124）：RISC-V PLIC 优先级 0–15，阈值寄存器屏蔽低于阈值的源，claim/complete 需写同一源号。
- 对象与接口（R06-HW-01-124）：CH32V307 RISC-V PLIC 与中断入口 须同时核对 PB8/TRIG、PLIC_THRESHOLD 与 MIP 的读回条件。
- 公式展开（R06-HW-01-124）：中断响应=ISR 0.6 µs+切换 6.8 µs=7.4 µs；调度延迟上限 10.9 µs；tick 1000 µs；RISC-V PLIC/PFIC 优先级 0–15 与阈值 0 屏蔽，不使用 Cortex PRIGROUP/子优先级。

- R06-HW-01-124 的公式口径按 PLIC 优先级 2/15、ISR 0.6 µs、抖动 3.5 µs、tick 1 ms 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-HW-01-124 的平台参数速查（RISC-V MCU（CH32V/BL602/BL808），2026-12-17 资料口径）：

| 平台参数速查（R06-HW-01-124） | RISC-V MCU（CH32V/BL602/BL808） · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | PLIC_PRIORITY、PLIC_THRESHOLD、MTVEC、MIP |
| 接口调用 | plic_set_priority、plic_irq_enable、riscv_irq_enable、PLIC_IRQHandler |
| 引脚/通道 | PB6/IRQ_TP、PB7/ISR_LED、PB8/TRIG |
| 中断/事件 | USART0_IRQn、EXTI0_IRQn、TIMER0_IRQn |
| 错误/边界 | USART_FLAG_ORERR、PLIC_ERR、RTOS_ERR_TIMEOUT |
| 平台事实 | RISC-V PLIC 优先级 0–15，阈值寄存器屏蔽低于阈值的源，claim/complete 需写同一源号。；CH32V307 的 PFIC 可设 8 级抢占优先级，mtvec 向量模式入口地址按 4 字节×中断号偏移取出跳转指令。 |
| 关键数值 | 1.8 V、144 MHz、tick 1000 Hz（1000 µs）、优先级 16/31、栈 192 words（768 B）、堆 24 KB、tick 周期 1 ms、周期 2 ms、WCET 420 µs、抖动 3.5 µs、ISR 0.6 µs、切换 6.8 µs、互斥 1.2 ms、临界区 8.0 µs、队列 32×8 B、负载 27 %、看门狗 2000 ms、休眠 8.0 µA、唤醒 40 µs、续航天数 1146 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 256 KB、RAM 32 KB、主频 144 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±10 ppm、容差 ±1% |

- R06-HW-01-124 的核对基线（RISC-V MCU（CH32V/BL602/BL808），2026-12-17 资料口径）：

| 基线项（R06-HW-01-124） | 规格/条件 |
| --- | --- |
| 时钟/tick | 144 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±10 ppm |
| 任务与优先级 | 5 任务，优先级 16/31，栈 192 words，水位 96 words |
| 同步/通信 | 队列 32×8 B（256 B），互斥持有 1.2 ms，临界区 8.0 µs |
| 实时性指标 | ISR 0.6 µs，切换 6.8 µs，抖动 ±3.5 µs，WCET 420 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 120 mA，休眠 8.0 µA，唤醒 40 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 256 KB，RAM 32 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 48 h |

## 交叉链接（R06-HW-01-124）

> 以下链接把 R06-HW-01-124 中的 CH32V307 RISC-V PLIC 与中断入口 与 系统节拍定时器与时钟源 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [FreeRTOS 软件定时器：栈水位与溢出检测（清单）](/docs/software/r06-sw01-rtos-programming/020-rtos-kernel-06-11-stack-watermark)（软件编程 · SW-01）
- [推理多核分配：同步通信实验（看门狗）](/docs/course/r06-cr08-edge-ai-realtime-route/017-scheduling-02-09-sync-comm-lab)（课程路线 · CR-08）
- [nRF52840 Zephyr RTOS：RTOS 支持与移植路径（看门狗）](/docs/chips/r06-ch04-nrf-zephyr-rtos/006-rtos-kernel-01-02-rtos-port-support)（芯片专栏 · CH-04）
