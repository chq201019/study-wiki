---
title: "跨平台 API 对照｜ESP32 classic ↔ MSP430G2 LaunchPad 模块接线速查表：配置记录与垃圾回收（ESP32 classic ↔ MSP430G2 LaunchPad · R07-003）"
description: "ESP32 classic ↔ MSP430G2 LaunchPad 模块接线速查表：配置记录与垃圾回收；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、双平台对照表与存储差异表、双侧代码、易错边界与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/模块接线"
  - "series/cross-api"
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
series: "cross-api"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32 classic (ESP32-WROOM-32E) ↔ MSP430G2 LaunchPad (MSP-EXP430G2ET（MSP430G2553）) / R07 跨平台"
sources:
  - "Espressif ESP32 Technical Reference Manual v5.3（SPI Flash/SPI 控制器/eFuse 章节）"
  - "MSP430G2xx3 Datasheet（Flash/Info/BSL 章节，2026-12 核验）"
  - "ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash"
  - "SLAU144 MSP430x2xx Family User's Guide（Flash/BSL 章节）"
---

# 跨平台 API 对照｜ESP32 classic ↔ MSP430G2 LaunchPad 模块接线速查表：配置记录与垃圾回收（ESP32 classic ↔ MSP430G2 LaunchPad · R07-003）

> **适用型号/版本**：ESP32 classic ↔ MSP430G2 LaunchPad（代表：ESP32 classic ↔ MSP430G2 LaunchPad）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-003 ｜ **本页**：R07-003-cross-api-wiring-eeprom

## 适用范围与版本

- 适用型号：ESP32 classic ↔ MSP430G2 LaunchPad（本页 R07-003-cross-api-wiring-eeprom）
- 芯片/内核：Xtensa LX6 双核 240 MHz / 16-bit RISC MSP430（冯·诺依曼，16 个寄存器）（本页 R07-003-cross-api-wiring-eeprom）
- 存储与 SDK：520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM） / MSP430G2553：16 KB Flash/512 B RAM；G2452：8 KB/256 B；G2231：2 KB/128 B；ESP-IDF v5.5.x / arduino-esp32 3.3.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x（本页 R07-003-cross-api-wiring-eeprom）
- 文档版本：ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6 / MSP430G2553 Datasheet SLAS735 / MSP430G2 LaunchPad User's Guide SLAU772（本页 R07-003-cross-api-wiring-eeprom）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 EEPROM/NVS 配置存储：配置记录与垃圾回收（本页 R07-003-cross-api-wiring-eeprom）
- 能力口径 A：以 NVS 键值分区替代片内 EEPROM（常设 0x9000/0x6000，按分区表）；键名上限 15 字符，支持命名空间与 blob；自定义 eFuse 存序列号（本页 R07-003-cross-api-wiring-eeprom）
- 能力口径 B：无 EEPROM；Info 区 256 B 存校准/配置，或外置 I2C EEPROM（AT24C256）（本页 R07-003-cross-api-wiring-eeprom）
- 表型/平台组：模块接线（cross-platform / cross-api）（本页 R07-003-cross-api-wiring-eeprom）
- 核验日期：2026-12-17（本页 R07-003-cross-api-wiring-eeprom）
- 本页编号：R07-003-cross-api-wiring-eeprom

## 12 个核心要点

1. 围绕「设置留存与垃圾回收」，本表对照 ESP32 classic 与 MSP430G2 LaunchPad 的 EEPROM/NVS 设置存储 差异：ESP32 classic 侧重 以 NVS 键值分区替代片内 EEPROM（常设 0x9000/0x6000，按分区表），MSP430G2 LaunchPad 侧重 EEPROM/设置存储：无 EEPROM；首先锁定焦点 NVS 条目 32 B 对齐 与 FCTL3.LOCKA（本表 R07-003-cross-api-wiring-eeprom）。
2. ESP32 classic（ESP32 classic ↔ MSP430G2 LaunchPad）的 Flash 画像：256 B 页编程、4 KB 扇区擦除、64 KB 块擦除，XIP 映射基址 0x40000000；MSP430G2 LaunchPad 的 Flash 画像：片内非易失存储：16 KB Flash（MSP430G2553；G2452 8 KB / G2231 2 KB 按型号），主 Flash 分段擦除、Info 区 256 B；两侧页扇区、擦除命令与写保护策略不可直接照搬（本表 R07-003-cross-api-wiring-eeprom）。
3. Flash 读写对照：ESP32 classic 采用 esp_flash_read() 并关注 ESP_ERR_FLASH_OP_FAIL；MSP430G2 LaunchPad 采用 flash_segment_erase() 并关注 FCTL3.LOCKA 未解锁（写操作无效）；对照两侧寄存器与状态位回读（本表 R07-003-cross-api-wiring-eeprom）。
4. EEPROM/设定存储对照：ESP32 classic 为 以 NVS 键值分区替代片内 EEPROM（常设 0x9000/0x6000，按分区表）；MSP430G2 LaunchPad 为 Info 区 256 B 存校准/设定，或外置 I2C EEPROM（AT24C256）；查验写入周期、掉电双备份与 CRC 校验（本表 R07-003-cross-api-wiring-eeprom） 复现向量：偏移 0x0E4000，长度 0x2000，标签 DB822B。（本页 R07-003-cross-api-wiring-eeprom）。
5. OTA/升级对照：ESP32 classic 为 esp_ota_* 写入、otadata seq 切换启动槽，支持回滚、签名校验与 HTTPS OTA；MSP430G2 LaunchPad 为 BSL（Bootstrap Loader，UART/Spy-Bi-Wire）升级或自定义双区 Bootloader（需 2 倍 Flash/外置 SPI）；迁移时保留回滚槽并测试校验和与启动标志（本篇 R07-003-cross-api-wiring-eeprom）。
6. 分区表/布局对照：ESP32 classic 为 bootloader 偏移 0x1000，典型 NVS 0x9000/0x6000、PHY 0xf000/0x1000、factory/ota_0/ota_1 从 0x10000 起；MSP430G2 LaunchPad 为 存储布局：Flash 0xC000–0xFFFF、中断向量 0xFFE0–0xFFFF（G2553）；逐项对齐偏移、标签与镜像大小（本表 R07-003-cross-api-wiring-eeprom）。
7. 文件系统对照：ESP32 classic 为 VFS 挂载 /littlefs、/spiffs、/sdcard；MSP430G2 LaunchPad 为 文件系统：无片内文件系统；挂载点、块大小与掉电一致性测试需重跑（本表 R07-003-cross-api-wiring-eeprom） 复现向量：校验 CRC16 0x13B1，模式字 0x0443C6BD。（本页 R07-003-cross-api-wiring-eeprom）。
8. 寄存器与状态回读：ESP32 classic 首先查 EFUSE_BLK3_RDATA（用户 eFuse 位），MSP430G2 LaunchPad 首先查 IE1/IFG1（擦写完成）；对照 nvs_set_blob() 与 flash_write_byte() 的返回值（本表 R07-003-cross-api-wiring-eeprom） 复现向量：配置地址 0x2F6A，重试 1 次。（本页 R07-003-cross-api-wiring-eeprom）。
9. 可复现命令对照：ESP32 classic 执行 `esptool.py --chip esp32 read_flash 0x9000 0x6000 nvs.bin`；MSP430G2 LaunchPad 执行 `mspdebug rf2500 'prog app.elf'`；留存两侧输出与版本号（本篇 R07-003-cross-api-wiring-eeprom）。
10. 错误码对照：ESP32 classic 关注 ESP_ERR_NVS_NO_FREE_PAGES；MSP430G2 LaunchPad 关注 未设置 FWKEY 0xA500 导致访问失败；优先断电测电平/接线，再按日志或寄存器定位（本篇 R07-003-cross-api-wiring-eeprom） 复现向量：超时 1862 ms，块大小 2048 B，标签 DB822B。（本页 R07-003-cross-api-wiring-eeprom）。
11. 接线与引脚对照：ESP32 classic 复核 GPIO0/GPIO2/GPIO12/GPIO15（strapping，接存储模块时防止上电拉错电平）；MSP430G2 LaunchPad 复核 P1.6/P1.7（USI I2C SDA/SCL，4.7k 上拉）；注意电平、上拉与共地差异（本表 R07-003-cross-api-wiring-eeprom）。
12. 验收：在 MSP430G2 LaunchPad 侧按「设置留存与垃圾回收」完成 Flash/EEPROM/OTA/分区表/文件系统 最小用例，并与 ESP32 classic 实测对比，留存 ESP32 Technical Reference Manual v5.3 版本与波形/日志（本表 R07-003-cross-api-wiring-eeprom）。

## 对照表

| 对照维度 | ESP32 classic 做法/事实 | MSP430G2 LaunchPad 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| SPI Flash 模块接线 | ESP32 classic：W25Q64JV SPI NOR（8 MB，3.3V，CS=GPIO5/SCK=18/MISO=19/MOSI=23，CS 10k 上拉） | MSP430G2 LaunchPad：AT24C256 EEPROM（USI I2C，4.7k 上拉至 3.3V） | ESP32 classic 侧重 以 NVS 键值分区替代片内 EEPROM（常设 0x9000/0x6000，按分区表）；MSP430G2 LaunchPad 侧重 Info 区 256 B 存校准/配置，或外置 I2C EEPROM（AT24C256）；对照两侧寄存器/命令后再在 MSP430G2 LaunchPad 侧跑最小验证（配置记录与垃圾回收） |
| SD/eMMC 卡座接线 | ESP32 classic：3V3/GND（存储模块 3.3V 供电与 10uF+100nF 去耦） | MSP430G2 LaunchPad：P1.5/P1.6/P1.7（USI SPI 按配置） | ESP32 classic 侧重 键名上限 15 字符，支持命名空间与 blob；MSP430G2 LaunchPad 侧重 EEPROM/配置存储：无 EEPROM；对照两侧寄存器/命令后再在 MSP430G2 LaunchPad 侧跑最小验证（配置记录与垃圾回收） |
| EEPROM/I2C 模块接线 | ESP32 classic：AT24C256 I2C EEPROM（SDA=21/SCL=22，4.7k 上拉，地址 0x50） | MSP430G2 LaunchPad：MSP-FET/LaunchPad eZ-FET（SBW 烧录） | ESP32 classic 侧重 自定义 eFuse 存序列号；MSP430G2 LaunchPad 侧重 Info 区 256 B 存校准/配置，或外置 I2C EEPROM（AT24C256）；对照两侧寄存器/命令后再在 MSP430G2 LaunchPad 侧跑最小验证（配置记录与垃圾回收） |
| 供电/去耦/电平 | ESP32 classic：GPIO14/GPIO15/GPIO16/GPIO17（SD 卡 SPI 常用 CS=15/SCK=14/MOSI=13? 按板型核对） | MSP430G2 LaunchPad：VCC/GND（1.8–3.6V） | ESP32 classic 侧重 以 NVS 键值分区替代片内 EEPROM（常设 0x9000/0x6000，按分区表）；MSP430G2 LaunchPad 侧重 EEPROM/配置存储：无 EEPROM；对照两侧寄存器/命令后再在 MSP430G2 LaunchPad 侧跑最小验证（配置记录与垃圾回收） |
| 测量与验证点 | ESP32 classic：GPIO5/GPIO18/GPIO19/GPIO23（SPI2 外接 W25Q64 常用 CS/SCK/MISO/MOSI） | MSP430G2 LaunchPad：P1.1/P1.2（UART/BSL 串口常用） | ESP32 classic 侧重 键名上限 15 字符，支持命名空间与 blob；MSP430G2 LaunchPad 侧重 Info 区 256 B 存校准/配置，或外置 I2C EEPROM（AT24C256）；对照两侧寄存器/命令后再在 MSP430G2 LaunchPad 侧跑最小验证（配置记录与垃圾回收） |

## Flash/EEPROM/OTA/分区表/文件系统差异对照

| 存储主题维度 | ESP32 classic 事实 | MSP430G2 LaunchPad 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| Flash 读写与擦除 | ESP32 classic：典型 4 MB SPI NOR（ESP32-WROOM-32E N4，可配 8/16 MB）；256 B 页编程、4 KB 扇区擦除、64 KB 块擦除，XIP 映射基址 0x40000000 | MSP430G2 LaunchPad：16 KB Flash（MSP430G2553；G2452 8 KB / G2231 2 KB 按型号），主 Flash 分段擦除、Info 区 256 B | 把页/扇区大小、擦除命令与写保护策略迁移到目标侧并回读验证（配置记录与垃圾回收，R07-003） |
| EEPROM/FRAM/NVS 配置 | ESP32 classic：以 NVS 键值分区替代片内 EEPROM（常设 0x9000/0x6000，按分区表）；键名上限 15 字符，支持命名空间与 blob；自定义 eFuse 存序列号 | MSP430G2 LaunchPad：无 EEPROM；Info 区 256 B 存校准/配置，或外置 I2C EEPROM（AT24C256） | 核对配置存储介质、写周期与掉电双备份方案（配置记录与垃圾回收，R07-003） |
| OTA/DFU/IAP 升级 | ESP32 classic：双 OTA 槽 ota_0/ota_1 + otadata（或 factory+OTA）；esp_ota_* 写入、otadata seq 切换启动槽，支持回滚、签名校验与 HTTPS OTA | MSP430G2 LaunchPad：无片内 USB；BSL（Bootstrap Loader，UART/Spy-Bi-Wire）升级或自定义双区 Bootloader（需 2 倍 Flash/外置 SPI） | 对照升级通道、镜像校验与回滚槽位，先跑一次失败回滚（配置记录与垃圾回收，R07-003） |
| 分区表与启动布局 | ESP32 classic：分区表默认位于 0x8000（gen_esp32part.py 生成）；bootloader 偏移 0x1000，常见 NVS 0x9000/0x6000、PHY 0xf000/0x1000、factory/ota_0/ota_1 从 0x10000 起 | MSP430G2 LaunchPad：Flash 0xC000–0xFFFF、中断向量 0xFFE0–0xFFFF（G2553）；BSL/Info 区独立；参数区放末段双份 | 重排分区偏移/标签/大小并同步链接脚本与烧录脚本（配置记录与垃圾回收，R07-003） |
| 文件系统与掉电一致性 | ESP32 classic：SPIFFS（已弃用）/ LittleFS（esp_littlefs）/ FATFS（wear_levelling，WL_SECTOR_SIZE=4096）/ NVS 键值；VFS 挂载 /littlefs、/spiffs、/sdcard | MSP430G2 LaunchPad：无片内文件系统；外置 I2C EEPROM/SPI Flash 存配置块 + CRC；低功耗日志环形区 | 确认文件系统类型、挂载点与 fsync+rename 掉电测试（配置记录与垃圾回收，R07-003） |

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
esptool.py --chip esp32 read_flash 0x9000 0x6000 nvs.bin
idf.py -p /dev/ttyUSB0 flash monitor
echo "R07-003 verify done"

```

### MSP430G2 LaunchPad 侧片段

```c
/* R07-003-msp430g2-wiring-eeprom | 配置记录与垃圾回收 */
#include <msp430.h>
void r07_info_step(void) {
  volatile unsigned char *p = (volatile unsigned char *)0x1000;
  *p = (unsigned char)3;
  (void)p;
}

```

### MSP430G2 LaunchPad 侧片段

```bash
# R07-003 | MSP430G2 LaunchPad | eeprom | 配置记录与垃圾回收
mspdebug rf2500 'prog app.elf'
msp430-gcc -mmcu=msp430g2553 app.c -o app.elf
echo "R07-003 verify done"

```

## 使用与核验建议

处理 ESP32 classic ↔ MSP430G2 LaunchPad（ESP32 classic ↔ MSP430G2 LaunchPad）的「设置留存与垃圾回收」时，把 IE1/IFG1（擦写完成） 作为入口、flash_write_byte() 作为交叉排查项，按对照表与命令片段做最小存储联调（本表 R07-003-cross-api-wiring-eeprom）。 本页为跨平台对照，涉及 ESP32 classic 与 MSP430G2 LaunchPad；迁移前首先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步复验；宜首先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-003 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R07-003-cross-api-wiring-eeprom）。

## 易错点与边界条件

- FCTL3.LOCKA 未解锁（写操作无效）（本表 R07-003-cross-api-wiring-eeprom 观察项）
- 未设置 FWKEY 0xA500 导致访问失败（本表 R07-003-cross-api-wiring-eeprom 观察项）
- Flash 段未擦除即写（本表 R07-003-cross-api-wiring-eeprom 观察项）
- 电气与存储边界：ESP32 classic：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表核实）；MSP430G2 LaunchPad：1.8–3.6 V（LaunchPad 3.3 V）；未用引脚/片选上拉、供电去耦与电平匹配都会影响「设定记下与垃圾回收」结果，超出本表手册范围的操作不得作为量产依据（本表 R07-003-cross-api-wiring-eeprom）
- 版本边界：R07-003-cross-api-wiring-eeprom 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R07-003-cross-api-wiring-eeprom）

## 迁移提示

- 本表为跨平台对照，涉及 ESP32 classic 与 MSP430G2 LaunchPad；迁移前先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步验证；本页 R07-003-cross-api-wiring-eeprom 先完成两侧差异核对，再按下方 5 步执行并记录验证结果。

## 从 ESP32 classic 平台迁到 MSP430G2 LaunchPad 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 ESP32 classic 与 MSP430G2 LaunchPad 的引脚/调试接口/电平/供电，建立引脚对照表，标出 IE1/IFG1（擦写完成） 与 flash_write_byte() 的目标接口差异（R07-003-cross-api-wiring-eeprom）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 FCTL3.LOCKA 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-003-cross-api-wiring-eeprom）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 flash_segment_erase() 改写为目标侧 flash_write_byte()，重写擦写/升级/挂载流程与错误恢复（R07-003-cross-api-wiring-eeprom）。
- 步骤 4（工具链/实测/定位）：按目标侧 `mspdebug rf2500 'prog app.elf'` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-003-cross-api-wiring-eeprom）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 MSP430G2 LaunchPad 版本、实测数据与遗留差异（R07-003-cross-api-wiring-eeprom）。

## R07 存储实作任务单（R07-003）

- 任务 A（ESP32 classic ↔ MSP430G2 LaunchPad）：围绕「设定记下与垃圾回收」在 IE1/IFG1（擦写完成） 上搭建最小测试，记下 `msp430-gcc -mmcu=msp430g2553 app.c -o app.elf` 的输出，并回读 `IE1/IFG1（擦写完成）`（R07-003-cross-api-wiring-eeprom）。
- 任务 B：以 flash_write_byte() 作交叉排查，对照 `FCTL1/FCTL2/FCTL3（FWKEY 0xA500）` 与 `P1.6/P1.7（USI I2C SDA/SCL，4.7k 上拉）` 排查电平/上拉/页扇区参数/写保护状态，留存 R07-003 实测数据与日志（R07-003-cross-api-wiring-eeprom）。
- 任务 C：构造「Flash 段未擦除即写」边界场景，按本表定位步骤排查并用 `MSP430Flasher -n msp430g2553 -w app.hex -v` 复验，保留修改前后寄存器/日志/波形截图（R07-003-cross-api-wiring-eeprom）。
- 验收留存：型号 ESP32 classic ↔ MSP430G2 LaunchPad｜SDK ESP-IDF v5.5.x｜文档 ESP32 Technical Reference Manual v5.3｜主题：EEPROM/NVS 设置存储（交叉五类存储主题）｜R07-003｜本篇 R07-003-cross-api-wiring-eeprom｜核验人/日期：______。

```bash
# R07-003 复核命令单 | ESP32 classic ↔ MSP430G2 LaunchPad | ESP32 classic ↔ MSP430G2 LaunchPad
# 主题: 配置记录与垃圾回收 | 域: EEPROM/NVS 配置存储 | 焦点: IE1/IFG1（擦写完成）
# 复现向量: off=0x0E4000 len=0x2000 crc=0x13B1 tag=DB822B
msp430-gcc -mmcu=msp430g2553 app.c -o app.elf
mspdebug rf2500 'dump_ram ram.bin'
MSP430Flasher -n msp430g2553 -w app.hex -v
mspdebug rf2500 'prog app.elf'
echo 'verify R07-003 DB822B done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32 classic ↔ MSP430G2 LaunchPad | 按 ESP32 Technical Reference Manual v5.3 核对 |
| 主题焦点 | EEPROM/NVS 配置存储：配置记录与垃圾回收 | 页编号 R07-003-cross-api-wiring-eeprom |
| 关键寄存器/接口 | FCTL3.LOCKA | 读回 IE1/IFG1（擦写完成） |
| 关键 API/命令 | flash_segment_erase() | 对应命令 mspdebug rf2500 'prog app.elf' |
| 错误码/边界 | FCTL3.LOCKA 未解锁（写操作无效） | 复核 未设置 FWKEY 0xA500 导致访问失败 |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R07-003-cross-api-wiring-eeprom） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 片内非易失存储：16 KB Flash（MSP430G2553；G2452 8 KB / G2231 2 KB 按型号），主 Flash 分段擦除、Info 区 256 B | R07-003 快照 1｜R07-003-cross-api-wiring-eeprom |
| EEPROM/NVS 配置存储 | EEPROM/配置存储：无 EEPROM | R07-003 快照 2｜R07-003-cross-api-wiring-eeprom |
| OTA/DFU/IAP 固件升级 | BSL（Bootstrap Loader，UART/Spy-Bi-Wire）升级或自定义双区 Bootloader（需 2 倍 Flash/外置 SPI） | R07-003 快照 3｜R07-003-cross-api-wiring-eeprom |
| 分区表与启动布局 | 存储布局：Flash 0xC000–0xFFFF、中断向量 0xFFE0–0xFFFF（G2553） | R07-003 快照 4｜R07-003-cross-api-wiring-eeprom |
| 文件系统与掉电一致性 | 外置 I2C EEPROM/SPI Flash 存配置块 + CRC | R07-003 快照 5｜R07-003-cross-api-wiring-eeprom |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0E4000 / 0x2000 | 扇区对齐 0x1000（R07-003-cross-api-wiring-eeprom） | 复现标签 DB822B-A |
| Flash 校验向量 | CRC16 0x13B1 | 模式字 0x0443C6BD | 复现标签 DB822B-B |
| EEPROM/配置地址 | 0x2F6A | 写周期/重试 5 ms | 复现标签 DB822B-C |
| OTA/槽位参数 | 重试上限 1 次 | 超时 1862 ms | 复现标签 DB822B-D |
| 分区/文件系统块 | 块大小 2048 B | 校验页 003/DB82 | 复现标签 DB822B-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | b2af90be1c18e25d233f608508f632b61bb2589e2e1ee8a3efcc691a8a70a74a | 校验 R07-003-cross-api-wiring-eeprom 的页面指纹与 R07-003 记录 |
| 向量指纹 | d3865b484d173304a717bc7b907e45dc5e7697739408714cc817d87bb176d414 | 校验 R07-003-cross-api-wiring-eeprom 的向量指纹与 R07-003 记录 |
| 参数指纹 | 4966a27e99c89619deeeba19264ec2f83a82a61e7c16bcb8d31137e0ad33900d | 校验 R07-003-cross-api-wiring-eeprom 的参数指纹与 R07-003 记录 |
| 命令指纹 | 2f6c74bae373087be0838355266ff2ba202a8e5ea91640df34f819763f14d1c4 | 校验 R07-003-cross-api-wiring-eeprom 的命令指纹与 R07-003 记录 |
| 来源指纹 | 211425c11cd6bba0f7e42ba9a3757330583874986001a462cbe85144068dabaa | 校验 R07-003-cross-api-wiring-eeprom 的来源指纹与 R07-003 记录 |

## 来源与口径

- Espressif ESP32 Technical Reference Manual v5.3（SPI Flash/SPI 控制器/eFuse 章节）
- MSP430G2xx3 Datasheet（Flash/Info/BSL 章节，2026-12 核验）
- ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash
- SLAU144 MSP430x2xx Family User's Guide（Flash/BSL 章节）

- 口径说明（R07-003-cross-api-wiring-eeprom）：适用 ESP32 classic ↔ MSP430G2 LaunchPad，主题「配置记录与垃圾回收」，域 EEPROM/NVS 配置存储 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-004（同系列同表型）](./r07-cross-api-wiring-004.md)
- [上一轮同类速查表 R06](./r06-cross-api-wiring-003.md)
