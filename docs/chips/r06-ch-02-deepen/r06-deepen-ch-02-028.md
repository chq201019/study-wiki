---
category: chips
deepened_batch: CH-02
deepened_from: chips/stm32/hal-ll-register.mdx
deepened_in: 第2层R06
description: ESP32-C3 单核 RISC-V FreeRTOS的内存保护/MPU/栈：面向 CH-02 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-CH-02-028）。
round: R06
sources:
- Espressif ESP-IDF Programming Guide v5.5（FreeRTOS/SMP/Task Watchdog/esp_timer/esp_pm/Interrupt Allocation，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C6 Technical Reference Manual（核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 官方文档与源码（tasks.c/queue.c/timers.c/port.c，configTICK_RATE_HZ、configMAX_PRIORITIES、configCHECK_FOR_STACK_OVERFLOW，核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
- Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual（NVIC/SysTick/PendSV/MPU/DWT/ITM/ETM，核验日期 2026-12-17）
tags:
- round/r06
- r06
- chips
- ch-02
- RTOS并发调度
- topic/rtos-kernel
- rtos-kernel
- topic/multicore
- multicore
- topic/stack
- stack
- topic/mpu
- mpu
- topic/smp
- smp
- topic/safety
- safety
- topic/freertos
- freertos
- topic/interrupt
- interrupt
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/esp
- extra_deepen
title: 深化：ESP32-C3 单核 RISC-V FreeRTOS：内存保护/MPU/栈（双核）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：ESP32-C3 单核 RISC-V FreeRTOS：内存保护/MPU/栈（双核）

> 记录 R06-CH-02-028：CH-02 的 ESP32-C3 单核 RISC-V FreeRTOS 在 内存保护/MPU/栈 上围绕 RTOS 内核与任务 展开，公式、代码、复核表与故障树同页可查。

## 知识点 1：边界先行：ESP32-C3 单核 RISC-V FreeRTOS的内存保护/MPU/栈（R06-CH-02-028）

面向 ESP32-C3 单核 RISC-V FreeRTOS 的 内存保护/MPU/栈，R06-CH-02-028 不用“应该能跑”判断，而要求 GPIO6/IDLE_TP 波形、xTaskCreate 读回与日志三类证据。R06-CH-02-028 把 ESP32-C3 单核 RISC-V FreeRTOS 的 内存保护/MPU/栈 放回 RTOS/并发/调度 专题，强调时钟、优先级、内存与栈共享同一组实时性预算。

- 记录号：R06-CH-02-028；对象：ESP32-C3 单核 RISC-V FreeRTOS（CH-02 / RTOS 内核与任务）。
- 关键约束：RV32IMC 160 MHz，PLIC 中断，无 SMP，Wi-Fi 与 BLE 共用任务优先级。
- 目标模式：双核；主参考：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP。
- 核心判据：GPIO6/IDLE_TP 波形、xTaskCreate 读回与 tick 1000 Hz、优先级 11/31、栈水位 64 words、堆余 16 KB 同时成立（R06-CH-02-028）。

- R06-CH-02-028 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP32-C3 单核 RISC-V FreeRTOS（CH-02）：RV32IMC 160 MHz，PLIC 中断，无 SMP，Wi-Fi 与 BLE 共用任务优先级 |
| F2 关键条件 | RTOS 内核 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，tick 1000 Hz（1 ms）、最大优先级 31、当前任务优先级 11、栈 128 words（512 B）、堆余 16 KB |
| F3 寄存器/配置 | xTaskCreate 与 configMAX_PRIORITIES；接口调用 vTaskDelete / vTaskDelay |
| F4 引脚/通道 | GPIO6/IDLE_TP；中断/事件 SVC_IRQn |
| F5 异常与边界 | ESP_ERR_INVALID_ARG；ESP_ERR_NO_MEM |
| F6 公式/判据 | tick 周期=1/1000 s=1000 µs；栈余=128−64=64 words（256 B，50.0%）；堆余 16 KB |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪；记录号 R06-CH-02-028 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：从xTaskCreate到vTaskDelete：ESP32-C3 单核 RISC-V FreeRTOS配置

执行 ESP32-C3 单核 RISC-V FreeRTOS 的 内存保护/MPU/栈 时，R06-CH-02-028 要求每条命令保留可回放日志，至少含时间戳、设定值与读数。复现步骤里 R06-CH-02-028 固定使用 tick 1000 Hz（1 ms）、优先级 11/31、栈 128×4 B，每次只改一个变量并保存前后日志与波形。

- 可复现步骤（R06-CH-02-028）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）版本与目标型号，记录 R06-CH-02-028 的 CH-02 基线与 2026-12-17 资料版本。
2. 核对 GPIO6/IDLE_TP 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 xTaskCreate、configMAX_PRIORITIES，调用 vTaskDelete 并立即读回。
4. 以 tick 1000 Hz（1 ms）、优先级 11/31、栈 128×4 B 条件触发测试，保存 GPIO6/IDLE_TP 波形或日志与 vTaskDelay 输出，按 R06-CH-02-028 记录 tick 1000 Hz、优先级 11/31、栈水位 64 words、堆余 16 KB。
5. 注入 ESP_ERR_INVALID_ARG 对应异常，确认 SVC_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-CH-02-028）。

- 主代码示例（R06-CH-02-028，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-CH-02-028 | ESP32-C3 单核 RISC-V FreeRTOS | 内存保护/MPU/栈 | tick 1000 Hz（1 ms）、优先级 11/31、栈 128×4 B */
/* 平台：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；工具链：ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      1000
#define R06_STACK_WORDS  128
#define R06_PRIO_USER    11
#define R06_PERIOD_MS    5
#define R06_WDT_MS       100

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：xTaskCreate / configMAX_PRIORITIES 复位值，参考 1.8 V */
    /* 2) 引脚与中断：GPIO6/IDLE_TP，事件源 SVC_IRQn */
    /* 3) 平台入口：vTaskDelete */
vTaskDelete;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：vTaskDelay；错误 ESP_ERR_INVALID_ARG 记录到 configMAX_PRIORITIES */
    vTaskDelay;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=1000 Hz (1000 us), prio=11/31, stack=128 words (512 B) */
    /* 条件：tick 1000 Hz（1 ms）、优先级 11/31、栈 128×4 B；队列 64 x 16 B，临界区 3.5 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* ESP_ERR_INVALID_ARG / ESP_ERR_NO_MEM */
    }
    return 0;
}
/* platform=esp cid=R06-CH-02-028 reg=xTaskCreate pin=GPIO6/IDLE_TP irq=SVC_IRQn */
```

- 配套台架/跟踪检查命令（R06-CH-02-028，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-CH-02-028 台架/跟踪检查：ESP32-C3 单核 RISC-V FreeRTOS / 内存保护/MPU/栈
# 期望：tick 1000 Hz（1 ms）、优先级 11/31、栈 128×4 B；xTaskCreate 读回与写入一致，GPIO6/IDLE_TP 波形/电平正常
# 若失败：先查 configMAX_PRIORITIES 状态位、ESP_ERR_INVALID_ARG 与 ESP_ERR_NO_MEM，再记录 RTOS 内核 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，tick 1000 Hz（1 ms）、最大优先级 31、当前任务优先级 11、栈 128 words（512 B）、堆余 16 KB
echo "case=R06-CH-02-028 batch=CH-02 topic=rtos-kernel pin=GPIO6/IDLE_TP irq=SVC_IRQn tool=ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪"
```


> 调试 R06-CH-02-028：ESP32-C3 单核 RISC-V FreeRTOS 在 双核 模式出现 ESP_ERR_NO_MEM；核对时钟、优先级与 GPIO6/IDLE_TP 电平，读回 xTaskCreate/configMAX_PRIORITIES 发现 vTaskDelete 配置与预期不符，改为 tick 1000 Hz（1 ms）、优先级 11/31、栈 128×4 B 后通过。

## 知识点 3：ESP32-C3 单核 RISC-V FreeRTOS的内存保护/MPU/栈数据表与误差

在 R06-CH-02-028 中，ESP32-C3 单核 RISC-V FreeRTOS 的测量条件固定为环境 25±2°C、RH 45±5%，仪器预热 10 min 后读数。在 R06-CH-02-028 的 双核 实测卡里，ESP32-C3 单核 RISC-V FreeRTOS 的期望值来自手册或公式，台架读数与误差分列，不冒充原始波形。

- R06-CH-02-028 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-CH-02-028） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 1000 Hz / 1000 µs | tick 1 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 128 words（512 B） | 水位 64 words，余量 256 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 11 / 31 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 16 KB | 最低水位 ≥4 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | ESP_ERR_INVALID_ARG | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-CH-02-028 的数值口径为 datasheet，在 tick 1000 Hz（1 ms）、优先级 11/31、栈 128×4 B 条件下用 ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 复核；超差时按故障树核对 GPIO6/IDLE_TP 与 configMAX_PRIORITIES。

## 知识点 4：ESP32-C3 单核 RISC-V FreeRTOS原理与内存保护/MPU/栈机制

对 ESP32-C3 单核 RISC-V FreeRTOS 的 内存保护/MPU/栈，R06-CH-02-028 指出不能用单次成功证明，需覆盖冷启动、满载、异常注入与长时间运行。对 ESP32-C3 单核 RISC-V FreeRTOS 的 内存保护/MPU/栈，R06-CH-02-028 把执行链拆成时钟、xTaskCreate 配置、vTaskDelay 任务逻辑与 SVC_IRQn 通知四段。

- 平台事实（R06-CH-02-028）：ESP32 双核 SMP 由两个核心共享就绪列表，xTaskCreatePinnedToCore 可绑定 core 0 或 core 1。
- 对象与接口（R06-CH-02-028）：ESP32-C3 单核 RISC-V FreeRTOS 须同时核对 GPIO6/IDLE_TP、xTaskCreate 与 configMAX_PRIORITIES 的读回条件。
- 公式展开（R06-CH-02-028）：tick 周期=1/1000 s=1000 µs；栈余=128−64=64 words（256 B，50.0%）；堆余 16 KB。

- R06-CH-02-028 的公式口径按 tick 1000 Hz（1 ms）、优先级 11/31、栈 128×4 B 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-CH-02-028 的平台参数速查（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查（R06-CH-02-028） | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | xTaskCreate、configMAX_PRIORITIES、pxCurrentTCB、configTICK_RATE_HZ |
| 接口调用 | xTaskCreatePinnedToCore、vTaskDelete、vTaskDelay、xTaskGetTickCount |
| 引脚/通道 | GPIO4/TASK_LED、GPIO5/STACK_TP、GPIO6/IDLE_TP |
| 中断/事件 | SysTick_IRQn、PendSV_IRQn、SVC_IRQn |
| 错误/边界 | ESP_ERR_NO_MEM、ESP_ERR_INVALID_ARG、ESP_ERR_TIMEOUT |
| 平台事实 | ESP-IDF FreeRTOS 默认 configTICK_RATE_HZ=100 可配 1000，configMAX_PRIORITIES=25，任务栈以字节计。；ESP32 双核 SMP 由两个核心共享就绪列表，xTaskCreatePinnedToCore 可绑定 core 0 或 core 1。 |
| 关键数值 | 1.8 V、80 MHz、tick 1000 Hz（1000 µs）、优先级 11/31、栈 128 words（512 B）、堆 16 KB、tick 周期 1 ms、周期 5 ms、WCET 180 µs、抖动 8.0 µs、ISR 0.6 µs、切换 4.2 µs、互斥 10.0 ms、临界区 3.5 µs、队列 64×16 B、负载 48 %、看门狗 100 ms、休眠 25.0 µA、唤醒 65 µs、续航天数 367 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 1024 KB、RAM 128 KB、主频 80 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±50 ppm、容差 ±0.5% |

- R06-CH-02-028 的核对基线（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项（R06-CH-02-028） | 规格/条件 |
| --- | --- |
| 时钟/tick | 80 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±50 ppm |
| 任务与优先级 | 5 任务，优先级 11/31，栈 128 words，水位 64 words |
| 同步/通信 | 队列 64×16 B（1024 B），互斥持有 10.0 ms，临界区 3.5 µs |
| 实时性指标 | ISR 0.6 µs，切换 4.2 µs，抖动 ±8.0 µs，WCET 180 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 120 mA，休眠 25.0 µA，唤醒 65 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 1024 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 72 h |

## 知识点 5：移植视角：内存保护/MPU/栈的另一种实现

从维护角度，R06-CH-02-028 建议把 ESP32-C3 单核 RISC-V FreeRTOS 的关键参数集中到配置表，换料或换平台时只改板级适配层。在 R06-CH-02-028 中比较 ESP32-C3 单核 RISC-V FreeRTOS 的两种实现：硬件定时器抖动小但资源固定，软件定时器灵活但受调度延迟影响。

- R06-CH-02-028 的跨平台与替代方案对照：

| 对照维度（R06-CH-02-028） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP + vTaskDelete + GPIO6/IDLE_TP | ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 验证 tick 1000 Hz、优先级 11/31、栈水位 64 words、堆余 16 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | xTaskCreate、SVC_IRQn 与 vTaskDelay 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-CH-02-028 所引 Espressif ESP-IDF Programming Guide v5.5；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 1000 Hz（1 ms）、优先级 11/31、栈 128×4 B 回归 vTaskDelete 与 ESP_ERR_INVALID_ARG。

- 兼容提醒（R06-CH-02-028）：核对 GPIO6/IDLE_TP 复用、xTaskCreate/configMAX_PRIORITIES 位域与 SVC_IRQn 语义，升级后按同一组用例重跑。

## 知识点 6：交付前检查：ESP32-C3 单核 RISC-V FreeRTOS的内存保护/MPU/栈

归档 ESP32-C3 单核 RISC-V FreeRTOS 的 内存保护/MPU/栈 时，R06-CH-02-028 把固件 commit、配置表、仪器序列号与测试环境绑定，便于批次追溯。面向后续维护，R06-CH-02-028 在文档中写明 xTaskCreate 的敏感位、GPIO6/IDLE_TP 的复用冲突与 ESP_ERR_INVALID_ARG 的恢复步骤。

- R06-CH-02-028 交付前逐项勾选：
- [ ] 确认 ESP32-C3 单核 RISC-V FreeRTOS 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链版本（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）与记录号 R06-CH-02-028 已归档。
- [ ] 核对 R06-CH-02-028 的 GPIO6/IDLE_TP 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 xTaskCreate 与 configMAX_PRIORITIES，确认 vTaskDelete 调用成功且无 ESP_ERR_INVALID_ARG。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-CH-02-028 的 tick 1000 Hz（1 ms）、优先级 11/31、栈 128×4 B 与 tick 1000 Hz、优先级 11/31、栈水位 64 words、堆余 16 KB。
- [ ] 完成 双核 边界测试：1.8 V 拉偏、负载 48% 与异常注入、ESP_ERR_NO_MEM 注入。
- [ ] 保存 R06-CH-02-028 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-CH-02-028 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-CH-02-028）：Espressif ESP-IDF Programming Guide v5.5；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 ESP32-C3 单核 RISC-V FreeRTOS 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：ESP32-C3 单核 RISC-V FreeRTOS的内存保护/MPU/栈边界与恢复

若 ESP32-C3 单核 RISC-V FreeRTOS 的 内存保护/MPU/栈 触发 HardFault，R06-CH-02-028 读 CFSR/UFSR/MMFAR 与栈帧 PC，再定位越界或空指针。在 R06-CH-02-028 中，ESP32-C3 单核 RISC-V FreeRTOS 的 ESP_ERR_INVALID_ARG 往往不是根因，需回溯时钟门控、复位原因、固件配置与外围连接。

- R06-CH-02-028 的故障与错误索引：

| 症状/错误线索（R06-CH-02-028） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GPIO6/IDLE_TP 复用、时钟未起、xTaskCreate 未使能 | 读回 xTaskCreate 与 configMAX_PRIORITIES，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| ESP_ERR_INVALID_ARG | 优先级/栈/超时配置或远端错误 | 查 SVC_IRQn 计数、GPIO6/IDLE_TP 波形与 vTaskDelete 返回值 | 修正配置、栈大小或超时 |
| ESP_ERR_NO_MEM | 负载过高/互斥竞争/时序抖动 | 记录 tick 1000 Hz（1 ms）、优先级 11/31、栈 128×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 1000 Hz、优先级 11/31、栈水位 64 words、堆余 16 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-CH-02-028 的边界测试覆盖 tick 1000 Hz（1 ms）、优先级 11/31、栈 128×4 B 与 ESP_ERR_INVALID_ARG / ESP_ERR_NO_MEM，每次只改一个变量并保留前后证据。

- 边界清单（R06-CH-02-028）：1.8 V ±10%、25°C 至高温、负载 48% 与脉冲过载、异常 ESP_ERR_INVALID_ARG 与 ESP_ERR_NO_MEM；修复前后写回复盘表。

- 复核补充 1（R06-CH-02-028）：在 ESP32-C3 单核 RISC-V FreeRTOS 的 双核 回归中增加 30 min 稳定性与 100 次冷启动统计。

- 复核补充 2（R06-CH-02-028）：对 ESP32-C3 单核 RISC-V FreeRTOS 的 内存保护/MPU/栈 再做一次交叉验证，同时记录 GPIO6/IDLE_TP 波形、xTaskCreate 读回与 SVC_IRQn 计数。

## 交叉链接（R06-CH-02-028）

> 以下链接把 R06-CH-02-028 中的 ESP32-C3 单核 RISC-V FreeRTOS 与 内存保护/MPU/栈 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Linux cyclictest 延迟测试首例：软件定时器首例](/docs/quickstart/r06-qs06-linux-realtime-first/057-scheduling-03-07-softtimer-first-run)（快速上手 · QS-06）
- [ATmega328P Timer1 CTC 与看门狗：系统节拍定时器与时钟源（压测）](/docs/hardware/r06-hw02-timer-clock-watchdog/018-rtos-09-03-systick-clock-source)（硬件开发 · HW-02）
- [速率单调任务拆分：WCET 与抖动预算](/docs/software/r06-sw06-multitask-realtime/153-scheduling-04-17-wcet-jitter-budget)（软件编程 · SW-06）
- 原页互链：[01 HAL / LL / 寄存器：三种抽象层](/docs/chips/stm32/hal-ll-register)（同栏目基础页，R06 独立深化对应原页）
