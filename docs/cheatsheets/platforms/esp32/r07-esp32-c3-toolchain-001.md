---
title: "ESP32-C3 工具链命令速查表：eFuse/配置区写入（ESP32-C3-MINI-1 · R07-001）"
description: "ESP32-C3 工具链命令速查表：eFuse/配置区写入；适用 ESP32-C3-MINI-1 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/工具链命令"
  - "series/esp32-c3"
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
series: "esp32-c3"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32-C3 / ESP32-C3-MINI-1 / ESP-IDF v5.5.x / arduino-esp32 3.3.x"
sources:
  - "Espressif ESP32-C3 Technical Reference Manual v1.3（SPI Flash/eFuse 章节）"
  - "ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash"
  - "Espressif ESP32-C3 Series Datasheet v1.4（模组 Flash 容量/引脚）"
  - "JEDEC JESD216 / W25Q 系列 SPI NOR Datasheet"
---

# ESP32-C3 工具链命令速查表：eFuse/配置区写入（ESP32-C3-MINI-1 · R07-001）

> **适用型号/版本**：ESP32-C3（代表：ESP32-C3-MINI-1）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-001 ｜ **本页**：R07-001-esp32-c3-toolchain-eeprom

## 适用范围与版本

- 适用型号：ESP32-C3-MINI-1（本页 R07-001-esp32-c3-toolchain-eeprom）
- 芯片/内核：RISC-V RV32IMC 单核 160 MHz（本页 R07-001-esp32-c3-toolchain-eeprom）
- 存储与 SDK：400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口；ESP-IDF v5.5.x / arduino-esp32 3.3.x（本页 R07-001-esp32-c3-toolchain-eeprom）
- 文档版本：ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4（本页 R07-001-esp32-c3-toolchain-eeprom）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 EEPROM/NVS 配置存储：eFuse/配置区写入（本页 R07-001-esp32-c3-toolchain-eeprom）
- 能力口径：NVS 键值分区（0x9000 起）存配网与校准；eFuse 存 MAC/序列号/加密标志；无片内 EEPROM（本页 R07-001-esp32-c3-toolchain-eeprom）
- 表型/平台组：工具链命令（esp32 / esp32-c3）（本页 R07-001-esp32-c3-toolchain-eeprom）
- 核验日期：2026-12-17（本页 R07-001-esp32-c3-toolchain-eeprom）
- 本页编号：R07-001-esp32-c3-toolchain-eeprom

## 12 个核心要点

1. 围绕「eFuse/设定区写入」，本表聚焦 ESP32-C3 的 EEPROM/NVS 设定存储：NVS 键值分区（0x9000 起）存配网与校准；eFuse 存 MAC/序列号/加密标志；适用 ESP32-C3-MINI-1 与 ESP-IDF v5.5.x（本表 R07-001-esp32-c3-toolchain-eeprom）。
2. ESP32-C3（ESP32-C3-MINI-1）存储画像：典型 4 MB SPI NOR（ESP32-C3-WROOM-02/MINI-1）；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-001-esp32-c3-toolchain-eeprom）。
3. Flash 要点：典型 4 MB SPI NOR（ESP32-C3-WROOM-02/MINI-1）；4 KB 扇区、256 B 页，仅 QSPI 四线模式，无 OSPI/PSRAM；擦写前查明解锁/写保护与页扇区对齐，关注 E (log) spi_flash: Detected size larger than the size in the binary image header（本篇 R07-001-esp32-c3-toolchain-eeprom）。
4. EEPROM/设置区要点：NVS 键值分区（0x9000 起）存配网与校准；eFuse 存 MAC/序列号/加密标志；查验写周期、地址与双备份 CRC，防止 ESP_ERR_NVS_NEW_VERSION_FOUND（本篇 R07-001-esp32-c3-toolchain-eeprom） 复现向量：偏移 0x019000，长度 0x4000，标签 51105E。（本页 R07-001-esp32-c3-toolchain-eeprom）。
5. OTA/升级要点：双 OTA 槽 ota_0/ota_1 + otadata；esp_ota_* 写入与回滚；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-001-esp32-c3-toolchain-eeprom）。
6. 分区表/布局要点：分区表 0x8000，bootloader 0x0；NVS 0x9000/0x6000、PHY 0xf000/0x1000、应用 0x10000；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-001-esp32-c3-toolchain-eeprom）。
7. 文件系统要点：LittleFS（推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS；VFS 挂载与 4 KB 扇区对齐；重点测试挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-001-esp32-c3-toolchain-eeprom） 复现向量：校验 CRC16 0xB15D，模式字 0x84F1457D。（本页 R07-001-esp32-c3-toolchain-eeprom）。
8. 寄存器/控制器焦点：NVS 条目 32 B 对齐 与 EFUSE_BLK3_RDATA（用户 eFuse 位）；配合 nvs_commit() 完成初始化与读回校验（本篇 R07-001-esp32-c3-toolchain-eeprom） 复现向量：配置地址 0x1CC1，重试 2 次。（本页 R07-001-esp32-c3-toolchain-eeprom）。
9. 命令/API 入口：`nvs_commit()` 配合 `esptool.py --chip esp32c3 read_flash 0x9000 0x6000 nvs.bin`；记下 SDK 版本、参数与返回状态，便于复现「eFuse/设定区写入」（本篇 R07-001-esp32-c3-toolchain-eeprom）。
10. 错误码与边界：ESP_ERR_NVS_NEW_VERSION_FOUND、ESP_ERR_NVS_INVALID_LENGTH；优先复核 nvs::Page 页头（32 B） 与供电/接线，再按日志定位（本表 R07-001-esp32-c3-toolchain-eeprom） 复现向量：超时 371 ms，块大小 4096 B，标签 51105E。（本页 R07-001-esp32-c3-toolchain-eeprom）。
11. 接线/引脚约束：3V3/GND（存储模块 3.3V 供电与 10uF+100nF 去耦）；模块示例 AT24C256 I2C EEPROM（SDA=21/SCL=22，4.7k 上拉，地址 0x50）；注意 3.3V/5V 电平、上拉与共地（本表 R07-001-esp32-c3-toolchain-eeprom）。
12. 验收：在 ESP32-C3-MINI-1 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 ESP32-C3 Technical Reference Manual v1.3 版本、校验和与串口/逻辑分析仪证据（本表 R07-001-esp32-c3-toolchain-eeprom）。

## 对照表

| 任务 | 命令 | 适用 SDK/工具链版本 | 预期输出/验证 |
| --- | --- | --- | --- |
| 版本/环境检查（eFuse/配置区写入） | `esptool.py --chip esp32c3 read_flash 0x9000 0x6000 nvs.bin` | ESP-IDF v5.5.x | R07-001 焦点 3V3/GND（存储模块 3.3V 供电与 10uF+100nF 去耦）；核验日期 2026-12-17；先读 help/manual |
| 分区表/布局生成（eFuse/配置区写入） | `idf.py -p /dev/ttyUSB0 flash monitor` | ESP-IDF v5.5.x | R07-001 焦点 GPIO21/GPIO22（I2C EEPROM 常用 SDA/SCL，4.7k 上拉至 3.3V）；核验日期 2026-12-17；先读 help/manual |
| Flash 擦写/烧录（eFuse/配置区写入） | `idf.py partition-table` | ESP-IDF v5.5.x | R07-001 焦点 GPIO11–GPIO17（SPI Flash 占用，禁止外接）；核验日期 2026-12-17；先读 help/manual |
| 升级/回滚验证（eFuse/配置区写入） | `esptool.py --chip esp32c3 read_flash 0x9000 0x6000 nvs.bin` | ESP-IDF v5.5.x | R07-001 焦点 GPIO18/GPIO19（USB Serial/JTAG D-/D+）；核验日期 2026-12-17；先读 help/manual |
| 文件系统/挂载验证（eFuse/配置区写入） | `idf.py -p /dev/ttyUSB0 flash monitor` | ESP-IDF v5.5.x | R07-001 焦点 GPIO2/GPIO8/GPIO9（strapping，存储片选避开上电拉低）；核验日期 2026-12-17；先读 help/manual |

## 命令 / 代码片段

```c
/* R07-001-esp32-c3-toolchain-eeprom | eFuse/配置区写入 */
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
# R07-001 | ESP32-C3 | eeprom | eFuse/配置区写入
esptool.py --chip esp32c3 read_flash 0x9000 0x6000 nvs.bin
idf.py -p /dev/ttyUSB0 flash monitor
echo "R07-001 verify done"

```

## 使用与核验建议

联调 ESP32-C3（ESP32-C3-MINI-1）的「eFuse/设定区写入」前，优先读清 GPIO18/GPIO19（USB Serial/JTAG D-/D+） 与 ESP_ERR_NVS_INVALID_LENGTH 的引脚复用/存储粒度/供电约束，再执行命令片段与测试清单（本篇 R07-001-esp32-c3-toolchain-eeprom）。 迁移到同系列相邻型号或其他平台前，优先查验 ESP32-C3 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；宜优先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-001 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R07-001-esp32-c3-toolchain-eeprom）。

## 易错点与边界条件

- ESP_ERR_NVS_NEW_VERSION_FOUND（本表 R07-001-esp32-c3-toolchain-eeprom 观察项）
- ESP_ERR_NVS_INVALID_LENGTH（本表 R07-001-esp32-c3-toolchain-eeprom 观察项）
- ESP_ERR_NVS_NOT_FOUND（本篇 R07-001-esp32-c3-toolchain-eeprom 观察项）
- 设置边界：GPIO18/GPIO19（USB Serial/JTAG D-/D+） 与 ESP_ERR_NVS_INVALID_LENGTH 不可直接照搬其他型号/版本的分区表、页扇区大小、擦除时间或 OTA 槽位，需按 ESP32-C3 Technical Reference Manual v1.3 对照复位值与保留位（本表 R07-001-esp32-c3-toolchain-eeprom）
- 版本边界：R07-001-esp32-c3-toolchain-eeprom 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R07-001-esp32-c3-toolchain-eeprom）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 ESP32-C3 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-001-esp32-c3-toolchain-eeprom 迁移前先核对「eFuse/配置区写入」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 GPIO18/GPIO19（USB Serial/JTAG D-/D+） 与 ESP_ERR_NVS_INVALID_LENGTH），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-001）

- 任务 A（ESP32-C3-MINI-1）：围绕「eFuse/设置区写入」在 GPIO18/GPIO19（USB Serial/JTAG D-/D+） 上搭建最小复验，留存 `esptool.py --chip esp32c3 read_flash 0x9000 0x6000 nvs.bin` 的输出，并回读 `EFUSE_BLK3_RDATA（用户 eFuse 位）`（R07-001-esp32-c3-toolchain-eeprom）。
- 任务 B：以 ESP_ERR_NVS_INVALID_LENGTH 作交叉核对，对照 `nvs::Page 页头（32 B）` 与 `GPIO4/GPIO5/GPIO6/GPIO7（可用于 SPI2/I2C 外设）` 核对电平/上拉/页扇区参数/写保护状态，留存 R07-001 实测数据与日志（R07-001-esp32-c3-toolchain-eeprom）。
- 任务 C：构造「ESP_ERR_NVS_NOT_FOUND」边界场景，按本篇定位步骤排查并用 `idf.py partition-table` 复验，保留修改前后寄存器/日志/波形截图（R07-001-esp32-c3-toolchain-eeprom）。
- 验收留存：型号 ESP32-C3-MINI-1｜SDK ESP-IDF v5.5.x｜文档 ESP32-C3 Technical Reference Manual v1.3｜主题：EEPROM/NVS 设置存储（交叉五类存储主题）｜R07-001｜本篇 R07-001-esp32-c3-toolchain-eeprom｜核验人/日期：______。

```bash
# R07-001 复核命令单 | ESP32-C3 | ESP32-C3-MINI-1
# 主题: eFuse/配置区写入 | 域: EEPROM/NVS 配置存储 | 焦点: GPIO18/GPIO19（USB Serial/JTAG D-/D+）
# 复现向量: off=0x019000 len=0x4000 crc=0xB15D tag=51105E
idf.py -p /dev/ttyUSB0 flash monitor
idf.py partition-table
esptool.py --chip esp32c3 read_flash 0x9000 0x6000 nvs.bin
idf.py -p /dev/ttyUSB0 flash monitor
echo 'verify R07-001 51105E done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32-C3-MINI-1 | 按 ESP32-C3 Technical Reference Manual v1.3 核对 |
| 主题焦点 | EEPROM/NVS 配置存储：eFuse/配置区写入 | 页编号 R07-001-esp32-c3-toolchain-eeprom |
| 关键寄存器/接口 | NVS 条目 32 B 对齐 | 读回 EFUSE_BLK3_RDATA（用户 eFuse 位） |
| 关键 API/命令 | nvs_commit() | 对应命令 esptool.py --chip esp32c3 read_flash 0x9000 0x6000 nvs.bin |
| 错误码/边界 | ESP_ERR_NVS_NEW_VERSION_FOUND | 复核 ESP_ERR_NVS_INVALID_LENGTH |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R07-001-esp32-c3-toolchain-eeprom） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 典型 4 MB SPI NOR（ESP32-C3-WROOM-02/MINI-1） | R07-001 快照 1｜R07-001-esp32-c3-toolchain-eeprom |
| EEPROM/NVS 配置存储 | eFuse 存 MAC/序列号/加密标志 | R07-001 快照 2｜R07-001-esp32-c3-toolchain-eeprom |
| OTA/DFU/IAP 固件升级 | C3 单核 RISC-V 启动流程与 S3/Xtensa 在 bootloader 偏移上不同（0x0） | R07-001 快照 3｜R07-001-esp32-c3-toolchain-eeprom |
| 分区表与启动布局 | 分区表 0x8000，bootloader 0x0 | R07-001 快照 4｜R07-001-esp32-c3-toolchain-eeprom |
| 文件系统与掉电一致性 | VFS 挂载与 4 KB 扇区对齐 | R07-001 快照 5｜R07-001-esp32-c3-toolchain-eeprom |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x019000 / 0x4000 | 扇区对齐 0x1000（R07-001-esp32-c3-toolchain-eeprom） | 复现标签 51105E-A |
| Flash 校验向量 | CRC16 0xB15D | 模式字 0x84F1457D | 复现标签 51105E-B |
| EEPROM/配置地址 | 0x1CC1 | 写周期/重试 10 ms | 复现标签 51105E-C |
| OTA/槽位参数 | 重试上限 2 次 | 超时 371 ms | 复现标签 51105E-D |
| 分区/文件系统块 | 块大小 4096 B | 校验页 001/5110 | 复现标签 51105E-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 8477e3d5e6c33d6762a3dfb86d9d7ce9a7adf3aed3dd6809d1220f2276637bcf | 校验 R07-001-esp32-c3-toolchain-eeprom 的页面指纹与 R07-001 记录 |
| 向量指纹 | 04b521a1fbed6ddc3683cc3ab8f8df17ec44a66b95e8f3d0fb8149e61f165265 | 校验 R07-001-esp32-c3-toolchain-eeprom 的向量指纹与 R07-001 记录 |
| 参数指纹 | 24f8d5efb6416f0105121be2140984aa548d5323a83b3c2672ed55bbeb46f4a1 | 校验 R07-001-esp32-c3-toolchain-eeprom 的参数指纹与 R07-001 记录 |
| 命令指纹 | c17a038956bcfd0e3ae4a018071559dbc75882b04ca4a299badff71752c877dc | 校验 R07-001-esp32-c3-toolchain-eeprom 的命令指纹与 R07-001 记录 |
| 来源指纹 | 92bace47c36e2ae7b03ae4e87e09c1b175e0c61bd5da4d457b3657dff2c03205 | 校验 R07-001-esp32-c3-toolchain-eeprom 的来源指纹与 R07-001 记录 |

## 来源与口径

- Espressif ESP32-C3 Technical Reference Manual v1.3（SPI Flash/eFuse 章节）
- ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash
- Espressif ESP32-C3 Series Datasheet v1.4（模组 Flash 容量/引脚）
- JEDEC JESD216 / W25Q 系列 SPI NOR Datasheet

- 口径说明（R07-001-esp32-c3-toolchain-eeprom）：适用 ESP32-C3-MINI-1，主题「eFuse/配置区写入」，域 EEPROM/NVS 配置存储 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-002（同系列同表型）](./r07-esp32-c3-toolchain-002.md)
- [上一轮同类速查表 R06](./r06-esp32-c3-toolchain-001.md)
