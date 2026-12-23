---
title: "ESP32-C3 外设/寄存器速查表：RMT（ESP32-C3-WROOM-02）"
description: "ESP32-C3 外设/寄存器速查表：RMT；适用 ESP32-C3-WROOM-02 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/外设/寄存器"
category: "硬件速查表"
platform: "esp32"
sheet_type: "外设/寄存器"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-C3 / ESP32-C3-WROOM-02 / ESP-IDF v5.5.x / arduino-esp32 3.3.x"
sources:
  - "Espressif ESP32-C3 Technical Reference Manual v1.3, Ch.4 GPIO / Ch.5 IO MUX"
  - "ESP32-C3 Series Datasheet v1.4 (2024), Pin Definitions"
  - "ESP-IDF v5.5 ESP-IDF Programming Guide, GPIO & USB Serial/JTAG"
  - "ESP32-C3 Reference Manual / TRM 外设寄存器章节（2026-12 核验）"
---

# ESP32-C3 外设/寄存器速查表：RMT（ESP32-C3-WROOM-02）

> **适用型号/版本**：ESP32-C3（代表型号：ESP32-C3-WROOM-02）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ESP32-C3-WROOM-02（ESP32-C3）
- 芯片/内核：RISC-V 单核 160 MHz（RV32IMC）
- 存储/SDK 版本：4 MB SPI Flash 典型；400 KB SRAM；无 PSRAM 扩展接口；ESP-IDF v5.5.x / arduino-esp32 3.3.x
- 文档版本：Espressif ESP32-C3 Technical Reference Manual v1.3, Ch.4 GPIO / Ch.5 IO MUX
- 表型/平台组：外设/寄存器（esp32）
- 核验日期：2026-12-16

## 12 个核心要点

1. **RMT**：关键寄存器/接口 RMT_CHnCONF0_REG / RMT_CHnCONF1_REG / RMT_CHnSTATUS_REG / RMT_CHnDATA_REG；配置与用法：红外收发/WS2812 等自定义脉冲时序；支持载波与内存块（RAM）；易错/边界：通道与内存块有限；新 IDF 用 rmt_tx/rmt_rx 新 API，旧 API 已弃用。
2. **I2C** 寄存器组：I2C_SCL_LOW_REG / I2C_SCL_HIGH_REG / I2C_SDA_HOLD_REG / I2C_CTR_REG / I2C_CMD_REG；使用要点：ESP-IDF v5 新 i2c_master/i2c_slave 驱动推荐；旧 i2c_param_config/i2c_master_write_byte 仍可用但将弃用；限制条件：需外部上拉；多从机地址冲突；长线降低速率；总线挂死需恢复 9 时钟；初始化前先确认外设时钟/引脚复用与复位值。
3. **TWAI (CAN 2.0)** — 配置入口 TWAI_MODE_REG / TWAI_BUS_TIMING_0_REG / TWAI_BUS_TIMING_1_REG / TWAI_CMD_REG / TWAI_STATUS_REG；经典 CAN 2.0B（非 CAN-FD）；需外部 3.3V CAN 收发器与 120Ω 终端；支持监听/自检模式；边界条件：总线错误计数/bus-off 恢复；不是所有型号都有 TWAI（C2 等精简型号无）；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
4. **低功耗 RTC/LP**：关键寄存器/接口 RTC_CNTL / PMU / LP_GPIO0–5；配置与用法：支持深睡、Light-sleep；RTC GPIO 数量少（GPIO0–5）；易错/边界：深睡唤醒源有限；GPIO 保持与唤醒配置查 TRM。
5. **GPIO / IO_MUX** 寄存器组：GPIO_OUT_REG / GPIO_ENABLE_REG / IO_MUX_GPIOn_REG / GPIO_PINn_REG；使用要点：GPIO 矩阵 + IO_MUX 选择直连外设；GPIO_PINn_REG 配置驱动强度、上下拉、输入使能；限制条件：复位后多数 GPIO 为高阻；strapping 与 Flash/PSRAM 占用引脚要避开；初始化前先确认外设时钟/引脚复用与复位值。
6. **HMAC / AES / SHA / RSA / RNG** — 配置入口 HMAC_* / AES_* / SHA_* / RSA_* / RNG_*；硬件加解密与安全启动；密钥可存 eFuse 或 HMAC 外设；边界条件：安全启动/Flash 加密启用后烧录与调试流程改变；密钥不可泄露且需备份；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
7. **RISC-V 中断 / CLINT**：关键寄存器/接口 PLIC/CLINT（RISC-V 平台中断控制器）；配置与用法：ESP-IDF 抽象中断分配；外部 GPIO 中断通过 GPIO_INTR 配置；易错/边界：与 Xtensa 中断分配不同；迁移时不要假设固定中断号。
8. **RTC / PMU 低功耗** 寄存器组：RTC_CNTL_OPTIONS0_REG / RTC_CNTL_STATE0_REG / RTC_CNTL_TIMER1_REG；PMU_*（C3/C6）；使用要点：深睡/Light-sleep/Modem-sleep；唤醒源（定时器/GPIO/触摸/UART）与 RTC 内存保持；限制条件：唤醒源与电流随型号不同；外设漏电/上拉/稳压器需一并优化；调试器连接影响电流测量；初始化前先确认外设时钟/引脚复用与复位值。
9. **Bluetooth LE / Classic** — 配置入口 BLE_CTRL / BLE_PHY / RADIO 寄存器（协议栈管理）；classic 支持 BT Classic + BLE 4.2；S2 无蓝牙；S3/C3/C6 支持 BLE；H2 支持 BLE+802.15.4；边界条件：协议栈占用内存大；Classic 蓝牙仅 classic ESP32 支持；Bluedroid/NimBLE 二选一；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
10. **DAC（classic/S2）**：关键寄存器/接口 DAC_DAC1/DAC2 或 RTC 数字寄存器；配置与用法：8-bit DAC 输出 GPIO25/26（classic）；S2 引脚按 datasheet；输出带载能力有限；易错/边界：S3/C3/C6 无 DAC；需要模拟输出改用 PWM+RC/I2C DAC/PWM 音频。
11. **WDT** 寄存器组：WDTWPROTECT_REG / WDTConfig0_REG / WDTConfig1_REG / WDTFeed_REG；使用要点：主看门狗与 RTC 看门狗；写保护需先写 key；限制条件：看门狗在深睡/启动阶段行为不同；喂狗需在所有任务路径覆盖；初始化前先确认外设时钟/引脚复用与复位值。
12. **RTC_GPIO** — 配置入口 RTC_GPIO_OUT_REG / RTC_GPIO_ENABLE_REG / RTC_GPIO_PAD_REG；RTC 域 GPIO 可在深睡保持与作为唤醒源；支持 RTC 中断/ULP 访问；边界条件：数量有限（classic/S2/S3 约 GPIO0–21 中部分；C3/C6 仅 LP GPIO0–5/0–7）；调试时先用最小寄存器读回/状态寄存器确认外设就绪。

## 对照表

| 外设/寄存器组 | 关键寄存器/地址/位域 | 配置/用法要点 | 易错与边界 |
| --- | --- | --- | --- |
| RMT | RMT_CHnCONF0_REG / RMT_CHnCONF1_REG / RMT_CHnSTATUS_REG / RMT_CHnDATA_REG | 红外收发/WS2812 等自定义脉冲时序；支持载波与内存块（RAM） | 通道与内存块有限；新 IDF 用 rmt_tx/rmt_rx 新 API，旧 API 已弃用 |
| I2C | I2C_SCL_LOW_REG / I2C_SCL_HIGH_REG / I2C_SDA_HOLD_REG / I2C_CTR_REG / I2C_CMD_REG | ESP-IDF v5 新 i2c_master/i2c_slave 驱动推荐；旧 i2c_param_config/i2c_master_write_byte 仍可用但将弃用 | 需外部上拉；多从机地址冲突；长线降低速率；总线挂死需恢复 9 时钟 |
| TWAI (CAN 2.0) | TWAI_MODE_REG / TWAI_BUS_TIMING_0_REG / TWAI_BUS_TIMING_1_REG / TWAI_CMD_REG / TWAI_STATUS_REG | 经典 CAN 2.0B（非 CAN-FD）；需外部 3.3V CAN 收发器与 120Ω 终端；支持监听/自检模式 | 总线错误计数/bus-off 恢复；不是所有型号都有 TWAI（C2 等精简型号无） |
| 低功耗 RTC/LP | RTC_CNTL / PMU / LP_GPIO0–5 | 支持深睡、Light-sleep；RTC GPIO 数量少（GPIO0–5） | 深睡唤醒源有限；GPIO 保持与唤醒配置查 TRM |
| GPIO / IO_MUX | GPIO_OUT_REG / GPIO_ENABLE_REG / IO_MUX_GPIOn_REG / GPIO_PINn_REG | GPIO 矩阵 + IO_MUX 选择直连外设；GPIO_PINn_REG 配置驱动强度、上下拉、输入使能 | 复位后多数 GPIO 为高阻；strapping 与 Flash/PSRAM 占用引脚要避开 |
| HMAC / AES / SHA / RSA / RNG | HMAC_* / AES_* / SHA_* / RSA_* / RNG_* | 硬件加解密与安全启动；密钥可存 eFuse 或 HMAC 外设 | 安全启动/Flash 加密启用后烧录与调试流程改变；密钥不可泄露且需备份 |

## 命令 / 代码片段

```c
// ESP32-C3 GPIO / 外设初始化片段（ESP-IDF v5.5，）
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
// 备注：RMT
```

## 使用与核验建议

把本表当作 ESP32-C3 的「RMT」检查单：硬件上先查 ESP32-C3-WROOM-02 的引脚复用/电平与去耦，软件上再核对时钟、初始化顺序与错误处理，最后用逻辑分析仪或示波器复测。

## 易错点与边界条件

- 易错点：通道与内存块有限；新 IDF 用 rmt_tx/rmt_rx 新 API，旧 API 已弃用。
- 边界条件：需外部上拉；多从机地址冲突；长线降低速率；总线挂死需恢复 9 时钟。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 ESP32-C3 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 ESP32-S3 迁到 ESP32-C3 时：先核对目标平台 Pin Definitions/设备树中与「RMT」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「RMT」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

## 来源与口径

- Espressif ESP32-C3 Technical Reference Manual v1.3, Ch.4 GPIO / Ch.5 IO MUX
- ESP32-C3 Series Datasheet v1.4 (2024), Pin Definitions
- ESP-IDF v5.5 ESP-IDF Programming Guide, GPIO & USB Serial/JTAG
- ESP32-C3 Reference Manual / TRM 外设寄存器章节（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：外设/寄存器 / r01-esp32-c3-periph-006](./r01-esp32-c3-periph-006.md)

---

**上一篇**：[ESP32-C3 外设/寄存器速查表：HMAC / AES / SHA / RSA / RNG（](./r01-esp32-c3-periph-012.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ESP32-C3 引脚映射速查表：GPIO2 / GPIO8 / GPIO9（ESP32-C3](./r01-esp32-c3-pinout-001.md)
