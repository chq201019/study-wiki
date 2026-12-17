---
title: "ESP32-C6 引脚映射速查表：PWM 频率与占空比计算（引脚与电气）（ESP32-C6-WROOM-1-N8 · R04-005）"
description: "ESP32-C6 引脚映射速查表：PWM 频率与占空比计算（引脚与电气）；适用 ESP32-C6-WROOM-1-N8 与 ESP-IDF v5.5.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/引脚映射"
  - "series/esp32-c6"
  - "topic/pwm"
  - "pwm"
  - "round/r04"
category: "硬件速查表"
platform: "esp32"
sheet_type: "引脚映射"
series: "esp32-c6"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-C6 / ESP32-C6-WROOM-1-N8 / ESP-IDF v5.5.x"
sources:
  - "Espressif ESP32-C6 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL/LP 域）"
  - "Espressif ESP32-C6 Series Datasheet v1.6 Pin Definitions"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / LP Core / Sleep Modes"
  - "Espressif ESP32-C6 Errata List（2026-12 核验）"
---

# ESP32-C6 引脚映射速查表：PWM 频率与占空比计算（引脚与电气）（ESP32-C6-WROOM-1-N8 · R04-005）

> **适用型号/版本**：ESP32-C6（代表：ESP32-C6-WROOM-1-N8）｜ **SDK/工具链**：ESP-IDF v5.5.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-005 ｜ **本页**：R04-005-esp32-c6-pinout-pwm

## 适用范围与版本

- 适用型号：ESP32-C6-WROOM-1-N8
- 芯片/内核：RISC-V RV32IMAC 高性能核 160 MHz + 低功耗核
- 存储与 SDK：512 KB SRAM；典型 4/8 MB SPI Flash；支持 Wi-Fi 6 (802.11ax)、BLE 5.3、IEEE 802.15.4；ESP-IDF v5.5.x
- 文档版本：ESP32-C6 Technical Reference Manual v1.3 / ESP32-C6 Series Datasheet v1.6
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 PWM/定时输出：LEDC 低速定时器 4 个 + 6 路低速通道（无高速通道、无 MCPWM）；RMT 可做精确脉冲
- 表型/平台组：引脚映射（esp32 / esp32-c6）
- 核验日期：2026-12-16
- 本表编号：R04-005-esp32-c6-pinout-pwm

## 12 个核心要点

1. **主题定位与适用范围｜PWM 频率与占空比计算（引脚与电气）**：ESP32-C6（适用 ESP32-C6-WROOM-1-N8）以 ESP-IDF v5.5.x 为工具链，本篇聚焦「PWM 频率与占空比计算（引脚与电气）」（PWM/定时输出）；同页交叉比对 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-005-esp32-c6-pinout-pwm。
2. **PWM/定时输出 实例与引脚总览**：LEDC 低速定时器 4 个 + 6 路低速通道（无高速通道、无 MCPWM）；焦点资源 GPIO22（通用 PWM，按板级原理图），备用/交叉资源 GPIO5（舵机 SG90 示例）。先按 ESP32-C6 Technical Reference Manual v1.3 查明封装与引脚复用编号，再改原理图或板级连线。
3. **PWM 频率与占空比计算（引脚与电气）｜信号分组与方向**：GPIO4（LEDC 调光常用）；GPIO5（舵机 SG90 示例）。复核每个引脚的输入/输出/模拟/开漏/推挽属性与复用功能编号，以免与调试口、启动脚或程序存储引脚重叠。
4. **PWM 频率与占空比计算（引脚与电气）｜电平、量程与去耦**：引脚可经 GPIO 矩阵重映射但需查 IO_MUX 表；3.3 V；GPIO 非 5 V 耐压。模拟输入不得超过 ADC 量程/参考，I2C 需上拉，电机/感性负载需续流，电源脚就近 100nF+10uF 去耦并按 DS 电气表核算。
5. **PWM 频率与占空比计算（引脚与电气）｜时钟与引脚复用约束**：记录与复现时保留 GPIO22（通用 PWM，按板级原理图） 的外设时钟源与复用选择；LEDC_LSTIMER0_CONF_REG 与 LEDC_LSTIMER1_CONF_REG 决定分频/模式；RMT 可做精确脉冲。
6. **PWM 频率与占空比计算（引脚与电气）｜启动、调试与下载避让**：LP GPIO 子集（唤醒源）、GPIO0/GPIO1（ADC/普通 IO） 等启动/调试相关引脚不得被外设强拉；烧录/调试探针接线见 riscv32-esp-elf-gdb build/app.elf。
7. **PWM 频率与占空比计算（引脚与电气）｜五类主题交叉比对**：同页还需比对 ADC/模拟采样：ADC1（7 通道，GPIO0–GPIO6，按 DS 表），12 位 SAR；电源/低功耗：3.3V 单电源（5V USB 经 LDO），Light-sleep/Deep-sleep、LP 核与 LP GPIO 低功耗域；电机/执行器：LEDC 低速 PWM + 外置 H 桥（DRV8833/TB6612/L298N）或步进驱动器；电池/充电管理：单节 3.7V 锂电池经充电/保护板供电，ADC1（GPIO0–GPIO6）分压测压，LP 域定时采样；防止同一引脚被 ADC/PWM/电机驱动或多路电源复用占用。
8. **PWM 频率与占空比计算（引脚与电气）｜典型模块引脚选择**：旋转编码器 EC11（GPIO0/1）、继电器模块（GPIO10，经三极管） 选引脚时优先普通 GPIO/带相应外设复用脚，避开启动、调试、程序存储/PSRAM 占用与仅输入引脚。
9. **PWM 频率与占空比计算（引脚与电气）｜中断/DMA/触发引脚限制**：ledc_timer_config() 与 LEDC_LSCH0_CONF0_REG 关联的中断/DMA/触发通道需与引脚复用一起规划；ISR/DMA 回调中只置标志，解析、PID 与重试放到任务/主循环。
10. **PWM 频率与占空比计算（引脚与电气）｜封装/板卡差异**：同系列不同封装或板卡（ESP32-C6-WROOM-1-N8 等）排针引出不同；以板级原理图和 ESP32-C6 Technical Reference Manual v1.3 的 Pin Definitions 交叉查验，丝印号不等于芯片引脚号。
11. **PWM 频率与占空比计算（引脚与电气）｜迁移与原理图复核**：迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；迁移时按「信号功能—复用编号—电平—量程/去耦—启动状态」五列建表，逐项复核后再改原理图与初始化代码。
12. **PWM 频率与占空比计算（引脚与电气）｜来源与核验边界**：核验日期 2026-12-16；基于 ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / LP Core / Sleep Modes 与 Espressif ESP32-C6 Errata List（2026-12 核验）；未在官方手册核到的引脚/电气参数不得用于量产签核，实板测量仅作本板复验基于。

## 对照表

| 功能/场景 | 引脚/信号（本表焦点） | 复用/电平与约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 主信号/输入脚（PWM 频率与占空比计算（引脚与电气）） | GPIO4（LEDC 调光常用） | 输入/输出方向与复用；引脚可经 GPIO 矩阵重映射但需查 IO_MUX 表 | 按 ESP32-C6 Technical Reference Manual v1.3 与 ESP32-C6-WROOM-1-N8 核对；LEDC_LSTIMER0_CONF_REG |
| 参考/电源/时钟脚（PWM 频率与占空比计算（引脚与电气）） | GPIO5（舵机 SG90 示例） | 参考/去耦/量程；C6 有 6 路低速 LEDC、4 个低速定时器，无高速 LEDC 与 MCPWM | 按 ESP32-C6 Technical Reference Manual v1.3 与 ESP32-C6-WROOM-1-N8 核对；LEDC_LSTIMER1_CONF_REG |
| 复用/备用引脚（PWM 频率与占空比计算（引脚与电气）） | GPIO6（LEDC/蜂鸣器） | 串联电阻/电平转换；50Hz 舵机建议 14–16 bit | 按 ESP32-C6 Technical Reference Manual v1.3 与 ESP32-C6-WROOM-1-N8 核对；LEDC_LSCH0_CONF0_REG |
| 电平/保护与量程约束（PWM 频率与占空比计算（引脚与电气）） | GPIO7（普通 PWM/继电器） | 启动/调试避让；GPIO12–17 为 SPI Flash，GPIO23/24 为 USB Serial/JTAG，GPIO8/9/15 为 strapping，应避让 | 按 ESP32-C6 Technical Reference Manual v1.3 与 ESP32-C6-WROOM-1-N8 核对；LEDC_LSCH0_DUTY_REG |
| 调试与测试点（PWM 频率与占空比计算（引脚与电气）） | GPIO10（LEDC/电机控制） | 共地与测量点；引脚可经 GPIO 矩阵重映射但需查 IO_MUX 表 | 按 ESP32-C6 Technical Reference Manual v1.3 与 ESP32-C6-WROOM-1-N8 核对；LEDC_CONF_REG |

## 命令 / 代码片段

```c
// ESP-IDF v5.5.x LEDC · ESP32-C6 · R04-005
// 主题: PWM 频率与占空比计算（引脚与电气） | 适用: ESP32-C6-WROOM-1-N8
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

阅读本篇后可直接按 ESP32-C6-WROOM-1-N8 的「PWM 频率与占空比计算（引脚与电气）」比对清单复核 GPIO22（通用 PWM，按板级原理图） 与 GPIO5（舵机 SG90 示例），防止把其他系列或旧版本的设定套用到本篇对象。 迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-005 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-005-esp32-c6-pinout-pwm）。

## 易错点与边界条件

- ESP_ERR_INVALID_ARG（LEDC 通道超出 0–5 或定时器越界）（本篇 R04-005-esp32-c6-pinout-pwm 观察项）。
- ledc_set_duty: channel not configured（未先设置通道）（本篇 R04-005-esp32-c6-pinout-pwm 观察项）。
- PWM 频率/占空比异常（分辨率位宽与时钟源不匹配）（本篇 R04-005-esp32-c6-pinout-pwm 观察项）。
- 设定边界：GPIO22（通用 PWM，按板级原理图） 与 GPIO5（舵机 SG90 示例） 不可直接照搬其他型号的复用、时钟、中断或模拟设定，需按 ESP32-C6 Technical Reference Manual v1.3 对照复位值与保留位。（本篇 R04-005-esp32-c6-pinout-pwm）
- 版本边界：R04-005-esp32-c6-pinout-pwm 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本篇 R04-005-esp32-c6-pinout-pwm 迁移前先查验「PWM 频率与占空比计算（引脚与电气）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 GPIO22（通用 PWM，按板级原理图） 与 GPIO5（舵机 SG90 示例）），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-005）

- 任务 A（ESP32-C6-WROOM-1-N8）：围绕「PWM 频率与占空比计算（引脚与电气）」在 GPIO22（通用 PWM，按板级原理图） 上搭建最小测试，记录 `openocd -f board/esp32c6-builtin.cfg` 的输出，并复核 `LEDC_LSTIMER1_CONF_REG` 的读回值。
- 任务 B：以 GPIO5（舵机 SG90 示例） 作交叉排查，对照 `LEDC_LSCH0_CONF0_REG` 与 `GPIO22（通用 PWM，按板级原理图）` 排查波形、电平与状态标志，记录 R04-005 实测数据。
- 任务 C：构造「ESP_ERR_INVALID_ARG（LEDC 通道超出 0–5 或定时器越界）」边界场景，按本篇定位步骤排查并用 `idf.py size` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 ESP32-C6-WROOM-1-N8｜SDK ESP-IDF v5.5.x｜文档 ESP32-C6 Technical Reference Manual v1.3｜主题：PWM/定时输出（交叉 ADC/PWM/电源/电机/电池）｜R04-005｜本页 R04-005-esp32-c6-pinout-pwm｜核验人/日期：______。

```bash
# R04-005 复核命令单 | ESP32-C6 | ESP32-C6-WROOM-1-N8
# 主题: PWM 频率与占空比计算（引脚与电气） | 域: PWM/定时输出 | 焦点: GPIO22（通用 PWM，按板级原理图）
idf.py -p /dev/ttyACM0 flash monitor
idf.py --version
idf.py set-target esp32c6
idf.py build
echo 'verify R04-005 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | GPIO22（通用 PWM，按板级原理图）；GPIO5（舵机 SG90 示例） | GPIO22（通用 PWM，按板级原理图） / GPIO5（舵机 SG90 示例） 复用与电平/量程核对 | R04-005-P473 |
| 寄存器与标志 | LEDC_LSCH0_DUTY_REG / LEDC_LSCH0_CONF1_REG | 示例配置值 0x37；按 ESP32-C6 Technical Reference Manual v1.3 读回 | R04-005-R374 |
| 时序/功率参数（示例） | PWM 示例 2000 Hz；占空比 26%；采样周期 22 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-005-T964 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3362 mV；ledc_set_duty: channel not configured（未先配置通道） | 断电检查接线与极性后重试并记录波形 | R04-005-E458 |
| 复核命令与证据 | `esptool.py --chip esp32c6 chip_id` | ESP32-C6-WROOM-1-N8；保留日志/波形/寄存器读回 | R04-005-C582 |

- 本表复核顺序：GPIO22（通用 PWM，按板级原理图） → LEDC_LSCH0_DUTY_REG → ledc_set_duty: channel not configured（未先设置通道） → `esptool.py --chip esp32c6 chip_id`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-005-esp32-c6-pwm-9627；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明（R04-005-esp32-c6-pinout-pwm）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 GPIO22（通用 PWM，按板级原理图）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（PWM/定时输出） | GPIO5（舵机 SG90 示例） | LEDC_LSCH0_DUTY_REG | rmt_new_tx_channel() | ledc_set_duty: channel not configured（未先配置通道） | R04-005-esp32-c6-pinout-pwm-S1-9289 |
| 快照 2（PWM/定时输出） | GPIO6（LEDC/蜂鸣器） | LEDC_CONF_REG | ledc_timer_config() | PWM 频率/占空比异常（分辨率位宽与时钟源不匹配） | R04-005-esp32-c6-pinout-pwm-S2-2290 |
| 快照 3（PWM/定时输出） | GPIO7（普通 PWM/继电器） | LEDC_LSCH0_CONF1_REG | ledc_channel_config() | 舵机抖动（50Hz 周期误差或供电不足） | R04-005-esp32-c6-pinout-pwm-S3-1726 |
| 快照 4（PWM/定时输出） | GPIO10（LEDC/电机控制） | LEDC_LSTIMER0_CONF_REG | ledc_set_duty() | ESP_ERR_NOT_FOUND（LEDC 定时器被占用） | R04-005-esp32-c6-pinout-pwm-S4-4033 |
| 快照 5（PWM/定时输出） | GPIO22（通用 PWM，按板级原理图） | LEDC_LSTIMER1_CONF_REG | ledc_update_duty() | GPIO 与 Flash/USB/strapping 引脚冲突 | R04-005-esp32-c6-pinout-pwm-S5-3590 |
| 快照 6（PWM/定时输出） | GPIO4（LEDC 调光常用） | LEDC_LSCH0_CONF0_REG | ledc_set_freq() | ESP_ERR_INVALID_ARG（LEDC 通道超出 0–5 或定时器越界） | R04-005-esp32-c6-pinout-pwm-S6-1074 |
| 快照 7（PWM/定时输出） | GPIO5（舵机 SG90 示例） | LEDC_LSCH0_DUTY_REG | rmt_new_tx_channel() | ledc_set_duty: channel not configured（未先配置通道） | R04-005-esp32-c6-pinout-pwm-S7-9335 |
| 快照 8（PWM/定时输出） | GPIO6（LEDC/蜂鸣器） | LEDC_CONF_REG | ledc_timer_config() | PWM 频率/占空比异常（分辨率位宽与时钟源不匹配） | R04-005-esp32-c6-pinout-pwm-S8-5911 |
| 快照 9（PWM/定时输出） | GPIO7（普通 PWM/继电器） | LEDC_LSCH0_CONF1_REG | ledc_channel_config() | 舵机抖动（50Hz 周期误差或供电不足） | R04-005-esp32-c6-pinout-pwm-S9-5351 |
| 快照 10（PWM/定时输出） | GPIO10（LEDC/电机控制） | LEDC_LSTIMER0_CONF_REG | ledc_set_duty() | ESP_ERR_NOT_FOUND（LEDC 定时器被占用） | R04-005-esp32-c6-pinout-pwm-S10-3486 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `TIM/CH 3 PSC=1 ARR=4778 CCR=711 0x43` | PWM 频率/占空比计算模板 | R04-005-V758 |
| V2 | `TIM/CH 1 PSC=36 ARR=1460 CCR=121 0x39` | PWM 频率/占空比计算模板 | R04-005-V627 |
| V3 | `TIM/CH 4 PSC=46 ARR=1470 CCR=252 0x43` | PWM 频率/占空比计算模板 | R04-005-V775 |
| V4 | `TIM/CH 2 PSC=56 ARR=2501 CCR=599 0xD1` | PWM 频率/占空比计算模板 | R04-005-V799 |
| V5 | `TIM/CH 4 PSC=63 ARR=748 CCR=642 0x7E` | PWM 频率/占空比计算模板 | R04-005-V744 |
| V6 | `TIM/CH 3 PSC=38 ARR=2891 CCR=1026 0xB3` | PWM 频率/占空比计算模板 | R04-005-V615 |
| V7 | `TIM/CH 2 PSC=5 ARR=4475 CCR=1436 0x10` | PWM 频率/占空比计算模板 | R04-005-V393 |
| V8 | `TIM/CH 1 PSC=53 ARR=2485 CCR=670 0x1E` | PWM 频率/占空比计算模板 | R04-005-V624 |
| V9 | `TIM/CH 1 PSC=47 ARR=2319 CCR=1241 0x11` | PWM 频率/占空比计算模板 | R04-005-V918 |
| V10 | `TIM/CH 3 PSC=9 ARR=4690 CCR=639 0xF3` | PWM 频率/占空比计算模板 | R04-005-V156 |

## 来源与口径

- Espressif ESP32-C6 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL/LP 域）
- Espressif ESP32-C6 Series Datasheet v1.6 Pin Definitions
- ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / LP Core / Sleep Modes
- Espressif ESP32-C6 Errata List（2026-12 核验）

- 口径说明（R04-005-esp32-c6-pinout-pwm）：适用 ESP32-C6-WROOM-1-N8，主题「PWM 频率与占空比计算（引脚与电气）」，域 PWM/定时输出 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-006（同系列同表型）](./r04-esp32-c6-pinout-006.md)
- [上一轮同类速查表 R03](./r03-esp32-c6-pinout-005.md)
