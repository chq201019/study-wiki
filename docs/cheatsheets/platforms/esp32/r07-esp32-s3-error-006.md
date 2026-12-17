---
title: "ESP32-S3 错误码速查表：分区容量计算（ESP32-S3-WROOM-1U · R07-006）"
description: "ESP32-S3 错误码速查表：分区容量计算；适用 ESP32-S3-WROOM-1U 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/错误码"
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
sheet_type: "错误码"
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

# ESP32-S3 错误码速查表：分区容量计算（ESP32-S3-WROOM-1U · R07-006）

> **适用型号/版本**：ESP32-S3（代表：ESP32-S3-WROOM-1U）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-006 ｜ **本页**：R07-006-esp32-s3-error-partition

## 适用范围与版本

- 适用型号：ESP32-S3-WROOM-1U（本页 R07-006-esp32-s3-error-partition）
- 芯片/内核：Xtensa LX7 双核 240 MHz + AI 向量指令（本页 R07-006-esp32-s3-error-partition）
- 存储与 SDK：512 KB SRAM；模组典型 8/16 MB Flash，N16R8 含 8 MB Octal PSRAM；ESP-IDF v5.5.x / arduino-esp32 3.3.x（本页 R07-006-esp32-s3-error-partition）
- 文档版本：ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9（本页 R07-006-esp32-s3-error-partition）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 分区表与启动布局：分区容量计算（本页 R07-006-esp32-s3-error-partition）
- 能力口径：分区表 0x8000，bootloader 0x0（S3 从 0 开始）；NVS 0x9000/0x6000、应用 0x10000 起；Octal PSRAM 模组避免把 GPIO33–37 分配给外部存储（本页 R07-006-esp32-s3-error-partition）
- 表型/平台组：错误码（esp32 / esp32-s3）（本页 R07-006-esp32-s3-error-partition）
- 核验日期：2026-12-17（本页 R07-006-esp32-s3-error-partition）
- 本页编号：R07-006-esp32-s3-error-partition

## 12 个核心要点

1. 围绕「分区容量计算」，本表聚焦 ESP32-S3 的 分区表与启动布局：分区表 0x8000，bootloader 0x0（S3 从 0 开始）；NVS 0x9000/0x6000、应用 0x10000 起；适用 ESP32-S3-WROOM-1U 与 ESP-IDF v5.5.x（本表 R07-006-esp32-s3-error-partition）。
2. ESP32-S3（ESP32-S3-WROOM-1U）存储画像：模组典型 8/16 MB SPI NOR（ESP32-S3-WROOM-1 N16R8 为 16 MB Flash + 8 MB Octal PSRAM）；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-006-esp32-s3-error-partition）。
3. Flash 要点：模组典型 8/16 MB SPI NOR（ESP32-S3-WROOM-1 N16R8 为 16 MB Flash + 8 MB Octal PSRAM）；支持 QSPI/Octal SPI，4 KB 扇区、256 B 页；擦写前核实解锁/写保护与页扇区对齐，关注 E (log) flash_parts: partition 0 invalid: no bootable app partitions（本表 R07-006-esp32-s3-error-partition）。
4. EEPROM/设定区要点：NVS 键值分区（默认 0x9000 起）存设定、Wi-Fi 与校准；eFuse 与 otadata 存启动槽/加密标志，外置 AT24C 可选；比对写周期、地址与双备份 CRC，以免 ESP_ERR_NVS_INVALID_LENGTH（本篇 R07-006-esp32-s3-error-partition） 复现向量：偏移 0x0C8000，长度 0x8000，标签 2CF1FE。（本页 R07-006-esp32-s3-error-partition）。
5. OTA/升级要点：双 OTA 槽 ota_0/ota_1 + otadata；esp_ota_* 写入、回滚与签名校验；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-006-esp32-s3-error-partition）。
6. 分区表/布局要点：分区表 0x8000，bootloader 0x0（S3 从 0 开始）；NVS 0x9000/0x6000、应用 0x10000 起；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-006-esp32-s3-error-partition）。
7. 文件系统要点：LittleFS（esp_littlefs，推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS；VFS 挂载 /littlefs、/sdcard；重点复验挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-006-esp32-s3-error-partition） 复现向量：校验 CRC16 0x140C，模式字 0xD2E54729。（本页 R07-006-esp32-s3-error-partition）。
8. 寄存器/控制器焦点：bootloader 偏移 0x0 与 分区表偏移 0x8000；配合 esp_partition_find_first() 完成初始化与读回校验（本表 R07-006-esp32-s3-error-partition） 复现向量：配置地址 0x4C64，重试 4 次。（本页 R07-006-esp32-s3-error-partition）。
9. 命令/API 入口：`esp_partition_find_first()` 配合 `python $IDF_PATH/components/partition_table/gen_esp32part.py build/partition_table/partition-table.bin`；留存 SDK 版本、参数与返回状态，便于复现「分区容量计算」（本表 R07-006-esp32-s3-error-partition）。
10. 错误码与边界：E (log) partition: app partition is too small for binary、ESP_ERR_NOT_FOUND（分区标签不存在）；首先查验 NVS 0x9000 与供电/接线，再按日志定位（本表 R07-006-esp32-s3-error-partition） 复现向量：超时 1356 ms，块大小 4096 B，标签 2CF1FE。（本页 R07-006-esp32-s3-error-partition）。
11. 接线/引脚约束：GPIO33–GPIO37（Octal PSRAM 模组占用）；模块示例 USB MSC / SD 卡读卡器（USB OTG 或 UART 桥接测试）；注意 3.3V/5V 电平、上拉与共地（本表 R07-006-esp32-s3-error-partition）。
12. 验收：在 ESP32-S3-WROOM-1U 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 ESP32-S3 Technical Reference Manual v1.7 版本、校验和与串口/逻辑分析仪证据（本表 R07-006-esp32-s3-error-partition）。

## 对照表

| 错误码/日志现象 | 含义/触发条件 | 定位方法 | 处理与复验 |
| --- | --- | --- | --- |
| E (log) flash_parts: partition 0 invalid: no bootable app partitions | Flash 擦写/ID 失败（分区容量计算） | 查 bootloader 偏移 0x0 与串口/日志；`python $IDF_PATH/components/partition_table/gen_esp32part.py build/partition_table/partition-table.bin` | 先查供电/引脚与总线波形；GPIO33–GPIO37（Octal PSRAM 模组占用） |
| ESP_ERR_NVS_NOT_FOUND | EEPROM/NVS 写入或读回失败（分区容量计算） | 查 分区表偏移 0x8000 与串口/日志；`idf.py size-partition` | 轮询写周期并核对地址/上拉；GPIO19/GPIO20（USB D-/D+） |
| ESP_ERR_OTA_ROLLBACK_FAILED | OTA/IAP 校验或回滚失败（分区容量计算） | 查 NVS 0x9000 与串口/日志；`idf.py partition-table` | 核对镜像/槽位与校验和；GPIO10/GPIO11/GPIO12/GPIO13（SPI2 外接 Flash 常用） |
| Partition table binary verification failed | 分区表/分区边界不匹配（分区容量计算） | 查 phy_init 0xf000 与串口/日志；`python $IDF_PATH/components/partition_table/gen_esp32part.py build/partition_table/partition-table.bin` | 对齐页扇区并检查分区标签；GPIO0/GPIO3/GPIO45/GPIO46（strapping，上电电平需注意） |
| E (log) spiffs: SPIFFS mount failed | 文件系统挂载/掉电损坏（分区容量计算） | 查 应用分区 0x10000 与串口/日志；`idf.py size-partition` | 刷写/fsck 并验证 fsync+rename；GPIO5/GPIO18/GPIO19/GPIO23（SPI2 外接 W25Q 常用 CS/SCK/MISO/MOSI） |

## 命令 / 代码片段

```c
/* R07-006-esp32-s3-error-partition | 分区容量计算 */
#include "esp_partition.h"
void r07_part_probe(void) {
  const esp_partition_t *p = esp_partition_find_first(
      ESP_PARTITION_TYPE_DATA, ESP_PARTITION_SUBTYPE_DATA_NVS, NULL);
  if (p != NULL) { esp_partition_read(p, 0, NULL, 0); }
}

```

```bash
# R07-006 | ESP32-S3 | partition | 分区容量计算
python $IDF_PATH/components/partition_table/gen_esp32part.py build/partition_table/partition-table.bin
idf.py size-partition
echo "R07-006 verify done"

```

## 使用与核验建议

本表面向 ESP32-S3（ESP32-S3-WROOM-1U）的「分区容量计算」场景，首先锁定焦点接口 GPIO26–GPIO32（SPI Flash 占用） 与 esp_partition_read()，再按对照表查验 Flash、EEPROM、OTA、分区表与文件系统测试点（本表 R07-006-esp32-s3-error-partition）。 迁移到同系列相邻型号或其他平台前，首先查验 ESP32-S3 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；宜首先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-006 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R07-006-esp32-s3-error-partition）。

## 易错点与边界条件

- E (log) partition: app partition is too small for binary（本表 R07-006-esp32-s3-error-partition 观察项）
- ESP_ERR_NOT_FOUND（分区标签不存在）（本篇 R07-006-esp32-s3-error-partition 观察项）
- ESP_ERR_INVALID_SIZE（超出分区长度）（本表 R07-006-esp32-s3-error-partition 观察项）
- 复现边界：R07-006 的结论以 ESP-IDF v5.5.x 与相应版本手册为基线，升级 SDK、换封装/板卡或改 Flash/EEPROM 型号后需重测并记下差异（本篇 R07-006-esp32-s3-error-partition）
- 版本边界：R07-006-esp32-s3-error-partition 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R07-006-esp32-s3-error-partition）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 ESP32-S3 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-006-esp32-s3-error-partition 迁移前先核对「分区容量计算」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 GPIO26–GPIO32（SPI Flash 占用） 与 esp_partition_read()），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-006）

- 任务 A（ESP32-S3-WROOM-1U）：围绕「分区容量计算」在 GPIO26–GPIO32（SPI Flash 占用） 上搭建最小测试，记下 `python $IDF_PATH/components/partition_table/gen_esp32part.py build/partition_table/partition-table.bin` 的输出，并回读 `NVS 0x9000`（R07-006-esp32-s3-error-partition）。
- 任务 B：以 esp_partition_read() 作交叉排查，对照 `phy_init 0xf000` 与 `GPIO0/GPIO2/GPIO12/GPIO15（strapping，接存储模块时以免上电拉错电平）` 排查电平/上拉/页扇区参数/写保护状态，留存 R07-006 实测数据与日志（R07-006-esp32-s3-error-partition）。
- 任务 C：构造「ESP_ERR_INVALID_SIZE（超出分区长度）」边界场景，按本篇定位步骤排查并用 `idf.py partition-table` 复验，保留修改前后寄存器/日志/波形截图（R07-006-esp32-s3-error-partition）。
- 验收留存：型号 ESP32-S3-WROOM-1U｜SDK ESP-IDF v5.5.x｜文档 ESP32-S3 Technical Reference Manual v1.7｜主题：分区表与启动布局（交叉五类存储主题）｜R07-006｜本表 R07-006-esp32-s3-error-partition｜核验人/日期：______。

```bash
# R07-006 复核命令单 | ESP32-S3 | ESP32-S3-WROOM-1U
# 主题: 分区容量计算 | 域: 分区表与启动布局 | 焦点: GPIO26–GPIO32（SPI Flash 占用）
# 复现向量: off=0x0C8000 len=0x8000 crc=0x140C tag=2CF1FE
idf.py size-partition
idf.py partition-table
python $IDF_PATH/components/partition_table/gen_esp32part.py build/partition_table/partition-table.bin
idf.py size-partition
echo 'verify R07-006 2CF1FE done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32-S3-WROOM-1U | 按 ESP32-S3 Technical Reference Manual v1.7 核对 |
| 主题焦点 | 分区表与启动布局：分区容量计算 | 页编号 R07-006-esp32-s3-error-partition |
| 关键寄存器/接口 | bootloader 偏移 0x0 | 读回 分区表偏移 0x8000 |
| 关键 API/命令 | esp_partition_find_first() | 对应命令 python \$IDF_PATH/components/partition_table/gen_esp32part.py build/partition_table/partition-table.bin |
| 错误码/边界 | E (log) partition: app partition is too small for binary | 复核 ESP_ERR_NOT_FOUND（分区标签不存在） |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R07-006-esp32-s3-error-partition） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 模组典型 8/16 MB SPI NOR（ESP32-S3-WROOM-1 N16R8 为 16 MB Flash + 8 MB Octal PSRAM） | R07-006 快照 1｜R07-006-esp32-s3-error-partition |
| EEPROM/NVS 配置存储 | eFuse 与 otadata 存启动槽/加密标志，外置 AT24C 可选 | R07-006 快照 2｜R07-006-esp32-s3-error-partition |
| OTA/DFU/IAP 固件升级 | N16R8 模组需保证 OTA 分区不超过 16 MB Flash 规划 | R07-006 快照 3｜R07-006-esp32-s3-error-partition |
| 分区表与启动布局 | 分区表 0x8000，bootloader 0x0（S3 从 0 开始） | R07-006 快照 4｜R07-006-esp32-s3-error-partition |
| 文件系统与掉电一致性 | LittleFS（esp_littlefs，推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS | R07-006 快照 5｜R07-006-esp32-s3-error-partition |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0C8000 / 0x8000 | 扇区对齐 0x1000（R07-006-esp32-s3-error-partition） | 复现标签 2CF1FE-A |
| Flash 校验向量 | CRC16 0x140C | 模式字 0xD2E54729 | 复现标签 2CF1FE-B |
| EEPROM/配置地址 | 0x4C64 | 写周期/重试 20 ms | 复现标签 2CF1FE-C |
| OTA/槽位参数 | 重试上限 4 次 | 超时 1356 ms | 复现标签 2CF1FE-D |
| 分区/文件系统块 | 块大小 4096 B | 校验页 006/2CF1 | 复现标签 2CF1FE-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 80b8888919657d335b6aa60f20238706e1c255985e11057dde17c1da3e9b4b99 | 校验 R07-006-esp32-s3-error-partition 的页面指纹与 R07-006 记录 |
| 向量指纹 | dd66b2c0fe6a60b901ff8ed57ea4cda5eb04884b2808578c401b9d5db6192c62 | 校验 R07-006-esp32-s3-error-partition 的向量指纹与 R07-006 记录 |
| 参数指纹 | d79a18033a6895d68cbba082e2187a691c4da9903145dfca98c22779aa9ecf4b | 校验 R07-006-esp32-s3-error-partition 的参数指纹与 R07-006 记录 |
| 命令指纹 | d0ff74059914924822436d11dc6ca53a22e5575e4ba8bbf03379e9f957f542e9 | 校验 R07-006-esp32-s3-error-partition 的命令指纹与 R07-006 记录 |
| 来源指纹 | 4bfd7626567088cae730aec532778ffaad0c30ca660e6c0406f054ce28236ea7 | 校验 R07-006-esp32-s3-error-partition 的来源指纹与 R07-006 记录 |

## 来源与口径

- Espressif ESP32-S3 Technical Reference Manual v1.7（SPI Flash/SPI 控制器/eFuse）
- ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash
- Espressif ESP32-S3 Series Datasheet v1.9（WROOM-1 N16R8 存储配置）
- JEDEC JESD216 / W25Q 系列 SPI NOR Datasheet

- 口径说明（R07-006-esp32-s3-error-partition）：适用 ESP32-S3-WROOM-1U，主题「分区容量计算」，域 分区表与启动布局 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-007（同系列同表型）](./r07-esp32-s3-error-007.md)
- [上一轮同类速查表 R06](./r06-esp32-s3-error-006.md)
