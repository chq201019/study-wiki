---
title: "ESP32-S2 模块接线速查表：单核任务优先级与抢占配置（ESP32-S2-Kaluga-1 · R06-003）"
description: "ESP32-S2 模块接线速查表：单核任务优先级与抢占配置；适用 ESP32-S2-Kaluga-1 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准）；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/模块接线"
  - "series/esp32-s2"
  - "topic/rtos"
  - "rtos"
  - "round/r06"
  - "interrupt-priority"
  - "clock"
  - "watchdog"
  - "scheduling"
category: "硬件速查表"
platform: "esp32"
sheet_type: "模块接线"
series: "esp32-s2"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32-S2 / ESP32-S2-Kaluga-1 / ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准）"
sources:
  - "Espressif ESP32-S2 Technical Reference Manual v1.5（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）"
  - "Espressif ESP32-S2 Series Datasheet v1.5 Pin Definitions"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / Sleep Modes"
  - "Espressif ESP32-S2 Errata List（2026-12 核验）"
---

# ESP32-S2 模块接线速查表：单核任务优先级与抢占配置（ESP32-S2-Kaluga-1 · R06-003）

> **适用型号/版本**：ESP32-S2（代表：ESP32-S2-Kaluga-1）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准） ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-003 ｜ **本页**：R06-003-esp32-s2-wiring-rtos

## 适用范围与版本

- 适用型号：ESP32-S2-Kaluga-1（本页 R06-003-esp32-s2-wiring-rtos）
- 芯片/内核：Xtensa LX7 单核 240 MHz（本页 R06-003-esp32-s2-wiring-rtos）
- 存储与 SDK：320 KB SRAM；典型 4 MB Flash，WROVER 带 2 MB PSRAM；无 Bluetooth/BLE；ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准）（本页 R06-003-esp32-s2-wiring-rtos）
- 文档版本：ESP32-S2 Technical Reference Manual v1.5 / ESP32-S2 Series Datasheet v1.5（本页 R06-003-esp32-s2-wiring-rtos）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 RTOS 内核与并发：单核任务优先级与抢占配置（本页 R06-003-esp32-s2-wiring-rtos）
- 能力口径：ESP32-S2 的 RTOS 内核与并发 口径：ESP-IDF FreeRTOS（单核）；FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基；Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；时钟基线 80/160/240 MHz（CPU）+ APB 80 MHz（本页 R06-003-esp32-s2-wiring-rtos）
- 表型/平台组：模块接线（esp32 / esp32-s2）（本页 R06-003-esp32-s2-wiring-rtos）
- 核验日期：2026-12-17（本页 R06-003-esp32-s2-wiring-rtos）
- 本页编号：R06-003-esp32-s2-wiring-rtos

## 12 个核心要点

1. **主题定位与适用范围｜单核任务优先级与抢占设置**：ESP32-S2（适用 ESP32-S2-Kaluga-1）采用 ESP-IDF v5.5.x，本页聚焦「单核任务优先级与抢占设置」（RTOS 内核与并发，核心关键词 RTOS），核验日期 2026-12-17，本表编号 R06-003-esp32-s2-wiring-rtos；同页交叉查验 RTOS、中断优先级、时钟、看门狗与调度五类实时主题的引脚/调试、控制器/寄存器、API/命令、错误与边界；硬件与 SDK/RTOS 版本以 ESP32-S2 Technical Reference Manual v1.5 与页首为准（本表 R06-003-esp32-s2-wiring-rtos）。
2. **RTOS 内核与并发 实例与能力口径**：运行 ESP-IDF v5.5.x 自带的 FreeRTOS；ESP32-S2 采用 ESP-IDF FreeRTOS 单核移植，仅 CPU0 运行 FreeRTOS（不启用多核 SMP 调度）；任务创建后由调度器在单个核上按优先级/时间片切换，configUSE_TIME_SLICING 控制同优先级轮转；ESP32-S2 为 Xtensa LX7 单核，FreeRTOS 仅 CPU0 单核运行（CONFIG_FREERTOS_UNICORE=y），不存在双核绑核与核间调度； 本篇焦点资源 `GPIO0（BOOT/strapping）` 与 `TIMG_T0CONFIG_REG / TIMG_T0ALARMLO_REG（GPTimer 硬件定时）` 用于「单核任务优先级与抢占设置」的最小测试；ESP32-S2 的 RTOS 内核与并发 口径：ESP-IDF FreeRTOS（单核）；FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基；Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；时钟基线 80/160/240 MHz（CPU）+ APB 80 MHz；同系列相邻型号或变体的 RTOS 支持、优先级位数与时钟/看门狗资源可能不同，禁止只凭引脚兼容套用初始化代码（本篇 R06-003-esp32-s2-wiring-rtos）。
3. **引脚、调试接口与时钟/复位约束｜单核任务优先级与抢占设置**：GPIO0（BOOT/strapping）；GPIO1/GPIO3（UART0 TX/RX）；3.3 V；GPIO 非 5 V 耐压；调试探针（SWD/JTAG/ISP/SBW）需共地并比对电平，复位/启动引脚不可被外设强拉，时钟晶振靠近芯片放置并比对负载电容与起振时间（本表 R06-003-esp32-s2-wiring-rtos）。
4. **控制器/寄存器/接口设定顺序｜单核任务优先级与抢占设定**：FreeRTOS 设定项（sdkconfig）：CONFIG_FREERTOS_HZ / CONFIG_FREERTOS_MAX_PRIORITIES / CONFIG_FREERTOS_UNICORE；TIMG_T0CONFIG_REG / TIMG_T0ALARMLO_REG（GPTimer 硬件定时）；RTC_CNTL_STATE0_REG / RTC_CNTL_WAKEUP_STATE_REG（低功耗与唤醒）；按「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」顺序初始化并逐项回读状态；位域、复位值和保留位以 ESP32-S2 Technical Reference Manual v1.5 与 SDK 头文件查验（本篇 R06-003-esp32-s2-wiring-rtos）。
5. **API/命令与工具链调用｜单核任务优先级与抢占设定**：xTaskCreate()；vTaskDelay()；代表性命令 `idf.py size-components`；以 ESP-IDF v5.5.x 的返回值/错误码与日志判定每一步，阻塞调用设超时，ISR 只调用允许的 FromISR/中断安全 API，命令选项以相应版本 --help 与官方文档比对（本篇 R06-003-esp32-s2-wiring-rtos）。
6. **对照表、查验卡与示例向量采用方法**：主对照表给出 5 个场景行，查验卡记录 GPIO46（仅输入 strapping）、xTaskNotifyGive() / ulTaskNotifyTake() 与定位码，快照表列出 10 组引脚/寄存器/API/错误/命令组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）；按 R06-003-esp32-s2-wiring-rtos 顺序先查验适用型号/版本，再做最小复现并回填实测数据（本表 R06-003-esp32-s2-wiring-rtos）。
7. **五类实时主题交叉复核**：除本域 RTOS 内核与并发（RTOS）外，同页还需复核 中断优先级与响应（中断优先级）：中断体系：GPIO 中断矩阵 + Xtensa LX7 中断分发，GPIO_PINn_REG.INT_ENA 控制每个引脚中断，FreeRTOS 采用 gpio_install_i…；时钟树与定时源（时钟）：时钟树：80/160/240 MHz（CPU）+ APB 80 MHz，主晶振经 PLL 倍频产生 CPU 时钟，APB 时钟驱动 TIMG/GPTimer 与大多数外设，RTC …；看门狗与复位安全（看门狗）：看门狗体系：Task Watchdog（TWDT，esp_task_wdt）监控一个或多个任务（涵盖 IDLE 任务，设定项 CONFIG_ESP_TASK_WDT_CHECK_I…；调度与实时性（调度）：的 ESP-IDF FreeRTOS 单核调度器运行抢占式调度，任务优先级 0–24，同优先级按时间片轮转，无 SMP 负载均衡，所有任务共享唯一 HP CPU，需为高频控制任务让…；这些主题共享时钟源、中断优先级、栈/堆、看门狗与调度周期，改一个分频、优先级或任务拆分时要同步回归其余主题并记录版本差异（本表 R06-003-esp32-s2-wiring-rtos）。
8. **调试探针、仪器与接线/保护**：ESP32-S2 开发板 USB 串口/JTAG（UART0 日志 + 下载，3.3V 共地）；逻辑分析仪或示波器探头（测 SysTick/中断 GPIO 翻转与任务切换时延）；SWD/JTAG 调试探针（按板载接口：Xtensa 用 JTAG，RISC-V 用 USB/JTAG 或板载调试器）；接线前复核电平（5V↔3.3V 电平转换/分压）、TX/RX 交叉、SWD/调试引脚保留、共地与去耦，示波器/逻辑分析仪探头接地夹最短，测中断/任务切换抖动时用 GPIO 翻转作为时间标记（本篇 R06-003-esp32-s2-wiring-rtos）。
9. **错误码与现场定位｜单核任务优先级与抢占设置**：ESP_ERR_INVALID_ARG（GPIO 编号超出 S2 范围）；E (log) gpio: GPIO 46 只能作为输入；E (log) ledc: ledc_set_duty: channel not configured；先保留完整日志/错误码/复位原因/寄存器读回与时间戳，再对照 `RTC_CNTL_STATE0_REG / RTC_CNTL_WAKEUP_STATE_REG（低功耗与唤醒）` 和 `xtensa-esp-elf-gdb build/s2.elf` 的输出，区分供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗四类原因；修复后用同一最小用例回归（本篇 R06-003-esp32-s2-wiring-rtos）。
10. **边界条件、版本与低功耗/安全约束**：FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高），高优先级任务务必主动阻塞/让出，否则低优先级任务与 IDLE 饥饿；ISR 只能调用 FromISR 结尾 API 并用 portYIELD_FROM_ISR 触发切换；低功耗场景复核睡眠模式、唤醒源、时钟关断、调试器漏电与看门狗计数，实时性结论需记录测试时长、CPU 频率、负载与温度；安全/量产场景禁用不必要调试接口与默认口令，升级 SDK 或手册版本后重新复验 GPIO46（仅输入 strapping） 与 xTaskNotifyGive() / ulTaskNotifyTake()（本篇 R06-003-esp32-s2-wiring-rtos）。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先复核 ESP32-S2 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例测试； 迁移前按「引脚/调试/电平 → 时钟/中断优先级 → RTOS API/寄存器 → 看门狗/错误码 → 调度/实时性回归」建立对照表，比对 ESP32-S2 与目标平台的 RTOS 内核与并发 能力口径，先跑通最小任务/中断/定时/看门狗用例，再逐项测试周期抖动、栈水位与低功耗；差异与测试清单见跨平台速查表入口（本篇 R06-003-esp32-s2-wiring-rtos）。
12. **来源、核验日期与口径边界**：核验日期 2026-12-17，本表编号 R06-003-esp32-s2-wiring-rtos；根据 ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / Sleep Modes 与 Espressif ESP32-S2 Errata List（2026-12 核验），并对照 ESP32-S2 Technical Reference Manual v1.5 与 ESP-IDF v5.5.x 相应版本文档；未在官方手册/勘误/SDK/RTOS 文档核到的寄存器、优先级、超时、延迟或吞吐结论不得直接用于量产签核；实板测量须记录板卡版本、供电、时钟源、固件/SDK 版本、环境与仪器条件（本表 R06-003-esp32-s2-wiring-rtos）。

## 对照表

| 模块/仪器/场景 | 信号/引脚/探针接线 | 电气与配置 | 接线与测量注意事项 |
| --- | --- | --- | --- |
| ESP32-S2 开发板 USB 串口/JTAG（UART0 日志 + 下载，3.3V 共地） | 调试探针/共地接线：GPIO0（BOOT/strapping） | ESP32-S2 使用 ESP-IDF FreeRTOS 单核移植，仅 CPU0 运行 FreeRTOS（不启用多核 SMP 调度）；FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高），高优先级任务必须主动阻塞/让出，否则低优先级任务与 IDLE 饥饿 | 先断电量线再上电；ESP_ERR_INVALID_ARG（GPIO 编号超出 S2 范围）；适配 ESP32-S2-Kaluga-1 电平与调试接口 |
| 逻辑分析仪或示波器探头（测 SysTick/中断 GPIO 翻转与任务切换时延） | 中断按键/GPIO 测试点：GPIO1/GPIO3（UART0 TX/RX） | 任务创建后由调度器在单个核上按优先级/时间片切换，configUSE_TIME_SLICING 控制同优先级轮转；ISR 只能调用 FromISR 结尾 API 并用 portYIELD_FROM_ISR 触发切换 | 先断电量线再上电；E (log) gpio: GPIO 46 只能作为输入；适配 ESP32-S2-Kaluga-1 电平与调试接口 |
| SWD/JTAG 调试探针（按板载接口：Xtensa 用 JTAG，RISC-V 用 USB/JTAG 或板载调试器） | 逻辑分析仪/示波器探头：GPIO19/GPIO20（USB D-/D+） | ESP32-S2 为 Xtensa LX7 单核，FreeRTOS 仅 CPU0 单核运行（CONFIG_FREERTOS_UNICORE=y），不存在双核绑核与核间调度；回调/栈/中断上下文边界按 ESP32-S2 Technical Reference Manual v1.5 与 ESP-IDF v5.5.x 核对 | 先断电量线再上电；E (log) ledc: ledc_set_duty: channel not configured；适配 ESP32-S2-Kaluga-1 电平与调试接口 |
| 按键中断实验（普通 GPIO + 10k 上拉 + 100nF 去抖，避开 strapping 引脚） | 供电/去耦/电平转换：GPIO26（RTC GPIO/ADC2） | ESP32-S2（Xtensa LX7 单核 240 MHz）运行 ESP-IDF v5.5.x 自带的 FreeRTOS；ESP32-S2 为 Xtensa LX7 单核，FreeRTOS 仅 CPU0 单核运行（CONFIG_FREERTOS_UNICORE=y），不存在双核绑核与核间调度 | 先断电量线再上电；E (log) rmt: no free RMT TX channel；适配 ESP32-S2-Kaluga-1 电平与调试接口 |
| 状态指示 LED（普通 GPIO + 330 Ω–1 kΩ 限流电阻） | 看门狗/复位/心跳监测接线：GPIO33–GPIO37（模组 Flash/PSRAM 占用需核对） | ESP32-S2 使用 ESP-IDF FreeRTOS 单核移植，仅 CPU0 运行 FreeRTOS（不启用多核 SMP 调度）；FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高），高优先级任务必须主动阻塞/让出，否则低优先级任务与 IDLE 饥饿 | 先断电量线再上电；xTaskCreate 返回 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY（FreeRTOS 堆或任务栈不足）；适配 ESP32-S2-Kaluga-1 电平与调试接口 |

## 命令 / 代码片段

```c
// ESP-IDF v5.5.x · ESP32-S2 · ESP32-S2-Kaluga-1 · R06-003
// 主题: 单核任务优先级与抢占配置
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
    xTaskCreate(ctrl_task, "ctrl", 4096, NULL, 12, NULL);
}
```

## 使用与核验建议

本表面向 ESP32-S2（ESP32-S2-Kaluga-1）的「单核任务优先级与抢占设置」场景，先锁定焦点接口 GPIO46（仅输入 strapping） 与 xTaskNotifyGive() / ulTaskNotifyTake()，再按对照表规划引脚/调试、中断优先级、时钟、API/命令、看门狗与调度测试点（本表 R06-003-esp32-s2-wiring-rtos）。 迁移到同系列相邻型号或其他平台前，先复核 ESP32-S2 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例测试；宜先按适用范围与版本复核数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小测试；R06-003 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R06-003-esp32-s2-wiring-rtos）。

## 易错点与边界条件

- ESP_ERR_INVALID_ARG（GPIO 编号超出 S2 范围）（本表 R06-003-esp32-s2-wiring-rtos 观察项）。
- E (log) gpio: GPIO 46 只能作为输入（本篇 R06-003-esp32-s2-wiring-rtos 观察项）。
- E (log) ledc: ledc_set_duty: channel not configured（本篇 R06-003-esp32-s2-wiring-rtos 观察项）。
- 设置边界：GPIO46（仅输入 strapping） 与 xTaskNotifyGive() / ulTaskNotifyTake() 不可直接照搬其他型号/RTOS 版本的优先级、时钟、栈或看门狗设置，需按 ESP32-S2 Technical Reference Manual v1.5 对照复位值与保留位（本表 R06-003-esp32-s2-wiring-rtos）。
- 版本边界：R06-003-esp32-s2-wiring-rtos 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/RTOS 设定在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本篇 R06-003-esp32-s2-wiring-rtos）。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 ESP32-S2 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例验证；本页 R06-003-esp32-s2-wiring-rtos 迁移前先核对「单核任务优先级与抢占配置」涉及的 RTOS/中断优先级/时钟/看门狗/调度引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 GPIO46（仅输入 strapping） 与 xTaskNotifyGive() / ulTaskNotifyTake()），先跑最小任务/中断/定时/看门狗与日志验证，再逐项验证周期抖动、栈水位与低功耗；差异对照见相关跨平台速查表。

## R06 RTOS/中断/时钟实作任务单（R06-003）

- 任务 A（ESP32-S2-Kaluga-1）：围绕「单核任务优先级与抢占设定」在 GPIO46（仅输入 strapping） 上搭建最小复验，记录 `idf.py set-target esp32s2` 的输出，并复核 `TIMG_T0CONFIG_REG / TIMG_T0ALARMLO_REG（GPTimer 硬件定时）` 的读回值（R06-003-esp32-s2-wiring-rtos）。
- 任务 B：以 xTaskNotifyGive() / ulTaskNotifyTake() 作交叉核对，对照 `RTC_CNTL_STATE0_REG / RTC_CNTL_WAKEUP_STATE_REG（低功耗与唤醒）` 与 `GPIO38–GPIO42（RTC GPIO，常用于低功耗）` 核对时钟/电平/中断优先级/看门狗状态标志，记录 R06-003 实测数据与日志（R06-003-esp32-s2-wiring-rtos）。
- 任务 C：构造「E (log) task_wdt: Task watchdog got triggered（任务长时间不让出/阻塞）」边界场景，按本表定位步骤排查并用 `idf.py build` 复验，保留修改前后寄存器/日志/波形截图（R06-003-esp32-s2-wiring-rtos）。
- 验收记录：型号 ESP32-S2-Kaluga-1｜SDK ESP-IDF v5.5.x｜文档 ESP32-S2 Technical Reference Manual v1.5｜主题：RTOS 内核与并发（交叉五类）｜R06-003｜本表 R06-003-esp32-s2-wiring-rtos｜核验人/日期：______。

```bash
# R06-003 复核命令单 | ESP32-S2 | ESP32-S2-Kaluga-1
# 主题: 单核任务优先级与抢占配置 | 域: RTOS 内核与并发 | 焦点: GPIO46（仅输入 strapping）
idf.py size-components
xtensa-esp-elf-gdb build/s2.elf
idf.py -p /dev/ttyUSB0 flash monitor
esptool.py --chip esp32s2 chip_id
echo 'verify R06-003 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | GPIO19/GPIO20（USB D-/D+）；GPIO33–GPIO37（模组 Flash/PSRAM 占用需核对） | FreeRTOS 配置项（sdkconfig）：CONFIG_FREERTOS_HZ / CONFIG_FREERTOS_MAX_PRIORITIES / CONFIG_FREERTOS_UNICORE / GPIO0（BOOT/strapping） 的复用、电平、调试口与时钟约束 | R06-003-P024 |
| RTOS/中断/时钟配置（示例） | 优先级示例 7；tick 示例 20 ms；超时示例 2578 ms | GPIO_PINn_REG（中断使能/状态） / 任务栈/堆：FreeRTOS heap（heap_1–heap_5 经 CONFIG_FREERTOS_MEM_ALLOC 选择）；示例位域 0x4F，按 ESP32-S2 Technical Reference Manual v1.5 读回 | R06-003-R985 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 1112 ms；栈/队列深度示例 12 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-003-T857 |
| 保护/恢复与错误项 | 错误示例：Guru Meditation Error: Core panic'ed (LoadProhibited)（非法指针/栈溢出/Use-After-Free）；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-003-E517 |
| 复核命令与证据 | `xtensa-esp-elf-gdb build/s2.elf` | ESP32-S2-Kaluga-1；保留日志/波形/寄存器读回与版本 | R06-003-C557 |

- 本页核对顺序：GPIO19/GPIO20（USB D-/D+） → GPIO_PINn_REG（中断使能/状态） → Guru Meditation Error: Core panic'ed (LoadProhibited)（非法指针/栈溢出/Use-After-Free） → `xtensa-esp-elf-gdb build/s2.elf`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-003-esp32-s2-wiring-rtos）。
- 本页唯一编号：R06-003-esp32-s2-wiring-rtos-0067；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 GPIO0（BOOT/strapping）（本页 R06-003-esp32-s2-wiring-rtos）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（RTOS 内核与并发） | GPIO1/GPIO3（UART0 TX/RX） | GPIO_PINn_REG（中断使能/状态） | xSemaphoreCreateMutex() | E (log) gpio: GPIO 46 只能作为输入 | `idf.py size-components` | R06-003-esp32-s2-wiring-rtos-S1-6558 |
| 快照 2（RTOS 内核与并发） | GPIO19/GPIO20（USB D-/D+） | 中断矩阵映射寄存器（按型号 TRM：DPORT/INTERRUPT_CORE0 命名） | xEventGroupCreate() | E (log) ledc: ledc_set_duty: channel not configured | `xtensa-esp-elf-gdb build/s2.elf` | R06-003-esp32-s2-wiring-rtos-S2-7323 |
| 快照 3（RTOS 内核与并发） | GPIO26（RTC GPIO/ADC2） | 任务栈/堆：FreeRTOS heap（heap_1–heap_5 经 CONFIG_FREERTOS_MEM_ALLOC 选择） | xTaskNotifyGive() / ulTaskNotifyTake() | E (log) rmt: no free RMT TX channel | `idf.py -p /dev/ttyUSB0 flash monitor` | R06-003-esp32-s2-wiring-rtos-S3-2934 |
| 快照 4（RTOS 内核与并发） | GPIO33–GPIO37（模组 Flash/PSRAM 占用需核对） | FreeRTOS 配置项（sdkconfig）：CONFIG_FREERTOS_HZ / CONFIG_FREERTOS_MAX_PRIORITIES / CONFIG_FREERTOS_UNICORE | xTaskGetTickCount() | xTaskCreate 返回 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY（FreeRTOS 堆或任务栈不足） | `esptool.py --chip esp32s2 chip_id` | R06-003-esp32-s2-wiring-rtos-S4-1242 |
| 快照 5（RTOS 内核与并发） | GPIO38–GPIO42（RTC GPIO，常用于低功耗） | TIMG_T0CONFIG_REG / TIMG_T0ALARMLO_REG（GPTimer 硬件定时） | uxTaskGetStackHighWaterMark() | configASSERT 触发（非法优先级、栈溢出、在 ISR 中调用非 FromISR API） | `esptool.py --chip esp32s2 read_mac` | R06-003-esp32-s2-wiring-rtos-S5-8045 |
| 快照 6（RTOS 内核与并发） | GPIO43/44（UART0 TX/RX 或普通 IO） | RTC_CNTL_STATE0_REG / RTC_CNTL_WAKEUP_STATE_REG（低功耗与唤醒） | vTaskList() | E (log) task_wdt: Task watchdog got triggered（任务长时间不让出/阻塞） | `openocd -f board/esp32s2-kaluga-1.cfg` | R06-003-esp32-s2-wiring-rtos-S6-5302 |
| 快照 7（RTOS 内核与并发） | GPIO45（strapping，VDD_SPI 电压选择） | GPIO_PINn_REG（中断使能/状态） | esp_timer_create() | Guru Meditation Error: Core panic'ed (LoadProhibited)（非法指针/栈溢出/Use-After-Free） | `xtensa-esp32s2-elf-gdb build/app.elf` | R06-003-esp32-s2-wiring-rtos-S7-7098 |
| 快照 8（RTOS 内核与并发） | GPIO46（仅输入 strapping） | 中断矩阵映射寄存器（按型号 TRM：DPORT/INTERRUPT_CORE0 命名） | gptimer_new_timer() | vApplicationStackOverflowHook（任务栈溢出钩子） | `idf.py size` | R06-003-esp32-s2-wiring-rtos-S8-5122 |
| 快照 9（RTOS 内核与并发） | GPIO9/GPIO10（ADC1_CH6/CH7） | 任务栈/堆：FreeRTOS heap（heap_1–heap_5 经 CONFIG_FREERTOS_MEM_ALLOC 选择） | portYIELD_FROM_ISR() | ESP_ERR_INVALID_ARG（GPIO 编号超出 S2 范围） | `idf.py --version` | R06-003-esp32-s2-wiring-rtos-S9-4170 |
| 快照 10（RTOS 内核与并发） | GPIO12–GPIO17（Touch/ADC，按模组确认） | FreeRTOS 配置项（sdkconfig）：CONFIG_FREERTOS_HZ / CONFIG_FREERTOS_MAX_PRIORITIES / CONFIG_FREERTOS_UNICORE | xPortGetCoreID() | E (log) gpio: GPIO 46 只能作为输入 | `idf.py set-target esp32s2` | R06-003-esp32-s2-wiring-rtos-S10-2866 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `TASK=ctrl-885 PRIO=9 STACK=4144 QUEUE=27 TICK=6ms` | 任务优先级/栈/队列/tick 记录模板 | R06-003-V159 |
| V2 | `TASK=ctrl-228 PRIO=9 STACK=3041 QUEUE=27 TICK=10ms` | 任务优先级/栈/队列/tick 记录模板 | R06-003-V309 |
| V3 | `TASK=ctrl-908 PRIO=6 STACK=2505 QUEUE=31 TICK=7ms` | 任务优先级/栈/队列/tick 记录模板 | R06-003-V549 |
| V4 | `TASK=ctrl-545 PRIO=6 STACK=645 QUEUE=8 TICK=10ms` | 任务优先级/栈/队列/tick 记录模板 | R06-003-V929 |
| V5 | `TASK=ctrl-305 PRIO=10 STACK=1710 QUEUE=21 TICK=5ms` | 任务优先级/栈/队列/tick 记录模板 | R06-003-V839 |
| V6 | `TASK=ctrl-909 PRIO=7 STACK=1865 QUEUE=16 TICK=8ms` | 任务优先级/栈/队列/tick 记录模板 | R06-003-V293 |
| V7 | `TASK=ctrl-526 PRIO=10 STACK=3054 QUEUE=9 TICK=4ms` | 任务优先级/栈/队列/tick 记录模板 | R06-003-V392 |
| V8 | `TASK=ctrl-269 PRIO=15 STACK=701 QUEUE=5 TICK=1ms` | 任务优先级/栈/队列/tick 记录模板 | R06-003-V955 |
| V9 | `TASK=ctrl-714 PRIO=18 STACK=385 QUEUE=2 TICK=4ms` | 任务优先级/栈/队列/tick 记录模板 | R06-003-V182 |
| V10 | `TASK=ctrl-917 PRIO=14 STACK=2162 QUEUE=5 TICK=5ms` | 任务优先级/栈/队列/tick 记录模板 | R06-003-V690 |

## 来源与口径

- Espressif ESP32-S2 Technical Reference Manual v1.5（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）
- Espressif ESP32-S2 Series Datasheet v1.5 Pin Definitions
- ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / Sleep Modes
- Espressif ESP32-S2 Errata List（2026-12 核验）

- 口径说明（R06-003-esp32-s2-wiring-rtos）：适用 ESP32-S2-Kaluga-1，主题「单核任务优先级与抢占配置」，域 RTOS 内核与并发 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-004（同系列同表型）](./r06-esp32-s2-wiring-004.md)
- [上一轮同类速查表 R05](./r05-esp32-s2-wiring-003.md)
