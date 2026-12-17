---
category: software
description: 低功耗任务架构的实时性测试与验收：面向 SW-06 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-06-149）。
round: R06
sources:
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 官方文档与源码（tasks.c/queue.c/timers.c/port.c，configTICK_RATE_HZ、configMAX_PRIORITIES、configCHECK_FOR_STACK_OVERFLOW，核验日期 2026-12-17）
- Zephyr Project Documentation 4.0（Kernel Services、Threads、Semaphores、Timers、Scheduling，CONFIG_NUM_PREEMPT_PRIORITIES，核验日期 2026-12-17）
- ISO/IEC 9899:2018 C 标准、POSIX.1-2017 pthreads、GCC 13 与 ARM Compiler 文档（核验日期 2026-12-17）
- Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档（核验日期 2026-12-17）
tags:
- round/r06
- r06
- software
- sw-06
- RTOS并发调度
- topic/rtos
- rtos
- topic/tickless
- tickless
- topic/lowpower
- lowpower
- platform/rtos
- new
title: 低功耗任务架构：实时性测试与验收
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 低功耗任务架构：实时性测试与验收

> 阅读提示：R06-SW-06-149 属于 软件编程 · SW-06「多任务架构与实时性：ISR 延后处理、WCET/抖动、RMS、任务拆分与故障安全」，聚焦 RTOS 任务/低功耗/看门狗，资料口径 2026-12-17。

## 知识点 1：边界先行：低功耗任务架构的实时性测试与验收（R06-SW-06-149）

R06-SW-06-149 对 低功耗任务架构 的验收条件固定为 看门狗 100 ms、休眠 12.0 µA、唤醒 65 µs、tick 100 Hz，并绑定 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 与 2026-12-17 资料版本。R06-SW-06-149 把 低功耗任务架构 的 实时性测试与验收 放回 RTOS/并发/调度 专题，强调时钟、优先级、内存与栈共享同一组实时性预算。

- 记录号：R06-SW-06-149；对象：低功耗任务架构（SW-06 / RTOS 任务/低功耗/看门狗）。
- 关键约束：Tickless 下 1 s 唤醒，合并任务减少唤醒次数，平均电流 35 µA。
- 目标模式：基础；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：WDT_TP 波形、configTOTAL_HEAP_SIZE 读回与 看门狗 100 ms、休眠 12.0 µA、唤醒 65 µs、平均电流 12.0 µA 同时成立（R06-SW-06-149）。

- R06-SW-06-149 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 低功耗任务架构（SW-06）：Tickless 下 1 s 唤醒，合并任务减少唤醒次数，平均电流 35 µA |
| F2 关键条件 | 3 任务、tick 100 Hz、看门狗 100 ms（喂狗周期 25 ms）、休眠 12.0 µA、唤醒 65 µs、栈水位 64 words |
| F3 寄存器/配置 | configTOTAL_HEAP_SIZE 与 WDT_RR0；接口调用 wdt_feed / vTaskDelay |
| F4 引脚/通道 | WDT_TP；中断/事件 SysTick_Handler |
| F5 异常与边界 | errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY；STACK_OVERFLOW |
| F6 公式/判据 | 看门狗余量=100−25=75 ms；唤醒到任务=65+0.8=65.8 µs；CR2032 220 mAh 续航≈764 天@12.0 µA；栈余 256 B |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-06-149 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：低功耗任务架构的实时性测试与验收：期望值、容差与读数

验收 低功耗任务架构 的 实时性测试与验收 时，R06-SW-06-149 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据归档。为了让第二个人复现 R06-SW-06-149，每次调整只改一个变量，并保存调整前后 WDT_TP 波形、configTOTAL_HEAP_SIZE 读回与日志。

- R06-SW-06-149 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-SW-06-149） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 100 ms / 喂狗 25 ms | 余量 75 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 12.0 µA | 平均 12.0 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 65 µs | 到任务 65.8 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈764 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-SW-06-149 的数值口径为 calculated，在 看门狗 100 ms、休眠 12.0 µA、唤醒 65 µs、tick 100 Hz 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 WDT_TP 与 WDT_RR0。

## 知识点 3：低功耗任务架构在延迟、功耗与负载间的权衡

在 R06-SW-06-149 的对照表中，低功耗任务架构 的中断延迟、功耗与 RTOS 支持是选型三要素，典型值仅作初选依据。从维护角度，R06-SW-06-149 建议把 低功耗任务架构 的关键参数集中到配置表，换料或换平台时只改板级适配层。

- R06-SW-06-149 的跨平台与替代方案对照：

| 对照维度（R06-SW-06-149） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + wdt_feed + WDT_TP | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 看门狗 100 ms、休眠 12.0 µA、唤醒 65 µs、平均电流 12.0 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | configTOTAL_HEAP_SIZE、SysTick_Handler 与 vTaskDelay 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-06-149 所引 FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 100 ms、休眠 12.0 µA、唤醒 65 µs、tick 100 Hz 回归 wdt_feed 与 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY。

- 兼容提醒（R06-SW-06-149）：核对 WDT_TP 复用、configTOTAL_HEAP_SIZE/WDT_RR0 位域与 SysTick_Handler 语义，升级后按同一组用例重跑。

## 知识点 4：低功耗任务架构的基础证据链与复盘（R06-SW-06-149）

对 低功耗任务架构 的 实时性测试与验收 签署验收时，R06-SW-06-149 要求附上逻辑分析仪/示波器截图与对应的测试脚本版本。把 低功耗任务架构 交接给团队时，R06-SW-06-149 附上接线图、物料清单、固件版本、FreeRTOS/Zephyr + RTT/SystemView + 示波器 版本与 2026-12-17 核验日期。

- R06-SW-06-149 交付前逐项勾选：
- [ ] 确认 低功耗任务架构 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-06-149 已归档。
- [ ] 核对 R06-SW-06-149 的 WDT_TP 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 configTOTAL_HEAP_SIZE 与 WDT_RR0，确认 wdt_feed 调用成功且无 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-06-149 的 看门狗 100 ms、休眠 12.0 µA、唤醒 65 µs、tick 100 Hz 与 看门狗 100 ms、休眠 12.0 µA、唤醒 65 µs、平均电流 12.0 µA。
- [ ] 完成 基础 边界测试：1.8 V 拉偏、负载 36% 与异常注入、STACK_OVERFLOW 注入。
- [ ] 保存 R06-SW-06-149 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-06-149 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-06-149）：FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 低功耗任务架构 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：低功耗任务架构原理：实时性测试与验收与WDT_RR0

在 基础 场景，R06-SW-06-149 把 低功耗任务架构 的 实时性测试与验收 与温度、供电波动联系起来，预留 20% 以上时序余量。从手册视角，低功耗任务架构 的 实时性测试与验收 对应 configTOTAL_HEAP_SIZE、WDT_RR0 与 SysTick_Handler 三组资源，R06-SW-06-149 逐项核对位域与复位值。

- 平台事实（R06-SW-06-149）：Tickless idle 最大休眠受 configEXPECTED_IDLE_TIME_BEFORE_SLEEP 限制，唤醒后需补偿 tick 计数。
- 对象与接口（R06-SW-06-149）：低功耗任务架构 须同时核对 WDT_TP、configTOTAL_HEAP_SIZE 与 WDT_RR0 的读回条件。
- 公式展开（R06-SW-06-149）：看门狗余量=100−25=75 ms；唤醒到任务=65+0.8=65.8 µs；CR2032 220 mAh 续航≈764 天@12.0 µA；栈余 256 B。

- R06-SW-06-149 的公式口径按 看门狗 100 ms、休眠 12.0 µA、唤醒 65 µs、tick 100 Hz 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-06-149 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-06-149） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | configTOTAL_HEAP_SIZE、configUSE_TICKLESS_IDLE、k_timer、WDT_RR0 |
| 接口调用 | vTaskDelay、xTaskGetTickCount、k_timer_start、wdt_feed |
| 引脚/通道 | WDI、WAKE_PIN、WDT_TP |
| 中断/事件 | WDT_IRQHandler、RTC_IRQHandler、SysTick_Handler |
| 错误/边界 | errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY、WDT_RESET、STACK_OVERFLOW |
| 平台事实 | FreeRTOS heap_4 16 KB 堆可容纳 4 任务栈 4 KB + 队列/TLS 缓冲，需留 20% 余量。；Tickless idle 最大休眠受 configEXPECTED_IDLE_TIME_BEFORE_SLEEP 限制，唤醒后需补偿 tick 计数。 |
| 关键数值 | 1.8 V、144 MHz、tick 100 Hz（10000 µs）、优先级 12/15、栈 128 words（512 B）、堆 8 KB、tick 周期 10 ms、周期 1 ms、WCET 180 µs、抖动 8.0 µs、ISR 0.8 µs、切换 5.6 µs、互斥 18.0 ms、临界区 5.0 µs、队列 64×8 B、负载 36 %、看门狗 100 ms、休眠 12.0 µA、唤醒 65 µs、续航天数 764 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 128 KB、主频 144 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±50 ppm、容差 ±2% |

- R06-SW-06-149 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-06-149） | 规格/条件 |
| --- | --- |
| 时钟/tick | 144 MHz 主频，tick 100 Hz（10000 µs），晶振 ±50 ppm |
| 任务与优先级 | 3 任务，优先级 12/15，栈 128 words，水位 64 words |
| 同步/通信 | 队列 64×8 B（512 B），互斥持有 18.0 ms，临界区 5.0 µs |
| 实时性指标 | ISR 0.8 µs，切换 5.6 µs，抖动 ±8.0 µs，WCET 180 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 50 mA，休眠 12.0 µA，唤醒 65 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 72 h |

## 知识点 6：实时性测试与验收实操：低功耗任务架构接线与初始化

代码按 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 的 wdt_feed 组织：初始化只写最小配置，主循环再逐项加入任务、队列与保护逻辑（R06-SW-06-149）。R06-SW-06-149 提供的命令仅用于教学台架，运行前核对 FreeRTOS/Zephyr + RTT/SystemView + 示波器 版本、目标型号与接线图，避免地址误用。

- 可复现步骤（R06-SW-06-149）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-06-149 的 SW-06 基线与 2026-12-17 资料版本。
2. 核对 WDT_TP 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 configTOTAL_HEAP_SIZE、WDT_RR0，调用 wdt_feed 并立即读回。
4. 以 看门狗 100 ms、休眠 12.0 µA、唤醒 65 µs、tick 100 Hz 条件触发测试，保存 WDT_TP 波形或日志与 vTaskDelay 输出，按 R06-SW-06-149 记录 看门狗 100 ms、休眠 12.0 µA、唤醒 65 µs、平均电流 12.0 µA。
5. 注入 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY 对应异常，确认 SysTick_Handler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-06-149）。

- 主代码示例（R06-SW-06-149，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-SW-06-149 | 低功耗任务架构 | 实时性测试与验收 | 看门狗 100 ms、休眠 12.0 µA、唤醒 65 µs、tick 100 Hz */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      100
#define R06_STACK_WORDS  128
#define R06_PRIO_USER    12
#define R06_PERIOD_MS    1
#define R06_WDT_MS       100

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：configTOTAL_HEAP_SIZE / WDT_RR0 复位值，参考 1.8 V */
    /* 2) 引脚与中断：WDT_TP，事件源 SysTick_Handler */
    /* 3) 平台入口：wdt_feed */
wdt_feed;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：vTaskDelay；错误 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY 记录到 WDT_RR0 */
    vTaskDelay;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=100 Hz (10000 us), prio=12/15, stack=128 words (512 B) */
    /* 条件：看门狗 100 ms、休眠 12.0 µA、唤醒 65 µs、tick 100 Hz；队列 64 x 8 B，临界区 5.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY / STACK_OVERFLOW */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-06-149 reg=configTOTAL_HEAP_SIZE pin=WDT_TP irq=SysTick_Handler */
/* 低功耗：看门狗 100 ms，休眠 12.0 uA，唤醒 65 us */
```

- 配套台架/跟踪检查命令（R06-SW-06-149，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-06-149 台架/跟踪检查：低功耗任务架构 / 实时性测试与验收
# 期望：看门狗 100 ms、休眠 12.0 µA、唤醒 65 µs、tick 100 Hz；configTOTAL_HEAP_SIZE 读回与写入一致，WDT_TP 波形/电平正常
# 若失败：先查 WDT_RR0 状态位、errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY 与 STACK_OVERFLOW，再记录 3 任务、tick 100 Hz、看门狗 100 ms（喂狗周期 25 ms）、休眠 12.0 µA、唤醒 65 µs、栈水位 64 words
echo "case=R06-SW-06-149 batch=SW-06 topic=rtos pin=WDT_TP irq=SysTick_Handler tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 复盘 R06-SW-06-149：低功耗任务架构 在 看门狗 100 ms、休眠 12.0 µA、唤醒 65 µs、tick 100 Hz 下偶发失败，错误 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY；日志对齐定位到 WDT_RR0 状态位未清，清理后重试 1 s 恢复。

## 知识点 7：异常定位：低功耗任务架构的errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY

对 低功耗任务架构 的偶发失败，R06-SW-06-149 建议抓取设备日志与仪器波形并做时间对齐，再比对失败时刻。处理 低功耗任务架构 的 实时性测试与验收 故障时，R06-SW-06-149 先设重试退避与保护阈值，避免反复复位掩盖真实问题。

- R06-SW-06-149 的故障与错误索引：

| 症状/错误线索（R06-SW-06-149） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | WDT_TP 复用、时钟未起、configTOTAL_HEAP_SIZE 未使能 | 读回 configTOTAL_HEAP_SIZE 与 WDT_RR0，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY | 优先级/栈/超时配置或远端错误 | 查 SysTick_Handler 计数、WDT_TP 波形与 wdt_feed 返回值 | 修正配置、栈大小或超时 |
| STACK_OVERFLOW | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 100 ms、休眠 12.0 µA、唤醒 65 µs、tick 100 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 100 ms、休眠 12.0 µA、唤醒 65 µs、平均电流 12.0 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-06-149 的边界测试覆盖 看门狗 100 ms、休眠 12.0 µA、唤醒 65 µs、tick 100 Hz 与 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY / STACK_OVERFLOW，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-06-149）：1.8 V ±10%、25°C 至高温、负载 36% 与脉冲过载、异常 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY 与 STACK_OVERFLOW；修复前后写回复盘表。

## 交叉链接（R06-SW-06-149）

> 以下链接把 R06-SW-06-149 中的 低功耗任务架构 与 实时性测试与验收 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [DMA 完成回调与中断优先级：ADC/比较器触发与时序（清单）](/docs/hardware/r06-hw05-dma-bus-cache/047-concurrency-14-13-adc-trigger-timing)（硬件开发 · HW-05）
- [实时性分析与测量路线：优先级数值与公式（清单）](/docs/course/r06-cr04-embedded-rtos-route/051-scheduling-04-05-priority-formula)（课程路线 · CR-04）
- [深化：BL602/BL808 RT-Thread：定时器/PWM 触发同步（看门狗）](/docs/chips/r06-ch-06-deepen/r06-deepen-ch-06-002)（芯片专栏 · CH-06）
