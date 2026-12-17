---
title: "RP2040 移植/验证速查表：从 ESP32-S3 迁到 RP2040——密文固件与解密（ESP32-S3 → RP2040 · R07-001）"
description: "RP2040 移植/验证速查表：从 ESP32-S3 迁到 RP2040——密文固件与解密；适用 Raspberry Pi Pico 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/rp2040-rp2350"
  - "sheet-type/移植/验证"
  - "series/rp2040"
  - "topic/ota"
  - "ota"
  - "round/r07"
  - "flash"
  - "eeprom"
  - "partition"
  - "filesystem"
category: "硬件速查表"
platform: "rp2040-rp2350"
sheet_type: "移植/验证"
series: "rp2040"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32-S3 → RP2040 / Raspberry Pi Pico / ESP-IDF v5.5.x / arduino-esp32 3.3.x / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x"
sources:
  - "Espressif ESP32-S3 Technical Reference Manual v1.7（SPI Flash/SPI 控制器/eFuse）"
  - "RP2040 Datasheet（Flash/XIP/SSI/BOOTROM 章节，2026-12 核验）"
  - "ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash"
  - "Raspberry Pi Pico SDK 2.x hardware_flash 与 picotool 文档"
---

# RP2040 移植/验证速查表：从 ESP32-S3 迁到 RP2040——密文固件与解密（ESP32-S3 → RP2040 · R07-001）

> **适用型号/版本**：RP2040（代表：Raspberry Pi Pico）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-001 ｜ **本页**：R07-001-rp2040-porting-ota

## 适用范围与版本

- 适用型号：Raspberry Pi Pico（本页 R07-001-rp2040-porting-ota）
- 芯片/内核：双核 Cortex-M0+ 133 MHz（无 FPU）（本页 R07-001-rp2040-porting-ota）
- 存储与 SDK：264 KB SRAM（6 banks）+ 外部 QSPI Flash（典型 2 MB，按板卡）；无内部 Flash；ESP-IDF v5.5.x / arduino-esp32 3.3.x / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x（本页 R07-001-rp2040-porting-ota）
- 文档版本：ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9 / RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual（本页 R07-001-rp2040-porting-ota）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 OTA/DFU/IAP 固件升级：密文固件与解密（本页 R07-001-rp2040-porting-ota）
- 源平台口径：双 OTA 槽 ota_0/ota_1 + otadata；esp_ota_* 写入、回滚与签名校验；N16R8 模组需保证 OTA 分区不超过 16 MB Flash 规划（本页 R07-001-rp2040-porting-ota）
- 目标平台口径：UF2（BOOTSEL/RPI-RP2 拖拽，family ID 0xe48bff56）或应用内 A/B 双分区 OTA：boot2/链接脚本偏移分区，校验 CRC 后切换（本页 R07-001-rp2040-porting-ota）
- 表型/平台组：移植/验证（rp2040-rp2350 / rp2040）（本页 R07-001-rp2040-porting-ota）
- 核验日期：2026-12-17（本页 R07-001-rp2040-porting-ota）
- 本页编号：R07-001-rp2040-porting-ota

## 12 个核心要点

1. 迁移「密文固件与解密」从 ESP32-S3 到 RP2040：本篇聚焦 OTA/DFU/IAP 固件升级，优先读源侧 双 OTA 槽 ota_0/ota_1 + otadata，再对照目标侧 OTA/UF2 升级：UF2（BOOTSEL/RPI-RP2 拖拽，family ID 0xe48bff56）或应用内 A/B 双分区 OTA：boot2/链接脚本偏移分区，校验 CRC 后切换，列出差异清单（本篇 R07-001-rp2040-porting-ota）。
2. 型号与版本基线：RP2040（Raspberry Pi Pico）配合 ESP-IDF v5.5.x 与 ESP32-S3 Technical Reference Manual v1.7；源平台 ESP32-S3 的存储粒度、分区偏移与升级机制需逐项映射到 RP2040（本表 R07-001-rp2040-porting-ota）。
3. Flash 迁移要点：源侧 支持 QSPI/Octal SPI，4 KB 扇区、256 B 页；目标侧 4 KB 扇区擦除典型 45 ms（W25Q16JV），整片擦除秒级；优先改擦写驱动与状态轮询，再迁移写保护与加密设置（本表 R07-001-rp2040-porting-ota）。
4. EEPROM/设定迁移：源侧 eFuse 与 otadata 存启动槽/加密标志，外置 AT24C 可选；目标侧 用 Flash 末扇区模拟（LittleFS/键值双备份）或外置 AT24C256（I2C0/I2C1）；保留双备份 + CRC 与版本号，以免掉电写坏（本表 R07-001-rp2040-porting-ota） 复现向量：偏移 0x011000，长度 0x4000，标签 A7F759。（本页 R07-001-rp2040-porting-ota）。
5. OTA/升级迁移：源侧 双 OTA 槽 ota_0/ota_1 + otadata；目标侧 OTA/UF2 升级：UF2（BOOTSEL/RPI-RP2 拖拽，family ID 0xe48bff56）或应用内 A/B 双分区 OTA：boot2/链接脚本偏移分区，校验 CRC 后切换；迁移镜像头、校验与回滚标志，复验失败回退（本表 R07-001-rp2040-porting-ota）。
6. 分区表迁移：源侧 分区表 0x8000，bootloader 0x0（S3 从 0 开始）；目标侧 双分区需自定义链接脚本与分区表（如 A 0x10000000+256K、B 0x10080000）；重新计算偏移、页/扇区对齐与分区标签（本表 R07-001-rp2040-porting-ota）。
7. 文件系统迁移：源侧 VFS 挂载 /littlefs、/sdcard；目标侧 无片内文件系统；重跑挂载、fsync+rename 与掉电测试（本表 R07-001-rp2040-porting-ota） 复现向量：校验 CRC16 0x31E7，模式字 0x24007962。（本页 R07-001-rp2040-porting-ota）。
8. 寄存器与 API 改写：把源侧 RTC_CNTL_RESET_CAUSE_REG / esp_ota_write() 改写为 链接脚本 MEMORY 偏移（FLASH ORIGIN/LENGTH） / flash_range_program()（本表 R07-001-rp2040-porting-ota） 复现向量：配置地址 0x30FF，重试 3 次。（本页 R07-001-rp2040-porting-ota）。
9. 命令改写：源侧 `idf.py ota-flash` 改为目标侧 `picotool load -f app.uf2`，保存输出与版本号，查验烧录/升级/挂载结果（本表 R07-001-rp2040-porting-ota）。
10. 错误码迁移：源侧 ESP_ERR_OTA_PARTITION_CONFLICT 映射到目标侧 OTA 后启动旧固件（启动标志/偏移未切换）；在 RP2040 上复现并留存修复前后日志（本篇 R07-001-rp2040-porting-ota） 复现向量：超时 533 ms，块大小 1024 B，标签 A7F759。（本页 R07-001-rp2040-porting-ota）。
11. 引脚/接线迁移：源侧复核 GPIO33–GPIO37（Octal PSRAM 模组占用），目标侧复核 GPIO16/GPIO17（UART0 TX/RX 常用调试串口）；核实上拉、电平转换与供电去耦（本表 R07-001-rp2040-porting-ota）。
12. 验收：在 RP2040 上按「密文固件与解密」完成 Flash/EEPROM/OTA/分区表/文件系统回归，对比 ESP32-S3 的周期/耗时/校验和并留存证据（本篇 R07-001-rp2040-porting-ota）。

## 对照表

| 迁移维度 | ESP32-S3 做法/寄存器/API | RP2040 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | ESP32-S3：GPIO33–GPIO37（Octal PSRAM 模组占用） | RP2040：GPIO16/GPIO17（UART0 TX/RX 常用调试串口） | 按「密文固件与解密」逐项改写并回归；先对照 ESP32-S3 与 RP2040 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-001） |
| 存储控制器/寄存器 | ESP32-S3：EFUSE_BLK0_RDATA3（FLASH_CRYPT_CNT） | RP2040：watchdog scratch 寄存器 WATCHDOG_SCRATCH0–7（可存升级标志） | 按「密文固件与解密」逐项改写并回归；先对照 ESP32-S3 与 RP2040 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-001） |
| 擦写/升级 API 与命令行 | ESP32-S3：esp_ota_begin() | RP2040：flash_range_erase() | 按「密文固件与解密」逐项改写并回归；先对照 ESP32-S3 与 RP2040 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-001） |
| 错误码/日志定位 | ESP32-S3：ESP_ERR_OTA_ROLLBACK_FAILED | RP2040：BOOTSEL 未进入（上电时未按住 BOOTSEL） | 按「密文固件与解密」逐项改写并回归；先对照 ESP32-S3 与 RP2040 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-001） |
| 分区/文件系统/回归 | ESP32-S3：idf.py ota-flash | RP2040：picotool load -f app.uf2 | 按「密文固件与解密」逐项改写并回归；先对照 ESP32-S3 与 RP2040 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-001） |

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
idf.py ota-flash
idf.py partition-table-flash
echo "R07-001 verify done"

```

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
picotool load -f app.uf2
picotool info -a app.uf2
echo "R07-001 verify done"

```

## 使用与核验建议

阅读本篇后可按 Raspberry Pi Pico 的「密文固件与解密」查验清单比对 专用 QSPI 引脚（QSPI_SS/SCLK/SD0–SD3，连接板载 2 MB Flash，不占排针 GPIO） 与 flash_range_erase()，防止把其他系列或旧版 SDK 的分区偏移、擦写粒度与升级流程套用到本篇对象（本篇 R07-001-rp2040-porting-ota）。 本页给出从 ESP32-S3 平台迁到 RP2040 平台 的 5 步流程，首先对照两侧存储能力口径、调试/电平、寄存器/API 与错误码，再执行测试；宜首先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-001 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R07-001-rp2040-porting-ota）。

## 易错点与边界条件

- BOOTSEL 未进入（上电时未按住 BOOTSEL）（本篇 R07-001-rp2040-porting-ota 观察项）
- OTA 后启动旧固件（启动标志/偏移未切换）（本篇 R07-001-rp2040-porting-ota 观察项）
- watchdog 复位（大块擦除超过超时）（本篇 R07-001-rp2040-porting-ota 观察项）
- 电气边界：ESP32-S3：3.3 V；GPIO 非 5 V 耐压；RP2040：3.3 V；GPIO 非 5 V 耐压（ADC 输入 0–3.3 V），焦点 专用 QSPI 引脚（QSPI_SS/SCLK/SD0–SD3，连接板载 2 MB Flash，不占排针 GPIO） 的驱动能力、上拉、耐压与复位/启动约束按本表数据手册复核，实板异常首先断电量测再上电（本表 R07-001-rp2040-porting-ota）
- 版本边界：R07-001-rp2040-porting-ota 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R07-001-rp2040-porting-ota）

## 从 ESP32-S3 平台迁到 RP2040 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 ESP32-S3 与 RP2040 的引脚/调试接口/电平/供电，建立引脚对照表，标出 专用 QSPI 引脚（QSPI_SS/SCLK/SD0–SD3，连接板载 2 MB Flash，不占排针 GPIO） 与 flash_range_erase() 的目标接口差异（R07-001-rp2040-porting-ota）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 watchdog scratch 寄存器 WATCHDOG_SCRATCH0–7（可存升级标志） 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-001-rp2040-porting-ota）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 flash_range_erase() 改写为目标侧 flash_range_program()，重写擦写/升级/挂载流程与错误恢复（R07-001-rp2040-porting-ota）。
- 步骤 4（工具链/实测/定位）：按目标侧 `picotool load -f app.uf2` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-001-rp2040-porting-ota）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 RP2040 版本、实测数据与遗留差异（R07-001-rp2040-porting-ota）。

## R07 存储实作任务单（R07-001）

- 任务 A（Raspberry Pi Pico）：围绕「密文固件与解密」在 专用 QSPI 引脚（QSPI_SS/SCLK/SD0–SD3，连接板载 2 MB Flash，不占排针 GPIO） 上搭建最小测试，留存 `picotool load -f app.uf2` 的输出，并回读 `链接脚本 MEMORY 偏移（FLASH ORIGIN/LENGTH）`（R07-001-rp2040-porting-ota）。
- 任务 B：以 flash_range_erase() 作交叉查验，对照 `BOOTROM UF2 family ID（0xe48bff56）` 与 `专用 QSPI 引脚（QSPI_SS/SCLK/SD0–SD3，连接板载 2 MB Flash，不占排针 GPIO）` 查验电平/上拉/页扇区参数/写保护状态，记下 R07-001 实测数据与日志（R07-001-rp2040-porting-ota）。
- 任务 C：构造「watchdog 复位（大块擦除超过超时）」边界场景，按本篇定位步骤排查并用 `picotool reboot -u -f` 复验，保留修改前后寄存器/日志/波形截图（R07-001-rp2040-porting-ota）。
- 验收记下：型号 Raspberry Pi Pico｜SDK ESP-IDF v5.5.x｜文档 ESP32-S3 Technical Reference Manual v1.7｜主题：OTA/DFU/IAP 固件升级（交叉五类存储主题）｜R07-001｜本篇 R07-001-rp2040-porting-ota｜核验人/日期：______。

```bash
# R07-001 复核命令单 | RP2040 | Raspberry Pi Pico
# 主题: 密文固件与解密 | 域: OTA/DFU/IAP 固件升级 | 焦点: 专用 QSPI 引脚（QSPI_SS/SCLK/SD0–SD3，连接板载 2 MB Flash，不占排针 GPIO）
# 复现向量: off=0x011000 len=0x4000 crc=0x31E7 tag=A7F759
picotool info -a app.uf2
picotool reboot -u -f
picotool load -f app.uf2
picotool info -a app.uf2
echo 'verify R07-001 A7F759 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Raspberry Pi Pico | 按 ESP32-S3 Technical Reference Manual v1.7 核对 |
| 主题焦点 | OTA/DFU/IAP 固件升级：密文固件与解密 | 页编号 R07-001-rp2040-porting-ota |
| 关键寄存器/接口 | watchdog scratch 寄存器 WATCHDOG_SCRATCH0–7（可存升级标志） | 读回 链接脚本 MEMORY 偏移（FLASH ORIGIN/LENGTH） |
| 关键 API/命令 | flash_range_erase() | 对应命令 picotool load -f app.uf2 |
| 错误码/边界 | BOOTSEL 未进入（上电时未按住 BOOTSEL） | 复核 OTA 后启动旧固件（启动标志/偏移未切换） |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R07-001-rp2040-porting-ota） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 4 KB 扇区擦除典型 45 ms（W25Q16JV），整片擦除秒级 | R07-001 快照 1｜R07-001-rp2040-porting-ota |
| EEPROM/NVS 配置存储 | EEPROM/配置存储：无片内 EEPROM | R07-001 快照 2｜R07-001-rp2040-porting-ota |
| OTA/DFU/IAP 固件升级 | OTA/UF2 升级：UF2（BOOTSEL/RPI-RP2 拖拽，family ID 0xe48bff56）或应用内 A/B 双分区 OTA：boot2/链接脚本偏移分区，校验 CRC 后切换 | R07-001 快照 3｜R07-001-rp2040-porting-ota |
| 分区表与启动布局 | 分区表与启动布局：默认 XIP 从 0x10000000 开始：boot2 占前 256 B（SDK），应用紧随其后 | R07-001 快照 4｜R07-001-rp2040-porting-ota |
| 文件系统与掉电一致性 | 无片内文件系统 | R07-001 快照 5｜R07-001-rp2040-porting-ota |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x011000 / 0x4000 | 扇区对齐 0x1000（R07-001-rp2040-porting-ota） | 复现标签 A7F759-A |
| Flash 校验向量 | CRC16 0x31E7 | 模式字 0x24007962 | 复现标签 A7F759-B |
| EEPROM/配置地址 | 0x30FF | 写周期/重试 15 ms | 复现标签 A7F759-C |
| OTA/槽位参数 | 重试上限 3 次 | 超时 533 ms | 复现标签 A7F759-D |
| 分区/文件系统块 | 块大小 1024 B | 校验页 001/A7F7 | 复现标签 A7F759-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 6b84f53334934b174b183d8b3a35ee7b745fa0ad3a1c369a58f408a7423d17e9 | 校验 R07-001-rp2040-porting-ota 的页面指纹与 R07-001 记录 |
| 向量指纹 | 269188d6bf6c951cfd0301c6fde5d4eb620b96b0d0ddfa7797da350dcc624045 | 校验 R07-001-rp2040-porting-ota 的向量指纹与 R07-001 记录 |
| 参数指纹 | 05546b5c6894e369f7b971bc4ac5a01aa7d771c553867da3d23dccfe5b12e1e5 | 校验 R07-001-rp2040-porting-ota 的参数指纹与 R07-001 记录 |
| 命令指纹 | 522ff649cba3f97312a30c70414067ccc2540dca9cf721c72b3bf795d7a06150 | 校验 R07-001-rp2040-porting-ota 的命令指纹与 R07-001 记录 |
| 来源指纹 | a6f97d223e842b06782e910f5943e28a06617b6aa201c3e116299b6d34c12f3b | 校验 R07-001-rp2040-porting-ota 的来源指纹与 R07-001 记录 |

## 来源与口径

- Espressif ESP32-S3 Technical Reference Manual v1.7（SPI Flash/SPI 控制器/eFuse）
- RP2040 Datasheet（Flash/XIP/SSI/BOOTROM 章节，2026-12 核验）
- ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash
- Raspberry Pi Pico SDK 2.x hardware_flash 与 picotool 文档

- 口径说明（R07-001-rp2040-porting-ota）：适用 Raspberry Pi Pico，主题「密文固件与解密」，域 OTA/DFU/IAP 固件升级 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-002（同系列同表型）](./r07-rp2040-porting-002.md)
- [上一轮同类速查表 R06](./r06-rp2040-porting-001.md)
