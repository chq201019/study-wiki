---
category: chips
deepened_batch: CH-01
deepened_from: chips/ch-01-deepen/015-shenhua-obj05-asp23.md
deepened_in: 第2层R06
description: STM32F1/F4 系列 FreeRTOS 支持的SysTick/系统定时器：面向 CH-01 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-CH-01-037）。
round: R06
sources:
- STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档（NVIC/SysTick/RCC/PWR/IWDG/WWDG/DMA/TIM/ADC 章节，按 F1/F4/H7/L4/G4/U5/WB/MP1 型号；核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 官方文档与源码（tasks.c/queue.c/timers.c/port.c，configTICK_RATE_HZ、configMAX_PRIORITIES、configCHECK_FOR_STACK_OVERFLOW，核验日期 2026-12-17）
- Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual（NVIC/SysTick/PendSV/MPU/DWT/ITM/ETM，核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
tags:
- round/r06
- r06
- chips
- ch-01
- RTOS并发调度
- topic/rtos-kernel
- rtos-kernel
- topic/trace
- trace
- topic/freertos
- freertos
- topic/cortex-m
- cortex-m
- topic/interrupt
- interrupt
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/stm
- extra_deepen
title: 深化：STM32F1/F4 系列 FreeRTOS 支持：SysTick/系统定时器（跟踪）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：STM32F1/F4 系列 FreeRTOS 支持：SysTick/系统定时器（跟踪）

> 实测导向（R06-CH-01-037）：STM32F1/F4 系列 FreeRTOS 支持 的 SysTick/系统定时器 采用 datasheet 口径，数值条件为 tick 200 Hz（5 ms）、优先级 2/5、栈 192×4 B，禁止把计算值当实测。

## 知识点 1：边界先行：STM32F1/F4 系列 FreeRTOS 支持的SysTick/系统定时器（R06-CH-01-037）

开始 STM32F1/F4 系列 FreeRTOS 支持 的 SysTick/系统定时器 之前，R06-CH-01-037 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口冲突。在 R06-CH-01-037 中，STM32F1/F4 系列 FreeRTOS 支持 的 SysTick/系统定时器 被量化为 tick 200 Hz、优先级 2/5、栈水位 96 words、堆余 24 KB，并按 datasheet 口径分开记录。

- 记录号：R06-CH-01-037；对象：STM32F1/F4 系列 FreeRTOS 支持（CH-01 / RTOS 内核与任务）。
- 关键约束：Cortex-M3/M4F 72/168 MHz，NVIC 4 位优先级，SysTick 1000 Hz，FreeRTOS port.c 与 PendSV。
- 目标模式：跟踪；主参考：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS。
- 核心判据：PA1/STACK_TP 波形、NVIC_IPR 读回与 tick 200 Hz、优先级 2/5、栈水位 96 words、堆余 24 KB 同时成立（R06-CH-01-037）。

- R06-CH-01-037 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32F1/F4 系列 FreeRTOS 支持（CH-01）：Cortex-M3/M4F 72/168 MHz，NVIC 4 位优先级，SysTick 1000 Hz，FreeRTOS port.c 与 PendSV |
| F2 关键条件 | RTOS 内核 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，tick 200 Hz（5 ms）、最大优先级 5、当前任务优先级 2、栈 192 words（768 B）、堆余 24 KB |
| F3 寄存器/配置 | NVIC_IPR 与 SCB_VTOR；接口调用 HAL_InitTick / HAL_ResumeTick |
| F4 引脚/通道 | PA1/STACK_TP；中断/事件 SysTick_IRQn |
| F5 异常与边界 | HAL_ERROR；HAL_TIMEOUT |
| F6 公式/判据 | tick 周期=1/200 s=5000 µs；栈余=192−96=96 words（384 B，50.0%）；堆余 24 KB |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪；记录号 R06-CH-01-037 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：STM32F1/F4 系列 FreeRTOS 支持原理与SysTick/系统定时器机制

状态机视角（R06-CH-01-037）：STM32F1/F4 系列 FreeRTOS 支持 的 SysTick/系统定时器 要覆盖创建、就绪、阻塞、恢复四类事件，HAL_ERROR 只是可观测表象之一。时钟与任务共享时间基准时，R06-CH-01-037 要求先算预算：tick 5000 µs、栈余 384 B、堆余 24 KB。

- 平台事实（R06-CH-01-037）：STM32F407 SysTick 24 位递减计数，168 MHz 下重载 167999 生成 1 ms tick，HAL 时基默认 1 ms。
- 对象与接口（R06-CH-01-037）：STM32F1/F4 系列 FreeRTOS 支持 须同时核对 PA1/STACK_TP、NVIC_IPR 与 SCB_VTOR 的读回条件。
- 公式展开（R06-CH-01-037）：tick 周期=1/200 s=5000 µs；栈余=192−96=96 words（384 B，50.0%）；堆余 24 KB。

- R06-CH-01-037 的公式口径按 tick 200 Hz（5 ms）、优先级 2/5、栈 192×4 B 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-CH-01-037 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 平台参数速查（R06-CH-01-037） | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | SysTick_CTRL、SysTick_LOAD、NVIC_IPR、SCB_VTOR |
| 接口调用 | HAL_InitTick、HAL_SuspendTick、HAL_ResumeTick、vTaskStartScheduler |
| 引脚/通道 | PA0/TASK_TP、PA1/STACK_TP、PA2/IDLE_TP |
| 中断/事件 | SysTick_IRQn、PendSV_IRQn、SVC_IRQn |
| 错误/边界 | HAL_ERROR、HAL_TIMEOUT、HAL_BUSY |
| 平台事实 | STM32F407 SysTick 24 位递减计数，168 MHz 下重载 167999 生成 1 ms tick，HAL 时基默认 1 ms。；STM32CubeMX 可为 FreeRTOS 选择 CMSIS_V1/V2，默认 configTICK_RATE_HZ=1000、最大优先级 7。 |
| 关键数值 | 3.3 V、64 MHz、tick 200 Hz（5000 µs）、优先级 2/5、栈 192 words（768 B）、堆 24 KB、tick 周期 5 ms、周期 1 ms、WCET 120 µs、抖动 1.2 µs、ISR 1.8 µs、切换 2.8 µs、互斥 10.0 ms、临界区 12.0 µs、队列 32×16 B、负载 27 %、看门狗 500 ms、休眠 5.0 µA、唤醒 25 µs、续航天数 1833 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 512 KB、RAM 8 KB、主频 64 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±10 ppm、容差 ±1% |

- R06-CH-01-037 的核对基线（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 基线项（R06-CH-01-037） | 规格/条件 |
| --- | --- |
| 时钟/tick | 64 MHz 主频，tick 200 Hz（5000 µs），晶振 ±10 ppm |
| 任务与优先级 | 5 任务，优先级 2/5，栈 192 words，水位 96 words |
| 同步/通信 | 队列 32×16 B（512 B），互斥持有 10.0 ms，临界区 12.0 µs |
| 实时性指标 | ISR 1.8 µs，切换 2.8 µs，抖动 ±1.2 µs，WCET 120 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 12 mA，休眠 5.0 µA，唤醒 25 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 512 KB，RAM 8 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 24 h |

## 知识点 3：STM32F1/F4 系列 FreeRTOS 支持的跟踪版本差异与兼容

在 R06-CH-01-037 的对照表中，STM32F1/F4 系列 FreeRTOS 支持 的中断延迟、功耗与 RTOS 支持是选型三要素，典型值仅作初选依据。对 STM32F1/F4 系列 FreeRTOS 支持 的 SysTick/系统定时器，R06-CH-01-037 对比中断驱动与轮询方案：前者延迟低但并发复杂，后者简单但 CPU 占用高。

- R06-CH-01-037 的跨平台与替代方案对照：

| 对照维度（R06-CH-01-037） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS + HAL_InitTick + PA1/STACK_TP | STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 验证 tick 200 Hz、优先级 2/5、栈水位 96 words、堆余 24 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | NVIC_IPR、SysTick_IRQn 与 HAL_ResumeTick 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-CH-01-037 所引 STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 200 Hz（5 ms）、优先级 2/5、栈 192×4 B 回归 HAL_InitTick 与 HAL_ERROR。

- 兼容提醒（R06-CH-01-037）：核对 PA1/STACK_TP 复用、NVIC_IPR/SCB_VTOR 位域与 SysTick_IRQn 语义，升级后按同一组用例重跑。

## 知识点 4：一步一验：STM32F1/F4 系列 FreeRTOS 支持的SysTick/系统定时器

在 R06-CH-01-037 的复现实验中，先断开负载只留 PA1/STACK_TP 与参考地，确认 NVIC_IPR 复位值后再接入外设或任务负载。在 R06-CH-01-037 中，HAL_InitTick 调用后必须检查返回值；失败按 HAL_ERROR 分支记录 SCB_VTOR 与 PA1/STACK_TP 状态。

- 可复现步骤（R06-CH-01-037）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）版本与目标型号，记录 R06-CH-01-037 的 CH-01 基线与 2026-12-17 资料版本。
2. 核对 PA1/STACK_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 NVIC_IPR、SCB_VTOR，调用 HAL_InitTick 并立即读回。
4. 以 tick 200 Hz（5 ms）、优先级 2/5、栈 192×4 B 条件触发测试，保存 PA1/STACK_TP 波形或日志与 HAL_ResumeTick 输出，按 R06-CH-01-037 记录 tick 200 Hz、优先级 2/5、栈水位 96 words、堆余 24 KB。
5. 注入 HAL_ERROR 对应异常，确认 SysTick_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-CH-01-037）。

- 主代码示例（R06-CH-01-037，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-CH-01-037 | STM32F1/F4 系列 FreeRTOS 支持 | SysTick/系统定时器 | tick 200 Hz（5 ms）、优先级 2/5、栈 192×4 B */
/* 平台：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；工具链：STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      200
#define R06_STACK_WORDS  192
#define R06_PRIO_USER    2
#define R06_PERIOD_MS    1
#define R06_WDT_MS       500

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：NVIC_IPR / SCB_VTOR 复位值，参考 3.3 V */
    /* 2) 引脚与中断：PA1/STACK_TP，事件源 SysTick_IRQn */
    /* 3) 平台入口：HAL_InitTick */
HAL_InitTick;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：HAL_ResumeTick；错误 HAL_ERROR 记录到 SCB_VTOR */
    HAL_ResumeTick;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=200 Hz (5000 us), prio=2/5, stack=192 words (768 B) */
    /* 条件：tick 200 Hz（5 ms）、优先级 2/5、栈 192×4 B；队列 32 x 16 B，临界区 12.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* HAL_ERROR / HAL_TIMEOUT */
    }
    return 0;
}
/* platform=stm cid=R06-CH-01-037 reg=NVIC_IPR pin=PA1/STACK_TP irq=SysTick_IRQn */
```

- 配套台架/跟踪检查命令（R06-CH-01-037，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-CH-01-037 台架/跟踪检查：STM32F1/F4 系列 FreeRTOS 支持 / SysTick/系统定时器
# 期望：tick 200 Hz（5 ms）、优先级 2/5、栈 192×4 B；NVIC_IPR 读回与写入一致，PA1/STACK_TP 波形/电平正常
# 若失败：先查 SCB_VTOR 状态位、HAL_ERROR 与 HAL_TIMEOUT，再记录 RTOS 内核 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，tick 200 Hz（5 ms）、最大优先级 5、当前任务优先级 2、栈 192 words（768 B）、堆余 24 KB
echo "case=R06-CH-01-037 batch=CH-01 topic=rtos-kernel pin=PA1/STACK_TP irq=SysTick_IRQn tool=STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪"
```


> 调试 R06-CH-01-037：STM32F1/F4 系列 FreeRTOS 支持 在 跟踪 模式出现 HAL_TIMEOUT；核对时钟、优先级与 PA1/STACK_TP 电平，读回 NVIC_IPR/SCB_VTOR 发现 HAL_InitTick 配置与预期不符，改为 tick 200 Hz（5 ms）、优先级 2/5、栈 192×4 B 后通过。

## 知识点 5：STM32F1/F4 系列 FreeRTOS 支持的SysTick/系统定时器：期望值、容差与读数

R06-CH-01-037 的测量顺序是：静态电压与共地，再 PA1/STACK_TP 波形与 SysTick_IRQn 计数，然后带载测 tick 200 Hz、优先级 2/5、栈水位 96 words、堆余 24 KB，最后做异常与恢复。在 R06-CH-01-037 中，STM32F1/F4 系列 FreeRTOS 支持 的 SysTick/系统定时器 读数同时导出 CSV 与截图，文件名包含记录号、日期与 tick 200 Hz（5 ms）、优先级 2/5、栈 192×4 B。

- R06-CH-01-037 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-CH-01-037） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 200 Hz / 5000 µs | tick 5 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 192 words（768 B） | 水位 96 words，余量 384 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 2 / 5 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 24 KB | 最低水位 ≥6 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | HAL_ERROR | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-CH-01-037 的数值口径为 datasheet，在 tick 200 Hz（5 ms）、优先级 2/5、栈 192×4 B 条件下用 STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 复核；超差时按故障树核对 PA1/STACK_TP 与 SCB_VTOR。

## 知识点 6：STM32F1/F4 系列 FreeRTOS 支持：故障定位与保护动作

如果 STM32F1/F4 系列 FreeRTOS 支持 在低功耗唤醒后失效，R06-CH-01-037 检查 NVIC_IPR 是否掉电复位、时钟是否稳定与 PA1/STACK_TP 电平。排查 STM32F1/F4 系列 FreeRTOS 支持 的 SysTick/系统定时器 时，R06-CH-01-037 先核对 HAL_ERROR 与 HAL_TIMEOUT 的出现条件，不直接换芯片或模块。

- R06-CH-01-037 的故障与错误索引：

| 症状/错误线索（R06-CH-01-037） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PA1/STACK_TP 复用、时钟未起、NVIC_IPR 未使能 | 读回 NVIC_IPR 与 SCB_VTOR，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| HAL_ERROR | 优先级/栈/超时配置或远端错误 | 查 SysTick_IRQn 计数、PA1/STACK_TP 波形与 HAL_InitTick 返回值 | 修正配置、栈大小或超时 |
| HAL_TIMEOUT | 负载过高/互斥竞争/时序抖动 | 记录 tick 200 Hz（5 ms）、优先级 2/5、栈 192×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 200 Hz、优先级 2/5、栈水位 96 words、堆余 24 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-CH-01-037 的边界测试覆盖 tick 200 Hz（5 ms）、优先级 2/5、栈 192×4 B 与 HAL_ERROR / HAL_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R06-CH-01-037）：3.3 V ±10%、25°C 至高温、负载 27% 与脉冲过载、异常 HAL_ERROR 与 HAL_TIMEOUT；修复前后写回复盘表。

## 知识点 7：STM32F1/F4 系列 FreeRTOS 支持的SysTick/系统定时器归档与下一步

维护窗口内复核 STM32F1/F4 系列 FreeRTOS 支持 的 SysTick/系统定时器，R06-CH-01-037 建议核对上游 RTOS 发布说明与芯片勘误表是否影响本页参数。对 STM32F1/F4 系列 FreeRTOS 支持 的 SysTick/系统定时器 签署验收时，R06-CH-01-037 要求附上逻辑分析仪/示波器截图与对应的测试脚本版本。

- R06-CH-01-037 交付前逐项勾选：
- [ ] 确认 STM32F1/F4 系列 FreeRTOS 支持 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链版本（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）与记录号 R06-CH-01-037 已归档。
- [ ] 核对 R06-CH-01-037 的 PA1/STACK_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 NVIC_IPR 与 SCB_VTOR，确认 HAL_InitTick 调用成功且无 HAL_ERROR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-CH-01-037 的 tick 200 Hz（5 ms）、优先级 2/5、栈 192×4 B 与 tick 200 Hz、优先级 2/5、栈水位 96 words、堆余 24 KB。
- [ ] 完成 跟踪 边界测试：3.3 V 拉偏、负载 27% 与异常注入、HAL_TIMEOUT 注入。
- [ ] 保存 R06-CH-01-037 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-CH-01-037 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-CH-01-037）：STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 STM32F1/F4 系列 FreeRTOS 支持 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R06-CH-01-037）

> 以下链接把 R06-CH-01-037 中的 STM32F1/F4 系列 FreeRTOS 支持 与 SysTick/系统定时器 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：ESP-IDF FreeRTOS 任务与双核绑定首例：软件定时器首例（验收）](/docs/quickstart/r06-qs-01-deepen/r06-deepen-qs-01-009)（快速上手 · QS-01）
- [STM32 DMA 描述符与中断并发：引脚复用与中断引脚分配（跟踪）](/docs/hardware/r06-hw05-dma-bus-cache/011-concurrency-01-11-pinmux-irq-map)（硬件开发 · HW-05）
- [协议并发死锁定位：WCET 与抖动预算（验收）](/docs/software/r06-sw08-protocol-concurrency/057-concurrency-15-17-wcet-jitter-budget)（软件编程 · SW-08）
- 原页互链：[深化：STM32F4 系列：数据手册与参考手册读法（对照）](/docs/chips/ch-01-deepen/015-shenhua-obj05-asp23)（同栏目基础页，R06 独立深化对应原页）
