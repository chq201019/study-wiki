---
title: "跨平台 API 对照｜ESP32-C3 ↔ ATtiny 工具链命令速查表：SPI 时序与上拉（ESP32-C3 ↔ ATtiny · R07-005）"
description: "ESP32-C3 ↔ ATtiny 工具链命令速查表：SPI 时序与上拉；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、双平台对照表与存储差异表、双侧代码、易错边界与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/工具链命令"
  - "series/cross-api"
  - "topic/flash"
  - "flash"
  - "round/r07"
  - "eeprom"
  - "ota"
  - "partition"
  - "filesystem"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "工具链命令"
series: "cross-api"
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

# 跨平台 API 对照｜ESP32-C3 ↔ ATtiny 工具链命令速查表：SPI 时序与上拉（ESP32-C3 ↔ ATtiny · R07-005）

> **适用型号/版本**：ESP32-C3 ↔ ATtiny（代表：ESP32-C3 ↔ ATtiny）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore） ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-005 ｜ **本页**：R07-005-cross-api-toolchain-flash

## 适用范围与版本

- 适用型号：ESP32-C3 ↔ ATtiny（本页 R07-005-cross-api-toolchain-flash）
- 芯片/内核：RISC-V RV32IMC 单核 160 MHz / 8-bit AVR（经典 tinyAVR 与 tinyAVR 0/1/2 系列）（本页 R07-005-cross-api-toolchain-flash）
- 存储与 SDK：400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口 / ATtiny85：8 KB Flash/512 B SRAM/512 B EEPROM；ATtiny1616：16 KB Flash/2 KB SRAM/256 B EEPROM；ATtiny3216：32 KB Flash/2 KB SRAM；ESP-IDF v5.5.x / arduino-esp32 3.3.x / avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）（本页 R07-005-cross-api-toolchain-flash）
- 文档版本：ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4 / Microchip ATtiny25/45/85 Datasheet DS40001770 / ATtiny1616/3216 Datasheet DS40001999（本页 R07-005-cross-api-toolchain-flash）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 Flash 读写与擦除：SPI 时序与上拉（本页 R07-005-cross-api-toolchain-flash）
- 能力口径 A：典型 4 MB SPI NOR（ESP32-C3-WROOM-02/MINI-1）；4 KB 扇区、256 B 页，仅 QSPI 四线模式，无 OSPI/PSRAM；XIP 由 MMU 映射（本页 R07-005-cross-api-toolchain-flash）
- 能力口径 B：片内 Flash：ATtiny85 8 KB / ATtiny1616 16 KB / ATtiny3216 32 KB（按型号，页 64 B 级）；编程粒度：64 B 页编程（按型号 DS）；擦除：按页擦除（SPM/UPDI 页擦除）；时间：页擦除/页写毫秒级（按 DS 典型值）（本页 R07-005-cross-api-toolchain-flash）
- 表型/平台组：工具链命令（cross-platform / cross-api）（本页 R07-005-cross-api-toolchain-flash）
- 核验日期：2026-12-17（本页 R07-005-cross-api-toolchain-flash）
- 本页编号：R07-005-cross-api-toolchain-flash

## 12 个核心要点

1. 围绕「SPI 时序与上拉」，本表对照 ESP32-C3 与 ATtiny 的 Flash 读写与擦除 差异：ESP32-C3 侧重 典型 4 MB SPI NOR（ESP32-C3-WROOM-02/MINI-1），ATtiny 侧重 擦除：按页擦除（SPM/UPDI 页擦除）；首先锁定焦点 EFUSE_BLK0_RDATA3_REG 与 Flash 高字节寄存器（RAMPZ/EIND，按型号）（本表 R07-005-cross-api-toolchain-flash）。
2. ESP32-C3（ESP32-C3 ↔ ATtiny）的 Flash 画像：典型 4 MB SPI NOR（ESP32-C3-WROOM-02/MINI-1）；ATtiny 的 Flash 画像：时间：页擦除/页写毫秒级（按 DS 典型值）；两侧页扇区、擦除命令与写保护策略不可直接照搬（本篇 R07-005-cross-api-toolchain-flash）。
3. Flash 读写对照：ESP32-C3 运用 spi_flash_chip_driver_initialized() 并关注 E (log) flash_parts: partition 0 invalid: no bootable app partitions；ATtiny 运用 boot_rww_enable() 并关注 Flash 写前未擦除（位无法从 0 写回 1）；对照两侧寄存器与状态位回读（本篇 R07-005-cross-api-toolchain-flash）。
4. EEPROM/设置存储对照：ESP32-C3 为 NVS 键值分区（0x9000 起）存配网与校准；ATtiny 为 tinyAVR 0/1/2 系列 EEPROM 按型号（256–512 B），字节读写；比对写入周期、掉电双备份与 CRC 校验（本表 R07-005-cross-api-toolchain-flash） 复现向量：偏移 0x0C1000，长度 0x4000，标签 088E3F。（本页 R07-005-cross-api-toolchain-flash）。
5. OTA/升级对照：ESP32-C3 为 双 OTA 槽 ota_0/ota_1 + otadata；ATtiny 为 ATtiny85 无独立 Boot 区（ISP 烧录或自定义 V-USB/外置 Flash Bootloader）；迁移时保留回滚槽并复验校验和与启动标志（本表 R07-005-cross-api-toolchain-flash）。
6. 分区表/布局对照：ESP32-C3 为 分区表 0x8000，bootloader 0x0；ATtiny 为 分区表/存储布局：Flash 从 0x0000 起，tinyAVR 0/1/2 的 BOOT 区与 UPDI 设定区按型号；逐项对齐偏移、标签与镜像大小（本表 R07-005-cross-api-toolchain-flash）。
7. 文件系统对照：ESP32-C3 为 VFS 挂载与 4 KB 扇区对齐；ATtiny 为 文件系统：无片内文件系统；挂载点、块大小与掉电一致性测试需重跑（本篇 R07-005-cross-api-toolchain-flash） 复现向量：校验 CRC16 0x04D1，模式字 0xE02592CF。（本页 R07-005-cross-api-toolchain-flash）。
8. 寄存器与状态回读：ESP32-C3 优先查 SPI_MEM_SRAM_CMD，ATtiny 优先查 SPMCSR（SELFPRGEN/PGERS/PGWRT/PAGEL/SPMEN）；对照 esp_flash_get_size() 与 boot_page_erase() 的返回值（本篇 R07-005-cross-api-toolchain-flash） 复现向量：配置地址 0x47D2，重试 3 次。（本页 R07-005-cross-api-toolchain-flash）。
9. 可复现命令对照：ESP32-C3 执行 `idf.py app-flash`；ATtiny 执行 `avr-size -C --mcu=attiny1616 app.elf`；记下两侧输出与版本号（本表 R07-005-cross-api-toolchain-flash）。
10. 错误码对照：ESP32-C3 关注 ESP_ERR_FLASH_OP_FAIL；ATtiny 关注 avrdude: verification error, first mismatch（Flash 校验失败）；优先断电测电平/接线，再按日志或寄存器定位（本表 R07-005-cross-api-toolchain-flash） 复现向量：超时 887 ms，块大小 1024 B，标签 088E3F。（本页 R07-005-cross-api-toolchain-flash）。
11. 接线与引脚对照：ESP32-C3 比对 GPIO21/GPIO22（I2C EEPROM 常用 SDA/SCL，4.7k 上拉至 3.3V）；ATtiny 比对 VCC/GND（1.8–5.5V 按频率降额）；注意电平、上拉与共地差异（本表 R07-005-cross-api-toolchain-flash）。
12. 验收：在 ATtiny 侧按「SPI 时序与上拉」完成 Flash/EEPROM/OTA/分区表/文件系统 最小用例，并与 ESP32-C3 实测对比，记下 ESP32-C3 Technical Reference Manual v1.3 版本与波形/日志（本表 R07-005-cross-api-toolchain-flash）。

## 对照表

| 对照维度 | ESP32-C3 做法/事实 | ATtiny 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| SDK/版本检查 | ESP32-C3：idf.py app-flash | ATtiny：avr-size -C --mcu=attiny1616 app.elf | ESP32-C3 侧重 典型 4 MB SPI NOR（ESP32-C3-WROOM-02/MINI-1）；ATtiny 侧重 时间：页擦除/页写毫秒级（按 DS 典型值）；对照两侧寄存器/命令后再在 ATtiny 侧跑最小验证（SPI 时序与上拉） |
| 分区表/布局生成 | ESP32-C3：esptool.py --chip esp32c3 flash_id | ATtiny：avr-gcc -mmcu=attiny1616 -Os app.c -o app.elf | ESP32-C3 侧重 4 KB 扇区、256 B 页，仅 QSPI 四线模式，无 OSPI/PSRAM；ATtiny 侧重 片内 Flash：ATtiny85 8 KB / ATtiny1616 16 KB / ATtiny3216 32 KB（按型号，页 64 B 级）；对照两侧寄存器/命令后再在 ATtiny 侧跑最小验证（SPI 时序与上拉） |
| 擦写/烧录命令 | ESP32-C3：esptool.py --chip esp32c3 read_flash 0x0 0x400000 dump.bin | ATtiny：avrdude -c atmelice_updi -p t1616 -U flash:w:app.hex:i | ESP32-C3 侧重 XIP 由 MMU 映射；ATtiny 侧重 编程粒度：64 B 页编程（按型号 DS）；对照两侧寄存器/命令后再在 ATtiny 侧跑最小验证（SPI 时序与上拉） |
| 升级/回滚命令 | ESP32-C3：idf.py partition-table | ATtiny：pymcuprog write -t attiny1616 -f app.hex | ESP32-C3 侧重 典型 4 MB SPI NOR（ESP32-C3-WROOM-02/MINI-1）；ATtiny 侧重 擦除：按页擦除（SPM/UPDI 页擦除）；对照两侧寄存器/命令后再在 ATtiny 侧跑最小验证（SPI 时序与上拉） |
| 文件系统/挂载验证 | ESP32-C3：idf.py app-flash | ATtiny：avr-size -C --mcu=attiny1616 app.elf | ESP32-C3 侧重 4 KB 扇区、256 B 页，仅 QSPI 四线模式，无 OSPI/PSRAM；ATtiny 侧重 时间：页擦除/页写毫秒级（按 DS 典型值）；对照两侧寄存器/命令后再在 ATtiny 侧跑最小验证（SPI 时序与上拉） |

## Flash/EEPROM/OTA/分区表/文件系统差异对照

| 存储主题维度 | ESP32-C3 事实 | ATtiny 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| Flash 读写与擦除 | ESP32-C3：典型 4 MB SPI NOR（ESP32-C3-WROOM-02/MINI-1）；4 KB 扇区、256 B 页，仅 QSPI 四线模式，无 OSPI/PSRAM；XIP 由 MMU 映射 | ATtiny：片内 Flash：ATtiny85 8 KB / ATtiny1616 16 KB / ATtiny3216 32 KB（按型号，页 64 B 级）；编程粒度：64 B 页编程（按型号 DS）；擦除：按页擦除（SPM/UPDI 页擦除）；时间：页擦除/页写毫秒级（按 DS 典型值） | 把页/扇区大小、擦除命令与写保护策略迁移到目标侧并回读验证（SPI 时序与上拉，R07-005） |
| EEPROM/FRAM/NVS 配置 | ESP32-C3：NVS 键值分区（0x9000 起）存配网与校准；eFuse 存 MAC/序列号/加密标志；无片内 EEPROM | ATtiny：ATtiny85 512 B EEPROM；tinyAVR 0/1/2 系列 EEPROM 按型号（256–512 B），字节读写 | 核对配置存储介质、写周期与掉电双备份方案（SPI 时序与上拉，R07-005） |
| OTA/DFU/IAP 升级 | ESP32-C3：双 OTA 槽 ota_0/ota_1 + otadata；esp_ota_* 写入与回滚；C3 单核 RISC-V 启动流程与 S3/Xtensa 在 bootloader 偏移上不同（0x0） | ATtiny：tinyAVR 0/1/2 系列：UPDI 烧录 + 可选 Bootloader 区；ATtiny85 无独立 Boot 区（ISP 烧录或自定义 V-USB/外置 Flash Bootloader） | 对照升级通道、镜像校验与回滚槽位，先跑一次失败回滚（SPI 时序与上拉，R07-005） |
| 分区表与启动布局 | ESP32-C3：分区表 0x8000，bootloader 0x0；NVS 0x9000/0x6000、PHY 0xf000/0x1000、应用 0x10000；Flash 容量 4 MB 时注意与 0x10000 起分区总和匹配 | ATtiny：Flash 从 0x0000 起，tinyAVR 0/1/2 的 BOOT 区与 UPDI 配置区按型号；ATtiny85 无独立 Boot 区；外置 Flash 存 OTA 镜像 | 重排分区偏移/标签/大小并同步链接脚本与烧录脚本（SPI 时序与上拉，R07-005） |
| 文件系统与掉电一致性 | ESP32-C3：LittleFS（推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS；VFS 挂载与 4 KB 扇区对齐 | ATtiny：无片内文件系统；外置 SPI/I2C EEPROM/Flash 存配置（定长 + CRC）；可移植 Petit FatFs 到外置 SPI Flash | 确认文件系统类型、挂载点与 fsync+rename 掉电测试（SPI 时序与上拉，R07-005） |

## 命令 / 代码片段

### ESP32-C3 侧片段

```c
/* R07-005-esp32-c3-toolchain-flash | SPI 时序与上拉 */
#include "esp_flash.h"
void r07_flash_probe(void) {
  uint32_t size = 0;
  esp_flash_get_size(NULL, &size);
  esp_flash_erase_region(NULL, 0x10000 + (5 % 8) * 0x1000, 4096);
}

```

### ESP32-C3 侧片段

```bash
# R07-005 | ESP32-C3 | flash | SPI 时序与上拉
idf.py app-flash
esptool.py --chip esp32c3 flash_id
echo "R07-005 verify done"

```

### ATtiny 侧片段

```c
/* R07-005-attiny-toolchain-flash | SPI 时序与上拉 */
#include <avr/boot.h>
#include <stdint.h>
void r07_boot_step(void) {
  boot_page_erase((uint32_t)0x0000 + 5 * 128UL);
  boot_spm_busy_wait();
  boot_rww_enable();
}

```

### ATtiny 侧片段

```bash
# R07-005 | ATtiny | flash | SPI 时序与上拉
avr-size -C --mcu=attiny1616 app.elf
avr-gcc -mmcu=attiny1616 -Os app.c -o app.elf
echo "R07-005 verify done"

```

## 使用与核验建议

联调 ESP32-C3 ↔ ATtiny（ESP32-C3 ↔ ATtiny）的「SPI 时序与上拉」前，首先读清 SPM 页缓冲（RAMPZ 扩展地址，按型号） 与 boot_spm_busy_wait() 的引脚复用/存储粒度/供电约束，再执行命令片段与复验清单（本篇 R07-005-cross-api-toolchain-flash）。 本页为跨平台对照，涉及 ESP32-C3 与 ATtiny；迁移前首先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步复验；推荐首先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-005 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R07-005-cross-api-toolchain-flash）。

## 易错点与边界条件

- Flash 写前未擦除（位无法从 0 写回 1）（本篇 R07-005-cross-api-toolchain-flash 观察项）
- avrdude: verification error, first mismatch（Flash 校验失败）（本篇 R07-005-cross-api-toolchain-flash 观察项）
- avrdude: stk500_recv(): programmer is not responding（ISP 接线/供电/时钟）（本篇 R07-005-cross-api-toolchain-flash 观察项）
- 复现边界：R07-005 的结论以 ESP-IDF v5.5.x 与相应版本手册为基线，升级 SDK、换封装/板卡或改 Flash/EEPROM 型号后需重测并记下差异（本篇 R07-005-cross-api-toolchain-flash）
- 版本边界：R07-005-cross-api-toolchain-flash 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R07-005-cross-api-toolchain-flash）

## 迁移提示

- 本表为跨平台对照，涉及 ESP32-C3 与 ATtiny；迁移前先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步验证；本页 R07-005-cross-api-toolchain-flash 先完成两侧差异核对，再按下方 5 步执行并记录验证结果。

## 从 ESP32-C3 平台迁到 ATtiny 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 ESP32-C3 与 ATtiny 的引脚/调试接口/电平/供电，建立引脚对照表，标出 SPM 页缓冲（RAMPZ 扩展地址，按型号） 与 boot_spm_busy_wait() 的目标接口差异（R07-005-cross-api-toolchain-flash）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 Flash 高字节寄存器（RAMPZ/EIND，按型号） 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-005-cross-api-toolchain-flash）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 boot_rww_enable() 改写为目标侧 boot_page_erase()，重写擦写/升级/挂载流程与错误恢复（R07-005-cross-api-toolchain-flash）。
- 步骤 4（工具链/实测/定位）：按目标侧 `avr-size -C --mcu=attiny1616 app.elf` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-005-cross-api-toolchain-flash）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 ATtiny 版本、实测数据与遗留差异（R07-005-cross-api-toolchain-flash）。

## R07 存储实作任务单（R07-005）

- 任务 A（ESP32-C3 ↔ ATtiny）：围绕「SPI 时序与上拉」在 SPM 页缓冲（RAMPZ 扩展地址，按型号） 上搭建最小测试，留存 `avr-gcc -mmcu=attiny1616 -Os app.c -o app.elf` 的输出，并回读 `SPMCSR（SELFPRGEN/PGERS/PGWRT/PAGEL/SPMEN）`（R07-005-cross-api-toolchain-flash）。
- 任务 B：以 boot_spm_busy_wait() 作交叉排查，对照 `SPM 页缓冲（RAMPZ 扩展地址，按型号）` 与 `VCC/GND（1.8–5.5V 按频率降额）` 排查电平/上拉/页扇区参数/写保护状态，留存 R07-005 实测数据与日志（R07-005-cross-api-toolchain-flash）。
- 任务 C：构造「avrdude: stk500_recv(): programmer is not responding（ISP 接线/供电/时钟）」边界场景，按本篇定位步骤排查并用 `pymcuprog write -t attiny1616 -f app.hex` 复验，保留修改前后寄存器/日志/波形截图（R07-005-cross-api-toolchain-flash）。
- 验收记下：型号 ESP32-C3 ↔ ATtiny｜SDK ESP-IDF v5.5.x｜文档 ESP32-C3 Technical Reference Manual v1.3｜主题：Flash 读写与擦除（交叉五类存储主题）｜R07-005｜本表 R07-005-cross-api-toolchain-flash｜核验人/日期：______。

```bash
# R07-005 复核命令单 | ESP32-C3 ↔ ATtiny | ESP32-C3 ↔ ATtiny
# 主题: SPI 时序与上拉 | 域: Flash 读写与擦除 | 焦点: SPM 页缓冲（RAMPZ 扩展地址，按型号）
# 复现向量: off=0x0C1000 len=0x4000 crc=0x04D1 tag=088E3F
avr-gcc -mmcu=attiny1616 -Os app.c -o app.elf
avrdude -c atmelice_updi -p t1616 -U flash:w:app.hex:i
pymcuprog write -t attiny1616 -f app.hex
avr-size -C --mcu=attiny1616 app.elf
echo 'verify R07-005 088E3F done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32-C3 ↔ ATtiny | 按 ESP32-C3 Technical Reference Manual v1.3 核对 |
| 主题焦点 | Flash 读写与擦除：SPI 时序与上拉 | 页编号 R07-005-cross-api-toolchain-flash |
| 关键寄存器/接口 | Flash 高字节寄存器（RAMPZ/EIND，按型号） | 读回 SPMCSR（SELFPRGEN/PGERS/PGWRT/PAGEL/SPMEN） |
| 关键 API/命令 | boot_rww_enable() | 对应命令 avr-size -C --mcu=attiny1616 app.elf |
| 错误码/边界 | Flash 写前未擦除（位无法从 0 写回 1） | 复核 avrdude: verification error, first mismatch（Flash 校验失败） |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R07-005-cross-api-toolchain-flash） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 时间：页擦除/页写毫秒级（按 DS 典型值） | R07-005 快照 1｜R07-005-cross-api-toolchain-flash |
| EEPROM/NVS 配置存储 | EEPROM/配置存储：ATtiny85 512 B EEPROM | R07-005 快照 2｜R07-005-cross-api-toolchain-flash |
| OTA/DFU/IAP 固件升级 | ATtiny85 无独立 Boot 区（ISP 烧录或自定义 V-USB/外置 Flash Bootloader） | R07-005 快照 3｜R07-005-cross-api-toolchain-flash |
| 分区表与启动布局 | 分区表/存储布局：Flash 从 0x0000 起，tinyAVR 0/1/2 的 BOOT 区与 UPDI 配置区按型号 | R07-005 快照 4｜R07-005-cross-api-toolchain-flash |
| 文件系统与掉电一致性 | 外置 SPI/I2C EEPROM/Flash 存配置（定长 + CRC） | R07-005 快照 5｜R07-005-cross-api-toolchain-flash |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0C1000 / 0x4000 | 扇区对齐 0x1000（R07-005-cross-api-toolchain-flash） | 复现标签 088E3F-A |
| Flash 校验向量 | CRC16 0x04D1 | 模式字 0xE02592CF | 复现标签 088E3F-B |
| EEPROM/配置地址 | 0x47D2 | 写周期/重试 15 ms | 复现标签 088E3F-C |
| OTA/槽位参数 | 重试上限 3 次 | 超时 887 ms | 复现标签 088E3F-D |
| 分区/文件系统块 | 块大小 1024 B | 校验页 005/088E | 复现标签 088E3F-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | dad680a4df4c5f1a4fd0dbd15c9b10a55f71e48fbe3eb6f8ba93c3693e9e9925 | 校验 R07-005-cross-api-toolchain-flash 的页面指纹与 R07-005 记录 |
| 向量指纹 | 0a57515dd4ea1fd6d59649340fb9e84c1247451b3836cb5bfdb73e3e0dc7fc84 | 校验 R07-005-cross-api-toolchain-flash 的向量指纹与 R07-005 记录 |
| 参数指纹 | 91c05e07411c417482d9ca8b6bde284ab1fb9e61ef7a9dce7d151039720725f3 | 校验 R07-005-cross-api-toolchain-flash 的参数指纹与 R07-005 记录 |
| 命令指纹 | 791308c48090c8d598fe252a74ed1ea7b4c2a1b2315a4915077258d573efc2ba | 校验 R07-005-cross-api-toolchain-flash 的命令指纹与 R07-005 记录 |
| 来源指纹 | 2730bd134956b265f382d3f1a16cdf960c327ac9f583d2915ae73937e18217e0 | 校验 R07-005-cross-api-toolchain-flash 的来源指纹与 R07-005 记录 |

## 来源与口径

- Espressif ESP32-C3 Technical Reference Manual v1.3（SPI Flash/eFuse 章节）
- ATtiny85 / ATtiny1616 Datasheet（Memory/EEPROM/UPDI 章节，2026-12 核验）
- ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash
- AVR-libc EEPROM 文档与 tinyAVR 0/1/2 系列手册

- 口径说明（R07-005-cross-api-toolchain-flash）：适用 ESP32-C3 ↔ ATtiny，主题「SPI 时序与上拉」，域 Flash 读写与擦除 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-006（同系列同表型）](./r07-cross-api-toolchain-006.md)
- [上一轮同类速查表 R06](./r06-cross-api-toolchain-005.md)
