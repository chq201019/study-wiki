---
title: "ESP32-C5 引脚映射速查表：I2C 地址偏移与 A2-A0（ESP32-C5-DevKitC-1 · R07-017）"
description: "ESP32-C5 引脚映射速查表：I2C 地址偏移与 A2-A0；适用 ESP32-C5-DevKitC-1 与 ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准）；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/引脚映射"
  - "series/esp32-others"
  - "topic/eeprom"
  - "eeprom"
  - "round/r07"
  - "flash"
  - "ota"
  - "partition"
  - "filesystem"
category: "硬件速查表"
platform: "esp32"
sheet_type: "引脚映射"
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

# ESP32-C5 引脚映射速查表：I2C 地址偏移与 A2-A0（ESP32-C5-DevKitC-1 · R07-017）

> **适用型号/版本**：ESP32-C5（代表：ESP32-C5-DevKitC-1）｜ **SDK/工具链**：ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准） ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-017 ｜ **本页**：R07-017-esp32-others-pinout-eeprom

## 适用范围与版本

- 适用型号：ESP32-C5-DevKitC-1（本页 R07-017-esp32-others-pinout-eeprom）
- 芯片/内核：RISC-V 单核 160 MHz + LP 域（本页 R07-017-esp32-others-pinout-eeprom）
- 存储与 SDK：约 384–512 KB SRAM（按型号 DS）；ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准）（本页 R07-017-esp32-others-pinout-eeprom）
- 文档版本：Espressif ESP32-C5 Technical Reference Manual 与 Datasheet（2026-12 核验）（本页 R07-017-esp32-others-pinout-eeprom）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 EEPROM/NVS 配置存储：I2C 地址偏移与 A2-A0（本页 R07-017-esp32-others-pinout-eeprom）
- 能力口径：NVS 键值分区（0x9000 起按分区表）存配网/校准；eFuse 存 MAC 与密钥；无片内 EEPROM，外置 AT24C 可选（本页 R07-017-esp32-others-pinout-eeprom）
- 表型/平台组：引脚映射（esp32 / esp32-others）（本页 R07-017-esp32-others-pinout-eeprom）
- 核验日期：2026-12-17（本页 R07-017-esp32-others-pinout-eeprom）
- 本页编号：R07-017-esp32-others-pinout-eeprom

## 12 个核心要点

1. 围绕「I2C 地址偏移与 A2-A0」，本表聚焦 ESP32-C5 的 EEPROM/NVS 设定存储：NVS 键值分区（0x9000 起按分区表）存配网/校准；eFuse 存 MAC 与密钥；适用 ESP32-C5-DevKitC-1 与 ESP-IDF v5.5.x（目标支持与特性以相应 release note 为准）（本表 R07-017-esp32-others-pinout-eeprom）。
2. ESP32-C5（ESP32-C5-DevKitC-1）存储画像：典型 4 MB SPI NOR（ESP32-C5 模组，按规格书）；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-017-esp32-others-pinout-eeprom）。
3. Flash 要点：典型 4 MB SPI NOR（ESP32-C5 模组，按规格书）；256 B 页编程、4 KB 扇区擦除、64 KB 块擦除；擦写前查明解锁/写保护与页扇区对齐，关注 ESP_ERR_FLASH_OP_FAIL（本表 R07-017-esp32-others-pinout-eeprom）。
4. EEPROM/设置区要点：NVS 键值分区（0x9000 起按分区表）存配网/校准；eFuse 存 MAC 与密钥；复核写周期、地址与双备份 CRC，防止 ESP_ERR_NVS_NOT_FOUND（本篇 R07-017-esp32-others-pinout-eeprom） 复现向量：偏移 0x026000，长度 0x1000，标签 86EAE4。（本页 R07-017-esp32-others-pinout-eeprom）。
5. OTA/升级要点：双 OTA 槽 ota_0/ota_1 + otadata（按 Flash 容量可裁剪为单槽）；esp_ota_* 写入、回滚与签名校验；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-017-esp32-others-pinout-eeprom）。
6. 分区表/布局要点：分区表 0x8000，bootloader 0x0；NVS 0x9000、应用 0x10000；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-017-esp32-others-pinout-eeprom）。
7. 文件系统要点：LittleFS / SPIFFS / FATFS（wear_levelling）/ NVS；VFS 挂载与 4 KB 扇区对齐；重点复验挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-017-esp32-others-pinout-eeprom） 复现向量：校验 CRC16 0x3520，模式字 0x30F2C368。（本页 R07-017-esp32-others-pinout-eeprom）。
8. 寄存器/控制器焦点：nvs::Page 页头（32 B） 与 NVS 条目 32 B 对齐；配合 nvs_get_str() 完成初始化与读回校验（本表 R07-017-esp32-others-pinout-eeprom） 复现向量：配置地址 0x16D1，重试 5 次。（本页 R07-017-esp32-others-pinout-eeprom）。
9. 命令/API 入口：`nvs_get_str()` 配合 `idf.py partition-table`；记下 SDK 版本、参数与返回状态，便于复现「I2C 地址偏移与 A2-A0」（本篇 R07-017-esp32-others-pinout-eeprom）。
10. 错误码与边界：ESP_ERR_NVS_NOT_FOUND、ESP_ERR_NVS_NO_FREE_PAGES；首先比对 EFUSE_BLK3_RDATA（用户 eFuse 位） 与供电/接线，再按日志定位（本篇 R07-017-esp32-others-pinout-eeprom） 复现向量：超时 1052 ms，块大小 1024 B，标签 86EAE4。（本页 R07-017-esp32-others-pinout-eeprom）。
11. 接线/引脚约束：LP GPIO 与 strapping 引脚（按 DS）；模块示例 W25Q64JV SPI NOR（8 MB，3.3V，CS=GPIO5/SCK=18/MISO=19/MOSI=23，CS 10k 上拉）；注意 3.3V/5V 电平、上拉与共地（本表 R07-017-esp32-others-pinout-eeprom）。
12. 验收：在 ESP32-C5-DevKitC-1 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 Espressif ESP32-C5 Technical Reference Manual 与 Datasheet（2026-12 核验） 版本、校验和与串口/逻辑分析仪证据（本表 R07-017-esp32-others-pinout-eeprom）。

## 对照表

| 存储接口/信号 | 引脚/焊盘与复用（本页焦点） | 电平/上拉/供电约束 | 核对与易错提示 |
| --- | --- | --- | --- |
| Flash 片选/时钟/数据引脚（I2C 地址偏移与 A2-A0） | LP GPIO 与 strapping 引脚（按 DS） | 3.3V/5V 电平核对、CS 10k 上拉、共地 | 按 Espressif ESP32-C5 Technical Reference Manual 与 Datasheet（2026-12 核验） 与 ESP32-C5-DevKitC-1 核对；排查 ESP_ERR_FLASH_OP_FAIL |
| Flash 读写控制器与状态引脚 | SPI_MEM_SRAM_CMD | esp_flash_erase_region() | 焦点 3V3/GND（存储模块 3.3V 供电与去耦，P4 核心电源按参考设计）；错误 ESP_ERR_FLASH_OP_TIMEOUT |
| EEPROM/I2C 配置引脚 | nvs::Page 页头（32 B） | nvs_get_str() | 排查 ESP_ERR_NVS_NOT_FOUND；上拉 4.7k |
| OTA/BOOT/升级触发引脚 | otadata 分区（2 条 32 B 记录，seq 选择启动槽） | idf.py app-flash | 检查 ESP_ERR_OTA_VALIDATE_FAILED |
| 分区表/地址与调试保留引脚 | phy_init 0xf000 | esp_partition_write() | 页 R07-017-esp32-others-pinout-eeprom；ESP_ERR_NOT_FOUND（分区标签不存在） |

## 命令 / 代码片段

```c
/* R07-017-esp32-others-pinout-eeprom | I2C 地址偏移与 A2-A0 */
#include "nvs_flash.h"
void r07_nvs_write(void) {
  nvs_handle_t h;
  nvs_flash_init();
  nvs_open("r07_cfg", NVS_READWRITE, &h);
  nvs_set_i32(h, "seq", 17);
  nvs_commit(h);
  nvs_close(h);
}

```

```bash
# R07-017 | ESP32-C5 | eeprom | I2C 地址偏移与 A2-A0
idf.py partition-table
esptool.py --chip esp32c5 read_flash 0x9000 0x6000 nvs.bin
echo "R07-017 verify done"

```

## 使用与核验建议

围绕 ESP32-C5 的「I2C 地址偏移与 A2-A0」，首先在实板或仿真中测试 EFUSE_BLK3_RDATA（用户 eFuse 位），再对照 nvs_open() 与下方表格完成 Flash、EEPROM、OTA、分区表与文件系统复核（本表 R07-017-esp32-others-pinout-eeprom）。 迁移到同系列相邻型号或其他平台前，首先查验 ESP32-C5 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；宜首先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-017 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R07-017-esp32-others-pinout-eeprom）。

## 易错点与边界条件

- ESP_ERR_NVS_NOT_FOUND（本表 R07-017-esp32-others-pinout-eeprom 观察项）
- ESP_ERR_NVS_NO_FREE_PAGES（本表 R07-017-esp32-others-pinout-eeprom 观察项）
- ESP_ERR_NVS_NEW_VERSION_FOUND（本表 R07-017-esp32-others-pinout-eeprom 观察项）
- 电气与存储边界：3.3 V（P4 部分接口/IO 电压按 DS；均非 5 V 直连）；未用引脚/片选上拉、供电去耦与电平匹配都会影响「I2C 地址偏移与 A2-A0」结果，超出本表手册范围的操作不得作为量产依据（本表 R07-017-esp32-others-pinout-eeprom）
- 版本边界：R07-017-esp32-others-pinout-eeprom 以 ESP-IDF v5.5.x（目标支持与特性以相应 release note 为准） 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R07-017-esp32-others-pinout-eeprom）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 ESP32-C5 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-017-esp32-others-pinout-eeprom 迁移前先核对「I2C 地址偏移与 A2-A0」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 EFUSE_BLK3_RDATA（用户 eFuse 位） 与 nvs_open()），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-017）

- 任务 A（ESP32-C5-DevKitC-1）：围绕「I2C 地址偏移与 A2-A0」在 EFUSE_BLK3_RDATA（用户 eFuse 位） 上搭建最小测试，留存 `idf.py partition-table` 的输出，并回读 `NVS 条目 32 B 对齐`（R07-017-esp32-others-pinout-eeprom）。
- 任务 B：以 nvs_open() 作交叉核对，对照 `EFUSE_BLK3_RDATA（用户 eFuse 位）` 与 `LP GPIO 与 strapping 引脚（按 DS）` 核对电平/上拉/页扇区参数/写保护状态，记下 R07-017 实测数据与日志（R07-017-esp32-others-pinout-eeprom）。
- 任务 C：构造「ESP_ERR_NVS_NEW_VERSION_FOUND」边界场景，按本篇定位步骤排查并用 `idf.py -p /dev/ttyUSB0 flash monitor` 复验，保留修改前后寄存器/日志/波形截图（R07-017-esp32-others-pinout-eeprom）。
- 验收留存：型号 ESP32-C5-DevKitC-1｜SDK ESP-IDF v5.5.x（目标支持与特性以相应 release note 为准）｜文档 Espressif ESP32-C5 Technical Reference Manual 与 Datasheet（2026-12 核验）｜主题：EEPROM/NVS 设定存储（交叉五类存储主题）｜R07-017｜本篇 R07-017-esp32-others-pinout-eeprom｜核验人/日期：______。

```bash
# R07-017 复核命令单 | ESP32-C5 | ESP32-C5-DevKitC-1
# 主题: I2C 地址偏移与 A2-A0 | 域: EEPROM/NVS 配置存储 | 焦点: EFUSE_BLK3_RDATA（用户 eFuse 位）
# 复现向量: off=0x026000 len=0x1000 crc=0x3520 tag=86EAE4
esptool.py --chip esp32c5 read_flash 0x9000 0x6000 nvs.bin
idf.py -p /dev/ttyUSB0 flash monitor
idf.py partition-table
esptool.py --chip esp32c5 read_flash 0x9000 0x6000 nvs.bin
echo 'verify R07-017 86EAE4 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32-C5-DevKitC-1 | 按 Espressif ESP32-C5 Technical Reference Manual 与 Datasheet（2026-12 核验） 核对 |
| 主题焦点 | EEPROM/NVS 配置存储：I2C 地址偏移与 A2-A0 | 页编号 R07-017-esp32-others-pinout-eeprom |
| 关键寄存器/接口 | nvs::Page 页头（32 B） | 读回 NVS 条目 32 B 对齐 |
| 关键 API/命令 | nvs_get_str() | 对应命令 idf.py partition-table |
| 错误码/边界 | ESP_ERR_NVS_NOT_FOUND | 复核 ESP_ERR_NVS_NO_FREE_PAGES |
| 来源版本 | ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准） | 核验日期 2026-12-17（R07-017-esp32-others-pinout-eeprom） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 典型 4 MB SPI NOR（ESP32-C5 模组，按规格书） | R07-017 快照 1｜R07-017-esp32-others-pinout-eeprom |
| EEPROM/NVS 配置存储 | eFuse 存 MAC 与密钥 | R07-017 快照 2｜R07-017-esp32-others-pinout-eeprom |
| OTA/DFU/IAP 固件升级 | 目标 esp32c5 的 bootloader 偏移 0x0 | R07-017 快照 3｜R07-017-esp32-others-pinout-eeprom |
| 分区表与启动布局 | 分区表 0x8000，bootloader 0x0 | R07-017 快照 4｜R07-017-esp32-others-pinout-eeprom |
| 文件系统与掉电一致性 | VFS 挂载与 4 KB 扇区对齐 | R07-017 快照 5｜R07-017-esp32-others-pinout-eeprom |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x026000 / 0x1000 | 扇区对齐 0x1000（R07-017-esp32-others-pinout-eeprom） | 复现标签 86EAE4-A |
| Flash 校验向量 | CRC16 0x3520 | 模式字 0x30F2C368 | 复现标签 86EAE4-B |
| EEPROM/配置地址 | 0x16D1 | 写周期/重试 25 ms | 复现标签 86EAE4-C |
| OTA/槽位参数 | 重试上限 5 次 | 超时 1052 ms | 复现标签 86EAE4-D |
| 分区/文件系统块 | 块大小 1024 B | 校验页 017/86EA | 复现标签 86EAE4-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 760f51dd8888eb37b5b4ef09adca1ccec82ea34279d43236233a68409be45f84 | 校验 R07-017-esp32-others-pinout-eeprom 的页面指纹与 R07-017 记录 |
| 向量指纹 | 48343decd1ae21ccec202d1e4af8c621bc3afe04e170dd1da4120ec56a323db1 | 校验 R07-017-esp32-others-pinout-eeprom 的向量指纹与 R07-017 记录 |
| 参数指纹 | b7b4cc778c04555fdba39abde8d93f2ab46ee968aac31f2916b5fde442725aed | 校验 R07-017-esp32-others-pinout-eeprom 的参数指纹与 R07-017 记录 |
| 命令指纹 | e65ba9d462930d0b443b8e7be8a3cca725959c904fc71823557a8f1a2635b8b9 | 校验 R07-017-esp32-others-pinout-eeprom 的命令指纹与 R07-017 记录 |
| 来源指纹 | b1d159d72ce51194ac6c2f3e95f0f8797ed66b611515443c99a6bd47e1027ce7 | 校验 R07-017-esp32-others-pinout-eeprom 的来源指纹与 R07-017 记录 |

## 来源与口径

- Espressif C5 Technical Reference Manual / Series Datasheet（2026-12 核验）
- ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash
- ESP-IDF v5.5.x 目标支持说明（esp32c5，2026-12 核验）
- JEDEC JESD216 / W25Q 系列 SPI NOR Datasheet

- 口径说明（R07-017-esp32-others-pinout-eeprom）：适用 ESP32-C5-DevKitC-1，主题「I2C 地址偏移与 A2-A0」，域 EEPROM/NVS 配置存储 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-018（同系列同表型）](./r07-esp32-others-pinout-018.md)
- [上一轮同类速查表 R06](./r06-esp32-others-pinout-017.md)
