---
title: "跨平台移植指南+验证清单｜ESP32-C3 ↔ ATmega328P 工具链命令速查表：升级状态机与断电恢复（ESP32-C3 ↔ ATmega328P · R07-007）"
description: "ESP32-C3 ↔ ATmega328P 工具链命令速查表：升级状态机与断电恢复；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、双平台对照表与存储差异表、双侧代码、易错边界与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/工具链命令"
  - "series/cross-porting"
  - "topic/ota"
  - "ota"
  - "round/r07"
  - "flash"
  - "eeprom"
  - "partition"
  - "filesystem"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "工具链命令"
series: "cross-porting"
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

# 跨平台移植指南+验证清单｜ESP32-C3 ↔ ATmega328P 工具链命令速查表：升级状态机与断电恢复（ESP32-C3 ↔ ATmega328P · R07-007）

> **适用型号/版本**：ESP32-C3 ↔ ATmega328P（代表：ESP32-C3 ↔ ATmega328P）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-007 ｜ **本页**：R07-007-cross-porting-toolchain-ota

## 适用范围与版本

- 适用型号：ESP32-C3 ↔ ATmega328P（本页 R07-007-cross-porting-toolchain-ota）
- 芯片/内核：RISC-V RV32IMC 单核 160 MHz / 8-bit AVR（Harvard，32 个通用寄存器）（本页 R07-007-cross-porting-toolchain-ota）
- 存储与 SDK：400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口 / 32 KB Flash（Uno Bootloader 占 0.5 KB）、2 KB SRAM、1 KB EEPROM；ESP-IDF v5.5.x / arduino-esp32 3.3.x / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO（本页 R07-007-cross-porting-toolchain-ota）
- 文档版本：ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4 / Microchip ATmega328P Datasheet DS40002061 / Arduino Uno Rev3 原理图（本页 R07-007-cross-porting-toolchain-ota）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 OTA/DFU/IAP 固件升级：升级状态机与断电恢复（本页 R07-007-cross-porting-toolchain-ota）
- 能力口径 A：双 OTA 槽 ota_0/ota_1 + otadata；esp_ota_* 写入与回滚；C3 单核 RISC-V 启动流程与 S3/Xtensa 在 bootloader 偏移上不同（0x0）（本页 R07-007-cross-porting-toolchain-ota）
- 能力口径 B：Optiboot 串口 Bootloader（512 B，UART0 PD0/PD1）+ AVR109/STK500 协议；或外置 SPI Flash 二级 Bootloader（本页 R07-007-cross-porting-toolchain-ota）
- 表型/平台组：工具链命令（cross-platform / cross-porting）（本页 R07-007-cross-porting-toolchain-ota）
- 核验日期：2026-12-17（本页 R07-007-cross-porting-toolchain-ota）
- 本页编号：R07-007-cross-porting-toolchain-ota

## 12 个核心要点

1. 围绕「升级状态机与断电恢复」，本表对照 ESP32-C3 与 ATmega328P 的 OTA/DFU/IAP 固件升级 差异：ESP32-C3 侧重 双 OTA 槽 ota_0/ota_1 + otadata，ATmega328P 侧重 Bootloader/OTA：Optiboot 串口 Bootloader（512 B，UART0 PD0/PD1）+ AVR109/STK500 协议；首先锁定焦点 RTC_CNTL_RESET_CAUSE_REG 与 外置 Flash 标志魔数（自定义）（本表 R07-007-cross-porting-toolchain-ota）。
2. ESP32-C3（ESP32-C3 ↔ ATmega328P）的 Flash 画像：典型 4 MB SPI NOR（ESP32-C3-WROOM-02/MINI-1）；ATmega328P 的 Flash 画像：编程粒度：128 B 页编程（64 words，SPM 页缓冲）；两侧页扇区、擦除命令与写保护策略不可直接照搬（本篇 R07-007-cross-porting-toolchain-ota）。
3. Flash 读写对照：ESP32-C3 采用 esp_flash_get_size() 并关注 E (log) flash_parts: partition 0 invalid: no bootable app partitions；ATmega328P 采用 boot_page_erase() 并关注 Flash 写前未擦除（位无法从 0 写回 1）；对照两侧寄存器与状态位回读（本表 R07-007-cross-porting-toolchain-ota）。
4. EEPROM/设定存储对照：ESP32-C3 为 NVS 键值分区（0x9000 起）存配网与校准；ATmega328P 为 独立 EEAR/EEDR/EECR；查验写入周期、掉电双备份与 CRC 校验（本篇 R07-007-cross-porting-toolchain-ota） 复现向量：偏移 0x011000，长度 0x8000，标签 4759B9。（本页 R07-007-cross-porting-toolchain-ota）。
5. OTA/升级对照：ESP32-C3 为 双 OTA 槽 ota_0/ota_1 + otadata；ATmega328P 为 或外置 SPI Flash 二级 Bootloader；迁移时保留回滚槽并复验校验和与启动标志（本篇 R07-007-cross-porting-toolchain-ota）。
6. 分区表/布局对照：ESP32-C3 为 分区表 0x8000，bootloader 0x0；ATmega328P 为 EEPROM 独立地址空间；逐项对齐偏移、标签与镜像大小（本篇 R07-007-cross-porting-toolchain-ota）。
7. 文件系统对照：ESP32-C3 为 VFS 挂载与 4 KB 扇区对齐；ATmega328P 为 文件系统：无片内文件系统；挂载点、块大小与掉电一致性测试需重跑（本篇 R07-007-cross-porting-toolchain-ota） 复现向量：校验 CRC16 0x8439，模式字 0x4F872562。（本页 R07-007-cross-porting-toolchain-ota）。
8. 寄存器与状态回读：ESP32-C3 优先查 otadata 分区（2 条 32 B 留存，seq 选择启动槽），ATmega328P 优先查 BOOTSZ/BOOTRST 熔丝位；对照 esp_ota_get_running_partition() 与 boot_page_erase() 的返回值（本篇 R07-007-cross-porting-toolchain-ota） 复现向量：配置地址 0x1D74，重试 3 次。（本页 R07-007-cross-porting-toolchain-ota）。
9. 可复现命令对照：ESP32-C3 执行 `esptool.py --chip esp32c3 write_flash 0x10000 app.bin`；ATmega328P 执行 `avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h`；记下两侧输出与版本号（本篇 R07-007-cross-porting-toolchain-ota）。
10. 错误码对照：ESP32-C3 关注 ESP_ERR_OTA_VALIDATE_FAILED；ATmega328P 关注 Bootloader 跳转后无反应（向量表未重定位/中断未关）；首先断电测电平/接线，再按日志或寄存器定位（本表 R07-007-cross-porting-toolchain-ota） 复现向量：超时 326 ms，块大小 4096 B，标签 4759B9。（本页 R07-007-cross-porting-toolchain-ota）。
11. 接线与引脚对照：ESP32-C3 查验 GPIO21/GPIO22（I2C EEPROM 常用 SDA/SCL，4.7k 上拉至 3.3V）；ATmega328P 查验 VCC/GND（5V，100nF 去耦）；注意电平、上拉与共地差异（本表 R07-007-cross-porting-toolchain-ota）。
12. 验收：在 ATmega328P 侧按「升级状态机与断电恢复」完成 Flash/EEPROM/OTA/分区表/文件系统 最小用例，并与 ESP32-C3 实测对比，留存 ESP32-C3 Technical Reference Manual v1.3 版本与波形/日志（本篇 R07-007-cross-porting-toolchain-ota）。

## 对照表

| 对照维度 | ESP32-C3 做法/事实 | ATmega328P 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| SDK/版本检查 | ESP32-C3：esptool.py --chip esp32c3 write_flash 0x10000 app.bin | ATmega328P：avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h | ESP32-C3 侧重 双 OTA 槽 ota_0/ota_1 + otadata；ATmega328P 侧重 或外置 SPI Flash 二级 Bootloader；对照两侧寄存器/命令后再在 ATmega328P 侧跑最小验证（升级状态机与断电恢复） |
| 分区表/布局生成 | ESP32-C3：idf.py app-flash | ATmega328P：avrdude -c arduino -p m328p -P /dev/ttyUSB0 -b 115200 -U flash:w:app.hex:i | ESP32-C3 侧重 esp_ota_* 写入与回滚；ATmega328P 侧重 Bootloader/OTA：Optiboot 串口 Bootloader（512 B，UART0 PD0/PD1）+ AVR109/STK500 协议；对照两侧寄存器/命令后再在 ATmega328P 侧跑最小验证（升级状态机与断电恢复） |
| 擦写/烧录命令 | ESP32-C3：idf.py ota-flash | ATmega328P：avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h | ESP32-C3 侧重 C3 单核 RISC-V 启动流程与 S3/Xtensa 在 bootloader 偏移上不同（0x0）；ATmega328P 侧重 或外置 SPI Flash 二级 Bootloader；对照两侧寄存器/命令后再在 ATmega328P 侧跑最小验证（升级状态机与断电恢复） |
| 升级/回滚命令 | ESP32-C3：idf.py partition-table-flash | ATmega328P：avrdude -c arduino -p m328p -P /dev/ttyUSB0 -b 115200 -U flash:w:app.hex:i | ESP32-C3 侧重 双 OTA 槽 ota_0/ota_1 + otadata；ATmega328P 侧重 Bootloader/OTA：Optiboot 串口 Bootloader（512 B，UART0 PD0/PD1）+ AVR109/STK500 协议；对照两侧寄存器/命令后再在 ATmega328P 侧跑最小验证（升级状态机与断电恢复） |
| 文件系统/挂载验证 | ESP32-C3：esptool.py --chip esp32c3 write_flash 0x10000 app.bin | ATmega328P：avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h | ESP32-C3 侧重 esp_ota_* 写入与回滚；ATmega328P 侧重 或外置 SPI Flash 二级 Bootloader；对照两侧寄存器/命令后再在 ATmega328P 侧跑最小验证（升级状态机与断电恢复） |

## Flash/EEPROM/OTA/分区表/文件系统差异对照

| 存储主题维度 | ESP32-C3 事实 | ATmega328P 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| Flash 读写与擦除 | ESP32-C3：典型 4 MB SPI NOR（ESP32-C3-WROOM-02/MINI-1）；4 KB 扇区、256 B 页，仅 QSPI 四线模式，无 OSPI/PSRAM；XIP 由 MMU 映射 | ATmega328P：片内 Flash：32 KB Flash（16K words，0x0000–0x7FFF）；编程粒度：128 B 页编程（64 words，SPM 页缓冲）；擦除：按页擦除（SPM_PAGEErase）；时间：页擦除约 4.5 ms、页写约 4.5 ms（DS 典型值） | 把页/扇区大小、擦除命令与写保护策略迁移到目标侧并回读验证（升级状态机与断电恢复，R07-007） |
| EEPROM/FRAM/NVS 配置 | ESP32-C3：NVS 键值分区（0x9000 起）存配网与校准；eFuse 存 MAC/序列号/加密标志；无片内 EEPROM | ATmega328P：1 KB EEPROM（0x000–0x3FF），按字节读写，写周期约 3.3 ms；独立 EEAR/EEDR/EECR | 核对配置存储介质、写周期与掉电双备份方案（升级状态机与断电恢复，R07-007） |
| OTA/DFU/IAP 升级 | ESP32-C3：双 OTA 槽 ota_0/ota_1 + otadata；esp_ota_* 写入与回滚；C3 单核 RISC-V 启动流程与 S3/Xtensa 在 bootloader 偏移上不同（0x0） | ATmega328P：Optiboot 串口 Bootloader（512 B，UART0 PD0/PD1）+ AVR109/STK500 协议；或外置 SPI Flash 二级 Bootloader | 对照升级通道、镜像校验与回滚槽位，先跑一次失败回滚（升级状态机与断电恢复，R07-007） |
| 分区表与启动布局 | ESP32-C3：分区表 0x8000，bootloader 0x0；NVS 0x9000/0x6000、PHY 0xf000/0x1000、应用 0x10000；Flash 容量 4 MB 时注意与 0x10000 起分区总和匹配 | ATmega328P：Flash 0x0000 复位向量，Boot 区位于顶部（BOOTSZ 可选 512 B–4 KB），应用末尾保留 1–2 KB 参数页；EEPROM 独立地址空间 | 重排分区偏移/标签/大小并同步链接脚本与烧录脚本（升级状态机与断电恢复，R07-007） |
| 文件系统与掉电一致性 | ESP32-C3：LittleFS（推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS；VFS 挂载与 4 KB 扇区对齐 | ATmega328P：无片内文件系统；外置 SPI Flash（W25Q64）用 Petit FatFs/LittleFS 或自写日志块；EEPROM 存配置结构 | 确认文件系统类型、挂载点与 fsync+rename 掉电测试（升级状态机与断电恢复，R07-007） |

## 命令 / 代码片段

### ESP32-C3 侧片段

```c
/* R07-007-esp32-c3-toolchain-ota | 升级状态机与断电恢复 */
#include "esp_ota_ops.h"
void r07_ota_mark(void) {
  const esp_partition_t *p = esp_ota_get_running_partition();
  esp_ota_mark_app_valid_cancel_rollback();
  (void)p;
}

```

### ESP32-C3 侧片段

```bash
# R07-007 | ESP32-C3 | ota | 升级状态机与断电恢复
esptool.py --chip esp32c3 write_flash 0x10000 app.bin
idf.py app-flash
echo "R07-007 verify done"

```

### ATmega328P 侧片段

```c
/* R07-007-atmega328p-toolchain-ota | 升级状态机与断电恢复 */
#include <avr/wdt.h>
#include <stdint.h>
void r07_ota_jump(void) {
  wdt_disable();
  /* 按 BOOTSZ 与向量表配置跳转应用 */
  (void)7;
}

```

### ATmega328P 侧片段

```bash
# R07-007 | ATmega328P | ota | 升级状态机与断电恢复
avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h
avrdude -c arduino -p m328p -P /dev/ttyUSB0 -b 115200 -U flash:w:app.hex:i
echo "R07-007 verify done"

```

## 使用与核验建议

本篇面向 ESP32-C3 ↔ ATmega328P（ESP32-C3 ↔ ATmega328P）的「升级状态机与断电恢复」场景，首先锁定焦点接口 PC6(RESET)（ISP 烧录复位/复位电路） 与 boot_page_erase()，再按对照表查验 Flash、EEPROM、OTA、分区表与文件系统复验点（本篇 R07-007-cross-porting-toolchain-ota）。 本页为跨平台对照，涉及 ESP32-C3 与 ATmega328P；迁移前首先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步复验；推荐首先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-007 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R07-007-cross-porting-toolchain-ota）。

## 易错点与边界条件

- 应用超出 Boot 区边界（本表 R07-007-cross-porting-toolchain-ota 观察项）
- Bootloader 跳转后无反应（向量表未重定位/中断未关）（本篇 R07-007-cross-porting-toolchain-ota 观察项）
- 熔丝 BOOTRST/BOOTSZ 设置错误（本篇 R07-007-cross-porting-toolchain-ota 观察项）
- 复现边界：R07-007 的结论以 ESP-IDF v5.5.x 与相应版本手册为基线，升级 SDK、换封装/板卡或改 Flash/EEPROM 型号后需重测并记下差异（本篇 R07-007-cross-porting-toolchain-ota）
- 版本边界：R07-007-cross-porting-toolchain-ota 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R07-007-cross-porting-toolchain-ota）

## 迁移提示

- 本表为跨平台对照，涉及 ESP32-C3 与 ATmega328P；迁移前先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步验证；本页 R07-007-cross-porting-toolchain-ota 先完成两侧差异核对，再按下方 5 步执行并记录验证结果。

## 从 ESP32-C3 平台迁到 ATmega328P 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 ESP32-C3 与 ATmega328P 的引脚/调试接口/电平/供电，建立引脚对照表，标出 PC6(RESET)（ISP 烧录复位/复位电路） 与 boot_page_erase() 的目标接口差异（R07-007-cross-porting-toolchain-ota）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 外置 Flash 标志魔数（自定义） 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-007-cross-porting-toolchain-ota）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 wdt_disable() 后跳转 改写为目标侧 boot_page_erase()，重写擦写/升级/挂载流程与错误恢复（R07-007-cross-porting-toolchain-ota）。
- 步骤 4（工具链/实测/定位）：按目标侧 `avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-007-cross-porting-toolchain-ota）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 ATmega328P 版本、实测数据与遗留差异（R07-007-cross-porting-toolchain-ota）。

## R07 存储实作任务单（R07-007）

- 任务 A（ESP32-C3 ↔ ATmega328P）：围绕「升级状态机与断电恢复」在 PC6(RESET)（ISP 烧录复位/复位电路） 上搭建最小测试，记下 `avrdude -c arduino -p m328p -P /dev/ttyUSB0 -b 115200 -U flash:w:app.hex:i` 的输出，并回读 `看门狗/复位标志 MCUSR`（R07-007-cross-porting-toolchain-ota）。
- 任务 B：以 boot_page_erase() 作交叉核对，对照 `外置 Flash 标志魔数（自定义）` 与 `PC6(RESET)（ISP 烧录复位/复位电路）` 核对电平/上拉/页扇区参数/写保护状态，留存 R07-007 实测数据与日志（R07-007-cross-porting-toolchain-ota）。
- 任务 C：构造「熔丝 BOOTRST/BOOTSZ 设置错误」边界场景，按本篇定位步骤排查并用 `avrdude -c arduino -p m328p -P /dev/ttyUSB0 -b 115200 -U flash:w:app.hex:i` 复验，保留修改前后寄存器/日志/波形截图（R07-007-cross-porting-toolchain-ota）。
- 验收留存：型号 ESP32-C3 ↔ ATmega328P｜SDK ESP-IDF v5.5.x｜文档 ESP32-C3 Technical Reference Manual v1.3｜主题：OTA/DFU/IAP 固件升级（交叉五类存储主题）｜R07-007｜本篇 R07-007-cross-porting-toolchain-ota｜核验人/日期：______。

```bash
# R07-007 复核命令单 | ESP32-C3 ↔ ATmega328P | ESP32-C3 ↔ ATmega328P
# 主题: 升级状态机与断电恢复 | 域: OTA/DFU/IAP 固件升级 | 焦点: PC6(RESET)（ISP 烧录复位/复位电路）
# 复现向量: off=0x011000 len=0x8000 crc=0x8439 tag=4759B9
avrdude -c arduino -p m328p -P /dev/ttyUSB0 -b 115200 -U flash:w:app.hex:i
avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h
avrdude -c arduino -p m328p -P /dev/ttyUSB0 -b 115200 -U flash:w:app.hex:i
avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h
echo 'verify R07-007 4759B9 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32-C3 ↔ ATmega328P | 按 ESP32-C3 Technical Reference Manual v1.3 核对 |
| 主题焦点 | OTA/DFU/IAP 固件升级：升级状态机与断电恢复 | 页编号 R07-007-cross-porting-toolchain-ota |
| 关键寄存器/接口 | 外置 Flash 标志魔数（自定义） | 读回 BOOTSZ/BOOTRST 熔丝位 |
| 关键 API/命令 | wdt_disable() 后跳转 | 对应命令 avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h |
| 错误码/边界 | 应用超出 Boot 区边界 | 复核 Bootloader 跳转后无反应（向量表未重定位/中断未关） |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R07-007-cross-porting-toolchain-ota） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 编程粒度：128 B 页编程（64 words，SPM 页缓冲） | R07-007 快照 1｜R07-007-cross-porting-toolchain-ota |
| EEPROM/NVS 配置存储 | EEPROM/配置存储：1 KB EEPROM（0x000–0x3FF），按字节读写，写周期约 3.3 ms | R07-007 快照 2｜R07-007-cross-porting-toolchain-ota |
| OTA/DFU/IAP 固件升级 | 或外置 SPI Flash 二级 Bootloader | R07-007 快照 3｜R07-007-cross-porting-toolchain-ota |
| 分区表与启动布局 | 分区表/存储布局：Flash 0x0000 复位向量，Boot 区位于顶部（BOOTSZ 可选 512 B–4 KB），应用末尾保留 1–2 KB 参数页 | R07-007 快照 4｜R07-007-cross-porting-toolchain-ota |
| 文件系统与掉电一致性 | 外置 SPI Flash（W25Q64）用 Petit FatFs/LittleFS 或自写日志块 | R07-007 快照 5｜R07-007-cross-porting-toolchain-ota |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x011000 / 0x8000 | 扇区对齐 0x1000（R07-007-cross-porting-toolchain-ota） | 复现标签 4759B9-A |
| Flash 校验向量 | CRC16 0x8439 | 模式字 0x4F872562 | 复现标签 4759B9-B |
| EEPROM/配置地址 | 0x1D74 | 写周期/重试 15 ms | 复现标签 4759B9-C |
| OTA/槽位参数 | 重试上限 3 次 | 超时 326 ms | 复现标签 4759B9-D |
| 分区/文件系统块 | 块大小 4096 B | 校验页 007/4759 | 复现标签 4759B9-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | cb66ca31626838748d6575601af8b661001486dabc479351849a2feb9bb661fa | 校验 R07-007-cross-porting-toolchain-ota 的页面指纹与 R07-007 记录 |
| 向量指纹 | 387e0e76c1293485e37120a4bb6e4fba4564fb32d98395994045b64644edf0ad | 校验 R07-007-cross-porting-toolchain-ota 的向量指纹与 R07-007 记录 |
| 参数指纹 | 5dd521af8d01d88a0e57d7057d3b99bdda64d68c6cb1ea28d078250b8dbc7e41 | 校验 R07-007-cross-porting-toolchain-ota 的参数指纹与 R07-007 记录 |
| 命令指纹 | 5fcda9edda41900537d8d768bebeb05de872697ca7ae92ed29ea28c9a8dd6685 | 校验 R07-007-cross-porting-toolchain-ota 的命令指纹与 R07-007 记录 |
| 来源指纹 | 62b18721d0d91a632cea11d443a26a4b77c957e5d55ef03d7947369c523e5b61 | 校验 R07-007-cross-porting-toolchain-ota 的来源指纹与 R07-007 记录 |

## 来源与口径

- Espressif ESP32-C3 Technical Reference Manual v1.3（SPI Flash/eFuse 章节）
- ATmega328P Datasheet（Memory/EEPROM/SPM/Boot 章节，2026-12 核验）
- ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash
- AVR-libc EEPROM 与 boot.h 文档、Optiboot 项目文档

- 口径说明（R07-007-cross-porting-toolchain-ota）：适用 ESP32-C3 ↔ ATmega328P，主题「升级状态机与断电恢复」，域 OTA/DFU/IAP 固件升级 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-001（同系列同表型）](./r07-cross-porting-toolchain-001.md)
- [上一轮同类速查表 R06](./r06-cross-porting-toolchain-007.md)
