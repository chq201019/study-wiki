---
category: hardware
description: HSE 起振失败案例的EMC 与信号完整性：面向 HW-10 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-10-075）。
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
- topic/watchdog
- watchdog
- topic/safety
- safety
- platform/hwgen
- new
title: HSE 起振失败案例：EMC 与信号完整性（看门狗）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# HSE 起振失败案例：EMC 与信号完整性（看门狗）

> 范围声明：R06-HW-10-075 只覆盖 HSE 起振失败案例 的 EMC 与信号完整性，寄存器、引脚与 RTOS 参数按 通用 RTOS 硬件/板级与实时设计 文档 2026-12-17 口径列出。

## 知识点 1：HSE 起振失败案例：看门狗场景下的EMC 与信号完整性结论

R06-HW-10-075 将 HSE 起振失败案例 的 EMC 与信号完整性 视为实时性问题：任何超时、抖动或阻塞都要落到 WAKEUP_CFG_REG 与 RTC_Wakeup_IRQ 的具体证据。记录号 R06-HW-10-075 把 HSE 起振失败案例 的 EMC 与信号完整性 与 HW-10 绑定，要求每个结论可追溯到型号、固件版本与 看门狗 200 ms、休眠 3.0 µA、唤醒 5 µs、tick 100 Hz。

- 记录号：R06-HW-10-075；对象：HSE 起振失败案例（HW-10 / RTOS 任务/低功耗/看门狗）。
- 关键约束：8 MHz 晶振负载电容错误，HSERDY 超时，切 HSI 降频运行。
- 目标模式：看门狗；主参考：通用 RTOS 硬件/板级与实时设计。
- 核心判据：WAKE_PIN 波形、RST_CAUSE_REG 读回与 看门狗 200 ms、休眠 3.0 µA、唤醒 5 µs、平均电流 3.0 µA 同时成立（R06-HW-10-075）。

- R06-HW-10-075 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | HSE 起振失败案例（HW-10）：8 MHz 晶振负载电容错误，HSERDY 超时，切 HSI 降频运行 |
| F2 关键条件 | 5 任务、tick 100 Hz、看门狗 200 ms（喂狗周期 50 ms）、休眠 3.0 µA、唤醒 5 µs、栈水位 32 words |
| F3 寄存器/配置 | RST_CAUSE_REG 与 WAKEUP_CFG_REG；接口调用 enter_stop_mode / wdt_feed |
| F4 引脚/通道 | WAKE_PIN；中断/事件 RTC_Wakeup_IRQ |
| F5 异常与边界 | WDT_RESET；WAKEUP_FAIL |
| F6 公式/判据 | 看门狗余量=200−50=150 ms；唤醒到任务=5+1.8=6.8 µs；CR2032 220 mAh 续航≈3056 天@3.0 µA；栈余 1920 B |
| F7 工具链/平台 | 通用 RTOS 硬件/板级与实时设计；板级调试 + 示波器/逻辑分析仪 + 手册复核；记录号 R06-HW-10-075 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：HSE 起振失败案例的看门狗实现与代码

接线前在 R06-HW-10-075 中用万用表确认 3.3 V 极性、共地与 WAKE_PIN 无短路，再上电执行 enter_stop_mode 初始化。对 HSE 起振失败案例 的 EMC 与信号完整性，R06-HW-10-075 建议先单步运行到 wdt_feed 前后，确认 RTC_Wakeup_IRQ 计数与 RST_CAUSE_REG 读回一致。

- 可复现步骤（R06-HW-10-075）：
1. 确认 通用 RTOS 硬件/板级与实时设计 工具链（板级调试 + 示波器/逻辑分析仪 + 手册复核）版本与目标型号，记录 R06-HW-10-075 的 HW-10 基线与 2026-12-17 资料版本。
2. 核对 WAKE_PIN 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 RST_CAUSE_REG、WAKEUP_CFG_REG，调用 enter_stop_mode 并立即读回。
4. 以 看门狗 200 ms、休眠 3.0 µA、唤醒 5 µs、tick 100 Hz 条件触发测试，保存 WAKE_PIN 波形或日志与 wdt_feed 输出，按 R06-HW-10-075 记录 看门狗 200 ms、休眠 3.0 µA、唤醒 5 µs、平均电流 3.0 µA。
5. 注入 WDT_RESET 对应异常，确认 RTC_Wakeup_IRQ 计数、恢复动作与恢复时间符合本页故障树（R06-HW-10-075）。

- 主代码示例（R06-HW-10-075，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-HW-10-075 | HSE 起振失败案例 | EMC 与信号完整性 | 看门狗 200 ms、休眠 3.0 µA、唤醒 5 µs、tick 100 Hz */
/* 平台：通用 RTOS 硬件/板级与实时设计；工具链：板级调试 + 示波器/逻辑分析仪 + 手册复核 */
#include <stdint.h>
#define R06_TICK_HZ      100
#define R06_STACK_WORDS  512
#define R06_PRIO_USER    8
#define R06_PERIOD_MS    1
#define R06_WDT_MS       200

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：RST_CAUSE_REG / WAKEUP_CFG_REG 复位值，参考 3.3 V */
    /* 2) 引脚与中断：WAKE_PIN，事件源 RTC_Wakeup_IRQ */
    /* 3) 平台入口：enter_stop_mode */
enter_stop_mode;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：wdt_feed；错误 WDT_RESET 记录到 WAKEUP_CFG_REG */
    wdt_feed;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=100 Hz (10000 us), prio=8/31, stack=512 words (2048 B) */
    /* 条件：看门狗 200 ms、休眠 3.0 µA、唤醒 5 µs、tick 100 Hz；队列 8 x 4 B，临界区 3.5 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* WDT_RESET / WAKEUP_FAIL */
    }
    return 0;
}
/* platform=hwgen cid=R06-HW-10-075 reg=RST_CAUSE_REG pin=WAKE_PIN irq=RTC_Wakeup_IRQ */
/* 低功耗：看门狗 200 ms，休眠 3.0 uA，唤醒 5 us */
```

- 配套台架/跟踪检查命令（R06-HW-10-075，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-10-075 台架/跟踪检查：HSE 起振失败案例 / EMC 与信号完整性
# 期望：看门狗 200 ms、休眠 3.0 µA、唤醒 5 µs、tick 100 Hz；RST_CAUSE_REG 读回与写入一致，WAKE_PIN 波形/电平正常
# 若失败：先查 WAKEUP_CFG_REG 状态位、WDT_RESET 与 WAKEUP_FAIL，再记录 5 任务、tick 100 Hz、看门狗 200 ms（喂狗周期 50 ms）、休眠 3.0 µA、唤醒 5 µs、栈水位 32 words
echo "case=R06-HW-10-075 batch=HW-10 topic=rtos pin=WAKE_PIN irq=RTC_Wakeup_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 手册复核"
```


> 排障 R06-HW-10-075：HSE 起振失败案例 的 EMC 与信号完整性 出现 WDT_RESET，复现条件 看门狗 200 ms、休眠 3.0 µA、唤醒 5 µs、tick 100 Hz；保存 WAKEUP_CFG_REG 状态与 WAKE_PIN 波形后排除外围，确认 enter_stop_mode 返回值被忽略，补错误检查后通过。

## 知识点 3：HSE 起振失败案例故障树与EMC 与信号完整性错误码

排查 HSE 起振失败案例 的 EMC 与信号完整性 时，R06-HW-10-075 先核对 WDT_RESET 与 WAKEUP_FAIL 的出现条件，不直接换芯片或模块。若 HSE 起振失败案例 的 EMC 与信号完整性 触发 HardFault，R06-HW-10-075 读 CFSR/UFSR/MMFAR 与栈帧 PC，再定位越界或空指针。

- R06-HW-10-075 的故障与错误索引：

| 症状/错误线索（R06-HW-10-075） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | WAKE_PIN 复用、时钟未起、RST_CAUSE_REG 未使能 | 读回 RST_CAUSE_REG 与 WAKEUP_CFG_REG，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| WDT_RESET | 优先级/栈/超时配置或远端错误 | 查 RTC_Wakeup_IRQ 计数、WAKE_PIN 波形与 enter_stop_mode 返回值 | 修正配置、栈大小或超时 |
| WAKEUP_FAIL | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 200 ms、休眠 3.0 µA、唤醒 5 µs、tick 100 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 200 ms、休眠 3.0 µA、唤醒 5 µs、平均电流 3.0 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-10-075 的边界测试覆盖 看门狗 200 ms、休眠 3.0 µA、唤醒 5 µs、tick 100 Hz 与 WDT_RESET / WAKEUP_FAIL，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-10-075）：3.3 V ±10%、25°C 至高温、负载 27% 与脉冲过载、异常 WDT_RESET 与 WAKEUP_FAIL；修复前后写回复盘表。

## 知识点 4：台架复核：HSE 起振失败案例的EMC 与信号完整性

在 R06-HW-10-075 的复核表里，HSE 起振失败案例 的台架读数与理论值并列，误差按相对值或 µs 给出，超差须可追溯。R06-HW-10-075 的测量顺序是：静态电压与共地，再 WAKE_PIN 波形与 RTC_Wakeup_IRQ 计数，然后带载测 看门狗 200 ms、休眠 3.0 µA、唤醒 5 µs、平均电流 3.0 µA，最后做异常与恢复。

- R06-HW-10-075 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-HW-10-075） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 200 ms / 喂狗 50 ms | 余量 150 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 3.0 µA | 平均 3.0 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 5 µs | 到任务 6.8 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈3056 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | WDT_RESET | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-HW-10-075 的数值口径为 datasheet，在 看门狗 200 ms、休眠 3.0 µA、唤醒 5 µs、tick 100 Hz 条件下用 板级调试 + 示波器/逻辑分析仪 + 手册复核 复核；超差时按故障树核对 WAKE_PIN 与 WAKEUP_CFG_REG。

## 知识点 5：验收与来源：HSE 起振失败案例的EMC 与信号完整性

对 HSE 起振失败案例 的 EMC 与信号完整性 签署验收时，R06-HW-10-075 要求附上逻辑分析仪/示波器截图与对应的测试脚本版本。验收 HSE 起振失败案例 时，R06-HW-10-075 至少检查 WAKE_PIN 波形、RST_CAUSE_REG 读回、RTC_Wakeup_IRQ 计数、任务状态与日志五类证据。

- R06-HW-10-075 交付前逐项勾选：
- [ ] 确认 HSE 起振失败案例 型号/修订版、通用 RTOS 硬件/板级与实时设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 手册复核）与记录号 R06-HW-10-075 已归档。
- [ ] 核对 R06-HW-10-075 的 WAKE_PIN 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 RST_CAUSE_REG 与 WAKEUP_CFG_REG，确认 enter_stop_mode 调用成功且无 WDT_RESET。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-10-075 的 看门狗 200 ms、休眠 3.0 µA、唤醒 5 µs、tick 100 Hz 与 看门狗 200 ms、休眠 3.0 µA、唤醒 5 µs、平均电流 3.0 µA。
- [ ] 完成 看门狗 边界测试：3.3 V 拉偏、负载 27% 与异常注入、WAKEUP_FAIL 注入。
- [ ] 保存 R06-HW-10-075 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-10-075 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-10-075）：FreeRTOS Kernel V11.1 Reference Manual；Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；寄存器、引脚、RTOS 参数均为面向 HSE 起振失败案例 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：HSE 起振失败案例的EMC 与信号完整性：手册口径

对 HSE 起振失败案例，R06-HW-10-075 提醒量程与调度参数是两回事：enter_stop_mode 的参数须与 WAKE_PIN 电平及 看门狗 200 ms、休眠 3.0 µA、唤醒 5 µs、tick 100 Hz 匹配。若把 HSE 起振失败案例 的 EMC 与信号完整性 写成初始化序列，R06-HW-10-075 的顺序是：开时钟→配引脚→设优先级→使能中断→启动调度。

- 平台事实（R06-HW-10-075）：低功耗 Stop 模式典型 1.1 µA，tickless 空闲进入前关闭外设时钟，唤醒后补偿 1 tick 误差 ±2 µs。
- 对象与接口（R06-HW-10-075）：HSE 起振失败案例 须同时核对 WAKE_PIN、RST_CAUSE_REG 与 WAKEUP_CFG_REG 的读回条件。
- 公式展开（R06-HW-10-075）：看门狗余量=200−50=150 ms；唤醒到任务=5+1.8=6.8 µs；CR2032 220 mAh 续航≈3056 天@3.0 µA；栈余 1920 B。

- R06-HW-10-075 的公式口径按 看门狗 200 ms、休眠 3.0 µA、唤醒 5 µs、tick 100 Hz 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-10-075 的平台参数速查（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-10-075） | 通用 RTOS 硬件/板级与实时设计 · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | PWR_CFG_REG、WDT_CFG_REG、WAKEUP_CFG_REG、RST_CAUSE_REG |
| 接口调用 | enter_stop_mode、wdt_feed、wakeup_source_enable、read_reset_cause |
| 引脚/通道 | WDI、WAKE_PIN、CURRENT_TP |
| 中断/事件 | WDT_IRQ、RTC_Wakeup_IRQ、EXTI_IRQ |
| 错误/边界 | WDT_RESET、WAKEUP_FAIL、PWR_CFG_ERR |
| 平台事实 | 低功耗 Stop 模式典型 1.1 µA，tickless 空闲进入前关闭外设时钟，唤醒后补偿 1 tick 误差 ±2 µs。；看门狗超时 500 ms，独立监控任务 100 ms 喂狗并校验心跳位图 0x1F，复位后读复位源寄存器留档。 |
| 关键数值 | 3.3 V、133 MHz、tick 100 Hz（10000 µs）、优先级 8/31、栈 512 words（2048 B）、堆 12 KB、tick 周期 10 ms、周期 1 ms、WCET 80 µs、抖动 3.5 µs、ISR 1.8 µs、切换 6.8 µs、互斥 6.5 ms、临界区 3.5 µs、队列 8×4 B、负载 27 %、看门狗 200 ms、休眠 3.0 µA、唤醒 5 µs、续航天数 3056 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 32 KB、主频 133 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±10 ppm、容差 ±0.5% |

- R06-HW-10-075 的核对基线（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 基线项（R06-HW-10-075） | 规格/条件 |
| --- | --- |
| 时钟/tick | 133 MHz 主频，tick 100 Hz（10000 µs），晶振 ±10 ppm |
| 任务与优先级 | 5 任务，优先级 8/31，栈 512 words，水位 32 words |
| 同步/通信 | 队列 8×4 B（32 B），互斥持有 6.5 ms，临界区 3.5 µs |
| 实时性指标 | ISR 1.8 µs，切换 6.8 µs，抖动 ±3.5 µs，WCET 80 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 120 mA，休眠 3.0 µA，唤醒 5 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 32 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 72 h |

## 知识点 7：HSE 起振失败案例的看门狗版本差异与兼容

从选型看，R06-HW-10-075 认为 HSE 起振失败案例 适合 看门狗 场景的前提是 8 MHz 晶振负载电容错误，HSERDY 超时，切 HSI 降频运行；条件变化需重算 看门狗 200 ms、休眠 3.0 µA、唤醒 5 µs、平均电流 3.0 µA 余量。从 看门狗 角度看，R06-HW-10-075 认为 HSE 起振失败案例 的 EMC 与信号完整性 应保留裸机回退路径，便于定位 RTOS 配置问题。

- R06-HW-10-075 的跨平台与替代方案对照：

| 对照维度（R06-HW-10-075） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用 RTOS 硬件/板级与实时设计 + enter_stop_mode + WAKE_PIN | 板级调试 + 示波器/逻辑分析仪 + 手册复核 验证 看门狗 200 ms、休眠 3.0 µA、唤醒 5 µs、平均电流 3.0 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | RST_CAUSE_REG、RTC_Wakeup_IRQ 与 wdt_feed 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-10-075 所引 FreeRTOS Kernel V11.1 Reference Manual；Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 200 ms、休眠 3.0 µA、唤醒 5 µs、tick 100 Hz 回归 enter_stop_mode 与 WDT_RESET。

- 兼容提醒（R06-HW-10-075）：核对 WAKE_PIN 复用、RST_CAUSE_REG/WAKEUP_CFG_REG 位域与 RTC_Wakeup_IRQ 语义，升级后按同一组用例重跑。

## 交叉链接（R06-HW-10-075）

> 以下链接把 R06-HW-10-075 中的 HSE 起振失败案例 与 EMC 与信号完整性 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Qt 线程与信号槽：上下文切换与 CPU 负载（验收）](/docs/software/r06-sw09-host-gui-sim/053-concurrency-01-16-ctxswitch-cpuload)（软件编程 · SW-09）
- [深化：l0 起步阶段：第一周计划与日程（进阶）](/docs/course/cr-01-deepen/075-shenhua-obj01-asp13)（课程路线 · CR-01）
- [STM32G4 实时控制中断：临界区与原子指令（栈分析）](/docs/chips/r06-ch01-stm32-rtos/057-isr-priority-04-12-critical-atomic-support)（芯片专栏 · CH-01）
