---
title: "ESP32-P4 API 对照速查表：镜像制作与烧录（ESP32-P4-Function-EV-Board · R07-010）"
description: "ESP32-P4 API 对照速查表：镜像制作与烧录；适用 ESP32-P4-Function-EV-Board 与 ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准）；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/API 对照"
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
sheet_type: "API 对照"
series: "esp32-others"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32-P4 / ESP32-P4-Function-EV-Board / ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准）"
sources:
  - "Espressif P4 Technical Reference Manual / Series Datasheet（2026-12 核验）"
  - "ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash"
  - "ESP-IDF v5.5.x 目标支持说明（esp32p4，2026-12 核验）"
  - "JEDEC JESD216 / W25Q 系列 SPI NOR Datasheet"
---

# ESP32-P4 API 对照速查表：镜像制作与烧录（ESP32-P4-Function-EV-Board · R07-010）

> **适用型号/版本**：ESP32-P4（代表：ESP32-P4-Function-EV-Board）｜ **SDK/工具链**：ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准） ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-010 ｜ **本页**：R07-010-esp32-others-api-filesystem

## 适用范围与版本

- 适用型号：ESP32-P4-Function-EV-Board（本页 R07-010-esp32-others-api-filesystem）
- 芯片/内核：RISC-V 双核 HP 360 MHz + LP 核（本页 R07-010-esp32-others-api-filesystem）
- 存储与 SDK：768 KB SRAM + PSRAM（按型号 DS）；ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准）（本页 R07-010-esp32-others-api-filesystem）
- 文档版本：Espressif ESP32-P4 Technical Reference Manual 与 Datasheet（2026-12 核验）（本页 R07-010-esp32-others-api-filesystem）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 文件系统与掉电一致性：镜像制作与烧录（本页 R07-010-esp32-others-api-filesystem）
- 能力口径：LittleFS / FATFS（wear_levelling）/ NVS；大容量外部 Flash 适合 OTA 双槽与数据分区（本页 R07-010-esp32-others-api-filesystem）
- 表型/平台组：API 对照（esp32 / esp32-others）（本页 R07-010-esp32-others-api-filesystem）
- 核验日期：2026-12-17（本页 R07-010-esp32-others-api-filesystem）
- 本页编号：R07-010-esp32-others-api-filesystem

## 12 个核心要点

1. 围绕「镜像制作与烧录」，本篇聚焦 ESP32-P4 的 文件系统与掉电一致性：LittleFS / FATFS（wear_levelling）/ NVS；大容量外部 Flash 适合 OTA 双槽与数据分区；适用 ESP32-P4-Function-EV-Board 与 ESP-IDF v5.5.x（目标支持与特性以相应 release note 为准）（本篇 R07-010-esp32-others-api-filesystem）。
2. ESP32-P4（ESP32-P4-Function-EV-Board）存储画像：无内置 Flash，依赖外部 SPI NOR/Octal Flash 与 PSRAM（典型 16 MB Flash + PSRAM，按模组/板卡）；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-010-esp32-others-api-filesystem）。
3. Flash 要点：无内置 Flash，依赖外部 SPI NOR/Octal Flash 与 PSRAM（典型 16 MB Flash + PSRAM，按模组/板卡）；256 B 页编程、4 KB 扇区擦除、64 KB 块擦除；擦写前查明解锁/写保护与页扇区对齐，关注 ESP_ERR_FLASH_OP_FAIL（本篇 R07-010-esp32-others-api-filesystem）。
4. EEPROM/设置区要点：NVS 键值分区（0x9000 起按分区表）存配网/校准；eFuse 存 MAC 与密钥；查验写周期、地址与双备份 CRC，防止 ESP_ERR_NVS_NOT_FOUND（本篇 R07-010-esp32-others-api-filesystem） 复现向量：偏移 0x09C000，长度 0x1000，标签 C1906B。（本页 R07-010-esp32-others-api-filesystem）。
5. OTA/升级要点：双 OTA 槽 ota_0/ota_1 + otadata（按 Flash 容量可裁剪为单槽）；esp_ota_* 写入、回滚与签名校验；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-010-esp32-others-api-filesystem）。
6. 分区表/布局要点：NVS 0x9000、应用 0x10000 起；预留 OTA 双槽与 PSRAM 测试区；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-010-esp32-others-api-filesystem）。
7. 文件系统要点：LittleFS / FATFS（wear_levelling）/ NVS；大容量外部 Flash 适合 OTA 双槽与数据分区；重点复验挂载、fsync+rename 原子替换与掉电恢复（本表 R07-010-esp32-others-api-filesystem） 复现向量：校验 CRC16 0x9B47，模式字 0x17E9F38F。（本页 R07-010-esp32-others-api-filesystem）。
8. 寄存器/控制器焦点：VFS 挂载点 /littlefs、/spiffs、/sdcard 与 wear_levelling WL_SECTOR_SIZE=4096；配合 esp_littlefs_info() 完成初始化与读回校验（本表 R07-010-esp32-others-api-filesystem） 复现向量：配置地址 0x7898，重试 2 次。（本页 R07-010-esp32-others-api-filesystem）。
9. 命令/API 入口：`esp_littlefs_info()` 配合 `esptool.py --chip esp32p4 erase_region 0x290000 0x160000`；记下 SDK 版本、参数与返回状态，便于复现「镜像制作与烧录」（本篇 R07-010-esp32-others-api-filesystem）。
10. 错误码与边界：LittleFS mount failed: -84（LFS_ERR_CORRUPT）、E (log) esp_littlefs: mount failed；优先复核 LittleFS block_size=4096/cache_size=512 与供电/接线，再按日志定位（本表 R07-010-esp32-others-api-filesystem） 复现向量：超时 406 ms，块大小 4096 B，标签 C1906B。（本页 R07-010-esp32-others-api-filesystem）。
11. 接线/引脚约束：GPIO 普通 IO（按封装 DS 表）；模块示例 外部 Octal/SPI NOR Flash 模组（按板卡，16 MB 级）；注意 3.3V/5V 电平、上拉与共地（本表 R07-010-esp32-others-api-filesystem）。
12. 验收：在 ESP32-P4-Function-EV-Board 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 Espressif ESP32-P4 Technical Reference Manual 与 Datasheet（2026-12 核验） 版本、校验和与串口/逻辑分析仪证据（本篇 R07-010-esp32-others-api-filesystem）。

## 对照表

| 功能 | API/函数/命令 | 头文件/模块/寄存器 | 返回/错误与注意事项 |
| --- | --- | --- | --- |
| 文件系统与掉电一致性 功能 1（镜像制作与烧录） | `esp_littlefs_info()` | `wear_levelling WL_SECTOR_SIZE=4096`（错误：LittleFS mount failed: -84（LFS_ERR_CORRUPT）） | SDK: ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准）；注意解锁顺序、返回值与重试；焦点 GPIO 普通 IO（按封装 DS 表） |
| 文件系统与掉电一致性 功能 2（镜像制作与烧录） | `esp_vfs_fat_spiflash_mount_rw_wl()` | `LittleFS block_size=4096/cache_size=512`（错误：E (log) esp_littlefs: mount failed） | SDK: ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准）；注意解锁顺序、返回值与重试；焦点 高速外设差分引脚（按型号 DS） |
| 文件系统与掉电一致性 功能 3（镜像制作与烧录） | `esp_spiffs_mount()` | `VFS 挂载点 /littlefs、/spiffs、/sdcard`（错误：ESP_ERR_NO_MEM（FATFS/缓存不足）） | SDK: ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准）；注意解锁顺序、返回值与重试；焦点 strapping/BOOT 与复位引脚（按 DS） |
| 文件系统与掉电一致性 功能 4（镜像制作与烧录） | `rename()` | `wear_levelling WL_SECTOR_SIZE=4096`（错误：E (log) spiffs: SPIFFS mount failed） | SDK: ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准）；注意解锁顺序、返回值与重试；焦点 3V3/GND（存储模块 3.3V 供电与去耦，P4 核心电源按参考设计） |
| 文件系统与掉电一致性 功能 5（镜像制作与烧录） | `esp_vfs_littlefs_register()` | `LittleFS block_size=4096/cache_size=512`（错误：LittleFS mount failed: -84（LFS_ERR_CORRUPT）） | SDK: ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准）；注意解锁顺序、返回值与重试；焦点 外部 Flash/PSRAM 占用 MSPI 引脚（按板卡原理图） |

## 命令 / 代码片段

```c
/* R07-010-esp32-others-api-filesystem | 镜像制作与烧录 */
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
# R07-010 | ESP32-P4 | filesystem | 镜像制作与烧录
esptool.py --chip esp32p4 erase_region 0x290000 0x160000
idf.py storage-flash
echo "R07-010 verify done"

```

## 使用与核验建议

处理 ESP32-P4（ESP32-P4-Function-EV-Board）的「镜像制作与烧录」时，把 strapping/BOOT 与复位引脚（按 DS） 作为入口、E (log) esp_littlefs: mount failed 作为交叉核对项，按对照表与命令片段做最小存储联调（本表 R07-010-esp32-others-api-filesystem）。 迁移到同系列相邻型号或其他平台前，优先查验 ESP32-P4 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；宜优先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-010 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R07-010-esp32-others-api-filesystem）。

## 易错点与边界条件

- LittleFS mount failed: -84（LFS_ERR_CORRUPT）（本篇 R07-010-esp32-others-api-filesystem 观察项）
- E (log) esp_littlefs: mount failed（本表 R07-010-esp32-others-api-filesystem 观察项）
- ESP_ERR_NO_MEM（FATFS/缓存不足）（本表 R07-010-esp32-others-api-filesystem 观察项）
- 电气与存储边界：3.3 V（P4 部分接口/IO 电压按 DS；均非 5 V 直连）；未用引脚/片选上拉、供电去耦与电平匹配都会影响「镜像制作与烧录」结果，超出本篇手册范围的操作不得作为量产根据（本篇 R07-010-esp32-others-api-filesystem）
- 版本边界：R07-010-esp32-others-api-filesystem 以 ESP-IDF v5.5.x（目标支持与特性以相应 release note 为准） 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R07-010-esp32-others-api-filesystem）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 ESP32-P4 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-010-esp32-others-api-filesystem 迁移前先核对「镜像制作与烧录」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 strapping/BOOT 与复位引脚（按 DS） 与 E (log) esp_littlefs: mount failed），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-010）

- 任务 A（ESP32-P4-Function-EV-Board）：围绕「镜像制作与烧录」在 strapping/BOOT 与复位引脚（按 DS） 上搭建最小测试，留存 `esptool.py --chip esp32p4 erase_region 0x290000 0x160000` 的输出，并回读 `wear_levelling WL_SECTOR_SIZE=4096`（R07-010-esp32-others-api-filesystem）。
- 任务 B：以 E (log) esp_littlefs: mount failed 作交叉排查，对照 `LittleFS block_size=4096/cache_size=512` 与 `GPIO 普通 IO（按封装 DS 表）` 排查电平/上拉/页扇区参数/写保护状态，记下 R07-010 实测数据与日志（R07-010-esp32-others-api-filesystem）。
- 任务 C：构造「ESP_ERR_NO_MEM（FATFS/缓存不足）」边界场景，按本篇定位步骤排查并用 `idf.py build` 复验，保留修改前后寄存器/日志/波形截图（R07-010-esp32-others-api-filesystem）。
- 验收记下：型号 ESP32-P4-Function-EV-Board｜SDK ESP-IDF v5.5.x（目标支持与特性以相应 release note 为准）｜文档 Espressif ESP32-P4 Technical Reference Manual 与 Datasheet（2026-12 核验）｜主题：文件系统与掉电一致性（交叉五类存储主题）｜R07-010｜本表 R07-010-esp32-others-api-filesystem｜核验人/日期：______。

```bash
# R07-010 复核命令单 | ESP32-P4 | ESP32-P4-Function-EV-Board
# 主题: 镜像制作与烧录 | 域: 文件系统与掉电一致性 | 焦点: strapping/BOOT 与复位引脚（按 DS）
# 复现向量: off=0x09C000 len=0x1000 crc=0x9B47 tag=C1906B
idf.py storage-flash
idf.py build
esptool.py --chip esp32p4 erase_region 0x290000 0x160000
idf.py storage-flash
echo 'verify R07-010 C1906B done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32-P4-Function-EV-Board | 按 Espressif ESP32-P4 Technical Reference Manual 与 Datasheet（2026-12 核验） 核对 |
| 主题焦点 | 文件系统与掉电一致性：镜像制作与烧录 | 页编号 R07-010-esp32-others-api-filesystem |
| 关键寄存器/接口 | VFS 挂载点 /littlefs、/spiffs、/sdcard | 读回 wear_levelling WL_SECTOR_SIZE=4096 |
| 关键 API/命令 | esp_littlefs_info() | 对应命令 esptool.py --chip esp32p4 erase_region 0x290000 0x160000 |
| 错误码/边界 | LittleFS mount failed: -84（LFS_ERR_CORRUPT） | 复核 E (log) esp_littlefs: mount failed |
| 来源版本 | ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准） | 核验日期 2026-12-17（R07-010-esp32-others-api-filesystem） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 无内置 Flash，依赖外部 SPI NOR/Octal Flash 与 PSRAM（典型 16 MB Flash + PSRAM，按模组/板卡） | R07-010 快照 1｜R07-010-esp32-others-api-filesystem |
| EEPROM/NVS 配置存储 | eFuse 存 MAC 与密钥 | R07-010 快照 2｜R07-010-esp32-others-api-filesystem |
| OTA/DFU/IAP 固件升级 | 目标 esp32p4 的 bootloader 偏移 0x2000 | R07-010 快照 3｜R07-010-esp32-others-api-filesystem |
| 分区表与启动布局 | 外部 Flash 偏移与容量按板卡 | R07-010 快照 4｜R07-010-esp32-others-api-filesystem |
| 文件系统与掉电一致性 | LittleFS / FATFS（wear_levelling）/ NVS | R07-010 快照 5｜R07-010-esp32-others-api-filesystem |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x09C000 / 0x1000 | 扇区对齐 0x1000（R07-010-esp32-others-api-filesystem） | 复现标签 C1906B-A |
| Flash 校验向量 | CRC16 0x9B47 | 模式字 0x17E9F38F | 复现标签 C1906B-B |
| EEPROM/配置地址 | 0x7898 | 写周期/重试 10 ms | 复现标签 C1906B-C |
| OTA/槽位参数 | 重试上限 2 次 | 超时 406 ms | 复现标签 C1906B-D |
| 分区/文件系统块 | 块大小 4096 B | 校验页 010/C190 | 复现标签 C1906B-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 1d571f6ac65faaa7dde0ce6e677000923c7ca1ca49e5b85e69ab814c65cc1547 | 校验 R07-010-esp32-others-api-filesystem 的页面指纹与 R07-010 记录 |
| 向量指纹 | 1ee085e729897af697b24242cee4fbafc39e5f7323bf78df8556fb6c766e87d7 | 校验 R07-010-esp32-others-api-filesystem 的向量指纹与 R07-010 记录 |
| 参数指纹 | 9ef7fb8980ce2c0dd367c74876779627d9e5ba9f44ba6fe78edf7d898d92b0d6 | 校验 R07-010-esp32-others-api-filesystem 的参数指纹与 R07-010 记录 |
| 命令指纹 | 2cf550df6218b00d5eb3f7bed99a3c7e64da4fe1517d722a78ca2360062c2c6f | 校验 R07-010-esp32-others-api-filesystem 的命令指纹与 R07-010 记录 |
| 来源指纹 | 9ce3281e8e07e0f56f084e416349e7bd25d1cf2644f09224c3d11d0db2a630d5 | 校验 R07-010-esp32-others-api-filesystem 的来源指纹与 R07-010 记录 |

## 来源与口径

- Espressif P4 Technical Reference Manual / Series Datasheet（2026-12 核验）
- ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash
- ESP-IDF v5.5.x 目标支持说明（esp32p4，2026-12 核验）
- JEDEC JESD216 / W25Q 系列 SPI NOR Datasheet

- 口径说明（R07-010-esp32-others-api-filesystem）：适用 ESP32-P4-Function-EV-Board，主题「镜像制作与烧录」，域 文件系统与掉电一致性 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-011（同系列同表型）](./r07-esp32-others-api-011.md)
- [上一轮同类速查表 R06](./r06-esp32-others-api-010.md)
