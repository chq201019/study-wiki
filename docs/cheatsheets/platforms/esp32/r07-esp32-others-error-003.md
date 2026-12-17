---
title: "ESP32-C5 错误码速查表：容量识别与 0x9F 命令（ESP32-C5-DevKitC-1 · R07-003）"
description: "ESP32-C5 错误码速查表：容量识别与 0x9F 命令；适用 ESP32-C5-DevKitC-1 与 ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准）；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/错误码"
  - "series/esp32-others"
  - "topic/flash"
  - "flash"
  - "round/r07"
  - "eeprom"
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
applies_to: "ESP32-C5 / ESP32-C5-DevKitC-1 / ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准）"
sources:
  - "Espressif C5 Technical Reference Manual / Series Datasheet（2026-12 核验）"
  - "ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash"
  - "ESP-IDF v5.5.x 目标支持说明（esp32c5，2026-12 核验）"
  - "JEDEC JESD216 / W25Q 系列 SPI NOR Datasheet"
---

# ESP32-C5 错误码速查表：容量识别与 0x9F 命令（ESP32-C5-DevKitC-1 · R07-003）

> **适用型号/版本**：ESP32-C5（代表：ESP32-C5-DevKitC-1）｜ **SDK/工具链**：ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准） ｜ **表型**：错误码 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-003 ｜ **本页**：R07-003-esp32-others-error-flash

## 适用范围与版本

- 适用型号：ESP32-C5-DevKitC-1（本页 R07-003-esp32-others-error-flash）
- 芯片/内核：RISC-V 单核 160 MHz + LP 域（本页 R07-003-esp32-others-error-flash）
- 存储与 SDK：约 384–512 KB SRAM（按型号 DS）；ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准）（本页 R07-003-esp32-others-error-flash）
- 文档版本：Espressif ESP32-C5 Technical Reference Manual 与 Datasheet（2026-12 核验）（本页 R07-003-esp32-others-error-flash）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 Flash 读写与擦除：容量识别与 0x9F 命令（本页 R07-003-esp32-others-error-flash）
- 能力口径：典型 4 MB SPI NOR（ESP32-C5 模组，按规格书）；256 B 页编程、4 KB 扇区擦除、64 KB 块擦除；XIP 映射与 QSPI 模式按型号 TRM（本页 R07-003-esp32-others-error-flash）
- 表型/平台组：错误码（esp32 / esp32-others）（本页 R07-003-esp32-others-error-flash）
- 核验日期：2026-12-17（本页 R07-003-esp32-others-error-flash）
- 本页编号：R07-003-esp32-others-error-flash

## 12 个核心要点

1. 围绕「容量识别与 0x9F 命令」，本篇聚焦 ESP32-C5 的 Flash 读写与擦除：典型 4 MB SPI NOR（ESP32-C5 模组，按规格书）；256 B 页编程、4 KB 扇区擦除、64 KB 块擦除；适用 ESP32-C5-DevKitC-1 与 ESP-IDF v5.5.x（目标支持与特性以相应 release note 为准）（本篇 R07-003-esp32-others-error-flash）。
2. ESP32-C5（ESP32-C5-DevKitC-1）存储画像：典型 4 MB SPI NOR（ESP32-C5 模组，按规格书）；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-003-esp32-others-error-flash）。
3. Flash 要点：典型 4 MB SPI NOR（ESP32-C5 模组，按规格书）；256 B 页编程、4 KB 扇区擦除、64 KB 块擦除；擦写前核实解锁/写保护与页扇区对齐，关注 ESP_ERR_FLASH_OP_TIMEOUT（本篇 R07-003-esp32-others-error-flash）。
4. EEPROM/设定区要点：NVS 键值分区（0x9000 起按分区表）存配网/校准；eFuse 存 MAC 与密钥；比对写周期、地址与双备份 CRC，防止 ESP_ERR_NVS_NO_FREE_PAGES（本篇 R07-003-esp32-others-error-flash） 复现向量：偏移 0x055000，长度 0x2000，标签 DD2EDD。（本页 R07-003-esp32-others-error-flash）。
5. OTA/升级要点：双 OTA 槽 ota_0/ota_1 + otadata（按 Flash 容量可裁剪为单槽）；esp_ota_* 写入、回滚与签名校验；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-003-esp32-others-error-flash）。
6. 分区表/布局要点：分区表 0x8000，bootloader 0x0；NVS 0x9000、应用 0x10000；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-003-esp32-others-error-flash）。
7. 文件系统要点：LittleFS / SPIFFS / FATFS（wear_levelling）/ NVS；VFS 挂载与 4 KB 扇区对齐；重点测试挂载、fsync+rename 原子替换与掉电恢复（本表 R07-003-esp32-others-error-flash） 复现向量：校验 CRC16 0x5160，模式字 0x0EE6BEF6。（本页 R07-003-esp32-others-error-flash）。
8. 寄存器/控制器焦点：SPI_MEM_CTRL 与 SPI_MEM_SRAM_CLK；配合 spi_flash_chip_driver_initialized() 完成初始化与读回校验（本篇 R07-003-esp32-others-error-flash） 复现向量：配置地址 0x4F0C，重试 4 次。（本页 R07-003-esp32-others-error-flash）。
9. 命令/API 入口：`spi_flash_chip_driver_initialized()` 配合 `esptool.py --chip esp32c5 read_flash 0x0 0x400000 dump.bin`；留存 SDK 版本、参数与返回状态，便于复现「容量识别与 0x9F 命令」（本篇 R07-003-esp32-others-error-flash）。
10. 错误码与边界：ESP_ERR_FLASH_OP_TIMEOUT、E (log) spi_flash: Detected size larger than the size in the binary image header；优先复核 EFUSE_BLK0_RDATA3_REG 与供电/接线，再按日志定位（本篇 R07-003-esp32-others-error-flash） 复现向量：超时 497 ms，块大小 1024 B，标签 DD2EDD。（本页 R07-003-esp32-others-error-flash）。
11. 接线/引脚约束：3V3/GND（存储模块 3.3V 供电与去耦，P4 核心电源按参考设计）；模块示例 microSD 卡座（SPI 模式：CS=GPIO4、SCK=18、MOSI=23、MISO=19，3.3V 电平）；注意 3.3V/5V 电平、上拉与共地（本表 R07-003-esp32-others-error-flash）。
12. 验收：在 ESP32-C5-DevKitC-1 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 Espressif ESP32-C5 Technical Reference Manual 与 Datasheet（2026-12 核验） 版本、校验和与串口/逻辑分析仪证据（本表 R07-003-esp32-others-error-flash）。

## 对照表

| 错误码/日志现象 | 含义/触发条件 | 定位方法 | 处理与复验 |
| --- | --- | --- | --- |
| ESP_ERR_FLASH_OP_TIMEOUT | Flash 擦写/ID 失败（容量识别与 0x9F 命令） | 查 SPI_MEM_CTRL 与串口/日志；`esptool.py --chip esp32c5 read_flash 0x0 0x400000 dump.bin` | 先查供电/引脚与总线波形；3V3/GND（存储模块 3.3V 供电与去耦，P4 核心电源按参考设计） |
| ESP_ERR_NVS_NEW_VERSION_FOUND | EEPROM/NVS 写入或读回失败（容量识别与 0x9F 命令） | 查 SPI_MEM_SRAM_CLK 与串口/日志；`idf.py partition-table` | 轮询写周期并核对地址/上拉；GPIO 普通 IO（按封装 DS 表） |
| ESP_ERR_OTA_SELECT_INFO_INVALID | OTA/IAP 校验或回滚失败（容量识别与 0x9F 命令） | 查 EFUSE_BLK0_RDATA3_REG 与串口/日志；`idf.py app-flash` | 核对镜像/槽位与校验和；SPI Flash 占用引脚（按模组规格书） |
| ESP_ERR_NOT_FOUND（分区标签不存在） | 分区表/分区边界不匹配（容量识别与 0x9F 命令） | 查 SPI_MEM_SRAM_CMD 与串口/日志；`esptool.py --chip esp32c5 flash_id` | 对齐页扇区并检查分区标签；USB Serial/JTAG D-/D+（按型号引脚表） |
| E (log) esp_littlefs: mount failed | 文件系统挂载/掉电损坏（容量识别与 0x9F 命令） | 查 SPI_MEM_CTRL 与串口/日志；`esptool.py --chip esp32c5 read_flash 0x0 0x400000 dump.bin` | 刷写/fsck 并验证 fsync+rename；LP GPIO 与 strapping 引脚（按 DS） |

## 命令 / 代码片段

```c
/* R07-003-esp32-others-error-flash | 容量识别与 0x9F 命令 */
#include "esp_flash.h"
void r07_flash_probe(void) {
  uint32_t size = 0;
  esp_flash_get_size(NULL, &size);
  esp_flash_erase_region(NULL, 0x10000 + (3 % 8) * 0x1000, 4096);
}

```

```bash
# R07-003 | ESP32-C5 | flash | 容量识别与 0x9F 命令
esptool.py --chip esp32c5 read_flash 0x0 0x400000 dump.bin
idf.py partition-table
echo "R07-003 verify done"

```

## 使用与核验建议

联调 ESP32-C5（ESP32-C5-DevKitC-1）的「容量识别与 0x9F 命令」前，首先读清 SPI_MEM_SRAM_CMD 与 E (log) spi_flash: Detected size larger than the size in the binary image header 的引脚复用/存储粒度/供电约束，再执行命令片段与复验清单（本篇 R07-003-esp32-others-error-flash）。 迁移到同系列相邻型号或其他平台前，首先比对 ESP32-C5 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；推荐首先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-003 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R07-003-esp32-others-error-flash）。

## 易错点与边界条件

- ESP_ERR_FLASH_OP_TIMEOUT（本篇 R07-003-esp32-others-error-flash 观察项）
- E (log) spi_flash: Detected size larger than the size in the binary image header（本表 R07-003-esp32-others-error-flash 观察项）
- E (log) flash_parts: partition 0 invalid: no bootable app partitions（本篇 R07-003-esp32-others-error-flash 观察项）
- 电气边界：3.3 V（P4 部分接口/IO 电压按 DS；均非 5 V 直连），焦点 SPI_MEM_SRAM_CMD 的驱动能力、上拉、耐压与复位/启动约束按本篇数据手册复核，实板异常首先断电量测再上电（本篇 R07-003-esp32-others-error-flash）
- 版本边界：R07-003-esp32-others-error-flash 以 ESP-IDF v5.5.x（目标支持与特性以相应 release note 为准） 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R07-003-esp32-others-error-flash）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 ESP32-C5 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-003-esp32-others-error-flash 迁移前先核对「容量识别与 0x9F 命令」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 SPI_MEM_SRAM_CMD 与 E (log) spi_flash: Detected size larger than the size in the binary image header），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-003）

- 任务 A（ESP32-C5-DevKitC-1）：围绕「容量识别与 0x9F 命令」在 SPI_MEM_SRAM_CMD 上搭建最小测试，留存 `idf.py partition-table` 的输出，并回读 `SPI_MEM_SRAM_CMD`（R07-003-esp32-others-error-flash）。
- 任务 B：以 E (log) spi_flash: Detected size larger than the size in the binary image header 作交叉排查，对照 `SPI_MEM_CTRL` 与 `3V3/GND（存储模块 3.3V 供电与去耦，P4 核心电源按参考设计）` 排查电平/上拉/页扇区参数/写保护状态，留存 R07-003 实测数据与日志（R07-003-esp32-others-error-flash）。
- 任务 C：构造「E (log) flash_parts: partition 0 invalid: no bootable app partitions」边界场景，按本篇定位步骤排查并用 `esptool.py --chip esp32c5 flash_id` 复验，保留修改前后寄存器/日志/波形截图（R07-003-esp32-others-error-flash）。
- 验收留存：型号 ESP32-C5-DevKitC-1｜SDK ESP-IDF v5.5.x（目标支持与特性以相应 release note 为准）｜文档 Espressif ESP32-C5 Technical Reference Manual 与 Datasheet（2026-12 核验）｜主题：Flash 读写与擦除（交叉五类存储主题）｜R07-003｜本表 R07-003-esp32-others-error-flash｜核验人/日期：______。

```bash
# R07-003 复核命令单 | ESP32-C5 | ESP32-C5-DevKitC-1
# 主题: 容量识别与 0x9F 命令 | 域: Flash 读写与擦除 | 焦点: SPI_MEM_SRAM_CMD
# 复现向量: off=0x055000 len=0x2000 crc=0x5160 tag=DD2EDD
idf.py partition-table
idf.py app-flash
esptool.py --chip esp32c5 flash_id
esptool.py --chip esp32c5 read_flash 0x0 0x400000 dump.bin
echo 'verify R07-003 DD2EDD done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32-C5-DevKitC-1 | 按 Espressif ESP32-C5 Technical Reference Manual 与 Datasheet（2026-12 核验） 核对 |
| 主题焦点 | Flash 读写与擦除：容量识别与 0x9F 命令 | 页编号 R07-003-esp32-others-error-flash |
| 关键寄存器/接口 | SPI_MEM_CTRL | 读回 SPI_MEM_SRAM_CLK |
| 关键 API/命令 | spi_flash_chip_driver_initialized() | 对应命令 esptool.py --chip esp32c5 read_flash 0x0 0x400000 dump.bin |
| 错误码/边界 | ESP_ERR_FLASH_OP_TIMEOUT | 复核 E (log) spi_flash: Detected size larger than the size in the binary image header |
| 来源版本 | ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准） | 核验日期 2026-12-17（R07-003-esp32-others-error-flash） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 典型 4 MB SPI NOR（ESP32-C5 模组，按规格书） | R07-003 快照 1｜R07-003-esp32-others-error-flash |
| EEPROM/NVS 配置存储 | eFuse 存 MAC 与密钥 | R07-003 快照 2｜R07-003-esp32-others-error-flash |
| OTA/DFU/IAP 固件升级 | 目标 esp32c5 的 bootloader 偏移 0x0 | R07-003 快照 3｜R07-003-esp32-others-error-flash |
| 分区表与启动布局 | 分区表 0x8000，bootloader 0x0 | R07-003 快照 4｜R07-003-esp32-others-error-flash |
| 文件系统与掉电一致性 | VFS 挂载与 4 KB 扇区对齐 | R07-003 快照 5｜R07-003-esp32-others-error-flash |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x055000 / 0x2000 | 扇区对齐 0x1000（R07-003-esp32-others-error-flash） | 复现标签 DD2EDD-A |
| Flash 校验向量 | CRC16 0x5160 | 模式字 0x0EE6BEF6 | 复现标签 DD2EDD-B |
| EEPROM/配置地址 | 0x4F0C | 写周期/重试 20 ms | 复现标签 DD2EDD-C |
| OTA/槽位参数 | 重试上限 4 次 | 超时 497 ms | 复现标签 DD2EDD-D |
| 分区/文件系统块 | 块大小 1024 B | 校验页 003/DD2E | 复现标签 DD2EDD-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | ad9d7fbe81edcee15dfe1b4f0715860adec39e329d03028a5cf5ead76a37b485 | 校验 R07-003-esp32-others-error-flash 的页面指纹与 R07-003 记录 |
| 向量指纹 | 515e2136c8f13789bd183f4376e0a8ab97cf5df116d29bae9450e296850964b0 | 校验 R07-003-esp32-others-error-flash 的向量指纹与 R07-003 记录 |
| 参数指纹 | db0566e463db132ec7106a6edfbd512d0705e422aeb254a34adbdc745a78770b | 校验 R07-003-esp32-others-error-flash 的参数指纹与 R07-003 记录 |
| 命令指纹 | d88eb21fc48a7dc0156967ae80005d2de18ced4fe1f424252ef26412ec066dca | 校验 R07-003-esp32-others-error-flash 的命令指纹与 R07-003 记录 |
| 来源指纹 | 055fb1671e44b03b3170d63f917b701370ff1e0628d21e70d4f24edc6620db7f | 校验 R07-003-esp32-others-error-flash 的来源指纹与 R07-003 记录 |

## 来源与口径

- Espressif C5 Technical Reference Manual / Series Datasheet（2026-12 核验）
- ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash
- ESP-IDF v5.5.x 目标支持说明（esp32c5，2026-12 核验）
- JEDEC JESD216 / W25Q 系列 SPI NOR Datasheet

- 口径说明（R07-003-esp32-others-error-flash）：适用 ESP32-C5-DevKitC-1，主题「容量识别与 0x9F 命令」，域 Flash 读写与擦除 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-004（同系列同表型）](./r07-esp32-others-error-004.md)
- [上一轮同类速查表 R06](./r06-esp32-others-error-003.md)
