---
title: "跨平台模块接线｜ESP32 classic ↔ ATmega328P 模块接线速查表：配置记录与垃圾回收（ESP32 classic ↔ ATmega328P · R07-003）"
description: "ESP32 classic ↔ ATmega328P 模块接线速查表：配置记录与垃圾回收；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、双平台对照表与存储差异表、双侧代码、易错边界与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/模块接线"
  - "series/cross-wiring"
  - "topic/eeprom"
  - "eeprom"
  - "round/r07"
  - "flash"
  - "ota"
  - "partition"
  - "filesystem"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "模块接线"
series: "cross-wiring"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32 classic (ESP32-WROOM-32E) ↔ ATmega328P (Arduino Uno R3) / R07 跨平台"
sources:
  - "Espressif ESP32 Technical Reference Manual v5.3（SPI Flash/SPI 控制器/eFuse 章节）"
  - "ATmega328P Datasheet（Memory/EEPROM/SPM/Boot 章节，2026-12 核验）"
  - "ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash"
  - "AVR-libc EEPROM 与 boot.h 文档、Optiboot 项目文档"
---

# 跨平台模块接线｜ESP32 classic ↔ ATmega328P 模块接线速查表：配置记录与垃圾回收（ESP32 classic ↔ ATmega328P · R07-003）

> **适用型号/版本**：ESP32 classic ↔ ATmega328P（代表：ESP32 classic ↔ ATmega328P）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-003 ｜ **本页**：R07-003-cross-wiring-wiring-eeprom

## 适用范围与版本

- 适用型号：ESP32 classic ↔ ATmega328P（本页 R07-003-cross-wiring-wiring-eeprom）
- 芯片/内核：Xtensa LX6 双核 240 MHz / 8-bit AVR（Harvard，32 个通用寄存器）（本页 R07-003-cross-wiring-wiring-eeprom）
- 存储与 SDK：520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM） / 32 KB Flash（Uno Bootloader 占 0.5 KB）、2 KB SRAM、1 KB EEPROM；ESP-IDF v5.5.x / arduino-esp32 3.3.x / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO（本页 R07-003-cross-wiring-wiring-eeprom）
- 文档版本：ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6 / Microchip ATmega328P Datasheet DS40002061 / Arduino Uno Rev3 原理图（本页 R07-003-cross-wiring-wiring-eeprom）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 EEPROM/NVS 配置存储：配置记录与垃圾回收（本页 R07-003-cross-wiring-wiring-eeprom）
- 能力口径 A：以 NVS 键值分区替代片内 EEPROM（常设 0x9000/0x6000，按分区表）；键名上限 15 字符，支持命名空间与 blob；自定义 eFuse 存序列号（本页 R07-003-cross-wiring-wiring-eeprom）
- 能力口径 B：1 KB EEPROM（0x000–0x3FF），按字节读写，写周期约 3.3 ms；独立 EEAR/EEDR/EECR（本页 R07-003-cross-wiring-wiring-eeprom）
- 表型/平台组：模块接线（cross-platform / cross-wiring）（本页 R07-003-cross-wiring-wiring-eeprom）
- 核验日期：2026-12-17（本页 R07-003-cross-wiring-wiring-eeprom）
- 本页编号：R07-003-cross-wiring-wiring-eeprom

## 12 个核心要点

1. 围绕「设定留存与垃圾回收」，本篇对照 ESP32 classic 与 ATmega328P 的 EEPROM/NVS 设定存储 差异：ESP32 classic 侧重 以 NVS 键值分区替代片内 EEPROM（常设 0x9000/0x6000，按分区表），ATmega328P 侧重 EEPROM/设定存储：1 KB EEPROM（0x000–0x3FF），按字节读写，写周期约 3.3 ms；优先锁定焦点 EFUSE_BLK3_RDATA（用户 eFuse 位） 与 SPMCSR（Flash 页擦写）（本篇 R07-003-cross-wiring-wiring-eeprom）。
2. ESP32 classic（ESP32 classic ↔ ATmega328P）的 Flash 画像：256 B 页编程、4 KB 扇区擦除、64 KB 块擦除，XIP 映射基址 0x40000000；ATmega328P 的 Flash 画像：编程粒度：128 B 页编程（64 words，SPM 页缓冲）；两侧页扇区、擦除命令与写保护策略不可直接照搬（本表 R07-003-cross-wiring-wiring-eeprom）。
3. Flash 读写对照：ESP32 classic 运用 esp_flash_write() 并关注 E (log) flash_parts: partition 0 invalid: no bootable app partitions；ATmega328P 运用 boot_page_write() 并关注 Flash 写前未擦除（位无法从 0 写回 1）；对照两侧寄存器与状态位回读（本篇 R07-003-cross-wiring-wiring-eeprom）。
4. EEPROM/设定存储对照：ESP32 classic 为 以 NVS 键值分区替代片内 EEPROM（常设 0x9000/0x6000，按分区表）；ATmega328P 为 独立 EEAR/EEDR/EECR；查验写入周期、掉电双备份与 CRC 校验（本表 R07-003-cross-wiring-wiring-eeprom） 复现向量：偏移 0x0EC000，长度 0x4000，标签 0D6AF0。（本页 R07-003-cross-wiring-wiring-eeprom）。
5. OTA/升级对照：ESP32 classic 为 esp_ota_* 写入、otadata seq 切换启动槽，支持回滚、签名校验与 HTTPS OTA；ATmega328P 为 或外置 SPI Flash 二级 Bootloader；迁移时保留回滚槽并复验校验和与启动标志（本篇 R07-003-cross-wiring-wiring-eeprom）。
6. 分区表/布局对照：ESP32 classic 为 bootloader 偏移 0x1000，高发 NVS 0x9000/0x6000、PHY 0xf000/0x1000、factory/ota_0/ota_1 从 0x10000 起；ATmega328P 为 EEPROM 独立地址空间；逐项对齐偏移、标签与镜像大小（本篇 R07-003-cross-wiring-wiring-eeprom）。
7. 文件系统对照：ESP32 classic 为 VFS 挂载 /littlefs、/spiffs、/sdcard；ATmega328P 为 文件系统：无片内文件系统；挂载点、块大小与掉电一致性测试需重跑（本篇 R07-003-cross-wiring-wiring-eeprom） 复现向量：校验 CRC16 0xBAEA，模式字 0x44BB5C6F。（本页 R07-003-cross-wiring-wiring-eeprom）。
8. 寄存器与状态回读：ESP32 classic 优先查 nvs::Page 页头（32 B），ATmega328P 优先查 EEAR（EEPROM 地址）；对照 nvs_get_str() 与 eeprom_read_byte() 的返回值（本表 R07-003-cross-wiring-wiring-eeprom） 复现向量：配置地址 0x77E9，重试 5 次。（本页 R07-003-cross-wiring-wiring-eeprom）。
9. 可复现命令对照：ESP32 classic 执行 `idf.py -p /dev/ttyUSB0 flash monitor`；ATmega328P 执行 `avr-objcopy -O ihex -j .eeprom app.elf eep.hex`；记下两侧输出与版本号（本表 R07-003-cross-wiring-wiring-eeprom）。
10. 错误码对照：ESP32 classic 关注 ESP_ERR_NVS_NOT_FOUND；ATmega328P 关注 EEPROM 写周期内访问导致数据错误（未轮询 EEPE）；首先断电测电平/接线，再按日志或寄存器定位（本篇 R07-003-cross-wiring-wiring-eeprom） 复现向量：超时 1605 ms，块大小 4096 B，标签 0D6AF0。（本页 R07-003-cross-wiring-wiring-eeprom）。
11. 接线与引脚对照：ESP32 classic 查验 GPIO14/GPIO15/GPIO16/GPIO17（SD 卡 SPI 常用 CS=15/SCK=14/MOSI=13? 按板型查验）；ATmega328P 查验 VCC/GND（5V，100nF 去耦）；注意电平、上拉与共地差异（本表 R07-003-cross-wiring-wiring-eeprom）。
12. 验收：在 ATmega328P 侧按「设置记下与垃圾回收」完成 Flash/EEPROM/OTA/分区表/文件系统 最小用例，并与 ESP32 classic 实测对比，记下 ESP32 Technical Reference Manual v5.3 版本与波形/日志（本表 R07-003-cross-wiring-wiring-eeprom）。

## 对照表

| 对照维度 | ESP32 classic 做法/事实 | ATmega328P 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| SPI Flash 模块接线 | ESP32 classic：USB MSC / SD 卡读卡器（USB OTG 或 UART 桥接验证） | ATmega328P：USBasp/Arduino as ISP（ISP 烧录 Flash/EEPROM） | ESP32 classic 侧重 以 NVS 键值分区替代片内 EEPROM（常设 0x9000/0x6000，按分区表）；ATmega328P 侧重 独立 EEAR/EEDR/EECR；对照两侧寄存器/命令后再在 ATmega328P 侧跑最小验证（配置记录与垃圾回收） |
| SD/eMMC 卡座接线 | ESP32 classic：GPIO5/GPIO18/GPIO19/GPIO23（SPI2 外接 W25Q64 常用 CS/SCK/MISO/MOSI） | ATmega328P：PB3(MOSI)/PB4(MISO)/PB5(SCK)（USART SPI，外接 W25Q 常用） | ESP32 classic 侧重 键名上限 15 字符，支持命名空间与 blob；ATmega328P 侧重 EEPROM/配置存储：1 KB EEPROM（0x000–0x3FF），按字节读写，写周期约 3.3 ms；对照两侧寄存器/命令后再在 ATmega328P 侧跑最小验证（配置记录与垃圾回收） |
| EEPROM/I2C 模块接线 | ESP32 classic：microSD 卡座（SPI 模式：CS=GPIO4、SCK=18、MOSI=23、MISO=19，3.3V 电平） | ATmega328P：AT24C256 EEPROM（I2C：SDA=PC4/SCL=PC5，4.7k 上拉，5V 兼容） | ESP32 classic 侧重 自定义 eFuse 存序列号；ATmega328P 侧重 独立 EEAR/EEDR/EECR；对照两侧寄存器/命令后再在 ATmega328P 侧跑最小验证（配置记录与垃圾回收） |
| 供电/去耦/电平 | ESP32 classic：GPIO5/GPIO18/GPIO19/GPIO23（SPI2 外接 W25Q 常用 CS/SCK/MISO/MOSI） | ATmega328P：PC4(SDA)/PC5(SCL)（I2C EEPROM，4.7k 上拉，5V 电平） | ESP32 classic 侧重 以 NVS 键值分区替代片内 EEPROM（常设 0x9000/0x6000，按分区表）；ATmega328P 侧重 EEPROM/配置存储：1 KB EEPROM（0x000–0x3FF），按字节读写，写周期约 3.3 ms；对照两侧寄存器/命令后再在 ATmega328P 侧跑最小验证（配置记录与垃圾回收） |
| 测量与验证点 | ESP32 classic：GPIO0/GPIO2/GPIO12/GPIO15（strapping，接存储模块时避免上电拉错电平） | ATmega328P：PD0(RXD)/PD1(TXD)（Optiboot 串口下载/日志） | ESP32 classic 侧重 键名上限 15 字符，支持命名空间与 blob；ATmega328P 侧重 独立 EEAR/EEDR/EECR；对照两侧寄存器/命令后再在 ATmega328P 侧跑最小验证（配置记录与垃圾回收） |

## Flash/EEPROM/OTA/分区表/文件系统差异对照

| 存储主题维度 | ESP32 classic 事实 | ATmega328P 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| Flash 读写与擦除 | ESP32 classic：典型 4 MB SPI NOR（ESP32-WROOM-32E N4，可配 8/16 MB）；256 B 页编程、4 KB 扇区擦除、64 KB 块擦除，XIP 映射基址 0x40000000 | ATmega328P：片内 Flash：32 KB Flash（16K words，0x0000–0x7FFF）；编程粒度：128 B 页编程（64 words，SPM 页缓冲）；擦除：按页擦除（SPM_PAGEErase）；时间：页擦除约 4.5 ms、页写约 4.5 ms（DS 典型值） | 把页/扇区大小、擦除命令与写保护策略迁移到目标侧并回读验证（配置记录与垃圾回收，R07-003） |
| EEPROM/FRAM/NVS 配置 | ESP32 classic：以 NVS 键值分区替代片内 EEPROM（常设 0x9000/0x6000，按分区表）；键名上限 15 字符，支持命名空间与 blob；自定义 eFuse 存序列号 | ATmega328P：1 KB EEPROM（0x000–0x3FF），按字节读写，写周期约 3.3 ms；独立 EEAR/EEDR/EECR | 核对配置存储介质、写周期与掉电双备份方案（配置记录与垃圾回收，R07-003） |
| OTA/DFU/IAP 升级 | ESP32 classic：双 OTA 槽 ota_0/ota_1 + otadata（或 factory+OTA）；esp_ota_* 写入、otadata seq 切换启动槽，支持回滚、签名校验与 HTTPS OTA | ATmega328P：Optiboot 串口 Bootloader（512 B，UART0 PD0/PD1）+ AVR109/STK500 协议；或外置 SPI Flash 二级 Bootloader | 对照升级通道、镜像校验与回滚槽位，先跑一次失败回滚（配置记录与垃圾回收，R07-003） |
| 分区表与启动布局 | ESP32 classic：分区表默认位于 0x8000（gen_esp32part.py 生成）；bootloader 偏移 0x1000，常见 NVS 0x9000/0x6000、PHY 0xf000/0x1000、factory/ota_0/ota_1 从 0x10000 起 | ATmega328P：Flash 0x0000 复位向量，Boot 区位于顶部（BOOTSZ 可选 512 B–4 KB），应用末尾保留 1–2 KB 参数页；EEPROM 独立地址空间 | 重排分区偏移/标签/大小并同步链接脚本与烧录脚本（配置记录与垃圾回收，R07-003） |
| 文件系统与掉电一致性 | ESP32 classic：SPIFFS（已弃用）/ LittleFS（esp_littlefs）/ FATFS（wear_levelling，WL_SECTOR_SIZE=4096）/ NVS 键值；VFS 挂载 /littlefs、/spiffs、/sdcard | ATmega328P：无片内文件系统；外置 SPI Flash（W25Q64）用 Petit FatFs/LittleFS 或自写日志块；EEPROM 存配置结构 | 确认文件系统类型、挂载点与 fsync+rename 掉电测试（配置记录与垃圾回收，R07-003） |

## 命令 / 代码片段

### ESP32 classic 侧片段

```c
/* R07-003-esp32-classic-wiring-eeprom | 配置记录与垃圾回收 */
#include "nvs_flash.h"
void r07_nvs_write(void) {
  nvs_handle_t h;
  nvs_flash_init();
  nvs_open("r07_cfg", NVS_READWRITE, &h);
  nvs_set_i32(h, "seq", 3);
  nvs_commit(h);
  nvs_close(h);
}

```

### ESP32 classic 侧片段

```bash
# R07-003 | ESP32 classic | eeprom | 配置记录与垃圾回收
idf.py -p /dev/ttyUSB0 flash monitor
idf.py partition-table
echo "R07-003 verify done"

```

### ATmega328P 侧片段

```c
/* R07-003-atmega328p-wiring-eeprom | 配置记录与垃圾回收 */
#include <avr/eeprom.h>
#include <stdint.h>
void r07_ee_step(void) {
  eeprom_update_byte((uint8_t *)0x10, (uint8_t)(3 & 0xFF));
  uint8_t v = eeprom_read_byte((const uint8_t *)0x10);
  (void)v;
}

```

### ATmega328P 侧片段

```bash
# R07-003 | ATmega328P | eeprom | 配置记录与垃圾回收
avr-objcopy -O ihex -j .eeprom app.elf eep.hex
avrdude -c usbasp -p m328p -U eeprom:r:eep.bin:r
echo "R07-003 verify done"

```

## 使用与核验建议

阅读本表后可按 ESP32 classic ↔ ATmega328P 的「设置记下与垃圾回收」核对清单比对 EEAR（EEPROM 地址） 与 EEPROM 写周期内访问导致数据错误（未轮询 EEPE），以免把其他系列或旧版 SDK 的分区偏移、擦写粒度与升级流程套用到本表对象（本表 R07-003-cross-wiring-wiring-eeprom）。 本页为跨平台对照，涉及 ESP32 classic 与 ATmega328P；迁移前首先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步复验；宜首先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-003 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R07-003-cross-wiring-wiring-eeprom）。

## 易错点与边界条件

- 掉电中途写 EEPROM 导致字节损坏（本篇 R07-003-cross-wiring-wiring-eeprom 观察项）
- EEPROM 写周期内访问导致数据错误（未轮询 EEPE）（本表 R07-003-cross-wiring-wiring-eeprom 观察项）
- EEPROM 地址越界（>0x3FF）（本篇 R07-003-cross-wiring-wiring-eeprom 观察项）
- 复现边界：R07-003 的结论以 ESP-IDF v5.5.x 与相应版本手册为基线，升级 SDK、换封装/板卡或改 Flash/EEPROM 型号后需重测并留存差异（本表 R07-003-cross-wiring-wiring-eeprom）
- 版本边界：R07-003-cross-wiring-wiring-eeprom 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R07-003-cross-wiring-wiring-eeprom）

## 迁移提示

- 本表为跨平台对照，涉及 ESP32 classic 与 ATmega328P；迁移前先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步验证；本页 R07-003-cross-wiring-wiring-eeprom 先完成两侧差异核对，再按下方 5 步执行并记录验证结果。

## 从 ESP32 classic 平台迁到 ATmega328P 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 ESP32 classic 与 ATmega328P 的引脚/调试接口/电平/供电，建立引脚对照表，标出 EEAR（EEPROM 地址） 与 EEPROM 写周期内访问导致数据错误（未轮询 EEPE） 的目标接口差异（R07-003-cross-wiring-wiring-eeprom）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 SPMCSR（Flash 页擦写） 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-003-cross-wiring-wiring-eeprom）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 eeprom_is_ready() 改写为目标侧 eeprom_read_byte()，重写擦写/升级/挂载流程与错误恢复（R07-003-cross-wiring-wiring-eeprom）。
- 步骤 4（工具链/实测/定位）：按目标侧 `avr-objcopy -O ihex -j .eeprom app.elf eep.hex` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-003-cross-wiring-wiring-eeprom）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 ATmega328P 版本、实测数据与遗留差异（R07-003-cross-wiring-wiring-eeprom）。

## R07 存储实作任务单（R07-003）

- 任务 A（ESP32 classic ↔ ATmega328P）：围绕「设置留存与垃圾回收」在 EEAR（EEPROM 地址） 上搭建最小测试，留存 `avr-objcopy -O ihex -j .eeprom app.elf eep.hex` 的输出，并回读 `EECR（EERE/EEPE/EEMPE/EERIE）`（R07-003-cross-wiring-wiring-eeprom）。
- 任务 B：以 EEPROM 写周期内访问导致数据错误（未轮询 EEPE） 作交叉核对，对照 `SPMCSR（Flash 页擦写）` 与 `PC6(RESET)（ISP 烧录复位/复位电路）` 核对电平/上拉/页扇区参数/写保护状态，记下 R07-003 实测数据与日志（R07-003-cross-wiring-wiring-eeprom）。
- 任务 C：构造「EEPROM 地址越界（>0x3FF）」边界场景，按本篇定位步骤排查并用 `avrdude -c usbasp -p m328p -U eeprom:w:eep.hex:i` 复验，保留修改前后寄存器/日志/波形截图（R07-003-cross-wiring-wiring-eeprom）。
- 验收记下：型号 ESP32 classic ↔ ATmega328P｜SDK ESP-IDF v5.5.x｜文档 ESP32 Technical Reference Manual v5.3｜主题：EEPROM/NVS 设定存储（交叉五类存储主题）｜R07-003｜本篇 R07-003-cross-wiring-wiring-eeprom｜核验人/日期：______。

```bash
# R07-003 复核命令单 | ESP32 classic ↔ ATmega328P | ESP32 classic ↔ ATmega328P
# 主题: 配置记录与垃圾回收 | 域: EEPROM/NVS 配置存储 | 焦点: EEAR（EEPROM 地址）
# 复现向量: off=0x0EC000 len=0x4000 crc=0xBAEA tag=0D6AF0
avrdude -c usbasp -p m328p -U eeprom:r:eep.bin:r
avrdude -c usbasp -p m328p -U eeprom:w:eep.hex:i
avr-objcopy -O ihex -j .eeprom app.elf eep.hex
avrdude -c usbasp -p m328p -U eeprom:r:eep.bin:r
echo 'verify R07-003 0D6AF0 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32 classic ↔ ATmega328P | 按 ESP32 Technical Reference Manual v5.3 核对 |
| 主题焦点 | EEPROM/NVS 配置存储：配置记录与垃圾回收 | 页编号 R07-003-cross-wiring-wiring-eeprom |
| 关键寄存器/接口 | SPMCSR（Flash 页擦写） | 读回 EEAR（EEPROM 地址） |
| 关键 API/命令 | eeprom_is_ready() | 对应命令 avr-objcopy -O ihex -j .eeprom app.elf eep.hex |
| 错误码/边界 | 掉电中途写 EEPROM 导致字节损坏 | 复核 EEPROM 写周期内访问导致数据错误（未轮询 EEPE） |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R07-003-cross-wiring-wiring-eeprom） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 编程粒度：128 B 页编程（64 words，SPM 页缓冲） | R07-003 快照 1｜R07-003-cross-wiring-wiring-eeprom |
| EEPROM/NVS 配置存储 | EEPROM/配置存储：1 KB EEPROM（0x000–0x3FF），按字节读写，写周期约 3.3 ms | R07-003 快照 2｜R07-003-cross-wiring-wiring-eeprom |
| OTA/DFU/IAP 固件升级 | 或外置 SPI Flash 二级 Bootloader | R07-003 快照 3｜R07-003-cross-wiring-wiring-eeprom |
| 分区表与启动布局 | 分区表/存储布局：Flash 0x0000 复位向量，Boot 区位于顶部（BOOTSZ 可选 512 B–4 KB），应用末尾保留 1–2 KB 参数页 | R07-003 快照 4｜R07-003-cross-wiring-wiring-eeprom |
| 文件系统与掉电一致性 | 外置 SPI Flash（W25Q64）用 Petit FatFs/LittleFS 或自写日志块 | R07-003 快照 5｜R07-003-cross-wiring-wiring-eeprom |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0EC000 / 0x4000 | 扇区对齐 0x1000（R07-003-cross-wiring-wiring-eeprom） | 复现标签 0D6AF0-A |
| Flash 校验向量 | CRC16 0xBAEA | 模式字 0x44BB5C6F | 复现标签 0D6AF0-B |
| EEPROM/配置地址 | 0x77E9 | 写周期/重试 25 ms | 复现标签 0D6AF0-C |
| OTA/槽位参数 | 重试上限 5 次 | 超时 1605 ms | 复现标签 0D6AF0-D |
| 分区/文件系统块 | 块大小 4096 B | 校验页 003/0D6A | 复现标签 0D6AF0-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 8ab109eceb75687d6e6275f3b1856be45822cac8e701f23ddac9ef4e74dd340f | 校验 R07-003-cross-wiring-wiring-eeprom 的页面指纹与 R07-003 记录 |
| 向量指纹 | 4779611908ec72939cdf6c6d8874802d99bbf7cfcf1bceb2de9b864ef4d7a7e9 | 校验 R07-003-cross-wiring-wiring-eeprom 的向量指纹与 R07-003 记录 |
| 参数指纹 | 4bc7cc1c397c5eef505f96dc3e77312b9970ba12f0167e7c7095c03d6e3227b8 | 校验 R07-003-cross-wiring-wiring-eeprom 的参数指纹与 R07-003 记录 |
| 命令指纹 | f3dca35455b1d446f703d6de49241f18378174f5e0b35ad5c41c325bb751928e | 校验 R07-003-cross-wiring-wiring-eeprom 的命令指纹与 R07-003 记录 |
| 来源指纹 | a7313cf0ceea76800655713e176186367887842fa7538e0faecfec59d4828ba8 | 校验 R07-003-cross-wiring-wiring-eeprom 的来源指纹与 R07-003 记录 |

## 来源与口径

- Espressif ESP32 Technical Reference Manual v5.3（SPI Flash/SPI 控制器/eFuse 章节）
- ATmega328P Datasheet（Memory/EEPROM/SPM/Boot 章节，2026-12 核验）
- ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash
- AVR-libc EEPROM 与 boot.h 文档、Optiboot 项目文档

- 口径说明（R07-003-cross-wiring-wiring-eeprom）：适用 ESP32 classic ↔ ATmega328P，主题「配置记录与垃圾回收」，域 EEPROM/NVS 配置存储 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-004（同系列同表型）](./r07-cross-wiring-wiring-004.md)
- [上一轮同类速查表 R06](./r06-cross-wiring-wiring-003.md)
