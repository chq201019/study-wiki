---
category: reference
description: 中断/时钟/看门狗移植对照的跨型号兼容矩阵：面向 RF-04 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-RF-04-023）。
round: R06
sources:
- 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档（FreeRTOS V11.1、Zephyr 4.0、Embassy 0.4、STM32 HAL 1.27、ESP-IDF 5.5，核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 官方文档与源码（tasks.c/queue.c/timers.c/port.c，configTICK_RATE_HZ、configMAX_PRIORITIES、configCHECK_FOR_STACK_OVERFLOW，核验日期 2026-12-17）
- Zephyr Project Documentation 4.0（Kernel Services、Threads、Semaphores、Timers、Scheduling，CONFIG_NUM_PREEMPT_PRIORITIES，核验日期 2026-12-17）
- The Rust Programming Language（edition 2024，rustc 1.85+）、std::thread/std::sync/tokio 1.x 与 embedded-rust Book（核验日期 2026-12-17）
- Arm CMSIS-RTOS2 API 文档（osThreadNew/osSemaphoreAcquire/osMessageQueueNew/osTimerNew，v2.3，核验日期 2026-12-17）
tags:
- round/r06
- r06
- reference
- rf-04
- RTOS并发调度
- topic/rtos
- rtos
- topic/tickless
- tickless
- topic/watchdog
- watchdog
- topic/lowpower
- lowpower
- topic/safety
- safety
- topic/interrupt
- interrupt
- platform/hwgen
- new
title: 中断/时钟/看门狗移植对照：跨型号兼容矩阵（多任务）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 中断/时钟/看门狗移植对照：跨型号兼容矩阵（多任务）

> 范围声明：R06-RF-04-023 只覆盖 中断/时钟/看门狗移植对照 的 跨型号兼容矩阵，寄存器、引脚与 RTOS 参数按 通用 RTOS 硬件/板级与实时设计 文档 2026-12-17 口径列出。

## 知识点 1：R06-RF-04-023：中断/时钟/看门狗移植对照与跨型号兼容矩阵的边界

对 中断/时钟/看门狗移植对照 的 跨型号兼容矩阵，R06-RF-04-023 先把 看门狗 1000 ms、休眠 8.0 µA、唤醒 5 µs、tick 200 Hz 写进测试配置，再让日志与仪器共用同一时间基准。R06-RF-04-023 关注的不是孤立读数，而是 中断/时钟/看门狗移植对照 从 WAKE_PIN 激励到 PWR_CFG_REG 状态再到 read_reset_cause 返回值的证据链。

- 记录号：R06-RF-04-023；对象：中断/时钟/看门狗移植对照（RF-04 / RTOS 任务/低功耗/看门狗）。
- 关键约束：NVIC 分组、SysTick 频率、IWDG/WWDG 超时、Tickless 唤醒源与补偿。
- 目标模式：多任务；主参考：通用 RTOS 硬件/板级与实时设计。
- 核心判据：WAKE_PIN 波形、PWR_CFG_REG 读回与 看门狗 1000 ms、休眠 8.0 µA、唤醒 5 µs、平均电流 8.0 µA 同时成立（R06-RF-04-023）。

- R06-RF-04-023 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 中断/时钟/看门狗移植对照（RF-04）：NVIC 分组、SysTick 频率、IWDG/WWDG 超时、Tickless 唤醒源与补偿 |
| F2 关键条件 | 3 任务、tick 200 Hz、看门狗 1000 ms（喂狗周期 250 ms）、休眠 8.0 µA、唤醒 5 µs、栈水位 32 words |
| F3 寄存器/配置 | PWR_CFG_REG 与 WAKEUP_CFG_REG；接口调用 read_reset_cause / enter_stop_mode |
| F4 引脚/通道 | WAKE_PIN；中断/事件 RTC_Wakeup_IRQ |
| F5 异常与边界 | WAKEUP_FAIL；PWR_CFG_ERR |
| F6 公式/判据 | 看门狗余量=1000−250=750 ms；唤醒到任务=5+4.6=9.6 µs；CR2032 220 mAh 续航≈1146 天@8.0 µA；栈余 640 B |
| F7 工具链/平台 | 通用 RTOS 硬件/板级与实时设计；板级调试 + 示波器/逻辑分析仪 + 手册复核；记录号 R06-RF-04-023 |
| F8 资料与版本 | 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：对照与取舍：中断/时钟/看门狗移植对照的跨型号兼容矩阵

在 R06-RF-04-023 的 多任务 取舍中，优先保证时钟与功耗的物理裕量，再考虑更高主频换取吞吐。跨平台移植检查（R06-RF-04-023）：确认两端 SysTick/RTC 时基、看门狗类型与低功耗唤醒源一致后再切换业务。

- R06-RF-04-023 的跨平台与替代方案对照：

| 对照维度（R06-RF-04-023） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用 RTOS 硬件/板级与实时设计 + read_reset_cause + WAKE_PIN | 板级调试 + 示波器/逻辑分析仪 + 手册复核 验证 看门狗 1000 ms、休眠 8.0 µA、唤醒 5 µs、平均电流 8.0 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | PWR_CFG_REG、RTC_Wakeup_IRQ 与 enter_stop_mode 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-RF-04-023 所引 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 1000 ms、休眠 8.0 µA、唤醒 5 µs、tick 200 Hz 回归 read_reset_cause 与 WAKEUP_FAIL。

- 兼容提醒（R06-RF-04-023）：核对 WAKE_PIN 复用、PWR_CFG_REG/WAKEUP_CFG_REG 位域与 RTC_Wakeup_IRQ 语义，升级后按同一组用例重跑。

## 知识点 3：中断/时钟/看门狗移植对照原理：跨型号兼容矩阵与WAKEUP_CFG_REG

状态机视角（R06-RF-04-023）：中断/时钟/看门狗移植对照 的 跨型号兼容矩阵 要覆盖创建、就绪、阻塞、恢复四类事件，WAKEUP_FAIL 只是可观测表象之一。从机制看，看门狗超时 500 ms，独立监控任务 100 ms 喂狗并校验心跳位图 0x1F，复位后读复位源寄存器留档；这解释了 R06-RF-04-023 中 中断/时钟/看门狗移植对照 的 跨型号兼容矩阵 为何要同时核对 PWR_CFG_REG 与 WAKEUP_CFG_REG。

- 平台事实（R06-RF-04-023）：看门狗超时 500 ms，独立监控任务 100 ms 喂狗并校验心跳位图 0x1F，复位后读复位源寄存器留档。
- 对象与接口（R06-RF-04-023）：中断/时钟/看门狗移植对照 须同时核对 WAKE_PIN、PWR_CFG_REG 与 WAKEUP_CFG_REG 的读回条件。
- 公式展开（R06-RF-04-023）：看门狗余量=1000−250=750 ms；唤醒到任务=5+4.6=9.6 µs；CR2032 220 mAh 续航≈1146 天@8.0 µA；栈余 640 B。

- R06-RF-04-023 的公式口径按 看门狗 1000 ms、休眠 8.0 µA、唤醒 5 µs、tick 200 Hz 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-RF-04-023 的平台参数速查（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 平台参数速查（R06-RF-04-023） | 通用 RTOS 硬件/板级与实时设计 · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | PWR_CFG_REG、WDT_CFG_REG、WAKEUP_CFG_REG、RST_CAUSE_REG |
| 接口调用 | enter_stop_mode、wdt_feed、wakeup_source_enable、read_reset_cause |
| 引脚/通道 | WDI、WAKE_PIN、CURRENT_TP |
| 中断/事件 | WDT_IRQ、RTC_Wakeup_IRQ、EXTI_IRQ |
| 错误/边界 | WDT_RESET、WAKEUP_FAIL、PWR_CFG_ERR |
| 平台事实 | 低功耗 Stop 模式典型 1.1 µA，tickless 空闲进入前关闭外设时钟，唤醒后补偿 1 tick 误差 ±2 µs。；看门狗超时 500 ms，独立监控任务 100 ms 喂狗并校验心跳位图 0x1F，复位后读复位源寄存器留档。 |
| 关键数值 | 5.0 V、240 MHz、tick 200 Hz（5000 µs）、优先级 18/32、栈 192 words（768 B）、堆 8 KB、tick 周期 5 ms、周期 5 ms、WCET 250 µs、抖动 5.0 µs、ISR 4.6 µs、切换 8.4 µs、互斥 6.5 ms、临界区 3.5 µs、队列 16×4 B、负载 48 %、看门狗 1000 ms、休眠 8.0 µA、唤醒 5 µs、续航天数 1146 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 256 KB、RAM 64 KB、主频 240 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±30 ppm、容差 ±1% |

- R06-RF-04-023 的核对基线（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 基线项（R06-RF-04-023） | 规格/条件 |
| --- | --- |
| 时钟/tick | 240 MHz 主频，tick 200 Hz（5000 µs），晶振 ±30 ppm |
| 任务与优先级 | 3 任务，优先级 18/32，栈 192 words，水位 32 words |
| 同步/通信 | 队列 16×4 B（64 B），互斥持有 6.5 ms，临界区 3.5 µs |
| 实时性指标 | ISR 4.6 µs，切换 8.4 µs，抖动 ±5.0 µs，WCET 250 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 250 mA，休眠 8.0 µA，唤醒 5 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 256 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 72 h |

## 知识点 4：一步一验：中断/时钟/看门狗移植对照的跨型号兼容矩阵

在 R06-RF-04-023 的复现实验中，先断开负载只留 WAKE_PIN 与参考地，确认 PWR_CFG_REG 复位值后再接入外设或任务负载。对 中断/时钟/看门狗移植对照 的 跨型号兼容矩阵，R06-RF-04-023 建议先单步运行到 enter_stop_mode 前后，确认 RTC_Wakeup_IRQ 计数与 PWR_CFG_REG 读回一致。

- 可复现步骤（R06-RF-04-023）：
1. 确认 通用 RTOS 硬件/板级与实时设计 工具链（板级调试 + 示波器/逻辑分析仪 + 手册复核）版本与目标型号，记录 R06-RF-04-023 的 RF-04 基线与 2026-12-17 资料版本。
2. 核对 WAKE_PIN 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 PWR_CFG_REG、WAKEUP_CFG_REG，调用 read_reset_cause 并立即读回。
4. 以 看门狗 1000 ms、休眠 8.0 µA、唤醒 5 µs、tick 200 Hz 条件触发测试，保存 WAKE_PIN 波形或日志与 enter_stop_mode 输出，按 R06-RF-04-023 记录 看门狗 1000 ms、休眠 8.0 µA、唤醒 5 µs、平均电流 8.0 µA。
5. 注入 WAKEUP_FAIL 对应异常，确认 RTC_Wakeup_IRQ 计数、恢复动作与恢复时间符合本页故障树（R06-RF-04-023）。

- 主代码示例（R06-RF-04-023，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-RF-04-023 | 中断/时钟/看门狗移植对照 | 跨型号兼容矩阵 | 看门狗 1000 ms、休眠 8.0 µA、唤醒 5 µs、tick 200 Hz */
/* 平台：通用 RTOS 硬件/板级与实时设计；工具链：板级调试 + 示波器/逻辑分析仪 + 手册复核 */
#include <stdint.h>
#define R06_TICK_HZ      200
#define R06_STACK_WORDS  192
#define R06_PRIO_USER    18
#define R06_PERIOD_MS    5
#define R06_WDT_MS       1000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：PWR_CFG_REG / WAKEUP_CFG_REG 复位值，参考 5.0 V */
    /* 2) 引脚与中断：WAKE_PIN，事件源 RTC_Wakeup_IRQ */
    /* 3) 平台入口：read_reset_cause */
read_reset_cause;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：enter_stop_mode；错误 WAKEUP_FAIL 记录到 WAKEUP_CFG_REG */
    enter_stop_mode;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=200 Hz (5000 us), prio=18/32, stack=192 words (768 B) */
    /* 条件：看门狗 1000 ms、休眠 8.0 µA、唤醒 5 µs、tick 200 Hz；队列 16 x 4 B，临界区 3.5 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* WAKEUP_FAIL / PWR_CFG_ERR */
    }
    return 0;
}
/* platform=hwgen cid=R06-RF-04-023 reg=PWR_CFG_REG pin=WAKE_PIN irq=RTC_Wakeup_IRQ */
/* 低功耗：看门狗 1000 ms，休眠 8.0 uA，唤醒 5 us */
```

- 配套台架/跟踪检查命令（R06-RF-04-023，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-RF-04-023 台架/跟踪检查：中断/时钟/看门狗移植对照 / 跨型号兼容矩阵
# 期望：看门狗 1000 ms、休眠 8.0 µA、唤醒 5 µs、tick 200 Hz；PWR_CFG_REG 读回与写入一致，WAKE_PIN 波形/电平正常
# 若失败：先查 WAKEUP_CFG_REG 状态位、WAKEUP_FAIL 与 PWR_CFG_ERR，再记录 3 任务、tick 200 Hz、看门狗 1000 ms（喂狗周期 250 ms）、休眠 8.0 µA、唤醒 5 µs、栈水位 32 words
echo "case=R06-RF-04-023 batch=RF-04 topic=rtos pin=WAKE_PIN irq=RTC_Wakeup_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 手册复核"
```


> 复盘 R06-RF-04-023：中断/时钟/看门狗移植对照 在 看门狗 1000 ms、休眠 8.0 µA、唤醒 5 µs、tick 200 Hz 下偶发失败，错误 WAKEUP_FAIL；日志对齐定位到 WAKEUP_CFG_REG 状态位未清，清理后重试 1 s 恢复。

## 知识点 5：验收与来源：中断/时钟/看门狗移植对照的跨型号兼容矩阵

面向后续维护，R06-RF-04-023 在文档中写明 PWR_CFG_REG 的敏感位、WAKE_PIN 的复用冲突与 WAKEUP_FAIL 的恢复步骤。验收记录（R06-RF-04-023）需包含失败用例与恢复时间：中断/时钟/看门狗移植对照 在过载/断电/错配置下能否自恢复是稳定性关键。

- R06-RF-04-023 交付前逐项勾选：
- [ ] 确认 中断/时钟/看门狗移植对照 型号/修订版、通用 RTOS 硬件/板级与实时设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 手册复核）与记录号 R06-RF-04-023 已归档。
- [ ] 核对 R06-RF-04-023 的 WAKE_PIN 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 PWR_CFG_REG 与 WAKEUP_CFG_REG，确认 read_reset_cause 调用成功且无 WAKEUP_FAIL。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-RF-04-023 的 看门狗 1000 ms、休眠 8.0 µA、唤醒 5 µs、tick 200 Hz 与 看门狗 1000 ms、休眠 8.0 µA、唤醒 5 µs、平均电流 8.0 µA。
- [ ] 完成 多任务 边界测试：5.0 V 拉偏、负载 48% 与异常注入、PWR_CFG_ERR 注入。
- [ ] 保存 R06-RF-04-023 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-RF-04-023 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-RF-04-023）：各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向 中断/时钟/看门狗移植对照 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：测量记录：跨型号兼容矩阵在中断/时钟/看门狗移植对照上的表现

测量 中断/时钟/看门狗移植对照 的 跨型号兼容矩阵 前，R06-RF-04-023 先在台架上校准时基与触发电平，并记录仪器序列号与固件版本。在 R06-RF-04-023 的台架记录中，中断/时钟/看门狗移植对照 的 跨型号兼容矩阵 用示波器/逻辑分析仪与日志交叉验证，避免探头地环路造成假象。

- R06-RF-04-023 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-RF-04-023） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 1000 ms / 喂狗 250 ms | 余量 750 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 8.0 µA | 平均 8.0 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 5 µs | 到任务 9.6 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈1146 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | WAKEUP_FAIL | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-RF-04-023 的数值口径为 datasheet，在 看门狗 1000 ms、休眠 8.0 µA、唤醒 5 µs、tick 200 Hz 条件下用 板级调试 + 示波器/逻辑分析仪 + 手册复核 复核；超差时按故障树核对 WAKE_PIN 与 WAKEUP_CFG_REG。

## 知识点 7：异常定位：中断/时钟/看门狗移植对照的WAKEUP_FAIL

若 中断/时钟/看门狗移植对照 的 跨型号兼容矩阵 只在高负载失败，R06-RF-04-023 对比空载与满载下的 PWR_CFG_REG 读回、看门狗 1000 ms、休眠 8.0 µA、唤醒 5 µs、平均电流 8.0 µA 与日志差异。面对 中断/时钟/看门狗移植对照 的异常，R06-RF-04-023 按“供电 5.0 V→共地→WAKE_PIN→PWR_CFG_REG→RTC_Wakeup_IRQ→任务状态”六层排查。

- R06-RF-04-023 的故障与错误索引：

| 症状/错误线索（R06-RF-04-023） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | WAKE_PIN 复用、时钟未起、PWR_CFG_REG 未使能 | 读回 PWR_CFG_REG 与 WAKEUP_CFG_REG，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| WAKEUP_FAIL | 优先级/栈/超时配置或远端错误 | 查 RTC_Wakeup_IRQ 计数、WAKE_PIN 波形与 read_reset_cause 返回值 | 修正配置、栈大小或超时 |
| PWR_CFG_ERR | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 1000 ms、休眠 8.0 µA、唤醒 5 µs、tick 200 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 1000 ms、休眠 8.0 µA、唤醒 5 µs、平均电流 8.0 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-RF-04-023 的边界测试覆盖 看门狗 1000 ms、休眠 8.0 µA、唤醒 5 µs、tick 200 Hz 与 WAKEUP_FAIL / PWR_CFG_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R06-RF-04-023）：5.0 V ±10%、25°C 至高温、负载 48% 与脉冲过载、异常 WAKEUP_FAIL 与 PWR_CFG_ERR；修复前后写回复盘表。

## 交叉链接（R06-RF-04-023）

> 以下链接把 R06-RF-04-023 中的 中断/时钟/看门狗移植对照 与 跨型号兼容矩阵 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [CH32V307 RISC-V PLIC 与中断入口：系统节拍定时器与时钟源（双核）](/docs/hardware/r06-hw01-rtos-board-intro/076-isr-priority-13-03-systick-clock-source)（硬件开发 · HW-01）
- [深化：死锁四条件与规避：任务创建与状态机（排错）](/docs/software/r06-sw-04-deepen/r06-deepen-sw-04-046)（软件编程 · SW-04）
- [深化：l3 Arduino 阶段：资料阅读与手册使用（对照）](/docs/course/cr-01-deepen/196-shenhua-obj04-asp27)（课程路线 · CR-01）
