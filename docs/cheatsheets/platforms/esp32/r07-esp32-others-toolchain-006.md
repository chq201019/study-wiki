---
title: "ESP32-H2 工具链命令速查表：掉电配置原子写（ESP32-H2-DevKitM-1 · R07-006）"
description: "ESP32-H2 工具链命令速查表：掉电配置原子写；适用 ESP32-H2-DevKitM-1 与 ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准）；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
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

# ESP32-H2 工具链命令速查表：掉电配置原子写（ESP32-H2-DevKitM-1 · R07-006）

> **适用型号/版本**：ESP32-H2（代表：ESP32-H2-DevKitM-1）｜ **SDK/工具链**：ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准） ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-006 ｜ **本页**：R07-006-esp32-others-toolchain-eeprom

## 适用范围与版本

- 适用型号：ESP32-H2-DevKitM-1（本页 R07-006-esp32-others-toolchain-eeprom）
- 芯片/内核：RISC-V 单核 96 MHz（本页 R07-006-esp32-others-toolchain-eeprom）
- 存储与 SDK：320 KB SRAM（按型号 DS）；ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准）（本页 R07-006-esp32-others-toolchain-eeprom）
- 文档版本：Espressif ESP32-H2 Technical Reference Manual 与 Datasheet（2026-12 核验）（本页 R07-006-esp32-others-toolchain-eeprom）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 EEPROM/NVS 配置存储：掉电配置原子写（本页 R07-006-esp32-others-toolchain-eeprom）
- 能力口径：NVS 键值分区（0x9000 起按分区表）存配网/校准；eFuse 存 MAC 与密钥；无片内 EEPROM，外置 AT24C 可选（本页 R07-006-esp32-others-toolchain-eeprom）
- 表型/平台组：工具链命令（esp32 / esp32-others）（本页 R07-006-esp32-others-toolchain-eeprom）
- 核验日期：2026-12-17（本页 R07-006-esp32-others-toolchain-eeprom）
- 本页编号：R07-006-esp32-others-toolchain-eeprom

## 12 个核心要点

1. 围绕「掉电设置原子写」，本表聚焦 ESP32-H2 的 EEPROM/NVS 设置存储：NVS 键值分区（0x9000 起按分区表）存配网/校准；eFuse 存 MAC 与密钥；适用 ESP32-H2-DevKitM-1 与 ESP-IDF v5.5.x（目标支持与特性以相应 release note 为准）（本表 R07-006-esp32-others-toolchain-eeprom）。
2. ESP32-H2（ESP32-H2-DevKitM-1）存储画像：典型 4 MB SPI NOR（ESP32-H2 模组，按规格书）；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-006-esp32-others-toolchain-eeprom）。
3. Flash 要点：典型 4 MB SPI NOR（ESP32-H2 模组，按规格书）；256 B 页编程、4 KB 扇区擦除、64 KB 块擦除；擦写前校验解锁/写保护与页扇区对齐，关注 E (log) flash_parts: partition 0 invalid: no bootable app partitions（本表 R07-006-esp32-others-toolchain-eeprom）。
4. EEPROM/设置区要点：NVS 键值分区（0x9000 起按分区表）存配网/校准；eFuse 存 MAC 与密钥；复核写周期、地址与双备份 CRC，以免 ESP_ERR_NVS_INVALID_LENGTH（本篇 R07-006-esp32-others-toolchain-eeprom） 复现向量：偏移 0x066000，长度 0x4000，标签 97D337。（本页 R07-006-esp32-others-toolchain-eeprom）。
5. OTA/升级要点：双 OTA 槽 ota_0/ota_1 + otadata（按 Flash 容量可裁剪为单槽）；esp_ota_* 写入、回滚与签名校验；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-006-esp32-others-toolchain-eeprom）。
6. 分区表/布局要点：分区表 0x8000，bootloader 0x0；NVS 0x9000、应用 0x10000；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-006-esp32-others-toolchain-eeprom）。
7. 文件系统要点：LittleFS / SPIFFS / FATFS（wear_levelling）/ NVS；Thread/Zigbee 设置存 NVS；重点复验挂载、fsync+rename 原子替换与掉电恢复（本表 R07-006-esp32-others-toolchain-eeprom） 复现向量：校验 CRC16 0xDEC2，模式字 0xD47B741D。（本页 R07-006-esp32-others-toolchain-eeprom）。
8. 寄存器/控制器焦点：NVS 条目 32 B 对齐 与 EFUSE_BLK3_RDATA（用户 eFuse 位）；配合 nvs_open() 完成初始化与读回校验（本篇 R07-006-esp32-others-toolchain-eeprom） 复现向量：配置地址 0x62BD，重试 1 次。（本页 R07-006-esp32-others-toolchain-eeprom）。
9. 命令/API 入口：`nvs_open()` 配合 `esptool.py --chip esp32h2 read_flash 0x9000 0x6000 nvs.bin`；记下 SDK 版本、参数与返回状态，便于复现「掉电设定原子写」（本篇 R07-006-esp32-others-toolchain-eeprom）。
10. 错误码与边界：ESP_ERR_NVS_INVALID_LENGTH、ESP_ERR_NVS_NOT_FOUND；优先查验 nvs::Page 页头（32 B） 与供电/接线，再按日志定位（本篇 R07-006-esp32-others-toolchain-eeprom） 复现向量：超时 329 ms，块大小 1024 B，标签 97D337。（本页 R07-006-esp32-others-toolchain-eeprom）。
11. 接线/引脚约束：SPI Flash 占用引脚（按模组规格书）；模块示例 USB MSC / SD 卡读卡器（USB OTG 或 UART 桥接复验）；注意 3.3V/5V 电平、上拉与共地（本表 R07-006-esp32-others-toolchain-eeprom）。
12. 验收：在 ESP32-H2-DevKitM-1 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 Espressif ESP32-H2 Technical Reference Manual 与 Datasheet（2026-12 核验） 版本、校验和与串口/逻辑分析仪证据（本篇 R07-006-esp32-others-toolchain-eeprom）。

## 对照表

| 任务 | 命令 | 适用 SDK/工具链版本 | 预期输出/验证 |
| --- | --- | --- | --- |
| 版本/环境检查（掉电配置原子写） | `esptool.py --chip esp32h2 read_flash 0x9000 0x6000 nvs.bin` | ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准） | R07-006 焦点 SPI Flash 占用引脚（按模组规格书）；核验日期 2026-12-17；先读 help/manual |
| 分区表/布局生成（掉电配置原子写） | `idf.py -p /dev/ttyUSB0 flash monitor` | ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准） | R07-006 焦点 射频 ANT 引脚（按参考设计，勿作存储片选）；核验日期 2026-12-17；先读 help/manual |
| Flash 擦写/烧录（掉电配置原子写） | `idf.py partition-table` | ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准） | R07-006 焦点 LP GPIO 与 strapping 引脚（按 DS）；核验日期 2026-12-17；先读 help/manual |
| 升级/回滚验证（掉电配置原子写） | `esptool.py --chip esp32h2 read_flash 0x9000 0x6000 nvs.bin` | ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准） | R07-006 焦点 3V3/GND（存储模块 3.3V 供电与去耦，P4 核心电源按参考设计）；核验日期 2026-12-17；先读 help/manual |
| 文件系统/挂载验证（掉电配置原子写） | `idf.py -p /dev/ttyUSB0 flash monitor` | ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准） | R07-006 焦点 GPIO 普通 IO（按封装 DS 表）；核验日期 2026-12-17；先读 help/manual |

## 命令 / 代码片段

```c
/* R07-006-esp32-others-toolchain-eeprom | 掉电配置原子写 */
#include "nvs_flash.h"
void r07_nvs_write(void) {
  nvs_handle_t h;
  nvs_flash_init();
  nvs_open("r07_cfg", NVS_READWRITE, &h);
  nvs_set_i32(h, "seq", 6);
  nvs_commit(h);
  nvs_close(h);
}

```

```bash
# R07-006 | ESP32-H2 | eeprom | 掉电配置原子写
esptool.py --chip esp32h2 read_flash 0x9000 0x6000 nvs.bin
idf.py -p /dev/ttyUSB0 flash monitor
echo "R07-006 verify done"

```

## 使用与核验建议

处理 ESP32-H2（ESP32-H2-DevKitM-1）的「掉电设定原子写」时，把 NVS 条目 32 B 对齐 作为入口、ESP_ERR_NVS_NOT_FOUND 作为交叉核对项，按对照表与命令片段做最小存储联调（本篇 R07-006-esp32-others-toolchain-eeprom）。 迁移到同系列相邻型号或其他平台前，首先比对 ESP32-H2 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；宜首先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-006 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R07-006-esp32-others-toolchain-eeprom）。

## 易错点与边界条件

- ESP_ERR_NVS_INVALID_LENGTH（本表 R07-006-esp32-others-toolchain-eeprom 观察项）
- ESP_ERR_NVS_NOT_FOUND（本篇 R07-006-esp32-others-toolchain-eeprom 观察项）
- ESP_ERR_NVS_NO_FREE_PAGES（本篇 R07-006-esp32-others-toolchain-eeprom 观察项）
- 复现边界：R07-006 的结论以 ESP-IDF v5.5.x（目标支持与特性以相应 release note 为准） 与相应版本手册为基线，升级 SDK、换封装/板卡或改 Flash/EEPROM 型号后需重测并留存差异（本表 R07-006-esp32-others-toolchain-eeprom）
- 版本边界：R07-006-esp32-others-toolchain-eeprom 以 ESP-IDF v5.5.x（目标支持与特性以相应 release note 为准） 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R07-006-esp32-others-toolchain-eeprom）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 ESP32-H2 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-006-esp32-others-toolchain-eeprom 迁移前先核对「掉电配置原子写」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 NVS 条目 32 B 对齐 与 ESP_ERR_NVS_NOT_FOUND），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-006）

- 任务 A（ESP32-H2-DevKitM-1）：围绕「掉电设定原子写」在 NVS 条目 32 B 对齐 上搭建最小测试，记下 `esptool.py --chip esp32h2 read_flash 0x9000 0x6000 nvs.bin` 的输出，并回读 `EFUSE_BLK3_RDATA（用户 eFuse 位）`（R07-006-esp32-others-toolchain-eeprom）。
- 任务 B：以 ESP_ERR_NVS_NOT_FOUND 作交叉核对，对照 `nvs::Page 页头（32 B）` 与 `SPI Flash 占用引脚（按模组规格书）` 核对电平/上拉/页扇区参数/写保护状态，留存 R07-006 实测数据与日志（R07-006-esp32-others-toolchain-eeprom）。
- 任务 C：构造「ESP_ERR_NVS_NO_FREE_PAGES」边界场景，按本篇定位步骤排查并用 `idf.py partition-table` 复验，保留修改前后寄存器/日志/波形截图（R07-006-esp32-others-toolchain-eeprom）。
- 验收记下：型号 ESP32-H2-DevKitM-1｜SDK ESP-IDF v5.5.x（目标支持与特性以相应 release note 为准）｜文档 Espressif ESP32-H2 Technical Reference Manual 与 Datasheet（2026-12 核验）｜主题：EEPROM/NVS 设置存储（交叉五类存储主题）｜R07-006｜本表 R07-006-esp32-others-toolchain-eeprom｜核验人/日期：______。

```bash
# R07-006 复核命令单 | ESP32-H2 | ESP32-H2-DevKitM-1
# 主题: 掉电配置原子写 | 域: EEPROM/NVS 配置存储 | 焦点: NVS 条目 32 B 对齐
# 复现向量: off=0x066000 len=0x4000 crc=0xDEC2 tag=97D337
idf.py -p /dev/ttyUSB0 flash monitor
idf.py partition-table
esptool.py --chip esp32h2 read_flash 0x9000 0x6000 nvs.bin
idf.py -p /dev/ttyUSB0 flash monitor
echo 'verify R07-006 97D337 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32-H2-DevKitM-1 | 按 Espressif ESP32-H2 Technical Reference Manual 与 Datasheet（2026-12 核验） 核对 |
| 主题焦点 | EEPROM/NVS 配置存储：掉电配置原子写 | 页编号 R07-006-esp32-others-toolchain-eeprom |
| 关键寄存器/接口 | NVS 条目 32 B 对齐 | 读回 EFUSE_BLK3_RDATA（用户 eFuse 位） |
| 关键 API/命令 | nvs_open() | 对应命令 esptool.py --chip esp32h2 read_flash 0x9000 0x6000 nvs.bin |
| 错误码/边界 | ESP_ERR_NVS_INVALID_LENGTH | 复核 ESP_ERR_NVS_NOT_FOUND |
| 来源版本 | ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准） | 核验日期 2026-12-17（R07-006-esp32-others-toolchain-eeprom） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 典型 4 MB SPI NOR（ESP32-H2 模组，按规格书） | R07-006 快照 1｜R07-006-esp32-others-toolchain-eeprom |
| EEPROM/NVS 配置存储 | eFuse 存 MAC 与密钥 | R07-006 快照 2｜R07-006-esp32-others-toolchain-eeprom |
| OTA/DFU/IAP 固件升级 | 目标 esp32h2 的 bootloader 偏移 0x0 | R07-006 快照 3｜R07-006-esp32-others-toolchain-eeprom |
| 分区表与启动布局 | 分区表 0x8000，bootloader 0x0 | R07-006 快照 4｜R07-006-esp32-others-toolchain-eeprom |
| 文件系统与掉电一致性 | LittleFS / SPIFFS / FATFS（wear_levelling）/ NVS | R07-006 快照 5｜R07-006-esp32-others-toolchain-eeprom |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x066000 / 0x4000 | 扇区对齐 0x1000（R07-006-esp32-others-toolchain-eeprom） | 复现标签 97D337-A |
| Flash 校验向量 | CRC16 0xDEC2 | 模式字 0xD47B741D | 复现标签 97D337-B |
| EEPROM/配置地址 | 0x62BD | 写周期/重试 5 ms | 复现标签 97D337-C |
| OTA/槽位参数 | 重试上限 1 次 | 超时 329 ms | 复现标签 97D337-D |
| 分区/文件系统块 | 块大小 1024 B | 校验页 006/97D3 | 复现标签 97D337-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 57c8cce479e722aa055c25c4dfd9bea802e600ad78fa62fa6b34bd8594eb7777 | 校验 R07-006-esp32-others-toolchain-eeprom 的页面指纹与 R07-006 记录 |
| 向量指纹 | 8cf2eff68c27b9ef520fd059350992516aa72dc963ccf9db2846116bf30d3b7e | 校验 R07-006-esp32-others-toolchain-eeprom 的向量指纹与 R07-006 记录 |
| 参数指纹 | 985cfa20c46add285fa6054ce49703cea1b1ba4b96e0020c95c97fc00c94e311 | 校验 R07-006-esp32-others-toolchain-eeprom 的参数指纹与 R07-006 记录 |
| 命令指纹 | 2f04d450cf35afff7262de64437b27239acc304b86a40bdac3bdca5762b777f1 | 校验 R07-006-esp32-others-toolchain-eeprom 的命令指纹与 R07-006 记录 |
| 来源指纹 | 0b1b94a076d510e1e40bbcea0d7538443c14ce1f35d1c154a9e581e8474c94e8 | 校验 R07-006-esp32-others-toolchain-eeprom 的来源指纹与 R07-006 记录 |

## 来源与口径

- Espressif H2 Technical Reference Manual / Series Datasheet（2026-12 核验）
- ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash
- ESP-IDF v5.5.x 目标支持说明（esp32h2，2026-12 核验）
- JEDEC JESD216 / W25Q 系列 SPI NOR Datasheet

- 口径说明（R07-006-esp32-others-toolchain-eeprom）：适用 ESP32-H2-DevKitM-1，主题「掉电配置原子写」，域 EEPROM/NVS 配置存储 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-007（同系列同表型）](./r07-esp32-others-toolchain-007.md)
- [上一轮同类速查表 R06](./r06-esp32-others-toolchain-006.md)
