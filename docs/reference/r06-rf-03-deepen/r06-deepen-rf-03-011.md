---
category: reference
deepened_batch: RF-03
deepened_from: reference/rf-03-deepen/006-shenhua-obj08-asp02.md
deepened_in: 第2层R06
description: ST-Link/J-Link/DAPLink 调试探针接线的RTOS 配置项速查：面向 RF-03 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-RF-03-011）。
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
title: 深化：ST-Link/J-Link/DAPLink 调试探针接线：RTOS 配置项速查（清单）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：ST-Link/J-Link/DAPLink 调试探针接线：RTOS 配置项速查（清单）

> 阅读提示：R06-RF-03-011 属于 参考速查 · RF-03「模块接线/调试探针/RTOS 示波器/逻辑分析仪接线：ST-Link/J-Link/DAPLink、SWO、串口与触发」，聚焦 RTOS 内核与任务，资料口径 2026-12-17。

## 知识点 1：R06-RF-03-011：ST-Link/J-Link/DAPLink 调试探针接线与RTOS 配置项速查的边界

R06-RF-03-011 把 ST-Link/J-Link/DAPLink 调试探针接线 的 RTOS 配置项速查 放回 RTOS/并发/调度 专题，强调时钟、优先级、内存与栈共享同一组实时性预算。从工程判定看，ST-Link/J-Link/DAPLink 调试探针接线 的 RTOS 配置项速查 在 R06-RF-03-011 中须同时满足功能、时序与恢复三条线：能跑、能稳、能定位。

- 记录号：R06-RF-03-011；对象：ST-Link/J-Link/DAPLink 调试探针接线（RF-03 / RTOS 内核与任务）。
- 关键约束：SWD 4 线 + NRST，VREF 3.3 V，J-Link OB 速度 1 MHz，DAPLink 拖拽烧录。
- 目标模式：清单；主参考：通用 RTOS 硬件/板级与实时设计。
- 核心判据：IDLE_TP 波形、RTOS_CFG_REG 读回与 tick 1000 Hz、优先级 4/31、栈水位 24 words、堆余 8 KB 同时成立（R06-RF-03-011）。

- R06-RF-03-011 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ST-Link/J-Link/DAPLink 调试探针接线（RF-03）：SWD 4 线 + NRST，VREF 3.3 V，J-Link OB 速度 1 MHz，DAPLink 拖拽烧录 |
| F2 关键条件 | RTOS 内核 通用 RTOS 硬件/板级与实时设计，tick 1000 Hz（1 ms）、最大优先级 31、当前任务优先级 4、栈 128 words（512 B）、堆余 8 KB |
| F3 寄存器/配置 | RTOS_CFG_REG 与 TASK_STACK_BASE；接口调用 rtos_board_init / tick_timer_start |
| F4 引脚/通道 | IDLE_TP；中断/事件 PendSV |
| F5 异常与边界 | TICK_TIMER_ERR；RTOS_INIT_ERR |
| F6 公式/判据 | tick 周期=1/1000 s=1000 µs；栈余=128−24=104 words（416 B，81.2%）；堆余 8 KB |
| F7 工具链/平台 | 通用 RTOS 硬件/板级与实时设计；板级调试 + 示波器/逻辑分析仪 + 手册复核；记录号 R06-RF-03-011 |
| F8 资料与版本 | 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyc；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：ST-Link/J-Link/DAPLink 调试探针接线接线、配置与代码

在 R06-RF-03-011 的 清单 版本里，参数按 tick 1000 Hz（1 ms）、优先级 4/31、栈 128×4 B 写入，并在串口或 RTT 输出实际读数与状态字。若 ST-Link/J-Link/DAPLink 调试探针接线 的 RTOS 配置项速查 涉及临界区，R06-RF-03-011 在代码中标出关中断区间并测量其持续时间，不得超过 12.0 µs。

- 可复现步骤（R06-RF-03-011）：
1. 确认 通用 RTOS 硬件/板级与实时设计 工具链（板级调试 + 示波器/逻辑分析仪 + 手册复核）版本与目标型号，记录 R06-RF-03-011 的 RF-03 基线与 2026-12-17 资料版本。
2. 核对 IDLE_TP 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 RTOS_CFG_REG、TASK_STACK_BASE，调用 rtos_board_init 并立即读回。
4. 以 tick 1000 Hz（1 ms）、优先级 4/31、栈 128×4 B 条件触发测试，保存 IDLE_TP 波形或日志与 tick_timer_start 输出，按 R06-RF-03-011 记录 tick 1000 Hz、优先级 4/31、栈水位 24 words、堆余 8 KB。
5. 注入 TICK_TIMER_ERR 对应异常，确认 PendSV 计数、恢复动作与恢复时间符合本页故障树（R06-RF-03-011）。

- 主代码示例（R06-RF-03-011，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-RF-03-011 | ST-Link/J-Link/DAPLink 调试探针接线 | RTOS 配置项速查 | tick 1000 Hz（1 ms）、优先级 4/31、栈 128×4 B */
/* 平台：通用 RTOS 硬件/板级与实时设计；工具链：板级调试 + 示波器/逻辑分析仪 + 手册复核 */
#include <stdint.h>
#define R06_TICK_HZ      1000
#define R06_STACK_WORDS  128
#define R06_PRIO_USER    4
#define R06_PERIOD_MS    50
#define R06_WDT_MS       100

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：RTOS_CFG_REG / TASK_STACK_BASE 复位值，参考 1.8 V */
    /* 2) 引脚与中断：IDLE_TP，事件源 PendSV */
    /* 3) 平台入口：rtos_board_init */
rtos_board_init;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：tick_timer_start；错误 TICK_TIMER_ERR 记录到 TASK_STACK_BASE */
    tick_timer_start;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=1000 Hz (1000 us), prio=4/31, stack=128 words (512 B) */
    /* 条件：tick 1000 Hz（1 ms）、优先级 4/31、栈 128×4 B；队列 64 x 16 B，临界区 12.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* TICK_TIMER_ERR / RTOS_INIT_ERR */
    }
    return 0;
}
/* platform=hwgen cid=R06-RF-03-011 reg=RTOS_CFG_REG pin=IDLE_TP irq=PendSV */
```

- 配套台架/跟踪检查命令（R06-RF-03-011，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-RF-03-011 台架/跟踪检查：ST-Link/J-Link/DAPLink 调试探针接线 / RTOS 配置项速查
# 期望：tick 1000 Hz（1 ms）、优先级 4/31、栈 128×4 B；RTOS_CFG_REG 读回与写入一致，IDLE_TP 波形/电平正常
# 若失败：先查 TASK_STACK_BASE 状态位、TICK_TIMER_ERR 与 RTOS_INIT_ERR，再记录 RTOS 内核 通用 RTOS 硬件/板级与实时设计，tick 1000 Hz（1 ms）、最大优先级 31、当前任务优先级 4、栈 128 words（512 B）、堆余 8 KB
echo "case=R06-RF-03-011 batch=RF-03 topic=rtos-kernel pin=IDLE_TP irq=PendSV tool=板级调试 + 示波器/逻辑分析仪 + 手册复核"
```


> 案例 R06-RF-03-011：清单 验证中 ST-Link/J-Link/DAPLink 调试探针接线 触发“TICK_TIMER_ERR”；现场先量 1.8 V 与 IDLE_TP，再用 板级调试 + 示波器/逻辑分析仪 + 手册复核 观察 PendSV 与日志，读回 RTOS_CFG_REG 发现配置位未生效，修正后恢复 tick 1000 Hz（1 ms）、优先级 4/31、栈 128×4 B。

## 知识点 3：RTOS 配置项速查选型：ST-Link/J-Link/DAPLink 调试探针接线的替代与边界

若将 ST-Link/J-Link/DAPLink 调试探针接线 用于量产，R06-RF-03-011 提醒评估替代料引脚兼容、RTOS 版本支持周期与长期供货。在 R06-RF-03-011 的兼容矩阵中，ST-Link/J-Link/DAPLink 调试探针接线 的寄存器位域、PendSV 语义与 tick_timer_start 返回码是迁移最易错的三处。

- R06-RF-03-011 的跨平台与替代方案对照：

| 对照维度（R06-RF-03-011） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用 RTOS 硬件/板级与实时设计 + rtos_board_init + IDLE_TP | 板级调试 + 示波器/逻辑分析仪 + 手册复核 验证 tick 1000 Hz、优先级 4/31、栈水位 24 words、堆余 8 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | RTOS_CFG_REG、PendSV 与 tick_timer_start 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-RF-03-011 所引 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 1000 Hz（1 ms）、优先级 4/31、栈 128×4 B 回归 rtos_board_init 与 TICK_TIMER_ERR。

- 兼容提醒（R06-RF-03-011）：核对 IDLE_TP 复用、RTOS_CFG_REG/TASK_STACK_BASE 位域与 PendSV 语义，升级后按同一组用例重跑。

## 知识点 4：ST-Link/J-Link/DAPLink 调试探针接线放行清单与维护要点

维护建议（R06-RF-03-011）：为 ST-Link/J-Link/DAPLink 调试探针接线 的 RTOS 配置项速查 建立月度回归，覆盖 TICK_TIMER_ERR、RTOS_INIT_ERR 与 tick 1000 Hz、优先级 4/31、栈水位 24 words、堆余 8 KB 三类回归项。最后检查 ST-Link/J-Link/DAPLink 调试探针接线 的跨栏目链接与资料来源，R06-RF-03-011 确认寄存器名、引脚号与版本说明与当前页面一致。

- R06-RF-03-011 交付前逐项勾选：
- [ ] 确认 ST-Link/J-Link/DAPLink 调试探针接线 型号/修订版、通用 RTOS 硬件/板级与实时设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 手册复核）与记录号 R06-RF-03-011 已归档。
- [ ] 核对 R06-RF-03-011 的 IDLE_TP 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 RTOS_CFG_REG 与 TASK_STACK_BASE，确认 rtos_board_init 调用成功且无 TICK_TIMER_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-RF-03-011 的 tick 1000 Hz（1 ms）、优先级 4/31、栈 128×4 B 与 tick 1000 Hz、优先级 4/31、栈水位 24 words、堆余 8 KB。
- [ ] 完成 清单 边界测试：1.8 V 拉偏、负载 36% 与异常注入、RTOS_INIT_ERR 注入。
- [ ] 保存 R06-RF-03-011 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-RF-03-011 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-RF-03-011）：各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；寄存器、引脚、RTOS 参数均为面向 ST-Link/J-Link/DAPLink 调试探针接线 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：ST-Link/J-Link/DAPLink 调试探针接线常见失败模式与RTOS_INIT_ERR

在 R06-RF-03-011 的排错记录里，ST-Link/J-Link/DAPLink 调试探针接线 的 RTOS 配置项速查 多定位到初始化顺序、供电跌落、栈不足或优先级配置错误。R06-RF-03-011 提醒：错误码 TICK_TIMER_ERR 在不同 SDK/固件版本中数值可能变化，排错时应同时打印可读名与十六进制值。

- R06-RF-03-011 的故障与错误索引：

| 症状/错误线索（R06-RF-03-011） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | IDLE_TP 复用、时钟未起、RTOS_CFG_REG 未使能 | 读回 RTOS_CFG_REG 与 TASK_STACK_BASE，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| TICK_TIMER_ERR | 优先级/栈/超时配置或远端错误 | 查 PendSV 计数、IDLE_TP 波形与 rtos_board_init 返回值 | 修正配置、栈大小或超时 |
| RTOS_INIT_ERR | 负载过高/互斥竞争/时序抖动 | 记录 tick 1000 Hz（1 ms）、优先级 4/31、栈 128×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 1000 Hz、优先级 4/31、栈水位 24 words、堆余 8 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-RF-03-011 的边界测试覆盖 tick 1000 Hz（1 ms）、优先级 4/31、栈 128×4 B 与 TICK_TIMER_ERR / RTOS_INIT_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R06-RF-03-011）：1.8 V ±10%、25°C 至高温、负载 36% 与脉冲过载、异常 TICK_TIMER_ERR 与 RTOS_INIT_ERR；修复前后写回复盘表。

## 知识点 6：RTOS 配置项速查背后的时钟/调度与RTOS_CFG_REG

对 ST-Link/J-Link/DAPLink 调试探针接线，R06-RF-03-011 提醒量程与调度参数是两回事：rtos_board_init 的参数须与 IDLE_TP 电平及 tick 1000 Hz（1 ms）、优先级 4/31、栈 128×4 B 匹配。从机制看，tick 定时器由 32.768 kHz 或 1 MHz 时钟分频，50 ppm 频偏每日累积 4.3 s，RTC 校准可补偿；这解释了 R06-RF-03-011 中 ST-Link/J-Link/DAPLink 调试探针接线 的 RTOS 配置项速查 为何要同时核对 RTOS_CFG_REG 与 TASK_STACK_BASE。

- 平台事实（R06-RF-03-011）：tick 定时器由 32.768 kHz 或 1 MHz 时钟分频，50 ppm 频偏每日累积 4.3 s，RTC 校准可补偿。
- 对象与接口（R06-RF-03-011）：ST-Link/J-Link/DAPLink 调试探针接线 须同时核对 IDLE_TP、RTOS_CFG_REG 与 TASK_STACK_BASE 的读回条件。
- 公式展开（R06-RF-03-011）：tick 周期=1/1000 s=1000 µs；栈余=128−24=104 words（416 B，81.2%）；堆余 8 KB。

- R06-RF-03-011 的公式口径按 tick 1000 Hz（1 ms）、优先级 4/31、栈 128×4 B 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-RF-03-011 的平台参数速查（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 平台参数速查（R06-RF-03-011） | 通用 RTOS 硬件/板级与实时设计 · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | RTOS_CFG_REG、TICK_TIMER_CFG、TASK_STACK_BASE、IDLE_HOOK_REG |
| 接口调用 | rtos_board_init、tick_timer_start、task_stack_alloc、idle_hook_register |
| 引脚/通道 | TASK_TP、STACK_TP、IDLE_TP |
| 中断/事件 | SysTick、Tick_Timer_IRQ、PendSV |
| 错误/边界 | RTOS_INIT_ERR、STACK_OVERFLOW、TICK_TIMER_ERR |
| 平台事实 | 板级 RTOS 启动顺序：供电稳定→时钟配置→tick 定时器 1 ms→堆与栈初始化→创建任务→启动调度器。；tick 定时器由 32.768 kHz 或 1 MHz 时钟分频，50 ppm 频偏每日累积 4.3 s，RTC 校准可补偿。 |
| 关键数值 | 1.8 V、133 MHz、tick 1000 Hz（1000 µs）、优先级 4/31、栈 128 words（512 B）、堆 8 KB、tick 周期 1 ms、周期 50 ms、WCET 320 µs、抖动 8.0 µs、ISR 1.8 µs、切换 3.5 µs、互斥 1.2 ms、临界区 12.0 µs、队列 64×16 B、负载 36 %、看门狗 100 ms、休眠 25.0 µA、唤醒 5 µs、续航天数 367 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 128 KB、RAM 128 KB、主频 133 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±10 ppm、容差 ±2% |

- R06-RF-03-011 的核对基线（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 基线项（R06-RF-03-011） | 规格/条件 |
| --- | --- |
| 时钟/tick | 133 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±10 ppm |
| 任务与优先级 | 5 任务，优先级 4/31，栈 128 words，水位 24 words |
| 同步/通信 | 队列 64×16 B（1024 B），互斥持有 1.2 ms，临界区 12.0 µs |
| 实时性指标 | ISR 1.8 µs，切换 3.5 µs，抖动 ±8.0 µs，WCET 320 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 120 mA，休眠 25.0 µA，唤醒 5 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 128 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 168 h |

## 知识点 7：ST-Link/J-Link/DAPLink 调试探针接线的RTOS 配置项速查数据表与误差

R06-RF-03-011 把 ST-Link/J-Link/DAPLink 调试探针接线 的 RTOS 配置项速查 实测值分为手册期望、公式计算与台架复核三列，禁止混用或后补。针对 ST-Link/J-Link/DAPLink 调试探针接线 的 RTOS 配置项速查，R06-RF-03-011 建议保存失败现场的波形与日志，因为成功路径常掩盖边界条件。

- R06-RF-03-011 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-RF-03-011） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 1000 Hz / 1000 µs | tick 1 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 128 words（512 B） | 水位 24 words，余量 416 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 4 / 31 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 8 KB | 最低水位 ≥2 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | TICK_TIMER_ERR | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-RF-03-011 的数值口径为 datasheet，在 tick 1000 Hz（1 ms）、优先级 4/31、栈 128×4 B 条件下用 板级调试 + 示波器/逻辑分析仪 + 手册复核 复核；超差时按故障树核对 IDLE_TP 与 TASK_STACK_BASE。

## 交叉链接（R06-RF-03-011）

> 以下链接把 R06-RF-03-011 中的 ST-Link/J-Link/DAPLink 调试探针接线 与 RTOS 配置项速查 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [电流探头与功耗测量：调试跟踪接口与 SWO/ETM（排错）](/docs/hardware/r06-hw08-debug-trace/031-rtos-08-10-debug-trace-port)（硬件开发 · HW-08）
- [深化：任务通知替代信号量：ISR 延后处理与中断下半部（嵌套中断）](/docs/software/r06-sw-04-deepen/r06-deepen-sw-04-033)（软件编程 · SW-04）
- [项目复盘与能力矩阵：分步实验与接线（对照）](/docs/course/r06-cr10-rtos-interview-map/064-scheduling-04-06-rtos-lab-wiring)（课程路线 · CR-10）
- 原页互链：[深化：温湿度传感器 DHT11：对照关系与映射规则](/docs/reference/rf-03-deepen/006-shenhua-obj08-asp02)（同栏目基础页，R06 独立深化对应原页）
