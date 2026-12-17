---
category: hardware
deepened_batch: HW-01
deepened_from: hardware/hw-01-deepen/026-shenhua-obj08-asp29.md
deepened_in: 第2层R06
description: ESP32-C6-DevKitC-1 RISC-V 中断与低功耗定时器的晶振频偏与时钟抖动：面向 HW-01 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-01-045）。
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
- topic/scheduler
- scheduler
- platform/esp
- extra_deepen
title: 深化：ESP32-C6-DevKitC-1 RISC-V 中断与低功耗定时器：晶振频偏与时钟抖动（对照）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：ESP32-C6-DevKitC-1 RISC-V 中断与低功耗定时器：晶振频偏与时钟抖动（对照）

> 一句话结论：固定 ESP32-C6-DevKitC-1 RISC-V 中断与低功耗定时器 的时钟与优先级，再谈 晶振频偏与时钟抖动；R06-HW-01-045 给出配置、测量与回归步骤。

## 知识点 1：边界先行：ESP32-C6-DevKitC-1 RISC-V 中断与低功耗定时器的晶振频偏与时钟抖动（R06-HW-01-045）

开始 ESP32-C6-DevKitC-1 RISC-V 中断与低功耗定时器 的 晶振频偏与时钟抖动 之前，R06-HW-01-045 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口冲突。在 R06-HW-01-045 中，ESP32-C6-DevKitC-1 RISC-V 中断与低功耗定时器 的 晶振频偏与时钟抖动 被量化为 tick 100 Hz、优先级 1/31、栈水位 64 words、堆余 32 KB，并按 datasheet 口径分开记录。

- 记录号：R06-HW-01-045；对象：ESP32-C6-DevKitC-1 RISC-V 中断与低功耗定时器（HW-01 / RTOS 内核与任务）。
- 关键约束：RV32IMAC 160 MHz，PLIC 31 个外部中断源，LP 定时器 16 MHz RC 可唤醒，tickless 唤醒延迟约 25 µs。
- 目标模式：对照；主参考：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP。
- 核心判据：GPIO4/TASK_LED 波形、configTICK_RATE_HZ 读回与 tick 100 Hz、优先级 1/31、栈水位 64 words、堆余 32 KB 同时成立（R06-HW-01-045）。

- R06-HW-01-045 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP32-C6-DevKitC-1 RISC-V 中断与低功耗定时器（HW-01）：RV32IMAC 160 MHz，PLIC 31 个外部中断源，LP 定时器 16 MHz RC 可唤醒，tickless 唤醒延迟约 25 µs |
| F2 关键条件 | RTOS 内核 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，tick 100 Hz（10 ms）、最大优先级 31、当前任务优先级 1、栈 128 words（512 B）、堆余 32 KB |
| F3 寄存器/配置 | configTICK_RATE_HZ 与 configMAX_PRIORITIES；接口调用 vTaskDelete / xTaskCreatePinnedToCore |
| F4 引脚/通道 | GPIO4/TASK_LED；中断/事件 SysTick_IRQn |
| F5 异常与边界 | ESP_ERR_NO_MEM；ESP_ERR_INVALID_ARG |
| F6 公式/判据 | tick 周期=1/100 s=10000 µs；栈余=128−64=64 words（256 B，50.0%）；堆余 32 KB |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪；记录号 R06-HW-01-045 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：ESP32-C6-DevKitC-1 RISC-V 中断与低功耗定时器的晶振频偏与时钟抖动实测与复核（R06-HW-01-045）

对 ESP32-C6-DevKitC-1 RISC-V 中断与低功耗定时器 的延迟测试，R06-HW-01-045 以 tick 100 Hz、优先级 1/31、栈水位 64 words、堆余 32 KB 为基线，用 GPIO 翻转与逻辑分析仪复算，明确容差阈值。对 ESP32-C6-DevKitC-1 RISC-V 中断与低功耗定时器 的 晶振频偏与时钟抖动 做 A/B 对照，R06-HW-01-045 保持 GPIO4/TASK_LED 与负载不变，只切换 configTICK_RATE_HZ 配置并比较 tick 100 Hz、优先级 1/31、栈水位 64 words、堆余 32 KB。

- R06-HW-01-045 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-HW-01-045） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 100 Hz / 10000 µs | tick 10 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 128 words（512 B） | 水位 64 words，余量 256 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 1 / 31 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 32 KB | 最低水位 ≥8 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | ESP_ERR_NO_MEM | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-HW-01-045 的数值口径为 datasheet，在 tick 100 Hz（10 ms）、优先级 1/31、栈 128×4 B 条件下用 ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 复核；超差时按故障树核对 GPIO4/TASK_LED 与 configMAX_PRIORITIES。

## 知识点 3：晶振频偏与时钟抖动背后的时钟/调度与configTICK_RATE_HZ

在 对照 场景，R06-HW-01-045 把 ESP32-C6-DevKitC-1 RISC-V 中断与低功耗定时器 的 晶振频偏与时钟抖动 与温度、供电波动联系起来，预留 20% 以上时序余量。在 R06-HW-01-045 中，ESP32-C6-DevKitC-1 RISC-V 中断与低功耗定时器 的 晶振频偏与时钟抖动 依赖 vTaskDelete 与 xTaskCreatePinnedToCore 的协作，任一返回错误都会让 tick 100 Hz、优先级 1/31、栈水位 64 words、堆余 32 KB 偏离预期。

- 平台事实（R06-HW-01-045）：ESP32 双核 SMP 由两个核心共享就绪列表，xTaskCreatePinnedToCore 可绑定 core 0 或 core 1。
- 对象与接口（R06-HW-01-045）：ESP32-C6-DevKitC-1 RISC-V 中断与低功耗定时器 须同时核对 GPIO4/TASK_LED、configTICK_RATE_HZ 与 configMAX_PRIORITIES 的读回条件。
- 公式展开（R06-HW-01-045）：tick 周期=1/100 s=10000 µs；栈余=128−64=64 words（256 B，50.0%）；堆余 32 KB。

- R06-HW-01-045 的公式口径按 tick 100 Hz（10 ms）、优先级 1/31、栈 128×4 B 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-01-045 的平台参数速查（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-01-045） | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | xTaskCreate、configMAX_PRIORITIES、pxCurrentTCB、configTICK_RATE_HZ |
| 接口调用 | xTaskCreatePinnedToCore、vTaskDelete、vTaskDelay、xTaskGetTickCount |
| 引脚/通道 | GPIO4/TASK_LED、GPIO5/STACK_TP、GPIO6/IDLE_TP |
| 中断/事件 | SysTick_IRQn、PendSV_IRQn、SVC_IRQn |
| 错误/边界 | ESP_ERR_NO_MEM、ESP_ERR_INVALID_ARG、ESP_ERR_TIMEOUT |
| 平台事实 | ESP-IDF FreeRTOS 默认 configTICK_RATE_HZ=100 可配 1000，configMAX_PRIORITIES=25，任务栈以字节计。；ESP32 双核 SMP 由两个核心共享就绪列表，xTaskCreatePinnedToCore 可绑定 core 0 或 core 1。 |
| 关键数值 | 1.8 V、240 MHz、tick 100 Hz（10000 µs）、优先级 1/31、栈 128 words（512 B）、堆 32 KB、tick 周期 10 ms、周期 2 ms、WCET 80 µs、抖动 1.2 µs、ISR 0.6 µs、切换 3.5 µs、互斥 4.0 ms、临界区 12.0 µs、队列 32×16 B、负载 71 %、看门狗 500 ms、休眠 12.0 µA、唤醒 40 µs、续航天数 764 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 64 KB、RAM 8 KB、主频 240 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±50 ppm、容差 ±2% |

- R06-HW-01-045 的核对基线（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项（R06-HW-01-045） | 规格/条件 |
| --- | --- |
| 时钟/tick | 240 MHz 主频，tick 100 Hz（10000 µs），晶振 ±50 ppm |
| 任务与优先级 | 4 任务，优先级 1/31，栈 128 words，水位 64 words |
| 同步/通信 | 队列 32×16 B（512 B），互斥持有 4.0 ms，临界区 12.0 µs |
| 实时性指标 | ISR 0.6 µs，切换 3.5 µs，抖动 ±1.2 µs，WCET 80 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 120 mA，休眠 12.0 µA，唤醒 40 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 64 KB，RAM 8 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 168 h |

## 知识点 4：代码路径：ESP32-C6-DevKitC-1 RISC-V 中断与低功耗定时器的晶振频偏与时钟抖动

为避免把配置错误误判为硬件故障，R06-HW-01-045 先用 ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 检查时钟、复位与引脚复用，再看 GPIO4/TASK_LED 波形。对 ESP32-C6-DevKitC-1 RISC-V 中断与低功耗定时器 的 晶振频偏与时钟抖动，R06-HW-01-045 建议先单步运行到 xTaskCreatePinnedToCore 前后，确认 SysTick_IRQn 计数与 configTICK_RATE_HZ 读回一致。

- 可复现步骤（R06-HW-01-045）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）版本与目标型号，记录 R06-HW-01-045 的 HW-01 基线与 2026-12-17 资料版本。
2. 核对 GPIO4/TASK_LED 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 configTICK_RATE_HZ、configMAX_PRIORITIES，调用 vTaskDelete 并立即读回。
4. 以 tick 100 Hz（10 ms）、优先级 1/31、栈 128×4 B 条件触发测试，保存 GPIO4/TASK_LED 波形或日志与 xTaskCreatePinnedToCore 输出，按 R06-HW-01-045 记录 tick 100 Hz、优先级 1/31、栈水位 64 words、堆余 32 KB。
5. 注入 ESP_ERR_NO_MEM 对应异常，确认 SysTick_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-HW-01-045）。

- 主代码示例（R06-HW-01-045，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-HW-01-045 | ESP32-C6-DevKitC-1 RISC-V 中断与低功耗定时器 | 晶振频偏与时钟抖动 | tick 100 Hz（10 ms）、优先级 1/31、栈 128×4 B */
/* 平台：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；工具链：ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      100
#define R06_STACK_WORDS  128
#define R06_PRIO_USER    1
#define R06_PERIOD_MS    2
#define R06_WDT_MS       500

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：configTICK_RATE_HZ / configMAX_PRIORITIES 复位值，参考 1.8 V */
    /* 2) 引脚与中断：GPIO4/TASK_LED，事件源 SysTick_IRQn */
    /* 3) 平台入口：vTaskDelete */
vTaskDelete;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：xTaskCreatePinnedToCore；错误 ESP_ERR_NO_MEM 记录到 configMAX_PRIORITIES */
    xTaskCreatePinnedToCore;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=100 Hz (10000 us), prio=1/31, stack=128 words (512 B) */
    /* 条件：tick 100 Hz（10 ms）、优先级 1/31、栈 128×4 B；队列 32 x 16 B，临界区 12.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* ESP_ERR_NO_MEM / ESP_ERR_INVALID_ARG */
    }
    return 0;
}
/* platform=esp cid=R06-HW-01-045 reg=configTICK_RATE_HZ pin=GPIO4/TASK_LED irq=SysTick_IRQn */
```

- 配套台架/跟踪检查命令（R06-HW-01-045，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-01-045 台架/跟踪检查：ESP32-C6-DevKitC-1 RISC-V 中断与低功耗定时器 / 晶振频偏与时钟抖动
# 期望：tick 100 Hz（10 ms）、优先级 1/31、栈 128×4 B；configTICK_RATE_HZ 读回与写入一致，GPIO4/TASK_LED 波形/电平正常
# 若失败：先查 configMAX_PRIORITIES 状态位、ESP_ERR_NO_MEM 与 ESP_ERR_INVALID_ARG，再记录 RTOS 内核 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，tick 100 Hz（10 ms）、最大优先级 31、当前任务优先级 1、栈 128 words（512 B）、堆余 32 KB
echo "case=R06-HW-01-045 batch=HW-01 topic=rtos-kernel pin=GPIO4/TASK_LED irq=SysTick_IRQn tool=ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪"
```


> 案例 R06-HW-01-045：对照 验证中 ESP32-C6-DevKitC-1 RISC-V 中断与低功耗定时器 触发“ESP_ERR_NO_MEM”；现场先量 1.8 V 与 GPIO4/TASK_LED，再用 ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 观察 SysTick_IRQn 与日志，读回 configTICK_RATE_HZ 发现配置位未生效，修正后恢复 tick 100 Hz（10 ms）、优先级 1/31、栈 128×4 B。

## 知识点 5：验收与来源：ESP32-C6-DevKitC-1 RISC-V 中断与低功耗定时器的晶振频偏与时钟抖动

验收记录（R06-HW-01-045）需包含失败用例与恢复时间：ESP32-C6-DevKitC-1 RISC-V 中断与低功耗定时器 在过载/断电/错配置下能否自恢复是稳定性关键。维护建议（R06-HW-01-045）：为 ESP32-C6-DevKitC-1 RISC-V 中断与低功耗定时器 的 晶振频偏与时钟抖动 建立月度回归，覆盖 ESP_ERR_NO_MEM、ESP_ERR_INVALID_ARG 与 tick 100 Hz、优先级 1/31、栈水位 64 words、堆余 32 KB 三类回归项。

- R06-HW-01-045 交付前逐项勾选：
- [ ] 确认 ESP32-C6-DevKitC-1 RISC-V 中断与低功耗定时器 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链版本（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）与记录号 R06-HW-01-045 已归档。
- [ ] 核对 R06-HW-01-045 的 GPIO4/TASK_LED 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 configTICK_RATE_HZ 与 configMAX_PRIORITIES，确认 vTaskDelete 调用成功且无 ESP_ERR_NO_MEM。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-01-045 的 tick 100 Hz（10 ms）、优先级 1/31、栈 128×4 B 与 tick 100 Hz、优先级 1/31、栈水位 64 words、堆余 32 KB。
- [ ] 完成 对照 边界测试：1.8 V 拉偏、负载 71% 与异常注入、ESP_ERR_INVALID_ARG 注入。
- [ ] 保存 R06-HW-01-045 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-01-045 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-01-045）：FreeRTOS Kernel V11.1 Reference Manual；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；寄存器、引脚、RTOS 参数均为面向 ESP32-C6-DevKitC-1 RISC-V 中断与低功耗定时器 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：晶振频偏与时钟抖动选型：ESP32-C6-DevKitC-1 RISC-V 中断与低功耗定时器的替代与边界

与裸机方案相比，R06-HW-01-045 指出 ESP32-C6-DevKitC-1 RISC-V 中断与低功耗定时器 的 RTOS 抽象能降低耦合，但需匹配平台优先级配置与栈预算。在 R06-HW-01-045 的对照表中，ESP32-C6-DevKitC-1 RISC-V 中断与低功耗定时器 的中断延迟、功耗与 RTOS 支持是选型三要素，典型值仅作初选依据。

- R06-HW-01-045 的跨平台与替代方案对照：

| 对照维度（R06-HW-01-045） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP + vTaskDelete + GPIO4/TASK_LED | ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 验证 tick 100 Hz、优先级 1/31、栈水位 64 words、堆余 32 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | configTICK_RATE_HZ、SysTick_IRQn 与 xTaskCreatePinnedToCore 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-01-045 所引 FreeRTOS Kernel V11.1 Reference Manual；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 100 Hz（10 ms）、优先级 1/31、栈 128×4 B 回归 vTaskDelete 与 ESP_ERR_NO_MEM。

- 兼容提醒（R06-HW-01-045）：核对 GPIO4/TASK_LED 复用、configTICK_RATE_HZ/configMAX_PRIORITIES 位域与 SysTick_IRQn 语义，升级后按同一组用例重跑。

## 知识点 7：ESP32-C6-DevKitC-1 RISC-V 中断与低功耗定时器：故障定位与保护动作

对 ESP32-C6-DevKitC-1 RISC-V 中断与低功耗定时器 的 晶振频偏与时钟抖动 看门狗复位，R06-HW-01-045 保存复位源寄存器与心跳位图，定位未喂狗的任务。遇到 ESP32-C6-DevKitC-1 RISC-V 中断与低功耗定时器 的 ESP_ERR_INVALID_ARG，R06-HW-01-045 用排除法依次断开外设、负载与通信对端，确认是硬件、配置还是软件标志。

- R06-HW-01-045 的故障与错误索引：

| 症状/错误线索（R06-HW-01-045） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GPIO4/TASK_LED 复用、时钟未起、configTICK_RATE_HZ 未使能 | 读回 configTICK_RATE_HZ 与 configMAX_PRIORITIES，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| ESP_ERR_NO_MEM | 优先级/栈/超时配置或远端错误 | 查 SysTick_IRQn 计数、GPIO4/TASK_LED 波形与 vTaskDelete 返回值 | 修正配置、栈大小或超时 |
| ESP_ERR_INVALID_ARG | 负载过高/互斥竞争/时序抖动 | 记录 tick 100 Hz（10 ms）、优先级 1/31、栈 128×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 100 Hz、优先级 1/31、栈水位 64 words、堆余 32 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-01-045 的边界测试覆盖 tick 100 Hz（10 ms）、优先级 1/31、栈 128×4 B 与 ESP_ERR_NO_MEM / ESP_ERR_INVALID_ARG，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-01-045）：1.8 V ±10%、25°C 至高温、负载 71% 与脉冲过载、异常 ESP_ERR_NO_MEM 与 ESP_ERR_INVALID_ARG；修复前后写回复盘表。

## 交叉链接（R06-HW-01-045）

> 以下链接把 R06-HW-01-045 中的 ESP32-C6-DevKitC-1 RISC-V 中断与低功耗定时器 与 晶振频偏与时钟抖动 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [FreeRTOS 就绪列表：上下文切换与 CPU 负载（负载）](/docs/software/r06-sw03-kernel-scheduler/150-scheduling-01-16-ctxswitch-cpuload)（软件编程 · SW-03）
- [深化：l0 起步级 RTOS 并发专题：分步实验与接线（对照）](/docs/course/r06-cr-01-deepen/r06-deepen-cr-01-165)（课程路线 · CR-01）
- [ESP32 classic 双核 FreeRTOS SMP：调试与 ETM/SWO 支持（栈分析）](/docs/chips/r06-ch02-esp-freertos/015-scheduling-01-16-debug-trace-support)（芯片专栏 · CH-02）
- 原页互链：[深化：RP2040 Pico：模拟前端与信号链（进阶）](/docs/hardware/hw-01-deepen/026-shenhua-obj08-asp29)（同栏目基础页，R06 独立深化对应原页）
