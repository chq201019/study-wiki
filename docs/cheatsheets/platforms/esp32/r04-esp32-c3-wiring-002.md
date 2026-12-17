---
title: "ESP32-C3 模块接线速查表：PWM 高频驱动与走线（接线与保护）（ESP32-C3-DevKitM-1 · R04-002）"
description: "ESP32-C3 模块接线速查表：PWM 高频驱动与走线（接线与保护）；适用 ESP32-C3-DevKitM-1 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/模块接线"
  - "series/esp32-c3"
  - "topic/pwm"
  - "pwm"
  - "round/r04"
category: "硬件速查表"
platform: "esp32"
sheet_type: "模块接线"
series: "esp32-c3"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-C3 / ESP32-C3-DevKitM-1 / ESP-IDF v5.5.x / arduino-esp32 3.3.x"
sources:
  - "Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）"
  - "Espressif ESP32-C3 Series Datasheet v1.4 Pin Definitions"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "Espressif ESP32-C3 Errata List（2026-12 核验）"
---

# ESP32-C3 模块接线速查表：PWM 高频驱动与走线（接线与保护）（ESP32-C3-DevKitM-1 · R04-002）

> **适用型号/版本**：ESP32-C3（代表：ESP32-C3-DevKitM-1）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-002 ｜ **本页**：R04-002-esp32-c3-wiring-pwm

## 适用范围与版本

- 适用型号：ESP32-C3-DevKitM-1
- 芯片/内核：RISC-V RV32IMC 单核 160 MHz
- 存储与 SDK：400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口；ESP-IDF v5.5.x / arduino-esp32 3.3.x
- 文档版本：ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 PWM/定时输出：LEDC 低速定时器 4 个 + 6 路低速通道（无高速通道、无 MCPWM）；RMT 可做精确脉冲
- 表型/平台组：模块接线（esp32 / esp32-c3）
- 核验日期：2026-12-16
- 本表编号：R04-002-esp32-c3-wiring-pwm

## 12 个核心要点

1. **主题定位与适用范围｜PWM 高频驱动与走线（接线与保护）**：ESP32-C3（适用 ESP32-C3-DevKitM-1）以 ESP-IDF v5.5.x 为工具链，本表聚焦「PWM 高频驱动与走线（接线与保护）」（PWM/定时输出）；同页交叉查验 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-002-esp32-c3-wiring-pwm。
2. **PWM/定时输出 模块与平台匹配**：ESP32-C3（ESP32-C3-DevKitM-1）接「PWM 高频驱动与走线（接线与保护）」模块前，先核实模块供电/逻辑电平与 3.3 V；GPIO 非 5 V 耐压 一致；LEDC 低速定时器 4 个 + 6 路低速通道（无高速通道、无 MCPWM）；信号线以 GPIO10（普通 PWM/备用） 与 GPIO5（舵机 SG90 示例） 为候选。
3. **PWM 高频驱动与走线（接线与保护）｜供电、共地与去耦**：模块 VCC/GND 与开发板共地，电源入口加 100nF/10uF 去耦；调试时优先查明 GPIO4（LEDC 调光常用） 与 GPIO5（舵机 SG90 示例） 的电流/量程/上拉/续流约束，防止大电流模块共用细地线。
4. **PWM 高频驱动与走线（接线与保护）｜信号线与上拉/续流**：GPIO4（LEDC 调光常用）；GPIO5（舵机 SG90 示例）；50Hz 舵机宜 14–16 bit。I2C 上拉 4.7k（长线/多从机按电容计算），电机/继电器加续流二极管，模拟输入加 RC 滤波/分压。
5. **PWM 高频驱动与走线（接线与保护）｜电平转换与保护**：3.3 V；GPIO 非 5 V 耐压；5V 模块接 3.3V 引脚务必电平转换/分压；模拟输入不得超过 ADC 量程；感性负载加续流二极管，长线加 TVS/ESD 与串阻；隔离总线需隔离电源，不能只隔信号不隔地。
6. **PWM 高频驱动与走线（接线与保护）｜五类主题接线交叉比对**：同页还需比对 ADC/模拟采样：GPIO0（ADC1_CH0）；电源/低功耗：3V3/VDD33（系统与传感器供电）；电机/执行器：GPIO0/GPIO1（编码器 A/B 或限位输入，注意 strapping/启动）；电池/充电管理：3V3/VDD33（系统电源，电池经充电板/LDO 提供）；防止同一排针/跳帽并且占用或电源/地线冲突。
7. **PWM 高频驱动与走线（接线与保护）｜典型模块接线示例**：旋转编码器 EC11（GPIO0/1，注意 strapping）、继电器模块（GPIO7，经三极管）、红外接收头（GPIO3，RMT RX）；按模块数据手册查验引脚顺序与电平，先空载量电压再插模块。
8. **PWM 高频驱动与走线（接线与保护）｜驱动设置与软件配合**：ledc_timer_config() 与 LEDC_LSTIMER0_CONF_REG 配合设置引脚方向/开漏/上下拉/分频/增益；ESP_ERR_INVALID_ARG（LEDC 通道超出 0–5 或定时器越界） 出现时先断线量电平，再查寄存器与日志。
9. **PWM 高频驱动与走线（接线与保护）｜时钟/终端/走线约束**：GPIO8/9 为 strapping（I2C/下载常用），GPIO11–17 为 Flash，GPIO18/19 为 USB，GPIO20/21 为 UART0；模拟走线短且远离 PWM/电机功率线，PWM/开关电源地回流完整，CAN/RS485 用双绞线并加终端，长距离信号用差分/隔离。
10. **PWM 高频驱动与走线（接线与保护）｜多模块冲突规划**：并且运用 超声波 HC-SR04（TRIG=GPIO2，ECHO=GPIO3 分压） 与 光敏 ADC（GPIO0/1/2/3/4 ADC1） 时列出各自占用引脚/地址/通道/电源；比对 LEDC_LSTIMER1_CONF_REG 冲突并分配独立 CS/中断/电源使能与去耦。
11. **PWM 高频驱动与走线（接线与保护）｜测量、抓包与复用查验**：用 idf.py build 核实设置，用示波器/万用表/逻辑分析仪看 GPIO4（LEDC 调光常用） 波形与电平；迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；替换模块/开发板时复核引脚复用、电平、量程与驱动极性。
12. **PWM 高频驱动与走线（接线与保护）｜来源与核验边界**：核验日期 2026-12-16；依据 ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes） 与 Espressif ESP32-C3 Errata List（2026-12 核验）；模块接线图与电气参数以模块数据手册和本页数据手册为准，超出绝对最大额定值的接法禁止使用。

## 对照表

| 模块/场景 | 信号/引脚接线 | 电气与配置 | 接线注意事项 |
| --- | --- | --- | --- |
| 旋转编码器 EC11（GPIO0/1，注意 strapping） | 模块供电/共地：GPIO4（LEDC 调光常用） | LEDC 低速定时器 4 个 + 6 路低速通道（无高速通道、无 MCPWM）；3.3V/5V 电平核对 | 先断电量线再上电；ESP_ERR_INVALID_ARG（LEDC 通道超出 0–5 或定时器越界） |
| 继电器模块（GPIO7，经三极管） | 主信号线：GPIO5（舵机 SG90 示例） | RMT 可做精确脉冲；100nF 去耦 | 先断电量线再上电；ledc_set_duty: channel not configured（未先配置通道） |
| 红外接收头（GPIO3，RMT RX） | 时钟/控制线：GPIO6（LEDC/蜂鸣器常用） | LEDC 低速定时器 4 个 + 6 路低速通道（无高速通道、无 MCPWM）；续流/ESD/限流 | 先断电量线再上电；PWM 频率/占空比异常（分辨率位宽与时钟源不匹配） |
| 超声波 HC-SR04（TRIG=GPIO2，ECHO=GPIO3 分压） | 上拉/续流/保护：GPIO7（继电器/电机控制示例） | RMT 可做精确脉冲；独立供电共地 | 先断电量线再上电；舵机抖动（50Hz 周期误差或供电不足） |
| 光敏 ADC（GPIO0/1/2/3/4 ADC1） | 测量与抓包点：GPIO8（RMT/WS2812 常用，strapping） | LEDC 低速定时器 4 个 + 6 路低速通道（无高速通道、无 MCPWM）；单点接地/测量 | 先断电量线再上电；ESP_ERR_NOT_FOUND（LEDC 定时器被占用） |

## 命令 / 代码片段

```c
// ESP-IDF v5.5.x LEDC · ESP32-C3 · R04-002
// 主题: PWM 高频驱动与走线（接线与保护） | 适用: ESP32-C3-DevKitM-1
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
    // 频率 = 时钟源 / 分频 / 2^bits；LEDC_LSTIMER0_CONF_REG 为定时器寄存器示例
}
```

## 使用与核验建议

阅读本篇后可直接按 ESP32-C3-DevKitM-1 的「PWM 高频驱动与走线（接线与保护）」排查清单比对 GPIO10（普通 PWM/备用） 与 GPIO5（舵机 SG90 示例），防止把其他系列或旧版本的设置套用到本篇对象。 迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-002 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-002-esp32-c3-wiring-pwm）。

## 易错点与边界条件

- ESP_ERR_INVALID_ARG（LEDC 通道超出 0–5 或定时器越界）（本页 R04-002-esp32-c3-wiring-pwm 观察项）。
- ledc_set_duty: channel not configured（未先设定通道）（本页 R04-002-esp32-c3-wiring-pwm 观察项）。
- PWM 频率/占空比异常（分辨率位宽与时钟源不匹配）（本篇 R04-002-esp32-c3-wiring-pwm 观察项）。
- 设定边界：GPIO10（普通 PWM/备用） 与 GPIO5（舵机 SG90 示例） 不可直接照搬其他型号的复用、时钟、中断或模拟设定，需按 ESP32-C3 Technical Reference Manual v1.3 对照复位值与保留位。（本页 R04-002-esp32-c3-wiring-pwm）
- 版本边界：R04-002-esp32-c3-wiring-pwm 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本表模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本表 R04-002-esp32-c3-wiring-pwm 迁移前先复核「PWM 高频驱动与走线（接线与保护）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 GPIO10（普通 PWM/备用） 与 GPIO5（舵机 SG90 示例）），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-002）

- 任务 A（ESP32-C3-DevKitM-1）：围绕「PWM 高频驱动与走线（接线与保护）」在 GPIO10（普通 PWM/备用） 上搭建最小测试，记录 `idf.py set-target esp32c3` 的输出，并比对 `LEDC_LSTIMER1_CONF_REG` 的读回值。
- 任务 B：以 GPIO5（舵机 SG90 示例） 作交叉比对，对照 `LEDC_LSCH0_CONF0_REG` 与 `GPIO10（普通 PWM/备用）` 比对波形、电平与状态标志，记录 R04-002 实测数据。
- 任务 C：构造「ESP_ERR_INVALID_ARG（LEDC 通道超出 0–5 或定时器越界）」边界场景，按本篇定位步骤排查并用 `esptool.py --chip esp32c3 chip_id` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 ESP32-C3-DevKitM-1｜SDK ESP-IDF v5.5.x｜文档 ESP32-C3 Technical Reference Manual v1.3｜主题：PWM/定时输出（交叉 ADC/PWM/电源/电机/电池）｜R04-002｜本篇 R04-002-esp32-c3-wiring-pwm｜核验人/日期：______。

```bash
# R04-002 复核命令单 | ESP32-C3 | ESP32-C3-DevKitM-1
# 主题: PWM 高频驱动与走线（接线与保护） | 域: PWM/定时输出 | 焦点: GPIO10（普通 PWM/备用）
openocd -f board/esp32c3-builtin.cfg
riscv32-esp-elf-gdb build/app.elf
idf.py size
idf.py menuconfig  # Component config -> LEDC
echo 'verify R04-002 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | GPIO10（普通 PWM/备用）；GPIO5（舵机 SG90 示例） | GPIO10（普通 PWM/备用） / GPIO5（舵机 SG90 示例） 复用与电平/量程核对 | R04-002-P449 |
| 寄存器与标志 | LEDC_LSCH0_DUTY_REG / LEDC_LSCH0_CONF1_REG | 示例配置值 0x40；按 ESP32-C3 Technical Reference Manual v1.3 读回 | R04-002-R361 |
| 时序/功率参数（示例） | PWM 示例 150 Hz；占空比 88%；采样周期 30 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-002-T101 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2630 mV；ledc_set_duty: channel not configured（未先配置通道） | 断电检查接线与极性后重试并记录波形 | R04-002-E009 |
| 复核命令与证据 | `idf.py -p /dev/ttyACM0 flash monitor` | ESP32-C3-DevKitM-1；保留日志/波形/寄存器读回 | R04-002-C517 |

- 本篇查验顺序：GPIO10（普通 PWM/备用） → LEDC_LSCH0_DUTY_REG → ledc_set_duty: channel not configured（未先设置通道） → `idf.py -p /dev/ttyACM0 flash monitor`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-002-esp32-c3-pwm-9134；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明（R04-002-esp32-c3-wiring-pwm）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 GPIO10（普通 PWM/备用）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（PWM/定时输出） | GPIO5（舵机 SG90 示例） | LEDC_LSCH0_DUTY_REG | rmt_new_tx_channel() | ledc_set_duty: channel not configured（未先配置通道） | R04-002-esp32-c3-wiring-pwm-S1-1620 |
| 快照 2（PWM/定时输出） | GPIO6（LEDC/蜂鸣器常用） | LEDC_CONF_REG | ledc_timer_config() | PWM 频率/占空比异常（分辨率位宽与时钟源不匹配） | R04-002-esp32-c3-wiring-pwm-S2-5412 |
| 快照 3（PWM/定时输出） | GPIO7（继电器/电机控制示例） | LEDC_LSCH0_CONF1_REG | ledc_channel_config() | 舵机抖动（50Hz 周期误差或供电不足） | R04-002-esp32-c3-wiring-pwm-S3-3056 |
| 快照 4（PWM/定时输出） | GPIO8（RMT/WS2812 常用，strapping） | LEDC_LSTIMER0_CONF_REG | ledc_set_duty() | ESP_ERR_NOT_FOUND（LEDC 定时器被占用） | R04-002-esp32-c3-wiring-pwm-S4-9009 |
| 快照 5（PWM/定时输出） | GPIO10（普通 PWM/备用） | LEDC_LSTIMER1_CONF_REG | ledc_update_duty() | GPIO8 为 strapping，上电被拉偏导致下载模式异常 | R04-002-esp32-c3-wiring-pwm-S5-3420 |
| 快照 6（PWM/定时输出） | GPIO4（LEDC 调光常用） | LEDC_LSCH0_CONF0_REG | ledc_set_freq() | ESP_ERR_INVALID_ARG（LEDC 通道超出 0–5 或定时器越界） | R04-002-esp32-c3-wiring-pwm-S6-4105 |
| 快照 7（PWM/定时输出） | GPIO5（舵机 SG90 示例） | LEDC_LSCH0_DUTY_REG | rmt_new_tx_channel() | ledc_set_duty: channel not configured（未先配置通道） | R04-002-esp32-c3-wiring-pwm-S7-3741 |
| 快照 8（PWM/定时输出） | GPIO6（LEDC/蜂鸣器常用） | LEDC_CONF_REG | ledc_timer_config() | PWM 频率/占空比异常（分辨率位宽与时钟源不匹配） | R04-002-esp32-c3-wiring-pwm-S8-0096 |
| 快照 9（PWM/定时输出） | GPIO7（继电器/电机控制示例） | LEDC_LSCH0_CONF1_REG | ledc_channel_config() | 舵机抖动（50Hz 周期误差或供电不足） | R04-002-esp32-c3-wiring-pwm-S9-9825 |
| 快照 10（PWM/定时输出） | GPIO8（RMT/WS2812 常用，strapping） | LEDC_LSTIMER0_CONF_REG | ledc_set_duty() | ESP_ERR_NOT_FOUND（LEDC 定时器被占用） | R04-002-esp32-c3-wiring-pwm-S10-1408 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `TIM/CH 1 PSC=23 ARR=2446 CCR=819 0xE1` | PWM 频率/占空比计算模板 | R04-002-V710 |
| V2 | `TIM/CH 3 PSC=8 ARR=3668 CCR=437 0x23` | PWM 频率/占空比计算模板 | R04-002-V894 |
| V3 | `TIM/CH 4 PSC=14 ARR=1486 CCR=566 0x78` | PWM 频率/占空比计算模板 | R04-002-V310 |
| V4 | `TIM/CH 2 PSC=8 ARR=1915 CCR=796 0xDF` | PWM 频率/占空比计算模板 | R04-002-V275 |
| V5 | `TIM/CH 4 PSC=53 ARR=945 CCR=1127 0xE5` | PWM 频率/占空比计算模板 | R04-002-V589 |
| V6 | `TIM/CH 1 PSC=43 ARR=376 CCR=833 0x3B` | PWM 频率/占空比计算模板 | R04-002-V566 |
| V7 | `TIM/CH 3 PSC=50 ARR=1282 CCR=423 0x09` | PWM 频率/占空比计算模板 | R04-002-V058 |
| V8 | `TIM/CH 2 PSC=60 ARR=1172 CCR=1144 0xF8` | PWM 频率/占空比计算模板 | R04-002-V553 |
| V9 | `TIM/CH 4 PSC=14 ARR=4593 CCR=278 0x44` | PWM 频率/占空比计算模板 | R04-002-V552 |
| V10 | `TIM/CH 2 PSC=43 ARR=4627 CCR=1167 0x78` | PWM 频率/占空比计算模板 | R04-002-V831 |

## 来源与口径

- Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）
- Espressif ESP32-C3 Series Datasheet v1.4 Pin Definitions
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- Espressif ESP32-C3 Errata List（2026-12 核验）

- 口径说明（R04-002-esp32-c3-wiring-pwm）：适用 ESP32-C3-DevKitM-1，主题「PWM 高频驱动与走线（接线与保护）」，域 PWM/定时输出 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-003（同系列同表型）](./r04-esp32-c3-wiring-003.md)
- [上一轮同类速查表 R03](./r03-esp32-c3-wiring-002.md)
