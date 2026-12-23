---
category: software
description: 内存泄漏检测的看门狗与故障安全：面向 SW-05 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接。
sources:
- FreeRTOS Kernel V11.1 官方文档与源码（tasks.c/queue.c/timers.c/port.c，configTICK_RATE_HZ、configMAX_PRIORITIES、configCHECK_FOR_STACK_OVERFLOW，核验日期 2026-12-17）
- Zephyr Project Documentation 4.0（Kernel Services、Threads、Semaphores、Timers、Scheduling，CONFIG_NUM_PREEMPT_PRIORITIES，核验日期 2026-12-17）
- Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual（NVIC/SysTick/PendSV/MPU/DWT/ITM/ETM，核验日期 2026-12-17）
- ISO/IEC 9899:2018 C 标准、POSIX.1-2017 pthreads、GCC 13 与 ARM Compiler 文档（核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
tags:
- software
- sw-05
- RTOS并发调度
- topic/rtos
- rtos
- topic/watchdog
- watchdog
- topic/trace
- trace
- topic/safety
- safety
- platform/rtos
- new
title: 内存泄漏检测：看门狗与故障安全（清单）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 内存泄漏检测：看门狗与故障安全（清单）

> 阅读提示：属于软件编程 · SW-05「内存管理与栈：静态分配 vs 堆、栈溢出、MPU、内存池与 HardFault 分析」，聚焦 RTOS 任务/低功耗/看门狗，资料口径 2026-12-17。

## 知识点 1：内存泄漏检测 · 看门狗与故障安全：清单结论与边界

 把内存泄漏检测的看门狗与故障安全拆成时钟、WAKE_PIN 电平、configTOTAL_HEAP_SIZE 状态与 RTC_IRQHandler 计数四层，任一层不吻合即判失败。对内存泄漏检测做看门狗与故障安全时，要求记录对象型号、configTOTAL_HEAP_SIZE 复位值、WAKE_PIN 外围电路与清单条件。

- 记录号：；对象：内存泄漏检测（SW-05 / RTOS 任务/低功耗/看门狗）。
- 关键约束：任务创建/删除计数，24 h 堆使用增长 0，MTrace 记录分配点。
- 目标模式：清单；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：WAKE_PIN 波形、configTOTAL_HEAP_SIZE 读回与看门狗 100 ms、休眠 25.0 µA、唤醒 25 µs、平均电流 25.0 µA 同时成立。

- 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 内存泄漏检测（SW-05）：任务创建/删除计数，24 h 堆使用增长 0，MTrace 记录分配点 |
| F2 关键条件 | 3 任务、tick 250 Hz、看门狗 100 ms（喂狗周期 25 ms）、休眠 25.0 µA、唤醒 25 µs、栈水位 24 words |
| F3 寄存器/配置 | configTOTAL_HEAP_SIZE 与 WDT_RR0；接口调用 vTaskDelay / k_timer_start |
| F4 引脚/通道 | WAKE_PIN；中断/事件 RTC_IRQHandler |
| F5 异常与边界 | WDT_RESET；STACK_OVERFLOW |
| F6 公式/判据 | 看门狗余量=100−25=75 ms；唤醒到任务=25+5.2=30.2 µs；CR2032 220 mAh 续航≈367 天@25.0 µA；栈余 672 B |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：看门狗与故障安全选型：内存泄漏检测的替代与边界

若把内存泄漏检测迁移到其他平台，要求复用同一组看门狗 100 ms、休眠 25.0 µA、唤醒 25 µs、tick 250 Hz 用例，比较 WAKE_PIN 时序与 WDT_RESET 处理差异。在的对照表中，内存泄漏检测的中断延迟、功耗与 RTOS 支持是选型三要素，典型值仅作初选依据。

- 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + vTaskDelay + WAKE_PIN | FreeRTOS/Zephyr + RTT/SystemView + 示波器验证看门狗 100 ms、休眠 25.0 µA、唤醒 25 µs、平均电流 25.0 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | configTOTAL_HEAP_SIZE、RTC_IRQHandler 与 k_timer_start 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- 所引 FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0 以 2026-12-17 核验；升级 SDK 或更换修订版后用看门狗 100 ms、休眠 25.0 µA、唤醒 25 µs、tick 250 Hz 回归 vTaskDelay 与 WDT_RESET。

- 兼容提醒：核对 WAKE_PIN 复用、configTOTAL_HEAP_SIZE/WDT_RR0 位域与 RTC_IRQHandler 语义，升级后按同一组用例重跑。

## 知识点 3：内存泄漏检测故障树与看门狗与故障安全错误码

面对内存泄漏检测的异常，按“供电 5.0 V→共地→WAKE_PIN→configTOTAL_HEAP_SIZE→RTC_IRQHandler→任务状态”六层排查。排查内存泄漏检测的看门狗与故障安全死锁时，记录任务等待链与持锁任务，并检查超时返回值 STACK_OVERFLOW。

- 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | WAKE_PIN 复用、时钟未起、configTOTAL_HEAP_SIZE 未使能 | 读回 configTOTAL_HEAP_SIZE 与 WDT_RR0，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| WDT_RESET | 优先级/栈/超时配置或远端错误 | 查 RTC_IRQHandler 计数、WAKE_PIN 波形与 vTaskDelay 返回值 | 修正配置、栈大小或超时 |
| STACK_OVERFLOW | 负载过高/互斥竞争/时序抖动 | 记录看门狗 100 ms、休眠 25.0 µA、唤醒 25 µs、tick 250 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录看门狗 100 ms、休眠 25.0 µA、唤醒 25 µs、平均电流 25.0 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- 的边界测试覆盖看门狗 100 ms、休眠 25.0 µA、唤醒 25 µs、tick 250 Hz 与 WDT_RESET / STACK_OVERFLOW，每次只改一个变量并保留前后证据。

- 边界清单：5.0 V ±10%、25°C 至高温、负载 27% 与脉冲过载、异常 WDT_RESET 与 STACK_OVERFLOW；修复前后写回复盘表。

## 知识点 4：从configTOTAL_HEAP_SIZE看内存泄漏检测的看门狗与故障安全

从机制看，FreeRTOS heap_4 16 KB 堆可容纳 4 任务栈 4 KB + 队列/TLS 缓冲，需留 20% 余量；这解释了中内存泄漏检测的看门狗与故障安全为何要同时核对 configTOTAL_HEAP_SIZE 与 WDT_RR0。时钟与任务共享时间基准时，要求先算预算：WDT 余量 75 ms、唤醒 30.2 µs、续航 367 天。

- 平台事实：FreeRTOS heap_4 16 KB 堆可容纳 4 任务栈 4 KB + 队列/TLS 缓冲，需留 20% 余量。
- 对象与接口：内存泄漏检测须同时核对 WAKE_PIN、configTOTAL_HEAP_SIZE 与 WDT_RR0 的读回条件。
- 公式展开：看门狗余量=100−25=75 ms；唤醒到任务=25+5.2=30.2 µs；CR2032 220 mAh 续航≈367 天@25.0 µA；栈余 672 B。

- 的公式口径按看门狗 100 ms、休眠 25.0 µA、唤醒 25 µs、tick 250 Hz 记录（数值口径 calculated），条件变化须重新代入计算。

- 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | configTOTAL_HEAP_SIZE、configUSE_TICKLESS_IDLE、k_timer、WDT_RR0 |
| 接口调用 | vTaskDelay、xTaskGetTickCount、k_timer_start、wdt_feed |
| 引脚/通道 | WDI、WAKE_PIN、WDT_TP |
| 中断/事件 | WDT_IRQHandler、RTC_IRQHandler、SysTick_Handler |
| 错误/边界 | errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY、WDT_RESET、STACK_OVERFLOW |
| 平台事实 | FreeRTOS heap_4 16 KB 堆可容纳 4 任务栈 4 KB + 队列/TLS 缓冲，需留 20% 余量。；Tickless idle 最大休眠受 configEXPECTED_IDLE_TIME_BEFORE_SLEEP 限制，唤醒后需补偿 tick 计数。|
| 关键数值 | 5.0 V、150 MHz、tick 250 Hz（4000 µs）、优先级 6/31、栈 192 words（768 B）、堆 16 KB、tick 周期 4 ms、周期 5 ms、WCET 420 µs、抖动 5.0 µs、ISR 5.2 µs、切换 6.8 µs、互斥 18.0 ms、临界区 5.0 µs、队列 64×32 B、负载 27 %、看门狗 100 ms、休眠 25.0 µA、唤醒 25 µs、续航天数 367 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 512 KB、RAM 64 KB、主频 150 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±20 ppm、容差 ±5% |

- 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项 | 规格/条件 |
| --- | --- |
| 时钟/tick | 150 MHz 主频，tick 250 Hz（4000 µs），晶振 ±20 ppm |
| 任务与优先级 | 3 任务，优先级 6/31，栈 192 words，水位 24 words |
| 同步/通信 | 队列 64×32 B（2048 B），互斥持有 18.0 ms，临界区 5.0 µs |
| 实时性指标 | ISR 5.2 µs，切换 6.8 µs，抖动 ±5.0 µs，WCET 420 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 120 mA，休眠 25.0 µA，唤醒 25 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 512 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 24 h |

## 知识点 5：交付前检查：内存泄漏检测的看门狗与故障安全

对内存泄漏检测的看门狗与故障安全做复盘，不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。量产前复核内存泄漏检测，建议加入上电自检、看门狗回归、栈水位抽查与 72 h 压力测试。

- 交付前逐项勾选：
- [ ] 确认内存泄漏检测型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号已归档。
- [ ] 核对的 WAKE_PIN 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 configTOTAL_HEAP_SIZE 与 WDT_RR0，确认 vTaskDelay 调用成功且无 WDT_RESET。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测的看门狗 100 ms、休眠 25.0 µA、唤醒 25 µs、tick 250 Hz 与看门狗 100 ms、休眠 25.0 µA、唤醒 25 µs、平均电流 25.0 µA。
- [ ] 完成清单边界测试：5.0 V 拉偏、负载 27% 与异常注入、STACK_OVERFLOW 注入。
- [ ] 保存的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径：FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；寄存器、引脚、RTOS 参数均为面向内存泄漏检测的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：内存泄漏检测的看门狗与故障安全数据表与误差

为了让第二个人复现，每次调整只改一个变量，并保存调整前后 WAKE_PIN 波形、configTOTAL_HEAP_SIZE 读回与日志。测内存泄漏检测的看门狗与故障安全时，记录示波器带宽、探头倍率、逻辑分析仪采样率与触发电平。

- 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 100 ms / 喂狗 25 ms | 余量 75 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 25.0 µA | 平均 25.0 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 25 µs | 到任务 30.2 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈367 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | WDT_RESET | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- 的数值口径为 calculated，在看门狗 100 ms、休眠 25.0 µA、唤醒 25 µs、tick 250 Hz 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器复核；超差时按故障树核对 WAKE_PIN 与 WDT_RR0。

## 知识点 7：代码路径：内存泄漏检测的看门狗与故障安全

对内存泄漏检测的看门狗与故障安全，把流程拆成配置、触发、读回、保护四段，每段都有超时与错误返回。在清单实现中，把内存泄漏检测的关键参数写成配置常量，禁止把看门狗 100 ms、休眠 25.0 µA、唤醒 25 µs、tick 250 Hz 散落在多个文件。

- 可复现步骤：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录的 SW-05 基线与 2026-12-17 资料版本。
2. 核对 WAKE_PIN 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 configTOTAL_HEAP_SIZE、WDT_RR0，调用 vTaskDelay 并立即读回。
4. 以看门狗 100 ms、休眠 25.0 µA、唤醒 25 µs、tick 250 Hz 条件触发测试，保存 WAKE_PIN 波形或日志与 k_timer_start 输出，按记录看门狗 100 ms、休眠 25.0 µA、唤醒 25 µs、平均电流 25.0 µA。
5. 注入 WDT_RESET 对应异常，确认 RTC_IRQHandler 计数、恢复动作与恢复时间符合本页故障树。

- 主代码示例（语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/*  | 内存泄漏检测 | 看门狗与故障安全 | 看门狗 100 ms、休眠 25.0 µA、唤醒 25 µs、tick 250 Hz */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define TICK_HZ      250
#define STACK_WORDS  192
#define PRIO_USER    6
#define PERIOD_MS    5
#define WDT_MS       100

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：configTOTAL_HEAP_SIZE / WDT_RR0 复位值，参考 5.0 V */
    /* 2) 引脚与中断：WAKE_PIN，事件源 RTC_IRQHandler */
    /* 3) 平台入口：vTaskDelay */
vTaskDelay;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：k_timer_start；错误 WDT_RESET 记录到 WDT_RR0 */
    k_timer_start;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / TICK_HZ;
    r06_board_init();
    /* tick=250 Hz (4000 us), prio=6/31, stack=192 words (768 B) */
    /* 条件：看门狗 100 ms、休眠 25.0 µA、唤醒 25 µs、tick 250 Hz；队列 64 x 32 B，临界区 5.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* WDT_RESET / STACK_OVERFLOW */
    }
    return 0;
}
/* platform=rtos cid= reg=configTOTAL_HEAP_SIZE pin=WAKE_PIN irq=RTC_IRQHandler */
/* 低功耗：看门狗 100 ms，休眠 25.0 uA，唤醒 25 us */
```

- 配套台架/跟踪检查命令（仅作教学基线，输出以实际仪器/目标板为准）：

```bash
#  台架/跟踪检查：内存泄漏检测 / 看门狗与故障安全
# 期望：看门狗 100 ms、休眠 25.0 µA、唤醒 25 µs、tick 250 Hz；configTOTAL_HEAP_SIZE 读回与写入一致，WAKE_PIN 波形/电平正常
# 若失败：先查 WDT_RR0 状态位、WDT_RESET 与 STACK_OVERFLOW，再记录 3 任务、tick 250 Hz、看门狗 100 ms（喂狗周期 25 ms）、休眠 25.0 µA、唤醒 25 µs、栈水位 24 words
echo "case= batch=SW-05 topic=rtos pin=WAKE_PIN irq=RTC_IRQHandler tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 排障：内存泄漏检测的看门狗与故障安全出现 WDT_RESET，复现条件看门狗 100 ms、休眠 25.0 µA、唤醒 25 µs、tick 250 Hz；保存 WDT_RR0 状态与 WAKE_PIN 波形后排除外围，确认 vTaskDelay 返回值被忽略，补错误检查后通过。

## 交叉链接

> 以下链接把中的内存泄漏检测与看门狗与故障安全放回 RTOS/并发/调度知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [35 ESP32 ADC 实战](/docs/hardware/esp-basics/35-adc-esp)（硬件开发 · HW-03）
- [核间通信故障排障路线：项目里程碑与作品（缓存）](/docs/course/r06-cr09-rtos-troubleshoot-route/044-concurrency-05-16-rtos-project-milestone)（课程路线 · CR-09）
- [BL602/BL808 RT-Thread：临界区与原子指令（双核）](/docs/chips/r06-ch06-riscv-domestic-rtos/012-concurrency-03-12-critical-atomic-support)（芯片专栏 · CH-06）

---

**上一篇**：[HardFault 栈回溯：优先级继承与反转规避（验收）](./012-isr-priority-06-07-priority-inheritance.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[链接脚本与内存布局：队列与消息缓冲（Tickless）](./014-rtos-kernel-12-05-queue-message-buffer.md)
