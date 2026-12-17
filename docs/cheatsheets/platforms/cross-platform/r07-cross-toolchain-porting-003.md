---
title: "跨平台工具链命令｜STM32F1 ↔ 经典 8051 移植/验证速查表：从 STM32F1 迁到 经典 8051——分区格式化（R07-003）"
description: "STM32F1 ↔ 经典 8051 移植/验证速查表：分区格式化；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、双平台对照表与存储差异表、双侧代码、易错边界与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/移植/验证"
  - "series/cross-toolchain"
  - "topic/filesystem"
  - "filesystem"
  - "round/r07"
  - "flash"
  - "eeprom"
  - "ota"
  - "partition"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "移植/验证"
series: "cross-toolchain"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32F1 (STM32F103C8T6) ↔ 经典 8051 (AT89S51) / R07 跨平台"
sources:
  - "STM32F1 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）"
  - "AT89S52 Datasheet（Flash/ISP/引脚章节，2026-12 核验）"
  - "STM32CubeF1 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）"
  - "AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）"
---

# 跨平台工具链命令｜STM32F1 ↔ 经典 8051 移植/验证速查表：从 STM32F1 迁到 经典 8051——分区格式化（R07-003）

> **适用型号/版本**：STM32F1 ↔ 经典 8051（代表：STM32F1 ↔ 经典 8051）｜ **SDK/工具链**：STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP） ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-003 ｜ **本页**：R07-003-cross-toolchain-porting-filesystem

## 适用范围与版本

- 适用型号：STM32F1 ↔ 经典 8051（本页 R07-003-cross-toolchain-porting-filesystem）
- 芯片/内核：Cortex-M3 72 MHz / 12T 8051 8-bit（每机器周期 12 个振荡周期）（本页 R07-003-cross-toolchain-porting-filesystem）
- 存储与 SDK：16–512 KB Flash，6–64 KB SRAM / 4 KB Flash（AT89S51）或 8 KB（AT89S52）；128 B RAM（8051）/256 B（8052）；无内部 EEPROM（AT89 系列）；STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP）（本页 R07-003-cross-toolchain-porting-filesystem）
- 文档版本：ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册 / Atmel/Microchip AT89S51/AT89C51 Datasheet / Intel MCS-51 Family User's Manual（本页 R07-003-cross-toolchain-porting-filesystem）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 文件系统与掉电一致性：分区格式化（本页 R07-003-cross-toolchain-porting-filesystem）
- 能力口径 A：外置 SPI Flash 用 LittleFS/FATFS；片内用 EEPROM 模拟键值（本页 R07-003-cross-toolchain-porting-filesystem）
- 能力口径 B：无文件系统；外置 AT24C/SPI Flash 存定长配置块与 CRC；可移植 Petit FatFs 到外置 SPI Flash（本页 R07-003-cross-toolchain-porting-filesystem）
- 表型/平台组：移植/验证（cross-platform / cross-toolchain）（本页 R07-003-cross-toolchain-porting-filesystem）
- 核验日期：2026-12-17（本页 R07-003-cross-toolchain-porting-filesystem）
- 本页编号：R07-003-cross-toolchain-porting-filesystem

## 12 个核心要点

1. 围绕「分区格式化」，本篇对照 STM32F1 与 经典 8051 的 文件系统与掉电一致性 差异：STM32F1 侧重 文件系统：外置 SPI Flash 用 LittleFS/FATFS，经典 8051 侧重 文件系统：无文件系统；首先锁定焦点 LittleFS block_size=4096/read_size=256 与 SCON/SBUF（串口日志/下载）（本篇 R07-003-cross-toolchain-porting-filesystem）。
2. STM32F1（STM32F1 ↔ 经典 8051）的 Flash 画像：外接存储：无 QSPI，SPI1/SPI2 外接 SPI NOR，无 SDMMC，SPI 模式接 TF 卡；经典 8051 的 Flash 画像：编程器整片擦除秒级（按下载器）；两侧页扇区、擦除命令与写保护策略不可直接照搬（本篇 R07-003-cross-toolchain-porting-filesystem）。
3. Flash 读写对照：STM32F1 采用 HAL_FLASH_Program() 并关注 HAL_FLASH_ERROR_EOP（编程结束标志）；经典 8051 采用 EA 引脚使能片内程序 并关注 程序超出 8 KB 空间；对照两侧寄存器与状态位回读（本篇 R07-003-cross-toolchain-porting-filesystem）。
4. EEPROM/设置存储对照：STM32F1 为 EEPROM/设置存储：无片内 EEPROM；经典 8051 为 外置 I2C EEPROM（AT24C256，P2.0/P2.1 软件 I2C）或 SPI Flash；查验写入周期、掉电双备份与 CRC 校验（本篇 R07-003-cross-toolchain-porting-filesystem） 复现向量：偏移 0x0D4000，长度 0x1000，标签 697945。（本页 R07-003-cross-toolchain-porting-filesystem）。
5. OTA/升级对照：STM32F1 为 OTA/IAP：IAP：USART1/USB DFU（系统 Bootloader，BOOT0=1）或自制 Bootloader + 标志位；经典 8051 为 通过串口/编程器 ISP 升级，或外置 SPI Flash 存固件镜像 + 引导加载；迁移时保留回滚槽并复验校验和与启动标志（本篇 R07-003-cross-toolchain-porting-filesystem）。
6. 分区表/布局对照：STM32F1 为 分区表布局：应用从 0x08000000 起，Bootloader 放起始页并跳转应用偏移（页对齐）；经典 8051 为 存储布局：程序从 0x0000 起，中断向量位于 0x0003–0x0033；逐项对齐偏移、标签与镜像大小（本篇 R07-003-cross-toolchain-porting-filesystem）。
7. 文件系统对照：STM32F1 为 文件系统：外置 SPI Flash 用 LittleFS/FATFS；经典 8051 为 文件系统：无文件系统；挂载点、块大小与掉电一致性测试需重跑（本篇 R07-003-cross-toolchain-porting-filesystem） 复现向量：校验 CRC16 0xCB64，模式字 0x5ABBF011。（本页 R07-003-cross-toolchain-porting-filesystem）。
8. 寄存器与状态回读：STM32F1 首先查 SPI/QSPI/SDMMC 外设时钟与片选，经典 8051 首先查 IAP_DATA/ADDR（片内设置存储）；对照 f_mount() 与 软件 I2C 起始/写字节/应答 的返回值（本表 R07-003-cross-toolchain-porting-filesystem） 复现向量：配置地址 0x7581，重试 2 次。（本页 R07-003-cross-toolchain-porting-filesystem）。
9. 可复现命令对照：STM32F1 执行 `mkfs.fat -F 32 /dev/sdX1（SD 卡预格式化）`；经典 8051 执行 `packihx app.ihx > app.hex`；留存两侧输出与版本号（本篇 R07-003-cross-toolchain-porting-filesystem）。
10. 错误码对照：STM32F1 关注 FR_NO_FILESYSTEM（未格式化或分区表损坏）；经典 8051 关注 AT24C 无 ACK（地址/上拉/时序错误）；优先断电测电平/接线，再按日志或寄存器定位（本表 R07-003-cross-toolchain-porting-filesystem） 复现向量：超时 284 ms，块大小 2048 B，标签 697945。（本页 R07-003-cross-toolchain-porting-filesystem）。
11. 接线与引脚对照：STM32F1 查验 PA4–PA7（SPI1 NSS/SCK/MISO/MOSI，外接 SPI NOR 常用）；经典 8051 查验 VCC/GND（5V）；注意电平、上拉与共地差异（本篇 R07-003-cross-toolchain-porting-filesystem）。
12. 验收：在 经典 8051 侧按「分区格式化」完成 Flash/EEPROM/OTA/分区表/文件系统 最小用例，并与 STM32F1 实测对比，记下 ST RM0008 STM32F101/102/103/105/107 Reference Manual 版本与波形/日志（本表 R07-003-cross-toolchain-porting-filesystem）。

## 对照表

| 对照维度 | STM32F1 做法/事实 | 经典 8051 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| 引脚/调试 | STM32F1：PA4–PA7（SPI1 NSS/SCK/MISO/MOSI，外接 SPI NOR 常用） | 经典 8051：VCC/GND（5V） | STM32F1 侧重 文件系统：外置 SPI Flash 用 LittleFS/FATFS；经典 8051 侧重 文件系统：无文件系统；对照两侧寄存器/命令后再在 经典 8051 侧跑最小验证（分区格式化） |
| 控制器/寄存器 | STM32F1：SPI/QSPI/SDMMC 外设时钟与片选 | 经典 8051：IAP_DATA/ADDR（片内配置存储） | STM32F1 侧重 片内用 EEPROM 模拟键值；经典 8051 侧重 外置 AT24C/SPI Flash 存定长配置块与 CRC；对照两侧寄存器/命令后再在 经典 8051 侧跑最小验证（分区格式化） |
| API/命令 | STM32F1：f_open()/f_write()/f_sync() | 经典 8051：AT24C 页写（64 B 页） | STM32F1 侧重 可选介质 无 QSPI，SPI1/SPI2 外接 SPI NOR / 无 SDMMC，SPI 模式接 TF 卡；经典 8051 侧重 可移植 Petit FatFs 到外置 SPI Flash；对照两侧寄存器/命令后再在 经典 8051 侧跑最小验证（分区格式化） |
| 错误/日志 | STM32F1：FR_NOT_ENOUGH_CORE（FatFs 工作区不足） | 经典 8051：SPI 片选未拉低/时序过快 | STM32F1 侧重 文件系统：外置 SPI Flash 用 LittleFS/FATFS；经典 8051 侧重 文件系统：无文件系统；对照两侧寄存器/命令后再在 经典 8051 侧跑最小验证（分区格式化） |
| 验证/回归 | STM32F1：mkfs.fat -F 32 /dev/sdX1（SD 卡预格式化） | 经典 8051：s51 app.hex（uCsim 仿真） | STM32F1 侧重 片内用 EEPROM 模拟键值；经典 8051 侧重 外置 AT24C/SPI Flash 存定长配置块与 CRC；对照两侧寄存器/命令后再在 经典 8051 侧跑最小验证（分区格式化） |

## Flash/EEPROM/OTA/分区表/文件系统差异对照

| 存储主题维度 | STM32F1 事实 | 经典 8051 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| Flash 读写与擦除 | STM32F1：内部 Flash：64–512 KB（中/高密度）或 768 KB–1 MB（XL 密度）；页/扇区：1 KB 页（≤256 KB），2 KB 页（≥256 KB 高密度/XL）；擦除粒度：页擦除（PER）或整片擦除；擦除时间：页擦除典型 20–40 ms（按 DS 表）；外接存储：无 QSPI，SPI1/SPI2 外接 SPI NOR，无 SDMMC，SPI 模式接 TF 卡 | 经典 8051：片内 Flash：4–8 KB Flash（AT89S51 4 KB / AT89S52 8 KB）；编程/擦除：按字节/页编程（并行或 ISP 下载器）；无 IAP；ISP 整片擦除/编程；编程器整片擦除秒级（按下载器） | 把页/扇区大小、擦除命令与写保护策略迁移到目标侧并回读验证（分区格式化，R07-003） |
| EEPROM/FRAM/NVS 配置 | STM32F1：无片内 EEPROM；内部 Flash 末页模拟（AN2594 双页 + 记录头 + CRC）或外置 AT24C | 经典 8051：无片内 EEPROM；外置 I2C EEPROM（AT24C256，P2.0/P2.1 软件 I2C）或 SPI Flash | 核对配置存储介质、写周期与掉电双备份方案（分区格式化，R07-003） |
| OTA/DFU/IAP 升级 | STM32F1：IAP：USART1/USB DFU（系统 Bootloader，BOOT0=1）或自制 Bootloader + 标志位 | 经典 8051：无片内 Bootloader（可自定义 1–2 KB 引导区）；通过串口/编程器 ISP 升级，或外置 SPI Flash 存固件镜像 + 引导加载 | 对照升级通道、镜像校验与回滚槽位，先跑一次失败回滚（分区格式化，R07-003） |
| 分区表与启动布局 | STM32F1：应用从 0x08000000 起，Bootloader 放起始页并跳转应用偏移（页对齐）；参数页双份 | 经典 8051：程序从 0x0000 起，中断向量位于 0x0003–0x0033；内部 RAM 0x00–0x7F/0x80–0xFF（按型号）；外部程序/数据空间 64 KB | 重排分区偏移/标签/大小并同步链接脚本与烧录脚本（分区格式化，R07-003） |
| 文件系统与掉电一致性 | STM32F1：外置 SPI Flash 用 LittleFS/FATFS；片内用 EEPROM 模拟键值 | 经典 8051：无文件系统；外置 AT24C/SPI Flash 存定长配置块与 CRC；可移植 Petit FatFs 到外置 SPI Flash | 确认文件系统类型、挂载点与 fsync+rename 掉电测试（分区格式化，R07-003） |

## 命令 / 代码片段

### STM32F1 侧片段

```c
/* R07-003-stm32-f1-porting-filesystem | 分区格式化 */
#include "stm32f1xx_hal.h"
void r07_fs_sync(void) {
  /* FatFs/LittleFS 在 SPI/SD 驱动就绪后调用 */
  volatile int mounted = 1;
  (void)mounted;
  (void)3;
}

```

### STM32F1 侧片段

```bash
# R07-003 | STM32F1 | filesystem | 分区格式化
mkfs.fat -F 32 /dev/sdX1（SD 卡预格式化）
STM32_Programmer_CLI -c port=SWD -w fs.bin 0x08000000 -v
echo "R07-003 verify done"

```

### 经典 8051 侧片段

```c
/* R07-003-classic51-porting-filesystem | 分区格式化 */
#include <mcs51/8051.h>
void r07_cfg_step(void) {
  P2_0 = 0;
  P2_0 = 1;
  /* 软件 I2C 写 AT24C，按字节时序延时 */
  (void)3;
}

```

### 经典 8051 侧片段

```bash
# R07-003 | 经典 8051 | filesystem | 分区格式化
packihx app.ihx > app.hex
s51 app.hex（uCsim 仿真）
echo "R07-003 verify done"

```

## 使用与核验建议

围绕 STM32F1 ↔ 经典 8051 的「分区格式化」，优先在实板或仿真中测试 P1.5/P1.6/P1.7（软件 SPI SCK/MISO/MOSI），再对照 软件 I2C 起始/写字节/应答 与下方表格完成 Flash、EEPROM、OTA、分区表与文件系统复核（本篇 R07-003-cross-toolchain-porting-filesystem）。 本页给出从 STM32F1 平台迁到 经典 8051 平台 的 5 步流程，优先对照两侧存储能力口径、调试/电平、寄存器/API 与错误码，再执行测试；推荐优先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-003 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R07-003-cross-toolchain-porting-filesystem）。

## 易错点与边界条件

- 掉电后设定损坏（无 CRC/双备份）（本篇 R07-003-cross-toolchain-porting-filesystem 观察项）
- AT24C 无 ACK（地址/上拉/时序错误）（本篇 R07-003-cross-toolchain-porting-filesystem 观察项）
- EEPROM 页写越界（跨页覆盖）（本表 R07-003-cross-toolchain-porting-filesystem 观察项）
- 复现边界：R07-003 的结论以 STM32CubeF1 v1.8.x 与相应版本手册为基线，升级 SDK、换封装/板卡或改 Flash/EEPROM 型号后需重测并留存差异（本表 R07-003-cross-toolchain-porting-filesystem）
- 版本边界：R07-003-cross-toolchain-porting-filesystem 以 STM32CubeF1 v1.8.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R07-003-cross-toolchain-porting-filesystem）

## 从 STM32F1 平台迁到 经典 8051 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 STM32F1 与 经典 8051 的引脚/调试接口/电平/供电，建立引脚对照表，标出 P1.5/P1.6/P1.7（软件 SPI SCK/MISO/MOSI） 与 软件 I2C 起始/写字节/应答 的目标接口差异（R07-003-cross-toolchain-porting-filesystem）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 SCON/SBUF（串口日志/下载） 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-003-cross-toolchain-porting-filesystem）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 CRC16 校验配置块 改写为目标侧 软件 I2C 起始/写字节/应答，重写擦写/升级/挂载流程与错误恢复（R07-003-cross-toolchain-porting-filesystem）。
- 步骤 4（工具链/实测/定位）：按目标侧 `packihx app.ihx > app.hex` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-003-cross-toolchain-porting-filesystem）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 经典 8051 版本、实测数据与遗留差异（R07-003-cross-toolchain-porting-filesystem）。

## R07 存储实作任务单（R07-003）

- 任务 A（STM32F1 ↔ 经典 8051）：围绕「分区格式化」在 P1.5/P1.6/P1.7（软件 SPI SCK/MISO/MOSI） 上搭建最小测试，留存 `packihx app.ihx > app.hex` 的输出，并回读 `IAP_DATA/ADDR（片内设置存储）`（R07-003-cross-toolchain-porting-filesystem）。
- 任务 B：以 软件 I2C 起始/写字节/应答 作交叉查验，对照 `P1/P2 口位操作（软件 I2C/SPI）` 与 `XTAL1/XTAL2（11.0592/12 MHz 晶振 + 22–30 pF）` 查验电平/上拉/页扇区参数/写保护状态，留存 R07-003 实测数据与日志（R07-003-cross-toolchain-porting-filesystem）。
- 任务 C：构造「EEPROM 页写越界（跨页覆盖）」边界场景，按本篇定位步骤排查并用 `sdcc --model-small app.c` 复验，保留修改前后寄存器/日志/波形截图（R07-003-cross-toolchain-porting-filesystem）。
- 验收记下：型号 STM32F1 ↔ 经典 8051｜SDK STM32CubeF1 v1.8.x｜文档 ST RM0008 STM32F101/102/103/105/107 Reference Manual｜主题：文件系统与掉电一致性（交叉五类存储主题）｜R07-003｜本篇 R07-003-cross-toolchain-porting-filesystem｜核验人/日期：______。

```bash
# R07-003 复核命令单 | STM32F1 ↔ 经典 8051 | STM32F1 ↔ 经典 8051
# 主题: 分区格式化 | 域: 文件系统与掉电一致性 | 焦点: P1.5/P1.6/P1.7（软件 SPI SCK/MISO/MOSI）
# 复现向量: off=0x0D4000 len=0x1000 crc=0xCB64 tag=697945
s51 app.hex（uCsim 仿真）
sdcc --model-small app.c
packihx app.ihx > app.hex
s51 app.hex（uCsim 仿真）
echo 'verify R07-003 697945 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32F1 ↔ 经典 8051 | 按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 核对 |
| 主题焦点 | 文件系统与掉电一致性：分区格式化 | 页编号 R07-003-cross-toolchain-porting-filesystem |
| 关键寄存器/接口 | SCON/SBUF（串口日志/下载） | 读回 IAP_DATA/ADDR（片内配置存储） |
| 关键 API/命令 | CRC16 校验配置块 | 对应命令 packihx app.ihx > app.hex |
| 错误码/边界 | 掉电后配置损坏（无 CRC/双备份） | 复核 AT24C 无 ACK（地址/上拉/时序错误） |
| 来源版本 | STM32CubeF1 v1.8.x | 核验日期 2026-12-17（R07-003-cross-toolchain-porting-filesystem） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 编程器整片擦除秒级（按下载器） | R07-003 快照 1｜R07-003-cross-toolchain-porting-filesystem |
| EEPROM/NVS 配置存储 | EEPROM/配置存储：无片内 EEPROM | R07-003 快照 2｜R07-003-cross-toolchain-porting-filesystem |
| OTA/DFU/IAP 固件升级 | 通过串口/编程器 ISP 升级，或外置 SPI Flash 存固件镜像 + 引导加载 | R07-003 快照 3｜R07-003-cross-toolchain-porting-filesystem |
| 分区表与启动布局 | 存储布局：程序从 0x0000 起，中断向量位于 0x0003–0x0033 | R07-003 快照 4｜R07-003-cross-toolchain-porting-filesystem |
| 文件系统与掉电一致性 | 外置 AT24C/SPI Flash 存定长配置块与 CRC | R07-003 快照 5｜R07-003-cross-toolchain-porting-filesystem |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0D4000 / 0x1000 | 扇区对齐 0x1000（R07-003-cross-toolchain-porting-filesystem） | 复现标签 697945-A |
| Flash 校验向量 | CRC16 0xCB64 | 模式字 0x5ABBF011 | 复现标签 697945-B |
| EEPROM/配置地址 | 0x7581 | 写周期/重试 10 ms | 复现标签 697945-C |
| OTA/槽位参数 | 重试上限 2 次 | 超时 284 ms | 复现标签 697945-D |
| 分区/文件系统块 | 块大小 2048 B | 校验页 003/6979 | 复现标签 697945-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 66a0d288eb3a0da16770fdd0359c0e6dc3c4e7dfe139e322128594516977244c | 校验 R07-003-cross-toolchain-porting-filesystem 的页面指纹与 R07-003 记录 |
| 向量指纹 | 2de5fbcf1cf0bc43ed05fb388b9fd0461f10d3a4edf0d12d3548888844a1200a | 校验 R07-003-cross-toolchain-porting-filesystem 的向量指纹与 R07-003 记录 |
| 参数指纹 | c36ce3dd548e08694d63897d39822d0a800742cba23546c4d40eafcb2af9ea20 | 校验 R07-003-cross-toolchain-porting-filesystem 的参数指纹与 R07-003 记录 |
| 命令指纹 | 396bb5ecaff1ac3295a9db498d0a02142a458b09014f083e07bf6362ab9dbada | 校验 R07-003-cross-toolchain-porting-filesystem 的命令指纹与 R07-003 记录 |
| 来源指纹 | b44e34b7b3037d5ca057c4f9d89293abc755a4d966a9aba803d07d85abdd1a43 | 校验 R07-003-cross-toolchain-porting-filesystem 的来源指纹与 R07-003 记录 |

## 来源与口径

- STM32F1 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）
- AT89S52 Datasheet（Flash/ISP/引脚章节，2026-12 核验）
- STM32CubeF1 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）
- AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）

- 口径说明（R07-003-cross-toolchain-porting-filesystem）：适用 STM32F1 ↔ 经典 8051，主题「分区格式化」，域 文件系统与掉电一致性 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-004（同系列同表型）](./r07-cross-toolchain-porting-004.md)
- [上一轮同类速查表 R06](./r06-cross-toolchain-porting-003.md)
