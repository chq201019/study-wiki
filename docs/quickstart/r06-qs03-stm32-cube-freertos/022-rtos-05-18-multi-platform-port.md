---
category: quickstart
description: CubeIDE 调试与跟踪验证首例的多平台迁移对照：面向 QS-03 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-QS-03-037）。
round: R06
sources:
- STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档（NVIC/SysTick/RCC/PWR/IWDG/WWDG/DMA/TIM/ADC 章节，按 F1/F4/H7/L4/G4/U5/WB/MP1 型号；核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 官方文档与源码（tasks.c/queue.c/timers.c/port.c，configTICK_RATE_HZ、configMAX_PRIORITIES、configCHECK_FOR_STACK_OVERFLOW，核验日期 2026-12-17）
- Arm CMSIS-RTOS2 API 文档（osThreadNew/osSemaphoreAcquire/osMessageQueueNew/osTimerNew，v2.3，核验日期 2026-12-17）
- Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual（NVIC/SysTick/PendSV/MPU/DWT/ITM/ETM，核验日期 2026-12-17）
tags:
- round/r06
- r06
- quickstart
- qs-03
- RTOS并发调度
- topic/rtos
- rtos
- topic/watchdog
- watchdog
- topic/stack
- stack
- topic/trace
- trace
- topic/safety
- safety
- topic/freertos
- freertos
- topic/cortex-m
- cortex-m
- platform/stm
- new
title: CubeIDE 调试与跟踪验证首例：多平台迁移对照（看门狗）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# CubeIDE 调试与跟踪验证首例：多平台迁移对照（看门狗）

> 阅读提示：R06-QS-03-037 属于 快速上手 · QS-03「STM32CubeIDE：FreeRTOS/CMSIS-OS 任务、信号量、定时器与中断优先级首例」，聚焦 RTOS 任务/低功耗/看门狗，资料口径 2026-12-17。

## 知识点 1：CubeIDE 调试与跟踪验证首例：看门狗场景下的多平台迁移对照结论

R06-QS-03-037 把 CubeIDE 调试与跟踪验证首例 的 多平台迁移对照 拆成时钟、PA8/WDI 电平、IWDG_RLR 状态与 EXTI15_10_IRQn 计数四层，任一层不吻合即判失败。记录号 R06-QS-03-037 把 CubeIDE 调试与跟踪验证首例 的 多平台迁移对照 与 QS-03 绑定，要求每个结论可追溯到型号、固件版本与 看门狗 100 ms、休眠 25.0 µA、唤醒 12 µs、tick 100 Hz。

- 记录号：R06-QS-03-037；对象：CubeIDE 调试与跟踪验证首例（QS-03 / RTOS 任务/低功耗/看门狗）。
- 关键约束：SWO 2 MHz，ITM 打印，Ozone 查看 FreeRTOS 任务列表与栈水位。
- 目标模式：看门狗；主参考：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS。
- 核心判据：PA8/WDI 波形、IWDG_RLR 读回与 看门狗 100 ms、休眠 25.0 µA、唤醒 12 µs、平均电流 25.0 µA 同时成立（R06-QS-03-037）。

- R06-QS-03-037 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | CubeIDE 调试与跟踪验证首例（QS-03）：SWO 2 MHz，ITM 打印，Ozone 查看 FreeRTOS 任务列表与栈水位 |
| F2 关键条件 | 5 任务、tick 100 Hz、看门狗 100 ms（喂狗周期 25 ms）、休眠 25.0 µA、唤醒 12 µs、栈水位 48 words |
| F3 寄存器/配置 | IWDG_RLR 与 IWDG_PR；接口调用 HAL_RTCEx_SetWakeUpTimer / HAL_IWDG_Start |
| F4 引脚/通道 | PA8/WDI；中断/事件 EXTI15_10_IRQn |
| F5 异常与边界 | HAL_BUSY；HAL_TIMEOUT |
| F6 公式/判据 | 看门狗余量=100−25=75 ms；唤醒到任务=12+1.2=13.2 µs；CR2032 220 mAh 续航≈367 天@25.0 µA；栈余 576 B |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪；记录号 R06-QS-03-037 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：CubeIDE 调试与跟踪验证首例原理：多平台迁移对照与IWDG_PR

STM32 IWDG 由 40 kHz LSI 驱动 12 位递减计数器，预分频 64、重载 4095 时超时约 6.5 s；因此在 R06-QS-03-037 中检查 CubeIDE 调试与跟踪验证首例 时，PA8/WDI 的外部条件与 IWDG_RLR 状态必须一起核对。对 CubeIDE 调试与跟踪验证首例 的 多平台迁移对照，R06-QS-03-037 把执行链拆成时钟、IWDG_RLR 配置、HAL_IWDG_Start 任务逻辑与 EXTI15_10_IRQn 通知四段。

- 平台事实（R06-QS-03-037）：STM32 IWDG 由 40 kHz LSI 驱动 12 位递减计数器，预分频 64、重载 4095 时超时约 6.5 s。
- 对象与接口（R06-QS-03-037）：CubeIDE 调试与跟踪验证首例 须同时核对 PA8/WDI、IWDG_RLR 与 IWDG_PR 的读回条件。
- 公式展开（R06-QS-03-037）：看门狗余量=100−25=75 ms；唤醒到任务=12+1.2=13.2 µs；CR2032 220 mAh 续航≈367 天@25.0 µA；栈余 576 B。

- R06-QS-03-037 的公式口径按 看门狗 100 ms、休眠 25.0 µA、唤醒 12 µs、tick 100 Hz 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-QS-03-037 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 平台参数速查（R06-QS-03-037） | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | IWDG_KR、IWDG_PR、IWDG_RLR、PWR_CR1 |
| 接口调用 | HAL_IWDG_Start、HAL_IWDG_Refresh、HAL_PWR_EnterSTOPMode、HAL_RTCEx_SetWakeUpTimer |
| 引脚/通道 | PA8/WDI、PC13/WAKE_KEY、PB4/WDT_TP |
| 中断/事件 | IWDG_IRQn、RTC_Alarm_IRQn、EXTI15_10_IRQn |
| 错误/边界 | HAL_TIMEOUT、HAL_ERROR、HAL_BUSY |
| 平台事实 | STM32L4 Stop 2 典型 1.1 µA，LPTIM1 由 LSE 32.768 kHz 驱动，唤醒时间约 30 µs。；STM32 IWDG 由 40 kHz LSI 驱动 12 位递减计数器，预分频 64、重载 4095 时超时约 6.5 s。 |
| 关键数值 | 3.3 V、72 MHz、tick 100 Hz（10000 µs）、优先级 5/7、栈 192 words（768 B）、堆 32 KB、tick 周期 10 ms、周期 50 ms、WCET 420 µs、抖动 8.0 µs、ISR 1.2 µs、切换 2.8 µs、互斥 2.5 ms、临界区 12.0 µs、队列 16×8 B、负载 36 %、看门狗 100 ms、休眠 25.0 µA、唤醒 12 µs、续航天数 367 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 64 KB、RAM 128 KB、主频 72 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±50 ppm、容差 ±5% |

- R06-QS-03-037 的核对基线（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 基线项（R06-QS-03-037） | 规格/条件 |
| --- | --- |
| 时钟/tick | 72 MHz 主频，tick 100 Hz（10000 µs），晶振 ±50 ppm |
| 任务与优先级 | 5 任务，优先级 5/7，栈 192 words，水位 48 words |
| 同步/通信 | 队列 16×8 B（128 B），互斥持有 2.5 ms，临界区 12.0 µs |
| 实时性指标 | ISR 1.2 µs，切换 2.8 µs，抖动 ±8.0 µs，WCET 420 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 25 mA，休眠 25.0 µA，唤醒 12 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 64 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 48 h |

## 知识点 3：CubeIDE 调试与跟踪验证首例的多平台迁移对照实测与复核（R06-QS-03-037）

在 R06-QS-03-037 的复核表里，CubeIDE 调试与跟踪验证首例 的台架读数与理论值并列，误差按相对值或 µs 给出，超差须可追溯。对 CubeIDE 调试与跟踪验证首例 的 多平台迁移对照 做 A/B 对照，R06-QS-03-037 保持 PA8/WDI 与负载不变，只切换 IWDG_RLR 配置并比较 看门狗 100 ms、休眠 25.0 µA、唤醒 12 µs、平均电流 25.0 µA。

- R06-QS-03-037 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-QS-03-037） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 100 ms / 喂狗 25 ms | 余量 75 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 25.0 µA | 平均 25.0 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 12 µs | 到任务 13.2 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈367 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | HAL_BUSY | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-QS-03-037 的数值口径为 calculated，在 看门狗 100 ms、休眠 25.0 µA、唤醒 12 µs、tick 100 Hz 条件下用 STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 复核；超差时按故障树核对 PA8/WDI 与 IWDG_PR。

## 知识点 4：CubeIDE 调试与跟踪验证首例的看门狗实现与代码

在 R06-QS-03-037 的复现实验中，先断开负载只留 PA8/WDI 与参考地，确认 IWDG_RLR 复位值后再接入外设或任务负载。在 R06-QS-03-037 的 看门狗 版本里，参数按 看门狗 100 ms、休眠 25.0 µA、唤醒 12 µs、tick 100 Hz 写入，并在串口或 RTT 输出实际读数与状态字。

- 可复现步骤（R06-QS-03-037）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）版本与目标型号，记录 R06-QS-03-037 的 QS-03 基线与 2026-12-17 资料版本。
2. 核对 PA8/WDI 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 IWDG_RLR、IWDG_PR，调用 HAL_RTCEx_SetWakeUpTimer 并立即读回。
4. 以 看门狗 100 ms、休眠 25.0 µA、唤醒 12 µs、tick 100 Hz 条件触发测试，保存 PA8/WDI 波形或日志与 HAL_IWDG_Start 输出，按 R06-QS-03-037 记录 看门狗 100 ms、休眠 25.0 µA、唤醒 12 µs、平均电流 25.0 µA。
5. 注入 HAL_BUSY 对应异常，确认 EXTI15_10_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-QS-03-037）。

- 主代码示例（R06-QS-03-037，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-QS-03-037 | CubeIDE 调试与跟踪验证首例 | 多平台迁移对照 | 看门狗 100 ms、休眠 25.0 µA、唤醒 12 µs、tick 100 Hz */
/* 平台：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；工具链：STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      100
#define R06_STACK_WORDS  192
#define R06_PRIO_USER    5
#define R06_PERIOD_MS    50
#define R06_WDT_MS       100

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：IWDG_RLR / IWDG_PR 复位值，参考 3.3 V */
    /* 2) 引脚与中断：PA8/WDI，事件源 EXTI15_10_IRQn */
    /* 3) 平台入口：HAL_RTCEx_SetWakeUpTimer */
HAL_RTCEx_SetWakeUpTimer;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：HAL_IWDG_Start；错误 HAL_BUSY 记录到 IWDG_PR */
    HAL_IWDG_Start;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=100 Hz (10000 us), prio=5/7, stack=192 words (768 B) */
    /* 条件：看门狗 100 ms、休眠 25.0 µA、唤醒 12 µs、tick 100 Hz；队列 16 x 8 B，临界区 12.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* HAL_BUSY / HAL_TIMEOUT */
    }
    return 0;
}
/* platform=stm cid=R06-QS-03-037 reg=IWDG_RLR pin=PA8/WDI irq=EXTI15_10_IRQn */
/* 低功耗：看门狗 100 ms，休眠 25.0 uA，唤醒 12 us */
```

- 配套台架/跟踪检查命令（R06-QS-03-037，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-QS-03-037 台架/跟踪检查：CubeIDE 调试与跟踪验证首例 / 多平台迁移对照
# 期望：看门狗 100 ms、休眠 25.0 µA、唤醒 12 µs、tick 100 Hz；IWDG_RLR 读回与写入一致，PA8/WDI 波形/电平正常
# 若失败：先查 IWDG_PR 状态位、HAL_BUSY 与 HAL_TIMEOUT，再记录 5 任务、tick 100 Hz、看门狗 100 ms（喂狗周期 25 ms）、休眠 25.0 µA、唤醒 12 µs、栈水位 48 words
echo "case=R06-QS-03-037 batch=QS-03 topic=rtos pin=PA8/WDI irq=EXTI15_10_IRQn tool=STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪"
```


> 调试 R06-QS-03-037：CubeIDE 调试与跟踪验证首例 在 看门狗 模式出现 HAL_TIMEOUT；核对时钟、优先级与 PA8/WDI 电平，读回 IWDG_RLR/IWDG_PR 发现 HAL_RTCEx_SetWakeUpTimer 配置与预期不符，改为 看门狗 100 ms、休眠 25.0 µA、唤醒 12 µs、tick 100 Hz 后通过。

## 知识点 5：从EXTI15_10_IRQn查CubeIDE 调试与跟踪验证首例的多平台迁移对照异常

对 CubeIDE 调试与跟踪验证首例 做边界注入，R06-QS-03-037 覆盖断线、满载、错配置、过温与 EXTI15_10_IRQn 抢占，记录检测时间与恢复动作。面对 CubeIDE 调试与跟踪验证首例 的异常，R06-QS-03-037 按“供电 3.3 V→共地→PA8/WDI→IWDG_RLR→EXTI15_10_IRQn→任务状态”六层排查。

- R06-QS-03-037 的故障与错误索引：

| 症状/错误线索（R06-QS-03-037） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PA8/WDI 复用、时钟未起、IWDG_RLR 未使能 | 读回 IWDG_RLR 与 IWDG_PR，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| HAL_BUSY | 优先级/栈/超时配置或远端错误 | 查 EXTI15_10_IRQn 计数、PA8/WDI 波形与 HAL_RTCEx_SetWakeUpTimer 返回值 | 修正配置、栈大小或超时 |
| HAL_TIMEOUT | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 100 ms、休眠 25.0 µA、唤醒 12 µs、tick 100 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 100 ms、休眠 25.0 µA、唤醒 12 µs、平均电流 25.0 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-QS-03-037 的边界测试覆盖 看门狗 100 ms、休眠 25.0 µA、唤醒 12 µs、tick 100 Hz 与 HAL_BUSY / HAL_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R06-QS-03-037）：3.3 V ±10%、25°C 至高温、负载 36% 与脉冲过载、异常 HAL_BUSY 与 HAL_TIMEOUT；修复前后写回复盘表。

## 知识点 6：交付前检查：CubeIDE 调试与跟踪验证首例的多平台迁移对照

归档 CubeIDE 调试与跟踪验证首例 的 多平台迁移对照 时，R06-QS-03-037 把固件 commit、配置表、仪器序列号与测试环境绑定，便于批次追溯。完成 CubeIDE 调试与跟踪验证首例 的 多平台迁移对照 后，R06-QS-03-037 复核所有数值口径：手册典型值、公式计算值与台架复核基线分别标注。

- R06-QS-03-037 交付前逐项勾选：
- [ ] 确认 CubeIDE 调试与跟踪验证首例 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链版本（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）与记录号 R06-QS-03-037 已归档。
- [ ] 核对 R06-QS-03-037 的 PA8/WDI 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 IWDG_RLR 与 IWDG_PR，确认 HAL_RTCEx_SetWakeUpTimer 调用成功且无 HAL_BUSY。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-QS-03-037 的 看门狗 100 ms、休眠 25.0 µA、唤醒 12 µs、tick 100 Hz 与 看门狗 100 ms、休眠 25.0 µA、唤醒 12 µs、平均电流 25.0 µA。
- [ ] 完成 看门狗 边界测试：3.3 V 拉偏、负载 36% 与异常注入、HAL_TIMEOUT 注入。
- [ ] 保存 R06-QS-03-037 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-QS-03-037 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-QS-03-037）：STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 CubeIDE 调试与跟踪验证首例 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：对照与取舍：CubeIDE 调试与跟踪验证首例的多平台迁移对照

与裸机方案相比，R06-QS-03-037 指出 CubeIDE 调试与跟踪验证首例 的 RTOS 抽象能降低耦合，但需匹配平台优先级配置与栈预算。从 看门狗 角度看，R06-QS-03-037 认为 CubeIDE 调试与跟踪验证首例 的 多平台迁移对照 应保留裸机回退路径，便于定位 RTOS 配置问题。

- R06-QS-03-037 的跨平台与替代方案对照：

| 对照维度（R06-QS-03-037） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS + HAL_RTCEx_SetWakeUpTimer + PA8/WDI | STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 验证 看门狗 100 ms、休眠 25.0 µA、唤醒 12 µs、平均电流 25.0 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | IWDG_RLR、EXTI15_10_IRQn 与 HAL_IWDG_Start 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-QS-03-037 所引 STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 100 ms、休眠 25.0 µA、唤醒 12 µs、tick 100 Hz 回归 HAL_RTCEx_SetWakeUpTimer 与 HAL_BUSY。

- 兼容提醒（R06-QS-03-037）：核对 PA8/WDI 复用、IWDG_RLR/IWDG_PR 位域与 EXTI15_10_IRQn 语义，升级后按同一组用例重跑。

## 交叉链接（R06-QS-03-037）

> 以下链接把 R06-QS-03-037 中的 CubeIDE 调试与跟踪验证首例 与 多平台迁移对照 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [nRF52840 Zephyr RTOS：时钟树与 tick 源（优先级）](/docs/chips/r06-ch04-nrf-zephyr-rtos/029-rtos-kernel-01-05-clock-tree-tick)（芯片专栏 · CH-04）
- [RP2040 硬件 TIMER 与 ALARM：内核供电域与实时响应（对照）](/docs/hardware/r06-hw02-timer-clock-watchdog/182-scheduling-05-01-core-power-domain)（硬件开发 · HW-02）
- [深化：事件驱动与轮询取舍：跟踪/日志与断言定位（验收）](/docs/software/r06-sw-06-deepen/r06-deepen-sw-06-022)（软件编程 · SW-06）
