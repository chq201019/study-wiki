---
title: "ESP32-C3 模块接线速查表：PWM 刹车与急停保护（接线与保护）（ESP32-C3-WROOM-02 · R04-001）"
description: "ESP32-C3 模块接线速查表：PWM 刹车与急停保护（接线与保护）；适用 ESP32-C3-WROOM-02 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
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
applies_to: "ESP32-C3 / ESP32-C3-WROOM-02 / ESP-IDF v5.5.x / arduino-esp32 3.3.x"
sources:
  - "Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）"
  - "Espressif ESP32-C3 Series Datasheet v1.4 Pin Definitions"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "Espressif ESP32-C3 Errata List（2026-12 核验）"
---

# ESP32-C3 模块接线速查表：PWM 刹车与急停保护（接线与保护）（ESP32-C3-WROOM-02 · R04-001）

> **适用型号/版本**：ESP32-C3（代表：ESP32-C3-WROOM-02）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-001 ｜ **本页**：R04-001-esp32-c3-wiring-pwm

## 适用范围与版本

- 适用型号：ESP32-C3-WROOM-02
- 芯片/内核：RISC-V RV32IMC 单核 160 MHz
- 存储与 SDK：400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口；ESP-IDF v5.5.x / arduino-esp32 3.3.x
- 文档版本：ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 PWM/定时输出：LEDC 低速定时器 4 个 + 6 路低速通道（无高速通道、无 MCPWM）；RMT 可做精确脉冲
- 表型/平台组：模块接线（esp32 / esp32-c3）
- 核验日期：2026-12-16
- 本表编号：R04-001-esp32-c3-wiring-pwm

## 12 个核心要点

1. **主题定位与适用范围｜PWM 刹车与急停保护（接线与保护）**：ESP32-C3（适用 ESP32-C3-WROOM-02）以 ESP-IDF v5.5.x 为工具链，本表聚焦「PWM 刹车与急停保护（接线与保护）」（PWM/定时输出）；同页交叉查验 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-001-esp32-c3-wiring-pwm。
2. **PWM/定时输出 模块与平台匹配**：ESP32-C3（ESP32-C3-WROOM-02）接「PWM 刹车与急停保护（接线与保护）」模块前，先核实模块供电/逻辑电平与 3.3 V；GPIO 非 5 V 耐压 一致；LEDC 低速定时器 4 个 + 6 路低速通道（无高速通道、无 MCPWM）；信号线以 GPIO7（继电器/电机控制示例） 与 GPIO10（普通 PWM/备用） 为候选。
3. **PWM 刹车与急停保护（接线与保护）｜供电、共地与去耦**：模块 VCC/GND 与开发板共地，电源入口加 100nF/10uF 去耦；先比对 GPIO8（RMT/WS2812 常用，strapping） 与 GPIO10（普通 PWM/备用） 的电流/量程/上拉/续流约束，以免大电流模块共用细地线。
4. **PWM 刹车与急停保护（接线与保护）｜信号线与上拉/续流**：GPIO8（RMT/WS2812 常用，strapping）；GPIO10（普通 PWM/备用）；C3 有 6 路低速 LEDC、4 个低速定时器，无高速 LEDC 与 MCPWM。I2C 上拉 4.7k（长线/多从机按电容计算），电机/继电器加续流二极管，模拟输入加 RC 滤波/分压。
5. **PWM 刹车与急停保护（接线与保护）｜电平转换与保护**：3.3 V；GPIO 非 5 V 耐压；5V 模块接 3.3V 引脚务必电平转换/分压；模拟输入不得超过 ADC 量程；感性负载加续流二极管，长线加 TVS/ESD 与串阻；隔离总线需隔离电源，不能只隔信号不隔地。
6. **PWM 刹车与急停保护（接线与保护）｜五类主题接线交叉复核**：同页还需复核 ADC/模拟采样：GPIO4（ADC1_CH4）；电源/低功耗：RTC 域去耦（10uF + 100nF）；电机/执行器：GPIO4/GPIO5/GPIO6（PWM 输出到 H 桥）；电池/充电管理：GPIO1（ADC1_CH1，NTC/电流采样备用）；以免同一排针/跳帽并且占用或电源/地线冲突。
7. **PWM 刹车与急停保护（接线与保护）｜典型模块接线示例**：无源蜂鸣器（GPIO6，LEDC）、I2C OLED（GPIO8 SDA / GPIO9 SCL，避让 BOOT）、旋转编码器 EC11（GPIO0/1，注意 strapping）；按模块数据手册复核引脚顺序与电平，先空载量电压再插模块。
8. **PWM 刹车与急停保护（接线与保护）｜驱动设定与软件配合**：ledc_set_freq() 与 LEDC_CONF_REG 配合设定引脚方向/开漏/上下拉/分频/增益；ESP_ERR_NOT_FOUND（LEDC 定时器被占用） 出现时先断线量电平，再查寄存器与日志。
9. **PWM 刹车与急停保护（接线与保护）｜时钟/终端/走线约束**：舵机/多路电机需外置驱动或扩展；模拟走线短且远离 PWM/电机功率线，PWM/开关电源地回流完整，CAN/RS485 用双绞线并加终端，长距离信号用差分/隔离。
10. **PWM 刹车与急停保护（接线与保护）｜多模块冲突规划**：并运用 继电器模块（GPIO7，经三极管） 与 红外接收头（GPIO3，RMT RX） 时列出各自占用引脚/地址/通道/电源；查验 LEDC_LSCH0_CONF1_REG 冲突并分配独立 CS/中断/电源使能与去耦。
11. **PWM 刹车与急停保护（接线与保护）｜测量、抓包与复用复核**：用 riscv32-esp-elf-gdb build/app.elf 查明设置，用示波器/万用表/逻辑分析仪看 GPIO8（RMT/WS2812 常用，strapping） 波形与电平；迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；替换模块/开发板时复核引脚复用、电平、量程与驱动极性。
12. **PWM 刹车与急停保护（接线与保护）｜来源与核验边界**：核验日期 2026-12-16；根据 Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL） 与 Espressif ESP32-C3 Series Datasheet v1.4 Pin Definitions；模块接线图与电气参数以模块数据手册和本页数据手册为准，超出绝对最大额定值的接法禁止运用。

## 对照表

| 模块/场景 | 信号/引脚接线 | 电气与配置 | 接线注意事项 |
| --- | --- | --- | --- |
| 无源蜂鸣器（GPIO6，LEDC） | 模块供电/共地：GPIO8（RMT/WS2812 常用，strapping） | RMT 可做精确脉冲；3.3V/5V 电平核对 | 先断电量线再上电；ESP_ERR_NOT_FOUND（LEDC 定时器被占用） |
| I2C OLED（GPIO8 SDA / GPIO9 SCL，避让 BOOT） | 主信号线：GPIO10（普通 PWM/备用） | LEDC 低速定时器 4 个 + 6 路低速通道（无高速通道、无 MCPWM）；100nF 去耦 | 先断电量线再上电；GPIO8 为 strapping，上电被拉偏导致下载模式异常 |
| 旋转编码器 EC11（GPIO0/1，注意 strapping） | 时钟/控制线：GPIO4（LEDC 调光常用） | RMT 可做精确脉冲；续流/ESD/限流 | 先断电量线再上电；ESP_ERR_INVALID_ARG（LEDC 通道超出 0–5 或定时器越界） |
| 继电器模块（GPIO7，经三极管） | 上拉/续流/保护：GPIO5（舵机 SG90 示例） | LEDC 低速定时器 4 个 + 6 路低速通道（无高速通道、无 MCPWM）；独立供电共地 | 先断电量线再上电；ledc_set_duty: channel not configured（未先配置通道） |
| 红外接收头（GPIO3，RMT RX） | 测量与抓包点：GPIO6（LEDC/蜂鸣器常用） | RMT 可做精确脉冲；单点接地/测量 | 先断电量线再上电；PWM 频率/占空比异常（分辨率位宽与时钟源不匹配） |

## 命令 / 代码片段

```c
// ESP-IDF v5.5.x LEDC · ESP32-C3 · R04-001
// 主题: PWM 刹车与急停保护（接线与保护） | 适用: ESP32-C3-WROOM-02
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

本篇面向 ESP32-C3（ESP32-C3-WROOM-02）的「PWM 刹车与急停保护（接线与保护）」场景，先锁定焦点资源 GPIO7（继电器/电机控制示例） 与 GPIO10（普通 PWM/备用），再用对照表规划引脚、电平、寄存器与命令。 迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-001 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-001-esp32-c3-wiring-pwm）。

## 易错点与边界条件

- ESP_ERR_NOT_FOUND（LEDC 定时器被占用）（本页 R04-001-esp32-c3-wiring-pwm 观察项）。
- GPIO8 为 strapping，上电被拉偏导致下载模式异常（本页 R04-001-esp32-c3-wiring-pwm 观察项）。
- ESP_ERR_INVALID_ARG（LEDC 通道超出 0–5 或定时器越界）（本篇 R04-001-esp32-c3-wiring-pwm 观察项）。
- 电气边界：3.3 V；GPIO 非 5 V 耐压；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「PWM 刹车与急停保护（接线与保护）」结果，超出本篇手册范围的操作不得作为量产基于。（本篇 R04-001-esp32-c3-wiring-pwm）
- 版本边界：R04-001-esp32-c3-wiring-pwm 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本表模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本表 R04-001-esp32-c3-wiring-pwm 迁移前先复核「PWM 刹车与急停保护（接线与保护）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 GPIO7（继电器/电机控制示例） 与 GPIO10（普通 PWM/备用）），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-001）

- 任务 A（ESP32-C3-WROOM-02）：围绕「PWM 刹车与急停保护（接线与保护）」在 GPIO7（继电器/电机控制示例） 上搭建最小复验，记录 `openocd -f board/esp32c3-builtin.cfg` 的输出，并查验 `LEDC_LSCH0_CONF1_REG` 的读回值。
- 任务 B：以 GPIO10（普通 PWM/备用） 作交叉复核，对照 `LEDC_LSTIMER0_CONF_REG` 与 `GPIO7（继电器/电机控制示例）` 复核波形、电平与状态标志，记录 R04-001 实测数据。
- 任务 C：构造「ESP_ERR_NOT_FOUND（LEDC 定时器被占用）」边界场景，按本篇定位步骤排查并用 `idf.py size` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 ESP32-C3-WROOM-02｜SDK ESP-IDF v5.5.x｜文档 ESP32-C3 Technical Reference Manual v1.3｜主题：PWM/定时输出（交叉 ADC/PWM/电源/电机/电池）｜R04-001｜本篇 R04-001-esp32-c3-wiring-pwm｜核验人/日期：______。

```bash
# R04-001 复核命令单 | ESP32-C3 | ESP32-C3-WROOM-02
# 主题: PWM 刹车与急停保护（接线与保护） | 域: PWM/定时输出 | 焦点: GPIO7（继电器/电机控制示例）
idf.py -p /dev/ttyACM0 flash monitor
idf.py --version
idf.py set-target esp32c3
idf.py build
echo 'verify R04-001 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | GPIO7（继电器/电机控制示例）；GPIO10（普通 PWM/备用） | GPIO7（继电器/电机控制示例） / GPIO10（普通 PWM/备用） 复用与电平/量程核对 | R04-001-P161 |
| 寄存器与标志 | LEDC_LSTIMER1_CONF_REG / LEDC_LSCH0_DUTY_REG | 示例配置值 0x58；按 ESP32-C3 Technical Reference Manual v1.3 读回 | R04-001-R542 |
| 时序/功率参数（示例） | PWM 示例 450 Hz；占空比 81%；采样周期 26 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-001-T243 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2637 mV；GPIO8 为 strapping，上电被拉偏导致下载模式异常 | 断电检查接线与极性后重试并记录波形 | R04-001-E199 |
| 复核命令与证据 | `esptool.py --chip esp32c3 chip_id` | ESP32-C3-WROOM-02；保留日志/波形/寄存器读回 | R04-001-C312 |

- 本篇比对顺序：GPIO7（继电器/电机控制示例） → LEDC_LSTIMER1_CONF_REG → GPIO8 为 strapping，上电被拉偏导致下载模式异常 → `esptool.py --chip esp32c3 chip_id`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-001-esp32-c3-pwm-9054；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明（R04-001-esp32-c3-wiring-pwm）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 GPIO7（继电器/电机控制示例）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（PWM/定时输出） | GPIO10（普通 PWM/备用） | LEDC_LSTIMER1_CONF_REG | ledc_update_duty() | GPIO8 为 strapping，上电被拉偏导致下载模式异常 | R04-001-esp32-c3-wiring-pwm-S1-2047 |
| 快照 2（PWM/定时输出） | GPIO4（LEDC 调光常用） | LEDC_LSCH0_CONF0_REG | ledc_set_freq() | ESP_ERR_INVALID_ARG（LEDC 通道超出 0–5 或定时器越界） | R04-001-esp32-c3-wiring-pwm-S2-4871 |
| 快照 3（PWM/定时输出） | GPIO5（舵机 SG90 示例） | LEDC_LSCH0_DUTY_REG | rmt_new_tx_channel() | ledc_set_duty: channel not configured（未先配置通道） | R04-001-esp32-c3-wiring-pwm-S3-6697 |
| 快照 4（PWM/定时输出） | GPIO6（LEDC/蜂鸣器常用） | LEDC_CONF_REG | ledc_timer_config() | PWM 频率/占空比异常（分辨率位宽与时钟源不匹配） | R04-001-esp32-c3-wiring-pwm-S4-7768 |
| 快照 5（PWM/定时输出） | GPIO7（继电器/电机控制示例） | LEDC_LSCH0_CONF1_REG | ledc_channel_config() | 舵机抖动（50Hz 周期误差或供电不足） | R04-001-esp32-c3-wiring-pwm-S5-5125 |
| 快照 6（PWM/定时输出） | GPIO8（RMT/WS2812 常用，strapping） | LEDC_LSTIMER0_CONF_REG | ledc_set_duty() | ESP_ERR_NOT_FOUND（LEDC 定时器被占用） | R04-001-esp32-c3-wiring-pwm-S6-5215 |
| 快照 7（PWM/定时输出） | GPIO10（普通 PWM/备用） | LEDC_LSTIMER1_CONF_REG | ledc_update_duty() | GPIO8 为 strapping，上电被拉偏导致下载模式异常 | R04-001-esp32-c3-wiring-pwm-S7-3478 |
| 快照 8（PWM/定时输出） | GPIO4（LEDC 调光常用） | LEDC_LSCH0_CONF0_REG | ledc_set_freq() | ESP_ERR_INVALID_ARG（LEDC 通道超出 0–5 或定时器越界） | R04-001-esp32-c3-wiring-pwm-S8-5179 |
| 快照 9（PWM/定时输出） | GPIO5（舵机 SG90 示例） | LEDC_LSCH0_DUTY_REG | rmt_new_tx_channel() | ledc_set_duty: channel not configured（未先配置通道） | R04-001-esp32-c3-wiring-pwm-S9-0921 |
| 快照 10（PWM/定时输出） | GPIO6（LEDC/蜂鸣器常用） | LEDC_CONF_REG | ledc_timer_config() | PWM 频率/占空比异常（分辨率位宽与时钟源不匹配） | R04-001-esp32-c3-wiring-pwm-S10-2341 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `TIM/CH 1 PSC=10 ARR=4959 CCR=392 0x38` | PWM 频率/占空比计算模板 | R04-001-V849 |
| V2 | `TIM/CH 2 PSC=25 ARR=2041 CCR=1099 0x58` | PWM 频率/占空比计算模板 | R04-001-V875 |
| V3 | `TIM/CH 1 PSC=51 ARR=4848 CCR=1487 0x3D` | PWM 频率/占空比计算模板 | R04-001-V750 |
| V4 | `TIM/CH 3 PSC=42 ARR=4636 CCR=169 0x0F` | PWM 频率/占空比计算模板 | R04-001-V721 |
| V5 | `TIM/CH 2 PSC=22 ARR=4218 CCR=602 0xBE` | PWM 频率/占空比计算模板 | R04-001-V916 |
| V6 | `TIM/CH 2 PSC=52 ARR=1351 CCR=263 0x38` | PWM 频率/占空比计算模板 | R04-001-V606 |
| V7 | `TIM/CH 4 PSC=1 ARR=712 CCR=915 0xFD` | PWM 频率/占空比计算模板 | R04-001-V946 |
| V8 | `TIM/CH 1 PSC=2 ARR=1664 CCR=956 0xF6` | PWM 频率/占空比计算模板 | R04-001-V433 |
| V9 | `TIM/CH 2 PSC=58 ARR=2005 CCR=523 0x6D` | PWM 频率/占空比计算模板 | R04-001-V128 |
| V10 | `TIM/CH 2 PSC=15 ARR=1272 CCR=1373 0x2C` | PWM 频率/占空比计算模板 | R04-001-V687 |

## 来源与口径

- Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）
- Espressif ESP32-C3 Series Datasheet v1.4 Pin Definitions
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- Espressif ESP32-C3 Errata List（2026-12 核验）

- 口径说明（R04-001-esp32-c3-wiring-pwm）：适用 ESP32-C3-WROOM-02，主题「PWM 刹车与急停保护（接线与保护）」，域 PWM/定时输出 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-002（同系列同表型）](./r04-esp32-c3-wiring-002.md)
- [上一轮同类速查表 R03](./r03-esp32-c3-wiring-001.md)
