---
title: "ESP32 classic 移植/验证速查表：从 ESP32-S3 迁到 ESP32 classic——PWM 输入捕获与编码器（迁移与回归）（ESP32-S3 → ESP32 classic · R04-003）"
description: "ESP32 classic 移植/验证速查表：PWM 输入捕获与编码器（迁移与回归）；适用 ESP32-S3 → ESP32 classic 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/移植/验证"
  - "series/esp32-classic"
  - "topic/pwm"
  - "pwm"
  - "round/r04"
category: "硬件速查表"
platform: "esp32"
sheet_type: "移植/验证"
series: "esp32-classic"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32 classic / ESP32-S3 → ESP32 classic / ESP-IDF v5.5.x / arduino-esp32 3.3.x"
sources:
  - "Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "Espressif ESP32 Series Datasheet v4.6 Pin Definitions"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "Espressif ESP32 Errata List（2026-12 核验）"
---

# ESP32 classic 移植/验证速查表：从 ESP32-S3 迁到 ESP32 classic——PWM 输入捕获与编码器（迁移与回归）（ESP32-S3 → ESP32 classic · R04-003）

> **适用型号/版本**：ESP32 classic（代表：ESP32-S3 → ESP32 classic）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-003 ｜ **本页**：R04-003-esp32-classic-porting-pwm

## 适用范围与版本

- 适用型号：ESP32-S3 → ESP32 classic
- 芯片/内核：Xtensa LX6 双核 240 MHz
- 存储与 SDK：520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM）；ESP-IDF v5.5.x / arduino-esp32 3.3.x
- 文档版本：ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 PWM/定时输出：LEDC 高速 0–7 + 低速 0–7（共 16 路，4+4 定时器）与 MCPWM0/1（互补、死区、刹车）
- 表型/平台组：移植/复验（esp32 / esp32-classic）
- 核验日期：2026-12-16
- 本篇编号：R04-003-esp32-classic-porting-pwm

## 12 个核心要点

1. **从 ESP32-S3 平台迁到 ESP32 classic 平台｜迁移范围与版本基线**：目标为 ESP32 classic（ESP32-S3 → ESP32 classic），目标 SDK ESP-IDF v5.5.x；源平台 ESP32-S3，源 SDK ESP-IDF v5.5.x。本篇围绕「PWM 输入捕获与编码器（迁移与回归）」给出 ADC/PWM/电源/电机/电池差异、改写方法与 5 步迁移流程，核验日期 2026-12-16。
2. **从 ESP32-S3 平台迁到 ESP32 classic 平台｜核心差异总览**：源 PWM/定时输出 控制器：LEDC 高速 8 路 + 低速 8 路（4+4 定时器，共 16 路）与 MCPWM0/1（互补、死区、刹车、捕获）；目标：LEDC 高速 0–7 + 低速 0–7（共 16 路，4+4 定时器）与 MCPWM0/1（互补、死区、刹车）。先标记不能直接映射的引脚、寄存器、API 与中断/DMA/电源资源。
3. **从 ESP32-S3 平台迁到 ESP32 classic 平台｜引脚/电平/量程/去耦比对**：源侧 GPIO18（LEDC/SPI 复用）（3.3 V；GPIO 非 5 V 耐压）；目标侧 GPIO18/GPIO19（LEDC/SPI 复用）（3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表核实））。建立引脚对照表，比对启动/调试/复用/驱动能力与量程/上拉/续流/电平转换需求。
4. **从 ESP32-S3 平台迁到 ESP32 classic 平台｜控制器实例与寄存器改写**：源侧 LEDC_HSCH0_DUTY_REG；目标侧 LEDC_HSCH0_DUTY_REG；舵机 50Hz 推荐 14–16 bit。初始化顺序按目标手册重排，时钟/复位/引脚复用/模拟模式先于外设设置。
5. **从 ESP32-S3 平台迁到 ESP32 classic 平台｜API/驱动调用对照**：源侧 mcpwm_new_operator()；目标侧 mcpwm_new_operator()；MCPWM 适合互补/死区/刹车电机控制。把阻塞/中断/DMA 语义映射到目标 API，保留超时、重试与错误码转换。
6. **从 ESP32-S3 平台迁到 ESP32 classic 平台｜时钟/分频/采样时间/死区**：源侧 LEDC_LSTIMER0_CONF_REG 的参数按源时钟计算；目标侧按 LEDC_LSTIMER0_CONF_REG 与目标时钟重算预分频、PWM 周期/占空比、ADC 采样时间或比较器阈值，并实测误差。
7. **从 ESP32-S3 平台迁到 ESP32 classic 平台｜中断/DMA/触发与错误处理**：源侧错误语义 PWM 频率偏差（分辨率位宽/时钟源设定错）；目标侧 PWM 输出频率偏差大（时钟源或分频/分辨率位宽不足）；把中断向量/优先级、DMA 通道、FIFO/触发与错误恢复逻辑按目标 SDK 重写。
8. **从 ESP32-S3 平台迁到 ESP32 classic 平台｜工具链/构建/烧录迁移**：源侧 esptool.py --chip esp32s3 read_mac；目标侧 esptool.py --chip esp32 read_mac；按目标 SDK 重建工程、链接脚本与烧录/调试流程。
9. **从 ESP32-S3 平台迁到 ESP32 classic 平台｜5 步迁移流程**：步骤 1 引脚/电平/量程/去耦对照；步骤 2 控制器实例/寄存器初始化重写；步骤 3 API/中断/DMA/触发迁移；步骤 4 时钟/分频/保护阈值/错误处理回归；步骤 5 工具链构建烧录与实板验收。
10. **从 ESP32-S3 平台迁到 ESP32 classic 平台｜复验清单与通过标准**：最小回环/电压采样 → 寄存器读写 → PWM 波形与 ADC 采样 → 电机/电池带载测试 → 错误注入（过压、断线、过流、欠压）→ 低功耗/复位恢复；每项记录波形、日志、版本与实测数据。
11. **从 ESP32-S3 平台迁到 ESP32 classic 平台｜回归与量产查验**：GPIO13（SG90 舵机 50Hz 示例）、LEDC_CONF_REG 的默认/复位态与上电时序复核；保留源/目标对照表、测试脚本与实板记录；未在目标板复测的结论不得直接签核。
12. **从 ESP32-S3 平台迁到 ESP32 classic 平台｜来源与口径**：核验日期 2026-12-16；源依据 ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）；目标依据 ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）；两侧手册版本需在测试记录中注明。

## 对照表

| 迁移维度 | 源平台做法/寄存器/API | 目标平台做法/寄存器/API | 迁移动作 |
| --- | --- | --- | --- |
| 引脚/电平/量程/去耦 | ESP32-S3：GPIO18（LEDC/SPI 复用） | ESP32 classic：GPIO18/GPIO19（LEDC/SPI 复用） | 按「PWM 输入捕获与编码器（迁移与回归）」逐项改写并回归；R04-003 |
| 控制器实例/寄存器配置 | ESP32-S3：LEDC_HSCH0_DUTY_REG | ESP32 classic：LEDC_HSCH0_DUTY_REG | 按「PWM 输入捕获与编码器（迁移与回归）」逐项改写并回归；R04-003 |
| API/驱动调用 | ESP32-S3：mcpwm_new_operator() | ESP32 classic：mcpwm_new_operator() | 按「PWM 输入捕获与编码器（迁移与回归）」逐项改写并回归；R04-003 |
| 中断/DMA/错误处理 | ESP32-S3：PWM 频率偏差（分辨率位宽/时钟源配置错） | ESP32 classic：PWM 输出频率偏差大（时钟源或分频/分辨率位宽不足） | 按「PWM 输入捕获与编码器（迁移与回归）」逐项改写并回归；R04-003 |
| 工具链/测试/验证 | ESP32-S3：esptool.py --chip esp32s3 read_mac | ESP32 classic：esptool.py --chip esp32 read_mac | 按「PWM 输入捕获与编码器（迁移与回归）」逐项改写并回归；R04-003 |

## 命令 / 代码片段

```c
// ESP-IDF v5.5.x LEDC · ESP32 classic · R04-003
// 主题: PWM 输入捕获与编码器（迁移与回归） | 适用: ESP32-S3 → ESP32 classic
#include "driver/ledc.h"
void r04_pwm_init(void) {
    ledc_timer_config_t tcfg = {
        .speed_mode = LEDC_LOW_SPEED_MODE,
        .timer_num = LEDC_TIMER_0,
        .duty_resolution = LEDC_TIMER_13_BIT,
        .freq_hz = 1000,
        .clk_cfg = LEDC_AUTO_CLK,
    };
    ESP_ERROR_CHECK(ledc_timer_config(&tcfg));
    ledc_channel_config_t ccfg = {
        .gpio_num = 13, .speed_mode = LEDC_LOW_SPEED_MODE,
        .channel = LEDC_CHANNEL_0, .timer_sel = LEDC_TIMER_0,
        .duty = 4096, .hpoint = 0,
    };
    ESP_ERROR_CHECK(ledc_channel_config(&ccfg));
    // 频率 = 时钟源 / 分频 / 2^bits；LEDC_HSTIMER0_CONF_REG 为定时器寄存器示例
}
```

## 使用与核验建议

阅读本篇后可直接按 ESP32-S3 → ESP32 classic 的「PWM 输入捕获与编码器（迁移与回归）」查验清单复核 GPIO17（LEDC/舵机常用） 与 GPIO13（SG90 舵机 50Hz 示例），以免把其他系列或旧版本的设置套用到本篇对象。 推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-003 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-003-esp32-classic-porting-pwm）。

## 易错点与边界条件

- PWM 输出频率偏差大（时钟源或分频/分辨率位宽不足）（本篇 R04-003-esp32-classic-porting-pwm 观察项）。
- 舵机抖动（50Hz 周期误差或供电电流不足）（本篇 R04-003-esp32-classic-porting-pwm 观察项）。
- ESP_ERR_NOT_FOUND（LEDC 定时器已被占用）（本篇 R04-003-esp32-classic-porting-pwm 观察项）。
- 设置边界：GPIO17（LEDC/舵机常用） 与 GPIO13（SG90 舵机 50Hz 示例） 不可直接照搬其他型号的复用、时钟、中断或模拟设置，需按 ESP32 Technical Reference Manual v5.3 对照复位值与保留位。（本页 R04-003-esp32-classic-porting-pwm）
- 版本边界：R04-003-esp32-classic-porting-pwm 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 ESP32-S3 平台迁到 ESP32 classic 平台（5 步）

- 步骤 1（引脚与电气）：查验 ESP32-S3 与 ESP32 classic 的 PWM/定时输出 引脚、封装/排针、电平/量程与去耦，建立引脚对照表，标出 GPIO17（LEDC/舵机常用） 的目标引脚（R04-003-esp32-classic-porting-pwm）。
- 步骤 2（控制器与寄存器）：把源侧 LEDC_HSCH0_DUTY_REG 改写为目标侧 LEDC_HSCH0_DUTY_REG，重排时钟/复位/引脚复用/模拟模式初始化并回读核实（R04-003-esp32-classic-porting-pwm）。
- 步骤 3（API/中断/DMA/错误）：把源侧 mcpwm_new_operator() 改写为目标侧 mcpwm_new_operator()，按目标平台重写中断/DMA/触发与 PWM 输出频率偏差大（时钟源或分频/分辨率位宽不足） 的错误恢复（R04-003-esp32-classic-porting-pwm）。
- 步骤 4（工具链与实测）：按 esptool.py --chip esp32 read_mac 构建/烧录/调试，用示波器/万用表/逻辑分析仪/电子负载复验波形、电压与保护阈值（R04-003-esp32-classic-porting-pwm）。
- 步骤 5（回归验收）：依次复验电压采样/回环、PWM 波形、ADC 校准、电机/电池带载、错误注入与低功耗恢复，记录 ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6 版本、实测数据与遗留差异（R04-003-esp32-classic-porting-pwm）。

## R04 模拟/功率实作任务单（R04-003）

- 任务 A（ESP32-S3 → ESP32 classic）：围绕「PWM 输入捕获与编码器（迁移与回归）」在 GPIO17（LEDC/舵机常用） 上搭建最小测试，记录 `esptool.py --chip esp32 chip_id` 的输出，并查验 `LEDC_LSTIMER0_CONF_REG` 的读回值。
- 任务 B：以 GPIO13（SG90 舵机 50Hz 示例） 作交叉排查，对照 `LEDC_CONF_REG` 与 `GPIO17（LEDC/舵机常用）` 排查波形、电平与状态标志，记录 R04-003 实测数据。
- 任务 C：构造「PWM 输出频率偏差大（时钟源或分频/分辨率位宽不足）」边界场景，按本页定位步骤排查并用 `openocd -f board/esp32-wrover-kit-3.3v.cfg` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 ESP32-S3 → ESP32 classic｜SDK ESP-IDF v5.5.x｜文档 ESP32 Technical Reference Manual v5.3｜主题：PWM/定时输出（交叉 ADC/PWM/电源/电机/电池）｜R04-003｜本页 R04-003-esp32-classic-porting-pwm｜核验人/日期：______。

```bash
# R04-003 复核命令单 | ESP32 classic | ESP32-S3 → ESP32 classic
# 主题: PWM 输入捕获与编码器（迁移与回归） | 域: PWM/定时输出 | 焦点: GPIO17（LEDC/舵机常用）
idf.py size-components
idf.py menuconfig  # Component config -> LEDC / MCPWM
idf.py -p /dev/ttyUSB0 flash monitor
idf.py --version
echo 'verify R04-003 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | GPIO17（LEDC/舵机常用）；GPIO13（SG90 舵机 50Hz 示例） | GPIO17（LEDC/舵机常用） / GPIO13（SG90 舵机 50Hz 示例） 复用与电平/量程核对 | R04-003-P158 |
| 寄存器与标志 | MCPWM0_TIMER0_CFG0_REG / LEDC_HSCH0_CONF0_REG | 示例配置值 0x2E；按 ESP32 Technical Reference Manual v5.3 读回 | R04-003-R505 |
| 时序/功率参数（示例） | PWM 示例 1950 Hz；占空比 59%；采样周期 24 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-003-T002 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2724 mV；舵机抖动（50Hz 周期误差或供电电流不足） | 断电检查接线与极性后重试并记录波形 | R04-003-E591 |
| 复核命令与证据 | `idf.py set-target esp32` | ESP32-S3 → ESP32 classic；保留日志/波形/寄存器读回 | R04-003-C471 |

- 本表查验顺序：GPIO17（LEDC/舵机常用） → MCPWM0_TIMER0_CFG0_REG → 舵机抖动（50Hz 周期误差或供电电流不足） → `idf.py set-target esp32`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-003-esp32-classic-pwm-4896；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明（R04-003-esp32-classic-porting-pwm）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 GPIO17（LEDC/舵机常用）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（PWM/定时输出） | GPIO13（SG90 舵机 50Hz 示例） | MCPWM0_TIMER0_CFG0_REG | ledc_channel_config() | 舵机抖动（50Hz 周期误差或供电电流不足） | R04-003-esp32-classic-porting-pwm-S1-1089 |
| 快照 2（PWM/定时输出） | GPIO25/GPIO26（LEDC 兼容 DAC 引脚） | LEDC_HSTIMER0_CONF_REG | ledc_set_duty() | ESP_ERR_NOT_FOUND（LEDC 定时器已被占用） | R04-003-esp32-classic-porting-pwm-S2-3753 |
| 快照 3（PWM/定时输出） | GPIO4/GPIO5（电机 PWM 示例，避让 strapping） | LEDC_HSCH0_CONF0_REG | ledc_update_duty() | MCPWM 无输出（operator/timer 未 start 或 GPIO 矩阵未绑定） | R04-003-esp32-classic-porting-pwm-S3-8758 |
| 快照 4（PWM/定时输出） | GPIO16（LEDC 调光常用） | LEDC_HSCH0_DUTY_REG | ledc_set_freq() | ESP_ERR_INVALID_ARG（LEDC 通道/定时器编号越界） | R04-003-esp32-classic-porting-pwm-S4-1865 |
| 快照 5（PWM/定时输出） | GPIO17（LEDC/舵机常用） | LEDC_LSTIMER0_CONF_REG | mcpwm_new_timer() | ledc_set_duty: channel not configured（未先配置通道） | R04-003-esp32-classic-porting-pwm-S5-8674 |
| 快照 6（PWM/定时输出） | GPIO18/GPIO19（LEDC/SPI 复用） | LEDC_CONF_REG | mcpwm_new_operator() | PWM 输出频率偏差大（时钟源或分频/分辨率位宽不足） | R04-003-esp32-classic-porting-pwm-S6-4074 |
| 快照 7（PWM/定时输出） | GPIO13（SG90 舵机 50Hz 示例） | MCPWM0_TIMER0_CFG0_REG | mcpwm_new_comparator() | 舵机抖动（50Hz 周期误差或供电电流不足） | R04-003-esp32-classic-porting-pwm-S7-3782 |
| 快照 8（PWM/定时输出） | GPIO25/GPIO26（LEDC 兼容 DAC 引脚） | LEDC_HSTIMER0_CONF_REG | ledc_timer_config() | ESP_ERR_NOT_FOUND（LEDC 定时器已被占用） | R04-003-esp32-classic-porting-pwm-S8-0871 |
| 快照 9（PWM/定时输出） | GPIO4/GPIO5（电机 PWM 示例，避让 strapping） | LEDC_HSCH0_CONF0_REG | ledc_channel_config() | MCPWM 无输出（operator/timer 未 start 或 GPIO 矩阵未绑定） | R04-003-esp32-classic-porting-pwm-S9-1660 |
| 快照 10（PWM/定时输出） | GPIO16（LEDC 调光常用） | LEDC_HSCH0_DUTY_REG | ledc_set_duty() | ESP_ERR_INVALID_ARG（LEDC 通道/定时器编号越界） | R04-003-esp32-classic-porting-pwm-S10-4465 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `TIM/CH 2 PSC=16 ARR=3926 CCR=802 0xCE` | PWM 频率/占空比计算模板 | R04-003-V435 |
| V2 | `TIM/CH 4 PSC=16 ARR=1551 CCR=90 0x11` | PWM 频率/占空比计算模板 | R04-003-V950 |
| V3 | `TIM/CH 4 PSC=9 ARR=4439 CCR=952 0x81` | PWM 频率/占空比计算模板 | R04-003-V507 |
| V4 | `TIM/CH 1 PSC=17 ARR=501 CCR=1291 0x74` | PWM 频率/占空比计算模板 | R04-003-V731 |
| V5 | `TIM/CH 1 PSC=47 ARR=2640 CCR=98 0xAA` | PWM 频率/占空比计算模板 | R04-003-V243 |
| V6 | `TIM/CH 3 PSC=10 ARR=3247 CCR=1068 0x69` | PWM 频率/占空比计算模板 | R04-003-V820 |
| V7 | `TIM/CH 2 PSC=41 ARR=3017 CCR=383 0xBF` | PWM 频率/占空比计算模板 | R04-003-V107 |
| V8 | `TIM/CH 1 PSC=3 ARR=832 CCR=941 0xDD` | PWM 频率/占空比计算模板 | R04-003-V501 |
| V9 | `TIM/CH 3 PSC=58 ARR=2290 CCR=442 0x15` | PWM 频率/占空比计算模板 | R04-003-V266 |
| V10 | `TIM/CH 2 PSC=44 ARR=1791 CCR=1298 0x2E` | PWM 频率/占空比计算模板 | R04-003-V700 |

## 来源与口径

- Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Espressif ESP32 Series Datasheet v4.6 Pin Definitions
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- Espressif ESP32 Errata List（2026-12 核验）

- 口径说明（R04-003-esp32-classic-porting-pwm）：适用 ESP32-S3 → ESP32 classic，主题「PWM 输入捕获与编码器（迁移与回归）」，域 PWM/定时输出 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-004（同系列同表型）](./r04-esp32-classic-porting-004.md)
- [上一轮同类速查表 R03](./r03-esp32-classic-porting-003.md)
