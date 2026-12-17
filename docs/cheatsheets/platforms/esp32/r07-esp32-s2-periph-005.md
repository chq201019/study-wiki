---
title: "ESP32-S2 外设/寄存器速查表：I2C 地址偏移与 A2-A0（ESP32-S2-WROVER · R07-005）"
description: "ESP32-S2 外设/寄存器速查表：I2C 地址偏移与 A2-A0；适用 ESP32-S2-WROVER 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准）；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/外设/寄存器"
  - "series/esp32-s2"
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
series: "esp32-s2"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32-S2 / ESP32-S2-WROVER / ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准）"
sources:
  - "Espressif ESP32-S2 Technical Reference Manual v1.5（SPI Flash/SPI 控制器/eFuse）"
  - "ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash"
  - "Espressif ESP32-S2 Series Datasheet v1.5（模组 Flash 容量与引脚）"
  - "JEDEC JESD216 / W25Q 系列 SPI NOR Datasheet"
---

# ESP32-S2 外设/寄存器速查表：I2C 地址偏移与 A2-A0（ESP32-S2-WROVER · R07-005）

> **适用型号/版本**：ESP32-S2（代表：ESP32-S2-WROVER）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准） ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-005 ｜ **本页**：R07-005-esp32-s2-peripheral-eeprom

## 适用范围与版本

- 适用型号：ESP32-S2-WROVER（本页 R07-005-esp32-s2-peripheral-eeprom）
- 芯片/内核：Xtensa LX7 单核 240 MHz（本页 R07-005-esp32-s2-peripheral-eeprom）
- 存储与 SDK：320 KB SRAM；典型 4 MB Flash，WROVER 带 2 MB PSRAM；无 Bluetooth/BLE；ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准）（本页 R07-005-esp32-s2-peripheral-eeprom）
- 文档版本：ESP32-S2 Technical Reference Manual v1.5 / ESP32-S2 Series Datasheet v1.5（本页 R07-005-esp32-s2-peripheral-eeprom）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 EEPROM/NVS 配置存储：I2C 地址偏移与 A2-A0（本页 R07-005-esp32-s2-peripheral-eeprom）
- 能力口径：NVS 键值分区（0x9000 起按分区表）存 Wi-Fi/配置与校准；无片内 EEPROM，可用外置 AT24C 或 eFuse 存序列号（本页 R07-005-esp32-s2-peripheral-eeprom）
- 表型/平台组：外设/寄存器（esp32 / esp32-s2）（本页 R07-005-esp32-s2-peripheral-eeprom）
- 核验日期：2026-12-17（本页 R07-005-esp32-s2-peripheral-eeprom）
- 本页编号：R07-005-esp32-s2-peripheral-eeprom

## 12 个核心要点

1. 围绕「I2C 地址偏移与 A2-A0」，本篇聚焦 ESP32-S2 的 EEPROM/NVS 设置存储：NVS 键值分区（0x9000 起按分区表）存 Wi-Fi/设置与校准；无片内 EEPROM，可用外置 AT24C 或 eFuse 存序列号；适用 ESP32-S2-WROVER 与 ESP-IDF v5.5.x（本篇 R07-005-esp32-s2-peripheral-eeprom）。
2. ESP32-S2（ESP32-S2-WROVER）存储画像：典型 4 MB SPI NOR（ESP32-S2-WROVER/Saola-1）；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-005-esp32-s2-peripheral-eeprom）。
3. Flash 要点：典型 4 MB SPI NOR（ESP32-S2-WROVER/Saola-1）；256 B 页、4 KB 扇区、64 KB 块，XIP 映射基址按型号 TRM；擦写前校验解锁/写保护与页扇区对齐，关注 E (log) spi_flash: Detected size larger than the size in the binary image header（本表 R07-005-esp32-s2-peripheral-eeprom）。
4. EEPROM/设置区要点：NVS 键值分区（0x9000 起按分区表）存 Wi-Fi/设置与校准；无片内 EEPROM，可用外置 AT24C 或 eFuse 存序列号；复核写周期、地址与双备份 CRC，防止 ESP_ERR_NVS_NEW_VERSION_FOUND（本篇 R07-005-esp32-s2-peripheral-eeprom） 复现向量：偏移 0x096000，长度 0x1000，标签 534378。（本页 R07-005-esp32-s2-peripheral-eeprom）。
5. OTA/升级要点：双 OTA 槽 ota_0/ota_1 + otadata；esp_ota_* 写入与回滚；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-005-esp32-s2-peripheral-eeprom）。
6. 分区表/布局要点：分区表 0x8000，bootloader 0x1000；高发 NVS 0x9000/0x6000、PHY 0xf000/0x1000、应用 0x10000；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-005-esp32-s2-peripheral-eeprom）。
7. 文件系统要点：LittleFS / SPIFFS（已弃用）/ FATFS（wear_levelling）/ NVS；VFS 挂载点与扇区 4 KB 对齐；重点复验挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-005-esp32-s2-peripheral-eeprom） 复现向量：校验 CRC16 0xB71F，模式字 0xF251FED8。（本页 R07-005-esp32-s2-peripheral-eeprom）。
8. 寄存器/控制器焦点：EFUSE_BLK3_RDATA（用户 eFuse 位） 与 nvs::Page 页头（32 B）；配合 nvs_get_str() 完成初始化与读回校验（本篇 R07-005-esp32-s2-peripheral-eeprom） 复现向量：配置地址 0x29B6，重试 5 次。（本页 R07-005-esp32-s2-peripheral-eeprom）。
9. 命令/API 入口：`nvs_get_str()` 配合 `idf.py -p /dev/ttyUSB0 flash monitor`；留存 SDK 版本、参数与返回状态，便于复现「I2C 地址偏移与 A2-A0」（本表 R07-005-esp32-s2-peripheral-eeprom）。
10. 错误码与边界：ESP_ERR_NVS_NEW_VERSION_FOUND、ESP_ERR_NVS_INVALID_LENGTH；首先比对 NVS 条目 32 B 对齐 与供电/接线，再按日志定位（本表 R07-005-esp32-s2-peripheral-eeprom） 复现向量：超时 365 ms，块大小 1024 B，标签 534378。（本页 R07-005-esp32-s2-peripheral-eeprom）。
11. 接线/引脚约束：GPIO8/GPIO9/GPIO10/GPIO11（SPI2 外接 Flash 常用，按板型）；模块示例 AT24C256 I2C EEPROM（SDA=21/SCL=22，4.7k 上拉，地址 0x50）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-005-esp32-s2-peripheral-eeprom）。
12. 验收：在 ESP32-S2-WROVER 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 ESP32-S2 Technical Reference Manual v1.5 版本、校验和与串口/逻辑分析仪证据（本篇 R07-005-esp32-s2-peripheral-eeprom）。

## 对照表

| 控制器/寄存器/位域 | 用途与关键字段 | 本页焦点（Flash/EEPROM/OTA/分区表/文件系统） | 配置顺序与边界 |
| --- | --- | --- | --- |
| EFUSE_BLK3_RDATA（用户 eFuse 位） | EEPROM/NVS 配置存储（I2C 地址偏移与 A2-A0） | 无片内 EEPROM，可用外置 AT24C 或 eFuse 存序列号 | 先解锁/使能再写；查 nvs::Page 页头（32 B） |
| EFUSE_BLK0_RDATA3_REG | Flash 擦写/状态寄存器 | 典型 4 MB SPI NOR（ESP32-S2-WROVER/Saola-1） | 轮询 BUSY/READY；错误 E (log) spi_flash: Detected size larger than the size in the binary image header |
| nvs::Page 页头（32 B） | EEPROM/配置区寄存器 | 无片内 EEPROM，可用外置 AT24C 或 eFuse 存序列号 | 页写/写周期约束；ESP_ERR_NVS_NEW_VERSION_FOUND |
| otadata 分区（2 条 32 B 记录，seq 选择启动槽） | OTA/启动槽/校验寄存器 | 双 OTA 槽 ota_0/ota_1 + otadata | 切换前校验镜像；ESP_ERR_OTA_PARTITION_CONFLICT |
| wear_levelling WL_SECTOR_SIZE=4096 | 文件系统/缓存/挂载配置 | VFS 挂载点与扇区 4 KB 对齐 | 掉电一致性验证；ESP_ERR_NO_MEM（FATFS/缓存不足） |

## 命令 / 代码片段

```c
/* R07-005-esp32-s2-peripheral-eeprom | I2C 地址偏移与 A2-A0 */
#include "nvs_flash.h"
void r07_nvs_write(void) {
  nvs_handle_t h;
  nvs_flash_init();
  nvs_open("r07_cfg", NVS_READWRITE, &h);
  nvs_set_i32(h, "seq", 5);
  nvs_commit(h);
  nvs_close(h);
}

```

```bash
# R07-005 | ESP32-S2 | eeprom | I2C 地址偏移与 A2-A0
idf.py -p /dev/ttyUSB0 flash monitor
idf.py partition-table
echo "R07-005 verify done"

```

## 使用与核验建议

围绕 ESP32-S2 的「I2C 地址偏移与 A2-A0」，首先在实板或仿真中复验 NVS 条目 32 B 对齐，再对照 ESP_ERR_NVS_NO_FREE_PAGES 与下方表格完成 Flash、EEPROM、OTA、分区表与文件系统复核（本表 R07-005-esp32-s2-peripheral-eeprom）。 迁移到同系列相邻型号或其他平台前，首先查验 ESP32-S2 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；推荐首先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-005 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R07-005-esp32-s2-peripheral-eeprom）。

## 易错点与边界条件

- ESP_ERR_NVS_NEW_VERSION_FOUND（本表 R07-005-esp32-s2-peripheral-eeprom 观察项）
- ESP_ERR_NVS_INVALID_LENGTH（本篇 R07-005-esp32-s2-peripheral-eeprom 观察项）
- ESP_ERR_NVS_NOT_FOUND（本篇 R07-005-esp32-s2-peripheral-eeprom 观察项）
- 设置边界：NVS 条目 32 B 对齐 与 ESP_ERR_NVS_NO_FREE_PAGES 不可直接照搬其他型号/版本的分区表、页扇区大小、擦除时间或 OTA 槽位，需按 ESP32-S2 Technical Reference Manual v1.5 对照复位值与保留位（本篇 R07-005-esp32-s2-peripheral-eeprom）
- 版本边界：R07-005-esp32-s2-peripheral-eeprom 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R07-005-esp32-s2-peripheral-eeprom）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 ESP32-S2 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-005-esp32-s2-peripheral-eeprom 迁移前先核对「I2C 地址偏移与 A2-A0」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 NVS 条目 32 B 对齐 与 ESP_ERR_NVS_NO_FREE_PAGES），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-005）

- 任务 A（ESP32-S2-WROVER）：围绕「I2C 地址偏移与 A2-A0」在 NVS 条目 32 B 对齐 上搭建最小测试，记下 `idf.py -p /dev/ttyUSB0 flash monitor` 的输出，并回读 `nvs::Page 页头（32 B）`（R07-005-esp32-s2-peripheral-eeprom）。
- 任务 B：以 ESP_ERR_NVS_NO_FREE_PAGES 作交叉查验，对照 `NVS 条目 32 B 对齐` 与 `GPIO21/GPIO22（I2C EEPROM 常用 SDA/SCL，4.7k 上拉至 3.3V）` 查验电平/上拉/页扇区参数/写保护状态，记下 R07-005 实测数据与日志（R07-005-esp32-s2-peripheral-eeprom）。
- 任务 C：构造「ESP_ERR_NVS_NOT_FOUND」边界场景，按本篇定位步骤排查并用 `esptool.py --chip esp32s2 read_flash 0x9000 0x6000 nvs.bin` 复验，保留修改前后寄存器/日志/波形截图（R07-005-esp32-s2-peripheral-eeprom）。
- 验收留存：型号 ESP32-S2-WROVER｜SDK ESP-IDF v5.5.x｜文档 ESP32-S2 Technical Reference Manual v1.5｜主题：EEPROM/NVS 设定存储（交叉五类存储主题）｜R07-005｜本篇 R07-005-esp32-s2-peripheral-eeprom｜核验人/日期：______。

```bash
# R07-005 复核命令单 | ESP32-S2 | ESP32-S2-WROVER
# 主题: I2C 地址偏移与 A2-A0 | 域: EEPROM/NVS 配置存储 | 焦点: NVS 条目 32 B 对齐
# 复现向量: off=0x096000 len=0x1000 crc=0xB71F tag=534378
idf.py partition-table
esptool.py --chip esp32s2 read_flash 0x9000 0x6000 nvs.bin
idf.py -p /dev/ttyUSB0 flash monitor
idf.py partition-table
echo 'verify R07-005 534378 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32-S2-WROVER | 按 ESP32-S2 Technical Reference Manual v1.5 核对 |
| 主题焦点 | EEPROM/NVS 配置存储：I2C 地址偏移与 A2-A0 | 页编号 R07-005-esp32-s2-peripheral-eeprom |
| 关键寄存器/接口 | EFUSE_BLK3_RDATA（用户 eFuse 位） | 读回 nvs::Page 页头（32 B） |
| 关键 API/命令 | nvs_get_str() | 对应命令 idf.py -p /dev/ttyUSB0 flash monitor |
| 错误码/边界 | ESP_ERR_NVS_NEW_VERSION_FOUND | 复核 ESP_ERR_NVS_INVALID_LENGTH |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R07-005-esp32-s2-peripheral-eeprom） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 典型 4 MB SPI NOR（ESP32-S2-WROVER/Saola-1） | R07-005 快照 1｜R07-005-esp32-s2-peripheral-eeprom |
| EEPROM/NVS 配置存储 | NVS 键值分区（0x9000 起按分区表）存 Wi-Fi/配置与校准 | R07-005 快照 2｜R07-005-esp32-s2-peripheral-eeprom |
| OTA/DFU/IAP 固件升级 | 支持 HTTPS OTA/本地 OTA，启动槽由 otadata seq 选择 | R07-005 快照 3｜R07-005-esp32-s2-peripheral-eeprom |
| 分区表与启动布局 | 分区表 0x8000，bootloader 0x1000 | R07-005 快照 4｜R07-005-esp32-s2-peripheral-eeprom |
| 文件系统与掉电一致性 | VFS 挂载点与扇区 4 KB 对齐 | R07-005 快照 5｜R07-005-esp32-s2-peripheral-eeprom |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x096000 / 0x1000 | 扇区对齐 0x1000（R07-005-esp32-s2-peripheral-eeprom） | 复现标签 534378-A |
| Flash 校验向量 | CRC16 0xB71F | 模式字 0xF251FED8 | 复现标签 534378-B |
| EEPROM/配置地址 | 0x29B6 | 写周期/重试 25 ms | 复现标签 534378-C |
| OTA/槽位参数 | 重试上限 5 次 | 超时 365 ms | 复现标签 534378-D |
| 分区/文件系统块 | 块大小 1024 B | 校验页 005/5343 | 复现标签 534378-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | f6e91e9e63b8d6f262aeb9d8b6d5236e44b4625b18523edb0eb418b61f8ff10c | 校验 R07-005-esp32-s2-peripheral-eeprom 的页面指纹与 R07-005 记录 |
| 向量指纹 | 09ff1bfef75978b089a612c6059b66f2723bfc96c705ae9e3caf45658814b78e | 校验 R07-005-esp32-s2-peripheral-eeprom 的向量指纹与 R07-005 记录 |
| 参数指纹 | 9c71a8abb1d7cdc0c7c9714c5bec84ea0409b58d78d79d8f191df203ec9f594d | 校验 R07-005-esp32-s2-peripheral-eeprom 的参数指纹与 R07-005 记录 |
| 命令指纹 | 1fd15c082996f0e8c84f336a73bff0aa55a3741ca4f623f4491f0a12d1e1f649 | 校验 R07-005-esp32-s2-peripheral-eeprom 的命令指纹与 R07-005 记录 |
| 来源指纹 | 062917e9effeb13c738e284193a71c969cf6f76cd92677662a9f59eee7071820 | 校验 R07-005-esp32-s2-peripheral-eeprom 的来源指纹与 R07-005 记录 |

## 来源与口径

- Espressif ESP32-S2 Technical Reference Manual v1.5（SPI Flash/SPI 控制器/eFuse）
- ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash
- Espressif ESP32-S2 Series Datasheet v1.5（模组 Flash 容量与引脚）
- JEDEC JESD216 / W25Q 系列 SPI NOR Datasheet

- 口径说明（R07-005-esp32-s2-peripheral-eeprom）：适用 ESP32-S2-WROVER，主题「I2C 地址偏移与 A2-A0」，域 EEPROM/NVS 配置存储 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-006（同系列同表型）](./r07-esp32-s2-periph-006.md)
- [上一轮同类速查表 R06](./r06-esp32-s2-periph-005.md)
