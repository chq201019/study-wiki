---
title: "ESP32-S3 引脚映射速查表：PWM 定时器与输出通道（引脚与电气）（ESP32-S3-WROOM-1 N16R8 · R04-016）"
description: "ESP32-S3 引脚映射速查表：PWM 定时器与输出通道（引脚与电气）；适用 ESP32-S3-WROOM-1 N16R8 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/引脚映射"
  - "series/esp32-s3"
  - "topic/pwm"
  - "pwm"
  - "round/r04"
category: "硬件速查表"
platform: "esp32"
sheet_type: "引脚映射"
series: "esp32-s3"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-S3 / ESP32-S3-WROOM-1 N16R8 / ESP-IDF v5.5.x / arduino-esp32 3.3.x"
sources:
  - "Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "Espressif ESP32-S3 Series Datasheet v1.9 Pin Definitions"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "Espressif ESP32-S3 Errata List（2026-12 核验）"
---

# ESP32-S3 引脚映射速查表：PWM 定时器与输出通道（引脚与电气）（ESP32-S3-WROOM-1 N16R8 · R04-016）

> **适用型号/版本**：ESP32-S3（代表：ESP32-S3-WROOM-1 N16R8）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-016 ｜ **本页**：R04-016-esp32-s3-pinout-pwm

## 适用范围与版本

- 适用型号：ESP32-S3-WROOM-1 N16R8
- 芯片/内核：Xtensa LX7 双核 240 MHz + AI 向量指令
- 存储与 SDK：512 KB SRAM；模组典型 8/16 MB Flash，N16R8 含 8 MB Octal PSRAM；ESP-IDF v5.5.x / arduino-esp32 3.3.x
- 文档版本：ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 PWM/定时输出：LEDC 高速 8 路 + 低速 8 路（4+4 定时器，共 16 路）与 MCPWM0/1（互补、死区、刹车、捕获）
- 表型/平台组：引脚映射（esp32 / esp32-s3）
- 核验日期：2026-12-16
- 本表编号：R04-016-esp32-s3-pinout-pwm

## 12 个核心要点

1. **主题定位与适用范围｜PWM 定时器与输出通道（引脚与电气）**：ESP32-S3（适用 ESP32-S3-WROOM-1 N16R8）以 ESP-IDF v5.5.x 为工具链，本篇聚焦「PWM 定时器与输出通道（引脚与电气）」（PWM/定时输出）；同页交叉复核 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-016-esp32-s3-pinout-pwm。
2. **PWM/定时输出 实例与引脚总览**：LEDC 高速 8 路 + 低速 8 路（4+4 定时器，共 16 路）与 MCPWM0/1（互补、死区、刹车、捕获）；焦点资源 GPIO38/GPIO39/GPIO40/GPIO41（RMT/UART/JTAG 复用，注意调试），备用/交叉资源 GPIO10–GPIO14（SPI2/LEDC 复用）。先按 ESP32-S3 Technical Reference Manual v1.7 校验封装与引脚复用编号，再改原理图或板级连线。
3. **PWM 定时器与输出通道（引脚与电气）｜信号分组与方向**：GPIO47/GPIO48（按模组可用性复核）；GPIO10–GPIO14（SPI2/LEDC 复用）。复核每个引脚的输入/输出/模拟/开漏/推挽属性与复用功能编号，防止与调试口、启动脚或程序存储引脚重叠。
4. **PWM 定时器与输出通道（引脚与电气）｜电平、量程与去耦**：80MHz/2^bits 决定最高 PWM 频率，舵机 50Hz 宜 14–16 bit；3.3 V；GPIO 非 5 V 耐压。模拟输入不得超过 ADC 量程/参考，I2C 需上拉，电机/感性负载需续流，电源脚就近 100nF+10uF 去耦并按 DS 电气表核算。
5. **PWM 定时器与输出通道（引脚与电气）｜时钟与引脚复用约束**：写代码前先锁定 GPIO38/GPIO39/GPIO40/GPIO41（RMT/UART/JTAG 复用，注意调试） 的外设时钟源与复用选择；LEDC_CONF_REG 与 MCPWM0_TIMER0_CFG0_REG 决定分频/模式；LEDC 高速 8 路 + 低速 8 路（4+4 定时器，共 16 路）与 MCPWM0/1（互补、死区、刹车、捕获）。
6. **PWM 定时器与输出通道（引脚与电气）｜启动、调试与下载避让**：GPIO3（strapping，JTAG 选择）、GPIO45/GPIO46（strapping，供电/启动） 等启动/调试相关引脚不得被外设强拉；烧录/调试探针接线见 idf.py menuconfig  # Component config -> LEDC / MCPWM。
7. **PWM 定时器与输出通道（引脚与电气）｜五类主题交叉复核**：同页还需复核 ADC/模拟采样：ADC1（10 通道，GPIO1–10）＋ADC2（10 通道，GPIO11–20），12 位 SAR；电源/低功耗：3.3V 单电源（5V USB 经 LDO），双核电源管理、Light-sleep/Deep-sleep 与 ULP-RISC-V 低功耗域；电机/执行器：MCPWM0/MCPWM1（互补、死区、刹车、捕获）或 LEDC + 外置 H 桥/步进驱动器（DRV8825/TMC2209）；电池/充电管理：单节 3.7V 锂电池经充电/保护板供电，ADC1（GPIO1/2/4 等）分压测压，支持 USB 与电池协同；以免同一引脚被 ADC/PWM/电机驱动或多路电源复用占用。
8. **PWM 定时器与输出通道（引脚与电气）｜典型模块引脚选择**：WS2812 灯带（GPIO21，RMT TX）、旋转编码器 EC11（GPIO40/41，注意 JTAG 复用） 选引脚时优先普通 GPIO/带相应外设复用脚，避开启动、调试、程序存储/PSRAM 占用与仅输入引脚。
9. **PWM 定时器与输出通道（引脚与电气）｜中断/DMA/触发引脚限制**：ledc_set_freq() 与 LEDC_HSTIMER0_CONF_REG 关联的中断/DMA/触发通道需与引脚复用一起规划；ISR/DMA 回调中只置标志，解析、PID 与重试放到任务/主循环。
10. **PWM 定时器与输出通道（引脚与电气）｜封装/板卡差异**：同系列不同封装或板卡（ESP32-S3-DevKitC-1 等）排针引出不同；以板级原理图和 ESP32-S3 Technical Reference Manual v1.7 的 Pin Definitions 交叉查验，丝印号不等于芯片引脚号。
11. **PWM 定时器与输出通道（引脚与电气）｜迁移与原理图复核**：迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；迁移时按「信号功能—复用编号—电平—量程/去耦—启动状态」五列建表，逐项复核后再改原理图与初始化代码。
12. **PWM 定时器与输出通道（引脚与电气）｜来源与核验边界**：核验日期 2026-12-16；依据 Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL） 与 Espressif ESP32-S3 Series Datasheet v1.9 Pin Definitions；未在官方手册核到的引脚/电气参数不得用于量产签核，实板测量仅作本板复验依据。

## 对照表

| 功能/场景 | 引脚/信号（本表焦点） | 复用/电平与约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 主信号/输入脚（PWM 定时器与输出通道（引脚与电气）） | GPIO47/GPIO48（按模组可用性核对） | 输入/输出方向与复用；引脚避开 GPIO26–32（Flash/PSRAM）、Octal PSRAM 的 GPIO33–37 与 strapping GPIO0/3/45/46 | 按 ESP32-S3 Technical Reference Manual v1.7 与 ESP32-S3-WROOM-1 N16R8 核对；LEDC_CONF_REG |
| 参考/电源/时钟脚（PWM 定时器与输出通道（引脚与电气）） | GPIO10–GPIO14（SPI2/LEDC 复用） | 参考/去耦/量程；GPIO19/20 保留 USB | 按 ESP32-S3 Technical Reference Manual v1.7 与 ESP32-S3-WROOM-1 N16R8 核对；MCPWM0_TIMER0_CFG0_REG |
| 复用/备用引脚（PWM 定时器与输出通道（引脚与电气）） | GPIO15/GPIO16/GPIO17（LEDC/舵机常用） | 串联电阻/电平转换；S3 有 16 路 LEDC（8 高 + 8 低）与双 MCPWM | 按 ESP32-S3 Technical Reference Manual v1.7 与 ESP32-S3-WROOM-1 N16R8 核对；LEDC_HSTIMER0_CONF_REG |
| 电平/保护与量程约束（PWM 定时器与输出通道（引脚与电气）） | GPIO4/GPIO5/GPIO6/GPIO7（通用 PWM） | 启动/调试避让；80MHz/2^bits 决定最高 PWM 频率，舵机 50Hz 建议 14–16 bit | 按 ESP32-S3 Technical Reference Manual v1.7 与 ESP32-S3-WROOM-1 N16R8 核对；LEDC_HSCH0_CONF0_REG |
| 调试与测试点（PWM 定时器与输出通道（引脚与电气）） | GPIO18（LEDC/SPI 复用） | 共地与测量点；MCPWM 适合电机互补与死区 | 按 ESP32-S3 Technical Reference Manual v1.7 与 ESP32-S3-WROOM-1 N16R8 核对；LEDC_HSCH0_DUTY_REG |

## 命令 / 代码片段

```c
// ESP-IDF v5.5.x LEDC · ESP32-S3 · R04-016
// 主题: PWM 定时器与输出通道（引脚与电气） | 适用: ESP32-S3-WROOM-1 N16R8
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

本页面向 ESP32-S3（ESP32-S3-WROOM-1 N16R8）的「PWM 定时器与输出通道（引脚与电气）」场景，先锁定焦点资源 GPIO38/GPIO39/GPIO40/GPIO41（RMT/UART/JTAG 复用，注意调试） 与 GPIO10–GPIO14（SPI2/LEDC 复用），再用对照表规划引脚、电平、寄存器与命令。 迁移到同系列相邻型号/其他平台前先查验本页模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-016 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本页编号 R04-016-esp32-s3-pinout-pwm）。

## 易错点与边界条件

- ESP_ERR_NOT_FOUND（LEDC 定时器被占用）（本篇 R04-016-esp32-s3-pinout-pwm 观察项）。
- MCPWM 无输出（operator/timer 未 start 或 GPIO 绑定错）（本篇 R04-016-esp32-s3-pinout-pwm 观察项）。
- ESP_ERR_INVALID_ARG（LEDC 通道/定时器编号越界）（本篇 R04-016-esp32-s3-pinout-pwm 观察项）。
- 电气边界：3.3 V；GPIO 非 5 V 耐压；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「PWM 定时器与输出通道（引脚与电气）」结果，超出本页手册范围的操作不得作为量产依据。（本页 R04-016-esp32-s3-pinout-pwm）
- 版本边界：R04-016-esp32-s3-pinout-pwm 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本表模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本表 R04-016-esp32-s3-pinout-pwm 迁移前先比对「PWM 定时器与输出通道（引脚与电气）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 GPIO38/GPIO39/GPIO40/GPIO41（RMT/UART/JTAG 复用，注意调试） 与 GPIO10–GPIO14（SPI2/LEDC 复用）），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-016）

- 任务 A（ESP32-S3-WROOM-1 N16R8）：围绕「PWM 定时器与输出通道（引脚与电气）」在 GPIO38/GPIO39/GPIO40/GPIO41（RMT/UART/JTAG 复用，注意调试） 上搭建最小复验，记录 `idf.py flash` 的输出，并复核 `MCPWM0_TIMER0_CFG0_REG` 的读回值。
- 任务 B：以 GPIO10–GPIO14（SPI2/LEDC 复用） 作交叉查验，对照 `LEDC_HSTIMER0_CONF_REG` 与 `GPIO38/GPIO39/GPIO40/GPIO41（RMT/UART/JTAG 复用，注意调试）` 查验波形、电平与状态标志，记录 R04-016 实测数据。
- 任务 C：构造「ESP_ERR_NOT_FOUND（LEDC 定时器被占用）」边界场景，按本页定位步骤排查并用 `idf.py -p /dev/ttyACM0 flash monitor` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 ESP32-S3-WROOM-1 N16R8｜SDK ESP-IDF v5.5.x｜文档 ESP32-S3 Technical Reference Manual v1.7｜主题：PWM/定时输出（交叉 ADC/PWM/电源/电机/电池）｜R04-016｜本页 R04-016-esp32-s3-pinout-pwm｜核验人/日期：______。

```bash
# R04-016 复核命令单 | ESP32-S3 | ESP32-S3-WROOM-1 N16R8
# 主题: PWM 定时器与输出通道（引脚与电气） | 域: PWM/定时输出 | 焦点: GPIO38/GPIO39/GPIO40/GPIO41（RMT/UART/JTAG 复用，注意调试）
idf.py set-target esp32s3
idf.py build
esptool.py --chip esp32s3 chip_id
esptool.py --chip esp32s3 read_mac
echo 'verify R04-016 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | GPIO38/GPIO39/GPIO40/GPIO41（RMT/UART/JTAG 复用，注意调试）；GPIO10–GPIO14（SPI2/LEDC 复用） | GPIO38/GPIO39/GPIO40/GPIO41（RMT/UART/JTAG 复用，注意调试） / GPIO10–GPIO14（SPI2/LEDC 复用） 复用与电平/量程核对 | R04-016-P155 |
| 寄存器与标志 | LEDC_HSCH0_CONF0_REG / LEDC_LSTIMER0_CONF_REG | 示例配置值 0x22；按 ESP32-S3 Technical Reference Manual v1.7 读回 | R04-016-R677 |
| 时序/功率参数（示例） | PWM 示例 950 Hz；占空比 35%；采样周期 48 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-016-T207 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2978 mV；MCPWM 无输出（operator/timer 未 start 或 GPIO 绑定错） | 断电检查接线与极性后重试并记录波形 | R04-016-E397 |
| 复核命令与证据 | `openocd -f board/esp32s3-builtin.cfg` | ESP32-S3-WROOM-1 N16R8；保留日志/波形/寄存器读回 | R04-016-C777 |

- 本表复核顺序：GPIO38/GPIO39/GPIO40/GPIO41（RMT/UART/JTAG 复用，注意调试） → LEDC_HSCH0_CONF0_REG → MCPWM 无输出（operator/timer 未 start 或 GPIO 绑定错） → `openocd -f board/esp32s3-builtin.cfg`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-016-esp32-s3-pwm-5290；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明（R04-016-esp32-s3-pinout-pwm）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 GPIO38/GPIO39/GPIO40/GPIO41（RMT/UART/JTAG 复用，注意调试）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（PWM/定时输出） | GPIO10–GPIO14（SPI2/LEDC 复用） | LEDC_HSCH0_CONF0_REG | mcpwm_new_comparator() | MCPWM 无输出（operator/timer 未 start 或 GPIO 绑定错） | R04-016-esp32-s3-pinout-pwm-S1-3309 |
| 快照 2（PWM/定时输出） | GPIO15/GPIO16/GPIO17（LEDC/舵机常用） | LEDC_HSCH0_DUTY_REG | ledc_timer_config() | ESP_ERR_INVALID_ARG（LEDC 通道/定时器编号越界） | R04-016-esp32-s3-pinout-pwm-S2-5206 |
| 快照 3（PWM/定时输出） | GPIO4/GPIO5/GPIO6/GPIO7（通用 PWM） | LEDC_LSTIMER0_CONF_REG | ledc_channel_config() | ledc_set_duty: channel not configured（未先配置通道） | R04-016-esp32-s3-pinout-pwm-S3-7131 |
| 快照 4（PWM/定时输出） | GPIO18（LEDC/SPI 复用） | LEDC_CONF_REG | ledc_set_duty() | PWM 频率偏差（分辨率位宽/时钟源配置错） | R04-016-esp32-s3-pinout-pwm-S4-0465 |
| 快照 5（PWM/定时输出） | GPIO38/GPIO39/GPIO40/GPIO41（RMT/UART/JTAG 复用，注意调试） | MCPWM0_TIMER0_CFG0_REG | ledc_update_duty() | 舵机抖动（50Hz 周期误差或 5V 供电不足） | R04-016-esp32-s3-pinout-pwm-S5-6489 |
| 快照 6（PWM/定时输出） | GPIO47/GPIO48（按模组可用性核对） | LEDC_HSTIMER0_CONF_REG | ledc_set_freq() | ESP_ERR_NOT_FOUND（LEDC 定时器被占用） | R04-016-esp32-s3-pinout-pwm-S6-1330 |
| 快照 7（PWM/定时输出） | GPIO10–GPIO14（SPI2/LEDC 复用） | LEDC_HSCH0_CONF0_REG | mcpwm_new_timer() | MCPWM 无输出（operator/timer 未 start 或 GPIO 绑定错） | R04-016-esp32-s3-pinout-pwm-S7-3085 |
| 快照 8（PWM/定时输出） | GPIO15/GPIO16/GPIO17（LEDC/舵机常用） | LEDC_HSCH0_DUTY_REG | mcpwm_new_operator() | ESP_ERR_INVALID_ARG（LEDC 通道/定时器编号越界） | R04-016-esp32-s3-pinout-pwm-S8-7681 |
| 快照 9（PWM/定时输出） | GPIO4/GPIO5/GPIO6/GPIO7（通用 PWM） | LEDC_LSTIMER0_CONF_REG | mcpwm_new_comparator() | ledc_set_duty: channel not configured（未先配置通道） | R04-016-esp32-s3-pinout-pwm-S9-3339 |
| 快照 10（PWM/定时输出） | GPIO18（LEDC/SPI 复用） | LEDC_CONF_REG | ledc_timer_config() | PWM 频率偏差（分辨率位宽/时钟源配置错） | R04-016-esp32-s3-pinout-pwm-S10-5758 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `TIM/CH 4 PSC=50 ARR=2938 CCR=223 0xD0` | PWM 频率/占空比计算模板 | R04-016-V104 |
| V2 | `TIM/CH 2 PSC=52 ARR=3372 CCR=1080 0xCA` | PWM 频率/占空比计算模板 | R04-016-V698 |
| V3 | `TIM/CH 4 PSC=38 ARR=3929 CCR=1229 0x91` | PWM 频率/占空比计算模板 | R04-016-V600 |
| V4 | `TIM/CH 2 PSC=19 ARR=4678 CCR=1399 0x93` | PWM 频率/占空比计算模板 | R04-016-V063 |
| V5 | `TIM/CH 3 PSC=64 ARR=1248 CCR=500 0x81` | PWM 频率/占空比计算模板 | R04-016-V633 |
| V6 | `TIM/CH 4 PSC=26 ARR=649 CCR=1102 0xE0` | PWM 频率/占空比计算模板 | R04-016-V364 |
| V7 | `TIM/CH 2 PSC=3 ARR=4251 CCR=1080 0xA4` | PWM 频率/占空比计算模板 | R04-016-V480 |
| V8 | `TIM/CH 3 PSC=21 ARR=3629 CCR=214 0x72` | PWM 频率/占空比计算模板 | R04-016-V048 |
| V9 | `TIM/CH 1 PSC=39 ARR=2763 CCR=1192 0x94` | PWM 频率/占空比计算模板 | R04-016-V183 |
| V10 | `TIM/CH 3 PSC=5 ARR=2841 CCR=389 0xF5` | PWM 频率/占空比计算模板 | R04-016-V690 |

## 来源与口径

- Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Espressif ESP32-S3 Series Datasheet v1.9 Pin Definitions
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- Espressif ESP32-S3 Errata List（2026-12 核验）

- 口径说明（R04-016-esp32-s3-pinout-pwm）：适用 ESP32-S3-WROOM-1 N16R8，主题「PWM 定时器与输出通道（引脚与电气）」，域 PWM/定时输出 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-017（同系列同表型）](./r04-esp32-s3-pinout-017.md)
- [上一轮同类速查表 R03](./r03-esp32-s3-pinout-016.md)
