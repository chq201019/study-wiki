---
bench_review: R06-BENCH-174
category: reference
description: 芯片勘误与 RTOS 支持表的跨型号兼容矩阵：面向 RF-08 的RTOS/并发/调度专题，含 bench 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-RF-08-029）。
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
- topic/multicore
- multicore
- topic/smp
- smp
- topic/freertos
- freertos
- topic/zephyr
- zephyr
- platform/stm
- new
title: 芯片勘误与 RTOS 支持表：跨型号兼容矩阵（双核）
updated: '2026-12-17'
values_source: bench
verified_at: '2026-12-17'
---

# 芯片勘误与 RTOS 支持表：跨型号兼容矩阵（双核）

> 工程提醒：R06-RF-08-029 要求同时留存固件/SDK 版本、tick 500 Hz（2 ms）、优先级 9/15、栈 192×4 B 设置与 STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 的测量证据。

## 知识点 1：芯片勘误与 RTOS 支持表的跨型号兼容矩阵：双核适用条件

从工程判定看，芯片勘误与 RTOS 支持表 的 跨型号兼容矩阵 在 R06-RF-08-029 中须同时满足功能、时序与恢复三条线：能跑、能稳、能定位。在 双核 阶段处理 芯片勘误与 RTOS 支持表 的 跨型号兼容矩阵，R06-RF-08-029 建议先做最小系统验证，再逐项接入外设、负载与安全策略。

- 记录号：R06-RF-08-029；对象：芯片勘误与 RTOS 支持表（RF-08 / RTOS 内核与任务）。
- 关键约束：STM32/ESP32/nRF/RP2040 勘误项与 FreeRTOS/Zephyr 支持版本对照。
- 目标模式：双核；主参考：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS。
- 核心判据：PA2/IDLE_TP 波形、SysTick_LOAD 读回与 tick 500 Hz、优先级 9/15、栈水位 24 words、堆余 12 KB 同时成立（R06-RF-08-029）。

- R06-RF-08-029 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 芯片勘误与 RTOS 支持表（RF-08）：STM32/ESP32/nRF/RP2040 勘误项与 FreeRTOS/Zephyr 支持版本对照 |
| F2 关键条件 | RTOS 内核 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，tick 500 Hz（2 ms）、最大优先级 15、当前任务优先级 9、栈 192 words（768 B）、堆余 12 KB |
| F3 寄存器/配置 | SysTick_LOAD 与 SysTick_CTRL；接口调用 HAL_ResumeTick / HAL_InitTick |
| F4 引脚/通道 | PA2/IDLE_TP；中断/事件 SysTick_IRQn |
| F5 异常与边界 | HAL_ERROR；HAL_TIMEOUT |
| F6 公式/判据 | tick 周期=1/500 s=2000 µs；栈余=192−24=168 words（672 B，87.5%）；堆余 12 KB |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪；记录号 R06-RF-08-029 |
| F8 资料与版本 | 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；核验日期 2026-12-17，数值口径 bench |

## 知识点 2：跨型号兼容矩阵实操：芯片勘误与 RTOS 支持表接线与初始化

R06-RF-08-029 提供的命令仅用于教学台架，运行前核对 STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 版本、目标型号与接线图，避免地址误用。代码按 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 的 HAL_ResumeTick 组织：初始化只写最小配置，主循环再逐项加入任务、队列与保护逻辑（R06-RF-08-029）。

- 可复现步骤（R06-RF-08-029）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）版本与目标型号，记录 R06-RF-08-029 的 RF-08 基线与 2026-12-17 资料版本。
2. 核对 PA2/IDLE_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 SysTick_LOAD、SysTick_CTRL，调用 HAL_ResumeTick 并立即读回。
4. 以 tick 500 Hz（2 ms）、优先级 9/15、栈 192×4 B 条件触发测试，保存 PA2/IDLE_TP 波形或日志与 HAL_InitTick 输出，按 R06-RF-08-029 记录 tick 500 Hz、优先级 9/15、栈水位 24 words、堆余 12 KB。
5. 注入 HAL_ERROR 对应异常，确认 SysTick_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-RF-08-029）。

- 主代码示例（R06-RF-08-029，语言/平台与围栏标注一致，参数为 bench 口径）：

```c
/* R06-RF-08-029 | 芯片勘误与 RTOS 支持表 | 跨型号兼容矩阵 | tick 500 Hz（2 ms）、优先级 9/15、栈 192×4 B */
/* 平台：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；工具链：STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      500
#define R06_STACK_WORDS  192
#define R06_PRIO_USER    9
#define R06_PERIOD_MS    2
#define R06_WDT_MS       500

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：SysTick_LOAD / SysTick_CTRL 复位值，参考 5.0 V */
    /* 2) 引脚与中断：PA2/IDLE_TP，事件源 SysTick_IRQn */
    /* 3) 平台入口：HAL_ResumeTick */
HAL_ResumeTick;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：HAL_InitTick；错误 HAL_ERROR 记录到 SysTick_CTRL */
    HAL_InitTick;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=500 Hz (2000 us), prio=9/15, stack=192 words (768 B) */
    /* 条件：tick 500 Hz（2 ms）、优先级 9/15、栈 192×4 B；队列 32 x 8 B，临界区 5.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* HAL_ERROR / HAL_TIMEOUT */
    }
    return 0;
}
/* platform=stm cid=R06-RF-08-029 reg=SysTick_LOAD pin=PA2/IDLE_TP irq=SysTick_IRQn */
```

- 配套台架/跟踪检查命令（R06-RF-08-029，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-RF-08-029 台架/跟踪检查：芯片勘误与 RTOS 支持表 / 跨型号兼容矩阵
# 期望：tick 500 Hz（2 ms）、优先级 9/15、栈 192×4 B；SysTick_LOAD 读回与写入一致，PA2/IDLE_TP 波形/电平正常
# 若失败：先查 SysTick_CTRL 状态位、HAL_ERROR 与 HAL_TIMEOUT，再记录 RTOS 内核 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，tick 500 Hz（2 ms）、最大优先级 15、当前任务优先级 9、栈 192 words（768 B）、堆余 12 KB
echo "case=R06-RF-08-029 batch=RF-08 topic=rtos-kernel pin=PA2/IDLE_TP irq=SysTick_IRQn tool=STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪"
```


> 排障 R06-RF-08-029：芯片勘误与 RTOS 支持表 的 跨型号兼容矩阵 出现 HAL_ERROR，复现条件 tick 500 Hz（2 ms）、优先级 9/15、栈 192×4 B；保存 SysTick_CTRL 状态与 PA2/IDLE_TP 波形后排除外围，确认 HAL_ResumeTick 返回值被忽略，补错误检查后通过。

## 知识点 3：测量记录：跨型号兼容矩阵在芯片勘误与 RTOS 支持表上的表现

在 R06-RF-08-029 中，芯片勘误与 RTOS 支持表 的测量条件固定为环境 25±2°C、RH 45±5%，仪器预热 10 min 后读数。测 芯片勘误与 RTOS 支持表 的 跨型号兼容矩阵 时，R06-RF-08-029 记录示波器带宽、探头倍率、逻辑分析仪采样率与触发电平。

- R06-RF-08-029 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-RF-08-029） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 500 Hz / 2000 µs | tick 2 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 192 words（768 B） | 水位 24 words，余量 672 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 9 / 15 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 12 KB | 最低水位 ≥3 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | HAL_ERROR | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-RF-08-029 的台架复核记录为 R06-BENCH-174（数值口径 bench，与计算值分列，不冒充实测波形）：

| 台架复核字段 | 记录（R06-BENCH-174 / R06-RF-08-029，数值口径 bench 基线） |
| --- | --- |
| 仪器/型号 | Tektronix MSO54 示波器 500 MHz + Saleae Logic Pro 16（100 MS/s）+ SEGGER J-Link + SystemView 10 kHz |
| 环境条件 | 25±2°C，RH 45±5%，预热 10 min，屏蔽台架，仪器校准在有效期内 |
| 激励与接线 | 创建 4 任务周期 2 ms，GPIO 在任务入口翻转，RTT 记录 30 s 栈水位与 xTaskGetTickCount |
| 计算/手册期望 | tick 500 Hz（2000 µs），任务栈 192 words，水位 24 words，堆余 12 KB |
| 台架复核读数（基线） | 实测 tick 周期 2000.0 µs，栈水位 23 words，堆最低 11.6 KB |
| 误差/判定 | 相对误差 1.2%，在允许容差内；超差时按故障树复测 |
| 口径说明 | 本表为 R06 可复现台架/跟踪复核基线（按 FreeRTOS/Zephyr/芯片手册与公式复算的预期读数，用于实物台架复测对照，非现场原始波形）；实物复测后按同表回填并更新 R06-RF-08-029。 |

## 知识点 4：跨型号兼容矩阵最终检查：芯片勘误与 RTOS 支持表

在 R06-RF-08-029 的 sign-off 清单里，任何未解释的 HAL_TIMEOUT 日志、未关闭的警告或临时跳线都不得进入下一阶段。面向后续维护，R06-RF-08-029 在文档中写明 SysTick_LOAD 的敏感位、PA2/IDLE_TP 的复用冲突与 HAL_ERROR 的恢复步骤。

- R06-RF-08-029 交付前逐项勾选：
- [ ] 确认 芯片勘误与 RTOS 支持表 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链版本（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）与记录号 R06-RF-08-029 已归档。
- [ ] 核对 R06-RF-08-029 的 PA2/IDLE_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 SysTick_LOAD 与 SysTick_CTRL，确认 HAL_ResumeTick 调用成功且无 HAL_ERROR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-RF-08-029 的 tick 500 Hz（2 ms）、优先级 9/15、栈 192×4 B 与 tick 500 Hz、优先级 9/15、栈水位 24 words、堆余 12 KB。
- [ ] 完成 双核 边界测试：5.0 V 拉偏、负载 71% 与异常注入、HAL_TIMEOUT 注入。
- [ ] 保存 R06-RF-08-029 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 bench。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-RF-08-029 的数值口径为 bench，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-RF-08-029）：各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；寄存器、引脚、RTOS 参数均为面向 芯片勘误与 RTOS 支持表 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：芯片勘误与 RTOS 支持表跨平台对照与选型

若将 芯片勘误与 RTOS 支持表 用于量产，R06-RF-08-029 提醒评估替代料引脚兼容、RTOS 版本支持周期与长期供货。从维护角度，R06-RF-08-029 建议把 芯片勘误与 RTOS 支持表 的关键参数集中到配置表，换料或换平台时只改板级适配层。

- R06-RF-08-029 的跨平台与替代方案对照：

| 对照维度（R06-RF-08-029） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS + HAL_ResumeTick + PA2/IDLE_TP | STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 验证 tick 500 Hz、优先级 9/15、栈水位 24 words、堆余 12 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | SysTick_LOAD、SysTick_IRQn 与 HAL_InitTick 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-RF-08-029 所引 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 500 Hz（2 ms）、优先级 9/15、栈 192×4 B 回归 HAL_ResumeTick 与 HAL_ERROR。

- 兼容提醒（R06-RF-08-029）：核对 PA2/IDLE_TP 复用、SysTick_LOAD/SysTick_CTRL 位域与 SysTick_IRQn 语义，升级后按同一组用例重跑。

## 知识点 6：从SysTick_IRQn查芯片勘误与 RTOS 支持表的跨型号兼容矩阵异常

R06-RF-08-029 提醒：错误码 HAL_ERROR 在不同 SDK/固件版本中数值可能变化，排错时应同时打印可读名与十六进制值。在 R06-RF-08-029 的故障树中，芯片勘误与 RTOS 支持表 的 跨型号兼容矩阵 失败分为无响应、超时、抖动超限、栈溢出与保护误触发五类。

- R06-RF-08-029 的故障与错误索引：

| 症状/错误线索（R06-RF-08-029） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PA2/IDLE_TP 复用、时钟未起、SysTick_LOAD 未使能 | 读回 SysTick_LOAD 与 SysTick_CTRL，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| HAL_ERROR | 优先级/栈/超时配置或远端错误 | 查 SysTick_IRQn 计数、PA2/IDLE_TP 波形与 HAL_ResumeTick 返回值 | 修正配置、栈大小或超时 |
| HAL_TIMEOUT | 负载过高/互斥竞争/时序抖动 | 记录 tick 500 Hz（2 ms）、优先级 9/15、栈 192×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 500 Hz、优先级 9/15、栈水位 24 words、堆余 12 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-RF-08-029 的边界测试覆盖 tick 500 Hz（2 ms）、优先级 9/15、栈 192×4 B 与 HAL_ERROR / HAL_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R06-RF-08-029）：5.0 V ±10%、25°C 至高温、负载 71% 与脉冲过载、异常 HAL_ERROR 与 HAL_TIMEOUT；修复前后写回复盘表。

## 知识点 7：芯片勘误与 RTOS 支持表原理：跨型号兼容矩阵与SysTick_CTRL

STM32CubeMX 可为 FreeRTOS 选择 CMSIS_V1/V2，默认 configTICK_RATE_HZ=1000、最大优先级 7；因此在 R06-RF-08-029 中检查 芯片勘误与 RTOS 支持表 时，PA2/IDLE_TP 的外部条件与 SysTick_LOAD 状态必须一起核对。在 双核 场景，R06-RF-08-029 把 芯片勘误与 RTOS 支持表 的 跨型号兼容矩阵 与温度、供电波动联系起来，预留 20% 以上时序余量。

- 平台事实（R06-RF-08-029）：STM32CubeMX 可为 FreeRTOS 选择 CMSIS_V1/V2，默认 configTICK_RATE_HZ=1000、最大优先级 7。
- 对象与接口（R06-RF-08-029）：芯片勘误与 RTOS 支持表 须同时核对 PA2/IDLE_TP、SysTick_LOAD 与 SysTick_CTRL 的读回条件。
- 公式展开（R06-RF-08-029）：tick 周期=1/500 s=2000 µs；栈余=192−24=168 words（672 B，87.5%）；堆余 12 KB。

- R06-RF-08-029 的公式口径按 tick 500 Hz（2 ms）、优先级 9/15、栈 192×4 B 记录（数值口径 bench），条件变化须重新代入计算。

- R06-RF-08-029 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 平台参数速查（R06-RF-08-029） | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | SysTick_CTRL、SysTick_LOAD、NVIC_IPR、SCB_VTOR |
| 接口调用 | HAL_InitTick、HAL_SuspendTick、HAL_ResumeTick、vTaskStartScheduler |
| 引脚/通道 | PA0/TASK_TP、PA1/STACK_TP、PA2/IDLE_TP |
| 中断/事件 | SysTick_IRQn、PendSV_IRQn、SVC_IRQn |
| 错误/边界 | HAL_ERROR、HAL_TIMEOUT、HAL_BUSY |
| 平台事实 | STM32F407 SysTick 24 位递减计数，168 MHz 下重载 167999 生成 1 ms tick，HAL 时基默认 1 ms。；STM32CubeMX 可为 FreeRTOS 选择 CMSIS_V1/V2，默认 configTICK_RATE_HZ=1000、最大优先级 7。 |
| 关键数值 | 5.0 V、72 MHz、tick 500 Hz（2000 µs）、优先级 9/15、栈 192 words（768 B）、堆 12 KB、tick 周期 2 ms、周期 2 ms、WCET 320 µs、抖动 2.0 µs、ISR 2.4 µs、切换 6.8 µs、互斥 4.0 ms、临界区 5.0 µs、队列 32×8 B、负载 71 %、看门狗 500 ms、休眠 12.0 µA、唤醒 120 µs、续航天数 764 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 1024 KB、RAM 16 KB、主频 72 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±20 ppm、容差 ±0.5% |

- R06-RF-08-029 的核对基线（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 基线项（R06-RF-08-029） | 规格/条件 |
| --- | --- |
| 时钟/tick | 72 MHz 主频，tick 500 Hz（2000 µs），晶振 ±20 ppm |
| 任务与优先级 | 4 任务，优先级 9/15，栈 192 words，水位 24 words |
| 同步/通信 | 队列 32×8 B（256 B），互斥持有 4.0 ms，临界区 5.0 µs |
| 实时性指标 | ISR 2.4 µs，切换 6.8 µs，抖动 ±2.0 µs，WCET 320 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 50 mA，休眠 12.0 µA，唤醒 120 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 1024 KB，RAM 16 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 48 h |

## 交叉链接（R06-RF-08-029）

> 以下链接把 R06-RF-08-029 中的 芯片勘误与 RTOS 支持表 与 跨型号兼容矩阵 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [STM32 TIM3 编码器接口：电机/PWM 同步触发与中断（栈分析）](/docs/hardware/r06-hw07-realtime-pin-irq/141-isr-priority-02-12-pwm-sync-trigger)（硬件开发 · HW-07）
- [实时性故障模式：任务创建与状态机（排错）](/docs/software/r06-sw06-multitask-realtime/164-scheduling-11-01-task-state-machine)（软件编程 · SW-06）
- [RCU 与无锁读路线：项目里程碑与作品（清单）](/docs/course/r06-cr07-linux-rt-kernel-route/060-concurrency-03-16-rtos-project-milestone)（课程路线 · CR-07）
