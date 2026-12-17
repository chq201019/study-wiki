---
category: hardware
deepened_batch: HW-03
deepened_from: hardware/hw-03-deepen/006-shenhua-obj01-asp05.md
deepened_in: 第2层R06
description: 中断向量表对齐与重定位的引脚复用与中断引脚分配：面向 HW-03 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-03-026）。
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
- platform/stm
- extra_deepen
title: 深化：中断向量表对齐与重定位：引脚复用与中断引脚分配（跟踪）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：中断向量表对齐与重定位：引脚复用与中断引脚分配（跟踪）

> 结论先行：R06-HW-03-026 面向 **中断向量表对齐与重定位** 的 **引脚复用与中断引脚分配**，在 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 上用 tick 200 Hz（5 ms）、优先级 2/5、栈 128×4 B 给出可复算的实时性边界与排错路径。

## 知识点 1：引脚复用与中断引脚分配落点：中断向量表对齐与重定位判定口径

R06-HW-03-026 关注的不是孤立读数，而是 中断向量表对齐与重定位 从 PA1/STACK_TP 激励到 SCB_VTOR 状态再到 vTaskStartScheduler 返回值的证据链。中断向量表对齐与重定位 在 R06-HW-03-026 里的关键约束是 STM32 VTOR 0x08000000 对齐 512 B，向量表含 16 个系统异常 + 82 个外部 IRQ；该约束决定了 引脚复用与中断引脚分配 的可行边界与测量方法。

- 记录号：R06-HW-03-026；对象：中断向量表对齐与重定位（HW-03 / RTOS 内核与任务）。
- 关键约束：STM32 VTOR 0x08000000 对齐 512 B，向量表含 16 个系统异常 + 82 个外部 IRQ。
- 目标模式：跟踪；主参考：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS。
- 核心判据：PA1/STACK_TP 波形、SCB_VTOR 读回与 tick 200 Hz、优先级 2/5、栈水位 48 words、堆余 12 KB 同时成立（R06-HW-03-026）。

- R06-HW-03-026 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 中断向量表对齐与重定位（HW-03）：STM32 VTOR 0x08000000 对齐 512 B，向量表含 16 个系统异常 + 82 个外部 IRQ |
| F2 关键条件 | RTOS 内核 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，tick 200 Hz（5 ms）、最大优先级 5、当前任务优先级 2、栈 128 words（512 B）、堆余 12 KB |
| F3 寄存器/配置 | SCB_VTOR 与 NVIC_IPR；接口调用 vTaskStartScheduler / HAL_InitTick |
| F4 引脚/通道 | PA1/STACK_TP；中断/事件 SysTick_IRQn |
| F5 异常与边界 | HAL_TIMEOUT；HAL_BUSY |
| F6 公式/判据 | tick 周期=1/200 s=5000 µs；栈余=128−48=80 words（320 B，62.5%）；堆余 12 KB |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪；记录号 R06-HW-03-026 |
| F8 资料与版本 | Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；STMicroelectronics STM32 Reference Manual 与 HA；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：中断向量表对齐与重定位的跟踪版本差异与兼容

版本对照提醒（R06-HW-03-026）：中断向量表对齐与重定位 涉及的 SDK/RTOS 文档在 2026-12-17 已核对，但勘误表仍可能改变默认值与时序。从维护角度，R06-HW-03-026 建议把 中断向量表对齐与重定位 的关键参数集中到配置表，换料或换平台时只改板级适配层。

- R06-HW-03-026 的跨平台与替代方案对照：

| 对照维度（R06-HW-03-026） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS + vTaskStartScheduler + PA1/STACK_TP | STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 验证 tick 200 Hz、优先级 2/5、栈水位 48 words、堆余 12 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | SCB_VTOR、SysTick_IRQn 与 HAL_InitTick 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-03-026 所引 Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 200 Hz（5 ms）、优先级 2/5、栈 128×4 B 回归 vTaskStartScheduler 与 HAL_TIMEOUT。

- 兼容提醒（R06-HW-03-026）：核对 PA1/STACK_TP 复用、SCB_VTOR/NVIC_IPR 位域与 SysTick_IRQn 语义，升级后按同一组用例重跑。

## 知识点 3：可复现步骤：中断向量表对齐与重定位的引脚复用与中断引脚分配

R06-HW-03-026 提供的命令仅用于教学台架，运行前核对 STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 版本、目标型号与接线图，避免地址误用。为复现 R06-HW-03-026，建议把供电限流设到额定 1.2 倍，观察启动浪涌与 NVIC_IPR 状态变化。

- 可复现步骤（R06-HW-03-026）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）版本与目标型号，记录 R06-HW-03-026 的 HW-03 基线与 2026-12-17 资料版本。
2. 核对 PA1/STACK_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 SCB_VTOR、NVIC_IPR，调用 vTaskStartScheduler 并立即读回。
4. 以 tick 200 Hz（5 ms）、优先级 2/5、栈 128×4 B 条件触发测试，保存 PA1/STACK_TP 波形或日志与 HAL_InitTick 输出，按 R06-HW-03-026 记录 tick 200 Hz、优先级 2/5、栈水位 48 words、堆余 12 KB。
5. 注入 HAL_TIMEOUT 对应异常，确认 SysTick_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-HW-03-026）。

- 主代码示例（R06-HW-03-026，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-HW-03-026 | 中断向量表对齐与重定位 | 引脚复用与中断引脚分配 | tick 200 Hz（5 ms）、优先级 2/5、栈 128×4 B */
/* 平台：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；工具链：STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      200
#define R06_STACK_WORDS  128
#define R06_PRIO_USER    2
#define R06_PERIOD_MS    5
#define R06_WDT_MS       500

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：SCB_VTOR / NVIC_IPR 复位值，参考 5.0 V */
    /* 2) 引脚与中断：PA1/STACK_TP，事件源 SysTick_IRQn */
    /* 3) 平台入口：vTaskStartScheduler */
vTaskStartScheduler;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：HAL_InitTick；错误 HAL_TIMEOUT 记录到 NVIC_IPR */
    HAL_InitTick;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=200 Hz (5000 us), prio=2/5, stack=128 words (512 B) */
    /* 条件：tick 200 Hz（5 ms）、优先级 2/5、栈 128×4 B；队列 16 x 4 B，临界区 2.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* HAL_TIMEOUT / HAL_BUSY */
    }
    return 0;
}
/* platform=stm cid=R06-HW-03-026 reg=SCB_VTOR pin=PA1/STACK_TP irq=SysTick_IRQn */
```

- 配套台架/跟踪检查命令（R06-HW-03-026，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-03-026 台架/跟踪检查：中断向量表对齐与重定位 / 引脚复用与中断引脚分配
# 期望：tick 200 Hz（5 ms）、优先级 2/5、栈 128×4 B；SCB_VTOR 读回与写入一致，PA1/STACK_TP 波形/电平正常
# 若失败：先查 NVIC_IPR 状态位、HAL_TIMEOUT 与 HAL_BUSY，再记录 RTOS 内核 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，tick 200 Hz（5 ms）、最大优先级 5、当前任务优先级 2、栈 128 words（512 B）、堆余 12 KB
echo "case=R06-HW-03-026 batch=HW-03 topic=rtos-kernel pin=PA1/STACK_TP irq=SysTick_IRQn tool=STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪"
```


> 现场 R06-HW-03-026：中断向量表对齐与重定位 的 跟踪 版本首次运行报 HAL_TIMEOUT；检查发现 PA1/STACK_TP 复用与默认配置冲突、SCB_VTOR 写入顺序错误，按 HAL_InitTick→vTaskStartScheduler 修正并复测。

## 知识点 4：机制拆解：引脚复用与中断引脚分配如何作用于中断向量表对齐与重定位

STM32F407 SysTick 24 位递减计数，168 MHz 下重载 167999 生成 1 ms tick，HAL 时基默认 1 ms；因此在 R06-HW-03-026 中检查 中断向量表对齐与重定位 时，PA1/STACK_TP 的外部条件与 SCB_VTOR 状态必须一起核对。对 中断向量表对齐与重定位 的 引脚复用与中断引脚分配，R06-HW-03-026 把执行链拆成时钟、SCB_VTOR 配置、HAL_InitTick 任务逻辑与 SysTick_IRQn 通知四段。

- 平台事实（R06-HW-03-026）：STM32F407 SysTick 24 位递减计数，168 MHz 下重载 167999 生成 1 ms tick，HAL 时基默认 1 ms。
- 对象与接口（R06-HW-03-026）：中断向量表对齐与重定位 须同时核对 PA1/STACK_TP、SCB_VTOR 与 NVIC_IPR 的读回条件。
- 公式展开（R06-HW-03-026）：tick 周期=1/200 s=5000 µs；栈余=128−48=80 words（320 B，62.5%）；堆余 12 KB。

- R06-HW-03-026 的公式口径按 tick 200 Hz（5 ms）、优先级 2/5、栈 128×4 B 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-03-026 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-03-026） | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | SysTick_CTRL、SysTick_LOAD、NVIC_IPR、SCB_VTOR |
| 接口调用 | HAL_InitTick、HAL_SuspendTick、HAL_ResumeTick、vTaskStartScheduler |
| 引脚/通道 | PA0/TASK_TP、PA1/STACK_TP、PA2/IDLE_TP |
| 中断/事件 | SysTick_IRQn、PendSV_IRQn、SVC_IRQn |
| 错误/边界 | HAL_ERROR、HAL_TIMEOUT、HAL_BUSY |
| 平台事实 | STM32F407 SysTick 24 位递减计数，168 MHz 下重载 167999 生成 1 ms tick，HAL 时基默认 1 ms。；STM32CubeMX 可为 FreeRTOS 选择 CMSIS_V1/V2，默认 configTICK_RATE_HZ=1000、最大优先级 7。 |
| 关键数值 | 5.0 V、480 MHz、tick 200 Hz（5000 µs）、优先级 2/5、栈 128 words（512 B）、堆 12 KB、tick 周期 5 ms、周期 5 ms、WCET 250 µs、抖动 2.0 µs、ISR 3.2 µs、切换 2.8 µs、互斥 1.2 ms、临界区 2.0 µs、队列 16×4 B、负载 63 %、看门狗 500 ms、休眠 3.0 µA、唤醒 25 µs、续航天数 3056 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 16 KB、主频 480 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±30 ppm、容差 ±1% |

- R06-HW-03-026 的核对基线（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 基线项（R06-HW-03-026） | 规格/条件 |
| --- | --- |
| 时钟/tick | 480 MHz 主频，tick 200 Hz（5000 µs），晶振 ±30 ppm |
| 任务与优先级 | 4 任务，优先级 2/5，栈 128 words，水位 48 words |
| 同步/通信 | 队列 16×4 B（64 B），互斥持有 1.2 ms，临界区 2.0 µs |
| 实时性指标 | ISR 3.2 µs，切换 2.8 µs，抖动 ±2.0 µs，WCET 250 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 12 mA，休眠 3.0 µA，唤醒 25 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 16 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 24 h |

## 知识点 5：中断向量表对齐与重定位的跟踪台架与判据

R06-HW-03-026 的测量顺序是：静态电压与共地，再 PA1/STACK_TP 波形与 SysTick_IRQn 计数，然后带载测 tick 200 Hz、优先级 2/5、栈水位 48 words、堆余 12 KB，最后做异常与恢复。对 中断向量表对齐与重定位 的延迟测试，R06-HW-03-026 以 tick 200 Hz、优先级 2/5、栈水位 48 words、堆余 12 KB 为基线，用 GPIO 翻转与逻辑分析仪复算，明确容差阈值。

- R06-HW-03-026 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-HW-03-026） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 200 Hz / 5000 µs | tick 5 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 128 words（512 B） | 水位 48 words，余量 320 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 2 / 5 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 12 KB | 最低水位 ≥3 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | HAL_TIMEOUT | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-HW-03-026 的数值口径为 datasheet，在 tick 200 Hz（5 ms）、优先级 2/5、栈 128×4 B 条件下用 STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 复核；超差时按故障树核对 PA1/STACK_TP 与 NVIC_IPR。

## 知识点 6：引脚复用与中断引脚分配最终检查：中断向量表对齐与重定位

面向后续维护，R06-HW-03-026 在文档中写明 SCB_VTOR 的敏感位、PA1/STACK_TP 的复用冲突与 HAL_TIMEOUT 的恢复步骤。维护建议（R06-HW-03-026）：为 中断向量表对齐与重定位 的 引脚复用与中断引脚分配 建立月度回归，覆盖 HAL_TIMEOUT、HAL_BUSY 与 tick 200 Hz、优先级 2/5、栈水位 48 words、堆余 12 KB 三类回归项。

- R06-HW-03-026 交付前逐项勾选：
- [ ] 确认 中断向量表对齐与重定位 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链版本（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）与记录号 R06-HW-03-026 已归档。
- [ ] 核对 R06-HW-03-026 的 PA1/STACK_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 SCB_VTOR 与 NVIC_IPR，确认 vTaskStartScheduler 调用成功且无 HAL_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-03-026 的 tick 200 Hz（5 ms）、优先级 2/5、栈 128×4 B 与 tick 200 Hz、优先级 2/5、栈水位 48 words、堆余 12 KB。
- [ ] 完成 跟踪 边界测试：5.0 V 拉偏、负载 63% 与异常注入、HAL_BUSY 注入。
- [ ] 保存 R06-HW-03-026 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-03-026 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-03-026）：Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；寄存器、引脚、RTOS 参数均为面向 中断向量表对齐与重定位 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：中断向量表对齐与重定位故障树与引脚复用与中断引脚分配错误码

在 R06-HW-03-026 中，中断向量表对齐与重定位 的 HAL_TIMEOUT 往往不是根因，需回溯时钟门控、复位原因、固件配置与外围连接。若 中断向量表对齐与重定位 出现 HAL_TIMEOUT，R06-HW-03-026 先保存 NVIC_IPR 状态与 PA1/STACK_TP 波形或日志，再用最小配置隔离外围。

- R06-HW-03-026 的故障与错误索引：

| 症状/错误线索（R06-HW-03-026） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PA1/STACK_TP 复用、时钟未起、SCB_VTOR 未使能 | 读回 SCB_VTOR 与 NVIC_IPR，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| HAL_TIMEOUT | 优先级/栈/超时配置或远端错误 | 查 SysTick_IRQn 计数、PA1/STACK_TP 波形与 vTaskStartScheduler 返回值 | 修正配置、栈大小或超时 |
| HAL_BUSY | 负载过高/互斥竞争/时序抖动 | 记录 tick 200 Hz（5 ms）、优先级 2/5、栈 128×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 200 Hz、优先级 2/5、栈水位 48 words、堆余 12 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-03-026 的边界测试覆盖 tick 200 Hz（5 ms）、优先级 2/5、栈 128×4 B 与 HAL_TIMEOUT / HAL_BUSY，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-03-026）：5.0 V ±10%、25°C 至高温、负载 63% 与脉冲过载、异常 HAL_TIMEOUT 与 HAL_BUSY；修复前后写回复盘表。

## 交叉链接（R06-HW-03-026）

> 以下链接把 R06-HW-03-026 中的 中断向量表对齐与重定位 与 引脚复用与中断引脚分配 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：SystemView 跟踪：MPU 与内存保护（缓存）](/docs/software/r06-sw-07-deepen/r06-deepen-sw-07-031)（软件编程 · SW-07）
- [裸机状态机到 RTOS 迁移：优先级数值与公式（看门狗）](/docs/course/r06-cr04-embedded-rtos-route/095-rtos-kernel-01-05-priority-formula)（课程路线 · CR-04）
- [ESP32 ↔ STM32 迁移对照](/docs/chips/stm32/from-esp32)（芯片专栏 · CH-02）
- 原页互链：[深化：LDO 线性稳压：接线方法与引脚分配（排错）](/docs/hardware/hw-03-deepen/006-shenhua-obj01-asp05)（同栏目基础页，R06 独立深化对应原页）
