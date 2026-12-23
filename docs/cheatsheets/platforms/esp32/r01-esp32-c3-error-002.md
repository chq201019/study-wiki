---
title: "ESP32-C3 错误码速查表：E (xxx) twai: bus-off / CAN 无数据（ESP32-C3-DevKitM-1）"
description: "ESP32-C3 错误码速查表：E (xxx) twai: bus-off / CAN 无数据；适用 ESP32-C3-DevKitM-1 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/错误码"
category: "硬件速查表"
platform: "esp32"
sheet_type: "错误码"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-C3 / ESP32-C3-DevKitM-1 / ESP-IDF v5.5.x / arduino-esp32 3.3.x"
sources:
  - "Espressif ESP32-C3 Technical Reference Manual v1.3, Ch.4 GPIO / Ch.5 IO MUX"
  - "ESP32-C3 Series Datasheet v1.4 (2024), Pin Definitions"
  - "ESP-IDF v5.5 ESP-IDF Programming Guide, GPIO & USB Serial/JTAG"
  - "ESP32-C3 官方 Errata / Troubleshooting 与工具错误码文档（2026-12 核验）"
---

# ESP32-C3 错误码速查表：E (xxx) twai: bus-off / CAN 无数据（ESP32-C3-DevKitM-1）

> **适用型号/版本**：ESP32-C3（代表型号：ESP32-C3-DevKitM-1）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ESP32-C3-DevKitM-1（ESP32-C3）
- 芯片/内核：RISC-V 单核 160 MHz（RV32IMC）
- 存储/SDK 版本：4 MB SPI Flash 典型；400 KB SRAM；无 PSRAM 扩展接口；ESP-IDF v5.5.x / arduino-esp32 3.3.x
- 文档版本：Espressif ESP32-C3 Technical Reference Manual v1.3, Ch.4 GPIO / Ch.5 IO MUX
- 表型/平台组：错误码（esp32）
- 核验日期：2026-12-16

## 12 个核心要点

1. **E (xxx) twai: bus-off / CAN 无数据**：可能原因：CAN 总线无终端/收发器接线/共地/波特率不匹配/收发器 5V vs 3.3V；排查与修复：两端 120Ω 终端；CANH/CANL 双绞线；共地；检查 SN65HVD230 3.3V 供电与 TX/RX 引脚；确认波特率一致；错误计数与恢复；边界/易误判：ESP32 TWAI 不能做 CAN-FD；与 5V CAN 收发器连接需确认逻辑电平。
2. **E (xxx) gpio: GPIO can only be used as input mode / GPIO 34-39 input only** — 触发条件：把仅输入引脚（classic ESP32 GPIO34–39）配置为输出；或引脚被 Flash/PSRAM 占用；处理步骤：改用可输出 GPIO；核对模组数据手册占用引脚（classic 6–11，S3 26–37 等）；使用 `esp-idf` GPIO 检查；注意：不同 ESP32 型号仅输入/占用引脚集合不同，移植时逐脚核对；先保留原始日志/错误码再修改。
3. **E (xxx) wifi: esp_wifi_connect failed / reason code ...**：原因 Wi-Fi 连接失败：SSID/密码/信道/AP 模式/天线/供电/共存配置；修复查看 disconnect reason（201/202/203/15 等）；确认 2.4GHz 与 AP 兼容；检查天线与供电；AP/STA 模式与信道配置；边界条件/易错：C6 Wi-Fi 6 与旧 AP/配置兼容性、BLE/Wi-Fi 共存需实测；若修复无效，回到供电、时钟、共地与接线四项复测。
4. **E (xxx) SPI_FAST_FLASH_BOOT: Failed to verify / flash read err, 1000**：可能原因：Flash 引脚被外设占用/Flash 模式错/模组损坏/供电不足；排查与修复：检查 GPIO6–11（classic）/26–37（S3）是否外接；核对模组 Flash 模式与容量；降低 CPU 频率/Flash 频率测试；检查 3.3V 电源；边界/易误判：模组内部 Flash 引脚不可外接；N16R8 的 Octal PSRAM 还会占用 GPIO33–37。
5. **invalid header: 0xffffffff** — 触发条件：Flash 空白/未烧录 bootloader 或分区表，或烧录地址错；处理步骤：烧录 bootloader+partition-table+app 到正确偏移；检查分区表偏移（经典 ESP32 bootloader 0x1000，S3 0x0 等按 IDF 生成）；注意：不要依赖旧教程固定偏移；用 `idf.py flash` 或构建生成的 flasher_args.json；先保留原始日志/错误码再修改。
6. **Partition table not found / partition ... not found**：原因分区表未烧录/偏移错/分区名不匹配（nvs/ota/app）；修复检查分区表 CSV 与 flasher_args.json 的偏移；重烧分区表；确认 `partition_table_offset` 与 bootloader 配置一致；边界条件/易错：修改分区表后必须重烧 partition-table 与 otadata（视情况）；若修复无效，回到供电、时钟、共地与接线四项复测。
7. **E (xxx) nvs: ... / NVS partition full / not found**：可能原因：NVS 分区未烧录/分区表名错/键值过多/命名长度超限；排查与修复：检查分区表 nvs 分区；擦除/重烧分区表；删除旧键或扩大分区；检查 `nvs_flash_init` 返回值与 key 长度（≤15 字符）；边界/易误判：固件升级/回滚可能保留不兼容数据结构，需版本化/迁移。
8. **rst:0x1 (POWERON_RESET),boot:0x8 (SPI_FAST_FLASH_BOOT) 反复重启** — 触发条件：启动模式/Flash 读取失败/看门狗/电源跌落/崩溃重启；处理步骤：看完整启动日志与 reset reason；检查 strapping/BOOT 电平、Flash 引脚与模式、供电、WDT 喂狗、panic backtrace；注意：上电瞬间外设把 strapping 脚拉错会进入错误启动模式；先保留原始日志/错误码再修改。
9. **E (xxx) esp_image: invalid segment ... / image validation failed**：原因应用镜像损坏或分区表/镜像格式不匹配（target 不对/OTA 镜像不完整）；修复重新 build 并烧录；确认目标芯片与 idf.py set-target 一致；检查分区表 OTA 分区大小是否足够；边界条件/易错：跨型号烧录 app.bin（如 S3 镜像烧到 C3）会直接报镜像格式错误；若修复无效，回到供电、时钟、共地与接线四项复测。
10. **E (xxx) adc: ADC2 ... Wi-Fi conflict / ADC reading unstable**：可能原因：classic ESP32 ADC2 与 Wi-Fi 共用；未校准/衰减配置错/输入阻抗高/电源噪声；排查与修复：Wi-Fi 工作时用 ADC1；按量程设置 attenuation；读取 eFuse 校准值/`adc_cali`；输入加 RC 滤波与缓冲；避免超 VDD33；边界/易误判：C3/C6 只有 ADC1；S3 ADC2 与 Wi-Fi 共存约束查 TRM/IDF 文档。
11. **A fatal error occurred: MD5 of file does not match data in flash!** — 触发条件：Flash 写入后校验失败：Flash 质量/频率模式不匹配/供电不稳/写保护；处理步骤：检查 Flash 模式 qio/dio、频率 80/40MHz 与模组匹配；降低写入波特率；换电源线/供电；必要时 erase_flash 重烧；注意：不同模组 Flash 厂商/容量不同，不要照抄其他模组的 flash_mode/flash_size；先保留原始日志/错误码再修改。
12. **E (xxx) rmt: ... / WS2812 闪烁或无色**：原因 RMT 通道/内存块不足/时序参数错误/5V 数据电平不足/电源跌落/共地缺失；修复复位信号 ≥50us；确认数据电平（3.3V→5V 灯带可加电平转换/74HCT245）；灯带电源 5V 独立供电共地并加大电容；按 IDF 版本用新 rmt API；边界条件/易错：长时间灯带从 3.3V 直驱容易不稳定；电源注入与线阻导致末端偏色；若修复无效，回到供电、时钟、共地与接线四项复测。

## 对照表

| 错误码/现象 | 可能原因 | 排查与修复 | 边界/易误判 |
| --- | --- | --- | --- |
| E (xxx) twai: bus-off / CAN 无数据 | CAN 总线无终端/收发器接线/共地/波特率不匹配/收发器 5V vs 3.3V | 两端 120Ω 终端；CANH/CANL 双绞线；共地；检查 SN65HVD230 3.3V 供电与 TX/RX 引脚；确认波特率一致；错误计数与恢复 | ESP32 TWAI 不能做 CAN-FD；与 5V CAN 收发器连接需确认逻辑电平 |
| E (xxx) gpio: GPIO can only be used as input mode / GPIO 34-39 input only | 把仅输入引脚（classic ESP32 GPIO34–39）配置为输出；或引脚被 Flash/PSRAM 占用 | 改用可输出 GPIO；核对模组数据手册占用引脚（classic 6–11，S3 26–37 等）；使用 'esp-idf' GPIO 检查 | 不同 ESP32 型号仅输入/占用引脚集合不同，移植时逐脚核对 |
| E (xxx) wifi: esp_wifi_connect failed / reason code ... | Wi-Fi 连接失败：SSID/密码/信道/AP 模式/天线/供电/共存配置 | 查看 disconnect reason（201/202/203/15 等）；确认 2.4GHz 与 AP 兼容；检查天线与供电；AP/STA 模式与信道配置 | C6 Wi-Fi 6 与旧 AP/配置兼容性、BLE/Wi-Fi 共存需实测 |
| E (xxx) SPI_FAST_FLASH_BOOT: Failed to verify / flash read err, 1000 | Flash 引脚被外设占用/Flash 模式错/模组损坏/供电不足 | 检查 GPIO6–11（classic）/26–37（S3）是否外接；核对模组 Flash 模式与容量；降低 CPU 频率/Flash 频率测试；检查 3.3V 电源 | 模组内部 Flash 引脚不可外接；N16R8 的 Octal PSRAM 还会占用 GPIO33–37 |
| invalid header: 0xffffffff | Flash 空白/未烧录 bootloader 或分区表，或烧录地址错 | 烧录 bootloader+partition-table+app 到正确偏移；检查分区表偏移（经典 ESP32 bootloader 0x1000，S3 0x0 等按 IDF 生成） | 不要依赖旧教程固定偏移；用 'idf.py flash' 或构建生成的 flasher_args.json |
| Partition table not found / partition ... not found | 分区表未烧录/偏移错/分区名不匹配（nvs/ota/app） | 检查分区表 CSV 与 flasher_args.json 的偏移；重烧分区表；确认 'partition_table_offset' 与 bootloader 配置一致 | 修改分区表后必须重烧 partition-table 与 otadata（视情况） |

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
// 备注：E (xxx) twai: bus-off / CAN 无数据
```

## 使用与核验建议

用于 ESP32-C3 项目评审时，可按「E (xxx) twai: bus-off / CAN 无数据」逐条对照本表：每条给出设计依据/测试记录/责任人，并确认 ESP32-C3-DevKitM-1 的引脚占用、电平与 SDK 版本一致后再冻结方案。

## 易错点与边界条件

- 易误判：ESP32 TWAI 不能做 CAN-FD；与 5V CAN 收发器连接需确认逻辑电平。
- 边界条件：改用可输出 GPIO；核对模组数据手册占用引脚（classic 6–11，S3 26–37 等）；使用 `esp-idf` GPIO 检查。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 ESP32-C3 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 ESP32-S3 迁到 ESP32-C3 时：先核对目标平台 Pin Definitions/设备树中与「E (xxx) twai: bus-off / CAN 无数据」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「E (xxx) twai: bus-off / CAN 无数据」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

## 来源与口径

- Espressif ESP32-C3 Technical Reference Manual v1.3, Ch.4 GPIO / Ch.5 IO MUX
- ESP32-C3 Series Datasheet v1.4 (2024), Pin Definitions
- ESP-IDF v5.5 ESP-IDF Programming Guide, GPIO & USB Serial/JTAG
- ESP32-C3 官方 Errata / Troubleshooting 与工具错误码文档（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：错误码 / r01-esp32-c3-error-006](./r01-esp32-c3-error-006.md)

---

**上一篇**：[ESP32-C3 错误码速查表：E (xxx) esp_ota_ops: OTA image v](./r01-esp32-c3-error-001.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ESP32-C3 错误码速查表：A fatal error occurred: Failed t](./r01-esp32-c3-error-003.md)
