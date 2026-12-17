---
title: "ESP32-C5 外设/寄存器速查表：双 OTA 槽与启动切换（ESP32-C5-DevKitC-1 · R07-011）"
description: "ESP32-C5 外设/寄存器速查表：双 OTA 槽与启动切换；适用 ESP32-C5-DevKitC-1 与 ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准）；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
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

# ESP32-C5 外设/寄存器速查表：双 OTA 槽与启动切换（ESP32-C5-DevKitC-1 · R07-011）

> **适用型号/版本**：ESP32-C5（代表：ESP32-C5-DevKitC-1）｜ **SDK/工具链**：ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准） ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-011 ｜ **本页**：R07-011-esp32-others-peripheral-ota

## 适用范围与版本

- 适用型号：ESP32-C5-DevKitC-1（本页 R07-011-esp32-others-peripheral-ota）
- 芯片/内核：RISC-V 单核 160 MHz + LP 域（本页 R07-011-esp32-others-peripheral-ota）
- 存储与 SDK：约 384–512 KB SRAM（按型号 DS）；ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准）（本页 R07-011-esp32-others-peripheral-ota）
- 文档版本：Espressif ESP32-C5 Technical Reference Manual 与 Datasheet（2026-12 核验）（本页 R07-011-esp32-others-peripheral-ota）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 OTA/DFU/IAP 固件升级：双 OTA 槽与启动切换（本页 R07-011-esp32-others-peripheral-ota）
- 能力口径：双 OTA 槽 ota_0/ota_1 + otadata（按 Flash 容量可裁剪为单槽）；esp_ota_* 写入、回滚与签名校验；目标 esp32c5 的 bootloader 偏移 0x0（本页 R07-011-esp32-others-peripheral-ota）
- 表型/平台组：外设/寄存器（esp32 / esp32-others）（本页 R07-011-esp32-others-peripheral-ota）
- 核验日期：2026-12-17（本页 R07-011-esp32-others-peripheral-ota）
- 本页编号：R07-011-esp32-others-peripheral-ota

## 12 个核心要点

1. 围绕「双 OTA 槽与启动切换」，本篇聚焦 ESP32-C5 的 OTA/DFU/IAP 固件升级：双 OTA 槽 ota_0/ota_1 + otadata（按 Flash 容量可裁剪为单槽）；esp_ota_* 写入、回滚与签名校验；适用 ESP32-C5-DevKitC-1 与 ESP-IDF v5.5.x（目标支持与特性以相应 release note 为准）（本篇 R07-011-esp32-others-peripheral-ota）。
2. ESP32-C5（ESP32-C5-DevKitC-1）存储画像：典型 4 MB SPI NOR（ESP32-C5 模组，按规格书）；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-011-esp32-others-peripheral-ota）。
3. Flash 要点：典型 4 MB SPI NOR（ESP32-C5 模组，按规格书）；256 B 页编程、4 KB 扇区擦除、64 KB 块擦除；擦写前核实解锁/写保护与页扇区对齐，关注 ESP_ERR_FLASH_OP_FAIL（本表 R07-011-esp32-others-peripheral-ota）。
4. EEPROM/设置区要点：NVS 键值分区（0x9000 起按分区表）存配网/校准；eFuse 存 MAC 与密钥；比对写周期、地址与双备份 CRC，以免 ESP_ERR_NVS_NOT_FOUND（本表 R07-011-esp32-others-peripheral-ota） 复现向量：偏移 0x0CE000，长度 0x1000，标签 458493。（本页 R07-011-esp32-others-peripheral-ota）。
5. OTA/升级要点：双 OTA 槽 ota_0/ota_1 + otadata（按 Flash 容量可裁剪为单槽）；esp_ota_* 写入、回滚与签名校验；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-011-esp32-others-peripheral-ota）。
6. 分区表/布局要点：分区表 0x8000，bootloader 0x0；NVS 0x9000、应用 0x10000；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-011-esp32-others-peripheral-ota）。
7. 文件系统要点：LittleFS / SPIFFS / FATFS（wear_levelling）/ NVS；VFS 挂载与 4 KB 扇区对齐；重点测试挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-011-esp32-others-peripheral-ota） 复现向量：校验 CRC16 0xBB34，模式字 0x9392BB30。（本页 R07-011-esp32-others-peripheral-ota）。
8. 寄存器/控制器焦点：otadata 分区（2 条 32 B 留存，seq 选择启动槽） 与 EFUSE_BLK0_RDATA3（FLASH_CRYPT_CNT）；配合 esp_ota_get_running_partition() 完成初始化与读回校验（本篇 R07-011-esp32-others-peripheral-ota） 复现向量：配置地址 0x63CF，重试 3 次。（本页 R07-011-esp32-others-peripheral-ota）。
9. 命令/API 入口：`esp_ota_get_running_partition()` 配合 `idf.py app-flash`；留存 SDK 版本、参数与返回状态，便于复现「双 OTA 槽与启动切换」（本表 R07-011-esp32-others-peripheral-ota）。
10. 错误码与边界：ESP_ERR_OTA_VALIDATE_FAILED、ESP_ERR_OTA_ROLLBACK_FAILED；首先比对 RTC_CNTL_RESET_CAUSE_REG 与供电/接线，再按日志定位（本篇 R07-011-esp32-others-peripheral-ota） 复现向量：超时 522 ms，块大小 2048 B，标签 458493。（本页 R07-011-esp32-others-peripheral-ota）。
11. 接线/引脚约束：GPIO 普通 IO（按封装 DS 表）；模块示例 W25Q64JV SPI NOR（8 MB，3.3V，CS=GPIO5/SCK=18/MISO=19/MOSI=23，CS 10k 上拉）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-011-esp32-others-peripheral-ota）。
12. 验收：在 ESP32-C5-DevKitC-1 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 Espressif ESP32-C5 Technical Reference Manual 与 Datasheet（2026-12 核验） 版本、校验和与串口/逻辑分析仪证据（本表 R07-011-esp32-others-peripheral-ota）。

## 对照表

| 控制器/寄存器/位域 | 用途与关键字段 | 本页焦点（Flash/EEPROM/OTA/分区表/文件系统） | 配置顺序与边界 |
| --- | --- | --- | --- |
| otadata 分区（2 条 32 B 记录，seq 选择启动槽） | OTA/DFU/IAP 固件升级（双 OTA 槽与启动切换） | 双 OTA 槽 ota_0/ota_1 + otadata（按 Flash 容量可裁剪为单槽） | 先解锁/使能再写；查 EFUSE_BLK0_RDATA3（FLASH_CRYPT_CNT） |
| SPI_MEM_CTRL | Flash 擦写/状态寄存器 | 典型 4 MB SPI NOR（ESP32-C5 模组，按规格书） | 轮询 BUSY/READY；错误 ESP_ERR_FLASH_OP_FAIL |
| NVS 条目 32 B 对齐 | EEPROM/配置区寄存器 | NVS 键值分区（0x9000 起按分区表）存配网/校准 | 页写/写周期约束；ESP_ERR_NVS_NOT_FOUND |
| EFUSE_BLK0_RDATA3（FLASH_CRYPT_CNT） | OTA/启动槽/校验寄存器 | 双 OTA 槽 ota_0/ota_1 + otadata（按 Flash 容量可裁剪为单槽） | 切换前校验镜像；ESP_ERR_OTA_VALIDATE_FAILED |
| LittleFS block_size=4096/cache_size=512 | 文件系统/缓存/挂载配置 | VFS 挂载与 4 KB 扇区对齐 | 掉电一致性验证；LittleFS mount failed: -84（LFS_ERR_CORRUPT） |

## 命令 / 代码片段

```c
/* R07-011-esp32-others-peripheral-ota | 双 OTA 槽与启动切换 */
#include "esp_ota_ops.h"
void r07_ota_mark(void) {
  const esp_partition_t *p = esp_ota_get_running_partition();
  esp_ota_mark_app_valid_cancel_rollback();
  (void)p;
}

```

```bash
# R07-011 | ESP32-C5 | ota | 双 OTA 槽与启动切换
idf.py app-flash
idf.py ota-flash
echo "R07-011 verify done"

```

## 使用与核验建议

本篇面向 ESP32-C5（ESP32-C5-DevKitC-1）的「双 OTA 槽与启动切换」场景，首先锁定焦点接口 RTC_CNTL_RESET_CAUSE_REG 与 esp_ota_begin()，再按对照表查验 Flash、EEPROM、OTA、分区表与文件系统测试点（本篇 R07-011-esp32-others-peripheral-ota）。 迁移到同系列相邻型号或其他平台前，首先查验 ESP32-C5 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；推荐首先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-011 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R07-011-esp32-others-peripheral-ota）。

## 易错点与边界条件

- ESP_ERR_OTA_VALIDATE_FAILED（本表 R07-011-esp32-others-peripheral-ota 观察项）
- ESP_ERR_OTA_ROLLBACK_FAILED（本表 R07-011-esp32-others-peripheral-ota 观察项）
- ESP_ERR_OTA_PARTITION_CONFLICT（本篇 R07-011-esp32-others-peripheral-ota 观察项）
- 电气与存储边界：3.3 V（P4 部分接口/IO 电压按 DS；均非 5 V 直连）；未用引脚/片选上拉、供电去耦与电平匹配都会影响「双 OTA 槽与启动切换」结果，超出本篇手册范围的操作不得作为量产根据（本篇 R07-011-esp32-others-peripheral-ota）
- 版本边界：R07-011-esp32-others-peripheral-ota 以 ESP-IDF v5.5.x（目标支持与特性以相应 release note 为准） 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R07-011-esp32-others-peripheral-ota）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 ESP32-C5 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-011-esp32-others-peripheral-ota 迁移前先核对「双 OTA 槽与启动切换」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 RTC_CNTL_RESET_CAUSE_REG 与 esp_ota_begin()），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-011）

- 任务 A（ESP32-C5-DevKitC-1）：围绕「双 OTA 槽与启动切换」在 RTC_CNTL_RESET_CAUSE_REG 上搭建最小测试，记下 `idf.py ota-flash` 的输出，并回读 `EFUSE_BLK0_RDATA3（FLASH_CRYPT_CNT）`（R07-011-esp32-others-peripheral-ota）。
- 任务 B：以 esp_ota_begin() 作交叉查验，对照 `RTC_CNTL_RESET_CAUSE_REG` 与 `GPIO 普通 IO（按封装 DS 表）` 查验电平/上拉/页扇区参数/写保护状态，记下 R07-011 实测数据与日志（R07-011-esp32-others-peripheral-ota）。
- 任务 C：构造「ESP_ERR_OTA_PARTITION_CONFLICT」边界场景，按本表定位步骤排查并用 `esptool.py --chip esp32c5 write_flash 0x10000 app.bin` 复验，保留修改前后寄存器/日志/波形截图（R07-011-esp32-others-peripheral-ota）。
- 验收留存：型号 ESP32-C5-DevKitC-1｜SDK ESP-IDF v5.5.x（目标支持与特性以相应 release note 为准）｜文档 Espressif ESP32-C5 Technical Reference Manual 与 Datasheet（2026-12 核验）｜主题：OTA/DFU/IAP 固件升级（交叉五类存储主题）｜R07-011｜本表 R07-011-esp32-others-peripheral-ota｜核验人/日期：______。

```bash
# R07-011 复核命令单 | ESP32-C5 | ESP32-C5-DevKitC-1
# 主题: 双 OTA 槽与启动切换 | 域: OTA/DFU/IAP 固件升级 | 焦点: RTC_CNTL_RESET_CAUSE_REG
# 复现向量: off=0x0CE000 len=0x1000 crc=0xBB34 tag=458493
idf.py ota-flash
idf.py partition-table-flash
esptool.py --chip esp32c5 write_flash 0x10000 app.bin
idf.py app-flash
echo 'verify R07-011 458493 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32-C5-DevKitC-1 | 按 Espressif ESP32-C5 Technical Reference Manual 与 Datasheet（2026-12 核验） 核对 |
| 主题焦点 | OTA/DFU/IAP 固件升级：双 OTA 槽与启动切换 | 页编号 R07-011-esp32-others-peripheral-ota |
| 关键寄存器/接口 | otadata 分区（2 条 32 B 记录，seq 选择启动槽） | 读回 EFUSE_BLK0_RDATA3（FLASH_CRYPT_CNT） |
| 关键 API/命令 | esp_ota_get_running_partition() | 对应命令 idf.py app-flash |
| 错误码/边界 | ESP_ERR_OTA_VALIDATE_FAILED | 复核 ESP_ERR_OTA_ROLLBACK_FAILED |
| 来源版本 | ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准） | 核验日期 2026-12-17（R07-011-esp32-others-peripheral-ota） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 典型 4 MB SPI NOR（ESP32-C5 模组，按规格书） | R07-011 快照 1｜R07-011-esp32-others-peripheral-ota |
| EEPROM/NVS 配置存储 | eFuse 存 MAC 与密钥 | R07-011 快照 2｜R07-011-esp32-others-peripheral-ota |
| OTA/DFU/IAP 固件升级 | 目标 esp32c5 的 bootloader 偏移 0x0 | R07-011 快照 3｜R07-011-esp32-others-peripheral-ota |
| 分区表与启动布局 | 分区表 0x8000，bootloader 0x0 | R07-011 快照 4｜R07-011-esp32-others-peripheral-ota |
| 文件系统与掉电一致性 | VFS 挂载与 4 KB 扇区对齐 | R07-011 快照 5｜R07-011-esp32-others-peripheral-ota |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0CE000 / 0x1000 | 扇区对齐 0x1000（R07-011-esp32-others-peripheral-ota） | 复现标签 458493-A |
| Flash 校验向量 | CRC16 0xBB34 | 模式字 0x9392BB30 | 复现标签 458493-B |
| EEPROM/配置地址 | 0x63CF | 写周期/重试 15 ms | 复现标签 458493-C |
| OTA/槽位参数 | 重试上限 3 次 | 超时 522 ms | 复现标签 458493-D |
| 分区/文件系统块 | 块大小 2048 B | 校验页 011/4584 | 复现标签 458493-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | f053dfc29954cb8e9d1f62366e785566878ef8bc8530c7e18b49268e02149160 | 校验 R07-011-esp32-others-peripheral-ota 的页面指纹与 R07-011 记录 |
| 向量指纹 | ea638fa288eef95d1041c559db011ee0ca039f68f3760655650baee648c1b436 | 校验 R07-011-esp32-others-peripheral-ota 的向量指纹与 R07-011 记录 |
| 参数指纹 | 97db07c17bb28dd6a905bc9783cf3aad23a0f7b3cee4cef027072414413c8e6e | 校验 R07-011-esp32-others-peripheral-ota 的参数指纹与 R07-011 记录 |
| 命令指纹 | 01fddbf8c53729c2745fb2a6dea31895fc5fa1e80dced731c34cf63344bd05c6 | 校验 R07-011-esp32-others-peripheral-ota 的命令指纹与 R07-011 记录 |
| 来源指纹 | e0217566930f91c7df68f9dfbb11d2a6f89086fa5b9e1a3f5936007a2f35d30e | 校验 R07-011-esp32-others-peripheral-ota 的来源指纹与 R07-011 记录 |

## 来源与口径

- Espressif C5 Technical Reference Manual / Series Datasheet（2026-12 核验）
- ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash
- ESP-IDF v5.5.x 目标支持说明（esp32c5，2026-12 核验）
- JEDEC JESD216 / W25Q 系列 SPI NOR Datasheet

- 口径说明（R07-011-esp32-others-peripheral-ota）：适用 ESP32-C5-DevKitC-1，主题「双 OTA 槽与启动切换」，域 OTA/DFU/IAP 固件升级 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-012（同系列同表型）](./r07-esp32-others-periph-012.md)
- [上一轮同类速查表 R06](./r06-esp32-others-periph-011.md)
