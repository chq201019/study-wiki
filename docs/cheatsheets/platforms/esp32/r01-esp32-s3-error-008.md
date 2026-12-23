---
title: "ESP32-S3 错误码速查表：E (xxx) ledc: ... / PWM 无输出或频率不对（ESP32-S3-Zero）"
description: "ESP32-S3 错误码速查表：E (xxx) ledc: ... / PWM 无输出或频率不对；适用 ESP32-S3-Zero 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/错误码"
category: "硬件速查表"
platform: "esp32"
sheet_type: "错误码"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-S3 / ESP32-S3-Zero / ESP-IDF v5.5.x / arduino-esp32 3.3.x"
sources:
  - "Espressif ESP32-S3 Technical Reference Manual v1.8, Ch.4 GPIO / Ch.5 LEDC / Ch.7 RMT"
  - "ESP32-S3 Series Datasheet v1.7 (2025), Section 2 Pin Definitions"
  - "ESP-IDF v5.5 ESP-IDF Programming Guide, GPIO & RTC GPIO / Octal SPI / USB OTG"
  - "ESP32-S3 官方 Errata / Troubleshooting 与工具错误码文档（2026-12 核验）"
---

# ESP32-S3 错误码速查表：E (xxx) ledc: ... / PWM 无输出或频率不对（ESP32-S3-Zero）

> **适用型号/版本**：ESP32-S3（代表型号：ESP32-S3-Zero）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ESP32-S3-Zero（ESP32-S3）
- 芯片/内核：Xtensa LX7 双核 240 MHz，向量指令 PIE
- 存储/SDK 版本：8 MB Flash / 8 MB Octal PSRAM（N16R8）；N8R2 为 8 MB Flash / 2 MB Quad PSRAM；ESP-IDF v5.5.x / arduino-esp32 3.3.x
- 文档版本：Espressif ESP32-S3 Technical Reference Manual v1.8, Ch.4 GPIO / Ch.5 LEDC / Ch.7 RMT
- 表型/平台组：错误码（esp32）
- 核验日期：2026-12-16

## 12 个核心要点

1. **E (xxx) ledc: ... / PWM 无输出或频率不对**：可能原因：通道/定时器资源不足/GPIO 复用未配置/频率与分辨率冲突/输出极性；排查与修复：检查 LEDC 通道数（按型号）与 timer 分配；计算 freq/resolution 约束；确认 GPIO 未被其他外设占用；逻辑分析仪测波形；边界/易误判：LEDC 高分辨率下频率降低；舵机 50Hz 需足够低分辨率或不同方案。
2. **A fatal error occurred: MD5 of file does not match data in flash!** — 触发条件：Flash 写入后校验失败：Flash 质量/频率模式不匹配/供电不稳/写保护；处理步骤：检查 Flash 模式 qio/dio、频率 80/40MHz 与模组匹配；降低写入波特率；换电源线/供电；必要时 erase_flash 重烧；注意：不同模组 Flash 厂商/容量不同，不要照抄其他模组的 flash_mode/flash_size；先保留原始日志/错误码再修改。
3. **E (xxx) SPI_FAST_FLASH_BOOT: Failed to verify / flash read err, 1000**：原因 Flash 引脚被外设占用/Flash 模式错/模组损坏/供电不足；修复检查 GPIO6–11（classic）/26–37（S3）是否外接；核对模组 Flash 模式与容量；降低 CPU 频率/Flash 频率测试；检查 3.3V 电源；边界条件/易错：模组内部 Flash 引脚不可外接；N16R8 的 Octal PSRAM 还会占用 GPIO33–37；若修复无效，回到供电、时钟、共地与接线四项复测。
4. **rst:0x1 (POWERON_RESET),boot:0x8 (SPI_FAST_FLASH_BOOT) 反复重启**：可能原因：启动模式/Flash 读取失败/看门狗/电源跌落/崩溃重启；排查与修复：看完整启动日志与 reset reason；检查 strapping/BOOT 电平、Flash 引脚与模式、供电、WDT 喂狗、panic backtrace；边界/易误判：上电瞬间外设把 strapping 脚拉错会进入错误启动模式。
5. **E (xxx) i2c: / i2c.master: I2C transaction timeout / NACK** — 触发条件：I2C 从机无应答：地址错/接线/上拉缺失/供电/总线挂死/线太长；处理步骤：扫描地址（0x3C 等）；确认 4.7kΩ 上拉到 3.3V；缩短线；降低速率到 100kHz；用逻辑分析仪看波形；总线挂死发 9 时钟恢复；注意：ESP32 的 ADC2/strapping 引脚误用也会导致外设无输出，先核对引脚；先保留原始日志/错误码再修改。
6. **USB Serial/JTAG 端口不出现/无法下载**：原因 USB 线仅充电/D+/D- 接反/驱动/端口模式/供电；修复换数据线；确认 GPIO19/20 或板载 USB 口；检查 /dev/ttyACM*；安装/配置 udev；按住 BOOT 复位；检查 3.3V/EN；边界条件/易错：S3 的 USB Serial/JTAG 与 UART0 是两个口；不同开发板 USB 转串口芯片/接线不同；若修复无效，回到供电、时钟、共地与接线四项复测。
7. **E (xxx) esp_image: invalid segment ... / image validation failed**：可能原因：应用镜像损坏或分区表/镜像格式不匹配（target 不对/OTA 镜像不完整）；排查与修复：重新 build 并烧录；确认目标芯片与 idf.py set-target 一致；检查分区表 OTA 分区大小是否足够；边界/易误判：跨型号烧录 app.bin（如 S3 镜像烧到 C3）会直接报镜像格式错误。
8. **E (xxx) adc: ADC2 ... Wi-Fi conflict / ADC reading unstable** — 触发条件：classic ESP32 ADC2 与 Wi-Fi 共用；未校准/衰减配置错/输入阻抗高/电源噪声；处理步骤：Wi-Fi 工作时用 ADC1；按量程设置 attenuation；读取 eFuse 校准值/`adc_cali`；输入加 RC 滤波与缓冲；避免超 VDD33；注意：C3/C6 只有 ADC1；S3 ADC2 与 Wi-Fi 共存约束查 TRM/IDF 文档；先保留原始日志/错误码再修改。
9. **Stack smashing protect failure!**：原因栈溢出：局部大数组/深递归/任务栈过小/中断栈；修复增大任务栈 `xTaskCreate(..., stack_size, ...)`；大缓冲用 static/堆或 PSRAM；避免中断中深调用；启用 stack canary 定位；边界条件/易错：默认任务栈在 IDF 与 Arduino 封装下不同，不能照搬；若修复无效，回到供电、时钟、共地与接线四项复测。
10. **A fatal error occurred: Failed to connect to ESP32: No serial data received**：可能原因：串口未进入下载模式/端口错误/驱动/权限/波特率/BOOT 引脚电路；排查与修复：确认端口（USB 转串口 vs USB Serial/JTAG）；按住 BOOT 再复位；检查 TX/RX 交叉、GND、驱动与 dialout 权限；降低波特率 `-b 115200`；边界/易误判：ESP32-S3 支持 USB Serial/JTAG 与 UART0 两种下载口，/dev/ttyACM0 与 /dev/ttyUSB0 不可混淆。
11. **E (xxx) twai: bus-off / CAN 无数据** — 触发条件：CAN 总线无终端/收发器接线/共地/波特率不匹配/收发器 5V vs 3.3V；处理步骤：两端 120Ω 终端；CANH/CANL 双绞线；共地；检查 SN65HVD230 3.3V 供电与 TX/RX 引脚；确认波特率一致；错误计数与恢复；注意：ESP32 TWAI 不能做 CAN-FD；与 5V CAN 收发器连接需确认逻辑电平；先保留原始日志/错误码再修改。
12. **E (xxx) esp_ota_ops: OTA image validation failed / invalid app state**：原因 OTA 镜像不完整/签名校验失败/分区大小不足/版本回滚；修复检查 OTA 分区大小、镜像完整性、签名与版本号；HTTP 下载校验 Content-Length/SHA；保留可回滚的 factory/ota 分区；边界条件/易错：断电/升级中断可能停留在待验证状态，需回滚机制；若修复无效，回到供电、时钟、共地与接线四项复测。

## 对照表

| 错误码/现象 | 可能原因 | 排查与修复 | 边界/易误判 |
| --- | --- | --- | --- |
| E (xxx) ledc: ... / PWM 无输出或频率不对 | 通道/定时器资源不足/GPIO 复用未配置/频率与分辨率冲突/输出极性 | 检查 LEDC 通道数（按型号）与 timer 分配；计算 freq/resolution 约束；确认 GPIO 未被其他外设占用；逻辑分析仪测波形 | LEDC 高分辨率下频率降低；舵机 50Hz 需足够低分辨率或不同方案 |
| A fatal error occurred: MD5 of file does not match data in flash! | Flash 写入后校验失败：Flash 质量/频率模式不匹配/供电不稳/写保护 | 检查 Flash 模式 qio/dio、频率 80/40MHz 与模组匹配；降低写入波特率；换电源线/供电；必要时 erase_flash 重烧 | 不同模组 Flash 厂商/容量不同，不要照抄其他模组的 flash_mode/flash_size |
| E (xxx) SPI_FAST_FLASH_BOOT: Failed to verify / flash read err, 1000 | Flash 引脚被外设占用/Flash 模式错/模组损坏/供电不足 | 检查 GPIO6–11（classic）/26–37（S3）是否外接；核对模组 Flash 模式与容量；降低 CPU 频率/Flash 频率测试；检查 3.3V 电源 | 模组内部 Flash 引脚不可外接；N16R8 的 Octal PSRAM 还会占用 GPIO33–37 |
| rst:0x1 (POWERON_RESET),boot:0x8 (SPI_FAST_FLASH_BOOT) 反复重启 | 启动模式/Flash 读取失败/看门狗/电源跌落/崩溃重启 | 看完整启动日志与 reset reason；检查 strapping/BOOT 电平、Flash 引脚与模式、供电、WDT 喂狗、panic backtrace | 上电瞬间外设把 strapping 脚拉错会进入错误启动模式 |
| E (xxx) i2c: / i2c.master: I2C transaction timeout / NACK | I2C 从机无应答：地址错/接线/上拉缺失/供电/总线挂死/线太长 | 扫描地址（0x3C 等）；确认 4.7kΩ 上拉到 3.3V；缩短线；降低速率到 100kHz；用逻辑分析仪看波形；总线挂死发 9 时钟恢复 | ESP32 的 ADC2/strapping 引脚误用也会导致外设无输出，先核对引脚 |
| USB Serial/JTAG 端口不出现/无法下载 | USB 线仅充电/D+/D- 接反/驱动/端口模式/供电 | 换数据线；确认 GPIO19/20 或板载 USB 口；检查 /dev/ttyACM*；安装/配置 udev；按住 BOOT 复位；检查 3.3V/EN | S3 的 USB Serial/JTAG 与 UART0 是两个口；不同开发板 USB 转串口芯片/接线不同 |

## 命令 / 代码片段

```c
// ESP32-S3 GPIO / 外设初始化片段（ESP-IDF v5.5，）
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
// 备注：E (xxx) ledc: ... / PWM 无输出或频率不对
```

## 使用与核验建议

在 ESP32-S3-Zero 上落实「E (xxx) ledc: ... / PWM 无输出或频率不对」时，建议先跑最小例程验证时钟与串口，再接入本表列出的外设/命令；遇到异常按「供电→时钟→复位/BOOT→引脚复用→电平→协议」顺序排除。

## 易错点与边界条件

- 易误判：LEDC 高分辨率下频率降低；舵机 50Hz 需足够低分辨率或不同方案。
- 边界条件：检查 Flash 模式 qio/dio、频率 80/40MHz 与模组匹配；降低写入波特率；换电源线/供电；必要时 erase_flash 重烧。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 ESP32-S3 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 ESP32-S3 迁到 ESP32-C3 时：先核对目标平台 Pin Definitions/设备树中与「E (xxx) ledc: ... / PWM 无输出或频率不对」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「E (xxx) ledc: ... / PWM 无输出或频率不对」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

## 来源与口径

- Espressif ESP32-S3 Technical Reference Manual v1.8, Ch.4 GPIO / Ch.5 LEDC / Ch.7 RMT
- ESP32-S3 Series Datasheet v1.7 (2025), Section 2 Pin Definitions
- ESP-IDF v5.5 ESP-IDF Programming Guide, GPIO & RTC GPIO / Octal SPI / USB OTG
- ESP32-S3 官方 Errata / Troubleshooting 与工具错误码文档（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：错误码 / r01-esp32-s3-error-007](./r01-esp32-s3-error-007.md)

---

**上一篇**：[ESP32-S3 错误码速查表：E (xxx) rmt: ... / WS2812 闪烁或无色（](./r01-esp32-s3-error-007.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ESP32-S3 错误码速查表：rst:0x1 (POWERON_RESET),boot:0x8](./r01-esp32-s3-error-009.md)
