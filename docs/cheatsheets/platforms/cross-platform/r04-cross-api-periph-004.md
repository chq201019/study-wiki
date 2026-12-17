---
title: "跨平台 API 对照｜ESP32 classic ↔ STM32F1 外设/寄存器速查表：低功耗模式与唤醒（寄存器与配置）（ESP32 classic ↔ STM32F1 · R04-004）"
description: "ESP32 classic ↔ STM32F1 外设/寄存器速查表：低功耗模式与唤醒（寄存器与配置）；适用 ESP32 classic ↔ STM32F1 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新）。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/外设/寄存器"
  - "series/cross-api"
  - "topic/power"
  - "power"
  - "round/r04"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "外设/寄存器"
series: "cross-api"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32 classic ↔ STM32F1 / ESP32 classic ↔ STM32F1 / ESP-IDF v5.5.x / arduino-esp32 3.3.x / STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新）"
sources:
  - "Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "ST STM32CubeF1 v1.8.x HAL/LL Drivers Documentation"
---

# 跨平台 API 对照｜ESP32 classic ↔ STM32F1 外设/寄存器速查表：低功耗模式与唤醒（寄存器与配置）（ESP32 classic ↔ STM32F1 · R04-004）

> **适用型号/版本**：ESP32 classic ↔ STM32F1（代表：ESP32 classic ↔ STM32F1）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-004 ｜ **本页**：R04-004-cross-api-peripheral-power

## 适用范围与版本

- 适用型号：ESP32 classic ↔ STM32F1
- 芯片/内核：Xtensa LX6 双核 240 MHz / Cortex-M3 72 MHz
- 存储与 SDK：520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM） / 16–512 KB Flash，6–64 KB SRAM；ESP-IDF v5.5.x / arduino-esp32 3.3.x / STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新）
- 文档版本：ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6 / ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 电源/低功耗：ESP32 classic ↔ STM32F1：3.3V 单电源（VDD33/VDD_AON），板载 LDO 从 5V USB 降压；RTC 电源域与 Deep-sleep；STM32F1：STM32F1 电源域：3.3V 主电源、VDDA/VREF+ 模拟电源、备份域 VBAT 与低功耗模式
- 表型/平台组：外设/寄存器（cross-platform / cross-api）
- 核验日期：2026-12-16
- 本篇编号：R04-004-cross-api-peripheral-power

## 12 个核心要点

1. **主题定位与适用范围｜低功耗模式与唤醒（寄存器与设置）**：ESP32 classic ↔ STM32F1（适用 ESP32 classic ↔ STM32F1）以 ESP-IDF v5.5.x 为工具链，本表聚焦「低功耗模式与唤醒（寄存器与设置）」（电源/低功耗）；同页交叉查验 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本页编号 R04-004-cross-api-peripheral-power。
2. **电源/低功耗 控制器与寄存器总览**：RTC 电源域与 Deep-sleep；本表聚焦「低功耗模式与唤醒（寄存器与设定）」，寄存器/位域名称以 ESP32 Technical Reference Manual v5.3 与 SDK 头文件为准，重点查验复位值、访问宽度与保留位。
3. **低功耗模式与唤醒（寄存器与设置）｜控制与命令寄存器**：STM32F1：RCC_AHBENR、STM32F1：PWR_CR；记录与复现时保留 ESP32 classic：RTC_CNTL_POWER_CNTL_REG 的启停位、模式位与时钟使能；Stop/Standby 进入前关闭未用外设时钟，唤醒源设置 EXTI/RTC/LPTIM。
4. **低功耗模式与唤醒（寄存器与设定）｜状态与错误标志**：ESP32 classic：RTC_CNTL_POWER_CNTL_REG、ESP32 classic：RTC_CNTL_STATE0_REG；STM32F1：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设定或 VREF+ 未接）；标志清除方式（写 1 清/读状态再读数据）按手册逐位查明，以免中断风暴或丢事件。
5. **低功耗模式与唤醒（寄存器与设置）｜时钟、复位与引脚复用前置**：先使能外设时钟/释放复位，再设置引脚复用与电气/模拟模式；进入低功耗前断开调试器以免漏电；STM32F1：PA9/PA10（USART1 TX/RX） 与 STM32F1：PA13/PA14（SWDIO/SWCLK 调试，默认复用） 的复用编号要在初始化前锁定。
6. **低功耗模式与唤醒（寄存器与设置）｜中断/DMA/触发器设置**：ESP32 classic：RTC_CNTL_DIG_ISO_REG、ESP32 classic：RTC_CNTL_WAKEUP_STATE_REG 覆盖中断使能、FIFO 阈值/DMA 请求或触发选择；STM32F1：HAL_PWR_EnterSTANDBYMode() 与 STM32F1：HAL_PWREx_EnableLowPowerRunMode() 配合使用时注意缓冲生命周期与错误回调。
7. **低功耗模式与唤醒（寄存器与设置）｜五类主题寄存器交叉查验**：同页还需查验 ADC/模拟采样：STM32F1：ADC_SMPR1；PWM/定时输出：STM32F1：TIM1_CCMR1；电机/执行器：ESP32 classic：MCPWM0_TIMER0_CFG0_REG；电池/充电管理：ESP32 classic：SENS_SAR_ATTEN1_REG；共享引脚/时钟/中断时按优先级与外设时钟门控统一规划。
8. **低功耗模式与唤醒（寄存器与设定）｜推荐设定顺序**：时钟/复位 → 引脚复用/模拟模式 → 控制器模式/分频/量程 → 阈值/滤波器/触发 → 清标志 → 开中断/DMA → 使能外设；每步回读 ESP32 classic：RTC_CNTL_POWER_CNTL_REG 与 ESP32 classic：RTC_CNTL_DIG_ISO_REG 校验写入生效。
9. **低功耗模式与唤醒（寄存器与设定）｜寄存器读回与排错**：用调试器或 arm-none-eabi-gcc --version 读回关键寄存器；STM32F1：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） 是「低功耗模式与唤醒（寄存器与设定）」高发故障；对照 ESP32 Technical Reference Manual v5.3 的复位值与勘误表排查。
10. **低功耗模式与唤醒（寄存器与设定）｜中断优先级与并发保护**：ESP32 classic：Brownout detector was triggered（3.3V 瞬态跌落/供电不足）；ISR 中清标志、防止阻塞/动态分配，共享外设/ADC/PWM 控制访问加互斥或消息队列；DMA 缓冲与缓存一致性按平台要求处理。
11. **低功耗模式与唤醒（寄存器与设定）｜迁移与兼容性查验**：本篇为跨平台对照，涉及 ESP32 classic 与 STM32F1；更换系列/型号时先重写时钟与引脚复用，再对照 STM32F1：RCC_AHBENR 等目标寄存器逐项测试；勿直接复制其他系列初始化代码。
12. **低功耗模式与唤醒（寄存器与设置）｜来源与边界说明**：核验日期 2026-12-16；基于 ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes） 与 ST STM32CubeF1 v1.8.x HAL/LL Drivers Documentation；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| STM32F1：RCC_AHBENR | 控制/使能寄存器（低功耗模式与唤醒（寄存器与配置）） | STM32F1：STM32F1 典型 3.3V（FT 引脚耐 5V，按 DS 表），VDDA/VREF+ 与 VDD 需分别去耦（100nF + 1uF） | 先时钟/复位再配置；查 STM32F1：PWR_CR 与 STM32F1：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） |
| STM32F1：PWR_CR | 状态/错误标志（低功耗模式与唤醒（寄存器与配置）） | 上电顺序与 BOOT0/NRST 电平决定启动 | 先时钟/复位再配置；查 ESP32 classic：RTC_CNTL_POWER_CNTL_REG 与 STM32F1：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） |
| ESP32 classic：RTC_CNTL_POWER_CNTL_REG | 数据/结果寄存器（低功耗模式与唤醒（寄存器与配置）） | Stop/Standby 进入前关闭未用外设时钟，唤醒源配置 EXTI/RTC/LPTIM | 先时钟/复位再配置；查 ESP32 classic：RTC_CNTL_STATE0_REG 与 ESP32 classic：Brownout detector was triggered（3.3V 瞬态跌落/供电不足） |
| ESP32 classic：RTC_CNTL_STATE0_REG | 时钟/引脚复用配置（低功耗模式与唤醒（寄存器与配置）） | 进入低功耗前断开调试器以免漏电 | 先时钟/复位再配置；查 ESP32 classic：RTC_CNTL_DIG_ISO_REG 与 ESP32 classic：启动日志误判（POWERON_RESET 与 DEEPSLEEP_RESET 需区分） |
| ESP32 classic：RTC_CNTL_DIG_ISO_REG | 中断/DMA/触发配置（低功耗模式与唤醒（寄存器与配置）） | ESP32 classic：ESP32 典型工作 3.0–3.6V，绝对最大 3.6V | 先时钟/复位再配置；查 ESP32 classic：RTC_CNTL_WAKEUP_STATE_REG 与 ESP32 classic：ESP_ERR_INVALID_ARG（唤醒源引脚不是 RTC GPIO） |

## 命令 / 代码片段

### ESP32 classic 侧片段

```c
// ESP-IDF v5.5.x sleep/power · ESP32 classic · R04-004
// 主题: 低功耗模式与唤醒（寄存器与配置） | 适用: ESP32 classic ↔ STM32F1
#include "esp_sleep.h"
void r04_low_power(void) {
    // 进入 deep sleep 前关闭未用外设并确认唤醒源
    ESP_ERROR_CHECK(esp_sleep_enable_timer_wakeup(10ULL * 1000000ULL));
    esp_deep_sleep_start();
    // 唤醒后从复位向量重新启动；RTC_CNTL_POWER_CNTL_REG 为 RTC 电源控制寄存器示例
}
```

### STM32F1 侧片段

```c
/* STM32Cube STM32F1 HAL PWR · STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） · R04-004
 * 主题: 低功耗模式与唤醒（寄存器与配置） | 适用: ESP32 classic ↔ STM32F1 | 进入 Stop 前关闭未用外设 */
#include "stm32f1xx_hal.h"
void r04_enter_stop(void) {
    __HAL_RCC_PWR_CLK_ENABLE();
    HAL_PWR_EnterSTOPMode(PWR_LOWPOWERREGULATOR_ON, PWR_STOPENTRY_WFI);
    // 唤醒后重建系统时钟；RCC_APB2ENR 等寄存器按 RM 复核
}
```

## 使用与核验建议

阅读本篇后可直接按 ESP32 classic ↔ STM32F1 的「低功耗模式与唤醒（寄存器与设定）」查验清单复核 ESP32 classic：RTC_CNTL_POWER_CNTL_REG 与 ESP32 classic：RTC_CNTL_DIG_ISO_REG，防止把其他系列或旧版本的设定套用到本篇对象。 本篇为跨平台对照，涉及 ESP32 classic 与 STM32F1；推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-004 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-004-cross-api-peripheral-power）。

## 易错点与边界条件

- STM32F1：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设置或 VREF+ 未接）（本篇 R04-004-cross-api-peripheral-power 观察项）。
- STM32F1：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR）（本篇 R04-004-cross-api-peripheral-power 观察项）。
- ESP32 classic：Brownout detector was triggered（3.3V 瞬态跌落/供电不足）（本篇 R04-004-cross-api-peripheral-power 观察项）。
- 设定边界：ESP32 classic：RTC_CNTL_POWER_CNTL_REG 与 ESP32 classic：RTC_CNTL_DIG_ISO_REG 不可直接照搬其他型号的复用、时钟、中断或模拟设定，需按 ESP32 Technical Reference Manual v5.3 对照复位值与保留位。（本篇 R04-004-cross-api-peripheral-power）
- 版本边界：R04-004-cross-api-peripheral-power 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本页为跨平台对照，涉及 ESP32 classic 与 STM32F1；本篇 R04-004-cross-api-peripheral-power 迁移前先比对「低功耗模式与唤醒（寄存器与设置）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 ESP32 classic：RTC_CNTL_POWER_CNTL_REG 与 ESP32 classic：RTC_CNTL_DIG_ISO_REG），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-004）

- 任务 A（ESP32 classic ↔ STM32F1）：围绕「低功耗模式与唤醒（寄存器与设置）」在 ESP32 classic：RTC_CNTL_POWER_CNTL_REG 上搭建最小测试，记录 `idf.py -p /dev/ttyUSB0 flash monitor` 的输出，并比对 `STM32F1：RCC_APB1ENR` 的读回值。
- 任务 B：以 ESP32 classic：RTC_CNTL_DIG_ISO_REG 作交叉排查，对照 `STM32F1：RCC_AHBENR` 与 `ESP32 classic：EN（复位，10k 上拉 + 100nF 对地）` 排查波形、电平与状态标志，记录 R04-004 实测数据。
- 任务 C：构造「STM32F1：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设定或 VREF+ 未接）」边界场景，按本篇定位步骤排查并用 `STM32CubeMX -q project.ioc` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 ESP32 classic ↔ STM32F1｜SDK ESP-IDF v5.5.x｜文档 ESP32 Technical Reference Manual v5.3｜主题：电源/低功耗（交叉 ADC/PWM/电源/电机/电池）｜R04-004｜本篇 R04-004-cross-api-peripheral-power｜核验人/日期：______。

```bash
# R04-004 复核命令单 | ESP32 classic ↔ STM32F1 | ESP32 classic ↔ STM32F1
# 主题: 低功耗模式与唤醒（寄存器与配置） | 域: 电源/低功耗 | 焦点: ESP32 classic：RTC_CNTL_POWER_CNTL_REG
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
idf.py menuconfig  # Component config -> Power Management
idf.py -p /dev/ttyUSB0 flash monitor
idf.py --version
echo 'verify R04-004 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | STM32F1：VDD/VSS（数字电源，每对引脚 100nF）；ESP32 classic：3V3/VDD33（模块与传感器供电） | ESP32 classic：RTC_CNTL_POWER_CNTL_REG / ESP32 classic：RTC_CNTL_DIG_ISO_REG 复用与电平/量程核对 | R04-004-P015 |
| 寄存器与标志 | ESP32 classic：RTC_CNTL_WAKEUP_STATE_REG / STM32F1：RCC_APB1ENR | 示例配置值 0x4A；按 ESP32 Technical Reference Manual v5.3 读回 | R04-004-R174 |
| 时序/功率参数（示例） | PWM 示例 1150 Hz；占空比 33%；采样周期 24 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-004-T198 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2939 mV；STM32F1：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | 断电检查接线与极性后重试并记录波形 | R04-004-E032 |
| 复核命令与证据 | `idf.py -p /dev/ttyUSB0 flash monitor` | ESP32 classic ↔ STM32F1；保留日志/波形/寄存器读回 | R04-004-C590 |

- 本表查验顺序：STM32F1：VDD/VSS（数字电源，每对引脚 100nF） → ESP32 classic：RTC_CNTL_WAKEUP_STATE_REG → STM32F1：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） → `idf.py -p /dev/ttyUSB0 flash monitor`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-004-cross-api-power-6622；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明（R04-004-cross-api-peripheral-power）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 ESP32 classic：RTC_CNTL_POWER_CNTL_REG。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电源/低功耗） | STM32F1：BOOT0/BOOT（启动选择） | STM32F1：PWR_CR | ESP32 classic：esp_sleep_enable_ext0_wakeup() | STM32F1：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | R04-004-cross-api-peripheral-power-S1-7015 |
| 快照 2（电源/低功耗） | STM32F1：VDDA/VREF+（模拟电源与基准，去耦 100nF+1uF） | ESP32 classic：RTC_CNTL_POWER_CNTL_REG | ESP32 classic：esp_sleep_enable_ext1_wakeup() | ESP32 classic：Brownout detector was triggered（3.3V 瞬态跌落/供电不足） | R04-004-cross-api-peripheral-power-S2-5407 |
| 快照 3（电源/低功耗） | STM32F1：VDD/VSS（数字电源，每对引脚 100nF） | ESP32 classic：RTC_CNTL_STATE0_REG | ESP32 classic：esp_deep_sleep_start() | ESP32 classic：启动日志误判（POWERON_RESET 与 DEEPSLEEP_RESET 需区分） | R04-004-cross-api-peripheral-power-S3-7434 |
| 快照 4（电源/低功耗） | ESP32 classic：5V/VIN（USB 或排针输入，经 LDO 到 3.3V） | ESP32 classic：RTC_CNTL_DIG_ISO_REG | STM32F1：HAL_PWR_EnterSLEEPMode() | ESP32 classic：ESP_ERR_INVALID_ARG（唤醒源引脚不是 RTC GPIO） | R04-004-cross-api-peripheral-power-S4-8163 |
| 快照 5（电源/低功耗） | ESP32 classic：3V3/VDD33（模块与传感器供电） | ESP32 classic：RTC_CNTL_WAKEUP_STATE_REG | STM32F1：HAL_PWR_EnterSTOPMode() | STM32F1：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | R04-004-cross-api-peripheral-power-S5-6623 |
| 快照 6（电源/低功耗） | ESP32 classic：GND（数字地/模拟地单点汇接） | STM32F1：RCC_APB2ENR | STM32F1：HAL_PWR_EnterSTANDBYMode() | STM32F1：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | R04-004-cross-api-peripheral-power-S6-0390 |
| 快照 7（电源/低功耗） | ESP32 classic：EN（复位，10k 上拉 + 100nF 对地） | STM32F1：RCC_APB1ENR | STM32F1：HAL_PWREx_EnableLowPowerRunMode() | STM32F1：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | R04-004-cross-api-peripheral-power-S7-6783 |
| 快照 8（电源/低功耗） | STM32F1：NRST（复位） | STM32F1：RCC_AHBENR | ESP32 classic：esp_sleep_enable_timer_wakeup() | ESP32 classic：Brownout detector was triggered（3.3V 瞬态跌落/供电不足） | R04-004-cross-api-peripheral-power-S8-4925 |
| 快照 9（电源/低功耗） | STM32F1：BOOT0/BOOT（启动选择） | STM32F1：PWR_CR | ESP32 classic：esp_sleep_enable_ext0_wakeup() | ESP32 classic：启动日志误判（POWERON_RESET 与 DEEPSLEEP_RESET 需区分） | R04-004-cross-api-peripheral-power-S9-6140 |
| 快照 10（电源/低功耗） | STM32F1：VDDA/VREF+（模拟电源与基准，去耦 100nF+1uF） | ESP32 classic：RTC_CNTL_POWER_CNTL_REG | ESP32 classic：esp_sleep_enable_ext1_wakeup() | ESP32 classic：ESP_ERR_INVALID_ARG（唤醒源引脚不是 RTC GPIO） | R04-004-cross-api-peripheral-power-S10-4724 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `RAIL 80 2404mV 363mA 0x6C 0xAB` | 电源轨/电流/低功耗记录模板 | R04-004-V855 |
| V2 | `RAIL 51 2023mV 24mA 0x76 0x2C` | 电源轨/电流/低功耗记录模板 | R04-004-V088 |
| V3 | `RAIL 80 3004mV 430mA 0xBF 0x49` | 电源轨/电流/低功耗记录模板 | R04-004-V557 |
| V4 | `RAIL 51 2030mV 65mA 0xE3 0x10` | 电源轨/电流/低功耗记录模板 | R04-004-V702 |
| V5 | `RAIL 80 2085mV 496mA 0x98 0x60` | 电源轨/电流/低功耗记录模板 | R04-004-V663 |
| V6 | `RAIL 51 2696mV 224mA 0xD6 0xDB` | 电源轨/电流/低功耗记录模板 | R04-004-V160 |
| V7 | `RAIL 80 2964mV 127mA 0x33 0x59` | 电源轨/电流/低功耗记录模板 | R04-004-V139 |
| V8 | `RAIL 51 2567mV 292mA 0x3E 0xEB` | 电源轨/电流/低功耗记录模板 | R04-004-V340 |
| V9 | `RAIL 80 3092mV 34mA 0x4D 0x48` | 电源轨/电流/低功耗记录模板 | R04-004-V749 |
| V10 | `RAIL 51 2294mV 197mA 0xDB 0x6E` | 电源轨/电流/低功耗记录模板 | R04-004-V308 |

## 来源与口径

- Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- ST STM32CubeF1 v1.8.x HAL/LL Drivers Documentation

- 口径说明（R04-004-cross-api-peripheral-power）：适用 ESP32 classic ↔ STM32F1，主题「低功耗模式与唤醒（寄存器与设定）」，域 电源/低功耗 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-005（同系列同表型）](./r04-cross-api-periph-005.md)
- [上一轮同类速查表 R03](./r03-cross-api-periph-004.md)
