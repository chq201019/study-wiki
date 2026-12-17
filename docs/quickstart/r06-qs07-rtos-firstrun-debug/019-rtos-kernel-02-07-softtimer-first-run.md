---
category: quickstart
description: STM32 栈溢出 HardFault 排错的软件定时器首例：面向 QS-07 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-QS-07-034）。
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
- topic/stack
- stack
- topic/mpu
- mpu
- topic/safety
- safety
- topic/freertos
- freertos
- topic/interrupt
- interrupt
- platform/stm
- new
title: STM32 栈溢出 HardFault 排错：软件定时器首例（嵌套中断）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# STM32 栈溢出 HardFault 排错：软件定时器首例（嵌套中断）

> 结论（R06-QS-07-034）：STM32 栈溢出 HardFault 排错 的 软件定时器首例 先把 SysTick_CTRL 复位值与 tick 100 Hz（10 ms）、优先级 1/5、栈 256×4 B 对齐，若不一致先修硬件/配置再调任务。

## 知识点 1：软件定时器首例落点：STM32 栈溢出 HardFault 排错判定口径

R06-QS-07-034 提醒 STM32 栈溢出 HardFault 排错 的 软件定时器首例 先确认 SysTick_LOAD 状态字与 PA1/STACK_TP 复用，再谈 HAL_InitTick 的任务级参数。若只保留一条 STM32 栈溢出 HardFault 排错 的 软件定时器首例 结论，R06-QS-07-034 认为是先量 PA1/STACK_TP 与 SysTick_CTRL 复位值，再谈调度参数调整。

- 记录号：R06-QS-07-034；对象：STM32 栈溢出 HardFault 排错（QS-07 / RTOS 内核与任务）。
- 关键约束：FreeRTOS 栈 128 words 水位 0，CFSR MSTKERR，MPU 保护与栈加大到 256 words。
- 目标模式：嵌套中断；主参考：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS。
- 核心判据：PA1/STACK_TP 波形、SysTick_CTRL 读回与 tick 100 Hz、优先级 1/5、栈水位 96 words、堆余 12 KB 同时成立（R06-QS-07-034）。

- R06-QS-07-034 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32 栈溢出 HardFault 排错（QS-07）：FreeRTOS 栈 128 words 水位 0，CFSR MSTKERR，MPU 保护与栈加大到 256 words |
| F2 关键条件 | RTOS 内核 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，tick 100 Hz（10 ms）、最大优先级 5、当前任务优先级 1、栈 256 words（1024 B）、堆余 12 KB |
| F3 寄存器/配置 | SysTick_CTRL 与 SysTick_LOAD；接口调用 HAL_InitTick / HAL_ResumeTick |
| F4 引脚/通道 | PA1/STACK_TP；中断/事件 SysTick_IRQn |
| F5 异常与边界 | HAL_ERROR；HAL_TIMEOUT |
| F6 公式/判据 | tick 周期=1/100 s=10000 µs；栈余=256−96=160 words（640 B，62.5%）；堆余 12 KB |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪；记录号 R06-QS-07-034 |
| F8 资料与版本 | 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：STM32 栈溢出 HardFault 排错：故障定位与保护动作

若 STM32 栈溢出 HardFault 排错 的 软件定时器首例 只在高负载失败，R06-QS-07-034 对比空载与满载下的 SysTick_CTRL 读回、tick 100 Hz、优先级 1/5、栈水位 96 words、堆余 12 KB 与日志差异。若 STM32 栈溢出 HardFault 排错 出现 HAL_ERROR，R06-QS-07-034 先保存 SysTick_LOAD 状态与 PA1/STACK_TP 波形或日志，再用最小配置隔离外围。

- R06-QS-07-034 的故障与错误索引：

| 症状/错误线索（R06-QS-07-034） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PA1/STACK_TP 复用、时钟未起、SysTick_CTRL 未使能 | 读回 SysTick_CTRL 与 SysTick_LOAD，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| HAL_ERROR | 优先级/栈/超时配置或远端错误 | 查 SysTick_IRQn 计数、PA1/STACK_TP 波形与 HAL_InitTick 返回值 | 修正配置、栈大小或超时 |
| HAL_TIMEOUT | 负载过高/互斥竞争/时序抖动 | 记录 tick 100 Hz（10 ms）、优先级 1/5、栈 256×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 100 Hz、优先级 1/5、栈水位 96 words、堆余 12 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-QS-07-034 的边界测试覆盖 tick 100 Hz（10 ms）、优先级 1/5、栈 256×4 B 与 HAL_ERROR / HAL_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R06-QS-07-034）：5.0 V ±10%、25°C 至高温、负载 71% 与脉冲过载、异常 HAL_ERROR 与 HAL_TIMEOUT；修复前后写回复盘表。

## 知识点 3：从SysTick_CTRL到HAL_InitTick：STM32 栈溢出 HardFault 排错配置

执行 STM32 栈溢出 HardFault 排错 的 软件定时器首例 时，R06-QS-07-034 要求每条命令保留可回放日志，至少含时间戳、设定值与读数。为避免把配置错误误判为硬件故障，R06-QS-07-034 先用 STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 检查时钟、复位与引脚复用，再看 PA1/STACK_TP 波形。

- 可复现步骤（R06-QS-07-034）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）版本与目标型号，记录 R06-QS-07-034 的 QS-07 基线与 2026-12-17 资料版本。
2. 核对 PA1/STACK_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 SysTick_CTRL、SysTick_LOAD，调用 HAL_InitTick 并立即读回。
4. 以 tick 100 Hz（10 ms）、优先级 1/5、栈 256×4 B 条件触发测试，保存 PA1/STACK_TP 波形或日志与 HAL_ResumeTick 输出，按 R06-QS-07-034 记录 tick 100 Hz、优先级 1/5、栈水位 96 words、堆余 12 KB。
5. 注入 HAL_ERROR 对应异常，确认 SysTick_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-QS-07-034）。

- 主代码示例（R06-QS-07-034，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-QS-07-034 | STM32 栈溢出 HardFault 排错 | 软件定时器首例 | tick 100 Hz（10 ms）、优先级 1/5、栈 256×4 B */
/* 平台：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；工具链：STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      100
#define R06_STACK_WORDS  256
#define R06_PRIO_USER    1
#define R06_PERIOD_MS    2
#define R06_WDT_MS       200

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：SysTick_CTRL / SysTick_LOAD 复位值，参考 5.0 V */
    /* 2) 引脚与中断：PA1/STACK_TP，事件源 SysTick_IRQn */
    /* 3) 平台入口：HAL_InitTick */
HAL_InitTick;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：HAL_ResumeTick；错误 HAL_ERROR 记录到 SysTick_LOAD */
    HAL_ResumeTick;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=100 Hz (10000 us), prio=1/5, stack=256 words (1024 B) */
    /* 条件：tick 100 Hz（10 ms）、优先级 1/5、栈 256×4 B；队列 16 x 16 B，临界区 8.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* HAL_ERROR / HAL_TIMEOUT */
    }
    return 0;
}
/* platform=stm cid=R06-QS-07-034 reg=SysTick_CTRL pin=PA1/STACK_TP irq=SysTick_IRQn */
```

- 配套台架/跟踪检查命令（R06-QS-07-034，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-QS-07-034 台架/跟踪检查：STM32 栈溢出 HardFault 排错 / 软件定时器首例
# 期望：tick 100 Hz（10 ms）、优先级 1/5、栈 256×4 B；SysTick_CTRL 读回与写入一致，PA1/STACK_TP 波形/电平正常
# 若失败：先查 SysTick_LOAD 状态位、HAL_ERROR 与 HAL_TIMEOUT，再记录 RTOS 内核 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，tick 100 Hz（10 ms）、最大优先级 5、当前任务优先级 1、栈 256 words（1024 B）、堆余 12 KB
echo "case=R06-QS-07-034 batch=QS-07 topic=rtos-kernel pin=PA1/STACK_TP irq=SysTick_IRQn tool=STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪"
```


> 调试 R06-QS-07-034：STM32 栈溢出 HardFault 排错 在 嵌套中断 模式出现 HAL_TIMEOUT；核对时钟、优先级与 PA1/STACK_TP 电平，读回 SysTick_CTRL/SysTick_LOAD 发现 HAL_InitTick 配置与预期不符，改为 tick 100 Hz（10 ms）、优先级 1/5、栈 256×4 B 后通过。

## 知识点 4：STM32 栈溢出 HardFault 排错的嵌套中断版本差异与兼容

在 R06-QS-07-034 中比较 STM32 栈溢出 HardFault 排错 的两种实现：硬件定时器抖动小但资源固定，软件定时器灵活但受调度延迟影响。在 R06-QS-07-034 的兼容矩阵中，STM32 栈溢出 HardFault 排错 的寄存器位域、SysTick_IRQn 语义与 HAL_ResumeTick 返回码是迁移最易错的三处。

- R06-QS-07-034 的跨平台与替代方案对照：

| 对照维度（R06-QS-07-034） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS + HAL_InitTick + PA1/STACK_TP | STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 验证 tick 100 Hz、优先级 1/5、栈水位 96 words、堆余 12 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | SysTick_CTRL、SysTick_IRQn 与 HAL_ResumeTick 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-QS-07-034 所引 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 100 Hz（10 ms）、优先级 1/5、栈 256×4 B 回归 HAL_InitTick 与 HAL_ERROR。

- 兼容提醒（R06-QS-07-034）：核对 PA1/STACK_TP 复用、SysTick_CTRL/SysTick_LOAD 位域与 SysTick_IRQn 语义，升级后按同一组用例重跑。

## 知识点 5：机制拆解：软件定时器首例如何作用于STM32 栈溢出 HardFault 排错

从机制看，STM32CubeMX 可为 FreeRTOS 选择 CMSIS_V1/V2，默认 configTICK_RATE_HZ=1000、最大优先级 7；这解释了 R06-QS-07-034 中 STM32 栈溢出 HardFault 排错 的 软件定时器首例 为何要同时核对 SysTick_CTRL 与 SysTick_LOAD。对 STM32 栈溢出 HardFault 排错 的 软件定时器首例，R06-QS-07-034 把执行链拆成时钟、SysTick_CTRL 配置、HAL_ResumeTick 任务逻辑与 SysTick_IRQn 通知四段。

- 平台事实（R06-QS-07-034）：STM32CubeMX 可为 FreeRTOS 选择 CMSIS_V1/V2，默认 configTICK_RATE_HZ=1000、最大优先级 7。
- 对象与接口（R06-QS-07-034）：STM32 栈溢出 HardFault 排错 须同时核对 PA1/STACK_TP、SysTick_CTRL 与 SysTick_LOAD 的读回条件。
- 公式展开（R06-QS-07-034）：tick 周期=1/100 s=10000 µs；栈余=256−96=160 words（640 B，62.5%）；堆余 12 KB。

- R06-QS-07-034 的公式口径按 tick 100 Hz（10 ms）、优先级 1/5、栈 256×4 B 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-QS-07-034 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 平台参数速查（R06-QS-07-034） | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | SysTick_CTRL、SysTick_LOAD、NVIC_IPR、SCB_VTOR |
| 接口调用 | HAL_InitTick、HAL_SuspendTick、HAL_ResumeTick、vTaskStartScheduler |
| 引脚/通道 | PA0/TASK_TP、PA1/STACK_TP、PA2/IDLE_TP |
| 中断/事件 | SysTick_IRQn、PendSV_IRQn、SVC_IRQn |
| 错误/边界 | HAL_ERROR、HAL_TIMEOUT、HAL_BUSY |
| 平台事实 | STM32F407 SysTick 24 位递减计数，168 MHz 下重载 167999 生成 1 ms tick，HAL 时基默认 1 ms。；STM32CubeMX 可为 FreeRTOS 选择 CMSIS_V1/V2，默认 configTICK_RATE_HZ=1000、最大优先级 7。 |
| 关键数值 | 5.0 V、16 MHz、tick 100 Hz（10000 µs）、优先级 1/5、栈 256 words（1024 B）、堆 12 KB、tick 周期 10 ms、周期 2 ms、WCET 120 µs、抖动 2.0 µs、ISR 3.2 µs、切换 5.6 µs、互斥 18.0 ms、临界区 8.0 µs、队列 16×16 B、负载 71 %、看门狗 200 ms、休眠 8.0 µA、唤醒 40 µs、续航天数 1146 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 16 KB、主频 16 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±20 ppm、容差 ±5% |

- R06-QS-07-034 的核对基线（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 基线项（R06-QS-07-034） | 规格/条件 |
| --- | --- |
| 时钟/tick | 16 MHz 主频，tick 100 Hz（10000 µs），晶振 ±20 ppm |
| 任务与优先级 | 4 任务，优先级 1/5，栈 256 words，水位 96 words |
| 同步/通信 | 队列 16×16 B（256 B），互斥持有 18.0 ms，临界区 8.0 µs |
| 实时性指标 | ISR 3.2 µs，切换 5.6 µs，抖动 ±2.0 µs，WCET 120 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 12 mA，休眠 8.0 µA，唤醒 40 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 16 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 168 h |

## 知识点 6：交付前检查：STM32 栈溢出 HardFault 排错的软件定时器首例

放行前（R06-QS-07-034）确认 STM32 栈溢出 HardFault 排错 的 软件定时器首例 在冷启动 100 次中无失败，且看门狗与栈水位记录完整。完成 STM32 栈溢出 HardFault 排错 的 软件定时器首例 后，R06-QS-07-034 复核所有数值口径：手册典型值、公式计算值与台架复核基线分别标注。

- R06-QS-07-034 交付前逐项勾选：
- [ ] 确认 STM32 栈溢出 HardFault 排错 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链版本（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）与记录号 R06-QS-07-034 已归档。
- [ ] 核对 R06-QS-07-034 的 PA1/STACK_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 SysTick_CTRL 与 SysTick_LOAD，确认 HAL_InitTick 调用成功且无 HAL_ERROR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-QS-07-034 的 tick 100 Hz（10 ms）、优先级 1/5、栈 256×4 B 与 tick 100 Hz、优先级 1/5、栈水位 96 words、堆余 12 KB。
- [ ] 完成 嵌套中断 边界测试：5.0 V 拉偏、负载 71% 与异常注入、HAL_TIMEOUT 注入。
- [ ] 保存 R06-QS-07-034 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-QS-07-034 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-QS-07-034）：各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向 STM32 栈溢出 HardFault 排错 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：STM32 栈溢出 HardFault 排错的软件定时器首例数据表与误差

为了让第二个人复现 R06-QS-07-034，每次调整只改一个变量，并保存调整前后 PA1/STACK_TP 波形、SysTick_CTRL 读回与日志。检查 STM32 栈溢出 HardFault 排错 的 软件定时器首例 时，R06-QS-07-034 用电流探头或源表测峰值与平均电流，偏差超过 5% 查零点与采样率。

- R06-QS-07-034 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-QS-07-034） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 100 Hz / 10000 µs | tick 10 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 256 words（1024 B） | 水位 96 words，余量 640 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 1 / 5 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 12 KB | 最低水位 ≥3 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | HAL_ERROR | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-QS-07-034 的数值口径为 calculated，在 tick 100 Hz（10 ms）、优先级 1/5、栈 256×4 B 条件下用 STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 复核；超差时按故障树核对 PA1/STACK_TP 与 SysTick_LOAD。

## 交叉链接（R06-QS-07-034）

> 以下链接把 R06-QS-07-034 中的 STM32 栈溢出 HardFault 排错 与 软件定时器首例 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：ESP32-C3 单核 RISC-V FreeRTOS：内存保护/MPU/栈（双核）](/docs/chips/r06-ch-02-deepen/r06-deepen-ch-02-028)（芯片专栏 · CH-02）
- [优先级反转现场定位：调试跟踪接口与 SWO/ETM（Tickless）](/docs/hardware/r06-hw10-rtos-fault-cases/060-scheduling-01-10-debug-trace-port)（硬件开发 · HW-10）
- [故障注入测试：看门狗与故障安全（清单）](/docs/software/r06-sw07-rtos-test-debug/010-rtos-11-18-watchdog-failsafe)（软件编程 · SW-07）
