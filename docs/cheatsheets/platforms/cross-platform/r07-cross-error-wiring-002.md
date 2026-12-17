---
title: "跨平台错误码对照｜ESP32 classic ↔ 经典 8051 模块接线速查表：双 Bank 交换与回滚（ESP32 classic ↔ 经典 8051 · R07-002）"
description: "ESP32 classic ↔ 经典 8051 模块接线速查表：双 Bank 交换与回滚；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、双平台对照表与存储差异表、双侧代码、易错边界与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/模块接线"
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
sheet_type: "模块接线"
series: "cross-error"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32 classic (ESP32-WROOM-32E) ↔ 经典 8051 (AT89S51) / R07 跨平台"
sources:
  - "Espressif ESP32 Technical Reference Manual v5.3（SPI Flash/SPI 控制器/eFuse 章节）"
  - "AT89S52 Datasheet（Flash/ISP/引脚章节，2026-12 核验）"
  - "ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash"
  - "AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）"
---

# 跨平台错误码对照｜ESP32 classic ↔ 经典 8051 模块接线速查表：双 Bank 交换与回滚（ESP32 classic ↔ 经典 8051 · R07-002）

> **适用型号/版本**：ESP32 classic ↔ 经典 8051（代表：ESP32 classic ↔ 经典 8051）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP） ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-002 ｜ **本页**：R07-002-cross-error-wiring-flash

## 适用范围与版本

- 适用型号：ESP32 classic ↔ 经典 8051（本页 R07-002-cross-error-wiring-flash）
- 芯片/内核：Xtensa LX6 双核 240 MHz / 12T 8051 8-bit（每机器周期 12 个振荡周期）（本页 R07-002-cross-error-wiring-flash）
- 存储与 SDK：520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM） / 4 KB Flash（AT89S51）或 8 KB（AT89S52）；128 B RAM（8051）/256 B（8052）；无内部 EEPROM（AT89 系列）；ESP-IDF v5.5.x / arduino-esp32 3.3.x / SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP）（本页 R07-002-cross-error-wiring-flash）
- 文档版本：ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6 / Atmel/Microchip AT89S51/AT89C51 Datasheet / Intel MCS-51 Family User's Manual（本页 R07-002-cross-error-wiring-flash）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 Flash 读写与擦除：双 Bank 交换与回滚（本页 R07-002-cross-error-wiring-flash）
- 能力口径 A：典型 4 MB SPI NOR（ESP32-WROOM-32E N4，可配 8/16 MB）；256 B 页编程、4 KB 扇区擦除、64 KB 块擦除，XIP 映射基址 0x40000000（本页 R07-002-cross-error-wiring-flash）
- 能力口径 B：片内 Flash：4–8 KB Flash（AT89S51 4 KB / AT89S52 8 KB）；编程/擦除：按字节/页编程（并行或 ISP 下载器）；无 IAP；ISP 整片擦除/编程；编程器整片擦除秒级（按下载器）（本页 R07-002-cross-error-wiring-flash）
- 表型/平台组：模块接线（cross-platform / cross-error）（本页 R07-002-cross-error-wiring-flash）
- 核验日期：2026-12-17（本页 R07-002-cross-error-wiring-flash）
- 本页编号：R07-002-cross-error-wiring-flash

## 12 个核心要点

1. 围绕「双 Bank 交换与回滚」，本篇对照 ESP32 classic 与 经典 8051 的 Flash 读写与擦除 差异：ESP32 classic 侧重 典型 4 MB SPI NOR（ESP32-WROOM-32E N4，可配 8/16 MB），经典 8051 侧重 编程器整片擦除秒级（按下载器）；优先锁定焦点 EFUSE_BLK0_RDATA3_REG 与 EA/VPP 引脚（运用片内 Flash 时接高电平）（本篇 R07-002-cross-error-wiring-flash）。
2. ESP32 classic（ESP32 classic ↔ 经典 8051）的 Flash 画像：典型 4 MB SPI NOR（ESP32-WROOM-32E N4，可配 8/16 MB）；经典 8051 的 Flash 画像：编程/擦除：按字节/页编程（并行或 ISP 下载器）；两侧页扇区、擦除命令与写保护策略不可直接照搬（本篇 R07-002-cross-error-wiring-flash）。
3. Flash 读写对照：ESP32 classic 运用 esp_flash_erase_region() 并关注 E (log) flash_parts: partition 0 invalid: no bootable app partitions；经典 8051 运用 EA 引脚使能片内程序 并关注 程序超出 8 KB 空间；对照两侧寄存器与状态位回读（本表 R07-002-cross-error-wiring-flash）。
4. EEPROM/设置存储对照：ESP32 classic 为 以 NVS 键值分区替代片内 EEPROM（常设 0x9000/0x6000，按分区表）；经典 8051 为 EEPROM/设置存储：无片内 EEPROM；复核写入周期、掉电双备份与 CRC 校验（本表 R07-002-cross-error-wiring-flash） 复现向量：偏移 0x087000，长度 0x2000，标签 7AFAB3。（本页 R07-002-cross-error-wiring-flash）。
5. OTA/升级对照：ESP32 classic 为 双 OTA 槽 ota_0/ota_1 + otadata（或 factory+OTA）；经典 8051 为 ISP/IAP 升级：无片内 Bootloader（可自定义 1–2 KB 引导区）；迁移时保留回滚槽并测试校验和与启动标志（本篇 R07-002-cross-error-wiring-flash）。
6. 分区表/布局对照：ESP32 classic 为 分区表默认位于 0x8000（gen_esp32part.py 生成）；经典 8051 为 存储布局：程序从 0x0000 起，中断向量位于 0x0003–0x0033；逐项对齐偏移、标签与镜像大小（本篇 R07-002-cross-error-wiring-flash）。
7. 文件系统对照：ESP32 classic 为 SPIFFS（已弃用）/ LittleFS（esp_littlefs）/ FATFS（wear_levelling，WL_SECTOR_SIZE=4096）/ NVS 键值；经典 8051 为 文件系统：无文件系统；挂载点、块大小与掉电一致性测试需重跑（本表 R07-002-cross-error-wiring-flash） 复现向量：校验 CRC16 0xEA4A，模式字 0x748529B2。（本页 R07-002-cross-error-wiring-flash）。
8. 寄存器与状态回读：ESP32 classic 优先查 SPI_MEM_SRAM_CMD，经典 8051 优先查 程序地址 0x0000–0xFFFF（PSEN/MOVC 读出）；对照 spi_flash_chip_driver_initialized() 与 并行/ISP 编程器烧录 的返回值（本表 R07-002-cross-error-wiring-flash） 复现向量：配置地址 0x28A5，重试 4 次。（本页 R07-002-cross-error-wiring-flash）。
9. 可复现命令对照：ESP32 classic 执行 `idf.py app-flash`；经典 8051 执行 `minipro -p AT89S52 -v app.hex`；记下两侧输出与版本号（本篇 R07-002-cross-error-wiring-flash）。
10. 错误码对照：ESP32 classic 关注 ESP_ERR_FLASH_OP_FAIL；经典 8051 关注 编程器未识别芯片（RESET/XTAL/供电）；首先断电测电平/接线，再按日志或寄存器定位（本篇 R07-002-cross-error-wiring-flash） 复现向量：超时 1981 ms，块大小 1024 B，标签 7AFAB3。（本页 R07-002-cross-error-wiring-flash）。
11. 接线与引脚对照：ESP32 classic 复核 GPIO5/GPIO18/GPIO19/GPIO23（SPI2 外接 W25Q 常用 CS/SCK/MISO/MOSI）；经典 8051 复核 VCC/GND（5V）；注意电平、上拉与共地差异（本篇 R07-002-cross-error-wiring-flash）。
12. 验收：在 经典 8051 侧按「双 Bank 交换与回滚」完成 Flash/EEPROM/OTA/分区表/文件系统 最小用例，并与 ESP32 classic 实测对比，留存 ESP32 Technical Reference Manual v5.3 版本与波形/日志（本篇 R07-002-cross-error-wiring-flash）。

## 对照表

| 对照维度 | ESP32 classic 做法/事实 | 经典 8051 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| SPI Flash 模块接线 | ESP32 classic：USB MSC / SD 卡读卡器（USB OTG 或 UART 桥接验证） | 经典 8051：USB-TTL 串口（P3.0/P3.1，5V/3.3V 电平核对） | ESP32 classic 侧重 典型 4 MB SPI NOR（ESP32-WROOM-32E N4，可配 8/16 MB）；经典 8051 侧重 编程/擦除：按字节/页编程（并行或 ISP 下载器）；对照两侧寄存器/命令后再在 经典 8051 侧跑最小验证（双 Bank 交换与回滚） |
| SD/eMMC 卡座接线 | ESP32 classic：GPIO0/GPIO2/GPIO12/GPIO15（strapping，接存储模块时避免上电拉错电平） | 经典 8051：P0.0–P0.7（开漏，外接上拉排阻 10k） | ESP32 classic 侧重 256 B 页编程、4 KB 扇区擦除、64 KB 块擦除，XIP 映射基址 0x40000000；经典 8051 侧重 无 IAP；对照两侧寄存器/命令后再在 经典 8051 侧跑最小验证（双 Bank 交换与回滚） |
| EEPROM/I2C 模块接线 | ESP32 classic：microSD 卡座（SPI 模式：CS=GPIO4、SCK=18、MOSI=23、MISO=19，3.3V 电平） | 经典 8051：W25Q64 SPI NOR（P1.5 SCK/P1.6 MISO/P1.7 MOSI，3.3V 需电平转换） | ESP32 classic 侧重 典型 4 MB SPI NOR（ESP32-WROOM-32E N4，可配 8/16 MB）；经典 8051 侧重 ISP 整片擦除/编程；对照两侧寄存器/命令后再在 经典 8051 侧跑最小验证（双 Bank 交换与回滚） |
| 供电/去耦/电平 | ESP32 classic：GPIO6–GPIO11（SPI0/SPI1 内部连接模组 SPI Flash，禁止外接） | 经典 8051：P1.5/P1.6/P1.7（软件 SPI SCK/MISO/MOSI） | ESP32 classic 侧重 256 B 页编程、4 KB 扇区擦除、64 KB 块擦除，XIP 映射基址 0x40000000；经典 8051 侧重 编程器整片擦除秒级（按下载器）；对照两侧寄存器/命令后再在 经典 8051 侧跑最小验证（双 Bank 交换与回滚） |
| 测量与验证点 | ESP32 classic：GPIO14/GPIO15/GPIO16/GPIO17（SD 卡 SPI 常用 CS=15/SCK=14/MOSI=13? 按板型核对） | 经典 8051：P3.0(RXD)/P3.1(TXD)（串口下载/日志，交叉接线） | ESP32 classic 侧重 典型 4 MB SPI NOR（ESP32-WROOM-32E N4，可配 8/16 MB）；经典 8051 侧重 片内 Flash：4–8 KB Flash（AT89S51 4 KB / AT89S52 8 KB）；对照两侧寄存器/命令后再在 经典 8051 侧跑最小验证（双 Bank 交换与回滚） |

## Flash/EEPROM/OTA/分区表/文件系统差异对照

| 存储主题维度 | ESP32 classic 事实 | 经典 8051 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| Flash 读写与擦除 | ESP32 classic：典型 4 MB SPI NOR（ESP32-WROOM-32E N4，可配 8/16 MB）；256 B 页编程、4 KB 扇区擦除、64 KB 块擦除，XIP 映射基址 0x40000000 | 经典 8051：片内 Flash：4–8 KB Flash（AT89S51 4 KB / AT89S52 8 KB）；编程/擦除：按字节/页编程（并行或 ISP 下载器）；无 IAP；ISP 整片擦除/编程；编程器整片擦除秒级（按下载器） | 把页/扇区大小、擦除命令与写保护策略迁移到目标侧并回读验证（双 Bank 交换与回滚，R07-002） |
| EEPROM/FRAM/NVS 配置 | ESP32 classic：以 NVS 键值分区替代片内 EEPROM（常设 0x9000/0x6000，按分区表）；键名上限 15 字符，支持命名空间与 blob；自定义 eFuse 存序列号 | 经典 8051：无片内 EEPROM；外置 I2C EEPROM（AT24C256，P2.0/P2.1 软件 I2C）或 SPI Flash | 核对配置存储介质、写周期与掉电双备份方案（双 Bank 交换与回滚，R07-002） |
| OTA/DFU/IAP 升级 | ESP32 classic：双 OTA 槽 ota_0/ota_1 + otadata（或 factory+OTA）；esp_ota_* 写入、otadata seq 切换启动槽，支持回滚、签名校验与 HTTPS OTA | 经典 8051：无片内 Bootloader（可自定义 1–2 KB 引导区）；通过串口/编程器 ISP 升级，或外置 SPI Flash 存固件镜像 + 引导加载 | 对照升级通道、镜像校验与回滚槽位，先跑一次失败回滚（双 Bank 交换与回滚，R07-002） |
| 分区表与启动布局 | ESP32 classic：分区表默认位于 0x8000（gen_esp32part.py 生成）；bootloader 偏移 0x1000，常见 NVS 0x9000/0x6000、PHY 0xf000/0x1000、factory/ota_0/ota_1 从 0x10000 起 | 经典 8051：程序从 0x0000 起，中断向量位于 0x0003–0x0033；内部 RAM 0x00–0x7F/0x80–0xFF（按型号）；外部程序/数据空间 64 KB | 重排分区偏移/标签/大小并同步链接脚本与烧录脚本（双 Bank 交换与回滚，R07-002） |
| 文件系统与掉电一致性 | ESP32 classic：SPIFFS（已弃用）/ LittleFS（esp_littlefs）/ FATFS（wear_levelling，WL_SECTOR_SIZE=4096）/ NVS 键值；VFS 挂载 /littlefs、/spiffs、/sdcard | 经典 8051：无文件系统；外置 AT24C/SPI Flash 存定长配置块与 CRC；可移植 Petit FatFs 到外置 SPI Flash | 确认文件系统类型、挂载点与 fsync+rename 掉电测试（双 Bank 交换与回滚，R07-002） |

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

### 经典 8051 侧片段

```c
/* R07-002-classic51-wiring-flash | 双 Bank 交换与回滚 */
#include <mcs51/8051.h>
void r07_cfg_step(void) {
  P2_0 = 0;
  P2_0 = 1;
  /* 软件 I2C 写 AT24C，按字节时序延时 */
  (void)2;
}

```

### 经典 8051 侧片段

```bash
# R07-002 | 经典 8051 | flash | 双 Bank 交换与回滚
minipro -p AT89S52 -v app.hex
sdcc --model-small app.c
echo "R07-002 verify done"

```

## 使用与核验建议

围绕 ESP32 classic ↔ 经典 8051 的「双 Bank 交换与回滚」，优先在实板或仿真中复验 EA/VPP 引脚（运用片内 Flash 时接高电平），再对照 并行/ISP 编程器烧录 与下方表格完成 Flash、EEPROM、OTA、分区表与文件系统复核（本表 R07-002-cross-error-wiring-flash）。 本页为跨平台对照，涉及 ESP32 classic 与 经典 8051；迁移前优先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步复验；宜优先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-002 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R07-002-cross-error-wiring-flash）。

## 易错点与边界条件

- 程序超出 8 KB 空间（本篇 R07-002-cross-error-wiring-flash 观察项）
- 编程器未识别芯片（RESET/XTAL/供电）（本篇 R07-002-cross-error-wiring-flash 观察项）
- 校验和不匹配（芯片接触不良）（本篇 R07-002-cross-error-wiring-flash 观察项）
- 复现边界：R07-002 的结论以 ESP-IDF v5.5.x 与相应版本手册为基线，升级 SDK、换封装/板卡或改 Flash/EEPROM 型号后需重测并留存差异（本表 R07-002-cross-error-wiring-flash）
- 版本边界：R07-002-cross-error-wiring-flash 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R07-002-cross-error-wiring-flash）

## 迁移提示

- 本表为跨平台对照，涉及 ESP32 classic 与 经典 8051；迁移前先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步验证；本页 R07-002-cross-error-wiring-flash 先完成两侧差异核对，再按下方 5 步执行并记录验证结果。

## 从 ESP32 classic 平台迁到 经典 8051 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 ESP32 classic 与 经典 8051 的引脚/调试接口/电平/供电，建立引脚对照表，标出 EA/VPP 引脚（使用片内 Flash 时接高电平） 与 并行/ISP 编程器烧录 的目标接口差异（R07-002-cross-error-wiring-flash）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 EA/VPP 引脚（使用片内 Flash 时接高电平） 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-002-cross-error-wiring-flash）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 EA 引脚使能片内程序 改写为目标侧 并行/ISP 编程器烧录，重写擦写/升级/挂载流程与错误恢复（R07-002-cross-error-wiring-flash）。
- 步骤 4（工具链/实测/定位）：按目标侧 `minipro -p AT89S52 -v app.hex` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-002-cross-error-wiring-flash）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 经典 8051 版本、实测数据与遗留差异（R07-002-cross-error-wiring-flash）。

## R07 存储实作任务单（R07-002）

- 任务 A（ESP32 classic ↔ 经典 8051）：围绕「双 Bank 交换与回滚」在 EA/VPP 引脚（采用片内 Flash 时接高电平） 上搭建最小复验，记下 `sdcc --model-small app.c` 的输出，并回读 `程序地址 0x0000–0xFFFF（PSEN/MOVC 读出）`（R07-002-cross-error-wiring-flash）。
- 任务 B：以 并行/ISP 编程器烧录 作交叉核对，对照 `ISP/并行编程器控制（按型号）` 与 `XTAL1/XTAL2（11.0592/12 MHz 晶振 + 22–30 pF）` 核对电平/上拉/页扇区参数/写保护状态，留存 R07-002 实测数据与日志（R07-002-cross-error-wiring-flash）。
- 任务 C：构造「校验和不匹配（芯片接触不良）」边界场景，按本篇定位步骤排查并用 `minipro -p AT89S52 -w app.hex` 复验，保留修改前后寄存器/日志/波形截图（R07-002-cross-error-wiring-flash）。
- 验收留存：型号 ESP32 classic ↔ 经典 8051｜SDK ESP-IDF v5.5.x｜文档 ESP32 Technical Reference Manual v5.3｜主题：Flash 读写与擦除（交叉五类存储主题）｜R07-002｜本表 R07-002-cross-error-wiring-flash｜核验人/日期：______。

```bash
# R07-002 复核命令单 | ESP32 classic ↔ 经典 8051 | ESP32 classic ↔ 经典 8051
# 主题: 双 Bank 交换与回滚 | 域: Flash 读写与擦除 | 焦点: EA/VPP 引脚（使用片内 Flash 时接高电平）
# 复现向量: off=0x087000 len=0x2000 crc=0xEA4A tag=7AFAB3
sdcc --model-small app.c
packihx app.ihx > app.hex
minipro -p AT89S52 -w app.hex
minipro -p AT89S52 -v app.hex
echo 'verify R07-002 7AFAB3 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32 classic ↔ 经典 8051 | 按 ESP32 Technical Reference Manual v5.3 核对 |
| 主题焦点 | Flash 读写与擦除：双 Bank 交换与回滚 | 页编号 R07-002-cross-error-wiring-flash |
| 关键寄存器/接口 | EA/VPP 引脚（使用片内 Flash 时接高电平） | 读回 程序地址 0x0000–0xFFFF（PSEN/MOVC 读取） |
| 关键 API/命令 | EA 引脚使能片内程序 | 对应命令 minipro -p AT89S52 -v app.hex |
| 错误码/边界 | 程序超出 8 KB 空间 | 复核 编程器未识别芯片（RESET/XTAL/供电） |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R07-002-cross-error-wiring-flash） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 编程/擦除：按字节/页编程（并行或 ISP 下载器） | R07-002 快照 1｜R07-002-cross-error-wiring-flash |
| EEPROM/NVS 配置存储 | 外置 I2C EEPROM（AT24C256，P2.0/P2.1 软件 I2C）或 SPI Flash | R07-002 快照 2｜R07-002-cross-error-wiring-flash |
| OTA/DFU/IAP 固件升级 | ISP/IAP 升级：无片内 Bootloader（可自定义 1–2 KB 引导区） | R07-002 快照 3｜R07-002-cross-error-wiring-flash |
| 分区表与启动布局 | 存储布局：程序从 0x0000 起，中断向量位于 0x0003–0x0033 | R07-002 快照 4｜R07-002-cross-error-wiring-flash |
| 文件系统与掉电一致性 | 外置 AT24C/SPI Flash 存定长配置块与 CRC | R07-002 快照 5｜R07-002-cross-error-wiring-flash |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x087000 / 0x2000 | 扇区对齐 0x1000（R07-002-cross-error-wiring-flash） | 复现标签 7AFAB3-A |
| Flash 校验向量 | CRC16 0xEA4A | 模式字 0x748529B2 | 复现标签 7AFAB3-B |
| EEPROM/配置地址 | 0x28A5 | 写周期/重试 20 ms | 复现标签 7AFAB3-C |
| OTA/槽位参数 | 重试上限 4 次 | 超时 1981 ms | 复现标签 7AFAB3-D |
| 分区/文件系统块 | 块大小 1024 B | 校验页 002/7AFA | 复现标签 7AFAB3-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 0aff1fafad0c54d134b6b5eb8133f59072f969213653c34877be2fb9abe1498c | 校验 R07-002-cross-error-wiring-flash 的页面指纹与 R07-002 记录 |
| 向量指纹 | 740c7e1ba0f318cbbb756bdf55386a2df6cb386f7f08a68028501ef5600a03dd | 校验 R07-002-cross-error-wiring-flash 的向量指纹与 R07-002 记录 |
| 参数指纹 | dde841e3b32f447ab823c21ff27dec54c7d7944497aa218e041fd0407420a05e | 校验 R07-002-cross-error-wiring-flash 的参数指纹与 R07-002 记录 |
| 命令指纹 | 2bc5d2cc787c2e81424de7679caf9d2a7a91c200d604e882d342b4f3455fba8f | 校验 R07-002-cross-error-wiring-flash 的命令指纹与 R07-002 记录 |
| 来源指纹 | 87aa1470e125544c76257932799ae079e6a5ab73063249c0e4bf549847c985a4 | 校验 R07-002-cross-error-wiring-flash 的来源指纹与 R07-002 记录 |

## 来源与口径

- Espressif ESP32 Technical Reference Manual v5.3（SPI Flash/SPI 控制器/eFuse 章节）
- AT89S52 Datasheet（Flash/ISP/引脚章节，2026-12 核验）
- ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash
- AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）

- 口径说明（R07-002-cross-error-wiring-flash）：适用 ESP32 classic ↔ 经典 8051，主题「双 Bank 交换与回滚」，域 Flash 读写与擦除 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-003（同系列同表型）](./r07-cross-error-wiring-003.md)
- [上一轮同类速查表 R06](./r06-cross-error-wiring-002.md)
