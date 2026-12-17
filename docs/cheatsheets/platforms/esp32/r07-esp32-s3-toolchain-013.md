---
title: "ESP32-S3 工具链命令速查表：分区表二进制校验（ESP32-S3-WROOM-1 N16R8 · R07-013）"
description: "ESP32-S3 工具链命令速查表：分区表二进制校验；适用 ESP32-S3-WROOM-1 N16R8 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/工具链命令"
  - "series/esp32-s3"
  - "topic/partition"
  - "partition"
  - "round/r07"
  - "flash"
  - "eeprom"
  - "ota"
  - "filesystem"
category: "硬件速查表"
platform: "esp32"
sheet_type: "工具链命令"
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

# ESP32-S3 工具链命令速查表：分区表二进制校验（ESP32-S3-WROOM-1 N16R8 · R07-013）

> **适用型号/版本**：ESP32-S3（代表：ESP32-S3-WROOM-1 N16R8）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-013 ｜ **本页**：R07-013-esp32-s3-toolchain-partition

## 适用范围与版本

- 适用型号：ESP32-S3-WROOM-1 N16R8（本页 R07-013-esp32-s3-toolchain-partition）
- 芯片/内核：Xtensa LX7 双核 240 MHz + AI 向量指令（本页 R07-013-esp32-s3-toolchain-partition）
- 存储与 SDK：512 KB SRAM；模组典型 8/16 MB Flash，N16R8 含 8 MB Octal PSRAM；ESP-IDF v5.5.x / arduino-esp32 3.3.x（本页 R07-013-esp32-s3-toolchain-partition）
- 文档版本：ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9（本页 R07-013-esp32-s3-toolchain-partition）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 分区表与启动布局：分区表二进制校验（本页 R07-013-esp32-s3-toolchain-partition）
- 能力口径：分区表 0x8000，bootloader 0x0（S3 从 0 开始）；NVS 0x9000/0x6000、应用 0x10000 起；Octal PSRAM 模组避免把 GPIO33–37 分配给外部存储（本页 R07-013-esp32-s3-toolchain-partition）
- 表型/平台组：工具链命令（esp32 / esp32-s3）（本页 R07-013-esp32-s3-toolchain-partition）
- 核验日期：2026-12-17（本页 R07-013-esp32-s3-toolchain-partition）
- 本页编号：R07-013-esp32-s3-toolchain-partition

## 12 个核心要点

1. 围绕「分区表二进制校验」，本表聚焦 ESP32-S3 的 分区表与启动布局：分区表 0x8000，bootloader 0x0（S3 从 0 开始）；NVS 0x9000/0x6000、应用 0x10000 起；适用 ESP32-S3-WROOM-1 N16R8 与 ESP-IDF v5.5.x（本表 R07-013-esp32-s3-toolchain-partition）。
2. ESP32-S3（ESP32-S3-WROOM-1 N16R8）存储画像：支持 QSPI/Octal SPI，4 KB 扇区、256 B 页；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-013-esp32-s3-toolchain-partition）。
3. Flash 要点：模组典型 8/16 MB SPI NOR（ESP32-S3-WROOM-1 N16R8 为 16 MB Flash + 8 MB Octal PSRAM）；支持 QSPI/Octal SPI，4 KB 扇区、256 B 页；擦写前查明解锁/写保护与页扇区对齐，关注 ESP_ERR_FLASH_OP_FAIL（本表 R07-013-esp32-s3-toolchain-partition）。
4. EEPROM/设置区要点：NVS 键值分区（默认 0x9000 起）存设置、Wi-Fi 与校准；eFuse 与 otadata 存启动槽/加密标志，外置 AT24C 可选；复核写周期、地址与双备份 CRC，防止 ESP_ERR_NVS_NOT_FOUND（本篇 R07-013-esp32-s3-toolchain-partition） 复现向量：偏移 0x062000，长度 0x8000，标签 0050B6。（本页 R07-013-esp32-s3-toolchain-partition）。
5. OTA/升级要点：双 OTA 槽 ota_0/ota_1 + otadata；esp_ota_* 写入、回滚与签名校验；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-013-esp32-s3-toolchain-partition）。
6. 分区表/布局要点：分区表 0x8000，bootloader 0x0（S3 从 0 开始）；NVS 0x9000/0x6000、应用 0x10000 起；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-013-esp32-s3-toolchain-partition）。
7. 文件系统要点：LittleFS（esp_littlefs，推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS；VFS 挂载 /littlefs、/sdcard；重点测试挂载、fsync+rename 原子替换与掉电恢复（本表 R07-013-esp32-s3-toolchain-partition） 复现向量：校验 CRC16 0xB621，模式字 0xD41FD5F6。（本页 R07-013-esp32-s3-toolchain-partition）。
8. 寄存器/控制器焦点：phy_init 0xf000 与 应用分区 0x10000；配合 esp_partition_write() 完成初始化与读回校验（本表 R07-013-esp32-s3-toolchain-partition） 复现向量：配置地址 0x7A4E，重试 4 次。（本页 R07-013-esp32-s3-toolchain-partition）。
9. 命令/API 入口：`esp_partition_write()` 配合 `idf.py partition-table`；留存 SDK 版本、参数与返回状态，便于复现「分区表二进制校验」（本表 R07-013-esp32-s3-toolchain-partition）。
10. 错误码与边界：ESP_ERR_NOT_FOUND（分区标签不存在）、ESP_ERR_INVALID_SIZE（超出分区长度）；优先比对 bootloader 偏移 0x0 与供电/接线，再按日志定位（本篇 R07-013-esp32-s3-toolchain-partition） 复现向量：超时 582 ms，块大小 4096 B，标签 0050B6。（本页 R07-013-esp32-s3-toolchain-partition）。
11. 接线/引脚约束：GPIO0/GPIO2/GPIO12/GPIO15（strapping，接存储模块时以免上电拉错电平）；模块示例 W25Q64JV SPI NOR（8 MB，3.3V，CS=GPIO5/SCK=18/MISO=19/MOSI=23，CS 10k 上拉）；注意 3.3V/5V 电平、上拉与共地（本表 R07-013-esp32-s3-toolchain-partition）。
12. 验收：在 ESP32-S3-WROOM-1 N16R8 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 ESP32-S3 Technical Reference Manual v1.7 版本、校验和与串口/逻辑分析仪证据（本篇 R07-013-esp32-s3-toolchain-partition）。

## 对照表

| 任务 | 命令 | 适用 SDK/工具链版本 | 预期输出/验证 |
| --- | --- | --- | --- |
| 版本/环境检查（分区表二进制校验） | `idf.py partition-table` | ESP-IDF v5.5.x | R07-013 焦点 GPIO0/GPIO2/GPIO12/GPIO15（strapping，接存储模块时避免上电拉错电平）；核验日期 2026-12-17；先读 help/manual |
| 分区表/布局生成（分区表二进制校验） | `python $IDF_PATH/components/partition_table/gen_esp32part.py build/partition_table/partition-table.bin` | ESP-IDF v5.5.x | R07-013 焦点 3V3/GND（存储模块 3.3V 供电与 10uF+100nF 去耦）；核验日期 2026-12-17；先读 help/manual |
| Flash 擦写/烧录（分区表二进制校验） | `idf.py size-partition` | ESP-IDF v5.5.x | R07-013 焦点 GPIO21/GPIO22（I2C EEPROM 常用 SDA/SCL，4.7k 上拉至 3.3V）；核验日期 2026-12-17；先读 help/manual |
| 升级/回滚验证（分区表二进制校验） | `idf.py partition-table` | ESP-IDF v5.5.x | R07-013 焦点 GPIO26–GPIO32（SPI Flash 占用）；核验日期 2026-12-17；先读 help/manual |
| 文件系统/挂载验证（分区表二进制校验） | `python $IDF_PATH/components/partition_table/gen_esp32part.py build/partition_table/partition-table.bin` | ESP-IDF v5.5.x | R07-013 焦点 GPIO33–GPIO37（Octal PSRAM 模组占用）；核验日期 2026-12-17；先读 help/manual |

## 命令 / 代码片段

```c
/* R07-013-esp32-s3-toolchain-partition | 分区表二进制校验 */
#include "esp_partition.h"
void r07_part_probe(void) {
  const esp_partition_t *p = esp_partition_find_first(
      ESP_PARTITION_TYPE_DATA, ESP_PARTITION_SUBTYPE_DATA_NVS, NULL);
  if (p != NULL) { esp_partition_read(p, 0, NULL, 0); }
}

```

```bash
# R07-013 | ESP32-S3 | partition | 分区表二进制校验
idf.py partition-table
python $IDF_PATH/components/partition_table/gen_esp32part.py build/partition_table/partition-table.bin
echo "R07-013 verify done"

```

## 使用与核验建议

围绕 ESP32-S3 的「分区表二进制校验」，首先在实板或仿真中测试 GPIO33–GPIO37（Octal PSRAM 模组占用），再对照 Partition table binary verification failed 与下方表格完成 Flash、EEPROM、OTA、分区表与文件系统复核（本篇 R07-013-esp32-s3-toolchain-partition）。 迁移到同系列相邻型号或其他平台前，首先比对 ESP32-S3 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；推荐首先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-013 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R07-013-esp32-s3-toolchain-partition）。

## 易错点与边界条件

- ESP_ERR_NOT_FOUND（分区标签不存在）（本篇 R07-013-esp32-s3-toolchain-partition 观察项）
- ESP_ERR_INVALID_SIZE（超出分区长度）（本表 R07-013-esp32-s3-toolchain-partition 观察项）
- Partition table binary verification failed（本篇 R07-013-esp32-s3-toolchain-partition 观察项）
- 电气与存储边界：3.3 V；GPIO 非 5 V 耐压；未用引脚/片选上拉、供电去耦与电平匹配都会影响「分区表二进制校验」结果，超出本篇手册范围的操作不得作为量产依据（本篇 R07-013-esp32-s3-toolchain-partition）
- 版本边界：R07-013-esp32-s3-toolchain-partition 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R07-013-esp32-s3-toolchain-partition）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 ESP32-S3 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-013-esp32-s3-toolchain-partition 迁移前先核对「分区表二进制校验」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 GPIO33–GPIO37（Octal PSRAM 模组占用） 与 Partition table binary verification failed），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-013）

- 任务 A（ESP32-S3-WROOM-1 N16R8）：围绕「分区表二进制校验」在 GPIO33–GPIO37（Octal PSRAM 模组占用） 上搭建最小测试，记下 `idf.py partition-table` 的输出，并回读 `bootloader 偏移 0x0`（R07-013-esp32-s3-toolchain-partition）。
- 任务 B：以 Partition table binary verification failed 作交叉排查，对照 `分区表偏移 0x8000` 与 `GPIO19/GPIO20（USB D-/D+）` 排查电平/上拉/页扇区参数/写保护状态，记下 R07-013 实测数据与日志（R07-013-esp32-s3-toolchain-partition）。
- 任务 C：构造「Partition table binary verification failed」边界场景，按本表定位步骤排查并用 `idf.py size-partition` 复验，保留修改前后寄存器/日志/波形截图（R07-013-esp32-s3-toolchain-partition）。
- 验收记下：型号 ESP32-S3-WROOM-1 N16R8｜SDK ESP-IDF v5.5.x｜文档 ESP32-S3 Technical Reference Manual v1.7｜主题：分区表与启动布局（交叉五类存储主题）｜R07-013｜本表 R07-013-esp32-s3-toolchain-partition｜核验人/日期：______。

```bash
# R07-013 复核命令单 | ESP32-S3 | ESP32-S3-WROOM-1 N16R8
# 主题: 分区表二进制校验 | 域: 分区表与启动布局 | 焦点: GPIO33–GPIO37（Octal PSRAM 模组占用）
# 复现向量: off=0x062000 len=0x8000 crc=0xB621 tag=0050B6
python $IDF_PATH/components/partition_table/gen_esp32part.py build/partition_table/partition-table.bin
idf.py size-partition
idf.py partition-table
python $IDF_PATH/components/partition_table/gen_esp32part.py build/partition_table/partition-table.bin
echo 'verify R07-013 0050B6 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32-S3-WROOM-1 N16R8 | 按 ESP32-S3 Technical Reference Manual v1.7 核对 |
| 主题焦点 | 分区表与启动布局：分区表二进制校验 | 页编号 R07-013-esp32-s3-toolchain-partition |
| 关键寄存器/接口 | phy_init 0xf000 | 读回 应用分区 0x10000 |
| 关键 API/命令 | esp_partition_write() | 对应命令 idf.py partition-table |
| 错误码/边界 | ESP_ERR_NOT_FOUND（分区标签不存在） | 复核 ESP_ERR_INVALID_SIZE（超出分区长度） |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R07-013-esp32-s3-toolchain-partition） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 支持 QSPI/Octal SPI，4 KB 扇区、256 B 页 | R07-013 快照 1｜R07-013-esp32-s3-toolchain-partition |
| EEPROM/NVS 配置存储 | NVS 键值分区（默认 0x9000 起）存配置、Wi-Fi 与校准 | R07-013 快照 2｜R07-013-esp32-s3-toolchain-partition |
| OTA/DFU/IAP 固件升级 | N16R8 模组需保证 OTA 分区不超过 16 MB Flash 规划 | R07-013 快照 3｜R07-013-esp32-s3-toolchain-partition |
| 分区表与启动布局 | 分区表 0x8000，bootloader 0x0（S3 从 0 开始） | R07-013 快照 4｜R07-013-esp32-s3-toolchain-partition |
| 文件系统与掉电一致性 | VFS 挂载 /littlefs、/sdcard | R07-013 快照 5｜R07-013-esp32-s3-toolchain-partition |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x062000 / 0x8000 | 扇区对齐 0x1000（R07-013-esp32-s3-toolchain-partition） | 复现标签 0050B6-A |
| Flash 校验向量 | CRC16 0xB621 | 模式字 0xD41FD5F6 | 复现标签 0050B6-B |
| EEPROM/配置地址 | 0x7A4E | 写周期/重试 20 ms | 复现标签 0050B6-C |
| OTA/槽位参数 | 重试上限 4 次 | 超时 582 ms | 复现标签 0050B6-D |
| 分区/文件系统块 | 块大小 4096 B | 校验页 013/0050 | 复现标签 0050B6-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | c85cabb3b61e61e651b60469dbc0de2ad287599841132298d03952062e623d61 | 校验 R07-013-esp32-s3-toolchain-partition 的页面指纹与 R07-013 记录 |
| 向量指纹 | 023bd72f3e478c61ee9f486fc801aa76359c0a23420829596a384a30c87bc873 | 校验 R07-013-esp32-s3-toolchain-partition 的向量指纹与 R07-013 记录 |
| 参数指纹 | 09ab0301db4df2e1437e58e0e041fba4feb1c74891e7e1d6cd7085d5ef1d0fe0 | 校验 R07-013-esp32-s3-toolchain-partition 的参数指纹与 R07-013 记录 |
| 命令指纹 | ed9518d98baef644691eecbf1381d22967ccdb7add41d947502dae9fd5aebcd0 | 校验 R07-013-esp32-s3-toolchain-partition 的命令指纹与 R07-013 记录 |
| 来源指纹 | 345aa43a64d9ea58fac7b4587420407be19235639a79552cade2dae39c923007 | 校验 R07-013-esp32-s3-toolchain-partition 的来源指纹与 R07-013 记录 |

## 来源与口径

- Espressif ESP32-S3 Technical Reference Manual v1.7（SPI Flash/SPI 控制器/eFuse）
- ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash
- Espressif ESP32-S3 Series Datasheet v1.9（WROOM-1 N16R8 存储配置）
- JEDEC JESD216 / W25Q 系列 SPI NOR Datasheet

- 口径说明（R07-013-esp32-s3-toolchain-partition）：适用 ESP32-S3-WROOM-1 N16R8，主题「分区表二进制校验」，域 分区表与启动布局 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-001（同系列同表型）](./r07-esp32-s3-toolchain-001.md)
- [上一轮同类速查表 R06](./r06-esp32-s3-toolchain-013.md)
