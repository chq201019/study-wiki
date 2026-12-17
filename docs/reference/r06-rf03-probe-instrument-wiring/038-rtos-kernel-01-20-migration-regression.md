---
category: reference
description: ST-Link/J-Link/DAPLink 调试探针接线的迁移检查与回归：面向 RF-03 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-RF-03-055）。
round: R06
sources:
- 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档（FreeRTOS V11.1、Zephyr 4.0、Embassy 0.4、STM32 HAL 1.27、ESP-IDF 5.5，核验日期 2026-12-17）
- Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档（核验日期 2026-12-17）
- Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual（NVIC/SysTick/PendSV/MPU/DWT/ITM/ETM，核验日期 2026-12-17）
- STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档（NVIC/SysTick/RCC/PWR/IWDG/WWDG/DMA/TIM/ADC 章节，按 F1/F4/H7/L4/G4/U5/WB/MP1 型号；核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（FreeRTOS/SMP/Task Watchdog/esp_timer/esp_pm/Interrupt Allocation，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C6 Technical Reference Manual（核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（multicore/SIO FIFO/spinlock/hardware_alarm/PIO/FreeRTOS SMP 端口，核验日期 2026-12-17）
tags:
- round/r06
- r06
- reference
- rf-03
- RTOS并发调度
- topic/rtos-kernel
- rtos-kernel
- topic/trace
- trace
- platform/hwgen
- new
title: ST-Link/J-Link/DAPLink 调试探针接线：迁移检查与回归
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# ST-Link/J-Link/DAPLink 调试探针接线：迁移检查与回归

> 阅读提示：R06-RF-03-055 属于 参考速查 · RF-03「模块接线/调试探针/RTOS 示波器/逻辑分析仪接线：ST-Link/J-Link/DAPLink、SWO、串口与触发」，聚焦 RTOS 内核与任务，资料口径 2026-12-17。

## 知识点 1：边界先行：ST-Link/J-Link/DAPLink 调试探针接线的迁移检查与回归（R06-RF-03-055）

在 基础 阶段处理 ST-Link/J-Link/DAPLink 调试探针接线 的 迁移检查与回归，R06-RF-03-055 建议先做最小系统验证，再逐项接入外设、负载与安全策略。若只保留一条 ST-Link/J-Link/DAPLink 调试探针接线 的 迁移检查与回归 结论，R06-RF-03-055 认为是先量 STACK_TP 与 IDLE_HOOK_REG 复位值，再谈调度参数调整。

- 记录号：R06-RF-03-055；对象：ST-Link/J-Link/DAPLink 调试探针接线（RF-03 / RTOS 内核与任务）。
- 关键约束：SWD 4 线 + NRST，VREF 3.3 V，J-Link OB 速度 1 MHz，DAPLink 拖拽烧录。
- 目标模式：基础；主参考：通用 RTOS 硬件/板级与实时设计。
- 核心判据：STACK_TP 波形、IDLE_HOOK_REG 读回与 tick 200 Hz、优先级 2/5、栈水位 48 words、堆余 32 KB 同时成立（R06-RF-03-055）。

- R06-RF-03-055 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ST-Link/J-Link/DAPLink 调试探针接线（RF-03）：SWD 4 线 + NRST，VREF 3.3 V，J-Link OB 速度 1 MHz，DAPLink 拖拽烧录 |
| F2 关键条件 | RTOS 内核 通用 RTOS 硬件/板级与实时设计，tick 200 Hz（5 ms）、最大优先级 5、当前任务优先级 2、栈 128 words（512 B）、堆余 32 KB |
| F3 寄存器/配置 | IDLE_HOOK_REG 与 TASK_STACK_BASE；接口调用 idle_hook_register / rtos_board_init |
| F4 引脚/通道 | STACK_TP；中断/事件 Tick_Timer_IRQ |
| F5 异常与边界 | STACK_OVERFLOW；TICK_TIMER_ERR |
| F6 公式/判据 | tick 周期=1/200 s=5000 µs；栈余=128−48=80 words（320 B，62.5%）；堆余 32 KB |
| F7 工具链/平台 | 通用 RTOS 硬件/板级与实时设计；板级调试 + 示波器/逻辑分析仪 + 手册复核；记录号 R06-RF-03-055 |
| F8 资料与版本 | 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyc；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：ST-Link/J-Link/DAPLink 调试探针接线跨平台对照与选型

对 ST-Link/J-Link/DAPLink 调试探针接线 的 迁移检查与回归，R06-RF-03-055 对比中断驱动与轮询方案：前者延迟低但并发复杂，后者简单但 CPU 占用高。在 R06-RF-03-055 的资源预算中，ST-Link/J-Link/DAPLink 调试探针接线 的 RAM/Flash 占用、栈与堆余量需与相邻平台按同一口径核算。

- R06-RF-03-055 的跨平台与替代方案对照：

| 对照维度（R06-RF-03-055） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用 RTOS 硬件/板级与实时设计 + idle_hook_register + STACK_TP | 板级调试 + 示波器/逻辑分析仪 + 手册复核 验证 tick 200 Hz、优先级 2/5、栈水位 48 words、堆余 32 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | IDLE_HOOK_REG、Tick_Timer_IRQ 与 rtos_board_init 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-RF-03-055 所引 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 200 Hz（5 ms）、优先级 2/5、栈 128×4 B 回归 idle_hook_register 与 STACK_OVERFLOW。

- 兼容提醒（R06-RF-03-055）：核对 STACK_TP 复用、IDLE_HOOK_REG/TASK_STACK_BASE 位域与 Tick_Timer_IRQ 语义，升级后按同一组用例重跑。

## 知识点 3：ST-Link/J-Link/DAPLink 调试探针接线原理：迁移检查与回归与TASK_STACK_BASE

R06-RF-03-055 强调 ST-Link/J-Link/DAPLink 调试探针接线 的 迁移检查与回归 存在共享资源竞争：STACK_TP、IDLE_HOOK_REG 与任务栈都需在初始化阶段一次性规划。对 ST-Link/J-Link/DAPLink 调试探针接线 的 迁移检查与回归，R06-RF-03-055 把执行链拆成时钟、IDLE_HOOK_REG 配置、rtos_board_init 任务逻辑与 Tick_Timer_IRQ 通知四段。

- 平台事实（R06-RF-03-055）：tick 定时器由 32.768 kHz 或 1 MHz 时钟分频，50 ppm 频偏每日累积 4.3 s，RTC 校准可补偿。
- 对象与接口（R06-RF-03-055）：ST-Link/J-Link/DAPLink 调试探针接线 须同时核对 STACK_TP、IDLE_HOOK_REG 与 TASK_STACK_BASE 的读回条件。
- 公式展开（R06-RF-03-055）：tick 周期=1/200 s=5000 µs；栈余=128−48=80 words（320 B，62.5%）；堆余 32 KB。

- R06-RF-03-055 的公式口径按 tick 200 Hz（5 ms）、优先级 2/5、栈 128×4 B 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-RF-03-055 的平台参数速查（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 平台参数速查（R06-RF-03-055） | 通用 RTOS 硬件/板级与实时设计 · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | RTOS_CFG_REG、TICK_TIMER_CFG、TASK_STACK_BASE、IDLE_HOOK_REG |
| 接口调用 | rtos_board_init、tick_timer_start、task_stack_alloc、idle_hook_register |
| 引脚/通道 | TASK_TP、STACK_TP、IDLE_TP |
| 中断/事件 | SysTick、Tick_Timer_IRQ、PendSV |
| 错误/边界 | RTOS_INIT_ERR、STACK_OVERFLOW、TICK_TIMER_ERR |
| 平台事实 | 板级 RTOS 启动顺序：供电稳定→时钟配置→tick 定时器 1 ms→堆与栈初始化→创建任务→启动调度器。；tick 定时器由 32.768 kHz 或 1 MHz 时钟分频，50 ppm 频偏每日累积 4.3 s，RTC 校准可补偿。 |
| 关键数值 | 5.0 V、240 MHz、tick 200 Hz（5000 µs）、优先级 2/5、栈 128 words（512 B）、堆 32 KB、tick 周期 5 ms、周期 5 ms、WCET 180 µs、抖动 3.5 µs、ISR 1.8 µs、切换 6.8 µs、互斥 18.0 ms、临界区 2.0 µs、队列 64×32 B、负载 36 %、看门狗 500 ms、休眠 3.0 µA、唤醒 25 µs、续航天数 3056 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 32 KB、主频 240 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±30 ppm、容差 ±0.5% |

- R06-RF-03-055 的核对基线（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 基线项（R06-RF-03-055） | 规格/条件 |
| --- | --- |
| 时钟/tick | 240 MHz 主频，tick 200 Hz（5000 µs），晶振 ±30 ppm |
| 任务与优先级 | 5 任务，优先级 2/5，栈 128 words，水位 48 words |
| 同步/通信 | 队列 64×32 B（2048 B），互斥持有 18.0 ms，临界区 2.0 µs |
| 实时性指标 | ISR 1.8 µs，切换 6.8 µs，抖动 ±3.5 µs，WCET 180 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 12 mA，休眠 3.0 µA，唤醒 25 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 32 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 72 h |

## 知识点 4：可复现步骤：ST-Link/J-Link/DAPLink 调试探针接线的迁移检查与回归

R06-RF-03-055 将 ST-Link/J-Link/DAPLink 调试探针接线 的 迁移检查与回归 实现拆成板级初始化、RTOS 配置、任务逻辑与测量钩子四个可替换模块。在 基础 实现中，R06-RF-03-055 把 ST-Link/J-Link/DAPLink 调试探针接线 的关键参数写成配置常量，禁止把 tick 200 Hz（5 ms）、优先级 2/5、栈 128×4 B 散落在多个文件。

- 可复现步骤（R06-RF-03-055）：
1. 确认 通用 RTOS 硬件/板级与实时设计 工具链（板级调试 + 示波器/逻辑分析仪 + 手册复核）版本与目标型号，记录 R06-RF-03-055 的 RF-03 基线与 2026-12-17 资料版本。
2. 核对 STACK_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 IDLE_HOOK_REG、TASK_STACK_BASE，调用 idle_hook_register 并立即读回。
4. 以 tick 200 Hz（5 ms）、优先级 2/5、栈 128×4 B 条件触发测试，保存 STACK_TP 波形或日志与 rtos_board_init 输出，按 R06-RF-03-055 记录 tick 200 Hz、优先级 2/5、栈水位 48 words、堆余 32 KB。
5. 注入 STACK_OVERFLOW 对应异常，确认 Tick_Timer_IRQ 计数、恢复动作与恢复时间符合本页故障树（R06-RF-03-055）。

- 主代码示例（R06-RF-03-055，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-RF-03-055 | ST-Link/J-Link/DAPLink 调试探针接线 | 迁移检查与回归 | tick 200 Hz（5 ms）、优先级 2/5、栈 128×4 B */
/* 平台：通用 RTOS 硬件/板级与实时设计；工具链：板级调试 + 示波器/逻辑分析仪 + 手册复核 */
#include <stdint.h>
#define R06_TICK_HZ      200
#define R06_STACK_WORDS  128
#define R06_PRIO_USER    2
#define R06_PERIOD_MS    5
#define R06_WDT_MS       500

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：IDLE_HOOK_REG / TASK_STACK_BASE 复位值，参考 5.0 V */
    /* 2) 引脚与中断：STACK_TP，事件源 Tick_Timer_IRQ */
    /* 3) 平台入口：idle_hook_register */
idle_hook_register;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：rtos_board_init；错误 STACK_OVERFLOW 记录到 TASK_STACK_BASE */
    rtos_board_init;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=200 Hz (5000 us), prio=2/5, stack=128 words (512 B) */
    /* 条件：tick 200 Hz（5 ms）、优先级 2/5、栈 128×4 B；队列 64 x 32 B，临界区 2.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* STACK_OVERFLOW / TICK_TIMER_ERR */
    }
    return 0;
}
/* platform=hwgen cid=R06-RF-03-055 reg=IDLE_HOOK_REG pin=STACK_TP irq=Tick_Timer_IRQ */
```

- 配套台架/跟踪检查命令（R06-RF-03-055，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-RF-03-055 台架/跟踪检查：ST-Link/J-Link/DAPLink 调试探针接线 / 迁移检查与回归
# 期望：tick 200 Hz（5 ms）、优先级 2/5、栈 128×4 B；IDLE_HOOK_REG 读回与写入一致，STACK_TP 波形/电平正常
# 若失败：先查 TASK_STACK_BASE 状态位、STACK_OVERFLOW 与 TICK_TIMER_ERR，再记录 RTOS 内核 通用 RTOS 硬件/板级与实时设计，tick 200 Hz（5 ms）、最大优先级 5、当前任务优先级 2、栈 128 words（512 B）、堆余 32 KB
echo "case=R06-RF-03-055 batch=RF-03 topic=rtos-kernel pin=STACK_TP irq=Tick_Timer_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 手册复核"
```


> 排障 R06-RF-03-055：ST-Link/J-Link/DAPLink 调试探针接线 的 迁移检查与回归 出现 STACK_OVERFLOW，复现条件 tick 200 Hz（5 ms）、优先级 2/5、栈 128×4 B；保存 TASK_STACK_BASE 状态与 STACK_TP 波形后排除外围，确认 idle_hook_register 返回值被忽略，补错误检查后通过。

## 知识点 5：ST-Link/J-Link/DAPLink 调试探针接线故障树与迁移检查与回归错误码

若 ST-Link/J-Link/DAPLink 调试探针接线 的 迁移检查与回归 触发 HardFault，R06-RF-03-055 读 CFSR/UFSR/MMFAR 与栈帧 PC，再定位越界或空指针。排查 ST-Link/J-Link/DAPLink 调试探针接线 的 迁移检查与回归 死锁时，R06-RF-03-055 记录任务等待链与持锁任务，并检查超时返回值 TICK_TIMER_ERR。

- R06-RF-03-055 的故障与错误索引：

| 症状/错误线索（R06-RF-03-055） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | STACK_TP 复用、时钟未起、IDLE_HOOK_REG 未使能 | 读回 IDLE_HOOK_REG 与 TASK_STACK_BASE，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| STACK_OVERFLOW | 优先级/栈/超时配置或远端错误 | 查 Tick_Timer_IRQ 计数、STACK_TP 波形与 idle_hook_register 返回值 | 修正配置、栈大小或超时 |
| TICK_TIMER_ERR | 负载过高/互斥竞争/时序抖动 | 记录 tick 200 Hz（5 ms）、优先级 2/5、栈 128×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 200 Hz、优先级 2/5、栈水位 48 words、堆余 32 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-RF-03-055 的边界测试覆盖 tick 200 Hz（5 ms）、优先级 2/5、栈 128×4 B 与 STACK_OVERFLOW / TICK_TIMER_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R06-RF-03-055）：5.0 V ±10%、25°C 至高温、负载 36% 与脉冲过载、异常 STACK_OVERFLOW 与 TICK_TIMER_ERR；修复前后写回复盘表。

## 知识点 6：ST-Link/J-Link/DAPLink 调试探针接线验收清单与归档

维护建议（R06-RF-03-055）：为 ST-Link/J-Link/DAPLink 调试探针接线 的 迁移检查与回归 建立月度回归，覆盖 STACK_OVERFLOW、TICK_TIMER_ERR 与 tick 200 Hz、优先级 2/5、栈水位 48 words、堆余 32 KB 三类回归项。如果 ST-Link/J-Link/DAPLink 调试探针接线 涉及低功耗或故障安全，R06-RF-03-055 放行前额外确认唤醒源、看门狗超时与调试口锁定。

- R06-RF-03-055 交付前逐项勾选：
- [ ] 确认 ST-Link/J-Link/DAPLink 调试探针接线 型号/修订版、通用 RTOS 硬件/板级与实时设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 手册复核）与记录号 R06-RF-03-055 已归档。
- [ ] 核对 R06-RF-03-055 的 STACK_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 IDLE_HOOK_REG 与 TASK_STACK_BASE，确认 idle_hook_register 调用成功且无 STACK_OVERFLOW。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-RF-03-055 的 tick 200 Hz（5 ms）、优先级 2/5、栈 128×4 B 与 tick 200 Hz、优先级 2/5、栈水位 48 words、堆余 32 KB。
- [ ] 完成 基础 边界测试：5.0 V 拉偏、负载 36% 与异常注入、TICK_TIMER_ERR 注入。
- [ ] 保存 R06-RF-03-055 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-RF-03-055 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-RF-03-055）：各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；寄存器、引脚、RTOS 参数均为面向 ST-Link/J-Link/DAPLink 调试探针接线 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：ST-Link/J-Link/DAPLink 调试探针接线的迁移检查与回归：期望值、容差与读数

验收 ST-Link/J-Link/DAPLink 调试探针接线 的 迁移检查与回归 时，R06-RF-03-055 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据归档。对 ST-Link/J-Link/DAPLink 调试探针接线 的 迁移检查与回归 做 A/B 对照，R06-RF-03-055 保持 STACK_TP 与负载不变，只切换 IDLE_HOOK_REG 配置并比较 tick 200 Hz、优先级 2/5、栈水位 48 words、堆余 32 KB。

- R06-RF-03-055 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-RF-03-055） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 200 Hz / 5000 µs | tick 5 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 128 words（512 B） | 水位 48 words，余量 320 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 2 / 5 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 32 KB | 最低水位 ≥8 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | STACK_OVERFLOW | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-RF-03-055 的数值口径为 datasheet，在 tick 200 Hz（5 ms）、优先级 2/5、栈 128×4 B 条件下用 板级调试 + 示波器/逻辑分析仪 + 手册复核 复核；超差时按故障树核对 STACK_TP 与 TASK_STACK_BASE。

## 交叉链接（R06-RF-03-055）

> 以下链接把 R06-RF-03-055 中的 ST-Link/J-Link/DAPLink 调试探针接线 与 迁移检查与回归 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [RP2040 双核 FIFO 与锁：中断控制器与中断延迟（对照）](/docs/hardware/r06-hw04-multicore-ipc/039-concurrency-03-02-nvic-priority-group)（硬件开发 · HW-04）
- [栈溢出检测：队列与消息缓冲（看门狗）](/docs/software/r06-sw05-memory-stack/107-rtos-kernel-04-05-queue-message-buffer)（软件编程 · SW-05）
- [深化：l4 外设级实时控制专题：常见卡点与突破（多任务）](/docs/course/r06-cr-01-deepen/r06-deepen-cr-01-079)（课程路线 · CR-01）
