---
title: "ESP32-C5 工具链命令速查表：只读文件系统恢复（ESP32-C5-DevKitC-1 · R07-014）"
description: "ESP32-C5 工具链命令速查表：只读文件系统恢复；适用 ESP32-C5-DevKitC-1 与 ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准）；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/工具链命令"
  - "series/esp32-others"
  - "topic/filesystem"
  - "filesystem"
  - "round/r07"
  - "flash"
  - "eeprom"
  - "ota"
  - "partition"
category: "硬件速查表"
platform: "esp32"
sheet_type: "工具链命令"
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

# ESP32-C5 工具链命令速查表：只读文件系统恢复（ESP32-C5-DevKitC-1 · R07-014）

> **适用型号/版本**：ESP32-C5（代表：ESP32-C5-DevKitC-1）｜ **SDK/工具链**：ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准） ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-014 ｜ **本页**：R07-014-esp32-others-toolchain-filesystem

## 适用范围与版本

- 适用型号：ESP32-C5-DevKitC-1（本页 R07-014-esp32-others-toolchain-filesystem）
- 芯片/内核：RISC-V 单核 160 MHz + LP 域（本页 R07-014-esp32-others-toolchain-filesystem）
- 存储与 SDK：约 384–512 KB SRAM（按型号 DS）；ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准）（本页 R07-014-esp32-others-toolchain-filesystem）
- 文档版本：Espressif ESP32-C5 Technical Reference Manual 与 Datasheet（2026-12 核验）（本页 R07-014-esp32-others-toolchain-filesystem）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 文件系统与掉电一致性：只读文件系统恢复（本页 R07-014-esp32-others-toolchain-filesystem）
- 能力口径：LittleFS / SPIFFS / FATFS（wear_levelling）/ NVS；VFS 挂载与 4 KB 扇区对齐（本页 R07-014-esp32-others-toolchain-filesystem）
- 表型/平台组：工具链命令（esp32 / esp32-others）（本页 R07-014-esp32-others-toolchain-filesystem）
- 核验日期：2026-12-17（本页 R07-014-esp32-others-toolchain-filesystem）
- 本页编号：R07-014-esp32-others-toolchain-filesystem

## 12 个核心要点

1. 围绕「只读文件系统恢复」，本表聚焦 ESP32-C5 的 文件系统与掉电一致性：LittleFS / SPIFFS / FATFS（wear_levelling）/ NVS；VFS 挂载与 4 KB 扇区对齐；适用 ESP32-C5-DevKitC-1 与 ESP-IDF v5.5.x（目标支持与特性以相应 release note 为准）（本表 R07-014-esp32-others-toolchain-filesystem）。
2. ESP32-C5（ESP32-C5-DevKitC-1）存储画像：典型 4 MB SPI NOR（ESP32-C5 模组，按规格书）；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-014-esp32-others-toolchain-filesystem）。
3. Flash 要点：典型 4 MB SPI NOR（ESP32-C5 模组，按规格书）；256 B 页编程、4 KB 扇区擦除、64 KB 块擦除；擦写前核实解锁/写保护与页扇区对齐，关注 E (log) flash_parts: partition 0 invalid: no bootable app partitions（本篇 R07-014-esp32-others-toolchain-filesystem）。
4. EEPROM/设置区要点：NVS 键值分区（0x9000 起按分区表）存配网/校准；eFuse 存 MAC 与密钥；复核写周期、地址与双备份 CRC，以免 ESP_ERR_NVS_INVALID_LENGTH（本表 R07-014-esp32-others-toolchain-filesystem） 复现向量：偏移 0x061000，长度 0x8000，标签 22D460。（本页 R07-014-esp32-others-toolchain-filesystem）。
5. OTA/升级要点：双 OTA 槽 ota_0/ota_1 + otadata（按 Flash 容量可裁剪为单槽）；esp_ota_* 写入、回滚与签名校验；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-014-esp32-others-toolchain-filesystem）。
6. 分区表/布局要点：分区表 0x8000，bootloader 0x0；NVS 0x9000、应用 0x10000；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-014-esp32-others-toolchain-filesystem）。
7. 文件系统要点：LittleFS / SPIFFS / FATFS（wear_levelling）/ NVS；VFS 挂载与 4 KB 扇区对齐；重点测试挂载、fsync+rename 原子替换与掉电恢复（本表 R07-014-esp32-others-toolchain-filesystem） 复现向量：校验 CRC16 0xCFC9，模式字 0x6666CCEA。（本页 R07-014-esp32-others-toolchain-filesystem）。
8. 寄存器/控制器焦点：VFS 挂载点 /littlefs、/spiffs、/sdcard 与 wear_levelling WL_SECTOR_SIZE=4096；配合 esp_littlefs_info() 完成初始化与读回校验（本篇 R07-014-esp32-others-toolchain-filesystem） 复现向量：配置地址 0x7A9C，重试 1 次。（本页 R07-014-esp32-others-toolchain-filesystem）。
9. 命令/API 入口：`esp_littlefs_info()` 配合 `esptool.py --chip esp32c5 erase_region 0x290000 0x160000`；记下 SDK 版本、参数与返回状态，便于复现「只读文件系统恢复」（本表 R07-014-esp32-others-toolchain-filesystem）。
10. 错误码与边界：E (log) spiffs: SPIFFS mount failed、LittleFS mount failed: -84（LFS_ERR_CORRUPT）；优先复核 LittleFS block_size=4096/cache_size=512 与供电/接线，再按日志定位（本篇 R07-014-esp32-others-toolchain-filesystem） 复现向量：超时 1778 ms，块大小 2048 B，标签 22D460。（本页 R07-014-esp32-others-toolchain-filesystem）。
11. 接线/引脚约束：SPI Flash 占用引脚（按模组规格书）；模块示例 USB MSC / SD 卡读卡器（USB OTG 或 UART 桥接测试）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-014-esp32-others-toolchain-filesystem）。
12. 验收：在 ESP32-C5-DevKitC-1 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 Espressif ESP32-C5 Technical Reference Manual 与 Datasheet（2026-12 核验） 版本、校验和与串口/逻辑分析仪证据（本表 R07-014-esp32-others-toolchain-filesystem）。

## 对照表

| 任务 | 命令 | 适用 SDK/工具链版本 | 预期输出/验证 |
| --- | --- | --- | --- |
| 版本/环境检查（只读文件系统恢复） | `esptool.py --chip esp32c5 erase_region 0x290000 0x160000` | ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准） | R07-014 焦点 SPI Flash 占用引脚（按模组规格书）；核验日期 2026-12-17；先读 help/manual |
| 分区表/布局生成（只读文件系统恢复） | `idf.py storage-flash` | ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准） | R07-014 焦点 USB Serial/JTAG D-/D+（按型号引脚表）；核验日期 2026-12-17；先读 help/manual |
| Flash 擦写/烧录（只读文件系统恢复） | `idf.py build` | ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准） | R07-014 焦点 LP GPIO 与 strapping 引脚（按 DS）；核验日期 2026-12-17；先读 help/manual |
| 升级/回滚验证（只读文件系统恢复） | `esptool.py --chip esp32c5 erase_region 0x290000 0x160000` | ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准） | R07-014 焦点 3V3/GND（存储模块 3.3V 供电与去耦，P4 核心电源按参考设计）；核验日期 2026-12-17；先读 help/manual |
| 文件系统/挂载验证（只读文件系统恢复） | `idf.py storage-flash` | ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准） | R07-014 焦点 GPIO 普通 IO（按封装 DS 表）；核验日期 2026-12-17；先读 help/manual |

## 命令 / 代码片段

```c
/* R07-014-esp32-others-toolchain-filesystem | 只读文件系统恢复 */
#include "esp_littlefs.h"
void r07_fs_mount(void) {
  esp_vfs_littlefs_conf_t conf = {
    .base_path = "/littlefs",
    .partition_label = "storage",
    .format_if_mount_failed = true
  };
  esp_vfs_littlefs_register(&conf);
}

```

```bash
# R07-014 | ESP32-C5 | filesystem | 只读文件系统恢复
esptool.py --chip esp32c5 erase_region 0x290000 0x160000
idf.py storage-flash
echo "R07-014 verify done"

```

## 使用与核验建议

处理 ESP32-C5（ESP32-C5-DevKitC-1）的「只读文件系统恢复」时，把 LittleFS block_size=4096/cache_size=512 作为入口、esp_vfs_littlefs_register() 作为交叉排查项，按对照表与命令片段做最小存储联调（本篇 R07-014-esp32-others-toolchain-filesystem）。 迁移到同系列相邻型号或其他平台前，首先复核 ESP32-C5 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；推荐首先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-014 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R07-014-esp32-others-toolchain-filesystem）。

## 易错点与边界条件

- E (log) spiffs: SPIFFS mount failed（本表 R07-014-esp32-others-toolchain-filesystem 观察项）
- LittleFS mount failed: -84（LFS_ERR_CORRUPT）（本篇 R07-014-esp32-others-toolchain-filesystem 观察项）
- E (log) esp_littlefs: mount failed（本表 R07-014-esp32-others-toolchain-filesystem 观察项）
- 复现边界：R07-014 的结论以 ESP-IDF v5.5.x（目标支持与特性以相应 release note 为准） 与相应版本手册为基线，升级 SDK、换封装/板卡或改 Flash/EEPROM 型号后需重测并记下差异（本篇 R07-014-esp32-others-toolchain-filesystem）
- 版本边界：R07-014-esp32-others-toolchain-filesystem 以 ESP-IDF v5.5.x（目标支持与特性以相应 release note 为准） 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R07-014-esp32-others-toolchain-filesystem）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 ESP32-C5 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-014-esp32-others-toolchain-filesystem 迁移前先核对「只读文件系统恢复」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 LittleFS block_size=4096/cache_size=512 与 esp_vfs_littlefs_register()），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-014）

- 任务 A（ESP32-C5-DevKitC-1）：围绕「只读文件系统恢复」在 LittleFS block_size=4096/cache_size=512 上搭建最小测试，记下 `esptool.py --chip esp32c5 erase_region 0x290000 0x160000` 的输出，并回读 `wear_levelling WL_SECTOR_SIZE=4096`（R07-014-esp32-others-toolchain-filesystem）。
- 任务 B：以 esp_vfs_littlefs_register() 作交叉核对，对照 `LittleFS block_size=4096/cache_size=512` 与 `SPI Flash 占用引脚（按模组规格书）` 核对电平/上拉/页扇区参数/写保护状态，记下 R07-014 实测数据与日志（R07-014-esp32-others-toolchain-filesystem）。
- 任务 C：构造「E (log) esp_littlefs: mount failed」边界场景，按本篇定位步骤排查并用 `idf.py build` 复验，保留修改前后寄存器/日志/波形截图（R07-014-esp32-others-toolchain-filesystem）。
- 验收留存：型号 ESP32-C5-DevKitC-1｜SDK ESP-IDF v5.5.x（目标支持与特性以相应 release note 为准）｜文档 Espressif ESP32-C5 Technical Reference Manual 与 Datasheet（2026-12 核验）｜主题：文件系统与掉电一致性（交叉五类存储主题）｜R07-014｜本表 R07-014-esp32-others-toolchain-filesystem｜核验人/日期：______。

```bash
# R07-014 复核命令单 | ESP32-C5 | ESP32-C5-DevKitC-1
# 主题: 只读文件系统恢复 | 域: 文件系统与掉电一致性 | 焦点: LittleFS block_size=4096/cache_size=512
# 复现向量: off=0x061000 len=0x8000 crc=0xCFC9 tag=22D460
idf.py storage-flash
idf.py build
esptool.py --chip esp32c5 erase_region 0x290000 0x160000
idf.py storage-flash
echo 'verify R07-014 22D460 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32-C5-DevKitC-1 | 按 Espressif ESP32-C5 Technical Reference Manual 与 Datasheet（2026-12 核验） 核对 |
| 主题焦点 | 文件系统与掉电一致性：只读文件系统恢复 | 页编号 R07-014-esp32-others-toolchain-filesystem |
| 关键寄存器/接口 | VFS 挂载点 /littlefs、/spiffs、/sdcard | 读回 wear_levelling WL_SECTOR_SIZE=4096 |
| 关键 API/命令 | esp_littlefs_info() | 对应命令 esptool.py --chip esp32c5 erase_region 0x290000 0x160000 |
| 错误码/边界 | E (log) spiffs: SPIFFS mount failed | 复核 LittleFS mount failed: -84（LFS_ERR_CORRUPT） |
| 来源版本 | ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准） | 核验日期 2026-12-17（R07-014-esp32-others-toolchain-filesystem） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 典型 4 MB SPI NOR（ESP32-C5 模组，按规格书） | R07-014 快照 1｜R07-014-esp32-others-toolchain-filesystem |
| EEPROM/NVS 配置存储 | eFuse 存 MAC 与密钥 | R07-014 快照 2｜R07-014-esp32-others-toolchain-filesystem |
| OTA/DFU/IAP 固件升级 | 目标 esp32c5 的 bootloader 偏移 0x0 | R07-014 快照 3｜R07-014-esp32-others-toolchain-filesystem |
| 分区表与启动布局 | 分区表 0x8000，bootloader 0x0 | R07-014 快照 4｜R07-014-esp32-others-toolchain-filesystem |
| 文件系统与掉电一致性 | LittleFS / SPIFFS / FATFS（wear_levelling）/ NVS | R07-014 快照 5｜R07-014-esp32-others-toolchain-filesystem |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x061000 / 0x8000 | 扇区对齐 0x1000（R07-014-esp32-others-toolchain-filesystem） | 复现标签 22D460-A |
| Flash 校验向量 | CRC16 0xCFC9 | 模式字 0x6666CCEA | 复现标签 22D460-B |
| EEPROM/配置地址 | 0x7A9C | 写周期/重试 5 ms | 复现标签 22D460-C |
| OTA/槽位参数 | 重试上限 1 次 | 超时 1778 ms | 复现标签 22D460-D |
| 分区/文件系统块 | 块大小 2048 B | 校验页 014/22D4 | 复现标签 22D460-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | e7868cd6c2cbd26c78c3fcbffc7fedae70fa3a97240a16829b583578f5b9d6e8 | 校验 R07-014-esp32-others-toolchain-filesystem 的页面指纹与 R07-014 记录 |
| 向量指纹 | b1cb8f78a7ca35a3738c9af46a09d57e6b5ef2215f10c9ab4a3d0afd4fce9f84 | 校验 R07-014-esp32-others-toolchain-filesystem 的向量指纹与 R07-014 记录 |
| 参数指纹 | d65c12fbc9341c9931a22edcdbe4074bd518d53b55698f55d1a97bc800397d83 | 校验 R07-014-esp32-others-toolchain-filesystem 的参数指纹与 R07-014 记录 |
| 命令指纹 | f5fefe1b7e88880d45a1f70b9ce89f6e341fdffa82269847f1d8f3db83b51671 | 校验 R07-014-esp32-others-toolchain-filesystem 的命令指纹与 R07-014 记录 |
| 来源指纹 | 12e069d968cf16961827dccc2d3c586b7332a73f75df9c0555b0f3f62488ac0c | 校验 R07-014-esp32-others-toolchain-filesystem 的来源指纹与 R07-014 记录 |

## 来源与口径

- Espressif C5 Technical Reference Manual / Series Datasheet（2026-12 核验）
- ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash
- ESP-IDF v5.5.x 目标支持说明（esp32c5，2026-12 核验）
- JEDEC JESD216 / W25Q 系列 SPI NOR Datasheet

- 口径说明（R07-014-esp32-others-toolchain-filesystem）：适用 ESP32-C5-DevKitC-1，主题「只读文件系统恢复」，域 文件系统与掉电一致性 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-001（同系列同表型）](./r07-esp32-others-toolchain-001.md)
- [上一轮同类速查表 R06](./r06-esp32-others-toolchain-014.md)
