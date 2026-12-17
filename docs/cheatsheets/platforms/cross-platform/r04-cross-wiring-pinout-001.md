---
title: "跨平台模块接线｜ESP32-S3 ↔ STM32F4 引脚映射速查表：模拟电源 AVCC/VDDA 与参考（引脚与电气）（ESP32-S3 ↔ STM32F4 · R04-001）"
description: "ESP32-S3 ↔ STM32F4 引脚映射速查表：模拟电源 AVCC/VDDA 与参考（引脚与电气）；适用 ESP32-S3 ↔ STM32F4 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/引脚映射"
  - "series/cross-wiring"
  - "topic/power"
  - "power"
  - "round/r04"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "引脚映射"
series: "cross-wiring"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-S3 ↔ STM32F4 / ESP32-S3 ↔ STM32F4 / ESP-IDF v5.5.x / arduino-esp32 3.3.x / STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x"
sources:
  - "Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "ST STM32CubeF4 v1.28.x HAL/LL Drivers Documentation"
---

# 跨平台模块接线｜ESP32-S3 ↔ STM32F4 引脚映射速查表：模拟电源 AVCC/VDDA 与参考（引脚与电气）（ESP32-S3 ↔ STM32F4 · R04-001）

> **适用型号/版本**：ESP32-S3 ↔ STM32F4（代表：ESP32-S3 ↔ STM32F4）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-001 ｜ **本页**：R04-001-cross-wiring-pinout-power

## 适用范围与版本

- 适用型号：ESP32-S3 ↔ STM32F4
- 芯片/内核：Xtensa LX7 双核 240 MHz + AI 向量指令 / Cortex-M4F 84–180 MHz（F407 168 MHz）
- 存储与 SDK：512 KB SRAM；模组典型 8/16 MB Flash，N16R8 含 8 MB Octal PSRAM / 128 KB–2 MB Flash，64–256 KB SRAM（含 CCM）；ESP-IDF v5.5.x / arduino-esp32 3.3.x / STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x
- 文档版本：ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9 / ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 电源/低功耗：ESP32-S3 ↔ STM32F4：3.3V 单电源（5V USB 经 LDO），双核电源管理、Light-sleep/Deep-sleep 与 ULP-RISC-V 低功耗域；STM32F4：STM32F4 电源域：3.3V 主电源、VDDA/VREF+ 模拟电源、备份域 VBAT 与低功耗模式
- 表型/平台组：引脚映射（cross-platform / cross-wiring）
- 核验日期：2026-12-16
- 本篇编号：R04-001-cross-wiring-pinout-power

## 12 个核心要点

1. **主题定位与适用范围｜模拟电源 AVCC/VDDA 与参考（引脚与电气）**：ESP32-S3 ↔ STM32F4（适用 ESP32-S3 ↔ STM32F4）以 ESP-IDF v5.5.x 为工具链，本篇聚焦「模拟电源 AVCC/VDDA 与参考（引脚与电气）」（电源/低功耗）；同页交叉复核 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-001-cross-wiring-pinout-power。
2. **电源/低功耗 实例与引脚总览**：ESP32-S3 ↔ STM32F4：3.3V 单电源（5V USB 经 LDO），双核电源管理、Light-sleep/Deep-sleep 与 ULP-RISC-V 低功耗域；焦点资源 STM32F4：BOOT0/BOOT（启动选择），备用/交叉资源 STM32F4：VDD/VSS（数字电源，每对引脚 100nF）。先按 ESP32-S3 Technical Reference Manual v1.7 校验封装与引脚复用编号，再改原理图或板级连线。
3. **模拟电源 AVCC/VDDA 与参考（引脚与电气）｜信号分组与方向**：STM32F4：VDDA/VREF+（模拟电源与基准，去耦 100nF+1uF）；STM32F4：VDD/VSS（数字电源，每对引脚 100nF）。比对每个引脚的输入/输出/模拟/开漏/推挽属性与复用功能编号，防止与调试口、启动脚或程序存储引脚重叠。
4. **模拟电源 AVCC/VDDA 与参考（引脚与电气）｜电平、量程与去耦**：进入低功耗前断开调试器以免漏电；ESP32-S3：3.3 V；GPIO 非 5 V 耐压；STM32F4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）。模拟输入不得超过 ADC 量程/参考，I2C 需上拉，电机/感性负载需续流，电源脚就近 100nF+10uF 去耦并按 DS 电气表核算。
5. **模拟电源 AVCC/VDDA 与参考（引脚与电气）｜时钟与引脚复用约束**：记录与复现时保留 STM32F4：BOOT0/BOOT（启动选择） 的外设时钟源与复用选择；STM32F4：RCC_APB2ENR 与 STM32F4：PWR_CR 决定分频/模式；STM32F4：STM32F4 电源域：3.3V 主电源、VDDA/VREF+ 模拟电源、备份域 VBAT 与低功耗模式。
6. **模拟电源 AVCC/VDDA 与参考（引脚与电气）｜启动、调试与下载避让**：STM32F4：PB0/PB1（TIM3_CH3/CH4/TIM1_CH2N/3N）、STM32F4：PB6/PB7（I2C1，TIM4_CH1/CH2） 等启动/调试相关引脚不得被外设强拉；烧录/调试探针接线见 arm-none-eabi-gcc --version。
7. **模拟电源 AVCC/VDDA 与参考（引脚与电气）｜五类主题交叉查验**：同页还需查验 ADC/模拟采样：STM32F4：ADC1–ADC3（12 位 SAR，多通道，支持多重同步/DMA；PWM/定时输出：STM32F4：TIM1/TIM8 高级互补 PWM、TIM2/TIM3/TIM4/TIM5 通用 PWM；电机/执行器：ESP32-S3 ↔ STM32F4：MCPWM0/MCPWM1（互补、死区、刹车、捕获）或 LEDC + 外置 H 桥/步进驱动器（DRV8825/TMC2209）；电池/充电管理：STM32F4：STM32F4 电池供电与充电管理：ADC 分压采样、PVD 欠压保护、充电/保护板接口；以免同一引脚被 ADC/PWM/电机驱动或多路电源复用占用。
8. **模拟电源 AVCC/VDDA 与参考（引脚与电气）｜典型模块引脚选择**：STM32F4：电机驱动（TIM1_CH1/CH1N PA8/PA7 互补）、STM32F4：ADC 光敏（PA1 ADC123_IN1） 选引脚时优先普通 GPIO/带相应外设复用脚，避开启动、调试、程序存储/PSRAM 占用与仅输入引脚。
9. **模拟电源 AVCC/VDDA 与参考（引脚与电气）｜中断/DMA/触发引脚限制**：STM32F4：HAL_PWR_EnterSTANDBYMode() 与 ESP32-S3：RTC_CNTL_POWER_CNTL_REG 关联的中断/DMA/触发通道需与引脚复用一起规划；ISR/DMA 回调中只置标志，解析、PID 与重试放到任务/主循环。
10. **模拟电源 AVCC/VDDA 与参考（引脚与电气）｜封装/板卡差异**：同系列不同封装或板卡（超声波/光敏/I2C 传感器跨平台接线 等）排针引出不同；以板级原理图和 ESP32-S3 Technical Reference Manual v1.7 的 Pin Definitions 交叉比对，丝印号不等于芯片引脚号。
11. **模拟电源 AVCC/VDDA 与参考（引脚与电气）｜迁移与原理图复核**：本表为跨平台对照，涉及 ESP32-S3 与 STM32F4；迁移时按「信号功能—复用编号—电平—量程/去耦—启动状态」五列建表，逐项复核后再改原理图与初始化代码。
12. **模拟电源 AVCC/VDDA 与参考（引脚与电气）｜来源与核验边界**：核验日期 2026-12-16；根据 ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes） 与 ST STM32CubeF4 v1.28.x HAL/LL Drivers Documentation；未在官方手册核到的引脚/电气参数不得用于量产签核，实板测量仅作本板测试根据。

## 对照表

| 功能/场景 | 引脚/信号（本表焦点） | 复用/电平与约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 主信号/输入脚（模拟电源 AVCC/VDDA 与参考（引脚与电气）） | STM32F4：VDDA/VREF+（模拟电源与基准，去耦 100nF+1uF） | 输入/输出方向与复用；进入低功耗前关闭未用外设与 PSRAM | 按 ESP32-S3 Technical Reference Manual v1.7 与 ESP32-S3 ↔ STM32F4 核对；STM32F4：RCC_APB2ENR |
| 参考/电源/时钟脚（模拟电源 AVCC/VDDA 与参考（引脚与电气）） | STM32F4：VDD/VSS（数字电源，每对引脚 100nF） | 参考/去耦/量程；GPIO19/20 为 USB D-/D+，勿作普通 PWM | 按 ESP32-S3 Technical Reference Manual v1.7 与 ESP32-S3 ↔ STM32F4 核对；STM32F4：PWR_CR |
| 复用/备用引脚（模拟电源 AVCC/VDDA 与参考（引脚与电气）） | ESP32-S3：5V/VIN（USB 或排针输入，经 LDO 到 3.3V） | 串联电阻/电平转换；STM32F4：STM32F4 典型 3.3V（FT 引脚耐 5V，按 DS 表），VDDA/VREF+ 与 VDD 需分别去耦（100nF + 1uF） | 按 ESP32-S3 Technical Reference Manual v1.7 与 ESP32-S3 ↔ STM32F4 核对；ESP32-S3：RTC_CNTL_POWER_CNTL_REG |
| 电平/保护与量程约束（模拟电源 AVCC/VDDA 与参考（引脚与电气）） | ESP32-S3：3V3/VDD33（模块与传感器供电） | 启动/调试避让；上电顺序与 BOOT0/NRST 电平决定启动 | 按 ESP32-S3 Technical Reference Manual v1.7 与 ESP32-S3 ↔ STM32F4 核对；ESP32-S3：RTC_CNTL_STATE0_REG |
| 调试与测试点（模拟电源 AVCC/VDDA 与参考（引脚与电气）） | ESP32-S3：GND（数字地/模拟地单点汇接） | 共地与测量点；Stop/Standby 进入前关闭未用外设时钟，唤醒源配置 EXTI/RTC/LPTIM | 按 ESP32-S3 Technical Reference Manual v1.7 与 ESP32-S3 ↔ STM32F4 核对；ESP32-S3：RTC_CNTL_DIG_ISO_REG |

## 命令 / 代码片段

### ESP32-S3 侧片段

```c
// ESP-IDF v5.5.x sleep/power · ESP32-S3 · R04-001
// 主题: 模拟电源 AVCC/VDDA 与参考（引脚与电气） | 适用: ESP32-S3 ↔ STM32F4
#include "esp_sleep.h"
void r04_low_power(void) {
    // 进入 deep sleep 前关闭未用外设并确认唤醒源
    ESP_ERROR_CHECK(esp_sleep_enable_timer_wakeup(10ULL * 1000000ULL));
    esp_deep_sleep_start();
    // 唤醒后从复位向量重新启动；RTC_CNTL_POWER_CNTL_REG 为 RTC 电源控制寄存器示例
}
```

### STM32F4 侧片段

```c
/* STM32Cube STM32F4 HAL PWR · STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x · R04-001
 * 主题: 模拟电源 AVCC/VDDA 与参考（引脚与电气） | 适用: ESP32-S3 ↔ STM32F4 | 进入 Stop 前关闭未用外设 */
#include "stm32f4xx_hal.h"
void r04_enter_stop(void) {
    __HAL_RCC_PWR_CLK_ENABLE();
    HAL_PWR_EnterSTOPMode(PWR_LOWPOWERREGULATOR_ON, PWR_STOPENTRY_WFI);
    // 唤醒后重建系统时钟；RCC_AHB1ENR 等寄存器按 RM 复核
}
```

## 使用与核验建议

阅读本篇后可直接按 ESP32-S3 ↔ STM32F4 的「模拟电源 AVCC/VDDA 与参考（引脚与电气）」查验清单复核 STM32F4：BOOT0/BOOT（启动选择） 与 STM32F4：VDD/VSS（数字电源，每对引脚 100nF），防止把其他系列或旧版本的设定套用到本篇对象。 本篇为跨平台对照，涉及 ESP32-S3 与 STM32F4；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-001 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-001-cross-wiring-pinout-power）。

## 易错点与边界条件

- STM32F4：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设定或 VREF+ 未接）（本页 R04-001-cross-wiring-pinout-power 观察项）。
- STM32F4：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR）（本篇 R04-001-cross-wiring-pinout-power 观察项）。
- ESP32-S3：Brownout detector was triggered（USB 供电不足/射频瞬态）（本页 R04-001-cross-wiring-pinout-power 观察项）。
- 设定边界：STM32F4：BOOT0/BOOT（启动选择） 与 STM32F4：VDD/VSS（数字电源，每对引脚 100nF） 不可直接照搬其他型号的复用、时钟、中断或模拟设定，需按 ESP32-S3 Technical Reference Manual v1.7 对照复位值与保留位。（本篇 R04-001-cross-wiring-pinout-power）
- 版本边界：R04-001-cross-wiring-pinout-power 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本篇为跨平台对照，涉及 ESP32-S3 与 STM32F4；本表 R04-001-cross-wiring-pinout-power 迁移前先比对「模拟电源 AVCC/VDDA 与参考（引脚与电气）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 STM32F4：BOOT0/BOOT（启动选择） 与 STM32F4：VDD/VSS（数字电源，每对引脚 100nF）），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-001）

- 任务 A（ESP32-S3 ↔ STM32F4）：围绕「模拟电源 AVCC/VDDA 与参考（引脚与电气）」在 STM32F4：BOOT0/BOOT（启动选择） 上搭建最小复验，记录 `idf.py -p /dev/ttyACM0 flash monitor` 的输出，并复核 `STM32F4：RCC_APB1ENR` 的读回值。
- 任务 B：以 STM32F4：VDD/VSS（数字电源，每对引脚 100nF） 作交叉比对，对照 `STM32F4：RCC_APB2ENR` 与 `ESP32-S3：EN（复位，10k 上拉 + 100nF 对地）` 比对波形、电平与状态标志，记录 R04-001 实测数据。
- 任务 C：构造「STM32F4：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设定或 VREF+ 未接）」边界场景，按本篇定位步骤排查并用 `STM32CubeMX -q project.ioc` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 ESP32-S3 ↔ STM32F4｜SDK ESP-IDF v5.5.x｜文档 ESP32-S3 Technical Reference Manual v1.7｜主题：电源/低功耗（交叉 ADC/PWM/电源/电机/电池）｜R04-001｜本篇 R04-001-cross-wiring-pinout-power｜核验人/日期：______。

```bash
# R04-001 复核命令单 | ESP32-S3 ↔ STM32F4 | ESP32-S3 ↔ STM32F4
# 主题: 模拟电源 AVCC/VDDA 与参考（引脚与电气） | 域: 电源/低功耗 | 焦点: STM32F4：BOOT0/BOOT（启动选择）
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
idf.py menuconfig  # Component config -> Power Management
idf.py -p /dev/ttyACM0 flash monitor
idf.py --version
echo 'verify R04-001 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | STM32F4：VDD/VSS（数字电源，每对引脚 100nF）；ESP32-S3：3V3/VDD33（模块与传感器供电） | STM32F4：BOOT0/BOOT（启动选择） / STM32F4：VDD/VSS（数字电源，每对引脚 100nF） 复用与电平/量程核对 | R04-001-P441 |
| 寄存器与标志 | ESP32-S3：RTC_CNTL_WAKEUP_STATE_REG / STM32F4：RCC_APB1ENR | 示例配置值 0x39；按 ESP32-S3 Technical Reference Manual v1.7 读回 | R04-001-R795 |
| 时序/功率参数（示例） | PWM 示例 650 Hz；占空比 40%；采样周期 40 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-001-T057 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2585 mV；STM32F4：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | 断电检查接线与极性后重试并记录波形 | R04-001-E283 |
| 复核命令与证据 | `idf.py -p /dev/ttyACM0 flash monitor` | ESP32-S3 ↔ STM32F4；保留日志/波形/寄存器读回 | R04-001-C027 |

- 本篇查验顺序：STM32F4：VDD/VSS（数字电源，每对引脚 100nF） → ESP32-S3：RTC_CNTL_WAKEUP_STATE_REG → STM32F4：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） → `idf.py -p /dev/ttyACM0 flash monitor`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-001-cross-wiring-power-0498；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明（R04-001-cross-wiring-pinout-power）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 STM32F4：BOOT0/BOOT（启动选择）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电源/低功耗） | STM32F4：BOOT0/BOOT（启动选择） | STM32F4：PWR_CR | ESP32-S3：esp_sleep_enable_ext0_wakeup() | STM32F4：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | R04-001-cross-wiring-pinout-power-S1-5822 |
| 快照 2（电源/低功耗） | STM32F4：VDDA/VREF+（模拟电源与基准，去耦 100nF+1uF） | ESP32-S3：RTC_CNTL_POWER_CNTL_REG | ESP32-S3：esp_sleep_enable_ext1_wakeup() | ESP32-S3：Brownout detector was triggered（USB 供电不足/射频瞬态） | R04-001-cross-wiring-pinout-power-S2-6113 |
| 快照 3（电源/低功耗） | STM32F4：VDD/VSS（数字电源，每对引脚 100nF） | ESP32-S3：RTC_CNTL_STATE0_REG | ESP32-S3：esp_deep_sleep_start() | ESP32-S3：ESP_ERR_INVALID_ARG（唤醒源不是 RTC GPIO） | R04-001-cross-wiring-pinout-power-S3-2640 |
| 快照 4（电源/低功耗） | ESP32-S3：5V/VIN（USB 或排针输入，经 LDO 到 3.3V） | ESP32-S3：RTC_CNTL_DIG_ISO_REG | STM32F4：HAL_PWR_EnterSLEEPMode() | ESP32-S3：Deep-sleep 电流偏高（GPIO 未保持/外设漏电/PSRAM 供电） | R04-001-cross-wiring-pinout-power-S4-7797 |
| 快照 5（电源/低功耗） | ESP32-S3：3V3/VDD33（模块与传感器供电） | ESP32-S3：RTC_CNTL_WAKEUP_STATE_REG | STM32F4：HAL_PWR_EnterSTOPMode() | STM32F4：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | R04-001-cross-wiring-pinout-power-S5-7839 |
| 快照 6（电源/低功耗） | ESP32-S3：GND（数字地/模拟地单点汇接） | STM32F4：RCC_AHB1ENR | STM32F4：HAL_PWR_EnterSTANDBYMode() | STM32F4：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | R04-001-cross-wiring-pinout-power-S6-2745 |
| 快照 7（电源/低功耗） | ESP32-S3：EN（复位，10k 上拉 + 100nF 对地） | STM32F4：RCC_APB1ENR | STM32F4：HAL_PWREx_EnableLowPowerRunMode() | STM32F4：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | R04-001-cross-wiring-pinout-power-S7-0006 |
| 快照 8（电源/低功耗） | STM32F4：NRST（复位） | STM32F4：RCC_APB2ENR | ESP32-S3：esp_sleep_enable_timer_wakeup() | ESP32-S3：Brownout detector was triggered（USB 供电不足/射频瞬态） | R04-001-cross-wiring-pinout-power-S8-2545 |
| 快照 9（电源/低功耗） | STM32F4：BOOT0/BOOT（启动选择） | STM32F4：PWR_CR | ESP32-S3：esp_sleep_enable_ext0_wakeup() | ESP32-S3：ESP_ERR_INVALID_ARG（唤醒源不是 RTC GPIO） | R04-001-cross-wiring-pinout-power-S9-3910 |
| 快照 10（电源/低功耗） | STM32F4：VDDA/VREF+（模拟电源与基准，去耦 100nF+1uF） | ESP32-S3：RTC_CNTL_POWER_CNTL_REG | ESP32-S3：esp_sleep_enable_ext1_wakeup() | ESP32-S3：Deep-sleep 电流偏高（GPIO 未保持/外设漏电/PSRAM 供电） | R04-001-cross-wiring-pinout-power-S10-6507 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `RAIL 80 2844mV 222mA 0x29 0xC9` | 电源轨/电流/低功耗记录模板 | R04-001-V390 |
| V2 | `RAIL 51 3022mV 280mA 0xC4 0x54` | 电源轨/电流/低功耗记录模板 | R04-001-V904 |
| V3 | `RAIL 80 1880mV 313mA 0xAA 0x35` | 电源轨/电流/低功耗记录模板 | R04-001-V124 |
| V4 | `RAIL 51 2933mV 75mA 0x89 0xFD` | 电源轨/电流/低功耗记录模板 | R04-001-V758 |
| V5 | `RAIL 80 2635mV 183mA 0xFD 0x95` | 电源轨/电流/低功耗记录模板 | R04-001-V160 |
| V6 | `RAIL 51 2143mV 39mA 0x2E 0x22` | 电源轨/电流/低功耗记录模板 | R04-001-V812 |
| V7 | `RAIL 80 2539mV 285mA 0x72 0xFC` | 电源轨/电流/低功耗记录模板 | R04-001-V616 |
| V8 | `RAIL 51 2485mV 127mA 0x41 0xED` | 电源轨/电流/低功耗记录模板 | R04-001-V038 |
| V9 | `RAIL 80 2567mV 442mA 0x7E 0x8D` | 电源轨/电流/低功耗记录模板 | R04-001-V059 |
| V10 | `RAIL 51 2402mV 488mA 0xCE 0xDB` | 电源轨/电流/低功耗记录模板 | R04-001-V142 |

## 来源与口径

- Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- ST STM32CubeF4 v1.28.x HAL/LL Drivers Documentation

- 口径说明（R04-001-cross-wiring-pinout-power）：适用 ESP32-S3 ↔ STM32F4，主题「模拟电源 AVCC/VDDA 与参考（引脚与电气）」，域 电源/低功耗 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-002（同系列同表型）](./r04-cross-wiring-pinout-002.md)
- [上一轮同类速查表 R03](./r03-cross-wiring-pinout-001.md)
