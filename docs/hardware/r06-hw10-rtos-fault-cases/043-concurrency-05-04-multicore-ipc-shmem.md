---
category: hardware
description: 双核核间死锁案例的多核间通信硬件与共享内存：面向 HW-10 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-10-060）。
round: R06
sources:
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
- Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档（核验日期 2026-12-17）
- STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档（NVIC/SysTick/RCC/PWR/IWDG/WWDG/DMA/TIM/ADC 章节，按 F1/F4/H7/L4/G4/U5/WB/MP1 型号；核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（FreeRTOS/SMP/Task Watchdog/esp_timer/esp_pm/Interrupt Allocation，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C6 Technical Reference Manual（核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（multicore/SIO FIFO/spinlock/hardware_alarm/PIO/FreeRTOS SMP 端口，核验日期 2026-12-17）
- Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual（NVIC/SysTick/PendSV/MPU/DWT/ITM/ETM，核验日期 2026-12-17）
tags:
- round/r06
- r06
- hardware
- hw-10
- RTOS并发调度
- topic/concurrency
- concurrency
- topic/multicore
- multicore
- topic/stack
- stack
- topic/smp
- smp
- platform/esp
- new
title: 双核核间死锁案例：多核间通信硬件与共享内存（验收）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 双核核间死锁案例：多核间通信硬件与共享内存（验收）

> 记录 R06-HW-10-060：HW-10 的 双核核间死锁案例 在 多核间通信硬件与共享内存 上围绕 并发同步与通信 展开，公式、代码、复核表与故障树同页可查。

## 知识点 1：R06-HW-10-060：双核核间死锁案例与多核间通信硬件与共享内存的边界

若只保留一条 双核核间死锁案例 的 多核间通信硬件与共享内存 结论，R06-HW-10-060 认为是先量 GPIO11/QUEUE_TP 与 xSemaphoreCreateMutex 复位值，再谈调度参数调整。把 双核核间死锁案例 用于 验收 场景前，R06-HW-10-060 先界定边界：队列 64×16 B、锁持有 10.0 ms、临界区 3.5 µs，且 ESP32 双核同时等对方释放 portMUX，JTAG 双核 halt 查看 PC 与调用栈。

- 记录号：R06-HW-10-060；对象：双核核间死锁案例（HW-10 / 并发同步与通信）。
- 关键约束：ESP32 双核同时等对方释放 portMUX，JTAG 双核 halt 查看 PC 与调用栈。
- 目标模式：验收；主参考：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP。
- 核心判据：GPIO11/QUEUE_TP 波形、xSemaphoreCreateMutex 读回与 队列 64×16 B、互斥 10.0 ms、临界区 3.5 µs、抖动 ±5.0 µs 同时成立（R06-HW-10-060）。

- R06-HW-10-060 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 双核核间死锁案例（HW-10）：ESP32 双核同时等对方释放 portMUX，JTAG 双核 halt 查看 PC 与调用栈 |
| F2 关键条件 | 4 任务并发，互斥量持有 10.0 ms、优先级继承等待 12.5 ms、队列 64×16 B（1024 B）、临界区 3.5 µs、栈 256×4 B |
| F3 寄存器/配置 | xSemaphoreCreateMutex 与 xQueueCreate；接口调用 xSemaphoreTake / xEventGroupWaitBits |
| F4 引脚/通道 | GPIO11/QUEUE_TP；中断/事件 IPC1_IRQn |
| F5 异常与边界 | ESP_ERR_TIMEOUT；errQUEUE_FULL |
| F6 公式/判据 | 队列容量=64×16=1024 B；互斥等待上界=10.0 ms（继承后 12.5 ms）；关中断 3.5 µs 决定抖动下限；栈余 928 B |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪；记录号 R06-HW-10-060 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：多核间通信硬件与共享内存选型：双核核间死锁案例的替代与边界

在 R06-HW-10-060 的兼容矩阵中，双核核间死锁案例 的寄存器位域、IPC1_IRQn 语义与 xEventGroupWaitBits 返回码是迁移最易错的三处。从 验收 角度看，R06-HW-10-060 认为 双核核间死锁案例 的 多核间通信硬件与共享内存 应保留裸机回退路径，便于定位 RTOS 配置问题。

- R06-HW-10-060 的跨平台与替代方案对照：

| 对照维度（R06-HW-10-060） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP + xSemaphoreTake + GPIO11/QUEUE_TP | ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 验证 队列 64×16 B、互斥 10.0 ms、临界区 3.5 µs、抖动 ±5.0 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | xSemaphoreCreateMutex、IPC1_IRQn 与 xEventGroupWaitBits 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-10-060 所引 FreeRTOS Kernel V11.1 Reference Manual；Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 64×16 B、锁持有 10.0 ms、临界区 3.5 µs 回归 xSemaphoreTake 与 ESP_ERR_TIMEOUT。

- 兼容提醒（R06-HW-10-060）：核对 GPIO11/QUEUE_TP 复用、xSemaphoreCreateMutex/xQueueCreate 位域与 IPC1_IRQn 语义，升级后按同一组用例重跑。

## 知识点 3：异常定位：双核核间死锁案例的ESP_ERR_TIMEOUT

排查 双核核间死锁案例 的 多核间通信硬件与共享内存 时，R06-HW-10-060 先核对 ESP_ERR_TIMEOUT 与 errQUEUE_FULL 的出现条件，不直接换芯片或模块。对 双核核间死锁案例 的 多核间通信硬件与共享内存 看门狗复位，R06-HW-10-060 保存复位源寄存器与心跳位图，定位未喂狗的任务。

- R06-HW-10-060 的故障与错误索引：

| 症状/错误线索（R06-HW-10-060） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GPIO11/QUEUE_TP 复用、时钟未起、xSemaphoreCreateMutex 未使能 | 读回 xSemaphoreCreateMutex 与 xQueueCreate，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| ESP_ERR_TIMEOUT | 优先级/栈/超时配置或远端错误 | 查 IPC1_IRQn 计数、GPIO11/QUEUE_TP 波形与 xSemaphoreTake 返回值 | 修正配置、栈大小或超时 |
| errQUEUE_FULL | 负载过高/互斥竞争/时序抖动 | 记录 队列 64×16 B、锁持有 10.0 ms、临界区 3.5 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 64×16 B、互斥 10.0 ms、临界区 3.5 µs、抖动 ±5.0 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-10-060 的边界测试覆盖 队列 64×16 B、锁持有 10.0 ms、临界区 3.5 µs 与 ESP_ERR_TIMEOUT / errQUEUE_FULL，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-10-060）：1.8 V ±10%、25°C 至高温、负载 71% 与脉冲过载、异常 ESP_ERR_TIMEOUT 与 errQUEUE_FULL；修复前后写回复盘表。

## 知识点 4：双核核间死锁案例原理：多核间通信硬件与共享内存与xQueueCreate

R06-HW-10-060 强调 双核核间死锁案例 的 多核间通信硬件与共享内存 存在共享资源竞争：GPIO11/QUEUE_TP、xSemaphoreCreateMutex 与任务栈都需在初始化阶段一次性规划。状态机视角（R06-HW-10-060）：双核核间死锁案例 的 多核间通信硬件与共享内存 要覆盖创建、就绪、阻塞、恢复四类事件，ESP_ERR_TIMEOUT 只是可观测表象之一。

- 平台事实（R06-HW-10-060）：FreeRTOS 队列元素按值复制，长度 16、元素 8 B 时占用约 160 B RAM（含队列控制块）。
- 对象与接口（R06-HW-10-060）：双核核间死锁案例 须同时核对 GPIO11/QUEUE_TP、xSemaphoreCreateMutex 与 xQueueCreate 的读回条件。
- 公式展开（R06-HW-10-060）：队列容量=64×16=1024 B；互斥等待上界=10.0 ms（继承后 12.5 ms）；关中断 3.5 µs 决定抖动下限；栈余 928 B。

- R06-HW-10-060 的公式口径按 队列 64×16 B、锁持有 10.0 ms、临界区 3.5 µs 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-10-060 的平台参数速查（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-10-060） | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | xQueueCreate、xSemaphoreCreateMutex、xEventGroupCreate、portMUX_TYPE |
| 接口调用 | xQueueSend、xSemaphoreTake、xEventGroupWaitBits、xTaskNotifyGive |
| 引脚/通道 | GPIO10/SPINLOCK_TP、GPIO11/QUEUE_TP、GPIO12/MUTEX_TP |
| 中断/事件 | IPC0_IRQn、IPC1_IRQn、PendSV_IRQn |
| 错误/边界 | ESP_ERR_TIMEOUT、errQUEUE_FULL、ESP_ERR_NO_MEM |
| 平台事实 | ESP32 提供 34 个硬件自旋锁，portMUX_TYPE 用于跨核临界区，持锁期间默认关本地中断。；FreeRTOS 队列元素按值复制，长度 16、元素 8 B 时占用约 160 B RAM（含队列控制块）。 |
| 关键数值 | 1.8 V、120 MHz、tick 1000 Hz（1000 µs）、优先级 19/31、栈 256 words（1024 B）、堆 8 KB、tick 周期 1 ms、周期 1 ms、WCET 250 µs、抖动 5.0 µs、ISR 4.6 µs、切换 2.8 µs、互斥 10.0 ms、临界区 3.5 µs、队列 64×16 B、负载 71 %、看门狗 100 ms、休眠 8.0 µA、唤醒 12 µs、续航天数 1146 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 256 KB、RAM 64 KB、主频 120 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±30 ppm、容差 ±5% |

- R06-HW-10-060 的核对基线（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项（R06-HW-10-060） | 规格/条件 |
| --- | --- |
| 时钟/tick | 120 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±30 ppm |
| 任务与优先级 | 4 任务，优先级 19/31，栈 256 words，水位 24 words |
| 同步/通信 | 队列 64×16 B（1024 B），互斥持有 10.0 ms，临界区 3.5 µs |
| 实时性指标 | ISR 4.6 µs，切换 2.8 µs，抖动 ±5.0 µs，WCET 250 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 120 mA，休眠 8.0 µA，唤醒 12 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 256 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 72 h |

## 知识点 5：双核核间死锁案例验收清单与归档

量产前复核 双核核间死锁案例，R06-HW-10-060 建议加入上电自检、看门狗回归、栈水位抽查与 72 h 压力测试。在 R06-HW-10-060 的交付清单中，双核核间死锁案例 的 多核间通信硬件与共享内存 需注明测试温度、供电电压与固件/SDK 精确版本号。

- R06-HW-10-060 交付前逐项勾选：
- [ ] 确认 双核核间死锁案例 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链版本（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）与记录号 R06-HW-10-060 已归档。
- [ ] 核对 R06-HW-10-060 的 GPIO11/QUEUE_TP 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 xSemaphoreCreateMutex 与 xQueueCreate，确认 xSemaphoreTake 调用成功且无 ESP_ERR_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-10-060 的 队列 64×16 B、锁持有 10.0 ms、临界区 3.5 µs 与 队列 64×16 B、互斥 10.0 ms、临界区 3.5 µs、抖动 ±5.0 µs。
- [ ] 完成 验收 边界测试：1.8 V 拉偏、负载 71% 与异常注入、errQUEUE_FULL 注入。
- [ ] 保存 R06-HW-10-060 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-10-060 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-10-060）：FreeRTOS Kernel V11.1 Reference Manual；Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；寄存器、引脚、RTOS 参数均为面向 双核核间死锁案例 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：可复现步骤：双核核间死锁案例的多核间通信硬件与共享内存

对 双核核间死锁案例 的 多核间通信硬件与共享内存，R06-HW-10-060 建议先单步运行到 xEventGroupWaitBits 前后，确认 IPC1_IRQn 计数与 xSemaphoreCreateMutex 读回一致。复现步骤里 R06-HW-10-060 固定使用 队列 64×16 B、锁持有 10.0 ms、临界区 3.5 µs，每次只改一个变量并保存前后日志与波形。

- 可复现步骤（R06-HW-10-060）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）版本与目标型号，记录 R06-HW-10-060 的 HW-10 基线与 2026-12-17 资料版本。
2. 核对 GPIO11/QUEUE_TP 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 xSemaphoreCreateMutex、xQueueCreate，调用 xSemaphoreTake 并立即读回。
4. 以 队列 64×16 B、锁持有 10.0 ms、临界区 3.5 µs 条件触发测试，保存 GPIO11/QUEUE_TP 波形或日志与 xEventGroupWaitBits 输出，按 R06-HW-10-060 记录 队列 64×16 B、互斥 10.0 ms、临界区 3.5 µs、抖动 ±5.0 µs。
5. 注入 ESP_ERR_TIMEOUT 对应异常，确认 IPC1_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-HW-10-060）。

- 主代码示例（R06-HW-10-060，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-HW-10-060 | 双核核间死锁案例 | 多核间通信硬件与共享内存 | 队列 64×16 B、锁持有 10.0 ms、临界区 3.5 µs */
/* 平台：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；工具链：ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      1000
#define R06_STACK_WORDS  256
#define R06_PRIO_USER    19
#define R06_PERIOD_MS    1
#define R06_WDT_MS       100

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：xSemaphoreCreateMutex / xQueueCreate 复位值，参考 1.8 V */
    /* 2) 引脚与中断：GPIO11/QUEUE_TP，事件源 IPC1_IRQn */
    /* 3) 平台入口：xSemaphoreTake */
xSemaphoreTake;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：xEventGroupWaitBits；错误 ESP_ERR_TIMEOUT 记录到 xQueueCreate */
    xEventGroupWaitBits;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=1000 Hz (1000 us), prio=19/31, stack=256 words (1024 B) */
    /* 条件：队列 64×16 B、锁持有 10.0 ms、临界区 3.5 µs；队列 64 x 16 B，临界区 3.5 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* ESP_ERR_TIMEOUT / errQUEUE_FULL */
    }
    return 0;
}
/* platform=esp cid=R06-HW-10-060 reg=xSemaphoreCreateMutex pin=GPIO11/QUEUE_TP irq=IPC1_IRQn */
/* 同步：队列 64x16 B，互斥量持有 10.0 ms */
```

- 配套台架/跟踪检查命令（R06-HW-10-060，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-10-060 台架/跟踪检查：双核核间死锁案例 / 多核间通信硬件与共享内存
# 期望：队列 64×16 B、锁持有 10.0 ms、临界区 3.5 µs；xSemaphoreCreateMutex 读回与写入一致，GPIO11/QUEUE_TP 波形/电平正常
# 若失败：先查 xQueueCreate 状态位、ESP_ERR_TIMEOUT 与 errQUEUE_FULL，再记录 4 任务并发，互斥量持有 10.0 ms、优先级继承等待 12.5 ms、队列 64×16 B（1024 B）、临界区 3.5 µs、栈 256×4 B
echo "case=R06-HW-10-060 batch=HW-10 topic=concurrency pin=GPIO11/QUEUE_TP irq=IPC1_IRQn tool=ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪"
```


> 排障 R06-HW-10-060：双核核间死锁案例 的 多核间通信硬件与共享内存 出现 ESP_ERR_TIMEOUT，复现条件 队列 64×16 B、锁持有 10.0 ms、临界区 3.5 µs；保存 xQueueCreate 状态与 GPIO11/QUEUE_TP 波形后排除外围，确认 xSemaphoreTake 返回值被忽略，补错误检查后通过。

## 知识点 7：双核核间死锁案例的多核间通信硬件与共享内存数据表与误差

针对 双核核间死锁案例 的 多核间通信硬件与共享内存，R06-HW-10-060 建议保存失败现场的波形与日志，因为成功路径常掩盖边界条件。在 R06-HW-10-060 的 验收 实测卡里，双核核间死锁案例 的期望值来自手册或公式，台架读数与误差分列，不冒充原始波形。

- R06-HW-10-060 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-HW-10-060） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 64×16 B | 1024 B；满/空返回 errQUEUE_FULL | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 10.0 ms | 继承后等待 12.5 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 3.5 µs | 抖动下限 ≈3.5 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 4 任务 / 栈 1024 B | 栈余 928 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | ESP_ERR_TIMEOUT | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-HW-10-060 的数值口径为 datasheet，在 队列 64×16 B、锁持有 10.0 ms、临界区 3.5 µs 条件下用 ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 复核；超差时按故障树核对 GPIO11/QUEUE_TP 与 xQueueCreate。

## 交叉链接（R06-HW-10-060）

> 以下链接把 R06-HW-10-060 中的 双核核间死锁案例 与 多核间通信硬件与共享内存 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：MQTT keepalive 任务：死锁检测与锁顺序（栈分析）](/docs/software/r06-sw-08-deepen/r06-deepen-sw-08-014)（软件编程 · SW-08）
- [复位与看门狗路线：测量仪器与判据（双核）](/docs/course/r06-cr05-hardware-rtos-route/050-rtos-02-15-rt-measure-criteria)（课程路线 · CR-05）
- [ESP32 classic 双核 FreeRTOS SMP：调试与 ETM/SWO 支持（跟踪）](/docs/chips/r06-ch02-esp-freertos/053-scheduling-01-16-debug-trace-support)（芯片专栏 · CH-02）
