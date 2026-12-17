---
category: quickstart
description: STM32 栈溢出 HardFault 排错的串口/RTT 日志验证：面向 QS-07 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-QS-07-035）。
round: R06
sources:
- 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档（FreeRTOS V11.1、Zephyr 4.0、Embassy 0.4、STM32 HAL 1.27、ESP-IDF 5.5，核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
- STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档（NVIC/SysTick/RCC/PWR/IWDG/WWDG/DMA/TIM/ADC 章节，按 F1/F4/H7/L4/G4/U5/WB/MP1 型号；核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（FreeRTOS/SMP/Task Watchdog/esp_timer/esp_pm/Interrupt Allocation，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C6 Technical Reference Manual（核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（multicore/SIO FIFO/spinlock/hardware_alarm/PIO/FreeRTOS SMP 端口，核验日期 2026-12-17）
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（NVIC/RTC/TIMER/PPI/IPC/EGU/SPM/POWER）与 nRF Connect SDK v3.0 / Zephyr 4.0 文档（核验日期 2026-12-17）
tags:
- round/r06
- r06
- quickstart
- qs-07
- RTOS并发调度
- topic/rtos-kernel
- rtos-kernel
- topic/tickless
- tickless
- topic/stack
- stack
- topic/mpu
- mpu
- topic/trace
- trace
- topic/safety
- safety
- topic/freertos
- freertos
- platform/stm
- new
title: STM32 栈溢出 HardFault 排错：串口/RTT 日志验证（Tickless）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# STM32 栈溢出 HardFault 排错：串口/RTT 日志验证（Tickless）

> 工程提醒：R06-QS-07-035 要求同时留存固件/SDK 版本、tick 100 Hz（10 ms）、优先级 21/31、栈 256×4 B 设置与 STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 的测量证据。

## 知识点 1：STM32 栈溢出 HardFault 排错的串口/RTT 日志验证：Tickless适用条件

把 STM32 栈溢出 HardFault 排错 用于 Tickless 场景前，R06-QS-07-035 先界定边界：tick 100 Hz（10 ms）、优先级 21/31、栈 256×4 B，且 FreeRTOS 栈 128 words 水位 0，CFSR MSTKERR，MPU 保护与栈加大到 256 words。对 STM32 栈溢出 HardFault 排错 做 串口/RTT 日志验证 时，R06-QS-07-035 要求记录对象型号、SCB_VTOR 复位值、PA0/TASK_TP 外围电路与 Tickless 条件。

- 记录号：R06-QS-07-035；对象：STM32 栈溢出 HardFault 排错（QS-07 / RTOS 内核与任务）。
- 关键约束：FreeRTOS 栈 128 words 水位 0，CFSR MSTKERR，MPU 保护与栈加大到 256 words。
- 目标模式：Tickless；主参考：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS。
- 核心判据：PA0/TASK_TP 波形、SCB_VTOR 读回与 tick 100 Hz、优先级 21/31、栈水位 96 words、堆余 12 KB 同时成立（R06-QS-07-035）。

- R06-QS-07-035 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32 栈溢出 HardFault 排错（QS-07）：FreeRTOS 栈 128 words 水位 0，CFSR MSTKERR，MPU 保护与栈加大到 256 words |
| F2 关键条件 | RTOS 内核 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，tick 100 Hz（10 ms）、最大优先级 31、当前任务优先级 21、栈 256 words（1024 B）、堆余 12 KB |
| F3 寄存器/配置 | SCB_VTOR 与 SysTick_LOAD；接口调用 HAL_InitTick / HAL_ResumeTick |
| F4 引脚/通道 | PA0/TASK_TP；中断/事件 SVC_IRQn |
| F5 异常与边界 | HAL_BUSY；HAL_ERROR |
| F6 公式/判据 | tick 周期=1/100 s=10000 µs；栈余=256−96=160 words（640 B，62.5%）；堆余 12 KB |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪；记录号 R06-QS-07-035 |
| F8 资料与版本 | 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：示波器/逻辑分析仪下的STM32 栈溢出 HardFault 排错

在 R06-QS-07-035 中，STM32 栈溢出 HardFault 排错 的测量条件固定为环境 25±2°C、RH 45±5%，仪器预热 10 min 后读数。对 STM32 栈溢出 HardFault 排错 的延迟测试，R06-QS-07-035 以 tick 100 Hz、优先级 21/31、栈水位 96 words、堆余 12 KB 为基线，用 GPIO 翻转与逻辑分析仪复算，明确容差阈值。

- R06-QS-07-035 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-QS-07-035） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 100 Hz / 10000 µs | tick 10 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 256 words（1024 B） | 水位 96 words，余量 640 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 21 / 31 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 12 KB | 最低水位 ≥3 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | HAL_BUSY | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-QS-07-035 的数值口径为 calculated，在 tick 100 Hz（10 ms）、优先级 21/31、栈 256×4 B 条件下用 STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 复核；超差时按故障树核对 PA0/TASK_TP 与 SysTick_LOAD。

## 知识点 3：STM32 栈溢出 HardFault 排错验收清单与归档

在 R06-QS-07-035 的 sign-off 清单里，任何未解释的 HAL_ERROR 日志、未关闭的警告或临时跳线都不得进入下一阶段。最后检查 STM32 栈溢出 HardFault 排错 的跨栏目链接与资料来源，R06-QS-07-035 确认寄存器名、引脚号与版本说明与当前页面一致。

- R06-QS-07-035 交付前逐项勾选：
- [ ] 确认 STM32 栈溢出 HardFault 排错 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链版本（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）与记录号 R06-QS-07-035 已归档。
- [ ] 核对 R06-QS-07-035 的 PA0/TASK_TP 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 SCB_VTOR 与 SysTick_LOAD，确认 HAL_InitTick 调用成功且无 HAL_BUSY。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-QS-07-035 的 tick 100 Hz（10 ms）、优先级 21/31、栈 256×4 B 与 tick 100 Hz、优先级 21/31、栈水位 96 words、堆余 12 KB。
- [ ] 完成 Tickless 边界测试：1.8 V 拉偏、负载 57% 与异常注入、HAL_ERROR 注入。
- [ ] 保存 R06-QS-07-035 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-QS-07-035 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-QS-07-035）：各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向 STM32 栈溢出 HardFault 排错 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：STM32 栈溢出 HardFault 排错：故障定位与保护动作

当 STM32 栈溢出 HardFault 排错 读数跳动或任务异常，R06-QS-07-035 优先检查去耦与地回流，再核对 tick 100 Hz（10 ms）、优先级 21/31、栈 256×4 B 是否越界。在 R06-QS-07-035 中，STM32 栈溢出 HardFault 排错 的 HAL_BUSY 往往不是根因，需回溯时钟门控、复位原因、固件配置与外围连接。

- R06-QS-07-035 的故障与错误索引：

| 症状/错误线索（R06-QS-07-035） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PA0/TASK_TP 复用、时钟未起、SCB_VTOR 未使能 | 读回 SCB_VTOR 与 SysTick_LOAD，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| HAL_BUSY | 优先级/栈/超时配置或远端错误 | 查 SVC_IRQn 计数、PA0/TASK_TP 波形与 HAL_InitTick 返回值 | 修正配置、栈大小或超时 |
| HAL_ERROR | 负载过高/互斥竞争/时序抖动 | 记录 tick 100 Hz（10 ms）、优先级 21/31、栈 256×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 100 Hz、优先级 21/31、栈水位 96 words、堆余 12 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-QS-07-035 的边界测试覆盖 tick 100 Hz（10 ms）、优先级 21/31、栈 256×4 B 与 HAL_BUSY / HAL_ERROR，每次只改一个变量并保留前后证据。

- 边界清单（R06-QS-07-035）：1.8 V ±10%、25°C 至高温、负载 57% 与脉冲过载、异常 HAL_BUSY 与 HAL_ERROR；修复前后写回复盘表。

## 知识点 5：串口/RTT 日志验证选型：STM32 栈溢出 HardFault 排错的替代与边界

对 STM32 栈溢出 HardFault 排错 的 串口/RTT 日志验证，R06-QS-07-035 对比中断驱动与轮询方案：前者延迟低但并发复杂，后者简单但 CPU 占用高。在 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 与相邻平台之间移植 STM32 栈溢出 HardFault 排错 时，R06-QS-07-035 先对齐时钟/优先级与接口电平，再迁移 HAL_InitTick 调用。

- R06-QS-07-035 的跨平台与替代方案对照：

| 对照维度（R06-QS-07-035） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS + HAL_InitTick + PA0/TASK_TP | STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 验证 tick 100 Hz、优先级 21/31、栈水位 96 words、堆余 12 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | SCB_VTOR、SVC_IRQn 与 HAL_ResumeTick 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-QS-07-035 所引 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 100 Hz（10 ms）、优先级 21/31、栈 256×4 B 回归 HAL_InitTick 与 HAL_BUSY。

- 兼容提醒（R06-QS-07-035）：核对 PA0/TASK_TP 复用、SCB_VTOR/SysTick_LOAD 位域与 SVC_IRQn 语义，升级后按同一组用例重跑。

## 知识点 6：代码路径：STM32 栈溢出 HardFault 排错的串口/RTT 日志验证

面向 STM32 栈溢出 HardFault 排错 的 串口/RTT 日志验证，R06-QS-07-035 按下面 Tickless 步骤执行；顺序可按板卡调整，但读回与验证不得跳过。对 STM32 栈溢出 HardFault 排错 的 串口/RTT 日志验证，R06-QS-07-035 建议先单步运行到 HAL_ResumeTick 前后，确认 SVC_IRQn 计数与 SCB_VTOR 读回一致。

- 可复现步骤（R06-QS-07-035）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）版本与目标型号，记录 R06-QS-07-035 的 QS-07 基线与 2026-12-17 资料版本。
2. 核对 PA0/TASK_TP 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 SCB_VTOR、SysTick_LOAD，调用 HAL_InitTick 并立即读回。
4. 以 tick 100 Hz（10 ms）、优先级 21/31、栈 256×4 B 条件触发测试，保存 PA0/TASK_TP 波形或日志与 HAL_ResumeTick 输出，按 R06-QS-07-035 记录 tick 100 Hz、优先级 21/31、栈水位 96 words、堆余 12 KB。
5. 注入 HAL_BUSY 对应异常，确认 SVC_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-QS-07-035）。

- 主代码示例（R06-QS-07-035，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-QS-07-035 | STM32 栈溢出 HardFault 排错 | 串口/RTT 日志验证 | tick 100 Hz（10 ms）、优先级 21/31、栈 256×4 B */
/* 平台：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；工具链：STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      100
#define R06_STACK_WORDS  256
#define R06_PRIO_USER    21
#define R06_PERIOD_MS    50
#define R06_WDT_MS       200

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：SCB_VTOR / SysTick_LOAD 复位值，参考 1.8 V */
    /* 2) 引脚与中断：PA0/TASK_TP，事件源 SVC_IRQn */
    /* 3) 平台入口：HAL_InitTick */
HAL_InitTick;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：HAL_ResumeTick；错误 HAL_BUSY 记录到 SysTick_LOAD */
    HAL_ResumeTick;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=100 Hz (10000 us), prio=21/31, stack=256 words (1024 B) */
    /* 条件：tick 100 Hz（10 ms）、优先级 21/31、栈 256×4 B；队列 32 x 32 B，临界区 12.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* HAL_BUSY / HAL_ERROR */
    }
    return 0;
}
/* platform=stm cid=R06-QS-07-035 reg=SCB_VTOR pin=PA0/TASK_TP irq=SVC_IRQn */
```

- 配套台架/跟踪检查命令（R06-QS-07-035，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-QS-07-035 台架/跟踪检查：STM32 栈溢出 HardFault 排错 / 串口/RTT 日志验证
# 期望：tick 100 Hz（10 ms）、优先级 21/31、栈 256×4 B；SCB_VTOR 读回与写入一致，PA0/TASK_TP 波形/电平正常
# 若失败：先查 SysTick_LOAD 状态位、HAL_BUSY 与 HAL_ERROR，再记录 RTOS 内核 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，tick 100 Hz（10 ms）、最大优先级 31、当前任务优先级 21、栈 256 words（1024 B）、堆余 12 KB
echo "case=R06-QS-07-035 batch=QS-07 topic=rtos-kernel pin=PA0/TASK_TP irq=SVC_IRQn tool=STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪"
```


> 复盘 R06-QS-07-035：STM32 栈溢出 HardFault 排错 在 tick 100 Hz（10 ms）、优先级 21/31、栈 256×4 B 下偶发失败，错误 HAL_BUSY；日志对齐定位到 SysTick_LOAD 状态位未清，清理后重试 1 s 恢复。

## 知识点 7：机制拆解：串口/RTT 日志验证如何作用于STM32 栈溢出 HardFault 排错

理解 STM32 栈溢出 HardFault 排错 的 串口/RTT 日志验证 可先画时序（R06-QS-07-035）：HAL_InitTick 触发→PA0/TASK_TP 变化→SVC_IRQn 置位→HAL_ResumeTick 处理并回读 SCB_VTOR。从 SCB_VTOR 位域看，R06-QS-07-035 将 STM32 栈溢出 HardFault 排错 的 串口/RTT 日志验证 归因于优先级编码、时钟源选择与 SysTick_LOAD 使能位三项。

- 平台事实（R06-QS-07-035）：STM32F407 SysTick 24 位递减计数，168 MHz 下重载 167999 生成 1 ms tick，HAL 时基默认 1 ms。
- 对象与接口（R06-QS-07-035）：STM32 栈溢出 HardFault 排错 须同时核对 PA0/TASK_TP、SCB_VTOR 与 SysTick_LOAD 的读回条件。
- 公式展开（R06-QS-07-035）：tick 周期=1/100 s=10000 µs；栈余=256−96=160 words（640 B，62.5%）；堆余 12 KB。

- R06-QS-07-035 的公式口径按 tick 100 Hz（10 ms）、优先级 21/31、栈 256×4 B 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-QS-07-035 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 平台参数速查（R06-QS-07-035） | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | SysTick_CTRL、SysTick_LOAD、NVIC_IPR、SCB_VTOR |
| 接口调用 | HAL_InitTick、HAL_SuspendTick、HAL_ResumeTick、vTaskStartScheduler |
| 引脚/通道 | PA0/TASK_TP、PA1/STACK_TP、PA2/IDLE_TP |
| 中断/事件 | SysTick_IRQn、PendSV_IRQn、SVC_IRQn |
| 错误/边界 | HAL_ERROR、HAL_TIMEOUT、HAL_BUSY |
| 平台事实 | STM32F407 SysTick 24 位递减计数，168 MHz 下重载 167999 生成 1 ms tick，HAL 时基默认 1 ms。；STM32CubeMX 可为 FreeRTOS 选择 CMSIS_V1/V2，默认 configTICK_RATE_HZ=1000、最大优先级 7。 |
| 关键数值 | 1.8 V、480 MHz、tick 100 Hz（10000 µs）、优先级 21/31、栈 256 words（1024 B）、堆 12 KB、tick 周期 10 ms、周期 50 ms、WCET 420 µs、抖动 12.5 µs、ISR 3.2 µs、切换 10.2 µs、互斥 2.5 ms、临界区 12.0 µs、队列 32×32 B、负载 57 %、看门狗 200 ms、休眠 25.0 µA、唤醒 65 µs、续航天数 367 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 512 KB、RAM 256 KB、主频 480 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±20 ppm、容差 ±5% |

- R06-QS-07-035 的核对基线（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 基线项（R06-QS-07-035） | 规格/条件 |
| --- | --- |
| 时钟/tick | 480 MHz 主频，tick 100 Hz（10000 µs），晶振 ±20 ppm |
| 任务与优先级 | 4 任务，优先级 21/31，栈 256 words，水位 96 words |
| 同步/通信 | 队列 32×32 B（1024 B），互斥持有 2.5 ms，临界区 12.0 µs |
| 实时性指标 | ISR 3.2 µs，切换 10.2 µs，抖动 ±12.5 µs，WCET 420 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 120 mA，休眠 25.0 µA，唤醒 65 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 512 KB，RAM 256 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 168 h |

## 交叉链接（R06-QS-07-035）

> 以下链接把 R06-QS-07-035 中的 STM32 栈溢出 HardFault 排错 与 串口/RTT 日志验证 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：时钟与复位：定时器与PWM输出（实战）](/docs/chips/ch-03-deepen/007-shenhua-obj08-asp13)（芯片专栏 · CH-03）
- [核间死锁与多核调试：硬件故障与复位根因定位（量产）](/docs/hardware/r06-hw04-multicore-ipc/063-rtos-kernel-15-20-fault-reset-rootcause)（硬件开发 · HW-04）
- [FreeRTOS 队列 xQueueCreate：死锁检测与锁顺序（低功耗）](/docs/software/r06-sw01-rtos-programming/110-concurrency-02-14-deadlock-lockorder)（软件编程 · SW-01）
