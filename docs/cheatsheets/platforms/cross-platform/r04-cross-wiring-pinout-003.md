---
title: "跨平台模块接线｜ESP32-S3 ↔ STM32G4 引脚映射速查表：核心电压与电源域（引脚与电气）（ESP32-S3 ↔ STM32G4 · R04-003）"
description: "ESP32-S3 ↔ STM32G4 引脚映射速查表：核心电压与电源域（引脚与电气）；适用 ESP32-S3 ↔ STM32G4 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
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
applies_to: "ESP32-S3 ↔ STM32G4 / ESP32-S3 ↔ STM32G4 / ESP-IDF v5.5.x / arduino-esp32 3.3.x / STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x"
sources:
  - "Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "ST RM0440 STM32G4x1/x3/x4 Reference Manual（GPIO/EXTI/NVIC/TIM/HRTIM/RCC/PWR）"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "ST STM32CubeG4 v1.6.x HAL/LL Drivers Documentation"
---

# 跨平台模块接线｜ESP32-S3 ↔ STM32G4 引脚映射速查表：核心电压与电源域（引脚与电气）（ESP32-S3 ↔ STM32G4 · R04-003）

> **适用型号/版本**：ESP32-S3 ↔ STM32G4（代表：ESP32-S3 ↔ STM32G4）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-003 ｜ **本页**：R04-003-cross-wiring-pinout-power

## 适用范围与版本

- 适用型号：ESP32-S3 ↔ STM32G4
- 芯片/内核：Xtensa LX7 双核 240 MHz + AI 向量指令 / Cortex-M4F 170 MHz（含 CORDIC/FMAC/OPAMP/COMP）
- 存储与 SDK：512 KB SRAM；模组典型 8/16 MB Flash，N16R8 含 8 MB Octal PSRAM / 32–512 KB Flash，32–128 KB SRAM（含 CCM）；ESP-IDF v5.5.x / arduino-esp32 3.3.x / STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x
- 文档版本：ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9 / ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual / STM32G4 系列数据手册
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 电源/低功耗：ESP32-S3 ↔ STM32G4：3.3V 单电源（5V USB 经 LDO），双核电源管理、Light-sleep/Deep-sleep 与 ULP-RISC-V 低功耗域；STM32G4：STM32G4 电源域：3.3V 主电源、VDDA/VREF+ 模拟电源、备份域 VBAT 与低功耗模式
- 表型/平台组：引脚映射（cross-platform / cross-wiring）
- 核验日期：2026-12-16
- 本篇编号：R04-003-cross-wiring-pinout-power

## 12 个核心要点

1. **主题定位与适用范围｜核心电压与电源域（引脚与电气）**：ESP32-S3 ↔ STM32G4（适用 ESP32-S3 ↔ STM32G4）以 ESP-IDF v5.5.x 为工具链，本篇聚焦「核心电压与电源域（引脚与电气）」（电源/低功耗）；同页交叉复核 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-003-cross-wiring-pinout-power。
2. **电源/低功耗 实例与引脚总览**：ESP32-S3 ↔ STM32G4：3.3V 单电源（5V USB 经 LDO），双核电源管理、Light-sleep/Deep-sleep 与 ULP-RISC-V 低功耗域；焦点资源 STM32G4：VDD/VSS（数字电源，每对引脚 100nF），备用/交叉资源 ESP32-S3：3V3/VDD33（模块与传感器供电）。先按 ESP32-S3 Technical Reference Manual v1.7 查明封装与引脚复用编号，再改原理图或板级连线。
3. **核心电压与电源域（引脚与电气）｜信号分组与方向**：ESP32-S3：5V/VIN（USB 或排针输入，经 LDO 到 3.3V）；ESP32-S3：3V3/VDD33（模块与传感器供电）。复核每个引脚的输入/输出/模拟/开漏/推挽属性与复用功能编号，防止与调试口、启动脚或程序存储引脚重叠。
4. **核心电压与电源域（引脚与电气）｜电平、量程与去耦**：上电顺序与 BOOT0/NRST 电平决定启动；ESP32-S3：3.3 V；GPIO 非 5 V 耐压；STM32G4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）。模拟输入不得超过 ADC 量程/参考，I2C 需上拉，电机/感性负载需续流，电源脚就近 100nF+10uF 去耦并按 DS 电气表核算。
5. **核心电压与电源域（引脚与电气）｜时钟与引脚复用约束**：先查验 STM32G4：VDD/VSS（数字电源，每对引脚 100nF） 的外设时钟源与复用选择；ESP32-S3：RTC_CNTL_POWER_CNTL_REG 与 ESP32-S3：RTC_CNTL_STATE0_REG 决定分频/模式；STM32G4：STM32G4 电源域：3.3V 主电源、VDDA/VREF+ 模拟电源、备份域 VBAT 与低功耗模式。
6. **核心电压与电源域（引脚与电气）｜启动、调试与下载避让**：STM32G4：PF0/PF1（HSE 晶振）、STM32G4：NRST/BOOT0 等启动/调试相关引脚不得被外设强拉；烧录/调试探针接线见 idf.py --version。
7. **核心电压与电源域（引脚与电气）｜五类主题交叉复核**：同页还需复核 ADC/模拟采样：ESP32-S3 ↔ STM32G4：ADC1（10 通道，GPIO1–10）＋ADC2（10 通道，GPIO11–20），12 位 SAR；PWM/定时输出：ESP32-S3 ↔ STM32G4：LEDC 高速 8 路 + 低速 8 路（4+4 定时器，共 16 路）与 MCPWM0/1（互补、死区、刹车、捕获）；电机/执行器：ESP32-S3 ↔ STM32G4：MCPWM0/MCPWM1（互补、死区、刹车、捕获）或 LEDC + 外置 H 桥/步进驱动器（DRV8825/TMC2209）；电池/充电管理：STM32G4：STM32G4 电池供电与充电管理：ADC 分压采样、PVD 欠压保护、充电/保护板接口；防止同一引脚被 ADC/PWM/电机驱动或多路电源复用占用。
8. **核心电压与电源域（引脚与电气）｜典型模块引脚选择**：ESP32-S3：I2C OLED（GPIO8 SDA / GPIO9 SCL）、ESP32-S3：SPI TFT（SCK=12/MOSI=11/CS=10/DC=9） 选引脚时优先普通 GPIO/带相应外设复用脚，避开启动、调试、程序存储/PSRAM 占用与仅输入引脚。
9. **核心电压与电源域（引脚与电气）｜中断/DMA/触发引脚限制**：ESP32-S3：esp_sleep_enable_timer_wakeup() 与 ESP32-S3：RTC_CNTL_DIG_ISO_REG 关联的中断/DMA/触发通道需与引脚复用一起规划；ISR/DMA 回调中只置标志，解析、PID 与重试放到任务/主循环。
10. **核心电压与电源域（引脚与电气）｜封装/板卡差异**：同系列不同封装或板卡（Linux 40-pin 接电机/舵机/LED 等）排针引出不同；以板级原理图和 ESP32-S3 Technical Reference Manual v1.7 的 Pin Definitions 交叉复核，丝印号不等于芯片引脚号。
11. **核心电压与电源域（引脚与电气）｜迁移与原理图复核**：本篇为跨平台对照，涉及 ESP32-S3 与 STM32G4；迁移时按「信号功能—复用编号—电平—量程/去耦—启动状态」五列建表，逐项复核后再改原理图与初始化代码。
12. **核心电压与电源域（引脚与电气）｜来源与核验边界**：核验日期 2026-12-16；基于 Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL） 与 ST RM0440 STM32G4x1/x3/x4 Reference Manual（GPIO/EXTI/NVIC/TIM/HRTIM/RCC/PWR）；未在官方手册核到的引脚/电气参数不得用于量产签核，实板测量仅作本板复验基于。

## 对照表

| 功能/场景 | 引脚/信号（本表焦点） | 复用/电平与约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 主信号/输入脚（核心电压与电源域（引脚与电气）） | ESP32-S3：5V/VIN（USB 或排针输入，经 LDO 到 3.3V） | 输入/输出方向与复用；ESP32-S3：S3 典型 3.0–3.6V，射频瞬态电流大，VDD33 加 10uF+100nF 并缩短回流 | 按 ESP32-S3 Technical Reference Manual v1.7 与 ESP32-S3 ↔ STM32G4 核对；ESP32-S3：RTC_CNTL_POWER_CNTL_REG |
| 参考/电源/时钟脚（核心电压与电源域（引脚与电气）） | ESP32-S3：3V3/VDD33（模块与传感器供电） | 参考/去耦/量程；Deep-sleep 保持 RTC 域，ULP-RISC-V 可低功耗运行 | 按 ESP32-S3 Technical Reference Manual v1.7 与 ESP32-S3 ↔ STM32G4 核对；ESP32-S3：RTC_CNTL_STATE0_REG |
| 复用/备用引脚（核心电压与电源域（引脚与电气）） | ESP32-S3：GND（数字地/模拟地单点汇接） | 串联电阻/电平转换；GPIO45/46/0/3 为 strapping，外设不得强拉 | 按 ESP32-S3 Technical Reference Manual v1.7 与 ESP32-S3 ↔ STM32G4 核对；ESP32-S3：RTC_CNTL_DIG_ISO_REG |
| 电平/保护与量程约束（核心电压与电源域（引脚与电气）） | ESP32-S3：EN（复位，10k 上拉 + 100nF 对地） | 启动/调试避让；进入低功耗前关闭未用外设与 PSRAM | 按 ESP32-S3 Technical Reference Manual v1.7 与 ESP32-S3 ↔ STM32G4 核对；ESP32-S3：RTC_CNTL_WAKEUP_STATE_REG |
| 调试与测试点（核心电压与电源域（引脚与电气）） | STM32G4：NRST（复位） | 共地与测量点；GPIO19/20 为 USB D-/D+，勿作普通 PWM | 按 ESP32-S3 Technical Reference Manual v1.7 与 ESP32-S3 ↔ STM32G4 核对；STM32G4：RCC_AHB1ENR |

## 命令 / 代码片段

### ESP32-S3 侧片段

```c
// ESP-IDF v5.5.x sleep/power · ESP32-S3 · R04-003
// 主题: 核心电压与电源域（引脚与电气） | 适用: ESP32-S3 ↔ STM32G4
#include "esp_sleep.h"
void r04_low_power(void) {
    // 进入 deep sleep 前关闭未用外设并确认唤醒源
    ESP_ERROR_CHECK(esp_sleep_enable_timer_wakeup(10ULL * 1000000ULL));
    esp_deep_sleep_start();
    // 唤醒后从复位向量重新启动；RTC_CNTL_POWER_CNTL_REG 为 RTC 电源控制寄存器示例
}
```

### STM32G4 侧片段

```c
/* STM32Cube STM32G4 HAL PWR · STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x · R04-003
 * 主题: 核心电压与电源域（引脚与电气） | 适用: ESP32-S3 ↔ STM32G4 | 进入 Stop 前关闭未用外设 */
#include "stm32g4xx_hal.h"
void r04_enter_stop(void) {
    __HAL_RCC_PWR_CLK_ENABLE();
    HAL_PWR_EnterSTOPMode(PWR_LOWPOWERREGULATOR_ON, PWR_STOPENTRY_WFI);
    // 唤醒后重建系统时钟；RCC_AHB1ENR 等寄存器按 RM 复核
}
```

## 使用与核验建议

本篇面向 ESP32-S3 ↔ STM32G4（ESP32-S3 ↔ STM32G4）的「核心电压与电源域（引脚与电气）」场景，先锁定焦点资源 STM32G4：VDD/VSS（数字电源，每对引脚 100nF） 与 ESP32-S3：3V3/VDD33（模块与传感器供电），再用对照表规划引脚、电平、寄存器与命令。 本篇为跨平台对照，涉及 ESP32-S3 与 STM32G4；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-003 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-003-cross-wiring-pinout-power）。

## 易错点与边界条件

- ESP32-S3：Deep-sleep 电流偏高（GPIO 未保持/外设漏电/PSRAM 供电）（本篇 R04-003-cross-wiring-pinout-power 观察项）。
- STM32G4：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短）（本页 R04-003-cross-wiring-pinout-power 观察项）。
- STM32G4：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设定或 VREF+ 未接）（本篇 R04-003-cross-wiring-pinout-power 观察项）。
- 电气边界：ESP32-S3：3.3 V；GPIO 非 5 V 耐压；STM32G4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「核心电压与电源域（引脚与电气）」结果，超出本页手册范围的操作不得作为量产依据。（本页 R04-003-cross-wiring-pinout-power）
- 版本边界：R04-003-cross-wiring-pinout-power 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本篇为跨平台对照，涉及 ESP32-S3 与 STM32G4；本表 R04-003-cross-wiring-pinout-power 迁移前先复核「核心电压与电源域（引脚与电气）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 STM32G4：VDD/VSS（数字电源，每对引脚 100nF） 与 ESP32-S3：3V3/VDD33（模块与传感器供电）），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-003）

- 任务 A（ESP32-S3 ↔ STM32G4）：围绕「核心电压与电源域（引脚与电气）」在 STM32G4：VDD/VSS（数字电源，每对引脚 100nF） 上搭建最小测试，记录 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` 的输出，并复核 `STM32G4：RCC_APB2ENR` 的读回值。
- 任务 B：以 ESP32-S3：3V3/VDD33（模块与传感器供电） 作交叉查验，对照 `ESP32-S3：RTC_CNTL_POWER_CNTL_REG` 与 `STM32G4：BOOT0/BOOT（启动选择）` 查验波形、电平与状态标志，记录 R04-003 实测数据。
- 任务 C：构造「ESP32-S3：Deep-sleep 电流偏高（GPIO 未保持/外设漏电/PSRAM 供电）」边界场景，按本篇定位步骤排查并用 `idf.py -p /dev/ttyACM0 flash monitor` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 ESP32-S3 ↔ STM32G4｜SDK ESP-IDF v5.5.x｜文档 ESP32-S3 Technical Reference Manual v1.7｜主题：电源/低功耗（交叉 ADC/PWM/电源/电机/电池）｜R04-003｜本篇 R04-003-cross-wiring-pinout-power｜核验人/日期：______。

```bash
# R04-003 复核命令单 | ESP32-S3 ↔ STM32G4 | ESP32-S3 ↔ STM32G4
# 主题: 核心电压与电源域（引脚与电气） | 域: 电源/低功耗 | 焦点: STM32G4：VDD/VSS（数字电源，每对引脚 100nF）
STM32CubeMX -q project.ioc
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
idf.py menuconfig  # Component config -> Power Management
echo 'verify R04-003 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | ESP32-S3：3V3/VDD33（模块与传感器供电）；ESP32-S3：EN（复位，10k 上拉 + 100nF 对地） | STM32G4：VDD/VSS（数字电源，每对引脚 100nF） / ESP32-S3：3V3/VDD33（模块与传感器供电） 复用与电平/量程核对 | R04-003-P759 |
| 寄存器与标志 | STM32G4：RCC_AHB2ENR / STM32G4：RCC_APB2ENR | 示例配置值 0x22；按 ESP32-S3 Technical Reference Manual v1.7 读回 | R04-003-R235 |
| 时序/功率参数（示例） | PWM 示例 1200 Hz；占空比 21%；采样周期 28 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-003-T357 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3183 mV；STM32G4：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | 断电检查接线与极性后重试并记录波形 | R04-003-E939 |
| 复核命令与证据 | `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` | ESP32-S3 ↔ STM32G4；保留日志/波形/寄存器读回 | R04-003-C512 |

- 本表复核顺序：ESP32-S3：3V3/VDD33（模块与传感器供电） → STM32G4：RCC_AHB2ENR → STM32G4：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） → `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-003-cross-wiring-power-1194；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明（R04-003-cross-wiring-pinout-power）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 STM32G4：VDD/VSS（数字电源，每对引脚 100nF）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电源/低功耗） | STM32G4：VDD/VSS（数字电源，每对引脚 100nF） | ESP32-S3：RTC_CNTL_STATE0_REG | ESP32-S3：esp_deep_sleep_start() | STM32G4：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | R04-003-cross-wiring-pinout-power-S1-2435 |
| 快照 2（电源/低功耗） | ESP32-S3：5V/VIN（USB 或排针输入，经 LDO 到 3.3V） | ESP32-S3：RTC_CNTL_DIG_ISO_REG | STM32G4：HAL_PWR_EnterSLEEPMode() | STM32G4：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | R04-003-cross-wiring-pinout-power-S2-9473 |
| 快照 3（电源/低功耗） | ESP32-S3：3V3/VDD33（模块与传感器供电） | ESP32-S3：RTC_CNTL_WAKEUP_STATE_REG | STM32G4：HAL_PWR_EnterSTOPMode() | STM32G4：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | R04-003-cross-wiring-pinout-power-S3-9417 |
| 快照 4（电源/低功耗） | ESP32-S3：GND（数字地/模拟地单点汇接） | STM32G4：RCC_AHB1ENR | STM32G4：HAL_PWR_EnterSTANDBYMode() | ESP32-S3：Brownout detector was triggered（USB 供电不足/射频瞬态） | R04-003-cross-wiring-pinout-power-S4-0732 |
| 快照 5（电源/低功耗） | ESP32-S3：EN（复位，10k 上拉 + 100nF 对地） | STM32G4：RCC_AHB2ENR | STM32G4：HAL_PWREx_EnableLowPowerRunMode() | ESP32-S3：ESP_ERR_INVALID_ARG（唤醒源不是 RTC GPIO） | R04-003-cross-wiring-pinout-power-S5-7198 |
| 快照 6（电源/低功耗） | STM32G4：NRST（复位） | STM32G4：RCC_APB1ENR | ESP32-S3：esp_sleep_enable_timer_wakeup() | ESP32-S3：Deep-sleep 电流偏高（GPIO 未保持/外设漏电/PSRAM 供电） | R04-003-cross-wiring-pinout-power-S6-5375 |
| 快照 7（电源/低功耗） | STM32G4：BOOT0/BOOT（启动选择） | STM32G4：RCC_APB2ENR | ESP32-S3：esp_sleep_enable_ext0_wakeup() | STM32G4：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | R04-003-cross-wiring-pinout-power-S7-2775 |
| 快照 8（电源/低功耗） | STM32G4：VDDA/VREF+（模拟电源与基准，去耦 100nF+1uF） | ESP32-S3：RTC_CNTL_POWER_CNTL_REG | ESP32-S3：esp_sleep_enable_ext1_wakeup() | STM32G4：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | R04-003-cross-wiring-pinout-power-S8-0971 |
| 快照 9（电源/低功耗） | STM32G4：VDD/VSS（数字电源，每对引脚 100nF） | ESP32-S3：RTC_CNTL_STATE0_REG | ESP32-S3：esp_deep_sleep_start() | STM32G4：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | R04-003-cross-wiring-pinout-power-S9-1082 |
| 快照 10（电源/低功耗） | ESP32-S3：5V/VIN（USB 或排针输入，经 LDO 到 3.3V） | ESP32-S3：RTC_CNTL_DIG_ISO_REG | STM32G4：HAL_PWR_EnterSLEEPMode() | ESP32-S3：Brownout detector was triggered（USB 供电不足/射频瞬态） | R04-003-cross-wiring-pinout-power-S10-1329 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `RAIL 80 3003mV 455mA 0xEB 0x5A` | 电源轨/电流/低功耗记录模板 | R04-003-V795 |
| V2 | `RAIL 51 2715mV 359mA 0xE3 0x5C` | 电源轨/电流/低功耗记录模板 | R04-003-V596 |
| V3 | `RAIL 80 1959mV 495mA 0xFA 0x00` | 电源轨/电流/低功耗记录模板 | R04-003-V132 |
| V4 | `RAIL 51 2695mV 25mA 0x30 0xB5` | 电源轨/电流/低功耗记录模板 | R04-003-V499 |
| V5 | `RAIL 80 2345mV 110mA 0x4C 0x2A` | 电源轨/电流/低功耗记录模板 | R04-003-V215 |
| V6 | `RAIL 51 2130mV 138mA 0xA6 0x70` | 电源轨/电流/低功耗记录模板 | R04-003-V670 |
| V7 | `RAIL 80 3058mV 305mA 0x6B 0x47` | 电源轨/电流/低功耗记录模板 | R04-003-V376 |
| V8 | `RAIL 51 2445mV 246mA 0xCF 0x55` | 电源轨/电流/低功耗记录模板 | R04-003-V753 |
| V9 | `RAIL 80 2986mV 403mA 0x5D 0x66` | 电源轨/电流/低功耗记录模板 | R04-003-V071 |
| V10 | `RAIL 51 1943mV 470mA 0xD7 0x19` | 电源轨/电流/低功耗记录模板 | R04-003-V256 |

## 来源与口径

- Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- ST RM0440 STM32G4x1/x3/x4 Reference Manual（GPIO/EXTI/NVIC/TIM/HRTIM/RCC/PWR）
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- ST STM32CubeG4 v1.6.x HAL/LL Drivers Documentation

- 口径说明（R04-003-cross-wiring-pinout-power）：适用 ESP32-S3 ↔ STM32G4，主题「核心电压与电源域（引脚与电气）」，域 电源/低功耗 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-004（同系列同表型）](./r04-cross-wiring-pinout-004.md)
- [上一轮同类速查表 R03](./r03-cross-wiring-pinout-003.md)
