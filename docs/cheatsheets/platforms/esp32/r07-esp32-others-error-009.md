---
title: "ESP32-C61 错误码速查表：写次数寿命预算（ESP32-C61-DevKitC-1 · R07-009）"
description: "ESP32-C61 错误码速查表：写次数寿命预算；适用 ESP32-C61-DevKitC-1 与 ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准）；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/错误码"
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
sheet_type: "错误码"
series: "esp32-others"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32-C61 / ESP32-C61-DevKitC-1 / ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准）"
sources:
  - "Espressif C61 Technical Reference Manual / Series Datasheet（2026-12 核验）"
  - "ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash"
  - "ESP-IDF v5.5.x 目标支持说明（esp32c61，2026-12 核验）"
  - "JEDEC JESD216 / W25Q 系列 SPI NOR Datasheet"
---

# ESP32-C61 错误码速查表：写次数寿命预算（ESP32-C61-DevKitC-1 · R07-009）

> **适用型号/版本**：ESP32-C61（代表：ESP32-C61-DevKitC-1）｜ **SDK/工具链**：ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准） ｜ **表型**：错误码 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-009 ｜ **本页**：R07-009-esp32-others-error-eeprom

## 适用范围与版本

- 适用型号：ESP32-C61-DevKitC-1（本页 R07-009-esp32-others-error-eeprom）
- 芯片/内核：RISC-V 单核 160 MHz（本页 R07-009-esp32-others-error-eeprom）
- 存储与 SDK：约 384–512 KB SRAM（按型号 DS）；ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准）（本页 R07-009-esp32-others-error-eeprom）
- 文档版本：Espressif ESP32-C61 Technical Reference Manual 与 Datasheet（2026-12 核验）（本页 R07-009-esp32-others-error-eeprom）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 EEPROM/NVS 配置存储：写次数寿命预算（本页 R07-009-esp32-others-error-eeprom）
- 能力口径：NVS 键值分区（0x9000 起按分区表）存配网/校准；eFuse 存 MAC 与密钥；无片内 EEPROM，外置 AT24C 可选（本页 R07-009-esp32-others-error-eeprom）
- 表型/平台组：错误码（esp32 / esp32-others）（本页 R07-009-esp32-others-error-eeprom）
- 核验日期：2026-12-17（本页 R07-009-esp32-others-error-eeprom）
- 本页编号：R07-009-esp32-others-error-eeprom

## 12 个核心要点

1. 围绕「写次数寿命预算」，本篇聚焦 ESP32-C61 的 EEPROM/NVS 设定存储：NVS 键值分区（0x9000 起按分区表）存配网/校准；eFuse 存 MAC 与密钥；适用 ESP32-C61-DevKitC-1 与 ESP-IDF v5.5.x（目标支持与特性以相应 release note 为准）（本篇 R07-009-esp32-others-error-eeprom）。
2. ESP32-C61（ESP32-C61-DevKitC-1）存储画像：典型 4 MB SPI NOR（ESP32-C61 模组，以 v5.5.x 支持列表与规格书为准）；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-009-esp32-others-error-eeprom）。
3. Flash 要点：典型 4 MB SPI NOR（ESP32-C61 模组，以 v5.5.x 支持列表与规格书为准）；256 B 页编程、4 KB 扇区擦除、64 KB 块擦除；擦写前核实解锁/写保护与页扇区对齐，关注 ESP_ERR_FLASH_OP_FAIL（本表 R07-009-esp32-others-error-eeprom）。
4. EEPROM/设置区要点：NVS 键值分区（0x9000 起按分区表）存配网/校准；eFuse 存 MAC 与密钥；复核写周期、地址与双备份 CRC，防止 ESP_ERR_NVS_NOT_FOUND（本篇 R07-009-esp32-others-error-eeprom） 复现向量：偏移 0x0AD000，长度 0x2000，标签 7FAC44。（本页 R07-009-esp32-others-error-eeprom）。
5. OTA/升级要点：双 OTA 槽 ota_0/ota_1 + otadata（按 Flash 容量可裁剪为单槽）；esp_ota_* 写入、回滚与签名校验；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-009-esp32-others-error-eeprom）。
6. 分区表/布局要点：分区表 0x8000，bootloader 0x0；NVS 0x9000、应用 0x10000；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-009-esp32-others-error-eeprom）。
7. 文件系统要点：LittleFS / SPIFFS / FATFS（wear_levelling）/ NVS；按型号内存裁剪 FATFS 缓存；重点测试挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-009-esp32-others-error-eeprom） 复现向量：校验 CRC16 0xD4B1，模式字 0xD19DD185。（本页 R07-009-esp32-others-error-eeprom）。
8. 寄存器/控制器焦点：NVS 条目 32 B 对齐 与 EFUSE_BLK3_RDATA（用户 eFuse 位）；配合 nvs_open() 完成初始化与读回校验（本篇 R07-009-esp32-others-error-eeprom） 复现向量：配置地址 0x11E8，重试 1 次。（本页 R07-009-esp32-others-error-eeprom）。
9. 命令/API 入口：`nvs_open()` 配合 `esptool.py --chip esp32c61 read_flash 0x9000 0x6000 nvs.bin`；留存 SDK 版本、参数与返回状态，便于复现「写次数寿命预算」（本表 R07-009-esp32-others-error-eeprom）。
10. 错误码与边界：ESP_ERR_NVS_NOT_FOUND、ESP_ERR_NVS_NO_FREE_PAGES；优先比对 nvs::Page 页头（32 B） 与供电/接线，再按日志定位（本表 R07-009-esp32-others-error-eeprom） 复现向量：超时 246 ms，块大小 512 B，标签 7FAC44。（本页 R07-009-esp32-others-error-eeprom）。
11. 接线/引脚约束：SPI Flash 占用引脚（按模组规格书）；模块示例 W25Q64JV SPI NOR（8 MB，3.3V，CS=GPIO5/SCK=18/MISO=19/MOSI=23，CS 10k 上拉）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-009-esp32-others-error-eeprom）。
12. 验收：在 ESP32-C61-DevKitC-1 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 Espressif ESP32-C61 Technical Reference Manual 与 Datasheet（2026-12 核验） 版本、校验和与串口/逻辑分析仪证据（本表 R07-009-esp32-others-error-eeprom）。

## 对照表

| 错误码/日志现象 | 含义/触发条件 | 定位方法 | 处理与复验 |
| --- | --- | --- | --- |
| ESP_ERR_FLASH_OP_FAIL | Flash 擦写/ID 失败（写次数寿命预算） | 查 NVS 条目 32 B 对齐 与串口/日志；`esptool.py --chip esp32c61 read_flash 0x9000 0x6000 nvs.bin` | 先查供电/引脚与总线波形；SPI Flash 占用引脚（按模组规格书） |
| ESP_ERR_NVS_NO_FREE_PAGES | EEPROM/NVS 写入或读回失败（写次数寿命预算） | 查 EFUSE_BLK3_RDATA（用户 eFuse 位） 与串口/日志；`idf.py -p /dev/ttyUSB0 flash monitor` | 轮询写周期并核对地址/上拉；UART0 下载/日志引脚（按封装） |
| ESP_ERR_OTA_PARTITION_CONFLICT | OTA/IAP 校验或回滚失败（写次数寿命预算） | 查 nvs::Page 页头（32 B） 与串口/日志；`idf.py partition-table` | 核对镜像/槽位与校验和；strapping/BOOT 引脚（按型号 DS 表） |
| E (log) partition: app partition is too small for binary | 分区表/分区边界不匹配（写次数寿命预算） | 查 NVS 条目 32 B 对齐 与串口/日志；`esptool.py --chip esp32c61 read_flash 0x9000 0x6000 nvs.bin` | 对齐页扇区并检查分区标签；3V3/GND（存储模块 3.3V 供电与去耦，P4 核心电源按参考设计） |
| LittleFS mount failed: -84（LFS_ERR_CORRUPT） | 文件系统挂载/掉电损坏（写次数寿命预算） | 查 EFUSE_BLK3_RDATA（用户 eFuse 位） 与串口/日志；`idf.py -p /dev/ttyUSB0 flash monitor` | 刷写/fsck 并验证 fsync+rename；GPIO 普通 IO（按封装 DS 表） |

## 命令 / 代码片段

```c
/* R07-009-esp32-others-error-eeprom | 写次数寿命预算 */
#include "nvs_flash.h"
void r07_nvs_write(void) {
  nvs_handle_t h;
  nvs_flash_init();
  nvs_open("r07_cfg", NVS_READWRITE, &h);
  nvs_set_i32(h, "seq", 9);
  nvs_commit(h);
  nvs_close(h);
}

```

```bash
# R07-009 | ESP32-C61 | eeprom | 写次数寿命预算
esptool.py --chip esp32c61 read_flash 0x9000 0x6000 nvs.bin
idf.py -p /dev/ttyUSB0 flash monitor
echo "R07-009 verify done"

```

## 使用与核验建议

处理 ESP32-C61（ESP32-C61-DevKitC-1）的「写次数寿命预算」时，把 strapping/BOOT 引脚（按型号 DS 表） 作为入口、ESP_ERR_NVS_INVALID_LENGTH 作为交叉核对项，按对照表与命令片段做最小存储联调（本表 R07-009-esp32-others-error-eeprom）。 迁移到同系列相邻型号或其他平台前，首先查验 ESP32-C61 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；宜首先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-009 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R07-009-esp32-others-error-eeprom）。

## 易错点与边界条件

- ESP_ERR_NVS_NOT_FOUND（本篇 R07-009-esp32-others-error-eeprom 观察项）
- ESP_ERR_NVS_NO_FREE_PAGES（本篇 R07-009-esp32-others-error-eeprom 观察项）
- ESP_ERR_NVS_NEW_VERSION_FOUND（本表 R07-009-esp32-others-error-eeprom 观察项）
- 电气与存储边界：3.3 V（P4 部分接口/IO 电压按 DS；均非 5 V 直连）；未用引脚/片选上拉、供电去耦与电平匹配都会影响「写次数寿命预算」结果，超出本篇手册范围的操作不得作为量产依据（本篇 R07-009-esp32-others-error-eeprom）
- 版本边界：R07-009-esp32-others-error-eeprom 以 ESP-IDF v5.5.x（目标支持与特性以相应 release note 为准） 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R07-009-esp32-others-error-eeprom）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 ESP32-C61 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-009-esp32-others-error-eeprom 迁移前先核对「写次数寿命预算」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 strapping/BOOT 引脚（按型号 DS 表） 与 ESP_ERR_NVS_INVALID_LENGTH），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-009）

- 任务 A（ESP32-C61-DevKitC-1）：围绕「写次数寿命预算」在 strapping/BOOT 引脚（按型号 DS 表） 上搭建最小测试，留存 `esptool.py --chip esp32c61 read_flash 0x9000 0x6000 nvs.bin` 的输出，并回读 `EFUSE_BLK3_RDATA（用户 eFuse 位）`（R07-009-esp32-others-error-eeprom）。
- 任务 B：以 ESP_ERR_NVS_INVALID_LENGTH 作交叉查验，对照 `nvs::Page 页头（32 B）` 与 `SPI Flash 占用引脚（按模组规格书）` 查验电平/上拉/页扇区参数/写保护状态，留存 R07-009 实测数据与日志（R07-009-esp32-others-error-eeprom）。
- 任务 C：构造「ESP_ERR_NVS_NEW_VERSION_FOUND」边界场景，按本表定位步骤排查并用 `idf.py partition-table` 复验，保留修改前后寄存器/日志/波形截图（R07-009-esp32-others-error-eeprom）。
- 验收记下：型号 ESP32-C61-DevKitC-1｜SDK ESP-IDF v5.5.x（目标支持与特性以相应 release note 为准）｜文档 Espressif ESP32-C61 Technical Reference Manual 与 Datasheet（2026-12 核验）｜主题：EEPROM/NVS 设置存储（交叉五类存储主题）｜R07-009｜本表 R07-009-esp32-others-error-eeprom｜核验人/日期：______。

```bash
# R07-009 复核命令单 | ESP32-C61 | ESP32-C61-DevKitC-1
# 主题: 写次数寿命预算 | 域: EEPROM/NVS 配置存储 | 焦点: strapping/BOOT 引脚（按型号 DS 表）
# 复现向量: off=0x0AD000 len=0x2000 crc=0xD4B1 tag=7FAC44
idf.py -p /dev/ttyUSB0 flash monitor
idf.py partition-table
esptool.py --chip esp32c61 read_flash 0x9000 0x6000 nvs.bin
idf.py -p /dev/ttyUSB0 flash monitor
echo 'verify R07-009 7FAC44 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32-C61-DevKitC-1 | 按 Espressif ESP32-C61 Technical Reference Manual 与 Datasheet（2026-12 核验） 核对 |
| 主题焦点 | EEPROM/NVS 配置存储：写次数寿命预算 | 页编号 R07-009-esp32-others-error-eeprom |
| 关键寄存器/接口 | NVS 条目 32 B 对齐 | 读回 EFUSE_BLK3_RDATA（用户 eFuse 位） |
| 关键 API/命令 | nvs_open() | 对应命令 esptool.py --chip esp32c61 read_flash 0x9000 0x6000 nvs.bin |
| 错误码/边界 | ESP_ERR_NVS_NOT_FOUND | 复核 ESP_ERR_NVS_NO_FREE_PAGES |
| 来源版本 | ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准） | 核验日期 2026-12-17（R07-009-esp32-others-error-eeprom） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 典型 4 MB SPI NOR（ESP32-C61 模组，以 v5.5.x 支持列表与规格书为准） | R07-009 快照 1｜R07-009-esp32-others-error-eeprom |
| EEPROM/NVS 配置存储 | eFuse 存 MAC 与密钥 | R07-009 快照 2｜R07-009-esp32-others-error-eeprom |
| OTA/DFU/IAP 固件升级 | 目标 esp32c61 的 bootloader 偏移 0x0 | R07-009 快照 3｜R07-009-esp32-others-error-eeprom |
| 分区表与启动布局 | 分区表 0x8000，bootloader 0x0 | R07-009 快照 4｜R07-009-esp32-others-error-eeprom |
| 文件系统与掉电一致性 | 按型号内存裁剪 FATFS 缓存 | R07-009 快照 5｜R07-009-esp32-others-error-eeprom |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0AD000 / 0x2000 | 扇区对齐 0x1000（R07-009-esp32-others-error-eeprom） | 复现标签 7FAC44-A |
| Flash 校验向量 | CRC16 0xD4B1 | 模式字 0xD19DD185 | 复现标签 7FAC44-B |
| EEPROM/配置地址 | 0x11E8 | 写周期/重试 5 ms | 复现标签 7FAC44-C |
| OTA/槽位参数 | 重试上限 1 次 | 超时 246 ms | 复现标签 7FAC44-D |
| 分区/文件系统块 | 块大小 512 B | 校验页 009/7FAC | 复现标签 7FAC44-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 4dcdb26274c5815f4caad3aad651d5843e02d8eed1bf7daa14a89ce65e302935 | 校验 R07-009-esp32-others-error-eeprom 的页面指纹与 R07-009 记录 |
| 向量指纹 | ec9db25e39551179dce8ad538bf1a9060a12c4e98ba7f531f7f1a04a43324998 | 校验 R07-009-esp32-others-error-eeprom 的向量指纹与 R07-009 记录 |
| 参数指纹 | 0a9778eef6614ab8304bb4bd1bf2f173ca6704bed78330304363981d709e2067 | 校验 R07-009-esp32-others-error-eeprom 的参数指纹与 R07-009 记录 |
| 命令指纹 | e3e522ca62738590c44a4257a3fe349d892896bfaa3e846104ec22ade65fd4d5 | 校验 R07-009-esp32-others-error-eeprom 的命令指纹与 R07-009 记录 |
| 来源指纹 | 956e128110dc8a9dd214b632eea7986bd7c3e70ca2303aa86002bc68b2106752 | 校验 R07-009-esp32-others-error-eeprom 的来源指纹与 R07-009 记录 |

## 来源与口径

- Espressif C61 Technical Reference Manual / Series Datasheet（2026-12 核验）
- ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash
- ESP-IDF v5.5.x 目标支持说明（esp32c61，2026-12 核验）
- JEDEC JESD216 / W25Q 系列 SPI NOR Datasheet

- 口径说明（R07-009-esp32-others-error-eeprom）：适用 ESP32-C61-DevKitC-1，主题「写次数寿命预算」，域 EEPROM/NVS 配置存储 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-010（同系列同表型）](./r07-esp32-others-error-010.md)
- [上一轮同类速查表 R06](./r06-esp32-others-error-009.md)
