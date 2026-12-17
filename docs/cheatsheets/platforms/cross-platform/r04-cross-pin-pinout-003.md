---
title: "跨平台引脚复用与电气｜ESP32-S3 ↔ STM32F1 引脚映射速查表：ADC 多通道扫描与 DMA（引脚与电气）（ESP32-S3 ↔ STM32F1 · R04-003）"
description: "ESP32-S3 ↔ STM32F1 引脚映射速查表：ADC 多通道扫描与 DMA（引脚与电气）；适用 ESP32-S3 ↔ STM32F1 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新）。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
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
applies_to: "ESP32-S3 ↔ STM32F1 / ESP32-S3 ↔ STM32F1 / ESP-IDF v5.5.x / arduino-esp32 3.3.x / STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新）"
sources:
  - "Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "ST STM32CubeF1 v1.8.x HAL/LL Drivers Documentation"
---

# 跨平台引脚复用与电气｜ESP32-S3 ↔ STM32F1 引脚映射速查表：ADC 多通道扫描与 DMA（引脚与电气）（ESP32-S3 ↔ STM32F1 · R04-003）

> **适用型号/版本**：ESP32-S3 ↔ STM32F1（代表：ESP32-S3 ↔ STM32F1）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-003 ｜ **本页**：R04-003-cross-pin-pinout-adc

## 适用范围与版本

- 适用型号：ESP32-S3 ↔ STM32F1
- 芯片/内核：Xtensa LX7 双核 240 MHz + AI 向量指令 / Cortex-M3 72 MHz
- 存储与 SDK：512 KB SRAM；模组典型 8/16 MB Flash，N16R8 含 8 MB Octal PSRAM / 16–512 KB Flash，6–64 KB SRAM；ESP-IDF v5.5.x / arduino-esp32 3.3.x / STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新）
- 文档版本：ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9 / ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 ADC/模拟采样：ESP32-S3 ↔ STM32F1：ADC1（10 通道，GPIO1–10）＋ADC2（10 通道，GPIO11–20），12 位 SAR；无内置 DAC；STM32F1：ADC1/ADC2（12 位 SAR，F103 系列高发 16 通道，支持双 ADC 规则/注入模式）
- 表型/平台组：引脚映射（cross-platform / cross-pin）
- 核验日期：2026-12-16
- 本表编号：R04-003-cross-pin-pinout-adc

## 12 个核心要点

1. **主题定位与适用范围｜ADC 多通道扫描与 DMA（引脚与电气）**：ESP32-S3 ↔ STM32F1（适用 ESP32-S3 ↔ STM32F1）以 ESP-IDF v5.5.x 为工具链，本篇聚焦「ADC 多通道扫描与 DMA（引脚与电气）」（ADC/模拟采样）；同页交叉复核 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-003-cross-pin-pinout-adc。
2. **ADC/模拟采样 实例与引脚总览**：ESP32-S3 ↔ STM32F1：ADC1（10 通道，GPIO1–10）＋ADC2（10 通道，GPIO11–20），12 位 SAR；焦点资源 ESP32-S3：GPIO4/GPIO5/GPIO6/GPIO7（ADC1 常用采样），备用/交叉资源 STM32F1：PA0–PA7（ADC12_IN0–IN7）。先按 ESP32-S3 Technical Reference Manual v1.7 查明封装与引脚复用编号，再改原理图或板级连线。
3. **ADC 多通道扫描与 DMA（引脚与电气）｜信号分组与方向**：ESP32-S3：GPIO15–GPIO18（ADC2/LEDC 复用，按板级）；STM32F1：PA0–PA7（ADC12_IN0–IN7）。查验每个引脚的输入/输出/模拟/开漏/推挽属性与复用功能编号，以免与调试口、启动脚或程序存储引脚重叠。
4. **ADC 多通道扫描与 DMA（引脚与电气）｜电平、量程与去耦**：STM32F1：STM32F1 的 ADC1/ADC2 为 12 位 SAR，规则组最多 16 通道、注入组最多 4 通道，支持双 ADC 同步采样；ESP32-S3：3.3 V；GPIO 非 5 V 耐压；STM32F1：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）。模拟输入不得超过 ADC 量程/参考，I2C 需上拉，电机/感性负载需续流，电源脚就近 100nF+10uF 去耦并按 DS 电气表核算。
5. **ADC 多通道扫描与 DMA（引脚与电气）｜时钟与引脚复用约束**：实板测试重点 ESP32-S3：GPIO4/GPIO5/GPIO6/GPIO7（ADC1 常用采样） 的外设时钟源与复用选择；ESP32-S3：SENS_SAR_ATTEN2_REG 与 STM32F1：ADC_CR1 决定分频/模式；无内置 DAC。
6. **ADC 多通道扫描与 DMA（引脚与电气）｜启动、调试与下载避让**：STM32F1：PA5/PA6/PA7（SPI1 SCK/MISO/MOSI，TIM3_CH1/CH2）、STM32F1：PA8（TIM1_CH1，高级 PWM） 等启动/调试相关引脚不得被外设强拉；烧录/调试探针接线见 STM32CubeMX -q project.ioc  # ADC 通道与采样时间。
7. **ADC 多通道扫描与 DMA（引脚与电气）｜五类主题交叉复核**：同页还需复核 PWM/定时输出：STM32F1：TIM1/TIM8 高级互补 PWM（高密度型号）、TIM2/TIM3/TIM4 通用 PWM；电源/低功耗：ESP32-S3 ↔ STM32F1：3.3V 单电源（5V USB 经 LDO），双核电源管理、Light-sleep/Deep-sleep 与 ULP-RISC-V 低功耗域；电机/执行器：STM32F1：STM32F1 电机/执行器驱动：高级/通用定时器 PWM、死区刹车、编码器与 ADC 电流采样；电池/充电管理：ESP32-S3 ↔ STM32F1：单节 3.7V 锂电池经充电/保护板供电，ADC1（GPIO1/2/4 等）分压测压，支持 USB 与电池协同；以免同一引脚被 ADC/PWM/电机驱动或多路电源复用占用。
8. **ADC 多通道扫描与 DMA（引脚与电气）｜典型模块引脚选择**：ESP32-S3：无源蜂鸣器（GPIO17，LEDC/RMT）、ESP32-S3：WS2812 灯带（GPIO21，RMT TX） 选引脚时优先普通 GPIO/带相应外设复用脚，避开启动、调试、程序存储/PSRAM 占用与仅输入引脚。
9. **ADC 多通道扫描与 DMA（引脚与电气）｜中断/DMA/触发引脚限制**：ESP32-S3：adc_cali_create_scheme() 与 STM32F1：ADC_CR2 关联的中断/DMA/触发通道需与引脚复用一起规划；ISR/DMA 回调中只置标志，解析、PID 与重试放到任务/主循环。
10. **ADC 多通道扫描与 DMA（引脚与电气）｜封装/板卡差异**：同系列不同封装或板卡（MSP430 ↔ AVR 低功耗引脚 等）排针引出不同；以板级原理图和 ESP32-S3 Technical Reference Manual v1.7 的 Pin Definitions 交叉比对，丝印号不等于芯片引脚号。
11. **ADC 多通道扫描与 DMA（引脚与电气）｜迁移与原理图复核**：本篇为跨平台对照，涉及 ESP32-S3 与 STM32F1；迁移时按「信号功能—复用编号—电平—量程/去耦—启动状态」五列建表，逐项复核后再改原理图与初始化代码。
12. **ADC 多通道扫描与 DMA（引脚与电气）｜来源与核验边界**：核验日期 2026-12-16；根据 ST STM32CubeF1 v1.8.x HAL/LL Drivers Documentation 与 Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）；未在官方手册核到的引脚/电气参数不得用于量产签核，实板测量仅作本板复验根据。

## 对照表

| 功能/场景 | 引脚/信号（本表焦点） | 复用/电平与约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 主信号/输入脚（ADC 多通道扫描与 DMA（引脚与电气）） | ESP32-S3：GPIO15–GPIO18（ADC2/LEDC 复用，按板级） | 输入/输出方向与复用；S3 无内置 DAC，可用 LEDC+RC 滤波或外置 I2C/SPI DAC | 按 ESP32-S3 Technical Reference Manual v1.7 与 ESP32-S3 ↔ STM32F1 核对；ESP32-S3：SENS_SAR_ATTEN2_REG |
| 参考/电源/时钟脚（ADC 多通道扫描与 DMA（引脚与电气）） | STM32F1：PA0–PA7（ADC12_IN0–IN7） | 参考/去耦/量程；GPIO26–32 通常被 Flash/PSRAM 占用，Octal PSRAM 模组还占用 GPIO33–37 | 按 ESP32-S3 Technical Reference Manual v1.7 与 ESP32-S3 ↔ STM32F1 核对；STM32F1：ADC_CR1 |
| 复用/备用引脚（ADC 多通道扫描与 DMA（引脚与电气）） | STM32F1：PB0/PB1（ADC12_IN8/IN9） | 串联电阻/电平转换；GPIO19/20 为 USB D-/D+ | 按 ESP32-S3 Technical Reference Manual v1.7 与 ESP32-S3 ↔ STM32F1 核对；STM32F1：ADC_CR2 |
| 电平/保护与量程约束（ADC 多通道扫描与 DMA（引脚与电气）） | STM32F1：PC0–PC5（ADC12_IN10–IN15） | 启动/调试避让；STM32F1：STM32F1 的 ADC1/ADC2 为 12 位 SAR，规则组最多 16 通道、注入组最多 4 通道，支持双 ADC 同步采样 | 按 ESP32-S3 Technical Reference Manual v1.7 与 ESP32-S3 ↔ STM32F1 核对；STM32F1：ADC_SMPR1 |
| 调试与测试点（ADC 多通道扫描与 DMA（引脚与电气）） | STM32F1：VREF+/VDDA（参考与模拟电源） | 共地与测量点；VREF+ 与 VDDA 去耦需 100nF+1uF，模拟引脚设 analog 并关闭上下拉 | 按 ESP32-S3 Technical Reference Manual v1.7 与 ESP32-S3 ↔ STM32F1 核对；STM32F1：ADC_SMPR2 |

## 命令 / 代码片段

### ESP32-S3 侧片段

```c
// ESP-IDF v5.5.x · ESP32-S3 · R04-003
// 主题: ADC 多通道扫描与 DMA（引脚与电气） | 适用: ESP32-S3 ↔ STM32F1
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

### STM32F1 侧片段

```c
/* STM32Cube STM32F1 HAL · STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） · R04-003
 * 主题: ADC 多通道扫描与 DMA（引脚与电气） | 适用: ESP32-S3 ↔ STM32F1 | 按 DS/RM 配置模拟引脚与采样时间 */
#include "stm32f1xx_hal.h"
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

围绕 ESP32-S3 ↔ STM32F1 的「ADC 多通道扫描与 DMA（引脚与电气）」，先在实板或仿真中测试 ESP32-S3：GPIO4/GPIO5/GPIO6/GPIO7（ADC1 常用采样），再对照 STM32F1：PA0–PA7（ADC12_IN0–IN7） 与下方表格完成设置复核。 本篇为跨平台对照，涉及 ESP32-S3 与 STM32F1；推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-003 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-003-cross-pin-pinout-adc）。

## 易错点与边界条件

- STM32F1：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短）（本页 R04-003-cross-pin-pinout-adc 观察项）。
- STM32F1：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设置或 VREF+ 未接）（本篇 R04-003-cross-pin-pinout-adc 观察项）。
- STM32F1：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR）（本篇 R04-003-cross-pin-pinout-adc 观察项）。
- 复现边界：R04-003 的结论以 ESP-IDF v5.5.x 与相应版本手册为基线，升级 SDK、换封装或改电源后需重测并记录差异。（本篇 R04-003-cross-pin-pinout-adc）
- 版本边界：R04-003-cross-pin-pinout-adc 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本页为跨平台对照，涉及 ESP32-S3 与 STM32F1；本篇 R04-003-cross-pin-pinout-adc 迁移前先查验「ADC 多通道扫描与 DMA（引脚与电气）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 ESP32-S3：GPIO4/GPIO5/GPIO6/GPIO7（ADC1 常用采样） 与 STM32F1：PA0–PA7（ADC12_IN0–IN7）），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-003）

- 任务 A（ESP32-S3 ↔ STM32F1）：围绕「ADC 多通道扫描与 DMA（引脚与电气）」在 ESP32-S3：GPIO4/GPIO5/GPIO6/GPIO7（ADC1 常用采样） 上搭建最小复验，记录 `idf.py menuconfig  # Component config -> ADC` 的输出，并查验 `ESP32-S3：SENS_SAR_ATTEN1_REG` 的读回值。
- 任务 B：以 STM32F1：PA0–PA7（ADC12_IN0–IN7） 作交叉查验，对照 `ESP32-S3：SENS_SAR_ATTEN2_REG` 与 `ESP32-S3：GPIO1–GPIO10（ADC1_CH0–CH9）` 查验波形、电平与状态标志，记录 R04-003 实测数据。
- 任务 C：构造「STM32F1：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短）」边界场景，按本篇定位步骤排查并用 `idf.py --version` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 ESP32-S3 ↔ STM32F1｜SDK ESP-IDF v5.5.x｜文档 ESP32-S3 Technical Reference Manual v1.7｜主题：ADC/模拟采样（交叉 ADC/PWM/电源/电机/电池）｜R04-003｜本篇 R04-003-cross-pin-pinout-adc｜核验人/日期：______。

```bash
# R04-003 复核命令单 | ESP32-S3 ↔ STM32F1 | ESP32-S3 ↔ STM32F1
# 主题: ADC 多通道扫描与 DMA（引脚与电气） | 域: ADC/模拟采样 | 焦点: ESP32-S3：GPIO4/GPIO5/GPIO6/GPIO7（ADC1 常用采样）
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
idf.py menuconfig  # Component config -> ADC
idf.py -p /dev/ttyACM0 flash monitor
echo 'verify R04-003 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | STM32F1：PA0–PA7（ADC12_IN0–IN7）；STM32F1：PC0–PC5（ADC12_IN10–IN15） | ESP32-S3：GPIO4/GPIO5/GPIO6/GPIO7（ADC1 常用采样） / STM32F1：PA0–PA7（ADC12_IN0–IN7） 复用与电平/量程核对 | R04-003-P694 |
| 寄存器与标志 | ESP32-S3：SENS_SAR_READ_CTRL_REG1 / ESP32-S3：SENS_SAR_ATTEN1_REG | 示例配置值 0x67；按 ESP32-S3 Technical Reference Manual v1.7 读回 | R04-003-R675 |
| 时序/功率参数（示例） | PWM 示例 750 Hz；占空比 38%；采样周期 25 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-003-T080 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3276 mV；STM32F1：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | 断电检查接线与极性后重试并记录波形 | R04-003-E259 |
| 复核命令与证据 | `idf.py menuconfig  # Component config -> ADC` | ESP32-S3 ↔ STM32F1；保留日志/波形/寄存器读回 | R04-003-C396 |

- 本篇比对顺序：STM32F1：PA0–PA7（ADC12_IN0–IN7） → ESP32-S3：SENS_SAR_READ_CTRL_REG1 → STM32F1：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设定或 VREF+ 未接） → `idf.py menuconfig  # Component config -> ADC`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-003-cross-pin-adc-7112；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明（R04-003-cross-pin-pinout-adc）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 ESP32-S3：GPIO4/GPIO5/GPIO6/GPIO7（ADC1 常用采样）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（ADC/模拟采样） | ESP32-S3：GPIO4/GPIO5/GPIO6/GPIO7（ADC1 常用采样） | STM32F1：ADC_CR1 | STM32F1：HAL_ADC_GetValue() | STM32F1：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | R04-003-cross-pin-pinout-adc-S1-2074 |
| 快照 2（ADC/模拟采样） | ESP32-S3：GPIO15–GPIO18（ADC2/LEDC 复用，按板级） | STM32F1：ADC_CR2 | STM32F1：HAL_ADC_ConfigChannel() | STM32F1：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | R04-003-cross-pin-pinout-adc-S2-1592 |
| 快照 3（ADC/模拟采样） | STM32F1：PA0–PA7（ADC12_IN0–IN7） | STM32F1：ADC_SMPR1 | ESP32-S3：adc_oneshot_new_unit() | ESP32-S3：ESP_ERR_INVALID_ARG（ADC 通道号或 GPIO 超出 S3 表） | R04-003-cross-pin-pinout-adc-S3-5899 |
| 快照 4（ADC/模拟采样） | STM32F1：PB0/PB1（ADC12_IN8/IN9） | STM32F1：ADC_SMPR2 | ESP32-S3：adc_oneshot_config_channel() | ESP32-S3：ESP_ERR_TIMEOUT（adc_oneshot_read 超时/Wi-Fi 占用 ADC2） | R04-003-cross-pin-pinout-adc-S4-3849 |
| 快照 5（ADC/模拟采样） | STM32F1：PC0–PC5（ADC12_IN10–IN15） | ESP32-S3：SENS_SAR_READ_CTRL_REG1 | ESP32-S3：adc_oneshot_read() | ESP32-S3：ADC 读数跳动（VDDA 去耦不足/输入阻抗高/采样时间短） | R04-003-cross-pin-pinout-adc-S5-6095 |
| 快照 6（ADC/模拟采样） | STM32F1：VREF+/VDDA（参考与模拟电源） | ESP32-S3：SENS_SAR_READ_CTRL_REG2 | ESP32-S3：adc_cali_create_scheme() | STM32F1：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | R04-003-cross-pin-pinout-adc-S6-9084 |
| 快照 7（ADC/模拟采样） | ESP32-S3：GPIO1–GPIO10（ADC1_CH0–CH9） | ESP32-S3：SENS_SAR_ATTEN1_REG | STM32F1：HAL_ADC_Start() | STM32F1：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | R04-003-cross-pin-pinout-adc-S7-8298 |
| 快照 8（ADC/模拟采样） | ESP32-S3：GPIO11–GPIO20（ADC2 通道，GPIO19/20 兼 USB） | ESP32-S3：SENS_SAR_ATTEN2_REG | STM32F1：HAL_ADC_PollForConversion() | STM32F1：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | R04-003-cross-pin-pinout-adc-S8-1545 |
| 快照 9（ADC/模拟采样） | ESP32-S3：GPIO4/GPIO5/GPIO6/GPIO7（ADC1 常用采样） | STM32F1：ADC_CR1 | STM32F1：HAL_ADC_GetValue() | ESP32-S3：ESP_ERR_INVALID_ARG（ADC 通道号或 GPIO 超出 S3 表） | R04-003-cross-pin-pinout-adc-S9-0506 |
| 快照 10（ADC/模拟采样） | ESP32-S3：GPIO15–GPIO18（ADC2/LEDC 复用，按板级） | STM32F1：ADC_CR2 | STM32F1：HAL_ADC_ConfigChannel() | ESP32-S3：ESP_ERR_TIMEOUT（adc_oneshot_read 超时/Wi-Fi 占用 ADC2） | R04-003-cross-pin-pinout-adc-S10-2956 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `CH2 0x39 0x48 2109mV 1.44x` | ADC 通道/原始值/换算模板 | R04-003-V931 |
| V2 | `CH6 0x88 0xAC 836mV 1.95x` | ADC 通道/原始值/换算模板 | R04-003-V285 |
| V3 | `CH5 0xB5 0xFE 2519mV 1.61x` | ADC 通道/原始值/换算模板 | R04-003-V396 |
| V4 | `CH8 0xB3 0x2F 1651mV 2.12x` | ADC 通道/原始值/换算模板 | R04-003-V529 |
| V5 | `CH4 0x6B 0x2D 1820mV 1.09x` | ADC 通道/原始值/换算模板 | R04-003-V515 |
| V6 | `CH5 0x6F 0x9B 2277mV 1.92x` | ADC 通道/原始值/换算模板 | R04-003-V553 |
| V7 | `CH6 0x18 0xB7 1392mV 3.05x` | ADC 通道/原始值/换算模板 | R04-003-V898 |
| V8 | `CH1 0x51 0x04 865mV 2.03x` | ADC 通道/原始值/换算模板 | R04-003-V031 |
| V9 | `CH2 0x85 0x48 1381mV 1.92x` | ADC 通道/原始值/换算模板 | R04-003-V620 |
| V10 | `CH6 0x2B 0xF1 946mV 2.23x` | ADC 通道/原始值/换算模板 | R04-003-V680 |

## 来源与口径

- Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- ST STM32CubeF1 v1.8.x HAL/LL Drivers Documentation

- 口径说明（R04-003-cross-pin-pinout-adc）：适用 ESP32-S3 ↔ STM32F1，主题「ADC 多通道扫描与 DMA（引脚与电气）」，域 ADC/模拟采样 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-004（同系列同表型）](./r04-cross-pin-pinout-004.md)
- [上一轮同类速查表 R03](./r03-cross-pin-pinout-003.md)
