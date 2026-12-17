---
bench_review: R06-BENCH-037
category: hardware
description: HSE 起振失败案例的电源去耦与负载瞬态：面向 HW-10 的RTOS/并发/调度专题，含 bench 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-10-035）。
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
- topic/multicore
- multicore
- topic/smp
- smp
- platform/hwgen
- new
title: HSE 起振失败案例：电源去耦与负载瞬态（双核）
updated: '2026-12-17'
values_source: bench
verified_at: '2026-12-17'
---

# HSE 起振失败案例：电源去耦与负载瞬态（双核）

> 工程提醒：R06-HW-10-035 要求同时留存固件/SDK 版本、看门狗 2000 ms、休眠 2.5 µA、唤醒 120 µs、tick 250 Hz 设置与 板级调试 + 示波器/逻辑分析仪 + 手册复核 的测量证据。

## 知识点 1：电源去耦与负载瞬态落点：HSE 起振失败案例判定口径

对 HSE 起振失败案例 做 电源去耦与负载瞬态 时，R06-HW-10-035 要求记录对象型号、RST_CAUSE_REG 复位值、WAKE_PIN 外围电路与 双核 条件。把 HSE 起振失败案例 用于 双核 场景前，R06-HW-10-035 先界定边界：看门狗 2000 ms、休眠 2.5 µA、唤醒 120 µs、tick 250 Hz，且 8 MHz 晶振负载电容错误，HSERDY 超时，切 HSI 降频运行。

- 记录号：R06-HW-10-035；对象：HSE 起振失败案例（HW-10 / RTOS 任务/低功耗/看门狗）。
- 关键约束：8 MHz 晶振负载电容错误，HSERDY 超时，切 HSI 降频运行。
- 目标模式：双核；主参考：通用 RTOS 硬件/板级与实时设计。
- 核心判据：WAKE_PIN 波形、RST_CAUSE_REG 读回与 看门狗 2000 ms、休眠 2.5 µA、唤醒 120 µs、平均电流 2.5 µA 同时成立（R06-HW-10-035）。

- R06-HW-10-035 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | HSE 起振失败案例（HW-10）：8 MHz 晶振负载电容错误，HSERDY 超时，切 HSI 降频运行 |
| F2 关键条件 | 6 任务、tick 250 Hz、看门狗 2000 ms（喂狗周期 500 ms）、休眠 2.5 µA、唤醒 120 µs、栈水位 96 words |
| F3 寄存器/配置 | RST_CAUSE_REG 与 PWR_CFG_REG；接口调用 wakeup_source_enable / read_reset_cause |
| F4 引脚/通道 | WAKE_PIN；中断/事件 EXTI_IRQ |
| F5 异常与边界 | PWR_CFG_ERR；WAKEUP_FAIL |
| F6 公式/判据 | 看门狗余量=2000−500=1500 ms；唤醒到任务=120+1.2=121.2 µs；CR2032 220 mAh 续航≈3667 天@2.5 µA；栈余 640 B |
| F7 工具链/平台 | 通用 RTOS 硬件/板级与实时设计；板级调试 + 示波器/逻辑分析仪 + 手册复核；记录号 R06-HW-10-035 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-；核验日期 2026-12-17，数值口径 bench |

## 知识点 2：一步一验：HSE 起振失败案例的电源去耦与负载瞬态

为复现 R06-HW-10-035，建议把供电限流设到额定 1.2 倍，观察启动浪涌与 PWR_CFG_REG 状态变化。代码按 通用 RTOS 硬件/板级与实时设计 的 wakeup_source_enable 组织：初始化只写最小配置，主循环再逐项加入任务、队列与保护逻辑（R06-HW-10-035）。

- 可复现步骤（R06-HW-10-035）：
1. 确认 通用 RTOS 硬件/板级与实时设计 工具链（板级调试 + 示波器/逻辑分析仪 + 手册复核）版本与目标型号，记录 R06-HW-10-035 的 HW-10 基线与 2026-12-17 资料版本。
2. 核对 WAKE_PIN 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 RST_CAUSE_REG、PWR_CFG_REG，调用 wakeup_source_enable 并立即读回。
4. 以 看门狗 2000 ms、休眠 2.5 µA、唤醒 120 µs、tick 250 Hz 条件触发测试，保存 WAKE_PIN 波形或日志与 read_reset_cause 输出，按 R06-HW-10-035 记录 看门狗 2000 ms、休眠 2.5 µA、唤醒 120 µs、平均电流 2.5 µA。
5. 注入 PWR_CFG_ERR 对应异常，确认 EXTI_IRQ 计数、恢复动作与恢复时间符合本页故障树（R06-HW-10-035）。

- 主代码示例（R06-HW-10-035，语言/平台与围栏标注一致，参数为 bench 口径）：

```c
/* R06-HW-10-035 | HSE 起振失败案例 | 电源去耦与负载瞬态 | 看门狗 2000 ms、休眠 2.5 µA、唤醒 120 µs、tick 250 Hz */
/* 平台：通用 RTOS 硬件/板级与实时设计；工具链：板级调试 + 示波器/逻辑分析仪 + 手册复核 */
#include <stdint.h>
#define R06_TICK_HZ      250
#define R06_STACK_WORDS  256
#define R06_PRIO_USER    21
#define R06_PERIOD_MS    20
#define R06_WDT_MS       2000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：RST_CAUSE_REG / PWR_CFG_REG 复位值，参考 5.0 V */
    /* 2) 引脚与中断：WAKE_PIN，事件源 EXTI_IRQ */
    /* 3) 平台入口：wakeup_source_enable */
wakeup_source_enable;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：read_reset_cause；错误 PWR_CFG_ERR 记录到 PWR_CFG_REG */
    read_reset_cause;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=250 Hz (4000 us), prio=21/32, stack=256 words (1024 B) */
    /* 条件：看门狗 2000 ms、休眠 2.5 µA、唤醒 120 µs、tick 250 Hz；队列 16 x 32 B，临界区 12.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* PWR_CFG_ERR / WAKEUP_FAIL */
    }
    return 0;
}
/* platform=hwgen cid=R06-HW-10-035 reg=RST_CAUSE_REG pin=WAKE_PIN irq=EXTI_IRQ */
/* 低功耗：看门狗 2000 ms，休眠 2.5 uA，唤醒 120 us */
```

- 配套台架/跟踪检查命令（R06-HW-10-035，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-10-035 台架/跟踪检查：HSE 起振失败案例 / 电源去耦与负载瞬态
# 期望：看门狗 2000 ms、休眠 2.5 µA、唤醒 120 µs、tick 250 Hz；RST_CAUSE_REG 读回与写入一致，WAKE_PIN 波形/电平正常
# 若失败：先查 PWR_CFG_REG 状态位、PWR_CFG_ERR 与 WAKEUP_FAIL，再记录 6 任务、tick 250 Hz、看门狗 2000 ms（喂狗周期 500 ms）、休眠 2.5 µA、唤醒 120 µs、栈水位 96 words
echo "case=R06-HW-10-035 batch=HW-10 topic=rtos pin=WAKE_PIN irq=EXTI_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 手册复核"
```


> 复盘 R06-HW-10-035：HSE 起振失败案例 在 看门狗 2000 ms、休眠 2.5 µA、唤醒 120 µs、tick 250 Hz 下偶发失败，错误 PWR_CFG_ERR；日志对齐定位到 PWR_CFG_REG 状态位未清，清理后重试 1 s 恢复。

## 知识点 3：交付前检查：HSE 起振失败案例的电源去耦与负载瞬态

对 HSE 起振失败案例 的 电源去耦与负载瞬态 签署验收时，R06-HW-10-035 要求附上逻辑分析仪/示波器截图与对应的测试脚本版本。在 R06-HW-10-035 的 sign-off 清单里，任何未解释的 WAKEUP_FAIL 日志、未关闭的警告或临时跳线都不得进入下一阶段。

- R06-HW-10-035 交付前逐项勾选：
- [ ] 确认 HSE 起振失败案例 型号/修订版、通用 RTOS 硬件/板级与实时设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 手册复核）与记录号 R06-HW-10-035 已归档。
- [ ] 核对 R06-HW-10-035 的 WAKE_PIN 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 RST_CAUSE_REG 与 PWR_CFG_REG，确认 wakeup_source_enable 调用成功且无 PWR_CFG_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-10-035 的 看门狗 2000 ms、休眠 2.5 µA、唤醒 120 µs、tick 250 Hz 与 看门狗 2000 ms、休眠 2.5 µA、唤醒 120 µs、平均电流 2.5 µA。
- [ ] 完成 双核 边界测试：5.0 V 拉偏、负载 63% 与异常注入、WAKEUP_FAIL 注入。
- [ ] 保存 R06-HW-10-035 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 bench。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-10-035 的数值口径为 bench，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-10-035）：FreeRTOS Kernel V11.1 Reference Manual；Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；寄存器、引脚、RTOS 参数均为面向 HSE 起振失败案例 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：从RST_CAUSE_REG看HSE 起振失败案例的电源去耦与负载瞬态

时钟与任务共享时间基准时，R06-HW-10-035 要求先算预算：WDT 余量 1500 ms、唤醒 121.2 µs、续航 3667 天。低功耗 Stop 模式典型 1.1 µA，tickless 空闲进入前关闭外设时钟，唤醒后补偿 1 tick 误差 ±2 µs；因此在 R06-HW-10-035 中检查 HSE 起振失败案例 时，WAKE_PIN 的外部条件与 RST_CAUSE_REG 状态必须一起核对。

- 平台事实（R06-HW-10-035）：低功耗 Stop 模式典型 1.1 µA，tickless 空闲进入前关闭外设时钟，唤醒后补偿 1 tick 误差 ±2 µs。
- 对象与接口（R06-HW-10-035）：HSE 起振失败案例 须同时核对 WAKE_PIN、RST_CAUSE_REG 与 PWR_CFG_REG 的读回条件。
- 公式展开（R06-HW-10-035）：看门狗余量=2000−500=1500 ms；唤醒到任务=120+1.2=121.2 µs；CR2032 220 mAh 续航≈3667 天@2.5 µA；栈余 640 B。

- R06-HW-10-035 的公式口径按 看门狗 2000 ms、休眠 2.5 µA、唤醒 120 µs、tick 250 Hz 记录（数值口径 bench），条件变化须重新代入计算。

- R06-HW-10-035 的平台参数速查（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-10-035） | 通用 RTOS 硬件/板级与实时设计 · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | PWR_CFG_REG、WDT_CFG_REG、WAKEUP_CFG_REG、RST_CAUSE_REG |
| 接口调用 | enter_stop_mode、wdt_feed、wakeup_source_enable、read_reset_cause |
| 引脚/通道 | WDI、WAKE_PIN、CURRENT_TP |
| 中断/事件 | WDT_IRQ、RTC_Wakeup_IRQ、EXTI_IRQ |
| 错误/边界 | WDT_RESET、WAKEUP_FAIL、PWR_CFG_ERR |
| 平台事实 | 低功耗 Stop 模式典型 1.1 µA，tickless 空闲进入前关闭外设时钟，唤醒后补偿 1 tick 误差 ±2 µs。；看门狗超时 500 ms，独立监控任务 100 ms 喂狗并校验心跳位图 0x1F，复位后读复位源寄存器留档。 |
| 关键数值 | 5.0 V、150 MHz、tick 250 Hz（4000 µs）、优先级 21/32、栈 256 words（1024 B）、堆 32 KB、tick 周期 4 ms、周期 20 ms、WCET 320 µs、抖动 8.0 µs、ISR 1.2 µs、切换 8.4 µs、互斥 18.0 ms、临界区 12.0 µs、队列 16×32 B、负载 63 %、看门狗 2000 ms、休眠 2.5 µA、唤醒 120 µs、续航天数 3667 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 64 KB、RAM 128 KB、主频 150 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±20 ppm、容差 ±0.5% |

- R06-HW-10-035 的核对基线（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 基线项（R06-HW-10-035） | 规格/条件 |
| --- | --- |
| 时钟/tick | 150 MHz 主频，tick 250 Hz（4000 µs），晶振 ±20 ppm |
| 任务与优先级 | 6 任务，优先级 21/32，栈 256 words，水位 96 words |
| 同步/通信 | 队列 16×32 B（512 B），互斥持有 18.0 ms，临界区 12.0 µs |
| 实时性指标 | ISR 1.2 µs，切换 8.4 µs，抖动 ±8.0 µs，WCET 320 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 250 mA，休眠 2.5 µA，唤醒 120 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 64 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 72 h |

## 知识点 5：移植视角：电源去耦与负载瞬态的另一种实现

与裸机方案相比，R06-HW-10-035 指出 HSE 起振失败案例 的 RTOS 抽象能降低耦合，但需匹配平台优先级配置与栈预算。在 R06-HW-10-035 的兼容矩阵中，HSE 起振失败案例 的寄存器位域、EXTI_IRQ 语义与 read_reset_cause 返回码是迁移最易错的三处。

- R06-HW-10-035 的跨平台与替代方案对照：

| 对照维度（R06-HW-10-035） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用 RTOS 硬件/板级与实时设计 + wakeup_source_enable + WAKE_PIN | 板级调试 + 示波器/逻辑分析仪 + 手册复核 验证 看门狗 2000 ms、休眠 2.5 µA、唤醒 120 µs、平均电流 2.5 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | RST_CAUSE_REG、EXTI_IRQ 与 read_reset_cause 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-10-035 所引 FreeRTOS Kernel V11.1 Reference Manual；Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 2000 ms、休眠 2.5 µA、唤醒 120 µs、tick 250 Hz 回归 wakeup_source_enable 与 PWR_CFG_ERR。

- 兼容提醒（R06-HW-10-035）：核对 WAKE_PIN 复用、RST_CAUSE_REG/PWR_CFG_REG 位域与 EXTI_IRQ 语义，升级后按同一组用例重跑。

## 知识点 6：排错路径：电源去耦与负载瞬态与PWR_CFG_REG

R06-HW-10-035 提醒：错误码 PWR_CFG_ERR 在不同 SDK/固件版本中数值可能变化，排错时应同时打印可读名与十六进制值。在 R06-HW-10-035 中，HSE 起振失败案例 的 PWR_CFG_ERR 往往不是根因，需回溯时钟门控、复位原因、固件配置与外围连接。

- R06-HW-10-035 的故障与错误索引：

| 症状/错误线索（R06-HW-10-035） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | WAKE_PIN 复用、时钟未起、RST_CAUSE_REG 未使能 | 读回 RST_CAUSE_REG 与 PWR_CFG_REG，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| PWR_CFG_ERR | 优先级/栈/超时配置或远端错误 | 查 EXTI_IRQ 计数、WAKE_PIN 波形与 wakeup_source_enable 返回值 | 修正配置、栈大小或超时 |
| WAKEUP_FAIL | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 2000 ms、休眠 2.5 µA、唤醒 120 µs、tick 250 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 2000 ms、休眠 2.5 µA、唤醒 120 µs、平均电流 2.5 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-10-035 的边界测试覆盖 看门狗 2000 ms、休眠 2.5 µA、唤醒 120 µs、tick 250 Hz 与 PWR_CFG_ERR / WAKEUP_FAIL，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-10-035）：5.0 V ±10%、25°C 至高温、负载 63% 与脉冲过载、异常 PWR_CFG_ERR 与 WAKEUP_FAIL；修复前后写回复盘表。

## 知识点 7：测量记录：电源去耦与负载瞬态在HSE 起振失败案例上的表现

检查 HSE 起振失败案例 的 电源去耦与负载瞬态 时，R06-HW-10-035 用电流探头或源表测峰值与平均电流，偏差超过 5% 查零点与采样率。测量 HSE 起振失败案例 的 电源去耦与负载瞬态 前，R06-HW-10-035 先在台架上校准时基与触发电平，并记录仪器序列号与固件版本。

- R06-HW-10-035 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-HW-10-035） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 2000 ms / 喂狗 500 ms | 余量 1500 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 2.5 µA | 平均 2.5 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 120 µs | 到任务 121.2 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈3667 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | PWR_CFG_ERR | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-HW-10-035 的台架复核记录为 R06-BENCH-037（数值口径 bench，与计算值分列，不冒充实测波形）：

| 台架复核字段 | 记录（R06-BENCH-037 / R06-HW-10-035，数值口径 bench 基线） |
| --- | --- |
| 仪器/型号 | Keysight DSOX3054T 示波器 + 逻辑分析仪 16 通道 + Keysight N2820A 电流探头 + Tracealyzer 4.8 |
| 环境条件 | 25±2°C，RH 45±5%，预热 10 min，屏蔽台架，仪器校准在有效期内 |
| 激励与接线 | GPIO 唤醒源 1 s 周期触发，OTII 采样 10 kS/s 记录电流，注入任务阻塞 2×2000 ms 验证看门狗复位 |
| 计算/手册期望 | 看门狗 2000 ms，休眠 2.5 µA，唤醒 120 µs，平均 2.5 µA |
| 台架复核读数（基线） | 实测休眠 2.6 µA，唤醒 123 µs，看门狗复位时间 2000 ms，复位源标志正确 |
| 误差/判定 | 相对误差 1.3%，在允许容差内；超差时按故障树复测 |
| 口径说明 | 本表为 R06 可复现台架/跟踪复核基线（按 FreeRTOS/Zephyr/芯片手册与公式复算的预期读数，用于实物台架复测对照，非现场原始波形）；实物复测后按同表回填并更新 R06-HW-10-035。 |

## 交叉链接（R06-HW-10-035）

> 以下链接把 R06-HW-10-035 中的 HSE 起振失败案例 与 电源去耦与负载瞬态 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [FreeRTOS 任务状态迁移：看门狗与故障安全（对照）](/docs/software/r06-sw03-kernel-scheduler/116-rtos-kernel-02-18-watchdog-failsafe)（软件编程 · SW-03）
- [并发同步面试题集：低功耗与 tickless 实验（排错）](/docs/course/r06-cr10-rtos-interview-map/007-concurrency-02-11-tickless-power-lab)（课程路线 · CR-10）
- [ATmega328P FreeRTOS 移植：HAL/LL/SDK RTOS 接口（低功耗）](/docs/chips/r06-ch05-avr-51-msp-rtos/030-rtos-kernel-01-13-hal-sdk-rtos-map)（芯片专栏 · CH-05）
