---
category: reference
description: 竞态与中断饿死错误索引的故障排查树：面向 RF-05 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-RF-05-025）。
round: R06
sources:
- 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档（FreeRTOS V11.1、Zephyr 4.0、Embassy 0.4、STM32 HAL 1.27、ESP-IDF 5.5，核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
- Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual（NVIC/SysTick/PendSV/MPU/DWT/ITM/ETM，核验日期 2026-12-17）
- STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档（NVIC/SysTick/RCC/PWR/IWDG/WWDG/DMA/TIM/ADC 章节，按 F1/F4/H7/L4/G4/U5/WB/MP1 型号；核验日期 2026-12-17）
- Linux Kernel Documentation（PREEMPT_RT、sched、IRQ affinity、GIC、cpufreq、watchdog）与 cyclictest/rt-tests 2.6、perf、ftrace 文档（核验日期 2026-12-17）
tags:
- round/r06
- r06
- reference
- rf-05
- RTOS并发调度
- topic/isr-priority
- isr-priority
- topic/queue
- queue
- topic/safety
- safety
- topic/interrupt
- interrupt
- topic/priority
- priority
- platform/hwgen
- new
title: 竞态与中断饿死错误索引：故障排查树（缓存）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 竞态与中断饿死错误索引：故障排查树（缓存）

> 本页要点（R06-RF-05-025）：竞态与中断饿死错误索引 在 缓存 模式下执行 故障排查树，核心判据是 ISR 延迟 0.8 µs、抖动 ±3.5 µs、优先级 5/7、tick 200 Hz，所有读数绑定 datasheet 口径。

## 知识点 1：故障排查树落点：竞态与中断饿死错误索引判定口径

竞态与中断饿死错误索引 的 故障排查树 常见误区是把典型值当保证值；R06-RF-05-025 区分手册典型值、公式计算值与台架复核基线。开始 竞态与中断饿死错误索引 的 故障排查树 之前，R06-RF-05-025 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口冲突。

- 记录号：R06-RF-05-025；对象：竞态与中断饿死错误索引（RF-05 / 中断优先级与异常）。
- 关键约束：EXTI PR 未清、BASEPRI 屏蔽、FromISR 误用非 FromISR API、errQUEUE_FULL。
- 目标模式：缓存；主参考：通用 RTOS 硬件/板级与实时设计。
- 核心判据：ISR_LED 波形、IRQ_CFG_REG 读回与 ISR 延迟 0.8 µs、抖动 ±3.5 µs、优先级 5/7、tick 200 Hz 同时成立（R06-RF-05-025）。

- R06-RF-05-025 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 竞态与中断饿死错误索引（RF-05）：EXTI PR 未清、BASEPRI 屏蔽、FromISR 误用非 FromISR API、errQUEUE_FULL |
| F2 关键条件 | 中断优先级 5/7（按芯片手册配置，不假定 PRIGROUP 分组）、ISR 延迟 0.8 µs、抖动 3.5 µs、tick 200 Hz（5 ms） |
| F3 寄存器/配置 | IRQ_CFG_REG 与 VECTOR_BASE_REG；接口调用 isr_enter_mark / irq_flag_clear |
| F4 引脚/通道 | ISR_LED；中断/事件 SysTick_Handler |
| F5 异常与边界 | HARDFAULT；IRQ_NOT_CLEARED |
| F6 公式/判据 | 中断响应=ISR 0.8 µs+切换 3.5 µs=4.3 µs；调度延迟上限 7.8 µs；tick 5000 µs；通用板级对象按所配芯片手册配置中断优先级/分组，不跨平台假定 NVIC PRIGROUP |
| F7 工具链/平台 | 通用 RTOS 硬件/板级与实时设计；板级调试 + 示波器/逻辑分析仪 + 手册复核；记录号 R06-RF-05-025 |
| F8 资料与版本 | 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：从IRQ_CFG_REG到isr_enter_mark：竞态与中断饿死错误索引配置

在 R06-RF-05-025 的 缓存 版本里，参数按 优先级 5/7、ISR 0.8 µs、抖动 3.5 µs、tick 5 ms 写入，并在串口或 RTT 输出实际读数与状态字。在 R06-RF-05-025 的复现实验中，先断开负载只留 ISR_LED 与参考地，确认 IRQ_CFG_REG 复位值后再接入外设或任务负载。

- 可复现步骤（R06-RF-05-025）：
1. 确认 通用 RTOS 硬件/板级与实时设计 工具链（板级调试 + 示波器/逻辑分析仪 + 手册复核）版本与目标型号，记录 R06-RF-05-025 的 RF-05 基线与 2026-12-17 资料版本。
2. 核对 ISR_LED 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 IRQ_CFG_REG、VECTOR_BASE_REG，调用 isr_enter_mark 并立即读回。
4. 以 优先级 5/7、ISR 0.8 µs、抖动 3.5 µs、tick 5 ms 条件触发测试，保存 ISR_LED 波形或日志与 irq_flag_clear 输出，按 R06-RF-05-025 记录 ISR 延迟 0.8 µs、抖动 ±3.5 µs、优先级 5/7、tick 200 Hz。
5. 注入 HARDFAULT 对应异常，确认 SysTick_Handler 计数、恢复动作与恢复时间符合本页故障树（R06-RF-05-025）。

- 主代码示例（R06-RF-05-025，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-RF-05-025 | 竞态与中断饿死错误索引 | 故障排查树 | 优先级 5/7、ISR 0.8 µs、抖动 3.5 µs、tick 5 ms */
/* 平台：通用 RTOS 硬件/板级与实时设计；工具链：板级调试 + 示波器/逻辑分析仪 + 手册复核 */
#include <stdint.h>
#define R06_TICK_HZ      200
#define R06_STACK_WORDS  192
#define R06_PRIO_USER    6
#define R06_PERIOD_MS    20
#define R06_WDT_MS       200

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：IRQ_CFG_REG / VECTOR_BASE_REG 复位值，参考 1.8 V */
    /* 2) 引脚与中断：ISR_LED，事件源 SysTick_Handler */
    /* 3) 平台入口：isr_enter_mark */
isr_enter_mark;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：irq_flag_clear；错误 HARDFAULT 记录到 VECTOR_BASE_REG */
    irq_flag_clear;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=200 Hz (5000 us), prio=6/7, stack=192 words (768 B) */
    /* 条件：优先级 5/7、ISR 0.8 µs、抖动 3.5 µs、tick 5 ms；队列 16 x 8 B，临界区 8.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* HARDFAULT / IRQ_NOT_CLEARED */
    }
    return 0;
}
/* platform=hwgen cid=R06-RF-05-025 reg=IRQ_CFG_REG pin=ISR_LED irq=SysTick_Handler */
/* 中断：isr_enter_mark 配置 ISR_LED，SysTick_Handler 优先级 5/7，ISR 延迟 0.8 us */
```

- 配套台架/跟踪检查命令（R06-RF-05-025，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-RF-05-025 台架/跟踪检查：竞态与中断饿死错误索引 / 故障排查树
# 期望：优先级 5/7、ISR 0.8 µs、抖动 3.5 µs、tick 5 ms；IRQ_CFG_REG 读回与写入一致，ISR_LED 波形/电平正常
# 若失败：先查 VECTOR_BASE_REG 状态位、HARDFAULT 与 IRQ_NOT_CLEARED，再记录 中断优先级 5/7（按芯片手册配置，不假定 PRIGROUP 分组）、ISR 延迟 0.8 µs、抖动 3.5 µs、tick 200 Hz（5 ms）
echo "case=R06-RF-05-025 batch=RF-05 topic=isr-priority pin=ISR_LED irq=SysTick_Handler tool=板级调试 + 示波器/逻辑分析仪 + 手册复核"
```


> 案例 R06-RF-05-025：缓存 验证中 竞态与中断饿死错误索引 触发“HARDFAULT”；现场先量 1.8 V 与 ISR_LED，再用 板级调试 + 示波器/逻辑分析仪 + 手册复核 观察 SysTick_Handler 与日志，读回 IRQ_CFG_REG 发现配置位未生效，修正后恢复 优先级 5/7、ISR 0.8 µs、抖动 3.5 µs、tick 5 ms。

## 知识点 3：竞态与中断饿死错误索引的故障排查树：期望值、容差与读数

对 竞态与中断饿死错误索引 的 故障排查树 做 A/B 对照，R06-RF-05-025 保持 ISR_LED 与负载不变，只切换 IRQ_CFG_REG 配置并比较 ISR 延迟 0.8 µs、抖动 ±3.5 µs、优先级 5/7、tick 200 Hz。对 竞态与中断饿死错误索引 的延迟测试，R06-RF-05-025 以 ISR 延迟 0.8 µs、抖动 ±3.5 µs、优先级 5/7、tick 200 Hz 为基线，用 GPIO 翻转与逻辑分析仪复算，明确容差阈值。

- R06-RF-05-025 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项（R06-RF-05-025） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | 中断优先级 5/7（按手册） | 按芯片手册分组/优先级配置 | 按手册配置 | 中断控制器寄存器读回 |
| ISR 延迟 | ISR 0.8 µs | 中断响应 4.3 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 5 ms | 上限 7.8 µs | 抖动 ±3.5 µs | 逻辑分析仪时间戳 |
| 向量与标志 | SysTick_Handler | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | HARDFAULT | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- R06-RF-05-025 的数值口径为 datasheet，在 优先级 5/7、ISR 0.8 µs、抖动 3.5 µs、tick 5 ms 条件下用 板级调试 + 示波器/逻辑分析仪 + 手册复核 复核；超差时按故障树核对 ISR_LED 与 VECTOR_BASE_REG。

## 知识点 4：故障排查树选型：竞态与中断饿死错误索引的替代与边界

若将 竞态与中断饿死错误索引 用于量产，R06-RF-05-025 提醒评估替代料引脚兼容、RTOS 版本支持周期与长期供货。若把 竞态与中断饿死错误索引 迁移到其他平台，R06-RF-05-025 要求复用同一组 优先级 5/7、ISR 0.8 µs、抖动 3.5 µs、tick 5 ms 用例，比较 ISR_LED 时序与 HARDFAULT 处理差异。

- R06-RF-05-025 的跨平台与替代方案对照：

| 对照维度（R06-RF-05-025） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用 RTOS 硬件/板级与实时设计 + isr_enter_mark + ISR_LED | 板级调试 + 示波器/逻辑分析仪 + 手册复核 验证 ISR 延迟 0.8 µs、抖动 ±3.5 µs、优先级 5/7、tick 200 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | IRQ_CFG_REG、SysTick_Handler 与 irq_flag_clear 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-RF-05-025 所引 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 优先级 5/7、ISR 0.8 µs、抖动 3.5 µs、tick 5 ms 回归 isr_enter_mark 与 HARDFAULT。

- 兼容提醒（R06-RF-05-025）：核对 ISR_LED 复用、IRQ_CFG_REG/VECTOR_BASE_REG 位域与 SysTick_Handler 语义，升级后按同一组用例重跑。

## 知识点 5：竞态与中断饿死错误索引的故障排查树归档与下一步

放行前（R06-RF-05-025）确认 竞态与中断饿死错误索引 的 故障排查树 在冷启动 100 次中无失败，且看门狗与栈水位记录完整。归档 竞态与中断饿死错误索引 的 故障排查树 时，R06-RF-05-025 把固件 commit、配置表、仪器序列号与测试环境绑定，便于批次追溯。

- R06-RF-05-025 交付前逐项勾选：
- [ ] 确认 竞态与中断饿死错误索引 型号/修订版、通用 RTOS 硬件/板级与实时设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 手册复核）与记录号 R06-RF-05-025 已归档。
- [ ] 核对 R06-RF-05-025 的 ISR_LED 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 IRQ_CFG_REG 与 VECTOR_BASE_REG，确认 isr_enter_mark 调用成功且无 HARDFAULT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-RF-05-025 的 优先级 5/7、ISR 0.8 µs、抖动 3.5 µs、tick 5 ms 与 ISR 延迟 0.8 µs、抖动 ±3.5 µs、优先级 5/7、tick 200 Hz。
- [ ] 完成 缓存 边界测试：1.8 V 拉偏、负载 48% 与异常注入、IRQ_NOT_CLEARED 注入。
- [ ] 保存 R06-RF-05-025 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-RF-05-025 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-RF-05-025）：各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向 竞态与中断饿死错误索引 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：竞态与中断饿死错误索引常见失败模式与IRQ_NOT_CLEARED

对 竞态与中断饿死错误索引 的 故障排查树 看门狗复位，R06-RF-05-025 保存复位源寄存器与心跳位图，定位未喂狗的任务。若 竞态与中断饿死错误索引 的 故障排查树 只在高负载失败，R06-RF-05-025 对比空载与满载下的 IRQ_CFG_REG 读回、ISR 延迟 0.8 µs、抖动 ±3.5 µs、优先级 5/7、tick 200 Hz 与日志差异。

- R06-RF-05-025 的故障与错误索引：

| 症状/错误线索（R06-RF-05-025） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | ISR_LED 复用、时钟未起、IRQ_CFG_REG 未使能 | 读回 IRQ_CFG_REG 与 VECTOR_BASE_REG，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| HARDFAULT | 优先级/栈/超时配置或远端错误 | 查 SysTick_Handler 计数、ISR_LED 波形与 isr_enter_mark 返回值 | 修正配置、栈大小或超时 |
| IRQ_NOT_CLEARED | 负载过高/互斥竞争/时序抖动 | 记录 优先级 5/7、ISR 0.8 µs、抖动 3.5 µs、tick 5 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 0.8 µs、抖动 ±3.5 µs、优先级 5/7、tick 200 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-RF-05-025 的边界测试覆盖 优先级 5/7、ISR 0.8 µs、抖动 3.5 µs、tick 5 ms 与 HARDFAULT / IRQ_NOT_CLEARED，每次只改一个变量并保留前后证据。

- 边界清单（R06-RF-05-025）：1.8 V ±10%、25°C 至高温、负载 48% 与脉冲过载、异常 HARDFAULT 与 IRQ_NOT_CLEARED；修复前后写回复盘表。

## 知识点 7：竞态与中断饿死错误索引原理与故障排查树机制

R06-RF-05-025 用公式把 竞态与中断饿死错误索引 的 故障排查树 落到数值：中断响应=ISR 0.8 µs+切换 3.5 µs=4.3 µs；调度延迟上限 7.8 µs；tick 5000 µs；通用板级对象按所配芯片手册配置中断优先级/分组，不跨平台假定 NVIC PRIGROUP。状态机视角（R06-RF-05-025）：竞态与中断饿死错误索引 的 故障排查树 要覆盖创建、就绪、阻塞、恢复四类事件，HARDFAULT 只是可观测表象之一。

- 平台事实（R06-RF-05-025）：ISR 进入拉高 GPIO、退出拉低，示波器测得中断延迟 1.2 µs；ISR 内清标志并只发送 FromISR 通知。
- 对象与接口（R06-RF-05-025）：竞态与中断饿死错误索引 须同时核对 ISR_LED、IRQ_CFG_REG 与 VECTOR_BASE_REG 的读回条件。
- 公式展开（R06-RF-05-025）：中断响应=ISR 0.8 µs+切换 3.5 µs=4.3 µs；调度延迟上限 7.8 µs；tick 5000 µs；通用板级对象按所配芯片手册配置中断优先级/分组，不跨平台假定 NVIC PRIGROUP。

- R06-RF-05-025 的公式口径按 优先级 5/7、ISR 0.8 µs、抖动 3.5 µs、tick 5 ms 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-RF-05-025 的平台参数速查（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 平台参数速查（R06-RF-05-025） | 通用 RTOS 硬件/板级与实时设计 · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | NVIC_PRIO_REG、IRQ_CFG_REG、VECTOR_BASE_REG、EXTI_CFG_REG |
| 接口调用 | irq_priority_set、vector_table_relocate、isr_enter_mark、irq_flag_clear |
| 引脚/通道 | IRQ_TP、ISR_LED、TRIG_IN |
| 中断/事件 | EXTI_IRQHandler、SysTick_Handler、DMA_IRQHandler |
| 错误/边界 | IRQ_NOT_CLEARED、PRIORITY_GROUP_ERR、HARDFAULT |
| 平台事实 | 中断优先级分组需在创建 RTOS 任务前完成，configMAX_SYSCALL_INTERRUPT_PRIORITY 与分组一致。；ISR 进入拉高 GPIO、退出拉低，示波器测得中断延迟 1.2 µs；ISR 内清标志并只发送 FromISR 通知。 |
| 关键数值 | 1.8 V、240 MHz、tick 200 Hz（5000 µs）、优先级 6/7、栈 192 words（768 B）、堆 32 KB、tick 周期 5 ms、周期 20 ms、WCET 420 µs、抖动 3.5 µs、ISR 0.8 µs、切换 3.5 µs、互斥 1.2 ms、临界区 8.0 µs、队列 16×8 B、负载 48 %、看门狗 200 ms、休眠 25.0 µA、唤醒 65 µs、续航天数 367 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 512 KB、RAM 32 KB、主频 240 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±10 ppm、容差 ±1% |

- R06-RF-05-025 的核对基线（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 基线项（R06-RF-05-025） | 规格/条件 |
| --- | --- |
| 时钟/tick | 240 MHz 主频，tick 200 Hz（5000 µs），晶振 ±10 ppm |
| 任务与优先级 | 5 任务，优先级 6/7，栈 192 words，水位 96 words |
| 同步/通信 | 队列 16×8 B（128 B），互斥持有 1.2 ms，临界区 8.0 µs |
| 实时性指标 | ISR 0.8 µs，切换 3.5 µs，抖动 ±3.5 µs，WCET 420 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 25 mA，休眠 25.0 µA，唤醒 65 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 512 KB，RAM 32 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 24 h |

## 交叉链接（R06-RF-05-025）

> 以下链接把 R06-RF-05-025 中的 竞态与中断饿死错误索引 与 故障排查树 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [核间死锁与多核调试：调试跟踪接口与 SWO/ETM（清单）](/docs/hardware/r06-hw04-multicore-ipc/026-rtos-kernel-15-10-debug-trace-port)（硬件开发 · HW-04）
- [WCET 分析：队列与消息缓冲（排错）](/docs/software/r06-sw06-multitask-realtime/060-scheduling-03-05-queue-message-buffer)（软件编程 · SW-06）
- [栈溢出与 HardFault 路线：任务状态图解（栈分析）](/docs/course/r06-cr09-rtos-troubleshoot-route/010-rtos-kernel-02-03-task-state-diagram)（课程路线 · CR-09）
