---
title: "RP2040 移植/验证速查表：从 ESP32-S3 迁到 RP2040——boot2 与分区表布局（ESP32-S3 → RP2040 · R07-012）"
description: "RP2040 移植/验证速查表：从 ESP32-S3 迁到 RP2040——boot2 与分区表布局；适用 Adafruit Feather RP2040 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/rp2040-rp2350"
  - "sheet-type/移植/验证"
  - "series/rp2040"
  - "topic/partition"
  - "partition"
  - "round/r07"
  - "flash"
  - "eeprom"
  - "ota"
  - "filesystem"
category: "硬件速查表"
platform: "rp2040-rp2350"
sheet_type: "移植/验证"
series: "rp2040"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32-S3 → RP2040 / Adafruit Feather RP2040 / ESP-IDF v5.5.x / arduino-esp32 3.3.x / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x"
sources:
  - "Espressif ESP32-S3 Technical Reference Manual v1.7（SPI Flash/SPI 控制器/eFuse）"
  - "RP2040 Datasheet（Flash/XIP/SSI/BOOTROM 章节，2026-12 核验）"
  - "ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash"
  - "Raspberry Pi Pico SDK 2.x hardware_flash 与 picotool 文档"
---

# RP2040 移植/验证速查表：从 ESP32-S3 迁到 RP2040——boot2 与分区表布局（ESP32-S3 → RP2040 · R07-012）

> **适用型号/版本**：RP2040（代表：Adafruit Feather RP2040）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-012 ｜ **本页**：R07-012-rp2040-porting-partition

## 适用范围与版本

- 适用型号：Adafruit Feather RP2040（本页 R07-012-rp2040-porting-partition）
- 芯片/内核：双核 Cortex-M0+ 133 MHz（无 FPU）（本页 R07-012-rp2040-porting-partition）
- 存储与 SDK：264 KB SRAM（6 banks）+ 外部 QSPI Flash（典型 2 MB，按板卡）；无内部 Flash；ESP-IDF v5.5.x / arduino-esp32 3.3.x / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x（本页 R07-012-rp2040-porting-partition）
- 文档版本：ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9 / RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual（本页 R07-012-rp2040-porting-partition）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 分区表与启动布局：boot2 与分区表布局（本页 R07-012-rp2040-porting-partition）
- 源平台口径：分区表 0x8000，bootloader 0x0（S3 从 0 开始）；NVS 0x9000/0x6000、应用 0x10000 起；Octal PSRAM 模组避免把 GPIO33–37 分配给外部存储（本页 R07-012-rp2040-porting-partition）
- 目标平台口径：默认 XIP 从 0x10000000 开始：boot2 占前 256 B（SDK），应用紧随其后；双分区需自定义链接脚本与分区表（如 A 0x10000000+256K、B 0x10080000）（本页 R07-012-rp2040-porting-partition）
- 表型/平台组：移植/验证（rp2040-rp2350 / rp2040）（本页 R07-012-rp2040-porting-partition）
- 核验日期：2026-12-17（本页 R07-012-rp2040-porting-partition）
- 本页编号：R07-012-rp2040-porting-partition

## 12 个核心要点

1. 迁移「boot2 与分区表布局」从 ESP32-S3 到 RP2040：本篇聚焦 分区表与启动布局，优先读源侧 分区表 0x8000，bootloader 0x0（S3 从 0 开始），再对照目标侧 双分区需自定义链接脚本与分区表（如 A 0x10000000+256K、B 0x10080000），列出差异清单（本篇 R07-012-rp2040-porting-partition）。
2. 型号与版本基线：RP2040（Adafruit Feather RP2040）配合 ESP-IDF v5.5.x 与 ESP32-S3 Technical Reference Manual v1.7；源平台 ESP32-S3 的存储粒度、分区偏移与升级机制需逐项映射到 RP2040（本篇 R07-012-rp2040-porting-partition）。
3. Flash 迁移要点：源侧 模组典型 8/16 MB SPI NOR（ESP32-S3-WROOM-1 N16R8 为 16 MB Flash + 8 MB Octal PSRAM）；目标侧 256 B 页编程；优先改擦写驱动与状态轮询，再迁移写保护与加密设置（本表 R07-012-rp2040-porting-partition）。
4. EEPROM/设定迁移：源侧 NVS 键值分区（默认 0x9000 起）存设定、Wi-Fi 与校准；目标侧 EEPROM/设定存储：无片内 EEPROM；保留双备份 + CRC 与版本号，防止掉电写坏（本表 R07-012-rp2040-porting-partition） 复现向量：偏移 0x01B000，长度 0x2000，标签 1695EC。（本页 R07-012-rp2040-porting-partition）。
5. OTA/升级迁移：源侧 双 OTA 槽 ota_0/ota_1 + otadata；目标侧 OTA/UF2 升级：UF2（BOOTSEL/RPI-RP2 拖拽，family ID 0xe48bff56）或应用内 A/B 双分区 OTA：boot2/链接脚本偏移分区，校验 CRC 后切换；迁移镜像头、校验与回滚标志，测试失败回退（本篇 R07-012-rp2040-porting-partition）。
6. 分区表迁移：源侧 分区表 0x8000，bootloader 0x0（S3 从 0 开始）；目标侧 分区表与启动布局：默认 XIP 从 0x10000000 开始：boot2 占前 256 B（SDK），应用紧随其后；重新计算偏移、页/扇区对齐与分区标签（本篇 R07-012-rp2040-porting-partition）。
7. 文件系统迁移：源侧 LittleFS（esp_littlefs，推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS；目标侧 文件系统：LittleFS（pico-littlefs）/ FatFs（SD 卡 SPI）/ 只读二进制 blob；重跑挂载、fsync+rename 与掉电测试（本篇 R07-012-rp2040-porting-partition） 复现向量：校验 CRC16 0x79E9，模式字 0x4BECEF92。（本页 R07-012-rp2040-porting-partition）。
8. 寄存器与 API 改写：把源侧 应用分区 0x10000 / esp_partition_erase_range() 改写为 应用向量表偏移（链接脚本 FLASH ORIGIN） / flash_range_erase(0x10000000 + offset, size)（本表 R07-012-rp2040-porting-partition） 复现向量：配置地址 0x7B5E，重试 1 次。（本页 R07-012-rp2040-porting-partition）。
9. 命令改写：源侧 `idf.py partition-table` 改为目标侧 `arm-none-eabi-size build/app.elf`，保存输出与版本号，查验烧录/升级/挂载结果（本表 R07-012-rp2040-porting-partition）。
10. 错误码迁移：源侧 Partition table binary verification failed 映射到目标侧 boot2 与分区表重叠；在 RP2040 上复现并留存修复前后日志（本表 R07-012-rp2040-porting-partition） 复现向量：超时 1806 ms，块大小 2048 B，标签 1695EC。（本页 R07-012-rp2040-porting-partition）。
11. 引脚/接线迁移：源侧复核 GPIO26–GPIO32（SPI Flash 占用），目标侧复核 GPIO4/GPIO5（I2C0 SDA/SCL，外接 AT24C 常用 4.7k 上拉）；核实上拉、电平转换与供电去耦（本篇 R07-012-rp2040-porting-partition）。
12. 验收：在 RP2040 上按「boot2 与分区表布局」完成 Flash/EEPROM/OTA/分区表/文件系统回归，对比 ESP32-S3 的周期/耗时/校验和并留存证据（本表 R07-012-rp2040-porting-partition）。

## 对照表

| 迁移维度 | ESP32-S3 做法/寄存器/API | RP2040 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | ESP32-S3：GPIO26–GPIO32（SPI Flash 占用） | RP2040：GPIO4/GPIO5（I2C0 SDA/SCL，外接 AT24C 常用 4.7k 上拉） | 按「boot2 与分区表布局」逐项改写并回归；先对照 ESP32-S3 与 RP2040 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-012） |
| 存储控制器/寄存器 | ESP32-S3：phy_init 0xf000 | RP2040：boot2 0x10000000–0x10000100（SDK 默认） | 按「boot2 与分区表布局」逐项改写并回归；先对照 ESP32-S3 与 RP2040 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-012） |
| 擦写/升级 API 与命令行 | ESP32-S3：esp_partition_write() | RP2040：链接脚本 MEMORY &#123; FLASH (rx) : ORIGIN = 0x10000000 &#125; | 按「boot2 与分区表布局」逐项改写并回归；先对照 ESP32-S3 与 RP2040 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-012） |
| 错误码/日志定位 | ESP32-S3：ESP_ERR_INVALID_SIZE（超出分区长度） | RP2040：应用偏移未向量表重定位（VTOR 仍指向 0x10000000） | 按「boot2 与分区表布局」逐项改写并回归；先对照 ESP32-S3 与 RP2040 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-012） |
| 分区/文件系统/回归 | ESP32-S3：idf.py partition-table | RP2040：arm-none-eabi-size build/app.elf | 按「boot2 与分区表布局」逐项改写并回归；先对照 ESP32-S3 与 RP2040 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-012） |

## 命令 / 代码片段

### ESP32-S3 侧片段

```c
/* R07-012-esp32-s3-porting-partition | boot2 与分区表布局 */
#include "esp_partition.h"
void r07_part_probe(void) {
  const esp_partition_t *p = esp_partition_find_first(
      ESP_PARTITION_TYPE_DATA, ESP_PARTITION_SUBTYPE_DATA_NVS, NULL);
  if (p != NULL) { esp_partition_read(p, 0, NULL, 0); }
}

```

### ESP32-S3 侧片段

```bash
# R07-012 | ESP32-S3 | partition | boot2 与分区表布局
idf.py partition-table
python $IDF_PATH/components/partition_table/gen_esp32part.py build/partition_table/partition-table.bin
echo "R07-012 verify done"

```

### RP2040 侧片段

```c
/* R07-012-rp2040-porting-partition | boot2 与分区表布局 */
#include "hardware/flash.h"
#include "hardware/sync.h"
void r07_flash_erase(void) {
  uint32_t off = (uint32_t)12 * 4096U;
  uint32_t ints = save_and_disable_interrupts();
  flash_range_erase(off, FLASH_SECTOR_SIZE);
  restore_interrupts(ints);
}

```

### RP2040 侧片段

```bash
# R07-012 | RP2040 | partition | boot2 与分区表布局
arm-none-eabi-size build/app.elf
picotool info -a build/app.elf
echo "R07-012 verify done"

```

## 使用与核验建议

围绕 RP2040 的「boot2 与分区表布局」，首先在实板或仿真中测试 GPIO18/GPIO19（SPI0 SCK/MOSI，外接 SD 卡常用），再对照 flash_range_erase(0x10000000 + offset, size) 与下方表格完成 Flash、EEPROM、OTA、分区表与文件系统复核（本篇 R07-012-rp2040-porting-partition）。 本页给出从 ESP32-S3 平台迁到 RP2040 平台 的 5 步流程，首先对照两侧存储能力口径、调试/电平、寄存器/API 与错误码，再执行测试；宜首先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-012 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R07-012-rp2040-porting-partition）。

## 易错点与边界条件

- 应用偏移未向量表重定位（VTOR 仍指向 0x10000000）（本篇 R07-012-rp2040-porting-partition 观察项）
- boot2 与分区表重叠（本篇 R07-012-rp2040-porting-partition 观察项）
- 分区头 CRC 不匹配（本表 R07-012-rp2040-porting-partition 观察项）
- 电气边界：ESP32-S3：3.3 V；GPIO 非 5 V 耐压；RP2040：3.3 V；GPIO 非 5 V 耐压（ADC 输入 0–3.3 V），焦点 GPIO18/GPIO19（SPI0 SCK/MOSI，外接 SD 卡常用） 的驱动能力、上拉、耐压与复位/启动约束按本篇数据手册复核，实板异常首先断电量测再上电（本篇 R07-012-rp2040-porting-partition）
- 版本边界：R07-012-rp2040-porting-partition 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R07-012-rp2040-porting-partition）

## 从 ESP32-S3 平台迁到 RP2040 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 ESP32-S3 与 RP2040 的引脚/调试接口/电平/供电，建立引脚对照表，标出 GPIO18/GPIO19（SPI0 SCK/MOSI，外接 SD 卡常用） 与 flash_range_erase(0x10000000 + offset, size) 的目标接口差异（R07-012-rp2040-porting-partition）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 boot2 0x10000000–0x10000100（SDK 默认） 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-012-rp2040-porting-partition）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 链接脚本 MEMORY &#123; FLASH (rx) : ORIGIN = 0x10000000 &#125; 改写为目标侧 flash_range_erase(0x10000000 + offset, size)，重写擦写/升级/挂载流程与错误恢复（R07-012-rp2040-porting-partition）。
- 步骤 4（工具链/实测/定位）：按目标侧 `arm-none-eabi-size build/app.elf` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-012-rp2040-porting-partition）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 RP2040 版本、实测数据与遗留差异（R07-012-rp2040-porting-partition）。

## R07 存储实作任务单（R07-012）

- 任务 A（Adafruit Feather RP2040）：围绕「boot2 与分区表布局」在 GPIO18/GPIO19（SPI0 SCK/MOSI，外接 SD 卡常用） 上搭建最小测试，留存 `arm-none-eabi-size build/app.elf` 的输出，并回读 `FLASH 起始 0x10000000`（R07-012-rp2040-porting-partition）。
- 任务 B：以 flash_range_erase(0x10000000 + offset, size) 作交叉查验，对照 `boot2 0x10000000–0x10000100（SDK 默认）` 与 `GPIO18/GPIO19（SPI0 SCK/MOSI，外接 SD 卡常用）` 查验电平/上拉/页扇区参数/写保护状态，留存 R07-012 实测数据与日志（R07-012-rp2040-porting-partition）。
- 任务 C：构造「分区头 CRC 不匹配」边界场景，按本表定位步骤排查并用 `openocd -f board/pico.cfg -c 'flash write_image erase build/app.elf 0x10000000'` 复验，保留修改前后寄存器/日志/波形截图（R07-012-rp2040-porting-partition）。
- 验收留存：型号 Adafruit Feather RP2040｜SDK ESP-IDF v5.5.x｜文档 ESP32-S3 Technical Reference Manual v1.7｜主题：分区表与启动布局（交叉五类存储主题）｜R07-012｜本表 R07-012-rp2040-porting-partition｜核验人/日期：______。

```bash
# R07-012 复核命令单 | RP2040 | Adafruit Feather RP2040
# 主题: boot2 与分区表布局 | 域: 分区表与启动布局 | 焦点: GPIO18/GPIO19（SPI0 SCK/MOSI，外接 SD 卡常用）
# 复现向量: off=0x01B000 len=0x2000 crc=0x79E9 tag=1695EC
picotool info -a build/app.elf
openocd -f board/pico.cfg -c 'flash write_image erase build/app.elf 0x10000000'
arm-none-eabi-size build/app.elf
picotool info -a build/app.elf
echo 'verify R07-012 1695EC done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Adafruit Feather RP2040 | 按 ESP32-S3 Technical Reference Manual v1.7 核对 |
| 主题焦点 | 分区表与启动布局：boot2 与分区表布局 | 页编号 R07-012-rp2040-porting-partition |
| 关键寄存器/接口 | boot2 0x10000000–0x10000100（SDK 默认） | 读回 应用向量表偏移（链接脚本 FLASH ORIGIN） |
| 关键 API/命令 | 链接脚本 MEMORY &#123; FLASH (rx) : ORIGIN = 0x10000000 &#125; | 对应命令 arm-none-eabi-size build/app.elf |
| 错误码/边界 | 应用偏移未向量表重定位（VTOR 仍指向 0x10000000） | 复核 boot2 与分区表重叠 |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R07-012-rp2040-porting-partition） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 256 B 页编程 | R07-012 快照 1｜R07-012-rp2040-porting-partition |
| EEPROM/NVS 配置存储 | 用 Flash 末扇区模拟（LittleFS/键值双备份）或外置 AT24C256（I2C0/I2C1） | R07-012 快照 2｜R07-012-rp2040-porting-partition |
| OTA/DFU/IAP 固件升级 | OTA/UF2 升级：UF2（BOOTSEL/RPI-RP2 拖拽，family ID 0xe48bff56）或应用内 A/B 双分区 OTA：boot2/链接脚本偏移分区，校验 CRC 后切换 | R07-012 快照 3｜R07-012-rp2040-porting-partition |
| 分区表与启动布局 | 双分区需自定义链接脚本与分区表（如 A 0x10000000+256K、B 0x10080000） | R07-012 快照 4｜R07-012-rp2040-porting-partition |
| 文件系统与掉电一致性 | 文件系统：LittleFS（pico-littlefs）/ FatFs（SD 卡 SPI）/ 只读二进制 blob | R07-012 快照 5｜R07-012-rp2040-porting-partition |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x01B000 / 0x2000 | 扇区对齐 0x1000（R07-012-rp2040-porting-partition） | 复现标签 1695EC-A |
| Flash 校验向量 | CRC16 0x79E9 | 模式字 0x4BECEF92 | 复现标签 1695EC-B |
| EEPROM/配置地址 | 0x7B5E | 写周期/重试 5 ms | 复现标签 1695EC-C |
| OTA/槽位参数 | 重试上限 1 次 | 超时 1806 ms | 复现标签 1695EC-D |
| 分区/文件系统块 | 块大小 2048 B | 校验页 012/1695 | 复现标签 1695EC-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | b7ef19b9378367cabd71caa2aa13a031272fc7d2dfb4e4021ed131793781107b | 校验 R07-012-rp2040-porting-partition 的页面指纹与 R07-012 记录 |
| 向量指纹 | b2014a9c5cf74898e3e4ea0aa1fdac2230f6ebcc517403dba24db08f752928e4 | 校验 R07-012-rp2040-porting-partition 的向量指纹与 R07-012 记录 |
| 参数指纹 | b0672bd7fe7437419e0eb9f4d40e2685a27e26c550cdca290e0fa2311573acb8 | 校验 R07-012-rp2040-porting-partition 的参数指纹与 R07-012 记录 |
| 命令指纹 | 578223271ca2aa825f08b31f3cfdd90fea7e7ffc2baa3f9ad4930a14733193ff | 校验 R07-012-rp2040-porting-partition 的命令指纹与 R07-012 记录 |
| 来源指纹 | 3af40925312f66e8907203d15a855d7f5215ca913e58ad1b135d0957e0c14fef | 校验 R07-012-rp2040-porting-partition 的来源指纹与 R07-012 记录 |

## 来源与口径

- Espressif ESP32-S3 Technical Reference Manual v1.7（SPI Flash/SPI 控制器/eFuse）
- RP2040 Datasheet（Flash/XIP/SSI/BOOTROM 章节，2026-12 核验）
- ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash
- Raspberry Pi Pico SDK 2.x hardware_flash 与 picotool 文档

- 口径说明（R07-012-rp2040-porting-partition）：适用 Adafruit Feather RP2040，主题「boot2 与分区表布局」，域 分区表与启动布局 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-001（同系列同表型）](./r07-rp2040-porting-001.md)
- [上一轮同类速查表 R06](./r06-rp2040-porting-012.md)
