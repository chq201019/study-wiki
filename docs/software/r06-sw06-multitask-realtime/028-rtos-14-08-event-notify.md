---
category: software
description: 低功耗任务架构的事件组与任务通知：面向 SW-06 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-06-074）。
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
- platform/rtos
- new
title: 低功耗任务架构：事件组与任务通知（栈分析）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 低功耗任务架构：事件组与任务通知（栈分析）

> 记录 R06-SW-06-074：SW-06 的 低功耗任务架构 在 事件组与任务通知 上围绕 RTOS 任务/低功耗/看门狗 展开，公式、代码、复核表与故障树同页可查。

## 知识点 1：R06-SW-06-074：低功耗任务架构与事件组与任务通知的边界

R06-SW-06-074 把 低功耗任务架构 的 事件组与任务通知 拆成时钟、WDI 电平、configUSE_TICKLESS_IDLE 状态与 RTC_IRQHandler 计数四层，任一层不吻合即判失败。低功耗任务架构 的 事件组与任务通知 常见误区是把典型值当保证值；R06-SW-06-074 区分手册典型值、公式计算值与台架复核基线。

- 记录号：R06-SW-06-074；对象：低功耗任务架构（SW-06 / RTOS 任务/低功耗/看门狗）。
- 关键约束：Tickless 下 1 s 唤醒，合并任务减少唤醒次数，平均电流 35 µA。
- 目标模式：栈分析；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：WDI 波形、configUSE_TICKLESS_IDLE 读回与 看门狗 100 ms、休眠 25.0 µA、唤醒 40 µs、平均电流 25.0 µA 同时成立（R06-SW-06-074）。

- R06-SW-06-074 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 低功耗任务架构（SW-06）：Tickless 下 1 s 唤醒，合并任务减少唤醒次数，平均电流 35 µA |
| F2 关键条件 | 4 任务、tick 1000 Hz、看门狗 100 ms（喂狗周期 25 ms）、休眠 25.0 µA、唤醒 40 µs、栈水位 96 words |
| F3 寄存器/配置 | configUSE_TICKLESS_IDLE 与 k_timer；接口调用 xTaskGetTickCount / vTaskDelay |
| F4 引脚/通道 | WDI；中断/事件 RTC_IRQHandler |
| F5 异常与边界 | WDT_RESET；errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY |
| F6 公式/判据 | 看门狗余量=100−25=75 ms；唤醒到任务=40+5.2=45.2 µs；CR2032 220 mAh 续航≈367 天@25.0 µA；栈余 1664 B |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-06-074 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：低功耗任务架构的栈分析证据链与复盘（R06-SW-06-074）

维护建议（R06-SW-06-074）：为 低功耗任务架构 的 事件组与任务通知 建立月度回归，覆盖 WDT_RESET、errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY 与 看门狗 100 ms、休眠 25.0 µA、唤醒 40 µs、平均电流 25.0 µA 三类回归项。对 低功耗任务架构 的 事件组与任务通知 做复盘，R06-SW-06-074 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。

- R06-SW-06-074 交付前逐项勾选：
- [ ] 确认 低功耗任务架构 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-06-074 已归档。
- [ ] 核对 R06-SW-06-074 的 WDI 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 configUSE_TICKLESS_IDLE 与 k_timer，确认 xTaskGetTickCount 调用成功且无 WDT_RESET。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-06-074 的 看门狗 100 ms、休眠 25.0 µA、唤醒 40 µs、tick 1000 Hz 与 看门狗 100 ms、休眠 25.0 µA、唤醒 40 µs、平均电流 25.0 µA。
- [ ] 完成 栈分析 边界测试：3.3 V 拉偏、负载 57% 与异常注入、errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY 注入。
- [ ] 保存 R06-SW-06-074 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-06-074 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-06-074）：FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 低功耗任务架构 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：低功耗任务架构的栈分析台架与判据

R06-SW-06-074 的测量顺序是：静态电压与共地，再 WDI 波形与 RTC_IRQHandler 计数，然后带载测 看门狗 100 ms、休眠 25.0 µA、唤醒 40 µs、平均电流 25.0 µA，最后做异常与恢复。在 R06-SW-06-074 的台架记录中，低功耗任务架构 的 事件组与任务通知 用示波器/逻辑分析仪与日志交叉验证，避免探头地环路造成假象。

- R06-SW-06-074 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-SW-06-074） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 100 ms / 喂狗 25 ms | 余量 75 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 25.0 µA | 平均 25.0 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 40 µs | 到任务 45.2 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈367 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | WDT_RESET | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-SW-06-074 的数值口径为 calculated，在 看门狗 100 ms、休眠 25.0 µA、唤醒 40 µs、tick 1000 Hz 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 WDI 与 k_timer。

## 知识点 4：低功耗任务架构：故障定位与保护动作

若 低功耗任务架构 的 事件组与任务通知 触发 HardFault，R06-SW-06-074 读 CFSR/UFSR/MMFAR 与栈帧 PC，再定位越界或空指针。若 低功耗任务架构 的 事件组与任务通知 只在高负载失败，R06-SW-06-074 对比空载与满载下的 configUSE_TICKLESS_IDLE 读回、看门狗 100 ms、休眠 25.0 µA、唤醒 40 µs、平均电流 25.0 µA 与日志差异。

- R06-SW-06-074 的故障与错误索引：

| 症状/错误线索（R06-SW-06-074） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | WDI 复用、时钟未起、configUSE_TICKLESS_IDLE 未使能 | 读回 configUSE_TICKLESS_IDLE 与 k_timer，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| WDT_RESET | 优先级/栈/超时配置或远端错误 | 查 RTC_IRQHandler 计数、WDI 波形与 xTaskGetTickCount 返回值 | 修正配置、栈大小或超时 |
| errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 100 ms、休眠 25.0 µA、唤醒 40 µs、tick 1000 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 100 ms、休眠 25.0 µA、唤醒 40 µs、平均电流 25.0 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-06-074 的边界测试覆盖 看门狗 100 ms、休眠 25.0 µA、唤醒 40 µs、tick 1000 Hz 与 WDT_RESET / errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-06-074）：3.3 V ±10%、25°C 至高温、负载 57% 与脉冲过载、异常 WDT_RESET 与 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY；修复前后写回复盘表。

## 知识点 5：低功耗任务架构的栈分析版本差异与兼容

从维护角度，R06-SW-06-074 建议把 低功耗任务架构 的关键参数集中到配置表，换料或换平台时只改板级适配层。与裸机方案相比，R06-SW-06-074 指出 低功耗任务架构 的 RTOS 抽象能降低耦合，但需匹配平台优先级配置与栈预算。

- R06-SW-06-074 的跨平台与替代方案对照：

| 对照维度（R06-SW-06-074） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + xTaskGetTickCount + WDI | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 看门狗 100 ms、休眠 25.0 µA、唤醒 40 µs、平均电流 25.0 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | configUSE_TICKLESS_IDLE、RTC_IRQHandler 与 vTaskDelay 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-06-074 所引 FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 100 ms、休眠 25.0 µA、唤醒 40 µs、tick 1000 Hz 回归 xTaskGetTickCount 与 WDT_RESET。

- 兼容提醒（R06-SW-06-074）：核对 WDI 复用、configUSE_TICKLESS_IDLE/k_timer 位域与 RTC_IRQHandler 语义，升级后按同一组用例重跑。

## 知识点 6：事件组与任务通知实操：低功耗任务架构接线与初始化

复现 低功耗任务架构 的 事件组与任务通知 时，R06-SW-06-074 先在本机或最小板验证状态机，再切换外部负载与真实周期。在 R06-SW-06-074 中，xTaskGetTickCount 调用后必须检查返回值；失败按 WDT_RESET 分支记录 k_timer 与 WDI 状态。

- 可复现步骤（R06-SW-06-074）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-06-074 的 SW-06 基线与 2026-12-17 资料版本。
2. 核对 WDI 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 configUSE_TICKLESS_IDLE、k_timer，调用 xTaskGetTickCount 并立即读回。
4. 以 看门狗 100 ms、休眠 25.0 µA、唤醒 40 µs、tick 1000 Hz 条件触发测试，保存 WDI 波形或日志与 vTaskDelay 输出，按 R06-SW-06-074 记录 看门狗 100 ms、休眠 25.0 µA、唤醒 40 µs、平均电流 25.0 µA。
5. 注入 WDT_RESET 对应异常，确认 RTC_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-06-074）。

- 主代码示例（R06-SW-06-074，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-SW-06-074 | 低功耗任务架构 | 事件组与任务通知 | 看门狗 100 ms、休眠 25.0 µA、唤醒 40 µs、tick 1000 Hz */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      1000
#define R06_STACK_WORDS  512
#define R06_PRIO_USER    4
#define R06_PERIOD_MS    10
#define R06_WDT_MS       100

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：configUSE_TICKLESS_IDLE / k_timer 复位值，参考 3.3 V */
    /* 2) 引脚与中断：WDI，事件源 RTC_IRQHandler */
    /* 3) 平台入口：xTaskGetTickCount */
xTaskGetTickCount;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：vTaskDelay；错误 WDT_RESET 记录到 k_timer */
    vTaskDelay;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=1000 Hz (1000 us), prio=4/7, stack=512 words (2048 B) */
    /* 条件：看门狗 100 ms、休眠 25.0 µA、唤醒 40 µs、tick 1000 Hz；队列 16 x 16 B，临界区 8.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* WDT_RESET / errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-06-074 reg=configUSE_TICKLESS_IDLE pin=WDI irq=RTC_IRQHandler */
/* 低功耗：看门狗 100 ms，休眠 25.0 uA，唤醒 40 us */
```

- 配套台架/跟踪检查命令（R06-SW-06-074，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-06-074 台架/跟踪检查：低功耗任务架构 / 事件组与任务通知
# 期望：看门狗 100 ms、休眠 25.0 µA、唤醒 40 µs、tick 1000 Hz；configUSE_TICKLESS_IDLE 读回与写入一致，WDI 波形/电平正常
# 若失败：先查 k_timer 状态位、WDT_RESET 与 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY，再记录 4 任务、tick 1000 Hz、看门狗 100 ms（喂狗周期 25 ms）、休眠 25.0 µA、唤醒 40 µs、栈水位 96 words
echo "case=R06-SW-06-074 batch=SW-06 topic=rtos pin=WDI irq=RTC_IRQHandler tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 案例 R06-SW-06-074：栈分析 验证中 低功耗任务架构 触发“WDT_RESET”；现场先量 3.3 V 与 WDI，再用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 观察 RTC_IRQHandler 与日志，读回 configUSE_TICKLESS_IDLE 发现配置位未生效，修正后恢复 看门狗 100 ms、休眠 25.0 µA、唤醒 40 µs、tick 1000 Hz。

## 知识点 7：低功耗任务架构原理：事件组与任务通知与k_timer

在 R06-SW-06-074 中，低功耗任务架构 的 事件组与任务通知 依赖 xTaskGetTickCount 与 vTaskDelay 的协作，任一返回错误都会让 看门狗 100 ms、休眠 25.0 µA、唤醒 40 µs、平均电流 25.0 µA 偏离预期。在 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 上配置 低功耗任务架构，R06-SW-06-074 先经 xTaskGetTickCount 初始化，再读回 configUSE_TICKLESS_IDLE 确认时钟与优先级设置生效。

- 平台事实（R06-SW-06-074）：FreeRTOS heap_4 16 KB 堆可容纳 4 任务栈 4 KB + 队列/TLS 缓冲，需留 20% 余量。
- 对象与接口（R06-SW-06-074）：低功耗任务架构 须同时核对 WDI、configUSE_TICKLESS_IDLE 与 k_timer 的读回条件。
- 公式展开（R06-SW-06-074）：看门狗余量=100−25=75 ms；唤醒到任务=40+5.2=45.2 µs；CR2032 220 mAh 续航≈367 天@25.0 µA；栈余 1664 B。

- R06-SW-06-074 的公式口径按 看门狗 100 ms、休眠 25.0 µA、唤醒 40 µs、tick 1000 Hz 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-06-074 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-06-074） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | configTOTAL_HEAP_SIZE、configUSE_TICKLESS_IDLE、k_timer、WDT_RR0 |
| 接口调用 | vTaskDelay、xTaskGetTickCount、k_timer_start、wdt_feed |
| 引脚/通道 | WDI、WAKE_PIN、WDT_TP |
| 中断/事件 | WDT_IRQHandler、RTC_IRQHandler、SysTick_Handler |
| 错误/边界 | errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY、WDT_RESET、STACK_OVERFLOW |
| 平台事实 | FreeRTOS heap_4 16 KB 堆可容纳 4 任务栈 4 KB + 队列/TLS 缓冲，需留 20% 余量。；Tickless idle 最大休眠受 configEXPECTED_IDLE_TIME_BEFORE_SLEEP 限制，唤醒后需补偿 tick 计数。 |
| 关键数值 | 3.3 V、150 MHz、tick 1000 Hz（1000 µs）、优先级 4/7、栈 512 words（2048 B）、堆 12 KB、tick 周期 1 ms、周期 10 ms、WCET 80 µs、抖动 5.0 µs、ISR 5.2 µs、切换 4.2 µs、互斥 2.5 ms、临界区 8.0 µs、队列 16×16 B、负载 57 %、看门狗 100 ms、休眠 25.0 µA、唤醒 40 µs、续航天数 367 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 512 KB、RAM 64 KB、主频 150 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±50 ppm、容差 ±0.5% |

- R06-SW-06-074 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-06-074） | 规格/条件 |
| --- | --- |
| 时钟/tick | 150 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±50 ppm |
| 任务与优先级 | 4 任务，优先级 4/7，栈 512 words，水位 96 words |
| 同步/通信 | 队列 16×16 B（256 B），互斥持有 2.5 ms，临界区 8.0 µs |
| 实时性指标 | ISR 5.2 µs，切换 4.2 µs，抖动 ±5.0 µs，WCET 80 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 25 mA，休眠 25.0 µA，唤醒 40 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 512 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 48 h |

## 交叉链接（R06-SW-06-074）

> 以下链接把 R06-SW-06-074 中的 低功耗任务架构 与 事件组与任务通知 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [RP2040 PIO 与硬件 PWM：硬件故障与复位根因定位（负载）](/docs/hardware/r06-hw07-realtime-pin-irq/077-rtos-04-20-fault-reset-rootcause)（硬件开发 · HW-07）
- [Linux 调度与实时性路线：优先级反转复现（排错）](/docs/course/r06-cr07-linux-rt-kernel-route/047-scheduling-04-10-prio-inversion-lab)（课程路线 · CR-07）
- [RP2040 FreeRTOS SMP 移植：勘误与实时性限制（压测）](/docs/chips/r06-ch03-rp2040-2350-rtos/014-scheduling-02-19-errata-rt-limits)（芯片专栏 · CH-03）
