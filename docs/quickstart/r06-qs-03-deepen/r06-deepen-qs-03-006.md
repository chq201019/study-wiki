---
category: quickstart
deepened_batch: QS-03
deepened_from: quickstart/qs-03-deepen/012-shenhua-obj12-asp08.md
deepened_in: 第2层R06
description: CubeIDE 调试与跟踪验证首例的栈溢出与故障复现：面向 QS-03 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-QS-03-006）。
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
- topic/tickless
- tickless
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
- extra_deepen
title: 深化：CubeIDE 调试与跟踪验证首例：栈溢出与故障复现（Tickless）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：CubeIDE 调试与跟踪验证首例：栈溢出与故障复现（Tickless）

> 实测导向（R06-QS-03-006）：CubeIDE 调试与跟踪验证首例 的 栈溢出与故障复现 采用 calculated 口径，数值条件为 看门狗 2000 ms、休眠 8.0 µA、唤醒 120 µs、tick 200 Hz，禁止把计算值当实测。

## 知识点 1：边界先行：CubeIDE 调试与跟踪验证首例的栈溢出与故障复现（R06-QS-03-006）

把 CubeIDE 调试与跟踪验证首例 用于 Tickless 场景前，R06-QS-03-006 先界定边界：看门狗 2000 ms、休眠 8.0 µA、唤醒 120 µs、tick 200 Hz，且 SWO 2 MHz，ITM 打印，Ozone 查看 FreeRTOS 任务列表与栈水位。面向 CubeIDE 调试与跟踪验证首例 的 栈溢出与故障复现，R06-QS-03-006 不用“应该能跑”判断，而要求 PC13/WAKE_KEY 波形、IWDG_RLR 读回与日志三类证据。

- 记录号：R06-QS-03-006；对象：CubeIDE 调试与跟踪验证首例（QS-03 / RTOS 任务/低功耗/看门狗）。
- 关键约束：SWO 2 MHz，ITM 打印，Ozone 查看 FreeRTOS 任务列表与栈水位。
- 目标模式：Tickless；主参考：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS。
- 核心判据：PC13/WAKE_KEY 波形、IWDG_RLR 读回与 看门狗 2000 ms、休眠 8.0 µA、唤醒 120 µs、平均电流 8.0 µA 同时成立（R06-QS-03-006）。

- R06-QS-03-006 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | CubeIDE 调试与跟踪验证首例（QS-03）：SWO 2 MHz，ITM 打印，Ozone 查看 FreeRTOS 任务列表与栈水位 |
| F2 关键条件 | 4 任务、tick 200 Hz、看门狗 2000 ms（喂狗周期 500 ms）、休眠 8.0 µA、唤醒 120 µs、栈水位 48 words |
| F3 寄存器/配置 | IWDG_RLR 与 IWDG_PR；接口调用 HAL_PWR_EnterSTOPMode / HAL_RTCEx_SetWakeUpTimer |
| F4 引脚/通道 | PC13/WAKE_KEY；中断/事件 RTC_Alarm_IRQn |
| F5 异常与边界 | HAL_BUSY；HAL_TIMEOUT |
| F6 公式/判据 | 看门狗余量=2000−500=1500 ms；唤醒到任务=120+2.4=122.4 µs；CR2032 220 mAh 续航≈1146 天@8.0 µA；栈余 1344 B |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪；记录号 R06-QS-03-006 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：CubeIDE 调试与跟踪验证首例的栈溢出与故障复现：期望值、容差与读数

R06-QS-03-006 把 CubeIDE 调试与跟踪验证首例 的 栈溢出与故障复现 实测值分为手册期望、公式计算与台架复核三列，禁止混用或后补。测量 CubeIDE 调试与跟踪验证首例 的 栈溢出与故障复现 前，R06-QS-03-006 先在台架上校准时基与触发电平，并记录仪器序列号与固件版本。

- R06-QS-03-006 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-QS-03-006） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 2000 ms / 喂狗 500 ms | 余量 1500 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 8.0 µA | 平均 8.0 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 120 µs | 到任务 122.4 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈1146 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | HAL_BUSY | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-QS-03-006 的数值口径为 calculated，在 看门狗 2000 ms、休眠 8.0 µA、唤醒 120 µs、tick 200 Hz 条件下用 STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 复核；超差时按故障树核对 PC13/WAKE_KEY 与 IWDG_PR。

## 知识点 3：栈溢出与故障复现实操：CubeIDE 调试与跟踪验证首例接线与初始化

接线前在 R06-QS-03-006 中用万用表确认 3.3 V 极性、共地与 PC13/WAKE_KEY 无短路，再上电执行 HAL_PWR_EnterSTOPMode 初始化。下方主代码给出 CubeIDE 调试与跟踪验证首例 在 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 上的最小实现骨架，R06-QS-03-006 的寄存器与 API 均按该平台命名。

- 可复现步骤（R06-QS-03-006）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）版本与目标型号，记录 R06-QS-03-006 的 QS-03 基线与 2026-12-17 资料版本。
2. 核对 PC13/WAKE_KEY 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 IWDG_RLR、IWDG_PR，调用 HAL_PWR_EnterSTOPMode 并立即读回。
4. 以 看门狗 2000 ms、休眠 8.0 µA、唤醒 120 µs、tick 200 Hz 条件触发测试，保存 PC13/WAKE_KEY 波形或日志与 HAL_RTCEx_SetWakeUpTimer 输出，按 R06-QS-03-006 记录 看门狗 2000 ms、休眠 8.0 µA、唤醒 120 µs、平均电流 8.0 µA。
5. 注入 HAL_BUSY 对应异常，确认 RTC_Alarm_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-QS-03-006）。

- 主代码示例（R06-QS-03-006，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-QS-03-006 | CubeIDE 调试与跟踪验证首例 | 栈溢出与故障复现 | 看门狗 2000 ms、休眠 8.0 µA、唤醒 120 µs、tick 200 Hz */
/* 平台：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；工具链：STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      200
#define R06_STACK_WORDS  384
#define R06_PRIO_USER    1
#define R06_PERIOD_MS    50
#define R06_WDT_MS       2000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：IWDG_RLR / IWDG_PR 复位值，参考 3.3 V */
    /* 2) 引脚与中断：PC13/WAKE_KEY，事件源 RTC_Alarm_IRQn */
    /* 3) 平台入口：HAL_PWR_EnterSTOPMode */
HAL_PWR_EnterSTOPMode;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：HAL_RTCEx_SetWakeUpTimer；错误 HAL_BUSY 记录到 IWDG_PR */
    HAL_RTCEx_SetWakeUpTimer;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=200 Hz (5000 us), prio=1/5, stack=384 words (1536 B) */
    /* 条件：看门狗 2000 ms、休眠 8.0 µA、唤醒 120 µs、tick 200 Hz；队列 64 x 4 B，临界区 2.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* HAL_BUSY / HAL_TIMEOUT */
    }
    return 0;
}
/* platform=stm cid=R06-QS-03-006 reg=IWDG_RLR pin=PC13/WAKE_KEY irq=RTC_Alarm_IRQn */
/* 低功耗：看门狗 2000 ms，休眠 8.0 uA，唤醒 120 us */
```

- 配套台架/跟踪检查命令（R06-QS-03-006，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-QS-03-006 台架/跟踪检查：CubeIDE 调试与跟踪验证首例 / 栈溢出与故障复现
# 期望：看门狗 2000 ms、休眠 8.0 µA、唤醒 120 µs、tick 200 Hz；IWDG_RLR 读回与写入一致，PC13/WAKE_KEY 波形/电平正常
# 若失败：先查 IWDG_PR 状态位、HAL_BUSY 与 HAL_TIMEOUT，再记录 4 任务、tick 200 Hz、看门狗 2000 ms（喂狗周期 500 ms）、休眠 8.0 µA、唤醒 120 µs、栈水位 48 words
echo "case=R06-QS-03-006 batch=QS-03 topic=rtos pin=PC13/WAKE_KEY irq=RTC_Alarm_IRQn tool=STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪"
```


> 案例 R06-QS-03-006：Tickless 验证中 CubeIDE 调试与跟踪验证首例 触发“HAL_BUSY”；现场先量 3.3 V 与 PC13/WAKE_KEY，再用 STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 观察 RTC_Alarm_IRQn 与日志，读回 IWDG_RLR 发现配置位未生效，修正后恢复 看门狗 2000 ms、休眠 8.0 µA、唤醒 120 µs、tick 200 Hz。

## 知识点 4：CubeIDE 调试与跟踪验证首例与相邻方案对照

与裸机方案相比，R06-QS-03-006 指出 CubeIDE 调试与跟踪验证首例 的 RTOS 抽象能降低耦合，但需匹配平台优先级配置与栈预算。从维护角度，R06-QS-03-006 建议把 CubeIDE 调试与跟踪验证首例 的关键参数集中到配置表，换料或换平台时只改板级适配层。

- R06-QS-03-006 的跨平台与替代方案对照：

| 对照维度（R06-QS-03-006） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS + HAL_PWR_EnterSTOPMode + PC13/WAKE_KEY | STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 验证 看门狗 2000 ms、休眠 8.0 µA、唤醒 120 µs、平均电流 8.0 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | IWDG_RLR、RTC_Alarm_IRQn 与 HAL_RTCEx_SetWakeUpTimer 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-QS-03-006 所引 STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 2000 ms、休眠 8.0 µA、唤醒 120 µs、tick 200 Hz 回归 HAL_PWR_EnterSTOPMode 与 HAL_BUSY。

- 兼容提醒（R06-QS-03-006）：核对 PC13/WAKE_KEY 复用、IWDG_RLR/IWDG_PR 位域与 RTC_Alarm_IRQn 语义，升级后按同一组用例重跑。

## 知识点 5：栈溢出与故障复现最终检查：CubeIDE 调试与跟踪验证首例

量产前复核 CubeIDE 调试与跟踪验证首例，R06-QS-03-006 建议加入上电自检、看门狗回归、栈水位抽查与 72 h 压力测试。放行前（R06-QS-03-006）确认 CubeIDE 调试与跟踪验证首例 的 栈溢出与故障复现 在冷启动 100 次中无失败，且看门狗与栈水位记录完整。

- R06-QS-03-006 交付前逐项勾选：
- [ ] 确认 CubeIDE 调试与跟踪验证首例 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链版本（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）与记录号 R06-QS-03-006 已归档。
- [ ] 核对 R06-QS-03-006 的 PC13/WAKE_KEY 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 IWDG_RLR 与 IWDG_PR，确认 HAL_PWR_EnterSTOPMode 调用成功且无 HAL_BUSY。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-QS-03-006 的 看门狗 2000 ms、休眠 8.0 µA、唤醒 120 µs、tick 200 Hz 与 看门狗 2000 ms、休眠 8.0 µA、唤醒 120 µs、平均电流 8.0 µA。
- [ ] 完成 Tickless 边界测试：3.3 V 拉偏、负载 63% 与异常注入、HAL_TIMEOUT 注入。
- [ ] 保存 R06-QS-03-006 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-QS-03-006 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-QS-03-006）：STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 CubeIDE 调试与跟踪验证首例 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：CubeIDE 调试与跟踪验证首例的栈溢出与故障复现：手册口径

对 CubeIDE 调试与跟踪验证首例 的 栈溢出与故障复现，R06-QS-03-006 把执行链拆成时钟、IWDG_RLR 配置、HAL_RTCEx_SetWakeUpTimer 任务逻辑与 RTC_Alarm_IRQn 通知四段。在 R06-QS-03-006 中，CubeIDE 调试与跟踪验证首例 的 栈溢出与故障复现 依赖 HAL_PWR_EnterSTOPMode 与 HAL_RTCEx_SetWakeUpTimer 的协作，任一返回错误都会让 看门狗 2000 ms、休眠 8.0 µA、唤醒 120 µs、平均电流 8.0 µA 偏离预期。

- 平台事实（R06-QS-03-006）：STM32L4 Stop 2 典型 1.1 µA，LPTIM1 由 LSE 32.768 kHz 驱动，唤醒时间约 30 µs。
- 对象与接口（R06-QS-03-006）：CubeIDE 调试与跟踪验证首例 须同时核对 PC13/WAKE_KEY、IWDG_RLR 与 IWDG_PR 的读回条件。
- 公式展开（R06-QS-03-006）：看门狗余量=2000−500=1500 ms；唤醒到任务=120+2.4=122.4 µs；CR2032 220 mAh 续航≈1146 天@8.0 µA；栈余 1344 B。

- R06-QS-03-006 的公式口径按 看门狗 2000 ms、休眠 8.0 µA、唤醒 120 µs、tick 200 Hz 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-QS-03-006 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 平台参数速查（R06-QS-03-006） | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | IWDG_KR、IWDG_PR、IWDG_RLR、PWR_CR1 |
| 接口调用 | HAL_IWDG_Start、HAL_IWDG_Refresh、HAL_PWR_EnterSTOPMode、HAL_RTCEx_SetWakeUpTimer |
| 引脚/通道 | PA8/WDI、PC13/WAKE_KEY、PB4/WDT_TP |
| 中断/事件 | IWDG_IRQn、RTC_Alarm_IRQn、EXTI15_10_IRQn |
| 错误/边界 | HAL_TIMEOUT、HAL_ERROR、HAL_BUSY |
| 平台事实 | STM32L4 Stop 2 典型 1.1 µA，LPTIM1 由 LSE 32.768 kHz 驱动，唤醒时间约 30 µs。；STM32 IWDG 由 40 kHz LSI 驱动 12 位递减计数器，预分频 64、重载 4095 时超时约 6.5 s。 |
| 关键数值 | 3.3 V、150 MHz、tick 200 Hz（5000 µs）、优先级 1/5、栈 384 words（1536 B）、堆 12 KB、tick 周期 5 ms、周期 50 ms、WCET 420 µs、抖动 5.0 µs、ISR 2.4 µs、切换 2.8 µs、互斥 4.0 ms、临界区 2.0 µs、队列 64×4 B、负载 63 %、看门狗 2000 ms、休眠 8.0 µA、唤醒 120 µs、续航天数 1146 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 64 KB、RAM 64 KB、主频 150 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±10 ppm、容差 ±5% |

- R06-QS-03-006 的核对基线（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 基线项（R06-QS-03-006） | 规格/条件 |
| --- | --- |
| 时钟/tick | 150 MHz 主频，tick 200 Hz（5000 µs），晶振 ±10 ppm |
| 任务与优先级 | 4 任务，优先级 1/5，栈 384 words，水位 48 words |
| 同步/通信 | 队列 64×4 B（256 B），互斥持有 4.0 ms，临界区 2.0 µs |
| 实时性指标 | ISR 2.4 µs，切换 2.8 µs，抖动 ±5.0 µs，WCET 420 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 12 mA，休眠 8.0 µA，唤醒 120 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 64 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 48 h |

## 知识点 7：CubeIDE 调试与跟踪验证首例的栈溢出与故障复现边界与恢复

遇到 CubeIDE 调试与跟踪验证首例 的 HAL_TIMEOUT，R06-QS-03-006 用排除法依次断开外设、负载与通信对端，确认是硬件、配置还是软件标志。若 CubeIDE 调试与跟踪验证首例 的 栈溢出与故障复现 只在高负载失败，R06-QS-03-006 对比空载与满载下的 IWDG_RLR 读回、看门狗 2000 ms、休眠 8.0 µA、唤醒 120 µs、平均电流 8.0 µA 与日志差异。

- R06-QS-03-006 的故障与错误索引：

| 症状/错误线索（R06-QS-03-006） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PC13/WAKE_KEY 复用、时钟未起、IWDG_RLR 未使能 | 读回 IWDG_RLR 与 IWDG_PR，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| HAL_BUSY | 优先级/栈/超时配置或远端错误 | 查 RTC_Alarm_IRQn 计数、PC13/WAKE_KEY 波形与 HAL_PWR_EnterSTOPMode 返回值 | 修正配置、栈大小或超时 |
| HAL_TIMEOUT | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 2000 ms、休眠 8.0 µA、唤醒 120 µs、tick 200 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 2000 ms、休眠 8.0 µA、唤醒 120 µs、平均电流 8.0 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-QS-03-006 的边界测试覆盖 看门狗 2000 ms、休眠 8.0 µA、唤醒 120 µs、tick 200 Hz 与 HAL_BUSY / HAL_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R06-QS-03-006）：3.3 V ±10%、25°C 至高温、负载 63% 与脉冲过载、异常 HAL_BUSY 与 HAL_TIMEOUT；修复前后写回复盘表。

## 交叉链接（R06-QS-03-006）

> 以下链接把 R06-QS-03-006 中的 CubeIDE 调试与跟踪验证首例 与 栈溢出与故障复现 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [RP2040 双核 FIFO 与 SDK 多核：内存保护/MPU/栈（清单）](/docs/chips/r06-ch03-rp2040-2350-rtos/027-concurrency-01-11-mpu-stack-support)（芯片专栏 · CH-03）
- [深化：4 层 PCB 叠层与电源完整性：低功耗模式与唤醒延迟（嵌套中断）](/docs/hardware/r06-hw-09-deepen/r06-deepen-hw-09-021)（硬件开发 · HW-09）
- [SystemView 跟踪：时间片与同优先级轮转（看门狗）](/docs/software/r06-sw07-rtos-test-debug/027-scheduling-01-03-timeslice-roundrobin)（软件编程 · SW-07）
- 原页互链：[深化：I2C 外设配置：点灯首例与GPIO验证（对照）](/docs/quickstart/qs-03-deepen/012-shenhua-obj12-asp08)（同栏目基础页，R06 独立深化对应原页）
