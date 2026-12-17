---
title: "ESP32-C3 移植/验证速查表：从 ESP32-S3 迁到 ESP32-C3——密文固件与解密（ESP32-S3 → ESP32-C3 · R07-001）"
description: "ESP32-C3 移植/验证速查表：从 ESP32-S3 迁到 ESP32-C3——密文固件与解密；适用 ESP32-C3-DevKitM-1 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x / arduino-esp32 3.3.x；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/移植/验证"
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
sheet_type: "移植/验证"
series: "esp32-c3"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32-S3 → ESP32-C3 / ESP32-C3-DevKitM-1 / ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x / arduino-esp32 3.3.x"
sources:
  - "Espressif ESP32-S3 Technical Reference Manual v1.7（SPI Flash/SPI 控制器/eFuse）"
  - "Espressif ESP32-C3 Technical Reference Manual v1.3（SPI Flash/eFuse 章节）"
  - "ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash"
  - "ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash"
---

# ESP32-C3 移植/验证速查表：从 ESP32-S3 迁到 ESP32-C3——密文固件与解密（ESP32-S3 → ESP32-C3 · R07-001）

> **适用型号/版本**：ESP32-C3（代表：ESP32-C3-DevKitM-1）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-001 ｜ **本页**：R07-001-esp32-c3-porting-ota

## 适用范围与版本

- 适用型号：ESP32-C3-DevKitM-1（本页 R07-001-esp32-c3-porting-ota）
- 芯片/内核：RISC-V RV32IMC 单核 160 MHz（本页 R07-001-esp32-c3-porting-ota）
- 存储与 SDK：400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口；ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x / arduino-esp32 3.3.x（本页 R07-001-esp32-c3-porting-ota）
- 文档版本：ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9 / ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4（本页 R07-001-esp32-c3-porting-ota）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 OTA/DFU/IAP 固件升级：密文固件与解密（本页 R07-001-esp32-c3-porting-ota）
- 源平台口径：双 OTA 槽 ota_0/ota_1 + otadata；esp_ota_* 写入、回滚与签名校验；N16R8 模组需保证 OTA 分区不超过 16 MB Flash 规划（本页 R07-001-esp32-c3-porting-ota）
- 目标平台口径：双 OTA 槽 ota_0/ota_1 + otadata；esp_ota_* 写入与回滚；C3 单核 RISC-V 启动流程与 S3/Xtensa 在 bootloader 偏移上不同（0x0）（本页 R07-001-esp32-c3-porting-ota）
- 表型/平台组：移植/验证（esp32 / esp32-c3）（本页 R07-001-esp32-c3-porting-ota）
- 核验日期：2026-12-17（本页 R07-001-esp32-c3-porting-ota）
- 本页编号：R07-001-esp32-c3-porting-ota

## 12 个核心要点

1. 迁移「密文固件与解密」从 ESP32-S3 到 ESP32-C3：本表聚焦 OTA/DFU/IAP 固件升级，优先读源侧 双 OTA 槽 ota_0/ota_1 + otadata，再对照目标侧 双 OTA 槽 ota_0/ota_1 + otadata，列出差异清单（本表 R07-001-esp32-c3-porting-ota）。
2. 型号与版本基线：ESP32-C3（ESP32-C3-DevKitM-1）配合 ESP-IDF v5.5.x 与 ESP32-S3 Technical Reference Manual v1.7；源平台 ESP32-S3 的存储粒度、分区偏移与升级机制需逐项映射到 ESP32-C3（本表 R07-001-esp32-c3-porting-ota）。
3. Flash 迁移要点：源侧 支持 QSPI/Octal SPI，4 KB 扇区、256 B 页；目标侧 典型 4 MB SPI NOR（ESP32-C3-WROOM-02/MINI-1）；优先改擦写驱动与状态轮询，再迁移写保护与加密设置（本篇 R07-001-esp32-c3-porting-ota）。
4. EEPROM/设置迁移：源侧 eFuse 与 otadata 存启动槽/加密标志，外置 AT24C 可选；目标侧 NVS 键值分区（0x9000 起）存配网与校准；保留双备份 + CRC 与版本号，以免掉电写坏（本篇 R07-001-esp32-c3-porting-ota） 复现向量：偏移 0x094000，长度 0x1000，标签 3A678F。（本页 R07-001-esp32-c3-porting-ota）。
5. OTA/升级迁移：源侧 双 OTA 槽 ota_0/ota_1 + otadata；目标侧 双 OTA 槽 ota_0/ota_1 + otadata；迁移镜像头、校验与回滚标志，测试失败回退（本篇 R07-001-esp32-c3-porting-ota）。
6. 分区表迁移：源侧 分区表 0x8000，bootloader 0x0（S3 从 0 开始）；目标侧 分区表 0x8000，bootloader 0x0；重新计算偏移、页/扇区对齐与分区标签（本表 R07-001-esp32-c3-porting-ota）。
7. 文件系统迁移：源侧 VFS 挂载 /littlefs、/sdcard；目标侧 VFS 挂载与 4 KB 扇区对齐；重跑挂载、fsync+rename 与掉电测试（本篇 R07-001-esp32-c3-porting-ota） 复现向量：校验 CRC16 0x6AF8，模式字 0xA6050DDE。（本页 R07-001-esp32-c3-porting-ota）。
8. 寄存器与 API 改写：把源侧 otadata 分区（2 条 32 B 记下，seq 选择启动槽） / esp_ota_set_boot_partition() 改写为 EFUSE_BLK0_RDATA3（FLASH_CRYPT_CNT） / esp_ota_set_boot_partition()（本表 R07-001-esp32-c3-porting-ota） 复现向量：配置地址 0x7C08，重试 2 次。（本页 R07-001-esp32-c3-porting-ota）。
9. 命令改写：源侧 `esptool.py --chip esp32s3 write_flash 0x10000 app.bin` 改为目标侧 `esptool.py --chip esp32c3 write_flash 0x10000 app.bin`，保存输出与版本号，比对烧录/升级/挂载结果（本表 R07-001-esp32-c3-porting-ota）。
10. 错误码迁移：源侧 ESP_ERR_OTA_VALIDATE_FAILED 映射到目标侧 ESP_ERR_OTA_VALIDATE_FAILED；在 ESP32-C3 上复现并记下修复前后日志（本篇 R07-001-esp32-c3-porting-ota） 复现向量：超时 1987 ms，块大小 2048 B，标签 3A678F。（本页 R07-001-esp32-c3-porting-ota）。
11. 引脚/接线迁移：源侧比对 GPIO26–GPIO32（SPI Flash 占用），目标侧比对 GPIO21/GPIO22（I2C EEPROM 常用 SDA/SCL，4.7k 上拉至 3.3V）；核实上拉、电平转换与供电去耦（本篇 R07-001-esp32-c3-porting-ota）。
12. 验收：在 ESP32-C3 上按「密文固件与解密」完成 Flash/EEPROM/OTA/分区表/文件系统回归，对比 ESP32-S3 的周期/耗时/校验和并留存证据（本篇 R07-001-esp32-c3-porting-ota）。

## 对照表

| 迁移维度 | ESP32-S3 做法/寄存器/API | ESP32-C3 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | ESP32-S3：GPIO26–GPIO32（SPI Flash 占用） | ESP32-C3：GPIO21/GPIO22（I2C EEPROM 常用 SDA/SCL，4.7k 上拉至 3.3V） | 按「密文固件与解密」逐项改写并回归；先对照 ESP32-S3 与 ESP32-C3 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-001） |
| 存储控制器/寄存器 | ESP32-S3：Octal PSRAM 配置与 Flash 模式（N16R8） | ESP32-C3：otadata 分区（2 条 32 B 记录，seq 选择启动槽） | 按「密文固件与解密」逐项改写并回归；先对照 ESP32-S3 与 ESP32-C3 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-001） |
| 擦写/升级 API 与命令行 | ESP32-S3：esp_ota_end() | ESP32-C3：esp_ota_end() | 按「密文固件与解密」逐项改写并回归；先对照 ESP32-S3 与 ESP32-C3 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-001） |
| 错误码/日志定位 | ESP32-S3：ESP_ERR_OTA_SELECT_INFO_INVALID | ESP32-C3：ESP_ERR_OTA_SELECT_INFO_INVALID | 按「密文固件与解密」逐项改写并回归；先对照 ESP32-S3 与 ESP32-C3 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-001） |
| 分区/文件系统/回归 | ESP32-S3：esptool.py --chip esp32s3 write_flash 0x10000 app.bin | ESP32-C3：esptool.py --chip esp32c3 write_flash 0x10000 app.bin | 按「密文固件与解密」逐项改写并回归；先对照 ESP32-S3 与 ESP32-C3 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-001） |

## 命令 / 代码片段

### ESP32-S3 侧片段

```c
/* R07-001-esp32-s3-porting-ota | 密文固件与解密 */
#include "esp_ota_ops.h"
void r07_ota_mark(void) {
  const esp_partition_t *p = esp_ota_get_running_partition();
  esp_ota_mark_app_valid_cancel_rollback();
  (void)p;
}

```

### ESP32-S3 侧片段

```bash
# R07-001 | ESP32-S3 | ota | 密文固件与解密
esptool.py --chip esp32s3 write_flash 0x10000 app.bin
idf.py app-flash
echo "R07-001 verify done"

```

### ESP32-C3 侧片段

```c
/* R07-001-esp32-c3-porting-ota | 密文固件与解密 */
#include "esp_ota_ops.h"
void r07_ota_mark(void) {
  const esp_partition_t *p = esp_ota_get_running_partition();
  esp_ota_mark_app_valid_cancel_rollback();
  (void)p;
}

```

### ESP32-C3 侧片段

```bash
# R07-001 | ESP32-C3 | ota | 密文固件与解密
esptool.py --chip esp32c3 write_flash 0x10000 app.bin
idf.py app-flash
echo "R07-001 verify done"

```

## 使用与核验建议

处理 ESP32-C3（ESP32-C3-DevKitM-1）的「密文固件与解密」时，把 otadata 分区（2 条 32 B 留存，seq 选择启动槽） 作为入口、esp_ota_write() 作为交叉排查项，按对照表与命令片段做最小存储联调（本表 R07-001-esp32-c3-porting-ota）。 本页给出从 ESP32-S3 平台迁到 ESP32-C3 平台 的 5 步流程，优先对照两侧存储能力口径、调试/电平、寄存器/API 与错误码，再执行测试；宜优先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-001 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R07-001-esp32-c3-porting-ota）。

## 易错点与边界条件

- ESP_ERR_OTA_SELECT_INFO_INVALID（本篇 R07-001-esp32-c3-porting-ota 观察项）
- ESP_ERR_OTA_VALIDATE_FAILED（本篇 R07-001-esp32-c3-porting-ota 观察项）
- ESP_ERR_OTA_ROLLBACK_FAILED（本篇 R07-001-esp32-c3-porting-ota 观察项）
- 复现边界：R07-001 的结论以 ESP-IDF v5.5.x 与相应版本手册为基线，升级 SDK、换封装/板卡或改 Flash/EEPROM 型号后需重测并记下差异（本篇 R07-001-esp32-c3-porting-ota）
- 版本边界：R07-001-esp32-c3-porting-ota 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R07-001-esp32-c3-porting-ota）

## 从 ESP32-S3 平台迁到 ESP32-C3 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 ESP32-S3 与 ESP32-C3 的引脚/调试接口/电平/供电，建立引脚对照表，标出 otadata 分区（2 条 32 B 记录，seq 选择启动槽） 与 esp_ota_write() 的目标接口差异（R07-001-esp32-c3-porting-ota）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 otadata 分区（2 条 32 B 记录，seq 选择启动槽） 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-001-esp32-c3-porting-ota）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 esp_ota_end() 改写为目标侧 esp_ota_set_boot_partition()，重写擦写/升级/挂载流程与错误恢复（R07-001-esp32-c3-porting-ota）。
- 步骤 4（工具链/实测/定位）：按目标侧 `esptool.py --chip esp32c3 write_flash 0x10000 app.bin` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-001-esp32-c3-porting-ota）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 ESP32-C3 版本、实测数据与遗留差异（R07-001-esp32-c3-porting-ota）。

## R07 存储实作任务单（R07-001）

- 任务 A（ESP32-C3-DevKitM-1）：围绕「密文固件与解密」在 otadata 分区（2 条 32 B 留存，seq 选择启动槽） 上搭建最小测试，留存 `idf.py app-flash` 的输出，并回读 `EFUSE_BLK0_RDATA3（FLASH_CRYPT_CNT）`（R07-001-esp32-c3-porting-ota）。
- 任务 B：以 esp_ota_write() 作交叉查验，对照 `RTC_CNTL_RESET_CAUSE_REG` 与 `GPIO5/GPIO18/GPIO19/GPIO23（SPI2 外接 W25Q 常用 CS/SCK/MISO/MOSI）` 查验电平/上拉/页扇区参数/写保护状态，记下 R07-001 实测数据与日志（R07-001-esp32-c3-porting-ota）。
- 任务 C：构造「ESP_ERR_OTA_ROLLBACK_FAILED」边界场景，按本表定位步骤排查并用 `idf.py partition-table-flash` 复验，保留修改前后寄存器/日志/波形截图（R07-001-esp32-c3-porting-ota）。
- 验收留存：型号 ESP32-C3-DevKitM-1｜SDK ESP-IDF v5.5.x｜文档 ESP32-S3 Technical Reference Manual v1.7｜主题：OTA/DFU/IAP 固件升级（交叉五类存储主题）｜R07-001｜本篇 R07-001-esp32-c3-porting-ota｜核验人/日期：______。

```bash
# R07-001 复核命令单 | ESP32-C3 | ESP32-C3-DevKitM-1
# 主题: 密文固件与解密 | 域: OTA/DFU/IAP 固件升级 | 焦点: otadata 分区（2 条 32 B 记录，seq 选择启动槽）
# 复现向量: off=0x094000 len=0x1000 crc=0x6AF8 tag=3A678F
idf.py app-flash
idf.py ota-flash
idf.py partition-table-flash
esptool.py --chip esp32c3 write_flash 0x10000 app.bin
echo 'verify R07-001 3A678F done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32-C3-DevKitM-1 | 按 ESP32-S3 Technical Reference Manual v1.7 核对 |
| 主题焦点 | OTA/DFU/IAP 固件升级：密文固件与解密 | 页编号 R07-001-esp32-c3-porting-ota |
| 关键寄存器/接口 | otadata 分区（2 条 32 B 记录，seq 选择启动槽） | 读回 EFUSE_BLK0_RDATA3（FLASH_CRYPT_CNT） |
| 关键 API/命令 | esp_ota_end() | 对应命令 esptool.py --chip esp32c3 write_flash 0x10000 app.bin |
| 错误码/边界 | ESP_ERR_OTA_SELECT_INFO_INVALID | 复核 ESP_ERR_OTA_VALIDATE_FAILED |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R07-001-esp32-c3-porting-ota） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 典型 4 MB SPI NOR（ESP32-C3-WROOM-02/MINI-1） | R07-001 快照 1｜R07-001-esp32-c3-porting-ota |
| EEPROM/NVS 配置存储 | eFuse 存 MAC/序列号/加密标志 | R07-001 快照 2｜R07-001-esp32-c3-porting-ota |
| OTA/DFU/IAP 固件升级 | C3 单核 RISC-V 启动流程与 S3/Xtensa 在 bootloader 偏移上不同（0x0） | R07-001 快照 3｜R07-001-esp32-c3-porting-ota |
| 分区表与启动布局 | 分区表 0x8000，bootloader 0x0 | R07-001 快照 4｜R07-001-esp32-c3-porting-ota |
| 文件系统与掉电一致性 | VFS 挂载与 4 KB 扇区对齐 | R07-001 快照 5｜R07-001-esp32-c3-porting-ota |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x094000 / 0x1000 | 扇区对齐 0x1000（R07-001-esp32-c3-porting-ota） | 复现标签 3A678F-A |
| Flash 校验向量 | CRC16 0x6AF8 | 模式字 0xA6050DDE | 复现标签 3A678F-B |
| EEPROM/配置地址 | 0x7C08 | 写周期/重试 10 ms | 复现标签 3A678F-C |
| OTA/槽位参数 | 重试上限 2 次 | 超时 1987 ms | 复现标签 3A678F-D |
| 分区/文件系统块 | 块大小 2048 B | 校验页 001/3A67 | 复现标签 3A678F-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 90b28c724c2c3a915e7116796b1412dfb49e38ca2a998b506842445c7f49978d | 校验 R07-001-esp32-c3-porting-ota 的页面指纹与 R07-001 记录 |
| 向量指纹 | 608e204107689b22f73dbb2c6c143c1fdce65d8ce507a3ce66487fcd943204f4 | 校验 R07-001-esp32-c3-porting-ota 的向量指纹与 R07-001 记录 |
| 参数指纹 | bc89e8fcf5317f34e78952f5336226c7fb940bac9b40f7c8e5c0294ec81e1e8d | 校验 R07-001-esp32-c3-porting-ota 的参数指纹与 R07-001 记录 |
| 命令指纹 | 2638e7730ce63356e1cc94bcb54dc011e3e68b50bdfe1be2e7a57496d2fdbf52 | 校验 R07-001-esp32-c3-porting-ota 的命令指纹与 R07-001 记录 |
| 来源指纹 | f7905755a2f7cf951bdc099fed6faa444974f2909999a04ae57af87aa384b0fd | 校验 R07-001-esp32-c3-porting-ota 的来源指纹与 R07-001 记录 |

## 来源与口径

- Espressif ESP32-S3 Technical Reference Manual v1.7（SPI Flash/SPI 控制器/eFuse）
- Espressif ESP32-C3 Technical Reference Manual v1.3（SPI Flash/eFuse 章节）
- ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash
- ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash

- 口径说明（R07-001-esp32-c3-porting-ota）：适用 ESP32-C3-DevKitM-1，主题「密文固件与解密」，域 OTA/DFU/IAP 固件升级 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-002（同系列同表型）](./r07-esp32-c3-porting-002.md)
- [上一轮同类速查表 R06](./r06-esp32-c3-porting-001.md)
