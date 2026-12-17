---
title: "RP2350 移植/验证速查表：从 nRF52 迁到 RP2350——二值信号量与计数信号量（nRF52 → RP2350 · R06-003）"
description: "RP2350 移植/验证速查表：从 nRF52 迁到 RP2350——二值信号量与计数信号量；适用 Adafruit Feather RP2350 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/rp2040-rp2350"
  - "sheet-type/移植/验证"
  - "series/rp2350"
  - "topic/rtos"
  - "rtos"
  - "round/r06"
  - "interrupt-priority"
  - "clock"
  - "watchdog"
  - "scheduling"
category: "硬件速查表"
platform: "rp2040-rp2350"
sheet_type: "移植/验证"
series: "rp2350"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "nRF52 → RP2350 / Adafruit Feather RP2350 / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x"
sources:
  - "Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）"
  - "Raspberry Pi RP2350 Datasheet（2025 版，GPIO/PADS_BANK0/POWMAN/TIMER/PWM/OTP 章节）"
  - "Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4"
  - "Raspberry Pi RP2350 Technical Reference Manual（GPIO/IRQ/PIO/TIMER/PWM/POWMAN/TRNG）"
---

# RP2350 移植/验证速查表：从 nRF52 迁到 RP2350——二值信号量与计数信号量（nRF52 → RP2350 · R06-003）

> **适用型号/版本**：RP2350（代表：Adafruit Feather RP2350）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-003 ｜ **本页**：R06-003-rp2350-porting-rtos

## 适用范围与版本

- 适用型号：Adafruit Feather RP2350（本页 R06-003-rp2350-porting-rtos）
- 芯片/内核：双核 Cortex-M33（带 FPU/TrustZone）或双核 RISC-V Hazard3，最高 150 MHz（可切换）（本页 R06-003-rp2350-porting-rtos）
- 存储与 SDK：520 KB SRAM + 8 KB OTP；外部 QSPI Flash（Pico 2 为 4 MB，支持 XIP）；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x（本页 R06-003-rp2350-porting-rtos）
- 文档版本：nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata / RP2350 Datasheet（2025 版）/ RP2350 Technical Reference Manual（本页 R06-003-rp2350-porting-rtos）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 RTOS 内核与并发：二值信号量与计数信号量（本页 R06-003-rp2350-porting-rtos）
- 源平台口径：nRF52 的 RTOS 内核与并发 口径：Zephyr RTOS（nRF Connect SDK v3.0.x，线程/IPC/设备树）；Cortex-M4F NVIC 3 bit = 8 级优先级（Zephyr DTS arm,num-irq-priority-bits=3，数值越小越高）；Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC（按 board defconfig 核对，常见 100–1000 Hz）；RTC/TIMER 提供 tick 与超时；WDT（WDT_CRV/WDT_CONFIG，32.768 kHz 低频时钟 + 0x6E524635 重载魔数）+ Zephyr wdt 驱动；时钟基线 HFCLK 64 MHz（XOSC/RCO）+ LFCLK 32.768 kHz（LFXO/RC/合成）（本页 R06-003-rp2350-porting-rtos）
- 目标平台口径：RP2350 的 RTOS 内核与并发 口径：FreeRTOS-Kernel RP2350 移植（Arm Cortex-M33 构建；RISC-V 构建需核对对应 RISC-V 移植）；Cortex-M33 NVIC（Arm 构建）或 RISC-V PLIC/Hazard3（RISC-V 构建）；优先级位数与中断仲裁以 RP2350 TRM 与 pico-sdk 为准；configTICK_RATE_HZ 按工程配置（常见 1000 Hz）；TIMER alarm 池、AON Timer 与看门狗各自独立；RP2350 WATCHDOG + POWMAN AON Timer + 软件看门狗任务；时钟基线 150 MHz（默认来自 12 MHz XOSC + PLL）（本页 R06-003-rp2350-porting-rtos）
- 表型/平台组：移植/验证（rp2040-rp2350 / rp2350）（本页 R06-003-rp2350-porting-rtos）
- 核验日期：2026-12-17（本页 R06-003-rp2350-porting-rtos）
- 本页编号：R06-003-rp2350-porting-rtos

## 12 个核心要点

1. **迁移范围与版本基线｜从 nRF52 平台迁到 RP2350 平台**：本页比较 nRF52 与 RP2350 在「二值信号量与计数信号量」（RTOS 内核与并发，关键词 RTOS）上的实现差异，核验日期 2026-12-17，本表编号 R06-003-rp2350-porting-rtos；源 SDK/RTOS 基线 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x，目标 SDK/RTOS 基线 pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x，源文档 nRF52840 Product Specification v1.11，目标文档 RP2350 Datasheet（2025 版）/ RP2350 Technical Reference Manual；同页覆盖 RTOS、中断优先级、时钟、看门狗与调度五类主题，迁移以目标侧手册/RTOS 能力为准（本表 R06-003-rp2350-porting-rtos）。
2. **源/目标能力口径总览**：nRF52：Zephyr RTOS（nRF Connect SDK v3.0.x，线程/IPC/设备树）；Cortex-M4F NVIC 3 bit = 8 级优先级（Zephyr DTS arm,num-irq-priority-bits=3，数值越小越高）；Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC（按 board defconfig 复核，高发 100–1000 Hz）；RTC/TIMER 提供 tick 与超时；WDT（WDT_CRV/WDT_CONFIG，32.768 kHz 低频时钟 + 0x6E524635 重载魔数）+ Zephyr wdt 驱动；RP2350：FreeRTOS-Kernel RP2350 移植（Arm Cortex-M33 构建；RISC-V 构建需复核相应 RISC-V 移植）；Cortex-M33 NVIC（Arm 构建）或 RISC-V PLIC/Hazard3（RISC-V 构建）；优先级位数与中断仲裁以 RP2350 TRM 与 pico-sdk 为准；configTICK_RATE_HZ 按工程设置（高发 1000 Hz）；TIMER alarm 池、AON Timer 与看门狗各自独立；RP2350 WATCHDOG + POWMAN AON Timer + 软件看门狗任务；先标记两侧 RTOS/调度模型、优先级位数、时钟/看门狗类型：若源侧与目标侧 RTOS API 不同，务必重写任务/队列/信号量/定时器调用与设置宏；本篇焦点 devicetree：chosen 节点（zephyr,console / zephyr,sram / zephyr,flash）与中断/外设节点 与 硬件自旋锁未释放导致另一核死锁（claim 后务必 unlock） 分别来自源/目标，逐项查明后再动手改写（本篇 R06-003-rp2350-porting-rtos）。
3. **引脚/调试/电平/供电对照**：nRF52：P0.05–P0.08（GPIOTE/普通 IO）；P0.09/P0.10（NFC1/NFC2，默认 NFC 复用，需 UICR 关闭）；RP2350：GPIO14/GPIO15（UART1/I2C1/PWM）；GPIO16–GPIO21（PWM/I2C/SPI 常用）；nRF52：1.7–3.6 V（nRF52840 支持 1.7–5.5 V 经高压稳压器；GPIO 电平为 VDD）；RP2350：3.3 V；GPIO 非 5 V 耐压；输入高阻时注意 RP2350-E9 勘误；建立逐引脚映射表，复核 5V/3.3V 电平、SWD/JTAG/ISP/SBW 调试口、启动/复位/晶振引脚与去耦（本表 R06-003-rp2350-porting-rtos）。
4. **控制器/中断优先级/时钟/看门狗改写**：nRF52：GPIOTE 事件/中断 + PPI 通道（EVENTS_IN/EVENTS_PORT，PPI 按 PS）；TIMER0–4 与 RTC0–2 时基/比较通道；RP2350：TIMER_ARMED；FreeRTOSConfig.h：configNUMBER_OF_CORES / configTICK_RATE_HZ / configUSE_TICKLESS_IDLE；按目标侧「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」重排初始化并回读关键状态，寄存器位域、复位值、外设实例名与 RTOS 版本以目标 RP2350 Datasheet（2025 版）/ RP2350 Technical Reference Manual 和 SDK 头文件为准（本表 R06-003-rp2350-porting-rtos）。
5. **API/命令/工具链迁移**：nRF52：k_sem_give() / k_sem_take()；k_mutex_lock() / k_mutex_unlock()；命令 `echo verify`；RP2350：xQueueCreate()；xSemaphoreCreateMutex()；命令 `echo verify`；把阻塞/异步/回调、优先级约束、设定宏与构建/烧录命令逐项替换；工具链版本固定并记录，命令选项以目标版本 --help 与官方文档复核（本篇 R06-003-rp2350-porting-rtos）。
6. **RTOS/实时性对照表与迁移查验卡运用方法**：nRF52：中断处理用 ISR 直接处理或 k_work 延迟，禁止在 ISR 中调用会睡眠的 API；RP2350：RP2350 的 FreeRTOS 栈以字计，RP2350 双核 Cortex-M33（Arm）或双核 Hazard3（RISC-V） 的 SRAM 需并容纳双核栈、FreeRTOS 堆与 SDK 状态；对照表 5 行给出引脚/寄存器/API/错误/测试维度，查验卡与示例向量带 R06-003-rp2350-porting-rtos 定位码；先按 量产签核前复核 devicetree：chosen 节点（zephyr,console / zephyr,sram / zephyr,flash）与中断/外设节点 与 硬件自旋锁未释放导致另一核死锁（claim 后务必 unlock） 建立差异清单，再按行测试，不通过则回到相应维度修正（本篇 R06-003-rp2350-porting-rtos）。
7. **五类主题跨平台迁移交叉比对**：除本域 RTOS 内核与并发（RTOS）外，迁移还要比对 中断优先级与响应（中断优先级）：nRF52 中断体系：Cortex-M4F NVIC：16 级优先级（3 bit 实现，部分位固定），GPIO 经 GPIOTE 产…；RP2350 中断体系：Cortex-M33 NVIC（RISC-V 模式采用 PLIC/CLINT）：每 GPIO 4 种中断，经 …；时钟树与定时源（时钟）：nRF52 时钟：HFCLK 64 MHz（XOSC/RCO）+ LFCLK 32.768 kHz（LFXO/RC/合成），HFCL…；RP2350 时钟树：150 MHz（默认来自 12 MHz XOSC + PLL），片内振荡器 ROSC + 外部 12 MHz X…；看门狗与复位安全（看门狗）：nRF52 看门狗：WDT 外设（32-bit 计数器，WDT_CRV 重载值、WDT_CONFIG 设置、WDT_RREN 通道使…；RP2350 看门狗：WATCHDOG 外设（WATCHDOG_CTRL 使能/触发、WATCHDOG_TICK 时钟分频、WATCH…；调度与实时性（调度）：nRF52 的 Zephyr 调度器区分协作线程（不可被抢占）与抢占线程（按优先级抢占），时间片由 CONFIG_TIMESLICI…；RP2350 的 FreeRTOS 双核 SMP 调度：两核共享就绪队列，任务可绑定到指定核（xTaskCreatePinnedToC…；两侧时钟源、中断优先级、栈/堆、看门狗与调度周期不同；改一个接口或设置时同步回归其余主题并保留两侧日志/实测（本表 R06-003-rp2350-porting-rtos）。
8. **模块接线与电源/保护迁移**：nRF52：3.0–3.3V 电源与去耦（System OFF 唤醒实验注意电平）；nRF52-DK 板载 J-Link（SWD 调试 + RTT 日志）；RP2350：3.3V 电源与去耦（双核/无线板卡注意瞬态电流）；RP2350 板卡 USB（BOOTSEL/串口日志）或 CMSIS-DAP 调试探针（SWDIO/SWCLK/GND）；对照两侧电平与接线（调试口引脚、UART TX/RX 交叉、共地与去耦、复位/启动引脚），5V↔3.3V 务必电平转换/分压；先空载量电压再插模块，仪器探头共地（本表 R06-003-rp2350-porting-rtos）。
9. **错误码/日志定位与失败回退**：nRF52：NRF_ERROR_INVALID_PARAM / NRF_ERROR_NO_MEM（GPIOTE/PPI 通道或内存耗尽）；线程栈溢出/内核 panic（K_ERR_STACK_CHK_FAIL）；中断优先级设置与 CONFIG_NUM_IRQ_PRIO_BITS 不匹配（HardFault/断言）；RP2350：panic: ...（assert/内存越界/硬 fault）；硬件自旋锁未释放导致另一核死锁（claim 后务必 unlock）；双核 FIFO 阻塞且另一核未启动/已停导致挂起；按供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗归因；用源侧 `echo verify` 与目标侧 `echo verify` 留证，失败回退到已复验最小设置（本表 R06-003-rp2350-porting-rtos）。
10. **边界条件、版本与低功耗/安全迁移**：nRF52：GPIO 事件经 GPIOTE（GPIOTE 通道有限（按 PS 比对）），PPI 可在 CPU 睡眠时连接事件与任务；RP2350：硬件自旋锁只有有限通道（SIO spinlock 表），需统一分配并禁止在中断/持有锁时长阻塞；目标侧睡眠模式/唤醒源/调试器漏电/看门狗计数/中断优先级需重新设计，安全场景关闭调试透传与默认口令；按 RP2350 Datasheet（2025 版）/ RP2350 Technical Reference Manual 与目标 SDK/RTOS 版本比对勘误、栈预算与时钟精度（本表 R06-003-rp2350-porting-rtos）。
11. **5 步迁移流程（可执行顺序）**：步骤 1 引脚/调试/电平/供电对照并更新原理图；步骤 2 时钟树/中断优先级/定时器/看门狗/寄存器初始化重写；步骤 3 RTOS/线程/队列/信号量/定时器 API 与设置宏迁移；步骤 4 错误码/复位标志/日志/逻辑分析仪定位与超时回退；步骤 5 在 RP2350 上完成最小任务/中断/定时/看门狗、周期抖动、栈水位与低功耗测试并记录 nRF52 与 RP2350 两侧版本、实测值与遗留差异（本表 R06-003-rp2350-porting-rtos）。
12. **来源、核验日期与验收边界**：核验日期 2026-12-17，本篇编号 R06-003-rp2350-porting-rtos；源侧 nRF52 依据 Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK） 与 Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4，目标侧 RP2350 依据 Raspberry Pi RP2350 Datasheet（2025 版，GPIO/PADS_BANK0/POWMAN/TIMER/PWM/OTP 章节） 与 Raspberry Pi RP2350 Technical Reference Manual（GPIO/IRQ/PIO/TIMER/PWM/POWMAN/TRNG），并对照两侧 SDK/RTOS 文档/手册/勘误；未在两侧官方文档核到的优先级、超时、延迟或性能承诺不得用于量产签核；验收以目标板实测为准并记录板卡版本、供电、时钟源、固件/SDK、环境与仪器（本篇 R06-003-rp2350-porting-rtos）。

## 对照表

| 迁移维度 | nRF52 做法/寄存器/API | RP2350 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | nRF52：P0.05–P0.08（GPIOTE/普通 IO） | RP2350：GPIO14/GPIO15（UART1/I2C1/PWM） | 按「二值信号量与计数信号量」逐项改写并回归；先对照 nRF52 与 RP2350 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-003） |
| 控制器/寄存器/中断优先级 | nRF52：GPIOTE 事件/中断 + PPI 通道（EVENTS_IN/EVENTS_PORT，PPI 按 PS） | RP2350：TIMER_ARMED | 按「二值信号量与计数信号量」逐项改写并回归；先对照 nRF52 与 RP2350 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-003） |
| RTOS API/命令/工具链 | nRF52：k_sem_give() / k_sem_take() | RP2350：xQueueCreate() | 按「二值信号量与计数信号量」逐项改写并回归；先对照 nRF52 与 RP2350 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-003） |
| 错误码/喂狗/日志定位 | nRF52：NRF_ERROR_INVALID_PARAM / NRF_ERROR_NO_MEM（GPIOTE/PPI 通道或内存耗尽） | RP2350：panic: ...（assert/内存越界/硬 fault） | 按「二值信号量与计数信号量」逐项改写并回归；先对照 nRF52 与 RP2350 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-003） |
| 验证/回归/迁移清单 | nRF52：west flash --runner nrfjprog | RP2350：picotool load -x build/blink.uf2 | 按「二值信号量与计数信号量」逐项改写并回归；先对照 nRF52 与 RP2350 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-003） |

## 命令 / 代码片段

### nRF52 侧片段

```c
// nRF Connect SDK v3.0.x (Zephyr) · nRF52 · nRF52840-DK · R06-003
// 主题: 二值信号量与计数信号量
#include <zephyr/kernel.h>
K_SEM_DEFINE(r06_sem, 0, 1);
K_MSGQ_DEFINE(r06_q, sizeof(uint32_t), 8, 4);
static void worker(void *a, void *b, void *c) {
    ARG_UNUSED(a); ARG_UNUSED(b); ARG_UNUSED(c);
    uint32_t v = 0;
    for (;;) {
        if (k_msgq_get(&r06_q, &v, K_MSEC(100)) == 0) {
            k_sem_take(&r06_sem, K_FOREVER);
            k_sem_give(&r06_sem);
        }
        k_msleep(10);
    }
}
K_THREAD_DEFINE(r06_worker_tid, 1024, worker, NULL, NULL, NULL, 5, 0, 0);
```

### RP2350 侧片段

```c
// pico-sdk 2.1.x · RP2350 · Adafruit Feather RP2350 · R06-003
// 主题: 二值信号量与计数信号量
#include "pico/stdlib.h"
#include "FreeRTOS.h"
#include "task.h"
#include "queue.h"
#include "semphr.h"
#include "hardware/sync.h"
static QueueHandle_t q;
static SemaphoreHandle_t mtx;
static void ctrl_task(void *arg) {
    (void)arg;
    uint32_t v = 0;
    for (;;) {
        if (xQueueReceive(q, &v, pdMS_TO_TICKS(100)) == pdTRUE) {
            xSemaphoreTake(mtx, portMAX_DELAY);
            xSemaphoreGive(mtx);
        }
        vTaskDelay(pdMS_TO_TICKS(10));
    }
}
void r06_rtos_init(void) {
    q = xQueueCreate(8, sizeof(uint32_t));
    mtx = xSemaphoreCreateMutex();
    int lock_num = spin_lock_claim_unused(true);
    spin_lock_t *lock = spin_lock_instance(lock_num);
    uint32_t save = spin_lock_blocking(lock);
    spin_unlock(lock, save);
    xTaskCreate(ctrl_task, "ctrl", 256, NULL, 4, NULL);
}
```

## 使用与核验建议

联调 RP2350（Adafruit Feather RP2350）的「二值信号量与计数信号量」前，先读清 FreeRTOSConfig.h：configNUMBER_OF_CORES / configTICK_RATE_HZ / configUSE_TICKLESS_IDLE 与 硬件自旋锁未释放导致另一核死锁（claim 后务必 unlock） 的复用/时钟/优先级/供电约束，再执行代码片段与复验清单（本表 R06-003-rp2350-porting-rtos）。 本页给出从 nRF52 平台迁到 RP2350 平台 的 5 步流程，先对照两侧能力口径、调试/电平、寄存器/中断优先级、RTOS API 与看门狗/错误码，再执行复验；推荐先按适用范围与版本比对数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小复验；R06-003 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R06-003-rp2350-porting-rtos）。

## 易错点与边界条件

- panic: ...（assert/内存越界/硬 fault）（本表 R06-003-rp2350-porting-rtos 观察项）。
- 硬件自旋锁未释放导致另一核死锁（claim 后务必 unlock）（本篇 R06-003-rp2350-porting-rtos 观察项）。
- 双核 FIFO 阻塞且另一核未启动/已停导致挂起（本篇 R06-003-rp2350-porting-rtos 观察项）。
- 设置边界：FreeRTOSConfig.h：configNUMBER_OF_CORES / configTICK_RATE_HZ / configUSE_TICKLESS_IDLE 与 硬件自旋锁未释放导致另一核死锁（claim 后务必 unlock） 不可直接照搬其他型号/RTOS 版本的优先级、时钟、栈或看门狗设置，需按 nRF52840 Product Specification v1.11 对照复位值与保留位（本表 R06-003-rp2350-porting-rtos）。
- 版本边界：R06-003-rp2350-porting-rtos 以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为基线；寄存器/API/命令/RTOS 设置在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本篇 R06-003-rp2350-porting-rtos）。

## 从 nRF52 平台迁到 RP2350 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 nRF52 与 RP2350 的引脚/调试接口/电平/供电与时钟源，建立引脚对照表，标出 FreeRTOSConfig.h：configNUMBER_OF_CORES / configTICK_RATE_HZ / configUSE_TICKLESS_IDLE 与 硬件自旋锁未释放导致另一核死锁（claim 后必须 unlock） 的目标接口差异（R06-003-rp2350-porting-rtos）。
- 步骤 2（时钟/中断/寄存器/看门狗）：把源侧 GPIOTE 事件/中断 + PPI 通道（EVENTS_IN/EVENTS_PORT，PPI 按 PS） 改写为目标侧 TIMER_ARMED，重排时钟树、中断优先级、定时器/看门狗初始化并回读确认（R06-003-rp2350-porting-rtos）。
- 步骤 3（RTOS/API/配置宏）：把源侧 k_sem_give() / k_sem_take() 改写为目标侧 xQueueCreate()，重写任务/队列/信号量/定时器/中断/看门狗与 panic: ...（assert/内存越界/硬 fault） 的错误恢复（R06-003-rp2350-porting-rtos）。
- 步骤 4（工具链/实测/定位）：按目标侧 `picotool load -x build/blink.uf2` 构建/烧录/调试，用日志/寄存器/逻辑分析仪/示波器验证节拍、优先级、看门狗与栈水位（R06-003-rp2350-porting-rtos）。
- 步骤 5（回归验收）：依次验证最小任务/中断/定时、周期抖动、中断延迟、看门狗复位、低功耗与栈/堆预算，记录 RP2350 版本、实测数据与遗留差异（R06-003-rp2350-porting-rtos）。

## R06 RTOS/中断/时钟实作任务单（R06-003）

- 任务 A（Adafruit Feather RP2350）：围绕「二值信号量与计数信号量」在 FreeRTOSConfig.h：configNUMBER_OF_CORES / configTICK_RATE_HZ / configUSE_TICKLESS_IDLE 上搭建最小测试，记录 `ninja -C build` 的输出，并复核 `TIMER_TIMEHW/TIMER_TIMELW` 的读回值（R06-003-rp2350-porting-rtos）。
- 任务 B：以 硬件自旋锁未释放导致另一核死锁（claim 后务必 unlock） 作交叉排查，对照 `TIMER_ALARM0–3` 与 `GPIO 普通 IO（避开 BOOTSEL、USB、Flash 与特殊功能引脚）` 排查时钟/电平/中断优先级/看门狗状态标志，记录 R06-003 实测数据与日志（R06-003-rp2350-porting-rtos）。
- 任务 C：构造「xTaskCreate 返回 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY（FreeRTOS 堆/栈不足）」边界场景，按本表定位步骤排查并用 `picotool load -x build/blink.uf2` 复验，保留修改前后寄存器/日志/波形截图（R06-003-rp2350-porting-rtos）。
- 验收记录：型号 Adafruit Feather RP2350｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF52840 Product Specification v1.11｜主题：RTOS 内核与并发（交叉五类）｜R06-003｜本表 R06-003-rp2350-porting-rtos｜核验人/日期：______。

```bash
# R06-003 复核命令单 | RP2350 | Adafruit Feather RP2350
# 主题: 二值信号量与计数信号量 | 域: RTOS 内核与并发 | 焦点: FreeRTOSConfig.h：configNUMBER_OF_CORES / configTICK_RATE_HZ / configUSE_TICKLESS_IDLE
openocd -f interface/cmsis-dap.cfg -f target/rp2350.cfg
gdb-multiarch build/blink.elf -ex 'target extended-remote :3333'
arm-none-eabi-objdump -d build/blink.elf / grep -A10 TIMER_IRQ
minicom -D /dev/ttyACM0 -b 115200
echo 'verify R06-003 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | GPIO26–GPIO29（ADC0–ADC3，含 E9 勘误注意）；SWDIO/SWCLK 调试（或 USB BOOTSEL 下载） | TIMER_ARMED / GPIO14/GPIO15（UART1/I2C1/PWM） 的复用、电平、调试口与时钟约束 | R06-003-P365 |
| RTOS/中断/时钟配置（示例） | 优先级示例 3；tick 示例 16 ms；超时示例 344 ms | SIO->SPINLOCK[0..31]（硬件自旋锁，claim 后由软件管理） / TIMER->TIMELR/TIMEHR（64-bit 微秒计数）与 TIMER->ALARM0–3；示例位域 0x4C，按 nRF52840 Product Specification v1.11 读回 | R06-003-R380 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 1684 ms；栈/队列深度示例 12 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-003-T800 |
| 保护/恢复与错误项 | 错误示例：硬件自旋锁未释放导致另一核死锁（claim 后必须 unlock）；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-003-E812 |
| 复核命令与证据 | `minicom -D /dev/ttyACM0 -b 115200` | nRF52 → RP2350；保留日志/波形/寄存器读回与版本 | R06-003-C646 |

- 本页核对顺序：GPIO26–GPIO29（ADC0–ADC3，含 E9 勘误注意） → SIO->SPINLOCK[0..31]（硬件自旋锁，claim 后由软件管理） → 硬件自旋锁未释放导致另一核死锁（claim 后必须 unlock） → `minicom -D /dev/ttyACM0 -b 115200`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-003-rp2350-porting-rtos）。
- 本页唯一编号：R06-003-rp2350-porting-rtos-6526；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 GPIO14/GPIO15（UART1/I2C1/PWM）（本页 R06-003-rp2350-porting-rtos）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（RTOS 内核与并发） | GPIO 普通 IO（避开 BOOTSEL、USB、Flash 与特殊功能引脚） | WATCHDOG->CTRL / TICK / LOAD（看门狗） | xSemaphoreCreateBinary() | hardware_alarm_claim: no free alarms（alarm_pool 用尽） | `cmake -G Ninja -B build -DPICO_BOARD=pico2 -DPICO_SDK_PATH=$PICO_SDK_PATH` | R06-003-rp2350-porting-rtos-S1-0837 |
| 快照 2（RTOS 内核与并发） | SWDIO/SWCLK 调试（或 USB BOOTSEL 下载） | TIMER_TIMEHW/TIMER_TIMELW | xTaskGetTickCount() | xTaskCreate 返回 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY（FreeRTOS 堆/栈不足） | `arm-none-eabi-size build/blink.elf` | R06-003-rp2350-porting-rtos-S2-7385 |
| 快照 3（RTOS 内核与并发） | 3V3/VSYS/GND 电源（去耦，双核/无线瞬态余量） | TIMER_ALARM0–3 | uxTaskGetStackHighWaterMark() | configASSERT 触发（栈溢出、ISR 中调用非 FromISR API、非法优先级） | `cmake -G Ninja -B build -DPICO_BOARD=pico2 -DPICO_PLATFORM=rp2350 -DPICO_SDK_PATH=$PICO_SDK_PATH` | R06-003-rp2350-porting-rtos-S3-2623 |
| 快照 4（RTOS 内核与并发） | GPIO0/GPIO1（UART0/I2C0 复用） | TIMER_ARMED | multicore_fifo_push_blocking() / multicore_fifo_pop_blocking() | panic: ...（assert/内存越界/硬 fault） | `ninja -C build` | R06-003-rp2350-porting-rtos-S4-8491 |
| 快照 5（RTOS 内核与并发） | GPIO2/GPIO3（I2C1/UART0） | FreeRTOSConfig.h：configNUMBER_OF_CORES / configTICK_RATE_HZ / configUSE_TICKLESS_IDLE | spin_lock_claim() / spin_lock_blocking() / spin_unlock() | 硬件自旋锁未释放导致另一核死锁（claim 后必须 unlock） | `picotool info -a build/blink.uf2` | R06-003-rp2350-porting-rtos-S5-8939 |
| 快照 6（RTOS 内核与并发） | GPIO4/GPIO5（I2C0） | SIO->FIFO_ST / FIFO_WR / FIFO_RD（双核核间 FIFO） | multicore_launch_core1()（SDK 直接启动核 1，与 FreeRTOS SMP 二选一，按工程核对） | 双核 FIFO 阻塞且另一核未启动/已停导致挂起 | `picotool load -x build/blink.uf2` | R06-003-rp2350-porting-rtos-S6-8056 |
| 快照 7（RTOS 内核与并发） | GPIO6–GPIO9（SPI0） | SIO->SPINLOCK[0..31]（硬件自旋锁，claim 后由软件管理） | xTaskCreate() | hardware_alarm_claim: no free alarms（alarm 池耗尽） | `picotool reboot -u` | R06-003-rp2350-porting-rtos-S7-3887 |
| 快照 8（RTOS 内核与并发） | GPIO10–GPIO13（SPI1/HSTX 复用） | SIO->GPIO_OUT / GPIO_OUT_SET / GPIO_OUT_CLR（核内 GPIO 访问） | vTaskDelay() | RP2350-E9：GPIO 输入中间电平漏电/误读（需上拉/下拉或按勘误规避） | `openocd -f interface/cmsis-dap.cfg -f target/rp2350.cfg` | R06-003-rp2350-porting-rtos-S8-9104 |
| 快照 9（RTOS 内核与并发） | GPIO14/GPIO15（UART1/I2C1/PWM） | TIMER->TIMELR/TIMEHR（64-bit 微秒计数）与 TIMER->ALARM0–3 | vTaskDelayUntil() | hardware_alarm_claim: no free alarms（alarm_pool 用尽） | `gdb-multiarch build/blink.elf -ex 'target extended-remote :3333'` | R06-003-rp2350-porting-rtos-S9-1549 |
| 快照 10（RTOS 内核与并发） | GPIO16–GPIO21（PWM/I2C/SPI 常用） | WATCHDOG->CTRL / TICK / LOAD（看门狗） | xQueueCreate() | xTaskCreate 返回 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY（FreeRTOS 堆/栈不足） | `arm-none-eabi-objdump -d build/blink.elf / grep -A10 TIMER_IRQ` | R06-003-rp2350-porting-rtos-S10-5330 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `TASK=ctrl-108 PRIO=3 STACK=2411 QUEUE=19 TICK=6ms` | 任务优先级/栈/队列/tick 记录模板 | R06-003-V030 |
| V2 | `TASK=ctrl-622 PRIO=20 STACK=2063 QUEUE=17 TICK=2ms` | 任务优先级/栈/队列/tick 记录模板 | R06-003-V435 |
| V3 | `TASK=ctrl-159 PRIO=8 STACK=4087 QUEUE=3 TICK=4ms` | 任务优先级/栈/队列/tick 记录模板 | R06-003-V842 |
| V4 | `TASK=ctrl-447 PRIO=16 STACK=365 QUEUE=5 TICK=9ms` | 任务优先级/栈/队列/tick 记录模板 | R06-003-V070 |
| V5 | `TASK=ctrl-475 PRIO=2 STACK=777 QUEUE=30 TICK=6ms` | 任务优先级/栈/队列/tick 记录模板 | R06-003-V056 |
| V6 | `TASK=ctrl-941 PRIO=14 STACK=2106 QUEUE=7 TICK=6ms` | 任务优先级/栈/队列/tick 记录模板 | R06-003-V118 |
| V7 | `TASK=ctrl-493 PRIO=19 STACK=359 QUEUE=7 TICK=3ms` | 任务优先级/栈/队列/tick 记录模板 | R06-003-V526 |
| V8 | `TASK=ctrl-578 PRIO=16 STACK=3633 QUEUE=14 TICK=9ms` | 任务优先级/栈/队列/tick 记录模板 | R06-003-V218 |
| V9 | `TASK=ctrl-315 PRIO=6 STACK=3540 QUEUE=20 TICK=5ms` | 任务优先级/栈/队列/tick 记录模板 | R06-003-V157 |
| V10 | `TASK=ctrl-105 PRIO=13 STACK=1196 QUEUE=16 TICK=8ms` | 任务优先级/栈/队列/tick 记录模板 | R06-003-V801 |

## 来源与口径

- Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）
- Raspberry Pi RP2350 Datasheet（2025 版，GPIO/PADS_BANK0/POWMAN/TIMER/PWM/OTP 章节）
- Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4
- Raspberry Pi RP2350 Technical Reference Manual（GPIO/IRQ/PIO/TIMER/PWM/POWMAN/TRNG）

- 口径说明（R06-003-rp2350-porting-rtos）：适用 Adafruit Feather RP2350，主题「二值信号量与计数信号量」，域 RTOS 内核与并发 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-004（同系列同表型）](./r06-rp2350-porting-004.md)
- [上一轮同类速查表 R05](./r05-rp2350-porting-003.md)
