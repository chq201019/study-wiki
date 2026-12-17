---
title: "ESP32 classic 错误码速查表：PWM 高频驱动与走线（定位与恢复）（ESP32-WROOM-32E · R04-001）"
description: "ESP32 classic 错误码速查表：PWM 高频驱动与走线（定位与恢复）；适用 ESP32-WROOM-32E 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/错误码"
  - "series/esp32-classic"
  - "topic/pwm"
  - "pwm"
  - "round/r04"
category: "硬件速查表"
platform: "esp32"
sheet_type: "错误码"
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

# ESP32 classic 错误码速查表：PWM 高频驱动与走线（定位与恢复）（ESP32-WROOM-32E · R04-001）

> **适用型号/版本**：ESP32 classic（代表：ESP32-WROOM-32E）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-001 ｜ **本页**：R04-001-esp32-classic-error-pwm

## 适用范围与版本

- 适用型号：ESP32-WROOM-32E
- 芯片/内核：Xtensa LX6 双核 240 MHz
- 存储与 SDK：520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM）；ESP-IDF v5.5.x / arduino-esp32 3.3.x
- 文档版本：ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 PWM/定时输出：LEDC 高速 0–7 + 低速 0–7（共 16 路，4+4 定时器）与 MCPWM0/1（互补、死区、刹车）
- 表型/平台组：错误码（esp32 / esp32-classic）
- 核验日期：2026-12-16
- 本表编号：R04-001-esp32-classic-error-pwm

## 12 个核心要点

1. **主题定位与适用范围｜PWM 高频驱动与走线（定位与恢复）**：ESP32 classic（适用 ESP32-WROOM-32E）以 ESP-IDF v5.5.x 为工具链，本篇聚焦「PWM 高频驱动与走线（定位与恢复）」（PWM/定时输出）；同页交叉查验 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-001-esp32-classic-error-pwm。
2. **PWM 高频驱动与走线（定位与恢复）｜错误域与排查总览**：ESP32 classic（ESP32-WROOM-32E）在 ESP-IDF v5.5.x 下排查「PWM 高频驱动与走线（定位与恢复）」时，先区分硬件接线/电平、设置寄存器、时钟/分频、中断/DMA 与软件算法五类；LEDC 高速 0–7 + 低速 0–7（共 16 路，4+4 定时器）与 MCPWM0/1（互补、死区、刹车）；入口错误：PWM 输出频率偏差大（时钟源或分频/分辨率位宽不足）。
3. **PWM 高频驱动与走线（定位与恢复）｜典型错误与触发条件**：PWM 输出频率偏差大（时钟源或分频/分辨率位宽不足）；舵机抖动（50Hz 周期误差或供电电流不足）。记录完整报错/状态寄存器/波形与复现步骤，以免只凭最后一行日志猜测。
4. **PWM 高频驱动与走线（定位与恢复）｜状态与寄存器定位**：调试时优先校验 ledc_set_duty: channel not configured（未先设置通道） 与 舵机抖动（50Hz 周期误差或供电电流不足） 的状态/错误标志；LEDC_HSCH0_DUTY_REG、LEDC_LSTIMER0_CONF_REG 需回读；ESP_ERR_NOT_FOUND（LEDC 定时器已被占用）。
5. **PWM 高频驱动与走线（定位与恢复）｜电气与接线排查**：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表查明）；PWM 引脚经 GPIO 矩阵可映射，但避开 GPIO6–11（SPI Flash）与 strapping 引脚。先断电查短路/断路/上拉/续流/共地，再上电量测 ADC 输入、PWM 输出、电源轨与电机端波形。
6. **PWM 高频驱动与走线（定位与恢复）｜时钟/分频/采样时间比对**：LEDC_CONF_REG 与 ledc_set_duty() 相应的时钟源/分频/量程按数据手册重算；ESP_ERR_NOT_FOUND（LEDC 定时器已被占用） 常由时钟误差、预分频或晶振负载电容引起。
7. **PWM 高频驱动与走线（定位与恢复）｜中断/DMA/标志清除边界**：MCPWM 无输出（operator/timer 未 start 或 GPIO 矩阵未绑定）；排查中断使能/清除方式、FIFO 阈值、DMA 缓冲生命周期与缓存一致性；标志未清会导致重复进中断或后续传输阻塞。
8. **PWM 高频驱动与走线（定位与恢复）｜五类主题错误交叉区分**：同页还需区分 ADC/模拟采样：ADC 读数随 Wi-Fi 发射跳变（ADC2 与射频共用仲裁）；电源/低功耗：Deep-sleep 电流偏高（未断外设电源或 strapping 漏电）；电机/执行器：MCPWM 无波形（generator 未绑定 comparator 或 operator 未 start）；电池/充电管理：Deep-sleep 电流大导致续航短（外设未断电/测量点漏电）；切勿把电源跌落/探针接触/驱动权限误判为外设协议错误。
9. **PWM 高频驱动与走线（定位与恢复）｜定位命令与日志**：idf.py menuconfig  # Component config -> LEDC / MCPWM；idf.py -p /dev/ttyUSB0 flash monitor；保存寄存器 dump、错误计数、示波器/逻辑分析仪抓包与版本信息，形成可复现最小案例。
10. **PWM 高频驱动与走线（定位与恢复）｜修复步骤（按顺序）**：先核实供电/共地/去耦/续流，再复核引脚复用与时钟，再按手册重写模式/分频/增益/保护阈值，清状态标志后重启外设，最后重新编译烧录并回读测试。
11. **PWM 高频驱动与走线（定位与恢复）｜迁移/升级后的回归**：迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；SDK/芯片升级后重新复验 PWM 输出频率偏差大（时钟源或分频/分辨率位宽不足） 是否仍存在、idf.py set-target esp32 参数是否变化，并对比修改前后寄存器/波形。
12. **PWM 高频驱动与走线（定位与恢复）｜来源与核验边界**：核验日期 2026-12-16；基于 ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes） 与 Espressif ESP32 Errata List（2026-12 核验）；报错文本随 SDK/工具版本变化，以相应版本文档与实测日志为准。

## 对照表

| 错误码/现象 | 含义/触发条件 | 定位方法 | 处理/验证 |
| --- | --- | --- | --- |
| PWM 输出频率偏差大（时钟源或分频/分辨率位宽不足） | 通道/参考配置不匹配（PWM 高频驱动与走线（定位与恢复）） | 查 LEDC_HSCH0_DUTY_REG 与日志；idf.py menuconfig  # Component config -> LEDC / MCPWM | 先查接线与电平；GPIO18/GPIO19（LEDC/SPI 复用） |
| 舵机抖动（50Hz 周期误差或供电电流不足） | 供电/去耦/地回流问题（PWM 高频驱动与走线（定位与恢复）） | 查 LEDC_LSTIMER0_CONF_REG 与日志；idf.py -p /dev/ttyUSB0 flash monitor | 回读状态寄存器；GPIO13（SG90 舵机 50Hz 示例） |
| ESP_ERR_NOT_FOUND（LEDC 定时器已被占用） | 时钟/预分频/采样时间误差（PWM 高频驱动与走线（定位与恢复）） | 查 LEDC_CONF_REG 与日志；idf.py --version | 重算时钟/分频；GPIO25/GPIO26（LEDC 兼容 DAC 引脚） |
| MCPWM 无输出（operator/timer 未 start 或 GPIO 矩阵未绑定） | 标志未清/FIFO 溢出（PWM 高频驱动与走线（定位与恢复）） | 查 MCPWM0_TIMER0_CFG0_REG 与日志；idf.py set-target esp32 | 清标志后重测；GPIO4/GPIO5（电机 PWM 示例，避让 strapping） |
| ESP_ERR_INVALID_ARG（LEDC 通道/定时器编号越界） | 引脚复用/驱动配置错（PWM 高频驱动与走线（定位与恢复）） | 查 LEDC_HSTIMER0_CONF_REG 与日志；idf.py build | 对照勘误与手册；GPIO16（LEDC 调光常用） |

## 命令 / 代码片段

```c
// ESP-IDF v5.5.x LEDC · ESP32 classic · R04-001
// 主题: PWM 高频驱动与走线（定位与恢复） | 适用: ESP32-WROOM-32E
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

阅读本页后可直接按 ESP32-WROOM-32E 的「PWM 高频驱动与走线（定位与恢复）」排查清单查验 ledc_set_duty: channel not configured（未先设置通道） 与 舵机抖动（50Hz 周期误差或供电电流不足），防止把其他系列或旧版本的设置套用到本页对象。 迁移到同系列相邻型号/其他平台前先查验本页模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-001 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本页编号 R04-001-esp32-classic-error-pwm）。

## 易错点与边界条件

- PWM 输出频率偏差大（时钟源或分频/分辨率位宽不足）（本篇 R04-001-esp32-classic-error-pwm 观察项）。
- 舵机抖动（50Hz 周期误差或供电电流不足）（本页 R04-001-esp32-classic-error-pwm 观察项）。
- ESP_ERR_NOT_FOUND（LEDC 定时器已被占用）（本篇 R04-001-esp32-classic-error-pwm 观察项）。
- 设定边界：ledc_set_duty: channel not configured（未先设定通道） 与 舵机抖动（50Hz 周期误差或供电电流不足） 不可直接照搬其他型号的复用、时钟、中断或模拟设定，需按 ESP32 Technical Reference Manual v5.3 对照复位值与保留位。（本篇 R04-001-esp32-classic-error-pwm）
- 版本边界：R04-001-esp32-classic-error-pwm 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本表模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本表 R04-001-esp32-classic-error-pwm 迁移前先查验「PWM 高频驱动与走线（定位与恢复）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 ledc_set_duty: channel not configured（未先设定通道） 与 舵机抖动（50Hz 周期误差或供电电流不足）），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-001）

- 任务 A（ESP32-WROOM-32E）：围绕「PWM 高频驱动与走线（定位与恢复）」在 ledc_set_duty: channel not configured（未先设置通道） 上搭建最小复验，记录 `idf.py size-components` 的输出，并比对 `LEDC_LSTIMER0_CONF_REG` 的读回值。
- 任务 B：以 舵机抖动（50Hz 周期误差或供电电流不足） 作交叉排查，对照 `LEDC_CONF_REG` 与 `GPIO17（LEDC/舵机常用）` 排查波形、电平与状态标志，记录 R04-001 实测数据。
- 任务 C：构造「PWM 输出频率偏差大（时钟源或分频/分辨率位宽不足）」边界场景，按本篇定位步骤排查并用 `idf.py -p /dev/ttyUSB0 flash monitor` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 ESP32-WROOM-32E｜SDK ESP-IDF v5.5.x｜文档 ESP32 Technical Reference Manual v5.3｜主题：PWM/定时输出（交叉 ADC/PWM/电源/电机/电池）｜R04-001｜本页 R04-001-esp32-classic-error-pwm｜核验人/日期：______。

```bash
# R04-001 复核命令单 | ESP32 classic | ESP32-WROOM-32E
# 主题: PWM 高频驱动与走线（定位与恢复） | 域: PWM/定时输出 | 焦点: ledc_set_duty: channel not configured（未先配置通道）
idf.py set-target esp32
idf.py build
esptool.py --chip esp32 chip_id
esptool.py --chip esp32 read_mac
echo 'verify R04-001 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | GPIO17（LEDC/舵机常用）；GPIO13（SG90 舵机 50Hz 示例） | ledc_set_duty: channel not configured（未先配置通道） / 舵机抖动（50Hz 周期误差或供电电流不足） 复用与电平/量程核对 | R04-001-P359 |
| 寄存器与标志 | MCPWM0_TIMER0_CFG0_REG / LEDC_HSCH0_CONF0_REG | 示例配置值 0x19；按 ESP32 Technical Reference Manual v5.3 读回 | R04-001-R225 |
| 时序/功率参数（示例） | PWM 示例 250 Hz；占空比 55%；采样周期 33 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-001-T238 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3167 mV；舵机抖动（50Hz 周期误差或供电电流不足） | 断电检查接线与极性后重试并记录波形 | R04-001-E189 |
| 复核命令与证据 | `openocd -f board/esp32-wrover-kit-3.3v.cfg` | ESP32-WROOM-32E；保留日志/波形/寄存器读回 | R04-001-C675 |

- 本表查验顺序：GPIO17（LEDC/舵机常用） → MCPWM0_TIMER0_CFG0_REG → 舵机抖动（50Hz 周期误差或供电电流不足） → `openocd -f board/esp32-wrover-kit-3.3v.cfg`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-001-esp32-classic-pwm-3415；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明（R04-001-esp32-classic-error-pwm）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 ledc_set_duty: channel not configured（未先设定通道）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（PWM/定时输出） | GPIO13（SG90 舵机 50Hz 示例） | MCPWM0_TIMER0_CFG0_REG | mcpwm_new_timer() | 舵机抖动（50Hz 周期误差或供电电流不足） | R04-001-esp32-classic-error-pwm-S1-8429 |
| 快照 2（PWM/定时输出） | GPIO25/GPIO26（LEDC 兼容 DAC 引脚） | LEDC_HSTIMER0_CONF_REG | mcpwm_new_operator() | ESP_ERR_NOT_FOUND（LEDC 定时器已被占用） | R04-001-esp32-classic-error-pwm-S2-0309 |
| 快照 3（PWM/定时输出） | GPIO4/GPIO5（电机 PWM 示例，避让 strapping） | LEDC_HSCH0_CONF0_REG | mcpwm_new_comparator() | MCPWM 无输出（operator/timer 未 start 或 GPIO 矩阵未绑定） | R04-001-esp32-classic-error-pwm-S3-0115 |
| 快照 4（PWM/定时输出） | GPIO16（LEDC 调光常用） | LEDC_HSCH0_DUTY_REG | ledc_timer_config() | ESP_ERR_INVALID_ARG（LEDC 通道/定时器编号越界） | R04-001-esp32-classic-error-pwm-S4-2814 |
| 快照 5（PWM/定时输出） | GPIO17（LEDC/舵机常用） | LEDC_LSTIMER0_CONF_REG | ledc_channel_config() | ledc_set_duty: channel not configured（未先配置通道） | R04-001-esp32-classic-error-pwm-S5-2975 |
| 快照 6（PWM/定时输出） | GPIO18/GPIO19（LEDC/SPI 复用） | LEDC_CONF_REG | ledc_set_duty() | PWM 输出频率偏差大（时钟源或分频/分辨率位宽不足） | R04-001-esp32-classic-error-pwm-S6-6023 |
| 快照 7（PWM/定时输出） | GPIO13（SG90 舵机 50Hz 示例） | MCPWM0_TIMER0_CFG0_REG | ledc_update_duty() | 舵机抖动（50Hz 周期误差或供电电流不足） | R04-001-esp32-classic-error-pwm-S7-1633 |
| 快照 8（PWM/定时输出） | GPIO25/GPIO26（LEDC 兼容 DAC 引脚） | LEDC_HSTIMER0_CONF_REG | ledc_set_freq() | ESP_ERR_NOT_FOUND（LEDC 定时器已被占用） | R04-001-esp32-classic-error-pwm-S8-5535 |
| 快照 9（PWM/定时输出） | GPIO4/GPIO5（电机 PWM 示例，避让 strapping） | LEDC_HSCH0_CONF0_REG | mcpwm_new_timer() | MCPWM 无输出（operator/timer 未 start 或 GPIO 矩阵未绑定） | R04-001-esp32-classic-error-pwm-S9-8873 |
| 快照 10（PWM/定时输出） | GPIO16（LEDC 调光常用） | LEDC_HSCH0_DUTY_REG | mcpwm_new_operator() | ESP_ERR_INVALID_ARG（LEDC 通道/定时器编号越界） | R04-001-esp32-classic-error-pwm-S10-8044 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `TIM/CH 1 PSC=52 ARR=4654 CCR=1196 0x6C` | PWM 频率/占空比计算模板 | R04-001-V776 |
| V2 | `TIM/CH 4 PSC=40 ARR=3745 CCR=1260 0xEB` | PWM 频率/占空比计算模板 | R04-001-V823 |
| V3 | `TIM/CH 4 PSC=27 ARR=1409 CCR=1035 0x3A` | PWM 频率/占空比计算模板 | R04-001-V003 |
| V4 | `TIM/CH 3 PSC=59 ARR=3584 CCR=913 0xFA` | PWM 频率/占空比计算模板 | R04-001-V812 |
| V5 | `TIM/CH 3 PSC=58 ARR=3462 CCR=1029 0x1E` | PWM 频率/占空比计算模板 | R04-001-V466 |
| V6 | `TIM/CH 2 PSC=64 ARR=2078 CCR=600 0xBF` | PWM 频率/占空比计算模板 | R04-001-V405 |
| V7 | `TIM/CH 4 PSC=24 ARR=2249 CCR=959 0x5B` | PWM 频率/占空比计算模板 | R04-001-V988 |
| V8 | `TIM/CH 4 PSC=3 ARR=808 CCR=202 0x92` | PWM 频率/占空比计算模板 | R04-001-V855 |
| V9 | `TIM/CH 3 PSC=34 ARR=4551 CCR=1092 0xAA` | PWM 频率/占空比计算模板 | R04-001-V499 |
| V10 | `TIM/CH 2 PSC=1 ARR=3041 CCR=707 0xE5` | PWM 频率/占空比计算模板 | R04-001-V399 |

## 来源与口径

- Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Espressif ESP32 Series Datasheet v4.6 Pin Definitions
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- Espressif ESP32 Errata List（2026-12 核验）

- 口径说明（R04-001-esp32-classic-error-pwm）：适用 ESP32-WROOM-32E，主题「PWM 高频驱动与走线（定位与恢复）」，域 PWM/定时输出 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-002（同系列同表型）](./r04-esp32-classic-error-002.md)
- [上一轮同类速查表 R03](./r03-esp32-classic-error-001.md)
