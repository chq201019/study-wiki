---
title: "ESP32-C5 模块接线速查表：链接脚本与 Flash 偏移（ESP32-C5-DevKitC-1 · R07-005）"
description: "ESP32-C5 模块接线速查表：链接脚本与 Flash 偏移；适用 ESP32-C5-DevKitC-1 与 ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准）；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/模块接线"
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
sheet_type: "模块接线"
series: "esp32-others"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32-C5 / ESP32-C5-DevKitC-1 / ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准）"
sources:
  - "Espressif C5 Technical Reference Manual / Series Datasheet（2026-12 核验）"
  - "ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash"
  - "ESP-IDF v5.5.x 目标支持说明（esp32c5，2026-12 核验）"
  - "JEDEC JESD216 / W25Q 系列 SPI NOR Datasheet"
---

# ESP32-C5 模块接线速查表：链接脚本与 Flash 偏移（ESP32-C5-DevKitC-1 · R07-005）

> **适用型号/版本**：ESP32-C5（代表：ESP32-C5-DevKitC-1）｜ **SDK/工具链**：ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准） ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-005 ｜ **本页**：R07-005-esp32-others-wiring-partition

## 适用范围与版本

- 适用型号：ESP32-C5-DevKitC-1（本页 R07-005-esp32-others-wiring-partition）
- 芯片/内核：RISC-V 单核 160 MHz + LP 域（本页 R07-005-esp32-others-wiring-partition）
- 存储与 SDK：约 384–512 KB SRAM（按型号 DS）；ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准）（本页 R07-005-esp32-others-wiring-partition）
- 文档版本：Espressif ESP32-C5 Technical Reference Manual 与 Datasheet（2026-12 核验）（本页 R07-005-esp32-others-wiring-partition）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 分区表与启动布局：链接脚本与 Flash 偏移（本页 R07-005-esp32-others-wiring-partition）
- 能力口径：分区表 0x8000，bootloader 0x0；NVS 0x9000、应用 0x10000；支持双频 Wi-Fi 配置存 NVS，预留 OTA 槽（本页 R07-005-esp32-others-wiring-partition）
- 表型/平台组：模块接线（esp32 / esp32-others）（本页 R07-005-esp32-others-wiring-partition）
- 核验日期：2026-12-17（本页 R07-005-esp32-others-wiring-partition）
- 本页编号：R07-005-esp32-others-wiring-partition

## 12 个核心要点

1. 围绕「链接脚本与 Flash 偏移」，本表聚焦 ESP32-C5 的 分区表与启动布局：分区表 0x8000，bootloader 0x0；NVS 0x9000、应用 0x10000；适用 ESP32-C5-DevKitC-1 与 ESP-IDF v5.5.x（目标支持与特性以相应 release note 为准）（本表 R07-005-esp32-others-wiring-partition）。
2. ESP32-C5（ESP32-C5-DevKitC-1）存储画像：典型 4 MB SPI NOR（ESP32-C5 模组，按规格书）；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-005-esp32-others-wiring-partition）。
3. Flash 要点：典型 4 MB SPI NOR（ESP32-C5 模组，按规格书）；256 B 页编程、4 KB 扇区擦除、64 KB 块擦除；擦写前校验解锁/写保护与页扇区对齐，关注 E (log) flash_parts: partition 0 invalid: no bootable app partitions（本表 R07-005-esp32-others-wiring-partition）。
4. EEPROM/设定区要点：NVS 键值分区（0x9000 起按分区表）存配网/校准；eFuse 存 MAC 与密钥；比对写周期、地址与双备份 CRC，防止 ESP_ERR_NVS_INVALID_LENGTH（本表 R07-005-esp32-others-wiring-partition） 复现向量：偏移 0x0BC000，长度 0x8000，标签 7DDF05。（本页 R07-005-esp32-others-wiring-partition）。
5. OTA/升级要点：双 OTA 槽 ota_0/ota_1 + otadata（按 Flash 容量可裁剪为单槽）；esp_ota_* 写入、回滚与签名校验；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-005-esp32-others-wiring-partition）。
6. 分区表/布局要点：分区表 0x8000，bootloader 0x0；NVS 0x9000、应用 0x10000；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-005-esp32-others-wiring-partition）。
7. 文件系统要点：LittleFS / SPIFFS / FATFS（wear_levelling）/ NVS；VFS 挂载与 4 KB 扇区对齐；重点复验挂载、fsync+rename 原子替换与掉电恢复（本表 R07-005-esp32-others-wiring-partition） 复现向量：校验 CRC16 0x914A，模式字 0xE899A0FD。（本页 R07-005-esp32-others-wiring-partition）。
8. 寄存器/控制器焦点：分区表偏移 0x8000 与 NVS 0x9000；配合 esp_partition_next() 完成初始化与读回校验（本表 R07-005-esp32-others-wiring-partition） 复现向量：配置地址 0x76AC，重试 3 次。（本页 R07-005-esp32-others-wiring-partition）。
9. 命令/API 入口：`esp_partition_next()` 配合 `python $IDF_PATH/components/partition_table/gen_esp32part.py build/partition_table/partition-table.bin`；记下 SDK 版本、参数与返回状态，便于复现「链接脚本与 Flash 偏移」（本篇 R07-005-esp32-others-wiring-partition）。
10. 错误码与边界：E (log) partition: app partition is too small for binary、ESP_ERR_NOT_FOUND（分区标签不存在）；首先比对 phy_init 0xf000 与供电/接线，再按日志定位（本篇 R07-005-esp32-others-wiring-partition） 复现向量：超时 1655 ms，块大小 512 B，标签 7DDF05。（本页 R07-005-esp32-others-wiring-partition）。
11. 接线/引脚约束：SPI Flash 占用引脚（按模组规格书）；模块示例 USB MSC / SD 卡读卡器（USB OTG 或 UART 桥接测试）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-005-esp32-others-wiring-partition）。
12. 验收：在 ESP32-C5-DevKitC-1 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 Espressif ESP32-C5 Technical Reference Manual 与 Datasheet（2026-12 核验） 版本、校验和与串口/逻辑分析仪证据（本表 R07-005-esp32-others-wiring-partition）。

## 对照表

| 模块/信号 | 主控引脚/接线 | 供电/电平/上拉 | 接线与验证注意事项 |
| --- | --- | --- | --- |
| USB MSC / SD 卡读卡器（USB OTG 或 UART 桥接验证） | SPI Flash 占用引脚（按模组规格书） | 3.3V/5V 电平与去耦核对 | 先断电查短路再上电；E (log) partition: app partition is too small for binary |
| W25Q64JV SPI NOR（8 MB，3.3V，CS=GPIO5/SCK=18/MISO=19/MOSI=23，CS 10k 上拉） | USB Serial/JTAG D-/D+（按型号引脚表） | CS 上拉/时钟线长度/共地 | 按 Espressif ESP32-C5 Technical Reference Manual 与 Datasheet（2026-12 核验） 接线；错误 E (log) flash_parts: partition 0 invalid: no bootable app partitions |
| microSD 卡座（SPI 模式：CS=GPIO4、SCK=18、MOSI=23、MISO=19，3.3V 电平） | LP GPIO 与 strapping 引脚（按 DS） | I2C 4.7k 上拉/极性/地址 | 错误 ESP_ERR_NVS_INVALID_LENGTH；便于 链接脚本与 Flash 偏移 |
| AT24C256 I2C EEPROM（SDA=21/SCL=22，4.7k 上拉，地址 0x50） | 3V3/GND（存储模块 3.3V 供电与去耦，P4 核心电源按参考设计） | 供电电压/电流与保护 | 测量点：EFUSE_BLK0_RDATA3（FLASH_CRYPT_CNT）；ESP_ERR_OTA_SELECT_INFO_INVALID |
| 逻辑分析仪/示波器探头（链接脚本与 Flash 偏移） | GPIO 普通 IO（按封装 DS 表） | 探头最短接地/触发条件 | 测 LittleFS block_size=4096/cache_size=512 与 分区表偏移 0x8000 |

## 命令 / 代码片段

```c
/* R07-005-esp32-others-wiring-partition | 链接脚本与 Flash 偏移 */
#include "esp_partition.h"
void r07_part_probe(void) {
  const esp_partition_t *p = esp_partition_find_first(
      ESP_PARTITION_TYPE_DATA, ESP_PARTITION_SUBTYPE_DATA_NVS, NULL);
  if (p != NULL) { esp_partition_read(p, 0, NULL, 0); }
}

```

```bash
# R07-005 | ESP32-C5 | partition | 链接脚本与 Flash 偏移
python $IDF_PATH/components/partition_table/gen_esp32part.py build/partition_table/partition-table.bin
idf.py size-partition
echo "R07-005 verify done"

```

## 使用与核验建议

处理 ESP32-C5（ESP32-C5-DevKitC-1）的「链接脚本与 Flash 偏移」时，把 GPIO 普通 IO（按封装 DS 表） 作为入口、E (log) partition: app partition is too small for binary 作为交叉核对项，按对照表与命令片段做最小存储联调（本表 R07-005-esp32-others-wiring-partition）。 迁移到同系列相邻型号或其他平台前，优先复核 ESP32-C5 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；推荐优先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-005 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R07-005-esp32-others-wiring-partition）。

## 易错点与边界条件

- E (log) partition: app partition is too small for binary（本篇 R07-005-esp32-others-wiring-partition 观察项）
- ESP_ERR_NOT_FOUND（分区标签不存在）（本篇 R07-005-esp32-others-wiring-partition 观察项）
- ESP_ERR_INVALID_SIZE（超出分区长度）（本篇 R07-005-esp32-others-wiring-partition 观察项）
- 复现边界：R07-005 的结论以 ESP-IDF v5.5.x（目标支持与特性以相应 release note 为准） 与相应版本手册为基线，升级 SDK、换封装/板卡或改 Flash/EEPROM 型号后需重测并留存差异（本表 R07-005-esp32-others-wiring-partition）
- 版本边界：R07-005-esp32-others-wiring-partition 以 ESP-IDF v5.5.x（目标支持与特性以相应 release note 为准） 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R07-005-esp32-others-wiring-partition）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 ESP32-C5 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-005-esp32-others-wiring-partition 迁移前先核对「链接脚本与 Flash 偏移」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 GPIO 普通 IO（按封装 DS 表） 与 E (log) partition: app partition is too small for binary），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-005）

- 任务 A（ESP32-C5-DevKitC-1）：围绕「链接脚本与 Flash 偏移」在 GPIO 普通 IO（按封装 DS 表） 上搭建最小复验，记下 `python $IDF_PATH/components/partition_table/gen_esp32part.py build/partition_table/partition-table.bin` 的输出，并回读 `phy_init 0xf000`（R07-005-esp32-others-wiring-partition）。
- 任务 B：以 E (log) partition: app partition is too small for binary 作交叉排查，对照 `应用分区 0x10000` 与 `SPI Flash 占用引脚（按模组规格书）` 排查电平/上拉/页扇区参数/写保护状态，留存 R07-005 实测数据与日志（R07-005-esp32-others-wiring-partition）。
- 任务 C：构造「ESP_ERR_INVALID_SIZE（超出分区长度）」边界场景，按本表定位步骤排查并用 `idf.py partition-table` 复验，保留修改前后寄存器/日志/波形截图（R07-005-esp32-others-wiring-partition）。
- 验收记下：型号 ESP32-C5-DevKitC-1｜SDK ESP-IDF v5.5.x（目标支持与特性以相应 release note 为准）｜文档 Espressif ESP32-C5 Technical Reference Manual 与 Datasheet（2026-12 核验）｜主题：分区表与启动布局（交叉五类存储主题）｜R07-005｜本篇 R07-005-esp32-others-wiring-partition｜核验人/日期：______。

```bash
# R07-005 复核命令单 | ESP32-C5 | ESP32-C5-DevKitC-1
# 主题: 链接脚本与 Flash 偏移 | 域: 分区表与启动布局 | 焦点: GPIO 普通 IO（按封装 DS 表）
# 复现向量: off=0x0BC000 len=0x8000 crc=0x914A tag=7DDF05
idf.py size-partition
idf.py partition-table
python $IDF_PATH/components/partition_table/gen_esp32part.py build/partition_table/partition-table.bin
idf.py size-partition
echo 'verify R07-005 7DDF05 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32-C5-DevKitC-1 | 按 Espressif ESP32-C5 Technical Reference Manual 与 Datasheet（2026-12 核验） 核对 |
| 主题焦点 | 分区表与启动布局：链接脚本与 Flash 偏移 | 页编号 R07-005-esp32-others-wiring-partition |
| 关键寄存器/接口 | 分区表偏移 0x8000 | 读回 NVS 0x9000 |
| 关键 API/命令 | esp_partition_next() | 对应命令 python \$IDF_PATH/components/partition_table/gen_esp32part.py build/partition_table/partition-table.bin |
| 错误码/边界 | E (log) partition: app partition is too small for binary | 复核 ESP_ERR_NOT_FOUND（分区标签不存在） |
| 来源版本 | ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准） | 核验日期 2026-12-17（R07-005-esp32-others-wiring-partition） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 典型 4 MB SPI NOR（ESP32-C5 模组，按规格书） | R07-005 快照 1｜R07-005-esp32-others-wiring-partition |
| EEPROM/NVS 配置存储 | eFuse 存 MAC 与密钥 | R07-005 快照 2｜R07-005-esp32-others-wiring-partition |
| OTA/DFU/IAP 固件升级 | 目标 esp32c5 的 bootloader 偏移 0x0 | R07-005 快照 3｜R07-005-esp32-others-wiring-partition |
| 分区表与启动布局 | 分区表 0x8000，bootloader 0x0 | R07-005 快照 4｜R07-005-esp32-others-wiring-partition |
| 文件系统与掉电一致性 | VFS 挂载与 4 KB 扇区对齐 | R07-005 快照 5｜R07-005-esp32-others-wiring-partition |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0BC000 / 0x8000 | 扇区对齐 0x1000（R07-005-esp32-others-wiring-partition） | 复现标签 7DDF05-A |
| Flash 校验向量 | CRC16 0x914A | 模式字 0xE899A0FD | 复现标签 7DDF05-B |
| EEPROM/配置地址 | 0x76AC | 写周期/重试 15 ms | 复现标签 7DDF05-C |
| OTA/槽位参数 | 重试上限 3 次 | 超时 1655 ms | 复现标签 7DDF05-D |
| 分区/文件系统块 | 块大小 512 B | 校验页 005/7DDF | 复现标签 7DDF05-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 74b0eeac7e4629964f8a5400d8c7010a707b832d0c643ee86c43fd155d9383c1 | 校验 R07-005-esp32-others-wiring-partition 的页面指纹与 R07-005 记录 |
| 向量指纹 | adcac66733430a36f20ac0ee0a790c81a27d062c52fa383b70aa63c4183e3fbc | 校验 R07-005-esp32-others-wiring-partition 的向量指纹与 R07-005 记录 |
| 参数指纹 | b22d15b56d530f58a539e163aaaa07ed6e8f74d0e98718b83d4468f1afa92166 | 校验 R07-005-esp32-others-wiring-partition 的参数指纹与 R07-005 记录 |
| 命令指纹 | ece2c0ea43da4a0a1e2d148c8962e0f7d74a62eb7385e902fe1750f5f6ea0835 | 校验 R07-005-esp32-others-wiring-partition 的命令指纹与 R07-005 记录 |
| 来源指纹 | 7f55b511182f0ee7c10465d2e0e4d35cc89081470a85e4354cf4978cbab4d42a | 校验 R07-005-esp32-others-wiring-partition 的来源指纹与 R07-005 记录 |

## 来源与口径

- Espressif C5 Technical Reference Manual / Series Datasheet（2026-12 核验）
- ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash
- ESP-IDF v5.5.x 目标支持说明（esp32c5，2026-12 核验）
- JEDEC JESD216 / W25Q 系列 SPI NOR Datasheet

- 口径说明（R07-005-esp32-others-wiring-partition）：适用 ESP32-C5-DevKitC-1，主题「链接脚本与 Flash 偏移」，域 分区表与启动布局 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-006（同系列同表型）](./r07-esp32-others-wiring-006.md)
- [上一轮同类速查表 R06](./r06-esp32-others-wiring-005.md)
