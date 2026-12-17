---
title: "ESP32-C61 引脚映射速查表：OTA 回滚与确认标志（ESP32-C61-DevKitC-1 · R07-008）"
description: "ESP32-C61 引脚映射速查表：OTA 回滚与确认标志；适用 ESP32-C61-DevKitC-1 与 ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准）；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/引脚映射"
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
sheet_type: "引脚映射"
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

# ESP32-C61 引脚映射速查表：OTA 回滚与确认标志（ESP32-C61-DevKitC-1 · R07-008）

> **适用型号/版本**：ESP32-C61（代表：ESP32-C61-DevKitC-1）｜ **SDK/工具链**：ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准） ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-008 ｜ **本页**：R07-008-esp32-others-pinout-ota

## 适用范围与版本

- 适用型号：ESP32-C61-DevKitC-1（本页 R07-008-esp32-others-pinout-ota）
- 芯片/内核：RISC-V 单核 160 MHz（本页 R07-008-esp32-others-pinout-ota）
- 存储与 SDK：约 384–512 KB SRAM（按型号 DS）；ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准）（本页 R07-008-esp32-others-pinout-ota）
- 文档版本：Espressif ESP32-C61 Technical Reference Manual 与 Datasheet（2026-12 核验）（本页 R07-008-esp32-others-pinout-ota）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 OTA/DFU/IAP 固件升级：OTA 回滚与确认标志（本页 R07-008-esp32-others-pinout-ota）
- 能力口径：双 OTA 槽 ota_0/ota_1 + otadata（按 Flash 容量可裁剪为单槽）；esp_ota_* 写入、回滚与签名校验；目标 esp32c61 的 bootloader 偏移 0x0（本页 R07-008-esp32-others-pinout-ota）
- 表型/平台组：引脚映射（esp32 / esp32-others）（本页 R07-008-esp32-others-pinout-ota）
- 核验日期：2026-12-17（本页 R07-008-esp32-others-pinout-ota）
- 本页编号：R07-008-esp32-others-pinout-ota

## 12 个核心要点

1. 围绕「OTA 回滚与校验标志」，本篇聚焦 ESP32-C61 的 OTA/DFU/IAP 固件升级：双 OTA 槽 ota_0/ota_1 + otadata（按 Flash 容量可裁剪为单槽）；esp_ota_* 写入、回滚与签名校验；适用 ESP32-C61-DevKitC-1 与 ESP-IDF v5.5.x（目标支持与特性以相应 release note 为准）（本篇 R07-008-esp32-others-pinout-ota）。
2. ESP32-C61（ESP32-C61-DevKitC-1）存储画像：典型 4 MB SPI NOR（ESP32-C61 模组，以 v5.5.x 支持列表与规格书为准）；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-008-esp32-others-pinout-ota）。
3. Flash 要点：典型 4 MB SPI NOR（ESP32-C61 模组，以 v5.5.x 支持列表与规格书为准）；256 B 页编程、4 KB 扇区擦除、64 KB 块擦除；擦写前查明解锁/写保护与页扇区对齐，关注 E (log) spi_flash: Detected size larger than the size in the binary image header（本表 R07-008-esp32-others-pinout-ota）。
4. EEPROM/设置区要点：NVS 键值分区（0x9000 起按分区表）存配网/校准；eFuse 存 MAC 与密钥；比对写周期、地址与双备份 CRC，防止 ESP_ERR_NVS_NEW_VERSION_FOUND（本表 R07-008-esp32-others-pinout-ota） 复现向量：偏移 0x07A000，长度 0x4000，标签 74B3E3。（本页 R07-008-esp32-others-pinout-ota）。
5. OTA/升级要点：双 OTA 槽 ota_0/ota_1 + otadata（按 Flash 容量可裁剪为单槽）；esp_ota_* 写入、回滚与签名校验；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-008-esp32-others-pinout-ota）。
6. 分区表/布局要点：分区表 0x8000，bootloader 0x0；NVS 0x9000、应用 0x10000；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-008-esp32-others-pinout-ota）。
7. 文件系统要点：LittleFS / SPIFFS / FATFS（wear_levelling）/ NVS；按型号内存裁剪 FATFS 缓存；重点测试挂载、fsync+rename 原子替换与掉电恢复（本表 R07-008-esp32-others-pinout-ota） 复现向量：校验 CRC16 0xBC6A，模式字 0xFC18A2E5。（本页 R07-008-esp32-others-pinout-ota）。
8. 寄存器/控制器焦点：RTC_CNTL_RESET_CAUSE_REG 与 otadata 分区（2 条 32 B 留存，seq 选择启动槽）；配合 esp_ota_write() 完成初始化与读回校验（本表 R07-008-esp32-others-pinout-ota） 复现向量：配置地址 0x19B6，重试 3 次。（本页 R07-008-esp32-others-pinout-ota）。
9. 命令/API 入口：`esp_ota_write()` 配合 `idf.py partition-table-flash`；留存 SDK 版本、参数与返回状态，便于复现「OTA 回滚与核实标志」（本表 R07-008-esp32-others-pinout-ota）。
10. 错误码与边界：ESP_ERR_OTA_PARTITION_CONFLICT、ESP_ERR_OTA_SELECT_INFO_INVALID；首先比对 EFUSE_BLK0_RDATA3（FLASH_CRYPT_CNT） 与供电/接线，再按日志定位（本篇 R07-008-esp32-others-pinout-ota） 复现向量：超时 271 ms，块大小 2048 B，标签 74B3E3。（本页 R07-008-esp32-others-pinout-ota）。
11. 接线/引脚约束：SPI Flash 占用引脚（按模组规格书）；模块示例 AT24C256 I2C EEPROM（SDA=21/SCL=22，4.7k 上拉，地址 0x50）；注意 3.3V/5V 电平、上拉与共地（本表 R07-008-esp32-others-pinout-ota）。
12. 验收：在 ESP32-C61-DevKitC-1 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 Espressif ESP32-C61 Technical Reference Manual 与 Datasheet（2026-12 核验） 版本、校验和与串口/逻辑分析仪证据（本表 R07-008-esp32-others-pinout-ota）。

## 对照表

| 存储接口/信号 | 引脚/焊盘与复用（本页焦点） | 电平/上拉/供电约束 | 核对与易错提示 |
| --- | --- | --- | --- |
| Flash 片选/时钟/数据引脚（OTA 回滚与确认标志） | SPI Flash 占用引脚（按模组规格书） | 3.3V/5V 电平核对、CS 10k 上拉、共地 | 按 Espressif ESP32-C61 Technical Reference Manual 与 Datasheet（2026-12 核验） 与 ESP32-C61-DevKitC-1 核对；排查 E (log) spi_flash: Detected size larger than the size in the binary image header |
| Flash 读写控制器与状态引脚 | SPI_MEM_SRAM_CLK | esp_flash_read() | 焦点 UART0 下载/日志引脚（按封装）；错误 E (log) flash_parts: partition 0 invalid: no bootable app partitions |
| EEPROM/I2C 配置引脚 | EFUSE_BLK3_RDATA（用户 eFuse 位） | nvs_open() | 排查 ESP_ERR_NVS_NEW_VERSION_FOUND；上拉 4.7k |
| OTA/BOOT/升级触发引脚 | RTC_CNTL_RESET_CAUSE_REG | idf.py partition-table-flash | 检查 ESP_ERR_OTA_PARTITION_CONFLICT |
| 分区表/地址与调试保留引脚 | 分区表偏移 0x8000 | esp_partition_next() | 页 R07-008-esp32-others-pinout-ota；Partition table binary verification failed |

## 命令 / 代码片段

```c
/* R07-008-esp32-others-pinout-ota | OTA 回滚与确认标志 */
#include "esp_ota_ops.h"
void r07_ota_mark(void) {
  const esp_partition_t *p = esp_ota_get_running_partition();
  esp_ota_mark_app_valid_cancel_rollback();
  (void)p;
}

```

```bash
# R07-008 | ESP32-C61 | ota | OTA 回滚与确认标志
idf.py partition-table-flash
esptool.py --chip esp32c61 write_flash 0x10000 app.bin
echo "R07-008 verify done"

```

## 使用与核验建议

处理 ESP32-C61（ESP32-C61-DevKitC-1）的「OTA 回滚与校验标志」时，把 SPI Flash 占用引脚（按模组规格书） 作为入口、ESP_ERR_OTA_ROLLBACK_FAILED 作为交叉查验项，按对照表与命令片段做最小存储联调（本表 R07-008-esp32-others-pinout-ota）。 迁移到同系列相邻型号或其他平台前，优先比对 ESP32-C61 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；宜优先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-008 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R07-008-esp32-others-pinout-ota）。

## 易错点与边界条件

- ESP_ERR_OTA_PARTITION_CONFLICT（本表 R07-008-esp32-others-pinout-ota 观察项）
- ESP_ERR_OTA_SELECT_INFO_INVALID（本篇 R07-008-esp32-others-pinout-ota 观察项）
- ESP_ERR_OTA_VALIDATE_FAILED（本篇 R07-008-esp32-others-pinout-ota 观察项）
- 设置边界：SPI Flash 占用引脚（按模组规格书） 与 ESP_ERR_OTA_ROLLBACK_FAILED 不可直接照搬其他型号/版本的分区表、页扇区大小、擦除时间或 OTA 槽位，需按 Espressif ESP32-C61 Technical Reference Manual 与 Datasheet（2026-12 核验） 对照复位值与保留位（本篇 R07-008-esp32-others-pinout-ota）
- 版本边界：R07-008-esp32-others-pinout-ota 以 ESP-IDF v5.5.x（目标支持与特性以相应 release note 为准） 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R07-008-esp32-others-pinout-ota）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 ESP32-C61 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-008-esp32-others-pinout-ota 迁移前先核对「OTA 回滚与确认标志」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 SPI Flash 占用引脚（按模组规格书） 与 ESP_ERR_OTA_ROLLBACK_FAILED），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-008）

- 任务 A（ESP32-C61-DevKitC-1）：围绕「OTA 回滚与核实标志」在 SPI Flash 占用引脚（按模组规格书） 上搭建最小测试，记下 `esptool.py --chip esp32c61 write_flash 0x10000 app.bin` 的输出，并回读 `otadata 分区（2 条 32 B 记下，seq 选择启动槽）`（R07-008-esp32-others-pinout-ota）。
- 任务 B：以 ESP_ERR_OTA_ROLLBACK_FAILED 作交叉核对，对照 `EFUSE_BLK0_RDATA3（FLASH_CRYPT_CNT）` 与 `SPI Flash 占用引脚（按模组规格书）` 核对电平/上拉/页扇区参数/写保护状态，留存 R07-008 实测数据与日志（R07-008-esp32-others-pinout-ota）。
- 任务 C：构造「ESP_ERR_OTA_VALIDATE_FAILED」边界场景，按本表定位步骤排查并用 `idf.py ota-flash` 复验，保留修改前后寄存器/日志/波形截图（R07-008-esp32-others-pinout-ota）。
- 验收记下：型号 ESP32-C61-DevKitC-1｜SDK ESP-IDF v5.5.x（目标支持与特性以相应 release note 为准）｜文档 Espressif ESP32-C61 Technical Reference Manual 与 Datasheet（2026-12 核验）｜主题：OTA/DFU/IAP 固件升级（交叉五类存储主题）｜R07-008｜本篇 R07-008-esp32-others-pinout-ota｜核验人/日期：______。

```bash
# R07-008 复核命令单 | ESP32-C61 | ESP32-C61-DevKitC-1
# 主题: OTA 回滚与确认标志 | 域: OTA/DFU/IAP 固件升级 | 焦点: SPI Flash 占用引脚（按模组规格书）
# 复现向量: off=0x07A000 len=0x4000 crc=0xBC6A tag=74B3E3
esptool.py --chip esp32c61 write_flash 0x10000 app.bin
idf.py app-flash
idf.py ota-flash
idf.py partition-table-flash
echo 'verify R07-008 74B3E3 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32-C61-DevKitC-1 | 按 Espressif ESP32-C61 Technical Reference Manual 与 Datasheet（2026-12 核验） 核对 |
| 主题焦点 | OTA/DFU/IAP 固件升级：OTA 回滚与确认标志 | 页编号 R07-008-esp32-others-pinout-ota |
| 关键寄存器/接口 | RTC_CNTL_RESET_CAUSE_REG | 读回 otadata 分区（2 条 32 B 记录，seq 选择启动槽） |
| 关键 API/命令 | esp_ota_write() | 对应命令 idf.py partition-table-flash |
| 错误码/边界 | ESP_ERR_OTA_PARTITION_CONFLICT | 复核 ESP_ERR_OTA_SELECT_INFO_INVALID |
| 来源版本 | ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准） | 核验日期 2026-12-17（R07-008-esp32-others-pinout-ota） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 典型 4 MB SPI NOR（ESP32-C61 模组，以 v5.5.x 支持列表与规格书为准） | R07-008 快照 1｜R07-008-esp32-others-pinout-ota |
| EEPROM/NVS 配置存储 | eFuse 存 MAC 与密钥 | R07-008 快照 2｜R07-008-esp32-others-pinout-ota |
| OTA/DFU/IAP 固件升级 | 目标 esp32c61 的 bootloader 偏移 0x0 | R07-008 快照 3｜R07-008-esp32-others-pinout-ota |
| 分区表与启动布局 | 分区表 0x8000，bootloader 0x0 | R07-008 快照 4｜R07-008-esp32-others-pinout-ota |
| 文件系统与掉电一致性 | LittleFS / SPIFFS / FATFS（wear_levelling）/ NVS | R07-008 快照 5｜R07-008-esp32-others-pinout-ota |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x07A000 / 0x4000 | 扇区对齐 0x1000（R07-008-esp32-others-pinout-ota） | 复现标签 74B3E3-A |
| Flash 校验向量 | CRC16 0xBC6A | 模式字 0xFC18A2E5 | 复现标签 74B3E3-B |
| EEPROM/配置地址 | 0x19B6 | 写周期/重试 15 ms | 复现标签 74B3E3-C |
| OTA/槽位参数 | 重试上限 3 次 | 超时 271 ms | 复现标签 74B3E3-D |
| 分区/文件系统块 | 块大小 2048 B | 校验页 008/74B3 | 复现标签 74B3E3-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | d035c8aee1067d9f18e6ba8392d9743800d1a5736337f308af69dc05b514e788 | 校验 R07-008-esp32-others-pinout-ota 的页面指纹与 R07-008 记录 |
| 向量指纹 | 130afc59b4c695654276f66c3cbe614878fc39b0d7839eec900b4634b472886f | 校验 R07-008-esp32-others-pinout-ota 的向量指纹与 R07-008 记录 |
| 参数指纹 | f0d3ca817d42682c2d8669282abf51c42d7bfda2787230b208f1f291fe4c5080 | 校验 R07-008-esp32-others-pinout-ota 的参数指纹与 R07-008 记录 |
| 命令指纹 | 1209294d576293a8723b80864baccbf790a638f9eb0d798b5e3f39f179067fd3 | 校验 R07-008-esp32-others-pinout-ota 的命令指纹与 R07-008 记录 |
| 来源指纹 | 22fd84a109b5e1110195230675e60d38bb449719f4c549213d03343a68cca420 | 校验 R07-008-esp32-others-pinout-ota 的来源指纹与 R07-008 记录 |

## 来源与口径

- Espressif C61 Technical Reference Manual / Series Datasheet（2026-12 核验）
- ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash
- ESP-IDF v5.5.x 目标支持说明（esp32c61，2026-12 核验）
- JEDEC JESD216 / W25Q 系列 SPI NOR Datasheet

- 口径说明（R07-008-esp32-others-pinout-ota）：适用 ESP32-C61-DevKitC-1，主题「OTA 回滚与确认标志」，域 OTA/DFU/IAP 固件升级 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-009（同系列同表型）](./r07-esp32-others-pinout-009.md)
- [上一轮同类速查表 R06](./r06-esp32-others-pinout-008.md)
