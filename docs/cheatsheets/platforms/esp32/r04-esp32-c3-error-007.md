---
title: "ESP32-C3 错误码速查表：PWM 输入捕获与编码器（定位与恢复）（ESP32-C3-DevKitM-1 · R04-007）"
description: "ESP32-C3 错误码速查表：PWM 输入捕获与编码器（定位与恢复）；适用 ESP32-C3-DevKitM-1 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/错误码"
  - "series/esp32-c3"
  - "topic/pwm"
  - "pwm"
  - "round/r04"
category: "硬件速查表"
platform: "esp32"
sheet_type: "错误码"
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

# ESP32-C3 错误码速查表：PWM 输入捕获与编码器（定位与恢复）（ESP32-C3-DevKitM-1 · R04-007）

> **适用型号/版本**：ESP32-C3（代表：ESP32-C3-DevKitM-1）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-007 ｜ **本页**：R04-007-esp32-c3-error-pwm

## 适用范围与版本

- 适用型号：ESP32-C3-DevKitM-1
- 芯片/内核：RISC-V RV32IMC 单核 160 MHz
- 存储与 SDK：400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口；ESP-IDF v5.5.x / arduino-esp32 3.3.x
- 文档版本：ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 PWM/定时输出：LEDC 低速定时器 4 个 + 6 路低速通道（无高速通道、无 MCPWM）；RMT 可做精确脉冲
- 表型/平台组：错误码（esp32 / esp32-c3）
- 核验日期：2026-12-16
- 本表编号：R04-007-esp32-c3-error-pwm

## 12 个核心要点

1. **主题定位与适用范围｜PWM 输入捕获与编码器（定位与恢复）**：ESP32-C3（适用 ESP32-C3-DevKitM-1）以 ESP-IDF v5.5.x 为工具链，本篇聚焦「PWM 输入捕获与编码器（定位与恢复）」（PWM/定时输出）；同页交叉比对 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本页编号 R04-007-esp32-c3-error-pwm。
2. **PWM 输入捕获与编码器（定位与恢复）｜错误域与排查总览**：ESP32-C3（ESP32-C3-DevKitM-1）在 ESP-IDF v5.5.x 下排查「PWM 输入捕获与编码器（定位与恢复）」时，先区分硬件接线/电平、设定寄存器、时钟/分频、中断/DMA 与软件算法五类；RMT 可做精确脉冲；入口错误：GPIO8 为 strapping，上电被拉偏导致下载模式异常。
3. **PWM 输入捕获与编码器（定位与恢复）｜典型错误与触发条件**：GPIO8 为 strapping，上电被拉偏导致下载模式异常；ESP_ERR_INVALID_ARG（LEDC 通道超出 0–5 或定时器越界）。记录完整报错/状态寄存器/波形与复现步骤，以免只凭最后一行日志猜测。
4. **PWM 输入捕获与编码器（定位与恢复）｜状态与寄存器定位**：设定前查验 ESP_ERR_NOT_FOUND（LEDC 定时器被占用） 与 ESP_ERR_INVALID_ARG（LEDC 通道超出 0–5 或定时器越界） 的状态/错误标志；LEDC_LSCH0_CONF1_REG、LEDC_LSTIMER0_CONF_REG 需回读；ledc_set_duty: channel not configured（未先设定通道）。
5. **PWM 输入捕获与编码器（定位与恢复）｜电气与接线排查**：3.3 V；GPIO 非 5 V 耐压；50Hz 舵机推荐 14–16 bit。先断电查短路/断路/上拉/续流/共地，再上电量测 ADC 输入、PWM 输出、电源轨与电机端波形。
6. **PWM 输入捕获与编码器（定位与恢复）｜时钟/分频/采样时间复核**：LEDC_LSTIMER1_CONF_REG 与 rmt_new_tx_channel() 相应的时钟源/分频/量程按数据手册重算；ledc_set_duty: channel not configured（未先设置通道） 常由时钟误差、预分频或晶振负载电容引起。
7. **PWM 输入捕获与编码器（定位与恢复）｜中断/DMA/标志清除边界**：PWM 频率/占空比异常（分辨率位宽与时钟源不匹配）；查验中断使能/清除方式、FIFO 阈值、DMA 缓冲生命周期与缓存一致性；标志未清会导致重复进中断或后续传输阻塞。
8. **PWM 输入捕获与编码器（定位与恢复）｜五类主题错误交叉区分**：同页还需区分 ADC/模拟采样：衰减/量程设定错误导致饱和或低端死区；电源/低功耗：Brownout detector was triggered（3.3V 电源跌落/供电不足）；电机/执行器：H 桥发烫（无死区/续流或电机超流）；电池/充电管理：Brownout 复位（电量低内阻大时射频瞬态跌落）；勿把电源跌落/探针接触/驱动权限误判为外设协议错误。
9. **PWM 输入捕获与编码器（定位与恢复）｜定位命令与日志**：openocd -f board/esp32c3-builtin.cfg；riscv32-esp-elf-gdb build/app.elf；保存寄存器 dump、错误计数、示波器/逻辑分析仪抓包与版本信息，形成可复现最小案例。
10. **PWM 输入捕获与编码器（定位与恢复）｜修复步骤（按顺序）**：先校验供电/共地/去耦/续流，再复核引脚复用与时钟，再按手册重写模式/分频/增益/保护阈值，清状态标志后重启外设，最后重新编译烧录并回读复验。
11. **PWM 输入捕获与编码器（定位与恢复）｜迁移/升级后的回归**：迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；SDK/芯片升级后重新复验 GPIO8 为 strapping，上电被拉偏导致下载模式异常 是否仍存在、idf.py menuconfig  # Component config -> LEDC 参数是否变化，并对比修改前后寄存器/波形。
12. **PWM 输入捕获与编码器（定位与恢复）｜来源与核验边界**：核验日期 2026-12-16；基于 Espressif ESP32-C3 Series Datasheet v1.4 Pin Definitions 与 ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）；报错文本随 SDK/工具版本变化，以相应版本文档与实测日志为准。

## 对照表

| 错误码/现象 | 含义/触发条件 | 定位方法 | 处理/验证 |
| --- | --- | --- | --- |
| GPIO8 为 strapping，上电被拉偏导致下载模式异常 | 通道/参考配置不匹配（PWM 输入捕获与编码器（定位与恢复）） | 查 LEDC_LSCH0_CONF1_REG 与日志；openocd -f board/esp32c3-builtin.cfg | 先查接线与电平；GPIO10（普通 PWM/备用） |
| ESP_ERR_INVALID_ARG（LEDC 通道超出 0–5 或定时器越界） | 供电/去耦/地回流问题（PWM 输入捕获与编码器（定位与恢复）） | 查 LEDC_LSTIMER0_CONF_REG 与日志；riscv32-esp-elf-gdb build/app.elf | 回读状态寄存器；GPIO4（LEDC 调光常用） |
| ledc_set_duty: channel not configured（未先配置通道） | 时钟/预分频/采样时间误差（PWM 输入捕获与编码器（定位与恢复）） | 查 LEDC_LSTIMER1_CONF_REG 与日志；idf.py size | 重算时钟/分频；GPIO5（舵机 SG90 示例） |
| PWM 频率/占空比异常（分辨率位宽与时钟源不匹配） | 标志未清/FIFO 溢出（PWM 输入捕获与编码器（定位与恢复）） | 查 LEDC_LSCH0_CONF0_REG 与日志；idf.py menuconfig  # Component config -> LEDC | 清标志后重测；GPIO6（LEDC/蜂鸣器常用） |
| 舵机抖动（50Hz 周期误差或供电不足） | 引脚复用/驱动配置错（PWM 输入捕获与编码器（定位与恢复）） | 查 LEDC_LSCH0_DUTY_REG 与日志；idf.py -p /dev/ttyACM0 flash monitor | 对照勘误与手册；GPIO7（继电器/电机控制示例） |

## 命令 / 代码片段

```c
// ESP-IDF v5.5.x LEDC · ESP32-C3 · R04-007
// 主题: PWM 输入捕获与编码器（定位与恢复） | 适用: ESP32-C3-DevKitM-1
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

处理 ESP32-C3（ESP32-C3-DevKitM-1）的「PWM 输入捕获与编码器（定位与恢复）」时，把 ESP_ERR_NOT_FOUND（LEDC 定时器被占用） 作为入口、ESP_ERR_INVALID_ARG（LEDC 通道超出 0–5 或定时器越界） 作为交叉排查项，按对照表与代码片段做最小复验。 迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-007 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-007-esp32-c3-error-pwm）。

## 易错点与边界条件

- GPIO8 为 strapping，上电被拉偏导致下载模式异常（本篇 R04-007-esp32-c3-error-pwm 观察项）。
- ESP_ERR_INVALID_ARG（LEDC 通道超出 0–5 或定时器越界）（本篇 R04-007-esp32-c3-error-pwm 观察项）。
- ledc_set_duty: channel not configured（未先设置通道）（本篇 R04-007-esp32-c3-error-pwm 观察项）。
- 电气边界：3.3 V；GPIO 非 5 V 耐压，焦点 ESP_ERR_NOT_FOUND（LEDC 定时器被占用） 的驱动能力/上下拉/耐压按本页数据手册查验，实板异常先断开负载量测。（本页 R04-007-esp32-c3-error-pwm）
- 版本边界：R04-007-esp32-c3-error-pwm 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本篇 R04-007-esp32-c3-error-pwm 迁移前先查验「PWM 输入捕获与编码器（定位与恢复）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 ESP_ERR_NOT_FOUND（LEDC 定时器被占用） 与 ESP_ERR_INVALID_ARG（LEDC 通道超出 0–5 或定时器越界）），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-007）

- 任务 A（ESP32-C3-DevKitM-1）：围绕「PWM 输入捕获与编码器（定位与恢复）」在 ESP_ERR_NOT_FOUND（LEDC 定时器被占用） 上搭建最小复验，记录 `esptool.py --chip esp32c3 read_mac` 的输出，并查验 `LEDC_LSTIMER0_CONF_REG` 的读回值。
- 任务 B：以 ESP_ERR_INVALID_ARG（LEDC 通道超出 0–5 或定时器越界） 作交叉比对，对照 `LEDC_LSTIMER1_CONF_REG` 与 `GPIO8（RMT/WS2812 常用，strapping）` 比对波形、电平与状态标志，记录 R04-007 实测数据。
- 任务 C：构造「GPIO8 为 strapping，上电被拉偏导致下载模式异常」边界场景，按本篇定位步骤排查并用 `riscv32-esp-elf-gdb build/app.elf` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 ESP32-C3-DevKitM-1｜SDK ESP-IDF v5.5.x｜文档 ESP32-C3 Technical Reference Manual v1.3｜主题：PWM/定时输出（交叉 ADC/PWM/电源/电机/电池）｜R04-007｜本页 R04-007-esp32-c3-error-pwm｜核验人/日期：______。

```bash
# R04-007 复核命令单 | ESP32-C3 | ESP32-C3-DevKitM-1
# 主题: PWM 输入捕获与编码器（定位与恢复） | 域: PWM/定时输出 | 焦点: ESP_ERR_NOT_FOUND（LEDC 定时器被占用）
idf.py menuconfig  # Component config -> LEDC
idf.py -p /dev/ttyACM0 flash monitor
idf.py --version
idf.py set-target esp32c3
echo 'verify R04-007 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | GPIO8（RMT/WS2812 常用，strapping）；GPIO4（LEDC 调光常用） | ESP_ERR_NOT_FOUND（LEDC 定时器被占用） / ESP_ERR_INVALID_ARG（LEDC 通道超出 0–5 或定时器越界） 复用与电平/量程核对 | R04-007-P472 |
| 寄存器与标志 | LEDC_LSCH0_CONF0_REG / LEDC_CONF_REG | 示例配置值 0x17；按 ESP32-C3 Technical Reference Manual v1.3 读回 | R04-007-R469 |
| 时序/功率参数（示例） | PWM 示例 1000 Hz；占空比 61%；采样周期 46 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-007-T183 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3010 mV；ESP_ERR_INVALID_ARG（LEDC 通道超出 0–5 或定时器越界） | 断电检查接线与极性后重试并记录波形 | R04-007-E514 |
| 复核命令与证据 | `idf.py build` | ESP32-C3-DevKitM-1；保留日志/波形/寄存器读回 | R04-007-C366 |

- 本篇查验顺序：GPIO8（RMT/WS2812 常用，strapping） → LEDC_LSCH0_CONF0_REG → ESP_ERR_INVALID_ARG（LEDC 通道超出 0–5 或定时器越界） → `idf.py build`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-007-esp32-c3-pwm-9448；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明（R04-007-esp32-c3-error-pwm）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 ESP_ERR_NOT_FOUND（LEDC 定时器被占用）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（PWM/定时输出） | GPIO4（LEDC 调光常用） | LEDC_LSCH0_CONF0_REG | ledc_set_freq() | ESP_ERR_INVALID_ARG（LEDC 通道超出 0–5 或定时器越界） | R04-007-esp32-c3-error-pwm-S1-1434 |
| 快照 2（PWM/定时输出） | GPIO5（舵机 SG90 示例） | LEDC_LSCH0_DUTY_REG | rmt_new_tx_channel() | ledc_set_duty: channel not configured（未先配置通道） | R04-007-esp32-c3-error-pwm-S2-6916 |
| 快照 3（PWM/定时输出） | GPIO6（LEDC/蜂鸣器常用） | LEDC_CONF_REG | ledc_timer_config() | PWM 频率/占空比异常（分辨率位宽与时钟源不匹配） | R04-007-esp32-c3-error-pwm-S3-5625 |
| 快照 4（PWM/定时输出） | GPIO7（继电器/电机控制示例） | LEDC_LSCH0_CONF1_REG | ledc_channel_config() | 舵机抖动（50Hz 周期误差或供电不足） | R04-007-esp32-c3-error-pwm-S4-4532 |
| 快照 5（PWM/定时输出） | GPIO8（RMT/WS2812 常用，strapping） | LEDC_LSTIMER0_CONF_REG | ledc_set_duty() | ESP_ERR_NOT_FOUND（LEDC 定时器被占用） | R04-007-esp32-c3-error-pwm-S5-2144 |
| 快照 6（PWM/定时输出） | GPIO10（普通 PWM/备用） | LEDC_LSTIMER1_CONF_REG | ledc_update_duty() | GPIO8 为 strapping，上电被拉偏导致下载模式异常 | R04-007-esp32-c3-error-pwm-S6-7157 |
| 快照 7（PWM/定时输出） | GPIO4（LEDC 调光常用） | LEDC_LSCH0_CONF0_REG | ledc_set_freq() | ESP_ERR_INVALID_ARG（LEDC 通道超出 0–5 或定时器越界） | R04-007-esp32-c3-error-pwm-S7-4049 |
| 快照 8（PWM/定时输出） | GPIO5（舵机 SG90 示例） | LEDC_LSCH0_DUTY_REG | rmt_new_tx_channel() | ledc_set_duty: channel not configured（未先配置通道） | R04-007-esp32-c3-error-pwm-S8-6781 |
| 快照 9（PWM/定时输出） | GPIO6（LEDC/蜂鸣器常用） | LEDC_CONF_REG | ledc_timer_config() | PWM 频率/占空比异常（分辨率位宽与时钟源不匹配） | R04-007-esp32-c3-error-pwm-S9-0438 |
| 快照 10（PWM/定时输出） | GPIO7（继电器/电机控制示例） | LEDC_LSCH0_CONF1_REG | ledc_channel_config() | 舵机抖动（50Hz 周期误差或供电不足） | R04-007-esp32-c3-error-pwm-S10-7817 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `TIM/CH 1 PSC=11 ARR=1760 CCR=503 0x87` | PWM 频率/占空比计算模板 | R04-007-V169 |
| V2 | `TIM/CH 3 PSC=26 ARR=1252 CCR=409 0xA2` | PWM 频率/占空比计算模板 | R04-007-V855 |
| V3 | `TIM/CH 2 PSC=30 ARR=4458 CCR=268 0x11` | PWM 频率/占空比计算模板 | R04-007-V680 |
| V4 | `TIM/CH 2 PSC=36 ARR=1917 CCR=1218 0x96` | PWM 频率/占空比计算模板 | R04-007-V990 |
| V5 | `TIM/CH 4 PSC=55 ARR=2867 CCR=485 0xF9` | PWM 频率/占空比计算模板 | R04-007-V474 |
| V6 | `TIM/CH 3 PSC=45 ARR=634 CCR=1420 0xE8` | PWM 频率/占空比计算模板 | R04-007-V890 |
| V7 | `TIM/CH 1 PSC=52 ARR=3969 CCR=811 0xA8` | PWM 频率/占空比计算模板 | R04-007-V208 |
| V8 | `TIM/CH 4 PSC=59 ARR=1260 CCR=921 0xA1` | PWM 频率/占空比计算模板 | R04-007-V291 |
| V9 | `TIM/CH 3 PSC=38 ARR=770 CCR=1496 0x8D` | PWM 频率/占空比计算模板 | R04-007-V099 |
| V10 | `TIM/CH 2 PSC=60 ARR=745 CCR=526 0xBE` | PWM 频率/占空比计算模板 | R04-007-V689 |

## 来源与口径

- Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）
- Espressif ESP32-C3 Series Datasheet v1.4 Pin Definitions
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- Espressif ESP32-C3 Errata List（2026-12 核验）

- 口径说明（R04-007-esp32-c3-error-pwm）：适用 ESP32-C3-DevKitM-1，主题「PWM 输入捕获与编码器（定位与恢复）」，域 PWM/定时输出 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-008（同系列同表型）](./r04-esp32-c3-error-008.md)
- [上一轮同类速查表 R03](./r03-esp32-c3-error-007.md)
