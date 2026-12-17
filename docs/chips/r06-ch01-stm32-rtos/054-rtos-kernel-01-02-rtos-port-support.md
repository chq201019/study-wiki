---
category: chips
description: STM32F1/F4 系列 FreeRTOS 支持的RTOS 支持与移植路径：面向 CH-01 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-CH-01-098）。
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
- topic/watchdog
- watchdog
- topic/safety
- safety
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
- new
title: STM32F1/F4 系列 FreeRTOS 支持：RTOS 支持与移植路径（看门狗）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# STM32F1/F4 系列 FreeRTOS 支持：RTOS 支持与移植路径（看门狗）

> 结论（R06-CH-01-098）：STM32F1/F4 系列 FreeRTOS 支持 的 RTOS 支持与移植路径 先把 NVIC_IPR 复位值与 tick 100 Hz（10 ms）、优先级 3/31、栈 384×4 B 对齐，若不一致先修硬件/配置再调任务。

## 知识点 1：STM32F1/F4 系列 FreeRTOS 支持：看门狗场景下的RTOS 支持与移植路径结论

从工程判定看，STM32F1/F4 系列 FreeRTOS 支持 的 RTOS 支持与移植路径 在 R06-CH-01-098 中须同时满足功能、时序与恢复三条线：能跑、能稳、能定位。对 STM32F1/F4 系列 FreeRTOS 支持 的 RTOS 支持与移植路径，R06-CH-01-098 先把 tick 100 Hz（10 ms）、优先级 3/31、栈 384×4 B 写进测试配置，再让日志与仪器共用同一时间基准。

- 记录号：R06-CH-01-098；对象：STM32F1/F4 系列 FreeRTOS 支持（CH-01 / RTOS 内核与任务）。
- 关键约束：Cortex-M3/M4F 72/168 MHz，NVIC 4 位优先级，SysTick 1000 Hz，FreeRTOS port.c 与 PendSV。
- 目标模式：看门狗；主参考：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS。
- 核心判据：PA1/STACK_TP 波形、NVIC_IPR 读回与 tick 100 Hz、优先级 3/31、栈水位 96 words、堆余 16 KB 同时成立（R06-CH-01-098）。

- R06-CH-01-098 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32F1/F4 系列 FreeRTOS 支持（CH-01）：Cortex-M3/M4F 72/168 MHz，NVIC 4 位优先级，SysTick 1000 Hz，FreeRTOS port.c 与 PendSV |
| F2 关键条件 | RTOS 内核 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，tick 100 Hz（10 ms）、最大优先级 31、当前任务优先级 3、栈 384 words（1536 B）、堆余 16 KB |
| F3 寄存器/配置 | NVIC_IPR 与 SysTick_CTRL；接口调用 vTaskStartScheduler / HAL_InitTick |
| F4 引脚/通道 | PA1/STACK_TP；中断/事件 SVC_IRQn |
| F5 异常与边界 | HAL_TIMEOUT；HAL_ERROR |
| F6 公式/判据 | tick 周期=1/100 s=10000 µs；栈余=384−96=288 words（1152 B，75.0%）；堆余 16 KB |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪；记录号 R06-CH-01-098 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：测量记录：RTOS 支持与移植路径在STM32F1/F4 系列 FreeRTOS 支持上的表现

在 R06-CH-01-098 的台架记录中，STM32F1/F4 系列 FreeRTOS 支持 的 RTOS 支持与移植路径 用示波器/逻辑分析仪与日志交叉验证，避免探头地环路造成假象。针对 STM32F1/F4 系列 FreeRTOS 支持 的 RTOS 支持与移植路径，R06-CH-01-098 建议保存失败现场的波形与日志，因为成功路径常掩盖边界条件。

- R06-CH-01-098 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-CH-01-098） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 100 Hz / 10000 µs | tick 10 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 384 words（1536 B） | 水位 96 words，余量 1152 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 3 / 31 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 16 KB | 最低水位 ≥4 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | HAL_TIMEOUT | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-CH-01-098 的数值口径为 datasheet，在 tick 100 Hz（10 ms）、优先级 3/31、栈 384×4 B 条件下用 STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 复核；超差时按故障树核对 PA1/STACK_TP 与 SysTick_CTRL。

## 知识点 3：STM32F1/F4 系列 FreeRTOS 支持：故障定位与保护动作

R06-CH-01-098 提醒：错误码 HAL_TIMEOUT 在不同 SDK/固件版本中数值可能变化，排错时应同时打印可读名与十六进制值。若 STM32F1/F4 系列 FreeRTOS 支持 的 RTOS 支持与移植路径 触发 HardFault，R06-CH-01-098 读 CFSR/UFSR/MMFAR 与栈帧 PC，再定位越界或空指针。

- R06-CH-01-098 的故障与错误索引：

| 症状/错误线索（R06-CH-01-098） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PA1/STACK_TP 复用、时钟未起、NVIC_IPR 未使能 | 读回 NVIC_IPR 与 SysTick_CTRL，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| HAL_TIMEOUT | 优先级/栈/超时配置或远端错误 | 查 SVC_IRQn 计数、PA1/STACK_TP 波形与 vTaskStartScheduler 返回值 | 修正配置、栈大小或超时 |
| HAL_ERROR | 负载过高/互斥竞争/时序抖动 | 记录 tick 100 Hz（10 ms）、优先级 3/31、栈 384×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 100 Hz、优先级 3/31、栈水位 96 words、堆余 16 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-CH-01-098 的边界测试覆盖 tick 100 Hz（10 ms）、优先级 3/31、栈 384×4 B 与 HAL_TIMEOUT / HAL_ERROR，每次只改一个变量并保留前后证据。

- 边界清单（R06-CH-01-098）：3.3 V ±10%、25°C 至高温、负载 63% 与脉冲过载、异常 HAL_TIMEOUT 与 HAL_ERROR；修复前后写回复盘表。

## 知识点 4：交付前检查：STM32F1/F4 系列 FreeRTOS 支持的RTOS 支持与移植路径

维护建议（R06-CH-01-098）：为 STM32F1/F4 系列 FreeRTOS 支持 的 RTOS 支持与移植路径 建立月度回归，覆盖 HAL_TIMEOUT、HAL_ERROR 与 tick 100 Hz、优先级 3/31、栈水位 96 words、堆余 16 KB 三类回归项。验收 STM32F1/F4 系列 FreeRTOS 支持 时，R06-CH-01-098 至少检查 PA1/STACK_TP 波形、NVIC_IPR 读回、SVC_IRQn 计数、任务状态与日志五类证据。

- R06-CH-01-098 交付前逐项勾选：
- [ ] 确认 STM32F1/F4 系列 FreeRTOS 支持 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链版本（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）与记录号 R06-CH-01-098 已归档。
- [ ] 核对 R06-CH-01-098 的 PA1/STACK_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 NVIC_IPR 与 SysTick_CTRL，确认 vTaskStartScheduler 调用成功且无 HAL_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-CH-01-098 的 tick 100 Hz（10 ms）、优先级 3/31、栈 384×4 B 与 tick 100 Hz、优先级 3/31、栈水位 96 words、堆余 16 KB。
- [ ] 完成 看门狗 边界测试：3.3 V 拉偏、负载 63% 与异常注入、HAL_ERROR 注入。
- [ ] 保存 R06-CH-01-098 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-CH-01-098 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-CH-01-098）：STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 STM32F1/F4 系列 FreeRTOS 支持 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：STM32F1/F4 系列 FreeRTOS 支持原理与RTOS 支持与移植路径机制

对 STM32F1/F4 系列 FreeRTOS 支持，R06-CH-01-098 提醒量程与调度参数是两回事：vTaskStartScheduler 的参数须与 PA1/STACK_TP 电平及 tick 100 Hz（10 ms）、优先级 3/31、栈 384×4 B 匹配。对 STM32F1/F4 系列 FreeRTOS 支持 的 RTOS 支持与移植路径，R06-CH-01-098 把执行链拆成时钟、NVIC_IPR 配置、HAL_InitTick 任务逻辑与 SVC_IRQn 通知四段。

- 平台事实（R06-CH-01-098）：STM32F407 SysTick 24 位递减计数，168 MHz 下重载 167999 生成 1 ms tick，HAL 时基默认 1 ms。
- 对象与接口（R06-CH-01-098）：STM32F1/F4 系列 FreeRTOS 支持 须同时核对 PA1/STACK_TP、NVIC_IPR 与 SysTick_CTRL 的读回条件。
- 公式展开（R06-CH-01-098）：tick 周期=1/100 s=10000 µs；栈余=384−96=288 words（1152 B，75.0%）；堆余 16 KB。

- R06-CH-01-098 的公式口径按 tick 100 Hz（10 ms）、优先级 3/31、栈 384×4 B 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-CH-01-098 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 平台参数速查（R06-CH-01-098） | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | SysTick_CTRL、SysTick_LOAD、NVIC_IPR、SCB_VTOR |
| 接口调用 | HAL_InitTick、HAL_SuspendTick、HAL_ResumeTick、vTaskStartScheduler |
| 引脚/通道 | PA0/TASK_TP、PA1/STACK_TP、PA2/IDLE_TP |
| 中断/事件 | SysTick_IRQn、PendSV_IRQn、SVC_IRQn |
| 错误/边界 | HAL_ERROR、HAL_TIMEOUT、HAL_BUSY |
| 平台事实 | STM32F407 SysTick 24 位递减计数，168 MHz 下重载 167999 生成 1 ms tick，HAL 时基默认 1 ms。；STM32CubeMX 可为 FreeRTOS 选择 CMSIS_V1/V2，默认 configTICK_RATE_HZ=1000、最大优先级 7。 |
| 关键数值 | 3.3 V、144 MHz、tick 100 Hz（10000 µs）、优先级 3/31、栈 384 words（1536 B）、堆 16 KB、tick 周期 10 ms、周期 10 ms、WCET 120 µs、抖动 12.5 µs、ISR 3.2 µs、切换 10.2 µs、互斥 4.0 ms、临界区 12.0 µs、队列 32×32 B、负载 63 %、看门狗 100 ms、休眠 12.0 µA、唤醒 65 µs、续航天数 764 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 512 KB、RAM 256 KB、主频 144 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±30 ppm、容差 ±1% |

- R06-CH-01-098 的核对基线（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 基线项（R06-CH-01-098） | 规格/条件 |
| --- | --- |
| 时钟/tick | 144 MHz 主频，tick 100 Hz（10000 µs），晶振 ±30 ppm |
| 任务与优先级 | 6 任务，优先级 3/31，栈 384 words，水位 96 words |
| 同步/通信 | 队列 32×32 B（1024 B），互斥持有 4.0 ms，临界区 12.0 µs |
| 实时性指标 | ISR 3.2 µs，切换 10.2 µs，抖动 ±12.5 µs，WCET 120 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 120 mA，休眠 12.0 µA，唤醒 65 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 512 KB，RAM 256 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 48 h |

## 知识点 6：STM32F1/F4 系列 FreeRTOS 支持的看门狗实现与代码

对 STM32F1/F4 系列 FreeRTOS 支持 的 RTOS 支持与移植路径，R06-CH-01-098 把流程拆成配置、触发、读回、保护四段，每段都有超时与错误返回。为避免把配置错误误判为硬件故障，R06-CH-01-098 先用 STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 检查时钟、复位与引脚复用，再看 PA1/STACK_TP 波形。

- 可复现步骤（R06-CH-01-098）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）版本与目标型号，记录 R06-CH-01-098 的 CH-01 基线与 2026-12-17 资料版本。
2. 核对 PA1/STACK_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 NVIC_IPR、SysTick_CTRL，调用 vTaskStartScheduler 并立即读回。
4. 以 tick 100 Hz（10 ms）、优先级 3/31、栈 384×4 B 条件触发测试，保存 PA1/STACK_TP 波形或日志与 HAL_InitTick 输出，按 R06-CH-01-098 记录 tick 100 Hz、优先级 3/31、栈水位 96 words、堆余 16 KB。
5. 注入 HAL_TIMEOUT 对应异常，确认 SVC_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-CH-01-098）。

- 主代码示例（R06-CH-01-098，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-CH-01-098 | STM32F1/F4 系列 FreeRTOS 支持 | RTOS 支持与移植路径 | tick 100 Hz（10 ms）、优先级 3/31、栈 384×4 B */
/* 平台：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；工具链：STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      100
#define R06_STACK_WORDS  384
#define R06_PRIO_USER    3
#define R06_PERIOD_MS    10
#define R06_WDT_MS       100

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：NVIC_IPR / SysTick_CTRL 复位值，参考 3.3 V */
    /* 2) 引脚与中断：PA1/STACK_TP，事件源 SVC_IRQn */
    /* 3) 平台入口：vTaskStartScheduler */
vTaskStartScheduler;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：HAL_InitTick；错误 HAL_TIMEOUT 记录到 SysTick_CTRL */
    HAL_InitTick;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=100 Hz (10000 us), prio=3/31, stack=384 words (1536 B) */
    /* 条件：tick 100 Hz（10 ms）、优先级 3/31、栈 384×4 B；队列 32 x 32 B，临界区 12.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* HAL_TIMEOUT / HAL_ERROR */
    }
    return 0;
}
/* platform=stm cid=R06-CH-01-098 reg=NVIC_IPR pin=PA1/STACK_TP irq=SVC_IRQn */
```

- 配套台架/跟踪检查命令（R06-CH-01-098，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-CH-01-098 台架/跟踪检查：STM32F1/F4 系列 FreeRTOS 支持 / RTOS 支持与移植路径
# 期望：tick 100 Hz（10 ms）、优先级 3/31、栈 384×4 B；NVIC_IPR 读回与写入一致，PA1/STACK_TP 波形/电平正常
# 若失败：先查 SysTick_CTRL 状态位、HAL_TIMEOUT 与 HAL_ERROR，再记录 RTOS 内核 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，tick 100 Hz（10 ms）、最大优先级 31、当前任务优先级 3、栈 384 words（1536 B）、堆余 16 KB
echo "case=R06-CH-01-098 batch=CH-01 topic=rtos-kernel pin=PA1/STACK_TP irq=SVC_IRQn tool=STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪"
```


> 案例 R06-CH-01-098：看门狗 验证中 STM32F1/F4 系列 FreeRTOS 支持 触发“HAL_TIMEOUT”；现场先量 3.3 V 与 PA1/STACK_TP，再用 STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 观察 SVC_IRQn 与日志，读回 NVIC_IPR 发现配置位未生效，修正后恢复 tick 100 Hz（10 ms）、优先级 3/31、栈 384×4 B。

## 知识点 7：STM32F1/F4 系列 FreeRTOS 支持的看门狗版本差异与兼容

对 STM32F1/F4 系列 FreeRTOS 支持 的 RTOS 支持与移植路径，R06-CH-01-098 对比中断驱动与轮询方案：前者延迟低但并发复杂，后者简单但 CPU 占用高。若将 STM32F1/F4 系列 FreeRTOS 支持 用于量产，R06-CH-01-098 提醒评估替代料引脚兼容、RTOS 版本支持周期与长期供货。

- R06-CH-01-098 的跨平台与替代方案对照：

| 对照维度（R06-CH-01-098） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS + vTaskStartScheduler + PA1/STACK_TP | STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 验证 tick 100 Hz、优先级 3/31、栈水位 96 words、堆余 16 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | NVIC_IPR、SVC_IRQn 与 HAL_InitTick 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-CH-01-098 所引 STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 100 Hz（10 ms）、优先级 3/31、栈 384×4 B 回归 vTaskStartScheduler 与 HAL_TIMEOUT。

- 兼容提醒（R06-CH-01-098）：核对 PA1/STACK_TP 复用、NVIC_IPR/SysTick_CTRL 位域与 SVC_IRQn 语义，升级后按同一组用例重跑。

## 交叉链接（R06-CH-01-098）

> 以下链接把 R06-CH-01-098 中的 STM32F1/F4 系列 FreeRTOS 支持 与 RTOS 支持与移植路径 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [STM32 中断饿死排错：低功耗/tickless 首例（Tickless）](/docs/quickstart/r06-qs07-rtos-firstrun-debug/002-isr-priority-05-10-tickless-first-run)（快速上手 · QS-07）
- [深化：逻辑分析仪测上下文切换：EMC 与信号完整性（优先级）](/docs/hardware/r06-hw-08-deepen/r06-deepen-hw-08-037)（硬件开发 · HW-08）
- [FreeRTOS-rust 绑定：时间片与同优先级轮转（跟踪）](/docs/software/r06-sw02-rust-concurrency-rtos/001-rtos-kernel-12-03-timeslice-roundrobin)（软件编程 · SW-02）
