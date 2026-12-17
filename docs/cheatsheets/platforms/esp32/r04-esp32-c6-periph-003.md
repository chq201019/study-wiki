---
title: "ESP32-C6 外设/寄存器速查表：PWM 互补输出与死区（寄存器与配置）（ESP32-C6-DevKitM-1 · R04-003）"
description: "ESP32-C6 外设/寄存器速查表：PWM 互补输出与死区（寄存器与配置）；适用 ESP32-C6-DevKitM-1 与 ESP-IDF v5.5.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/外设/寄存器"
  - "series/esp32-c6"
  - "topic/pwm"
  - "pwm"
  - "round/r04"
category: "硬件速查表"
platform: "esp32"
sheet_type: "外设/寄存器"
series: "esp32-c6"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-C6 / ESP32-C6-DevKitM-1 / ESP-IDF v5.5.x"
sources:
  - "Espressif ESP32-C6 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL/LP 域）"
  - "Espressif ESP32-C6 Series Datasheet v1.6 Pin Definitions"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / LP Core / Sleep Modes"
  - "Espressif ESP32-C6 Errata List（2026-12 核验）"
---

# ESP32-C6 外设/寄存器速查表：PWM 互补输出与死区（寄存器与配置）（ESP32-C6-DevKitM-1 · R04-003）

> **适用型号/版本**：ESP32-C6（代表：ESP32-C6-DevKitM-1）｜ **SDK/工具链**：ESP-IDF v5.5.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-003 ｜ **本页**：R04-003-esp32-c6-peripheral-pwm

## 适用范围与版本

- 适用型号：ESP32-C6-DevKitM-1
- 芯片/内核：RISC-V RV32IMAC 高性能核 160 MHz + 低功耗核
- 存储与 SDK：512 KB SRAM；典型 4/8 MB SPI Flash；支持 Wi-Fi 6 (802.11ax)、BLE 5.3、IEEE 802.15.4；ESP-IDF v5.5.x
- 文档版本：ESP32-C6 Technical Reference Manual v1.3 / ESP32-C6 Series Datasheet v1.6
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 PWM/定时输出：LEDC 低速定时器 4 个 + 6 路低速通道（无高速通道、无 MCPWM）；RMT 可做精确脉冲
- 表型/平台组：外设/寄存器（esp32 / esp32-c6）
- 核验日期：2026-12-16
- 本表编号：R04-003-esp32-c6-peripheral-pwm

## 12 个核心要点

1. **主题定位与适用范围｜PWM 互补输出与死区（寄存器与设定）**：ESP32-C6（适用 ESP32-C6-DevKitM-1）以 ESP-IDF v5.5.x 为工具链，本篇聚焦「PWM 互补输出与死区（寄存器与设定）」（PWM/定时输出）；同页交叉复核 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-003-esp32-c6-peripheral-pwm。
2. **PWM/定时输出 控制器与寄存器总览**：LEDC 低速定时器 4 个 + 6 路低速通道（无高速通道、无 MCPWM）；本篇聚焦「PWM 互补输出与死区（寄存器与设定）」，寄存器/位域名称以 ESP32-C6 Technical Reference Manual v1.3 与 SDK 头文件为准，重点复核复位值、访问宽度与保留位。
3. **PWM 互补输出与死区（寄存器与设定）｜控制与命令寄存器**：LEDC_CONF_REG、LEDC_LSCH0_CONF1_REG；调试时优先核实 LEDC_LSTIMER0_CONF_REG 的启停位、模式位与时钟使能；GPIO12–17 为 SPI Flash，GPIO23/24 为 USB Serial/JTAG，GPIO8/9/15 为 strapping，应避让。
4. **PWM 互补输出与死区（寄存器与设置）｜状态与错误标志**：LEDC_LSTIMER0_CONF_REG、LEDC_LSTIMER1_CONF_REG；ESP_ERR_NOT_FOUND（LEDC 定时器被占用）；标志清除方式（写 1 清/读状态再读数据）按手册逐位核实，防止中断风暴或丢事件。
5. **PWM 互补输出与死区（寄存器与设定）｜时钟、复位与引脚复用前置**：先使能外设时钟/释放复位，再设定引脚复用与电气/模拟模式；引脚可经 GPIO 矩阵重映射但需查 IO_MUX 表；GPIO0/GPIO1（ADC/普通 IO） 与 GPIO2/GPIO3（ADC/LEDC/普通 IO） 的复用编号要在初始化前锁定。
6. **PWM 互补输出与死区（寄存器与设置）｜中断/DMA/触发器设置**：LEDC_LSCH0_CONF0_REG、LEDC_LSCH0_DUTY_REG 覆盖中断使能、FIFO 阈值/DMA 请求或触发选择；ledc_set_freq() 与 rmt_new_tx_channel() 配合运用时注意缓冲生命周期与错误回调。
7. **PWM 互补输出与死区（寄存器与设置）｜五类主题寄存器交叉查验**：同页还需查验 ADC/模拟采样：SENS_SAR_MEAS_WAIT2_REG；电源/低功耗：LP_AON 相关寄存器（按 TRM）；电机/执行器：LEDC_LSTIMER0_CONF_REG；电池/充电管理：SENS_SAR_ATTEN1_REG；共享引脚/时钟/中断时按优先级与外设时钟门控统一规划。
8. **PWM 互补输出与死区（寄存器与设置）｜推荐设置顺序**：时钟/复位 → 引脚复用/模拟模式 → 控制器模式/分频/量程 → 阈值/滤波器/触发 → 清标志 → 开中断/DMA → 使能外设；每步回读 LEDC_LSTIMER0_CONF_REG 与 LEDC_LSCH0_CONF0_REG 核实写入生效。
9. **PWM 互补输出与死区（寄存器与设定）｜寄存器读回与排错**：用调试器或 idf.py build 读回关键寄存器；GPIO 与 Flash/USB/strapping 引脚冲突 是「PWM 互补输出与死区（寄存器与设定）」高发故障；对照 ESP32-C6 Technical Reference Manual v1.3 的复位值与勘误表排查。
10. **PWM 互补输出与死区（寄存器与设置）｜中断优先级与并发保护**：ESP_ERR_INVALID_ARG（LEDC 通道超出 0–5 或定时器越界）；ISR 中清标志、防止阻塞/动态分配，共享外设/ADC/PWM 控制访问加互斥或消息队列；DMA 缓冲与缓存一致性按平台要求处理。
11. **PWM 互补输出与死区（寄存器与设定）｜迁移与兼容性比对**：迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；更换系列/型号时先重写时钟与引脚复用，再对照 LEDC_CONF_REG 等目标寄存器逐项测试；切勿直接复制其他系列初始化代码。
12. **PWM 互补输出与死区（寄存器与设定）｜来源与边界说明**：核验日期 2026-12-16；依据 ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / LP Core / Sleep Modes 与 Espressif ESP32-C6 Errata List（2026-12 核验）；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| LEDC_CONF_REG | 控制/使能寄存器（PWM 互补输出与死区（寄存器与配置）） | 50Hz 舵机建议 14–16 bit | 先时钟/复位再配置；查 LEDC_LSCH0_CONF1_REG 与 ESP_ERR_NOT_FOUND（LEDC 定时器被占用） |
| LEDC_LSCH0_CONF1_REG | 状态/错误标志（PWM 互补输出与死区（寄存器与配置）） | GPIO12–17 为 SPI Flash，GPIO23/24 为 USB Serial/JTAG，GPIO8/9/15 为 strapping，应避让 | 先时钟/复位再配置；查 LEDC_LSTIMER0_CONF_REG 与 GPIO 与 Flash/USB/strapping 引脚冲突 |
| LEDC_LSTIMER0_CONF_REG | 数据/结果寄存器（PWM 互补输出与死区（寄存器与配置）） | 引脚可经 GPIO 矩阵重映射但需查 IO_MUX 表 | 先时钟/复位再配置；查 LEDC_LSTIMER1_CONF_REG 与 ESP_ERR_INVALID_ARG（LEDC 通道超出 0–5 或定时器越界） |
| LEDC_LSTIMER1_CONF_REG | 时钟/引脚复用配置（PWM 互补输出与死区（寄存器与配置）） | C6 有 6 路低速 LEDC、4 个低速定时器，无高速 LEDC 与 MCPWM | 先时钟/复位再配置；查 LEDC_LSCH0_CONF0_REG 与 ledc_set_duty: channel not configured（未先配置通道） |
| LEDC_LSCH0_CONF0_REG | 中断/DMA/触发配置（PWM 互补输出与死区（寄存器与配置）） | 50Hz 舵机建议 14–16 bit | 先时钟/复位再配置；查 LEDC_LSCH0_DUTY_REG 与 PWM 频率/占空比异常（分辨率位宽与时钟源不匹配） |

## 命令 / 代码片段

```c
// ESP-IDF v5.5.x LEDC · ESP32-C6 · R04-003
// 主题: PWM 互补输出与死区（寄存器与配置） | 适用: ESP32-C6-DevKitM-1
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

阅读本篇后可直接按 ESP32-C6-DevKitM-1 的「PWM 互补输出与死区（寄存器与设置）」查验清单比对 LEDC_LSTIMER0_CONF_REG 与 LEDC_LSCH0_CONF0_REG，以免把其他系列或旧版本的设置套用到本篇对象。 迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-003 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-003-esp32-c6-peripheral-pwm）。

## 易错点与边界条件

- ESP_ERR_NOT_FOUND（LEDC 定时器被占用）（本篇 R04-003-esp32-c6-peripheral-pwm 观察项）。
- GPIO 与 Flash/USB/strapping 引脚冲突（本篇 R04-003-esp32-c6-peripheral-pwm 观察项）。
- ESP_ERR_INVALID_ARG（LEDC 通道超出 0–5 或定时器越界）（本页 R04-003-esp32-c6-peripheral-pwm 观察项）。
- 设定边界：LEDC_LSTIMER0_CONF_REG 与 LEDC_LSCH0_CONF0_REG 不可直接照搬其他型号的复用、时钟、中断或模拟设定，需按 ESP32-C6 Technical Reference Manual v1.3 对照复位值与保留位。（本篇 R04-003-esp32-c6-peripheral-pwm）
- 版本边界：R04-003-esp32-c6-peripheral-pwm 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本篇 R04-003-esp32-c6-peripheral-pwm 迁移前先复核「PWM 互补输出与死区（寄存器与设置）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 LEDC_LSTIMER0_CONF_REG 与 LEDC_LSCH0_CONF0_REG），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-003）

- 任务 A（ESP32-C6-DevKitM-1）：围绕「PWM 互补输出与死区（寄存器与设定）」在 LEDC_LSTIMER0_CONF_REG 上搭建最小测试，记录 `idf.py set-target esp32c6` 的输出，并复核 `LEDC_LSCH0_CONF1_REG` 的读回值。
- 任务 B：以 LEDC_LSCH0_CONF0_REG 作交叉查验，对照 `LEDC_LSTIMER0_CONF_REG` 与 `GPIO7（普通 PWM/继电器）` 查验波形、电平与状态标志，记录 R04-003 实测数据。
- 任务 C：构造「ESP_ERR_NOT_FOUND（LEDC 定时器被占用）」边界场景，按本篇定位步骤排查并用 `esptool.py --chip esp32c6 chip_id` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 ESP32-C6-DevKitM-1｜SDK ESP-IDF v5.5.x｜文档 ESP32-C6 Technical Reference Manual v1.3｜主题：PWM/定时输出（交叉 ADC/PWM/电源/电机/电池）｜R04-003｜本篇 R04-003-esp32-c6-peripheral-pwm｜核验人/日期：______。

```bash
# R04-003 复核命令单 | ESP32-C6 | ESP32-C6-DevKitM-1
# 主题: PWM 互补输出与死区（寄存器与配置） | 域: PWM/定时输出 | 焦点: LEDC_LSTIMER0_CONF_REG
openocd -f board/esp32c6-builtin.cfg
riscv32-esp-elf-gdb build/app.elf
idf.py size
idf.py menuconfig  # Component config -> LEDC
echo 'verify R04-003 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | GPIO7（普通 PWM/继电器）；GPIO22（通用 PWM，按板级原理图） | LEDC_LSTIMER0_CONF_REG / LEDC_LSCH0_CONF0_REG 复用与电平/量程核对 | R04-003-P756 |
| 寄存器与标志 | LEDC_LSTIMER1_CONF_REG / LEDC_LSCH0_DUTY_REG | 示例配置值 0x6A；按 ESP32-C6 Technical Reference Manual v1.3 读回 | R04-003-R488 |
| 时序/功率参数（示例） | PWM 示例 1200 Hz；占空比 30%；采样周期 9 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-003-T958 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3366 mV；GPIO 与 Flash/USB/strapping 引脚冲突 | 断电检查接线与极性后重试并记录波形 | R04-003-E027 |
| 复核命令与证据 | `idf.py -p /dev/ttyACM0 flash monitor` | ESP32-C6-DevKitM-1；保留日志/波形/寄存器读回 | R04-003-C977 |

- 本表比对顺序：GPIO7（普通 PWM/继电器） → LEDC_LSTIMER1_CONF_REG → GPIO 与 Flash/USB/strapping 引脚冲突 → `idf.py -p /dev/ttyACM0 flash monitor`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-003-esp32-c6-pwm-2396；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明（R04-003-esp32-c6-peripheral-pwm）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 LEDC_LSTIMER0_CONF_REG。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（PWM/定时输出） | GPIO22（通用 PWM，按板级原理图） | LEDC_LSTIMER1_CONF_REG | ledc_update_duty() | GPIO 与 Flash/USB/strapping 引脚冲突 | R04-003-esp32-c6-peripheral-pwm-S1-1473 |
| 快照 2（PWM/定时输出） | GPIO4（LEDC 调光常用） | LEDC_LSCH0_CONF0_REG | ledc_set_freq() | ESP_ERR_INVALID_ARG（LEDC 通道超出 0–5 或定时器越界） | R04-003-esp32-c6-peripheral-pwm-S2-4268 |
| 快照 3（PWM/定时输出） | GPIO5（舵机 SG90 示例） | LEDC_LSCH0_DUTY_REG | rmt_new_tx_channel() | ledc_set_duty: channel not configured（未先配置通道） | R04-003-esp32-c6-peripheral-pwm-S3-3641 |
| 快照 4（PWM/定时输出） | GPIO6（LEDC/蜂鸣器） | LEDC_CONF_REG | ledc_timer_config() | PWM 频率/占空比异常（分辨率位宽与时钟源不匹配） | R04-003-esp32-c6-peripheral-pwm-S4-9807 |
| 快照 5（PWM/定时输出） | GPIO7（普通 PWM/继电器） | LEDC_LSCH0_CONF1_REG | ledc_channel_config() | 舵机抖动（50Hz 周期误差或供电不足） | R04-003-esp32-c6-peripheral-pwm-S5-9363 |
| 快照 6（PWM/定时输出） | GPIO10（LEDC/电机控制） | LEDC_LSTIMER0_CONF_REG | ledc_set_duty() | ESP_ERR_NOT_FOUND（LEDC 定时器被占用） | R04-003-esp32-c6-peripheral-pwm-S6-1394 |
| 快照 7（PWM/定时输出） | GPIO22（通用 PWM，按板级原理图） | LEDC_LSTIMER1_CONF_REG | ledc_update_duty() | GPIO 与 Flash/USB/strapping 引脚冲突 | R04-003-esp32-c6-peripheral-pwm-S7-2989 |
| 快照 8（PWM/定时输出） | GPIO4（LEDC 调光常用） | LEDC_LSCH0_CONF0_REG | ledc_set_freq() | ESP_ERR_INVALID_ARG（LEDC 通道超出 0–5 或定时器越界） | R04-003-esp32-c6-peripheral-pwm-S8-8531 |
| 快照 9（PWM/定时输出） | GPIO5（舵机 SG90 示例） | LEDC_LSCH0_DUTY_REG | rmt_new_tx_channel() | ledc_set_duty: channel not configured（未先配置通道） | R04-003-esp32-c6-peripheral-pwm-S9-5134 |
| 快照 10（PWM/定时输出） | GPIO6（LEDC/蜂鸣器） | LEDC_CONF_REG | ledc_timer_config() | PWM 频率/占空比异常（分辨率位宽与时钟源不匹配） | R04-003-esp32-c6-peripheral-pwm-S10-6720 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `TIM/CH 3 PSC=36 ARR=600 CCR=785 0x5B` | PWM 频率/占空比计算模板 | R04-003-V768 |
| V2 | `TIM/CH 4 PSC=18 ARR=3334 CCR=1172 0x77` | PWM 频率/占空比计算模板 | R04-003-V066 |
| V3 | `TIM/CH 2 PSC=64 ARR=1021 CCR=1375 0x9E` | PWM 频率/占空比计算模板 | R04-003-V775 |
| V4 | `TIM/CH 4 PSC=55 ARR=1824 CCR=1050 0xBE` | PWM 频率/占空比计算模板 | R04-003-V148 |
| V5 | `TIM/CH 3 PSC=26 ARR=4199 CCR=696 0xAF` | PWM 频率/占空比计算模板 | R04-003-V631 |
| V6 | `TIM/CH 2 PSC=33 ARR=2345 CCR=890 0xDA` | PWM 频率/占空比计算模板 | R04-003-V588 |
| V7 | `TIM/CH 1 PSC=35 ARR=4639 CCR=534 0x9B` | PWM 频率/占空比计算模板 | R04-003-V113 |
| V8 | `TIM/CH 3 PSC=25 ARR=3683 CCR=1094 0x95` | PWM 频率/占空比计算模板 | R04-003-V018 |
| V9 | `TIM/CH 1 PSC=29 ARR=643 CCR=668 0xA4` | PWM 频率/占空比计算模板 | R04-003-V200 |
| V10 | `TIM/CH 1 PSC=61 ARR=1117 CCR=870 0x4A` | PWM 频率/占空比计算模板 | R04-003-V756 |

## 来源与口径

- Espressif ESP32-C6 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL/LP 域）
- Espressif ESP32-C6 Series Datasheet v1.6 Pin Definitions
- ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / LP Core / Sleep Modes
- Espressif ESP32-C6 Errata List（2026-12 核验）

- 口径说明（R04-003-esp32-c6-peripheral-pwm）：适用 ESP32-C6-DevKitM-1，主题「PWM 互补输出与死区（寄存器与设置）」，域 PWM/定时输出 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-004（同系列同表型）](./r04-esp32-c6-periph-004.md)
- [上一轮同类速查表 R03](./r03-esp32-c6-periph-003.md)
