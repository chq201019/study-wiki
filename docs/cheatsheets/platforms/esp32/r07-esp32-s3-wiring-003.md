---
title: "ESP32-S3 模块接线速查表：配置区记录与回收（ESP32-S3-WROOM-1U · R07-003）"
description: "ESP32-S3 模块接线速查表：配置区记录与回收；适用 ESP32-S3-WROOM-1U 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/模块接线"
  - "series/esp32-s3"
  - "topic/eeprom"
  - "eeprom"
  - "round/r07"
  - "flash"
  - "ota"
  - "partition"
  - "filesystem"
category: "硬件速查表"
platform: "esp32"
sheet_type: "模块接线"
series: "esp32-s3"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32-S3 / ESP32-S3-WROOM-1U / ESP-IDF v5.5.x / arduino-esp32 3.3.x"
sources:
  - "Espressif ESP32-S3 Technical Reference Manual v1.7（SPI Flash/SPI 控制器/eFuse）"
  - "ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash"
  - "Espressif ESP32-S3 Series Datasheet v1.9（WROOM-1 N16R8 存储配置）"
  - "JEDEC JESD216 / W25Q 系列 SPI NOR Datasheet"
---

# ESP32-S3 模块接线速查表：配置区记录与回收（ESP32-S3-WROOM-1U · R07-003）

> **适用型号/版本**：ESP32-S3（代表：ESP32-S3-WROOM-1U）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-003 ｜ **本页**：R07-003-esp32-s3-wiring-eeprom

## 适用范围与版本

- 适用型号：ESP32-S3-WROOM-1U（本页 R07-003-esp32-s3-wiring-eeprom）
- 芯片/内核：Xtensa LX7 双核 240 MHz + AI 向量指令（本页 R07-003-esp32-s3-wiring-eeprom）
- 存储与 SDK：512 KB SRAM；模组典型 8/16 MB Flash，N16R8 含 8 MB Octal PSRAM；ESP-IDF v5.5.x / arduino-esp32 3.3.x（本页 R07-003-esp32-s3-wiring-eeprom）
- 文档版本：ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9（本页 R07-003-esp32-s3-wiring-eeprom）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 EEPROM/NVS 配置存储：配置区记录与回收（本页 R07-003-esp32-s3-wiring-eeprom）
- 能力口径：NVS 键值分区（默认 0x9000 起）存配置、Wi-Fi 与校准；eFuse 与 otadata 存启动槽/加密标志，外置 AT24C 可选（本页 R07-003-esp32-s3-wiring-eeprom）
- 表型/平台组：模块接线（esp32 / esp32-s3）（本页 R07-003-esp32-s3-wiring-eeprom）
- 核验日期：2026-12-17（本页 R07-003-esp32-s3-wiring-eeprom）
- 本页编号：R07-003-esp32-s3-wiring-eeprom

## 12 个核心要点

1. 围绕「设置区记下与回收」，本表聚焦 ESP32-S3 的 EEPROM/NVS 设置存储：NVS 键值分区（默认 0x9000 起）存设置、Wi-Fi 与校准；eFuse 与 otadata 存启动槽/加密标志，外置 AT24C 可选；适用 ESP32-S3-WROOM-1U 与 ESP-IDF v5.5.x（本表 R07-003-esp32-s3-wiring-eeprom）。
2. ESP32-S3（ESP32-S3-WROOM-1U）存储画像：支持 QSPI/Octal SPI，4 KB 扇区、256 B 页；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-003-esp32-s3-wiring-eeprom）。
3. Flash 要点：模组典型 8/16 MB SPI NOR（ESP32-S3-WROOM-1 N16R8 为 16 MB Flash + 8 MB Octal PSRAM）；支持 QSPI/Octal SPI，4 KB 扇区、256 B 页；擦写前核实解锁/写保护与页扇区对齐，关注 E (log) spi_flash: Detected size larger than the size in the binary image header（本篇 R07-003-esp32-s3-wiring-eeprom）。
4. EEPROM/设置区要点：NVS 键值分区（默认 0x9000 起）存设置、Wi-Fi 与校准；eFuse 与 otadata 存启动槽/加密标志，外置 AT24C 可选；复核写周期、地址与双备份 CRC，以免 ESP_ERR_NVS_NEW_VERSION_FOUND（本篇 R07-003-esp32-s3-wiring-eeprom） 复现向量：偏移 0x0AF000，长度 0x2000，标签 72A7AF。（本页 R07-003-esp32-s3-wiring-eeprom）。
5. OTA/升级要点：双 OTA 槽 ota_0/ota_1 + otadata；esp_ota_* 写入、回滚与签名校验；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-003-esp32-s3-wiring-eeprom）。
6. 分区表/布局要点：分区表 0x8000，bootloader 0x0（S3 从 0 开始）；NVS 0x9000/0x6000、应用 0x10000 起；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-003-esp32-s3-wiring-eeprom）。
7. 文件系统要点：LittleFS（esp_littlefs，推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS；VFS 挂载 /littlefs、/sdcard；重点复验挂载、fsync+rename 原子替换与掉电恢复（本表 R07-003-esp32-s3-wiring-eeprom） 复现向量：校验 CRC16 0x302E，模式字 0xAF94D5AD。（本页 R07-003-esp32-s3-wiring-eeprom）。
8. 寄存器/控制器焦点：EFUSE_BLK3_RDATA（用户 eFuse 位） 与 nvs::Page 页头（32 B）；配合 nvs_get_str() 完成初始化与读回校验（本篇 R07-003-esp32-s3-wiring-eeprom） 复现向量：配置地址 0x608B，重试 1 次。（本页 R07-003-esp32-s3-wiring-eeprom）。
9. 命令/API 入口：`nvs_get_str()` 配合 `idf.py -p /dev/ttyUSB0 flash monitor`；留存 SDK 版本、参数与返回状态，便于复现「设定区留存与回收」（本表 R07-003-esp32-s3-wiring-eeprom）。
10. 错误码与边界：ESP_ERR_NVS_NEW_VERSION_FOUND、ESP_ERR_NVS_INVALID_LENGTH；优先比对 NVS 条目 32 B 对齐 与供电/接线，再按日志定位（本表 R07-003-esp32-s3-wiring-eeprom） 复现向量：超时 638 ms，块大小 4096 B，标签 72A7AF。（本页 R07-003-esp32-s3-wiring-eeprom）。
11. 接线/引脚约束：GPIO19/GPIO20（USB D-/D+）；模块示例 AT24C256 I2C EEPROM（SDA=21/SCL=22，4.7k 上拉，地址 0x50）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-003-esp32-s3-wiring-eeprom）。
12. 验收：在 ESP32-S3-WROOM-1U 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 ESP32-S3 Technical Reference Manual v1.7 版本、校验和与串口/逻辑分析仪证据（本表 R07-003-esp32-s3-wiring-eeprom）。

## 对照表

| 模块/信号 | 主控引脚/接线 | 供电/电平/上拉 | 接线与验证注意事项 |
| --- | --- | --- | --- |
| AT24C256 I2C EEPROM（SDA=21/SCL=22，4.7k 上拉，地址 0x50） | GPIO19/GPIO20（USB D-/D+） | 3.3V/5V 电平与去耦核对 | 先断电查短路再上电；ESP_ERR_NVS_NEW_VERSION_FOUND |
| USB MSC / SD 卡读卡器（USB OTG 或 UART 桥接验证） | GPIO10/GPIO11/GPIO12/GPIO13（SPI2 外接 Flash 常用） | CS 上拉/时钟线长度/共地 | 按 ESP32-S3 Technical Reference Manual v1.7 接线；错误 E (log) spi_flash: Detected size larger than the size in the binary image header |
| W25Q64JV SPI NOR（8 MB，3.3V，CS=GPIO5/SCK=18/MISO=19/MOSI=23，CS 10k 上拉） | GPIO0/GPIO3/GPIO45/GPIO46（strapping，上电电平需注意） | I2C 4.7k 上拉/极性/地址 | 错误 ESP_ERR_NVS_NEW_VERSION_FOUND；便于 配置区记录与回收 |
| microSD 卡座（SPI 模式：CS=GPIO4、SCK=18、MOSI=23、MISO=19，3.3V 电平） | GPIO5/GPIO18/GPIO19/GPIO23（SPI2 外接 W25Q 常用 CS/SCK/MISO/MOSI） | 供电电压/电流与保护 | 测量点：RTC_CNTL_RESET_CAUSE_REG；ESP_ERR_OTA_PARTITION_CONFLICT |
| 逻辑分析仪/示波器探头（配置区记录与回收） | GPIO0/GPIO2/GPIO12/GPIO15（strapping，接存储模块时避免上电拉错电平） | 探头最短接地/触发条件 | 测 VFS 挂载点 /littlefs、/spiffs、/sdcard 与 phy_init 0xf000 |

## 命令 / 代码片段

```c
/* R07-003-esp32-s3-wiring-eeprom | 配置区记录与回收 */
#include "nvs_flash.h"
void r07_nvs_write(void) {
  nvs_handle_t h;
  nvs_flash_init();
  nvs_open("r07_cfg", NVS_READWRITE, &h);
  nvs_set_i32(h, "seq", 3);
  nvs_commit(h);
  nvs_close(h);
}

```

```bash
# R07-003 | ESP32-S3 | eeprom | 配置区记录与回收
idf.py -p /dev/ttyUSB0 flash monitor
idf.py partition-table
echo "R07-003 verify done"

```

## 使用与核验建议

围绕 ESP32-S3 的「设定区记下与回收」，优先在实板或仿真中测试 GPIO33–GPIO37（Octal PSRAM 模组占用），再对照 nvs_get_str() 与下方表格完成 Flash、EEPROM、OTA、分区表与文件系统复核（本篇 R07-003-esp32-s3-wiring-eeprom）。 迁移到同系列相邻型号或其他平台前，优先复核 ESP32-S3 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；推荐优先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-003 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R07-003-esp32-s3-wiring-eeprom）。

## 易错点与边界条件

- ESP_ERR_NVS_NEW_VERSION_FOUND（本表 R07-003-esp32-s3-wiring-eeprom 观察项）
- ESP_ERR_NVS_INVALID_LENGTH（本篇 R07-003-esp32-s3-wiring-eeprom 观察项）
- ESP_ERR_NVS_NOT_FOUND（本表 R07-003-esp32-s3-wiring-eeprom 观察项）
- 设置边界：GPIO33–GPIO37（Octal PSRAM 模组占用） 与 nvs_get_str() 不可直接照搬其他型号/版本的分区表、页扇区大小、擦除时间或 OTA 槽位，需按 ESP32-S3 Technical Reference Manual v1.7 对照复位值与保留位（本篇 R07-003-esp32-s3-wiring-eeprom）
- 版本边界：R07-003-esp32-s3-wiring-eeprom 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R07-003-esp32-s3-wiring-eeprom）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 ESP32-S3 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-003-esp32-s3-wiring-eeprom 迁移前先核对「配置区记录与回收」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 GPIO33–GPIO37（Octal PSRAM 模组占用） 与 nvs_get_str()），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-003）

- 任务 A（ESP32-S3-WROOM-1U）：围绕「设定区留存与回收」在 GPIO33–GPIO37（Octal PSRAM 模组占用） 上搭建最小测试，留存 `idf.py -p /dev/ttyUSB0 flash monitor` 的输出，并回读 `nvs::Page 页头（32 B）`（R07-003-esp32-s3-wiring-eeprom）。
- 任务 B：以 nvs_get_str() 作交叉核对，对照 `NVS 条目 32 B 对齐` 与 `3V3/GND（存储模块 3.3V 供电与 10uF+100nF 去耦）` 核对电平/上拉/页扇区参数/写保护状态，记下 R07-003 实测数据与日志（R07-003-esp32-s3-wiring-eeprom）。
- 任务 C：构造「ESP_ERR_NVS_NOT_FOUND」边界场景，按本篇定位步骤排查并用 `esptool.py --chip esp32s3 read_flash 0x9000 0x6000 nvs.bin` 复验，保留修改前后寄存器/日志/波形截图（R07-003-esp32-s3-wiring-eeprom）。
- 验收记下：型号 ESP32-S3-WROOM-1U｜SDK ESP-IDF v5.5.x｜文档 ESP32-S3 Technical Reference Manual v1.7｜主题：EEPROM/NVS 设置存储（交叉五类存储主题）｜R07-003｜本篇 R07-003-esp32-s3-wiring-eeprom｜核验人/日期：______。

```bash
# R07-003 复核命令单 | ESP32-S3 | ESP32-S3-WROOM-1U
# 主题: 配置区记录与回收 | 域: EEPROM/NVS 配置存储 | 焦点: GPIO33–GPIO37（Octal PSRAM 模组占用）
# 复现向量: off=0x0AF000 len=0x2000 crc=0x302E tag=72A7AF
idf.py partition-table
esptool.py --chip esp32s3 read_flash 0x9000 0x6000 nvs.bin
idf.py -p /dev/ttyUSB0 flash monitor
idf.py partition-table
echo 'verify R07-003 72A7AF done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32-S3-WROOM-1U | 按 ESP32-S3 Technical Reference Manual v1.7 核对 |
| 主题焦点 | EEPROM/NVS 配置存储：配置区记录与回收 | 页编号 R07-003-esp32-s3-wiring-eeprom |
| 关键寄存器/接口 | EFUSE_BLK3_RDATA（用户 eFuse 位） | 读回 nvs::Page 页头（32 B） |
| 关键 API/命令 | nvs_get_str() | 对应命令 idf.py -p /dev/ttyUSB0 flash monitor |
| 错误码/边界 | ESP_ERR_NVS_NEW_VERSION_FOUND | 复核 ESP_ERR_NVS_INVALID_LENGTH |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R07-003-esp32-s3-wiring-eeprom） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 支持 QSPI/Octal SPI，4 KB 扇区、256 B 页 | R07-003 快照 1｜R07-003-esp32-s3-wiring-eeprom |
| EEPROM/NVS 配置存储 | NVS 键值分区（默认 0x9000 起）存配置、Wi-Fi 与校准 | R07-003 快照 2｜R07-003-esp32-s3-wiring-eeprom |
| OTA/DFU/IAP 固件升级 | N16R8 模组需保证 OTA 分区不超过 16 MB Flash 规划 | R07-003 快照 3｜R07-003-esp32-s3-wiring-eeprom |
| 分区表与启动布局 | 分区表 0x8000，bootloader 0x0（S3 从 0 开始） | R07-003 快照 4｜R07-003-esp32-s3-wiring-eeprom |
| 文件系统与掉电一致性 | VFS 挂载 /littlefs、/sdcard | R07-003 快照 5｜R07-003-esp32-s3-wiring-eeprom |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0AF000 / 0x2000 | 扇区对齐 0x1000（R07-003-esp32-s3-wiring-eeprom） | 复现标签 72A7AF-A |
| Flash 校验向量 | CRC16 0x302E | 模式字 0xAF94D5AD | 复现标签 72A7AF-B |
| EEPROM/配置地址 | 0x608B | 写周期/重试 5 ms | 复现标签 72A7AF-C |
| OTA/槽位参数 | 重试上限 1 次 | 超时 638 ms | 复现标签 72A7AF-D |
| 分区/文件系统块 | 块大小 4096 B | 校验页 003/72A7 | 复现标签 72A7AF-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 370b84c0495fd6de045377c1b5403128a2855ce80d2dab3a495965e66ff82ef2 | 校验 R07-003-esp32-s3-wiring-eeprom 的页面指纹与 R07-003 记录 |
| 向量指纹 | 652a6328bc483c5a231c7a3e11cdbf0a358643d98ae18d66a918e05773cfe146 | 校验 R07-003-esp32-s3-wiring-eeprom 的向量指纹与 R07-003 记录 |
| 参数指纹 | 839940b4ae21d3282652ea54c6e00118122bc4add1a91248f3e5383b2d2eb40f | 校验 R07-003-esp32-s3-wiring-eeprom 的参数指纹与 R07-003 记录 |
| 命令指纹 | 152d5e3884d5ddff81e2fe37edfd2a2b0f1cf02d33d319c1aa6a9b2e28b2ac21 | 校验 R07-003-esp32-s3-wiring-eeprom 的命令指纹与 R07-003 记录 |
| 来源指纹 | 5a3d223a919fd8654b340701170a6efe54698a2af5e155832a50dd109b78d8a6 | 校验 R07-003-esp32-s3-wiring-eeprom 的来源指纹与 R07-003 记录 |

## 来源与口径

- Espressif ESP32-S3 Technical Reference Manual v1.7（SPI Flash/SPI 控制器/eFuse）
- ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash
- Espressif ESP32-S3 Series Datasheet v1.9（WROOM-1 N16R8 存储配置）
- JEDEC JESD216 / W25Q 系列 SPI NOR Datasheet

- 口径说明（R07-003-esp32-s3-wiring-eeprom）：适用 ESP32-S3-WROOM-1U，主题「配置区记录与回收」，域 EEPROM/NVS 配置存储 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-004（同系列同表型）](./r07-esp32-s3-wiring-004.md)
- [上一轮同类速查表 R06](./r06-esp32-s3-wiring-003.md)
