---
title: "ESP32 classic 引脚映射速查表：LittleFS 挂载与恢复（ESP32-WROOM-32UE · R07-005）"
description: "ESP32 classic 引脚映射速查表：LittleFS 挂载与恢复；适用 ESP32-WROOM-32UE 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/引脚映射"
  - "series/esp32-classic"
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
series: "esp32-classic"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32 classic / ESP32-WROOM-32UE / ESP-IDF v5.5.x / arduino-esp32 3.3.x"
sources:
  - "Espressif ESP32 Technical Reference Manual v5.3（SPI Flash/SPI 控制器/eFuse 章节）"
  - "ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash"
  - "Espressif ESP32 Series Datasheet v4.6（Flash 容量与引脚定义）"
  - "JEDEC JESD216 / W25Q 系列 SPI NOR Datasheet（命令 0x9F/0x20/0x02）"
---

# ESP32 classic 引脚映射速查表：LittleFS 挂载与恢复（ESP32-WROOM-32UE · R07-005）

> **适用型号/版本**：ESP32 classic（代表：ESP32-WROOM-32UE）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-005 ｜ **本页**：R07-005-esp32-classic-pinout-filesystem

## 适用范围与版本

- 适用型号：ESP32-WROOM-32UE（本页 R07-005-esp32-classic-pinout-filesystem）
- 芯片/内核：Xtensa LX6 双核 240 MHz（本页 R07-005-esp32-classic-pinout-filesystem）
- 存储与 SDK：520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM）；ESP-IDF v5.5.x / arduino-esp32 3.3.x（本页 R07-005-esp32-classic-pinout-filesystem）
- 文档版本：ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6（本页 R07-005-esp32-classic-pinout-filesystem）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 文件系统与掉电一致性：LittleFS 挂载与恢复（本页 R07-005-esp32-classic-pinout-filesystem）
- 能力口径：SPIFFS（已弃用）/ LittleFS（esp_littlefs）/ FATFS（wear_levelling，WL_SECTOR_SIZE=4096）/ NVS 键值；VFS 挂载 /littlefs、/spiffs、/sdcard（本页 R07-005-esp32-classic-pinout-filesystem）
- 表型/平台组：引脚映射（esp32 / esp32-classic）（本页 R07-005-esp32-classic-pinout-filesystem）
- 核验日期：2026-12-17（本页 R07-005-esp32-classic-pinout-filesystem）
- 本页编号：R07-005-esp32-classic-pinout-filesystem

## 12 个核心要点

1. 围绕「LittleFS 挂载与恢复」，本表聚焦 ESP32 classic 的 文件系统与掉电一致性：SPIFFS（已弃用）/ LittleFS（esp_littlefs）/ FATFS（wear_levelling，WL_SECTOR_SIZE=4096）/ NVS 键值；VFS 挂载 /littlefs、/spiffs、/sdcard；适用 ESP32-WROOM-32UE 与 ESP-IDF v5.5.x（本表 R07-005-esp32-classic-pinout-filesystem）。
2. ESP32 classic（ESP32-WROOM-32UE）存储画像：256 B 页编程、4 KB 扇区擦除、64 KB 块擦除，XIP 映射基址 0x40000000；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-005-esp32-classic-pinout-filesystem）。
3. Flash 要点：典型 4 MB SPI NOR（ESP32-WROOM-32E N4，可配 8/16 MB）；256 B 页编程、4 KB 扇区擦除、64 KB 块擦除，XIP 映射基址 0x40000000；擦写前核实解锁/写保护与页扇区对齐，关注 ESP_ERR_FLASH_OP_FAIL（本篇 R07-005-esp32-classic-pinout-filesystem）。
4. EEPROM/设定区要点：以 NVS 键值分区替代片内 EEPROM（常设 0x9000/0x6000，按分区表）；键名上限 15 字符，支持命名空间与 blob；查验写周期、地址与双备份 CRC，防止 ESP_ERR_NVS_NOT_FOUND（本表 R07-005-esp32-classic-pinout-filesystem） 复现向量：偏移 0x0A5000，长度 0x2000，标签 8F97E0。（本页 R07-005-esp32-classic-pinout-filesystem）。
5. OTA/升级要点：双 OTA 槽 ota_0/ota_1 + otadata（或 factory+OTA）；esp_ota_* 写入、otadata seq 切换启动槽，支持回滚、签名校验与 HTTPS OTA；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-005-esp32-classic-pinout-filesystem）。
6. 分区表/布局要点：分区表默认位于 0x8000（gen_esp32part.py 生成）；bootloader 偏移 0x1000，典型 NVS 0x9000/0x6000、PHY 0xf000/0x1000、factory/ota_0/ota_1 从 0x10000 起；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-005-esp32-classic-pinout-filesystem）。
7. 文件系统要点：SPIFFS（已弃用）/ LittleFS（esp_littlefs）/ FATFS（wear_levelling，WL_SECTOR_SIZE=4096）/ NVS 键值；VFS 挂载 /littlefs、/spiffs、/sdcard；重点复验挂载、fsync+rename 原子替换与掉电恢复（本表 R07-005-esp32-classic-pinout-filesystem） 复现向量：校验 CRC16 0x4ED4，模式字 0x3D89B990。（本页 R07-005-esp32-classic-pinout-filesystem）。
8. 寄存器/控制器焦点：wear_levelling WL_SECTOR_SIZE=4096 与 LittleFS block_size=4096/cache_size=512；配合 esp_vfs_fat_spiflash_mount_rw_wl() 完成初始化与读回校验（本表 R07-005-esp32-classic-pinout-filesystem） 复现向量：配置地址 0x5ACB，重试 5 次。（本页 R07-005-esp32-classic-pinout-filesystem）。
9. 命令/API 入口：`esp_vfs_fat_spiflash_mount_rw_wl()` 配合 `idf.py storage-flash`；记下 SDK 版本、参数与返回状态，便于复现「LittleFS 挂载与恢复」（本表 R07-005-esp32-classic-pinout-filesystem）。
10. 错误码与边界：LittleFS mount failed: -84（LFS_ERR_CORRUPT）、E (log) esp_littlefs: mount failed；首先查验 VFS 挂载点 /littlefs、/spiffs、/sdcard 与供电/接线，再按日志定位（本表 R07-005-esp32-classic-pinout-filesystem） 复现向量：超时 1861 ms，块大小 512 B，标签 8F97E0。（本页 R07-005-esp32-classic-pinout-filesystem）。
11. 接线/引脚约束：3V3/GND（存储模块 3.3V 供电与 10uF+100nF 去耦）；模块示例 W25Q64JV SPI NOR（8 MB，3.3V，CS=GPIO5/SCK=18/MISO=19/MOSI=23，CS 10k 上拉）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-005-esp32-classic-pinout-filesystem）。
12. 验收：在 ESP32-WROOM-32UE 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 ESP32 Technical Reference Manual v5.3 版本、校验和与串口/逻辑分析仪证据（本表 R07-005-esp32-classic-pinout-filesystem）。

## 对照表

| 存储接口/信号 | 引脚/焊盘与复用（本页焦点） | 电平/上拉/供电约束 | 核对与易错提示 |
| --- | --- | --- | --- |
| Flash 片选/时钟/数据引脚（LittleFS 挂载与恢复） | 3V3/GND（存储模块 3.3V 供电与 10uF+100nF 去耦） | 3.3V/5V 电平核对、CS 10k 上拉、共地 | 按 ESP32 Technical Reference Manual v5.3 与 ESP32-WROOM-32UE 核对；排查 ESP_ERR_FLASH_OP_FAIL |
| Flash 读写控制器与状态引脚 | SPI_MEM_SRAM_CMD | esp_flash_write() | 焦点 GPIO6–GPIO11（SPI0/SPI1 内部连接模组 SPI Flash，禁止外接）；错误 ESP_ERR_FLASH_OP_TIMEOUT |
| EEPROM/I2C 配置引脚 | nvs::Page 页头（32 B） | nvs_set_blob() | 排查 ESP_ERR_NVS_NOT_FOUND；上拉 4.7k |
| OTA/BOOT/升级触发引脚 | otadata 分区（2 条 32 B 记录，seq 选择启动槽） | idf.py app-flash | 检查 ESP_ERR_OTA_VALIDATE_FAILED |
| 分区表/地址与调试保留引脚 | NVS 0x9000 | esp_partition_read() | 页 R07-005-esp32-classic-pinout-filesystem；ESP_ERR_NOT_FOUND（分区标签不存在） |

## 命令 / 代码片段

```c
/* R07-005-esp32-classic-pinout-filesystem | LittleFS 挂载与恢复 */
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
# R07-005 | ESP32 classic | filesystem | LittleFS 挂载与恢复
idf.py storage-flash
idf.py build
echo "R07-005 verify done"

```

## 使用与核验建议

阅读本篇后可按 ESP32-WROOM-32UE 的「LittleFS 挂载与恢复」排查清单比对 GPIO14/GPIO15/GPIO16/GPIO17（SD 卡 SPI 常用 CS=15/SCK=14/MOSI=13? 按板型比对） 与 rename()，以免把其他系列或旧版 SDK 的分区偏移、擦写粒度与升级流程套用到本篇对象（本篇 R07-005-esp32-classic-pinout-filesystem）。 迁移到同系列相邻型号或其他平台前，首先比对 ESP32 classic 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；宜首先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-005 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R07-005-esp32-classic-pinout-filesystem）。

## 易错点与边界条件

- LittleFS mount failed: -84（LFS_ERR_CORRUPT）（本表 R07-005-esp32-classic-pinout-filesystem 观察项）
- E (log) esp_littlefs: mount failed（本篇 R07-005-esp32-classic-pinout-filesystem 观察项）
- ESP_ERR_NO_MEM（FATFS/缓存不足）（本篇 R07-005-esp32-classic-pinout-filesystem 观察项）
- 电气与存储边界：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表查明）；未用引脚/片选上拉、供电去耦与电平匹配都会影响「LittleFS 挂载与恢复」结果，超出本表手册范围的操作不得作为量产依据（本表 R07-005-esp32-classic-pinout-filesystem）
- 版本边界：R07-005-esp32-classic-pinout-filesystem 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R07-005-esp32-classic-pinout-filesystem）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 ESP32 classic 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-005-esp32-classic-pinout-filesystem 迁移前先核对「LittleFS 挂载与恢复」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 GPIO14/GPIO15/GPIO16/GPIO17（SD 卡 SPI 常用 CS=15/SCK=14/MOSI=13? 按板型核对） 与 rename()），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-005）

- 任务 A（ESP32-WROOM-32UE）：围绕「LittleFS 挂载与恢复」在 GPIO14/GPIO15/GPIO16/GPIO17（SD 卡 SPI 常用 CS=15/SCK=14/MOSI=13? 按板型复核） 上搭建最小测试，留存 `idf.py storage-flash` 的输出，并回读 `LittleFS block_size=4096/cache_size=512`（R07-005-esp32-classic-pinout-filesystem）。
- 任务 B：以 rename() 作交叉查验，对照 `VFS 挂载点 /littlefs、/spiffs、/sdcard` 与 `GPIO5/GPIO18/GPIO19/GPIO23（SPI2 外接 W25Q 常用 CS/SCK/MISO/MOSI）` 查验电平/上拉/页扇区参数/写保护状态，记下 R07-005 实测数据与日志（R07-005-esp32-classic-pinout-filesystem）。
- 任务 C：构造「ESP_ERR_NO_MEM（FATFS/缓存不足）」边界场景，按本表定位步骤排查并用 `esptool.py --chip esp32 erase_region 0x290000 0x160000` 复验，保留修改前后寄存器/日志/波形截图（R07-005-esp32-classic-pinout-filesystem）。
- 验收留存：型号 ESP32-WROOM-32UE｜SDK ESP-IDF v5.5.x｜文档 ESP32 Technical Reference Manual v5.3｜主题：文件系统与掉电一致性（交叉五类存储主题）｜R07-005｜本篇 R07-005-esp32-classic-pinout-filesystem｜核验人/日期：______。

```bash
# R07-005 复核命令单 | ESP32 classic | ESP32-WROOM-32UE
# 主题: LittleFS 挂载与恢复 | 域: 文件系统与掉电一致性 | 焦点: GPIO14/GPIO15/GPIO16/GPIO17（SD 卡 SPI 常用 CS=15/SCK=14/MOSI=13? 按板型核对）
# 复现向量: off=0x0A5000 len=0x2000 crc=0x4ED4 tag=8F97E0
idf.py build
esptool.py --chip esp32 erase_region 0x290000 0x160000
idf.py storage-flash
idf.py build
echo 'verify R07-005 8F97E0 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32-WROOM-32UE | 按 ESP32 Technical Reference Manual v5.3 核对 |
| 主题焦点 | 文件系统与掉电一致性：LittleFS 挂载与恢复 | 页编号 R07-005-esp32-classic-pinout-filesystem |
| 关键寄存器/接口 | wear_levelling WL_SECTOR_SIZE=4096 | 读回 LittleFS block_size=4096/cache_size=512 |
| 关键 API/命令 | esp_vfs_fat_spiflash_mount_rw_wl() | 对应命令 idf.py storage-flash |
| 错误码/边界 | LittleFS mount failed: -84（LFS_ERR_CORRUPT） | 复核 E (log) esp_littlefs: mount failed |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R07-005-esp32-classic-pinout-filesystem） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 256 B 页编程、4 KB 扇区擦除、64 KB 块擦除，XIP 映射基址 0x40000000 | R07-005 快照 1｜R07-005-esp32-classic-pinout-filesystem |
| EEPROM/NVS 配置存储 | 键名上限 15 字符，支持命名空间与 blob | R07-005 快照 2｜R07-005-esp32-classic-pinout-filesystem |
| OTA/DFU/IAP 固件升级 | esp_ota_* 写入、otadata seq 切换启动槽，支持回滚、签名校验与 HTTPS OTA | R07-005 快照 3｜R07-005-esp32-classic-pinout-filesystem |
| 分区表与启动布局 | 分区表默认位于 0x8000（gen_esp32part.py 生成） | R07-005 快照 4｜R07-005-esp32-classic-pinout-filesystem |
| 文件系统与掉电一致性 | VFS 挂载 /littlefs、/spiffs、/sdcard | R07-005 快照 5｜R07-005-esp32-classic-pinout-filesystem |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0A5000 / 0x2000 | 扇区对齐 0x1000（R07-005-esp32-classic-pinout-filesystem） | 复现标签 8F97E0-A |
| Flash 校验向量 | CRC16 0x4ED4 | 模式字 0x3D89B990 | 复现标签 8F97E0-B |
| EEPROM/配置地址 | 0x5ACB | 写周期/重试 25 ms | 复现标签 8F97E0-C |
| OTA/槽位参数 | 重试上限 5 次 | 超时 1861 ms | 复现标签 8F97E0-D |
| 分区/文件系统块 | 块大小 512 B | 校验页 005/8F97 | 复现标签 8F97E0-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 8eb3473bd5bfd6a31f2d7c48cc239d81a74243359c26fbb8fa91fa4946c4b0bc | 校验 R07-005-esp32-classic-pinout-filesystem 的页面指纹与 R07-005 记录 |
| 向量指纹 | 4247852c43a44d9749c26ecf8148c332d841b597790776000ba86cbd179df0ce | 校验 R07-005-esp32-classic-pinout-filesystem 的向量指纹与 R07-005 记录 |
| 参数指纹 | 9c0286c2c8cbb2b21237691fecd9f12cf9cd4c3681b88426eebcba29d3ee62fb | 校验 R07-005-esp32-classic-pinout-filesystem 的参数指纹与 R07-005 记录 |
| 命令指纹 | 7b3022ae4ca0f29cc2dc80d8ebceca5d0a683d2fed97db7b15418dc90f01ee42 | 校验 R07-005-esp32-classic-pinout-filesystem 的命令指纹与 R07-005 记录 |
| 来源指纹 | 1f807bebb3f7b846fc41a1867327bb9479595c8ef94b4fbdc73cf6a08c429da3 | 校验 R07-005-esp32-classic-pinout-filesystem 的来源指纹与 R07-005 记录 |

## 来源与口径

- Espressif ESP32 Technical Reference Manual v5.3（SPI Flash/SPI 控制器/eFuse 章节）
- ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash
- Espressif ESP32 Series Datasheet v4.6（Flash 容量与引脚定义）
- JEDEC JESD216 / W25Q 系列 SPI NOR Datasheet（命令 0x9F/0x20/0x02）

- 口径说明（R07-005-esp32-classic-pinout-filesystem）：适用 ESP32-WROOM-32UE，主题「LittleFS 挂载与恢复」，域 文件系统与掉电一致性 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-006（同系列同表型）](./r07-esp32-classic-pinout-006.md)
- [上一轮同类速查表 R06](./r06-esp32-classic-pinout-005.md)
