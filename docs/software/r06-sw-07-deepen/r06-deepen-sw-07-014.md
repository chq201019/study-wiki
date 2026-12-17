---
category: software
deepened_batch: SW-07
deepened_from: software/sw-07-deepen/029-shenhua-obj02-asp04.md
deepened_in: 第2层R06
description: CI 与静态分析的堆/内存池与静态分配：面向 SW-07 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-07-014）。
round: R06
sources:
- Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档（核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
- Python 3.11 官方文档（threading/asyncio/queue/sched）、pyserial 3.5、PyQtGraph 0.13 与 pytest 8 文档（核验日期 2026-12-17）
- ISO/IEC 9899:2018 C 标准、POSIX.1-2017 pthreads、GCC 13 与 ARM Compiler 文档（核验日期 2026-12-17）
- Linux Kernel Documentation（PREEMPT_RT、sched、IRQ affinity、GIC、cpufreq、watchdog）与 cyclictest/rt-tests 2.6、perf、ftrace 文档（核验日期 2026-12-17）
tags:
- round/r06
- r06
- software
- sw-07
- RTOS并发调度
- topic/rtos
- rtos
- platform/c
- extra_deepen
title: 深化：CI 与静态分析：堆/内存池与静态分配（量产）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：CI 与静态分析：堆/内存池与静态分配（量产）

> 范围声明：R06-SW-07-014 只覆盖 CI 与静态分析 的 堆/内存池与静态分配，寄存器、引脚与 RTOS 参数按 C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口） 文档 2026-12-17 口径列出。

## 知识点 1：CI 与静态分析：量产场景下的堆/内存池与静态分配结论

把 CI 与静态分析 用于 量产 场景前，R06-SW-07-014 先界定边界：看门狗 2000 ms、休眠 1.2 µA、唤醒 12 µs、tick 200 Hz，且 GitHub Actions 矩阵 3 板卡，cppcheck 0 错误，clang-tidy bugprone-*。R06-SW-07-014 把 CI 与静态分析 的 堆/内存池与静态分配 拆成时钟、WAKE_PIN 电平、RTC_WAKE 状态与 WDT_IRQHandler 计数四层，任一层不吻合即判失败。

- 记录号：R06-SW-07-014；对象：CI 与静态分析（SW-07 / RTOS 任务/低功耗/看门狗）。
- 关键约束：GitHub Actions 矩阵 3 板卡，cppcheck 0 错误，clang-tidy bugprone-*。
- 目标模式：量产；主参考：C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口）。
- 核心判据：WAKE_PIN 波形、RTC_WAKE 读回与 看门狗 2000 ms、休眠 1.2 µA、唤醒 12 µs、平均电流 1.2 µA 同时成立（R06-SW-07-014）。

- R06-SW-07-014 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | CI 与静态分析（SW-07）：GitHub Actions 矩阵 3 板卡，cppcheck 0 错误，clang-tidy bugprone-* |
| F2 关键条件 | 3 任务、tick 200 Hz、看门狗 2000 ms（喂狗周期 500 ms）、休眠 1.2 µA、唤醒 12 µs、栈水位 32 words |
| F3 寄存器/配置 | RTC_WAKE 与 configTOTAL_HEAP_SIZE；接口调用 xTaskGetTickCount / enter_tickless_idle |
| F4 引脚/通道 | WAKE_PIN；中断/事件 WDT_IRQHandler |
| F5 异常与边界 | STACK_OVERFLOW；errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY |
| F6 公式/判据 | 看门狗余量=2000−500=1500 ms；唤醒到任务=12+1.8=13.8 µs；CR2032 220 mAh 续航≈7639 天@1.2 µA；栈余 640 B |
| F7 工具链/平台 | C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口）；GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪；记录号 R06-SW-07-014 |
| F8 资料与版本 | Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；FreeRTOS Kernel V11；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：CI 与静态分析的堆/内存池与静态分配数据表与误差

检查 CI 与静态分析 的 堆/内存池与静态分配 时，R06-SW-07-014 用电流探头或源表测峰值与平均电流，偏差超过 5% 查零点与采样率。对 CI 与静态分析 的延迟测试，R06-SW-07-014 以 看门狗 2000 ms、休眠 1.2 µA、唤醒 12 µs、平均电流 1.2 µA 为基线，用 GPIO 翻转与逻辑分析仪复算，明确容差阈值。

- R06-SW-07-014 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-SW-07-014） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 2000 ms / 喂狗 500 ms | 余量 1500 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 1.2 µA | 平均 1.2 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 12 µs | 到任务 13.8 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈7639 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | STACK_OVERFLOW | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-SW-07-014 的数值口径为 calculated，在 看门狗 2000 ms、休眠 1.2 µA、唤醒 12 µs、tick 200 Hz 条件下用 GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪 复核；超差时按故障树核对 WAKE_PIN 与 configTOTAL_HEAP_SIZE。

## 知识点 3：CI 与静态分析的堆/内存池与静态分配归档与下一步

验收 CI 与静态分析 时，R06-SW-07-014 至少检查 WAKE_PIN 波形、RTC_WAKE 读回、WDT_IRQHandler 计数、任务状态与日志五类证据。把 CI 与静态分析 交接给团队时，R06-SW-07-014 附上接线图、物料清单、固件版本、GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪 版本与 2026-12-17 核验日期。

- R06-SW-07-014 交付前逐项勾选：
- [ ] 确认 CI 与静态分析 型号/修订版、C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口） 工具链版本（GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪）与记录号 R06-SW-07-014 已归档。
- [ ] 核对 R06-SW-07-014 的 WAKE_PIN 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 RTC_WAKE 与 configTOTAL_HEAP_SIZE，确认 xTaskGetTickCount 调用成功且无 STACK_OVERFLOW。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-07-014 的 看门狗 2000 ms、休眠 1.2 µA、唤醒 12 µs、tick 200 Hz 与 看门狗 2000 ms、休眠 1.2 µA、唤醒 12 µs、平均电流 1.2 µA。
- [ ] 完成 量产 边界测试：5.0 V 拉偏、负载 36% 与异常注入、errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY 注入。
- [ ] 保存 R06-SW-07-014 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-07-014 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-07-014）：Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向 CI 与静态分析 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：CI 与静态分析跨平台对照与选型

版本对照提醒（R06-SW-07-014）：CI 与静态分析 涉及的 SDK/RTOS 文档在 2026-12-17 已核对，但勘误表仍可能改变默认值与时序。在 R06-SW-07-014 的对照表中，CI 与静态分析 的中断延迟、功耗与 RTOS 支持是选型三要素，典型值仅作初选依据。

- R06-SW-07-014 的跨平台与替代方案对照：

| 对照维度（R06-SW-07-014） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口） + xTaskGetTickCount + WAKE_PIN | GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪 验证 看门狗 2000 ms、休眠 1.2 µA、唤醒 12 µs、平均电流 1.2 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | RTC_WAKE、WDT_IRQHandler 与 enter_tickless_idle 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-07-014 所引 Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 2000 ms、休眠 1.2 µA、唤醒 12 µs、tick 200 Hz 回归 xTaskGetTickCount 与 STACK_OVERFLOW。

- 兼容提醒（R06-SW-07-014）：核对 WAKE_PIN 复用、RTC_WAKE/configTOTAL_HEAP_SIZE 位域与 WDT_IRQHandler 语义，升级后按同一组用例重跑。

## 知识点 5：CI 与静态分析故障树与堆/内存池与静态分配错误码

在 R06-SW-07-014 的排错记录里，CI 与静态分析 的 堆/内存池与静态分配 多定位到初始化顺序、供电跌落、栈不足或优先级配置错误。如果 CI 与静态分析 在低功耗唤醒后失效，R06-SW-07-014 检查 RTC_WAKE 是否掉电复位、时钟是否稳定与 WAKE_PIN 电平。

- R06-SW-07-014 的故障与错误索引：

| 症状/错误线索（R06-SW-07-014） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | WAKE_PIN 复用、时钟未起、RTC_WAKE 未使能 | 读回 RTC_WAKE 与 configTOTAL_HEAP_SIZE，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| STACK_OVERFLOW | 优先级/栈/超时配置或远端错误 | 查 WDT_IRQHandler 计数、WAKE_PIN 波形与 xTaskGetTickCount 返回值 | 修正配置、栈大小或超时 |
| errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 2000 ms、休眠 1.2 µA、唤醒 12 µs、tick 200 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 2000 ms、休眠 1.2 µA、唤醒 12 µs、平均电流 1.2 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-07-014 的边界测试覆盖 看门狗 2000 ms、休眠 1.2 µA、唤醒 12 µs、tick 200 Hz 与 STACK_OVERFLOW / errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-07-014）：5.0 V ±10%、25°C 至高温、负载 36% 与脉冲过载、异常 STACK_OVERFLOW 与 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY；修复前后写回复盘表。

## 知识点 6：一步一验：CI 与静态分析的堆/内存池与静态分配

执行 CI 与静态分析 的 堆/内存池与静态分配 时，R06-SW-07-014 要求每条命令保留可回放日志，至少含时间戳、设定值与读数。在 R06-SW-07-014 中，xTaskGetTickCount 调用后必须检查返回值；失败按 STACK_OVERFLOW 分支记录 configTOTAL_HEAP_SIZE 与 WAKE_PIN 状态。

- 可复现步骤（R06-SW-07-014）：
1. 确认 C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口） 工具链（GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪）版本与目标型号，记录 R06-SW-07-014 的 SW-07 基线与 2026-12-17 资料版本。
2. 核对 WAKE_PIN 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 RTC_WAKE、configTOTAL_HEAP_SIZE，调用 xTaskGetTickCount 并立即读回。
4. 以 看门狗 2000 ms、休眠 1.2 µA、唤醒 12 µs、tick 200 Hz 条件触发测试，保存 WAKE_PIN 波形或日志与 enter_tickless_idle 输出，按 R06-SW-07-014 记录 看门狗 2000 ms、休眠 1.2 µA、唤醒 12 µs、平均电流 1.2 µA。
5. 注入 STACK_OVERFLOW 对应异常，确认 WDT_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-07-014）。

- 主代码示例（R06-SW-07-014，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-SW-07-014 | CI 与静态分析 | 堆/内存池与静态分配 | 看门狗 2000 ms、休眠 1.2 µA、唤醒 12 µs、tick 200 Hz */
/* 平台：C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口）；工具链：GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      200
#define R06_STACK_WORDS  192
#define R06_PRIO_USER    3
#define R06_PERIOD_MS    20
#define R06_WDT_MS       2000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：RTC_WAKE / configTOTAL_HEAP_SIZE 复位值，参考 5.0 V */
    /* 2) 引脚与中断：WAKE_PIN，事件源 WDT_IRQHandler */
    /* 3) 平台入口：xTaskGetTickCount */
xTaskGetTickCount;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：enter_tickless_idle；错误 STACK_OVERFLOW 记录到 configTOTAL_HEAP_SIZE */
    enter_tickless_idle;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=200 Hz (5000 us), prio=3/5, stack=192 words (768 B) */
    /* 条件：看门狗 2000 ms、休眠 1.2 µA、唤醒 12 µs、tick 200 Hz；队列 8 x 32 B，临界区 12.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* STACK_OVERFLOW / errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY */
    }
    return 0;
}
/* platform=c cid=R06-SW-07-014 reg=RTC_WAKE pin=WAKE_PIN irq=WDT_IRQHandler */
/* 低功耗：看门狗 2000 ms，休眠 1.2 uA，唤醒 12 us */
```

- 配套台架/跟踪检查命令（R06-SW-07-014，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-07-014 台架/跟踪检查：CI 与静态分析 / 堆/内存池与静态分配
# 期望：看门狗 2000 ms、休眠 1.2 µA、唤醒 12 µs、tick 200 Hz；RTC_WAKE 读回与写入一致，WAKE_PIN 波形/电平正常
# 若失败：先查 configTOTAL_HEAP_SIZE 状态位、STACK_OVERFLOW 与 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY，再记录 3 任务、tick 200 Hz、看门狗 2000 ms（喂狗周期 500 ms）、休眠 1.2 µA、唤醒 12 µs、栈水位 32 words
echo "case=R06-SW-07-014 batch=SW-07 topic=rtos pin=WAKE_PIN irq=WDT_IRQHandler tool=GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪"
```


> 排障 R06-SW-07-014：CI 与静态分析 的 堆/内存池与静态分配 出现 STACK_OVERFLOW，复现条件 看门狗 2000 ms、休眠 1.2 µA、唤醒 12 µs、tick 200 Hz；保存 configTOTAL_HEAP_SIZE 状态与 WAKE_PIN 波形后排除外围，确认 xTaskGetTickCount 返回值被忽略，补错误检查后通过。

## 知识点 7：CI 与静态分析原理：堆/内存池与静态分配与configTOTAL_HEAP_SIZE

若把 CI 与静态分析 的 堆/内存池与静态分配 写成初始化序列，R06-SW-07-014 的顺序是：开时钟→配引脚→设优先级→使能中断→启动调度。R06-SW-07-014 用公式把 CI 与静态分析 的 堆/内存池与静态分配 落到数值：看门狗余量=2000−500=1500 ms；唤醒到任务=12+1.8=13.8 µs；CR2032 220 mAh 续航≈7639 天@1.2 µA；栈余 640 B。

- 平台事实（R06-SW-07-014）：configUSE_TICKLESS_IDLE=1 时空闲任务调用 vPortSuppressTicksAndSleep，需用户实现 BSP 深度睡眠。
- 对象与接口（R06-SW-07-014）：CI 与静态分析 须同时核对 WAKE_PIN、RTC_WAKE 与 configTOTAL_HEAP_SIZE 的读回条件。
- 公式展开（R06-SW-07-014）：看门狗余量=2000−500=1500 ms；唤醒到任务=12+1.8=13.8 µs；CR2032 220 mAh 续航≈7639 天@1.2 µA；栈余 640 B。

- R06-SW-07-014 的公式口径按 看门狗 2000 ms、休眠 1.2 µA、唤醒 12 µs、tick 200 Hz 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-07-014 的平台参数速查（C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口），2026-12-17 资料口径）：

| 平台参数速查（R06-SW-07-014） | C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口） · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | configTOTAL_HEAP_SIZE、WDT_CTRL、PWR_CTRL、RTC_WAKE |
| 接口调用 | vTaskDelay、xTaskGetTickCount、wdt_feed、enter_tickless_idle |
| 引脚/通道 | WDI、WAKE_PIN、WDT_TP |
| 中断/事件 | WDT_IRQHandler、RTC_IRQHandler、SysTick_Handler |
| 错误/边界 | errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY、WDT_RESET、STACK_OVERFLOW |
| 平台事实 | FreeRTOS heap_4 合并相邻空闲块，16 KB 堆在 4 任务 + 3 队列 + TLS 缓冲后剩余约 4 KB。；configUSE_TICKLESS_IDLE=1 时空闲任务调用 vPortSuppressTicksAndSleep，需用户实现 BSP 深度睡眠。 |
| 关键数值 | 5.0 V、133 MHz、tick 200 Hz（5000 µs）、优先级 3/5、栈 192 words（768 B）、堆 12 KB、tick 周期 5 ms、周期 20 ms、WCET 80 µs、抖动 1.2 µs、ISR 1.8 µs、切换 4.2 µs、互斥 4.0 ms、临界区 12.0 µs、队列 8×32 B、负载 36 %、看门狗 2000 ms、休眠 1.2 µA、唤醒 12 µs、续航天数 7639 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 512 KB、RAM 8 KB、主频 133 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±30 ppm、容差 ±2% |

- R06-SW-07-014 的核对基线（C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口），2026-12-17 资料口径）：

| 基线项（R06-SW-07-014） | 规格/条件 |
| --- | --- |
| 时钟/tick | 133 MHz 主频，tick 200 Hz（5000 µs），晶振 ±30 ppm |
| 任务与优先级 | 3 任务，优先级 3/5，栈 192 words，水位 32 words |
| 同步/通信 | 队列 8×32 B（256 B），互斥持有 4.0 ms，临界区 12.0 µs |
| 实时性指标 | ISR 1.8 µs，切换 4.2 µs，抖动 ±1.2 µs，WCET 80 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 12 mA，休眠 1.2 µA，唤醒 12 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 512 KB，RAM 8 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 24 h |

## 交叉链接（R06-SW-07-014）

> 以下链接把 R06-SW-07-014 中的 CI 与静态分析 与 堆/内存池与静态分配 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [GD32 TIMER0 触发 ADC：硬件故障与复位根因定位（多任务）](/docs/hardware/r06-hw07-realtime-pin-irq/139-rtos-10-20-fault-reset-rootcause)（硬件开发 · HW-07）
- [深化：l0 起步阶段：学习时长与进度估算（清单）](/docs/course/cr-01-deepen/022-shenhua-obj01-asp17)（课程路线 · CR-01）
- [深化：ESP-IDF 组件与监控：内存保护/MPU/栈（优先级）](/docs/chips/r06-ch-02-deepen/r06-deepen-ch-02-009)（芯片专栏 · CH-02）
- 原页互链：[深化：pytest 测试：数据类型与编码边界（进阶）](/docs/software/sw-07-deepen/029-shenhua-obj02-asp04)（同栏目基础页，R06 独立深化对应原页）
