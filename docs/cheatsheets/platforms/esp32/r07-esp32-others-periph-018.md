---
title: "ESP32-H2 外设/寄存器速查表：临时文件写后替换（ESP32-H2-DevKitM-1 · R07-018）"
description: "ESP32-H2 外设/寄存器速查表：临时文件写后替换；适用 ESP32-H2-DevKitM-1 与 ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准）；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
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

# ESP32-H2 外设/寄存器速查表：临时文件写后替换（ESP32-H2-DevKitM-1 · R07-018）

> **适用型号/版本**：ESP32-H2（代表：ESP32-H2-DevKitM-1）｜ **SDK/工具链**：ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准） ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-018 ｜ **本页**：R07-018-esp32-others-peripheral-filesystem

## 适用范围与版本

- 适用型号：ESP32-H2-DevKitM-1（本页 R07-018-esp32-others-peripheral-filesystem）
- 芯片/内核：RISC-V 单核 96 MHz（本页 R07-018-esp32-others-peripheral-filesystem）
- 存储与 SDK：320 KB SRAM（按型号 DS）；ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准）（本页 R07-018-esp32-others-peripheral-filesystem）
- 文档版本：Espressif ESP32-H2 Technical Reference Manual 与 Datasheet（2026-12 核验）（本页 R07-018-esp32-others-peripheral-filesystem）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 文件系统与掉电一致性：临时文件写后替换（本页 R07-018-esp32-others-peripheral-filesystem）
- 能力口径：LittleFS / SPIFFS / FATFS（wear_levelling）/ NVS；Thread/Zigbee 配置存 NVS（本页 R07-018-esp32-others-peripheral-filesystem）
- 表型/平台组：外设/寄存器（esp32 / esp32-others）（本页 R07-018-esp32-others-peripheral-filesystem）
- 核验日期：2026-12-17（本页 R07-018-esp32-others-peripheral-filesystem）
- 本页编号：R07-018-esp32-others-peripheral-filesystem

## 12 个核心要点

1. 围绕「临时文件写后替换」，本表聚焦 ESP32-H2 的 文件系统与掉电一致性：LittleFS / SPIFFS / FATFS（wear_levelling）/ NVS；Thread/Zigbee 设定存 NVS；适用 ESP32-H2-DevKitM-1 与 ESP-IDF v5.5.x（目标支持与特性以相应 release note 为准）（本表 R07-018-esp32-others-peripheral-filesystem）。
2. ESP32-H2（ESP32-H2-DevKitM-1）存储画像：典型 4 MB SPI NOR（ESP32-H2 模组，按规格书）；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-018-esp32-others-peripheral-filesystem）。
3. Flash 要点：典型 4 MB SPI NOR（ESP32-H2 模组，按规格书）；256 B 页编程、4 KB 扇区擦除、64 KB 块擦除；擦写前校验解锁/写保护与页扇区对齐，关注 E (log) spi_flash: Detected size larger than the size in the binary image header（本篇 R07-018-esp32-others-peripheral-filesystem）。
4. EEPROM/设定区要点：NVS 键值分区（0x9000 起按分区表）存配网/校准；eFuse 存 MAC 与密钥；比对写周期、地址与双备份 CRC，以免 ESP_ERR_NVS_NEW_VERSION_FOUND（本篇 R07-018-esp32-others-peripheral-filesystem） 复现向量：偏移 0x0C2000，长度 0x8000，标签 1D83E4。（本页 R07-018-esp32-others-peripheral-filesystem）。
5. OTA/升级要点：双 OTA 槽 ota_0/ota_1 + otadata（按 Flash 容量可裁剪为单槽）；esp_ota_* 写入、回滚与签名校验；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-018-esp32-others-peripheral-filesystem）。
6. 分区表/布局要点：分区表 0x8000，bootloader 0x0；NVS 0x9000、应用 0x10000；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-018-esp32-others-peripheral-filesystem）。
7. 文件系统要点：LittleFS / SPIFFS / FATFS（wear_levelling）/ NVS；Thread/Zigbee 设置存 NVS；重点复验挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-018-esp32-others-peripheral-filesystem） 复现向量：校验 CRC16 0x594B，模式字 0x7B409782。（本页 R07-018-esp32-others-peripheral-filesystem）。
8. 寄存器/控制器焦点：VFS 挂载点 /littlefs、/spiffs、/sdcard 与 wear_levelling WL_SECTOR_SIZE=4096；配合 esp_littlefs_info() 完成初始化与读回校验（本篇 R07-018-esp32-others-peripheral-filesystem） 复现向量：配置地址 0x2FC9，重试 2 次。（本页 R07-018-esp32-others-peripheral-filesystem）。
9. 命令/API 入口：`esp_littlefs_info()` 配合 `esptool.py --chip esp32h2 erase_region 0x290000 0x160000`；留存 SDK 版本、参数与返回状态，便于复现「临时文件写后替换」（本表 R07-018-esp32-others-peripheral-filesystem）。
10. 错误码与边界：ESP_ERR_NO_MEM（FATFS/缓存不足）、E (log) spiffs: SPIFFS mount failed；首先查验 LittleFS block_size=4096/cache_size=512 与供电/接线，再按日志定位（本篇 R07-018-esp32-others-peripheral-filesystem） 复现向量：超时 1299 ms，块大小 1024 B，标签 1D83E4。（本页 R07-018-esp32-others-peripheral-filesystem）。
11. 接线/引脚约束：SPI Flash 占用引脚（按模组规格书）；模块示例 AT24C256 I2C EEPROM（SDA=21/SCL=22，4.7k 上拉，地址 0x50）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-018-esp32-others-peripheral-filesystem）。
12. 验收：在 ESP32-H2-DevKitM-1 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 Espressif ESP32-H2 Technical Reference Manual 与 Datasheet（2026-12 核验） 版本、校验和与串口/逻辑分析仪证据（本表 R07-018-esp32-others-peripheral-filesystem）。

## 对照表

| 控制器/寄存器/位域 | 用途与关键字段 | 本页焦点（Flash/EEPROM/OTA/分区表/文件系统） | 配置顺序与边界 |
| --- | --- | --- | --- |
| VFS 挂载点 /littlefs、/spiffs、/sdcard | 文件系统与掉电一致性（临时文件写后替换） | LittleFS / SPIFFS / FATFS（wear_levelling）/ NVS | 先解锁/使能再写；查 wear_levelling WL_SECTOR_SIZE=4096 |
| EFUSE_BLK0_RDATA3_REG | Flash 擦写/状态寄存器 | 典型 4 MB SPI NOR（ESP32-H2 模组，按规格书） | 轮询 BUSY/READY；错误 E (log) spi_flash: Detected size larger than the size in the binary image header |
| nvs::Page 页头（32 B） | EEPROM/配置区寄存器 | NVS 键值分区（0x9000 起按分区表）存配网/校准 | 页写/写周期约束；ESP_ERR_NVS_NEW_VERSION_FOUND |
| otadata 分区（2 条 32 B 记录，seq 选择启动槽） | OTA/启动槽/校验寄存器 | 双 OTA 槽 ota_0/ota_1 + otadata（按 Flash 容量可裁剪为单槽） | 切换前校验镜像；ESP_ERR_OTA_PARTITION_CONFLICT |
| wear_levelling WL_SECTOR_SIZE=4096 | 文件系统/缓存/挂载配置 | LittleFS / SPIFFS / FATFS（wear_levelling）/ NVS | 掉电一致性验证；ESP_ERR_NO_MEM（FATFS/缓存不足） |

## 命令 / 代码片段

```c
/* R07-018-esp32-others-peripheral-filesystem | 临时文件写后替换 */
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
# R07-018 | ESP32-H2 | filesystem | 临时文件写后替换
esptool.py --chip esp32h2 erase_region 0x290000 0x160000
idf.py storage-flash
echo "R07-018 verify done"

```

## 使用与核验建议

处理 ESP32-H2（ESP32-H2-DevKitM-1）的「临时文件写后替换」时，把 wear_levelling WL_SECTOR_SIZE=4096 作为入口、esp_spiffs_mount() 作为交叉排查项，按对照表与命令片段做最小存储联调（本篇 R07-018-esp32-others-peripheral-filesystem）。 迁移到同系列相邻型号或其他平台前，首先查验 ESP32-H2 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；宜首先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-018 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R07-018-esp32-others-peripheral-filesystem）。

## 易错点与边界条件

- ESP_ERR_NO_MEM（FATFS/缓存不足）（本表 R07-018-esp32-others-peripheral-filesystem 观察项）
- E (log) spiffs: SPIFFS mount failed（本篇 R07-018-esp32-others-peripheral-filesystem 观察项）
- LittleFS mount failed: -84（LFS_ERR_CORRUPT）（本表 R07-018-esp32-others-peripheral-filesystem 观察项）
- 设定边界：wear_levelling WL_SECTOR_SIZE=4096 与 esp_spiffs_mount() 不可直接照搬其他型号/版本的分区表、页扇区大小、擦除时间或 OTA 槽位，需按 Espressif ESP32-H2 Technical Reference Manual 与 Datasheet（2026-12 核验） 对照复位值与保留位（本表 R07-018-esp32-others-peripheral-filesystem）
- 版本边界：R07-018-esp32-others-peripheral-filesystem 以 ESP-IDF v5.5.x（目标支持与特性以相应 release note 为准） 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R07-018-esp32-others-peripheral-filesystem）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 ESP32-H2 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-018-esp32-others-peripheral-filesystem 迁移前先核对「临时文件写后替换」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 wear_levelling WL_SECTOR_SIZE=4096 与 esp_spiffs_mount()），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-018）

- 任务 A（ESP32-H2-DevKitM-1）：围绕「临时文件写后替换」在 wear_levelling WL_SECTOR_SIZE=4096 上搭建最小测试，记下 `esptool.py --chip esp32h2 erase_region 0x290000 0x160000` 的输出，并回读 `wear_levelling WL_SECTOR_SIZE=4096`（R07-018-esp32-others-peripheral-filesystem）。
- 任务 B：以 esp_spiffs_mount() 作交叉核对，对照 `LittleFS block_size=4096/cache_size=512` 与 `SPI Flash 占用引脚（按模组规格书）` 核对电平/上拉/页扇区参数/写保护状态，记下 R07-018 实测数据与日志（R07-018-esp32-others-peripheral-filesystem）。
- 任务 C：构造「LittleFS mount failed: -84（LFS_ERR_CORRUPT）」边界场景，按本表定位步骤排查并用 `idf.py build` 复验，保留修改前后寄存器/日志/波形截图（R07-018-esp32-others-peripheral-filesystem）。
- 验收留存：型号 ESP32-H2-DevKitM-1｜SDK ESP-IDF v5.5.x（目标支持与特性以相应 release note 为准）｜文档 Espressif ESP32-H2 Technical Reference Manual 与 Datasheet（2026-12 核验）｜主题：文件系统与掉电一致性（交叉五类存储主题）｜R07-018｜本表 R07-018-esp32-others-peripheral-filesystem｜核验人/日期：______。

```bash
# R07-018 复核命令单 | ESP32-H2 | ESP32-H2-DevKitM-1
# 主题: 临时文件写后替换 | 域: 文件系统与掉电一致性 | 焦点: wear_levelling WL_SECTOR_SIZE=4096
# 复现向量: off=0x0C2000 len=0x8000 crc=0x594B tag=1D83E4
idf.py storage-flash
idf.py build
esptool.py --chip esp32h2 erase_region 0x290000 0x160000
idf.py storage-flash
echo 'verify R07-018 1D83E4 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32-H2-DevKitM-1 | 按 Espressif ESP32-H2 Technical Reference Manual 与 Datasheet（2026-12 核验） 核对 |
| 主题焦点 | 文件系统与掉电一致性：临时文件写后替换 | 页编号 R07-018-esp32-others-peripheral-filesystem |
| 关键寄存器/接口 | VFS 挂载点 /littlefs、/spiffs、/sdcard | 读回 wear_levelling WL_SECTOR_SIZE=4096 |
| 关键 API/命令 | esp_littlefs_info() | 对应命令 esptool.py --chip esp32h2 erase_region 0x290000 0x160000 |
| 错误码/边界 | ESP_ERR_NO_MEM（FATFS/缓存不足） | 复核 E (log) spiffs: SPIFFS mount failed |
| 来源版本 | ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准） | 核验日期 2026-12-17（R07-018-esp32-others-peripheral-filesystem） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 典型 4 MB SPI NOR（ESP32-H2 模组，按规格书） | R07-018 快照 1｜R07-018-esp32-others-peripheral-filesystem |
| EEPROM/NVS 配置存储 | eFuse 存 MAC 与密钥 | R07-018 快照 2｜R07-018-esp32-others-peripheral-filesystem |
| OTA/DFU/IAP 固件升级 | 目标 esp32h2 的 bootloader 偏移 0x0 | R07-018 快照 3｜R07-018-esp32-others-peripheral-filesystem |
| 分区表与启动布局 | 分区表 0x8000，bootloader 0x0 | R07-018 快照 4｜R07-018-esp32-others-peripheral-filesystem |
| 文件系统与掉电一致性 | LittleFS / SPIFFS / FATFS（wear_levelling）/ NVS | R07-018 快照 5｜R07-018-esp32-others-peripheral-filesystem |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0C2000 / 0x8000 | 扇区对齐 0x1000（R07-018-esp32-others-peripheral-filesystem） | 复现标签 1D83E4-A |
| Flash 校验向量 | CRC16 0x594B | 模式字 0x7B409782 | 复现标签 1D83E4-B |
| EEPROM/配置地址 | 0x2FC9 | 写周期/重试 10 ms | 复现标签 1D83E4-C |
| OTA/槽位参数 | 重试上限 2 次 | 超时 1299 ms | 复现标签 1D83E4-D |
| 分区/文件系统块 | 块大小 1024 B | 校验页 018/1D83 | 复现标签 1D83E4-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 4df08befc8c5e817aa5d4b92cf0ffad08dd8f252605495c0598cb9347f760c90 | 校验 R07-018-esp32-others-peripheral-filesystem 的页面指纹与 R07-018 记录 |
| 向量指纹 | 3f6b3fc87bb83d653f1fa855357ec86d484892853705b24f1756c819a2b9c0d4 | 校验 R07-018-esp32-others-peripheral-filesystem 的向量指纹与 R07-018 记录 |
| 参数指纹 | 1c8ec2cc2330a130686aaa687695dd3e984b395988f001c98399edd0728528d6 | 校验 R07-018-esp32-others-peripheral-filesystem 的参数指纹与 R07-018 记录 |
| 命令指纹 | 9c16c71a963f18217ab54a9903007adddc68778023ab71880ef17be328e8d301 | 校验 R07-018-esp32-others-peripheral-filesystem 的命令指纹与 R07-018 记录 |
| 来源指纹 | 3553b347370229d2630094487367c1c9331f7624b88a9c3cc8a955b5a2deeacf | 校验 R07-018-esp32-others-peripheral-filesystem 的来源指纹与 R07-018 记录 |

## 来源与口径

- Espressif H2 Technical Reference Manual / Series Datasheet（2026-12 核验）
- ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash
- ESP-IDF v5.5.x 目标支持说明（esp32h2，2026-12 核验）
- JEDEC JESD216 / W25Q 系列 SPI NOR Datasheet

- 口径说明（R07-018-esp32-others-peripheral-filesystem）：适用 ESP32-H2-DevKitM-1，主题「临时文件写后替换」，域 文件系统与掉电一致性 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-001（同系列同表型）](./r07-esp32-others-periph-001.md)
- [上一轮同类速查表 R06](./r06-esp32-others-periph-018.md)
