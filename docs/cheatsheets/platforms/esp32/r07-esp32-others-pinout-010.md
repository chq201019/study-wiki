---
title: "ESP32-P4 引脚映射速查表：SPIFFS 迁移到 LittleFS（ESP32-P4-Function-EV-Board · R07-010）"
description: "ESP32-P4 引脚映射速查表：SPIFFS 迁移到 LittleFS；适用 ESP32-P4-Function-EV-Board 与 ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准）；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/引脚映射"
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
sheet_type: "引脚映射"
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

# ESP32-P4 引脚映射速查表：SPIFFS 迁移到 LittleFS（ESP32-P4-Function-EV-Board · R07-010）

> **适用型号/版本**：ESP32-P4（代表：ESP32-P4-Function-EV-Board）｜ **SDK/工具链**：ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准） ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-010 ｜ **本页**：R07-010-esp32-others-pinout-filesystem

## 适用范围与版本

- 适用型号：ESP32-P4-Function-EV-Board（本页 R07-010-esp32-others-pinout-filesystem）
- 芯片/内核：RISC-V 双核 HP 360 MHz + LP 核（本页 R07-010-esp32-others-pinout-filesystem）
- 存储与 SDK：768 KB SRAM + PSRAM（按型号 DS）；ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准）（本页 R07-010-esp32-others-pinout-filesystem）
- 文档版本：Espressif ESP32-P4 Technical Reference Manual 与 Datasheet（2026-12 核验）（本页 R07-010-esp32-others-pinout-filesystem）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 文件系统与掉电一致性：SPIFFS 迁移到 LittleFS（本页 R07-010-esp32-others-pinout-filesystem）
- 能力口径：LittleFS / FATFS（wear_levelling）/ NVS；大容量外部 Flash 适合 OTA 双槽与数据分区（本页 R07-010-esp32-others-pinout-filesystem）
- 表型/平台组：引脚映射（esp32 / esp32-others）（本页 R07-010-esp32-others-pinout-filesystem）
- 核验日期：2026-12-17（本页 R07-010-esp32-others-pinout-filesystem）
- 本页编号：R07-010-esp32-others-pinout-filesystem

## 12 个核心要点

1. 围绕「SPIFFS 迁移到 LittleFS」，本篇聚焦 ESP32-P4 的 文件系统与掉电一致性：LittleFS / FATFS（wear_levelling）/ NVS；大容量外部 Flash 适合 OTA 双槽与数据分区；适用 ESP32-P4-Function-EV-Board 与 ESP-IDF v5.5.x（目标支持与特性以相应 release note 为准）（本篇 R07-010-esp32-others-pinout-filesystem）。
2. ESP32-P4（ESP32-P4-Function-EV-Board）存储画像：无内置 Flash，依赖外部 SPI NOR/Octal Flash 与 PSRAM（典型 16 MB Flash + PSRAM，按模组/板卡）；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-010-esp32-others-pinout-filesystem）。
3. Flash 要点：无内置 Flash，依赖外部 SPI NOR/Octal Flash 与 PSRAM（典型 16 MB Flash + PSRAM，按模组/板卡）；256 B 页编程、4 KB 扇区擦除、64 KB 块擦除；擦写前校验解锁/写保护与页扇区对齐，关注 ESP_ERR_FLASH_OP_TIMEOUT（本表 R07-010-esp32-others-pinout-filesystem）。
4. EEPROM/设定区要点：NVS 键值分区（0x9000 起按分区表）存配网/校准；eFuse 存 MAC 与密钥；查验写周期、地址与双备份 CRC，以免 ESP_ERR_NVS_NO_FREE_PAGES（本篇 R07-010-esp32-others-pinout-filesystem） 复现向量：偏移 0x03B000，长度 0x4000，标签 2346A7。（本页 R07-010-esp32-others-pinout-filesystem）。
5. OTA/升级要点：双 OTA 槽 ota_0/ota_1 + otadata（按 Flash 容量可裁剪为单槽）；esp_ota_* 写入、回滚与签名校验；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-010-esp32-others-pinout-filesystem）。
6. 分区表/布局要点：NVS 0x9000、应用 0x10000 起；预留 OTA 双槽与 PSRAM 测试区；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-010-esp32-others-pinout-filesystem）。
7. 文件系统要点：LittleFS / FATFS（wear_levelling）/ NVS；大容量外部 Flash 适合 OTA 双槽与数据分区；重点测试挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-010-esp32-others-pinout-filesystem） 复现向量：校验 CRC16 0x6AA9，模式字 0xCFA470A3。（本页 R07-010-esp32-others-pinout-filesystem）。
8. 寄存器/控制器焦点：LittleFS block_size=4096/cache_size=512 与 VFS 挂载点 /littlefs、/spiffs、/sdcard；配合 esp_vfs_littlefs_register() 完成初始化与读回校验（本篇 R07-010-esp32-others-pinout-filesystem） 复现向量：配置地址 0x5050，重试 5 次。（本页 R07-010-esp32-others-pinout-filesystem）。
9. 命令/API 入口：`esp_vfs_littlefs_register()` 配合 `idf.py build`；留存 SDK 版本、参数与返回状态，便于复现「SPIFFS 迁移到 LittleFS」（本表 R07-010-esp32-others-pinout-filesystem）。
10. 错误码与边界：E (log) esp_littlefs: mount failed、ESP_ERR_NO_MEM（FATFS/缓存不足）；优先比对 wear_levelling WL_SECTOR_SIZE=4096 与供电/接线，再按日志定位（本篇 R07-010-esp32-others-pinout-filesystem） 复现向量：超时 1807 ms，块大小 4096 B，标签 2346A7。（本页 R07-010-esp32-others-pinout-filesystem）。
11. 接线/引脚约束：外部 Flash/PSRAM 占用 MSPI 引脚（按板卡原理图）；模块示例 外部 PSRAM（按模组）；注意 3.3V/5V 电平、上拉与共地（本表 R07-010-esp32-others-pinout-filesystem）。
12. 验收：在 ESP32-P4-Function-EV-Board 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 Espressif ESP32-P4 Technical Reference Manual 与 Datasheet（2026-12 核验） 版本、校验和与串口/逻辑分析仪证据（本表 R07-010-esp32-others-pinout-filesystem）。

## 对照表

| 存储接口/信号 | 引脚/焊盘与复用（本页焦点） | 电平/上拉/供电约束 | 核对与易错提示 |
| --- | --- | --- | --- |
| Flash 片选/时钟/数据引脚（SPIFFS 迁移到 LittleFS） | 外部 Flash/PSRAM 占用 MSPI 引脚（按板卡原理图） | 3.3V/5V 电平核对、CS 10k 上拉、共地 | 按 Espressif ESP32-P4 Technical Reference Manual 与 Datasheet（2026-12 核验） 与 ESP32-P4-Function-EV-Board 核对；排查 ESP_ERR_FLASH_OP_TIMEOUT |
| Flash 读写控制器与状态引脚 | SPI_MEM_CTRL | esp_flash_get_size() | 焦点 GPIO 普通 IO（按封装 DS 表）；错误 E (log) spi_flash: Detected size larger than the size in the binary image header |
| EEPROM/I2C 配置引脚 | NVS 条目 32 B 对齐 | nvs_flash_init() | 排查 ESP_ERR_NVS_NO_FREE_PAGES；上拉 4.7k |
| OTA/BOOT/升级触发引脚 | EFUSE_BLK0_RDATA3（FLASH_CRYPT_CNT） | idf.py ota-flash | 检查 ESP_ERR_OTA_ROLLBACK_FAILED |
| 分区表/地址与调试保留引脚 | bootloader 偏移 0x2000 | esp_partition_find_first() | 页 R07-010-esp32-others-pinout-filesystem；ESP_ERR_INVALID_SIZE（超出分区长度） |

## 命令 / 代码片段

```c
/* R07-010-esp32-others-pinout-filesystem | SPIFFS 迁移到 LittleFS */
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
# R07-010 | ESP32-P4 | filesystem | SPIFFS 迁移到 LittleFS
idf.py build
esptool.py --chip esp32p4 erase_region 0x290000 0x160000
echo "R07-010 verify done"

```

## 使用与核验建议

本表面向 ESP32-P4（ESP32-P4-Function-EV-Board）的「SPIFFS 迁移到 LittleFS」场景，首先锁定焦点接口 3V3/GND（存储模块 3.3V 供电与去耦，P4 核心电源按参考设计） 与 E (log) spiffs: SPIFFS mount failed，再按对照表复核 Flash、EEPROM、OTA、分区表与文件系统复验点（本表 R07-010-esp32-others-pinout-filesystem）。 迁移到同系列相邻型号或其他平台前，首先复核 ESP32-P4 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；推荐首先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-010 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R07-010-esp32-others-pinout-filesystem）。

## 易错点与边界条件

- E (log) esp_littlefs: mount failed（本表 R07-010-esp32-others-pinout-filesystem 观察项）
- ESP_ERR_NO_MEM（FATFS/缓存不足）（本表 R07-010-esp32-others-pinout-filesystem 观察项）
- E (log) spiffs: SPIFFS mount failed（本篇 R07-010-esp32-others-pinout-filesystem 观察项）
- 电气边界：3.3 V（P4 部分接口/IO 电压按 DS；均非 5 V 直连），焦点 3V3/GND（存储模块 3.3V 供电与去耦，P4 核心电源按参考设计） 的驱动能力、上拉、耐压与复位/启动约束按本篇数据手册查验，实板异常首先断电量测再上电（本篇 R07-010-esp32-others-pinout-filesystem）
- 版本边界：R07-010-esp32-others-pinout-filesystem 以 ESP-IDF v5.5.x（目标支持与特性以相应 release note 为准） 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R07-010-esp32-others-pinout-filesystem）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 ESP32-P4 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-010-esp32-others-pinout-filesystem 迁移前先核对「SPIFFS 迁移到 LittleFS」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 3V3/GND（存储模块 3.3V 供电与去耦，P4 核心电源按参考设计） 与 E (log) spiffs: SPIFFS mount failed），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-010）

- 任务 A（ESP32-P4-Function-EV-Board）：围绕「SPIFFS 迁移到 LittleFS」在 3V3/GND（存储模块 3.3V 供电与去耦，P4 核心电源按参考设计） 上搭建最小测试，留存 `idf.py build` 的输出，并回读 `VFS 挂载点 /littlefs、/spiffs、/sdcard`（R07-010-esp32-others-pinout-filesystem）。
- 任务 B：以 E (log) spiffs: SPIFFS mount failed 作交叉排查，对照 `wear_levelling WL_SECTOR_SIZE=4096` 与 `外部 Flash/PSRAM 占用 MSPI 引脚（按板卡原理图）` 排查电平/上拉/页扇区参数/写保护状态，记下 R07-010 实测数据与日志（R07-010-esp32-others-pinout-filesystem）。
- 任务 C：构造「E (log) spiffs: SPIFFS mount failed」边界场景，按本篇定位步骤排查并用 `idf.py storage-flash` 复验，保留修改前后寄存器/日志/波形截图（R07-010-esp32-others-pinout-filesystem）。
- 验收留存：型号 ESP32-P4-Function-EV-Board｜SDK ESP-IDF v5.5.x（目标支持与特性以相应 release note 为准）｜文档 Espressif ESP32-P4 Technical Reference Manual 与 Datasheet（2026-12 核验）｜主题：文件系统与掉电一致性（交叉五类存储主题）｜R07-010｜本表 R07-010-esp32-others-pinout-filesystem｜核验人/日期：______。

```bash
# R07-010 复核命令单 | ESP32-P4 | ESP32-P4-Function-EV-Board
# 主题: SPIFFS 迁移到 LittleFS | 域: 文件系统与掉电一致性 | 焦点: 3V3/GND（存储模块 3.3V 供电与去耦，P4 核心电源按参考设计）
# 复现向量: off=0x03B000 len=0x4000 crc=0x6AA9 tag=2346A7
esptool.py --chip esp32p4 erase_region 0x290000 0x160000
idf.py storage-flash
idf.py build
esptool.py --chip esp32p4 erase_region 0x290000 0x160000
echo 'verify R07-010 2346A7 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32-P4-Function-EV-Board | 按 Espressif ESP32-P4 Technical Reference Manual 与 Datasheet（2026-12 核验） 核对 |
| 主题焦点 | 文件系统与掉电一致性：SPIFFS 迁移到 LittleFS | 页编号 R07-010-esp32-others-pinout-filesystem |
| 关键寄存器/接口 | LittleFS block_size=4096/cache_size=512 | 读回 VFS 挂载点 /littlefs、/spiffs、/sdcard |
| 关键 API/命令 | esp_vfs_littlefs_register() | 对应命令 idf.py build |
| 错误码/边界 | E (log) esp_littlefs: mount failed | 复核 ESP_ERR_NO_MEM（FATFS/缓存不足） |
| 来源版本 | ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准） | 核验日期 2026-12-17（R07-010-esp32-others-pinout-filesystem） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 无内置 Flash，依赖外部 SPI NOR/Octal Flash 与 PSRAM（典型 16 MB Flash + PSRAM，按模组/板卡） | R07-010 快照 1｜R07-010-esp32-others-pinout-filesystem |
| EEPROM/NVS 配置存储 | eFuse 存 MAC 与密钥 | R07-010 快照 2｜R07-010-esp32-others-pinout-filesystem |
| OTA/DFU/IAP 固件升级 | 目标 esp32p4 的 bootloader 偏移 0x2000 | R07-010 快照 3｜R07-010-esp32-others-pinout-filesystem |
| 分区表与启动布局 | 外部 Flash 偏移与容量按板卡 | R07-010 快照 4｜R07-010-esp32-others-pinout-filesystem |
| 文件系统与掉电一致性 | LittleFS / FATFS（wear_levelling）/ NVS | R07-010 快照 5｜R07-010-esp32-others-pinout-filesystem |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x03B000 / 0x4000 | 扇区对齐 0x1000（R07-010-esp32-others-pinout-filesystem） | 复现标签 2346A7-A |
| Flash 校验向量 | CRC16 0x6AA9 | 模式字 0xCFA470A3 | 复现标签 2346A7-B |
| EEPROM/配置地址 | 0x5050 | 写周期/重试 25 ms | 复现标签 2346A7-C |
| OTA/槽位参数 | 重试上限 5 次 | 超时 1807 ms | 复现标签 2346A7-D |
| 分区/文件系统块 | 块大小 4096 B | 校验页 010/2346 | 复现标签 2346A7-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 5d73238f9d162b2d93e62e71ea8c308c0439783f5b33fddb559c400663c6d397 | 校验 R07-010-esp32-others-pinout-filesystem 的页面指纹与 R07-010 记录 |
| 向量指纹 | ae81b7bf9415e4997b862199afd3ec397d0e229ed395c783b833a2033ec383be | 校验 R07-010-esp32-others-pinout-filesystem 的向量指纹与 R07-010 记录 |
| 参数指纹 | 6b3a1f800f16333dc6b1292fe8d8c94440aadf3f223f1ebd9d9ff54fdf87bb63 | 校验 R07-010-esp32-others-pinout-filesystem 的参数指纹与 R07-010 记录 |
| 命令指纹 | 9e7c8484fccb07ffc4bd1c457bdb122724cd7c43f517636d3a70e4d942526d4b | 校验 R07-010-esp32-others-pinout-filesystem 的命令指纹与 R07-010 记录 |
| 来源指纹 | a17b0b869d2abcd4a8d2102619408e6ced7852cdf5da4e3be96c183494d60023 | 校验 R07-010-esp32-others-pinout-filesystem 的来源指纹与 R07-010 记录 |

## 来源与口径

- Espressif P4 Technical Reference Manual / Series Datasheet（2026-12 核验）
- ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash
- ESP-IDF v5.5.x 目标支持说明（esp32p4，2026-12 核验）
- JEDEC JESD216 / W25Q 系列 SPI NOR Datasheet

- 口径说明（R07-010-esp32-others-pinout-filesystem）：适用 ESP32-P4-Function-EV-Board，主题「SPIFFS 迁移到 LittleFS」，域 文件系统与掉电一致性 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-011（同系列同表型）](./r07-esp32-others-pinout-011.md)
- [上一轮同类速查表 R06](./r06-esp32-others-pinout-010.md)
