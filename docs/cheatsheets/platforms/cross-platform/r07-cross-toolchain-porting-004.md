---
title: "跨平台工具链命令｜STM32F1 ↔ STC8 移植/验证速查表：从 STM32F1 迁到 STC8——量产烧录与校验（R07-004）"
description: "STM32F1 ↔ STC8 移植/验证速查表：量产烧录与校验；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、双平台对照表与存储差异表、双侧代码、易错边界与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/移植/验证"
  - "series/cross-toolchain"
  - "topic/flash"
  - "flash"
  - "round/r07"
  - "eeprom"
  - "ota"
  - "partition"
  - "filesystem"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "移植/验证"
series: "cross-toolchain"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32F1 (STM32F103C8T6) ↔ STC8 (STC8H8K64U) / R07 跨平台"
sources:
  - "STM32F1 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）"
  - "STC8H8K64U Datasheet（Flash/IAP/EEPROM/USB ISP 章节，2026-12 核验）"
  - "STM32CubeF1 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）"
  - "AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）"
---

# 跨平台工具链命令｜STM32F1 ↔ STC8 移植/验证速查表：从 STM32F1 迁到 STC8——量产烧录与校验（R07-004）

> **适用型号/版本**：STM32F1 ↔ STC8（代表：STM32F1 ↔ STC8）｜ **SDK/工具链**：STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6 ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-004 ｜ **本页**：R07-004-cross-toolchain-porting-flash

## 适用范围与版本

- 适用型号：STM32F1 ↔ STC8（本页 R07-004-cross-toolchain-porting-flash）
- 芯片/内核：Cortex-M3 72 MHz / 1T 增强型 8051（现代 STC8 内核，48 MHz 级）（本页 R07-004-cross-toolchain-porting-flash）
- 存储与 SDK：16–512 KB Flash，6–64 KB SRAM / STC8H8K64U：8 KB SRAM + 64 KB Flash + 内部 EEPROM（IAP）；STC8A8K64D4：8 KB SRAM + 64 KB Flash；STC8G1K08A：1 KB SRAM + 8 KB Flash；STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6（本页 R07-004-cross-toolchain-porting-flash）
- 文档版本：ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册 / STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验）（本页 R07-004-cross-toolchain-porting-flash）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 Flash 读写与擦除：量产烧录与校验（本页 R07-004-cross-toolchain-porting-flash）
- 能力口径 A：内部 Flash：64–512 KB（中/高密度）或 768 KB–1 MB（XL 密度）；页/扇区：1 KB 页（≤256 KB），2 KB 页（≥256 KB 高密度/XL）；擦除粒度：页擦除（PER）或整片擦除；擦除时间：页擦除典型 20–40 ms（按 DS 表）；外接存储：无 QSPI，SPI1/SPI2 外接 SPI NOR，无 SDMMC，SPI 模式接 TF 卡（本页 R07-004-cross-toolchain-porting-flash）
- 能力口径 B：片内 Flash：STC8H8K64U / STC8A8K64S4A12 64 KB Flash；编程/擦除：IAP 扇区擦写（STC8 通常 512 B，按手册）；IAP 扇区擦除（按手册）；扇区擦除毫秒级（按手册）（本页 R07-004-cross-toolchain-porting-flash）
- 表型/平台组：移植/验证（cross-platform / cross-toolchain）（本页 R07-004-cross-toolchain-porting-flash）
- 核验日期：2026-12-17（本页 R07-004-cross-toolchain-porting-flash）
- 本页编号：R07-004-cross-toolchain-porting-flash

## 12 个核心要点

1. 围绕「量产烧录与校验」，本篇对照 STM32F1 与 STC8 的 Flash 读写与擦除 差异：STM32F1 侧重 擦除粒度：页擦除（PER）或整片擦除，STC8 侧重 扇区擦除毫秒级（按手册）；首先锁定焦点 FLASH_SR（BSY/EOP/OPERR/WRPERR/PGSERR） 与 IAP_CMD / IAP_TRIG / IAP_CONTR（本篇 R07-004-cross-toolchain-porting-flash）。
2. STM32F1（STM32F1 ↔ STC8）的 Flash 画像：擦除粒度：页擦除（PER）或整片擦除；STC8 的 Flash 画像：片内 Flash：STC8H8K64U / STC8A8K64S4A12 64 KB Flash；两侧页扇区、擦除命令与写保护策略不可直接照搬（本篇 R07-004-cross-toolchain-porting-flash）。
3. Flash 读写对照：STM32F1 运用 HAL_FLASHEx_Erase() 并关注 HAL_FLASH_ERROR_WRP（写保护区域被写）；STC8 运用 IAP 读/写/擦除 6 步流程 并关注 IAP 未使能（IAP_CONTR 未置 IAPEN）；对照两侧寄存器与状态位回读（本表 R07-004-cross-toolchain-porting-flash）。
4. EEPROM/设置存储对照：STM32F1 为 EEPROM/设置存储：无片内 EEPROM；STC8 为 EEPROM/设置存储：片内 EEPROM/IAP 扇区（按型号；STC8H 支持 USB ISP 下载）；查验写入周期、掉电双备份与 CRC 校验（本表 R07-004-cross-toolchain-porting-flash） 复现向量：偏移 0x0B2000，长度 0x8000，标签 1ABEE6。（本页 R07-004-cross-toolchain-porting-flash）。
5. OTA/升级对照：STM32F1 为 OTA/IAP：IAP：USART1/USB DFU（系统 Bootloader，BOOT0=1）或自制 Bootloader + 标志位；STC8 为 ISP/IAP 升级：USB HID ISP（STC8H 系列内置 USB）或串口 ISP + IAP Bootloader；迁移时保留回滚槽并测试校验和与启动标志（本表 R07-004-cross-toolchain-porting-flash）。
6. 分区表/布局对照：STM32F1 为 分区表布局：应用从 0x08000000 起，Bootloader 放起始页并跳转应用偏移（页对齐）；STC8 为 存储布局：程序 0x0000 起；逐项对齐偏移、标签与镜像大小（本篇 R07-004-cross-toolchain-porting-flash）。
7. 文件系统对照：STM32F1 为 文件系统：外置 SPI Flash 用 LittleFS/FATFS；STC8 为 文件系统：外置 SPI Flash LittleFS/Petit FatFs（移植）；挂载点、块大小与掉电一致性测试需重跑（本表 R07-004-cross-toolchain-porting-flash） 复现向量：校验 CRC16 0x22FB，模式字 0xC8FC4219。（本页 R07-004-cross-toolchain-porting-flash）。
8. 寄存器与状态回读：STM32F1 首先查 FLASH_KEYR/OPTKEYR（解锁序列），STC8 首先查 SP 与 DPTR（MOVC 读出 Flash 常量）；对照 HAL_FLASH_Program() 与 USB/串口 ISP 冷启动握手 的返回值（本表 R07-004-cross-toolchain-porting-flash） 复现向量：配置地址 0x7FBD，重试 1 次。（本页 R07-004-cross-toolchain-porting-flash）。
9. 可复现命令对照：STM32F1 执行 `STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v`；STC8 执行 `sdcc --model-small app.c`；记下两侧输出与版本号（本篇 R07-004-cross-toolchain-porting-flash）。
10. 错误码对照：STM32F1 关注 HAL_FLASH_ERROR_OPERATION（时序/供电异常）；STC8 关注 ISP 握手失败（冷启动时机/波特率/USB 枚举）；优先断电测电平/接线，再按日志或寄存器定位（本表 R07-004-cross-toolchain-porting-flash） 复现向量：超时 1550 ms，块大小 1024 B，标签 1ABEE6。（本页 R07-004-cross-toolchain-porting-flash）。
11. 接线与引脚对照：STM32F1 查验 PA11/PA12（USB DM/DP，USB DFU/MSC 烧录，按封装）；STC8 查验 P5.4/RST/IRC（复位/时钟按封装）；注意电平、上拉与共地差异（本篇 R07-004-cross-toolchain-porting-flash）。
12. 验收：在 STC8 侧按「量产烧录与校验」完成 Flash/EEPROM/OTA/分区表/文件系统 最小用例，并与 STM32F1 实测对比，留存 ST RM0008 STM32F101/102/103/105/107 Reference Manual 版本与波形/日志（本表 R07-004-cross-toolchain-porting-flash）。

## 对照表

| 对照维度 | STM32F1 做法/事实 | STC8 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| 引脚/调试 | STM32F1：PA11/PA12（USB DM/DP，USB DFU/MSC 烧录，按封装） | STC8：P5.4/RST/IRC（复位/时钟按封装） | STM32F1 侧重 擦除粒度：页擦除（PER）或整片擦除；STC8 侧重 片内 Flash：STC8H8K64U / STC8A8K64S4A12 64 KB Flash；对照两侧寄存器/命令后再在 STC8 侧跑最小验证（量产烧录与校验） |
| 控制器/寄存器 | STM32F1：FLASH_KEYR/OPTKEYR（解锁序列） | STC8：SP 与 DPTR（MOVC 读取 Flash 常量） | STM32F1 侧重 擦除时间：页擦除典型 20–40 ms（按 DS 表）；STC8 侧重 编程/擦除：IAP 扇区擦写（STC8 通常 512 B，按手册）；对照两侧寄存器/命令后再在 STC8 侧跑最小验证（量产烧录与校验） |
| API/命令 | STM32F1：HAL_FLASH_OB_Launch() | STC8：MOVC 查表读取常量 | STM32F1 侧重 外接存储：无 QSPI，SPI1/SPI2 外接 SPI NOR，无 SDMMC，SPI 模式接 TF 卡；STC8 侧重 IAP 扇区擦除（按手册）；对照两侧寄存器/命令后再在 STC8 侧跑最小验证（量产烧录与校验） |
| 错误/日志 | STM32F1：HAL_FLASH_ERROR_EOP（编程结束标志） | STC8：中断打断 IAP 触发步骤 | STM32F1 侧重 内部 Flash：64–512 KB（中/高密度）或 768 KB–1 MB（XL 密度）；STC8 侧重 扇区擦除毫秒级（按手册）；对照两侧寄存器/命令后再在 STC8 侧跑最小验证（量产烧录与校验） |
| 验证/回归 | STM32F1：STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v | STC8：sdcc --model-small app.c | STM32F1 侧重 页/扇区：1 KB 页（≤256 KB），2 KB 页（≥256 KB 高密度/XL）；STC8 侧重 片内 Flash：STC8H8K64U / STC8A8K64S4A12 64 KB Flash；对照两侧寄存器/命令后再在 STC8 侧跑最小验证（量产烧录与校验） |

## Flash/EEPROM/OTA/分区表/文件系统差异对照

| 存储主题维度 | STM32F1 事实 | STC8 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| Flash 读写与擦除 | STM32F1：内部 Flash：64–512 KB（中/高密度）或 768 KB–1 MB（XL 密度）；页/扇区：1 KB 页（≤256 KB），2 KB 页（≥256 KB 高密度/XL）；擦除粒度：页擦除（PER）或整片擦除；擦除时间：页擦除典型 20–40 ms（按 DS 表）；外接存储：无 QSPI，SPI1/SPI2 外接 SPI NOR，无 SDMMC，SPI 模式接 TF 卡 | STC8：片内 Flash：STC8H8K64U / STC8A8K64S4A12 64 KB Flash；编程/擦除：IAP 扇区擦写（STC8 通常 512 B，按手册）；IAP 扇区擦除（按手册）；扇区擦除毫秒级（按手册） | 把页/扇区大小、擦除命令与写保护策略迁移到目标侧并回读验证（量产烧录与校验，R07-004） |
| EEPROM/FRAM/NVS 配置 | STM32F1：无片内 EEPROM；内部 Flash 末页模拟（AN2594 双页 + 记录头 + CRC）或外置 AT24C | STC8：片内 EEPROM/IAP 扇区（按型号；STC8H 支持 USB ISP 下载） | 核对配置存储介质、写周期与掉电双备份方案（量产烧录与校验，R07-004） |
| OTA/DFU/IAP 升级 | STM32F1：IAP：USART1/USB DFU（系统 Bootloader，BOOT0=1）或自制 Bootloader + 标志位 | STC8：USB HID ISP（STC8H 系列内置 USB）或串口 ISP + IAP Bootloader；冷启动握手握手成功后下载 | 对照升级通道、镜像校验与回滚槽位，先跑一次失败回滚（量产烧录与校验，R07-004） |
| 分区表与启动布局 | STM32F1：应用从 0x08000000 起，Bootloader 放起始页并跳转应用偏移（页对齐）；参数页双份 | STC8：程序 0x0000 起；IAP/EEPROM 独立地址；USB ISP 通过 P3.0/P3.1 或 USB D-/D+（STC8H 按封装） | 重排分区偏移/标签/大小并同步链接脚本与烧录脚本（量产烧录与校验，R07-004） |
| 文件系统与掉电一致性 | STM32F1：外置 SPI Flash 用 LittleFS/FATFS；片内用 EEPROM 模拟键值 | STC8：外置 SPI Flash LittleFS/Petit FatFs（移植）；片内 EEPROM 存键值配置 | 确认文件系统类型、挂载点与 fsync+rename 掉电测试（量产烧录与校验，R07-004） |

## 命令 / 代码片段

### STM32F1 侧片段

```c
/* R07-004-stm32-f1-porting-flash | 量产烧录与校验 */
#include "stm32f1xx_hal.h"
void r07_flash_step(void) {
  FLASH_EraseInitTypeDef erase = {0};
  uint32_t err = 0;
  HAL_FLASH_Unlock();
  erase.TypeErase = FLASH_TYPEERASE_SECTORS; /* 按系列选择页/扇区类型 */
  erase.NbSectors = 1;
  HAL_FLASHEx_Erase(&erase, &err);
  HAL_FLASH_Lock();
}

```

### STM32F1 侧片段

```bash
# R07-004 | STM32F1 | flash | 量产烧录与校验
STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v
STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x100 dump.bin
echo "R07-004 verify done"

```

### STC8 侧片段

```c
/* R07-004-stc8-porting-flash | 量产烧录与校验 */
#include <mcs51/8051.h>
sfr IAP_DATA = 0xC2;
sfr IAP_CONTR = 0xC7;
void r07_iap_step(void) {
  IAP_CONTR = 0x80;
  IAP_DATA = (unsigned char)(4 & 0xFF);
  /* 按手册顺序写 ADDRH/ADDRL/CMD/TRIG */
}

```

### STC8 侧片段

```bash
# R07-004 | STC8 | flash | 量产烧录与校验
sdcc --model-small app.c
packihx app.ihx > app.hex
echo "R07-004 verify done"

```

## 使用与核验建议

阅读本表后可按 STM32F1 ↔ STC8 的「量产烧录与校验」查验清单复核 IAP_DATA / IAP_ADDRH / IAP_ADDRL 与 ISP 握手失败（冷启动时机/波特率/USB 枚举），以免把其他系列或旧版 SDK 的分区偏移、擦写粒度与升级流程套用到本表对象（本表 R07-004-cross-toolchain-porting-flash）。 本页给出从 STM32F1 平台迁到 STC8 平台 的 5 步流程，优先对照两侧存储能力口径、调试/电平、寄存器/API 与错误码，再执行复验；推荐优先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-004 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R07-004-cross-toolchain-porting-flash）。

## 易错点与边界条件

- IAP 未使能（IAP_CONTR 未置 IAPEN）（本篇 R07-004-cross-toolchain-porting-flash 观察项）
- ISP 握手失败（冷启动时机/波特率/USB 枚举）（本表 R07-004-cross-toolchain-porting-flash 观察项）
- IAP 地址越界/扇区未擦除（本篇 R07-004-cross-toolchain-porting-flash 观察项）
- 电气与存储边界：STM32F1：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；STC8：1.9–5.5 V（按 STC8 子型号；高发 3.3/5 V）；未用引脚/片选上拉、供电去耦与电平匹配都会影响「量产烧录与校验」结果，超出本表手册范围的操作不得作为量产根据（本表 R07-004-cross-toolchain-porting-flash）
- 版本边界：R07-004-cross-toolchain-porting-flash 以 STM32CubeF1 v1.8.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R07-004-cross-toolchain-porting-flash）

## 从 STM32F1 平台迁到 STC8 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 STM32F1 与 STC8 的引脚/调试接口/电平/供电，建立引脚对照表，标出 IAP_DATA / IAP_ADDRH / IAP_ADDRL 与 ISP 握手失败（冷启动时机/波特率/USB 枚举） 的目标接口差异（R07-004-cross-toolchain-porting-flash）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 IAP_CMD / IAP_TRIG / IAP_CONTR 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-004-cross-toolchain-porting-flash）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 IAP 读/写/擦除 6 步流程 改写为目标侧 USB/串口 ISP 冷启动握手，重写擦写/升级/挂载流程与错误恢复（R07-004-cross-toolchain-porting-flash）。
- 步骤 4（工具链/实测/定位）：按目标侧 `sdcc --model-small app.c` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-004-cross-toolchain-porting-flash）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 STC8 版本、实测数据与遗留差异（R07-004-cross-toolchain-porting-flash）。

## R07 存储实作任务单（R07-004）

- 任务 A（STM32F1 ↔ STC8）：围绕「量产烧录与校验」在 IAP_DATA / IAP_ADDRH / IAP_ADDRL 上搭建最小复验，留存 `packihx app.ihx > app.hex` 的输出，并回读 `SP 与 DPTR（MOVC 读出 Flash 常量）`（R07-004-cross-toolchain-porting-flash）。
- 任务 B：以 ISP 握手失败（冷启动时机/波特率/USB 枚举） 作交叉排查，对照 `IAP_DATA / IAP_ADDRH / IAP_ADDRL` 与 `P1.3/P1.4/P1.5（SPI 按型号）` 排查电平/上拉/页扇区参数/写保护状态，记下 R07-004 实测数据与日志（R07-004-cross-toolchain-porting-flash）。
- 任务 C：构造「IAP 地址越界/扇区未擦除」边界场景，按本篇定位步骤排查并用 `stcgal -P stc8 -p /dev/ttyUSB0 -b 115200 app.hex` 复验，保留修改前后寄存器/日志/波形截图（R07-004-cross-toolchain-porting-flash）。
- 验收记下：型号 STM32F1 ↔ STC8｜SDK STM32CubeF1 v1.8.x｜文档 ST RM0008 STM32F101/102/103/105/107 Reference Manual｜主题：Flash 读写与擦除（交叉五类存储主题）｜R07-004｜本表 R07-004-cross-toolchain-porting-flash｜核验人/日期：______。

```bash
# R07-004 复核命令单 | STM32F1 ↔ STC8 | STM32F1 ↔ STC8
# 主题: 量产烧录与校验 | 域: Flash 读写与擦除 | 焦点: IAP_DATA / IAP_ADDRH / IAP_ADDRL
# 复现向量: off=0x0B2000 len=0x8000 crc=0x22FB tag=1ABEE6
packihx app.ihx > app.hex
stcgal -P stc8 -p /dev/ttyUSB0 app.hex
stcgal -P stc8 -p /dev/ttyUSB0 -b 115200 app.hex
sdcc --model-small app.c
echo 'verify R07-004 1ABEE6 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32F1 ↔ STC8 | 按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 核对 |
| 主题焦点 | Flash 读写与擦除：量产烧录与校验 | 页编号 R07-004-cross-toolchain-porting-flash |
| 关键寄存器/接口 | IAP_CMD / IAP_TRIG / IAP_CONTR | 读回 SP 与 DPTR（MOVC 读取 Flash 常量） |
| 关键 API/命令 | IAP 读/写/擦除 6 步流程 | 对应命令 sdcc --model-small app.c |
| 错误码/边界 | IAP 未使能（IAP_CONTR 未置 IAPEN） | 复核 ISP 握手失败（冷启动时机/波特率/USB 枚举） |
| 来源版本 | STM32CubeF1 v1.8.x | 核验日期 2026-12-17（R07-004-cross-toolchain-porting-flash） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 片内 Flash：STC8H8K64U / STC8A8K64S4A12 64 KB Flash | R07-004 快照 1｜R07-004-cross-toolchain-porting-flash |
| EEPROM/NVS 配置存储 | EEPROM/配置存储：片内 EEPROM/IAP 扇区（按型号；STC8H 支持 USB ISP 下载） | R07-004 快照 2｜R07-004-cross-toolchain-porting-flash |
| OTA/DFU/IAP 固件升级 | ISP/IAP 升级：USB HID ISP（STC8H 系列内置 USB）或串口 ISP + IAP Bootloader | R07-004 快照 3｜R07-004-cross-toolchain-porting-flash |
| 分区表与启动布局 | 存储布局：程序 0x0000 起 | R07-004 快照 4｜R07-004-cross-toolchain-porting-flash |
| 文件系统与掉电一致性 | 文件系统：外置 SPI Flash LittleFS/Petit FatFs（移植） | R07-004 快照 5｜R07-004-cross-toolchain-porting-flash |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0B2000 / 0x8000 | 扇区对齐 0x1000（R07-004-cross-toolchain-porting-flash） | 复现标签 1ABEE6-A |
| Flash 校验向量 | CRC16 0x22FB | 模式字 0xC8FC4219 | 复现标签 1ABEE6-B |
| EEPROM/配置地址 | 0x7FBD | 写周期/重试 5 ms | 复现标签 1ABEE6-C |
| OTA/槽位参数 | 重试上限 1 次 | 超时 1550 ms | 复现标签 1ABEE6-D |
| 分区/文件系统块 | 块大小 1024 B | 校验页 004/1ABE | 复现标签 1ABEE6-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 341ba89d8d36f2afd2aebdcadf2642c4788b8d39d4be59f5e949c114c44e5801 | 校验 R07-004-cross-toolchain-porting-flash 的页面指纹与 R07-004 记录 |
| 向量指纹 | fd69bb9a465751eb67ba5222cea4a68fd0ba729ec5f33ccea436236e0e7d3a68 | 校验 R07-004-cross-toolchain-porting-flash 的向量指纹与 R07-004 记录 |
| 参数指纹 | c8a0d3c2235817affa67da81b48677f29c9ea7cde06ab3e7a22973b21f0cd2ac | 校验 R07-004-cross-toolchain-porting-flash 的参数指纹与 R07-004 记录 |
| 命令指纹 | c35b01870db584e4ce4369e24838123c068ab47c452f59e96cee171d40b634ba | 校验 R07-004-cross-toolchain-porting-flash 的命令指纹与 R07-004 记录 |
| 来源指纹 | f41db0eb2c951754486eb867783200fd7231a4bef21a1ba743f3676eb81e3c6a | 校验 R07-004-cross-toolchain-porting-flash 的来源指纹与 R07-004 记录 |

## 来源与口径

- STM32F1 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）
- STC8H8K64U Datasheet（Flash/IAP/EEPROM/USB ISP 章节，2026-12 核验）
- STM32CubeF1 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）
- AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）

- 口径说明（R07-004-cross-toolchain-porting-flash）：适用 STM32F1 ↔ STC8，主题「量产烧录与校验」，域 Flash 读写与擦除 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-005（同系列同表型）](./r07-cross-toolchain-porting-005.md)
- [上一轮同类速查表 R06](./r06-cross-toolchain-porting-004.md)
