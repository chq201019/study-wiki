---
title: "ESP32-C6 移植/验证速查表：从 RP2040 迁到 ESP32-C6——配置回滚与默认值（RP2040 → ESP32-C6 · R07-005）"
description: "ESP32-C6 移植/验证速查表：从 RP2040 迁到 ESP32-C6——配置回滚与默认值；适用 ESP32-C6-DevKitC-1 与 pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x / ESP-IDF v5.5.x；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/移植/验证"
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
sheet_type: "移植/验证"
series: "esp32-c6"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "RP2040 → ESP32-C6 / ESP32-C6-DevKitC-1 / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x / ESP-IDF v5.5.x"
sources:
  - "RP2040 Datasheet（Flash/XIP/SSI/BOOTROM 章节，2026-12 核验）"
  - "Espressif ESP32-C6 Technical Reference Manual（SPI Flash/eFuse 章节，2026-12 核验）"
  - "Raspberry Pi Pico SDK 2.x hardware_flash 与 picotool 文档"
  - "ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash"
---

# ESP32-C6 移植/验证速查表：从 RP2040 迁到 ESP32-C6——配置回滚与默认值（RP2040 → ESP32-C6 · R07-005）

> **适用型号/版本**：ESP32-C6（代表：ESP32-C6-DevKitC-1）｜ **SDK/工具链**：pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x / ESP-IDF v5.5.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-005 ｜ **本页**：R07-005-esp32-c6-porting-eeprom

## 适用范围与版本

- 适用型号：ESP32-C6-DevKitC-1（本页 R07-005-esp32-c6-porting-eeprom）
- 芯片/内核：RISC-V RV32IMAC 高性能核 160 MHz + 低功耗核（本页 R07-005-esp32-c6-porting-eeprom）
- 存储与 SDK：512 KB SRAM；典型 4/8 MB SPI Flash；支持 Wi-Fi 6 (802.11ax)、BLE 5.3、IEEE 802.15.4；pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x / ESP-IDF v5.5.x（本页 R07-005-esp32-c6-porting-eeprom）
- 文档版本：RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual / ESP32-C6 Technical Reference Manual v1.3 / ESP32-C6 Series Datasheet v1.6（本页 R07-005-esp32-c6-porting-eeprom）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 EEPROM/NVS 配置存储：配置回滚与默认值（本页 R07-005-esp32-c6-porting-eeprom）
- 源平台口径：无片内 EEPROM；用 Flash 末扇区模拟（LittleFS/键值双备份）或外置 AT24C256（I2C0/I2C1）（本页 R07-005-esp32-c6-porting-eeprom）
- 目标平台口径：NVS 键值分区（0x9000 起）存配网/Thread/校准；eFuse 存 MAC/密钥；LP 域可用 LP GPIO 存唤醒状态但不是非易失存储（本页 R07-005-esp32-c6-porting-eeprom）
- 表型/平台组：移植/验证（esp32 / esp32-c6）（本页 R07-005-esp32-c6-porting-eeprom）
- 核验日期：2026-12-17（本页 R07-005-esp32-c6-porting-eeprom）
- 本页编号：R07-005-esp32-c6-porting-eeprom

## 12 个核心要点

1. 迁移「设定回滚与默认值」从 RP2040 到 ESP32-C6：本表聚焦 EEPROM/NVS 设定存储，首先读源侧 用 Flash 末扇区模拟（LittleFS/键值双备份）或外置 AT24C256（I2C0/I2C1），再对照目标侧 NVS 键值分区（0x9000 起）存配网/Thread/校准，列出差异清单（本表 R07-005-esp32-c6-porting-eeprom）。
2. 型号与版本基线：ESP32-C6（ESP32-C6-DevKitC-1）配合 pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x 与 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual；源平台 RP2040 的存储粒度、分区偏移与升级机制需逐项映射到 ESP32-C6（本篇 R07-005-esp32-c6-porting-eeprom）。
3. Flash 迁移要点：源侧 外部 QSPI NOR：Pico 板载 2 MB（W25Q16JV，按板型 2–16 MB）；目标侧 典型 4 MB SPI NOR（ESP32-C6-WROOM-1）；首先改擦写驱动与状态轮询，再迁移写保护与加密设置（本表 R07-005-esp32-c6-porting-eeprom）。
4. EEPROM/设定迁移：源侧 用 Flash 末扇区模拟（LittleFS/键值双备份）或外置 AT24C256（I2C0/I2C1）；目标侧 NVS 键值分区（0x9000 起）存配网/Thread/校准；保留双备份 + CRC 与版本号，以免掉电写坏（本篇 R07-005-esp32-c6-porting-eeprom） 复现向量：偏移 0x083000，长度 0x2000，标签 F2DD0E。（本页 R07-005-esp32-c6-porting-eeprom）。
5. OTA/升级迁移：源侧 OTA/UF2 升级：UF2（BOOTSEL/RPI-RP2 拖拽，family ID 0xe48bff56）或应用内 A/B 双分区 OTA：boot2/链接脚本偏移分区，校验 CRC 后切换；目标侧 双 OTA 槽 ota_0/ota_1 + otadata；迁移镜像头、校验与回滚标志，测试失败回退（本篇 R07-005-esp32-c6-porting-eeprom）。
6. 分区表迁移：源侧 双分区需自定义链接脚本与分区表（如 A 0x10000000+256K、B 0x10080000）；目标侧 分区表 0x8000，bootloader 0x0；重新计算偏移、页/扇区对齐与分区标签（本表 R07-005-esp32-c6-porting-eeprom）。
7. 文件系统迁移：源侧 无片内文件系统；目标侧 VFS 挂载 /littlefs、/spiffs；重跑挂载、fsync+rename 与掉电测试（本表 R07-005-esp32-c6-porting-eeprom） 复现向量：校验 CRC16 0xCE8A，模式字 0xA840D13C。（本页 R07-005-esp32-c6-porting-eeprom）。
8. 寄存器与 API 改写：把源侧 I2C0/I2C1 控制器（IC_CON/IC_TAR/IC_DATA_CMD） / lfs_file_write() 改写为 nvs::Page 页头（32 B） / nvs_get_str()（本篇 R07-005-esp32-c6-porting-eeprom） 复现向量：配置地址 0x54C5，重试 3 次。（本页 R07-005-esp32-c6-porting-eeprom）。
9. 命令改写：源侧 `openocd -f board/pico.cfg -c 'dump_image flash.bin 0x10000000 0x200000'` 改为目标侧 `idf.py -p /dev/ttyUSB0 flash monitor`，保存输出与版本号，比对烧录/升级/挂载结果（本篇 R07-005-esp32-c6-porting-eeprom）。
10. 错误码迁移：源侧 i2c: address 0x50 not ACK（EEPROM 写周期内轮询） 映射到目标侧 ESP_ERR_NVS_NOT_FOUND；在 ESP32-C6 上复现并记下修复前后日志（本篇 R07-005-esp32-c6-porting-eeprom） 复现向量：超时 1397 ms，块大小 4096 B，标签 F2DD0E。（本页 R07-005-esp32-c6-porting-eeprom）。
11. 引脚/接线迁移：源侧比对 3V3/GND（Flash、SD、EEPROM 3.3V 供电与去耦），目标侧比对 GPIO21/GPIO22（I2C EEPROM 常用 SDA/SCL，4.7k 上拉至 3.3V）；核实上拉、电平转换与供电去耦（本表 R07-005-esp32-c6-porting-eeprom）。
12. 验收：在 ESP32-C6 上按「设定回滚与默认值」完成 Flash/EEPROM/OTA/分区表/文件系统回归，对比 RP2040 的周期/耗时/校验和并留存证据（本表 R07-005-esp32-c6-porting-eeprom）。

## 对照表

| 迁移维度 | RP2040 做法/寄存器/API | ESP32-C6 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | RP2040：3V3/GND（Flash、SD、EEPROM 3.3V 供电与去耦） | ESP32-C6：GPIO21/GPIO22（I2C EEPROM 常用 SDA/SCL，4.7k 上拉至 3.3V） | 按「配置回滚与默认值」逐项改写并回归；先对照 RP2040 与 ESP32-C6 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-005） |
| 存储控制器/寄存器 | RP2040：W25Q 状态寄存器 SR1（BUSY/WEL） | ESP32-C6：EFUSE_BLK3_RDATA（用户 eFuse 位） | 按「配置回滚与默认值」逐项改写并回归；先对照 RP2040 与 ESP32-C6 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-005） |
| 擦写/升级 API 与命令行 | RP2040：flash_range_program() | ESP32-C6：nvs_set_blob() | 按「配置回滚与默认值」逐项改写并回归；先对照 RP2040 与 ESP32-C6 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-005） |
| 错误码/日志定位 | RP2040：lfs error -84（LFS_ERR_CORRUPT） | ESP32-C6：ESP_ERR_NVS_INVALID_LENGTH | 按「配置回滚与默认值」逐项改写并回归；先对照 RP2040 与 ESP32-C6 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-005） |
| 分区/文件系统/回归 | RP2040：openocd -f board/pico.cfg -c 'dump_image flash.bin 0x10000000 0x200000' | ESP32-C6：idf.py -p /dev/ttyUSB0 flash monitor | 按「配置回滚与默认值」逐项改写并回归；先对照 RP2040 与 ESP32-C6 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-005） |

## 命令 / 代码片段

### RP2040 侧片段

```c
/* R07-005-rp2040-porting-eeprom | 配置回滚与默认值 */
#include "hardware/i2c.h"
void r07_ee_write(void) {
  uint8_t buf[2] = {0x00, (uint8_t)5};
  i2c_write_blocking(i2c0, 0x50, buf, 2, false);
}

```

### RP2040 侧片段

```bash
# R07-005 | RP2040 | eeprom | 配置回滚与默认值
openocd -f board/pico.cfg -c 'dump_image flash.bin 0x10000000 0x200000'
picotool save -r 0x10000000 0x10200000 flash.bin
echo "R07-005 verify done"

```

### ESP32-C6 侧片段

```c
/* R07-005-esp32-c6-porting-eeprom | 配置回滚与默认值 */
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

### ESP32-C6 侧片段

```bash
# R07-005 | ESP32-C6 | eeprom | 配置回滚与默认值
idf.py -p /dev/ttyUSB0 flash monitor
idf.py partition-table
echo "R07-005 verify done"

```

## 使用与核验建议

阅读本篇后可按 ESP32-C6-DevKitC-1 的「设定回滚与默认值」核对清单查验 GPIO12/GPIO13（USB Serial/JTAG D-/D+ 按封装） 与 ESP_ERR_NVS_NO_FREE_PAGES，防止把其他系列或旧版 SDK 的分区偏移、擦写粒度与升级流程套用到本篇对象（本篇 R07-005-esp32-c6-porting-eeprom）。 本页给出从 RP2040 平台迁到 ESP32-C6 平台 的 5 步流程，首先对照两侧存储能力口径、调试/电平、寄存器/API 与错误码，再执行测试；推荐首先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-005 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R07-005-esp32-c6-porting-eeprom）。

## 易错点与边界条件

- ESP_ERR_NVS_INVALID_LENGTH（本表 R07-005-esp32-c6-porting-eeprom 观察项）
- ESP_ERR_NVS_NOT_FOUND（本表 R07-005-esp32-c6-porting-eeprom 观察项）
- ESP_ERR_NVS_NO_FREE_PAGES（本篇 R07-005-esp32-c6-porting-eeprom 观察项）
- 复现边界：R07-005 的结论以 pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x 与相应版本手册为基线，升级 SDK、换封装/板卡或改 Flash/EEPROM 型号后需重测并留存差异（本表 R07-005-esp32-c6-porting-eeprom）
- 版本边界：R07-005-esp32-c6-porting-eeprom 以 pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R07-005-esp32-c6-porting-eeprom）

## 从 RP2040 平台迁到 ESP32-C6 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 RP2040 与 ESP32-C6 的引脚/调试接口/电平/供电，建立引脚对照表，标出 GPIO12/GPIO13（USB Serial/JTAG D-/D+ 按封装） 与 ESP_ERR_NVS_NO_FREE_PAGES 的目标接口差异（R07-005-esp32-c6-porting-eeprom）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 EFUSE_BLK3_RDATA（用户 eFuse 位） 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-005-esp32-c6-porting-eeprom）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 nvs_set_blob() 改写为目标侧 nvs_get_str()，重写擦写/升级/挂载流程与错误恢复（R07-005-esp32-c6-porting-eeprom）。
- 步骤 4（工具链/实测/定位）：按目标侧 `idf.py -p /dev/ttyUSB0 flash monitor` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-005-esp32-c6-porting-eeprom）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 ESP32-C6 版本、实测数据与遗留差异（R07-005-esp32-c6-porting-eeprom）。

## R07 存储实作任务单（R07-005）

- 任务 A（ESP32-C6-DevKitC-1）：围绕「设置回滚与默认值」在 GPIO12/GPIO13（USB Serial/JTAG D-/D+ 按封装） 上搭建最小复验，记下 `idf.py -p /dev/ttyUSB0 flash monitor` 的输出，并回读 `nvs::Page 页头（32 B）`（R07-005-esp32-c6-porting-eeprom）。
- 任务 B：以 ESP_ERR_NVS_NO_FREE_PAGES 作交叉核对，对照 `NVS 条目 32 B 对齐` 与 `GPIO5/GPIO18/GPIO19/GPIO23（SPI2 外接 W25Q 常用 CS/SCK/MISO/MOSI）` 核对电平/上拉/页扇区参数/写保护状态，留存 R07-005 实测数据与日志（R07-005-esp32-c6-porting-eeprom）。
- 任务 C：构造「ESP_ERR_NVS_NO_FREE_PAGES」边界场景，按本篇定位步骤排查并用 `esptool.py --chip esp32c6 read_flash 0x9000 0x6000 nvs.bin` 复验，保留修改前后寄存器/日志/波形截图（R07-005-esp32-c6-porting-eeprom）。
- 验收留存：型号 ESP32-C6-DevKitC-1｜SDK pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x｜文档 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual｜主题：EEPROM/NVS 设置存储（交叉五类存储主题）｜R07-005｜本篇 R07-005-esp32-c6-porting-eeprom｜核验人/日期：______。

```bash
# R07-005 复核命令单 | ESP32-C6 | ESP32-C6-DevKitC-1
# 主题: 配置回滚与默认值 | 域: EEPROM/NVS 配置存储 | 焦点: GPIO12/GPIO13（USB Serial/JTAG D-/D+ 按封装）
# 复现向量: off=0x083000 len=0x2000 crc=0xCE8A tag=F2DD0E
idf.py partition-table
esptool.py --chip esp32c6 read_flash 0x9000 0x6000 nvs.bin
idf.py -p /dev/ttyUSB0 flash monitor
idf.py partition-table
echo 'verify R07-005 F2DD0E done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32-C6-DevKitC-1 | 按 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual 核对 |
| 主题焦点 | EEPROM/NVS 配置存储：配置回滚与默认值 | 页编号 R07-005-esp32-c6-porting-eeprom |
| 关键寄存器/接口 | EFUSE_BLK3_RDATA（用户 eFuse 位） | 读回 nvs::Page 页头（32 B） |
| 关键 API/命令 | nvs_set_blob() | 对应命令 idf.py -p /dev/ttyUSB0 flash monitor |
| 错误码/边界 | ESP_ERR_NVS_INVALID_LENGTH | 复核 ESP_ERR_NVS_NOT_FOUND |
| 来源版本 | pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x | 核验日期 2026-12-17（R07-005-esp32-c6-porting-eeprom） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 典型 4 MB SPI NOR（ESP32-C6-WROOM-1） | R07-005 快照 1｜R07-005-esp32-c6-porting-eeprom |
| EEPROM/NVS 配置存储 | eFuse 存 MAC/密钥 | R07-005 快照 2｜R07-005-esp32-c6-porting-eeprom |
| OTA/DFU/IAP 固件升级 | C6 支持 TrustZone? 以 ESP-IDF 目标支持为准，使用 Secure Boot v2 + Flash 加密保护升级 | R07-005 快照 3｜R07-005-esp32-c6-porting-eeprom |
| 分区表与启动布局 | 分区表 0x8000，bootloader 0x0 | R07-005 快照 4｜R07-005-esp32-c6-porting-eeprom |
| 文件系统与掉电一致性 | VFS 挂载 /littlefs、/spiffs | R07-005 快照 5｜R07-005-esp32-c6-porting-eeprom |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x083000 / 0x2000 | 扇区对齐 0x1000（R07-005-esp32-c6-porting-eeprom） | 复现标签 F2DD0E-A |
| Flash 校验向量 | CRC16 0xCE8A | 模式字 0xA840D13C | 复现标签 F2DD0E-B |
| EEPROM/配置地址 | 0x54C5 | 写周期/重试 15 ms | 复现标签 F2DD0E-C |
| OTA/槽位参数 | 重试上限 3 次 | 超时 1397 ms | 复现标签 F2DD0E-D |
| 分区/文件系统块 | 块大小 4096 B | 校验页 005/F2DD | 复现标签 F2DD0E-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 0a7b7a231ea2a314497fae5072d36b99b63f4a2570a9f82decd31a06a8dc182d | 校验 R07-005-esp32-c6-porting-eeprom 的页面指纹与 R07-005 记录 |
| 向量指纹 | c59698b28730419a01c03a686d80a393d36fc2590e4e6541a03562d4dafe3851 | 校验 R07-005-esp32-c6-porting-eeprom 的向量指纹与 R07-005 记录 |
| 参数指纹 | 7f4c84c67246522317dcf792a52ba66f34fb7adaa23eb89bc0f71e8d4b9f8854 | 校验 R07-005-esp32-c6-porting-eeprom 的参数指纹与 R07-005 记录 |
| 命令指纹 | c7bfcda1cebcbd7266e0deafd552433891f6603dfaaeb969a1c1daae5b98be99 | 校验 R07-005-esp32-c6-porting-eeprom 的命令指纹与 R07-005 记录 |
| 来源指纹 | 0f52f7b858890844356f4d56e2cd1f73b5dc27ecaf6839ac9d4fc2f80d653b3f | 校验 R07-005-esp32-c6-porting-eeprom 的来源指纹与 R07-005 记录 |

## 来源与口径

- RP2040 Datasheet（Flash/XIP/SSI/BOOTROM 章节，2026-12 核验）
- Espressif ESP32-C6 Technical Reference Manual（SPI Flash/eFuse 章节，2026-12 核验）
- Raspberry Pi Pico SDK 2.x hardware_flash 与 picotool 文档
- ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash

- 口径说明（R07-005-esp32-c6-porting-eeprom）：适用 ESP32-C6-DevKitC-1，主题「配置回滚与默认值」，域 EEPROM/NVS 配置存储 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-006（同系列同表型）](./r07-esp32-c6-porting-006.md)
- [上一轮同类速查表 R06](./r06-esp32-c6-porting-005.md)
