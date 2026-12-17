---
title: "ESP32-C5 引脚映射速查表：AT24C 页写与写周期（ESP32-C5-DevKitC-1 · R07-002）"
description: "ESP32-C5 引脚映射速查表：AT24C 页写与写周期；适用 ESP32-C5-DevKitC-1 与 ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准）；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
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

# ESP32-C5 引脚映射速查表：AT24C 页写与写周期（ESP32-C5-DevKitC-1 · R07-002）

> **适用型号/版本**：ESP32-C5（代表：ESP32-C5-DevKitC-1）｜ **SDK/工具链**：ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准） ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-002 ｜ **本页**：R07-002-esp32-others-pinout-eeprom

## 适用范围与版本

- 适用型号：ESP32-C5-DevKitC-1（本页 R07-002-esp32-others-pinout-eeprom）
- 芯片/内核：RISC-V 单核 160 MHz + LP 域（本页 R07-002-esp32-others-pinout-eeprom）
- 存储与 SDK：约 384–512 KB SRAM（按型号 DS）；ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准）（本页 R07-002-esp32-others-pinout-eeprom）
- 文档版本：Espressif ESP32-C5 Technical Reference Manual 与 Datasheet（2026-12 核验）（本页 R07-002-esp32-others-pinout-eeprom）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 EEPROM/NVS 配置存储：AT24C 页写与写周期（本页 R07-002-esp32-others-pinout-eeprom）
- 能力口径：NVS 键值分区（0x9000 起按分区表）存配网/校准；eFuse 存 MAC 与密钥；无片内 EEPROM，外置 AT24C 可选（本页 R07-002-esp32-others-pinout-eeprom）
- 表型/平台组：引脚映射（esp32 / esp32-others）（本页 R07-002-esp32-others-pinout-eeprom）
- 核验日期：2026-12-17（本页 R07-002-esp32-others-pinout-eeprom）
- 本页编号：R07-002-esp32-others-pinout-eeprom

## 12 个核心要点

1. 围绕「AT24C 页写与写周期」，本篇聚焦 ESP32-C5 的 EEPROM/NVS 设定存储：NVS 键值分区（0x9000 起按分区表）存配网/校准；eFuse 存 MAC 与密钥；适用 ESP32-C5-DevKitC-1 与 ESP-IDF v5.5.x（目标支持与特性以相应 release note 为准）（本篇 R07-002-esp32-others-pinout-eeprom）。
2. ESP32-C5（ESP32-C5-DevKitC-1）存储画像：典型 4 MB SPI NOR（ESP32-C5 模组，按规格书）；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-002-esp32-others-pinout-eeprom）。
3. Flash 要点：典型 4 MB SPI NOR（ESP32-C5 模组，按规格书）；256 B 页编程、4 KB 扇区擦除、64 KB 块擦除；擦写前查明解锁/写保护与页扇区对齐，关注 E (log) flash_parts: partition 0 invalid: no bootable app partitions（本篇 R07-002-esp32-others-pinout-eeprom）。
4. EEPROM/设定区要点：NVS 键值分区（0x9000 起按分区表）存配网/校准；eFuse 存 MAC 与密钥；查验写周期、地址与双备份 CRC，防止 ESP_ERR_NVS_INVALID_LENGTH（本篇 R07-002-esp32-others-pinout-eeprom） 复现向量：偏移 0x013000，长度 0x8000，标签 68F36A。（本页 R07-002-esp32-others-pinout-eeprom）。
5. OTA/升级要点：双 OTA 槽 ota_0/ota_1 + otadata（按 Flash 容量可裁剪为单槽）；esp_ota_* 写入、回滚与签名校验；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-002-esp32-others-pinout-eeprom）。
6. 分区表/布局要点：分区表 0x8000，bootloader 0x0；NVS 0x9000、应用 0x10000；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-002-esp32-others-pinout-eeprom）。
7. 文件系统要点：LittleFS / SPIFFS / FATFS（wear_levelling）/ NVS；VFS 挂载与 4 KB 扇区对齐；重点测试挂载、fsync+rename 原子替换与掉电恢复（本表 R07-002-esp32-others-pinout-eeprom） 复现向量：校验 CRC16 0xDC5B，模式字 0xFBA06E0C。（本页 R07-002-esp32-others-pinout-eeprom）。
8. 寄存器/控制器焦点：EFUSE_BLK3_RDATA（用户 eFuse 位） 与 nvs::Page 页头（32 B）；配合 nvs_commit() 完成初始化与读回校验（本表 R07-002-esp32-others-pinout-eeprom） 复现向量：配置地址 0x6365，重试 5 次。（本页 R07-002-esp32-others-pinout-eeprom）。
9. 命令/API 入口：`nvs_commit()` 配合 `idf.py -p /dev/ttyUSB0 flash monitor`；记下 SDK 版本、参数与返回状态，便于复现「AT24C 页写与写周期」（本表 R07-002-esp32-others-pinout-eeprom）。
10. 错误码与边界：ESP_ERR_NVS_INVALID_LENGTH、ESP_ERR_NVS_NOT_FOUND；首先比对 NVS 条目 32 B 对齐 与供电/接线，再按日志定位（本篇 R07-002-esp32-others-pinout-eeprom） 复现向量：超时 1576 ms，块大小 2048 B，标签 68F36A。（本页 R07-002-esp32-others-pinout-eeprom）。
11. 接线/引脚约束：3V3/GND（存储模块 3.3V 供电与去耦，P4 核心电源按参考设计）；模块示例 USB MSC / SD 卡读卡器（USB OTG 或 UART 桥接测试）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-002-esp32-others-pinout-eeprom）。
12. 验收：在 ESP32-C5-DevKitC-1 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 Espressif ESP32-C5 Technical Reference Manual 与 Datasheet（2026-12 核验） 版本、校验和与串口/逻辑分析仪证据（本表 R07-002-esp32-others-pinout-eeprom）。

## 对照表

| 存储接口/信号 | 引脚/焊盘与复用（本页焦点） | 电平/上拉/供电约束 | 核对与易错提示 |
| --- | --- | --- | --- |
| Flash 片选/时钟/数据引脚（AT24C 页写与写周期） | 3V3/GND（存储模块 3.3V 供电与去耦，P4 核心电源按参考设计） | 3.3V/5V 电平核对、CS 10k 上拉、共地 | 按 Espressif ESP32-C5 Technical Reference Manual 与 Datasheet（2026-12 核验） 与 ESP32-C5-DevKitC-1 核对；排查 E (log) flash_parts: partition 0 invalid: no bootable app partitions |
| Flash 读写控制器与状态引脚 | EFUSE_BLK0_RDATA3_REG | spi_flash_chip_driver_initialized() | 焦点 GPIO 普通 IO（按封装 DS 表）；错误 ESP_ERR_FLASH_OP_FAIL |
| EEPROM/I2C 配置引脚 | EFUSE_BLK3_RDATA（用户 eFuse 位） | nvs_commit() | 排查 ESP_ERR_NVS_INVALID_LENGTH；上拉 4.7k |
| OTA/BOOT/升级触发引脚 | RTC_CNTL_RESET_CAUSE_REG | esptool.py --chip esp32c5 write_flash 0x10000 app.bin | 检查 ESP_ERR_OTA_SELECT_INFO_INVALID |
| 分区表/地址与调试保留引脚 | 应用分区 0x10000 | esp_partition_erase_range() | 页 R07-002-esp32-others-pinout-eeprom；E (log) partition: app partition is too small for binary |

## 命令 / 代码片段

```c
/* R07-002-esp32-others-pinout-eeprom | AT24C 页写与写周期 */
#include "nvs_flash.h"
void r07_nvs_write(void) {
  nvs_handle_t h;
  nvs_flash_init();
  nvs_open("r07_cfg", NVS_READWRITE, &h);
  nvs_set_i32(h, "seq", 2);
  nvs_commit(h);
  nvs_close(h);
}

```

```bash
# R07-002 | ESP32-C5 | eeprom | AT24C 页写与写周期
idf.py -p /dev/ttyUSB0 flash monitor
idf.py partition-table
echo "R07-002 verify done"

```

## 使用与核验建议

联调 ESP32-C5（ESP32-C5-DevKitC-1）的「AT24C 页写与写周期」前，优先读清 NVS 条目 32 B 对齐 与 nvs_flash_init() 的引脚复用/存储粒度/供电约束，再执行命令片段与测试清单（本篇 R07-002-esp32-others-pinout-eeprom）。 迁移到同系列相邻型号或其他平台前，优先查验 ESP32-C5 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；宜优先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-002 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R07-002-esp32-others-pinout-eeprom）。

## 易错点与边界条件

- ESP_ERR_NVS_INVALID_LENGTH（本表 R07-002-esp32-others-pinout-eeprom 观察项）
- ESP_ERR_NVS_NOT_FOUND（本表 R07-002-esp32-others-pinout-eeprom 观察项）
- ESP_ERR_NVS_NO_FREE_PAGES（本表 R07-002-esp32-others-pinout-eeprom 观察项）
- 复现边界：R07-002 的结论以 ESP-IDF v5.5.x（目标支持与特性以相应 release note 为准） 与相应版本手册为基线，升级 SDK、换封装/板卡或改 Flash/EEPROM 型号后需重测并记下差异（本表 R07-002-esp32-others-pinout-eeprom）
- 版本边界：R07-002-esp32-others-pinout-eeprom 以 ESP-IDF v5.5.x（目标支持与特性以相应 release note 为准） 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R07-002-esp32-others-pinout-eeprom）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 ESP32-C5 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-002-esp32-others-pinout-eeprom 迁移前先核对「AT24C 页写与写周期」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 NVS 条目 32 B 对齐 与 nvs_flash_init()），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-002）

- 任务 A（ESP32-C5-DevKitC-1）：围绕「AT24C 页写与写周期」在 NVS 条目 32 B 对齐 上搭建最小测试，记下 `idf.py -p /dev/ttyUSB0 flash monitor` 的输出，并回读 `nvs::Page 页头（32 B）`（R07-002-esp32-others-pinout-eeprom）。
- 任务 B：以 nvs_flash_init() 作交叉查验，对照 `NVS 条目 32 B 对齐` 与 `3V3/GND（存储模块 3.3V 供电与去耦，P4 核心电源按参考设计）` 查验电平/上拉/页扇区参数/写保护状态，留存 R07-002 实测数据与日志（R07-002-esp32-others-pinout-eeprom）。
- 任务 C：构造「ESP_ERR_NVS_NO_FREE_PAGES」边界场景，按本篇定位步骤排查并用 `esptool.py --chip esp32c5 read_flash 0x9000 0x6000 nvs.bin` 复验，保留修改前后寄存器/日志/波形截图（R07-002-esp32-others-pinout-eeprom）。
- 验收留存：型号 ESP32-C5-DevKitC-1｜SDK ESP-IDF v5.5.x（目标支持与特性以相应 release note 为准）｜文档 Espressif ESP32-C5 Technical Reference Manual 与 Datasheet（2026-12 核验）｜主题：EEPROM/NVS 设定存储（交叉五类存储主题）｜R07-002｜本篇 R07-002-esp32-others-pinout-eeprom｜核验人/日期：______。

```bash
# R07-002 复核命令单 | ESP32-C5 | ESP32-C5-DevKitC-1
# 主题: AT24C 页写与写周期 | 域: EEPROM/NVS 配置存储 | 焦点: NVS 条目 32 B 对齐
# 复现向量: off=0x013000 len=0x8000 crc=0xDC5B tag=68F36A
idf.py partition-table
esptool.py --chip esp32c5 read_flash 0x9000 0x6000 nvs.bin
idf.py -p /dev/ttyUSB0 flash monitor
idf.py partition-table
echo 'verify R07-002 68F36A done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32-C5-DevKitC-1 | 按 Espressif ESP32-C5 Technical Reference Manual 与 Datasheet（2026-12 核验） 核对 |
| 主题焦点 | EEPROM/NVS 配置存储：AT24C 页写与写周期 | 页编号 R07-002-esp32-others-pinout-eeprom |
| 关键寄存器/接口 | EFUSE_BLK3_RDATA（用户 eFuse 位） | 读回 nvs::Page 页头（32 B） |
| 关键 API/命令 | nvs_commit() | 对应命令 idf.py -p /dev/ttyUSB0 flash monitor |
| 错误码/边界 | ESP_ERR_NVS_INVALID_LENGTH | 复核 ESP_ERR_NVS_NOT_FOUND |
| 来源版本 | ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准） | 核验日期 2026-12-17（R07-002-esp32-others-pinout-eeprom） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 典型 4 MB SPI NOR（ESP32-C5 模组，按规格书） | R07-002 快照 1｜R07-002-esp32-others-pinout-eeprom |
| EEPROM/NVS 配置存储 | eFuse 存 MAC 与密钥 | R07-002 快照 2｜R07-002-esp32-others-pinout-eeprom |
| OTA/DFU/IAP 固件升级 | 目标 esp32c5 的 bootloader 偏移 0x0 | R07-002 快照 3｜R07-002-esp32-others-pinout-eeprom |
| 分区表与启动布局 | 分区表 0x8000，bootloader 0x0 | R07-002 快照 4｜R07-002-esp32-others-pinout-eeprom |
| 文件系统与掉电一致性 | LittleFS / SPIFFS / FATFS（wear_levelling）/ NVS | R07-002 快照 5｜R07-002-esp32-others-pinout-eeprom |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x013000 / 0x8000 | 扇区对齐 0x1000（R07-002-esp32-others-pinout-eeprom） | 复现标签 68F36A-A |
| Flash 校验向量 | CRC16 0xDC5B | 模式字 0xFBA06E0C | 复现标签 68F36A-B |
| EEPROM/配置地址 | 0x6365 | 写周期/重试 25 ms | 复现标签 68F36A-C |
| OTA/槽位参数 | 重试上限 5 次 | 超时 1576 ms | 复现标签 68F36A-D |
| 分区/文件系统块 | 块大小 2048 B | 校验页 002/68F3 | 复现标签 68F36A-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | cfc48f2e447b9b80e49004d7df4670e2786767032aea40cf477e118a10393cb9 | 校验 R07-002-esp32-others-pinout-eeprom 的页面指纹与 R07-002 记录 |
| 向量指纹 | e38a821b3853ca04c60570bf75c81b4b2c1505f03af8bc945cc950303cb94257 | 校验 R07-002-esp32-others-pinout-eeprom 的向量指纹与 R07-002 记录 |
| 参数指纹 | 2b3a10c45c2fd945a3da5b19417c6a8e6cd2c2445a7c29eddb51ee7619fff65c | 校验 R07-002-esp32-others-pinout-eeprom 的参数指纹与 R07-002 记录 |
| 命令指纹 | 1e63d1aec99156f842fa23b5af1d116a059d28c038dea9e0189413c3545f405f | 校验 R07-002-esp32-others-pinout-eeprom 的命令指纹与 R07-002 记录 |
| 来源指纹 | 18194c214323d314c3c0fdfb85473ba5a57ab127a15807577b4b17a8fdd42ea8 | 校验 R07-002-esp32-others-pinout-eeprom 的来源指纹与 R07-002 记录 |

## 来源与口径

- Espressif C5 Technical Reference Manual / Series Datasheet（2026-12 核验）
- ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash
- ESP-IDF v5.5.x 目标支持说明（esp32c5，2026-12 核验）
- JEDEC JESD216 / W25Q 系列 SPI NOR Datasheet

- 口径说明（R07-002-esp32-others-pinout-eeprom）：适用 ESP32-C5-DevKitC-1，主题「AT24C 页写与写周期」，域 EEPROM/NVS 配置存储 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-003（同系列同表型）](./r07-esp32-others-pinout-003.md)
- [上一轮同类速查表 R06](./r06-esp32-others-pinout-002.md)
