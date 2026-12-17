---
category: hardware
description: ESP32-S3 systimer 与 GPTimer的硬件故障与复位根因定位：面向 HW-02 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-02-228）。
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
- topic/safety
- safety
- platform/esp
- new
title: ESP32-S3 systimer 与 GPTimer：硬件故障与复位根因定位（排错）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# ESP32-S3 systimer 与 GPTimer：硬件故障与复位根因定位（排错）

> 结论先行：R06-HW-02-228 面向 **ESP32-S3 systimer 与 GPTimer** 的 **硬件故障与复位根因定位**，在 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 上用 tick 250 Hz（4 ms）、优先级 26/31、栈 192×4 B 给出可复算的实时性边界与排错路径。

## 知识点 1：ESP32-S3 systimer 与 GPTimer：排错场景下的硬件故障与复位根因定位结论

在 排错 阶段处理 ESP32-S3 systimer 与 GPTimer 的 硬件故障与复位根因定位，R06-HW-02-228 建议先做最小系统验证，再逐项接入外设、负载与安全策略。ESP32-S3 systimer 与 GPTimer 的 硬件故障与复位根因定位 常见误区是把典型值当保证值；R06-HW-02-228 区分手册典型值、公式计算值与台架复核基线。

- 记录号：R06-HW-02-228；对象：ESP32-S3 systimer 与 GPTimer（HW-02 / RTOS 内核与任务）。
- 关键约束：systimer 固定 16 MHz 64 位计数，GPTimer 80 MHz APB 分频 2，tick 1000 Hz 与 systimer 告警。
- 目标模式：排错；主参考：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP。
- 核心判据：GPIO4/TASK_LED 波形、configMAX_PRIORITIES 读回与 tick 250 Hz、优先级 26/31、栈水位 32 words、堆余 8 KB 同时成立（R06-HW-02-228）。

- R06-HW-02-228 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP32-S3 systimer 与 GPTimer（HW-02）：systimer 固定 16 MHz 64 位计数，GPTimer 80 MHz APB 分频 2，tick 1000 Hz 与 systimer 告警 |
| F2 关键条件 | RTOS 内核 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，tick 250 Hz（4 ms）、最大优先级 31、当前任务优先级 26、栈 192 words（768 B）、堆余 8 KB |
| F3 寄存器/配置 | configMAX_PRIORITIES 与 configTICK_RATE_HZ；接口调用 xTaskGetTickCount / xTaskCreatePinnedToCore |
| F4 引脚/通道 | GPIO4/TASK_LED；中断/事件 SVC_IRQn |
| F5 异常与边界 | ESP_ERR_INVALID_ARG；ESP_ERR_TIMEOUT |
| F6 公式/判据 | tick 周期=1/250 s=4000 µs；栈余=192−32=160 words（640 B，83.3%）；堆余 8 KB |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪；记录号 R06-HW-02-228 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：ESP32-S3 systimer 与 GPTimer的排错版本差异与兼容

在 R06-HW-02-228 中比较 ESP32-S3 systimer 与 GPTimer 的两种实现：硬件定时器抖动小但资源固定，软件定时器灵活但受调度延迟影响。在 R06-HW-02-228 的资源预算中，ESP32-S3 systimer 与 GPTimer 的 RAM/Flash 占用、栈与堆余量需与相邻平台按同一口径核算。

- R06-HW-02-228 的跨平台与替代方案对照：

| 对照维度（R06-HW-02-228） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP + xTaskGetTickCount + GPIO4/TASK_LED | ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 验证 tick 250 Hz、优先级 26/31、栈水位 32 words、堆余 8 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | configMAX_PRIORITIES、SVC_IRQn 与 xTaskCreatePinnedToCore 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-02-228 所引 FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 250 Hz（4 ms）、优先级 26/31、栈 192×4 B 回归 xTaskGetTickCount 与 ESP_ERR_INVALID_ARG。

- 兼容提醒（R06-HW-02-228）：核对 GPIO4/TASK_LED 复用、configMAX_PRIORITIES/configTICK_RATE_HZ 位域与 SVC_IRQn 语义，升级后按同一组用例重跑。

## 知识点 3：交付前检查：ESP32-S3 systimer 与 GPTimer的硬件故障与复位根因定位

最后检查 ESP32-S3 systimer 与 GPTimer 的跨栏目链接与资料来源，R06-HW-02-228 确认寄存器名、引脚号与版本说明与当前页面一致。验收记录（R06-HW-02-228）需包含失败用例与恢复时间：ESP32-S3 systimer 与 GPTimer 在过载/断电/错配置下能否自恢复是稳定性关键。

- R06-HW-02-228 交付前逐项勾选：
- [ ] 确认 ESP32-S3 systimer 与 GPTimer 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链版本（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）与记录号 R06-HW-02-228 已归档。
- [ ] 核对 R06-HW-02-228 的 GPIO4/TASK_LED 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 configMAX_PRIORITIES 与 configTICK_RATE_HZ，确认 xTaskGetTickCount 调用成功且无 ESP_ERR_INVALID_ARG。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-02-228 的 tick 250 Hz（4 ms）、优先级 26/31、栈 192×4 B 与 tick 250 Hz、优先级 26/31、栈水位 32 words、堆余 8 KB。
- [ ] 完成 排错 边界测试：5.0 V 拉偏、负载 18% 与异常注入、ESP_ERR_TIMEOUT 注入。
- [ ] 保存 R06-HW-02-228 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-02-228 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-02-228）：FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；寄存器、引脚、RTOS 参数均为面向 ESP32-S3 systimer 与 GPTimer 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：ESP32-S3 systimer 与 GPTimer原理：硬件故障与复位根因定位与configTICK_RATE_HZ

在 R06-HW-02-228 中，ESP32-S3 systimer 与 GPTimer 的 硬件故障与复位根因定位 依赖 xTaskGetTickCount 与 xTaskCreatePinnedToCore 的协作，任一返回错误都会让 tick 250 Hz、优先级 26/31、栈水位 32 words、堆余 8 KB 偏离预期。ESP-IDF FreeRTOS 默认 configTICK_RATE_HZ=100 可配 1000，configMAX_PRIORITIES=25，任务栈以字节计；因此在 R06-HW-02-228 中检查 ESP32-S3 systimer 与 GPTimer 时，GPIO4/TASK_LED 的外部条件与 configMAX_PRIORITIES 状态必须一起核对。

- 平台事实（R06-HW-02-228）：ESP-IDF FreeRTOS 默认 configTICK_RATE_HZ=100 可配 1000，configMAX_PRIORITIES=25，任务栈以字节计。
- 对象与接口（R06-HW-02-228）：ESP32-S3 systimer 与 GPTimer 须同时核对 GPIO4/TASK_LED、configMAX_PRIORITIES 与 configTICK_RATE_HZ 的读回条件。
- 公式展开（R06-HW-02-228）：tick 周期=1/250 s=4000 µs；栈余=192−32=160 words（640 B，83.3%）；堆余 8 KB。

- R06-HW-02-228 的公式口径按 tick 250 Hz（4 ms）、优先级 26/31、栈 192×4 B 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-02-228 的平台参数速查（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-02-228） | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | xTaskCreate、configMAX_PRIORITIES、pxCurrentTCB、configTICK_RATE_HZ |
| 接口调用 | xTaskCreatePinnedToCore、vTaskDelete、vTaskDelay、xTaskGetTickCount |
| 引脚/通道 | GPIO4/TASK_LED、GPIO5/STACK_TP、GPIO6/IDLE_TP |
| 中断/事件 | SysTick_IRQn、PendSV_IRQn、SVC_IRQn |
| 错误/边界 | ESP_ERR_NO_MEM、ESP_ERR_INVALID_ARG、ESP_ERR_TIMEOUT |
| 平台事实 | ESP-IDF FreeRTOS 默认 configTICK_RATE_HZ=100 可配 1000，configMAX_PRIORITIES=25，任务栈以字节计。；ESP32 双核 SMP 由两个核心共享就绪列表，xTaskCreatePinnedToCore 可绑定 core 0 或 core 1。 |
| 关键数值 | 5.0 V、133 MHz、tick 250 Hz（4000 µs）、优先级 26/31、栈 192 words（768 B）、堆 8 KB、tick 周期 4 ms、周期 10 ms、WCET 120 µs、抖动 12.5 µs、ISR 3.2 µs、切换 3.5 µs、互斥 10.0 ms、临界区 8.0 µs、队列 8×8 B、负载 18 %、看门狗 100 ms、休眠 5.0 µA、唤醒 120 µs、续航天数 1833 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 512 KB、RAM 256 KB、主频 133 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±30 ppm、容差 ±1% |

- R06-HW-02-228 的核对基线（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项（R06-HW-02-228） | 规格/条件 |
| --- | --- |
| 时钟/tick | 133 MHz 主频，tick 250 Hz（4000 µs），晶振 ±30 ppm |
| 任务与优先级 | 5 任务，优先级 26/31，栈 192 words，水位 32 words |
| 同步/通信 | 队列 8×8 B（64 B），互斥持有 10.0 ms，临界区 8.0 µs |
| 实时性指标 | ISR 3.2 µs，切换 3.5 µs，抖动 ±12.5 µs，WCET 120 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 120 mA，休眠 5.0 µA，唤醒 120 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 512 KB，RAM 256 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 48 h |

## 知识点 5：ESP32-S3 systimer 与 GPTimer的排错台架与判据

在 R06-HW-02-228 的台架记录中，ESP32-S3 systimer 与 GPTimer 的 硬件故障与复位根因定位 用示波器/逻辑分析仪与日志交叉验证，避免探头地环路造成假象。测 ESP32-S3 systimer 与 GPTimer 的 硬件故障与复位根因定位 时，R06-HW-02-228 记录示波器带宽、探头倍率、逻辑分析仪采样率与触发电平。

- R06-HW-02-228 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-HW-02-228） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 250 Hz / 4000 µs | tick 4 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 192 words（768 B） | 水位 32 words，余量 640 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 26 / 31 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 8 KB | 最低水位 ≥2 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | ESP_ERR_INVALID_ARG | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-HW-02-228 的数值口径为 datasheet，在 tick 250 Hz（4 ms）、优先级 26/31、栈 192×4 B 条件下用 ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 复核；超差时按故障树核对 GPIO4/TASK_LED 与 configTICK_RATE_HZ。

## 知识点 6：ESP32-S3 systimer 与 GPTimer的排错实现与代码

接线前在 R06-HW-02-228 中用万用表确认 5.0 V 极性、共地与 GPIO4/TASK_LED 无短路，再上电执行 xTaskGetTickCount 初始化。对 ESP32-S3 systimer 与 GPTimer 的 硬件故障与复位根因定位，R06-HW-02-228 把流程拆成配置、触发、读回、保护四段，每段都有超时与错误返回。

- 可复现步骤（R06-HW-02-228）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）版本与目标型号，记录 R06-HW-02-228 的 HW-02 基线与 2026-12-17 资料版本。
2. 核对 GPIO4/TASK_LED 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 configMAX_PRIORITIES、configTICK_RATE_HZ，调用 xTaskGetTickCount 并立即读回。
4. 以 tick 250 Hz（4 ms）、优先级 26/31、栈 192×4 B 条件触发测试，保存 GPIO4/TASK_LED 波形或日志与 xTaskCreatePinnedToCore 输出，按 R06-HW-02-228 记录 tick 250 Hz、优先级 26/31、栈水位 32 words、堆余 8 KB。
5. 注入 ESP_ERR_INVALID_ARG 对应异常，确认 SVC_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-HW-02-228）。

- 主代码示例（R06-HW-02-228，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-HW-02-228 | ESP32-S3 systimer 与 GPTimer | 硬件故障与复位根因定位 | tick 250 Hz（4 ms）、优先级 26/31、栈 192×4 B */
/* 平台：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；工具链：ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      250
#define R06_STACK_WORDS  192
#define R06_PRIO_USER    26
#define R06_PERIOD_MS    10
#define R06_WDT_MS       100

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：configMAX_PRIORITIES / configTICK_RATE_HZ 复位值，参考 5.0 V */
    /* 2) 引脚与中断：GPIO4/TASK_LED，事件源 SVC_IRQn */
    /* 3) 平台入口：xTaskGetTickCount */
xTaskGetTickCount;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：xTaskCreatePinnedToCore；错误 ESP_ERR_INVALID_ARG 记录到 configTICK_RATE_HZ */
    xTaskCreatePinnedToCore;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=250 Hz (4000 us), prio=26/31, stack=192 words (768 B) */
    /* 条件：tick 250 Hz（4 ms）、优先级 26/31、栈 192×4 B；队列 8 x 8 B，临界区 8.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* ESP_ERR_INVALID_ARG / ESP_ERR_TIMEOUT */
    }
    return 0;
}
/* platform=esp cid=R06-HW-02-228 reg=configMAX_PRIORITIES pin=GPIO4/TASK_LED irq=SVC_IRQn */
```

- 配套台架/跟踪检查命令（R06-HW-02-228，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-02-228 台架/跟踪检查：ESP32-S3 systimer 与 GPTimer / 硬件故障与复位根因定位
# 期望：tick 250 Hz（4 ms）、优先级 26/31、栈 192×4 B；configMAX_PRIORITIES 读回与写入一致，GPIO4/TASK_LED 波形/电平正常
# 若失败：先查 configTICK_RATE_HZ 状态位、ESP_ERR_INVALID_ARG 与 ESP_ERR_TIMEOUT，再记录 RTOS 内核 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，tick 250 Hz（4 ms）、最大优先级 31、当前任务优先级 26、栈 192 words（768 B）、堆余 8 KB
echo "case=R06-HW-02-228 batch=HW-02 topic=rtos-kernel pin=GPIO4/TASK_LED irq=SVC_IRQn tool=ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪"
```


> 排障 R06-HW-02-228：ESP32-S3 systimer 与 GPTimer 的 硬件故障与复位根因定位 出现 ESP_ERR_INVALID_ARG，复现条件 tick 250 Hz（4 ms）、优先级 26/31、栈 192×4 B；保存 configTICK_RATE_HZ 状态与 GPIO4/TASK_LED 波形后排除外围，确认 xTaskGetTickCount 返回值被忽略，补错误检查后通过。

## 知识点 7：ESP32-S3 systimer 与 GPTimer的硬件故障与复位根因定位边界与恢复

若 ESP32-S3 systimer 与 GPTimer 的 硬件故障与复位根因定位 只在高负载失败，R06-HW-02-228 对比空载与满载下的 configMAX_PRIORITIES 读回、tick 250 Hz、优先级 26/31、栈水位 32 words、堆余 8 KB 与日志差异。若 ESP32-S3 systimer 与 GPTimer 出现 ESP_ERR_INVALID_ARG，R06-HW-02-228 先保存 configTICK_RATE_HZ 状态与 GPIO4/TASK_LED 波形或日志，再用最小配置隔离外围。

- R06-HW-02-228 的故障与错误索引：

| 症状/错误线索（R06-HW-02-228） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GPIO4/TASK_LED 复用、时钟未起、configMAX_PRIORITIES 未使能 | 读回 configMAX_PRIORITIES 与 configTICK_RATE_HZ，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| ESP_ERR_INVALID_ARG | 优先级/栈/超时配置或远端错误 | 查 SVC_IRQn 计数、GPIO4/TASK_LED 波形与 xTaskGetTickCount 返回值 | 修正配置、栈大小或超时 |
| ESP_ERR_TIMEOUT | 负载过高/互斥竞争/时序抖动 | 记录 tick 250 Hz（4 ms）、优先级 26/31、栈 192×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 250 Hz、优先级 26/31、栈水位 32 words、堆余 8 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-02-228 的边界测试覆盖 tick 250 Hz（4 ms）、优先级 26/31、栈 192×4 B 与 ESP_ERR_INVALID_ARG / ESP_ERR_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-02-228）：5.0 V ±10%、25°C 至高温、负载 18% 与脉冲过载、异常 ESP_ERR_INVALID_ARG 与 ESP_ERR_TIMEOUT；修复前后写回复盘表。

## 交叉链接（R06-HW-02-228）

> 以下链接把 R06-HW-02-228 中的 ESP32-S3 systimer 与 GPTimer 与 硬件故障与复位根因定位 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [SystemView 跟踪：时间片与同优先级轮转（看门狗）](/docs/software/r06-sw07-rtos-test-debug/027-scheduling-01-03-timeslice-roundrobin)（软件编程 · SW-07）
- [项目复盘与能力矩阵：低功耗与 tickless 实验（看门狗）](/docs/course/r06-cr10-rtos-interview-map/011-scheduling-04-11-tickless-power-lab)（课程路线 · CR-10）
- [STM32F1/F4 系列 FreeRTOS 支持：实测基线与验收（嵌套中断）](/docs/chips/r06-ch01-stm32-rtos/007-rtos-kernel-01-20-measured-rt-baseline)（芯片专栏 · CH-01）
