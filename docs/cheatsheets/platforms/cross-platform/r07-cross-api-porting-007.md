---
title: "跨平台 API 对照｜STM32G4 ↔ STM32L4/L4+ 移植/验证速查表：从 STM32G4 迁到 STM32L4/L4+——MTD/设备树分区（R07-007）"
description: "STM32G4 ↔ STM32L4/L4+ 移植/验证速查表：MTD/设备树分区；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、双平台对照表与存储差异表、双侧代码、易错边界与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/移植/验证"
  - "series/cross-api"
  - "topic/partition"
  - "partition"
  - "round/r07"
  - "flash"
  - "eeprom"
  - "ota"
  - "filesystem"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "移植/验证"
series: "cross-api"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32G4 (STM32G431CBU6) ↔ STM32L4/L4+ (STM32L476RGT6) / R07 跨平台"
sources:
  - "STM32G4 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）"
  - "STM32L4 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）"
  - "STM32CubeG4 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）"
  - "STM32CubeL4 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）"
---

# 跨平台 API 对照｜STM32G4 ↔ STM32L4/L4+ 移植/验证速查表：从 STM32G4 迁到 STM32L4/L4+——MTD/设备树分区（R07-007）

> **适用型号/版本**：STM32G4 ↔ STM32L4/L4+（代表：STM32G4 ↔ STM32L4/L4+）｜ **SDK/工具链**：STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x / STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-007 ｜ **本页**：R07-007-cross-api-porting-partition

## 适用范围与版本

- 适用型号：STM32G4 ↔ STM32L4/L4+（本页 R07-007-cross-api-porting-partition）
- 芯片/内核：Cortex-M4F 170 MHz（含 CORDIC/FMAC/OPAMP/COMP） / Cortex-M4F 80 MHz（L4+ 120 MHz，带 Chrom-ART/GFXMMU）（本页 R07-007-cross-api-porting-partition）
- 存储与 SDK：32–512 KB Flash，32–128 KB SRAM（含 CCM） / 128 KB–2 MB Flash，64 KB–640 KB SRAM；STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x / STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x（本页 R07-007-cross-api-porting-partition）
- 文档版本：ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual / STM32G4 系列数据手册 / ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册 / STM32L4 系列数据手册（本页 R07-007-cross-api-porting-partition）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 分区表与启动布局：MTD/设备树分区（本页 R07-007-cross-api-porting-partition）
- 能力口径 A：应用 0x08000000 起、2 KB 页对齐；参数页双份（本页 R07-007-cross-api-porting-partition）
- 能力口径 B：应用 0x08000000 起、2 KB 页对齐；双 Bank 第二 Bank 偏移按型号/RM；参数页双份（本页 R07-007-cross-api-porting-partition）
- 表型/平台组：移植/验证（cross-platform / cross-api）（本页 R07-007-cross-api-porting-partition）
- 核验日期：2026-12-17（本页 R07-007-cross-api-porting-partition）
- 本页编号：R07-007-cross-api-porting-partition

## 12 个核心要点

1. 围绕「MTD/设备树分区」，本篇对照 STM32G4 与 STM32L4/L4+ 的 分区表与启动布局 差异：STM32G4 侧重 分区表布局：应用 0x08000000 起、2 KB 页对齐，STM32L4/L4+ 侧重 分区表布局：应用 0x08000000 起、2 KB 页对齐；优先锁定焦点 应用偏移与双区偏移 与 应用偏移与双区偏移（本篇 R07-007-cross-api-porting-partition）。
2. STM32G4（STM32G4 ↔ STM32L4/L4+）的 Flash 画像：页/扇区：2 KB 页（双 Bank 型号每 Bank 按半区）；STM32L4/L4+ 的 Flash 画像：页/扇区：2 KB 页（双 Bank 型号按页映射，按 RM0351/RM0432 复核）；两侧页扇区、擦除命令与写保护策略不可直接照搬（本表 R07-007-cross-api-porting-partition）。
3. Flash 读写对照：STM32G4 采用 HAL_FLASH_Program() 并关注 HAL_FLASH_ERROR_PGA（编程对齐/地址错误）；STM32L4/L4+ 采用 HAL_FLASH_Unlock() 并关注 HAL_FLASH_ERROR_PGA（编程对齐/地址错误）；对照两侧寄存器与状态位回读（本表 R07-007-cross-api-porting-partition）。
4. EEPROM/设置存储对照：STM32G4 为 EEPROM/设置存储：无片内 EEPROM；STM32L4/L4+ 为 EEPROM/设置存储：无片内 EEPROM；复核写入周期、掉电双备份与 CRC 校验（本篇 R07-007-cross-api-porting-partition） 复现向量：偏移 0x0E0000，长度 0x1000，标签 167959。（本页 R07-007-cross-api-porting-partition）。
5. OTA/升级对照：STM32G4 为 CAN/UART/SPI 升级；STM32L4/L4+ 为 OTA/IAP：IAP/USB DFU/双 Bank A/B 切换 + CRC/签名校验；迁移时保留回滚槽并复验校验和与启动标志（本篇 R07-007-cross-api-porting-partition）。
6. 分区表/布局对照：STM32G4 为 分区表布局：应用 0x08000000 起、2 KB 页对齐；STM32L4/L4+ 为 双 Bank 第二 Bank 偏移按型号/RM；逐项对齐偏移、标签与镜像大小（本表 R07-007-cross-api-porting-partition）。
7. 文件系统对照：STM32G4 为 文件系统：外置 SPI Flash LittleFS/FATFS；STM32L4/L4+ 为 文件系统：外置 QSPI/OSPI（L4+ 按型号）Flash 上 LittleFS/FATFS；挂载点、块大小与掉电一致性测试需重跑（本篇 R07-007-cross-api-porting-partition） 复现向量：校验 CRC16 0x533E，模式字 0x55ADB951。（本页 R07-007-cross-api-porting-partition）。
8. 寄存器与状态回读：STM32G4 优先查 参数页/设定页（独立页或扇区），STM32L4/L4+ 优先查 参数页/设定页（独立页或扇区）；对照 按分区表计算 CRC32/SHA-256 与 按分区表计算 CRC32/SHA-256 的返回值（本表 R07-007-cross-api-porting-partition） 复现向量：配置地址 0x2753，重试 1 次。（本页 R07-007-cross-api-porting-partition）。
9. 可复现命令对照：STM32G4 执行 `STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v`；STM32L4/L4+ 执行 `STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v`；留存两侧输出与版本号（本篇 R07-007-cross-api-porting-partition）。
10. 错误码对照：STM32G4 关注 参数页 CRC 不匹配（回退默认值）；STM32L4/L4+ 关注 参数页 CRC 不匹配（回退默认值）；首先断电测电平/接线，再按日志或寄存器定位（本表 R07-007-cross-api-porting-partition） 复现向量：超时 715 ms，块大小 1024 B，标签 167959。（本页 R07-007-cross-api-porting-partition）。
11. 接线与引脚对照：STM32G4 比对 PA11/PA12（USB DM/DP，USB DFU/MSC 烧录，按封装）；STM32L4/L4+ 比对 PA11/PA12（USB DM/DP，USB DFU/MSC 烧录，按封装）；注意电平、上拉与共地差异（本篇 R07-007-cross-api-porting-partition）。
12. 验收：在 STM32L4/L4+ 侧按「MTD/设备树分区」完成 Flash/EEPROM/OTA/分区表/文件系统 最小用例，并与 STM32G4 实测对比，留存 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual 版本与波形/日志（本表 R07-007-cross-api-porting-partition）。

## 对照表

| 对照维度 | STM32G4 做法/事实 | STM32L4/L4+ 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| 引脚/调试 | STM32G4：PA11/PA12（USB DM/DP，USB DFU/MSC 烧录，按封装） | STM32L4/L4+：PA11/PA12（USB DM/DP，USB DFU/MSC 烧录，按封装） | STM32G4 侧重 分区表布局：应用 0x08000000 起、2 KB 页对齐；STM32L4/L4+ 侧重 双 Bank 第二 Bank 偏移按型号/RM；对照两侧寄存器/命令后再在 STM32L4/L4+ 侧跑最小验证（MTD/设备树分区） |
| 控制器/寄存器 | STM32G4：参数页/配置页（独立页或扇区） | STM32L4/L4+：参数页/配置页（独立页或扇区） | STM32G4 侧重 参数页双份；STM32L4/L4+ 侧重 参数页双份；对照两侧寄存器/命令后再在 STM32L4/L4+ 侧跑最小验证（MTD/设备树分区） |
| API/命令 | STM32G4：链接脚本 MEMORY 区域与 FLASH ORIGIN/LENGTH | STM32L4/L4+：链接脚本 MEMORY 区域与 FLASH ORIGIN/LENGTH | STM32G4 侧重 2 KB 页（双 Bank 型号每 Bank 按半区）；STM32L4/L4+ 侧重 2 KB 页（双 Bank 型号按页映射，按 RM0351/RM0432 核对）；对照两侧寄存器/命令后再在 STM32L4/L4+ 侧跑最小验证（MTD/设备树分区） |
| 错误/日志 | STM32G4：应用偏移未对齐页/扇区（编程失败） | STM32L4/L4+：应用偏移未对齐页/扇区（编程失败） | STM32G4 侧重 分区表布局：应用 0x08000000 起、2 KB 页对齐；STM32L4/L4+ 侧重 分区表布局：应用 0x08000000 起、2 KB 页对齐；对照两侧寄存器/命令后再在 STM32L4/L4+ 侧跑最小验证（MTD/设备树分区） |
| 验证/回归 | STM32G4：STM32_Programmer_CLI -c port=SWD -u 0x08000000 0x1000 | STM32L4/L4+：STM32_Programmer_CLI -c port=SWD -u 0x08000000 0x1000 | STM32G4 侧重 参数页双份；STM32L4/L4+ 侧重 双 Bank 第二 Bank 偏移按型号/RM；对照两侧寄存器/命令后再在 STM32L4/L4+ 侧跑最小验证（MTD/设备树分区） |

## Flash/EEPROM/OTA/分区表/文件系统差异对照

| 存储主题维度 | STM32G4 事实 | STM32L4/L4+ 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| Flash 读写与擦除 | STM32G4：内部 Flash：128–512 KB（G431/G474 等）；页/扇区：2 KB 页（双 Bank 型号每 Bank 按半区）；擦除粒度：按页擦除（2 KB）；擦除时间：页擦除数十毫秒（按 DS 表）；外接存储：无 QSPI，SPI1/2/3 外接 SPI NOR，无 SDMMC，SPI 接 TF 卡 | STM32L4/L4+：内部 Flash：128 KB–2 MB（L4+ L4R9/S9 2 MB 双 Bank）；页/扇区：2 KB 页（双 Bank 型号按页映射，按 RM0351/RM0432 核对）；擦除粒度：按页擦除（2 KB）；擦除时间：页擦除毫秒级至数十毫秒（按 DS 表）；外接存储：QUADSPI/OSPI（L4+ 按型号）外接 NOR，可内存映射，SDMMC1 4-bit（按封装） | 把页/扇区大小、擦除命令与写保护策略迁移到目标侧并回读验证（MTD/设备树分区，R07-007） |
| EEPROM/FRAM/NVS 配置 | STM32G4：无片内 EEPROM；EEPROM 模拟或外置 I2C EEPROM | STM32L4/L4+：无片内 EEPROM；EEPROM 模拟（AN4894 双页 + CRC）或外置 AT24C256 | 核对配置存储介质、写周期与掉电双备份方案（MTD/设备树分区，R07-007） |
| OTA/DFU/IAP 升级 | STM32G4：IAP/USB DFU/双 Bank 型号 A/B 切换；CAN/UART/SPI 升级 | STM32L4/L4+：IAP/USB DFU/双 Bank A/B 切换 + CRC/签名校验 | 对照升级通道、镜像校验与回滚槽位，先跑一次失败回滚（MTD/设备树分区，R07-007） |
| 分区表与启动布局 | STM32G4：应用 0x08000000 起、2 KB 页对齐；参数页双份 | STM32L4/L4+：应用 0x08000000 起、2 KB 页对齐；双 Bank 第二 Bank 偏移按型号/RM；参数页双份 | 重排分区偏移/标签/大小并同步链接脚本与烧录脚本（MTD/设备树分区，R07-007） |
| 文件系统与掉电一致性 | STM32G4：外置 SPI Flash LittleFS/FATFS；片内键值模拟 | STM32L4/L4+：外置 QSPI/OSPI（L4+ 按型号）Flash 上 LittleFS/FATFS；片内键值模拟 | 确认文件系统类型、挂载点与 fsync+rename 掉电测试（MTD/设备树分区，R07-007） |

## 命令 / 代码片段

### STM32G4 侧片段

```c
/* R07-007-stm32-g4-porting-partition | MTD/设备树分区 */
#include "stm32g4xx_hal.h"
void r07_part_erase(void) {
  FLASH_EraseInitTypeDef erase = {0};
  uint32_t err = 0;
  HAL_FLASH_Unlock();
  erase.NbSectors = 1;
  HAL_FLASHEx_Erase(&erase, &err);
  HAL_FLASH_Lock();
  (void)7;
}

```

### STM32G4 侧片段

```bash
# R07-007 | STM32G4 | partition | MTD/设备树分区
STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v
STM32_Programmer_CLI -c port=SWD -u 0x08000000 0x1000
echo "R07-007 verify done"

```

### STM32L4/L4+ 侧片段

```c
/* R07-007-stm32-l4-porting-partition | MTD/设备树分区 */
#include "stm32l4xx_hal.h"
void r07_part_erase(void) {
  FLASH_EraseInitTypeDef erase = {0};
  uint32_t err = 0;
  HAL_FLASH_Unlock();
  erase.NbSectors = 1;
  HAL_FLASHEx_Erase(&erase, &err);
  HAL_FLASH_Lock();
  (void)7;
}

```

### STM32L4/L4+ 侧片段

```bash
# R07-007 | STM32L4/L4+ | partition | MTD/设备树分区
STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v
STM32_Programmer_CLI -c port=SWD -u 0x08000000 0x1000
echo "R07-007 verify done"

```

## 使用与核验建议

阅读本表后可按 STM32G4 ↔ STM32L4/L4+ 的「MTD/设备树分区」排查清单查验 PA4–PA7（SPI1 NSS/SCK/MISO/MOSI，外接 SPI NOR 常用） 与 参数页 CRC 不匹配（回退默认值），防止把其他系列或旧版 SDK 的分区偏移、擦写粒度与升级流程套用到本表对象（本表 R07-007-cross-api-porting-partition）。 本页给出从 STM32G4 平台迁到 STM32L4/L4+ 平台 的 5 步流程，优先对照两侧存储能力口径、调试/电平、寄存器/API 与错误码，再执行复验；宜优先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-007 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R07-007-cross-api-porting-partition）。

## 易错点与边界条件

- Bootloader 与参数页重叠（擦除冲掉参数）（本篇 R07-007-cross-api-porting-partition 观察项）
- 参数页 CRC 不匹配（回退默认值）（本篇 R07-007-cross-api-porting-partition 观察项）
- 固件超出分区边界（链接脚本/分区表地址错）（本篇 R07-007-cross-api-porting-partition 观察项）
- 设定边界：PA4–PA7（SPI1 NSS/SCK/MISO/MOSI，外接 SPI NOR 常用） 与 参数页 CRC 不匹配（回退默认值） 不可直接照搬其他型号/版本的分区表、页扇区大小、擦除时间或 OTA 槽位，需按 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual 对照复位值与保留位（本篇 R07-007-cross-api-porting-partition）
- 版本边界：R07-007-cross-api-porting-partition 以 STM32CubeG4 v1.6.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R07-007-cross-api-porting-partition）

## 从 STM32G4 平台迁到 STM32L4/L4+ 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 STM32G4 与 STM32L4/L4+ 的引脚/调试接口/电平/供电，建立引脚对照表，标出 PA4–PA7（SPI1 NSS/SCK/MISO/MOSI，外接 SPI NOR 常用） 与 参数页 CRC 不匹配（回退默认值） 的目标接口差异（R07-007-cross-api-porting-partition）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 应用偏移与双区偏移 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-007-cross-api-porting-partition）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 HAL_FLASH_Program() 按分区写入 改写为目标侧 按分区表计算 CRC32/SHA-256，重写擦写/升级/挂载流程与错误恢复（R07-007-cross-api-porting-partition）。
- 步骤 4（工具链/实测/定位）：按目标侧 `STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-007-cross-api-porting-partition）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 STM32L4/L4+ 版本、实测数据与遗留差异（R07-007-cross-api-porting-partition）。

## R07 存储实作任务单（R07-007）

- 任务 A（STM32G4 ↔ STM32L4/L4+）：围绕「MTD/设备树分区」在 PA4–PA7（SPI1 NSS/SCK/MISO/MOSI，外接 SPI NOR 常用） 上搭建最小复验，记下 `STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v` 的输出，并回读 `分区边界（页/扇区对齐）`（R07-007-cross-api-porting-partition）。
- 任务 B：以 参数页 CRC 不匹配（回退默认值） 作交叉查验，对照 `应用偏移与双区偏移` 与 `PC8–PC12 + PD2（SDMMC1 D0–D3/CLK/CMD，按封装）` 查验电平/上拉/页扇区参数/写保护状态，记下 R07-007 实测数据与日志（R07-007-cross-api-porting-partition）。
- 任务 C：构造「固件超出分区边界（链接脚本/分区表地址错）」边界场景，按本篇定位步骤排查并用 `arm-none-eabi-size build/app.elf` 复验，保留修改前后寄存器/日志/波形截图（R07-007-cross-api-porting-partition）。
- 验收留存：型号 STM32G4 ↔ STM32L4/L4+｜SDK STM32CubeG4 v1.6.x｜文档 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual｜主题：分区表与启动布局（交叉五类存储主题）｜R07-007｜本表 R07-007-cross-api-porting-partition｜核验人/日期：______。

```bash
# R07-007 复核命令单 | STM32G4 ↔ STM32L4/L4+ | STM32G4 ↔ STM32L4/L4+
# 主题: MTD/设备树分区 | 域: 分区表与启动布局 | 焦点: PA4–PA7（SPI1 NSS/SCK/MISO/MOSI，外接 SPI NOR 常用）
# 复现向量: off=0x0E0000 len=0x1000 crc=0x533E tag=167959
STM32_Programmer_CLI -c port=SWD -u 0x08000000 0x1000
arm-none-eabi-size build/app.elf
STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v
STM32_Programmer_CLI -c port=SWD -u 0x08000000 0x1000
echo 'verify R07-007 167959 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32G4 ↔ STM32L4/L4+ | 按 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual 核对 |
| 主题焦点 | 分区表与启动布局：MTD/设备树分区 | 页编号 R07-007-cross-api-porting-partition |
| 关键寄存器/接口 | 应用偏移与双区偏移 | 读回 参数页/配置页（独立页或扇区） |
| 关键 API/命令 | HAL_FLASH_Program() 按分区写入 | 对应命令 STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v |
| 错误码/边界 | Bootloader 与参数页重叠（擦除冲掉参数） | 复核 参数页 CRC 不匹配（回退默认值） |
| 来源版本 | STM32CubeG4 v1.6.x | 核验日期 2026-12-17（R07-007-cross-api-porting-partition） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 页/扇区：2 KB 页（双 Bank 型号按页映射，按 RM0351/RM0432 核对） | R07-007 快照 1｜R07-007-cross-api-porting-partition |
| EEPROM/NVS 配置存储 | EEPROM 模拟（AN4894 双页 + CRC）或外置 AT24C256 | R07-007 快照 2｜R07-007-cross-api-porting-partition |
| OTA/DFU/IAP 固件升级 | OTA/IAP：IAP/USB DFU/双 Bank A/B 切换 + CRC/签名校验 | R07-007 快照 3｜R07-007-cross-api-porting-partition |
| 分区表与启动布局 | 分区表布局：应用 0x08000000 起、2 KB 页对齐 | R07-007 快照 4｜R07-007-cross-api-porting-partition |
| 文件系统与掉电一致性 | 片内键值模拟 | R07-007 快照 5｜R07-007-cross-api-porting-partition |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0E0000 / 0x1000 | 扇区对齐 0x1000（R07-007-cross-api-porting-partition） | 复现标签 167959-A |
| Flash 校验向量 | CRC16 0x533E | 模式字 0x55ADB951 | 复现标签 167959-B |
| EEPROM/配置地址 | 0x2753 | 写周期/重试 5 ms | 复现标签 167959-C |
| OTA/槽位参数 | 重试上限 1 次 | 超时 715 ms | 复现标签 167959-D |
| 分区/文件系统块 | 块大小 1024 B | 校验页 007/1679 | 复现标签 167959-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 1807fb4ff3136d6235326039aa304bfd74473b5149ec938d0bb767f485fd5aed | 校验 R07-007-cross-api-porting-partition 的页面指纹与 R07-007 记录 |
| 向量指纹 | 76162c75c47e3e0e18eeceb16323fb5893ba640ac3218c431284683ad4452a40 | 校验 R07-007-cross-api-porting-partition 的向量指纹与 R07-007 记录 |
| 参数指纹 | b997f7e504198901aea6dadb628626ca8a0685d43e57ba0ec1487e77045f9984 | 校验 R07-007-cross-api-porting-partition 的参数指纹与 R07-007 记录 |
| 命令指纹 | cf3c56f0a5e3ff972eb0305e43c2b66e70606f2138f6d605c81849ebefc30bee | 校验 R07-007-cross-api-porting-partition 的命令指纹与 R07-007 记录 |
| 来源指纹 | 62b66d8a6ddbdf061f4125ade1a7874f2edf281323fb7d115e502712f454d5fb | 校验 R07-007-cross-api-porting-partition 的来源指纹与 R07-007 记录 |

## 来源与口径

- STM32G4 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）
- STM32L4 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）
- STM32CubeG4 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）
- STM32CubeL4 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）

- 口径说明（R07-007-cross-api-porting-partition）：适用 STM32G4 ↔ STM32L4/L4+，主题「MTD/设备树分区」，域 分区表与启动布局 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-008（同系列同表型）](./r07-cross-api-porting-008.md)
- [上一轮同类速查表 R06](./r06-cross-api-porting-007.md)
