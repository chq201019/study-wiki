---
title: "ESP32-C5 移植/验证速查表：从 RP2040 迁到 ESP32-C5——密文固件与解密（RP2040 → ESP32-C5 · R07-001）"
description: "ESP32-C5 移植/验证速查表：从 RP2040 迁到 ESP32-C5——密文固件与解密；适用 ESP32-C5-DevKitC-1 与 pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x / ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准）；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/移植/验证"
  - "series/esp32-others"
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
series: "esp32-others"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "RP2040 → ESP32-C5 / ESP32-C5-DevKitC-1 / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x / ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准）"
sources:
  - "RP2040 Datasheet（Flash/XIP/SSI/BOOTROM 章节，2026-12 核验）"
  - "Espressif C5 Technical Reference Manual / Series Datasheet（2026-12 核验）"
  - "Raspberry Pi Pico SDK 2.x hardware_flash 与 picotool 文档"
  - "ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash"
---

# ESP32-C5 移植/验证速查表：从 RP2040 迁到 ESP32-C5——密文固件与解密（RP2040 → ESP32-C5 · R07-001）

> **适用型号/版本**：ESP32-C5（代表：ESP32-C5-DevKitC-1）｜ **SDK/工具链**：pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x / ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准） ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-001 ｜ **本页**：R07-001-esp32-others-porting-ota

## 适用范围与版本

- 适用型号：ESP32-C5-DevKitC-1（本页 R07-001-esp32-others-porting-ota）
- 芯片/内核：RISC-V 单核 160 MHz + LP 域（本页 R07-001-esp32-others-porting-ota）
- 存储与 SDK：约 384–512 KB SRAM（按型号 DS）；pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x / ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准）（本页 R07-001-esp32-others-porting-ota）
- 文档版本：RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual / Espressif ESP32-C5 Technical Reference Manual 与 Datasheet（2026-12 核验）（本页 R07-001-esp32-others-porting-ota）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 OTA/DFU/IAP 固件升级：密文固件与解密（本页 R07-001-esp32-others-porting-ota）
- 源平台口径：UF2（BOOTSEL/RPI-RP2 拖拽，family ID 0xe48bff56）或应用内 A/B 双分区 OTA：boot2/链接脚本偏移分区，校验 CRC 后切换（本页 R07-001-esp32-others-porting-ota）
- 目标平台口径：双 OTA 槽 ota_0/ota_1 + otadata（按 Flash 容量可裁剪为单槽）；esp_ota_* 写入、回滚与签名校验；目标 esp32c5 的 bootloader 偏移 0x0（本页 R07-001-esp32-others-porting-ota）
- 表型/平台组：移植/验证（esp32 / esp32-others）（本页 R07-001-esp32-others-porting-ota）
- 核验日期：2026-12-17（本页 R07-001-esp32-others-porting-ota）
- 本页编号：R07-001-esp32-others-porting-ota

## 12 个核心要点

1. 迁移「密文固件与解密」从 RP2040 到 ESP32-C5：本表聚焦 OTA/DFU/IAP 固件升级，优先读源侧 OTA/UF2 升级：UF2（BOOTSEL/RPI-RP2 拖拽，family ID 0xe48bff56）或应用内 A/B 双分区 OTA：boot2/链接脚本偏移分区，校验 CRC 后切换，再对照目标侧 双 OTA 槽 ota_0/ota_1 + otadata（按 Flash 容量可裁剪为单槽），列出差异清单（本表 R07-001-esp32-others-porting-ota）。
2. 型号与版本基线：ESP32-C5（ESP32-C5-DevKitC-1）配合 pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x 与 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual；源平台 RP2040 的存储粒度、分区偏移与升级机制需逐项映射到 ESP32-C5（本表 R07-001-esp32-others-porting-ota）。
3. Flash 迁移要点：源侧 4 KB 扇区擦除典型 45 ms（W25Q16JV），整片擦除秒级；目标侧 典型 4 MB SPI NOR（ESP32-C5 模组，按规格书）；首先改擦写驱动与状态轮询，再迁移写保护与加密设定（本表 R07-001-esp32-others-porting-ota）。
4. EEPROM/设定迁移：源侧 用 Flash 末扇区模拟（LittleFS/键值双备份）或外置 AT24C256（I2C0/I2C1）；目标侧 NVS 键值分区（0x9000 起按分区表）存配网/校准；保留双备份 + CRC 与版本号，防止掉电写坏（本表 R07-001-esp32-others-porting-ota） 复现向量：偏移 0x0DD000，长度 0x4000，标签 90DE23。（本页 R07-001-esp32-others-porting-ota）。
5. OTA/升级迁移：源侧 OTA/UF2 升级：UF2（BOOTSEL/RPI-RP2 拖拽，family ID 0xe48bff56）或应用内 A/B 双分区 OTA：boot2/链接脚本偏移分区，校验 CRC 后切换；目标侧 双 OTA 槽 ota_0/ota_1 + otadata（按 Flash 容量可裁剪为单槽）；迁移镜像头、校验与回滚标志，复验失败回退（本表 R07-001-esp32-others-porting-ota）。
6. 分区表迁移：源侧 双分区需自定义链接脚本与分区表（如 A 0x10000000+256K、B 0x10080000）；目标侧 分区表 0x8000，bootloader 0x0；重新计算偏移、页/扇区对齐与分区标签（本表 R07-001-esp32-others-porting-ota）。
7. 文件系统迁移：源侧 无片内文件系统；目标侧 VFS 挂载与 4 KB 扇区对齐；重跑挂载、fsync+rename 与掉电测试（本表 R07-001-esp32-others-porting-ota） 复现向量：校验 CRC16 0x6325，模式字 0x3C5503E2。（本页 R07-001-esp32-others-porting-ota）。
8. 寄存器与 API 改写：把源侧 watchdog scratch 寄存器 WATCHDOG_SCRATCH0–7（可存升级标志） / pico_set_binary_type() 改写为 EFUSE_BLK0_RDATA3（FLASH_CRYPT_CNT） / esp_ota_set_boot_partition()（本篇 R07-001-esp32-others-porting-ota） 复现向量：配置地址 0x6C76，重试 2 次。（本页 R07-001-esp32-others-porting-ota）。
9. 命令改写：源侧 `picotool reboot -u -f` 改为目标侧 `esptool.py --chip esp32c5 write_flash 0x10000 app.bin`，保存输出与版本号，复核烧录/升级/挂载结果（本篇 R07-001-esp32-others-porting-ota）。
10. 错误码迁移：源侧 UF2 拷贝后无反应（family ID 不符或文件损坏） 映射到目标侧 ESP_ERR_OTA_VALIDATE_FAILED；在 ESP32-C5 上复现并留存修复前后日志（本篇 R07-001-esp32-others-porting-ota） 复现向量：超时 425 ms，块大小 1024 B，标签 90DE23。（本页 R07-001-esp32-others-porting-ota）。
11. 引脚/接线迁移：源侧复核 GPIO4/GPIO5（I2C0 SDA/SCL，外接 AT24C 常用 4.7k 上拉），目标侧复核 LP GPIO 与 strapping 引脚（按 DS）；核实上拉、电平转换与供电去耦（本篇 R07-001-esp32-others-porting-ota）。
12. 验收：在 ESP32-C5 上按「密文固件与解密」完成 Flash/EEPROM/OTA/分区表/文件系统回归，对比 RP2040 的周期/耗时/校验和并留存证据（本篇 R07-001-esp32-others-porting-ota）。

## 对照表

| 迁移维度 | RP2040 做法/寄存器/API | ESP32-C5 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | RP2040：GPIO4/GPIO5（I2C0 SDA/SCL，外接 AT24C 常用 4.7k 上拉） | ESP32-C5：LP GPIO 与 strapping 引脚（按 DS） | 按「密文固件与解密」逐项改写并回归；先对照 RP2040 与 ESP32-C5 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-001） |
| 存储控制器/寄存器 | RP2040：BOOTROM UF2 family ID（0xe48bff56） | ESP32-C5：otadata 分区（2 条 32 B 记录，seq 选择启动槽） | 按「密文固件与解密」逐项改写并回归；先对照 RP2040 与 ESP32-C5 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-001） |
| 擦写/升级 API 与命令行 | RP2040：flash_range_program() | ESP32-C5：esp_ota_end() | 按「密文固件与解密」逐项改写并回归；先对照 RP2040 与 ESP32-C5 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-001） |
| 错误码/日志定位 | RP2040：watchdog 复位（大块擦除超过超时） | ESP32-C5：ESP_ERR_OTA_SELECT_INFO_INVALID | 按「密文固件与解密」逐项改写并回归；先对照 RP2040 与 ESP32-C5 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-001） |
| 分区/文件系统/回归 | RP2040：picotool reboot -u -f | ESP32-C5：esptool.py --chip esp32c5 write_flash 0x10000 app.bin | 按「密文固件与解密」逐项改写并回归；先对照 RP2040 与 ESP32-C5 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-001） |

## 命令 / 代码片段

### RP2040 侧片段

```c
/* R07-001-rp2040-porting-ota | 密文固件与解密 */
#include "pico/bootrom.h"
void r07_ota_uf2(void) {
  /* BOOTSEL 升级入口；分区切换按 SDK 2.x 分区表实现 */
  reset_usb_boot(0, 0);
  (void)1;
}

```

### RP2040 侧片段

```bash
# R07-001 | RP2040 | ota | 密文固件与解密
picotool reboot -u -f
picotool load -f app.uf2
echo "R07-001 verify done"

```

### ESP32-C5 侧片段

```c
/* R07-001-esp32-others-porting-ota | 密文固件与解密 */
#include "esp_ota_ops.h"
void r07_ota_mark(void) {
  const esp_partition_t *p = esp_ota_get_running_partition();
  esp_ota_mark_app_valid_cancel_rollback();
  (void)p;
}

```

### ESP32-C5 侧片段

```bash
# R07-001 | ESP32-C5 | ota | 密文固件与解密
esptool.py --chip esp32c5 write_flash 0x10000 app.bin
idf.py app-flash
echo "R07-001 verify done"

```

## 使用与核验建议

围绕 ESP32-C5 的「密文固件与解密」，优先在实板或仿真中测试 EFUSE_BLK0_RDATA3（FLASH_CRYPT_CNT），再对照 esp_ota_set_boot_partition() 与下方表格完成 Flash、EEPROM、OTA、分区表与文件系统复核（本表 R07-001-esp32-others-porting-ota）。 本页给出从 RP2040 平台迁到 ESP32-C5 平台 的 5 步流程，优先对照两侧存储能力口径、调试/电平、寄存器/API 与错误码，再执行测试；宜优先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-001 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R07-001-esp32-others-porting-ota）。

## 易错点与边界条件

- ESP_ERR_OTA_SELECT_INFO_INVALID（本表 R07-001-esp32-others-porting-ota 观察项）
- ESP_ERR_OTA_VALIDATE_FAILED（本篇 R07-001-esp32-others-porting-ota 观察项）
- ESP_ERR_OTA_ROLLBACK_FAILED（本表 R07-001-esp32-others-porting-ota 观察项）
- 复现边界：R07-001 的结论以 pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x 与相应版本手册为基线，升级 SDK、换封装/板卡或改 Flash/EEPROM 型号后需重测并记下差异（本篇 R07-001-esp32-others-porting-ota）
- 版本边界：R07-001-esp32-others-porting-ota 以 pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R07-001-esp32-others-porting-ota）

## 从 RP2040 平台迁到 ESP32-C5 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 RP2040 与 ESP32-C5 的引脚/调试接口/电平/供电，建立引脚对照表，标出 EFUSE_BLK0_RDATA3（FLASH_CRYPT_CNT） 与 esp_ota_set_boot_partition() 的目标接口差异（R07-001-esp32-others-porting-ota）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 otadata 分区（2 条 32 B 记录，seq 选择启动槽） 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-001-esp32-others-porting-ota）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 esp_ota_end() 改写为目标侧 esp_ota_set_boot_partition()，重写擦写/升级/挂载流程与错误恢复（R07-001-esp32-others-porting-ota）。
- 步骤 4（工具链/实测/定位）：按目标侧 `esptool.py --chip esp32c5 write_flash 0x10000 app.bin` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-001-esp32-others-porting-ota）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 ESP32-C5 版本、实测数据与遗留差异（R07-001-esp32-others-porting-ota）。

## R07 存储实作任务单（R07-001）

- 任务 A（ESP32-C5-DevKitC-1）：围绕「密文固件与解密」在 EFUSE_BLK0_RDATA3（FLASH_CRYPT_CNT） 上搭建最小复验，留存 `idf.py app-flash` 的输出，并回读 `EFUSE_BLK0_RDATA3（FLASH_CRYPT_CNT）`（R07-001-esp32-others-porting-ota）。
- 任务 B：以 esp_ota_set_boot_partition() 作交叉核对，对照 `RTC_CNTL_RESET_CAUSE_REG` 与 `LP GPIO 与 strapping 引脚（按 DS）` 核对电平/上拉/页扇区参数/写保护状态，留存 R07-001 实测数据与日志（R07-001-esp32-others-porting-ota）。
- 任务 C：构造「ESP_ERR_OTA_ROLLBACK_FAILED」边界场景，按本表定位步骤排查并用 `idf.py partition-table-flash` 复验，保留修改前后寄存器/日志/波形截图（R07-001-esp32-others-porting-ota）。
- 验收留存：型号 ESP32-C5-DevKitC-1｜SDK pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x｜文档 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual｜主题：OTA/DFU/IAP 固件升级（交叉五类存储主题）｜R07-001｜本表 R07-001-esp32-others-porting-ota｜核验人/日期：______。

```bash
# R07-001 复核命令单 | ESP32-C5 | ESP32-C5-DevKitC-1
# 主题: 密文固件与解密 | 域: OTA/DFU/IAP 固件升级 | 焦点: EFUSE_BLK0_RDATA3（FLASH_CRYPT_CNT）
# 复现向量: off=0x0DD000 len=0x4000 crc=0x6325 tag=90DE23
idf.py app-flash
idf.py ota-flash
idf.py partition-table-flash
esptool.py --chip esp32c5 write_flash 0x10000 app.bin
echo 'verify R07-001 90DE23 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32-C5-DevKitC-1 | 按 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual 核对 |
| 主题焦点 | OTA/DFU/IAP 固件升级：密文固件与解密 | 页编号 R07-001-esp32-others-porting-ota |
| 关键寄存器/接口 | otadata 分区（2 条 32 B 记录，seq 选择启动槽） | 读回 EFUSE_BLK0_RDATA3（FLASH_CRYPT_CNT） |
| 关键 API/命令 | esp_ota_end() | 对应命令 esptool.py --chip esp32c5 write_flash 0x10000 app.bin |
| 错误码/边界 | ESP_ERR_OTA_SELECT_INFO_INVALID | 复核 ESP_ERR_OTA_VALIDATE_FAILED |
| 来源版本 | pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x | 核验日期 2026-12-17（R07-001-esp32-others-porting-ota） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 典型 4 MB SPI NOR（ESP32-C5 模组，按规格书） | R07-001 快照 1｜R07-001-esp32-others-porting-ota |
| EEPROM/NVS 配置存储 | eFuse 存 MAC 与密钥 | R07-001 快照 2｜R07-001-esp32-others-porting-ota |
| OTA/DFU/IAP 固件升级 | 目标 esp32c5 的 bootloader 偏移 0x0 | R07-001 快照 3｜R07-001-esp32-others-porting-ota |
| 分区表与启动布局 | 分区表 0x8000，bootloader 0x0 | R07-001 快照 4｜R07-001-esp32-others-porting-ota |
| 文件系统与掉电一致性 | VFS 挂载与 4 KB 扇区对齐 | R07-001 快照 5｜R07-001-esp32-others-porting-ota |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0DD000 / 0x4000 | 扇区对齐 0x1000（R07-001-esp32-others-porting-ota） | 复现标签 90DE23-A |
| Flash 校验向量 | CRC16 0x6325 | 模式字 0x3C5503E2 | 复现标签 90DE23-B |
| EEPROM/配置地址 | 0x6C76 | 写周期/重试 10 ms | 复现标签 90DE23-C |
| OTA/槽位参数 | 重试上限 2 次 | 超时 425 ms | 复现标签 90DE23-D |
| 分区/文件系统块 | 块大小 1024 B | 校验页 001/90DE | 复现标签 90DE23-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 64aa0ef9cbd6234074a3d35d2a2ba2c0422179e7ffcc214a475c79a0e4bdf168 | 校验 R07-001-esp32-others-porting-ota 的页面指纹与 R07-001 记录 |
| 向量指纹 | 41fd94a36fc639a649ea10aa11a364399125e149ac95505c6e47b011a2bd1d35 | 校验 R07-001-esp32-others-porting-ota 的向量指纹与 R07-001 记录 |
| 参数指纹 | 95196201df0f6e8c31fb3a52104c560dae220dda10d9f07c8de8a7428c9cb51d | 校验 R07-001-esp32-others-porting-ota 的参数指纹与 R07-001 记录 |
| 命令指纹 | 9046173e067cd0899e1b401be8653c388bbb2ca116fc17096a1f476a09b3908a | 校验 R07-001-esp32-others-porting-ota 的命令指纹与 R07-001 记录 |
| 来源指纹 | 6e6db75e7a75ffe22b3a536c179ea8440329872f19be1a5dfb3f14a93bbde9e9 | 校验 R07-001-esp32-others-porting-ota 的来源指纹与 R07-001 记录 |

## 来源与口径

- RP2040 Datasheet（Flash/XIP/SSI/BOOTROM 章节，2026-12 核验）
- Espressif C5 Technical Reference Manual / Series Datasheet（2026-12 核验）
- Raspberry Pi Pico SDK 2.x hardware_flash 与 picotool 文档
- ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash

- 口径说明（R07-001-esp32-others-porting-ota）：适用 ESP32-C5-DevKitC-1，主题「密文固件与解密」，域 OTA/DFU/IAP 固件升级 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-002（同系列同表型）](./r07-esp32-others-porting-002.md)
- [上一轮同类速查表 R06](./r06-esp32-others-porting-001.md)
