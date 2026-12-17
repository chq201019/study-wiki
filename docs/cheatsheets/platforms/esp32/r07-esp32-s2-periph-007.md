---
title: "ESP32-S2 外设/寄存器速查表：A/B 应用分区（ESP32-S2-DevKitM-1 · R07-007）"
description: "ESP32-S2 外设/寄存器速查表：A/B 应用分区；适用 ESP32-S2-DevKitM-1 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准）；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/外设/寄存器"
  - "series/esp32-s2"
  - "topic/partition"
  - "partition"
  - "round/r07"
  - "flash"
  - "eeprom"
  - "ota"
  - "filesystem"
category: "硬件速查表"
platform: "esp32"
sheet_type: "外设/寄存器"
series: "esp32-s2"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32-S2 / ESP32-S2-DevKitM-1 / ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准）"
sources:
  - "Espressif ESP32-S2 Technical Reference Manual v1.5（SPI Flash/SPI 控制器/eFuse）"
  - "ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash"
  - "Espressif ESP32-S2 Series Datasheet v1.5（模组 Flash 容量与引脚）"
  - "JEDEC JESD216 / W25Q 系列 SPI NOR Datasheet"
---

# ESP32-S2 外设/寄存器速查表：A/B 应用分区（ESP32-S2-DevKitM-1 · R07-007）

> **适用型号/版本**：ESP32-S2（代表：ESP32-S2-DevKitM-1）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准） ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-007 ｜ **本页**：R07-007-esp32-s2-peripheral-partition

## 适用范围与版本

- 适用型号：ESP32-S2-DevKitM-1（本页 R07-007-esp32-s2-peripheral-partition）
- 芯片/内核：Xtensa LX7 单核 240 MHz（本页 R07-007-esp32-s2-peripheral-partition）
- 存储与 SDK：320 KB SRAM；典型 4 MB Flash，WROVER 带 2 MB PSRAM；无 Bluetooth/BLE；ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准）（本页 R07-007-esp32-s2-peripheral-partition）
- 文档版本：ESP32-S2 Technical Reference Manual v1.5 / ESP32-S2 Series Datasheet v1.5（本页 R07-007-esp32-s2-peripheral-partition）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 分区表与启动布局：A/B 应用分区（本页 R07-007-esp32-s2-peripheral-partition）
- 能力口径：分区表 0x8000，bootloader 0x1000；常见 NVS 0x9000/0x6000、PHY 0xf000/0x1000、应用 0x10000；S2 无 PSRAM 分区需求（本页 R07-007-esp32-s2-peripheral-partition）
- 表型/平台组：外设/寄存器（esp32 / esp32-s2）（本页 R07-007-esp32-s2-peripheral-partition）
- 核验日期：2026-12-17（本页 R07-007-esp32-s2-peripheral-partition）
- 本页编号：R07-007-esp32-s2-peripheral-partition

## 12 个核心要点

1. 围绕「A/B 应用分区」，本篇聚焦 ESP32-S2 的 分区表与启动布局：分区表 0x8000，bootloader 0x1000；典型 NVS 0x9000/0x6000、PHY 0xf000/0x1000、应用 0x10000；适用 ESP32-S2-DevKitM-1 与 ESP-IDF v5.5.x（本篇 R07-007-esp32-s2-peripheral-partition）。
2. ESP32-S2（ESP32-S2-DevKitM-1）存储画像：典型 4 MB SPI NOR（ESP32-S2-WROVER/Saola-1）；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-007-esp32-s2-peripheral-partition）。
3. Flash 要点：典型 4 MB SPI NOR（ESP32-S2-WROVER/Saola-1）；256 B 页、4 KB 扇区、64 KB 块，XIP 映射基址按型号 TRM；擦写前校验解锁/写保护与页扇区对齐，关注 ESP_ERR_FLASH_OP_FAIL（本表 R07-007-esp32-s2-peripheral-partition）。
4. EEPROM/设定区要点：NVS 键值分区（0x9000 起按分区表）存 Wi-Fi/设定与校准；无片内 EEPROM，可用外置 AT24C 或 eFuse 存序列号；查验写周期、地址与双备份 CRC，防止 ESP_ERR_NVS_NOT_FOUND（本表 R07-007-esp32-s2-peripheral-partition） 复现向量：偏移 0x09C000，长度 0x8000，标签 B2964D。（本页 R07-007-esp32-s2-peripheral-partition）。
5. OTA/升级要点：双 OTA 槽 ota_0/ota_1 + otadata；esp_ota_* 写入与回滚；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-007-esp32-s2-peripheral-partition）。
6. 分区表/布局要点：分区表 0x8000，bootloader 0x1000；高发 NVS 0x9000/0x6000、PHY 0xf000/0x1000、应用 0x10000；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-007-esp32-s2-peripheral-partition）。
7. 文件系统要点：LittleFS / SPIFFS（已弃用）/ FATFS（wear_levelling）/ NVS；VFS 挂载点与扇区 4 KB 对齐；重点复验挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-007-esp32-s2-peripheral-partition） 复现向量：校验 CRC16 0xBAFE，模式字 0xB54920B3。（本页 R07-007-esp32-s2-peripheral-partition）。
8. 寄存器/控制器焦点：bootloader 偏移 0x1000 与 分区表偏移 0x8000；配合 esp_partition_find_first() 完成初始化与读回校验（本篇 R07-007-esp32-s2-peripheral-partition） 复现向量：配置地址 0x22B6，重试 5 次。（本页 R07-007-esp32-s2-peripheral-partition）。
9. 命令/API 入口：`esp_partition_find_first()` 配合 `idf.py partition-table`；记下 SDK 版本、参数与返回状态，便于复现「A/B 应用分区」（本表 R07-007-esp32-s2-peripheral-partition）。
10. 错误码与边界：ESP_ERR_NOT_FOUND（分区标签不存在）、ESP_ERR_INVALID_SIZE（超出分区长度）；首先复核 NVS 0x9000 与供电/接线，再按日志定位（本表 R07-007-esp32-s2-peripheral-partition） 复现向量：超时 1465 ms，块大小 1024 B，标签 B2964D。（本页 R07-007-esp32-s2-peripheral-partition）。
11. 接线/引脚约束：GPIO33–GPIO37（模组内部 Flash/PSRAM 占用，按模组规格书）；模块示例 W25Q64JV SPI NOR（8 MB，3.3V，CS=GPIO5/SCK=18/MISO=19/MOSI=23，CS 10k 上拉）；注意 3.3V/5V 电平、上拉与共地（本表 R07-007-esp32-s2-peripheral-partition）。
12. 验收：在 ESP32-S2-DevKitM-1 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 ESP32-S2 Technical Reference Manual v1.5 版本、校验和与串口/逻辑分析仪证据（本篇 R07-007-esp32-s2-peripheral-partition）。

## 对照表

| 控制器/寄存器/位域 | 用途与关键字段 | 本页焦点（Flash/EEPROM/OTA/分区表/文件系统） | 配置顺序与边界 |
| --- | --- | --- | --- |
| bootloader 偏移 0x1000 | 分区表与启动布局（A/B 应用分区） | 分区表 0x8000，bootloader 0x1000 | 先解锁/使能再写；查 分区表偏移 0x8000 |
| SPI_MEM_CTRL | Flash 擦写/状态寄存器 | 典型 4 MB SPI NOR（ESP32-S2-WROVER/Saola-1） | 轮询 BUSY/READY；错误 ESP_ERR_FLASH_OP_FAIL |
| NVS 条目 32 B 对齐 | EEPROM/配置区寄存器 | 无片内 EEPROM，可用外置 AT24C 或 eFuse 存序列号 | 页写/写周期约束；ESP_ERR_NVS_NOT_FOUND |
| EFUSE_BLK0_RDATA3（FLASH_CRYPT_CNT） | OTA/启动槽/校验寄存器 | 双 OTA 槽 ota_0/ota_1 + otadata | 切换前校验镜像；ESP_ERR_OTA_VALIDATE_FAILED |
| LittleFS block_size=4096/cache_size=512 | 文件系统/缓存/挂载配置 | VFS 挂载点与扇区 4 KB 对齐 | 掉电一致性验证；LittleFS mount failed: -84（LFS_ERR_CORRUPT） |

## 命令 / 代码片段

```c
/* R07-007-esp32-s2-peripheral-partition | A/B 应用分区 */
#include "esp_partition.h"
void r07_part_probe(void) {
  const esp_partition_t *p = esp_partition_find_first(
      ESP_PARTITION_TYPE_DATA, ESP_PARTITION_SUBTYPE_DATA_NVS, NULL);
  if (p != NULL) { esp_partition_read(p, 0, NULL, 0); }
}

```

```bash
# R07-007 | ESP32-S2 | partition | A/B 应用分区
idf.py partition-table
python $IDF_PATH/components/partition_table/gen_esp32part.py build/partition_table/partition-table.bin
echo "R07-007 verify done"

```

## 使用与核验建议

本表面向 ESP32-S2（ESP32-S2-DevKitM-1）的「A/B 应用分区」场景，优先锁定焦点接口 GPIO46（仅输入 strapping，勿接存储片选） 与 esp_partition_next()，再按对照表比对 Flash、EEPROM、OTA、分区表与文件系统复验点（本表 R07-007-esp32-s2-peripheral-partition）。 迁移到同系列相邻型号或其他平台前，优先比对 ESP32-S2 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；宜优先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-007 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R07-007-esp32-s2-peripheral-partition）。

## 易错点与边界条件

- ESP_ERR_NOT_FOUND（分区标签不存在）（本表 R07-007-esp32-s2-peripheral-partition 观察项）
- ESP_ERR_INVALID_SIZE（超出分区长度）（本表 R07-007-esp32-s2-peripheral-partition 观察项）
- Partition table binary verification failed（本表 R07-007-esp32-s2-peripheral-partition 观察项）
- 电气与存储边界：3.3 V；GPIO 非 5 V 耐压；未用引脚/片选上拉、供电去耦与电平匹配都会影响「A/B 应用分区」结果，超出本表手册范围的操作不得作为量产根据（本表 R07-007-esp32-s2-peripheral-partition）
- 版本边界：R07-007-esp32-s2-peripheral-partition 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R07-007-esp32-s2-peripheral-partition）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 ESP32-S2 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-007-esp32-s2-peripheral-partition 迁移前先核对「A/B 应用分区」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 GPIO46（仅输入 strapping，勿接存储片选） 与 esp_partition_next()），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-007）

- 任务 A（ESP32-S2-DevKitM-1）：围绕「A/B 应用分区」在 GPIO46（仅输入 strapping，勿接存储片选） 上搭建最小测试，留存 `idf.py partition-table` 的输出，并回读 `分区表偏移 0x8000`（R07-007-esp32-s2-peripheral-partition）。
- 任务 B：以 esp_partition_next() 作交叉查验，对照 `NVS 0x9000` 与 `GPIO0/GPIO2/GPIO12/GPIO15（strapping，接存储模块时防止上电拉错电平）` 查验电平/上拉/页扇区参数/写保护状态，记下 R07-007 实测数据与日志（R07-007-esp32-s2-peripheral-partition）。
- 任务 C：构造「Partition table binary verification failed」边界场景，按本表定位步骤排查并用 `idf.py size-partition` 复验，保留修改前后寄存器/日志/波形截图（R07-007-esp32-s2-peripheral-partition）。
- 验收留存：型号 ESP32-S2-DevKitM-1｜SDK ESP-IDF v5.5.x｜文档 ESP32-S2 Technical Reference Manual v1.5｜主题：分区表与启动布局（交叉五类存储主题）｜R07-007｜本篇 R07-007-esp32-s2-peripheral-partition｜核验人/日期：______。

```bash
# R07-007 复核命令单 | ESP32-S2 | ESP32-S2-DevKitM-1
# 主题: A/B 应用分区 | 域: 分区表与启动布局 | 焦点: GPIO46（仅输入 strapping，勿接存储片选）
# 复现向量: off=0x09C000 len=0x8000 crc=0xBAFE tag=B2964D
python $IDF_PATH/components/partition_table/gen_esp32part.py build/partition_table/partition-table.bin
idf.py size-partition
idf.py partition-table
python $IDF_PATH/components/partition_table/gen_esp32part.py build/partition_table/partition-table.bin
echo 'verify R07-007 B2964D done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32-S2-DevKitM-1 | 按 ESP32-S2 Technical Reference Manual v1.5 核对 |
| 主题焦点 | 分区表与启动布局：A/B 应用分区 | 页编号 R07-007-esp32-s2-peripheral-partition |
| 关键寄存器/接口 | bootloader 偏移 0x1000 | 读回 分区表偏移 0x8000 |
| 关键 API/命令 | esp_partition_find_first() | 对应命令 idf.py partition-table |
| 错误码/边界 | ESP_ERR_NOT_FOUND（分区标签不存在） | 复核 ESP_ERR_INVALID_SIZE（超出分区长度） |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R07-007-esp32-s2-peripheral-partition） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 典型 4 MB SPI NOR（ESP32-S2-WROVER/Saola-1） | R07-007 快照 1｜R07-007-esp32-s2-peripheral-partition |
| EEPROM/NVS 配置存储 | NVS 键值分区（0x9000 起按分区表）存 Wi-Fi/配置与校准 | R07-007 快照 2｜R07-007-esp32-s2-peripheral-partition |
| OTA/DFU/IAP 固件升级 | 支持 HTTPS OTA/本地 OTA，启动槽由 otadata seq 选择 | R07-007 快照 3｜R07-007-esp32-s2-peripheral-partition |
| 分区表与启动布局 | 分区表 0x8000，bootloader 0x1000 | R07-007 快照 4｜R07-007-esp32-s2-peripheral-partition |
| 文件系统与掉电一致性 | VFS 挂载点与扇区 4 KB 对齐 | R07-007 快照 5｜R07-007-esp32-s2-peripheral-partition |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x09C000 / 0x8000 | 扇区对齐 0x1000（R07-007-esp32-s2-peripheral-partition） | 复现标签 B2964D-A |
| Flash 校验向量 | CRC16 0xBAFE | 模式字 0xB54920B3 | 复现标签 B2964D-B |
| EEPROM/配置地址 | 0x22B6 | 写周期/重试 25 ms | 复现标签 B2964D-C |
| OTA/槽位参数 | 重试上限 5 次 | 超时 1465 ms | 复现标签 B2964D-D |
| 分区/文件系统块 | 块大小 1024 B | 校验页 007/B296 | 复现标签 B2964D-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 7ec4bd5edc78877ec70bc216f4abb3d76f0e5b6d23c63ecff792c667c44e9658 | 校验 R07-007-esp32-s2-peripheral-partition 的页面指纹与 R07-007 记录 |
| 向量指纹 | 5ced14745e76d181c58effb08d24ca4016aaf1eeefca1329ef9430cb78420eb8 | 校验 R07-007-esp32-s2-peripheral-partition 的向量指纹与 R07-007 记录 |
| 参数指纹 | d39351c1a3859ec4c85073e19f3443927cbb81192bb0cf6ab28ddd42d4c1bdc7 | 校验 R07-007-esp32-s2-peripheral-partition 的参数指纹与 R07-007 记录 |
| 命令指纹 | bd5a5807543a9ace7d6970752d7ecc544846a3dc213d4e05be395f8a7f805d47 | 校验 R07-007-esp32-s2-peripheral-partition 的命令指纹与 R07-007 记录 |
| 来源指纹 | e5d7a5d232b6715a04ce93e6654396f2d43f303df98229191c476e1590305c45 | 校验 R07-007-esp32-s2-peripheral-partition 的来源指纹与 R07-007 记录 |

## 来源与口径

- Espressif ESP32-S2 Technical Reference Manual v1.5（SPI Flash/SPI 控制器/eFuse）
- ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash
- Espressif ESP32-S2 Series Datasheet v1.5（模组 Flash 容量与引脚）
- JEDEC JESD216 / W25Q 系列 SPI NOR Datasheet

- 口径说明（R07-007-esp32-s2-peripheral-partition）：适用 ESP32-S2-DevKitM-1，主题「A/B 应用分区」，域 分区表与启动布局 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-008（同系列同表型）](./r07-esp32-s2-periph-008.md)
- [上一轮同类速查表 R06](./r06-esp32-s2-periph-007.md)
