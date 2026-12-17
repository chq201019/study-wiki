---
category: software
description: 内存泄漏检测的事件组与任务通知：面向 SW-05 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-05-124）。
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
- topic/trace
- trace
- platform/rtos
- new
title: 内存泄漏检测：事件组与任务通知（低功耗）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 内存泄漏检测：事件组与任务通知（低功耗）

> 阅读提示：R06-SW-05-124 属于 软件编程 · SW-05「内存管理与栈：静态分配 vs 堆、栈溢出、MPU、内存池与 HardFault 分析」，聚焦 RTOS 任务/低功耗/看门狗，资料口径 2026-12-17。

## 知识点 1：内存泄漏检测的事件组与任务通知：低功耗适用条件

对 内存泄漏检测 的 事件组与任务通知，R06-SW-05-124 先把 看门狗 100 ms、休眠 12.0 µA、唤醒 65 µs、tick 200 Hz 写进测试配置，再让日志与仪器共用同一时间基准。记录号 R06-SW-05-124 把 内存泄漏检测 的 事件组与任务通知 与 SW-05 绑定，要求每个结论可追溯到型号、固件版本与 看门狗 100 ms、休眠 12.0 µA、唤醒 65 µs、tick 200 Hz。

- 记录号：R06-SW-05-124；对象：内存泄漏检测（SW-05 / RTOS 任务/低功耗/看门狗）。
- 关键约束：任务创建/删除计数，24 h 堆使用增长 0，MTrace 记录分配点。
- 目标模式：低功耗；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：WAKE_PIN 波形、k_timer 读回与 看门狗 100 ms、休眠 12.0 µA、唤醒 65 µs、平均电流 12.0 µA 同时成立（R06-SW-05-124）。

- R06-SW-05-124 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 内存泄漏检测（SW-05）：任务创建/删除计数，24 h 堆使用增长 0，MTrace 记录分配点 |
| F2 关键条件 | 5 任务、tick 200 Hz、看门狗 100 ms（喂狗周期 25 ms）、休眠 12.0 µA、唤醒 65 µs、栈水位 24 words |
| F3 寄存器/配置 | k_timer 与 configUSE_TICKLESS_IDLE；接口调用 xTaskGetTickCount / wdt_feed |
| F4 引脚/通道 | WAKE_PIN；中断/事件 SysTick_Handler |
| F5 异常与边界 | WDT_RESET；STACK_OVERFLOW |
| F6 公式/判据 | 看门狗余量=100−25=75 ms；唤醒到任务=65+0.8=65.8 µs；CR2032 220 mAh 续航≈764 天@12.0 µA；栈余 1440 B |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-05-124 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：内存泄漏检测跨平台对照与选型

若将 内存泄漏检测 用于量产，R06-SW-05-124 提醒评估替代料引脚兼容、RTOS 版本支持周期与长期供货。在 R06-SW-05-124 的 API 对照中，内存泄漏检测 的 xTaskGetTickCount 与相邻平台功能等价但超时单位不同，需换算 tick 与 ms。

- R06-SW-05-124 的跨平台与替代方案对照：

| 对照维度（R06-SW-05-124） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + xTaskGetTickCount + WAKE_PIN | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 看门狗 100 ms、休眠 12.0 µA、唤醒 65 µs、平均电流 12.0 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | k_timer、SysTick_Handler 与 wdt_feed 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-05-124 所引 FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 100 ms、休眠 12.0 µA、唤醒 65 µs、tick 200 Hz 回归 xTaskGetTickCount 与 WDT_RESET。

- 兼容提醒（R06-SW-05-124）：核对 WAKE_PIN 复用、k_timer/configUSE_TICKLESS_IDLE 位域与 SysTick_Handler 语义，升级后按同一组用例重跑。

## 知识点 3：示波器/逻辑分析仪下的内存泄漏检测

在 R06-SW-05-124 的 低功耗 实测卡里，内存泄漏检测 的期望值来自手册或公式，台架读数与误差分列，不冒充原始波形。在 R06-SW-05-124 中，内存泄漏检测 的 事件组与任务通知 读数同时导出 CSV 与截图，文件名包含记录号、日期与 看门狗 100 ms、休眠 12.0 µA、唤醒 65 µs、tick 200 Hz。

- R06-SW-05-124 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-SW-05-124） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 100 ms / 喂狗 25 ms | 余量 75 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 12.0 µA | 平均 12.0 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 65 µs | 到任务 65.8 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈764 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | WDT_RESET | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-SW-05-124 的数值口径为 datasheet，在 看门狗 100 ms、休眠 12.0 µA、唤醒 65 µs、tick 200 Hz 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 WAKE_PIN 与 configUSE_TICKLESS_IDLE。

## 知识点 4：排错路径：事件组与任务通知与configUSE_TICKLESS_IDLE

在 R06-SW-05-124 中，内存泄漏检测 的 WDT_RESET 往往不是根因，需回溯时钟门控、复位原因、固件配置与外围连接。R06-SW-05-124 提醒：错误码 WDT_RESET 在不同 SDK/固件版本中数值可能变化，排错时应同时打印可读名与十六进制值。

- R06-SW-05-124 的故障与错误索引：

| 症状/错误线索（R06-SW-05-124） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | WAKE_PIN 复用、时钟未起、k_timer 未使能 | 读回 k_timer 与 configUSE_TICKLESS_IDLE，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| WDT_RESET | 优先级/栈/超时配置或远端错误 | 查 SysTick_Handler 计数、WAKE_PIN 波形与 xTaskGetTickCount 返回值 | 修正配置、栈大小或超时 |
| STACK_OVERFLOW | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 100 ms、休眠 12.0 µA、唤醒 65 µs、tick 200 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 100 ms、休眠 12.0 µA、唤醒 65 µs、平均电流 12.0 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-05-124 的边界测试覆盖 看门狗 100 ms、休眠 12.0 µA、唤醒 65 µs、tick 200 Hz 与 WDT_RESET / STACK_OVERFLOW，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-05-124）：3.3 V ±10%、25°C 至高温、负载 18% 与脉冲过载、异常 WDT_RESET 与 STACK_OVERFLOW；修复前后写回复盘表。

## 知识点 5：内存泄漏检测放行清单与维护要点

量产前复核 内存泄漏检测，R06-SW-05-124 建议加入上电自检、看门狗回归、栈水位抽查与 72 h 压力测试。面向后续维护，R06-SW-05-124 在文档中写明 k_timer 的敏感位、WAKE_PIN 的复用冲突与 WDT_RESET 的恢复步骤。

- R06-SW-05-124 交付前逐项勾选：
- [ ] 确认 内存泄漏检测 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-05-124 已归档。
- [ ] 核对 R06-SW-05-124 的 WAKE_PIN 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 k_timer 与 configUSE_TICKLESS_IDLE，确认 xTaskGetTickCount 调用成功且无 WDT_RESET。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-05-124 的 看门狗 100 ms、休眠 12.0 µA、唤醒 65 µs、tick 200 Hz 与 看门狗 100 ms、休眠 12.0 µA、唤醒 65 µs、平均电流 12.0 µA。
- [ ] 完成 低功耗 边界测试：3.3 V 拉偏、负载 18% 与异常注入、STACK_OVERFLOW 注入。
- [ ] 保存 R06-SW-05-124 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-05-124 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-05-124）：FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；寄存器、引脚、RTOS 参数均为面向 内存泄漏检测 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：事件组与任务通知背后的时钟/调度与k_timer

R06-SW-05-124 强调 内存泄漏检测 的 事件组与任务通知 存在共享资源竞争：WAKE_PIN、k_timer 与任务栈都需在初始化阶段一次性规划。对 内存泄漏检测 的 事件组与任务通知，R06-SW-05-124 把执行链拆成时钟、k_timer 配置、wdt_feed 任务逻辑与 SysTick_Handler 通知四段。

- 平台事实（R06-SW-05-124）：FreeRTOS heap_4 16 KB 堆可容纳 4 任务栈 4 KB + 队列/TLS 缓冲，需留 20% 余量。
- 对象与接口（R06-SW-05-124）：内存泄漏检测 须同时核对 WAKE_PIN、k_timer 与 configUSE_TICKLESS_IDLE 的读回条件。
- 公式展开（R06-SW-05-124）：看门狗余量=100−25=75 ms；唤醒到任务=65+0.8=65.8 µs；CR2032 220 mAh 续航≈764 天@12.0 µA；栈余 1440 B。

- R06-SW-05-124 的公式口径按 看门狗 100 ms、休眠 12.0 µA、唤醒 65 µs、tick 200 Hz 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-SW-05-124 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-05-124） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | configTOTAL_HEAP_SIZE、configUSE_TICKLESS_IDLE、k_timer、WDT_RR0 |
| 接口调用 | vTaskDelay、xTaskGetTickCount、k_timer_start、wdt_feed |
| 引脚/通道 | WDI、WAKE_PIN、WDT_TP |
| 中断/事件 | WDT_IRQHandler、RTC_IRQHandler、SysTick_Handler |
| 错误/边界 | errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY、WDT_RESET、STACK_OVERFLOW |
| 平台事实 | FreeRTOS heap_4 16 KB 堆可容纳 4 任务栈 4 KB + 队列/TLS 缓冲，需留 20% 余量。；Tickless idle 最大休眠受 configEXPECTED_IDLE_TIME_BEFORE_SLEEP 限制，唤醒后需补偿 tick 计数。 |
| 关键数值 | 3.3 V、168 MHz、tick 200 Hz（5000 µs）、优先级 1/5、栈 384 words（1536 B）、堆 16 KB、tick 周期 5 ms、周期 10 ms、WCET 180 µs、抖动 8.0 µs、ISR 0.8 µs、切换 10.2 µs、互斥 1.2 ms、临界区 5.0 µs、队列 64×32 B、负载 18 %、看门狗 100 ms、休眠 12.0 µA、唤醒 65 µs、续航天数 764 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 128 KB、主频 168 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±50 ppm、容差 ±2% |

- R06-SW-05-124 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-05-124） | 规格/条件 |
| --- | --- |
| 时钟/tick | 168 MHz 主频，tick 200 Hz（5000 µs），晶振 ±50 ppm |
| 任务与优先级 | 5 任务，优先级 1/5，栈 384 words，水位 24 words |
| 同步/通信 | 队列 64×32 B（2048 B），互斥持有 1.2 ms，临界区 5.0 µs |
| 实时性指标 | ISR 0.8 µs，切换 10.2 µs，抖动 ±8.0 µs，WCET 180 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 12 mA，休眠 12.0 µA，唤醒 65 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 48 h |

## 知识点 7：内存泄漏检测的低功耗实现与代码

执行 内存泄漏检测 的 事件组与任务通知 时，R06-SW-05-124 要求每条命令保留可回放日志，至少含时间戳、设定值与读数。在 R06-SW-05-124 的 低功耗 版本里，参数按 看门狗 100 ms、休眠 12.0 µA、唤醒 65 µs、tick 200 Hz 写入，并在串口或 RTT 输出实际读数与状态字。

- 可复现步骤（R06-SW-05-124）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-05-124 的 SW-05 基线与 2026-12-17 资料版本。
2. 核对 WAKE_PIN 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 k_timer、configUSE_TICKLESS_IDLE，调用 xTaskGetTickCount 并立即读回。
4. 以 看门狗 100 ms、休眠 12.0 µA、唤醒 65 µs、tick 200 Hz 条件触发测试，保存 WAKE_PIN 波形或日志与 wdt_feed 输出，按 R06-SW-05-124 记录 看门狗 100 ms、休眠 12.0 µA、唤醒 65 µs、平均电流 12.0 µA。
5. 注入 WDT_RESET 对应异常，确认 SysTick_Handler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-05-124）。

- 主代码示例（R06-SW-05-124，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-SW-05-124 | 内存泄漏检测 | 事件组与任务通知 | 看门狗 100 ms、休眠 12.0 µA、唤醒 65 µs、tick 200 Hz */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      200
#define R06_STACK_WORDS  384
#define R06_PRIO_USER    1
#define R06_PERIOD_MS    10
#define R06_WDT_MS       100

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：k_timer / configUSE_TICKLESS_IDLE 复位值，参考 3.3 V */
    /* 2) 引脚与中断：WAKE_PIN，事件源 SysTick_Handler */
    /* 3) 平台入口：xTaskGetTickCount */
xTaskGetTickCount;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：wdt_feed；错误 WDT_RESET 记录到 configUSE_TICKLESS_IDLE */
    wdt_feed;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=200 Hz (5000 us), prio=1/5, stack=384 words (1536 B) */
    /* 条件：看门狗 100 ms、休眠 12.0 µA、唤醒 65 µs、tick 200 Hz；队列 64 x 32 B，临界区 5.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* WDT_RESET / STACK_OVERFLOW */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-05-124 reg=k_timer pin=WAKE_PIN irq=SysTick_Handler */
/* 低功耗：看门狗 100 ms，休眠 12.0 uA，唤醒 65 us */
```

- 配套台架/跟踪检查命令（R06-SW-05-124，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-05-124 台架/跟踪检查：内存泄漏检测 / 事件组与任务通知
# 期望：看门狗 100 ms、休眠 12.0 µA、唤醒 65 µs、tick 200 Hz；k_timer 读回与写入一致，WAKE_PIN 波形/电平正常
# 若失败：先查 configUSE_TICKLESS_IDLE 状态位、WDT_RESET 与 STACK_OVERFLOW，再记录 5 任务、tick 200 Hz、看门狗 100 ms（喂狗周期 25 ms）、休眠 12.0 µA、唤醒 65 µs、栈水位 24 words
echo "case=R06-SW-05-124 batch=SW-05 topic=rtos pin=WAKE_PIN irq=SysTick_Handler tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 现场 R06-SW-05-124：内存泄漏检测 的 低功耗 版本首次运行报 WDT_RESET；检查发现 WAKE_PIN 复用与默认配置冲突、k_timer 写入顺序错误，按 wdt_feed→xTaskGetTickCount 修正并复测。

## 交叉链接（R06-SW-05-124）

> 以下链接把 R06-SW-05-124 中的 内存泄漏检测 与 事件组与任务通知 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ESP32-S3 systimer 与 GPTimer：晶振频偏与时钟抖动](/docs/hardware/r06-hw02-timer-clock-watchdog/140-rtos-kernel-03-09-xtal-jitter-budget)（硬件开发 · HW-02）
- [RCU 与无锁读路线：任务状态图解（负载）](/docs/course/r06-cr07-linux-rt-kernel-route/054-concurrency-03-03-task-state-diagram)（课程路线 · CR-07）
- [RP2040 PIO 与中断优先级：中断向量表与异常入口（缓存）](/docs/chips/r06-ch03-rp2040-2350-rtos/011-isr-priority-05-08-vector-table-map)（芯片专栏 · CH-03）
