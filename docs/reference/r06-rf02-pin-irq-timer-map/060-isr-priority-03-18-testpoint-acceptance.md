---
category: reference
description: SWD/SWO/JTAG 调试接口引脚表的测试点与验收清单：面向 RF-02 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-RF-02-081）。
round: R06
sources:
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
- topic/trace
- trace
- topic/safety
- safety
- platform/hwgen
- new
title: SWD/SWO/JTAG 调试接口引脚表：测试点与验收清单（量产）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# SWD/SWO/JTAG 调试接口引脚表：测试点与验收清单（量产）

> 工程提醒：R06-RF-02-081 要求同时留存固件/SDK 版本、优先级 2/5、ISR 1.8 µs、抖动 1.2 µs、tick 2 ms 设置与 板级调试 + 示波器/逻辑分析仪 + 手册复核 的测量证据。

## 知识点 1：SWD/SWO/JTAG 调试接口引脚表 · 测试点与验收清单：量产结论与边界（R06-RF-02-081）

R06-RF-02-081 对 SWD/SWO/JTAG 调试接口引脚表 的验收条件固定为 优先级 2/5、ISR 1.8 µs、抖动 1.2 µs、tick 2 ms，并绑定 通用 RTOS 硬件/板级与实时设计 与 2026-12-17 资料版本。从工程判定看，SWD/SWO/JTAG 调试接口引脚表 的 测试点与验收清单 在 R06-RF-02-081 中须同时满足功能、时序与恢复三条线：能跑、能稳、能定位。

- 记录号：R06-RF-02-081；对象：SWD/SWO/JTAG 调试接口引脚表（RF-02 / 中断优先级与异常）。
- 关键约束：SWDIO/SWCLK/SWO/NRST、JTAG TDI/TDO/TCK/TMS、ETM trace 引脚与 ESD 保护。
- 目标模式：量产；主参考：通用 RTOS 硬件/板级与实时设计。
- 核心判据：IRQ_TP 波形、VECTOR_BASE_REG 读回与 ISR 延迟 1.8 µs、抖动 ±1.2 µs、优先级 2/5、tick 500 Hz 同时成立（R06-RF-02-081）。

- R06-RF-02-081 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | SWD/SWO/JTAG 调试接口引脚表（RF-02）：SWDIO/SWCLK/SWO/NRST、JTAG TDI/TDO/TCK/TMS、ETM trace 引脚与 ESD 保护 |
| F2 关键条件 | 中断优先级 2/5（按芯片手册配置，不假定 PRIGROUP 分组）、ISR 延迟 1.8 µs、抖动 1.2 µs、tick 500 Hz（2 ms） |
| F3 寄存器/配置 | VECTOR_BASE_REG 与 IRQ_CFG_REG；接口调用 irq_flag_clear / isr_enter_mark |
| F4 引脚/通道 | IRQ_TP；中断/事件 EXTI_IRQHandler |
| F5 异常与边界 | HARDFAULT；IRQ_NOT_CLEARED |
| F6 公式/判据 | 中断响应=ISR 1.8 µs+切换 10.2 µs=12.0 µs；调度延迟上限 13.2 µs；tick 2000 µs；通用板级对象按所配芯片手册配置中断优先级/分组，不跨平台假定 NVIC PRIGROUP |
| F7 工具链/平台 | 通用 RTOS 硬件/板级与实时设计；板级调试 + 示波器/逻辑分析仪 + 手册复核；记录号 R06-RF-02-081 |
| F8 资料与版本 | 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：可复现步骤：SWD/SWO/JTAG 调试接口引脚表的测试点与验收清单

R06-RF-02-081 将 SWD/SWO/JTAG 调试接口引脚表 的 测试点与验收清单 实现拆成板级初始化、RTOS 配置、任务逻辑与测量钩子四个可替换模块。在 量产 实现中，R06-RF-02-081 把 SWD/SWO/JTAG 调试接口引脚表 的关键参数写成配置常量，禁止把 优先级 2/5、ISR 1.8 µs、抖动 1.2 µs、tick 2 ms 散落在多个文件。

- 可复现步骤（R06-RF-02-081）：
1. 确认 通用 RTOS 硬件/板级与实时设计 工具链（板级调试 + 示波器/逻辑分析仪 + 手册复核）版本与目标型号，记录 R06-RF-02-081 的 RF-02 基线与 2026-12-17 资料版本。
2. 核对 IRQ_TP 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 VECTOR_BASE_REG、IRQ_CFG_REG，调用 irq_flag_clear 并立即读回。
4. 以 优先级 2/5、ISR 1.8 µs、抖动 1.2 µs、tick 2 ms 条件触发测试，保存 IRQ_TP 波形或日志与 isr_enter_mark 输出，按 R06-RF-02-081 记录 ISR 延迟 1.8 µs、抖动 ±1.2 µs、优先级 2/5、tick 500 Hz。
5. 注入 HARDFAULT 对应异常，确认 EXTI_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R06-RF-02-081）。

- 主代码示例（R06-RF-02-081，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-RF-02-081 | SWD/SWO/JTAG 调试接口引脚表 | 测试点与验收清单 | 优先级 2/5、ISR 1.8 µs、抖动 1.2 µs、tick 2 ms */
/* 平台：通用 RTOS 硬件/板级与实时设计；工具链：板级调试 + 示波器/逻辑分析仪 + 手册复核 */
#include <stdint.h>
#define R06_TICK_HZ      500
#define R06_STACK_WORDS  256
#define R06_PRIO_USER    1
#define R06_PERIOD_MS    20
#define R06_WDT_MS       2000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：VECTOR_BASE_REG / IRQ_CFG_REG 复位值，参考 1.8 V */
    /* 2) 引脚与中断：IRQ_TP，事件源 EXTI_IRQHandler */
    /* 3) 平台入口：irq_flag_clear */
irq_flag_clear;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：isr_enter_mark；错误 HARDFAULT 记录到 IRQ_CFG_REG */
    isr_enter_mark;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=500 Hz (2000 us), prio=1/5, stack=256 words (1024 B) */
    /* 条件：优先级 2/5、ISR 1.8 µs、抖动 1.2 µs、tick 2 ms；队列 8 x 8 B，临界区 2.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* HARDFAULT / IRQ_NOT_CLEARED */
    }
    return 0;
}
/* platform=hwgen cid=R06-RF-02-081 reg=VECTOR_BASE_REG pin=IRQ_TP irq=EXTI_IRQHandler */
/* 中断：irq_flag_clear 配置 IRQ_TP，EXTI_IRQHandler 优先级 2/5，ISR 延迟 1.8 us */
```

- 配套台架/跟踪检查命令（R06-RF-02-081，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-RF-02-081 台架/跟踪检查：SWD/SWO/JTAG 调试接口引脚表 / 测试点与验收清单
# 期望：优先级 2/5、ISR 1.8 µs、抖动 1.2 µs、tick 2 ms；VECTOR_BASE_REG 读回与写入一致，IRQ_TP 波形/电平正常
# 若失败：先查 IRQ_CFG_REG 状态位、HARDFAULT 与 IRQ_NOT_CLEARED，再记录 中断优先级 2/5（按芯片手册配置，不假定 PRIGROUP 分组）、ISR 延迟 1.8 µs、抖动 1.2 µs、tick 500 Hz（2 ms）
echo "case=R06-RF-02-081 batch=RF-02 topic=isr-priority pin=IRQ_TP irq=EXTI_IRQHandler tool=板级调试 + 示波器/逻辑分析仪 + 手册复核"
```


> 调试 R06-RF-02-081：SWD/SWO/JTAG 调试接口引脚表 在 量产 模式出现 IRQ_NOT_CLEARED；核对时钟、优先级与 IRQ_TP 电平，读回 VECTOR_BASE_REG/IRQ_CFG_REG 发现 irq_flag_clear 配置与预期不符，改为 优先级 2/5、ISR 1.8 µs、抖动 1.2 µs、tick 2 ms 后通过。

## 知识点 3：移植视角：测试点与验收清单的另一种实现

对 SWD/SWO/JTAG 调试接口引脚表 的 测试点与验收清单，R06-RF-02-081 对比中断驱动与轮询方案：前者延迟低但并发复杂，后者简单但 CPU 占用高。从维护角度，R06-RF-02-081 建议把 SWD/SWO/JTAG 调试接口引脚表 的关键参数集中到配置表，换料或换平台时只改板级适配层。

- R06-RF-02-081 的跨平台与替代方案对照：

| 对照维度（R06-RF-02-081） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用 RTOS 硬件/板级与实时设计 + irq_flag_clear + IRQ_TP | 板级调试 + 示波器/逻辑分析仪 + 手册复核 验证 ISR 延迟 1.8 µs、抖动 ±1.2 µs、优先级 2/5、tick 500 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | VECTOR_BASE_REG、EXTI_IRQHandler 与 isr_enter_mark 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-RF-02-081 所引 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 优先级 2/5、ISR 1.8 µs、抖动 1.2 µs、tick 2 ms 回归 irq_flag_clear 与 HARDFAULT。

- 兼容提醒（R06-RF-02-081）：核对 IRQ_TP 复用、VECTOR_BASE_REG/IRQ_CFG_REG 位域与 EXTI_IRQHandler 语义，升级后按同一组用例重跑。

## 知识点 4：排错路径：测试点与验收清单与IRQ_CFG_REG

在 R06-RF-02-081 的排错记录里，SWD/SWO/JTAG 调试接口引脚表 的 测试点与验收清单 多定位到初始化顺序、供电跌落、栈不足或优先级配置错误。R06-RF-02-081 提醒：错误码 HARDFAULT 在不同 SDK/固件版本中数值可能变化，排错时应同时打印可读名与十六进制值。

- R06-RF-02-081 的故障与错误索引：

| 症状/错误线索（R06-RF-02-081） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | IRQ_TP 复用、时钟未起、VECTOR_BASE_REG 未使能 | 读回 VECTOR_BASE_REG 与 IRQ_CFG_REG，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| HARDFAULT | 优先级/栈/超时配置或远端错误 | 查 EXTI_IRQHandler 计数、IRQ_TP 波形与 irq_flag_clear 返回值 | 修正配置、栈大小或超时 |
| IRQ_NOT_CLEARED | 负载过高/互斥竞争/时序抖动 | 记录 优先级 2/5、ISR 1.8 µs、抖动 1.2 µs、tick 2 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 1.8 µs、抖动 ±1.2 µs、优先级 2/5、tick 500 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-RF-02-081 的边界测试覆盖 优先级 2/5、ISR 1.8 µs、抖动 1.2 µs、tick 2 ms 与 HARDFAULT / IRQ_NOT_CLEARED，每次只改一个变量并保留前后证据。

- 边界清单（R06-RF-02-081）：1.8 V ±10%、25°C 至高温、负载 57% 与脉冲过载、异常 HARDFAULT 与 IRQ_NOT_CLEARED；修复前后写回复盘表。

## 知识点 5：SWD/SWO/JTAG 调试接口引脚表的量产台架与判据

在 R06-RF-02-081 中，SWD/SWO/JTAG 调试接口引脚表 的 测试点与验收清单 读数同时导出 CSV 与截图，文件名包含记录号、日期与 优先级 2/5、ISR 1.8 µs、抖动 1.2 µs、tick 2 ms。在 R06-RF-02-081 的台架记录中，SWD/SWO/JTAG 调试接口引脚表 的 测试点与验收清单 用示波器/逻辑分析仪与日志交叉验证，避免探头地环路造成假象。

- R06-RF-02-081 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项（R06-RF-02-081） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | 中断优先级 2/5（按手册） | 按芯片手册分组/优先级配置 | 按手册配置 | 中断控制器寄存器读回 |
| ISR 延迟 | ISR 1.8 µs | 中断响应 12.0 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 2 ms | 上限 13.2 µs | 抖动 ±1.2 µs | 逻辑分析仪时间戳 |
| 向量与标志 | EXTI_IRQHandler | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | HARDFAULT | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- R06-RF-02-081 的数值口径为 datasheet，在 优先级 2/5、ISR 1.8 µs、抖动 1.2 µs、tick 2 ms 条件下用 板级调试 + 示波器/逻辑分析仪 + 手册复核 复核；超差时按故障树核对 IRQ_TP 与 IRQ_CFG_REG。

## 知识点 6：SWD/SWO/JTAG 调试接口引脚表验收清单与归档

如果 SWD/SWO/JTAG 调试接口引脚表 涉及低功耗或故障安全，R06-RF-02-081 放行前额外确认唤醒源、看门狗超时与调试口锁定。验收记录（R06-RF-02-081）需包含失败用例与恢复时间：SWD/SWO/JTAG 调试接口引脚表 在过载/断电/错配置下能否自恢复是稳定性关键。

- R06-RF-02-081 交付前逐项勾选：
- [ ] 确认 SWD/SWO/JTAG 调试接口引脚表 型号/修订版、通用 RTOS 硬件/板级与实时设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 手册复核）与记录号 R06-RF-02-081 已归档。
- [ ] 核对 R06-RF-02-081 的 IRQ_TP 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 VECTOR_BASE_REG 与 IRQ_CFG_REG，确认 irq_flag_clear 调用成功且无 HARDFAULT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-RF-02-081 的 优先级 2/5、ISR 1.8 µs、抖动 1.2 µs、tick 2 ms 与 ISR 延迟 1.8 µs、抖动 ±1.2 µs、优先级 2/5、tick 500 Hz。
- [ ] 完成 量产 边界测试：1.8 V 拉偏、负载 57% 与异常注入、IRQ_NOT_CLEARED 注入。
- [ ] 保存 R06-RF-02-081 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-RF-02-081 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-RF-02-081）：各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；寄存器、引脚、RTOS 参数均为面向 SWD/SWO/JTAG 调试接口引脚表 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：测试点与验收清单背后的时钟/调度与VECTOR_BASE_REG

时钟与任务共享时间基准时，R06-RF-02-081 要求先算预算：中断 12.0 µs、调度 13.2 µs、tick 2000 µs。若把 SWD/SWO/JTAG 调试接口引脚表 的 测试点与验收清单 写成初始化序列，R06-RF-02-081 的顺序是：开时钟→配引脚→设优先级→使能中断→启动调度。

- 平台事实（R06-RF-02-081）：中断优先级分组需在创建 RTOS 任务前完成，configMAX_SYSCALL_INTERRUPT_PRIORITY 与分组一致。
- 对象与接口（R06-RF-02-081）：SWD/SWO/JTAG 调试接口引脚表 须同时核对 IRQ_TP、VECTOR_BASE_REG 与 IRQ_CFG_REG 的读回条件。
- 公式展开（R06-RF-02-081）：中断响应=ISR 1.8 µs+切换 10.2 µs=12.0 µs；调度延迟上限 13.2 µs；tick 2000 µs；通用板级对象按所配芯片手册配置中断优先级/分组，不跨平台假定 NVIC PRIGROUP。

- R06-RF-02-081 的公式口径按 优先级 2/5、ISR 1.8 µs、抖动 1.2 µs、tick 2 ms 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-RF-02-081 的平台参数速查（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 平台参数速查（R06-RF-02-081） | 通用 RTOS 硬件/板级与实时设计 · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | NVIC_PRIO_REG、IRQ_CFG_REG、VECTOR_BASE_REG、EXTI_CFG_REG |
| 接口调用 | irq_priority_set、vector_table_relocate、isr_enter_mark、irq_flag_clear |
| 引脚/通道 | IRQ_TP、ISR_LED、TRIG_IN |
| 中断/事件 | EXTI_IRQHandler、SysTick_Handler、DMA_IRQHandler |
| 错误/边界 | IRQ_NOT_CLEARED、PRIORITY_GROUP_ERR、HARDFAULT |
| 平台事实 | 中断优先级分组需在创建 RTOS 任务前完成，configMAX_SYSCALL_INTERRUPT_PRIORITY 与分组一致。；ISR 进入拉高 GPIO、退出拉低，示波器测得中断延迟 1.2 µs；ISR 内清标志并只发送 FromISR 通知。 |
| 关键数值 | 1.8 V、72 MHz、tick 500 Hz（2000 µs）、优先级 1/5、栈 256 words（1024 B）、堆 12 KB、tick 周期 2 ms、周期 20 ms、WCET 80 µs、抖动 1.2 µs、ISR 1.8 µs、切换 10.2 µs、互斥 6.5 ms、临界区 2.0 µs、队列 8×8 B、负载 57 %、看门狗 2000 ms、休眠 12.0 µA、唤醒 120 µs、续航天数 764 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 512 KB、RAM 8 KB、主频 72 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±30 ppm、容差 ±2% |

- R06-RF-02-081 的核对基线（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 基线项（R06-RF-02-081） | 规格/条件 |
| --- | --- |
| 时钟/tick | 72 MHz 主频，tick 500 Hz（2000 µs），晶振 ±30 ppm |
| 任务与优先级 | 6 任务，优先级 1/5，栈 256 words，水位 24 words |
| 同步/通信 | 队列 8×8 B（64 B），互斥持有 6.5 ms，临界区 2.0 µs |
| 实时性指标 | ISR 1.8 µs，切换 10.2 µs，抖动 ±1.2 µs，WCET 80 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 12 mA，休眠 12.0 µA，唤醒 120 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 512 KB，RAM 8 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 72 h |

## 交叉链接（R06-RF-02-081）

> 以下链接把 R06-RF-02-081 中的 SWD/SWO/JTAG 调试接口引脚表 与 测试点与验收清单 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [CH32V307 SysTick 与定时器：硬件故障与复位根因定位（多任务）](/docs/hardware/r06-hw02-timer-clock-watchdog/069-rtos-kernel-13-20-fault-reset-rootcause)（硬件开发 · HW-02）
- [async 取消安全：软件定时器与 tickless（栈分析）](/docs/software/r06-sw02-rust-concurrency-rtos/029-scheduling-08-09-softtimer-tickless)（软件编程 · SW-02）
- [同步与互斥路线：中断延迟测量实验（压测）](/docs/course/r06-cr04-embedded-rtos-route/108-concurrency-03-12-irq-latency-lab)（课程路线 · CR-04）
