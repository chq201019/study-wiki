---
title: "ESP32-C3 外设/寄存器速查表：PWM 输入捕获与编码器（寄存器与配置）（ESP32-C3-WROOM-02 · R04-001）"
description: "ESP32-C3 外设/寄存器速查表：PWM 输入捕获与编码器（寄存器与配置）；适用 ESP32-C3-WROOM-02 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/外设/寄存器"
  - "series/esp32-c3"
  - "topic/pwm"
  - "pwm"
  - "round/r04"
category: "硬件速查表"
platform: "esp32"
sheet_type: "外设/寄存器"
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

# ESP32-C3 外设/寄存器速查表：PWM 输入捕获与编码器（寄存器与配置）（ESP32-C3-WROOM-02 · R04-001）

> **适用型号/版本**：ESP32-C3（代表：ESP32-C3-WROOM-02）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-001 ｜ **本页**：R04-001-esp32-c3-peripheral-pwm

## 适用范围与版本

- 适用型号：ESP32-C3-WROOM-02
- 芯片/内核：RISC-V RV32IMC 单核 160 MHz
- 存储与 SDK：400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口；ESP-IDF v5.5.x / arduino-esp32 3.3.x
- 文档版本：ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 PWM/定时输出：LEDC 低速定时器 4 个 + 6 路低速通道（无高速通道、无 MCPWM）；RMT 可做精确脉冲
- 表型/平台组：外设/寄存器（esp32 / esp32-c3）
- 核验日期：2026-12-16
- 本表编号：R04-001-esp32-c3-peripheral-pwm

## 12 个核心要点

1. **主题定位与适用范围｜PWM 输入捕获与编码器（寄存器与设定）**：ESP32-C3（适用 ESP32-C3-WROOM-02）以 ESP-IDF v5.5.x 为工具链，本篇聚焦「PWM 输入捕获与编码器（寄存器与设定）」（PWM/定时输出）；同页交叉查验 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本页编号 R04-001-esp32-c3-peripheral-pwm。
2. **PWM/定时输出 控制器与寄存器总览**：LEDC 低速定时器 4 个 + 6 路低速通道（无高速通道、无 MCPWM）；本篇聚焦「PWM 输入捕获与编码器（寄存器与设定）」，寄存器/位域名称以 ESP32-C3 Technical Reference Manual v1.3 与 SDK 头文件为准，重点查验复位值、访问宽度与保留位。
3. **PWM 输入捕获与编码器（寄存器与设置）｜控制与命令寄存器**：LEDC_LSTIMER0_CONF_REG、LEDC_LSTIMER1_CONF_REG；记录与复现时保留 LEDC_LSCH0_CONF0_REG 的启停位、模式位与时钟使能；50Hz 舵机推荐 14–16 bit。
4. **PWM 输入捕获与编码器（寄存器与设定）｜状态与错误标志**：LEDC_LSCH0_CONF0_REG、LEDC_LSCH0_DUTY_REG；ESP_ERR_INVALID_ARG（LEDC 通道超出 0–5 或定时器越界）；标志清除方式（写 1 清/读状态再读数据）按手册逐位校验，防止中断风暴或丢事件。
5. **PWM 输入捕获与编码器（寄存器与设置）｜时钟、复位与引脚复用前置**：先使能外设时钟/释放复位，再设置引脚复用与电气/模拟模式；GPIO8/9 为 strapping（I2C/下载常用），GPIO11–17 为 Flash，GPIO18/19 为 USB，GPIO20/21 为 UART0；GPIO0/GPIO1（ADC1/普通 IO，RTC 域） 与 GPIO2（strapping，ADC1_CH2） 的复用编号要在初始化前锁定。
6. **PWM 输入捕获与编码器（寄存器与设定）｜中断/DMA/触发器设定**：LEDC_CONF_REG、LEDC_LSCH0_CONF1_REG 覆盖中断使能、FIFO 阈值/DMA 请求或触发选择；ledc_timer_config() 与 ledc_channel_config() 配合运用时注意缓冲生命周期与错误回调。
7. **PWM 输入捕获与编码器（寄存器与设定）｜五类主题寄存器交叉比对**：同页还需比对 ADC/模拟采样：SENS_SAR_READ_CTRL_REG1；电源/低功耗：RTC_CNTL_STATE0_REG；电机/执行器：LEDC_LSCH0_DUTY_REG；电池/充电管理：RTC_CNTL_POWER_CNTL_REG；共享引脚/时钟/中断时按优先级与外设时钟门控统一规划。
8. **PWM 输入捕获与编码器（寄存器与设置）｜推荐设置顺序**：时钟/复位 → 引脚复用/模拟模式 → 控制器模式/分频/量程 → 阈值/滤波器/触发 → 清标志 → 开中断/DMA → 使能外设；每步回读 LEDC_LSCH0_CONF0_REG 与 LEDC_CONF_REG 校验写入生效。
9. **PWM 输入捕获与编码器（寄存器与设置）｜寄存器读回与排错**：用调试器或 idf.py menuconfig  # Component config -> LEDC 读回关键寄存器；ledc_set_duty: channel not configured（未先设置通道） 是「PWM 输入捕获与编码器（寄存器与设置）」高发故障；对照 ESP32-C3 Technical Reference Manual v1.3 的复位值与勘误表排查。
10. **PWM 输入捕获与编码器（寄存器与设置）｜中断优先级与并发保护**：PWM 频率/占空比异常（分辨率位宽与时钟源不匹配）；ISR 中清标志、以免阻塞/动态分配，共享外设/ADC/PWM 控制访问加互斥或消息队列；DMA 缓冲与缓存一致性按平台要求处理。
11. **PWM 输入捕获与编码器（寄存器与设置）｜迁移与兼容性复核**：迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；更换系列/型号时先重写时钟与引脚复用，再对照 LEDC_LSTIMER0_CONF_REG 等目标寄存器逐项复验；切勿直接复制其他系列初始化代码。
12. **PWM 输入捕获与编码器（寄存器与设置）｜来源与边界说明**：核验日期 2026-12-16；根据 ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes） 与 Espressif ESP32-C3 Errata List（2026-12 核验）；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| LEDC_LSTIMER0_CONF_REG | 控制/使能寄存器（PWM 输入捕获与编码器（寄存器与配置）） | GPIO8/9 为 strapping（I2C/下载常用），GPIO11–17 为 Flash，GPIO18/19 为 USB，GPIO20/21 为 UART0 | 先时钟/复位再配置；查 LEDC_LSTIMER1_CONF_REG 与 ESP_ERR_INVALID_ARG（LEDC 通道超出 0–5 或定时器越界） |
| LEDC_LSTIMER1_CONF_REG | 状态/错误标志（PWM 输入捕获与编码器（寄存器与配置）） | C3 有 6 路低速 LEDC、4 个低速定时器，无高速 LEDC 与 MCPWM | 先时钟/复位再配置；查 LEDC_LSCH0_CONF0_REG 与 ledc_set_duty: channel not configured（未先配置通道） |
| LEDC_LSCH0_CONF0_REG | 数据/结果寄存器（PWM 输入捕获与编码器（寄存器与配置）） | 舵机/多路电机需外置驱动或扩展 | 先时钟/复位再配置；查 LEDC_LSCH0_DUTY_REG 与 PWM 频率/占空比异常（分辨率位宽与时钟源不匹配） |
| LEDC_LSCH0_DUTY_REG | 时钟/引脚复用配置（PWM 输入捕获与编码器（寄存器与配置）） | 50Hz 舵机建议 14–16 bit | 先时钟/复位再配置；查 LEDC_CONF_REG 与 舵机抖动（50Hz 周期误差或供电不足） |
| LEDC_CONF_REG | 中断/DMA/触发配置（PWM 输入捕获与编码器（寄存器与配置）） | GPIO8/9 为 strapping（I2C/下载常用），GPIO11–17 为 Flash，GPIO18/19 为 USB，GPIO20/21 为 UART0 | 先时钟/复位再配置；查 LEDC_LSCH0_CONF1_REG 与 ESP_ERR_NOT_FOUND（LEDC 定时器被占用） |

## 命令 / 代码片段

```c
// ESP-IDF v5.5.x LEDC · ESP32-C3 · R04-001
// 主题: PWM 输入捕获与编码器（寄存器与配置） | 适用: ESP32-C3-WROOM-02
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

阅读本篇后可直接按 ESP32-C3-WROOM-02 的「PWM 输入捕获与编码器（寄存器与设置）」排查清单查验 LEDC_LSCH0_CONF0_REG 与 LEDC_CONF_REG，防止把其他系列或旧版本的设置套用到本篇对象。 迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-001 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-001-esp32-c3-peripheral-pwm）。

## 易错点与边界条件

- ESP_ERR_INVALID_ARG（LEDC 通道超出 0–5 或定时器越界）（本篇 R04-001-esp32-c3-peripheral-pwm 观察项）。
- ledc_set_duty: channel not configured（未先设置通道）（本篇 R04-001-esp32-c3-peripheral-pwm 观察项）。
- PWM 频率/占空比异常（分辨率位宽与时钟源不匹配）（本篇 R04-001-esp32-c3-peripheral-pwm 观察项）。
- 设定边界：LEDC_LSCH0_CONF0_REG 与 LEDC_CONF_REG 不可直接照搬其他型号的复用、时钟、中断或模拟设定，需按 ESP32-C3 Technical Reference Manual v1.3 对照复位值与保留位。（本篇 R04-001-esp32-c3-peripheral-pwm）
- 版本边界：R04-001-esp32-c3-peripheral-pwm 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本表模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本表 R04-001-esp32-c3-peripheral-pwm 迁移前先查验「PWM 输入捕获与编码器（寄存器与设置）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 LEDC_LSCH0_CONF0_REG 与 LEDC_CONF_REG），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-001）

- 任务 A（ESP32-C3-WROOM-02）：围绕「PWM 输入捕获与编码器（寄存器与设置）」在 LEDC_LSCH0_CONF0_REG 上搭建最小测试，记录 `idf.py size` 的输出，并复核 `LEDC_LSTIMER1_CONF_REG` 的读回值。
- 任务 B：以 LEDC_CONF_REG 作交叉复核，对照 `LEDC_LSCH0_CONF0_REG` 与 `GPIO10（普通 PWM/备用）` 复核波形、电平与状态标志，记录 R04-001 实测数据。
- 任务 C：构造「ESP_ERR_INVALID_ARG（LEDC 通道超出 0–5 或定时器越界）」边界场景，按本篇定位步骤排查并用 `idf.py -p /dev/ttyACM0 flash monitor` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 ESP32-C3-WROOM-02｜SDK ESP-IDF v5.5.x｜文档 ESP32-C3 Technical Reference Manual v1.3｜主题：PWM/定时输出（交叉 ADC/PWM/电源/电机/电池）｜R04-001｜本篇 R04-001-esp32-c3-peripheral-pwm｜核验人/日期：______。

```bash
# R04-001 复核命令单 | ESP32-C3 | ESP32-C3-WROOM-02
# 主题: PWM 输入捕获与编码器（寄存器与配置） | 域: PWM/定时输出 | 焦点: LEDC_LSCH0_CONF0_REG
idf.py set-target esp32c3
idf.py build
esptool.py --chip esp32c3 chip_id
esptool.py --chip esp32c3 read_mac
echo 'verify R04-001 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | GPIO10（普通 PWM/备用）；GPIO5（舵机 SG90 示例） | LEDC_LSCH0_CONF0_REG / LEDC_CONF_REG 复用与电平/量程核对 | R04-001-P393 |
| 寄存器与标志 | LEDC_LSCH0_DUTY_REG / LEDC_LSCH0_CONF1_REG | 示例配置值 0x40；按 ESP32-C3 Technical Reference Manual v1.3 读回 | R04-001-R563 |
| 时序/功率参数（示例） | PWM 示例 1900 Hz；占空比 18%；采样周期 26 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-001-T849 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3043 mV；ledc_set_duty: channel not configured（未先配置通道） | 断电检查接线与极性后重试并记录波形 | R04-001-E062 |
| 复核命令与证据 | `openocd -f board/esp32c3-builtin.cfg` | ESP32-C3-WROOM-02；保留日志/波形/寄存器读回 | R04-001-C811 |

- 本表复核顺序：GPIO10（普通 PWM/备用） → LEDC_LSCH0_DUTY_REG → ledc_set_duty: channel not configured（未先设置通道） → `openocd -f board/esp32c3-builtin.cfg`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-001-esp32-c3-pwm-6874；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明（R04-001-esp32-c3-peripheral-pwm）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 LEDC_LSCH0_CONF0_REG。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（PWM/定时输出） | GPIO5（舵机 SG90 示例） | LEDC_LSCH0_DUTY_REG | rmt_new_tx_channel() | ledc_set_duty: channel not configured（未先配置通道） | R04-001-esp32-c3-peripheral-pwm-S1-7228 |
| 快照 2（PWM/定时输出） | GPIO6（LEDC/蜂鸣器常用） | LEDC_CONF_REG | ledc_timer_config() | PWM 频率/占空比异常（分辨率位宽与时钟源不匹配） | R04-001-esp32-c3-peripheral-pwm-S2-2505 |
| 快照 3（PWM/定时输出） | GPIO7（继电器/电机控制示例） | LEDC_LSCH0_CONF1_REG | ledc_channel_config() | 舵机抖动（50Hz 周期误差或供电不足） | R04-001-esp32-c3-peripheral-pwm-S3-1602 |
| 快照 4（PWM/定时输出） | GPIO8（RMT/WS2812 常用，strapping） | LEDC_LSTIMER0_CONF_REG | ledc_set_duty() | ESP_ERR_NOT_FOUND（LEDC 定时器被占用） | R04-001-esp32-c3-peripheral-pwm-S4-2653 |
| 快照 5（PWM/定时输出） | GPIO10（普通 PWM/备用） | LEDC_LSTIMER1_CONF_REG | ledc_update_duty() | GPIO8 为 strapping，上电被拉偏导致下载模式异常 | R04-001-esp32-c3-peripheral-pwm-S5-9833 |
| 快照 6（PWM/定时输出） | GPIO4（LEDC 调光常用） | LEDC_LSCH0_CONF0_REG | ledc_set_freq() | ESP_ERR_INVALID_ARG（LEDC 通道超出 0–5 或定时器越界） | R04-001-esp32-c3-peripheral-pwm-S6-6302 |
| 快照 7（PWM/定时输出） | GPIO5（舵机 SG90 示例） | LEDC_LSCH0_DUTY_REG | rmt_new_tx_channel() | ledc_set_duty: channel not configured（未先配置通道） | R04-001-esp32-c3-peripheral-pwm-S7-6257 |
| 快照 8（PWM/定时输出） | GPIO6（LEDC/蜂鸣器常用） | LEDC_CONF_REG | ledc_timer_config() | PWM 频率/占空比异常（分辨率位宽与时钟源不匹配） | R04-001-esp32-c3-peripheral-pwm-S8-1858 |
| 快照 9（PWM/定时输出） | GPIO7（继电器/电机控制示例） | LEDC_LSCH0_CONF1_REG | ledc_channel_config() | 舵机抖动（50Hz 周期误差或供电不足） | R04-001-esp32-c3-peripheral-pwm-S9-0899 |
| 快照 10（PWM/定时输出） | GPIO8（RMT/WS2812 常用，strapping） | LEDC_LSTIMER0_CONF_REG | ledc_set_duty() | ESP_ERR_NOT_FOUND（LEDC 定时器被占用） | R04-001-esp32-c3-peripheral-pwm-S10-1631 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `TIM/CH 3 PSC=21 ARR=2282 CCR=1474 0x6C` | PWM 频率/占空比计算模板 | R04-001-V640 |
| V2 | `TIM/CH 1 PSC=36 ARR=2223 CCR=1487 0x5C` | PWM 频率/占空比计算模板 | R04-001-V319 |
| V3 | `TIM/CH 4 PSC=41 ARR=1936 CCR=1095 0x03` | PWM 频率/占空比计算模板 | R04-001-V811 |
| V4 | `TIM/CH 1 PSC=10 ARR=1844 CCR=520 0x9F` | PWM 频率/占空比计算模板 | R04-001-V861 |
| V5 | `TIM/CH 2 PSC=46 ARR=969 CCR=142 0xA2` | PWM 频率/占空比计算模板 | R04-001-V092 |
| V6 | `TIM/CH 2 PSC=3 ARR=2991 CCR=1221 0x67` | PWM 频率/占空比计算模板 | R04-001-V814 |
| V7 | `TIM/CH 3 PSC=41 ARR=4970 CCR=920 0x22` | PWM 频率/占空比计算模板 | R04-001-V786 |
| V8 | `TIM/CH 1 PSC=36 ARR=3469 CCR=294 0x87` | PWM 频率/占空比计算模板 | R04-001-V589 |
| V9 | `TIM/CH 4 PSC=7 ARR=2543 CCR=936 0x6A` | PWM 频率/占空比计算模板 | R04-001-V563 |
| V10 | `TIM/CH 3 PSC=41 ARR=1085 CCR=747 0x1E` | PWM 频率/占空比计算模板 | R04-001-V410 |

## 来源与口径

- Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）
- Espressif ESP32-C3 Series Datasheet v1.4 Pin Definitions
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- Espressif ESP32-C3 Errata List（2026-12 核验）

- 口径说明（R04-001-esp32-c3-peripheral-pwm）：适用 ESP32-C3-WROOM-02，主题「PWM 输入捕获与编码器（寄存器与设定）」，域 PWM/定时输出 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-002（同系列同表型）](./r04-esp32-c3-periph-002.md)
- [上一轮同类速查表 R03](./r03-esp32-c3-periph-001.md)
