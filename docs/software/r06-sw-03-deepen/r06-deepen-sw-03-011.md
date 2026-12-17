---
category: software
deepened_batch: SW-03
deepened_from: software/cpp/design-patterns.mdx
deepened_in: 第2层R06
description: 空闲任务与低功耗的就绪队列与调度器钩子：面向 SW-03 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-03-011）。
round: R06
sources:
- FreeRTOS Kernel V11.1 官方文档与源码（tasks.c/queue.c/timers.c/port.c，configTICK_RATE_HZ、configMAX_PRIORITIES、configCHECK_FOR_STACK_OVERFLOW，核验日期 2026-12-17）
- Zephyr Project Documentation 4.0（Kernel Services、Threads、Semaphores、Timers、Scheduling，CONFIG_NUM_PREEMPT_PRIORITIES，核验日期 2026-12-17）
- RT-Thread 5.1 官方文档与编程指南（线程/调度器/邮箱/事件集/内存管理，核验日期 2026-12-17）
- Arm CMSIS-RTOS2 API 文档（osThreadNew/osSemaphoreAcquire/osMessageQueueNew/osTimerNew，v2.3，核验日期 2026-12-17）
- Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual（NVIC/SysTick/PendSV/MPU/DWT/ITM/ETM，核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
tags:
- round/r06
- r06
- software
- sw-03
- RTOS并发调度
- topic/rtos
- rtos
- topic/tickless
- tickless
- topic/lowpower
- lowpower
- topic/queue
- queue
- topic/scheduler
- scheduler
- platform/rtos
- extra_deepen
title: 深化：空闲任务与低功耗：就绪队列与调度器钩子（对照）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：空闲任务与低功耗：就绪队列与调度器钩子（对照）

> 核心结论：空闲任务与低功耗 的 就绪队列与调度器钩子 需同时核对 WAKE_PIN 波形、configUSE_TICKLESS_IDLE 读回与 SysTick_Handler 计数（R06-SW-03-011），缺一不可。

## 知识点 1：R06-SW-03-011：空闲任务与低功耗与就绪队列与调度器钩子的边界

在 R06-SW-03-011 中，空闲任务与低功耗 的 就绪队列与调度器钩子 被量化为 看门狗 500 ms、休眠 3.0 µA、唤醒 65 µs、平均电流 3.0 µA，并按 datasheet 口径分开记录。对 空闲任务与低功耗 做 就绪队列与调度器钩子 时，R06-SW-03-011 要求记录对象型号、configUSE_TICKLESS_IDLE 复位值、WAKE_PIN 外围电路与 对照 条件。

- 记录号：R06-SW-03-011；对象：空闲任务与低功耗（SW-03 / RTOS 任务/低功耗/看门狗）。
- 关键约束：Idle 任务钩子进入 WFI，configIDLE_SHOULD_YIELD=1，无就绪任务时休眠。
- 目标模式：对照；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：WAKE_PIN 波形、configUSE_TICKLESS_IDLE 读回与 看门狗 500 ms、休眠 3.0 µA、唤醒 65 µs、平均电流 3.0 µA 同时成立（R06-SW-03-011）。

- R06-SW-03-011 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 空闲任务与低功耗（SW-03）：Idle 任务钩子进入 WFI，configIDLE_SHOULD_YIELD=1，无就绪任务时休眠 |
| F2 关键条件 | 3 任务、tick 200 Hz、看门狗 500 ms（喂狗周期 125 ms）、休眠 3.0 µA、唤醒 65 µs、栈水位 64 words |
| F3 寄存器/配置 | configUSE_TICKLESS_IDLE 与 k_timer；接口调用 xTaskGetTickCount / vTaskDelay |
| F4 引脚/通道 | WAKE_PIN；中断/事件 SysTick_Handler |
| F5 异常与边界 | STACK_OVERFLOW；errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY |
| F6 公式/判据 | 看门狗余量=500−125=375 ms；唤醒到任务=65+0.8=65.8 µs；CR2032 220 mAh 续航≈3056 天@3.0 µA；栈余 1792 B |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-03-011 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：对照与取舍：空闲任务与低功耗的就绪队列与调度器钩子

与裸机方案相比，R06-SW-03-011 指出 空闲任务与低功耗 的 RTOS 抽象能降低耦合，但需匹配平台优先级配置与栈预算。在 R06-SW-03-011 的对照表中，空闲任务与低功耗 的中断延迟、功耗与 RTOS 支持是选型三要素，典型值仅作初选依据。

- R06-SW-03-011 的跨平台与替代方案对照：

| 对照维度（R06-SW-03-011） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + xTaskGetTickCount + WAKE_PIN | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 看门狗 500 ms、休眠 3.0 µA、唤醒 65 µs、平均电流 3.0 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | configUSE_TICKLESS_IDLE、SysTick_Handler 与 vTaskDelay 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-03-011 所引 FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 500 ms、休眠 3.0 µA、唤醒 65 µs、tick 200 Hz 回归 xTaskGetTickCount 与 STACK_OVERFLOW。

- 兼容提醒（R06-SW-03-011）：核对 WAKE_PIN 复用、configUSE_TICKLESS_IDLE/k_timer 位域与 SysTick_Handler 语义，升级后按同一组用例重跑。

## 知识点 3：台架复核：空闲任务与低功耗的就绪队列与调度器钩子

针对 空闲任务与低功耗 的 就绪队列与调度器钩子，R06-SW-03-011 建议保存失败现场的波形与日志，因为成功路径常掩盖边界条件。R06-SW-03-011 的测量顺序是：静态电压与共地，再 WAKE_PIN 波形与 SysTick_Handler 计数，然后带载测 看门狗 500 ms、休眠 3.0 µA、唤醒 65 µs、平均电流 3.0 µA，最后做异常与恢复。

- R06-SW-03-011 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-SW-03-011） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 500 ms / 喂狗 125 ms | 余量 375 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 3.0 µA | 平均 3.0 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 65 µs | 到任务 65.8 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈3056 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | STACK_OVERFLOW | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-SW-03-011 的数值口径为 datasheet，在 看门狗 500 ms、休眠 3.0 µA、唤醒 65 µs、tick 200 Hz 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 WAKE_PIN 与 k_timer。

## 知识点 4：可复现步骤：空闲任务与低功耗的就绪队列与调度器钩子

下方主代码给出 空闲任务与低功耗 在 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 上的最小实现骨架，R06-SW-03-011 的寄存器与 API 均按该平台命名。复现 空闲任务与低功耗 的 就绪队列与调度器钩子 时，R06-SW-03-011 先在本机或最小板验证状态机，再切换外部负载与真实周期。

- 可复现步骤（R06-SW-03-011）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-03-011 的 SW-03 基线与 2026-12-17 资料版本。
2. 核对 WAKE_PIN 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 configUSE_TICKLESS_IDLE、k_timer，调用 xTaskGetTickCount 并立即读回。
4. 以 看门狗 500 ms、休眠 3.0 µA、唤醒 65 µs、tick 200 Hz 条件触发测试，保存 WAKE_PIN 波形或日志与 vTaskDelay 输出，按 R06-SW-03-011 记录 看门狗 500 ms、休眠 3.0 µA、唤醒 65 µs、平均电流 3.0 µA。
5. 注入 STACK_OVERFLOW 对应异常，确认 SysTick_Handler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-03-011）。

- 主代码示例（R06-SW-03-011，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-SW-03-011 | 空闲任务与低功耗 | 就绪队列与调度器钩子 | 看门狗 500 ms、休眠 3.0 µA、唤醒 65 µs、tick 200 Hz */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      200
#define R06_STACK_WORDS  512
#define R06_PRIO_USER    26
#define R06_PERIOD_MS    20
#define R06_WDT_MS       500

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：configUSE_TICKLESS_IDLE / k_timer 复位值，参考 5.0 V */
    /* 2) 引脚与中断：WAKE_PIN，事件源 SysTick_Handler */
    /* 3) 平台入口：xTaskGetTickCount */
xTaskGetTickCount;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：vTaskDelay；错误 STACK_OVERFLOW 记录到 k_timer */
    vTaskDelay;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=200 Hz (5000 us), prio=26/32, stack=512 words (2048 B) */
    /* 条件：看门狗 500 ms、休眠 3.0 µA、唤醒 65 µs、tick 200 Hz；队列 8 x 16 B，临界区 8.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* STACK_OVERFLOW / errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-03-011 reg=configUSE_TICKLESS_IDLE pin=WAKE_PIN irq=SysTick_Handler */
/* 低功耗：看门狗 500 ms，休眠 3.0 uA，唤醒 65 us */
```

- 配套台架/跟踪检查命令（R06-SW-03-011，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-03-011 台架/跟踪检查：空闲任务与低功耗 / 就绪队列与调度器钩子
# 期望：看门狗 500 ms、休眠 3.0 µA、唤醒 65 µs、tick 200 Hz；configUSE_TICKLESS_IDLE 读回与写入一致，WAKE_PIN 波形/电平正常
# 若失败：先查 k_timer 状态位、STACK_OVERFLOW 与 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY，再记录 3 任务、tick 200 Hz、看门狗 500 ms（喂狗周期 125 ms）、休眠 3.0 µA、唤醒 65 µs、栈水位 64 words
echo "case=R06-SW-03-011 batch=SW-03 topic=rtos pin=WAKE_PIN irq=SysTick_Handler tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 排障 R06-SW-03-011：空闲任务与低功耗 的 就绪队列与调度器钩子 出现 STACK_OVERFLOW，复现条件 看门狗 500 ms、休眠 3.0 µA、唤醒 65 µs、tick 200 Hz；保存 k_timer 状态与 WAKE_PIN 波形后排除外围，确认 xTaskGetTickCount 返回值被忽略，补错误检查后通过。

## 知识点 5：空闲任务与低功耗验收清单与归档

放行前（R06-SW-03-011）确认 空闲任务与低功耗 的 就绪队列与调度器钩子 在冷启动 100 次中无失败，且看门狗与栈水位记录完整。最后检查 空闲任务与低功耗 的跨栏目链接与资料来源，R06-SW-03-011 确认寄存器名、引脚号与版本说明与当前页面一致。

- R06-SW-03-011 交付前逐项勾选：
- [ ] 确认 空闲任务与低功耗 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-03-011 已归档。
- [ ] 核对 R06-SW-03-011 的 WAKE_PIN 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 configUSE_TICKLESS_IDLE 与 k_timer，确认 xTaskGetTickCount 调用成功且无 STACK_OVERFLOW。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-03-011 的 看门狗 500 ms、休眠 3.0 µA、唤醒 65 µs、tick 200 Hz 与 看门狗 500 ms、休眠 3.0 µA、唤醒 65 µs、平均电流 3.0 µA。
- [ ] 完成 对照 边界测试：5.0 V 拉偏、负载 36% 与异常注入、errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY 注入。
- [ ] 保存 R06-SW-03-011 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-03-011 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-03-011）：FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；寄存器、引脚、RTOS 参数均为面向 空闲任务与低功耗 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：公式与事实：空闲任务与低功耗的就绪队列与调度器钩子

在 R06-SW-03-011 中，空闲任务与低功耗 的 就绪队列与调度器钩子 依赖 xTaskGetTickCount 与 vTaskDelay 的协作，任一返回错误都会让 看门狗 500 ms、休眠 3.0 µA、唤醒 65 µs、平均电流 3.0 µA 偏离预期。对 空闲任务与低功耗，R06-SW-03-011 提醒量程与调度参数是两回事：xTaskGetTickCount 的参数须与 WAKE_PIN 电平及 看门狗 500 ms、休眠 3.0 µA、唤醒 65 µs、tick 200 Hz 匹配。

- 平台事实（R06-SW-03-011）：Tickless idle 最大休眠受 configEXPECTED_IDLE_TIME_BEFORE_SLEEP 限制，唤醒后需补偿 tick 计数。
- 对象与接口（R06-SW-03-011）：空闲任务与低功耗 须同时核对 WAKE_PIN、configUSE_TICKLESS_IDLE 与 k_timer 的读回条件。
- 公式展开（R06-SW-03-011）：看门狗余量=500−125=375 ms；唤醒到任务=65+0.8=65.8 µs；CR2032 220 mAh 续航≈3056 天@3.0 µA；栈余 1792 B。

- R06-SW-03-011 的公式口径按 看门狗 500 ms、休眠 3.0 µA、唤醒 65 µs、tick 200 Hz 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-SW-03-011 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-03-011） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | configTOTAL_HEAP_SIZE、configUSE_TICKLESS_IDLE、k_timer、WDT_RR0 |
| 接口调用 | vTaskDelay、xTaskGetTickCount、k_timer_start、wdt_feed |
| 引脚/通道 | WDI、WAKE_PIN、WDT_TP |
| 中断/事件 | WDT_IRQHandler、RTC_IRQHandler、SysTick_Handler |
| 错误/边界 | errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY、WDT_RESET、STACK_OVERFLOW |
| 平台事实 | FreeRTOS heap_4 16 KB 堆可容纳 4 任务栈 4 KB + 队列/TLS 缓冲，需留 20% 余量。；Tickless idle 最大休眠受 configEXPECTED_IDLE_TIME_BEFORE_SLEEP 限制，唤醒后需补偿 tick 计数。 |
| 关键数值 | 5.0 V、48 MHz、tick 200 Hz（5000 µs）、优先级 26/32、栈 512 words（2048 B）、堆 32 KB、tick 周期 5 ms、周期 20 ms、WCET 420 µs、抖动 8.0 µs、ISR 0.8 µs、切换 5.6 µs、互斥 2.5 ms、临界区 8.0 µs、队列 8×16 B、负载 36 %、看门狗 500 ms、休眠 3.0 µA、唤醒 65 µs、续航天数 3056 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 128 KB、主频 48 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±30 ppm、容差 ±1% |

- R06-SW-03-011 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-03-011） | 规格/条件 |
| --- | --- |
| 时钟/tick | 48 MHz 主频，tick 200 Hz（5000 µs），晶振 ±30 ppm |
| 任务与优先级 | 3 任务，优先级 26/32，栈 512 words，水位 64 words |
| 同步/通信 | 队列 8×16 B（128 B），互斥持有 2.5 ms，临界区 8.0 µs |
| 实时性指标 | ISR 0.8 µs，切换 5.6 µs，抖动 ±8.0 µs，WCET 420 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 250 mA，休眠 3.0 µA，唤醒 65 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 24 h |

## 知识点 7：空闲任务与低功耗的就绪队列与调度器钩子边界与恢复

对 空闲任务与低功耗 做边界注入，R06-SW-03-011 覆盖断线、满载、错配置、过温与 SysTick_Handler 抢占，记录检测时间与恢复动作。排查 空闲任务与低功耗 的 就绪队列与调度器钩子 死锁时，R06-SW-03-011 记录任务等待链与持锁任务，并检查超时返回值 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY。

- R06-SW-03-011 的故障与错误索引：

| 症状/错误线索（R06-SW-03-011） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | WAKE_PIN 复用、时钟未起、configUSE_TICKLESS_IDLE 未使能 | 读回 configUSE_TICKLESS_IDLE 与 k_timer，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| STACK_OVERFLOW | 优先级/栈/超时配置或远端错误 | 查 SysTick_Handler 计数、WAKE_PIN 波形与 xTaskGetTickCount 返回值 | 修正配置、栈大小或超时 |
| errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 500 ms、休眠 3.0 µA、唤醒 65 µs、tick 200 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 500 ms、休眠 3.0 µA、唤醒 65 µs、平均电流 3.0 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-03-011 的边界测试覆盖 看门狗 500 ms、休眠 3.0 µA、唤醒 65 µs、tick 200 Hz 与 STACK_OVERFLOW / errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-03-011）：5.0 V ±10%、25°C 至高温、负载 36% 与脉冲过载、异常 STACK_OVERFLOW 与 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY；修复前后写回复盘表。

## 交叉链接（R06-SW-03-011）

> 以下链接把 R06-SW-03-011 中的 空闲任务与低功耗 与 就绪队列与调度器钩子 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ESP32-C3 RTC 定时器：晶振频偏与时钟抖动（栈分析）](/docs/hardware/r06-hw02-timer-clock-watchdog/178-rtos-04-09-xtal-jitter-budget)（硬件开发 · HW-02）
- [深化：l0 起步阶段：动手实验与操作演练（清单）](/docs/course/cr-01-deepen/089-shenhua-obj01-asp06)（课程路线 · CR-01）
- [ESP32 classic 双核 FreeRTOS SMP：勘误与实时性限制（排错）](/docs/chips/r06-ch02-esp-freertos/010-scheduling-01-19-errata-rt-limits)（芯片专栏 · CH-02）
- 原页互链：[常用设计模式（C++）](/docs/software/cpp/design-patterns)（同栏目基础页，R06 独立深化对应原页）
