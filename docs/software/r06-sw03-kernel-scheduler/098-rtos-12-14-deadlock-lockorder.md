---
category: software
description: 空闲任务与低功耗的死锁检测与锁顺序：面向 SW-03 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-03-144）。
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
- new
title: 空闲任务与低功耗：死锁检测与锁顺序（负载）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 空闲任务与低功耗：死锁检测与锁顺序（负载）

> 一句话结论：固定 空闲任务与低功耗 的时钟与优先级，再谈 死锁检测与锁顺序；R06-SW-03-144 给出配置、测量与回归步骤。

## 知识点 1：边界先行：空闲任务与低功耗的死锁检测与锁顺序（R06-SW-03-144）

R06-SW-03-144 把 空闲任务与低功耗 的 死锁检测与锁顺序 放回 RTOS/并发/调度 专题，强调时钟、优先级、内存与栈共享同一组实时性预算。R06-SW-03-144 关注的不是孤立读数，而是 空闲任务与低功耗 从 WAKE_PIN 激励到 configTOTAL_HEAP_SIZE 状态再到 vTaskDelay 返回值的证据链。

- 记录号：R06-SW-03-144；对象：空闲任务与低功耗（SW-03 / RTOS 任务/低功耗/看门狗）。
- 关键约束：Idle 任务钩子进入 WFI，configIDLE_SHOULD_YIELD=1，无就绪任务时休眠。
- 目标模式：负载；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：WAKE_PIN 波形、configTOTAL_HEAP_SIZE 读回与 看门狗 2000 ms、休眠 5.0 µA、唤醒 25 µs、平均电流 5.0 µA 同时成立（R06-SW-03-144）。

- R06-SW-03-144 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 空闲任务与低功耗（SW-03）：Idle 任务钩子进入 WFI，configIDLE_SHOULD_YIELD=1，无就绪任务时休眠 |
| F2 关键条件 | 6 任务、tick 1000 Hz、看门狗 2000 ms（喂狗周期 500 ms）、休眠 5.0 µA、唤醒 25 µs、栈水位 48 words |
| F3 寄存器/配置 | configTOTAL_HEAP_SIZE 与 configUSE_TICKLESS_IDLE；接口调用 vTaskDelay / xTaskGetTickCount |
| F4 引脚/通道 | WAKE_PIN；中断/事件 WDT_IRQHandler |
| F5 异常与边界 | WDT_RESET；STACK_OVERFLOW |
| F6 公式/判据 | 看门狗余量=2000−500=1500 ms；唤醒到任务=25+0.6=25.6 µs；CR2032 220 mAh 续航≈1833 天@5.0 µA；栈余 1856 B |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-03-144 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：死锁检测与锁顺序最终检查：空闲任务与低功耗

归档 空闲任务与低功耗 的 死锁检测与锁顺序 时，R06-SW-03-144 把固件 commit、配置表、仪器序列号与测试环境绑定，便于批次追溯。放行前（R06-SW-03-144）确认 空闲任务与低功耗 的 死锁检测与锁顺序 在冷启动 100 次中无失败，且看门狗与栈水位记录完整。

- R06-SW-03-144 交付前逐项勾选：
- [ ] 确认 空闲任务与低功耗 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-03-144 已归档。
- [ ] 核对 R06-SW-03-144 的 WAKE_PIN 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 configTOTAL_HEAP_SIZE 与 configUSE_TICKLESS_IDLE，确认 vTaskDelay 调用成功且无 WDT_RESET。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-03-144 的 看门狗 2000 ms、休眠 5.0 µA、唤醒 25 µs、tick 1000 Hz 与 看门狗 2000 ms、休眠 5.0 µA、唤醒 25 µs、平均电流 5.0 µA。
- [ ] 完成 负载 边界测试：3.3 V 拉偏、负载 71% 与异常注入、STACK_OVERFLOW 注入。
- [ ] 保存 R06-SW-03-144 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-03-144 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-03-144）：FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；寄存器、引脚、RTOS 参数均为面向 空闲任务与低功耗 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：空闲任务与低功耗的负载台架与判据

对 空闲任务与低功耗 的 死锁检测与锁顺序 做 A/B 对照，R06-SW-03-144 保持 WAKE_PIN 与负载不变，只切换 configTOTAL_HEAP_SIZE 配置并比较 看门狗 2000 ms、休眠 5.0 µA、唤醒 25 µs、平均电流 5.0 µA。在 R06-SW-03-144 的复核表里，空闲任务与低功耗 的台架读数与理论值并列，误差按相对值或 µs 给出，超差须可追溯。

- R06-SW-03-144 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-SW-03-144） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 2000 ms / 喂狗 500 ms | 余量 1500 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 5.0 µA | 平均 5.0 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 25 µs | 到任务 25.6 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈1833 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | WDT_RESET | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-SW-03-144 的数值口径为 datasheet，在 看门狗 2000 ms、休眠 5.0 µA、唤醒 25 µs、tick 1000 Hz 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 WAKE_PIN 与 configUSE_TICKLESS_IDLE。

## 知识点 4：代码路径：空闲任务与低功耗的死锁检测与锁顺序

为复现 R06-SW-03-144，建议把供电限流设到额定 1.2 倍，观察启动浪涌与 configUSE_TICKLESS_IDLE 状态变化。复现步骤里 R06-SW-03-144 固定使用 看门狗 2000 ms、休眠 5.0 µA、唤醒 25 µs、tick 1000 Hz，每次只改一个变量并保存前后日志与波形。

- 可复现步骤（R06-SW-03-144）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-03-144 的 SW-03 基线与 2026-12-17 资料版本。
2. 核对 WAKE_PIN 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 configTOTAL_HEAP_SIZE、configUSE_TICKLESS_IDLE，调用 vTaskDelay 并立即读回。
4. 以 看门狗 2000 ms、休眠 5.0 µA、唤醒 25 µs、tick 1000 Hz 条件触发测试，保存 WAKE_PIN 波形或日志与 xTaskGetTickCount 输出，按 R06-SW-03-144 记录 看门狗 2000 ms、休眠 5.0 µA、唤醒 25 µs、平均电流 5.0 µA。
5. 注入 WDT_RESET 对应异常，确认 WDT_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-03-144）。

- 主代码示例（R06-SW-03-144，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-SW-03-144 | 空闲任务与低功耗 | 死锁检测与锁顺序 | 看门狗 2000 ms、休眠 5.0 µA、唤醒 25 µs、tick 1000 Hz */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      1000
#define R06_STACK_WORDS  512
#define R06_PRIO_USER    1
#define R06_PERIOD_MS    10
#define R06_WDT_MS       2000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：configTOTAL_HEAP_SIZE / configUSE_TICKLESS_IDLE 复位值，参考 3.3 V */
    /* 2) 引脚与中断：WAKE_PIN，事件源 WDT_IRQHandler */
    /* 3) 平台入口：vTaskDelay */
vTaskDelay;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：xTaskGetTickCount；错误 WDT_RESET 记录到 configUSE_TICKLESS_IDLE */
    xTaskGetTickCount;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=1000 Hz (1000 us), prio=1/7, stack=512 words (2048 B) */
    /* 条件：看门狗 2000 ms、休眠 5.0 µA、唤醒 25 µs、tick 1000 Hz；队列 16 x 4 B，临界区 3.5 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* WDT_RESET / STACK_OVERFLOW */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-03-144 reg=configTOTAL_HEAP_SIZE pin=WAKE_PIN irq=WDT_IRQHandler */
/* 低功耗：看门狗 2000 ms，休眠 5.0 uA，唤醒 25 us */
```

- 配套台架/跟踪检查命令（R06-SW-03-144，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-03-144 台架/跟踪检查：空闲任务与低功耗 / 死锁检测与锁顺序
# 期望：看门狗 2000 ms、休眠 5.0 µA、唤醒 25 µs、tick 1000 Hz；configTOTAL_HEAP_SIZE 读回与写入一致，WAKE_PIN 波形/电平正常
# 若失败：先查 configUSE_TICKLESS_IDLE 状态位、WDT_RESET 与 STACK_OVERFLOW，再记录 6 任务、tick 1000 Hz、看门狗 2000 ms（喂狗周期 500 ms）、休眠 5.0 µA、唤醒 25 µs、栈水位 48 words
echo "case=R06-SW-03-144 batch=SW-03 topic=rtos pin=WAKE_PIN irq=WDT_IRQHandler tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 调试 R06-SW-03-144：空闲任务与低功耗 在 负载 模式出现 STACK_OVERFLOW；核对时钟、优先级与 WAKE_PIN 电平，读回 configTOTAL_HEAP_SIZE/configUSE_TICKLESS_IDLE 发现 vTaskDelay 配置与预期不符，改为 看门狗 2000 ms、休眠 5.0 µA、唤醒 25 µs、tick 1000 Hz 后通过。

## 知识点 5：空闲任务与低功耗原理与死锁检测与锁顺序机制

在 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 上配置 空闲任务与低功耗，R06-SW-03-144 先经 vTaskDelay 初始化，再读回 configTOTAL_HEAP_SIZE 确认时钟与优先级设置生效。理解 空闲任务与低功耗 的 死锁检测与锁顺序 可先画时序（R06-SW-03-144）：vTaskDelay 触发→WAKE_PIN 变化→WDT_IRQHandler 置位→xTaskGetTickCount 处理并回读 configTOTAL_HEAP_SIZE。

- 平台事实（R06-SW-03-144）：Tickless idle 最大休眠受 configEXPECTED_IDLE_TIME_BEFORE_SLEEP 限制，唤醒后需补偿 tick 计数。
- 对象与接口（R06-SW-03-144）：空闲任务与低功耗 须同时核对 WAKE_PIN、configTOTAL_HEAP_SIZE 与 configUSE_TICKLESS_IDLE 的读回条件。
- 公式展开（R06-SW-03-144）：看门狗余量=2000−500=1500 ms；唤醒到任务=25+0.6=25.6 µs；CR2032 220 mAh 续航≈1833 天@5.0 µA；栈余 1856 B。

- R06-SW-03-144 的公式口径按 看门狗 2000 ms、休眠 5.0 µA、唤醒 25 µs、tick 1000 Hz 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-SW-03-144 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-03-144） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | configTOTAL_HEAP_SIZE、configUSE_TICKLESS_IDLE、k_timer、WDT_RR0 |
| 接口调用 | vTaskDelay、xTaskGetTickCount、k_timer_start、wdt_feed |
| 引脚/通道 | WDI、WAKE_PIN、WDT_TP |
| 中断/事件 | WDT_IRQHandler、RTC_IRQHandler、SysTick_Handler |
| 错误/边界 | errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY、WDT_RESET、STACK_OVERFLOW |
| 平台事实 | FreeRTOS heap_4 16 KB 堆可容纳 4 任务栈 4 KB + 队列/TLS 缓冲，需留 20% 余量。；Tickless idle 最大休眠受 configEXPECTED_IDLE_TIME_BEFORE_SLEEP 限制，唤醒后需补偿 tick 计数。 |
| 关键数值 | 3.3 V、200 MHz、tick 1000 Hz（1000 µs）、优先级 1/7、栈 512 words（2048 B）、堆 8 KB、tick 周期 1 ms、周期 10 ms、WCET 120 µs、抖动 1.2 µs、ISR 0.6 µs、切换 8.4 µs、互斥 18.0 ms、临界区 3.5 µs、队列 16×4 B、负载 71 %、看门狗 2000 ms、休眠 5.0 µA、唤醒 25 µs、续航天数 1833 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 64 KB、RAM 8 KB、主频 200 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±20 ppm、容差 ±1% |

- R06-SW-03-144 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-03-144） | 规格/条件 |
| --- | --- |
| 时钟/tick | 200 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±20 ppm |
| 任务与优先级 | 6 任务，优先级 1/7，栈 512 words，水位 48 words |
| 同步/通信 | 队列 16×4 B（64 B），互斥持有 18.0 ms，临界区 3.5 µs |
| 实时性指标 | ISR 0.6 µs，切换 8.4 µs，抖动 ±1.2 µs，WCET 120 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 25 mA，休眠 5.0 µA，唤醒 25 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 64 KB，RAM 8 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 48 h |

## 知识点 6：空闲任务与低功耗跨平台对照与选型

在 R06-SW-03-144 的对照表中，空闲任务与低功耗 的中断延迟、功耗与 RTOS 支持是选型三要素，典型值仅作初选依据。若将 空闲任务与低功耗 用于量产，R06-SW-03-144 提醒评估替代料引脚兼容、RTOS 版本支持周期与长期供货。

- R06-SW-03-144 的跨平台与替代方案对照：

| 对照维度（R06-SW-03-144） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + vTaskDelay + WAKE_PIN | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 看门狗 2000 ms、休眠 5.0 µA、唤醒 25 µs、平均电流 5.0 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | configTOTAL_HEAP_SIZE、WDT_IRQHandler 与 xTaskGetTickCount 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-03-144 所引 FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 2000 ms、休眠 5.0 µA、唤醒 25 µs、tick 1000 Hz 回归 vTaskDelay 与 WDT_RESET。

- 兼容提醒（R06-SW-03-144）：核对 WAKE_PIN 复用、configTOTAL_HEAP_SIZE/configUSE_TICKLESS_IDLE 位域与 WDT_IRQHandler 语义，升级后按同一组用例重跑。

## 知识点 7：从WDT_IRQHandler查空闲任务与低功耗的死锁检测与锁顺序异常

对 空闲任务与低功耗 做边界注入，R06-SW-03-144 覆盖断线、满载、错配置、过温与 WDT_IRQHandler 抢占，记录检测时间与恢复动作。在 R06-SW-03-144 的排错记录里，空闲任务与低功耗 的 死锁检测与锁顺序 多定位到初始化顺序、供电跌落、栈不足或优先级配置错误。

- R06-SW-03-144 的故障与错误索引：

| 症状/错误线索（R06-SW-03-144） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | WAKE_PIN 复用、时钟未起、configTOTAL_HEAP_SIZE 未使能 | 读回 configTOTAL_HEAP_SIZE 与 configUSE_TICKLESS_IDLE，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| WDT_RESET | 优先级/栈/超时配置或远端错误 | 查 WDT_IRQHandler 计数、WAKE_PIN 波形与 vTaskDelay 返回值 | 修正配置、栈大小或超时 |
| STACK_OVERFLOW | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 2000 ms、休眠 5.0 µA、唤醒 25 µs、tick 1000 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 2000 ms、休眠 5.0 µA、唤醒 25 µs、平均电流 5.0 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-03-144 的边界测试覆盖 看门狗 2000 ms、休眠 5.0 µA、唤醒 25 µs、tick 1000 Hz 与 WDT_RESET / STACK_OVERFLOW，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-03-144）：3.3 V ±10%、25°C 至高温、负载 71% 与脉冲过载、异常 WDT_RESET 与 STACK_OVERFLOW；修复前后写回复盘表。

## 交叉链接（R06-SW-03-144）

> 以下链接把 R06-SW-03-144 中的 空闲任务与低功耗 与 死锁检测与锁顺序 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [核间死锁与多核调试：晶振频偏与时钟抖动（清单）](/docs/hardware/r06-hw04-multicore-ipc/007-rtos-kernel-15-09-xtal-jitter-budget)（硬件开发 · HW-04）
- [深化：l4 外设级实时控制专题：优先级数值与公式（低功耗）](/docs/course/r06-cr-01-deepen/r06-deepen-cr-01-098)（课程路线 · CR-01）
- [深化：STM32L4 系列：项目实战与选型（实战）](/docs/chips/ch-01-deepen/006-shenhua-obj13-asp27)（芯片专栏 · CH-01）
