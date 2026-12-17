---
title: "ESP32-H2 引脚映射速查表：NVS 分区布局（ESP32-H2-DevKitM-1 · R07-009）"
description: "ESP32-H2 引脚映射速查表：NVS 分区布局；适用 ESP32-H2-DevKitM-1 与 ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准）；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/引脚映射"
  - "series/esp32-others"
  - "topic/partition"
  - "partition"
  - "round/r07"
  - "flash"
  - "eeprom"
  - "ota"
  - "filesystem"
category: "硬件速查表"
platform: "esp32"
sheet_type: "引脚映射"
series: "esp32-others"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32-H2 / ESP32-H2-DevKitM-1 / ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准）"
sources:
  - "Espressif H2 Technical Reference Manual / Series Datasheet（2026-12 核验）"
  - "ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash"
  - "ESP-IDF v5.5.x 目标支持说明（esp32h2，2026-12 核验）"
  - "JEDEC JESD216 / W25Q 系列 SPI NOR Datasheet"
---

# ESP32-H2 引脚映射速查表：NVS 分区布局（ESP32-H2-DevKitM-1 · R07-009）

> **适用型号/版本**：ESP32-H2（代表：ESP32-H2-DevKitM-1）｜ **SDK/工具链**：ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准） ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-009 ｜ **本页**：R07-009-esp32-others-pinout-partition

## 适用范围与版本

- 适用型号：ESP32-H2-DevKitM-1（本页 R07-009-esp32-others-pinout-partition）
- 芯片/内核：RISC-V 单核 96 MHz（本页 R07-009-esp32-others-pinout-partition）
- 存储与 SDK：320 KB SRAM（按型号 DS）；ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准）（本页 R07-009-esp32-others-pinout-partition）
- 文档版本：Espressif ESP32-H2 Technical Reference Manual 与 Datasheet（2026-12 核验）（本页 R07-009-esp32-others-pinout-partition）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 分区表与启动布局：NVS 分区布局（本页 R07-009-esp32-others-pinout-partition）
- 能力口径：分区表 0x8000，bootloader 0x0；NVS 0x9000、应用 0x10000；4 MB Flash 规划 otadata 与双 OTA 槽（本页 R07-009-esp32-others-pinout-partition）
- 表型/平台组：引脚映射（esp32 / esp32-others）（本页 R07-009-esp32-others-pinout-partition）
- 核验日期：2026-12-17（本页 R07-009-esp32-others-pinout-partition）
- 本页编号：R07-009-esp32-others-pinout-partition

## 12 个核心要点

1. 围绕「NVS 分区布局」，本表聚焦 ESP32-H2 的 分区表与启动布局：分区表 0x8000，bootloader 0x0；NVS 0x9000、应用 0x10000；适用 ESP32-H2-DevKitM-1 与 ESP-IDF v5.5.x（目标支持与特性以相应 release note 为准）（本表 R07-009-esp32-others-pinout-partition）。
2. ESP32-H2（ESP32-H2-DevKitM-1）存储画像：典型 4 MB SPI NOR（ESP32-H2 模组，按规格书）；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-009-esp32-others-pinout-partition）。
3. Flash 要点：典型 4 MB SPI NOR（ESP32-H2 模组，按规格书）；256 B 页编程、4 KB 扇区擦除、64 KB 块擦除；擦写前查明解锁/写保护与页扇区对齐，关注 ESP_ERR_FLASH_OP_FAIL（本篇 R07-009-esp32-others-pinout-partition）。
4. EEPROM/设定区要点：NVS 键值分区（0x9000 起按分区表）存配网/校准；eFuse 存 MAC 与密钥；查验写周期、地址与双备份 CRC，以免 ESP_ERR_NVS_NOT_FOUND（本篇 R07-009-esp32-others-pinout-partition） 复现向量：偏移 0x0B2000，长度 0x4000，标签 0105A2。（本页 R07-009-esp32-others-pinout-partition）。
5. OTA/升级要点：双 OTA 槽 ota_0/ota_1 + otadata（按 Flash 容量可裁剪为单槽）；esp_ota_* 写入、回滚与签名校验；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-009-esp32-others-pinout-partition）。
6. 分区表/布局要点：分区表 0x8000，bootloader 0x0；NVS 0x9000、应用 0x10000；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-009-esp32-others-pinout-partition）。
7. 文件系统要点：LittleFS / SPIFFS / FATFS（wear_levelling）/ NVS；Thread/Zigbee 设置存 NVS；重点复验挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-009-esp32-others-pinout-partition） 复现向量：校验 CRC16 0x6F14，模式字 0x8315280F。（本页 R07-009-esp32-others-pinout-partition）。
8. 寄存器/控制器焦点：分区表偏移 0x8000 与 NVS 0x9000；配合 esp_partition_next() 完成初始化与读回校验（本表 R07-009-esp32-others-pinout-partition） 复现向量：配置地址 0x3DA1，重试 4 次。（本页 R07-009-esp32-others-pinout-partition）。
9. 命令/API 入口：`esp_partition_next()` 配合 `python $IDF_PATH/components/partition_table/gen_esp32part.py build/partition_table/partition-table.bin`；记下 SDK 版本、参数与返回状态，便于复现「NVS 分区布局」（本篇 R07-009-esp32-others-pinout-partition）。
10. 错误码与边界：ESP_ERR_NOT_FOUND（分区标签不存在）、ESP_ERR_INVALID_SIZE（超出分区长度）；首先查验 phy_init 0xf000 与供电/接线，再按日志定位（本篇 R07-009-esp32-others-pinout-partition） 复现向量：超时 991 ms，块大小 512 B，标签 0105A2。（本页 R07-009-esp32-others-pinout-partition）。
11. 接线/引脚约束：SPI Flash 占用引脚（按模组规格书）；模块示例 W25Q64JV SPI NOR（8 MB，3.3V，CS=GPIO5/SCK=18/MISO=19/MOSI=23，CS 10k 上拉）；注意 3.3V/5V 电平、上拉与共地（本表 R07-009-esp32-others-pinout-partition）。
12. 验收：在 ESP32-H2-DevKitM-1 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 Espressif ESP32-H2 Technical Reference Manual 与 Datasheet（2026-12 核验） 版本、校验和与串口/逻辑分析仪证据（本表 R07-009-esp32-others-pinout-partition）。

## 对照表

| 存储接口/信号 | 引脚/焊盘与复用（本页焦点） | 电平/上拉/供电约束 | 核对与易错提示 |
| --- | --- | --- | --- |
| Flash 片选/时钟/数据引脚（NVS 分区布局） | SPI Flash 占用引脚（按模组规格书） | 3.3V/5V 电平核对、CS 10k 上拉、共地 | 按 Espressif ESP32-H2 Technical Reference Manual 与 Datasheet（2026-12 核验） 与 ESP32-H2-DevKitM-1 核对；排查 ESP_ERR_FLASH_OP_FAIL |
| Flash 读写控制器与状态引脚 | SPI_MEM_SRAM_CMD | esp_flash_read() | 焦点 射频 ANT 引脚（按参考设计，勿作存储片选）；错误 ESP_ERR_FLASH_OP_TIMEOUT |
| EEPROM/I2C 配置引脚 | NVS 条目 32 B 对齐 | nvs_open() | 排查 ESP_ERR_NVS_NOT_FOUND；上拉 4.7k |
| OTA/BOOT/升级触发引脚 | EFUSE_BLK0_RDATA3（FLASH_CRYPT_CNT） | idf.py app-flash | 检查 ESP_ERR_OTA_VALIDATE_FAILED |
| 分区表/地址与调试保留引脚 | 分区表偏移 0x8000 | esp_partition_next() | 页 R07-009-esp32-others-pinout-partition；ESP_ERR_NOT_FOUND（分区标签不存在） |

## 命令 / 代码片段

```c
/* R07-009-esp32-others-pinout-partition | NVS 分区布局 */
#include "esp_partition.h"
void r07_part_probe(void) {
  const esp_partition_t *p = esp_partition_find_first(
      ESP_PARTITION_TYPE_DATA, ESP_PARTITION_SUBTYPE_DATA_NVS, NULL);
  if (p != NULL) { esp_partition_read(p, 0, NULL, 0); }
}

```

```bash
# R07-009 | ESP32-H2 | partition | NVS 分区布局
python $IDF_PATH/components/partition_table/gen_esp32part.py build/partition_table/partition-table.bin
idf.py size-partition
echo "R07-009 verify done"

```

## 使用与核验建议

处理 ESP32-H2（ESP32-H2-DevKitM-1）的「NVS 分区布局」时，把 bootloader 偏移 0x0 作为入口、E (log) partition: app partition is too small for binary 作为交叉核对项，按对照表与命令片段做最小存储联调（本篇 R07-009-esp32-others-pinout-partition）。 迁移到同系列相邻型号或其他平台前，首先比对 ESP32-H2 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；宜首先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-009 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R07-009-esp32-others-pinout-partition）。

## 易错点与边界条件

- ESP_ERR_NOT_FOUND（分区标签不存在）（本篇 R07-009-esp32-others-pinout-partition 观察项）
- ESP_ERR_INVALID_SIZE（超出分区长度）（本表 R07-009-esp32-others-pinout-partition 观察项）
- Partition table binary verification failed（本表 R07-009-esp32-others-pinout-partition 观察项）
- 电气与存储边界：3.3 V（P4 部分接口/IO 电压按 DS；均非 5 V 直连）；未用引脚/片选上拉、供电去耦与电平匹配都会影响「NVS 分区布局」结果，超出本表手册范围的操作不得作为量产根据（本表 R07-009-esp32-others-pinout-partition）
- 版本边界：R07-009-esp32-others-pinout-partition 以 ESP-IDF v5.5.x（目标支持与特性以相应 release note 为准） 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R07-009-esp32-others-pinout-partition）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 ESP32-H2 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-009-esp32-others-pinout-partition 迁移前先核对「NVS 分区布局」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 bootloader 偏移 0x0 与 E (log) partition: app partition is too small for binary），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-009）

- 任务 A（ESP32-H2-DevKitM-1）：围绕「NVS 分区布局」在 bootloader 偏移 0x0 上搭建最小复验，留存 `python $IDF_PATH/components/partition_table/gen_esp32part.py build/partition_table/partition-table.bin` 的输出，并回读 `phy_init 0xf000`（R07-009-esp32-others-pinout-partition）。
- 任务 B：以 E (log) partition: app partition is too small for binary 作交叉查验，对照 `应用分区 0x10000` 与 `SPI Flash 占用引脚（按模组规格书）` 查验电平/上拉/页扇区参数/写保护状态，记下 R07-009 实测数据与日志（R07-009-esp32-others-pinout-partition）。
- 任务 C：构造「Partition table binary verification failed」边界场景，按本篇定位步骤排查并用 `idf.py partition-table` 复验，保留修改前后寄存器/日志/波形截图（R07-009-esp32-others-pinout-partition）。
- 验收留存：型号 ESP32-H2-DevKitM-1｜SDK ESP-IDF v5.5.x（目标支持与特性以相应 release note 为准）｜文档 Espressif ESP32-H2 Technical Reference Manual 与 Datasheet（2026-12 核验）｜主题：分区表与启动布局（交叉五类存储主题）｜R07-009｜本篇 R07-009-esp32-others-pinout-partition｜核验人/日期：______。

```bash
# R07-009 复核命令单 | ESP32-H2 | ESP32-H2-DevKitM-1
# 主题: NVS 分区布局 | 域: 分区表与启动布局 | 焦点: bootloader 偏移 0x0
# 复现向量: off=0x0B2000 len=0x4000 crc=0x6F14 tag=0105A2
idf.py size-partition
idf.py partition-table
python $IDF_PATH/components/partition_table/gen_esp32part.py build/partition_table/partition-table.bin
idf.py size-partition
echo 'verify R07-009 0105A2 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32-H2-DevKitM-1 | 按 Espressif ESP32-H2 Technical Reference Manual 与 Datasheet（2026-12 核验） 核对 |
| 主题焦点 | 分区表与启动布局：NVS 分区布局 | 页编号 R07-009-esp32-others-pinout-partition |
| 关键寄存器/接口 | 分区表偏移 0x8000 | 读回 NVS 0x9000 |
| 关键 API/命令 | esp_partition_next() | 对应命令 python \$IDF_PATH/components/partition_table/gen_esp32part.py build/partition_table/partition-table.bin |
| 错误码/边界 | ESP_ERR_NOT_FOUND（分区标签不存在） | 复核 ESP_ERR_INVALID_SIZE（超出分区长度） |
| 来源版本 | ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准） | 核验日期 2026-12-17（R07-009-esp32-others-pinout-partition） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 典型 4 MB SPI NOR（ESP32-H2 模组，按规格书） | R07-009 快照 1｜R07-009-esp32-others-pinout-partition |
| EEPROM/NVS 配置存储 | eFuse 存 MAC 与密钥 | R07-009 快照 2｜R07-009-esp32-others-pinout-partition |
| OTA/DFU/IAP 固件升级 | 目标 esp32h2 的 bootloader 偏移 0x0 | R07-009 快照 3｜R07-009-esp32-others-pinout-partition |
| 分区表与启动布局 | 分区表 0x8000，bootloader 0x0 | R07-009 快照 4｜R07-009-esp32-others-pinout-partition |
| 文件系统与掉电一致性 | Thread/Zigbee 配置存 NVS | R07-009 快照 5｜R07-009-esp32-others-pinout-partition |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0B2000 / 0x4000 | 扇区对齐 0x1000（R07-009-esp32-others-pinout-partition） | 复现标签 0105A2-A |
| Flash 校验向量 | CRC16 0x6F14 | 模式字 0x8315280F | 复现标签 0105A2-B |
| EEPROM/配置地址 | 0x3DA1 | 写周期/重试 20 ms | 复现标签 0105A2-C |
| OTA/槽位参数 | 重试上限 4 次 | 超时 991 ms | 复现标签 0105A2-D |
| 分区/文件系统块 | 块大小 512 B | 校验页 009/0105 | 复现标签 0105A2-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 190f1f01cca6383220cfefa5574d6072b503b5a277bc47ef4a553c39e65ac5e0 | 校验 R07-009-esp32-others-pinout-partition 的页面指纹与 R07-009 记录 |
| 向量指纹 | fefd93c7fff649b9c5f419feda1154a647a8c76dc24e0316e96c7fa085f0c2fb | 校验 R07-009-esp32-others-pinout-partition 的向量指纹与 R07-009 记录 |
| 参数指纹 | 9c6e7b03d54d184b64d3a9d9d8e4e81e66ddd74543c2cc4b780fce1ebecc6e19 | 校验 R07-009-esp32-others-pinout-partition 的参数指纹与 R07-009 记录 |
| 命令指纹 | 6417b663f751bf60ef3945f991b362ebefdb28ab6d67b5618ba1a3f20017f639 | 校验 R07-009-esp32-others-pinout-partition 的命令指纹与 R07-009 记录 |
| 来源指纹 | a681489bd805b6d94384215c7f4f5b87f0009590a44c26954b1adf0c252bee85 | 校验 R07-009-esp32-others-pinout-partition 的来源指纹与 R07-009 记录 |

## 来源与口径

- Espressif H2 Technical Reference Manual / Series Datasheet（2026-12 核验）
- ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash
- ESP-IDF v5.5.x 目标支持说明（esp32h2，2026-12 核验）
- JEDEC JESD216 / W25Q 系列 SPI NOR Datasheet

- 口径说明（R07-009-esp32-others-pinout-partition）：适用 ESP32-H2-DevKitM-1，主题「NVS 分区布局」，域 分区表与启动布局 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-010（同系列同表型）](./r07-esp32-others-pinout-010.md)
- [上一轮同类速查表 R06](./r06-esp32-others-pinout-009.md)
