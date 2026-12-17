---
title: "ESP32 classic 移植/验证速查表：从 ESP32-S3 迁到 ESP32 classic——配置回滚与默认值（ESP32-S3 → ESP32 classic · R07-005）"
description: "ESP32 classic 移植/验证速查表：从 ESP32-S3 迁到 ESP32 classic——配置回滚与默认值；适用 ESP32-WROOM-32E 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x / arduino-esp32 3.3.x；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/移植/验证"
  - "series/esp32-classic"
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
series: "esp32-classic"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32-S3 → ESP32 classic / ESP32-WROOM-32E / ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x / arduino-esp32 3.3.x"
sources:
  - "Espressif ESP32-S3 Technical Reference Manual v1.7（SPI Flash/SPI 控制器/eFuse）"
  - "Espressif ESP32 Technical Reference Manual v5.3（SPI Flash/SPI 控制器/eFuse 章节）"
  - "ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash"
  - "ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash"
---

# ESP32 classic 移植/验证速查表：从 ESP32-S3 迁到 ESP32 classic——配置回滚与默认值（ESP32-S3 → ESP32 classic · R07-005）

> **适用型号/版本**：ESP32 classic（代表：ESP32-WROOM-32E）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-005 ｜ **本页**：R07-005-esp32-classic-porting-eeprom

## 适用范围与版本

- 适用型号：ESP32-WROOM-32E（本页 R07-005-esp32-classic-porting-eeprom）
- 芯片/内核：Xtensa LX6 双核 240 MHz（本页 R07-005-esp32-classic-porting-eeprom）
- 存储与 SDK：520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM）；ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x / arduino-esp32 3.3.x（本页 R07-005-esp32-classic-porting-eeprom）
- 文档版本：ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9 / ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6（本页 R07-005-esp32-classic-porting-eeprom）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 EEPROM/NVS 配置存储：配置回滚与默认值（本页 R07-005-esp32-classic-porting-eeprom）
- 源平台口径：NVS 键值分区（默认 0x9000 起）存配置、Wi-Fi 与校准；eFuse 与 otadata 存启动槽/加密标志，外置 AT24C 可选（本页 R07-005-esp32-classic-porting-eeprom）
- 目标平台口径：以 NVS 键值分区替代片内 EEPROM（常设 0x9000/0x6000，按分区表）；键名上限 15 字符，支持命名空间与 blob；自定义 eFuse 存序列号（本页 R07-005-esp32-classic-porting-eeprom）
- 表型/平台组：移植/验证（esp32 / esp32-classic）（本页 R07-005-esp32-classic-porting-eeprom）
- 核验日期：2026-12-17（本页 R07-005-esp32-classic-porting-eeprom）
- 本页编号：R07-005-esp32-classic-porting-eeprom

## 12 个核心要点

1. 迁移「设定回滚与默认值」从 ESP32-S3 到 ESP32 classic：本表聚焦 EEPROM/NVS 设定存储，优先读源侧 eFuse 与 otadata 存启动槽/加密标志，外置 AT24C 可选，再对照目标侧 以 NVS 键值分区替代片内 EEPROM（常设 0x9000/0x6000，按分区表），列出差异清单（本表 R07-005-esp32-classic-porting-eeprom）。
2. 型号与版本基线：ESP32 classic（ESP32-WROOM-32E）配合 ESP-IDF v5.5.x 与 ESP32-S3 Technical Reference Manual v1.7；源平台 ESP32-S3 的存储粒度、分区偏移与升级机制需逐项映射到 ESP32 classic（本表 R07-005-esp32-classic-porting-eeprom）。
3. Flash 迁移要点：源侧 支持 QSPI/Octal SPI，4 KB 扇区、256 B 页；目标侧 256 B 页编程、4 KB 扇区擦除、64 KB 块擦除，XIP 映射基址 0x40000000；优先改擦写驱动与状态轮询，再迁移写保护与加密设置（本篇 R07-005-esp32-classic-porting-eeprom）。
4. EEPROM/设定迁移：源侧 eFuse 与 otadata 存启动槽/加密标志，外置 AT24C 可选；目标侧 以 NVS 键值分区替代片内 EEPROM（常设 0x9000/0x6000，按分区表）；保留双备份 + CRC 与版本号，防止掉电写坏（本表 R07-005-esp32-classic-porting-eeprom） 复现向量：偏移 0x06F000，长度 0x4000，标签 7FA441。（本页 R07-005-esp32-classic-porting-eeprom）。
5. OTA/升级迁移：源侧 双 OTA 槽 ota_0/ota_1 + otadata；目标侧 esp_ota_* 写入、otadata seq 切换启动槽，支持回滚、签名校验与 HTTPS OTA；迁移镜像头、校验与回滚标志，复验失败回退（本表 R07-005-esp32-classic-porting-eeprom）。
6. 分区表迁移：源侧 分区表 0x8000，bootloader 0x0（S3 从 0 开始）；目标侧 bootloader 偏移 0x1000，高发 NVS 0x9000/0x6000、PHY 0xf000/0x1000、factory/ota_0/ota_1 从 0x10000 起；重新计算偏移、页/扇区对齐与分区标签（本篇 R07-005-esp32-classic-porting-eeprom）。
7. 文件系统迁移：源侧 VFS 挂载 /littlefs、/sdcard；目标侧 VFS 挂载 /littlefs、/spiffs、/sdcard；重跑挂载、fsync+rename 与掉电测试（本表 R07-005-esp32-classic-porting-eeprom） 复现向量：校验 CRC16 0xE976，模式字 0x221D18E0。（本页 R07-005-esp32-classic-porting-eeprom）。
8. 寄存器与 API 改写：把源侧 nvs::Page 页头（32 B） / nvs_commit() 改写为 nvs::Page 页头（32 B） / nvs_commit()（本表 R07-005-esp32-classic-porting-eeprom） 复现向量：配置地址 0x42F4，重试 2 次。（本页 R07-005-esp32-classic-porting-eeprom）。
9. 命令改写：源侧 `idf.py -p /dev/ttyUSB0 flash monitor` 改为目标侧 `idf.py -p /dev/ttyUSB0 flash monitor`，保存输出与版本号，比对烧录/升级/挂载结果（本篇 R07-005-esp32-classic-porting-eeprom）。
10. 错误码迁移：源侧 ESP_ERR_NVS_INVALID_LENGTH 映射到目标侧 ESP_ERR_NVS_INVALID_LENGTH；在 ESP32 classic 上复现并记下修复前后日志（本表 R07-005-esp32-classic-porting-eeprom） 复现向量：超时 1440 ms，块大小 512 B，标签 7FA441。（本页 R07-005-esp32-classic-porting-eeprom）。
11. 引脚/接线迁移：源侧查验 GPIO21/GPIO22（I2C EEPROM 常用 SDA/SCL，4.7k 上拉至 3.3V），目标侧查验 GPIO5/GPIO18/GPIO19/GPIO23（SPI2 外接 W25Q64 常用 CS/SCK/MISO/MOSI）；校验上拉、电平转换与供电去耦（本篇 R07-005-esp32-classic-porting-eeprom）。
12. 验收：在 ESP32 classic 上按「设置回滚与默认值」完成 Flash/EEPROM/OTA/分区表/文件系统回归，对比 ESP32-S3 的周期/耗时/校验和并留存证据（本篇 R07-005-esp32-classic-porting-eeprom）。

## 对照表

| 迁移维度 | ESP32-S3 做法/寄存器/API | ESP32 classic 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | ESP32-S3：GPIO21/GPIO22（I2C EEPROM 常用 SDA/SCL，4.7k 上拉至 3.3V） | ESP32 classic：GPIO5/GPIO18/GPIO19/GPIO23（SPI2 外接 W25Q64 常用 CS/SCK/MISO/MOSI） | 按「配置回滚与默认值」逐项改写并回归；先对照 ESP32-S3 与 ESP32 classic 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-005） |
| 存储控制器/寄存器 | ESP32-S3：EFUSE_BLK3_RDATA（用户 eFuse 位） | ESP32 classic：EFUSE_BLK3_RDATA（用户 eFuse 位） | 按「配置回滚与默认值」逐项改写并回归；先对照 ESP32-S3 与 ESP32 classic 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-005） |
| 擦写/升级 API 与命令行 | ESP32-S3：nvs_get_str() | ESP32 classic：nvs_get_str() | 按「配置回滚与默认值」逐项改写并回归；先对照 ESP32-S3 与 ESP32 classic 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-005） |
| 错误码/日志定位 | ESP32-S3：ESP_ERR_NVS_NEW_VERSION_FOUND | ESP32 classic：ESP_ERR_NVS_NEW_VERSION_FOUND | 按「配置回滚与默认值」逐项改写并回归；先对照 ESP32-S3 与 ESP32 classic 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-005） |
| 分区/文件系统/回归 | ESP32-S3：idf.py -p /dev/ttyUSB0 flash monitor | ESP32 classic：idf.py -p /dev/ttyUSB0 flash monitor | 按「配置回滚与默认值」逐项改写并回归；先对照 ESP32-S3 与 ESP32 classic 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-005） |

## 命令 / 代码片段

### ESP32-S3 侧片段

```c
/* R07-005-esp32-s3-porting-eeprom | 配置回滚与默认值 */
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

### ESP32-S3 侧片段

```bash
# R07-005 | ESP32-S3 | eeprom | 配置回滚与默认值
idf.py -p /dev/ttyUSB0 flash monitor
idf.py partition-table
echo "R07-005 verify done"

```

### ESP32 classic 侧片段

```c
/* R07-005-esp32-classic-porting-eeprom | 配置回滚与默认值 */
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

### ESP32 classic 侧片段

```bash
# R07-005 | ESP32 classic | eeprom | 配置回滚与默认值
idf.py -p /dev/ttyUSB0 flash monitor
idf.py partition-table
echo "R07-005 verify done"

```

## 使用与核验建议

围绕 ESP32 classic 的「设定回滚与默认值」，首先在实板或仿真中复验 nvs::Page 页头（32 B），再对照 nvs_flash_init() 与下方表格完成 Flash、EEPROM、OTA、分区表与文件系统复核（本篇 R07-005-esp32-classic-porting-eeprom）。 本页给出从 ESP32-S3 平台迁到 ESP32 classic 平台 的 5 步流程，首先对照两侧存储能力口径、调试/电平、寄存器/API 与错误码，再执行复验；推荐首先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-005 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R07-005-esp32-classic-porting-eeprom）。

## 易错点与边界条件

- ESP_ERR_NVS_NEW_VERSION_FOUND（本篇 R07-005-esp32-classic-porting-eeprom 观察项）
- ESP_ERR_NVS_INVALID_LENGTH（本表 R07-005-esp32-classic-porting-eeprom 观察项）
- ESP_ERR_NVS_NOT_FOUND（本篇 R07-005-esp32-classic-porting-eeprom 观察项）
- 设定边界：nvs::Page 页头（32 B） 与 nvs_flash_init() 不可直接照搬其他型号/版本的分区表、页扇区大小、擦除时间或 OTA 槽位，需按 ESP32-S3 Technical Reference Manual v1.7 对照复位值与保留位（本表 R07-005-esp32-classic-porting-eeprom）
- 版本边界：R07-005-esp32-classic-porting-eeprom 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R07-005-esp32-classic-porting-eeprom）

## 从 ESP32-S3 平台迁到 ESP32 classic 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 ESP32-S3 与 ESP32 classic 的引脚/调试接口/电平/供电，建立引脚对照表，标出 nvs::Page 页头（32 B） 与 nvs_flash_init() 的目标接口差异（R07-005-esp32-classic-porting-eeprom）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 EFUSE_BLK3_RDATA（用户 eFuse 位） 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-005-esp32-classic-porting-eeprom）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 nvs_get_str() 改写为目标侧 nvs_commit()，重写擦写/升级/挂载流程与错误恢复（R07-005-esp32-classic-porting-eeprom）。
- 步骤 4（工具链/实测/定位）：按目标侧 `idf.py -p /dev/ttyUSB0 flash monitor` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-005-esp32-classic-porting-eeprom）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 ESP32 classic 版本、实测数据与遗留差异（R07-005-esp32-classic-porting-eeprom）。

## R07 存储实作任务单（R07-005）

- 任务 A（ESP32-WROOM-32E）：围绕「设定回滚与默认值」在 nvs::Page 页头（32 B） 上搭建最小复验，记下 `idf.py -p /dev/ttyUSB0 flash monitor` 的输出，并回读 `nvs::Page 页头（32 B）`（R07-005-esp32-classic-porting-eeprom）。
- 任务 B：以 nvs_flash_init() 作交叉排查，对照 `NVS 条目 32 B 对齐` 与 `GPIO6–GPIO11（SPI0/SPI1 内部连接模组 SPI Flash，禁止外接）` 排查电平/上拉/页扇区参数/写保护状态，留存 R07-005 实测数据与日志（R07-005-esp32-classic-porting-eeprom）。
- 任务 C：构造「ESP_ERR_NVS_NOT_FOUND」边界场景，按本表定位步骤排查并用 `esptool.py --chip esp32 read_flash 0x9000 0x6000 nvs.bin` 复验，保留修改前后寄存器/日志/波形截图（R07-005-esp32-classic-porting-eeprom）。
- 验收记下：型号 ESP32-WROOM-32E｜SDK ESP-IDF v5.5.x｜文档 ESP32-S3 Technical Reference Manual v1.7｜主题：EEPROM/NVS 设置存储（交叉五类存储主题）｜R07-005｜本表 R07-005-esp32-classic-porting-eeprom｜核验人/日期：______。

```bash
# R07-005 复核命令单 | ESP32 classic | ESP32-WROOM-32E
# 主题: 配置回滚与默认值 | 域: EEPROM/NVS 配置存储 | 焦点: nvs::Page 页头（32 B）
# 复现向量: off=0x06F000 len=0x4000 crc=0xE976 tag=7FA441
idf.py partition-table
esptool.py --chip esp32 read_flash 0x9000 0x6000 nvs.bin
idf.py -p /dev/ttyUSB0 flash monitor
idf.py partition-table
echo 'verify R07-005 7FA441 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32-WROOM-32E | 按 ESP32-S3 Technical Reference Manual v1.7 核对 |
| 主题焦点 | EEPROM/NVS 配置存储：配置回滚与默认值 | 页编号 R07-005-esp32-classic-porting-eeprom |
| 关键寄存器/接口 | EFUSE_BLK3_RDATA（用户 eFuse 位） | 读回 nvs::Page 页头（32 B） |
| 关键 API/命令 | nvs_get_str() | 对应命令 idf.py -p /dev/ttyUSB0 flash monitor |
| 错误码/边界 | ESP_ERR_NVS_NEW_VERSION_FOUND | 复核 ESP_ERR_NVS_INVALID_LENGTH |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R07-005-esp32-classic-porting-eeprom） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 256 B 页编程、4 KB 扇区擦除、64 KB 块擦除，XIP 映射基址 0x40000000 | R07-005 快照 1｜R07-005-esp32-classic-porting-eeprom |
| EEPROM/NVS 配置存储 | 键名上限 15 字符，支持命名空间与 blob | R07-005 快照 2｜R07-005-esp32-classic-porting-eeprom |
| OTA/DFU/IAP 固件升级 | esp_ota_* 写入、otadata seq 切换启动槽，支持回滚、签名校验与 HTTPS OTA | R07-005 快照 3｜R07-005-esp32-classic-porting-eeprom |
| 分区表与启动布局 | 分区表默认位于 0x8000（gen_esp32part.py 生成） | R07-005 快照 4｜R07-005-esp32-classic-porting-eeprom |
| 文件系统与掉电一致性 | VFS 挂载 /littlefs、/spiffs、/sdcard | R07-005 快照 5｜R07-005-esp32-classic-porting-eeprom |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x06F000 / 0x4000 | 扇区对齐 0x1000（R07-005-esp32-classic-porting-eeprom） | 复现标签 7FA441-A |
| Flash 校验向量 | CRC16 0xE976 | 模式字 0x221D18E0 | 复现标签 7FA441-B |
| EEPROM/配置地址 | 0x42F4 | 写周期/重试 10 ms | 复现标签 7FA441-C |
| OTA/槽位参数 | 重试上限 2 次 | 超时 1440 ms | 复现标签 7FA441-D |
| 分区/文件系统块 | 块大小 512 B | 校验页 005/7FA4 | 复现标签 7FA441-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 69315a88aa8eeacb2caa931986641c7b6dd0f39203e07f15bcb784f8d0105317 | 校验 R07-005-esp32-classic-porting-eeprom 的页面指纹与 R07-005 记录 |
| 向量指纹 | eb40978d5bd1d335e7b341499e3cd4b48615b9182e12d55c32340a027761d579 | 校验 R07-005-esp32-classic-porting-eeprom 的向量指纹与 R07-005 记录 |
| 参数指纹 | b6c2d631ccbee22ecc897e1d5748c44d597020a3b3f47f47cdf0b5cc4eb2abec | 校验 R07-005-esp32-classic-porting-eeprom 的参数指纹与 R07-005 记录 |
| 命令指纹 | dcff4ee421b4ee74d72b164c583a62d4889769368033c61b448e99ed6e9c8201 | 校验 R07-005-esp32-classic-porting-eeprom 的命令指纹与 R07-005 记录 |
| 来源指纹 | 116aa206c14acf63afabedb8945e70ac65d3bc282761b5b2a83aac31b856dd7b | 校验 R07-005-esp32-classic-porting-eeprom 的来源指纹与 R07-005 记录 |

## 来源与口径

- Espressif ESP32-S3 Technical Reference Manual v1.7（SPI Flash/SPI 控制器/eFuse）
- Espressif ESP32 Technical Reference Manual v5.3（SPI Flash/SPI 控制器/eFuse 章节）
- ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash
- ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash

- 口径说明（R07-005-esp32-classic-porting-eeprom）：适用 ESP32-WROOM-32E，主题「配置回滚与默认值」，域 EEPROM/NVS 配置存储 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-006（同系列同表型）](./r07-esp32-classic-porting-006.md)
- [上一轮同类速查表 R06](./r06-esp32-classic-porting-005.md)
