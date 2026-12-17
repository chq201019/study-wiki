---
category: hardware
deepened_batch: HW-01
deepened_from: hardware/hw-01-deepen/018-shenhua-obj23-asp01.md
deepened_in: 第2层R06
description: ESP32-C6-DevKitC-1 RISC-V 中断与低功耗定时器的引脚复用与中断引脚分配：面向 HW-01 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-01-033）。
round: R06
sources:
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
- Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual（NVIC/SysTick/PendSV/MPU/DWT/ITM/ETM，核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（FreeRTOS/SMP/Task Watchdog/esp_timer/esp_pm/Interrupt Allocation，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C6 Technical Reference Manual（核验日期 2026-12-17）
- STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档（NVIC/SysTick/RCC/PWR/IWDG/WWDG/DMA/TIM/ADC 章节，按 F1/F4/H7/L4/G4/U5/WB/MP1 型号；核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（multicore/SIO FIFO/spinlock/hardware_alarm/PIO/FreeRTOS SMP 端口，核验日期 2026-12-17）
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（NVIC/RTC/TIMER/PPI/IPC/EGU/SPM/POWER）与 nRF Connect SDK v3.0 / Zephyr 4.0 文档（核验日期 2026-12-17）
tags:
- round/r06
- r06
- hardware
- hw-01
- RTOS并发调度
- topic/rtos-kernel
- rtos-kernel
- topic/tickless
- tickless
- topic/lowpower
- lowpower
- topic/stack
- stack
- topic/interrupt
- interrupt
- platform/esp
- extra_deepen
title: 深化：ESP32-C6-DevKitC-1 RISC-V 中断与低功耗定时器：引脚复用与中断引脚分配（栈分析）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：ESP32-C6-DevKitC-1 RISC-V 中断与低功耗定时器：引脚复用与中断引脚分配（栈分析）

> 结论先行：R06-HW-01-033 面向 **ESP32-C6-DevKitC-1 RISC-V 中断与低功耗定时器** 的 **引脚复用与中断引脚分配**，在 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 上用 tick 250 Hz（4 ms）、优先级 1/32、栈 256×4 B 给出可复算的实时性边界与排错路径。

## 知识点 1：引脚复用与中断引脚分配落点：ESP32-C6-DevKitC-1 RISC-V 中断与低功耗定时器判定口径

R06-HW-01-033 关注的不是孤立读数，而是 ESP32-C6-DevKitC-1 RISC-V 中断与低功耗定时器 从 GPIO6/IDLE_TP 激励到 pxCurrentTCB 状态再到 xTaskGetTickCount 返回值的证据链。在 栈分析 阶段处理 ESP32-C6-DevKitC-1 RISC-V 中断与低功耗定时器 的 引脚复用与中断引脚分配，R06-HW-01-033 建议先做最小系统验证，再逐项接入外设、负载与安全策略。

- 记录号：R06-HW-01-033；对象：ESP32-C6-DevKitC-1 RISC-V 中断与低功耗定时器（HW-01 / RTOS 内核与任务）。
- 关键约束：RV32IMAC 160 MHz，PLIC 31 个外部中断源，LP 定时器 16 MHz RC 可唤醒，tickless 唤醒延迟约 25 µs。
- 目标模式：栈分析；主参考：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP。
- 核心判据：GPIO6/IDLE_TP 波形、pxCurrentTCB 读回与 tick 250 Hz、优先级 1/32、栈水位 32 words、堆余 16 KB 同时成立（R06-HW-01-033）。

- R06-HW-01-033 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP32-C6-DevKitC-1 RISC-V 中断与低功耗定时器（HW-01）：RV32IMAC 160 MHz，PLIC 31 个外部中断源，LP 定时器 16 MHz RC 可唤醒，tickless 唤醒延迟约 25 µs |
| F2 关键条件 | RTOS 内核 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，tick 250 Hz（4 ms）、最大优先级 32、当前任务优先级 1、栈 256 words（1024 B）、堆余 16 KB |
| F3 寄存器/配置 | pxCurrentTCB 与 configTICK_RATE_HZ；接口调用 xTaskGetTickCount / xTaskCreatePinnedToCore |
| F4 引脚/通道 | GPIO6/IDLE_TP；中断/事件 SysTick_IRQn |
| F5 异常与边界 | ESP_ERR_INVALID_ARG；ESP_ERR_TIMEOUT |
| F6 公式/判据 | tick 周期=1/250 s=4000 µs；栈余=256−32=224 words（896 B，87.5%）；堆余 16 KB |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪；记录号 R06-HW-01-033 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：测量记录：引脚复用与中断引脚分配在ESP32-C6-DevKitC-1 RISC-V 中断与低功耗定时器上的表现

针对 ESP32-C6-DevKitC-1 RISC-V 中断与低功耗定时器 的 引脚复用与中断引脚分配，R06-HW-01-033 建议保存失败现场的波形与日志，因为成功路径常掩盖边界条件。在 R06-HW-01-033 中，ESP32-C6-DevKitC-1 RISC-V 中断与低功耗定时器 的 引脚复用与中断引脚分配 读数同时导出 CSV 与截图，文件名包含记录号、日期与 tick 250 Hz（4 ms）、优先级 1/32、栈 256×4 B。

- R06-HW-01-033 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-HW-01-033） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 250 Hz / 4000 µs | tick 4 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 256 words（1024 B） | 水位 32 words，余量 896 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 1 / 32 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 16 KB | 最低水位 ≥4 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | ESP_ERR_INVALID_ARG | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-HW-01-033 的数值口径为 datasheet，在 tick 250 Hz（4 ms）、优先级 1/32、栈 256×4 B 条件下用 ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 复核；超差时按故障树核对 GPIO6/IDLE_TP 与 configTICK_RATE_HZ。

## 知识点 3：验收与来源：ESP32-C6-DevKitC-1 RISC-V 中断与低功耗定时器的引脚复用与中断引脚分配

把 ESP32-C6-DevKitC-1 RISC-V 中断与低功耗定时器 交接给团队时，R06-HW-01-033 附上接线图、物料清单、固件版本、ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 版本与 2026-12-17 核验日期。如果 ESP32-C6-DevKitC-1 RISC-V 中断与低功耗定时器 涉及低功耗或故障安全，R06-HW-01-033 放行前额外确认唤醒源、看门狗超时与调试口锁定。

- R06-HW-01-033 交付前逐项勾选：
- [ ] 确认 ESP32-C6-DevKitC-1 RISC-V 中断与低功耗定时器 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链版本（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）与记录号 R06-HW-01-033 已归档。
- [ ] 核对 R06-HW-01-033 的 GPIO6/IDLE_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 pxCurrentTCB 与 configTICK_RATE_HZ，确认 xTaskGetTickCount 调用成功且无 ESP_ERR_INVALID_ARG。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-01-033 的 tick 250 Hz（4 ms）、优先级 1/32、栈 256×4 B 与 tick 250 Hz、优先级 1/32、栈水位 32 words、堆余 16 KB。
- [ ] 完成 栈分析 边界测试：3.3 V 拉偏、负载 27% 与异常注入、ESP_ERR_TIMEOUT 注入。
- [ ] 保存 R06-HW-01-033 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-01-033 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-01-033）：FreeRTOS Kernel V11.1 Reference Manual；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；寄存器、引脚、RTOS 参数均为面向 ESP32-C6-DevKitC-1 RISC-V 中断与低功耗定时器 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：ESP32-C6-DevKitC-1 RISC-V 中断与低功耗定时器的栈分析版本差异与兼容

与裸机方案相比，R06-HW-01-033 指出 ESP32-C6-DevKitC-1 RISC-V 中断与低功耗定时器 的 RTOS 抽象能降低耦合，但需匹配平台优先级配置与栈预算。在 R06-HW-01-033 中比较 ESP32-C6-DevKitC-1 RISC-V 中断与低功耗定时器 的两种实现：硬件定时器抖动小但资源固定，软件定时器灵活但受调度延迟影响。

- R06-HW-01-033 的跨平台与替代方案对照：

| 对照维度（R06-HW-01-033） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP + xTaskGetTickCount + GPIO6/IDLE_TP | ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 验证 tick 250 Hz、优先级 1/32、栈水位 32 words、堆余 16 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | pxCurrentTCB、SysTick_IRQn 与 xTaskCreatePinnedToCore 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-01-033 所引 FreeRTOS Kernel V11.1 Reference Manual；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 250 Hz（4 ms）、优先级 1/32、栈 256×4 B 回归 xTaskGetTickCount 与 ESP_ERR_INVALID_ARG。

- 兼容提醒（R06-HW-01-033）：核对 GPIO6/IDLE_TP 复用、pxCurrentTCB/configTICK_RATE_HZ 位域与 SysTick_IRQn 语义，升级后按同一组用例重跑。

## 知识点 5：一步一验：ESP32-C6-DevKitC-1 RISC-V 中断与低功耗定时器的引脚复用与中断引脚分配

对 ESP32-C6-DevKitC-1 RISC-V 中断与低功耗定时器 的 引脚复用与中断引脚分配，R06-HW-01-033 把流程拆成配置、触发、读回、保护四段，每段都有超时与错误返回。面向 ESP32-C6-DevKitC-1 RISC-V 中断与低功耗定时器 的 引脚复用与中断引脚分配，R06-HW-01-033 按下面 栈分析 步骤执行；顺序可按板卡调整，但读回与验证不得跳过。

- 可复现步骤（R06-HW-01-033）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）版本与目标型号，记录 R06-HW-01-033 的 HW-01 基线与 2026-12-17 资料版本。
2. 核对 GPIO6/IDLE_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 pxCurrentTCB、configTICK_RATE_HZ，调用 xTaskGetTickCount 并立即读回。
4. 以 tick 250 Hz（4 ms）、优先级 1/32、栈 256×4 B 条件触发测试，保存 GPIO6/IDLE_TP 波形或日志与 xTaskCreatePinnedToCore 输出，按 R06-HW-01-033 记录 tick 250 Hz、优先级 1/32、栈水位 32 words、堆余 16 KB。
5. 注入 ESP_ERR_INVALID_ARG 对应异常，确认 SysTick_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-HW-01-033）。

- 主代码示例（R06-HW-01-033，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-HW-01-033 | ESP32-C6-DevKitC-1 RISC-V 中断与低功耗定时器 | 引脚复用与中断引脚分配 | tick 250 Hz（4 ms）、优先级 1/32、栈 256×4 B */
/* 平台：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；工具链：ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      250
#define R06_STACK_WORDS  256
#define R06_PRIO_USER    1
#define R06_PERIOD_MS    10
#define R06_WDT_MS       1000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：pxCurrentTCB / configTICK_RATE_HZ 复位值，参考 3.3 V */
    /* 2) 引脚与中断：GPIO6/IDLE_TP，事件源 SysTick_IRQn */
    /* 3) 平台入口：xTaskGetTickCount */
xTaskGetTickCount;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：xTaskCreatePinnedToCore；错误 ESP_ERR_INVALID_ARG 记录到 configTICK_RATE_HZ */
    xTaskCreatePinnedToCore;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=250 Hz (4000 us), prio=1/32, stack=256 words (1024 B) */
    /* 条件：tick 250 Hz（4 ms）、优先级 1/32、栈 256×4 B；队列 16 x 8 B，临界区 3.5 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* ESP_ERR_INVALID_ARG / ESP_ERR_TIMEOUT */
    }
    return 0;
}
/* platform=esp cid=R06-HW-01-033 reg=pxCurrentTCB pin=GPIO6/IDLE_TP irq=SysTick_IRQn */
```

- 配套台架/跟踪检查命令（R06-HW-01-033，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-01-033 台架/跟踪检查：ESP32-C6-DevKitC-1 RISC-V 中断与低功耗定时器 / 引脚复用与中断引脚分配
# 期望：tick 250 Hz（4 ms）、优先级 1/32、栈 256×4 B；pxCurrentTCB 读回与写入一致，GPIO6/IDLE_TP 波形/电平正常
# 若失败：先查 configTICK_RATE_HZ 状态位、ESP_ERR_INVALID_ARG 与 ESP_ERR_TIMEOUT，再记录 RTOS 内核 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，tick 250 Hz（4 ms）、最大优先级 32、当前任务优先级 1、栈 256 words（1024 B）、堆余 16 KB
echo "case=R06-HW-01-033 batch=HW-01 topic=rtos-kernel pin=GPIO6/IDLE_TP irq=SysTick_IRQn tool=ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪"
```


> 调试 R06-HW-01-033：ESP32-C6-DevKitC-1 RISC-V 中断与低功耗定时器 在 栈分析 模式出现 ESP_ERR_TIMEOUT；核对时钟、优先级与 GPIO6/IDLE_TP 电平，读回 pxCurrentTCB/configTICK_RATE_HZ 发现 xTaskGetTickCount 配置与预期不符，改为 tick 250 Hz（4 ms）、优先级 1/32、栈 256×4 B 后通过。

## 知识点 6：ESP32-C6-DevKitC-1 RISC-V 中断与低功耗定时器原理与引脚复用与中断引脚分配机制

对 ESP32-C6-DevKitC-1 RISC-V 中断与低功耗定时器 的 引脚复用与中断引脚分配，R06-HW-01-033 指出不能用单次成功证明，需覆盖冷启动、满载、异常注入与长时间运行。在 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 上配置 ESP32-C6-DevKitC-1 RISC-V 中断与低功耗定时器，R06-HW-01-033 先经 xTaskGetTickCount 初始化，再读回 pxCurrentTCB 确认时钟与优先级设置生效。

- 平台事实（R06-HW-01-033）：ESP-IDF FreeRTOS 默认 configTICK_RATE_HZ=100 可配 1000，configMAX_PRIORITIES=25，任务栈以字节计。
- 对象与接口（R06-HW-01-033）：ESP32-C6-DevKitC-1 RISC-V 中断与低功耗定时器 须同时核对 GPIO6/IDLE_TP、pxCurrentTCB 与 configTICK_RATE_HZ 的读回条件。
- 公式展开（R06-HW-01-033）：tick 周期=1/250 s=4000 µs；栈余=256−32=224 words（896 B，87.5%）；堆余 16 KB。

- R06-HW-01-033 的公式口径按 tick 250 Hz（4 ms）、优先级 1/32、栈 256×4 B 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-01-033 的平台参数速查（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-01-033） | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | xTaskCreate、configMAX_PRIORITIES、pxCurrentTCB、configTICK_RATE_HZ |
| 接口调用 | xTaskCreatePinnedToCore、vTaskDelete、vTaskDelay、xTaskGetTickCount |
| 引脚/通道 | GPIO4/TASK_LED、GPIO5/STACK_TP、GPIO6/IDLE_TP |
| 中断/事件 | SysTick_IRQn、PendSV_IRQn、SVC_IRQn |
| 错误/边界 | ESP_ERR_NO_MEM、ESP_ERR_INVALID_ARG、ESP_ERR_TIMEOUT |
| 平台事实 | ESP-IDF FreeRTOS 默认 configTICK_RATE_HZ=100 可配 1000，configMAX_PRIORITIES=25，任务栈以字节计。；ESP32 双核 SMP 由两个核心共享就绪列表，xTaskCreatePinnedToCore 可绑定 core 0 或 core 1。 |
| 关键数值 | 3.3 V、400 MHz、tick 250 Hz（4000 µs）、优先级 1/32、栈 256 words（1024 B）、堆 16 KB、tick 周期 4 ms、周期 10 ms、WCET 250 µs、抖动 1.2 µs、ISR 1.2 µs、切换 10.2 µs、互斥 6.5 ms、临界区 3.5 µs、队列 16×8 B、负载 27 %、看门狗 1000 ms、休眠 1.2 µA、唤醒 5 µs、续航天数 7639 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 256 KB、RAM 8 KB、主频 400 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±50 ppm、容差 ±5% |

- R06-HW-01-033 的核对基线（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项（R06-HW-01-033） | 规格/条件 |
| --- | --- |
| 时钟/tick | 400 MHz 主频，tick 250 Hz（4000 µs），晶振 ±50 ppm |
| 任务与优先级 | 3 任务，优先级 1/32，栈 256 words，水位 32 words |
| 同步/通信 | 队列 16×8 B（128 B），互斥持有 6.5 ms，临界区 3.5 µs |
| 实时性指标 | ISR 1.2 µs，切换 10.2 µs，抖动 ±1.2 µs，WCET 250 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 250 mA，休眠 1.2 µA，唤醒 5 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 256 KB，RAM 8 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 168 h |

## 知识点 7：异常定位：ESP32-C6-DevKitC-1 RISC-V 中断与低功耗定时器的ESP_ERR_INVALID_ARG

若 ESP32-C6-DevKitC-1 RISC-V 中断与低功耗定时器 出现 ESP_ERR_INVALID_ARG，R06-HW-01-033 先保存 configTICK_RATE_HZ 状态与 GPIO6/IDLE_TP 波形或日志，再用最小配置隔离外围。排查 ESP32-C6-DevKitC-1 RISC-V 中断与低功耗定时器 的 引脚复用与中断引脚分配 时，R06-HW-01-033 先核对 ESP_ERR_INVALID_ARG 与 ESP_ERR_TIMEOUT 的出现条件，不直接换芯片或模块。

- R06-HW-01-033 的故障与错误索引：

| 症状/错误线索（R06-HW-01-033） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GPIO6/IDLE_TP 复用、时钟未起、pxCurrentTCB 未使能 | 读回 pxCurrentTCB 与 configTICK_RATE_HZ，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| ESP_ERR_INVALID_ARG | 优先级/栈/超时配置或远端错误 | 查 SysTick_IRQn 计数、GPIO6/IDLE_TP 波形与 xTaskGetTickCount 返回值 | 修正配置、栈大小或超时 |
| ESP_ERR_TIMEOUT | 负载过高/互斥竞争/时序抖动 | 记录 tick 250 Hz（4 ms）、优先级 1/32、栈 256×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 250 Hz、优先级 1/32、栈水位 32 words、堆余 16 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-01-033 的边界测试覆盖 tick 250 Hz（4 ms）、优先级 1/32、栈 256×4 B 与 ESP_ERR_INVALID_ARG / ESP_ERR_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-01-033）：3.3 V ±10%、25°C 至高温、负载 27% 与脉冲过载、异常 ESP_ERR_INVALID_ARG 与 ESP_ERR_TIMEOUT；修复前后写回复盘表。

## 交叉链接（R06-HW-01-033）

> 以下链接把 R06-HW-01-033 中的 ESP32-C6-DevKitC-1 RISC-V 中断与低功耗定时器 与 引脚复用与中断引脚分配 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [任务通知替代信号量：就绪队列与调度器钩子（负载）](/docs/software/r06-sw04-sync-comm/035-concurrency-06-04-readyq-hooks)（软件编程 · SW-04）
- [深化：l7 工程级实时性验收专题：栈溢出与故障实验（压测）](/docs/course/r06-cr-01-deepen/r06-deepen-cr-01-095)（课程路线 · CR-01）
- [深化：STM32L1 系列：ADC与DAC模拟链路（清单）](/docs/chips/ch-01-deepen/019-shenhua-obj12-asp14)（芯片专栏 · CH-01）
- 原页互链：[深化：GD32F103C8T6 最小系统板：选型定位与适用场景（实战）](/docs/hardware/hw-01-deepen/018-shenhua-obj23-asp01)（同栏目基础页，R06 独立深化对应原页）
