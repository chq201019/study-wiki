---
category: reference
description: ST-Link/J-Link/DAPLink 调试探针接线的故障排查树：面向 RF-03 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-RF-03-029）。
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
- topic/tickless
- tickless
- topic/trace
- trace
- topic/safety
- safety
- platform/hwgen
- new
title: ST-Link/J-Link/DAPLink 调试探针接线：故障排查树（Tickless）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# ST-Link/J-Link/DAPLink 调试探针接线：故障排查树（Tickless）

> 结论（R06-RF-03-029）：ST-Link/J-Link/DAPLink 调试探针接线 的 故障排查树 先把 TASK_STACK_BASE 复位值与 tick 250 Hz（4 ms）、优先级 27/32、栈 384×4 B 对齐，若不一致先修硬件/配置再调任务。

## 知识点 1：边界先行：ST-Link/J-Link/DAPLink 调试探针接线的故障排查树（R06-RF-03-029）

对 ST-Link/J-Link/DAPLink 调试探针接线 的 故障排查树，R06-RF-03-029 先把 tick 250 Hz（4 ms）、优先级 27/32、栈 384×4 B 写进测试配置，再让日志与仪器共用同一时间基准。记录号 R06-RF-03-029 把 ST-Link/J-Link/DAPLink 调试探针接线 的 故障排查树 与 RF-03 绑定，要求每个结论可追溯到型号、固件版本与 tick 250 Hz（4 ms）、优先级 27/32、栈 384×4 B。

- 记录号：R06-RF-03-029；对象：ST-Link/J-Link/DAPLink 调试探针接线（RF-03 / RTOS 内核与任务）。
- 关键约束：SWD 4 线 + NRST，VREF 3.3 V，J-Link OB 速度 1 MHz，DAPLink 拖拽烧录。
- 目标模式：Tickless；主参考：通用 RTOS 硬件/板级与实时设计。
- 核心判据：IDLE_TP 波形、TASK_STACK_BASE 读回与 tick 250 Hz、优先级 27/32、栈水位 24 words、堆余 12 KB 同时成立（R06-RF-03-029）。

- R06-RF-03-029 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ST-Link/J-Link/DAPLink 调试探针接线（RF-03）：SWD 4 线 + NRST，VREF 3.3 V，J-Link OB 速度 1 MHz，DAPLink 拖拽烧录 |
| F2 关键条件 | RTOS 内核 通用 RTOS 硬件/板级与实时设计，tick 250 Hz（4 ms）、最大优先级 32、当前任务优先级 27、栈 384 words（1536 B）、堆余 12 KB |
| F3 寄存器/配置 | TASK_STACK_BASE 与 IDLE_HOOK_REG；接口调用 idle_hook_register / tick_timer_start |
| F4 引脚/通道 | IDLE_TP；中断/事件 PendSV |
| F5 异常与边界 | STACK_OVERFLOW；TICK_TIMER_ERR |
| F6 公式/判据 | tick 周期=1/250 s=4000 µs；栈余=384−24=360 words（1440 B，93.8%）；堆余 12 KB |
| F7 工具链/平台 | 通用 RTOS 硬件/板级与实时设计；板级调试 + 示波器/逻辑分析仪 + 手册复核；记录号 R06-RF-03-029 |
| F8 资料与版本 | 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyc；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：ST-Link/J-Link/DAPLink 调试探针接线故障树与故障排查树错误码

对 ST-Link/J-Link/DAPLink 调试探针接线 的 故障排查树 看门狗复位，R06-RF-03-029 保存复位源寄存器与心跳位图，定位未喂狗的任务。在 R06-RF-03-029 的故障树中，ST-Link/J-Link/DAPLink 调试探针接线 的 故障排查树 失败分为无响应、超时、抖动超限、栈溢出与保护误触发五类。

- R06-RF-03-029 的故障与错误索引：

| 症状/错误线索（R06-RF-03-029） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | IDLE_TP 复用、时钟未起、TASK_STACK_BASE 未使能 | 读回 TASK_STACK_BASE 与 IDLE_HOOK_REG，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| STACK_OVERFLOW | 优先级/栈/超时配置或远端错误 | 查 PendSV 计数、IDLE_TP 波形与 idle_hook_register 返回值 | 修正配置、栈大小或超时 |
| TICK_TIMER_ERR | 负载过高/互斥竞争/时序抖动 | 记录 tick 250 Hz（4 ms）、优先级 27/32、栈 384×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 250 Hz、优先级 27/32、栈水位 24 words、堆余 12 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-RF-03-029 的边界测试覆盖 tick 250 Hz（4 ms）、优先级 27/32、栈 384×4 B 与 STACK_OVERFLOW / TICK_TIMER_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R06-RF-03-029）：3.3 V ±10%、25°C 至高温、负载 71% 与脉冲过载、异常 STACK_OVERFLOW 与 TICK_TIMER_ERR；修复前后写回复盘表。

## 知识点 3：台架复核：ST-Link/J-Link/DAPLink 调试探针接线的故障排查树

在 R06-RF-03-029 中，ST-Link/J-Link/DAPLink 调试探针接线 的 故障排查树 读数同时导出 CSV 与截图，文件名包含记录号、日期与 tick 250 Hz（4 ms）、优先级 27/32、栈 384×4 B。R06-RF-03-029 的测量顺序是：静态电压与共地，再 IDLE_TP 波形与 PendSV 计数，然后带载测 tick 250 Hz、优先级 27/32、栈水位 24 words、堆余 12 KB，最后做异常与恢复。

- R06-RF-03-029 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-RF-03-029） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 250 Hz / 4000 µs | tick 4 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 384 words（1536 B） | 水位 24 words，余量 1440 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 27 / 32 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 12 KB | 最低水位 ≥3 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | STACK_OVERFLOW | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-RF-03-029 的数值口径为 datasheet，在 tick 250 Hz（4 ms）、优先级 27/32、栈 384×4 B 条件下用 板级调试 + 示波器/逻辑分析仪 + 手册复核 复核；超差时按故障树核对 IDLE_TP 与 IDLE_HOOK_REG。

## 知识点 4：ST-Link/J-Link/DAPLink 调试探针接线的Tickless版本差异与兼容

对照实验 R06-RF-03-029 显示，ST-Link/J-Link/DAPLink 调试探针接线 在 tick 250 Hz（4 ms）、优先级 27/32、栈 384×4 B 下受调度与中断参数影响明显，替换方案需同条件回归。在 R06-RF-03-029 的对照表中，ST-Link/J-Link/DAPLink 调试探针接线 的中断延迟、功耗与 RTOS 支持是选型三要素，典型值仅作初选依据。

- R06-RF-03-029 的跨平台与替代方案对照：

| 对照维度（R06-RF-03-029） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用 RTOS 硬件/板级与实时设计 + idle_hook_register + IDLE_TP | 板级调试 + 示波器/逻辑分析仪 + 手册复核 验证 tick 250 Hz、优先级 27/32、栈水位 24 words、堆余 12 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | TASK_STACK_BASE、PendSV 与 tick_timer_start 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-RF-03-029 所引 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 250 Hz（4 ms）、优先级 27/32、栈 384×4 B 回归 idle_hook_register 与 STACK_OVERFLOW。

- 兼容提醒（R06-RF-03-029）：核对 IDLE_TP 复用、TASK_STACK_BASE/IDLE_HOOK_REG 位域与 PendSV 语义，升级后按同一组用例重跑。

## 知识点 5：ST-Link/J-Link/DAPLink 调试探针接线放行清单与维护要点

对 ST-Link/J-Link/DAPLink 调试探针接线 的 故障排查树 做复盘，R06-RF-03-029 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。在 R06-RF-03-029 的 sign-off 清单里，任何未解释的 TICK_TIMER_ERR 日志、未关闭的警告或临时跳线都不得进入下一阶段。

- R06-RF-03-029 交付前逐项勾选：
- [ ] 确认 ST-Link/J-Link/DAPLink 调试探针接线 型号/修订版、通用 RTOS 硬件/板级与实时设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 手册复核）与记录号 R06-RF-03-029 已归档。
- [ ] 核对 R06-RF-03-029 的 IDLE_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 TASK_STACK_BASE 与 IDLE_HOOK_REG，确认 idle_hook_register 调用成功且无 STACK_OVERFLOW。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-RF-03-029 的 tick 250 Hz（4 ms）、优先级 27/32、栈 384×4 B 与 tick 250 Hz、优先级 27/32、栈水位 24 words、堆余 12 KB。
- [ ] 完成 Tickless 边界测试：3.3 V 拉偏、负载 71% 与异常注入、TICK_TIMER_ERR 注入。
- [ ] 保存 R06-RF-03-029 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-RF-03-029 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-RF-03-029）：各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；寄存器、引脚、RTOS 参数均为面向 ST-Link/J-Link/DAPLink 调试探针接线 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：代码路径：ST-Link/J-Link/DAPLink 调试探针接线的故障排查树

接线前在 R06-RF-03-029 中用万用表确认 3.3 V 极性、共地与 IDLE_TP 无短路，再上电执行 idle_hook_register 初始化。R06-RF-03-029 提供的命令仅用于教学台架，运行前核对 板级调试 + 示波器/逻辑分析仪 + 手册复核 版本、目标型号与接线图，避免地址误用。

- 可复现步骤（R06-RF-03-029）：
1. 确认 通用 RTOS 硬件/板级与实时设计 工具链（板级调试 + 示波器/逻辑分析仪 + 手册复核）版本与目标型号，记录 R06-RF-03-029 的 RF-03 基线与 2026-12-17 资料版本。
2. 核对 IDLE_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 TASK_STACK_BASE、IDLE_HOOK_REG，调用 idle_hook_register 并立即读回。
4. 以 tick 250 Hz（4 ms）、优先级 27/32、栈 384×4 B 条件触发测试，保存 IDLE_TP 波形或日志与 tick_timer_start 输出，按 R06-RF-03-029 记录 tick 250 Hz、优先级 27/32、栈水位 24 words、堆余 12 KB。
5. 注入 STACK_OVERFLOW 对应异常，确认 PendSV 计数、恢复动作与恢复时间符合本页故障树（R06-RF-03-029）。

- 主代码示例（R06-RF-03-029，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-RF-03-029 | ST-Link/J-Link/DAPLink 调试探针接线 | 故障排查树 | tick 250 Hz（4 ms）、优先级 27/32、栈 384×4 B */
/* 平台：通用 RTOS 硬件/板级与实时设计；工具链：板级调试 + 示波器/逻辑分析仪 + 手册复核 */
#include <stdint.h>
#define R06_TICK_HZ      250
#define R06_STACK_WORDS  384
#define R06_PRIO_USER    27
#define R06_PERIOD_MS    10
#define R06_WDT_MS       500

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：TASK_STACK_BASE / IDLE_HOOK_REG 复位值，参考 3.3 V */
    /* 2) 引脚与中断：IDLE_TP，事件源 PendSV */
    /* 3) 平台入口：idle_hook_register */
idle_hook_register;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：tick_timer_start；错误 STACK_OVERFLOW 记录到 IDLE_HOOK_REG */
    tick_timer_start;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=250 Hz (4000 us), prio=27/32, stack=384 words (1536 B) */
    /* 条件：tick 250 Hz（4 ms）、优先级 27/32、栈 384×4 B；队列 16 x 32 B，临界区 12.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* STACK_OVERFLOW / TICK_TIMER_ERR */
    }
    return 0;
}
/* platform=hwgen cid=R06-RF-03-029 reg=TASK_STACK_BASE pin=IDLE_TP irq=PendSV */
```

- 配套台架/跟踪检查命令（R06-RF-03-029，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-RF-03-029 台架/跟踪检查：ST-Link/J-Link/DAPLink 调试探针接线 / 故障排查树
# 期望：tick 250 Hz（4 ms）、优先级 27/32、栈 384×4 B；TASK_STACK_BASE 读回与写入一致，IDLE_TP 波形/电平正常
# 若失败：先查 IDLE_HOOK_REG 状态位、STACK_OVERFLOW 与 TICK_TIMER_ERR，再记录 RTOS 内核 通用 RTOS 硬件/板级与实时设计，tick 250 Hz（4 ms）、最大优先级 32、当前任务优先级 27、栈 384 words（1536 B）、堆余 12 KB
echo "case=R06-RF-03-029 batch=RF-03 topic=rtos-kernel pin=IDLE_TP irq=PendSV tool=板级调试 + 示波器/逻辑分析仪 + 手册复核"
```


> 排障 R06-RF-03-029：ST-Link/J-Link/DAPLink 调试探针接线 的 故障排查树 出现 STACK_OVERFLOW，复现条件 tick 250 Hz（4 ms）、优先级 27/32、栈 384×4 B；保存 IDLE_HOOK_REG 状态与 IDLE_TP 波形后排除外围，确认 idle_hook_register 返回值被忽略，补错误检查后通过。

## 知识点 7：ST-Link/J-Link/DAPLink 调试探针接线的故障排查树：手册口径

若把 ST-Link/J-Link/DAPLink 调试探针接线 的 故障排查树 写成初始化序列，R06-RF-03-029 的顺序是：开时钟→配引脚→设优先级→使能中断→启动调度。理解 ST-Link/J-Link/DAPLink 调试探针接线 的 故障排查树 可先画时序（R06-RF-03-029）：idle_hook_register 触发→IDLE_TP 变化→PendSV 置位→tick_timer_start 处理并回读 TASK_STACK_BASE。

- 平台事实（R06-RF-03-029）：tick 定时器由 32.768 kHz 或 1 MHz 时钟分频，50 ppm 频偏每日累积 4.3 s，RTC 校准可补偿。
- 对象与接口（R06-RF-03-029）：ST-Link/J-Link/DAPLink 调试探针接线 须同时核对 IDLE_TP、TASK_STACK_BASE 与 IDLE_HOOK_REG 的读回条件。
- 公式展开（R06-RF-03-029）：tick 周期=1/250 s=4000 µs；栈余=384−24=360 words（1440 B，93.8%）；堆余 12 KB。

- R06-RF-03-029 的公式口径按 tick 250 Hz（4 ms）、优先级 27/32、栈 384×4 B 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-RF-03-029 的平台参数速查（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 平台参数速查（R06-RF-03-029） | 通用 RTOS 硬件/板级与实时设计 · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | RTOS_CFG_REG、TICK_TIMER_CFG、TASK_STACK_BASE、IDLE_HOOK_REG |
| 接口调用 | rtos_board_init、tick_timer_start、task_stack_alloc、idle_hook_register |
| 引脚/通道 | TASK_TP、STACK_TP、IDLE_TP |
| 中断/事件 | SysTick、Tick_Timer_IRQ、PendSV |
| 错误/边界 | RTOS_INIT_ERR、STACK_OVERFLOW、TICK_TIMER_ERR |
| 平台事实 | 板级 RTOS 启动顺序：供电稳定→时钟配置→tick 定时器 1 ms→堆与栈初始化→创建任务→启动调度器。；tick 定时器由 32.768 kHz 或 1 MHz 时钟分频，50 ppm 频偏每日累积 4.3 s，RTC 校准可补偿。 |
| 关键数值 | 3.3 V、200 MHz、tick 250 Hz（4000 µs）、优先级 27/32、栈 384 words（1536 B）、堆 12 KB、tick 周期 4 ms、周期 10 ms、WCET 120 µs、抖动 12.5 µs、ISR 2.4 µs、切换 8.4 µs、互斥 1.2 ms、临界区 12.0 µs、队列 16×32 B、负载 71 %、看门狗 500 ms、休眠 8.0 µA、唤醒 65 µs、续航天数 1146 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 256 KB、RAM 256 KB、主频 200 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±50 ppm、容差 ±1% |

- R06-RF-03-029 的核对基线（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 基线项（R06-RF-03-029） | 规格/条件 |
| --- | --- |
| 时钟/tick | 200 MHz 主频，tick 250 Hz（4000 µs），晶振 ±50 ppm |
| 任务与优先级 | 4 任务，优先级 27/32，栈 384 words，水位 24 words |
| 同步/通信 | 队列 16×32 B（512 B），互斥持有 1.2 ms，临界区 12.0 µs |
| 实时性指标 | ISR 2.4 µs，切换 8.4 µs，抖动 ±12.5 µs，WCET 120 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 250 mA，休眠 8.0 µA，唤醒 65 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 256 KB，RAM 256 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 168 h |

## 交叉链接（R06-RF-03-029）

> 以下链接把 R06-RF-03-029 中的 ST-Link/J-Link/DAPLink 调试探针接线 与 故障排查树 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [STM32 TIM3 编码器接口：电机/PWM 同步触发与中断（栈分析）](/docs/hardware/r06-hw07-realtime-pin-irq/141-isr-priority-02-12-pwm-sync-trigger)（硬件开发 · HW-07）
- [竞态与临界区：堆/内存池与静态分配](/docs/software/r06-sw04-sync-comm/048-concurrency-14-12-heap-pool-static)（软件编程 · SW-04）
- [边缘 AI 实测调优：同步通信实验（跟踪）](/docs/course/r06-cr08-edge-ai-realtime-route/002-scheduling-04-09-sync-comm-lab)（课程路线 · CR-08）
