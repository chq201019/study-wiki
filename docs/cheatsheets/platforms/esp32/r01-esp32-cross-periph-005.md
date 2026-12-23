---
title: "ESP32 家族跨型号外设/寄存器速查表：模组/封装差异（ESP32 classic / S2 / S3 / C3 / C6 / C2 / C5 / C61 / H2 / P4）"
description: "ESP32 家族跨型号外设/寄存器速查表：模组/封装差异；适用 ESP32 classic / S2 / S3 / C3 / C6 / C2 / C5 / C61 / H2 / P4 与 ESP-IDF v5.5.x 多目标构建 / arduino-esp32 3.3.x。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/外设/寄存器"
category: "硬件速查表"
platform: "esp32"
sheet_type: "外设/寄存器"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32 家族跨型号 / ESP32 classic / S2 / S3 / C3 / C6 / C2 / C5 / C61 / H2 / P4 / ESP-IDF v5.5.x 多目标构建 / arduino-esp32 3.3.x"
sources:
  - "Espressif ESP-IDF v5.5 Programming Guide, Supported Targets & Migration Guides"
  - "Espressif ESP32 / S2 / S3 / C3 / C6 Datasheet & TRM（2026-12 核验版）"
  - "ESP-IDF Migration Guides: ESP32 to ESP32-S2/S3/C3/C6"
  - "ESP32 家族跨型号 Reference Manual / TRM 外设寄存器章节（2026-12 核验）"
---

# ESP32 家族跨型号外设/寄存器速查表：模组/封装差异（ESP32 classic / S2 / S3 / C3 / C6 / C2 / C5 / C61 / H2 / P4）

> **适用型号/版本**：ESP32 家族跨型号（代表型号：ESP32 classic / S2 / S3 / C3 / C6 / C2 / C5 / C61 / H2 / P4）｜ **SDK/工具链**：ESP-IDF v5.5.x 多目标构建 / arduino-esp32 3.3.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ESP32 classic / S2 / S3 / C3 / C6 / C2 / C5 / C61 / H2 / P4（ESP32 家族跨型号）
- 芯片/内核：Xtensa LX6/LX7 与 RISC-V 32-bit 混合
- 存储/SDK 版本：Flash 2–16 MB、PSRAM 0–16 MB、SRAM 400–768 KB（按型号）；ESP-IDF v5.5.x 多目标构建 / arduino-esp32 3.3.x
- 文档版本：Espressif ESP-IDF v5.5 Programming Guide, Supported Targets & Migration Guides
- 表型/平台组：外设/寄存器（esp32）
- 核验日期：2026-12-16

## 12 个核心要点

1. **模组/封装差异**：关键寄存器/接口 WROOM/WROVER/MINI/PICO/裸片；Flash/PSRAM Octal vs Quad；配置与用法：引脚占用、天线净空、尺寸与认证不同；迁移必须重新画 PCB/核对模组 datasheet；易错/边界：S3 N16R8 的 GPIO33–37 被 Octal PSRAM 占用，不能照搬裸片引脚表。
2. **ADC** 寄存器组：ADC_SAR_ADC1_... / ADC_SAR_ADC2_... / ADC_CTRL_REG / ADC_FILTER_REG / ADC_SAR_START_FORCE_REG；使用要点：12-bit SAR；oneshot 与 continuous 模式；需 eFuse 校准（esp_adc_cal / adc_cali）；限制条件：ADC2 与 Wi-Fi 共用约束（classic）；C3/C6 仅 ADC1；输入 0–VDD33 且需衰减配置；初始化前先确认外设时钟/引脚复用与复位值。
3. **ESP-IDF 目标配置** — 配置入口 idf.py set-target esp32s3 / esp32c3 / esp32c6 / esp32s2 / esp32；不同 target 生成不同 sdkconfig 与分区/链接脚本；切换 target 后需 fullclean/reconfigure；边界条件：同一工程切 target 时旧 build 缓存会报错；使用独立 build 目录；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
4. **Touch / PCNT / MCPWM / LCD_CAM**：关键寄存器/接口 RTC_IO_TOUCH_* / PCNT_* / MCPWM_* / LCD_CAM_*（按型号）；配置与用法：classic/S2/S3 有触摸（S3 有）；PCNT 脉冲计数；MCPWM 电机控制；S3 有 LCD_CAM 摄像头/屏幕接口；易错/边界：按型号外设矩阵确认是否存在；C3/C6 无触摸/MCPWM；P4 有 MIPI。
5. **RNG / 模拟比较器 / 温度** 寄存器组：RNG_* / APB_SARADC / 内部温度传感器；使用要点：真随机数/内部温度（需校准，精度有限）/低功耗比较器（按型号）；限制条件：内部温度不适合作为精密测温；量产需外置温度传感器校准；初始化前先确认外设时钟/引脚复用与复位值。
6. **I2C** — 配置入口 I2C_SCL_LOW_REG / I2C_SCL_HIGH_REG / I2C_SDA_HOLD_REG / I2C_CTR_REG / I2C_CMD_REG；ESP-IDF v5 新 i2c_master/i2c_slave 驱动推荐；旧 i2c_param_config/i2c_master_write_byte 仍可用但将弃用；边界条件：需外部上拉；多从机地址冲突；长线降低速率；总线挂死需恢复 9 时钟；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
7. **TWAI (CAN 2.0)**：关键寄存器/接口 TWAI_MODE_REG / TWAI_BUS_TIMING_0_REG / TWAI_BUS_TIMING_1_REG / TWAI_CMD_REG / TWAI_STATUS_REG；配置与用法：经典 CAN 2.0B（非 CAN-FD）；需外部 3.3V CAN 收发器与 120Ω 终端；支持监听/自检模式；易错/边界：总线错误计数/bus-off 恢复；不是所有型号都有 TWAI（C2 等精简型号无）。
8. **UART** 寄存器组：UART_CLKDIV_REG / UART_CONF0_REG / UART_CONF1_REG / UART_INT_ENA_REG / UART_FIFO_REG；使用要点：UART0 默认日志/下载；UART1/UART2 通用（数量按型号）；支持 DMA/RS485 模式（按型号）；限制条件：GPIO 矩阵映射引脚；流控 CTS/RTS 可配；乱码先查波特率与时钟源；初始化前先确认外设时钟/引脚复用与复位值。
9. **RTC / PMU 低功耗** — 配置入口 RTC_CNTL_OPTIONS0_REG / RTC_CNTL_STATE0_REG / RTC_CNTL_TIMER1_REG；PMU_*（C3/C6）；深睡/Light-sleep/Modem-sleep；唤醒源（定时器/GPIO/触摸/UART）与 RTC 内存保持；边界条件：唤醒源与电流随型号不同；外设漏电/上拉/稳压器需一并优化；调试器连接影响电流测量；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
10. **LEDC (PWM)**：关键寄存器/接口 LEDC_CHn_CONF0_REG / LEDC_CHn_HPOINT_REG / LEDC_TIMERn_CONF_REG / LEDC_DUTY_REG；配置与用法：高速/低速通道，支持渐变、占空比分辨率最高 20-bit（按型号），可映射到任意 GPIO；易错/边界：通道数按型号（classic 16 / S3 8 / C3 6 / C6 6）；LEDC 输出频率与分辨率互相制约。
11. **无线协议选型** 寄存器组：Wi-Fi 4/6、BLE 4.2/5.x、Bluetooth Classic（仅 classic）、802.15.4（C6/H2）；使用要点：按协议选型：Matter/Thread 选 C6/H2；需要经典蓝牙选 classic；音频/显示选 S3/P4；限制条件：S2/C3/C6 无 Bluetooth Classic；不要移植 A2DP/SPP 到这些型号；初始化前先确认外设时钟/引脚复用与复位值。
12. **WDT** — 配置入口 WDTWPROTECT_REG / WDTConfig0_REG / WDTConfig1_REG / WDTFeed_REG；主看门狗与 RTC 看门狗；写保护需先写 key；边界条件：看门狗在深睡/启动阶段行为不同；喂狗需在所有任务路径覆盖；调试时先用最小寄存器读回/状态寄存器确认外设就绪。

## 对照表

| 外设/寄存器组 | 关键寄存器/地址/位域 | 配置/用法要点 | 易错与边界 |
| --- | --- | --- | --- |
| 模组/封装差异 | WROOM/WROVER/MINI/PICO/裸片；Flash/PSRAM Octal vs Quad | 引脚占用、天线净空、尺寸与认证不同；迁移必须重新画 PCB/核对模组 datasheet | S3 N16R8 的 GPIO33–37 被 Octal PSRAM 占用，不能照搬裸片引脚表 |
| ADC | ADC_SAR_ADC1_... / ADC_SAR_ADC2_... / ADC_CTRL_REG / ADC_FILTER_REG / ADC_SAR_START_FORCE_REG | 12-bit SAR；oneshot 与 continuous 模式；需 eFuse 校准（esp_adc_cal / adc_cali） | ADC2 与 Wi-Fi 共用约束（classic）；C3/C6 仅 ADC1；输入 0–VDD33 且需衰减配置 |
| ESP-IDF 目标配置 | idf.py set-target esp32s3 / esp32c3 / esp32c6 / esp32s2 / esp32 | 不同 target 生成不同 sdkconfig 与分区/链接脚本；切换 target 后需 fullclean/reconfigure | 同一工程切 target 时旧 build 缓存会报错；使用独立 build 目录 |
| Touch / PCNT / MCPWM / LCD_CAM | RTC_IO_TOUCH_* / PCNT_* / MCPWM_* / LCD_CAM_*（按型号） | classic/S2/S3 有触摸（S3 有）；PCNT 脉冲计数；MCPWM 电机控制；S3 有 LCD_CAM 摄像头/屏幕接口 | 按型号外设矩阵确认是否存在；C3/C6 无触摸/MCPWM；P4 有 MIPI |
| RNG / 模拟比较器 / 温度 | RNG_* / APB_SARADC / 内部温度传感器 | 真随机数/内部温度（需校准，精度有限）/低功耗比较器（按型号） | 内部温度不适合作为精密测温；量产需外置温度传感器校准 |
| I2C | I2C_SCL_LOW_REG / I2C_SCL_HIGH_REG / I2C_SDA_HOLD_REG / I2C_CTR_REG / I2C_CMD_REG | ESP-IDF v5 新 i2c_master/i2c_slave 驱动推荐；旧 i2c_param_config/i2c_master_write_byte 仍可用但将弃用 | 需外部上拉；多从机地址冲突；长线降低速率；总线挂死需恢复 9 时钟 |

## 命令 / 代码片段

```c
// ESP32 家族跨型号 GPIO / 外设初始化片段（ESP-IDF v5.5，）
#include "driver/gpio.h"
void board_pin_init(void) {
    gpio_config_t io = {
        .pin_bit_mask = 1ULL << 4,          // 以 GPIO4 为例，按表替换
        .mode = GPIO_MODE_INPUT_OUTPUT,
        .pull_up_en = GPIO_PULLUP_ENABLE,
        .pull_down_en = GPIO_PULLDOWN_DISABLE,
        .intr_type = GPIO_INTR_DISABLE
    };
    gpio_config(&io);
    gpio_set_level(GPIO_NUM_4, 1);
    // 外设时钟/驱动按目标外设单独初始化；strapping 引脚先核对启动电平
}
// 备注：模组/封装差异
```

## 使用与核验建议

排查 ESP32 家族跨型号的「模组/封装差异」问题时，先对照本表确认 ESP32 classic / S2 / S3 / C3 / C6 / C2 / C5 / C61 / H2 / P4 的默认态与硬件连接，再验证软件配置；不要一次修改多个寄存器/接线，修复后补一条回归测试防止复发。

## 易错点与边界条件

- 易错点：S3 N16R8 的 GPIO33–37 被 Octal PSRAM 占用，不能照搬裸片引脚表。
- 边界条件：ADC2 与 Wi-Fi 共用约束（classic）；C3/C6 仅 ADC1；输入 0–VDD33 且需衰减配置。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 ESP32 家族跨型号对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 ESP32 classic 迁到 ESP32-S3 时：先核对目标平台 Pin Definitions/设备树中与「模组/封装差异」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「模组/封装差异」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

## 来源与口径

- Espressif ESP-IDF v5.5 Programming Guide, Supported Targets & Migration Guides
- Espressif ESP32 / S2 / S3 / C3 / C6 Datasheet & TRM（2026-12 核验版）
- ESP-IDF Migration Guides: ESP32 to ESP32-S2/S3/C3/C6
- ESP32 家族跨型号 Reference Manual / TRM 外设寄存器章节（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：外设/寄存器 / r01-esp32-cross-periph-003](./r01-esp32-cross-periph-003.md)

---

**上一篇**：[ESP32 家族跨型号外设/寄存器速查表：ESP-IDF 目标配置（ESP32 classic](./r01-esp32-cross-periph-004.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ESP32 家族跨型号外设/寄存器速查表：SYSTIMER / TIMG（ESP32 clas](./r01-esp32-cross-periph-006.md)
