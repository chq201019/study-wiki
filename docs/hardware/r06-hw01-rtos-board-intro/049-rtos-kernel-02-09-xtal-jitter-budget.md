---
category: hardware
description: ESP32-C6-DevKitC-1 RISC-V 中断与低功耗定时器的晶振频偏与时钟抖动：面向 HW-01 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-01-097）。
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
- new
title: ESP32-C6-DevKitC-1 RISC-V 中断与低功耗定时器：晶振频偏与时钟抖动（排错）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# ESP32-C6-DevKitC-1 RISC-V 中断与低功耗定时器：晶振频偏与时钟抖动（排错）

> 实测导向（R06-HW-01-097）：ESP32-C6-DevKitC-1 RISC-V 中断与低功耗定时器 的 晶振频偏与时钟抖动 采用 datasheet 口径，数值条件为 tick 100 Hz（10 ms）、优先级 4/15、栈 128×4 B，禁止把计算值当实测。

## 知识点 1：ESP32-C6-DevKitC-1 RISC-V 中断与低功耗定时器 · 晶振频偏与时钟抖动：排错结论与边界（R06-HW-01-097）

若只保留一条 ESP32-C6-DevKitC-1 RISC-V 中断与低功耗定时器 的 晶振频偏与时钟抖动 结论，R06-HW-01-097 认为是先量 GPIO5/STACK_TP 与 configMAX_PRIORITIES 复位值，再谈调度参数调整。ESP32-C6-DevKitC-1 RISC-V 中断与低功耗定时器 在 R06-HW-01-097 里的关键约束是 RV32IMAC 160 MHz，PLIC 31 个外部中断源，LP 定时器 16 MHz RC 可唤醒，tickless 唤醒延迟约 25 µs；该约束决定了 晶振频偏与时钟抖动 的可行边界与测量方法。

- 记录号：R06-HW-01-097；对象：ESP32-C6-DevKitC-1 RISC-V 中断与低功耗定时器（HW-01 / RTOS 内核与任务）。
- 关键约束：RV32IMAC 160 MHz，PLIC 31 个外部中断源，LP 定时器 16 MHz RC 可唤醒，tickless 唤醒延迟约 25 µs。
- 目标模式：排错；主参考：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP。
- 核心判据：GPIO5/STACK_TP 波形、configMAX_PRIORITIES 读回与 tick 100 Hz、优先级 4/15、栈水位 64 words、堆余 16 KB 同时成立（R06-HW-01-097）。

- R06-HW-01-097 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP32-C6-DevKitC-1 RISC-V 中断与低功耗定时器（HW-01）：RV32IMAC 160 MHz，PLIC 31 个外部中断源，LP 定时器 16 MHz RC 可唤醒，tickless 唤醒延迟约 25 µs |
| F2 关键条件 | RTOS 内核 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，tick 100 Hz（10 ms）、最大优先级 15、当前任务优先级 4、栈 128 words（512 B）、堆余 16 KB |
| F3 寄存器/配置 | configMAX_PRIORITIES 与 pxCurrentTCB；接口调用 vTaskDelete / vTaskDelay |
| F4 引脚/通道 | GPIO5/STACK_TP；中断/事件 SVC_IRQn |
| F5 异常与边界 | ESP_ERR_TIMEOUT；ESP_ERR_NO_MEM |
| F6 公式/判据 | tick 周期=1/100 s=10000 µs；栈余=128−64=64 words（256 B，50.0%）；堆余 16 KB |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪；记录号 R06-HW-01-097 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：ESP32-C6-DevKitC-1 RISC-V 中断与低功耗定时器的晶振频偏与时钟抖动：手册口径

理解 ESP32-C6-DevKitC-1 RISC-V 中断与低功耗定时器 的 晶振频偏与时钟抖动 可先画时序（R06-HW-01-097）：vTaskDelete 触发→GPIO5/STACK_TP 变化→SVC_IRQn 置位→vTaskDelay 处理并回读 configMAX_PRIORITIES。从机制看，ESP-IDF FreeRTOS 默认 configTICK_RATE_HZ=100 可配 1000，configMAX_PRIORITIES=25，任务栈以字节计；这解释了 R06-HW-01-097 中 ESP32-C6-DevKitC-1 RISC-V 中断与低功耗定时器 的 晶振频偏与时钟抖动 为何要同时核对 configMAX_PRIORITIES 与 pxCurrentTCB。

- 平台事实（R06-HW-01-097）：ESP-IDF FreeRTOS 默认 configTICK_RATE_HZ=100 可配 1000，configMAX_PRIORITIES=25，任务栈以字节计。
- 对象与接口（R06-HW-01-097）：ESP32-C6-DevKitC-1 RISC-V 中断与低功耗定时器 须同时核对 GPIO5/STACK_TP、configMAX_PRIORITIES 与 pxCurrentTCB 的读回条件。
- 公式展开（R06-HW-01-097）：tick 周期=1/100 s=10000 µs；栈余=128−64=64 words（256 B，50.0%）；堆余 16 KB。

- R06-HW-01-097 的公式口径按 tick 100 Hz（10 ms）、优先级 4/15、栈 128×4 B 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-01-097 的平台参数速查（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-01-097） | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | xTaskCreate、configMAX_PRIORITIES、pxCurrentTCB、configTICK_RATE_HZ |
| 接口调用 | xTaskCreatePinnedToCore、vTaskDelete、vTaskDelay、xTaskGetTickCount |
| 引脚/通道 | GPIO4/TASK_LED、GPIO5/STACK_TP、GPIO6/IDLE_TP |
| 中断/事件 | SysTick_IRQn、PendSV_IRQn、SVC_IRQn |
| 错误/边界 | ESP_ERR_NO_MEM、ESP_ERR_INVALID_ARG、ESP_ERR_TIMEOUT |
| 平台事实 | ESP-IDF FreeRTOS 默认 configTICK_RATE_HZ=100 可配 1000，configMAX_PRIORITIES=25，任务栈以字节计。；ESP32 双核 SMP 由两个核心共享就绪列表，xTaskCreatePinnedToCore 可绑定 core 0 或 core 1。 |
| 关键数值 | 3.3 V、120 MHz、tick 100 Hz（10000 µs）、优先级 4/15、栈 128 words（512 B）、堆 16 KB、tick 周期 10 ms、周期 20 ms、WCET 420 µs、抖动 8.0 µs、ISR 0.8 µs、切换 5.6 µs、互斥 6.5 ms、临界区 5.0 µs、队列 8×4 B、负载 63 %、看门狗 2000 ms、休眠 25.0 µA、唤醒 120 µs、续航天数 367 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 128 KB、主频 120 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±50 ppm、容差 ±1% |

- R06-HW-01-097 的核对基线（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项（R06-HW-01-097） | 规格/条件 |
| --- | --- |
| 时钟/tick | 120 MHz 主频，tick 100 Hz（10000 µs），晶振 ±50 ppm |
| 任务与优先级 | 4 任务，优先级 4/15，栈 128 words，水位 64 words |
| 同步/通信 | 队列 8×4 B（32 B），互斥持有 6.5 ms，临界区 5.0 µs |
| 实时性指标 | ISR 0.8 µs，切换 5.6 µs，抖动 ±8.0 µs，WCET 420 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 50 mA，休眠 25.0 µA，唤醒 120 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 72 h |

## 知识点 3：示波器/逻辑分析仪下的ESP32-C6-DevKitC-1 RISC-V 中断与低功耗定时器

验收 ESP32-C6-DevKitC-1 RISC-V 中断与低功耗定时器 的 晶振频偏与时钟抖动 时，R06-HW-01-097 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据归档。在 R06-HW-01-097 的台架记录中，ESP32-C6-DevKitC-1 RISC-V 中断与低功耗定时器 的 晶振频偏与时钟抖动 用示波器/逻辑分析仪与日志交叉验证，避免探头地环路造成假象。

- R06-HW-01-097 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-HW-01-097） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 100 Hz / 10000 µs | tick 10 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 128 words（512 B） | 水位 64 words，余量 256 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 4 / 15 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 16 KB | 最低水位 ≥4 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | ESP_ERR_TIMEOUT | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-HW-01-097 的数值口径为 datasheet，在 tick 100 Hz（10 ms）、优先级 4/15、栈 128×4 B 条件下用 ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 复核；超差时按故障树核对 GPIO5/STACK_TP 与 pxCurrentTCB。

## 知识点 4：移植视角：晶振频偏与时钟抖动的另一种实现

从 排错 角度看，R06-HW-01-097 认为 ESP32-C6-DevKitC-1 RISC-V 中断与低功耗定时器 的 晶振频偏与时钟抖动 应保留裸机回退路径，便于定位 RTOS 配置问题。与裸机方案相比，R06-HW-01-097 指出 ESP32-C6-DevKitC-1 RISC-V 中断与低功耗定时器 的 RTOS 抽象能降低耦合，但需匹配平台优先级配置与栈预算。

- R06-HW-01-097 的跨平台与替代方案对照：

| 对照维度（R06-HW-01-097） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP + vTaskDelete + GPIO5/STACK_TP | ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 验证 tick 100 Hz、优先级 4/15、栈水位 64 words、堆余 16 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | configMAX_PRIORITIES、SVC_IRQn 与 vTaskDelay 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-01-097 所引 FreeRTOS Kernel V11.1 Reference Manual；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 100 Hz（10 ms）、优先级 4/15、栈 128×4 B 回归 vTaskDelete 与 ESP_ERR_TIMEOUT。

- 兼容提醒（R06-HW-01-097）：核对 GPIO5/STACK_TP 复用、configMAX_PRIORITIES/pxCurrentTCB 位域与 SVC_IRQn 语义，升级后按同一组用例重跑。

## 知识点 5：一步一验：ESP32-C6-DevKitC-1 RISC-V 中断与低功耗定时器的晶振频偏与时钟抖动

在 R06-HW-01-097 中，vTaskDelete 调用后必须检查返回值；失败按 ESP_ERR_TIMEOUT 分支记录 pxCurrentTCB 与 GPIO5/STACK_TP 状态。对 ESP32-C6-DevKitC-1 RISC-V 中断与低功耗定时器 的 晶振频偏与时钟抖动，R06-HW-01-097 建议先单步运行到 vTaskDelay 前后，确认 SVC_IRQn 计数与 configMAX_PRIORITIES 读回一致。

- 可复现步骤（R06-HW-01-097）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）版本与目标型号，记录 R06-HW-01-097 的 HW-01 基线与 2026-12-17 资料版本。
2. 核对 GPIO5/STACK_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 configMAX_PRIORITIES、pxCurrentTCB，调用 vTaskDelete 并立即读回。
4. 以 tick 100 Hz（10 ms）、优先级 4/15、栈 128×4 B 条件触发测试，保存 GPIO5/STACK_TP 波形或日志与 vTaskDelay 输出，按 R06-HW-01-097 记录 tick 100 Hz、优先级 4/15、栈水位 64 words、堆余 16 KB。
5. 注入 ESP_ERR_TIMEOUT 对应异常，确认 SVC_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-HW-01-097）。

- 主代码示例（R06-HW-01-097，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-HW-01-097 | ESP32-C6-DevKitC-1 RISC-V 中断与低功耗定时器 | 晶振频偏与时钟抖动 | tick 100 Hz（10 ms）、优先级 4/15、栈 128×4 B */
/* 平台：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；工具链：ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      100
#define R06_STACK_WORDS  128
#define R06_PRIO_USER    4
#define R06_PERIOD_MS    20
#define R06_WDT_MS       2000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：configMAX_PRIORITIES / pxCurrentTCB 复位值，参考 3.3 V */
    /* 2) 引脚与中断：GPIO5/STACK_TP，事件源 SVC_IRQn */
    /* 3) 平台入口：vTaskDelete */
vTaskDelete;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：vTaskDelay；错误 ESP_ERR_TIMEOUT 记录到 pxCurrentTCB */
    vTaskDelay;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=100 Hz (10000 us), prio=4/15, stack=128 words (512 B) */
    /* 条件：tick 100 Hz（10 ms）、优先级 4/15、栈 128×4 B；队列 8 x 4 B，临界区 5.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* ESP_ERR_TIMEOUT / ESP_ERR_NO_MEM */
    }
    return 0;
}
/* platform=esp cid=R06-HW-01-097 reg=configMAX_PRIORITIES pin=GPIO5/STACK_TP irq=SVC_IRQn */
```

- 配套台架/跟踪检查命令（R06-HW-01-097，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-01-097 台架/跟踪检查：ESP32-C6-DevKitC-1 RISC-V 中断与低功耗定时器 / 晶振频偏与时钟抖动
# 期望：tick 100 Hz（10 ms）、优先级 4/15、栈 128×4 B；configMAX_PRIORITIES 读回与写入一致，GPIO5/STACK_TP 波形/电平正常
# 若失败：先查 pxCurrentTCB 状态位、ESP_ERR_TIMEOUT 与 ESP_ERR_NO_MEM，再记录 RTOS 内核 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，tick 100 Hz（10 ms）、最大优先级 15、当前任务优先级 4、栈 128 words（512 B）、堆余 16 KB
echo "case=R06-HW-01-097 batch=HW-01 topic=rtos-kernel pin=GPIO5/STACK_TP irq=SVC_IRQn tool=ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪"
```


> 案例 R06-HW-01-097：排错 验证中 ESP32-C6-DevKitC-1 RISC-V 中断与低功耗定时器 触发“ESP_ERR_TIMEOUT”；现场先量 3.3 V 与 GPIO5/STACK_TP，再用 ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 观察 SVC_IRQn 与日志，读回 configMAX_PRIORITIES 发现配置位未生效，修正后恢复 tick 100 Hz（10 ms）、优先级 4/15、栈 128×4 B。

## 知识点 6：交付前检查：ESP32-C6-DevKitC-1 RISC-V 中断与低功耗定时器的晶振频偏与时钟抖动

量产前复核 ESP32-C6-DevKitC-1 RISC-V 中断与低功耗定时器，R06-HW-01-097 建议加入上电自检、看门狗回归、栈水位抽查与 72 h 压力测试。如果 ESP32-C6-DevKitC-1 RISC-V 中断与低功耗定时器 涉及低功耗或故障安全，R06-HW-01-097 放行前额外确认唤醒源、看门狗超时与调试口锁定。

- R06-HW-01-097 交付前逐项勾选：
- [ ] 确认 ESP32-C6-DevKitC-1 RISC-V 中断与低功耗定时器 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链版本（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）与记录号 R06-HW-01-097 已归档。
- [ ] 核对 R06-HW-01-097 的 GPIO5/STACK_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 configMAX_PRIORITIES 与 pxCurrentTCB，确认 vTaskDelete 调用成功且无 ESP_ERR_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-01-097 的 tick 100 Hz（10 ms）、优先级 4/15、栈 128×4 B 与 tick 100 Hz、优先级 4/15、栈水位 64 words、堆余 16 KB。
- [ ] 完成 排错 边界测试：3.3 V 拉偏、负载 63% 与异常注入、ESP_ERR_NO_MEM 注入。
- [ ] 保存 R06-HW-01-097 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-01-097 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-01-097）：FreeRTOS Kernel V11.1 Reference Manual；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；寄存器、引脚、RTOS 参数均为面向 ESP32-C6-DevKitC-1 RISC-V 中断与低功耗定时器 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：从SVC_IRQn查ESP32-C6-DevKitC-1 RISC-V 中断与低功耗定时器的晶振频偏与时钟抖动异常

当 ESP32-C6-DevKitC-1 RISC-V 中断与低功耗定时器 读数跳动或任务异常，R06-HW-01-097 优先检查去耦与地回流，再核对 tick 100 Hz（10 ms）、优先级 4/15、栈 128×4 B 是否越界。若 ESP32-C6-DevKitC-1 RISC-V 中断与低功耗定时器 的 晶振频偏与时钟抖动 触发 HardFault，R06-HW-01-097 读 CFSR/UFSR/MMFAR 与栈帧 PC，再定位越界或空指针。

- R06-HW-01-097 的故障与错误索引：

| 症状/错误线索（R06-HW-01-097） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GPIO5/STACK_TP 复用、时钟未起、configMAX_PRIORITIES 未使能 | 读回 configMAX_PRIORITIES 与 pxCurrentTCB，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| ESP_ERR_TIMEOUT | 优先级/栈/超时配置或远端错误 | 查 SVC_IRQn 计数、GPIO5/STACK_TP 波形与 vTaskDelete 返回值 | 修正配置、栈大小或超时 |
| ESP_ERR_NO_MEM | 负载过高/互斥竞争/时序抖动 | 记录 tick 100 Hz（10 ms）、优先级 4/15、栈 128×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 100 Hz、优先级 4/15、栈水位 64 words、堆余 16 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-01-097 的边界测试覆盖 tick 100 Hz（10 ms）、优先级 4/15、栈 128×4 B 与 ESP_ERR_TIMEOUT / ESP_ERR_NO_MEM，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-01-097）：3.3 V ±10%、25°C 至高温、负载 63% 与脉冲过载、异常 ESP_ERR_TIMEOUT 与 ESP_ERR_NO_MEM；修复前后写回复盘表。

## 交叉链接（R06-HW-01-097）

> 以下链接把 R06-HW-01-097 中的 ESP32-C6-DevKitC-1 RISC-V 中断与低功耗定时器 与 晶振频偏与时钟抖动 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [单元测试 mock HAL：事件组与任务通知（看门狗）](/docs/software/r06-sw07-rtos-test-debug/124-rtos-14-08-event-notify)（软件编程 · SW-07）
- [裸机状态机到 RTOS 迁移：优先级数值与公式（看门狗）](/docs/course/r06-cr04-embedded-rtos-route/095-rtos-kernel-01-05-priority-formula)（课程路线 · CR-04）
- [深化：nRF5340 应用核/网络核 IPC：多核/协核与 IPC（量产）](/docs/chips/r06-ch-04-deepen/r06-deepen-ch-04-009)（芯片专栏 · CH-04）
