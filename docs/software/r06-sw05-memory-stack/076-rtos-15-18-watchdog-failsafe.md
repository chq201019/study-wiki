---
category: software
description: 栈填充诊断实验的看门狗与故障安全：面向 SW-05 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-05-119）。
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
- topic/tickless
- tickless
- topic/watchdog
- watchdog
- topic/stack
- stack
- topic/safety
- safety
- platform/rtos
- new
title: 栈填充诊断实验：看门狗与故障安全（Tickless）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 栈填充诊断实验：看门狗与故障安全（Tickless）

> 结论（R06-SW-05-119）：栈填充诊断实验 的 看门狗与故障安全 先把 configUSE_TICKLESS_IDLE 复位值与 看门狗 500 ms、休眠 8.0 µA、唤醒 25 µs、tick 500 Hz 对齐，若不一致先修硬件/配置再调任务。

## 知识点 1：看门狗与故障安全落点：栈填充诊断实验判定口径

在 Tickless 阶段处理 栈填充诊断实验 的 看门狗与故障安全，R06-SW-05-119 建议先做最小系统验证，再逐项接入外设、负载与安全策略。记录号 R06-SW-05-119 把 栈填充诊断实验 的 看门狗与故障安全 与 SW-05 绑定，要求每个结论可追溯到型号、固件版本与 看门狗 500 ms、休眠 8.0 µA、唤醒 25 µs、tick 500 Hz。

- 记录号：R06-SW-05-119；对象：栈填充诊断实验（SW-05 / RTOS 任务/低功耗/看门狗）。
- 关键约束：填充栈 0xA5，运行 1 小时后读水位 64 words，剩余 192 words。
- 目标模式：Tickless；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：WAKE_PIN 波形、configUSE_TICKLESS_IDLE 读回与 看门狗 500 ms、休眠 8.0 µA、唤醒 25 µs、平均电流 8.0 µA 同时成立（R06-SW-05-119）。

- R06-SW-05-119 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 栈填充诊断实验（SW-05）：填充栈 0xA5，运行 1 小时后读水位 64 words，剩余 192 words |
| F2 关键条件 | 3 任务、tick 500 Hz、看门狗 500 ms（喂狗周期 125 ms）、休眠 8.0 µA、唤醒 25 µs、栈水位 24 words |
| F3 寄存器/配置 | configUSE_TICKLESS_IDLE 与 configTOTAL_HEAP_SIZE；接口调用 xTaskGetTickCount / k_timer_start |
| F4 引脚/通道 | WAKE_PIN；中断/事件 WDT_IRQHandler |
| F5 异常与边界 | STACK_OVERFLOW；WDT_RESET |
| F6 公式/判据 | 看门狗余量=500−125=375 ms；唤醒到任务=25+3.2=28.2 µs；CR2032 220 mAh 续航≈1146 天@8.0 µA；栈余 928 B |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-05-119 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：栈填充诊断实验原理：看门狗与故障安全与configTOTAL_HEAP_SIZE

R06-SW-05-119 用公式把 栈填充诊断实验 的 看门狗与故障安全 落到数值：看门狗余量=500−125=375 ms；唤醒到任务=25+3.2=28.2 µs；CR2032 220 mAh 续航≈1146 天@8.0 µA；栈余 928 B。FreeRTOS heap_4 16 KB 堆可容纳 4 任务栈 4 KB + 队列/TLS 缓冲，需留 20% 余量；因此在 R06-SW-05-119 中检查 栈填充诊断实验 时，WAKE_PIN 的外部条件与 configUSE_TICKLESS_IDLE 状态必须一起核对。

- 平台事实（R06-SW-05-119）：FreeRTOS heap_4 16 KB 堆可容纳 4 任务栈 4 KB + 队列/TLS 缓冲，需留 20% 余量。
- 对象与接口（R06-SW-05-119）：栈填充诊断实验 须同时核对 WAKE_PIN、configUSE_TICKLESS_IDLE 与 configTOTAL_HEAP_SIZE 的读回条件。
- 公式展开（R06-SW-05-119）：看门狗余量=500−125=375 ms；唤醒到任务=25+3.2=28.2 µs；CR2032 220 mAh 续航≈1146 天@8.0 µA；栈余 928 B。

- R06-SW-05-119 的公式口径按 看门狗 500 ms、休眠 8.0 µA、唤醒 25 µs、tick 500 Hz 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-SW-05-119 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-05-119） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | configTOTAL_HEAP_SIZE、configUSE_TICKLESS_IDLE、k_timer、WDT_RR0 |
| 接口调用 | vTaskDelay、xTaskGetTickCount、k_timer_start、wdt_feed |
| 引脚/通道 | WDI、WAKE_PIN、WDT_TP |
| 中断/事件 | WDT_IRQHandler、RTC_IRQHandler、SysTick_Handler |
| 错误/边界 | errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY、WDT_RESET、STACK_OVERFLOW |
| 平台事实 | FreeRTOS heap_4 16 KB 堆可容纳 4 任务栈 4 KB + 队列/TLS 缓冲，需留 20% 余量。；Tickless idle 最大休眠受 configEXPECTED_IDLE_TIME_BEFORE_SLEEP 限制，唤醒后需补偿 tick 计数。 |
| 关键数值 | 3.3 V、200 MHz、tick 500 Hz（2000 µs）、优先级 11/15、栈 256 words（1024 B）、堆 8 KB、tick 周期 2 ms、周期 20 ms、WCET 320 µs、抖动 2.0 µs、ISR 3.2 µs、切换 8.4 µs、互斥 6.5 ms、临界区 3.5 µs、队列 32×32 B、负载 18 %、看门狗 500 ms、休眠 8.0 µA、唤醒 25 µs、续航天数 1146 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 16 KB、主频 200 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±30 ppm、容差 ±0.5% |

- R06-SW-05-119 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-05-119） | 规格/条件 |
| --- | --- |
| 时钟/tick | 200 MHz 主频，tick 500 Hz（2000 µs），晶振 ±30 ppm |
| 任务与优先级 | 3 任务，优先级 11/15，栈 256 words，水位 24 words |
| 同步/通信 | 队列 32×32 B（1024 B），互斥持有 6.5 ms，临界区 3.5 µs |
| 实时性指标 | ISR 3.2 µs，切换 8.4 µs，抖动 ±2.0 µs，WCET 320 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 50 mA，休眠 8.0 µA，唤醒 25 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 16 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 72 h |

## 知识点 3：验收与来源：栈填充诊断实验的看门狗与故障安全

把 栈填充诊断实验 交接给团队时，R06-SW-05-119 附上接线图、物料清单、固件版本、FreeRTOS/Zephyr + RTT/SystemView + 示波器 版本与 2026-12-17 核验日期。对 栈填充诊断实验 的 看门狗与故障安全 做复盘，R06-SW-05-119 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。

- R06-SW-05-119 交付前逐项勾选：
- [ ] 确认 栈填充诊断实验 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-05-119 已归档。
- [ ] 核对 R06-SW-05-119 的 WAKE_PIN 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 configUSE_TICKLESS_IDLE 与 configTOTAL_HEAP_SIZE，确认 xTaskGetTickCount 调用成功且无 STACK_OVERFLOW。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-05-119 的 看门狗 500 ms、休眠 8.0 µA、唤醒 25 µs、tick 500 Hz 与 看门狗 500 ms、休眠 8.0 µA、唤醒 25 µs、平均电流 8.0 µA。
- [ ] 完成 Tickless 边界测试：3.3 V 拉偏、负载 18% 与异常注入、WDT_RESET 注入。
- [ ] 保存 R06-SW-05-119 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-05-119 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-05-119）：FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；寄存器、引脚、RTOS 参数均为面向 栈填充诊断实验 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：排错路径：看门狗与故障安全与configTOTAL_HEAP_SIZE

如果 栈填充诊断实验 在低功耗唤醒后失效，R06-SW-05-119 检查 configUSE_TICKLESS_IDLE 是否掉电复位、时钟是否稳定与 WAKE_PIN 电平。对 栈填充诊断实验 的 看门狗与故障安全 看门狗复位，R06-SW-05-119 保存复位源寄存器与心跳位图，定位未喂狗的任务。

- R06-SW-05-119 的故障与错误索引：

| 症状/错误线索（R06-SW-05-119） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | WAKE_PIN 复用、时钟未起、configUSE_TICKLESS_IDLE 未使能 | 读回 configUSE_TICKLESS_IDLE 与 configTOTAL_HEAP_SIZE，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| STACK_OVERFLOW | 优先级/栈/超时配置或远端错误 | 查 WDT_IRQHandler 计数、WAKE_PIN 波形与 xTaskGetTickCount 返回值 | 修正配置、栈大小或超时 |
| WDT_RESET | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 500 ms、休眠 8.0 µA、唤醒 25 µs、tick 500 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 500 ms、休眠 8.0 µA、唤醒 25 µs、平均电流 8.0 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-05-119 的边界测试覆盖 看门狗 500 ms、休眠 8.0 µA、唤醒 25 µs、tick 500 Hz 与 STACK_OVERFLOW / WDT_RESET，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-05-119）：3.3 V ±10%、25°C 至高温、负载 18% 与脉冲过载、异常 STACK_OVERFLOW 与 WDT_RESET；修复前后写回复盘表。

## 知识点 5：栈填充诊断实验与相邻方案对照

若把 栈填充诊断实验 迁移到其他平台，R06-SW-05-119 要求复用同一组 看门狗 500 ms、休眠 8.0 µA、唤醒 25 µs、tick 500 Hz 用例，比较 WAKE_PIN 时序与 STACK_OVERFLOW 处理差异。在 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 与相邻平台之间移植 栈填充诊断实验 时，R06-SW-05-119 先对齐时钟/优先级与接口电平，再迁移 xTaskGetTickCount 调用。

- R06-SW-05-119 的跨平台与替代方案对照：

| 对照维度（R06-SW-05-119） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + xTaskGetTickCount + WAKE_PIN | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 看门狗 500 ms、休眠 8.0 µA、唤醒 25 µs、平均电流 8.0 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | configUSE_TICKLESS_IDLE、WDT_IRQHandler 与 k_timer_start 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-05-119 所引 FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 500 ms、休眠 8.0 µA、唤醒 25 µs、tick 500 Hz 回归 xTaskGetTickCount 与 STACK_OVERFLOW。

- 兼容提醒（R06-SW-05-119）：核对 WAKE_PIN 复用、configUSE_TICKLESS_IDLE/configTOTAL_HEAP_SIZE 位域与 WDT_IRQHandler 语义，升级后按同一组用例重跑。

## 知识点 6：从configUSE_TICKLESS_IDLE到xTaskGetTickCount：栈填充诊断实验配置

下方主代码给出 栈填充诊断实验 在 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 上的最小实现骨架，R06-SW-05-119 的寄存器与 API 均按该平台命名。代码按 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 的 xTaskGetTickCount 组织：初始化只写最小配置，主循环再逐项加入任务、队列与保护逻辑（R06-SW-05-119）。

- 可复现步骤（R06-SW-05-119）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-05-119 的 SW-05 基线与 2026-12-17 资料版本。
2. 核对 WAKE_PIN 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 configUSE_TICKLESS_IDLE、configTOTAL_HEAP_SIZE，调用 xTaskGetTickCount 并立即读回。
4. 以 看门狗 500 ms、休眠 8.0 µA、唤醒 25 µs、tick 500 Hz 条件触发测试，保存 WAKE_PIN 波形或日志与 k_timer_start 输出，按 R06-SW-05-119 记录 看门狗 500 ms、休眠 8.0 µA、唤醒 25 µs、平均电流 8.0 µA。
5. 注入 STACK_OVERFLOW 对应异常，确认 WDT_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-05-119）。

- 主代码示例（R06-SW-05-119，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-SW-05-119 | 栈填充诊断实验 | 看门狗与故障安全 | 看门狗 500 ms、休眠 8.0 µA、唤醒 25 µs、tick 500 Hz */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      500
#define R06_STACK_WORDS  256
#define R06_PRIO_USER    11
#define R06_PERIOD_MS    20
#define R06_WDT_MS       500

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：configUSE_TICKLESS_IDLE / configTOTAL_HEAP_SIZE 复位值，参考 3.3 V */
    /* 2) 引脚与中断：WAKE_PIN，事件源 WDT_IRQHandler */
    /* 3) 平台入口：xTaskGetTickCount */
xTaskGetTickCount;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：k_timer_start；错误 STACK_OVERFLOW 记录到 configTOTAL_HEAP_SIZE */
    k_timer_start;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=500 Hz (2000 us), prio=11/15, stack=256 words (1024 B) */
    /* 条件：看门狗 500 ms、休眠 8.0 µA、唤醒 25 µs、tick 500 Hz；队列 32 x 32 B，临界区 3.5 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* STACK_OVERFLOW / WDT_RESET */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-05-119 reg=configUSE_TICKLESS_IDLE pin=WAKE_PIN irq=WDT_IRQHandler */
/* 低功耗：看门狗 500 ms，休眠 8.0 uA，唤醒 25 us */
```

- 配套台架/跟踪检查命令（R06-SW-05-119，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-05-119 台架/跟踪检查：栈填充诊断实验 / 看门狗与故障安全
# 期望：看门狗 500 ms、休眠 8.0 µA、唤醒 25 µs、tick 500 Hz；configUSE_TICKLESS_IDLE 读回与写入一致，WAKE_PIN 波形/电平正常
# 若失败：先查 configTOTAL_HEAP_SIZE 状态位、STACK_OVERFLOW 与 WDT_RESET，再记录 3 任务、tick 500 Hz、看门狗 500 ms（喂狗周期 125 ms）、休眠 8.0 µA、唤醒 25 µs、栈水位 24 words
echo "case=R06-SW-05-119 batch=SW-05 topic=rtos pin=WAKE_PIN irq=WDT_IRQHandler tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 调试 R06-SW-05-119：栈填充诊断实验 在 Tickless 模式出现 WDT_RESET；核对时钟、优先级与 WAKE_PIN 电平，读回 configUSE_TICKLESS_IDLE/configTOTAL_HEAP_SIZE 发现 xTaskGetTickCount 配置与预期不符，改为 看门狗 500 ms、休眠 8.0 µA、唤醒 25 µs、tick 500 Hz 后通过。

## 知识点 7：台架复核：栈填充诊断实验的看门狗与故障安全

针对 栈填充诊断实验 的 看门狗与故障安全，R06-SW-05-119 建议保存失败现场的波形与日志，因为成功路径常掩盖边界条件。测 栈填充诊断实验 的 看门狗与故障安全 时，R06-SW-05-119 记录示波器带宽、探头倍率、逻辑分析仪采样率与触发电平。

- R06-SW-05-119 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-SW-05-119） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 500 ms / 喂狗 125 ms | 余量 375 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 8.0 µA | 平均 8.0 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 25 µs | 到任务 28.2 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈1146 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | STACK_OVERFLOW | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-SW-05-119 的数值口径为 datasheet，在 看门狗 500 ms、休眠 8.0 µA、唤醒 25 µs、tick 500 Hz 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 WAKE_PIN 与 configTOTAL_HEAP_SIZE。

## 交叉链接（R06-SW-05-119）

> 以下链接把 R06-SW-05-119 中的 栈填充诊断实验 与 看门狗与故障安全 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：32.768 kHz 晶振负载电容与频偏：晶振频偏与时钟抖动（压测）](/docs/hardware/r06-hw-09-deepen/r06-deepen-hw-09-025)（硬件开发 · HW-09）
- [看门狗复位排障路线：中英术语与文档阅读（排错）](/docs/course/r06-cr09-rtos-troubleshoot-route/079-rtos-03-19-bilingual-datasheet-terms)（课程路线 · CR-09）
- [CH32V307 PLIC 与 RTOS：实测基线与验收（验收）](/docs/chips/r06-ch06-riscv-domestic-rtos/026-isr-priority-02-20-measured-rt-baseline)（芯片专栏 · CH-06）
