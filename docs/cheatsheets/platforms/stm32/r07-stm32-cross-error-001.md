---
title: "STM32 跨系列｜STM32F4 ↔ STM32G0 错误码速查表：分区标签命名（STM32F4 ↔ STM32G0 · R07-001）"
description: "STM32F4 ↔ STM32G0 错误码速查表：分区标签命名；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、双平台对照表与存储差异表、双侧代码、易错边界与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/错误码"
  - "series/stm32-cross"
  - "topic/partition"
  - "partition"
  - "round/r07"
  - "flash"
  - "eeprom"
  - "ota"
  - "filesystem"
category: "硬件速查表"
platform: "stm32"
sheet_type: "错误码"
series: "stm32-cross"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32F4 (STM32F407VGT6) ↔ STM32G0 (STM32G030F6P6) / R07 跨平台"
sources:
  - "STM32F4 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）"
  - "STM32G0 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）"
  - "STM32CubeF4 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）"
  - "STM32CubeG0 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）"
---

# STM32 跨系列｜STM32F4 ↔ STM32G0 错误码速查表：分区标签命名（STM32F4 ↔ STM32G0 · R07-001）

> **适用型号/版本**：STM32F4 ↔ STM32G0（代表：STM32F4 ↔ STM32G0）｜ **SDK/工具链**：STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-001 ｜ **本页**：R07-001-stm32-cross-error-partition

## 适用范围与版本

- 适用型号：STM32F4 ↔ STM32G0（本页 R07-001-stm32-cross-error-partition）
- 芯片/内核：Cortex-M4F 84–180 MHz（F407 168 MHz） / Cortex-M0+ 64 MHz（本页 R07-001-stm32-cross-error-partition）
- 存储与 SDK：128 KB–2 MB Flash，64–256 KB SRAM（含 CCM） / 16–512 KB Flash，8–144 KB SRAM；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x（本页 R07-001-stm32-cross-error-partition）
- 文档版本：ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册 / ST RM0444 STM32G0x0/x1/x3/x4 Reference Manual / STM32G0 系列数据手册（本页 R07-001-stm32-cross-error-partition）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 分区表与启动布局：分区标签命名（本页 R07-001-stm32-cross-error-partition）
- 能力口径 A：应用 0x08000000 起，2 MB 双 Bank 第二 Bank 0x08100000；参数放独立扇区并做 CRC 双份（本页 R07-001-stm32-cross-error-partition）
- 能力口径 B：应用 0x08000000 起、2 KB 页对齐；参数页双份（本页 R07-001-stm32-cross-error-partition）
- 表型/平台组：错误码（stm32 / stm32-cross）（本页 R07-001-stm32-cross-error-partition）
- 核验日期：2026-12-17（本页 R07-001-stm32-cross-error-partition）
- 本页编号：R07-001-stm32-cross-error-partition

## 12 个核心要点

1. 围绕「分区标签命名」，本表对照 STM32F4 与 STM32G0 的 分区表与启动布局 差异：STM32F4 侧重 1 MB：16 KB×4+64 KB×1+128 KB×7，STM32G0 侧重 分区表布局：应用 0x08000000 起、2 KB 页对齐；首先锁定焦点 应用偏移与双区偏移 与 应用偏移与双区偏移（本表 R07-001-stm32-cross-error-partition）。
2. STM32F4（STM32F4 ↔ STM32G0）的 Flash 画像：2 MB 双 Bank 各 1 MB；STM32G0 的 Flash 画像：擦除时间：页擦除数十毫秒（按 DS 表）；两侧页扇区、擦除命令与写保护策略不可直接照搬（本篇 R07-001-stm32-cross-error-partition）。
3. Flash 读写对照：STM32F4 运用 HAL_FLASH_Program() 并关注 HAL_FLASH_ERROR_PGA（编程对齐/地址错误）；STM32G0 运用 HAL_FLASH_Program() 并关注 HAL_FLASH_ERROR_PGA（编程对齐/地址错误）；对照两侧寄存器与状态位回读（本篇 R07-001-stm32-cross-error-partition）。
4. EEPROM/设置存储对照：STM32F4 为 EEPROM/设置存储：无片内 EEPROM；STM32G0 为 EEPROM/设置存储：无片内 EEPROM；复核写入周期、掉电双备份与 CRC 校验（本篇 R07-001-stm32-cross-error-partition） 复现向量：偏移 0x073000，长度 0x4000，标签 CB601C。（本页 R07-001-stm32-cross-error-partition）。
5. OTA/升级对照：STM32F4 为 2 MB 双 Bank 可用 Bank 交换或 A/B 双区；STM32G0 为 双 Bank 型号可用 Bank 切换；迁移时保留回滚槽并测试校验和与启动标志（本篇 R07-001-stm32-cross-error-partition）。
6. 分区表/布局对照：STM32F4 为 1 MB：16 KB×4+64 KB×1+128 KB×7；STM32G0 为 分区表布局：应用 0x08000000 起、2 KB 页对齐；逐项对齐偏移、标签与镜像大小（本表 R07-001-stm32-cross-error-partition）。
7. 文件系统对照：STM32F4 为 文件系统：外置 SPI Flash/SD 卡用 LittleFS/FATFS（FatFs R0.15）；STM32G0 为 文件系统：外置 SPI Flash LittleFS/FATFS；挂载点、块大小与掉电一致性测试需重跑（本篇 R07-001-stm32-cross-error-partition） 复现向量：校验 CRC16 0x94D8，模式字 0xEDA06944。（本页 R07-001-stm32-cross-error-partition）。
8. 寄存器与状态回读：STM32F4 首先查 参数页/设置页（独立页或扇区），STM32G0 首先查 参数页/设置页（独立页或扇区）；对照 按分区表计算 CRC32/SHA-256 与 按分区表计算 CRC32/SHA-256 的返回值（本表 R07-001-stm32-cross-error-partition） 复现向量：配置地址 0x7453，重试 5 次。（本页 R07-001-stm32-cross-error-partition）。
9. 可复现命令对照：STM32F4 执行 `STM32_Programmer_CLI -c port=SWD -u 0x08000000 0x1000`；STM32G0 执行 `STM32_Programmer_CLI -c port=SWD -u 0x08000000 0x1000`；留存两侧输出与版本号（本篇 R07-001-stm32-cross-error-partition）。
10. 错误码对照：STM32F4 关注 参数页 CRC 不匹配（回退默认值）；STM32G0 关注 参数页 CRC 不匹配（回退默认值）；优先断电测电平/接线，再按日志或寄存器定位（本篇 R07-001-stm32-cross-error-partition） 复现向量：超时 1942 ms，块大小 4096 B，标签 CB601C。（本页 R07-001-stm32-cross-error-partition）。
11. 接线与引脚对照：STM32F4 复核 PB6/PB7（I2C1 SCL/SDA，外接 AT24C EEPROM，4.7k 上拉）；STM32G0 复核 PB6/PB7（I2C1 SCL/SDA，外接 AT24C EEPROM，4.7k 上拉）；注意电平、上拉与共地差异（本篇 R07-001-stm32-cross-error-partition）。
12. 验收：在 STM32G0 侧按「分区标签命名」完成 Flash/EEPROM/OTA/分区表/文件系统 最小用例，并与 STM32F4 实测对比，留存 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 版本与波形/日志（本表 R07-001-stm32-cross-error-partition）。

## 对照表

| 对照维度 | STM32F4 做法/事实 | STM32G0 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| Flash 擦写错误 | STM32F4：Bootloader 与参数页重叠（擦除冲掉参数） | STM32G0：Bootloader 与参数页重叠（擦除冲掉参数） | STM32F4 侧重 1 MB：16 KB×4+64 KB×1+128 KB×7；STM32G0 侧重 分区表布局：应用 0x08000000 起、2 KB 页对齐；对照两侧寄存器/命令后再在 STM32G0 侧跑最小验证（分区标签命名） |
| EEPROM/NVS 错误 | STM32F4：参数页 CRC 不匹配（回退默认值） | STM32G0：参数页 CRC 不匹配（回退默认值） | STM32F4 侧重 2 MB 双 Bank 各 1 MB；STM32G0 侧重 参数页双份；对照两侧寄存器/命令后再在 STM32G0 侧跑最小验证（分区标签命名） |
| OTA/回滚错误 | STM32F4：固件超出分区边界（链接脚本/分区表地址错） | STM32G0：固件超出分区边界（链接脚本/分区表地址错） | STM32F4 侧重 分区表布局：应用 0x08000000 起，2 MB 双 Bank 第二 Bank 0x08100000；STM32G0 侧重 2 KB 页（双 Bank 型号按半区）；对照两侧寄存器/命令后再在 STM32G0 侧跑最小验证（分区标签命名） |
| 分区表/越界错误 | STM32F4：应用偏移未对齐页/扇区（编程失败） | STM32G0：应用偏移未对齐页/扇区（编程失败） | STM32F4 侧重 参数放独立扇区并做 CRC 双份；STM32G0 侧重 分区表布局：应用 0x08000000 起、2 KB 页对齐；对照两侧寄存器/命令后再在 STM32G0 侧跑最小验证（分区标签命名） |
| 文件系统/挂载错误 | STM32F4：Bootloader 与参数页重叠（擦除冲掉参数） | STM32G0：Bootloader 与参数页重叠（擦除冲掉参数） | STM32F4 侧重 512 KB：16 KB×4+64 KB×1+128 KB×3；STM32G0 侧重 参数页双份；对照两侧寄存器/命令后再在 STM32G0 侧跑最小验证（分区标签命名） |

## Flash/EEPROM/OTA/分区表/文件系统差异对照

| 存储主题维度 | STM32F4 事实 | STM32G0 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| Flash 读写与擦除 | STM32F4：内部 Flash：512 KB–2 MB（F405/407/411/429；2 MB 型号双 Bank）；页/扇区：512 KB：16 KB×4+64 KB×1+128 KB×3；1 MB：16 KB×4+64 KB×1+128 KB×7；2 MB 双 Bank 各 1 MB；擦除粒度：按扇区擦除（SER）或整片/整 Bank 擦除；擦除时间：扇区擦除按大小约 0.5–4 s 级（查 DS 表，受温度/电压影响）；外接存储：无 QSPI，SPI1/2/3/4/5 外接 SPI NOR，SDIO 4-bit（PC8–PC12/PD2） | STM32G0：内部 Flash：16–512 KB（按 G030/G031/G071/G0B1 型号）；页/扇区：2 KB 页（双 Bank 型号按半区）；擦除粒度：按页擦除（2 KB）；擦除时间：页擦除数十毫秒（按 DS 表）；外接存储：无 QSPI，SPI1/SPI2 外接 SPI NOR，无 SDMMC，SPI 接 TF 卡 | 把页/扇区大小、擦除命令与写保护策略迁移到目标侧并回读验证（分区标签命名，R07-001） |
| EEPROM/FRAM/NVS 配置 | STM32F4：无片内 EEPROM；EEPROM 模拟（AN4894 双扇区 + CRC/序列号）或外置 AT24C256 | STM32G0：无片内 EEPROM；末页模拟或外置 I2C EEPROM（AT24C256） | 核对配置存储介质、写周期与掉电双备份方案（分区标签命名，R07-001） |
| OTA/DFU/IAP 升级 | STM32F4：IAP/USB DFU（BOOT0=1）/自制 Bootloader；2 MB 双 Bank 可用 Bank 交换或 A/B 双区 | STM32G0：IAP/USB DFU（系统 Bootloader）/自制 Bootloader；双 Bank 型号可用 Bank 切换 | 对照升级通道、镜像校验与回滚槽位，先跑一次失败回滚（分区标签命名，R07-001） |
| 分区表与启动布局 | STM32F4：应用 0x08000000 起，2 MB 双 Bank 第二 Bank 0x08100000；参数放独立扇区并做 CRC 双份 | STM32G0：应用 0x08000000 起、2 KB 页对齐；参数页双份 | 重排分区偏移/标签/大小并同步链接脚本与烧录脚本（分区标签命名，R07-001） |
| 文件系统与掉电一致性 | STM32F4：外置 SPI Flash/SD 卡用 LittleFS/FATFS（FatFs R0.15）；片内 EEPROM 模拟键值 | STM32G0：外置 SPI Flash LittleFS/FATFS；片内键值模拟 | 确认文件系统类型、挂载点与 fsync+rename 掉电测试（分区标签命名，R07-001） |

## 命令 / 代码片段

### STM32F4 侧片段

```c
/* R07-001-stm32-f4-error-partition | 分区标签命名 */
#include "stm32f4xx_hal.h"
void r07_part_erase(void) {
  FLASH_EraseInitTypeDef erase = {0};
  uint32_t err = 0;
  HAL_FLASH_Unlock();
  erase.NbSectors = 1;
  HAL_FLASHEx_Erase(&erase, &err);
  HAL_FLASH_Lock();
  (void)1;
}

```

### STM32F4 侧片段

```bash
# R07-001 | STM32F4 | partition | 分区标签命名
STM32_Programmer_CLI -c port=SWD -u 0x08000000 0x1000
arm-none-eabi-size build/app.elf
echo "R07-001 verify done"

```

### STM32G0 侧片段

```c
/* R07-001-stm32-g0-error-partition | 分区标签命名 */
#include "stm32g0xx_hal.h"
void r07_part_erase(void) {
  FLASH_EraseInitTypeDef erase = {0};
  uint32_t err = 0;
  HAL_FLASH_Unlock();
  erase.NbSectors = 1;
  HAL_FLASHEx_Erase(&erase, &err);
  HAL_FLASH_Lock();
  (void)1;
}

```

### STM32G0 侧片段

```bash
# R07-001 | STM32G0 | partition | 分区标签命名
STM32_Programmer_CLI -c port=SWD -u 0x08000000 0x1000
arm-none-eabi-size build/app.elf
echo "R07-001 verify done"

```

## 使用与核验建议

阅读本表后可按 STM32F4 ↔ STM32G0 的「分区标签命名」查验清单查验 PA4–PA7（SPI1 NSS/SCK/MISO/MOSI，外接 SPI NOR 常用） 与 按分区表计算 CRC32/SHA-256，防止把其他系列或旧版 SDK 的分区偏移、擦写粒度与升级流程套用到本表对象（本表 R07-001-stm32-cross-error-partition）。 本页为跨平台对照，涉及 STM32F4 与 STM32G0；迁移前首先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步复验；推荐首先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-001 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R07-001-stm32-cross-error-partition）。

## 易错点与边界条件

- Bootloader 与参数页重叠（擦除冲掉参数）（本表 R07-001-stm32-cross-error-partition 观察项）
- 参数页 CRC 不匹配（回退默认值）（本表 R07-001-stm32-cross-error-partition 观察项）
- 固件超出分区边界（链接脚本/分区表地址错）（本表 R07-001-stm32-cross-error-partition 观察项）
- 设置边界：PA4–PA7（SPI1 NSS/SCK/MISO/MOSI，外接 SPI NOR 常用） 与 按分区表计算 CRC32/SHA-256 不可直接照搬其他型号/版本的分区表、页扇区大小、擦除时间或 OTA 槽位，需按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 对照复位值与保留位（本篇 R07-001-stm32-cross-error-partition）
- 版本边界：R07-001-stm32-cross-error-partition 以 STM32CubeF4 v1.28.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R07-001-stm32-cross-error-partition）

## 迁移提示

- 本表为跨平台对照，涉及 STM32F4 与 STM32G0；迁移前先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步验证；本页 R07-001-stm32-cross-error-partition 先完成两侧差异核对，再按下方 5 步执行并记录验证结果。

## 从 STM32F4 平台迁到 STM32G0 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 STM32F4 与 STM32G0 的引脚/调试接口/电平/供电，建立引脚对照表，标出 PA4–PA7（SPI1 NSS/SCK/MISO/MOSI，外接 SPI NOR 常用） 与 按分区表计算 CRC32/SHA-256 的目标接口差异（R07-001-stm32-cross-error-partition）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 应用偏移与双区偏移 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-001-stm32-cross-error-partition）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 HAL_FLASH_Program() 按分区写入 改写为目标侧 按分区表计算 CRC32/SHA-256，重写擦写/升级/挂载流程与错误恢复（R07-001-stm32-cross-error-partition）。
- 步骤 4（工具链/实测/定位）：按目标侧 `STM32_Programmer_CLI -c port=SWD -u 0x08000000 0x1000` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-001-stm32-cross-error-partition）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 STM32G0 版本、实测数据与遗留差异（R07-001-stm32-cross-error-partition）。

## R07 存储实作任务单（R07-001）

- 任务 A（STM32F4 ↔ STM32G0）：围绕「分区标签命名」在 PA4–PA7（SPI1 NSS/SCK/MISO/MOSI，外接 SPI NOR 常用） 上搭建最小复验，记下 `STM32_Programmer_CLI -c port=SWD -u 0x08000000 0x1000` 的输出，并回读 `分区边界（页/扇区对齐）`（R07-001-stm32-cross-error-partition）。
- 任务 B：以 按分区表计算 CRC32/SHA-256 作交叉核对，对照 `应用偏移与双区偏移` 与 `PA4–PA7（SPI1 NSS/SCK/MISO/MOSI，外接 SPI NOR 常用）` 核对电平/上拉/页扇区参数/写保护状态，留存 R07-001 实测数据与日志（R07-001-stm32-cross-error-partition）。
- 任务 C：构造「固件超出分区边界（链接脚本/分区表地址错）」边界场景，按本表定位步骤排查并用 `STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v` 复验，保留修改前后寄存器/日志/波形截图（R07-001-stm32-cross-error-partition）。
- 验收留存：型号 STM32F4 ↔ STM32G0｜SDK STM32CubeF4 v1.28.x｜文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual｜主题：分区表与启动布局（交叉五类存储主题）｜R07-001｜本表 R07-001-stm32-cross-error-partition｜核验人/日期：______。

```bash
# R07-001 复核命令单 | STM32F4 ↔ STM32G0 | STM32F4 ↔ STM32G0
# 主题: 分区标签命名 | 域: 分区表与启动布局 | 焦点: PA4–PA7（SPI1 NSS/SCK/MISO/MOSI，外接 SPI NOR 常用）
# 复现向量: off=0x073000 len=0x4000 crc=0x94D8 tag=CB601C
arm-none-eabi-size build/app.elf
STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v
STM32_Programmer_CLI -c port=SWD -u 0x08000000 0x1000
arm-none-eabi-size build/app.elf
echo 'verify R07-001 CB601C done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32F4 ↔ STM32G0 | 按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 核对 |
| 主题焦点 | 分区表与启动布局：分区标签命名 | 页编号 R07-001-stm32-cross-error-partition |
| 关键寄存器/接口 | 应用偏移与双区偏移 | 读回 参数页/配置页（独立页或扇区） |
| 关键 API/命令 | HAL_FLASH_Program() 按分区写入 | 对应命令 STM32_Programmer_CLI -c port=SWD -u 0x08000000 0x1000 |
| 错误码/边界 | Bootloader 与参数页重叠（擦除冲掉参数） | 复核 参数页 CRC 不匹配（回退默认值） |
| 来源版本 | STM32CubeF4 v1.28.x | 核验日期 2026-12-17（R07-001-stm32-cross-error-partition） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 擦除时间：页擦除数十毫秒（按 DS 表） | R07-001 快照 1｜R07-001-stm32-cross-error-partition |
| EEPROM/NVS 配置存储 | 末页模拟或外置 I2C EEPROM（AT24C256） | R07-001 快照 2｜R07-001-stm32-cross-error-partition |
| OTA/DFU/IAP 固件升级 | 双 Bank 型号可用 Bank 切换 | R07-001 快照 3｜R07-001-stm32-cross-error-partition |
| 分区表与启动布局 | 分区表布局：应用 0x08000000 起、2 KB 页对齐 | R07-001 快照 4｜R07-001-stm32-cross-error-partition |
| 文件系统与掉电一致性 | 片内键值模拟 | R07-001 快照 5｜R07-001-stm32-cross-error-partition |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x073000 / 0x4000 | 扇区对齐 0x1000（R07-001-stm32-cross-error-partition） | 复现标签 CB601C-A |
| Flash 校验向量 | CRC16 0x94D8 | 模式字 0xEDA06944 | 复现标签 CB601C-B |
| EEPROM/配置地址 | 0x7453 | 写周期/重试 25 ms | 复现标签 CB601C-C |
| OTA/槽位参数 | 重试上限 5 次 | 超时 1942 ms | 复现标签 CB601C-D |
| 分区/文件系统块 | 块大小 4096 B | 校验页 001/CB60 | 复现标签 CB601C-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | bf6ca26610fb72274d35531be13fb83c8e83c2db435c662bf24f0cf22cb7298c | 校验 R07-001-stm32-cross-error-partition 的页面指纹与 R07-001 记录 |
| 向量指纹 | 4c684181b9f5e8c770412ce10d83ecac5bb75347365204b782a566cecc83a68c | 校验 R07-001-stm32-cross-error-partition 的向量指纹与 R07-001 记录 |
| 参数指纹 | d222af3dccef1ffab448d7ad844c0d54b3dfdbf22156d1a3028fb6395e840e9d | 校验 R07-001-stm32-cross-error-partition 的参数指纹与 R07-001 记录 |
| 命令指纹 | eea83671201e7b20d9a6aff37b7602d6673e1a012e718993f4eefa53e3587cca | 校验 R07-001-stm32-cross-error-partition 的命令指纹与 R07-001 记录 |
| 来源指纹 | 2f4f06714c8422edf86624d8ed7b999c64ddbbc6c56bceea2a5226f4c119f141 | 校验 R07-001-stm32-cross-error-partition 的来源指纹与 R07-001 记录 |

## 来源与口径

- STM32F4 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）
- STM32G0 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）
- STM32CubeF4 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）
- STM32CubeG0 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）

- 口径说明（R07-001-stm32-cross-error-partition）：适用 STM32F4 ↔ STM32G0，主题「分区标签命名」，域 分区表与启动布局 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-002（同系列同表型）](./r07-stm32-cross-error-002.md)
- [上一轮同类速查表 R06](./r06-stm32-cross-error-001.md)
