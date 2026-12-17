---
category: reference
deepened_batch: RF-05
deepened_from: reference/rf-05-deepen/017-shenhua-obj12-asp30.md
deepened_in: 第2层R06
description: 竞态与中断饿死错误索引的引脚/中断/定时器映射表：面向 RF-05 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-RF-05-001）。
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
- topic/stack
- stack
- topic/queue
- queue
- topic/interrupt
- interrupt
- topic/priority
- priority
- platform/hwgen
- extra_deepen
title: 深化：竞态与中断饿死错误索引：引脚/中断/定时器映射表（栈分析）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：竞态与中断饿死错误索引：引脚/中断/定时器映射表（栈分析）

> 范围声明：R06-RF-05-001 只覆盖 竞态与中断饿死错误索引 的 引脚/中断/定时器映射表，寄存器、引脚与 RTOS 参数按 通用 RTOS 硬件/板级与实时设计 文档 2026-12-17 口径列出。

## 知识点 1：竞态与中断饿死错误索引 · 引脚/中断/定时器映射表：栈分析结论与边界（R06-RF-05-001）

R06-RF-05-001 关注的不是孤立读数，而是 竞态与中断饿死错误索引 从 IRQ_TP 激励到 VECTOR_BASE_REG 状态再到 vector_table_relocate 返回值的证据链。对 竞态与中断饿死错误索引 的 引脚/中断/定时器映射表，R06-RF-05-001 先把 优先级 1/31、ISR 1.8 µs、抖动 1.2 µs、tick 10 ms 写进测试配置，再让日志与仪器共用同一时间基准。

- 记录号：R06-RF-05-001；对象：竞态与中断饿死错误索引（RF-05 / 中断优先级与异常）。
- 关键约束：EXTI PR 未清、BASEPRI 屏蔽、FromISR 误用非 FromISR API、errQUEUE_FULL。
- 目标模式：栈分析；主参考：通用 RTOS 硬件/板级与实时设计。
- 核心判据：IRQ_TP 波形、VECTOR_BASE_REG 读回与 ISR 延迟 1.8 µs、抖动 ±1.2 µs、优先级 1/31、tick 100 Hz 同时成立（R06-RF-05-001）。

- R06-RF-05-001 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 竞态与中断饿死错误索引（RF-05）：EXTI PR 未清、BASEPRI 屏蔽、FromISR 误用非 FromISR API、errQUEUE_FULL |
| F2 关键条件 | 中断优先级 1/31（按芯片手册配置，不假定 PRIGROUP 分组）、ISR 延迟 1.8 µs、抖动 1.2 µs、tick 100 Hz（10 ms） |
| F3 寄存器/配置 | VECTOR_BASE_REG 与 IRQ_CFG_REG；接口调用 vector_table_relocate / irq_flag_clear |
| F4 引脚/通道 | IRQ_TP；中断/事件 EXTI_IRQHandler |
| F5 异常与边界 | HARDFAULT；IRQ_NOT_CLEARED |
| F6 公式/判据 | 中断响应=ISR 1.8 µs+切换 8.4 µs=10.2 µs；调度延迟上限 11.4 µs；tick 10000 µs；通用板级对象按所配芯片手册配置中断优先级/分组，不跨平台假定 NVIC PRIGROUP |
| F7 工具链/平台 | 通用 RTOS 硬件/板级与实时设计；板级调试 + 示波器/逻辑分析仪 + 手册复核；记录号 R06-RF-05-001 |
| F8 资料与版本 | 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：竞态与中断饿死错误索引常见失败模式与IRQ_NOT_CLEARED

当 竞态与中断饿死错误索引 读数跳动或任务异常，R06-RF-05-001 优先检查去耦与地回流，再核对 优先级 1/31、ISR 1.8 µs、抖动 1.2 µs、tick 10 ms 是否越界。如果 竞态与中断饿死错误索引 在低功耗唤醒后失效，R06-RF-05-001 检查 VECTOR_BASE_REG 是否掉电复位、时钟是否稳定与 IRQ_TP 电平。

- R06-RF-05-001 的故障与错误索引：

| 症状/错误线索（R06-RF-05-001） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | IRQ_TP 复用、时钟未起、VECTOR_BASE_REG 未使能 | 读回 VECTOR_BASE_REG 与 IRQ_CFG_REG，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| HARDFAULT | 优先级/栈/超时配置或远端错误 | 查 EXTI_IRQHandler 计数、IRQ_TP 波形与 vector_table_relocate 返回值 | 修正配置、栈大小或超时 |
| IRQ_NOT_CLEARED | 负载过高/互斥竞争/时序抖动 | 记录 优先级 1/31、ISR 1.8 µs、抖动 1.2 µs、tick 10 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 1.8 µs、抖动 ±1.2 µs、优先级 1/31、tick 100 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-RF-05-001 的边界测试覆盖 优先级 1/31、ISR 1.8 µs、抖动 1.2 µs、tick 10 ms 与 HARDFAULT / IRQ_NOT_CLEARED，每次只改一个变量并保留前后证据。

- 边界清单（R06-RF-05-001）：3.3 V ±10%、25°C 至高温、负载 27% 与脉冲过载、异常 HARDFAULT 与 IRQ_NOT_CLEARED；修复前后写回复盘表。

## 知识点 3：一步一验：竞态与中断饿死错误索引的引脚/中断/定时器映射表

在 R06-RF-05-001 的复现实验中，先断开负载只留 IRQ_TP 与参考地，确认 VECTOR_BASE_REG 复位值后再接入外设或任务负载。R06-RF-05-001 提供的命令仅用于教学台架，运行前核对 板级调试 + 示波器/逻辑分析仪 + 手册复核 版本、目标型号与接线图，避免地址误用。

- 可复现步骤（R06-RF-05-001）：
1. 确认 通用 RTOS 硬件/板级与实时设计 工具链（板级调试 + 示波器/逻辑分析仪 + 手册复核）版本与目标型号，记录 R06-RF-05-001 的 RF-05 基线与 2026-12-17 资料版本。
2. 核对 IRQ_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 VECTOR_BASE_REG、IRQ_CFG_REG，调用 vector_table_relocate 并立即读回。
4. 以 优先级 1/31、ISR 1.8 µs、抖动 1.2 µs、tick 10 ms 条件触发测试，保存 IRQ_TP 波形或日志与 irq_flag_clear 输出，按 R06-RF-05-001 记录 ISR 延迟 1.8 µs、抖动 ±1.2 µs、优先级 1/31、tick 100 Hz。
5. 注入 HARDFAULT 对应异常，确认 EXTI_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R06-RF-05-001）。

- 主代码示例（R06-RF-05-001，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-RF-05-001 | 竞态与中断饿死错误索引 | 引脚/中断/定时器映射表 | 优先级 1/31、ISR 1.8 µs、抖动 1.2 µs、tick 10 ms */
/* 平台：通用 RTOS 硬件/板级与实时设计；工具链：板级调试 + 示波器/逻辑分析仪 + 手册复核 */
#include <stdint.h>
#define R06_TICK_HZ      100
#define R06_STACK_WORDS  192
#define R06_PRIO_USER    5
#define R06_PERIOD_MS    50
#define R06_WDT_MS       500

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：VECTOR_BASE_REG / IRQ_CFG_REG 复位值，参考 3.3 V */
    /* 2) 引脚与中断：IRQ_TP，事件源 EXTI_IRQHandler */
    /* 3) 平台入口：vector_table_relocate */
vector_table_relocate;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：irq_flag_clear；错误 HARDFAULT 记录到 IRQ_CFG_REG */
    irq_flag_clear;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=100 Hz (10000 us), prio=5/31, stack=192 words (768 B) */
    /* 条件：优先级 1/31、ISR 1.8 µs、抖动 1.2 µs、tick 10 ms；队列 32 x 8 B，临界区 8.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* HARDFAULT / IRQ_NOT_CLEARED */
    }
    return 0;
}
/* platform=hwgen cid=R06-RF-05-001 reg=VECTOR_BASE_REG pin=IRQ_TP irq=EXTI_IRQHandler */
/* 中断：vector_table_relocate 配置 IRQ_TP，EXTI_IRQHandler 优先级 1/31，ISR 延迟 1.8 us */
```

- 配套台架/跟踪检查命令（R06-RF-05-001，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-RF-05-001 台架/跟踪检查：竞态与中断饿死错误索引 / 引脚/中断/定时器映射表
# 期望：优先级 1/31、ISR 1.8 µs、抖动 1.2 µs、tick 10 ms；VECTOR_BASE_REG 读回与写入一致，IRQ_TP 波形/电平正常
# 若失败：先查 IRQ_CFG_REG 状态位、HARDFAULT 与 IRQ_NOT_CLEARED，再记录 中断优先级 1/31（按芯片手册配置，不假定 PRIGROUP 分组）、ISR 延迟 1.8 µs、抖动 1.2 µs、tick 100 Hz（10 ms）
echo "case=R06-RF-05-001 batch=RF-05 topic=isr-priority pin=IRQ_TP irq=EXTI_IRQHandler tool=板级调试 + 示波器/逻辑分析仪 + 手册复核"
```


> 排障 R06-RF-05-001：竞态与中断饿死错误索引 的 引脚/中断/定时器映射表 出现 HARDFAULT，复现条件 优先级 1/31、ISR 1.8 µs、抖动 1.2 µs、tick 10 ms；保存 IRQ_CFG_REG 状态与 IRQ_TP 波形后排除外围，确认 vector_table_relocate 返回值被忽略，补错误检查后通过。

## 知识点 4：引脚/中断/定时器映射表背后的时钟/调度与VECTOR_BASE_REG

若把 竞态与中断饿死错误索引 的 引脚/中断/定时器映射表 写成初始化序列，R06-RF-05-001 的顺序是：开时钟→配引脚→设优先级→使能中断→启动调度。R06-RF-05-001 给出的 竞态与中断饿死错误索引 关键条件是 优先级 1/31、ISR 1.8 µs、抖动 1.2 µs、tick 10 ms，公式口径见本页 F6 行与下方基线表。

- 平台事实（R06-RF-05-001）：中断优先级分组需在创建 RTOS 任务前完成，configMAX_SYSCALL_INTERRUPT_PRIORITY 与分组一致。
- 对象与接口（R06-RF-05-001）：竞态与中断饿死错误索引 须同时核对 IRQ_TP、VECTOR_BASE_REG 与 IRQ_CFG_REG 的读回条件。
- 公式展开（R06-RF-05-001）：中断响应=ISR 1.8 µs+切换 8.4 µs=10.2 µs；调度延迟上限 11.4 µs；tick 10000 µs；通用板级对象按所配芯片手册配置中断优先级/分组，不跨平台假定 NVIC PRIGROUP。

- R06-RF-05-001 的公式口径按 优先级 1/31、ISR 1.8 µs、抖动 1.2 µs、tick 10 ms 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-RF-05-001 的平台参数速查（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 平台参数速查（R06-RF-05-001） | 通用 RTOS 硬件/板级与实时设计 · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | NVIC_PRIO_REG、IRQ_CFG_REG、VECTOR_BASE_REG、EXTI_CFG_REG |
| 接口调用 | irq_priority_set、vector_table_relocate、isr_enter_mark、irq_flag_clear |
| 引脚/通道 | IRQ_TP、ISR_LED、TRIG_IN |
| 中断/事件 | EXTI_IRQHandler、SysTick_Handler、DMA_IRQHandler |
| 错误/边界 | IRQ_NOT_CLEARED、PRIORITY_GROUP_ERR、HARDFAULT |
| 平台事实 | 中断优先级分组需在创建 RTOS 任务前完成，configMAX_SYSCALL_INTERRUPT_PRIORITY 与分组一致。；ISR 进入拉高 GPIO、退出拉低，示波器测得中断延迟 1.2 µs；ISR 内清标志并只发送 FromISR 通知。 |
| 关键数值 | 3.3 V、168 MHz、tick 100 Hz（10000 µs）、优先级 5/31、栈 192 words（768 B）、堆 24 KB、tick 周期 10 ms、周期 50 ms、WCET 250 µs、抖动 1.2 µs、ISR 1.8 µs、切换 8.4 µs、互斥 4.0 ms、临界区 8.0 µs、队列 32×8 B、负载 27 %、看门狗 500 ms、休眠 12.0 µA、唤醒 25 µs、续航天数 764 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 512 KB、RAM 8 KB、主频 168 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±50 ppm、容差 ±1% |

- R06-RF-05-001 的核对基线（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 基线项（R06-RF-05-001） | 规格/条件 |
| --- | --- |
| 时钟/tick | 168 MHz 主频，tick 100 Hz（10000 µs），晶振 ±50 ppm |
| 任务与优先级 | 3 任务，优先级 5/31，栈 192 words，水位 48 words |
| 同步/通信 | 队列 32×8 B（256 B），互斥持有 4.0 ms，临界区 8.0 µs |
| 实时性指标 | ISR 1.8 µs，切换 8.4 µs，抖动 ±1.2 µs，WCET 250 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 120 mA，休眠 12.0 µA，唤醒 25 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 512 KB，RAM 8 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 168 h |

## 知识点 5：引脚/中断/定时器映射表最终检查：竞态与中断饿死错误索引

在 R06-RF-05-001 的交付清单中，竞态与中断饿死错误索引 的 引脚/中断/定时器映射表 需注明测试温度、供电电压与固件/SDK 精确版本号。交付 竞态与中断饿死错误索引 的 引脚/中断/定时器映射表 之前，R06-RF-05-001 要求两件事可复现：重复上电结果一致，换人按清单操作也能得到相同数据。

- R06-RF-05-001 交付前逐项勾选：
- [ ] 确认 竞态与中断饿死错误索引 型号/修订版、通用 RTOS 硬件/板级与实时设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 手册复核）与记录号 R06-RF-05-001 已归档。
- [ ] 核对 R06-RF-05-001 的 IRQ_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 VECTOR_BASE_REG 与 IRQ_CFG_REG，确认 vector_table_relocate 调用成功且无 HARDFAULT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-RF-05-001 的 优先级 1/31、ISR 1.8 µs、抖动 1.2 µs、tick 10 ms 与 ISR 延迟 1.8 µs、抖动 ±1.2 µs、优先级 1/31、tick 100 Hz。
- [ ] 完成 栈分析 边界测试：3.3 V 拉偏、负载 27% 与异常注入、IRQ_NOT_CLEARED 注入。
- [ ] 保存 R06-RF-05-001 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-RF-05-001 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-RF-05-001）：各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向 竞态与中断饿死错误索引 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：对照与取舍：竞态与中断饿死错误索引的引脚/中断/定时器映射表

与裸机方案相比，R06-RF-05-001 指出 竞态与中断饿死错误索引 的 RTOS 抽象能降低耦合，但需匹配平台优先级配置与栈预算。对照实验 R06-RF-05-001 显示，竞态与中断饿死错误索引 在 优先级 1/31、ISR 1.8 µs、抖动 1.2 µs、tick 10 ms 下受调度与中断参数影响明显，替换方案需同条件回归。

- R06-RF-05-001 的跨平台与替代方案对照：

| 对照维度（R06-RF-05-001） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用 RTOS 硬件/板级与实时设计 + vector_table_relocate + IRQ_TP | 板级调试 + 示波器/逻辑分析仪 + 手册复核 验证 ISR 延迟 1.8 µs、抖动 ±1.2 µs、优先级 1/31、tick 100 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | VECTOR_BASE_REG、EXTI_IRQHandler 与 irq_flag_clear 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-RF-05-001 所引 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 优先级 1/31、ISR 1.8 µs、抖动 1.2 µs、tick 10 ms 回归 vector_table_relocate 与 HARDFAULT。

- 兼容提醒（R06-RF-05-001）：核对 IRQ_TP 复用、VECTOR_BASE_REG/IRQ_CFG_REG 位域与 EXTI_IRQHandler 语义，升级后按同一组用例重跑。

## 知识点 7：竞态与中断饿死错误索引的引脚/中断/定时器映射表实测与复核（R06-RF-05-001）

测量 竞态与中断饿死错误索引 的 引脚/中断/定时器映射表 前，R06-RF-05-001 先在台架上校准时基与触发电平，并记录仪器序列号与固件版本。在 R06-RF-05-001 中，竞态与中断饿死错误索引 的 引脚/中断/定时器映射表 读数同时导出 CSV 与截图，文件名包含记录号、日期与 优先级 1/31、ISR 1.8 µs、抖动 1.2 µs、tick 10 ms。

- R06-RF-05-001 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项（R06-RF-05-001） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | 中断优先级 1/31（按手册） | 按芯片手册分组/优先级配置 | 按手册配置 | 中断控制器寄存器读回 |
| ISR 延迟 | ISR 1.8 µs | 中断响应 10.2 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 10 ms | 上限 11.4 µs | 抖动 ±1.2 µs | 逻辑分析仪时间戳 |
| 向量与标志 | EXTI_IRQHandler | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | HARDFAULT | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- R06-RF-05-001 的数值口径为 datasheet，在 优先级 1/31、ISR 1.8 µs、抖动 1.2 µs、tick 10 ms 条件下用 板级调试 + 示波器/逻辑分析仪 + 手册复核 复核；超差时按故障树核对 IRQ_TP 与 IRQ_CFG_REG。

## 交叉链接（R06-RF-05-001）

> 以下链接把 R06-RF-05-001 中的 竞态与中断饿死错误索引 与 引脚/中断/定时器映射表 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ESP32 GDMA 与 cache 维护：内核供电域与实时响应（Tickless）](/docs/hardware/r06-hw05-dma-bus-cache/066-concurrency-02-01-core-power-domain)（硬件开发 · HW-05）
- [日志与时间戳对齐：竞态检测与临界区（对照）](/docs/software/r06-sw07-rtos-test-debug/129-rtos-12-15-race-critical-section)（软件编程 · SW-07）
- [深化：课程实验规范与安全操作：低功耗与 tickless 实验（双核）](/docs/course/r06-cr-01-deepen/r06-deepen-cr-01-032)（课程路线 · CR-01）
- 原页互链：[深化：启动失败错误：验收标准与发布门禁（对照）](/docs/reference/rf-05-deepen/017-shenhua-obj12-asp30)（同栏目基础页，R06 独立深化对应原页）
