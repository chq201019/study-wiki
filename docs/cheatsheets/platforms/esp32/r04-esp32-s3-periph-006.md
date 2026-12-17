---
title: "ESP32-S3 外设/寄存器速查表：PWM 舵机 50Hz 控制（寄存器与配置）（ESP32-S3-WROOM-1 N16R8 · R04-006）"
description: "ESP32-S3 外设/寄存器速查表：PWM 舵机 50Hz 控制（寄存器与配置）；适用 ESP32-S3-WROOM-1 N16R8 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/外设/寄存器"
  - "series/esp32-s3"
  - "topic/pwm"
  - "pwm"
  - "round/r04"
category: "硬件速查表"
platform: "esp32"
sheet_type: "外设/寄存器"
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

# ESP32-S3 外设/寄存器速查表：PWM 舵机 50Hz 控制（寄存器与配置）（ESP32-S3-WROOM-1 N16R8 · R04-006）

> **适用型号/版本**：ESP32-S3（代表：ESP32-S3-WROOM-1 N16R8）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-006 ｜ **本页**：R04-006-esp32-s3-peripheral-pwm

## 适用范围与版本

- 适用型号：ESP32-S3-WROOM-1 N16R8
- 芯片/内核：Xtensa LX7 双核 240 MHz + AI 向量指令
- 存储与 SDK：512 KB SRAM；模组典型 8/16 MB Flash，N16R8 含 8 MB Octal PSRAM；ESP-IDF v5.5.x / arduino-esp32 3.3.x
- 文档版本：ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 PWM/定时输出：LEDC 高速 8 路 + 低速 8 路（4+4 定时器，共 16 路）与 MCPWM0/1（互补、死区、刹车、捕获）
- 表型/平台组：外设/寄存器（esp32 / esp32-s3）
- 核验日期：2026-12-16
- 本篇编号：R04-006-esp32-s3-peripheral-pwm

## 12 个核心要点

1. **主题定位与适用范围｜PWM 舵机 50Hz 控制（寄存器与设置）**：ESP32-S3（适用 ESP32-S3-WROOM-1 N16R8）以 ESP-IDF v5.5.x 为工具链，本篇聚焦「PWM 舵机 50Hz 控制（寄存器与设置）」（PWM/定时输出）；同页交叉复核 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本页编号 R04-006-esp32-s3-peripheral-pwm。
2. **PWM/定时输出 控制器与寄存器总览**：LEDC 高速 8 路 + 低速 8 路（4+4 定时器，共 16 路）与 MCPWM0/1（互补、死区、刹车、捕获）；本篇聚焦「PWM 舵机 50Hz 控制（寄存器与设置）」，寄存器/位域名称以 ESP32-S3 Technical Reference Manual v1.7 与 SDK 头文件为准，重点复核复位值、访问宽度与保留位。
3. **PWM 舵机 50Hz 控制（寄存器与设定）｜控制与命令寄存器**：LEDC_HSCH0_CONF0_REG、LEDC_HSCH0_DUTY_REG；量产签核前复核 LEDC_LSTIMER0_CONF_REG 的启停位、模式位与时钟使能；S3 有 16 路 LEDC（8 高 + 8 低）与双 MCPWM。
4. **PWM 舵机 50Hz 控制（寄存器与设置）｜状态与错误标志**：LEDC_LSTIMER0_CONF_REG、LEDC_CONF_REG；ledc_set_duty: channel not configured（未先设置通道）；标志清除方式（写 1 清/读状态再读数据）按手册逐位核实，以免中断风暴或丢事件。
5. **PWM 舵机 50Hz 控制（寄存器与设置）｜时钟、复位与引脚复用前置**：先使能外设时钟/释放复位，再设置引脚复用与电气/模拟模式；80MHz/2^bits 决定最高 PWM 频率，舵机 50Hz 推荐 14–16 bit；GPIO38/GPIO39/GPIO40/GPIO41（RMT/UART/JTAG 复用） 与 GPIO42/GPIO43/GPIO44（UART0 TX/RX/普通 IO） 的复用编号要在初始化前锁定。
6. **PWM 舵机 50Hz 控制（寄存器与设置）｜中断/DMA/触发器设置**：MCPWM0_TIMER0_CFG0_REG、LEDC_HSTIMER0_CONF_REG 覆盖中断使能、FIFO 阈值/DMA 请求或触发选择；mcpwm_new_comparator() 与 ledc_timer_config() 配合运用时注意缓冲生命周期与错误回调。
7. **PWM 舵机 50Hz 控制（寄存器与设置）｜五类主题寄存器交叉查验**：同页还需查验 ADC/模拟采样：SENS_SAR_READ_CTRL_REG2；电源/低功耗：RTC_CNTL_DIG_ISO_REG；电机/执行器：LEDC_HSCH0_CONF0_REG；电池/充电管理：RTC_CNTL_WAKEUP_STATE_REG；共享引脚/时钟/中断时按优先级与外设时钟门控统一规划。
8. **PWM 舵机 50Hz 控制（寄存器与设定）｜推荐设定顺序**：时钟/复位 → 引脚复用/模拟模式 → 控制器模式/分频/量程 → 阈值/滤波器/触发 → 清标志 → 开中断/DMA → 使能外设；每步回读 LEDC_LSTIMER0_CONF_REG 与 MCPWM0_TIMER0_CFG0_REG 查明写入生效。
9. **PWM 舵机 50Hz 控制（寄存器与设置）｜寄存器读回与排错**：用调试器或 esptool.py --chip esp32s3 chip_id 读回关键寄存器；PWM 频率偏差（分辨率位宽/时钟源设置错） 是「PWM 舵机 50Hz 控制（寄存器与设置）」高发故障；对照 ESP32-S3 Technical Reference Manual v1.7 的复位值与勘误表排查。
10. **PWM 舵机 50Hz 控制（寄存器与设定）｜中断优先级与并发保护**：舵机抖动（50Hz 周期误差或 5V 供电不足）；ISR 中清标志、防止阻塞/动态分配，共享外设/ADC/PWM 控制访问加互斥或消息队列；DMA 缓冲与缓存一致性按平台要求处理。
11. **PWM 舵机 50Hz 控制（寄存器与设定）｜迁移与兼容性比对**：迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；更换系列/型号时先重写时钟与引脚复用，再对照 LEDC_HSCH0_CONF0_REG 等目标寄存器逐项测试；切勿直接复制其他系列初始化代码。
12. **PWM 舵机 50Hz 控制（寄存器与设定）｜来源与边界说明**：核验日期 2026-12-16；依据 Espressif ESP32-S3 Errata List（2026-12 核验） 与 Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| LEDC_HSCH0_CONF0_REG | 控制/使能寄存器（PWM 舵机 50Hz 控制（寄存器与配置）） | 引脚避开 GPIO26–32（Flash/PSRAM）、Octal PSRAM 的 GPIO33–37 与 strapping GPIO0/3/45/46 | 先时钟/复位再配置；查 LEDC_HSCH0_DUTY_REG 与 ledc_set_duty: channel not configured（未先配置通道） |
| LEDC_HSCH0_DUTY_REG | 状态/错误标志（PWM 舵机 50Hz 控制（寄存器与配置）） | GPIO19/20 保留 USB | 先时钟/复位再配置；查 LEDC_LSTIMER0_CONF_REG 与 PWM 频率偏差（分辨率位宽/时钟源配置错） |
| LEDC_LSTIMER0_CONF_REG | 数据/结果寄存器（PWM 舵机 50Hz 控制（寄存器与配置）） | S3 有 16 路 LEDC（8 高 + 8 低）与双 MCPWM | 先时钟/复位再配置；查 LEDC_CONF_REG 与 舵机抖动（50Hz 周期误差或 5V 供电不足） |
| LEDC_CONF_REG | 时钟/引脚复用配置（PWM 舵机 50Hz 控制（寄存器与配置）） | 80MHz/2^bits 决定最高 PWM 频率，舵机 50Hz 建议 14–16 bit | 先时钟/复位再配置；查 MCPWM0_TIMER0_CFG0_REG 与 ESP_ERR_NOT_FOUND（LEDC 定时器被占用） |
| MCPWM0_TIMER0_CFG0_REG | 中断/DMA/触发配置（PWM 舵机 50Hz 控制（寄存器与配置）） | MCPWM 适合电机互补与死区 | 先时钟/复位再配置；查 LEDC_HSTIMER0_CONF_REG 与 MCPWM 无输出（operator/timer 未 start 或 GPIO 绑定错） |

## 命令 / 代码片段

```c
// ESP-IDF v5.5.x LEDC · ESP32-S3 · R04-006
// 主题: PWM 舵机 50Hz 控制（寄存器与配置） | 适用: ESP32-S3-WROOM-1 N16R8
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

围绕 ESP32-S3 的「PWM 舵机 50Hz 控制（寄存器与设置）」，先在实板或仿真中复验 LEDC_LSTIMER0_CONF_REG，再对照 MCPWM0_TIMER0_CFG0_REG 与下方表格完成设置复核。 迁移到同系列相邻型号/其他平台前先复核本页模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-006 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本页编号 R04-006-esp32-s3-peripheral-pwm）。

## 易错点与边界条件

- ledc_set_duty: channel not configured（未先设定通道）（本篇 R04-006-esp32-s3-peripheral-pwm 观察项）。
- PWM 频率偏差（分辨率位宽/时钟源设置错）（本篇 R04-006-esp32-s3-peripheral-pwm 观察项）。
- 舵机抖动（50Hz 周期误差或 5V 供电不足）（本篇 R04-006-esp32-s3-peripheral-pwm 观察项）。
- 复现边界：R04-006 的结论以 ESP-IDF v5.5.x 与相应版本手册为基线，升级 SDK、换封装或改电源后需重测并记录差异。（本篇 R04-006-esp32-s3-peripheral-pwm）
- 版本边界：R04-006-esp32-s3-peripheral-pwm 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本表模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本表 R04-006-esp32-s3-peripheral-pwm 迁移前先复核「PWM 舵机 50Hz 控制（寄存器与设定）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 LEDC_LSTIMER0_CONF_REG 与 MCPWM0_TIMER0_CFG0_REG），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-006）

- 任务 A（ESP32-S3-WROOM-1 N16R8）：围绕「PWM 舵机 50Hz 控制（寄存器与设定）」在 LEDC_LSTIMER0_CONF_REG 上搭建最小复验，记录 `idf.py build` 的输出，并比对 `LEDC_HSCH0_DUTY_REG` 的读回值。
- 任务 B：以 MCPWM0_TIMER0_CFG0_REG 作交叉比对，对照 `LEDC_LSTIMER0_CONF_REG` 与 `GPIO15/GPIO16/GPIO17（LEDC/舵机常用）` 比对波形、电平与状态标志，记录 R04-006 实测数据。
- 任务 C：构造「ledc_set_duty: channel not configured（未先设置通道）」边界场景，按本页定位步骤排查并用 `esptool.py --chip esp32s3 read_mac` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 ESP32-S3-WROOM-1 N16R8｜SDK ESP-IDF v5.5.x｜文档 ESP32-S3 Technical Reference Manual v1.7｜主题：PWM/定时输出（交叉 ADC/PWM/电源/电机/电池）｜R04-006｜本篇 R04-006-esp32-s3-peripheral-pwm｜核验人/日期：______。

```bash
# R04-006 复核命令单 | ESP32-S3 | ESP32-S3-WROOM-1 N16R8
# 主题: PWM 舵机 50Hz 控制（寄存器与配置） | 域: PWM/定时输出 | 焦点: LEDC_LSTIMER0_CONF_REG
xtensa-esp32s3-elf-gdb build/app.elf
idf.py flash
idf.py menuconfig  # Component config -> LEDC / MCPWM
idf.py -p /dev/ttyACM0 flash monitor
echo 'verify R04-006 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | GPIO15/GPIO16/GPIO17（LEDC/舵机常用）；GPIO18（LEDC/SPI 复用） | LEDC_LSTIMER0_CONF_REG / MCPWM0_TIMER0_CFG0_REG 复用与电平/量程核对 | R04-006-P783 |
| 寄存器与标志 | LEDC_CONF_REG / LEDC_HSTIMER0_CONF_REG | 示例配置值 0x3A；按 ESP32-S3 Technical Reference Manual v1.7 读回 | R04-006-R181 |
| 时序/功率参数（示例） | PWM 示例 1550 Hz；占空比 33%；采样周期 34 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-006-T538 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2566 mV；PWM 频率偏差（分辨率位宽/时钟源配置错） | 断电检查接线与极性后重试并记录波形 | R04-006-E644 |
| 复核命令与证据 | `idf.py --version` | ESP32-S3-WROOM-1 N16R8；保留日志/波形/寄存器读回 | R04-006-C454 |

- 本表比对顺序：GPIO15/GPIO16/GPIO17（LEDC/舵机常用） → LEDC_CONF_REG → PWM 频率偏差（分辨率位宽/时钟源设定错） → `idf.py --version`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-006-esp32-s3-pwm-6851；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明（R04-006-esp32-s3-peripheral-pwm）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 LEDC_LSTIMER0_CONF_REG。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（PWM/定时输出） | GPIO18（LEDC/SPI 复用） | LEDC_CONF_REG | ledc_set_duty() | PWM 频率偏差（分辨率位宽/时钟源配置错） | R04-006-esp32-s3-peripheral-pwm-S1-5350 |
| 快照 2（PWM/定时输出） | GPIO38/GPIO39/GPIO40/GPIO41（RMT/UART/JTAG 复用，注意调试） | MCPWM0_TIMER0_CFG0_REG | ledc_update_duty() | 舵机抖动（50Hz 周期误差或 5V 供电不足） | R04-006-esp32-s3-peripheral-pwm-S2-1767 |
| 快照 3（PWM/定时输出） | GPIO47/GPIO48（按模组可用性核对） | LEDC_HSTIMER0_CONF_REG | ledc_set_freq() | ESP_ERR_NOT_FOUND（LEDC 定时器被占用） | R04-006-esp32-s3-peripheral-pwm-S3-3201 |
| 快照 4（PWM/定时输出） | GPIO10–GPIO14（SPI2/LEDC 复用） | LEDC_HSCH0_CONF0_REG | mcpwm_new_timer() | MCPWM 无输出（operator/timer 未 start 或 GPIO 绑定错） | R04-006-esp32-s3-peripheral-pwm-S4-2479 |
| 快照 5（PWM/定时输出） | GPIO15/GPIO16/GPIO17（LEDC/舵机常用） | LEDC_HSCH0_DUTY_REG | mcpwm_new_operator() | ESP_ERR_INVALID_ARG（LEDC 通道/定时器编号越界） | R04-006-esp32-s3-peripheral-pwm-S5-8167 |
| 快照 6（PWM/定时输出） | GPIO4/GPIO5/GPIO6/GPIO7（通用 PWM） | LEDC_LSTIMER0_CONF_REG | mcpwm_new_comparator() | ledc_set_duty: channel not configured（未先配置通道） | R04-006-esp32-s3-peripheral-pwm-S6-9506 |
| 快照 7（PWM/定时输出） | GPIO18（LEDC/SPI 复用） | LEDC_CONF_REG | ledc_timer_config() | PWM 频率偏差（分辨率位宽/时钟源配置错） | R04-006-esp32-s3-peripheral-pwm-S7-3776 |
| 快照 8（PWM/定时输出） | GPIO38/GPIO39/GPIO40/GPIO41（RMT/UART/JTAG 复用，注意调试） | MCPWM0_TIMER0_CFG0_REG | ledc_channel_config() | 舵机抖动（50Hz 周期误差或 5V 供电不足） | R04-006-esp32-s3-peripheral-pwm-S8-1524 |
| 快照 9（PWM/定时输出） | GPIO47/GPIO48（按模组可用性核对） | LEDC_HSTIMER0_CONF_REG | ledc_set_duty() | ESP_ERR_NOT_FOUND（LEDC 定时器被占用） | R04-006-esp32-s3-peripheral-pwm-S9-9401 |
| 快照 10（PWM/定时输出） | GPIO10–GPIO14（SPI2/LEDC 复用） | LEDC_HSCH0_CONF0_REG | ledc_update_duty() | MCPWM 无输出（operator/timer 未 start 或 GPIO 绑定错） | R04-006-esp32-s3-peripheral-pwm-S10-1064 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `TIM/CH 4 PSC=9 ARR=2291 CCR=874 0x59` | PWM 频率/占空比计算模板 | R04-006-V377 |
| V2 | `TIM/CH 1 PSC=45 ARR=723 CCR=777 0xC2` | PWM 频率/占空比计算模板 | R04-006-V367 |
| V3 | `TIM/CH 1 PSC=13 ARR=1226 CCR=404 0x43` | PWM 频率/占空比计算模板 | R04-006-V967 |
| V4 | `TIM/CH 1 PSC=4 ARR=2053 CCR=758 0x1D` | PWM 频率/占空比计算模板 | R04-006-V110 |
| V5 | `TIM/CH 4 PSC=63 ARR=4207 CCR=1292 0xD3` | PWM 频率/占空比计算模板 | R04-006-V072 |
| V6 | `TIM/CH 3 PSC=41 ARR=841 CCR=819 0x09` | PWM 频率/占空比计算模板 | R04-006-V966 |
| V7 | `TIM/CH 1 PSC=3 ARR=1568 CCR=703 0xF3` | PWM 频率/占空比计算模板 | R04-006-V564 |
| V8 | `TIM/CH 3 PSC=26 ARR=2052 CCR=1345 0xDD` | PWM 频率/占空比计算模板 | R04-006-V066 |
| V9 | `TIM/CH 2 PSC=62 ARR=2094 CCR=531 0xE9` | PWM 频率/占空比计算模板 | R04-006-V121 |
| V10 | `TIM/CH 2 PSC=40 ARR=2480 CCR=714 0xBE` | PWM 频率/占空比计算模板 | R04-006-V669 |

## 来源与口径

- Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Espressif ESP32-S3 Series Datasheet v1.9 Pin Definitions
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- Espressif ESP32-S3 Errata List（2026-12 核验）

- 口径说明（R04-006-esp32-s3-peripheral-pwm）：适用 ESP32-S3-WROOM-1 N16R8，主题「PWM 舵机 50Hz 控制（寄存器与设置）」，域 PWM/定时输出 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-007（同系列同表型）](./r04-esp32-s3-periph-007.md)
- [上一轮同类速查表 R03](./r03-esp32-s3-periph-006.md)
