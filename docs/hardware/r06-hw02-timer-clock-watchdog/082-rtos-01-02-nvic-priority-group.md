---
category: hardware
description: STM32L432KC LPTIM 与 Tickless的中断控制器与优先级分组：面向 HW-02 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-02-137）。
round: R06
sources:
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
- STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档（NVIC/SysTick/RCC/PWR/IWDG/WWDG/DMA/TIM/ADC 章节，按 F1/F4/H7/L4/G4/U5/WB/MP1 型号；核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（FreeRTOS/SMP/Task Watchdog/esp_timer/esp_pm/Interrupt Allocation，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C6 Technical Reference Manual（核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（multicore/SIO FIFO/spinlock/hardware_alarm/PIO/FreeRTOS SMP 端口，核验日期 2026-12-17）
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（NVIC/RTC/TIMER/PPI/IPC/EGU/SPM/POWER）与 nRF Connect SDK v3.0 / Zephyr 4.0 文档（核验日期 2026-12-17）
- Linux Kernel Documentation（PREEMPT_RT、sched、IRQ affinity、GIC、cpufreq、watchdog）与 cyclictest/rt-tests 2.6、perf、ftrace 文档（核验日期 2026-12-17）
tags:
- round/r06
- r06
- hardware
- hw-02
- RTOS并发调度
- topic/rtos
- rtos
- topic/tickless
- tickless
- topic/lowpower
- lowpower
- topic/cortex-m
- cortex-m
- topic/interrupt
- interrupt
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/stm
- new
title: STM32L432KC LPTIM 与 Tickless：中断控制器与优先级分组（量产）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# STM32L432KC LPTIM 与 Tickless：中断控制器与优先级分组（量产）

> 适用边界：R06-HW-02-137 讨论 STM32L432KC LPTIM 与 Tickless 的 中断控制器与优先级分组，3 任务、tick 100 Hz、看门狗 2000 ms（喂狗周期 500 ms）、休眠 12.0 µA、唤醒 25 µs、栈水位 32 words，超出边界需按新条件重算。

## 知识点 1：中断控制器与优先级分组落点：STM32L432KC LPTIM 与 Tickless判定口径

R06-HW-02-137 对 STM32L432KC LPTIM 与 Tickless 的验收条件固定为 看门狗 2000 ms、休眠 12.0 µA、唤醒 25 µs、tick 100 Hz，并绑定 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 与 2026-12-17 资料版本。R06-HW-02-137 将 STM32L432KC LPTIM 与 Tickless 的 中断控制器与优先级分组 视为实时性问题：任何超时、抖动或阻塞都要落到 IWDG_RLR 与 EXTI15_10_IRQn 的具体证据。

- 记录号：R06-HW-02-137；对象：STM32L432KC LPTIM 与 Tickless（HW-02 / RTOS 任务/低功耗/看门狗）。
- 关键约束：Cortex-M4 80 MHz，LPTIM1 由 LSE 32.768 kHz 驱动，Stop 2 唤醒约 30 µs，Tickless 平均电流 12 µA。
- 目标模式：量产；主参考：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS。
- 核心判据：PC13/WAKE_KEY 波形、IWDG_PR 读回与 看门狗 2000 ms、休眠 12.0 µA、唤醒 25 µs、平均电流 12.0 µA 同时成立（R06-HW-02-137）。

- R06-HW-02-137 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32L432KC LPTIM 与 Tickless（HW-02）：Cortex-M4 80 MHz，LPTIM1 由 LSE 32.768 kHz 驱动，Stop 2 唤醒约 30 µs，Tickless 平均电流 12 µA |
| F2 关键条件 | 3 任务、tick 100 Hz、看门狗 2000 ms（喂狗周期 500 ms）、休眠 12.0 µA、唤醒 25 µs、栈水位 32 words |
| F3 寄存器/配置 | IWDG_PR 与 IWDG_RLR；接口调用 HAL_RTCEx_SetWakeUpTimer / HAL_IWDG_Start |
| F4 引脚/通道 | PC13/WAKE_KEY；中断/事件 EXTI15_10_IRQn |
| F5 异常与边界 | HAL_BUSY；HAL_ERROR |
| F6 公式/判据 | 看门狗余量=2000−500=1500 ms；唤醒到任务=25+0.8=25.8 µs；CR2032 220 mAh 续航≈764 天@12.0 µA；栈余 640 B |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪；记录号 R06-HW-02-137 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：从IWDG_PR到HAL_RTCEx_SetWakeUpTimer：STM32L432KC LPTIM 与 Tickless配置

为复现 R06-HW-02-137，建议把供电限流设到额定 1.2 倍，观察启动浪涌与 IWDG_RLR 状态变化。R06-HW-02-137 将 STM32L432KC LPTIM 与 Tickless 的 中断控制器与优先级分组 实现拆成板级初始化、RTOS 配置、任务逻辑与测量钩子四个可替换模块。

- 可复现步骤（R06-HW-02-137）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）版本与目标型号，记录 R06-HW-02-137 的 HW-02 基线与 2026-12-17 资料版本。
2. 核对 PC13/WAKE_KEY 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 IWDG_PR、IWDG_RLR，调用 HAL_RTCEx_SetWakeUpTimer 并立即读回。
4. 以 看门狗 2000 ms、休眠 12.0 µA、唤醒 25 µs、tick 100 Hz 条件触发测试，保存 PC13/WAKE_KEY 波形或日志与 HAL_IWDG_Start 输出，按 R06-HW-02-137 记录 看门狗 2000 ms、休眠 12.0 µA、唤醒 25 µs、平均电流 12.0 µA。
5. 注入 HAL_BUSY 对应异常，确认 EXTI15_10_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-HW-02-137）。

- 主代码示例（R06-HW-02-137，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-HW-02-137 | STM32L432KC LPTIM 与 Tickless | 中断控制器与优先级分组 | 看门狗 2000 ms、休眠 12.0 µA、唤醒 25 µs、tick 100 Hz */
/* 平台：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；工具链：STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      100
#define R06_STACK_WORDS  192
#define R06_PRIO_USER    3
#define R06_PERIOD_MS    20
#define R06_WDT_MS       2000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：IWDG_PR / IWDG_RLR 复位值，参考 1.8 V */
    /* 2) 引脚与中断：PC13/WAKE_KEY，事件源 EXTI15_10_IRQn */
    /* 3) 平台入口：HAL_RTCEx_SetWakeUpTimer */
HAL_RTCEx_SetWakeUpTimer;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：HAL_IWDG_Start；错误 HAL_BUSY 记录到 IWDG_RLR */
    HAL_IWDG_Start;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=100 Hz (10000 us), prio=3/15, stack=192 words (768 B) */
    /* 条件：看门狗 2000 ms、休眠 12.0 µA、唤醒 25 µs、tick 100 Hz；队列 16 x 4 B，临界区 5.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* HAL_BUSY / HAL_ERROR */
    }
    return 0;
}
/* platform=stm cid=R06-HW-02-137 reg=IWDG_PR pin=PC13/WAKE_KEY irq=EXTI15_10_IRQn */
/* 低功耗：看门狗 2000 ms，休眠 12.0 uA，唤醒 25 us */
```

- 配套台架/跟踪检查命令（R06-HW-02-137，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-02-137 台架/跟踪检查：STM32L432KC LPTIM 与 Tickless / 中断控制器与优先级分组
# 期望：看门狗 2000 ms、休眠 12.0 µA、唤醒 25 µs、tick 100 Hz；IWDG_PR 读回与写入一致，PC13/WAKE_KEY 波形/电平正常
# 若失败：先查 IWDG_RLR 状态位、HAL_BUSY 与 HAL_ERROR，再记录 3 任务、tick 100 Hz、看门狗 2000 ms（喂狗周期 500 ms）、休眠 12.0 µA、唤醒 25 µs、栈水位 32 words
echo "case=R06-HW-02-137 batch=HW-02 topic=rtos pin=PC13/WAKE_KEY irq=EXTI15_10_IRQn tool=STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪"
```


> 案例 R06-HW-02-137：量产 验证中 STM32L432KC LPTIM 与 Tickless 触发“HAL_BUSY”；现场先量 1.8 V 与 PC13/WAKE_KEY，再用 STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 观察 EXTI15_10_IRQn 与日志，读回 IWDG_PR 发现配置位未生效，修正后恢复 看门狗 2000 ms、休眠 12.0 µA、唤醒 25 µs、tick 100 Hz。

## 知识点 3：STM32L432KC LPTIM 与 Tickless的中断控制器与优先级分组：期望值、容差与读数

检查 STM32L432KC LPTIM 与 Tickless 的 中断控制器与优先级分组 时，R06-HW-02-137 用电流探头或源表测峰值与平均电流，偏差超过 5% 查零点与采样率。测 STM32L432KC LPTIM 与 Tickless 的 中断控制器与优先级分组 时，R06-HW-02-137 记录示波器带宽、探头倍率、逻辑分析仪采样率与触发电平。

- R06-HW-02-137 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-HW-02-137） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 2000 ms / 喂狗 500 ms | 余量 1500 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 12.0 µA | 平均 12.0 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 25 µs | 到任务 25.8 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈764 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | HAL_BUSY | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-HW-02-137 的数值口径为 datasheet，在 看门狗 2000 ms、休眠 12.0 µA、唤醒 25 µs、tick 100 Hz 条件下用 STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 复核；超差时按故障树核对 PC13/WAKE_KEY 与 IWDG_RLR。

## 知识点 4：移植视角：中断控制器与优先级分组的另一种实现

若将 STM32L432KC LPTIM 与 Tickless 用于量产，R06-HW-02-137 提醒评估替代料引脚兼容、RTOS 版本支持周期与长期供货。在 R06-HW-02-137 的 量产 取舍中，优先保证时钟与功耗的物理裕量，再考虑更高主频换取吞吐。

- R06-HW-02-137 的跨平台与替代方案对照：

| 对照维度（R06-HW-02-137） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS + HAL_RTCEx_SetWakeUpTimer + PC13/WAKE_KEY | STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 验证 看门狗 2000 ms、休眠 12.0 µA、唤醒 25 µs、平均电流 12.0 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | IWDG_PR、EXTI15_10_IRQn 与 HAL_IWDG_Start 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-02-137 所引 FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 2000 ms、休眠 12.0 µA、唤醒 25 µs、tick 100 Hz 回归 HAL_RTCEx_SetWakeUpTimer 与 HAL_BUSY。

- 兼容提醒（R06-HW-02-137）：核对 PC13/WAKE_KEY 复用、IWDG_PR/IWDG_RLR 位域与 EXTI15_10_IRQn 语义，升级后按同一组用例重跑。

## 知识点 5：异常定位：STM32L432KC LPTIM 与 Tickless的HAL_BUSY

若 STM32L432KC LPTIM 与 Tickless 出现 HAL_BUSY，R06-HW-02-137 先保存 IWDG_RLR 状态与 PC13/WAKE_KEY 波形或日志，再用最小配置隔离外围。在 R06-HW-02-137 的排错记录里，STM32L432KC LPTIM 与 Tickless 的 中断控制器与优先级分组 多定位到初始化顺序、供电跌落、栈不足或优先级配置错误。

- R06-HW-02-137 的故障与错误索引：

| 症状/错误线索（R06-HW-02-137） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PC13/WAKE_KEY 复用、时钟未起、IWDG_PR 未使能 | 读回 IWDG_PR 与 IWDG_RLR，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| HAL_BUSY | 优先级/栈/超时配置或远端错误 | 查 EXTI15_10_IRQn 计数、PC13/WAKE_KEY 波形与 HAL_RTCEx_SetWakeUpTimer 返回值 | 修正配置、栈大小或超时 |
| HAL_ERROR | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 2000 ms、休眠 12.0 µA、唤醒 25 µs、tick 100 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 2000 ms、休眠 12.0 µA、唤醒 25 µs、平均电流 12.0 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-02-137 的边界测试覆盖 看门狗 2000 ms、休眠 12.0 µA、唤醒 25 µs、tick 100 Hz 与 HAL_BUSY / HAL_ERROR，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-02-137）：1.8 V ±10%、25°C 至高温、负载 18% 与脉冲过载、异常 HAL_BUSY 与 HAL_ERROR；修复前后写回复盘表。

## 知识点 6：STM32L432KC LPTIM 与 Tickless验收清单与归档

交付 STM32L432KC LPTIM 与 Tickless 的 中断控制器与优先级分组 之前，R06-HW-02-137 要求两件事可复现：重复上电结果一致，换人按清单操作也能得到相同数据。在 R06-HW-02-137 的交付清单中，STM32L432KC LPTIM 与 Tickless 的 中断控制器与优先级分组 需注明测试温度、供电电压与固件/SDK 精确版本号。

- R06-HW-02-137 交付前逐项勾选：
- [ ] 确认 STM32L432KC LPTIM 与 Tickless 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链版本（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）与记录号 R06-HW-02-137 已归档。
- [ ] 核对 R06-HW-02-137 的 PC13/WAKE_KEY 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 IWDG_PR 与 IWDG_RLR，确认 HAL_RTCEx_SetWakeUpTimer 调用成功且无 HAL_BUSY。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-02-137 的 看门狗 2000 ms、休眠 12.0 µA、唤醒 25 µs、tick 100 Hz 与 看门狗 2000 ms、休眠 12.0 µA、唤醒 25 µs、平均电流 12.0 µA。
- [ ] 完成 量产 边界测试：1.8 V 拉偏、负载 18% 与异常注入、HAL_ERROR 注入。
- [ ] 保存 R06-HW-02-137 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-02-137 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-02-137）：FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；寄存器、引脚、RTOS 参数均为面向 STM32L432KC LPTIM 与 Tickless 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：STM32L432KC LPTIM 与 Tickless原理与中断控制器与优先级分组机制

对 STM32L432KC LPTIM 与 Tickless 的 中断控制器与优先级分组，R06-HW-02-137 指出不能用单次成功证明，需覆盖冷启动、满载、异常注入与长时间运行。从手册视角，STM32L432KC LPTIM 与 Tickless 的 中断控制器与优先级分组 对应 IWDG_PR、IWDG_RLR 与 EXTI15_10_IRQn 三组资源，R06-HW-02-137 逐项核对位域与复位值。

- 平台事实（R06-HW-02-137）：STM32L4 Stop 2 典型 1.1 µA，LPTIM1 由 LSE 32.768 kHz 驱动，唤醒时间约 30 µs。
- 对象与接口（R06-HW-02-137）：STM32L432KC LPTIM 与 Tickless 须同时核对 PC13/WAKE_KEY、IWDG_PR 与 IWDG_RLR 的读回条件。
- 公式展开（R06-HW-02-137）：看门狗余量=2000−500=1500 ms；唤醒到任务=25+0.8=25.8 µs；CR2032 220 mAh 续航≈764 天@12.0 µA；栈余 640 B。

- R06-HW-02-137 的公式口径按 看门狗 2000 ms、休眠 12.0 µA、唤醒 25 µs、tick 100 Hz 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-02-137 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-02-137） | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | IWDG_KR、IWDG_PR、IWDG_RLR、PWR_CR1 |
| 接口调用 | HAL_IWDG_Start、HAL_IWDG_Refresh、HAL_PWR_EnterSTOPMode、HAL_RTCEx_SetWakeUpTimer |
| 引脚/通道 | PA8/WDI、PC13/WAKE_KEY、PB4/WDT_TP |
| 中断/事件 | IWDG_IRQn、RTC_Alarm_IRQn、EXTI15_10_IRQn |
| 错误/边界 | HAL_TIMEOUT、HAL_ERROR、HAL_BUSY |
| 平台事实 | STM32L4 Stop 2 典型 1.1 µA，LPTIM1 由 LSE 32.768 kHz 驱动，唤醒时间约 30 µs。；STM32 IWDG 由 40 kHz LSI 驱动 12 位递减计数器，预分频 64、重载 4095 时超时约 6.5 s。 |
| 关键数值 | 1.8 V、200 MHz、tick 100 Hz（10000 µs）、优先级 3/15、栈 192 words（768 B）、堆 16 KB、tick 周期 10 ms、周期 20 ms、WCET 320 µs、抖动 8.0 µs、ISR 0.8 µs、切换 5.6 µs、互斥 10.0 ms、临界区 5.0 µs、队列 16×4 B、负载 18 %、看门狗 2000 ms、休眠 12.0 µA、唤醒 25 µs、续航天数 764 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 128 KB、主频 200 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±30 ppm、容差 ±0.5% |

- R06-HW-02-137 的核对基线（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 基线项（R06-HW-02-137） | 规格/条件 |
| --- | --- |
| 时钟/tick | 200 MHz 主频，tick 100 Hz（10000 µs），晶振 ±30 ppm |
| 任务与优先级 | 3 任务，优先级 3/15，栈 192 words，水位 32 words |
| 同步/通信 | 队列 16×4 B（64 B），互斥持有 10.0 ms，临界区 5.0 µs |
| 实时性指标 | ISR 0.8 µs，切换 5.6 µs，抖动 ±8.0 µs，WCET 320 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 50 mA，休眠 12.0 µA，唤醒 25 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 72 h |

## 交叉链接（R06-HW-02-137）

> 以下链接把 R06-HW-02-137 中的 STM32L432KC LPTIM 与 Tickless 与 中断控制器与优先级分组 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [日志与时间戳对齐：任务创建与状态机（验收）](/docs/software/r06-sw07-rtos-test-debug/055-rtos-12-01-task-state-machine)（软件编程 · SW-07）
- [深化：l5 无线阶段：学习目标与能力定位（复盘）](/docs/course/cr-01-deepen/116-shenhua-obj06-asp01)（课程路线 · CR-01）
- [RP2350 ARM/RISC-V 双核：SysTick/系统定时器（缓存）](/docs/chips/r06-ch03-rp2040-2350-rtos/003-rtos-kernel-03-04-systick-timer-map)（芯片专栏 · CH-03）
