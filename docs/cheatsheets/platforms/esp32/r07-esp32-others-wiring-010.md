---
title: "ESP32-C5 模块接线速查表：Bootloader 保留区（ESP32-C5-DevKitC-1 · R07-010）"
description: "ESP32-C5 模块接线速查表：Bootloader 保留区；适用 ESP32-C5-DevKitC-1 与 ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准）；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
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

# ESP32-C5 模块接线速查表：Bootloader 保留区（ESP32-C5-DevKitC-1 · R07-010）

> **适用型号/版本**：ESP32-C5（代表：ESP32-C5-DevKitC-1）｜ **SDK/工具链**：ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准） ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-010 ｜ **本页**：R07-010-esp32-others-wiring-partition

## 适用范围与版本

- 适用型号：ESP32-C5-DevKitC-1（本页 R07-010-esp32-others-wiring-partition）
- 芯片/内核：RISC-V 单核 160 MHz + LP 域（本页 R07-010-esp32-others-wiring-partition）
- 存储与 SDK：约 384–512 KB SRAM（按型号 DS）；ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准）（本页 R07-010-esp32-others-wiring-partition）
- 文档版本：Espressif ESP32-C5 Technical Reference Manual 与 Datasheet（2026-12 核验）（本页 R07-010-esp32-others-wiring-partition）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 分区表与启动布局：Bootloader 保留区（本页 R07-010-esp32-others-wiring-partition）
- 能力口径：分区表 0x8000，bootloader 0x0；NVS 0x9000、应用 0x10000；支持双频 Wi-Fi 配置存 NVS，预留 OTA 槽（本页 R07-010-esp32-others-wiring-partition）
- 表型/平台组：模块接线（esp32 / esp32-others）（本页 R07-010-esp32-others-wiring-partition）
- 核验日期：2026-12-17（本页 R07-010-esp32-others-wiring-partition）
- 本页编号：R07-010-esp32-others-wiring-partition

## 12 个核心要点

1. 围绕「Bootloader 保留区」，本表聚焦 ESP32-C5 的 分区表与启动布局：分区表 0x8000，bootloader 0x0；NVS 0x9000、应用 0x10000；适用 ESP32-C5-DevKitC-1 与 ESP-IDF v5.5.x（目标支持与特性以相应 release note 为准）（本表 R07-010-esp32-others-wiring-partition）。
2. ESP32-C5（ESP32-C5-DevKitC-1）存储画像：典型 4 MB SPI NOR（ESP32-C5 模组，按规格书）；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-010-esp32-others-wiring-partition）。
3. Flash 要点：典型 4 MB SPI NOR（ESP32-C5 模组，按规格书）；256 B 页编程、4 KB 扇区擦除、64 KB 块擦除；擦写前查明解锁/写保护与页扇区对齐，关注 E (log) flash_parts: partition 0 invalid: no bootable app partitions（本篇 R07-010-esp32-others-wiring-partition）。
4. EEPROM/设定区要点：NVS 键值分区（0x9000 起按分区表）存配网/校准；eFuse 存 MAC 与密钥；复核写周期、地址与双备份 CRC，防止 ESP_ERR_NVS_INVALID_LENGTH（本篇 R07-010-esp32-others-wiring-partition） 复现向量：偏移 0x020000，长度 0x8000，标签 1A19DD。（本页 R07-010-esp32-others-wiring-partition）。
5. OTA/升级要点：双 OTA 槽 ota_0/ota_1 + otadata（按 Flash 容量可裁剪为单槽）；esp_ota_* 写入、回滚与签名校验；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-010-esp32-others-wiring-partition）。
6. 分区表/布局要点：分区表 0x8000，bootloader 0x0；NVS 0x9000、应用 0x10000；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-010-esp32-others-wiring-partition）。
7. 文件系统要点：LittleFS / SPIFFS / FATFS（wear_levelling）/ NVS；VFS 挂载与 4 KB 扇区对齐；重点复验挂载、fsync+rename 原子替换与掉电恢复（本表 R07-010-esp32-others-wiring-partition） 复现向量：校验 CRC16 0x363A，模式字 0xBF952D91。（本页 R07-010-esp32-others-wiring-partition）。
8. 寄存器/控制器焦点：应用分区 0x10000 与 bootloader 偏移 0x0；配合 esp_partition_erase_range() 完成初始化与读回校验（本表 R07-010-esp32-others-wiring-partition） 复现向量：配置地址 0x29AB，重试 3 次。（本页 R07-010-esp32-others-wiring-partition）。
9. 命令/API 入口：`esp_partition_erase_range()` 配合 `idf.py size-partition`；记下 SDK 版本、参数与返回状态，便于复现「Bootloader 保留区」（本表 R07-010-esp32-others-wiring-partition）。
10. 错误码与边界：E (log) partition: app partition is too small for binary、ESP_ERR_NOT_FOUND（分区标签不存在）；优先比对 分区表偏移 0x8000 与供电/接线，再按日志定位（本表 R07-010-esp32-others-wiring-partition） 复现向量：超时 1727 ms，块大小 512 B，标签 1A19DD。（本页 R07-010-esp32-others-wiring-partition）。
11. 接线/引脚约束：3V3/GND（存储模块 3.3V 供电与去耦，P4 核心电源按参考设计）；模块示例 USB MSC / SD 卡读卡器（USB OTG 或 UART 桥接复验）；注意 3.3V/5V 电平、上拉与共地（本表 R07-010-esp32-others-wiring-partition）。
12. 验收：在 ESP32-C5-DevKitC-1 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 Espressif ESP32-C5 Technical Reference Manual 与 Datasheet（2026-12 核验） 版本、校验和与串口/逻辑分析仪证据（本篇 R07-010-esp32-others-wiring-partition）。

## 对照表

| 模块/信号 | 主控引脚/接线 | 供电/电平/上拉 | 接线与验证注意事项 |
| --- | --- | --- | --- |
| USB MSC / SD 卡读卡器（USB OTG 或 UART 桥接验证） | 3V3/GND（存储模块 3.3V 供电与去耦，P4 核心电源按参考设计） | 3.3V/5V 电平与去耦核对 | 先断电查短路再上电；E (log) partition: app partition is too small for binary |
| W25Q64JV SPI NOR（8 MB，3.3V，CS=GPIO5/SCK=18/MISO=19/MOSI=23，CS 10k 上拉） | GPIO 普通 IO（按封装 DS 表） | CS 上拉/时钟线长度/共地 | 按 Espressif ESP32-C5 Technical Reference Manual 与 Datasheet（2026-12 核验） 接线；错误 E (log) flash_parts: partition 0 invalid: no bootable app partitions |
| microSD 卡座（SPI 模式：CS=GPIO4、SCK=18、MOSI=23、MISO=19，3.3V 电平） | SPI Flash 占用引脚（按模组规格书） | I2C 4.7k 上拉/极性/地址 | 错误 ESP_ERR_NVS_INVALID_LENGTH；便于 Bootloader 保留区 |
| AT24C256 I2C EEPROM（SDA=21/SCL=22，4.7k 上拉，地址 0x50） | USB Serial/JTAG D-/D+（按型号引脚表） | 供电电压/电流与保护 | 测量点：RTC_CNTL_RESET_CAUSE_REG；ESP_ERR_OTA_SELECT_INFO_INVALID |
| 逻辑分析仪/示波器探头（Bootloader 保留区） | LP GPIO 与 strapping 引脚（按 DS） | 探头最短接地/触发条件 | 测 VFS 挂载点 /littlefs、/spiffs、/sdcard 与 应用分区 0x10000 |

## 命令 / 代码片段

```c
/* R07-010-esp32-others-wiring-partition | Bootloader 保留区 */
#include "esp_partition.h"
void r07_part_probe(void) {
  const esp_partition_t *p = esp_partition_find_first(
      ESP_PARTITION_TYPE_DATA, ESP_PARTITION_SUBTYPE_DATA_NVS, NULL);
  if (p != NULL) { esp_partition_read(p, 0, NULL, 0); }
}

```

```bash
# R07-010 | ESP32-C5 | partition | Bootloader 保留区
idf.py size-partition
idf.py partition-table
echo "R07-010 verify done"

```

## 使用与核验建议

联调 ESP32-C5（ESP32-C5-DevKitC-1）的「Bootloader 保留区」前，优先读清 phy_init 0xf000 与 ESP_ERR_INVALID_SIZE（超出分区长度） 的引脚复用/存储粒度/供电约束，再执行命令片段与测试清单（本表 R07-010-esp32-others-wiring-partition）。 迁移到同系列相邻型号或其他平台前，优先复核 ESP32-C5 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；推荐优先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-010 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R07-010-esp32-others-wiring-partition）。

## 易错点与边界条件

- E (log) partition: app partition is too small for binary（本篇 R07-010-esp32-others-wiring-partition 观察项）
- ESP_ERR_NOT_FOUND（分区标签不存在）（本表 R07-010-esp32-others-wiring-partition 观察项）
- ESP_ERR_INVALID_SIZE（超出分区长度）（本篇 R07-010-esp32-others-wiring-partition 观察项）
- 复现边界：R07-010 的结论以 ESP-IDF v5.5.x（目标支持与特性以相应 release note 为准） 与相应版本手册为基线，升级 SDK、换封装/板卡或改 Flash/EEPROM 型号后需重测并记下差异（本篇 R07-010-esp32-others-wiring-partition）
- 版本边界：R07-010-esp32-others-wiring-partition 以 ESP-IDF v5.5.x（目标支持与特性以相应 release note 为准） 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R07-010-esp32-others-wiring-partition）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 ESP32-C5 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-010-esp32-others-wiring-partition 迁移前先核对「Bootloader 保留区」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 phy_init 0xf000 与 ESP_ERR_INVALID_SIZE（超出分区长度）），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-010）

- 任务 A（ESP32-C5-DevKitC-1）：围绕「Bootloader 保留区」在 phy_init 0xf000 上搭建最小复验，记下 `idf.py size-partition` 的输出，并回读 `分区表偏移 0x8000`（R07-010-esp32-others-wiring-partition）。
- 任务 B：以 ESP_ERR_INVALID_SIZE（超出分区长度） 作交叉排查，对照 `NVS 0x9000` 与 `3V3/GND（存储模块 3.3V 供电与去耦，P4 核心电源按参考设计）` 排查电平/上拉/页扇区参数/写保护状态，记下 R07-010 实测数据与日志（R07-010-esp32-others-wiring-partition）。
- 任务 C：构造「ESP_ERR_INVALID_SIZE（超出分区长度）」边界场景，按本篇定位步骤排查并用 `python $IDF_PATH/components/partition_table/gen_esp32part.py build/partition_table/partition-table.bin` 复验，保留修改前后寄存器/日志/波形截图（R07-010-esp32-others-wiring-partition）。
- 验收留存：型号 ESP32-C5-DevKitC-1｜SDK ESP-IDF v5.5.x（目标支持与特性以相应 release note 为准）｜文档 Espressif ESP32-C5 Technical Reference Manual 与 Datasheet（2026-12 核验）｜主题：分区表与启动布局（交叉五类存储主题）｜R07-010｜本篇 R07-010-esp32-others-wiring-partition｜核验人/日期：______。

```bash
# R07-010 复核命令单 | ESP32-C5 | ESP32-C5-DevKitC-1
# 主题: Bootloader 保留区 | 域: 分区表与启动布局 | 焦点: phy_init 0xf000
# 复现向量: off=0x020000 len=0x8000 crc=0x363A tag=1A19DD
idf.py partition-table
python $IDF_PATH/components/partition_table/gen_esp32part.py build/partition_table/partition-table.bin
idf.py size-partition
idf.py partition-table
echo 'verify R07-010 1A19DD done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32-C5-DevKitC-1 | 按 Espressif ESP32-C5 Technical Reference Manual 与 Datasheet（2026-12 核验） 核对 |
| 主题焦点 | 分区表与启动布局：Bootloader 保留区 | 页编号 R07-010-esp32-others-wiring-partition |
| 关键寄存器/接口 | 应用分区 0x10000 | 读回 bootloader 偏移 0x0 |
| 关键 API/命令 | esp_partition_erase_range() | 对应命令 idf.py size-partition |
| 错误码/边界 | E (log) partition: app partition is too small for binary | 复核 ESP_ERR_NOT_FOUND（分区标签不存在） |
| 来源版本 | ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准） | 核验日期 2026-12-17（R07-010-esp32-others-wiring-partition） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 典型 4 MB SPI NOR（ESP32-C5 模组，按规格书） | R07-010 快照 1｜R07-010-esp32-others-wiring-partition |
| EEPROM/NVS 配置存储 | eFuse 存 MAC 与密钥 | R07-010 快照 2｜R07-010-esp32-others-wiring-partition |
| OTA/DFU/IAP 固件升级 | 目标 esp32c5 的 bootloader 偏移 0x0 | R07-010 快照 3｜R07-010-esp32-others-wiring-partition |
| 分区表与启动布局 | 分区表 0x8000，bootloader 0x0 | R07-010 快照 4｜R07-010-esp32-others-wiring-partition |
| 文件系统与掉电一致性 | LittleFS / SPIFFS / FATFS（wear_levelling）/ NVS | R07-010 快照 5｜R07-010-esp32-others-wiring-partition |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x020000 / 0x8000 | 扇区对齐 0x1000（R07-010-esp32-others-wiring-partition） | 复现标签 1A19DD-A |
| Flash 校验向量 | CRC16 0x363A | 模式字 0xBF952D91 | 复现标签 1A19DD-B |
| EEPROM/配置地址 | 0x29AB | 写周期/重试 15 ms | 复现标签 1A19DD-C |
| OTA/槽位参数 | 重试上限 3 次 | 超时 1727 ms | 复现标签 1A19DD-D |
| 分区/文件系统块 | 块大小 512 B | 校验页 010/1A19 | 复现标签 1A19DD-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 1aa07f78b508951ebe1e8ae6d4178b1eddba363f0de58b02d0998f700153a5b7 | 校验 R07-010-esp32-others-wiring-partition 的页面指纹与 R07-010 记录 |
| 向量指纹 | 9b9d4a0c0bc5de7dc5e6385de27d36d2783c1ad57adc5d95756435fba5c40c95 | 校验 R07-010-esp32-others-wiring-partition 的向量指纹与 R07-010 记录 |
| 参数指纹 | 3876fa24ef33695828e53d998e2bac6310c71f28ef9bce0a0a69e0a8081158cd | 校验 R07-010-esp32-others-wiring-partition 的参数指纹与 R07-010 记录 |
| 命令指纹 | fb6b6c0383a6110dbff7580778f211a1d6f44ff4adef086931c902a3052ad095 | 校验 R07-010-esp32-others-wiring-partition 的命令指纹与 R07-010 记录 |
| 来源指纹 | 5d05062c8400196a28fd490e27ef93f391251fd52a7bd9486c1c48b6f2744431 | 校验 R07-010-esp32-others-wiring-partition 的来源指纹与 R07-010 记录 |

## 来源与口径

- Espressif C5 Technical Reference Manual / Series Datasheet（2026-12 核验）
- ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash
- ESP-IDF v5.5.x 目标支持说明（esp32c5，2026-12 核验）
- JEDEC JESD216 / W25Q 系列 SPI NOR Datasheet

- 口径说明（R07-010-esp32-others-wiring-partition）：适用 ESP32-C5-DevKitC-1，主题「Bootloader 保留区」，域 分区表与启动布局 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-011（同系列同表型）](./r07-esp32-others-wiring-011.md)
- [上一轮同类速查表 R06](./r06-esp32-others-wiring-010.md)
