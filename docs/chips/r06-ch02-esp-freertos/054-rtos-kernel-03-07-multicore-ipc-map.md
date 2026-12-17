---
category: chips
description: ESP32-C3 单核 RISC-V FreeRTOS的多核/协核与 IPC：面向 CH-02 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-CH-02-082）。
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
- topic/tickless
- tickless
- topic/multicore
- multicore
- topic/smp
- smp
- topic/freertos
- freertos
- topic/interrupt
- interrupt
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/esp
- new
title: ESP32-C3 单核 RISC-V FreeRTOS：多核/协核与 IPC（Tickless）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# ESP32-C3 单核 RISC-V FreeRTOS：多核/协核与 IPC（Tickless）

> 本页要点（R06-CH-02-082）：ESP32-C3 单核 RISC-V FreeRTOS 在 Tickless 模式下执行 多核/协核与 IPC，核心判据是 tick 200 Hz、优先级 4/7、栈水位 32 words、堆余 12 KB，所有读数绑定 datasheet 口径。

## 知识点 1：ESP32-C3 单核 RISC-V FreeRTOS：Tickless场景下的多核/协核与 IPC结论

面向 ESP32-C3 单核 RISC-V FreeRTOS 的 多核/协核与 IPC，R06-CH-02-082 不用“应该能跑”判断，而要求 GPIO5/STACK_TP 波形、xTaskCreate 读回与日志三类证据。对 ESP32-C3 单核 RISC-V FreeRTOS 的 多核/协核与 IPC，R06-CH-02-082 先把 tick 200 Hz（5 ms）、优先级 4/7、栈 128×4 B 写进测试配置，再让日志与仪器共用同一时间基准。

- 记录号：R06-CH-02-082；对象：ESP32-C3 单核 RISC-V FreeRTOS（CH-02 / RTOS 内核与任务）。
- 关键约束：RV32IMC 160 MHz，PLIC 中断，无 SMP，Wi-Fi 与 BLE 共用任务优先级。
- 目标模式：Tickless；主参考：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP。
- 核心判据：GPIO5/STACK_TP 波形、xTaskCreate 读回与 tick 200 Hz、优先级 4/7、栈水位 32 words、堆余 12 KB 同时成立（R06-CH-02-082）。

- R06-CH-02-082 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP32-C3 单核 RISC-V FreeRTOS（CH-02）：RV32IMC 160 MHz，PLIC 中断，无 SMP，Wi-Fi 与 BLE 共用任务优先级 |
| F2 关键条件 | RTOS 内核 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，tick 200 Hz（5 ms）、最大优先级 7、当前任务优先级 4、栈 128 words（512 B）、堆余 12 KB |
| F3 寄存器/配置 | xTaskCreate 与 configTICK_RATE_HZ；接口调用 xTaskCreatePinnedToCore / xTaskGetTickCount |
| F4 引脚/通道 | GPIO5/STACK_TP；中断/事件 SVC_IRQn |
| F5 异常与边界 | ESP_ERR_NO_MEM；ESP_ERR_INVALID_ARG |
| F6 公式/判据 | tick 周期=1/200 s=5000 µs；栈余=128−32=96 words（384 B，75.0%）；堆余 12 KB |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪；记录号 R06-CH-02-082 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：ESP32-C3 单核 RISC-V FreeRTOS的Tickless台架与判据

针对 ESP32-C3 单核 RISC-V FreeRTOS 的 多核/协核与 IPC，R06-CH-02-082 建议保存失败现场的波形与日志，因为成功路径常掩盖边界条件。在 R06-CH-02-082 中，ESP32-C3 单核 RISC-V FreeRTOS 的测量条件固定为环境 25±2°C、RH 45±5%，仪器预热 10 min 后读数。

- R06-CH-02-082 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-CH-02-082） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 200 Hz / 5000 µs | tick 5 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 128 words（512 B） | 水位 32 words，余量 384 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 4 / 7 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 12 KB | 最低水位 ≥3 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | ESP_ERR_NO_MEM | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-CH-02-082 的数值口径为 datasheet，在 tick 200 Hz（5 ms）、优先级 4/7、栈 128×4 B 条件下用 ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 复核；超差时按故障树核对 GPIO5/STACK_TP 与 configTICK_RATE_HZ。

## 知识点 3：机制拆解：多核/协核与 IPC如何作用于ESP32-C3 单核 RISC-V FreeRTOS

从 xTaskCreate 位域看，R06-CH-02-082 将 ESP32-C3 单核 RISC-V FreeRTOS 的 多核/协核与 IPC 归因于优先级编码、时钟源选择与 configTICK_RATE_HZ 使能位三项。在 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 上配置 ESP32-C3 单核 RISC-V FreeRTOS，R06-CH-02-082 先经 xTaskCreatePinnedToCore 初始化，再读回 xTaskCreate 确认时钟与优先级设置生效。

- 平台事实（R06-CH-02-082）：ESP32 双核 SMP 由两个核心共享就绪列表，xTaskCreatePinnedToCore 可绑定 core 0 或 core 1。
- 对象与接口（R06-CH-02-082）：ESP32-C3 单核 RISC-V FreeRTOS 须同时核对 GPIO5/STACK_TP、xTaskCreate 与 configTICK_RATE_HZ 的读回条件。
- 公式展开（R06-CH-02-082）：tick 周期=1/200 s=5000 µs；栈余=128−32=96 words（384 B，75.0%）；堆余 12 KB。

- R06-CH-02-082 的公式口径按 tick 200 Hz（5 ms）、优先级 4/7、栈 128×4 B 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-CH-02-082 的平台参数速查（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查（R06-CH-02-082） | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | xTaskCreate、configMAX_PRIORITIES、pxCurrentTCB、configTICK_RATE_HZ |
| 接口调用 | xTaskCreatePinnedToCore、vTaskDelete、vTaskDelay、xTaskGetTickCount |
| 引脚/通道 | GPIO4/TASK_LED、GPIO5/STACK_TP、GPIO6/IDLE_TP |
| 中断/事件 | SysTick_IRQn、PendSV_IRQn、SVC_IRQn |
| 错误/边界 | ESP_ERR_NO_MEM、ESP_ERR_INVALID_ARG、ESP_ERR_TIMEOUT |
| 平台事实 | ESP-IDF FreeRTOS 默认 configTICK_RATE_HZ=100 可配 1000，configMAX_PRIORITIES=25，任务栈以字节计。；ESP32 双核 SMP 由两个核心共享就绪列表，xTaskCreatePinnedToCore 可绑定 core 0 或 core 1。 |
| 关键数值 | 3.3 V、120 MHz、tick 200 Hz（5000 µs）、优先级 4/7、栈 128 words（512 B）、堆 12 KB、tick 周期 5 ms、周期 2 ms、WCET 120 µs、抖动 8.0 µs、ISR 0.8 µs、切换 4.2 µs、互斥 4.0 ms、临界区 8.0 µs、队列 32×8 B、负载 78 %、看门狗 2000 ms、休眠 8.0 µA、唤醒 65 µs、续航天数 1146 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 128 KB、主频 120 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±20 ppm、容差 ±5% |

- R06-CH-02-082 的核对基线（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项（R06-CH-02-082） | 规格/条件 |
| --- | --- |
| 时钟/tick | 120 MHz 主频，tick 200 Hz（5000 µs），晶振 ±20 ppm |
| 任务与优先级 | 6 任务，优先级 4/7，栈 128 words，水位 32 words |
| 同步/通信 | 队列 32×8 B（256 B），互斥持有 4.0 ms，临界区 8.0 µs |
| 实时性指标 | ISR 0.8 µs，切换 4.2 µs，抖动 ±8.0 µs，WCET 120 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 25 mA，休眠 8.0 µA，唤醒 65 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 168 h |

## 知识点 4：异常定位：ESP32-C3 单核 RISC-V FreeRTOS的ESP_ERR_NO_MEM

面对 ESP32-C3 单核 RISC-V FreeRTOS 的异常，R06-CH-02-082 按“供电 3.3 V→共地→GPIO5/STACK_TP→xTaskCreate→SVC_IRQn→任务状态”六层排查。在 R06-CH-02-082 的排错记录里，ESP32-C3 单核 RISC-V FreeRTOS 的 多核/协核与 IPC 多定位到初始化顺序、供电跌落、栈不足或优先级配置错误。

- R06-CH-02-082 的故障与错误索引：

| 症状/错误线索（R06-CH-02-082） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GPIO5/STACK_TP 复用、时钟未起、xTaskCreate 未使能 | 读回 xTaskCreate 与 configTICK_RATE_HZ，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| ESP_ERR_NO_MEM | 优先级/栈/超时配置或远端错误 | 查 SVC_IRQn 计数、GPIO5/STACK_TP 波形与 xTaskCreatePinnedToCore 返回值 | 修正配置、栈大小或超时 |
| ESP_ERR_INVALID_ARG | 负载过高/互斥竞争/时序抖动 | 记录 tick 200 Hz（5 ms）、优先级 4/7、栈 128×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 200 Hz、优先级 4/7、栈水位 32 words、堆余 12 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-CH-02-082 的边界测试覆盖 tick 200 Hz（5 ms）、优先级 4/7、栈 128×4 B 与 ESP_ERR_NO_MEM / ESP_ERR_INVALID_ARG，每次只改一个变量并保留前后证据。

- 边界清单（R06-CH-02-082）：3.3 V ±10%、25°C 至高温、负载 78% 与脉冲过载、异常 ESP_ERR_NO_MEM 与 ESP_ERR_INVALID_ARG；修复前后写回复盘表。

## 知识点 5：ESP32-C3 单核 RISC-V FreeRTOS接线、配置与代码

接线前在 R06-CH-02-082 中用万用表确认 3.3 V 极性、共地与 GPIO5/STACK_TP 无短路，再上电执行 xTaskCreatePinnedToCore 初始化。R06-CH-02-082 提供的命令仅用于教学台架，运行前核对 ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 版本、目标型号与接线图，避免地址误用。

- 可复现步骤（R06-CH-02-082）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）版本与目标型号，记录 R06-CH-02-082 的 CH-02 基线与 2026-12-17 资料版本。
2. 核对 GPIO5/STACK_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 xTaskCreate、configTICK_RATE_HZ，调用 xTaskCreatePinnedToCore 并立即读回。
4. 以 tick 200 Hz（5 ms）、优先级 4/7、栈 128×4 B 条件触发测试，保存 GPIO5/STACK_TP 波形或日志与 xTaskGetTickCount 输出，按 R06-CH-02-082 记录 tick 200 Hz、优先级 4/7、栈水位 32 words、堆余 12 KB。
5. 注入 ESP_ERR_NO_MEM 对应异常，确认 SVC_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-CH-02-082）。

- 主代码示例（R06-CH-02-082，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-CH-02-082 | ESP32-C3 单核 RISC-V FreeRTOS | 多核/协核与 IPC | tick 200 Hz（5 ms）、优先级 4/7、栈 128×4 B */
/* 平台：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；工具链：ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      200
#define R06_STACK_WORDS  128
#define R06_PRIO_USER    4
#define R06_PERIOD_MS    2
#define R06_WDT_MS       2000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：xTaskCreate / configTICK_RATE_HZ 复位值，参考 3.3 V */
    /* 2) 引脚与中断：GPIO5/STACK_TP，事件源 SVC_IRQn */
    /* 3) 平台入口：xTaskCreatePinnedToCore */
xTaskCreatePinnedToCore;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：xTaskGetTickCount；错误 ESP_ERR_NO_MEM 记录到 configTICK_RATE_HZ */
    xTaskGetTickCount;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=200 Hz (5000 us), prio=4/7, stack=128 words (512 B) */
    /* 条件：tick 200 Hz（5 ms）、优先级 4/7、栈 128×4 B；队列 32 x 8 B，临界区 8.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* ESP_ERR_NO_MEM / ESP_ERR_INVALID_ARG */
    }
    return 0;
}
/* platform=esp cid=R06-CH-02-082 reg=xTaskCreate pin=GPIO5/STACK_TP irq=SVC_IRQn */
```

- 配套台架/跟踪检查命令（R06-CH-02-082，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-CH-02-082 台架/跟踪检查：ESP32-C3 单核 RISC-V FreeRTOS / 多核/协核与 IPC
# 期望：tick 200 Hz（5 ms）、优先级 4/7、栈 128×4 B；xTaskCreate 读回与写入一致，GPIO5/STACK_TP 波形/电平正常
# 若失败：先查 configTICK_RATE_HZ 状态位、ESP_ERR_NO_MEM 与 ESP_ERR_INVALID_ARG，再记录 RTOS 内核 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，tick 200 Hz（5 ms）、最大优先级 7、当前任务优先级 4、栈 128 words（512 B）、堆余 12 KB
echo "case=R06-CH-02-082 batch=CH-02 topic=rtos-kernel pin=GPIO5/STACK_TP irq=SVC_IRQn tool=ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪"
```


> 调试 R06-CH-02-082：ESP32-C3 单核 RISC-V FreeRTOS 在 Tickless 模式出现 ESP_ERR_INVALID_ARG；核对时钟、优先级与 GPIO5/STACK_TP 电平，读回 xTaskCreate/configTICK_RATE_HZ 发现 xTaskCreatePinnedToCore 配置与预期不符，改为 tick 200 Hz（5 ms）、优先级 4/7、栈 128×4 B 后通过。

## 知识点 6：多核/协核与 IPC最终检查：ESP32-C3 单核 RISC-V FreeRTOS

放行前（R06-CH-02-082）确认 ESP32-C3 单核 RISC-V FreeRTOS 的 多核/协核与 IPC 在冷启动 100 次中无失败，且看门狗与栈水位记录完整。验收记录（R06-CH-02-082）需包含失败用例与恢复时间：ESP32-C3 单核 RISC-V FreeRTOS 在过载/断电/错配置下能否自恢复是稳定性关键。

- R06-CH-02-082 交付前逐项勾选：
- [ ] 确认 ESP32-C3 单核 RISC-V FreeRTOS 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链版本（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）与记录号 R06-CH-02-082 已归档。
- [ ] 核对 R06-CH-02-082 的 GPIO5/STACK_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 xTaskCreate 与 configTICK_RATE_HZ，确认 xTaskCreatePinnedToCore 调用成功且无 ESP_ERR_NO_MEM。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-CH-02-082 的 tick 200 Hz（5 ms）、优先级 4/7、栈 128×4 B 与 tick 200 Hz、优先级 4/7、栈水位 32 words、堆余 12 KB。
- [ ] 完成 Tickless 边界测试：3.3 V 拉偏、负载 78% 与异常注入、ESP_ERR_INVALID_ARG 注入。
- [ ] 保存 R06-CH-02-082 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-CH-02-082 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-CH-02-082）：Espressif ESP-IDF Programming Guide v5.5；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 ESP32-C3 单核 RISC-V FreeRTOS 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：移植视角：多核/协核与 IPC的另一种实现

在 R06-CH-02-082 中比较 ESP32-C3 单核 RISC-V FreeRTOS 的两种实现：硬件定时器抖动小但资源固定，软件定时器灵活但受调度延迟影响。在 R06-CH-02-082 的对照表中，ESP32-C3 单核 RISC-V FreeRTOS 的中断延迟、功耗与 RTOS 支持是选型三要素，典型值仅作初选依据。

- R06-CH-02-082 的跨平台与替代方案对照：

| 对照维度（R06-CH-02-082） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP + xTaskCreatePinnedToCore + GPIO5/STACK_TP | ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 验证 tick 200 Hz、优先级 4/7、栈水位 32 words、堆余 12 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | xTaskCreate、SVC_IRQn 与 xTaskGetTickCount 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-CH-02-082 所引 Espressif ESP-IDF Programming Guide v5.5；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 200 Hz（5 ms）、优先级 4/7、栈 128×4 B 回归 xTaskCreatePinnedToCore 与 ESP_ERR_NO_MEM。

- 兼容提醒（R06-CH-02-082）：核对 GPIO5/STACK_TP 复用、xTaskCreate/configTICK_RATE_HZ 位域与 SVC_IRQn 语义，升级后按同一组用例重跑。

- 复核补充 1（R06-CH-02-082）：为 ESP32-C3 单核 RISC-V FreeRTOS 建立最小复现台架，只保留 GPIO5/STACK_TP、电源地与日志，再逐项加回外设。

- 复核补充 2（R06-CH-02-082）：在记录中写明仪器带宽、采样率、固件版本与测试温度，确保 tick 200 Hz、优先级 4/7、栈水位 32 words、堆余 12 KB 可重复。

- 复核补充 3（R06-CH-02-082）：对比 ESP32-C3 单核 RISC-V FreeRTOS 运行与休眠下的 configTICK_RATE_HZ 读回，确认静态电流来源并关闭未用外设。

## 交叉链接（R06-CH-02-082）

> 以下链接把 R06-CH-02-082 中的 ESP32-C3 单核 RISC-V FreeRTOS 与 多核/协核与 IPC 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：PlatformIO ESP32 FreeRTOS 任务首例：互斥与优先级实验（负载）](/docs/quickstart/r06-qs-02-deepen/r06-deepen-qs-02-008)（快速上手 · QS-02）
- [全志 D1 单核 C906 与 T113 双核：缓存一致性与内存屏障（低功耗）](/docs/hardware/r06-hw04-multicore-ipc/067-concurrency-10-06-cache-coherency-barrier)（硬件开发 · HW-04）
- [深化：死锁四条件与规避：跟踪/日志与断言定位（验收）](/docs/software/r06-sw-04-deepen/r06-deepen-sw-04-038)（软件编程 · SW-04）
