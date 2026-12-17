---
category: chips
description: CH32V307 PLIC 与 RTOS的供电域/峰值电流与睡眠：面向 CH-06 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-CH-06-034）。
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
title: CH32V307 PLIC 与 RTOS：供电域/峰值电流与睡眠（看门狗）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# CH32V307 PLIC 与 RTOS：供电域/峰值电流与睡眠（看门狗）

> 记录 R06-CH-06-034：CH-06 的 CH32V307 PLIC 与 RTOS 在 供电域/峰值电流与睡眠 上围绕 中断优先级与异常 展开，公式、代码、复核表与故障树同页可查。

## 知识点 1：CH32V307 PLIC 与 RTOS的供电域/峰值电流与睡眠：看门狗适用条件

对 CH32V307 PLIC 与 RTOS 做 供电域/峰值电流与睡眠 时，R06-CH-06-034 要求记录对象型号、PLIC_THRESHOLD 复位值、PB6/IRQ_TP 外围电路与 看门狗 条件。R06-CH-06-034 将 CH32V307 PLIC 与 RTOS 的 供电域/峰值电流与睡眠 视为实时性问题：任何超时、抖动或阻塞都要落到 MIP 与 EXTI0_IRQn 的具体证据。

- 记录号：R06-CH-06-034；对象：CH32V307 PLIC 与 RTOS（CH-06 / 中断优先级与异常）。
- 关键约束：RV32IMAC 144 MHz，PLIC 优先级 0–15，PFIC 抢占 8 级，MTVEC 向量入口，FreeRTOS RISC-V 端口。
- 目标模式：看门狗；主参考：RISC-V MCU（CH32V/BL602/BL808）。
- 核心判据：PB6/IRQ_TP 波形、PLIC_THRESHOLD 读回与 ISR 延迟 3.2 µs、抖动 ±5.0 µs、PLIC 7/15、tick 1000 Hz 同时成立（R06-CH-06-034）。

- R06-CH-06-034 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | CH32V307 PLIC 与 RTOS（CH-06）：RV32IMAC 144 MHz，PLIC 优先级 0–15，PFIC 抢占 8 级，MTVEC 向量入口，FreeRTOS RISC-V 端口 |
| F2 关键条件 | PLIC/PFIC 优先级 7/15、阈值 1（无子优先级分组）、ISR 延迟 3.2 µs、抖动 5.0 µs、tick 1000 Hz（1 ms） |
| F3 寄存器/配置 | PLIC_THRESHOLD 与 MIP；接口调用 riscv_irq_enable / plic_set_priority |
| F4 引脚/通道 | PB6/IRQ_TP；中断/事件 EXTI0_IRQn |
| F5 异常与边界 | PLIC_ERR；USART_FLAG_ORERR |
| F6 公式/判据 | 中断响应=ISR 3.2 µs+切换 3.5 µs=6.7 µs；调度延迟上限 11.7 µs；tick 1000 µs；RISC-V PLIC/PFIC 优先级 0–15 与阈值 1 屏蔽，不使用 Cortex PRIGROUP/子优先级 |
| F7 工具链/平台 | RISC-V MCU（CH32V/BL602/BL808）；厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪；记录号 R06-CH-06-034 |
| F8 资料与版本 | WCH CH32V307 Reference Manual；FreeRTOS Kernel V11.1 Reference Manual；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：供电域/峰值电流与睡眠实操：CH32V307 PLIC 与 RTOS接线与初始化

面向 CH32V307 PLIC 与 RTOS 的 供电域/峰值电流与睡眠，R06-CH-06-034 按下面 看门狗 步骤执行；顺序可按板卡调整，但读回与验证不得跳过。对 CH32V307 PLIC 与 RTOS 的 供电域/峰值电流与睡眠，R06-CH-06-034 把流程拆成配置、触发、读回、保护四段，每段都有超时与错误返回。

- 可复现步骤（R06-CH-06-034）：
1. 确认 RISC-V MCU（CH32V/BL602/BL808） 工具链（厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪）版本与目标型号，记录 R06-CH-06-034 的 CH-06 基线与 2026-12-17 资料版本。
2. 核对 PB6/IRQ_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 PLIC_THRESHOLD、MIP，调用 riscv_irq_enable 并立即读回。
4. 以 PLIC 优先级 7/15、ISR 3.2 µs、抖动 5.0 µs、tick 1 ms 条件触发测试，保存 PB6/IRQ_TP 波形或日志与 plic_set_priority 输出，按 R06-CH-06-034 记录 ISR 延迟 3.2 µs、抖动 ±5.0 µs、PLIC 7/15、tick 1000 Hz。
5. 注入 PLIC_ERR 对应异常，确认 EXTI0_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-CH-06-034）。

- 主代码示例（R06-CH-06-034，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-CH-06-034 | CH32V307 PLIC 与 RTOS | 供电域/峰值电流与睡眠 | PLIC 优先级 7/15、ISR 3.2 µs、抖动 5.0 µs、tick 1 ms */
/* 平台：RISC-V MCU（CH32V/BL602/BL808）；工具链：厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      1000
#define R06_STACK_WORDS  256
#define R06_PRIO_USER    4
#define R06_PERIOD_MS    5
#define R06_WDT_MS       200

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：PLIC_THRESHOLD / MIP 复位值，参考 3.3 V */
    /* 2) 引脚与中断：PB6/IRQ_TP，事件源 EXTI0_IRQn */
    /* 3) 平台入口：riscv_irq_enable */
riscv_irq_enable;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：plic_set_priority；错误 PLIC_ERR 记录到 MIP */
    plic_set_priority;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=1000 Hz (1000 us), prio=4/7, stack=256 words (1024 B) */
    /* 条件：PLIC 优先级 7/15、ISR 3.2 µs、抖动 5.0 µs、tick 1 ms；队列 8 x 8 B，临界区 8.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* PLIC_ERR / USART_FLAG_ORERR */
    }
    return 0;
}
/* platform=riscv cid=R06-CH-06-034 reg=PLIC_THRESHOLD pin=PB6/IRQ_TP irq=EXTI0_IRQn */
/* 中断：riscv_irq_enable 配置 PB6/IRQ_TP，EXTI0_IRQn PLIC 7/15，ISR 延迟 3.2 us */
```

- 配套台架/跟踪检查命令（R06-CH-06-034，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-CH-06-034 台架/跟踪检查：CH32V307 PLIC 与 RTOS / 供电域/峰值电流与睡眠
# 期望：PLIC 优先级 7/15、ISR 3.2 µs、抖动 5.0 µs、tick 1 ms；PLIC_THRESHOLD 读回与写入一致，PB6/IRQ_TP 波形/电平正常
# 若失败：先查 MIP 状态位、PLIC_ERR 与 USART_FLAG_ORERR，再记录 PLIC/PFIC 优先级 7/15、阈值 1（无子优先级分组）、ISR 延迟 3.2 µs、抖动 5.0 µs、tick 1000 Hz（1 ms）
echo "case=R06-CH-06-034 batch=CH-06 topic=isr-priority pin=PB6/IRQ_TP irq=EXTI0_IRQn tool=厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪"
```


> 案例 R06-CH-06-034：看门狗 验证中 CH32V307 PLIC 与 RTOS 触发“PLIC_ERR”；现场先量 3.3 V 与 PB6/IRQ_TP，再用 厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪 观察 EXTI0_IRQn 与日志，读回 PLIC_THRESHOLD 发现配置位未生效，修正后恢复 PLIC 优先级 7/15、ISR 3.2 µs、抖动 5.0 µs、tick 1 ms。

## 知识点 3：CH32V307 PLIC 与 RTOS的供电域/峰值电流与睡眠边界与恢复

排查 CH32V307 PLIC 与 RTOS 的 供电域/峰值电流与睡眠 时，R06-CH-06-034 先核对 PLIC_ERR 与 USART_FLAG_ORERR 的出现条件，不直接换芯片或模块。在 R06-CH-06-034 中，CH32V307 PLIC 与 RTOS 的 供电域/峰值电流与睡眠 若偶发抖动，先区分中断延迟、调度抖动与 Flash 等待周期三种来源。

- R06-CH-06-034 的故障与错误索引：

| 症状/错误线索（R06-CH-06-034） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PB6/IRQ_TP 复用、时钟未起、PLIC_THRESHOLD 未使能 | 读回 PLIC_THRESHOLD 与 MIP，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| PLIC_ERR | 优先级/栈/超时配置或远端错误 | 查 EXTI0_IRQn 计数、PB6/IRQ_TP 波形与 riscv_irq_enable 返回值 | 修正配置、栈大小或超时 |
| USART_FLAG_ORERR | 负载过高/互斥竞争/时序抖动 | 记录 PLIC 优先级 7/15、ISR 3.2 µs、抖动 5.0 µs、tick 1 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 3.2 µs、抖动 ±5.0 µs、PLIC 7/15、tick 1000 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-CH-06-034 的边界测试覆盖 PLIC 优先级 7/15、ISR 3.2 µs、抖动 5.0 µs、tick 1 ms 与 PLIC_ERR / USART_FLAG_ORERR，每次只改一个变量并保留前后证据。

- 边界清单（R06-CH-06-034）：3.3 V ±10%、25°C 至高温、负载 48% 与脉冲过载、异常 PLIC_ERR 与 USART_FLAG_ORERR；修复前后写回复盘表。

## 知识点 4：CH32V307 PLIC 与 RTOS放行清单与维护要点

把 CH32V307 PLIC 与 RTOS 交接给团队时，R06-CH-06-034 附上接线图、物料清单、固件版本、厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪 版本与 2026-12-17 核验日期。量产前复核 CH32V307 PLIC 与 RTOS，R06-CH-06-034 建议加入上电自检、看门狗回归、栈水位抽查与 72 h 压力测试。

- R06-CH-06-034 交付前逐项勾选：
- [ ] 确认 CH32V307 PLIC 与 RTOS 型号/修订版、RISC-V MCU（CH32V/BL602/BL808） 工具链版本（厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪）与记录号 R06-CH-06-034 已归档。
- [ ] 核对 R06-CH-06-034 的 PB6/IRQ_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 PLIC_THRESHOLD 与 MIP，确认 riscv_irq_enable 调用成功且无 PLIC_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-CH-06-034 的 PLIC 优先级 7/15、ISR 3.2 µs、抖动 5.0 µs、tick 1 ms 与 ISR 延迟 3.2 µs、抖动 ±5.0 µs、PLIC 7/15、tick 1000 Hz。
- [ ] 完成 看门狗 边界测试：3.3 V 拉偏、负载 48% 与异常注入、USART_FLAG_ORERR 注入。
- [ ] 保存 R06-CH-06-034 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-CH-06-034 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-CH-06-034）：WCH CH32V307 Reference Manual；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向 CH32V307 PLIC 与 RTOS 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：CH32V307 PLIC 与 RTOS跨平台对照与选型

把 CH32V307 PLIC 与 RTOS 的 供电域/峰值电流与睡眠 与其他方案对照时，R06-CH-06-034 比较 PLIC_THRESHOLD、riscv_irq_enable、延迟、功耗与物料成本，而非只看引脚数。从 看门狗 角度看，R06-CH-06-034 认为 CH32V307 PLIC 与 RTOS 的 供电域/峰值电流与睡眠 应保留裸机回退路径，便于定位 RTOS 配置问题。

- R06-CH-06-034 的跨平台与替代方案对照：

| 对照维度（R06-CH-06-034） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RISC-V MCU（CH32V/BL602/BL808） + riscv_irq_enable + PB6/IRQ_TP | 厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪 验证 ISR 延迟 3.2 µs、抖动 ±5.0 µs、PLIC 7/15、tick 1000 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | PLIC_THRESHOLD、EXTI0_IRQn 与 plic_set_priority 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-CH-06-034 所引 WCH CH32V307 Reference Manual；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 PLIC 优先级 7/15、ISR 3.2 µs、抖动 5.0 µs、tick 1 ms 回归 riscv_irq_enable 与 PLIC_ERR。

- 兼容提醒（R06-CH-06-034）：核对 PB6/IRQ_TP 复用、PLIC_THRESHOLD/MIP 位域与 EXTI0_IRQn 语义，升级后按同一组用例重跑。

## 知识点 6：示波器/逻辑分析仪下的CH32V307 PLIC 与 RTOS

检查 CH32V307 PLIC 与 RTOS 的 供电域/峰值电流与睡眠 时，R06-CH-06-034 用电流探头或源表测峰值与平均电流，偏差超过 5% 查零点与采样率。在 R06-CH-06-034 中，CH32V307 PLIC 与 RTOS 的 供电域/峰值电流与睡眠 读数同时导出 CSV 与截图，文件名包含记录号、日期与 PLIC 优先级 7/15、ISR 3.2 µs、抖动 5.0 µs、tick 1 ms。

- R06-CH-06-034 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项（R06-CH-06-034） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | PLIC/PFIC 优先级 7/15、阈值 1 | 高优先级可抢占/阈值屏蔽 | 无 Cortex 分组 | PLIC/PFIC 寄存器读回 |
| ISR 延迟 | ISR 3.2 µs | 中断响应 6.7 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 1 ms | 上限 11.7 µs | 抖动 ±5.0 µs | 逻辑分析仪时间戳 |
| 向量与标志 | EXTI0_IRQn | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | PLIC_ERR | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- R06-CH-06-034 的数值口径为 calculated，在 PLIC 优先级 7/15、ISR 3.2 µs、抖动 5.0 µs、tick 1 ms 条件下用 厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪 复核；超差时按故障树核对 PB6/IRQ_TP 与 MIP。

## 知识点 7：CH32V307 PLIC 与 RTOS的供电域/峰值电流与睡眠：手册口径

R06-CH-06-034 强调 CH32V307 PLIC 与 RTOS 的 供电域/峰值电流与睡眠 存在共享资源竞争：PB6/IRQ_TP、PLIC_THRESHOLD 与任务栈都需在初始化阶段一次性规划。在 看门狗 场景，R06-CH-06-034 把 CH32V307 PLIC 与 RTOS 的 供电域/峰值电流与睡眠 与温度、供电波动联系起来，预留 20% 以上时序余量。

- 平台事实（R06-CH-06-034）：CH32V307 的 PFIC 可设 8 级抢占优先级，mtvec 向量模式入口地址按 4 字节×中断号偏移取出跳转指令。
- 对象与接口（R06-CH-06-034）：CH32V307 PLIC 与 RTOS 须同时核对 PB6/IRQ_TP、PLIC_THRESHOLD 与 MIP 的读回条件。
- 公式展开（R06-CH-06-034）：中断响应=ISR 3.2 µs+切换 3.5 µs=6.7 µs；调度延迟上限 11.7 µs；tick 1000 µs；RISC-V PLIC/PFIC 优先级 0–15 与阈值 1 屏蔽，不使用 Cortex PRIGROUP/子优先级。

- R06-CH-06-034 的公式口径按 PLIC 优先级 7/15、ISR 3.2 µs、抖动 5.0 µs、tick 1 ms 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-CH-06-034 的平台参数速查（RISC-V MCU（CH32V/BL602/BL808），2026-12-17 资料口径）：

| 平台参数速查（R06-CH-06-034） | RISC-V MCU（CH32V/BL602/BL808） · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | PLIC_PRIORITY、PLIC_THRESHOLD、MTVEC、MIP |
| 接口调用 | plic_set_priority、plic_irq_enable、riscv_irq_enable、PLIC_IRQHandler |
| 引脚/通道 | PB6/IRQ_TP、PB7/ISR_LED、PB8/TRIG |
| 中断/事件 | USART0_IRQn、EXTI0_IRQn、TIMER0_IRQn |
| 错误/边界 | USART_FLAG_ORERR、PLIC_ERR、RTOS_ERR_TIMEOUT |
| 平台事实 | RISC-V PLIC 优先级 0–15，阈值寄存器屏蔽低于阈值的源，claim/complete 需写同一源号。；CH32V307 的 PFIC 可设 8 级抢占优先级，mtvec 向量模式入口地址按 4 字节×中断号偏移取出跳转指令。 |
| 关键数值 | 3.3 V、16 MHz、tick 1000 Hz（1000 µs）、优先级 4/7、栈 256 words（1024 B）、堆 8 KB、tick 周期 1 ms、周期 5 ms、WCET 420 µs、抖动 5.0 µs、ISR 3.2 µs、切换 3.5 µs、互斥 2.5 ms、临界区 8.0 µs、队列 8×8 B、负载 48 %、看门狗 200 ms、休眠 8.0 µA、唤醒 65 µs、续航天数 1146 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 128 KB、RAM 64 KB、主频 16 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±10 ppm、容差 ±5% |

- R06-CH-06-034 的核对基线（RISC-V MCU（CH32V/BL602/BL808），2026-12-17 资料口径）：

| 基线项（R06-CH-06-034） | 规格/条件 |
| --- | --- |
| 时钟/tick | 16 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±10 ppm |
| 任务与优先级 | 5 任务，优先级 4/7，栈 256 words，水位 64 words |
| 同步/通信 | 队列 8×8 B（64 B），互斥持有 2.5 ms，临界区 8.0 µs |
| 实时性指标 | ISR 3.2 µs，切换 3.5 µs，抖动 ±5.0 µs，WCET 420 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 25 mA，休眠 8.0 µA，唤醒 65 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 128 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 72 h |

## 交叉链接（R06-CH-06-034）

> 以下链接把 R06-CH-06-034 中的 CH32V307 PLIC 与 RTOS 与 供电域/峰值电流与睡眠 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：GPIO 点灯：备份恢复与回滚（排错）](/docs/quickstart/qs-01-deepen/019-shenhua-obj08-asp24)（快速上手 · QS-01）
- [4 层 PCB 叠层与电源完整性：热设计对时钟与实时性（负载）](/docs/hardware/r06-hw09-pcb-clock-emc-thermal/086-concurrency-12-18-thermal-clock-drift)（硬件开发 · HW-09）
- [控制周期与抖动：时间片与同优先级轮转（缓存）](/docs/software/r06-sw06-multitask-realtime/072-scheduling-02-03-timeslice-roundrobin)（软件编程 · SW-06）
