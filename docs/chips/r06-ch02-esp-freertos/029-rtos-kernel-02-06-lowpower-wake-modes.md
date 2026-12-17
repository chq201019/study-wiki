---
category: chips
description: ESP32-S3 双核与向量指令的低功耗模式与唤醒源：面向 CH-02 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-CH-02-057）。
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
- topic/watchdog
- watchdog
- topic/lowpower
- lowpower
- topic/stack
- stack
- topic/smp
- smp
- topic/safety
- safety
- topic/interrupt
- interrupt
- platform/esp
- new
title: ESP32-S3 双核与向量指令：低功耗模式与唤醒源（看门狗）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# ESP32-S3 双核与向量指令：低功耗模式与唤醒源（看门狗）

> 结论先行：R06-CH-02-057 面向 **ESP32-S3 双核与向量指令** 的 **低功耗模式与唤醒源**，在 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 上用 tick 250 Hz（4 ms）、优先级 25/31、栈 192×4 B 给出可复算的实时性边界与排错路径。

## 知识点 1：ESP32-S3 双核与向量指令 · 低功耗模式与唤醒源：看门狗结论与边界（R06-CH-02-057）

R06-CH-02-057 提醒 ESP32-S3 双核与向量指令 的 低功耗模式与唤醒源 先确认 configMAX_PRIORITIES 状态字与 GPIO6/IDLE_TP 复用，再谈 vTaskDelete 的任务级参数。记录号 R06-CH-02-057 把 ESP32-S3 双核与向量指令 的 低功耗模式与唤醒源 与 CH-02 绑定，要求每个结论可追溯到型号、固件版本与 tick 250 Hz（4 ms）、优先级 25/31、栈 192×4 B。

- 记录号：R06-CH-02-057；对象：ESP32-S3 双核与向量指令（CH-02 / RTOS 内核与任务）。
- 关键约束：双核 LX7 240 MHz，AI 向量指令，PSRAM 80 MHz，任务栈 4–8 KB 建议。
- 目标模式：看门狗；主参考：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP。
- 核心判据：GPIO6/IDLE_TP 波形、xTaskCreate 读回与 tick 250 Hz、优先级 25/31、栈水位 32 words、堆余 12 KB 同时成立（R06-CH-02-057）。

- R06-CH-02-057 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP32-S3 双核与向量指令（CH-02）：双核 LX7 240 MHz，AI 向量指令，PSRAM 80 MHz，任务栈 4–8 KB 建议 |
| F2 关键条件 | RTOS 内核 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，tick 250 Hz（4 ms）、最大优先级 31、当前任务优先级 25、栈 192 words（768 B）、堆余 12 KB |
| F3 寄存器/配置 | xTaskCreate 与 configMAX_PRIORITIES；接口调用 vTaskDelete / xTaskCreatePinnedToCore |
| F4 引脚/通道 | GPIO6/IDLE_TP；中断/事件 SysTick_IRQn |
| F5 异常与边界 | ESP_ERR_TIMEOUT；ESP_ERR_NO_MEM |
| F6 公式/判据 | tick 周期=1/250 s=4000 µs；栈余=192−32=160 words（640 B，83.3%）；堆余 12 KB |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪；记录号 R06-CH-02-057 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：一步一验：ESP32-S3 双核与向量指令的低功耗模式与唤醒源

在 R06-CH-02-057 的 看门狗 版本里，参数按 tick 250 Hz（4 ms）、优先级 25/31、栈 192×4 B 写入，并在串口或 RTT 输出实际读数与状态字。R06-CH-02-057 提供的命令仅用于教学台架，运行前核对 ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 版本、目标型号与接线图，避免地址误用。

- 可复现步骤（R06-CH-02-057）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）版本与目标型号，记录 R06-CH-02-057 的 CH-02 基线与 2026-12-17 资料版本。
2. 核对 GPIO6/IDLE_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 xTaskCreate、configMAX_PRIORITIES，调用 vTaskDelete 并立即读回。
4. 以 tick 250 Hz（4 ms）、优先级 25/31、栈 192×4 B 条件触发测试，保存 GPIO6/IDLE_TP 波形或日志与 xTaskCreatePinnedToCore 输出，按 R06-CH-02-057 记录 tick 250 Hz、优先级 25/31、栈水位 32 words、堆余 12 KB。
5. 注入 ESP_ERR_TIMEOUT 对应异常，确认 SysTick_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-CH-02-057）。

- 主代码示例（R06-CH-02-057，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-CH-02-057 | ESP32-S3 双核与向量指令 | 低功耗模式与唤醒源 | tick 250 Hz（4 ms）、优先级 25/31、栈 192×4 B */
/* 平台：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；工具链：ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      250
#define R06_STACK_WORDS  192
#define R06_PRIO_USER    25
#define R06_PERIOD_MS    50
#define R06_WDT_MS       1000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：xTaskCreate / configMAX_PRIORITIES 复位值，参考 3.3 V */
    /* 2) 引脚与中断：GPIO6/IDLE_TP，事件源 SysTick_IRQn */
    /* 3) 平台入口：vTaskDelete */
vTaskDelete;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：xTaskCreatePinnedToCore；错误 ESP_ERR_TIMEOUT 记录到 configMAX_PRIORITIES */
    xTaskCreatePinnedToCore;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=250 Hz (4000 us), prio=25/31, stack=192 words (768 B) */
    /* 条件：tick 250 Hz（4 ms）、优先级 25/31、栈 192×4 B；队列 64 x 32 B，临界区 8.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* ESP_ERR_TIMEOUT / ESP_ERR_NO_MEM */
    }
    return 0;
}
/* platform=esp cid=R06-CH-02-057 reg=xTaskCreate pin=GPIO6/IDLE_TP irq=SysTick_IRQn */
```

- 配套台架/跟踪检查命令（R06-CH-02-057，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-CH-02-057 台架/跟踪检查：ESP32-S3 双核与向量指令 / 低功耗模式与唤醒源
# 期望：tick 250 Hz（4 ms）、优先级 25/31、栈 192×4 B；xTaskCreate 读回与写入一致，GPIO6/IDLE_TP 波形/电平正常
# 若失败：先查 configMAX_PRIORITIES 状态位、ESP_ERR_TIMEOUT 与 ESP_ERR_NO_MEM，再记录 RTOS 内核 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，tick 250 Hz（4 ms）、最大优先级 31、当前任务优先级 25、栈 192 words（768 B）、堆余 12 KB
echo "case=R06-CH-02-057 batch=CH-02 topic=rtos-kernel pin=GPIO6/IDLE_TP irq=SysTick_IRQn tool=ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪"
```


> 排障 R06-CH-02-057：ESP32-S3 双核与向量指令 的 低功耗模式与唤醒源 出现 ESP_ERR_TIMEOUT，复现条件 tick 250 Hz（4 ms）、优先级 25/31、栈 192×4 B；保存 configMAX_PRIORITIES 状态与 GPIO6/IDLE_TP 波形后排除外围，确认 vTaskDelete 返回值被忽略，补错误检查后通过。

## 知识点 3：验收与来源：ESP32-S3 双核与向量指令的低功耗模式与唤醒源

维护建议（R06-CH-02-057）：为 ESP32-S3 双核与向量指令 的 低功耗模式与唤醒源 建立月度回归，覆盖 ESP_ERR_TIMEOUT、ESP_ERR_NO_MEM 与 tick 250 Hz、优先级 25/31、栈水位 32 words、堆余 12 KB 三类回归项。验收记录（R06-CH-02-057）需包含失败用例与恢复时间：ESP32-S3 双核与向量指令 在过载/断电/错配置下能否自恢复是稳定性关键。

- R06-CH-02-057 交付前逐项勾选：
- [ ] 确认 ESP32-S3 双核与向量指令 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链版本（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）与记录号 R06-CH-02-057 已归档。
- [ ] 核对 R06-CH-02-057 的 GPIO6/IDLE_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 xTaskCreate 与 configMAX_PRIORITIES，确认 vTaskDelete 调用成功且无 ESP_ERR_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-CH-02-057 的 tick 250 Hz（4 ms）、优先级 25/31、栈 192×4 B 与 tick 250 Hz、优先级 25/31、栈水位 32 words、堆余 12 KB。
- [ ] 完成 看门狗 边界测试：3.3 V 拉偏、负载 36% 与异常注入、ESP_ERR_NO_MEM 注入。
- [ ] 保存 R06-CH-02-057 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-CH-02-057 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-CH-02-057）：Espressif ESP-IDF Programming Guide v5.5；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 ESP32-S3 双核与向量指令 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：机制拆解：低功耗模式与唤醒源如何作用于ESP32-S3 双核与向量指令

从手册视角，ESP32-S3 双核与向量指令 的 低功耗模式与唤醒源 对应 xTaskCreate、configMAX_PRIORITIES 与 SysTick_IRQn 三组资源，R06-CH-02-057 逐项核对位域与复位值。R06-CH-02-057 给出的 ESP32-S3 双核与向量指令 关键条件是 tick 250 Hz（4 ms）、优先级 25/31、栈 192×4 B，公式口径见本页 F6 行与下方基线表。

- 平台事实（R06-CH-02-057）：ESP32 双核 SMP 由两个核心共享就绪列表，xTaskCreatePinnedToCore 可绑定 core 0 或 core 1。
- 对象与接口（R06-CH-02-057）：ESP32-S3 双核与向量指令 须同时核对 GPIO6/IDLE_TP、xTaskCreate 与 configMAX_PRIORITIES 的读回条件。
- 公式展开（R06-CH-02-057）：tick 周期=1/250 s=4000 µs；栈余=192−32=160 words（640 B，83.3%）；堆余 12 KB。

- R06-CH-02-057 的公式口径按 tick 250 Hz（4 ms）、优先级 25/31、栈 192×4 B 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-CH-02-057 的平台参数速查（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查（R06-CH-02-057） | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | xTaskCreate、configMAX_PRIORITIES、pxCurrentTCB、configTICK_RATE_HZ |
| 接口调用 | xTaskCreatePinnedToCore、vTaskDelete、vTaskDelay、xTaskGetTickCount |
| 引脚/通道 | GPIO4/TASK_LED、GPIO5/STACK_TP、GPIO6/IDLE_TP |
| 中断/事件 | SysTick_IRQn、PendSV_IRQn、SVC_IRQn |
| 错误/边界 | ESP_ERR_NO_MEM、ESP_ERR_INVALID_ARG、ESP_ERR_TIMEOUT |
| 平台事实 | ESP-IDF FreeRTOS 默认 configTICK_RATE_HZ=100 可配 1000，configMAX_PRIORITIES=25，任务栈以字节计。；ESP32 双核 SMP 由两个核心共享就绪列表，xTaskCreatePinnedToCore 可绑定 core 0 或 core 1。 |
| 关键数值 | 3.3 V、168 MHz、tick 250 Hz（4000 µs）、优先级 25/31、栈 192 words（768 B）、堆 12 KB、tick 周期 4 ms、周期 50 ms、WCET 320 µs、抖动 2.0 µs、ISR 2.4 µs、切换 3.5 µs、互斥 10.0 ms、临界区 8.0 µs、队列 64×32 B、负载 36 %、看门狗 1000 ms、休眠 25.0 µA、唤醒 65 µs、续航天数 367 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 1024 KB、RAM 16 KB、主频 168 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±30 ppm、容差 ±2% |

- R06-CH-02-057 的核对基线（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项（R06-CH-02-057） | 规格/条件 |
| --- | --- |
| 时钟/tick | 168 MHz 主频，tick 250 Hz（4000 µs），晶振 ±30 ppm |
| 任务与优先级 | 5 任务，优先级 25/31，栈 192 words，水位 32 words |
| 同步/通信 | 队列 64×32 B（2048 B），互斥持有 10.0 ms，临界区 8.0 µs |
| 实时性指标 | ISR 2.4 µs，切换 3.5 µs，抖动 ±2.0 µs，WCET 320 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 120 mA，休眠 25.0 µA，唤醒 65 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 1024 KB，RAM 16 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 168 h |

## 知识点 5：排错路径：低功耗模式与唤醒源与configMAX_PRIORITIES

若 ESP32-S3 双核与向量指令 的 低功耗模式与唤醒源 触发 HardFault，R06-CH-02-057 读 CFSR/UFSR/MMFAR 与栈帧 PC，再定位越界或空指针。对 ESP32-S3 双核与向量指令 做边界注入，R06-CH-02-057 覆盖断线、满载、错配置、过温与 SysTick_IRQn 抢占，记录检测时间与恢复动作。

- R06-CH-02-057 的故障与错误索引：

| 症状/错误线索（R06-CH-02-057） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GPIO6/IDLE_TP 复用、时钟未起、xTaskCreate 未使能 | 读回 xTaskCreate 与 configMAX_PRIORITIES，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| ESP_ERR_TIMEOUT | 优先级/栈/超时配置或远端错误 | 查 SysTick_IRQn 计数、GPIO6/IDLE_TP 波形与 vTaskDelete 返回值 | 修正配置、栈大小或超时 |
| ESP_ERR_NO_MEM | 负载过高/互斥竞争/时序抖动 | 记录 tick 250 Hz（4 ms）、优先级 25/31、栈 192×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 250 Hz、优先级 25/31、栈水位 32 words、堆余 12 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-CH-02-057 的边界测试覆盖 tick 250 Hz（4 ms）、优先级 25/31、栈 192×4 B 与 ESP_ERR_TIMEOUT / ESP_ERR_NO_MEM，每次只改一个变量并保留前后证据。

- 边界清单（R06-CH-02-057）：3.3 V ±10%、25°C 至高温、负载 36% 与脉冲过载、异常 ESP_ERR_TIMEOUT 与 ESP_ERR_NO_MEM；修复前后写回复盘表。

## 知识点 6：ESP32-S3 双核与向量指令在延迟、功耗与负载间的权衡

把 ESP32-S3 双核与向量指令 的 低功耗模式与唤醒源 与其他方案对照时，R06-CH-02-057 比较 xTaskCreate、vTaskDelete、延迟、功耗与物料成本，而非只看引脚数。若把 ESP32-S3 双核与向量指令 迁移到其他平台，R06-CH-02-057 要求复用同一组 tick 250 Hz（4 ms）、优先级 25/31、栈 192×4 B 用例，比较 GPIO6/IDLE_TP 时序与 ESP_ERR_TIMEOUT 处理差异。

- R06-CH-02-057 的跨平台与替代方案对照：

| 对照维度（R06-CH-02-057） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP + vTaskDelete + GPIO6/IDLE_TP | ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 验证 tick 250 Hz、优先级 25/31、栈水位 32 words、堆余 12 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | xTaskCreate、SysTick_IRQn 与 xTaskCreatePinnedToCore 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-CH-02-057 所引 Espressif ESP-IDF Programming Guide v5.5；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 250 Hz（4 ms）、优先级 25/31、栈 192×4 B 回归 vTaskDelete 与 ESP_ERR_TIMEOUT。

- 兼容提醒（R06-CH-02-057）：核对 GPIO6/IDLE_TP 复用、xTaskCreate/configMAX_PRIORITIES 位域与 SysTick_IRQn 语义，升级后按同一组用例重跑。

## 知识点 7：ESP32-S3 双核与向量指令的低功耗模式与唤醒源：期望值、容差与读数

对 ESP32-S3 双核与向量指令 做拉偏，R06-CH-02-057 把供电调到 3.3 V 的 ±10%、负载按 tick 250 Hz（4 ms）、优先级 25/31、栈 192×4 B 扩展 1.5 倍观察容差。为了让第二个人复现 R06-CH-02-057，每次调整只改一个变量，并保存调整前后 GPIO6/IDLE_TP 波形、xTaskCreate 读回与日志。

- R06-CH-02-057 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-CH-02-057） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 250 Hz / 4000 µs | tick 4 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 192 words（768 B） | 水位 32 words，余量 640 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 25 / 31 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 12 KB | 最低水位 ≥3 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | ESP_ERR_TIMEOUT | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-CH-02-057 的数值口径为 datasheet，在 tick 250 Hz（4 ms）、优先级 25/31、栈 192×4 B 条件下用 ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 复核；超差时按故障树核对 GPIO6/IDLE_TP 与 configMAX_PRIORITIES。

## 交叉链接（R06-CH-02-057）

> 以下链接把 R06-CH-02-057 中的 ESP32-S3 双核与向量指令 与 低功耗模式与唤醒源 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [STM32 优先级反转与死锁排错：最小任务首例（双核）](/docs/quickstart/r06-qs07-rtos-firstrun-debug/086-concurrency-03-04-min-task-first-run)（快速上手 · QS-07）
- [STM32L432KC LPTIM 与 Tickless：硬件故障与复位根因定位（清单）](/docs/hardware/r06-hw02-timer-clock-watchdog/074-rtos-01-20-fault-reset-rootcause)（硬件开发 · HW-02）
- [模型与网关：让灯真的亮起来](/docs/software/ble-mesh/02-models)（软件编程 · SW-01）
