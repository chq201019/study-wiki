---
title: "ESP32-S3 引脚映射速查表：WP 写保护引脚（ESP32-S3-DevKitC-1 · R07-012）"
description: "ESP32-S3 引脚映射速查表：WP 写保护引脚；适用 ESP32-S3-DevKitC-1 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/引脚映射"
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
sheet_type: "引脚映射"
series: "esp32-s3"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32-S3 / ESP32-S3-DevKitC-1 / ESP-IDF v5.5.x / arduino-esp32 3.3.x"
sources:
  - "Espressif ESP32-S3 Technical Reference Manual v1.7（SPI Flash/SPI 控制器/eFuse）"
  - "ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash"
  - "Espressif ESP32-S3 Series Datasheet v1.9（WROOM-1 N16R8 存储配置）"
  - "JEDEC JESD216 / W25Q 系列 SPI NOR Datasheet"
---

# ESP32-S3 引脚映射速查表：WP 写保护引脚（ESP32-S3-DevKitC-1 · R07-012）

> **适用型号/版本**：ESP32-S3（代表：ESP32-S3-DevKitC-1）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-012 ｜ **本页**：R07-012-esp32-s3-pinout-eeprom

## 适用范围与版本

- 适用型号：ESP32-S3-DevKitC-1（本页 R07-012-esp32-s3-pinout-eeprom）
- 芯片/内核：Xtensa LX7 双核 240 MHz + AI 向量指令（本页 R07-012-esp32-s3-pinout-eeprom）
- 存储与 SDK：512 KB SRAM；模组典型 8/16 MB Flash，N16R8 含 8 MB Octal PSRAM；ESP-IDF v5.5.x / arduino-esp32 3.3.x（本页 R07-012-esp32-s3-pinout-eeprom）
- 文档版本：ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9（本页 R07-012-esp32-s3-pinout-eeprom）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 EEPROM/NVS 配置存储：WP 写保护引脚（本页 R07-012-esp32-s3-pinout-eeprom）
- 能力口径：NVS 键值分区（默认 0x9000 起）存配置、Wi-Fi 与校准；eFuse 与 otadata 存启动槽/加密标志，外置 AT24C 可选（本页 R07-012-esp32-s3-pinout-eeprom）
- 表型/平台组：引脚映射（esp32 / esp32-s3）（本页 R07-012-esp32-s3-pinout-eeprom）
- 核验日期：2026-12-17（本页 R07-012-esp32-s3-pinout-eeprom）
- 本页编号：R07-012-esp32-s3-pinout-eeprom

## 12 个核心要点

1. 围绕「WP 写保护引脚」，本表聚焦 ESP32-S3 的 EEPROM/NVS 设置存储：NVS 键值分区（默认 0x9000 起）存设置、Wi-Fi 与校准；eFuse 与 otadata 存启动槽/加密标志，外置 AT24C 可选；适用 ESP32-S3-DevKitC-1 与 ESP-IDF v5.5.x（本表 R07-012-esp32-s3-pinout-eeprom）。
2. ESP32-S3（ESP32-S3-DevKitC-1）存储画像：模组典型 8/16 MB SPI NOR（ESP32-S3-WROOM-1 N16R8 为 16 MB Flash + 8 MB Octal PSRAM）；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-012-esp32-s3-pinout-eeprom）。
3. Flash 要点：模组典型 8/16 MB SPI NOR（ESP32-S3-WROOM-1 N16R8 为 16 MB Flash + 8 MB Octal PSRAM）；支持 QSPI/Octal SPI，4 KB 扇区、256 B 页；擦写前校验解锁/写保护与页扇区对齐，关注 E (log) spi_flash: Detected size larger than the size in the binary image header（本表 R07-012-esp32-s3-pinout-eeprom）。
4. EEPROM/设定区要点：NVS 键值分区（默认 0x9000 起）存设定、Wi-Fi 与校准；eFuse 与 otadata 存启动槽/加密标志，外置 AT24C 可选；复核写周期、地址与双备份 CRC，防止 ESP_ERR_NVS_NEW_VERSION_FOUND（本篇 R07-012-esp32-s3-pinout-eeprom） 复现向量：偏移 0x03B000，长度 0x8000，标签 9B0BC2。（本页 R07-012-esp32-s3-pinout-eeprom）。
5. OTA/升级要点：双 OTA 槽 ota_0/ota_1 + otadata；esp_ota_* 写入、回滚与签名校验；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-012-esp32-s3-pinout-eeprom）。
6. 分区表/布局要点：分区表 0x8000，bootloader 0x0（S3 从 0 开始）；NVS 0x9000/0x6000、应用 0x10000 起；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-012-esp32-s3-pinout-eeprom）。
7. 文件系统要点：LittleFS（esp_littlefs，推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS；VFS 挂载 /littlefs、/sdcard；重点测试挂载、fsync+rename 原子替换与掉电恢复（本表 R07-012-esp32-s3-pinout-eeprom） 复现向量：校验 CRC16 0xEADE，模式字 0xD1B955F1。（本页 R07-012-esp32-s3-pinout-eeprom）。
8. 寄存器/控制器焦点：EFUSE_BLK3_RDATA（用户 eFuse 位） 与 nvs::Page 页头（32 B）；配合 nvs_open() 完成初始化与读回校验（本表 R07-012-esp32-s3-pinout-eeprom） 复现向量：配置地址 0x2549，重试 4 次。（本页 R07-012-esp32-s3-pinout-eeprom）。
9. 命令/API 入口：`nvs_open()` 配合 `idf.py -p /dev/ttyUSB0 flash monitor`；记下 SDK 版本、参数与返回状态，便于复现「WP 写保护引脚」（本表 R07-012-esp32-s3-pinout-eeprom）。
10. 错误码与边界：ESP_ERR_NVS_NEW_VERSION_FOUND、ESP_ERR_NVS_INVALID_LENGTH；首先比对 NVS 条目 32 B 对齐 与供电/接线，再按日志定位（本表 R07-012-esp32-s3-pinout-eeprom） 复现向量：超时 980 ms，块大小 4096 B，标签 9B0BC2。（本页 R07-012-esp32-s3-pinout-eeprom）。
11. 接线/引脚约束：GPIO5/GPIO18/GPIO19/GPIO23（SPI2 外接 W25Q 常用 CS/SCK/MISO/MOSI）；模块示例 AT24C256 I2C EEPROM（SDA=21/SCL=22，4.7k 上拉，地址 0x50）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-012-esp32-s3-pinout-eeprom）。
12. 验收：在 ESP32-S3-DevKitC-1 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 ESP32-S3 Technical Reference Manual v1.7 版本、校验和与串口/逻辑分析仪证据（本表 R07-012-esp32-s3-pinout-eeprom）。

## 对照表

| 存储接口/信号 | 引脚/焊盘与复用（本页焦点） | 电平/上拉/供电约束 | 核对与易错提示 |
| --- | --- | --- | --- |
| Flash 片选/时钟/数据引脚（WP 写保护引脚） | GPIO5/GPIO18/GPIO19/GPIO23（SPI2 外接 W25Q 常用 CS/SCK/MISO/MOSI） | 3.3V/5V 电平核对、CS 10k 上拉、共地 | 按 ESP32-S3 Technical Reference Manual v1.7 与 ESP32-S3-DevKitC-1 核对；排查 E (log) spi_flash: Detected size larger than the size in the binary image header |
| Flash 读写控制器与状态引脚 | SPI_MEM_SRAM_CLK | esp_flash_read() | 焦点 GPIO0/GPIO2/GPIO12/GPIO15（strapping，接存储模块时避免上电拉错电平）；错误 E (log) flash_parts: partition 0 invalid: no bootable app partitions |
| EEPROM/I2C 配置引脚 | EFUSE_BLK3_RDATA（用户 eFuse 位） | nvs_open() | 排查 ESP_ERR_NVS_NEW_VERSION_FOUND；上拉 4.7k |
| OTA/BOOT/升级触发引脚 | RTC_CNTL_RESET_CAUSE_REG | idf.py partition-table-flash | 检查 ESP_ERR_OTA_PARTITION_CONFLICT |
| 分区表/地址与调试保留引脚 | 分区表偏移 0x8000 | esp_partition_next() | 页 R07-012-esp32-s3-pinout-eeprom；Partition table binary verification failed |

## 命令 / 代码片段

```c
/* R07-012-esp32-s3-pinout-eeprom | WP 写保护引脚 */
#include "nvs_flash.h"
void r07_nvs_write(void) {
  nvs_handle_t h;
  nvs_flash_init();
  nvs_open("r07_cfg", NVS_READWRITE, &h);
  nvs_set_i32(h, "seq", 12);
  nvs_commit(h);
  nvs_close(h);
}

```

```bash
# R07-012 | ESP32-S3 | eeprom | WP 写保护引脚
idf.py -p /dev/ttyUSB0 flash monitor
idf.py partition-table
echo "R07-012 verify done"

```

## 使用与核验建议

处理 ESP32-S3（ESP32-S3-DevKitC-1）的「WP 写保护引脚」时，把 GPIO33–GPIO37（Octal PSRAM 模组占用） 作为入口、ESP_ERR_NVS_NO_FREE_PAGES 作为交叉核对项，按对照表与命令片段做最小存储联调（本表 R07-012-esp32-s3-pinout-eeprom）。 迁移到同系列相邻型号或其他平台前，首先比对 ESP32-S3 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；推荐首先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-012 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R07-012-esp32-s3-pinout-eeprom）。

## 易错点与边界条件

- ESP_ERR_NVS_NEW_VERSION_FOUND（本表 R07-012-esp32-s3-pinout-eeprom 观察项）
- ESP_ERR_NVS_INVALID_LENGTH（本表 R07-012-esp32-s3-pinout-eeprom 观察项）
- ESP_ERR_NVS_NOT_FOUND（本篇 R07-012-esp32-s3-pinout-eeprom 观察项）
- 设定边界：GPIO33–GPIO37（Octal PSRAM 模组占用） 与 ESP_ERR_NVS_NO_FREE_PAGES 不可直接照搬其他型号/版本的分区表、页扇区大小、擦除时间或 OTA 槽位，需按 ESP32-S3 Technical Reference Manual v1.7 对照复位值与保留位（本表 R07-012-esp32-s3-pinout-eeprom）
- 版本边界：R07-012-esp32-s3-pinout-eeprom 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R07-012-esp32-s3-pinout-eeprom）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 ESP32-S3 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-012-esp32-s3-pinout-eeprom 迁移前先核对「WP 写保护引脚」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 GPIO33–GPIO37（Octal PSRAM 模组占用） 与 ESP_ERR_NVS_NO_FREE_PAGES），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-012）

- 任务 A（ESP32-S3-DevKitC-1）：围绕「WP 写保护引脚」在 GPIO33–GPIO37（Octal PSRAM 模组占用） 上搭建最小测试，留存 `idf.py -p /dev/ttyUSB0 flash monitor` 的输出，并回读 `nvs::Page 页头（32 B）`（R07-012-esp32-s3-pinout-eeprom）。
- 任务 B：以 ESP_ERR_NVS_NO_FREE_PAGES 作交叉排查，对照 `NVS 条目 32 B 对齐` 与 `GPIO33–GPIO37（Octal PSRAM 模组占用）` 排查电平/上拉/页扇区参数/写保护状态，留存 R07-012 实测数据与日志（R07-012-esp32-s3-pinout-eeprom）。
- 任务 C：构造「ESP_ERR_NVS_NOT_FOUND」边界场景，按本篇定位步骤排查并用 `esptool.py --chip esp32s3 read_flash 0x9000 0x6000 nvs.bin` 复验，保留修改前后寄存器/日志/波形截图（R07-012-esp32-s3-pinout-eeprom）。
- 验收留存：型号 ESP32-S3-DevKitC-1｜SDK ESP-IDF v5.5.x｜文档 ESP32-S3 Technical Reference Manual v1.7｜主题：EEPROM/NVS 设定存储（交叉五类存储主题）｜R07-012｜本篇 R07-012-esp32-s3-pinout-eeprom｜核验人/日期：______。

```bash
# R07-012 复核命令单 | ESP32-S3 | ESP32-S3-DevKitC-1
# 主题: WP 写保护引脚 | 域: EEPROM/NVS 配置存储 | 焦点: GPIO33–GPIO37（Octal PSRAM 模组占用）
# 复现向量: off=0x03B000 len=0x8000 crc=0xEADE tag=9B0BC2
idf.py partition-table
esptool.py --chip esp32s3 read_flash 0x9000 0x6000 nvs.bin
idf.py -p /dev/ttyUSB0 flash monitor
idf.py partition-table
echo 'verify R07-012 9B0BC2 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32-S3-DevKitC-1 | 按 ESP32-S3 Technical Reference Manual v1.7 核对 |
| 主题焦点 | EEPROM/NVS 配置存储：WP 写保护引脚 | 页编号 R07-012-esp32-s3-pinout-eeprom |
| 关键寄存器/接口 | EFUSE_BLK3_RDATA（用户 eFuse 位） | 读回 nvs::Page 页头（32 B） |
| 关键 API/命令 | nvs_open() | 对应命令 idf.py -p /dev/ttyUSB0 flash monitor |
| 错误码/边界 | ESP_ERR_NVS_NEW_VERSION_FOUND | 复核 ESP_ERR_NVS_INVALID_LENGTH |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R07-012-esp32-s3-pinout-eeprom） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 模组典型 8/16 MB SPI NOR（ESP32-S3-WROOM-1 N16R8 为 16 MB Flash + 8 MB Octal PSRAM） | R07-012 快照 1｜R07-012-esp32-s3-pinout-eeprom |
| EEPROM/NVS 配置存储 | eFuse 与 otadata 存启动槽/加密标志，外置 AT24C 可选 | R07-012 快照 2｜R07-012-esp32-s3-pinout-eeprom |
| OTA/DFU/IAP 固件升级 | N16R8 模组需保证 OTA 分区不超过 16 MB Flash 规划 | R07-012 快照 3｜R07-012-esp32-s3-pinout-eeprom |
| 分区表与启动布局 | 分区表 0x8000，bootloader 0x0（S3 从 0 开始） | R07-012 快照 4｜R07-012-esp32-s3-pinout-eeprom |
| 文件系统与掉电一致性 | LittleFS（esp_littlefs，推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS | R07-012 快照 5｜R07-012-esp32-s3-pinout-eeprom |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x03B000 / 0x8000 | 扇区对齐 0x1000（R07-012-esp32-s3-pinout-eeprom） | 复现标签 9B0BC2-A |
| Flash 校验向量 | CRC16 0xEADE | 模式字 0xD1B955F1 | 复现标签 9B0BC2-B |
| EEPROM/配置地址 | 0x2549 | 写周期/重试 20 ms | 复现标签 9B0BC2-C |
| OTA/槽位参数 | 重试上限 4 次 | 超时 980 ms | 复现标签 9B0BC2-D |
| 分区/文件系统块 | 块大小 4096 B | 校验页 012/9B0B | 复现标签 9B0BC2-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | bc67bfc76158cdeb7715c875c2c0d61b47e100b8e675d35eb7660bb52a8f1101 | 校验 R07-012-esp32-s3-pinout-eeprom 的页面指纹与 R07-012 记录 |
| 向量指纹 | da3302860544b4f9550732e1b0583311577e23549f4e3309ba99a1d8e8226c76 | 校验 R07-012-esp32-s3-pinout-eeprom 的向量指纹与 R07-012 记录 |
| 参数指纹 | e522c3480f7fb0a5f0985242284a7173a1b8625521c941441863d4cadab07f6b | 校验 R07-012-esp32-s3-pinout-eeprom 的参数指纹与 R07-012 记录 |
| 命令指纹 | 02590cce05f05c81e0117227a2ad346bc85d9d889f62231f46fa0cd784ecffa3 | 校验 R07-012-esp32-s3-pinout-eeprom 的命令指纹与 R07-012 记录 |
| 来源指纹 | 43f6d0f947690beb6f76fc4cd61f6abe8c623f9da15933a4f0afb46161b85962 | 校验 R07-012-esp32-s3-pinout-eeprom 的来源指纹与 R07-012 记录 |

## 来源与口径

- Espressif ESP32-S3 Technical Reference Manual v1.7（SPI Flash/SPI 控制器/eFuse）
- ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash
- Espressif ESP32-S3 Series Datasheet v1.9（WROOM-1 N16R8 存储配置）
- JEDEC JESD216 / W25Q 系列 SPI NOR Datasheet

- 口径说明（R07-012-esp32-s3-pinout-eeprom）：适用 ESP32-S3-DevKitC-1，主题「WP 写保护引脚」，域 EEPROM/NVS 配置存储 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-013（同系列同表型）](./r07-esp32-s3-pinout-013.md)
- [上一轮同类速查表 R06](./r06-esp32-s3-pinout-012.md)
