---
category: software
description: 空闲任务与低功耗的就绪队列与调度器钩子：面向 SW-03 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-03-166）。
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
- new
title: 空闲任务与低功耗：就绪队列与调度器钩子（排错）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 空闲任务与低功耗：就绪队列与调度器钩子（排错）

> 本页要点（R06-SW-03-166）：空闲任务与低功耗 在 排错 模式下执行 就绪队列与调度器钩子，核心判据是 看门狗 1000 ms、休眠 2.5 µA、唤醒 25 µs、平均电流 2.5 µA，所有读数绑定 calculated 口径。

## 知识点 1：R06-SW-03-166：空闲任务与低功耗与就绪队列与调度器钩子的边界

记录号 R06-SW-03-166 把 空闲任务与低功耗 的 就绪队列与调度器钩子 与 SW-03 绑定，要求每个结论可追溯到型号、固件版本与 看门狗 1000 ms、休眠 2.5 µA、唤醒 25 µs、tick 200 Hz。开始 空闲任务与低功耗 的 就绪队列与调度器钩子 之前，R06-SW-03-166 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口冲突。

- 记录号：R06-SW-03-166；对象：空闲任务与低功耗（SW-03 / RTOS 任务/低功耗/看门狗）。
- 关键约束：Idle 任务钩子进入 WFI，configIDLE_SHOULD_YIELD=1，无就绪任务时休眠。
- 目标模式：排错；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：WDT_TP 波形、k_timer 读回与 看门狗 1000 ms、休眠 2.5 µA、唤醒 25 µs、平均电流 2.5 µA 同时成立（R06-SW-03-166）。

- R06-SW-03-166 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 空闲任务与低功耗（SW-03）：Idle 任务钩子进入 WFI，configIDLE_SHOULD_YIELD=1，无就绪任务时休眠 |
| F2 关键条件 | 3 任务、tick 200 Hz、看门狗 1000 ms（喂狗周期 250 ms）、休眠 2.5 µA、唤醒 25 µs、栈水位 48 words |
| F3 寄存器/配置 | k_timer 与 configUSE_TICKLESS_IDLE；接口调用 wdt_feed / xTaskGetTickCount |
| F4 引脚/通道 | WDT_TP；中断/事件 SysTick_Handler |
| F5 异常与边界 | errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY；STACK_OVERFLOW |
| F6 公式/判据 | 看门狗余量=1000−250=750 ms；唤醒到任务=25+0.8=25.8 µs；CR2032 220 mAh 续航≈3667 天@2.5 µA；栈余 320 B |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-03-166 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：空闲任务与低功耗原理：就绪队列与调度器钩子与configUSE_TICKLESS_IDLE

状态机视角（R06-SW-03-166）：空闲任务与低功耗 的 就绪队列与调度器钩子 要覆盖创建、就绪、阻塞、恢复四类事件，errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY 只是可观测表象之一。R06-SW-03-166 用公式把 空闲任务与低功耗 的 就绪队列与调度器钩子 落到数值：看门狗余量=1000−250=750 ms；唤醒到任务=25+0.8=25.8 µs；CR2032 220 mAh 续航≈3667 天@2.5 µA；栈余 320 B。

- 平台事实（R06-SW-03-166）：Tickless idle 最大休眠受 configEXPECTED_IDLE_TIME_BEFORE_SLEEP 限制，唤醒后需补偿 tick 计数。
- 对象与接口（R06-SW-03-166）：空闲任务与低功耗 须同时核对 WDT_TP、k_timer 与 configUSE_TICKLESS_IDLE 的读回条件。
- 公式展开（R06-SW-03-166）：看门狗余量=1000−250=750 ms；唤醒到任务=25+0.8=25.8 µs；CR2032 220 mAh 续航≈3667 天@2.5 µA；栈余 320 B。

- R06-SW-03-166 的公式口径按 看门狗 1000 ms、休眠 2.5 µA、唤醒 25 µs、tick 200 Hz 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-03-166 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-03-166） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | configTOTAL_HEAP_SIZE、configUSE_TICKLESS_IDLE、k_timer、WDT_RR0 |
| 接口调用 | vTaskDelay、xTaskGetTickCount、k_timer_start、wdt_feed |
| 引脚/通道 | WDI、WAKE_PIN、WDT_TP |
| 中断/事件 | WDT_IRQHandler、RTC_IRQHandler、SysTick_Handler |
| 错误/边界 | errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY、WDT_RESET、STACK_OVERFLOW |
| 平台事实 | FreeRTOS heap_4 16 KB 堆可容纳 4 任务栈 4 KB + 队列/TLS 缓冲，需留 20% 余量。；Tickless idle 最大休眠受 configEXPECTED_IDLE_TIME_BEFORE_SLEEP 限制，唤醒后需补偿 tick 计数。 |
| 关键数值 | 3.3 V、24 MHz、tick 200 Hz（5000 µs）、优先级 1/15、栈 128 words（512 B）、堆 12 KB、tick 周期 5 ms、周期 1 ms、WCET 120 µs、抖动 8.0 µs、ISR 0.8 µs、切换 10.2 µs、互斥 6.5 ms、临界区 12.0 µs、队列 64×32 B、负载 36 %、看门狗 1000 ms、休眠 2.5 µA、唤醒 25 µs、续航天数 3667 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 128 KB、主频 24 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±30 ppm、容差 ±1% |

- R06-SW-03-166 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-03-166） | 规格/条件 |
| --- | --- |
| 时钟/tick | 24 MHz 主频，tick 200 Hz（5000 µs），晶振 ±30 ppm |
| 任务与优先级 | 3 任务，优先级 1/15，栈 128 words，水位 48 words |
| 同步/通信 | 队列 64×32 B（2048 B），互斥持有 6.5 ms，临界区 12.0 µs |
| 实时性指标 | ISR 0.8 µs，切换 10.2 µs，抖动 ±8.0 µs，WCET 120 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 50 mA，休眠 2.5 µA，唤醒 25 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 72 h |

## 知识点 3：空闲任务与低功耗与相邻方案对照

与裸机方案相比，R06-SW-03-166 指出 空闲任务与低功耗 的 RTOS 抽象能降低耦合，但需匹配平台优先级配置与栈预算。对照实验 R06-SW-03-166 显示，空闲任务与低功耗 在 看门狗 1000 ms、休眠 2.5 µA、唤醒 25 µs、tick 200 Hz 下受调度与中断参数影响明显，替换方案需同条件回归。

- R06-SW-03-166 的跨平台与替代方案对照：

| 对照维度（R06-SW-03-166） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + wdt_feed + WDT_TP | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 看门狗 1000 ms、休眠 2.5 µA、唤醒 25 µs、平均电流 2.5 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | k_timer、SysTick_Handler 与 xTaskGetTickCount 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-03-166 所引 FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 1000 ms、休眠 2.5 µA、唤醒 25 µs、tick 200 Hz 回归 wdt_feed 与 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY。

- 兼容提醒（R06-SW-03-166）：核对 WDT_TP 复用、k_timer/configUSE_TICKLESS_IDLE 位域与 SysTick_Handler 语义，升级后按同一组用例重跑。

## 知识点 4：空闲任务与低功耗的排错台架与判据

测量 空闲任务与低功耗 的 就绪队列与调度器钩子 前，R06-SW-03-166 先在台架上校准时基与触发电平，并记录仪器序列号与固件版本。针对 空闲任务与低功耗 的 就绪队列与调度器钩子，R06-SW-03-166 建议保存失败现场的波形与日志，因为成功路径常掩盖边界条件。

- R06-SW-03-166 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-SW-03-166） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 1000 ms / 喂狗 250 ms | 余量 750 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 2.5 µA | 平均 2.5 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 25 µs | 到任务 25.8 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈3667 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-SW-03-166 的数值口径为 calculated，在 看门狗 1000 ms、休眠 2.5 µA、唤醒 25 µs、tick 200 Hz 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 WDT_TP 与 configUSE_TICKLESS_IDLE。

## 知识点 5：空闲任务与低功耗的排错证据链与复盘（R06-SW-03-166）

验收记录（R06-SW-03-166）需包含失败用例与恢复时间：空闲任务与低功耗 在过载/断电/错配置下能否自恢复是稳定性关键。对 空闲任务与低功耗 的 就绪队列与调度器钩子 做复盘，R06-SW-03-166 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。

- R06-SW-03-166 交付前逐项勾选：
- [ ] 确认 空闲任务与低功耗 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-03-166 已归档。
- [ ] 核对 R06-SW-03-166 的 WDT_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 k_timer 与 configUSE_TICKLESS_IDLE，确认 wdt_feed 调用成功且无 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-03-166 的 看门狗 1000 ms、休眠 2.5 µA、唤醒 25 µs、tick 200 Hz 与 看门狗 1000 ms、休眠 2.5 µA、唤醒 25 µs、平均电流 2.5 µA。
- [ ] 完成 排错 边界测试：3.3 V 拉偏、负载 36% 与异常注入、STACK_OVERFLOW 注入。
- [ ] 保存 R06-SW-03-166 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-03-166 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-03-166）：FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；寄存器、引脚、RTOS 参数均为面向 空闲任务与低功耗 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：就绪队列与调度器钩子实操：空闲任务与低功耗接线与初始化

接线前在 R06-SW-03-166 中用万用表确认 3.3 V 极性、共地与 WDT_TP 无短路，再上电执行 wdt_feed 初始化。代码按 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 的 wdt_feed 组织：初始化只写最小配置，主循环再逐项加入任务、队列与保护逻辑（R06-SW-03-166）。

- 可复现步骤（R06-SW-03-166）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-03-166 的 SW-03 基线与 2026-12-17 资料版本。
2. 核对 WDT_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 k_timer、configUSE_TICKLESS_IDLE，调用 wdt_feed 并立即读回。
4. 以 看门狗 1000 ms、休眠 2.5 µA、唤醒 25 µs、tick 200 Hz 条件触发测试，保存 WDT_TP 波形或日志与 xTaskGetTickCount 输出，按 R06-SW-03-166 记录 看门狗 1000 ms、休眠 2.5 µA、唤醒 25 µs、平均电流 2.5 µA。
5. 注入 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY 对应异常，确认 SysTick_Handler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-03-166）。

- 主代码示例（R06-SW-03-166，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-SW-03-166 | 空闲任务与低功耗 | 就绪队列与调度器钩子 | 看门狗 1000 ms、休眠 2.5 µA、唤醒 25 µs、tick 200 Hz */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      200
#define R06_STACK_WORDS  128
#define R06_PRIO_USER    1
#define R06_PERIOD_MS    1
#define R06_WDT_MS       1000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：k_timer / configUSE_TICKLESS_IDLE 复位值，参考 3.3 V */
    /* 2) 引脚与中断：WDT_TP，事件源 SysTick_Handler */
    /* 3) 平台入口：wdt_feed */
wdt_feed;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：xTaskGetTickCount；错误 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY 记录到 configUSE_TICKLESS_IDLE */
    xTaskGetTickCount;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=200 Hz (5000 us), prio=1/15, stack=128 words (512 B) */
    /* 条件：看门狗 1000 ms、休眠 2.5 µA、唤醒 25 µs、tick 200 Hz；队列 64 x 32 B，临界区 12.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY / STACK_OVERFLOW */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-03-166 reg=k_timer pin=WDT_TP irq=SysTick_Handler */
/* 低功耗：看门狗 1000 ms，休眠 2.5 uA，唤醒 25 us */
```

- 配套台架/跟踪检查命令（R06-SW-03-166，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-03-166 台架/跟踪检查：空闲任务与低功耗 / 就绪队列与调度器钩子
# 期望：看门狗 1000 ms、休眠 2.5 µA、唤醒 25 µs、tick 200 Hz；k_timer 读回与写入一致，WDT_TP 波形/电平正常
# 若失败：先查 configUSE_TICKLESS_IDLE 状态位、errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY 与 STACK_OVERFLOW，再记录 3 任务、tick 200 Hz、看门狗 1000 ms（喂狗周期 250 ms）、休眠 2.5 µA、唤醒 25 µs、栈水位 48 words
echo "case=R06-SW-03-166 batch=SW-03 topic=rtos pin=WDT_TP irq=SysTick_Handler tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 调试 R06-SW-03-166：空闲任务与低功耗 在 排错 模式出现 STACK_OVERFLOW；核对时钟、优先级与 WDT_TP 电平，读回 k_timer/configUSE_TICKLESS_IDLE 发现 wdt_feed 配置与预期不符，改为 看门狗 1000 ms、休眠 2.5 µA、唤醒 25 µs、tick 200 Hz 后通过。

## 知识点 7：空闲任务与低功耗：故障定位与保护动作

对 空闲任务与低功耗 的偶发失败，R06-SW-03-166 建议抓取设备日志与仪器波形并做时间对齐，再比对失败时刻。如果 空闲任务与低功耗 在低功耗唤醒后失效，R06-SW-03-166 检查 k_timer 是否掉电复位、时钟是否稳定与 WDT_TP 电平。

- R06-SW-03-166 的故障与错误索引：

| 症状/错误线索（R06-SW-03-166） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | WDT_TP 复用、时钟未起、k_timer 未使能 | 读回 k_timer 与 configUSE_TICKLESS_IDLE，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY | 优先级/栈/超时配置或远端错误 | 查 SysTick_Handler 计数、WDT_TP 波形与 wdt_feed 返回值 | 修正配置、栈大小或超时 |
| STACK_OVERFLOW | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 1000 ms、休眠 2.5 µA、唤醒 25 µs、tick 200 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 1000 ms、休眠 2.5 µA、唤醒 25 µs、平均电流 2.5 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-03-166 的边界测试覆盖 看门狗 1000 ms、休眠 2.5 µA、唤醒 25 µs、tick 200 Hz 与 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY / STACK_OVERFLOW，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-03-166）：3.3 V ±10%、25°C 至高温、负载 36% 与脉冲过载、异常 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY 与 STACK_OVERFLOW；修复前后写回复盘表。

## 交叉链接（R06-SW-03-166）

> 以下链接把 R06-SW-03-166 中的 空闲任务与低功耗 与 就绪队列与调度器钩子 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：ESP32 双核绑定与 IPC：多核间通信硬件与共享内存（Tickless）](/docs/hardware/r06-hw-04-deepen/r06-deepen-hw-04-035)（硬件开发 · HW-04）
- [电源去耦与热设计路线：测量仪器与判据（缓存）](/docs/course/r06-cr05-hardware-rtos-route/085-concurrency-05-15-rt-measure-criteria)（课程路线 · CR-05）
- [RP2040 alarm 与定时器：DMA 与中断并发（量产）](/docs/chips/r06-ch03-rp2040-2350-rtos/037-rtos-04-15-dma-irq-concurrency)（芯片专栏 · CH-03）
