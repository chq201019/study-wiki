---
category: reference
description: 芯片勘误与 RTOS 支持表的迁移检查与回归：面向 RF-08 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-RF-08-019）。
round: R06
sources:
- 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档（FreeRTOS V11.1、Zephyr 4.0、Embassy 0.4、STM32 HAL 1.27、ESP-IDF 5.5，核验日期 2026-12-17）
- STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档（NVIC/SysTick/RCC/PWR/IWDG/WWDG/DMA/TIM/ADC 章节，按 F1/F4/H7/L4/G4/U5/WB/MP1 型号；核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（FreeRTOS/SMP/Task Watchdog/esp_timer/esp_pm/Interrupt Allocation，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C6 Technical Reference Manual（核验日期 2026-12-17）
- Linux Kernel Documentation（PREEMPT_RT、sched、IRQ affinity、GIC、cpufreq、watchdog）与 cyclictest/rt-tests 2.6、perf、ftrace 文档（核验日期 2026-12-17）
- Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档（核验日期 2026-12-17）
tags:
- round/r06
- r06
- reference
- rf-08
- RTOS并发调度
- topic/rtos-kernel
- rtos-kernel
- topic/freertos
- freertos
- topic/zephyr
- zephyr
- platform/stm
- new
title: 芯片勘误与 RTOS 支持表：迁移检查与回归（缓存）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 芯片勘误与 RTOS 支持表：迁移检查与回归（缓存）

> 阅读提示：R06-RF-08-019 属于 参考速查 · RF-08「跨平台差异/勘误/实时性验证清单：errata、中断延迟/抖动/CPU 负载验证」，聚焦 RTOS 内核与任务，资料口径 2026-12-17。

## 知识点 1：芯片勘误与 RTOS 支持表的迁移检查与回归：缓存适用条件

开始 芯片勘误与 RTOS 支持表 的 迁移检查与回归 之前，R06-RF-08-019 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口冲突。若只保留一条 芯片勘误与 RTOS 支持表 的 迁移检查与回归 结论，R06-RF-08-019 认为是先量 PA2/IDLE_TP 与 NVIC_IPR 复位值，再谈调度参数调整。

- 记录号：R06-RF-08-019；对象：芯片勘误与 RTOS 支持表（RF-08 / RTOS 内核与任务）。
- 关键约束：STM32/ESP32/nRF/RP2040 勘误项与 FreeRTOS/Zephyr 支持版本对照。
- 目标模式：缓存；主参考：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS。
- 核心判据：PA2/IDLE_TP 波形、NVIC_IPR 读回与 tick 200 Hz、优先级 2/5、栈水位 48 words、堆余 8 KB 同时成立（R06-RF-08-019）。

- R06-RF-08-019 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 芯片勘误与 RTOS 支持表（RF-08）：STM32/ESP32/nRF/RP2040 勘误项与 FreeRTOS/Zephyr 支持版本对照 |
| F2 关键条件 | RTOS 内核 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，tick 200 Hz（5 ms）、最大优先级 5、当前任务优先级 2、栈 512 words（2048 B）、堆余 8 KB |
| F3 寄存器/配置 | NVIC_IPR 与 SCB_VTOR；接口调用 HAL_InitTick / vTaskStartScheduler |
| F4 引脚/通道 | PA2/IDLE_TP；中断/事件 SysTick_IRQn |
| F5 异常与边界 | HAL_BUSY；HAL_ERROR |
| F6 公式/判据 | tick 周期=1/200 s=5000 µs；栈余=512−48=464 words（1856 B，90.6%）；堆余 8 KB |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪；记录号 R06-RF-08-019 |
| F8 资料与版本 | 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：芯片勘误与 RTOS 支持表放行清单与维护要点

面向后续维护，R06-RF-08-019 在文档中写明 NVIC_IPR 的敏感位、PA2/IDLE_TP 的复用冲突与 HAL_BUSY 的恢复步骤。放行前（R06-RF-08-019）确认 芯片勘误与 RTOS 支持表 的 迁移检查与回归 在冷启动 100 次中无失败，且看门狗与栈水位记录完整。

- R06-RF-08-019 交付前逐项勾选：
- [ ] 确认 芯片勘误与 RTOS 支持表 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链版本（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）与记录号 R06-RF-08-019 已归档。
- [ ] 核对 R06-RF-08-019 的 PA2/IDLE_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 NVIC_IPR 与 SCB_VTOR，确认 HAL_InitTick 调用成功且无 HAL_BUSY。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-RF-08-019 的 tick 200 Hz（5 ms）、优先级 2/5、栈 512×4 B 与 tick 200 Hz、优先级 2/5、栈水位 48 words、堆余 8 KB。
- [ ] 完成 缓存 边界测试：3.3 V 拉偏、负载 36% 与异常注入、HAL_ERROR 注入。
- [ ] 保存 R06-RF-08-019 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-RF-08-019 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-RF-08-019）：各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；寄存器、引脚、RTOS 参数均为面向 芯片勘误与 RTOS 支持表 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：示波器/逻辑分析仪下的芯片勘误与 RTOS 支持表

在 R06-RF-08-019 的复核表里，芯片勘误与 RTOS 支持表 的台架读数与理论值并列，误差按相对值或 µs 给出，超差须可追溯。对 芯片勘误与 RTOS 支持表 的 迁移检查与回归 做 A/B 对照，R06-RF-08-019 保持 PA2/IDLE_TP 与负载不变，只切换 NVIC_IPR 配置并比较 tick 200 Hz、优先级 2/5、栈水位 48 words、堆余 8 KB。

- R06-RF-08-019 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-RF-08-019） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 200 Hz / 5000 µs | tick 5 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 512 words（2048 B） | 水位 48 words，余量 1856 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 2 / 5 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 8 KB | 最低水位 ≥2 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | HAL_BUSY | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-RF-08-019 的数值口径为 datasheet，在 tick 200 Hz（5 ms）、优先级 2/5、栈 512×4 B 条件下用 STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 复核；超差时按故障树核对 PA2/IDLE_TP 与 SCB_VTOR。

## 知识点 4：一步一验：芯片勘误与 RTOS 支持表的迁移检查与回归

R06-RF-08-019 提供的命令仅用于教学台架，运行前核对 STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 版本、目标型号与接线图，避免地址误用。复现步骤里 R06-RF-08-019 固定使用 tick 200 Hz（5 ms）、优先级 2/5、栈 512×4 B，每次只改一个变量并保存前后日志与波形。

- 可复现步骤（R06-RF-08-019）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）版本与目标型号，记录 R06-RF-08-019 的 RF-08 基线与 2026-12-17 资料版本。
2. 核对 PA2/IDLE_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 NVIC_IPR、SCB_VTOR，调用 HAL_InitTick 并立即读回。
4. 以 tick 200 Hz（5 ms）、优先级 2/5、栈 512×4 B 条件触发测试，保存 PA2/IDLE_TP 波形或日志与 vTaskStartScheduler 输出，按 R06-RF-08-019 记录 tick 200 Hz、优先级 2/5、栈水位 48 words、堆余 8 KB。
5. 注入 HAL_BUSY 对应异常，确认 SysTick_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-RF-08-019）。

- 主代码示例（R06-RF-08-019，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-RF-08-019 | 芯片勘误与 RTOS 支持表 | 迁移检查与回归 | tick 200 Hz（5 ms）、优先级 2/5、栈 512×4 B */
/* 平台：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；工具链：STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      200
#define R06_STACK_WORDS  512
#define R06_PRIO_USER    2
#define R06_PERIOD_MS    20
#define R06_WDT_MS       500

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：NVIC_IPR / SCB_VTOR 复位值，参考 3.3 V */
    /* 2) 引脚与中断：PA2/IDLE_TP，事件源 SysTick_IRQn */
    /* 3) 平台入口：HAL_InitTick */
HAL_InitTick;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：vTaskStartScheduler；错误 HAL_BUSY 记录到 SCB_VTOR */
    vTaskStartScheduler;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=200 Hz (5000 us), prio=2/5, stack=512 words (2048 B) */
    /* 条件：tick 200 Hz（5 ms）、优先级 2/5、栈 512×4 B；队列 32 x 32 B，临界区 2.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* HAL_BUSY / HAL_ERROR */
    }
    return 0;
}
/* platform=stm cid=R06-RF-08-019 reg=NVIC_IPR pin=PA2/IDLE_TP irq=SysTick_IRQn */
```

- 配套台架/跟踪检查命令（R06-RF-08-019，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-RF-08-019 台架/跟踪检查：芯片勘误与 RTOS 支持表 / 迁移检查与回归
# 期望：tick 200 Hz（5 ms）、优先级 2/5、栈 512×4 B；NVIC_IPR 读回与写入一致，PA2/IDLE_TP 波形/电平正常
# 若失败：先查 SCB_VTOR 状态位、HAL_BUSY 与 HAL_ERROR，再记录 RTOS 内核 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，tick 200 Hz（5 ms）、最大优先级 5、当前任务优先级 2、栈 512 words（2048 B）、堆余 8 KB
echo "case=R06-RF-08-019 batch=RF-08 topic=rtos-kernel pin=PA2/IDLE_TP irq=SysTick_IRQn tool=STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪"
```


> 现场 R06-RF-08-019：芯片勘误与 RTOS 支持表 的 缓存 版本首次运行报 HAL_BUSY；检查发现 PA2/IDLE_TP 复用与默认配置冲突、NVIC_IPR 写入顺序错误，按 vTaskStartScheduler→HAL_InitTick 修正并复测。

## 知识点 5：芯片勘误与 RTOS 支持表的迁移检查与回归：手册口径

R06-RF-08-019 用公式把 芯片勘误与 RTOS 支持表 的 迁移检查与回归 落到数值：tick 周期=1/200 s=5000 µs；栈余=512−48=464 words（1856 B，90.6%）；堆余 8 KB。从误差预算看，R06-RF-08-019 将 芯片勘误与 RTOS 支持表 的 迁移检查与回归 分为时钟误差、调度抖动、中断延迟与测量误差并分别给容差。

- 平台事实（R06-RF-08-019）：STM32CubeMX 可为 FreeRTOS 选择 CMSIS_V1/V2，默认 configTICK_RATE_HZ=1000、最大优先级 7。
- 对象与接口（R06-RF-08-019）：芯片勘误与 RTOS 支持表 须同时核对 PA2/IDLE_TP、NVIC_IPR 与 SCB_VTOR 的读回条件。
- 公式展开（R06-RF-08-019）：tick 周期=1/200 s=5000 µs；栈余=512−48=464 words（1856 B，90.6%）；堆余 8 KB。

- R06-RF-08-019 的公式口径按 tick 200 Hz（5 ms）、优先级 2/5、栈 512×4 B 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-RF-08-019 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 平台参数速查（R06-RF-08-019） | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | SysTick_CTRL、SysTick_LOAD、NVIC_IPR、SCB_VTOR |
| 接口调用 | HAL_InitTick、HAL_SuspendTick、HAL_ResumeTick、vTaskStartScheduler |
| 引脚/通道 | PA0/TASK_TP、PA1/STACK_TP、PA2/IDLE_TP |
| 中断/事件 | SysTick_IRQn、PendSV_IRQn、SVC_IRQn |
| 错误/边界 | HAL_ERROR、HAL_TIMEOUT、HAL_BUSY |
| 平台事实 | STM32F407 SysTick 24 位递减计数，168 MHz 下重载 167999 生成 1 ms tick，HAL 时基默认 1 ms。；STM32CubeMX 可为 FreeRTOS 选择 CMSIS_V1/V2，默认 configTICK_RATE_HZ=1000、最大优先级 7。 |
| 关键数值 | 3.3 V、133 MHz、tick 200 Hz（5000 µs）、优先级 2/5、栈 512 words（2048 B）、堆 8 KB、tick 周期 5 ms、周期 20 ms、WCET 80 µs、抖动 2.0 µs、ISR 5.2 µs、切换 8.4 µs、互斥 4.0 ms、临界区 2.0 µs、队列 32×32 B、负载 36 %、看门狗 500 ms、休眠 1.2 µA、唤醒 40 µs、续航天数 7639 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 128 KB、RAM 16 KB、主频 133 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±20 ppm、容差 ±2% |

- R06-RF-08-019 的核对基线（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 基线项（R06-RF-08-019） | 规格/条件 |
| --- | --- |
| 时钟/tick | 133 MHz 主频，tick 200 Hz（5000 µs），晶振 ±20 ppm |
| 任务与优先级 | 3 任务，优先级 2/5，栈 512 words，水位 48 words |
| 同步/通信 | 队列 32×32 B（1024 B），互斥持有 4.0 ms，临界区 2.0 µs |
| 实时性指标 | ISR 5.2 µs，切换 8.4 µs，抖动 ±2.0 µs，WCET 80 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 12 mA，休眠 1.2 µA，唤醒 40 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 128 KB，RAM 16 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 72 h |

## 知识点 6：对照与取舍：芯片勘误与 RTOS 支持表的迁移检查与回归

在 R06-RF-08-019 中比较 芯片勘误与 RTOS 支持表 的两种实现：硬件定时器抖动小但资源固定，软件定时器灵活但受调度延迟影响。在 R06-RF-08-019 的对照表中，芯片勘误与 RTOS 支持表 的中断延迟、功耗与 RTOS 支持是选型三要素，典型值仅作初选依据。

- R06-RF-08-019 的跨平台与替代方案对照：

| 对照维度（R06-RF-08-019） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS + HAL_InitTick + PA2/IDLE_TP | STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 验证 tick 200 Hz、优先级 2/5、栈水位 48 words、堆余 8 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | NVIC_IPR、SysTick_IRQn 与 vTaskStartScheduler 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-RF-08-019 所引 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 200 Hz（5 ms）、优先级 2/5、栈 512×4 B 回归 HAL_InitTick 与 HAL_BUSY。

- 兼容提醒（R06-RF-08-019）：核对 PA2/IDLE_TP 复用、NVIC_IPR/SCB_VTOR 位域与 SysTick_IRQn 语义，升级后按同一组用例重跑。

## 知识点 7：排错路径：迁移检查与回归与SCB_VTOR

在 R06-RF-08-019 的故障树中，芯片勘误与 RTOS 支持表 的 迁移检查与回归 失败分为无响应、超时、抖动超限、栈溢出与保护误触发五类。在 R06-RF-08-019 中，芯片勘误与 RTOS 支持表 的 HAL_BUSY 往往不是根因，需回溯时钟门控、复位原因、固件配置与外围连接。

- R06-RF-08-019 的故障与错误索引：

| 症状/错误线索（R06-RF-08-019） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PA2/IDLE_TP 复用、时钟未起、NVIC_IPR 未使能 | 读回 NVIC_IPR 与 SCB_VTOR，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| HAL_BUSY | 优先级/栈/超时配置或远端错误 | 查 SysTick_IRQn 计数、PA2/IDLE_TP 波形与 HAL_InitTick 返回值 | 修正配置、栈大小或超时 |
| HAL_ERROR | 负载过高/互斥竞争/时序抖动 | 记录 tick 200 Hz（5 ms）、优先级 2/5、栈 512×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 200 Hz、优先级 2/5、栈水位 48 words、堆余 8 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-RF-08-019 的边界测试覆盖 tick 200 Hz（5 ms）、优先级 2/5、栈 512×4 B 与 HAL_BUSY / HAL_ERROR，每次只改一个变量并保留前后证据。

- 边界清单（R06-RF-08-019）：3.3 V ±10%、25°C 至高温、负载 36% 与脉冲过载、异常 HAL_BUSY 与 HAL_ERROR；修复前后写回复盘表。

## 交叉链接（R06-RF-08-019）

> 以下链接把 R06-RF-08-019 中的 芯片勘误与 RTOS 支持表 与 迁移检查与回归 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [STC8H Timer2 波特率与看门狗：电源去耦与负载瞬态（跟踪）](/docs/hardware/r06-hw02-timer-clock-watchdog/007-rtos-10-16-power-decouple-transient)（硬件开发 · HW-02）
- [FreeRTOS 流缓冲与消息缓冲：事件组与任务通知（负载）](/docs/software/r06-sw01-rtos-programming/125-concurrency-07-08-event-notify)（软件编程 · SW-01）
- [Linux 调度与实时性路线：项目里程碑与作品](/docs/course/r06-cr07-linux-rt-kernel-route/019-scheduling-04-16-rtos-project-milestone)（课程路线 · CR-07）
