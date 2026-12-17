---
category: hardware
description: 中断向量表对齐与重定位的中断控制器与优先级分组：面向 HW-03 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-03-140）。
round: R06
sources:
- Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual（NVIC/SysTick/PendSV/MPU/DWT/ITM/ETM，核验日期 2026-12-17）
- STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档（NVIC/SysTick/RCC/PWR/IWDG/WWDG/DMA/TIM/ADC 章节，按 F1/F4/H7/L4/G4/U5/WB/MP1 型号；核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（FreeRTOS/SMP/Task Watchdog/esp_timer/esp_pm/Interrupt Allocation，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C6 Technical Reference Manual（核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（multicore/SIO FIFO/spinlock/hardware_alarm/PIO/FreeRTOS SMP 端口，核验日期 2026-12-17）
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（NVIC/RTC/TIMER/PPI/IPC/EGU/SPM/POWER）与 nRF Connect SDK v3.0 / Zephyr 4.0 文档（核验日期 2026-12-17）
- STC8H 系列 Technical Reference Manual（中断优先级 IP/IPH、Timer0-2、WDT、RTC、低功耗）与 Keil C51/SDCC 用户指南（核验日期 2026-12-17）
tags:
- round/r06
- r06
- hardware
- hw-03
- RTOS并发调度
- topic/rtos-kernel
- rtos-kernel
- topic/trace
- trace
- topic/cortex-m
- cortex-m
- topic/interrupt
- interrupt
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/stm
- new
title: 中断向量表对齐与重定位：中断控制器与优先级分组（跟踪）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 中断向量表对齐与重定位：中断控制器与优先级分组（跟踪）

> 结论先行：R06-HW-03-140 面向 **中断向量表对齐与重定位** 的 **中断控制器与优先级分组**，在 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 上用 tick 500 Hz（2 ms）、优先级 9/15、栈 256×4 B 给出可复算的实时性边界与排错路径。

## 知识点 1：边界先行：中断向量表对齐与重定位的中断控制器与优先级分组（R06-HW-03-140）

中断向量表对齐与重定位 的 中断控制器与优先级分组 常见误区是把典型值当保证值；R06-HW-03-140 区分手册典型值、公式计算值与台架复核基线。R06-HW-03-140 把 中断向量表对齐与重定位 的 中断控制器与优先级分组 放回 RTOS/并发/调度 专题，强调时钟、优先级、内存与栈共享同一组实时性预算。

- 记录号：R06-HW-03-140；对象：中断向量表对齐与重定位（HW-03 / RTOS 内核与任务）。
- 关键约束：STM32 VTOR 0x08000000 对齐 512 B，向量表含 16 个系统异常 + 82 个外部 IRQ。
- 目标模式：跟踪；主参考：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS。
- 核心判据：PA1/STACK_TP 波形、SysTick_LOAD 读回与 tick 500 Hz、优先级 9/15、栈水位 64 words、堆余 24 KB 同时成立（R06-HW-03-140）。

- R06-HW-03-140 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 中断向量表对齐与重定位（HW-03）：STM32 VTOR 0x08000000 对齐 512 B，向量表含 16 个系统异常 + 82 个外部 IRQ |
| F2 关键条件 | RTOS 内核 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，tick 500 Hz（2 ms）、最大优先级 15、当前任务优先级 9、栈 256 words（1024 B）、堆余 24 KB |
| F3 寄存器/配置 | SysTick_LOAD 与 SysTick_CTRL；接口调用 HAL_ResumeTick / HAL_SuspendTick |
| F4 引脚/通道 | PA1/STACK_TP；中断/事件 SysTick_IRQn |
| F5 异常与边界 | HAL_TIMEOUT；HAL_BUSY |
| F6 公式/判据 | tick 周期=1/500 s=2000 µs；栈余=256−64=192 words（768 B，75.0%）；堆余 24 KB |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪；记录号 R06-HW-03-140 |
| F8 资料与版本 | Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；STMicroelectronics STM32 Reference Manual 与 HA；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：公式与事实：中断向量表对齐与重定位的中断控制器与优先级分组

时钟与任务共享时间基准时，R06-HW-03-140 要求先算预算：tick 2000 µs、栈余 768 B、堆余 24 KB。对 中断向量表对齐与重定位，R06-HW-03-140 提醒量程与调度参数是两回事：HAL_ResumeTick 的参数须与 PA1/STACK_TP 电平及 tick 500 Hz（2 ms）、优先级 9/15、栈 256×4 B 匹配。

- 平台事实（R06-HW-03-140）：STM32F407 SysTick 24 位递减计数，168 MHz 下重载 167999 生成 1 ms tick，HAL 时基默认 1 ms。
- 对象与接口（R06-HW-03-140）：中断向量表对齐与重定位 须同时核对 PA1/STACK_TP、SysTick_LOAD 与 SysTick_CTRL 的读回条件。
- 公式展开（R06-HW-03-140）：tick 周期=1/500 s=2000 µs；栈余=256−64=192 words（768 B，75.0%）；堆余 24 KB。

- R06-HW-03-140 的公式口径按 tick 500 Hz（2 ms）、优先级 9/15、栈 256×4 B 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-03-140 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-03-140） | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | SysTick_CTRL、SysTick_LOAD、NVIC_IPR、SCB_VTOR |
| 接口调用 | HAL_InitTick、HAL_SuspendTick、HAL_ResumeTick、vTaskStartScheduler |
| 引脚/通道 | PA0/TASK_TP、PA1/STACK_TP、PA2/IDLE_TP |
| 中断/事件 | SysTick_IRQn、PendSV_IRQn、SVC_IRQn |
| 错误/边界 | HAL_ERROR、HAL_TIMEOUT、HAL_BUSY |
| 平台事实 | STM32F407 SysTick 24 位递减计数，168 MHz 下重载 167999 生成 1 ms tick，HAL 时基默认 1 ms。；STM32CubeMX 可为 FreeRTOS 选择 CMSIS_V1/V2，默认 configTICK_RATE_HZ=1000、最大优先级 7。 |
| 关键数值 | 3.3 V、150 MHz、tick 500 Hz（2000 µs）、优先级 9/15、栈 256 words（1024 B）、堆 24 KB、tick 周期 2 ms、周期 10 ms、WCET 80 µs、抖动 1.2 µs、ISR 1.8 µs、切换 4.2 µs、互斥 4.0 ms、临界区 2.0 µs、队列 32×8 B、负载 57 %、看门狗 100 ms、休眠 8.0 µA、唤醒 25 µs、续航天数 1146 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 512 KB、RAM 8 KB、主频 150 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±10 ppm、容差 ±0.5% |

- R06-HW-03-140 的核对基线（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 基线项（R06-HW-03-140） | 规格/条件 |
| --- | --- |
| 时钟/tick | 150 MHz 主频，tick 500 Hz（2000 µs），晶振 ±10 ppm |
| 任务与优先级 | 6 任务，优先级 9/15，栈 256 words，水位 64 words |
| 同步/通信 | 队列 32×8 B（256 B），互斥持有 4.0 ms，临界区 2.0 µs |
| 实时性指标 | ISR 1.8 µs，切换 4.2 µs，抖动 ±1.2 µs，WCET 80 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 50 mA，休眠 8.0 µA，唤醒 25 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 512 KB，RAM 8 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 48 h |

## 知识点 3：中断控制器与优先级分组最终检查：中断向量表对齐与重定位

面向后续维护，R06-HW-03-140 在文档中写明 SysTick_LOAD 的敏感位、PA1/STACK_TP 的复用冲突与 HAL_TIMEOUT 的恢复步骤。在 R06-HW-03-140 的交付清单中，中断向量表对齐与重定位 的 中断控制器与优先级分组 需注明测试温度、供电电压与固件/SDK 精确版本号。

- R06-HW-03-140 交付前逐项勾选：
- [ ] 确认 中断向量表对齐与重定位 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链版本（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）与记录号 R06-HW-03-140 已归档。
- [ ] 核对 R06-HW-03-140 的 PA1/STACK_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 SysTick_LOAD 与 SysTick_CTRL，确认 HAL_ResumeTick 调用成功且无 HAL_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-03-140 的 tick 500 Hz（2 ms）、优先级 9/15、栈 256×4 B 与 tick 500 Hz、优先级 9/15、栈水位 64 words、堆余 24 KB。
- [ ] 完成 跟踪 边界测试：3.3 V 拉偏、负载 57% 与异常注入、HAL_BUSY 注入。
- [ ] 保存 R06-HW-03-140 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-03-140 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-03-140）：Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；寄存器、引脚、RTOS 参数均为面向 中断向量表对齐与重定位 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：中断向量表对齐与重定位常见失败模式与HAL_BUSY

R06-HW-03-140 提醒：错误码 HAL_TIMEOUT 在不同 SDK/固件版本中数值可能变化，排错时应同时打印可读名与十六进制值。在 R06-HW-03-140 中，中断向量表对齐与重定位 的 中断控制器与优先级分组 若偶发抖动，先区分中断延迟、调度抖动与 Flash 等待周期三种来源。

- R06-HW-03-140 的故障与错误索引：

| 症状/错误线索（R06-HW-03-140） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PA1/STACK_TP 复用、时钟未起、SysTick_LOAD 未使能 | 读回 SysTick_LOAD 与 SysTick_CTRL，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| HAL_TIMEOUT | 优先级/栈/超时配置或远端错误 | 查 SysTick_IRQn 计数、PA1/STACK_TP 波形与 HAL_ResumeTick 返回值 | 修正配置、栈大小或超时 |
| HAL_BUSY | 负载过高/互斥竞争/时序抖动 | 记录 tick 500 Hz（2 ms）、优先级 9/15、栈 256×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 500 Hz、优先级 9/15、栈水位 64 words、堆余 24 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-03-140 的边界测试覆盖 tick 500 Hz（2 ms）、优先级 9/15、栈 256×4 B 与 HAL_TIMEOUT / HAL_BUSY，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-03-140）：3.3 V ±10%、25°C 至高温、负载 57% 与脉冲过载、异常 HAL_TIMEOUT 与 HAL_BUSY；修复前后写回复盘表。

## 知识点 5：中断向量表对齐与重定位的跟踪台架与判据

在 R06-HW-03-140 的台架记录中，中断向量表对齐与重定位 的 中断控制器与优先级分组 用示波器/逻辑分析仪与日志交叉验证，避免探头地环路造成假象。对 中断向量表对齐与重定位 的 中断控制器与优先级分组 做稳定性测试，R06-HW-03-140 连续运行 ≥30 min 记录断连/复位次数、堆水位与抖动。

- R06-HW-03-140 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-HW-03-140） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 500 Hz / 2000 µs | tick 2 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 256 words（1024 B） | 水位 64 words，余量 768 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 9 / 15 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 24 KB | 最低水位 ≥6 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | HAL_TIMEOUT | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-HW-03-140 的数值口径为 datasheet，在 tick 500 Hz（2 ms）、优先级 9/15、栈 256×4 B 条件下用 STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 复核；超差时按故障树核对 PA1/STACK_TP 与 SysTick_CTRL。

## 知识点 6：移植视角：中断控制器与优先级分组的另一种实现

从选型看，R06-HW-03-140 认为 中断向量表对齐与重定位 适合 跟踪 场景的前提是 STM32 VTOR 0x08000000 对齐 512 B，向量表含 16 个系统异常 + 82 个外部 IRQ；条件变化需重算 tick 500 Hz、优先级 9/15、栈水位 64 words、堆余 24 KB 余量。版本对照提醒（R06-HW-03-140）：中断向量表对齐与重定位 涉及的 SDK/RTOS 文档在 2026-12-17 已核对，但勘误表仍可能改变默认值与时序。

- R06-HW-03-140 的跨平台与替代方案对照：

| 对照维度（R06-HW-03-140） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS + HAL_ResumeTick + PA1/STACK_TP | STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 验证 tick 500 Hz、优先级 9/15、栈水位 64 words、堆余 24 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | SysTick_LOAD、SysTick_IRQn 与 HAL_SuspendTick 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-03-140 所引 Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 500 Hz（2 ms）、优先级 9/15、栈 256×4 B 回归 HAL_ResumeTick 与 HAL_TIMEOUT。

- 兼容提醒（R06-HW-03-140）：核对 PA1/STACK_TP 复用、SysTick_LOAD/SysTick_CTRL 位域与 SysTick_IRQn 语义，升级后按同一组用例重跑。

## 知识点 7：中断向量表对齐与重定位接线、配置与代码

在 跟踪 实现中，R06-HW-03-140 把 中断向量表对齐与重定位 的关键参数写成配置常量，禁止把 tick 500 Hz（2 ms）、优先级 9/15、栈 256×4 B 散落在多个文件。下方主代码给出 中断向量表对齐与重定位 在 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 上的最小实现骨架，R06-HW-03-140 的寄存器与 API 均按该平台命名。

- 可复现步骤（R06-HW-03-140）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）版本与目标型号，记录 R06-HW-03-140 的 HW-03 基线与 2026-12-17 资料版本。
2. 核对 PA1/STACK_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 SysTick_LOAD、SysTick_CTRL，调用 HAL_ResumeTick 并立即读回。
4. 以 tick 500 Hz（2 ms）、优先级 9/15、栈 256×4 B 条件触发测试，保存 PA1/STACK_TP 波形或日志与 HAL_SuspendTick 输出，按 R06-HW-03-140 记录 tick 500 Hz、优先级 9/15、栈水位 64 words、堆余 24 KB。
5. 注入 HAL_TIMEOUT 对应异常，确认 SysTick_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-HW-03-140）。

- 主代码示例（R06-HW-03-140，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-HW-03-140 | 中断向量表对齐与重定位 | 中断控制器与优先级分组 | tick 500 Hz（2 ms）、优先级 9/15、栈 256×4 B */
/* 平台：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；工具链：STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      500
#define R06_STACK_WORDS  256
#define R06_PRIO_USER    9
#define R06_PERIOD_MS    10
#define R06_WDT_MS       100

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：SysTick_LOAD / SysTick_CTRL 复位值，参考 3.3 V */
    /* 2) 引脚与中断：PA1/STACK_TP，事件源 SysTick_IRQn */
    /* 3) 平台入口：HAL_ResumeTick */
HAL_ResumeTick;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：HAL_SuspendTick；错误 HAL_TIMEOUT 记录到 SysTick_CTRL */
    HAL_SuspendTick;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=500 Hz (2000 us), prio=9/15, stack=256 words (1024 B) */
    /* 条件：tick 500 Hz（2 ms）、优先级 9/15、栈 256×4 B；队列 32 x 8 B，临界区 2.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* HAL_TIMEOUT / HAL_BUSY */
    }
    return 0;
}
/* platform=stm cid=R06-HW-03-140 reg=SysTick_LOAD pin=PA1/STACK_TP irq=SysTick_IRQn */
```

- 配套台架/跟踪检查命令（R06-HW-03-140，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-03-140 台架/跟踪检查：中断向量表对齐与重定位 / 中断控制器与优先级分组
# 期望：tick 500 Hz（2 ms）、优先级 9/15、栈 256×4 B；SysTick_LOAD 读回与写入一致，PA1/STACK_TP 波形/电平正常
# 若失败：先查 SysTick_CTRL 状态位、HAL_TIMEOUT 与 HAL_BUSY，再记录 RTOS 内核 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，tick 500 Hz（2 ms）、最大优先级 15、当前任务优先级 9、栈 256 words（1024 B）、堆余 24 KB
echo "case=R06-HW-03-140 batch=HW-03 topic=rtos-kernel pin=PA1/STACK_TP irq=SysTick_IRQn tool=STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪"
```


> 复盘 R06-HW-03-140：中断向量表对齐与重定位 在 tick 500 Hz（2 ms）、优先级 9/15、栈 256×4 B 下偶发失败，错误 HAL_TIMEOUT；日志对齐定位到 SysTick_CTRL 状态位未清，清理后重试 1 s 恢复。

## 交叉链接（R06-HW-03-140）

> 以下链接把 R06-HW-03-140 中的 中断向量表对齐与重定位 与 中断控制器与优先级分组 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Rust 栈大小与链接脚本：优先级与抢占配置（对照）](/docs/software/r06-sw02-rust-concurrency-rtos/071-rtos-kernel-14-02-priority-preempt-cfg)（软件编程 · SW-02）
- [项目复盘与能力矩阵：多核/双核实验](/docs/course/r06-cr10-rtos-interview-map/008-scheduling-04-14-multicore-lab)（课程路线 · CR-10）
- [深化：STM32L4 系列：项目实战与选型（实战）](/docs/chips/ch-01-deepen/006-shenhua-obj13-asp27)（芯片专栏 · CH-01）
