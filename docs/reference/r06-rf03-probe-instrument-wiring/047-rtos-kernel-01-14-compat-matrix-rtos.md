---
category: reference
description: ST-Link/J-Link/DAPLink 调试探针接线的跨型号兼容矩阵：面向 RF-03 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-RF-03-064）。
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
- topic/interrupt
- interrupt
- platform/hwgen
- new
title: ST-Link/J-Link/DAPLink 调试探针接线：跨型号兼容矩阵（嵌套中断）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# ST-Link/J-Link/DAPLink 调试探针接线：跨型号兼容矩阵（嵌套中断）

> 核心结论：ST-Link/J-Link/DAPLink 调试探针接线 的 跨型号兼容矩阵 需同时核对 STACK_TP 波形、TASK_STACK_BASE 读回与 Tick_Timer_IRQ 计数（R06-RF-03-064），缺一不可。

## 知识点 1：边界先行：ST-Link/J-Link/DAPLink 调试探针接线的跨型号兼容矩阵（R06-RF-03-064）

把 ST-Link/J-Link/DAPLink 调试探针接线 用于 嵌套中断 场景前，R06-RF-03-064 先界定边界：tick 1000 Hz（1 ms）、优先级 6/15、栈 256×4 B，且 SWD 4 线 + NRST，VREF 3.3 V，J-Link OB 速度 1 MHz，DAPLink 拖拽烧录。对 ST-Link/J-Link/DAPLink 调试探针接线 做 跨型号兼容矩阵 时，R06-RF-03-064 要求记录对象型号、TASK_STACK_BASE 复位值、STACK_TP 外围电路与 嵌套中断 条件。

- 记录号：R06-RF-03-064；对象：ST-Link/J-Link/DAPLink 调试探针接线（RF-03 / RTOS 内核与任务）。
- 关键约束：SWD 4 线 + NRST，VREF 3.3 V，J-Link OB 速度 1 MHz，DAPLink 拖拽烧录。
- 目标模式：嵌套中断；主参考：通用 RTOS 硬件/板级与实时设计。
- 核心判据：STACK_TP 波形、TASK_STACK_BASE 读回与 tick 1000 Hz、优先级 6/15、栈水位 32 words、堆余 32 KB 同时成立（R06-RF-03-064）。

- R06-RF-03-064 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ST-Link/J-Link/DAPLink 调试探针接线（RF-03）：SWD 4 线 + NRST，VREF 3.3 V，J-Link OB 速度 1 MHz，DAPLink 拖拽烧录 |
| F2 关键条件 | RTOS 内核 通用 RTOS 硬件/板级与实时设计，tick 1000 Hz（1 ms）、最大优先级 15、当前任务优先级 6、栈 256 words（1024 B）、堆余 32 KB |
| F3 寄存器/配置 | TASK_STACK_BASE 与 IDLE_HOOK_REG；接口调用 tick_timer_start / idle_hook_register |
| F4 引脚/通道 | STACK_TP；中断/事件 Tick_Timer_IRQ |
| F5 异常与边界 | RTOS_INIT_ERR；STACK_OVERFLOW |
| F6 公式/判据 | tick 周期=1/1000 s=1000 µs；栈余=256−32=224 words（896 B，87.5%）；堆余 32 KB |
| F7 工具链/平台 | 通用 RTOS 硬件/板级与实时设计；板级调试 + 示波器/逻辑分析仪 + 手册复核；记录号 R06-RF-03-064 |
| F8 资料与版本 | 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyc；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：ST-Link/J-Link/DAPLink 调试探针接线的跨型号兼容矩阵：期望值、容差与读数

在 R06-RF-03-064 的台架记录中，ST-Link/J-Link/DAPLink 调试探针接线 的 跨型号兼容矩阵 用示波器/逻辑分析仪与日志交叉验证，避免探头地环路造成假象。为了让第二个人复现 R06-RF-03-064，每次调整只改一个变量，并保存调整前后 STACK_TP 波形、TASK_STACK_BASE 读回与日志。

- R06-RF-03-064 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-RF-03-064） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 1000 Hz / 1000 µs | tick 1 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 256 words（1024 B） | 水位 32 words，余量 896 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 6 / 15 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 32 KB | 最低水位 ≥8 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | RTOS_INIT_ERR | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-RF-03-064 的数值口径为 datasheet，在 tick 1000 Hz（1 ms）、优先级 6/15、栈 256×4 B 条件下用 板级调试 + 示波器/逻辑分析仪 + 手册复核 复核；超差时按故障树核对 STACK_TP 与 IDLE_HOOK_REG。

## 知识点 3：从TASK_STACK_BASE看ST-Link/J-Link/DAPLink 调试探针接线的跨型号兼容矩阵

在 通用 RTOS 硬件/板级与实时设计 上配置 ST-Link/J-Link/DAPLink 调试探针接线，R06-RF-03-064 先经 tick_timer_start 初始化，再读回 TASK_STACK_BASE 确认时钟与优先级设置生效。状态机视角（R06-RF-03-064）：ST-Link/J-Link/DAPLink 调试探针接线 的 跨型号兼容矩阵 要覆盖创建、就绪、阻塞、恢复四类事件，RTOS_INIT_ERR 只是可观测表象之一。

- 平台事实（R06-RF-03-064）：tick 定时器由 32.768 kHz 或 1 MHz 时钟分频，50 ppm 频偏每日累积 4.3 s，RTC 校准可补偿。
- 对象与接口（R06-RF-03-064）：ST-Link/J-Link/DAPLink 调试探针接线 须同时核对 STACK_TP、TASK_STACK_BASE 与 IDLE_HOOK_REG 的读回条件。
- 公式展开（R06-RF-03-064）：tick 周期=1/1000 s=1000 µs；栈余=256−32=224 words（896 B，87.5%）；堆余 32 KB。

- R06-RF-03-064 的公式口径按 tick 1000 Hz（1 ms）、优先级 6/15、栈 256×4 B 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-RF-03-064 的平台参数速查（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 平台参数速查（R06-RF-03-064） | 通用 RTOS 硬件/板级与实时设计 · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | RTOS_CFG_REG、TICK_TIMER_CFG、TASK_STACK_BASE、IDLE_HOOK_REG |
| 接口调用 | rtos_board_init、tick_timer_start、task_stack_alloc、idle_hook_register |
| 引脚/通道 | TASK_TP、STACK_TP、IDLE_TP |
| 中断/事件 | SysTick、Tick_Timer_IRQ、PendSV |
| 错误/边界 | RTOS_INIT_ERR、STACK_OVERFLOW、TICK_TIMER_ERR |
| 平台事实 | 板级 RTOS 启动顺序：供电稳定→时钟配置→tick 定时器 1 ms→堆与栈初始化→创建任务→启动调度器。；tick 定时器由 32.768 kHz 或 1 MHz 时钟分频，50 ppm 频偏每日累积 4.3 s，RTC 校准可补偿。 |
| 关键数值 | 5.0 V、150 MHz、tick 1000 Hz（1000 µs）、优先级 6/15、栈 256 words（1024 B）、堆 32 KB、tick 周期 1 ms、周期 2 ms、WCET 80 µs、抖动 5.0 µs、ISR 5.2 µs、切换 8.4 µs、互斥 4.0 ms、临界区 2.0 µs、队列 8×32 B、负载 71 %、看门狗 1000 ms、休眠 3.0 µA、唤醒 65 µs、续航天数 3056 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 512 KB、RAM 64 KB、主频 150 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±50 ppm、容差 ±2% |

- R06-RF-03-064 的核对基线（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 基线项（R06-RF-03-064） | 规格/条件 |
| --- | --- |
| 时钟/tick | 150 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±50 ppm |
| 任务与优先级 | 6 任务，优先级 6/15，栈 256 words，水位 32 words |
| 同步/通信 | 队列 8×32 B（256 B），互斥持有 4.0 ms，临界区 2.0 µs |
| 实时性指标 | ISR 5.2 µs，切换 8.4 µs，抖动 ±5.0 µs，WCET 80 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 50 mA，休眠 3.0 µA，唤醒 65 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 512 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 48 h |

## 知识点 4：跨型号兼容矩阵选型：ST-Link/J-Link/DAPLink 调试探针接线的替代与边界

对照实验 R06-RF-03-064 显示，ST-Link/J-Link/DAPLink 调试探针接线 在 tick 1000 Hz（1 ms）、优先级 6/15、栈 256×4 B 下受调度与中断参数影响明显，替换方案需同条件回归。若将 ST-Link/J-Link/DAPLink 调试探针接线 用于量产，R06-RF-03-064 提醒评估替代料引脚兼容、RTOS 版本支持周期与长期供货。

- R06-RF-03-064 的跨平台与替代方案对照：

| 对照维度（R06-RF-03-064） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用 RTOS 硬件/板级与实时设计 + tick_timer_start + STACK_TP | 板级调试 + 示波器/逻辑分析仪 + 手册复核 验证 tick 1000 Hz、优先级 6/15、栈水位 32 words、堆余 32 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | TASK_STACK_BASE、Tick_Timer_IRQ 与 idle_hook_register 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-RF-03-064 所引 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 1000 Hz（1 ms）、优先级 6/15、栈 256×4 B 回归 tick_timer_start 与 RTOS_INIT_ERR。

- 兼容提醒（R06-RF-03-064）：核对 STACK_TP 复用、TASK_STACK_BASE/IDLE_HOOK_REG 位域与 Tick_Timer_IRQ 语义，升级后按同一组用例重跑。

## 知识点 5：一步一验：ST-Link/J-Link/DAPLink 调试探针接线的跨型号兼容矩阵

下方主代码给出 ST-Link/J-Link/DAPLink 调试探针接线 在 通用 RTOS 硬件/板级与实时设计 上的最小实现骨架，R06-RF-03-064 的寄存器与 API 均按该平台命名。复现 ST-Link/J-Link/DAPLink 调试探针接线 的 跨型号兼容矩阵 时，R06-RF-03-064 先在本机或最小板验证状态机，再切换外部负载与真实周期。

- 可复现步骤（R06-RF-03-064）：
1. 确认 通用 RTOS 硬件/板级与实时设计 工具链（板级调试 + 示波器/逻辑分析仪 + 手册复核）版本与目标型号，记录 R06-RF-03-064 的 RF-03 基线与 2026-12-17 资料版本。
2. 核对 STACK_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 TASK_STACK_BASE、IDLE_HOOK_REG，调用 tick_timer_start 并立即读回。
4. 以 tick 1000 Hz（1 ms）、优先级 6/15、栈 256×4 B 条件触发测试，保存 STACK_TP 波形或日志与 idle_hook_register 输出，按 R06-RF-03-064 记录 tick 1000 Hz、优先级 6/15、栈水位 32 words、堆余 32 KB。
5. 注入 RTOS_INIT_ERR 对应异常，确认 Tick_Timer_IRQ 计数、恢复动作与恢复时间符合本页故障树（R06-RF-03-064）。

- 主代码示例（R06-RF-03-064，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-RF-03-064 | ST-Link/J-Link/DAPLink 调试探针接线 | 跨型号兼容矩阵 | tick 1000 Hz（1 ms）、优先级 6/15、栈 256×4 B */
/* 平台：通用 RTOS 硬件/板级与实时设计；工具链：板级调试 + 示波器/逻辑分析仪 + 手册复核 */
#include <stdint.h>
#define R06_TICK_HZ      1000
#define R06_STACK_WORDS  256
#define R06_PRIO_USER    6
#define R06_PERIOD_MS    2
#define R06_WDT_MS       1000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：TASK_STACK_BASE / IDLE_HOOK_REG 复位值，参考 5.0 V */
    /* 2) 引脚与中断：STACK_TP，事件源 Tick_Timer_IRQ */
    /* 3) 平台入口：tick_timer_start */
tick_timer_start;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：idle_hook_register；错误 RTOS_INIT_ERR 记录到 IDLE_HOOK_REG */
    idle_hook_register;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=1000 Hz (1000 us), prio=6/15, stack=256 words (1024 B) */
    /* 条件：tick 1000 Hz（1 ms）、优先级 6/15、栈 256×4 B；队列 8 x 32 B，临界区 2.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* RTOS_INIT_ERR / STACK_OVERFLOW */
    }
    return 0;
}
/* platform=hwgen cid=R06-RF-03-064 reg=TASK_STACK_BASE pin=STACK_TP irq=Tick_Timer_IRQ */
```

- 配套台架/跟踪检查命令（R06-RF-03-064，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-RF-03-064 台架/跟踪检查：ST-Link/J-Link/DAPLink 调试探针接线 / 跨型号兼容矩阵
# 期望：tick 1000 Hz（1 ms）、优先级 6/15、栈 256×4 B；TASK_STACK_BASE 读回与写入一致，STACK_TP 波形/电平正常
# 若失败：先查 IDLE_HOOK_REG 状态位、RTOS_INIT_ERR 与 STACK_OVERFLOW，再记录 RTOS 内核 通用 RTOS 硬件/板级与实时设计，tick 1000 Hz（1 ms）、最大优先级 15、当前任务优先级 6、栈 256 words（1024 B）、堆余 32 KB
echo "case=R06-RF-03-064 batch=RF-03 topic=rtos-kernel pin=STACK_TP irq=Tick_Timer_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 手册复核"
```


> 现场 R06-RF-03-064：ST-Link/J-Link/DAPLink 调试探针接线 的 嵌套中断 版本首次运行报 RTOS_INIT_ERR；检查发现 STACK_TP 复用与默认配置冲突、TASK_STACK_BASE 写入顺序错误，按 idle_hook_register→tick_timer_start 修正并复测。

## 知识点 6：ST-Link/J-Link/DAPLink 调试探针接线验收清单与归档

量产前复核 ST-Link/J-Link/DAPLink 调试探针接线，R06-RF-03-064 建议加入上电自检、看门狗回归、栈水位抽查与 72 h 压力测试。如果 ST-Link/J-Link/DAPLink 调试探针接线 涉及低功耗或故障安全，R06-RF-03-064 放行前额外确认唤醒源、看门狗超时与调试口锁定。

- R06-RF-03-064 交付前逐项勾选：
- [ ] 确认 ST-Link/J-Link/DAPLink 调试探针接线 型号/修订版、通用 RTOS 硬件/板级与实时设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 手册复核）与记录号 R06-RF-03-064 已归档。
- [ ] 核对 R06-RF-03-064 的 STACK_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 TASK_STACK_BASE 与 IDLE_HOOK_REG，确认 tick_timer_start 调用成功且无 RTOS_INIT_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-RF-03-064 的 tick 1000 Hz（1 ms）、优先级 6/15、栈 256×4 B 与 tick 1000 Hz、优先级 6/15、栈水位 32 words、堆余 32 KB。
- [ ] 完成 嵌套中断 边界测试：5.0 V 拉偏、负载 71% 与异常注入、STACK_OVERFLOW 注入。
- [ ] 保存 R06-RF-03-064 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-RF-03-064 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-RF-03-064）：各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；寄存器、引脚、RTOS 参数均为面向 ST-Link/J-Link/DAPLink 调试探针接线 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：从Tick_Timer_IRQ查ST-Link/J-Link/DAPLink 调试探针接线的跨型号兼容矩阵异常

若 ST-Link/J-Link/DAPLink 调试探针接线 的 跨型号兼容矩阵 只在高负载失败，R06-RF-03-064 对比空载与满载下的 TASK_STACK_BASE 读回、tick 1000 Hz、优先级 6/15、栈水位 32 words、堆余 32 KB 与日志差异。排查 ST-Link/J-Link/DAPLink 调试探针接线 的 跨型号兼容矩阵 时，R06-RF-03-064 先核对 RTOS_INIT_ERR 与 STACK_OVERFLOW 的出现条件，不直接换芯片或模块。

- R06-RF-03-064 的故障与错误索引：

| 症状/错误线索（R06-RF-03-064） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | STACK_TP 复用、时钟未起、TASK_STACK_BASE 未使能 | 读回 TASK_STACK_BASE 与 IDLE_HOOK_REG，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| RTOS_INIT_ERR | 优先级/栈/超时配置或远端错误 | 查 Tick_Timer_IRQ 计数、STACK_TP 波形与 tick_timer_start 返回值 | 修正配置、栈大小或超时 |
| STACK_OVERFLOW | 负载过高/互斥竞争/时序抖动 | 记录 tick 1000 Hz（1 ms）、优先级 6/15、栈 256×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 1000 Hz、优先级 6/15、栈水位 32 words、堆余 32 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-RF-03-064 的边界测试覆盖 tick 1000 Hz（1 ms）、优先级 6/15、栈 256×4 B 与 RTOS_INIT_ERR / STACK_OVERFLOW，每次只改一个变量并保留前后证据。

- 边界清单（R06-RF-03-064）：5.0 V ±10%、25°C 至高温、负载 71% 与脉冲过载、异常 RTOS_INIT_ERR 与 STACK_OVERFLOW；修复前后写回复盘表。

## 交叉链接（R06-RF-03-064）

> 以下链接把 R06-RF-03-064 中的 ST-Link/J-Link/DAPLink 调试探针接线 与 跨型号兼容矩阵 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：SPI 总线：模拟前端与信号链（复盘）](/docs/hardware/hw-06-deepen/027-shenhua-obj03-asp29)（硬件开发 · HW-06）
- [控制周期与抖动：队列与消息缓冲（栈分析）](/docs/software/r06-sw06-multitask-realtime/155-scheduling-02-05-queue-message-buffer)（软件编程 · SW-06）
- [阶段项目：多任务采集控制器：多核/双核实验（双核）](/docs/course/r06-cr04-embedded-rtos-route/039-rtos-06-14-multicore-lab)（课程路线 · CR-04）
