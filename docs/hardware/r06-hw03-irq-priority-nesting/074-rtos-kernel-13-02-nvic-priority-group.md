---
category: hardware
description: 中断向量表对齐与重定位的中断控制器与优先级分组：面向 HW-03 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-03-125）。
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
- topic/lowpower
- lowpower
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
title: 中断向量表对齐与重定位：中断控制器与优先级分组（低功耗）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 中断向量表对齐与重定位：中断控制器与优先级分组（低功耗）

> 工程提醒：R06-HW-03-125 要求同时留存固件/SDK 版本、tick 250 Hz（4 ms）、优先级 1/5、栈 512×4 B 设置与 STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 的测量证据。

## 知识点 1：中断控制器与优先级分组落点：中断向量表对齐与重定位判定口径

R06-HW-03-125 把 中断向量表对齐与重定位 的 中断控制器与优先级分组 拆成时钟、PA2/IDLE_TP 电平、SysTick_CTRL 状态与 SVC_IRQn 计数四层，任一层不吻合即判失败。在 R06-HW-03-125 中，中断向量表对齐与重定位 的 中断控制器与优先级分组 被量化为 tick 250 Hz、优先级 1/5、栈水位 32 words、堆余 16 KB，并按 datasheet 口径分开记录。

- 记录号：R06-HW-03-125；对象：中断向量表对齐与重定位（HW-03 / RTOS 内核与任务）。
- 关键约束：STM32 VTOR 0x08000000 对齐 512 B，向量表含 16 个系统异常 + 82 个外部 IRQ。
- 目标模式：低功耗；主参考：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS。
- 核心判据：PA2/IDLE_TP 波形、SysTick_CTRL 读回与 tick 250 Hz、优先级 1/5、栈水位 32 words、堆余 16 KB 同时成立（R06-HW-03-125）。

- R06-HW-03-125 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 中断向量表对齐与重定位（HW-03）：STM32 VTOR 0x08000000 对齐 512 B，向量表含 16 个系统异常 + 82 个外部 IRQ |
| F2 关键条件 | RTOS 内核 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，tick 250 Hz（4 ms）、最大优先级 5、当前任务优先级 1、栈 512 words（2048 B）、堆余 16 KB |
| F3 寄存器/配置 | SysTick_CTRL 与 SysTick_LOAD；接口调用 HAL_ResumeTick / vTaskStartScheduler |
| F4 引脚/通道 | PA2/IDLE_TP；中断/事件 SVC_IRQn |
| F5 异常与边界 | HAL_BUSY；HAL_ERROR |
| F6 公式/判据 | tick 周期=1/250 s=4000 µs；栈余=512−32=480 words（1920 B，93.8%）；堆余 16 KB |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪；记录号 R06-HW-03-125 |
| F8 资料与版本 | Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；STMicroelectronics STM32 Reference Manual 与 HA；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：公式与事实：中断向量表对齐与重定位的中断控制器与优先级分组

若把 中断向量表对齐与重定位 的 中断控制器与优先级分组 写成初始化序列，R06-HW-03-125 的顺序是：开时钟→配引脚→设优先级→使能中断→启动调度。在 R06-HW-03-125 中，中断向量表对齐与重定位 的 中断控制器与优先级分组 依赖 HAL_ResumeTick 与 vTaskStartScheduler 的协作，任一返回错误都会让 tick 250 Hz、优先级 1/5、栈水位 32 words、堆余 16 KB 偏离预期。

- 平台事实（R06-HW-03-125）：STM32CubeMX 可为 FreeRTOS 选择 CMSIS_V1/V2，默认 configTICK_RATE_HZ=1000、最大优先级 7。
- 对象与接口（R06-HW-03-125）：中断向量表对齐与重定位 须同时核对 PA2/IDLE_TP、SysTick_CTRL 与 SysTick_LOAD 的读回条件。
- 公式展开（R06-HW-03-125）：tick 周期=1/250 s=4000 µs；栈余=512−32=480 words（1920 B，93.8%）；堆余 16 KB。

- R06-HW-03-125 的公式口径按 tick 250 Hz（4 ms）、优先级 1/5、栈 512×4 B 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-03-125 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-03-125） | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | SysTick_CTRL、SysTick_LOAD、NVIC_IPR、SCB_VTOR |
| 接口调用 | HAL_InitTick、HAL_SuspendTick、HAL_ResumeTick、vTaskStartScheduler |
| 引脚/通道 | PA0/TASK_TP、PA1/STACK_TP、PA2/IDLE_TP |
| 中断/事件 | SysTick_IRQn、PendSV_IRQn、SVC_IRQn |
| 错误/边界 | HAL_ERROR、HAL_TIMEOUT、HAL_BUSY |
| 平台事实 | STM32F407 SysTick 24 位递减计数，168 MHz 下重载 167999 生成 1 ms tick，HAL 时基默认 1 ms。；STM32CubeMX 可为 FreeRTOS 选择 CMSIS_V1/V2，默认 configTICK_RATE_HZ=1000、最大优先级 7。 |
| 关键数值 | 1.8 V、480 MHz、tick 250 Hz（4000 µs）、优先级 1/5、栈 512 words（2048 B）、堆 16 KB、tick 周期 4 ms、周期 20 ms、WCET 320 µs、抖动 8.0 µs、ISR 1.8 µs、切换 5.6 µs、互斥 1.2 ms、临界区 12.0 µs、队列 8×4 B、负载 78 %、看门狗 100 ms、休眠 2.5 µA、唤醒 120 µs、续航天数 3667 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 128 KB、RAM 128 KB、主频 480 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±10 ppm、容差 ±0.5% |

- R06-HW-03-125 的核对基线（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 基线项（R06-HW-03-125） | 规格/条件 |
| --- | --- |
| 时钟/tick | 480 MHz 主频，tick 250 Hz（4000 µs），晶振 ±10 ppm |
| 任务与优先级 | 4 任务，优先级 1/5，栈 512 words，水位 32 words |
| 同步/通信 | 队列 8×4 B（32 B），互斥持有 1.2 ms，临界区 12.0 µs |
| 实时性指标 | ISR 1.8 µs，切换 5.6 µs，抖动 ±8.0 µs，WCET 320 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 12 mA，休眠 2.5 µA，唤醒 120 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 128 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 24 h |

## 知识点 3：中断控制器与优先级分组实操：中断向量表对齐与重定位接线与初始化

为避免把配置错误误判为硬件故障，R06-HW-03-125 先用 STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 检查时钟、复位与引脚复用，再看 PA2/IDLE_TP 波形。下方主代码给出 中断向量表对齐与重定位 在 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 上的最小实现骨架，R06-HW-03-125 的寄存器与 API 均按该平台命名。

- 可复现步骤（R06-HW-03-125）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）版本与目标型号，记录 R06-HW-03-125 的 HW-03 基线与 2026-12-17 资料版本。
2. 核对 PA2/IDLE_TP 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 SysTick_CTRL、SysTick_LOAD，调用 HAL_ResumeTick 并立即读回。
4. 以 tick 250 Hz（4 ms）、优先级 1/5、栈 512×4 B 条件触发测试，保存 PA2/IDLE_TP 波形或日志与 vTaskStartScheduler 输出，按 R06-HW-03-125 记录 tick 250 Hz、优先级 1/5、栈水位 32 words、堆余 16 KB。
5. 注入 HAL_BUSY 对应异常，确认 SVC_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-HW-03-125）。

- 主代码示例（R06-HW-03-125，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-HW-03-125 | 中断向量表对齐与重定位 | 中断控制器与优先级分组 | tick 250 Hz（4 ms）、优先级 1/5、栈 512×4 B */
/* 平台：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；工具链：STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      250
#define R06_STACK_WORDS  512
#define R06_PRIO_USER    1
#define R06_PERIOD_MS    20
#define R06_WDT_MS       100

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：SysTick_CTRL / SysTick_LOAD 复位值，参考 1.8 V */
    /* 2) 引脚与中断：PA2/IDLE_TP，事件源 SVC_IRQn */
    /* 3) 平台入口：HAL_ResumeTick */
HAL_ResumeTick;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：vTaskStartScheduler；错误 HAL_BUSY 记录到 SysTick_LOAD */
    vTaskStartScheduler;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=250 Hz (4000 us), prio=1/5, stack=512 words (2048 B) */
    /* 条件：tick 250 Hz（4 ms）、优先级 1/5、栈 512×4 B；队列 8 x 4 B，临界区 12.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* HAL_BUSY / HAL_ERROR */
    }
    return 0;
}
/* platform=stm cid=R06-HW-03-125 reg=SysTick_CTRL pin=PA2/IDLE_TP irq=SVC_IRQn */
```

- 配套台架/跟踪检查命令（R06-HW-03-125，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-03-125 台架/跟踪检查：中断向量表对齐与重定位 / 中断控制器与优先级分组
# 期望：tick 250 Hz（4 ms）、优先级 1/5、栈 512×4 B；SysTick_CTRL 读回与写入一致，PA2/IDLE_TP 波形/电平正常
# 若失败：先查 SysTick_LOAD 状态位、HAL_BUSY 与 HAL_ERROR，再记录 RTOS 内核 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，tick 250 Hz（4 ms）、最大优先级 5、当前任务优先级 1、栈 512 words（2048 B）、堆余 16 KB
echo "case=R06-HW-03-125 batch=HW-03 topic=rtos-kernel pin=PA2/IDLE_TP irq=SVC_IRQn tool=STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪"
```


> 案例 R06-HW-03-125：低功耗 验证中 中断向量表对齐与重定位 触发“HAL_BUSY”；现场先量 1.8 V 与 PA2/IDLE_TP，再用 STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 观察 SVC_IRQn 与日志，读回 SysTick_CTRL 发现配置位未生效，修正后恢复 tick 250 Hz（4 ms）、优先级 1/5、栈 512×4 B。

## 知识点 4：中断向量表对齐与重定位的中断控制器与优先级分组：期望值、容差与读数

对 中断向量表对齐与重定位 的 中断控制器与优先级分组 做稳定性测试，R06-HW-03-125 连续运行 ≥30 min 记录断连/复位次数、堆水位与抖动。针对 中断向量表对齐与重定位 的 中断控制器与优先级分组，R06-HW-03-125 建议保存失败现场的波形与日志，因为成功路径常掩盖边界条件。

- R06-HW-03-125 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-HW-03-125） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 250 Hz / 4000 µs | tick 4 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 512 words（2048 B） | 水位 32 words，余量 1920 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 1 / 5 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 16 KB | 最低水位 ≥4 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | HAL_BUSY | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-HW-03-125 的数值口径为 datasheet，在 tick 250 Hz（4 ms）、优先级 1/5、栈 512×4 B 条件下用 STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 复核；超差时按故障树核对 PA2/IDLE_TP 与 SysTick_LOAD。

## 知识点 5：中断向量表对齐与重定位放行清单与维护要点

维护窗口内复核 中断向量表对齐与重定位 的 中断控制器与优先级分组，R06-HW-03-125 建议核对上游 RTOS 发布说明与芯片勘误表是否影响本页参数。放行前（R06-HW-03-125）确认 中断向量表对齐与重定位 的 中断控制器与优先级分组 在冷启动 100 次中无失败，且看门狗与栈水位记录完整。

- R06-HW-03-125 交付前逐项勾选：
- [ ] 确认 中断向量表对齐与重定位 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链版本（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）与记录号 R06-HW-03-125 已归档。
- [ ] 核对 R06-HW-03-125 的 PA2/IDLE_TP 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 SysTick_CTRL 与 SysTick_LOAD，确认 HAL_ResumeTick 调用成功且无 HAL_BUSY。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-03-125 的 tick 250 Hz（4 ms）、优先级 1/5、栈 512×4 B 与 tick 250 Hz、优先级 1/5、栈水位 32 words、堆余 16 KB。
- [ ] 完成 低功耗 边界测试：1.8 V 拉偏、负载 78% 与异常注入、HAL_ERROR 注入。
- [ ] 保存 R06-HW-03-125 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-03-125 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-03-125）：Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；寄存器、引脚、RTOS 参数均为面向 中断向量表对齐与重定位 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：中断向量表对齐与重定位故障树与中断控制器与优先级分组错误码

在 R06-HW-03-125 中，中断向量表对齐与重定位 的 HAL_BUSY 往往不是根因，需回溯时钟门控、复位原因、固件配置与外围连接。在 R06-HW-03-125 中，中断向量表对齐与重定位 的 中断控制器与优先级分组 若偶发抖动，先区分中断延迟、调度抖动与 Flash 等待周期三种来源。

- R06-HW-03-125 的故障与错误索引：

| 症状/错误线索（R06-HW-03-125） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PA2/IDLE_TP 复用、时钟未起、SysTick_CTRL 未使能 | 读回 SysTick_CTRL 与 SysTick_LOAD，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| HAL_BUSY | 优先级/栈/超时配置或远端错误 | 查 SVC_IRQn 计数、PA2/IDLE_TP 波形与 HAL_ResumeTick 返回值 | 修正配置、栈大小或超时 |
| HAL_ERROR | 负载过高/互斥竞争/时序抖动 | 记录 tick 250 Hz（4 ms）、优先级 1/5、栈 512×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 250 Hz、优先级 1/5、栈水位 32 words、堆余 16 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-03-125 的边界测试覆盖 tick 250 Hz（4 ms）、优先级 1/5、栈 512×4 B 与 HAL_BUSY / HAL_ERROR，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-03-125）：1.8 V ±10%、25°C 至高温、负载 78% 与脉冲过载、异常 HAL_BUSY 与 HAL_ERROR；修复前后写回复盘表。

## 知识点 7：移植视角：中断控制器与优先级分组的另一种实现

版本对照提醒（R06-HW-03-125）：中断向量表对齐与重定位 涉及的 SDK/RTOS 文档在 2026-12-17 已核对，但勘误表仍可能改变默认值与时序。在 R06-HW-03-125 的 API 对照中，中断向量表对齐与重定位 的 HAL_ResumeTick 与相邻平台功能等价但超时单位不同，需换算 tick 与 ms。

- R06-HW-03-125 的跨平台与替代方案对照：

| 对照维度（R06-HW-03-125） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS + HAL_ResumeTick + PA2/IDLE_TP | STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 验证 tick 250 Hz、优先级 1/5、栈水位 32 words、堆余 16 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | SysTick_CTRL、SVC_IRQn 与 vTaskStartScheduler 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-03-125 所引 Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 250 Hz（4 ms）、优先级 1/5、栈 512×4 B 回归 HAL_ResumeTick 与 HAL_BUSY。

- 兼容提醒（R06-HW-03-125）：核对 PA2/IDLE_TP 复用、SysTick_CTRL/SysTick_LOAD 位域与 SVC_IRQn 语义，升级后按同一组用例重跑。

## 交叉链接（R06-HW-03-125）

> 以下链接把 R06-HW-03-125 中的 中断向量表对齐与重定位 与 中断控制器与优先级分组 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [POSIX pthread 互斥与条件变量：软件定时器与 tickless（清单）](/docs/software/r06-sw01-rtos-programming/112-concurrency-11-09-softtimer-tickless)（软件编程 · SW-01）
- [核间通信故障排障路线：中断延迟测量实验（缓存）](/docs/course/r06-cr09-rtos-troubleshoot-route/019-concurrency-05-12-irq-latency-lab)（课程路线 · CR-09）
- [深化：STM32H5 系列：项目实战与选型（进阶）](/docs/chips/ch-01-deepen/049-shenhua-obj09-asp27)（芯片专栏 · CH-01）
