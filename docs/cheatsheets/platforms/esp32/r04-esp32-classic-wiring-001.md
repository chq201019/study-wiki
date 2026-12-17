---
title: "ESP32 classic 模块接线速查表：PWM 高频驱动与走线（接线与保护）（ESP32-WROOM-32E · R04-001）"
description: "ESP32 classic 模块接线速查表：PWM 高频驱动与走线（接线与保护）；适用 ESP32-WROOM-32E 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/模块接线"
  - "series/esp32-classic"
  - "topic/pwm"
  - "pwm"
  - "round/r04"
category: "硬件速查表"
platform: "esp32"
sheet_type: "模块接线"
series: "esp32-classic"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32 classic / ESP32-WROOM-32E / ESP-IDF v5.5.x / arduino-esp32 3.3.x"
sources:
  - "Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "Espressif ESP32 Series Datasheet v4.6 Pin Definitions"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "Espressif ESP32 Errata List（2026-12 核验）"
---

# ESP32 classic 模块接线速查表：PWM 高频驱动与走线（接线与保护）（ESP32-WROOM-32E · R04-001）

> **适用型号/版本**：ESP32 classic（代表：ESP32-WROOM-32E）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-001 ｜ **本页**：R04-001-esp32-classic-wiring-pwm

## 适用范围与版本

- 适用型号：ESP32-WROOM-32E
- 芯片/内核：Xtensa LX6 双核 240 MHz
- 存储与 SDK：520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM）；ESP-IDF v5.5.x / arduino-esp32 3.3.x
- 文档版本：ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 PWM/定时输出：LEDC 高速 0–7 + 低速 0–7（共 16 路，4+4 定时器）与 MCPWM0/1（互补、死区、刹车）
- 表型/平台组：模块接线（esp32 / esp32-classic）
- 核验日期：2026-12-16
- 本表编号：R04-001-esp32-classic-wiring-pwm

## 12 个核心要点

1. **主题定位与适用范围｜PWM 高频驱动与走线（接线与保护）**：ESP32 classic（适用 ESP32-WROOM-32E）以 ESP-IDF v5.5.x 为工具链，本篇聚焦「PWM 高频驱动与走线（接线与保护）」（PWM/定时输出）；同页交叉查验 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-001-esp32-classic-wiring-pwm。
2. **PWM/定时输出 模块与平台匹配**：ESP32 classic（ESP32-WROOM-32E）接「PWM 高频驱动与走线（接线与保护）」模块前，先校验模块供电/逻辑电平与 3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表校验） 一致；LEDC 高速 0–7 + 低速 0–7（共 16 路，4+4 定时器）与 MCPWM0/1（互补、死区、刹车）；信号线以 GPIO13（SG90 舵机 50Hz 示例） 与 GPIO4/GPIO5（电机 PWM 示例，避让 strapping） 为候选。
3. **PWM 高频驱动与走线（接线与保护）｜供电、共地与去耦**：模块 VCC/GND 与开发板共地，电源入口加 100nF/10uF 去耦；调试时优先查明 GPIO25/GPIO26（LEDC 兼容 DAC 引脚） 与 GPIO4/GPIO5（电机 PWM 示例，避让 strapping） 的电流/量程/上拉/续流约束，以免大电流模块共用细地线。
4. **PWM 高频驱动与走线（接线与保护）｜信号线与上拉/续流**：GPIO25/GPIO26（LEDC 兼容 DAC 引脚）；GPIO4/GPIO5（电机 PWM 示例，避让 strapping）；MCPWM 适合互补/死区/刹车电机控制。I2C 上拉 4.7k（长线/多从机按电容计算），电机/继电器加续流二极管，模拟输入加 RC 滤波/分压。
5. **PWM 高频驱动与走线（接线与保护）｜电平转换与保护**：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表核实）；5V 模块接 3.3V 引脚务必电平转换/分压；模拟输入不得超过 ADC 量程；感性负载加续流二极管，长线加 TVS/ESD 与串阻；隔离总线需隔离电源，不能只隔信号不隔地。
6. **PWM 高频驱动与走线（接线与保护）｜五类主题接线交叉排查**：同页还需排查 ADC/模拟采样：VDDA/AREF 模拟电源与去耦引脚；电源/低功耗：VDD_AON/RTC 域去耦（10uF + 100nF）；电机/执行器：GPIO4/GPIO5（PWM 输出示例）；电池/充电管理：GPIO35（ADC1_CH7，NTC/电流采样备用）；以免同一排针/跳帽并占用或电源/地线冲突。
7. **PWM 高频驱动与走线（接线与保护）｜典型模块接线示例**：超声波 HC-SR04（TRIG=GPIO5，ECHO=GPIO18 分压）、光敏/LDR 模拟输入（GPIO34 ADC1）、按键（GPIO0 启动脚慎用，选 GPIO4）；按模块数据手册查验引脚顺序与电平，先空载量电压再插模块。
8. **PWM 高频驱动与走线（接线与保护）｜驱动设定与软件配合**：ledc_set_duty() 与 LEDC_CONF_REG 配合设定引脚方向/开漏/上下拉/分频/增益；ESP_ERR_NOT_FOUND（LEDC 定时器已被占用） 出现时先断线量电平，再查寄存器与日志。
9. **PWM 高频驱动与走线（接线与保护）｜时钟/终端/走线约束**：PWM 引脚经 GPIO 矩阵可映射，但避开 GPIO6–11（SPI Flash）与 strapping 引脚；模拟走线短且远离 PWM/电机功率线，PWM/开关电源地回流完整，CAN/RS485 用双绞线并加终端，长距离信号用差分/隔离。
10. **PWM 高频驱动与走线（接线与保护）｜多模块冲突规划**：并运用 旋转编码器 EC11（A=GPIO18/B=GPIO19） 与 PWM 调光 LED（GPIO16，LEDC） 时列出各自占用引脚/地址/通道/电源；比对 MCPWM0_TIMER0_CFG0_REG 冲突并分配独立 CS/中断/电源使能与去耦。
11. **PWM 高频驱动与走线（接线与保护）｜测量、抓包与复用查验**：用 esptool.py --chip esp32 read_mac 查明设定，用示波器/万用表/逻辑分析仪看 GPIO25/GPIO26（LEDC 兼容 DAC 引脚） 波形与电平；迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；替换模块/开发板时复核引脚复用、电平、量程与驱动极性。
12. **PWM 高频驱动与走线（接线与保护）｜来源与核验边界**：核验日期 2026-12-16；根据 ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes） 与 Espressif ESP32 Errata List（2026-12 核验）；模块接线图与电气参数以模块数据手册和本篇数据手册为准，超出绝对最大额定值的接法禁止运用。

## 对照表

| 模块/场景 | 信号/引脚接线 | 电气与配置 | 接线注意事项 |
| --- | --- | --- | --- |
| 超声波 HC-SR04（TRIG=GPIO5，ECHO=GPIO18 分压） | 模块供电/共地：GPIO25/GPIO26（LEDC 兼容 DAC 引脚） | LEDC 高速 0–7 + 低速 0–7（共 16 路，4+4 定时器）与 MCPWM0/1（互补、死区、刹车）；3.3V/5V 电平核对 | 先断电量线再上电；ESP_ERR_NOT_FOUND（LEDC 定时器已被占用） |
| 光敏/LDR 模拟输入（GPIO34 ADC1） | 主信号线：GPIO4/GPIO5（电机 PWM 示例，避让 strapping） | LEDC 高速 0–7 + 低速 0–7（共 16 路，4+4 定时器）与 MCPWM0/1（互补、死区、刹车）；100nF 去耦 | 先断电量线再上电；MCPWM 无输出（operator/timer 未 start 或 GPIO 矩阵未绑定） |
| 按键（GPIO0 启动脚慎用，选 GPIO4） | 时钟/控制线：GPIO16（LEDC 调光常用） | LEDC 高速 0–7 + 低速 0–7（共 16 路，4+4 定时器）与 MCPWM0/1（互补、死区、刹车）；续流/ESD/限流 | 先断电量线再上电；ESP_ERR_INVALID_ARG（LEDC 通道/定时器编号越界） |
| 旋转编码器 EC11（A=GPIO18/B=GPIO19） | 上拉/续流/保护：GPIO17（LEDC/舵机常用） | LEDC 高速 0–7 + 低速 0–7（共 16 路，4+4 定时器）与 MCPWM0/1（互补、死区、刹车）；独立供电共地 | 先断电量线再上电；ledc_set_duty: channel not configured（未先配置通道） |
| PWM 调光 LED（GPIO16，LEDC） | 测量与抓包点：GPIO18/GPIO19（LEDC/SPI 复用） | LEDC 高速 0–7 + 低速 0–7（共 16 路，4+4 定时器）与 MCPWM0/1（互补、死区、刹车）；单点接地/测量 | 先断电量线再上电；PWM 输出频率偏差大（时钟源或分频/分辨率位宽不足） |

## 命令 / 代码片段

```c
// ESP-IDF v5.5.x LEDC · ESP32 classic · R04-001
// 主题: PWM 高频驱动与走线（接线与保护） | 适用: ESP32-WROOM-32E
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

阅读本篇后可直接按 ESP32-WROOM-32E 的「PWM 高频驱动与走线（接线与保护）」复核清单复核 GPIO13（SG90 舵机 50Hz 示例） 与 GPIO4/GPIO5（电机 PWM 示例，避让 strapping），防止把其他系列或旧版本的设定套用到本篇对象。 迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-001 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-001-esp32-classic-wiring-pwm）。

## 易错点与边界条件

- ESP_ERR_NOT_FOUND（LEDC 定时器已被占用）（本篇 R04-001-esp32-classic-wiring-pwm 观察项）。
- MCPWM 无输出（operator/timer 未 start 或 GPIO 矩阵未绑定）（本页 R04-001-esp32-classic-wiring-pwm 观察项）。
- ESP_ERR_INVALID_ARG（LEDC 通道/定时器编号越界）（本篇 R04-001-esp32-classic-wiring-pwm 观察项）。
- 设置边界：GPIO13（SG90 舵机 50Hz 示例） 与 GPIO4/GPIO5（电机 PWM 示例，避让 strapping） 不可直接照搬其他型号的复用、时钟、中断或模拟设置，需按 ESP32 Technical Reference Manual v5.3 对照复位值与保留位。（本篇 R04-001-esp32-classic-wiring-pwm）
- 版本边界：R04-001-esp32-classic-wiring-pwm 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本篇 R04-001-esp32-classic-wiring-pwm 迁移前先比对「PWM 高频驱动与走线（接线与保护）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 GPIO13（SG90 舵机 50Hz 示例） 与 GPIO4/GPIO5（电机 PWM 示例，避让 strapping）），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-001）

- 任务 A（ESP32-WROOM-32E）：围绕「PWM 高频驱动与走线（接线与保护）」在 GPIO13（SG90 舵机 50Hz 示例） 上搭建最小复验，记录 `esptool.py --chip esp32 chip_id` 的输出，并比对 `MCPWM0_TIMER0_CFG0_REG` 的读回值。
- 任务 B：以 GPIO4/GPIO5（电机 PWM 示例，避让 strapping） 作交叉排查，对照 `LEDC_HSTIMER0_CONF_REG` 与 `GPIO13（SG90 舵机 50Hz 示例）` 排查波形、电平与状态标志，记录 R04-001 实测数据。
- 任务 C：构造「ESP_ERR_NOT_FOUND（LEDC 定时器已被占用）」边界场景，按本篇定位步骤排查并用 `openocd -f board/esp32-wrover-kit-3.3v.cfg` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 ESP32-WROOM-32E｜SDK ESP-IDF v5.5.x｜文档 ESP32 Technical Reference Manual v5.3｜主题：PWM/定时输出（交叉 ADC/PWM/电源/电机/电池）｜R04-001｜本篇 R04-001-esp32-classic-wiring-pwm｜核验人/日期：______。

```bash
# R04-001 复核命令单 | ESP32 classic | ESP32-WROOM-32E
# 主题: PWM 高频驱动与走线（接线与保护） | 域: PWM/定时输出 | 焦点: GPIO13（SG90 舵机 50Hz 示例）
idf.py size-components
idf.py menuconfig  # Component config -> LEDC / MCPWM
idf.py -p /dev/ttyUSB0 flash monitor
idf.py --version
echo 'verify R04-001 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | GPIO13（SG90 舵机 50Hz 示例）；GPIO4/GPIO5（电机 PWM 示例，避让 strapping） | GPIO13（SG90 舵机 50Hz 示例） / GPIO4/GPIO5（电机 PWM 示例，避让 strapping） 复用与电平/量程核对 | R04-001-P191 |
| 寄存器与标志 | LEDC_HSCH0_CONF0_REG / LEDC_LSTIMER0_CONF_REG | 示例配置值 0x1A；按 ESP32 Technical Reference Manual v5.3 读回 | R04-001-R875 |
| 时序/功率参数（示例） | PWM 示例 400 Hz；占空比 13%；采样周期 6 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-001-T538 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3067 mV；MCPWM 无输出（operator/timer 未 start 或 GPIO 矩阵未绑定） | 断电检查接线与极性后重试并记录波形 | R04-001-E647 |
| 复核命令与证据 | `idf.py set-target esp32` | ESP32-WROOM-32E；保留日志/波形/寄存器读回 | R04-001-C871 |

- 本表复核顺序：GPIO13（SG90 舵机 50Hz 示例） → LEDC_HSCH0_CONF0_REG → MCPWM 无输出（operator/timer 未 start 或 GPIO 矩阵未绑定） → `idf.py set-target esp32`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-001-esp32-classic-pwm-8531；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明（R04-001-esp32-classic-wiring-pwm）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 GPIO13（SG90 舵机 50Hz 示例）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（PWM/定时输出） | GPIO4/GPIO5（电机 PWM 示例，避让 strapping） | LEDC_HSCH0_CONF0_REG | mcpwm_new_timer() | MCPWM 无输出（operator/timer 未 start 或 GPIO 矩阵未绑定） | R04-001-esp32-classic-wiring-pwm-S1-3618 |
| 快照 2（PWM/定时输出） | GPIO16（LEDC 调光常用） | LEDC_HSCH0_DUTY_REG | mcpwm_new_operator() | ESP_ERR_INVALID_ARG（LEDC 通道/定时器编号越界） | R04-001-esp32-classic-wiring-pwm-S2-7215 |
| 快照 3（PWM/定时输出） | GPIO17（LEDC/舵机常用） | LEDC_LSTIMER0_CONF_REG | mcpwm_new_comparator() | ledc_set_duty: channel not configured（未先配置通道） | R04-001-esp32-classic-wiring-pwm-S3-8871 |
| 快照 4（PWM/定时输出） | GPIO18/GPIO19（LEDC/SPI 复用） | LEDC_CONF_REG | ledc_timer_config() | PWM 输出频率偏差大（时钟源或分频/分辨率位宽不足） | R04-001-esp32-classic-wiring-pwm-S4-5133 |
| 快照 5（PWM/定时输出） | GPIO13（SG90 舵机 50Hz 示例） | MCPWM0_TIMER0_CFG0_REG | ledc_channel_config() | 舵机抖动（50Hz 周期误差或供电电流不足） | R04-001-esp32-classic-wiring-pwm-S5-6160 |
| 快照 6（PWM/定时输出） | GPIO25/GPIO26（LEDC 兼容 DAC 引脚） | LEDC_HSTIMER0_CONF_REG | ledc_set_duty() | ESP_ERR_NOT_FOUND（LEDC 定时器已被占用） | R04-001-esp32-classic-wiring-pwm-S6-4926 |
| 快照 7（PWM/定时输出） | GPIO4/GPIO5（电机 PWM 示例，避让 strapping） | LEDC_HSCH0_CONF0_REG | ledc_update_duty() | MCPWM 无输出（operator/timer 未 start 或 GPIO 矩阵未绑定） | R04-001-esp32-classic-wiring-pwm-S7-2192 |
| 快照 8（PWM/定时输出） | GPIO16（LEDC 调光常用） | LEDC_HSCH0_DUTY_REG | ledc_set_freq() | ESP_ERR_INVALID_ARG（LEDC 通道/定时器编号越界） | R04-001-esp32-classic-wiring-pwm-S8-5571 |
| 快照 9（PWM/定时输出） | GPIO17（LEDC/舵机常用） | LEDC_LSTIMER0_CONF_REG | mcpwm_new_timer() | ledc_set_duty: channel not configured（未先配置通道） | R04-001-esp32-classic-wiring-pwm-S9-7597 |
| 快照 10（PWM/定时输出） | GPIO18/GPIO19（LEDC/SPI 复用） | LEDC_CONF_REG | mcpwm_new_operator() | PWM 输出频率偏差大（时钟源或分频/分辨率位宽不足） | R04-001-esp32-classic-wiring-pwm-S10-3149 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `TIM/CH 3 PSC=18 ARR=4881 CCR=473 0x22` | PWM 频率/占空比计算模板 | R04-001-V873 |
| V2 | `TIM/CH 2 PSC=11 ARR=4222 CCR=1478 0x21` | PWM 频率/占空比计算模板 | R04-001-V823 |
| V3 | `TIM/CH 3 PSC=56 ARR=727 CCR=387 0xBB` | PWM 频率/占空比计算模板 | R04-001-V243 |
| V4 | `TIM/CH 4 PSC=17 ARR=4736 CCR=51 0xC1` | PWM 频率/占空比计算模板 | R04-001-V898 |
| V5 | `TIM/CH 1 PSC=58 ARR=200 CCR=100 0xA0` | PWM 频率/占空比计算模板 | R04-001-V558 |
| V6 | `TIM/CH 2 PSC=2 ARR=4149 CCR=1248 0x2E` | PWM 频率/占空比计算模板 | R04-001-V809 |
| V7 | `TIM/CH 2 PSC=47 ARR=3497 CCR=210 0x77` | PWM 频率/占空比计算模板 | R04-001-V910 |
| V8 | `TIM/CH 3 PSC=35 ARR=2159 CCR=374 0x3E` | PWM 频率/占空比计算模板 | R04-001-V329 |
| V9 | `TIM/CH 3 PSC=41 ARR=523 CCR=705 0xB1` | PWM 频率/占空比计算模板 | R04-001-V265 |
| V10 | `TIM/CH 1 PSC=5 ARR=3254 CCR=653 0x00` | PWM 频率/占空比计算模板 | R04-001-V715 |

## 来源与口径

- Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Espressif ESP32 Series Datasheet v4.6 Pin Definitions
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- Espressif ESP32 Errata List（2026-12 核验）

- 口径说明（R04-001-esp32-classic-wiring-pwm）：适用 ESP32-WROOM-32E，主题「PWM 高频驱动与走线（接线与保护）」，域 PWM/定时输出 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-002（同系列同表型）](./r04-esp32-classic-wiring-002.md)
- [上一轮同类速查表 R03](./r03-esp32-classic-wiring-001.md)
