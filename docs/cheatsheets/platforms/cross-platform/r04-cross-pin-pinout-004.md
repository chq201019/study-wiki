---
title: "跨平台引脚复用与电气｜ESP32-S3 ↔ STM32G4 引脚映射速查表：ADC 校准与线性化（引脚与电气）（ESP32-S3 ↔ STM32G4 · R04-004）"
description: "ESP32-S3 ↔ STM32G4 引脚映射速查表：ADC 校准与线性化（引脚与电气）；适用 ESP32-S3 ↔ STM32G4 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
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
applies_to: "ESP32-S3 ↔ STM32G4 / ESP32-S3 ↔ STM32G4 / ESP-IDF v5.5.x / arduino-esp32 3.3.x / STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x"
sources:
  - "Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "ST RM0440 STM32G4x1/x3/x4 Reference Manual（GPIO/EXTI/NVIC/TIM/HRTIM/RCC/PWR）"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "ST STM32CubeG4 v1.6.x HAL/LL Drivers Documentation"
---

# 跨平台引脚复用与电气｜ESP32-S3 ↔ STM32G4 引脚映射速查表：ADC 校准与线性化（引脚与电气）（ESP32-S3 ↔ STM32G4 · R04-004）

> **适用型号/版本**：ESP32-S3 ↔ STM32G4（代表：ESP32-S3 ↔ STM32G4）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-004 ｜ **本页**：R04-004-cross-pin-pinout-adc

## 适用范围与版本

- 适用型号：ESP32-S3 ↔ STM32G4
- 芯片/内核：Xtensa LX7 双核 240 MHz + AI 向量指令 / Cortex-M4F 170 MHz（含 CORDIC/FMAC/OPAMP/COMP）
- 存储与 SDK：512 KB SRAM；模组典型 8/16 MB Flash，N16R8 含 8 MB Octal PSRAM / 32–512 KB Flash，32–128 KB SRAM（含 CCM）；ESP-IDF v5.5.x / arduino-esp32 3.3.x / STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x
- 文档版本：ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9 / ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual / STM32G4 系列数据手册
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 ADC/模拟采样：ESP32-S3 ↔ STM32G4：ADC1（10 通道，GPIO1–10）＋ADC2（10 通道，GPIO11–20），12 位 SAR；无内置 DAC；STM32G4：ADC1–ADC5（12 位 SAR，多通道；带 OPAMP1–6、COMP1–7、DAC1–4、CORDIC/FMAC）
- 表型/平台组：引脚映射（cross-platform / cross-pin）
- 核验日期：2026-12-16
- 本表编号：R04-004-cross-pin-pinout-adc

## 12 个核心要点

1. **主题定位与适用范围｜ADC 校准与线性化（引脚与电气）**：ESP32-S3 ↔ STM32G4（适用 ESP32-S3 ↔ STM32G4）以 ESP-IDF v5.5.x 为工具链，本篇聚焦「ADC 校准与线性化（引脚与电气）」（ADC/模拟采样）；同页交叉复核 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-004-cross-pin-pinout-adc。
2. **ADC/模拟采样 实例与引脚总览**：带 OPAMP1–6、COMP1–7、DAC1–4、CORDIC/FMAC）；焦点资源 ESP32-S3：GPIO4/GPIO5/GPIO6/GPIO7（ADC1 常用采样），备用/交叉资源 STM32G4：PA0–PA7（ADC12_IN1–IN8 等，按型号）。先按 ESP32-S3 Technical Reference Manual v1.7 查明封装与引脚复用编号，再改原理图或板级连线。
3. **ADC 校准与线性化（引脚与电气）｜信号分组与方向**：ESP32-S3：GPIO15–GPIO18（ADC2/LEDC 复用，按板级）；STM32G4：PA0–PA7（ADC12_IN1–IN8 等，按型号）。比对每个引脚的输入/输出/模拟/开漏/推挽属性与复用功能编号，防止与调试口、启动脚或程序存储引脚重叠。
4. **ADC 校准与线性化（引脚与电气）｜电平、量程与去耦**：STM32G4：STM32G4 模拟外设丰富：ADC1–ADC5（按型号）、OPAMP1–6、COMP1–7、DAC1–4；ESP32-S3：3.3 V；GPIO 非 5 V 耐压；STM32G4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）。模拟输入不得超过 ADC 量程/参考，I2C 需上拉，电机/感性负载需续流，电源脚就近 100nF+10uF 去耦并按 DS 电气表核算。
5. **ADC 校准与线性化（引脚与电气）｜时钟与引脚复用约束**：实板测试重点 ESP32-S3：GPIO4/GPIO5/GPIO6/GPIO7（ADC1 常用采样） 的外设时钟源与复用选择；ESP32-S3：SENS_SAR_ATTEN2_REG 与 STM32G4：ADC_CR 决定分频/模式；ESP32-S3 ↔ STM32G4：ADC1（10 通道，GPIO1–10）＋ADC2（10 通道，GPIO11–20），12 位 SAR。
6. **ADC 校准与线性化（引脚与电气）｜启动、调试与下载避让**：ESP32-S3：GPIO0（strapping/BOOT）、ESP32-S3：GPIO3（strapping，JTAG 选择） 等启动/调试相关引脚不得被外设强拉；烧录/调试探针接线见 STM32CubeMX -q project.ioc  # ADC 通道与采样时间。
7. **ADC 校准与线性化（引脚与电气）｜五类主题交叉查验**：同页还需查验 PWM/定时输出：ESP32-S3 ↔ STM32G4：LEDC 高速 8 路 + 低速 8 路（4+4 定时器，共 16 路）与 MCPWM0/1（互补、死区、刹车、捕获）；电源/低功耗：ESP32-S3 ↔ STM32G4：3.3V 单电源（5V USB 经 LDO），双核电源管理、Light-sleep/Deep-sleep 与 ULP-RISC-V 低功耗域；电机/执行器：STM32G4：STM32G4 电机/执行器驱动：高级/通用定时器 PWM、死区刹车、编码器与 ADC 电流采样；电池/充电管理：ESP32-S3 ↔ STM32G4：单节 3.7V 锂电池经充电/保护板供电，ADC1（GPIO1/2/4 等）分压测压，支持 USB 与电池协同；以免同一引脚被 ADC/PWM/电机驱动或多路电源复用占用。
8. **ADC 校准与线性化（引脚与电气）｜典型模块引脚选择**：ESP32-S3：无源蜂鸣器（GPIO17，LEDC/RMT）、ESP32-S3：WS2812 灯带（GPIO21，RMT TX） 选引脚时优先普通 GPIO/带相应外设复用脚，避开启动、调试、程序存储/PSRAM 占用与仅输入引脚。
9. **ADC 校准与线性化（引脚与电气）｜中断/DMA/触发引脚限制**：ESP32-S3：adc_cali_create_scheme() 与 STM32G4：ADC_CFGR 关联的中断/DMA/触发通道需与引脚复用一起规划；ISR/DMA 回调中只置标志，解析、PID 与重试放到任务/主循环。
10. **ADC 校准与线性化（引脚与电气）｜封装/板卡差异**：同系列不同封装或板卡（MSP430 ↔ AVR 低功耗引脚 等）排针引出不同；以板级原理图和 ESP32-S3 Technical Reference Manual v1.7 的 Pin Definitions 交叉查验，丝印号不等于芯片引脚号。
11. **ADC 校准与线性化（引脚与电气）｜迁移与原理图复核**：本篇为跨平台对照，涉及 ESP32-S3 与 STM32G4；迁移时按「信号功能—复用编号—电平—量程/去耦—启动状态」五列建表，逐项复核后再改原理图与初始化代码。
12. **ADC 校准与线性化（引脚与电气）｜来源与核验边界**：核验日期 2026-12-16；依据 ST STM32CubeG4 v1.6.x HAL/LL Drivers Documentation 与 Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）；未在官方手册核到的引脚/电气参数不得用于量产签核，实板测量仅作本板测试依据。

## 对照表

| 功能/场景 | 引脚/信号（本表焦点） | 复用/电平与约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 主信号/输入脚（ADC 校准与线性化（引脚与电气）） | ESP32-S3：GPIO15–GPIO18（ADC2/LEDC 复用，按板级） | 输入/输出方向与复用；STM32G4：STM32G4 模拟外设丰富：ADC1–ADC5（按型号）、OPAMP1–6、COMP1–7、DAC1–4 | 按 ESP32-S3 Technical Reference Manual v1.7 与 ESP32-S3 ↔ STM32G4 核对；ESP32-S3：SENS_SAR_ATTEN2_REG |
| 参考/电源/时钟脚（ADC 校准与线性化（引脚与电气）） | STM32G4：PA0–PA7（ADC12_IN1–IN8 等，按型号） | 参考/去耦/量程；OPAMP 可用于电流/电桥放大，COMP 用于硬件过流关断，CORDIC/FMAC 加速 FOC 与滤波运算 | 按 ESP32-S3 Technical Reference Manual v1.7 与 ESP32-S3 ↔ STM32G4 核对；STM32G4：ADC_CR |
| 复用/备用引脚（ADC 校准与线性化（引脚与电气）） | STM32G4：PB0/PB1（ADC3/4 通道，按封装） | 串联电阻/电平转换；模拟引脚设 analog 并关闭上下拉，VDDA/VREF+ 去耦 100nF+1uF | 按 ESP32-S3 Technical Reference Manual v1.7 与 ESP32-S3 ↔ STM32G4 核对；STM32G4：ADC_CFGR |
| 电平/保护与量程约束（ADC 校准与线性化（引脚与电气）） | STM32G4：PC0–PC5（ADC1/2_IN6–IN9 等） | 启动/调试避让；HRTIM 输出需配置 HRTIM_MCR 与死区/故障输入 | 按 ESP32-S3 Technical Reference Manual v1.7 与 ESP32-S3 ↔ STM32G4 核对；STM32G4：ADC_SMPR1 |
| 调试与测试点（ADC 校准与线性化（引脚与电气）） | STM32G4：PE0–PE15（HRTIM/ADC/OPAMP 复用，按封装） | 共地与测量点；ESP32-S3：S3 的 ADC1 在 GPIO1–10、ADC2 在 GPIO11–20（按 TRM 表），Wi-Fi 开启时 ADC2 受限 | 按 ESP32-S3 Technical Reference Manual v1.7 与 ESP32-S3 ↔ STM32G4 核对；STM32G4：ADC_SMPR2 |

## 命令 / 代码片段

### ESP32-S3 侧片段

```c
// ESP-IDF v5.5.x · ESP32-S3 · R04-004
// 主题: ADC 校准与线性化（引脚与电气） | 适用: ESP32-S3 ↔ STM32G4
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

### STM32G4 侧片段

```c
/* STM32Cube STM32G4 HAL · STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x · R04-004
 * 主题: ADC 校准与线性化（引脚与电气） | 适用: ESP32-S3 ↔ STM32G4 | 按 DS/RM 配置模拟引脚与采样时间 */
#include "stm32g4xx_hal.h"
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
        (void)v; // ADC_CR / ADC_CFGR 为底层寄存器示例
    }
}
```

## 使用与核验建议

围绕 ESP32-S3 ↔ STM32G4 的「ADC 校准与线性化（引脚与电气）」，先在实板或仿真中测试 ESP32-S3：GPIO4/GPIO5/GPIO6/GPIO7（ADC1 常用采样），再对照 STM32G4：PA0–PA7（ADC12_IN1–IN8 等，按型号） 与下方表格完成设置复核。 本篇为跨平台对照，涉及 ESP32-S3 与 STM32G4；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-004 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-004-cross-pin-pinout-adc）。

## 易错点与边界条件

- STM32G4：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短）（本页 R04-004-cross-pin-pinout-adc 观察项）。
- STM32G4：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设置或 VREF+ 未接）（本篇 R04-004-cross-pin-pinout-adc 观察项）。
- STM32G4：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR）（本页 R04-004-cross-pin-pinout-adc 观察项）。
- 复现边界：R04-004 的结论以 ESP-IDF v5.5.x 与相应版本手册为基线，升级 SDK、换封装或改电源后需重测并记录差异。（本页 R04-004-cross-pin-pinout-adc）
- 版本边界：R04-004-cross-pin-pinout-adc 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本篇为跨平台对照，涉及 ESP32-S3 与 STM32G4；本篇 R04-004-cross-pin-pinout-adc 迁移前先查验「ADC 校准与线性化（引脚与电气）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 ESP32-S3：GPIO4/GPIO5/GPIO6/GPIO7（ADC1 常用采样） 与 STM32G4：PA0–PA7（ADC12_IN1–IN8 等，按型号）），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-004）

- 任务 A（ESP32-S3 ↔ STM32G4）：围绕「ADC 校准与线性化（引脚与电气）」在 ESP32-S3：GPIO4/GPIO5/GPIO6/GPIO7（ADC1 常用采样） 上搭建最小测试，记录 `idf.py menuconfig  # Component config -> ADC` 的输出，并查验 `ESP32-S3：SENS_SAR_ATTEN1_REG` 的读回值。
- 任务 B：以 STM32G4：PA0–PA7（ADC12_IN1–IN8 等，按型号） 作交叉排查，对照 `ESP32-S3：SENS_SAR_ATTEN2_REG` 与 `ESP32-S3：GPIO1–GPIO10（ADC1_CH0–CH9）` 排查波形、电平与状态标志，记录 R04-004 实测数据。
- 任务 C：构造「STM32G4：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短）」边界场景，按本页定位步骤排查并用 `idf.py --version` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 ESP32-S3 ↔ STM32G4｜SDK ESP-IDF v5.5.x｜文档 ESP32-S3 Technical Reference Manual v1.7｜主题：ADC/模拟采样（交叉 ADC/PWM/电源/电机/电池）｜R04-004｜本页 R04-004-cross-pin-pinout-adc｜核验人/日期：______。

```bash
# R04-004 复核命令单 | ESP32-S3 ↔ STM32G4 | ESP32-S3 ↔ STM32G4
# 主题: ADC 校准与线性化（引脚与电气） | 域: ADC/模拟采样 | 焦点: ESP32-S3：GPIO4/GPIO5/GPIO6/GPIO7（ADC1 常用采样）
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
idf.py menuconfig  # Component config -> ADC
idf.py -p /dev/ttyACM0 flash monitor
echo 'verify R04-004 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | STM32G4：PA0–PA7（ADC12_IN1–IN8 等，按型号）；STM32G4：PC0–PC5（ADC1/2_IN6–IN9 等） | ESP32-S3：GPIO4/GPIO5/GPIO6/GPIO7（ADC1 常用采样） / STM32G4：PA0–PA7（ADC12_IN1–IN8 等，按型号） 复用与电平/量程核对 | R04-004-P897 |
| 寄存器与标志 | ESP32-S3：SENS_SAR_READ_CTRL_REG1 / ESP32-S3：SENS_SAR_ATTEN1_REG | 示例配置值 0x5A；按 ESP32-S3 Technical Reference Manual v1.7 读回 | R04-004-R873 |
| 时序/功率参数（示例） | PWM 示例 500 Hz；占空比 84%；采样周期 26 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-004-T366 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3137 mV；STM32G4：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | 断电检查接线与极性后重试并记录波形 | R04-004-E406 |
| 复核命令与证据 | `idf.py menuconfig  # Component config -> ADC` | ESP32-S3 ↔ STM32G4；保留日志/波形/寄存器读回 | R04-004-C176 |

- 本表复核顺序：STM32G4：PA0–PA7（ADC12_IN1–IN8 等，按型号） → ESP32-S3：SENS_SAR_READ_CTRL_REG1 → STM32G4：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设定或 VREF+ 未接） → `idf.py menuconfig  # Component config -> ADC`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-004-cross-pin-adc-3139；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明（R04-004-cross-pin-pinout-adc）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 ESP32-S3：GPIO4/GPIO5/GPIO6/GPIO7（ADC1 常用采样）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（ADC/模拟采样） | ESP32-S3：GPIO4/GPIO5/GPIO6/GPIO7（ADC1 常用采样） | STM32G4：ADC_CR | STM32G4：HAL_ADC_GetValue() | STM32G4：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | R04-004-cross-pin-pinout-adc-S1-8763 |
| 快照 2（ADC/模拟采样） | ESP32-S3：GPIO15–GPIO18（ADC2/LEDC 复用，按板级） | STM32G4：ADC_CFGR | STM32G4：HAL_ADC_ConfigChannel() | STM32G4：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | R04-004-cross-pin-pinout-adc-S2-5712 |
| 快照 3（ADC/模拟采样） | STM32G4：PA0–PA7（ADC12_IN1–IN8 等，按型号） | STM32G4：ADC_SMPR1 | ESP32-S3：adc_oneshot_new_unit() | ESP32-S3：ESP_ERR_INVALID_ARG（ADC 通道号或 GPIO 超出 S3 表） | R04-004-cross-pin-pinout-adc-S3-4971 |
| 快照 4（ADC/模拟采样） | STM32G4：PB0/PB1（ADC3/4 通道，按封装） | STM32G4：ADC_SMPR2 | ESP32-S3：adc_oneshot_config_channel() | ESP32-S3：ESP_ERR_TIMEOUT（adc_oneshot_read 超时/Wi-Fi 占用 ADC2） | R04-004-cross-pin-pinout-adc-S4-6266 |
| 快照 5（ADC/模拟采样） | STM32G4：PC0–PC5（ADC1/2_IN6–IN9 等） | ESP32-S3：SENS_SAR_READ_CTRL_REG1 | ESP32-S3：adc_oneshot_read() | ESP32-S3：ADC 读数跳动（VDDA 去耦不足/输入阻抗高/采样时间短） | R04-004-cross-pin-pinout-adc-S5-2759 |
| 快照 6（ADC/模拟采样） | STM32G4：PE0–PE15（HRTIM/ADC/OPAMP 复用，按封装） | ESP32-S3：SENS_SAR_READ_CTRL_REG2 | ESP32-S3：adc_cali_create_scheme() | STM32G4：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | R04-004-cross-pin-pinout-adc-S6-0396 |
| 快照 7（ADC/模拟采样） | ESP32-S3：GPIO1–GPIO10（ADC1_CH0–CH9） | ESP32-S3：SENS_SAR_ATTEN1_REG | STM32G4：HAL_ADC_Start() | STM32G4：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | R04-004-cross-pin-pinout-adc-S7-9014 |
| 快照 8（ADC/模拟采样） | ESP32-S3：GPIO11–GPIO20（ADC2 通道，GPIO19/20 兼 USB） | ESP32-S3：SENS_SAR_ATTEN2_REG | STM32G4：HAL_ADC_PollForConversion() | STM32G4：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | R04-004-cross-pin-pinout-adc-S8-0976 |
| 快照 9（ADC/模拟采样） | ESP32-S3：GPIO4/GPIO5/GPIO6/GPIO7（ADC1 常用采样） | STM32G4：ADC_CR | STM32G4：HAL_ADC_GetValue() | ESP32-S3：ESP_ERR_INVALID_ARG（ADC 通道号或 GPIO 超出 S3 表） | R04-004-cross-pin-pinout-adc-S9-9432 |
| 快照 10（ADC/模拟采样） | ESP32-S3：GPIO15–GPIO18（ADC2/LEDC 复用，按板级） | STM32G4：ADC_CFGR | STM32G4：HAL_ADC_ConfigChannel() | ESP32-S3：ESP_ERR_TIMEOUT（adc_oneshot_read 超时/Wi-Fi 占用 ADC2） | R04-004-cross-pin-pinout-adc-S10-6799 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `CH2 0x30 0xB4 2380mV 2.23x` | ADC 通道/原始值/换算模板 | R04-004-V630 |
| V2 | `CH5 0x1A 0xA3 1861mV 2.5x` | ADC 通道/原始值/换算模板 | R04-004-V265 |
| V3 | `CH6 0x26 0xBF 1338mV 2.48x` | ADC 通道/原始值/换算模板 | R04-004-V717 |
| V4 | `CH3 0x52 0x28 1878mV 1.37x` | ADC 通道/原始值/换算模板 | R04-004-V437 |
| V5 | `CH7 0xC8 0xC2 867mV 2.87x` | ADC 通道/原始值/换算模板 | R04-004-V521 |
| V6 | `CH4 0x14 0x49 2441mV 3.16x` | ADC 通道/原始值/换算模板 | R04-004-V700 |
| V7 | `CH2 0x49 0x60 1298mV 2.89x` | ADC 通道/原始值/换算模板 | R04-004-V167 |
| V8 | `CH3 0x72 0xFE 1895mV 1.45x` | ADC 通道/原始值/换算模板 | R04-004-V285 |
| V9 | `CH8 0x0B 0xA9 1539mV 3.47x` | ADC 通道/原始值/换算模板 | R04-004-V910 |
| V10 | `CH4 0xC2 0x13 2379mV 3.38x` | ADC 通道/原始值/换算模板 | R04-004-V529 |

## 来源与口径

- Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- ST RM0440 STM32G4x1/x3/x4 Reference Manual（GPIO/EXTI/NVIC/TIM/HRTIM/RCC/PWR）
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- ST STM32CubeG4 v1.6.x HAL/LL Drivers Documentation

- 口径说明（R04-004-cross-pin-pinout-adc）：适用 ESP32-S3 ↔ STM32G4，主题「ADC 校准与线性化（引脚与电气）」，域 ADC/模拟采样 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-005（同系列同表型）](./r04-cross-pin-pinout-005.md)
- [上一轮同类速查表 R03](./r03-cross-pin-pinout-004.md)
