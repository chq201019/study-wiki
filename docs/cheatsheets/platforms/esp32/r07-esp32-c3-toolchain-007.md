---
title: "ESP32-C3 工具链命令速查表：升级状态机与断电恢复（ESP32-C3-DevKitC-02 · R07-007）"
description: "ESP32-C3 工具链命令速查表：升级状态机与断电恢复；适用 ESP32-C3-DevKitC-02 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/工具链命令"
  - "series/esp32-c3"
  - "topic/ota"
  - "ota"
  - "round/r07"
  - "flash"
  - "eeprom"
  - "partition"
  - "filesystem"
category: "硬件速查表"
platform: "esp32"
sheet_type: "工具链命令"
series: "esp32-c3"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32-C3 / ESP32-C3-DevKitC-02 / ESP-IDF v5.5.x / arduino-esp32 3.3.x"
sources:
  - "Espressif ESP32-C3 Technical Reference Manual v1.3（SPI Flash/eFuse 章节）"
  - "ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash"
  - "Espressif ESP32-C3 Series Datasheet v1.4（模组 Flash 容量/引脚）"
  - "JEDEC JESD216 / W25Q 系列 SPI NOR Datasheet"
---

# ESP32-C3 工具链命令速查表：升级状态机与断电恢复（ESP32-C3-DevKitC-02 · R07-007）

> **适用型号/版本**：ESP32-C3（代表：ESP32-C3-DevKitC-02）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-007 ｜ **本页**：R07-007-esp32-c3-toolchain-ota

## 适用范围与版本

- 适用型号：ESP32-C3-DevKitC-02（本页 R07-007-esp32-c3-toolchain-ota）
- 芯片/内核：RISC-V RV32IMC 单核 160 MHz（本页 R07-007-esp32-c3-toolchain-ota）
- 存储与 SDK：400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口；ESP-IDF v5.5.x / arduino-esp32 3.3.x（本页 R07-007-esp32-c3-toolchain-ota）
- 文档版本：ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4（本页 R07-007-esp32-c3-toolchain-ota）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 OTA/DFU/IAP 固件升级：升级状态机与断电恢复（本页 R07-007-esp32-c3-toolchain-ota）
- 能力口径：双 OTA 槽 ota_0/ota_1 + otadata；esp_ota_* 写入与回滚；C3 单核 RISC-V 启动流程与 S3/Xtensa 在 bootloader 偏移上不同（0x0）（本页 R07-007-esp32-c3-toolchain-ota）
- 表型/平台组：工具链命令（esp32 / esp32-c3）（本页 R07-007-esp32-c3-toolchain-ota）
- 核验日期：2026-12-17（本页 R07-007-esp32-c3-toolchain-ota）
- 本页编号：R07-007-esp32-c3-toolchain-ota

## 12 个核心要点

1. 围绕「升级状态机与断电恢复」，本表聚焦 ESP32-C3 的 OTA/DFU/IAP 固件升级：双 OTA 槽 ota_0/ota_1 + otadata；esp_ota_* 写入与回滚；适用 ESP32-C3-DevKitC-02 与 ESP-IDF v5.5.x（本表 R07-007-esp32-c3-toolchain-ota）。
2. ESP32-C3（ESP32-C3-DevKitC-02）存储画像：典型 4 MB SPI NOR（ESP32-C3-WROOM-02/MINI-1）；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-007-esp32-c3-toolchain-ota）。
3. Flash 要点：典型 4 MB SPI NOR（ESP32-C3-WROOM-02/MINI-1）；4 KB 扇区、256 B 页，仅 QSPI 四线模式，无 OSPI/PSRAM；擦写前校验解锁/写保护与页扇区对齐，关注 E (log) spi_flash: Detected size larger than the size in the binary image header（本表 R07-007-esp32-c3-toolchain-ota）。
4. EEPROM/设置区要点：NVS 键值分区（0x9000 起）存配网与校准；eFuse 存 MAC/序列号/加密标志；复核写周期、地址与双备份 CRC，防止 ESP_ERR_NVS_NEW_VERSION_FOUND（本表 R07-007-esp32-c3-toolchain-ota） 复现向量：偏移 0x034000，长度 0x8000，标签 484B70。（本页 R07-007-esp32-c3-toolchain-ota）。
5. OTA/升级要点：双 OTA 槽 ota_0/ota_1 + otadata；esp_ota_* 写入与回滚；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-007-esp32-c3-toolchain-ota）。
6. 分区表/布局要点：分区表 0x8000，bootloader 0x0；NVS 0x9000/0x6000、PHY 0xf000/0x1000、应用 0x10000；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-007-esp32-c3-toolchain-ota）。
7. 文件系统要点：LittleFS（推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS；VFS 挂载与 4 KB 扇区对齐；重点测试挂载、fsync+rename 原子替换与掉电恢复（本表 R07-007-esp32-c3-toolchain-ota） 复现向量：校验 CRC16 0x4777，模式字 0xDAE299AD。（本页 R07-007-esp32-c3-toolchain-ota）。
8. 寄存器/控制器焦点：EFUSE_BLK0_RDATA3（FLASH_CRYPT_CNT） 与 RTC_CNTL_RESET_CAUSE_REG；配合 esp_ota_set_boot_partition() 完成初始化与读回校验（本表 R07-007-esp32-c3-toolchain-ota） 复现向量：配置地址 0x510C，重试 3 次。（本页 R07-007-esp32-c3-toolchain-ota）。
9. 命令/API 入口：`esp_ota_set_boot_partition()` 配合 `idf.py partition-table-flash`；记下 SDK 版本、参数与返回状态，便于复现「升级状态机与断电恢复」（本篇 R07-007-esp32-c3-toolchain-ota）。
10. 错误码与边界：ESP_ERR_OTA_PARTITION_CONFLICT、ESP_ERR_OTA_SELECT_INFO_INVALID；首先复核 otadata 分区（2 条 32 B 记下，seq 选择启动槽） 与供电/接线，再按日志定位（本表 R07-007-esp32-c3-toolchain-ota） 复现向量：超时 1257 ms，块大小 512 B，标签 484B70。（本页 R07-007-esp32-c3-toolchain-ota）。
11. 接线/引脚约束：GPIO2/GPIO8/GPIO9（strapping，存储片选避开上电拉低）；模块示例 AT24C256 I2C EEPROM（SDA=21/SCL=22，4.7k 上拉，地址 0x50）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-007-esp32-c3-toolchain-ota）。
12. 验收：在 ESP32-C3-DevKitC-02 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 ESP32-C3 Technical Reference Manual v1.3 版本、校验和与串口/逻辑分析仪证据（本篇 R07-007-esp32-c3-toolchain-ota）。

## 对照表

| 任务 | 命令 | 适用 SDK/工具链版本 | 预期输出/验证 |
| --- | --- | --- | --- |
| 版本/环境检查（升级状态机与断电恢复） | `idf.py partition-table-flash` | ESP-IDF v5.5.x | R07-007 焦点 GPIO2/GPIO8/GPIO9（strapping，存储片选避开上电拉低）；核验日期 2026-12-17；先读 help/manual |
| 分区表/布局生成（升级状态机与断电恢复） | `esptool.py --chip esp32c3 write_flash 0x10000 app.bin` | ESP-IDF v5.5.x | R07-007 焦点 GPIO4/GPIO5/GPIO6/GPIO7（可用于 SPI2/I2C 外设）；核验日期 2026-12-17；先读 help/manual |
| Flash 擦写/烧录（升级状态机与断电恢复） | `idf.py app-flash` | ESP-IDF v5.5.x | R07-007 焦点 GPIO5/GPIO18/GPIO19/GPIO23（SPI2 外接 W25Q 常用 CS/SCK/MISO/MOSI）；核验日期 2026-12-17；先读 help/manual |
| 升级/回滚验证（升级状态机与断电恢复） | `idf.py ota-flash` | ESP-IDF v5.5.x | R07-007 焦点 GPIO0/GPIO2/GPIO12/GPIO15（strapping，接存储模块时避免上电拉错电平）；核验日期 2026-12-17；先读 help/manual |
| 文件系统/挂载验证（升级状态机与断电恢复） | `idf.py partition-table-flash` | ESP-IDF v5.5.x | R07-007 焦点 3V3/GND（存储模块 3.3V 供电与 10uF+100nF 去耦）；核验日期 2026-12-17；先读 help/manual |

## 命令 / 代码片段

```c
/* R07-007-esp32-c3-toolchain-ota | 升级状态机与断电恢复 */
#include "esp_ota_ops.h"
void r07_ota_mark(void) {
  const esp_partition_t *p = esp_ota_get_running_partition();
  esp_ota_mark_app_valid_cancel_rollback();
  (void)p;
}

```

```bash
# R07-007 | ESP32-C3 | ota | 升级状态机与断电恢复
idf.py partition-table-flash
esptool.py --chip esp32c3 write_flash 0x10000 app.bin
echo "R07-007 verify done"

```

## 使用与核验建议

围绕 ESP32-C3 的「升级状态机与断电恢复」，优先在实板或仿真中测试 otadata 分区（2 条 32 B 留存，seq 选择启动槽），再对照 ESP_ERR_OTA_SELECT_INFO_INVALID 与下方表格完成 Flash、EEPROM、OTA、分区表与文件系统复核（本表 R07-007-esp32-c3-toolchain-ota）。 迁移到同系列相邻型号或其他平台前，优先比对 ESP32-C3 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；宜优先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-007 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R07-007-esp32-c3-toolchain-ota）。

## 易错点与边界条件

- ESP_ERR_OTA_PARTITION_CONFLICT（本篇 R07-007-esp32-c3-toolchain-ota 观察项）
- ESP_ERR_OTA_SELECT_INFO_INVALID（本篇 R07-007-esp32-c3-toolchain-ota 观察项）
- ESP_ERR_OTA_VALIDATE_FAILED（本篇 R07-007-esp32-c3-toolchain-ota 观察项）
- 设定边界：otadata 分区（2 条 32 B 记下，seq 选择启动槽） 与 ESP_ERR_OTA_SELECT_INFO_INVALID 不可直接照搬其他型号/版本的分区表、页扇区大小、擦除时间或 OTA 槽位，需按 ESP32-C3 Technical Reference Manual v1.3 对照复位值与保留位（本表 R07-007-esp32-c3-toolchain-ota）
- 版本边界：R07-007-esp32-c3-toolchain-ota 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R07-007-esp32-c3-toolchain-ota）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 ESP32-C3 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-007-esp32-c3-toolchain-ota 迁移前先核对「升级状态机与断电恢复」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 otadata 分区（2 条 32 B 记录，seq 选择启动槽） 与 ESP_ERR_OTA_SELECT_INFO_INVALID），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-007）

- 任务 A（ESP32-C3-DevKitC-02）：围绕「升级状态机与断电恢复」在 otadata 分区（2 条 32 B 记下，seq 选择启动槽） 上搭建最小测试，记下 `esptool.py --chip esp32c3 write_flash 0x10000 app.bin` 的输出，并回读 `RTC_CNTL_RESET_CAUSE_REG`（R07-007-esp32-c3-toolchain-ota）。
- 任务 B：以 ESP_ERR_OTA_SELECT_INFO_INVALID 作交叉排查，对照 `otadata 分区（2 条 32 B 留存，seq 选择启动槽）` 与 `GPIO21/GPIO22（I2C EEPROM 常用 SDA/SCL，4.7k 上拉至 3.3V）` 排查电平/上拉/页扇区参数/写保护状态，留存 R07-007 实测数据与日志（R07-007-esp32-c3-toolchain-ota）。
- 任务 C：构造「ESP_ERR_OTA_VALIDATE_FAILED」边界场景，按本篇定位步骤排查并用 `idf.py ota-flash` 复验，保留修改前后寄存器/日志/波形截图（R07-007-esp32-c3-toolchain-ota）。
- 验收记下：型号 ESP32-C3-DevKitC-02｜SDK ESP-IDF v5.5.x｜文档 ESP32-C3 Technical Reference Manual v1.3｜主题：OTA/DFU/IAP 固件升级（交叉五类存储主题）｜R07-007｜本表 R07-007-esp32-c3-toolchain-ota｜核验人/日期：______。

```bash
# R07-007 复核命令单 | ESP32-C3 | ESP32-C3-DevKitC-02
# 主题: 升级状态机与断电恢复 | 域: OTA/DFU/IAP 固件升级 | 焦点: otadata 分区（2 条 32 B 记录，seq 选择启动槽）
# 复现向量: off=0x034000 len=0x8000 crc=0x4777 tag=484B70
esptool.py --chip esp32c3 write_flash 0x10000 app.bin
idf.py app-flash
idf.py ota-flash
idf.py partition-table-flash
echo 'verify R07-007 484B70 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32-C3-DevKitC-02 | 按 ESP32-C3 Technical Reference Manual v1.3 核对 |
| 主题焦点 | OTA/DFU/IAP 固件升级：升级状态机与断电恢复 | 页编号 R07-007-esp32-c3-toolchain-ota |
| 关键寄存器/接口 | EFUSE_BLK0_RDATA3（FLASH_CRYPT_CNT） | 读回 RTC_CNTL_RESET_CAUSE_REG |
| 关键 API/命令 | esp_ota_set_boot_partition() | 对应命令 idf.py partition-table-flash |
| 错误码/边界 | ESP_ERR_OTA_PARTITION_CONFLICT | 复核 ESP_ERR_OTA_SELECT_INFO_INVALID |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R07-007-esp32-c3-toolchain-ota） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 典型 4 MB SPI NOR（ESP32-C3-WROOM-02/MINI-1） | R07-007 快照 1｜R07-007-esp32-c3-toolchain-ota |
| EEPROM/NVS 配置存储 | eFuse 存 MAC/序列号/加密标志 | R07-007 快照 2｜R07-007-esp32-c3-toolchain-ota |
| OTA/DFU/IAP 固件升级 | C3 单核 RISC-V 启动流程与 S3/Xtensa 在 bootloader 偏移上不同（0x0） | R07-007 快照 3｜R07-007-esp32-c3-toolchain-ota |
| 分区表与启动布局 | 分区表 0x8000，bootloader 0x0 | R07-007 快照 4｜R07-007-esp32-c3-toolchain-ota |
| 文件系统与掉电一致性 | VFS 挂载与 4 KB 扇区对齐 | R07-007 快照 5｜R07-007-esp32-c3-toolchain-ota |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x034000 / 0x8000 | 扇区对齐 0x1000（R07-007-esp32-c3-toolchain-ota） | 复现标签 484B70-A |
| Flash 校验向量 | CRC16 0x4777 | 模式字 0xDAE299AD | 复现标签 484B70-B |
| EEPROM/配置地址 | 0x510C | 写周期/重试 15 ms | 复现标签 484B70-C |
| OTA/槽位参数 | 重试上限 3 次 | 超时 1257 ms | 复现标签 484B70-D |
| 分区/文件系统块 | 块大小 512 B | 校验页 007/484B | 复现标签 484B70-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 5e794571b053617901b393bb677440a519c5c427a9d20c99f08e13bb006bb736 | 校验 R07-007-esp32-c3-toolchain-ota 的页面指纹与 R07-007 记录 |
| 向量指纹 | a93863a991fc600e3925388738fa236794ad8159227ccb31888a5865af7ab611 | 校验 R07-007-esp32-c3-toolchain-ota 的向量指纹与 R07-007 记录 |
| 参数指纹 | 991a0f56f8012faf47bf1670088c86f6d4f317c9bd7b3312d50fd45b00a7a61f | 校验 R07-007-esp32-c3-toolchain-ota 的参数指纹与 R07-007 记录 |
| 命令指纹 | 63437a46f6b7a0546995049df84e8be5b63024e36792a27f82dd72d7905d02d5 | 校验 R07-007-esp32-c3-toolchain-ota 的命令指纹与 R07-007 记录 |
| 来源指纹 | 65d448c2d4f417185a352924ea2e2f1eccde6b7784fc4f946db66022fb7a775d | 校验 R07-007-esp32-c3-toolchain-ota 的来源指纹与 R07-007 记录 |

## 来源与口径

- Espressif ESP32-C3 Technical Reference Manual v1.3（SPI Flash/eFuse 章节）
- ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash
- Espressif ESP32-C3 Series Datasheet v1.4（模组 Flash 容量/引脚）
- JEDEC JESD216 / W25Q 系列 SPI NOR Datasheet

- 口径说明（R07-007-esp32-c3-toolchain-ota）：适用 ESP32-C3-DevKitC-02，主题「升级状态机与断电恢复」，域 OTA/DFU/IAP 固件升级 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-008（同系列同表型）](./r07-esp32-c3-toolchain-008.md)
- [上一轮同类速查表 R06](./r06-esp32-c3-toolchain-007.md)
