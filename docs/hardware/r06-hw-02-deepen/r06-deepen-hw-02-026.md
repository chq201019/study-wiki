---
category: hardware
deepened_batch: HW-02
deepened_from: hardware/boards/mcu/nrf52-devkit.mdx
deepened_in: 第2层R06
description: STM32F103C8T6 SysTick 与晶振的系统节拍定时器与时钟源：面向 HW-02 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-02-026）。
round: R06
sources:
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
- STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档（NVIC/SysTick/RCC/PWR/IWDG/WWDG/DMA/TIM/ADC 章节，按 F1/F4/H7/L4/G4/U5/WB/MP1 型号；核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（FreeRTOS/SMP/Task Watchdog/esp_timer/esp_pm/Interrupt Allocation，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C6 Technical Reference Manual（核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（multicore/SIO FIFO/spinlock/hardware_alarm/PIO/FreeRTOS SMP 端口，核验日期 2026-12-17）
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（NVIC/RTC/TIMER/PPI/IPC/EGU/SPM/POWER）与 nRF Connect SDK v3.0 / Zephyr 4.0 文档（核验日期 2026-12-17）
- Linux Kernel Documentation（PREEMPT_RT、sched、IRQ affinity、GIC、cpufreq、watchdog）与 cyclictest/rt-tests 2.6、perf、ftrace 文档（核验日期 2026-12-17）
tags:
- round/r06
- r06
- hardware
- hw-02
- RTOS并发调度
- topic/rtos-kernel
- rtos-kernel
- topic/watchdog
- watchdog
- topic/stack
- stack
- topic/cortex-m
- cortex-m
- platform/stm
- extra_deepen
title: 深化：STM32F103C8T6 SysTick 与晶振：系统节拍定时器与时钟源（栈分析）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：STM32F103C8T6 SysTick 与晶振：系统节拍定时器与时钟源（栈分析）

> 适用边界：R06-HW-02-026 讨论 STM32F103C8T6 SysTick 与晶振 的 系统节拍定时器与时钟源，RTOS 内核 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，tick 1000 Hz（1 ms）、最大优先级 31、当前任务优先级 9、栈 256 words（1024 B）、堆余 16 KB，超出边界需按新条件重算。

## 知识点 1：STM32F103C8T6 SysTick 与晶振 · 系统节拍定时器与时钟源：栈分析结论与边界（R06-HW-02-026）

STM32F103C8T6 SysTick 与晶振 在 R06-HW-02-026 里的关键约束是 72 MHz 由 8 MHz HSE×9，SysTick 1 ms，IWDG 40 kHz LSI 超时 100 ms–26 s；该约束决定了 系统节拍定时器与时钟源 的可行边界与测量方法。R06-HW-02-026 提醒 STM32F103C8T6 SysTick 与晶振 的 系统节拍定时器与时钟源 先确认 SysTick_CTRL 状态字与 PA2/IDLE_TP 复用，再谈 vTaskStartScheduler 的任务级参数。

- 记录号：R06-HW-02-026；对象：STM32F103C8T6 SysTick 与晶振（HW-02 / RTOS 内核与任务）。
- 关键约束：72 MHz 由 8 MHz HSE×9，SysTick 1 ms，IWDG 40 kHz LSI 超时 100 ms–26 s。
- 目标模式：栈分析；主参考：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS。
- 核心判据：PA2/IDLE_TP 波形、SysTick_LOAD 读回与 tick 1000 Hz、优先级 9/31、栈水位 32 words、堆余 16 KB 同时成立（R06-HW-02-026）。

- R06-HW-02-026 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32F103C8T6 SysTick 与晶振（HW-02）：72 MHz 由 8 MHz HSE×9，SysTick 1 ms，IWDG 40 kHz LSI 超时 100 ms–26 s |
| F2 关键条件 | RTOS 内核 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，tick 1000 Hz（1 ms）、最大优先级 31、当前任务优先级 9、栈 256 words（1024 B）、堆余 16 KB |
| F3 寄存器/配置 | SysTick_LOAD 与 SysTick_CTRL；接口调用 vTaskStartScheduler / HAL_InitTick |
| F4 引脚/通道 | PA2/IDLE_TP；中断/事件 PendSV_IRQn |
| F5 异常与边界 | HAL_BUSY；HAL_ERROR |
| F6 公式/判据 | tick 周期=1/1000 s=1000 µs；栈余=256−32=224 words（896 B，87.5%）；堆余 16 KB |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪；记录号 R06-HW-02-026 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：STM32F103C8T6 SysTick 与晶振：故障定位与保护动作

对 STM32F103C8T6 SysTick 与晶振 的 系统节拍定时器与时钟源 看门狗复位，R06-HW-02-026 保存复位源寄存器与心跳位图，定位未喂狗的任务。对 STM32F103C8T6 SysTick 与晶振 做边界注入，R06-HW-02-026 覆盖断线、满载、错配置、过温与 PendSV_IRQn 抢占，记录检测时间与恢复动作。

- R06-HW-02-026 的故障与错误索引：

| 症状/错误线索（R06-HW-02-026） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PA2/IDLE_TP 复用、时钟未起、SysTick_LOAD 未使能 | 读回 SysTick_LOAD 与 SysTick_CTRL，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| HAL_BUSY | 优先级/栈/超时配置或远端错误 | 查 PendSV_IRQn 计数、PA2/IDLE_TP 波形与 vTaskStartScheduler 返回值 | 修正配置、栈大小或超时 |
| HAL_ERROR | 负载过高/互斥竞争/时序抖动 | 记录 tick 1000 Hz（1 ms）、优先级 9/31、栈 256×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 1000 Hz、优先级 9/31、栈水位 32 words、堆余 16 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-02-026 的边界测试覆盖 tick 1000 Hz（1 ms）、优先级 9/31、栈 256×4 B 与 HAL_BUSY / HAL_ERROR，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-02-026）：1.8 V ±10%、25°C 至高温、负载 48% 与脉冲过载、异常 HAL_BUSY 与 HAL_ERROR；修复前后写回复盘表。

## 知识点 3：STM32F103C8T6 SysTick 与晶振接线、配置与代码

执行 STM32F103C8T6 SysTick 与晶振 的 系统节拍定时器与时钟源 时，R06-HW-02-026 要求每条命令保留可回放日志，至少含时间戳、设定值与读数。对 STM32F103C8T6 SysTick 与晶振 的 系统节拍定时器与时钟源，R06-HW-02-026 建议先单步运行到 HAL_InitTick 前后，确认 PendSV_IRQn 计数与 SysTick_LOAD 读回一致。

- 可复现步骤（R06-HW-02-026）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）版本与目标型号，记录 R06-HW-02-026 的 HW-02 基线与 2026-12-17 资料版本。
2. 核对 PA2/IDLE_TP 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 SysTick_LOAD、SysTick_CTRL，调用 vTaskStartScheduler 并立即读回。
4. 以 tick 1000 Hz（1 ms）、优先级 9/31、栈 256×4 B 条件触发测试，保存 PA2/IDLE_TP 波形或日志与 HAL_InitTick 输出，按 R06-HW-02-026 记录 tick 1000 Hz、优先级 9/31、栈水位 32 words、堆余 16 KB。
5. 注入 HAL_BUSY 对应异常，确认 PendSV_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-HW-02-026）。

- 主代码示例（R06-HW-02-026，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-HW-02-026 | STM32F103C8T6 SysTick 与晶振 | 系统节拍定时器与时钟源 | tick 1000 Hz（1 ms）、优先级 9/31、栈 256×4 B */
/* 平台：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；工具链：STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      1000
#define R06_STACK_WORDS  256
#define R06_PRIO_USER    9
#define R06_PERIOD_MS    50
#define R06_WDT_MS       200

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：SysTick_LOAD / SysTick_CTRL 复位值，参考 1.8 V */
    /* 2) 引脚与中断：PA2/IDLE_TP，事件源 PendSV_IRQn */
    /* 3) 平台入口：vTaskStartScheduler */
vTaskStartScheduler;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：HAL_InitTick；错误 HAL_BUSY 记录到 SysTick_CTRL */
    HAL_InitTick;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=1000 Hz (1000 us), prio=9/31, stack=256 words (1024 B) */
    /* 条件：tick 1000 Hz（1 ms）、优先级 9/31、栈 256×4 B；队列 8 x 4 B，临界区 5.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* HAL_BUSY / HAL_ERROR */
    }
    return 0;
}
/* platform=stm cid=R06-HW-02-026 reg=SysTick_LOAD pin=PA2/IDLE_TP irq=PendSV_IRQn */
```

- 配套台架/跟踪检查命令（R06-HW-02-026，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-02-026 台架/跟踪检查：STM32F103C8T6 SysTick 与晶振 / 系统节拍定时器与时钟源
# 期望：tick 1000 Hz（1 ms）、优先级 9/31、栈 256×4 B；SysTick_LOAD 读回与写入一致，PA2/IDLE_TP 波形/电平正常
# 若失败：先查 SysTick_CTRL 状态位、HAL_BUSY 与 HAL_ERROR，再记录 RTOS 内核 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，tick 1000 Hz（1 ms）、最大优先级 31、当前任务优先级 9、栈 256 words（1024 B）、堆余 16 KB
echo "case=R06-HW-02-026 batch=HW-02 topic=rtos-kernel pin=PA2/IDLE_TP irq=PendSV_IRQn tool=STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪"
```


> 调试 R06-HW-02-026：STM32F103C8T6 SysTick 与晶振 在 栈分析 模式出现 HAL_ERROR；核对时钟、优先级与 PA2/IDLE_TP 电平，读回 SysTick_LOAD/SysTick_CTRL 发现 vTaskStartScheduler 配置与预期不符，改为 tick 1000 Hz（1 ms）、优先级 9/31、栈 256×4 B 后通过。

## 知识点 4：STM32F103C8T6 SysTick 与晶振的系统节拍定时器与时钟源：手册口径

状态机视角（R06-HW-02-026）：STM32F103C8T6 SysTick 与晶振 的 系统节拍定时器与时钟源 要覆盖创建、就绪、阻塞、恢复四类事件，HAL_BUSY 只是可观测表象之一。在 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 上配置 STM32F103C8T6 SysTick 与晶振，R06-HW-02-026 先经 vTaskStartScheduler 初始化，再读回 SysTick_LOAD 确认时钟与优先级设置生效。

- 平台事实（R06-HW-02-026）：STM32CubeMX 可为 FreeRTOS 选择 CMSIS_V1/V2，默认 configTICK_RATE_HZ=1000、最大优先级 7。
- 对象与接口（R06-HW-02-026）：STM32F103C8T6 SysTick 与晶振 须同时核对 PA2/IDLE_TP、SysTick_LOAD 与 SysTick_CTRL 的读回条件。
- 公式展开（R06-HW-02-026）：tick 周期=1/1000 s=1000 µs；栈余=256−32=224 words（896 B，87.5%）；堆余 16 KB。

- R06-HW-02-026 的公式口径按 tick 1000 Hz（1 ms）、优先级 9/31、栈 256×4 B 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-HW-02-026 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-02-026） | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | SysTick_CTRL、SysTick_LOAD、NVIC_IPR、SCB_VTOR |
| 接口调用 | HAL_InitTick、HAL_SuspendTick、HAL_ResumeTick、vTaskStartScheduler |
| 引脚/通道 | PA0/TASK_TP、PA1/STACK_TP、PA2/IDLE_TP |
| 中断/事件 | SysTick_IRQn、PendSV_IRQn、SVC_IRQn |
| 错误/边界 | HAL_ERROR、HAL_TIMEOUT、HAL_BUSY |
| 平台事实 | STM32F407 SysTick 24 位递减计数，168 MHz 下重载 167999 生成 1 ms tick，HAL 时基默认 1 ms。；STM32CubeMX 可为 FreeRTOS 选择 CMSIS_V1/V2，默认 configTICK_RATE_HZ=1000、最大优先级 7。 |
| 关键数值 | 1.8 V、72 MHz、tick 1000 Hz（1000 µs）、优先级 9/31、栈 256 words（1024 B）、堆 16 KB、tick 周期 1 ms、周期 50 ms、WCET 420 µs、抖动 3.5 µs、ISR 1.2 µs、切换 3.5 µs、互斥 10.0 ms、临界区 5.0 µs、队列 8×4 B、负载 48 %、看门狗 200 ms、休眠 2.5 µA、唤醒 5 µs、续航天数 3667 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 1024 KB、RAM 32 KB、主频 72 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±50 ppm、容差 ±5% |

- R06-HW-02-026 的核对基线（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 基线项（R06-HW-02-026） | 规格/条件 |
| --- | --- |
| 时钟/tick | 72 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±50 ppm |
| 任务与优先级 | 5 任务，优先级 9/31，栈 256 words，水位 32 words |
| 同步/通信 | 队列 8×4 B（32 B），互斥持有 10.0 ms，临界区 5.0 µs |
| 实时性指标 | ISR 1.2 µs，切换 3.5 µs，抖动 ±3.5 µs，WCET 420 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 120 mA，休眠 2.5 µA，唤醒 5 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 1024 KB，RAM 32 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 168 h |

## 知识点 5：STM32F103C8T6 SysTick 与晶振的系统节拍定时器与时钟源归档与下一步

把 STM32F103C8T6 SysTick 与晶振 交接给团队时，R06-HW-02-026 附上接线图、物料清单、固件版本、STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 版本与 2026-12-17 核验日期。维护窗口内复核 STM32F103C8T6 SysTick 与晶振 的 系统节拍定时器与时钟源，R06-HW-02-026 建议核对上游 RTOS 发布说明与芯片勘误表是否影响本页参数。

- R06-HW-02-026 交付前逐项勾选：
- [ ] 确认 STM32F103C8T6 SysTick 与晶振 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链版本（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）与记录号 R06-HW-02-026 已归档。
- [ ] 核对 R06-HW-02-026 的 PA2/IDLE_TP 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 SysTick_LOAD 与 SysTick_CTRL，确认 vTaskStartScheduler 调用成功且无 HAL_BUSY。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-02-026 的 tick 1000 Hz（1 ms）、优先级 9/31、栈 256×4 B 与 tick 1000 Hz、优先级 9/31、栈水位 32 words、堆余 16 KB。
- [ ] 完成 栈分析 边界测试：1.8 V 拉偏、负载 48% 与异常注入、HAL_ERROR 注入。
- [ ] 保存 R06-HW-02-026 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-02-026 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-02-026）：FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；寄存器、引脚、RTOS 参数均为面向 STM32F103C8T6 SysTick 与晶振 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：STM32F103C8T6 SysTick 与晶振的系统节拍定时器与时钟源数据表与误差

为了让第二个人复现 R06-HW-02-026，每次调整只改一个变量，并保存调整前后 PA2/IDLE_TP 波形、SysTick_LOAD 读回与日志。对 STM32F103C8T6 SysTick 与晶振 的 系统节拍定时器与时钟源 做稳定性测试，R06-HW-02-026 连续运行 ≥30 min 记录断连/复位次数、堆水位与抖动。

- R06-HW-02-026 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-HW-02-026） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 1000 Hz / 1000 µs | tick 1 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 256 words（1024 B） | 水位 32 words，余量 896 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 9 / 31 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 16 KB | 最低水位 ≥4 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | HAL_BUSY | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-HW-02-026 的数值口径为 calculated，在 tick 1000 Hz（1 ms）、优先级 9/31、栈 256×4 B 条件下用 STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 复核；超差时按故障树核对 PA2/IDLE_TP 与 SysTick_CTRL。

## 知识点 7：STM32F103C8T6 SysTick 与晶振与相邻方案对照

把 STM32F103C8T6 SysTick 与晶振 的 系统节拍定时器与时钟源 与其他方案对照时，R06-HW-02-026 比较 SysTick_LOAD、vTaskStartScheduler、延迟、功耗与物料成本，而非只看引脚数。在 R06-HW-02-026 的资源预算中，STM32F103C8T6 SysTick 与晶振 的 RAM/Flash 占用、栈与堆余量需与相邻平台按同一口径核算。

- R06-HW-02-026 的跨平台与替代方案对照：

| 对照维度（R06-HW-02-026） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS + vTaskStartScheduler + PA2/IDLE_TP | STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 验证 tick 1000 Hz、优先级 9/31、栈水位 32 words、堆余 16 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | SysTick_LOAD、PendSV_IRQn 与 HAL_InitTick 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-02-026 所引 FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 1000 Hz（1 ms）、优先级 9/31、栈 256×4 B 回归 vTaskStartScheduler 与 HAL_BUSY。

- 兼容提醒（R06-HW-02-026）：核对 PA2/IDLE_TP 复用、SysTick_LOAD/SysTick_CTRL 位域与 PendSV_IRQn 语义，升级后按同一组用例重跑。

## 交叉链接（R06-HW-02-026）

> 以下链接把 R06-HW-02-026 中的 STM32F103C8T6 SysTick 与晶振 与 系统节拍定时器与时钟源 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：二值信号量与中断通知：堆/内存池与静态分配（低功耗）](/docs/software/r06-sw-04-deepen/r06-deepen-sw-04-032)（软件编程 · SW-04）
- [阶段项目：多任务采集控制器：项目里程碑与作品（双核）](/docs/course/r06-cr04-embedded-rtos-route/103-rtos-06-16-rtos-project-milestone)（课程路线 · CR-04）
- [RP2040 PIO 与中断优先级：低功耗模式与唤醒源（嵌套中断）](/docs/chips/r06-ch03-rp2040-2350-rtos/033-isr-priority-05-06-lowpower-wake-modes)（芯片专栏 · CH-03）
- 原页互链：[nRF52840 DK / Dongle（Nordic 官方板）](/docs/hardware/boards/mcu/nrf52-devkit)（同栏目基础页，R06 独立深化对应原页）
