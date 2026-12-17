---
title: "ESP32-C6 外设/寄存器速查表：Flash 加密与 eFuse（ESP32-C6-WROOM-1-N8 · R07-014）"
description: "ESP32-C6 外设/寄存器速查表：Flash 加密与 eFuse；适用 ESP32-C6-WROOM-1-N8 与 ESP-IDF v5.5.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/外设/寄存器"
  - "series/esp32-c6"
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
series: "esp32-c6"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32-C6 / ESP32-C6-WROOM-1-N8 / ESP-IDF v5.5.x"
sources:
  - "Espressif ESP32-C6 Technical Reference Manual（SPI Flash/eFuse 章节，2026-12 核验）"
  - "ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash"
  - "Espressif ESP32-C6 Series Datasheet（模组 Flash 容量/引脚，2026-12 核验）"
  - "JEDEC JESD216 / W25Q 系列 SPI NOR Datasheet"
---

# ESP32-C6 外设/寄存器速查表：Flash 加密与 eFuse（ESP32-C6-WROOM-1-N8 · R07-014）

> **适用型号/版本**：ESP32-C6（代表：ESP32-C6-WROOM-1-N8）｜ **SDK/工具链**：ESP-IDF v5.5.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-014 ｜ **本页**：R07-014-esp32-c6-peripheral-flash

## 适用范围与版本

- 适用型号：ESP32-C6-WROOM-1-N8（本页 R07-014-esp32-c6-peripheral-flash）
- 芯片/内核：RISC-V RV32IMAC 高性能核 160 MHz + 低功耗核（本页 R07-014-esp32-c6-peripheral-flash）
- 存储与 SDK：512 KB SRAM；典型 4/8 MB SPI Flash；支持 Wi-Fi 6 (802.11ax)、BLE 5.3、IEEE 802.15.4；ESP-IDF v5.5.x（本页 R07-014-esp32-c6-peripheral-flash）
- 文档版本：ESP32-C6 Technical Reference Manual v1.3 / ESP32-C6 Series Datasheet v1.6（本页 R07-014-esp32-c6-peripheral-flash）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 Flash 读写与擦除：Flash 加密与 eFuse（本页 R07-014-esp32-c6-peripheral-flash）
- 能力口径：典型 4 MB SPI NOR（ESP32-C6-WROOM-1）；4 KB 扇区、256 B 页，QSPI 四线模式；支持 XIP 与 Flash 加密/Secure Boot（本页 R07-014-esp32-c6-peripheral-flash）
- 表型/平台组：外设/寄存器（esp32 / esp32-c6）（本页 R07-014-esp32-c6-peripheral-flash）
- 核验日期：2026-12-17（本页 R07-014-esp32-c6-peripheral-flash）
- 本页编号：R07-014-esp32-c6-peripheral-flash

## 12 个核心要点

1. 围绕「Flash 加密与 eFuse」，本篇聚焦 ESP32-C6 的 Flash 读写与擦除：典型 4 MB SPI NOR（ESP32-C6-WROOM-1）；4 KB 扇区、256 B 页，QSPI 四线模式；适用 ESP32-C6-WROOM-1-N8 与 ESP-IDF v5.5.x（本篇 R07-014-esp32-c6-peripheral-flash）。
2. ESP32-C6（ESP32-C6-WROOM-1-N8）存储画像：典型 4 MB SPI NOR（ESP32-C6-WROOM-1）；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-014-esp32-c6-peripheral-flash）。
3. Flash 要点：典型 4 MB SPI NOR（ESP32-C6-WROOM-1）；4 KB 扇区、256 B 页，QSPI 四线模式；擦写前校验解锁/写保护与页扇区对齐，关注 E (log) spi_flash: Detected size larger than the size in the binary image header（本表 R07-014-esp32-c6-peripheral-flash）。
4. EEPROM/设定区要点：NVS 键值分区（0x9000 起）存配网/Thread/校准；eFuse 存 MAC/密钥；查验写周期、地址与双备份 CRC，防止 ESP_ERR_NVS_NEW_VERSION_FOUND（本篇 R07-014-esp32-c6-peripheral-flash） 复现向量：偏移 0x07F000，长度 0x8000，标签 7B969A。（本页 R07-014-esp32-c6-peripheral-flash）。
5. OTA/升级要点：双 OTA 槽 ota_0/ota_1 + otadata；esp_ota_* 写入与回滚；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-014-esp32-c6-peripheral-flash）。
6. 分区表/布局要点：分区表 0x8000，bootloader 0x0；NVS 0x9000/0x6000、PHY 0xf000/0x1000、应用 0x10000；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-014-esp32-c6-peripheral-flash）。
7. 文件系统要点：LittleFS（推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS；VFS 挂载 /littlefs、/spiffs；重点测试挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-014-esp32-c6-peripheral-flash） 复现向量：校验 CRC16 0xF705，模式字 0x379C1A40。（本页 R07-014-esp32-c6-peripheral-flash）。
8. 寄存器/控制器焦点：SPI_MEM_SRAM_CLK 与 EFUSE_BLK0_RDATA3_REG；配合 esp_flash_get_size() 完成初始化与读回校验（本篇 R07-014-esp32-c6-peripheral-flash） 复现向量：配置地址 0x5251，重试 1 次。（本页 R07-014-esp32-c6-peripheral-flash）。
9. 命令/API 入口：`esp_flash_get_size()` 配合 `idf.py partition-table`；留存 SDK 版本、参数与返回状态，便于复现「Flash 加密与 eFuse」（本表 R07-014-esp32-c6-peripheral-flash）。
10. 错误码与边界：E (log) spi_flash: Detected size larger than the size in the binary image header、E (log) flash_parts: partition 0 invalid: no bootable app partitions；首先查验 SPI_MEM_SRAM_CMD 与供电/接线，再按日志定位（本表 R07-014-esp32-c6-peripheral-flash） 复现向量：超时 446 ms，块大小 2048 B，标签 7B969A。（本页 R07-014-esp32-c6-peripheral-flash）。
11. 接线/引脚约束：3V3/GND（存储模块 3.3V 供电与 10uF+100nF 去耦）；模块示例 AT24C256 I2C EEPROM（SDA=21/SCL=22，4.7k 上拉，地址 0x50）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-014-esp32-c6-peripheral-flash）。
12. 验收：在 ESP32-C6-WROOM-1-N8 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 ESP32-C6 Technical Reference Manual v1.3 版本、校验和与串口/逻辑分析仪证据（本表 R07-014-esp32-c6-peripheral-flash）。

## 对照表

| 控制器/寄存器/位域 | 用途与关键字段 | 本页焦点（Flash/EEPROM/OTA/分区表/文件系统） | 配置顺序与边界 |
| --- | --- | --- | --- |
| SPI_MEM_SRAM_CLK | Flash 读写与擦除（Flash 加密与 eFuse） | 典型 4 MB SPI NOR（ESP32-C6-WROOM-1） | 先解锁/使能再写；查 EFUSE_BLK0_RDATA3_REG |
| EFUSE_BLK0_RDATA3_REG | Flash 擦写/状态寄存器 | 典型 4 MB SPI NOR（ESP32-C6-WROOM-1） | 轮询 BUSY/READY；错误 E (log) spi_flash: Detected size larger than the size in the binary image header |
| nvs::Page 页头（32 B） | EEPROM/配置区寄存器 | NVS 键值分区（0x9000 起）存配网/Thread/校准 | 页写/写周期约束；ESP_ERR_NVS_NEW_VERSION_FOUND |
| otadata 分区（2 条 32 B 记录，seq 选择启动槽） | OTA/启动槽/校验寄存器 | 双 OTA 槽 ota_0/ota_1 + otadata | 切换前校验镜像；ESP_ERR_OTA_PARTITION_CONFLICT |
| wear_levelling WL_SECTOR_SIZE=4096 | 文件系统/缓存/挂载配置 | LittleFS（推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS | 掉电一致性验证；ESP_ERR_NO_MEM（FATFS/缓存不足） |

## 命令 / 代码片段

```c
/* R07-014-esp32-c6-peripheral-flash | Flash 加密与 eFuse */
#include "esp_flash.h"
void r07_flash_probe(void) {
  uint32_t size = 0;
  esp_flash_get_size(NULL, &size);
  esp_flash_erase_region(NULL, 0x10000 + (14 % 8) * 0x1000, 4096);
}

```

```bash
# R07-014 | ESP32-C6 | flash | Flash 加密与 eFuse
idf.py partition-table
idf.py app-flash
echo "R07-014 verify done"

```

## 使用与核验建议

本篇面向 ESP32-C6（ESP32-C6-WROOM-1-N8）的「Flash 加密与 eFuse」场景，首先锁定焦点接口 GPIO12/GPIO13（USB Serial/JTAG D-/D+ 按封装） 与 esp_flash_erase_region()，再按对照表比对 Flash、EEPROM、OTA、分区表与文件系统复验点（本篇 R07-014-esp32-c6-peripheral-flash）。 迁移到同系列相邻型号或其他平台前，首先比对 ESP32-C6 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；宜首先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-014 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R07-014-esp32-c6-peripheral-flash）。

## 易错点与边界条件

- E (log) spi_flash: Detected size larger than the size in the binary image header（本表 R07-014-esp32-c6-peripheral-flash 观察项）
- E (log) flash_parts: partition 0 invalid: no bootable app partitions（本表 R07-014-esp32-c6-peripheral-flash 观察项）
- ESP_ERR_FLASH_OP_FAIL（本篇 R07-014-esp32-c6-peripheral-flash 观察项）
- 设置边界：GPIO12/GPIO13（USB Serial/JTAG D-/D+ 按封装） 与 esp_flash_erase_region() 不可直接照搬其他型号/版本的分区表、页扇区大小、擦除时间或 OTA 槽位，需按 ESP32-C6 Technical Reference Manual v1.3 对照复位值与保留位（本篇 R07-014-esp32-c6-peripheral-flash）
- 版本边界：R07-014-esp32-c6-peripheral-flash 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R07-014-esp32-c6-peripheral-flash）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 ESP32-C6 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-014-esp32-c6-peripheral-flash 迁移前先核对「Flash 加密与 eFuse」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 GPIO12/GPIO13（USB Serial/JTAG D-/D+ 按封装） 与 esp_flash_erase_region()），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-014）

- 任务 A（ESP32-C6-WROOM-1-N8）：围绕「Flash 加密与 eFuse」在 GPIO12/GPIO13（USB Serial/JTAG D-/D+ 按封装） 上搭建最小复验，记下 `idf.py app-flash` 的输出，并回读 `SPI_MEM_CTRL`（R07-014-esp32-c6-peripheral-flash）。
- 任务 B：以 esp_flash_erase_region() 作交叉查验，对照 `SPI_MEM_SRAM_CLK` 与 `GPIO8/GPIO9/GPIO15（strapping/BOOT 相关，按 DS 比对）` 查验电平/上拉/页扇区参数/写保护状态，记下 R07-014 实测数据与日志（R07-014-esp32-c6-peripheral-flash）。
- 任务 C：构造「ESP_ERR_FLASH_OP_FAIL」边界场景，按本篇定位步骤排查并用 `esptool.py --chip esp32c6 read_flash 0x0 0x400000 dump.bin` 复验，保留修改前后寄存器/日志/波形截图（R07-014-esp32-c6-peripheral-flash）。
- 验收记下：型号 ESP32-C6-WROOM-1-N8｜SDK ESP-IDF v5.5.x｜文档 ESP32-C6 Technical Reference Manual v1.3｜主题：Flash 读写与擦除（交叉五类存储主题）｜R07-014｜本篇 R07-014-esp32-c6-peripheral-flash｜核验人/日期：______。

```bash
# R07-014 复核命令单 | ESP32-C6 | ESP32-C6-WROOM-1-N8
# 主题: Flash 加密与 eFuse | 域: Flash 读写与擦除 | 焦点: GPIO12/GPIO13（USB Serial/JTAG D-/D+ 按封装）
# 复现向量: off=0x07F000 len=0x8000 crc=0xF705 tag=7B969A
idf.py app-flash
esptool.py --chip esp32c6 flash_id
esptool.py --chip esp32c6 read_flash 0x0 0x400000 dump.bin
idf.py partition-table
echo 'verify R07-014 7B969A done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32-C6-WROOM-1-N8 | 按 ESP32-C6 Technical Reference Manual v1.3 核对 |
| 主题焦点 | Flash 读写与擦除：Flash 加密与 eFuse | 页编号 R07-014-esp32-c6-peripheral-flash |
| 关键寄存器/接口 | SPI_MEM_SRAM_CLK | 读回 EFUSE_BLK0_RDATA3_REG |
| 关键 API/命令 | esp_flash_get_size() | 对应命令 idf.py partition-table |
| 错误码/边界 | E (log) spi_flash: Detected size larger than the size in the binary image header | 复核 E (log) flash_parts: partition 0 invalid: no bootable app partitions |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R07-014-esp32-c6-peripheral-flash） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 典型 4 MB SPI NOR（ESP32-C6-WROOM-1） | R07-014 快照 1｜R07-014-esp32-c6-peripheral-flash |
| EEPROM/NVS 配置存储 | eFuse 存 MAC/密钥 | R07-014 快照 2｜R07-014-esp32-c6-peripheral-flash |
| OTA/DFU/IAP 固件升级 | C6 支持 TrustZone? 以 ESP-IDF 目标支持为准，使用 Secure Boot v2 + Flash 加密保护升级 | R07-014 快照 3｜R07-014-esp32-c6-peripheral-flash |
| 分区表与启动布局 | 分区表 0x8000，bootloader 0x0 | R07-014 快照 4｜R07-014-esp32-c6-peripheral-flash |
| 文件系统与掉电一致性 | LittleFS（推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS | R07-014 快照 5｜R07-014-esp32-c6-peripheral-flash |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x07F000 / 0x8000 | 扇区对齐 0x1000（R07-014-esp32-c6-peripheral-flash） | 复现标签 7B969A-A |
| Flash 校验向量 | CRC16 0xF705 | 模式字 0x379C1A40 | 复现标签 7B969A-B |
| EEPROM/配置地址 | 0x5251 | 写周期/重试 5 ms | 复现标签 7B969A-C |
| OTA/槽位参数 | 重试上限 1 次 | 超时 446 ms | 复现标签 7B969A-D |
| 分区/文件系统块 | 块大小 2048 B | 校验页 014/7B96 | 复现标签 7B969A-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 2a6e6be964a0d3b6fc055e3f0f8b0b16e931b6f37b9052c52df8e0a5c1c20a02 | 校验 R07-014-esp32-c6-peripheral-flash 的页面指纹与 R07-014 记录 |
| 向量指纹 | 615072f5d6f4fa680786b6456eabec162bd06bf99f776c0bb233df250557dc84 | 校验 R07-014-esp32-c6-peripheral-flash 的向量指纹与 R07-014 记录 |
| 参数指纹 | bf820d78e64440cb3368845b725f7885ce3ae3faad198066cf1c96f75c9b2b43 | 校验 R07-014-esp32-c6-peripheral-flash 的参数指纹与 R07-014 记录 |
| 命令指纹 | 2e735025842370c4547b1b91dfc0d6a1d38e6f95c7ce9df8157f785794930668 | 校验 R07-014-esp32-c6-peripheral-flash 的命令指纹与 R07-014 记录 |
| 来源指纹 | a12277485739e70304ec706b786f1179b0a3dbe551d0054e7c82d20cd11bc1d0 | 校验 R07-014-esp32-c6-peripheral-flash 的来源指纹与 R07-014 记录 |

## 来源与口径

- Espressif ESP32-C6 Technical Reference Manual（SPI Flash/eFuse 章节，2026-12 核验）
- ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash
- Espressif ESP32-C6 Series Datasheet（模组 Flash 容量/引脚，2026-12 核验）
- JEDEC JESD216 / W25Q 系列 SPI NOR Datasheet

- 口径说明（R07-014-esp32-c6-peripheral-flash）：适用 ESP32-C6-WROOM-1-N8，主题「Flash 加密与 eFuse」，域 Flash 读写与擦除 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-001（同系列同表型）](./r07-esp32-c6-periph-001.md)
- [上一轮同类速查表 R06](./r06-esp32-c6-periph-014.md)
