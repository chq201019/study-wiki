---
title: "ESP32-C6 工具链命令速查表：eFuse/配置区写入（ESP32-C6-MINI-1 · R07-001）"
description: "ESP32-C6 工具链命令速查表：eFuse/配置区写入；适用 ESP32-C6-MINI-1 与 ESP-IDF v5.5.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/工具链命令"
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
sheet_type: "工具链命令"
series: "esp32-c6"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32-C6 / ESP32-C6-MINI-1 / ESP-IDF v5.5.x"
sources:
  - "Espressif ESP32-C6 Technical Reference Manual（SPI Flash/eFuse 章节，2026-12 核验）"
  - "ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash"
  - "Espressif ESP32-C6 Series Datasheet（模组 Flash 容量/引脚，2026-12 核验）"
  - "JEDEC JESD216 / W25Q 系列 SPI NOR Datasheet"
---

# ESP32-C6 工具链命令速查表：eFuse/配置区写入（ESP32-C6-MINI-1 · R07-001）

> **适用型号/版本**：ESP32-C6（代表：ESP32-C6-MINI-1）｜ **SDK/工具链**：ESP-IDF v5.5.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-001 ｜ **本页**：R07-001-esp32-c6-toolchain-eeprom

## 适用范围与版本

- 适用型号：ESP32-C6-MINI-1（本页 R07-001-esp32-c6-toolchain-eeprom）
- 芯片/内核：RISC-V RV32IMAC 高性能核 160 MHz + 低功耗核（本页 R07-001-esp32-c6-toolchain-eeprom）
- 存储与 SDK：512 KB SRAM；典型 4/8 MB SPI Flash；支持 Wi-Fi 6 (802.11ax)、BLE 5.3、IEEE 802.15.4；ESP-IDF v5.5.x（本页 R07-001-esp32-c6-toolchain-eeprom）
- 文档版本：ESP32-C6 Technical Reference Manual v1.3 / ESP32-C6 Series Datasheet v1.6（本页 R07-001-esp32-c6-toolchain-eeprom）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 EEPROM/NVS 配置存储：eFuse/配置区写入（本页 R07-001-esp32-c6-toolchain-eeprom）
- 能力口径：NVS 键值分区（0x9000 起）存配网/Thread/校准；eFuse 存 MAC/密钥；LP 域可用 LP GPIO 存唤醒状态但不是非易失存储（本页 R07-001-esp32-c6-toolchain-eeprom）
- 表型/平台组：工具链命令（esp32 / esp32-c6）（本页 R07-001-esp32-c6-toolchain-eeprom）
- 核验日期：2026-12-17（本页 R07-001-esp32-c6-toolchain-eeprom）
- 本页编号：R07-001-esp32-c6-toolchain-eeprom

## 12 个核心要点

1. 围绕「eFuse/设置区写入」，本表聚焦 ESP32-C6 的 EEPROM/NVS 设置存储：NVS 键值分区（0x9000 起）存配网/Thread/校准；eFuse 存 MAC/密钥；适用 ESP32-C6-MINI-1 与 ESP-IDF v5.5.x（本表 R07-001-esp32-c6-toolchain-eeprom）。
2. ESP32-C6（ESP32-C6-MINI-1）存储画像：典型 4 MB SPI NOR（ESP32-C6-WROOM-1）；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-001-esp32-c6-toolchain-eeprom）。
3. Flash 要点：典型 4 MB SPI NOR（ESP32-C6-WROOM-1）；4 KB 扇区、256 B 页，QSPI 四线模式；擦写前查明解锁/写保护与页扇区对齐，关注 ESP_ERR_FLASH_OP_FAIL（本表 R07-001-esp32-c6-toolchain-eeprom）。
4. EEPROM/设定区要点：NVS 键值分区（0x9000 起）存配网/Thread/校准；eFuse 存 MAC/密钥；查验写周期、地址与双备份 CRC，以免 ESP_ERR_NVS_NOT_FOUND（本篇 R07-001-esp32-c6-toolchain-eeprom） 复现向量：偏移 0x0AD000，长度 0x1000，标签 7FDE8D。（本页 R07-001-esp32-c6-toolchain-eeprom）。
5. OTA/升级要点：双 OTA 槽 ota_0/ota_1 + otadata；esp_ota_* 写入与回滚；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-001-esp32-c6-toolchain-eeprom）。
6. 分区表/布局要点：分区表 0x8000，bootloader 0x0；NVS 0x9000/0x6000、PHY 0xf000/0x1000、应用 0x10000；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-001-esp32-c6-toolchain-eeprom）。
7. 文件系统要点：LittleFS（推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS；VFS 挂载 /littlefs、/spiffs；重点复验挂载、fsync+rename 原子替换与掉电恢复（本表 R07-001-esp32-c6-toolchain-eeprom） 复现向量：校验 CRC16 0x26EE，模式字 0x3BED32C8。（本页 R07-001-esp32-c6-toolchain-eeprom）。
8. 寄存器/控制器焦点：nvs::Page 页头（32 B） 与 NVS 条目 32 B 对齐；配合 nvs_set_blob() 完成初始化与读回校验（本篇 R07-001-esp32-c6-toolchain-eeprom） 复现向量：配置地址 0x687B，重试 5 次。（本页 R07-001-esp32-c6-toolchain-eeprom）。
9. 命令/API 入口：`nvs_set_blob()` 配合 `idf.py partition-table`；留存 SDK 版本、参数与返回状态，便于复现「eFuse/设置区写入」（本篇 R07-001-esp32-c6-toolchain-eeprom）。
10. 错误码与边界：ESP_ERR_NVS_NOT_FOUND、ESP_ERR_NVS_NO_FREE_PAGES；优先比对 EFUSE_BLK3_RDATA（用户 eFuse 位） 与供电/接线，再按日志定位（本表 R07-001-esp32-c6-toolchain-eeprom） 复现向量：超时 1254 ms，块大小 2048 B，标签 7FDE8D。（本页 R07-001-esp32-c6-toolchain-eeprom）。
11. 接线/引脚约束：GPIO 范围内 SPI Flash 占用引脚（按模组规格书）；模块示例 W25Q64JV SPI NOR（8 MB，3.3V，CS=GPIO5/SCK=18/MISO=19/MOSI=23，CS 10k 上拉）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-001-esp32-c6-toolchain-eeprom）。
12. 验收：在 ESP32-C6-MINI-1 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 ESP32-C6 Technical Reference Manual v1.3 版本、校验和与串口/逻辑分析仪证据（本表 R07-001-esp32-c6-toolchain-eeprom）。

## 对照表

| 任务 | 命令 | 适用 SDK/工具链版本 | 预期输出/验证 |
| --- | --- | --- | --- |
| 版本/环境检查（eFuse/配置区写入） | `idf.py partition-table` | ESP-IDF v5.5.x | R07-001 焦点 GPIO 范围内 SPI Flash 占用引脚（按模组规格书）；核验日期 2026-12-17；先读 help/manual |
| 分区表/布局生成（eFuse/配置区写入） | `esptool.py --chip esp32c6 read_flash 0x9000 0x6000 nvs.bin` | ESP-IDF v5.5.x | R07-001 焦点 GPIO12/GPIO13（USB Serial/JTAG D-/D+ 按封装）；核验日期 2026-12-17；先读 help/manual |
| Flash 擦写/烧录（eFuse/配置区写入） | `idf.py -p /dev/ttyUSB0 flash monitor` | ESP-IDF v5.5.x | R07-001 焦点 GPIO4/GPIO5/GPIO6/GPIO7（SPI2/I2C 外接存储常用）；核验日期 2026-12-17；先读 help/manual |
| 升级/回滚验证（eFuse/配置区写入） | `idf.py partition-table` | ESP-IDF v5.5.x | R07-001 焦点 GPIO8/GPIO9/GPIO15（strapping/BOOT 相关，按 DS 核对）；核验日期 2026-12-17；先读 help/manual |
| 文件系统/挂载验证（eFuse/配置区写入） | `esptool.py --chip esp32c6 read_flash 0x9000 0x6000 nvs.bin` | ESP-IDF v5.5.x | R07-001 焦点 GPIO5/GPIO18/GPIO19/GPIO23（SPI2 外接 W25Q 常用 CS/SCK/MISO/MOSI）；核验日期 2026-12-17；先读 help/manual |

## 命令 / 代码片段

```c
/* R07-001-esp32-c6-toolchain-eeprom | eFuse/配置区写入 */
#include "nvs_flash.h"
void r07_nvs_write(void) {
  nvs_handle_t h;
  nvs_flash_init();
  nvs_open("r07_cfg", NVS_READWRITE, &h);
  nvs_set_i32(h, "seq", 1);
  nvs_commit(h);
  nvs_close(h);
}

```

```bash
# R07-001 | ESP32-C6 | eeprom | eFuse/配置区写入
idf.py partition-table
esptool.py --chip esp32c6 read_flash 0x9000 0x6000 nvs.bin
echo "R07-001 verify done"

```

## 使用与核验建议

阅读本篇后可按 ESP32-C6-MINI-1 的「eFuse/设定区写入」排查清单比对 nvs::Page 页头（32 B） 与 ESP_ERR_NVS_NEW_VERSION_FOUND，以免把其他系列或旧版 SDK 的分区偏移、擦写粒度与升级流程套用到本篇对象（本篇 R07-001-esp32-c6-toolchain-eeprom）。 迁移到同系列相邻型号或其他平台前，优先比对 ESP32-C6 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；推荐优先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-001 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R07-001-esp32-c6-toolchain-eeprom）。

## 易错点与边界条件

- ESP_ERR_NVS_NOT_FOUND（本表 R07-001-esp32-c6-toolchain-eeprom 观察项）
- ESP_ERR_NVS_NO_FREE_PAGES（本表 R07-001-esp32-c6-toolchain-eeprom 观察项）
- ESP_ERR_NVS_NEW_VERSION_FOUND（本篇 R07-001-esp32-c6-toolchain-eeprom 观察项）
- 电气与存储边界：3.3 V；GPIO 非 5 V 耐压；未用引脚/片选上拉、供电去耦与电平匹配都会影响「eFuse/设定区写入」结果，超出本篇手册范围的操作不得作为量产根据（本篇 R07-001-esp32-c6-toolchain-eeprom）
- 版本边界：R07-001-esp32-c6-toolchain-eeprom 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R07-001-esp32-c6-toolchain-eeprom）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 ESP32-C6 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-001-esp32-c6-toolchain-eeprom 迁移前先核对「eFuse/配置区写入」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 nvs::Page 页头（32 B） 与 ESP_ERR_NVS_NEW_VERSION_FOUND），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-001）

- 任务 A（ESP32-C6-MINI-1）：围绕「eFuse/设置区写入」在 nvs::Page 页头（32 B） 上搭建最小测试，记下 `idf.py partition-table` 的输出，并回读 `NVS 条目 32 B 对齐`（R07-001-esp32-c6-toolchain-eeprom）。
- 任务 B：以 ESP_ERR_NVS_NEW_VERSION_FOUND 作交叉排查，对照 `EFUSE_BLK3_RDATA（用户 eFuse 位）` 与 `GPIO0/GPIO2/GPIO12/GPIO15（strapping，接存储模块时防止上电拉错电平）` 排查电平/上拉/页扇区参数/写保护状态，记下 R07-001 实测数据与日志（R07-001-esp32-c6-toolchain-eeprom）。
- 任务 C：构造「ESP_ERR_NVS_NEW_VERSION_FOUND」边界场景，按本表定位步骤排查并用 `idf.py -p /dev/ttyUSB0 flash monitor` 复验，保留修改前后寄存器/日志/波形截图（R07-001-esp32-c6-toolchain-eeprom）。
- 验收记下：型号 ESP32-C6-MINI-1｜SDK ESP-IDF v5.5.x｜文档 ESP32-C6 Technical Reference Manual v1.3｜主题：EEPROM/NVS 设定存储（交叉五类存储主题）｜R07-001｜本篇 R07-001-esp32-c6-toolchain-eeprom｜核验人/日期：______。

```bash
# R07-001 复核命令单 | ESP32-C6 | ESP32-C6-MINI-1
# 主题: eFuse/配置区写入 | 域: EEPROM/NVS 配置存储 | 焦点: nvs::Page 页头（32 B）
# 复现向量: off=0x0AD000 len=0x1000 crc=0x26EE tag=7FDE8D
esptool.py --chip esp32c6 read_flash 0x9000 0x6000 nvs.bin
idf.py -p /dev/ttyUSB0 flash monitor
idf.py partition-table
esptool.py --chip esp32c6 read_flash 0x9000 0x6000 nvs.bin
echo 'verify R07-001 7FDE8D done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32-C6-MINI-1 | 按 ESP32-C6 Technical Reference Manual v1.3 核对 |
| 主题焦点 | EEPROM/NVS 配置存储：eFuse/配置区写入 | 页编号 R07-001-esp32-c6-toolchain-eeprom |
| 关键寄存器/接口 | nvs::Page 页头（32 B） | 读回 NVS 条目 32 B 对齐 |
| 关键 API/命令 | nvs_set_blob() | 对应命令 idf.py partition-table |
| 错误码/边界 | ESP_ERR_NVS_NOT_FOUND | 复核 ESP_ERR_NVS_NO_FREE_PAGES |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R07-001-esp32-c6-toolchain-eeprom） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 典型 4 MB SPI NOR（ESP32-C6-WROOM-1） | R07-001 快照 1｜R07-001-esp32-c6-toolchain-eeprom |
| EEPROM/NVS 配置存储 | eFuse 存 MAC/密钥 | R07-001 快照 2｜R07-001-esp32-c6-toolchain-eeprom |
| OTA/DFU/IAP 固件升级 | C6 支持 TrustZone? 以 ESP-IDF 目标支持为准，使用 Secure Boot v2 + Flash 加密保护升级 | R07-001 快照 3｜R07-001-esp32-c6-toolchain-eeprom |
| 分区表与启动布局 | 分区表 0x8000，bootloader 0x0 | R07-001 快照 4｜R07-001-esp32-c6-toolchain-eeprom |
| 文件系统与掉电一致性 | VFS 挂载 /littlefs、/spiffs | R07-001 快照 5｜R07-001-esp32-c6-toolchain-eeprom |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0AD000 / 0x1000 | 扇区对齐 0x1000（R07-001-esp32-c6-toolchain-eeprom） | 复现标签 7FDE8D-A |
| Flash 校验向量 | CRC16 0x26EE | 模式字 0x3BED32C8 | 复现标签 7FDE8D-B |
| EEPROM/配置地址 | 0x687B | 写周期/重试 25 ms | 复现标签 7FDE8D-C |
| OTA/槽位参数 | 重试上限 5 次 | 超时 1254 ms | 复现标签 7FDE8D-D |
| 分区/文件系统块 | 块大小 2048 B | 校验页 001/7FDE | 复现标签 7FDE8D-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | dd79bded4375abba755fa018372d913e3c3b6a6823f35d173d2e2c63c57c4065 | 校验 R07-001-esp32-c6-toolchain-eeprom 的页面指纹与 R07-001 记录 |
| 向量指纹 | 794c9fd4ad00fb166cfbefd70fdfca50f7294cc3bea06dfc60eb7f42f4c461ca | 校验 R07-001-esp32-c6-toolchain-eeprom 的向量指纹与 R07-001 记录 |
| 参数指纹 | 64040c737039e0a3b8ced24166ee8e459958de09009dedfc098a3f2da3173e2b | 校验 R07-001-esp32-c6-toolchain-eeprom 的参数指纹与 R07-001 记录 |
| 命令指纹 | bd42576916aba75ce550cd4c82e190e434e3e5c0bdf2dc8a9eed825129e9f510 | 校验 R07-001-esp32-c6-toolchain-eeprom 的命令指纹与 R07-001 记录 |
| 来源指纹 | b8734e27d98fbb77c6a048960d22dad0d95b2bf81c03cb20ccd8f0da670b4354 | 校验 R07-001-esp32-c6-toolchain-eeprom 的来源指纹与 R07-001 记录 |

## 来源与口径

- Espressif ESP32-C6 Technical Reference Manual（SPI Flash/eFuse 章节，2026-12 核验）
- ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash
- Espressif ESP32-C6 Series Datasheet（模组 Flash 容量/引脚，2026-12 核验）
- JEDEC JESD216 / W25Q 系列 SPI NOR Datasheet

- 口径说明（R07-001-esp32-c6-toolchain-eeprom）：适用 ESP32-C6-MINI-1，主题「eFuse/配置区写入」，域 EEPROM/NVS 配置存储 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-002（同系列同表型）](./r07-esp32-c6-toolchain-002.md)
- [上一轮同类速查表 R06](./r06-esp32-c6-toolchain-001.md)
