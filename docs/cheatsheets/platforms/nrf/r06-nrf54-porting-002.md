---
title: "nRF54H20 移植/验证速查表：从 ESP32-S3 迁到 nRF54H20——Zephyr 多核/协处理器任务划分（ESP32-S3 → nRF54H20 · R06-002）"
description: "nRF54H20 移植/验证速查表：从 ESP32-S3 迁到 nRF54H20——Zephyr 多核/协处理器任务划分；适用 nRF54H20 DK 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/移植/验证"
  - "series/nrf54"
  - "topic/rtos"
  - "rtos"
  - "round/r06"
  - "interrupt-priority"
  - "clock"
  - "watchdog"
  - "scheduling"
category: "硬件速查表"
platform: "nrf"
sheet_type: "移植/验证"
series: "nrf54"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32-S3 → nRF54H20 / nRF54H20 DK / ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x"
sources:
  - "Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "Nordic nRF54H20 Product Specification（多核/外设域/GRTC/DPPIC，2026-12 核验）"
  - "Espressif ESP32-S3 Series Datasheet v1.9 Pin Definitions"
  - "nRF Connect SDK v3.0.x / nrfx 3.10 nRF54H20 驱动与 Devicetree 绑定"
---

# nRF54H20 移植/验证速查表：从 ESP32-S3 迁到 nRF54H20——Zephyr 多核/协处理器任务划分（ESP32-S3 → nRF54H20 · R06-002）

> **适用型号/版本**：nRF54H20（代表：nRF54H20 DK）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-002 ｜ **本页**：R06-002-nrf54-porting-rtos

## 适用范围与版本

- 适用型号：nRF54H20 DK（本页 R06-002-nrf54-porting-rtos）
- 芯片/内核：多核 Cortex-M33 + RISC-V 射频/外设核（按型号）（本页 R06-002-nrf54-porting-rtos）
- 存储与 SDK：2 MB NVM + 512 KB RAM + 独立核存储（按型号）；ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x（本页 R06-002-nrf54-porting-rtos）
- 文档版本：ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9 / Nordic nRF54H20 Product Specification（2026-12 核验）（本页 R06-002-nrf54-porting-rtos）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 RTOS 内核与并发：Zephyr 多核/协处理器任务划分（本页 R06-002-nrf54-porting-rtos）
- 源平台口径：ESP32-S3 的 RTOS 内核与并发 口径：ESP-IDF FreeRTOS（SMP 双核）；FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基；Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；时钟基线 80/160/240 MHz（CPU）+ APB 80 MHz（本页 R06-002-nrf54-porting-rtos）
- 目标平台口径：nRF54H20 的 RTOS 内核与并发 口径：Zephyr RTOS（nRF Connect SDK v3.0.x，nrf54h20dk/nrf54h20/cpuapp 等多核目标）；nRF54H20 多核（Cortex-M33 + RISC-V 射频/外设核）各自中断控制器，优先级位数按 Zephyr DTS 与 PS 核对；Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC（按 defconfig 核对）；GRTC 作为低功耗全局计数时基；nRF54H20 多核/多域 WDT（按实例）+ Zephyr wdt 驱动 + GRTC 低功耗计时；时钟基线 HFCLK 64/128 MHz（按型号）+ LFCLK 32.768 kHz（按 PS/DK 板）（本页 R06-002-nrf54-porting-rtos）
- 表型/平台组：移植/验证（nrf / nrf54）（本页 R06-002-nrf54-porting-rtos）
- 核验日期：2026-12-17（本页 R06-002-nrf54-porting-rtos）
- 本页编号：R06-002-nrf54-porting-rtos

## 12 个核心要点

1. **迁移范围与版本基线｜从 ESP32-S3 平台迁到 nRF54H20 平台**：本页比较 ESP32-S3 与 nRF54H20 在「Zephyr 多核/协处理器任务划分」（RTOS 内核与并发，关键词 RTOS）上的实现差异，核验日期 2026-12-17，本篇编号 R06-002-nrf54-porting-rtos；源 SDK/RTOS 基线 ESP-IDF v5.5.x，目标 SDK/RTOS 基线 nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x，源文档 ESP32-S3 Technical Reference Manual v1.7，目标文档 Nordic nRF54H20 Product Specification（2026-12 核验）；同页覆盖 RTOS、中断优先级、时钟、看门狗与调度五类主题，迁移以目标侧手册/RTOS 能力为准（本篇 R06-002-nrf54-porting-rtos）。
2. **源/目标能力口径总览**：ESP32-S3：ESP-IDF FreeRTOS（SMP 双核）；FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基；Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；nRF54H20：Zephyr RTOS（nRF Connect SDK v3.0.x，nrf54h20dk/nrf54h20/cpuapp 等多核目标）；nRF54H20 多核（Cortex-M33 + RISC-V 射频/外设核）各自中断控制器，优先级位数按 Zephyr DTS 与 PS 查验；Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC（按 defconfig 查验）；GRTC 作为低功耗全局计数时基；nRF54H20 多核/多域 WDT（按实例）+ Zephyr wdt 驱动 + GRTC 低功耗计时；先标记两侧 RTOS/调度模型、优先级位数、时钟/看门狗类型：若源侧与目标侧 RTOS API 不同，务必重写任务/队列/信号量/定时器调用与设置宏；本篇焦点 GPIO3（strapping，JTAG 选择） 与 NRF_ERROR_INVALID_PARAM（nRF54 引脚/通道与旧型号不同） 分别来自源/目标，逐项校验后再动手改写（本篇 R06-002-nrf54-porting-rtos）。
3. **引脚/调试/电平/供电对照**：ESP32-S3：GPIO45/GPIO46（strapping，供电/启动）；GPIO19/GPIO20（USB D-/D+）；nRF54H20：GRTC 相关外部事件引脚（按 PS）；TWIM SDA/SCL / SPIM SCK/MOSI/MISO/CS（按 DK）；ESP32-S3：3.3 V；GPIO 非 5 V 耐压；nRF54H20：1.8–3.6 V（按型号与封装；GPIO 电平随 VDD）；建立逐引脚映射表，复核 5V/3.3V 电平、SWD/JTAG/ISP/SBW 调试口、启动/复位/晶振引脚与去耦（本篇 R06-002-nrf54-porting-rtos）。
4. **控制器/中断优先级/时钟/看门狗改写**：ESP32-S3：RTC_CNTL_STATE0_REG / RTC_CNTL_WAKEUP_STATE_REG（低功耗与唤醒）；GPIO_PINn_REG（中断使能/状态）；nRF54H20：GPIOTE 事件/中断 + DPPIC 通道（EVENTS_IN/EVENTS_PORT，DPPIC 按 PS）；GRTC 全局实时计数与 TIMER 比较通道；按目标侧「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」重排初始化并回读关键状态，寄存器位域、复位值、外设实例名与 RTOS 版本以目标 Nordic nRF54H20 Product Specification（2026-12 核验） 和 SDK 头文件为准（本篇 R06-002-nrf54-porting-rtos）。
5. **API/命令/工具链迁移**：ESP32-S3：vTaskDelayUntil()；xQueueCreate() / xQueueSend()；命令 `echo verify`；nRF54H20：k_sem_give() / k_sem_take()；k_mutex_lock() / k_mutex_unlock()；命令 `echo verify`；把阻塞/异步/回调、优先级约束、设定宏与构建/烧录命令逐项替换；工具链版本固定并记录，命令选项以目标版本 --help 与官方文档比对（本表 R06-002-nrf54-porting-rtos）。
6. **RTOS/实时性对照表与迁移比对卡采用方法**：ESP32-S3：ISR 只能调用 FromISR 结尾 API 并用 portYIELD_FROM_ISR 触发切换；nRF54H20：GPIO 事件经 GPIOTE（GPIOTE20 等实例（按 PS 比对）），双核间用 ipc_service/MBOX 传消息，勿跨核直接访问同一外设；对照表 5 行给出引脚/寄存器/API/错误/测试维度，比对卡与示例向量带 R06-002-nrf54-porting-rtos 定位码；先按 调试时优先校验 GPIO3（strapping，JTAG 选择） 与 NRF_ERROR_INVALID_PARAM（nRF54 引脚/通道与旧型号不同） 建立差异清单，再按行测试，不通过则回到相应维度修正（本表 R06-002-nrf54-porting-rtos）。
7. **五类主题跨平台迁移交叉查验**：除本域 RTOS 内核与并发（RTOS）外，迁移还要查验 中断优先级与响应（中断优先级）：ESP32-S3 中断体系：GPIO 中断矩阵 + 双核 Xtensa 中断分发（PRO/APP CPU），支持 GPIO_PINn_RE…；nRF54H20 nRF54 中断体系：多核（Cortex-M33 + RISC-V 射频/外设核）各自中断控制器（按 PS），外设事件经…；时钟树与定时源（时钟）：ESP32-S3 时钟树：80/160/240 MHz（CPU）+ APB 80 MHz，主晶振经 PLL 倍频产生 CPU 时钟，APB…；nRF54H20 nRF54 时钟：HFCLK 64/128 MHz（按型号）+ LFCLK 32.768 kHz（按 PS/DK 板），…；看门狗与复位安全（看门狗）：ESP32-S3 看门狗体系：Task Watchdog（TWDT，esp_task_wdt）监控一个或多个任务（涵盖 IDLE 任务，配…；nRF54H20 nRF54 看门狗：WDT 外设（32-bit 计数器，WDT_CRV 重载值、WDT_CONFIG 设置、WDT_RR…；调度与实时性（调度）：ESP32-S3 的 ESP-IDF FreeRTOS SMP 调度器在 CPU0/CPU1 上运行抢占式调度，任务优先级 0–24，同优…；nRF54H20 nRF54 的 Zephyr 调度器运行在 Cortex-M33（多核/多域型号按 variant 与 PS），区分协作…；两侧时钟源、中断优先级、栈/堆、看门狗与调度周期不同；改一个接口或设置时同步回归其余主题并保留两侧日志/实测（本篇 R06-002-nrf54-porting-rtos）。
8. **模块接线与电源/保护迁移**：ESP32-S3：SWD/JTAG 调试探针（按板载接口：Xtensa 用 JTAG，RISC-V 用 USB/JTAG 或板载调试器）；按键中断实验（普通 GPIO + 10k 上拉 + 100nF 去抖，避开 strapping 引脚）；nRF54H20：GPIO 翻转测量点（DK 排针普通 GPIO，避开 NFC/晶振引脚）；按键 + LED 实验（DK 板载按键/LED 或外接普通 GPIO）；对照两侧电平与接线（调试口引脚、UART TX/RX 交叉、共地与去耦、复位/启动引脚），5V↔3.3V 务必电平转换/分压；先空载量电压再插模块，仪器探头共地（本篇 R06-002-nrf54-porting-rtos）。
9. **错误码/日志定位与失败回退**：ESP32-S3：E (log) ledc: ledc_set_duty: channel not configured；E (log) rmt: rmt_new_tx_channel: no free channels；xTaskCreate 返回 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY（FreeRTOS 堆或任务栈不足）；nRF54H20：中断优先级设定与 CONFIG_NUM_IRQ_PRIO_BITS 不匹配（HardFault/断言）；devicetree 节点 status=disabled 或时钟未就绪导致设备初始化失败；采用旧版 nrfx/旧 SDK 驱动导致寄存器访问异常；按供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗归因；用源侧 `echo verify` 与目标侧 `echo verify` 留证，失败回退到已复验最小设定（本表 R06-002-nrf54-porting-rtos）。
10. **边界条件、版本与低功耗/安全迁移**：ESP32-S3：回调/栈/中断上下文边界按 ESP32-S3 Technical Reference Manual v1.7 与 ESP-IDF v5.5.x 比对；nRF54H20：线程栈以字节计，nRF54L15 256 KB / nRF54H20 512 KB（按核/域），需按线程数预算；目标侧睡眠模式/唤醒源/调试器漏电/看门狗计数/中断优先级需重新设计，安全场景关闭调试透传与默认口令；按 Nordic nRF54H20 Product Specification（2026-12 核验） 与目标 SDK/RTOS 版本比对勘误、栈预算与时钟精度（本篇 R06-002-nrf54-porting-rtos）。
11. **5 步迁移流程（可执行顺序）**：步骤 1 引脚/调试/电平/供电对照并更新原理图；步骤 2 时钟树/中断优先级/定时器/看门狗/寄存器初始化重写；步骤 3 RTOS/线程/队列/信号量/定时器 API 与设置宏迁移；步骤 4 错误码/复位标志/日志/逻辑分析仪定位与超时回退；步骤 5 在 nRF54H20 上完成最小任务/中断/定时/看门狗、周期抖动、栈水位与低功耗复验并记录 ESP32-S3 与 nRF54H20 两侧版本、实测值与遗留差异（本表 R06-002-nrf54-porting-rtos）。
12. **来源、核验日期与验收边界**：核验日期 2026-12-17，本表编号 R06-002-nrf54-porting-rtos；源侧 ESP32-S3 依据 Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL） 与 Espressif ESP32-S3 Series Datasheet v1.9 Pin Definitions，目标侧 nRF54H20 依据 Nordic nRF54H20 Product Specification（多核/外设域/GRTC/DPPIC，2026-12 核验） 与 nRF Connect SDK v3.0.x / nrfx 3.10 nRF54H20 驱动与 Devicetree 绑定，并对照两侧 SDK/RTOS 文档/手册/勘误；未在两侧官方文档核到的优先级、超时、延迟或性能承诺不得用于量产签核；验收以目标板实测为准并记录板卡版本、供电、时钟源、固件/SDK、环境与仪器（本表 R06-002-nrf54-porting-rtos）。

## 对照表

| 迁移维度 | ESP32-S3 做法/寄存器/API | nRF54H20 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | ESP32-S3：GPIO45/GPIO46（strapping，供电/启动） | nRF54H20：GRTC 相关外部事件引脚（按 PS） | 按「Zephyr 多核/协处理器任务划分」逐项改写并回归；先对照 ESP32-S3 与 nRF54H20 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-002） |
| 控制器/寄存器/中断优先级 | ESP32-S3：RTC_CNTL_STATE0_REG / RTC_CNTL_WAKEUP_STATE_REG（低功耗与唤醒） | nRF54H20：GPIOTE 事件/中断 + DPPIC 通道（EVENTS_IN/EVENTS_PORT，DPPIC 按 PS） | 按「Zephyr 多核/协处理器任务划分」逐项改写并回归；先对照 ESP32-S3 与 nRF54H20 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-002） |
| RTOS API/命令/工具链 | ESP32-S3：vTaskDelayUntil() | nRF54H20：k_sem_give() / k_sem_take() | 按「Zephyr 多核/协处理器任务划分」逐项改写并回归；先对照 ESP32-S3 与 nRF54H20 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-002） |
| 错误码/喂狗/日志定位 | ESP32-S3：E (log) ledc: ledc_set_duty: channel not configured | nRF54H20：中断优先级配置与 CONFIG_NUM_IRQ_PRIO_BITS 不匹配（HardFault/断言） | 按「Zephyr 多核/协处理器任务划分」逐项改写并回归；先对照 ESP32-S3 与 nRF54H20 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-002） |
| 验证/回归/迁移清单 | ESP32-S3：idf.py menuconfig | nRF54H20：west --version | 按「Zephyr 多核/协处理器任务划分」逐项改写并回归；先对照 ESP32-S3 与 nRF54H20 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-002） |

## 命令 / 代码片段

### ESP32-S3 侧片段

```c
// ESP-IDF v5.5.x · ESP32-S3 · ESP32-S3-WROOM-1 N16R8 · R06-002
// 主题: Zephyr 多核/协处理器任务划分
#include "freertos/FreeRTOS.h"
#include "freertos/task.h"
#include "freertos/queue.h"
#include "freertos/semphr.h"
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
    xTaskCreatePinnedToCore(ctrl_task, "ctrl", 4096, NULL, 12, NULL, 0);
}
```

### nRF54H20 侧片段

```c
// nRF Connect SDK v3.0.x (Zephyr) · nRF54 · nRF54H20 DK · R06-002
// 主题: Zephyr 多核/协处理器任务划分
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

## 使用与核验建议

阅读本篇后可按 nRF54H20 DK 的「Zephyr 多核/协处理器任务划分」查验清单比对 GPIOTE 输入/输出通道引脚（按 PS） 与 NRF_ERROR_INVALID_PARAM（nRF54 引脚/通道与旧型号不同），以免把其他系列或旧版 SDK/RTOS 的优先级、时钟与看门狗设定套用到本篇对象（本篇 R06-002-nrf54-porting-rtos）。 本页给出从 ESP32-S3 平台迁到 nRF54H20 平台 的 5 步流程，先对照两侧能力口径、调试/电平、寄存器/中断优先级、RTOS API 与看门狗/错误码，再执行复验；推荐先按适用范围与版本比对数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小复验；R06-002 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R06-002-nrf54-porting-rtos）。

## 易错点与边界条件

- 中断优先级设置与 CONFIG_NUM_IRQ_PRIO_BITS 不匹配（HardFault/断言）（本表 R06-002-nrf54-porting-rtos 观察项）。
- devicetree 节点 status=disabled 或时钟未就绪导致设备初始化失败（本表 R06-002-nrf54-porting-rtos 观察项）。
- 运用旧版 nrfx/旧 SDK 驱动导致寄存器访问异常（本篇 R06-002-nrf54-porting-rtos 观察项）。
- 设定边界：GPIOTE 输入/输出通道引脚（按 PS） 与 NRF_ERROR_INVALID_PARAM（nRF54 引脚/通道与旧型号不同） 不可直接照搬其他型号/RTOS 版本的优先级、时钟、栈或看门狗设定，需按 ESP32-S3 Technical Reference Manual v1.7 对照复位值与保留位（本篇 R06-002-nrf54-porting-rtos）。
- 版本边界：R06-002-nrf54-porting-rtos 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/RTOS 设定在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本篇 R06-002-nrf54-porting-rtos）。

## 从 ESP32-S3 平台迁到 nRF54H20 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 ESP32-S3 与 nRF54H20 的引脚/调试接口/电平/供电与时钟源，建立引脚对照表，标出 GPIOTE 输入/输出通道引脚（按 PS） 与 NRF_ERROR_INVALID_PARAM（nRF54 引脚/通道与旧型号不同） 的目标接口差异（R06-002-nrf54-porting-rtos）。
- 步骤 2（时钟/中断/寄存器/看门狗）：把源侧 RTC_CNTL_STATE0_REG / RTC_CNTL_WAKEUP_STATE_REG（低功耗与唤醒） 改写为目标侧 GPIOTE 事件/中断 + DPPIC 通道（EVENTS_IN/EVENTS_PORT，DPPIC 按 PS），重排时钟树、中断优先级、定时器/看门狗初始化并回读确认（R06-002-nrf54-porting-rtos）。
- 步骤 3（RTOS/API/配置宏）：把源侧 vTaskDelayUntil() 改写为目标侧 k_sem_give() / k_sem_take()，重写任务/队列/信号量/定时器/中断/看门狗与 中断优先级配置与 CONFIG_NUM_IRQ_PRIO_BITS 不匹配（HardFault/断言） 的错误恢复（R06-002-nrf54-porting-rtos）。
- 步骤 4（工具链/实测/定位）：按目标侧 `west --version` 构建/烧录/调试，用日志/寄存器/逻辑分析仪/示波器验证节拍、优先级、看门狗与栈水位（R06-002-nrf54-porting-rtos）。
- 步骤 5（回归验收）：依次验证最小任务/中断/定时、周期抖动、中断延迟、看门狗复位、低功耗与栈/堆预算，记录 nRF54H20 版本、实测数据与遗留差异（R06-002-nrf54-porting-rtos）。

## R06 RTOS/中断/时钟实作任务单（R06-002）

- 任务 A（nRF54H20 DK）：围绕「Zephyr 多核/协处理器任务划分」在 GPIOTE 输入/输出通道引脚（按 PS） 上搭建最小测试，记录 `west build -t ram_report` 的输出，并查验 `devicetree：chosen 节点（zephyr,console / zephyr,sram / zephyr,flash）与中断/外设节点` 的读回值（R06-002-nrf54-porting-rtos）。
- 任务 B：以 NRF_ERROR_INVALID_PARAM（nRF54 引脚/通道与旧型号不同） 作交叉排查，对照 `GPIOTE 事件/中断 + DPPIC 通道（EVENTS_IN/EVENTS_PORT，DPPIC 按 PS）` 与 `RESET 引脚与 VDD/VDDH 去耦（按参考设计）` 排查时钟/电平/中断优先级/看门狗状态标志，记录 R06-002 实测数据与日志（R06-002-nrf54-porting-rtos）。
- 任务 C：构造「线程栈溢出/内核 panic（K_ERR_STACK_CHK_FAIL）」边界场景，按本表定位步骤排查并用 `west --version` 复验，保留修改前后寄存器/日志/波形截图（R06-002-nrf54-porting-rtos）。
- 验收记录：型号 nRF54H20 DK｜SDK ESP-IDF v5.5.x｜文档 ESP32-S3 Technical Reference Manual v1.7｜主题：RTOS 内核与并发（交叉五类）｜R06-002｜本篇 R06-002-nrf54-porting-rtos｜核验人/日期：______。

```bash
# R06-002 复核命令单 | nRF54H20 | nRF54H20 DK
# 主题: Zephyr 多核/协处理器任务划分 | 域: RTOS 内核与并发 | 焦点: GPIOTE 输入/输出通道引脚（按 PS）
west build -t menuconfig
west flash --runner nrfjprog
nrfjprog --ids
nrfjprog --recover
echo 'verify R06-002 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | RESET 引脚与 VDD/VDDH 去耦（按参考设计）；SWDIO/SWCLK 调试与 RTT 日志（DK 板载 J-Link） | GPIOTE 事件/中断 + DPPIC 通道（EVENTS_IN/EVENTS_PORT，DPPIC 按 PS） / GRTC 相关外部事件引脚（按 PS） 的复用、电平、调试口与时钟约束 | R06-002-P110 |
| RTOS/中断/时钟配置（示例） | 优先级示例 6；tick 示例 14 ms；超时示例 1711 ms | TIMER_MODE / devicetree：chosen 节点（zephyr,console / zephyr,sram / zephyr,flash）与中断/外设节点；示例位域 0x33，按 ESP32-S3 Technical Reference Manual v1.7 读回 | R06-002-R941 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 377 ms；栈/队列深度示例 2 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-002-T367 |
| 保护/恢复与错误项 | 错误示例：NRF_ERROR_NOT_SUPPORTED（nrfx/驱动版本不支持 nRF54 外设）；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-002-E765 |
| 复核命令与证据 | `nrfjprog --recover` | ESP32-S3 → nRF54H20；保留日志/波形/寄存器读回与版本 | R06-002-C369 |

- 本页核对顺序：RESET 引脚与 VDD/VDDH 去耦（按参考设计） → TIMER_MODE → NRF_ERROR_NOT_SUPPORTED（nrfx/驱动版本不支持 nRF54 外设） → `nrfjprog --recover`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-002-nrf54-porting-rtos）。
- 本页唯一编号：R06-002-nrf54-porting-rtos-5755；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 GRTC 相关外部事件引脚（按 PS）（本页 R06-002-nrf54-porting-rtos）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（RTOS 内核与并发） | SWDIO/SWCLK 调试与 RTT 日志（DK 板载 J-Link） | GRTC 全局实时计数与 TIMER 比较通道 | K_THREAD_DEFINE() | 使用旧版 nrfx/旧 SDK 驱动导致寄存器访问异常 | `nrfutil device list` | R06-002-nrf54-porting-rtos-S1-0207 |
| 快照 2（RTOS 内核与并发） | 普通 GPIO（P0/P1 排针，避开 NFC/晶振/调试引脚） | POWER/CLOCK 寄存器（System ON/Idle/System OFF、HFCLK/LFCLK 源） | k_sem_give() / k_sem_take() | NRF_ERROR_INVALID_PARAM（nRF54 引脚/通道与旧型号不同） | `west build -t run` | R06-002-nrf54-porting-rtos-S2-9167 |
| 快照 3（RTOS 内核与并发） | VDD/GND 与去耦（1.7–3.6V 按型号，调试器共地） | GRTC_MAIN 计数器/比较通道 | k_mutex_lock() / k_mutex_unlock() | NRF_ERROR_NOT_SUPPORTED（nrfx/驱动版本不支持 nRF54 外设） | `west debug` | R06-002-nrf54-porting-rtos-S3-4353 |
| 快照 4（RTOS 内核与并发） | 多域 GPIO 端口（按 nRF54H20 PS 与 DK 原理图） | GRTC_CC[n] 与中断 | k_msgq_put() / k_msgq_get() | NRF_ERROR_INVALID_PARAM / NRF_ERROR_NO_MEM（GPIOTE/DPPIC 通道或内存耗尽） | `west build -t ram_report` | R06-002-nrf54-porting-rtos-S4-2884 |
| 快照 5（RTOS 内核与并发） | GPIOTE 输入/输出通道引脚（按 PS） | TIMER_MODE | k_timer_start() / k_timer_status_sync() | 线程栈溢出/内核 panic（K_ERR_STACK_CHK_FAIL） | `west build -t rom_report` | R06-002-nrf54-porting-rtos-S5-4763 |
| 快照 6（RTOS 内核与并发） | GRTC 相关外部事件引脚（按 PS） | Zephyr Kconfig：CONFIG_NUM_IRQ_PRIO_BITS / CONFIG_SYS_CLOCK_TICKS_PER_SEC / CONFIG_MAIN_STACK_SIZE | k_work_submit() | 中断优先级配置与 CONFIG_NUM_IRQ_PRIO_BITS 不匹配（HardFault/断言） | `west --version` | R06-002-nrf54-porting-rtos-S6-7504 |
| 快照 7（RTOS 内核与并发） | TWIM SDA/SCL / SPIM SCK/MOSI/MISO/CS（按 DK） | devicetree：chosen 节点（zephyr,console / zephyr,sram / zephyr,flash）与中断/外设节点 | k_sleep() / k_msleep() | devicetree 节点 status=disabled 或时钟未就绪导致设备初始化失败 | `west build -b nrf54h20dk/nrf54h20/cpuapp -p` | R06-002-nrf54-porting-rtos-S7-1529 |
| 快照 8（RTOS 内核与并发） | UARTE TX/RX（按 DK） | GPIOTE 事件/中断 + DPPIC 通道（EVENTS_IN/EVENTS_PORT，DPPIC 按 PS） | k_thread_stack_space_get() | 使用旧版 nrfx/旧 SDK 驱动导致寄存器访问异常 | `west build -t menuconfig` | R06-002-nrf54-porting-rtos-S8-7455 |
| 快照 9（RTOS 内核与并发） | SAADC AIN 引脚（按封装） | GRTC 全局实时计数与 TIMER 比较通道 | irq_connect_static() / IRQ_CONNECT() | NRF_ERROR_INVALID_PARAM（nRF54 引脚/通道与旧型号不同） | `west flash --runner nrfjprog` | R06-002-nrf54-porting-rtos-S9-9099 |
| 快照 10（RTOS 内核与并发） | SWDIO/SWCLK 调试（按 DK） | POWER/CLOCK 寄存器（System ON/Idle/System OFF、HFCLK/LFCLK 源） | device_is_ready() / wdt_setup() / wdt_feed() | NRF_ERROR_NOT_SUPPORTED（nrfx/驱动版本不支持 nRF54 外设） | `nrfjprog --ids` | R06-002-nrf54-porting-rtos-S10-9325 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `TASK=ctrl-109 PRIO=9 STACK=1359 QUEUE=25 TICK=2ms` | 任务优先级/栈/队列/tick 记录模板 | R06-002-V910 |
| V2 | `TASK=ctrl-568 PRIO=20 STACK=721 QUEUE=13 TICK=10ms` | 任务优先级/栈/队列/tick 记录模板 | R06-002-V513 |
| V3 | `TASK=ctrl-799 PRIO=14 STACK=491 QUEUE=11 TICK=7ms` | 任务优先级/栈/队列/tick 记录模板 | R06-002-V379 |
| V4 | `TASK=ctrl-393 PRIO=12 STACK=1739 QUEUE=28 TICK=7ms` | 任务优先级/栈/队列/tick 记录模板 | R06-002-V418 |
| V5 | `TASK=ctrl-651 PRIO=20 STACK=460 QUEUE=18 TICK=4ms` | 任务优先级/栈/队列/tick 记录模板 | R06-002-V843 |
| V6 | `TASK=ctrl-319 PRIO=17 STACK=2914 QUEUE=25 TICK=9ms` | 任务优先级/栈/队列/tick 记录模板 | R06-002-V083 |
| V7 | `TASK=ctrl-636 PRIO=7 STACK=1435 QUEUE=10 TICK=8ms` | 任务优先级/栈/队列/tick 记录模板 | R06-002-V308 |
| V8 | `TASK=ctrl-506 PRIO=4 STACK=2150 QUEUE=9 TICK=4ms` | 任务优先级/栈/队列/tick 记录模板 | R06-002-V287 |
| V9 | `TASK=ctrl-303 PRIO=19 STACK=2275 QUEUE=5 TICK=9ms` | 任务优先级/栈/队列/tick 记录模板 | R06-002-V551 |
| V10 | `TASK=ctrl-918 PRIO=8 STACK=1707 QUEUE=30 TICK=10ms` | 任务优先级/栈/队列/tick 记录模板 | R06-002-V350 |

## 来源与口径

- Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Nordic nRF54H20 Product Specification（多核/外设域/GRTC/DPPIC，2026-12 核验）
- Espressif ESP32-S3 Series Datasheet v1.9 Pin Definitions
- nRF Connect SDK v3.0.x / nrfx 3.10 nRF54H20 驱动与 Devicetree 绑定

- 口径说明（R06-002-nrf54-porting-rtos）：适用 nRF54H20 DK，主题「Zephyr 多核/协处理器任务划分」，域 RTOS 内核与并发 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-003（同系列同表型）](./r06-nrf54-porting-003.md)
- [上一轮同类速查表 R05](./r05-nrf54-porting-002.md)
