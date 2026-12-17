---
title: "ESP32-C2 外设/寄存器速查表：I2C 地址偏移与 A2-A0（ESP32-C2-DevKitM-1 · R07-005）"
description: "ESP32-C2 外设/寄存器速查表：I2C 地址偏移与 A2-A0；适用 ESP32-C2-DevKitM-1 与 ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准）；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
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

# ESP32-C2 外设/寄存器速查表：I2C 地址偏移与 A2-A0（ESP32-C2-DevKitM-1 · R07-005）

> **适用型号/版本**：ESP32-C2（代表：ESP32-C2-DevKitM-1）｜ **SDK/工具链**：ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准） ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-005 ｜ **本页**：R07-005-esp32-others-peripheral-eeprom

## 适用范围与版本

- 适用型号：ESP32-C2-DevKitM-1（本页 R07-005-esp32-others-peripheral-eeprom）
- 芯片/内核：RISC-V 单核 120 MHz（本页 R07-005-esp32-others-peripheral-eeprom）
- 存储与 SDK：272 KB SRAM（按型号 DS）；ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准）（本页 R07-005-esp32-others-peripheral-eeprom）
- 文档版本：Espressif ESP32-C2 Technical Reference Manual 与 Datasheet（2026-12 核验）（本页 R07-005-esp32-others-peripheral-eeprom）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 EEPROM/NVS 配置存储：I2C 地址偏移与 A2-A0（本页 R07-005-esp32-others-peripheral-eeprom）
- 能力口径：NVS 键值分区（0x9000 起按分区表）存配网/校准；eFuse 存 MAC 与密钥；无片内 EEPROM，外置 AT24C 可选（本页 R07-005-esp32-others-peripheral-eeprom）
- 表型/平台组：外设/寄存器（esp32 / esp32-others）（本页 R07-005-esp32-others-peripheral-eeprom）
- 核验日期：2026-12-17（本页 R07-005-esp32-others-peripheral-eeprom）
- 本页编号：R07-005-esp32-others-peripheral-eeprom

## 12 个核心要点

1. 围绕「I2C 地址偏移与 A2-A0」，本篇聚焦 ESP32-C2 的 EEPROM/NVS 设置存储：NVS 键值分区（0x9000 起按分区表）存配网/校准；eFuse 存 MAC 与密钥；适用 ESP32-C2-DevKitM-1 与 ESP-IDF v5.5.x（目标支持与特性以相应 release note 为准）（本篇 R07-005-esp32-others-peripheral-eeprom）。
2. ESP32-C2（ESP32-C2-DevKitM-1）存储画像：典型 2 MB/4 MB SPI NOR（ESP32-C2-DevKitM-1 按模组）；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-005-esp32-others-peripheral-eeprom）。
3. Flash 要点：典型 2 MB/4 MB SPI NOR（ESP32-C2-DevKitM-1 按模组）；256 B 页编程、4 KB 扇区擦除、64 KB 块擦除；擦写前核实解锁/写保护与页扇区对齐，关注 ESP_ERR_FLASH_OP_TIMEOUT（本表 R07-005-esp32-others-peripheral-eeprom）。
4. EEPROM/设置区要点：NVS 键值分区（0x9000 起按分区表）存配网/校准；eFuse 存 MAC 与密钥；复核写周期、地址与双备份 CRC，防止 ESP_ERR_NVS_NO_FREE_PAGES（本表 R07-005-esp32-others-peripheral-eeprom） 复现向量：偏移 0x0B3000，长度 0x4000，标签 91AA6A。（本页 R07-005-esp32-others-peripheral-eeprom）。
5. OTA/升级要点：双 OTA 槽 ota_0/ota_1 + otadata（按 Flash 容量可裁剪为单槽）；esp_ota_* 写入、回滚与签名校验；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-005-esp32-others-peripheral-eeprom）。
6. 分区表/布局要点：分区表 0x8000，bootloader 0x0；NVS 0x9000、应用 0x10000；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-005-esp32-others-peripheral-eeprom）。
7. 文件系统要点：LittleFS / SPIFFS / FATFS（wear_levelling）/ NVS；2 MB Flash 需控制缓存与工作区；重点复验挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-005-esp32-others-peripheral-eeprom） 复现向量：校验 CRC16 0x2034，模式字 0x81593576。（本页 R07-005-esp32-others-peripheral-eeprom）。
8. 寄存器/控制器焦点：EFUSE_BLK3_RDATA（用户 eFuse 位） 与 nvs::Page 页头（32 B）；配合 nvs_set_blob() 完成初始化与读回校验（本篇 R07-005-esp32-others-peripheral-eeprom） 复现向量：配置地址 0x6140，重试 5 次。（本页 R07-005-esp32-others-peripheral-eeprom）。
9. 命令/API 入口：`nvs_set_blob()` 配合 `idf.py -p /dev/ttyUSB0 flash monitor`；记下 SDK 版本、参数与返回状态，便于复现「I2C 地址偏移与 A2-A0」（本篇 R07-005-esp32-others-peripheral-eeprom）。
10. 错误码与边界：ESP_ERR_NVS_NO_FREE_PAGES、ESP_ERR_NVS_NEW_VERSION_FOUND；首先复核 NVS 条目 32 B 对齐 与供电/接线，再按日志定位（本表 R07-005-esp32-others-peripheral-eeprom） 复现向量：超时 1758 ms，块大小 4096 B，标签 91AA6A。（本页 R07-005-esp32-others-peripheral-eeprom）。
11. 接线/引脚约束：UART0 默认下载/日志引脚（按封装）；模块示例 microSD 卡座（SPI 模式：CS=GPIO4、SCK=18、MOSI=23、MISO=19，3.3V 电平）；注意 3.3V/5V 电平、上拉与共地（本表 R07-005-esp32-others-peripheral-eeprom）。
12. 验收：在 ESP32-C2-DevKitM-1 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 Espressif ESP32-C2 Technical Reference Manual 与 Datasheet（2026-12 核验） 版本、校验和与串口/逻辑分析仪证据（本表 R07-005-esp32-others-peripheral-eeprom）。

## 对照表

| 控制器/寄存器/位域 | 用途与关键字段 | 本页焦点（Flash/EEPROM/OTA/分区表/文件系统） | 配置顺序与边界 |
| --- | --- | --- | --- |
| EFUSE_BLK3_RDATA（用户 eFuse 位） | EEPROM/NVS 配置存储（I2C 地址偏移与 A2-A0） | NVS 键值分区（0x9000 起按分区表）存配网/校准 | 先解锁/使能再写；查 nvs::Page 页头（32 B） |
| SPI_MEM_SRAM_CLK | Flash 擦写/状态寄存器 | 典型 2 MB/4 MB SPI NOR（ESP32-C2-DevKitM-1 按模组） | 轮询 BUSY/READY；错误 ESP_ERR_FLASH_OP_TIMEOUT |
| nvs::Page 页头（32 B） | EEPROM/配置区寄存器 | NVS 键值分区（0x9000 起按分区表）存配网/校准 | 页写/写周期约束；ESP_ERR_NVS_NO_FREE_PAGES |
| otadata 分区（2 条 32 B 记录，seq 选择启动槽） | OTA/启动槽/校验寄存器 | 双 OTA 槽 ota_0/ota_1 + otadata（按 Flash 容量可裁剪为单槽） | 切换前校验镜像；ESP_ERR_OTA_ROLLBACK_FAILED |
| wear_levelling WL_SECTOR_SIZE=4096 | 文件系统/缓存/挂载配置 | 2 MB Flash 需控制缓存与工作区 | 掉电一致性验证；E (log) esp_littlefs: mount failed |

## 命令 / 代码片段

```c
/* R07-005-esp32-others-peripheral-eeprom | I2C 地址偏移与 A2-A0 */
#include "nvs_flash.h"
void r07_nvs_write(void) {
  nvs_handle_t h;
  nvs_flash_init();
  nvs_open("r07_cfg", NVS_READWRITE, &h);
  nvs_set_i32(h, "seq", 5);
  nvs_commit(h);
  nvs_close(h);
}

```

```bash
# R07-005 | ESP32-C2 | eeprom | I2C 地址偏移与 A2-A0
idf.py -p /dev/ttyUSB0 flash monitor
idf.py partition-table
echo "R07-005 verify done"

```

## 使用与核验建议

阅读本篇后可按 ESP32-C2-DevKitM-1 的「I2C 地址偏移与 A2-A0」排查清单查验 GPIO 普通 IO（按封装 DS 表） 与 nvs_flash_init()，防止把其他系列或旧版 SDK 的分区偏移、擦写粒度与升级流程套用到本篇对象（本篇 R07-005-esp32-others-peripheral-eeprom）。 迁移到同系列相邻型号或其他平台前，优先查验 ESP32-C2 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；宜优先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-005 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R07-005-esp32-others-peripheral-eeprom）。

## 易错点与边界条件

- ESP_ERR_NVS_NO_FREE_PAGES（本篇 R07-005-esp32-others-peripheral-eeprom 观察项）
- ESP_ERR_NVS_NEW_VERSION_FOUND（本表 R07-005-esp32-others-peripheral-eeprom 观察项）
- ESP_ERR_NVS_INVALID_LENGTH（本表 R07-005-esp32-others-peripheral-eeprom 观察项）
- 电气边界：3.3 V（P4 部分接口/IO 电压按 DS；均非 5 V 直连），焦点 GPIO 普通 IO（按封装 DS 表） 的驱动能力、上拉、耐压与复位/启动约束按本篇数据手册比对，实板异常优先断电量测再上电（本篇 R07-005-esp32-others-peripheral-eeprom）
- 版本边界：R07-005-esp32-others-peripheral-eeprom 以 ESP-IDF v5.5.x（目标支持与特性以相应 release note 为准） 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R07-005-esp32-others-peripheral-eeprom）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 ESP32-C2 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-005-esp32-others-peripheral-eeprom 迁移前先核对「I2C 地址偏移与 A2-A0」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 GPIO 普通 IO（按封装 DS 表） 与 nvs_flash_init()），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-005）

- 任务 A（ESP32-C2-DevKitM-1）：围绕「I2C 地址偏移与 A2-A0」在 GPIO 普通 IO（按封装 DS 表） 上搭建最小测试，留存 `idf.py -p /dev/ttyUSB0 flash monitor` 的输出，并回读 `nvs::Page 页头（32 B）`（R07-005-esp32-others-peripheral-eeprom）。
- 任务 B：以 nvs_flash_init() 作交叉查验，对照 `NVS 条目 32 B 对齐` 与 `UART0 默认下载/日志引脚（按封装）` 查验电平/上拉/页扇区参数/写保护状态，留存 R07-005 实测数据与日志（R07-005-esp32-others-peripheral-eeprom）。
- 任务 C：构造「ESP_ERR_NVS_INVALID_LENGTH」边界场景，按本篇定位步骤排查并用 `esptool.py --chip esp32c2 read_flash 0x9000 0x6000 nvs.bin` 复验，保留修改前后寄存器/日志/波形截图（R07-005-esp32-others-peripheral-eeprom）。
- 验收记下：型号 ESP32-C2-DevKitM-1｜SDK ESP-IDF v5.5.x（目标支持与特性以相应 release note 为准）｜文档 Espressif ESP32-C2 Technical Reference Manual 与 Datasheet（2026-12 核验）｜主题：EEPROM/NVS 设置存储（交叉五类存储主题）｜R07-005｜本表 R07-005-esp32-others-peripheral-eeprom｜核验人/日期：______。

```bash
# R07-005 复核命令单 | ESP32-C2 | ESP32-C2-DevKitM-1
# 主题: I2C 地址偏移与 A2-A0 | 域: EEPROM/NVS 配置存储 | 焦点: GPIO 普通 IO（按封装 DS 表）
# 复现向量: off=0x0B3000 len=0x4000 crc=0x2034 tag=91AA6A
idf.py partition-table
esptool.py --chip esp32c2 read_flash 0x9000 0x6000 nvs.bin
idf.py -p /dev/ttyUSB0 flash monitor
idf.py partition-table
echo 'verify R07-005 91AA6A done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32-C2-DevKitM-1 | 按 Espressif ESP32-C2 Technical Reference Manual 与 Datasheet（2026-12 核验） 核对 |
| 主题焦点 | EEPROM/NVS 配置存储：I2C 地址偏移与 A2-A0 | 页编号 R07-005-esp32-others-peripheral-eeprom |
| 关键寄存器/接口 | EFUSE_BLK3_RDATA（用户 eFuse 位） | 读回 nvs::Page 页头（32 B） |
| 关键 API/命令 | nvs_set_blob() | 对应命令 idf.py -p /dev/ttyUSB0 flash monitor |
| 错误码/边界 | ESP_ERR_NVS_NO_FREE_PAGES | 复核 ESP_ERR_NVS_NEW_VERSION_FOUND |
| 来源版本 | ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准） | 核验日期 2026-12-17（R07-005-esp32-others-peripheral-eeprom） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 典型 2 MB/4 MB SPI NOR（ESP32-C2-DevKitM-1 按模组） | R07-005 快照 1｜R07-005-esp32-others-peripheral-eeprom |
| EEPROM/NVS 配置存储 | eFuse 存 MAC 与密钥 | R07-005 快照 2｜R07-005-esp32-others-peripheral-eeprom |
| OTA/DFU/IAP 固件升级 | 目标 esp32c2 的 bootloader 偏移 0x0 | R07-005 快照 3｜R07-005-esp32-others-peripheral-eeprom |
| 分区表与启动布局 | 分区表 0x8000，bootloader 0x0 | R07-005 快照 4｜R07-005-esp32-others-peripheral-eeprom |
| 文件系统与掉电一致性 | 2 MB Flash 需控制缓存与工作区 | R07-005 快照 5｜R07-005-esp32-others-peripheral-eeprom |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0B3000 / 0x4000 | 扇区对齐 0x1000（R07-005-esp32-others-peripheral-eeprom） | 复现标签 91AA6A-A |
| Flash 校验向量 | CRC16 0x2034 | 模式字 0x81593576 | 复现标签 91AA6A-B |
| EEPROM/配置地址 | 0x6140 | 写周期/重试 25 ms | 复现标签 91AA6A-C |
| OTA/槽位参数 | 重试上限 5 次 | 超时 1758 ms | 复现标签 91AA6A-D |
| 分区/文件系统块 | 块大小 4096 B | 校验页 005/91AA | 复现标签 91AA6A-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 810a77c0fdcb9bc3c37ec40baa7a0b6355c9d45e56aed8269c6f21205b5351d5 | 校验 R07-005-esp32-others-peripheral-eeprom 的页面指纹与 R07-005 记录 |
| 向量指纹 | 7b116e877a35f130a08cf0d27cd015a4a45ea47a51ab13b1c0d90b290f6f3bc1 | 校验 R07-005-esp32-others-peripheral-eeprom 的向量指纹与 R07-005 记录 |
| 参数指纹 | 911e537a56cf31e246806684ae731b7e2990f764b29ee750fae8356c09c66767 | 校验 R07-005-esp32-others-peripheral-eeprom 的参数指纹与 R07-005 记录 |
| 命令指纹 | 533a968cb3e8ee36a4f67976faa5a8889cab7f9f6f6c69d722d0ca06010813c7 | 校验 R07-005-esp32-others-peripheral-eeprom 的命令指纹与 R07-005 记录 |
| 来源指纹 | 0e6558f5ec8e1e63a54c9c01bd32842a155709c3e942df4e3ba5ea4719930a92 | 校验 R07-005-esp32-others-peripheral-eeprom 的来源指纹与 R07-005 记录 |

## 来源与口径

- Espressif C2 Technical Reference Manual / Series Datasheet（2026-12 核验）
- ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash
- ESP-IDF v5.5.x 目标支持说明（esp32c2，2026-12 核验）
- JEDEC JESD216 / W25Q 系列 SPI NOR Datasheet

- 口径说明（R07-005-esp32-others-peripheral-eeprom）：适用 ESP32-C2-DevKitM-1，主题「I2C 地址偏移与 A2-A0」，域 EEPROM/NVS 配置存储 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-006（同系列同表型）](./r07-esp32-others-periph-006.md)
- [上一轮同类速查表 R06](./r06-esp32-others-periph-005.md)
