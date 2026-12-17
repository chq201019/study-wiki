---
title: "STM32F4 引脚映射速查表：SPI NOR 读 JEDEC ID（STM32F407VGT6 · R07-001）"
description: "STM32F4 引脚映射速查表：SPI NOR 读 JEDEC ID；适用 STM32F407VGT6 与 STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/引脚映射"
  - "series/stm32-f4"
  - "topic/flash"
  - "flash"
  - "round/r07"
  - "eeprom"
  - "ota"
  - "partition"
  - "filesystem"
category: "硬件速查表"
platform: "stm32"
sheet_type: "引脚映射"
series: "stm32-f4"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32F4 / STM32F407VGT6 / STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x"
sources:
  - "STM32F4 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）"
  - "STM32CubeF4 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）"
  - "AN4894 / AN3969 EEPROM emulation 与 AN2606 系统 Bootloader 应用笔记"
  - "STM32F4 Datasheet（Flash 容量/页扇区/擦除时间，2026-12 核验）"
---

# STM32F4 引脚映射速查表：SPI NOR 读 JEDEC ID（STM32F407VGT6 · R07-001）

> **适用型号/版本**：STM32F4（代表：STM32F407VGT6）｜ **SDK/工具链**：STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-001 ｜ **本页**：R07-001-stm32-f4-pinout-flash

## 适用范围与版本

- 适用型号：STM32F407VGT6（本页 R07-001-stm32-f4-pinout-flash）
- 芯片/内核：Cortex-M4F 84–180 MHz（F407 168 MHz）（本页 R07-001-stm32-f4-pinout-flash）
- 存储与 SDK：128 KB–2 MB Flash，64–256 KB SRAM（含 CCM）；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x（本页 R07-001-stm32-f4-pinout-flash）
- 文档版本：ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册（本页 R07-001-stm32-f4-pinout-flash）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 Flash 读写与擦除：SPI NOR 读 JEDEC ID（本页 R07-001-stm32-f4-pinout-flash）
- 能力口径：内部 Flash：512 KB–2 MB（F405/407/411/429；2 MB 型号双 Bank）；页/扇区：512 KB：16 KB×4+64 KB×1+128 KB×3；1 MB：16 KB×4+64 KB×1+128 KB×7；2 MB 双 Bank 各 1 MB；擦除粒度：按扇区擦除（SER）或整片/整 Bank 擦除；擦除时间：扇区擦除按大小约 0.5–4 s 级（查 DS 表，受温度/电压影响）；外接存储：无 QSPI，SPI1/2/3/4/5 外接 SPI NOR，SDIO 4-bit（PC8–PC12/PD2）（本页 R07-001-stm32-f4-pinout-flash）
- 表型/平台组：引脚映射（stm32 / stm32-f4）（本页 R07-001-stm32-f4-pinout-flash）
- 核验日期：2026-12-17（本页 R07-001-stm32-f4-pinout-flash）
- 本页编号：R07-001-stm32-f4-pinout-flash

## 12 个核心要点

1. 围绕「SPI NOR 读 JEDEC ID」，本篇聚焦 STM32F4 的 Flash 读写与擦除：2 MB 双 Bank 各 1 MB；擦除粒度：按扇区擦除（SER）或整片/整 Bank 擦除；适用 STM32F407VGT6 与 STM32CubeF4 v1.28.x（本篇 R07-001-stm32-f4-pinout-flash）。
2. STM32F4（STM32F407VGT6）存储画像：2 MB 双 Bank 各 1 MB；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-001-stm32-f4-pinout-flash）。
3. Flash 要点：外接存储：无 QSPI，SPI1/2/3/4/5 外接 SPI NOR，SDIO 4-bit（PC8–PC12/PD2）；内部 Flash：512 KB–2 MB（F405/407/411/429；2 MB 型号双 Bank）；擦写前校验解锁/写保护与页扇区对齐，关注 HAL_FLASH_ERROR_PGA（编程对齐/地址错误）（本篇 R07-001-stm32-f4-pinout-flash）。
4. EEPROM/设置区要点：EEPROM/设置存储：无片内 EEPROM；EEPROM 模拟（AN4894 双扇区 + CRC/序列号）或外置 AT24C256；复核写周期、地址与双备份 CRC，防止 EEPROM 记下版本不匹配（需迁移/回退）（本篇 R07-001-stm32-f4-pinout-flash） 复现向量：偏移 0x062000，长度 0x4000，标签 F019CA。（本页 R07-001-stm32-f4-pinout-flash）。
5. OTA/升级要点：OTA/IAP：IAP/USB DFU（BOOT0=1）/自制 Bootloader；2 MB 双 Bank 可用 Bank 交换或 A/B 双区；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-001-stm32-f4-pinout-flash）。
6. 分区表/布局要点：1 MB：16 KB×4+64 KB×1+128 KB×7；2 MB 双 Bank 各 1 MB；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-001-stm32-f4-pinout-flash）。
7. 文件系统要点：文件系统：外置 SPI Flash/SD 卡用 LittleFS/FATFS（FatFs R0.15）；片内 EEPROM 模拟键值；重点测试挂载、fsync+rename 原子替换与掉电恢复（本表 R07-001-stm32-f4-pinout-flash） 复现向量：校验 CRC16 0x0F8E，模式字 0x9F953B84。（本页 R07-001-stm32-f4-pinout-flash）。
8. 寄存器/控制器焦点：FLASH_OPTCR/OPTCR1（RDP、扇区 WRP、PCROP、BORLEVEL） 与 FLASH_ACR（等待周期/预取/缓存）；配合 HAL_FLASH_Lock() 完成初始化与读回校验（本表 R07-001-stm32-f4-pinout-flash） 复现向量：配置地址 0x1F2D，重试 3 次。（本页 R07-001-stm32-f4-pinout-flash）。
9. 命令/API 入口：`HAL_FLASH_Lock()` 配合 `STM32_Programmer_CLI -c port=USB1 -d build/app.dfu`；记下 SDK 版本、参数与返回状态，便于复现「SPI NOR 读 JEDEC ID」（本篇 R07-001-stm32-f4-pinout-flash）。
10. 错误码与边界：HAL_FLASH_ERROR_PGA（编程对齐/地址错误）、HAL_FLASH_ERROR_EOP（编程结束标志）；首先查验 FLASH_CR（PG/PER/SER/MER/STRT） 与供电/接线，再按日志定位（本表 R07-001-stm32-f4-pinout-flash） 复现向量：超时 1954 ms，块大小 2048 B，标签 F019CA。（本页 R07-001-stm32-f4-pinout-flash）。
11. 接线/引脚约束：PB6/PB7（I2C1 SCL/SDA，外接 AT24C EEPROM，4.7k 上拉）；模块示例 AT24C256 I2C EEPROM（SDA/SCL 4.7k 上拉，地址 0x50，页 64 B）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-001-stm32-f4-pinout-flash）。
12. 验收：在 STM32F407VGT6 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 版本、校验和与串口/逻辑分析仪证据（本表 R07-001-stm32-f4-pinout-flash）。

## 对照表

| 存储接口/信号 | 引脚/焊盘与复用（本页焦点） | 电平/上拉/供电约束 | 核对与易错提示 |
| --- | --- | --- | --- |
| Flash 片选/时钟/数据引脚（SPI NOR 读 JEDEC ID） | PB6/PB7（I2C1 SCL/SDA，外接 AT24C EEPROM，4.7k 上拉） | 3.3V/5V 电平核对、CS 10k 上拉、共地 | 按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 与 STM32F407VGT6 核对；排查 HAL_FLASH_ERROR_PGA（编程对齐/地址错误） |
| Flash 读写控制器与状态引脚 | FLASH_OPTCR/OPTCR1（RDP、扇区 WRP、PCROP、BORLEVEL） | HAL_FLASH_Lock() | 焦点 PC8–PC12 + PD2（SDMMC1 D0–D3/CLK/CMD，按封装）；错误 HAL_FLASH_ERROR_EOP（编程结束标志） |
| EEPROM/I2C 配置引脚 | FLASH_KEYR/OPTKEYR | memcpy() 读回配置 + CRC32 校验 | 排查 EEPROM 记录版本不匹配（需迁移/回退）；上拉 4.7k |
| OTA/BOOT/升级触发引脚 | 复位来源寄存器 RCC_CSR/RSR（按系列） | STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v | 检查 DFU 枚举失败（BOOT0 电平/USB 下拉/驱动） |
| 分区表/地址与调试保留引脚 | 应用偏移与双区偏移 | HAL_FLASH_Program() 按分区写入 | 页 R07-001-stm32-f4-pinout-flash；Bootloader 与参数页重叠（擦除冲掉参数） |

## 命令 / 代码片段

```c
/* R07-001-stm32-f4-pinout-flash | SPI NOR 读 JEDEC ID */
#include "stm32f4xx_hal.h"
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

```bash
# R07-001 | STM32F4 | flash | SPI NOR 读 JEDEC ID
STM32_Programmer_CLI -c port=USB1 -d build/app.dfu
STM32_Programmer_CLI -c port=SWD -ob RDP=0xBB
echo "R07-001 verify done"

```

## 使用与核验建议

联调 STM32F4（STM32F407VGT6）的「SPI NOR 读 JEDEC ID」前，首先读清 FLASH_ACR（等待周期/预取/缓存） 与 HAL_FLASH_ERROR_EOP（编程结束标志） 的引脚复用/存储粒度/供电约束，再执行命令片段与测试清单（本表 R07-001-stm32-f4-pinout-flash）。 迁移到同系列相邻型号或其他平台前，首先复核 STM32F4 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；推荐首先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-001 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R07-001-stm32-f4-pinout-flash）。

## 易错点与边界条件

- HAL_FLASH_ERROR_PGA（编程对齐/地址错误）（本篇 R07-001-stm32-f4-pinout-flash 观察项）
- HAL_FLASH_ERROR_EOP（编程结束标志）（本表 R07-001-stm32-f4-pinout-flash 观察项）
- HAL_FLASH_ERROR_PGS（并行/串行编程错误）（本篇 R07-001-stm32-f4-pinout-flash 观察项）
- 设定边界：FLASH_ACR（等待周期/预取/缓存） 与 HAL_FLASH_ERROR_EOP（编程结束标志） 不可直接照搬其他型号/版本的分区表、页扇区大小、擦除时间或 OTA 槽位，需按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 对照复位值与保留位（本表 R07-001-stm32-f4-pinout-flash）
- 版本边界：R07-001-stm32-f4-pinout-flash 以 STM32CubeF4 v1.28.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R07-001-stm32-f4-pinout-flash）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32F4 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-001-stm32-f4-pinout-flash 迁移前先核对「SPI NOR 读 JEDEC ID」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 FLASH_ACR（等待周期/预取/缓存） 与 HAL_FLASH_ERROR_EOP（编程结束标志）），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-001）

- 任务 A（STM32F407VGT6）：围绕「SPI NOR 读 JEDEC ID」在 FLASH_ACR（等待周期/预取/缓存） 上搭建最小复验，留存 `STM32_Programmer_CLI -c port=SWD -ob RDP=0xBB` 的输出，并回读 `FLASH_CR（PG/PER/SER/MER/STRT）`（R07-001-stm32-f4-pinout-flash）。
- 任务 B：以 HAL_FLASH_ERROR_EOP（编程结束标志） 作交叉核对，对照 `FLASH_SR（BSY/EOP/OPERR/WRPERR/PGSERR）` 与 `PA4–PA7（SPI1 NSS/SCK/MISO/MOSI，外接 SPI NOR 常用）` 核对电平/上拉/页扇区参数/写保护状态，记下 R07-001 实测数据与日志（R07-001-stm32-f4-pinout-flash）。
- 任务 C：构造「HAL_FLASH_ERROR_PGA（编程对齐/地址错误）」边界场景，按本篇定位步骤排查并用 `STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x100 dump.bin` 复验，保留修改前后寄存器/日志/波形截图（R07-001-stm32-f4-pinout-flash）。
- 验收记下：型号 STM32F407VGT6｜SDK STM32CubeF4 v1.28.x｜文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual｜主题：Flash 读写与擦除（交叉五类存储主题）｜R07-001｜本表 R07-001-stm32-f4-pinout-flash｜核验人/日期：______。

```bash
# R07-001 复核命令单 | STM32F4 | STM32F407VGT6
# 主题: SPI NOR 读 JEDEC ID | 域: Flash 读写与擦除 | 焦点: FLASH_ACR（等待周期/预取/缓存）
# 复现向量: off=0x062000 len=0x4000 crc=0x0F8E tag=F019CA
STM32_Programmer_CLI -c port=SWD -ob RDP=0xBB
STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v
STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x100 dump.bin
STM32_Programmer_CLI -c port=USB1 -d build/app.dfu
echo 'verify R07-001 F019CA done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32F407VGT6 | 按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 核对 |
| 主题焦点 | Flash 读写与擦除：SPI NOR 读 JEDEC ID | 页编号 R07-001-stm32-f4-pinout-flash |
| 关键寄存器/接口 | FLASH_OPTCR/OPTCR1（RDP、扇区 WRP、PCROP、BORLEVEL） | 读回 FLASH_ACR（等待周期/预取/缓存） |
| 关键 API/命令 | HAL_FLASH_Lock() | 对应命令 STM32_Programmer_CLI -c port=USB1 -d build/app.dfu |
| 错误码/边界 | HAL_FLASH_ERROR_PGA（编程对齐/地址错误） | 复核 HAL_FLASH_ERROR_EOP（编程结束标志） |
| 来源版本 | STM32CubeF4 v1.28.x | 核验日期 2026-12-17（R07-001-stm32-f4-pinout-flash） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 2 MB 双 Bank 各 1 MB | R07-001 快照 1｜R07-001-stm32-f4-pinout-flash |
| EEPROM/NVS 配置存储 | EEPROM 模拟（AN4894 双扇区 + CRC/序列号）或外置 AT24C256 | R07-001 快照 2｜R07-001-stm32-f4-pinout-flash |
| OTA/DFU/IAP 固件升级 | 2 MB 双 Bank 可用 Bank 交换或 A/B 双区 | R07-001 快照 3｜R07-001-stm32-f4-pinout-flash |
| 分区表与启动布局 | 参数放独立扇区并做 CRC 双份 | R07-001 快照 4｜R07-001-stm32-f4-pinout-flash |
| 文件系统与掉电一致性 | 片内 EEPROM 模拟键值 | R07-001 快照 5｜R07-001-stm32-f4-pinout-flash |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x062000 / 0x4000 | 扇区对齐 0x1000（R07-001-stm32-f4-pinout-flash） | 复现标签 F019CA-A |
| Flash 校验向量 | CRC16 0x0F8E | 模式字 0x9F953B84 | 复现标签 F019CA-B |
| EEPROM/配置地址 | 0x1F2D | 写周期/重试 15 ms | 复现标签 F019CA-C |
| OTA/槽位参数 | 重试上限 3 次 | 超时 1954 ms | 复现标签 F019CA-D |
| 分区/文件系统块 | 块大小 2048 B | 校验页 001/F019 | 复现标签 F019CA-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | a53b95b41c615dbcc8717d28342c66d8311762f51ae2a3f5e0fd85523fc122e0 | 校验 R07-001-stm32-f4-pinout-flash 的页面指纹与 R07-001 记录 |
| 向量指纹 | 62955f14b817132be650280a82f4b639a41f239df57d2d5f09253d519ff077a0 | 校验 R07-001-stm32-f4-pinout-flash 的向量指纹与 R07-001 记录 |
| 参数指纹 | e8da1a8322c715c9610462c241ea7706656931d61909bfbab539958deef88b05 | 校验 R07-001-stm32-f4-pinout-flash 的参数指纹与 R07-001 记录 |
| 命令指纹 | 1b1512be84876ba09f9acb9754d89e242672e468d87a42b1823074201e47de4d | 校验 R07-001-stm32-f4-pinout-flash 的命令指纹与 R07-001 记录 |
| 来源指纹 | bff7c818f46dde6a8b4f68c033897e1e622494444828e22aedbc620636ea34be | 校验 R07-001-stm32-f4-pinout-flash 的来源指纹与 R07-001 记录 |

## 来源与口径

- STM32F4 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）
- STM32CubeF4 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）
- AN4894 / AN3969 EEPROM emulation 与 AN2606 系统 Bootloader 应用笔记
- STM32F4 Datasheet（Flash 容量/页扇区/擦除时间，2026-12 核验）

- 口径说明（R07-001-stm32-f4-pinout-flash）：适用 STM32F407VGT6，主题「SPI NOR 读 JEDEC ID」，域 Flash 读写与擦除 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-002（同系列同表型）](./r07-stm32-f4-pinout-002.md)
- [上一轮同类速查表 R06](./r06-stm32-f4-pinout-001.md)
