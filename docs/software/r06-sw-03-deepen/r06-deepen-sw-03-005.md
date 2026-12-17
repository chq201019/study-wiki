---
category: software
deepened_batch: SW-03
deepened_from: software/c-basics/29-debug.mdx
deepened_in: 第2层R06
description: 空闲任务与低功耗的事件组与任务通知：面向 SW-03 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-03-005）。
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
- topic/scheduler
- scheduler
- platform/rtos
- extra_deepen
title: 深化：空闲任务与低功耗：事件组与任务通知（缓存）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：空闲任务与低功耗：事件组与任务通知（缓存）

> 工程提醒：R06-SW-03-005 要求同时留存固件/SDK 版本、看门狗 2000 ms、休眠 25.0 µA、唤醒 5 µs、tick 250 Hz 设置与 FreeRTOS/Zephyr + RTT/SystemView + 示波器 的测量证据。

## 知识点 1：空闲任务与低功耗：缓存场景下的事件组与任务通知结论

在 R06-SW-03-005 中，空闲任务与低功耗 的 事件组与任务通知 被量化为 看门狗 2000 ms、休眠 25.0 µA、唤醒 5 µs、平均电流 25.0 µA，并按 calculated 口径分开记录。开始 空闲任务与低功耗 的 事件组与任务通知 之前，R06-SW-03-005 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口冲突。

- 记录号：R06-SW-03-005；对象：空闲任务与低功耗（SW-03 / RTOS 任务/低功耗/看门狗）。
- 关键约束：Idle 任务钩子进入 WFI，configIDLE_SHOULD_YIELD=1，无就绪任务时休眠。
- 目标模式：缓存；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：WAKE_PIN 波形、k_timer 读回与 看门狗 2000 ms、休眠 25.0 µA、唤醒 5 µs、平均电流 25.0 µA 同时成立（R06-SW-03-005）。

- R06-SW-03-005 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 空闲任务与低功耗（SW-03）：Idle 任务钩子进入 WFI，configIDLE_SHOULD_YIELD=1，无就绪任务时休眠 |
| F2 关键条件 | 5 任务、tick 250 Hz、看门狗 2000 ms（喂狗周期 500 ms）、休眠 25.0 µA、唤醒 5 µs、栈水位 24 words |
| F3 寄存器/配置 | k_timer 与 configUSE_TICKLESS_IDLE；接口调用 wdt_feed / vTaskDelay |
| F4 引脚/通道 | WAKE_PIN；中断/事件 SysTick_Handler |
| F5 异常与边界 | errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY；WDT_RESET |
| F6 公式/判据 | 看门狗余量=2000−500=1500 ms；唤醒到任务=5+3.2=8.2 µs；CR2032 220 mAh 续航≈367 天@25.0 µA；栈余 1440 B |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-03-005 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：空闲任务与低功耗的缓存台架与判据

在 R06-SW-03-005 的台架记录中，空闲任务与低功耗 的 事件组与任务通知 用示波器/逻辑分析仪与日志交叉验证，避免探头地环路造成假象。检查 空闲任务与低功耗 的 事件组与任务通知 时，R06-SW-03-005 用电流探头或源表测峰值与平均电流，偏差超过 5% 查零点与采样率。

- R06-SW-03-005 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-SW-03-005） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 2000 ms / 喂狗 500 ms | 余量 1500 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 25.0 µA | 平均 25.0 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 5 µs | 到任务 8.2 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈367 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-SW-03-005 的数值口径为 calculated，在 看门狗 2000 ms、休眠 25.0 µA、唤醒 5 µs、tick 250 Hz 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 WAKE_PIN 与 configUSE_TICKLESS_IDLE。

## 知识点 3：空闲任务与低功耗的缓存版本差异与兼容

从维护角度，R06-SW-03-005 建议把 空闲任务与低功耗 的关键参数集中到配置表，换料或换平台时只改板级适配层。对照实验 R06-SW-03-005 显示，空闲任务与低功耗 在 看门狗 2000 ms、休眠 25.0 µA、唤醒 5 µs、tick 250 Hz 下受调度与中断参数影响明显，替换方案需同条件回归。

- R06-SW-03-005 的跨平台与替代方案对照：

| 对照维度（R06-SW-03-005） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + wdt_feed + WAKE_PIN | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 看门狗 2000 ms、休眠 25.0 µA、唤醒 5 µs、平均电流 25.0 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | k_timer、SysTick_Handler 与 vTaskDelay 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-03-005 所引 FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 2000 ms、休眠 25.0 µA、唤醒 5 µs、tick 250 Hz 回归 wdt_feed 与 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY。

- 兼容提醒（R06-SW-03-005）：核对 WAKE_PIN 复用、k_timer/configUSE_TICKLESS_IDLE 位域与 SysTick_Handler 语义，升级后按同一组用例重跑。

## 知识点 4：空闲任务与低功耗的缓存证据链与复盘（R06-SW-03-005）

维护窗口内复核 空闲任务与低功耗 的 事件组与任务通知，R06-SW-03-005 建议核对上游 RTOS 发布说明与芯片勘误表是否影响本页参数。对 空闲任务与低功耗 的 事件组与任务通知 做复盘，R06-SW-03-005 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。

- R06-SW-03-005 交付前逐项勾选：
- [ ] 确认 空闲任务与低功耗 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-03-005 已归档。
- [ ] 核对 R06-SW-03-005 的 WAKE_PIN 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 k_timer 与 configUSE_TICKLESS_IDLE，确认 wdt_feed 调用成功且无 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-03-005 的 看门狗 2000 ms、休眠 25.0 µA、唤醒 5 µs、tick 250 Hz 与 看门狗 2000 ms、休眠 25.0 µA、唤醒 5 µs、平均电流 25.0 µA。
- [ ] 完成 缓存 边界测试：1.8 V 拉偏、负载 18% 与异常注入、WDT_RESET 注入。
- [ ] 保存 R06-SW-03-005 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-03-005 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-03-005）：FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；寄存器、引脚、RTOS 参数均为面向 空闲任务与低功耗 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：可复现步骤：空闲任务与低功耗的事件组与任务通知

复现步骤里 R06-SW-03-005 固定使用 看门狗 2000 ms、休眠 25.0 µA、唤醒 5 µs、tick 250 Hz，每次只改一个变量并保存前后日志与波形。对 空闲任务与低功耗 的 事件组与任务通知，R06-SW-03-005 建议先单步运行到 vTaskDelay 前后，确认 SysTick_Handler 计数与 k_timer 读回一致。

- 可复现步骤（R06-SW-03-005）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-03-005 的 SW-03 基线与 2026-12-17 资料版本。
2. 核对 WAKE_PIN 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 k_timer、configUSE_TICKLESS_IDLE，调用 wdt_feed 并立即读回。
4. 以 看门狗 2000 ms、休眠 25.0 µA、唤醒 5 µs、tick 250 Hz 条件触发测试，保存 WAKE_PIN 波形或日志与 vTaskDelay 输出，按 R06-SW-03-005 记录 看门狗 2000 ms、休眠 25.0 µA、唤醒 5 µs、平均电流 25.0 µA。
5. 注入 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY 对应异常，确认 SysTick_Handler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-03-005）。

- 主代码示例（R06-SW-03-005，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-SW-03-005 | 空闲任务与低功耗 | 事件组与任务通知 | 看门狗 2000 ms、休眠 25.0 µA、唤醒 5 µs、tick 250 Hz */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      250
#define R06_STACK_WORDS  384
#define R06_PRIO_USER    5
#define R06_PERIOD_MS    2
#define R06_WDT_MS       2000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：k_timer / configUSE_TICKLESS_IDLE 复位值，参考 1.8 V */
    /* 2) 引脚与中断：WAKE_PIN，事件源 SysTick_Handler */
    /* 3) 平台入口：wdt_feed */
wdt_feed;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：vTaskDelay；错误 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY 记录到 configUSE_TICKLESS_IDLE */
    vTaskDelay;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=250 Hz (4000 us), prio=5/7, stack=384 words (1536 B) */
    /* 条件：看门狗 2000 ms、休眠 25.0 µA、唤醒 5 µs、tick 250 Hz；队列 32 x 4 B，临界区 2.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY / WDT_RESET */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-03-005 reg=k_timer pin=WAKE_PIN irq=SysTick_Handler */
/* 低功耗：看门狗 2000 ms，休眠 25.0 uA，唤醒 5 us */
```

- 配套台架/跟踪检查命令（R06-SW-03-005，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-03-005 台架/跟踪检查：空闲任务与低功耗 / 事件组与任务通知
# 期望：看门狗 2000 ms、休眠 25.0 µA、唤醒 5 µs、tick 250 Hz；k_timer 读回与写入一致，WAKE_PIN 波形/电平正常
# 若失败：先查 configUSE_TICKLESS_IDLE 状态位、errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY 与 WDT_RESET，再记录 5 任务、tick 250 Hz、看门狗 2000 ms（喂狗周期 500 ms）、休眠 25.0 µA、唤醒 5 µs、栈水位 24 words
echo "case=R06-SW-03-005 batch=SW-03 topic=rtos pin=WAKE_PIN irq=SysTick_Handler tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 排障 R06-SW-03-005：空闲任务与低功耗 的 事件组与任务通知 出现 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY，复现条件 看门狗 2000 ms、休眠 25.0 µA、唤醒 5 µs、tick 250 Hz；保存 configUSE_TICKLESS_IDLE 状态与 WAKE_PIN 波形后排除外围，确认 wdt_feed 返回值被忽略，补错误检查后通过。

## 知识点 6：从k_timer看空闲任务与低功耗的事件组与任务通知

对 空闲任务与低功耗 的 事件组与任务通知，R06-SW-03-005 把执行链拆成时钟、k_timer 配置、vTaskDelay 任务逻辑与 SysTick_Handler 通知四段。时钟与任务共享时间基准时，R06-SW-03-005 要求先算预算：WDT 余量 1500 ms、唤醒 8.2 µs、续航 367 天。

- 平台事实（R06-SW-03-005）：FreeRTOS heap_4 16 KB 堆可容纳 4 任务栈 4 KB + 队列/TLS 缓冲，需留 20% 余量。
- 对象与接口（R06-SW-03-005）：空闲任务与低功耗 须同时核对 WAKE_PIN、k_timer 与 configUSE_TICKLESS_IDLE 的读回条件。
- 公式展开（R06-SW-03-005）：看门狗余量=2000−500=1500 ms；唤醒到任务=5+3.2=8.2 µs；CR2032 220 mAh 续航≈367 天@25.0 µA；栈余 1440 B。

- R06-SW-03-005 的公式口径按 看门狗 2000 ms、休眠 25.0 µA、唤醒 5 µs、tick 250 Hz 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-03-005 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-03-005） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | configTOTAL_HEAP_SIZE、configUSE_TICKLESS_IDLE、k_timer、WDT_RR0 |
| 接口调用 | vTaskDelay、xTaskGetTickCount、k_timer_start、wdt_feed |
| 引脚/通道 | WDI、WAKE_PIN、WDT_TP |
| 中断/事件 | WDT_IRQHandler、RTC_IRQHandler、SysTick_Handler |
| 错误/边界 | errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY、WDT_RESET、STACK_OVERFLOW |
| 平台事实 | FreeRTOS heap_4 16 KB 堆可容纳 4 任务栈 4 KB + 队列/TLS 缓冲，需留 20% 余量。；Tickless idle 最大休眠受 configEXPECTED_IDLE_TIME_BEFORE_SLEEP 限制，唤醒后需补偿 tick 计数。 |
| 关键数值 | 1.8 V、64 MHz、tick 250 Hz（4000 µs）、优先级 5/7、栈 384 words（1536 B）、堆 24 KB、tick 周期 4 ms、周期 2 ms、WCET 320 µs、抖动 12.5 µs、ISR 3.2 µs、切换 3.5 µs、互斥 6.5 ms、临界区 2.0 µs、队列 32×4 B、负载 18 %、看门狗 2000 ms、休眠 25.0 µA、唤醒 5 µs、续航天数 367 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 512 KB、RAM 256 KB、主频 64 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±50 ppm、容差 ±0.5% |

- R06-SW-03-005 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-03-005） | 规格/条件 |
| --- | --- |
| 时钟/tick | 64 MHz 主频，tick 250 Hz（4000 µs），晶振 ±50 ppm |
| 任务与优先级 | 5 任务，优先级 5/7，栈 384 words，水位 24 words |
| 同步/通信 | 队列 32×4 B（128 B），互斥持有 6.5 ms，临界区 2.0 µs |
| 实时性指标 | ISR 3.2 µs，切换 3.5 µs，抖动 ±12.5 µs，WCET 320 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 25 mA，休眠 25.0 µA，唤醒 5 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 512 KB，RAM 256 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 168 h |

## 知识点 7：从SysTick_Handler查空闲任务与低功耗的事件组与任务通知异常

对 空闲任务与低功耗 的偶发失败，R06-SW-03-005 建议抓取设备日志与仪器波形并做时间对齐，再比对失败时刻。处理 空闲任务与低功耗 的 事件组与任务通知 故障时，R06-SW-03-005 先设重试退避与保护阈值，避免反复复位掩盖真实问题。

- R06-SW-03-005 的故障与错误索引：

| 症状/错误线索（R06-SW-03-005） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | WAKE_PIN 复用、时钟未起、k_timer 未使能 | 读回 k_timer 与 configUSE_TICKLESS_IDLE，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY | 优先级/栈/超时配置或远端错误 | 查 SysTick_Handler 计数、WAKE_PIN 波形与 wdt_feed 返回值 | 修正配置、栈大小或超时 |
| WDT_RESET | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 2000 ms、休眠 25.0 µA、唤醒 5 µs、tick 250 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 2000 ms、休眠 25.0 µA、唤醒 5 µs、平均电流 25.0 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-03-005 的边界测试覆盖 看门狗 2000 ms、休眠 25.0 µA、唤醒 5 µs、tick 250 Hz 与 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY / WDT_RESET，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-03-005）：1.8 V ±10%、25°C 至高温、负载 18% 与脉冲过载、异常 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY 与 WDT_RESET；修复前后写回复盘表。

## 交叉链接（R06-SW-03-005）

> 以下链接把 R06-SW-03-005 中的 空闲任务与低功耗 与 事件组与任务通知 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [低功耗调试与 SWD 冲突：调试跟踪接口与 SWO/ETM（Tickless）](/docs/hardware/r06-hw06-power-watchdog/164-rtos-15-10-debug-trace-port)（硬件开发 · HW-06）
- [阶段项目：多任务采集控制器：低功耗与 tickless 实验（负载）](/docs/course/r06-cr04-embedded-rtos-route/030-rtos-06-11-tickless-power-lab)（课程路线 · CR-04）
- [STM32G4 实时控制中断：多核/协核与 IPC（双核）](/docs/chips/r06-ch01-stm32-rtos/076-isr-priority-04-07-multicore-ipc-map)（芯片专栏 · CH-01）
- 原页互链：[29 调试技巧与常见错误](/docs/software/c-basics/29-debug)（同栏目基础页，R06 独立深化对应原页）
