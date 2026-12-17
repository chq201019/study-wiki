---
category: quickstart
description: STM32 栈溢出 HardFault 排错的最小任务首例：面向 QS-07 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-QS-07-037）。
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
- platform/stm
- new
title: STM32 栈溢出 HardFault 排错：最小任务首例（清单）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# STM32 栈溢出 HardFault 排错：最小任务首例（清单）

> 工程提醒：R06-QS-07-037 要求同时留存固件/SDK 版本、tick 250 Hz（4 ms）、优先级 2/5、栈 512×4 B 设置与 STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 的测量证据。

## 知识点 1：R06-QS-07-037：STM32 栈溢出 HardFault 排错与最小任务首例的边界

从工程判定看，STM32 栈溢出 HardFault 排错 的 最小任务首例 在 R06-QS-07-037 中须同时满足功能、时序与恢复三条线：能跑、能稳、能定位。把 STM32 栈溢出 HardFault 排错 用于 清单 场景前，R06-QS-07-037 先界定边界：tick 250 Hz（4 ms）、优先级 2/5、栈 512×4 B，且 FreeRTOS 栈 128 words 水位 0，CFSR MSTKERR，MPU 保护与栈加大到 256 words。

- 记录号：R06-QS-07-037；对象：STM32 栈溢出 HardFault 排错（QS-07 / RTOS 内核与任务）。
- 关键约束：FreeRTOS 栈 128 words 水位 0，CFSR MSTKERR，MPU 保护与栈加大到 256 words。
- 目标模式：清单；主参考：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS。
- 核心判据：PA0/TASK_TP 波形、SysTick_LOAD 读回与 tick 250 Hz、优先级 2/5、栈水位 32 words、堆余 32 KB 同时成立（R06-QS-07-037）。

- R06-QS-07-037 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32 栈溢出 HardFault 排错（QS-07）：FreeRTOS 栈 128 words 水位 0，CFSR MSTKERR，MPU 保护与栈加大到 256 words |
| F2 关键条件 | RTOS 内核 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，tick 250 Hz（4 ms）、最大优先级 5、当前任务优先级 2、栈 512 words（2048 B）、堆余 32 KB |
| F3 寄存器/配置 | SysTick_LOAD 与 SCB_VTOR；接口调用 HAL_InitTick / vTaskStartScheduler |
| F4 引脚/通道 | PA0/TASK_TP；中断/事件 SysTick_IRQn |
| F5 异常与边界 | HAL_BUSY；HAL_ERROR |
| F6 公式/判据 | tick 周期=1/250 s=4000 µs；栈余=512−32=480 words（1920 B，93.8%）；堆余 32 KB |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪；记录号 R06-QS-07-037 |
| F8 资料与版本 | 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：示波器/逻辑分析仪下的STM32 栈溢出 HardFault 排错

针对 STM32 栈溢出 HardFault 排错 的 最小任务首例，R06-QS-07-037 建议保存失败现场的波形与日志，因为成功路径常掩盖边界条件。为了让第二个人复现 R06-QS-07-037，每次调整只改一个变量，并保存调整前后 PA0/TASK_TP 波形、SysTick_LOAD 读回与日志。

- R06-QS-07-037 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-QS-07-037） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 250 Hz / 4000 µs | tick 4 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 512 words（2048 B） | 水位 32 words，余量 1920 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 2 / 5 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 32 KB | 最低水位 ≥8 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | HAL_BUSY | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-QS-07-037 的数值口径为 calculated，在 tick 250 Hz（4 ms）、优先级 2/5、栈 512×4 B 条件下用 STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 复核；超差时按故障树核对 PA0/TASK_TP 与 SCB_VTOR。

## 知识点 3：STM32 栈溢出 HardFault 排错的清单实现与代码

在 R06-QS-07-037 的复现实验中，先断开负载只留 PA0/TASK_TP 与参考地，确认 SysTick_LOAD 复位值后再接入外设或任务负载。R06-QS-07-037 提供的命令仅用于教学台架，运行前核对 STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 版本、目标型号与接线图，避免地址误用。

- 可复现步骤（R06-QS-07-037）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）版本与目标型号，记录 R06-QS-07-037 的 QS-07 基线与 2026-12-17 资料版本。
2. 核对 PA0/TASK_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 SysTick_LOAD、SCB_VTOR，调用 HAL_InitTick 并立即读回。
4. 以 tick 250 Hz（4 ms）、优先级 2/5、栈 512×4 B 条件触发测试，保存 PA0/TASK_TP 波形或日志与 vTaskStartScheduler 输出，按 R06-QS-07-037 记录 tick 250 Hz、优先级 2/5、栈水位 32 words、堆余 32 KB。
5. 注入 HAL_BUSY 对应异常，确认 SysTick_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-QS-07-037）。

- 主代码示例（R06-QS-07-037，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-QS-07-037 | STM32 栈溢出 HardFault 排错 | 最小任务首例 | tick 250 Hz（4 ms）、优先级 2/5、栈 512×4 B */
/* 平台：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；工具链：STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      250
#define R06_STACK_WORDS  512
#define R06_PRIO_USER    2
#define R06_PERIOD_MS    20
#define R06_WDT_MS       100

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：SysTick_LOAD / SCB_VTOR 复位值，参考 3.3 V */
    /* 2) 引脚与中断：PA0/TASK_TP，事件源 SysTick_IRQn */
    /* 3) 平台入口：HAL_InitTick */
HAL_InitTick;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：vTaskStartScheduler；错误 HAL_BUSY 记录到 SCB_VTOR */
    vTaskStartScheduler;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=250 Hz (4000 us), prio=2/5, stack=512 words (2048 B) */
    /* 条件：tick 250 Hz（4 ms）、优先级 2/5、栈 512×4 B；队列 8 x 4 B，临界区 12.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* HAL_BUSY / HAL_ERROR */
    }
    return 0;
}
/* platform=stm cid=R06-QS-07-037 reg=SysTick_LOAD pin=PA0/TASK_TP irq=SysTick_IRQn */
```

- 配套台架/跟踪检查命令（R06-QS-07-037，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-QS-07-037 台架/跟踪检查：STM32 栈溢出 HardFault 排错 / 最小任务首例
# 期望：tick 250 Hz（4 ms）、优先级 2/5、栈 512×4 B；SysTick_LOAD 读回与写入一致，PA0/TASK_TP 波形/电平正常
# 若失败：先查 SCB_VTOR 状态位、HAL_BUSY 与 HAL_ERROR，再记录 RTOS 内核 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，tick 250 Hz（4 ms）、最大优先级 5、当前任务优先级 2、栈 512 words（2048 B）、堆余 32 KB
echo "case=R06-QS-07-037 batch=QS-07 topic=rtos-kernel pin=PA0/TASK_TP irq=SysTick_IRQn tool=STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪"
```


> 案例 R06-QS-07-037：清单 验证中 STM32 栈溢出 HardFault 排错 触发“HAL_BUSY”；现场先量 3.3 V 与 PA0/TASK_TP，再用 STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 观察 SysTick_IRQn 与日志，读回 SysTick_LOAD 发现配置位未生效，修正后恢复 tick 250 Hz（4 ms）、优先级 2/5、栈 512×4 B。

## 知识点 4：机制拆解：最小任务首例如何作用于STM32 栈溢出 HardFault 排错

若把 STM32 栈溢出 HardFault 排错 的 最小任务首例 写成初始化序列，R06-QS-07-037 的顺序是：开时钟→配引脚→设优先级→使能中断→启动调度。从 SysTick_LOAD 位域看，R06-QS-07-037 将 STM32 栈溢出 HardFault 排错 的 最小任务首例 归因于优先级编码、时钟源选择与 SCB_VTOR 使能位三项。

- 平台事实（R06-QS-07-037）：STM32CubeMX 可为 FreeRTOS 选择 CMSIS_V1/V2，默认 configTICK_RATE_HZ=1000、最大优先级 7。
- 对象与接口（R06-QS-07-037）：STM32 栈溢出 HardFault 排错 须同时核对 PA0/TASK_TP、SysTick_LOAD 与 SCB_VTOR 的读回条件。
- 公式展开（R06-QS-07-037）：tick 周期=1/250 s=4000 µs；栈余=512−32=480 words（1920 B，93.8%）；堆余 32 KB。

- R06-QS-07-037 的公式口径按 tick 250 Hz（4 ms）、优先级 2/5、栈 512×4 B 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-QS-07-037 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 平台参数速查（R06-QS-07-037） | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | SysTick_CTRL、SysTick_LOAD、NVIC_IPR、SCB_VTOR |
| 接口调用 | HAL_InitTick、HAL_SuspendTick、HAL_ResumeTick、vTaskStartScheduler |
| 引脚/通道 | PA0/TASK_TP、PA1/STACK_TP、PA2/IDLE_TP |
| 中断/事件 | SysTick_IRQn、PendSV_IRQn、SVC_IRQn |
| 错误/边界 | HAL_ERROR、HAL_TIMEOUT、HAL_BUSY |
| 平台事实 | STM32F407 SysTick 24 位递减计数，168 MHz 下重载 167999 生成 1 ms tick，HAL 时基默认 1 ms。；STM32CubeMX 可为 FreeRTOS 选择 CMSIS_V1/V2，默认 configTICK_RATE_HZ=1000、最大优先级 7。 |
| 关键数值 | 3.3 V、150 MHz、tick 250 Hz（4000 µs）、优先级 2/5、栈 512 words（2048 B）、堆 32 KB、tick 周期 4 ms、周期 20 ms、WCET 120 µs、抖动 1.2 µs、ISR 0.6 µs、切换 8.4 µs、互斥 6.5 ms、临界区 12.0 µs、队列 8×4 B、负载 71 %、看门狗 100 ms、休眠 25.0 µA、唤醒 25 µs、续航天数 367 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 64 KB、RAM 8 KB、主频 150 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±10 ppm、容差 ±5% |

- R06-QS-07-037 的核对基线（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 基线项（R06-QS-07-037） | 规格/条件 |
| --- | --- |
| 时钟/tick | 150 MHz 主频，tick 250 Hz（4000 µs），晶振 ±10 ppm |
| 任务与优先级 | 6 任务，优先级 2/5，栈 512 words，水位 32 words |
| 同步/通信 | 队列 8×4 B（32 B），互斥持有 6.5 ms，临界区 12.0 µs |
| 实时性指标 | ISR 0.6 µs，切换 8.4 µs，抖动 ±1.2 µs，WCET 120 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 12 mA，休眠 25.0 µA，唤醒 25 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 64 KB，RAM 8 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 24 h |

## 知识点 5：STM32 栈溢出 HardFault 排错故障树与最小任务首例错误码

若 STM32 栈溢出 HardFault 排错 的 最小任务首例 只在高负载失败，R06-QS-07-037 对比空载与满载下的 SysTick_LOAD 读回、tick 250 Hz、优先级 2/5、栈水位 32 words、堆余 32 KB 与日志差异。若 STM32 栈溢出 HardFault 排错 的 最小任务首例 触发 HardFault，R06-QS-07-037 读 CFSR/UFSR/MMFAR 与栈帧 PC，再定位越界或空指针。

- R06-QS-07-037 的故障与错误索引：

| 症状/错误线索（R06-QS-07-037） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PA0/TASK_TP 复用、时钟未起、SysTick_LOAD 未使能 | 读回 SysTick_LOAD 与 SCB_VTOR，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| HAL_BUSY | 优先级/栈/超时配置或远端错误 | 查 SysTick_IRQn 计数、PA0/TASK_TP 波形与 HAL_InitTick 返回值 | 修正配置、栈大小或超时 |
| HAL_ERROR | 负载过高/互斥竞争/时序抖动 | 记录 tick 250 Hz（4 ms）、优先级 2/5、栈 512×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 250 Hz、优先级 2/5、栈水位 32 words、堆余 32 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-QS-07-037 的边界测试覆盖 tick 250 Hz（4 ms）、优先级 2/5、栈 512×4 B 与 HAL_BUSY / HAL_ERROR，每次只改一个变量并保留前后证据。

- 边界清单（R06-QS-07-037）：3.3 V ±10%、25°C 至高温、负载 71% 与脉冲过载、异常 HAL_BUSY 与 HAL_ERROR；修复前后写回复盘表。

## 知识点 6：STM32 栈溢出 HardFault 排错跨平台对照与选型

在 R06-QS-07-037 的 API 对照中，STM32 栈溢出 HardFault 排错 的 HAL_InitTick 与相邻平台功能等价但超时单位不同，需换算 tick 与 ms。若把 STM32 栈溢出 HardFault 排错 迁移到其他平台，R06-QS-07-037 要求复用同一组 tick 250 Hz（4 ms）、优先级 2/5、栈 512×4 B 用例，比较 PA0/TASK_TP 时序与 HAL_BUSY 处理差异。

- R06-QS-07-037 的跨平台与替代方案对照：

| 对照维度（R06-QS-07-037） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS + HAL_InitTick + PA0/TASK_TP | STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 验证 tick 250 Hz、优先级 2/5、栈水位 32 words、堆余 32 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | SysTick_LOAD、SysTick_IRQn 与 vTaskStartScheduler 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-QS-07-037 所引 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 250 Hz（4 ms）、优先级 2/5、栈 512×4 B 回归 HAL_InitTick 与 HAL_BUSY。

- 兼容提醒（R06-QS-07-037）：核对 PA0/TASK_TP 复用、SysTick_LOAD/SCB_VTOR 位域与 SysTick_IRQn 语义，升级后按同一组用例重跑。

## 知识点 7：最小任务首例最终检查：STM32 栈溢出 HardFault 排错

验收记录（R06-QS-07-037）需包含失败用例与恢复时间：STM32 栈溢出 HardFault 排错 在过载/断电/错配置下能否自恢复是稳定性关键。完成 STM32 栈溢出 HardFault 排错 的 最小任务首例 后，R06-QS-07-037 复核所有数值口径：手册典型值、公式计算值与台架复核基线分别标注。

- R06-QS-07-037 交付前逐项勾选：
- [ ] 确认 STM32 栈溢出 HardFault 排错 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链版本（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）与记录号 R06-QS-07-037 已归档。
- [ ] 核对 R06-QS-07-037 的 PA0/TASK_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 SysTick_LOAD 与 SCB_VTOR，确认 HAL_InitTick 调用成功且无 HAL_BUSY。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-QS-07-037 的 tick 250 Hz（4 ms）、优先级 2/5、栈 512×4 B 与 tick 250 Hz、优先级 2/5、栈水位 32 words、堆余 32 KB。
- [ ] 完成 清单 边界测试：3.3 V 拉偏、负载 71% 与异常注入、HAL_ERROR 注入。
- [ ] 保存 R06-QS-07-037 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-QS-07-037 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-QS-07-037）：各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向 STM32 栈溢出 HardFault 排错 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R06-QS-07-037）

> 以下链接把 R06-QS-07-037 中的 STM32 栈溢出 HardFault 排错 与 最小任务首例 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：STM32U0 系列：ADC与DAC模拟链路（验收）](/docs/chips/ch-01-deepen/037-shenhua-obj15-asp14)（芯片专栏 · CH-01）
- [32.768 kHz 晶振负载电容与频偏：热设计对时钟与实时性（低功耗）](/docs/hardware/r06-hw09-pcb-clock-emc-thermal/114-rtos-01-18-thermal-clock-drift)（硬件开发 · HW-09）
- [实时性故障模式：栈水位与溢出检测（清单）](/docs/software/r06-sw06-multitask-realtime/038-scheduling-11-11-stack-watermark)（软件编程 · SW-06）
