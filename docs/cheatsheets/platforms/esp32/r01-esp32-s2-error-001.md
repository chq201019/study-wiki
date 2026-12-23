---
title: "ESP32-S2 错误码速查表：E (xxx) gpio: GPIO can only be use…（ESP32-S2-WROOM）"
description: "ESP32-S2 错误码速查表：E (xxx) gpio: GPIO can only be use…；适用 ESP32-S2-WROOM 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/错误码"
category: "硬件速查表"
platform: "esp32"
sheet_type: "错误码"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-S2 / ESP32-S2-WROOM / ESP-IDF v5.5.x / arduino-esp32 3.3.x"
sources:
  - "Espressif ESP32-S2 Technical Reference Manual v1.0, Ch.4 GPIO / Ch.5 LEDC"
  - "ESP32-S2 Series Datasheet v1.4 (2024), Pin Definitions"
  - "ESP-IDF v5.5 ESP-IDF Programming Guide, USB OTG & RTC GPIO"
  - "ESP32-S2 官方 Errata / Troubleshooting 与工具错误码文档（2026-12 核验）"
---

# ESP32-S2 错误码速查表：E (xxx) gpio: GPIO can only be use…（ESP32-S2-WROOM）

> **适用型号/版本**：ESP32-S2（代表型号：ESP32-S2-WROOM）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ESP32-S2-WROOM（ESP32-S2）
- 芯片/内核：Xtensa LX7 单核 240 MHz
- 存储/SDK 版本：4 MB SPI Flash 典型；支持外部 PSRAM 与 USB OTG 1.1；ESP-IDF v5.5.x / arduino-esp32 3.3.x
- 文档版本：Espressif ESP32-S2 Technical Reference Manual v1.0, Ch.4 GPIO / Ch.5 LEDC
- 表型/平台组：错误码（esp32）
- 核验日期：2026-12-16

## 12 个核心要点

1. **E (xxx) gpio: GPIO can only be used as input mode / GPIO 34-39 input only**：可能原因：把仅输入引脚（classic ESP32 GPIO34–39）配置为输出；或引脚被 Flash/PSRAM 占用；排查与修复：改用可输出 GPIO；核对模组数据手册占用引脚（classic 6–11，S3 26–37 等）；使用 `esp-idf` GPIO 检查；边界/易误判：不同 ESP32 型号仅输入/占用引脚集合不同，移植时逐脚核对。
2. **Partition table not found / partition ... not found** — 触发条件：分区表未烧录/偏移错/分区名不匹配（nvs/ota/app）；处理步骤：检查分区表 CSV 与 flasher_args.json 的偏移；重烧分区表；确认 `partition_table_offset` 与 bootloader 配置一致；注意：修改分区表后必须重烧 partition-table 与 otadata（视情况）；先保留原始日志/错误码再修改。
3. **E (xxx) usb_serial_jtag: ... / USB 无法识别**：原因 USB D+/D- 接反/未供电/D+ 上拉/驱动/端口选择错误；修复确认 D+ 接 D+、D- 接 D-；3.3V 供电与去耦；检查 udev/驱动；S2/S3 OTG 与 C3/C6 Serial-JTAG 驱动不同；尝试不同 USB 线；边界条件/易错：仅充电线没有数据线无法枚举；开发板 USB 供电不足也会掉线；若修复无效，回到供电、时钟、共地与接线四项复测。
4. **E (xxx) rmt: ... / WS2812 闪烁或无色**：可能原因：RMT 通道/内存块不足/时序参数错误/5V 数据电平不足/电源跌落/共地缺失；排查与修复：复位信号 ≥50us；确认数据电平（3.3V→5V 灯带可加电平转换/74HCT245）；灯带电源 5V 独立供电共地并加大电容；按 IDF 版本用新 rmt API；边界/易误判：长时间灯带从 3.3V 直驱容易不稳定；电源注入与线阻导致末端偏色。
5. **E (xxx) nvs: ... / NVS partition full / not found** — 触发条件：NVS 分区未烧录/分区表名错/键值过多/命名长度超限；处理步骤：检查分区表 nvs 分区；擦除/重烧分区表；删除旧键或扩大分区；检查 `nvs_flash_init` 返回值与 key 长度（≤15 字符）；注意：固件升级/回滚可能保留不兼容数据结构，需版本化/迁移；先保留原始日志/错误码再修改。
6. **E (xxx) wifi: esp_wifi_connect failed / reason code ...**：原因 Wi-Fi 连接失败：SSID/密码/信道/AP 模式/天线/供电/共存配置；修复查看 disconnect reason（201/202/203/15 等）；确认 2.4GHz 与 AP 兼容；检查天线与供电；AP/STA 模式与信道配置；边界条件/易错：C6 Wi-Fi 6 与旧 AP/配置兼容性、BLE/Wi-Fi 共存需实测；若修复无效，回到供电、时钟、共地与接线四项复测。
7. **E (xxx) SPI_FAST_FLASH_BOOT: Failed to verify / flash read err, 1000**：可能原因：Flash 引脚被外设占用/Flash 模式错/模组损坏/供电不足；排查与修复：检查 GPIO6–11（classic）/26–37（S3）是否外接；核对模组 Flash 模式与容量；降低 CPU 频率/Flash 频率测试；检查 3.3V 电源；边界/易误判：模组内部 Flash 引脚不可外接；N16R8 的 Octal PSRAM 还会占用 GPIO33–37。
8. **A fatal error occurred: Failed to connect to ESP32: No serial data received** — 触发条件：串口未进入下载模式/端口错误/驱动/权限/波特率/BOOT 引脚电路；处理步骤：确认端口（USB 转串口 vs USB Serial/JTAG）；按住 BOOT 再复位；检查 TX/RX 交叉、GND、驱动与 dialout 权限；降低波特率 `-b 115200`；注意：ESP32-S3 支持 USB Serial/JTAG 与 UART0 两种下载口，/dev/ttyACM0 与 /dev/ttyUSB0 不可混淆；先保留原始日志/错误码再修改。
9. **rst:0x1 (POWERON_RESET),boot:0x8 (SPI_FAST_FLASH_BOOT) 反复重启**：原因启动模式/Flash 读取失败/看门狗/电源跌落/崩溃重启；修复看完整启动日志与 reset reason；检查 strapping/BOOT 电平、Flash 引脚与模式、供电、WDT 喂狗、panic backtrace；边界条件/易错：上电瞬间外设把 strapping 脚拉错会进入错误启动模式；若修复无效，回到供电、时钟、共地与接线四项复测。
10. **E (xxx) adc: ADC2 ... Wi-Fi conflict / ADC reading unstable**：可能原因：classic ESP32 ADC2 与 Wi-Fi 共用；未校准/衰减配置错/输入阻抗高/电源噪声；排查与修复：Wi-Fi 工作时用 ADC1；按量程设置 attenuation；读取 eFuse 校准值/`adc_cali`；输入加 RC 滤波与缓冲；避免超 VDD33；边界/易误判：C3/C6 只有 ADC1；S3 ADC2 与 Wi-Fi 共存约束查 TRM/IDF 文档。
11. **E (xxx) ledc: ... / PWM 无输出或频率不对** — 触发条件：通道/定时器资源不足/GPIO 复用未配置/频率与分辨率冲突/输出极性；处理步骤：检查 LEDC 通道数（按型号）与 timer 分配；计算 freq/resolution 约束；确认 GPIO 未被其他外设占用；逻辑分析仪测波形；注意：LEDC 高分辨率下频率降低；舵机 50Hz 需足够低分辨率或不同方案；先保留原始日志/错误码再修改。
12. **A fatal error occurred: MD5 of file does not match data in flash!**：原因 Flash 写入后校验失败：Flash 质量/频率模式不匹配/供电不稳/写保护；修复检查 Flash 模式 qio/dio、频率 80/40MHz 与模组匹配；降低写入波特率；换电源线/供电；必要时 erase_flash 重烧；边界条件/易错：不同模组 Flash 厂商/容量不同，不要照抄其他模组的 flash_mode/flash_size；若修复无效，回到供电、时钟、共地与接线四项复测。

## 对照表

| 错误码/现象 | 可能原因 | 排查与修复 | 边界/易误判 |
| --- | --- | --- | --- |
| E (xxx) gpio: GPIO can only be used as input mode / GPIO 34-39 input only | 把仅输入引脚（classic ESP32 GPIO34–39）配置为输出；或引脚被 Flash/PSRAM 占用 | 改用可输出 GPIO；核对模组数据手册占用引脚（classic 6–11，S3 26–37 等）；使用 'esp-idf' GPIO 检查 | 不同 ESP32 型号仅输入/占用引脚集合不同，移植时逐脚核对 |
| Partition table not found / partition ... not found | 分区表未烧录/偏移错/分区名不匹配（nvs/ota/app） | 检查分区表 CSV 与 flasher_args.json 的偏移；重烧分区表；确认 'partition_table_offset' 与 bootloader 配置一致 | 修改分区表后必须重烧 partition-table 与 otadata（视情况） |
| E (xxx) usb_serial_jtag: ... / USB 无法识别 | USB D+/D- 接反/未供电/D+ 上拉/驱动/端口选择错误 | 确认 D+ 接 D+、D- 接 D-；3.3V 供电与去耦；检查 udev/驱动；S2/S3 OTG 与 C3/C6 Serial-JTAG 驱动不同；尝试不同 USB 线 | 仅充电线没有数据线无法枚举；开发板 USB 供电不足也会掉线 |
| E (xxx) rmt: ... / WS2812 闪烁或无色 | RMT 通道/内存块不足/时序参数错误/5V 数据电平不足/电源跌落/共地缺失 | 复位信号 ≥50us；确认数据电平（3.3V→5V 灯带可加电平转换/74HCT245）；灯带电源 5V 独立供电共地并加大电容；按 IDF 版本用新 rmt API | 长时间灯带从 3.3V 直驱容易不稳定；电源注入与线阻导致末端偏色 |
| E (xxx) nvs: ... / NVS partition full / not found | NVS 分区未烧录/分区表名错/键值过多/命名长度超限 | 检查分区表 nvs 分区；擦除/重烧分区表；删除旧键或扩大分区；检查 'nvs_flash_init' 返回值与 key 长度（≤15 字符） | 固件升级/回滚可能保留不兼容数据结构，需版本化/迁移 |
| E (xxx) wifi: esp_wifi_connect failed / reason code ... | Wi-Fi 连接失败：SSID/密码/信道/AP 模式/天线/供电/共存配置 | 查看 disconnect reason（201/202/203/15 等）；确认 2.4GHz 与 AP 兼容；检查天线与供电；AP/STA 模式与信道配置 | C6 Wi-Fi 6 与旧 AP/配置兼容性、BLE/Wi-Fi 共存需实测 |

## 命令 / 代码片段

```c
// ESP32-S2 GPIO / 外设初始化片段（ESP-IDF v5.5，）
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
// 备注：E (xxx) gpio: GPIO can only be use…
```

## 使用与核验建议

在 ESP32-S2-WROOM 上落实「E (xxx) gpio: GPIO can only be use…」时，建议先跑最小例程验证时钟与串口，再接入本表列出的外设/命令；遇到异常按「供电→时钟→复位/BOOT→引脚复用→电平→协议」顺序排除。

## 易错点与边界条件

- 易误判：不同 ESP32 型号仅输入/占用引脚集合不同，移植时逐脚核对。
- 边界条件：检查分区表 CSV 与 flasher_args.json 的偏移；重烧分区表；确认 `partition_table_offset` 与 bootloader 配置一致。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 ESP32-S2 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 ESP32-C2/C5/C61/H2/P4 迁到 ESP32-S3 时：先核对目标平台 Pin Definitions/设备树中与「E (xxx) gpio: GPIO can only be use…」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「E (xxx) gpio: GPIO can only be use…」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

## 来源与口径

- Espressif ESP32-S2 Technical Reference Manual v1.0, Ch.4 GPIO / Ch.5 LEDC
- ESP32-S2 Series Datasheet v1.4 (2024), Pin Definitions
- ESP-IDF v5.5 ESP-IDF Programming Guide, USB OTG & RTC GPIO
- ESP32-S2 官方 Errata / Troubleshooting 与工具错误码文档（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：错误码 / r01-esp32-s2-error-003](./r01-esp32-s2-error-003.md)

---

**上一篇**：[ESP32-S2 API 对照速查表：Bluetooth LE / 蓝牙（ESP32-S2-WR](./r01-esp32-s2-api-005.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ESP32-S2 错误码速查表：Brownout detector was triggered（](./r01-esp32-s2-error-002.md)
