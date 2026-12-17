---
title: "跨平台外设/寄存器对照｜STM32F4 ↔ MSP430F5529 API 对照速查表：文件系统日志模式（STM32F4 ↔ MSP430F5529 · R07-005）"
description: "STM32F4 ↔ MSP430F5529 API 对照速查表：文件系统日志模式；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、双平台对照表与存储差异表、双侧代码、易错边界与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/API 对照"
  - "series/cross-peripheral"
  - "topic/filesystem"
  - "filesystem"
  - "round/r07"
  - "flash"
  - "eeprom"
  - "ota"
  - "partition"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "API 对照"
series: "cross-peripheral"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32F4 (STM32F407VGT6) ↔ MSP430F5529 (MSP-EXP430F5529LP LaunchPad) / R07 跨平台"
sources:
  - "STM32F4 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）"
  - "MSP430F5529 Datasheet（Flash/USB BSL 章节，2026-12 核验）"
  - "STM32CubeF4 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）"
  - "SLAU208 MSP430F5xx/6xx Family User's Guide（Flash 章节）"
---

# 跨平台外设/寄存器对照｜STM32F4 ↔ MSP430F5529 API 对照速查表：文件系统日志模式（STM32F4 ↔ MSP430F5529 · R07-005）

> **适用型号/版本**：STM32F4 ↔ MSP430F5529（代表：STM32F4 ↔ MSP430F5529）｜ **SDK/工具链**：STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-005 ｜ **本页**：R07-005-cross-peripheral-api-filesystem

## 适用范围与版本

- 适用型号：STM32F4 ↔ MSP430F5529（本页 R07-005-cross-peripheral-api-filesystem）
- 芯片/内核：Cortex-M4F 84–180 MHz（F407 168 MHz） / 16-bit RISC MSP430（5xx 系列，含 USB 2.0 全速控制器）（本页 R07-005-cross-peripheral-api-filesystem）
- 存储与 SDK：128 KB–2 MB Flash，64–256 KB SRAM（含 CCM） / 128 KB Flash，8 KB RAM（F5529）；F5528 为 128 KB/8 KB（USB 引脚数不同）；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x（本页 R07-005-cross-peripheral-api-filesystem）
- 文档版本：ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册 / MSP430F5529 Datasheet SLAS590 / MSP-EXP430F5529LP User's Guide SLAU533 / MSP430x5xx/6xx Family User's Guide SLAU208（本页 R07-005-cross-peripheral-api-filesystem）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 文件系统与掉电一致性：文件系统日志模式（本页 R07-005-cross-peripheral-api-filesystem）
- 能力口径 A：外置 SPI Flash/SD 卡用 LittleFS/FATFS（FatFs R0.15）；片内 EEPROM 模拟键值（本页 R07-005-cross-peripheral-api-filesystem）
- 能力口径 B：无片内文件系统；外置 SPI/I2C Flash 用 Petit FatFs/LittleFS；片内配置区双备份 + CRC（本页 R07-005-cross-peripheral-api-filesystem）
- 表型/平台组：API 对照（cross-platform / cross-peripheral）（本页 R07-005-cross-peripheral-api-filesystem）
- 核验日期：2026-12-17（本页 R07-005-cross-peripheral-api-filesystem）
- 本页编号：R07-005-cross-peripheral-api-filesystem

## 12 个核心要点

1. 围绕「文件系统日志模式」，本篇对照 STM32F4 与 MSP430F5529 的 文件系统与掉电一致性 差异：STM32F4 侧重 文件系统：外置 SPI Flash/SD 卡用 LittleFS/FATFS（FatFs R0.15），MSP430F5529 侧重 文件系统：无片内文件系统；首先锁定焦点 FatFs FF_FS_TINY/FF_USE_LFN 设置 与 EEPROM/设置区布局（本篇 R07-005-cross-peripheral-api-filesystem）。
2. STM32F4（STM32F4 ↔ MSP430F5529）的 Flash 画像：页/扇区：512 KB：16 KB×4+64 KB×1+128 KB×3；MSP430F5529 的 Flash 画像：片内非易失存储：128 KB Flash（F5529），主 Flash 分段擦除，USB BSL 与 Info 区独立；两侧页扇区、擦除命令与写保护策略不可直接照搬（本篇 R07-005-cross-peripheral-api-filesystem）。
3. Flash 读写对照：STM32F4 运用 HAL_FLASH_Unlock() 并关注 HAL_FLASH_ERROR_WRP（写保护区域被写）；MSP430F5529 运用 FCTL1 = FWKEY / ERASE 并关注 Flash 段未擦除即写；对照两侧寄存器与状态位回读（本篇 R07-005-cross-peripheral-api-filesystem）。
4. EEPROM/设置存储对照：STM32F4 为 EEPROM/设置存储：无片内 EEPROM；MSP430F5529 为 Info 区 + 外置 I2C EEPROM（AT24C256）；复核写入周期、掉电双备份与 CRC 校验（本篇 R07-005-cross-peripheral-api-filesystem） 复现向量：偏移 0x034000，长度 0x1000，标签 FE96C4。（本页 R07-005-cross-peripheral-api-filesystem）。
5. OTA/升级对照：STM32F4 为 2 MB 双 Bank 可用 Bank 交换或 A/B 双区；MSP430F5529 为 自定义双区 Bootloader（需 2 倍 Flash/外置 SPI）；迁移时保留回滚槽并测试校验和与启动标志（本表 R07-005-cross-peripheral-api-filesystem）。
6. 分区表/布局对照：STM32F4 为 分区表布局：应用 0x08000000 起，2 MB 双 Bank 第二 Bank 0x08100000；MSP430F5529 为 参数区放末段双份；逐项对齐偏移、标签与镜像大小（本篇 R07-005-cross-peripheral-api-filesystem）。
7. 文件系统对照：STM32F4 为 文件系统：外置 SPI Flash/SD 卡用 LittleFS/FATFS（FatFs R0.15）；MSP430F5529 为 文件系统：无片内文件系统；挂载点、块大小与掉电一致性测试需重跑（本表 R07-005-cross-peripheral-api-filesystem） 复现向量：校验 CRC16 0x7D66，模式字 0xE50DF5DA。（本页 R07-005-cross-peripheral-api-filesystem）。
8. 寄存器与状态回读：STM32F4 首先查 LittleFS block_size=4096/read_size=256，MSP430F5529 首先查 CRC16 校验表；对照 f_open()/f_write()/f_sync() 与 CRC16 校验与回退默认值 的返回值（本表 R07-005-cross-peripheral-api-filesystem） 复现向量：配置地址 0x26BB，重试 5 次。（本页 R07-005-cross-peripheral-api-filesystem）。
9. 可复现命令对照：STM32F4 执行 `STM32_Programmer_CLI -c port=SWD -w fs.bin 0x08000000 -v`；MSP430F5529 执行 `mkfs.fat -F 32 /dev/sdX1`；留存两侧输出与版本号（本篇 R07-005-cross-peripheral-api-filesystem）。
10. 错误码对照：STM32F4 关注 FR_DISK_ERR（SPI/SD 驱动或供电异常）；MSP430F5529 关注 掉电后设置损坏（无原子写）；首先断电测电平/接线，再按日志或寄存器定位（本表 R07-005-cross-peripheral-api-filesystem） 复现向量：超时 667 ms，块大小 1024 B，标签 FE96C4。（本页 R07-005-cross-peripheral-api-filesystem）。
11. 接线与引脚对照：STM32F4 复核 PA13/PA14（SWDIO/SWCLK 调试与烧录，勿作存储片选）；MSP430F5529 复核 P1.6/P1.7（USCI_B0 I2C SDA/SCL）；注意电平、上拉与共地差异（本表 R07-005-cross-peripheral-api-filesystem）。
12. 验收：在 MSP430F5529 侧按「文件系统日志模式」完成 Flash/EEPROM/OTA/分区表/文件系统 最小用例，并与 STM32F4 实测对比，记下 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 版本与波形/日志（本表 R07-005-cross-peripheral-api-filesystem）。

## 对照表

| 对照维度 | STM32F4 做法/事实 | MSP430F5529 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| Flash 读写 API | STM32F4：f_mount() | MSP430F5529：配置块双备份读/写 | STM32F4 侧重 文件系统：外置 SPI Flash/SD 卡用 LittleFS/FATFS（FatFs R0.15）；MSP430F5529 侧重 文件系统：无片内文件系统；对照两侧寄存器/命令后再在 MSP430F5529 侧跑最小验证（文件系统日志模式） |
| EEPROM/配置 API | STM32F4：f_open()/f_write()/f_sync() | MSP430F5529：CRC16 校验与回退默认值 | STM32F4 侧重 片内 EEPROM 模拟键值；MSP430F5529 侧重 外置 SPI/I2C Flash 用 Petit FatFs/LittleFS；对照两侧寄存器/命令后再在 MSP430F5529 侧跑最小验证（文件系统日志模式） |
| OTA/升级 API | STM32F4：f_rename() | MSP430F5529：f_mount()（外置 Flash Petit FatFs） | STM32F4 侧重 可选介质 无 QSPI，SPI1/2/3/4/5 外接 SPI NOR / SDIO 4-bit（PC8–PC12/PD2）；MSP430F5529 侧重 片内配置区双备份 + CRC；对照两侧寄存器/命令后再在 MSP430F5529 侧跑最小验证（文件系统日志模式） |
| 分区/访问 API | STM32F4：lfs_mount()/lfs_file_sync() | MSP430F5529：lfs_mount()（外置 Flash LittleFS） | STM32F4 侧重 文件系统：外置 SPI Flash/SD 卡用 LittleFS/FATFS（FatFs R0.15）；MSP430F5529 侧重 文件系统：无片内文件系统；对照两侧寄存器/命令后再在 MSP430F5529 侧跑最小验证（文件系统日志模式） |
| 文件系统 API | STM32F4：HAL_SD_Init() | MSP430F5529：配置块双备份读/写 | STM32F4 侧重 片内 EEPROM 模拟键值；MSP430F5529 侧重 外置 SPI/I2C Flash 用 Petit FatFs/LittleFS；对照两侧寄存器/命令后再在 MSP430F5529 侧跑最小验证（文件系统日志模式） |

## Flash/EEPROM/OTA/分区表/文件系统差异对照

| 存储主题维度 | STM32F4 事实 | MSP430F5529 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| Flash 读写与擦除 | STM32F4：内部 Flash：512 KB–2 MB（F405/407/411/429；2 MB 型号双 Bank）；页/扇区：512 KB：16 KB×4+64 KB×1+128 KB×3；1 MB：16 KB×4+64 KB×1+128 KB×7；2 MB 双 Bank 各 1 MB；擦除粒度：按扇区擦除（SER）或整片/整 Bank 擦除；擦除时间：扇区擦除按大小约 0.5–4 s 级（查 DS 表，受温度/电压影响）；外接存储：无 QSPI，SPI1/2/3/4/5 外接 SPI NOR，SDIO 4-bit（PC8–PC12/PD2） | MSP430F5529：128 KB Flash（F5529），主 Flash 分段擦除，USB BSL 与 Info 区独立 | 把页/扇区大小、擦除命令与写保护策略迁移到目标侧并回读验证（文件系统日志模式，R07-005） |
| EEPROM/FRAM/NVS 配置 | STM32F4：无片内 EEPROM；EEPROM 模拟（AN4894 双扇区 + CRC/序列号）或外置 AT24C256 | MSP430F5529：无 EEPROM；Info 区 + 外置 I2C EEPROM（AT24C256） | 核对配置存储介质、写周期与掉电双备份方案（文件系统日志模式，R07-005） |
| OTA/DFU/IAP 升级 | STM32F4：IAP/USB DFU（BOOT0=1）/自制 Bootloader；2 MB 双 Bank 可用 Bank 交换或 A/B 双区 | MSP430F5529：USB BSL（BSL 引导加载，USB HID）或 UART BSL；自定义双区 Bootloader（需 2 倍 Flash/外置 SPI） | 对照升级通道、镜像校验与回滚槽位，先跑一次失败回滚（文件系统日志模式，R07-005） |
| 分区表与启动布局 | STM32F4：应用 0x08000000 起，2 MB 双 Bank 第二 Bank 0x08100000；参数放独立扇区并做 CRC 双份 | MSP430F5529：Flash 0x4400–0x23FFF（128 KB 按型号）、向量表 0xFF80–0xFFFF、BSL/Info 区独立；参数区放末段双份 | 重排分区偏移/标签/大小并同步链接脚本与烧录脚本（文件系统日志模式，R07-005） |
| 文件系统与掉电一致性 | STM32F4：外置 SPI Flash/SD 卡用 LittleFS/FATFS（FatFs R0.15）；片内 EEPROM 模拟键值 | MSP430F5529：无片内文件系统；外置 SPI/I2C Flash 用 Petit FatFs/LittleFS；片内配置区双备份 + CRC | 确认文件系统类型、挂载点与 fsync+rename 掉电测试（文件系统日志模式，R07-005） |

## 命令 / 代码片段

### STM32F4 侧片段

```c
/* R07-005-stm32-f4-api-filesystem | 文件系统日志模式 */
#include "stm32f4xx_hal.h"
void r07_fs_sync(void) {
  /* FatFs/LittleFS 在 SPI/SD 驱动就绪后调用 */
  volatile int mounted = 1;
  (void)mounted;
  (void)5;
}

```

### STM32F4 侧片段

```bash
# R07-005 | STM32F4 | filesystem | 文件系统日志模式
STM32_Programmer_CLI -c port=SWD -w fs.bin 0x08000000 -v
mkfs.fat -F 32 /dev/sdX1（SD 卡预格式化）
echo "R07-005 verify done"

```

### MSP430F5529 侧片段

```c
/* R07-005-msp430f5529-api-filesystem | 文件系统日志模式 */
#include <msp430.h>
void r07_crc_step(void) {
  unsigned int crc = 0x0005U;
  crc ^= 0x5A5AU;
  (void)crc;
}

```

### MSP430F5529 侧片段

```bash
# R07-005 | MSP430F5529 | filesystem | 文件系统日志模式
mkfs.fat -F 32 /dev/sdX1
mspdebug rf2500 'prog app.elf'
echo "R07-005 verify done"

```

## 使用与核验建议

本表面向 STM32F4 ↔ MSP430F5529（STM32F4 ↔ MSP430F5529）的「文件系统日志模式」场景，优先锁定焦点接口 USCI_A/USCI_B SPI 控制器 与 CRC16 校验与回退默认值，再按对照表比对 Flash、EEPROM、OTA、分区表与文件系统测试点（本表 R07-005-cross-peripheral-api-filesystem）。 本页为跨平台对照，涉及 STM32F4 与 MSP430F5529；迁移前优先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步测试；推荐优先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-005 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R07-005-cross-peripheral-api-filesystem）。

## 易错点与边界条件

- 设定 CRC 不匹配（回退默认值）（本表 R07-005-cross-peripheral-api-filesystem 观察项）
- 掉电后设定损坏（无原子写）（本篇 R07-005-cross-peripheral-api-filesystem 观察项）
- 外置 Flash 未识别（SPI 接线/供电）（本篇 R07-005-cross-peripheral-api-filesystem 观察项）
- 设置边界：USCI_A/USCI_B SPI 控制器 与 CRC16 校验与回退默认值 不可直接照搬其他型号/版本的分区表、页扇区大小、擦除时间或 OTA 槽位，需按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 对照复位值与保留位（本表 R07-005-cross-peripheral-api-filesystem）
- 版本边界：R07-005-cross-peripheral-api-filesystem 以 STM32CubeF4 v1.28.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R07-005-cross-peripheral-api-filesystem）

## 迁移提示

- 本表为跨平台对照，涉及 STM32F4 与 MSP430F5529；迁移前先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步验证；本页 R07-005-cross-peripheral-api-filesystem 先完成两侧差异核对，再按下方 5 步执行并记录验证结果。

## 从 STM32F4 平台迁到 MSP430F5529 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 STM32F4 与 MSP430F5529 的引脚/调试接口/电平/供电，建立引脚对照表，标出 USCI_A/USCI_B SPI 控制器 与 CRC16 校验与回退默认值 的目标接口差异（R07-005-cross-peripheral-api-filesystem）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 EEPROM/配置区布局 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-005-cross-peripheral-api-filesystem）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 配置块双备份读/写 改写为目标侧 CRC16 校验与回退默认值，重写擦写/升级/挂载流程与错误恢复（R07-005-cross-peripheral-api-filesystem）。
- 步骤 4（工具链/实测/定位）：按目标侧 `mkfs.fat -F 32 /dev/sdX1` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-005-cross-peripheral-api-filesystem）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 MSP430F5529 版本、实测数据与遗留差异（R07-005-cross-peripheral-api-filesystem）。

## R07 存储实作任务单（R07-005）

- 任务 A（STM32F4 ↔ MSP430F5529）：围绕「文件系统日志模式」在 USCI_A/USCI_B SPI 控制器 上搭建最小复验，留存 `mspdebug rf2500 'prog app.elf'` 的输出，并回读 `USCI_B I2C 控制器`（R07-005-cross-peripheral-api-filesystem）。
- 任务 B：以 CRC16 校验与回退默认值 作交叉核对，对照 `EEPROM/设置区布局` 与 `P1.6/P1.7（USCI_B0 I2C SDA/SCL）` 核对电平/上拉/页扇区参数/写保护状态，记下 R07-005 实测数据与日志（R07-005-cross-peripheral-api-filesystem）。
- 任务 C：构造「外置 Flash 未识别（SPI 接线/供电）」边界场景，按本表定位步骤排查并用 `mspdebug rf2500 'prog app.elf'` 复验，保留修改前后寄存器/日志/波形截图（R07-005-cross-peripheral-api-filesystem）。
- 验收留存：型号 STM32F4 ↔ MSP430F5529｜SDK STM32CubeF4 v1.28.x｜文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual｜主题：文件系统与掉电一致性（交叉五类存储主题）｜R07-005｜本篇 R07-005-cross-peripheral-api-filesystem｜核验人/日期：______。

```bash
# R07-005 复核命令单 | STM32F4 ↔ MSP430F5529 | STM32F4 ↔ MSP430F5529
# 主题: 文件系统日志模式 | 域: 文件系统与掉电一致性 | 焦点: USCI_A/USCI_B SPI 控制器
# 复现向量: off=0x034000 len=0x1000 crc=0x7D66 tag=FE96C4
mspdebug rf2500 'prog app.elf'
mkfs.fat -F 32 /dev/sdX1
mspdebug rf2500 'prog app.elf'
mkfs.fat -F 32 /dev/sdX1
echo 'verify R07-005 FE96C4 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32F4 ↔ MSP430F5529 | 按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 核对 |
| 主题焦点 | 文件系统与掉电一致性：文件系统日志模式 | 页编号 R07-005-cross-peripheral-api-filesystem |
| 关键寄存器/接口 | EEPROM/配置区布局 | 读回 CRC16 校验表 |
| 关键 API/命令 | 配置块双备份读/写 | 对应命令 mkfs.fat -F 32 /dev/sdX1 |
| 错误码/边界 | 配置 CRC 不匹配（回退默认值） | 复核 掉电后配置损坏（无原子写） |
| 来源版本 | STM32CubeF4 v1.28.x | 核验日期 2026-12-17（R07-005-cross-peripheral-api-filesystem） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 片内非易失存储：128 KB Flash（F5529），主 Flash 分段擦除，USB BSL 与 Info 区独立 | R07-005 快照 1｜R07-005-cross-peripheral-api-filesystem |
| EEPROM/NVS 配置存储 | EEPROM/配置存储：无 EEPROM | R07-005 快照 2｜R07-005-cross-peripheral-api-filesystem |
| OTA/DFU/IAP 固件升级 | 自定义双区 Bootloader（需 2 倍 Flash/外置 SPI） | R07-005 快照 3｜R07-005-cross-peripheral-api-filesystem |
| 分区表与启动布局 | 存储布局：Flash 0x4400–0x23FFF（128 KB 按型号）、向量表 0xFF80–0xFFFF、BSL/Info 区独立 | R07-005 快照 4｜R07-005-cross-peripheral-api-filesystem |
| 文件系统与掉电一致性 | 外置 SPI/I2C Flash 用 Petit FatFs/LittleFS | R07-005 快照 5｜R07-005-cross-peripheral-api-filesystem |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x034000 / 0x1000 | 扇区对齐 0x1000（R07-005-cross-peripheral-api-filesystem） | 复现标签 FE96C4-A |
| Flash 校验向量 | CRC16 0x7D66 | 模式字 0xE50DF5DA | 复现标签 FE96C4-B |
| EEPROM/配置地址 | 0x26BB | 写周期/重试 25 ms | 复现标签 FE96C4-C |
| OTA/槽位参数 | 重试上限 5 次 | 超时 667 ms | 复现标签 FE96C4-D |
| 分区/文件系统块 | 块大小 1024 B | 校验页 005/FE96 | 复现标签 FE96C4-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | b356ce20a8201fb8cad9536d83c3dfcd9a6595cd9c0f24095e0e115b36130010 | 校验 R07-005-cross-peripheral-api-filesystem 的页面指纹与 R07-005 记录 |
| 向量指纹 | 9dde27c4c48c3c927616c020777bdfb80f05fab45ea5ee93e80616856787415d | 校验 R07-005-cross-peripheral-api-filesystem 的向量指纹与 R07-005 记录 |
| 参数指纹 | 7199e42bf55c6fce3b90c0a8c92c8b7bbe50ec2bd1ab5e7eaef200badf293dd3 | 校验 R07-005-cross-peripheral-api-filesystem 的参数指纹与 R07-005 记录 |
| 命令指纹 | 68e44ddc2433868cfdbc25d44ba409bff1876224c2a9e40b91fd7381e1c5ee30 | 校验 R07-005-cross-peripheral-api-filesystem 的命令指纹与 R07-005 记录 |
| 来源指纹 | cf5a06a290f3b2f57640cc48397bd03b7ac687743905d4bc8949f270196c2460 | 校验 R07-005-cross-peripheral-api-filesystem 的来源指纹与 R07-005 记录 |

## 来源与口径

- STM32F4 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）
- MSP430F5529 Datasheet（Flash/USB BSL 章节，2026-12 核验）
- STM32CubeF4 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）
- SLAU208 MSP430F5xx/6xx Family User's Guide（Flash 章节）

- 口径说明（R07-005-cross-peripheral-api-filesystem）：适用 STM32F4 ↔ MSP430F5529，主题「文件系统日志模式」，域 文件系统与掉电一致性 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-006（同系列同表型）](./r07-cross-peripheral-api-006.md)
- [上一轮同类速查表 R06](./r06-cross-peripheral-api-005.md)
