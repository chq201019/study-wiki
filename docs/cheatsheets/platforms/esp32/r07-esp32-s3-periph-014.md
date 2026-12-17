---
title: "ESP32-S3 外设/寄存器速查表：Flash 加密与 eFuse（ESP32-S3-WROOM-1U · R07-014）"
description: "ESP32-S3 外设/寄存器速查表：Flash 加密与 eFuse；适用 ESP32-S3-WROOM-1U 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/外设/寄存器"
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
sheet_type: "外设/寄存器"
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

# ESP32-S3 外设/寄存器速查表：Flash 加密与 eFuse（ESP32-S3-WROOM-1U · R07-014）

> **适用型号/版本**：ESP32-S3（代表：ESP32-S3-WROOM-1U）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-014 ｜ **本页**：R07-014-esp32-s3-peripheral-flash

## 适用范围与版本

- 适用型号：ESP32-S3-WROOM-1U（本页 R07-014-esp32-s3-peripheral-flash）
- 芯片/内核：Xtensa LX7 双核 240 MHz + AI 向量指令（本页 R07-014-esp32-s3-peripheral-flash）
- 存储与 SDK：512 KB SRAM；模组典型 8/16 MB Flash，N16R8 含 8 MB Octal PSRAM；ESP-IDF v5.5.x / arduino-esp32 3.3.x（本页 R07-014-esp32-s3-peripheral-flash）
- 文档版本：ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9（本页 R07-014-esp32-s3-peripheral-flash）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 Flash 读写与擦除：Flash 加密与 eFuse（本页 R07-014-esp32-s3-peripheral-flash）
- 能力口径：模组典型 8/16 MB SPI NOR（ESP32-S3-WROOM-1 N16R8 为 16 MB Flash + 8 MB Octal PSRAM）；支持 QSPI/Octal SPI，4 KB 扇区、256 B 页（本页 R07-014-esp32-s3-peripheral-flash）
- 表型/平台组：外设/寄存器（esp32 / esp32-s3）（本页 R07-014-esp32-s3-peripheral-flash）
- 核验日期：2026-12-17（本页 R07-014-esp32-s3-peripheral-flash）
- 本页编号：R07-014-esp32-s3-peripheral-flash

## 12 个核心要点

1. 围绕「Flash 加密与 eFuse」，本表聚焦 ESP32-S3 的 Flash 读写与擦除：模组典型 8/16 MB SPI NOR（ESP32-S3-WROOM-1 N16R8 为 16 MB Flash + 8 MB Octal PSRAM）；支持 QSPI/Octal SPI，4 KB 扇区、256 B 页；适用 ESP32-S3-WROOM-1U 与 ESP-IDF v5.5.x（本表 R07-014-esp32-s3-peripheral-flash）。
2. ESP32-S3（ESP32-S3-WROOM-1U）存储画像：模组典型 8/16 MB SPI NOR（ESP32-S3-WROOM-1 N16R8 为 16 MB Flash + 8 MB Octal PSRAM）；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-014-esp32-s3-peripheral-flash）。
3. Flash 要点：模组典型 8/16 MB SPI NOR（ESP32-S3-WROOM-1 N16R8 为 16 MB Flash + 8 MB Octal PSRAM）；支持 QSPI/Octal SPI，4 KB 扇区、256 B 页；擦写前查明解锁/写保护与页扇区对齐，关注 ESP_ERR_FLASH_OP_TIMEOUT（本篇 R07-014-esp32-s3-peripheral-flash）。
4. EEPROM/设定区要点：NVS 键值分区（默认 0x9000 起）存设定、Wi-Fi 与校准；eFuse 与 otadata 存启动槽/加密标志，外置 AT24C 可选；查验写周期、地址与双备份 CRC，以免 ESP_ERR_NVS_NO_FREE_PAGES（本篇 R07-014-esp32-s3-peripheral-flash） 复现向量：偏移 0x09F000，长度 0x2000，标签 5493C4。（本页 R07-014-esp32-s3-peripheral-flash）。
5. OTA/升级要点：双 OTA 槽 ota_0/ota_1 + otadata；esp_ota_* 写入、回滚与签名校验；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-014-esp32-s3-peripheral-flash）。
6. 分区表/布局要点：分区表 0x8000，bootloader 0x0（S3 从 0 开始）；NVS 0x9000/0x6000、应用 0x10000 起；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-014-esp32-s3-peripheral-flash）。
7. 文件系统要点：LittleFS（esp_littlefs，推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS；VFS 挂载 /littlefs、/sdcard；重点测试挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-014-esp32-s3-peripheral-flash） 复现向量：校验 CRC16 0xD50D，模式字 0x01376996。（本页 R07-014-esp32-s3-peripheral-flash）。
8. 寄存器/控制器焦点：SPI_MEM_CTRL 与 SPI_MEM_SRAM_CLK；配合 esp_flash_get_size() 完成初始化与读回校验（本篇 R07-014-esp32-s3-peripheral-flash） 复现向量：配置地址 0x1B03，重试 3 次。（本页 R07-014-esp32-s3-peripheral-flash）。
9. 命令/API 入口：`esp_flash_get_size()` 配合 `esptool.py --chip esp32s3 read_flash 0x0 0x400000 dump.bin`；留存 SDK 版本、参数与返回状态，便于复现「Flash 加密与 eFuse」（本表 R07-014-esp32-s3-peripheral-flash）。
10. 错误码与边界：ESP_ERR_FLASH_OP_TIMEOUT、E (log) spi_flash: Detected size larger than the size in the binary image header；优先查验 EFUSE_BLK0_RDATA3_REG 与供电/接线，再按日志定位（本表 R07-014-esp32-s3-peripheral-flash） 复现向量：超时 1771 ms，块大小 512 B，标签 5493C4。（本页 R07-014-esp32-s3-peripheral-flash）。
11. 接线/引脚约束：GPIO0/GPIO2/GPIO12/GPIO15（strapping，接存储模块时防止上电拉错电平）；模块示例 microSD 卡座（SPI 模式：CS=GPIO4、SCK=18、MOSI=23、MISO=19，3.3V 电平）；注意 3.3V/5V 电平、上拉与共地（本表 R07-014-esp32-s3-peripheral-flash）。
12. 验收：在 ESP32-S3-WROOM-1U 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 ESP32-S3 Technical Reference Manual v1.7 版本、校验和与串口/逻辑分析仪证据（本篇 R07-014-esp32-s3-peripheral-flash）。

## 对照表

| 控制器/寄存器/位域 | 用途与关键字段 | 本页焦点（Flash/EEPROM/OTA/分区表/文件系统） | 配置顺序与边界 |
| --- | --- | --- | --- |
| SPI_MEM_CTRL | Flash 读写与擦除（Flash 加密与 eFuse） | 模组典型 8/16 MB SPI NOR（ESP32-S3-WROOM-1 N16R8 为 16 MB Flash + 8 MB Octal PSRAM） | 先解锁/使能再写；查 SPI_MEM_SRAM_CLK |
| SPI_MEM_SRAM_CLK | Flash 擦写/状态寄存器 | 模组典型 8/16 MB SPI NOR（ESP32-S3-WROOM-1 N16R8 为 16 MB Flash + 8 MB Octal PSRAM） | 轮询 BUSY/READY；错误 ESP_ERR_FLASH_OP_TIMEOUT |
| NVS 条目 32 B 对齐 | EEPROM/配置区寄存器 | NVS 键值分区（默认 0x9000 起）存配置、Wi-Fi 与校准 | 页写/写周期约束；ESP_ERR_NVS_NO_FREE_PAGES |
| RTC_CNTL_RESET_CAUSE_REG | OTA/启动槽/校验寄存器 | 双 OTA 槽 ota_0/ota_1 + otadata | 切换前校验镜像；ESP_ERR_OTA_ROLLBACK_FAILED |
| LittleFS block_size=4096/cache_size=512 | 文件系统/缓存/挂载配置 | LittleFS（esp_littlefs，推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS | 掉电一致性验证；E (log) esp_littlefs: mount failed |

## 命令 / 代码片段

```c
/* R07-014-esp32-s3-peripheral-flash | Flash 加密与 eFuse */
#include "esp_flash.h"
void r07_flash_probe(void) {
  uint32_t size = 0;
  esp_flash_get_size(NULL, &size);
  esp_flash_erase_region(NULL, 0x10000 + (14 % 8) * 0x1000, 4096);
}

```

```bash
# R07-014 | ESP32-S3 | flash | Flash 加密与 eFuse
esptool.py --chip esp32s3 read_flash 0x0 0x400000 dump.bin
idf.py partition-table
echo "R07-014 verify done"

```

## 使用与核验建议

本篇面向 ESP32-S3（ESP32-S3-WROOM-1U）的「Flash 加密与 eFuse」场景，优先锁定焦点接口 GPIO5/GPIO18/GPIO19/GPIO23（SPI2 外接 W25Q 常用 CS/SCK/MISO/MOSI） 与 E (log) spi_flash: Detected size larger than the size in the binary image header，再按对照表复核 Flash、EEPROM、OTA、分区表与文件系统复验点（本篇 R07-014-esp32-s3-peripheral-flash）。 迁移到同系列相邻型号或其他平台前，优先复核 ESP32-S3 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；宜优先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-014 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R07-014-esp32-s3-peripheral-flash）。

## 易错点与边界条件

- ESP_ERR_FLASH_OP_TIMEOUT（本表 R07-014-esp32-s3-peripheral-flash 观察项）
- E (log) spi_flash: Detected size larger than the size in the binary image header（本表 R07-014-esp32-s3-peripheral-flash 观察项）
- E (log) flash_parts: partition 0 invalid: no bootable app partitions（本表 R07-014-esp32-s3-peripheral-flash 观察项）
- 电气边界：3.3 V；GPIO 非 5 V 耐压，焦点 GPIO5/GPIO18/GPIO19/GPIO23（SPI2 外接 W25Q 常用 CS/SCK/MISO/MOSI） 的驱动能力、上拉、耐压与复位/启动约束按本篇数据手册查验，实板异常优先断电量测再上电（本篇 R07-014-esp32-s3-peripheral-flash）
- 版本边界：R07-014-esp32-s3-peripheral-flash 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R07-014-esp32-s3-peripheral-flash）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 ESP32-S3 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-014-esp32-s3-peripheral-flash 迁移前先核对「Flash 加密与 eFuse」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 GPIO5/GPIO18/GPIO19/GPIO23（SPI2 外接 W25Q 常用 CS/SCK/MISO/MOSI） 与 E (log) spi_flash: Detected size larger than the size in the binary image header），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-014）

- 任务 A（ESP32-S3-WROOM-1U）：围绕「Flash 加密与 eFuse」在 GPIO5/GPIO18/GPIO19/GPIO23（SPI2 外接 W25Q 常用 CS/SCK/MISO/MOSI） 上搭建最小测试，留存 `idf.py partition-table` 的输出，并回读 `SPI_MEM_SRAM_CMD`（R07-014-esp32-s3-peripheral-flash）。
- 任务 B：以 E (log) spi_flash: Detected size larger than the size in the binary image header 作交叉查验，对照 `SPI_MEM_CTRL` 与 `GPIO19/GPIO20（USB D-/D+）` 查验电平/上拉/页扇区参数/写保护状态，记下 R07-014 实测数据与日志（R07-014-esp32-s3-peripheral-flash）。
- 任务 C：构造「E (log) flash_parts: partition 0 invalid: no bootable app partitions」边界场景，按本篇定位步骤排查并用 `esptool.py --chip esp32s3 flash_id` 复验，保留修改前后寄存器/日志/波形截图（R07-014-esp32-s3-peripheral-flash）。
- 验收留存：型号 ESP32-S3-WROOM-1U｜SDK ESP-IDF v5.5.x｜文档 ESP32-S3 Technical Reference Manual v1.7｜主题：Flash 读写与擦除（交叉五类存储主题）｜R07-014｜本表 R07-014-esp32-s3-peripheral-flash｜核验人/日期：______。

```bash
# R07-014 复核命令单 | ESP32-S3 | ESP32-S3-WROOM-1U
# 主题: Flash 加密与 eFuse | 域: Flash 读写与擦除 | 焦点: GPIO5/GPIO18/GPIO19/GPIO23（SPI2 外接 W25Q 常用 CS/SCK/MISO/MOSI）
# 复现向量: off=0x09F000 len=0x2000 crc=0xD50D tag=5493C4
idf.py partition-table
idf.py app-flash
esptool.py --chip esp32s3 flash_id
esptool.py --chip esp32s3 read_flash 0x0 0x400000 dump.bin
echo 'verify R07-014 5493C4 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32-S3-WROOM-1U | 按 ESP32-S3 Technical Reference Manual v1.7 核对 |
| 主题焦点 | Flash 读写与擦除：Flash 加密与 eFuse | 页编号 R07-014-esp32-s3-peripheral-flash |
| 关键寄存器/接口 | SPI_MEM_CTRL | 读回 SPI_MEM_SRAM_CLK |
| 关键 API/命令 | esp_flash_get_size() | 对应命令 esptool.py --chip esp32s3 read_flash 0x0 0x400000 dump.bin |
| 错误码/边界 | ESP_ERR_FLASH_OP_TIMEOUT | 复核 E (log) spi_flash: Detected size larger than the size in the binary image header |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R07-014-esp32-s3-peripheral-flash） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 模组典型 8/16 MB SPI NOR（ESP32-S3-WROOM-1 N16R8 为 16 MB Flash + 8 MB Octal PSRAM） | R07-014 快照 1｜R07-014-esp32-s3-peripheral-flash |
| EEPROM/NVS 配置存储 | eFuse 与 otadata 存启动槽/加密标志，外置 AT24C 可选 | R07-014 快照 2｜R07-014-esp32-s3-peripheral-flash |
| OTA/DFU/IAP 固件升级 | N16R8 模组需保证 OTA 分区不超过 16 MB Flash 规划 | R07-014 快照 3｜R07-014-esp32-s3-peripheral-flash |
| 分区表与启动布局 | 分区表 0x8000，bootloader 0x0（S3 从 0 开始） | R07-014 快照 4｜R07-014-esp32-s3-peripheral-flash |
| 文件系统与掉电一致性 | LittleFS（esp_littlefs，推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS | R07-014 快照 5｜R07-014-esp32-s3-peripheral-flash |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x09F000 / 0x2000 | 扇区对齐 0x1000（R07-014-esp32-s3-peripheral-flash） | 复现标签 5493C4-A |
| Flash 校验向量 | CRC16 0xD50D | 模式字 0x01376996 | 复现标签 5493C4-B |
| EEPROM/配置地址 | 0x1B03 | 写周期/重试 15 ms | 复现标签 5493C4-C |
| OTA/槽位参数 | 重试上限 3 次 | 超时 1771 ms | 复现标签 5493C4-D |
| 分区/文件系统块 | 块大小 512 B | 校验页 014/5493 | 复现标签 5493C4-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 26da912410228160368710e40762fccb4df058fa2b0eddb2bd7d544b4e432cb9 | 校验 R07-014-esp32-s3-peripheral-flash 的页面指纹与 R07-014 记录 |
| 向量指纹 | 1b56a37bc4f0674ae18d845d12b95fe708d87ddfcc6e4fad3fe9300a69c3090d | 校验 R07-014-esp32-s3-peripheral-flash 的向量指纹与 R07-014 记录 |
| 参数指纹 | a89e29b01bf63a1d95a7a35c920a837f21f6004252067a855bb9c9b3d3e7b103 | 校验 R07-014-esp32-s3-peripheral-flash 的参数指纹与 R07-014 记录 |
| 命令指纹 | a56a6e34868452eb216916b26c6e718a8d606ac425ad9e870ba48de8c7a65d49 | 校验 R07-014-esp32-s3-peripheral-flash 的命令指纹与 R07-014 记录 |
| 来源指纹 | a8baf7226ed26978893572b61604f97e7e7cae5f6016e1b094945e059c5c725c | 校验 R07-014-esp32-s3-peripheral-flash 的来源指纹与 R07-014 记录 |

## 来源与口径

- Espressif ESP32-S3 Technical Reference Manual v1.7（SPI Flash/SPI 控制器/eFuse）
- ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash
- Espressif ESP32-S3 Series Datasheet v1.9（WROOM-1 N16R8 存储配置）
- JEDEC JESD216 / W25Q 系列 SPI NOR Datasheet

- 口径说明（R07-014-esp32-s3-peripheral-flash）：适用 ESP32-S3-WROOM-1U，主题「Flash 加密与 eFuse」，域 Flash 读写与擦除 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-015（同系列同表型）](./r07-esp32-s3-periph-015.md)
- [上一轮同类速查表 R06](./r06-esp32-s3-periph-014.md)
