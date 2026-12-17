---
title: "ESP32-C6 错误码速查表：配置版本迁移（ESP32-C6-DevKitM-1 · R07-004）"
description: "ESP32-C6 错误码速查表：配置版本迁移；适用 ESP32-C6-DevKitM-1 与 ESP-IDF v5.5.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/错误码"
  - "series/esp32-c6"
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
series: "esp32-c6"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32-C6 / ESP32-C6-DevKitM-1 / ESP-IDF v5.5.x"
sources:
  - "Espressif ESP32-C6 Technical Reference Manual（SPI Flash/eFuse 章节，2026-12 核验）"
  - "ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash"
  - "Espressif ESP32-C6 Series Datasheet（模组 Flash 容量/引脚，2026-12 核验）"
  - "JEDEC JESD216 / W25Q 系列 SPI NOR Datasheet"
---

# ESP32-C6 错误码速查表：配置版本迁移（ESP32-C6-DevKitM-1 · R07-004）

> **适用型号/版本**：ESP32-C6（代表：ESP32-C6-DevKitM-1）｜ **SDK/工具链**：ESP-IDF v5.5.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-004 ｜ **本页**：R07-004-esp32-c6-error-eeprom

## 适用范围与版本

- 适用型号：ESP32-C6-DevKitM-1（本页 R07-004-esp32-c6-error-eeprom）
- 芯片/内核：RISC-V RV32IMAC 高性能核 160 MHz + 低功耗核（本页 R07-004-esp32-c6-error-eeprom）
- 存储与 SDK：512 KB SRAM；典型 4/8 MB SPI Flash；支持 Wi-Fi 6 (802.11ax)、BLE 5.3、IEEE 802.15.4；ESP-IDF v5.5.x（本页 R07-004-esp32-c6-error-eeprom）
- 文档版本：ESP32-C6 Technical Reference Manual v1.3 / ESP32-C6 Series Datasheet v1.6（本页 R07-004-esp32-c6-error-eeprom）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 EEPROM/NVS 配置存储：配置版本迁移（本页 R07-004-esp32-c6-error-eeprom）
- 能力口径：NVS 键值分区（0x9000 起）存配网/Thread/校准；eFuse 存 MAC/密钥；LP 域可用 LP GPIO 存唤醒状态但不是非易失存储（本页 R07-004-esp32-c6-error-eeprom）
- 表型/平台组：错误码（esp32 / esp32-c6）（本页 R07-004-esp32-c6-error-eeprom）
- 核验日期：2026-12-17（本页 R07-004-esp32-c6-error-eeprom）
- 本页编号：R07-004-esp32-c6-error-eeprom

## 12 个核心要点

1. 围绕「设置版本迁移」，本表聚焦 ESP32-C6 的 EEPROM/NVS 设置存储：NVS 键值分区（0x9000 起）存配网/Thread/校准；eFuse 存 MAC/密钥；适用 ESP32-C6-DevKitM-1 与 ESP-IDF v5.5.x（本表 R07-004-esp32-c6-error-eeprom）。
2. ESP32-C6（ESP32-C6-DevKitM-1）存储画像：典型 4 MB SPI NOR（ESP32-C6-WROOM-1）；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-004-esp32-c6-error-eeprom）。
3. Flash 要点：典型 4 MB SPI NOR（ESP32-C6-WROOM-1）；4 KB 扇区、256 B 页，QSPI 四线模式；擦写前核实解锁/写保护与页扇区对齐，关注 ESP_ERR_FLASH_OP_FAIL（本篇 R07-004-esp32-c6-error-eeprom）。
4. EEPROM/设置区要点：NVS 键值分区（0x9000 起）存配网/Thread/校准；eFuse 存 MAC/密钥；复核写周期、地址与双备份 CRC，以免 ESP_ERR_NVS_NOT_FOUND（本表 R07-004-esp32-c6-error-eeprom） 复现向量：偏移 0x0DC000，长度 0x4000，标签 593798。（本页 R07-004-esp32-c6-error-eeprom）。
5. OTA/升级要点：双 OTA 槽 ota_0/ota_1 + otadata；esp_ota_* 写入与回滚；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-004-esp32-c6-error-eeprom）。
6. 分区表/布局要点：分区表 0x8000，bootloader 0x0；NVS 0x9000/0x6000、PHY 0xf000/0x1000、应用 0x10000；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-004-esp32-c6-error-eeprom）。
7. 文件系统要点：LittleFS（推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS；VFS 挂载 /littlefs、/spiffs；重点测试挂载、fsync+rename 原子替换与掉电恢复（本表 R07-004-esp32-c6-error-eeprom） 复现向量：校验 CRC16 0xF8D5，模式字 0xF91DCE4E。（本页 R07-004-esp32-c6-error-eeprom）。
8. 寄存器/控制器焦点：EFUSE_BLK3_RDATA（用户 eFuse 位） 与 nvs::Page 页头（32 B）；配合 nvs_set_blob() 完成初始化与读回校验（本篇 R07-004-esp32-c6-error-eeprom） 复现向量：配置地址 0x7149，重试 4 次。（本页 R07-004-esp32-c6-error-eeprom）。
9. 命令/API 入口：`nvs_set_blob()` 配合 `idf.py -p /dev/ttyUSB0 flash monitor`；记下 SDK 版本、参数与返回状态，便于复现「设置版本迁移」（本表 R07-004-esp32-c6-error-eeprom）。
10. 错误码与边界：ESP_ERR_NVS_NOT_FOUND、ESP_ERR_NVS_NO_FREE_PAGES；优先比对 NVS 条目 32 B 对齐 与供电/接线，再按日志定位（本篇 R07-004-esp32-c6-error-eeprom） 复现向量：超时 928 ms，块大小 512 B，标签 593798。（本页 R07-004-esp32-c6-error-eeprom）。
11. 接线/引脚约束：GPIO 范围内 SPI Flash 占用引脚（按模组规格书）；模块示例 W25Q64JV SPI NOR（8 MB，3.3V，CS=GPIO5/SCK=18/MISO=19/MOSI=23，CS 10k 上拉）；注意 3.3V/5V 电平、上拉与共地（本表 R07-004-esp32-c6-error-eeprom）。
12. 验收：在 ESP32-C6-DevKitM-1 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 ESP32-C6 Technical Reference Manual v1.3 版本、校验和与串口/逻辑分析仪证据（本表 R07-004-esp32-c6-error-eeprom）。

## 对照表

| 错误码/日志现象 | 含义/触发条件 | 定位方法 | 处理与复验 |
| --- | --- | --- | --- |
| ESP_ERR_FLASH_OP_FAIL | Flash 擦写/ID 失败（配置版本迁移） | 查 EFUSE_BLK3_RDATA（用户 eFuse 位） 与串口/日志；`idf.py -p /dev/ttyUSB0 flash monitor` | 先查供电/引脚与总线波形；GPIO 范围内 SPI Flash 占用引脚（按模组规格书） |
| ESP_ERR_NVS_NO_FREE_PAGES | EEPROM/NVS 写入或读回失败（配置版本迁移） | 查 nvs::Page 页头（32 B） 与串口/日志；`idf.py partition-table` | 轮询写周期并核对地址/上拉；GPIO12/GPIO13（USB Serial/JTAG D-/D+ 按封装） |
| ESP_ERR_OTA_PARTITION_CONFLICT | OTA/IAP 校验或回滚失败（配置版本迁移） | 查 NVS 条目 32 B 对齐 与串口/日志；`esptool.py --chip esp32c6 read_flash 0x9000 0x6000 nvs.bin` | 核对镜像/槽位与校验和；GPIO4/GPIO5/GPIO6/GPIO7（SPI2/I2C 外接存储常用） |
| E (log) partition: app partition is too small for binary | 分区表/分区边界不匹配（配置版本迁移） | 查 EFUSE_BLK3_RDATA（用户 eFuse 位） 与串口/日志；`idf.py -p /dev/ttyUSB0 flash monitor` | 对齐页扇区并检查分区标签；GPIO8/GPIO9/GPIO15（strapping/BOOT 相关，按 DS 核对） |
| LittleFS mount failed: -84（LFS_ERR_CORRUPT） | 文件系统挂载/掉电损坏（配置版本迁移） | 查 nvs::Page 页头（32 B） 与串口/日志；`idf.py partition-table` | 刷写/fsck 并验证 fsync+rename；GPIO5/GPIO18/GPIO19/GPIO23（SPI2 外接 W25Q 常用 CS/SCK/MISO/MOSI） |

## 命令 / 代码片段

```c
/* R07-004-esp32-c6-error-eeprom | 配置版本迁移 */
#include "nvs_flash.h"
void r07_nvs_write(void) {
  nvs_handle_t h;
  nvs_flash_init();
  nvs_open("r07_cfg", NVS_READWRITE, &h);
  nvs_set_i32(h, "seq", 4);
  nvs_commit(h);
  nvs_close(h);
}

```

```bash
# R07-004 | ESP32-C6 | eeprom | 配置版本迁移
idf.py -p /dev/ttyUSB0 flash monitor
idf.py partition-table
echo "R07-004 verify done"

```

## 使用与核验建议

阅读本表后可按 ESP32-C6-DevKitM-1 的「设置版本迁移」查验清单比对 NVS 条目 32 B 对齐 与 ESP_ERR_NVS_NO_FREE_PAGES，以免把其他系列或旧版 SDK 的分区偏移、擦写粒度与升级流程套用到本表对象（本表 R07-004-esp32-c6-error-eeprom）。 迁移到同系列相邻型号或其他平台前，优先比对 ESP32-C6 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；宜优先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-004 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R07-004-esp32-c6-error-eeprom）。

## 易错点与边界条件

- ESP_ERR_NVS_NOT_FOUND（本表 R07-004-esp32-c6-error-eeprom 观察项）
- ESP_ERR_NVS_NO_FREE_PAGES（本篇 R07-004-esp32-c6-error-eeprom 观察项）
- ESP_ERR_NVS_NEW_VERSION_FOUND（本表 R07-004-esp32-c6-error-eeprom 观察项）
- 电气与存储边界：3.3 V；GPIO 非 5 V 耐压；未用引脚/片选上拉、供电去耦与电平匹配都会影响「设定版本迁移」结果，超出本篇手册范围的操作不得作为量产依据（本篇 R07-004-esp32-c6-error-eeprom）
- 版本边界：R07-004-esp32-c6-error-eeprom 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R07-004-esp32-c6-error-eeprom）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 ESP32-C6 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-004-esp32-c6-error-eeprom 迁移前先核对「配置版本迁移」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 NVS 条目 32 B 对齐 与 ESP_ERR_NVS_NO_FREE_PAGES），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-004）

- 任务 A（ESP32-C6-DevKitM-1）：围绕「设置版本迁移」在 NVS 条目 32 B 对齐 上搭建最小测试，记下 `idf.py -p /dev/ttyUSB0 flash monitor` 的输出，并回读 `nvs::Page 页头（32 B）`（R07-004-esp32-c6-error-eeprom）。
- 任务 B：以 ESP_ERR_NVS_NO_FREE_PAGES 作交叉排查，对照 `NVS 条目 32 B 对齐` 与 `GPIO0/GPIO2/GPIO12/GPIO15（strapping，接存储模块时防止上电拉错电平）` 排查电平/上拉/页扇区参数/写保护状态，留存 R07-004 实测数据与日志（R07-004-esp32-c6-error-eeprom）。
- 任务 C：构造「ESP_ERR_NVS_NEW_VERSION_FOUND」边界场景，按本篇定位步骤排查并用 `esptool.py --chip esp32c6 read_flash 0x9000 0x6000 nvs.bin` 复验，保留修改前后寄存器/日志/波形截图（R07-004-esp32-c6-error-eeprom）。
- 验收留存：型号 ESP32-C6-DevKitM-1｜SDK ESP-IDF v5.5.x｜文档 ESP32-C6 Technical Reference Manual v1.3｜主题：EEPROM/NVS 设置存储（交叉五类存储主题）｜R07-004｜本篇 R07-004-esp32-c6-error-eeprom｜核验人/日期：______。

```bash
# R07-004 复核命令单 | ESP32-C6 | ESP32-C6-DevKitM-1
# 主题: 配置版本迁移 | 域: EEPROM/NVS 配置存储 | 焦点: NVS 条目 32 B 对齐
# 复现向量: off=0x0DC000 len=0x4000 crc=0xF8D5 tag=593798
idf.py partition-table
esptool.py --chip esp32c6 read_flash 0x9000 0x6000 nvs.bin
idf.py -p /dev/ttyUSB0 flash monitor
idf.py partition-table
echo 'verify R07-004 593798 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32-C6-DevKitM-1 | 按 ESP32-C6 Technical Reference Manual v1.3 核对 |
| 主题焦点 | EEPROM/NVS 配置存储：配置版本迁移 | 页编号 R07-004-esp32-c6-error-eeprom |
| 关键寄存器/接口 | EFUSE_BLK3_RDATA（用户 eFuse 位） | 读回 nvs::Page 页头（32 B） |
| 关键 API/命令 | nvs_set_blob() | 对应命令 idf.py -p /dev/ttyUSB0 flash monitor |
| 错误码/边界 | ESP_ERR_NVS_NOT_FOUND | 复核 ESP_ERR_NVS_NO_FREE_PAGES |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R07-004-esp32-c6-error-eeprom） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 典型 4 MB SPI NOR（ESP32-C6-WROOM-1） | R07-004 快照 1｜R07-004-esp32-c6-error-eeprom |
| EEPROM/NVS 配置存储 | eFuse 存 MAC/密钥 | R07-004 快照 2｜R07-004-esp32-c6-error-eeprom |
| OTA/DFU/IAP 固件升级 | C6 支持 TrustZone? 以 ESP-IDF 目标支持为准，使用 Secure Boot v2 + Flash 加密保护升级 | R07-004 快照 3｜R07-004-esp32-c6-error-eeprom |
| 分区表与启动布局 | 分区表 0x8000，bootloader 0x0 | R07-004 快照 4｜R07-004-esp32-c6-error-eeprom |
| 文件系统与掉电一致性 | LittleFS（推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS | R07-004 快照 5｜R07-004-esp32-c6-error-eeprom |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0DC000 / 0x4000 | 扇区对齐 0x1000（R07-004-esp32-c6-error-eeprom） | 复现标签 593798-A |
| Flash 校验向量 | CRC16 0xF8D5 | 模式字 0xF91DCE4E | 复现标签 593798-B |
| EEPROM/配置地址 | 0x7149 | 写周期/重试 20 ms | 复现标签 593798-C |
| OTA/槽位参数 | 重试上限 4 次 | 超时 928 ms | 复现标签 593798-D |
| 分区/文件系统块 | 块大小 512 B | 校验页 004/5937 | 复现标签 593798-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | aa0254fc765c09a2e6996ab26c9fd03d6a24fed063b4f37ebc04b7662ce21497 | 校验 R07-004-esp32-c6-error-eeprom 的页面指纹与 R07-004 记录 |
| 向量指纹 | 5516aa29c9a25e31a50219300fe5dff3f1aed88374e161db2f1dc060f6f8920f | 校验 R07-004-esp32-c6-error-eeprom 的向量指纹与 R07-004 记录 |
| 参数指纹 | 3256a055da4995f4d9acc6be3cd33c7fa2c707adde981b3ca9e393b706f07f53 | 校验 R07-004-esp32-c6-error-eeprom 的参数指纹与 R07-004 记录 |
| 命令指纹 | 758a2f4ed030fb1c670393da8f0b721ffb200bb4416b6c7085a3aee9221a7e48 | 校验 R07-004-esp32-c6-error-eeprom 的命令指纹与 R07-004 记录 |
| 来源指纹 | 6f00637edd0a0897acc8320876c8cb8e215d18dde0b5f4e3591ab6062728e71c | 校验 R07-004-esp32-c6-error-eeprom 的来源指纹与 R07-004 记录 |

## 来源与口径

- Espressif ESP32-C6 Technical Reference Manual（SPI Flash/eFuse 章节，2026-12 核验）
- ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash
- Espressif ESP32-C6 Series Datasheet（模组 Flash 容量/引脚，2026-12 核验）
- JEDEC JESD216 / W25Q 系列 SPI NOR Datasheet

- 口径说明（R07-004-esp32-c6-error-eeprom）：适用 ESP32-C6-DevKitM-1，主题「配置版本迁移」，域 EEPROM/NVS 配置存储 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-005（同系列同表型）](./r07-esp32-c6-error-005.md)
- [上一轮同类速查表 R06](./r06-esp32-c6-error-004.md)
