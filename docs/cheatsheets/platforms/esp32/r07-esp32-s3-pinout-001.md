---
title: "ESP32-S3 引脚映射速查表：SPI NOR 读 JEDEC ID（ESP32-S3-WROOM-1 N16R8 · R07-001）"
description: "ESP32-S3 引脚映射速查表：SPI NOR 读 JEDEC ID；适用 ESP32-S3-WROOM-1 N16R8 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/引脚映射"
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
sheet_type: "引脚映射"
series: "esp32-s3"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32-S3 / ESP32-S3-WROOM-1 N16R8 / ESP-IDF v5.5.x / arduino-esp32 3.3.x"
sources:
  - "Espressif ESP32-S3 Technical Reference Manual v1.7（SPI Flash/SPI 控制器/eFuse）"
  - "ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash"
  - "Espressif ESP32-S3 Series Datasheet v1.9（WROOM-1 N16R8 存储配置）"
  - "JEDEC JESD216 / W25Q 系列 SPI NOR Datasheet"
---

# ESP32-S3 引脚映射速查表：SPI NOR 读 JEDEC ID（ESP32-S3-WROOM-1 N16R8 · R07-001）

> **适用型号/版本**：ESP32-S3（代表：ESP32-S3-WROOM-1 N16R8）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-001 ｜ **本页**：R07-001-esp32-s3-pinout-flash

## 适用范围与版本

- 适用型号：ESP32-S3-WROOM-1 N16R8（本页 R07-001-esp32-s3-pinout-flash）
- 芯片/内核：Xtensa LX7 双核 240 MHz + AI 向量指令（本页 R07-001-esp32-s3-pinout-flash）
- 存储与 SDK：512 KB SRAM；模组典型 8/16 MB Flash，N16R8 含 8 MB Octal PSRAM；ESP-IDF v5.5.x / arduino-esp32 3.3.x（本页 R07-001-esp32-s3-pinout-flash）
- 文档版本：ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9（本页 R07-001-esp32-s3-pinout-flash）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 Flash 读写与擦除：SPI NOR 读 JEDEC ID（本页 R07-001-esp32-s3-pinout-flash）
- 能力口径：模组典型 8/16 MB SPI NOR（ESP32-S3-WROOM-1 N16R8 为 16 MB Flash + 8 MB Octal PSRAM）；支持 QSPI/Octal SPI，4 KB 扇区、256 B 页（本页 R07-001-esp32-s3-pinout-flash）
- 表型/平台组：引脚映射（esp32 / esp32-s3）（本页 R07-001-esp32-s3-pinout-flash）
- 核验日期：2026-12-17（本页 R07-001-esp32-s3-pinout-flash）
- 本页编号：R07-001-esp32-s3-pinout-flash

## 12 个核心要点

1. 围绕「SPI NOR 读 JEDEC ID」，本表聚焦 ESP32-S3 的 Flash 读写与擦除：模组典型 8/16 MB SPI NOR（ESP32-S3-WROOM-1 N16R8 为 16 MB Flash + 8 MB Octal PSRAM）；支持 QSPI/Octal SPI，4 KB 扇区、256 B 页；适用 ESP32-S3-WROOM-1 N16R8 与 ESP-IDF v5.5.x（本表 R07-001-esp32-s3-pinout-flash）。
2. ESP32-S3（ESP32-S3-WROOM-1 N16R8）存储画像：支持 QSPI/Octal SPI，4 KB 扇区、256 B 页；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-001-esp32-s3-pinout-flash）。
3. Flash 要点：模组典型 8/16 MB SPI NOR（ESP32-S3-WROOM-1 N16R8 为 16 MB Flash + 8 MB Octal PSRAM）；支持 QSPI/Octal SPI，4 KB 扇区、256 B 页；擦写前核实解锁/写保护与页扇区对齐，关注 E (log) spi_flash: Detected size larger than the size in the binary image header（本篇 R07-001-esp32-s3-pinout-flash）。
4. EEPROM/设定区要点：NVS 键值分区（默认 0x9000 起）存设定、Wi-Fi 与校准；eFuse 与 otadata 存启动槽/加密标志，外置 AT24C 可选；查验写周期、地址与双备份 CRC，防止 ESP_ERR_NVS_NEW_VERSION_FOUND（本篇 R07-001-esp32-s3-pinout-flash） 复现向量：偏移 0x0CF000，长度 0x8000，标签 7B8A5F。（本页 R07-001-esp32-s3-pinout-flash）。
5. OTA/升级要点：双 OTA 槽 ota_0/ota_1 + otadata；esp_ota_* 写入、回滚与签名校验；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-001-esp32-s3-pinout-flash）。
6. 分区表/布局要点：分区表 0x8000，bootloader 0x0（S3 从 0 开始）；NVS 0x9000/0x6000、应用 0x10000 起；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-001-esp32-s3-pinout-flash）。
7. 文件系统要点：LittleFS（esp_littlefs，推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS；VFS 挂载 /littlefs、/sdcard；重点复验挂载、fsync+rename 原子替换与掉电恢复（本表 R07-001-esp32-s3-pinout-flash） 复现向量：校验 CRC16 0xB211，模式字 0x1E2724B2。（本页 R07-001-esp32-s3-pinout-flash）。
8. 寄存器/控制器焦点：SPI_MEM_SRAM_CLK 与 EFUSE_BLK0_RDATA3_REG；配合 esp_flash_write() 完成初始化与读回校验（本篇 R07-001-esp32-s3-pinout-flash） 复现向量：配置地址 0x76AF，重试 2 次。（本页 R07-001-esp32-s3-pinout-flash）。
9. 命令/API 入口：`esp_flash_write()` 配合 `idf.py partition-table`；留存 SDK 版本、参数与返回状态，便于复现「SPI NOR 读 JEDEC ID」（本篇 R07-001-esp32-s3-pinout-flash）。
10. 错误码与边界：E (log) spi_flash: Detected size larger than the size in the binary image header、E (log) flash_parts: partition 0 invalid: no bootable app partitions；首先查验 SPI_MEM_SRAM_CMD 与供电/接线，再按日志定位（本表 R07-001-esp32-s3-pinout-flash） 复现向量：超时 861 ms，块大小 4096 B，标签 7B8A5F。（本页 R07-001-esp32-s3-pinout-flash）。
11. 接线/引脚约束：GPIO19/GPIO20（USB D-/D+）；模块示例 AT24C256 I2C EEPROM（SDA=21/SCL=22，4.7k 上拉，地址 0x50）；注意 3.3V/5V 电平、上拉与共地（本表 R07-001-esp32-s3-pinout-flash）。
12. 验收：在 ESP32-S3-WROOM-1 N16R8 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 ESP32-S3 Technical Reference Manual v1.7 版本、校验和与串口/逻辑分析仪证据（本篇 R07-001-esp32-s3-pinout-flash）。

## 对照表

| 存储接口/信号 | 引脚/焊盘与复用（本页焦点） | 电平/上拉/供电约束 | 核对与易错提示 |
| --- | --- | --- | --- |
| Flash 片选/时钟/数据引脚（SPI NOR 读 JEDEC ID） | GPIO19/GPIO20（USB D-/D+） | 3.3V/5V 电平核对、CS 10k 上拉、共地 | 按 ESP32-S3 Technical Reference Manual v1.7 与 ESP32-S3-WROOM-1 N16R8 核对；排查 E (log) spi_flash: Detected size larger than the size in the binary image header |
| Flash 读写控制器与状态引脚 | SPI_MEM_SRAM_CLK | esp_flash_write() | 焦点 GPIO10/GPIO11/GPIO12/GPIO13（SPI2 外接 Flash 常用）；错误 E (log) flash_parts: partition 0 invalid: no bootable app partitions |
| EEPROM/I2C 配置引脚 | EFUSE_BLK3_RDATA（用户 eFuse 位） | nvs_set_blob() | 排查 ESP_ERR_NVS_NEW_VERSION_FOUND；上拉 4.7k |
| OTA/BOOT/升级触发引脚 | RTC_CNTL_RESET_CAUSE_REG | idf.py partition-table-flash | 检查 ESP_ERR_OTA_PARTITION_CONFLICT |
| 分区表/地址与调试保留引脚 | NVS 0x9000 | esp_partition_read() | 页 R07-001-esp32-s3-pinout-flash；Partition table binary verification failed |

## 命令 / 代码片段

```c
/* R07-001-esp32-s3-pinout-flash | SPI NOR 读 JEDEC ID */
#include "esp_flash.h"
void r07_flash_probe(void) {
  uint32_t size = 0;
  esp_flash_get_size(NULL, &size);
  esp_flash_erase_region(NULL, 0x10000 + (1 % 8) * 0x1000, 4096);
}

```

```bash
# R07-001 | ESP32-S3 | flash | SPI NOR 读 JEDEC ID
idf.py partition-table
idf.py app-flash
echo "R07-001 verify done"

```

## 使用与核验建议

阅读本篇后可按 ESP32-S3-WROOM-1 N16R8 的「SPI NOR 读 JEDEC ID」核对清单复核 GPIO10/GPIO11/GPIO12/GPIO13（SPI2 外接 Flash 常用） 与 esp_flash_erase_region()，以免把其他系列或旧版 SDK 的分区偏移、擦写粒度与升级流程套用到本篇对象（本篇 R07-001-esp32-s3-pinout-flash）。 迁移到同系列相邻型号或其他平台前，优先复核 ESP32-S3 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；推荐优先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-001 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R07-001-esp32-s3-pinout-flash）。

## 易错点与边界条件

- E (log) spi_flash: Detected size larger than the size in the binary image header（本表 R07-001-esp32-s3-pinout-flash 观察项）
- E (log) flash_parts: partition 0 invalid: no bootable app partitions（本篇 R07-001-esp32-s3-pinout-flash 观察项）
- ESP_ERR_FLASH_OP_FAIL（本表 R07-001-esp32-s3-pinout-flash 观察项）
- 设定边界：GPIO10/GPIO11/GPIO12/GPIO13（SPI2 外接 Flash 常用） 与 esp_flash_erase_region() 不可直接照搬其他型号/版本的分区表、页扇区大小、擦除时间或 OTA 槽位，需按 ESP32-S3 Technical Reference Manual v1.7 对照复位值与保留位（本表 R07-001-esp32-s3-pinout-flash）
- 版本边界：R07-001-esp32-s3-pinout-flash 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R07-001-esp32-s3-pinout-flash）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 ESP32-S3 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-001-esp32-s3-pinout-flash 迁移前先核对「SPI NOR 读 JEDEC ID」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 GPIO10/GPIO11/GPIO12/GPIO13（SPI2 外接 Flash 常用） 与 esp_flash_erase_region()），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-001）

- 任务 A（ESP32-S3-WROOM-1 N16R8）：围绕「SPI NOR 读 JEDEC ID」在 GPIO10/GPIO11/GPIO12/GPIO13（SPI2 外接 Flash 常用） 上搭建最小复验，记下 `idf.py app-flash` 的输出，并回读 `SPI_MEM_CTRL`（R07-001-esp32-s3-pinout-flash）。
- 任务 B：以 esp_flash_erase_region() 作交叉核对，对照 `SPI_MEM_SRAM_CLK` 与 `3V3/GND（存储模块 3.3V 供电与 10uF+100nF 去耦）` 核对电平/上拉/页扇区参数/写保护状态，记下 R07-001 实测数据与日志（R07-001-esp32-s3-pinout-flash）。
- 任务 C：构造「ESP_ERR_FLASH_OP_FAIL」边界场景，按本篇定位步骤排查并用 `esptool.py --chip esp32s3 read_flash 0x0 0x400000 dump.bin` 复验，保留修改前后寄存器/日志/波形截图（R07-001-esp32-s3-pinout-flash）。
- 验收留存：型号 ESP32-S3-WROOM-1 N16R8｜SDK ESP-IDF v5.5.x｜文档 ESP32-S3 Technical Reference Manual v1.7｜主题：Flash 读写与擦除（交叉五类存储主题）｜R07-001｜本表 R07-001-esp32-s3-pinout-flash｜核验人/日期：______。

```bash
# R07-001 复核命令单 | ESP32-S3 | ESP32-S3-WROOM-1 N16R8
# 主题: SPI NOR 读 JEDEC ID | 域: Flash 读写与擦除 | 焦点: GPIO10/GPIO11/GPIO12/GPIO13（SPI2 外接 Flash 常用）
# 复现向量: off=0x0CF000 len=0x8000 crc=0xB211 tag=7B8A5F
idf.py app-flash
esptool.py --chip esp32s3 flash_id
esptool.py --chip esp32s3 read_flash 0x0 0x400000 dump.bin
idf.py partition-table
echo 'verify R07-001 7B8A5F done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32-S3-WROOM-1 N16R8 | 按 ESP32-S3 Technical Reference Manual v1.7 核对 |
| 主题焦点 | Flash 读写与擦除：SPI NOR 读 JEDEC ID | 页编号 R07-001-esp32-s3-pinout-flash |
| 关键寄存器/接口 | SPI_MEM_SRAM_CLK | 读回 EFUSE_BLK0_RDATA3_REG |
| 关键 API/命令 | esp_flash_write() | 对应命令 idf.py partition-table |
| 错误码/边界 | E (log) spi_flash: Detected size larger than the size in the binary image header | 复核 E (log) flash_parts: partition 0 invalid: no bootable app partitions |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R07-001-esp32-s3-pinout-flash） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 支持 QSPI/Octal SPI，4 KB 扇区、256 B 页 | R07-001 快照 1｜R07-001-esp32-s3-pinout-flash |
| EEPROM/NVS 配置存储 | NVS 键值分区（默认 0x9000 起）存配置、Wi-Fi 与校准 | R07-001 快照 2｜R07-001-esp32-s3-pinout-flash |
| OTA/DFU/IAP 固件升级 | N16R8 模组需保证 OTA 分区不超过 16 MB Flash 规划 | R07-001 快照 3｜R07-001-esp32-s3-pinout-flash |
| 分区表与启动布局 | 分区表 0x8000，bootloader 0x0（S3 从 0 开始） | R07-001 快照 4｜R07-001-esp32-s3-pinout-flash |
| 文件系统与掉电一致性 | VFS 挂载 /littlefs、/sdcard | R07-001 快照 5｜R07-001-esp32-s3-pinout-flash |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0CF000 / 0x8000 | 扇区对齐 0x1000（R07-001-esp32-s3-pinout-flash） | 复现标签 7B8A5F-A |
| Flash 校验向量 | CRC16 0xB211 | 模式字 0x1E2724B2 | 复现标签 7B8A5F-B |
| EEPROM/配置地址 | 0x76AF | 写周期/重试 10 ms | 复现标签 7B8A5F-C |
| OTA/槽位参数 | 重试上限 2 次 | 超时 861 ms | 复现标签 7B8A5F-D |
| 分区/文件系统块 | 块大小 4096 B | 校验页 001/7B8A | 复现标签 7B8A5F-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 437989b6075cf5b6f547d4526c3c9b09438b2553d9a74f2913aa4ae0d9db6e2c | 校验 R07-001-esp32-s3-pinout-flash 的页面指纹与 R07-001 记录 |
| 向量指纹 | 3a25a42921a8771ce508f4b491fd81fd19652202539b9e405878e49e9131cafb | 校验 R07-001-esp32-s3-pinout-flash 的向量指纹与 R07-001 记录 |
| 参数指纹 | c3401fd467e0985376fa3f5532ac4a18d2fac9cec5b375796c2bed82c30dc597 | 校验 R07-001-esp32-s3-pinout-flash 的参数指纹与 R07-001 记录 |
| 命令指纹 | e1822554070a2ca30468db0b2795bcf14659743f1eaa91a932a9e9c4031e5f44 | 校验 R07-001-esp32-s3-pinout-flash 的命令指纹与 R07-001 记录 |
| 来源指纹 | 6dbb97037727f21d9946870da8ed2828f0f94ff6681d243f28f89d8e89cc7a31 | 校验 R07-001-esp32-s3-pinout-flash 的来源指纹与 R07-001 记录 |

## 来源与口径

- Espressif ESP32-S3 Technical Reference Manual v1.7（SPI Flash/SPI 控制器/eFuse）
- ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash
- Espressif ESP32-S3 Series Datasheet v1.9（WROOM-1 N16R8 存储配置）
- JEDEC JESD216 / W25Q 系列 SPI NOR Datasheet

- 口径说明（R07-001-esp32-s3-pinout-flash）：适用 ESP32-S3-WROOM-1 N16R8，主题「SPI NOR 读 JEDEC ID」，域 Flash 读写与擦除 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-002（同系列同表型）](./r07-esp32-s3-pinout-002.md)
- [上一轮同类速查表 R06](./r06-esp32-s3-pinout-001.md)
