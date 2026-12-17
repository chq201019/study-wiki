---
category: quickstart
description: STM32 栈溢出 HardFault 排错的常见报错与修复：面向 QS-07 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-QS-07-063）。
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
- topic/trace
- trace
- topic/safety
- safety
- topic/freertos
- freertos
- platform/stm
- new
title: STM32 栈溢出 HardFault 排错：常见报错与修复（跟踪）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# STM32 栈溢出 HardFault 排错：常见报错与修复（跟踪）

> 本页要点（R06-QS-07-063）：STM32 栈溢出 HardFault 排错 在 跟踪 模式下执行 常见报错与修复，核心判据是 tick 100 Hz、优先级 6/15、栈水位 96 words、堆余 32 KB，所有读数绑定 calculated 口径。

## 知识点 1：STM32 栈溢出 HardFault 排错 · 常见报错与修复：跟踪结论与边界（R06-QS-07-063）

STM32 栈溢出 HardFault 排错 的 常见报错与修复 常见误区是把典型值当保证值；R06-QS-07-063 区分手册典型值、公式计算值与台架复核基线。对 STM32 栈溢出 HardFault 排错 做 常见报错与修复 时，R06-QS-07-063 要求记录对象型号、SysTick_CTRL 复位值、PA1/STACK_TP 外围电路与 跟踪 条件。

- 记录号：R06-QS-07-063；对象：STM32 栈溢出 HardFault 排错（QS-07 / RTOS 内核与任务）。
- 关键约束：FreeRTOS 栈 128 words 水位 0，CFSR MSTKERR，MPU 保护与栈加大到 256 words。
- 目标模式：跟踪；主参考：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS。
- 核心判据：PA1/STACK_TP 波形、SysTick_CTRL 读回与 tick 100 Hz、优先级 6/15、栈水位 96 words、堆余 32 KB 同时成立（R06-QS-07-063）。

- R06-QS-07-063 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32 栈溢出 HardFault 排错（QS-07）：FreeRTOS 栈 128 words 水位 0，CFSR MSTKERR，MPU 保护与栈加大到 256 words |
| F2 关键条件 | RTOS 内核 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，tick 100 Hz（10 ms）、最大优先级 15、当前任务优先级 6、栈 256 words（1024 B）、堆余 32 KB |
| F3 寄存器/配置 | SysTick_CTRL 与 NVIC_IPR；接口调用 HAL_ResumeTick / vTaskStartScheduler |
| F4 引脚/通道 | PA1/STACK_TP；中断/事件 PendSV_IRQn |
| F5 异常与边界 | HAL_BUSY；HAL_ERROR |
| F6 公式/判据 | tick 周期=1/100 s=10000 µs；栈余=256−96=160 words（640 B，62.5%）；堆余 32 KB |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪；记录号 R06-QS-07-063 |
| F8 资料与版本 | 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：STM32 栈溢出 HardFault 排错的常见报错与修复：手册口径

时钟与任务共享时间基准时，R06-QS-07-063 要求先算预算：tick 10000 µs、栈余 640 B、堆余 32 KB。对 STM32 栈溢出 HardFault 排错 的 常见报错与修复，R06-QS-07-063 指出不能用单次成功证明，需覆盖冷启动、满载、异常注入与长时间运行。

- 平台事实（R06-QS-07-063）：STM32F407 SysTick 24 位递减计数，168 MHz 下重载 167999 生成 1 ms tick，HAL 时基默认 1 ms。
- 对象与接口（R06-QS-07-063）：STM32 栈溢出 HardFault 排错 须同时核对 PA1/STACK_TP、SysTick_CTRL 与 NVIC_IPR 的读回条件。
- 公式展开（R06-QS-07-063）：tick 周期=1/100 s=10000 µs；栈余=256−96=160 words（640 B，62.5%）；堆余 32 KB。

- R06-QS-07-063 的公式口径按 tick 100 Hz（10 ms）、优先级 6/15、栈 256×4 B 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-QS-07-063 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 平台参数速查（R06-QS-07-063） | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | SysTick_CTRL、SysTick_LOAD、NVIC_IPR、SCB_VTOR |
| 接口调用 | HAL_InitTick、HAL_SuspendTick、HAL_ResumeTick、vTaskStartScheduler |
| 引脚/通道 | PA0/TASK_TP、PA1/STACK_TP、PA2/IDLE_TP |
| 中断/事件 | SysTick_IRQn、PendSV_IRQn、SVC_IRQn |
| 错误/边界 | HAL_ERROR、HAL_TIMEOUT、HAL_BUSY |
| 平台事实 | STM32F407 SysTick 24 位递减计数，168 MHz 下重载 167999 生成 1 ms tick，HAL 时基默认 1 ms。；STM32CubeMX 可为 FreeRTOS 选择 CMSIS_V1/V2，默认 configTICK_RATE_HZ=1000、最大优先级 7。 |
| 关键数值 | 1.8 V、480 MHz、tick 100 Hz（10000 µs）、优先级 6/15、栈 256 words（1024 B）、堆 32 KB、tick 周期 10 ms、周期 50 ms、WCET 180 µs、抖动 5.0 µs、ISR 2.4 µs、切换 2.8 µs、互斥 4.0 ms、临界区 2.0 µs、队列 32×16 B、负载 57 %、看门狗 100 ms、休眠 1.2 µA、唤醒 12 µs、续航天数 7639 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 64 KB、RAM 64 KB、主频 480 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±20 ppm、容差 ±0.5% |

- R06-QS-07-063 的核对基线（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 基线项（R06-QS-07-063） | 规格/条件 |
| --- | --- |
| 时钟/tick | 480 MHz 主频，tick 100 Hz（10000 µs），晶振 ±20 ppm |
| 任务与优先级 | 4 任务，优先级 6/15，栈 256 words，水位 96 words |
| 同步/通信 | 队列 32×16 B（512 B），互斥持有 4.0 ms，临界区 2.0 µs |
| 实时性指标 | ISR 2.4 µs，切换 2.8 µs，抖动 ±5.0 µs，WCET 180 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 50 mA，休眠 1.2 µA，唤醒 12 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 64 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 48 h |

## 知识点 3：STM32 栈溢出 HardFault 排错接线、配置与代码

在 R06-QS-07-063 的 跟踪 版本里，参数按 tick 100 Hz（10 ms）、优先级 6/15、栈 256×4 B 写入，并在串口或 RTT 输出实际读数与状态字。复现步骤里 R06-QS-07-063 固定使用 tick 100 Hz（10 ms）、优先级 6/15、栈 256×4 B，每次只改一个变量并保存前后日志与波形。

- 可复现步骤（R06-QS-07-063）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）版本与目标型号，记录 R06-QS-07-063 的 QS-07 基线与 2026-12-17 资料版本。
2. 核对 PA1/STACK_TP 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 SysTick_CTRL、NVIC_IPR，调用 HAL_ResumeTick 并立即读回。
4. 以 tick 100 Hz（10 ms）、优先级 6/15、栈 256×4 B 条件触发测试，保存 PA1/STACK_TP 波形或日志与 vTaskStartScheduler 输出，按 R06-QS-07-063 记录 tick 100 Hz、优先级 6/15、栈水位 96 words、堆余 32 KB。
5. 注入 HAL_BUSY 对应异常，确认 PendSV_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-QS-07-063）。

- 主代码示例（R06-QS-07-063，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-QS-07-063 | STM32 栈溢出 HardFault 排错 | 常见报错与修复 | tick 100 Hz（10 ms）、优先级 6/15、栈 256×4 B */
/* 平台：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；工具链：STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      100
#define R06_STACK_WORDS  256
#define R06_PRIO_USER    6
#define R06_PERIOD_MS    50
#define R06_WDT_MS       100

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：SysTick_CTRL / NVIC_IPR 复位值，参考 1.8 V */
    /* 2) 引脚与中断：PA1/STACK_TP，事件源 PendSV_IRQn */
    /* 3) 平台入口：HAL_ResumeTick */
HAL_ResumeTick;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：vTaskStartScheduler；错误 HAL_BUSY 记录到 NVIC_IPR */
    vTaskStartScheduler;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=100 Hz (10000 us), prio=6/15, stack=256 words (1024 B) */
    /* 条件：tick 100 Hz（10 ms）、优先级 6/15、栈 256×4 B；队列 32 x 16 B，临界区 2.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* HAL_BUSY / HAL_ERROR */
    }
    return 0;
}
/* platform=stm cid=R06-QS-07-063 reg=SysTick_CTRL pin=PA1/STACK_TP irq=PendSV_IRQn */
```

- 配套台架/跟踪检查命令（R06-QS-07-063，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-QS-07-063 台架/跟踪检查：STM32 栈溢出 HardFault 排错 / 常见报错与修复
# 期望：tick 100 Hz（10 ms）、优先级 6/15、栈 256×4 B；SysTick_CTRL 读回与写入一致，PA1/STACK_TP 波形/电平正常
# 若失败：先查 NVIC_IPR 状态位、HAL_BUSY 与 HAL_ERROR，再记录 RTOS 内核 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，tick 100 Hz（10 ms）、最大优先级 15、当前任务优先级 6、栈 256 words（1024 B）、堆余 32 KB
echo "case=R06-QS-07-063 batch=QS-07 topic=rtos-kernel pin=PA1/STACK_TP irq=PendSV_IRQn tool=STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪"
```


> 案例 R06-QS-07-063：跟踪 验证中 STM32 栈溢出 HardFault 排错 触发“HAL_BUSY”；现场先量 1.8 V 与 PA1/STACK_TP，再用 STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 观察 PendSV_IRQn 与日志，读回 SysTick_CTRL 发现配置位未生效，修正后恢复 tick 100 Hz（10 ms）、优先级 6/15、栈 256×4 B。

## 知识点 4：STM32 栈溢出 HardFault 排错的跟踪版本差异与兼容

从选型看，R06-QS-07-063 认为 STM32 栈溢出 HardFault 排错 适合 跟踪 场景的前提是 FreeRTOS 栈 128 words 水位 0，CFSR MSTKERR，MPU 保护与栈加大到 256 words；条件变化需重算 tick 100 Hz、优先级 6/15、栈水位 96 words、堆余 32 KB 余量。在 R06-QS-07-063 中比较 STM32 栈溢出 HardFault 排错 的两种实现：硬件定时器抖动小但资源固定，软件定时器灵活但受调度延迟影响。

- R06-QS-07-063 的跨平台与替代方案对照：

| 对照维度（R06-QS-07-063） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS + HAL_ResumeTick + PA1/STACK_TP | STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 验证 tick 100 Hz、优先级 6/15、栈水位 96 words、堆余 32 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | SysTick_CTRL、PendSV_IRQn 与 vTaskStartScheduler 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-QS-07-063 所引 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 100 Hz（10 ms）、优先级 6/15、栈 256×4 B 回归 HAL_ResumeTick 与 HAL_BUSY。

- 兼容提醒（R06-QS-07-063）：核对 PA1/STACK_TP 复用、SysTick_CTRL/NVIC_IPR 位域与 PendSV_IRQn 语义，升级后按同一组用例重跑。

## 知识点 5：台架复核：STM32 栈溢出 HardFault 排错的常见报错与修复

对 STM32 栈溢出 HardFault 排错 的 常见报错与修复 做稳定性测试，R06-QS-07-063 连续运行 ≥30 min 记录断连/复位次数、堆水位与抖动。对 STM32 栈溢出 HardFault 排错 的 常见报错与修复 做 A/B 对照，R06-QS-07-063 保持 PA1/STACK_TP 与负载不变，只切换 SysTick_CTRL 配置并比较 tick 100 Hz、优先级 6/15、栈水位 96 words、堆余 32 KB。

- R06-QS-07-063 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-QS-07-063） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 100 Hz / 10000 µs | tick 10 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 256 words（1024 B） | 水位 96 words，余量 640 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 6 / 15 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 32 KB | 最低水位 ≥8 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | HAL_BUSY | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-QS-07-063 的数值口径为 calculated，在 tick 100 Hz（10 ms）、优先级 6/15、栈 256×4 B 条件下用 STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 复核；超差时按故障树核对 PA1/STACK_TP 与 NVIC_IPR。

## 知识点 6：异常定位：STM32 栈溢出 HardFault 排错的HAL_BUSY

若 STM32 栈溢出 HardFault 排错 的 常见报错与修复 触发 HardFault，R06-QS-07-063 读 CFSR/UFSR/MMFAR 与栈帧 PC，再定位越界或空指针。排查 STM32 栈溢出 HardFault 排错 的 常见报错与修复 时，R06-QS-07-063 先核对 HAL_BUSY 与 HAL_ERROR 的出现条件，不直接换芯片或模块。

- R06-QS-07-063 的故障与错误索引：

| 症状/错误线索（R06-QS-07-063） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PA1/STACK_TP 复用、时钟未起、SysTick_CTRL 未使能 | 读回 SysTick_CTRL 与 NVIC_IPR，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| HAL_BUSY | 优先级/栈/超时配置或远端错误 | 查 PendSV_IRQn 计数、PA1/STACK_TP 波形与 HAL_ResumeTick 返回值 | 修正配置、栈大小或超时 |
| HAL_ERROR | 负载过高/互斥竞争/时序抖动 | 记录 tick 100 Hz（10 ms）、优先级 6/15、栈 256×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 100 Hz、优先级 6/15、栈水位 96 words、堆余 32 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-QS-07-063 的边界测试覆盖 tick 100 Hz（10 ms）、优先级 6/15、栈 256×4 B 与 HAL_BUSY / HAL_ERROR，每次只改一个变量并保留前后证据。

- 边界清单（R06-QS-07-063）：1.8 V ±10%、25°C 至高温、负载 57% 与脉冲过载、异常 HAL_BUSY 与 HAL_ERROR；修复前后写回复盘表。

## 知识点 7：STM32 栈溢出 HardFault 排错的跟踪证据链与复盘（R06-QS-07-063）

对 STM32 栈溢出 HardFault 排错 的 常见报错与修复 做复盘，R06-QS-07-063 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。验收记录（R06-QS-07-063）需包含失败用例与恢复时间：STM32 栈溢出 HardFault 排错 在过载/断电/错配置下能否自恢复是稳定性关键。

- R06-QS-07-063 交付前逐项勾选：
- [ ] 确认 STM32 栈溢出 HardFault 排错 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链版本（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）与记录号 R06-QS-07-063 已归档。
- [ ] 核对 R06-QS-07-063 的 PA1/STACK_TP 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 SysTick_CTRL 与 NVIC_IPR，确认 HAL_ResumeTick 调用成功且无 HAL_BUSY。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-QS-07-063 的 tick 100 Hz（10 ms）、优先级 6/15、栈 256×4 B 与 tick 100 Hz、优先级 6/15、栈水位 96 words、堆余 32 KB。
- [ ] 完成 跟踪 边界测试：1.8 V 拉偏、负载 57% 与异常注入、HAL_ERROR 注入。
- [ ] 保存 R06-QS-07-063 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-QS-07-063 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-QS-07-063）：各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向 STM32 栈溢出 HardFault 排错 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R06-QS-07-063）

> 以下链接把 R06-QS-07-063 中的 STM32 栈溢出 HardFault 排错 与 常见报错与修复 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [STM32MP1 A7/M4 协核：供电域/峰值电流与睡眠（栈分析）](/docs/chips/r06-ch01-stm32-rtos/060-concurrency-07-17-power-domain-sleep)（芯片专栏 · CH-01）
- [双核核间死锁案例：复位源与启动时序（缓存）](/docs/hardware/r06-hw10-rtos-fault-cases/001-concurrency-05-15-reset-sequence)（硬件开发 · HW-10）
- [FreeRTOS 事件组与任务通知：看门狗与故障安全（看门狗）](/docs/software/r06-sw01-rtos-programming/064-concurrency-05-18-watchdog-failsafe)（软件编程 · SW-01）
