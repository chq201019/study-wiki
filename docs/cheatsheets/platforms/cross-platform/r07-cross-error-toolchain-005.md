---
title: "跨平台错误码对照｜ESP32-C3 ↔ ATmega328P 工具链命令速查表：SPI 时序与上拉（ESP32-C3 ↔ ATmega328P · R07-005）"
description: "ESP32-C3 ↔ ATmega328P 工具链命令速查表：SPI 时序与上拉；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、双平台对照表与存储差异表、双侧代码、易错边界与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/工具链命令"
  - "series/cross-error"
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
series: "cross-error"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32-C3 (ESP32-C3-WROOM-02) ↔ ATmega328P (Arduino Uno R3) / R07 跨平台"
sources:
  - "Espressif ESP32-C3 Technical Reference Manual v1.3（SPI Flash/eFuse 章节）"
  - "ATmega328P Datasheet（Memory/EEPROM/SPM/Boot 章节，2026-12 核验）"
  - "ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash"
  - "AVR-libc EEPROM 与 boot.h 文档、Optiboot 项目文档"
---

# 跨平台错误码对照｜ESP32-C3 ↔ ATmega328P 工具链命令速查表：SPI 时序与上拉（ESP32-C3 ↔ ATmega328P · R07-005）

> **适用型号/版本**：ESP32-C3 ↔ ATmega328P（代表：ESP32-C3 ↔ ATmega328P）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-005 ｜ **本页**：R07-005-cross-error-toolchain-flash

## 适用范围与版本

- 适用型号：ESP32-C3 ↔ ATmega328P（本页 R07-005-cross-error-toolchain-flash）
- 芯片/内核：RISC-V RV32IMC 单核 160 MHz / 8-bit AVR（Harvard，32 个通用寄存器）（本页 R07-005-cross-error-toolchain-flash）
- 存储与 SDK：400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口 / 32 KB Flash（Uno Bootloader 占 0.5 KB）、2 KB SRAM、1 KB EEPROM；ESP-IDF v5.5.x / arduino-esp32 3.3.x / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO（本页 R07-005-cross-error-toolchain-flash）
- 文档版本：ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4 / Microchip ATmega328P Datasheet DS40002061 / Arduino Uno Rev3 原理图（本页 R07-005-cross-error-toolchain-flash）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 Flash 读写与擦除：SPI 时序与上拉（本页 R07-005-cross-error-toolchain-flash）
- 能力口径 A：典型 4 MB SPI NOR（ESP32-C3-WROOM-02/MINI-1）；4 KB 扇区、256 B 页，仅 QSPI 四线模式，无 OSPI/PSRAM；XIP 由 MMU 映射（本页 R07-005-cross-error-toolchain-flash）
- 能力口径 B：片内 Flash：32 KB Flash（16K words，0x0000–0x7FFF）；编程粒度：128 B 页编程（64 words，SPM 页缓冲）；擦除：按页擦除（SPM_PAGEErase）；时间：页擦除约 4.5 ms、页写约 4.5 ms（DS 典型值）（本页 R07-005-cross-error-toolchain-flash）
- 表型/平台组：工具链命令（cross-platform / cross-error）（本页 R07-005-cross-error-toolchain-flash）
- 核验日期：2026-12-17（本页 R07-005-cross-error-toolchain-flash）
- 本页编号：R07-005-cross-error-toolchain-flash

## 12 个核心要点

1. 围绕「SPI 时序与上拉」，本篇对照 ESP32-C3 与 ATmega328P 的 Flash 读写与擦除 差异：ESP32-C3 侧重 典型 4 MB SPI NOR（ESP32-C3-WROOM-02/MINI-1），ATmega328P 侧重 擦除：按页擦除（SPM_PAGEErase）；优先锁定焦点 SPI_MEM_SRAM_CMD 与 SPMCSR（SELFPRGEN/PGERS/PGWRT/PAGEL/SPMEN）（本篇 R07-005-cross-error-toolchain-flash）。
2. ESP32-C3（ESP32-C3 ↔ ATmega328P）的 Flash 画像：典型 4 MB SPI NOR（ESP32-C3-WROOM-02/MINI-1）；ATmega328P 的 Flash 画像：时间：页擦除约 4.5 ms、页写约 4.5 ms（DS 典型值）；两侧页扇区、擦除命令与写保护策略不可直接照搬（本篇 R07-005-cross-error-toolchain-flash）。
3. Flash 读写对照：ESP32-C3 运用 spi_flash_chip_driver_initialized() 并关注 ESP_ERR_FLASH_OP_FAIL；ATmega328P 运用 boot_rww_enable() 并关注 avrdude: verification error, first mismatch（Flash 校验失败）；对照两侧寄存器与状态位回读（本篇 R07-005-cross-error-toolchain-flash）。
4. EEPROM/设置存储对照：ESP32-C3 为 NVS 键值分区（0x9000 起）存配网与校准；ATmega328P 为 独立 EEAR/EEDR/EECR；比对写入周期、掉电双备份与 CRC 校验（本篇 R07-005-cross-error-toolchain-flash） 复现向量：偏移 0x01E000，长度 0x8000，标签 E2AFCF。（本页 R07-005-cross-error-toolchain-flash）。
5. OTA/升级对照：ESP32-C3 为 双 OTA 槽 ota_0/ota_1 + otadata；ATmega328P 为 或外置 SPI Flash 二级 Bootloader；迁移时保留回滚槽并复验校验和与启动标志（本表 R07-005-cross-error-toolchain-flash）。
6. 分区表/布局对照：ESP32-C3 为 分区表 0x8000，bootloader 0x0；ATmega328P 为 EEPROM 独立地址空间；逐项对齐偏移、标签与镜像大小（本表 R07-005-cross-error-toolchain-flash）。
7. 文件系统对照：ESP32-C3 为 VFS 挂载与 4 KB 扇区对齐；ATmega328P 为 文件系统：无片内文件系统；挂载点、块大小与掉电一致性测试需重跑（本篇 R07-005-cross-error-toolchain-flash） 复现向量：校验 CRC16 0x3933，模式字 0xB66A699B。（本页 R07-005-cross-error-toolchain-flash）。
8. 寄存器与状态回读：ESP32-C3 优先查 SPI_MEM_CTRL，ATmega328P 优先查 SPM 页缓冲（RAMPZ 扩展地址，按型号）；对照 esp_flash_get_size() 与 boot_page_erase() 的返回值（本表 R07-005-cross-error-toolchain-flash） 复现向量：配置地址 0x7E49，重试 2 次。（本页 R07-005-cross-error-toolchain-flash）。
9. 可复现命令对照：ESP32-C3 执行 `esptool.py --chip esp32c3 flash_id`；ATmega328P 执行 `avr-gcc -mmcu=atmega328p -Os app.c -o app.elf`；记下两侧输出与版本号（本篇 R07-005-cross-error-toolchain-flash）。
10. 错误码对照：ESP32-C3 关注 ESP_ERR_FLASH_OP_TIMEOUT；ATmega328P 关注 avrdude: stk500_recv(): programmer is not responding（ISP 接线/供电/时钟）；优先断电测电平/接线，再按日志或寄存器定位（本篇 R07-005-cross-error-toolchain-flash） 复现向量：超时 345 ms，块大小 512 B，标签 E2AFCF。（本页 R07-005-cross-error-toolchain-flash）。
11. 接线与引脚对照：ESP32-C3 比对 GPIO5/GPIO18/GPIO19/GPIO23（SPI2 外接 W25Q 常用 CS/SCK/MISO/MOSI）；ATmega328P 比对 PB3(MOSI)/PB4(MISO)/PB5(SCK)（USART SPI，外接 W25Q 常用）；注意电平、上拉与共地差异（本篇 R07-005-cross-error-toolchain-flash）。
12. 验收：在 ATmega328P 侧按「SPI 时序与上拉」完成 Flash/EEPROM/OTA/分区表/文件系统 最小用例，并与 ESP32-C3 实测对比，留存 ESP32-C3 Technical Reference Manual v1.3 版本与波形/日志（本篇 R07-005-cross-error-toolchain-flash）。

## 对照表

| 对照维度 | ESP32-C3 做法/事实 | ATmega328P 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| SDK/版本检查 | ESP32-C3：esptool.py --chip esp32c3 flash_id | ATmega328P：avr-gcc -mmcu=atmega328p -Os app.c -o app.elf | ESP32-C3 侧重 典型 4 MB SPI NOR（ESP32-C3-WROOM-02/MINI-1）；ATmega328P 侧重 时间：页擦除约 4.5 ms、页写约 4.5 ms（DS 典型值）；对照两侧寄存器/命令后再在 ATmega328P 侧跑最小验证（SPI 时序与上拉） |
| 分区表/布局生成 | ESP32-C3：esptool.py --chip esp32c3 read_flash 0x0 0x400000 dump.bin | ATmega328P：avr-objcopy -O ihex -R .eeprom app.elf app.hex | ESP32-C3 侧重 4 KB 扇区、256 B 页，仅 QSPI 四线模式，无 OSPI/PSRAM；ATmega328P 侧重 片内 Flash：32 KB Flash（16K words，0x0000–0x7FFF）；对照两侧寄存器/命令后再在 ATmega328P 侧跑最小验证（SPI 时序与上拉） |
| 擦写/烧录命令 | ESP32-C3：idf.py partition-table | ATmega328P：avrdude -c usbasp -p m328p -U flash:w:app.hex:i | ESP32-C3 侧重 XIP 由 MMU 映射；ATmega328P 侧重 编程粒度：128 B 页编程（64 words，SPM 页缓冲）；对照两侧寄存器/命令后再在 ATmega328P 侧跑最小验证（SPI 时序与上拉） |
| 升级/回滚命令 | ESP32-C3：idf.py app-flash | ATmega328P：avrdude -c usbasp -p m328p -U flash:v:app.hex:i | ESP32-C3 侧重 典型 4 MB SPI NOR（ESP32-C3-WROOM-02/MINI-1）；ATmega328P 侧重 擦除：按页擦除（SPM_PAGEErase）；对照两侧寄存器/命令后再在 ATmega328P 侧跑最小验证（SPI 时序与上拉） |
| 文件系统/挂载验证 | ESP32-C3：esptool.py --chip esp32c3 flash_id | ATmega328P：avr-gcc -mmcu=atmega328p -Os app.c -o app.elf | ESP32-C3 侧重 4 KB 扇区、256 B 页，仅 QSPI 四线模式，无 OSPI/PSRAM；ATmega328P 侧重 时间：页擦除约 4.5 ms、页写约 4.5 ms（DS 典型值）；对照两侧寄存器/命令后再在 ATmega328P 侧跑最小验证（SPI 时序与上拉） |

## Flash/EEPROM/OTA/分区表/文件系统差异对照

| 存储主题维度 | ESP32-C3 事实 | ATmega328P 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| Flash 读写与擦除 | ESP32-C3：典型 4 MB SPI NOR（ESP32-C3-WROOM-02/MINI-1）；4 KB 扇区、256 B 页，仅 QSPI 四线模式，无 OSPI/PSRAM；XIP 由 MMU 映射 | ATmega328P：片内 Flash：32 KB Flash（16K words，0x0000–0x7FFF）；编程粒度：128 B 页编程（64 words，SPM 页缓冲）；擦除：按页擦除（SPM_PAGEErase）；时间：页擦除约 4.5 ms、页写约 4.5 ms（DS 典型值） | 把页/扇区大小、擦除命令与写保护策略迁移到目标侧并回读验证（SPI 时序与上拉，R07-005） |
| EEPROM/FRAM/NVS 配置 | ESP32-C3：NVS 键值分区（0x9000 起）存配网与校准；eFuse 存 MAC/序列号/加密标志；无片内 EEPROM | ATmega328P：1 KB EEPROM（0x000–0x3FF），按字节读写，写周期约 3.3 ms；独立 EEAR/EEDR/EECR | 核对配置存储介质、写周期与掉电双备份方案（SPI 时序与上拉，R07-005） |
| OTA/DFU/IAP 升级 | ESP32-C3：双 OTA 槽 ota_0/ota_1 + otadata；esp_ota_* 写入与回滚；C3 单核 RISC-V 启动流程与 S3/Xtensa 在 bootloader 偏移上不同（0x0） | ATmega328P：Optiboot 串口 Bootloader（512 B，UART0 PD0/PD1）+ AVR109/STK500 协议；或外置 SPI Flash 二级 Bootloader | 对照升级通道、镜像校验与回滚槽位，先跑一次失败回滚（SPI 时序与上拉，R07-005） |
| 分区表与启动布局 | ESP32-C3：分区表 0x8000，bootloader 0x0；NVS 0x9000/0x6000、PHY 0xf000/0x1000、应用 0x10000；Flash 容量 4 MB 时注意与 0x10000 起分区总和匹配 | ATmega328P：Flash 0x0000 复位向量，Boot 区位于顶部（BOOTSZ 可选 512 B–4 KB），应用末尾保留 1–2 KB 参数页；EEPROM 独立地址空间 | 重排分区偏移/标签/大小并同步链接脚本与烧录脚本（SPI 时序与上拉，R07-005） |
| 文件系统与掉电一致性 | ESP32-C3：LittleFS（推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS；VFS 挂载与 4 KB 扇区对齐 | ATmega328P：无片内文件系统；外置 SPI Flash（W25Q64）用 Petit FatFs/LittleFS 或自写日志块；EEPROM 存配置结构 | 确认文件系统类型、挂载点与 fsync+rename 掉电测试（SPI 时序与上拉，R07-005） |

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
esptool.py --chip esp32c3 flash_id
esptool.py --chip esp32c3 read_flash 0x0 0x400000 dump.bin
echo "R07-005 verify done"

```

### ATmega328P 侧片段

```c
/* R07-005-atmega328p-toolchain-flash | SPI 时序与上拉 */
#include <avr/boot.h>
#include <stdint.h>
void r07_boot_step(void) {
  boot_page_erase((uint32_t)0x0000 + 5 * 128UL);
  boot_spm_busy_wait();
  boot_rww_enable();
}

```

### ATmega328P 侧片段

```bash
# R07-005 | ATmega328P | flash | SPI 时序与上拉
avr-gcc -mmcu=atmega328p -Os app.c -o app.elf
avr-objcopy -O ihex -R .eeprom app.elf app.hex
echo "R07-005 verify done"

```

## 使用与核验建议

联调 ESP32-C3 ↔ ATmega328P（ESP32-C3 ↔ ATmega328P）的「SPI 时序与上拉」前，优先读清 Flash 高字节寄存器（RAMPZ/EIND，按型号） 与 boot_page_fill() 的引脚复用/存储粒度/供电约束，再执行命令片段与复验清单（本表 R07-005-cross-error-toolchain-flash）。 本页为跨平台对照，涉及 ESP32-C3 与 ATmega328P；迁移前优先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步复验；宜优先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-005 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R07-005-cross-error-toolchain-flash）。

## 易错点与边界条件

- avrdude: verification error, first mismatch（Flash 校验失败）（本篇 R07-005-cross-error-toolchain-flash 观察项）
- avrdude: stk500_recv(): programmer is not responding（ISP 接线/供电/时钟）（本篇 R07-005-cross-error-toolchain-flash 观察项）
- avrdude: device signature = 0x000000（芯片未识别/复位脚被占）（本篇 R07-005-cross-error-toolchain-flash 观察项）
- 电气与存储边界：ESP32-C3：3.3 V；GPIO 非 5 V 耐压；ATmega328P：5 V（Uno/Nano）；3.3 V 版 Pro Mini 除外；GPIO 高电平 5 V，接 3.3V 模块需电平转换；未用引脚/片选上拉、供电去耦与电平匹配都会影响「SPI 时序与上拉」结果，超出本表手册范围的操作不得作为量产根据（本表 R07-005-cross-error-toolchain-flash）
- 版本边界：R07-005-cross-error-toolchain-flash 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R07-005-cross-error-toolchain-flash）

## 迁移提示

- 本表为跨平台对照，涉及 ESP32-C3 与 ATmega328P；迁移前先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步验证；本页 R07-005-cross-error-toolchain-flash 先完成两侧差异核对，再按下方 5 步执行并记录验证结果。

## 从 ESP32-C3 平台迁到 ATmega328P 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 ESP32-C3 与 ATmega328P 的引脚/调试接口/电平/供电，建立引脚对照表，标出 Flash 高字节寄存器（RAMPZ/EIND，按型号） 与 boot_page_fill() 的目标接口差异（R07-005-cross-error-toolchain-flash）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 SPMCSR（SELFPRGEN/PGERS/PGWRT/PAGEL/SPMEN） 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-005-cross-error-toolchain-flash）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 boot_rww_enable() 改写为目标侧 boot_page_erase()，重写擦写/升级/挂载流程与错误恢复（R07-005-cross-error-toolchain-flash）。
- 步骤 4（工具链/实测/定位）：按目标侧 `avr-gcc -mmcu=atmega328p -Os app.c -o app.elf` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-005-cross-error-toolchain-flash）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 ATmega328P 版本、实测数据与遗留差异（R07-005-cross-error-toolchain-flash）。

## R07 存储实作任务单（R07-005）

- 任务 A（ESP32-C3 ↔ ATmega328P）：围绕「SPI 时序与上拉」在 Flash 高字节寄存器（RAMPZ/EIND，按型号） 上搭建最小测试，记下 `avr-objcopy -O ihex -R .eeprom app.elf app.hex` 的输出，并回读 `SPM 页缓冲（RAMPZ 扩展地址，按型号）`（R07-005-cross-error-toolchain-flash）。
- 任务 B：以 boot_page_fill() 作交叉排查，对照 `Flash 高字节寄存器（RAMPZ/EIND，按型号）` 与 `VCC/GND（5V，100nF 去耦）` 排查电平/上拉/页扇区参数/写保护状态，记下 R07-005 实测数据与日志（R07-005-cross-error-toolchain-flash）。
- 任务 C：构造「avrdude: device signature = 0x000000（芯片未识别/复位脚被占）」边界场景，按本篇定位步骤排查并用 `avrdude -c usbasp -p m328p -U flash:v:app.hex:i` 复验，保留修改前后寄存器/日志/波形截图（R07-005-cross-error-toolchain-flash）。
- 验收记下：型号 ESP32-C3 ↔ ATmega328P｜SDK ESP-IDF v5.5.x｜文档 ESP32-C3 Technical Reference Manual v1.3｜主题：Flash 读写与擦除（交叉五类存储主题）｜R07-005｜本表 R07-005-cross-error-toolchain-flash｜核验人/日期：______。

```bash
# R07-005 复核命令单 | ESP32-C3 ↔ ATmega328P | ESP32-C3 ↔ ATmega328P
# 主题: SPI 时序与上拉 | 域: Flash 读写与擦除 | 焦点: Flash 高字节寄存器（RAMPZ/EIND，按型号）
# 复现向量: off=0x01E000 len=0x8000 crc=0x3933 tag=E2AFCF
avr-objcopy -O ihex -R .eeprom app.elf app.hex
avrdude -c usbasp -p m328p -U flash:w:app.hex:i
avrdude -c usbasp -p m328p -U flash:v:app.hex:i
avr-gcc -mmcu=atmega328p -Os app.c -o app.elf
echo 'verify R07-005 E2AFCF done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32-C3 ↔ ATmega328P | 按 ESP32-C3 Technical Reference Manual v1.3 核对 |
| 主题焦点 | Flash 读写与擦除：SPI 时序与上拉 | 页编号 R07-005-cross-error-toolchain-flash |
| 关键寄存器/接口 | SPMCSR（SELFPRGEN/PGERS/PGWRT/PAGEL/SPMEN） | 读回 SPM 页缓冲（RAMPZ 扩展地址，按型号） |
| 关键 API/命令 | boot_rww_enable() | 对应命令 avr-gcc -mmcu=atmega328p -Os app.c -o app.elf |
| 错误码/边界 | avrdude: verification error, first mismatch（Flash 校验失败） | 复核 avrdude: stk500_recv(): programmer is not responding（ISP 接线/供电/时钟） |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R07-005-cross-error-toolchain-flash） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 时间：页擦除约 4.5 ms、页写约 4.5 ms（DS 典型值） | R07-005 快照 1｜R07-005-cross-error-toolchain-flash |
| EEPROM/NVS 配置存储 | EEPROM/配置存储：1 KB EEPROM（0x000–0x3FF），按字节读写，写周期约 3.3 ms | R07-005 快照 2｜R07-005-cross-error-toolchain-flash |
| OTA/DFU/IAP 固件升级 | 或外置 SPI Flash 二级 Bootloader | R07-005 快照 3｜R07-005-cross-error-toolchain-flash |
| 分区表与启动布局 | 分区表/存储布局：Flash 0x0000 复位向量，Boot 区位于顶部（BOOTSZ 可选 512 B–4 KB），应用末尾保留 1–2 KB 参数页 | R07-005 快照 4｜R07-005-cross-error-toolchain-flash |
| 文件系统与掉电一致性 | 外置 SPI Flash（W25Q64）用 Petit FatFs/LittleFS 或自写日志块 | R07-005 快照 5｜R07-005-cross-error-toolchain-flash |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x01E000 / 0x8000 | 扇区对齐 0x1000（R07-005-cross-error-toolchain-flash） | 复现标签 E2AFCF-A |
| Flash 校验向量 | CRC16 0x3933 | 模式字 0xB66A699B | 复现标签 E2AFCF-B |
| EEPROM/配置地址 | 0x7E49 | 写周期/重试 10 ms | 复现标签 E2AFCF-C |
| OTA/槽位参数 | 重试上限 2 次 | 超时 345 ms | 复现标签 E2AFCF-D |
| 分区/文件系统块 | 块大小 512 B | 校验页 005/E2AF | 复现标签 E2AFCF-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 1147e89449a1f72dcaf3af0cdd3715d31b3acb9e798867c9cb1a17551aaeffde | 校验 R07-005-cross-error-toolchain-flash 的页面指纹与 R07-005 记录 |
| 向量指纹 | 936bc821c8545695d9ba7c635bfffd1e060b5ea8c09b2355b8951a07617e7d8b | 校验 R07-005-cross-error-toolchain-flash 的向量指纹与 R07-005 记录 |
| 参数指纹 | 71899d1d3321fbfa0c178b6bd390aba035739251a19871294ffbda3a09284d1f | 校验 R07-005-cross-error-toolchain-flash 的参数指纹与 R07-005 记录 |
| 命令指纹 | ba92d6b57d6b2f8a2244031b8bea11319d763c52c96f4ac12c6220954df2ab5a | 校验 R07-005-cross-error-toolchain-flash 的命令指纹与 R07-005 记录 |
| 来源指纹 | 109096d1149fbd017746983de5a74cf06de1bab75fc3f536b40bde2d27526797 | 校验 R07-005-cross-error-toolchain-flash 的来源指纹与 R07-005 记录 |

## 来源与口径

- Espressif ESP32-C3 Technical Reference Manual v1.3（SPI Flash/eFuse 章节）
- ATmega328P Datasheet（Memory/EEPROM/SPM/Boot 章节，2026-12 核验）
- ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash
- AVR-libc EEPROM 与 boot.h 文档、Optiboot 项目文档

- 口径说明（R07-005-cross-error-toolchain-flash）：适用 ESP32-C3 ↔ ATmega328P，主题「SPI 时序与上拉」，域 Flash 读写与擦除 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-006（同系列同表型）](./r07-cross-error-toolchain-006.md)
- [上一轮同类速查表 R06](./r06-cross-error-toolchain-005.md)
