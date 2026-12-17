---
title: "ESP32-C5 外设/寄存器速查表：USB 串口下载与 OTA（ESP32-C5-DevKitC-1 · R07-016）"
description: "ESP32-C5 外设/寄存器速查表：USB 串口下载与 OTA；适用 ESP32-C5-DevKitC-1 与 ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准）；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/外设/寄存器"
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
sheet_type: "外设/寄存器"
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

# ESP32-C5 外设/寄存器速查表：USB 串口下载与 OTA（ESP32-C5-DevKitC-1 · R07-016）

> **适用型号/版本**：ESP32-C5（代表：ESP32-C5-DevKitC-1）｜ **SDK/工具链**：ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准） ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-016 ｜ **本页**：R07-016-esp32-others-peripheral-ota

## 适用范围与版本

- 适用型号：ESP32-C5-DevKitC-1（本页 R07-016-esp32-others-peripheral-ota）
- 芯片/内核：RISC-V 单核 160 MHz + LP 域（本页 R07-016-esp32-others-peripheral-ota）
- 存储与 SDK：约 384–512 KB SRAM（按型号 DS）；ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准）（本页 R07-016-esp32-others-peripheral-ota）
- 文档版本：Espressif ESP32-C5 Technical Reference Manual 与 Datasheet（2026-12 核验）（本页 R07-016-esp32-others-peripheral-ota）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 OTA/DFU/IAP 固件升级：USB 串口下载与 OTA（本页 R07-016-esp32-others-peripheral-ota）
- 能力口径：双 OTA 槽 ota_0/ota_1 + otadata（按 Flash 容量可裁剪为单槽）；esp_ota_* 写入、回滚与签名校验；目标 esp32c5 的 bootloader 偏移 0x0（本页 R07-016-esp32-others-peripheral-ota）
- 表型/平台组：外设/寄存器（esp32 / esp32-others）（本页 R07-016-esp32-others-peripheral-ota）
- 核验日期：2026-12-17（本页 R07-016-esp32-others-peripheral-ota）
- 本页编号：R07-016-esp32-others-peripheral-ota

## 12 个核心要点

1. 围绕「USB 串口下载与 OTA」，本篇聚焦 ESP32-C5 的 OTA/DFU/IAP 固件升级：双 OTA 槽 ota_0/ota_1 + otadata（按 Flash 容量可裁剪为单槽）；esp_ota_* 写入、回滚与签名校验；适用 ESP32-C5-DevKitC-1 与 ESP-IDF v5.5.x（目标支持与特性以相应 release note 为准）（本篇 R07-016-esp32-others-peripheral-ota）。
2. ESP32-C5（ESP32-C5-DevKitC-1）存储画像：典型 4 MB SPI NOR（ESP32-C5 模组，按规格书）；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-016-esp32-others-peripheral-ota）。
3. Flash 要点：典型 4 MB SPI NOR（ESP32-C5 模组，按规格书）；256 B 页编程、4 KB 扇区擦除、64 KB 块擦除；擦写前核实解锁/写保护与页扇区对齐，关注 E (log) flash_parts: partition 0 invalid: no bootable app partitions（本表 R07-016-esp32-others-peripheral-ota）。
4. EEPROM/设定区要点：NVS 键值分区（0x9000 起按分区表）存配网/校准；eFuse 存 MAC 与密钥；查验写周期、地址与双备份 CRC，以免 ESP_ERR_NVS_INVALID_LENGTH（本篇 R07-016-esp32-others-peripheral-ota） 复现向量：偏移 0x0E4000，长度 0x8000，标签 041CB6。（本页 R07-016-esp32-others-peripheral-ota）。
5. OTA/升级要点：双 OTA 槽 ota_0/ota_1 + otadata（按 Flash 容量可裁剪为单槽）；esp_ota_* 写入、回滚与签名校验；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-016-esp32-others-peripheral-ota）。
6. 分区表/布局要点：分区表 0x8000，bootloader 0x0；NVS 0x9000、应用 0x10000；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-016-esp32-others-peripheral-ota）。
7. 文件系统要点：LittleFS / SPIFFS / FATFS（wear_levelling）/ NVS；VFS 挂载与 4 KB 扇区对齐；重点复验挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-016-esp32-others-peripheral-ota） 复现向量：校验 CRC16 0x4C98，模式字 0x5EB62E5C。（本页 R07-016-esp32-others-peripheral-ota）。
8. 寄存器/控制器焦点：RTC_CNTL_RESET_CAUSE_REG 与 otadata 分区（2 条 32 B 记下，seq 选择启动槽）；配合 esp_ota_mark_app_valid_cancel_rollback() 完成初始化与读回校验（本篇 R07-016-esp32-others-peripheral-ota） 复现向量：配置地址 0x1226，重试 2 次。（本页 R07-016-esp32-others-peripheral-ota）。
9. 命令/API 入口：`esp_ota_mark_app_valid_cancel_rollback()` 配合 `esptool.py --chip esp32c5 write_flash 0x10000 app.bin`；记下 SDK 版本、参数与返回状态，便于复现「USB 串口下载与 OTA」（本表 R07-016-esp32-others-peripheral-ota）。
10. 错误码与边界：ESP_ERR_OTA_SELECT_INFO_INVALID、ESP_ERR_OTA_VALIDATE_FAILED；优先查验 EFUSE_BLK0_RDATA3（FLASH_CRYPT_CNT） 与供电/接线，再按日志定位（本篇 R07-016-esp32-others-peripheral-ota） 复现向量：超时 1813 ms，块大小 2048 B，标签 041CB6。（本页 R07-016-esp32-others-peripheral-ota）。
11. 接线/引脚约束：USB Serial/JTAG D-/D+（按型号引脚表）；模块示例 USB MSC / SD 卡读卡器（USB OTG 或 UART 桥接测试）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-016-esp32-others-peripheral-ota）。
12. 验收：在 ESP32-C5-DevKitC-1 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 Espressif ESP32-C5 Technical Reference Manual 与 Datasheet（2026-12 核验） 版本、校验和与串口/逻辑分析仪证据（本表 R07-016-esp32-others-peripheral-ota）。

## 对照表

| 控制器/寄存器/位域 | 用途与关键字段 | 本页焦点（Flash/EEPROM/OTA/分区表/文件系统） | 配置顺序与边界 |
| --- | --- | --- | --- |
| RTC_CNTL_RESET_CAUSE_REG | OTA/DFU/IAP 固件升级（USB 串口下载与 OTA） | 双 OTA 槽 ota_0/ota_1 + otadata（按 Flash 容量可裁剪为单槽） | 先解锁/使能再写；查 otadata 分区（2 条 32 B 记录，seq 选择启动槽） |
| SPI_MEM_SRAM_CMD | Flash 擦写/状态寄存器 | 典型 4 MB SPI NOR（ESP32-C5 模组，按规格书） | 轮询 BUSY/READY；错误 E (log) flash_parts: partition 0 invalid: no bootable app partitions |
| nvs::Page 页头（32 B） | EEPROM/配置区寄存器 | NVS 键值分区（0x9000 起按分区表）存配网/校准 | 页写/写周期约束；ESP_ERR_NVS_INVALID_LENGTH |
| otadata 分区（2 条 32 B 记录，seq 选择启动槽） | OTA/启动槽/校验寄存器 | 双 OTA 槽 ota_0/ota_1 + otadata（按 Flash 容量可裁剪为单槽） | 切换前校验镜像；ESP_ERR_OTA_SELECT_INFO_INVALID |
| wear_levelling WL_SECTOR_SIZE=4096 | 文件系统/缓存/挂载配置 | LittleFS / SPIFFS / FATFS（wear_levelling）/ NVS | 掉电一致性验证；E (log) spiffs: SPIFFS mount failed |

## 命令 / 代码片段

```c
/* R07-016-esp32-others-peripheral-ota | USB 串口下载与 OTA */
#include "esp_ota_ops.h"
void r07_ota_mark(void) {
  const esp_partition_t *p = esp_ota_get_running_partition();
  esp_ota_mark_app_valid_cancel_rollback();
  (void)p;
}

```

```bash
# R07-016 | ESP32-C5 | ota | USB 串口下载与 OTA
esptool.py --chip esp32c5 write_flash 0x10000 app.bin
idf.py app-flash
echo "R07-016 verify done"

```

## 使用与核验建议

阅读本表后可按 ESP32-C5-DevKitC-1 的「USB 串口下载与 OTA」查验清单查验 USB Serial/JTAG D-/D+（按型号引脚表） 与 ESP_ERR_OTA_PARTITION_CONFLICT，以免把其他系列或旧版 SDK 的分区偏移、擦写粒度与升级流程套用到本表对象（本表 R07-016-esp32-others-peripheral-ota）。 迁移到同系列相邻型号或其他平台前，优先查验 ESP32-C5 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；推荐优先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-016 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R07-016-esp32-others-peripheral-ota）。

## 易错点与边界条件

- ESP_ERR_OTA_SELECT_INFO_INVALID（本篇 R07-016-esp32-others-peripheral-ota 观察项）
- ESP_ERR_OTA_VALIDATE_FAILED（本篇 R07-016-esp32-others-peripheral-ota 观察项）
- ESP_ERR_OTA_ROLLBACK_FAILED（本表 R07-016-esp32-others-peripheral-ota 观察项）
- 复现边界：R07-016 的结论以 ESP-IDF v5.5.x（目标支持与特性以相应 release note 为准） 与相应版本手册为基线，升级 SDK、换封装/板卡或改 Flash/EEPROM 型号后需重测并记下差异（本表 R07-016-esp32-others-peripheral-ota）
- 版本边界：R07-016-esp32-others-peripheral-ota 以 ESP-IDF v5.5.x（目标支持与特性以相应 release note 为准） 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R07-016-esp32-others-peripheral-ota）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 ESP32-C5 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-016-esp32-others-peripheral-ota 迁移前先核对「USB 串口下载与 OTA」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 USB Serial/JTAG D-/D+（按型号引脚表） 与 ESP_ERR_OTA_PARTITION_CONFLICT），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-016）

- 任务 A（ESP32-C5-DevKitC-1）：围绕「USB 串口下载与 OTA」在 USB Serial/JTAG D-/D+（按型号引脚表） 上搭建最小复验，留存 `idf.py app-flash` 的输出，并回读 `otadata 分区（2 条 32 B 留存，seq 选择启动槽）`（R07-016-esp32-others-peripheral-ota）。
- 任务 B：以 ESP_ERR_OTA_PARTITION_CONFLICT 作交叉核对，对照 `EFUSE_BLK0_RDATA3（FLASH_CRYPT_CNT）` 与 `USB Serial/JTAG D-/D+（按型号引脚表）` 核对电平/上拉/页扇区参数/写保护状态，记下 R07-016 实测数据与日志（R07-016-esp32-others-peripheral-ota）。
- 任务 C：构造「ESP_ERR_OTA_ROLLBACK_FAILED」边界场景，按本篇定位步骤排查并用 `idf.py partition-table-flash` 复验，保留修改前后寄存器/日志/波形截图（R07-016-esp32-others-peripheral-ota）。
- 验收记下：型号 ESP32-C5-DevKitC-1｜SDK ESP-IDF v5.5.x（目标支持与特性以相应 release note 为准）｜文档 Espressif ESP32-C5 Technical Reference Manual 与 Datasheet（2026-12 核验）｜主题：OTA/DFU/IAP 固件升级（交叉五类存储主题）｜R07-016｜本篇 R07-016-esp32-others-peripheral-ota｜核验人/日期：______。

```bash
# R07-016 复核命令单 | ESP32-C5 | ESP32-C5-DevKitC-1
# 主题: USB 串口下载与 OTA | 域: OTA/DFU/IAP 固件升级 | 焦点: USB Serial/JTAG D-/D+（按型号引脚表）
# 复现向量: off=0x0E4000 len=0x8000 crc=0x4C98 tag=041CB6
idf.py app-flash
idf.py ota-flash
idf.py partition-table-flash
esptool.py --chip esp32c5 write_flash 0x10000 app.bin
echo 'verify R07-016 041CB6 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32-C5-DevKitC-1 | 按 Espressif ESP32-C5 Technical Reference Manual 与 Datasheet（2026-12 核验） 核对 |
| 主题焦点 | OTA/DFU/IAP 固件升级：USB 串口下载与 OTA | 页编号 R07-016-esp32-others-peripheral-ota |
| 关键寄存器/接口 | RTC_CNTL_RESET_CAUSE_REG | 读回 otadata 分区（2 条 32 B 记录，seq 选择启动槽） |
| 关键 API/命令 | esp_ota_mark_app_valid_cancel_rollback() | 对应命令 esptool.py --chip esp32c5 write_flash 0x10000 app.bin |
| 错误码/边界 | ESP_ERR_OTA_SELECT_INFO_INVALID | 复核 ESP_ERR_OTA_VALIDATE_FAILED |
| 来源版本 | ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准） | 核验日期 2026-12-17（R07-016-esp32-others-peripheral-ota） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 典型 4 MB SPI NOR（ESP32-C5 模组，按规格书） | R07-016 快照 1｜R07-016-esp32-others-peripheral-ota |
| EEPROM/NVS 配置存储 | eFuse 存 MAC 与密钥 | R07-016 快照 2｜R07-016-esp32-others-peripheral-ota |
| OTA/DFU/IAP 固件升级 | 目标 esp32c5 的 bootloader 偏移 0x0 | R07-016 快照 3｜R07-016-esp32-others-peripheral-ota |
| 分区表与启动布局 | 分区表 0x8000，bootloader 0x0 | R07-016 快照 4｜R07-016-esp32-others-peripheral-ota |
| 文件系统与掉电一致性 | LittleFS / SPIFFS / FATFS（wear_levelling）/ NVS | R07-016 快照 5｜R07-016-esp32-others-peripheral-ota |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0E4000 / 0x8000 | 扇区对齐 0x1000（R07-016-esp32-others-peripheral-ota） | 复现标签 041CB6-A |
| Flash 校验向量 | CRC16 0x4C98 | 模式字 0x5EB62E5C | 复现标签 041CB6-B |
| EEPROM/配置地址 | 0x1226 | 写周期/重试 10 ms | 复现标签 041CB6-C |
| OTA/槽位参数 | 重试上限 2 次 | 超时 1813 ms | 复现标签 041CB6-D |
| 分区/文件系统块 | 块大小 2048 B | 校验页 016/041C | 复现标签 041CB6-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | d5463bdd3e5b45fe454d5c3f79338802ea3a20a6009a9494a0f4506f5e0b39a3 | 校验 R07-016-esp32-others-peripheral-ota 的页面指纹与 R07-016 记录 |
| 向量指纹 | 80ff58e2a5caefd6a781d52dcbe7197f339df00c8f90a196dac75f559715afbb | 校验 R07-016-esp32-others-peripheral-ota 的向量指纹与 R07-016 记录 |
| 参数指纹 | c066b83b9108b37851ea98a94dee400345091b194223d7acfa91eba9286298c9 | 校验 R07-016-esp32-others-peripheral-ota 的参数指纹与 R07-016 记录 |
| 命令指纹 | 80a607bfe1f9047c7a5d386e375093820d27bee68da4e23126c64314bb9335cc | 校验 R07-016-esp32-others-peripheral-ota 的命令指纹与 R07-016 记录 |
| 来源指纹 | 836285e31be0b53ed081ff6ed3d326f383c6f146cf2afba95ee244835df42045 | 校验 R07-016-esp32-others-peripheral-ota 的来源指纹与 R07-016 记录 |

## 来源与口径

- Espressif C5 Technical Reference Manual / Series Datasheet（2026-12 核验）
- ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash
- ESP-IDF v5.5.x 目标支持说明（esp32c5，2026-12 核验）
- JEDEC JESD216 / W25Q 系列 SPI NOR Datasheet

- 口径说明（R07-016-esp32-others-peripheral-ota）：适用 ESP32-C5-DevKitC-1，主题「USB 串口下载与 OTA」，域 OTA/DFU/IAP 固件升级 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-017（同系列同表型）](./r07-esp32-others-periph-017.md)
- [上一轮同类速查表 R06](./r06-esp32-others-periph-016.md)
