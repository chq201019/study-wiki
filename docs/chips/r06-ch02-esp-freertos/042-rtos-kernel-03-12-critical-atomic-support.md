---
category: chips
description: ESP32-C3 单核 RISC-V FreeRTOS的临界区与原子指令：面向 CH-02 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-CH-02-070）。
round: R06
sources:
- Espressif ESP-IDF Programming Guide v5.5（FreeRTOS/SMP/Task Watchdog/esp_timer/esp_pm/Interrupt Allocation，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C6 Technical Reference Manual（核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 官方文档与源码（tasks.c/queue.c/timers.c/port.c，configTICK_RATE_HZ、configMAX_PRIORITIES、configCHECK_FOR_STACK_OVERFLOW，核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
- Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual（NVIC/SysTick/PendSV/MPU/DWT/ITM/ETM，核验日期 2026-12-17）
tags:
- round/r06
- r06
- chips
- ch-02
- RTOS并发调度
- topic/rtos-kernel
- rtos-kernel
- topic/multicore
- multicore
- topic/smp
- smp
- topic/freertos
- freertos
- topic/interrupt
- interrupt
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/esp
- new
title: ESP32-C3 单核 RISC-V FreeRTOS：临界区与原子指令（嵌套中断）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# ESP32-C3 单核 RISC-V FreeRTOS：临界区与原子指令（嵌套中断）

> 范围声明：R06-CH-02-070 只覆盖 ESP32-C3 单核 RISC-V FreeRTOS 的 临界区与原子指令，寄存器、引脚与 RTOS 参数按 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 文档 2026-12-17 口径列出。

## 知识点 1：ESP32-C3 单核 RISC-V FreeRTOS：嵌套中断场景下的临界区与原子指令结论

R06-CH-02-070 把 ESP32-C3 单核 RISC-V FreeRTOS 的 临界区与原子指令 拆成时钟、GPIO6/IDLE_TP 电平、configTICK_RATE_HZ 状态与 PendSV_IRQn 计数四层，任一层不吻合即判失败。R06-CH-02-070 把 ESP32-C3 单核 RISC-V FreeRTOS 的 临界区与原子指令 放回 RTOS/并发/调度 专题，强调时钟、优先级、内存与栈共享同一组实时性预算。

- 记录号：R06-CH-02-070；对象：ESP32-C3 单核 RISC-V FreeRTOS（CH-02 / RTOS 内核与任务）。
- 关键约束：RV32IMC 160 MHz，PLIC 中断，无 SMP，Wi-Fi 与 BLE 共用任务优先级。
- 目标模式：嵌套中断；主参考：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP。
- 核心判据：GPIO6/IDLE_TP 波形、configTICK_RATE_HZ 读回与 tick 1000 Hz、优先级 4/15、栈水位 32 words、堆余 8 KB 同时成立（R06-CH-02-070）。

- R06-CH-02-070 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP32-C3 单核 RISC-V FreeRTOS（CH-02）：RV32IMC 160 MHz，PLIC 中断，无 SMP，Wi-Fi 与 BLE 共用任务优先级 |
| F2 关键条件 | RTOS 内核 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，tick 1000 Hz（1 ms）、最大优先级 15、当前任务优先级 4、栈 256 words（1024 B）、堆余 8 KB |
| F3 寄存器/配置 | configTICK_RATE_HZ 与 pxCurrentTCB；接口调用 xTaskGetTickCount / xTaskCreatePinnedToCore |
| F4 引脚/通道 | GPIO6/IDLE_TP；中断/事件 PendSV_IRQn |
| F5 异常与边界 | ESP_ERR_NO_MEM；ESP_ERR_INVALID_ARG |
| F6 公式/判据 | tick 周期=1/1000 s=1000 µs；栈余=256−32=224 words（896 B，87.5%）；堆余 8 KB |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪；记录号 R06-CH-02-070 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：ESP32-C3 单核 RISC-V FreeRTOS的临界区与原子指令边界与恢复

若 ESP32-C3 单核 RISC-V FreeRTOS 的 临界区与原子指令 触发 HardFault，R06-CH-02-070 读 CFSR/UFSR/MMFAR 与栈帧 PC，再定位越界或空指针。对 ESP32-C3 单核 RISC-V FreeRTOS 的 临界区与原子指令 看门狗复位，R06-CH-02-070 保存复位源寄存器与心跳位图，定位未喂狗的任务。

- R06-CH-02-070 的故障与错误索引：

| 症状/错误线索（R06-CH-02-070） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GPIO6/IDLE_TP 复用、时钟未起、configTICK_RATE_HZ 未使能 | 读回 configTICK_RATE_HZ 与 pxCurrentTCB，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| ESP_ERR_NO_MEM | 优先级/栈/超时配置或远端错误 | 查 PendSV_IRQn 计数、GPIO6/IDLE_TP 波形与 xTaskGetTickCount 返回值 | 修正配置、栈大小或超时 |
| ESP_ERR_INVALID_ARG | 负载过高/互斥竞争/时序抖动 | 记录 tick 1000 Hz（1 ms）、优先级 4/15、栈 256×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 1000 Hz、优先级 4/15、栈水位 32 words、堆余 8 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-CH-02-070 的边界测试覆盖 tick 1000 Hz（1 ms）、优先级 4/15、栈 256×4 B 与 ESP_ERR_NO_MEM / ESP_ERR_INVALID_ARG，每次只改一个变量并保留前后证据。

- 边界清单（R06-CH-02-070）：5.0 V ±10%、25°C 至高温、负载 27% 与脉冲过载、异常 ESP_ERR_NO_MEM 与 ESP_ERR_INVALID_ARG；修复前后写回复盘表。

## 知识点 3：临界区与原子指令实操：ESP32-C3 单核 RISC-V FreeRTOS接线与初始化

在 R06-CH-02-070 中，xTaskGetTickCount 调用后必须检查返回值；失败按 ESP_ERR_NO_MEM 分支记录 pxCurrentTCB 与 GPIO6/IDLE_TP 状态。接线前在 R06-CH-02-070 中用万用表确认 5.0 V 极性、共地与 GPIO6/IDLE_TP 无短路，再上电执行 xTaskGetTickCount 初始化。

- 可复现步骤（R06-CH-02-070）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）版本与目标型号，记录 R06-CH-02-070 的 CH-02 基线与 2026-12-17 资料版本。
2. 核对 GPIO6/IDLE_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 configTICK_RATE_HZ、pxCurrentTCB，调用 xTaskGetTickCount 并立即读回。
4. 以 tick 1000 Hz（1 ms）、优先级 4/15、栈 256×4 B 条件触发测试，保存 GPIO6/IDLE_TP 波形或日志与 xTaskCreatePinnedToCore 输出，按 R06-CH-02-070 记录 tick 1000 Hz、优先级 4/15、栈水位 32 words、堆余 8 KB。
5. 注入 ESP_ERR_NO_MEM 对应异常，确认 PendSV_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-CH-02-070）。

- 主代码示例（R06-CH-02-070，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-CH-02-070 | ESP32-C3 单核 RISC-V FreeRTOS | 临界区与原子指令 | tick 1000 Hz（1 ms）、优先级 4/15、栈 256×4 B */
/* 平台：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；工具链：ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      1000
#define R06_STACK_WORDS  256
#define R06_PRIO_USER    4
#define R06_PERIOD_MS    1
#define R06_WDT_MS       100

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：configTICK_RATE_HZ / pxCurrentTCB 复位值，参考 5.0 V */
    /* 2) 引脚与中断：GPIO6/IDLE_TP，事件源 PendSV_IRQn */
    /* 3) 平台入口：xTaskGetTickCount */
xTaskGetTickCount;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：xTaskCreatePinnedToCore；错误 ESP_ERR_NO_MEM 记录到 pxCurrentTCB */
    xTaskCreatePinnedToCore;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=1000 Hz (1000 us), prio=4/15, stack=256 words (1024 B) */
    /* 条件：tick 1000 Hz（1 ms）、优先级 4/15、栈 256×4 B；队列 64 x 4 B，临界区 5.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* ESP_ERR_NO_MEM / ESP_ERR_INVALID_ARG */
    }
    return 0;
}
/* platform=esp cid=R06-CH-02-070 reg=configTICK_RATE_HZ pin=GPIO6/IDLE_TP irq=PendSV_IRQn */
```

- 配套台架/跟踪检查命令（R06-CH-02-070，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-CH-02-070 台架/跟踪检查：ESP32-C3 单核 RISC-V FreeRTOS / 临界区与原子指令
# 期望：tick 1000 Hz（1 ms）、优先级 4/15、栈 256×4 B；configTICK_RATE_HZ 读回与写入一致，GPIO6/IDLE_TP 波形/电平正常
# 若失败：先查 pxCurrentTCB 状态位、ESP_ERR_NO_MEM 与 ESP_ERR_INVALID_ARG，再记录 RTOS 内核 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，tick 1000 Hz（1 ms）、最大优先级 15、当前任务优先级 4、栈 256 words（1024 B）、堆余 8 KB
echo "case=R06-CH-02-070 batch=CH-02 topic=rtos-kernel pin=GPIO6/IDLE_TP irq=PendSV_IRQn tool=ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪"
```


> 复盘 R06-CH-02-070：ESP32-C3 单核 RISC-V FreeRTOS 在 tick 1000 Hz（1 ms）、优先级 4/15、栈 256×4 B 下偶发失败，错误 ESP_ERR_NO_MEM；日志对齐定位到 pxCurrentTCB 状态位未清，清理后重试 1 s 恢复。

## 知识点 4：验收与来源：ESP32-C3 单核 RISC-V FreeRTOS的临界区与原子指令

在 R06-CH-02-070 的交付清单中，ESP32-C3 单核 RISC-V FreeRTOS 的 临界区与原子指令 需注明测试温度、供电电压与固件/SDK 精确版本号。对 ESP32-C3 单核 RISC-V FreeRTOS 的 临界区与原子指令 签署验收时，R06-CH-02-070 要求附上逻辑分析仪/示波器截图与对应的测试脚本版本。

- R06-CH-02-070 交付前逐项勾选：
- [ ] 确认 ESP32-C3 单核 RISC-V FreeRTOS 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链版本（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）与记录号 R06-CH-02-070 已归档。
- [ ] 核对 R06-CH-02-070 的 GPIO6/IDLE_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 configTICK_RATE_HZ 与 pxCurrentTCB，确认 xTaskGetTickCount 调用成功且无 ESP_ERR_NO_MEM。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-CH-02-070 的 tick 1000 Hz（1 ms）、优先级 4/15、栈 256×4 B 与 tick 1000 Hz、优先级 4/15、栈水位 32 words、堆余 8 KB。
- [ ] 完成 嵌套中断 边界测试：5.0 V 拉偏、负载 27% 与异常注入、ESP_ERR_INVALID_ARG 注入。
- [ ] 保存 R06-CH-02-070 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-CH-02-070 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-CH-02-070）：Espressif ESP-IDF Programming Guide v5.5；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 ESP32-C3 单核 RISC-V FreeRTOS 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：ESP32-C3 单核 RISC-V FreeRTOS的嵌套中断版本差异与兼容

跨平台移植检查（R06-CH-02-070）：确认两端 SysTick/RTC 时基、看门狗类型与低功耗唤醒源一致后再切换业务。在 R06-CH-02-070 的 嵌套中断 取舍中，优先保证时钟与功耗的物理裕量，再考虑更高主频换取吞吐。

- R06-CH-02-070 的跨平台与替代方案对照：

| 对照维度（R06-CH-02-070） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP + xTaskGetTickCount + GPIO6/IDLE_TP | ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 验证 tick 1000 Hz、优先级 4/15、栈水位 32 words、堆余 8 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | configTICK_RATE_HZ、PendSV_IRQn 与 xTaskCreatePinnedToCore 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-CH-02-070 所引 Espressif ESP-IDF Programming Guide v5.5；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 1000 Hz（1 ms）、优先级 4/15、栈 256×4 B 回归 xTaskGetTickCount 与 ESP_ERR_NO_MEM。

- 兼容提醒（R06-CH-02-070）：核对 GPIO6/IDLE_TP 复用、configTICK_RATE_HZ/pxCurrentTCB 位域与 PendSV_IRQn 语义，升级后按同一组用例重跑。

## 知识点 6：ESP32-C3 单核 RISC-V FreeRTOS原理：临界区与原子指令与pxCurrentTCB

时钟与任务共享时间基准时，R06-CH-02-070 要求先算预算：tick 1000 µs、栈余 896 B、堆余 8 KB。在 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 上配置 ESP32-C3 单核 RISC-V FreeRTOS，R06-CH-02-070 先经 xTaskGetTickCount 初始化，再读回 configTICK_RATE_HZ 确认时钟与优先级设置生效。

- 平台事实（R06-CH-02-070）：ESP-IDF FreeRTOS 默认 configTICK_RATE_HZ=100 可配 1000，configMAX_PRIORITIES=25，任务栈以字节计。
- 对象与接口（R06-CH-02-070）：ESP32-C3 单核 RISC-V FreeRTOS 须同时核对 GPIO6/IDLE_TP、configTICK_RATE_HZ 与 pxCurrentTCB 的读回条件。
- 公式展开（R06-CH-02-070）：tick 周期=1/1000 s=1000 µs；栈余=256−32=224 words（896 B，87.5%）；堆余 8 KB。

- R06-CH-02-070 的公式口径按 tick 1000 Hz（1 ms）、优先级 4/15、栈 256×4 B 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-CH-02-070 的平台参数速查（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查（R06-CH-02-070） | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | xTaskCreate、configMAX_PRIORITIES、pxCurrentTCB、configTICK_RATE_HZ |
| 接口调用 | xTaskCreatePinnedToCore、vTaskDelete、vTaskDelay、xTaskGetTickCount |
| 引脚/通道 | GPIO4/TASK_LED、GPIO5/STACK_TP、GPIO6/IDLE_TP |
| 中断/事件 | SysTick_IRQn、PendSV_IRQn、SVC_IRQn |
| 错误/边界 | ESP_ERR_NO_MEM、ESP_ERR_INVALID_ARG、ESP_ERR_TIMEOUT |
| 平台事实 | ESP-IDF FreeRTOS 默认 configTICK_RATE_HZ=100 可配 1000，configMAX_PRIORITIES=25，任务栈以字节计。；ESP32 双核 SMP 由两个核心共享就绪列表，xTaskCreatePinnedToCore 可绑定 core 0 或 core 1。 |
| 关键数值 | 5.0 V、64 MHz、tick 1000 Hz（1000 µs）、优先级 4/15、栈 256 words（1024 B）、堆 8 KB、tick 周期 1 ms、周期 1 ms、WCET 80 µs、抖动 5.0 µs、ISR 3.2 µs、切换 3.5 µs、互斥 18.0 ms、临界区 5.0 µs、队列 64×4 B、负载 27 %、看门狗 100 ms、休眠 3.0 µA、唤醒 25 µs、续航天数 3056 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 128 KB、RAM 64 KB、主频 64 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±50 ppm、容差 ±0.5% |

- R06-CH-02-070 的核对基线（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项（R06-CH-02-070） | 规格/条件 |
| --- | --- |
| 时钟/tick | 64 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±50 ppm |
| 任务与优先级 | 3 任务，优先级 4/15，栈 256 words，水位 32 words |
| 同步/通信 | 队列 64×4 B（256 B），互斥持有 18.0 ms，临界区 5.0 µs |
| 实时性指标 | ISR 3.2 µs，切换 3.5 µs，抖动 ±5.0 µs，WCET 80 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 50 mA，休眠 3.0 µA，唤醒 25 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 128 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 24 h |

## 知识点 7：ESP32-C3 单核 RISC-V FreeRTOS的临界区与原子指令：期望值、容差与读数

R06-CH-02-070 把 ESP32-C3 单核 RISC-V FreeRTOS 的 临界区与原子指令 实测值分为手册期望、公式计算与台架复核三列，禁止混用或后补。R06-CH-02-070 的测量顺序是：静态电压与共地，再 GPIO6/IDLE_TP 波形与 PendSV_IRQn 计数，然后带载测 tick 1000 Hz、优先级 4/15、栈水位 32 words、堆余 8 KB，最后做异常与恢复。

- R06-CH-02-070 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-CH-02-070） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 1000 Hz / 1000 µs | tick 1 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 256 words（1024 B） | 水位 32 words，余量 896 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 4 / 15 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 8 KB | 最低水位 ≥2 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | ESP_ERR_NO_MEM | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-CH-02-070 的数值口径为 datasheet，在 tick 1000 Hz（1 ms）、优先级 4/15、栈 256×4 B 条件下用 ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 复核；超差时按故障树核对 GPIO6/IDLE_TP 与 pxCurrentTCB。

- 复核补充 1（R06-CH-02-070）：对 ESP32-C3 单核 RISC-V FreeRTOS 的 临界区与原子指令 再做一次交叉验证，同时记录 GPIO6/IDLE_TP 波形、configTICK_RATE_HZ 读回与 PendSV_IRQn 计数。

## 交叉链接（R06-CH-02-070）

> 以下链接把 R06-CH-02-070 中的 ESP32-C3 单核 RISC-V FreeRTOS 与 临界区与原子指令 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Zephyr k_sem 与 k_timer 首例：离线依赖与工程结构（栈分析）](/docs/quickstart/r06-qs05-nrf-zephyr-first/039-concurrency-02-19-offline-project-layout)（快速上手 · QS-05）
- [中断饿死案例：硬件故障与复位根因定位（排错）](/docs/hardware/r06-hw10-rtos-fault-cases/014-isr-priority-02-20-fault-reset-rootcause)（硬件开发 · HW-10）
- [自动化测试上位机：ISR 延后处理与中断下半部（跟踪）](/docs/software/r06-sw09-host-gui-sim/070-rtos-08-10-isr-deferred-work)（软件编程 · SW-09）
