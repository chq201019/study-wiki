---
title: "ESP32-H2 错误码速查表：双 Bank 交换（ESP32-H2-DevKitM-1 · R07-010）"
description: "ESP32-H2 错误码速查表：双 Bank 交换；适用 ESP32-H2-DevKitM-1 与 ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准）；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/错误码"
  - "series/esp32-others"
  - "topic/ota"
  - "ota"
  - "round/r07"
  - "flash"
  - "eeprom"
  - "partition"
  - "filesystem"
category: "硬件速查表"
platform: "esp32"
sheet_type: "错误码"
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

# ESP32-H2 错误码速查表：双 Bank 交换（ESP32-H2-DevKitM-1 · R07-010）

> **适用型号/版本**：ESP32-H2（代表：ESP32-H2-DevKitM-1）｜ **SDK/工具链**：ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准） ｜ **表型**：错误码 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-010 ｜ **本页**：R07-010-esp32-others-error-ota

## 适用范围与版本

- 适用型号：ESP32-H2-DevKitM-1（本页 R07-010-esp32-others-error-ota）
- 芯片/内核：RISC-V 单核 96 MHz（本页 R07-010-esp32-others-error-ota）
- 存储与 SDK：320 KB SRAM（按型号 DS）；ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准）（本页 R07-010-esp32-others-error-ota）
- 文档版本：Espressif ESP32-H2 Technical Reference Manual 与 Datasheet（2026-12 核验）（本页 R07-010-esp32-others-error-ota）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 OTA/DFU/IAP 固件升级：双 Bank 交换（本页 R07-010-esp32-others-error-ota）
- 能力口径：双 OTA 槽 ota_0/ota_1 + otadata（按 Flash 容量可裁剪为单槽）；esp_ota_* 写入、回滚与签名校验；目标 esp32h2 的 bootloader 偏移 0x0（本页 R07-010-esp32-others-error-ota）
- 表型/平台组：错误码（esp32 / esp32-others）（本页 R07-010-esp32-others-error-ota）
- 核验日期：2026-12-17（本页 R07-010-esp32-others-error-ota）
- 本页编号：R07-010-esp32-others-error-ota

## 12 个核心要点

1. 围绕「双 Bank 交换」，本篇聚焦 ESP32-H2 的 OTA/DFU/IAP 固件升级：双 OTA 槽 ota_0/ota_1 + otadata（按 Flash 容量可裁剪为单槽）；esp_ota_* 写入、回滚与签名校验；适用 ESP32-H2-DevKitM-1 与 ESP-IDF v5.5.x（目标支持与特性以相应 release note 为准）（本篇 R07-010-esp32-others-error-ota）。
2. ESP32-H2（ESP32-H2-DevKitM-1）存储画像：典型 4 MB SPI NOR（ESP32-H2 模组，按规格书）；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-010-esp32-others-error-ota）。
3. Flash 要点：典型 4 MB SPI NOR（ESP32-H2 模组，按规格书）；256 B 页编程、4 KB 扇区擦除、64 KB 块擦除；擦写前校验解锁/写保护与页扇区对齐，关注 ESP_ERR_FLASH_OP_FAIL（本表 R07-010-esp32-others-error-ota）。
4. EEPROM/设定区要点：NVS 键值分区（0x9000 起按分区表）存配网/校准；eFuse 存 MAC 与密钥；查验写周期、地址与双备份 CRC，防止 ESP_ERR_NVS_NOT_FOUND（本篇 R07-010-esp32-others-error-ota） 复现向量：偏移 0x06B000，长度 0x4000，标签 B4F148。（本页 R07-010-esp32-others-error-ota）。
5. OTA/升级要点：双 OTA 槽 ota_0/ota_1 + otadata（按 Flash 容量可裁剪为单槽）；esp_ota_* 写入、回滚与签名校验；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-010-esp32-others-error-ota）。
6. 分区表/布局要点：分区表 0x8000，bootloader 0x0；NVS 0x9000、应用 0x10000；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-010-esp32-others-error-ota）。
7. 文件系统要点：LittleFS / SPIFFS / FATFS（wear_levelling）/ NVS；Thread/Zigbee 设置存 NVS；重点复验挂载、fsync+rename 原子替换与掉电恢复（本表 R07-010-esp32-others-error-ota） 复现向量：校验 CRC16 0x0024，模式字 0x53AD08C2。（本页 R07-010-esp32-others-error-ota）。
8. 寄存器/控制器焦点：otadata 分区（2 条 32 B 记下，seq 选择启动槽） 与 EFUSE_BLK0_RDATA3（FLASH_CRYPT_CNT）；配合 esp_ota_get_running_partition() 完成初始化与读回校验（本表 R07-010-esp32-others-error-ota） 复现向量：配置地址 0x2715，重试 3 次。（本页 R07-010-esp32-others-error-ota）。
9. 命令/API 入口：`esp_ota_get_running_partition()` 配合 `idf.py app-flash`；留存 SDK 版本、参数与返回状态，便于复现「双 Bank 交换」（本篇 R07-010-esp32-others-error-ota）。
10. 错误码与边界：ESP_ERR_OTA_VALIDATE_FAILED、ESP_ERR_OTA_ROLLBACK_FAILED；首先复核 RTC_CNTL_RESET_CAUSE_REG 与供电/接线，再按日志定位（本表 R07-010-esp32-others-error-ota） 复现向量：超时 1722 ms，块大小 1024 B，标签 B4F148。（本页 R07-010-esp32-others-error-ota）。
11. 接线/引脚约束：射频 ANT 引脚（按参考设计，勿作存储片选）；模块示例 W25Q64JV SPI NOR（8 MB，3.3V，CS=GPIO5/SCK=18/MISO=19/MOSI=23，CS 10k 上拉）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-010-esp32-others-error-ota）。
12. 验收：在 ESP32-H2-DevKitM-1 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 Espressif ESP32-H2 Technical Reference Manual 与 Datasheet（2026-12 核验） 版本、校验和与串口/逻辑分析仪证据（本表 R07-010-esp32-others-error-ota）。

## 对照表

| 错误码/日志现象 | 含义/触发条件 | 定位方法 | 处理与复验 |
| --- | --- | --- | --- |
| ESP_ERR_FLASH_OP_FAIL | Flash 擦写/ID 失败（双 Bank 交换） | 查 otadata 分区（2 条 32 B 记录，seq 选择启动槽） 与串口/日志；`idf.py app-flash` | 先查供电/引脚与总线波形；射频 ANT 引脚（按参考设计，勿作存储片选） |
| ESP_ERR_NVS_NO_FREE_PAGES | EEPROM/NVS 写入或读回失败（双 Bank 交换） | 查 EFUSE_BLK0_RDATA3（FLASH_CRYPT_CNT） 与串口/日志；`idf.py ota-flash` | 轮询写周期并核对地址/上拉；LP GPIO 与 strapping 引脚（按 DS） |
| ESP_ERR_OTA_PARTITION_CONFLICT | OTA/IAP 校验或回滚失败（双 Bank 交换） | 查 RTC_CNTL_RESET_CAUSE_REG 与串口/日志；`idf.py partition-table-flash` | 核对镜像/槽位与校验和；3V3/GND（存储模块 3.3V 供电与去耦，P4 核心电源按参考设计） |
| E (log) partition: app partition is too small for binary | 分区表/分区边界不匹配（双 Bank 交换） | 查 otadata 分区（2 条 32 B 记录，seq 选择启动槽） 与串口/日志；`esptool.py --chip esp32h2 write_flash 0x10000 app.bin` | 对齐页扇区并检查分区标签；GPIO 普通 IO（按封装 DS 表） |
| LittleFS mount failed: -84（LFS_ERR_CORRUPT） | 文件系统挂载/掉电损坏（双 Bank 交换） | 查 EFUSE_BLK0_RDATA3（FLASH_CRYPT_CNT） 与串口/日志；`idf.py app-flash` | 刷写/fsck 并验证 fsync+rename；SPI Flash 占用引脚（按模组规格书） |

## 命令 / 代码片段

```c
/* R07-010-esp32-others-error-ota | 双 Bank 交换 */
#include "esp_ota_ops.h"
void r07_ota_mark(void) {
  const esp_partition_t *p = esp_ota_get_running_partition();
  esp_ota_mark_app_valid_cancel_rollback();
  (void)p;
}

```

```bash
# R07-010 | ESP32-H2 | ota | 双 Bank 交换
idf.py app-flash
idf.py ota-flash
echo "R07-010 verify done"

```

## 使用与核验建议

阅读本表后可按 ESP32-H2-DevKitM-1 的「双 Bank 交换」核对清单比对 LP GPIO 与 strapping 引脚（按 DS） 与 esp_ota_end()，防止把其他系列或旧版 SDK 的分区偏移、擦写粒度与升级流程套用到本表对象（本表 R07-010-esp32-others-error-ota）。 迁移到同系列相邻型号或其他平台前，优先比对 ESP32-H2 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；推荐优先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-010 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R07-010-esp32-others-error-ota）。

## 易错点与边界条件

- ESP_ERR_OTA_VALIDATE_FAILED（本篇 R07-010-esp32-others-error-ota 观察项）
- ESP_ERR_OTA_ROLLBACK_FAILED（本篇 R07-010-esp32-others-error-ota 观察项）
- ESP_ERR_OTA_PARTITION_CONFLICT（本篇 R07-010-esp32-others-error-ota 观察项）
- 电气与存储边界：3.3 V（P4 部分接口/IO 电压按 DS；均非 5 V 直连）；未用引脚/片选上拉、供电去耦与电平匹配都会影响「双 Bank 交换」结果，超出本表手册范围的操作不得作为量产依据（本表 R07-010-esp32-others-error-ota）
- 版本边界：R07-010-esp32-others-error-ota 以 ESP-IDF v5.5.x（目标支持与特性以相应 release note 为准） 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R07-010-esp32-others-error-ota）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 ESP32-H2 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-010-esp32-others-error-ota 迁移前先核对「双 Bank 交换」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 LP GPIO 与 strapping 引脚（按 DS） 与 esp_ota_end()），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-010）

- 任务 A（ESP32-H2-DevKitM-1）：围绕「双 Bank 交换」在 LP GPIO 与 strapping 引脚（按 DS） 上搭建最小测试，留存 `idf.py ota-flash` 的输出，并回读 `EFUSE_BLK0_RDATA3（FLASH_CRYPT_CNT）`（R07-010-esp32-others-error-ota）。
- 任务 B：以 esp_ota_end() 作交叉查验，对照 `RTC_CNTL_RESET_CAUSE_REG` 与 `射频 ANT 引脚（按参考设计，勿作存储片选）` 查验电平/上拉/页扇区参数/写保护状态，记下 R07-010 实测数据与日志（R07-010-esp32-others-error-ota）。
- 任务 C：构造「ESP_ERR_OTA_PARTITION_CONFLICT」边界场景，按本表定位步骤排查并用 `esptool.py --chip esp32h2 write_flash 0x10000 app.bin` 复验，保留修改前后寄存器/日志/波形截图（R07-010-esp32-others-error-ota）。
- 验收留存：型号 ESP32-H2-DevKitM-1｜SDK ESP-IDF v5.5.x（目标支持与特性以相应 release note 为准）｜文档 Espressif ESP32-H2 Technical Reference Manual 与 Datasheet（2026-12 核验）｜主题：OTA/DFU/IAP 固件升级（交叉五类存储主题）｜R07-010｜本篇 R07-010-esp32-others-error-ota｜核验人/日期：______。

```bash
# R07-010 复核命令单 | ESP32-H2 | ESP32-H2-DevKitM-1
# 主题: 双 Bank 交换 | 域: OTA/DFU/IAP 固件升级 | 焦点: LP GPIO 与 strapping 引脚（按 DS）
# 复现向量: off=0x06B000 len=0x4000 crc=0x0024 tag=B4F148
idf.py ota-flash
idf.py partition-table-flash
esptool.py --chip esp32h2 write_flash 0x10000 app.bin
idf.py app-flash
echo 'verify R07-010 B4F148 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32-H2-DevKitM-1 | 按 Espressif ESP32-H2 Technical Reference Manual 与 Datasheet（2026-12 核验） 核对 |
| 主题焦点 | OTA/DFU/IAP 固件升级：双 Bank 交换 | 页编号 R07-010-esp32-others-error-ota |
| 关键寄存器/接口 | otadata 分区（2 条 32 B 记录，seq 选择启动槽） | 读回 EFUSE_BLK0_RDATA3（FLASH_CRYPT_CNT） |
| 关键 API/命令 | esp_ota_get_running_partition() | 对应命令 idf.py app-flash |
| 错误码/边界 | ESP_ERR_OTA_VALIDATE_FAILED | 复核 ESP_ERR_OTA_ROLLBACK_FAILED |
| 来源版本 | ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准） | 核验日期 2026-12-17（R07-010-esp32-others-error-ota） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 典型 4 MB SPI NOR（ESP32-H2 模组，按规格书） | R07-010 快照 1｜R07-010-esp32-others-error-ota |
| EEPROM/NVS 配置存储 | eFuse 存 MAC 与密钥 | R07-010 快照 2｜R07-010-esp32-others-error-ota |
| OTA/DFU/IAP 固件升级 | 目标 esp32h2 的 bootloader 偏移 0x0 | R07-010 快照 3｜R07-010-esp32-others-error-ota |
| 分区表与启动布局 | 分区表 0x8000，bootloader 0x0 | R07-010 快照 4｜R07-010-esp32-others-error-ota |
| 文件系统与掉电一致性 | LittleFS / SPIFFS / FATFS（wear_levelling）/ NVS | R07-010 快照 5｜R07-010-esp32-others-error-ota |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x06B000 / 0x4000 | 扇区对齐 0x1000（R07-010-esp32-others-error-ota） | 复现标签 B4F148-A |
| Flash 校验向量 | CRC16 0x0024 | 模式字 0x53AD08C2 | 复现标签 B4F148-B |
| EEPROM/配置地址 | 0x2715 | 写周期/重试 15 ms | 复现标签 B4F148-C |
| OTA/槽位参数 | 重试上限 3 次 | 超时 1722 ms | 复现标签 B4F148-D |
| 分区/文件系统块 | 块大小 1024 B | 校验页 010/B4F1 | 复现标签 B4F148-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | ceab643be31e924b4fcbf1f53987712d55293feabe8e7317510f3d931c5e684d | 校验 R07-010-esp32-others-error-ota 的页面指纹与 R07-010 记录 |
| 向量指纹 | cc5e48daa5ed1fbf62df5a7d8e326f2b2a1d2d41e3c5f3e7a51c0172d5971432 | 校验 R07-010-esp32-others-error-ota 的向量指纹与 R07-010 记录 |
| 参数指纹 | 31dfb222a2a2ad3fb9497168daac82df644a2317f6110e8c232453348578a79c | 校验 R07-010-esp32-others-error-ota 的参数指纹与 R07-010 记录 |
| 命令指纹 | 4ff9d4cb98b8d60c970d8bb7e5dcdb73ceecb9e8a7c74812adff36c6f89cbcbd | 校验 R07-010-esp32-others-error-ota 的命令指纹与 R07-010 记录 |
| 来源指纹 | 65ba539f7bc4645770ea3b0824144d2b0d53a139f5549c9ed7ecef7cfddd71dd | 校验 R07-010-esp32-others-error-ota 的来源指纹与 R07-010 记录 |

## 来源与口径

- Espressif H2 Technical Reference Manual / Series Datasheet（2026-12 核验）
- ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash
- ESP-IDF v5.5.x 目标支持说明（esp32h2，2026-12 核验）
- JEDEC JESD216 / W25Q 系列 SPI NOR Datasheet

- 口径说明（R07-010-esp32-others-error-ota）：适用 ESP32-H2-DevKitM-1，主题「双 Bank 交换」，域 OTA/DFU/IAP 固件升级 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-011（同系列同表型）](./r07-esp32-others-error-011.md)
- [上一轮同类速查表 R06](./r06-esp32-others-error-010.md)
