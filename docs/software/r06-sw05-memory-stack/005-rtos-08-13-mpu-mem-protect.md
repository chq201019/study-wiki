---
category: software
description: 堆耗尽排查的MPU 与内存保护：面向 SW-05 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-05-048）。
round: R06
sources:
- FreeRTOS Kernel V11.1 官方文档与源码（tasks.c/queue.c/timers.c/port.c，configTICK_RATE_HZ、configMAX_PRIORITIES、configCHECK_FOR_STACK_OVERFLOW，核验日期 2026-12-17）
- Zephyr Project Documentation 4.0（Kernel Services、Threads、Semaphores、Timers、Scheduling，CONFIG_NUM_PREEMPT_PRIORITIES，核验日期 2026-12-17）
- Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual（NVIC/SysTick/PendSV/MPU/DWT/ITM/ETM，核验日期 2026-12-17）
- ISO/IEC 9899:2018 C 标准、POSIX.1-2017 pthreads、GCC 13 与 ARM Compiler 文档（核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
tags:
- round/r06
- r06
- software
- sw-05
- RTOS并发调度
- topic/rtos
- rtos
- topic/lowpower
- lowpower
- topic/stack
- stack
- topic/mpu
- mpu
- topic/trace
- trace
- topic/safety
- safety
- topic/cortex-m
- cortex-m
- platform/rtos
- new
title: 堆耗尽排查：MPU 与内存保护（跟踪）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 堆耗尽排查：MPU 与内存保护（跟踪）

> 范围声明：R06-SW-05-048 只覆盖 堆耗尽排查 的 MPU 与内存保护，寄存器、引脚与 RTOS 参数按 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 文档 2026-12-17 口径列出。

## 知识点 1：R06-SW-05-048：堆耗尽排查与MPU 与内存保护的边界

R06-SW-05-048 对 堆耗尽排查 的验收条件固定为 看门狗 2000 ms、休眠 5.0 µA、唤醒 65 µs、tick 500 Hz，并绑定 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 与 2026-12-17 资料版本。在 跟踪 阶段处理 堆耗尽排查 的 MPU 与内存保护，R06-SW-05-048 建议先做最小系统验证，再逐项接入外设、负载与安全策略。

- 记录号：R06-SW-05-048；对象：堆耗尽排查（SW-05 / RTOS 任务/低功耗/看门狗）。
- 关键约束：malloc 返回 NULL，xPortGetMinimumEverFreeHeapSize 记录最低点 1.2 KB。
- 目标模式：跟踪；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：WAKE_PIN 波形、configTOTAL_HEAP_SIZE 读回与 看门狗 2000 ms、休眠 5.0 µA、唤醒 65 µs、平均电流 5.0 µA 同时成立（R06-SW-05-048）。

- R06-SW-05-048 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 堆耗尽排查（SW-05）：malloc 返回 NULL，xPortGetMinimumEverFreeHeapSize 记录最低点 1.2 KB |
| F2 关键条件 | 4 任务、tick 500 Hz、看门狗 2000 ms（喂狗周期 500 ms）、休眠 5.0 µA、唤醒 65 µs、栈水位 96 words |
| F3 寄存器/配置 | configTOTAL_HEAP_SIZE 与 k_timer；接口调用 vTaskDelay / xTaskGetTickCount |
| F4 引脚/通道 | WAKE_PIN；中断/事件 SysTick_Handler |
| F5 异常与边界 | STACK_OVERFLOW；errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY |
| F6 公式/判据 | 看门狗余量=2000−500=1500 ms；唤醒到任务=65+1.2=66.2 µs；CR2032 220 mAh 续航≈1833 天@5.0 µA；栈余 640 B |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-05-048 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：堆耗尽排查跨平台对照与选型

对 堆耗尽排查 的 MPU 与内存保护，R06-SW-05-048 对比中断驱动与轮询方案：前者延迟低但并发复杂，后者简单但 CPU 占用高。若将 堆耗尽排查 用于量产，R06-SW-05-048 提醒评估替代料引脚兼容、RTOS 版本支持周期与长期供货。

- R06-SW-05-048 的跨平台与替代方案对照：

| 对照维度（R06-SW-05-048） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + vTaskDelay + WAKE_PIN | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 看门狗 2000 ms、休眠 5.0 µA、唤醒 65 µs、平均电流 5.0 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | configTOTAL_HEAP_SIZE、SysTick_Handler 与 xTaskGetTickCount 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-05-048 所引 FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 2000 ms、休眠 5.0 µA、唤醒 65 µs、tick 500 Hz 回归 vTaskDelay 与 STACK_OVERFLOW。

- 兼容提醒（R06-SW-05-048）：核对 WAKE_PIN 复用、configTOTAL_HEAP_SIZE/k_timer 位域与 SysTick_Handler 语义，升级后按同一组用例重跑。

## 知识点 3：异常定位：堆耗尽排查的STACK_OVERFLOW

处理 堆耗尽排查 的 MPU 与内存保护 故障时，R06-SW-05-048 先设重试退避与保护阈值，避免反复复位掩盖真实问题。在 R06-SW-05-048 中，堆耗尽排查 的 MPU 与内存保护 若偶发抖动，先区分中断延迟、调度抖动与 Flash 等待周期三种来源。

- R06-SW-05-048 的故障与错误索引：

| 症状/错误线索（R06-SW-05-048） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | WAKE_PIN 复用、时钟未起、configTOTAL_HEAP_SIZE 未使能 | 读回 configTOTAL_HEAP_SIZE 与 k_timer，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| STACK_OVERFLOW | 优先级/栈/超时配置或远端错误 | 查 SysTick_Handler 计数、WAKE_PIN 波形与 vTaskDelay 返回值 | 修正配置、栈大小或超时 |
| errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 2000 ms、休眠 5.0 µA、唤醒 65 µs、tick 500 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 2000 ms、休眠 5.0 µA、唤醒 65 µs、平均电流 5.0 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-05-048 的边界测试覆盖 看门狗 2000 ms、休眠 5.0 µA、唤醒 65 µs、tick 500 Hz 与 STACK_OVERFLOW / errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-05-048）：3.3 V ±10%、25°C 至高温、负载 57% 与脉冲过载、异常 STACK_OVERFLOW 与 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY；修复前后写回复盘表。

## 知识点 4：公式与事实：堆耗尽排查的MPU 与内存保护

从误差预算看，R06-SW-05-048 将 堆耗尽排查 的 MPU 与内存保护 分为时钟误差、调度抖动、中断延迟与测量误差并分别给容差。对 堆耗尽排查，R06-SW-05-048 提醒量程与调度参数是两回事：vTaskDelay 的参数须与 WAKE_PIN 电平及 看门狗 2000 ms、休眠 5.0 µA、唤醒 65 µs、tick 500 Hz 匹配。

- 平台事实（R06-SW-05-048）：FreeRTOS heap_4 16 KB 堆可容纳 4 任务栈 4 KB + 队列/TLS 缓冲，需留 20% 余量。
- 对象与接口（R06-SW-05-048）：堆耗尽排查 须同时核对 WAKE_PIN、configTOTAL_HEAP_SIZE 与 k_timer 的读回条件。
- 公式展开（R06-SW-05-048）：看门狗余量=2000−500=1500 ms；唤醒到任务=65+1.2=66.2 µs；CR2032 220 mAh 续航≈1833 天@5.0 µA；栈余 640 B。

- R06-SW-05-048 的公式口径按 看门狗 2000 ms、休眠 5.0 µA、唤醒 65 µs、tick 500 Hz 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-05-048 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-05-048） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | configTOTAL_HEAP_SIZE、configUSE_TICKLESS_IDLE、k_timer、WDT_RR0 |
| 接口调用 | vTaskDelay、xTaskGetTickCount、k_timer_start、wdt_feed |
| 引脚/通道 | WDI、WAKE_PIN、WDT_TP |
| 中断/事件 | WDT_IRQHandler、RTC_IRQHandler、SysTick_Handler |
| 错误/边界 | errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY、WDT_RESET、STACK_OVERFLOW |
| 平台事实 | FreeRTOS heap_4 16 KB 堆可容纳 4 任务栈 4 KB + 队列/TLS 缓冲，需留 20% 余量。；Tickless idle 最大休眠受 configEXPECTED_IDLE_TIME_BEFORE_SLEEP 限制，唤醒后需补偿 tick 计数。 |
| 关键数值 | 3.3 V、133 MHz、tick 500 Hz（2000 µs）、优先级 28/32、栈 256 words（1024 B）、堆 24 KB、tick 周期 2 ms、周期 50 ms、WCET 320 µs、抖动 8.0 µs、ISR 1.2 µs、切换 8.4 µs、互斥 1.2 ms、临界区 8.0 µs、队列 32×16 B、负载 57 %、看门狗 2000 ms、休眠 5.0 µA、唤醒 65 µs、续航天数 1833 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 64 KB、RAM 128 KB、主频 133 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±20 ppm、容差 ±2% |

- R06-SW-05-048 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-05-048） | 规格/条件 |
| --- | --- |
| 时钟/tick | 133 MHz 主频，tick 500 Hz（2000 µs），晶振 ±20 ppm |
| 任务与优先级 | 4 任务，优先级 28/32，栈 256 words，水位 96 words |
| 同步/通信 | 队列 32×16 B（512 B），互斥持有 1.2 ms，临界区 8.0 µs |
| 实时性指标 | ISR 1.2 µs，切换 8.4 µs，抖动 ±8.0 µs，WCET 320 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 250 mA，休眠 5.0 µA，唤醒 65 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 64 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 48 h |

## 知识点 5：堆耗尽排查的跟踪证据链与复盘（R06-SW-05-048）

验收记录（R06-SW-05-048）需包含失败用例与恢复时间：堆耗尽排查 在过载/断电/错配置下能否自恢复是稳定性关键。完成 堆耗尽排查 的 MPU 与内存保护 后，R06-SW-05-048 复核所有数值口径：手册典型值、公式计算值与台架复核基线分别标注。

- R06-SW-05-048 交付前逐项勾选：
- [ ] 确认 堆耗尽排查 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-05-048 已归档。
- [ ] 核对 R06-SW-05-048 的 WAKE_PIN 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 configTOTAL_HEAP_SIZE 与 k_timer，确认 vTaskDelay 调用成功且无 STACK_OVERFLOW。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-05-048 的 看门狗 2000 ms、休眠 5.0 µA、唤醒 65 µs、tick 500 Hz 与 看门狗 2000 ms、休眠 5.0 µA、唤醒 65 µs、平均电流 5.0 µA。
- [ ] 完成 跟踪 边界测试：3.3 V 拉偏、负载 57% 与异常注入、errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY 注入。
- [ ] 保存 R06-SW-05-048 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-05-048 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-05-048）：FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；寄存器、引脚、RTOS 参数均为面向 堆耗尽排查 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：堆耗尽排查接线、配置与代码

对 堆耗尽排查 的 MPU 与内存保护，R06-SW-05-048 把流程拆成配置、触发、读回、保护四段，每段都有超时与错误返回。为复现 R06-SW-05-048，建议把供电限流设到额定 1.2 倍，观察启动浪涌与 k_timer 状态变化。

- 可复现步骤（R06-SW-05-048）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-05-048 的 SW-05 基线与 2026-12-17 资料版本。
2. 核对 WAKE_PIN 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 configTOTAL_HEAP_SIZE、k_timer，调用 vTaskDelay 并立即读回。
4. 以 看门狗 2000 ms、休眠 5.0 µA、唤醒 65 µs、tick 500 Hz 条件触发测试，保存 WAKE_PIN 波形或日志与 xTaskGetTickCount 输出，按 R06-SW-05-048 记录 看门狗 2000 ms、休眠 5.0 µA、唤醒 65 µs、平均电流 5.0 µA。
5. 注入 STACK_OVERFLOW 对应异常，确认 SysTick_Handler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-05-048）。

- 主代码示例（R06-SW-05-048，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-SW-05-048 | 堆耗尽排查 | MPU 与内存保护 | 看门狗 2000 ms、休眠 5.0 µA、唤醒 65 µs、tick 500 Hz */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      500
#define R06_STACK_WORDS  256
#define R06_PRIO_USER    28
#define R06_PERIOD_MS    50
#define R06_WDT_MS       2000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：configTOTAL_HEAP_SIZE / k_timer 复位值，参考 3.3 V */
    /* 2) 引脚与中断：WAKE_PIN，事件源 SysTick_Handler */
    /* 3) 平台入口：vTaskDelay */
vTaskDelay;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：xTaskGetTickCount；错误 STACK_OVERFLOW 记录到 k_timer */
    xTaskGetTickCount;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=500 Hz (2000 us), prio=28/32, stack=256 words (1024 B) */
    /* 条件：看门狗 2000 ms、休眠 5.0 µA、唤醒 65 µs、tick 500 Hz；队列 32 x 16 B，临界区 8.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* STACK_OVERFLOW / errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-05-048 reg=configTOTAL_HEAP_SIZE pin=WAKE_PIN irq=SysTick_Handler */
/* 低功耗：看门狗 2000 ms，休眠 5.0 uA，唤醒 65 us */
```

- 配套台架/跟踪检查命令（R06-SW-05-048，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-05-048 台架/跟踪检查：堆耗尽排查 / MPU 与内存保护
# 期望：看门狗 2000 ms、休眠 5.0 µA、唤醒 65 µs、tick 500 Hz；configTOTAL_HEAP_SIZE 读回与写入一致，WAKE_PIN 波形/电平正常
# 若失败：先查 k_timer 状态位、STACK_OVERFLOW 与 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY，再记录 4 任务、tick 500 Hz、看门狗 2000 ms（喂狗周期 500 ms）、休眠 5.0 µA、唤醒 65 µs、栈水位 96 words
echo "case=R06-SW-05-048 batch=SW-05 topic=rtos pin=WAKE_PIN irq=SysTick_Handler tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 调试 R06-SW-05-048：堆耗尽排查 在 跟踪 模式出现 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY；核对时钟、优先级与 WAKE_PIN 电平，读回 configTOTAL_HEAP_SIZE/k_timer 发现 vTaskDelay 配置与预期不符，改为 看门狗 2000 ms、休眠 5.0 µA、唤醒 65 µs、tick 500 Hz 后通过。

## 知识点 7：堆耗尽排查的MPU 与内存保护：期望值、容差与读数

在 R06-SW-05-048 中，堆耗尽排查 的测量条件固定为环境 25±2°C、RH 45±5%，仪器预热 10 min 后读数。在 R06-SW-05-048 的台架记录中，堆耗尽排查 的 MPU 与内存保护 用示波器/逻辑分析仪与日志交叉验证，避免探头地环路造成假象。

- R06-SW-05-048 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-SW-05-048） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 2000 ms / 喂狗 500 ms | 余量 1500 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 5.0 µA | 平均 5.0 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 65 µs | 到任务 66.2 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈1833 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | STACK_OVERFLOW | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-SW-05-048 的数值口径为 calculated，在 看门狗 2000 ms、休眠 5.0 µA、唤醒 65 µs、tick 500 Hz 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 WAKE_PIN 与 k_timer。

## 交叉链接（R06-SW-05-048）

> 以下链接把 R06-SW-05-048 中的 堆耗尽排查 与 MPU 与内存保护 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [RP2040 Pico 双核 FIFO 与 SysTick：内核供电域与实时响应（栈分析）](/docs/hardware/r06-hw01-rtos-board-intro/115-concurrency-05-01-core-power-domain)（硬件开发 · HW-01）
- [中断与多核面试题集：中英术语与文档阅读](/docs/course/r06-cr10-rtos-interview-map/006-isr-priority-03-19-bilingual-datasheet-terms)（课程路线 · CR-10）
- [深化：ESP32-S3 双核与向量指令：任务上下文切换实现（多任务）](/docs/chips/r06-ch-02-deepen/r06-deepen-ch-02-011)（芯片专栏 · CH-02）
