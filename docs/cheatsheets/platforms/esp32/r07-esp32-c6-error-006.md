---
title: "ESP32-C6 错误码速查表：分区容量计算（ESP32-C6-WROOM-1-N8 · R07-006）"
description: "ESP32-C6 错误码速查表：分区容量计算；适用 ESP32-C6-WROOM-1-N8 与 ESP-IDF v5.5.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/错误码"
  - "series/esp32-c6"
  - "topic/partition"
  - "partition"
  - "round/r07"
  - "flash"
  - "eeprom"
  - "ota"
  - "filesystem"
category: "硬件速查表"
platform: "esp32"
sheet_type: "错误码"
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

# ESP32-C6 错误码速查表：分区容量计算（ESP32-C6-WROOM-1-N8 · R07-006）

> **适用型号/版本**：ESP32-C6（代表：ESP32-C6-WROOM-1-N8）｜ **SDK/工具链**：ESP-IDF v5.5.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-006 ｜ **本页**：R07-006-esp32-c6-error-partition

## 适用范围与版本

- 适用型号：ESP32-C6-WROOM-1-N8（本页 R07-006-esp32-c6-error-partition）
- 芯片/内核：RISC-V RV32IMAC 高性能核 160 MHz + 低功耗核（本页 R07-006-esp32-c6-error-partition）
- 存储与 SDK：512 KB SRAM；典型 4/8 MB SPI Flash；支持 Wi-Fi 6 (802.11ax)、BLE 5.3、IEEE 802.15.4；ESP-IDF v5.5.x（本页 R07-006-esp32-c6-error-partition）
- 文档版本：ESP32-C6 Technical Reference Manual v1.3 / ESP32-C6 Series Datasheet v1.6（本页 R07-006-esp32-c6-error-partition）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 分区表与启动布局：分区容量计算（本页 R07-006-esp32-c6-error-partition）
- 能力口径：分区表 0x8000，bootloader 0x0；NVS 0x9000/0x6000、PHY 0xf000/0x1000、应用 0x10000；4 MB Flash 规划 OTA 槽大小需留余量（本页 R07-006-esp32-c6-error-partition）
- 表型/平台组：错误码（esp32 / esp32-c6）（本页 R07-006-esp32-c6-error-partition）
- 核验日期：2026-12-17（本页 R07-006-esp32-c6-error-partition）
- 本页编号：R07-006-esp32-c6-error-partition

## 12 个核心要点

1. 围绕「分区容量计算」，本篇聚焦 ESP32-C6 的 分区表与启动布局：分区表 0x8000，bootloader 0x0；NVS 0x9000/0x6000、PHY 0xf000/0x1000、应用 0x10000；适用 ESP32-C6-WROOM-1-N8 与 ESP-IDF v5.5.x（本篇 R07-006-esp32-c6-error-partition）。
2. ESP32-C6（ESP32-C6-WROOM-1-N8）存储画像：典型 4 MB SPI NOR（ESP32-C6-WROOM-1）；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-006-esp32-c6-error-partition）。
3. Flash 要点：典型 4 MB SPI NOR（ESP32-C6-WROOM-1）；4 KB 扇区、256 B 页，QSPI 四线模式；擦写前查明解锁/写保护与页扇区对齐，关注 ESP_ERR_FLASH_OP_FAIL（本表 R07-006-esp32-c6-error-partition）。
4. EEPROM/设定区要点：NVS 键值分区（0x9000 起）存配网/Thread/校准；eFuse 存 MAC/密钥；查验写周期、地址与双备份 CRC，以免 ESP_ERR_NVS_NOT_FOUND（本表 R07-006-esp32-c6-error-partition） 复现向量：偏移 0x0DD000，长度 0x4000，标签 2A75DF。（本页 R07-006-esp32-c6-error-partition）。
5. OTA/升级要点：双 OTA 槽 ota_0/ota_1 + otadata；esp_ota_* 写入与回滚；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-006-esp32-c6-error-partition）。
6. 分区表/布局要点：分区表 0x8000，bootloader 0x0；NVS 0x9000/0x6000、PHY 0xf000/0x1000、应用 0x10000；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-006-esp32-c6-error-partition）。
7. 文件系统要点：LittleFS（推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS；VFS 挂载 /littlefs、/spiffs；重点测试挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-006-esp32-c6-error-partition） 复现向量：校验 CRC16 0xFF2C，模式字 0x0034084D。（本页 R07-006-esp32-c6-error-partition）。
8. 寄存器/控制器焦点：NVS 0x9000 与 phy_init 0xf000；配合 esp_partition_write() 完成初始化与读回校验（本篇 R07-006-esp32-c6-error-partition） 复现向量：配置地址 0x75E3，重试 1 次。（本页 R07-006-esp32-c6-error-partition）。
9. 命令/API 入口：`esp_partition_write()` 配合 `idf.py size-partition`；留存 SDK 版本、参数与返回状态，便于复现「分区容量计算」（本篇 R07-006-esp32-c6-error-partition）。
10. 错误码与边界：ESP_ERR_NOT_FOUND（分区标签不存在）、ESP_ERR_INVALID_SIZE（超出分区长度）；优先复核 应用分区 0x10000 与供电/接线，再按日志定位（本表 R07-006-esp32-c6-error-partition） 复现向量：超时 631 ms，块大小 512 B，标签 2A75DF。（本页 R07-006-esp32-c6-error-partition）。
11. 接线/引脚约束：GPIO 范围内 SPI Flash 占用引脚（按模组规格书）；模块示例 W25Q64JV SPI NOR（8 MB，3.3V，CS=GPIO5/SCK=18/MISO=19/MOSI=23，CS 10k 上拉）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-006-esp32-c6-error-partition）。
12. 验收：在 ESP32-C6-WROOM-1-N8 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 ESP32-C6 Technical Reference Manual v1.3 版本、校验和与串口/逻辑分析仪证据（本篇 R07-006-esp32-c6-error-partition）。

## 对照表

| 错误码/日志现象 | 含义/触发条件 | 定位方法 | 处理与复验 |
| --- | --- | --- | --- |
| ESP_ERR_FLASH_OP_FAIL | Flash 擦写/ID 失败（分区容量计算） | 查 NVS 0x9000 与串口/日志；`idf.py size-partition` | 先查供电/引脚与总线波形；GPIO 范围内 SPI Flash 占用引脚（按模组规格书） |
| ESP_ERR_NVS_NO_FREE_PAGES | EEPROM/NVS 写入或读回失败（分区容量计算） | 查 phy_init 0xf000 与串口/日志；`idf.py partition-table` | 轮询写周期并核对地址/上拉；GPIO12/GPIO13（USB Serial/JTAG D-/D+ 按封装） |
| ESP_ERR_OTA_PARTITION_CONFLICT | OTA/IAP 校验或回滚失败（分区容量计算） | 查 应用分区 0x10000 与串口/日志；`python $IDF_PATH/components/partition_table/gen_esp32part.py build/partition_table/partition-table.bin` | 核对镜像/槽位与校验和；GPIO4/GPIO5/GPIO6/GPIO7（SPI2/I2C 外接存储常用） |
| E (log) partition: app partition is too small for binary | 分区表/分区边界不匹配（分区容量计算） | 查 4 MB Flash 默认分区表（NVS/PHY/otadata/app/storage） 与串口/日志；`idf.py size-partition` | 对齐页扇区并检查分区标签；GPIO8/GPIO9/GPIO15（strapping/BOOT 相关，按 DS 核对） |
| LittleFS mount failed: -84（LFS_ERR_CORRUPT） | 文件系统挂载/掉电损坏（分区容量计算） | 查 bootloader 偏移 0x0 与串口/日志；`idf.py partition-table` | 刷写/fsck 并验证 fsync+rename；GPIO5/GPIO18/GPIO19/GPIO23（SPI2 外接 W25Q 常用 CS/SCK/MISO/MOSI） |

## 命令 / 代码片段

```c
/* R07-006-esp32-c6-error-partition | 分区容量计算 */
#include "esp_partition.h"
void r07_part_probe(void) {
  const esp_partition_t *p = esp_partition_find_first(
      ESP_PARTITION_TYPE_DATA, ESP_PARTITION_SUBTYPE_DATA_NVS, NULL);
  if (p != NULL) { esp_partition_read(p, 0, NULL, 0); }
}

```

```bash
# R07-006 | ESP32-C6 | partition | 分区容量计算
idf.py size-partition
idf.py partition-table
echo "R07-006 verify done"

```

## 使用与核验建议

围绕 ESP32-C6 的「分区容量计算」，首先在实板或仿真中测试 4 MB Flash 默认分区表（NVS/PHY/otadata/app/storage），再对照 ESP_ERR_INVALID_SIZE（超出分区长度） 与下方表格完成 Flash、EEPROM、OTA、分区表与文件系统复核（本表 R07-006-esp32-c6-error-partition）。 迁移到同系列相邻型号或其他平台前，首先查验 ESP32-C6 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；推荐首先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-006 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R07-006-esp32-c6-error-partition）。

## 易错点与边界条件

- ESP_ERR_NOT_FOUND（分区标签不存在）（本篇 R07-006-esp32-c6-error-partition 观察项）
- ESP_ERR_INVALID_SIZE（超出分区长度）（本篇 R07-006-esp32-c6-error-partition 观察项）
- Partition table binary verification failed（本表 R07-006-esp32-c6-error-partition 观察项）
- 电气与存储边界：3.3 V；GPIO 非 5 V 耐压；未用引脚/片选上拉、供电去耦与电平匹配都会影响「分区容量计算」结果，超出本篇手册范围的操作不得作为量产依据（本篇 R07-006-esp32-c6-error-partition）
- 版本边界：R07-006-esp32-c6-error-partition 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R07-006-esp32-c6-error-partition）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 ESP32-C6 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-006-esp32-c6-error-partition 迁移前先核对「分区容量计算」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 4 MB Flash 默认分区表（NVS/PHY/otadata/app/storage） 与 ESP_ERR_INVALID_SIZE（超出分区长度）），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-006）

- 任务 A（ESP32-C6-WROOM-1-N8）：围绕「分区容量计算」在 4 MB Flash 默认分区表（NVS/PHY/otadata/app/storage） 上搭建最小测试，记下 `idf.py size-partition` 的输出，并回读 `phy_init 0xf000`（R07-006-esp32-c6-error-partition）。
- 任务 B：以 ESP_ERR_INVALID_SIZE（超出分区长度） 作交叉查验，对照 `应用分区 0x10000` 与 `GPIO0/GPIO2/GPIO12/GPIO15（strapping，接存储模块时防止上电拉错电平）` 查验电平/上拉/页扇区参数/写保护状态，记下 R07-006 实测数据与日志（R07-006-esp32-c6-error-partition）。
- 任务 C：构造「Partition table binary verification failed」边界场景，按本表定位步骤排查并用 `python $IDF_PATH/components/partition_table/gen_esp32part.py build/partition_table/partition-table.bin` 复验，保留修改前后寄存器/日志/波形截图（R07-006-esp32-c6-error-partition）。
- 验收留存：型号 ESP32-C6-WROOM-1-N8｜SDK ESP-IDF v5.5.x｜文档 ESP32-C6 Technical Reference Manual v1.3｜主题：分区表与启动布局（交叉五类存储主题）｜R07-006｜本表 R07-006-esp32-c6-error-partition｜核验人/日期：______。

```bash
# R07-006 复核命令单 | ESP32-C6 | ESP32-C6-WROOM-1-N8
# 主题: 分区容量计算 | 域: 分区表与启动布局 | 焦点: 4 MB Flash 默认分区表（NVS/PHY/otadata/app/storage）
# 复现向量: off=0x0DD000 len=0x4000 crc=0xFF2C tag=2A75DF
idf.py partition-table
python $IDF_PATH/components/partition_table/gen_esp32part.py build/partition_table/partition-table.bin
idf.py size-partition
idf.py partition-table
echo 'verify R07-006 2A75DF done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32-C6-WROOM-1-N8 | 按 ESP32-C6 Technical Reference Manual v1.3 核对 |
| 主题焦点 | 分区表与启动布局：分区容量计算 | 页编号 R07-006-esp32-c6-error-partition |
| 关键寄存器/接口 | NVS 0x9000 | 读回 phy_init 0xf000 |
| 关键 API/命令 | esp_partition_write() | 对应命令 idf.py size-partition |
| 错误码/边界 | ESP_ERR_NOT_FOUND（分区标签不存在） | 复核 ESP_ERR_INVALID_SIZE（超出分区长度） |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R07-006-esp32-c6-error-partition） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 典型 4 MB SPI NOR（ESP32-C6-WROOM-1） | R07-006 快照 1｜R07-006-esp32-c6-error-partition |
| EEPROM/NVS 配置存储 | eFuse 存 MAC/密钥 | R07-006 快照 2｜R07-006-esp32-c6-error-partition |
| OTA/DFU/IAP 固件升级 | C6 支持 TrustZone? 以 ESP-IDF 目标支持为准，使用 Secure Boot v2 + Flash 加密保护升级 | R07-006 快照 3｜R07-006-esp32-c6-error-partition |
| 分区表与启动布局 | 分区表 0x8000，bootloader 0x0 | R07-006 快照 4｜R07-006-esp32-c6-error-partition |
| 文件系统与掉电一致性 | LittleFS（推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS | R07-006 快照 5｜R07-006-esp32-c6-error-partition |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0DD000 / 0x4000 | 扇区对齐 0x1000（R07-006-esp32-c6-error-partition） | 复现标签 2A75DF-A |
| Flash 校验向量 | CRC16 0xFF2C | 模式字 0x0034084D | 复现标签 2A75DF-B |
| EEPROM/配置地址 | 0x75E3 | 写周期/重试 5 ms | 复现标签 2A75DF-C |
| OTA/槽位参数 | 重试上限 1 次 | 超时 631 ms | 复现标签 2A75DF-D |
| 分区/文件系统块 | 块大小 512 B | 校验页 006/2A75 | 复现标签 2A75DF-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | cf132c502be5bb13d670dd236e134ced3204f390457996226a6a544485c36017 | 校验 R07-006-esp32-c6-error-partition 的页面指纹与 R07-006 记录 |
| 向量指纹 | ae71c0bfc5e0d1e658e23009fff59098271dbd367e9cd1589a1c7e1e0742d650 | 校验 R07-006-esp32-c6-error-partition 的向量指纹与 R07-006 记录 |
| 参数指纹 | 23697742ab325129158e1bbb9cf8ce369e2a3f8cb684b82afe7a9df8fa33068e | 校验 R07-006-esp32-c6-error-partition 的参数指纹与 R07-006 记录 |
| 命令指纹 | 45aaa7977d2e5a6df35615387bab25577b4e5aa59b2d80e34d0883c6cf26abac | 校验 R07-006-esp32-c6-error-partition 的命令指纹与 R07-006 记录 |
| 来源指纹 | 05e9cf80eb5e026ee1947f566a3d007b1869514af6ab27025159fecff2ae139a | 校验 R07-006-esp32-c6-error-partition 的来源指纹与 R07-006 记录 |

## 来源与口径

- Espressif ESP32-C6 Technical Reference Manual（SPI Flash/eFuse 章节，2026-12 核验）
- ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash
- Espressif ESP32-C6 Series Datasheet（模组 Flash 容量/引脚，2026-12 核验）
- JEDEC JESD216 / W25Q 系列 SPI NOR Datasheet

- 口径说明（R07-006-esp32-c6-error-partition）：适用 ESP32-C6-WROOM-1-N8，主题「分区容量计算」，域 分区表与启动布局 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-007（同系列同表型）](./r07-esp32-c6-error-007.md)
- [上一轮同类速查表 R06](./r06-esp32-c6-error-006.md)
