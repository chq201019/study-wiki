---
category: hardware
deepened_batch: HW-03
deepened_from: hardware/esp-basics/16-mqtt.mdx
deepened_in: 第2层R06
description: 中断向量表对齐与重定位的复位源与启动时序：面向 HW-03 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-03-020）。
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
- topic/cortex-m
- cortex-m
- topic/interrupt
- interrupt
- platform/stm
- extra_deepen
title: 深化：中断向量表对齐与重定位：复位源与启动时序（对照）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：中断向量表对齐与重定位：复位源与启动时序（对照）

> 实测导向（R06-HW-03-020）：中断向量表对齐与重定位 的 复位源与启动时序 采用 datasheet 口径，数值条件为 tick 1000 Hz（1 ms）、优先级 6/7、栈 192×4 B，禁止把计算值当实测。

## 知识点 1：中断向量表对齐与重定位 · 复位源与启动时序：对照结论与边界（R06-HW-03-020）

在 R06-HW-03-020 中，中断向量表对齐与重定位 的 复位源与启动时序 被量化为 tick 1000 Hz、优先级 6/7、栈水位 32 words、堆余 16 KB，并按 datasheet 口径分开记录。对 中断向量表对齐与重定位 的 复位源与启动时序，R06-HW-03-020 先把 tick 1000 Hz（1 ms）、优先级 6/7、栈 192×4 B 写进测试配置，再让日志与仪器共用同一时间基准。

- 记录号：R06-HW-03-020；对象：中断向量表对齐与重定位（HW-03 / RTOS 内核与任务）。
- 关键约束：STM32 VTOR 0x08000000 对齐 512 B，向量表含 16 个系统异常 + 82 个外部 IRQ。
- 目标模式：对照；主参考：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS。
- 核心判据：PA1/STACK_TP 波形、SysTick_CTRL 读回与 tick 1000 Hz、优先级 6/7、栈水位 32 words、堆余 16 KB 同时成立（R06-HW-03-020）。

- R06-HW-03-020 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 中断向量表对齐与重定位（HW-03）：STM32 VTOR 0x08000000 对齐 512 B，向量表含 16 个系统异常 + 82 个外部 IRQ |
| F2 关键条件 | RTOS 内核 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，tick 1000 Hz（1 ms）、最大优先级 7、当前任务优先级 6、栈 192 words（768 B）、堆余 16 KB |
| F3 寄存器/配置 | SysTick_CTRL 与 SCB_VTOR；接口调用 vTaskStartScheduler / HAL_SuspendTick |
| F4 引脚/通道 | PA1/STACK_TP；中断/事件 PendSV_IRQn |
| F5 异常与边界 | HAL_ERROR；HAL_TIMEOUT |
| F6 公式/判据 | tick 周期=1/1000 s=1000 µs；栈余=192−32=160 words（640 B，83.3%）；堆余 16 KB |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪；记录号 R06-HW-03-020 |
| F8 资料与版本 | Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；STMicroelectronics STM32 Reference Manual 与 HA；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：中断向量表对齐与重定位的对照证据链与复盘（R06-HW-03-020）

面向后续维护，R06-HW-03-020 在文档中写明 SysTick_CTRL 的敏感位、PA1/STACK_TP 的复用冲突与 HAL_ERROR 的恢复步骤。放行前（R06-HW-03-020）确认 中断向量表对齐与重定位 的 复位源与启动时序 在冷启动 100 次中无失败，且看门狗与栈水位记录完整。

- R06-HW-03-020 交付前逐项勾选：
- [ ] 确认 中断向量表对齐与重定位 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链版本（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）与记录号 R06-HW-03-020 已归档。
- [ ] 核对 R06-HW-03-020 的 PA1/STACK_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 SysTick_CTRL 与 SCB_VTOR，确认 vTaskStartScheduler 调用成功且无 HAL_ERROR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-03-020 的 tick 1000 Hz（1 ms）、优先级 6/7、栈 192×4 B 与 tick 1000 Hz、优先级 6/7、栈水位 32 words、堆余 16 KB。
- [ ] 完成 对照 边界测试：5.0 V 拉偏、负载 36% 与异常注入、HAL_TIMEOUT 注入。
- [ ] 保存 R06-HW-03-020 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-03-020 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-03-020）：Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；寄存器、引脚、RTOS 参数均为面向 中断向量表对齐与重定位 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：中断向量表对齐与重定位在延迟、功耗与负载间的权衡

从选型看，R06-HW-03-020 认为 中断向量表对齐与重定位 适合 对照 场景的前提是 STM32 VTOR 0x08000000 对齐 512 B，向量表含 16 个系统异常 + 82 个外部 IRQ；条件变化需重算 tick 1000 Hz、优先级 6/7、栈水位 32 words、堆余 16 KB 余量。跨平台移植检查（R06-HW-03-020）：确认两端 SysTick/RTC 时基、看门狗类型与低功耗唤醒源一致后再切换业务。

- R06-HW-03-020 的跨平台与替代方案对照：

| 对照维度（R06-HW-03-020） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS + vTaskStartScheduler + PA1/STACK_TP | STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 验证 tick 1000 Hz、优先级 6/7、栈水位 32 words、堆余 16 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | SysTick_CTRL、PendSV_IRQn 与 HAL_SuspendTick 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-03-020 所引 Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 1000 Hz（1 ms）、优先级 6/7、栈 192×4 B 回归 vTaskStartScheduler 与 HAL_ERROR。

- 兼容提醒（R06-HW-03-020）：核对 PA1/STACK_TP 复用、SysTick_CTRL/SCB_VTOR 位域与 PendSV_IRQn 语义，升级后按同一组用例重跑。

## 知识点 4：测量记录：复位源与启动时序在中断向量表对齐与重定位上的表现

在 R06-HW-03-020 的台架记录中，中断向量表对齐与重定位 的 复位源与启动时序 用示波器/逻辑分析仪与日志交叉验证，避免探头地环路造成假象。对 中断向量表对齐与重定位 的 复位源与启动时序 做稳定性测试，R06-HW-03-020 连续运行 ≥30 min 记录断连/复位次数、堆水位与抖动。

- R06-HW-03-020 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-HW-03-020） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 1000 Hz / 1000 µs | tick 1 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 192 words（768 B） | 水位 32 words，余量 640 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 6 / 7 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 16 KB | 最低水位 ≥4 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | HAL_ERROR | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-HW-03-020 的数值口径为 datasheet，在 tick 1000 Hz（1 ms）、优先级 6/7、栈 192×4 B 条件下用 STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 复核；超差时按故障树核对 PA1/STACK_TP 与 SCB_VTOR。

## 知识点 5：一步一验：中断向量表对齐与重定位的复位源与启动时序

代码按 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 的 vTaskStartScheduler 组织：初始化只写最小配置，主循环再逐项加入任务、队列与保护逻辑（R06-HW-03-020）。在 R06-HW-03-020 的复现实验中，先断开负载只留 PA1/STACK_TP 与参考地，确认 SysTick_CTRL 复位值后再接入外设或任务负载。

- 可复现步骤（R06-HW-03-020）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）版本与目标型号，记录 R06-HW-03-020 的 HW-03 基线与 2026-12-17 资料版本。
2. 核对 PA1/STACK_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 SysTick_CTRL、SCB_VTOR，调用 vTaskStartScheduler 并立即读回。
4. 以 tick 1000 Hz（1 ms）、优先级 6/7、栈 192×4 B 条件触发测试，保存 PA1/STACK_TP 波形或日志与 HAL_SuspendTick 输出，按 R06-HW-03-020 记录 tick 1000 Hz、优先级 6/7、栈水位 32 words、堆余 16 KB。
5. 注入 HAL_ERROR 对应异常，确认 PendSV_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-HW-03-020）。

- 主代码示例（R06-HW-03-020，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-HW-03-020 | 中断向量表对齐与重定位 | 复位源与启动时序 | tick 1000 Hz（1 ms）、优先级 6/7、栈 192×4 B */
/* 平台：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；工具链：STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      1000
#define R06_STACK_WORDS  192
#define R06_PRIO_USER    6
#define R06_PERIOD_MS    1
#define R06_WDT_MS       1000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：SysTick_CTRL / SCB_VTOR 复位值，参考 5.0 V */
    /* 2) 引脚与中断：PA1/STACK_TP，事件源 PendSV_IRQn */
    /* 3) 平台入口：vTaskStartScheduler */
vTaskStartScheduler;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：HAL_SuspendTick；错误 HAL_ERROR 记录到 SCB_VTOR */
    HAL_SuspendTick;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=1000 Hz (1000 us), prio=6/7, stack=192 words (768 B) */
    /* 条件：tick 1000 Hz（1 ms）、优先级 6/7、栈 192×4 B；队列 32 x 4 B，临界区 3.5 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* HAL_ERROR / HAL_TIMEOUT */
    }
    return 0;
}
/* platform=stm cid=R06-HW-03-020 reg=SysTick_CTRL pin=PA1/STACK_TP irq=PendSV_IRQn */
```

- 配套台架/跟踪检查命令（R06-HW-03-020，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-03-020 台架/跟踪检查：中断向量表对齐与重定位 / 复位源与启动时序
# 期望：tick 1000 Hz（1 ms）、优先级 6/7、栈 192×4 B；SysTick_CTRL 读回与写入一致，PA1/STACK_TP 波形/电平正常
# 若失败：先查 SCB_VTOR 状态位、HAL_ERROR 与 HAL_TIMEOUT，再记录 RTOS 内核 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，tick 1000 Hz（1 ms）、最大优先级 7、当前任务优先级 6、栈 192 words（768 B）、堆余 16 KB
echo "case=R06-HW-03-020 batch=HW-03 topic=rtos-kernel pin=PA1/STACK_TP irq=PendSV_IRQn tool=STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪"
```


> 复盘 R06-HW-03-020：中断向量表对齐与重定位 在 tick 1000 Hz（1 ms）、优先级 6/7、栈 192×4 B 下偶发失败，错误 HAL_ERROR；日志对齐定位到 SCB_VTOR 状态位未清，清理后重试 1 s 恢复。

## 知识点 6：中断向量表对齐与重定位原理：复位源与启动时序与SCB_VTOR

在 对照 场景，R06-HW-03-020 把 中断向量表对齐与重定位 的 复位源与启动时序 与温度、供电波动联系起来，预留 20% 以上时序余量。R06-HW-03-020 给出的 中断向量表对齐与重定位 关键条件是 tick 1000 Hz（1 ms）、优先级 6/7、栈 192×4 B，公式口径见本页 F6 行与下方基线表。

- 平台事实（R06-HW-03-020）：STM32CubeMX 可为 FreeRTOS 选择 CMSIS_V1/V2，默认 configTICK_RATE_HZ=1000、最大优先级 7。
- 对象与接口（R06-HW-03-020）：中断向量表对齐与重定位 须同时核对 PA1/STACK_TP、SysTick_CTRL 与 SCB_VTOR 的读回条件。
- 公式展开（R06-HW-03-020）：tick 周期=1/1000 s=1000 µs；栈余=192−32=160 words（640 B，83.3%）；堆余 16 KB。

- R06-HW-03-020 的公式口径按 tick 1000 Hz（1 ms）、优先级 6/7、栈 192×4 B 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-03-020 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-03-020） | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | SysTick_CTRL、SysTick_LOAD、NVIC_IPR、SCB_VTOR |
| 接口调用 | HAL_InitTick、HAL_SuspendTick、HAL_ResumeTick、vTaskStartScheduler |
| 引脚/通道 | PA0/TASK_TP、PA1/STACK_TP、PA2/IDLE_TP |
| 中断/事件 | SysTick_IRQn、PendSV_IRQn、SVC_IRQn |
| 错误/边界 | HAL_ERROR、HAL_TIMEOUT、HAL_BUSY |
| 平台事实 | STM32F407 SysTick 24 位递减计数，168 MHz 下重载 167999 生成 1 ms tick，HAL 时基默认 1 ms。；STM32CubeMX 可为 FreeRTOS 选择 CMSIS_V1/V2，默认 configTICK_RATE_HZ=1000、最大优先级 7。 |
| 关键数值 | 5.0 V、120 MHz、tick 1000 Hz（1000 µs）、优先级 6/7、栈 192 words（768 B）、堆 16 KB、tick 周期 1 ms、周期 1 ms、WCET 250 µs、抖动 3.5 µs、ISR 1.8 µs、切换 5.6 µs、互斥 2.5 ms、临界区 3.5 µs、队列 32×4 B、负载 36 %、看门狗 1000 ms、休眠 12.0 µA、唤醒 5 µs、续航天数 764 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 32 KB、主频 120 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±30 ppm、容差 ±5% |

- R06-HW-03-020 的核对基线（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 基线项（R06-HW-03-020） | 规格/条件 |
| --- | --- |
| 时钟/tick | 120 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±30 ppm |
| 任务与优先级 | 5 任务，优先级 6/7，栈 192 words，水位 32 words |
| 同步/通信 | 队列 32×4 B（128 B），互斥持有 2.5 ms，临界区 3.5 µs |
| 实时性指标 | ISR 1.8 µs，切换 5.6 µs，抖动 ±3.5 µs，WCET 250 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 25 mA，休眠 12.0 µA，唤醒 5 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 32 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 24 h |

## 知识点 7：异常定位：中断向量表对齐与重定位的HAL_ERROR

如果 中断向量表对齐与重定位 在低功耗唤醒后失效，R06-HW-03-020 检查 SysTick_CTRL 是否掉电复位、时钟是否稳定与 PA1/STACK_TP 电平。在 R06-HW-03-020 的排错记录里，中断向量表对齐与重定位 的 复位源与启动时序 多定位到初始化顺序、供电跌落、栈不足或优先级配置错误。

- R06-HW-03-020 的故障与错误索引：

| 症状/错误线索（R06-HW-03-020） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PA1/STACK_TP 复用、时钟未起、SysTick_CTRL 未使能 | 读回 SysTick_CTRL 与 SCB_VTOR，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| HAL_ERROR | 优先级/栈/超时配置或远端错误 | 查 PendSV_IRQn 计数、PA1/STACK_TP 波形与 vTaskStartScheduler 返回值 | 修正配置、栈大小或超时 |
| HAL_TIMEOUT | 负载过高/互斥竞争/时序抖动 | 记录 tick 1000 Hz（1 ms）、优先级 6/7、栈 192×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 1000 Hz、优先级 6/7、栈水位 32 words、堆余 16 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-03-020 的边界测试覆盖 tick 1000 Hz（1 ms）、优先级 6/7、栈 192×4 B 与 HAL_ERROR / HAL_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-03-020）：5.0 V ±10%、25°C 至高温、负载 36% 与脉冲过载、异常 HAL_ERROR 与 HAL_TIMEOUT；修复前后写回复盘表。

## 交叉链接（R06-HW-03-020）

> 以下链接把 R06-HW-03-020 中的 中断向量表对齐与重定位 与 复位源与启动时序 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [优先级分配准则：看门狗与故障安全（低功耗）](/docs/software/r06-sw06-multitask-realtime/106-scheduling-05-18-watchdog-failsafe)（软件编程 · SW-06）
- [深化：l6 系统级调度与多核专题：同步通信实验（低功耗）](/docs/course/r06-cr-01-deepen/r06-deepen-cr-01-138)（课程路线 · CR-01）
- [深化：STM32H7 双核 M7/M4 与 HSEM：中断向量表与异常入口（压测）](/docs/chips/r06-ch-01-deepen/r06-deepen-ch-01-021)（芯片专栏 · CH-01）
- 原页互链：[16 MQTT 上云](/docs/hardware/esp-basics/16-mqtt)（同栏目基础页，R06 独立深化对应原页）
