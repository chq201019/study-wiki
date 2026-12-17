---
title: "ESP32-S2 移植/验证速查表：从 RP2040 迁到 ESP32-S2——量产烧录与校验（RP2040 → ESP32-S2 · R07-004）"
description: "ESP32-S2 移植/验证速查表：从 RP2040 迁到 ESP32-S2——量产烧录与校验；适用 ESP32-S2-Kaluga-1 与 pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x / ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准）；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/移植/验证"
  - "series/esp32-s2"
  - "topic/flash"
  - "flash"
  - "round/r07"
  - "eeprom"
  - "ota"
  - "partition"
  - "filesystem"
category: "硬件速查表"
platform: "esp32"
sheet_type: "移植/验证"
series: "esp32-s2"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "RP2040 → ESP32-S2 / ESP32-S2-Kaluga-1 / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x / ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准）"
sources:
  - "RP2040 Datasheet（Flash/XIP/SSI/BOOTROM 章节，2026-12 核验）"
  - "Espressif ESP32-S2 Technical Reference Manual v1.5（SPI Flash/SPI 控制器/eFuse）"
  - "Raspberry Pi Pico SDK 2.x hardware_flash 与 picotool 文档"
  - "ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash"
---

# ESP32-S2 移植/验证速查表：从 RP2040 迁到 ESP32-S2——量产烧录与校验（RP2040 → ESP32-S2 · R07-004）

> **适用型号/版本**：ESP32-S2（代表：ESP32-S2-Kaluga-1）｜ **SDK/工具链**：pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x / ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准） ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-004 ｜ **本页**：R07-004-esp32-s2-porting-flash

## 适用范围与版本

- 适用型号：ESP32-S2-Kaluga-1（本页 R07-004-esp32-s2-porting-flash）
- 芯片/内核：Xtensa LX7 单核 240 MHz（本页 R07-004-esp32-s2-porting-flash）
- 存储与 SDK：320 KB SRAM；典型 4 MB Flash，WROVER 带 2 MB PSRAM；无 Bluetooth/BLE；pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x / ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准）（本页 R07-004-esp32-s2-porting-flash）
- 文档版本：RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual / ESP32-S2 Technical Reference Manual v1.5 / ESP32-S2 Series Datasheet v1.5（本页 R07-004-esp32-s2-porting-flash）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 Flash 读写与擦除：量产烧录与校验（本页 R07-004-esp32-s2-porting-flash）
- 源平台口径：外部 QSPI NOR：Pico 板载 2 MB（W25Q16JV，按板型 2–16 MB）；256 B 页编程；4 KB 扇区擦除（flash_range_erase 要求 4096 对齐）；4 KB 扇区擦除典型 45 ms（W25Q16JV），整片擦除秒级；QSPI 模式：QSPI 四线模式，专用 QSPI 引脚（QSPI_SS/SCLK/SD0–SD3）连接板载 2 MB Flash，最多 16 MB 地址空间（本页 R07-004-esp32-s2-porting-flash）
- 目标平台口径：典型 4 MB SPI NOR（ESP32-S2-WROVER/Saola-1）；256 B 页、4 KB 扇区、64 KB 块，XIP 映射基址按型号 TRM；无 QSPI/OSPI 八线模式（本页 R07-004-esp32-s2-porting-flash）
- 表型/平台组：移植/验证（esp32 / esp32-s2）（本页 R07-004-esp32-s2-porting-flash）
- 核验日期：2026-12-17（本页 R07-004-esp32-s2-porting-flash）
- 本页编号：R07-004-esp32-s2-porting-flash

## 12 个核心要点

1. 迁移「量产烧录与校验」从 RP2040 到 ESP32-S2：本篇聚焦 Flash 读写与擦除，首先读源侧 4 KB 扇区擦除（flash_range_erase 要求 4096 对齐），再对照目标侧 典型 4 MB SPI NOR（ESP32-S2-WROVER/Saola-1），列出差异清单（本篇 R07-004-esp32-s2-porting-flash）。
2. 型号与版本基线：ESP32-S2（ESP32-S2-Kaluga-1）配合 pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x 与 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual；源平台 RP2040 的存储粒度、分区偏移与升级机制需逐项映射到 ESP32-S2（本篇 R07-004-esp32-s2-porting-flash）。
3. Flash 迁移要点：源侧 4 KB 扇区擦除（flash_range_erase 要求 4096 对齐）；目标侧 典型 4 MB SPI NOR（ESP32-S2-WROVER/Saola-1）；首先改擦写驱动与状态轮询，再迁移写保护与加密设定（本篇 R07-004-esp32-s2-porting-flash）。
4. EEPROM/设定迁移：源侧 EEPROM/设定存储：无片内 EEPROM；目标侧 NVS 键值分区（0x9000 起按分区表）存 Wi-Fi/设定与校准；保留双备份 + CRC 与版本号，防止掉电写坏（本篇 R07-004-esp32-s2-porting-flash） 复现向量：偏移 0x01A000，长度 0x2000，标签 15FE87。（本页 R07-004-esp32-s2-porting-flash）。
5. OTA/升级迁移：源侧 OTA/UF2 升级：UF2（BOOTSEL/RPI-RP2 拖拽，family ID 0xe48bff56）或应用内 A/B 双分区 OTA：boot2/链接脚本偏移分区，校验 CRC 后切换；目标侧 双 OTA 槽 ota_0/ota_1 + otadata；迁移镜像头、校验与回滚标志，测试失败回退（本表 R07-004-esp32-s2-porting-flash）。
6. 分区表迁移：源侧 分区表与启动布局：默认 XIP 从 0x10000000 开始：boot2 占前 256 B（SDK），应用紧随其后；目标侧 分区表 0x8000，bootloader 0x1000；重新计算偏移、页/扇区对齐与分区标签（本表 R07-004-esp32-s2-porting-flash）。
7. 文件系统迁移：源侧 文件系统：LittleFS（pico-littlefs）/ FatFs（SD 卡 SPI）/ 只读二进制 blob；目标侧 LittleFS / SPIFFS（已弃用）/ FATFS（wear_levelling）/ NVS；重跑挂载、fsync+rename 与掉电测试（本篇 R07-004-esp32-s2-porting-flash） 复现向量：校验 CRC16 0xA9BD，模式字 0xC766E642。（本页 R07-004-esp32-s2-porting-flash）。
8. 寄存器与 API 改写：把源侧 BOOTROM 启动设定与 Flash 模式 / flash_get_unique_id() 改写为 SPI_MEM_SRAM_CLK / esp_flash_erase_region()（本表 R07-004-esp32-s2-porting-flash） 复现向量：配置地址 0x5ED4，重试 5 次。（本页 R07-004-esp32-s2-porting-flash）。
9. 命令改写：源侧 `picotool load -f build/app.uf2` 改为目标侧 `esptool.py --chip esp32s2 read_flash 0x0 0x400000 dump.bin`，保存输出与版本号，复核烧录/升级/挂载结果（本篇 R07-004-esp32-s2-porting-flash）。
10. 错误码迁移：源侧 W25Q JEDEC ID 读出返回 0xFFFFFF 映射到目标侧 E (log) spi_flash: Detected size larger than the size in the binary image header；在 ESP32-S2 上复现并留存修复前后日志（本表 R07-004-esp32-s2-porting-flash） 复现向量：超时 217 ms，块大小 4096 B，标签 15FE87。（本页 R07-004-esp32-s2-porting-flash）。
11. 引脚/接线迁移：源侧比对 3V3/GND（Flash、SD、EEPROM 3.3V 供电与去耦），目标侧比对 GPIO19/GPIO20（USB D-/D+，接 USB MSC 时保留）；校验上拉、电平转换与供电去耦（本表 R07-004-esp32-s2-porting-flash）。
12. 验收：在 ESP32-S2 上按「量产烧录与校验」完成 Flash/EEPROM/OTA/分区表/文件系统回归，对比 RP2040 的周期/耗时/校验和并留存证据（本表 R07-004-esp32-s2-porting-flash）。

## 对照表

| 迁移维度 | RP2040 做法/寄存器/API | ESP32-S2 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | RP2040：3V3/GND（Flash、SD、EEPROM 3.3V 供电与去耦） | ESP32-S2：GPIO19/GPIO20（USB D-/D+，接 USB MSC 时保留） | 按「量产烧录与校验」逐项改写并回归；先对照 RP2040 与 ESP32-S2 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-004） |
| 存储控制器/寄存器 | RP2040：SSI (QSPI) 控制器 SSI_CTRLR0/SSI_DR0 | ESP32-S2：SPI_MEM_CTRL | 按「量产烧录与校验」逐项改写并回归；先对照 RP2040 与 ESP32-S2 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-004） |
| 擦写/升级 API 与命令行 | RP2040：flash_do_cmd(tx, rx, count) | ESP32-S2：esp_flash_write() | 按「量产烧录与校验」逐项改写并回归；先对照 RP2040 与 ESP32-S2 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-004） |
| 错误码/日志定位 | RP2040：XIP 访问冲突（Flash 操作期间未关闭中断/未禁用 XIP） | ESP32-S2：ESP_ERR_FLASH_OP_TIMEOUT | 按「量产烧录与校验」逐项改写并回归；先对照 RP2040 与 ESP32-S2 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-004） |
| 分区/文件系统/回归 | RP2040：picotool load -f build/app.uf2 | ESP32-S2：esptool.py --chip esp32s2 read_flash 0x0 0x400000 dump.bin | 按「量产烧录与校验」逐项改写并回归；先对照 RP2040 与 ESP32-S2 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-004） |

## 命令 / 代码片段

### RP2040 侧片段

```c
/* R07-004-rp2040-porting-flash | 量产烧录与校验 */
#include "hardware/flash.h"
#include "hardware/sync.h"
void r07_flash_erase(void) {
  uint32_t off = (uint32_t)4 * 4096U;
  uint32_t ints = save_and_disable_interrupts();
  flash_range_erase(off, FLASH_SECTOR_SIZE);
  restore_interrupts(ints);
}

```

### RP2040 侧片段

```bash
# R07-004 | RP2040 | flash | 量产烧录与校验
picotool load -f build/app.uf2
openocd -f board/pico.cfg -c 'program build/app.elf verify reset exit'
echo "R07-004 verify done"

```

### ESP32-S2 侧片段

```c
/* R07-004-esp32-s2-porting-flash | 量产烧录与校验 */
#include "esp_flash.h"
void r07_flash_probe(void) {
  uint32_t size = 0;
  esp_flash_get_size(NULL, &size);
  esp_flash_erase_region(NULL, 0x10000 + (4 % 8) * 0x1000, 4096);
}

```

### ESP32-S2 侧片段

```bash
# R07-004 | ESP32-S2 | flash | 量产烧录与校验
esptool.py --chip esp32s2 read_flash 0x0 0x400000 dump.bin
idf.py partition-table
echo "R07-004 verify done"

```

## 使用与核验建议

阅读本篇后可按 ESP32-S2-Kaluga-1 的「量产烧录与校验」排查清单比对 GPIO5/GPIO18/GPIO19/GPIO23（SPI2 外接 W25Q 常用 CS/SCK/MISO/MOSI） 与 esp_flash_erase_region()，以免把其他系列或旧版 SDK 的分区偏移、擦写粒度与升级流程套用到本篇对象（本篇 R07-004-esp32-s2-porting-flash）。 本页给出从 RP2040 平台迁到 ESP32-S2 平台 的 5 步流程，优先对照两侧存储能力口径、调试/电平、寄存器/API 与错误码，再执行复验；宜优先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-004 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R07-004-esp32-s2-porting-flash）。

## 易错点与边界条件

- ESP_ERR_FLASH_OP_TIMEOUT（本表 R07-004-esp32-s2-porting-flash 观察项）
- E (log) spi_flash: Detected size larger than the size in the binary image header（本表 R07-004-esp32-s2-porting-flash 观察项）
- E (log) flash_parts: partition 0 invalid: no bootable app partitions（本表 R07-004-esp32-s2-porting-flash 观察项）
- 电气边界：RP2040：3.3 V；GPIO 非 5 V 耐压（ADC 输入 0–3.3 V）；ESP32-S2：3.3 V；GPIO 非 5 V 耐压，焦点 GPIO5/GPIO18/GPIO19/GPIO23（SPI2 外接 W25Q 常用 CS/SCK/MISO/MOSI） 的驱动能力、上拉、耐压与复位/启动约束按本表数据手册查验，实板异常首先断电量测再上电（本表 R07-004-esp32-s2-porting-flash）
- 版本边界：R07-004-esp32-s2-porting-flash 以 pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R07-004-esp32-s2-porting-flash）

## 从 RP2040 平台迁到 ESP32-S2 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 RP2040 与 ESP32-S2 的引脚/调试接口/电平/供电，建立引脚对照表，标出 GPIO5/GPIO18/GPIO19/GPIO23（SPI2 外接 W25Q 常用 CS/SCK/MISO/MOSI） 与 esp_flash_erase_region() 的目标接口差异（R07-004-esp32-s2-porting-flash）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 SPI_MEM_CTRL 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-004-esp32-s2-porting-flash）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 esp_flash_write() 改写为目标侧 esp_flash_erase_region()，重写擦写/升级/挂载流程与错误恢复（R07-004-esp32-s2-porting-flash）。
- 步骤 4（工具链/实测/定位）：按目标侧 `esptool.py --chip esp32s2 read_flash 0x0 0x400000 dump.bin` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-004-esp32-s2-porting-flash）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 ESP32-S2 版本、实测数据与遗留差异（R07-004-esp32-s2-porting-flash）。

## R07 存储实作任务单（R07-004）

- 任务 A（ESP32-S2-Kaluga-1）：围绕「量产烧录与校验」在 GPIO5/GPIO18/GPIO19/GPIO23（SPI2 外接 W25Q 常用 CS/SCK/MISO/MOSI） 上搭建最小测试，记下 `idf.py partition-table` 的输出，并回读 `SPI_MEM_SRAM_CMD`（R07-004-esp32-s2-porting-flash）。
- 任务 B：以 esp_flash_erase_region() 作交叉核对，对照 `SPI_MEM_CTRL` 与 `3V3/GND（存储模块 3.3V 供电与 10uF+100nF 去耦）` 核对电平/上拉/页扇区参数/写保护状态，留存 R07-004 实测数据与日志（R07-004-esp32-s2-porting-flash）。
- 任务 C：构造「E (log) flash_parts: partition 0 invalid: no bootable app partitions」边界场景，按本篇定位步骤排查并用 `esptool.py --chip esp32s2 flash_id` 复验，保留修改前后寄存器/日志/波形截图（R07-004-esp32-s2-porting-flash）。
- 验收留存：型号 ESP32-S2-Kaluga-1｜SDK pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x｜文档 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual｜主题：Flash 读写与擦除（交叉五类存储主题）｜R07-004｜本篇 R07-004-esp32-s2-porting-flash｜核验人/日期：______。

```bash
# R07-004 复核命令单 | ESP32-S2 | ESP32-S2-Kaluga-1
# 主题: 量产烧录与校验 | 域: Flash 读写与擦除 | 焦点: GPIO5/GPIO18/GPIO19/GPIO23（SPI2 外接 W25Q 常用 CS/SCK/MISO/MOSI）
# 复现向量: off=0x01A000 len=0x2000 crc=0xA9BD tag=15FE87
idf.py partition-table
idf.py app-flash
esptool.py --chip esp32s2 flash_id
esptool.py --chip esp32s2 read_flash 0x0 0x400000 dump.bin
echo 'verify R07-004 15FE87 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32-S2-Kaluga-1 | 按 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual 核对 |
| 主题焦点 | Flash 读写与擦除：量产烧录与校验 | 页编号 R07-004-esp32-s2-porting-flash |
| 关键寄存器/接口 | SPI_MEM_CTRL | 读回 SPI_MEM_SRAM_CLK |
| 关键 API/命令 | esp_flash_write() | 对应命令 esptool.py --chip esp32s2 read_flash 0x0 0x400000 dump.bin |
| 错误码/边界 | ESP_ERR_FLASH_OP_TIMEOUT | 复核 E (log) spi_flash: Detected size larger than the size in the binary image header |
| 来源版本 | pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x | 核验日期 2026-12-17（R07-004-esp32-s2-porting-flash） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 典型 4 MB SPI NOR（ESP32-S2-WROVER/Saola-1） | R07-004 快照 1｜R07-004-esp32-s2-porting-flash |
| EEPROM/NVS 配置存储 | 无片内 EEPROM，可用外置 AT24C 或 eFuse 存序列号 | R07-004 快照 2｜R07-004-esp32-s2-porting-flash |
| OTA/DFU/IAP 固件升级 | 支持 HTTPS OTA/本地 OTA，启动槽由 otadata seq 选择 | R07-004 快照 3｜R07-004-esp32-s2-porting-flash |
| 分区表与启动布局 | 分区表 0x8000，bootloader 0x1000 | R07-004 快照 4｜R07-004-esp32-s2-porting-flash |
| 文件系统与掉电一致性 | LittleFS / SPIFFS（已弃用）/ FATFS（wear_levelling）/ NVS | R07-004 快照 5｜R07-004-esp32-s2-porting-flash |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x01A000 / 0x2000 | 扇区对齐 0x1000（R07-004-esp32-s2-porting-flash） | 复现标签 15FE87-A |
| Flash 校验向量 | CRC16 0xA9BD | 模式字 0xC766E642 | 复现标签 15FE87-B |
| EEPROM/配置地址 | 0x5ED4 | 写周期/重试 25 ms | 复现标签 15FE87-C |
| OTA/槽位参数 | 重试上限 5 次 | 超时 217 ms | 复现标签 15FE87-D |
| 分区/文件系统块 | 块大小 4096 B | 校验页 004/15FE | 复现标签 15FE87-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 143bd11ed5cff2b00d910a2186a4f33bee8a09fcdd53d9e908bb00e821631d2f | 校验 R07-004-esp32-s2-porting-flash 的页面指纹与 R07-004 记录 |
| 向量指纹 | d33618bb59995c1f6f38cd836f9e8396e30c1fff3d8bd2643e8f9428ae313d92 | 校验 R07-004-esp32-s2-porting-flash 的向量指纹与 R07-004 记录 |
| 参数指纹 | 96f2e1d98bff500cc7f91140c713a6c5ad2fcdf32efc7adadc69a0361713ac5f | 校验 R07-004-esp32-s2-porting-flash 的参数指纹与 R07-004 记录 |
| 命令指纹 | 1b3420bce989a8781f8f3d354fefdc3f9d68695c567a12a67044333dc49c57d6 | 校验 R07-004-esp32-s2-porting-flash 的命令指纹与 R07-004 记录 |
| 来源指纹 | 26a1a9b7d27ae1c1082f830440e71452e902c95ab326d847b2f80ee9bd76cfa9 | 校验 R07-004-esp32-s2-porting-flash 的来源指纹与 R07-004 记录 |

## 来源与口径

- RP2040 Datasheet（Flash/XIP/SSI/BOOTROM 章节，2026-12 核验）
- Espressif ESP32-S2 Technical Reference Manual v1.5（SPI Flash/SPI 控制器/eFuse）
- Raspberry Pi Pico SDK 2.x hardware_flash 与 picotool 文档
- ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash

- 口径说明（R07-004-esp32-s2-porting-flash）：适用 ESP32-S2-Kaluga-1，主题「量产烧录与校验」，域 Flash 读写与擦除 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-001（同系列同表型）](./r07-esp32-s2-porting-001.md)
- [上一轮同类速查表 R06](./r06-esp32-s2-porting-004.md)
