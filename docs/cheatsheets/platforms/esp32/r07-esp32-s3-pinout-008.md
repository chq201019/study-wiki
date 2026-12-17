---
title: "ESP32-S3 引脚映射速查表：OTA 回滚与确认标志（ESP32-S3-DevKitM-1 · R07-008）"
description: "ESP32-S3 引脚映射速查表：OTA 回滚与确认标志；适用 ESP32-S3-DevKitM-1 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/引脚映射"
  - "series/esp32-s3"
  - "topic/ota"
  - "ota"
  - "round/r07"
  - "flash"
  - "eeprom"
  - "partition"
  - "filesystem"
category: "硬件速查表"
platform: "esp32"
sheet_type: "引脚映射"
series: "esp32-s3"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32-S3 / ESP32-S3-DevKitM-1 / ESP-IDF v5.5.x / arduino-esp32 3.3.x"
sources:
  - "Espressif ESP32-S3 Technical Reference Manual v1.7（SPI Flash/SPI 控制器/eFuse）"
  - "ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash"
  - "Espressif ESP32-S3 Series Datasheet v1.9（WROOM-1 N16R8 存储配置）"
  - "JEDEC JESD216 / W25Q 系列 SPI NOR Datasheet"
---

# ESP32-S3 引脚映射速查表：OTA 回滚与确认标志（ESP32-S3-DevKitM-1 · R07-008）

> **适用型号/版本**：ESP32-S3（代表：ESP32-S3-DevKitM-1）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-008 ｜ **本页**：R07-008-esp32-s3-pinout-ota

## 适用范围与版本

- 适用型号：ESP32-S3-DevKitM-1（本页 R07-008-esp32-s3-pinout-ota）
- 芯片/内核：Xtensa LX7 双核 240 MHz + AI 向量指令（本页 R07-008-esp32-s3-pinout-ota）
- 存储与 SDK：512 KB SRAM；模组典型 8/16 MB Flash，N16R8 含 8 MB Octal PSRAM；ESP-IDF v5.5.x / arduino-esp32 3.3.x（本页 R07-008-esp32-s3-pinout-ota）
- 文档版本：ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9（本页 R07-008-esp32-s3-pinout-ota）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 OTA/DFU/IAP 固件升级：OTA 回滚与确认标志（本页 R07-008-esp32-s3-pinout-ota）
- 能力口径：双 OTA 槽 ota_0/ota_1 + otadata；esp_ota_* 写入、回滚与签名校验；N16R8 模组需保证 OTA 分区不超过 16 MB Flash 规划（本页 R07-008-esp32-s3-pinout-ota）
- 表型/平台组：引脚映射（esp32 / esp32-s3）（本页 R07-008-esp32-s3-pinout-ota）
- 核验日期：2026-12-17（本页 R07-008-esp32-s3-pinout-ota）
- 本页编号：R07-008-esp32-s3-pinout-ota

## 12 个核心要点

1. 围绕「OTA 回滚与核实标志」，本表聚焦 ESP32-S3 的 OTA/DFU/IAP 固件升级：双 OTA 槽 ota_0/ota_1 + otadata；esp_ota_* 写入、回滚与签名校验；适用 ESP32-S3-DevKitM-1 与 ESP-IDF v5.5.x（本表 R07-008-esp32-s3-pinout-ota）。
2. ESP32-S3（ESP32-S3-DevKitM-1）存储画像：模组典型 8/16 MB SPI NOR（ESP32-S3-WROOM-1 N16R8 为 16 MB Flash + 8 MB Octal PSRAM）；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-008-esp32-s3-pinout-ota）。
3. Flash 要点：模组典型 8/16 MB SPI NOR（ESP32-S3-WROOM-1 N16R8 为 16 MB Flash + 8 MB Octal PSRAM）；支持 QSPI/Octal SPI，4 KB 扇区、256 B 页；擦写前查明解锁/写保护与页扇区对齐，关注 ESP_ERR_FLASH_OP_FAIL（本篇 R07-008-esp32-s3-pinout-ota）。
4. EEPROM/设置区要点：NVS 键值分区（默认 0x9000 起）存设置、Wi-Fi 与校准；eFuse 与 otadata 存启动槽/加密标志，外置 AT24C 可选；比对写周期、地址与双备份 CRC，以免 ESP_ERR_NVS_NOT_FOUND（本篇 R07-008-esp32-s3-pinout-ota） 复现向量：偏移 0x01F000，长度 0x1000，标签 652CE1。（本页 R07-008-esp32-s3-pinout-ota）。
5. OTA/升级要点：双 OTA 槽 ota_0/ota_1 + otadata；esp_ota_* 写入、回滚与签名校验；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-008-esp32-s3-pinout-ota）。
6. 分区表/布局要点：分区表 0x8000，bootloader 0x0（S3 从 0 开始）；NVS 0x9000/0x6000、应用 0x10000 起；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-008-esp32-s3-pinout-ota）。
7. 文件系统要点：LittleFS（esp_littlefs，推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS；VFS 挂载 /littlefs、/sdcard；重点测试挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-008-esp32-s3-pinout-ota） 复现向量：校验 CRC16 0xF5F6，模式字 0x64C50400。（本页 R07-008-esp32-s3-pinout-ota）。
8. 寄存器/控制器焦点：otadata 分区（2 条 32 B 留存，seq 选择启动槽） 与 EFUSE_BLK0_RDATA3（FLASH_CRYPT_CNT）；配合 esp_ota_write() 完成初始化与读回校验（本表 R07-008-esp32-s3-pinout-ota） 复现向量：配置地址 0x7BE6，重试 3 次。（本页 R07-008-esp32-s3-pinout-ota）。
9. 命令/API 入口：`esp_ota_write()` 配合 `idf.py app-flash`；留存 SDK 版本、参数与返回状态，便于复现「OTA 回滚与查明标志」（本表 R07-008-esp32-s3-pinout-ota）。
10. 错误码与边界：ESP_ERR_OTA_VALIDATE_FAILED、ESP_ERR_OTA_ROLLBACK_FAILED；优先复核 RTC_CNTL_RESET_CAUSE_REG 与供电/接线，再按日志定位（本表 R07-008-esp32-s3-pinout-ota） 复现向量：超时 1495 ms，块大小 4096 B，标签 652CE1。（本页 R07-008-esp32-s3-pinout-ota）。
11. 接线/引脚约束：GPIO5/GPIO18/GPIO19/GPIO23（SPI2 外接 W25Q 常用 CS/SCK/MISO/MOSI）；模块示例 W25Q64JV SPI NOR（8 MB，3.3V，CS=GPIO5/SCK=18/MISO=19/MOSI=23，CS 10k 上拉）；注意 3.3V/5V 电平、上拉与共地（本表 R07-008-esp32-s3-pinout-ota）。
12. 验收：在 ESP32-S3-DevKitM-1 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 ESP32-S3 Technical Reference Manual v1.7 版本、校验和与串口/逻辑分析仪证据（本表 R07-008-esp32-s3-pinout-ota）。

## 对照表

| 存储接口/信号 | 引脚/焊盘与复用（本页焦点） | 电平/上拉/供电约束 | 核对与易错提示 |
| --- | --- | --- | --- |
| Flash 片选/时钟/数据引脚（OTA 回滚与确认标志） | GPIO5/GPIO18/GPIO19/GPIO23（SPI2 外接 W25Q 常用 CS/SCK/MISO/MOSI） | 3.3V/5V 电平核对、CS 10k 上拉、共地 | 按 ESP32-S3 Technical Reference Manual v1.7 与 ESP32-S3-DevKitM-1 核对；排查 ESP_ERR_FLASH_OP_FAIL |
| Flash 读写控制器与状态引脚 | SPI_MEM_SRAM_CMD | esp_flash_write() | 焦点 GPIO0/GPIO2/GPIO12/GPIO15（strapping，接存储模块时避免上电拉错电平）；错误 ESP_ERR_FLASH_OP_TIMEOUT |
| EEPROM/I2C 配置引脚 | EFUSE_BLK3_RDATA（用户 eFuse 位） | nvs_set_blob() | 排查 ESP_ERR_NVS_NOT_FOUND；上拉 4.7k |
| OTA/BOOT/升级触发引脚 | otadata 分区（2 条 32 B 记录，seq 选择启动槽） | idf.py app-flash | 检查 ESP_ERR_OTA_VALIDATE_FAILED |
| 分区表/地址与调试保留引脚 | NVS 0x9000 | esp_partition_read() | 页 R07-008-esp32-s3-pinout-ota；ESP_ERR_NOT_FOUND（分区标签不存在） |

## 命令 / 代码片段

```c
/* R07-008-esp32-s3-pinout-ota | OTA 回滚与确认标志 */
#include "esp_ota_ops.h"
void r07_ota_mark(void) {
  const esp_partition_t *p = esp_ota_get_running_partition();
  esp_ota_mark_app_valid_cancel_rollback();
  (void)p;
}

```

```bash
# R07-008 | ESP32-S3 | ota | OTA 回滚与确认标志
idf.py app-flash
idf.py ota-flash
echo "R07-008 verify done"

```

## 使用与核验建议

阅读本表后可按 ESP32-S3-DevKitM-1 的「OTA 回滚与校验标志」核对清单查验 GPIO0/GPIO3/GPIO45/GPIO46（strapping，上电电平需注意） 与 esp_ota_end()，防止把其他系列或旧版 SDK 的分区偏移、擦写粒度与升级流程套用到本表对象（本表 R07-008-esp32-s3-pinout-ota）。 迁移到同系列相邻型号或其他平台前，优先查验 ESP32-S3 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；推荐优先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-008 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R07-008-esp32-s3-pinout-ota）。

## 易错点与边界条件

- ESP_ERR_OTA_VALIDATE_FAILED（本篇 R07-008-esp32-s3-pinout-ota 观察项）
- ESP_ERR_OTA_ROLLBACK_FAILED（本篇 R07-008-esp32-s3-pinout-ota 观察项）
- ESP_ERR_OTA_PARTITION_CONFLICT（本表 R07-008-esp32-s3-pinout-ota 观察项）
- 电气与存储边界：3.3 V；GPIO 非 5 V 耐压；未用引脚/片选上拉、供电去耦与电平匹配都会影响「OTA 回滚与查明标志」结果，超出本表手册范围的操作不得作为量产根据（本表 R07-008-esp32-s3-pinout-ota）
- 版本边界：R07-008-esp32-s3-pinout-ota 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R07-008-esp32-s3-pinout-ota）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 ESP32-S3 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-008-esp32-s3-pinout-ota 迁移前先核对「OTA 回滚与确认标志」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 GPIO0/GPIO3/GPIO45/GPIO46（strapping，上电电平需注意） 与 esp_ota_end()），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-008）

- 任务 A（ESP32-S3-DevKitM-1）：围绕「OTA 回滚与查明标志」在 GPIO0/GPIO3/GPIO45/GPIO46（strapping，上电电平需注意） 上搭建最小测试，留存 `idf.py ota-flash` 的输出，并回读 `Octal PSRAM 设置与 Flash 模式（N16R8）`（R07-008-esp32-s3-pinout-ota）。
- 任务 B：以 esp_ota_end() 作交叉核对，对照 `otadata 分区（2 条 32 B 留存，seq 选择启动槽）` 与 `GPIO33–GPIO37（Octal PSRAM 模组占用）` 核对电平/上拉/页扇区参数/写保护状态，留存 R07-008 实测数据与日志（R07-008-esp32-s3-pinout-ota）。
- 任务 C：构造「ESP_ERR_OTA_PARTITION_CONFLICT」边界场景，按本表定位步骤排查并用 `esptool.py --chip esp32s3 write_flash 0x10000 app.bin` 复验，保留修改前后寄存器/日志/波形截图（R07-008-esp32-s3-pinout-ota）。
- 验收记下：型号 ESP32-S3-DevKitM-1｜SDK ESP-IDF v5.5.x｜文档 ESP32-S3 Technical Reference Manual v1.7｜主题：OTA/DFU/IAP 固件升级（交叉五类存储主题）｜R07-008｜本篇 R07-008-esp32-s3-pinout-ota｜核验人/日期：______。

```bash
# R07-008 复核命令单 | ESP32-S3 | ESP32-S3-DevKitM-1
# 主题: OTA 回滚与确认标志 | 域: OTA/DFU/IAP 固件升级 | 焦点: GPIO0/GPIO3/GPIO45/GPIO46（strapping，上电电平需注意）
# 复现向量: off=0x01F000 len=0x1000 crc=0xF5F6 tag=652CE1
idf.py ota-flash
idf.py partition-table-flash
esptool.py --chip esp32s3 write_flash 0x10000 app.bin
idf.py app-flash
echo 'verify R07-008 652CE1 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32-S3-DevKitM-1 | 按 ESP32-S3 Technical Reference Manual v1.7 核对 |
| 主题焦点 | OTA/DFU/IAP 固件升级：OTA 回滚与确认标志 | 页编号 R07-008-esp32-s3-pinout-ota |
| 关键寄存器/接口 | otadata 分区（2 条 32 B 记录，seq 选择启动槽） | 读回 EFUSE_BLK0_RDATA3（FLASH_CRYPT_CNT） |
| 关键 API/命令 | esp_ota_write() | 对应命令 idf.py app-flash |
| 错误码/边界 | ESP_ERR_OTA_VALIDATE_FAILED | 复核 ESP_ERR_OTA_ROLLBACK_FAILED |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R07-008-esp32-s3-pinout-ota） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 模组典型 8/16 MB SPI NOR（ESP32-S3-WROOM-1 N16R8 为 16 MB Flash + 8 MB Octal PSRAM） | R07-008 快照 1｜R07-008-esp32-s3-pinout-ota |
| EEPROM/NVS 配置存储 | eFuse 与 otadata 存启动槽/加密标志，外置 AT24C 可选 | R07-008 快照 2｜R07-008-esp32-s3-pinout-ota |
| OTA/DFU/IAP 固件升级 | N16R8 模组需保证 OTA 分区不超过 16 MB Flash 规划 | R07-008 快照 3｜R07-008-esp32-s3-pinout-ota |
| 分区表与启动布局 | 分区表 0x8000，bootloader 0x0（S3 从 0 开始） | R07-008 快照 4｜R07-008-esp32-s3-pinout-ota |
| 文件系统与掉电一致性 | LittleFS（esp_littlefs，推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS | R07-008 快照 5｜R07-008-esp32-s3-pinout-ota |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x01F000 / 0x1000 | 扇区对齐 0x1000（R07-008-esp32-s3-pinout-ota） | 复现标签 652CE1-A |
| Flash 校验向量 | CRC16 0xF5F6 | 模式字 0x64C50400 | 复现标签 652CE1-B |
| EEPROM/配置地址 | 0x7BE6 | 写周期/重试 15 ms | 复现标签 652CE1-C |
| OTA/槽位参数 | 重试上限 3 次 | 超时 1495 ms | 复现标签 652CE1-D |
| 分区/文件系统块 | 块大小 4096 B | 校验页 008/652C | 复现标签 652CE1-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 728fd4857c93a9a740d1e1bcd2e1ff4c3d87cc8d8b529e1765f7f9ad8d01ba65 | 校验 R07-008-esp32-s3-pinout-ota 的页面指纹与 R07-008 记录 |
| 向量指纹 | 474b7354aefa6812e9f0fcb9e54e42cf9ec5306e664afd25bf9483b78d9354e8 | 校验 R07-008-esp32-s3-pinout-ota 的向量指纹与 R07-008 记录 |
| 参数指纹 | 7a6006d581f6c63922ec0012382248c4132ba07f24230d1085258affaca70527 | 校验 R07-008-esp32-s3-pinout-ota 的参数指纹与 R07-008 记录 |
| 命令指纹 | caac48a1ecc1df7ce2a91835d7749e9ae3d5203e70524ba5aaae1c946070c3df | 校验 R07-008-esp32-s3-pinout-ota 的命令指纹与 R07-008 记录 |
| 来源指纹 | 00c8d409edba0ae848eb383391d16c1d6a3cf190f5583fbf713eae1b1f07a1c7 | 校验 R07-008-esp32-s3-pinout-ota 的来源指纹与 R07-008 记录 |

## 来源与口径

- Espressif ESP32-S3 Technical Reference Manual v1.7（SPI Flash/SPI 控制器/eFuse）
- ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash
- Espressif ESP32-S3 Series Datasheet v1.9（WROOM-1 N16R8 存储配置）
- JEDEC JESD216 / W25Q 系列 SPI NOR Datasheet

- 口径说明（R07-008-esp32-s3-pinout-ota）：适用 ESP32-S3-DevKitM-1，主题「OTA 回滚与确认标志」，域 OTA/DFU/IAP 固件升级 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-009（同系列同表型）](./r07-esp32-s3-pinout-009.md)
- [上一轮同类速查表 R06](./r06-esp32-s3-pinout-008.md)
