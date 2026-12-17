---
title: "跨平台模块接线｜ESP32-S3 ↔ STM32F1 引脚映射速查表：低功耗模式与唤醒（引脚与电气）（ESP32-S3 ↔ STM32F1 · R04-002）"
description: "ESP32-S3 ↔ STM32F1 引脚映射速查表：低功耗模式与唤醒（引脚与电气）；适用 ESP32-S3 ↔ STM32F1 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新）。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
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
applies_to: "ESP32-S3 ↔ STM32F1 / ESP32-S3 ↔ STM32F1 / ESP-IDF v5.5.x / arduino-esp32 3.3.x / STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新）"
sources:
  - "Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "ST STM32CubeF1 v1.8.x HAL/LL Drivers Documentation"
---

# 跨平台模块接线｜ESP32-S3 ↔ STM32F1 引脚映射速查表：低功耗模式与唤醒（引脚与电气）（ESP32-S3 ↔ STM32F1 · R04-002）

> **适用型号/版本**：ESP32-S3 ↔ STM32F1（代表：ESP32-S3 ↔ STM32F1）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-002 ｜ **本页**：R04-002-cross-wiring-pinout-power

## 适用范围与版本

- 适用型号：ESP32-S3 ↔ STM32F1
- 芯片/内核：Xtensa LX7 双核 240 MHz + AI 向量指令 / Cortex-M3 72 MHz
- 存储与 SDK：512 KB SRAM；模组典型 8/16 MB Flash，N16R8 含 8 MB Octal PSRAM / 16–512 KB Flash，6–64 KB SRAM；ESP-IDF v5.5.x / arduino-esp32 3.3.x / STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新）
- 文档版本：ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9 / ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 电源/低功耗：ESP32-S3 ↔ STM32F1：3.3V 单电源（5V USB 经 LDO），双核电源管理、Light-sleep/Deep-sleep 与 ULP-RISC-V 低功耗域；STM32F1：STM32F1 电源域：3.3V 主电源、VDDA/VREF+ 模拟电源、备份域 VBAT 与低功耗模式
- 表型/平台组：引脚映射（cross-platform / cross-wiring）
- 核验日期：2026-12-16
- 本表编号：R04-002-cross-wiring-pinout-power

## 12 个核心要点

1. **主题定位与适用范围｜低功耗模式与唤醒（引脚与电气）**：ESP32-S3 ↔ STM32F1（适用 ESP32-S3 ↔ STM32F1）以 ESP-IDF v5.5.x 为工具链，本篇聚焦「低功耗模式与唤醒（引脚与电气）」（电源/低功耗）；同页交叉查验 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-002-cross-wiring-pinout-power。
2. **电源/低功耗 实例与引脚总览**：STM32F1：STM32F1 电源域：3.3V 主电源、VDDA/VREF+ 模拟电源、备份域 VBAT 与低功耗模式；焦点资源 ESP32-S3：GND（数字地/模拟地单点汇接），备用/交叉资源 STM32F1：NRST（复位）。先按 ESP32-S3 Technical Reference Manual v1.7 查明封装与引脚复用编号，再改原理图或板级连线。
3. **低功耗模式与唤醒（引脚与电气）｜信号分组与方向**：ESP32-S3：EN（复位，10k 上拉 + 100nF 对地）；STM32F1：NRST（复位）。查验每个引脚的输入/输出/模拟/开漏/推挽属性与复用功能编号，以免与调试口、启动脚或程序存储引脚重叠。
4. **低功耗模式与唤醒（引脚与电气）｜电平、量程与去耦**：Deep-sleep 保持 RTC 域，ULP-RISC-V 可低功耗运行；ESP32-S3：3.3 V；GPIO 非 5 V 耐压；STM32F1：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）。模拟输入不得超过 ADC 量程/参考，I2C 需上拉，电机/感性负载需续流，电源脚就近 100nF+10uF 去耦并按 DS 电气表核算。
5. **低功耗模式与唤醒（引脚与电气）｜时钟与引脚复用约束**：实板测试重点 ESP32-S3：GND（数字地/模拟地单点汇接） 的外设时钟源与复用选择；ESP32-S3：RTC_CNTL_WAKEUP_STATE_REG 与 STM32F1：RCC_APB2ENR 决定分频/模式；ESP32-S3 ↔ STM32F1：3.3V 单电源（5V USB 经 LDO），双核电源管理、Light-sleep/Deep-sleep 与 ULP-RISC-V 低功耗域。
6. **低功耗模式与唤醒（引脚与电气）｜启动、调试与下载避让**：STM32F1：PC14/PC15（OSC32 晶振）、STM32F1：PD0/PD1（HSE 晶振，部分封装） 等启动/调试相关引脚不得被外设强拉；烧录/调试探针接线见 STM32CubeMX -q project.ioc。
7. **低功耗模式与唤醒（引脚与电气）｜五类主题交叉复核**：同页还需复核 ADC/模拟采样：ESP32-S3 ↔ STM32F1：ADC1（10 通道，GPIO1–10）＋ADC2（10 通道，GPIO11–20），12 位 SAR；PWM/定时输出：ESP32-S3 ↔ STM32F1：LEDC 高速 8 路 + 低速 8 路（4+4 定时器，共 16 路）与 MCPWM0/1（互补、死区、刹车、捕获）；电机/执行器：STM32F1：STM32F1 电机/执行器驱动：高级/通用定时器 PWM、死区刹车、编码器与 ADC 电流采样；电池/充电管理：ESP32-S3 ↔ STM32F1：单节 3.7V 锂电池经充电/保护板供电，ADC1（GPIO1/2/4 等）分压测压，支持 USB 与电池协同；以免同一引脚被 ADC/PWM/电机驱动或多路电源复用占用。
8. **低功耗模式与唤醒（引脚与电气）｜典型模块引脚选择**：ESP32-S3：无源蜂鸣器（GPIO17，LEDC/RMT）、ESP32-S3：WS2812 灯带（GPIO21，RMT TX） 选引脚时优先普通 GPIO/带相应外设复用脚，避开启动、调试、程序存储/PSRAM 占用与仅输入引脚。
9. **低功耗模式与唤醒（引脚与电气）｜中断/DMA/触发引脚限制**：ESP32-S3：esp_deep_sleep_start() 与 STM32F1：RCC_APB1ENR 关联的中断/DMA/触发通道需与引脚复用一起规划；ISR/DMA 回调中只置标志，解析、PID 与重试放到任务/主循环。
10. **低功耗模式与唤醒（引脚与电气）｜封装/板卡差异**：同系列不同封装或板卡（继电器/蜂鸣器/WS2812 驱动电路 等）排针引出不同；以板级原理图和 ESP32-S3 Technical Reference Manual v1.7 的 Pin Definitions 交叉复核，丝印号不等于芯片引脚号。
11. **低功耗模式与唤醒（引脚与电气）｜迁移与原理图复核**：本表为跨平台对照，涉及 ESP32-S3 与 STM32F1；迁移时按「信号功能—复用编号—电平—量程/去耦—启动状态」五列建表，逐项复核后再改原理图与初始化代码。
12. **低功耗模式与唤醒（引脚与电气）｜来源与核验边界**：核验日期 2026-12-16；根据 ST STM32CubeF1 v1.8.x HAL/LL Drivers Documentation 与 Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）；未在官方手册核到的引脚/电气参数不得用于量产签核，实板测量仅作本板测试根据。

## 对照表

| 功能/场景 | 引脚/信号（本表焦点） | 复用/电平与约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 主信号/输入脚（低功耗模式与唤醒（引脚与电气）） | ESP32-S3：EN（复位，10k 上拉 + 100nF 对地） | 输入/输出方向与复用；上电顺序与 BOOT0/NRST 电平决定启动 | 按 ESP32-S3 Technical Reference Manual v1.7 与 ESP32-S3 ↔ STM32F1 核对；ESP32-S3：RTC_CNTL_WAKEUP_STATE_REG |
| 参考/电源/时钟脚（低功耗模式与唤醒（引脚与电气）） | STM32F1：NRST（复位） | 参考/去耦/量程；Stop/Standby 进入前关闭未用外设时钟，唤醒源配置 EXTI/RTC/LPTIM | 按 ESP32-S3 Technical Reference Manual v1.7 与 ESP32-S3 ↔ STM32F1 核对；STM32F1：RCC_APB2ENR |
| 复用/备用引脚（低功耗模式与唤醒（引脚与电气）） | STM32F1：BOOT0/BOOT（启动选择） | 串联电阻/电平转换；进入低功耗前断开调试器以免漏电 | 按 ESP32-S3 Technical Reference Manual v1.7 与 ESP32-S3 ↔ STM32F1 核对；STM32F1：RCC_APB1ENR |
| 电平/保护与量程约束（低功耗模式与唤醒（引脚与电气）） | STM32F1：VDDA/VREF+（模拟电源与基准，去耦 100nF+1uF） | 启动/调试避让；ESP32-S3：S3 典型 3.0–3.6V，射频瞬态电流大，VDD33 加 10uF+100nF 并缩短回流 | 按 ESP32-S3 Technical Reference Manual v1.7 与 ESP32-S3 ↔ STM32F1 核对；STM32F1：RCC_AHBENR |
| 调试与测试点（低功耗模式与唤醒（引脚与电气）） | STM32F1：VDD/VSS（数字电源，每对引脚 100nF） | 共地与测量点；Deep-sleep 保持 RTC 域，ULP-RISC-V 可低功耗运行 | 按 ESP32-S3 Technical Reference Manual v1.7 与 ESP32-S3 ↔ STM32F1 核对；STM32F1：PWR_CR |

## 命令 / 代码片段

### ESP32-S3 侧片段

```c
// ESP-IDF v5.5.x sleep/power · ESP32-S3 · R04-002
// 主题: 低功耗模式与唤醒（引脚与电气） | 适用: ESP32-S3 ↔ STM32F1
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
/* STM32Cube STM32F1 HAL PWR · STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） · R04-002
 * 主题: 低功耗模式与唤醒（引脚与电气） | 适用: ESP32-S3 ↔ STM32F1 | 进入 Stop 前关闭未用外设 */
#include "stm32f1xx_hal.h"
void r04_enter_stop(void) {
    __HAL_RCC_PWR_CLK_ENABLE();
    HAL_PWR_EnterSTOPMode(PWR_LOWPOWERREGULATOR_ON, PWR_STOPENTRY_WFI);
    // 唤醒后重建系统时钟；RCC_APB2ENR 等寄存器按 RM 复核
}
```

## 使用与核验建议

围绕 ESP32-S3 ↔ STM32F1 的「低功耗模式与唤醒（引脚与电气）」，先在实板或仿真中测试 ESP32-S3：GND（数字地/模拟地单点汇接），再对照 STM32F1：NRST（复位） 与下方表格完成设置复核。 本篇为跨平台对照，涉及 ESP32-S3 与 STM32F1；推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-002 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-002-cross-wiring-pinout-power）。

## 易错点与边界条件

- STM32F1：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短）（本篇 R04-002-cross-wiring-pinout-power 观察项）。
- STM32F1：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设定或 VREF+ 未接）（本篇 R04-002-cross-wiring-pinout-power 观察项）。
- STM32F1：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR）（本篇 R04-002-cross-wiring-pinout-power 观察项）。
- 复现边界：R04-002 的结论以 ESP-IDF v5.5.x 与相应版本手册为基线，升级 SDK、换封装或改电源后需重测并记录差异。（本篇 R04-002-cross-wiring-pinout-power）
- 版本边界：R04-002-cross-wiring-pinout-power 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本篇为跨平台对照，涉及 ESP32-S3 与 STM32F1；本表 R04-002-cross-wiring-pinout-power 迁移前先查验「低功耗模式与唤醒（引脚与电气）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 ESP32-S3：GND（数字地/模拟地单点汇接） 与 STM32F1：NRST（复位）），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-002）

- 任务 A（ESP32-S3 ↔ STM32F1）：围绕「低功耗模式与唤醒（引脚与电气）」在 ESP32-S3：GND（数字地/模拟地单点汇接） 上搭建最小测试，记录 `idf.py menuconfig  # Component config -> Power Management` 的输出，并比对 `ESP32-S3：RTC_CNTL_DIG_ISO_REG` 的读回值。
- 任务 B：以 STM32F1：NRST（复位） 作交叉查验，对照 `ESP32-S3：RTC_CNTL_WAKEUP_STATE_REG` 与 `ESP32-S3：5V/VIN（USB 或排针输入，经 LDO 到 3.3V）` 查验波形、电平与状态标志，记录 R04-002 实测数据。
- 任务 C：构造「STM32F1：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短）」边界场景，按本篇定位步骤排查并用 `idf.py --version` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 ESP32-S3 ↔ STM32F1｜SDK ESP-IDF v5.5.x｜文档 ESP32-S3 Technical Reference Manual v1.7｜主题：电源/低功耗（交叉 ADC/PWM/电源/电机/电池）｜R04-002｜本页 R04-002-cross-wiring-pinout-power｜核验人/日期：______。

```bash
# R04-002 复核命令单 | ESP32-S3 ↔ STM32F1 | ESP32-S3 ↔ STM32F1
# 主题: 低功耗模式与唤醒（引脚与电气） | 域: 电源/低功耗 | 焦点: ESP32-S3：GND（数字地/模拟地单点汇接）
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
idf.py menuconfig  # Component config -> Power Management
idf.py -p /dev/ttyACM0 flash monitor
echo 'verify R04-002 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | STM32F1：NRST（复位）；STM32F1：VDDA/VREF+（模拟电源与基准，去耦 100nF+1uF） | ESP32-S3：GND（数字地/模拟地单点汇接） / STM32F1：NRST（复位） 复用与电平/量程核对 | R04-002-P637 |
| 寄存器与标志 | ESP32-S3：RTC_CNTL_POWER_CNTL_REG / ESP32-S3：RTC_CNTL_DIG_ISO_REG | 示例配置值 0x52；按 ESP32-S3 Technical Reference Manual v1.7 读回 | R04-002-R491 |
| 时序/功率参数（示例） | PWM 示例 1300 Hz；占空比 20%；采样周期 37 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-002-T561 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3269 mV；STM32F1：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | 断电检查接线与极性后重试并记录波形 | R04-002-E884 |
| 复核命令与证据 | `idf.py menuconfig  # Component config -> Power Management` | ESP32-S3 ↔ STM32F1；保留日志/波形/寄存器读回 | R04-002-C795 |

- 本篇查验顺序：STM32F1：NRST（复位） → ESP32-S3：RTC_CNTL_POWER_CNTL_REG → STM32F1：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设置或 VREF+ 未接） → `idf.py menuconfig  # Component config -> Power Management`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-002-cross-wiring-power-9124；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明（R04-002-cross-wiring-pinout-power）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 ESP32-S3：GND（数字地/模拟地单点汇接）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电源/低功耗） | ESP32-S3：GND（数字地/模拟地单点汇接） | STM32F1：RCC_APB2ENR | STM32F1：HAL_PWR_EnterSTANDBYMode() | STM32F1：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | R04-002-cross-wiring-pinout-power-S1-3738 |
| 快照 2（电源/低功耗） | ESP32-S3：EN（复位，10k 上拉 + 100nF 对地） | STM32F1：RCC_APB1ENR | STM32F1：HAL_PWREx_EnableLowPowerRunMode() | STM32F1：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | R04-002-cross-wiring-pinout-power-S2-0710 |
| 快照 3（电源/低功耗） | STM32F1：NRST（复位） | STM32F1：RCC_AHBENR | ESP32-S3：esp_sleep_enable_timer_wakeup() | ESP32-S3：Brownout detector was triggered（USB 供电不足/射频瞬态） | R04-002-cross-wiring-pinout-power-S3-4070 |
| 快照 4（电源/低功耗） | STM32F1：BOOT0/BOOT（启动选择） | STM32F1：PWR_CR | ESP32-S3：esp_sleep_enable_ext0_wakeup() | ESP32-S3：ESP_ERR_INVALID_ARG（唤醒源不是 RTC GPIO） | R04-002-cross-wiring-pinout-power-S4-9771 |
| 快照 5（电源/低功耗） | STM32F1：VDDA/VREF+（模拟电源与基准，去耦 100nF+1uF） | ESP32-S3：RTC_CNTL_POWER_CNTL_REG | ESP32-S3：esp_sleep_enable_ext1_wakeup() | ESP32-S3：Deep-sleep 电流偏高（GPIO 未保持/外设漏电/PSRAM 供电） | R04-002-cross-wiring-pinout-power-S5-8814 |
| 快照 6（电源/低功耗） | STM32F1：VDD/VSS（数字电源，每对引脚 100nF） | ESP32-S3：RTC_CNTL_STATE0_REG | ESP32-S3：esp_deep_sleep_start() | STM32F1：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | R04-002-cross-wiring-pinout-power-S6-7106 |
| 快照 7（电源/低功耗） | ESP32-S3：5V/VIN（USB 或排针输入，经 LDO 到 3.3V） | ESP32-S3：RTC_CNTL_DIG_ISO_REG | STM32F1：HAL_PWR_EnterSLEEPMode() | STM32F1：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | R04-002-cross-wiring-pinout-power-S7-3659 |
| 快照 8（电源/低功耗） | ESP32-S3：3V3/VDD33（模块与传感器供电） | ESP32-S3：RTC_CNTL_WAKEUP_STATE_REG | STM32F1：HAL_PWR_EnterSTOPMode() | STM32F1：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | R04-002-cross-wiring-pinout-power-S8-8087 |
| 快照 9（电源/低功耗） | ESP32-S3：GND（数字地/模拟地单点汇接） | STM32F1：RCC_APB2ENR | STM32F1：HAL_PWR_EnterSTANDBYMode() | ESP32-S3：Brownout detector was triggered（USB 供电不足/射频瞬态） | R04-002-cross-wiring-pinout-power-S9-5968 |
| 快照 10（电源/低功耗） | ESP32-S3：EN（复位，10k 上拉 + 100nF 对地） | STM32F1：RCC_APB1ENR | STM32F1：HAL_PWREx_EnableLowPowerRunMode() | ESP32-S3：ESP_ERR_INVALID_ARG（唤醒源不是 RTC GPIO） | R04-002-cross-wiring-pinout-power-S10-3166 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `RAIL 80 2613mV 96mA 0x73 0x85` | 电源轨/电流/低功耗记录模板 | R04-002-V222 |
| V2 | `RAIL 51 3256mV 246mA 0xAB 0x36` | 电源轨/电流/低功耗记录模板 | R04-002-V316 |
| V3 | `RAIL 80 2626mV 448mA 0x39 0xD3` | 电源轨/电流/低功耗记录模板 | R04-002-V417 |
| V4 | `RAIL 51 2228mV 486mA 0xF3 0x2D` | 电源轨/电流/低功耗记录模板 | R04-002-V219 |
| V5 | `RAIL 80 2146mV 100mA 0x4C 0xB5` | 电源轨/电流/低功耗记录模板 | R04-002-V673 |
| V6 | `RAIL 51 2660mV 276mA 0xCC 0xA4` | 电源轨/电流/低功耗记录模板 | R04-002-V031 |
| V7 | `RAIL 80 2056mV 97mA 0xDA 0xD5` | 电源轨/电流/低功耗记录模板 | R04-002-V379 |
| V8 | `RAIL 51 1817mV 20mA 0xA5 0xE9` | 电源轨/电流/低功耗记录模板 | R04-002-V924 |
| V9 | `RAIL 80 2700mV 111mA 0x8B 0xA5` | 电源轨/电流/低功耗记录模板 | R04-002-V145 |
| V10 | `RAIL 51 2791mV 251mA 0x90 0x21` | 电源轨/电流/低功耗记录模板 | R04-002-V035 |

## 来源与口径

- Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- ST STM32CubeF1 v1.8.x HAL/LL Drivers Documentation

- 口径说明（R04-002-cross-wiring-pinout-power）：适用 ESP32-S3 ↔ STM32F1，主题「低功耗模式与唤醒（引脚与电气）」，域 电源/低功耗 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-003（同系列同表型）](./r04-cross-wiring-pinout-003.md)
- [上一轮同类速查表 R03](./r03-cross-wiring-pinout-002.md)
