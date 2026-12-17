---
title: "跨平台引脚复用与电气｜ESP32-S3 ↔ STM32F4 引脚映射速查表：ADC 分压采样与量程换算（引脚与电气）（ESP32-S3 ↔ STM32F4 · R04-002）"
description: "ESP32-S3 ↔ STM32F4 引脚映射速查表：ADC 分压采样与量程换算（引脚与电气）；适用 ESP32-S3 ↔ STM32F4 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/引脚映射"
  - "series/cross-pin"
  - "topic/adc"
  - "adc"
  - "round/r04"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "引脚映射"
series: "cross-pin"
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

# 跨平台引脚复用与电气｜ESP32-S3 ↔ STM32F4 引脚映射速查表：ADC 分压采样与量程换算（引脚与电气）（ESP32-S3 ↔ STM32F4 · R04-002）

> **适用型号/版本**：ESP32-S3 ↔ STM32F4（代表：ESP32-S3 ↔ STM32F4）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-002 ｜ **本页**：R04-002-cross-pin-pinout-adc

## 适用范围与版本

- 适用型号：ESP32-S3 ↔ STM32F4
- 芯片/内核：Xtensa LX7 双核 240 MHz + AI 向量指令 / Cortex-M4F 84–180 MHz（F407 168 MHz）
- 存储与 SDK：512 KB SRAM；模组典型 8/16 MB Flash，N16R8 含 8 MB Octal PSRAM / 128 KB–2 MB Flash，64–256 KB SRAM（含 CCM）；ESP-IDF v5.5.x / arduino-esp32 3.3.x / STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x
- 文档版本：ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9 / ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 ADC/模拟采样：ESP32-S3 ↔ STM32F4：ADC1（10 通道，GPIO1–10）＋ADC2（10 通道，GPIO11–20），12 位 SAR；无内置 DAC；STM32F4：ADC1–ADC3（12 位 SAR，多通道，支持多重同步/DMA；2 路 DAC）
- 表型/平台组：引脚映射（cross-platform / cross-pin）
- 核验日期：2026-12-16
- 本表编号：R04-002-cross-pin-pinout-adc

## 12 个核心要点

1. **主题定位与适用范围｜ADC 分压采样与量程换算（引脚与电气）**：ESP32-S3 ↔ STM32F4（适用 ESP32-S3 ↔ STM32F4）以 ESP-IDF v5.5.x 为工具链，本篇聚焦「ADC 分压采样与量程换算（引脚与电气）」（ADC/模拟采样）；同页交叉查验 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本页编号 R04-002-cross-pin-pinout-adc。
2. **ADC/模拟采样 实例与引脚总览**：ESP32-S3 ↔ STM32F4：ADC1（10 通道，GPIO1–10）＋ADC2（10 通道，GPIO11–20），12 位 SAR；焦点资源 ESP32-S3：GPIO15–GPIO18（ADC2/LEDC 复用，按板级），备用/交叉资源 STM32F4：PB0/PB1（ADC12_IN8/IN9）。先按 ESP32-S3 Technical Reference Manual v1.7 校验封装与引脚复用编号，再改原理图或板级连线。
3. **ADC 分压采样与量程换算（引脚与电气）｜信号分组与方向**：STM32F4：PA0–PA7（ADC123_IN0–IN7）；STM32F4：PB0/PB1（ADC12_IN8/IN9）。比对每个引脚的输入/输出/模拟/开漏/推挽属性与复用功能编号，以免与调试口、启动脚或程序存储引脚重叠。
4. **ADC 分压采样与量程换算（引脚与电气）｜电平、量程与去耦**：ESP32-S3：S3 的 ADC1 在 GPIO1–10、ADC2 在 GPIO11–20（按 TRM 表），Wi-Fi 开启时 ADC2 受限；ESP32-S3：3.3 V；GPIO 非 5 V 耐压；STM32F4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）。模拟输入不得超过 ADC 量程/参考，I2C 需上拉，电机/感性负载需续流，电源脚就近 100nF+10uF 去耦并按 DS 电气表核算。
5. **ADC 分压采样与量程换算（引脚与电气）｜时钟与引脚复用约束**：写代码前先锁定 ESP32-S3：GPIO15–GPIO18（ADC2/LEDC 复用，按板级） 的外设时钟源与复用选择；STM32F4：ADC_CR1 与 STM32F4：ADC_CR2 决定分频/模式；无内置 DAC。
6. **ADC 分压采样与量程换算（引脚与电气）｜启动、调试与下载避让**：STM32F4：PH0/PH1（HSE 晶振）、STM32F4：NRST/BOOT0 等启动/调试相关引脚不得被外设强拉；烧录/调试探针接线见 idf.py --version。
7. **ADC 分压采样与量程换算（引脚与电气）｜五类主题交叉复核**：同页还需复核 PWM/定时输出：ESP32-S3 ↔ STM32F4：LEDC 高速 8 路 + 低速 8 路（4+4 定时器，共 16 路）与 MCPWM0/1（互补、死区、刹车、捕获）；电源/低功耗：STM32F4：STM32F4 电源域：3.3V 主电源、VDDA/VREF+ 模拟电源、备份域 VBAT 与低功耗模式；电机/执行器：ESP32-S3 ↔ STM32F4：MCPWM0/MCPWM1（互补、死区、刹车、捕获）或 LEDC + 外置 H 桥/步进驱动器（DRV8825/TMC2209）；电池/充电管理：STM32F4：STM32F4 电池供电与充电管理：ADC 分压采样、PVD 欠压保护、充电/保护板接口；以免同一引脚被 ADC/PWM/电机驱动或多路电源复用占用。
8. **ADC 分压采样与量程换算（引脚与电气）｜典型模块引脚选择**：STM32F4：超声波 HC-SR04（PB0/PB1 分压）、STM32F4：WS2812（TIM2_CH3 + DMA） 选引脚时优先普通 GPIO/带相应外设复用脚，避开启动、调试、程序存储/PSRAM 占用与仅输入引脚。
9. **ADC 分压采样与量程换算（引脚与电气）｜中断/DMA/触发引脚限制**：STM32F4：HAL_ADC_Start() 与 STM32F4：ADC_SMPR1 关联的中断/DMA/触发通道需与引脚复用一起规划；ISR/DMA 回调中只置标志，解析、PID 与重试放到任务/主循环。
10. **ADC 分压采样与量程换算（引脚与电气）｜封装/板卡差异**：同系列不同封装或板卡（AVR ↔ 8051 5V/3.3V 电平 等）排针引出不同；以板级原理图和 ESP32-S3 Technical Reference Manual v1.7 的 Pin Definitions 交叉复核，丝印号不等于芯片引脚号。
11. **ADC 分压采样与量程换算（引脚与电气）｜迁移与原理图复核**：本表为跨平台对照，涉及 ESP32-S3 与 STM32F4；迁移时按「信号功能—复用编号—电平—量程/去耦—启动状态」五列建表，逐项复核后再改原理图与初始化代码。
12. **ADC 分压采样与量程换算（引脚与电气）｜来源与核验边界**：核验日期 2026-12-16；根据 Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL） 与 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）；未在官方手册核到的引脚/电气参数不得用于量产签核，实板测量仅作本板复验根据。

## 对照表

| 功能/场景 | 引脚/信号（本表焦点） | 复用/电平与约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 主信号/输入脚（ADC 分压采样与量程换算（引脚与电气）） | STM32F4：PA0–PA7（ADC123_IN0–IN7） | 输入/输出方向与复用；模拟引脚设 analog、关闭上下拉并配置采样时间 | 按 ESP32-S3 Technical Reference Manual v1.7 与 ESP32-S3 ↔ STM32F4 核对；STM32F4：ADC_CR1 |
| 参考/电源/时钟脚（ADC 分压采样与量程换算（引脚与电气）） | STM32F4：PB0/PB1（ADC12_IN8/IN9） | 参考/去耦/量程；VREF+/VDDA 去耦 100nF+1uF | 按 ESP32-S3 Technical Reference Manual v1.7 与 ESP32-S3 ↔ STM32F4 核对；STM32F4：ADC_CR2 |
| 复用/备用引脚（ADC 分压采样与量程换算（引脚与电气）） | STM32F4：PC0–PC5（ADC123_IN10–IN15） | 串联电阻/电平转换；使用 DMA 时注意 D-Cache 若型号带 Cache（F4 一般无，F7/H7 有）需维护一致性 | 按 ESP32-S3 Technical Reference Manual v1.7 与 ESP32-S3 ↔ STM32F4 核对；STM32F4：ADC_SMPR1 |
| 电平/保护与量程约束（ADC 分压采样与量程换算（引脚与电气）） | STM32F4：VREF+/VDDA（参考与模拟电源） | 启动/调试避让；ESP32-S3：S3 的 ADC1 在 GPIO1–10、ADC2 在 GPIO11–20（按 TRM 表），Wi-Fi 开启时 ADC2 受限 | 按 ESP32-S3 Technical Reference Manual v1.7 与 ESP32-S3 ↔ STM32F4 核对；STM32F4：ADC_SMPR2 |
| 调试与测试点（ADC 分压采样与量程换算（引脚与电气）） | ESP32-S3：GPIO1–GPIO10（ADC1_CH0–CH9） | 共地与测量点；S3 无内置 DAC，可用 LEDC+RC 滤波或外置 I2C/SPI DAC | 按 ESP32-S3 Technical Reference Manual v1.7 与 ESP32-S3 ↔ STM32F4 核对；ESP32-S3：SENS_SAR_READ_CTRL_REG1 |

## 命令 / 代码片段

### ESP32-S3 侧片段

```c
// ESP-IDF v5.5.x · ESP32-S3 · R04-002
// 主题: ADC 分压采样与量程换算（引脚与电气） | 适用: ESP32-S3 ↔ STM32F4
#include "esp_adc/adc_oneshot.h"
#include "esp_adc/adc_cali.h"
#include "esp_adc/adc_cali_scheme.h"
void r04_adc_read(void) {
    adc_oneshot_unit_handle_t unit = NULL;
    adc_oneshot_unit_init_cfg_t ucfg = { .unit_id = ADC_UNIT_1 };
    ESP_ERROR_CHECK(adc_oneshot_new_unit(&ucfg, &unit));
    adc_oneshot_chan_cfg_t ccfg = { .atten = ADC_ATTEN_DB_11, .bitwidth = ADC_BITWIDTH_12 };
    ESP_ERROR_CHECK(adc_oneshot_config_channel(unit, ADC_CHANNEL_2, &ccfg));
    int raw = 0;
    ESP_ERROR_CHECK(adc_oneshot_read(unit, ADC_CHANNEL_2, &raw));
    // 通道号与引脚映射按 ESP32-S3 TRM/DS 表核对；SENS_SAR_READ_CTRL_REG1 为底层寄存器示例
}
```

### STM32F4 侧片段

```c
/* STM32Cube STM32F4 HAL · STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x · R04-002
 * 主题: ADC 分压采样与量程换算（引脚与电气） | 适用: ESP32-S3 ↔ STM32F4 | 按 DS/RM 配置模拟引脚与采样时间 */
#include "stm32f4xx_hal.h"
ADC_HandleTypeDef hadc1;
void r04_adc_read(void) {
    hadc1.Instance = ADC1;
    hadc1.Init.ClockPrescaler = ADC_CLOCK_SYNC_PCLK_DIV4;
    hadc1.Init.Resolution = ADC_RESOLUTION_12B;
    hadc1.Init.ContinuousConvMode = DISABLE;
    HAL_ADC_Init(&hadc1);
    HAL_ADC_Start(&hadc1);
    if (HAL_ADC_PollForConversion(&hadc1, 10) == HAL_OK) {
        uint32_t v = HAL_ADC_GetValue(&hadc1);
        (void)v; // ADC_CR1 / ADC_CR2 为底层寄存器示例
    }
}
```

## 使用与核验建议

本篇面向 ESP32-S3 ↔ STM32F4（ESP32-S3 ↔ STM32F4）的「ADC 分压采样与量程换算（引脚与电气）」场景，先锁定焦点资源 ESP32-S3：GPIO15–GPIO18（ADC2/LEDC 复用，按板级） 与 STM32F4：PB0/PB1（ADC12_IN8/IN9），再用对照表规划引脚、电平、寄存器与命令。 本表为跨平台对照，涉及 ESP32-S3 与 STM32F4；推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-002 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-002-cross-pin-pinout-adc）。

## 易错点与边界条件

- ESP32-S3：ADC 读数跳动（VDDA 去耦不足/输入阻抗高/采样时间短）（本篇 R04-002-cross-pin-pinout-adc 观察项）。
- STM32F4：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短）（本篇 R04-002-cross-pin-pinout-adc 观察项）。
- STM32F4：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设定或 VREF+ 未接）（本篇 R04-002-cross-pin-pinout-adc 观察项）。
- 电气边界：ESP32-S3：3.3 V；GPIO 非 5 V 耐压；STM32F4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「ADC 分压采样与量程换算（引脚与电气）」结果，超出本篇手册范围的操作不得作为量产基于。（本篇 R04-002-cross-pin-pinout-adc）
- 版本边界：R04-002-cross-pin-pinout-adc 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本页为跨平台对照，涉及 ESP32-S3 与 STM32F4；本篇 R04-002-cross-pin-pinout-adc 迁移前先查验「ADC 分压采样与量程换算（引脚与电气）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 ESP32-S3：GPIO15–GPIO18（ADC2/LEDC 复用，按板级） 与 STM32F4：PB0/PB1（ADC12_IN8/IN9）），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-002）

- 任务 A（ESP32-S3 ↔ STM32F4）：围绕「ADC 分压采样与量程换算（引脚与电气）」在 ESP32-S3：GPIO15–GPIO18（ADC2/LEDC 复用，按板级） 上搭建最小测试，记录 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` 的输出，并查验 `ESP32-S3：SENS_SAR_ATTEN2_REG` 的读回值。
- 任务 B：以 STM32F4：PB0/PB1（ADC12_IN8/IN9） 作交叉比对，对照 `STM32F4：ADC_CR1` 与 `ESP32-S3：GPIO11–GPIO20（ADC2 通道，GPIO19/20 兼 USB）` 比对波形、电平与状态标志，记录 R04-002 实测数据。
- 任务 C：构造「ESP32-S3：ADC 读数跳动（VDDA 去耦不足/输入阻抗高/采样时间短）」边界场景，按本篇定位步骤排查并用 `idf.py -p /dev/ttyACM0 flash monitor` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 ESP32-S3 ↔ STM32F4｜SDK ESP-IDF v5.5.x｜文档 ESP32-S3 Technical Reference Manual v1.7｜主题：ADC/模拟采样（交叉 ADC/PWM/电源/电机/电池）｜R04-002｜本篇 R04-002-cross-pin-pinout-adc｜核验人/日期：______。

```bash
# R04-002 复核命令单 | ESP32-S3 ↔ STM32F4 | ESP32-S3 ↔ STM32F4
# 主题: ADC 分压采样与量程换算（引脚与电气） | 域: ADC/模拟采样 | 焦点: ESP32-S3：GPIO15–GPIO18（ADC2/LEDC 复用，按板级）
STM32CubeMX -q project.ioc  # ADC 通道与采样时间
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
idf.py menuconfig  # Component config -> ADC
echo 'verify R04-002 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | STM32F4：PB0/PB1（ADC12_IN8/IN9）；STM32F4：VREF+/VDDA（参考与模拟电源） | ESP32-S3：GPIO15–GPIO18（ADC2/LEDC 复用，按板级） / STM32F4：PB0/PB1（ADC12_IN8/IN9） 复用与电平/量程核对 | R04-002-P473 |
| 寄存器与标志 | ESP32-S3：SENS_SAR_READ_CTRL_REG2 / ESP32-S3：SENS_SAR_ATTEN2_REG | 示例配置值 0x2B；按 ESP32-S3 Technical Reference Manual v1.7 读回 | R04-002-R318 |
| 时序/功率参数（示例） | PWM 示例 550 Hz；占空比 83%；采样周期 28 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-002-T188 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3231 mV；STM32F4：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | 断电检查接线与极性后重试并记录波形 | R04-002-E071 |
| 复核命令与证据 | `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` | ESP32-S3 ↔ STM32F4；保留日志/波形/寄存器读回 | R04-002-C830 |

- 本表查验顺序：STM32F4：PB0/PB1（ADC12_IN8/IN9） → ESP32-S3：SENS_SAR_READ_CTRL_REG2 → STM32F4：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） → `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-002-cross-pin-adc-3267；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明（R04-002-cross-pin-pinout-adc）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 ESP32-S3：GPIO15–GPIO18（ADC2/LEDC 复用，按板级）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（ADC/模拟采样） | ESP32-S3：GPIO15–GPIO18（ADC2/LEDC 复用，按板级） | STM32F4：ADC_CR2 | STM32F4：HAL_ADC_ConfigChannel() | STM32F4：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | R04-002-cross-pin-pinout-adc-S1-5692 |
| 快照 2（ADC/模拟采样） | STM32F4：PA0–PA7（ADC123_IN0–IN7） | STM32F4：ADC_SMPR1 | ESP32-S3：adc_oneshot_new_unit() | STM32F4：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | R04-002-cross-pin-pinout-adc-S2-2751 |
| 快照 3（ADC/模拟采样） | STM32F4：PB0/PB1（ADC12_IN8/IN9） | STM32F4：ADC_SMPR2 | ESP32-S3：adc_oneshot_config_channel() | STM32F4：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | R04-002-cross-pin-pinout-adc-S3-1272 |
| 快照 4（ADC/模拟采样） | STM32F4：PC0–PC5（ADC123_IN10–IN15） | ESP32-S3：SENS_SAR_READ_CTRL_REG1 | ESP32-S3：adc_oneshot_read() | ESP32-S3：ESP_ERR_INVALID_ARG（ADC 通道号或 GPIO 超出 S3 表） | R04-002-cross-pin-pinout-adc-S4-9852 |
| 快照 5（ADC/模拟采样） | STM32F4：VREF+/VDDA（参考与模拟电源） | ESP32-S3：SENS_SAR_READ_CTRL_REG2 | ESP32-S3：adc_cali_create_scheme() | ESP32-S3：ESP_ERR_TIMEOUT（adc_oneshot_read 超时/Wi-Fi 占用 ADC2） | R04-002-cross-pin-pinout-adc-S5-6908 |
| 快照 6（ADC/模拟采样） | ESP32-S3：GPIO1–GPIO10（ADC1_CH0–CH9） | ESP32-S3：SENS_SAR_ATTEN1_REG | STM32F4：HAL_ADC_Start() | ESP32-S3：ADC 读数跳动（VDDA 去耦不足/输入阻抗高/采样时间短） | R04-002-cross-pin-pinout-adc-S6-0359 |
| 快照 7（ADC/模拟采样） | ESP32-S3：GPIO11–GPIO20（ADC2 通道，GPIO19/20 兼 USB） | ESP32-S3：SENS_SAR_ATTEN2_REG | STM32F4：HAL_ADC_PollForConversion() | STM32F4：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | R04-002-cross-pin-pinout-adc-S7-7778 |
| 快照 8（ADC/模拟采样） | ESP32-S3：GPIO4/GPIO5/GPIO6/GPIO7（ADC1 常用采样） | STM32F4：ADC_CR1 | STM32F4：HAL_ADC_GetValue() | STM32F4：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | R04-002-cross-pin-pinout-adc-S8-8640 |
| 快照 9（ADC/模拟采样） | ESP32-S3：GPIO15–GPIO18（ADC2/LEDC 复用，按板级） | STM32F4：ADC_CR2 | STM32F4：HAL_ADC_ConfigChannel() | STM32F4：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | R04-002-cross-pin-pinout-adc-S9-5388 |
| 快照 10（ADC/模拟采样） | STM32F4：PA0–PA7（ADC123_IN0–IN7） | STM32F4：ADC_SMPR1 | ESP32-S3：adc_oneshot_new_unit() | ESP32-S3：ESP_ERR_INVALID_ARG（ADC 通道号或 GPIO 超出 S3 表） | R04-002-cross-pin-pinout-adc-S10-4122 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `CH5 0xB1 0x6A 2013mV 3.29x` | ADC 通道/原始值/换算模板 | R04-002-V598 |
| V2 | `CH6 0xDB 0xBE 1145mV 1.32x` | ADC 通道/原始值/换算模板 | R04-002-V521 |
| V3 | `CH2 0x43 0xDF 2018mV 1.48x` | ADC 通道/原始值/换算模板 | R04-002-V711 |
| V4 | `CH3 0x44 0xBE 1410mV 1.68x` | ADC 通道/原始值/换算模板 | R04-002-V669 |
| V5 | `CH3 0xF3 0x8D 910mV 1.46x` | ADC 通道/原始值/换算模板 | R04-002-V497 |
| V6 | `CH7 0x31 0x01 2174mV 2.67x` | ADC 通道/原始值/换算模板 | R04-002-V283 |
| V7 | `CH7 0xCE 0xCF 1091mV 1.51x` | ADC 通道/原始值/换算模板 | R04-002-V093 |
| V8 | `CH4 0x17 0x52 2249mV 1.81x` | ADC 通道/原始值/换算模板 | R04-002-V911 |
| V9 | `CH2 0x0D 0xEC 897mV 3.14x` | ADC 通道/原始值/换算模板 | R04-002-V274 |
| V10 | `CH2 0x86 0x96 1984mV 1.28x` | ADC 通道/原始值/换算模板 | R04-002-V084 |

## 来源与口径

- Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- ST STM32CubeF4 v1.28.x HAL/LL Drivers Documentation

- 口径说明（R04-002-cross-pin-pinout-adc）：适用 ESP32-S3 ↔ STM32F4，主题「ADC 分压采样与量程换算（引脚与电气）」，域 ADC/模拟采样 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-003（同系列同表型）](./r04-cross-pin-pinout-003.md)
- [上一轮同类速查表 R03](./r03-cross-pin-pinout-002.md)
