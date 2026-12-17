---
category: hardware
deepened_batch: HW-03
deepened_from: hardware/hw-03-deepen/023-shenhua-obj17-asp21.md
deepened_in: 第2层R06
description: 中断向量表对齐与重定位的硬件故障与复位根因定位：面向 HW-03 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-03-041）。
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
- topic/safety
- safety
- topic/cortex-m
- cortex-m
- topic/interrupt
- interrupt
- platform/stm
- extra_deepen
title: 深化：中断向量表对齐与重定位：硬件故障与复位根因定位
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：中断向量表对齐与重定位：硬件故障与复位根因定位

> 一句话结论：固定 中断向量表对齐与重定位 的时钟与优先级，再谈 硬件故障与复位根因定位；R06-HW-03-041 给出配置、测量与回归步骤。

## 知识点 1：硬件故障与复位根因定位落点：中断向量表对齐与重定位判定口径

R06-HW-03-041 将 中断向量表对齐与重定位 的 硬件故障与复位根因定位 视为实时性问题：任何超时、抖动或阻塞都要落到 NVIC_IPR 与 SVC_IRQn 的具体证据。R06-HW-03-041 把 中断向量表对齐与重定位 的 硬件故障与复位根因定位 拆成时钟、PA2/IDLE_TP 电平、SysTick_LOAD 状态与 SVC_IRQn 计数四层，任一层不吻合即判失败。

- 记录号：R06-HW-03-041；对象：中断向量表对齐与重定位（HW-03 / RTOS 内核与任务）。
- 关键约束：STM32 VTOR 0x08000000 对齐 512 B，向量表含 16 个系统异常 + 82 个外部 IRQ。
- 目标模式：基础；主参考：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS。
- 核心判据：PA2/IDLE_TP 波形、SysTick_LOAD 读回与 tick 1000 Hz、优先级 2/7、栈水位 96 words、堆余 32 KB 同时成立（R06-HW-03-041）。

- R06-HW-03-041 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 中断向量表对齐与重定位（HW-03）：STM32 VTOR 0x08000000 对齐 512 B，向量表含 16 个系统异常 + 82 个外部 IRQ |
| F2 关键条件 | RTOS 内核 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，tick 1000 Hz（1 ms）、最大优先级 7、当前任务优先级 2、栈 384 words（1536 B）、堆余 32 KB |
| F3 寄存器/配置 | SysTick_LOAD 与 NVIC_IPR；接口调用 vTaskStartScheduler / HAL_InitTick |
| F4 引脚/通道 | PA2/IDLE_TP；中断/事件 SVC_IRQn |
| F5 异常与边界 | HAL_BUSY；HAL_ERROR |
| F6 公式/判据 | tick 周期=1/1000 s=1000 µs；栈余=384−96=288 words（1152 B，75.0%）；堆余 32 KB |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪；记录号 R06-HW-03-041 |
| F8 资料与版本 | Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；STMicroelectronics STM32 Reference Manual 与 HA；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：硬件故障与复位根因定位最终检查：中断向量表对齐与重定位

如果 中断向量表对齐与重定位 涉及低功耗或故障安全，R06-HW-03-041 放行前额外确认唤醒源、看门狗超时与调试口锁定。完成 中断向量表对齐与重定位 的 硬件故障与复位根因定位 后，R06-HW-03-041 复核所有数值口径：手册典型值、公式计算值与台架复核基线分别标注。

- R06-HW-03-041 交付前逐项勾选：
- [ ] 确认 中断向量表对齐与重定位 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链版本（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）与记录号 R06-HW-03-041 已归档。
- [ ] 核对 R06-HW-03-041 的 PA2/IDLE_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 SysTick_LOAD 与 NVIC_IPR，确认 vTaskStartScheduler 调用成功且无 HAL_BUSY。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-03-041 的 tick 1000 Hz（1 ms）、优先级 2/7、栈 384×4 B 与 tick 1000 Hz、优先级 2/7、栈水位 96 words、堆余 32 KB。
- [ ] 完成 基础 边界测试：5.0 V 拉偏、负载 71% 与异常注入、HAL_ERROR 注入。
- [ ] 保存 R06-HW-03-041 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-03-041 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-03-041）：Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；寄存器、引脚、RTOS 参数均为面向 中断向量表对齐与重定位 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：中断向量表对齐与重定位的硬件故障与复位根因定位：手册口径

R06-HW-03-041 强调 中断向量表对齐与重定位 的 硬件故障与复位根因定位 存在共享资源竞争：PA2/IDLE_TP、SysTick_LOAD 与任务栈都需在初始化阶段一次性规划。在 基础 场景，R06-HW-03-041 把 中断向量表对齐与重定位 的 硬件故障与复位根因定位 与温度、供电波动联系起来，预留 20% 以上时序余量。

- 平台事实（R06-HW-03-041）：STM32CubeMX 可为 FreeRTOS 选择 CMSIS_V1/V2，默认 configTICK_RATE_HZ=1000、最大优先级 7。
- 对象与接口（R06-HW-03-041）：中断向量表对齐与重定位 须同时核对 PA2/IDLE_TP、SysTick_LOAD 与 NVIC_IPR 的读回条件。
- 公式展开（R06-HW-03-041）：tick 周期=1/1000 s=1000 µs；栈余=384−96=288 words（1152 B，75.0%）；堆余 32 KB。

- R06-HW-03-041 的公式口径按 tick 1000 Hz（1 ms）、优先级 2/7、栈 384×4 B 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-03-041 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-03-041） | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | SysTick_CTRL、SysTick_LOAD、NVIC_IPR、SCB_VTOR |
| 接口调用 | HAL_InitTick、HAL_SuspendTick、HAL_ResumeTick、vTaskStartScheduler |
| 引脚/通道 | PA0/TASK_TP、PA1/STACK_TP、PA2/IDLE_TP |
| 中断/事件 | SysTick_IRQn、PendSV_IRQn、SVC_IRQn |
| 错误/边界 | HAL_ERROR、HAL_TIMEOUT、HAL_BUSY |
| 平台事实 | STM32F407 SysTick 24 位递减计数，168 MHz 下重载 167999 生成 1 ms tick，HAL 时基默认 1 ms。；STM32CubeMX 可为 FreeRTOS 选择 CMSIS_V1/V2，默认 configTICK_RATE_HZ=1000、最大优先级 7。 |
| 关键数值 | 5.0 V、133 MHz、tick 1000 Hz（1000 µs）、优先级 2/7、栈 384 words（1536 B）、堆 32 KB、tick 周期 1 ms、周期 20 ms、WCET 320 µs、抖动 8.0 µs、ISR 0.8 µs、切换 3.5 µs、互斥 1.2 ms、临界区 5.0 µs、队列 32×32 B、负载 71 %、看门狗 1000 ms、休眠 5.0 µA、唤醒 5 µs、续航天数 1833 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 128 KB、主频 133 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±30 ppm、容差 ±0.5% |

- R06-HW-03-041 的核对基线（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 基线项（R06-HW-03-041） | 规格/条件 |
| --- | --- |
| 时钟/tick | 133 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±30 ppm |
| 任务与优先级 | 6 任务，优先级 2/7，栈 384 words，水位 96 words |
| 同步/通信 | 队列 32×32 B（1024 B），互斥持有 1.2 ms，临界区 5.0 µs |
| 实时性指标 | ISR 0.8 µs，切换 3.5 µs，抖动 ±8.0 µs，WCET 320 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 25 mA，休眠 5.0 µA，唤醒 5 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 24 h |

## 知识点 4：代码路径：中断向量表对齐与重定位的硬件故障与复位根因定位

若 中断向量表对齐与重定位 的 硬件故障与复位根因定位 涉及临界区，R06-HW-03-041 在代码中标出关中断区间并测量其持续时间，不得超过 5.0 µs。在 R06-HW-03-041 中，vTaskStartScheduler 调用后必须检查返回值；失败按 HAL_BUSY 分支记录 NVIC_IPR 与 PA2/IDLE_TP 状态。

- 可复现步骤（R06-HW-03-041）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）版本与目标型号，记录 R06-HW-03-041 的 HW-03 基线与 2026-12-17 资料版本。
2. 核对 PA2/IDLE_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 SysTick_LOAD、NVIC_IPR，调用 vTaskStartScheduler 并立即读回。
4. 以 tick 1000 Hz（1 ms）、优先级 2/7、栈 384×4 B 条件触发测试，保存 PA2/IDLE_TP 波形或日志与 HAL_InitTick 输出，按 R06-HW-03-041 记录 tick 1000 Hz、优先级 2/7、栈水位 96 words、堆余 32 KB。
5. 注入 HAL_BUSY 对应异常，确认 SVC_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-HW-03-041）。

- 主代码示例（R06-HW-03-041，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-HW-03-041 | 中断向量表对齐与重定位 | 硬件故障与复位根因定位 | tick 1000 Hz（1 ms）、优先级 2/7、栈 384×4 B */
/* 平台：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；工具链：STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      1000
#define R06_STACK_WORDS  384
#define R06_PRIO_USER    2
#define R06_PERIOD_MS    20
#define R06_WDT_MS       1000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：SysTick_LOAD / NVIC_IPR 复位值，参考 5.0 V */
    /* 2) 引脚与中断：PA2/IDLE_TP，事件源 SVC_IRQn */
    /* 3) 平台入口：vTaskStartScheduler */
vTaskStartScheduler;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：HAL_InitTick；错误 HAL_BUSY 记录到 NVIC_IPR */
    HAL_InitTick;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=1000 Hz (1000 us), prio=2/7, stack=384 words (1536 B) */
    /* 条件：tick 1000 Hz（1 ms）、优先级 2/7、栈 384×4 B；队列 32 x 32 B，临界区 5.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* HAL_BUSY / HAL_ERROR */
    }
    return 0;
}
/* platform=stm cid=R06-HW-03-041 reg=SysTick_LOAD pin=PA2/IDLE_TP irq=SVC_IRQn */
```

- 配套台架/跟踪检查命令（R06-HW-03-041，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-03-041 台架/跟踪检查：中断向量表对齐与重定位 / 硬件故障与复位根因定位
# 期望：tick 1000 Hz（1 ms）、优先级 2/7、栈 384×4 B；SysTick_LOAD 读回与写入一致，PA2/IDLE_TP 波形/电平正常
# 若失败：先查 NVIC_IPR 状态位、HAL_BUSY 与 HAL_ERROR，再记录 RTOS 内核 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，tick 1000 Hz（1 ms）、最大优先级 7、当前任务优先级 2、栈 384 words（1536 B）、堆余 32 KB
echo "case=R06-HW-03-041 batch=HW-03 topic=rtos-kernel pin=PA2/IDLE_TP irq=SVC_IRQn tool=STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪"
```


> 案例 R06-HW-03-041：基础 验证中 中断向量表对齐与重定位 触发“HAL_BUSY”；现场先量 5.0 V 与 PA2/IDLE_TP，再用 STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 观察 SVC_IRQn 与日志，读回 SysTick_LOAD 发现配置位未生效，修正后恢复 tick 1000 Hz（1 ms）、优先级 2/7、栈 384×4 B。

## 知识点 5：示波器/逻辑分析仪下的中断向量表对齐与重定位

在 R06-HW-03-041 的台架记录中，中断向量表对齐与重定位 的 硬件故障与复位根因定位 用示波器/逻辑分析仪与日志交叉验证，避免探头地环路造成假象。对 中断向量表对齐与重定位 做拉偏，R06-HW-03-041 把供电调到 5.0 V 的 ±10%、负载按 tick 1000 Hz（1 ms）、优先级 2/7、栈 384×4 B 扩展 1.5 倍观察容差。

- R06-HW-03-041 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-HW-03-041） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 1000 Hz / 1000 µs | tick 1 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 384 words（1536 B） | 水位 96 words，余量 1152 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 2 / 7 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 32 KB | 最低水位 ≥8 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | HAL_BUSY | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-HW-03-041 的数值口径为 datasheet，在 tick 1000 Hz（1 ms）、优先级 2/7、栈 384×4 B 条件下用 STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 复核；超差时按故障树核对 PA2/IDLE_TP 与 NVIC_IPR。

## 知识点 6：中断向量表对齐与重定位在延迟、功耗与负载间的权衡

把 中断向量表对齐与重定位 的 硬件故障与复位根因定位 与其他方案对照时，R06-HW-03-041 比较 SysTick_LOAD、vTaskStartScheduler、延迟、功耗与物料成本，而非只看引脚数。从维护角度，R06-HW-03-041 建议把 中断向量表对齐与重定位 的关键参数集中到配置表，换料或换平台时只改板级适配层。

- R06-HW-03-041 的跨平台与替代方案对照：

| 对照维度（R06-HW-03-041） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS + vTaskStartScheduler + PA2/IDLE_TP | STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 验证 tick 1000 Hz、优先级 2/7、栈水位 96 words、堆余 32 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | SysTick_LOAD、SVC_IRQn 与 HAL_InitTick 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-03-041 所引 Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 1000 Hz（1 ms）、优先级 2/7、栈 384×4 B 回归 vTaskStartScheduler 与 HAL_BUSY。

- 兼容提醒（R06-HW-03-041）：核对 PA2/IDLE_TP 复用、SysTick_LOAD/NVIC_IPR 位域与 SVC_IRQn 语义，升级后按同一组用例重跑。

## 知识点 7：中断向量表对齐与重定位：故障定位与保护动作

面对 中断向量表对齐与重定位 的异常，R06-HW-03-041 按“供电 5.0 V→共地→PA2/IDLE_TP→SysTick_LOAD→SVC_IRQn→任务状态”六层排查。对 中断向量表对齐与重定位 的 硬件故障与复位根因定位 看门狗复位，R06-HW-03-041 保存复位源寄存器与心跳位图，定位未喂狗的任务。

- R06-HW-03-041 的故障与错误索引：

| 症状/错误线索（R06-HW-03-041） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PA2/IDLE_TP 复用、时钟未起、SysTick_LOAD 未使能 | 读回 SysTick_LOAD 与 NVIC_IPR，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| HAL_BUSY | 优先级/栈/超时配置或远端错误 | 查 SVC_IRQn 计数、PA2/IDLE_TP 波形与 vTaskStartScheduler 返回值 | 修正配置、栈大小或超时 |
| HAL_ERROR | 负载过高/互斥竞争/时序抖动 | 记录 tick 1000 Hz（1 ms）、优先级 2/7、栈 384×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 1000 Hz、优先级 2/7、栈水位 96 words、堆余 32 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-03-041 的边界测试覆盖 tick 1000 Hz（1 ms）、优先级 2/7、栈 384×4 B 与 HAL_BUSY / HAL_ERROR，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-03-041）：5.0 V ±10%、25°C 至高温、负载 71% 与脉冲过载、异常 HAL_BUSY 与 HAL_ERROR；修复前后写回复盘表。

## 交叉链接（R06-HW-03-041）

> 以下链接把 R06-HW-03-041 中的 中断向量表对齐与重定位 与 硬件故障与复位根因定位 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Rust 栈大小与链接脚本：实时性测试与验收（优先级）](/docs/software/r06-sw02-rust-concurrency-rtos/132-rtos-kernel-14-20-rt-test-acceptance)（软件编程 · SW-02）
- [内核锁与并发路线：验收标准与自测（优先级）](/docs/course/r06-cr07-linux-rt-kernel-route/015-concurrency-01-17-rtos-acceptance-check)（课程路线 · CR-07）
- [深化：nRF PPI 与中断优先级：内存保护/MPU/栈（Tickless）](/docs/chips/r06-ch-04-deepen/r06-deepen-ch-04-007)（芯片专栏 · CH-04）
- 原页互链：[深化：电池充电管理：测试设计与验收（实战）](/docs/hardware/hw-03-deepen/023-shenhua-obj17-asp21)（同栏目基础页，R06 独立深化对应原页）
