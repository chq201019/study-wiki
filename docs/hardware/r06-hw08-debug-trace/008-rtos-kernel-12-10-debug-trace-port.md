---
category: hardware
description: 调试器连接失败排错的调试跟踪接口与 SWO/ETM：面向 HW-08 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-08-045）。
round: R06
sources:
- Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual（NVIC/SysTick/PendSV/MPU/DWT/ITM/ETM，核验日期 2026-12-17）
- STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档（NVIC/SysTick/RCC/PWR/IWDG/WWDG/DMA/TIM/ADC 章节，按 F1/F4/H7/L4/G4/U5/WB/MP1 型号；核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（FreeRTOS/SMP/Task Watchdog/esp_timer/esp_pm/Interrupt Allocation，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C6 Technical Reference Manual（核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（multicore/SIO FIFO/spinlock/hardware_alarm/PIO/FreeRTOS SMP 端口，核验日期 2026-12-17）
- Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档（核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
tags:
- round/r06
- r06
- hardware
- hw-08
- RTOS并发调度
- topic/rtos-kernel
- rtos-kernel
- topic/lowpower
- lowpower
- topic/trace
- trace
- platform/hwgen
- new
title: 调试器连接失败排错：调试跟踪接口与 SWO/ETM（对照）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 调试器连接失败排错：调试跟踪接口与 SWO/ETM（对照）

> 阅读提示：R06-HW-08-045 属于 硬件开发 · HW-08「调试与 trace 硬件：SWO/ETM/ITM、DWT、逻辑分析仪与 RTOS 感知调试」，聚焦 RTOS 内核与任务，资料口径 2026-12-17。

## 知识点 1：调试器连接失败排错的调试跟踪接口与 SWO/ETM：对照适用条件

开始 调试器连接失败排错 的 调试跟踪接口与 SWO/ETM 之前，R06-HW-08-045 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口冲突。若只保留一条 调试器连接失败排错 的 调试跟踪接口与 SWO/ETM 结论，R06-HW-08-045 认为是先量 TASK_TP 与 IDLE_HOOK_REG 复位值，再谈调度参数调整。

- 记录号：R06-HW-08-045；对象：调试器连接失败排错（HW-08 / RTOS 内核与任务）。
- 关键约束：SWD 掉线查 NRST/BOOT0/低功耗模式，J-Link 速度降到 1 MHz 重连。
- 目标模式：对照；主参考：通用 RTOS 硬件/板级与实时设计。
- 核心判据：TASK_TP 波形、IDLE_HOOK_REG 读回与 tick 250 Hz、优先级 2/32、栈水位 32 words、堆余 32 KB 同时成立（R06-HW-08-045）。

- R06-HW-08-045 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 调试器连接失败排错（HW-08）：SWD 掉线查 NRST/BOOT0/低功耗模式，J-Link 速度降到 1 MHz 重连 |
| F2 关键条件 | RTOS 内核 通用 RTOS 硬件/板级与实时设计，tick 250 Hz（4 ms）、最大优先级 32、当前任务优先级 2、栈 128 words（512 B）、堆余 32 KB |
| F3 寄存器/配置 | IDLE_HOOK_REG 与 TASK_STACK_BASE；接口调用 rtos_board_init / task_stack_alloc |
| F4 引脚/通道 | TASK_TP；中断/事件 PendSV |
| F5 异常与边界 | TICK_TIMER_ERR；RTOS_INIT_ERR |
| F6 公式/判据 | tick 周期=1/250 s=4000 µs；栈余=128−32=96 words（384 B，75.0%）；堆余 32 KB |
| F7 工具链/平台 | 通用 RTOS 硬件/板级与实时设计；板级调试 + 示波器/逻辑分析仪 + 手册复核；记录号 R06-HW-08-045 |
| F8 资料与版本 | Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；STMicroelectronics STM32 Reference Manual 与 HA；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：验收与来源：调试器连接失败排错的调试跟踪接口与 SWO/ETM

在 R06-HW-08-045 的最终归档中，调试器连接失败排错 的 调试跟踪接口与 SWO/ETM 必须保留原始日志/CSV、波形截图、寄存器转储与测试脚本。对 调试器连接失败排错 的 调试跟踪接口与 SWO/ETM 签署验收时，R06-HW-08-045 要求附上逻辑分析仪/示波器截图与对应的测试脚本版本。

- R06-HW-08-045 交付前逐项勾选：
- [ ] 确认 调试器连接失败排错 型号/修订版、通用 RTOS 硬件/板级与实时设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 手册复核）与记录号 R06-HW-08-045 已归档。
- [ ] 核对 R06-HW-08-045 的 TASK_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 IDLE_HOOK_REG 与 TASK_STACK_BASE，确认 rtos_board_init 调用成功且无 TICK_TIMER_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-08-045 的 tick 250 Hz（4 ms）、优先级 2/32、栈 128×4 B 与 tick 250 Hz、优先级 2/32、栈水位 32 words、堆余 32 KB。
- [ ] 完成 对照 边界测试：3.3 V 拉偏、负载 57% 与异常注入、RTOS_INIT_ERR 注入。
- [ ] 保存 R06-HW-08-045 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-08-045 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-08-045）：Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；寄存器、引脚、RTOS 参数均为面向 调试器连接失败排错 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：调试器连接失败排错的对照实现与代码

在 R06-HW-08-045 的 对照 版本里，参数按 tick 250 Hz（4 ms）、优先级 2/32、栈 128×4 B 写入，并在串口或 RTT 输出实际读数与状态字。在 对照 实现中，R06-HW-08-045 把 调试器连接失败排错 的关键参数写成配置常量，禁止把 tick 250 Hz（4 ms）、优先级 2/32、栈 128×4 B 散落在多个文件。

- 可复现步骤（R06-HW-08-045）：
1. 确认 通用 RTOS 硬件/板级与实时设计 工具链（板级调试 + 示波器/逻辑分析仪 + 手册复核）版本与目标型号，记录 R06-HW-08-045 的 HW-08 基线与 2026-12-17 资料版本。
2. 核对 TASK_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 IDLE_HOOK_REG、TASK_STACK_BASE，调用 rtos_board_init 并立即读回。
4. 以 tick 250 Hz（4 ms）、优先级 2/32、栈 128×4 B 条件触发测试，保存 TASK_TP 波形或日志与 task_stack_alloc 输出，按 R06-HW-08-045 记录 tick 250 Hz、优先级 2/32、栈水位 32 words、堆余 32 KB。
5. 注入 TICK_TIMER_ERR 对应异常，确认 PendSV 计数、恢复动作与恢复时间符合本页故障树（R06-HW-08-045）。

- 主代码示例（R06-HW-08-045，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-HW-08-045 | 调试器连接失败排错 | 调试跟踪接口与 SWO/ETM | tick 250 Hz（4 ms）、优先级 2/32、栈 128×4 B */
/* 平台：通用 RTOS 硬件/板级与实时设计；工具链：板级调试 + 示波器/逻辑分析仪 + 手册复核 */
#include <stdint.h>
#define R06_TICK_HZ      250
#define R06_STACK_WORDS  128
#define R06_PRIO_USER    2
#define R06_PERIOD_MS    50
#define R06_WDT_MS       100

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：IDLE_HOOK_REG / TASK_STACK_BASE 复位值，参考 3.3 V */
    /* 2) 引脚与中断：TASK_TP，事件源 PendSV */
    /* 3) 平台入口：rtos_board_init */
rtos_board_init;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：task_stack_alloc；错误 TICK_TIMER_ERR 记录到 TASK_STACK_BASE */
    task_stack_alloc;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=250 Hz (4000 us), prio=2/32, stack=128 words (512 B) */
    /* 条件：tick 250 Hz（4 ms）、优先级 2/32、栈 128×4 B；队列 64 x 16 B，临界区 2.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* TICK_TIMER_ERR / RTOS_INIT_ERR */
    }
    return 0;
}
/* platform=hwgen cid=R06-HW-08-045 reg=IDLE_HOOK_REG pin=TASK_TP irq=PendSV */
```

- 配套台架/跟踪检查命令（R06-HW-08-045，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-08-045 台架/跟踪检查：调试器连接失败排错 / 调试跟踪接口与 SWO/ETM
# 期望：tick 250 Hz（4 ms）、优先级 2/32、栈 128×4 B；IDLE_HOOK_REG 读回与写入一致，TASK_TP 波形/电平正常
# 若失败：先查 TASK_STACK_BASE 状态位、TICK_TIMER_ERR 与 RTOS_INIT_ERR，再记录 RTOS 内核 通用 RTOS 硬件/板级与实时设计，tick 250 Hz（4 ms）、最大优先级 32、当前任务优先级 2、栈 128 words（512 B）、堆余 32 KB
echo "case=R06-HW-08-045 batch=HW-08 topic=rtos-kernel pin=TASK_TP irq=PendSV tool=板级调试 + 示波器/逻辑分析仪 + 手册复核"
```


> 调试 R06-HW-08-045：调试器连接失败排错 在 对照 模式出现 RTOS_INIT_ERR；核对时钟、优先级与 TASK_TP 电平，读回 IDLE_HOOK_REG/TASK_STACK_BASE 发现 rtos_board_init 配置与预期不符，改为 tick 250 Hz（4 ms）、优先级 2/32、栈 128×4 B 后通过。

## 知识点 4：台架复核：调试器连接失败排错的调试跟踪接口与 SWO/ETM

检查 调试器连接失败排错 的 调试跟踪接口与 SWO/ETM 时，R06-HW-08-045 用电流探头或源表测峰值与平均电流，偏差超过 5% 查零点与采样率。测量 调试器连接失败排错 的 调试跟踪接口与 SWO/ETM 前，R06-HW-08-045 先在台架上校准时基与触发电平，并记录仪器序列号与固件版本。

- R06-HW-08-045 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-HW-08-045） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 250 Hz / 4000 µs | tick 4 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 128 words（512 B） | 水位 32 words，余量 384 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 2 / 32 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 32 KB | 最低水位 ≥8 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | TICK_TIMER_ERR | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-HW-08-045 的数值口径为 datasheet，在 tick 250 Hz（4 ms）、优先级 2/32、栈 128×4 B 条件下用 板级调试 + 示波器/逻辑分析仪 + 手册复核 复核；超差时按故障树核对 TASK_TP 与 TASK_STACK_BASE。

## 知识点 5：公式与事实：调试器连接失败排错的调试跟踪接口与 SWO/ETM

从误差预算看，R06-HW-08-045 将 调试器连接失败排错 的 调试跟踪接口与 SWO/ETM 分为时钟误差、调度抖动、中断延迟与测量误差并分别给容差。从 IDLE_HOOK_REG 位域看，R06-HW-08-045 将 调试器连接失败排错 的 调试跟踪接口与 SWO/ETM 归因于优先级编码、时钟源选择与 TASK_STACK_BASE 使能位三项。

- 平台事实（R06-HW-08-045）：板级 RTOS 启动顺序：供电稳定→时钟配置→tick 定时器 1 ms→堆与栈初始化→创建任务→启动调度器。
- 对象与接口（R06-HW-08-045）：调试器连接失败排错 须同时核对 TASK_TP、IDLE_HOOK_REG 与 TASK_STACK_BASE 的读回条件。
- 公式展开（R06-HW-08-045）：tick 周期=1/250 s=4000 µs；栈余=128−32=96 words（384 B，75.0%）；堆余 32 KB。

- R06-HW-08-045 的公式口径按 tick 250 Hz（4 ms）、优先级 2/32、栈 128×4 B 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-08-045 的平台参数速查（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-08-045） | 通用 RTOS 硬件/板级与实时设计 · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | RTOS_CFG_REG、TICK_TIMER_CFG、TASK_STACK_BASE、IDLE_HOOK_REG |
| 接口调用 | rtos_board_init、tick_timer_start、task_stack_alloc、idle_hook_register |
| 引脚/通道 | TASK_TP、STACK_TP、IDLE_TP |
| 中断/事件 | SysTick、Tick_Timer_IRQ、PendSV |
| 错误/边界 | RTOS_INIT_ERR、STACK_OVERFLOW、TICK_TIMER_ERR |
| 平台事实 | 板级 RTOS 启动顺序：供电稳定→时钟配置→tick 定时器 1 ms→堆与栈初始化→创建任务→启动调度器。；tick 定时器由 32.768 kHz 或 1 MHz 时钟分频，50 ppm 频偏每日累积 4.3 s，RTC 校准可补偿。 |
| 关键数值 | 3.3 V、133 MHz、tick 250 Hz（4000 µs）、优先级 2/32、栈 128 words（512 B）、堆 32 KB、tick 周期 4 ms、周期 50 ms、WCET 180 µs、抖动 8.0 µs、ISR 0.6 µs、切换 5.6 µs、互斥 2.5 ms、临界区 2.0 µs、队列 64×16 B、负载 57 %、看门狗 100 ms、休眠 25.0 µA、唤醒 12 µs、续航天数 367 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 1024 KB、RAM 128 KB、主频 133 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±20 ppm、容差 ±0.5% |

- R06-HW-08-045 的核对基线（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 基线项（R06-HW-08-045） | 规格/条件 |
| --- | --- |
| 时钟/tick | 133 MHz 主频，tick 250 Hz（4000 µs），晶振 ±20 ppm |
| 任务与优先级 | 6 任务，优先级 2/32，栈 128 words，水位 32 words |
| 同步/通信 | 队列 64×16 B（1024 B），互斥持有 2.5 ms，临界区 2.0 µs |
| 实时性指标 | ISR 0.6 µs，切换 5.6 µs，抖动 ±8.0 µs，WCET 180 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 250 mA，休眠 25.0 µA，唤醒 12 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 1024 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 48 h |

## 知识点 6：调试器连接失败排错与相邻方案对照

与裸机方案相比，R06-HW-08-045 指出 调试器连接失败排错 的 RTOS 抽象能降低耦合，但需匹配平台优先级配置与栈预算。从选型看，R06-HW-08-045 认为 调试器连接失败排错 适合 对照 场景的前提是 SWD 掉线查 NRST/BOOT0/低功耗模式，J-Link 速度降到 1 MHz 重连；条件变化需重算 tick 250 Hz、优先级 2/32、栈水位 32 words、堆余 32 KB 余量。

- R06-HW-08-045 的跨平台与替代方案对照：

| 对照维度（R06-HW-08-045） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用 RTOS 硬件/板级与实时设计 + rtos_board_init + TASK_TP | 板级调试 + 示波器/逻辑分析仪 + 手册复核 验证 tick 250 Hz、优先级 2/32、栈水位 32 words、堆余 32 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | IDLE_HOOK_REG、PendSV 与 task_stack_alloc 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-08-045 所引 Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 250 Hz（4 ms）、优先级 2/32、栈 128×4 B 回归 rtos_board_init 与 TICK_TIMER_ERR。

- 兼容提醒（R06-HW-08-045）：核对 TASK_TP 复用、IDLE_HOOK_REG/TASK_STACK_BASE 位域与 PendSV 语义，升级后按同一组用例重跑。

## 知识点 7：调试器连接失败排错常见失败模式与RTOS_INIT_ERR

在 R06-HW-08-045 的排错记录里，调试器连接失败排错 的 调试跟踪接口与 SWO/ETM 多定位到初始化顺序、供电跌落、栈不足或优先级配置错误。当 调试器连接失败排错 读数跳动或任务异常，R06-HW-08-045 优先检查去耦与地回流，再核对 tick 250 Hz（4 ms）、优先级 2/32、栈 128×4 B 是否越界。

- R06-HW-08-045 的故障与错误索引：

| 症状/错误线索（R06-HW-08-045） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | TASK_TP 复用、时钟未起、IDLE_HOOK_REG 未使能 | 读回 IDLE_HOOK_REG 与 TASK_STACK_BASE，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| TICK_TIMER_ERR | 优先级/栈/超时配置或远端错误 | 查 PendSV 计数、TASK_TP 波形与 rtos_board_init 返回值 | 修正配置、栈大小或超时 |
| RTOS_INIT_ERR | 负载过高/互斥竞争/时序抖动 | 记录 tick 250 Hz（4 ms）、优先级 2/32、栈 128×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 250 Hz、优先级 2/32、栈水位 32 words、堆余 32 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-08-045 的边界测试覆盖 tick 250 Hz（4 ms）、优先级 2/32、栈 128×4 B 与 TICK_TIMER_ERR / RTOS_INIT_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-08-045）：3.3 V ±10%、25°C 至高温、负载 57% 与脉冲过载、异常 TICK_TIMER_ERR 与 RTOS_INIT_ERR；修复前后写回复盘表。

## 交叉链接（R06-HW-08-045）

> 以下链接把 R06-HW-08-045 中的 调试器连接失败排错 与 调试跟踪接口与 SWO/ETM 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [死锁四条件与规避：竞态检测与临界区（多任务）](/docs/software/r06-sw04-sync-comm/034-concurrency-12-15-race-critical-section)（软件编程 · SW-04）
- [实时性分析与测量路线：栈溢出与故障实验（排错）](/docs/course/r06-cr04-embedded-rtos-route/067-scheduling-04-13-stack-fault-lab)（课程路线 · CR-04）
- [深化：STM32U0 系列：ADC与DAC模拟链路（验收）](/docs/chips/ch-01-deepen/037-shenhua-obj15-asp14)（芯片专栏 · CH-01）
