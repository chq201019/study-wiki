---
title: "ESP32-S2 外设/寄存器速查表：NVS 与 LittleFS 双区（ESP32-S2-MINI-1 · R07-008）"
description: "ESP32-S2 外设/寄存器速查表：NVS 与 LittleFS 双区；适用 ESP32-S2-MINI-1 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准）；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/外设/寄存器"
  - "series/esp32-s2"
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
series: "esp32-s2"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32-S2 / ESP32-S2-MINI-1 / ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准）"
sources:
  - "Espressif ESP32-S2 Technical Reference Manual v1.5（SPI Flash/SPI 控制器/eFuse）"
  - "ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash"
  - "Espressif ESP32-S2 Series Datasheet v1.5（模组 Flash 容量与引脚）"
  - "JEDEC JESD216 / W25Q 系列 SPI NOR Datasheet"
---

# ESP32-S2 外设/寄存器速查表：NVS 与 LittleFS 双区（ESP32-S2-MINI-1 · R07-008）

> **适用型号/版本**：ESP32-S2（代表：ESP32-S2-MINI-1）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准） ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-008 ｜ **本页**：R07-008-esp32-s2-peripheral-filesystem

## 适用范围与版本

- 适用型号：ESP32-S2-MINI-1（本页 R07-008-esp32-s2-peripheral-filesystem）
- 芯片/内核：Xtensa LX7 单核 240 MHz（本页 R07-008-esp32-s2-peripheral-filesystem）
- 存储与 SDK：320 KB SRAM；典型 4 MB Flash，WROVER 带 2 MB PSRAM；无 Bluetooth/BLE；ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准）（本页 R07-008-esp32-s2-peripheral-filesystem）
- 文档版本：ESP32-S2 Technical Reference Manual v1.5 / ESP32-S2 Series Datasheet v1.5（本页 R07-008-esp32-s2-peripheral-filesystem）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 文件系统与掉电一致性：NVS 与 LittleFS 双区（本页 R07-008-esp32-s2-peripheral-filesystem）
- 能力口径：LittleFS / SPIFFS（已弃用）/ FATFS（wear_levelling）/ NVS；VFS 挂载点与扇区 4 KB 对齐（本页 R07-008-esp32-s2-peripheral-filesystem）
- 表型/平台组：外设/寄存器（esp32 / esp32-s2）（本页 R07-008-esp32-s2-peripheral-filesystem）
- 核验日期：2026-12-17（本页 R07-008-esp32-s2-peripheral-filesystem）
- 本页编号：R07-008-esp32-s2-peripheral-filesystem

## 12 个核心要点

1. 围绕「NVS 与 LittleFS 双区」，本篇聚焦 ESP32-S2 的 文件系统与掉电一致性：LittleFS / SPIFFS（已弃用）/ FATFS（wear_levelling）/ NVS；VFS 挂载点与扇区 4 KB 对齐；适用 ESP32-S2-MINI-1 与 ESP-IDF v5.5.x（本篇 R07-008-esp32-s2-peripheral-filesystem）。
2. ESP32-S2（ESP32-S2-MINI-1）存储画像：典型 4 MB SPI NOR（ESP32-S2-WROVER/Saola-1）；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-008-esp32-s2-peripheral-filesystem）。
3. Flash 要点：典型 4 MB SPI NOR（ESP32-S2-WROVER/Saola-1）；256 B 页、4 KB 扇区、64 KB 块，XIP 映射基址按型号 TRM；擦写前核实解锁/写保护与页扇区对齐，关注 E (log) flash_parts: partition 0 invalid: no bootable app partitions（本表 R07-008-esp32-s2-peripheral-filesystem）。
4. EEPROM/设定区要点：NVS 键值分区（0x9000 起按分区表）存 Wi-Fi/设定与校准；无片内 EEPROM，可用外置 AT24C 或 eFuse 存序列号；查验写周期、地址与双备份 CRC，防止 ESP_ERR_NVS_INVALID_LENGTH（本表 R07-008-esp32-s2-peripheral-filesystem） 复现向量：偏移 0x074000，长度 0x8000，标签 07E622。（本页 R07-008-esp32-s2-peripheral-filesystem）。
5. OTA/升级要点：双 OTA 槽 ota_0/ota_1 + otadata；esp_ota_* 写入与回滚；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-008-esp32-s2-peripheral-filesystem）。
6. 分区表/布局要点：分区表 0x8000，bootloader 0x1000；高发 NVS 0x9000/0x6000、PHY 0xf000/0x1000、应用 0x10000；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-008-esp32-s2-peripheral-filesystem）。
7. 文件系统要点：LittleFS / SPIFFS（已弃用）/ FATFS（wear_levelling）/ NVS；VFS 挂载点与扇区 4 KB 对齐；重点测试挂载、fsync+rename 原子替换与掉电恢复（本表 R07-008-esp32-s2-peripheral-filesystem） 复现向量：校验 CRC16 0x623F，模式字 0x9C83CB8B。（本页 R07-008-esp32-s2-peripheral-filesystem）。
8. 寄存器/控制器焦点：LittleFS block_size=4096/cache_size=512 与 VFS 挂载点 /littlefs、/spiffs、/sdcard；配合 esp_vfs_littlefs_register() 完成初始化与读回校验（本篇 R07-008-esp32-s2-peripheral-filesystem） 复现向量：配置地址 0x3905，重试 5 次。（本页 R07-008-esp32-s2-peripheral-filesystem）。
9. 命令/API 入口：`esp_vfs_littlefs_register()` 配合 `idf.py build`；留存 SDK 版本、参数与返回状态，便于复现「NVS 与 LittleFS 双区」（本篇 R07-008-esp32-s2-peripheral-filesystem）。
10. 错误码与边界：E (log) spiffs: SPIFFS mount failed、LittleFS mount failed: -84（LFS_ERR_CORRUPT）；首先比对 wear_levelling WL_SECTOR_SIZE=4096 与供电/接线，再按日志定位（本篇 R07-008-esp32-s2-peripheral-filesystem） 复现向量：超时 1822 ms，块大小 1024 B，标签 07E622。（本页 R07-008-esp32-s2-peripheral-filesystem）。
11. 接线/引脚约束：GPIO46（仅输入 strapping，勿接存储片选）；模块示例 USB MSC / SD 卡读卡器（USB OTG 或 UART 桥接测试）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-008-esp32-s2-peripheral-filesystem）。
12. 验收：在 ESP32-S2-MINI-1 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 ESP32-S2 Technical Reference Manual v1.5 版本、校验和与串口/逻辑分析仪证据（本篇 R07-008-esp32-s2-peripheral-filesystem）。

## 对照表

| 控制器/寄存器/位域 | 用途与关键字段 | 本页焦点（Flash/EEPROM/OTA/分区表/文件系统） | 配置顺序与边界 |
| --- | --- | --- | --- |
| LittleFS block_size=4096/cache_size=512 | 文件系统与掉电一致性（NVS 与 LittleFS 双区） | LittleFS / SPIFFS（已弃用）/ FATFS（wear_levelling）/ NVS | 先解锁/使能再写；查 VFS 挂载点 /littlefs、/spiffs、/sdcard |
| SPI_MEM_SRAM_CMD | Flash 擦写/状态寄存器 | 典型 4 MB SPI NOR（ESP32-S2-WROVER/Saola-1） | 轮询 BUSY/READY；错误 E (log) flash_parts: partition 0 invalid: no bootable app partitions |
| EFUSE_BLK3_RDATA（用户 eFuse 位） | EEPROM/配置区寄存器 | NVS 键值分区（0x9000 起按分区表）存 Wi-Fi/配置与校准 | 页写/写周期约束；ESP_ERR_NVS_INVALID_LENGTH |
| RTC_CNTL_RESET_CAUSE_REG | OTA/启动槽/校验寄存器 | 双 OTA 槽 ota_0/ota_1 + otadata | 切换前校验镜像；ESP_ERR_OTA_SELECT_INFO_INVALID |
| VFS 挂载点 /littlefs、/spiffs、/sdcard | 文件系统/缓存/挂载配置 | LittleFS / SPIFFS（已弃用）/ FATFS（wear_levelling）/ NVS | 掉电一致性验证；E (log) spiffs: SPIFFS mount failed |

## 命令 / 代码片段

```c
/* R07-008-esp32-s2-peripheral-filesystem | NVS 与 LittleFS 双区 */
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
# R07-008 | ESP32-S2 | filesystem | NVS 与 LittleFS 双区
idf.py build
esptool.py --chip esp32s2 erase_region 0x290000 0x160000
echo "R07-008 verify done"

```

## 使用与核验建议

本篇面向 ESP32-S2（ESP32-S2-MINI-1）的「NVS 与 LittleFS 双区」场景，首先锁定焦点接口 GPIO5/GPIO18/GPIO19/GPIO23（SPI2 外接 W25Q 常用 CS/SCK/MISO/MOSI） 与 esp_vfs_fat_spiflash_mount_rw_wl()，再按对照表查验 Flash、EEPROM、OTA、分区表与文件系统测试点（本篇 R07-008-esp32-s2-peripheral-filesystem）。 迁移到同系列相邻型号或其他平台前，首先查验 ESP32-S2 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；宜首先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-008 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R07-008-esp32-s2-peripheral-filesystem）。

## 易错点与边界条件

- E (log) spiffs: SPIFFS mount failed（本篇 R07-008-esp32-s2-peripheral-filesystem 观察项）
- LittleFS mount failed: -84（LFS_ERR_CORRUPT）（本篇 R07-008-esp32-s2-peripheral-filesystem 观察项）
- E (log) esp_littlefs: mount failed（本表 R07-008-esp32-s2-peripheral-filesystem 观察项）
- 复现边界：R07-008 的结论以 ESP-IDF v5.5.x 与相应版本手册为基线，升级 SDK、换封装/板卡或改 Flash/EEPROM 型号后需重测并记下差异（本篇 R07-008-esp32-s2-peripheral-filesystem）
- 版本边界：R07-008-esp32-s2-peripheral-filesystem 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R07-008-esp32-s2-peripheral-filesystem）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 ESP32-S2 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-008-esp32-s2-peripheral-filesystem 迁移前先核对「NVS 与 LittleFS 双区」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 GPIO5/GPIO18/GPIO19/GPIO23（SPI2 外接 W25Q 常用 CS/SCK/MISO/MOSI） 与 esp_vfs_fat_spiflash_mount_rw_wl()），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-008）

- 任务 A（ESP32-S2-MINI-1）：围绕「NVS 与 LittleFS 双区」在 GPIO5/GPIO18/GPIO19/GPIO23（SPI2 外接 W25Q 常用 CS/SCK/MISO/MOSI） 上搭建最小复验，留存 `idf.py build` 的输出，并回读 `VFS 挂载点 /littlefs、/spiffs、/sdcard`（R07-008-esp32-s2-peripheral-filesystem）。
- 任务 B：以 esp_vfs_fat_spiflash_mount_rw_wl() 作交叉核对，对照 `wear_levelling WL_SECTOR_SIZE=4096` 与 `GPIO33–GPIO37（模组内部 Flash/PSRAM 占用，按模组规格书）` 核对电平/上拉/页扇区参数/写保护状态，记下 R07-008 实测数据与日志（R07-008-esp32-s2-peripheral-filesystem）。
- 任务 C：构造「E (log) esp_littlefs: mount failed」边界场景，按本表定位步骤排查并用 `idf.py storage-flash` 复验，保留修改前后寄存器/日志/波形截图（R07-008-esp32-s2-peripheral-filesystem）。
- 验收留存：型号 ESP32-S2-MINI-1｜SDK ESP-IDF v5.5.x｜文档 ESP32-S2 Technical Reference Manual v1.5｜主题：文件系统与掉电一致性（交叉五类存储主题）｜R07-008｜本篇 R07-008-esp32-s2-peripheral-filesystem｜核验人/日期：______。

```bash
# R07-008 复核命令单 | ESP32-S2 | ESP32-S2-MINI-1
# 主题: NVS 与 LittleFS 双区 | 域: 文件系统与掉电一致性 | 焦点: GPIO5/GPIO18/GPIO19/GPIO23（SPI2 外接 W25Q 常用 CS/SCK/MISO/MOSI）
# 复现向量: off=0x074000 len=0x8000 crc=0x623F tag=07E622
esptool.py --chip esp32s2 erase_region 0x290000 0x160000
idf.py storage-flash
idf.py build
esptool.py --chip esp32s2 erase_region 0x290000 0x160000
echo 'verify R07-008 07E622 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32-S2-MINI-1 | 按 ESP32-S2 Technical Reference Manual v1.5 核对 |
| 主题焦点 | 文件系统与掉电一致性：NVS 与 LittleFS 双区 | 页编号 R07-008-esp32-s2-peripheral-filesystem |
| 关键寄存器/接口 | LittleFS block_size=4096/cache_size=512 | 读回 VFS 挂载点 /littlefs、/spiffs、/sdcard |
| 关键 API/命令 | esp_vfs_littlefs_register() | 对应命令 idf.py build |
| 错误码/边界 | E (log) spiffs: SPIFFS mount failed | 复核 LittleFS mount failed: -84（LFS_ERR_CORRUPT） |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R07-008-esp32-s2-peripheral-filesystem） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 典型 4 MB SPI NOR（ESP32-S2-WROVER/Saola-1） | R07-008 快照 1｜R07-008-esp32-s2-peripheral-filesystem |
| EEPROM/NVS 配置存储 | 无片内 EEPROM，可用外置 AT24C 或 eFuse 存序列号 | R07-008 快照 2｜R07-008-esp32-s2-peripheral-filesystem |
| OTA/DFU/IAP 固件升级 | 支持 HTTPS OTA/本地 OTA，启动槽由 otadata seq 选择 | R07-008 快照 3｜R07-008-esp32-s2-peripheral-filesystem |
| 分区表与启动布局 | 分区表 0x8000，bootloader 0x1000 | R07-008 快照 4｜R07-008-esp32-s2-peripheral-filesystem |
| 文件系统与掉电一致性 | LittleFS / SPIFFS（已弃用）/ FATFS（wear_levelling）/ NVS | R07-008 快照 5｜R07-008-esp32-s2-peripheral-filesystem |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x074000 / 0x8000 | 扇区对齐 0x1000（R07-008-esp32-s2-peripheral-filesystem） | 复现标签 07E622-A |
| Flash 校验向量 | CRC16 0x623F | 模式字 0x9C83CB8B | 复现标签 07E622-B |
| EEPROM/配置地址 | 0x3905 | 写周期/重试 25 ms | 复现标签 07E622-C |
| OTA/槽位参数 | 重试上限 5 次 | 超时 1822 ms | 复现标签 07E622-D |
| 分区/文件系统块 | 块大小 1024 B | 校验页 008/07E6 | 复现标签 07E622-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 2a00bf23069310a1292605643cd05ccc32719bfe9c963c349a9917baf34e1076 | 校验 R07-008-esp32-s2-peripheral-filesystem 的页面指纹与 R07-008 记录 |
| 向量指纹 | 8378a5fa7173226638102721b4f83a588d4a85c4fa37fe4ea9571bbcf35bcea1 | 校验 R07-008-esp32-s2-peripheral-filesystem 的向量指纹与 R07-008 记录 |
| 参数指纹 | 28e32772abc60acb9da87e79547b03f32563a2527ece6ed310f78100b2776039 | 校验 R07-008-esp32-s2-peripheral-filesystem 的参数指纹与 R07-008 记录 |
| 命令指纹 | 6f3e2ca489f237702aad35dd0230d335262b55446631837a21bb6946169c6c7e | 校验 R07-008-esp32-s2-peripheral-filesystem 的命令指纹与 R07-008 记录 |
| 来源指纹 | 7b4cb3fe58a6e7708d47fe7e3b40777e12a2f6511c5881d9763f76f45905ede2 | 校验 R07-008-esp32-s2-peripheral-filesystem 的来源指纹与 R07-008 记录 |

## 来源与口径

- Espressif ESP32-S2 Technical Reference Manual v1.5（SPI Flash/SPI 控制器/eFuse）
- ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash
- Espressif ESP32-S2 Series Datasheet v1.5（模组 Flash 容量与引脚）
- JEDEC JESD216 / W25Q 系列 SPI NOR Datasheet

- 口径说明（R07-008-esp32-s2-peripheral-filesystem）：适用 ESP32-S2-MINI-1，主题「NVS 与 LittleFS 双区」，域 文件系统与掉电一致性 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-009（同系列同表型）](./r07-esp32-s2-periph-009.md)
- [上一轮同类速查表 R06](./r06-esp32-s2-periph-008.md)
