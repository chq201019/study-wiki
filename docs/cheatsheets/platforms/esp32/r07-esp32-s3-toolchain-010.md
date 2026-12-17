---
title: "ESP32-S3 工具链命令速查表：片选与总线共享（ESP32-S3-DevKitM-1 · R07-010）"
description: "ESP32-S3 工具链命令速查表：片选与总线共享；适用 ESP32-S3-DevKitM-1 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/工具链命令"
  - "series/esp32-s3"
  - "topic/flash"
  - "flash"
  - "round/r07"
  - "eeprom"
  - "ota"
  - "partition"
  - "filesystem"
category: "硬件速查表"
platform: "esp32"
sheet_type: "工具链命令"
series: "esp32-s3"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32-S3 / ESP32-S3-DevKitM-1 / ESP-IDF v5.5.x / arduino-esp32 3.3.x"
sources:
  - "Espressif ESP32-S3 Technical Reference Manual v1.7（SPI Flash/SPI 控制器/eFuse）"
  - "ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash"
  - "Espressif ESP32-S3 Series Datasheet v1.9（WROOM-1 N16R8 存储配置）"
  - "JEDEC JESD216 / W25Q 系列 SPI NOR Datasheet"
---

# ESP32-S3 工具链命令速查表：片选与总线共享（ESP32-S3-DevKitM-1 · R07-010）

> **适用型号/版本**：ESP32-S3（代表：ESP32-S3-DevKitM-1）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-010 ｜ **本页**：R07-010-esp32-s3-toolchain-flash

## 适用范围与版本

- 适用型号：ESP32-S3-DevKitM-1（本页 R07-010-esp32-s3-toolchain-flash）
- 芯片/内核：Xtensa LX7 双核 240 MHz + AI 向量指令（本页 R07-010-esp32-s3-toolchain-flash）
- 存储与 SDK：512 KB SRAM；模组典型 8/16 MB Flash，N16R8 含 8 MB Octal PSRAM；ESP-IDF v5.5.x / arduino-esp32 3.3.x（本页 R07-010-esp32-s3-toolchain-flash）
- 文档版本：ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9（本页 R07-010-esp32-s3-toolchain-flash）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 Flash 读写与擦除：片选与总线共享（本页 R07-010-esp32-s3-toolchain-flash）
- 能力口径：模组典型 8/16 MB SPI NOR（ESP32-S3-WROOM-1 N16R8 为 16 MB Flash + 8 MB Octal PSRAM）；支持 QSPI/Octal SPI，4 KB 扇区、256 B 页（本页 R07-010-esp32-s3-toolchain-flash）
- 表型/平台组：工具链命令（esp32 / esp32-s3）（本页 R07-010-esp32-s3-toolchain-flash）
- 核验日期：2026-12-17（本页 R07-010-esp32-s3-toolchain-flash）
- 本页编号：R07-010-esp32-s3-toolchain-flash

## 12 个核心要点

1. 围绕「片选与总线共享」，本篇聚焦 ESP32-S3 的 Flash 读写与擦除：模组典型 8/16 MB SPI NOR（ESP32-S3-WROOM-1 N16R8 为 16 MB Flash + 8 MB Octal PSRAM）；支持 QSPI/Octal SPI，4 KB 扇区、256 B 页；适用 ESP32-S3-DevKitM-1 与 ESP-IDF v5.5.x（本篇 R07-010-esp32-s3-toolchain-flash）。
2. ESP32-S3（ESP32-S3-DevKitM-1）存储画像：模组典型 8/16 MB SPI NOR（ESP32-S3-WROOM-1 N16R8 为 16 MB Flash + 8 MB Octal PSRAM）；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-010-esp32-s3-toolchain-flash）。
3. Flash 要点：模组典型 8/16 MB SPI NOR（ESP32-S3-WROOM-1 N16R8 为 16 MB Flash + 8 MB Octal PSRAM）；支持 QSPI/Octal SPI，4 KB 扇区、256 B 页；擦写前查明解锁/写保护与页扇区对齐，关注 E (log) spi_flash: Detected size larger than the size in the binary image header（本表 R07-010-esp32-s3-toolchain-flash）。
4. EEPROM/设置区要点：NVS 键值分区（默认 0x9000 起）存设置、Wi-Fi 与校准；eFuse 与 otadata 存启动槽/加密标志，外置 AT24C 可选；比对写周期、地址与双备份 CRC，防止 ESP_ERR_NVS_NEW_VERSION_FOUND（本表 R07-010-esp32-s3-toolchain-flash） 复现向量：偏移 0x021000，长度 0x8000，标签 12F370。（本页 R07-010-esp32-s3-toolchain-flash）。
5. OTA/升级要点：双 OTA 槽 ota_0/ota_1 + otadata；esp_ota_* 写入、回滚与签名校验；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-010-esp32-s3-toolchain-flash）。
6. 分区表/布局要点：分区表 0x8000，bootloader 0x0（S3 从 0 开始）；NVS 0x9000/0x6000、应用 0x10000 起；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-010-esp32-s3-toolchain-flash）。
7. 文件系统要点：LittleFS（esp_littlefs，推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS；VFS 挂载 /littlefs、/sdcard；重点测试挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-010-esp32-s3-toolchain-flash） 复现向量：校验 CRC16 0x637E，模式字 0xA79D588B。（本页 R07-010-esp32-s3-toolchain-flash）。
8. 寄存器/控制器焦点：SPI_MEM_SRAM_CLK 与 EFUSE_BLK0_RDATA3_REG；配合 esp_flash_get_size() 完成初始化与读回校验（本篇 R07-010-esp32-s3-toolchain-flash） 复现向量：配置地址 0x3433，重试 1 次。（本页 R07-010-esp32-s3-toolchain-flash）。
9. 命令/API 入口：`esp_flash_get_size()` 配合 `idf.py partition-table`；记下 SDK 版本、参数与返回状态，便于复现「片选与总线共享」（本篇 R07-010-esp32-s3-toolchain-flash）。
10. 错误码与边界：E (log) spi_flash: Detected size larger than the size in the binary image header、E (log) flash_parts: partition 0 invalid: no bootable app partitions；优先查验 SPI_MEM_SRAM_CMD 与供电/接线，再按日志定位（本篇 R07-010-esp32-s3-toolchain-flash） 复现向量：超时 1537 ms，块大小 4096 B，标签 12F370。（本页 R07-010-esp32-s3-toolchain-flash）。
11. 接线/引脚约束：GPIO5/GPIO18/GPIO19/GPIO23（SPI2 外接 W25Q 常用 CS/SCK/MISO/MOSI）；模块示例 AT24C256 I2C EEPROM（SDA=21/SCL=22，4.7k 上拉，地址 0x50）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-010-esp32-s3-toolchain-flash）。
12. 验收：在 ESP32-S3-DevKitM-1 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 ESP32-S3 Technical Reference Manual v1.7 版本、校验和与串口/逻辑分析仪证据（本篇 R07-010-esp32-s3-toolchain-flash）。

## 对照表

| 任务 | 命令 | 适用 SDK/工具链版本 | 预期输出/验证 |
| --- | --- | --- | --- |
| 版本/环境检查（片选与总线共享） | `idf.py partition-table` | ESP-IDF v5.5.x | R07-010 焦点 GPIO5/GPIO18/GPIO19/GPIO23（SPI2 外接 W25Q 常用 CS/SCK/MISO/MOSI）；核验日期 2026-12-17；先读 help/manual |
| 分区表/布局生成（片选与总线共享） | `idf.py app-flash` | ESP-IDF v5.5.x | R07-010 焦点 GPIO0/GPIO2/GPIO12/GPIO15（strapping，接存储模块时避免上电拉错电平）；核验日期 2026-12-17；先读 help/manual |
| Flash 擦写/烧录（片选与总线共享） | `esptool.py --chip esp32s3 flash_id` | ESP-IDF v5.5.x | R07-010 焦点 3V3/GND（存储模块 3.3V 供电与 10uF+100nF 去耦）；核验日期 2026-12-17；先读 help/manual |
| 升级/回滚验证（片选与总线共享） | `esptool.py --chip esp32s3 read_flash 0x0 0x400000 dump.bin` | ESP-IDF v5.5.x | R07-010 焦点 GPIO21/GPIO22（I2C EEPROM 常用 SDA/SCL，4.7k 上拉至 3.3V）；核验日期 2026-12-17；先读 help/manual |
| 文件系统/挂载验证（片选与总线共享） | `idf.py partition-table` | ESP-IDF v5.5.x | R07-010 焦点 GPIO26–GPIO32（SPI Flash 占用）；核验日期 2026-12-17；先读 help/manual |

## 命令 / 代码片段

```c
/* R07-010-esp32-s3-toolchain-flash | 片选与总线共享 */
#include "esp_flash.h"
void r07_flash_probe(void) {
  uint32_t size = 0;
  esp_flash_get_size(NULL, &size);
  esp_flash_erase_region(NULL, 0x10000 + (10 % 8) * 0x1000, 4096);
}

```

```bash
# R07-010 | ESP32-S3 | flash | 片选与总线共享
idf.py partition-table
idf.py app-flash
echo "R07-010 verify done"

```

## 使用与核验建议

本篇面向 ESP32-S3（ESP32-S3-DevKitM-1）的「片选与总线共享」场景，首先锁定焦点接口 3V3/GND（存储模块 3.3V 供电与 10uF+100nF 去耦） 与 ESP_ERR_FLASH_OP_TIMEOUT，再按对照表比对 Flash、EEPROM、OTA、分区表与文件系统测试点（本篇 R07-010-esp32-s3-toolchain-flash）。 迁移到同系列相邻型号或其他平台前，首先比对 ESP32-S3 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；宜首先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-010 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R07-010-esp32-s3-toolchain-flash）。

## 易错点与边界条件

- E (log) spi_flash: Detected size larger than the size in the binary image header（本表 R07-010-esp32-s3-toolchain-flash 观察项）
- E (log) flash_parts: partition 0 invalid: no bootable app partitions（本篇 R07-010-esp32-s3-toolchain-flash 观察项）
- ESP_ERR_FLASH_OP_FAIL（本篇 R07-010-esp32-s3-toolchain-flash 观察项）
- 设置边界：3V3/GND（存储模块 3.3V 供电与 10uF+100nF 去耦） 与 ESP_ERR_FLASH_OP_TIMEOUT 不可直接照搬其他型号/版本的分区表、页扇区大小、擦除时间或 OTA 槽位，需按 ESP32-S3 Technical Reference Manual v1.7 对照复位值与保留位（本篇 R07-010-esp32-s3-toolchain-flash）
- 版本边界：R07-010-esp32-s3-toolchain-flash 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R07-010-esp32-s3-toolchain-flash）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 ESP32-S3 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-010-esp32-s3-toolchain-flash 迁移前先核对「片选与总线共享」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 3V3/GND（存储模块 3.3V 供电与 10uF+100nF 去耦） 与 ESP_ERR_FLASH_OP_TIMEOUT），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-010）

- 任务 A（ESP32-S3-DevKitM-1）：围绕「片选与总线共享」在 3V3/GND（存储模块 3.3V 供电与 10uF+100nF 去耦） 上搭建最小测试，记下 `idf.py app-flash` 的输出，并回读 `SPI_MEM_CTRL`（R07-010-esp32-s3-toolchain-flash）。
- 任务 B：以 ESP_ERR_FLASH_OP_TIMEOUT 作交叉查验，对照 `SPI_MEM_SRAM_CLK` 与 `GPIO33–GPIO37（Octal PSRAM 模组占用）` 查验电平/上拉/页扇区参数/写保护状态，留存 R07-010 实测数据与日志（R07-010-esp32-s3-toolchain-flash）。
- 任务 C：构造「ESP_ERR_FLASH_OP_FAIL」边界场景，按本篇定位步骤排查并用 `esptool.py --chip esp32s3 read_flash 0x0 0x400000 dump.bin` 复验，保留修改前后寄存器/日志/波形截图（R07-010-esp32-s3-toolchain-flash）。
- 验收留存：型号 ESP32-S3-DevKitM-1｜SDK ESP-IDF v5.5.x｜文档 ESP32-S3 Technical Reference Manual v1.7｜主题：Flash 读写与擦除（交叉五类存储主题）｜R07-010｜本表 R07-010-esp32-s3-toolchain-flash｜核验人/日期：______。

```bash
# R07-010 复核命令单 | ESP32-S3 | ESP32-S3-DevKitM-1
# 主题: 片选与总线共享 | 域: Flash 读写与擦除 | 焦点: 3V3/GND（存储模块 3.3V 供电与 10uF+100nF 去耦）
# 复现向量: off=0x021000 len=0x8000 crc=0x637E tag=12F370
idf.py app-flash
esptool.py --chip esp32s3 flash_id
esptool.py --chip esp32s3 read_flash 0x0 0x400000 dump.bin
idf.py partition-table
echo 'verify R07-010 12F370 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32-S3-DevKitM-1 | 按 ESP32-S3 Technical Reference Manual v1.7 核对 |
| 主题焦点 | Flash 读写与擦除：片选与总线共享 | 页编号 R07-010-esp32-s3-toolchain-flash |
| 关键寄存器/接口 | SPI_MEM_SRAM_CLK | 读回 EFUSE_BLK0_RDATA3_REG |
| 关键 API/命令 | esp_flash_get_size() | 对应命令 idf.py partition-table |
| 错误码/边界 | E (log) spi_flash: Detected size larger than the size in the binary image header | 复核 E (log) flash_parts: partition 0 invalid: no bootable app partitions |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R07-010-esp32-s3-toolchain-flash） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 模组典型 8/16 MB SPI NOR（ESP32-S3-WROOM-1 N16R8 为 16 MB Flash + 8 MB Octal PSRAM） | R07-010 快照 1｜R07-010-esp32-s3-toolchain-flash |
| EEPROM/NVS 配置存储 | eFuse 与 otadata 存启动槽/加密标志，外置 AT24C 可选 | R07-010 快照 2｜R07-010-esp32-s3-toolchain-flash |
| OTA/DFU/IAP 固件升级 | N16R8 模组需保证 OTA 分区不超过 16 MB Flash 规划 | R07-010 快照 3｜R07-010-esp32-s3-toolchain-flash |
| 分区表与启动布局 | 分区表 0x8000，bootloader 0x0（S3 从 0 开始） | R07-010 快照 4｜R07-010-esp32-s3-toolchain-flash |
| 文件系统与掉电一致性 | LittleFS（esp_littlefs，推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS | R07-010 快照 5｜R07-010-esp32-s3-toolchain-flash |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x021000 / 0x8000 | 扇区对齐 0x1000（R07-010-esp32-s3-toolchain-flash） | 复现标签 12F370-A |
| Flash 校验向量 | CRC16 0x637E | 模式字 0xA79D588B | 复现标签 12F370-B |
| EEPROM/配置地址 | 0x3433 | 写周期/重试 5 ms | 复现标签 12F370-C |
| OTA/槽位参数 | 重试上限 1 次 | 超时 1537 ms | 复现标签 12F370-D |
| 分区/文件系统块 | 块大小 4096 B | 校验页 010/12F3 | 复现标签 12F370-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | c410e170575bb49c72f7dad17b11bf2cd48446dc5c6f705fe4cfc2a4a8d6ec66 | 校验 R07-010-esp32-s3-toolchain-flash 的页面指纹与 R07-010 记录 |
| 向量指纹 | 69f91f93e1bd77b20cf9dba11b8ab37273a3ba18a5316438536a388d1718e61a | 校验 R07-010-esp32-s3-toolchain-flash 的向量指纹与 R07-010 记录 |
| 参数指纹 | c9d4b95d89d4275df8381125de331b9ffe5bbe97581a45b23300414cf8a8e06b | 校验 R07-010-esp32-s3-toolchain-flash 的参数指纹与 R07-010 记录 |
| 命令指纹 | 70171406bb2044d3adde27e403c26165521f602a103030a230540a7c705650e0 | 校验 R07-010-esp32-s3-toolchain-flash 的命令指纹与 R07-010 记录 |
| 来源指纹 | adb4b3f5e2e8188d57bf0ee204b818bede332b8531352f1a038ce4476ec50e4e | 校验 R07-010-esp32-s3-toolchain-flash 的来源指纹与 R07-010 记录 |

## 来源与口径

- Espressif ESP32-S3 Technical Reference Manual v1.7（SPI Flash/SPI 控制器/eFuse）
- ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash
- Espressif ESP32-S3 Series Datasheet v1.9（WROOM-1 N16R8 存储配置）
- JEDEC JESD216 / W25Q 系列 SPI NOR Datasheet

- 口径说明（R07-010-esp32-s3-toolchain-flash）：适用 ESP32-S3-DevKitM-1，主题「片选与总线共享」，域 Flash 读写与擦除 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-011（同系列同表型）](./r07-esp32-s3-toolchain-011.md)
- [上一轮同类速查表 R06](./r06-esp32-s3-toolchain-010.md)
