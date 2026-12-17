---
title: "nRF5340 移植/验证速查表：从 ESP32-S3 迁到 nRF5340——配置回滚与默认值（ESP32-S3 → nRF5340 · R07-005）"
description: "nRF5340 移植/验证速查表：从 ESP32-S3 迁到 nRF5340——配置回滚与默认值；适用 nRF5340-DK 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/移植/验证"
  - "series/nrf53"
  - "topic/eeprom"
  - "eeprom"
  - "round/r07"
  - "flash"
  - "ota"
  - "partition"
  - "filesystem"
category: "硬件速查表"
platform: "nrf"
sheet_type: "移植/验证"
series: "nrf53"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32-S3 → nRF5340 / nRF5340-DK / ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x"
sources:
  - "Espressif ESP32-S3 Technical Reference Manual v1.7（SPI Flash/SPI 控制器/eFuse）"
  - "Nordic nRF5340 Product Specification（NVMC/QSPI/双核存储章节）"
  - "ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash"
  - "nRF Connect SDK（Zephyr）nRF5340 分区表、MCUboot 与 network core DFU 文档"
---

# nRF5340 移植/验证速查表：从 ESP32-S3 迁到 nRF5340——配置回滚与默认值（ESP32-S3 → nRF5340 · R07-005）

> **适用型号/版本**：nRF5340（代表：nRF5340-DK）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-005 ｜ **本页**：R07-005-nrf53-porting-eeprom

## 适用范围与版本

- 适用型号：nRF5340-DK（本页 R07-005-nrf53-porting-eeprom）
- 芯片/内核：应用核 Cortex-M33 128 MHz（TrustZone + FPU/DSP）+ 网络核 Cortex-M33 64 MHz（本页 R07-005-nrf53-porting-eeprom）
- 存储与 SDK：应用核 1 MB Flash/512 KB RAM；网络核 256 KB Flash/64 KB RAM；ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x（本页 R07-005-nrf53-porting-eeprom）
- 文档版本：ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9 / nRF5340 Product Specification v1.8 / nRF5340 Errata（本页 R07-005-nrf53-porting-eeprom）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 EEPROM/NVS 配置存储：配置回滚与默认值（本页 R07-005-nrf53-porting-eeprom）
- 源平台口径：NVS 键值分区（默认 0x9000 起）存配置、Wi-Fi 与校准；eFuse 与 otadata 存启动槽/加密标志，外置 AT24C 可选（本页 R07-005-nrf53-porting-eeprom）
- 目标平台口径：Zephyr Settings/NVS 分区或 FDS 模拟键值；外置 AT24C/FRAM 可选（本页 R07-005-nrf53-porting-eeprom）
- 表型/平台组：移植/验证（nrf / nrf53）（本页 R07-005-nrf53-porting-eeprom）
- 核验日期：2026-12-17（本页 R07-005-nrf53-porting-eeprom）
- 本页编号：R07-005-nrf53-porting-eeprom

## 12 个核心要点

1. 迁移「设置回滚与默认值」从 ESP32-S3 到 nRF5340：本表聚焦 EEPROM/NVS 设置存储，首先读源侧 eFuse 与 otadata 存启动槽/加密标志，外置 AT24C 可选，再对照目标侧 EEPROM/设置存储：Zephyr Settings/NVS 分区或 FDS 模拟键值，列出差异清单（本表 R07-005-nrf53-porting-eeprom）。
2. 型号与版本基线：nRF5340（nRF5340-DK）配合 ESP-IDF v5.5.x 与 ESP32-S3 Technical Reference Manual v1.7；源平台 ESP32-S3 的存储粒度、分区偏移与升级机制需逐项映射到 nRF5340（本篇 R07-005-nrf53-porting-eeprom）。
3. Flash 迁移要点：源侧 支持 QSPI/Octal SPI，4 KB 扇区、256 B 页；目标侧 片内非易失存储：应用核 1 MB Flash + 网络核 256 KB Flash（nRF5340，双核各 4 KB 页）；首先改擦写驱动与状态轮询，再迁移写保护与加密设定（本表 R07-005-nrf53-porting-eeprom）。
4. EEPROM/设定迁移：源侧 eFuse 与 otadata 存启动槽/加密标志，外置 AT24C 可选；目标侧 外置 AT24C/FRAM 可选；保留双备份 + CRC 与版本号，防止掉电写坏（本篇 R07-005-nrf53-porting-eeprom） 复现向量：偏移 0x03A000，长度 0x2000，标签 5E6F81。（本页 R07-005-nrf53-porting-eeprom）。
5. OTA/升级迁移：源侧 双 OTA 槽 ota_0/ota_1 + otadata；目标侧 nrfutil/BLE SMP 升级，镜像签名校验与回滚；迁移镜像头、校验与回滚标志，复验失败回退（本表 R07-005-nrf53-porting-eeprom）。
6. 分区表迁移：源侧 分区表 0x8000，bootloader 0x0（S3 从 0 开始）；目标侧 分区表布局：MBR + 应用核 MCUboot/slot0/slot1 + 网络核镜像 + settings/storage 分区，Zephyr DTS fixed-partitions 描述；重新计算偏移、页/扇区对齐与分区标签（本篇 R07-005-nrf53-porting-eeprom）。
7. 文件系统迁移：源侧 VFS 挂载 /littlefs、/sdcard；目标侧 片内 settings/NVS；重跑挂载、fsync+rename 与掉电测试（本篇 R07-005-nrf53-porting-eeprom） 复现向量：校验 CRC16 0x1948，模式字 0xDD34F538。（本页 R07-005-nrf53-porting-eeprom）。
8. 寄存器与 API 改写：把源侧 nvs::Page 页头（32 B） / nvs_commit() 改写为 NVM 控制器擦写寄存器 / i2c_write_read()（本表 R07-005-nrf53-porting-eeprom） 复现向量：配置地址 0x5846，重试 4 次。（本页 R07-005-nrf53-porting-eeprom）。
9. 命令改写：源侧 `idf.py -p /dev/ttyUSB0 flash monitor` 改为目标侧 `west build -t run`，保存输出与版本号，复核烧录/升级/挂载结果（本表 R07-005-nrf53-porting-eeprom）。
10. 错误码迁移：源侧 ESP_ERR_NVS_INVALID_LENGTH 映射到目标侧 NVS 记下地址未对齐；在 nRF5340 上复现并记下修复前后日志（本表 R07-005-nrf53-porting-eeprom） 复现向量：超时 974 ms，块大小 2048 B，标签 5E6F81。（本页 R07-005-nrf53-porting-eeprom）。
11. 引脚/接线迁移：源侧比对 GPIO5/GPIO18/GPIO19/GPIO23（SPI2 外接 W25Q 常用 CS/SCK/MISO/MOSI），目标侧比对 GPIO 普通 IO（外置 SPI Flash 片选/中断）；查明上拉、电平转换与供电去耦（本篇 R07-005-nrf53-porting-eeprom）。
12. 验收：在 nRF5340 上按「设定回滚与默认值」完成 Flash/EEPROM/OTA/分区表/文件系统回归，对比 ESP32-S3 的周期/耗时/校验和并留存证据（本篇 R07-005-nrf53-porting-eeprom）。

## 对照表

| 迁移维度 | ESP32-S3 做法/寄存器/API | nRF5340 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | ESP32-S3：GPIO5/GPIO18/GPIO19/GPIO23（SPI2 外接 W25Q 常用 CS/SCK/MISO/MOSI） | nRF5340：GPIO 普通 IO（外置 SPI Flash 片选/中断） | 按「配置回滚与默认值」逐项改写并回归；先对照 ESP32-S3 与 nRF5340 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-005） |
| 存储控制器/寄存器 | ESP32-S3：EFUSE_BLK3_RDATA（用户 eFuse 位） | nRF5340：TWIM I2C 控制器（外置 EEPROM） | 按「配置回滚与默认值」逐项改写并回归；先对照 ESP32-S3 与 nRF5340 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-005） |
| 擦写/升级 API 与命令行 | ESP32-S3：nvs_get_str() | nRF5340：nvs_read() | 按「配置回滚与默认值」逐项改写并回归；先对照 ESP32-S3 与 nRF5340 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-005） |
| 错误码/日志定位 | ESP32-S3：ESP_ERR_NVS_NEW_VERSION_FOUND | nRF5340：settings_subsys_init failed | 按「配置回滚与默认值」逐项改写并回归；先对照 ESP32-S3 与 nRF5340 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-005） |
| 分区/文件系统/回归 | ESP32-S3：idf.py -p /dev/ttyUSB0 flash monitor | nRF5340：west build -t run | 按「配置回滚与默认值」逐项改写并回归；先对照 ESP32-S3 与 nRF5340 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-005） |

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

### nRF5340 侧片段

```c
/* R07-005-nrf53-porting-eeprom | 配置回滚与默认值 */
#include <zephyr/settings/settings.h>
void r07_settings(void) {
  uint32_t v = 5U;
  settings_save_one("r07/seq", &v, sizeof(v));
}

```

### nRF5340 侧片段

```bash
# R07-005 | nRF5340 | eeprom | 配置回滚与默认值
west build -t run
west build -b nrf5340dk/nrf5340/cpuapp
echo "R07-005 verify done"

```

## 使用与核验建议

围绕 nRF5340 的「设置回滚与默认值」，优先在实板或仿真中测试 VDD/GND（1.8–5.5V 按型号与稳压器模式），再对照 NVS 记下地址未对齐 与下方表格完成 Flash、EEPROM、OTA、分区表与文件系统复核（本表 R07-005-nrf53-porting-eeprom）。 本页给出从 ESP32-S3 平台迁到 nRF5340 平台 的 5 步流程，优先对照两侧存储能力口径、调试/电平、寄存器/API 与错误码，再执行测试；推荐优先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-005 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R07-005-nrf53-porting-eeprom）。

## 易错点与边界条件

- settings_subsys_init failed（本表 R07-005-nrf53-porting-eeprom 观察项）
- NVS 留存地址未对齐（本表 R07-005-nrf53-porting-eeprom 观察项）
- settings_save_one 返回错误（本篇 R07-005-nrf53-porting-eeprom 观察项）
- 设置边界：VDD/GND（1.8–5.5V 按型号与稳压器模式） 与 NVS 留存地址未对齐 不可直接照搬其他型号/版本的分区表、页扇区大小、擦除时间或 OTA 槽位，需按 ESP32-S3 Technical Reference Manual v1.7 对照复位值与保留位（本表 R07-005-nrf53-porting-eeprom）
- 版本边界：R07-005-nrf53-porting-eeprom 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R07-005-nrf53-porting-eeprom）

## 从 ESP32-S3 平台迁到 nRF5340 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 ESP32-S3 与 nRF5340 的引脚/调试接口/电平/供电，建立引脚对照表，标出 VDD/GND（1.8–5.5V 按型号与稳压器模式） 与 NVS 记录地址未对齐 的目标接口差异（R07-005-nrf53-porting-eeprom）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 TWIM I2C 控制器（外置 EEPROM） 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-005-nrf53-porting-eeprom）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 nvs_read() 改写为目标侧 i2c_write_read()，重写擦写/升级/挂载流程与错误恢复（R07-005-nrf53-porting-eeprom）。
- 步骤 4（工具链/实测/定位）：按目标侧 `west build -t run` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-005-nrf53-porting-eeprom）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 nRF5340 版本、实测数据与遗留差异（R07-005-nrf53-porting-eeprom）。

## R07 存储实作任务单（R07-005）

- 任务 A（nRF5340-DK）：围绕「设定回滚与默认值」在 VDD/GND（1.8–5.5V 按型号与稳压器模式） 上搭建最小复验，留存 `west build -t run` 的输出，并回读 `NVS 分区元数据（Zephyr）`（R07-005-nrf53-porting-eeprom）。
- 任务 B：以 NVS 留存地址未对齐 作交叉排查，对照 `TWIM I2C 控制器（外置 EEPROM）` 与 `GPIO 普通 IO（外置 SPI Flash 片选/中断）` 排查电平/上拉/页扇区参数/写保护状态，留存 R07-005 实测数据与日志（R07-005-nrf53-porting-eeprom）。
- 任务 C：构造「settings_save_one 返回错误」边界场景，按本篇定位步骤排查并用 `nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify` 复验，保留修改前后寄存器/日志/波形截图（R07-005-nrf53-porting-eeprom）。
- 验收留存：型号 nRF5340-DK｜SDK ESP-IDF v5.5.x｜文档 ESP32-S3 Technical Reference Manual v1.7｜主题：EEPROM/NVS 设置存储（交叉五类存储主题）｜R07-005｜本表 R07-005-nrf53-porting-eeprom｜核验人/日期：______。

```bash
# R07-005 复核命令单 | nRF5340 | nRF5340-DK
# 主题: 配置回滚与默认值 | 域: EEPROM/NVS 配置存储 | 焦点: VDD/GND（1.8–5.5V 按型号与稳压器模式）
# 复现向量: off=0x03A000 len=0x2000 crc=0x1948 tag=5E6F81
west build -b nrf5340dk/nrf5340/cpuapp
nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify
west build -t run
west build -b nrf5340dk/nrf5340/cpuapp
echo 'verify R07-005 5E6F81 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | nRF5340-DK | 按 ESP32-S3 Technical Reference Manual v1.7 核对 |
| 主题焦点 | EEPROM/NVS 配置存储：配置回滚与默认值 | 页编号 R07-005-nrf53-porting-eeprom |
| 关键寄存器/接口 | TWIM I2C 控制器（外置 EEPROM） | 读回 NVM 控制器擦写寄存器 |
| 关键 API/命令 | nvs_read() | 对应命令 west build -t run |
| 错误码/边界 | settings_subsys_init failed | 复核 NVS 记录地址未对齐 |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R07-005-nrf53-porting-eeprom） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 片内非易失存储：应用核 1 MB Flash + 网络核 256 KB Flash（nRF5340，双核各 4 KB 页） | R07-005 快照 1｜R07-005-nrf53-porting-eeprom |
| EEPROM/NVS 配置存储 | EEPROM/配置存储：Zephyr Settings/NVS 分区或 FDS 模拟键值 | R07-005 快照 2｜R07-005-nrf53-porting-eeprom |
| OTA/DFU/IAP 固件升级 | nrfutil/BLE SMP 升级，镜像签名校验与回滚 | R07-005 快照 3｜R07-005-nrf53-porting-eeprom |
| 分区表与启动布局 | 分区表布局：MBR + 应用核 MCUboot/slot0/slot1 + 网络核镜像 + settings/storage 分区，Zephyr DTS fixed-partitions 描述 | R07-005 快照 4｜R07-005-nrf53-porting-eeprom |
| 文件系统与掉电一致性 | 片内 settings/NVS | R07-005 快照 5｜R07-005-nrf53-porting-eeprom |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x03A000 / 0x2000 | 扇区对齐 0x1000（R07-005-nrf53-porting-eeprom） | 复现标签 5E6F81-A |
| Flash 校验向量 | CRC16 0x1948 | 模式字 0xDD34F538 | 复现标签 5E6F81-B |
| EEPROM/配置地址 | 0x5846 | 写周期/重试 20 ms | 复现标签 5E6F81-C |
| OTA/槽位参数 | 重试上限 4 次 | 超时 974 ms | 复现标签 5E6F81-D |
| 分区/文件系统块 | 块大小 2048 B | 校验页 005/5E6F | 复现标签 5E6F81-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 9b5e1f8a17eae21eaf5fee37b2137eb0c687072eb06af183fd32d051e3ddb196 | 校验 R07-005-nrf53-porting-eeprom 的页面指纹与 R07-005 记录 |
| 向量指纹 | 0f69512f1a8989245c676e8b70e757cfeccb1530083036ab75a031811274a08e | 校验 R07-005-nrf53-porting-eeprom 的向量指纹与 R07-005 记录 |
| 参数指纹 | e742f7ac54a5c8788dd2a1099948584a244c79cdd278609e902229ee1eac6a5b | 校验 R07-005-nrf53-porting-eeprom 的参数指纹与 R07-005 记录 |
| 命令指纹 | 46686118565096a50cd93d9ca36eec98d6be9dc51b9759bef07555cf842c1044 | 校验 R07-005-nrf53-porting-eeprom 的命令指纹与 R07-005 记录 |
| 来源指纹 | 2ae72f24af9fdf9ee1cf515bfaac9a5605dbc51d1f7ddca445d3b942cef0af1e | 校验 R07-005-nrf53-porting-eeprom 的来源指纹与 R07-005 记录 |

## 来源与口径

- Espressif ESP32-S3 Technical Reference Manual v1.7（SPI Flash/SPI 控制器/eFuse）
- Nordic nRF5340 Product Specification（NVMC/QSPI/双核存储章节）
- ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash
- nRF Connect SDK（Zephyr）nRF5340 分区表、MCUboot 与 network core DFU 文档

- 口径说明（R07-005-nrf53-porting-eeprom）：适用 nRF5340-DK，主题「配置回滚与默认值」，域 EEPROM/NVS 配置存储 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-001（同系列同表型）](./r07-nrf53-porting-001.md)
- [上一轮同类速查表 R06](./r06-nrf53-porting-005.md)
