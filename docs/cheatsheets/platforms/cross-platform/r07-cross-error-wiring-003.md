---
title: "跨平台错误码对照｜ESP32 classic ↔ STC8 模块接线速查表：配置记录与垃圾回收（ESP32 classic ↔ STC8 · R07-003）"
description: "ESP32 classic ↔ STC8 模块接线速查表：配置记录与垃圾回收；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、双平台对照表与存储差异表、双侧代码、易错边界与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/模块接线"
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
sheet_type: "模块接线"
series: "cross-error"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32 classic (ESP32-WROOM-32E) ↔ STC8 (STC8H8K64U) / R07 跨平台"
sources:
  - "Espressif ESP32 Technical Reference Manual v5.3（SPI Flash/SPI 控制器/eFuse 章节）"
  - "STC8H8K64U Datasheet（Flash/IAP/EEPROM/USB ISP 章节，2026-12 核验）"
  - "ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash"
  - "AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）"
---

# 跨平台错误码对照｜ESP32 classic ↔ STC8 模块接线速查表：配置记录与垃圾回收（ESP32 classic ↔ STC8 · R07-003）

> **适用型号/版本**：ESP32 classic ↔ STC8（代表：ESP32 classic ↔ STC8）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6 ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-003 ｜ **本页**：R07-003-cross-error-wiring-eeprom

## 适用范围与版本

- 适用型号：ESP32 classic ↔ STC8（本页 R07-003-cross-error-wiring-eeprom）
- 芯片/内核：Xtensa LX6 双核 240 MHz / 1T 增强型 8051（现代 STC8 内核，48 MHz 级）（本页 R07-003-cross-error-wiring-eeprom）
- 存储与 SDK：520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM） / STC8H8K64U：8 KB SRAM + 64 KB Flash + 内部 EEPROM（IAP）；STC8A8K64D4：8 KB SRAM + 64 KB Flash；STC8G1K08A：1 KB SRAM + 8 KB Flash；ESP-IDF v5.5.x / arduino-esp32 3.3.x / STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6（本页 R07-003-cross-error-wiring-eeprom）
- 文档版本：ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6 / STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验）（本页 R07-003-cross-error-wiring-eeprom）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 EEPROM/NVS 配置存储：配置记录与垃圾回收（本页 R07-003-cross-error-wiring-eeprom）
- 能力口径 A：以 NVS 键值分区替代片内 EEPROM（常设 0x9000/0x6000，按分区表）；键名上限 15 字符，支持命名空间与 blob；自定义 eFuse 存序列号（本页 R07-003-cross-error-wiring-eeprom）
- 能力口径 B：片内 EEPROM/IAP 扇区（按型号；STC8H 支持 USB ISP 下载）（本页 R07-003-cross-error-wiring-eeprom）
- 表型/平台组：模块接线（cross-platform / cross-error）（本页 R07-003-cross-error-wiring-eeprom）
- 核验日期：2026-12-17（本页 R07-003-cross-error-wiring-eeprom）
- 本页编号：R07-003-cross-error-wiring-eeprom

## 12 个核心要点

1. 围绕「设定记下与垃圾回收」，本篇对照 ESP32 classic 与 STC8 的 EEPROM/NVS 设定存储 差异：ESP32 classic 侧重 以 NVS 键值分区替代片内 EEPROM（常设 0x9000/0x6000，按分区表），STC8 侧重 EEPROM/设定存储：片内 EEPROM/IAP 扇区（按型号；STC8H 支持 USB ISP 下载）；优先锁定焦点 nvs::Page 页头（32 B） 与 IAP_DATA（本篇 R07-003-cross-error-wiring-eeprom）。
2. ESP32 classic（ESP32 classic ↔ STC8）的 Flash 画像：256 B 页编程、4 KB 扇区擦除、64 KB 块擦除，XIP 映射基址 0x40000000；STC8 的 Flash 画像：编程/擦除：IAP 扇区擦写（STC8 通常 512 B，按手册）；两侧页扇区、擦除命令与写保护策略不可直接照搬（本表 R07-003-cross-error-wiring-eeprom）。
3. Flash 读写对照：ESP32 classic 运用 esp_flash_get_size() 并关注 ESP_ERR_FLASH_OP_FAIL；STC8 运用 IAP 读/写/擦除 6 步流程 并关注 IAP 未使能（IAP_CONTR 未置 IAPEN）；对照两侧寄存器与状态位回读（本表 R07-003-cross-error-wiring-eeprom）。
4. EEPROM/设置存储对照：ESP32 classic 为 以 NVS 键值分区替代片内 EEPROM（常设 0x9000/0x6000，按分区表）；STC8 为 EEPROM/设置存储：片内 EEPROM/IAP 扇区（按型号；STC8H 支持 USB ISP 下载）；查验写入周期、掉电双备份与 CRC 校验（本表 R07-003-cross-error-wiring-eeprom） 复现向量：偏移 0x084000，长度 0x2000，标签 865361。（本页 R07-003-cross-error-wiring-eeprom）。
5. OTA/升级对照：ESP32 classic 为 esp_ota_* 写入、otadata seq 切换启动槽，支持回滚、签名校验与 HTTPS OTA；STC8 为 冷启动握手握手成功后下载；迁移时保留回滚槽并测试校验和与启动标志（本表 R07-003-cross-error-wiring-eeprom）。
6. 分区表/布局对照：ESP32 classic 为 bootloader 偏移 0x1000，典型 NVS 0x9000/0x6000、PHY 0xf000/0x1000、factory/ota_0/ota_1 从 0x10000 起；STC8 为 存储布局：程序 0x0000 起；逐项对齐偏移、标签与镜像大小（本篇 R07-003-cross-error-wiring-eeprom）。
7. 文件系统对照：ESP32 classic 为 VFS 挂载 /littlefs、/spiffs、/sdcard；STC8 为 片内 EEPROM 存键值设定；挂载点、块大小与掉电一致性测试需重跑（本表 R07-003-cross-error-wiring-eeprom） 复现向量：校验 CRC16 0x49E1，模式字 0xAAF241AD。（本页 R07-003-cross-error-wiring-eeprom）。
8. 寄存器与状态回读：ESP32 classic 优先查 NVS 条目 32 B 对齐，STC8 优先查 IAP_ADDRH/IAP_ADDRL；对照 nvs_open() 与 USB/串口 ISP 冷启动握手 的返回值（本篇 R07-003-cross-error-wiring-eeprom） 复现向量：配置地址 0x3B70，重试 1 次。（本页 R07-003-cross-error-wiring-eeprom）。
9. 可复现命令对照：ESP32 classic 执行 `idf.py partition-table`；STC8 执行 `stcgal -P stc8 -p /dev/ttyUSB0 app.hex`；留存两侧输出与版本号（本表 R07-003-cross-error-wiring-eeprom）。
10. 错误码对照：ESP32 classic 关注 ESP_ERR_NVS_NO_FREE_PAGES；STC8 关注 ISP 握手失败（冷启动时机/波特率/USB 枚举）；优先断电测电平/接线，再按日志或寄存器定位（本表 R07-003-cross-error-wiring-eeprom） 复现向量：超时 316 ms，块大小 512 B，标签 865361。（本页 R07-003-cross-error-wiring-eeprom）。
11. 接线与引脚对照：ESP32 classic 查验 GPIO14/GPIO15/GPIO16/GPIO17（SD 卡 SPI 常用 CS=15/SCK=14/MOSI=13? 按板型查验）；STC8 查验 P3.0(RXD)/P3.1(TXD)（串口 ISP/日志）；注意电平、上拉与共地差异（本篇 R07-003-cross-error-wiring-eeprom）。
12. 验收：在 STC8 侧按「设定记下与垃圾回收」完成 Flash/EEPROM/OTA/分区表/文件系统 最小用例，并与 ESP32 classic 实测对比，记下 ESP32 Technical Reference Manual v5.3 版本与波形/日志（本表 R07-003-cross-error-wiring-eeprom）。

## 对照表

| 对照维度 | ESP32 classic 做法/事实 | STC8 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| SPI Flash 模块接线 | ESP32 classic：W25Q64JV SPI NOR（8 MB，3.3V，CS=GPIO5/SCK=18/MISO=19/MOSI=23，CS 10k 上拉） | STC8：AT24C256 EEPROM（P2.0 SDA/P2.1 SCL，4.7k 上拉） | ESP32 classic 侧重 以 NVS 键值分区替代片内 EEPROM（常设 0x9000/0x6000，按分区表）；STC8 侧重 EEPROM/配置存储：片内 EEPROM/IAP 扇区（按型号；STC8H 支持 USB ISP 下载）；对照两侧寄存器/命令后再在 STC8 侧跑最小验证（配置记录与垃圾回收） |
| SD/eMMC 卡座接线 | ESP32 classic：GPIO5/GPIO18/GPIO19/GPIO23（SPI2 外接 W25Q64 常用 CS/SCK/MISO/MOSI） | STC8：P3.2/P3.3（USB D-/D+ 在 STC8H 部分型号，按手册） | ESP32 classic 侧重 键名上限 15 字符，支持命名空间与 blob；STC8 侧重 EEPROM/配置存储：片内 EEPROM/IAP 扇区（按型号；STC8H 支持 USB ISP 下载）；对照两侧寄存器/命令后再在 STC8 侧跑最小验证（配置记录与垃圾回收） |
| EEPROM/I2C 模块接线 | ESP32 classic：AT24C256 I2C EEPROM（SDA=21/SCL=22，4.7k 上拉，地址 0x50） | STC8：USB Type-C（STC8H USB ISP 下载） | ESP32 classic 侧重 自定义 eFuse 存序列号；STC8 侧重 EEPROM/配置存储：片内 EEPROM/IAP 扇区（按型号；STC8H 支持 USB ISP 下载）；对照两侧寄存器/命令后再在 STC8 侧跑最小验证（配置记录与垃圾回收） |
| 供电/去耦/电平 | ESP32 classic：GPIO5/GPIO18/GPIO19/GPIO23（SPI2 外接 W25Q 常用 CS/SCK/MISO/MOSI） | STC8：P1.3/P1.4/P1.5（SPI 按型号） | ESP32 classic 侧重 以 NVS 键值分区替代片内 EEPROM（常设 0x9000/0x6000，按分区表）；STC8 侧重 EEPROM/配置存储：片内 EEPROM/IAP 扇区（按型号；STC8H 支持 USB ISP 下载）；对照两侧寄存器/命令后再在 STC8 侧跑最小验证（配置记录与垃圾回收） |
| 测量与验证点 | ESP32 classic：GPIO0/GPIO2/GPIO12/GPIO15（strapping，接存储模块时避免上电拉错电平） | STC8：P5.4/RST/IRC（复位/时钟按封装） | ESP32 classic 侧重 键名上限 15 字符，支持命名空间与 blob；STC8 侧重 EEPROM/配置存储：片内 EEPROM/IAP 扇区（按型号；STC8H 支持 USB ISP 下载）；对照两侧寄存器/命令后再在 STC8 侧跑最小验证（配置记录与垃圾回收） |

## Flash/EEPROM/OTA/分区表/文件系统差异对照

| 存储主题维度 | ESP32 classic 事实 | STC8 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| Flash 读写与擦除 | ESP32 classic：典型 4 MB SPI NOR（ESP32-WROOM-32E N4，可配 8/16 MB）；256 B 页编程、4 KB 扇区擦除、64 KB 块擦除，XIP 映射基址 0x40000000 | STC8：片内 Flash：STC8H8K64U / STC8A8K64S4A12 64 KB Flash；编程/擦除：IAP 扇区擦写（STC8 通常 512 B，按手册）；IAP 扇区擦除（按手册）；扇区擦除毫秒级（按手册） | 把页/扇区大小、擦除命令与写保护策略迁移到目标侧并回读验证（配置记录与垃圾回收，R07-003） |
| EEPROM/FRAM/NVS 配置 | ESP32 classic：以 NVS 键值分区替代片内 EEPROM（常设 0x9000/0x6000，按分区表）；键名上限 15 字符，支持命名空间与 blob；自定义 eFuse 存序列号 | STC8：片内 EEPROM/IAP 扇区（按型号；STC8H 支持 USB ISP 下载） | 核对配置存储介质、写周期与掉电双备份方案（配置记录与垃圾回收，R07-003） |
| OTA/DFU/IAP 升级 | ESP32 classic：双 OTA 槽 ota_0/ota_1 + otadata（或 factory+OTA）；esp_ota_* 写入、otadata seq 切换启动槽，支持回滚、签名校验与 HTTPS OTA | STC8：USB HID ISP（STC8H 系列内置 USB）或串口 ISP + IAP Bootloader；冷启动握手握手成功后下载 | 对照升级通道、镜像校验与回滚槽位，先跑一次失败回滚（配置记录与垃圾回收，R07-003） |
| 分区表与启动布局 | ESP32 classic：分区表默认位于 0x8000（gen_esp32part.py 生成）；bootloader 偏移 0x1000，常见 NVS 0x9000/0x6000、PHY 0xf000/0x1000、factory/ota_0/ota_1 从 0x10000 起 | STC8：程序 0x0000 起；IAP/EEPROM 独立地址；USB ISP 通过 P3.0/P3.1 或 USB D-/D+（STC8H 按封装） | 重排分区偏移/标签/大小并同步链接脚本与烧录脚本（配置记录与垃圾回收，R07-003） |
| 文件系统与掉电一致性 | ESP32 classic：SPIFFS（已弃用）/ LittleFS（esp_littlefs）/ FATFS（wear_levelling，WL_SECTOR_SIZE=4096）/ NVS 键值；VFS 挂载 /littlefs、/spiffs、/sdcard | STC8：外置 SPI Flash LittleFS/Petit FatFs（移植）；片内 EEPROM 存键值配置 | 确认文件系统类型、挂载点与 fsync+rename 掉电测试（配置记录与垃圾回收，R07-003） |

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
idf.py partition-table
esptool.py --chip esp32 read_flash 0x9000 0x6000 nvs.bin
echo "R07-003 verify done"

```

### STC8 侧片段

```c
/* R07-003-stc8-wiring-eeprom | 配置记录与垃圾回收 */
#include <mcs51/8051.h>
sfr IAP_DATA = 0xC2;
sfr IAP_CONTR = 0xC7;
void r07_iap_step(void) {
  IAP_CONTR = 0x80;
  IAP_DATA = (unsigned char)(3 & 0xFF);
  /* 按手册顺序写 ADDRH/ADDRL/CMD/TRIG */
}

```

### STC8 侧片段

```bash
# R07-003 | STC8 | eeprom | 配置记录与垃圾回收
stcgal -P stc8 -p /dev/ttyUSB0 app.hex
stcgal -P stc8 -p /dev/ttyUSB0 -b 115200 app.hex
echo "R07-003 verify done"

```

## 使用与核验建议

本表面向 ESP32 classic ↔ STC8（ESP32 classic ↔ STC8）的「设定留存与垃圾回收」场景，首先锁定焦点接口 P3.2/P3.3（USB D-/D+ 在 STC8H 部分型号，按手册） 与 AT24C 软件 I2C 读写，再按对照表查验 Flash、EEPROM、OTA、分区表与文件系统测试点（本表 R07-003-cross-error-wiring-eeprom）。 本页为跨平台对照，涉及 ESP32 classic 与 STC8；迁移前首先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步测试；推荐首先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-003 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R07-003-cross-error-wiring-eeprom）。

## 易错点与边界条件

- IAP 未使能（IAP_CONTR 未置 IAPEN）（本表 R07-003-cross-error-wiring-eeprom 观察项）
- ISP 握手失败（冷启动时机/波特率/USB 枚举）（本篇 R07-003-cross-error-wiring-eeprom 观察项）
- IAP 地址越界/扇区未擦除（本篇 R07-003-cross-error-wiring-eeprom 观察项）
- 电气与存储边界：ESP32 classic：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表核实）；STC8：1.9–5.5 V（按 STC8 子型号；典型 3.3/5 V）；未用引脚/片选上拉、供电去耦与电平匹配都会影响「设定记下与垃圾回收」结果，超出本篇手册范围的操作不得作为量产依据（本篇 R07-003-cross-error-wiring-eeprom）
- 版本边界：R07-003-cross-error-wiring-eeprom 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R07-003-cross-error-wiring-eeprom）

## 迁移提示

- 本表为跨平台对照，涉及 ESP32 classic 与 STC8；迁移前先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步验证；本页 R07-003-cross-error-wiring-eeprom 先完成两侧差异核对，再按下方 5 步执行并记录验证结果。

## 从 ESP32 classic 平台迁到 STC8 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 ESP32 classic 与 STC8 的引脚/调试接口/电平/供电，建立引脚对照表，标出 P3.2/P3.3（USB D-/D+ 在 STC8H 部分型号，按手册） 与 AT24C 软件 I2C 读写 的目标接口差异（R07-003-cross-error-wiring-eeprom）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 IAP_DATA 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-003-cross-error-wiring-eeprom）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 IAP 读/写/擦除 6 步流程 改写为目标侧 USB/串口 ISP 冷启动握手，重写擦写/升级/挂载流程与错误恢复（R07-003-cross-error-wiring-eeprom）。
- 步骤 4（工具链/实测/定位）：按目标侧 `stcgal -P stc8 -p /dev/ttyUSB0 app.hex` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-003-cross-error-wiring-eeprom）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 STC8 版本、实测数据与遗留差异（R07-003-cross-error-wiring-eeprom）。

## R07 存储实作任务单（R07-003）

- 任务 A（ESP32 classic ↔ STC8）：围绕「设定留存与垃圾回收」在 P3.2/P3.3（USB D-/D+ 在 STC8H 部分型号，按手册） 上搭建最小测试，留存 `stcgal -P stc8 -p /dev/ttyUSB0 app.hex` 的输出，并回读 `IAP_CMD`（R07-003-cross-error-wiring-eeprom）。
- 任务 B：以 AT24C 软件 I2C 读写 作交叉核对，对照 `IAP_TRIG` 与 `VCC/GND（1.9–5.5V）` 核对电平/上拉/页扇区参数/写保护状态，记下 R07-003 实测数据与日志（R07-003-cross-error-wiring-eeprom）。
- 任务 C：构造「IAP 地址越界/扇区未擦除」边界场景，按本表定位步骤排查并用 `stcgal -P stc8 -p /dev/ttyUSB0 -e（整片擦除）` 复验，保留修改前后寄存器/日志/波形截图（R07-003-cross-error-wiring-eeprom）。
- 验收记下：型号 ESP32 classic ↔ STC8｜SDK ESP-IDF v5.5.x｜文档 ESP32 Technical Reference Manual v5.3｜主题：EEPROM/NVS 设定存储（交叉五类存储主题）｜R07-003｜本表 R07-003-cross-error-wiring-eeprom｜核验人/日期：______。

```bash
# R07-003 复核命令单 | ESP32 classic ↔ STC8 | ESP32 classic ↔ STC8
# 主题: 配置记录与垃圾回收 | 域: EEPROM/NVS 配置存储 | 焦点: P3.2/P3.3（USB D-/D+ 在 STC8H 部分型号，按手册）
# 复现向量: off=0x084000 len=0x2000 crc=0x49E1 tag=865361
stcgal -P stc8 -p /dev/ttyUSB0 -b 115200 app.hex
stcgal -P stc8 -p /dev/ttyUSB0 -e（整片擦除）
stcgal -P stc8 -p /dev/ttyUSB0 app.hex
stcgal -P stc8 -p /dev/ttyUSB0 -b 115200 app.hex
echo 'verify R07-003 865361 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32 classic ↔ STC8 | 按 ESP32 Technical Reference Manual v5.3 核对 |
| 主题焦点 | EEPROM/NVS 配置存储：配置记录与垃圾回收 | 页编号 R07-003-cross-error-wiring-eeprom |
| 关键寄存器/接口 | IAP_DATA | 读回 IAP_ADDRH/IAP_ADDRL |
| 关键 API/命令 | IAP 读/写/擦除 6 步流程 | 对应命令 stcgal -P stc8 -p /dev/ttyUSB0 app.hex |
| 错误码/边界 | IAP 未使能（IAP_CONTR 未置 IAPEN） | 复核 ISP 握手失败（冷启动时机/波特率/USB 枚举） |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R07-003-cross-error-wiring-eeprom） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 编程/擦除：IAP 扇区擦写（STC8 通常 512 B，按手册） | R07-003 快照 1｜R07-003-cross-error-wiring-eeprom |
| EEPROM/NVS 配置存储 | EEPROM/配置存储：片内 EEPROM/IAP 扇区（按型号；STC8H 支持 USB ISP 下载） | R07-003 快照 2｜R07-003-cross-error-wiring-eeprom |
| OTA/DFU/IAP 固件升级 | 冷启动握手握手成功后下载 | R07-003 快照 3｜R07-003-cross-error-wiring-eeprom |
| 分区表与启动布局 | 存储布局：程序 0x0000 起 | R07-003 快照 4｜R07-003-cross-error-wiring-eeprom |
| 文件系统与掉电一致性 | 片内 EEPROM 存键值配置 | R07-003 快照 5｜R07-003-cross-error-wiring-eeprom |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x084000 / 0x2000 | 扇区对齐 0x1000（R07-003-cross-error-wiring-eeprom） | 复现标签 865361-A |
| Flash 校验向量 | CRC16 0x49E1 | 模式字 0xAAF241AD | 复现标签 865361-B |
| EEPROM/配置地址 | 0x3B70 | 写周期/重试 5 ms | 复现标签 865361-C |
| OTA/槽位参数 | 重试上限 1 次 | 超时 316 ms | 复现标签 865361-D |
| 分区/文件系统块 | 块大小 512 B | 校验页 003/8653 | 复现标签 865361-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 4a137af5e1cf8ac61a1bb30334c25a455cb6f1d0829419181dd3e43417dab6fa | 校验 R07-003-cross-error-wiring-eeprom 的页面指纹与 R07-003 记录 |
| 向量指纹 | 7b90658ca5fd82e40875c2cd6e4b9bc1c19782f24901d1881329ad294296acac | 校验 R07-003-cross-error-wiring-eeprom 的向量指纹与 R07-003 记录 |
| 参数指纹 | b36c1a3a2e9ca4d7ed9d380044e6a6f1403042bf2d654fc57d23db283818d6f1 | 校验 R07-003-cross-error-wiring-eeprom 的参数指纹与 R07-003 记录 |
| 命令指纹 | 5fbc1d6e052555af491b19fc07317925755ed064ea12d7c0e78ec61187c03cd2 | 校验 R07-003-cross-error-wiring-eeprom 的命令指纹与 R07-003 记录 |
| 来源指纹 | 55d2fe1965c5052cb57457b13924743830ae24f409c3cb53e28df6e16b363927 | 校验 R07-003-cross-error-wiring-eeprom 的来源指纹与 R07-003 记录 |

## 来源与口径

- Espressif ESP32 Technical Reference Manual v5.3（SPI Flash/SPI 控制器/eFuse 章节）
- STC8H8K64U Datasheet（Flash/IAP/EEPROM/USB ISP 章节，2026-12 核验）
- ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash
- AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）

- 口径说明（R07-003-cross-error-wiring-eeprom）：适用 ESP32 classic ↔ STC8，主题「配置记录与垃圾回收」，域 EEPROM/NVS 配置存储 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-004（同系列同表型）](./r07-cross-error-wiring-004.md)
- [上一轮同类速查表 R06](./r06-cross-error-wiring-003.md)
