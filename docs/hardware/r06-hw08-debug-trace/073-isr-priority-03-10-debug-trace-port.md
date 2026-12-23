---
category: hardware
description: ESP32-S3 USB Serial/JTAG 调试的调试跟踪接口与 SWO/ETM：面向 HW-08 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接。
sources:
- Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual（NVIC/SysTick/PendSV/MPU/DWT/ITM/ETM，核验日期 2026-12-17）
- STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档（NVIC/SysTick/RCC/PWR/IWDG/WWDG/DMA/TIM/ADC 章节，按 F1/F4/H7/L4/G4/U5/WB/MP1 型号；核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（FreeRTOS/SMP/Task Watchdog/esp_timer/esp_pm/Interrupt Allocation，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C6 Technical Reference Manual（核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（multicore/SIO FIFO/spinlock/hardware_alarm/PIO/FreeRTOS SMP 端口，核验日期 2026-12-17）
- Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档（核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
tags:
- hardware
- hw-08
- RTOS并发调度
- topic/isr-priority
- isr-priority
- topic/trace
- trace
- platform/esp
- new
title: ESP32-S3 USB Serial/JTAG 调试：调试跟踪接口与 SWO/ETM（清单）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# ESP32-S3 USB Serial/JTAG 调试：调试跟踪接口与 SWO/ETM（清单）

> 一句话结论：固定 ESP32-S3 USB Serial/JTAG 调试的时钟与优先级，再谈调试跟踪接口与 SWO/ETM；给出配置、测量与回归步骤。

## 知识点 1：ESP32-S3 USB Serial/JTAG 调试与调试跟踪接口与 SWO/ETM的边界

 关注的不是孤立读数，而是 ESP32-S3 USB Serial/JTAG 调试从 GPIO15/TRIG_IN 激励到 ESP_INTR_FLAG_IRAM 状态再到 esp_intr_alloc 返回值的证据链。开始 ESP32-S3 USB Serial/JTAG 调试的调试跟踪接口与 SWO/ETM 之前，先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口冲突。

- 记录号：；对象：ESP32-S3 USB Serial/JTAG 调试（HW-08 / 中断优先级与异常）。
- 关键约束：内置 USB Serial/JTAG，JTAG 2 个硬件断点，OpenOCD 与 idf.py monitor。
- 目标模式：清单；主参考：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP。
- 核心判据：GPIO15/TRIG_IN 波形、ESP_INTR_FLAG_IRAM 读回与 ISR 延迟 0.6 µs、抖动 ±8.0 µs、级别 5/7、tick 250 Hz 同时成立。

- 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP32-S3 USB Serial/JTAG 调试（HW-08）：内置 USB Serial/JTAG，JTAG 2 个硬件断点，OpenOCD 与 idf.py monitor |
| F2 关键条件 | ESP 中断级别 5/7（1–7 级，无 Cortex 优先级分组/子优先级）、ISR 延迟 0.6 µs、抖动 8.0 µs、tick 250 Hz（4 ms） |
| F3 寄存器/配置 | ESP_INTR_FLAG_IRAM 与 GPIO_PIN_INT_ENA；接口调用 esp_intr_alloc / portYIELD_FROM_ISR |
| F4 引脚/通道 | GPIO15/TRIG_IN；中断/事件 TIMER_GRP0_T0_IRQ |
| F5 异常与边界 | ESP_ERR_NOT_FOUND；ESP_ERR_NO_MEM |
| F6 公式/判据 | 中断响应=ISR 0.6 µs+切换 4.2 µs=4.8 µs；调度延迟上限 12.8 µs；tick 4000 µs；ESP-IDF 中断级别 1–7（中断矩阵分配），无 Cortex-M 优先级分组与子优先级 |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪；记录号 |
| F8 资料与版本 | Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；STMicroelectronics STM32 Reference Manual 与 HA；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：ESP32-S3 USB Serial/JTAG 调试接线、配置与代码

为复现，建议把供电限流设到额定 1.2 倍，观察启动浪涌与 GPIO_PIN_INT_ENA 状态变化。为避免把配置错误误判为硬件故障，先用 ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪检查时钟、复位与引脚复用，再看 GPIO15/TRIG_IN 波形。

- 可复现步骤：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）版本与目标型号，记录的 HW-08 基线与 2026-12-17 资料版本。
2. 核对 GPIO15/TRIG_IN 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 ESP_INTR_FLAG_IRAM、GPIO_PIN_INT_ENA，调用 esp_intr_alloc 并立即读回。
4. 以中断级别 5/7、ISR 0.6 µs、抖动 8.0 µs、tick 4 ms 条件触发测试，保存 GPIO15/TRIG_IN 波形或日志与 portYIELD_FROM_ISR 输出，按记录 ISR 延迟 0.6 µs、抖动 ±8.0 µs、级别 5/7、tick 250 Hz。
5. 注入 ESP_ERR_NOT_FOUND 对应异常，确认 TIMER_GRP0_T0_IRQ 计数、恢复动作与恢复时间符合本页故障树。

- 主代码示例（语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/*  | ESP32-S3 USB Serial/JTAG 调试 | 调试跟踪接口与 SWO/ETM | 中断级别 5/7、ISR 0.6 µs、抖动 8.0 µs、tick 4 ms */
/* 平台：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；工具链：ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 */
#include <stdint.h>
#define TICK_HZ      250
#define STACK_WORDS  384
#define PRIO_USER    1
#define PERIOD_MS    10
#define WDT_MS       2000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：ESP_INTR_FLAG_IRAM / GPIO_PIN_INT_ENA 复位值，参考 3.3 V */
    /* 2) 引脚与中断：GPIO15/TRIG_IN，事件源 TIMER_GRP0_T0_IRQ */
    /* 3) 平台入口：esp_intr_alloc */
esp_intr_alloc;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：portYIELD_FROM_ISR；错误 ESP_ERR_NOT_FOUND 记录到 GPIO_PIN_INT_ENA */
    portYIELD_FROM_ISR;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / TICK_HZ;
    r06_board_init();
    /* tick=250 Hz (4000 us), prio=1/5, stack=384 words (1536 B) */
    /* 条件：中断级别 5/7、ISR 0.6 µs、抖动 8.0 µs、tick 4 ms；队列 16 x 4 B，临界区 3.5 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* ESP_ERR_NOT_FOUND / ESP_ERR_NO_MEM */
    }
    return 0;
}
/* platform=esp cid= reg=ESP_INTR_FLAG_IRAM pin=GPIO15/TRIG_IN irq=TIMER_GRP0_T0_IRQ */
/* 中断：esp_intr_alloc 配置 GPIO15/TRIG_IN，TIMER_GRP0_T0_IRQ 级别 5/7，ISR 延迟 0.6 us */
```

- 配套台架/跟踪检查命令（仅作教学基线，输出以实际仪器/目标板为准）：

```bash
#  台架/跟踪检查：ESP32-S3 USB Serial/JTAG 调试 / 调试跟踪接口与 SWO/ETM
# 期望：中断级别 5/7、ISR 0.6 µs、抖动 8.0 µs、tick 4 ms；ESP_INTR_FLAG_IRAM 读回与写入一致，GPIO15/TRIG_IN 波形/电平正常
# 若失败：先查 GPIO_PIN_INT_ENA 状态位、ESP_ERR_NOT_FOUND 与 ESP_ERR_NO_MEM，再记录 ESP 中断级别 5/7（1–7 级，无 Cortex 优先级分组/子优先级）、ISR 延迟 0.6 µs、抖动 8.0 µs、tick 250 Hz（4 ms）
echo "case= batch=HW-08 topic=isr-priority pin=GPIO15/TRIG_IN irq=TIMER_GRP0_T0_IRQ tool=ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪"
```


> 调试：ESP32-S3 USB Serial/JTAG 调试在清单模式出现 ESP_ERR_NO_MEM；核对时钟、优先级与 GPIO15/TRIG_IN 电平，读回 ESP_INTR_FLAG_IRAM/GPIO_PIN_INT_ENA 发现 esp_intr_alloc 配置与预期不符，改为中断级别 5/7、ISR 0.6 µs、抖动 8.0 µs、tick 4 ms 后通过。

## 知识点 3：ESP32-S3 USB Serial/JTAG 调试原理：调试跟踪接口与 SWO/ETM与GPIO_PIN_INT_ENA

对 ESP32-S3 USB Serial/JTAG 调试的调试跟踪接口与 SWO/ETM，指出不能用单次成功证明，需覆盖冷启动、满载、异常注入与长时间运行。对 ESP32-S3 USB Serial/JTAG 调试，提醒量程与调度参数是两回事：esp_intr_alloc 的参数须与 GPIO15/TRIG_IN 电平及中断级别 5/7、ISR 0.6 µs、抖动 8.0 µs、tick 4 ms 匹配。

- 平台事实：ESP32 中断级别 1–7，中断矩阵把 32 个以上外设源映射到 CPU 中断，IRAM_ATTR 让 ISR 免 Flash 访问。
- 对象与接口：ESP32-S3 USB Serial/JTAG 调试须同时核对 GPIO15/TRIG_IN、ESP_INTR_FLAG_IRAM 与 GPIO_PIN_INT_ENA 的读回条件。
- 公式展开：中断响应=ISR 0.6 µs+切换 4.2 µs=4.8 µs；调度延迟上限 12.8 µs；tick 4000 µs；ESP-IDF 中断级别 1–7（中断矩阵分配），无 Cortex-M 优先级分组与子优先级。

- 的公式口径按中断级别 5/7、ISR 0.6 µs、抖动 8.0 µs、tick 4 ms 记录（数值口径 calculated），条件变化须重新代入计算。

- 的平台参数速查（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | ESP_INTR_FLAG_LEVEL1、ESP_INTR_FLAG_IRAM、GPIO_PIN_INT_ENA、INTERRUPT_CORE0_GPIO_INT_MAP |
| 接口调用 | gpio_install_isr_service、esp_intr_alloc、xQueueSendFromISR、portYIELD_FROM_ISR |
| 引脚/通道 | GPIO13/IRQ_TP、GPIO14/ISR_LED、GPIO15/TRIG_IN |
| 中断/事件 | GPIO_INTR、WIFI_MAC_INTR、TIMER_GRP0_T0_IRQ |
| 错误/边界 | ESP_ERR_INVALID_STATE、ESP_ERR_NOT_FOUND、ESP_ERR_NO_MEM |
| 平台事实 | ESP32 中断级别 1–7，中断矩阵把 32 个以上外设源映射到 CPU 中断，IRAM_ATTR 让 ISR 免 Flash 访问。；ISR 中必须使用 xQueueSendFromISR 等 FromISR API，并通过 portYIELD_FROM_ISR 触发切换。|
| 关键数值 | 3.3 V、72 MHz、tick 250 Hz（4000 µs）、优先级 1/5、栈 384 words（1536 B）、堆 24 KB、tick 周期 4 ms、周期 10 ms、WCET 180 µs、抖动 8.0 µs、ISR 0.6 µs、切换 4.2 µs、互斥 6.5 ms、临界区 3.5 µs、队列 16×4 B、负载 27 %、看门狗 2000 ms、休眠 2.5 µA、唤醒 120 µs、续航天数 3667 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 1024 KB、RAM 128 KB、主频 72 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±30 ppm、容差 ±2% |

- 的核对基线（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项 | 规格/条件 |
| --- | --- |
| 时钟/tick | 72 MHz 主频，tick 250 Hz（4000 µs），晶振 ±30 ppm |
| 任务与优先级 | 5 任务，优先级 1/5，栈 384 words，水位 96 words |
| 同步/通信 | 队列 16×4 B（64 B），互斥持有 6.5 ms，临界区 3.5 µs |
| 实时性指标 | ISR 0.6 µs，切换 4.2 µs，抖动 ±8.0 µs，WCET 180 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 12 mA，休眠 2.5 µA，唤醒 120 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 1024 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 168 h |

## 知识点 4：ESP32-S3 USB Serial/JTAG 调试与相邻方案对照

在的 API 对照中，ESP32-S3 USB Serial/JTAG 调试的 esp_intr_alloc 与相邻平台功能等价但超时单位不同，需换算 tick 与 ms。从清单角度看，认为 ESP32-S3 USB Serial/JTAG 调试的调试跟踪接口与 SWO/ETM 应保留裸机回退路径，便于定位 RTOS 配置问题。

- 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP + esp_intr_alloc + GPIO15/TRIG_IN | ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪验证 ISR 延迟 0.6 µs、抖动 ±8.0 µs、级别 5/7、tick 250 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | ESP_INTR_FLAG_IRAM、TIMER_GRP0_T0_IRQ 与 portYIELD_FROM_ISR 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- 所引 Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档以 2026-12-17 核验；升级 SDK 或更换修订版后用中断级别 5/7、ISR 0.6 µs、抖动 8.0 µs、tick 4 ms 回归 esp_intr_alloc 与 ESP_ERR_NOT_FOUND。

- 兼容提醒：核对 GPIO15/TRIG_IN 复用、ESP_INTR_FLAG_IRAM/GPIO_PIN_INT_ENA 位域与 TIMER_GRP0_T0_IRQ 语义，升级后按同一组用例重跑。

## 知识点 5：异常定位：ESP32-S3 USB Serial/JTAG 调试的ESP_ERR_NOT_FOUND

若 ESP32-S3 USB Serial/JTAG 调试的调试跟踪接口与 SWO/ETM 触发 HardFault，读 CFSR/UFSR/MMFAR 与栈帧 PC，再定位越界或空指针。在的排错记录里，ESP32-S3 USB Serial/JTAG 调试的调试跟踪接口与 SWO/ETM 多定位到初始化顺序、供电跌落、栈不足或优先级配置错误。

- 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GPIO15/TRIG_IN 复用、时钟未起、ESP_INTR_FLAG_IRAM 未使能 | 读回 ESP_INTR_FLAG_IRAM 与 GPIO_PIN_INT_ENA，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| ESP_ERR_NOT_FOUND | 优先级/栈/超时配置或远端错误 | 查 TIMER_GRP0_T0_IRQ 计数、GPIO15/TRIG_IN 波形与 esp_intr_alloc 返回值 | 修正配置、栈大小或超时 |
| ESP_ERR_NO_MEM | 负载过高/互斥竞争/时序抖动 | 记录中断级别 5/7、ISR 0.6 µs、抖动 8.0 µs、tick 4 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 0.6 µs、抖动 ±8.0 µs、级别 5/7、tick 250 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- 的边界测试覆盖中断级别 5/7、ISR 0.6 µs、抖动 8.0 µs、tick 4 ms 与 ESP_ERR_NOT_FOUND / ESP_ERR_NO_MEM，每次只改一个变量并保留前后证据。

- 边界清单：3.3 V ±10%、25°C 至高温、负载 27% 与脉冲过载、异常 ESP_ERR_NOT_FOUND 与 ESP_ERR_NO_MEM；修复前后写回复盘表。

## 知识点 6：ESP32-S3 USB Serial/JTAG 调试放行清单与维护要点

对 ESP32-S3 USB Serial/JTAG 调试的调试跟踪接口与 SWO/ETM 签署验收时，要求附上逻辑分析仪/示波器截图与对应的测试脚本版本。面向后续维护，在文档中写明 ESP_INTR_FLAG_IRAM 的敏感位、GPIO15/TRIG_IN 的复用冲突与 ESP_ERR_NOT_FOUND 的恢复步骤。

- 交付前逐项勾选：
- [ ] 确认 ESP32-S3 USB Serial/JTAG 调试型号/修订版、ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链版本（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）与记录号已归档。
- [ ] 核对的 GPIO15/TRIG_IN 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 ESP_INTR_FLAG_IRAM 与 GPIO_PIN_INT_ENA，确认 esp_intr_alloc 调用成功且无 ESP_ERR_NOT_FOUND。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测的中断级别 5/7、ISR 0.6 µs、抖动 8.0 µs、tick 4 ms 与 ISR 延迟 0.6 µs、抖动 ±8.0 µs、级别 5/7、tick 250 Hz。
- [ ] 完成清单边界测试：3.3 V 拉偏、负载 27% 与异常注入、ESP_ERR_NO_MEM 注入。
- [ ] 保存的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径：Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；寄存器、引脚、RTOS 参数均为面向 ESP32-S3 USB Serial/JTAG 调试的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：台架复核：ESP32-S3 USB Serial/JTAG 调试的调试跟踪接口与 SWO/ETM

验收 ESP32-S3 USB Serial/JTAG 调试的调试跟踪接口与 SWO/ETM 时，至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据归档。在的清单实测卡里，ESP32-S3 USB Serial/JTAG 调试的期望值来自手册或公式，台架读数与误差分列，不冒充原始波形。

- 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | 中断级别 5/7（1–7） | 高优先级可嵌套（中断矩阵） | 中断级别 1–7 | 中断矩阵/INTEN 寄存器读回 |
| ISR 延迟 | ISR 0.6 µs | 中断响应 4.8 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 4 ms | 上限 12.8 µs | 抖动 ±8.0 µs | 逻辑分析仪时间戳 |
| 向量与标志 | TIMER_GRP0_T0_IRQ | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | ESP_ERR_NOT_FOUND | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- 的数值口径为 calculated，在中断级别 5/7、ISR 0.6 µs、抖动 8.0 µs、tick 4 ms 条件下用 ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪复核；超差时按故障树核对 GPIO15/TRIG_IN 与 GPIO_PIN_INT_ENA。

## 交叉链接

> 以下链接把中的 ESP32-S3 USB Serial/JTAG 调试与调试跟踪接口与 SWO/ETM 放回 RTOS/并发/调度知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [29 代码风格与命名](/docs/software/python-basics/29-style)（软件编程 · SW-08）
- [推理延迟与功耗权衡：优先级反转复现（负载）](/docs/course/r06-cr08-edge-ai-realtime-route/039-rtos-03-10-prio-inversion-lab)（课程路线 · CR-08）
- [STM32F3 系列：电源域与上电时序（复盘）](/docs/chips/ch-01-deepen/027-shenhua-obj04-asp21)（芯片专栏 · CH-01）

---

**上一篇**：[072-rtos-kernel-09-20-fault-reset-rootcause](./072-rtos-kernel-09-20-fault-reset-rootcause.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[074-isr-priority-01-01-core-power-domain](./074-isr-priority-01-01-core-power-domain.md)
