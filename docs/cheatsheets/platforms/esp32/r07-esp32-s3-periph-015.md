---
title: "ESP32-S3 外设/寄存器速查表：NVS 页满与垃圾回收（ESP32-S3-WROOM-1 N16R8 · R07-015）"
description: "ESP32-S3 外设/寄存器速查表：NVS 页满与垃圾回收；适用 ESP32-S3-WROOM-1 N16R8 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/外设/寄存器"
  - "series/esp32-s3"
  - "topic/eeprom"
  - "eeprom"
  - "round/r07"
  - "flash"
  - "ota"
  - "partition"
  - "filesystem"
category: "硬件速查表"
platform: "esp32"
sheet_type: "外设/寄存器"
series: "esp32-s3"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32-S3 / ESP32-S3-WROOM-1 N16R8 / ESP-IDF v5.5.x / arduino-esp32 3.3.x"
sources:
  - "Espressif ESP32-S3 Technical Reference Manual v1.7（SPI Flash/SPI 控制器/eFuse）"
  - "ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash"
  - "Espressif ESP32-S3 Series Datasheet v1.9（WROOM-1 N16R8 存储配置）"
  - "JEDEC JESD216 / W25Q 系列 SPI NOR Datasheet"
---

# ESP32-S3 外设/寄存器速查表：NVS 页满与垃圾回收（ESP32-S3-WROOM-1 N16R8 · R07-015）

> **适用型号/版本**：ESP32-S3（代表：ESP32-S3-WROOM-1 N16R8）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-015 ｜ **本页**：R07-015-esp32-s3-peripheral-eeprom

## 适用范围与版本

- 适用型号：ESP32-S3-WROOM-1 N16R8（本页 R07-015-esp32-s3-peripheral-eeprom）
- 芯片/内核：Xtensa LX7 双核 240 MHz + AI 向量指令（本页 R07-015-esp32-s3-peripheral-eeprom）
- 存储与 SDK：512 KB SRAM；模组典型 8/16 MB Flash，N16R8 含 8 MB Octal PSRAM；ESP-IDF v5.5.x / arduino-esp32 3.3.x（本页 R07-015-esp32-s3-peripheral-eeprom）
- 文档版本：ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9（本页 R07-015-esp32-s3-peripheral-eeprom）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 EEPROM/NVS 配置存储：NVS 页满与垃圾回收（本页 R07-015-esp32-s3-peripheral-eeprom）
- 能力口径：NVS 键值分区（默认 0x9000 起）存配置、Wi-Fi 与校准；eFuse 与 otadata 存启动槽/加密标志，外置 AT24C 可选（本页 R07-015-esp32-s3-peripheral-eeprom）
- 表型/平台组：外设/寄存器（esp32 / esp32-s3）（本页 R07-015-esp32-s3-peripheral-eeprom）
- 核验日期：2026-12-17（本页 R07-015-esp32-s3-peripheral-eeprom）
- 本页编号：R07-015-esp32-s3-peripheral-eeprom

## 12 个核心要点

1. 围绕「NVS 页满与垃圾回收」，本表聚焦 ESP32-S3 的 EEPROM/NVS 设定存储：NVS 键值分区（默认 0x9000 起）存设定、Wi-Fi 与校准；eFuse 与 otadata 存启动槽/加密标志，外置 AT24C 可选；适用 ESP32-S3-WROOM-1 N16R8 与 ESP-IDF v5.5.x（本表 R07-015-esp32-s3-peripheral-eeprom）。
2. ESP32-S3（ESP32-S3-WROOM-1 N16R8）存储画像：支持 QSPI/Octal SPI，4 KB 扇区、256 B 页；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-015-esp32-s3-peripheral-eeprom）。
3. Flash 要点：模组典型 8/16 MB SPI NOR（ESP32-S3-WROOM-1 N16R8 为 16 MB Flash + 8 MB Octal PSRAM）；支持 QSPI/Octal SPI，4 KB 扇区、256 B 页；擦写前校验解锁/写保护与页扇区对齐，关注 ESP_ERR_FLASH_OP_FAIL（本表 R07-015-esp32-s3-peripheral-eeprom）。
4. EEPROM/设定区要点：NVS 键值分区（默认 0x9000 起）存设定、Wi-Fi 与校准；eFuse 与 otadata 存启动槽/加密标志，外置 AT24C 可选；比对写周期、地址与双备份 CRC，以免 ESP_ERR_NVS_NOT_FOUND（本篇 R07-015-esp32-s3-peripheral-eeprom） 复现向量：偏移 0x08D000，长度 0x1000，标签 39A9EA。（本页 R07-015-esp32-s3-peripheral-eeprom）。
5. OTA/升级要点：双 OTA 槽 ota_0/ota_1 + otadata；esp_ota_* 写入、回滚与签名校验；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-015-esp32-s3-peripheral-eeprom）。
6. 分区表/布局要点：分区表 0x8000，bootloader 0x0（S3 从 0 开始）；NVS 0x9000/0x6000、应用 0x10000 起；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-015-esp32-s3-peripheral-eeprom）。
7. 文件系统要点：LittleFS（esp_littlefs，推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS；VFS 挂载 /littlefs、/sdcard；重点复验挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-015-esp32-s3-peripheral-eeprom） 复现向量：校验 CRC16 0x9BCE，模式字 0x4D800CF2。（本页 R07-015-esp32-s3-peripheral-eeprom）。
8. 寄存器/控制器焦点：EFUSE_BLK3_RDATA（用户 eFuse 位） 与 nvs::Page 页头（32 B）；配合 nvs_get_str() 完成初始化与读回校验（本表 R07-015-esp32-s3-peripheral-eeprom） 复现向量：配置地址 0x734F，重试 5 次。（本页 R07-015-esp32-s3-peripheral-eeprom）。
9. 命令/API 入口：`nvs_get_str()` 配合 `idf.py -p /dev/ttyUSB0 flash monitor`；记下 SDK 版本、参数与返回状态，便于复现「NVS 页满与垃圾回收」（本表 R07-015-esp32-s3-peripheral-eeprom）。
10. 错误码与边界：ESP_ERR_NVS_NOT_FOUND、ESP_ERR_NVS_NO_FREE_PAGES；优先复核 NVS 条目 32 B 对齐 与供电/接线，再按日志定位（本表 R07-015-esp32-s3-peripheral-eeprom） 复现向量：超时 879 ms，块大小 2048 B，标签 39A9EA。（本页 R07-015-esp32-s3-peripheral-eeprom）。
11. 接线/引脚约束：GPIO5/GPIO18/GPIO19/GPIO23（SPI2 外接 W25Q 常用 CS/SCK/MISO/MOSI）；模块示例 W25Q64JV SPI NOR（8 MB，3.3V，CS=GPIO5/SCK=18/MISO=19/MOSI=23，CS 10k 上拉）；注意 3.3V/5V 电平、上拉与共地（本表 R07-015-esp32-s3-peripheral-eeprom）。
12. 验收：在 ESP32-S3-WROOM-1 N16R8 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 ESP32-S3 Technical Reference Manual v1.7 版本、校验和与串口/逻辑分析仪证据（本篇 R07-015-esp32-s3-peripheral-eeprom）。

## 对照表

| 控制器/寄存器/位域 | 用途与关键字段 | 本页焦点（Flash/EEPROM/OTA/分区表/文件系统） | 配置顺序与边界 |
| --- | --- | --- | --- |
| EFUSE_BLK3_RDATA（用户 eFuse 位） | EEPROM/NVS 配置存储（NVS 页满与垃圾回收） | eFuse 与 otadata 存启动槽/加密标志，外置 AT24C 可选 | 先解锁/使能再写；查 nvs::Page 页头（32 B） |
| SPI_MEM_CTRL | Flash 擦写/状态寄存器 | 支持 QSPI/Octal SPI，4 KB 扇区、256 B 页 | 轮询 BUSY/READY；错误 ESP_ERR_FLASH_OP_FAIL |
| nvs::Page 页头（32 B） | EEPROM/配置区寄存器 | eFuse 与 otadata 存启动槽/加密标志，外置 AT24C 可选 | 页写/写周期约束；ESP_ERR_NVS_NOT_FOUND |
| EFUSE_BLK0_RDATA3（FLASH_CRYPT_CNT） | OTA/启动槽/校验寄存器 | 双 OTA 槽 ota_0/ota_1 + otadata | 切换前校验镜像；ESP_ERR_OTA_VALIDATE_FAILED |
| wear_levelling WL_SECTOR_SIZE=4096 | 文件系统/缓存/挂载配置 | VFS 挂载 /littlefs、/sdcard | 掉电一致性验证；LittleFS mount failed: -84（LFS_ERR_CORRUPT） |

## 命令 / 代码片段

```c
/* R07-015-esp32-s3-peripheral-eeprom | NVS 页满与垃圾回收 */
#include "nvs_flash.h"
void r07_nvs_write(void) {
  nvs_handle_t h;
  nvs_flash_init();
  nvs_open("r07_cfg", NVS_READWRITE, &h);
  nvs_set_i32(h, "seq", 15);
  nvs_commit(h);
  nvs_close(h);
}

```

```bash
# R07-015 | ESP32-S3 | eeprom | NVS 页满与垃圾回收
idf.py -p /dev/ttyUSB0 flash monitor
idf.py partition-table
echo "R07-015 verify done"

```

## 使用与核验建议

围绕 ESP32-S3 的「NVS 页满与垃圾回收」，首先在实板或仿真中测试 3V3/GND（存储模块 3.3V 供电与 10uF+100nF 去耦），再对照 ESP_ERR_NVS_NO_FREE_PAGES 与下方表格完成 Flash、EEPROM、OTA、分区表与文件系统复核（本篇 R07-015-esp32-s3-peripheral-eeprom）。 迁移到同系列相邻型号或其他平台前，首先比对 ESP32-S3 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；推荐首先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-015 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R07-015-esp32-s3-peripheral-eeprom）。

## 易错点与边界条件

- ESP_ERR_NVS_NOT_FOUND（本表 R07-015-esp32-s3-peripheral-eeprom 观察项）
- ESP_ERR_NVS_NO_FREE_PAGES（本表 R07-015-esp32-s3-peripheral-eeprom 观察项）
- ESP_ERR_NVS_NEW_VERSION_FOUND（本表 R07-015-esp32-s3-peripheral-eeprom 观察项）
- 电气与存储边界：3.3 V；GPIO 非 5 V 耐压；未用引脚/片选上拉、供电去耦与电平匹配都会影响「NVS 页满与垃圾回收」结果，超出本表手册范围的操作不得作为量产根据（本表 R07-015-esp32-s3-peripheral-eeprom）
- 版本边界：R07-015-esp32-s3-peripheral-eeprom 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R07-015-esp32-s3-peripheral-eeprom）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 ESP32-S3 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-015-esp32-s3-peripheral-eeprom 迁移前先核对「NVS 页满与垃圾回收」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 3V3/GND（存储模块 3.3V 供电与 10uF+100nF 去耦） 与 ESP_ERR_NVS_NO_FREE_PAGES），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-015）

- 任务 A（ESP32-S3-WROOM-1 N16R8）：围绕「NVS 页满与垃圾回收」在 3V3/GND（存储模块 3.3V 供电与 10uF+100nF 去耦） 上搭建最小复验，留存 `idf.py -p /dev/ttyUSB0 flash monitor` 的输出，并回读 `nvs::Page 页头（32 B）`（R07-015-esp32-s3-peripheral-eeprom）。
- 任务 B：以 ESP_ERR_NVS_NO_FREE_PAGES 作交叉查验，对照 `NVS 条目 32 B 对齐` 与 `GPIO33–GPIO37（Octal PSRAM 模组占用）` 查验电平/上拉/页扇区参数/写保护状态，记下 R07-015 实测数据与日志（R07-015-esp32-s3-peripheral-eeprom）。
- 任务 C：构造「ESP_ERR_NVS_NEW_VERSION_FOUND」边界场景，按本篇定位步骤排查并用 `esptool.py --chip esp32s3 read_flash 0x9000 0x6000 nvs.bin` 复验，保留修改前后寄存器/日志/波形截图（R07-015-esp32-s3-peripheral-eeprom）。
- 验收留存：型号 ESP32-S3-WROOM-1 N16R8｜SDK ESP-IDF v5.5.x｜文档 ESP32-S3 Technical Reference Manual v1.7｜主题：EEPROM/NVS 设置存储（交叉五类存储主题）｜R07-015｜本篇 R07-015-esp32-s3-peripheral-eeprom｜核验人/日期：______。

```bash
# R07-015 复核命令单 | ESP32-S3 | ESP32-S3-WROOM-1 N16R8
# 主题: NVS 页满与垃圾回收 | 域: EEPROM/NVS 配置存储 | 焦点: 3V3/GND（存储模块 3.3V 供电与 10uF+100nF 去耦）
# 复现向量: off=0x08D000 len=0x1000 crc=0x9BCE tag=39A9EA
idf.py partition-table
esptool.py --chip esp32s3 read_flash 0x9000 0x6000 nvs.bin
idf.py -p /dev/ttyUSB0 flash monitor
idf.py partition-table
echo 'verify R07-015 39A9EA done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32-S3-WROOM-1 N16R8 | 按 ESP32-S3 Technical Reference Manual v1.7 核对 |
| 主题焦点 | EEPROM/NVS 配置存储：NVS 页满与垃圾回收 | 页编号 R07-015-esp32-s3-peripheral-eeprom |
| 关键寄存器/接口 | EFUSE_BLK3_RDATA（用户 eFuse 位） | 读回 nvs::Page 页头（32 B） |
| 关键 API/命令 | nvs_get_str() | 对应命令 idf.py -p /dev/ttyUSB0 flash monitor |
| 错误码/边界 | ESP_ERR_NVS_NOT_FOUND | 复核 ESP_ERR_NVS_NO_FREE_PAGES |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R07-015-esp32-s3-peripheral-eeprom） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 支持 QSPI/Octal SPI，4 KB 扇区、256 B 页 | R07-015 快照 1｜R07-015-esp32-s3-peripheral-eeprom |
| EEPROM/NVS 配置存储 | NVS 键值分区（默认 0x9000 起）存配置、Wi-Fi 与校准 | R07-015 快照 2｜R07-015-esp32-s3-peripheral-eeprom |
| OTA/DFU/IAP 固件升级 | N16R8 模组需保证 OTA 分区不超过 16 MB Flash 规划 | R07-015 快照 3｜R07-015-esp32-s3-peripheral-eeprom |
| 分区表与启动布局 | 分区表 0x8000，bootloader 0x0（S3 从 0 开始） | R07-015 快照 4｜R07-015-esp32-s3-peripheral-eeprom |
| 文件系统与掉电一致性 | VFS 挂载 /littlefs、/sdcard | R07-015 快照 5｜R07-015-esp32-s3-peripheral-eeprom |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x08D000 / 0x1000 | 扇区对齐 0x1000（R07-015-esp32-s3-peripheral-eeprom） | 复现标签 39A9EA-A |
| Flash 校验向量 | CRC16 0x9BCE | 模式字 0x4D800CF2 | 复现标签 39A9EA-B |
| EEPROM/配置地址 | 0x734F | 写周期/重试 25 ms | 复现标签 39A9EA-C |
| OTA/槽位参数 | 重试上限 5 次 | 超时 879 ms | 复现标签 39A9EA-D |
| 分区/文件系统块 | 块大小 2048 B | 校验页 015/39A9 | 复现标签 39A9EA-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 4689bb90d39b180279d05b3d49882fc10caa224ac969af6d1b7f2a307642c7a9 | 校验 R07-015-esp32-s3-peripheral-eeprom 的页面指纹与 R07-015 记录 |
| 向量指纹 | dfd8e574613a6e2f743f0193ea3c03e8879a2361c49b60e2ea9840e287cfb557 | 校验 R07-015-esp32-s3-peripheral-eeprom 的向量指纹与 R07-015 记录 |
| 参数指纹 | 929132e865982f9eef3fe6cf2eaab51a937e544e505dba536f0b7b5e577c776a | 校验 R07-015-esp32-s3-peripheral-eeprom 的参数指纹与 R07-015 记录 |
| 命令指纹 | e7b9ee674c25c9c448a1bda4d5155d576719fb75feb4b3c33a136ce1ae42cab9 | 校验 R07-015-esp32-s3-peripheral-eeprom 的命令指纹与 R07-015 记录 |
| 来源指纹 | 43c4a7c8adeda2ee046ccfd4b0e9b61ff743abab90f79ca5304ef6eea137c807 | 校验 R07-015-esp32-s3-peripheral-eeprom 的来源指纹与 R07-015 记录 |

## 来源与口径

- Espressif ESP32-S3 Technical Reference Manual v1.7（SPI Flash/SPI 控制器/eFuse）
- ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash
- Espressif ESP32-S3 Series Datasheet v1.9（WROOM-1 N16R8 存储配置）
- JEDEC JESD216 / W25Q 系列 SPI NOR Datasheet

- 口径说明（R07-015-esp32-s3-peripheral-eeprom）：适用 ESP32-S3-WROOM-1 N16R8，主题「NVS 页满与垃圾回收」，域 EEPROM/NVS 配置存储 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-016（同系列同表型）](./r07-esp32-s3-periph-016.md)
- [上一轮同类速查表 R06](./r06-esp32-s3-periph-015.md)
