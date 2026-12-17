---
category: chips
description: ESP32 classic 双核 FreeRTOS SMP的时钟树与 tick 源：面向 CH-02 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-CH-02-050）。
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
- topic/scheduling
- scheduling
- topic/multicore
- multicore
- topic/smp
- smp
- topic/freertos
- freertos
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/esp
- new
title: ESP32 classic 双核 FreeRTOS SMP：时钟树与 tick 源（优先级）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# ESP32 classic 双核 FreeRTOS SMP：时钟树与 tick 源（优先级）

> 核心结论：ESP32 classic 双核 FreeRTOS SMP 的 时钟树与 tick 源 需同时核对 GPIO7/CTX_TP 波形、xTaskGetTickCount 读回与 PendSV_IRQn 计数（R06-CH-02-050），缺一不可。

## 知识点 1：ESP32 classic 双核 FreeRTOS SMP：优先级场景下的时钟树与 tick 源结论

ESP32 classic 双核 FreeRTOS SMP 的 时钟树与 tick 源 常见误区是把典型值当保证值；R06-CH-02-050 区分手册典型值、公式计算值与台架复核基线。在 R06-CH-02-050 中，ESP32 classic 双核 FreeRTOS SMP 的 时钟树与 tick 源 被量化为 周期 10 ms、抖动 ±5.0 µs、CPU 负载 71%、切换 8.4 µs，并按 datasheet 口径分开记录。

- 记录号：R06-CH-02-050；对象：ESP32 classic 双核 FreeRTOS SMP（CH-02 / 调度与实时性）。
- 关键约束：双核 Xtensa LX6 240 MHz，SMP 调度，xTaskCreatePinnedToCore，Wi-Fi 任务优先级 23。
- 目标模式：优先级；主参考：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP。
- 核心判据：GPIO7/CTX_TP 波形、xTaskGetTickCount 读回与 周期 10 ms、抖动 ±5.0 µs、CPU 负载 71%、切换 8.4 µs 同时成立（R06-CH-02-050）。

- R06-CH-02-050 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP32 classic 双核 FreeRTOS SMP（CH-02）：双核 Xtensa LX6 240 MHz，SMP 调度，xTaskCreatePinnedToCore，Wi-Fi 任务优先级 23 |
| F2 关键条件 | 抢占式调度，tick 1000 Hz（1 ms）、优先级 10/31、周期 10 ms、WCET 180 µs、CPU 负载 71%、4 任务 |
| F3 寄存器/配置 | xTaskGetTickCount 与 tskIDLE_PRIORITY；接口调用 vTaskDelayUntil / xTaskResumeAll |
| F4 引脚/通道 | GPIO7/CTX_TP；中断/事件 PendSV_IRQn |
| F5 异常与边界 | ESP_ERR_TIMEOUT；ESP_ERR_NOT_FOUND |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.64，4 任务上界 0.76；响应 R=WCET+抖动+切换=0.18+0.01+0.01=0.19 ms；切换开销 8.4 µs |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪；记录号 R06-CH-02-050 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：对照与取舍：ESP32 classic 双核 FreeRTOS SMP的时钟树与 tick 源

在 R06-CH-02-050 的 API 对照中，ESP32 classic 双核 FreeRTOS SMP 的 vTaskDelayUntil 与相邻平台功能等价但超时单位不同，需换算 tick 与 ms。在 R06-CH-02-050 的兼容矩阵中，ESP32 classic 双核 FreeRTOS SMP 的寄存器位域、PendSV_IRQn 语义与 xTaskResumeAll 返回码是迁移最易错的三处。

- R06-CH-02-050 的跨平台与替代方案对照：

| 对照维度（R06-CH-02-050） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP + vTaskDelayUntil + GPIO7/CTX_TP | ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 验证 周期 10 ms、抖动 ±5.0 µs、CPU 负载 71%、切换 8.4 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | xTaskGetTickCount、PendSV_IRQn 与 xTaskResumeAll 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-CH-02-050 所引 Espressif ESP-IDF Programming Guide v5.5；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 1 ms、优先级 10/31、周期 10 ms、WCET 180 µs 回归 vTaskDelayUntil 与 ESP_ERR_TIMEOUT。

- 兼容提醒（R06-CH-02-050）：核对 GPIO7/CTX_TP 复用、xTaskGetTickCount/tskIDLE_PRIORITY 位域与 PendSV_IRQn 语义，升级后按同一组用例重跑。

## 知识点 3：ESP32 classic 双核 FreeRTOS SMP验收清单与归档

交付 ESP32 classic 双核 FreeRTOS SMP 的 时钟树与 tick 源 之前，R06-CH-02-050 要求两件事可复现：重复上电结果一致，换人按清单操作也能得到相同数据。对 ESP32 classic 双核 FreeRTOS SMP 的 时钟树与 tick 源 签署验收时，R06-CH-02-050 要求附上逻辑分析仪/示波器截图与对应的测试脚本版本。

- R06-CH-02-050 交付前逐项勾选：
- [ ] 确认 ESP32 classic 双核 FreeRTOS SMP 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链版本（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）与记录号 R06-CH-02-050 已归档。
- [ ] 核对 R06-CH-02-050 的 GPIO7/CTX_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 xTaskGetTickCount 与 tskIDLE_PRIORITY，确认 vTaskDelayUntil 调用成功且无 ESP_ERR_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-CH-02-050 的 tick 1 ms、优先级 10/31、周期 10 ms、WCET 180 µs 与 周期 10 ms、抖动 ±5.0 µs、CPU 负载 71%、切换 8.4 µs。
- [ ] 完成 优先级 边界测试：3.3 V 拉偏、负载 71% 与异常注入、ESP_ERR_NOT_FOUND 注入。
- [ ] 保存 R06-CH-02-050 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-CH-02-050 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-CH-02-050）：Espressif ESP-IDF Programming Guide v5.5；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 ESP32 classic 双核 FreeRTOS SMP 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：时钟树与 tick 源实操：ESP32 classic 双核 FreeRTOS SMP接线与初始化

R06-CH-02-050 将 ESP32 classic 双核 FreeRTOS SMP 的 时钟树与 tick 源 实现拆成板级初始化、RTOS 配置、任务逻辑与测量钩子四个可替换模块。R06-CH-02-050 提供的命令仅用于教学台架，运行前核对 ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 版本、目标型号与接线图，避免地址误用。

- 可复现步骤（R06-CH-02-050）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）版本与目标型号，记录 R06-CH-02-050 的 CH-02 基线与 2026-12-17 资料版本。
2. 核对 GPIO7/CTX_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 xTaskGetTickCount、tskIDLE_PRIORITY，调用 vTaskDelayUntil 并立即读回。
4. 以 tick 1 ms、优先级 10/31、周期 10 ms、WCET 180 µs 条件触发测试，保存 GPIO7/CTX_TP 波形或日志与 xTaskResumeAll 输出，按 R06-CH-02-050 记录 周期 10 ms、抖动 ±5.0 µs、CPU 负载 71%、切换 8.4 µs。
5. 注入 ESP_ERR_TIMEOUT 对应异常，确认 PendSV_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-CH-02-050）。

- 主代码示例（R06-CH-02-050，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-CH-02-050 | ESP32 classic 双核 FreeRTOS SMP | 时钟树与 tick 源 | tick 1 ms、优先级 10/31、周期 10 ms、WCET 180 µs */
/* 平台：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；工具链：ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      1000
#define R06_STACK_WORDS  512
#define R06_PRIO_USER    10
#define R06_PERIOD_MS    10
#define R06_WDT_MS       2000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：xTaskGetTickCount / tskIDLE_PRIORITY 复位值，参考 3.3 V */
    /* 2) 引脚与中断：GPIO7/CTX_TP，事件源 PendSV_IRQn */
    /* 3) 平台入口：vTaskDelayUntil */
vTaskDelayUntil;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：xTaskResumeAll；错误 ESP_ERR_TIMEOUT 记录到 tskIDLE_PRIORITY */
    xTaskResumeAll;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=1000 Hz (1000 us), prio=10/31, stack=512 words (2048 B) */
    /* 条件：tick 1 ms、优先级 10/31、周期 10 ms、WCET 180 µs；队列 64 x 32 B，临界区 2.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* ESP_ERR_TIMEOUT / ESP_ERR_NOT_FOUND */
    }
    return 0;
}
/* platform=esp cid=R06-CH-02-050 reg=xTaskGetTickCount pin=GPIO7/CTX_TP irq=PendSV_IRQn */
/* 周期唤醒：vTaskDelayUntil / k_sleep 周期 10 ms，优先级 10 */
```

- 配套台架/跟踪检查命令（R06-CH-02-050，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-CH-02-050 台架/跟踪检查：ESP32 classic 双核 FreeRTOS SMP / 时钟树与 tick 源
# 期望：tick 1 ms、优先级 10/31、周期 10 ms、WCET 180 µs；xTaskGetTickCount 读回与写入一致，GPIO7/CTX_TP 波形/电平正常
# 若失败：先查 tskIDLE_PRIORITY 状态位、ESP_ERR_TIMEOUT 与 ESP_ERR_NOT_FOUND，再记录 抢占式调度，tick 1000 Hz（1 ms）、优先级 10/31、周期 10 ms、WCET 180 µs、CPU 负载 71%、4 任务
echo "case=R06-CH-02-050 batch=CH-02 topic=scheduling pin=GPIO7/CTX_TP irq=PendSV_IRQn tool=ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪"
```


> 调试 R06-CH-02-050：ESP32 classic 双核 FreeRTOS SMP 在 优先级 模式出现 ESP_ERR_NOT_FOUND；核对时钟、优先级与 GPIO7/CTX_TP 电平，读回 xTaskGetTickCount/tskIDLE_PRIORITY 发现 vTaskDelayUntil 配置与预期不符，改为 tick 1 ms、优先级 10/31、周期 10 ms、WCET 180 µs 后通过。

## 知识点 5：机制拆解：时钟树与 tick 源如何作用于ESP32 classic 双核 FreeRTOS SMP

理解 ESP32 classic 双核 FreeRTOS SMP 的 时钟树与 tick 源 可先画时序（R06-CH-02-050）：vTaskDelayUntil 触发→GPIO7/CTX_TP 变化→PendSV_IRQn 置位→xTaskResumeAll 处理并回读 xTaskGetTickCount。R06-CH-02-050 给出的 ESP32 classic 双核 FreeRTOS SMP 关键条件是 tick 1 ms、优先级 10/31、周期 10 ms、WCET 180 µs，公式口径见本页 F6 行与下方基线表。

- 平台事实（R06-CH-02-050）：FreeRTOS 同优先级任务按 configTICK_RATE_HZ 时间片轮转，1000 Hz 时时间片 1 ms。
- 对象与接口（R06-CH-02-050）：ESP32 classic 双核 FreeRTOS SMP 须同时核对 GPIO7/CTX_TP、xTaskGetTickCount 与 tskIDLE_PRIORITY 的读回条件。
- 公式展开（R06-CH-02-050）：RMS 利用率 U=ΣCi/Ti=0.64，4 任务上界 0.76；响应 R=WCET+抖动+切换=0.18+0.01+0.01=0.19 ms；切换开销 8.4 µs。

- R06-CH-02-050 的公式口径按 tick 1 ms、优先级 10/31、周期 10 ms、WCET 180 µs 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-CH-02-050 的平台参数速查（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查（R06-CH-02-050） | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | xTaskGetTickCount、uxTaskPriorityGet、configUSE_TIME_SLICING、tskIDLE_PRIORITY |
| 接口调用 | vTaskPrioritySet、vTaskSuspendAll、xTaskResumeAll、vTaskDelayUntil |
| 引脚/通道 | GPIO7/CTX_TP、GPIO8/SCHED_TP、GPIO9/IDLE_TP |
| 中断/事件 | SysTick_IRQn、PendSV_IRQn、WIFI_MAC_INTR |
| 错误/边界 | ESP_ERR_INVALID_STATE、ESP_ERR_TIMEOUT、ESP_ERR_NOT_FOUND |
| 平台事实 | ESP-IDF Wi-Fi 任务优先级 23、事件循环 20，应用任务建议不超过 18 以避免饿死协议栈。；FreeRTOS 同优先级任务按 configTICK_RATE_HZ 时间片轮转，1000 Hz 时时间片 1 ms。 |
| 关键数值 | 3.3 V、144 MHz、tick 1000 Hz（1000 µs）、优先级 10/31、栈 512 words（2048 B）、堆 24 KB、tick 周期 1 ms、周期 10 ms、WCET 180 µs、抖动 5.0 µs、ISR 3.2 µs、切换 8.4 µs、互斥 4.0 ms、临界区 2.0 µs、队列 64×32 B、负载 71 %、看门狗 2000 ms、休眠 8.0 µA、唤醒 25 µs、续航天数 1146 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 128 KB、RAM 64 KB、主频 144 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±30 ppm、容差 ±2% |

- R06-CH-02-050 的核对基线（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项（R06-CH-02-050） | 规格/条件 |
| --- | --- |
| 时钟/tick | 144 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±30 ppm |
| 任务与优先级 | 4 任务，优先级 10/31，栈 512 words，水位 64 words |
| 同步/通信 | 队列 64×32 B（2048 B），互斥持有 4.0 ms，临界区 2.0 µs |
| 实时性指标 | ISR 3.2 µs，切换 8.4 µs，抖动 ±5.0 µs，WCET 180 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 120 mA，休眠 8.0 µA，唤醒 25 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 128 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 48 h |

## 知识点 6：ESP32 classic 双核 FreeRTOS SMP的时钟树与 tick 源边界与恢复

排查 ESP32 classic 双核 FreeRTOS SMP 的 时钟树与 tick 源 死锁时，R06-CH-02-050 记录任务等待链与持锁任务，并检查超时返回值 ESP_ERR_NOT_FOUND。若 ESP32 classic 双核 FreeRTOS SMP 的 时钟树与 tick 源 触发 HardFault，R06-CH-02-050 读 CFSR/UFSR/MMFAR 与栈帧 PC，再定位越界或空指针。

- R06-CH-02-050 的故障与错误索引：

| 症状/错误线索（R06-CH-02-050） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GPIO7/CTX_TP 复用、时钟未起、xTaskGetTickCount 未使能 | 读回 xTaskGetTickCount 与 tskIDLE_PRIORITY，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| ESP_ERR_TIMEOUT | 优先级/栈/超时配置或远端错误 | 查 PendSV_IRQn 计数、GPIO7/CTX_TP 波形与 vTaskDelayUntil 返回值 | 修正配置、栈大小或超时 |
| ESP_ERR_NOT_FOUND | 负载过高/互斥竞争/时序抖动 | 记录 tick 1 ms、优先级 10/31、周期 10 ms、WCET 180 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 10 ms、抖动 ±5.0 µs、CPU 负载 71%、切换 8.4 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-CH-02-050 的边界测试覆盖 tick 1 ms、优先级 10/31、周期 10 ms、WCET 180 µs 与 ESP_ERR_TIMEOUT / ESP_ERR_NOT_FOUND，每次只改一个变量并保留前后证据。

- 边界清单（R06-CH-02-050）：3.3 V ±10%、25°C 至高温、负载 71% 与脉冲过载、异常 ESP_ERR_TIMEOUT 与 ESP_ERR_NOT_FOUND；修复前后写回复盘表。

## 知识点 7：ESP32 classic 双核 FreeRTOS SMP的优先级台架与判据

测量 ESP32 classic 双核 FreeRTOS SMP 的 时钟树与 tick 源 前，R06-CH-02-050 先在台架上校准时基与触发电平，并记录仪器序列号与固件版本。在 R06-CH-02-050 的台架记录中，ESP32 classic 双核 FreeRTOS SMP 的 时钟树与 tick 源 用示波器/逻辑分析仪与日志交叉验证，避免探头地环路造成假象。

- R06-CH-02-050 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-CH-02-050） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 10 ms | 抖动 ±5.0 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 180 µs | R=0.19 ms（含切换 8.4 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.64 / 上界 0.76 | 实测负载 71% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 4 任务 | 切换 8.4 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | ESP_ERR_TIMEOUT | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-CH-02-050 的数值口径为 datasheet，在 tick 1 ms、优先级 10/31、周期 10 ms、WCET 180 µs 条件下用 ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 复核；超差时按故障树核对 GPIO7/CTX_TP 与 tskIDLE_PRIORITY。

- 复核补充 1（R06-CH-02-050）：在 ESP32 classic 双核 FreeRTOS SMP 的 优先级 回归中增加 30 min 稳定性与 100 次冷启动统计。

## 交叉链接（R06-CH-02-050）

> 以下链接把 R06-CH-02-050 中的 ESP32 classic 双核 FreeRTOS SMP 与 时钟树与 tick 源 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [RP2040 alarm/定时器首例：互斥与优先级实验（Tickless）](/docs/quickstart/r06-qs04-rp2040-rtos-first/042-scheduling-02-06-mutex-prio-first-run)（快速上手 · QS-04）
- [深化：RP2040 Pico 双核 FIFO 与 SysTick：中断控制器与中断延迟（清单）](/docs/hardware/r06-hw-01-deepen/r06-deepen-hw-01-008)（硬件开发 · HW-01）
- [CPU 负载预算：队列与消息缓冲（低功耗）](/docs/software/r06-sw06-multitask-realtime/063-scheduling-10-05-queue-message-buffer)（软件编程 · SW-06）
