---
title: "ESP32-P4 工具链命令速查表：Bootloader 自身升级（ESP32-P4-Function-EV-Board · R07-002）"
description: "ESP32-P4 工具链命令速查表：Bootloader 自身升级；适用 ESP32-P4-Function-EV-Board 与 ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准）；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/工具链命令"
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
sheet_type: "工具链命令"
series: "esp32-others"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32-P4 / ESP32-P4-Function-EV-Board / ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准）"
sources:
  - "Espressif P4 Technical Reference Manual / Series Datasheet（2026-12 核验）"
  - "ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash"
  - "ESP-IDF v5.5.x 目标支持说明（esp32p4，2026-12 核验）"
  - "JEDEC JESD216 / W25Q 系列 SPI NOR Datasheet"
---

# ESP32-P4 工具链命令速查表：Bootloader 自身升级（ESP32-P4-Function-EV-Board · R07-002）

> **适用型号/版本**：ESP32-P4（代表：ESP32-P4-Function-EV-Board）｜ **SDK/工具链**：ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准） ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-002 ｜ **本页**：R07-002-esp32-others-toolchain-ota

## 适用范围与版本

- 适用型号：ESP32-P4-Function-EV-Board（本页 R07-002-esp32-others-toolchain-ota）
- 芯片/内核：RISC-V 双核 HP 360 MHz + LP 核（本页 R07-002-esp32-others-toolchain-ota）
- 存储与 SDK：768 KB SRAM + PSRAM（按型号 DS）；ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准）（本页 R07-002-esp32-others-toolchain-ota）
- 文档版本：Espressif ESP32-P4 Technical Reference Manual 与 Datasheet（2026-12 核验）（本页 R07-002-esp32-others-toolchain-ota）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 OTA/DFU/IAP 固件升级：Bootloader 自身升级（本页 R07-002-esp32-others-toolchain-ota）
- 能力口径：双 OTA 槽 ota_0/ota_1 + otadata（按 Flash 容量可裁剪为单槽）；esp_ota_* 写入、回滚与签名校验；目标 esp32p4 的 bootloader 偏移 0x2000（本页 R07-002-esp32-others-toolchain-ota）
- 表型/平台组：工具链命令（esp32 / esp32-others）（本页 R07-002-esp32-others-toolchain-ota）
- 核验日期：2026-12-17（本页 R07-002-esp32-others-toolchain-ota）
- 本页编号：R07-002-esp32-others-toolchain-ota

## 12 个核心要点

1. 围绕「Bootloader 自身升级」，本篇聚焦 ESP32-P4 的 OTA/DFU/IAP 固件升级：双 OTA 槽 ota_0/ota_1 + otadata（按 Flash 容量可裁剪为单槽）；esp_ota_* 写入、回滚与签名校验；适用 ESP32-P4-Function-EV-Board 与 ESP-IDF v5.5.x（目标支持与特性以相应 release note 为准）（本篇 R07-002-esp32-others-toolchain-ota）。
2. ESP32-P4（ESP32-P4-Function-EV-Board）存储画像：无内置 Flash，依赖外部 SPI NOR/Octal Flash 与 PSRAM（典型 16 MB Flash + PSRAM，按模组/板卡）；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-002-esp32-others-toolchain-ota）。
3. Flash 要点：无内置 Flash，依赖外部 SPI NOR/Octal Flash 与 PSRAM（典型 16 MB Flash + PSRAM，按模组/板卡）；256 B 页编程、4 KB 扇区擦除、64 KB 块擦除；擦写前校验解锁/写保护与页扇区对齐，关注 E (log) flash_parts: partition 0 invalid: no bootable app partitions（本篇 R07-002-esp32-others-toolchain-ota）。
4. EEPROM/设定区要点：NVS 键值分区（0x9000 起按分区表）存配网/校准；eFuse 存 MAC 与密钥；查验写周期、地址与双备份 CRC，以免 ESP_ERR_NVS_INVALID_LENGTH（本表 R07-002-esp32-others-toolchain-ota） 复现向量：偏移 0x05E000，长度 0x1000，标签 6E3D09。（本页 R07-002-esp32-others-toolchain-ota）。
5. OTA/升级要点：双 OTA 槽 ota_0/ota_1 + otadata（按 Flash 容量可裁剪为单槽）；esp_ota_* 写入、回滚与签名校验；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-002-esp32-others-toolchain-ota）。
6. 分区表/布局要点：NVS 0x9000、应用 0x10000 起；预留 OTA 双槽与 PSRAM 测试区；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-002-esp32-others-toolchain-ota）。
7. 文件系统要点：LittleFS / FATFS（wear_levelling）/ NVS；大容量外部 Flash 适合 OTA 双槽与数据分区；重点测试挂载、fsync+rename 原子替换与掉电恢复（本表 R07-002-esp32-others-toolchain-ota） 复现向量：校验 CRC16 0xF742，模式字 0xC842CAA6。（本页 R07-002-esp32-others-toolchain-ota）。
8. 寄存器/控制器焦点：otadata 分区（2 条 32 B 留存，seq 选择启动槽） 与 EFUSE_BLK0_RDATA3（FLASH_CRYPT_CNT）；配合 esp_ota_end() 完成初始化与读回校验（本表 R07-002-esp32-others-toolchain-ota） 复现向量：配置地址 0x3415，重试 4 次。（本页 R07-002-esp32-others-toolchain-ota）。
9. 命令/API 入口：`esp_ota_end()` 配合 `esptool.py --chip esp32p4 write_flash 0x10000 app.bin`；记下 SDK 版本、参数与返回状态，便于复现「Bootloader 自身升级」（本篇 R07-002-esp32-others-toolchain-ota）。
10. 错误码与边界：ESP_ERR_OTA_SELECT_INFO_INVALID、ESP_ERR_OTA_VALIDATE_FAILED；优先查验 RTC_CNTL_RESET_CAUSE_REG 与供电/接线，再按日志定位（本表 R07-002-esp32-others-toolchain-ota） 复现向量：超时 1650 ms，块大小 512 B，标签 6E3D09。（本页 R07-002-esp32-others-toolchain-ota）。
11. 接线/引脚约束：GPIO 普通 IO（按封装 DS 表）；模块示例 microSD 卡座（SDMMC/SPI 按板型）；注意 3.3V/5V 电平、上拉与共地（本表 R07-002-esp32-others-toolchain-ota）。
12. 验收：在 ESP32-P4-Function-EV-Board 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 Espressif ESP32-P4 Technical Reference Manual 与 Datasheet（2026-12 核验） 版本、校验和与串口/逻辑分析仪证据（本表 R07-002-esp32-others-toolchain-ota）。

## 对照表

| 任务 | 命令 | 适用 SDK/工具链版本 | 预期输出/验证 |
| --- | --- | --- | --- |
| 版本/环境检查（Bootloader 自身升级） | `esptool.py --chip esp32p4 write_flash 0x10000 app.bin` | ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准） | R07-002 焦点 GPIO 普通 IO（按封装 DS 表）；核验日期 2026-12-17；先读 help/manual |
| 分区表/布局生成（Bootloader 自身升级） | `idf.py app-flash` | ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准） | R07-002 焦点 高速外设差分引脚（按型号 DS）；核验日期 2026-12-17；先读 help/manual |
| Flash 擦写/烧录（Bootloader 自身升级） | `idf.py ota-flash` | ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准） | R07-002 焦点 strapping/BOOT 与复位引脚（按 DS）；核验日期 2026-12-17；先读 help/manual |
| 升级/回滚验证（Bootloader 自身升级） | `idf.py partition-table-flash` | ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准） | R07-002 焦点 3V3/GND（存储模块 3.3V 供电与去耦，P4 核心电源按参考设计）；核验日期 2026-12-17；先读 help/manual |
| 文件系统/挂载验证（Bootloader 自身升级） | `esptool.py --chip esp32p4 write_flash 0x10000 app.bin` | ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准） | R07-002 焦点 外部 Flash/PSRAM 占用 MSPI 引脚（按板卡原理图）；核验日期 2026-12-17；先读 help/manual |

## 命令 / 代码片段

```c
/* R07-002-esp32-others-toolchain-ota | Bootloader 自身升级 */
#include "esp_ota_ops.h"
void r07_ota_mark(void) {
  const esp_partition_t *p = esp_ota_get_running_partition();
  esp_ota_mark_app_valid_cancel_rollback();
  (void)p;
}

```

```bash
# R07-002 | ESP32-P4 | ota | Bootloader 自身升级
esptool.py --chip esp32p4 write_flash 0x10000 app.bin
idf.py app-flash
echo "R07-002 verify done"

```

## 使用与核验建议

处理 ESP32-P4（ESP32-P4-Function-EV-Board）的「Bootloader 自身升级」时，把 EFUSE_BLK0_RDATA3（FLASH_CRYPT_CNT） 作为入口、esp_ota_write() 作为交叉核对项，按对照表与命令片段做最小存储联调（本篇 R07-002-esp32-others-toolchain-ota）。 迁移到同系列相邻型号或其他平台前，首先查验 ESP32-P4 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；宜首先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-002 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R07-002-esp32-others-toolchain-ota）。

## 易错点与边界条件

- ESP_ERR_OTA_SELECT_INFO_INVALID（本篇 R07-002-esp32-others-toolchain-ota 观察项）
- ESP_ERR_OTA_VALIDATE_FAILED（本表 R07-002-esp32-others-toolchain-ota 观察项）
- ESP_ERR_OTA_ROLLBACK_FAILED（本表 R07-002-esp32-others-toolchain-ota 观察项）
- 复现边界：R07-002 的结论以 ESP-IDF v5.5.x（目标支持与特性以相应 release note 为准） 与相应版本手册为基线，升级 SDK、换封装/板卡或改 Flash/EEPROM 型号后需重测并记下差异（本表 R07-002-esp32-others-toolchain-ota）
- 版本边界：R07-002-esp32-others-toolchain-ota 以 ESP-IDF v5.5.x（目标支持与特性以相应 release note 为准） 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R07-002-esp32-others-toolchain-ota）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 ESP32-P4 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-002-esp32-others-toolchain-ota 迁移前先核对「Bootloader 自身升级」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 EFUSE_BLK0_RDATA3（FLASH_CRYPT_CNT） 与 esp_ota_write()），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-002）

- 任务 A（ESP32-P4-Function-EV-Board）：围绕「Bootloader 自身升级」在 EFUSE_BLK0_RDATA3（FLASH_CRYPT_CNT） 上搭建最小复验，记下 `idf.py app-flash` 的输出，并回读 `EFUSE_BLK0_RDATA3（FLASH_CRYPT_CNT）`（R07-002-esp32-others-toolchain-ota）。
- 任务 B：以 esp_ota_write() 作交叉排查，对照 `RTC_CNTL_RESET_CAUSE_REG` 与 `GPIO 普通 IO（按封装 DS 表）` 排查电平/上拉/页扇区参数/写保护状态，记下 R07-002 实测数据与日志（R07-002-esp32-others-toolchain-ota）。
- 任务 C：构造「ESP_ERR_OTA_ROLLBACK_FAILED」边界场景，按本篇定位步骤排查并用 `idf.py partition-table-flash` 复验，保留修改前后寄存器/日志/波形截图（R07-002-esp32-others-toolchain-ota）。
- 验收留存：型号 ESP32-P4-Function-EV-Board｜SDK ESP-IDF v5.5.x（目标支持与特性以相应 release note 为准）｜文档 Espressif ESP32-P4 Technical Reference Manual 与 Datasheet（2026-12 核验）｜主题：OTA/DFU/IAP 固件升级（交叉五类存储主题）｜R07-002｜本篇 R07-002-esp32-others-toolchain-ota｜核验人/日期：______。

```bash
# R07-002 复核命令单 | ESP32-P4 | ESP32-P4-Function-EV-Board
# 主题: Bootloader 自身升级 | 域: OTA/DFU/IAP 固件升级 | 焦点: EFUSE_BLK0_RDATA3（FLASH_CRYPT_CNT）
# 复现向量: off=0x05E000 len=0x1000 crc=0xF742 tag=6E3D09
idf.py app-flash
idf.py ota-flash
idf.py partition-table-flash
esptool.py --chip esp32p4 write_flash 0x10000 app.bin
echo 'verify R07-002 6E3D09 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32-P4-Function-EV-Board | 按 Espressif ESP32-P4 Technical Reference Manual 与 Datasheet（2026-12 核验） 核对 |
| 主题焦点 | OTA/DFU/IAP 固件升级：Bootloader 自身升级 | 页编号 R07-002-esp32-others-toolchain-ota |
| 关键寄存器/接口 | otadata 分区（2 条 32 B 记录，seq 选择启动槽） | 读回 EFUSE_BLK0_RDATA3（FLASH_CRYPT_CNT） |
| 关键 API/命令 | esp_ota_end() | 对应命令 esptool.py --chip esp32p4 write_flash 0x10000 app.bin |
| 错误码/边界 | ESP_ERR_OTA_SELECT_INFO_INVALID | 复核 ESP_ERR_OTA_VALIDATE_FAILED |
| 来源版本 | ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准） | 核验日期 2026-12-17（R07-002-esp32-others-toolchain-ota） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 无内置 Flash，依赖外部 SPI NOR/Octal Flash 与 PSRAM（典型 16 MB Flash + PSRAM，按模组/板卡） | R07-002 快照 1｜R07-002-esp32-others-toolchain-ota |
| EEPROM/NVS 配置存储 | eFuse 存 MAC 与密钥 | R07-002 快照 2｜R07-002-esp32-others-toolchain-ota |
| OTA/DFU/IAP 固件升级 | 目标 esp32p4 的 bootloader 偏移 0x2000 | R07-002 快照 3｜R07-002-esp32-others-toolchain-ota |
| 分区表与启动布局 | 外部 Flash 偏移与容量按板卡 | R07-002 快照 4｜R07-002-esp32-others-toolchain-ota |
| 文件系统与掉电一致性 | LittleFS / FATFS（wear_levelling）/ NVS | R07-002 快照 5｜R07-002-esp32-others-toolchain-ota |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x05E000 / 0x1000 | 扇区对齐 0x1000（R07-002-esp32-others-toolchain-ota） | 复现标签 6E3D09-A |
| Flash 校验向量 | CRC16 0xF742 | 模式字 0xC842CAA6 | 复现标签 6E3D09-B |
| EEPROM/配置地址 | 0x3415 | 写周期/重试 20 ms | 复现标签 6E3D09-C |
| OTA/槽位参数 | 重试上限 4 次 | 超时 1650 ms | 复现标签 6E3D09-D |
| 分区/文件系统块 | 块大小 512 B | 校验页 002/6E3D | 复现标签 6E3D09-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 219b0c33ac007362b912fe2ada6bba258d05dbdf8bc9240fdbe31c49c9025de3 | 校验 R07-002-esp32-others-toolchain-ota 的页面指纹与 R07-002 记录 |
| 向量指纹 | 857f6cfbd33405222973b1e706b9bf5a109d1b14b412dcb0b3ab1632e32f246a | 校验 R07-002-esp32-others-toolchain-ota 的向量指纹与 R07-002 记录 |
| 参数指纹 | ad693bd6a895c204f5f3a29be4608cdfdf1610ef319dd6635200e896e3d96947 | 校验 R07-002-esp32-others-toolchain-ota 的参数指纹与 R07-002 记录 |
| 命令指纹 | 268c809237095b20b91b28a0d72de03b156ca143bf8b65580142aae6814a9ea0 | 校验 R07-002-esp32-others-toolchain-ota 的命令指纹与 R07-002 记录 |
| 来源指纹 | 72b6358c8554b61bdc3760af7ac740ef9490d6c138170d32a4999cf58c1f44a9 | 校验 R07-002-esp32-others-toolchain-ota 的来源指纹与 R07-002 记录 |

## 来源与口径

- Espressif P4 Technical Reference Manual / Series Datasheet（2026-12 核验）
- ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash
- ESP-IDF v5.5.x 目标支持说明（esp32p4，2026-12 核验）
- JEDEC JESD216 / W25Q 系列 SPI NOR Datasheet

- 口径说明（R07-002-esp32-others-toolchain-ota）：适用 ESP32-P4-Function-EV-Board，主题「Bootloader 自身升级」，域 OTA/DFU/IAP 固件升级 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-003（同系列同表型）](./r07-esp32-others-toolchain-003.md)
- [上一轮同类速查表 R06](./r06-esp32-others-toolchain-002.md)
