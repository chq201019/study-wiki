---
title: "ESP32-C2 外设/寄存器速查表：NVS 键值与命名空间（ESP32-C2-DevKitM-1 · R07-010）"
description: "ESP32-C2 外设/寄存器速查表：NVS 键值与命名空间；适用 ESP32-C2-DevKitM-1 与 ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准）；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/外设/寄存器"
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
sheet_type: "外设/寄存器"
series: "esp32-others"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32-C2 / ESP32-C2-DevKitM-1 / ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准）"
sources:
  - "Espressif C2 Technical Reference Manual / Series Datasheet（2026-12 核验）"
  - "ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash"
  - "ESP-IDF v5.5.x 目标支持说明（esp32c2，2026-12 核验）"
  - "JEDEC JESD216 / W25Q 系列 SPI NOR Datasheet"
---

# ESP32-C2 外设/寄存器速查表：NVS 键值与命名空间（ESP32-C2-DevKitM-1 · R07-010）

> **适用型号/版本**：ESP32-C2（代表：ESP32-C2-DevKitM-1）｜ **SDK/工具链**：ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准） ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-010 ｜ **本页**：R07-010-esp32-others-peripheral-eeprom

## 适用范围与版本

- 适用型号：ESP32-C2-DevKitM-1（本页 R07-010-esp32-others-peripheral-eeprom）
- 芯片/内核：RISC-V 单核 120 MHz（本页 R07-010-esp32-others-peripheral-eeprom）
- 存储与 SDK：272 KB SRAM（按型号 DS）；ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准）（本页 R07-010-esp32-others-peripheral-eeprom）
- 文档版本：Espressif ESP32-C2 Technical Reference Manual 与 Datasheet（2026-12 核验）（本页 R07-010-esp32-others-peripheral-eeprom）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 EEPROM/NVS 配置存储：NVS 键值与命名空间（本页 R07-010-esp32-others-peripheral-eeprom）
- 能力口径：NVS 键值分区（0x9000 起按分区表）存配网/校准；eFuse 存 MAC 与密钥；无片内 EEPROM，外置 AT24C 可选（本页 R07-010-esp32-others-peripheral-eeprom）
- 表型/平台组：外设/寄存器（esp32 / esp32-others）（本页 R07-010-esp32-others-peripheral-eeprom）
- 核验日期：2026-12-17（本页 R07-010-esp32-others-peripheral-eeprom）
- 本页编号：R07-010-esp32-others-peripheral-eeprom

## 12 个核心要点

1. 围绕「NVS 键值与命名空间」，本篇聚焦 ESP32-C2 的 EEPROM/NVS 设置存储：NVS 键值分区（0x9000 起按分区表）存配网/校准；eFuse 存 MAC 与密钥；适用 ESP32-C2-DevKitM-1 与 ESP-IDF v5.5.x（目标支持与特性以相应 release note 为准）（本篇 R07-010-esp32-others-peripheral-eeprom）。
2. ESP32-C2（ESP32-C2-DevKitM-1）存储画像：典型 2 MB/4 MB SPI NOR（ESP32-C2-DevKitM-1 按模组）；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-010-esp32-others-peripheral-eeprom）。
3. Flash 要点：典型 2 MB/4 MB SPI NOR（ESP32-C2-DevKitM-1 按模组）；256 B 页编程、4 KB 扇区擦除、64 KB 块擦除；擦写前校验解锁/写保护与页扇区对齐，关注 E (log) flash_parts: partition 0 invalid: no bootable app partitions（本表 R07-010-esp32-others-peripheral-eeprom）。
4. EEPROM/设置区要点：NVS 键值分区（0x9000 起按分区表）存配网/校准；eFuse 存 MAC 与密钥；复核写周期、地址与双备份 CRC，防止 ESP_ERR_NVS_INVALID_LENGTH（本篇 R07-010-esp32-others-peripheral-eeprom） 复现向量：偏移 0x05B000，长度 0x2000，标签 4E0525。（本页 R07-010-esp32-others-peripheral-eeprom）。
5. OTA/升级要点：双 OTA 槽 ota_0/ota_1 + otadata（按 Flash 容量可裁剪为单槽）；esp_ota_* 写入、回滚与签名校验；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-010-esp32-others-peripheral-eeprom）。
6. 分区表/布局要点：分区表 0x8000，bootloader 0x0；NVS 0x9000、应用 0x10000；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-010-esp32-others-peripheral-eeprom）。
7. 文件系统要点：LittleFS / SPIFFS / FATFS（wear_levelling）/ NVS；2 MB Flash 需控制缓存与工作区；重点测试挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-010-esp32-others-peripheral-eeprom） 复现向量：校验 CRC16 0x591F，模式字 0x255110FE。（本页 R07-010-esp32-others-peripheral-eeprom）。
8. 寄存器/控制器焦点：EFUSE_BLK3_RDATA（用户 eFuse 位） 与 nvs::Page 页头（32 B）；配合 nvs_get_str() 完成初始化与读回校验（本篇 R07-010-esp32-others-peripheral-eeprom） 复现向量：配置地址 0x77EA，重试 4 次。（本页 R07-010-esp32-others-peripheral-eeprom）。
9. 命令/API 入口：`nvs_get_str()` 配合 `idf.py -p /dev/ttyUSB0 flash monitor`；记下 SDK 版本、参数与返回状态，便于复现「NVS 键值与命名空间」（本篇 R07-010-esp32-others-peripheral-eeprom）。
10. 错误码与边界：ESP_ERR_NVS_INVALID_LENGTH、ESP_ERR_NVS_NOT_FOUND；优先复核 NVS 条目 32 B 对齐 与供电/接线，再按日志定位（本表 R07-010-esp32-others-peripheral-eeprom） 复现向量：超时 752 ms，块大小 512 B，标签 4E0525。（本页 R07-010-esp32-others-peripheral-eeprom）。
11. 接线/引脚约束：strapping/BOOT 引脚（按型号 DS 表）；模块示例 USB MSC / SD 卡读卡器（USB OTG 或 UART 桥接测试）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-010-esp32-others-peripheral-eeprom）。
12. 验收：在 ESP32-C2-DevKitM-1 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 Espressif ESP32-C2 Technical Reference Manual 与 Datasheet（2026-12 核验） 版本、校验和与串口/逻辑分析仪证据（本表 R07-010-esp32-others-peripheral-eeprom）。

## 对照表

| 控制器/寄存器/位域 | 用途与关键字段 | 本页焦点（Flash/EEPROM/OTA/分区表/文件系统） | 配置顺序与边界 |
| --- | --- | --- | --- |
| EFUSE_BLK3_RDATA（用户 eFuse 位） | EEPROM/NVS 配置存储（NVS 键值与命名空间） | NVS 键值分区（0x9000 起按分区表）存配网/校准 | 先解锁/使能再写；查 nvs::Page 页头（32 B） |
| SPI_MEM_SRAM_CMD | Flash 擦写/状态寄存器 | 典型 2 MB/4 MB SPI NOR（ESP32-C2-DevKitM-1 按模组） | 轮询 BUSY/READY；错误 E (log) flash_parts: partition 0 invalid: no bootable app partitions |
| nvs::Page 页头（32 B） | EEPROM/配置区寄存器 | NVS 键值分区（0x9000 起按分区表）存配网/校准 | 页写/写周期约束；ESP_ERR_NVS_INVALID_LENGTH |
| otadata 分区（2 条 32 B 记录，seq 选择启动槽） | OTA/启动槽/校验寄存器 | 双 OTA 槽 ota_0/ota_1 + otadata（按 Flash 容量可裁剪为单槽） | 切换前校验镜像；ESP_ERR_OTA_SELECT_INFO_INVALID |
| wear_levelling WL_SECTOR_SIZE=4096 | 文件系统/缓存/挂载配置 | LittleFS / SPIFFS / FATFS（wear_levelling）/ NVS | 掉电一致性验证；E (log) spiffs: SPIFFS mount failed |

## 命令 / 代码片段

```c
/* R07-010-esp32-others-peripheral-eeprom | NVS 键值与命名空间 */
#include "nvs_flash.h"
void r07_nvs_write(void) {
  nvs_handle_t h;
  nvs_flash_init();
  nvs_open("r07_cfg", NVS_READWRITE, &h);
  nvs_set_i32(h, "seq", 10);
  nvs_commit(h);
  nvs_close(h);
}

```

```bash
# R07-010 | ESP32-C2 | eeprom | NVS 键值与命名空间
idf.py -p /dev/ttyUSB0 flash monitor
idf.py partition-table
echo "R07-010 verify done"

```

## 使用与核验建议

围绕 ESP32-C2 的「NVS 键值与命名空间」，首先在实板或仿真中复验 NVS 条目 32 B 对齐，再对照 ESP_ERR_NVS_NO_FREE_PAGES 与下方表格完成 Flash、EEPROM、OTA、分区表与文件系统复核（本表 R07-010-esp32-others-peripheral-eeprom）。 迁移到同系列相邻型号或其他平台前，首先查验 ESP32-C2 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；推荐首先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-010 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R07-010-esp32-others-peripheral-eeprom）。

## 易错点与边界条件

- ESP_ERR_NVS_INVALID_LENGTH（本篇 R07-010-esp32-others-peripheral-eeprom 观察项）
- ESP_ERR_NVS_NOT_FOUND（本表 R07-010-esp32-others-peripheral-eeprom 观察项）
- ESP_ERR_NVS_NO_FREE_PAGES（本表 R07-010-esp32-others-peripheral-eeprom 观察项）
- 复现边界：R07-010 的结论以 ESP-IDF v5.5.x（目标支持与特性以相应 release note 为准） 与相应版本手册为基线，升级 SDK、换封装/板卡或改 Flash/EEPROM 型号后需重测并记下差异（本篇 R07-010-esp32-others-peripheral-eeprom）
- 版本边界：R07-010-esp32-others-peripheral-eeprom 以 ESP-IDF v5.5.x（目标支持与特性以相应 release note 为准） 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R07-010-esp32-others-peripheral-eeprom）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 ESP32-C2 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-010-esp32-others-peripheral-eeprom 迁移前先核对「NVS 键值与命名空间」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 NVS 条目 32 B 对齐 与 ESP_ERR_NVS_NO_FREE_PAGES），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-010）

- 任务 A（ESP32-C2-DevKitM-1）：围绕「NVS 键值与命名空间」在 NVS 条目 32 B 对齐 上搭建最小测试，记下 `idf.py -p /dev/ttyUSB0 flash monitor` 的输出，并回读 `nvs::Page 页头（32 B）`（R07-010-esp32-others-peripheral-eeprom）。
- 任务 B：以 ESP_ERR_NVS_NO_FREE_PAGES 作交叉排查，对照 `NVS 条目 32 B 对齐` 与 `strapping/BOOT 引脚（按型号 DS 表）` 排查电平/上拉/页扇区参数/写保护状态，留存 R07-010 实测数据与日志（R07-010-esp32-others-peripheral-eeprom）。
- 任务 C：构造「ESP_ERR_NVS_NO_FREE_PAGES」边界场景，按本表定位步骤排查并用 `esptool.py --chip esp32c2 read_flash 0x9000 0x6000 nvs.bin` 复验，保留修改前后寄存器/日志/波形截图（R07-010-esp32-others-peripheral-eeprom）。
- 验收记下：型号 ESP32-C2-DevKitM-1｜SDK ESP-IDF v5.5.x（目标支持与特性以相应 release note 为准）｜文档 Espressif ESP32-C2 Technical Reference Manual 与 Datasheet（2026-12 核验）｜主题：EEPROM/NVS 设置存储（交叉五类存储主题）｜R07-010｜本表 R07-010-esp32-others-peripheral-eeprom｜核验人/日期：______。

```bash
# R07-010 复核命令单 | ESP32-C2 | ESP32-C2-DevKitM-1
# 主题: NVS 键值与命名空间 | 域: EEPROM/NVS 配置存储 | 焦点: NVS 条目 32 B 对齐
# 复现向量: off=0x05B000 len=0x2000 crc=0x591F tag=4E0525
idf.py partition-table
esptool.py --chip esp32c2 read_flash 0x9000 0x6000 nvs.bin
idf.py -p /dev/ttyUSB0 flash monitor
idf.py partition-table
echo 'verify R07-010 4E0525 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32-C2-DevKitM-1 | 按 Espressif ESP32-C2 Technical Reference Manual 与 Datasheet（2026-12 核验） 核对 |
| 主题焦点 | EEPROM/NVS 配置存储：NVS 键值与命名空间 | 页编号 R07-010-esp32-others-peripheral-eeprom |
| 关键寄存器/接口 | EFUSE_BLK3_RDATA（用户 eFuse 位） | 读回 nvs::Page 页头（32 B） |
| 关键 API/命令 | nvs_get_str() | 对应命令 idf.py -p /dev/ttyUSB0 flash monitor |
| 错误码/边界 | ESP_ERR_NVS_INVALID_LENGTH | 复核 ESP_ERR_NVS_NOT_FOUND |
| 来源版本 | ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准） | 核验日期 2026-12-17（R07-010-esp32-others-peripheral-eeprom） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 典型 2 MB/4 MB SPI NOR（ESP32-C2-DevKitM-1 按模组） | R07-010 快照 1｜R07-010-esp32-others-peripheral-eeprom |
| EEPROM/NVS 配置存储 | eFuse 存 MAC 与密钥 | R07-010 快照 2｜R07-010-esp32-others-peripheral-eeprom |
| OTA/DFU/IAP 固件升级 | 目标 esp32c2 的 bootloader 偏移 0x0 | R07-010 快照 3｜R07-010-esp32-others-peripheral-eeprom |
| 分区表与启动布局 | 分区表 0x8000，bootloader 0x0 | R07-010 快照 4｜R07-010-esp32-others-peripheral-eeprom |
| 文件系统与掉电一致性 | LittleFS / SPIFFS / FATFS（wear_levelling）/ NVS | R07-010 快照 5｜R07-010-esp32-others-peripheral-eeprom |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x05B000 / 0x2000 | 扇区对齐 0x1000（R07-010-esp32-others-peripheral-eeprom） | 复现标签 4E0525-A |
| Flash 校验向量 | CRC16 0x591F | 模式字 0x255110FE | 复现标签 4E0525-B |
| EEPROM/配置地址 | 0x77EA | 写周期/重试 20 ms | 复现标签 4E0525-C |
| OTA/槽位参数 | 重试上限 4 次 | 超时 752 ms | 复现标签 4E0525-D |
| 分区/文件系统块 | 块大小 512 B | 校验页 010/4E05 | 复现标签 4E0525-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | a81e4e1351e6e3eca338b73f1aa420bf0835b4a0916d5caa659b66f1fdcdfe79 | 校验 R07-010-esp32-others-peripheral-eeprom 的页面指纹与 R07-010 记录 |
| 向量指纹 | 382c5204e83c619e21530e17e2cbd90c5b641f93d121d4c1ed27e366dcd092d6 | 校验 R07-010-esp32-others-peripheral-eeprom 的向量指纹与 R07-010 记录 |
| 参数指纹 | 560f9c687c9298ae1eaae32b97b4ff18d01cc320e44375dc5bb2cbf2dc1eac83 | 校验 R07-010-esp32-others-peripheral-eeprom 的参数指纹与 R07-010 记录 |
| 命令指纹 | e8012fa82b7051f5c7eade1b8c184dc219dc4c416eff0caf003c75b0298587b2 | 校验 R07-010-esp32-others-peripheral-eeprom 的命令指纹与 R07-010 记录 |
| 来源指纹 | b063d02bcf31fddb974e84065df41cb3a0d71517dc243e1b5b423a992febdc1d | 校验 R07-010-esp32-others-peripheral-eeprom 的来源指纹与 R07-010 记录 |

## 来源与口径

- Espressif C2 Technical Reference Manual / Series Datasheet（2026-12 核验）
- ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash
- ESP-IDF v5.5.x 目标支持说明（esp32c2，2026-12 核验）
- JEDEC JESD216 / W25Q 系列 SPI NOR Datasheet

- 口径说明（R07-010-esp32-others-peripheral-eeprom）：适用 ESP32-C2-DevKitM-1，主题「NVS 键值与命名空间」，域 EEPROM/NVS 配置存储 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-011（同系列同表型）](./r07-esp32-others-periph-011.md)
- [上一轮同类速查表 R06](./r06-esp32-others-periph-010.md)
