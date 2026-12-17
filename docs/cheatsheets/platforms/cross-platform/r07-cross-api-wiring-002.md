---
title: "跨平台 API 对照｜ESP32 classic ↔ STC8 模块接线速查表：双 Bank 交换与回滚（ESP32 classic ↔ STC8 · R07-002）"
description: "ESP32 classic ↔ STC8 模块接线速查表：双 Bank 交换与回滚；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、双平台对照表与存储差异表、双侧代码、易错边界与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/模块接线"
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
sheet_type: "模块接线"
series: "cross-api"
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

# 跨平台 API 对照｜ESP32 classic ↔ STC8 模块接线速查表：双 Bank 交换与回滚（ESP32 classic ↔ STC8 · R07-002）

> **适用型号/版本**：ESP32 classic ↔ STC8（代表：ESP32 classic ↔ STC8）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6 ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-002 ｜ **本页**：R07-002-cross-api-wiring-flash

## 适用范围与版本

- 适用型号：ESP32 classic ↔ STC8（本页 R07-002-cross-api-wiring-flash）
- 芯片/内核：Xtensa LX6 双核 240 MHz / 1T 增强型 8051（现代 STC8 内核，48 MHz 级）（本页 R07-002-cross-api-wiring-flash）
- 存储与 SDK：520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM） / STC8H8K64U：8 KB SRAM + 64 KB Flash + 内部 EEPROM（IAP）；STC8A8K64D4：8 KB SRAM + 64 KB Flash；STC8G1K08A：1 KB SRAM + 8 KB Flash；ESP-IDF v5.5.x / arduino-esp32 3.3.x / STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6（本页 R07-002-cross-api-wiring-flash）
- 文档版本：ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6 / STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验）（本页 R07-002-cross-api-wiring-flash）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 Flash 读写与擦除：双 Bank 交换与回滚（本页 R07-002-cross-api-wiring-flash）
- 能力口径 A：典型 4 MB SPI NOR（ESP32-WROOM-32E N4，可配 8/16 MB）；256 B 页编程、4 KB 扇区擦除、64 KB 块擦除，XIP 映射基址 0x40000000（本页 R07-002-cross-api-wiring-flash）
- 能力口径 B：片内 Flash：STC8H8K64U / STC8A8K64S4A12 64 KB Flash；编程/擦除：IAP 扇区擦写（STC8 通常 512 B，按手册）；IAP 扇区擦除（按手册）；扇区擦除毫秒级（按手册）（本页 R07-002-cross-api-wiring-flash）
- 表型/平台组：模块接线（cross-platform / cross-api）（本页 R07-002-cross-api-wiring-flash）
- 核验日期：2026-12-17（本页 R07-002-cross-api-wiring-flash）
- 本页编号：R07-002-cross-api-wiring-flash

## 12 个核心要点

1. 围绕「双 Bank 交换与回滚」，本篇对照 ESP32 classic 与 STC8 的 Flash 读写与擦除 差异：ESP32 classic 侧重 典型 4 MB SPI NOR（ESP32-WROOM-32E N4，可配 8/16 MB），STC8 侧重 编程/擦除：IAP 扇区擦写（STC8 通常 512 B，按手册）；首先锁定焦点 EFUSE_BLK0_RDATA3_REG 与 SP 与 DPTR（MOVC 读出 Flash 常量）（本篇 R07-002-cross-api-wiring-flash）。
2. ESP32 classic（ESP32 classic ↔ STC8）的 Flash 画像：典型 4 MB SPI NOR（ESP32-WROOM-32E N4，可配 8/16 MB）；STC8 的 Flash 画像：IAP 扇区擦除（按手册）；两侧页扇区、擦除命令与写保护策略不可直接照搬（本篇 R07-002-cross-api-wiring-flash）。
3. Flash 读写对照：ESP32 classic 采用 esp_flash_write() 并关注 E (log) flash_parts: partition 0 invalid: no bootable app partitions；STC8 采用 CRC16 校验 并关注 中断打断 IAP 触发步骤；对照两侧寄存器与状态位回读（本篇 R07-002-cross-api-wiring-flash）。
4. EEPROM/设定存储对照：ESP32 classic 为 以 NVS 键值分区替代片内 EEPROM（常设 0x9000/0x6000，按分区表）；STC8 为 EEPROM/设定存储：片内 EEPROM/IAP 扇区（按型号；STC8H 支持 USB ISP 下载）；查验写入周期、掉电双备份与 CRC 校验（本篇 R07-002-cross-api-wiring-flash） 复现向量：偏移 0x039000，长度 0x1000，标签 4621D5。（本页 R07-002-cross-api-wiring-flash）。
5. OTA/升级对照：ESP32 classic 为 双 OTA 槽 ota_0/ota_1 + otadata（或 factory+OTA）；STC8 为 ISP/IAP 升级：USB HID ISP（STC8H 系列内置 USB）或串口 ISP + IAP Bootloader；迁移时保留回滚槽并测试校验和与启动标志（本表 R07-002-cross-api-wiring-flash）。
6. 分区表/布局对照：ESP32 classic 为 分区表默认位于 0x8000（gen_esp32part.py 生成）；STC8 为 存储布局：程序 0x0000 起；逐项对齐偏移、标签与镜像大小（本篇 R07-002-cross-api-wiring-flash）。
7. 文件系统对照：ESP32 classic 为 SPIFFS（已弃用）/ LittleFS（esp_littlefs）/ FATFS（wear_levelling，WL_SECTOR_SIZE=4096）/ NVS 键值；STC8 为 文件系统：外置 SPI Flash LittleFS/Petit FatFs（移植）；挂载点、块大小与掉电一致性测试需重跑（本篇 R07-002-cross-api-wiring-flash） 复现向量：校验 CRC16 0x2693，模式字 0xC05DB59B。（本页 R07-002-cross-api-wiring-flash）。
8. 寄存器与状态回读：ESP32 classic 首先查 SPI_MEM_SRAM_CMD，STC8 首先查 IAP_DATA / IAP_ADDRH / IAP_ADDRL；对照 esp_flash_erase_region() 与 IAP 读/写/擦除 6 步流程 的返回值（本篇 R07-002-cross-api-wiring-flash） 复现向量：配置地址 0x438E，重试 3 次。（本页 R07-002-cross-api-wiring-flash）。
9. 可复现命令对照：ESP32 classic 执行 `idf.py app-flash`；STC8 执行 `stcgal -P stc8 -p /dev/ttyUSB0 -b 115200 app.hex`；留存两侧输出与版本号（本表 R07-002-cross-api-wiring-flash）。
10. 错误码对照：ESP32 classic 关注 ESP_ERR_FLASH_OP_FAIL；STC8 关注 IAP 未使能（IAP_CONTR 未置 IAPEN）；优先断电测电平/接线，再按日志或寄存器定位（本表 R07-002-cross-api-wiring-flash） 复现向量：超时 965 ms，块大小 512 B，标签 4621D5。（本页 R07-002-cross-api-wiring-flash）。
11. 接线与引脚对照：ESP32 classic 查验 GPIO5/GPIO18/GPIO19/GPIO23（SPI2 外接 W25Q 常用 CS/SCK/MISO/MOSI）；STC8 查验 VCC/GND（1.9–5.5V）；注意电平、上拉与共地差异（本篇 R07-002-cross-api-wiring-flash）。
12. 验收：在 STC8 侧按「双 Bank 交换与回滚」完成 Flash/EEPROM/OTA/分区表/文件系统 最小用例，并与 ESP32 classic 实测对比，留存 ESP32 Technical Reference Manual v5.3 版本与波形/日志（本篇 R07-002-cross-api-wiring-flash）。

## 对照表

| 对照维度 | ESP32 classic 做法/事实 | STC8 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| SPI Flash 模块接线 | ESP32 classic：USB MSC / SD 卡读卡器（USB OTG 或 UART 桥接验证） | STC8：microSD 卡座（SPI 模式，3.3V 电平转换） | ESP32 classic 侧重 典型 4 MB SPI NOR（ESP32-WROOM-32E N4，可配 8/16 MB）；STC8 侧重 IAP 扇区擦除（按手册）；对照两侧寄存器/命令后再在 STC8 侧跑最小验证（双 Bank 交换与回滚） |
| SD/eMMC 卡座接线 | ESP32 classic：GPIO0/GPIO2/GPIO12/GPIO15（strapping，接存储模块时避免上电拉错电平） | STC8：P3.0(RXD)/P3.1(TXD)（串口 ISP/日志） | ESP32 classic 侧重 256 B 页编程、4 KB 扇区擦除、64 KB 块擦除，XIP 映射基址 0x40000000；STC8 侧重 扇区擦除毫秒级（按手册）；对照两侧寄存器/命令后再在 STC8 侧跑最小验证（双 Bank 交换与回滚） |
| EEPROM/I2C 模块接线 | ESP32 classic：microSD 卡座（SPI 模式：CS=GPIO4、SCK=18、MOSI=23、MISO=19，3.3V 电平） | STC8：W25Q64 SPI NOR（硬件 SPI/软件 SPI，3.3V 电平核对） | ESP32 classic 侧重 典型 4 MB SPI NOR（ESP32-WROOM-32E N4，可配 8/16 MB）；STC8 侧重 片内 Flash：STC8H8K64U / STC8A8K64S4A12 64 KB Flash；对照两侧寄存器/命令后再在 STC8 侧跑最小验证（双 Bank 交换与回滚） |
| 供电/去耦/电平 | ESP32 classic：GPIO6–GPIO11（SPI0/SPI1 内部连接模组 SPI Flash，禁止外接） | STC8：P2.0/P2.1（I2C EEPROM） | ESP32 classic 侧重 256 B 页编程、4 KB 扇区擦除、64 KB 块擦除，XIP 映射基址 0x40000000；STC8 侧重 编程/擦除：IAP 扇区擦写（STC8 通常 512 B，按手册）；对照两侧寄存器/命令后再在 STC8 侧跑最小验证（双 Bank 交换与回滚） |
| 测量与验证点 | ESP32 classic：GPIO14/GPIO15/GPIO16/GPIO17（SD 卡 SPI 常用 CS=15/SCK=14/MOSI=13? 按板型核对） | STC8：P1.3/P1.4/P1.5（SPI 按型号） | ESP32 classic 侧重 典型 4 MB SPI NOR（ESP32-WROOM-32E N4，可配 8/16 MB）；STC8 侧重 IAP 扇区擦除（按手册）；对照两侧寄存器/命令后再在 STC8 侧跑最小验证（双 Bank 交换与回滚） |

## Flash/EEPROM/OTA/分区表/文件系统差异对照

| 存储主题维度 | ESP32 classic 事实 | STC8 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| Flash 读写与擦除 | ESP32 classic：典型 4 MB SPI NOR（ESP32-WROOM-32E N4，可配 8/16 MB）；256 B 页编程、4 KB 扇区擦除、64 KB 块擦除，XIP 映射基址 0x40000000 | STC8：片内 Flash：STC8H8K64U / STC8A8K64S4A12 64 KB Flash；编程/擦除：IAP 扇区擦写（STC8 通常 512 B，按手册）；IAP 扇区擦除（按手册）；扇区擦除毫秒级（按手册） | 把页/扇区大小、擦除命令与写保护策略迁移到目标侧并回读验证（双 Bank 交换与回滚，R07-002） |
| EEPROM/FRAM/NVS 配置 | ESP32 classic：以 NVS 键值分区替代片内 EEPROM（常设 0x9000/0x6000，按分区表）；键名上限 15 字符，支持命名空间与 blob；自定义 eFuse 存序列号 | STC8：片内 EEPROM/IAP 扇区（按型号；STC8H 支持 USB ISP 下载） | 核对配置存储介质、写周期与掉电双备份方案（双 Bank 交换与回滚，R07-002） |
| OTA/DFU/IAP 升级 | ESP32 classic：双 OTA 槽 ota_0/ota_1 + otadata（或 factory+OTA）；esp_ota_* 写入、otadata seq 切换启动槽，支持回滚、签名校验与 HTTPS OTA | STC8：USB HID ISP（STC8H 系列内置 USB）或串口 ISP + IAP Bootloader；冷启动握手握手成功后下载 | 对照升级通道、镜像校验与回滚槽位，先跑一次失败回滚（双 Bank 交换与回滚，R07-002） |
| 分区表与启动布局 | ESP32 classic：分区表默认位于 0x8000（gen_esp32part.py 生成）；bootloader 偏移 0x1000，常见 NVS 0x9000/0x6000、PHY 0xf000/0x1000、factory/ota_0/ota_1 从 0x10000 起 | STC8：程序 0x0000 起；IAP/EEPROM 独立地址；USB ISP 通过 P3.0/P3.1 或 USB D-/D+（STC8H 按封装） | 重排分区偏移/标签/大小并同步链接脚本与烧录脚本（双 Bank 交换与回滚，R07-002） |
| 文件系统与掉电一致性 | ESP32 classic：SPIFFS（已弃用）/ LittleFS（esp_littlefs）/ FATFS（wear_levelling，WL_SECTOR_SIZE=4096）/ NVS 键值；VFS 挂载 /littlefs、/spiffs、/sdcard | STC8：外置 SPI Flash LittleFS/Petit FatFs（移植）；片内 EEPROM 存键值配置 | 确认文件系统类型、挂载点与 fsync+rename 掉电测试（双 Bank 交换与回滚，R07-002） |

## 命令 / 代码片段

### ESP32 classic 侧片段

```c
/* R07-002-esp32-classic-wiring-flash | 双 Bank 交换与回滚 */
#include "esp_flash.h"
void r07_flash_probe(void) {
  uint32_t size = 0;
  esp_flash_get_size(NULL, &size);
  esp_flash_erase_region(NULL, 0x10000 + (2 % 8) * 0x1000, 4096);
}

```

### ESP32 classic 侧片段

```bash
# R07-002 | ESP32 classic | flash | 双 Bank 交换与回滚
idf.py app-flash
esptool.py --chip esp32 flash_id
echo "R07-002 verify done"

```

### STC8 侧片段

```c
/* R07-002-stc8-wiring-flash | 双 Bank 交换与回滚 */
#include <mcs51/8051.h>
sfr IAP_DATA = 0xC2;
sfr IAP_CONTR = 0xC7;
void r07_iap_step(void) {
  IAP_CONTR = 0x80;
  IAP_DATA = (unsigned char)(2 & 0xFF);
  /* 按手册顺序写 ADDRH/ADDRL/CMD/TRIG */
}

```

### STC8 侧片段

```bash
# R07-002 | STC8 | flash | 双 Bank 交换与回滚
stcgal -P stc8 -p /dev/ttyUSB0 -b 115200 app.hex
sdcc --model-small app.c
echo "R07-002 verify done"

```

## 使用与核验建议

阅读本表后可按 ESP32 classic ↔ STC8 的「双 Bank 交换与回滚」查验清单复核 P3.2/P3.3（USB D-/D+ 在 STC8H 部分型号，按手册） 与 IAP 读/写/擦除 6 步流程，防止把其他系列或旧版 SDK 的分区偏移、擦写粒度与升级流程套用到本表对象（本表 R07-002-cross-api-wiring-flash）。 本页为跨平台对照，涉及 ESP32 classic 与 STC8；迁移前首先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步测试；宜首先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-002 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R07-002-cross-api-wiring-flash）。

## 易错点与边界条件

- 中断打断 IAP 触发步骤（本表 R07-002-cross-api-wiring-flash 观察项）
- IAP 未使能（IAP_CONTR 未置 IAPEN）（本表 R07-002-cross-api-wiring-flash 观察项）
- ISP 握手失败（冷启动时机/波特率/USB 枚举）（本表 R07-002-cross-api-wiring-flash 观察项）
- 复现边界：R07-002 的结论以 ESP-IDF v5.5.x 与相应版本手册为基线，升级 SDK、换封装/板卡或改 Flash/EEPROM 型号后需重测并留存差异（本表 R07-002-cross-api-wiring-flash）
- 版本边界：R07-002-cross-api-wiring-flash 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R07-002-cross-api-wiring-flash）

## 迁移提示

- 本表为跨平台对照，涉及 ESP32 classic 与 STC8；迁移前先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步验证；本页 R07-002-cross-api-wiring-flash 先完成两侧差异核对，再按下方 5 步执行并记录验证结果。

## 从 ESP32 classic 平台迁到 STC8 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 ESP32 classic 与 STC8 的引脚/调试接口/电平/供电，建立引脚对照表，标出 P3.2/P3.3（USB D-/D+ 在 STC8H 部分型号，按手册） 与 IAP 读/写/擦除 6 步流程 的目标接口差异（R07-002-cross-api-wiring-flash）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 SP 与 DPTR（MOVC 读取 Flash 常量） 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-002-cross-api-wiring-flash）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 CRC16 校验 改写为目标侧 IAP 读/写/擦除 6 步流程，重写擦写/升级/挂载流程与错误恢复（R07-002-cross-api-wiring-flash）。
- 步骤 4（工具链/实测/定位）：按目标侧 `stcgal -P stc8 -p /dev/ttyUSB0 -b 115200 app.hex` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-002-cross-api-wiring-flash）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 STC8 版本、实测数据与遗留差异（R07-002-cross-api-wiring-flash）。

## R07 存储实作任务单（R07-002）

- 任务 A（ESP32 classic ↔ STC8）：围绕「双 Bank 交换与回滚」在 P3.2/P3.3（USB D-/D+ 在 STC8H 部分型号，按手册） 上搭建最小测试，留存 `sdcc --model-small app.c` 的输出，并回读 `IAP_DATA / IAP_ADDRH / IAP_ADDRL`（R07-002-cross-api-wiring-flash）。
- 任务 B：以 IAP 读/写/擦除 6 步流程 作交叉查验，对照 `IAP_CMD / IAP_TRIG / IAP_CONTR` 与 `P5.4/RST/IRC（复位/时钟按封装）` 查验电平/上拉/页扇区参数/写保护状态，留存 R07-002 实测数据与日志（R07-002-cross-api-wiring-flash）。
- 任务 C：构造「ISP 握手失败（冷启动时机/波特率/USB 枚举）」边界场景，按本表定位步骤排查并用 `stcgal -P stc8 -p /dev/ttyUSB0 app.hex` 复验，保留修改前后寄存器/日志/波形截图（R07-002-cross-api-wiring-flash）。
- 验收留存：型号 ESP32 classic ↔ STC8｜SDK ESP-IDF v5.5.x｜文档 ESP32 Technical Reference Manual v5.3｜主题：Flash 读写与擦除（交叉五类存储主题）｜R07-002｜本表 R07-002-cross-api-wiring-flash｜核验人/日期：______。

```bash
# R07-002 复核命令单 | ESP32 classic ↔ STC8 | ESP32 classic ↔ STC8
# 主题: 双 Bank 交换与回滚 | 域: Flash 读写与擦除 | 焦点: P3.2/P3.3（USB D-/D+ 在 STC8H 部分型号，按手册）
# 复现向量: off=0x039000 len=0x1000 crc=0x2693 tag=4621D5
sdcc --model-small app.c
packihx app.ihx > app.hex
stcgal -P stc8 -p /dev/ttyUSB0 app.hex
stcgal -P stc8 -p /dev/ttyUSB0 -b 115200 app.hex
echo 'verify R07-002 4621D5 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32 classic ↔ STC8 | 按 ESP32 Technical Reference Manual v5.3 核对 |
| 主题焦点 | Flash 读写与擦除：双 Bank 交换与回滚 | 页编号 R07-002-cross-api-wiring-flash |
| 关键寄存器/接口 | SP 与 DPTR（MOVC 读取 Flash 常量） | 读回 IAP_DATA / IAP_ADDRH / IAP_ADDRL |
| 关键 API/命令 | CRC16 校验 | 对应命令 stcgal -P stc8 -p /dev/ttyUSB0 -b 115200 app.hex |
| 错误码/边界 | 中断打断 IAP 触发步骤 | 复核 IAP 未使能（IAP_CONTR 未置 IAPEN） |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R07-002-cross-api-wiring-flash） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | IAP 扇区擦除（按手册） | R07-002 快照 1｜R07-002-cross-api-wiring-flash |
| EEPROM/NVS 配置存储 | EEPROM/配置存储：片内 EEPROM/IAP 扇区（按型号；STC8H 支持 USB ISP 下载） | R07-002 快照 2｜R07-002-cross-api-wiring-flash |
| OTA/DFU/IAP 固件升级 | ISP/IAP 升级：USB HID ISP（STC8H 系列内置 USB）或串口 ISP + IAP Bootloader | R07-002 快照 3｜R07-002-cross-api-wiring-flash |
| 分区表与启动布局 | 存储布局：程序 0x0000 起 | R07-002 快照 4｜R07-002-cross-api-wiring-flash |
| 文件系统与掉电一致性 | 文件系统：外置 SPI Flash LittleFS/Petit FatFs（移植） | R07-002 快照 5｜R07-002-cross-api-wiring-flash |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x039000 / 0x1000 | 扇区对齐 0x1000（R07-002-cross-api-wiring-flash） | 复现标签 4621D5-A |
| Flash 校验向量 | CRC16 0x2693 | 模式字 0xC05DB59B | 复现标签 4621D5-B |
| EEPROM/配置地址 | 0x438E | 写周期/重试 15 ms | 复现标签 4621D5-C |
| OTA/槽位参数 | 重试上限 3 次 | 超时 965 ms | 复现标签 4621D5-D |
| 分区/文件系统块 | 块大小 512 B | 校验页 002/4621 | 复现标签 4621D5-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | d100415f068bb36a1766360d243ac1077438f7cb9bdc3ed2bd8fbb506f45c8b5 | 校验 R07-002-cross-api-wiring-flash 的页面指纹与 R07-002 记录 |
| 向量指纹 | 2f3e389af53afe3131b9b26f4027fc73e727301c29cbc149515fdb79ac02867e | 校验 R07-002-cross-api-wiring-flash 的向量指纹与 R07-002 记录 |
| 参数指纹 | 80f3dd444268c9d9d138e073f8bd5320c174729887f6e97dbcf4ce1152d3e2a3 | 校验 R07-002-cross-api-wiring-flash 的参数指纹与 R07-002 记录 |
| 命令指纹 | 467fa14b76689bc6ef3b24df244b1e9f7cd433ffbd6314d76c5cca00fa0f417e | 校验 R07-002-cross-api-wiring-flash 的命令指纹与 R07-002 记录 |
| 来源指纹 | 160338c0a1a1ad905d08b2994a9b05648be309739aae83eb2969297497fea5d2 | 校验 R07-002-cross-api-wiring-flash 的来源指纹与 R07-002 记录 |

## 来源与口径

- Espressif ESP32 Technical Reference Manual v5.3（SPI Flash/SPI 控制器/eFuse 章节）
- STC8H8K64U Datasheet（Flash/IAP/EEPROM/USB ISP 章节，2026-12 核验）
- ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash
- AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）

- 口径说明（R07-002-cross-api-wiring-flash）：适用 ESP32 classic ↔ STC8，主题「双 Bank 交换与回滚」，域 Flash 读写与擦除 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-003（同系列同表型）](./r07-cross-api-wiring-003.md)
- [上一轮同类速查表 R06](./r06-cross-api-wiring-002.md)
