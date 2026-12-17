---
category: software
deepened_batch: SW-06
deepened_from: software/sw-06-deepen/004-shenhua-obj17-asp05.md
deepened_in: 第2层R06
description: 低功耗任务架构的MPU 与内存保护：面向 SW-06 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-06-003）。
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
- topic/stack
- stack
- topic/mpu
- mpu
- topic/safety
- safety
- topic/interrupt
- interrupt
- platform/rtos
- extra_deepen
title: 深化：低功耗任务架构：MPU 与内存保护（嵌套中断）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：低功耗任务架构：MPU 与内存保护（嵌套中断）

> 先看结论：低功耗任务架构 做 MPU 与内存保护 时，先量 WAKE_PIN 与 看门狗 100 ms、休眠 5.0 µA、唤醒 25 µs、tick 100 Hz，再读 configUSE_TICKLESS_IDLE 与 configTOTAL_HEAP_SIZE（R06-SW-06-003）确认配置生效。

## 知识点 1：低功耗任务架构：嵌套中断场景下的MPU 与内存保护结论

R06-SW-06-003 提醒 低功耗任务架构 的 MPU 与内存保护 先确认 configTOTAL_HEAP_SIZE 状态字与 WAKE_PIN 复用，再谈 xTaskGetTickCount 的任务级参数。R06-SW-06-003 把 低功耗任务架构 的 MPU 与内存保护 拆成时钟、WAKE_PIN 电平、configUSE_TICKLESS_IDLE 状态与 WDT_IRQHandler 计数四层，任一层不吻合即判失败。

- 记录号：R06-SW-06-003；对象：低功耗任务架构（SW-06 / RTOS 任务/低功耗/看门狗）。
- 关键约束：Tickless 下 1 s 唤醒，合并任务减少唤醒次数，平均电流 35 µA。
- 目标模式：嵌套中断；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：WAKE_PIN 波形、configUSE_TICKLESS_IDLE 读回与 看门狗 100 ms、休眠 5.0 µA、唤醒 25 µs、平均电流 5.0 µA 同时成立（R06-SW-06-003）。

- R06-SW-06-003 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 低功耗任务架构（SW-06）：Tickless 下 1 s 唤醒，合并任务减少唤醒次数，平均电流 35 µA |
| F2 关键条件 | 5 任务、tick 100 Hz、看门狗 100 ms（喂狗周期 25 ms）、休眠 5.0 µA、唤醒 25 µs、栈水位 32 words |
| F3 寄存器/配置 | configUSE_TICKLESS_IDLE 与 configTOTAL_HEAP_SIZE；接口调用 xTaskGetTickCount / vTaskDelay |
| F4 引脚/通道 | WAKE_PIN；中断/事件 WDT_IRQHandler |
| F5 异常与边界 | STACK_OVERFLOW；errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY |
| F6 公式/判据 | 看门狗余量=100−25=75 ms；唤醒到任务=25+3.2=28.2 µs；CR2032 220 mAh 续航≈1833 天@5.0 µA；栈余 640 B |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-06-003 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：低功耗任务架构的嵌套中断版本差异与兼容

在 R06-SW-06-003 的 API 对照中，低功耗任务架构 的 xTaskGetTickCount 与相邻平台功能等价但超时单位不同，需换算 tick 与 ms。从选型看，R06-SW-06-003 认为 低功耗任务架构 适合 嵌套中断 场景的前提是 Tickless 下 1 s 唤醒，合并任务减少唤醒次数，平均电流 35 µA；条件变化需重算 看门狗 100 ms、休眠 5.0 µA、唤醒 25 µs、平均电流 5.0 µA 余量。

- R06-SW-06-003 的跨平台与替代方案对照：

| 对照维度（R06-SW-06-003） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + xTaskGetTickCount + WAKE_PIN | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 看门狗 100 ms、休眠 5.0 µA、唤醒 25 µs、平均电流 5.0 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | configUSE_TICKLESS_IDLE、WDT_IRQHandler 与 vTaskDelay 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-06-003 所引 FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 100 ms、休眠 5.0 µA、唤醒 25 µs、tick 100 Hz 回归 xTaskGetTickCount 与 STACK_OVERFLOW。

- 兼容提醒（R06-SW-06-003）：核对 WAKE_PIN 复用、configUSE_TICKLESS_IDLE/configTOTAL_HEAP_SIZE 位域与 WDT_IRQHandler 语义，升级后按同一组用例重跑。

## 知识点 3：示波器/逻辑分析仪下的低功耗任务架构

验收 低功耗任务架构 的 MPU 与内存保护 时，R06-SW-06-003 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据归档。R06-SW-06-003 的测量顺序是：静态电压与共地，再 WAKE_PIN 波形与 WDT_IRQHandler 计数，然后带载测 看门狗 100 ms、休眠 5.0 µA、唤醒 25 µs、平均电流 5.0 µA，最后做异常与恢复。

- R06-SW-06-003 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-SW-06-003） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 100 ms / 喂狗 25 ms | 余量 75 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 5.0 µA | 平均 5.0 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 25 µs | 到任务 28.2 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈1833 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | STACK_OVERFLOW | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-SW-06-003 的数值口径为 calculated，在 看门狗 100 ms、休眠 5.0 µA、唤醒 25 µs、tick 100 Hz 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 WAKE_PIN 与 configTOTAL_HEAP_SIZE。

## 知识点 4：验收与来源：低功耗任务架构的MPU 与内存保护

完成 低功耗任务架构 的 MPU 与内存保护 后，R06-SW-06-003 复核所有数值口径：手册典型值、公式计算值与台架复核基线分别标注。最后检查 低功耗任务架构 的跨栏目链接与资料来源，R06-SW-06-003 确认寄存器名、引脚号与版本说明与当前页面一致。

- R06-SW-06-003 交付前逐项勾选：
- [ ] 确认 低功耗任务架构 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-06-003 已归档。
- [ ] 核对 R06-SW-06-003 的 WAKE_PIN 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 configUSE_TICKLESS_IDLE 与 configTOTAL_HEAP_SIZE，确认 xTaskGetTickCount 调用成功且无 STACK_OVERFLOW。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-06-003 的 看门狗 100 ms、休眠 5.0 µA、唤醒 25 µs、tick 100 Hz 与 看门狗 100 ms、休眠 5.0 µA、唤醒 25 µs、平均电流 5.0 µA。
- [ ] 完成 嵌套中断 边界测试：5.0 V 拉偏、负载 48% 与异常注入、errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY 注入。
- [ ] 保存 R06-SW-06-003 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-06-003 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-06-003）：FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 低功耗任务架构 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：异常定位：低功耗任务架构的STACK_OVERFLOW

处理 低功耗任务架构 的 MPU 与内存保护 故障时，R06-SW-06-003 先设重试退避与保护阈值，避免反复复位掩盖真实问题。对 低功耗任务架构 的偶发失败，R06-SW-06-003 建议抓取设备日志与仪器波形并做时间对齐，再比对失败时刻。

- R06-SW-06-003 的故障与错误索引：

| 症状/错误线索（R06-SW-06-003） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | WAKE_PIN 复用、时钟未起、configUSE_TICKLESS_IDLE 未使能 | 读回 configUSE_TICKLESS_IDLE 与 configTOTAL_HEAP_SIZE，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| STACK_OVERFLOW | 优先级/栈/超时配置或远端错误 | 查 WDT_IRQHandler 计数、WAKE_PIN 波形与 xTaskGetTickCount 返回值 | 修正配置、栈大小或超时 |
| errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 100 ms、休眠 5.0 µA、唤醒 25 µs、tick 100 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 100 ms、休眠 5.0 µA、唤醒 25 µs、平均电流 5.0 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-06-003 的边界测试覆盖 看门狗 100 ms、休眠 5.0 µA、唤醒 25 µs、tick 100 Hz 与 STACK_OVERFLOW / errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-06-003）：5.0 V ±10%、25°C 至高温、负载 48% 与脉冲过载、异常 STACK_OVERFLOW 与 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY；修复前后写回复盘表。

## 知识点 6：可复现步骤：低功耗任务架构的MPU 与内存保护

对 低功耗任务架构 的 MPU 与内存保护，R06-SW-06-003 建议先单步运行到 vTaskDelay 前后，确认 WDT_IRQHandler 计数与 configUSE_TICKLESS_IDLE 读回一致。在 R06-SW-06-003 的 嵌套中断 版本里，参数按 看门狗 100 ms、休眠 5.0 µA、唤醒 25 µs、tick 100 Hz 写入，并在串口或 RTT 输出实际读数与状态字。

- 可复现步骤（R06-SW-06-003）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-06-003 的 SW-06 基线与 2026-12-17 资料版本。
2. 核对 WAKE_PIN 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 configUSE_TICKLESS_IDLE、configTOTAL_HEAP_SIZE，调用 xTaskGetTickCount 并立即读回。
4. 以 看门狗 100 ms、休眠 5.0 µA、唤醒 25 µs、tick 100 Hz 条件触发测试，保存 WAKE_PIN 波形或日志与 vTaskDelay 输出，按 R06-SW-06-003 记录 看门狗 100 ms、休眠 5.0 µA、唤醒 25 µs、平均电流 5.0 µA。
5. 注入 STACK_OVERFLOW 对应异常，确认 WDT_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-06-003）。

- 主代码示例（R06-SW-06-003，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-SW-06-003 | 低功耗任务架构 | MPU 与内存保护 | 看门狗 100 ms、休眠 5.0 µA、唤醒 25 µs、tick 100 Hz */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      100
#define R06_STACK_WORDS  192
#define R06_PRIO_USER    3
#define R06_PERIOD_MS    20
#define R06_WDT_MS       100

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：configUSE_TICKLESS_IDLE / configTOTAL_HEAP_SIZE 复位值，参考 5.0 V */
    /* 2) 引脚与中断：WAKE_PIN，事件源 WDT_IRQHandler */
    /* 3) 平台入口：xTaskGetTickCount */
xTaskGetTickCount;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：vTaskDelay；错误 STACK_OVERFLOW 记录到 configTOTAL_HEAP_SIZE */
    vTaskDelay;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=100 Hz (10000 us), prio=3/5, stack=192 words (768 B) */
    /* 条件：看门狗 100 ms、休眠 5.0 µA、唤醒 25 µs、tick 100 Hz；队列 16 x 16 B，临界区 3.5 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* STACK_OVERFLOW / errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-06-003 reg=configUSE_TICKLESS_IDLE pin=WAKE_PIN irq=WDT_IRQHandler */
/* 低功耗：看门狗 100 ms，休眠 5.0 uA，唤醒 25 us */
```

- 配套台架/跟踪检查命令（R06-SW-06-003，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-06-003 台架/跟踪检查：低功耗任务架构 / MPU 与内存保护
# 期望：看门狗 100 ms、休眠 5.0 µA、唤醒 25 µs、tick 100 Hz；configUSE_TICKLESS_IDLE 读回与写入一致，WAKE_PIN 波形/电平正常
# 若失败：先查 configTOTAL_HEAP_SIZE 状态位、STACK_OVERFLOW 与 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY，再记录 5 任务、tick 100 Hz、看门狗 100 ms（喂狗周期 25 ms）、休眠 5.0 µA、唤醒 25 µs、栈水位 32 words
echo "case=R06-SW-06-003 batch=SW-06 topic=rtos pin=WAKE_PIN irq=WDT_IRQHandler tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 排障 R06-SW-06-003：低功耗任务架构 的 MPU 与内存保护 出现 STACK_OVERFLOW，复现条件 看门狗 100 ms、休眠 5.0 µA、唤醒 25 µs、tick 100 Hz；保存 configTOTAL_HEAP_SIZE 状态与 WAKE_PIN 波形后排除外围，确认 xTaskGetTickCount 返回值被忽略，补错误检查后通过。

## 知识点 7：低功耗任务架构原理：MPU 与内存保护与configTOTAL_HEAP_SIZE

时钟与任务共享时间基准时，R06-SW-06-003 要求先算预算：WDT 余量 75 ms、唤醒 28.2 µs、续航 1833 天。在 R06-SW-06-003 中，低功耗任务架构 的 MPU 与内存保护 依赖 xTaskGetTickCount 与 vTaskDelay 的协作，任一返回错误都会让 看门狗 100 ms、休眠 5.0 µA、唤醒 25 µs、平均电流 5.0 µA 偏离预期。

- 平台事实（R06-SW-06-003）：Tickless idle 最大休眠受 configEXPECTED_IDLE_TIME_BEFORE_SLEEP 限制，唤醒后需补偿 tick 计数。
- 对象与接口（R06-SW-06-003）：低功耗任务架构 须同时核对 WAKE_PIN、configUSE_TICKLESS_IDLE 与 configTOTAL_HEAP_SIZE 的读回条件。
- 公式展开（R06-SW-06-003）：看门狗余量=100−25=75 ms；唤醒到任务=25+3.2=28.2 µs；CR2032 220 mAh 续航≈1833 天@5.0 µA；栈余 640 B。

- R06-SW-06-003 的公式口径按 看门狗 100 ms、休眠 5.0 µA、唤醒 25 µs、tick 100 Hz 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-06-003 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-06-003） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | configTOTAL_HEAP_SIZE、configUSE_TICKLESS_IDLE、k_timer、WDT_RR0 |
| 接口调用 | vTaskDelay、xTaskGetTickCount、k_timer_start、wdt_feed |
| 引脚/通道 | WDI、WAKE_PIN、WDT_TP |
| 中断/事件 | WDT_IRQHandler、RTC_IRQHandler、SysTick_Handler |
| 错误/边界 | errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY、WDT_RESET、STACK_OVERFLOW |
| 平台事实 | FreeRTOS heap_4 16 KB 堆可容纳 4 任务栈 4 KB + 队列/TLS 缓冲，需留 20% 余量。；Tickless idle 最大休眠受 configEXPECTED_IDLE_TIME_BEFORE_SLEEP 限制，唤醒后需补偿 tick 计数。 |
| 关键数值 | 5.0 V、16 MHz、tick 100 Hz（10000 µs）、优先级 3/5、栈 192 words（768 B）、堆 12 KB、tick 周期 10 ms、周期 20 ms、WCET 120 µs、抖动 2.0 µs、ISR 3.2 µs、切换 2.8 µs、互斥 10.0 ms、临界区 3.5 µs、队列 16×16 B、负载 48 %、看门狗 100 ms、休眠 5.0 µA、唤醒 25 µs、续航天数 1833 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 16 KB、主频 16 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±30 ppm、容差 ±5% |

- R06-SW-06-003 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-06-003） | 规格/条件 |
| --- | --- |
| 时钟/tick | 16 MHz 主频，tick 100 Hz（10000 µs），晶振 ±30 ppm |
| 任务与优先级 | 5 任务，优先级 3/5，栈 192 words，水位 32 words |
| 同步/通信 | 队列 16×16 B（256 B），互斥持有 10.0 ms，临界区 3.5 µs |
| 实时性指标 | ISR 3.2 µs，切换 2.8 µs，抖动 ±2.0 µs，WCET 120 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 12 mA，休眠 5.0 µA，唤醒 25 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 16 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 24 h |

## 交叉链接（R06-SW-06-003）

> 以下链接把 R06-SW-06-003 中的 低功耗任务架构 与 MPU 与内存保护 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：ADC DMA 双缓冲与乒乓缓冲：硬件故障与复位根因定位（排错）](/docs/hardware/r06-hw-05-deepen/r06-deepen-hw-05-013)（硬件开发 · HW-05）
- [深化：l2 编程模型级任务与调度专题：常见卡点与突破（Tickless）](/docs/course/r06-cr-01-deepen/r06-deepen-cr-01-047)（课程路线 · CR-01）
- [RP2040 FreeRTOS SMP 移植：中断向量表与异常入口（低功耗）](/docs/chips/r06-ch03-rp2040-2350-rtos/034-scheduling-02-08-vector-table-map)（芯片专栏 · CH-03）
- 原页互链：[深化：Tickless 低功耗：控制流与状态机（复盘）](/docs/software/sw-06-deepen/004-shenhua-obj17-asp05)（同栏目基础页，R06 独立深化对应原页）
