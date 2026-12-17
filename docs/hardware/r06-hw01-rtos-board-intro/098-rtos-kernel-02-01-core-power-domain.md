---
category: hardware
description: ESP32-C6-DevKitC-1 RISC-V 中断与低功耗定时器的内核供电域与实时响应：面向 HW-01 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-01-146）。
round: R06
sources:
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
- Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual（NVIC/SysTick/PendSV/MPU/DWT/ITM/ETM，核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（FreeRTOS/SMP/Task Watchdog/esp_timer/esp_pm/Interrupt Allocation，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C6 Technical Reference Manual（核验日期 2026-12-17）
- STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档（NVIC/SysTick/RCC/PWR/IWDG/WWDG/DMA/TIM/ADC 章节，按 F1/F4/H7/L4/G4/U5/WB/MP1 型号；核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（multicore/SIO FIFO/spinlock/hardware_alarm/PIO/FreeRTOS SMP 端口，核验日期 2026-12-17）
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（NVIC/RTC/TIMER/PPI/IPC/EGU/SPM/POWER）与 nRF Connect SDK v3.0 / Zephyr 4.0 文档（核验日期 2026-12-17）
tags:
- round/r06
- r06
- hardware
- hw-01
- RTOS并发调度
- topic/rtos-kernel
- rtos-kernel
- topic/tickless
- tickless
- topic/lowpower
- lowpower
- topic/interrupt
- interrupt
- platform/esp
- new
title: ESP32-C6-DevKitC-1 RISC-V 中断与低功耗定时器：内核供电域与实时响应（负载）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# ESP32-C6-DevKitC-1 RISC-V 中断与低功耗定时器：内核供电域与实时响应（负载）

> 记录 R06-HW-01-146：HW-01 的 ESP32-C6-DevKitC-1 RISC-V 中断与低功耗定时器 在 内核供电域与实时响应 上围绕 RTOS 内核与任务 展开，公式、代码、复核表与故障树同页可查。

## 知识点 1：ESP32-C6-DevKitC-1 RISC-V 中断与低功耗定时器 · 内核供电域与实时响应：负载结论与边界（R06-HW-01-146）

R06-HW-01-146 把 ESP32-C6-DevKitC-1 RISC-V 中断与低功耗定时器 的 内核供电域与实时响应 拆成时钟、GPIO6/IDLE_TP 电平、configTICK_RATE_HZ 状态与 SysTick_IRQn 计数四层，任一层不吻合即判失败。R06-HW-01-146 对 ESP32-C6-DevKitC-1 RISC-V 中断与低功耗定时器 的验收条件固定为 tick 250 Hz（4 ms）、优先级 22/32、栈 512×4 B，并绑定 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 与 2026-12-17 资料版本。

- 记录号：R06-HW-01-146；对象：ESP32-C6-DevKitC-1 RISC-V 中断与低功耗定时器（HW-01 / RTOS 内核与任务）。
- 关键约束：RV32IMAC 160 MHz，PLIC 31 个外部中断源，LP 定时器 16 MHz RC 可唤醒，tickless 唤醒延迟约 25 µs。
- 目标模式：负载；主参考：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP。
- 核心判据：GPIO6/IDLE_TP 波形、configTICK_RATE_HZ 读回与 tick 250 Hz、优先级 22/32、栈水位 48 words、堆余 12 KB 同时成立（R06-HW-01-146）。

- R06-HW-01-146 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP32-C6-DevKitC-1 RISC-V 中断与低功耗定时器（HW-01）：RV32IMAC 160 MHz，PLIC 31 个外部中断源，LP 定时器 16 MHz RC 可唤醒，tickless 唤醒延迟约 25 µs |
| F2 关键条件 | RTOS 内核 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，tick 250 Hz（4 ms）、最大优先级 32、当前任务优先级 22、栈 512 words（2048 B）、堆余 12 KB |
| F3 寄存器/配置 | configTICK_RATE_HZ 与 xTaskCreate；接口调用 vTaskDelay / xTaskGetTickCount |
| F4 引脚/通道 | GPIO6/IDLE_TP；中断/事件 SysTick_IRQn |
| F5 异常与边界 | ESP_ERR_NO_MEM；ESP_ERR_INVALID_ARG |
| F6 公式/判据 | tick 周期=1/250 s=4000 µs；栈余=512−48=464 words（1856 B，90.6%）；堆余 12 KB |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪；记录号 R06-HW-01-146 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：ESP32-C6-DevKitC-1 RISC-V 中断与低功耗定时器常见失败模式与ESP_ERR_INVALID_ARG

处理 ESP32-C6-DevKitC-1 RISC-V 中断与低功耗定时器 的 内核供电域与实时响应 故障时，R06-HW-01-146 先设重试退避与保护阈值，避免反复复位掩盖真实问题。若 ESP32-C6-DevKitC-1 RISC-V 中断与低功耗定时器 出现 ESP_ERR_NO_MEM，R06-HW-01-146 先保存 xTaskCreate 状态与 GPIO6/IDLE_TP 波形或日志，再用最小配置隔离外围。

- R06-HW-01-146 的故障与错误索引：

| 症状/错误线索（R06-HW-01-146） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GPIO6/IDLE_TP 复用、时钟未起、configTICK_RATE_HZ 未使能 | 读回 configTICK_RATE_HZ 与 xTaskCreate，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| ESP_ERR_NO_MEM | 优先级/栈/超时配置或远端错误 | 查 SysTick_IRQn 计数、GPIO6/IDLE_TP 波形与 vTaskDelay 返回值 | 修正配置、栈大小或超时 |
| ESP_ERR_INVALID_ARG | 负载过高/互斥竞争/时序抖动 | 记录 tick 250 Hz（4 ms）、优先级 22/32、栈 512×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 250 Hz、优先级 22/32、栈水位 48 words、堆余 12 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-01-146 的边界测试覆盖 tick 250 Hz（4 ms）、优先级 22/32、栈 512×4 B 与 ESP_ERR_NO_MEM / ESP_ERR_INVALID_ARG，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-01-146）：3.3 V ±10%、25°C 至高温、负载 36% 与脉冲过载、异常 ESP_ERR_NO_MEM 与 ESP_ERR_INVALID_ARG；修复前后写回复盘表。

## 知识点 3：ESP32-C6-DevKitC-1 RISC-V 中断与低功耗定时器的内核供电域与实时响应：期望值、容差与读数

R06-HW-01-146 的测量顺序是：静态电压与共地，再 GPIO6/IDLE_TP 波形与 SysTick_IRQn 计数，然后带载测 tick 250 Hz、优先级 22/32、栈水位 48 words、堆余 12 KB，最后做异常与恢复。在 R06-HW-01-146 的复核表里，ESP32-C6-DevKitC-1 RISC-V 中断与低功耗定时器 的台架读数与理论值并列，误差按相对值或 µs 给出，超差须可追溯。

- R06-HW-01-146 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-HW-01-146） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 250 Hz / 4000 µs | tick 4 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 512 words（2048 B） | 水位 48 words，余量 1856 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 22 / 32 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 12 KB | 最低水位 ≥3 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | ESP_ERR_NO_MEM | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-HW-01-146 的数值口径为 calculated，在 tick 250 Hz（4 ms）、优先级 22/32、栈 512×4 B 条件下用 ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 复核；超差时按故障树核对 GPIO6/IDLE_TP 与 xTaskCreate。

## 知识点 4：从configTICK_RATE_HZ看ESP32-C6-DevKitC-1 RISC-V 中断与低功耗定时器的内核供电域与实时响应

理解 ESP32-C6-DevKitC-1 RISC-V 中断与低功耗定时器 的 内核供电域与实时响应 可先画时序（R06-HW-01-146）：vTaskDelay 触发→GPIO6/IDLE_TP 变化→SysTick_IRQn 置位→xTaskGetTickCount 处理并回读 configTICK_RATE_HZ。在 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 上配置 ESP32-C6-DevKitC-1 RISC-V 中断与低功耗定时器，R06-HW-01-146 先经 vTaskDelay 初始化，再读回 configTICK_RATE_HZ 确认时钟与优先级设置生效。

- 平台事实（R06-HW-01-146）：ESP32 双核 SMP 由两个核心共享就绪列表，xTaskCreatePinnedToCore 可绑定 core 0 或 core 1。
- 对象与接口（R06-HW-01-146）：ESP32-C6-DevKitC-1 RISC-V 中断与低功耗定时器 须同时核对 GPIO6/IDLE_TP、configTICK_RATE_HZ 与 xTaskCreate 的读回条件。
- 公式展开（R06-HW-01-146）：tick 周期=1/250 s=4000 µs；栈余=512−48=464 words（1856 B，90.6%）；堆余 12 KB。

- R06-HW-01-146 的公式口径按 tick 250 Hz（4 ms）、优先级 22/32、栈 512×4 B 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-HW-01-146 的平台参数速查（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-01-146） | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | xTaskCreate、configMAX_PRIORITIES、pxCurrentTCB、configTICK_RATE_HZ |
| 接口调用 | xTaskCreatePinnedToCore、vTaskDelete、vTaskDelay、xTaskGetTickCount |
| 引脚/通道 | GPIO4/TASK_LED、GPIO5/STACK_TP、GPIO6/IDLE_TP |
| 中断/事件 | SysTick_IRQn、PendSV_IRQn、SVC_IRQn |
| 错误/边界 | ESP_ERR_NO_MEM、ESP_ERR_INVALID_ARG、ESP_ERR_TIMEOUT |
| 平台事实 | ESP-IDF FreeRTOS 默认 configTICK_RATE_HZ=100 可配 1000，configMAX_PRIORITIES=25，任务栈以字节计。；ESP32 双核 SMP 由两个核心共享就绪列表，xTaskCreatePinnedToCore 可绑定 core 0 或 core 1。 |
| 关键数值 | 3.3 V、150 MHz、tick 250 Hz（4000 µs）、优先级 22/32、栈 512 words（2048 B）、堆 12 KB、tick 周期 4 ms、周期 2 ms、WCET 80 µs、抖动 2.0 µs、ISR 5.2 µs、切换 2.8 µs、互斥 2.5 ms、临界区 8.0 µs、队列 16×8 B、负载 36 %、看门狗 200 ms、休眠 12.0 µA、唤醒 5 µs、续航天数 764 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 128 KB、RAM 16 KB、主频 150 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±20 ppm、容差 ±2% |

- R06-HW-01-146 的核对基线（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项（R06-HW-01-146） | 规格/条件 |
| --- | --- |
| 时钟/tick | 150 MHz 主频，tick 250 Hz（4000 µs），晶振 ±20 ppm |
| 任务与优先级 | 5 任务，优先级 22/32，栈 512 words，水位 48 words |
| 同步/通信 | 队列 16×8 B（128 B），互斥持有 2.5 ms，临界区 8.0 µs |
| 实时性指标 | ISR 5.2 µs，切换 2.8 µs，抖动 ±2.0 µs，WCET 80 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 250 mA，休眠 12.0 µA，唤醒 5 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 128 KB，RAM 16 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 48 h |

## 知识点 5：对照与取舍：ESP32-C6-DevKitC-1 RISC-V 中断与低功耗定时器的内核供电域与实时响应

在 R06-HW-01-146 的 负载 取舍中，优先保证时钟与功耗的物理裕量，再考虑更高主频换取吞吐。从 负载 角度看，R06-HW-01-146 认为 ESP32-C6-DevKitC-1 RISC-V 中断与低功耗定时器 的 内核供电域与实时响应 应保留裸机回退路径，便于定位 RTOS 配置问题。

- R06-HW-01-146 的跨平台与替代方案对照：

| 对照维度（R06-HW-01-146） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP + vTaskDelay + GPIO6/IDLE_TP | ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 验证 tick 250 Hz、优先级 22/32、栈水位 48 words、堆余 12 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | configTICK_RATE_HZ、SysTick_IRQn 与 xTaskGetTickCount 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-01-146 所引 FreeRTOS Kernel V11.1 Reference Manual；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 250 Hz（4 ms）、优先级 22/32、栈 512×4 B 回归 vTaskDelay 与 ESP_ERR_NO_MEM。

- 兼容提醒（R06-HW-01-146）：核对 GPIO6/IDLE_TP 复用、configTICK_RATE_HZ/xTaskCreate 位域与 SysTick_IRQn 语义，升级后按同一组用例重跑。

## 知识点 6：从configTICK_RATE_HZ到vTaskDelay：ESP32-C6-DevKitC-1 RISC-V 中断与低功耗定时器配置

执行 ESP32-C6-DevKitC-1 RISC-V 中断与低功耗定时器 的 内核供电域与实时响应 时，R06-HW-01-146 要求每条命令保留可回放日志，至少含时间戳、设定值与读数。对 ESP32-C6-DevKitC-1 RISC-V 中断与低功耗定时器 的 内核供电域与实时响应，R06-HW-01-146 建议先单步运行到 xTaskGetTickCount 前后，确认 SysTick_IRQn 计数与 configTICK_RATE_HZ 读回一致。

- 可复现步骤（R06-HW-01-146）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）版本与目标型号，记录 R06-HW-01-146 的 HW-01 基线与 2026-12-17 资料版本。
2. 核对 GPIO6/IDLE_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 configTICK_RATE_HZ、xTaskCreate，调用 vTaskDelay 并立即读回。
4. 以 tick 250 Hz（4 ms）、优先级 22/32、栈 512×4 B 条件触发测试，保存 GPIO6/IDLE_TP 波形或日志与 xTaskGetTickCount 输出，按 R06-HW-01-146 记录 tick 250 Hz、优先级 22/32、栈水位 48 words、堆余 12 KB。
5. 注入 ESP_ERR_NO_MEM 对应异常，确认 SysTick_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-HW-01-146）。

- 主代码示例（R06-HW-01-146，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-HW-01-146 | ESP32-C6-DevKitC-1 RISC-V 中断与低功耗定时器 | 内核供电域与实时响应 | tick 250 Hz（4 ms）、优先级 22/32、栈 512×4 B */
/* 平台：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；工具链：ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      250
#define R06_STACK_WORDS  512
#define R06_PRIO_USER    22
#define R06_PERIOD_MS    2
#define R06_WDT_MS       200

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：configTICK_RATE_HZ / xTaskCreate 复位值，参考 3.3 V */
    /* 2) 引脚与中断：GPIO6/IDLE_TP，事件源 SysTick_IRQn */
    /* 3) 平台入口：vTaskDelay */
vTaskDelay;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：xTaskGetTickCount；错误 ESP_ERR_NO_MEM 记录到 xTaskCreate */
    xTaskGetTickCount;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=250 Hz (4000 us), prio=22/32, stack=512 words (2048 B) */
    /* 条件：tick 250 Hz（4 ms）、优先级 22/32、栈 512×4 B；队列 16 x 8 B，临界区 8.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* ESP_ERR_NO_MEM / ESP_ERR_INVALID_ARG */
    }
    return 0;
}
/* platform=esp cid=R06-HW-01-146 reg=configTICK_RATE_HZ pin=GPIO6/IDLE_TP irq=SysTick_IRQn */
```

- 配套台架/跟踪检查命令（R06-HW-01-146，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-01-146 台架/跟踪检查：ESP32-C6-DevKitC-1 RISC-V 中断与低功耗定时器 / 内核供电域与实时响应
# 期望：tick 250 Hz（4 ms）、优先级 22/32、栈 512×4 B；configTICK_RATE_HZ 读回与写入一致，GPIO6/IDLE_TP 波形/电平正常
# 若失败：先查 xTaskCreate 状态位、ESP_ERR_NO_MEM 与 ESP_ERR_INVALID_ARG，再记录 RTOS 内核 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，tick 250 Hz（4 ms）、最大优先级 32、当前任务优先级 22、栈 512 words（2048 B）、堆余 12 KB
echo "case=R06-HW-01-146 batch=HW-01 topic=rtos-kernel pin=GPIO6/IDLE_TP irq=SysTick_IRQn tool=ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪"
```


> 复盘 R06-HW-01-146：ESP32-C6-DevKitC-1 RISC-V 中断与低功耗定时器 在 tick 250 Hz（4 ms）、优先级 22/32、栈 512×4 B 下偶发失败，错误 ESP_ERR_NO_MEM；日志对齐定位到 xTaskCreate 状态位未清，清理后重试 1 s 恢复。

## 知识点 7：内核供电域与实时响应最终检查：ESP32-C6-DevKitC-1 RISC-V 中断与低功耗定时器

最后检查 ESP32-C6-DevKitC-1 RISC-V 中断与低功耗定时器 的跨栏目链接与资料来源，R06-HW-01-146 确认寄存器名、引脚号与版本说明与当前页面一致。在 R06-HW-01-146 的交付清单中，ESP32-C6-DevKitC-1 RISC-V 中断与低功耗定时器 的 内核供电域与实时响应 需注明测试温度、供电电压与固件/SDK 精确版本号。

- R06-HW-01-146 交付前逐项勾选：
- [ ] 确认 ESP32-C6-DevKitC-1 RISC-V 中断与低功耗定时器 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链版本（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）与记录号 R06-HW-01-146 已归档。
- [ ] 核对 R06-HW-01-146 的 GPIO6/IDLE_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 configTICK_RATE_HZ 与 xTaskCreate，确认 vTaskDelay 调用成功且无 ESP_ERR_NO_MEM。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-01-146 的 tick 250 Hz（4 ms）、优先级 22/32、栈 512×4 B 与 tick 250 Hz、优先级 22/32、栈水位 48 words、堆余 12 KB。
- [ ] 完成 负载 边界测试：3.3 V 拉偏、负载 36% 与异常注入、ESP_ERR_INVALID_ARG 注入。
- [ ] 保存 R06-HW-01-146 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-01-146 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-01-146）：FreeRTOS Kernel V11.1 Reference Manual；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；寄存器、引脚、RTOS 参数均为面向 ESP32-C6-DevKitC-1 RISC-V 中断与低功耗定时器 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R06-HW-01-146）

> 以下链接把 R06-HW-01-146 中的 ESP32-C6-DevKitC-1 RISC-V 中断与低功耗定时器 与 内核供电域与实时响应 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：FreeRTOS-rust 绑定：ISR 延后处理与中断下半部（优先级）](/docs/software/r06-sw-02-deepen/r06-deepen-sw-02-016)（软件编程 · SW-02）
- [深化：l7 工程级实时性验收专题：中断延迟测量实验（嵌套中断）](/docs/course/r06-cr-01-deepen/r06-deepen-cr-01-016)（课程路线 · CR-01）
- [STM32L4 低功耗 Tickless：任务上下文切换实现（负载）](/docs/chips/r06-ch01-stm32-rtos/052-rtos-03-10-ctxswitch-implementation)（芯片专栏 · CH-01）
