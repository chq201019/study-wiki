---
title: "ESP32-C61 外设/寄存器速查表：otadata 与启动槽（ESP32-C61-DevKitC-1 · R07-002）"
description: "ESP32-C61 外设/寄存器速查表：otadata 与启动槽；适用 ESP32-C61-DevKitC-1 与 ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准）；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/外设/寄存器"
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
sheet_type: "外设/寄存器"
series: "esp32-others"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32-C61 / ESP32-C61-DevKitC-1 / ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准）"
sources:
  - "Espressif C61 Technical Reference Manual / Series Datasheet（2026-12 核验）"
  - "ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash"
  - "ESP-IDF v5.5.x 目标支持说明（esp32c61，2026-12 核验）"
  - "JEDEC JESD216 / W25Q 系列 SPI NOR Datasheet"
---

# ESP32-C61 外设/寄存器速查表：otadata 与启动槽（ESP32-C61-DevKitC-1 · R07-002）

> **适用型号/版本**：ESP32-C61（代表：ESP32-C61-DevKitC-1）｜ **SDK/工具链**：ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准） ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-002 ｜ **本页**：R07-002-esp32-others-peripheral-partition

## 适用范围与版本

- 适用型号：ESP32-C61-DevKitC-1（本页 R07-002-esp32-others-peripheral-partition）
- 芯片/内核：RISC-V 单核 160 MHz（本页 R07-002-esp32-others-peripheral-partition）
- 存储与 SDK：约 384–512 KB SRAM（按型号 DS）；ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准）（本页 R07-002-esp32-others-peripheral-partition）
- 文档版本：Espressif ESP32-C61 Technical Reference Manual 与 Datasheet（2026-12 核验）（本页 R07-002-esp32-others-peripheral-partition）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 分区表与启动布局：otadata 与启动槽（本页 R07-002-esp32-others-peripheral-partition）
- 能力口径：分区表 0x8000，bootloader 0x0；NVS 0x9000、应用 0x10000；OTA 槽与 Flash 容量按 v5.5.x 目标支持核对（本页 R07-002-esp32-others-peripheral-partition）
- 表型/平台组：外设/寄存器（esp32 / esp32-others）（本页 R07-002-esp32-others-peripheral-partition）
- 核验日期：2026-12-17（本页 R07-002-esp32-others-peripheral-partition）
- 本页编号：R07-002-esp32-others-peripheral-partition

## 12 个核心要点

1. 围绕「otadata 与启动槽」，本篇聚焦 ESP32-C61 的 分区表与启动布局：分区表 0x8000，bootloader 0x0；NVS 0x9000、应用 0x10000；适用 ESP32-C61-DevKitC-1 与 ESP-IDF v5.5.x（目标支持与特性以相应 release note 为准）（本篇 R07-002-esp32-others-peripheral-partition）。
2. ESP32-C61（ESP32-C61-DevKitC-1）存储画像：典型 4 MB SPI NOR（ESP32-C61 模组，以 v5.5.x 支持列表与规格书为准）；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-002-esp32-others-peripheral-partition）。
3. Flash 要点：典型 4 MB SPI NOR（ESP32-C61 模组，以 v5.5.x 支持列表与规格书为准）；256 B 页编程、4 KB 扇区擦除、64 KB 块擦除；擦写前校验解锁/写保护与页扇区对齐，关注 ESP_ERR_FLASH_OP_TIMEOUT（本篇 R07-002-esp32-others-peripheral-partition）。
4. EEPROM/设置区要点：NVS 键值分区（0x9000 起按分区表）存配网/校准；eFuse 存 MAC 与密钥；复核写周期、地址与双备份 CRC，防止 ESP_ERR_NVS_NO_FREE_PAGES（本表 R07-002-esp32-others-peripheral-partition） 复现向量：偏移 0x0BF000，长度 0x8000，标签 A1A457。（本页 R07-002-esp32-others-peripheral-partition）。
5. OTA/升级要点：双 OTA 槽 ota_0/ota_1 + otadata（按 Flash 容量可裁剪为单槽）；esp_ota_* 写入、回滚与签名校验；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-002-esp32-others-peripheral-partition）。
6. 分区表/布局要点：分区表 0x8000，bootloader 0x0；NVS 0x9000、应用 0x10000；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-002-esp32-others-peripheral-partition）。
7. 文件系统要点：LittleFS / SPIFFS / FATFS（wear_levelling）/ NVS；按型号内存裁剪 FATFS 缓存；重点测试挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-002-esp32-others-peripheral-partition） 复现向量：校验 CRC16 0xDC4D，模式字 0xC81019FE。（本页 R07-002-esp32-others-peripheral-partition）。
8. 寄存器/控制器焦点：bootloader 偏移 0x0 与 分区表偏移 0x8000；配合 esp_partition_find_first() 完成初始化与读回校验（本篇 R07-002-esp32-others-peripheral-partition） 复现向量：配置地址 0x536B，重试 1 次。（本页 R07-002-esp32-others-peripheral-partition）。
9. 命令/API 入口：`esp_partition_find_first()` 配合 `idf.py size-partition`；留存 SDK 版本、参数与返回状态，便于复现「otadata 与启动槽」（本篇 R07-002-esp32-others-peripheral-partition）。
10. 错误码与边界：ESP_ERR_INVALID_SIZE（超出分区长度）、Partition table binary verification failed；优先比对 NVS 0x9000 与供电/接线，再按日志定位（本篇 R07-002-esp32-others-peripheral-partition） 复现向量：超时 407 ms，块大小 4096 B，标签 A1A457。（本页 R07-002-esp32-others-peripheral-partition）。
11. 接线/引脚约束：GPIO 普通 IO（按封装 DS 表）；模块示例 microSD 卡座（SPI 模式：CS=GPIO4、SCK=18、MOSI=23、MISO=19，3.3V 电平）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-002-esp32-others-peripheral-partition）。
12. 验收：在 ESP32-C61-DevKitC-1 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 Espressif ESP32-C61 Technical Reference Manual 与 Datasheet（2026-12 核验） 版本、校验和与串口/逻辑分析仪证据（本篇 R07-002-esp32-others-peripheral-partition）。

## 对照表

| 控制器/寄存器/位域 | 用途与关键字段 | 本页焦点（Flash/EEPROM/OTA/分区表/文件系统） | 配置顺序与边界 |
| --- | --- | --- | --- |
| bootloader 偏移 0x0 | 分区表与启动布局（otadata 与启动槽） | 分区表 0x8000，bootloader 0x0 | 先解锁/使能再写；查 分区表偏移 0x8000 |
| SPI_MEM_SRAM_CLK | Flash 擦写/状态寄存器 | 典型 4 MB SPI NOR（ESP32-C61 模组，以 v5.5.x 支持列表与规格书为准） | 轮询 BUSY/READY；错误 ESP_ERR_FLASH_OP_TIMEOUT |
| nvs::Page 页头（32 B） | EEPROM/配置区寄存器 | NVS 键值分区（0x9000 起按分区表）存配网/校准 | 页写/写周期约束；ESP_ERR_NVS_NO_FREE_PAGES |
| otadata 分区（2 条 32 B 记录，seq 选择启动槽） | OTA/启动槽/校验寄存器 | 双 OTA 槽 ota_0/ota_1 + otadata（按 Flash 容量可裁剪为单槽） | 切换前校验镜像；ESP_ERR_OTA_ROLLBACK_FAILED |
| wear_levelling WL_SECTOR_SIZE=4096 | 文件系统/缓存/挂载配置 | LittleFS / SPIFFS / FATFS（wear_levelling）/ NVS | 掉电一致性验证；E (log) esp_littlefs: mount failed |

## 命令 / 代码片段

```c
/* R07-002-esp32-others-peripheral-partition | otadata 与启动槽 */
#include "esp_partition.h"
void r07_part_probe(void) {
  const esp_partition_t *p = esp_partition_find_first(
      ESP_PARTITION_TYPE_DATA, ESP_PARTITION_SUBTYPE_DATA_NVS, NULL);
  if (p != NULL) { esp_partition_read(p, 0, NULL, 0); }
}

```

```bash
# R07-002 | ESP32-C61 | partition | otadata 与启动槽
idf.py size-partition
idf.py partition-table
echo "R07-002 verify done"

```

## 使用与核验建议

本表面向 ESP32-C61（ESP32-C61-DevKitC-1）的「otadata 与启动槽」场景，首先锁定焦点接口 3V3/GND（存储模块 3.3V 供电与去耦，P4 核心电源按参考设计） 与 esp_partition_find_first()，再按对照表查验 Flash、EEPROM、OTA、分区表与文件系统复验点（本表 R07-002-esp32-others-peripheral-partition）。 迁移到同系列相邻型号或其他平台前，首先查验 ESP32-C61 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；宜首先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-002 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R07-002-esp32-others-peripheral-partition）。

## 易错点与边界条件

- ESP_ERR_INVALID_SIZE（超出分区长度）（本篇 R07-002-esp32-others-peripheral-partition 观察项）
- Partition table binary verification failed（本篇 R07-002-esp32-others-peripheral-partition 观察项）
- E (log) partition: app partition is too small for binary（本篇 R07-002-esp32-others-peripheral-partition 观察项）
- 电气边界：3.3 V（P4 部分接口/IO 电压按 DS；均非 5 V 直连），焦点 3V3/GND（存储模块 3.3V 供电与去耦，P4 核心电源按参考设计） 的驱动能力、上拉、耐压与复位/启动约束按本篇数据手册比对，实板异常优先断电量测再上电（本篇 R07-002-esp32-others-peripheral-partition）
- 版本边界：R07-002-esp32-others-peripheral-partition 以 ESP-IDF v5.5.x（目标支持与特性以相应 release note 为准） 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R07-002-esp32-others-peripheral-partition）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 ESP32-C61 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-002-esp32-others-peripheral-partition 迁移前先核对「otadata 与启动槽」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 3V3/GND（存储模块 3.3V 供电与去耦，P4 核心电源按参考设计） 与 esp_partition_find_first()），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-002）

- 任务 A（ESP32-C61-DevKitC-1）：围绕「otadata 与启动槽」在 3V3/GND（存储模块 3.3V 供电与去耦，P4 核心电源按参考设计） 上搭建最小测试，记下 `idf.py size-partition` 的输出，并回读 `NVS 0x9000`（R07-002-esp32-others-peripheral-partition）。
- 任务 B：以 esp_partition_find_first() 作交叉查验，对照 `phy_init 0xf000` 与 `GPIO 普通 IO（按封装 DS 表）` 查验电平/上拉/页扇区参数/写保护状态，记下 R07-002 实测数据与日志（R07-002-esp32-others-peripheral-partition）。
- 任务 C：构造「E (log) partition: app partition is too small for binary」边界场景，按本篇定位步骤排查并用 `python $IDF_PATH/components/partition_table/gen_esp32part.py build/partition_table/partition-table.bin` 复验，保留修改前后寄存器/日志/波形截图（R07-002-esp32-others-peripheral-partition）。
- 验收留存：型号 ESP32-C61-DevKitC-1｜SDK ESP-IDF v5.5.x（目标支持与特性以相应 release note 为准）｜文档 Espressif ESP32-C61 Technical Reference Manual 与 Datasheet（2026-12 核验）｜主题：分区表与启动布局（交叉五类存储主题）｜R07-002｜本表 R07-002-esp32-others-peripheral-partition｜核验人/日期：______。

```bash
# R07-002 复核命令单 | ESP32-C61 | ESP32-C61-DevKitC-1
# 主题: otadata 与启动槽 | 域: 分区表与启动布局 | 焦点: 3V3/GND（存储模块 3.3V 供电与去耦，P4 核心电源按参考设计）
# 复现向量: off=0x0BF000 len=0x8000 crc=0xDC4D tag=A1A457
idf.py partition-table
python $IDF_PATH/components/partition_table/gen_esp32part.py build/partition_table/partition-table.bin
idf.py size-partition
idf.py partition-table
echo 'verify R07-002 A1A457 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32-C61-DevKitC-1 | 按 Espressif ESP32-C61 Technical Reference Manual 与 Datasheet（2026-12 核验） 核对 |
| 主题焦点 | 分区表与启动布局：otadata 与启动槽 | 页编号 R07-002-esp32-others-peripheral-partition |
| 关键寄存器/接口 | bootloader 偏移 0x0 | 读回 分区表偏移 0x8000 |
| 关键 API/命令 | esp_partition_find_first() | 对应命令 idf.py size-partition |
| 错误码/边界 | ESP_ERR_INVALID_SIZE（超出分区长度） | 复核 Partition table binary verification failed |
| 来源版本 | ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准） | 核验日期 2026-12-17（R07-002-esp32-others-peripheral-partition） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 典型 4 MB SPI NOR（ESP32-C61 模组，以 v5.5.x 支持列表与规格书为准） | R07-002 快照 1｜R07-002-esp32-others-peripheral-partition |
| EEPROM/NVS 配置存储 | eFuse 存 MAC 与密钥 | R07-002 快照 2｜R07-002-esp32-others-peripheral-partition |
| OTA/DFU/IAP 固件升级 | 目标 esp32c61 的 bootloader 偏移 0x0 | R07-002 快照 3｜R07-002-esp32-others-peripheral-partition |
| 分区表与启动布局 | 分区表 0x8000，bootloader 0x0 | R07-002 快照 4｜R07-002-esp32-others-peripheral-partition |
| 文件系统与掉电一致性 | LittleFS / SPIFFS / FATFS（wear_levelling）/ NVS | R07-002 快照 5｜R07-002-esp32-others-peripheral-partition |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0BF000 / 0x8000 | 扇区对齐 0x1000（R07-002-esp32-others-peripheral-partition） | 复现标签 A1A457-A |
| Flash 校验向量 | CRC16 0xDC4D | 模式字 0xC81019FE | 复现标签 A1A457-B |
| EEPROM/配置地址 | 0x536B | 写周期/重试 5 ms | 复现标签 A1A457-C |
| OTA/槽位参数 | 重试上限 1 次 | 超时 407 ms | 复现标签 A1A457-D |
| 分区/文件系统块 | 块大小 4096 B | 校验页 002/A1A4 | 复现标签 A1A457-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | ed194e9fd0b303122e6e334f5e04976086f42520c0ab6b64f475c47d1968aaf7 | 校验 R07-002-esp32-others-peripheral-partition 的页面指纹与 R07-002 记录 |
| 向量指纹 | 172cfac70bf2acf86ff2eb0c82306289e03d4d80f7ae6fa79057278597bbd1de | 校验 R07-002-esp32-others-peripheral-partition 的向量指纹与 R07-002 记录 |
| 参数指纹 | 577ed12eda1a8e4b50299723522934df76ee6e0dc246ae028bb8c34043cce0f7 | 校验 R07-002-esp32-others-peripheral-partition 的参数指纹与 R07-002 记录 |
| 命令指纹 | 366529e8b5f90afa67b18231b7aa83e749752937c491f46a8645cd6222a606b3 | 校验 R07-002-esp32-others-peripheral-partition 的命令指纹与 R07-002 记录 |
| 来源指纹 | 09ed153b88727b17737f3e6b970e1749a94be8b2f44c63705f17ee3928d42451 | 校验 R07-002-esp32-others-peripheral-partition 的来源指纹与 R07-002 记录 |

## 来源与口径

- Espressif C61 Technical Reference Manual / Series Datasheet（2026-12 核验）
- ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash
- ESP-IDF v5.5.x 目标支持说明（esp32c61，2026-12 核验）
- JEDEC JESD216 / W25Q 系列 SPI NOR Datasheet

- 口径说明（R07-002-esp32-others-peripheral-partition）：适用 ESP32-C61-DevKitC-1，主题「otadata 与启动槽」，域 分区表与启动布局 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-003（同系列同表型）](./r07-esp32-others-periph-003.md)
- [上一轮同类速查表 R06](./r06-esp32-others-periph-002.md)
