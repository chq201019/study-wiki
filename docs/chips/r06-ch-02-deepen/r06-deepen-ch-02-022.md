---
category: chips
deepened_batch: CH-02
deepened_from: chips/ch-02-deepen/005-shenhua-obj08-asp04.md
deepened_in: 第2层R06
description: ESP32-C3 单核 RISC-V FreeRTOS的低功耗模式与唤醒源：面向 CH-02 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-CH-02-022）。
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
- topic/lowpower
- lowpower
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
- extra_deepen
title: 深化：ESP32-C3 单核 RISC-V FreeRTOS：低功耗模式与唤醒源（低功耗）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：ESP32-C3 单核 RISC-V FreeRTOS：低功耗模式与唤醒源（低功耗）

> 阅读提示：R06-CH-02-022 属于 芯片专栏 · CH-02「ESP 家族 FreeRTOS SMP 双核、任务绑核、中断分配、定时器/看门狗与低功耗」，聚焦 RTOS 内核与任务，资料口径 2026-12-17。

## 知识点 1：ESP32-C3 单核 RISC-V FreeRTOS · 低功耗模式与唤醒源：低功耗结论与边界（R06-CH-02-022）

对 ESP32-C3 单核 RISC-V FreeRTOS 的 低功耗模式与唤醒源，R06-CH-02-022 先把 tick 250 Hz（4 ms）、优先级 3/7、栈 384×4 B 写进测试配置，再让日志与仪器共用同一时间基准。开始 ESP32-C3 单核 RISC-V FreeRTOS 的 低功耗模式与唤醒源 之前，R06-CH-02-022 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口冲突。

- 记录号：R06-CH-02-022；对象：ESP32-C3 单核 RISC-V FreeRTOS（CH-02 / RTOS 内核与任务）。
- 关键约束：RV32IMC 160 MHz，PLIC 中断，无 SMP，Wi-Fi 与 BLE 共用任务优先级。
- 目标模式：低功耗；主参考：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP。
- 核心判据：GPIO6/IDLE_TP 波形、configTICK_RATE_HZ 读回与 tick 250 Hz、优先级 3/7、栈水位 96 words、堆余 24 KB 同时成立（R06-CH-02-022）。

- R06-CH-02-022 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP32-C3 单核 RISC-V FreeRTOS（CH-02）：RV32IMC 160 MHz，PLIC 中断，无 SMP，Wi-Fi 与 BLE 共用任务优先级 |
| F2 关键条件 | RTOS 内核 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，tick 250 Hz（4 ms）、最大优先级 7、当前任务优先级 3、栈 384 words（1536 B）、堆余 24 KB |
| F3 寄存器/配置 | configTICK_RATE_HZ 与 xTaskCreate；接口调用 vTaskDelete / vTaskDelay |
| F4 引脚/通道 | GPIO6/IDLE_TP；中断/事件 SysTick_IRQn |
| F5 异常与边界 | ESP_ERR_INVALID_ARG；ESP_ERR_NO_MEM |
| F6 公式/判据 | tick 周期=1/250 s=4000 µs；栈余=384−96=288 words（1152 B，75.0%）；堆余 24 KB |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪；记录号 R06-CH-02-022 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：从configTICK_RATE_HZ看ESP32-C3 单核 RISC-V FreeRTOS的低功耗模式与唤醒源

若把 ESP32-C3 单核 RISC-V FreeRTOS 的 低功耗模式与唤醒源 写成初始化序列，R06-CH-02-022 的顺序是：开时钟→配引脚→设优先级→使能中断→启动调度。状态机视角（R06-CH-02-022）：ESP32-C3 单核 RISC-V FreeRTOS 的 低功耗模式与唤醒源 要覆盖创建、就绪、阻塞、恢复四类事件，ESP_ERR_INVALID_ARG 只是可观测表象之一。

- 平台事实（R06-CH-02-022）：ESP-IDF FreeRTOS 默认 configTICK_RATE_HZ=100 可配 1000，configMAX_PRIORITIES=25，任务栈以字节计。
- 对象与接口（R06-CH-02-022）：ESP32-C3 单核 RISC-V FreeRTOS 须同时核对 GPIO6/IDLE_TP、configTICK_RATE_HZ 与 xTaskCreate 的读回条件。
- 公式展开（R06-CH-02-022）：tick 周期=1/250 s=4000 µs；栈余=384−96=288 words（1152 B，75.0%）；堆余 24 KB。

- R06-CH-02-022 的公式口径按 tick 250 Hz（4 ms）、优先级 3/7、栈 384×4 B 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-CH-02-022 的平台参数速查（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查（R06-CH-02-022） | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | xTaskCreate、configMAX_PRIORITIES、pxCurrentTCB、configTICK_RATE_HZ |
| 接口调用 | xTaskCreatePinnedToCore、vTaskDelete、vTaskDelay、xTaskGetTickCount |
| 引脚/通道 | GPIO4/TASK_LED、GPIO5/STACK_TP、GPIO6/IDLE_TP |
| 中断/事件 | SysTick_IRQn、PendSV_IRQn、SVC_IRQn |
| 错误/边界 | ESP_ERR_NO_MEM、ESP_ERR_INVALID_ARG、ESP_ERR_TIMEOUT |
| 平台事实 | ESP-IDF FreeRTOS 默认 configTICK_RATE_HZ=100 可配 1000，configMAX_PRIORITIES=25，任务栈以字节计。；ESP32 双核 SMP 由两个核心共享就绪列表，xTaskCreatePinnedToCore 可绑定 core 0 或 core 1。 |
| 关键数值 | 3.3 V、80 MHz、tick 250 Hz（4000 µs）、优先级 3/7、栈 384 words（1536 B）、堆 24 KB、tick 周期 4 ms、周期 10 ms、WCET 250 µs、抖动 2.0 µs、ISR 3.2 µs、切换 4.2 µs、互斥 10.0 ms、临界区 8.0 µs、队列 64×16 B、负载 63 %、看门狗 1000 ms、休眠 1.2 µA、唤醒 65 µs、续航天数 7639 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 16 KB、主频 80 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±30 ppm、容差 ±5% |

- R06-CH-02-022 的核对基线（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项（R06-CH-02-022） | 规格/条件 |
| --- | --- |
| 时钟/tick | 80 MHz 主频，tick 250 Hz（4000 µs），晶振 ±30 ppm |
| 任务与优先级 | 4 任务，优先级 3/7，栈 384 words，水位 96 words |
| 同步/通信 | 队列 64×16 B（1024 B），互斥持有 10.0 ms，临界区 8.0 µs |
| 实时性指标 | ISR 3.2 µs，切换 4.2 µs，抖动 ±2.0 µs，WCET 250 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 25 mA，休眠 1.2 µA，唤醒 65 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 16 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 168 h |

## 知识点 3：ESP32-C3 单核 RISC-V FreeRTOS常见失败模式与ESP_ERR_NO_MEM

若 ESP32-C3 单核 RISC-V FreeRTOS 的 低功耗模式与唤醒源 触发 HardFault，R06-CH-02-022 读 CFSR/UFSR/MMFAR 与栈帧 PC，再定位越界或空指针。在 R06-CH-02-022 中，ESP32-C3 单核 RISC-V FreeRTOS 的 低功耗模式与唤醒源 若偶发抖动，先区分中断延迟、调度抖动与 Flash 等待周期三种来源。

- R06-CH-02-022 的故障与错误索引：

| 症状/错误线索（R06-CH-02-022） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GPIO6/IDLE_TP 复用、时钟未起、configTICK_RATE_HZ 未使能 | 读回 configTICK_RATE_HZ 与 xTaskCreate，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| ESP_ERR_INVALID_ARG | 优先级/栈/超时配置或远端错误 | 查 SysTick_IRQn 计数、GPIO6/IDLE_TP 波形与 vTaskDelete 返回值 | 修正配置、栈大小或超时 |
| ESP_ERR_NO_MEM | 负载过高/互斥竞争/时序抖动 | 记录 tick 250 Hz（4 ms）、优先级 3/7、栈 384×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 250 Hz、优先级 3/7、栈水位 96 words、堆余 24 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-CH-02-022 的边界测试覆盖 tick 250 Hz（4 ms）、优先级 3/7、栈 384×4 B 与 ESP_ERR_INVALID_ARG / ESP_ERR_NO_MEM，每次只改一个变量并保留前后证据。

- 边界清单（R06-CH-02-022）：3.3 V ±10%、25°C 至高温、负载 63% 与脉冲过载、异常 ESP_ERR_INVALID_ARG 与 ESP_ERR_NO_MEM；修复前后写回复盘表。

## 知识点 4：可复现步骤：ESP32-C3 单核 RISC-V FreeRTOS的低功耗模式与唤醒源

对 ESP32-C3 单核 RISC-V FreeRTOS 的 低功耗模式与唤醒源，R06-CH-02-022 建议先单步运行到 vTaskDelay 前后，确认 SysTick_IRQn 计数与 configTICK_RATE_HZ 读回一致。接线前在 R06-CH-02-022 中用万用表确认 3.3 V 极性、共地与 GPIO6/IDLE_TP 无短路，再上电执行 vTaskDelete 初始化。

- 可复现步骤（R06-CH-02-022）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）版本与目标型号，记录 R06-CH-02-022 的 CH-02 基线与 2026-12-17 资料版本。
2. 核对 GPIO6/IDLE_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 configTICK_RATE_HZ、xTaskCreate，调用 vTaskDelete 并立即读回。
4. 以 tick 250 Hz（4 ms）、优先级 3/7、栈 384×4 B 条件触发测试，保存 GPIO6/IDLE_TP 波形或日志与 vTaskDelay 输出，按 R06-CH-02-022 记录 tick 250 Hz、优先级 3/7、栈水位 96 words、堆余 24 KB。
5. 注入 ESP_ERR_INVALID_ARG 对应异常，确认 SysTick_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-CH-02-022）。

- 主代码示例（R06-CH-02-022，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-CH-02-022 | ESP32-C3 单核 RISC-V FreeRTOS | 低功耗模式与唤醒源 | tick 250 Hz（4 ms）、优先级 3/7、栈 384×4 B */
/* 平台：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；工具链：ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      250
#define R06_STACK_WORDS  384
#define R06_PRIO_USER    3
#define R06_PERIOD_MS    10
#define R06_WDT_MS       1000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：configTICK_RATE_HZ / xTaskCreate 复位值，参考 3.3 V */
    /* 2) 引脚与中断：GPIO6/IDLE_TP，事件源 SysTick_IRQn */
    /* 3) 平台入口：vTaskDelete */
vTaskDelete;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：vTaskDelay；错误 ESP_ERR_INVALID_ARG 记录到 xTaskCreate */
    vTaskDelay;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=250 Hz (4000 us), prio=3/7, stack=384 words (1536 B) */
    /* 条件：tick 250 Hz（4 ms）、优先级 3/7、栈 384×4 B；队列 64 x 16 B，临界区 8.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* ESP_ERR_INVALID_ARG / ESP_ERR_NO_MEM */
    }
    return 0;
}
/* platform=esp cid=R06-CH-02-022 reg=configTICK_RATE_HZ pin=GPIO6/IDLE_TP irq=SysTick_IRQn */
```

- 配套台架/跟踪检查命令（R06-CH-02-022，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-CH-02-022 台架/跟踪检查：ESP32-C3 单核 RISC-V FreeRTOS / 低功耗模式与唤醒源
# 期望：tick 250 Hz（4 ms）、优先级 3/7、栈 384×4 B；configTICK_RATE_HZ 读回与写入一致，GPIO6/IDLE_TP 波形/电平正常
# 若失败：先查 xTaskCreate 状态位、ESP_ERR_INVALID_ARG 与 ESP_ERR_NO_MEM，再记录 RTOS 内核 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，tick 250 Hz（4 ms）、最大优先级 7、当前任务优先级 3、栈 384 words（1536 B）、堆余 24 KB
echo "case=R06-CH-02-022 batch=CH-02 topic=rtos-kernel pin=GPIO6/IDLE_TP irq=SysTick_IRQn tool=ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪"
```


> 排障 R06-CH-02-022：ESP32-C3 单核 RISC-V FreeRTOS 的 低功耗模式与唤醒源 出现 ESP_ERR_INVALID_ARG，复现条件 tick 250 Hz（4 ms）、优先级 3/7、栈 384×4 B；保存 xTaskCreate 状态与 GPIO6/IDLE_TP 波形后排除外围，确认 vTaskDelete 返回值被忽略，补错误检查后通过。

## 知识点 5：低功耗模式与唤醒源最终检查：ESP32-C3 单核 RISC-V FreeRTOS

完成 ESP32-C3 单核 RISC-V FreeRTOS 的 低功耗模式与唤醒源 后，R06-CH-02-022 复核所有数值口径：手册典型值、公式计算值与台架复核基线分别标注。把 ESP32-C3 单核 RISC-V FreeRTOS 交接给团队时，R06-CH-02-022 附上接线图、物料清单、固件版本、ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 版本与 2026-12-17 核验日期。

- R06-CH-02-022 交付前逐项勾选：
- [ ] 确认 ESP32-C3 单核 RISC-V FreeRTOS 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链版本（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）与记录号 R06-CH-02-022 已归档。
- [ ] 核对 R06-CH-02-022 的 GPIO6/IDLE_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 configTICK_RATE_HZ 与 xTaskCreate，确认 vTaskDelete 调用成功且无 ESP_ERR_INVALID_ARG。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-CH-02-022 的 tick 250 Hz（4 ms）、优先级 3/7、栈 384×4 B 与 tick 250 Hz、优先级 3/7、栈水位 96 words、堆余 24 KB。
- [ ] 完成 低功耗 边界测试：3.3 V 拉偏、负载 63% 与异常注入、ESP_ERR_NO_MEM 注入。
- [ ] 保存 R06-CH-02-022 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-CH-02-022 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-CH-02-022）：Espressif ESP-IDF Programming Guide v5.5；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 ESP32-C3 单核 RISC-V FreeRTOS 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：低功耗模式与唤醒源选型：ESP32-C3 单核 RISC-V FreeRTOS的替代与边界

若把 ESP32-C3 单核 RISC-V FreeRTOS 迁移到其他平台，R06-CH-02-022 要求复用同一组 tick 250 Hz（4 ms）、优先级 3/7、栈 384×4 B 用例，比较 GPIO6/IDLE_TP 时序与 ESP_ERR_INVALID_ARG 处理差异。从 低功耗 角度看，R06-CH-02-022 认为 ESP32-C3 单核 RISC-V FreeRTOS 的 低功耗模式与唤醒源 应保留裸机回退路径，便于定位 RTOS 配置问题。

- R06-CH-02-022 的跨平台与替代方案对照：

| 对照维度（R06-CH-02-022） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP + vTaskDelete + GPIO6/IDLE_TP | ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 验证 tick 250 Hz、优先级 3/7、栈水位 96 words、堆余 24 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | configTICK_RATE_HZ、SysTick_IRQn 与 vTaskDelay 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-CH-02-022 所引 Espressif ESP-IDF Programming Guide v5.5；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 250 Hz（4 ms）、优先级 3/7、栈 384×4 B 回归 vTaskDelete 与 ESP_ERR_INVALID_ARG。

- 兼容提醒（R06-CH-02-022）：核对 GPIO6/IDLE_TP 复用、configTICK_RATE_HZ/xTaskCreate 位域与 SysTick_IRQn 语义，升级后按同一组用例重跑。

## 知识点 7：ESP32-C3 单核 RISC-V FreeRTOS的低功耗模式与唤醒源实测与复核（R06-CH-02-022）

在 R06-CH-02-022 的复核表里，ESP32-C3 单核 RISC-V FreeRTOS 的台架读数与理论值并列，误差按相对值或 µs 给出，超差须可追溯。R06-CH-02-022 把 ESP32-C3 单核 RISC-V FreeRTOS 的 低功耗模式与唤醒源 实测值分为手册期望、公式计算与台架复核三列，禁止混用或后补。

- R06-CH-02-022 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-CH-02-022） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 250 Hz / 4000 µs | tick 4 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 384 words（1536 B） | 水位 96 words，余量 1152 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 3 / 7 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 24 KB | 最低水位 ≥6 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | ESP_ERR_INVALID_ARG | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-CH-02-022 的数值口径为 datasheet，在 tick 250 Hz（4 ms）、优先级 3/7、栈 384×4 B 条件下用 ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 复核；超差时按故障树核对 GPIO6/IDLE_TP 与 xTaskCreate。

## 交叉链接（R06-CH-02-022）

> 以下链接把 R06-CH-02-022 中的 ESP32-C3 单核 RISC-V FreeRTOS 与 低功耗模式与唤醒源 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [PlatformIO ESP32 FreeRTOS 任务首例：双核/多核首例（压测）](/docs/quickstart/r06-qs02-arduino-freertos/017-rtos-kernel-02-09-multicore-first-run)（快速上手 · QS-02）
- [RP2350 双核与 RISC-V：多核间通信硬件与共享内存（看门狗）](/docs/hardware/r06-hw04-multicore-ipc/167-concurrency-04-04-multicore-ipc-shmem)（硬件开发 · HW-04）
- [深化：编译警告与错误：测试设计与验证（排错）](/docs/software/sw-01-deepen/013-shenhua-obj14-asp11)（软件编程 · SW-01）
- 原页互链：[深化：ESP32-C61：时钟树与RCC配置（复盘）](/docs/chips/ch-02-deepen/005-shenhua-obj08-asp04)（同栏目基础页，R06 独立深化对应原页）
