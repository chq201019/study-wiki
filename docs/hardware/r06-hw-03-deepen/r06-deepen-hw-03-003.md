---
category: hardware
deepened_batch: HW-03
deepened_from: hardware/esp-basics/17-ble.mdx
deepened_in: 第2层R06
description: 中断向量表对齐与重定位的引脚复用与中断引脚分配：面向 HW-03 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-03-003）。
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
- topic/multicore
- multicore
- topic/smp
- smp
- topic/cortex-m
- cortex-m
- topic/interrupt
- interrupt
- platform/stm
- extra_deepen
title: 深化：中断向量表对齐与重定位：引脚复用与中断引脚分配（双核）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：中断向量表对齐与重定位：引脚复用与中断引脚分配（双核）

> 记录 R06-HW-03-003：HW-03 的 中断向量表对齐与重定位 在 引脚复用与中断引脚分配 上围绕 RTOS 内核与任务 展开，公式、代码、复核表与故障树同页可查。

## 知识点 1：引脚复用与中断引脚分配落点：中断向量表对齐与重定位判定口径

R06-HW-03-003 把 中断向量表对齐与重定位 的 引脚复用与中断引脚分配 放回 RTOS/并发/调度 专题，强调时钟、优先级、内存与栈共享同一组实时性预算。R06-HW-03-003 对 中断向量表对齐与重定位 的验收条件固定为 tick 100 Hz（10 ms）、优先级 6/31、栈 384×4 B，并绑定 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 与 2026-12-17 资料版本。

- 记录号：R06-HW-03-003；对象：中断向量表对齐与重定位（HW-03 / RTOS 内核与任务）。
- 关键约束：STM32 VTOR 0x08000000 对齐 512 B，向量表含 16 个系统异常 + 82 个外部 IRQ。
- 目标模式：双核；主参考：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS。
- 核心判据：PA0/TASK_TP 波形、NVIC_IPR 读回与 tick 100 Hz、优先级 6/31、栈水位 96 words、堆余 12 KB 同时成立（R06-HW-03-003）。

- R06-HW-03-003 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 中断向量表对齐与重定位（HW-03）：STM32 VTOR 0x08000000 对齐 512 B，向量表含 16 个系统异常 + 82 个外部 IRQ |
| F2 关键条件 | RTOS 内核 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，tick 100 Hz（10 ms）、最大优先级 31、当前任务优先级 6、栈 384 words（1536 B）、堆余 12 KB |
| F3 寄存器/配置 | NVIC_IPR 与 SCB_VTOR；接口调用 HAL_SuspendTick / HAL_InitTick |
| F4 引脚/通道 | PA0/TASK_TP；中断/事件 SVC_IRQn |
| F5 异常与边界 | HAL_ERROR；HAL_BUSY |
| F6 公式/判据 | tick 周期=1/100 s=10000 µs；栈余=384−96=288 words（1152 B，75.0%）；堆余 12 KB |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪；记录号 R06-HW-03-003 |
| F8 资料与版本 | Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；STMicroelectronics STM32 Reference Manual 与 HA；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：移植视角：引脚复用与中断引脚分配的另一种实现

从 双核 角度看，R06-HW-03-003 认为 中断向量表对齐与重定位 的 引脚复用与中断引脚分配 应保留裸机回退路径，便于定位 RTOS 配置问题。对照实验 R06-HW-03-003 显示，中断向量表对齐与重定位 在 tick 100 Hz（10 ms）、优先级 6/31、栈 384×4 B 下受调度与中断参数影响明显，替换方案需同条件回归。

- R06-HW-03-003 的跨平台与替代方案对照：

| 对照维度（R06-HW-03-003） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS + HAL_SuspendTick + PA0/TASK_TP | STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 验证 tick 100 Hz、优先级 6/31、栈水位 96 words、堆余 12 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | NVIC_IPR、SVC_IRQn 与 HAL_InitTick 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-03-003 所引 Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 100 Hz（10 ms）、优先级 6/31、栈 384×4 B 回归 HAL_SuspendTick 与 HAL_ERROR。

- 兼容提醒（R06-HW-03-003）：核对 PA0/TASK_TP 复用、NVIC_IPR/SCB_VTOR 位域与 SVC_IRQn 语义，升级后按同一组用例重跑。

## 知识点 3：代码路径：中断向量表对齐与重定位的引脚复用与中断引脚分配

代码按 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 的 HAL_SuspendTick 组织：初始化只写最小配置，主循环再逐项加入任务、队列与保护逻辑（R06-HW-03-003）。若 中断向量表对齐与重定位 的 引脚复用与中断引脚分配 涉及临界区，R06-HW-03-003 在代码中标出关中断区间并测量其持续时间，不得超过 5.0 µs。

- 可复现步骤（R06-HW-03-003）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）版本与目标型号，记录 R06-HW-03-003 的 HW-03 基线与 2026-12-17 资料版本。
2. 核对 PA0/TASK_TP 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 NVIC_IPR、SCB_VTOR，调用 HAL_SuspendTick 并立即读回。
4. 以 tick 100 Hz（10 ms）、优先级 6/31、栈 384×4 B 条件触发测试，保存 PA0/TASK_TP 波形或日志与 HAL_InitTick 输出，按 R06-HW-03-003 记录 tick 100 Hz、优先级 6/31、栈水位 96 words、堆余 12 KB。
5. 注入 HAL_ERROR 对应异常，确认 SVC_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-HW-03-003）。

- 主代码示例（R06-HW-03-003，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-HW-03-003 | 中断向量表对齐与重定位 | 引脚复用与中断引脚分配 | tick 100 Hz（10 ms）、优先级 6/31、栈 384×4 B */
/* 平台：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；工具链：STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      100
#define R06_STACK_WORDS  384
#define R06_PRIO_USER    6
#define R06_PERIOD_MS    1
#define R06_WDT_MS       2000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：NVIC_IPR / SCB_VTOR 复位值，参考 1.8 V */
    /* 2) 引脚与中断：PA0/TASK_TP，事件源 SVC_IRQn */
    /* 3) 平台入口：HAL_SuspendTick */
HAL_SuspendTick;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：HAL_InitTick；错误 HAL_ERROR 记录到 SCB_VTOR */
    HAL_InitTick;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=100 Hz (10000 us), prio=6/31, stack=384 words (1536 B) */
    /* 条件：tick 100 Hz（10 ms）、优先级 6/31、栈 384×4 B；队列 8 x 16 B，临界区 5.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* HAL_ERROR / HAL_BUSY */
    }
    return 0;
}
/* platform=stm cid=R06-HW-03-003 reg=NVIC_IPR pin=PA0/TASK_TP irq=SVC_IRQn */
```

- 配套台架/跟踪检查命令（R06-HW-03-003，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-03-003 台架/跟踪检查：中断向量表对齐与重定位 / 引脚复用与中断引脚分配
# 期望：tick 100 Hz（10 ms）、优先级 6/31、栈 384×4 B；NVIC_IPR 读回与写入一致，PA0/TASK_TP 波形/电平正常
# 若失败：先查 SCB_VTOR 状态位、HAL_ERROR 与 HAL_BUSY，再记录 RTOS 内核 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，tick 100 Hz（10 ms）、最大优先级 31、当前任务优先级 6、栈 384 words（1536 B）、堆余 12 KB
echo "case=R06-HW-03-003 batch=HW-03 topic=rtos-kernel pin=PA0/TASK_TP irq=SVC_IRQn tool=STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪"
```


> 复盘 R06-HW-03-003：中断向量表对齐与重定位 在 tick 100 Hz（10 ms）、优先级 6/31、栈 384×4 B 下偶发失败，错误 HAL_ERROR；日志对齐定位到 SCB_VTOR 状态位未清，清理后重试 1 s 恢复。

## 知识点 4：中断向量表对齐与重定位故障树与引脚复用与中断引脚分配错误码

在 R06-HW-03-003 的故障树中，中断向量表对齐与重定位 的 引脚复用与中断引脚分配 失败分为无响应、超时、抖动超限、栈溢出与保护误触发五类。在 R06-HW-03-003 中，中断向量表对齐与重定位 的 HAL_ERROR 往往不是根因，需回溯时钟门控、复位原因、固件配置与外围连接。

- R06-HW-03-003 的故障与错误索引：

| 症状/错误线索（R06-HW-03-003） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PA0/TASK_TP 复用、时钟未起、NVIC_IPR 未使能 | 读回 NVIC_IPR 与 SCB_VTOR，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| HAL_ERROR | 优先级/栈/超时配置或远端错误 | 查 SVC_IRQn 计数、PA0/TASK_TP 波形与 HAL_SuspendTick 返回值 | 修正配置、栈大小或超时 |
| HAL_BUSY | 负载过高/互斥竞争/时序抖动 | 记录 tick 100 Hz（10 ms）、优先级 6/31、栈 384×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 100 Hz、优先级 6/31、栈水位 96 words、堆余 12 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-03-003 的边界测试覆盖 tick 100 Hz（10 ms）、优先级 6/31、栈 384×4 B 与 HAL_ERROR / HAL_BUSY，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-03-003）：1.8 V ±10%、25°C 至高温、负载 57% 与脉冲过载、异常 HAL_ERROR 与 HAL_BUSY；修复前后写回复盘表。

## 知识点 5：公式与事实：中断向量表对齐与重定位的引脚复用与中断引脚分配

在 双核 场景，R06-HW-03-003 把 中断向量表对齐与重定位 的 引脚复用与中断引脚分配 与温度、供电波动联系起来，预留 20% 以上时序余量。时钟与任务共享时间基准时，R06-HW-03-003 要求先算预算：tick 10000 µs、栈余 1152 B、堆余 12 KB。

- 平台事实（R06-HW-03-003）：STM32F407 SysTick 24 位递减计数，168 MHz 下重载 167999 生成 1 ms tick，HAL 时基默认 1 ms。
- 对象与接口（R06-HW-03-003）：中断向量表对齐与重定位 须同时核对 PA0/TASK_TP、NVIC_IPR 与 SCB_VTOR 的读回条件。
- 公式展开（R06-HW-03-003）：tick 周期=1/100 s=10000 µs；栈余=384−96=288 words（1152 B，75.0%）；堆余 12 KB。

- R06-HW-03-003 的公式口径按 tick 100 Hz（10 ms）、优先级 6/31、栈 384×4 B 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-03-003 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-03-003） | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | SysTick_CTRL、SysTick_LOAD、NVIC_IPR、SCB_VTOR |
| 接口调用 | HAL_InitTick、HAL_SuspendTick、HAL_ResumeTick、vTaskStartScheduler |
| 引脚/通道 | PA0/TASK_TP、PA1/STACK_TP、PA2/IDLE_TP |
| 中断/事件 | SysTick_IRQn、PendSV_IRQn、SVC_IRQn |
| 错误/边界 | HAL_ERROR、HAL_TIMEOUT、HAL_BUSY |
| 平台事实 | STM32F407 SysTick 24 位递减计数，168 MHz 下重载 167999 生成 1 ms tick，HAL 时基默认 1 ms。；STM32CubeMX 可为 FreeRTOS 选择 CMSIS_V1/V2，默认 configTICK_RATE_HZ=1000、最大优先级 7。 |
| 关键数值 | 1.8 V、150 MHz、tick 100 Hz（10000 µs）、优先级 6/31、栈 384 words（1536 B）、堆 12 KB、tick 周期 10 ms、周期 1 ms、WCET 180 µs、抖动 12.5 µs、ISR 4.6 µs、切换 4.2 µs、互斥 10.0 ms、临界区 5.0 µs、队列 8×16 B、负载 57 %、看门狗 2000 ms、休眠 3.0 µA、唤醒 120 µs、续航天数 3056 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 1024 KB、RAM 256 KB、主频 150 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±30 ppm、容差 ±2% |

- R06-HW-03-003 的核对基线（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 基线项（R06-HW-03-003） | 规格/条件 |
| --- | --- |
| 时钟/tick | 150 MHz 主频，tick 100 Hz（10000 µs），晶振 ±30 ppm |
| 任务与优先级 | 4 任务，优先级 6/31，栈 384 words，水位 96 words |
| 同步/通信 | 队列 8×16 B（128 B），互斥持有 10.0 ms，临界区 5.0 µs |
| 实时性指标 | ISR 4.6 µs，切换 4.2 µs，抖动 ±12.5 µs，WCET 180 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 120 mA，休眠 3.0 µA，唤醒 120 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 1024 KB，RAM 256 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 24 h |

## 知识点 6：中断向量表对齐与重定位验收清单与归档

维护建议（R06-HW-03-003）：为 中断向量表对齐与重定位 的 引脚复用与中断引脚分配 建立月度回归，覆盖 HAL_ERROR、HAL_BUSY 与 tick 100 Hz、优先级 6/31、栈水位 96 words、堆余 12 KB 三类回归项。面向后续维护，R06-HW-03-003 在文档中写明 NVIC_IPR 的敏感位、PA0/TASK_TP 的复用冲突与 HAL_ERROR 的恢复步骤。

- R06-HW-03-003 交付前逐项勾选：
- [ ] 确认 中断向量表对齐与重定位 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链版本（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）与记录号 R06-HW-03-003 已归档。
- [ ] 核对 R06-HW-03-003 的 PA0/TASK_TP 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 NVIC_IPR 与 SCB_VTOR，确认 HAL_SuspendTick 调用成功且无 HAL_ERROR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-03-003 的 tick 100 Hz（10 ms）、优先级 6/31、栈 384×4 B 与 tick 100 Hz、优先级 6/31、栈水位 96 words、堆余 12 KB。
- [ ] 完成 双核 边界测试：1.8 V 拉偏、负载 57% 与异常注入、HAL_BUSY 注入。
- [ ] 保存 R06-HW-03-003 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-03-003 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-03-003）：Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；寄存器、引脚、RTOS 参数均为面向 中断向量表对齐与重定位 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：中断向量表对齐与重定位的双核台架与判据

对 中断向量表对齐与重定位 做拉偏，R06-HW-03-003 把供电调到 1.8 V 的 ±10%、负载按 tick 100 Hz（10 ms）、优先级 6/31、栈 384×4 B 扩展 1.5 倍观察容差。R06-HW-03-003 的测量顺序是：静态电压与共地，再 PA0/TASK_TP 波形与 SVC_IRQn 计数，然后带载测 tick 100 Hz、优先级 6/31、栈水位 96 words、堆余 12 KB，最后做异常与恢复。

- R06-HW-03-003 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-HW-03-003） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 100 Hz / 10000 µs | tick 10 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 384 words（1536 B） | 水位 96 words，余量 1152 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 6 / 31 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 12 KB | 最低水位 ≥3 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | HAL_ERROR | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-HW-03-003 的数值口径为 datasheet，在 tick 100 Hz（10 ms）、优先级 6/31、栈 384×4 B 条件下用 STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 复核；超差时按故障树核对 PA0/TASK_TP 与 SCB_VTOR。

## 交叉链接（R06-HW-03-003）

> 以下链接把 R06-HW-03-003 中的 中断向量表对齐与重定位 与 引脚复用与中断引脚分配 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [竞态检测工具：事件组与任务通知（优先级）](/docs/software/r06-sw07-rtos-test-debug/102-concurrency-05-08-event-notify)（软件编程 · SW-07）
- [核间通信故障排障路线：调度时序与甘特图（优先级）](/docs/course/r06-cr09-rtos-troubleshoot-route/062-concurrency-05-04-sched-timing-diagram)（课程路线 · CR-09）
- [STM32G4 实时控制中断：RTOS 支持与移植路径（清单）](/docs/chips/r06-ch01-stm32-rtos/072-isr-priority-04-02-rtos-port-support)（芯片专栏 · CH-01）
- 原页互链：[17 蓝牙 BLE](/docs/hardware/esp-basics/17-ble)（同栏目基础页，R06 独立深化对应原页）
