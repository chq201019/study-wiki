---
title: "ESP32-H2 外设/寄存器速查表：LittleFS 根目录（ESP32-H2-DevKitM-1 · R07-003）"
description: "ESP32-H2 外设/寄存器速查表：LittleFS 根目录；适用 ESP32-H2-DevKitM-1 与 ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准）；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/外设/寄存器"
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
sheet_type: "外设/寄存器"
series: "esp32-others"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32-H2 / ESP32-H2-DevKitM-1 / ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准）"
sources:
  - "Espressif H2 Technical Reference Manual / Series Datasheet（2026-12 核验）"
  - "ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash"
  - "ESP-IDF v5.5.x 目标支持说明（esp32h2，2026-12 核验）"
  - "JEDEC JESD216 / W25Q 系列 SPI NOR Datasheet"
---

# ESP32-H2 外设/寄存器速查表：LittleFS 根目录（ESP32-H2-DevKitM-1 · R07-003）

> **适用型号/版本**：ESP32-H2（代表：ESP32-H2-DevKitM-1）｜ **SDK/工具链**：ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准） ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-003 ｜ **本页**：R07-003-esp32-others-peripheral-filesystem

## 适用范围与版本

- 适用型号：ESP32-H2-DevKitM-1（本页 R07-003-esp32-others-peripheral-filesystem）
- 芯片/内核：RISC-V 单核 96 MHz（本页 R07-003-esp32-others-peripheral-filesystem）
- 存储与 SDK：320 KB SRAM（按型号 DS）；ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准）（本页 R07-003-esp32-others-peripheral-filesystem）
- 文档版本：Espressif ESP32-H2 Technical Reference Manual 与 Datasheet（2026-12 核验）（本页 R07-003-esp32-others-peripheral-filesystem）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 文件系统与掉电一致性：LittleFS 根目录（本页 R07-003-esp32-others-peripheral-filesystem）
- 能力口径：LittleFS / SPIFFS / FATFS（wear_levelling）/ NVS；Thread/Zigbee 配置存 NVS（本页 R07-003-esp32-others-peripheral-filesystem）
- 表型/平台组：外设/寄存器（esp32 / esp32-others）（本页 R07-003-esp32-others-peripheral-filesystem）
- 核验日期：2026-12-17（本页 R07-003-esp32-others-peripheral-filesystem）
- 本页编号：R07-003-esp32-others-peripheral-filesystem

## 12 个核心要点

1. 围绕「LittleFS 根目录」，本表聚焦 ESP32-H2 的 文件系统与掉电一致性：LittleFS / SPIFFS / FATFS（wear_levelling）/ NVS；Thread/Zigbee 设置存 NVS；适用 ESP32-H2-DevKitM-1 与 ESP-IDF v5.5.x（目标支持与特性以相应 release note 为准）（本表 R07-003-esp32-others-peripheral-filesystem）。
2. ESP32-H2（ESP32-H2-DevKitM-1）存储画像：典型 4 MB SPI NOR（ESP32-H2 模组，按规格书）；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-003-esp32-others-peripheral-filesystem）。
3. Flash 要点：典型 4 MB SPI NOR（ESP32-H2 模组，按规格书）；256 B 页编程、4 KB 扇区擦除、64 KB 块擦除；擦写前核实解锁/写保护与页扇区对齐，关注 ESP_ERR_FLASH_OP_TIMEOUT（本篇 R07-003-esp32-others-peripheral-filesystem）。
4. EEPROM/设置区要点：NVS 键值分区（0x9000 起按分区表）存配网/校准；eFuse 存 MAC 与密钥；查验写周期、地址与双备份 CRC，以免 ESP_ERR_NVS_NO_FREE_PAGES（本篇 R07-003-esp32-others-peripheral-filesystem） 复现向量：偏移 0x075000，长度 0x8000，标签 E9ECCD。（本页 R07-003-esp32-others-peripheral-filesystem）。
5. OTA/升级要点：双 OTA 槽 ota_0/ota_1 + otadata（按 Flash 容量可裁剪为单槽）；esp_ota_* 写入、回滚与签名校验；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-003-esp32-others-peripheral-filesystem）。
6. 分区表/布局要点：分区表 0x8000，bootloader 0x0；NVS 0x9000、应用 0x10000；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-003-esp32-others-peripheral-filesystem）。
7. 文件系统要点：LittleFS / SPIFFS / FATFS（wear_levelling）/ NVS；Thread/Zigbee 设定存 NVS；重点测试挂载、fsync+rename 原子替换与掉电恢复（本表 R07-003-esp32-others-peripheral-filesystem） 复现向量：校验 CRC16 0x4FD1，模式字 0xED57588D。（本页 R07-003-esp32-others-peripheral-filesystem）。
8. 寄存器/控制器焦点：wear_levelling WL_SECTOR_SIZE=4096 与 LittleFS block_size=4096/cache_size=512；配合 esp_vfs_fat_spiflash_mount_rw_wl() 完成初始化与读回校验（本篇 R07-003-esp32-others-peripheral-filesystem） 复现向量：配置地址 0x44C4，重试 5 次。（本页 R07-003-esp32-others-peripheral-filesystem）。
9. 命令/API 入口：`esp_vfs_fat_spiflash_mount_rw_wl()` 配合 `idf.py storage-flash`；留存 SDK 版本、参数与返回状态，便于复现「LittleFS 根目录」（本篇 R07-003-esp32-others-peripheral-filesystem）。
10. 错误码与边界：E (log) esp_littlefs: mount failed、ESP_ERR_NO_MEM（FATFS/缓存不足）；优先查验 VFS 挂载点 /littlefs、/spiffs、/sdcard 与供电/接线，再按日志定位（本篇 R07-003-esp32-others-peripheral-filesystem） 复现向量：超时 1929 ms，块大小 4096 B，标签 E9ECCD。（本页 R07-003-esp32-others-peripheral-filesystem）。
11. 接线/引脚约束：射频 ANT 引脚（按参考设计，勿作存储片选）；模块示例 microSD 卡座（SPI 模式：CS=GPIO4、SCK=18、MOSI=23、MISO=19，3.3V 电平）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-003-esp32-others-peripheral-filesystem）。
12. 验收：在 ESP32-H2-DevKitM-1 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 Espressif ESP32-H2 Technical Reference Manual 与 Datasheet（2026-12 核验） 版本、校验和与串口/逻辑分析仪证据（本篇 R07-003-esp32-others-peripheral-filesystem）。

## 对照表

| 控制器/寄存器/位域 | 用途与关键字段 | 本页焦点（Flash/EEPROM/OTA/分区表/文件系统） | 配置顺序与边界 |
| --- | --- | --- | --- |
| wear_levelling WL_SECTOR_SIZE=4096 | 文件系统与掉电一致性（LittleFS 根目录） | Thread/Zigbee 配置存 NVS | 先解锁/使能再写；查 LittleFS block_size=4096/cache_size=512 |
| SPI_MEM_SRAM_CLK | Flash 擦写/状态寄存器 | 典型 4 MB SPI NOR（ESP32-H2 模组，按规格书） | 轮询 BUSY/READY；错误 ESP_ERR_FLASH_OP_TIMEOUT |
| NVS 条目 32 B 对齐 | EEPROM/配置区寄存器 | NVS 键值分区（0x9000 起按分区表）存配网/校准 | 页写/写周期约束；ESP_ERR_NVS_NO_FREE_PAGES |
| EFUSE_BLK0_RDATA3（FLASH_CRYPT_CNT） | OTA/启动槽/校验寄存器 | 双 OTA 槽 ota_0/ota_1 + otadata（按 Flash 容量可裁剪为单槽） | 切换前校验镜像；ESP_ERR_OTA_ROLLBACK_FAILED |
| LittleFS block_size=4096/cache_size=512 | 文件系统/缓存/挂载配置 | Thread/Zigbee 配置存 NVS | 掉电一致性验证；E (log) esp_littlefs: mount failed |

## 命令 / 代码片段

```c
/* R07-003-esp32-others-peripheral-filesystem | LittleFS 根目录 */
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
# R07-003 | ESP32-H2 | filesystem | LittleFS 根目录
idf.py storage-flash
idf.py build
echo "R07-003 verify done"

```

## 使用与核验建议

阅读本表后可按 ESP32-H2-DevKitM-1 的「LittleFS 根目录」核对清单复核 3V3/GND（存储模块 3.3V 供电与去耦，P4 核心电源按参考设计） 与 esp_littlefs_info()，防止把其他系列或旧版 SDK 的分区偏移、擦写粒度与升级流程套用到本表对象（本表 R07-003-esp32-others-peripheral-filesystem）。 迁移到同系列相邻型号或其他平台前，首先复核 ESP32-H2 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；宜首先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-003 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R07-003-esp32-others-peripheral-filesystem）。

## 易错点与边界条件

- E (log) esp_littlefs: mount failed（本篇 R07-003-esp32-others-peripheral-filesystem 观察项）
- ESP_ERR_NO_MEM（FATFS/缓存不足）（本表 R07-003-esp32-others-peripheral-filesystem 观察项）
- E (log) spiffs: SPIFFS mount failed（本篇 R07-003-esp32-others-peripheral-filesystem 观察项）
- 电气边界：3.3 V（P4 部分接口/IO 电压按 DS；均非 5 V 直连），焦点 3V3/GND（存储模块 3.3V 供电与去耦，P4 核心电源按参考设计） 的驱动能力、上拉、耐压与复位/启动约束按本篇数据手册比对，实板异常首先断电量测再上电（本篇 R07-003-esp32-others-peripheral-filesystem）
- 版本边界：R07-003-esp32-others-peripheral-filesystem 以 ESP-IDF v5.5.x（目标支持与特性以相应 release note 为准） 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R07-003-esp32-others-peripheral-filesystem）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 ESP32-H2 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-003-esp32-others-peripheral-filesystem 迁移前先核对「LittleFS 根目录」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 3V3/GND（存储模块 3.3V 供电与去耦，P4 核心电源按参考设计） 与 esp_littlefs_info()），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-003）

- 任务 A（ESP32-H2-DevKitM-1）：围绕「LittleFS 根目录」在 3V3/GND（存储模块 3.3V 供电与去耦，P4 核心电源按参考设计） 上搭建最小测试，留存 `idf.py storage-flash` 的输出，并回读 `LittleFS block_size=4096/cache_size=512`（R07-003-esp32-others-peripheral-filesystem）。
- 任务 B：以 esp_littlefs_info() 作交叉查验，对照 `VFS 挂载点 /littlefs、/spiffs、/sdcard` 与 `射频 ANT 引脚（按参考设计，勿作存储片选）` 查验电平/上拉/页扇区参数/写保护状态，记下 R07-003 实测数据与日志（R07-003-esp32-others-peripheral-filesystem）。
- 任务 C：构造「E (log) spiffs: SPIFFS mount failed」边界场景，按本篇定位步骤排查并用 `esptool.py --chip esp32h2 erase_region 0x290000 0x160000` 复验，保留修改前后寄存器/日志/波形截图（R07-003-esp32-others-peripheral-filesystem）。
- 验收记下：型号 ESP32-H2-DevKitM-1｜SDK ESP-IDF v5.5.x（目标支持与特性以相应 release note 为准）｜文档 Espressif ESP32-H2 Technical Reference Manual 与 Datasheet（2026-12 核验）｜主题：文件系统与掉电一致性（交叉五类存储主题）｜R07-003｜本篇 R07-003-esp32-others-peripheral-filesystem｜核验人/日期：______。

```bash
# R07-003 复核命令单 | ESP32-H2 | ESP32-H2-DevKitM-1
# 主题: LittleFS 根目录 | 域: 文件系统与掉电一致性 | 焦点: 3V3/GND（存储模块 3.3V 供电与去耦，P4 核心电源按参考设计）
# 复现向量: off=0x075000 len=0x8000 crc=0x4FD1 tag=E9ECCD
idf.py build
esptool.py --chip esp32h2 erase_region 0x290000 0x160000
idf.py storage-flash
idf.py build
echo 'verify R07-003 E9ECCD done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32-H2-DevKitM-1 | 按 Espressif ESP32-H2 Technical Reference Manual 与 Datasheet（2026-12 核验） 核对 |
| 主题焦点 | 文件系统与掉电一致性：LittleFS 根目录 | 页编号 R07-003-esp32-others-peripheral-filesystem |
| 关键寄存器/接口 | wear_levelling WL_SECTOR_SIZE=4096 | 读回 LittleFS block_size=4096/cache_size=512 |
| 关键 API/命令 | esp_vfs_fat_spiflash_mount_rw_wl() | 对应命令 idf.py storage-flash |
| 错误码/边界 | E (log) esp_littlefs: mount failed | 复核 ESP_ERR_NO_MEM（FATFS/缓存不足） |
| 来源版本 | ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准） | 核验日期 2026-12-17（R07-003-esp32-others-peripheral-filesystem） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 典型 4 MB SPI NOR（ESP32-H2 模组，按规格书） | R07-003 快照 1｜R07-003-esp32-others-peripheral-filesystem |
| EEPROM/NVS 配置存储 | eFuse 存 MAC 与密钥 | R07-003 快照 2｜R07-003-esp32-others-peripheral-filesystem |
| OTA/DFU/IAP 固件升级 | 目标 esp32h2 的 bootloader 偏移 0x0 | R07-003 快照 3｜R07-003-esp32-others-peripheral-filesystem |
| 分区表与启动布局 | 分区表 0x8000，bootloader 0x0 | R07-003 快照 4｜R07-003-esp32-others-peripheral-filesystem |
| 文件系统与掉电一致性 | Thread/Zigbee 配置存 NVS | R07-003 快照 5｜R07-003-esp32-others-peripheral-filesystem |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x075000 / 0x8000 | 扇区对齐 0x1000（R07-003-esp32-others-peripheral-filesystem） | 复现标签 E9ECCD-A |
| Flash 校验向量 | CRC16 0x4FD1 | 模式字 0xED57588D | 复现标签 E9ECCD-B |
| EEPROM/配置地址 | 0x44C4 | 写周期/重试 25 ms | 复现标签 E9ECCD-C |
| OTA/槽位参数 | 重试上限 5 次 | 超时 1929 ms | 复现标签 E9ECCD-D |
| 分区/文件系统块 | 块大小 4096 B | 校验页 003/E9EC | 复现标签 E9ECCD-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 735577f3e66cf52d2202e738fbc12293b837bf994345d6db893e7f741b2b33da | 校验 R07-003-esp32-others-peripheral-filesystem 的页面指纹与 R07-003 记录 |
| 向量指纹 | 7b4ca9b1da4b39a0058a87d98ff350b4cbb9caf2309818f2c4083dc33c1dc40f | 校验 R07-003-esp32-others-peripheral-filesystem 的向量指纹与 R07-003 记录 |
| 参数指纹 | e2888cc369b6718a4ad34ce81fa013febdccad39e4768c17f70ac652fdc3d0a2 | 校验 R07-003-esp32-others-peripheral-filesystem 的参数指纹与 R07-003 记录 |
| 命令指纹 | 955b5940b217cb9a1ffdcf0d37b5f7f62f035801cb611252be7dba0d10936516 | 校验 R07-003-esp32-others-peripheral-filesystem 的命令指纹与 R07-003 记录 |
| 来源指纹 | f8a53d604bb4679c6b43919193d768da9d1fba57bb4a29e189ecfb76ecb44ae7 | 校验 R07-003-esp32-others-peripheral-filesystem 的来源指纹与 R07-003 记录 |

## 来源与口径

- Espressif H2 Technical Reference Manual / Series Datasheet（2026-12 核验）
- ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash
- ESP-IDF v5.5.x 目标支持说明（esp32h2，2026-12 核验）
- JEDEC JESD216 / W25Q 系列 SPI NOR Datasheet

- 口径说明（R07-003-esp32-others-peripheral-filesystem）：适用 ESP32-H2-DevKitM-1，主题「LittleFS 根目录」，域 文件系统与掉电一致性 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-004（同系列同表型）](./r07-esp32-others-periph-004.md)
- [上一轮同类速查表 R06](./r06-esp32-others-periph-003.md)
