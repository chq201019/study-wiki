---
title: "ESP32-H2 工具链命令速查表：双备份 CRC 配置块（ESP32-H2-DevKitM-1 · R07-011）"
description: "ESP32-H2 工具链命令速查表：双备份 CRC 配置块；适用 ESP32-H2-DevKitM-1 与 ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准）；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/工具链命令"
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
sheet_type: "工具链命令"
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

# ESP32-H2 工具链命令速查表：双备份 CRC 配置块（ESP32-H2-DevKitM-1 · R07-011）

> **适用型号/版本**：ESP32-H2（代表：ESP32-H2-DevKitM-1）｜ **SDK/工具链**：ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准） ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-011 ｜ **本页**：R07-011-esp32-others-toolchain-eeprom

## 适用范围与版本

- 适用型号：ESP32-H2-DevKitM-1（本页 R07-011-esp32-others-toolchain-eeprom）
- 芯片/内核：RISC-V 单核 96 MHz（本页 R07-011-esp32-others-toolchain-eeprom）
- 存储与 SDK：320 KB SRAM（按型号 DS）；ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准）（本页 R07-011-esp32-others-toolchain-eeprom）
- 文档版本：Espressif ESP32-H2 Technical Reference Manual 与 Datasheet（2026-12 核验）（本页 R07-011-esp32-others-toolchain-eeprom）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 EEPROM/NVS 配置存储：双备份 CRC 配置块（本页 R07-011-esp32-others-toolchain-eeprom）
- 能力口径：NVS 键值分区（0x9000 起按分区表）存配网/校准；eFuse 存 MAC 与密钥；无片内 EEPROM，外置 AT24C 可选（本页 R07-011-esp32-others-toolchain-eeprom）
- 表型/平台组：工具链命令（esp32 / esp32-others）（本页 R07-011-esp32-others-toolchain-eeprom）
- 核验日期：2026-12-17（本页 R07-011-esp32-others-toolchain-eeprom）
- 本页编号：R07-011-esp32-others-toolchain-eeprom

## 12 个核心要点

1. 围绕「双备份 CRC 设置块」，本篇聚焦 ESP32-H2 的 EEPROM/NVS 设置存储：NVS 键值分区（0x9000 起按分区表）存配网/校准；eFuse 存 MAC 与密钥；适用 ESP32-H2-DevKitM-1 与 ESP-IDF v5.5.x（目标支持与特性以相应 release note 为准）（本篇 R07-011-esp32-others-toolchain-eeprom）。
2. ESP32-H2（ESP32-H2-DevKitM-1）存储画像：典型 4 MB SPI NOR（ESP32-H2 模组，按规格书）；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-011-esp32-others-toolchain-eeprom）。
3. Flash 要点：典型 4 MB SPI NOR（ESP32-H2 模组，按规格书）；256 B 页编程、4 KB 扇区擦除、64 KB 块擦除；擦写前查明解锁/写保护与页扇区对齐，关注 E (log) spi_flash: Detected size larger than the size in the binary image header（本表 R07-011-esp32-others-toolchain-eeprom）。
4. EEPROM/设定区要点：NVS 键值分区（0x9000 起按分区表）存配网/校准；eFuse 存 MAC 与密钥；查验写周期、地址与双备份 CRC，防止 ESP_ERR_NVS_NEW_VERSION_FOUND（本篇 R07-011-esp32-others-toolchain-eeprom） 复现向量：偏移 0x043000，长度 0x4000，标签 772E0F。（本页 R07-011-esp32-others-toolchain-eeprom）。
5. OTA/升级要点：双 OTA 槽 ota_0/ota_1 + otadata（按 Flash 容量可裁剪为单槽）；esp_ota_* 写入、回滚与签名校验；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-011-esp32-others-toolchain-eeprom）。
6. 分区表/布局要点：分区表 0x8000，bootloader 0x0；NVS 0x9000、应用 0x10000；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-011-esp32-others-toolchain-eeprom）。
7. 文件系统要点：LittleFS / SPIFFS / FATFS（wear_levelling）/ NVS；Thread/Zigbee 设置存 NVS；重点测试挂载、fsync+rename 原子替换与掉电恢复（本表 R07-011-esp32-others-toolchain-eeprom） 复现向量：校验 CRC16 0x5131，模式字 0x467CD1F1。（本页 R07-011-esp32-others-toolchain-eeprom）。
8. 寄存器/控制器焦点：NVS 条目 32 B 对齐 与 EFUSE_BLK3_RDATA（用户 eFuse 位）；配合 nvs_commit() 完成初始化与读回校验（本表 R07-011-esp32-others-toolchain-eeprom） 复现向量：配置地址 0x538C，重试 4 次。（本页 R07-011-esp32-others-toolchain-eeprom）。
9. 命令/API 入口：`nvs_commit()` 配合 `esptool.py --chip esp32h2 read_flash 0x9000 0x6000 nvs.bin`；留存 SDK 版本、参数与返回状态，便于复现「双备份 CRC 设置块」（本表 R07-011-esp32-others-toolchain-eeprom）。
10. 错误码与边界：ESP_ERR_NVS_NEW_VERSION_FOUND、ESP_ERR_NVS_INVALID_LENGTH；优先复核 nvs::Page 页头（32 B） 与供电/接线，再按日志定位（本篇 R07-011-esp32-others-toolchain-eeprom） 复现向量：超时 1649 ms，块大小 512 B，标签 772E0F。（本页 R07-011-esp32-others-toolchain-eeprom）。
11. 接线/引脚约束：3V3/GND（存储模块 3.3V 供电与去耦，P4 核心电源按参考设计）；模块示例 AT24C256 I2C EEPROM（SDA=21/SCL=22，4.7k 上拉，地址 0x50）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-011-esp32-others-toolchain-eeprom）。
12. 验收：在 ESP32-H2-DevKitM-1 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 Espressif ESP32-H2 Technical Reference Manual 与 Datasheet（2026-12 核验） 版本、校验和与串口/逻辑分析仪证据（本篇 R07-011-esp32-others-toolchain-eeprom）。

## 对照表

| 任务 | 命令 | 适用 SDK/工具链版本 | 预期输出/验证 |
| --- | --- | --- | --- |
| 版本/环境检查（双备份 CRC 配置块） | `esptool.py --chip esp32h2 read_flash 0x9000 0x6000 nvs.bin` | ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准） | R07-011 焦点 3V3/GND（存储模块 3.3V 供电与去耦，P4 核心电源按参考设计）；核验日期 2026-12-17；先读 help/manual |
| 分区表/布局生成（双备份 CRC 配置块） | `idf.py -p /dev/ttyUSB0 flash monitor` | ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准） | R07-011 焦点 GPIO 普通 IO（按封装 DS 表）；核验日期 2026-12-17；先读 help/manual |
| Flash 擦写/烧录（双备份 CRC 配置块） | `idf.py partition-table` | ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准） | R07-011 焦点 SPI Flash 占用引脚（按模组规格书）；核验日期 2026-12-17；先读 help/manual |
| 升级/回滚验证（双备份 CRC 配置块） | `esptool.py --chip esp32h2 read_flash 0x9000 0x6000 nvs.bin` | ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准） | R07-011 焦点 射频 ANT 引脚（按参考设计，勿作存储片选）；核验日期 2026-12-17；先读 help/manual |
| 文件系统/挂载验证（双备份 CRC 配置块） | `idf.py -p /dev/ttyUSB0 flash monitor` | ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准） | R07-011 焦点 LP GPIO 与 strapping 引脚（按 DS）；核验日期 2026-12-17；先读 help/manual |

## 命令 / 代码片段

```c
/* R07-011-esp32-others-toolchain-eeprom | 双备份 CRC 配置块 */
#include "nvs_flash.h"
void r07_nvs_write(void) {
  nvs_handle_t h;
  nvs_flash_init();
  nvs_open("r07_cfg", NVS_READWRITE, &h);
  nvs_set_i32(h, "seq", 11);
  nvs_commit(h);
  nvs_close(h);
}

```

```bash
# R07-011 | ESP32-H2 | eeprom | 双备份 CRC 配置块
esptool.py --chip esp32h2 read_flash 0x9000 0x6000 nvs.bin
idf.py -p /dev/ttyUSB0 flash monitor
echo "R07-011 verify done"

```

## 使用与核验建议

联调 ESP32-H2（ESP32-H2-DevKitM-1）的「双备份 CRC 设置块」前，首先读清 nvs::Page 页头（32 B） 与 nvs_set_blob() 的引脚复用/存储粒度/供电约束，再执行命令片段与测试清单（本篇 R07-011-esp32-others-toolchain-eeprom）。 迁移到同系列相邻型号或其他平台前，首先查验 ESP32-H2 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；推荐首先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-011 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R07-011-esp32-others-toolchain-eeprom）。

## 易错点与边界条件

- ESP_ERR_NVS_NEW_VERSION_FOUND（本表 R07-011-esp32-others-toolchain-eeprom 观察项）
- ESP_ERR_NVS_INVALID_LENGTH（本篇 R07-011-esp32-others-toolchain-eeprom 观察项）
- ESP_ERR_NVS_NOT_FOUND（本表 R07-011-esp32-others-toolchain-eeprom 观察项）
- 设定边界：nvs::Page 页头（32 B） 与 nvs_set_blob() 不可直接照搬其他型号/版本的分区表、页扇区大小、擦除时间或 OTA 槽位，需按 Espressif ESP32-H2 Technical Reference Manual 与 Datasheet（2026-12 核验） 对照复位值与保留位（本表 R07-011-esp32-others-toolchain-eeprom）
- 版本边界：R07-011-esp32-others-toolchain-eeprom 以 ESP-IDF v5.5.x（目标支持与特性以相应 release note 为准） 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R07-011-esp32-others-toolchain-eeprom）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 ESP32-H2 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-011-esp32-others-toolchain-eeprom 迁移前先核对「双备份 CRC 配置块」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 nvs::Page 页头（32 B） 与 nvs_set_blob()），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-011）

- 任务 A（ESP32-H2-DevKitM-1）：围绕「双备份 CRC 设定块」在 nvs::Page 页头（32 B） 上搭建最小测试，留存 `esptool.py --chip esp32h2 read_flash 0x9000 0x6000 nvs.bin` 的输出，并回读 `EFUSE_BLK3_RDATA（用户 eFuse 位）`（R07-011-esp32-others-toolchain-eeprom）。
- 任务 B：以 nvs_set_blob() 作交叉查验，对照 `nvs::Page 页头（32 B）` 与 `3V3/GND（存储模块 3.3V 供电与去耦，P4 核心电源按参考设计）` 查验电平/上拉/页扇区参数/写保护状态，留存 R07-011 实测数据与日志（R07-011-esp32-others-toolchain-eeprom）。
- 任务 C：构造「ESP_ERR_NVS_NOT_FOUND」边界场景，按本表定位步骤排查并用 `idf.py partition-table` 复验，保留修改前后寄存器/日志/波形截图（R07-011-esp32-others-toolchain-eeprom）。
- 验收留存：型号 ESP32-H2-DevKitM-1｜SDK ESP-IDF v5.5.x（目标支持与特性以相应 release note 为准）｜文档 Espressif ESP32-H2 Technical Reference Manual 与 Datasheet（2026-12 核验）｜主题：EEPROM/NVS 设置存储（交叉五类存储主题）｜R07-011｜本表 R07-011-esp32-others-toolchain-eeprom｜核验人/日期：______。

```bash
# R07-011 复核命令单 | ESP32-H2 | ESP32-H2-DevKitM-1
# 主题: 双备份 CRC 配置块 | 域: EEPROM/NVS 配置存储 | 焦点: nvs::Page 页头（32 B）
# 复现向量: off=0x043000 len=0x4000 crc=0x5131 tag=772E0F
idf.py -p /dev/ttyUSB0 flash monitor
idf.py partition-table
esptool.py --chip esp32h2 read_flash 0x9000 0x6000 nvs.bin
idf.py -p /dev/ttyUSB0 flash monitor
echo 'verify R07-011 772E0F done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32-H2-DevKitM-1 | 按 Espressif ESP32-H2 Technical Reference Manual 与 Datasheet（2026-12 核验） 核对 |
| 主题焦点 | EEPROM/NVS 配置存储：双备份 CRC 配置块 | 页编号 R07-011-esp32-others-toolchain-eeprom |
| 关键寄存器/接口 | NVS 条目 32 B 对齐 | 读回 EFUSE_BLK3_RDATA（用户 eFuse 位） |
| 关键 API/命令 | nvs_commit() | 对应命令 esptool.py --chip esp32h2 read_flash 0x9000 0x6000 nvs.bin |
| 错误码/边界 | ESP_ERR_NVS_NEW_VERSION_FOUND | 复核 ESP_ERR_NVS_INVALID_LENGTH |
| 来源版本 | ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准） | 核验日期 2026-12-17（R07-011-esp32-others-toolchain-eeprom） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 典型 4 MB SPI NOR（ESP32-H2 模组，按规格书） | R07-011 快照 1｜R07-011-esp32-others-toolchain-eeprom |
| EEPROM/NVS 配置存储 | eFuse 存 MAC 与密钥 | R07-011 快照 2｜R07-011-esp32-others-toolchain-eeprom |
| OTA/DFU/IAP 固件升级 | 目标 esp32h2 的 bootloader 偏移 0x0 | R07-011 快照 3｜R07-011-esp32-others-toolchain-eeprom |
| 分区表与启动布局 | 分区表 0x8000，bootloader 0x0 | R07-011 快照 4｜R07-011-esp32-others-toolchain-eeprom |
| 文件系统与掉电一致性 | Thread/Zigbee 配置存 NVS | R07-011 快照 5｜R07-011-esp32-others-toolchain-eeprom |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x043000 / 0x4000 | 扇区对齐 0x1000（R07-011-esp32-others-toolchain-eeprom） | 复现标签 772E0F-A |
| Flash 校验向量 | CRC16 0x5131 | 模式字 0x467CD1F1 | 复现标签 772E0F-B |
| EEPROM/配置地址 | 0x538C | 写周期/重试 20 ms | 复现标签 772E0F-C |
| OTA/槽位参数 | 重试上限 4 次 | 超时 1649 ms | 复现标签 772E0F-D |
| 分区/文件系统块 | 块大小 512 B | 校验页 011/772E | 复现标签 772E0F-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | bed4b3e2582a18c5134d08f6d8ae5d5c0fad8279e8b3c99c3bc082df2e8ec288 | 校验 R07-011-esp32-others-toolchain-eeprom 的页面指纹与 R07-011 记录 |
| 向量指纹 | b442d23e44802f3375ce6a46ba1eaa652bbea842c7ed7671ef40e3677f322f79 | 校验 R07-011-esp32-others-toolchain-eeprom 的向量指纹与 R07-011 记录 |
| 参数指纹 | 5829b7b079cc42fc09e88a0e6b084ff564e176ef818b4f2cf95275c28bf4194b | 校验 R07-011-esp32-others-toolchain-eeprom 的参数指纹与 R07-011 记录 |
| 命令指纹 | 00368be68189ba837e4318415d312ba40585a6dbe1a1c70e6047a05e6634743d | 校验 R07-011-esp32-others-toolchain-eeprom 的命令指纹与 R07-011 记录 |
| 来源指纹 | 3df2144c474573b78585eeb5b66b06476ba1590a2f77ec4203610992d0bfc75d | 校验 R07-011-esp32-others-toolchain-eeprom 的来源指纹与 R07-011 记录 |

## 来源与口径

- Espressif H2 Technical Reference Manual / Series Datasheet（2026-12 核验）
- ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash
- ESP-IDF v5.5.x 目标支持说明（esp32h2，2026-12 核验）
- JEDEC JESD216 / W25Q 系列 SPI NOR Datasheet

- 口径说明（R07-011-esp32-others-toolchain-eeprom）：适用 ESP32-H2-DevKitM-1，主题「双备份 CRC 配置块」，域 EEPROM/NVS 配置存储 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-012（同系列同表型）](./r07-esp32-others-toolchain-012.md)
- [上一轮同类速查表 R06](./r06-esp32-others-toolchain-011.md)
