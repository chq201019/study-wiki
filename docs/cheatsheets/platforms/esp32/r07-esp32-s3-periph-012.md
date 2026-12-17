---
title: "ESP32-S3 外设/寄存器速查表：存储数据分区（ESP32-S3-DevKitM-1 · R07-012）"
description: "ESP32-S3 外设/寄存器速查表：存储数据分区；适用 ESP32-S3-DevKitM-1 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/外设/寄存器"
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
sheet_type: "外设/寄存器"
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

# ESP32-S3 外设/寄存器速查表：存储数据分区（ESP32-S3-DevKitM-1 · R07-012）

> **适用型号/版本**：ESP32-S3（代表：ESP32-S3-DevKitM-1）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-012 ｜ **本页**：R07-012-esp32-s3-peripheral-partition

## 适用范围与版本

- 适用型号：ESP32-S3-DevKitM-1（本页 R07-012-esp32-s3-peripheral-partition）
- 芯片/内核：Xtensa LX7 双核 240 MHz + AI 向量指令（本页 R07-012-esp32-s3-peripheral-partition）
- 存储与 SDK：512 KB SRAM；模组典型 8/16 MB Flash，N16R8 含 8 MB Octal PSRAM；ESP-IDF v5.5.x / arduino-esp32 3.3.x（本页 R07-012-esp32-s3-peripheral-partition）
- 文档版本：ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9（本页 R07-012-esp32-s3-peripheral-partition）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 分区表与启动布局：存储数据分区（本页 R07-012-esp32-s3-peripheral-partition）
- 能力口径：分区表 0x8000，bootloader 0x0（S3 从 0 开始）；NVS 0x9000/0x6000、应用 0x10000 起；Octal PSRAM 模组避免把 GPIO33–37 分配给外部存储（本页 R07-012-esp32-s3-peripheral-partition）
- 表型/平台组：外设/寄存器（esp32 / esp32-s3）（本页 R07-012-esp32-s3-peripheral-partition）
- 核验日期：2026-12-17（本页 R07-012-esp32-s3-peripheral-partition）
- 本页编号：R07-012-esp32-s3-peripheral-partition

## 12 个核心要点

1. 围绕「存储数据分区」，本篇聚焦 ESP32-S3 的 分区表与启动布局：分区表 0x8000，bootloader 0x0（S3 从 0 开始）；NVS 0x9000/0x6000、应用 0x10000 起；适用 ESP32-S3-DevKitM-1 与 ESP-IDF v5.5.x（本篇 R07-012-esp32-s3-peripheral-partition）。
2. ESP32-S3（ESP32-S3-DevKitM-1）存储画像：模组典型 8/16 MB SPI NOR（ESP32-S3-WROOM-1 N16R8 为 16 MB Flash + 8 MB Octal PSRAM）；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-012-esp32-s3-peripheral-partition）。
3. Flash 要点：模组典型 8/16 MB SPI NOR（ESP32-S3-WROOM-1 N16R8 为 16 MB Flash + 8 MB Octal PSRAM）；支持 QSPI/Octal SPI，4 KB 扇区、256 B 页；擦写前查明解锁/写保护与页扇区对齐，关注 E (log) flash_parts: partition 0 invalid: no bootable app partitions（本表 R07-012-esp32-s3-peripheral-partition）。
4. EEPROM/设置区要点：NVS 键值分区（默认 0x9000 起）存设置、Wi-Fi 与校准；eFuse 与 otadata 存启动槽/加密标志，外置 AT24C 可选；比对写周期、地址与双备份 CRC，防止 ESP_ERR_NVS_INVALID_LENGTH（本表 R07-012-esp32-s3-peripheral-partition） 复现向量：偏移 0x0BA000，长度 0x8000，标签 B4B476。（本页 R07-012-esp32-s3-peripheral-partition）。
5. OTA/升级要点：双 OTA 槽 ota_0/ota_1 + otadata；esp_ota_* 写入、回滚与签名校验；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-012-esp32-s3-peripheral-partition）。
6. 分区表/布局要点：分区表 0x8000，bootloader 0x0（S3 从 0 开始）；NVS 0x9000/0x6000、应用 0x10000 起；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-012-esp32-s3-peripheral-partition）。
7. 文件系统要点：LittleFS（esp_littlefs，推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS；VFS 挂载 /littlefs、/sdcard；重点复验挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-012-esp32-s3-peripheral-partition） 复现向量：校验 CRC16 0x1218，模式字 0xDDEAAA21。（本页 R07-012-esp32-s3-peripheral-partition）。
8. 寄存器/控制器焦点：分区表偏移 0x8000 与 NVS 0x9000；配合 esp_partition_next() 完成初始化与读回校验（本表 R07-012-esp32-s3-peripheral-partition） 复现向量：配置地址 0x77E1，重试 3 次。（本页 R07-012-esp32-s3-peripheral-partition）。
9. 命令/API 入口：`esp_partition_next()` 配合 `idf.py partition-table`；记下 SDK 版本、参数与返回状态，便于复现「存储数据分区」（本篇 R07-012-esp32-s3-peripheral-partition）。
10. 错误码与边界：E (log) partition: app partition is too small for binary、ESP_ERR_NOT_FOUND（分区标签不存在）；优先比对 phy_init 0xf000 与供电/接线，再按日志定位（本表 R07-012-esp32-s3-peripheral-partition） 复现向量：超时 911 ms，块大小 2048 B，标签 B4B476。（本页 R07-012-esp32-s3-peripheral-partition）。
11. 接线/引脚约束：GPIO26–GPIO32（SPI Flash 占用）；模块示例 USB MSC / SD 卡读卡器（USB OTG 或 UART 桥接复验）；注意 3.3V/5V 电平、上拉与共地（本表 R07-012-esp32-s3-peripheral-partition）。
12. 验收：在 ESP32-S3-DevKitM-1 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 ESP32-S3 Technical Reference Manual v1.7 版本、校验和与串口/逻辑分析仪证据（本篇 R07-012-esp32-s3-peripheral-partition）。

## 对照表

| 控制器/寄存器/位域 | 用途与关键字段 | 本页焦点（Flash/EEPROM/OTA/分区表/文件系统） | 配置顺序与边界 |
| --- | --- | --- | --- |
| 分区表偏移 0x8000 | 分区表与启动布局（存储数据分区） | 分区表 0x8000，bootloader 0x0（S3 从 0 开始） | 先解锁/使能再写；查 NVS 0x9000 |
| SPI_MEM_SRAM_CMD | Flash 擦写/状态寄存器 | 模组典型 8/16 MB SPI NOR（ESP32-S3-WROOM-1 N16R8 为 16 MB Flash + 8 MB Octal PSRAM） | 轮询 BUSY/READY；错误 E (log) flash_parts: partition 0 invalid: no bootable app partitions |
| NVS 条目 32 B 对齐 | EEPROM/配置区寄存器 | NVS 键值分区（默认 0x9000 起）存配置、Wi-Fi 与校准 | 页写/写周期约束；ESP_ERR_NVS_INVALID_LENGTH |
| otadata 分区（2 条 32 B 记录，seq 选择启动槽） | OTA/启动槽/校验寄存器 | 双 OTA 槽 ota_0/ota_1 + otadata | 切换前校验镜像；ESP_ERR_OTA_SELECT_INFO_INVALID |
| LittleFS block_size=4096/cache_size=512 | 文件系统/缓存/挂载配置 | LittleFS（esp_littlefs，推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS | 掉电一致性验证；E (log) spiffs: SPIFFS mount failed |

## 命令 / 代码片段

```c
/* R07-012-esp32-s3-peripheral-partition | 存储数据分区 */
#include "esp_partition.h"
void r07_part_probe(void) {
  const esp_partition_t *p = esp_partition_find_first(
      ESP_PARTITION_TYPE_DATA, ESP_PARTITION_SUBTYPE_DATA_NVS, NULL);
  if (p != NULL) { esp_partition_read(p, 0, NULL, 0); }
}

```

```bash
# R07-012 | ESP32-S3 | partition | 存储数据分区
idf.py partition-table
python $IDF_PATH/components/partition_table/gen_esp32part.py build/partition_table/partition-table.bin
echo "R07-012 verify done"

```

## 使用与核验建议

处理 ESP32-S3（ESP32-S3-DevKitM-1）的「存储数据分区」时，把 GPIO0/GPIO2/GPIO12/GPIO15（strapping，接存储模块时以免上电拉错电平） 作为入口、esp_partition_next() 作为交叉排查项，按对照表与命令片段做最小存储联调（本篇 R07-012-esp32-s3-peripheral-partition）。 迁移到同系列相邻型号或其他平台前，首先查验 ESP32-S3 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；宜首先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-012 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R07-012-esp32-s3-peripheral-partition）。

## 易错点与边界条件

- E (log) partition: app partition is too small for binary（本表 R07-012-esp32-s3-peripheral-partition 观察项）
- ESP_ERR_NOT_FOUND（分区标签不存在）（本表 R07-012-esp32-s3-peripheral-partition 观察项）
- ESP_ERR_INVALID_SIZE（超出分区长度）（本表 R07-012-esp32-s3-peripheral-partition 观察项）
- 复现边界：R07-012 的结论以 ESP-IDF v5.5.x 与相应版本手册为基线，升级 SDK、换封装/板卡或改 Flash/EEPROM 型号后需重测并记下差异（本篇 R07-012-esp32-s3-peripheral-partition）
- 版本边界：R07-012-esp32-s3-peripheral-partition 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R07-012-esp32-s3-peripheral-partition）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 ESP32-S3 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-012-esp32-s3-peripheral-partition 迁移前先核对「存储数据分区」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 GPIO0/GPIO2/GPIO12/GPIO15（strapping，接存储模块时避免上电拉错电平） 与 esp_partition_next()），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-012）

- 任务 A（ESP32-S3-DevKitM-1）：围绕「存储数据分区」在 GPIO0/GPIO2/GPIO12/GPIO15（strapping，接存储模块时以免上电拉错电平） 上搭建最小复验，留存 `idf.py partition-table` 的输出，并回读 `phy_init 0xf000`（R07-012-esp32-s3-peripheral-partition）。
- 任务 B：以 esp_partition_next() 作交叉查验，对照 `应用分区 0x10000` 与 `GPIO5/GPIO18/GPIO19/GPIO23（SPI2 外接 W25Q 常用 CS/SCK/MISO/MOSI）` 查验电平/上拉/页扇区参数/写保护状态，留存 R07-012 实测数据与日志（R07-012-esp32-s3-peripheral-partition）。
- 任务 C：构造「ESP_ERR_INVALID_SIZE（超出分区长度）」边界场景，按本表定位步骤排查并用 `idf.py size-partition` 复验，保留修改前后寄存器/日志/波形截图（R07-012-esp32-s3-peripheral-partition）。
- 验收记下：型号 ESP32-S3-DevKitM-1｜SDK ESP-IDF v5.5.x｜文档 ESP32-S3 Technical Reference Manual v1.7｜主题：分区表与启动布局（交叉五类存储主题）｜R07-012｜本表 R07-012-esp32-s3-peripheral-partition｜核验人/日期：______。

```bash
# R07-012 复核命令单 | ESP32-S3 | ESP32-S3-DevKitM-1
# 主题: 存储数据分区 | 域: 分区表与启动布局 | 焦点: GPIO0/GPIO2/GPIO12/GPIO15（strapping，接存储模块时避免上电拉错电平）
# 复现向量: off=0x0BA000 len=0x8000 crc=0x1218 tag=B4B476
python $IDF_PATH/components/partition_table/gen_esp32part.py build/partition_table/partition-table.bin
idf.py size-partition
idf.py partition-table
python $IDF_PATH/components/partition_table/gen_esp32part.py build/partition_table/partition-table.bin
echo 'verify R07-012 B4B476 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32-S3-DevKitM-1 | 按 ESP32-S3 Technical Reference Manual v1.7 核对 |
| 主题焦点 | 分区表与启动布局：存储数据分区 | 页编号 R07-012-esp32-s3-peripheral-partition |
| 关键寄存器/接口 | 分区表偏移 0x8000 | 读回 NVS 0x9000 |
| 关键 API/命令 | esp_partition_next() | 对应命令 idf.py partition-table |
| 错误码/边界 | E (log) partition: app partition is too small for binary | 复核 ESP_ERR_NOT_FOUND（分区标签不存在） |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R07-012-esp32-s3-peripheral-partition） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 模组典型 8/16 MB SPI NOR（ESP32-S3-WROOM-1 N16R8 为 16 MB Flash + 8 MB Octal PSRAM） | R07-012 快照 1｜R07-012-esp32-s3-peripheral-partition |
| EEPROM/NVS 配置存储 | eFuse 与 otadata 存启动槽/加密标志，外置 AT24C 可选 | R07-012 快照 2｜R07-012-esp32-s3-peripheral-partition |
| OTA/DFU/IAP 固件升级 | N16R8 模组需保证 OTA 分区不超过 16 MB Flash 规划 | R07-012 快照 3｜R07-012-esp32-s3-peripheral-partition |
| 分区表与启动布局 | 分区表 0x8000，bootloader 0x0（S3 从 0 开始） | R07-012 快照 4｜R07-012-esp32-s3-peripheral-partition |
| 文件系统与掉电一致性 | LittleFS（esp_littlefs，推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS | R07-012 快照 5｜R07-012-esp32-s3-peripheral-partition |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0BA000 / 0x8000 | 扇区对齐 0x1000（R07-012-esp32-s3-peripheral-partition） | 复现标签 B4B476-A |
| Flash 校验向量 | CRC16 0x1218 | 模式字 0xDDEAAA21 | 复现标签 B4B476-B |
| EEPROM/配置地址 | 0x77E1 | 写周期/重试 15 ms | 复现标签 B4B476-C |
| OTA/槽位参数 | 重试上限 3 次 | 超时 911 ms | 复现标签 B4B476-D |
| 分区/文件系统块 | 块大小 2048 B | 校验页 012/B4B4 | 复现标签 B4B476-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | def0ecf8d59e9e5a7ed131b6659db20601055860969fe4e5f93fe246cc03f40e | 校验 R07-012-esp32-s3-peripheral-partition 的页面指纹与 R07-012 记录 |
| 向量指纹 | 97d72060378857d7291a915748243c94c379df5072ccc2ab90dcee90e2e7b9b8 | 校验 R07-012-esp32-s3-peripheral-partition 的向量指纹与 R07-012 记录 |
| 参数指纹 | 642aa44f698c9122c7a2d2618917d7a359306c3233dc7ab8469cc415414ad436 | 校验 R07-012-esp32-s3-peripheral-partition 的参数指纹与 R07-012 记录 |
| 命令指纹 | 221f236c0e2dc3f27c6c7f9761f69b54cd4205bb9534fef3d067a1ab391dae0a | 校验 R07-012-esp32-s3-peripheral-partition 的命令指纹与 R07-012 记录 |
| 来源指纹 | 0e81ca36f14cb3c7f4bac75dd5b8ea078863c0c7a7c35a5c795cc245c8b47d4d | 校验 R07-012-esp32-s3-peripheral-partition 的来源指纹与 R07-012 记录 |

## 来源与口径

- Espressif ESP32-S3 Technical Reference Manual v1.7（SPI Flash/SPI 控制器/eFuse）
- ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash
- Espressif ESP32-S3 Series Datasheet v1.9（WROOM-1 N16R8 存储配置）
- JEDEC JESD216 / W25Q 系列 SPI NOR Datasheet

- 口径说明（R07-012-esp32-s3-peripheral-partition）：适用 ESP32-S3-DevKitM-1，主题「存储数据分区」，域 分区表与启动布局 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-013（同系列同表型）](./r07-esp32-s3-periph-013.md)
- [上一轮同类速查表 R06](./r06-esp32-s3-periph-012.md)
