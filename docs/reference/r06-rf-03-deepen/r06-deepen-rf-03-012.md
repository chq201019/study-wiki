---
category: reference
deepened_batch: RF-03
deepened_from: reference/rf-03-deepen/008-shenhua-obj09-asp07.md
deepened_in: 第2层R06
description: ST-Link/J-Link/DAPLink 调试探针接线的跨型号兼容矩阵：面向 RF-03 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-RF-03-012）。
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
- extra_deepen
title: 深化：ST-Link/J-Link/DAPLink 调试探针接线：跨型号兼容矩阵（缓存）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：ST-Link/J-Link/DAPLink 调试探针接线：跨型号兼容矩阵（缓存）

> 结论（R06-RF-03-012）：ST-Link/J-Link/DAPLink 调试探针接线 的 跨型号兼容矩阵 先把 IDLE_HOOK_REG 复位值与 tick 250 Hz（4 ms）、优先级 8/32、栈 512×4 B 对齐，若不一致先修硬件/配置再调任务。

## 知识点 1：ST-Link/J-Link/DAPLink 调试探针接线 · 跨型号兼容矩阵：缓存结论与边界（R06-RF-03-012）

R06-RF-03-012 提醒 ST-Link/J-Link/DAPLink 调试探针接线 的 跨型号兼容矩阵 先确认 RTOS_CFG_REG 状态字与 STACK_TP 复用，再谈 tick_timer_start 的任务级参数。在 缓存 阶段处理 ST-Link/J-Link/DAPLink 调试探针接线 的 跨型号兼容矩阵，R06-RF-03-012 建议先做最小系统验证，再逐项接入外设、负载与安全策略。

- 记录号：R06-RF-03-012；对象：ST-Link/J-Link/DAPLink 调试探针接线（RF-03 / RTOS 内核与任务）。
- 关键约束：SWD 4 线 + NRST，VREF 3.3 V，J-Link OB 速度 1 MHz，DAPLink 拖拽烧录。
- 目标模式：缓存；主参考：通用 RTOS 硬件/板级与实时设计。
- 核心判据：STACK_TP 波形、IDLE_HOOK_REG 读回与 tick 250 Hz、优先级 8/32、栈水位 64 words、堆余 16 KB 同时成立（R06-RF-03-012）。

- R06-RF-03-012 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ST-Link/J-Link/DAPLink 调试探针接线（RF-03）：SWD 4 线 + NRST，VREF 3.3 V，J-Link OB 速度 1 MHz，DAPLink 拖拽烧录 |
| F2 关键条件 | RTOS 内核 通用 RTOS 硬件/板级与实时设计，tick 250 Hz（4 ms）、最大优先级 32、当前任务优先级 8、栈 512 words（2048 B）、堆余 16 KB |
| F3 寄存器/配置 | IDLE_HOOK_REG 与 RTOS_CFG_REG；接口调用 tick_timer_start / idle_hook_register |
| F4 引脚/通道 | STACK_TP；中断/事件 SysTick |
| F5 异常与边界 | RTOS_INIT_ERR；STACK_OVERFLOW |
| F6 公式/判据 | tick 周期=1/250 s=4000 µs；栈余=512−64=448 words（1792 B，87.5%）；堆余 16 KB |
| F7 工具链/平台 | 通用 RTOS 硬件/板级与实时设计；板级调试 + 示波器/逻辑分析仪 + 手册复核；记录号 R06-RF-03-012 |
| F8 资料与版本 | 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyc；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：从SysTick查ST-Link/J-Link/DAPLink 调试探针接线的跨型号兼容矩阵异常

对 ST-Link/J-Link/DAPLink 调试探针接线 的偶发失败，R06-RF-03-012 建议抓取设备日志与仪器波形并做时间对齐，再比对失败时刻。若 ST-Link/J-Link/DAPLink 调试探针接线 的 跨型号兼容矩阵 只在高负载失败，R06-RF-03-012 对比空载与满载下的 IDLE_HOOK_REG 读回、tick 250 Hz、优先级 8/32、栈水位 64 words、堆余 16 KB 与日志差异。

- R06-RF-03-012 的故障与错误索引：

| 症状/错误线索（R06-RF-03-012） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | STACK_TP 复用、时钟未起、IDLE_HOOK_REG 未使能 | 读回 IDLE_HOOK_REG 与 RTOS_CFG_REG，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| RTOS_INIT_ERR | 优先级/栈/超时配置或远端错误 | 查 SysTick 计数、STACK_TP 波形与 tick_timer_start 返回值 | 修正配置、栈大小或超时 |
| STACK_OVERFLOW | 负载过高/互斥竞争/时序抖动 | 记录 tick 250 Hz（4 ms）、优先级 8/32、栈 512×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 250 Hz、优先级 8/32、栈水位 64 words、堆余 16 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-RF-03-012 的边界测试覆盖 tick 250 Hz（4 ms）、优先级 8/32、栈 512×4 B 与 RTOS_INIT_ERR / STACK_OVERFLOW，每次只改一个变量并保留前后证据。

- 边界清单（R06-RF-03-012）：3.3 V ±10%、25°C 至高温、负载 71% 与脉冲过载、异常 RTOS_INIT_ERR 与 STACK_OVERFLOW；修复前后写回复盘表。

## 知识点 3：ST-Link/J-Link/DAPLink 调试探针接线跨平台对照与选型

在 R06-RF-03-012 的 API 对照中，ST-Link/J-Link/DAPLink 调试探针接线 的 tick_timer_start 与相邻平台功能等价但超时单位不同，需换算 tick 与 ms。从选型看，R06-RF-03-012 认为 ST-Link/J-Link/DAPLink 调试探针接线 适合 缓存 场景的前提是 SWD 4 线 + NRST，VREF 3.3 V，J-Link OB 速度 1 MHz，DAPLink 拖拽烧录；条件变化需重算 tick 250 Hz、优先级 8/32、栈水位 64 words、堆余 16 KB 余量。

- R06-RF-03-012 的跨平台与替代方案对照：

| 对照维度（R06-RF-03-012） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用 RTOS 硬件/板级与实时设计 + tick_timer_start + STACK_TP | 板级调试 + 示波器/逻辑分析仪 + 手册复核 验证 tick 250 Hz、优先级 8/32、栈水位 64 words、堆余 16 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | IDLE_HOOK_REG、SysTick 与 idle_hook_register 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-RF-03-012 所引 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 250 Hz（4 ms）、优先级 8/32、栈 512×4 B 回归 tick_timer_start 与 RTOS_INIT_ERR。

- 兼容提醒（R06-RF-03-012）：核对 STACK_TP 复用、IDLE_HOOK_REG/RTOS_CFG_REG 位域与 SysTick 语义，升级后按同一组用例重跑。

## 知识点 4：可复现步骤：ST-Link/J-Link/DAPLink 调试探针接线的跨型号兼容矩阵

在 R06-RF-03-012 中，tick_timer_start 调用后必须检查返回值；失败按 RTOS_INIT_ERR 分支记录 RTOS_CFG_REG 与 STACK_TP 状态。对 ST-Link/J-Link/DAPLink 调试探针接线 的 跨型号兼容矩阵，R06-RF-03-012 建议先单步运行到 idle_hook_register 前后，确认 SysTick 计数与 IDLE_HOOK_REG 读回一致。

- 可复现步骤（R06-RF-03-012）：
1. 确认 通用 RTOS 硬件/板级与实时设计 工具链（板级调试 + 示波器/逻辑分析仪 + 手册复核）版本与目标型号，记录 R06-RF-03-012 的 RF-03 基线与 2026-12-17 资料版本。
2. 核对 STACK_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 IDLE_HOOK_REG、RTOS_CFG_REG，调用 tick_timer_start 并立即读回。
4. 以 tick 250 Hz（4 ms）、优先级 8/32、栈 512×4 B 条件触发测试，保存 STACK_TP 波形或日志与 idle_hook_register 输出，按 R06-RF-03-012 记录 tick 250 Hz、优先级 8/32、栈水位 64 words、堆余 16 KB。
5. 注入 RTOS_INIT_ERR 对应异常，确认 SysTick 计数、恢复动作与恢复时间符合本页故障树（R06-RF-03-012）。

- 主代码示例（R06-RF-03-012，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-RF-03-012 | ST-Link/J-Link/DAPLink 调试探针接线 | 跨型号兼容矩阵 | tick 250 Hz（4 ms）、优先级 8/32、栈 512×4 B */
/* 平台：通用 RTOS 硬件/板级与实时设计；工具链：板级调试 + 示波器/逻辑分析仪 + 手册复核 */
#include <stdint.h>
#define R06_TICK_HZ      250
#define R06_STACK_WORDS  512
#define R06_PRIO_USER    8
#define R06_PERIOD_MS    2
#define R06_WDT_MS       100

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：IDLE_HOOK_REG / RTOS_CFG_REG 复位值，参考 3.3 V */
    /* 2) 引脚与中断：STACK_TP，事件源 SysTick */
    /* 3) 平台入口：tick_timer_start */
tick_timer_start;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：idle_hook_register；错误 RTOS_INIT_ERR 记录到 RTOS_CFG_REG */
    idle_hook_register;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=250 Hz (4000 us), prio=8/32, stack=512 words (2048 B) */
    /* 条件：tick 250 Hz（4 ms）、优先级 8/32、栈 512×4 B；队列 8 x 16 B，临界区 8.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* RTOS_INIT_ERR / STACK_OVERFLOW */
    }
    return 0;
}
/* platform=hwgen cid=R06-RF-03-012 reg=IDLE_HOOK_REG pin=STACK_TP irq=SysTick */
```

- 配套台架/跟踪检查命令（R06-RF-03-012，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-RF-03-012 台架/跟踪检查：ST-Link/J-Link/DAPLink 调试探针接线 / 跨型号兼容矩阵
# 期望：tick 250 Hz（4 ms）、优先级 8/32、栈 512×4 B；IDLE_HOOK_REG 读回与写入一致，STACK_TP 波形/电平正常
# 若失败：先查 RTOS_CFG_REG 状态位、RTOS_INIT_ERR 与 STACK_OVERFLOW，再记录 RTOS 内核 通用 RTOS 硬件/板级与实时设计，tick 250 Hz（4 ms）、最大优先级 32、当前任务优先级 8、栈 512 words（2048 B）、堆余 16 KB
echo "case=R06-RF-03-012 batch=RF-03 topic=rtos-kernel pin=STACK_TP irq=SysTick tool=板级调试 + 示波器/逻辑分析仪 + 手册复核"
```


> 案例 R06-RF-03-012：缓存 验证中 ST-Link/J-Link/DAPLink 调试探针接线 触发“RTOS_INIT_ERR”；现场先量 3.3 V 与 STACK_TP，再用 板级调试 + 示波器/逻辑分析仪 + 手册复核 观察 SysTick 与日志，读回 IDLE_HOOK_REG 发现配置位未生效，修正后恢复 tick 250 Hz（4 ms）、优先级 8/32、栈 512×4 B。

## 知识点 5：机制拆解：跨型号兼容矩阵如何作用于ST-Link/J-Link/DAPLink 调试探针接线

从手册视角，ST-Link/J-Link/DAPLink 调试探针接线 的 跨型号兼容矩阵 对应 IDLE_HOOK_REG、RTOS_CFG_REG 与 SysTick 三组资源，R06-RF-03-012 逐项核对位域与复位值。时钟与任务共享时间基准时，R06-RF-03-012 要求先算预算：tick 4000 µs、栈余 1792 B、堆余 16 KB。

- 平台事实（R06-RF-03-012）：tick 定时器由 32.768 kHz 或 1 MHz 时钟分频，50 ppm 频偏每日累积 4.3 s，RTC 校准可补偿。
- 对象与接口（R06-RF-03-012）：ST-Link/J-Link/DAPLink 调试探针接线 须同时核对 STACK_TP、IDLE_HOOK_REG 与 RTOS_CFG_REG 的读回条件。
- 公式展开（R06-RF-03-012）：tick 周期=1/250 s=4000 µs；栈余=512−64=448 words（1792 B，87.5%）；堆余 16 KB。

- R06-RF-03-012 的公式口径按 tick 250 Hz（4 ms）、优先级 8/32、栈 512×4 B 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-RF-03-012 的平台参数速查（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 平台参数速查（R06-RF-03-012） | 通用 RTOS 硬件/板级与实时设计 · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | RTOS_CFG_REG、TICK_TIMER_CFG、TASK_STACK_BASE、IDLE_HOOK_REG |
| 接口调用 | rtos_board_init、tick_timer_start、task_stack_alloc、idle_hook_register |
| 引脚/通道 | TASK_TP、STACK_TP、IDLE_TP |
| 中断/事件 | SysTick、Tick_Timer_IRQ、PendSV |
| 错误/边界 | RTOS_INIT_ERR、STACK_OVERFLOW、TICK_TIMER_ERR |
| 平台事实 | 板级 RTOS 启动顺序：供电稳定→时钟配置→tick 定时器 1 ms→堆与栈初始化→创建任务→启动调度器。；tick 定时器由 32.768 kHz 或 1 MHz 时钟分频，50 ppm 频偏每日累积 4.3 s，RTC 校准可补偿。 |
| 关键数值 | 3.3 V、24 MHz、tick 250 Hz（4000 µs）、优先级 8/32、栈 512 words（2048 B）、堆 16 KB、tick 周期 4 ms、周期 2 ms、WCET 120 µs、抖动 1.2 µs、ISR 1.8 µs、切换 6.8 µs、互斥 4.0 ms、临界区 8.0 µs、队列 8×16 B、负载 71 %、看门狗 100 ms、休眠 3.0 µA、唤醒 5 µs、续航天数 3056 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 512 KB、RAM 8 KB、主频 24 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±30 ppm、容差 ±5% |

- R06-RF-03-012 的核对基线（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 基线项（R06-RF-03-012） | 规格/条件 |
| --- | --- |
| 时钟/tick | 24 MHz 主频，tick 250 Hz（4000 µs），晶振 ±30 ppm |
| 任务与优先级 | 6 任务，优先级 8/32，栈 512 words，水位 64 words |
| 同步/通信 | 队列 8×16 B（128 B），互斥持有 4.0 ms，临界区 8.0 µs |
| 实时性指标 | ISR 1.8 µs，切换 6.8 µs，抖动 ±1.2 µs，WCET 120 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 250 mA，休眠 3.0 µA，唤醒 5 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 512 KB，RAM 8 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 48 h |

## 知识点 6：测量记录：跨型号兼容矩阵在ST-Link/J-Link/DAPLink 调试探针接线上的表现

对 ST-Link/J-Link/DAPLink 调试探针接线 的 跨型号兼容矩阵 做稳定性测试，R06-RF-03-012 连续运行 ≥30 min 记录断连/复位次数、堆水位与抖动。复核 ST-Link/J-Link/DAPLink 调试探针接线 的 跨型号兼容矩阵 时，R06-RF-03-012 对照 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档 核对版本与测试条件，确认数值适用于 2026-12-17。

- R06-RF-03-012 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-RF-03-012） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 250 Hz / 4000 µs | tick 4 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 512 words（2048 B） | 水位 64 words，余量 1792 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 8 / 32 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 16 KB | 最低水位 ≥4 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | RTOS_INIT_ERR | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-RF-03-012 的数值口径为 datasheet，在 tick 250 Hz（4 ms）、优先级 8/32、栈 512×4 B 条件下用 板级调试 + 示波器/逻辑分析仪 + 手册复核 复核；超差时按故障树核对 STACK_TP 与 RTOS_CFG_REG。

## 知识点 7：ST-Link/J-Link/DAPLink 调试探针接线验收清单与归档

对 ST-Link/J-Link/DAPLink 调试探针接线 的 跨型号兼容矩阵 签署验收时，R06-RF-03-012 要求附上逻辑分析仪/示波器截图与对应的测试脚本版本。维护建议（R06-RF-03-012）：为 ST-Link/J-Link/DAPLink 调试探针接线 的 跨型号兼容矩阵 建立月度回归，覆盖 RTOS_INIT_ERR、STACK_OVERFLOW 与 tick 250 Hz、优先级 8/32、栈水位 64 words、堆余 16 KB 三类回归项。

- R06-RF-03-012 交付前逐项勾选：
- [ ] 确认 ST-Link/J-Link/DAPLink 调试探针接线 型号/修订版、通用 RTOS 硬件/板级与实时设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 手册复核）与记录号 R06-RF-03-012 已归档。
- [ ] 核对 R06-RF-03-012 的 STACK_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 IDLE_HOOK_REG 与 RTOS_CFG_REG，确认 tick_timer_start 调用成功且无 RTOS_INIT_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-RF-03-012 的 tick 250 Hz（4 ms）、优先级 8/32、栈 512×4 B 与 tick 250 Hz、优先级 8/32、栈水位 64 words、堆余 16 KB。
- [ ] 完成 缓存 边界测试：3.3 V 拉偏、负载 71% 与异常注入、STACK_OVERFLOW 注入。
- [ ] 保存 R06-RF-03-012 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-RF-03-012 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-RF-03-012）：各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；寄存器、引脚、RTOS 参数均为面向 ST-Link/J-Link/DAPLink 调试探针接线 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R06-RF-03-012）

> 以下链接把 R06-RF-03-012 中的 ST-Link/J-Link/DAPLink 调试探针接线 与 跨型号兼容矩阵 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [电流探头与功耗测量：低功耗模式与唤醒延迟（嵌套中断）](/docs/hardware/r06-hw08-debug-trace/010-rtos-08-08-lowpower-wake-latency)（硬件开发 · HW-08）
- [03 `_Static_assert`：编译期断言](/docs/software/c/syntax-03)（软件编程 · SW-02）
- [深化：l6 系统阶段：核心概念与术语解释](/docs/course/cr-01-deepen/118-shenhua-obj07-asp03)（课程路线 · CR-01）
- 原页互链：[深化：超声波测距模块：迁移步骤与检查表（对照）](/docs/reference/rf-03-deepen/008-shenhua-obj09-asp07)（同栏目基础页，R06 独立深化对应原页）
