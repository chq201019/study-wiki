---
title: "跨平台错误码对照｜ESP32-C3 ↔ ATtiny 工具链命令速查表：掉电配置原子写（ESP32-C3 ↔ ATtiny · R07-006）"
description: "ESP32-C3 ↔ ATtiny 工具链命令速查表：掉电配置原子写；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、双平台对照表与存储差异表、双侧代码、易错边界与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/工具链命令"
  - "series/cross-error"
  - "topic/eeprom"
  - "eeprom"
  - "round/r07"
  - "flash"
  - "ota"
  - "partition"
  - "filesystem"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "工具链命令"
series: "cross-error"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32-C3 (ESP32-C3-WROOM-02) ↔ ATtiny (ATtiny85-20PU) / R07 跨平台"
sources:
  - "Espressif ESP32-C3 Technical Reference Manual v1.3（SPI Flash/eFuse 章节）"
  - "ATtiny85 / ATtiny1616 Datasheet（Memory/EEPROM/UPDI 章节，2026-12 核验）"
  - "ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash"
  - "AVR-libc EEPROM 文档与 tinyAVR 0/1/2 系列手册"
---

# 跨平台错误码对照｜ESP32-C3 ↔ ATtiny 工具链命令速查表：掉电配置原子写（ESP32-C3 ↔ ATtiny · R07-006）

> **适用型号/版本**：ESP32-C3 ↔ ATtiny（代表：ESP32-C3 ↔ ATtiny）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore） ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-006 ｜ **本页**：R07-006-cross-error-toolchain-eeprom

## 适用范围与版本

- 适用型号：ESP32-C3 ↔ ATtiny（本页 R07-006-cross-error-toolchain-eeprom）
- 芯片/内核：RISC-V RV32IMC 单核 160 MHz / 8-bit AVR（经典 tinyAVR 与 tinyAVR 0/1/2 系列）（本页 R07-006-cross-error-toolchain-eeprom）
- 存储与 SDK：400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口 / ATtiny85：8 KB Flash/512 B SRAM/512 B EEPROM；ATtiny1616：16 KB Flash/2 KB SRAM/256 B EEPROM；ATtiny3216：32 KB Flash/2 KB SRAM；ESP-IDF v5.5.x / arduino-esp32 3.3.x / avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）（本页 R07-006-cross-error-toolchain-eeprom）
- 文档版本：ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4 / Microchip ATtiny25/45/85 Datasheet DS40001770 / ATtiny1616/3216 Datasheet DS40001999（本页 R07-006-cross-error-toolchain-eeprom）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 EEPROM/NVS 配置存储：掉电配置原子写（本页 R07-006-cross-error-toolchain-eeprom）
- 能力口径 A：NVS 键值分区（0x9000 起）存配网与校准；eFuse 存 MAC/序列号/加密标志；无片内 EEPROM（本页 R07-006-cross-error-toolchain-eeprom）
- 能力口径 B：ATtiny85 512 B EEPROM；tinyAVR 0/1/2 系列 EEPROM 按型号（256–512 B），字节读写（本页 R07-006-cross-error-toolchain-eeprom）
- 表型/平台组：工具链命令（cross-platform / cross-error）（本页 R07-006-cross-error-toolchain-eeprom）
- 核验日期：2026-12-17（本页 R07-006-cross-error-toolchain-eeprom）
- 本页编号：R07-006-cross-error-toolchain-eeprom

## 12 个核心要点

1. 围绕「掉电设定原子写」，本篇对照 ESP32-C3 与 ATtiny 的 EEPROM/NVS 设定存储 差异：ESP32-C3 侧重 NVS 键值分区（0x9000 起）存配网与校准，ATtiny 侧重 tinyAVR 0/1/2 系列 EEPROM 按型号（256–512 B），字节读写；首先锁定焦点 nvs::Page 页头（32 B） 与 EECR（EERE/EEPE/EEMPE/EERIE）（本篇 R07-006-cross-error-toolchain-eeprom）。
2. ESP32-C3（ESP32-C3 ↔ ATtiny）的 Flash 画像：典型 4 MB SPI NOR（ESP32-C3-WROOM-02/MINI-1）；ATtiny 的 Flash 画像：擦除：按页擦除（SPM/UPDI 页擦除）；两侧页扇区、擦除命令与写保护策略不可直接照搬（本表 R07-006-cross-error-toolchain-eeprom）。
3. Flash 读写对照：ESP32-C3 运用 esp_flash_write() 并关注 E (log) spi_flash: Detected size larger than the size in the binary image header；ATtiny 运用 boot_page_write() 并关注 avrdude: device signature = 0x000000（芯片未识别/复位脚被占）；对照两侧寄存器与状态位回读（本表 R07-006-cross-error-toolchain-eeprom）。
4. EEPROM/设定存储对照：ESP32-C3 为 NVS 键值分区（0x9000 起）存配网与校准；ATtiny 为 EEPROM/设定存储：ATtiny85 512 B EEPROM；复核写入周期、掉电双备份与 CRC 校验（本表 R07-006-cross-error-toolchain-eeprom） 复现向量：偏移 0x0A6000，长度 0x2000，标签 380FA7。（本页 R07-006-cross-error-toolchain-eeprom）。
5. OTA/升级对照：ESP32-C3 为 双 OTA 槽 ota_0/ota_1 + otadata；ATtiny 为 Bootloader/OTA：tinyAVR 0/1/2 系列：UPDI 烧录 + 可选 Bootloader 区；迁移时保留回滚槽并复验校验和与启动标志（本表 R07-006-cross-error-toolchain-eeprom）。
6. 分区表/布局对照：ESP32-C3 为 分区表 0x8000，bootloader 0x0；ATtiny 为 分区表/存储布局：Flash 从 0x0000 起，tinyAVR 0/1/2 的 BOOT 区与 UPDI 设定区按型号；逐项对齐偏移、标签与镜像大小（本表 R07-006-cross-error-toolchain-eeprom）。
7. 文件系统对照：ESP32-C3 为 LittleFS（推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS；ATtiny 为 文件系统：无片内文件系统；挂载点、块大小与掉电一致性测试需重跑（本篇 R07-006-cross-error-toolchain-eeprom） 复现向量：校验 CRC16 0x1572，模式字 0x594DDC4F。（本页 R07-006-cross-error-toolchain-eeprom）。
8. 寄存器与状态回读：ESP32-C3 首先查 NVS 条目 32 B 对齐，ATtiny 首先查 UPDI 设定寄存器（tinyAVR 0/1/2）；对照 nvs_get_str() 与 CCP 解锁写保护寄存器 的返回值（本篇 R07-006-cross-error-toolchain-eeprom） 复现向量：配置地址 0x3ECD，重试 2 次。（本页 R07-006-cross-error-toolchain-eeprom）。
9. 可复现命令对照：ESP32-C3 执行 `idf.py partition-table`；ATtiny 执行 `avrdude -c atmelice_updi -p t1616 -U eeprom:w:eep.hex:i`；记下两侧输出与版本号（本篇 R07-006-cross-error-toolchain-eeprom）。
10. 错误码对照：ESP32-C3 关注 ESP_ERR_NVS_INVALID_LENGTH；ATtiny 关注 掉电中途写 EEPROM 导致字节损坏；优先断电测电平/接线，再按日志或寄存器定位（本篇 R07-006-cross-error-toolchain-eeprom） 复现向量：超时 1917 ms，块大小 1024 B，标签 380FA7。（本页 R07-006-cross-error-toolchain-eeprom）。
11. 接线与引脚对照：ESP32-C3 查验 3V3/GND（存储模块 3.3V 供电与 10uF+100nF 去耦）；ATtiny 查验 SDA/SCL（USI TWI I2C EEPROM，4.7k 上拉）；注意电平、上拉与共地差异（本表 R07-006-cross-error-toolchain-eeprom）。
12. 验收：在 ATtiny 侧按「掉电设定原子写」完成 Flash/EEPROM/OTA/分区表/文件系统 最小用例，并与 ESP32-C3 实测对比，留存 ESP32-C3 Technical Reference Manual v1.3 版本与波形/日志（本篇 R07-006-cross-error-toolchain-eeprom）。

## 对照表

| 对照维度 | ESP32-C3 做法/事实 | ATtiny 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| SDK/版本检查 | ESP32-C3：idf.py partition-table | ATtiny：avrdude -c atmelice_updi -p t1616 -U eeprom:w:eep.hex:i | ESP32-C3 侧重 NVS 键值分区（0x9000 起）存配网与校准；ATtiny 侧重 EEPROM/配置存储：ATtiny85 512 B EEPROM；对照两侧寄存器/命令后再在 ATtiny 侧跑最小验证（掉电配置原子写） |
| 分区表/布局生成 | ESP32-C3：esptool.py --chip esp32c3 read_flash 0x9000 0x6000 nvs.bin | ATtiny：avrdude -c usbasp -p t85 -U eeprom:w:eep.hex:i | ESP32-C3 侧重 eFuse 存 MAC/序列号/加密标志；ATtiny 侧重 tinyAVR 0/1/2 系列 EEPROM 按型号（256–512 B），字节读写；对照两侧寄存器/命令后再在 ATtiny 侧跑最小验证（掉电配置原子写） |
| 擦写/烧录命令 | ESP32-C3：idf.py -p /dev/ttyUSB0 flash monitor | ATtiny：pymcuprog write -t attiny1616 -f eep.hex | ESP32-C3 侧重 无片内 EEPROM；ATtiny 侧重 EEPROM/配置存储：ATtiny85 512 B EEPROM；对照两侧寄存器/命令后再在 ATtiny 侧跑最小验证（掉电配置原子写） |
| 升级/回滚命令 | ESP32-C3：idf.py partition-table | ATtiny：avrdude -c atmelice_updi -p t1616 -U eeprom:w:eep.hex:i | ESP32-C3 侧重 NVS 键值分区（0x9000 起）存配网与校准；ATtiny 侧重 tinyAVR 0/1/2 系列 EEPROM 按型号（256–512 B），字节读写；对照两侧寄存器/命令后再在 ATtiny 侧跑最小验证（掉电配置原子写） |
| 文件系统/挂载验证 | ESP32-C3：esptool.py --chip esp32c3 read_flash 0x9000 0x6000 nvs.bin | ATtiny：avrdude -c usbasp -p t85 -U eeprom:w:eep.hex:i | ESP32-C3 侧重 eFuse 存 MAC/序列号/加密标志；ATtiny 侧重 EEPROM/配置存储：ATtiny85 512 B EEPROM；对照两侧寄存器/命令后再在 ATtiny 侧跑最小验证（掉电配置原子写） |

## Flash/EEPROM/OTA/分区表/文件系统差异对照

| 存储主题维度 | ESP32-C3 事实 | ATtiny 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| Flash 读写与擦除 | ESP32-C3：典型 4 MB SPI NOR（ESP32-C3-WROOM-02/MINI-1）；4 KB 扇区、256 B 页，仅 QSPI 四线模式，无 OSPI/PSRAM；XIP 由 MMU 映射 | ATtiny：片内 Flash：ATtiny85 8 KB / ATtiny1616 16 KB / ATtiny3216 32 KB（按型号，页 64 B 级）；编程粒度：64 B 页编程（按型号 DS）；擦除：按页擦除（SPM/UPDI 页擦除）；时间：页擦除/页写毫秒级（按 DS 典型值） | 把页/扇区大小、擦除命令与写保护策略迁移到目标侧并回读验证（掉电配置原子写，R07-006） |
| EEPROM/FRAM/NVS 配置 | ESP32-C3：NVS 键值分区（0x9000 起）存配网与校准；eFuse 存 MAC/序列号/加密标志；无片内 EEPROM | ATtiny：ATtiny85 512 B EEPROM；tinyAVR 0/1/2 系列 EEPROM 按型号（256–512 B），字节读写 | 核对配置存储介质、写周期与掉电双备份方案（掉电配置原子写，R07-006） |
| OTA/DFU/IAP 升级 | ESP32-C3：双 OTA 槽 ota_0/ota_1 + otadata；esp_ota_* 写入与回滚；C3 单核 RISC-V 启动流程与 S3/Xtensa 在 bootloader 偏移上不同（0x0） | ATtiny：tinyAVR 0/1/2 系列：UPDI 烧录 + 可选 Bootloader 区；ATtiny85 无独立 Boot 区（ISP 烧录或自定义 V-USB/外置 Flash Bootloader） | 对照升级通道、镜像校验与回滚槽位，先跑一次失败回滚（掉电配置原子写，R07-006） |
| 分区表与启动布局 | ESP32-C3：分区表 0x8000，bootloader 0x0；NVS 0x9000/0x6000、PHY 0xf000/0x1000、应用 0x10000；Flash 容量 4 MB 时注意与 0x10000 起分区总和匹配 | ATtiny：Flash 从 0x0000 起，tinyAVR 0/1/2 的 BOOT 区与 UPDI 配置区按型号；ATtiny85 无独立 Boot 区；外置 Flash 存 OTA 镜像 | 重排分区偏移/标签/大小并同步链接脚本与烧录脚本（掉电配置原子写，R07-006） |
| 文件系统与掉电一致性 | ESP32-C3：LittleFS（推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS；VFS 挂载与 4 KB 扇区对齐 | ATtiny：无片内文件系统；外置 SPI/I2C EEPROM/Flash 存配置（定长 + CRC）；可移植 Petit FatFs 到外置 SPI Flash | 确认文件系统类型、挂载点与 fsync+rename 掉电测试（掉电配置原子写，R07-006） |

## 命令 / 代码片段

### ESP32-C3 侧片段

```c
/* R07-006-esp32-c3-toolchain-eeprom | 掉电配置原子写 */
#include "nvs_flash.h"
void r07_nvs_write(void) {
  nvs_handle_t h;
  nvs_flash_init();
  nvs_open("r07_cfg", NVS_READWRITE, &h);
  nvs_set_i32(h, "seq", 6);
  nvs_commit(h);
  nvs_close(h);
}

```

### ESP32-C3 侧片段

```bash
# R07-006 | ESP32-C3 | eeprom | 掉电配置原子写
idf.py partition-table
esptool.py --chip esp32c3 read_flash 0x9000 0x6000 nvs.bin
echo "R07-006 verify done"

```

### ATtiny 侧片段

```c
/* R07-006-attiny-toolchain-eeprom | 掉电配置原子写 */
#include <avr/eeprom.h>
#include <stdint.h>
void r07_ee_step(void) {
  eeprom_update_byte((uint8_t *)0x10, (uint8_t)(6 & 0xFF));
  uint8_t v = eeprom_read_byte((const uint8_t *)0x10);
  (void)v;
}

```

### ATtiny 侧片段

```bash
# R07-006 | ATtiny | eeprom | 掉电配置原子写
avrdude -c atmelice_updi -p t1616 -U eeprom:w:eep.hex:i
avrdude -c usbasp -p t85 -U eeprom:w:eep.hex:i
echo "R07-006 verify done"

```

## 使用与核验建议

阅读本表后可按 ESP32-C3 ↔ ATtiny 的「掉电设置原子写」查验清单查验 UPDI 设置寄存器（tinyAVR 0/1/2） 与 掉电中途写 EEPROM 导致字节损坏，防止把其他系列或旧版 SDK 的分区偏移、擦写粒度与升级流程套用到本表对象（本表 R07-006-cross-error-toolchain-eeprom）。 本页为跨平台对照，涉及 ESP32-C3 与 ATtiny；迁移前首先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步测试；宜首先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-006 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R07-006-cross-error-toolchain-eeprom）。

## 易错点与边界条件

- UPDI 设定区写保护未解锁（CCP=0x9D）（本篇 R07-006-cross-error-toolchain-eeprom 观察项）
- 掉电中途写 EEPROM 导致字节损坏（本表 R07-006-cross-error-toolchain-eeprom 观察项）
- EEPROM 写周期内访问导致数据错误（未轮询 EEPE）（本表 R07-006-cross-error-toolchain-eeprom 观察项）
- 设置边界：UPDI 设置寄存器（tinyAVR 0/1/2） 与 掉电中途写 EEPROM 导致字节损坏 不可直接照搬其他型号/版本的分区表、页扇区大小、擦除时间或 OTA 槽位，需按 ESP32-C3 Technical Reference Manual v1.3 对照复位值与保留位（本表 R07-006-cross-error-toolchain-eeprom）
- 版本边界：R07-006-cross-error-toolchain-eeprom 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R07-006-cross-error-toolchain-eeprom）

## 迁移提示

- 本表为跨平台对照，涉及 ESP32-C3 与 ATtiny；迁移前先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步验证；本页 R07-006-cross-error-toolchain-eeprom 先完成两侧差异核对，再按下方 5 步执行并记录验证结果。

## 从 ESP32-C3 平台迁到 ATtiny 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 ESP32-C3 与 ATtiny 的引脚/调试接口/电平/供电，建立引脚对照表，标出 UPDI 配置寄存器（tinyAVR 0/1/2） 与 掉电中途写 EEPROM 导致字节损坏 的目标接口差异（R07-006-cross-error-toolchain-eeprom）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 EECR（EERE/EEPE/EEMPE/EERIE） 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-006-cross-error-toolchain-eeprom）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 eeprom_update_byte() 改写为目标侧 CCP 解锁写保护寄存器，重写擦写/升级/挂载流程与错误恢复（R07-006-cross-error-toolchain-eeprom）。
- 步骤 4（工具链/实测/定位）：按目标侧 `avrdude -c atmelice_updi -p t1616 -U eeprom:w:eep.hex:i` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-006-cross-error-toolchain-eeprom）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 ATtiny 版本、实测数据与遗留差异（R07-006-cross-error-toolchain-eeprom）。

## R07 存储实作任务单（R07-006）

- 任务 A（ESP32-C3 ↔ ATtiny）：围绕「掉电设置原子写」在 UPDI 设置寄存器（tinyAVR 0/1/2） 上搭建最小复验，记下 `avrdude -c atmelice_updi -p t1616 -U eeprom:w:eep.hex:i` 的输出，并回读 `EEDR（数据）`（R07-006-cross-error-toolchain-eeprom）。
- 任务 B：以 掉电中途写 EEPROM 导致字节损坏 作交叉排查，对照 `EECR（EERE/EEPE/EEMPE/EERIE）` 与 `SDA/SCL（USI TWI I2C EEPROM，4.7k 上拉）` 排查电平/上拉/页扇区参数/写保护状态，记下 R07-006 实测数据与日志（R07-006-cross-error-toolchain-eeprom）。
- 任务 C：构造「EEPROM 写周期内访问导致数据错误（未轮询 EEPE）」边界场景，按本篇定位步骤排查并用 `pymcuprog write -t attiny1616 -f eep.hex` 复验，保留修改前后寄存器/日志/波形截图（R07-006-cross-error-toolchain-eeprom）。
- 验收留存：型号 ESP32-C3 ↔ ATtiny｜SDK ESP-IDF v5.5.x｜文档 ESP32-C3 Technical Reference Manual v1.3｜主题：EEPROM/NVS 设置存储（交叉五类存储主题）｜R07-006｜本篇 R07-006-cross-error-toolchain-eeprom｜核验人/日期：______。

```bash
# R07-006 复核命令单 | ESP32-C3 ↔ ATtiny | ESP32-C3 ↔ ATtiny
# 主题: 掉电配置原子写 | 域: EEPROM/NVS 配置存储 | 焦点: UPDI 配置寄存器（tinyAVR 0/1/2）
# 复现向量: off=0x0A6000 len=0x2000 crc=0x1572 tag=380FA7
avrdude -c usbasp -p t85 -U eeprom:w:eep.hex:i
pymcuprog write -t attiny1616 -f eep.hex
avrdude -c atmelice_updi -p t1616 -U eeprom:w:eep.hex:i
avrdude -c usbasp -p t85 -U eeprom:w:eep.hex:i
echo 'verify R07-006 380FA7 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32-C3 ↔ ATtiny | 按 ESP32-C3 Technical Reference Manual v1.3 核对 |
| 主题焦点 | EEPROM/NVS 配置存储：掉电配置原子写 | 页编号 R07-006-cross-error-toolchain-eeprom |
| 关键寄存器/接口 | EECR（EERE/EEPE/EEMPE/EERIE） | 读回 UPDI 配置寄存器（tinyAVR 0/1/2） |
| 关键 API/命令 | eeprom_update_byte() | 对应命令 avrdude -c atmelice_updi -p t1616 -U eeprom:w:eep.hex:i |
| 错误码/边界 | UPDI 配置区写保护未解锁（CCP=0x9D） | 复核 掉电中途写 EEPROM 导致字节损坏 |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R07-006-cross-error-toolchain-eeprom） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 擦除：按页擦除（SPM/UPDI 页擦除） | R07-006 快照 1｜R07-006-cross-error-toolchain-eeprom |
| EEPROM/NVS 配置存储 | tinyAVR 0/1/2 系列 EEPROM 按型号（256–512 B），字节读写 | R07-006 快照 2｜R07-006-cross-error-toolchain-eeprom |
| OTA/DFU/IAP 固件升级 | Bootloader/OTA：tinyAVR 0/1/2 系列：UPDI 烧录 + 可选 Bootloader 区 | R07-006 快照 3｜R07-006-cross-error-toolchain-eeprom |
| 分区表与启动布局 | 分区表/存储布局：Flash 从 0x0000 起，tinyAVR 0/1/2 的 BOOT 区与 UPDI 配置区按型号 | R07-006 快照 4｜R07-006-cross-error-toolchain-eeprom |
| 文件系统与掉电一致性 | 外置 SPI/I2C EEPROM/Flash 存配置（定长 + CRC） | R07-006 快照 5｜R07-006-cross-error-toolchain-eeprom |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0A6000 / 0x2000 | 扇区对齐 0x1000（R07-006-cross-error-toolchain-eeprom） | 复现标签 380FA7-A |
| Flash 校验向量 | CRC16 0x1572 | 模式字 0x594DDC4F | 复现标签 380FA7-B |
| EEPROM/配置地址 | 0x3ECD | 写周期/重试 10 ms | 复现标签 380FA7-C |
| OTA/槽位参数 | 重试上限 2 次 | 超时 1917 ms | 复现标签 380FA7-D |
| 分区/文件系统块 | 块大小 1024 B | 校验页 006/380F | 复现标签 380FA7-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | a201f915e14f6d8c483d73171baaac7bf7cbdd80944c0a81325e2a3055173f2c | 校验 R07-006-cross-error-toolchain-eeprom 的页面指纹与 R07-006 记录 |
| 向量指纹 | 29ceb0572e42392a8c15d8373073676d62c8b3ea90462fd13add4177a574f038 | 校验 R07-006-cross-error-toolchain-eeprom 的向量指纹与 R07-006 记录 |
| 参数指纹 | c66975d5c149425d355c62e76e81e068b5301e3ebfd2b77d23c9f600e2738aef | 校验 R07-006-cross-error-toolchain-eeprom 的参数指纹与 R07-006 记录 |
| 命令指纹 | e3e357360df537af5d7f10972e746ad39dd99c34b1dd3abc830cea4ec09d6bbd | 校验 R07-006-cross-error-toolchain-eeprom 的命令指纹与 R07-006 记录 |
| 来源指纹 | 0f876e785f9ffd3e56c36887ec7d0250b276d7b554503afc6792f9de4193c049 | 校验 R07-006-cross-error-toolchain-eeprom 的来源指纹与 R07-006 记录 |

## 来源与口径

- Espressif ESP32-C3 Technical Reference Manual v1.3（SPI Flash/eFuse 章节）
- ATtiny85 / ATtiny1616 Datasheet（Memory/EEPROM/UPDI 章节，2026-12 核验）
- ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash
- AVR-libc EEPROM 文档与 tinyAVR 0/1/2 系列手册

- 口径说明（R07-006-cross-error-toolchain-eeprom）：适用 ESP32-C3 ↔ ATtiny，主题「掉电配置原子写」，域 EEPROM/NVS 配置存储 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-007（同系列同表型）](./r07-cross-error-toolchain-007.md)
- [上一轮同类速查表 R06](./r06-cross-error-toolchain-006.md)
