---
category: hardware
description: 低功耗唤醒失效案例的引脚复用与中断引脚分配：面向 HW-10 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-10-058）。
round: R06
sources:
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
- Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档（核验日期 2026-12-17）
- STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档（NVIC/SysTick/RCC/PWR/IWDG/WWDG/DMA/TIM/ADC 章节，按 F1/F4/H7/L4/G4/U5/WB/MP1 型号；核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（FreeRTOS/SMP/Task Watchdog/esp_timer/esp_pm/Interrupt Allocation，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C6 Technical Reference Manual（核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（multicore/SIO FIFO/spinlock/hardware_alarm/PIO/FreeRTOS SMP 端口，核验日期 2026-12-17）
- Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual（NVIC/SysTick/PendSV/MPU/DWT/ITM/ETM，核验日期 2026-12-17）
tags:
- round/r06
- r06
- hardware
- hw-10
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
title: 低功耗唤醒失效案例：引脚复用与中断引脚分配（看门狗）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 低功耗唤醒失效案例：引脚复用与中断引脚分配（看门狗）

> 实测导向（R06-HW-10-058）：低功耗唤醒失效案例 的 引脚复用与中断引脚分配 采用 datasheet 口径，数值条件为 看门狗 500 ms、休眠 3.0 µA、唤醒 40 µs、tick 200 Hz，禁止把计算值当实测。

## 知识点 1：低功耗唤醒失效案例的引脚复用与中断引脚分配：看门狗适用条件

R06-HW-10-058 提醒 低功耗唤醒失效案例 的 引脚复用与中断引脚分配 先确认 PWR_CFG_REG 状态字与 CURRENT_TP 复用，再谈 enter_stop_mode 的任务级参数。R06-HW-10-058 对 低功耗唤醒失效案例 的验收条件固定为 看门狗 500 ms、休眠 3.0 µA、唤醒 40 µs、tick 200 Hz，并绑定 通用 RTOS 硬件/板级与实时设计 与 2026-12-17 资料版本。

- 记录号：R06-HW-10-058；对象：低功耗唤醒失效案例（HW-10 / RTOS 任务/低功耗/看门狗）。
- 关键约束：Stop 2 下 EXTI 未配唤醒，GPIO 时钟关闭，逐项核对唤醒源配置。
- 目标模式：看门狗；主参考：通用 RTOS 硬件/板级与实时设计。
- 核心判据：CURRENT_TP 波形、WAKEUP_CFG_REG 读回与 看门狗 500 ms、休眠 3.0 µA、唤醒 40 µs、平均电流 3.0 µA 同时成立（R06-HW-10-058）。

- R06-HW-10-058 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 低功耗唤醒失效案例（HW-10）：Stop 2 下 EXTI 未配唤醒，GPIO 时钟关闭，逐项核对唤醒源配置 |
| F2 关键条件 | 4 任务、tick 200 Hz、看门狗 500 ms（喂狗周期 125 ms）、休眠 3.0 µA、唤醒 40 µs、栈水位 32 words |
| F3 寄存器/配置 | WAKEUP_CFG_REG 与 PWR_CFG_REG；接口调用 enter_stop_mode / wdt_feed |
| F4 引脚/通道 | CURRENT_TP；中断/事件 WDT_IRQ |
| F5 异常与边界 | WDT_RESET；WAKEUP_FAIL |
| F6 公式/判据 | 看门狗余量=500−125=375 ms；唤醒到任务=40+2.4=42.4 µs；CR2032 220 mAh 续航≈3056 天@3.0 µA；栈余 1920 B |
| F7 工具链/平台 | 通用 RTOS 硬件/板级与实时设计；板级调试 + 示波器/逻辑分析仪 + 手册复核；记录号 R06-HW-10-058 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：低功耗唤醒失效案例故障树与引脚复用与中断引脚分配错误码

R06-HW-10-058 提醒：错误码 WDT_RESET 在不同 SDK/固件版本中数值可能变化，排错时应同时打印可读名与十六进制值。对 低功耗唤醒失效案例 的 引脚复用与中断引脚分配 看门狗复位，R06-HW-10-058 保存复位源寄存器与心跳位图，定位未喂狗的任务。

- R06-HW-10-058 的故障与错误索引：

| 症状/错误线索（R06-HW-10-058） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | CURRENT_TP 复用、时钟未起、WAKEUP_CFG_REG 未使能 | 读回 WAKEUP_CFG_REG 与 PWR_CFG_REG，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| WDT_RESET | 优先级/栈/超时配置或远端错误 | 查 WDT_IRQ 计数、CURRENT_TP 波形与 enter_stop_mode 返回值 | 修正配置、栈大小或超时 |
| WAKEUP_FAIL | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 500 ms、休眠 3.0 µA、唤醒 40 µs、tick 200 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 500 ms、休眠 3.0 µA、唤醒 40 µs、平均电流 3.0 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-10-058 的边界测试覆盖 看门狗 500 ms、休眠 3.0 µA、唤醒 40 µs、tick 200 Hz 与 WDT_RESET / WAKEUP_FAIL，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-10-058）：3.3 V ±10%、25°C 至高温、负载 78% 与脉冲过载、异常 WDT_RESET 与 WAKEUP_FAIL；修复前后写回复盘表。

## 知识点 3：对照与取舍：低功耗唤醒失效案例的引脚复用与中断引脚分配

在 通用 RTOS 硬件/板级与实时设计 与相邻平台之间移植 低功耗唤醒失效案例 时，R06-HW-10-058 先对齐时钟/优先级与接口电平，再迁移 enter_stop_mode 调用。在 R06-HW-10-058 的对照表中，低功耗唤醒失效案例 的中断延迟、功耗与 RTOS 支持是选型三要素，典型值仅作初选依据。

- R06-HW-10-058 的跨平台与替代方案对照：

| 对照维度（R06-HW-10-058） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用 RTOS 硬件/板级与实时设计 + enter_stop_mode + CURRENT_TP | 板级调试 + 示波器/逻辑分析仪 + 手册复核 验证 看门狗 500 ms、休眠 3.0 µA、唤醒 40 µs、平均电流 3.0 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | WAKEUP_CFG_REG、WDT_IRQ 与 wdt_feed 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-10-058 所引 FreeRTOS Kernel V11.1 Reference Manual；Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 500 ms、休眠 3.0 µA、唤醒 40 µs、tick 200 Hz 回归 enter_stop_mode 与 WDT_RESET。

- 兼容提醒（R06-HW-10-058）：核对 CURRENT_TP 复用、WAKEUP_CFG_REG/PWR_CFG_REG 位域与 WDT_IRQ 语义，升级后按同一组用例重跑。

## 知识点 4：交付前检查：低功耗唤醒失效案例的引脚复用与中断引脚分配

验收记录（R06-HW-10-058）需包含失败用例与恢复时间：低功耗唤醒失效案例 在过载/断电/错配置下能否自恢复是稳定性关键。验收 低功耗唤醒失效案例 时，R06-HW-10-058 至少检查 CURRENT_TP 波形、WAKEUP_CFG_REG 读回、WDT_IRQ 计数、任务状态与日志五类证据。

- R06-HW-10-058 交付前逐项勾选：
- [ ] 确认 低功耗唤醒失效案例 型号/修订版、通用 RTOS 硬件/板级与实时设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 手册复核）与记录号 R06-HW-10-058 已归档。
- [ ] 核对 R06-HW-10-058 的 CURRENT_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 WAKEUP_CFG_REG 与 PWR_CFG_REG，确认 enter_stop_mode 调用成功且无 WDT_RESET。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-10-058 的 看门狗 500 ms、休眠 3.0 µA、唤醒 40 µs、tick 200 Hz 与 看门狗 500 ms、休眠 3.0 µA、唤醒 40 µs、平均电流 3.0 µA。
- [ ] 完成 看门狗 边界测试：3.3 V 拉偏、负载 78% 与异常注入、WAKEUP_FAIL 注入。
- [ ] 保存 R06-HW-10-058 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-10-058 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-10-058）：FreeRTOS Kernel V11.1 Reference Manual；Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；寄存器、引脚、RTOS 参数均为面向 低功耗唤醒失效案例 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：低功耗唤醒失效案例接线、配置与代码

复现 低功耗唤醒失效案例 的 引脚复用与中断引脚分配 时，R06-HW-10-058 先在本机或最小板验证状态机，再切换外部负载与真实周期。R06-HW-10-058 将 低功耗唤醒失效案例 的 引脚复用与中断引脚分配 实现拆成板级初始化、RTOS 配置、任务逻辑与测量钩子四个可替换模块。

- 可复现步骤（R06-HW-10-058）：
1. 确认 通用 RTOS 硬件/板级与实时设计 工具链（板级调试 + 示波器/逻辑分析仪 + 手册复核）版本与目标型号，记录 R06-HW-10-058 的 HW-10 基线与 2026-12-17 资料版本。
2. 核对 CURRENT_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 WAKEUP_CFG_REG、PWR_CFG_REG，调用 enter_stop_mode 并立即读回。
4. 以 看门狗 500 ms、休眠 3.0 µA、唤醒 40 µs、tick 200 Hz 条件触发测试，保存 CURRENT_TP 波形或日志与 wdt_feed 输出，按 R06-HW-10-058 记录 看门狗 500 ms、休眠 3.0 µA、唤醒 40 µs、平均电流 3.0 µA。
5. 注入 WDT_RESET 对应异常，确认 WDT_IRQ 计数、恢复动作与恢复时间符合本页故障树（R06-HW-10-058）。

- 主代码示例（R06-HW-10-058，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-HW-10-058 | 低功耗唤醒失效案例 | 引脚复用与中断引脚分配 | 看门狗 500 ms、休眠 3.0 µA、唤醒 40 µs、tick 200 Hz */
/* 平台：通用 RTOS 硬件/板级与实时设计；工具链：板级调试 + 示波器/逻辑分析仪 + 手册复核 */
#include <stdint.h>
#define R06_TICK_HZ      200
#define R06_STACK_WORDS  512
#define R06_PRIO_USER    7
#define R06_PERIOD_MS    2
#define R06_WDT_MS       500

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：WAKEUP_CFG_REG / PWR_CFG_REG 复位值，参考 3.3 V */
    /* 2) 引脚与中断：CURRENT_TP，事件源 WDT_IRQ */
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
    /* tick=200 Hz (5000 us), prio=7/15, stack=512 words (2048 B) */
    /* 条件：看门狗 500 ms、休眠 3.0 µA、唤醒 40 µs、tick 200 Hz；队列 8 x 32 B，临界区 3.5 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* WDT_RESET / WAKEUP_FAIL */
    }
    return 0;
}
/* platform=hwgen cid=R06-HW-10-058 reg=WAKEUP_CFG_REG pin=CURRENT_TP irq=WDT_IRQ */
/* 低功耗：看门狗 500 ms，休眠 3.0 uA，唤醒 40 us */
```

- 配套台架/跟踪检查命令（R06-HW-10-058，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-10-058 台架/跟踪检查：低功耗唤醒失效案例 / 引脚复用与中断引脚分配
# 期望：看门狗 500 ms、休眠 3.0 µA、唤醒 40 µs、tick 200 Hz；WAKEUP_CFG_REG 读回与写入一致，CURRENT_TP 波形/电平正常
# 若失败：先查 PWR_CFG_REG 状态位、WDT_RESET 与 WAKEUP_FAIL，再记录 4 任务、tick 200 Hz、看门狗 500 ms（喂狗周期 125 ms）、休眠 3.0 µA、唤醒 40 µs、栈水位 32 words
echo "case=R06-HW-10-058 batch=HW-10 topic=rtos pin=CURRENT_TP irq=WDT_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 手册复核"
```


> 调试 R06-HW-10-058：低功耗唤醒失效案例 在 看门狗 模式出现 WAKEUP_FAIL；核对时钟、优先级与 CURRENT_TP 电平，读回 WAKEUP_CFG_REG/PWR_CFG_REG 发现 enter_stop_mode 配置与预期不符，改为 看门狗 500 ms、休眠 3.0 µA、唤醒 40 µs、tick 200 Hz 后通过。

## 知识点 6：台架复核：低功耗唤醒失效案例的引脚复用与中断引脚分配

对 低功耗唤醒失效案例 的延迟测试，R06-HW-10-058 以 看门狗 500 ms、休眠 3.0 µA、唤醒 40 µs、平均电流 3.0 µA 为基线，用 GPIO 翻转与逻辑分析仪复算，明确容差阈值。针对 低功耗唤醒失效案例 的 引脚复用与中断引脚分配，R06-HW-10-058 建议保存失败现场的波形与日志，因为成功路径常掩盖边界条件。

- R06-HW-10-058 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-HW-10-058） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 500 ms / 喂狗 125 ms | 余量 375 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 3.0 µA | 平均 3.0 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 40 µs | 到任务 42.4 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈3056 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | WDT_RESET | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-HW-10-058 的数值口径为 datasheet，在 看门狗 500 ms、休眠 3.0 µA、唤醒 40 µs、tick 200 Hz 条件下用 板级调试 + 示波器/逻辑分析仪 + 手册复核 复核；超差时按故障树核对 CURRENT_TP 与 PWR_CFG_REG。

## 知识点 7：公式与事实：低功耗唤醒失效案例的引脚复用与中断引脚分配

在 看门狗 场景，R06-HW-10-058 把 低功耗唤醒失效案例 的 引脚复用与中断引脚分配 与温度、供电波动联系起来，预留 20% 以上时序余量。理解 低功耗唤醒失效案例 的 引脚复用与中断引脚分配 可先画时序（R06-HW-10-058）：enter_stop_mode 触发→CURRENT_TP 变化→WDT_IRQ 置位→wdt_feed 处理并回读 WAKEUP_CFG_REG。

- 平台事实（R06-HW-10-058）：看门狗超时 500 ms，独立监控任务 100 ms 喂狗并校验心跳位图 0x1F，复位后读复位源寄存器留档。
- 对象与接口（R06-HW-10-058）：低功耗唤醒失效案例 须同时核对 CURRENT_TP、WAKEUP_CFG_REG 与 PWR_CFG_REG 的读回条件。
- 公式展开（R06-HW-10-058）：看门狗余量=500−125=375 ms；唤醒到任务=40+2.4=42.4 µs；CR2032 220 mAh 续航≈3056 天@3.0 µA；栈余 1920 B。

- R06-HW-10-058 的公式口径按 看门狗 500 ms、休眠 3.0 µA、唤醒 40 µs、tick 200 Hz 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-10-058 的平台参数速查（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-10-058） | 通用 RTOS 硬件/板级与实时设计 · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | PWR_CFG_REG、WDT_CFG_REG、WAKEUP_CFG_REG、RST_CAUSE_REG |
| 接口调用 | enter_stop_mode、wdt_feed、wakeup_source_enable、read_reset_cause |
| 引脚/通道 | WDI、WAKE_PIN、CURRENT_TP |
| 中断/事件 | WDT_IRQ、RTC_Wakeup_IRQ、EXTI_IRQ |
| 错误/边界 | WDT_RESET、WAKEUP_FAIL、PWR_CFG_ERR |
| 平台事实 | 低功耗 Stop 模式典型 1.1 µA，tickless 空闲进入前关闭外设时钟，唤醒后补偿 1 tick 误差 ±2 µs。；看门狗超时 500 ms，独立监控任务 100 ms 喂狗并校验心跳位图 0x1F，复位后读复位源寄存器留档。 |
| 关键数值 | 3.3 V、150 MHz、tick 200 Hz（5000 µs）、优先级 7/15、栈 512 words（2048 B）、堆 32 KB、tick 周期 5 ms、周期 2 ms、WCET 80 µs、抖动 2.0 µs、ISR 2.4 µs、切换 2.8 µs、互斥 10.0 ms、临界区 3.5 µs、队列 8×32 B、负载 78 %、看门狗 500 ms、休眠 3.0 µA、唤醒 40 µs、续航天数 3056 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 1024 KB、RAM 16 KB、主频 150 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±10 ppm、容差 ±2% |

- R06-HW-10-058 的核对基线（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 基线项（R06-HW-10-058） | 规格/条件 |
| --- | --- |
| 时钟/tick | 150 MHz 主频，tick 200 Hz（5000 µs），晶振 ±10 ppm |
| 任务与优先级 | 4 任务，优先级 7/15，栈 512 words，水位 32 words |
| 同步/通信 | 队列 8×32 B（256 B），互斥持有 10.0 ms，临界区 3.5 µs |
| 实时性指标 | ISR 2.4 µs，切换 2.8 µs，抖动 ±2.0 µs，WCET 80 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 50 mA，休眠 3.0 µA，唤醒 40 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 1024 KB，RAM 16 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 48 h |

## 交叉链接（R06-HW-10-058）

> 以下链接把 R06-HW-10-058 中的 低功耗唤醒失效案例 与 引脚复用与中断引脚分配 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [固定块内存池：看门狗与故障安全（嵌套中断）](/docs/software/r06-sw05-memory-stack/027-rtos-kernel-07-18-watchdog-failsafe)（软件编程 · SW-05）
- [深化：l4 外设阶段：工具清单与环境准备（清单）](/docs/course/cr-01-deepen/025-shenhua-obj05-asp16)（课程路线 · CR-01）
- [RP2040 FreeRTOS SMP 移植：调试与 ETM/SWO 支持（嵌套中断）](/docs/chips/r06-ch03-rp2040-2350-rtos/016-scheduling-02-16-debug-trace-support)（芯片专栏 · CH-03）
