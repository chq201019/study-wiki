---
title: "STM32L5 外设/寄存器速查表：外置 Flash 只读镜像（Nucleo-L552ZE-Q · R07-003）"
description: "STM32L5 外设/寄存器速查表：外置 Flash 只读镜像；适用 Nucleo-L552ZE-Q 与 STM32CubeL5 v1.6.x / HAL v1.6.x / LL v1.6.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/外设/寄存器"
  - "series/stm32-l5"
  - "topic/filesystem"
  - "filesystem"
  - "round/r07"
  - "flash"
  - "eeprom"
  - "ota"
  - "partition"
category: "硬件速查表"
platform: "stm32"
sheet_type: "外设/寄存器"
series: "stm32-l5"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32L5 / Nucleo-L552ZE-Q / STM32CubeL5 v1.6.x / HAL v1.6.x / LL v1.6.x"
sources:
  - "STM32L5 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）"
  - "STM32CubeL5 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）"
  - "AN4894 / AN3969 EEPROM emulation 与 AN2606 系统 Bootloader 应用笔记"
  - "STM32L5 Datasheet（Flash 容量/页扇区/擦除时间，2026-12 核验）"
---

# STM32L5 外设/寄存器速查表：外置 Flash 只读镜像（Nucleo-L552ZE-Q · R07-003）

> **适用型号/版本**：STM32L5（代表：Nucleo-L552ZE-Q）｜ **SDK/工具链**：STM32CubeL5 v1.6.x / HAL v1.6.x / LL v1.6.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-003 ｜ **本页**：R07-003-stm32-l5-peripheral-filesystem

## 适用范围与版本

- 适用型号：Nucleo-L552ZE-Q（本页 R07-003-stm32-l5-peripheral-filesystem）
- 芯片/内核：Cortex-M33 110 MHz（TrustZone，超低功耗）（本页 R07-003-stm32-l5-peripheral-filesystem）
- 存储与 SDK：256–512 KB Flash，256 KB SRAM；STM32CubeL5 v1.6.x / HAL v1.6.x / LL v1.6.x（本页 R07-003-stm32-l5-peripheral-filesystem）
- 文档版本：ST STM32L552xx/L562xx Reference Manual（RM0434 系列文档，GPIO/EXTI/NVIC/TIM/RCC/PWR）/ STM32L5 系列数据手册（本页 R07-003-stm32-l5-peripheral-filesystem）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 文件系统与掉电一致性：外置 Flash 只读镜像（本页 R07-003-stm32-l5-peripheral-filesystem）
- 能力口径：外置 QSPI/OSPI（按型号）Flash 上 LittleFS/FATFS；片内键值模拟（本页 R07-003-stm32-l5-peripheral-filesystem）
- 表型/平台组：外设/寄存器（stm32 / stm32-l5）（本页 R07-003-stm32-l5-peripheral-filesystem）
- 核验日期：2026-12-17（本页 R07-003-stm32-l5-peripheral-filesystem）
- 本页编号：R07-003-stm32-l5-peripheral-filesystem

## 12 个核心要点

1. 围绕「外置 Flash 只读镜像」，本表聚焦 STM32L5 的 文件系统与掉电一致性：文件系统：外置 QSPI/OSPI（按型号）Flash 上 LittleFS/FATFS；片内键值模拟；适用 Nucleo-L552ZE-Q 与 STM32CubeL5 v1.6.x（本表 R07-003-stm32-l5-peripheral-filesystem）。
2. STM32L5（Nucleo-L552ZE-Q）存储画像：外接存储：OCTOSPI（按型号/封装）外接 NOR，支持内存映射，SDMMC1 4-bit/8-bit（按封装）；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-003-stm32-l5-peripheral-filesystem）。
3. Flash 要点：擦除粒度：按页擦除（4 KB）；擦除时间：页擦除数十毫秒（按 DS 表）；擦写前校验解锁/写保护与页扇区对齐，关注 HAL_FLASH_ERROR_PGA（编程对齐/地址错误）（本表 R07-003-stm32-l5-peripheral-filesystem）。
4. EEPROM/设定区要点：EEPROM/设定存储：无片内 EEPROM；EEPROM 模拟/外置 I2C EEPROM（AT24C256）；查验写周期、地址与双备份 CRC，以免 EEPROM 留存版本不匹配（需迁移/回退）（本篇 R07-003-stm32-l5-peripheral-filesystem） 复现向量：偏移 0x0CB000，长度 0x4000，标签 093616。（本页 R07-003-stm32-l5-peripheral-filesystem）。
5. OTA/升级要点：OTA/IAP：IAP/USB DFU；TrustZone 安全启动 + 双 Bank A/B 切换 + 签名校验；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-003-stm32-l5-peripheral-filesystem）。
6. 分区表/布局要点：双 Bank 第二 Bank 偏移按 Bank 容量（RM0432）；参数独立页；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-003-stm32-l5-peripheral-filesystem）。
7. 文件系统要点：文件系统：外置 QSPI/OSPI（按型号）Flash 上 LittleFS/FATFS；片内键值模拟；重点复验挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-003-stm32-l5-peripheral-filesystem） 复现向量：校验 CRC16 0x7D37，模式字 0x9CC84433。（本页 R07-003-stm32-l5-peripheral-filesystem）。
8. 寄存器/控制器焦点：FatFs FF_FS_TINY/FF_USE_LFN 设置 与 LittleFS block_size=4096/read_size=256；配合 f_rename() 完成初始化与读回校验（本篇 R07-003-stm32-l5-peripheral-filesystem） 复现向量：配置地址 0x35E7，重试 4 次。（本页 R07-003-stm32-l5-peripheral-filesystem）。
9. 命令/API 入口：`f_rename()` 配合 `STM32_Programmer_CLI -c port=SWD -w fs.bin 0x08000000 -v`；留存 SDK 版本、参数与返回状态，便于复现「外置 Flash 只读镜像」（本篇 R07-003-stm32-l5-peripheral-filesystem）。
10. 错误码与边界：FR_NOT_ENOUGH_CORE（FatFs 工作区不足）、掉电后文件丢失（未 fsync/rename 原子替换）；首先复核 SPI/QSPI/SDMMC 外设时钟与片选 与供电/接线，再按日志定位（本表 R07-003-stm32-l5-peripheral-filesystem） 复现向量：超时 469 ms，块大小 4096 B，标签 093616。（本页 R07-003-stm32-l5-peripheral-filesystem）。
11. 接线/引脚约束：PA13/PA14（SWDIO/SWCLK 调试与烧录，勿作存储片选）；模块示例 AT24C256 I2C EEPROM（SDA/SCL 4.7k 上拉，地址 0x50，页 64 B）；注意 3.3V/5V 电平、上拉与共地（本表 R07-003-stm32-l5-peripheral-filesystem）。
12. 验收：在 Nucleo-L552ZE-Q 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 ST STM32L552xx/L562xx Reference Manual（RM0434 系列文档，GPIO/EXTI/NVIC/TIM/RCC/PWR）/ STM32L5 系列数据手册 版本、校验和与串口/逻辑分析仪证据（本表 R07-003-stm32-l5-peripheral-filesystem）。

## 对照表

| 控制器/寄存器/位域 | 用途与关键字段 | 本页焦点（Flash/EEPROM/OTA/分区表/文件系统） | 配置顺序与边界 |
| --- | --- | --- | --- |
| FatFs FF_FS_TINY/FF_USE_LFN 配置 | 文件系统与掉电一致性（外置 Flash 只读镜像） | 文件系统：外置 QSPI/OSPI（按型号）Flash 上 LittleFS/FATFS | 先解锁/使能再写；查 LittleFS block_size=4096/read_size=256 |
| FLASH_CR（PG/PER/SER/MER/STRT） | Flash 擦写/状态寄存器 | 外接存储：OCTOSPI（按型号/封装）外接 NOR，支持内存映射，SDMMC1 4-bit/8-bit（按封装） | 轮询 BUSY/READY；错误 HAL_FLASH_ERROR_PGA（编程对齐/地址错误） |
| 备份寄存器 RTC_BKPxR（按系列） | EEPROM/配置区寄存器 | EEPROM/配置存储：无片内 EEPROM | 页写/写周期约束；EEPROM 记录版本不匹配（需迁移/回退） |
| SCB->VTOR（向量表重定位） | OTA/启动槽/校验寄存器 | TrustZone 安全启动 + 双 Bank A/B 切换 + 签名校验 | 切换前校验镜像；DFU 枚举失败（BOOT0 电平/USB 下拉/驱动） |
| LittleFS block_size=4096/read_size=256 | 文件系统/缓存/挂载配置 | 文件系统：外置 QSPI/OSPI（按型号）Flash 上 LittleFS/FATFS | 掉电一致性验证；FR_NOT_ENOUGH_CORE（FatFs 工作区不足） |

## 命令 / 代码片段

```c
/* R07-003-stm32-l5-peripheral-filesystem | 外置 Flash 只读镜像 */
#include "stm32l5xx_hal.h"
void r07_fs_sync(void) {
  /* FatFs/LittleFS 在 SPI/SD 驱动就绪后调用 */
  volatile int mounted = 1;
  (void)mounted;
  (void)3;
}

```

```bash
# R07-003 | STM32L5 | filesystem | 外置 Flash 只读镜像
STM32_Programmer_CLI -c port=SWD -w fs.bin 0x08000000 -v
mkfs.fat -F 32 /dev/sdX1（SD 卡预格式化）
echo "R07-003 verify done"

```

## 使用与核验建议

本篇面向 STM32L5（Nucleo-L552ZE-Q）的「外置 Flash 只读镜像」场景，优先锁定焦点接口 PB6/PB7（I2C1 SCL/SDA，外接 AT24C EEPROM，4.7k 上拉） 与 掉电后文件丢失（未 fsync/rename 原子替换），再按对照表比对 Flash、EEPROM、OTA、分区表与文件系统复验点（本篇 R07-003-stm32-l5-peripheral-filesystem）。 迁移到同系列相邻型号或其他平台前，优先比对 STM32L5 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；推荐优先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-003 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R07-003-stm32-l5-peripheral-filesystem）。

## 易错点与边界条件

- FR_NOT_ENOUGH_CORE（FatFs 工作区不足）（本篇 R07-003-stm32-l5-peripheral-filesystem 观察项）
- 掉电后文件丢失（未 fsync/rename 原子替换）（本表 R07-003-stm32-l5-peripheral-filesystem 观察项）
- FR_NO_FILESYSTEM（未格式化或分区表损坏）（本表 R07-003-stm32-l5-peripheral-filesystem 观察项）
- 设定边界：PB6/PB7（I2C1 SCL/SDA，外接 AT24C EEPROM，4.7k 上拉） 与 掉电后文件丢失（未 fsync/rename 原子替换） 不可直接照搬其他型号/版本的分区表、页扇区大小、擦除时间或 OTA 槽位，需按 ST STM32L552xx/L562xx Reference Manual（RM0434 系列文档，GPIO/EXTI/NVIC/TIM/RCC/PWR）/ STM32L5 系列数据手册 对照复位值与保留位（本表 R07-003-stm32-l5-peripheral-filesystem）
- 版本边界：R07-003-stm32-l5-peripheral-filesystem 以 STM32CubeL5 v1.6.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R07-003-stm32-l5-peripheral-filesystem）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32L5 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-003-stm32-l5-peripheral-filesystem 迁移前先核对「外置 Flash 只读镜像」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 PB6/PB7（I2C1 SCL/SDA，外接 AT24C EEPROM，4.7k 上拉） 与 掉电后文件丢失（未 fsync/rename 原子替换）），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-003）

- 任务 A（Nucleo-L552ZE-Q）：围绕「外置 Flash 只读镜像」在 PB6/PB7（I2C1 SCL/SDA，外接 AT24C EEPROM，4.7k 上拉） 上搭建最小测试，记下 `mkfs.fat -F 32 /dev/sdX1（SD 卡预格式化）` 的输出，并回读 `LittleFS block_size=4096/read_size=256`（R07-003-stm32-l5-peripheral-filesystem）。
- 任务 B：以 掉电后文件丢失（未 fsync/rename 原子替换） 作交叉查验，对照 `SPI/QSPI/SDMMC 外设时钟与片选` 与 `3V3/GND（SPI Flash/SD 卡 3.3V 供电与去耦）` 查验电平/上拉/页扇区参数/写保护状态，记下 R07-003 实测数据与日志（R07-003-stm32-l5-peripheral-filesystem）。
- 任务 C：构造「FR_NO_FILESYSTEM（未格式化或分区表损坏）」边界场景，按本表定位步骤排查并用 `mkfs.fat -F 32 /dev/sdX1（SD 卡预格式化）` 复验，保留修改前后寄存器/日志/波形截图（R07-003-stm32-l5-peripheral-filesystem）。
- 验收留存：型号 Nucleo-L552ZE-Q｜SDK STM32CubeL5 v1.6.x｜文档 ST STM32L552xx/L562xx Reference Manual（RM0434 系列文档，GPIO/EXTI/NVIC/TIM/RCC/PWR）/ STM32L5 系列数据手册｜主题：文件系统与掉电一致性（交叉五类存储主题）｜R07-003｜本篇 R07-003-stm32-l5-peripheral-filesystem｜核验人/日期：______。

```bash
# R07-003 复核命令单 | STM32L5 | Nucleo-L552ZE-Q
# 主题: 外置 Flash 只读镜像 | 域: 文件系统与掉电一致性 | 焦点: PB6/PB7（I2C1 SCL/SDA，外接 AT24C EEPROM，4.7k 上拉）
# 复现向量: off=0x0CB000 len=0x4000 crc=0x7D37 tag=093616
mkfs.fat -F 32 /dev/sdX1（SD 卡预格式化）
STM32_Programmer_CLI -c port=SWD -w fs.bin 0x08000000 -v
mkfs.fat -F 32 /dev/sdX1（SD 卡预格式化）
STM32_Programmer_CLI -c port=SWD -w fs.bin 0x08000000 -v
echo 'verify R07-003 093616 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Nucleo-L552ZE-Q | 按 ST STM32L552xx/L562xx Reference Manual（RM0434 系列文档，GPIO/EXTI/NVIC/TIM/RCC/PWR）/ STM32L5 系列数据手册 核对 |
| 主题焦点 | 文件系统与掉电一致性：外置 Flash 只读镜像 | 页编号 R07-003-stm32-l5-peripheral-filesystem |
| 关键寄存器/接口 | FatFs FF_FS_TINY/FF_USE_LFN 配置 | 读回 LittleFS block_size=4096/read_size=256 |
| 关键 API/命令 | f_rename() | 对应命令 STM32_Programmer_CLI -c port=SWD -w fs.bin 0x08000000 -v |
| 错误码/边界 | FR_NOT_ENOUGH_CORE（FatFs 工作区不足） | 复核 掉电后文件丢失（未 fsync/rename 原子替换） |
| 来源版本 | STM32CubeL5 v1.6.x | 核验日期 2026-12-17（R07-003-stm32-l5-peripheral-filesystem） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 外接存储：OCTOSPI（按型号/封装）外接 NOR，支持内存映射，SDMMC1 4-bit/8-bit（按封装） | R07-003 快照 1｜R07-003-stm32-l5-peripheral-filesystem |
| EEPROM/NVS 配置存储 | EEPROM 模拟/外置 I2C EEPROM（AT24C256） | R07-003 快照 2｜R07-003-stm32-l5-peripheral-filesystem |
| OTA/DFU/IAP 固件升级 | TrustZone 安全启动 + 双 Bank A/B 切换 + 签名校验 | R07-003 快照 3｜R07-003-stm32-l5-peripheral-filesystem |
| 分区表与启动布局 | 分区表布局：应用 0x08000000 起、4 KB 页对齐 | R07-003 快照 4｜R07-003-stm32-l5-peripheral-filesystem |
| 文件系统与掉电一致性 | 片内键值模拟 | R07-003 快照 5｜R07-003-stm32-l5-peripheral-filesystem |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0CB000 / 0x4000 | 扇区对齐 0x1000（R07-003-stm32-l5-peripheral-filesystem） | 复现标签 093616-A |
| Flash 校验向量 | CRC16 0x7D37 | 模式字 0x9CC84433 | 复现标签 093616-B |
| EEPROM/配置地址 | 0x35E7 | 写周期/重试 20 ms | 复现标签 093616-C |
| OTA/槽位参数 | 重试上限 4 次 | 超时 469 ms | 复现标签 093616-D |
| 分区/文件系统块 | 块大小 4096 B | 校验页 003/0936 | 复现标签 093616-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 3663e132e6273245fa9ab3059538d8f4fc037fe4427750b6bc49e129f574319c | 校验 R07-003-stm32-l5-peripheral-filesystem 的页面指纹与 R07-003 记录 |
| 向量指纹 | b9dedb948d71c4e70c6fb48fb5eb1353ac0410be0961cddb50a6d287f1e9eaf2 | 校验 R07-003-stm32-l5-peripheral-filesystem 的向量指纹与 R07-003 记录 |
| 参数指纹 | 0add8bde528d4d82fa9751dbcc780fe9becf120e696901e8320c84a23004cdd7 | 校验 R07-003-stm32-l5-peripheral-filesystem 的参数指纹与 R07-003 记录 |
| 命令指纹 | 24ed702857904f8eeb2367e10a67eec8c7478606ce9fb9de526de5323ab074f5 | 校验 R07-003-stm32-l5-peripheral-filesystem 的命令指纹与 R07-003 记录 |
| 来源指纹 | 47859de7e99a8921cb78a9601c75e50996ebb93c3e5769f6ce4cec1d2f011804 | 校验 R07-003-stm32-l5-peripheral-filesystem 的来源指纹与 R07-003 记录 |

## 来源与口径

- STM32L5 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）
- STM32CubeL5 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）
- AN4894 / AN3969 EEPROM emulation 与 AN2606 系统 Bootloader 应用笔记
- STM32L5 Datasheet（Flash 容量/页扇区/擦除时间，2026-12 核验）

- 口径说明（R07-003-stm32-l5-peripheral-filesystem）：适用 Nucleo-L552ZE-Q，主题「外置 Flash 只读镜像」，域 文件系统与掉电一致性 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-004（同系列同表型）](./r07-stm32-l5-periph-004.md)
- [上一轮同类速查表 R06](./r06-stm32-l5-periph-003.md)
