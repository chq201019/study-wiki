---
category: reference
description: 串口/RTT/SWO 日志接线的中断向量与优先级表：面向 RF-03 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-RF-03-056）。
round: R06
sources:
- 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档（FreeRTOS V11.1、Zephyr 4.0、Embassy 0.4、STM32 HAL 1.27、ESP-IDF 5.5，核验日期 2026-12-17）
- Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档（核验日期 2026-12-17）
- Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual（NVIC/SysTick/PendSV/MPU/DWT/ITM/ETM，核验日期 2026-12-17）
- STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档（NVIC/SysTick/RCC/PWR/IWDG/WWDG/DMA/TIM/ADC 章节，按 F1/F4/H7/L4/G4/U5/WB/MP1 型号；核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（FreeRTOS/SMP/Task Watchdog/esp_timer/esp_pm/Interrupt Allocation，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C6 Technical Reference Manual（核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（multicore/SIO FIFO/spinlock/hardware_alarm/PIO/FreeRTOS SMP 端口，核验日期 2026-12-17）
tags:
- round/r06
- r06
- reference
- rf-03
- RTOS并发调度
- topic/rtos
- rtos
- topic/lowpower
- lowpower
- topic/trace
- trace
- topic/queue
- queue
- topic/interrupt
- interrupt
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/hwgen
- new
title: 串口/RTT/SWO 日志接线：中断向量与优先级表（清单）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 串口/RTT/SWO 日志接线：中断向量与优先级表（清单）

> 适用边界：R06-RF-03-056 讨论 串口/RTT/SWO 日志接线 的 中断向量与优先级表，3 任务、tick 100 Hz、看门狗 200 ms（喂狗周期 50 ms）、休眠 12.0 µA、唤醒 120 µs、栈水位 96 words，超出边界需按新条件重算。

## 知识点 1：中断向量与优先级表落点：串口/RTT/SWO 日志接线判定口径

R06-RF-03-056 把 串口/RTT/SWO 日志接线 的 中断向量与优先级表 拆成时钟、WDI 电平、RST_CAUSE_REG 状态与 RTC_Wakeup_IRQ 计数四层，任一层不吻合即判失败。R06-RF-03-056 将 串口/RTT/SWO 日志接线 的 中断向量与优先级表 视为实时性问题：任何超时、抖动或阻塞都要落到 PWR_CFG_REG 与 RTC_Wakeup_IRQ 的具体证据。

- 记录号：R06-RF-03-056；对象：串口/RTT/SWO 日志接线（RF-03 / RTOS 任务/低功耗/看门狗）。
- 关键约束：UART TX/RX 交叉共地 115200、SWO PB3 2 MHz、J-Link RTT 通道 0。
- 目标模式：清单；主参考：通用 RTOS 硬件/板级与实时设计。
- 核心判据：WDI 波形、RST_CAUSE_REG 读回与 看门狗 200 ms、休眠 12.0 µA、唤醒 120 µs、平均电流 12.0 µA 同时成立（R06-RF-03-056）。

- R06-RF-03-056 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 串口/RTT/SWO 日志接线（RF-03）：UART TX/RX 交叉共地 115200、SWO PB3 2 MHz、J-Link RTT 通道 0 |
| F2 关键条件 | 3 任务、tick 100 Hz、看门狗 200 ms（喂狗周期 50 ms）、休眠 12.0 µA、唤醒 120 µs、栈水位 96 words |
| F3 寄存器/配置 | RST_CAUSE_REG 与 PWR_CFG_REG；接口调用 enter_stop_mode / wdt_feed |
| F4 引脚/通道 | WDI；中断/事件 RTC_Wakeup_IRQ |
| F5 异常与边界 | WDT_RESET；PWR_CFG_ERR |
| F6 公式/判据 | 看门狗余量=200−50=150 ms；唤醒到任务=120+2.4=122.4 µs；CR2032 220 mAh 续航≈764 天@12.0 µA；栈余 384 B |
| F7 工具链/平台 | 通用 RTOS 硬件/板级与实时设计；板级调试 + 示波器/逻辑分析仪 + 手册复核；记录号 R06-RF-03-056 |
| F8 资料与版本 | 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyc；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：从RST_CAUSE_REG看串口/RTT/SWO 日志接线的中断向量与优先级表

从手册视角，串口/RTT/SWO 日志接线 的 中断向量与优先级表 对应 RST_CAUSE_REG、PWR_CFG_REG 与 RTC_Wakeup_IRQ 三组资源，R06-RF-03-056 逐项核对位域与复位值。从误差预算看，R06-RF-03-056 将 串口/RTT/SWO 日志接线 的 中断向量与优先级表 分为时钟误差、调度抖动、中断延迟与测量误差并分别给容差。

- 平台事实（R06-RF-03-056）：看门狗超时 500 ms，独立监控任务 100 ms 喂狗并校验心跳位图 0x1F，复位后读复位源寄存器留档。
- 对象与接口（R06-RF-03-056）：串口/RTT/SWO 日志接线 须同时核对 WDI、RST_CAUSE_REG 与 PWR_CFG_REG 的读回条件。
- 公式展开（R06-RF-03-056）：看门狗余量=200−50=150 ms；唤醒到任务=120+2.4=122.4 µs；CR2032 220 mAh 续航≈764 天@12.0 µA；栈余 384 B。

- R06-RF-03-056 的公式口径按 看门狗 200 ms、休眠 12.0 µA、唤醒 120 µs、tick 100 Hz 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-RF-03-056 的平台参数速查（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 平台参数速查（R06-RF-03-056） | 通用 RTOS 硬件/板级与实时设计 · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | PWR_CFG_REG、WDT_CFG_REG、WAKEUP_CFG_REG、RST_CAUSE_REG |
| 接口调用 | enter_stop_mode、wdt_feed、wakeup_source_enable、read_reset_cause |
| 引脚/通道 | WDI、WAKE_PIN、CURRENT_TP |
| 中断/事件 | WDT_IRQ、RTC_Wakeup_IRQ、EXTI_IRQ |
| 错误/边界 | WDT_RESET、WAKEUP_FAIL、PWR_CFG_ERR |
| 平台事实 | 低功耗 Stop 模式典型 1.1 µA，tickless 空闲进入前关闭外设时钟，唤醒后补偿 1 tick 误差 ±2 µs。；看门狗超时 500 ms，独立监控任务 100 ms 喂狗并校验心跳位图 0x1F，复位后读复位源寄存器留档。 |
| 关键数值 | 3.3 V、48 MHz、tick 100 Hz（10000 µs）、优先级 3/7、栈 192 words（768 B）、堆 12 KB、tick 周期 10 ms、周期 1 ms、WCET 180 µs、抖动 5.0 µs、ISR 2.4 µs、切换 5.6 µs、互斥 6.5 ms、临界区 3.5 µs、队列 64×16 B、负载 36 %、看门狗 200 ms、休眠 12.0 µA、唤醒 120 µs、续航天数 764 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 64 KB、RAM 64 KB、主频 48 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±10 ppm、容差 ±2% |

- R06-RF-03-056 的核对基线（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 基线项（R06-RF-03-056） | 规格/条件 |
| --- | --- |
| 时钟/tick | 48 MHz 主频，tick 100 Hz（10000 µs），晶振 ±10 ppm |
| 任务与优先级 | 3 任务，优先级 3/7，栈 192 words，水位 96 words |
| 同步/通信 | 队列 64×16 B（1024 B），互斥持有 6.5 ms，临界区 3.5 µs |
| 实时性指标 | ISR 2.4 µs，切换 5.6 µs，抖动 ±5.0 µs，WCET 180 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 25 mA，休眠 12.0 µA，唤醒 120 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 64 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 72 h |

## 知识点 3：对照与取舍：串口/RTT/SWO 日志接线的中断向量与优先级表

版本对照提醒（R06-RF-03-056）：串口/RTT/SWO 日志接线 涉及的 SDK/RTOS 文档在 2026-12-17 已核对，但勘误表仍可能改变默认值与时序。从 清单 角度看，R06-RF-03-056 认为 串口/RTT/SWO 日志接线 的 中断向量与优先级表 应保留裸机回退路径，便于定位 RTOS 配置问题。

- R06-RF-03-056 的跨平台与替代方案对照：

| 对照维度（R06-RF-03-056） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用 RTOS 硬件/板级与实时设计 + enter_stop_mode + WDI | 板级调试 + 示波器/逻辑分析仪 + 手册复核 验证 看门狗 200 ms、休眠 12.0 µA、唤醒 120 µs、平均电流 12.0 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | RST_CAUSE_REG、RTC_Wakeup_IRQ 与 wdt_feed 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-RF-03-056 所引 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 200 ms、休眠 12.0 µA、唤醒 120 µs、tick 100 Hz 回归 enter_stop_mode 与 WDT_RESET。

- 兼容提醒（R06-RF-03-056）：核对 WDI 复用、RST_CAUSE_REG/PWR_CFG_REG 位域与 RTC_Wakeup_IRQ 语义，升级后按同一组用例重跑。

## 知识点 4：可复现步骤：串口/RTT/SWO 日志接线的中断向量与优先级表

在 R06-RF-03-056 的复现实验中，先断开负载只留 WDI 与参考地，确认 RST_CAUSE_REG 复位值后再接入外设或任务负载。执行 串口/RTT/SWO 日志接线 的 中断向量与优先级表 时，R06-RF-03-056 要求每条命令保留可回放日志，至少含时间戳、设定值与读数。

- 可复现步骤（R06-RF-03-056）：
1. 确认 通用 RTOS 硬件/板级与实时设计 工具链（板级调试 + 示波器/逻辑分析仪 + 手册复核）版本与目标型号，记录 R06-RF-03-056 的 RF-03 基线与 2026-12-17 资料版本。
2. 核对 WDI 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 RST_CAUSE_REG、PWR_CFG_REG，调用 enter_stop_mode 并立即读回。
4. 以 看门狗 200 ms、休眠 12.0 µA、唤醒 120 µs、tick 100 Hz 条件触发测试，保存 WDI 波形或日志与 wdt_feed 输出，按 R06-RF-03-056 记录 看门狗 200 ms、休眠 12.0 µA、唤醒 120 µs、平均电流 12.0 µA。
5. 注入 WDT_RESET 对应异常，确认 RTC_Wakeup_IRQ 计数、恢复动作与恢复时间符合本页故障树（R06-RF-03-056）。

- 主代码示例（R06-RF-03-056，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-RF-03-056 | 串口/RTT/SWO 日志接线 | 中断向量与优先级表 | 看门狗 200 ms、休眠 12.0 µA、唤醒 120 µs、tick 100 Hz */
/* 平台：通用 RTOS 硬件/板级与实时设计；工具链：板级调试 + 示波器/逻辑分析仪 + 手册复核 */
#include <stdint.h>
#define R06_TICK_HZ      100
#define R06_STACK_WORDS  192
#define R06_PRIO_USER    3
#define R06_PERIOD_MS    1
#define R06_WDT_MS       200

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：RST_CAUSE_REG / PWR_CFG_REG 复位值，参考 3.3 V */
    /* 2) 引脚与中断：WDI，事件源 RTC_Wakeup_IRQ */
    /* 3) 平台入口：enter_stop_mode */
enter_stop_mode;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：wdt_feed；错误 WDT_RESET 记录到 PWR_CFG_REG */
    wdt_feed;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=100 Hz (10000 us), prio=3/7, stack=192 words (768 B) */
    /* 条件：看门狗 200 ms、休眠 12.0 µA、唤醒 120 µs、tick 100 Hz；队列 64 x 16 B，临界区 3.5 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* WDT_RESET / PWR_CFG_ERR */
    }
    return 0;
}
/* platform=hwgen cid=R06-RF-03-056 reg=RST_CAUSE_REG pin=WDI irq=RTC_Wakeup_IRQ */
/* 低功耗：看门狗 200 ms，休眠 12.0 uA，唤醒 120 us */
```

- 配套台架/跟踪检查命令（R06-RF-03-056，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-RF-03-056 台架/跟踪检查：串口/RTT/SWO 日志接线 / 中断向量与优先级表
# 期望：看门狗 200 ms、休眠 12.0 µA、唤醒 120 µs、tick 100 Hz；RST_CAUSE_REG 读回与写入一致，WDI 波形/电平正常
# 若失败：先查 PWR_CFG_REG 状态位、WDT_RESET 与 PWR_CFG_ERR，再记录 3 任务、tick 100 Hz、看门狗 200 ms（喂狗周期 50 ms）、休眠 12.0 µA、唤醒 120 µs、栈水位 96 words
echo "case=R06-RF-03-056 batch=RF-03 topic=rtos pin=WDI irq=RTC_Wakeup_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 手册复核"
```


> 案例 R06-RF-03-056：清单 验证中 串口/RTT/SWO 日志接线 触发“WDT_RESET”；现场先量 3.3 V 与 WDI，再用 板级调试 + 示波器/逻辑分析仪 + 手册复核 观察 RTC_Wakeup_IRQ 与日志，读回 RST_CAUSE_REG 发现配置位未生效，修正后恢复 看门狗 200 ms、休眠 12.0 µA、唤醒 120 µs、tick 100 Hz。

## 知识点 5：串口/RTT/SWO 日志接线的中断向量与优先级表实测与复核（R06-RF-03-056）

为了让第二个人复现 R06-RF-03-056，每次调整只改一个变量，并保存调整前后 WDI 波形、RST_CAUSE_REG 读回与日志。检查 串口/RTT/SWO 日志接线 的 中断向量与优先级表 时，R06-RF-03-056 用电流探头或源表测峰值与平均电流，偏差超过 5% 查零点与采样率。

- R06-RF-03-056 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-RF-03-056） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 200 ms / 喂狗 50 ms | 余量 150 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 12.0 µA | 平均 12.0 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 120 µs | 到任务 122.4 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈764 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | WDT_RESET | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-RF-03-056 的数值口径为 calculated，在 看门狗 200 ms、休眠 12.0 µA、唤醒 120 µs、tick 100 Hz 条件下用 板级调试 + 示波器/逻辑分析仪 + 手册复核 复核；超差时按故障树核对 WDI 与 PWR_CFG_REG。

## 知识点 6：串口/RTT/SWO 日志接线的清单证据链与复盘（R06-RF-03-056）

对 串口/RTT/SWO 日志接线 的 中断向量与优先级表 做复盘，R06-RF-03-056 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。交付 串口/RTT/SWO 日志接线 的 中断向量与优先级表 之前，R06-RF-03-056 要求两件事可复现：重复上电结果一致，换人按清单操作也能得到相同数据。

- R06-RF-03-056 交付前逐项勾选：
- [ ] 确认 串口/RTT/SWO 日志接线 型号/修订版、通用 RTOS 硬件/板级与实时设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 手册复核）与记录号 R06-RF-03-056 已归档。
- [ ] 核对 R06-RF-03-056 的 WDI 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 RST_CAUSE_REG 与 PWR_CFG_REG，确认 enter_stop_mode 调用成功且无 WDT_RESET。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-RF-03-056 的 看门狗 200 ms、休眠 12.0 µA、唤醒 120 µs、tick 100 Hz 与 看门狗 200 ms、休眠 12.0 µA、唤醒 120 µs、平均电流 12.0 µA。
- [ ] 完成 清单 边界测试：3.3 V 拉偏、负载 36% 与异常注入、PWR_CFG_ERR 注入。
- [ ] 保存 R06-RF-03-056 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-RF-03-056 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-RF-03-056）：各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；寄存器、引脚、RTOS 参数均为面向 串口/RTT/SWO 日志接线 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：串口/RTT/SWO 日志接线常见失败模式与PWR_CFG_ERR

排查 串口/RTT/SWO 日志接线 的 中断向量与优先级表 死锁时，R06-RF-03-056 记录任务等待链与持锁任务，并检查超时返回值 PWR_CFG_ERR。若 串口/RTT/SWO 日志接线 的 中断向量与优先级表 只在高负载失败，R06-RF-03-056 对比空载与满载下的 RST_CAUSE_REG 读回、看门狗 200 ms、休眠 12.0 µA、唤醒 120 µs、平均电流 12.0 µA 与日志差异。

- R06-RF-03-056 的故障与错误索引：

| 症状/错误线索（R06-RF-03-056） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | WDI 复用、时钟未起、RST_CAUSE_REG 未使能 | 读回 RST_CAUSE_REG 与 PWR_CFG_REG，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| WDT_RESET | 优先级/栈/超时配置或远端错误 | 查 RTC_Wakeup_IRQ 计数、WDI 波形与 enter_stop_mode 返回值 | 修正配置、栈大小或超时 |
| PWR_CFG_ERR | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 200 ms、休眠 12.0 µA、唤醒 120 µs、tick 100 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 200 ms、休眠 12.0 µA、唤醒 120 µs、平均电流 12.0 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-RF-03-056 的边界测试覆盖 看门狗 200 ms、休眠 12.0 µA、唤醒 120 µs、tick 100 Hz 与 WDT_RESET / PWR_CFG_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R06-RF-03-056）：3.3 V ±10%、25°C 至高温、负载 36% 与脉冲过载、异常 WDT_RESET 与 PWR_CFG_ERR；修复前后写回复盘表。

## 交叉链接（R06-RF-03-056）

> 以下链接把 R06-RF-03-056 中的 串口/RTT/SWO 日志接线 与 中断向量与优先级表 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ESP32-S3-DevKitC-1 双核与中断分配：晶振频偏与时钟抖动（缓存）](/docs/hardware/r06-hw01-rtos-board-intro/085-isr-priority-01-09-xtal-jitter-budget)（硬件开发 · HW-01）
- [深化：状态机与任务划分：事件组与任务通知（验收）](/docs/software/r06-sw-06-deepen/r06-deepen-sw-06-002)（软件编程 · SW-06）
- [多核 SMP 路线：中断延迟测量实验（双核）](/docs/course/r06-cr04-embedded-rtos-route/077-scheduling-05-12-irq-latency-lab)（课程路线 · CR-04）
